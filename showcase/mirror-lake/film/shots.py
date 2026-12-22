"""MIRROR LAKE in motion. For a shot n and a time t (seconds inside the shot) every function here returns a pose, a camera or an effect.
The still of a shot is its frame at 'key'. K = Kitsune, D = his reflection double.
Pose: pos (x, y), yaw, pitch, lift (or z), joint eulers in degrees T H AL AR LL LR, el (elbow L, R), kn (knee L, R).
Rest faces -Y; yaw 90 faces +X (his walking direction). Arm X negative = forward. D 'below' = upside down under the ice (the reflection).
The reflection holds the cleaver in its LEFT hand: a mirror image is left-handed, the first thing wrong with it."""
from math import sin, cos, pi
HOLE = (6.4, 0., 2.5)
LAG = .35                                   # the reflection is this far behind him in time
FPS = 24


def ease(u, k='io'):
    u = min(1., max(0., u))
    return dict(io=u*u*(3-2*u), hit=u**2.4, out=1-(1-u)**3, lin=u, snap=1-(1-u)**3*cos(u*5.2))[k]


def mix(a, b, u):
    o = {}
    for k in set(a) | set(b):
        x, y = a.get(k, 0. if k in ('lift', 'pitch', 'bank') else None), b.get(k, 0. if k in ('lift', 'pitch', 'bank') else None)
        if x is None or y is None or isinstance(x, str): o[k] = y if (u > .5 and y is not None) or x is None else x
        elif isinstance(x, (tuple, list)): o[k] = tuple(p+(q-p)*u for p, q in zip(x, y))
        else: o[k] = x+(y-x)*u
    return o


def keys(t, K):
    """K: [(time, pose, ease into this key)]"""
    if t <= K[0][0]: return dict(K[0][1])
    for (a, x, *_), (b, y, *e) in zip(K, K[1:]):
        if t <= b: return mix(x, y, ease((t-a)/(b-a), e[0] if e else 'io'))
    return dict(K[-1][1])


def walk(t, x0, v=3.6, f=.86, amp=24, y=0., yaw=90, **extra):
    """a slow, heavy walk along +X. knees fold on the swinging leg."""
    ph = 2*pi*f*t; s, c = sin(ph), cos(ph)
    p = dict(pos=(x0+v*t, y), yaw=yaw, LL=(-amp*s, 0, -3), LR=(amp*s, 0, 3), kn=(38*max(0, c)**1.4+4, 38*max(0, -c)**1.4+4),
             AL=(amp*.55*s, 0, 5), AR=(-amp*.55*s, 0, -5), el=(14+10*max(0, -s), 14+10*max(0, s)), T=(5, 0, 2*s), H=(3, 0, -2*s))
    p.update(extra); return p


STAND = dict(LL=(-3, 0, -3), LR=(3, 0, 3), kn=(4, 4), AL=(2, 0, 6), AR=(-2, 0, -6), el=(10, 10), T=(4, 0, 0), H=(2, 0, 0))
GUARD = dict(LL=(-22, 0, -6), LR=(24, 0, 6), kn=(30, 18), AL=(-28, 0, 10), AR=(-52, 0, -14), el=(40, 30), T=(8, 0, 0), H=(4, 0, 0))
GUARD_D = dict(LL=(-22, 0, 6), LR=(24, 0, -6), kn=(30, 18), AR=(-28, 0, -10), AL=(-52, 0, 14), el=(30, 40), T=(8, 0, 0), H=(4, 0, 0))
def m(a, **k): return dict(a, **k)
def below(p): return dict(p, mode='below')


def cam_orbit(c, r, h, a0, a1, lens, n=7, dur=3., look_h=None, dx=0.):
    from math import radians
    out = []
    for i in range(n):
        u = i/(n-1); a = radians(a0+(a1-a0)*u)
        x = c[0]+dx*ease(u); out.append((dur*u, (x+r*cos(a), c[1]+r*sin(a), h), (x, c[1], look_h or c[2]), lens, 0))
    return out


hx = HOLE[0]
# ------------------------------------------------------------------ shot 1 and 10 share the loop frame
LOOP_CAM = ((hx+7.4, -9.8, 1.5), (hx-1.5, 0, -.2), 29, 0)
D_WAIT = dict(STAND, pos=(hx-1.2, 0), yaw=90, H=(-12, 0, -30), mode='below')


def s1_K(t): return walk(t, hx-14.6, v=5.3, f=1.15)          # out of frame at 0:00, so the last frame and the first are the same
def s1_D(t):
    p = dict(D_WAIT)
    p['H'] = keys(t, [(0, dict(H=(-12, 0, -30))), (.7, dict(H=(-12, 0, -30))), (1.6, dict(H=(-24, 0, 26)), 'io')])['H']   # it turns to watch him come
    return p


def s2_K(t): return walk(t, -18.)
def s2_D(t): return below(walk(t-LAG, -18.))


def s3_K(t): return walk(t, -7.0)
def s3_D(t): return below(walk(t-LAG, -7.0))


S4_STOP = dict(STAND, pos=(3.0, 0), yaw=90)
def s4_K(t):
    w = walk(t, .3); u = ease((t-.15)/.75, 'out'); p = mix(w, S4_STOP, u)
    if t > 1.0: p['H'] = keys(t, [(1.0, dict(H=(2, 0, 0))), (1.5, dict(H=(36, 0, 0)))])['H']; p['T'] = (4+3*ease((t-1)/.5), 0, 0)
    return p
def s4_D(t):
    w = walk(t-LAG, .3); u = ease((t-.15-LAG*1.6)/.75, 'out'); p = mix(w, S4_STOP, u)
    p = mix(p, dict(p, H=(-30, 0, 8), T=(-6, 0, 0)), ease((t-1.1)/.4))
    p = mix(p, dict(p, AL=(150, 0, 24), el=(70, 10)), ease((t-1.35)/.45))         # reaches back for its cleaver
    return below(p)


def s5_K(t):
    return keys(t, [(0, m(STAND, pos=(3.0, 0), yaw=90, H=(36, 0, 0))), (.42, m(STAND, pos=(3.0, 0), yaw=90, H=(36, 0, 0), T=(8, 0, 0))),
                    (.55, m(STAND, pos=(2.6, 0), yaw=90, H=(-10, 0, 0), T=(-6, 0, 0), kn=(50, 40), AL=(-30, 0, 40), AR=(-20, 0, -40)), 'hit'),
                    (.85, dict(pos=(1.2, 0), yaw=90, lift=2.4, pitch=-12, T=(-10, 0, 0), H=(20, 0, 0), AL=(-40, 0, 60), AR=(-30, 0, -60), el=(30, 30), LL=(-60, 0, -8), LR=(-26, 0, 8), kn=(80, 60)), 'out'),
                    (1.15, dict(pos=(.2, 0), yaw=90, lift=0, T=(26, 0, 0), H=(4, 0, 0), AL=(-30, 0, 30), AR=(-20, 0, -30), el=(40, 40), LL=(-50, 0, -8), LR=(30, 0, 8), kn=(90, 40)), 'hit'),
                    (1.6, m(GUARD, pos=(.2, 0), yaw=90, AR=(150, 0, -20), el=(40, 80)), 'io'), (2.0, m(GUARD, pos=(.2, 0), yaw=90, AR=(160, 0, -20), el=(40, 90)))])
def s5_D(t):
    if t < .22: return dict(s4_D(2.0), mode='below')
    return keys(t, [(.22, dict(pos=(hx-.8, -1.3), yaw=-90, z=-14.5, AL=(-178, 0, 0), AR=(30, 0, 0), H=(-30, 0, 0), el=(0, 10), mode='up')),
                    (.32, dict(pos=(hx-.8, -1.3), yaw=-90, z=-12.6, AL=(-178, 0, 0), AR=(30, 0, 0), H=(-30, 0, 0), el=(0, 10), mode='up'), 'io'),
                    (.42, dict(pos=(hx-.8, -1.3), yaw=-90, z=-9.2, AL=(-178, 0, 0), AR=(30, 0, 0), H=(-30, 0, 0), el=(0, 10), mode='up'), 'hit'),
                    (1.2, dict(pos=(hx-.8, -1.3), yaw=-90, z=-9.0, AL=(-176, 0, 0), AR=(20, 0, 0), H=(-26, 0, 0), el=(0, 10), mode='up')),
                    (2.0, dict(pos=(hx-.8, -1.3), yaw=-90, z=-9.6, AL=(-170, 0, 0), AR=(10, 0, 0), H=(-20, 0, 0), el=(10, 10), mode='up'))])


def s6_K(t): return keys(t, [(0, m(GUARD, pos=(-3.0, -1.2), yaw=78)), (.9, m(GUARD, pos=(-3.6, -1.4), yaw=78, T=(14, 0, 0)), 'io'), (2.0, m(GUARD, pos=(-3.5, -1.4), yaw=80, T=(10, 0, 0)))])
def s6_D(t):
    return keys(t, [(0, dict(pos=(hx, 0), yaw=-96, z=-8.4, T=(10, 0, 0), H=(-30, 0, 0), AL=(-150, 0, 8), AR=(-120, 0, -24), el=(20, 20), mode='up')),
                    (.9, dict(pos=(hx, 0), yaw=-96, z=-4.6, T=(26, 0, 0), H=(-24, 0, 6), AL=(-110, 0, 8), AR=(-80, 0, -24), el=(30, 50), LL=(-30, 0, 0), LR=(20, 0, 0), kn=(40, 20), mode='up'), 'out'),
                    (1.5, dict(pos=(hx-.2, 0), yaw=-96, z=-2.8, T=(22, 0, 0), H=(-18, 0, 6), AL=(-100, 0, 8), AR=(-70, 0, -24), el=(30, 60), LL=(-40, 0, 0), LR=(20, 0, 0), kn=(70, 20), mode='up'), 'io'),
                    (2.0, dict(pos=(hx-.4, 0), yaw=-96, z=-2.2, T=(18, 0, 0), H=(-14, 0, 6), AL=(-96, 0, 8), AR=(-64, 0, -24), el=(30, 60), LL=(-50, 0, 0), LR=(20, 0, 0), kn=(80, 20), mode='up'))])


def s7_K(t):
    return keys(t, [(0, m(GUARD, pos=(-3.0, 0), yaw=90)), (.6, m(GUARD, pos=(-2.7, 0), yaw=90)),
                    (.86, m(GUARD, pos=(-2.35, 0), yaw=90, AR=(-48, 0, -4), AL=(-10, 0, 30), T=(14, 0, -6), LL=(-34, 0, -6), LR=(30, 0, 6), el=(30, 10)), 'hit'),
                    (1.3, m(GUARD, pos=(-2.8, 0), yaw=90, AR=(-40, 0, -10), el=(30, 30)), 'out'),
                    (1.75, m(GUARD, pos=(-2.3, 0), yaw=90, AR=(-160, 0, -10), el=(30, 60), T=(-4, 0, 0)), 'io'),
                    (2.05, m(GUARD, pos=(-1.95, 0), yaw=90, AR=(-48, 0, -4), AL=(-10, 0, 30), T=(16, 0, -6), LL=(-36, 0, -6), LR=(32, 0, 6), el=(30, 10)), 'hit'),
                    (2.6, m(GUARD, pos=(-1.6, 0), yaw=90, AR=(-60, 0, -10), T=(18, 0, 0), el=(30, 20)), 'out'), (3.0, m(GUARD, pos=(-1.5, 0), yaw=90, AR=(-62, 0, -10), el=(30, 20)))])
def s7_D(t):
    return keys(t, [(0, m(GUARD_D, pos=(4.4, 0), yaw=-90, mode='up')), (.55, m(GUARD_D, pos=(3.4, 0), yaw=-90, AL=(-165, 0, 10), el=(70, 30), T=(-4, 0, 0), mode='up'), 'io'),
                    (.86, m(GUARD_D, pos=(2.35, 0), yaw=-90, AL=(-48, 0, 4), AR=(-10, 0, -30), T=(14, 0, 6), LL=(-34, 0, 6), LR=(30, 0, -6), el=(10, 30), mode='up'), 'hit'),
                    (1.3, m(GUARD_D, pos=(2.8, 0), yaw=-90, AL=(-40, 0, 10), el=(30, 30), mode='up'), 'out'),
                    (1.75, m(GUARD_D, pos=(2.7, 0), yaw=-90, AL=(-60, 0, 10), el=(40, 30), mode='up')),
                    (2.05, m(GUARD_D, pos=(2.6, 0), yaw=-90, AL=(-48, 0, 4), AR=(-10, 0, -30), T=(4, 0, 6), el=(20, 30), mode='up'), 'hit'),
                    (2.6, m(GUARD_D, pos=(3.7, 0), yaw=-90, AL=(-30, 0, 10), T=(-10, 0, 0), H=(-10, 0, 0), el=(30, 30), mode='up'), 'out'), (3.0, m(GUARD_D, pos=(3.9, 0), yaw=-90, mode='up'))])


# ------------------------------------------------------------------ the fight grows: shove, chase, the moon
def s8b_K(t):
    hit = m(GUARD, yaw=90, AR=(-48, 0, -4), AL=(-10, 0, 30), T=(14, 0, -6), LL=(-34, 0, -6), LR=(30, 0, 6), el=(30, 10))
    return keys(t, [(0, m(GUARD, pos=(-2.6, 0), yaw=90)), (.5, m(hit, pos=(-2.35, 0)), 'hit'),
                    (1.0, m(hit, pos=(-5.6, 0), T=(24, 0, -6), LL=(-44, 0, -6), LR=(40, 0, 6), kn=(70, 30)), 'out'),
                    (1.7, m(hit, pos=(-8.0, 0), T=(28, 0, -6), LL=(-46, 0, -6), LR=(44, 0, 6), kn=(80, 30)), 'out'),
                    (2.4, m(GUARD, pos=(-8.2, 0), yaw=90, T=(20, 0, 0), kn=(60, 30)))])
def s8b_D(t):
    hit = m(GUARD_D, yaw=-90, AL=(-48, 0, 4), AR=(-10, 0, -30), T=(14, 0, 6), LL=(-34, 0, 6), LR=(30, 0, -6), el=(10, 30), mode='up')
    return keys(t, [(0, m(GUARD_D, pos=(4.4, 0), yaw=-90, mode='up')), (.3, m(GUARD_D, pos=(3.2, 0), yaw=-90, lift=2.2, AL=(-175, 0, 10), el=(80, 30), LL=(-50, 0, 6), LR=(-10, 0, -6), kn=(80, 60), T=(-8, 0, 0), mode='up'), 'out'),
                    (.5, m(hit, pos=(2.75, 0)), 'hit'), (1.0, m(hit, pos=(-.35, 0), T=(12, 0, 6)), 'out'), (1.7, m(hit, pos=(-2.7, 0), T=(12, 0, 6)), 'out'), (2.4, m(GUARD_D, pos=(-3.4, 0), yaw=-90, mode='up'))])


CHASE_V = 7.0
def chase_x(t): return 9.0 + CHASE_V*t
def s9b_K(t): return walk(t, 9.0, v=CHASE_V, f=1.55, amp=40, T=(22, 0, 0), H=(-14, 0, 0), AR=(-60, 0, -10), el=(60, 40))
def s9b_D(t):
    bob = -9.2 - 2.6*(.5-.5*cos(2*pi*t/.55))            # the blade punches up every .55 s
    return dict(pos=(chase_x(t)-2.6, -1.4), yaw=-90, z=bob, AL=(-178, 0, 0), AR=(20, 0, 0), H=(-30, 0, 0), el=(0, 10), T=(-10, 0, 0), mode='up')


def s10b(t, side):
    s_ = 1 if side == 'K' else -1
    hitK = dict(yaw=90, AR=(-48, 0, -4), AL=(-20, 0, 40), T=(10, 0, -6), LL=(-60, 0, -6), LR=(10, 0, 6), kn=(90, 100), el=(30, 30))
    hitD = dict(yaw=-90, AL=(-48, 0, 4), AR=(-20, 0, -40), T=(10, 0, 6), LL=(-60, 0, 6), LR=(10, 0, -6), kn=(90, 100), el=(30, 30), mode='up')
    h = hitK if side == 'K' else hitD; x = -2.35*s_
    # the leap never stops: straight up into the hit, then a rebound that keeps drifting apart and tumbling
    p = keys(t, [(0, dict(h, pos=(x*2.2, 0), lift=1.0, AR=(-170, 0, -4) if side == 'K' else h['AR'], AL=(-170, 0, 4) if side == 'D' else h['AL'])),
                 (.6, dict(h, pos=(x*1.3, 0), lift=10.5, AR=(-170, 0, -4) if side == 'K' else h['AR'], AL=(-170, 0, 4) if side == 'D' else h['AL'], el=(60, 60)), 'lin'),
                 (.9, dict(h, pos=(x, 0), lift=12.0), 'out'), (1.25, dict(h, pos=(x*1.12, 0), lift=12.35, T=(-6, 0, 0)), 'out'),
                 (2.4, dict(h, pos=(x*1.6, 0), lift=3.0, T=(-10, 0, 0), kn=(60, 40)), 'hit')])
    if t > .9:
        d = t-.9; px, py = p['pos']; p['pos'] = (px+x*.10*d, py)
        p['pitch'] = p.get('pitch', 0.)-16*d; p['T'] = (p['T'][0]-5*d, p['T'][1], p['T'][2]+4*d*s_)
        p['LL'] = (p['LL'][0]+14*d, p['LL'][1], p['LL'][2]); p['kn'] = (p['kn'][0]-10*d, p['kn'][1]+8*d)
    return p
def s10b_K(t): return s10b(t, 'K')
def s10b_D(t): return s10b(t, 'D')


def s8_K(t):
    return keys(t, [(0, dict(pos=(-6.2, 0), yaw=90, AL=(-160, 0, 4), el=(50, 30), AR=(30, 0, -30), T=(10, 0, 0), LL=(-30, 0, -6), LR=(30, 0, 6), kn=(20, 50))),
                    (.45, dict(pos=(-4.6, 0), yaw=90, lift=2.0, AL=(-178, 0, 4), el=(80, 30), AR=(30, 0, -40), T=(-8, 0, 0), H=(-6, 0, 0), LL=(-50, 0, -6), LR=(-10, 0, 6), kn=(80, 90)), 'out'),
                    (.80, dict(pos=(-3.3, 0), yaw=90, lift=1.3, AL=(-80, 0, 6), el=(10, 30), AR=(40, 0, -40), T=(20, 0, 0), H=(10, 0, 0), LL=(-56, 0, -6), LR=(20, 0, 6), kn=(70, 50)), 'io'),
                    (.95, dict(pos=(-2.6, 0), yaw=90, AL=(-22, 0, 4), el=(4, 30), AR=(46, 0, -40), T=(34, 0, 0), H=(16, 0, 0), LL=(-62, 0, -8), LR=(40, 0, 8), kn=(80, 30)), 'hit'),
                    (1.6, dict(pos=(-2.6, 0), yaw=90, AL=(-20, 0, 4), el=(6, 30), AR=(40, 0, -40), T=(30, 0, 0), H=(4, 0, 0), LL=(-60, 0, -8), LR=(40, 0, 8), kn=(84, 30))),
                    (2.4, dict(pos=(-2.6, 0), yaw=90, AL=(-30, 0, 4), el=(16, 30), AR=(30, 0, -30), T=(18, 0, 0), H=(-4, 0, 0), LL=(-50, 0, -8), LR=(36, 0, 8), kn=(70, 30)))])
def s8_D(t):
    return keys(t, [(0, m(GUARD_D, pos=(3.6, .3), yaw=-90, mode='up')), (.95, m(GUARD_D, pos=(3.8, .3), yaw=-90, H=(-10, 0, 0), mode='up')),
                    (1.25, dict(pos=(4.6, .3), yaw=-90, pitch=-20, lift=1.8, T=(-16, 0, 0), H=(-30, 0, 0), AL=(-130, 0, 40), AR=(-70, 0, -60), el=(40, 40), LL=(-46, 0, 0), LR=(20, 0, 0), kn=(40, 60), mode='up'), 'out'),
                    (1.7, dict(pos=(5.6, .3), yaw=-90, pitch=-38, lift=2.4, T=(-20, 0, 0), H=(-34, 0, 0), AL=(-150, 0, 50), AR=(-90, 0, -60), el=(30, 30), LL=(-40, 0, 0), LR=(30, 0, 0), kn=(30, 70), mode='up'), 'out'),
                    (2.1, dict(pos=(6.3, .2), yaw=-90, pitch=-50, lift=-.5, T=(-20, 0, 0), H=(-30, 0, 0), AL=(-160, 0, 50), AR=(-100, 0, -60), el=(30, 30), LL=(-30, 0, 0), LR=(30, 0, 0), kn=(30, 70), mode='up'), 'hit'),
                    (2.4, dict(pos=(6.5, .2), yaw=-90, pitch=-56, lift=-4.5, T=(-20, 0, 0), H=(-30, 0, 0), AL=(-170, 0, 50), AR=(-110, 0, -60), el=(30, 30), LL=(-30, 0, 0), LR=(30, 0, 0), kn=(30, 70), mode='up'))])


def s9_K(t):
    base = dict(pos=(4.0, 0), yaw=90, T=(46, 0, 0), H=(30, 0, 0), AL=(-62, 0, 10), AR=(-58, 0, -10), el=(20, 20), LL=(-58, 0, -6), LR=(38, 0, 6), kn=(60, 30))
    return keys(t, [(0, m(base, T=(30, 0, 0), AL=(-80, 0, 10), AR=(-76, 0, -10))), (.5, base, 'io'), (1.4, m(base, T=(56, 0, 0), AL=(-48, 0, 10), AR=(-44, 0, -10), el=(10, 10)), 'io'), (2.0, m(base, T=(40, 0, 0), H=(40, 0, 0), AL=(-30, 0, 10), AR=(-30, 0, -10)))])
def s9_D(t):
    b = dict(pos=(hx+.2, 0), yaw=-90, T=(-14, 0, 0), H=(-40, 0, 0), AL=(-172, 0, -6), AR=(-30, 0, 20), el=(20, 30), mode='up')
    return keys(t, [(0, m(b, z=-4.2)), (.45, m(b, z=-3.6, AL=(-176, 0, -10)), 'out'), (1.2, m(b, z=-6.4, H=(-50, 0, 0)), 'io'), (1.7, m(b, z=-9.6, AL=(-178, 0, 0)), 'hit'), (2.0, m(b, z=-11.0))])


def s10_K(t): return None
def s10_D(t):
    p = dict(D_WAIT); p['H'] = keys(t, [(0, dict(H=(-24, 0, 26))), (.4, dict(H=(-24, 0, 26))), (1.4, dict(H=(-12, 0, -30)), 'io')])['H']; return p


S = {
 1: dict(name='under-the-ice', t0=0.0, dur=2.0, key=1.9, scar=True, K=s1_K, D=s1_D,
         note='Ice level. His reflection stands alone under the ice and looks up at us. He walks in over it; it does not move with him.',
         cam=[(0, *LOOP_CAM), (2.0, (hx+7.0, -9.8, 1.55), (hx-2.0, 0, .1), 29, 0)]),
 2: dict(name='the-lake', t0=2.0, dur=3.0, key=1.6, K=s2_K, D=s2_D,
         note='Long take, wide. One small figure crosses a black mirror lake under the moon. The reflection walks under him, a beat late.',
         cam=[(0, (-10, -62, 3.6), (-16, 0, 7.5), 24, 0), (3.0, (-6, -52, 3.0), (-9, 0, 6.6), 24, 0)]),
 3: dict(name='a-beat-late', t0=5.0, dur=2.0, key=1.05, focus=11.6, K=s3_K, D=s3_D,
         note='Boots at ice level, tracking beside him. His boot lands; the reflected boot is still in the air.',
         cam=[(0, (2.6, -7.2, 1.9), (-6.6, 0, -.1), 44, 0), (2.0, (9.4, -6.6, 1.7), (.3, 0, -.1), 44, 0)]),
 4: dict(name='he-stops', t0=7.0, dur=2.0, key=1.75, K=s4_K, D=s4_D,
         note='He stops and looks down. The reflection stops late, looks up at him and reaches back for its cleaver.',
         cam=[(0, (18.0, -6.4, 2.3), (3.0, 0, .6), 28, 0), (2.0, (16.0, -5.6, 2.1), (3.2, 0, .4), 28, 0)]),
 5: dict(name='crack', t0=9.0, dur=2.0, key=.62, K=s5_K, D=s5_D, dsword='Arm_L', dsdir=(0, 0, -1),
         fx=[dict(kind='burst', at='dblade', t=.42)],
         note='The reflection drops away. A cleaver point punches up through the ice. A star of cracks runs out; he springs back and reaches for his own.',
         cam=[(0, (-4.0, -15.5, 2.6), (2.4, 0, 3.8), 24, 0), (2.0, (-5.2, -16.5, 2.4), (1.6, 0, 3.8), 24, 0)]),
 6: dict(name='it-climbs-out', t0=11.0, dur=2.0, key=1.5, hole=True, K=s6_K, D=s6_D, ksword='Arm_R', dsword='Arm_L',
         fx=[dict(kind='crown', at=(hx, 0), t=0., h=1.6, life=1.4), dict(kind='pour', t=.2)],
         note='Over his shoulder. The double hauls itself out of the black water, cleaver first, water pouring off it. He has drawn his.',
         cam=[(0, (-12.6, -14.2, 2.4), (2.6, 0, 3.4), 28, 0), (2.0, (-11.4, -12.8, 2.6), (2.8, 0, 3.9), 28, 0)]),
 7: dict(name='cleaver-on-cleaver', t0=13.0, dur=3.0, key=.9, hole=True, K=s7_K, D=s7_D, ksword='Arm_R', dsword='Arm_L',
         fx=[dict(kind='clash', t=.86), dict(kind='clash', t=2.05), dict(kind='spray', at=(2.35, 0), t=.86), dict(kind='spray', at=(-1.95, 0), t=2.05)],
         note='One long orbiting take. The reflection strikes left-handed; the cleavers meet twice. Sparks, ice spray off their feet.',
         cam=cam_orbit((.4, .8, 4.6), 16.2, 4.6, -125, -60, 29, dur=3.0, dx=1.4)),
 8: dict(name='shoved-back', t0=16.0, dur=2.4, key=.62, hole=True, K=s8b_K, D=s8b_D, ksword='Arm_R', dsword='Arm_L',
         fx=[dict(kind='clash', t=.5), dict(kind='gouge', who='K', t=.5, t1=1.7), dict(kind='spray', at=(-2.4, 0), t=.5)],
         note='The reflection drops on him from the air. He blocks, and the blow drives him back across the ice on his heels, cutting two white grooves.',
         cam=[(0, (.6, -14.5, 1.2), (0, 0, 4.6), 24, 0), (.5, (.2, -14.5, 1.2), (-.6, 0, 4.6), 24, 0), (2.4, (-5.0, -16.6, 1.3), (-5.9, 0, 4.2), 24, 0)], shake=(.5, .4)),
 9: dict(name='the-chase', t0=18.4, dur=2.6, key=1.66, hole=True, K=s9b_K, D=s9b_D, ksword='Arm_R', dsword='Arm_L', dsdir=(0, 0, -1),
         fx=[dict(kind='burst', at='dblade', t=tt, k=.9) for tt in (.275, .825, 1.375, 1.925, 2.475)],
         note='It goes under and hunts him from below. He runs; its cleaver punches up through the ice behind his heels, again and again, each time closer.',
         cam=[(0, (5.2, -13.0, 1.7), (9.0, 0, 2.9), 23, 0), (2.6, (6.0+7.0*2.6, -12.2, 1.6), (9.2+7.0*2.6, 0, 2.8), 23, 0)]),
 10: dict(name='moon-clash', t0=21.0, dur=2.4, key=.96, hole=True, K=s10b_K, D=s10b_D, ksword='Arm_R', dsword='Arm_L',
          fx=[dict(kind='clash', t=.9)],
          note='They leap at each other and meet high above the lake, right across the face of the moon. Then both fall away, and for a breath there is only the moon.',
          cam=[(0, (6.4, -33.9, 2.3), (.2, .9, 15.4), 76, 0), (2.4, (6.6, -34.4, 2.1), (.2, .9, 15.0), 76, 0)]),
 11: dict(name='the-flail', t0=23.4, dur=2.4, key=1.08, hole=True, K=s8_K, D=s8_D, kflail='Arm_L', dsword='Arm_L',
         fx=[dict(kind='slam', at='kflail', t=.95), dict(kind='crown', at=(hx, 0), t=2.12, h=2.2, life=1.0)],
         note='The biggest hit. He leaps and brings the flail down into the lake; a ring of ice plates tears up round him and the double is thrown back into the hole.',
         cam=[(0, (-3.5, -19.0, 5.0), (-1.0, 0, 4.0), 22, 0), (.5, (-1.6, -17.0, 2.6), (-.6, 0, 4.6), 24, 0), (.95, (.6, -17.6, 2.3), (1.7, 0, 3.6), 24, 0), (2.4, (1.4, -17.8, 2.5), (2.5, 0, 3.2), 24, 0)], shake=(.95, 1.0)),
 12: dict(name='back-under', t0=25.8, dur=2.0, key=.5, hole=True, K=s9_K, D=s9_D,
         fx=[dict(kind='crown', at=(hx, 0), t=0., h=1.1, life=1.8), dict(kind='drops', at=(hx, 0, 1.0), t=0., n=90)],
         note='He drives it back down through the hole. Its head goes under; one reaching hand is the last thing above the black water.',
         cam=[(0, (5.0, -14.6, 1.6), (5.7, 0, 3.6), 29, 0), (2.0, (5.5, -13.4, 1.3), (6.2, 0, 2.6), 29, 0)]),
 13: dict(name='still-water', t0=27.8, dur=1.6, key=1.55, scar=True, K=s10_K, D=s10_D,
          note='The hole has frozen over, a white scar. He is gone. Under the ice the reflection turns to look up at us. The last frame is the first frame.',
          cam=[(0, (hx+7.0, -9.8, 1.55), (hx-2.0, 0, .1), 29, 0), (1.6, *LOOP_CAM)]),
}
