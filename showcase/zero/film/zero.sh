#!/bin/bash
# zero.sh WORKDIR [SAMPLES]   Build the Zero and take four studio pictures: WORKDIR/foe/hero.blend, WORKDIR/v.png
H="$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)"; LB="$H/../../lastbow/film"; source ~/.claude/skills/vail/tools/env.sh; W=$1; mkdir -p "$W/foe" "$W/p"; rm -f "$W"/p/*.png
[ -s "$H/tex/cocky.png" ] || "$PY" "$H/zero_paint.py" "$H/tex" 2048 cocky
"$BLENDER" -b --factory-startup --python "$VAIL/engine/hero/upgrade.py" -- "$H/../../../dist/models/Sentinel.glb" "$W/foe/hero.blend" --cfg "$H/zero.json" --extra "$H/zero.py" > "$W/log.txt" 2>&1; grep -E "Error|, line|zero:|saved" "$W/log.txt" | cut -c1-200
"$BLENDER" -b --factory-startup --python "$LB/portrait.py" -- "$W/foe/hero.blend" "$W/p" ${2:-48} > "$W/log2.txt" 2>&1; grep -E "Error|, line" "$W/log2.txt"; "$PY" "$VAIL/tools/sheet.py" strip "$W/p" "$W/v.png" 4
