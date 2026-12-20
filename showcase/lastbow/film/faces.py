"""The vampire's acting. paint(p) draws one face from a set of dials, at(n, t) says which face he makes at second t of film shot n.
python faces.py paint OUTDIR SIZE KEY...     python faces.py keys SHOT FROM TO STEP     python faces.py sheet OUT.png"""
import sys, math, json
import numpy as np
from math import pi
from pathlib import Path
try: from PIL import Image, ImageDraw, ImageFilter
except ImportError: pass                                                         # Blender only needs the timing, not the painter
# bi bm bo: brow height at the nose, middle and temple. br: extra lift of one brow. lid: upper lid closes (minus = wide open). lidr: extra for one eye. slant: lid pressed down at the nose. lo: lower lid rises.
# pup iris: size. gx gy: where he looks. cl cr: mouth corners. mw: mouth width. sag: middle of the mouth hangs. op: mouth opens. bite: teeth closed. dark: shade round the eyes. wr: wrinkles at the nose
DIALS = ('bi', 'bm', 'bo', 'br', 'lid', 'lidr', 'slant', 'lo', 'pup', 'iris', 'gx', 'gy', 'cl', 'cr', 'mw', 'sag', 'op', 'bite', 'dark', 'wr')
BASE = dict.fromkeys(DIALS, 0.); BASE.update(pup=1., iris=1.)
def D_(**k): return dict(BASE, **k)
FACE = dict(
 calm=D_(),
 respect=D_(lid=.97, bi=.010, bm=.008, cl=.006, cr=.010),
 cocky=D_(bi=-.016, bm=-.004, br=.052, lid=.30, slant=.012, lo=.016, cl=.004, cr=.052, mw=.018, sag=.012, op=.010, bite=1., gx=.006, dark=.25),
 grin=D_(bi=-.026, bm=.020, bo=.022, lid=-.16, slant=.010, lo=.014, pup=.48, iris=.80, cl=.066, cr=.070, mw=.062, sag=.040, op=.058, bite=1., dark=1., wr=.25),
 anger=D_(bi=-.066, bm=-.030, bo=.016, lid=.06, slant=.046, lo=.018, pup=.62, iris=.90, cl=-.012, cr=-.004, mw=.040, sag=-.022, op=.050, bite=1., dark=.75, wr=1.),
 shout=D_(bi=-.060, bm=-.020, bo=.022, lid=-.10, slant=.034, lo=.010, pup=.52, iris=.86, cl=-.004, cr=.002, mw=.030, sag=.020, op=.118, bite=0., dark=.75, wr=1.),
 shock=D_(bi=.074, bm=.050, bo=.010, lid=-.34, lo=-.016, pup=.36, iris=.68, cl=-.012, cr=-.014, mw=-.028, sag=.010, op=.052, bite=0., dark=.35),
 pain=D_(bi=.016, bm=-.034, bo=-.022, lid=.97, lidr=-.50, slant=.020, lo=.030, pup=.7, cl=-.020, cr=.004, mw=.036, sag=-.026, op=.054, bite=1., dark=.6, wr=.9),
 fear=D_(bi=.092, bm=.030, bo=-.022, lid=-.28, lo=-.010, pup=.30, iris=.64, cl=-.020, cr=-.022, mw=-.010, sag=-.012, op=.022, bite=1., dark=.45))
ACT = {
 1: [(0, 'respect'), (.80, 'respect'), (.98, 'calm'), (1.30, 'calm'), (1.50, 'cocky')],
 2: [(0, 'cocky')],
 3: [(0, 'cocky'), (.16, 'cocky'), (.30, 'grin'), (.48, 'grin'), (.62, 'shout'), (.86, 'shout'), (.98, 'anger'), (1.12, 'anger'), (1.20, 'shout'), (1.36, 'shout'), (1.50, 'grin'), (1.66, 'grin'), (1.78, 'anger'), (1.94, 'anger'), (2.06, 'shock'), (2.36, 'shock'), (2.44, 'pain'), (3.00, 'pain'), (3.22, 'anger'), (3.46, 'anger'), (3.56, 'shout'), (3.92, 'shout'), (4.04, 'shock'), (4.62, 'shock'), (4.80, 'pain'), (5.00, 'pain'), (5.22, 'anger'), (5.52, 'anger'), (5.66, 'shock'), (5.74, 'shock'), (5.82, 'pain'), (6.30, 'pain'), (6.62, 'anger')],
 4: [(0, 'grin'), (.34, 'grin'), (.44, 'anger'), (.74, 'anger'), (.96, 'grin'), (1.26, 'grin'), (1.46, 'shock'), (1.62, 'shock'), (1.80, 'shout'), (1.98, 'shout'), (2.14, 'cocky')],
 5: [(0, 'grin'), (.20, 'grin'), (.36, 'shock'), (1.20, 'shock'), (1.60, 'fear')], 6: [(0, 'fear')],
 7: [(0, 'calm'), (.70, 'calm'), (1.0, 'respect')]}
def at(n, t, fps=24):
    K = ACT[n]; a = b = K[0]
    for k in K:
        if k[0] <= t: a = b = k
        else: b = k; break
    u = 0 if b[0] == a[0] else min(1, max(0, (t-a[0])/(b[0]-a[0]))); u = u*u*(3-2*u); p = {d: FACE[a[1]][d]*(1-u)+FACE[b[1]][d]*u for d in DIALS}
    if p['lid'] < .6:                                                              # eyes are never still: small darts, and a tremble when he is scared
        h = lambda k: math.sin(k*127.1+n*31.7)*.5+math.sin(k*311.7)*.5; s = int(t*3.2); p['gx'] += .006*h(s); p['gy'] += .003*h(s+50); tr = max(0, .6-p['pup'])/.3; p['gx'] += .0016*tr*h(int(t*fps)+9); p['op'] += .004*tr*h(int(t*fps)+3)*(p['op'] > .02)
    return p
STEP = dict(pup=.04, iris=.04, bite=.25, dark=.1, wr=.1, lid=.03, lidr=.05, gx=.002, gy=.002)
def key(p): return '_'.join(str(round(p[d]/STEP.get(d, .004))) for d in DIALS)      # equal keys share one picture
def unkey(k): return {d: int(v)*STEP.get(d, .004) for d, v in zip(DIALS, k.split('_'))}

def paint(p, Z=2048):
    def bez(*P, n=60):
        P = np.array(P, float); t = np.linspace(0, 1, n)[:, None]; Q = [np.repeat(q[None], n, 0) for q in P]
        while len(Q) > 1: Q = [a*(1-t)+b*t for a, b in zip(Q, Q[1:])]
        return Q[0]
    def mask(*polys, blur=0):
        im = Image.new('L', (Z, Z)); d = ImageDraw.Draw(im)
        for q in polys: d.polygon([(x*Z, (1-y)*Z) for x, y in q], fill=255)
        if blur: im = im.filter(ImageFilter.GaussianBlur(blur*Z))
        return np.asarray(im, 'f4')/255
    def stroke(P, w):
        P = np.asarray(P); d = np.gradient(P, axis=0); n = np.stack([-d[:, 1], d[:, 0]], -1); n /= np.linalg.norm(n, axis=1)[:, None]+1e-9; r = np.array([w(t) for t in np.linspace(0, 1, len(P))])[:, None]/2; return np.concatenate([P+n*r, (P-n*r)[::-1]])
    yy, xx = np.mgrid[0:Z, 0:Z].astype('f4'); U, V = (xx+.5)/Z, 1-(yy+.5)/Z; C = np.ones((Z, Z, 3), 'f4')*np.array([212, 188, 180], 'f4')/255; E = np.zeros((Z, Z, 3), 'f4')
    def blob(x, y, sx, sy): return np.exp(-(((U-x)/sx)**2+((V-y)/sy)**2))
    def over(c, m):
        nonlocal C
        if m.max() <= 0: return
        m = m[..., None]; C = C*(1-m)+(np.array(c, 'f4')/255 if not isinstance(c, np.ndarray) or c.ndim == 1 else c)*m
    def line(P, w, blur): return mask(stroke(P, w), blur=blur)
    side = np.clip((.5-np.abs(U-.5))/.16, 0, 1); EY = .080; dk = p['dark']; smile = max(0, (p['cl']+p['cr'])/2)
    over((150, 122, 140), .62*np.clip((V-.62)/.14, 0, 1)*side)
    for s in (-1, 1):
        S_ = np.array([s, 1]); O_ = np.array([.5, 0])
        over((98, 42, 64), (.55+.30*dk)*blob(.5+s*.228, .512, .125, .060+.012*dk)); over((66, 22, 42), (.40+.35*dk)*blob(.5+s*.27, .455, .070+.02*dk, .018+.010*dk))
        over((140, 102, 112), .20*line(O_+S_*bez((.40, .395), (.30, .330), (.205, .255)), lambda t: .10*np.sin(pi*min(1, .25+t*.75))+.01, .028)); over((252, 238, 234), .55*line(O_+S_*bez((.385, .440), (.30, .412), (.215, .400)), lambda t: .040*np.sin(pi*t), .014))
        over((146, 104, 114), .40*line(O_+S_*bez((.020, .575), (-.006, .48), (.006, .372)), lambda t: .020+.010*t, .010)); over((104, 54, 64), .75*mask(stroke(O_+S_*bez((.012, .352), (.030, .349+.006*p['wr']), (.043, .362+.010*p['wr'])), lambda t: .008*np.sin(pi*t)+.001), blur=.0018))
        c = p['cr'] if s > 0 else p['cl']; fold = min(1, (max(0, c)*11+p['wr']*.55+p['op']*2.2))                                                      # crease from the nose to the corner of the mouth
        over((112, 66, 80), .62*fold*line(O_+S_*bez((.060, .380), (.125+p['mw']*.6, .345), (.142+p['mw'], .232+c*.8)), lambda t: .011*np.sin(pi*min(1, .1+t*.9))+.001, .0050)); over((250, 232, 228), .35*fold*line(O_+S_*bez((.085, .392), (.155+p['mw']*.6, .352), (.172+p['mw'], .25+c*.8)), lambda t: .030*np.sin(pi*t), .012))
        if p['wr'] > .05:
            for i in range(3): over((120, 66, 80), .60*p['wr']*line(O_+S_*bez((.008, .500+.020*i), (.026, .512+.022*i), (.046, .498+.026*i)), lambda t: .0050*np.sin(pi*t)+.0006, .0016))
            over((96, 48, 66), .65*p['wr']*line(O_+S_*bez((.022, .560), (.030, .605), (.020, .650)), lambda t: .0075*np.sin(pi*t)+.0006, .0024))
    over((255, 246, 242), .55*blob(.5, .45, .012, .085)); over((255, 248, 246), .5*blob(.5, .378, .018, .014)); over((140, 98, 106), .45*blob(.5, .338, .035, .010)); over((150, 108, 116), .50*blob(.5, .172-p['op']*.5, .060, .014))
    low = bez((.342, .454), (.292, .380+p['lo']), (.172, .354+p['lo']), (.092, .386)); ly = lambda x: np.interp(x, low[::-1, 0], low[::-1, 1])
    for s in (-1, 1):
        cl = p['lid']+(p['lidr'] if s > 0 else 0)
        def F(P, s=s): P = np.array(P, float).reshape(-1, 2); return np.stack([.5+s*P[:, 0], P[:, 1]+EY], -1)
        def lid(P):
            """moves everything that sits on the upper lid"""
            P = np.array(P, float).reshape(-1, 2); x = P[:, 0]; y = P[:, 1]; k = np.sin(pi*np.clip((x-.07)/.29, 0, 1))**.7; y0 = np.clip(y-ly(x), 0, None); y = y-max(0, cl)*y0-min(0, cl)*.085*k-p['slant']*np.clip((.24-x)/.15, 0, 1)**1.2*(1-max(0, cl)*.6); return np.stack([x, np.maximum(y, ly(x)-.004)], -1)
        up = lid(bez((.092, .386), (.145, .452), (.245, .484), (.342, .454))); eye = mask(F(np.concatenate([up, low])))
        if cl < .90:
            over((218, 206, 208), eye); top = np.interp(np.abs(U-.5), up[:, 0], up[:, 1])+EY; over((92, 60, 76), eye*np.clip((V-top+.038)/.035, 0, 1)*.85)
            if dk > .3:                                                           # red veins in the white when he loses control
                r_ = np.random.default_rng(5)
                for i in range(9): a = r_.uniform(0, 2*pi); P0 = np.array([.219+.125*np.cos(a), .421+.055*np.sin(a)]); P1 = np.array([.219+.060*np.cos(a+.3), .421+.030*np.sin(a+.3)]); over((196, 40, 48), .55*min(1, dk)*eye*line(F(bez(P0, (P0+P1)/2+r_.normal(0, .010, 2), P1)), lambda t: .0030*(1-t)+.0006, .0006))
            ix, iy = .5+s*.219+p['gx'], .421+EY+p['gy']; k = p['iris']; q = np.sqrt(((U-ix)/(.059*k))**2+((V-iy)/(.069*k))**2); g = np.clip((iy+.069*k-V)/(.138*k), 0, 1)
            iris = np.stack([.22+.70*g, .004+.06*g**2.4, .015+.06*g**2.4], -1); rays = .80+.20*np.sin(np.arctan2(V-iy, U-ix)*34)*np.clip((q-.35)/.3, 0, 1); iris = iris*rays[..., None]; soft = 1-np.clip((q-1)/.05+.5, 0, 1); over(iris, soft*eye); E += iris*(soft*eye*np.clip((1-q)*6, 0, 1))[..., None]
            over((34, 2, 8), eye*soft*np.clip((q-.80)/.12, 0, 1)*.92); sl = np.sqrt(((U-ix)/(.0125*p['pup']*k+.001))**2+((V-iy+.002)/(.048*k*(.45+.55*p['pup'])))**2); sm = np.clip((1-sl)*5, 0, 1)*eye; over((4, 0, 1), sm); E *= (1-sm)[..., None]
            over((255, 240, 240), np.clip((1-np.sqrt(((U-ix+.020*k)/.0115)**2+((V-iy-.020*k)/.0125)**2))*5, 0, 1)*eye)
        lash = lid(np.concatenate([bez((.080, .373), (.142, .458), (.245, .494), (.342, .460), n=80), bez((.342, .460), (.358, .459), (.374, .467), n=40)[1:]]))
        over((20, 12, 17), mask(stroke(F(lash), lambda t: .005+.019*np.sin(pi*min(1, t*1.02))**.8*(.55+.6*t)), blur=.0004)); cr = lid(bez((.122, .474), (.200, .517), (.305, .507))); over((120, 78, 88), .85*mask(stroke(F(cr), lambda t: .0055*np.sin(pi*t)+.0006), blur=.0006))
        over((64, 34, 44), .9*mask(stroke(F(bez((.178, .360+p['lo']*.75), (.275, .368+p['lo']*.75), (.338, .442))), lambda t: .0015+.0065*t), blur=.0005))
        if p['lo'] > .012: over((120, 70, 86), .55*line(F(bez((.130, .338), (.215, .318+p['lo']*.3), (.315, .350))), lambda t: .0070*np.sin(pi*t)+.0006, .0022))
        b_ = p['br'] if s > 0 else -p['br']*.12; B = [stroke(F(bez((.064+.006*i+.006*(p['bi'] < -.04), .488+.005*i+p['bi']), (.20, .540+.005*i+p['bm']*1.6+b_*1.5), (.384-.012*i, .570-.002*i+p['bo']+b_*.6)))+np.array([0, .0015*np.sin(i*2.1)]), lambda t: .0016+.0135*np.sin(pi*min(1, .12+t*.95))) for i in range(5)]; over((62, 52, 64), mask(*B, blur=.0006))
    my = .232; cl, cr, mw, sag, op = (p[k] for k in ('cl', 'cr', 'mw', 'sag', 'op')); xl, xr = .405-mw, .600+mw; yl, yr = my-.004+cl, my+.018+cr-.012*min(1, op/.05); mid_y = my-sag*.6
    m = bez((xl, yl), (xl+.30*(xr-xl), mid_y+.004-sag*.5), (xl+.67*(xr-xl), mid_y-.004-sag*.5), (xr, yr)); e_ = np.sin(pi*np.linspace(0, 1, 60))**.55; top, bot = m+np.stack([0*e_, e_*op*.42], -1), m-np.stack([0*e_, e_*op*.66], -1); T = np.linspace(0, 1, 60)
    lip_u = np.concatenate([top+np.stack([0*T, .0045+.017*np.sin(pi*T)**.8-.010*np.exp(-((T-.49)/.055)**2)], -1), top[::-1]]); lip_l = np.concatenate([bot, (bot-np.stack([0*T, .003+.034*np.sin(pi*T)**1.3*(1-min(.45, op*4))], -1))[::-1]])
    over((158, 88, 98), .80*mask(lip_u, blur=.0022)); over((182, 108, 116), .80*mask(lip_l, blur=.0030)); over((240, 190, 192), .50*blob(.505, bot[30, 1]-.020, .030, .006))
    if op > .006:
        hole = mask(np.concatenate([top, bot[::-1]]), blur=.0006); over((38, 4, 12), hole)
        if p['bite'] < .5 and op > .05: over((150, 40, 52), hole*blob(.5, bot[30, 1]+.004, .060+mw, op*.30)*.9)
        hu = np.minimum(e_*op*(1.08*.52 if p['bite'] > .5 else .30), .042); seam = top-np.stack([0*T, hu], -1); over((236, 228, 220), hole*mask(np.concatenate([top, seam[::-1]]), blur=.0005))
        if p['bite'] > .3 or op > .08: hl = e_*op*(.50 if p['bite'] > .5 else .16); over((220, 208, 202), hole*mask(np.concatenate([bot+np.stack([0*T, hl], -1), bot[::-1]]), blur=.0005)*min(1, p['bite']+.6))
        n_ = 11
        for i in range(1, n_): x = int(round(i/n_*59)); a, b = top[x], bot[x]; b = b if p['bite'] > .5 else seam[x]; over((120, 74, 78), .62*hole*line(np.linspace(a, b, 12), lambda t: .0026, .0007))
        if p['bite'] > .5: over((70, 20, 30), hole*mask(stroke(seam, lambda t: .0042*np.sin(pi*t)+.0006), blur=.0006))
    over((44, 8, 18), mask(stroke(top if op > .006 else m, lambda t: .0016+.0062*np.sin(pi*t)**.7), blur=.0005))
    if op > .006: over((70, 20, 30), .8*mask(stroke(bot, lambda t: .0012+.0034*np.sin(pi*t)**.7), blur=.0006))
    for x_, l in ((.28, .027+op*.28), (.74, .030+op*.28)):
        i = int(x_*59); x, y = top[i]; y += .001; l = min(l, .052); Q = np.concatenate([bez((x-.012, y+.002), (x-.008, y-.012), (x, y-l)), bez((x, y-l), (x+.008, y-.011), (x+.012, y+.002))]); over((90, 36, 48), .7*mask(Q+np.array([.0018, -.0025]), blur=.0010)); over((253, 250, 244), mask(Q, blur=.0004))
    for x, y, s in ((xl, yl, -1), (xr, yr, 1)): over((110, 56, 68), .6*blob(x, y, .010, .009))
    return np.clip(C, 0, 1), np.clip(E, 0, 1)
if __name__ == '__main__':
    a = sys.argv[1:]; to8 = lambda x: Image.fromarray((x*255+.5).astype('u1'))
    if a[0] == 'paint':
        O = Path(a[1]); O.mkdir(parents=True, exist_ok=True); z = int(a[2])
        for k in a[3:]:
            if (O/f'{k}.g.jpg').exists(): continue
            c, e = paint(unkey(k), z); to8(c).save(O/f'{k}.c.jpg', quality=95, subsampling=0); to8(e).save(O/f'{k}.g.jpg', quality=90, subsampling=0)
    elif a[0] == 'names': print(' '.join(key(FACE[k]) for k in FACE))
    elif a[0] == 'keys': n, f0, f1, st = map(int, a[1:5]); print('\n'.join(dict.fromkeys(key(at(n, f/24)) for f in range(f0, f1, st))))
    else:
        N = list(FACE); w = 480; S = Image.new('RGB', (5*w, 2*w)); d = ImageDraw.Draw(S)
        for i, k in enumerate(N): S.paste(to8(paint(FACE[k], 1024)[0]).crop((80, 180, 944, 1024)).resize((w, w)), (i % 5*w, i//5*w)); d.text((i % 5*w+10, i//5*w+8), k, fill='yellow')
        S.save(a[1])
