#!/bin/bash
# [TAG=a] [GPU=1] shot.sh N SCALE SAMPLES  -> work/shots/TAG/N.png
H="$(cd "$(dirname "$0")" && pwd -W)"; source "$H/../../../skills/vail/tools/env.sh"; n=$1; export SHOT=$n; T="$H/../work/shots/${TAG:-a}"; mkdir -p "$T/$n"; T="$(cd "$T" && pwd -W)"
[ -n "$COMPONLY" ] || { "$BLENDER" -b --factory-startup --python-exit-code 1 --python "$H/ff.py" -- "$T/$n" $2 $3 "$H/../../../social/pinterest/night" > "$T/$n/log.txt" 2>&1 || { grep -E 'Error|line [0-9]+' "$T/$n/log.txt" | tail -5; exit 1; }; grep -E 'DONE|^AT veil' "$T/$n/log.txt"; }
"$PY" "$H/ff_comp.py" "$T/$n" "$T/$n.png" 2>&1 | tail -3
