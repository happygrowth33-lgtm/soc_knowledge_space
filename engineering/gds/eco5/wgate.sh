#!/bin/bash
set -e -o pipefail
source /tools/Xilinx/Vivado/2022.2/settings64.sh
cd -P s5/box
root=$PWD
run_gate() (
 set -e -o pipefail
 k=$1
 mkdir -p s5/xg/$k
 cd s5/xg/$k
 cp "$root/s3/gates/$k/logic.v" "$root/stage/bench/"{cells.v,ff.v} "$root/s3/compare/rx_gates.sv" .
 sha256sum *.v *.sv >inputs.sha256
 xvlog cells.v ff.v logic.v >vlog.log 2>&1
 xvlog --sv rx_gates.sv >>vlog.log 2>&1
 xelab rx_gates -s xgate --timescale 1ns/1ps -mt 5 >elab.log 2>&1
 for j in 0 4;do
  for i in {1..4};do
   a=$((i+j))
   (
    mkdir -p "$a"
    cd "$a"
    cp -R ../xsim.dir ./
    ln -s "$root/s3/compare/frames_$a.hex" frames.hex
    timeout 390 xsim xgate -runall >xsim.log 2>&1
    grep '^GATE_RX_PASS cycles=4096 pins=2075$' xsim.log >run.log
   ) &
  done
  wait
 done
 for i in {1..8};do grep '^GATE_RX_PASS cycles=4096 pins=2075$' "$i/run.log";done >measured.txt
 test "$(wc -l <measured.txt)" -eq 8
 echo OK
)
for k in evtcmp-ring evtbnd-ring evtcmp-trim evtbnd-trim;do (set +e; run_gate "$k" >s5/"$k"-xg.log 2>&1;echo $? >s5/"$k"-xg.rc) & done
wait
cat s5/evt{cmp,bnd}-*-xg.rc
