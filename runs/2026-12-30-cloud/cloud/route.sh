#!/bin/bash
# From the unpacked payload root. Each job owns a separate SS and FF directory.
set -euo pipefail
root=$PWD
variant=$1
map=$2
mode=$3
export TOP=hbf_rd_dir EXTRACT=1 PREBUFFER=1 HOLD_PS=20 ASAP7="$root/flow/kit" SDC="$root/flow/hbf_rd_dir.sdc"
unset RESUME
mkdir -p "results/$variant"
cd "results/$variant"
mkdir ss ff
ln -s "$root/flow/lib" ss/lib
ln -s "$root/flow/ff" ff/lib
ln -s "$root/maps/$map.v" ss/mapped.v
cp "$root/flow/place_route.tcl" run.tcl
if [[ $mode == timing ]]; then
  sed -i 's/global_placement -density/global_placement -timing_driven -density/;s/-setup -max_passes 2/-setup -max_passes 5/' run.tcl
elif [[ $mode == cluster ]]; then
  sed -i 's/-sink_clustering_enable$/-sink_clustering_enable -sink_clustering_size 16 -sink_clustering_max_diameter 35/;s/-slew_margin 15 -cap_margin 15/-slew_margin 22 -cap_margin 20/;s/-setup -max_passes 2/-setup -max_passes 5/' run.tcl
elif [[ $mode != standard ]]; then exit 2; fi
date -u +%FT%TZ > start.utc
for corner in ss ff; do
  (
    cd "$corner"
    if [[ $corner == ff ]]; then ln -s ../ss/routed.odb routed.odb; export RESUME=routed.odb; fi
    timeout 1100 "$OPENROAD" -no_init -exit ../run.tcl > route.log 2>&1
    grep -q '^ROUTED 1' route.log
    grep -E '^worst slack|^tns max|Number of violations = |^Design area ' route.log | tail -6
    echo "$variant $corner $(grep -c '(VIOLATED)' electrical.rpt) electrical"
    sha256sum route.log setup.rpt hold.rpt electrical.rpt routed.{v,def,spef,odb} > manifest.sha256
  )
done
date -u +%FT%TZ > end.utc
