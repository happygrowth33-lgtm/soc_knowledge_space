#!/usr/bin/env bash
# From a new directory. Supply absolute paths for DESIGN, ASAP7 and SLANG.
set -euo pipefail
: "${DESIGN:?patched design checkout}" "${ASAP7:?OpenROAD/test/asap7}" "${SLANG:?slang.so}"
flow=$(cd "$(dirname "$0")" && pwd)
export RTL="$DESIGN/rtl/hbf" SDC="$DESIGN/flow/hbf_rd_dir.sdc" EXTRACT=1
unset PREBUFFER RESUME
export TOP="$1"
case "$TOP" in
    hbf_rd_plane) export HOLD_PS="${2:-16}" ;;
    hbf_rd_dir) export PREBUFFER=1 HOLD_PS="${2:-20}" ;;
    *) echo 'Expected hbf_rd_plane or hbf_rd_dir' >&2; exit 2 ;;
esac
mkdir ss ff
(
    cd ss
    bash "$flow/synth.sh"
    openroad -no_init -exit "$flow/place_route.tcl" >route.log 2>&1
    grep -E 'Number of violations = |^worst slack|^ROUTED ' route.log | tail -4
    grep -q '^ROUTED 1' route.log
)
(
    cd ff
    mkdir lib
    for file in "$ASAP7"/*_RVT_FF_*.lib.gz; do gzip -dc "$file" > "lib/$(basename "$file" .gz)"; done
    cp "$ASAP7"/*_RVT_FF_*.lib lib/
    cp ../ss/routed.odb .
    RESUME=routed.odb openroad -no_init -exit "$flow/place_route.tcl" >route.log 2>&1
    grep -E '^worst slack|^ROUTED ' route.log
    grep -q '^ROUTED 1' route.log
)
# A successful process reports results even for negative slack. Inspect all three reports.
wc -l {ss,ff}/electrical.rpt
