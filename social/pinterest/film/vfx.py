"""Extra screen effects for the channel art: strikes, bent-air shockwave, light rays, sparks and lens streak. No smoke."""
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, map_coordinates

def small_blur(a, s, k=4):
    H, W = a.shape; b = np.asarray(Image.fromarray(a.astype('f4')).resize((max(1, W//k), max(1, H//k)), Image.BOX))
    return np.asarray(Image.fromarray(gaussian_filter(b, s/k)).resize((W, H), Image.BICUBIC))

def bolt(d, q, a, b, w, e, depth, rough=.15):
    P = [np.array(a, float), np.array(b, float)]; amp = np.hypot(*(P[1]-P[0]))*rough
    for _ in range(7):
        Q = [P[0]]
        for u, v in zip(P, P[1:]):
            t = v-u; m = np.array([-t[1], t[0]])/(np.hypot(*t)+1e-6); Q += [(u+v)/2+m*q.normal(0, amp), v]
        P = Q; amp *= .52
    for i, (u, v) in enumerate(zip(P, P[1:])):
        f = 1-.55*i/len(P); d.line([*u, *v], fill=float(e*f), width=max(1, round(w*f)))
    if depth:
        for _ in range(4 if depth > 1 else 2):
            i = q.integers(8, len(P)-24); t = P[i+12]-P[i]; an = q.choice([-1, 1])*q.uniform(.3, .85); L = np.hypot(*(P[-1]-P[i]))*q.uniform(.25, .55)
            t = t/(np.hypot(*t)+1e-6); t = np.array([t[0]*np.cos(an)-t[1]*np.sin(an), t[0]*np.sin(an)+t[1]*np.cos(an)]); bolt(d, q, P[i], P[i]+t*L, w*.5, e*.45, depth-1, rough)

BACK = {21: (((2400, -20), (2210, 930), 6, 1.0), ((1960, -20), (1830, 500), 4, .55), ((290, -20), (110, 960), 5, .8), ((1420, -20), (1235, 860), 5, .8)),
        22: (((150, -20), (60, 1000), 6, .9), ((1330, -20), (1400, 980), 6, 1.0))}
ARCS = {21: (((560, 925), (420, 600), 3, .7), ((560, 925), (300, 1180), 3, .6), ((1100, 930), (1215, 640), 3, .8), ((1100, 930), (1420, 1080), 3, .7), ((1100, 930), (1000, 1230), 3, .5)),
        22: (((700, 1040), (330, 900), 3, .6), ((700, 1040), (1130, 880), 3, .6))}

def strikes(shape, table, seed):
    H, W = shape; s = H/1440; im = Image.new('F', (W, H)); d = ImageDraw.Draw(im); q = np.random.default_rng(seed)
    for a, b, w, e in table: bolt(d, q, np.array(a)*s, np.array(b)*s, w*s, e, 2)
    a = np.asarray(im); return gaussian_filter(a, .8*s), gaussian_filter(a, 9*s)*7, small_blur(a, 75*s)*40

def behind(x, n, moon, rad, chest):
    """on the sky, before Veil is laid over it"""
    H, W = x.shape[:2]; s = H/1440; core, near, wide = strikes((H, W), BACK[n], 5+n)
    lum = x.mean(-1, keepdims=True); x = x+wide[..., None]*np.array([.16, .36, 1.])*(.008+.65*np.minimum(lum, .5))
    x = x+core[..., None]*np.array([.80, .91, 1.])*5+near[..., None]*np.array([.10, .28, 1.])*.32
    # shockwave: a flattened ring of bent air, refraction first, then a thin lit edge
    yy, xx = np.mgrid[0:H, 0:W].astype('f4'); dx, dy = xx-chest[0], (yy-chest[1])*(1.0 if n == 22 else 1.35); r = np.hypot(dx, dy)+1e-3
    for R, w, k in (((560, 60, 26), (860, 90, 20)) if n == 21 else ((610, 50, 20),)):
        t = (r-R*s)/(w*s); p = np.exp(-t*t)*t*k*s; c = [yy+dy/r*p, xx+dx/r*p]
        x = np.stack([map_coordinates(x[..., i], c, order=1, mode='nearest') for i in range(3)], -1)
        x = x*(1+.55*np.exp(-t*t*5))[..., None]+(np.exp(-t*t*60)*.05)[..., None]*np.array([.5, .75, 1.])
    # rays from the broken moon
    k = 4; b = np.stack([np.asarray(Image.fromarray(np.minimum(np.maximum(x[..., i]-.35, 0), 3).astype('f4')).resize((W//k, H//k), Image.BOX)) for i in range(3)], -1); h, w = b.shape[:2]
    gy, gx = np.mgrid[0:h, 0:w].astype('f4'); mx, my = moon[0]/k, moon[1]/k; ray = np.zeros_like(b); N = 48
    for j in range(N):
        z = 1-.72*j/N; g = [my+(gy-my)*z, mx+(gx-mx)*z]; ray += np.stack([map_coordinates(b[..., i], g, order=1, mode='constant') for i in range(3)], -1)*(1-j/N)**1.2
    ray = np.stack([np.asarray(Image.fromarray((ray[..., i]/N*2).astype('f4')).resize((W, H), Image.BICUBIC)) for i in range(3)], -1)
    return (x+ray*np.array([.45, .66, 1.])*.5).astype('f4')

def sparks(shape, n):
    """motion-blurred embers. warm ones leave the hot letters, cold ones leave Veil"""
    H, W = shape; s = H/1440; q = np.random.default_rng(77+n); out = np.zeros((H, W, 3), 'f4')
    box = (1290, 2040, 640, 850) if n == 21 else (240, 1200, 1120, 1290); src = (800, 760) if n == 21 else (690, 1030)
    for warm, cnt in ((1, 190 if n == 21 else 110), (0, 190 if n == 21 else 90)):
        for size, blur, share, e in ((1.6, .6, .72, 5.), (3.2, 1.6, .22, 3.6), (9, 6, .06, 1.3)):
            im = Image.new('F', (W, H)); d = ImageDraw.Draw(im)
            for _ in range(int(cnt*share)):
                if warm:
                    p = np.array([q.uniform(box[0], box[1]), q.uniform(box[2], box[3])]); up = 60+q.exponential(120); p += [q.normal(0, 30)+up*.35, -up*.9+q.normal(0, 30)]; v = np.array([.45+q.normal(0, .45), -1+q.normal(0, .3)])
                else:
                    a = q.uniform(0, 6.283); r = 170+q.exponential(260); p = np.array([src[0]+r*np.cos(a), src[1]+r*np.sin(a)*.8]); v = np.array([np.cos(a), np.sin(a)])
                L = q.exponential(13)+2; t = p+v*L; d.line([*(p*s), *(t*s)], fill=float(q.uniform(.35, 1)), width=max(1, round(size*s)))
            m = gaussian_filter(np.asarray(im), blur*s+.3); out += m[..., None]*np.array([1., .36, .07] if warm else [.45, .72, 1.], 'f4')*e
    return out

def front(x, n, chest, moon, text):
    H, W = x.shape[:2]; s = H/1440; text = gaussian_filter(text, .7*s)
    shade = np.clip(small_blur(text, 26*s)*1.5+small_blur(text, 70*s)*1.1, 0, 1)*(1-text); x = x*(1-.80*shade)[..., None]   # the name sits in its own pool of dark
    rim = np.clip(gaussian_filter(text, 5*s)-text, 0, 1); x = x+(rim[..., None]*np.array([1., .30, .05])*.75).astype('f4')
    keep = 1-.97*np.clip(gaussian_filter(text, 7*s)*2.5, 0, 1); core, near, _ = strikes((H, W), ARCS[n], 40+n)
    core, near = core*keep, near*keep
    x = x+core[..., None]*np.array([.78, .90, 1.])*3.2+near[..., None]*np.array([.10, .28, 1.])*.20
    x = x+sparks((H, W), n)*keep[..., None]
    yy, xx = np.mgrid[0:H, 0:W].astype('f4'); dx, dy = (xx-chest[0])/s, (yy-chest[1])/s          # anamorphic streak through the heart light
    x = x+((np.exp(-np.abs(dy)/2.2)*.55+np.exp(-np.abs(dy)/14)*.05)*np.exp(-np.abs(dx)/(420 if n == 21 else 330)))[..., None]*np.array([.22, .48, 1.])
    return x.astype('f4')

# ---------------------------------------------------------------- profile picture: Veil inside a ring of his own lightning
def pfp_back(S):
    """his own reels glowing on the wall behind him, out of focus"""
    import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import wall
    w = wall.wall()[:, 560:2000]; w = np.stack([gaussian_filter(np.asarray(Image.fromarray(w[..., i]).resize((S, S), Image.LANCZOS)), 2.6*S/1440) for i in range(3)], -1)**2.2
    l = w.mean(-1, keepdims=True); w = (l*.55+w*.45)*np.array([.42, .72, 1.6]); yy, xx = np.mgrid[-1:1:S*1j, -1:1:S*1j]
    red = np.array([1.5, .10, .16])*(np.exp(-((xx-.62)/.42)**2-((yy-.35)/.6)**2)*.10*(.35+3*l[..., 0]))[..., None]; return (red+w*.34*(1-.55*np.exp(-(xx/.5)**2-(yy/.7)**2))[..., None]).astype('f4')

def pfp_front(x):
    S = x.shape[0]; k = S/1440; yy, xx = np.mgrid[0:S, 0:S].astype('f4'); c = S/2; r = np.hypot(xx-c, yy-c); R = 652*k
    x = x*(1-.86*np.clip((r-R)/(10*k), 0, 1))[..., None]; q = np.random.default_rng(6); im = Image.new('F', (S, S)); d = ImageDraw.Draw(im); th = np.linspace(0, 2*np.pi, 2400)
    def noise(amp, lo, hi):
        f = np.arange(lo, hi); return amp*sum(np.sin(j*th+q.uniform(0, 6.28))*q.normal()/j**.75 for j in f)/np.sqrt((1/f**1.5).sum())
    for i, (amp, w, e) in enumerate(((3, 8, 1.), (8, 4, .8), (13, 3, .6), (18, 2, .5), (24, 2, .35))):
        rr = R+(noise(amp, 5, 160))*k; g = np.clip(.62+.5*noise(1, 2, 7), .12, 1); P = np.stack([c+rr*np.cos(th), c+rr*np.sin(th)], 1)
        for a, b, v in zip(P, P[1:], g): d.line([*a, *b], fill=float(e*v), width=max(1, round(w*(.45+.75*v)*k)))
    for _ in range(26):                                                       # tongues of charge licking off the ring
        a = q.uniform(0, 6.28); da = q.choice([-1, 1])*q.uniform(.12, .34); o = q.choice([q.uniform(-75, -25), q.uniform(16, 46)]); u = np.array([np.cos(a), np.sin(a)]); v = np.array([np.cos(a+da), np.sin(a+da)]); bolt(d, q, c+u*R, c+v*(R+o*k), 3*k, .7, 1, .10)
    a = np.asarray(im); core = gaussian_filter(a, .9*k); near = gaussian_filter(a, 8*k)*5; wide = small_blur(a, 44*k)*16
    x = x+core[..., None]*np.array([.80, .92, 1.])*6+near[..., None]*np.array([.10, .32, 1.])*.75+wide[..., None]*np.array([.05, .18, .85])*.30
    m = np.zeros((S, S), 'f4')                                               # cold sparks thrown off the ring
    for size, blur, n, e in ((1.8, .6, 110, 5), (4, 2.2, 34, 3), (13, 9, 9, 1.4)):
        im = Image.new('F', (S, S)); d = ImageDraw.Draw(im)
        for _ in range(n):
            t = q.uniform(0, 6.28); p = c+np.array([np.cos(t), np.sin(t)])*(R-abs(q.normal(0, 95))*k); w = np.array([-np.sin(t), np.cos(t)])*q.exponential(12)*k; d.line([*p, *(p+w)], fill=float(q.uniform(.3, 1)), width=max(1, round(size*k)))
        m += gaussian_filter(np.asarray(im), blur*k+.3)*e
    return (x+m[..., None]*np.array([.50, .76, 1.])).astype('f4')

# ---------------------------------------------------------------- Pinterest stills
def studio_back(H, W):
    """a dark photographic backdrop with one soft pool of light behind the figure"""
    yy, xx = np.mgrid[-1:1:H*1j, -1:1:W*1j]; g = np.exp(-(xx/.85)**2-((yy+.12)/.62)**2)
    return (g[..., None]*np.array([.050, .070, .115])+np.array([.004, .005, .008])).astype('f4')

def pin_front(x, cfg, far, k, H, W, chest, u, alpha):
    """lightning that crawls round the outline and jumps outwards, plus motion-blurred sparks. u = pixels per block unit"""
    if 'pin' not in cfg and not cfg.get('chains') or cfg.get('stand'): return x
    s = H/2160; q = np.random.default_rng(12+cfg['n']); deep, hot = [np.array(c) for c in cfg.get('pin', ((.05, .24, 1.), (.62, .84, 1.)))[:2]]
    im = Image.new('F', (W, H)); d = ImageDraw.Draw(im); ys, xs = np.nonzero((far > .05) & (far < .30)); pick = lambda: q.integers(len(xs))
    for i in range(cfg.get('bolts', 34 if cfg.get('storms') else 16)):
        j = pick(); a = np.array([xs[j], ys[j]], float)*k; v = a-np.array(chest); v /= np.hypot(*v)+1e-6
        big = i < (11 if cfg.get('storms') else 4); L = u*(q.uniform(2.4, 4.4) if big else q.uniform(.5, 1.4)); an = q.normal(0, .5); v = np.array([v[0]*np.cos(an)-v[1]*np.sin(an), v[0]*np.sin(an)+v[1]*np.cos(an)])
        bolt(d, q, a, a+v*L, (6 if big else 3)*s, 1. if big else .7, 2 if big else 1, .16)
    a = np.asarray(im); core, near, wide = gaussian_filter(a, .8*s+.2), gaussian_filter(a, 8*s)*5, small_blur(a, 46*s)*16
    x = x+core[..., None]*(hot*.7+.3)*5+near[..., None]*deep*.55+wide[..., None]*deep*.22
    ss = 2                                                                     # sparks: thin, tapered, bright at the head, drawn at double size so no edge is jagged
    for size, blur, n, e in ((1.5, .5, 260, 6.5), (2.8, 1.5, 46, 4.5), (13, 9, 9, .9)):
        im = Image.new('F', (W*ss, H*ss)); d = ImageDraw.Draw(im)
        for _ in range(n):
            t = q.uniform(0, 6.283); r = u*(1.5+q.exponential(1.9)); p = np.array(chest)+np.array([np.cos(t)*r*.8, np.sin(t)*r]); v = np.array([np.cos(t)*.6, np.sin(t)*.4-.9])+q.normal(0, .22, 2)
            v *= (2+q.exponential(11))*s; g = q.uniform(.15, 1); b_ = q.normal(0, .25)*np.array([-v[1], v[0]]); N_ = 10; w = size*s*ss*q.uniform(.6, 1.25)
            C = [(p+v*h+b_*h*(1-h))*ss for h in np.linspace(0, 1, N_+1)]
            for m, (a0, a1) in enumerate(zip(C, C[1:])):
                h = (m+1)/N_; rr_ = max(.5, w*h**.7*.5); d.line([*a0, *a1], fill=float(g*h**1.6), width=max(1, round(rr_*2))); d.ellipse([a1[0]-rr_, a1[1]-rr_, a1[0]+rr_, a1[1]+rr_], fill=float(g*h**1.6))
        g_ = np.asarray(im.resize((W, H), Image.BOX)); x = x+((gaussian_filter(g_, blur*s+.25)*e+gaussian_filter(g_, 5*s)*1.2)*(1-.85*alpha))[..., None]*(hot*.45+deep*.55)
    return x.astype('f4')
