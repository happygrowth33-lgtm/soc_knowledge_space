#!/bin/bash
# Only modify isolated scratch copies. Both runs must fail in the comparator.
set -eo pipefail
source "$VIVADO_SETTINGS"
root=$PWD
control() (
   name=$1
   dir="$root/results/negative_$name"
   mkdir "$dir"
   cd "$dir"
   cp "$root"/stages/both/*.sv "$root"/fpga/*.sv .
   if [[ $name == cancel ]]; then
       sed -i "s/request \\& ~lr_void/request \\& 4'hf/" hbf_rd_dir.sv
       ! cmp -s hbf_rd_dir.sv "$root/stages/both/hbf_rd_dir.sv"
   else
       sed -i "s/if (fe_again\\[i\\]) lvl\\[i\\] <= lvl\\[i\\] + 1'b1;/if (fe_again[i]) lvl[i] <= lvl[i] + 3'd2;/" hbf_rd_plane.sv
       ! cmp -s hbf_rd_plane.sv "$root/stages/both/hbf_rd_plane.sv"
   fi
   sha256sum *.sv > inputs.sha256
   xvlog --sv -d SYNTHESIS hbf_pkg.sv hbf_fifo.sv hbf_rr.sv hbf_rd_plane.sv hbf_rd_dir.sv \
       hbf_rd_plane_reference.sv hbf_rd_dir_reference.sv probe.sv compare_tb.sv
   xelab compare_tb -s compare --timescale 1ns/1ps -mt 2
   timeout 120 xsim compare -testplusarg base=0 -runall > error.log 2>&1 || true
   grep -iE 'Fatal:.*diverged' error.log
   if grep -q 'DIR_PASS' error.log; then exit 1; fi
   echo "NEGATIVE_PASS $name"
)
control cancel & a=$!
control retry & b=$!
wait "$a"
wait "$b"
