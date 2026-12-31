"""Report the effect of local RTL changes on a recorded parent implementation."""
import argparse
import hashlib
import json
from pathlib import Path
import sqlite3
import sys

DB = Path(__file__).resolve().parents[2] / 'db/soc.sqlite'


def impact(db, label, design):
    row = db.execute("""SELECT m.version,m.block,v.files_sha256,a.sha256
                         FROM eng_parent_model m JOIN rtl_version v ON v.id=m.version
                         JOIN eng_member a ON a.archive=m.archive AND a.path=m.netlist
                         WHERE v.label=?""", (label,)).fetchone()
    if not row:
        raise ValueError('Unknown parent version '+label)
    uid, block, tree, netlist = row
    changed, missing, external, matched = [], [], [], []
    for name, expected in db.execute("SELECT path,sha256 FROM rtl_file WHERE version=? ORDER BY path", (uid,)):
        if not name.startswith('rtl/'):
            external.append(name)
            continue
        path = design/name
        if not path.is_file():
            missing.append(name)
            continue
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual == expected:
            matched.append(name)
        else:
            changed.append(dict(path=name, expected=expected, actual=actual))
    if changed:
        action = 'rerun simulation and synthesis, then rebuild P&R if the netlist or physical inputs change'
    elif missing or not matched:
        action = 'incomplete RTL comparison'
    else:
        action = 'listed RTL matches, check external inputs and the physical recipe separately'
    return dict(label=label, version=uid, block=block, files_sha256=tree, netlist_sha256=netlist,
                matched=matched, changed=changed, missing=missing, outside_rtl=external, action=action,
                requirements=[r[0] for r in db.execute(
                    "SELECT requirement FROM rtl_requirement WHERE version=? ORDER BY requirement",(uid,))],
                builds=[dict(zip(('build','recipe','start_reason','in_candidate'),r)) for r in db.execute(
                    "SELECT build,recipe,start_reason,in_candidate FROM eng_parent_lineage WHERE version=? ORDER BY build",(uid,))])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('design',type=Path,help='RTL checkout with an rtl/ folder')
    parser.add_argument('label',nargs='+',help='Parent version such as eco8-read or eco9-reset')
    args=parser.parse_args()
    db=sqlite3.connect(DB.as_uri()+'?mode=ro',uri=True)
    try:
        results=[impact(db,label,args.design) for label in args.label]
    except ValueError as error:
        parser.error(str(error))
    finally:
        db.close()
    print(json.dumps(results,indent=2))
    return int(any(x['changed'] or x['missing'] or not x['matched'] for x in results))


if __name__=='__main__':
    sys.exit(main())
