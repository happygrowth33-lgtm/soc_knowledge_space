"""Replay fixed routes and SPEFs. Only the diagnostic period and its fractional IO budgets vary."""
import json, os, re, subprocess, sys
from pathlib import Path
design=Path("results")/sys.argv[1]
base=(design/"run.tcl").read_text()
prefix=base[:base.index("write_def routed.def")].replace("set_thread_count 4","set_thread_count 1")
# Only the post-route ANALYSIS branch may be reached with RESUME=routed.odb.
program=prefix.replace("set clk_period 900", "set clk_period $::env(TRIAL_PERIOD)") + """
read_spef routed.spef
report_worst_slack -max -digits 3
report_worst_slack -min -digits 3
report_tns -max -digits 3
puts "ROUTED [design_is_routed]"
exit
"""
(design/'fixed.tcl').write_text(program)
def parse(log):
    assert 'ROUTED 1' in log
    return [float(re.findall('^'+p+r' ([-.0-9]+)',log,re.M)[-1]) for p in
            ('worst slack max','worst slack min','tns max')]
def run(ps):
    slacks=[]
    for corner in ('ss','ff'):
        wd=design/corner
        f=wd/f'period-{ps}.log'
        with f.open("w") as out:
            subprocess.run([os.environ['OPENROAD'],'-no_init','-exit','../fixed.tcl'],
                cwd=wd,env=dict(os.environ,TOP='hbf_rd_dir',ASAP7=str(Path('flow/kit').resolve()),
                SDC=str(Path('flow/hbf_rd_dir.sdc').resolve()),RESUME='routed.odb',TRIAL_PERIOD=str(ps)),
                stdout=out,stderr=subprocess.STDOUT,check=True,timeout=60)
        values=parse(f.read_text())
        if ps==900:
            ref=parse((wd/"route.log").read_text())
            if values!=ref: raise RuntimeError(f"900 ps did not reproduce {corner} {ref} vs {values}")
        slacks.append(values)
    print(json.dumps(dict(period_ps=ps,ss=slacks[0],ff=slacks[1])),flush=True)
    return all(min(v[:2])>=0 for v in slacks)
if not run(900):
    # Locate adjacent 25 ps samples at the crossing of setup and hold on both corners.
    lo,hi=36,160
    if run(hi*25):
        while hi-lo>1:
            mid=(lo+hi)//2
            if run(mid*25): hi=mid
            else: lo=mid
