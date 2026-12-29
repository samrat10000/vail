"""THE HUNT, chase rebuilt as one real place. chase.sh SHOT SCALE SAMPLES lo:hi:step
Everything lives in canyon coordinates (s along the canyon, n across, z up). Veil and the dragon really travel; the body of the dragon follows the track of its own head."""
import sys, os, re; from pathlib import Path; from math import degrees, atan2
CS = os.environ.get('CS', 'T'); os.environ['SHOT'] = '99'; HERE = Path(__file__).resolve().parent
src = (HERE/'hunt.py').read_text(encoding='utf8').split('# ---------------------------------------------------------------- canyon, river')[0]
HK = 14                                                             # fine hairs in every lock of the mane
def finehair(t):
    a = "def hair(name, roots, mat, na=6): return tubes(name, roots, mat, None, na)"; assert a in t
    t = t.replace(a, """def hair(name, roots, mat, na=6):
    if name != 'Mane': return tubes(name, roots, mat, None, na)
    g_ = np.random.default_rng(77); it_ = []
    for P_l, R_l in roots:
        P_l = np.asarray(P_l, 'f4'); R_l = np.broadcast_to(np.asarray(R_l, 'f4'), (len(P_l),)); f_ = np.linspace(0, 1, len(P_l))[:, None]; r0 = float(R_l.max())
        for k_ in range(%d):
            o0, o1, w_ = g_.normal(size=3)*r0*.85, g_.normal(size=3)*r0*2.6, g_.normal(size=3)*r0*.8; ph = g_.uniform(0, 6.28); L_k = g_.uniform(.72, 1.08); x_ = P_l[0]+(P_l-P_l[0])*L_k+o0*(1-f_)+o1*f_**1.6+w_*np.sin(f_*g_.uniform(5, 12)+ph)*f_; it_.append((x_, R_l*g_.uniform(.10, .24)+.0006))
    return tubes(name, it_, mat, None, 4)""" % HK)
    b = "tubes('Whiskers', wh,"; assert b in t; return t.replace(b, "tubes('Whiskers', [(p_, np.asarray(r_)*.55+.0008) for p_, r_ in wh],")
REST = "SHOTS[99] = dict(v=(0, 0, 60), rot=(0, 0, 0), L=(0, 0), R=(0, 0), legs=(0, 0), head=0, h=(0, 0, 0), f=(0, -1, 0), ds=24, jaw=20, mk=1, eye=20, body=tuple((0, d, 0) for d in (34, 60, 95, 135, 180, 230, 290, 336)))\n"
src = src.replace("exec(compile(t, 'dragon', 'exec'), G)", "exec(compile(finehair(t), 'dragon', 'exec'), G)", 1); assert 'finehair(t)' in src; src = src.replace('SH = SHOTS[N_]', REST+'SH = SHOTS[N_]', 1); exec(compile(src, 'hunt_prefix', 'exec'), globals())
mv = (HERE/'move.py').read_text(encoding='utf8'); A3 = lambda x: np.array(x, 'f8'); FPS = 24
def grab(a, b): i = mv.index(a); return mv[i:mv.index(b, i)]
exec(grab('def nearest', 'FPS = 24'), globals()); exec(grab('def tw(', 'hh = lambda'), globals())
exec(grab('def co(o)', '# body: every vertex').replace('-48*15*7:', '-48*15*4*HK:'), globals()); HAIR0 = [(o, co(o)) for o in (MANE, BEARD, WHISK)]
def sway(t):
    for o, v0 in HAIR0:
        w = np.clip((np.abs(v0[:, 0])-.5)/2, 0, 1) if o is WHISK else np.clip((-v0[:, 2]-.45)/.9, 0, 1) if o is BEARD else np.clip((-v0[:, 1]-.4)/1.6, 0, 1); v = v0.copy(); w = w**1.4; v[:, 0] += w*.17*np.sin(t*15+v0[:, 1]*2.6+v0[:, 0]*1.7); v[:, 2] += w*.15*np.sin(t*12.3+v0[:, 1]*2.1-v0[:, 2]*2.3+1); v[:, 0] += w*.05*np.sin(t*31+v0[:, 1]*7); put(o, v)
# ---------------------------------------------------------------- the canyon line
sg_ = np.arange(-400, 2601, 1.); hx = lambda s: 78*np.sin(s/125.)+20*np.sin(s/52.+1); X0 = np.stack([hx(sg_), -sg_, 0*sg_], 1); T0 = np.gradient(X0, axis=0); T0 /= np.linalg.norm(T0, axis=1)[:, None]; N0 = np.stack([-T0[:, 1], T0[:, 0], 0*sg_], 1)
def lut(a, s): return np.stack([np.interp(s, sg_, a[:, i]) for i in range(3)], -1)
def W(s, n, z): s = np.asarray(s, 'f8'); r = lut(X0, s)+lut(N0, s)*np.asarray(n)[..., None]; r[..., 2] += z; return r
def width(s):
    w = 36+5*np.sin(s/37.)
    for c_, wd, a in ((880, 130, 34), (1235, 34, -13), (1560, 110, 26)): w = w+a*np.exp(-((s-c_)/wd)**2)
    return w
ARCH = 1235.
# ---------------------------------------------------------------- the story in numbers: s, n, z of each one
DUR, START = 26.5, 0.
SV = lambda t: float(tw(t, (-6, 60-630, 'l'), (3.4, 417, 'l'), (7., 748, 'l'), (10., 1040, 'l'), (13.2, 1372, 'l'), (14.1, 1440, 'o'), (17., 1448)))
# he brakes and bursts: distance won or lost against the steady pace of the chase
SURGE = lambda t: float(tw(t, (0, -4), (1.05, -14), (1.65, 10, 'i'), (2.5, 14, 'o'), (3.45, -10), (4.15, -13), (4.75, 17, 'i'), (5.3, 6, 'o'), (6.38, -5), (6.56, 8, 'l'), (7.4, -6, 'o'), (8.1, 16, 'i'), (8.9, 4), (9.9, 20, 'i'), (10.9, -7), (11.5, 13, 'i'), (12.4, 6), (13.3, 0)))
CALM = lambda t: float(tw(t, (22.97, 0), (23.75, 1)))                     # the dragon is down: no more wind on him, he floats, slowly up and down
FLOAT = lambda t: CALM(t)*.62*sin(2*pi*(t-23.75)/2.3)
def veil(t):
    n, z = tw(t, (0, (9, 16)), (.8, (4, 20)), (1.6, (-5, -17), 'i'), (2.35, (-9, -37), 'o'), (2.75, (-6, -37)), (3.5, (12, 18)), (4.2, (15, 9)), (4.8, (4, -20), 'i'), (5.7, (-9, 2)), (6.3, (-9, 7)), (6.5, (-10, 13)), (6.85, (0, 21), 'o'), (7.3, (8, 10)), (8.0, (24, -8)), (8.7, (6, -20)), (9.4, (-18, 10)), (10.2, (-6, 17)), (11.0, (3, -14), 'i'), (11.8, (0, -9)), (13.1, (-3, -16)), (13.45, (-2, -22)), (14.0, (0, 14), 'i'), (17., (0, 232), 'l'), (17.8, (0, 247), 'o'), (18.4, (0, 249)), (18.95, (-3, 247)), (19.7, (-11, 253)), (20.02, (-13, 256)), (20.28, (-21, 243), 'i'), (21.0, (-23, 230)), (22.85, (-14, 48), 'i'), (23.4, (-12, 14), 'o'), (24.5, (-1.0, -31)), (26.5, (-1.0, -32)))
    return W(SV(t)+SURGE(t)+float(tw(t, (19.8, 0), (20.3, 6), (22.85, 30), (24.5, 81))), n, z+FLOAT(t))
def tremble(t):
    """wind on the body: fast and small, stronger with speed and with the dragon near"""
    sp = np.linalg.norm(veil(t+.03)-veil(t-.03))/.06; k = (.35+.75*np.clip((sp-85)/70, 0, 1)+.7*np.exp(-(np.linalg.norm(head(t)-veil(t))/26)**2))*(1-CALM(t))
    f = lambda a, b, c_: k*(np.sin(t*a)+.7*np.sin(t*b+1.3)+.5*np.sin(t*c_+2.1)); return A3((f(47, 63, 31), f(53, 38, 67), f(59, 44, 29))), k
def rel(q, s): return float(np.dot(q-lut(X0, s), lut(N0, s)))
def head(t):
    """nose of the dragon: Veil's own line, late, swinging wider; gap opens and closes"""
    g = float(tw(t, (0, 80), (2.4, 50), (4.6, 41), (6.1, 38), (6.52, 15, 'i'), (7.1, 46, 'o'), (8.2, 44), (9.4, 44), (11., 54), (12.3, 50), (13.2, 50)))
    if t < 13.2:
        td = t-g/100.; q = veil(td); loc = rel(q, SV(td))*1.25; zz = q[2]+3+float(tw(t, (1.8, 0), (2.7, 34), (3.6, 30), (4.6, 15), (5.6, 0))); m = float(tw(t, (5.8, 0), (6.5, 1, 'i'), (6.8, .6), (7.3, 0))); loc = loc*(1-m)-7*m; zz = zz*(1-m)+1*m
        a_ = float(tw(t, (11.3, 0), (12.2, 1), (12.8, 1), (13.2, 0))); return W(SV(t)-g, loc*(1-a_), zz*(1-a_)-2*a_)
    if t > 17.: return W(*hspline(t)) if t < 23.3 else W(*tw(t, (23.3, HK_[-1][1]), (24.2, (1500, 2, -62)), (25.2, (1497, 2, -44)), (26.5, (1496.5, 2, -43.6))))
    u = t-13.2; o = min(1., u/1.2); return W(float(tw(u, (0, 1322), (1.35, 1436, 'l'), (1.8, 1450, 'o'), (3.8, 1450)))+13*sin(u*2.4)*o, 14*sin(u*2.4+1.6)*o, float(tw(u, (0, -1), (1.1, -4), (1.9, 42, 'i'), (3.05, 158, 'l'), (3.35, 191, 'i'), (3.8, 193, 'o'))))
H17 = (1450+13*sin(3.8*2.4), 14*sin(3.8*2.4+1.6), 193.)
HK_ = [(17., H17), (17.7, (1449, -7, 196)), (18.3, (1447, -6, 201)), (18.7, (1447, -4, 209)), (18.95, (1447, -3, 218)), (19.25, (1447, -5, 220)), (19.65, (1441, 2, 213)), (20.0, (1443, 1, 217)), (20.3, (1449, 4, 231)), (20.6, (1457, 8, 250)), (20.87, (1475, 11, 258)), (21.13, (1493, 11, 250)), (21.38, (1501, 10, 231)), (21.7, (1502, 8, 190)), (22.1, (1501.5, 6, 125)), (22.55, (1500.5, 5, 42)), (22.97, (1500, 4, -38)), (23.3, (1502, 4, -62))]
def _spl():
    x = npa([k[0] for k in HK_]); y = npa([k[1] for k in HK_]); n = len(x); h_ = np.diff(x); A_ = np.zeros((n, n)); r = np.zeros((n, 3)); v0 = npa((0, 14*2.4*cos(3.8*2.4+1.6), 0)); v1 = npa((3, 0, -25))
    A_[0, 0], A_[0, 1] = 2*h_[0], h_[0]; r[0] = 6*((y[1]-y[0])/h_[0]-v0); A_[-1, -1], A_[-1, -2] = 2*h_[-1], h_[-1]; r[-1] = 6*(v1-(y[-1]-y[-2])/h_[-1])
    for i in range(1, n-1): A_[i, i-1], A_[i, i], A_[i, i+1] = h_[i-1], 2*(h_[i-1]+h_[i]), h_[i]; r[i] = 6*((y[i+1]-y[i])/h_[i]-(y[i]-y[i-1])/h_[i-1])
    return x, y, np.linalg.solve(A_, r)
SPL = _spl()
def hspline(t):
    x, y, m = SPL; i = int(np.clip(np.searchsorted(x, t)-1, 0, len(x)-2)); h_ = x[i+1]-x[i]; a, b = (x[i+1]-t)/h_, (t-x[i])/h_; return a*y[i]+b*y[i+1]+((a**3-a)*m[i]+(b**3-b)*m[i+1])*h_*h_/6
HIT, FLS = (6.52, 12.3, 16.55, 18.95, 20.3, 22.97), (.5, 4.3, 6.52, 9.0, 12.3, 14.8, 16.55, 18.95, 20.3, 22.97)
# ---------------------------------------------------------------- the cameraman: he flies too. Where he wants to be is a plan; mass, late eyes and shaking hands do the rest
def want(t):
    ds, n, z = tw(t, (-2, (112, 4, -20)), (0, (92, 4, -20)), (1.6, (3, 6, -20)), (2.4, (-14, 6, -31)), (3.1, (-27, 12, -24)), (3.8, (-34, 9, -20)), (4.5, (-29, 0, -22)), (5.2, (-6, -14, -14)), (5.9, (14, -5, -2)), (6.6, (16, 2, 4)), (7.0, (9, -3, 32)), (7.5, (-28, -6, 72)), (8.3, (-34, 16, 46)), (9.0, (-30, 13, 42)), (9.8, (-20, 13, 34)), (10.4, (-18, 11, 14)), (10.9, (-9, 9, 1)), (11.5, (12, 9, -5)), (12.0, (17, 6, -12)), (12.7, (17, 7, -15)), (13.3, (18, 9, -8)))
    p = W(SV(t)+ds, n, z)
    if t > 13: k_ = float(tw(t, (13, 0), (13.8, 1))); p = p*(1-k_)+(veil(t)+tw(t, (13, (14, -14, 6)), (14.2, (19, -15, 11)), (15.8, (14, -12, 19)), (16.5, (12, -11, 15)), (17, (15, -14, 11))))*k_
    return p
def look(t):
    """what the cameraman is trying to hold in frame"""
    v, h = veil(t), head(t); k_ = float(tw(t, (0, .25), (1.2, .0), (2.6, .0), (3.3, .62), (4.6, .75), (5.4, .62), (6.0, .42), (6.5, .40), (6.75, .12), (7.4, .3), (10., .25), (10.6, .0), (11.1, .15), (11.6, .45), (12.3, .62), (12.9, .6), (13.6, .40), (17, .36)))
    o = v*(1-k_)+h*k_; g_ = float(tw(t, (7., 0), (8., 1), (9.4, 1), (10.3, 0))); return o*(1-g_)+W(SV(t)-40, 0, -4)*g_
LENS = lambda t: float(tw(t, (0, 27), (1.5, 18), (2.2, 19), (2.75, 34, 'o'), (3.2, 31), (3.7, 19), (5.2, 17), (6.1, 21), (6.9, 20), (8.2, 29), (9.0, 30), (9.7, 36, 'o'), (10.1, 34), (10.7, 19), (12., 17), (12.6, 19), (14, 19), (16.4, 22), (17, 20)))
P_ = lambda t, ds, n, z: W(SV(t)+ds, n, z)
def on(t, ds, n, z): s = SV(t)+SURGE(t); v = veil(t); return v+lut(T0, s)*ds+lut(N0, s)*n+A3((0, 0, z))
mid = lambda t, k: veil(t)*(1-k)+head(t)*k
def brow(t): h = head(t); d = unit(veil(t+.05)-h); return h+d*2+A3((0, 0, 29.)), d
SEG = [  # end, camera place, what he looks at, lens, hands, keeps out of the dragon's way
 (1.70, lambda t: P_(t, float(tw(t, (0, 84), (1.7, 50))), 2+3*sin(t), float(tw(t, (0, -2), (1.7, 2)))), lambda t: mid(t, float(tw(t, (-1, .30), (.1, .30), (1.0, .46)))), lambda t: float(tw(t, (0, 43), (.9, 62), (1.7, 54))), .5, 0),                # long lens, both of them pressed together
 (3.15, lambda t: W(SV(2.42), 5, -40.5), lambda t: mid(t, .0)*(1-float(tw(t, (2.1, 0), (2.3, 1))))+W(SV(2.42)-60, 0, -8)*float(tw(t, (2.1, 0), (2.3, 1))), lambda t: 19., .9, 0),                      # a stone in the river: he rips past, then the whole belly goes over
 (4.45, want, look, LENS, 1., 1),                                                                                                                                                       # flying next to the jaw
 (5.45, lambda t: brow(t)[0], lambda t: veil(t)+A3((0, 0, -1.5)), lambda t: 28., .8, 0),                                                                                                    # riding on the head of the dragon
 (6.08, lambda t: on(t, 13., -4.5+1.5*sin(t*2), float(tw(t, (5.4, -2.5), (6.1, 0)))), lambda t: mid(t, .24), lambda t: float(tw(t, (5.4, 24), (6.1, 22))), 1., 0),   # in front of his chest, looking back
 (7.10, lambda t: P_(t, float(tw(t, (6., 17), (7.1, 21))), -27, float(tw(t, (6., 13), (6.5, 19), (7.1, 20)))), lambda t: P_(t, float(tw(t, (6., -8), (6.36, -5), (6.56, 3), (7.1, 0))), -7, float(tw(t, (6., 4), (6.5, 7), (6.85, 11), (7.1, 10)))), lambda t: float(tw(t, (6., 19), (6.5, 19), (6.62, 21, 'o'), (7.1, 19))), .8, 0),   # from the side and a little above, steady: the bite comes, both feet hit the snout in full view
 (8.25, lambda t: P_(t, float(tw(t, (7., -72), (8.3, -62))), 8, 66), lambda t: mid(t, .30), lambda t: float(tw(t, (7., 40), (8.3, 50))), .8, 0),                                                                                                   # from the rim, the whole animal
 (9.90, lambda t: P_(t, float(tw(t, (8.2, 34), (9.9, 20))), float(tw(t, (8.2, 34), (9.9, 24))), float(tw(t, (8.2, -14), (9.9, 2)))), lambda t: mid(t, float(tw(t, (8.2, .38), (8.7, .50)))), lambda t: float(tw(t, (8.2, 21.5), (9.9, 19))), .9, 0), # beside them, stones passing the lens
 (11.45, lambda t: on(t, float(tw(t, (9.9, -23), (11.4, -17.5))), 2.5*cos(t*1.7), 5.), lambda t: veil(t)*.75+on(t, 60, 0, 0)*.25, lambda t: float(tw(t, (9.9, 34), (11.4, 23))), 1.1, 0),            # at his heels, the arch comes
 (13.35, want, look, LENS, 1., 1),                                                                                                                                                      # past the arch, looking back
 (14.90, lambda t: W(1483, 9, -34), lambda t: mid(t, float(tw(t, (13.3, .1), (14.9, .3)))), lambda t: float(tw(t, (13.3, 26), (14.9, 58))), .9, 0),                                              # from the river, straight up
 (17.05, want, look, LENS, 1., 1),                                                                                                                                                       # above him, looking down into the mouth
]
SEG += [
 (18.25, lambda t: veil(t)+lut(T0, 1450.)*-13+lut(N0, 1450.)*5+A3((0, 0, 11.)), lambda t: mid(t, .42), lambda t: float(tw(t, (17., 19), (18.2, 23))), 1., 0),      # over his shoulder, straight down at it
 (19.55, lambda t: W(1456+float(tw(t, (18.2, 8), (19.5, -4))), float(tw(t, (18.2, 58), (19.5, 50))), 230), lambda t: mid(t, .50), lambda t: float(tw(t, (18.2, 25), (18.9, 26), (19.05, 31, 'o'), (19.5, 28))), 1., 0),     # from the side: him above, the jaws below, the chain between
 (21.70, lambda t: W(1462, -74, float(tw(t, (19.5, 214), (21.1, 222), (21.7, 200)))), lambda t: mid(t, .50), lambda t: float(tw(t, (19.5, 27), (20.2, 27), (20.45, 23, 'o'), (21.7, 26))), 1., 0),                                                                      # from below: it goes over him
 (22.55, lambda t: veil(t)+A3((4., 0, 0))*0+lut(N0, 1470.)*-float(tw(t, (21., 17), (22.6, 13)))+lut(T0, 1470.)*0.+A3((0, 0, float(tw(t, (21., 9), (22.6, 13))))), lambda t: mid(t, .36), lambda t: float(tw(t, (21., 20), (22.6, 17))), 1.2, 0),     # falling with him, over his shoulder: the chain, the head, the river coming up
 (24.30, lambda t: W(1562, 13, -39.), lambda t: W(1496, 4, float(tw(t, (22.5, 22), (23.05, -4, 'i'), (24.3, -14)))), lambda t: 21., .8, 0),                        # the river
 (99., lambda t: W(float(tw(t, (24.3, 1548), (26.5, 1544))), 3.0, -38.), lambda t: W(1504, float(tw(t, (24.3, .2), (26.5, -1.3))), -34.2), lambda t: float(tw(t, (24.3, 28), (26.5, 31))), .30, 0)]          # quiet
SG = lambda t: 8 if 11.4 < t < 11.565 else next(i for i, s in enumerate(SEG) if t < s[0]-1e-6)      # the heels camera stays three frames longer: he was cut off in the first ones of the next
def film():
    A = [film1(i) for i in range(len(SEG))]; return A
def film1(i_):
    t1, want, look, LENS, hands, away = SEG[i_]; ta = (0. if i_ == 0 else SEG[i_-1][0])-.8; t1 = min(t1, DUR)+.12
    """simulate him: 96 steps a second"""
    dt = 1/96.; ts = np.arange(ta, t1, dt); p = want(ta); v = (want(ta+dt)-p)/dt; d = unit(look(ta)-p); w = A3((0, 0, 0)); roll = rv = 0.; ln = LENS(ta); out = []; r_ = np.random.default_rng(11); ph = r_.uniform(0, 6.28, (6, 9)); fq = np.array([.17, .31, .47, .83, 1.1, 1.46, 2.9, 3.5, 4.1]); am = np.array([.55, .45, .35, .30, .26, .20, .10, .09, .07])
    for t in ts:
        tg = want(t); vt = (want(t+dt)-tg)/dt; a = 46*(tg-p)+11.5*(vt-v)
        for a_ in (0, 14, 30, 48, 70, 95, 125, 160):                   # he keeps out of the way of the animal and never touches Veil
            q_ = p-head(t-a_/100.); dq = np.linalg.norm(q_); R_ = 40 if a_ < 40 and 2.4 < t < 4.4 else 27 if a_ < 40 else 22
            if away and dq < R_: a = a+q_/dq*(R_-dq)*150
        q_ = p-veil(t); dq = np.linalg.norm(q_)
        if dq < FL('VR', 15): a = a+q_/dq*(FL('VR', 15)-dq)*260
        a = a+A3((0, 0, 1))*max(0, -41-p[2])*400; p, v = p+v*dt, v+a*dt                            # body: heavy, drifts wide, comes back
        e = unit(look(t-.10)+(look(t-.10)-look(t-.16))*.9-p); vd_ = unit((veil(t-.03) if i_ not in (1, 5, 6, 16, 17) else look(t))-p); an = np.arccos(np.clip(e@vd_, -1, 1)); lim = D(11.)*21./max(ln, 21.)*(1.9 if i_ == 0 else 1.35 if i_ == 7 else .55 if i_ == 9 else 1.35 if i_ == 2 else 1); e = e if an < lim else unit(vd_+(e-vd_*(e@vd_))/max(1e-6, np.linalg.norm(e-vd_*(e@vd_)))*np.tan(lim)); kq = 1+.9*bump(t, 2.9, .1, 1.)+.9*bump(t, 4.45, .1, 1.2)+.9*bump(t, 10.8, .1, 1.1)+1.6*bump(t, 1.35, .15, 1.3)+1.2*bump(t, 6.4, .1, 1.2)+1.6*bump(t, 11.3, .1, .8); w = w+(FL('EG', 600)*kq*(e-d)-FL('EG', 600)**.5*1.45*kq**.5*w)*dt; d = unit(d+w*dt)                      # eyes: a tenth late, then overshoot
        f_ = unit(d); s_ = unit(np.cross(f_, (0, 0, 1)) if abs(f_[2]) < .97 else (1, 0, 0)); ra = float(np.clip(np.dot(a, s_)*(.11 if not 4.6 < t < 6.2 else .05), -22, 22)); rv += (34*(ra-roll)-8*rv)*dt; roll += rv*dt; ln += (LENS(t-.08)-ln)*dt*6
        sp = np.linalg.norm(v)/100; amp0 = hands*(24./max(ln, 24.))**.8; near = np.exp(-(np.linalg.norm(head(t)-p)/34)**2); N_s = (np.sin(2*pi*fq*t+ph)*am).sum(1); amp = amp0*(.55+.5*min(sp, 1.4)+1.2*near)
        hit = shake(t, *[(x+.03, k_) for x, k_ in zip(HIT, (1., 1.5, 1.1, 1.4, 1.2, 2.2))]); p_ = p; out.append(np.r_[p+N_s[:3]*.13*amp+hit*.35, d, roll+N_s[3]*1.5*amp+hit[2]*2.2, (N_s[4]*.95*amp+hit[0]*1.5), (N_s[5]*.85*amp+hit[1]*1.7), ln])
    return ts, np.array(out)
CAMS = film(); PT = q_('POSETEST')
def camx(t, g=None): a, b_ = CAMS[SG(t) if g is None else g]; return np.array([np.interp(t, a, b_[:, i]) for i in range(10)])
def check():
    out, far, near = [], [], []; f0 = None
    for f in range(round(DUR*24)):
        t = f/24; x = camx(t); d = unit(x[3:6]); s_ = unit(np.cross(d, (0, 0, 1))); u_ = np.cross(s_, d); q = veil(t)-x[:3]; z = q@d; a = D(x[6]); X, Y = q@s_, q@u_; X, Y = X*cos(a)+Y*sin(a), -X*sin(a)+Y*cos(a); h_ = 18/x[9]
        if z < 0 or abs(X/z) > h_*9/16 or abs(Y/z) > h_: out.append(f)
        far.append(5.6/max(z, .1)/(2*h_)); near.append(min(np.linalg.norm(x[:3]-head(t-a_/100.)) for a_ in range(0, 200, 8)))
    def runs(l): r_ = []; [r_.append([f, f]) if not r_ or f != r_[-1][1]+1 else r_[-1].__setitem__(1, f) for f in l]; return [(round(a/24, 2), round(b/24, 2)) for a, b in r_]
    print('FRAME CHECK out', runs(out), 'sum %.2f s' % (len(out)/24)); print('FRAME CHECK Veil under 6%% of height', runs([i for i, v in enumerate(far) if v < .06])); print('FRAME CHECK dragon closer than 15', runs([i for i, v in enumerate(near) if v < 15]), 'min %.1f' % min(near), flush=True)
if q_('CHECK'): check(); os._exit(0)
def cam(t, g=None):
    if PT: v = veil(t); s_ = SV(t); f_ = lut(T0, s_); n_ = lut(N0, s_); return v+f_*9+n_*11+A3((0, 0, 2.5)), v, 38., 0.
    x = camx(t, g); p, d = x[:3], unit(x[3:6]); s_ = unit(np.cross(d, (0, 0, 1)) if abs(d[2]) < .985 else (1, 0, 0)); u_ = np.cross(s_, d); d = unit(d+s_*np.tan(np.radians(x[7]))+u_*np.tan(np.radians(x[8]))); return p, p+d*30, float(x[9]), float(x[6])
# ---------------------------------------------------------------- build the canyon
stone('rock', (.060, .066, .076), (.215, .235, .255), .42, None, bump=1.3, r=.58, lo=.15)
for x in M['rock'].node_tree.nodes:
    if x.type == 'BUMP': x.inputs['Distance'].default_value = min(x.inputs['Distance'].default_value, 1.8)
SR = (int(q_('S0', -390)), int(q_('S1', 1790))); FN = FL('FINE', 1.5)
def wall(s_):
    s = np.arange(SR[0], SR[1], 1.0/FN); z = np.linspace(-54, 135, int(170*FN)); Y, Z = np.meshgrid(s, z, indexing='ij'); P0 = np.stack([np.full_like(Y, s_*30.), Y, Z], -1).astype('f4')
    nn = fnoise(P0*np.array([1, 1, .30], 'f4'), .030, 3+s_, 5); st = fnoise(P0*np.array([.2, .2, 1.6], 'f4'), .07, 9, 3); rg = 1-np.abs(fnoise(P0*np.array([1, 1, .2], 'f4'), .06, 21+s_, 4)); top = 95+22*fnoise(P0*np.array([0, 1, 0], 'f4'), .02, 31+s_, 3)
    w = width(Y)+.10*np.maximum(Z, 0)-nn*13-rg*7+np.round(st*5)/5*4+4-np.abs(fnoise(P0*np.array([1, 1, .6], 'f4'), .22, 5, 4))*4.6-np.abs(fnoise(P0*np.array([1, 1, .5], 'f4'), .7, 8, 3))*1.9-(np.round(fnoise(P0*np.array([1, 1, .35], 'f4'), .16, 41, 3)*4)/4)*3.2+np.maximum(Z-top, 0)*2.4-np.clip(-36-Z, 0, 12)*.8
    v = W(Y, s_*np.maximum(w, 15), Z).reshape(-1, 3); a, b = len(s), len(z); i, j = np.meshgrid(np.arange(a-1), np.arange(b-1), indexing='ij'); f = np.stack([i*b+j, (i+1)*b+j, (i+1)*b+j+1, i*b+j+1], -1).reshape(-1, 4); return mesh('Wall', v, f if s_ < 0 else f[:, ::-1], 'rock')
wall(-1); wall(1)
k = pbr('river', (.012, .020, .028), .17, 0, .6); k.l(k.bump(k.noise(.35, 8, rough=.68), 1., 1.6), k.b.inputs['Normal']); k.l(k.mix(k.ramp(k.noise(.14, 9, rough=.72), .53, .66), (.010, .020, .030), (.30, .38, .44)), k.b.inputs['Base Color'])
s = np.arange(SR[0], SR[1], 1.2); n = np.arange(-80, 80, 1.2); Y, Q_ = np.meshgrid(s, n, indexing='ij'); P0 = np.stack([Q_, Y*.6, 0*Y], -1).astype('f4'); a, b = Y.shape; i, j = np.meshgrid(np.arange(a-1), np.arange(b-1), indexing='ij')
mesh('River', W(Y, Q_, -45+fnoise(P0, .11, 3, 4)*1.7+np.abs(fnoise(P0, .4, 7, 3))*.6).reshape(-1, 3), np.stack([i*b+j, i*b+j+1, (i+1)*b+j+1, (i+1)*b+j], -1).reshape(-1, 4), 'river')
def wet(m, rough=.42, coat=.55, crough=.16, sat=1., val=1., spec=.45):
    nt = M[m].node_tree; b = next(x for x in nt.nodes if x.type == 'BSDF_PRINCIPLED'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3.1; nz.inputs['Detail'].default_value = 8; nz.inputs['Roughness'].default_value = .68; tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], nz.inputs['Vector']); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = .35; mr.inputs['From Max'].default_value = .68; mr.inputs['To Min'].default_value = rough-.16; mr.inputs['To Max'].default_value = rough+.22; nt.links.new(nz.outputs[0], mr.inputs['Value']); nt.links.new(mr.outputs[0], b.inputs['Roughness']); b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = crough; b.inputs['Specular IOR Level'].default_value = spec
    i = b.inputs['Base Color']
    if i.links: h = nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value = sat; h.inputs['Value'].default_value = val; nt.links.new(i.links[0].from_socket, h.inputs['Color']); nt.links.new(h.outputs[0], i)
wet('scale', .44, .5, .27, .9, 1.7); wet('skin', .48, .45, .30, .9, 1.6); wet('belly', .50, .45, .18, .62, .50); wet('bone', .52, .22, .28, .7, .55); wet('mouth', .40, .55, .22, .72, .62)
def micro(m, sc=62., st=.55, wr=.5):
    nt = M[m].node_tree; b = next(x for x in nt.nodes if x.type == 'BSDF_PRINCIPLED'); N_ = nt.nodes.new; ln = nt.links.new; tc = N_('ShaderNodeTexCoord'); src = b.inputs['Normal'].links[0].from_socket if b.inputs['Normal'].links else None
    vo = N_('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = sc; vo.feature = 'SMOOTH_F1'; no = N_('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = sc*.32; no.inputs['Detail'].default_value = 9; no.inputs['Roughness'].default_value = .7
    ln(tc.outputs['Object'], vo.inputs['Vector']); ln(tc.outputs['Object'], no.inputs['Vector']); b1, b2 = N_('ShaderNodeBump'), N_('ShaderNodeBump'); b1.invert = True; b1.inputs['Strength'].default_value = st; b1.inputs['Distance'].default_value = .012*DS; b2.inputs['Strength'].default_value = wr; b2.inputs['Distance'].default_value = .02*DS
    ln(vo.outputs['Distance'], b1.inputs['Height']); ln(no.outputs[0], b2.inputs['Height'])
    if src: ln(src, b2.inputs['Normal'])
    ln(b2.outputs[0], b1.inputs['Normal']); ln(b1.outputs[0], b.inputs['Normal'])
    i = b.inputs['Base Color']                                       # colder and paler in the folds, darker on the ridges
    if i.links: mx = N_('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = .85; rp = N_('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .30; rp.color_ramp.elements[0].color = (.38, .42, .50, 1); rp.color_ramp.elements[1].position = .70; rp.color_ramp.elements[1].color = (1.35, 1.25, 1.12, 1); ln(no.outputs[0], rp.inputs[0]); ln(i.links[0].from_socket, mx.inputs[6]); ln(rp.outputs[0], mx.inputs[7]); ln(mx.outputs[2], i)
micro('skin', 58., .60, .6); micro('scale', 90., .35, .5); micro('belly', 60., .3, .5); micro('bone', 30., .28, 1.); micro('mouth', 46., .7, .6)
WHISK.data.materials.clear(); WHISK.data.materials.append(M['skin'])
def haze(m, L=420., c_=(.050, .078, .115)):
    nt = M[m].node_tree; out = next(x for x in nt.nodes if x.type == 'OUTPUT_MATERIAL'); s0 = out.inputs['Surface'].links[0].from_socket; cd = nt.nodes.new('ShaderNodeCameraData'); a = nt.nodes.new('ShaderNodeMath'); a.operation = 'DIVIDE'; a.inputs[1].default_value = -L; nt.links.new(cd.outputs['View Distance'], a.inputs[0]); b = nt.nodes.new('ShaderNodeMath'); b.operation = 'EXPONENT'; nt.links.new(a.outputs[0], b.inputs[0]); em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (*c_, 1); mx = nt.nodes.new('ShaderNodeMixShader'); nt.links.new(b.outputs[0], mx.inputs[0]); nt.links.new(em.outputs[0], mx.inputs[1]); nt.links.new(s0, mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs['Surface'])
haze('rock'); haze('river'); CHK = []
def rockball(name, r, sd_): f = lambda p_: box(p_, (0, 0, 0), (.62, .5, .55), .05, rot('Z', sd_*37)@rot('X', sd_*71))+fnoise(p_, 1.1, sd_, 4)*.42+np.abs(fnoise(p_, 2.6, sd_+9, 3))*.14; o = sculpt(name, f, (-1.1,)*3, (1.1,)*3, .06, 'rock', smooth=False); o.scale = (r,)*3; return o
if True:                                                     # stone arch: two halves that break outwards
    pass; _ = 0; o = np.linspace(0, pi, 90); pth = W(ARCH+0*o, 27*np.cos(o), -16+33*np.sin(o)); 
if True:
    g = np.random.default_rng(3); base = [rockball('Chunk', 1, i) for i in range(8)]; [setattr(x, 'hide_render', True) for x in base]
    for i in range(560): th = g.uniform(0, pi); rr = 7*np.sqrt(g.random()); ph = g.uniform(0, 2*pi); p = W(ARCH+rr*cos(ph)*.9, (27+rr*sin(ph))*cos(th), -16+(33+rr*sin(ph))*sin(th)); o = base[i % 8].copy(); link_ = bpy.context.scene.collection.objects.link(o); o.hide_render = False; r = g.uniform(2.4, 6.0) if i < 270 else g.uniform(.5, 1.8); o.scale = (r,)*3; o.rotation_euler = g.uniform(0, 6, 3); d = unit(p-W(ARCH, 0, -6)); CHK.append((o, p.copy(), T0[int(ARCH+400)]*g.uniform(18, 75)+d*g.uniform(4, 30)+A3((0, 0, g.uniform(0, 16))), 12.28+abs(th-pi/2)*.07, g.uniform(-5, 5, 3), o.rotation_euler.copy()))
if True:
    g = np.random.default_rng(5); base = [rockball('Chunk', 1, i) for i in range(6)]; [setattr(x, 'hide_render', True) for x in base]
    for i in range(130): t1 = g.choice((4.5, 5.6))+g.uniform(0, .5); h_ = head(t1); sd_ = 1 if t1 < 5.4 else -1; s1 = -h_[1]; p = W(s1+g.uniform(-9, 9), sd_*(width(s1)-9), h_[2]+g.uniform(-14, 14)); o = base[i % 6].copy(); bpy.context.scene.collection.objects.link(o); r = g.gamma(2, .5)+.3; o.scale = (r,)*3; o.hide_render = False; CHK.append((o, p, -lut(N0, s1)*sd_*g.uniform(6, 26)+lut(T0, s1)*g.uniform(15, 60)+A3((0, 0, g.uniform(-4, 12))), t1, g.uniform(-6, 6, 3), o.rotation_euler.copy()))
g = np.random.default_rng(21); base = [rockball('Chunk', 1, 20+i) for i in range(6)]; [setattr(x, 'hide_render', True) for x in base]
for i in range(300):                                                # boulders and stone needles in the river
    s1 = g.uniform(-300, 1700); sd_ = g.choice((-1, 1)); r = g.gamma(2.2, 1.5)+1; o = base[i % 6].copy(); bpy.context.scene.collection.objects.link(o); o.name = 'Boulder'; o.hide_render = False; tall = g.random() < .18; o.scale = (r, r, r*(3.2 if tall else 1)); o.rotation_euler = (0, 0, g.uniform(0, 6)); o.location = V(W(s1, sd_*(width(s1)-g.uniform(8, 20)), -45+r*.2))
# lightning: real bolts behind the canyon, seen only while they flash
emit('bolt', (.70, .85, 1.), 60.); BOLT = []
for i, t0 in enumerate(FLS):
    g = np.random.default_rng(50+i); p_, a_, *_ = cam(t0+.06); d = a_-p_; d[2] = 0; d = unit(d); s_ = npa((d[1], -d[0], 0)); b0 = p_*npa((1, 1, 0))+d*620+s_*g.uniform(-70, 70)
    def zig(a, b, n, j): f = np.linspace(0, 1, n)[:, None]; k = np.cumsum(g.normal(size=(n, 3)), 0); k -= k[0]+(k[-1]-k[0])*f; return a+(b-a)*f+k*j
    m = zig(b0+npa((0, 0, 560)), b0+s_*g.uniform(-60, 60)+npa((0, 0, 20)), 42, 7.); it = [([tuple(x) for x in m], np.full(42, 1.5))]
    for _ in range(6): q0 = m[g.integers(5, 32)]; e = zig(q0, q0+s_*g.uniform(-130, 130)+npa((0, 0, -g.uniform(50, 160))), 16, 5.); it.append(([tuple(x) for x in e], np.linspace(.8, .15, 16)))
    o = tubes('Bolt', it, 'bolt', na=5); BOLT.append((t0, o))
_h = (HERE/'hunt.py').read_text(encoding='utf8'); _a = _h.index("k = pbr('drop'"); exec(compile(_h[_a:_h.index("if SH.get('skim')", _a)], 'drops', 'exec'), globals())
def spray(t):
    """water ripped off the river by the wind of the dragon"""
    for o in [o for o in bpy.data.objects if o.name.startswith('Drops')]: d = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(d)
    k_ = float(tw(t, (1.6, 0), (2.4, 1), (5., 1), (5.8, 0), (10.4, 0), (11.2, 1), (13.4, 1), (14.4, 0)))
    if k_ < .02: return
    g = np.random.default_rng(6); n = 60000; s0 = g.uniform(100, 1500, n); sh_ = -head(t)[1]; ok = (sh_-s0 > -6) & (sh_-s0 < 170); s0 = s0[ok]; m = len(s0); n0 = g.normal(size=m)*13; vz = g.gamma(2., 6., m); a_ = (sh_-s0+6)/100.; vn = np.sign(n0)*g.gamma(2., 5., m); z = -44.5+vz*a_*1.6-16*a_**2; up_ = z > -45; q_ = W(s0+25*a_, n0+vn*a_, z)[up_]; r_ = (np.minimum(g.gamma(1.2, .55, m), 1.6)*.026*k_)[up_]; vv = (lut(T0, s0)*25+lut(N0, s0)*vn[:, None]+np.stack([0*a_, 0*a_, vz*1.6-32*a_], 1))[up_]
    if len(q_): drops(q_, r_, vv, stretch=7.)
_a = _h.index("k = metal('iron'"); exec(compile(_h[_a:_h.index("if N_ == 7: pass", _a)], 'chain', 'exec'), globals()); CGL = None
hl = lambda p: np.array(HD.matrix_world@V(p))
def hand(n): return np.array(KL[n].low.matrix_world@V((0, 0, -1.55)))
def chains(t):
    global CGL
    for o in [o for o in bpy.data.objects if o.name.startswith('Chain') and o.type == 'MESH']: d = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(d)
    if CGL is None: CGL = point('ChainG', (0, 0, 0), 0, (.16, .45, 1.), .6)
    CGL.data.energy = 0
    if not 18.46 < t < 24.2: return
    q_ = float(tw(t, (18.46, .04), (18.88, 1., 'l'))); wr = float(tw(t, (18.86, 0), (19.12, 1, 'o'))); a, b = hand('Arm_R'), hand('Arm_L'); e = hl((0, 1.15, .30)); tens = 1-float(tw(t, (18.9, .55), (19.2, 0), (20.6, 0), (21.4, .5), (24., 1.)))
    for k_, s_ in ((0, a), (1, b)):
        if k_ and t < 18.9: continue
        E = s_+(e-s_)*q_; d = E-s_; L = np.linalg.norm(d); pts_ = [s_+d*u+A3((.4*(1-2*k_), .3, 0))*L*.05*sin(pi*u)-A3((0, 0, 1))*L*.20*(1-tens)*sin(pi*u)+L*(.045*(1-q_)+.012*np.exp(-max(0, t-18.95)*3))*A3((sin(u*11-t*46), cos(u*9-t*40), 0))*sin(pi*u) for u in np.linspace(0, 1, 11)]; chain(pts_, .85, r=.24)
    if wr > .03: chain(snout(3.4*wr, y0=.62, y1=1.35, sz=.9), .040*DS, r=.22)
    for o in bpy.data.objects:
        if o.name.startswith('Chain') and o.type == 'MESH': o.pass_index = 3
    CGL.location = V((e+a)/2); CGL.data.energy = 2600*(1+2*flick(t, 18.95, 20.3))
RV0 = None
def splash(t):
    """the river when the dragon lands: a dent, a ring wave, a crown of water"""
    global RV0
    if t < 22.8: return
    o = find('River'); RV0 = co(o) if RV0 is None else RV0; v = RV0.copy(); c0 = W(1500, 4, 0); tau = t-22.97; r_ = np.hypot(v[:, 0]-c0[0], v[:, 1]-c0[1]); v[:, 2] += .5*np.sin(v[:, 0]*.5+t*2.2+np.sin(v[:, 1]*.31+t))*min(1, max(0, tau))
    if tau > 0: R0 = 9+17*tau**.7; v[:, 2] += 7*min(1, tau/.10)*np.exp(-tau*1.0)*np.exp(-((r_-R0)/(3+tau*2))**2)*(1+.7*fnoise(np.stack([v[:, 0], v[:, 1], 0*r_+t], -1).astype('f4'), .3, 12, 3))-3*np.exp(-tau*2.2)*np.exp(-(r_/8)**2)
    put(o, v)
    if ROPE is not None and tau > -.3:
        P3, R3, V3 = [], [], []; cq = cam(t+1e-4)[0]
        for j, (th, hx_, hy_, pw_) in enumerate(ROPE[4]):
            ta = t-th
            if not .01 < ta < 2.6: continue
            g = np.random.default_rng(100+j); n = 2600; a = g.random(n)*2*pi; vr = 2+g.random(n)**1.3*13*pw_; vz = (5+26*g.random(n)**.8)*pw_; dl = g.exponential(.08, n); q = np.maximum(ta-dl, 0); X = hx_+(5+vr*q)*np.cos(a)+g.normal(size=n)*1.5; Y = hy_+(5+vr*q)*np.sin(a)+g.normal(size=n)*1.5; Z = -44.5+vz*q-15*q*q; ok = (Z > -45) & (q > 0) & (np.sqrt((X-cq[0])**2+(Y-cq[1])**2+(Z-cq[2])**2) > 20)
            P3.append(np.stack([X, Y, Z], 1)[ok]); R3.append((np.minimum(g.gamma(1., .55, n), 1.7)*.045)[ok]); V3.append(np.stack([np.cos(a)*vr, np.sin(a)*vr, vz-30*q], 1)[ok])
            r_ = np.hypot(v[:, 0]-hx_, v[:, 1]-hy_); v[:, 2] += .55*pw_*np.exp(-ta*1.6)*np.exp(-((r_-6-15*ta)/3.5)**2)
        put(o, v); BODYDROPS = (np.concatenate(P3), np.concatenate(R3), np.concatenate(V3)) if P3 else None
    else: BODYDROPS = None
    if .01 < tau < 3.2:
        g = np.random.default_rng(6); n = 150000; a = g.random(n)*2*pi; ray_ = .5+.5*np.abs(np.sin(a*5+1)+.7*np.sin(a*11+2)+.5*np.sin(a*23))/1.6; vz = 9+44*ray_*g.random(n)**.6; vr = 3+g.random(n)**1.4*17; dl = g.exponential(.10, n); tt_ = np.maximum(tau-dl, 0); Z = -44.5+vz*tt_-15*tt_**2; Rr = 9+vr*tt_+g.normal(size=n)*.35; cp_ = cam(t+1e-4)[0]; ok = (Z > -45) & (tt_ > 0) & (np.sqrt((c0[0]+Rr*np.cos(a)-cp_[0])**2+(c0[1]+Rr*np.sin(a)-cp_[1])**2+(Z-cp_[2])**2) > 27)
        CROWN = (np.stack([c0[0]+Rr*np.cos(a), c0[1]+Rr*np.sin(a), Z], 1)[ok], (np.minimum(g.gamma(1.0, .55, n), 1.7)*.036*(1+.4*np.minimum(tt_, 1)))[ok], np.stack([np.cos(a)*vr, np.sin(a)*vr, vz-30*tt_], 1)[ok])
    else: CROWN = None
    both = [x for x in (CROWN, BODYDROPS) if x]
    if both: drops(*[np.concatenate([x[i] for x in both]) for i in range(3)], stretch=2.4)
# ---------------------------------------------------------------- the dragon rides its own track
def upframes(c, up): T_ = np.gradient(c, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; S_ = np.cross(T_, up); S_ /= np.linalg.norm(S_, axis=1)[:, None]+1e-9; return np.stack([T_, S_, np.cross(S_, T_)], -1)
C0 = np.array(C, 'f8'); FR0 = upframes(C0, npa((0, 0, 1))); SK = []; J0 = SH['jaw']; ARC = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C0, axis=0), axis=1))]; ARC = (ARC[-1]-ARC)*DS
for o in DRAG:
    if o.parent is MO: v = co(o); i_ = nearest(C0, v); SK.append((o, i_, np.einsum('nji,nj->ni', FR0[i_], v-C0[i_])))
TT = np.arange(-5, DUR+.3, 1/48.); HP = np.array([head(x) for x in TT])
HP = np.stack([np.convolve(np.pad(HP[:, i], 6, 'edge'), np.hanning(15)[1:-1]/np.hanning(15).sum(), 'valid') for i in range(3)], 1)
def _wide():
    k = np.hanning(43)[1:-1]; k /= k.sum(); L = np.stack([np.convolve(np.pad(HP[:, i], 20, 'edge'), k, 'valid') for i in range(3)], 1); w = np.clip(np.minimum((TT-5.9)/.4, (7.9-TT)/.5), 0, 1); w = (w*w*(3-2*w))[:, None]; return HP*(1-w)+L*w
HP0 = HP; HP = _wide()
def track(t):
    """positions along the past track of the head, by distance"""
    ts = np.linspace(TT[0], t, 900); q_ = np.stack([np.interp(ts, TT, HP[:, i]) for i in range(3)], 1)[::-1]; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q_, axis=0), axis=1))]; return q_, L
T0S, DN, RM, RB = 15., 3., 20., 6.7
def ropesim():
    """nodes every 3 units from the nose back. Air holds a body sideways but lets it slide along itself; it cannot stretch, bend tighter than RM or pass through itself. When the chain has won it is dead weight"""
    dt = 1/240.; n = int(ARC.max()/DN)+2; ar = np.arange(n)*DN; st0 = lambda t_: (lambda q_, L: np.stack([np.interp(ar, L, q_[:, i]) for i in range(3)], 1))(*track(t_)); x = st0(T0S); v = (x-st0(T0S-dt))/dt
    tz = -np.gradient(x, axis=0); tz /= np.linalg.norm(tz, axis=1)[:, None]; u = npa((0, 0, 1))*(1-abs(tz[:, 2:]))+npa((0, 1, 0))*tz[:, 2:]; out, ups, tt = [x.copy()], [u.copy()], [T0S]; ids = np.arange(n); far = np.abs(ids[:, None]-ids[None])*DN > 3.*RM; t = T0S; st = 0
    CH = [(k, 2*RM*np.sin(k*DN/(2*RM))) for k in (4, 7, 10, 14, 18)]; bed = np.where(ar < 40, -66., -50.5+2.6*np.sin(ar*.05)); sm = lambda t, a, b: (lambda k: k*k*(3-2*k))(min(1., max(0., (t-a)/(b-a))))
    while t < DUR+.15:
        t += dt; st += 1; dead = sm(t, 20.6, 22.2); T_ = np.gradient(x, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]+1e-9; al = (v*T_).sum(1)[:, None]*T_; pr = v-al; wet = (x[:, 2] < -46)[:, None]
        v = al*np.exp(-dt*(.35+4*wet))+pr*np.exp(-dt*(9.*(1-.72*dead)+5*wet)); v[:, 2] -= 70*dead*dt*(1-.75*wet[:, 0]); p = x+v*dt; H_ = head(t); rl = min(1., (t-T0S)/.8)
        for it in range(16):
            p[0] = H_
            for o in (0, 1): i = np.arange(o, n-1, 2); d = p[i+1]-p[i]; l = np.linalg.norm(d, axis=1)[:, None]+1e-9; e = d/l*(l-DN); w0 = np.where(i == 0, 0., .5)[:, None]; p[i] += e*w0; p[i+1] -= e*(1-w0)
            for k, c0 in CH[it % 2::2]: d = p[k:]-p[:-k]; l = np.linalg.norm(d, axis=1)[:, None]+1e-9; e = d/l*np.minimum(l-c0, 0)*.25*rl; f = np.zeros_like(p); f[:-k] += e; f[k:] -= e; p += f
            b_ = np.zeros_like(p); b_[1:-1] = (p[2:]+p[:-2])*.5-p[1:-1]; p += b_*.01
            if it % 5 == 0: D_ = p[:, None]-p[None]; l = np.linalg.norm(D_, axis=2)+1e-9; m = np.where(far & (l < 3.1*RB), (3.1*RB-l)/l, 0); p += (D_*m[..., None]).sum(1)*.18*rl
            p[:, 2] = np.maximum(p[:, 2], bed)
        p[0] = H_; v = np.clip((p-x)/dt, -420, 420); x = p
        tn = -np.gradient(x, axis=0); tn /= np.linalg.norm(tn, axis=1)[:, None]+1e-9; u = u-(u*tn).sum(1)[:, None]*tn; u /= np.linalg.norm(u, axis=1)[:, None]+1e-9                                   # the skin turns with the body, never flips
        if t > 22.: w = (.004+.05*np.exp(-(ar/45)**2)*sm(t, 22.6, 23.4))[:, None]; u = u*(1-w)+npa((0, 0, 1))*w
        s_ = u.copy(); s_[1:-1] = (u[2:]+u[:-2]+2*u[1:-1])/4; u = s_
        if st % 5 == 0: out.append(x.copy()); ups.append(u.copy()); tt.append(t)
    X_ = npa(out); hits = []                                                       # where and when the body meets the river
    for j in range(8, n, 2):
        z_ = X_[:, j, 2]; q = [i for i in range(330, len(z_)-1) if z_[i] > -43 >= z_[i+1]]
        if q: hits.append((tt[q[0]], X_[q[0], j, 0], X_[q[0], j, 1], min(1.6, (z_[q[0]]-z_[q[0]+1])*48/70.)))
    return npa(tt), X_, npa(ups), ar, hits
ROPE = None
LIVE = lambda t: float(tw(t, (18.9, 1), (19.4, 1.15), (20.4, .5), (21.6, .2), (23.2, 0)))
PHT = np.cumsum(np.r_[0, [7.5*float(tw(x, (18.6, 1), (20., .5), (23.5, .15)))/48. for x in np.arange(0, DUR+1, 1/48.)]])
def dragpose(t):
    global ROPE
    a = ARC+.0; tw_ = float(np.interp(t, np.arange(len(PHT))/48., PHT))/7.5
    if t >= T0S:
        if ROPE is None: ROPE = ropesim()
        tt, X_, U_, ar, _h = ROPE; f = np.clip((t-T0S)*48, 0, len(tt)-1.001); i = int(f); f -= i; X1 = X_[i]*(1-f)+X_[i+1]*f; U1 = U_[i]*(1-f)+U_[i+1]*f; gx = np.convolve(np.arange(7)*0+1/7., [1])
        X1 = np.stack([np.convolve(np.pad(X1[:, j], 3, mode='reflect', reflect_type='odd'), gx, 'valid') for j in range(3)], 1); c = np.stack([np.interp(a, ar, X1[:, j]) for j in range(3)], -1); up = np.stack([np.interp(a, ar, U1[:, j]) for j in range(3)], -1); c = np.stack([np.convolve(np.pad(c[:, j], 7, mode='reflect', reflect_type='odd'), np.ones(15)/15, 'valid') for j in range(3)], 1); c = c+(head(t)-c[-1])*np.exp(-(a/12)**2)[:, None]
    else:
        q_, L = track(t); c = np.stack([np.interp(a, L, q_[:, i]) for i in range(3)], -1); c = c+(head(t)-c[-1])*np.exp(-(a/34)**2)[:, None]; tz = np.clip(np.gradient(c, axis=0)[:, 2]/(np.linalg.norm(np.gradient(c, axis=0), axis=1)+1e-9), -1, 1)[:, None]; up = npa((0, 0, 1))*(1-abs(tz))+npa((0, 1, 0))*tz
    fr = upframes(c, up)
    k_ = np.clip((a-20)/110, 0, 1); ph = a*.045-tw_*7.5; c = c+fr[:, :, 1]*(LIVE(t)*k_*10*np.sin(ph))[:, None]+fr[:, :, 2]*(LIVE(t)*k_*5*np.sin(ph*.8+1))[:, None]; fr = upframes(c, up)
    for o, i_, l in SK: put(o, c[i_]/DS+np.einsum('nij,nj->ni', fr[i_], l))
    nose = c[-1]; kv_ = float(tw(t, (20.1, .75), (20.5, .1), (22.5, 0), (23.5, 0))); f_ = unit(unit(fr[-1, :, 0])*.55+unit(veil(t)-nose)*kv_) if t < 23.45 else unit(lut(T0, 1500.)-lut(N0, 1500.)*.42+A3((0, 0, .10))); pl = float(tw(t, (18.95, 0), (19.2, 1), (20., .9), (20.5, 0))); f_ = unit(f_+lut(N0, 1450.)*.42*sin(2*pi*1.15*(t-18.95))*pl+A3((0, 0, .26))*sin(2*pi*.9*(t-18.95)+.6)*pl); up = up if t < 23.45 else up*0+npa((0, 0, 1)); r_ = unit(np.cross(f_, up[-1])); u_ = np.cross(r_, f_); return nose, f_, r_, u_
JAW = lambda t: float(tw(t, (0, 20), (2.4, 32), (4.6, 16), (5.8, 36), (6.3, 50), (6.42, 51), (6.54, 2, 'i'), (6.8, 3), (7.6, 30), (11.6, 34), (12.2, 14), (12.6, 50, 'o'), (14, 26), (15.6, 42), (16.42, 53), (16.56, 2, 'i'), (17, 5), (17.7, 16), (18.4, 48), (18.86, 53), (18.98, 3, 'i'), (26.5, 3)))
# ---------------------------------------------------------------- Veil acts. One key pose for every moment, held, then a fast change
# lean, roll, turn | arm L pitch, spread, elbow | arm R | leg L, leg R (minus = knee up in front) | knee L, knee R | head | chest twist
ACT = [(0.00, (50, 0, 0,  -48, 26, 12,  -44, 30, 20,  20, 4, 8, 34,  -30, 0), 's'),       # flat out, both arms swept back
       (0.75, (54, 4, 0,  -56, 18, 6,  -54, 20, 8,  26, 16, 4, 10,  -32, 0), 's'),
       (1.15, (34, -10, 0,  40, 60, 40,  60, 54, 60,  -30, 12, 70, 40,  -10, 14), 's'),      # winds up: knee and arms gather
       (1.42, (58, -16, 0,  168, 6, 4,  -50, 26, 10,  30, 14, 4, 12,  -36, -14), 'b'),      # shoots past, one fist first
       (2.30, (54, -8, 0,  164, 8, 8,  -52, 24, 14,  26, 6, 6, 30,  -34, -8), 's'),
       (2.62, (42, 16, 24,  70, 62, 46,  -34, 52, 30,  -14, 24, 60, 10,  -14, 34), 'b'),     # looks back over the shoulder
       (3.15, (40, 20, 26,  62, 66, 40,  -28, 56, 34,  -20, 26, 66, 8,  -12, 38), 's'),
       (3.42, (20, -24, 0,  82, 82, 14,  84, 84, 16,  -34, -18, 74, 56,  -4, -10), 'b'),     # brakes into the turn, arms wide open
       (3.95, (24, -20, 0,  76, 78, 20,  80, 80, 22,  -28, -10, 66, 46,  -8, -6), 's'),
       (4.20, (56, 10, 0,  -46, 26, 16,  170, 4, 4,  10, 30, 30, 4,  -36, 14), 'b'),        # other fist, full speed
       (4.95, (54, 14, 0,  -50, 22, 10,  166, 8, 10,  22, 24, 12, 8,  -34, 10), 's'),
       (5.30, (-6, 10, 172,  54, 30, 84,  70, 26, 78,  -24, 14, 62, 34,  4, 0), 's'),       # turns round, flies backwards, guard up
       (6.15, (-14, 6, 176,  62, 24, 92,  78, 22, 88,  -36, 4, 78, 50,  8, 6), 's'),
       (6.38, (16, 0, 180,  30, 40, 100,  34, 40, 96,  -78, -66, 110, 100,  10, 0), 'i'),    # pulls both knees to the chest
       (6.52, (-34, 6, 180,  120, 70, 10,  110, 74, 12,  -46, -30, 4, 2,  16, 0), 'l'),      # kicks off the snout
       (6.80, (-52, 14, 170,  150, 50, 8,  140, 60, 14,  -10, 14, 8, 30,  20, -10), 'o'),
       (7.35, (10, -18, 60,  90, 80, 50,  20, 70, 40,  -40, 20, 80, 20,  0, -24), 's'),      # thrown sideways, catches himself
       (7.75, (56, 6, 0,  -52, 22, 8,  -50, 24, 10,  24, 14, 6, 16,  -32, 0), 'b'),
       (8.55, (50, 22, 0,  150, 30, 20,  -40, 44, 18,  28, 2, 6, 40,  -28, 16), 's'),       # leans through the S-bend
       (9.30, (50, -22, 0,  -40, 44, 18,  150, 30, 20,  2, 28, 40, 6,  -28, -16), 's'),
       (10.3, (54, 6, 0,  -50, 22, 10,  -48, 26, 12,  22, 10, 8, 24,  -32, 0), 's'),
       (10.9, (46, 14, 20,  66, 58, 50,  -36, 46, 26,  -16, 22, 58, 12,  -14, 34), 'b'),      # checks how close it is
       (11.35, (56, 0, 0,  174, 2, 2,  174, 2, 2,  22, 18, 2, 4,  -38, 0), 'b'),           # arrow: both arms ahead, thin, through the arch
       (12.20, (58, 0, 0,  172, 4, 4,  172, 4, 4,  24, 20, 4, 4,  -38, 0), 's'),
       (12.42, (22, -14, 0,  128, 40, 110,  122, 44, 112,  -48, -20, 88, 60,  12, 8), 'b'),    # stones fly: arms over the head
       (12.95, (26, -8, 0,  122, 40, 104,  118, 42, 104,  -38, -10, 76, 48,  8, 4), 's'),
       (13.40, (16, 0, 0,  -20, 36, 60,  -20, 36, 60,  -74, -60, 112, 104,  -20, 0), 's'),    # crouches in the air
       (13.66, (10, 0, 0,  176, -6, 2,  -30, 18, 8,  14, 6, 2, 8,  24, -14), 'b'),           # and launches straight up
       (14.7, (10, 6, 0,  172, 0, 8,  -26, 24, 14,  18, -8, 6, 34,  20, -8), 's'),
       (15.0, (14, -8, 10,  60, 50, 60,  -20, 40, 40,  -26, 18, 60, 14,  -34, 26), 'b'),      # looks down at the jaws
       (15.6, (14, -10, 10,  54, 54, 60,  -16, 44, 40,  -30, 20, 66, 14,  -38, 28), 's'),
       (15.85, (8, 4, 0,  -30, 20, 10,  176, -6, 2,  4, 18, 14, 2,  24, 14), 'b'),
       (16.38, (10, 0, 0,  -34, 24, 14,  170, 0, 8,  8, 14, 14, 8,  14, 10), 's'),
       (16.55, (-4, 6, 0,  120, 66, 30,  130, 62, 26,  -96, -88, 118, 112,  -30, 0), 'b'),     # knees up, the teeth close under his shoes
       (17.0, (4, 0, 0,  96, 78, 14,  100, 78, 14,  -40, -20, 60, 40,  -34, 0), 's'),
       (17.6, (18, 6, 0,  30, 60, 40,  24, 62, 46,  -20, 14, 50, 24,  -44, 0), 's'),        # stops in the air and turns to it
       (18.32, (-4, -14, -26,  168, 34, 70,  -46, 46, 30,  -34, 16, 70, 20,  -40, -30), 's'),   # winds up
       (18.56, (44, 8, 12,  58, 8, 2,  -56, 40, 20,  30, -20, 10, 60,  -34, 30), 'i'),       # throws the chain
       (18.95, (36, 4, 6,  50, 10, 6,  44, 18, 20,  20, -24, 14, 66,  -36, 12), 'o'),
       (19.45, (24, -8, 0,  40, 14, 30,  36, 16, 40,  -30, -10, 60, 40,  -34, -6), 's'),
       (20.02, (48, -12, -10,  26, 14, 10,  20, 16, 14,  -56, -36, 86, 70,  -38, -16), 's'),    # sinks into it
       (20.30, (-34, 20, 24,  166, 22, 8,  158, 26, 14,  26, 10, 6, 24,  6, 30), 'i'),       # and pulls with everything
       (20.90, (-26, 14, 20,  156, 30, 14,  146, 34, 20,  18, 2, 14, 40,  0, 22), 'o'),
       (21.40, (30, 0, 0,  -30, 30, 14,  -34, 34, 18,  -50, 14, 80, 20,  -34, 0), 's'),
       (22.90, (52, 0, 0,  -46, 22, 8,  -48, 24, 10,  18, 6, 8, 26,  -36, 0), 's'),
       (23.35, (-10, 0, 0,  40, 74, 20,  36, 76, 22,  -44, -12, 70, 40,  -20, 0), 'b'),      # brakes above the water
       (24.60, (3, 0, 0,  -4, 16, 10,  -6, 20, 16,  -6, 8, 14, 22,  -18, 0), 's'),
       (25.74, (3, 0, 0,  -4, 15, 10,  -6, 19, 16,  -6, 8, 14, 22,  -18, 0), 's'),
       (26.50, (2, 0, 0,  -4, 16, 12,  -6, 20, 18,  -7, 8, 15, 22,  -14, 0), 's')]            # calm to the end, even when the eye opens
ACT = [(k_[0], (40+(k_[1][0]-40)*.3 if k_[1][0] > 40 and k_[0] != 18.56 else k_[1][0],)+tuple(k_[1][1:]))+tuple(k_[2:]) for k_ in ACT]       # half upright, never flat
act = lambda t: tw(t, *ACT)
exec(compile((HERE/'../../../skills/vail/engine/fight/joints.py').read_text(encoding='utf8'), 'joints', 'exec'), F)
def limbs():
    skip = {c_[0] for c_ in getattr(VV, 'cloth', [])}; mov = [o for o in getattr(VV, 'moving', []) if o.parent in (J['Arm_L'], J['Arm_R'])]; kids = {o for m in mov for o in [m]+list(m.children_recursive)}
    K = {n: F['Limb'](J[n], n[:3], skip | kids) for n in ('Arm_L', 'Arm_R', 'Leg_L', 'Leg_R')}; mov += [o for n in ('Arm_L', 'Arm_R') for o in J[n].children if o.type == 'CURVE']
    for o in mov: n = next(k for k in K if J[k] == o.parent); m = o.matrix_parent_inverse.copy(); o.parent = K[n].low; o.matrix_parent_inverse = m
    return K
if 'COL' not in F: F['COL'] = bpy.context.scene.collection
KL = limbs()
def bends(t): a, b = act(t-.05), act(t-.08); KL['Arm_R'].bend(a[5]); KL['Arm_L'].bend(a[8]); KL['Leg_L'].bend(b[11], -14.); KL['Leg_R'].bend(b[12], -14.)
def veilpose(t):
    e = .04; a, b = veil(t-e), veil(t+e); d = b-a; ac = veil(t+.12)-2*veil(t)+veil(t-.12); y = degrees(atan2(d[1], d[0]))+90; sd_ = npa((d[1], -d[0], 0)); sd_ = sd_/(np.linalg.norm(sd_)+1e-6); k_ = float(tw(t, (13.3, 0), (13.8, 1))); y0 = degrees(atan2(T0[1850, 1], T0[1850, 0]))+90; y = y*(1-k_)+y0*k_
    A, Aa, Al, Ah = act(t), act(t-.05), act(t-.08), act(t+.06); bank = float(np.clip(A[1]+np.clip(-np.dot(ac, sd_)*5, -10, 10), -27, 27)); tr, _k2 = tremble(t); w1, w2 = tr[0]*1.1, tr[1]*1.1; w1 += CALM(t)*.9*sin(2*pi*(t-24.05)/2.3)      # body first, arms later, legs last, eyes first of all
    y += 180*float(tw(t, (22.9, 0), (24.1, 1))); return (A[0]+1.5*w2, bank, y+A[2]), (Aa[3]+3*w1, Aa[4]+2*w2), (Aa[6]-3*w2, Aa[7]+2*w1), (Al[9]+3*w1, Al[10]-3*w1), Ah[13], Aa[14]
# ---------------------------------------------------------------- light
def clouds():
    nt = S.world.node_tree; bg = nt.nodes['Background']; tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 2.2); no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 2.6; no.inputs['Detail'].default_value = 9; no.inputs['Roughness'].default_value = .58; no.inputs['Distortion'].default_value = .5; cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = .36; cr.color_ramp.elements[0].color = (.045, .065, .095, 1); cr.color_ramp.elements[1].position = .68; cr.color_ramp.elements[1].color = (.62, .74, .88, 1)
    nt.links.new(tc.outputs['Generated'], mp.inputs[0]); nt.links.new(mp.outputs[0], no.inputs['Vector']); nt.links.new(no.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], bg.inputs[0])
def sun(n, d, e, c_, a=3): l = bpy.data.lights.new(n, 'SUN'); l.energy = e; l.color = c_; l.angle = D(a); o = link(n, l); o.rotation_euler = V(d).to_track_quat('-Z', 'Y').to_euler(); return o
world((.30, .38, .48), .42, (.55, .65, .78)); clouds(); cp, ca, ln, rl = cam(START+DUR*.5); vd = unit(ca-cp); sun('Back', unit(npa((-vd[0]*.7, -vd[1]*.7, -.75))), 1.5, (.72, .86, 1.), 8); FLA = sun('Flash', (.3, .4, -.8), 0, (.75, .86, 1.), 2)
c = camera(tuple(cp), tuple(ca), ln, rl); c.data.clip_start = .1; c.data.clip_end = 4000; c.rotation_mode = 'QUATERNION'
LV = [(lamp('VK%d' % i, (0, 0, 0), (0, 1, 0), sz, pw, cl), of) for i, (sz, pw, cl, of) in enumerate(((3, 2600, (.9, .95, 1.), (-9, 5.5, 5.5)), (3, 5200, (.55, .78, 1.), (6, -6, 4)), (3, 4200, (.55, .78, 1.), (6, 6.5, -1))))]
LM = [(lamp('MK%d' % i, (0, 0, 0), (0, 1, 0), sz*DS, pw*DS*DS, cl), of) for i, (sz, pw, cl, of) in enumerate(((.5, 26, (.8, .92, 1.), (-1.35, 1.1, 1.2)), (.6, 105, (.55, .8, 1.), (1.2, -1.2, 1.3)), (.6, 9, (.45, .7, 1.), (-1.1, -1., -1.)))) ]
THR = point('ThroatL', (0, 0, 0), 0, (.18, .50, 1.), 1.5); AL = point('AuraL', (0, 0, 0), 5200, (.22, .50, 1.), 2.2); BEL = point('Belly', (0, 0, 0), 0, (.55, .75, 1.), 6); MOUTH = [o for o in bpy.data.objects if o.name.split('.')[0] in ('Tongue', 'Gullet')]; assert MOUTH; BLK = bpy.data.collections.new('Blockers'); [BLK.objects.link(o) for o in bpy.data.objects if o.type == 'MESH' and o.name.split('.')[0] not in ('Wall', 'River', 'Chunk', 'Arch', 'Boulder', 'Bolt')]
RCV = bpy.data.collections.new('AuraReceivers'); [RCV.objects.link(o) for o in bpy.data.objects if o.type == 'MESH' and o not in VEIL]; AL.light_linking.receiver_collection = RCV; [setattr(M['iron'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'], 'default_value', 5.) if 'Principled BSDF' in M['iron'].node_tree.nodes else None]
for o, _ in LM+LV: o.data.shape = 'DISK'
for o, _ in LV+LM: o.light_linking.blocker_collection = BLK
EYE = next(x for x in M['eye'].node_tree.nodes if x.type == 'BSDF_PRINCIPLED'); W0 = S.world.node_tree.nodes['Background'].inputs[1].default_value
def aim(o, p, at): o.location = V(p); o.rotation_euler = V(npa(at)-npa(p)).to_track_quat('-Z', 'Y').to_euler()
AURA = lambda t: float(tw(t, (0, .75), (1.5, 1.25), (3.2, .8), (3.9, .65), (4.7, 1.35, 'i'), (5.5, .8), (6.4, .7), (6.55, 1.7, 'l'), (7.4, .8), (9.7, 1.1), (11.4, 1.35), (13.4, .7), (13.7, 1.9, 'i'), (14.8, 1.15), (16.4, 1.), (16.6, 1.7, 'l'), (17, 1.3), (18.3, .9), (18.6, 1.9, 'i'), (19.8, 1.1), (20.28, 2.1, 'i'), (21., 1.2), (22.9, 1.), (24.6, .5), (25.7, .45), (26., .9)))
def rigid(t):
    rt_, L, R_a, lg, hd, tws = veilpose(t); cfg.update(T=17.6+t, s=t, pose=dict(L=tuple(L), R=tuple(R_a), legs=(9, 12), head=float(hd), lean=0, twist=(0, 0, float(tws)))); VV.update(cfg)
    J['Leg_L'].rotation_quaternion = Euler((D(lg[0]), D(8), 0)).to_quaternion(); J['Leg_R'].rotation_quaternion = Euler((D(lg[1]), D(-9), 0)).to_quaternion(); R3 = Euler([D(a) for a in rt_]).to_matrix(); VV.rig.rotation_euler = R3.to_euler(); v = veil(t)+tremble(t)[0]*.055; VV.rig.location = V(v)-R3@V((0, 0, 2.9))
    p, at, ln, rl = cam(t+1e-4); q3 = (V(at)-V(p)).to_track_quat('-Z', 'Y')@Quaternion((0, 0, 1), D(rl))
    c.location = V(p); c.rotation_quaternion = q3; c.data.lens = ln; vd = unit(at-p); sd_ = unit(np.cross(vd, (0, 0, 1)) if abs(vd[2]) < .985 else (1, 0, 0)); u_ = np.cross(sd_, vd); h = head(t)
    for o, of in LV: aim(o, v+vd*of[0]+sd_*of[1]+u_*of[2], v)
    for o, of in LM: aim(o, h+(vd*of[0]+sd_*of[1]+u_*of[2])*DS, h)
    for o, p0, vel, t1, w, r0 in CHK:
        d = max(0, t-t1); o.location = V(p0+vel*d+A3((0, 0, -16*d*d))); o.rotation_euler = [r0[i]+w[i]*d for i in range(3)]
    return p
def headset(t, n_, f_, r_, u_):
    HD.matrix_basis = Matrix.Translation(V(n_/DS+f_*.30-u_*.10))@Matrix((V(r_), V(f_), V(u_))).transposed().to_4x4()@Matrix.Scale(.62, 4); JE.matrix_basis = Matrix.Translation(V((0, .05, -.22)))@Matrix.Rotation(D(-(JAW(t)-J0)), 4, 'X')@Matrix.Translation(V((0, -.05, .22)))
MOV = [VV.rig, HD, JE, c]+[x[0] for x in CHK]+[J[x] for x in F['PIV']]
def rkey(o, f): o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler', frame=f)
_k = (R_/'kit.py').read_text(encoding='utf8'); src_ = _k[_k.index('def shoot('):_k.index('# ------------------------------------------------------------ bodies')].replace('1440, 2160', '1080, 1920').replace('r.threads = 13', 'r.threads = 7').replace("bpy.ops.render.render(write_still=True)", "None"); exec(src_, globals()); shoot(bounces=3, transparent=False, z=True)
exec(grab('def gpu()', "q3 = q_("), globals()); gpu(); r = S.render
if os.environ.get('CPU'): S.cycles.device = 'CPU'; S.cycles.denoiser = 'OPENIMAGEDENOISE'; r.threads_mode = 'FIXED'; r.threads = 8      # stills while the graphics card is busy
r = S.render; r.fps = FPS; r.use_motion_blur = True; r.motion_blur_shutter = .32; S.view_layers[0].use_pass_z = True
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'; lo, hi, st = [int(x) for x in os.environ['ANIM'].split(':')]; lst = [int(x) for x in q_('LIST', '').split(',') if x] or list(range(lo, min(hi, round(DUR*FPS)), st))
for f in sorted({g_ for f in lst for g_ in (f-1, f, f+1)}):
    t = START+f/FPS; rigid(t); headset(t, *dragpose(t)); [rkey(o, f) for o in MOV if o is not c]
for f in lst:
    g0 = SG(START+f/FPS+1e-4)
    for e in (-.45, .45):
        p, at, ln, rl = cam(START+(f+e)/FPS, g0); q3 = (V(at)-V(p)).to_track_quat('-Z', 'Y')@Quaternion((0, 0, 1), D(rl))
        if e > 0: q3.make_compatible(q0)
        q0 = q3.copy(); c.location = V(p); c.rotation_quaternion = q3; c.keyframe_insert('location', frame=f+e); c.keyframe_insert('rotation_quaternion', frame=f+e)
r.use_persistent_data = True; from bpy_extras.object_utils import world_to_camera_view as w2c
r.image_settings.file_format = 'OPEN_EXR_MULTILAYER'; r.image_settings.color_depth = '16'; r.image_settings.color_mode = 'RGBA'; S.view_layers[0].use_pass_object_index = True
for o in VEIL+[KL[k].low for k in KL]: o.pass_index = 1
for o in DRAG: o.pass_index = 2
import json
for f in lst:
    r.motion_blur_shutter = .18 if 6.2 < START+f/FPS < 6.8 else .32                      # the kick has to read
    out = OUT+'/%03d' % f
    if os.path.exists(out+'.exr') or os.path.exists(out+'.png'): continue
    a_ = time.time(); t = START+f/FPS; S.frame_set(f); rigid(t); dragpose(t); S.frame_set(f); VV.flutter(dict(cfg, T=17.6+t, s=t)); bends(t); sway(t); fl = flick(t, *FLS); au = AURA(t); AL.location = V(veil(t)-unit(veil(t+.03)-veil(t-.03))*2.5); AL.data.energy = 3000*au*(1+(1-CALM(t))*(.18*sin(t*41)+.12*sin(t*67))); FLA.data.energy = 7*fl; S.world.node_tree.nodes['Background'].inputs[1].default_value = W0*(1+.7*fl); EYE.inputs['Emission Strength'].default_value = 4.5*float(tw(t, (23.2, 1), (23.6, 0), (25.70, 0), (25.78, 1.8, 'l'), (26.2, 1.1))); THR.data.energy = 900*(.55+.45*sin(t*9))*min(1., JAW(t)/30); THR.location = V(npa(HD.matrix_world.translation)+(npa(veil(t))-npa(HD.matrix_world.translation))/np.linalg.norm(npa(veil(t))-npa(HD.matrix_world.translation))*9-npa((0, 0, 3)))
    for o in MOUTH: o.hide_render = JAW(t) < 13
    BEL.location = V(head(t-.25)+A3((0, 0, -30))); BEL.data.energy = 60000*float(tw(t, (1.7, 0), (2.1, 1), (3.1, 1), (3.15, 0)))
    spray(t); splash(t); chains(t)
    for t0, o in BOLT: o.hide_render = not (0 <= t-t0 < .30 and flick(t, t0) > .3)
    bpy.context.view_layer.update(); a, b = w2c(S, c, V(veil(t))), w2c(S, c, V(head(t))); r.filepath = out+'.tmp.exr'; vd = -(c.matrix_world.to_3x3()@V((0, 0, 1))); R3 = c.matrix_world.to_3x3(); e_ = .02; w_ = R3.inverted()@V(-(veil(t+e_)-veil(t-e_))/(2*e_)); fw = npa((w_.x, w_.y))/100; fw = fw+npa((0, .35)); fw = fw/np.linalg.norm(fw)
    json.dump(dict(f=f, t=t, seg=SG(t+1e-4), lens=float(c.data.lens), core=[a.x*2-1, a.y*2-1, a.z], flow=[float(fw[0]), float(fw[1])], aura=au, flash=fl, imp=int(min(abs(t-18.9583), abs(t-22.9583)) < .02), chest=float((V(cam(t+1e-4)[0])-V(veil(t))).normalized()@(VV.rig.matrix_world.to_3x3()@V((0, -1, 0))))), open(out+'.json', 'w')); bpy.ops.render.render(write_still=True); os.replace(out+'.tmp.exr', out+'.exr')
    print('FRAME %s%d %.1fs veil %.2f %.2f z%.0f  head %.2f %.2f z%.0f' % (CS, f, time.time()-a_, a.x, 1-a.y, a.z, b.x, 1-b.y, b.z), flush=True)
