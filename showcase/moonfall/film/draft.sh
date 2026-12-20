#!/bin/bash
# draft.sh SCALE SAMPLES WORKDIR shots...   Blender pass, composite, contact sheet
set -e; H="$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)"; SC=$1; SA=$2; W=$3; shift 3
BL="${BLENDER:-/c/Program Files/Blender Foundation/Blender 4.5/blender.exe}"; PY="${PY:-python}"
[ -n "$SKIP3D" ] || { "$BL" -b --factory-startup --python "$H/scene.py" -- "$W" $SC $SA "$@" > "$W/log.txt" 2>&1; grep -E 'Error|line [0-9]+' "$W/log.txt" || true; }
"$PY" "$H/comp.py" "$W" "$W/out" "$@"
"$PY" "$H/sheet.py" "$W/out" "$W/sheet.png" 620 "$@"
