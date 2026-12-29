"""Fashion poster. card.py WORKDIR LOOK double|single OUT.png   White studio, black and white, only the red thread keeps its colour."""
import sys, numpy as np, OpenEXR
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import gaussian_filter
D, LOOK, KIND, OUT = sys.argv[1:5]
def load(p):
    c = OpenEXR.File(p, separate_channels=True).channels(); return np.stack([next(v.pixels for k, v in c.items() if k.endswith('Combined.'+q)) for q in 'RGBA'], -1).astype('f4')
def develop(p, ev=1.25):
    x = load(p); a = np.clip(x[..., 3:], 0, 1); c = np.maximum(x[..., :3]/np.maximum(a, 1e-4), 0)*ev; k = x.shape[0]/2160
    red = np.clip((c[..., 0]-1.9*np.maximum(c[..., 1], c[..., 2]))/(c[..., 0]+1e-3)*4-.4, 0, 1)*(c[..., 0] > .02); red = gaussian_filter(red, .8*k)[..., None]
    Y = (c@np.array([.30, .59, .11], 'f4'))[..., None]; c = Y*(1-red)+c*np.array([1.25, .8, .8], 'f4')*red
    c = c*(1-.45*np.exp(-c*9)); c = np.clip(c*(2.51*c+.03)/(c*(2.43*c+.59)+.14), 0, 1)**(1/2.2); c = np.clip(c+(c-gaussian_filter(c, (22*k, 22*k, 0)))*.15+(c-gaussian_filter(c, (1.6*k, 1.6*k, 0)))*.28, 0, 1)   # clarity, then fine sharpening
    return np.concatenate([c, a], -1)
def over(bg, im, x, y, s, op=1):
    p = Image.fromarray((im*255+.5).astype('u1'), 'RGBA'); w, h = int(p.width*s), int(p.height*s); q = np.asarray(p.convert('RGBa').resize((w, h), Image.LANCZOS)).astype('f4')/255; H, W = bg.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x+w), min(H, y+h); q = q[y0-y:y1-y, x0-x:x1-x]*op; bg[y0:y1, x0:x1] = bg[y0:y1, x0:x1]*(1-q[..., 3:])+q[..., :3]
def patched(view):
    """full render with any repaired windows laid in: D/patch-NAME-x0,y0,x1,y1/LOOK-view.exr"""
    from pathlib import Path
    im = develop(f'{D}/{LOOK}-{view}.exr'); H, W = im.shape[:2]
    for p in sorted(Path(D).glob(f'patch-*/{LOOK}-{view}.exr')):
        c = [float(v) for v in p.parent.name.split('-')[-1].split(',')]; q = 45*H//3240; m = np.zeros((H, W), 'f4'); m[int(c[1]*H)+q:int(c[3]*H)-q, int(c[0]*W)+q:int(c[2]*W)-q] = 1; m = gaussian_filter(m, q/4)[..., None]; im = im*(1-m)+develop(str(p))*m
    return im
f = patched('full'); H, W = f.shape[:2]; k = H/2160
yy, xx = np.mgrid[-1:1:H*1j, -1:1:W*1j]; bg = np.repeat((.965-.05*np.clip(xx**2*.5+yy**2*.7-.1, 0, 1))[..., None], 3, -1).astype('f4')
def type_(im, t, x, y, size, shear=.17, font='impact.ttf', track=0, fill=(8, 8, 9), wide=1.):
    F = ImageFont.truetype('C:/Windows/Fonts/'+font, int(size*k*2)); w = int(sum(F.getlength(c)+track*k*2 for c in t))+int(size*k); h = int(size*k*2.6); L = Image.new('L', (w+h, h), 0); d = ImageDraw.Draw(L); X = size*k*.5
    for c in t: d.text((X, 0), c, 255, F); X += F.getlength(c)+track*k*2
    L = L.transform(L.size, Image.AFFINE, (1, shear, -shear*h*.6, 0, 1, 0), Image.BICUBIC); L = L.resize((int(L.width*wide/2), L.height//2), Image.LANCZOS); b = L.getbbox(); L = L.crop(b); im.paste(fill, (int(x*k), int(y*k)), L); return L.size
if KIND == 'double':
    b = patched('bust'); over(bg, b, int(-.015*W), int(-.06*H), 1.16)
    fade = np.clip((yy+.05)/1.0, 0, 1)[..., None]*np.clip((.35-xx)/1.1, 0, 1)[..., None]*.60; bg = bg*(1-fade)+.95*fade              # studio haze so the small figure reads
    sm = f.copy(); sm[..., 3] *= np.clip((.965-(yy+1)/2)/.045, 0, 1)*np.clip((1-np.abs(xx))/.12, 0, 1)**np.where((yy+1)/2 > .86, 1, 0); al = sm[..., 3]; g = gaussian_filter(np.where(sm[..., 3] > .9, 1., 0.), 26*k); s = .585; X, Y = int(-.012*W), int(.405*H)
    halo = np.zeros((H, W, 4), 'f4'); halo[..., :3] = .97; halo[..., 3] = np.clip(g, 0, 1)*.85; over(bg, halo, X, Y, s); over(bg, sm, X, Y, s)
else:                                                                     # cover layout: the name stands behind him
    t = Image.new('RGB', (W, H), (255, 255, 255)); type_(t, 'VEIL', 64, 70, 640, track=14, wide=1.29); bg = bg*(np.asarray(t).astype('f4')/255); over(bg, f, int(.0*W), int(.050*H), 1.0)
rng = np.random.default_rng(2); bg = bg+gaussian_filter(rng.normal(size=(H, W)), .6*max(k, .6))[..., None]*.012; im = Image.fromarray((np.clip(bg, 0, 1)*255+.5).astype('u1'))

if KIND == 'double': type_(im, 'VEIL', 62, 62, 400, track=4); type_(im, 'CHAIN BEARER', 60, 440, 86, track=2)
else: type_(im, 'CHAIN', 64, 700, 92, track=2); type_(im, "BEARER", 1090, 700, 92, track=2)
im.save(OUT); print(OUT, im.size)
