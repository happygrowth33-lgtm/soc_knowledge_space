#!/bin/bash
set -euo pipefail
root=$PWD
work=$(mktemp -d /dev/shm/vcheck.XXXXXXXXX)
verilator --version >s4/vgate.version
vg() (
  set -euo pipefail
  k=$1
  d="$root/s4/out/s4/xg/$k"
  cd "$d"
  cp "$root/stage/bench/"{cells,ff}.v "$root/s3/compare/rx_gates.sv" .
  sha256sum -c inputs.sha256
  sha256sum "$root"/s3/compare/frames_*.hex |sed 's|  .*/|  |' >frame.sha256
  cp -n build.log legacy-option.log
  verilator --cc -Wno-fatal --top-module frame_check --Mdir "$work/$k" "$root/s4/frame_check.sv" ff.v cells.v logic.v --exe "$root/s4/vdriver.cpp" >build.log 2>&1
  make -j 10 -C "$work/$k" -f Vframe_check.mk >>build.log 2>&1
  for i in {1..8};do
    (mkdir "$i"; cd "$i";ln -s "$root/s3/compare/frames_$i.hex" frames.hex
     "$work/$k/Vframe_check" >verilator.log 2>&1) &
  done
  wait
  for i in {1..8};do grep '^GATE_RX_PASS cycles=4096 pins=2075$' "$i"/verilator.log;done >verilator.txt
  test "$(wc -l <verilator.txt)" -eq 8
)
for k in rx512-port rx512-tune;do (set +e;vg "$k" >s4/$k-vgate.log 2>&1;echo $? >s4/$k-vgate.rc) & done
wait
cat s4/*-vgate.rc
