#!/bin/bash
# cvtry.sh SCALE SAMPLES 'json' 'json' ... : cover variants of shot 9 side by side -> work/shots/cover/v.jpg
S=$1; Q=$2; shift 2; n=0; for o in "$@"; do rm -f ../work/shots/cv$n/9.png ../work/shots/cv$n/9/out.exr; OV="$o" TAG=cv$n TH=3 bash shot.sh 9 $S $Q & n=$((n+1)); done; wait
/c/Users/cross/.cache/vail/venv/Scripts/python.exe -c "
from PIL import Image
o=Image.new('RGB',(500*$n,880)); [o.paste(Image.open(f'../work/shots/cv{n}/9.png').convert('RGB').resize((495,880),3),(n*500,0)) for n in range($n)]; o.save('../work/shots/cover/v.jpg')"
