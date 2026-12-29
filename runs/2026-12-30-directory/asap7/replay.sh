#!/usr/bin/env bash
# Set DESIGN, ASAP7 and SLANG to absolute paths and give a new output folder.
set -euo pipefail
: "${DESIGN:?patched design checkout}" "${ASAP7:?OpenROAD/test/asap7}" "${SLANG:?slang.so}"
flow=$(cd "$(dirname "$0")" && pwd)
base="$flow/../../2026-12-29-retry/asap7"
mkdir "$1"
cd "$1"
export TOP=hbf_rd_dir EXTRACT=1 HOLD_PS=20 PREBUFFER=1 SDC="$DESIGN/flow/hbf_rd_dir.sdc"
export RTL="$DESIGN/rtl/hbf"
unset RESUME
mkdir onehot_ss onehot_ff
(cd onehot_ss && bash "$base/synth.sh")
(
    cd onehot_ff
    mkdir lib
    for file in "$ASAP7"/*_RVT_FF_*.lib.gz; do gzip -dc "$file" > "lib/$(basename "$file" .gz)"; done
    cp "$ASAP7"/*_RVT_FF_*.lib lib/
)
run_sta() (
    cd "$1"
    if [[ -n "$3" ]]; then export RESUME="$3"; fi
    openroad -threads 4 -no_init -exit "$2" > route.log 2>&1
    grep -q '^ROUTED 1' route.log
    echo "$1"
    grep -E '^worst slack|^tns max|Number of violations = ' route.log | tail -5
)
run_sta onehot_ss "$base/place_route.tcl" ""
cp onehot_ss/routed.odb onehot_ff/
run_sta onehot_ff "$base/place_route.tcl" routed.odb
cp "$flow/repair.tcl" .
# Rebuild the buffer locations and pin groups for this placement.
python3 "$flow/make_focus.py"
if ! cmp -s focus.tcl "$flow/focus.tcl"; then echo "Buffer locations or pin groups differ from the archived route."; fi
for name in eco focus; do
    script="$flow/eco.tcl"
    if [[ $name == focus ]]; then script="$flow/focus_route.tcl"; fi
    mkdir "$name"_ss "$name"_ff
    cp -R onehot_ss/lib onehot_ss/cts.odb "$name"_ss/
    cp -R onehot_ff/lib "$name"_ff/
    run_sta "$name"_ss "$script" cts.odb
    cp "$name"_ss/routed.odb "$name"_ff/
    run_sta "$name"_ff "$script" routed.odb
done
for name in onehot eco focus; do
    python3 "$flow/../fpga/gate_check.py" "$name"_ss/routed.v onehot_ss/lib "$flow/../sim/xsim.log" | tee "$name"_gate.log
done
# Process completion alone says nothing about timing closure.
