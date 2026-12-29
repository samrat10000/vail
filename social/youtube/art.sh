#!/bin/bash
# art.sh SCALE SAMPLES WORKDIR SHOT...   21 = banner, 22 = profile picture. Waits until no other Blender is running.
H="$(cd "$(dirname "$0")" && pwd -W)"; source "$H/../../skills/vail/tools/env.sh"; SC=$1; SA=$2; W=$3; shift 3; mkdir -p "$W"; W="$(cd "$W" && pwd -W)"
[ -n "$CPU" ] || while tasklist | grep -qi blender.exe; do sleep 5; done
for n in "$@"; do
  "$BLENDER" -b --factory-startup --python "$H/film/scene.py" -- "$W" $SC $SA $n > "$W/log_$n.txt" 2>&1; grep -E 'Error|line [0-9]+' "$W/log_$n.txt"
  "$PY" "$H/film/comp.py" "$W" "$W" $n
done
