#!/bin/bash
# MIRROR LAKE full render. Resumes where it stopped: frames that exist are kept.
#   source skills/vail/tools/env.sh
#   GPU=OPTIX bash showcase/mirror-lake/film/render.sh WORK [SCALE] [SAMPLES] [SHOT...]
# WORK/frames/NN_FFF.png  raw 16-bit frames, one folder for the whole reel
# WORK/print/NNNNN.png     developed frames in cut order
# WORK/mirror-lake.mp4     1080x1920, 24 fps, silent        WORK/mirror-lake-720p.mp4  phone copy
set -e
HERE=$(cd "$(dirname "$0")" && { pwd -W 2>/dev/null || pwd; }); W=${1:?work folder}; SC=${2:-1}; SA=${3:-128}; shift $(( $# > 3 ? 3 : $# )) || true
: "${BLENDER:?run: source skills/vail/tools/env.sh}"; PY=${PY:-python3}
SHOTS=${*:-$("$PY" -c "import importlib.util as u; s=u.spec_from_file_location('s',r'$HERE/shots.py'); m=u.module_from_spec(s); s.loader.exec_module(m); print(' '.join(str(n) for n in sorted(m.S)))")}
mkdir -p "$W/frames" "$W/print"
for n in $SHOTS; do
  echo "shot $n"
  SKIP=1 "$BLENDER" -b --factory-startup --python "$HERE/film.py" -- "$W/frames" "$SC" "$SA" "$n" > "$W/frames/log$n.txt" 2>&1 \
    || { echo "shot $n stopped, see $W/frames/log$n.txt"; tail -5 "$W/frames/log$n.txt"; exit 1; }
done
"$PY" - "$W" "$HERE" <<'EOF'
import sys, glob, os
sys.path.insert(0, sys.argv[2]); from develop import develop
import numpy as np
from PIL import Image
W = sys.argv[1]; L = sorted(glob.glob(os.path.join(W, 'frames', '[0-9][0-9]_[0-9][0-9][0-9].png')))
for k, p in enumerate(L):
    o = os.path.join(W, 'print', f'{k:05}.png')
    if os.path.exists(o): continue
    Image.fromarray(develop(np.asarray(Image.open(p).convert('RGB'), 'f4')/255, k)).save(o)
print('developed', len(L), 'frames')
EOF
ffmpeg -y -loglevel error -framerate 24 -i "$W/print/%05d.png" -c:v libx264 -preset slow -crf 14 -pix_fmt yuv420p -movflags +faststart "$W/mirror-lake.mp4"
ffmpeg -y -loglevel error -i "$W/mirror-lake.mp4" -vf scale=720:1280 -c:v libx264 -crf 22 -pix_fmt yuv420p -movflags +faststart "$W/mirror-lake-720p.mp4"
echo "$W/mirror-lake.mp4"
