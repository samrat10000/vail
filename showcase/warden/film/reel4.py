# REEL=1: only the transformation, trimmed for a vertical reel of 19.5 seconds. Same action, same clocks, cameras pulled a little wider for the tall picture
REEL = [('9H', 1.7, 1.7), ('9I', .75, 2.45), ('9J', .9, 2.6), ('9K', .6, 6.3), ('9N', .05, 1.75), ('9L', .3, 4.7)]
def tall(c, k): return lambda t: (lambda x: (x[0], x[1], x[2]*k, x[3]))(c(t))
S_ = []
for i, a, d in REEL:
    q = Qs(i); q.setdefault('src', q['d']); q['in'] = a; q['d'] = d; q['say'] = []; q['say0'] = []; q['cuts'] = []; q['fx'] = [(s-a, n) for s, n in q['fx'] if s-a >= -.05 and s-a < d]; q['fx'] = [(max(0, s), n) for s, n in q['fx']]; q['camf'] = tall(q['camf'], {'9L': 1.28, '9N': 1.05}.get(i, .95)); S_.append(q)
SH[:] = S_
# the first second: the god wakes with a blow of light, and the camera falls back from it
q = Qs('9H'); q['in'] = 1.9; q['d'] = 1.5; q['fx'] = [(0, 'chainsgiant'), (.25, 'slam'), (.3, 'burst'), (.5, 'rise')]; c0_, d0_ = q['camf'], q['do']; W0 = 2.15
def f(W, t, u):
    d0_(W, t, u); e = t-W0; y = max(0, e); W.fx['gaura'] = .30 if e < 0 else .80+.9*exp(-y*3); W.fx['flash'] = .30*exp(-y*10)*(e > 0); W.shake = .07*exp(-y*4)*(e > 0); hit(W, t, W0, (0, 1560, 640), 1.5, ICE_, s=75, wave=2.4, floor=-300); W.fx['rays'] = .6+.5*exp(-y*2)*(e > 0)
    if e > 0: [E(W, 'arc', p=(0, 1560, 640), q=(x, 1500, z), k=1.4*exp(-y*1.2), c=ICE_, n=2, s=70, j=60, amp=.16) for x, z in ((-520, 900), (520, 860), (-300, 180), (330, 160))]
q['do'] = f
def cam_(t): p, g, l, r = c0_(t); y = max(0, t-W0); k = ss(t, 1.9, W0+.35); p, g = add(p, (-.45, 0, 0)), add(g, (-.45, 0, 0)); return p, g, l*lp(1.30, .92, k), 3*exp(-y*5)*cos(y*34)*(t > W0)
q['camf'] = cam_
# the fall: the lens holds him large all the way down
q = Qs('9L'); c1_ = q['camf']
def cam_l(t):
    p, g, l, r = c1_(t)
    if t < LT: D = sum((a-b)**2 for a, b in zip(p, g))**.5; l = max(l, min(150., 2.*D))
    return p, g, l, r
q['camf'] = cam_l
