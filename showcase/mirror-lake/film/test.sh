#!/bin/bash
# Low-res moving test of the whole reel.  bash test.sh WORK [SCALE] [SAMPLES] [STEP]
# Renders every STEP-th frame of every shot, develops them, numbers each frame with its shot, and cuts test.mp4 at 24 fps.
set -e
HERE=$(cd "$(dirname "$0")" && { pwd -W 2>/dev/null || pwd; }); W=${1:-/tmp/ml/test}; SC=${2:-.25}; SA=${3:-8}; ST=${4:-2}
mkdir -p "$W/raw" "$W/seq"
PY=${PY:-python3}
SHOTS=$("$PY" -c "import importlib.util as u; s=u.spec_from_file_location('s','$HERE/shots.py'); m=u.module_from_spec(s); s.loader.exec_module(m); print(' '.join(str(n) for n in sorted(m.S)))")
for n in $SHOTS; do
  if [ -n "$BLENDER" ]; then RUN=("$BLENDER" -b --factory-startup --python "$HERE/film.py" --); else RUN=(python3 "$HERE/film.py"); fi
  "${RUN[@]}" "$W/raw" "$SC" "$SA" "$n:$ST" > "$W/raw/log$n.txt" 2>&1 || { echo "shot $n failed"; tail -5 "$W/raw/log$n.txt"; }
  echo "shot $n done"
done
"$PY" - "$W" "$ST" "$HERE" <<'EOF'
import sys, glob, os, importlib.util
from PIL import Image, ImageDraw, ImageFont
W, ST, HERE = sys.argv[1], int(sys.argv[2]), sys.argv[3]
sys.path.insert(0, HERE); from develop import develop
import numpy as np
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 14)
except OSError:
    try: F = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 14)
    except OSError: F = ImageFont.load_default()
L = sorted(glob.glob(f'{W}/raw/[0-9][0-9]_[0-9][0-9][0-9].png')); k = 0
for p in L:
    n = int(os.path.basename(p)[:2]); a = np.asarray(Image.open(p).convert('RGB'), 'f4')/255
    im = Image.fromarray(develop(a, k)); d = ImageDraw.Draw(im); d.text((6, 4), str(n), font=F, fill='white', stroke_width=2, stroke_fill='black')
    for _ in range(ST): im.save(f'{W}/seq/{k:05}.png'); k += 1
print('frames', k)
EOF
ffmpeg -y -loglevel error -framerate 24 -i "$W/seq/%05d.png" -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" -c:v libx264 -pix_fmt yuv420p -crf 18 "$W/test.mp4"
echo "$W/test.mp4"
