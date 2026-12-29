#!/usr/bin/env bash
# From the staged folder prepared by stage.sh, with Vivado 2022.2 on PATH.
set -euo pipefail
sha256sum -c sources.sha256
xvlog --sv -d SYNTHESIS hbf_pkg.sv hbf_fifo.sv hbf_rr.sv hbf_rd_plane.sv \
    hbf_rd_dir.sv hbf_rd_dir_reference.sv probe.sv compare_tb.sv
xelab compare_tb -s compare --timescale 1ns/1ps
xsim compare -runall | tee xsim.log
grep -q '^DIR_PASS seeds=64 completions=4096 ' xsim.log
test "$(grep -c '^DIR_CASE ' xsim.log)" -eq 64
if [[ -n "${BOARD_REPO:-}" ]]; then
    mkdir out
    vivado -mode batch -nojournal -source build.tcl -tclargs "$PWD" "$BOARD_REPO" "$PWD/out"
    test -s out/kv260-hbf-probe.bit.bin
fi
