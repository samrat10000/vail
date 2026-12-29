#!/bin/bash
# [TAG=m1] [FPS=12] [EVERY=1] [SPAN=a:b] move.sh SCALE SAMPLES N...   renders shots in motion on the GPU; finished pictures land in work/move/TAG/p
H="$(cd "$(dirname "$0")" && pwd -W)"; source "$H/../../../skills/vail/tools/env.sh"; sc=$1; sa=$2; shift 2; export ANIM=1 GPU=${GPU-1} FPS=${FPS:-12}; T="$H/../work/move/${TAG:-m1}"; mkdir -p "$T/p"; T="$(cd "$T" && pwd -W)"
for n in "$@"; do export SHOT=$n; [ $n = 8 ] && export F0=-15 || export F0=-4; mkdir -p "$T/$n"; rm -f "$T/$n/ALL"; NC=${NC:-1}; c=""; for k in $(seq 0 $((NC-1))); do PART=$NC,$k "$PY" "$H/ff_comp.py" "$T/$n" "$T/p" > "$T/$n/comp$k.txt" 2>&1 & c="$c $!"; done
"$BLENDER" -b --factory-startup --python-exit-code 1 --python "$H/ff.py" -- "$T/$n" $sc $sa "$H/../../../social/pinterest/night" > "$T/$n/log.txt" 2>&1 || grep -E 'Error|line [0-9]+' "$T/$n/log.txt" | tail -4; grep MOVED "$T/$n/log.txt"; touch "$T/$n/ALL"; for x in $c; do wait $x || tail -n 2 "$T/$n"/comp*.txt; done; done
