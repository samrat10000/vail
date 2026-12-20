#!/bin/bash
# gaoler.sh WORKDIR [SCALE SAMPLES VIEW...]   Build the Gaoler (WORKDIR/foe/hero.blend), then take pictures into WORKDIR/p. Views are listed in look.py. SKIP=1 keeps the last build.
H="$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)"; source ~/.claude/skills/vail/tools/env.sh; W=$1; SC=$2; SA=$3; shift 3; mkdir -p "$W/foe" "$W/p"
[ -s "$H/tex/gaoler_stare.png" ] || "$PY" "$H/gaoler_paint.py" "$H/tex" 2048
[ -n "$SKIP" ] || { "$BLENDER" -b --factory-startup --python "$VAIL/engine/hero/upgrade.py" -- "$H/../../../../dist/models/Sentinel.glb" "$W/foe/hero.blend" --cfg "$H/gaoler.json" --extra "$H/gaoler.py" > "$W/log.txt" 2>&1; grep -E "Error|, line|gaoler:|saved" "$W/log.txt" | cut -c1-240; }
[ $# -eq 0 ] || { "$BLENDER" -b --factory-startup --python "$H/look.py" -- "$W/foe/hero.blend" "$W/p" $SC $SA "$@" > "$W/l.txt" 2>&1; grep -E "Error|, line" "$W/l.txt"; "$PY" "$VAIL/tools/sheet.py" strip "$W/p" "$W/v.png" 5; }
