#!/bin/bash
# TAG=c1 chase.sh SHOT(A-E) SCALE SAMPLES lo:hi:step   -> work/chase/TAG/SHOT/FFF.png
H="$(cd "$(dirname "$0")" && pwd -W)"; source "$H/../../../skills/vail/tools/env.sh"; export CS=$1 ANIM=${4:-0:999:1} LIST=$5; T="$H/../work/chase/${TAG:-c}/$1"; mkdir -p "$T"; T="$(cd "$T" && pwd -W)"
"$BLENDER" -b --factory-startup --python-exit-code 1 --python "$H/chase.py" -- "$T" $2 $3 "$H/../../../social/pinterest/night" > "$T/log.txt" 2>&1; grep -E 'Error|File .*line [0-9]+|^FRAME|out of memory' "$T/log.txt" | tail -${TAIL:-20}
