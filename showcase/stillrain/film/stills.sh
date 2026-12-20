#!/bin/bash
# stills.sh SCALE SAMPLES WORKDIR shots...   Shot frames of STILL RAIN. Builds the hunter first when WORKDIR/foe is missing.
H="$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)"; source ~/.claude/skills/vail/tools/env.sh; SC=$1; SA=$2; W=$3; shift 3; mkdir -p "$W/o"
[ -s "$W/foe/hero.blend" ] || bash "$H/hunter.sh" "$W" 8
export VAIL_HERO="$W/foe/hero.blend"; "$BLENDER" -b --factory-startup --python "$H/still.py" -- "$W" $SC $SA "$@" > "$W/slog.txt" 2>&1; grep -E "Error|, line|HEAD MESH" "$W/slog.txt"
printf "%s\n" "$@" | xargs -n 1 -P 3 "$PY" "$H/grade.py" "$W" "$W/o" 2>&1 | grep -v done
