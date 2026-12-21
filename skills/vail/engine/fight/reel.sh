#!/bin/bash
# reel.sh SCALE SAMPLES STEP WORKDIR SHOT[:FROM:TO]...   The moving film, in chunks. Finished frames stay in WORKDIR/frames, so a stopped run resumes. A file WORKDIR/pause holds it between chunks.
H="$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)"; source ~/.claude/skills/vail/tools/env.sh; SC=$1; SA=$2; ST=$3; W=$4; shift 4; CH=${CHUNK:-24}; mkdir -p "$W/exr" "$W/frames"
export VAIL_HERO="${FOE:-$H/../models/Vampire.blend}"
for s in "$@"; do
  IFS=: read -r n A Z <<< "$s"; N=$("$PY" -c "import sys;sys.path.insert(0,r'$H');import film;print(film.frames($n))" | tr -d '\r'); A=${A:-0}; Z=${Z:-$N}
  for ((a=A; a<Z; a+=CH)); do for try in 1 2; do
    L=""; b=$((a+CH<Z ? a+CH : Z)); for ((f=a; f<b; f+=ST)); do t=$(printf '%02d_%03d' $n $f); [ -s "$W/frames/$t.png" ] || L="$L $t"; done; [ -n "$L" ] || break
    while [ -e "$W/pause" ]; do sleep 5; done
    free=$(df -Pm "$W" | awk 'NR==2{print $4}'); [ "$free" -gt 900 ] || { echo "stopped before shot $n frame $a: only $free MB free"; exit 3; }
    first=$(echo $L | awk '{print $1}'); fa=$((10#${first#*_}))
    "$PY" "$H/faces.py" keys $n $fa $b $ST | tr -d '\r' | xargs -n 4 -P 5 "$PY" "$H/faces.py" paint "$W/faces" ${FACEPX:-1536}
    "$BLENDER" -b --factory-startup --python "$H/motion.py" -- "$W/exr" $SC $SA $n:$ST:$fa:$b > "$W/log_$n.txt" 2>&1; grep -E 'Error|, line [0-9]+' "$W/log_$n.txt"
    echo $L | xargs -n 8 -P 3 "$PY" "$H/develop.py" "$W/exr" "$W/frames" film 2>&1 | grep -E "Error|error"
    for t in $L; do rm -f "$W/exr/$t.exr" "$W/exr/$t.json"; done
  done; done; echo "shot $n $(date +%T)"
done
