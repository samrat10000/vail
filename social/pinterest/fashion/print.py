"""High-resolution ink prints: sleeve_L moon, sleeve_R eclipse seal, denim_L, denim_R lightning. print.py NAME"""
import numpy as np, random, sys
from math import pi, sin, cos
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter
H = Path(__file__).resolve().parent; K = 4; W = 2048*K; name = sys.argv[1]; dark = name.startswith('denim'); T = (1024 if dark else 384)*K; q = random.Random(name); rng = np.random.default_rng(sum(map(ord, name)))
def noise(s):
    h, w = int(T/s)+3, int(W/s)+3; return np.asarray(Image.fromarray(rng.normal(size=(h, w)).astype('f4')).resize((W, T), Image.BICUBIC))
def bolt(d, a, b, w, dep, fill=0):
    P = [np.array(a, float)*K, np.array(b, float)*K] if dep >= 0 else [a, b]; grow(d, P, w*K, abs(dep), fill)
def grow(d, P, w, dep, fill):
    A, B = P; amp = np.linalg.norm(B-A)*.15
    for _ in range(8):
        Q = [P[0]]
        for u, v in zip(P, P[1:]): t = v-u; Q += [(u+v)/2+np.array([-t[1], t[0]])/(np.linalg.norm(t)+1e-6)*q.gauss(0, amp), v]
        P = Q; amp *= .52
    n = len(P)
    for i, (u, v) in enumerate(zip(P, P[1:])): r = max(.6, w*(1-.85*i/n)*(.75+.5*q.random())/2); d.line([*u, *v], fill=fill, width=max(1, int(2*r))); d.ellipse([v[0]-r, v[1]-r, v[0]+r, v[1]+r], fill=fill)
    if dep:
        for _ in range(4): i = q.randrange(n//10, int(n*.85)); t = (B-A)*q.uniform(.2, .5); an = q.uniform(-1, 1); grow(d, [P[i], P[i]+np.array([t[0]*cos(an)-t[1]*sin(an), t[0]*sin(an)+t[1]*cos(an)])], w*.5, dep-1, fill)
def seal(d, cx, cy, R, w=1.2):
    c = lambda r, w: d.ellipse([(cx-r)*K, (cy-r)*K, (cx+r)*K, (cy+r)*K], outline=0, width=max(1, int(w*K)))
    c(R, w*1.6); c(R*.955, w*.6); c(R*.80, w)
    for j in range(96):
        a = 2*pi*j/96; r0, r1 = (R*.82, R*.93) if j % 8 == 0 else (R*.88, R*.935) if j % 2 else (R*.86, R*.935); d.line([(cx+r0*sin(a))*K, (cy-r0*cos(a))*K, (cx+r1*sin(a))*K, (cy-r1*cos(a))*K], fill=0, width=int((1.8 if j % 8 == 0 else .7)*K))
def phases(d, cx, cy, r, step):
    for i in range(-3, 4):
        x = cx+i*step; s = r*(1-.09*abs(i)); d.ellipse([(x-s)*K, (cy-s)*K, (x+s)*K, (cy+s)*K], fill=0)
        if i: o = np.sign(i)*s*(1.75-.42*abs(i)); d.ellipse([(x+o-s*1.02)*K, (cy-s*1.02)*K, (x+o+s*1.02)*K, (cy+s*1.02)*K], fill=255); d.ellipse([(x-s)*K, (cy-s)*K, (x+s)*K, (cy+s)*K], outline=0, width=int(.6*K))
im = Image.new('L', (W, T), 255); d = ImageDraw.Draw(im); FACES = (256, 768, 1280, 1792)          # right side, back, left side, front
if not dark:
    moon = Image.open(H.parent/'figure/tex/moon_color.png').convert('L'); moon = np.asarray(moon).astype('f4')/255; hh, ww = moon.shape
    for cx in FACES:
        if name[-1] == 'L':
            R = 158; r_ = R*K; yy, xx = np.mgrid[-r_:r_, -r_:r_]/r_; r = np.hypot(xx, yy); z = np.sqrt(np.clip(1-r*r, 0, 1)); lo, la = np.arctan2(xx, z)+.4, np.arcsin(np.clip(yy, -1, 1)); from scipy.ndimage import map_coordinates
            m = map_coordinates(moon, [(la/pi+.5)*(hh-1), ((lo/(2*pi)+.5) % 1)*(ww-1)], order=1, mode='nearest'); m = np.clip((m-.27)*2.4, 0, 1)*np.clip(1.6*z+.05, 0, 1); m = m+.35*(m-gaussian_filter(m, 6)); g = (np.sin((xx+yy)*r_*pi/5)*np.sin((xx-yy)*r_*pi/5))*.16; m = np.clip((m+g-.42)*4+.5, 0, 1)*.55+np.clip(m, 0, 1)*.45     # halftone screen print
            im.paste(Image.fromarray((m*255).clip(0, 255).astype('u1')), (int(cx*K-r_), int(196*K-r_)), Image.fromarray(((r < 1)*255).astype('u1'))); d = ImageDraw.Draw(im); seal(d, cx, 196, 182, .8)
        else:
            seal(d, cx, 196, 178, 1.3)
            for j in range(72): a = 2*pi*j/72; l = 14+q.random()**2*22; d.line([(cx+122*sin(a))*K, (196-122*cos(a))*K, (cx+(122+l)*sin(a))*K, (196-(122+l)*cos(a))*K], fill=0, width=int(.9*K))
            d.ellipse([(cx-112)*K, 84*K, (cx+112)*K, 308*K], fill=0); d.ellipse([(cx-96)*K, 92*K, (cx+116)*K, 304*K], fill=255); d.ellipse([(cx-92)*K, 97*K, (cx+107)*K, 296*K], fill=0)   # eclipse with a thin lit limb
        bolt(d, (cx-215, 5), (cx-150, 380), 7, 2); bolt(d, (cx+212, 384), (cx+140, 20), 6, 2); bolt(d, (cx+20, 290), (cx+70, 384), 6, 1)
else:
    for i, cx in enumerate(FACES):
        s = 1 if name[-1] == 'L' else -1; bolt(d, (cx-s*70, 1024), (cx+s*110, 180), 20, 3); bolt(d, (cx+s*150, 1024), (cx+s*190, 480), 10, 2); bolt(d, (cx-s*190, 380), (cx-s*150, 980), 8, 2); seal(d, cx+s*95, 770, 92, 1.4); phases(d, cx, 905, 15, 46)
for _ in range(500): x, y, r = q.random()*W, T*(1-q.random()**2.2), K*(.4+3*q.random()**6); d.ellipse([x-r, y-r*q.uniform(.8, 1.2), x+r, y+r], fill=0)
a = gaussian_filter(np.asarray(im).astype('f4')/255, .8); n = noise(3*K)*.35+noise(9*K)*.5+noise(30*K)+noise(110*K); n = (n-n.mean())/n.std(); f = noise(1.1*K); f = f/f.std(); hem = np.linspace(0, 1, T)[:, None]
crack = np.clip(a+.75*((n+.5*f) > 1.15)*(a < .5), 0, 1)                                  # old screen print, flaked where cloth bends
if not dark: a = np.clip(crack*(1-.93*((hem+.030*n+.012*f) > .955)), 0, 1); a = (.80+.045*n+.02*f)*a+.022
else:
    bleach = np.clip((hem-.93+.022*n+.010*f)*22, 0, 1); wash = np.clip(.045+.028*n+.012*f, .010, .2); a = wash+(.62+.10*n)*(1-crack); a = a*(1-bleach)+(.60+.10*n+.05*f)*bleach
(H/'tex').mkdir(exist_ok=True); Image.fromarray((np.clip(a, 0, 1)*255).astype('u1')).save(H/f'tex/{name}.png', compress_level=1); print(name, W, T)
