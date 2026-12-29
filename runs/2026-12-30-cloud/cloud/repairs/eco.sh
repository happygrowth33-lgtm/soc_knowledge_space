#!/bin/bash
# Reuse each route's own post-CTS checkpoint. Apply only the requested repair.
set -euo pipefail
root=$PWD
name=$1
source=$2
guard=$3
export TOP=hbf_rd_dir PREBUFFER=1 EXTRACT=1 HOLD_PS=20 ASAP7="$root/flow/kit" SDC="$root/flow/hbf_rd_dir.sdc"
mkdir "results/$name"
cd "results/$name"
date -u +%FT%TZ > start.utc
ln -s "../$source" original
mkdir ss ff
ln -s "$root/flow/lib" ss/lib
ln -s "$root/flow/ff" ff/lib
ln -s ../original/ss/cts.odb ss/cts.odb
python3 "$root/repairs/make_focus.py" > buffers.txt
if ((guard>0)); then
    sed -i "/^report_check_types/i repair_timing -hold -hold_margin $guard -allow_setup_violations -max_buffer_percent 8\\ndetailed_placement\\ncheck_placement -verbose\\nglobal_connect\\nestimate_parasitics -placement" focus.tcl
fi
sed '/^set_propagated_clock /a if {[info exists ::env(RESUME)] \&\& $::env(RESUME) == "cts.odb"} {source ../focus.tcl}' original/run.tcl > run.tcl
grep -q 'source ../focus.tcl' run.tcl
for corner in ss ff; do
    (
        cd "$corner"
        if [[ $corner == ff ]]; then ln -s ../ss/routed.odb routed.odb; export RESUME=routed.odb
        else export RESUME=cts.odb; fi
        timeout 900 "$OPENROAD" -no_init -exit ../run.tcl > route.log 2>&1
        grep -q '^ROUTED 1' route.log
        grep -E '^worst slack|^tns max|Number of violations = |^Design area ' route.log | tail -6
        echo "$name $corner $(grep -c '(VIOLATED)' electrical.rpt) electrical"
        sha256sum route.log setup.rpt hold.rpt electrical.rpt routed.{v,def,spef,odb} > manifest.sha256
    )
done
date -u +%FT%TZ > end.utc
