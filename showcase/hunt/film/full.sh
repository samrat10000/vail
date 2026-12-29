#!/bin/bash
# full.sh TAG SCALE SAMPLES OUT.mp4 [crf]   render (resumes), finish on 3 workers, join
cd "$(dirname "$0")"; source ../../../skills/vail/tools/env.sh; W=../work/chase/$1; TAG=$1 TAIL=1 bash chase.sh T $2 $3 0:636:1 || exit 1; for k in 0 1 2; do PART=3,$k "$PY" ccomp.py $W/T $W/R & done; wait; n=$(ls $W/R/*.png | wc -l); echo "frames $n"; [ $n = 636 ] || exit 2
ffmpeg -v error -y -framerate 24 -i $W/R/%03d.png -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" -c:v libx264 -crf ${5:-18} -preset slow -pix_fmt yuv420p -movflags +faststart $4 && ls -la $4
