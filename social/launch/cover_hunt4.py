"""THE HUNT cover from the poster render (Veil hauls the chained dragon). cover_hunt4.py fire|ice SHOTDIR OUT   SHOTDIR holds 9.png and 9/out.exr"""
import sys, numpy as np, OpenEXR; from PIL import Image, ImageDraw; from scipy.ndimage import gaussian_filter as gf, shift, zoom
ST, SD, OUT_ = sys.argv[1:4]; W, H = 1080, 1920; f = lambda im: np.asarray(im).astype('f4')/255; blur = lambda x, s: gf(x, (s, s, 0) if x.ndim == 3 else s); st = lambda x, a, b: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
a = f(Image.open(SD+'/9.png').convert('RGB').resize((W, H), 3)); ch = OpenEXR.File(SD+'/9/out.exr', separate_channels=True).channels(); pick = lambda s: next(v.pixels for k, v in ch.items() if s in k).astype('f4')
z, ix = pick('epth'), pick('Index'); z = z[..., 0] if z.ndim == 3 else z; up = lambda m: np.clip(f(Image.fromarray((m*255).astype('u1')).resize((W, H), 3)), 0, 1)
far, hero, drag = up((z > 1e5).astype('f4')), up((np.abs(ix-1) < .3).astype('f4')), up((np.abs(ix-2) < .3).astype('f4')); near = np.clip(hero+drag, 0, 1); rock = np.clip(1-far-near, 0, 1)[..., None]; yy, xx = np.mgrid[0:H, 0:W].astype('f4'); Y = (a@np.array([.3, .59, .11], 'f4'))[..., None]
fire = ST == 'fire'; lo, mid, hi = [np.array(c, 'f4') for c in (((.05, .0, .13), (.46, .06, .95), (1.0, .55, 1.0)) if fire else ((.10, .0, .05), (.95, .10, .12), (1.0, .70, .35)))]
S_ = np.clip((blur(Y, 1.2)-.12)*1.45, 0, 1); sky = np.where(S_ < .5, lo+(mid-lo)*S_*2, mid+(hi-mid)*(S_*2-1)); cx, cy = 640, 1150; G = np.exp(-(((xx-cx)/560)**2+((yy-cy)/520)**2))[..., None]
sky = sky*(.62+.5*G)+G*np.array((1.0, .16, .62) if fire else (1., .42, .06), 'f4')*.42; F_ = far[..., None]; col = (Y*np.array((.62, .42, 1.15) if fire else (1.05, .42, .50), 'f4')*1.05)
nr = near[..., None]; sat = Y+(a-Y)*1.7; a = sky*F_+col*rock+np.clip(sat, 0, 1.2)*np.clip(1-F_-rock, 0, 1)
edge = np.clip(blur(far, 7)-.08, 0, 1)*near; a = a+edge[..., None]*np.array((1.0, .30, .95) if fire else (1., .45, .12), 'f4')*.55                                # the sky's colour catches every edge
ringh = np.clip(blur(hero, 26)-hero, 0, 1)*(1-drag*.4); a = a*(1-.25*ringh[..., None])+ringh[..., None]*np.array([.10, .50, 1.3], 'f4')*.75                               # his blue aura, tight round the body
LG = Image.new('L', (W, H)); DL = ImageDraw.Draw(LG); rg = np.random.default_rng(12)
def bolt(p, e, w, dep):
    P = [np.array(p, float), np.array(e, float)]; am = np.linalg.norm(P[1]-P[0])*.13
    for _ in range(6): P = [x for u, v in zip(P, P[1:]) for x in (u, (u+v)/2+rg.normal(size=2)*am)]+[P[-1]]; am *= .55
    for i, (u, v) in enumerate(zip(P, P[1:])): DL.line((*u, *v), fill=255, width=max(1, int(w*(1-.5*i/len(P)))))
    for _ in range(3 if dep else 0): i = rg.integers(8, len(P)-20); t = P[i+12]-P[i]; bolt(P[i], P[i]+t/np.linalg.norm(t)*rg.uniform(120, 300)+rg.normal(size=2)*60, w*.5, dep-1)
bolt((70, -20), (40, 1000), 9, 1); bolt((1000, -20), (930, 1080), 11, 1); bolt((560, 640), (600, 1080), 7, 1)
lg = blur(f(LG), 1.)*far; lc = np.array([1.0, .62, 1.0] if fire else [1., .80, .50], 'f4'); a = np.clip(a, 0, 1.1)+lg[..., None]*1.2+(blur(lg, 10)[..., None]*2.2+blur(lg, 60)[..., None]*2.4)*lc*(1-.8*nr)
g = f(Image.open(f'work4/type_{ST}.png')); al = np.zeros((H, W), 'f4'); rgb = np.zeros((H, W, 3), 'f4'); y0 = 120; al[y0:y0+760] = g[..., 3]; rgb[y0:y0+760] = g[..., :3]; vis = 1-near
sd = (np.clip(blur(shift(al, (22, 0), order=1), 20)*1.6, 0, 1)*vis)[..., None]; a = np.clip(a, 0, 1.2)*(1-.80*sd); k = (al*vis)[..., None]; a = a*(1-k)+rgb*k; hl_ = np.clip(rgb.min(-1)-.75, 0, 1)*al*vis; a = a+blur(hl_, 10)[..., None]*1.6
q = np.random.default_rng(7); im = Image.new('L', (W, H)); D = ImageDraw.Draw(im)
for _ in range(130): x, y, s_ = q.uniform(0, W), q.uniform(300, 1900), q.random()**3; an = q.uniform(-2.2, -.9); l = 4+34*s_; D.line((x, y, x+np.cos(an)*l, y+np.sin(an)*l), fill=int(120+135*q.random()), width=int(1+4*s_))
sp = f(im)*(1-.75*al)*(1-.85*hero); a = a+(blur(sp, 1)[..., None]*1.1+blur(sp, 9)[..., None]*1.5)*np.array([1., .45, .95] if fire else [1., .55, .15], 'f4')
a = np.clip(a*(1-.40*st(yy, 1700, 1920))[..., None], 0, 1); a = a+(a-blur(a, 1.4))*.2; Image.fromarray((np.clip(a, 0, 1)*255).astype('u1')).save(OUT_, quality=95)
