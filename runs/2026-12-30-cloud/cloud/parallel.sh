#!/bin/bash
# Replay independent 64-seed shards on up to four cores per routed database.
set -euo pipefail
v=$1
root=$PWD
models=$root/addon/models
g=$root/results/$v/gates
mkdir -p "$g"
cd "$g"
iverilog -g2012 -s gate_tb -o replay "$models"/{cells.v,ff.v} ../ss/routed.v "$models"/{probe.sv,gate_tb.sv}
sha256sum ../ss/routed.v "$models"/{cells.v,ff.v,probe.sv,gate_tb.sv} > sources.sha256
batch() (
    i=$1
    ref="$root/results/xsim_both/x$i.log"
    for source in predecode fill; do cmp "$ref" "$root/results/xsim_$source/x$i.log"; done
    mkdir -p "batch$i"
    cd "batch$i"
    sed -n 's/^DIR_CASE seed=\([a-f0-9]*\) status=\([a-f0-9]*\)$/\1\2/p' "$ref" > vectors.hex
    test "$(wc -l < vectors.hex)" -eq 64
    timeout 240 vvp ../replay > ../g$i.log 2>&1 || { tail -5 ../g$i.log; exit 1; }
    cmp <(grep '^DIR_CASE' "$ref") <(grep '^DIR_CASE' ../g$i.log)
    grep '^GATE_PASS' ../g$i.log
)
for wave in 0 4; do
    pids=()
    for j in {0..3}; do batch $((wave+j)) & pids+=($!); done
    for p in "${pids[@]}"; do wait "$p"; done
done
sha256sum g?.log > manifest.sha256
