#!/bin/bash
# hero.sh IN.glb WORKDIR [hero.json] [extra.py]   Upgrade a character and make the before/after sheet. Result: WORKDIR/hero.blend
D="$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)"; source "$D/env.sh"; I="$1"; W="$2"; C=(); [ -n "$3" ] && C=(--cfg "$3"); mkdir -p "$W"; X=(); [ -n "$4" ] && X=(--extra "$4")
run() { "$BLENDER" -b -t "${THREADS:-0}" --factory-startup --python "$VAIL/engine/hero/upgrade.py" -- "$@" > "$W/log.txt" 2>&1; grep -E 'REPORT|Error|, line [0-9]+' "$W/log.txt"; }
[ -s "$W/before/4-hand.png" ] || { run "$I" "$W/raw.blend" "${C[@]}" --raw --views "$W/before"; rm -f "$W/raw.blend"; }
run "$I" "$W/hero.blend" "${C[@]}" "${X[@]}" --views "$W/after"; "$PY" "$D/sheet.py" pair "$W/before" "$W/after" "$W/before-after.png"
