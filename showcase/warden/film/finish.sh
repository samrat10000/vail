#!/bin/bash
# finish.sh CLIPS OUT.mp4   lifts the dark shaft shots, builds the sound for the present timing, joins everything, checks it and makes a phone copy
cd "$(dirname "$0")"; source ../../../skills/vail/tools/env.sh; C="$1"; O="$2"; G="$C-graded"; mkdir -p "$G"
"$PY" -c "import shots; print(' '.join(q['id'] for q in shots.SH if q['sets'] == ['deep'] or q['sets'] == 'deep'))" | tr -d '\r' > "$G/lift.txt"; echo "lift: $(cat "$G/lift.txt")"
"$PY" -c "import shots; [print(q['id'], round((q['t0']+q['d'])*24)-round(q['t0']*24)) for q in shots.SH]" | tr -d '\r' > "$G/frames.txt"
for f in "$C"/*.mp4; do n=$(basename "$f"); case "$n" in *part*) continue;; esac; [ "$G/$n" -nt "$f" ] && continue
  V=null; grep -qw "${n%.mp4}" "$G/lift.txt" && V="curves=all='0/0 0.06/0.10 0.25/0.38 0.6/0.72 1/1'"
  N=$(grep -w "^${n%.mp4}" "$G/frames.txt" | cut -d' ' -f2); [ -z "$N" ] && continue
  ffmpeg -v error -y -i "$f" -vf "$V,fps=24,tpad=stop_mode=clone:stop_duration=1" -frames:v $N -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p "$G/$n" < /dev/null; done
"$PY" sound.py ../work/audio4 | tail -1; grep -vE ",(Info|Mus)," ../work/audio4/rough.ass > ../work/audio4/c.ass && mv ../work/audio4/c.ass ../work/audio4/rough.ass; bash cut.sh "$G" ../work/audio4 "$O"
