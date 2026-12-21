"""python3 sheet.py NAME REFGLOB PICDIR OUT.png [title]"""
import sys, glob
from PIL import Image, ImageDraw, ImageFont
F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
name, rg, pd, out = sys.argv[1:5]; title = sys.argv[5] if len(sys.argv) > 5 else name
ref = Image.open(glob.glob(rg)[0]).convert('RGB')
P = [('Reference', ref)]+[(n, Image.open(f'{pd}/{k}.png').convert('RGB')) for n, k in [('Front', 'front'), ('Three-quarter', 'q34'), ('Back', 'back'), ('Close', 'face')]]
H = 900; ims = [(n, i.resize((int(i.width*H/i.height), H))) for n, i in P]
rows = [ims[:3], ims[3:]]; W = max(sum(i.width for _, i in r)+12*(len(r)+1) for r in rows)
o = Image.new('RGB', (W, 2*(H+60)+80), (14, 14, 16)); d = ImageDraw.Draw(o); d.text((14, 14), title, fill=(240, 240, 240), font=F(48)); y = 80
for r in rows:
    x = 12
    for n, i in r: o.paste(i, (x, y+50)); d.text((x+6, y+6), n, fill=(255, 255, 255), font=F(36)); x += i.width+12
    y += H+60
o.save(out)
