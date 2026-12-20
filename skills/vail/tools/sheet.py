"""Review pictures.
sheet.py strip FRAMES OUT [COLS]                  every frame of a folder, in order, numbered
sheet.py reel FRAMES OUT SHOT...                  twelve moments per shot, one row each, in cut order
sheet.py options DIR OUT LETTER "name" "name"...  labelled choices: P1 name, P2 name
sheet.py pair BEFORE AFTER OUT                    model before (top) and after (bottom)
"""
import sys, re, glob
from PIL import Image, ImageDraw, ImageFont
def font(n):
    for f in ('C:/Windows/Fonts/arialbd.ttf', '/System/Library/Fonts/Supplemental/Arial Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'):
        try: return ImageFont.truetype(f, n)
        except OSError: pass
    return ImageFont.load_default(n)
def grid(L, labels, cols, w, out, bar=0):
    P = [Image.open(p).convert('RGB') for p in L]; h = w*P[0].height//P[0].width; rows = -(-len(P)//cols); m = Image.new('RGB', (cols*(w+6)-6, rows*(h+bar+6)-6), (14, 14, 18)); d = ImageDraw.Draw(m); F = font(max(12, bar*5//9 if bar else w//11))
    for i, (p, t) in enumerate(zip(P, labels)):
        x, y = i % cols*(w+6), i//cols*(h+bar+6); m.paste(p.resize((w, h), Image.LANCZOS), (x, y+bar))
        if t: d.text((x+8, y+(bar*2//9 if bar else 5)), t, font=F, fill='white', stroke_width=0 if bar else 2, stroke_fill='black')
    m.save(out); print(out, m.size, len(P), 'pictures')
def files(d): return sorted(glob.glob(d+'/*.png'), key=lambda p: [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', re.split(r'[\\/]', p)[-1])])          # 21 before 100
k, *a = sys.argv[1:]
if k == 'strip':
    L = files(a[0]); c = int(a[2]) if len(a) > 2 else min(10, max(4, round(len(L)**.5*1.6))); grid(L, [p.replace('\\', '/').split('/')[-1][:-4].split('_')[-1] for p in L], c, 2400//c, a[1])
elif k == 'reel':
    R = []; T = []
    for n in a[2:]:
        L = sorted(glob.glob(f'{a[0]}/{int(n):02}_*.png')); s = [L[int(i*len(L)/12)] for i in range(12)]; R += s; T += [f'{n}']+['']*11
    grid(R, T, 12, 190, a[1])
elif k == 'options': L = files(a[0]); c = min(4, len(L)) if len(L) != 6 else 3; grid(L, [f'{a[2]}{i+1}  {n}' for i, n in enumerate(a[3:])], c, 480, a[1], 54)
elif k == 'pair': L = files(a[0])+files(a[1]); c = len(L)//2; grid(L, ['Before']+['']*(c-1)+['After']+['']*(c-1), c, 480, a[2])
