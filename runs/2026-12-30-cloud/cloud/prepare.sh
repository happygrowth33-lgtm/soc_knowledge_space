#!/usr/bin/env bash
# Stage a fresh worker directory from a patched design and an OpenROAD ASAP7 test kit.
set -euo pipefail
: "${DESIGN:?patched checkout}" "${ASAP7:?OpenROAD test/asap7}" "${SLANG:?path to slang.so}"
r=$(cd "$(dirname "$0")/.." && pwd)
p="$r/../2026-12-29-retry/asap7"
src=$(cd "$DESIGN" && pwd)
export ASAP7=$(cd "$ASAP7" && pwd)
test -r "$SLANG" && [[ $SLANG = /* ]]
mkdir "${1:?new staging directory}"
cd "$1"
mkdir -p rtl stages/{predecode,fill,both} fpga ref flow/{kit,ff} addon maps
cp "$src"/rtl/hbf/{hbf_pkg,hbf_fifo,hbf_rr,hbf_rd_plane,hbf_rd_dir}.sv stages/both/
cp stages/both/*.sv rtl/
(cd rtl && patch -R -f -p3 < "$r/changes.patch")
for v in predecode fill; do cp rtl/*.sv "stages/$v/"; done
cp stages/both/hbf_rd_dir.sv stages/predecode/
cp stages/both/hbf_rd_plane.sv stages/fill/
for m in hbf_rd_dir hbf_rd_plane; do
    sed -e "s/^module $m$/module ${m}_reference/" -e 's/hbf_rd_plane #/hbf_rd_plane_reference #/' \
        "rtl/$m.sv" > "fpga/${m}_reference.sv"
done
cp "$r"/fpga/{probe.sv,compare_tb.sv,build.tcl,kv260_probe.v} fpga/
cp -R "$r"/cloud/{run_xsim.sh,route.sh,matrix.sh,impl.sh,repairs,replay_all.sh} .
cp "$r"/cloud/{negative.sh,after.sh,period.py,parallel.sh,replay.sh,prepare_gate.py} addon/
cp fpga/probe.sv addon/
for i in {0..7}; do cp "$r/sim/both/x$i.log" "ref/v$i.log"; done
cp "$p/synth.sh" "$p/place_route.tcl" "$src/flow/hbf_rd_dir.sdc" flow/
cp "$ASAP7"/{asap7.pdn.tcl,asap7.tracks.tcl,asap7_tech_1x_201209.lef,asap7sc7p5t_28_R_1x_220121a.lef,rcx_patterns.rules,setRC.tcl} flow/kit/
for file in "$ASAP7"/*_RVT_FF_*.lib.gz; do
    [[ -f $file ]] && gzip -dc "$file" > "flow/ff/$(basename "$file" .gz)"
done
for file in "$ASAP7"/*_RVT_FF_*.lib; do [[ -f $file ]] && cp "$file" flow/ff/; done
for v in onehot predecode fill both; do
    export TOP=hbf_rd_dir RTL="$PWD/stages/$v"
    if [[ $v = onehot ]]; then RTL="$PWD/rtl"; fi
    mkdir -p "synth/$v"
    (cd "synth/$v" && bash "$p/synth.sh")
    cp "synth/$v/mapped.v" "maps/$v.v"
done
cp -R synth/onehot/lib flow/lib
python3 addon/prepare_gate.py addon/models flow/lib ref/v0.log
# A different synthesis version can change mapped gates. Stop before running the worker.
grep -E '  \./(maps|rtl|stages|flow|ref|fpga)/' "$r/cloud/INPUTS.sha256" |
    grep -vE '/(gate_check.py|run.sh)$' | sha256sum -c -
find . -type f ! -path './synth/*' ! -name INPUTS.sha256 -print | LC_ALL=C sort | \
    while read -r name; do sha256sum "$name"; done > INPUTS.sha256
