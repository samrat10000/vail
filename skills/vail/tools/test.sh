#!/bin/bash
# test.sh FILM WORK SHOT FROM TO [STEP=3] [SCALE=.3]   Quick moving test, 14 samples. WORK/mSHOT/f holds the frames, WORK/sSHOT.png the sheet.
# CPU=1 runs it without the graphics card, next to a full render.
D="$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)"; source "$D/env.sh"; F="$(cd "$1" && pwd -W 2>/dev/null || pwd)"; W="$2/m$3"; n=$3; st=${6:-3}; mkdir -p "$W/f"; W="$(cd "$W" && pwd -W 2>/dev/null || pwd)"
R=$F/render.py; [ -f "$R" ] || R=$F/scene.py; G=$F/finish.py; [ -f "$G" ] || G=$F/comp.py
"$BLENDER" -b -t "$([ -n "$CPU" ] && echo 7 || echo 0)" --factory-startup --python "$R" -- "$W" "${7:-.3}" 14 "$n:$st:$4:$5" > "$W/log.txt" 2>&1; grep -E 'Error|, line [0-9]+' "$W/log.txt"
L=$(for ((i=$4;i<$5;i+=st)); do printf '%02d_%03d ' $n $i; done); AA=1 "$PY" "$G" "$W" "$W/f" $L 2>&1 | grep -iE error; for t in $L; do rm -f "$W/$t.exr" "$W/$t.json"; done
"$PY" "$D/sheet.py" strip "$W/f" "$2/s$n.png"
