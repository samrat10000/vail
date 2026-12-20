#!/bin/bash
# frames.sh SCALE SAMPLES WORKDIR shots...   Shot frames of THE LAST BOW. Builds the enemy first when WORKDIR/foe is missing.
H="$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)"; source ~/.claude/skills/vail/tools/env.sh; SC=$1; SA=$2; W=$3; shift 3; mkdir -p "$W/o"
[ -s "$W/foe/hero.blend" ] || bash "$VAIL/tools/hero.sh" "$H/../../../dist/models/Sentinel.glb" "$W/foe" "$H/vampire.json" "$H/vampire.py" | grep -E "Error|line|saved"
export VAIL_HERO="$W/foe/hero.blend"; "$BLENDER" -b --factory-startup --python "$H/fight.py" -- "$W" $SC $SA "$@" > "$W/log.txt" 2>&1; grep -E "Error|, line|DONE" "$W/log.txt"
printf "%s\n" "$@" | xargs -n 1 -P 3 "$PY" "$H/develop.py" "$W" "$W/o" 2>&1 | tail -n 20   # three grades at a time
