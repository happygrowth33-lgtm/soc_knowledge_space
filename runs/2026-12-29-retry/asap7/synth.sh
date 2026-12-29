#!/usr/bin/env bash
# Run from the experiment directory. Inputs come from the design repository and
# the OpenROAD test/asap7 directory. SS libraries only. No foundry data.
set -euo pipefail
: "${RTL:?path to rtl/hbf}" "${ASAP7:?path to OpenROAD/test/asap7}" "${SLANG:?path to slang.so}"
top=${TOP:-hbf_rd_dir}
mkdir -p lib
for file in "$ASAP7"/*_RVT_SS_*.lib.gz; do gzip -dc "$file" > "lib/$(basename "$file" .gz)"; done
cp "$ASAP7"/*_RVT_SS_*.lib lib/
libs=()
for file in lib/*.lib; do libs+=(-liberty "$file"); done
case "$top" in
    hbf_rd_plane) args="-G NP_Q=0" ;;
    hbf_rd_dir) args="-G PL_LG=7 -G NP_Q=0 -G LAT_Q=0" ;;
    *) exit 2 ;;
esac
cat > synth.ys <<EOF
read_slang --top $top -DSYNTHESIS $args $RTL/hbf_pkg.sv $RTL/hbf_rr.sv $RTL/hbf_fifo.sv $RTL/hbf_rd_plane.sv $RTL/hbf_rd_dir.sv
synth -top $top -flatten -noabc
dfflibmap ${libs[*]}
abc -D 900 ${libs[*]}
hilomap -hicell TIEHIx1_ASAP7_75t_R H -locell TIELOx1_ASAP7_75t_R L
clean -purge
stat ${libs[*]}
write_verilog -noattr -noexpr -nohex -nodec mapped.v
EOF
yosys -Q -m "$SLANG" -s synth.ys > synth.log 2>&1 || { tail -22 synth.log; exit 1; }
tail -14 synth.log
