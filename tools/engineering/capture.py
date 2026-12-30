"""Capture committed design inputs for a fully offline engineering snapshot."""
from pathlib import Path
import argparse
import hashlib
import json
import subprocess

ROOT=Path(__file__).resolve().parents[2]
REVIEW="6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2"
REPORTS=('results/ecc_power.json','results/ecc_hold.json','tb/hbf_ecc/power.py',
         'tb/hbf_ecc/power.tcl','docs/notes/notes_ecc.md','rtl/hbf/hbf_ecc_dec.sv')
def git(repo,*cmd):
    return subprocess.check_output(['git','-C',str(repo),*cmd])

def sha(data):
    return hashlib.sha256(data).hexdigest()

def snapshot(repo,rev):
    commit=git(repo,'rev-parse','--verify',rev+'^{commit}').decode().strip()
    entries=git(repo,'ls-tree','-rz',commit,'--','rtl').split(b'\0')
    files={}
    for row in entries:
        if not row: continue
        meta,path=row.split(b'\t',1)
        if meta.split()[1]!=b'blob': continue
        name=path.decode()
        if name.endswith(('.sv','.v','.vh','.svh','.vhd','.vhdl')):
            files[name]=sha(git(repo,'cat-file','blob',meta.split()[2].decode()))
    if not files: raise ValueError('No RTL in commit')
    return dict(commit=commit,files=files)

def capture(repo,rev,target):
    history=[snapshot(repo,r) for r in dict.fromkeys([REVIEW,rev])]
    reports={}
    for path in REPORTS:
        data=git(repo,'show',REVIEW+':'+path)
        row={'sha256':sha(data)}
        if path.endswith('.json'):row['values']=json.loads(data)
        if path.endswith('hbf_ecc_dec.sv'):
            row['instance_line']=next(i for i,line in enumerate(data.decode().splitlines(),1)
                                      if 'bch_dec' in line and 'u_dec' in line)
        reports[path]=row
    out={'snapshots':history,'reports':reports}
    target.write_text(json.dumps(out,sort_keys=True,indent=1)+'\n')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('design',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('--rev',default='HEAD')
    a=parser.parse_args()
    capture(a.design,a.rev,a.out)
