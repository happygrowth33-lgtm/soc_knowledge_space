#!/bin/bash
# Compile the routed SS netlist once. All three XSim sources must match.
set -euo pipefail
v=$1
root=$PWD
models=$root/addon/models
g=$root/results/$v/gates
mkdir -p "$g"
cd "$g"
iverilog -g2012 -s gate_tb -o replay "$models"/{cells.v,ff.v} ../ss/routed.v "$models"/{probe.sv,gate_tb.sv}
sha256sum ../ss/routed.v "$models"/{cells.v,ff.v,probe.sv,gate_tb.sv} > sources.sha256
for i in {0..7}; do
    ref="$root/results/xsim_both/x$i.log"
    for source in predecode fill; do cmp "$ref" "$root/results/xsim_$source/x$i.log"; done
    sed -n 's/^DIR_CASE seed=\([a-f0-9]*\) status=\([a-f0-9]*\)$/\1\2/p' "$ref" > vectors.hex
    test "$(wc -l < vectors.hex)" -eq 64
    timeout 160 vvp replay > g$i.log 2>&1 || { tail -5 g$i.log; exit 1; }
    cmp <(grep '^DIR_CASE' "$ref") <(grep '^DIR_CASE' g$i.log)
    grep '^GATE_PASS' g$i.log
done
sha256sum g?.log > manifest.sha256
