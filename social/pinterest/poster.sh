#!/bin/bash
# [CROP=x0,y0,x1,y1] [TAG=fin] poster.sh NAME SCALE SAMPLES [EV] [grade keys...]   -> work/night/NAME/TAG/out.png
H="$(cd "$(dirname "$0")" && pwd -W)"; source "$H/../../skills/vail/tools/env.sh"; n=$1; s=$2; m=$3; shift 3; W="$H/work/night/$n/${TAG:-test}"; mkdir -p "$W"
"$BLENDER" -b --factory-startup --python "$H/night/$n.py" -- "$W" $s $m "$H/night" > "$W/log.txt" 2>&1; grep -E 'Error|File .*line [0-9]+|DONE|^AT' "$W/log.txt" | tail -12
G="$H/night/grade.py"; [ -f "$H/night/$n.comp.py" ] && G="$H/night/$n.comp.py"; "$PY" "$G" "$W/out.exr" "$W/out.png" ${@:-1}
