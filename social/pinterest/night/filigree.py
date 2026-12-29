"""Scroll ornament for engraving, one quadrant, used mirrored. R raised scrolls, G inlay mask, B fine lines. filigree.py OUT.png SEED"""
import sys, numpy as np, random; from math import *; from PIL import Image, ImageDraw; from scipy.ndimage import gaussian_filter as gf
q = random.Random(int(sys.argv[2])); S = 2048; im = Image.new('L', (S, S), 0); d = ImageDraw.Draw(im); occ = np.zeros((128, 128), bool)
def dot(x, y, r): d.ellipse((x-r, y-r, x+r, y+r), fill=255)
def free(x, y, r): i, j = int(x/16), int(y/16); k = max(1, int(r/16)); return 0 <= i < 128 and 0 <= j < 128 and not occ[max(0, j-k):j+k+1, max(0, i-k):i+k+1].any()
def leaf(x, y, a, L, w):
    for i in range(40): t = i/39; b = a+.9*t*t; x += cos(b)*L/40; y += sin(b)*L/40; dot(x, y, max(1.2, w*sin(pi*(t*.85+.12))**.8))
def scroll(x, y, a, R, turn, w, depth):
    """a stem that winds into a spiral, with leaves and child scrolls on its outside"""
    n = int(R*4.2); pts = []; k0 = 1/(R*2.1); xx, yy, aa = x, y, a
    for i in range(n): t = i/n; k = k0*(1+7.5*t**2.4); aa += turn*k*1.5; xx += cos(aa)*1.5; yy += sin(aa)*1.5; pts.append((xx, yy, aa, t))
    mx, my = np.mean([p[0] for p in pts[n//2:]]), np.mean([p[1] for p in pts[n//2:]])
    if not free(mx, my, R*.42): return False
    for px, py, pa, t in pts:
        dot(px, py, w*(1-.55*t)); i, j = int(px/16), int(py/16)
        if 0 <= i < 128 and 0 <= j < 128: occ[max(0, j-1):j+2, max(0, i-1):i+2] = 1
    dot(pts[-1][0], pts[-1][1], w*1.7)
    for f in (.16, .28, .42, .56): px, py, pa, t = pts[int(n*f)]; leaf(px, py, pa-turn*.7, R*.36*(1-f*.5), w*1.5)
    if depth:
        for f in (.10, .24, .38, .52): px, py, pa, t = pts[int(n*f)]; scroll(px, py, pa-turn*q.uniform(.3, .8), R*q.uniform(.55, .85), -turn, w*.86, depth-1)
    return True
scroll(30, 2010, -pi/2+.12, 330, 1, 17, 5); scroll(20, 900, -pi/2+.2, 300, 1, 16, 5); scroll(1200, 2020, -.4, 260, -1, 15, 5); scroll(2020, 1000, -pi/2-.3, 280, -1, 15, 5)
for _ in range(900): scroll(q.uniform(40, S-40), q.uniform(40, S-40), q.uniform(0, 6.3), q.uniform(45, 170), q.choice((-1, 1)), q.uniform(7, 13), 2)
a = np.asarray(im).astype('f4')/255; r = np.clip(gf(a, 6)*1.25, 0, 1); yy, xx = np.mgrid[:S, :S]; hatch = (np.sin(xx*.55+yy*.55) > .2)*(1-gf(a, 5))
Image.fromarray((np.stack([r, np.clip(gf(a, 1.2), 0, 1), hatch*.9], -1)*255).astype('u1')).save(sys.argv[1]); print(a.mean())
