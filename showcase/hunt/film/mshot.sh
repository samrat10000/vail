#!/bin/bash
# TAG=m1 mshot.sh N SCALE SAMPLES [lo:hi:step] [list]   moving frames -> work/move/TAG/N/FFF.exr
H="$(cd "$(dirname "$0")" && pwd -W)"; source "$H/../../../skills/vail/tools/env.sh"; n=$1; export SHOT=$n ANIM=${4:-0:999:1} LIST=$5; T="$H/../work/move/${TAG:-m}/$n"; mkdir -p "$T"; T="$(cd "$T" && pwd -W)"
"$BLENDER" -b --factory-startup --python-exit-code 1 --python "$H/hunt.py" -- "$T" $2 $3 "$H/../../../social/pinterest/night" > "$T/log.txt" 2>&1; grep -E 'Error|File .*line [0-9]+|^FRAME|body parts|out of memory' "$T/log.txt" | tail -${TAIL:-12}
