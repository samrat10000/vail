"""Face of the Gaoler: dead grey skin, pale eyes awake in black hollows, cracked lips, old cuts.  python gaoler_paint.py OUTDIR SIZE"""
import sys
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
LB = Path(__file__).resolve().parents[3]/'lastbow/film/faces.py'; s = LB.read_text(encoding='utf8'); s = s[:s.index("if __name__ == '__main__'")]
def sub(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
i = s.index('    for x_, l in ((.28, .027'); j = s.index('    for x, y, s in ((xl, yl, -1)'); s = s[:i]+s[j:]
sub('np.stack([.22+.70*g, .004+.06*g**2.4, .015+.06*g**2.4], -1)', 'np.stack([.60+.36*g, .60+.34*g, .54+.30*g], -1)'); sub("/(.0125*p['pup']*k+.001)", "/(.020*p['pup']*k+.001)"); sub("/(.048*k*(.45+.55*p['pup']))", "/(.022*k*p['pup']+.001)")
ns = dict(__name__='faces'); exec(compile(s, 'faces', 'exec'), ns); O = Path(sys.argv[1]); Z = int(sys.argv[2]); O.mkdir(parents=True, exist_ok=True)
F = dict(stare=dict(ns['FACE']['grin'], op=.0, bite=0, cl=-.008, cr=-.004, mw=.030, sag=-.020, pup=.62, lid=.10, bi=-.030, bm=-.010, dark=1., wr=.45), grin=dict(ns['FACE']['grin'], pup=.6), roar=dict(ns['FACE']['shout'], pup=.6))
for k, p in F.items():
    f, e = ns['paint'](p, Z); yy, xx = np.mgrid[0:Z, 0:Z].astype('f4')/Z; V = 1-yy; U = xx; y = f@np.array([.35, .45, .20], 'f4')
    g = np.random.default_rng(2); up = lambda n: np.asarray(Image.fromarray((g.random((n, n))*255).astype('u1')).resize((Z, Z), Image.BICUBIC), 'f4')/255; big, fine = up(24), up(Z//6)
    out = np.repeat(y[..., None], 3, -1)*.72*np.array([1., .965, .92], 'f4')+f*.10; out *= (.70+.34*big+.10*(fine-.5))[..., None]
    for s_ in (-1, 1): h = np.exp(-(((U-.5-s_*.215)/.150)**2+((V-.495)/.085)**2)); white = np.clip((f.min(-1)-.62)/.1, 0, 1)*(abs(V-.50) < .07); out *= (1-.66*h*(1-white*.9))[..., None]     # black hollows
    out *= (1-.45*np.exp(-((V-.30)/.10)**2)*np.clip((abs(U-.5)-.16)/.12, 0, 1))[..., None]; rough = sum(up(n)*w for n, w in ((12, .34), (40, .28), (110, .20), (320, .18))); out *= (.50+1.0*rough)[..., None]; pores = up(Z//9); out *= (1-.30*np.clip((pores-.70)/.2, 0, 1))[..., None]
    def strokes(L, soft):
        """tapered, wandering lines. L: (points, width, wobble)"""
        m = Image.new('L', (Z, Z)); d = ImageDraw.Draw(m)
        for P, w, wob in L:
            P = np.array(P, 'f4'); n = 160; t = np.linspace(0, 1, n); c = [np.interp(t, np.linspace(0, 1, len(P)), P[:, a]) for a in (0, 1)]; ker = np.hanning(61); ker /= ker.sum(); c = [np.convolve(np.pad(v, 30, 'edge'), ker, 'valid')+np.cumsum(g.normal(0, wob, n))*(1 if wob else 0) for v in c]
            for a, b, u in zip(*c, t): r = w*Z*(.12+.88*np.sin(np.pi*u)**.7)*(1 if wob > .0009 else .8+.4*g.random()); d.ellipse([a*Z-r, (1-b)*Z-r, a*Z+r, (1-b)*Z+r], fill=255)
        return np.asarray(m.filter(ImageFilter.GaussianBlur(Z*soft)), 'f4')[..., None]/255
    veins = []
    for s_ in (-1, 1):                                                     # dark veins crawl out of the eye hollows
        for k_ in range(15):
            a = np.pi*(k_/14*1.5-.75)+(0 if s_ > 0 else np.pi); r0, r1 = .10, g.uniform(.17, .30); x0, y0 = .5+s_*.215, .49; veins.append(([(x0+np.cos(a)*r*1.25, y0+np.sin(a)*r*.9+.02*np.sin(r*40)) for r in np.linspace(r0, r1, 6)], g.uniform(.0012, .0026), .0016))
    v_ = strokes(veins, .0012); out *= 1-.62*v_*np.array([.85, .95, .80], 'f4')
    cuts = [([(.30, .80), (.285, .68), (.27, .60)], .0052, .0004), ([(.61, .69), (.69, .66), (.80, .685)], .0046, .0004), ([(.715, .40), (.755, .30), (.75, .20)], .0050, .0004), ([(.46, .215), (.452, .17), (.463, .10)], .0034, .0004), ([(.17, .41), (.26, .36), (.37, .375)], .0040, .0004)]
    cross = [([(x+dx-.012, y+.007), (x+dx+.012, y-.007)], .0016, .0) for P, _, _ in cuts[:3] for (x, y), dx in zip(np.array([np.array(P[0])*(1-u)+np.array(P[-1])*u for u in (.2, .4, .6, .8)]), (0,)*4)]
    g_ = strokes(cuts, .0008); lip = strokes([(P, w*2.3, w2) for P, w, w2 in cuts], .004); bru = strokes([(P, w*5, w2) for P, w, w2 in cuts], .016); st = strokes(cross, .0006)
    out = out*(1-.42*bru*np.array([.35, 1, .9], 'f4'))*(1+.22*lip*(1-g_)); out = out*(1-.93*g_)+np.array([.15, .014, .010], 'f4')*g_; out *= 1-.85*st
    Image.fromarray((np.clip(e/max(1e-6, e.max()), 0, 1)*255+.5).astype('u1')).save(O/f'gaoler_{k}_glow.png')
    Image.fromarray((np.clip(out, 0, 1)*255+.5).astype('u1')).save(O/f'gaoler_{k}.png')
print('painted')
