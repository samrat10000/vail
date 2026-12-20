#!/bin/bash
# reel.sh SCALE SAMPLES STEP WORKDIR shots...   Animate shots in small chunks. Finished frames stay in WORKDIR/frames, so a stopped run resumes.
H="$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)"; SC=$1; SA=$2; ST=$3; W=$4; shift 4; CH=${CHUNK:-24}; mkdir -p "$W/exr" "$W/frames"
BL="${BLENDER:-/c/Program Files/Blender Foundation/Blender 4.5/blender.exe}"; PY="${PY:-python}"
for n in "$@"; do
  N=$("$PY" -c "import sys;sys.path.insert(0,r'$H');from flight import *;print(round(DUR[$n]*FPS))" | tr -d '\r')
  for ((a=0; a<N; a+=CH)); do
    for try in 1 2; do
      L=""; b=$((a+CH<N ? a+CH : N)); for ((f=a; f<b; f+=ST)); do t=$(printf '%02d_%03d' $n $f); [ -s "$W/frames/$t.png" ] || L="$L $t"; done
      [ -n "$L" ] || break
      free=$(df -Pm "$W" | awk 'NR==2{print $4}'); [ "$free" -gt 1500 ] || { echo "stopped before shot $n frame $a: only $free MB free"; exit 3; }
      "$BL" -b --factory-startup --python "$H/render.py" -- "$W/exr" $SC $SA $n:$ST:$a:$b > "$W/log_$n.txt" 2>&1; grep -E 'Error|, line [0-9]+' "$W/log_$n.txt"
      "$PY" "$H/finish.py" "$W/exr" "$W/frames" $L 2>&1 | grep -E "Error|error"
      for t in $L; do rm -f "$W/exr/$t.exr" "$W/exr/$t.json"; done
    done
  done; echo "shot $n $(date +%T)"
done
