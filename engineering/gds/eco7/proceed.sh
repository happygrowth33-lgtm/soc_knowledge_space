#!/bin/bash
set -eu
export SOC=$PWD
source env.sh
export BOX=$(cd -P s8/box && pwd)
key=$1
export STEP=$2
export OUT=$BOX/$3/$key
export MODEL=$BOX/macro/$key
export RESTART=$BOX/$4/$key/$STEP.odb
export VIEW=${6:-SS}
export ALT=$BOX/alt
mkdir -p "$OUT"
cd "$OUT"
test -e "$RESTART" && test ! -f "$5.log" || exit 2
set +e
"$OPENROAD" -no_init -exit "$BOX/${7:-alt/flow.tcl}" >"$5.log" 2>&1
echo $? >"$5.rc"
