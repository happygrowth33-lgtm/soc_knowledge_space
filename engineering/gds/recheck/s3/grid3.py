"""PDNSim on frozen routed databases. Gate activity is optional and bounded."""
from pathlib import Path
import os,re,sys,subprocess as sp,json,hashlib,time,concurrent.futures as cf
def sha(p):
    with p.open('rb') as f:
        h=hashlib.sha256()
        for buf in iter(lambda:f.read(1024*1024),b''):h.update(buf)
        return h.hexdigest()
def run(cmd,d,p):
    with (d/p).open('w') as out:
        sp.run(cmd,cwd=d,stdout=out,stderr=sp.STDOUT,timeout=680,check=True)
def scenario(key):
    w=Path('stage/runs')/key
    for i in range(250):
        if (w/'completed.json').exists():break
        time.sleep(4)
    info=json.loads((w/'completed.json').read_text())
    dest=Path('s3/grid')/key
    dest.mkdir(parents=True,exist_ok=True)
    flow=Path('stage/flow').resolve()
    vcd=key.startswith(('bank','reset','direct'))
    if vcd:
        src=Path('stage/bench')
        gate=(src/'gate_tb.sv').read_text().replace('1ns/1ps','1ps/1ps').replace('always #5','always #450')
        gate=gate.replace('0:63','0:7').replace('i<64','i<8').replace('seeds=64 completions=4096','seeds=8 completions=512')
        gate=gate.replace('        $readmemh','        $dumpfile("activity.vcd");\n        $dumpvars(0,p);\n        $readmemh')
        (dest/'activity_tb.sv').write_text(gate)
        ref=(src/'reference.hex').read_text().split()[:8]
        (dest/'vectors.hex').write_text('\n'.join(ref)+'\n')
        logic,n=re.subn(r'^[ \t]*(?:FILLER\w*|TAPCELL\w*)\s+\S+\s*\(\s*\);','',(w/'ss/routed.v').read_text(),flags=re.M)
        (dest/'logic.v').write_text(logic)
        run(['iverilog','-g2012','-s','gate_tb','-o','act.vvp','activity_tb.sv','logic.v',str((src/'ff.v').resolve()),str((src/'cells.v').resolve())],dest,'compile.log')
        run(['vvp','act.vvp'],dest,'sim.log')
        log=(dest/'sim.log').read_text()
        assert [a+b for a,b in re.findall(r'DIR_CASE seed=(\w+) status=(\w+)',log)]==ref
        print(key,'Activity OK',n,flush=True)
    def measure(c):
        d=dest/c
        d.mkdir(exist_ok=True)
        for src,name in [(w/'ss/routed.odb','routed.odb'),(w/c/'routed.spef','routed.spef'),((flow/'lib') if c=='ss' else Path('s3/ff'),'lib')]:
            if not (d/name).exists():(d/name).symlink_to(src.resolve())
        t=(w/'run.tcl').read_text().split('write_def routed.def')[0]
        t+='read_spef routed.spef\n'
        if vcd:t+='read_vcd -scope gate_tb/p ../activity.vcd\nreport_activity_annotation > activity.rpt\n'
        t+='report_power -digits 7 > power.rpt\n'
        voltage=0.63 if c=='ss' else 0.77
        t+=f'set_pdnsim_net_voltage -net VDD -voltage {voltage}\nset_pdnsim_net_voltage -net VSS -voltage 0\n'
        t+='''foreach rail {VDD VSS} {
    check_power_grid -net $rail
    analyze_power_grid -net $rail -source_type STRAPS -voltage_file $rail.csv -enable_em -em_outfile $rail-em.rpt
}
exit
'''
        (d/'power.tcl').write_text(t)
        env=dict(os.environ,ASAP7=str(flow/'kit'),FLOW=str(flow),TOP=info['top'],SDC=str(flow/(info['top']+'.sdc')),RESUME='routed.odb')
        with (d/'ir.log').open('w') as out:
            sp.run([env['OPENROAD'],'-no_init','-exit','power.tcl'],cwd=d,env=env,stdout=out,stderr=sp.STDOUT,timeout=540,check=True)
        print(key,c,'power and IR complete',flush=True)
    with cf.ThreadPoolExecutor(2) as pool:list(pool.map(measure,['ss','ff']))
with cf.ThreadPoolExecutor(3) as pool:list(pool.map(scenario,sys.argv[1:]))
