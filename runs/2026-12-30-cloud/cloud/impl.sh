#!/bin/bash
set -eo pipefail
root=$PWD
v=$1
source "$VIVADO_SETTINGS"
mkdir -p "results/fpga_$v"
cd "results/fpga_$v"
cp "$root"/stages/"$v"/*.sv "$root"/fpga/{kv260_probe.v,probe.sv,build.tcl} .
mkdir out
sha256sum *.sv *.v build.tcl > inputs.sha256
timeout 1100 vivado -mode batch -nojournal -source build.tcl -tclargs "$PWD" "$BOARD_REPO" "$PWD/out"
cd out
sha256sum *.rpt routed.dcp kv260-hbf-probe.bit.bin > manifest.sha256
