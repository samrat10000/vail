#!/bin/bash
# sr.sh TAG SCALE SAMPLES FRAMES(lo:hi:step or list)   render and grade STILL RAIN -> work/TAG/{T,R}. Resumes.
H="$(cd "$(dirname "$0")" && pwd -W)"; source "$H/../../../skills/vail/tools/env.sh"; W="$H/../work/$1"; mkdir -p "$W/T" "$W/R"; W="$(cd "$W" && pwd -W)"; export VAIL_HERO="$H/../models/Hunter.blend" FRAMES="$4"
"$BLENDER" -b --factory-startup --python-exit-code 1 --python "$H/srmotion.py" -- "$W/T" $2 $3 > "$W/log.txt" 2>&1; grep -E "Error|, line [0-9]+|FACE NODES|^FRAME|^bodies|^rain|out of memory" "$W/log.txt" | tail -${TAIL:-14}
for k in 0 1 2; do PART=3,$k "$PY" "$H/srgrade.py" "$W/T" "$W/R" & done; wait
