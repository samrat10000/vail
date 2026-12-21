"""Paints the vampire's textures: face, eye light, waistcoat pattern, silver embroidery.  python vampire_paint.py OUTDIR"""
import sys
import numpy as np
from math import pi, sin, cos
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True); Z = 3072
def bez(*P, n=60):
    P = np.array(P, float); t = np.linspace(0, 1, n)[:, None]; Q = [np.repeat(p[None], n, 0) for p in P]
    while len(Q) > 1: Q = [a*(1-t)+b*t for a, b in zip(Q, Q[1:])]
    return Q[0]
def mask(*polys, blur=0):
    im = Image.new('L', (Z, Z)); d = ImageDraw.Draw(im)
    for p in polys: d.polygon([(x*Z, (1-y)*Z) for x, y in p], fill=255)
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur*Z))
    return np.asarray(im, 'f4')/255
def stroke(P, w):
    """tapered brush line: w is a function of 0..1"""
    P = np.asarray(P); d = np.gradient(P, axis=0); n = np.stack([-d[:, 1], d[:, 0]], -1); n /= np.linalg.norm(n, axis=1)[:, None]+1e-9; r = np.array([w(t) for t in np.linspace(0, 1, len(P))])[:, None]/2; return np.concatenate([P+n*r, (P-n*r)[::-1]])
yy, xx = np.mgrid[0:Z, 0:Z].astype('f4'); U, V = (xx+.5)/Z, 1-(yy+.5)/Z
def blob(x, y, sx, sy): return np.exp(-(((U-x)/sx)**2+((V-y)/sy)**2))
C = np.ones((Z, Z, 3), 'f4')*np.array([212, 188, 180], 'f4')/255; E = np.zeros((Z, Z, 3), 'f4')
def over(c, m): global C; m = m[..., None]; C = C*(1-m)+np.array(c, 'f4')/255*m if not isinstance(c, np.ndarray) or c.ndim == 1 else C*(1-m)+c*m
def line(P, w, blur): return mask(stroke(P, w), blur=blur)
side = np.clip((.5-np.abs(U-.5))/.16, 0, 1); EY = .080                               # EY lifts the eyes to the middle of the sculpted head
over((150, 122, 140), .62*np.clip((V-.62)/.14, 0, 1)*side)                          # shade that the fringe throws on the forehead
for s in (-1, 1):
    over((98, 42, 64), .55*blob(.5+s*.228, .512, .125, .060)); over((66, 22, 42), .40*blob(.5+s*.27, .455, .070, .018))
    over((140, 102, 112), .20*line(np.array([.5, 0])+np.array([s, 1])*bez((.40, .395), (.30, .330), (.205, .255)), lambda t: .10*np.sin(pi*min(1, .25+t*.75))+.01, .028))      # hollow under the cheekbone
    over((252, 238, 234), .55*line(np.array([.5, 0])+np.array([s, 1])*bez((.385, .440), (.30, .412), (.215, .400)), lambda t: .040*np.sin(pi*t), .014))                         # light on the cheekbone
    over((146, 104, 114), .40*line(np.array([.5+s*.047, 0])+np.array([s, 1])*bez((.020, .575), (-.006, .48), (.006, .372)), lambda t: .020+.010*t, .010))                     # sides of the nose
    over((104, 54, 64), .75*mask(stroke(np.array([.5, 0])+np.array([s, 1])*bez((.012, .352), (.030, .349), (.043, .362)), lambda t: .008*np.sin(pi*t)+.001), blur=.0018))
over((255, 246, 242), .55*blob(.5, .45, .012, .085)); over((255, 248, 246), .5*blob(.5, .378, .018, .014)); over((140, 98, 106), .45*blob(.5, .338, .035, .010)); over((150, 108, 116), .50*blob(.5, .172, .060, .014))
for s in (-1, 1):
    def F(P, s=s): P = np.array(P, float).reshape(-1, 2); return np.stack([.5+s*P[:, 0], P[:, 1]+EY], -1)
    up, lo = bez((.092, .386), (.145, .452), (.245, .484), (.342, .454)), bez((.342, .454), (.292, .380), (.172, .354), (.092, .386)); eye = mask(F(np.concatenate([up, lo])))
    over((218, 206, 208), eye); over((92, 60, 76), eye*np.clip((V-EY-.414)/.035, 0, 1)*.9)
    ix, iy = .5+s*.219, .421+EY; q = np.sqrt(((U-ix)/.059)**2+((V-iy)/.069)**2); g = np.clip((iy+.069-V)/.138, 0, 1)
    iris = np.stack([.22+.70*g, .004+.06*g**2.4, .015+.06*g**2.4], -1); rays = .80+.20*np.sin(np.arctan2(V-iy, U-ix)*34)*np.clip((q-.35)/.3, 0, 1); iris = iris*rays[..., None]; soft = 1-np.clip((q-1)/.05+.5, 0, 1); over(iris, soft*eye)
    E += iris*(soft*eye*np.clip((1-q)*6, 0, 1))[..., None]
    over((34, 2, 8), eye*soft*np.clip((q-.80)/.12, 0, 1)*.92); sl = np.sqrt(((U-ix)/.0125)**2+((V-iy+.002)/.048)**2); sm = np.clip((1-sl)*5, 0, 1)*eye; over((4, 0, 1), sm); E *= (1-sm)[..., None]
    hl = np.clip((1-np.sqrt(((U-ix+.020)/.0115)**2+((V-iy-.020)/.0125)**2))*5, 0, 1)*eye; over((255, 240, 240), hl)
    lash = np.concatenate([bez((.080, .373), (.142, .458), (.245, .494), (.342, .460), n=80), bez((.342, .460), (.358, .459), (.374, .467), n=40)[1:]])
    L = [stroke(F(lash), lambda t: .005+.019*np.sin(pi*min(1, t*1.02))**.8*(.55+.6*t))]
    over((20, 12, 17), mask(*L, blur=.0004)); over((120, 78, 88), .85*mask(stroke(F(bez((.122, .474), (.200, .517), (.305, .507))), lambda t: .0055*np.sin(pi*t)+.0006), blur=.0006))
    over((64, 34, 44), .9*mask(stroke(F(bez((.178, .360), (.275, .368), (.338, .442))), lambda t: .0015+.0065*t), blur=.0005))
    B = [stroke(F(bez((.064+.006*i, .488+.005*i), (.20, .540+.005*i), (.384-.012*i, .570-.002*i)))+np.array([0, .0015*sin(i*2.1)]), lambda t: 0.0016+.0115*np.sin(pi*min(1, .12+t*.95))) for i in range(5)]; over((74, 64, 74), mask(*B, blur=.0006))
my = .232; m = bez((.405, my-.004), (.465, my+.006), (.535, my-.006), (.600, my+.018))
upper = np.concatenate([bez((.400, my-.005), (.450, my+.016), (.482, my+.026), (.500, my+.017)), bez((.500, my+.017), (.520, my+.027), (.552, my+.020), (.606, my+.021)), m[::-1]]); lower = np.concatenate([m, bez((.600, my+.018), (.560, my-.044), (.450, my-.046), (.405, my-.004))])
over((158, 88, 98), .80*mask(upper, blur=.0022)); over((182, 108, 116), .80*mask(lower, blur=.0030)); over((240, 190, 192), .50*blob(.505, my-.020, .030, .006))
for x, y, l in ((.456, my+.001, .027), (.550, my-.001, .030)): F_ = np.concatenate([bez((x-.011, y+.002), (x-.008, y-.012), (x, y-l)), bez((x, y-l), (x+.008, y-.011), (x+.011, y+.002))]); over((90, 36, 48), .7*mask(F_+np.array([.0018, -.0025]), blur=.0010)); over((253, 250, 244), mask(F_, blur=.0004))
over((44, 8, 18), mask(stroke(m, lambda t: .0016+.0062*np.sin(pi*t)**.7), blur=.0005))
save = lambda a, n, z=2048: Image.fromarray((np.clip(a, 0, 1)*255+.5).astype('u1')).resize((z, z*a.shape[0]//a.shape[1]), Image.LANCZOS).save(OUT/n)
save(C, 'face.png'); save(E, 'face_glow.png')

def scroll(x, y, r, a0, turns, d, w=.2):
    """one curl that rolls in on itself, with a ball at the end"""
    t = np.linspace(0, 1, 90); R = r*(1-t)**.85+r*.13; a = a0+d*2*pi*turns*t; P = np.stack([x+R*np.cos(a), y+R*np.sin(a)], -1); return [stroke(P, lambda u: r*w*(.35+.65*np.sin(pi*min(1, .15+u*.85)))), disc(*P[-1], r*.17)]
def disc(x, y, r): a = np.linspace(0, 2*pi, 30); return np.stack([x+r*np.cos(a), y+r*np.sin(a)], -1)
def leaf(x, y, a, l, w): t = np.linspace(0, 1, 20); h = w*np.sin(pi*t**.7); c, s = cos(a), sin(a); P = np.concatenate([np.stack([l*t, h], -1), np.stack([l*t, -h], -1)[::-1]]); return np.stack([x+P[:, 0]*c-P[:, 1]*s, y+P[:, 0]*s+P[:, 1]*c], -1)
def draw(L, w, h, wrap=True):
    k = 2; im = Image.new('L', (w*k, h*k)); d = ImageDraw.Draw(im)
    for ox in ((-1, 0, 1) if wrap else (0,)):
        for oy in ((-1, 0, 1) if wrap == 2 else (0,)):
            for p in L: d.polygon([((x+ox)*w*k, (y+oy*h/w)*w*k) for x, y in p], fill=255)
    return im.resize((w, h), Image.LANCZOS)
L = []                                                                           # embroidery strip, repeats along its length
for i in range(4):
    x = i/4+.125; s = 1 if i % 2 else -1; y = .125; L += scroll(x-.012, y+s*.020, .050, -s*pi/2, 1.25, s, .24)+scroll(x+.070, y-s*.034, .026, s*pi/2, 1.1, -s, .26); L.append(stroke(bez((x-.125, y-s*.03), (x-.06, y-s*.085), (x+.02, y-s*.055), (x+.125, y+s*.03)), lambda t: .011*np.sin(pi*t)+.005)); L += [leaf(x+.055, y+s*.005, s*.9, .052, .011), leaf(x+.045, y-s*.012, -s*.5, .048, .010), leaf(x-.072, y-s*.040, -s*1.9, .040, .010)]
L += [np.array([(-.1, a), (1.1, a), (1.1, b), (-.1, b)]) for a, b in ((.010, .022), (.228, .240))]+[disc((i+.5)/24, y, .0052) for i in range(24) for y in (.032, .218)]; draw(L, 2048, 512).save(OUT/'trim.png')
L = []                                                                           # rose-window pattern for the waistcoat
for cx, cy in ((.25, .25), (.75, .75)):
    for s in (-1, 1):
        for v in (-1, 1):
            c = scroll(cx+s*.085, cy+v*.055, .058, -v*pi/2 if s > 0 else -v*pi/2, 1.15, s*v, .22)+scroll(cx+s*.052, cy+v*.150, .032, v*pi/2, 1.0, -s*v, .24); L += c
            L.append(leaf(cx+s*.012, cy+v*.06, v*pi/2-s*.45, .13, .020)); L.append(leaf(cx+s*.10, cy, (0 if s > 0 else pi)+v*.35, .115, .016))
    for v in (-1, 1): L.append(leaf(cx, cy+v*.05, v*pi/2, .17, .022))
    L += [disc(cx, cy, .020)]+[disc(cx+.036*cos(a), cy+.036*sin(a), .0085) for a in np.linspace(0, 2*pi, 9)[:-1]]
draw(L, 1024, 1024, 2).save(OUT/'damask.png'); print('painted', sorted(p.name for p in OUT.iterdir()))
