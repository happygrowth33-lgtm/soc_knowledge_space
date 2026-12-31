#!/bin/bash
set -eu
export DETAIL=1
bash s8/box/proceed.sh adapter repaired repair tuned fast SS drive.tcl &
bash s8/box/proceed.sh data placed repair diam fast SS drive.tcl &
bash s8/box/proceed.sh read placed repair seat fast SS drive.tcl &
wait
