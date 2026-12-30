"""Run an instrumented copy of the pinned 512-seed cancellation regression."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import argparse
import hashlib
import json
import re
import subprocess

RUN = Path(__file__).resolve().parents[2] / 'runs/2026-12-30-cloud'
DUT = ('hbf_rd_dir.sv','hbf_rd_plane.sv')
SOURCES = 'hbf_pkg hbf_rr hbf_fifo hbf_rd_plane hbf_rd_dir hbf_rd_plane_reference hbf_rd_dir_reference probe compare_tb'.split()
BINS = {
    'cancel':'u.offer && !u.accept', 'invalidate':'u.inv',
    'retry':'u.wrong_level', 'inv_and_fill':'u.inv && u.fe_valid',
    'transfer_stalled':'xf_valid && !u.xf_take',
    'queue':'u.dir.xf_free && u.dir.xq_v',
    'bypass':'u.dir.xf_free && !u.dir.xq_v && u.dir.xf_ld',
    'read_status':'u.g2_valid', 'good_fill':'u.fe_valid && !u.wrong_level'
}

def execute(root, command, log):
    with (root/log).open('w') as out:
        subprocess.run(command, cwd=root, stdout=out, stderr=subprocess.STDOUT, check=True, timeout=900)

def instrument(name,text):
    pattern=r'(\w+):\s*assert property \(@\(posedge clk\) disable iff \(!rst_n\)\s*'
    additions=[]
    for m in re.finditer(pattern,text):
        label=m[1]
        antecedent=text[m.end():].split('|->',1)[0].strip() if label!='a_plane_ask' else "1'b1"
        if ';' in antecedent:
            raise ValueError('Unsupported assertion '+label)
        # a_plane_ask is unconditional on each enabled clock in a generate loop.
        if label=='a_plane_ask':
            antecedent='1'
        additions.append((label,antecedent))
    if not additions:
        raise ValueError(name)
    return text.replace('endmodule','\n'.join(
        f'    hit_{label}: cover property (@(posedge clk) disable iff (!rst_n) ({expr}));'
        for label,expr in additions)+'\nendmodule')

def run(source,work,jobs):
    work.mkdir()
    expected={line.split()[1]:line.split()[0] for line in (RUN/'sim/sources.sha256').read_text().splitlines()}
    for stem in SOURCES:
        name=stem+'.sv'
        raw=(source/name).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=expected[name]:
            raise ValueError('RTL or bench changed: '+name)
        text=raw.decode()
        if name in DUT:
            text=instrument(name,text)
        if stem=='compare_tb':
            text=text.replace('endmodule','\n'.join(
                f'    evt_{label}: cover property (@(posedge clk) disable iff (!u.rst_n || u.finished) ({expr}));'
                for label,expr in BINS.items())+'\nendmodule')
        (work/name).write_text(text)
    execute(work,['verilator','--binary','--timing','--assert','--coverage-line','--coverage-user',
                  '--timescale','1ns/1ps','-CFLAGS','-std=c++20','-j',str(jobs),'--top-module','compare_tb',
                  *[name+'.sv' for name in SOURCES]],'compile.log')
    def batch(i):
        d=work/str(i)
        d.mkdir()
        execute(d,['../obj_dir/Vcompare_tb',f'+base={64*i}'],'run.log')
        actual='\n'.join(x for x in (d/'run.log').read_text().splitlines() if x.startswith(('DIR_','STRESS ')))
        if actual!=(RUN/f'sim/both/x{i}.log').read_text().strip():
            raise ValueError(f'Mismatch in batch {i}')
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        list(pool.map(batch,range(8)))
    execute(work,['verilator_coverage','--write','merged.dat',*[f'{i}/coverage.dat' for i in range(8)]],'merge.log')

def summarize(data):
    points=[]
    for line in data.splitlines():
        if not line.startswith("C '"):
            continue
        blob,hits=line[3:].rsplit("' ",1)
        fields=dict(pair.split('\x02',1) for pair in blob.split('\x01')[1:])
        kind=fields['t']
        name=fields['o']
        if fields['f'] in DUT and kind in ('branch','line'):
            metric=kind
        elif kind=='user' and name.startswith('evt_') and fields['f']=='compare_tb.sv':
            metric='functional'
        elif kind=='user' and name.startswith('hit_a_') and fields['f'] in DUT:
            metric='assertion_activation'
        else:
            continue
        points.append([metric,fields['f'],int(fields['l']),int(fields['n']),name,int(hits)])
    if not points or {p[4][4:] for p in points if p[0]=='functional'}!=set(BINS):
        raise ValueError('Missing functional bins')
    return sorted(points)

def save_summary(work):
    raw=(work/'merged.dat').read_bytes()
    version=subprocess.check_output(['verilator','--version'],text=True).strip()
    result={'tool':version,'coverage_sha256':hashlib.sha256(raw).hexdigest(),
            'sources_sha256':hashlib.sha256((RUN/'sim/sources.sha256').read_bytes()).hexdigest(),
            'seed_count':512,'points':summarize(raw.decode())}
    (work/'coverage.json').write_text(json.dumps(result,indent=1)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('work',type=Path)
    p.add_argument('--jobs',type=int,default=4)
    args=p.parse_args()
    run(args.source,args.work,args.jobs)
    save_summary(args.work)
