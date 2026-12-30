#!/bin/bash
set -eu
source env.sh
key=$1
d=rtl_replay/$key
s=stage/new/$key/src
mkdir -p "$d"
verilator --version >"$d/version.log"
sed -e 's/0:63/0:511/g;s/i<64/i<512/g;s/GATE_PASS seeds=64 completions=4096/RTL_PASS seeds=512 completions=32768/' stage/bench/gate_tb.sv >"$d/rtl_tb.sv"
cp stage/bench/reference.hex "$d/vectors.hex"
verilator --binary --timing -j 6 -Wno-fatal --top-module gate_tb -DSYNTHESIS --Mdir "$d/obj" \
  "$s"/{hbf_pkg,hbf_rr,hbf_fifo,hbf_rd_plane,hbf_rd_dir,probe}.sv "$d/rtl_tb.sv" >"$d/compile.log" 2>&1
(cd "$d"; obj/Vgate_tb >run.log 2>&1; grep 'RTL_PASS' run.log)
