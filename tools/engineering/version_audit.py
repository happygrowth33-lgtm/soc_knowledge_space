"""Compare the RTL paths used by published builds against a local design tree. Read only."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import sqlite3
import subprocess
from contextlib import closing

ROOT = Path(__file__).resolve().parents[2]


def capture(db, design):
    root = Path(design).resolve(strict=True)
    before = subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip()
    paths = [r[0] for r in db.execute("""SELECT DISTINCT f.path FROM eng_parent_reference p
              JOIN rtl_file f USING(version) WHERE f.path LIKE 'rtl/%' ORDER BY 1""")]
    if not paths:
        raise ValueError('No published RTL inputs')
    files = {}
    absent = []
    for name in paths:
        source = (root/name).resolve()
        if not source.is_relative_to(root/'rtl') or '..' in Path(name).parts:
            raise ValueError('Path outside the design RTL directory')
        if source.is_file():
            files[name] = sha256(source.read_bytes()).hexdigest()
        else:
            absent.append(name)
    if before!=subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip():
        raise ValueError('Checkout changed during the scan')
    return dict(base_commit=before,observed=datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
                files=files,missing=absent)


def compare(db, snapshot):
    matches = {}
    for label,version,name,expected in db.execute("""SELECT v.label,v.id,f.path,f.sha256
            FROM eng_parent_reference p JOIN rtl_version v ON v.id=p.version
            JOIN rtl_file f ON f.version=p.version ORDER BY v.label,f.path"""):
        item = matches.setdefault(label,dict(version=version,matched=0,different=[],missing=[],external=[]))
        if not name.startswith('rtl/'):
            item['external'].append(name)
        elif name not in snapshot['files']:
            item['missing'].append(name)
        elif expected!=snapshot['files'][name]:
            item['different'].append(dict(path=name,recorded=expected,observed=snapshot['files'][name]))
        else:
            item['matched']+=1
    return matches


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('design', type=Path)
    parser.add_argument('--snapshot',action='store_true',help='Print the dated manifest only')
    parser.add_argument('--label',action='append',help='Limit the comparison to these exact version labels')
    args=parser.parse_args()
    with closing(sqlite3.connect((ROOT/'db/soc.sqlite').as_uri()+'?mode=ro',uri=True)) as db:
        record=capture(db,args.design)
        if args.snapshot:
            data=record
        else:
            versions=compare(db,record)
            selected=args.label or list(versions)
            if not set(selected)<=set(versions):
                parser.error('Unknown RTL label')
            data=dict(observed=record['observed'],base_commit=record['base_commit'],
                      paths_read=len(record['files']),missing=record['missing'],
                      versions={k:versions[k] for k in selected})
    print(json.dumps(data,indent=2,sort_keys=True))


if __name__=='__main__':
    main()
