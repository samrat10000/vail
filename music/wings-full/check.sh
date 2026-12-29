#!/bin/bash
# render both versions and check them (CPU only)
cd "$(dirname "$0")"; S="C:/Users/cross/AppData/Local/Temp/claude/s/621387043284/scratchpad"; P=/c/Users/cross/.cache/vail/venv/Scripts/python.exe
export CUDA_VISIBLE_DEVICES="" HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=2
$P wings_full.py > "$S/full.txt" 2>&1; tail -4 "$S/full.txt" | cut -c1-220; command grep -E 'Error|limiter|parts|bar +(0|1|5|8|12|15|17|22|25|26|28|33|35|36) ' "$S/full.txt" | cut -c1-210
for n in full guitar; do ffmpeg -v error -y -i wings-$n.wav -b:a 320k wings-$n.mp3 & done; wait
$P -I "$S/bal.py" "$S/ref/wings.wav,0,17.5" wings-full.wav,3.75,33 wings-full.wav,101.25,131 wings-guitar.wav,64,92
for n in full guitar; do ffmpeg -hide_banner -nostats -i wings-$n.wav -af silencedetect=n=-45dB:d=0.15,ebur128=peak=true -f null - 2>&1 | command grep -E 'silence_end|^ +(I|LRA|Peak):' | sed 's/.*silence_end/silence_end/'; done
c(){ ffmpeg -v error -y -ss $3 -t $4 -i wings-$2.wav "$S/$1.wav"; }; c c1 full 64 22; c c2 guitar 64 22; c c3 full 93.8 7; c c4 guitar 3.8 28; c c5 guitar 34 14
D(){ for f in "$@"; do r=$(timeout 100 /c/Users/cross/studio/_tools/earshot/earshot_venv/Scripts/python.exe -m earshot describe "$S/$f.wav" 2>/dev/null | command grep -E '^unvalidated hints \(|^audioset' | cut -c1-330); echo "== $f
$r" > "$S/$f.txt"; done; }; D c1 c2 & D c3 c4 c5 & wait; cat "$S"/c[1-5].txt
