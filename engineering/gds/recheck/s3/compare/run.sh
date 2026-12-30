#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")"
python3 stimulus.py
args="ucie_adapter_pkg.sv rx.sv rx64.sv rx128.sv rx_compare.sv"
if [ "$1" = xsim ];then
 source /tools/Xilinx/Vivado/2022.2/settings64.sh
 xvlog --sv -d SYNTHESIS $args
 xelab rx_compare -s rxsim --timescale 1ns/1ps -mt 4
 for i in {1..8};do
    (mkdir -p "isolated$i";cd "isolated$i";cp -R ../xsim.dir ./;ln -s ../stimulus_$i.hex ./;timeout 450 xsim rxsim -testplusarg seed=$i -runall >run.log 2>&1;grep '^RX_PASS' run.log) &
 done
 wait
 for i in {1..8};do grep "^RX_PASS seed=$i " isolated$i/run.log; done >measured.txt
 test "$(wc -l <measured.txt)" -eq 8
 cmp measured.txt verilator.txt
 echo RX_BOTH_MATCH
else
 verilator --binary --timing -j 6 -Wno-fatal --top-module rx_compare -DSYNTHESIS $args
 for i in {1..8};do obj_dir/Vrx_compare +seed=$i | grep '^RX_PASS'; done >verilator.txt
 test "$(wc -l <verilator.txt)" -eq 8
fi
