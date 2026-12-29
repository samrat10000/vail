"""Banner 2: tilted wall of frames from the reels, chunky block lettering on top.  python wall.py OUT.png"""
import sys, math, random, numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from scipy.ndimage import gaussian_filter, distance_transform_edt, shift
H0 = Path(__file__).resolve().parent; SRC = H0/'work/wall/src'; SHOW = H0.parents[1]/'showcase'; W, H = 2560, 1440
# frame number: vertical centre of the crop
PICK = dict(
 apprentice={1:.22, 6:.30, 7:.30, 8:.35, 13:.42, 14:.42, 17:.42, 18:.30, 26:.45, 29:.28, 31:.28},
 lastbow={1:.50, 3:.50, 4:.38, 6:.50, 7:.50, 8:.45, 10:.48, 12:.50, 15:.45, 17:.45, 18:.42, 20:.45, 23:.50},
 moonfall={1:.45, 4:.42, 7:.35, 10:.50, 12:.42, 14:.45, 15:.38, 16:.38, 18:.38, 19:.40, 22:.38, 24:.40, 30:.45},
 skybreak={1:.45, 5:.50, 7:.40, 8:.35, 12:.70, 13:.62, 17:.58, 18:.50, 19:.50, 20:.50, 24:.62, 25:.55, 26:.50, 28:.45, 29:.48, 31:.45, 33:.52},
 zero={1:.36, 2:.45, 3:.42, 4:.50, 5:.32, 6:.48, 7:.42, 9:.50, 10:.45, 11:.45, 12:.30},
 stillrain={1:.42, 2:.50, 3:.42, 4:.45, 5:.40, 6:.62, 7:.55, 8:.62, 9:.50, 10:.55})
TW, TH, GAP, ANG = 232, 184, 18, 8.5

def tiles():
    G = {}
    for reel, d in PICK.items():
        L = []
        for n, cy in d.items():
            f = SRC/f'{reel}_{n:02}.jpg' if reel in ('apprentice', 'lastbow', 'moonfall', 'skybreak') else next((SHOW/reel/'frames').glob(f'{n:02}-*.png'))
            im = Image.open(f).convert('RGB'); w, h = im.size; ch = w*TH/TW; y = min(max(cy*h-ch/2, 0), h-ch)
            im = im.crop((0, int(y), w, int(y+ch))).resize((TW*2, TH*2), Image.LANCZOS); a = np.asarray(im).astype('f4')/255
            m = np.percentile(a.mean(-1), 60); a = np.clip(a*np.clip(.42/max(m, .05), .75, 1.7), 0, 1); im = Image.fromarray((a*255).astype('u1')); L.append(ImageEnhance.Color(im).enhance(1.45))
        random.Random(4).shuffle(L); G[reel] = L
    return G

def wall():
    S = 2; G = tiles(); px, py = (TW+GAP)*S, (TH+GAP)*S; cw, ch = 3000*S, 1960*S; C = Image.new('RGB', (cw, ch), (5, 9, 24)); q = random.Random(12)
    m = Image.new('L', (TW*S, TH*S), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, TW*S-1, TH*S-1), 26*S, fill=255)
    use = {k: 0 for k in G}; grid = {}; cols, rows = cw//px+2, ch//py+2
    for r in range(rows):
        for c in range(cols):
            near = {grid.get((r, c-1)), grid.get((r-1, c)), grid.get((r-1, c+1)), grid.get((r-1, c-1))}     # neighbours come from different reels
            k = min((k for k in G if k not in near), key=lambda k: use[k]/len(G[k])+q.random()*.12, default='skybreak'); grid[r, c] = k
            C.paste(G[k][use[k] % len(G[k])], (c*px-(px//2 if r % 2 else 0), r*py), m); use[k] += 1
    C = C.rotate(ANG, Image.BICUBIC).resize((cw//S, ch//S), Image.LANCZOS); x, y = (cw//S-W)//2, (ch//S-H)//2; return np.asarray(C.crop((x, y, x+W, y+H))).astype('f4')/255

A = dict(
 T=(.84, [(0, .02), (1, -.03), (.97, .30), (.69, .31), (.73, 1), (.33, 1.03), (.32, .32), (.03, .33)]),
 H=(.86, [(0, .03), (.35, 0), (.36, .35), (.62, .34), (.61, .02), (.96, -.02), (1, .98), (.65, 1.02), (.64, .66), (.37, .67), (.39, 1), (.03, 1.03)]),
 E=(.74, [(0, 0), (.93, -.03), (.90, .26), (.39, .28), (.395, .375), (.82, .365), (.80, .625), (.40, .635), (.405, .735), (.96, .72), (.93, 1), (.04, 1.02)]),
 N=(.90, [(0, .02), (.35, -.02), (.63, .42), (.62, 0), (.97, -.02), (1, 1), (.67, 1.02), (.37, .59), (.39, 1), (.03, 1.02)]),
 I=(.38, [(0, 0), (1, -.02), (.95, 1), (.06, 1.03)]),
 X=(.94, [(0, .02), (.38, -.03), (.53, .26), (.69, -.02), (1.04, .03), (.75, .49), (1.06, .97), (.67, 1.03), (.50, .74), (.34, 1.02), (-.04, .98), (.27, .49)]),
 S=(.82, [(.03, .14), (.20, 0), (.97, -.03), (.92, .27), (.41, .285), (.41, .36), (.84, .37), (1, .50), (.97, .87), (.80, 1.02), (.01, 1), (.05, .72), (.59, .71), (.59, .635), (.17, .62), (.01, .48)]),
 A=(.96, [(.24, 0), (.78, -.03), (1.01, .99), (.68, 1.03), (.655, .84), (.37, .85), (.335, 1.02), (-.05, 1)], [(.455, .36), (.585, .355), (.63, .60), (.41, .61)]),
 M=(1.14, [(0, .02), (.33, -.03), (.52, .36), (.71, -.02), (1.03, .02), (1.06, .99), (.755, 1.03), (.745, .55), (.60, .83), (.44, .83), (.295, .55), (.29, 1.02), (0, 1)]),
 U=(.84, [(0, 0), (.36, -.02), (.37, .70), (.63, .70), (.62, -.02), (.98, 0), (1, .86), (.86, 1.02), (.13, 1.02), (.01, .88)]),
 D=(.84, [(0, 0), (.74, -.02), (1, .20), (1, .80), (.76, 1.02), (.02, 1)], [(.37, .29), (.58, .285), (.65, .37), (.65, .65), (.58, .72), (.37, .72)]),
 O=(.86, [(.14, 0), (.85, -.02), (1, .13), (1, .87), (.87, 1.02), (.13, 1), (0, .87), (0, .14)], [(.36, .30), (.64, .295), (.655, .70), (.35, .705)]))

def word(txt, cx, cy, width, tall, gap, tilt, seed):
    """mask of one word, twice the size, every block letter a little off square"""
    q = random.Random(seed); im = Image.new('L', (W*2, H*2), 0); d = ImageDraw.Draw(im); tot = sum(A[c][0] for c in txt)+gap*(len(txt)-1); u = width/tot; x = cx-width/2
    for i, c in enumerate(txt):
        w = A[c][0]*u; hh = tall*q.uniform(.96, 1.07); a = math.radians((-1)**i*q.uniform(.4, 1)*tilt); ox, oy = x+w/2, cy+q.uniform(-.03, .03)*tall
        for j, poly in enumerate(A[c][1:]):
            P = [((X-.5)*w, (Y-.5)*hh) for X, Y in poly]; d.polygon([((ox+X*math.cos(a)-Y*math.sin(a))*2, (oy+X*math.sin(a)+Y*math.cos(a))*2) for X, Y in P], fill=0 if j else 255)
        x += w+gap*u
    a = gaussian_filter(np.asarray(im).astype('f4')/255, 5); a = np.clip((a-.5)*3+.5, 0, 1)                 # slightly rounded corners
    return a

def dilate(m, r): return np.clip(r*2+1-distance_transform_edt(m < .5), 0, 1)
def half(m): return m.reshape(H, 2, W, 2).mean((1, 3))
def over(x, m, c): return x*(1-m[..., None])+np.asarray(c, 'f4')*m[..., None]

def letters(x, m, edge, depth, bevel):
    out = dilate(m, edge); side = out.copy(); n = int(depth*2)
    for i in range(1, n+1): side = np.maximum(side, np.roll(np.roll(out, i, 0), int(i*.45), 1))
    full = half(side); x = x*(1-.88*np.clip(gaussian_filter(np.roll(full, 22, 0), 26)*1.25, 0, 1))[..., None]    # cast shadow
    glow = gaussian_filter(full, 60); x = x+glow[..., None]*np.array([.75, .04, .10])*.33
    yy = np.arange(H)[:, None]; rows = np.where(half(m).max(1) > .5)[0]; t = np.clip((yy-rows[0])/(rows[-1]-rows[0]), 0, 1)
    x = over(x, full, [.36, .0, .035]); o = half(out); od = half(np.clip(distance_transform_edt(out > .5)/(edge*1.1), 0, 1))
    x = over(x, o, (np.array([.93, .035, .09])*(1.06-.24*t)[..., None]*(.80+.20*od)[..., None]))
    D = gaussian_filter(np.minimum(distance_transform_edt(m > .5), bevel*2), 3.2); gy, gx = np.gradient(D); lit = half(np.clip(-(gx*.55+gy*.85)*-1, -1, 1)); f = half(m)          # lit from top left
    face = np.array([.985, .985, 1.])*(1.0-.13*t**1.4)[..., None]*(1+.0*f)[..., None]+(np.minimum(lit, 0)*.34+np.maximum(lit, 0)*.10)[..., None]
    inner = half(np.clip(np.roll(np.roll(dilate(m, 1), 0, 0), 0, 1)-m, 0, 1)); x = over(x, inner, [.45, 0, .03])
    return over(x, f, np.clip(face, 0, 1))

if __name__ == '__main__':
    x = wall(); yy, xx = np.mgrid[-1:1:H*1j, -1:1:W*1j]; lum = x.mean(-1, keepdims=True); x = lum+(x-lum)*1.05
    t = np.clip(.5+.35*xx+.30*yy, 0, 1)[..., None]; tint = np.array([.34, .66, 1.30])*(1-t)+np.array([.86, .46, 1.22])*t
    x = x*tint*.62+x*.24; x = x+np.array([.004, .012, .05])
    x = x*(1-.42*np.exp(-(xx/.62)**2-(yy/.24)**2)-.30*np.clip(xx**2*.6+yy**2*.6-.35, 0, 1))[..., None]              # quieter behind the name, darker corners
    name = word('THENIXSAM', W/2, 680, 1410, 226, .135, 2.6, 3); small = word('STUDIO', W/2, 868, 420, 66, .18, 1.6, 8)
    x = letters(x, name, 15, 20, 7); x = letters(x, small, 7, 8, 3)
    g = np.random.default_rng(1).normal(size=(H, W, 1)); x = np.clip(x+g*.008, 0, 1); Image.fromarray((x*255+.5).astype('u1')).save(sys.argv[1])
