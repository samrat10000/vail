#!/bin/bash
# [TAG=a] [VAR=value] shot.sh N SCALE SAMPLES   -> work/shots/TAG/N.png   (comp settings per shot are in comp.txt)
H="$(cd "$(dirname "$0")" && pwd -W)"; source "$H/../../../skills/vail/tools/env.sh"; n=$1; export SHOT=$n; T="$H/../work/shots/${TAG:-a}"; mkdir -p "$T/$n"; T="$(cd "$T" && pwd -W)"
[ -n "$COMPONLY" ] || { "$BLENDER" -b --factory-startup --python "$H/hunt.py" -- "$T/$n" $2 $3 "$H/../../../social/pinterest/night" > "$T/$n/log.txt" 2>&1; grep -E 'Error|File .*line [0-9]+|DONE|^AT (veil|feet)' "$T/$n/log.txt" | tail -8; }
"$PY" "$H/hcomp.py" $n "$T/$n/out.exr" "$T/$n.png" $(grep "^$n " "$H/comp.txt" | cut -d' ' -f2- | tr -d '\r') $CX
