#!/bin/bash
set -eu
unit=$PWD
test ! -e s8/box
tmp=$(mktemp -d /dev/shm/dir.XXXXXXXX)
ln -s "$tmp" s8/box
cd "$tmp"
mkdir -p stage/new stage/runs final replay s3/gates logs sources/read_q-guard-p2via
for part in env.sh opt orfs runtime pylib stage/{bench,flow,stream.py,checks,audit.sh,finalize.sh,replay.py} s2 s3/{ff,compare,rx_gls.py};do ln -s "$unit/$part" "$part"; done
ln -s "$unit/s8" scripts
for name in pickq capq pick0 cap0;do ln -s "$unit/s8/inputs/$name" stage/new/;done
cp "$unit/stage/runs/read_q-guard-p2via/"{routing.lef,run.tcl} sources/read_q-guard-p2via/
df -h .
