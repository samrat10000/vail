#!/bin/bash
# vampire.sh WORKDIR [SAMPLES]   Build the vampire and take four studio pictures: WORKDIR/foe/hero.blend, WORKDIR/v.png
H="$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)"; source ~/.claude/skills/vail/tools/env.sh; W=$1; mkdir -p "$W/foe" "$W/p"; rm -f "$W"/p/*.png
[ -s "$H/tex/face.png" ] && [ "$H/tex/face.png" -nt "$H/vampire_paint.py" ] || "$PY" "$H/vampire_paint.py" "$H/tex"
"$BLENDER" -b --factory-startup --python "$VAIL/engine/hero/upgrade.py" -- "$H/../../../dist/models/Sentinel.glb" "$W/foe/hero.blend" --cfg "$H/vampire.json" --extra "$H/vampire.py" > "$W/log.txt" 2>&1; grep -E "Error|, line|vampire:|saved" "$W/log.txt" | cut -c1-200
"$BLENDER" -b --factory-startup --python "$H/portrait.py" -- "$W/foe/hero.blend" "$W/p" ${2:-64} > "$W/log2.txt" 2>&1; grep -E "Error|, line" "$W/log2.txt"; "$PY" "$VAIL/tools/sheet.py" strip "$W/p" "$W/v.png" 4
