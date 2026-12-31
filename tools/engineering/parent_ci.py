"""Check the parent evidence offline and report the exact scope of a proposed RTL change."""
import argparse
from collections import Counter
from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3
import sys

ROOT = Path(__file__).resolve().parents[2]
if __package__:
    from .impact import impact
else:
    from impact import impact


def open_db(root):
    return sqlite3.connect((root / 'db/soc.sqlite').resolve().as_uri() + '?mode=ro', uri=True)


def verify(db):
    """Re-import archived inputs and receipts into RAM without touching the published database."""
    sys.path.insert(0, str(ROOT / 'tools'))
    try:
        import status
    finally:
        sys.path.pop(0)
    with closing(sqlite3.connect(':memory:')) as fresh:
        status.prepare(fresh)
        status.check(fresh)
        tables = ['eng_archive', 'eng_member', 'eng_attempt', 'eng_candidate_layout', 'eng_candidate_parent',
                  'eng_upper_revision', 'eng_upper_pair', 'eng_upper_movement', 'eng_fpga_implementation', 'eng_build', 'eng_build_scope',
                  'eng_adapter_stream', 'eng_adapter_extraction', 'eng_stream_digest',
                  'eng_directory_route', 'eng_directory_corner', 'eng_directory_replay',
                  'eng_adapter_tap', 'eng_adapter_rule', 'eng_adapter_tree', 'eng_adapter_path', 'eng_directory_restart',
                  'eng_directory_controller', 'eng_adapter_hold', 'eng_directory_equivalence',
                  'eng_directory_input_path', 'eng_directory_probe', 'eng_fpga_trial', 'eng_build_control',
                  'eng_eco11_regression', 'eng_eco11_failure', 'eng_eco11_plane_latency', 'eng_eco11_stress', 'eng_retry_isolation',
                  'rtl_file', 'rtl_requirement', 'rtl_build', 'rtl_version']
        tables.extend(row[0] for row in fresh.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name GLOB 'eng_parent_*' ORDER BY name"))
        for name in tables:
            sql = f'SELECT * FROM "{name}"'
            if Counter(db.execute(sql)) != Counter(fresh.execute(sql)):
                raise ValueError('Published rows differ from the evidence in ' + name)
        return {'verified_tables': len(tables),
                'parent_runs': fresh.execute('SELECT count(*) FROM eng_parent_run').fetchone()[0]}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def snapshot(db):
    return dict(db.execute("""SELECT path,sha256 FROM rtl_file
                              WHERE version IN (SELECT DISTINCT snapshot FROM eng_parent_reference)"""))


def tracked_changes(previous, current, old_root, root):
    """Match only consumers of the precise old bytes. A basename alone never invalidates a parent."""
    before, after = snapshot(previous), snapshot(current)
    changes = {}
    for name, old_hash in sorted(before.items()):
        if name.startswith('rtl/') and old_hash != after.get(name):
            changes.setdefault((name, old_hash), []).append(('design snapshot', after.get(name)))
    # Only the changed RTL excerpts are stored in Git. Their old digest and filename
    # identify the corresponding source in each archived synthesis manifest.
    consumers = {}
    for name, old_hash, label in previous.execute("""
            SELECT f.path,f.sha256,v.label FROM rtl_file f JOIN eng_parent_model m USING(version)
            JOIN rtl_version v ON v.id=m.version ORDER BY v.label,f.path"""):
        consumers.setdefault((name, old_hash), []).append(label)
    originals = {}
    for name, old_hash in consumers:
        originals.setdefault((Path(name).name, old_hash), []).append((name, old_hash))
    for source in sorted((old_root / 'engineering/gds').glob('*/*.sv')):
        rel = source.relative_to(old_root)
        expected, actual = digest(source), digest(root / rel)
        if expected != actual:
            for key in originals.get((source.name, expected), []):
                changes.setdefault(key, []).append((rel.as_posix(), actual))
    affected = {}
    for key, edits in changes.items():
        for label in consumers.get(key, []):
            for origin, observed in edits:
                affected.setdefault(label, []).append(dict(path=key[0], expected=key[1],
                                                           actual=observed, origin=origin))
    return affected


def plan(db, label, *, edits, missing=(), linked=None):
    row = db.execute("""SELECT v.id,m.block,a.sha256 FROM eng_parent_model m
                        JOIN rtl_version v ON v.id=m.version
                        JOIN eng_member a ON a.archive=m.archive AND a.path=m.netlist
                        WHERE v.label=?""", (label,)).fetchone()
    if not row:
        raise ValueError('Unknown parent version ' + label)
    version, block, expected = row
    # The same synthesized parent can have independent placements in later batches.
    # Only the explicit checkpoint link indicates reuse, regardless of the RTL label.
    runs = {b: (parent, stage, recipe, selected, batch) for b, parent, stage, recipe, selected, batch in db.execute("""
        SELECT build,resumed_from,restart_stage,recipe,in_candidate,batch
        FROM eng_parent_lineage WHERE version=?
        ORDER BY CAST(substr(batch,4) AS INTEGER),batch,build""", (version,))}
    candidates = [key for key, run in runs.items() if run[3]]
    changed_netlist = linked is not None and linked != expected
    paths = []
    seen = set()

    def visit(key):
        if key in seen:
            return
        seen.add(key)
        parent, stage, recipe, _, batch = runs[key]
        if parent:
            visit(parent)
        paths.append(dict(build=key, batch=batch, recipe=recipe, recreate_from=parent, stage=stage))

    if edits or changed_netlist:
        for key in candidates or runs:
            visit(key)
    if missing or any(e['actual'] is None for e in edits):
        decision = 'missing inputs'
    elif changed_netlist:
        decision = 'new placement required' if runs else 'rebuild external layout'
    elif edits and linked is None:
        decision = 'simulate and resynthesize'
    else:
        decision = 'no detected netlist change' if linked else 'listed RTL matches'
    return dict(label=label, version=version, block=block, changed=edits, missing=list(missing),
                expected_netlist=expected, supplied_netlist=linked, decision=decision,
                requirements=[x[0] for x in db.execute(
                    'SELECT requirement FROM rtl_requirement WHERE version=? ORDER BY requirement', (version,))],
                affected_builds=list(runs) if edits or changed_netlist or missing else [],
                candidate_builds=candidates, rebuild=paths if decision == 'new placement required' else [],
                conditional_rebuild=paths if decision == 'simulate and resynthesize' else [])


def checkout(db, design, labels, netlists):
    if not labels:
        labels = [r[0] for r in db.execute("""SELECT DISTINCT v.label FROM eng_candidate_parent p
                                             JOIN rtl_version v ON v.id=p.version ORDER BY v.label""")]
    if not labels or set(netlists) - set(labels):
        raise ValueError('Select the parent version for each supplied netlist')
    result = []
    for label in sorted(set(labels)):
        record = impact(db, label, design)
        linked = None
        if label in netlists:
            linked = digest(netlists[label])
            if not linked or not netlists[label].stat().st_size:
                raise ValueError('Missing or empty linked netlist for ' + label)
        if not record['matched'] and not record['changed'] and not record['missing']:
            raise ValueError('No listed RTL files for ' + label)
        item = plan(db, label, edits=record['changed'], missing=record['missing'], linked=linked)
        item.update(matched=len(record['matched']), outside_rtl=record['outside_rtl'])
        result.append(item)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--baseline', type=Path, help='Earlier knowledge checkout with db/ and engineering/gds/')
    group.add_argument('--design', type=Path, help='Local working checkout with rtl/')
    parser.add_argument('--label', action='append', default=[], help='Select a parent, defaults to GDS parents')
    parser.add_argument('--netlist', action='append', default=[], metavar='LABEL=LINKED_NETLIST')
    args = parser.parse_args()
    if (args.label or args.netlist) and not args.design:
        parser.error('--label and --netlist require --design')
    linked = {}
    for arg in args.netlist:
        label, sep, value = arg.partition('=')
        if not sep or not value or label in linked:
            parser.error('Supply one LABEL=LINKED_NETLIST per version')
        linked[label] = Path(value)
    with closing(open_db(ROOT)) as db:
        report = []
        scope = 'evidence only'
        if args.design:
            scope = 'design checkout'
            report = checkout(db, args.design, args.label, linked)
        elif args.baseline:
            scope = 'tracked inputs'
            with closing(open_db(args.baseline)) as old:
                changed = tracked_changes(old, db, args.baseline, ROOT)
                report = [plan(old, label, edits=changed[label]) for label in sorted(changed)]
        # Surface consumers even if a modified evidence file fails the import below.
        print(json.dumps({'scope': scope, 'parents': report, 'jobs_started': 0}, indent=2), flush=True)
        print(json.dumps(verify(db)), file=sys.stderr)
        return int(bool(args.design) and any(r['changed'] or r['missing'] or
                   r['decision'] in ('new placement required', 'rebuild external layout') for r in report))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, sqlite3.Error) as error:
        print('Parent evidence check failed.', error, file=sys.stderr)
        sys.exit(2)
