#!/bin/bash
# FOE=A VIEW=full [GPU=1] foe.sh SCALE SAMPLES   one enemy picture -> work/foes/FOE-VIEW/out.exr and .png
H="$(cd "$(dirname "$0")" && pwd -W)"; source "$H/../../../skills/vail/tools/env.sh"; T="$H/../work/foes/$FOE-${VIEW:-full}"; mkdir -p "$T"
"$BLENDER" -b --factory-startup --python-exit-code 1 --python "$H/foes.py" -- "$T" $1 $2 "$H/../../../social/pinterest/night" > "$T/log.txt" 2>&1; grep -E 'Error|line [0-9]+|^DONE|^AT' "$T/log.txt" | tail -8
[ -s "$T/out.exr" ] && "$PY" "$H/../../../social/pinterest/night/grade.py" "$T/out.exr" "$H/../work/foes/$FOE-${VIEW:-full}.png" ${EV:-1.0} bloom=.7 sat=1.12 con=.35 grain=.8
