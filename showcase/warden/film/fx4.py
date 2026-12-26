# fx4.py   every shot gets its own light and force, in the world of the shot. Runs after cut4.py. Times are the same clock as in the shot itself.
# Colours tell the story: amber = ordinary people, gold = the link and the tap signal, burning orange = Gravity, sea blue = the water, blue = the first god and Veil.
AMB, GLD, HOT, SEA, ICE_ = (1.15, .42, .07), (1.2, .70, .20), (1.35, .30, .05), (.16, .62, .95), (.10, .34, 1.15)
GRV = (2250, 1900, 540)
def E(W, a, **k): W.fx.setdefault('ev', []).append({'a': a, **{n: (list(v) if isinstance(v, tuple) else v) for n, v in k.items()}})
def hit(W, t, at, p, k=1., c=AMB, s=1., wave=1.2, **q):
    """sparks, a ring on the floor, a wave through the air and a short glow"""
    e = t-at
    if 0 <= e < 1.8: E(W, 'hit', p=p, e=e, k=k, c=c, s=s, **q); E(W, 'flash', p=add(p, (0, 0, .1*s)), k=1.5*k*exp(-e*9), r=.7*s*k**.5, c=c); E(W, 'wave', p=p, r=(.2+7*(1-exp(-e*2.2)))*s, k=wave*k*exp(-e*3.2))
def tapr(W, t, at, p, k=.6, c=GLD, s=1.):
    """the signal: one small ring of gold"""
    e = t-at
    if 0 <= e < 1.4: E(W, 'flash', p=p, k=1.3*k*exp(-e*5), r=.16*s, c=c); E(W, 'wave', p=p, r=(.05+2.2*(1-exp(-e*2.5)))*s, k=1.5*k*exp(-e*3)); E(W, 'hit', p=p, e=e, k=.16*k, c=c, s=.55*s, ring=0, floor=p[2]-2)
def both(W, n, k, r=.16, c=AMB, **q): [E(W, 'crawl', p=W.hand(n, d), r=r, k=k, c=c, n=3, **q) for d in 'rl']
def grav(W, t, k=1.):
    """Gravity bends the picture around itself"""
    if k > .02: E(W, 'lens', p=GRV, r=170, k=.75*k*(1+.12*sin(t*1.7))); E(W, 'crawl', p=GRV, r=210, k=k, c=HOT, s=90, n=5, amp=.16); E(W, 'mote', p=GRV, b=(520, 420, 330), v=(60, -30, 50), k=k, c=HOT, s=110, n=130, tail=.10)
FX4 = {}
def on(*I):
    def d(f): [FX4.setdefault(i, []).append(f) for i in I]; return f
    return d
# ---- 1: what the others have
@on('1A')
def _(W, t):
    z = busy(t); k = .35+.65*ss(t, .2, 1.4); both(W, 'Teen', k); h = (W.hand('Teen', 'r'), W.hand('Teen', 'l')); [E(W, 'arc', p=q, q=(x, y, z+.03), k=1.1*k, c=AMB, n=3, j=.35, s=2.) for q, x, y in ((h[0], 2.6, .3), (h[1], -2.6, -.3), (h[0], 1., -1.), (h[1], -1.2, -1.))]
    hit(W, t, 1.5, (0, 0, .06), .85); E(W, 'mote', p=(0, 0, 1.1), b=(2.2, 2.2, 1.1), v=(0, 0, 1.5), k=.9*k, c=AMB, n=150); E(W, 'flash', p=(0, .1, z-.05), k=.9*k, r=.8, c=AMB)
@on('1B')
def _(W, t): E(W, 'mote', p=(8, 9, 4), b=(7, 7, 3.5), v=(0, 0, .9), k=.8, c=AMB, n=150, s=1.6)
@on('1C')
def _(W, t): o = ss(t, 2.6, 3.2); both(W, 'Teen', .8+.6*o, .18+.05*o); hit(W, t, 1.35, (0, 0, .06), 1.1); hit(W, t, 3.0, (0, 0, .06), .7); E(W, 'mote', p=(0, 0, 1.2), b=(2.4, 2.4, 1.2), v=(0, 0, 1.6), k=1, c=AMB, n=170); h = W.hand('Teen', 'l'); [E(W, 'arc', p=h, q=add(h, (x, y, .1)), k=.8+o, c=AMB, j=.35, n=3, s=2.) for x, y in ((2.6, .3), (-2.4, -.2), (.8, -1.))]; E(W, 'flash', p=add(h, (0, -.1, 0)), k=.6+.5*o, r=.6, c=AMB)
@on('1D')
def _(W, t): E(W, 'mote', p=(0, 0, 1.2), b=(3, 3, 1.3), v=(0, 0, .5), k=.45*(1-ss(t, 1, 5)), c=AMB, n=90)
@on('1E')
def _(W, t): p = lambda q: (.32+min(q, 1.25)*.12, -.55-min(q, 1.25)*.1, .08); tapr(W, t, .5, p(.5), .5, s=.5); tapr(W, t, .95, p(.95), .9, s=.7)
# ---- 2: the link and the signal of two people
@on('2G')
def _(W, t): h = W.hand('Veil', 'r'); E(W, 'flash', p=h, k=.10+.06*sin(t*2), r=.10, c=GLD)
@on('2H')
def _(W, t): tapr(W, t, 2.0, (.12, -.20, 1.2), .8, s=.5); E(W, 'mote', p=(.12, -.2, 1.12), b=(.35, .3, .25), v=(0, 0, .10), k=.5*ss(t, 4, 6), c=GLD, n=40, s=.35)
@on('2J')
def _(W, t):
    d = (5.62, -1.05, 1.15); [tapr(W, t, a, d, .9, s=.6) for a in (1.4, 1.85)]; u = (t-4.2)/1.1
    if 0 < u < 1.9: E(W, 'run', pts=[(5.72, -1.1, 1.5), (5.70, -1.1, .5)], u=min(1, u), k=.9*(1-ss(u, 1, 1.9)), c=GLD, tail=2.5, s=.5); E(W, 'flash', p=(5.70, -1.1, 1.5-min(1, u)), k=.7*(1-ss(u, 1, 1.9)), r=.10, c=GLD)
# ---- 3 and 4: iron, rope, speed
@on('3E')
def _(W, t): hit(W, t, 1.5, (-.6, .1, 1.13), .30, s=.45, floor=.86, ring=0)
@on('4A')
def _(W, t): [E(W, 'spray', p=(x, y, z), v=(x*.35, -1.2, 3.4), k=1.1+.5*sin(t*7+x)*sin(t*3.1+z), c=AMB, s=1.8) for x, y, z in ((-2.15, -1.2, .2), (2.15, -1.2, .2), (-2.15, 1.4, 2.9), (2.15, 1.4, 2.9))]
@on('4B')
def _(W, t): [tapr(W, t, a, add(W.hand(n, 'r'), (0, 0, 0)), .8, s=.55) for a, n in ((1.2, 'Kit'), (1.65, 'Kit'), (3.8, 'Veil'), (4.25, 'Veil'))]
@on('4C')
def _(W, t): [E(W, 'spray', p=W.hand(n, 'r'), v=(.2, -.3, .5), k=.7*exp(-abs(t-a-.5)*3), c=GLD, s=.7) for n, a in (('Veil', 1.4), ('Kit', 5.8))]
@on('4D', '4E')
def _(W, t): E(W, 'mote', p=(1, -17, 3), b=(9, 7, 3.4), v=(0, 0, .35), k=.55, c=SEA, n=170)
@on('4E')
def _(W, t): [tapr(W, t, a, W.hand('Kit', 'r'), .7, s=.6) for a in (1, 1.45, 3.0)]
@on('4F')
def _(W, t): z = .62+.09*max(0, t-1.5)**1.7; p = (1.1, -20.25, z); E(W, 'flash', p=p, k=.35*ss(t, 1.4, 2), r=.09, c=SEA); E(W, 'run', pts=[(1.1, -20.25, .30), (1.1, -20.25, z)], u=1., k=.45*ss(t, 1.6, 2.6), c=SEA, tail=3, s=.25); tapr(W, t, 1.5, (1.1, -20.25, .62), .6, SEA, .5); E(W, 'mote', p=(0, -18, 1.4), b=(3, 3, 1.4), v=(0, 0, .5), k=.8*ss(t, 2, 5), c=SEA, n=110)
# ---- 5: the wrong way
def beasts(W, k, n=7):
    for i in range(n):
        p = W.at('beast%d' % i)
        if p[2] > -1.5 and p[1] > -34: E(W, 'crawl', p=add(p, (0, 0, .4)), r=.75, k=1.3*k, c=SEA, n=4, s=2.); E(W, 'flash', p=add(p, (0, -.3, .7)), k=.35*k, r=.8, c=SEA)
@on('5A')
def _(W, t): p = (0, -14.0, .55); b = .5+.5*sin(t*4)**4; E(W, 'crawl', p=p, r=.9, k=.8+.6*b, c=SEA, n=6, s=2.); E(W, 'flash', p=p, k=.5*b, r=.9, c=SEA); E(W, 'mote', p=(0, -14.5, 1.2), b=(2.6, 1.4, 1.4), v=(0, 0, .7), k=.7, c=SEA, n=100)
@on('5B')
def _(W, t):
    g = ss(t, 0, .5)*(1-ss(t, .7, 1.1)); E(W, 'crawl', p=(0, -14.6, .6), r=1.1, k=1.6*max(g, .3*(t < .6)), c=SEA, n=7, s=2.4); E(W, 'flash', p=(0, -15.4, .8), k=1.3*g, r=1.8, c=SEA); hit(W, t, .6, (0, -14.8, .5), 1.6, SEA, s=1.5, floor=.03); hit(W, t, .6, (0, -14.8, .6), .7, AMB, wave=0, floor=.03, seed=3); beasts(W, .9); E(W, 'mote', p=(0, -20, 1), b=(5, 8, 1.2), v=(0, -8, .3), k=1.4*ss(t, .7, 1.2), c=SEA, n=260, tail=.06, s=2.2)
@on('5C')
def _(W, t): beasts(W, .8); E(W, 'mote', p=(-3, -20, 1), b=(4, 6, 1.2), v=(0, -6, .3), k=.7, c=SEA, n=120, tail=.05)
@on('5D')
def _(W, t):
    z = t*3.2-1; hit(W, t, 1.0, (0, -6, .1), 1.6, SEA, s=2., wave=2.); E(W, 'flash', p=(0, -8, max(1.5, z)), k=.85*ss(t, .8, 2.4)*(.8+.2*sin(t*9)), r=5.5, c=SEA); [E(W, 'arc', p=(x, -8, max(1, z-5)), q=(x*1.6, -8, z+7), k=ss(t, 2, 4), c=SEA, n=2, j=1.5, s=4.) for x in (-3, 0, 3)]; W.shake = max(W.shake, .035*ss(t, .8, 2)); E(W, 'mote', p=(0, -8, 9), b=(10, 9, 9), v=(0, 0, 5), k=1.2, c=SEA, n=420, tail=.05, s=3.2); E(W, 'wave', p=(0, -6, max(1, z)), r=5+3*sin(t*1.4), k=.7); E(W, 'crawl', p=(0, -6, max(1, z)), r=5, k=.9*ss(t, 1.2, 3), c=SEA, s=3, n=6)
@on('5E')
def _(W, t):
    for d, a, b, x, y in (('drone0', .3, 1.69, 1.5, -21), ('drone1', .9, 2.46, 4.2, -19)):
        p = W.at(d); E(W, 'crawl', p=p, r=.35, k=1.2*ss(t, a, a+.3)*(1-ss(t, b+.8, b+2)), c=AMB, n=4); hit(W, t, b, (x, y, .08), .8)
        if a < t < b+1: E(W, 'spray', p=p, v=(.4, -.3, 1.4), k=.9, c=AMB)
    E(W, 'mote', p=(3, -20, 2), b=(5, 4, 2), v=(0, 0, 1.6), k=.8, c=SEA, n=160)
@on('5F')
def _(W, t): k = ss(t, 1.5, 2.2); both(W, 'Tess', 1.1*k, .24); hs = [W.hand('Tess', d) for d in 'rl']; [E(W, 'arc', p=h, q=(h[0]+x, h[1]-.3, h[2]+z), k=k, c=AMB, n=3, j=.5) for h in hs for x, z in ((1.4, 1.6), (-1.6, 1.), (.2, 2.6))]; hit(W, t, 1.65, (6.2, -30.9, .06), 1.1); hit(W, t, 3.4, (6.2, -30.9, .06), .7); E(W, 'mote', p=(6.2, -30.4, 1.3), b=(1.8, 1.4, 1.3), v=(0, 0, 1.5), k=k, c=AMB, n=130); E(W, 'flash', p=(6.2, -30.95, 1.7), k=.4*k, r=.8, c=AMB)
# ---- 6: the rope
RT = (.05, -14.2, .06)
def down(z, x=.05): return [RT, (x, -13.5, -.6), (x, -13.4, z)]
@on('6A')
def _(W, t): hit(W, t, .3, (1, -14.2, .06), 1.); E(W, 'mote', p=(1, -13.6, 0), b=(2.4, 2, 2), v=(0, 0, 2.2), k=.8, c=SEA, n=120)
@on('6B')
def _(W, t): h = W.hand('Veil', 'r'); hit(W, t, 1.3, h, .55, s=.7, floor=.03); E(W, 'spray', p=(0, -14.3, .1), v=(.1, -.8, 1.3), k=1.3*ss(t, 1.3, 1.5)*(1-ss(t, 3.4, 4)), c=AMB)
@on('6C')
def _(W, t): E(W, 'spray', p=RT, v=(.2, -.7, 1.2), k=.8*(.5+.5*sin(t*5)**2)+.5*exp(-abs(t-3)*3), c=AMB, s=.8); E(W, 'mote', p=(0, -14.6, .9), b=(2, 1.6, 1), v=(0, 0, .8), k=.7, c=SEA, n=90)
@on('6D')
def _(W, t):
    for a in (3.6, 4.05):
        e = t-a; tapr(W, t, a, (.05, -13.4, -6.5), .9)
        if 0 < e < 1.3: E(W, 'run', pts=down(-6.5)[::-1]+[W.hand('Veil', 'r')], u=min(1, e/.55), k=1.*(1-ss(e, .6, 1.3)), c=GLD, tail=4)
@on('6E')
def _(W, t):
    h = W.hand('Veil', 'r'); [tapr(W, t, a, h, .7, s=.6) for a in (1.7, 2.15)]; e = t-3.4
    if e > 0: E(W, 'run', pts=[h]+down(-6), u=min(1, e/1.6), k=1.*(1-ss(e, 3, 4.6)), c=GLD, tail=2); E(W, 'flash', p=h, k=.8*ss(e, 0, .5)*(1-ss(e, 2.6, 4.2)), r=.22, c=GLD); E(W, 'mote', p=add(h, (0, 0, .2)), b=(.9, .8, .7), v=(0, 0, .5), k=.9*ss(e, .2, 1)*(1-ss(e, 3, 4.6)), c=GLD, n=90, s=.6)
@on('6F')
def _(W, t): E(W, 'spray', p=RT, v=(.2, -.6, 1.), k=.4*(.5+.5*sin(t*4)**2), c=AMB, s=.7); E(W, 'mote', p=(1, -17, 1.4), b=(4, 3, 1.4), v=(0, 0, .7), k=.6, c=SEA, n=120)
@on('6G')
def _(W, t): E(W, 'spray', p=RT, v=(.2, -.8, 1.4), k=1.1*(.35+.65*sin(t*2.1)**2)*(1-ss(t, 6, 6.6)), c=AMB); both(W, 'Bram', .9*(1-ss(t, 6, 7)), .18); hit(W, t, 7.4, (0, -14.9, .05), .5)
@on('6H')
def _(W, t): E(W, 'mote', p=(.2, -16.5, 1), b=(1.8, 1.6, 1), v=(0, 0, .25), k=.6, c=SEA, n=80)
@on('6I')
def _(W, t): p = (-4.25, -17.1, 1.); e = t-2.02; hit(W, t, 2.02, p, .8, GLD, s=.8, wave=2.2, floor=.05); E(W, 'crawl', p=p, r=.30, k=1.4*exp(-max(0, e)*.7)*(e > 0), c=GLD, n=5, s=.6); E(W, 'arc', p=p, q=(-5, -17, 1.2), k=1.2*exp(-max(0, e)*.8)*(e > 0), c=GLD, n=4, j=.2, s=.7); E(W, 'flash', p=p, k=.5*(e > 0)*exp(-max(0, e)*.5), r=.25, c=GLD)
@on('6J')
def _(W, t): E(W, 'crawl', p=(-4.2, -17.1, 1.), r=.2, k=.7*exp(-t*.4), c=GLD, n=3, s=.6); E(W, 'mote', p=(0, -17.2, 1.2), b=(3.4, 2, 1.2), v=(0, 0, .7), k=.8, c=SEA, n=120)
# ---- 7: the valley of the gods
def air7(W, t, k=.7): E(W, 'mote', p=(0, -9, 3), b=(9, 7, 3.2), v=(.3, 0, .7), k=k, c=SEA, n=190)
@on('7A')
def _(W, t): air7(W, t, ss(t, 3, 7)); W.fx['rays'] = .5+.5*ss(t, 2, 6)
@on('7B', '7P')
def _(W, t): E(W, 'lens', p=GRV, r=150, k=.5); air7(W, t, .8); E(W, 'mote', p=(0, 1500, 500), b=(1500, 700, 420), v=(20, 0, 30), k=.8, c=SEA, n=240, s=140, tail=.06)
@on('7G')
def _(W, t):
    p = (A[0], A[1], 1.1); tapr(W, t, .4, p, 1.2, s=1.4); g = ss(t, 3., 5.2); W.aura(0, core=p, gaura=.55*g, gcore=GC, gblk=150., ggrow=.5+.4*g, dim=.12*g); air7(W, t)
    if t < 3.4: E(W, 'crawl', p=p, r=.5, k=1.2*exp(-abs(t-.8)*1.2), c=GLD, n=5)
def god(W, t, k, d=.1): W.aura(0, core=(0, -10, 2), gaura=k, gcore=GC, gblk=150., ggrow=.8, dim=d); air7(W, t)
@on('7C')
def _(W, t): god(W, t, .45*ss(t, 1.5, 5), .1)
@on('7D')
def _(W, t): god(W, t, .28+.22*max(exp(-abs(t-2.4)*1.2), exp(-abs(t-8.3)*1.2)))
@on('7E')
def _(W, t): air7(W, t, .8)
@on('7F')
def _(W, t):
    e = t-10.4; y = max(0, e); god(W, t, .30+.45*ss(t, 6, 10.2), .14)
    if e > 0: E(W, 'wave', p=(0, 1450, 60), r=60+900*(1-exp(-y*.9)), k=2.*exp(-y*1.1)); E(W, 'hit', p=(0, 1450, 20), e=min(1.79, y*.6), k=1.2, c=ICE_, s=70); W.shake = max(W.shake, .03*exp(-y*3))
# ---- 8: Gravity, and the one thing that holds
AN = (A[0]+.4, A[1], 1.)
def hold8(W, t, k): both(W, 'Veil', k, .2, GLD); [E(W, 'arc', p=W.hand('Veil', d), q=AN, k=k, c=GLD, n=3, j=.15) for d in 'rl']; E(W, 'flash', p=AN, k=.35*k, r=.45, c=GLD); E(W, 'mote', p=(-3.6, -17, 1), b=(2.2, 2, 1.1), v=(0, 0, .5), k=.9*k, c=GLD, n=120)
def side8(W, t, k=1.): E(W, 'mote', p=(1, -18, 1.6), b=(8, 5, 1.8), v=(9, 1, .4), k=k, c=SEA, n=230, tail=.055)
@on('8A')
def _(W, t): grav(W, t, ss(t, 2.6, 7)); air7(W, t, .8); W.fx['rays'] = .8
@on('8B')
def _(W, t): grav(W, t, 1); side8(W, t); hit(W, t, 3.6, (10.6, -16.4, .5), .6, floor=.03)
@on('8C')
def _(W, t): side8(W, t, 1.2); p = (-4.28, -17.05, 1.); E(W, 'crawl', p=p, r=.22, k=.7, c=GLD, n=3, s=.6); E(W, 'flash', p=p, k=.4+.1*sin(t*3), r=.22, c=GLD); tapr(W, t, 2, p, 1.1)
@on('8D')
def _(W, t): e = t-5.2; side8(W, t, 1.1*(1-ss(t, 5, 5.6))); hit(W, t, 5.2, (VX, VY, .05), 1.3, GLD, wave=1.8); hold8(W, t, .25+1.*ss(t, 4.6, 5.4))
@on('8E', '8F', '8I')
def _(W, t): hold8(W, t, .75); side8(W, t, .35)
@on('8G')
def _(W, t): hold8(W, t, .9); grav(W, t, 1); E(W, 'mote', p=(DB[0], DB[1], 9), b=(6, 6, 8), v=(0, 0, 2.6), k=1, c=HOT, n=210, tail=.05, s=1.5)
@on('8H')
def _(W, t): hold8(W, t, .9); W.aura(0, core=(0, -10, 2), gaura=.5*ss(t, .4, 2.6), gcore=GC, gblk=150., dim=.12); hit(W, t, 3.4, (0, 700, 330), 1.4, GLD, s=45, floor=-300)
@on('8J')
def _(W, t): hold8(W, t, 1.2*(1-ss(t, 2.25, 2.45))); hit(W, t, 2.35, (DB[0], DB[1], .1), 1.5, GLD, wave=2)
# ---- 9 and 11: Veil has his own aura. Gravity bends the sky behind him
@on('9M')
def _(W, t): c = CH_star(W); W.aura(.42, core=c, coreP=.35, low=2.4, calm=-.2, emb=.5, bolts=.18, boltR=1.6)
@on('11A')
def _(W, t): grav(W, t, .4+.8*ss(t, .2, 2.4)); air7(W, t); W.fx['rays'] = .8
@on('11B')
def _(W, t):
    p = add(cabp(t)[0], (0, 0, 2.9)); hit(W, t, 1.0, p, 1.2, floor=0.); side8(W, t, .6)
    if .6 < t < 3: E(W, 'spray', p=p, v=(-1, -1.4, 2.5), k=1.4, c=AMB)
@on('11C', '11E', '11G', '11H', '11I', '11J', '11L', '11M')
def _(W, t): grav(W, t, .8)
@on('11O')
def _(W, t): grav(W, t, 1.1*(1-ss(t, 1.4, 1.7))); hit(W, t, 1.5, GRV, 1.8, HOT, s=95, wave=3, floor=-300); W.fx.update(bolts=1.2, boltR=2.6, boltUp=1, emb=.8, rays=.6)
@on('11L')
def _(W, t): W.fx.update(bolts=.4+.7*ss(t, .6, 1.4), boltR=2.4, boltUp=1, emb=.7, rays=.5)
@on('11E')
def _(W, t): W.fx.update(bolts=.3+1.2*exp(-abs(t-1.7)*3), boltR=2.4, boltUp=1, rays=.4); hit(W, t, 1.7, add(hold_(t)[0], (-1.8, -.6, 1.2)), 1.2, ICE_, wave=2, floor=-60)
@on('11F')
def _(W, t): hit(W, t, 2.9, (9.4, -20.8, .06), 1., ICE_); W.fx.update(emb=.4, rays=.4)
@on('11K')
def _(W, t): c = CH_star(W); [tapr(W, t, a, add(TOP, (0, 0, .5)), 1.2, GLD, 2) for a in (1.5, 1.95)]; g = ss(t, 2.4, 4.6); W.aura(.15+.75*g, core=c, coreP=.2+.6*g, low=2.4, calm=-.1, emb=.8*g, bolts=.6*g, boltR=2, rays=.3*g)
@on('11T', '9C')
def _(W, t): pass
@on('11T')
def _(W, t): [tapr(W, t, a, W.hand('Kit', 'r'), 1.1, GLD, 1.2) for a in (.2, .65)]
@on('11N')
def _(W, t): [both(W, n, .7, .2) for n in ('Kit', 'Bram', 'Tess')]; E(W, 'mote', p=(2, -17.4, 1.2), b=(2.6, 1.6, 1.3), v=(0, 0, 1.6), k=1, c=AMB, n=150)
@on('11P')
def _(W, t): c = CH_star(W); W.aura(.40*(1-.6*ss(t, 3, 7)), core=c, coreP=.35, low=2.2, calm=-.2, emb=.6, rays=.25); E(W, 'mote', p=(1, -16, 3), b=(5, 4, 3), v=(0, 0, -2.4), k=.8*(1-ss(t, 1, 4)), c=SEA, n=170)
@on('11R')
def _(W, t): c = CH_star(W); W.aura(.35, core=c, coreP=.35+.5*max(exp(-abs(t-1.2)*6), exp(-abs(t-1.65)*6)), low=2., calm=-.2, emb=.4); [tapr(W, t, a, c, 1.1, GLD, 1.4) for a in (1.2, 1.65)]
# ---- 10: a hall that breathes. No lightning here, only space that is wrong
def hall(W, t, x, k, at=()): E(W, 'lens', p=(x, -1, 1.15), r=1.1, k=k*(1+.35*sin(t*1.9))); [E(W, 'wave', p=(x, -1, 1.15), r=.2+3.4*(1-exp(-(t-a)*1.4)), k=1.8*exp(-(t-a)*1.8)) for a in at if t > a]
@on('10B')
def _(W, t): hall(W, t, 2.65+LEN(t), .30*ss(t, 1.8, 3), (2.2, 4.))
@on('10C')
def _(W, t): hall(W, t, 14, .55*ss(t, .6, 3), (.4,))
@on('10F')
def _(W, t): hall(W, t, rx(t)-7, .4)
@on('10G')
def _(W, t): hall(W, t, 36, .3*ss(t, 1.5, 4), (1.2,))
@on('10H')
def _(W, t): E(W, 'lens', p=(38, -1, 1.2), r=1.4, k=.4*ss(t, 1.2, 2.6))
@on('10D')
def _(W, t):
    [tapr(W, t, a, W.hand('Mira', 'r'), .8, GLD, .7) for a in (1.6, 2.05)]; u = (t-3.8)/2.; hall(W, t, 41, .3*ss(t, 3.6, 4.4), (3.8, 4.5, 5.2))
    if 0 < u < 1.6: E(W, 'run', pts=[(36, -.72, 1.2), (47, -.72, 1.2)], u=min(1, u), k=.9*(1-ss(u, 1, 1.6)), c=GLD, tail=3, s=.5)
@on('10I')
def _(W, t): x = 2.65+dz(t); g = ss(t, 3, 4.6); hall(W, t, x, .35*(1-g), (.4, 2.4)); E(W, 'mote', p=(x-1, -1, 1.2), b=(1.8, .5, .9), v=(-1.6, 0, .1), k=1.2*g, c=ICE_, n=190, s=.7, tail=.05); E(W, 'flash', p=(x+.4, -1, 1.2), k=.5*g*(1-ss(t, 5, 7)), r=1.1, c=ICE_); W.fx['rays'] = .9*g
# ---- put them on the shots. Every other shot still gets the light beams
def wrap4(q, L):
    d0 = q['do']
    def do(W, t, u):
        if d0: d0(W, t, u)
        W.fx.setdefault('rays', RAY.get(q['sets'][-1], .3))
        for g in L: g(W, t)
        if W.stones and not REEL_: [hit(W, e, 0, p, .16+.22*s, AMB if q['id'] != '8J' else GLD, s=.8+.35*s, wave=.7, seed=int(p[0]*50) % 97) for e, p, s in sorted(W.stones, key=lambda x: -x[2])[:5]]
    q['do'] = do; q['aura'] = 1
RAY = {'kitchen': .30, 'van': .30, 'stadium': .55, 'entrance': .40, 'lift': .55, 'deep': .55, 'prison': .55}; REEL_ = bool(_o.environ.get('REEL'))
for q in SH:
    if q['id'] != '10E': wrap4(q, FX4.get(q['id'], []))
