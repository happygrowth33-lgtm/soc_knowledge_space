#!/usr/bin/env bash
# Inputs are the Vivado output folder, the XSim log and the Verilator log.
# Use only after checking the build and independently verifying the bitstream hash.
set -euo pipefail
src=$(cd "$(dirname "$0")" && pwd)
out=$1
test -s "$out/kv260-hbf-probe.bit.bin"
grep -Eq 'Violations found:[[:space:]]*0$' "$out/drc.rpt"
grep -Eq 'nets with routing errors[^:]*:[[:space:]]*0[[:space:]]*:' "$out/route.rpt"
grep -q '^DIR_PASS seeds=512 completions=32768 ' "$2"
cmp <(grep '^DIR_' "$2") <(grep '^DIR_' "$3")
mkdir "$out/package"
sed -n 's/^DIR_CASE seed=\([0-9a-fA-F]*\) status=\([0-9a-fA-F]*\)$/\1 \2/p' "$2" > "$out/package/vectors.txt"
test "$(wc -l < "$out/package/vectors.txt")" -eq 512
cp "$src/test_directory.c" "$out/package/test_probe.c"
cp "$src/../../run_board_test.sh" "$src/../../shell.json" "$out/kv260-hbf-probe.bit.bin" "$out/package/"
dtc -@ -I dts -O dtb -o "$out/package/kv260-hbf-probe.dtbo" "$src/../../probe.dts"
cd "$out/package"
shasum -a 256 *.bin *.dtbo shell.json test_probe.c run_board_test.sh vectors.txt > SHA256SUMS
