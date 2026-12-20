#!/bin/bash
# reel.sh SCALE SAMPLES STEP WORKDIR shots...   Animate shots: Blender, composite, then drop the bulky EXRs.
# Finished frames are kept in WORKDIR/frames, so an interrupted run picks up where it stopped.
set -e; H="$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)"; SC=$1; SA=$2; ST=$3; W=$4; shift 4; CH=${CHUNK:-12}
BL="${BLENDER:-/c/Program Files/Blender Foundation/Blender 4.5/blender.exe}"; PY="${PY:-python}"; mkdir -p "$W/exr" "$W/frames"
for n in "$@"; do
  N=$("$PY" -c "import sys;sys.path.insert(0,r'$H');from timeline import *;print(round(DUR[$n]*FPS))")
  for ((a=0; a<N; a+=CH)); do
    L=""; b=$((a+CH<N ? a+CH : N)); for ((f=a; f<b; f+=ST)); do t=$(printf '%02d_%03d' $n $f); [ -s "$W/frames/$t.png" ] || L="$L $t"; done
    [ -n "$L" ] || continue
    free=$(df -Pm "$W" | awk 'NR==2{print $4}'); [ "$free" -gt 900 ] || { echo "stopped before shot $n frame $a: only $free MB free"; exit 3; }
    "$BL" -b --factory-startup --python "$H/scene.py" -- "$W/exr" $SC $SA $n:$ST:$a:$b > "$W/log_$n.txt" 2>&1; grep -E 'Error|line [0-9]+' "$W/log_$n.txt" || true
    ! grep -qE "No space left|Malloc returns null|denoiser configuration has failed" "$W/log_$n.txt" || { echo "stopped in shot $n frame $a: out of disk or memory"; exit 4; }
    "$PY" "$H/comp.py" "$W/exr" "$W/frames" $L > /dev/null
    for t in $L; do rm -f "$W/exr/$t.exr" "$W/exr/$t.json"; done
  done; echo "shot $n $(date +%T)"
done
