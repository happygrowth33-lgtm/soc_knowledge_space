#!/usr/bin/env bash
# From a checkout with the read-directory change. No board or VM access.
set -euo pipefail
out=$1
src=$(cd "$(dirname "$0")" && pwd)
cd "$src/../../.."
mkdir -p "$out"
cp rtl/hbf/{hbf_pkg,hbf_fifo,hbf_rr,hbf_rd_plane,hbf_rd_dir}.sv "$out/"
cp fpga/kv260/kv260_probe.v "$src"/{compare_tb.sv,probe.sv} "$out/"
git show 6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2:rtl/hbf/hbf_rd_dir.sv |
    sed 's/^module hbf_rd_dir$/module hbf_rd_dir_reference/' > "$out/hbf_rd_dir_reference.sv"
sed 's/{hbf_pkg.sv hbf_rd_plane.sv ucie_adapter_pkg.sv probe.sv kv260_probe.v}/{hbf_pkg.sv hbf_fifo.sv hbf_rr.sv hbf_rd_plane.sv hbf_rd_dir.sv probe.sv kv260_probe.v}/' fpga/kv260/build.tcl > "$out/build.tcl"
cd "$out"
shasum -a 256 *.sv *.v build.tcl > sources.sha256
