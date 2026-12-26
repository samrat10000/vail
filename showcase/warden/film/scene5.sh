#!/bin/bash
# scene5.sh OUT.mp4   joins the restyled scene 9H to 11R: exact clip lengths, subtitles, new sound (work/audio5)
cd "$(dirname "$0")"; source ../../../skills/vail/tools/env.sh; O="$(cd "$(dirname "$1")" && pwd -W)/$(basename "$1")"; C=../work/r5v; G=../work/r5v-graded; mkdir -p $G
"$PY" - <<'P' | tr -d '\r' > $G/f.txt
import shots; on=0
for q in shots.SH:
    on = on or q['id']=='9H'
    if on: print(q['id'], round((q['t0']+q['d'])*24)-round(q['t0']*24), q['t0'])
    if q['id']=='11R': break
P
T0=$(head -1 $G/f.txt | cut -d' ' -f3); : > $G/list.txt
while read -r i n t; do [ -f $C/$i.mp4 ] || { echo "MISSING $i"; exit 1; }; [ $G/$i.mp4 -nt $C/$i.mp4 ] || ffmpeg -v error -y -i $C/$i.mp4 -vf "fps=24,tpad=stop_mode=clone:stop_duration=1" -frames:v $n -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p $G/$i.mp4 </dev/null; echo "file '$i.mp4'" >> $G/list.txt; done < $G/f.txt
cp ../work/audio5/rough.ass $G/c0.ass; grep -vE ",(Info|Mus)," $G/c0.ass > $G/c.ass; cp ../work/audio5/mix.wav $G/; cd $G
ffmpeg -v error -y -f concat -safe 0 -i list.txt -ss $T0 -t 123.7 -i mix.wav -vf "scale=1280:720:flags=lanczos,setpts=PTS+$T0/TB,ass=c.ass,setpts=PTS-STARTPTS" -r 24 -c:v libx264 -crf 22 -preset medium -maxrate 1500k -bufsize 3000k -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart "$O"; rm mix.wav; ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$O"
