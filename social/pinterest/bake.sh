#!/bin/bash
# bake.sh girl|car|veil : builds the asset once for night/getaway.py
H="$(cd "$(dirname "$0")" && pwd -W)"; source "$H/../../skills/vail/tools/env.sh"; mkdir -p "$H/work/night/getaway"; T="$H/work/night/getaway/tmp_$1"; mkdir -p "$T"
WHAT=$1 "$BLENDER" -b --factory-startup --python "$H/night/getaway_bake.py" -- "$T" .5 16 "$H/night" > "$T/log.txt" 2>&1; grep -E 'Error|File .*line [0-9]+|^AT' "$T/log.txt" | tail -14
