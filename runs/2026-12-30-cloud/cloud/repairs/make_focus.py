"""Split loads only on nets that violate slew in the first routed SS or FF report.
Run from the folder containing onehot_ss/{routed.v,routed.def,electrical.rpt}
and onehot_ff/electrical.rpt. The unmodified post-CTS database preserves pin names.
"""
from collections import defaultdict
from pathlib import Path
import re

ss, ff = Path("original/ss"), Path("original/ff")
v = (ss/"routed.v").read_text()
d = (ss/"routed.def").read_text()
dbu = int(re.search(r"UNITS DISTANCE MICRONS (\d+)",d)[1])
xy = {cell:(int(x)/dbu,int(y)/dbu) for cell,x,y in
      re.findall(r"^    - (\S+) \S+ .*?\+ (?:PLACED|FIXED) \( (\d+) (\d+) \)",d,re.M)}
nets, driver, loads = {}, {}, defaultdict(list)
for typ,cell,ports in re.findall(r"^ (\S+) (\S+) \((.*?)\);",v,re.S|re.M):
    for pin,net in re.findall(r"\.(\w+)\((\S+?)\)",ports):
        name = cell+"/"+pin
        nets[name] = net
        if pin in {"Y","QN","Q","Z"}:
            driver[net] = cell
        else:
            loads[net].append(name)
pins = {x.split()[0] for c in (ss,ff) for x in (c/"electrical.rpt").read_text().splitlines()
        if "(VIOLATED)" in x}
targets = sorted({nets[p] for p in pins})

def location(pin):
    return xy[pin.split("/")[0]]

def partitions(group):
    # Bisect along the longer dimension. Keep spatially close sinks together.
    if len(group) <= 6:
        yield group
        return
    axes = list(zip(*(location(p) for p in group)))
    axis = max(range(2),key=lambda k:max(axes[k])-min(axes[k]))
    order = sorted(group,key=lambda p:(location(p)[axis],p))
    half = len(order)//2
    yield from partitions(order[:half])
    yield from partitions(order[half:])

repairs = []
for net in targets:
    origin = xy[driver[net]]
    assert loads[net] and all(re.fullmatch(r"[a-zA-Z0-9_]+/\w+",p) for p in loads[net])
    for group in partitions(loads[net]):
        w = 0.75 if len(loads[net])>6 else 0.45
        x,y = [a*(1-w)+sum(b)*w/len(group) for a,b in zip(origin,zip(*(location(p) for p in group)))]
        key = "branch"+str(len(repairs))
        repairs.append(f"insert_buffer -buffer_cell BUFx4_ASAP7_75t_R -load_pins [get_pins {{{' '.join(group)}}}] "
                       f"-location {{{x:.3f} {y:.3f}}} -buffer_name {key} -net_name {key}_out")
Path("focus.tcl").write_text("\n".join(repairs)+"""
detailed_placement
check_placement -verbose
global_connect
estimate_parasitics -placement
report_check_types -max_slew -max_capacitance -violators > repaired.rpt
report_worst_slack -max -digits 3
report_worst_slack -min -digits 3
write_db fixed.odb
""")
print(len(targets),"nets",len(repairs),"buffers")
