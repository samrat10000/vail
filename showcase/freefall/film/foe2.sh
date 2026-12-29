#!/bin/bash
# FOE=A VIEW=full [GPU=1] foe.sh SCALE SAMPLES   one enemy picture -> work/foes/FOE-VIEW/out.exr and .png
H="$(cd "$(dirname "$0")" && pwd -W)"; source "$H/../../../skills/vail/tools/env.sh"; T="$H/../work/foes2/$FOE-${VIEW:-full}"; mkdir -p "$T"
"$BLENDER" -b --factory-startup --python-exit-code 1 --python "$H/foes2.py" -- "$T" $1 $2 "$H/../../../social/pinterest/night" > "$T/log.txt" 2>&1; grep -E 'Error|line [0-9]+|^DONE|^AT' "$T/log.txt" | tail -8
[ -s "$T/out.exr" ] && "$PY" "$H/foe_comp.py" "$T" "$H/../work/foes2/$FOE-${VIEW:-full}.png"
