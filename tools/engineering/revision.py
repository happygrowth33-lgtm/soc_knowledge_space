"""Append an RTL snapshot only when the committed RTL tree changes."""
import argparse
from pathlib import Path
import json
import re
from .capture import git,snapshot
from .history import ENG,load,require

def revisions():
    history=list(load('inputs/design.json')['snapshots'])
    for file in sorted((ENG/'records/releases').glob('*.json')):
        record=json.loads(file.read_text())
        require(record['previous']==history[-1]['commit'],'Nonlinear release chain')
        require(re.fullmatch('[0-9a-f]{40}',record['commit']),'Bad commit SHA')
        require(record['files'] and record['files']!=history[-1]['files'],'Empty or duplicated RTL tree')
        history.append(record)
    return history

def append(design,rev):
    history=revisions()
    last=history[-1]
    if git(design,'rev-parse',last['commit']+':rtl')==git(design,'rev-parse',rev+':rtl'):
        print('RTL tree unchanged. Retaining',last['commit'][:12])
        return
    candidate=snapshot(design,rev)
    if candidate['files']==last['files']:
        print('RTL tree unchanged. Retaining',last['commit'][:12])
        return
    git(design,'merge-base','--is-ancestor',last['commit'],candidate['commit'])
    candidate['previous']=last['commit']
    folder=ENG/'records/releases'
    folder.mkdir(parents=True,exist_ok=True)
    target=folder/f"{len(history)+1:05d}-{candidate['commit'][:12]}.json"
    with target.open('x') as f:
        f.write(json.dumps(candidate,sort_keys=True,indent=1)+'\n')
    print('Recorded',target.name)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('design',type=Path)
    p.add_argument('--rev',default='HEAD')
    a=p.parse_args()
    append(a.design,a.rev)
