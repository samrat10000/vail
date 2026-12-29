#!/bin/bash
# [CPU=1] [CROP=..] sit.sh SCALE SAMPLES WORKDIR [EV]
H="$(cd "$(dirname "$0")" && pwd -W)"; source "$H/../../skills/vail/tools/env.sh"; mkdir -p "$3"; W="$(cd "$3" && pwd -W)"
"$BLENDER" -b --factory-startup --python "$H/sit/scene.py" -- "$W" $1 $2 > "$W/log.txt" 2>&1; grep -E 'Error|line [0-9]+|DONE|^AT|^SEAT|Time:.*Saving' "$W/log.txt" | tail -12
"$PY" "$H/alley/comp.py" "$W/sit.exr" "$W/sit.png" ${4:-1}
