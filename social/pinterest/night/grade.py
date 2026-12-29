"""Colour grade: bloom, filmic curve, local contrast, vignette, fine grain. grade.py IN.exr OUT.png [EV] [key=value ...]
keys: sat, bloom, vig, grain, lift, cool (shadow tint), warm (highlight tint), local, paper (file multiply), over (RGBA png laid on top)"""
import sys, numpy as np, OpenEXR
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
a = sys.argv; k_ = dict(x.split('=') for x in a[4:]); F = lambda n, d: float(k_.get(n, d)); ch = OpenEXR.File(a[1], separate_channels=True).channels()
x = np.stack([next(v.pixels for k, v in ch.items() if k == q or k.endswith('.'+q)) for q in 'RGB'], -1).astype('f4'); x = np.nan_to_num(x)*float(a[3] if len(a) > 3 else 1); H, W = x.shape[:2]; k = F('full', H)/3240
hot = np.minimum(x, 12); bl = sum(w*gf(hot, (s*k, s*k, 0)) for w, s in ((.10, 6), (.06, 26), (.035, 90), (.02, 280)))*F('bloom', 1); x = x*(1-.1*F('bloom', 1))+bl; del hot, bl
def aces(c): return np.clip(c*(2.51*c+.03)/(c*(2.43*c+.59)+.14), 0, 1)
Y = (x@np.array([.2126, .7152, .0722], 'f4'))[..., None]; t = aces(x)*.6+x*(aces(Y)/(Y+1e-5))*.4; c = np.clip(t, 0, 1)**(1/2.2)
G = (c@np.array([.30, .59, .11], 'f4'))[..., None]; c = G+(c-G)*F('sat', 1.08); lo = F('local', 1); c += ((G-gf(G, (30*k, 30*k, 0)))*.16+(G-gf(G, (1.4*k, 1.4*k, 0)))*.32)*lo; c = c+F('lift', 0)*(1-c)**4
ct = F('con', 0); c = c+ct*(c-.42)*np.clip(1-np.abs(c-.42)*1.2, 0, 1)
if 'cool' in k_: c += np.array([float(q) for q in k_['cool'].split(',')], 'f4')*np.clip(1-G*2.2, 0, 1)
if 'warm' in k_: c += np.array([float(q) for q in k_['warm'].split(',')], 'f4')*np.clip(G*1.6-.6, 0, 1)
if 'full' not in k_: yy, xx = np.mgrid[-1:1:H*1j, -1:1:W*1j]; c *= (1-F('vig', .32)*np.clip(xx**2*.55+yy**2*.75-.22, 0, 1))[..., None].astype('f4')
if 'over' in k_: o = np.asarray(Image.open(k_['over']).convert('RGBA').resize((W, H), Image.LANCZOS)).astype('f4')/255; c = np.clip(c, 0, 1)*(1-o[..., 3:])+o[..., :3]*o[..., 3:]
g = gf(np.random.default_rng(5).normal(size=(H, W)).astype('f4'), max(.5, .9*k)); g /= g.std(); c = c+(g*.017*F('grain', 1))[..., None]*(1-.5*c)
Image.fromarray((np.clip(c, 0, 1)*255+.5).astype('u1')).save(a[2]); print(a[2], W, H, 'median %.3f' % float(np.median(c)))
