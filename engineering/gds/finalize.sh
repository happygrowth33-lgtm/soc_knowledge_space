#!/bin/bash
set -eu
source env.sh
key=$1
s=stage/runs/$key/ss
if [[ $key = v10_* ]];then s=stage/prev/${key#v10_};fi
d=final/$key
mkdir -p "$d"
for name in routed.def routed.v; do
  test -s "$s/$name"
  if [[ ! -e "$d/$name" ]];then ln -s "../../$s/$name" "$d/$name";fi
done
bash stage/audit.sh "$d" 3 >"$d"/audit.log 2>&1
echo "$key DONE"
