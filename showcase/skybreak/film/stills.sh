#!/bin/bash
# stills.sh SCALE SAMPLES AA WORKDIR OUTDIR shots...   Blender pass, then sky, for each shot
set -e; H="$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)"; SC=$1; SA=$2; export AA=$3; W=$4; O=$5; shift 5; mkdir -p "$W" "$O"
BL="${BLENDER:-/c/Program Files/Blender Foundation/Blender 4.5/blender.exe}"; PY="${PY:-python}"
"$BL" -b --factory-startup --python "$H/render.py" -- "$W" $SC $SA "$@" > "$W/log.txt" 2>&1 || true; grep -E 'Error|, line [0-9]+' "$W/log.txt" || true
"$PY" "$H/finish.py" "$W" "$O" "$@"
