#!/bin/bash
# TAG=a board.sh SCALE SAMPLES N...   frames one after another, then one sheet
cd "$(dirname "$0")"; sc=$1; sa=$2; shift 2; for n in "$@"; do echo "== $n"; timeout 240 bash shot.sh $n $sc $sa; done
/c/Users/cross/.cache/vail/venv/Scripts/python.exe - ${TAG:-a} <<'PY'
import sys, os; from PIL import Image, ImageDraw, ImageFont
T = '../work/shots/'+sys.argv[1]; F = ImageFont.truetype('C:/Windows/Fonts/impact.ttf', 44); fs = [n for n in range(1, 15) if os.path.exists(f'{T}/{n}.png')]; w, h = 360, 640; o = Image.new('RGB', (w*7, h*((len(fs)+6)//7)))
for i, n in enumerate(fs): im = Image.open(f'{T}/{n}.png').convert('RGB').resize((w-4, h-4), Image.LANCZOS); ImageDraw.Draw(im).text((10, 4), str(n), font=F, fill='white', stroke_width=3, stroke_fill='black'); o.paste(im, (i%7*w, i//7*h))
o.save(T+'/sheet.jpg', quality=90)
PY
