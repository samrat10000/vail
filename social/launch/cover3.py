"""Covers for the second reel made from untouched film frames with flat type. Output 1080x1920."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1920; B = 'C:/Windows/Fonts/bahnschrift.ttf'
def font(px, style='Bold Condensed'): f = ImageFont.truetype(B, px); f.set_variation_by_name(style); return f
def fit(t, w, style='Bold Condensed'): f = font(400, style); return font(int(400*w/f.getlength(t)), style)
def put(im, t, x, top, f, col, track=0):
    d = ImageDraw.Draw(im); b = f.getbbox(t); y = top-b[1]
    if not track: d.text((x-b[0], y), t, font=f, fill=col); return top+b[3]-b[1]
    for c in t: d.text((x, y), c, font=f, fill=col); x += f.getlength(c)+track
    return top+b[3]-b[1]
def crop(p, z=1., cx=.5, cy=.5):
    im = Image.open(p).convert('RGB'); w, h = W/z, H/z; x = min(max(cx*W-w/2, 0), W-w); y = min(max(cy*H-h/2, 0), H-h); return im.resize((W, H), 1, (x, y, x+w, y+h))
def grade(im, g=1., s=1.): a = np.asarray(im).astype('f4')/255; l = (a@np.array([.3, .59, .11], 'f4'))[..., None]; a = np.clip(l+(a-l)*s, 0, 1)**g; return a
def out(a, n): a = a+np.random.default_rng(3).normal(size=(H, W, 1))*.014; return Image.fromarray((np.clip(a, 0, 1)*255).astype('u1'))
def dark(a, y0, y1, k): t = np.clip((np.arange(H)-y0)/(y1-y0), 0, 1); t = t*t*(3-2*t); return a*(1-k*t)[:, None, None]
BONE = (240, 236, 226); M = 70
# A: the god over the body; the type lies on the empty floor
a = dark(grade(crop('work3/god.png'), 1.05, 1.05), 1200, 1500, .72); A = out(a, 1); y = put(A, 'DEAD', M, 1330, fit('DEAD', 600), BONE); f = fit('FOR 4 MINUTES', 600, 'SemiBold Condensed'); put(A, 'FOR 4 MINUTES', M, y+34, f, BONE); 
# B: through the mountains; one line high, small line low
a = grade(crop('work3/fly_1.0.png', 1.42, .5, .56), 1.0, 1.05); a = dark(a, 1250, 1750, .8); C = out(a, 2); y = put(C, 'DEAD FOR', M, 1370, fit('DEAD FOR', 940), BONE); 
f = fit('4 MINUTES', 940); C2 = C
C = out(a, 2); f = fit('DEAD FOR 4 MINUTES', 940); y = put(C, 'DEAD FOR 4 MINUTES', M, 1540, f, BONE)
# C: the impact frame, black, bone and one red word
p = Image.open('work3/fly_0.6.png').convert('L').resize((W, H)); p = np.asarray(crop('work3/fly_0.6.png', 1.18, .5, .55).convert('L')).astype('f4')/255; p = np.clip((p-.35)/.3, 0, 1)[..., None]
a = p*np.array(BONE, 'f4')/255+(1-p)*np.array([.035, .033, .036], 'f4'); D = out(a, 3); f = fit('DEAD', 640); put(D, 'DEAD', M, 1420, f, (214, 30, 24)); 
for n, im in (('A-god', A), ('B-mountains', C), ('C-impact', D)): im.save(f'work3/{n}.png')
s = Image.new('RGB', (1960, 1000), (24, 24, 24))
for i, im in enumerate((A, C, D)): s.paste(im.resize((506, 900), 1), (20+526*i, 20)); s.paste(im.resize((169, 300), 1), (1610, 20+320*i))
s.save('work3/options.png')
# ---- final A: whole head in frame, both lines share their exact left and right edge
def line(im, t, x, top, w, style):
    f = font(500, style); g = Image.new('L', (6000, 900)); ImageDraw.Draw(g).text((60, 60), t, font=f, fill=255); g = g.crop(g.getbbox()); h = round(g.height*w/g.width); im.paste(Image.new('RGB', (w, h), BONE), (x, top), g.resize((w, h), 1)); return top+h
R = []
for t in ('0.6', '0.9', '1.2', '1.5', '1.8'):
    a = dark(grade(crop(f'work3/god_{t}.png'), 1.05, 1.05), 1200, 1500, .72); q = out(a, 1); y = line(q, 'DEAD', M, 1340, 620, 'Bold Condensed'); line(q, 'FOR 4 MINUTES', M, y+36, 620, 'SemiBold Condensed'); q.save(f'work3/A_{t}.png'); R.append(q)
s = Image.new('RGB', (2050, 730), (24, 24, 24)); [s.paste(q.resize((400, 711), 1), (8+408*i, 8)) for i, q in enumerate(R)]; s.save('work3/A-moments.png')
a = dark(grade(crop('work3/god_1.2.png'), 1.0, 1.05), 1230, 1480, .74); q = out(a, 1); y = line(q, 'DEAD', M, 1428, 520, 'Bold Condensed'); line(q, 'FOR 4 MINUTES', M, y+30, 520, 'SemiBold Condensed'); q.save('VEIL-cover-dead-god.jpg', quality=95)
C.save('work3/B-mountains.png'); s = Image.new('RGB', (1960, 1000), (24, 24, 24))
for i, im in enumerate((q, C, D)): s.paste(im.resize((506, 900), 1), (20+526*i, 20)); s.paste(im.resize((169, 300), 1), (1610, 20+320*i)); ImageDraw.Draw(s).text((20+526*i, 935), 'ABC'[i], font=font(50), fill=BONE)
s.save('COVER-OPTIONS-2.jpg', quality=93)
