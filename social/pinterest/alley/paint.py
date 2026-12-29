"""Spray paint, stencil and pasted posters for the alley. paint.py right|left|shutter -> tex/NAME.png  (R tone, G coverage, B paper)
256 px per unit; the picture is the wall as seen from inside the alley, so text reads the right way round."""
import numpy as np, random, sys
from math import pi, sin, cos
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter, distance_transform_edt as edt
H = Path(__file__).resolve().parent; name = sys.argv[1]; U = 256; WU, HU = dict(right=(14, 14), left=(14, 14), shutter=(9, 7))[name]; W, T = WU*U, HU*U
q = random.Random(name); rng = np.random.default_rng(len(name)); tone = np.full((T, W), .5, 'f4'); cov = np.zeros((T, W), 'f4'); paper = np.zeros((T, W), 'f4')
def noise(s): h, w = int(T/s)+3, int(W/s)+3; return np.asarray(Image.fromarray(rng.normal(size=(h, w)).astype('f4')).resize((W, T), Image.BICUBIC))
def lay(m, c): global tone, cov; tone = tone*(1-m)+c*m; cov = cov*(1-m)+m
def smooth(P, n=40):
    P = [np.array(p, float) for p in P]; P = [2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; out = []
    for a, b, c, d in zip(P, P[1:], P[2:], P[3:]):
        for t in np.linspace(0, 1, n, endpoint=False): out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return out+[P[-2]]
def strokes(L, r, vary=.0, sm=True):
    """hard mask of round-brush strokes, points in units, z up"""
    im = Image.new('L', (W, T), 0); d = ImageDraw.Draw(im)
    for S in L:
        P = smooth(S) if sm else [np.array(a)+(np.array(b)-np.array(a))*t for a, b in zip(S, S[1:]) for t in np.linspace(0, 1, 60)]
        for i, (x, z) in enumerate(P): k = r*U*(1+vary*sin(i/len(P)*pi*1.5+1)); X, Y = x*U, T-z*U; d.ellipse([X-k, Y-k, X+k, Y+k], fill=255)
    return np.asarray(im).astype('f4')/255
def spray(L, r, c, soft=.35, drips=0, op=.95):
    """aerosol line: soft shoulder, speckle round it, runs where the hand slowed"""
    m = gaussian_filter(strokes(L, r, .18), r*U*soft); halo = gaussian_filter(m, r*U*1.1); dust = np.clip((rng.random((T, W)).astype('f4')-1+halo*.10)*40, 0, 1); dust = np.clip(gaussian_filter(dust, 1.1)*2.4, 0, 1); lay(np.clip(np.maximum(m*1.15, dust*.8), 0, 1)*op, c)
    R = []
    for _ in range(drips): S = smooth(q.choice(L)); x, z = S[q.randrange(len(S))]; ln = q.uniform(.3, 1.5); R.append([(x, z-r*.5), (x+q.gauss(0, .01), z-r-ln*.5), (x+q.gauss(0, .015), z-r-ln)])
    if R: lay(gaussian_filter(strokes(R, .017), 1.2)*.95, c)
def fat(L, r, x, z, s, sq=1.): return [[(x+a*s*sq, z+b*s) for a, b in S] for S in L]
GL = dict(V=[[(0, 1), (.38, .05), (.78, 1)]], E=[[(.72, .95), (.08, .9), (.05, .5), (.05, .08), (.75, .05)], [(.08, .5), (.6, .52)]], I=[[(.2, 1), (.2, .02)]], L=[[(.08, 1), (.06, .1), (.75, .04)]])
def poster(path, x, z, w, rot, tear):
    im = Image.open(path).convert('L'); h = w*im.height/im.width; pw, ph = int(w*U), int(h*U); a = np.asarray(im.resize((pw, ph), Image.LANCZOS)).astype('f4')/255; n = np.asarray(Image.fromarray(rng.normal(size=(ph//26+3, pw//26+3)).astype('f4')).resize((pw, ph), Image.BICUBIC)); f = np.asarray(Image.fromarray(rng.normal(size=(ph//5+3, pw//5+3)).astype('f4')).resize((pw, ph), Image.BICUBIC))
    yy, xx = np.mgrid[0:1:ph*1j, 0:1:pw*1j]; e = np.minimum(np.minimum(xx*w, (1-xx)*w), np.minimum(yy*h, (1-yy)*h)); keep = e+.05*n+.018*f > .03; c = np.hypot((xx-(tear % 2))*w, (yy-(tear//2))*h)+.16*n+.04*f; k2 = c > .75; wrinkle = np.clip(.5+.5*n, 0, 1)
    core = c > .84; a = (a*.70+.07)*(.86+.14*wrinkle); a = np.where(core, a, .62+.05*f); g = Image.fromarray(np.stack([(a*255).clip(0, 255), (keep*k2)*255., (.55+.45*wrinkle)*255], -1).astype('u1')); m = Image.new('L', g.size, 255); g = g.rotate(rot, expand=True, resample=Image.BICUBIC); m = m.rotate(rot, expand=True, resample=Image.BICUBIC)
    A = np.asarray(g).astype('f4')/255; X, Y = int(x*U), T-int(z*U)-A.shape[0]; s = (slice(Y, Y+A.shape[0]), slice(X, X+A.shape[1])); al = A[..., 1]; tone[s] = tone[s]*(1-al)+A[..., 0]*al; cov[s] = np.maximum(cov[s], al); paper[s] = np.maximum(paper[s], al*A[..., 2])
FIN = H.parent/'work/fashion/fin/cover.png'; PINS = Path('C:/Users/cross/Downloads/VEIL-pins')
if name == 'right':
    F = ImageFont.truetype('C:/Windows/Fonts/impact.ttf', 1200); L = Image.new('L', (4200, 1500), 0); d = ImageDraw.Draw(L); x = 0
    for c in 'VEIL': d.text((x, 0), c, 255, F); x += F.getlength(c)+70
    L = L.crop(L.getbbox()).resize((int(7.4*U), int(4.0*U)), Image.LANCZOS); m = np.zeros((T, W), 'f4'); X, Y = int(1.1*U), T-int(10.9*U); m[Y:Y+L.height, X:X+L.width] = np.asarray(L).astype('f4')/255
    roller = np.clip(.93+.05*noise(60)+.04*noise(9), 0, 1); lay(gaussian_filter(m, 1.5)*roller, .86); R = []
    ys, xs = np.nonzero(m[Y+L.height-8:Y+L.height-2]); 
    for _ in range(16): x0 = X*0+q.choice(list(xs))/U; ln = q.uniform(.15, 1.1); R.append([(x0, 6.95), (x0, 6.95-ln/2), (x0, 6.95-ln)])
    lay(gaussian_filter(strokes(R, .020), 1.2)*.9, .84)
    cr = lambda cx, cz, r, a, b, sp=0: [(cx+(r-sp*i/40)*cos(t), cz+(r-sp*i/40)*sin(t)) for i, t in enumerate(np.linspace(a, b, 14))]
    spray([cr(2.6, 3.4, 1.35, 1.2, 8.2, 3.2), cr(4.5, 3.0, 1.55, 2.5, 9.6, 3.6), [(1.2, 1.2), (2.6, 1.9), (3.6, 1.0), (5.2, 1.5)]], .055, .03, drips=9); spray([cr(3.5, 2.3, .9, 3.4, 9.5, 2.0)], .10, .03, .5, 5)
    poster(FIN, 5.75, 1.55, 2.15, 1.2, 3); poster(PINS/'1-void-eclipse.png', 7.95, 1.75, 2.1, -1.0, 0); poster(FIN, 10.15, 1.5, 2.15, .8, 1)
    spray([[(6.3, 4.5), (7.3, 3.9), (8.4, 4.5), (9.6, 3.6), (11, 4.2)]], .05, .9, drips=5)
elif name == 'left':                                                        # corner is at the right edge
    M0 = lambda cx, cz, r, t: (cx-r*cos(t), cz+r*sin(t)); a = np.linspace(-2.25, 2.05, 18); spray([[M0(11.3, 9.75, 1.25, t) for t in a]], .25, .025, .42, 12); spray([[(M0(11.3, 9.75, .92, t)[0]+.25, M0(11.3, 9.75, .92, t)[1]) for t in a[2:-2]]], .15, .025, .5, 3)
    for cx, cz, r in ((12.7, 9.9, .17), (12.95, 9.35, .14), (12.75, 8.8, .11)): spray([[(cx-.02, cz), (cx+.02, cz+.05)]], r, .03, .4, 1)
    spray([[(8.0, 7.75), (9.6, 8.05), (11.6, 7.8), (13.4, 8.2)], [(13.0, 8.45), (13.45, 8.2), (13.1, 7.85)]], .07, .03, .4, 7); spray([[(7.2, 11.5), (8.3, 9.2), (8.9, 11.2), (9.5, 9.0)]], .06, .85, drips=6)
else:
    TH = [[(.04, .86), (.30, 1.02), (.62, .90), (.60, .64), (.28, .52), (.66, .42), (.70, .12), (.34, -.02), (.02, .14)]]
    for dx, dz in ((5.35, 3.15), (7.25, 3.0)):                              # the last train, 03:33
        L = fat(TH, 0, dx, dz, 2.45, .80); m = strokes(L, .36, .06); D = edt(m < .5)/U
        sh = np.roll(np.roll(m, int(.16*U), 0), -int(.16*U), 1); lay(np.clip(edt(sh < .5)/U*-U+.16*U, 0, 1), .30); lay(np.clip((.105-D)*U/2+1, 0, 1), .90); lay(np.clip(-D*U/2+1, 0, 1), .012); I = edt(m > .5)/U; lay(np.clip((.022-np.abs(I-.12))*U/2, 0, 1)*(noise(140) > -.1), .75)
    spray([[(5.6, 5.72), (6.0, 5.88)], [(7.5, 5.57), (7.9, 5.73)]], .035, .95, .3); spray([[(1.6, .75), (3.6, 1.0), (6.0, .6), (8.6, 1.05)]], .04, .8, drips=6)
n = noise(4)*.4+noise(14)*.6+noise(50)+noise(160); n /= n.std(); worn = np.where(paper > .02, 1, np.clip((1.75-n)*3.2, 0, 1)); cov *= worn
Image.fromarray((np.stack([tone, cov, paper], -1)*255).clip(0, 255).astype('u1')).save(H/f'tex/{name}.png', compress_level=2); print(name, W, T)
