#!/bin/bash
set -eu
d=$1
j=$2
if [[ -f "$d/ss/routed.v" ]]; then net="$d/ss/routed.v"; else net="$d/routed.v"; fi
if [[ ! -s "$d/stream.json" ]]; then python3 stage/stream.py "$d" > "$d/stream.log" 2>&1; fi
echo "$d STREAM"
if [[ ! -s "$d/connect.json" ]];then
  python3 stage/checks/connect.py "$d"/*.gds "$net" "$d/connect.json" > "$d/connect.log" 2>&1 || echo "$d CONNECT_REVIEW"
fi
if [[ ! -s "$d/deck.json" ]];then
  python3 stage/checks/drc_asap7.py "$d"/*.gds "$d/deck.json" "$j" > "$d/deck.log" 2>&1
fi
echo "$d DONE"
