#!/bin/bash
set -eo pipefail
root=$PWD
v=$1
source "$VIVADO_SETTINGS"
mkdir -p "results/xsim_$v"
cd "results/xsim_$v"
cp "$root"/stages/"$v"/*.sv "$root"/fpga/*.sv .
sha256sum *.sv > inputs.sha256
xvlog --sv -d SYNTHESIS hbf_pkg.sv hbf_fifo.sv hbf_rr.sv hbf_rd_plane.sv hbf_rd_dir.sv \
   hbf_rd_plane_reference.sv hbf_rd_dir_reference.sv probe.sv compare_tb.sv
xelab compare_tb -s compare --timescale 1ns/1ps -mt 2
for i in {0..7}; do
  timeout 120 xsim compare -testplusarg "base=$((64*i))" -runall > "s$i.log" 2>&1
  grep -q "^STRESS base=$((64*i)) " "s$i.log"
  grep '^DIR_PASS seeds=64 completions=4096 ' "s$i.log"
  grep -E '^(DIR_|STRESS )' "s$i.log" > "x$i.log"
  cmp "$root/ref/v$i.log" "x$i.log"
done
sha256sum x?.log > cases.sha256
