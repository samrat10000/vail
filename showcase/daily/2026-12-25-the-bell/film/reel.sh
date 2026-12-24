#!/bin/bash
# reel.sh SCALE SAMPLES WORKDIR [SHOTS...]   Full render in chunks of CHUNK frames. Finished frames stay in WORKDIR/frames, so a stopped run resumes.
H="$(cd "$(dirname "$0")" && pwd)"; SC=$1; SA=$2; W=$3; shift 3; S="${@:-1 2 3 4 5}"; CH=${CHUNK:-12}; mkdir -p "$W/exr" "$W/frames"
PY="${PY:-python3}"; BL="${BLENDER:-$PY}"
for n in $S; do
  N=$("$PY" -c "import sys;sys.path.insert(0,'$H');import belltime as T;print(T.frames($n))")
  for ((a=0; a<N; a+=CH)); do
    b=$((a+CH<N ? a+CH : N)); L=""; for ((f=a; f<b; f++)); do t=$(printf '%02d_%03d' $n $f); [ -s "$W/frames/$t.png" ] || L="$L $t"; done
    [ -n "$L" ] || continue
    free=$(df -Pm "$W" | awk 'NR==2{print $4}'); [ "$free" -gt 1500 ] || { echo "stopped at shot $n frame $a: only $free MB free"; exit 3; }
    s=$(date +%s); "$BL" "$H/bell.py" -- "$W/exr" $SC $SA $n:1:$a:$b > "$W/log_${n}_$a.txt" 2>&1; grep -E 'Error|Traceback' "$W/log_${n}_$a.txt"
    "$PY" "$H/finish.py" "$W/exr" "$W/frames" $L 2>&1 | grep -E "Error|error"
    for t in $L; do rm -f "$W/exr/$t.exr" "$W/exr/$t.json"; done
    echo "shot $n frames $a-$b $(( ($(date +%s)-s)/(b-a) )) s/frame $(date -u +%T)"
  done
done
echo ALL DONE $(date -u +%T)
