#!/bin/bash
# episode.sh OUT.mp4 [FIRST LAST]   joins restyled clips (work/r5v) with the real-sound mixes (work/audio6) and subtitles. Missing clips stop it
cd "$(dirname "$0")"; source ../../../skills/vail/tools/env.sh; O="$(cd "$(dirname "$1")" && pwd -W)/$(basename "$1")"; C=../work/r5v; G=../work/r5v-graded; mkdir -p $G; N=ep$$
export OPEN=${OPEN:-1}; if [ $OPEN = 1 ]; then F1=1J AU=audio7; else F1=1A AU=audio5; fi; export F1 AU; A=${2:-$F1} B=${3:-10E} "$PY" - <<'P' | tr -d '\r' > $G/$N.f
import shots, os; on=0
for q in shots.SH:
    on = on or q['id']==os.environ['A']
    if on: print(q['id'], round((q['t0']+q['d'])*24)-round(q['t0']*24), q['t0'], q['d'])
    if q['id']==os.environ['B']: break
P
T0=$(head -1 $G/$N.f | cut -d' ' -f3); T1=$(tail -1 $G/$N.f | awk '{print $3+$4}'); D=$(awk "BEGIN{print $T1-$T0}"); : > $G/$N.txt; miss=
while read -r i n t d; do [ -f $C/$i.mp4 ] || miss="$miss $i"; done < $G/$N.f; [ -z "$miss" ] || { echo "MISSING$miss"; rm $G/$N.*; exit 1; }
while read -r i n t d; do [ $G/$i.mp4 -nt $C/$i.mp4 ] || ffmpeg -v error -y -i $C/$i.mp4 -vf "fps=24,tpad=stop_mode=clone:stop_duration=1" -frames:v $n -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p $G/$i.mp4 </dev/null; echo "file '$i.mp4'" >> $G/$N.txt; done < $G/$N.f
"$PY" - $G/$N.wav <<'P'
import wave, sys, shots, os; F1=os.environ['F1']; D6='../work/audio6o/' if os.environ['OPEN']=='1' else '../work/audio6/'
T={q['id']:q['t0'] for q in shots.SH}; o=wave.open(sys.argv[1],'wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(44100); n=0
for f,i in (('ep-a',os.environ['F1']),('ep-b','7A'),('scene','9H'),('ep-c','10A')):
    w=wave.open(D6+f+'.wav'); assert w.getframerate()==44100 and w.getnchannels()==2; s=round(T[i]*44100)
    if s>n: o.writeframes(bytes(4*(s-n))); n=s
    w.setpos(max(0,n-s)); d=w.readframes(w.getnframes()); nx={F1:'7A','7A':'9H','9H':'10A'}.get(i)
    if nx: d=d[:4*(round(T[nx]*44100)-n)]
    o.writeframes(d); n+=len(d)//4
o.close()
P
grep -vE ",(Info|Mus)," ../work/$AU/rough.ass > $G/$N.ass; cd $G
ffmpeg -v error -y -f concat -safe 0 -i $N.txt -ss $T0 -t $D -i $N.wav -vf "scale=1280:720:flags=lanczos,setpts=PTS+$T0/TB,ass=$N.ass,setpts=PTS-STARTPTS" -r 24 -c:v libx264 -crf ${CRF:-23} -preset medium -maxrate ${MAX:-1500k} -bufsize 3000k -pix_fmt yuv420p -c:a aac -b:a 160k -t $D -movflags +faststart "$O"; rm $N.*; ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$O"
