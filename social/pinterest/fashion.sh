#!/bin/bash
# [CPU=1] fashion.sh SCALE SAMPLES WORKDIR LOOK... [full|bust]   Looks: A Veil as shipped, B street, C full look.
H="$(cd "$(dirname "$0")" && pwd -W)"; source "$H/../../skills/vail/tools/env.sh"; SC=$1; SA=$2; W=$3; shift 3; mkdir -p "$W"; W="$(cd "$W" && pwd -W)"
for n in sleeve_L sleeve_R denim_L denim_R; do [ -f "$H/fashion/tex/$n.png" ] || "$PY" "$H/fashion/print.py" $n & done; wait
"$BLENDER" -b --factory-startup --python "$H/fashion/scene.py" -- "$W" $SC $SA 38 "$@" > "$W/log.txt" 2>&1; grep -E 'Error|line [0-9]+|DONE' "$W/log.txt"
