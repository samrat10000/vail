"""Storyboard sheet: every shot's still with its number, time and what happens.  python3 board.py DIR OUT.png"""
import sys, importlib.util, textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ME = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location('mlshots', ME/'shots.py'); SH = importlib.util.module_from_spec(sp); sp.loader.exec_module(SH)
D = Path(sys.argv[1]); OUT = sys.argv[2]
def _f(names, n):
    for f in names:
        try: return ImageFont.truetype(f, n)
        except OSError: pass
    return ImageFont.load_default()
F = lambda n: _f(('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 'C:/Windows/Fonts/arialbd.ttf'), n)
R = lambda n: _f(('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 'C:/Windows/Fonts/arial.ttf'), n)
w, cols = 300, 7; h = w*16//9; cap = 175; pad = 14; top = 90
ns = sorted(SH.S); rows = -(-len(ns)//cols)
m = Image.new('RGB', (cols*(w+pad)+pad, top + rows*(h+cap+pad)), (12, 13, 17)); d = ImageDraw.Draw(m)
d.text((pad, 22), 'MIRROR LAKE  shot frames', font=F(40), fill=(235, 238, 245))
d.text((pad+650, 36), f'Kitsune  |  {max(v["t0"]+v["dur"] for v in SH.S.values()):.1f} s  |  1080x1920, 24 fps, silent', font=R(22), fill=(150, 160, 175))
for i, n in enumerate(ns):
    s = SH.S[n]; x = pad + i % cols*(w+pad); y = top + i//cols*(h+cap+pad)
    im = Image.open(D/f'shot_{n:02}.png').convert('RGB').resize((w, h), Image.LANCZOS); m.paste(im, (x, y))
    d.text((x+10, y+8), f'{n}', font=F(34), fill='white', stroke_width=3, stroke_fill='black')
    a, b = s['t0'], s['t0']+s['dur']; d.text((x, y+h+8), f"{s['name'].replace('-', ' ').upper()}", font=F(19), fill=(235, 238, 245))
    d.text((x, y+h+32), f'{a:.1f} - {b:.1f} s', font=R(16), fill=(140, 170, 210))
    for j, line in enumerate(textwrap.wrap(s['note'], 34)[:6]): d.text((x, y+h+54+j*19), line, font=R(14), fill=(185, 190, 200))
m.save(OUT); print(OUT, m.size)
