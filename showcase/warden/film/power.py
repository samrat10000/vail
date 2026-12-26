# power.py   the second light pass: bolts, ground cracks, sparks (all placed in the real space of the shot), bent air, light rays, impact frames
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, map_coordinates
A_ = np.asarray
def cam(J, W, H):
    e, R, U, F = (A_(J[k], float) for k in ('eye', 'R', 'U', 'F'))
    def P(p): v = A_(p, float)-e; z = v@F; q = np.where(np.abs(z) < 1e-3, 1e-3, z); return np.stack([(v@R/q/J['tx']+1)*W/2, (1-v@U/q/J['ty'])*H/2, z], -1)
    return P
def jag(a, b, r, amp, n=5):
    """a line that breaks again and again in the middle"""
    L = np.stack([a, b])
    for _ in range(n): m = (L[1:]+L[:-1])/2+r.normal(size=(len(L)-1, 3))*amp*np.linalg.norm(b-a); q = np.empty((2*len(L)-1, 3)); q[::2] = L; q[1::2] = m; L = q; amp *= .52
    return L
class Pad:
    """a drawing sheet twice as fine as the picture"""
    def __init__(s, W, H): s.k = 2 if H*W < 1.2e6 else 1.5; s.W, s.H = W, H; s.im = Image.new('L', (int(W*s.k), int(H*s.k))); s.d = ImageDraw.Draw(s.im)
    def lines(s, S, dep, w, v, bias=.985):
        """S: points on screen with depth. Hidden pieces are not drawn"""
        z = S[:, 2]; x = np.clip(S[:, 0], 0, s.W-1).astype(int); y = np.clip(S[:, 1], 0, s.H-1).astype(int); ok = (z > .15) & (z*bias < dep[y, x]); w = np.broadcast_to(w, len(S)); v = np.broadcast_to(v, len(S))
        for i in range(len(S)-1):
            if ok[i] and ok[i+1] and v[i] > .02: s.d.line([S[i, 0]*s.k, S[i, 1]*s.k, S[i+1, 0]*s.k, S[i+1, 1]*s.k], fill=int(255*min(1, v[i])), width=max(1, int(round(w[i]*s.k))))
    def out(s): return A_(s.im.resize((s.W, s.H), Image.BOX)).astype('f4')/255
def glowup(x, h, tint, core, k=1.):
    """white hot core, blue skirt"""
    a = gaussian_filter(x, 1.6*h); b = gaussian_filter(x, 6*h); c = gaussian_filter(x, 22*h); return k*(x[..., None]*A_(core)+a[..., None]*A_(tint)*1.5+b[..., None]*A_(tint)*1.7+c[..., None]*A_(tint)*2.2)
ICE, BLUE = (1.5, 1.7, 1.9), (.10, .34, 1.15)
def cracks(J, W, H, dep, P):
    k, L = J['cracks'], J['crackL']; C = A_(J['feet'], float); C[2] += .03; r = np.random.default_rng(3); p = Pad(W, H); n = 17
    for i in range(n):
        a = 2*np.pi*(i+r.uniform(-.35, .35))/n; R = r.uniform(.45, 1.)*7.5; q = [C+A_([np.cos(a), np.sin(a), 0])*.25]; d = a
        for j in range(26): d += r.normal()*.34+(a-d)*.22; q.append(q[-1]+A_([np.cos(d), np.sin(d), 0])*R/26)
        for br in [None]+list(r.integers(4, 20, 3)):
            if br is None: Q = A_(q)
            else:
                b = [q[br]]; dd = a+r.choice((-1, 1))*r.uniform(.5, 1.)
                for j in range(9): dd += r.normal()*.4; b.append(b[-1]+A_([np.cos(dd), np.sin(dd), 0])*R/30)
                Q = A_(b)
            Q = np.concatenate([Q[:1]]+[(Q[j]+(Q[j+1]-Q[j])*np.linspace(0, 1, 4)[1:, None]) for j in range(len(Q)-1)]); D = np.linalg.norm(Q-C, axis=1); S = P(Q); v = np.clip((L-D)*2.5, 0, 1)*(.45+.55*np.exp(-D*.22))*(.75+.25*np.sin(J['time']*13+D*2.4+i)); fr = np.exp(-((L-D)/.35)**2); seg = np.gradient(S[:, :2], axis=0); wl = np.gradient(Q, axis=0); flat = np.clip(np.abs(seg[:, 1])/(np.hypot(*seg.T)+1e-6)*.0+abs(J['F'][2])+.16+.55*np.abs(seg[:, 1])/(np.hypot(*seg.T)+1e-6), 0, 1); wob = .55+.45*np.sin(D*5+i*3)*np.cos(D*11+i); p.lines(S, dep, np.clip((.040 if br is None else .018)*(1.1-D/8.5)*wob*flat*H/(np.maximum(S[:, 2], .3)*J['ty']*2), .5, 5), np.clip(v+fr*(L < 7), 0, 1), .965)
    return glowup(p.out(), H/432, BLUE, ICE, k)
def bolts(J, W, H, dep, P):
    k = J['bolts']; T = J['time']; p = Pad(W, H); q = Pad(W, H); C = A_(J['core'], float); g = J.get('feet', C)[2]+.03; far = J.get('boltR', 3.4); n = int(round(3+7*min(k, 1.6)))
    for i in range(n):
        life = .10+.05*(i % 3); s = int(T/life+i*.37); u = (T/life+i*.37) % 1; r = np.random.default_rng(s*97+i*1013); a = r.uniform(0, 2*np.pi); R = far*r.uniform(.45, 1.15); b0 = C+A_([np.cos(a)*.42, np.sin(a)*.34, r.uniform(-.9, .75)]); up = r.random() < J.get('boltUp', .3); fv = A_(J['flowv'], float) if J.get('flowv') and 'feet' not in J else None; b1 = C+fv/np.linalg.norm(fv)*R*1.7+r.normal(size=3)*R*.38 if fv is not None else A_([C[0]+np.cos(a)*R, C[1]+np.sin(a)*R, g+(r.uniform(1.5, 4.2) if up else 0)]); L = jag(b0, b1, r, .13); S = P(L); f = (1-u)**1.3*(.6+.4*r.random()); z = np.maximum(S[:, 2], .4); w = np.clip(.013*H/(z*J['ty']*2), .7, H/190); (p if i % 3 else q).lines(S, dep, w*np.linspace(1.35, .35, len(S)), f)
        for _ in range(3): j = r.integers(6, len(L)-4); d = (L[j+3]-L[j-3]); d /= np.linalg.norm(d)+1e-6; B = jag(L[j], L[j]+(d+r.normal(size=3)*.7)*R*r.uniform(.15, .38), r, .16, 4); SB = P(B); p.lines(SB, dep, np.clip(.010*H/(np.maximum(SB[:, 2], .4)*J['ty']*2), .6, 4), f*np.linspace(.8, .15, len(B)))
    return glowup(np.maximum(p.out(), q.out()), H/432, BLUE, ICE, min(1.5, .55+.6*k))
def sparks(J, W, H, dep, P):
    p = Pad(W, H); T = J['time']; C = A_(J['core'], float); r = np.random.default_rng(12); g = J.get('feet', C)[2]
    def draw(X0, X1, sz, v):
        a, b = P(X0), P(X1); z = np.maximum(a[:, 2], .3); w = np.clip(sz*H/(z*J['ty']*2), .5, 3)
        for i in range(len(a)):
            if a[i, 2] > .25 and b[i, 2] > .25 and v[i] > .03 and abs(a[i, 0]) < 3*W and abs(b[i, 0]) < 3*W: q = a[i]+(b[i]-a[i])*np.array([0, .45, .75, 1.])[:, None]; p.lines(q, dep, w[i]*np.array([.35, .6, 1., 1.]), v[i]*np.array([.16, .45, 1., 1.]))
    e = J.get('emb', 0)
    if e:   # embers climb and turn round him
        n = int(260*min(e, 2)); a = r.uniform(0, 6.283, n); R = .5+2.8*r.random(n)**.8; sp = r.uniform(.5, 2.2, n); h0 = r.random(n)*5; sz = r.choice([.004, .006, .010, .016], n, p=[.45, .33, .17, .05])
        def X(t): h = (h0+t*sp) % 5; q = a+t*(.5+.9*r2)+h*.35; Rr = R*(1+.12*np.sin(t*2+a*5)); return np.stack([C[0]+np.cos(q)*Rr, C[1]+np.sin(q)*Rr, g+h], -1), h
        r2 = r.random(n); x1, h = X(T); x0, h_ = X(T-.028); v = np.clip(h/.4, 0, 1)*np.clip((5-h)/1.6, 0, 1)*(.45+.55*np.sin(T*11*r2+a*9)**2)*min(1, e); draw(x0, x1, sz, np.where(h_ > h, 0, v))
    t = J.get('hitE', -1)
    if 0 <= t < 2.2:   # the hit throws them out. They fall and jump once
        n = 620; a = r.uniform(0, 6.283, n); el = r.random(n)**1.7*1.35; s = r.uniform(3, 17, n)*J.get('hitK', 1.); O = A_(J.get('hitP', C), float); drag = 2.2; life = r.uniform(.35, 2., n)
        def X(t): d = (1-np.exp(-drag*t))/drag; z = np.sin(el)*s*d-4.9*t*t*.55; z = np.where(z+O[2] < g+.02, np.abs(z+O[2]-g)*.22+g-O[2]+.02, z); return np.stack([O[0]+np.cos(a)*np.cos(el)*s*d, O[1]+np.sin(a)*np.cos(el)*s*d, O[2]+z], -1)
        draw(X(max(0, t-.035)), X(t+.002), r.choice([.0035, .006, .011], n, p=[.55, .35, .10]), np.clip(1.25*(1-t/life), 0, 1))
    return glowup(p.out(), H/432, (.16, .42, 1.1), ICE, 1.15)
# ---- events: light with a place in the world, for every shot of the film. Each one brings its own colour
def evs(J, kind): return [e for e in J.get('ev', []) if e['a'] == kind]
def wide(z, H, J, m, lo=.6, hi=None): return np.clip(1.5*m*H/(np.maximum(z, .3)*J['ty']*2), lo, hi or H/200)
def events(J, W, H, dep, P):
    T = J['time']; pads = {}; out = np.zeros((H, W, 3), 'f4'); yy = xx = None
    def pad(c):
        c = tuple(c)
        if c not in pads: pads[c] = Pad(W, H)
        return pads[c]
    def bits_(pd, X0, X1, sz, v):
        a, b = P(X0), P(X1); w = wide(np.minimum(a[:, 2], b[:, 2]), H, J, sz, .6, H/260)
        for i in range(len(a)):
            if a[i, 2] > .25 and b[i, 2] > .25 and v[i] > .03 and abs(b[i, 0]-W/2) < W and abs(b[i, 1]-H/2) < H: pd.lines(a[i]+(b[i]-a[i])*np.array([0, .5, 1.])[:, None], dep, w[i]*np.array([.4, .8, 1.]), v[i]*np.array([.2, .6, 1.]))
    for n_, e in enumerate(J.get('ev', [])):
        a, k = e['a'], e.get('k', 1.); c = e.get('c', (.10, .34, 1.15)); p = A_(e.get('p', (0, 0, 0)), float); S_ = e.get('s', 1.); r = np.random.default_rng(int(e.get('seed', n_))*31+7)
        if k < .02: continue
        pd = pad(c)
        if a == 'hit':      # sparks fly, fall and jump once. A broken ring runs over the floor
            t = e['e']
            if not 0 <= t < 1.8: continue
            n = int(260*min(k, 2)); an = r.uniform(0, 6.283, n); el = r.random(n)**1.7*1.35; v0 = r.uniform(1.5, 10, n)*(.55+.45*k)*S_; life = r.uniform(.3, 1.5, n); g = p[2] if e.get('floor') is None else e['floor']
            def X(t): d = (1-np.exp(-2.4*t))/2.4; z = np.sin(el)*v0*d-4.9*t*t*.55*S_+p[2]; z = np.where(z < g, g+np.abs(z-g)*.2, z); return np.stack([p[0]+np.cos(an)*np.cos(el)*v0*d, p[1]+np.sin(an)*np.cos(el)*v0*d, z], -1)
            bits_(pd, X(max(0, t-.035)), X(t+.002), r.choice([.0035, .006, .010], n, p=[.55, .35, .10])*S_, np.clip(1.3*(1-t/life), 0, 1))
            if e.get('ring', 1) and t < 1.: R = (.3+6*k*(1-np.exp(-t*3)))*S_; q = np.linspace(0, 6.283, 90); w = R*(1+.05*np.sin(q*7+T*9)+.03*np.sin(q*17-T*14)); L = np.stack([p[0]+np.cos(q)*w, p[1]+np.sin(q)*w, np.full(90, p[2]+.03)], -1); s = P(L); pd.lines(s, dep, wide(s[:, 2], H, J, .020*S_), np.exp(-t*4.5)*(.45+.55*np.sin(q*5+T*17)**2), .97)
        elif a in ('arc', 'crawl'):   # lightning between two points, or over a body
            q = A_(e.get('q', p), float); R = e.get('r', .5); n = int(e.get('n', 3))
            for i in range(n):
                life = .09+.04*(i % 3); st = int(T/life+i*.37); u = (T/life+i*.37) % 1; g = np.random.default_rng(st*89+i*1013+n_*7)
                if g.random() > .35+.6*min(1, k): continue
                if a == 'arc': b0, b1 = p, q+g.normal(size=3)*e.get('j', .0)
                else: d0 = g.normal(size=3); d0 /= np.linalg.norm(d0); d1 = d0+g.normal(size=3)*.8; d1 /= np.linalg.norm(d1); b0, b1 = p+d0*R*.9, p+d1*R*g.uniform(.9, 1.7)
                L = jag(b0, b1, g, e.get('amp', .12)); s = P(L); f = (1-u)**1.2*min(1, .45+.55*k); w = wide(s[:, 2], H, J, .011*S_); pd.lines(s, dep, w*np.linspace(1.2, .5, len(L)), f, .97)
                for _ in range(2): j = g.integers(6, len(L)-4); D = np.linalg.norm(b1-b0); B = jag(L[j], L[j]+g.normal(size=3)*D*.16, g, .16, 3); s = P(B); pd.lines(s, dep, wide(s[:, 2], H, J, .006*S_), f*np.linspace(.7, .1, len(B)), .97)
        elif a == 'mote':   # many small lights that drift. v: metres each second
            n = int(e.get('n', 160)*min(k, 1.5)); B = A_(e.get('b', (3, 3, 3)), float); v = A_(e.get('v', (0, 0, .8)), float); o = r.random((n, 3)); sp = r.uniform(.4, 1.6, n)[:, None]; ph = r.random(n)*6.28
            def X(t): f = o+v*sp*t/(2*B); fr = f % 1; return p+(fr*2-1)*B+.10*S_*np.stack([np.sin(t*1.3+ph), np.cos(t*1.1+ph*2), 0*ph], -1), fr
            x1, f1 = X(T); x0, f0 = X(T-e.get('tail', .03)); ed = np.min(np.minimum(f1, 1-f1)*6, -1).clip(0, 1); ed = np.where((np.abs(f1-f0) > .5).any(-1), 0, ed); bits_(pd, x0, x1+(0, 0, .004), r.choice([.004, .007, .012], n, p=[.55, .33, .12])*S_, ed*min(1, k)*(.4+.6*np.sin(T*3*r.random(n)+ph)**2))
        elif a == 'spray':  # a stream of sparks from metal on metal
            d = A_(e.get('v', (0, 0, -3)), float); n = int(150*min(k, 1.6)); ph = r.random(n); life = r.uniform(.25, .7, n); u = (T/life+ph) % 1; g = r.normal(size=(n, 3))*.32*np.linalg.norm(d)+d
            def X(t): return p+g*t[:, None]+A_([0, 0, -4.9*S_])*(t**2)[:, None]
            t = u*life; bits_(pd, X(np.maximum(0, t-.03)), X(t), r.choice([.004, .007], n)*S_, (1-u)*min(1, k))
        elif a == 'run':    # light that travels along a rope, a chain or a door
            Q = A_(e['pts'], float); D = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; o = np.linspace(0, 1, 90); L = np.stack([np.interp(o*D[-1], D, Q[:, i]) for i in range(3)], -1); h = e['u']; tr = np.where(o <= h, np.exp((o-h)*e.get('tail', 5.)), np.exp(-(o-h)*60)); s = P(L); pd.lines(s, dep, wide(s[:, 2], H, J, .022*S_)*(.4+tr), np.clip(tr*k*(.8+.2*np.sin(o*60-T*20)), 0, 1), 1/1.05)
        elif a == 'flash':
            s = P(p[None])[0]
            if s[2] < .2 or not (-W*.5 < s[0] < W*1.5): continue
            if yy is None: yy, xx = np.mgrid[0:H, 0:W].astype('f4')
            x, y = int(np.clip(s[0], 0, W-1)), int(np.clip(s[1], 0, H-1))
            if dep[y, x] < s[2]*.93: continue
            R = max(2., e.get('r', .3)*H/(s[2]*J['ty']*2)); q = np.hypot(xx-s[0], yy-s[1])/R; out += k*(np.exp(-q*q*4)[..., None]*A_(c)*.9+(1/(1+q*q*6)*np.exp(-q*.6))[..., None]*A_(c)*.35)
    for c, q in pads.items():
        x = q.out()
        if x.any(): m = max(c); out += glowup(x, H/432, A_(c), .75+.85*A_(c)/m, 1.45)
    return out
def warp(img, J, W, H, dep=None):
    """places where space itself is bent: the lens round Gravity, waves from a hit, a hall that breathes"""
    E = evs(J, 'lens')+evs(J, 'wave')
    if not E: return img
    P = cam(J, W, H); y, x = np.mgrid[0:H, 0:W].astype('f4'); dx = np.zeros((H, W), 'f4'); dy = dx.copy(); ca = 0.
    for e in E:
        s = P(A_(e['p'], float)[None])[0]; k = e.get('k', 1.)
        if s[2] < .2 or abs(k) < .01: continue
        px = H/(s[2]*J['ty']*2); X, Y = x-s[0], y-s[1]; r = np.hypot(X, Y)+1e-3; R = e['r']*px
        if e['a'] == 'lens': R = min(R, H*.6); far = np.exp(-(r/(4*R))**2); g = -k*R*R*r/(r*r+(.75*R)**2)*far*.55; sw = k*.16*np.sin(J['time']*.9+r/R*2.2)*far*r*np.exp(-r/R); dx += g*X/r-sw*Y/r; dy += g*Y/r+sw*X/r
        else: w = max(6., R*.22+H*.012); q = (r-R)/w; g = k*np.exp(-q*q)*np.sin(q*2.2)*H*.016; dx += g*X/r; dy += g*Y/r
    return np.stack([map_coordinates(img[..., i], [y+dy*s, x+dx*s], order=1, mode='reflect') for i, s in enumerate((.93, 1., 1.07))], -1)
def lights(J, W, H, dep):
    P = cam(J, W, H); o = np.zeros((H, W, 3), 'f4')
    if J.get('cracks'): o += cracks(J, W, H, dep, P)
    if J.get('bolts'): o += bolts(J, W, H, dep, P)
    if J.get('emb') or 0 <= J.get('hitE', -1) < 2.2: o += sparks(J, W, H, dep, P)
    if J.get('ev'): o += events(J, W, H, dep, P)
    return o
def bend(img, J, W, H, far, noise):
    """air moves: heat round the body, a lens on every wave, a colour split on the hit"""
    y, x = np.mgrid[0:H, 0:W].astype('f4'); a = W/H; dx = np.zeros((H, W), 'f4'); dy = dx.copy(); h = J.get('haze', .5*min(1.3, J.get('aura', 0)))
    if h and far is not None: k = h*np.exp(-np.maximum(far, 0)*.55)*(far > 0)*H*.0075; dx += (noise[..., 0]-.5)*4*k; dy += (noise[..., 1]-.5)*4*k
    f = J.get('feet_s')
    if J.get('ringK', 0) > .03 and f and f[2] > .3:
        u = J['blk']/(f[2]*J['ty']); X = ((x/W*2-1)-f[0])*a/u; Y = ((1-y/H*2)-f[1])/u; el = J.get('waveE', 1.7); r = np.hypot(X, Y*el)+1e-4; R = J['ringR']; w = .55+.13*R; e = (r-R)/w; k = min(1.4, J['ringK'])*np.exp(-e*e)*-np.sin(e*1.6+.6)*H*.017; dx += k*X/r; dy -= k*Y*el/r
    c = J.get('core_s', [0, 0, 1]); t = J.get('hitE', -1); ca = J.get('split', .0045*np.exp(-t*7) if t >= 0 else 0); cx, cy = (np.clip(c[0], -1, 1)+1)*W/2, (1-np.clip(c[1], -1, 1))*H/2
    if not dx.any() and not ca: return img
    return np.stack([map_coordinates(img[..., i], [y+dy+(y-cy)*s*ca, x+dx+(x-cx)*s*ca], order=1, mode='nearest') for i, s in enumerate((-1, 0, 1))], -1)
def rays(hot, J, W, H, k):
    """light that reads as beams through the air"""
    s = 4; h, w = H//s, W//s; q = hot[:h*s, :w*s].reshape(h, s, w, s, 3).mean((1, 3)); c = J.get('core_s', [0, 0, 1]); cx, cy = (np.clip(c[0], -1.2, 1.2)+1)*w/2, (1-np.clip(c[1], -1.2, 1.2))*h/2; y, x = np.mgrid[0:h, 0:w].astype('f4'); o = np.zeros_like(q); tot = 0
    for i in range(26): z = 1-i*.030; g = .93**i; tot += g; o += g*np.stack([map_coordinates(q[..., j], [cy+(y-cy)*z, cx+(x-cx)*z], order=1, mode='constant') for j in range(3)], -1)
    o = gaussian_filter(o/tot, (.8, .8, 0)); return k*np.stack([A_(Image.fromarray(o[..., j].astype('f4')).resize((W, H), Image.BICUBIC)) for j in range(3)], -1).clip(0)
def impact(img, J, W, H, m, inv):
    """one drawn frame: ink figure, speed lines, nothing else"""
    y, x = np.mgrid[0:H, 0:W].astype('f4'); c = J.get('core_s', [0, 0, 1]); X = (x/W*2-1-np.clip(c[0], -1, 1))*W/H; Y = 1-y/H*2-np.clip(c[1], -1, 1); r = np.hypot(X, Y); th = np.arctan2(Y, X); q = np.random.default_rng(5); n = 150; v = gaussian_filter(q.random(n), .6, mode='wrap'); v = (v-v.min())/np.ptp(v); l = v[((th+np.pi)/6.2832*n).astype(int) % n]; ln = np.clip((r-(.35+.9*l))*9, 0, 1)*(l < .55); L = img.mean(-1); s = gaussian_filter(m.astype('f4'), .7); g = np.clip(1-ln, 0, 1)*(.86+.14*np.clip((L-.25)*4, 0, 1)); g = g*(1-s)+s*np.clip((L-.62)*3, 0, .9); g = 1-g if inv else g; return g[..., None]*A_([.93, .97, 1.])+(1-g[..., None])*A_([.005, .012, .05])
