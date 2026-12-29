#!/bin/bash
# [TAG=test] [VAR=value ...] options.sh KIND SCALE SAMPLES [comp keys...]   CPU option picture -> work/KIND/TAG/out.png
H="$(cd "$(dirname "$0")" && pwd -W)"; source "$H/../../../skills/vail/tools/env.sh"; export KIND=$1; W="$H/../work/$1/${TAG:-test}"; mkdir -p "$W"; W="$(cd "$W" && pwd -W)"; s=$2; m=$3; k=$1; shift 3
"$BLENDER" -b --factory-startup --python "$H/options.py" -- "$W" $s $m "$H/../../../social/pinterest/night" > "$W/log.txt" 2>&1; grep -E 'Error|File .*line [0-9]+|DONE|^AT' "$W/log.txt" | tail -12
"$PY" "$H/comp.py" $k "$W/out.exr" "$W/out.png" "$@"
