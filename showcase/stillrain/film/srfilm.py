"""STILL RAIN in motion. Pure timing: poses, camera, bolts, hat and what the rain feels, for one global time t.
The street runs along Y. Veil starts at y 0 and looks along -Y, the hunter stands at y -14.4 and looks back."""
import importlib.util, math, sys
from pathlib import Path
import numpy as np
LB = Path(__file__).resolve().parents[2]/'lastbow/film'; sp = importlib.util.spec_from_file_location('bowfilm_', LB/'film.py'); lb = importlib.util.module_from_spec(sp); sp.loader.exec_module(lb)
FPS, DUR = 24, 25.5; P, m, flat, full, EASE, glide, track = lb.P, lb.m, lb.flat, lb.full, lb.EASE, lb.glide, lb.track; v, e = lb.v, lb.e
NF = round(DUR*FPS); CY = -12.4                                            # middle of the fight
def S_(p, a=None, **k):
    """pose of the hall fight, turned into the street: a = place along the line from Veil to the hunter"""
    x, y = p['pos']; x = x if a is None else a; return dict(dict(p, pos=(y, CY-x), yaw=p['yaw']-90), **k)
def Q(x, y, yaw, d, **k): return P(x, y, yaw, **m(d, **k))
CALM = dict(L=(6, 8, 0), R=(6, 8, 0), el=(12, 12), LL=(3, 5, 0), LR=(-3, 5, 0), kn=(0, 0), torso=(0, 0, 0), head=(4, 0, 0), wind=.25)
AIM = dict(L=(20, 14, 0), R=(91, 0, 4), el=(40, 2), LL=(26, 10, 0), LR=(-22, 10, 0), kn=(22, 8), torso=(4, 0, 26), head=(0, 0, -24), wind=.9)
TOUCH = m(CALM, L=(78, 2, 4), el=(10, 14), head=(8, 0, 14))
SPIN = dict(L=(20, 22, 0), R=(158, 8, 0), el=(30, 12), LL=(14, 10, 0), LR=(-12, 10, 0), kn=(12, 6), torso=(-6, 0, 10), head=(-14, 0, 6), wind=.9)
THROW = dict(L=(-40, 30, 0), R=(100, 0, 6), el=(40, 2), LL=(56, 10, 0), LR=(-44, 10, 0), kn=(62, 14), torso=(12, 0, 38), head=(-4, 0, -34), wind=1.3)
DODGE = dict(L=(-30, 50, 0), R=(-24, 56, 0), el=(50, 40), LL=(46, 14, 0), LR=(30, 14, 0), kn=(84, 74), torso=(-34, 0, 14), head=(-12, 0, -6), wind=1.1)
HANG = dict(L=(30, 78, 0), R=(10, 72, 0), el=(30, 40), LL=(46, 14, 0), LR=(12, 16, 0), kn=(50, 70), torso=(-14, 0, -10), head=(-10, 0, 20), wind=-.8)
KNEEL = dict(L=(34, 20, 0), R=(20, 26, 0), el=(30, 24), LL=(74, 14, 0), LR=(12, 12, 0), kn=(98, 102), torso=(30, 0, 0), head=(16, 0, 0), wind=.2)
G = 11.5; W1, W2 = 5.95, 8.75                                              # fight starts; the walk
VK = [(0, Q(0, 0, 0, CALM)), (2.5, Q(0, 0, 0, CALM)), (2.95, Q(0, 0, 0, CALM, head=(6, 0, 16)), 'io'), (3.5, Q(0, 0, 0, CALM, head=(2, 0, -14)), 'io'), (4.25, Q(0, .2, 0, CALM, head=(8, 0, 10)), 'io'),
      (4.85, Q(0, .3, 0, TOUCH), 'io'), (5.35, Q(0, .2, 0, TOUCH, L=(84, 2, 4), el=(2, 14))), (5.85, Q(.15, .1, 0, CALM), 'io'), (W1, Q(.2, 0, 0, CALM)), (6.7, Q(1.15, -2.4, 0, CALM), 'lin'), (8.3, Q(1.0, -9.3, 0, CALM), 'lin'), (W2, Q(.9, -10.5, 4, CALM), 'out'),
      (9.2, Q(.9, -10.6, 8, CALM, head=(4, 0, 6), torso=(4, 0, 0))), (9.8, Q(.8, -10.6, 8, CALM, L=(70, 0, 16), el=(40, 12), head=(8, 0, 4)), 'io'), (G, Q(.6, -10.6, 6, CALM, L=(74, 0, 16), el=(36, 12), head=(6, 0, 0))),
      (G+.36, S_(v(3), -1.7), 'io'), (G+.60, S_(v(4), -1.7), 'hit'), (G+.78, S_(v(4), -1.85, torso=(-2, 0, -38))), (G+.98, S_(P(-1.8, -.05, 90, **lb.WIND_V))), (G+1.16, S_(v(5), -1.5), 'hit'), (G+1.36, S_(v(5), -1.45, torso=(14, 0, -44))), (G+1.85, S_(P(-1.6, 0, 90, **m(lb.GUARD, wind=.5)))),
      (G+2.28, S_(P(-1.6, 0, 90, **m(lb.GUARD, wind=.4)))), (G+2.50, S_(P(-1.75, 0, 90, **DODGE)), 'hit'), (G+2.86, S_(P(-1.75, 0, 90, **DODGE))), (G+3.10, S_(P(-1.2, .1, 200, **lb.CROUCH)), 'io'), (G+3.44, S_(v(6), .1), 'hit'), (G+3.60, S_(v(6), .2, yaw=-22)), (G+3.86, S_(P(.9, .1, -60, **m(lb.JUMP, wind=1.2)), up=.9), 'io'),
      (G+4.10, S_(v(7), 1.7, yaw=-354), 'hit'), (G+4.24, S_(v(7), 1.7, yaw=-366, up=.6)), (G+4.62, S_(P(1.6, .2, -276, **lb.CROUCH), up=0)), (G+5.2, S_(P(1.6, .1, -270, **m(lb.GUARD, wind=.5)))), (17.05, Q(.1, -14., -360, CALM, wind=.5)), (17.45, Q(0, -14, -360, SPIN), 'io'), (18.35, Q(0, -14, -360, SPIN, R=(168, 4, 0), torso=(-12, 0, -14))), (18.62, Q(.1, -14.9, -360, THROW), 'hit'), (19.38, Q(.1, -14.9, -360, THROW, torso=(9, 0, 34), wind=.5)),
      (19.40, Q(-1.3, 1.1, 0, CALM), 'hold'), (19.95, Q(-1.3, 1.0, 0, TOUCH), 'io'), (20.35, Q(-1.3, 1.0, 0, TOUCH, L=(80, -4, 10))), (20.8, Q(-1.3, 1.0, 0, TOUCH, L=(82, 10, -8), head=(6, 0, 4)), 'io'), (21.18, Q(-1.3, 1.0, 0, TOUCH, L=(70, 8, 0), el=(24, 14), head=(4, 0, 0))),
      (21.2, Q(3.0, -12, 180, CALM), 'hold'), (22.96, Q(3.0, -12, 180, CALM)), (23., Q(3.0, -17., 180, CALM), 'hold'), (25.5, Q(3.2, -9., 178, CALM), 'lin')]
EK = [(0, Q(-.2, -14.4, 180, AIM)), (10.75, Q(-.2, -14.4, 180, AIM)), (11.1, Q(-.2, -14.4, 180, AIM, head=(3, 0, -16))), (G, Q(-.2, -14.4, 180, AIM, head=(4, 0, -10))),
      (G+.34, S_(P(2.3, 0, -90, **m(lb.WIND_E, wind=1.)))), (G+.60, S_(e(4), 2.0), 'hit'), (G+.80, S_(e(4), 1.95)), (G+1.0, S_(e(4), 2.1, R=(60, 10, 8), el=(90, 60), torso=(4, 0, 20))), (G+1.18, S_(e(5), 2.2, up=.15), 'hit'), (G+1.36, S_(e(5), 2.7), 'out'), (G+1.86, S_(P(5.2, 0, -96, **lb.REEL_E)), 'out'), (G+2.14, S_(P(5.6, 0, -90, **AIM)), 'io'),
      (G+2.34, S_(P(5.6, 0, -90, **AIM))), (G+2.42, S_(P(5.7, 0, -90, **m(AIM, R=(104, 0, 4), torso=(-2, 0, 24)))), 'hit'), (G+2.80, S_(P(5.5, 0, -90, **AIM))), (G+3.10, S_(P(4.1, 0, -90, **m(lb.WIND_E, wind=1.4))), 'io'), (G+3.42, S_(e(4), 3.2, R=(90, 0, 24), wind=1.1), 'hit'), (G+3.56, S_(e(6), 3.1, lean=-8, up=.5), 'hit'), (G+3.84, S_(e(6), 3.2), 'out'),
      (G+4.08, S_(e(7), 4.0, up=1.5, lean=-14)), (G+4.16, S_(e(7), 4.3, up=1.5, lean=-18), 'hit'), (G+4.50, S_(e(6), 7.0, lean=-40, up=1.6), 'out'), (G+4.84, S_(P(8.6, -.1, -90, **lb.LAND_E)), 'hit'), (G+5.3, S_(P(9.2, -.1, -90, **lb.LAND_E)), 'out'), (17.7, S_(P(9.2, -.1, -90, **m(lb.GUARD, head=(-10, 0, -30), wind=.3)))), (18.62, S_(P(9.3, 0, -90, **m(AIM, wind=.4)))),
      (18.80, Q(-.1, -22.2, 180, HANG, lean=-10, up=.5), 'hit'), (19.10, Q(-.1, -23.6, 180, HANG, lean=-30, up=1.7), 'out'), (19.6, Q(-.1, -23.8, 180, HANG, lean=-32, up=1.8), 'out'), (21.46, Q(-.1, -23.8, 180, HANG, lean=-32, up=1.8)), (21.66, Q(-.1, -23.9, 180, HANG, lean=-24, up=1.4, head=(-24, 0, 14)), 'hit'), (22.0, Q(-.1, -24.0, 180, KNEEL, up=0), 'hit'), (22.5, Q(-.1, -24., 180, KNEEL, torso=(22, 0, 0), head=(10, 0, 0))), (25.5, Q(-.1, -24., 180, KNEEL, torso=(26, 0, 0), head=(20, 0, 0)))]
VK, EK = [[(k[0], flat(dict(k[1], up=k[1]['up'] or 0)), k[2] if len(k) > 2 else 'io') for k in K] for K in (VK, EK)]
BACK = 21.45                                                               # time returns
RATE = lambda t: .30 if t < 1.05 else .30*max(0., 1-(t-1.05)/.22) if t < 1.3 else 0. if t < BACK else min(1.15, (t-BACK)/.10*1.15)
HUNT = lambda t: 0. if t < 10.6 else 1.                                     # the hunter is a statue until his eyes move
STOP = 1.24
def poses(t):
    out = []
    for i, K in enumerate((VK, EK)):
        tt = t if i == 0 or HUNT(t) else 0.; x = track(K, tt); x[-3] = np.mean([track(K, tt-d)[-3] for d in (0, .05, .1, .15, .2)]); p = full(x)
        if i == 0 or HUNT(t): b = math.sin(t*(2.3+.4*i)+i*2); p['torso'] = (p['torso'][0]+.8*b, *p['torso'][1:]); p['head'] = (p['head'][0]-.6*b, p['head'][1], p['head'][2]+.5*math.sin(t*1.3+i))
        if i == 0:                                                         # walking: feet follow the ground he covers
            for a, b_, s in ((W1, W2, 2.5), (23., 25.5, 2.5)):
                if a < t < b_+.2:
                    d = sum(math.dist(track(K, a+(t-a)*k/24)[-2:], track(K, a+(t-a)*(k+1)/24)[-2:]) for k in range(24)); k = min(1, (t-a)/.35, max(0, (b_+.2-t)/.4)) if b_ < 25 else min(1, (t-a)/.35); f = d/s*math.pi; q, c = math.sin(f), math.cos(f); mx = lambda o, n: tuple(x_*(1-k)+y_*k for x_, y_ in zip(o, n))
                    p['LL'], p['LR'] = mx(p['LL'], (31*q, 4, 0)), mx(p['LR'], (-31*q, 4, 0)); p['kn'] = mx(p['kn'], (8+40*max(0, c), 8+40*max(0, -c))); p['L'], p['R'] = mx(p['L'], (-24*q, 8, 0)), mx(p['R'], (24*q, 8, 0)); p['el'] = mx(p['el'], (22, 22)); p['torso'] = (p['torso'][0]+4*k, 0, p['torso'][2]+7*q*k)
        out.append(p)
    return out
def lin(K, t): T = [k[0] for k in K]; return np.array([np.interp(t, T, [k[1][i] for k in K]) for i in range(len(K[0][1]))])
def bolts(t):
    """[(tip, direction, size, visible)] : the first bolt, and the one he fires in the fight"""
    y = float(track([(0, [-12.9]), (1.08, [-1.75], 'lin'), (1.36, [-1.2], 'out')], t)[0]); tip, d = np.array([.05, y, 4.6]), np.array([0, 1., 0])
    if t > 19.4: a = float(track([(20.05, [0]), (20.85, [math.pi], 'io')], t)[0]); c = np.array([.05, -2.0, 4.6]); d = np.array([math.sin(a), math.cos(a), 0]); tip = c+d*.8
    if t > BACK: u = min(1, (t-BACK)/.20); d = np.array([-.012, -1., .066]); d /= np.linalg.norm(d); tip = np.array([.05, -2.8, 4.6])+d*21.5*u+d*max(0, t-BACK-.20)*85
    k = t-(G+2.40); q0, q1 = np.array([-.45, CY-8.2, 4.5]), np.array([.2, CY+7., 4.72]); L_ = 1-math.exp(-max(0, k)*5.2); d2 = (q1-q0)/np.linalg.norm(q1-q0)
    return [(tip, d, 1.25, t < BACK+.5), (q0+(q1-q0)*L_, d2, 1.2, 0 <= k and t < 17.05)]
HAT = BACK+.205                                                            # the bolt takes the hat
def hatfly(u):
    """offset and turn of the hat after it leaves his head"""
    z = 3.4*u-6.4*u*u; k = 1-math.exp(-u*1.5); return np.array([2.1*k, -2.3*k, z]), (-430*k, 60*k, 260*k)
ARC = [(0, (1.75, -14.5, 4.85), (.35, -8., 4.6), 48, -4), (.3, (.85, -12.7, 4.95), (.02, -5., 4.45), 45, -2), (.7, (.64, -9.0, 4.92), (.02, -2., 4.45), 44, 1), (1.08, (.95, -5.3, 4.80), (0, -.8, 4.5), 44, 4), (1.5, (1.8, -4.7, 4.65), (-.05, -.8, 4.5), 44, 5), (2.2, (5.3, -3.0, 4.1), (-.05, -.5, 4.3), 46, 3), (2.9, (6.7, 1.0, 3.0), (-.1, -.7, 4.2), 50, -1), (3.6, (5.2, 5.8, 2.1), (.3, -2.2, 4.3), 52, -4), (4.25, (3.4, 8.2, 1.6), (.3, -4.2, 4.4), 52, -2)]
# what the rain feels: (time, centre, strength, reach)
at = lambda a, z=4., x=0.: (x, CY-a, z)
BURST = [(5.02, (1.35, -2.3, 4.3), 3.2, .8), (G+.60, at(.1), 5., 1.3), (G+1.17, at(.5, 3.4), 11., 2.0), (G+3.55, at(2.2, 1.6), 6., 1.5), (G+4.13, at(3.1, 4.8), 16., 2.8), (G+4.84, at(8.6, .6), 7., 1.6)]
SWIRL = (17.2, 18.5, (-1.5, -14.7, 7.6)); BLAST = 18.56
SEG = [  # end, keys (time, camera, target, fov, roll), hands, f-stop, focus on (v e b or None)
 (2.70, ARC, .7, 1.6, 'b'),
 (4.25, ARC, .7, 1.8, 'b'),
 (5.90, [(4.25, (5.9, -5.9, 4.9), (.8, -.8, 4.2), 40, -5), (4.95, (4.6, -5.4, 4.7), (1.0, -1.5, 4.2), 38, -3), (5.9, (5.0, -5.9, 4.4), (.8, -1.2, 4.1), 42, 0)], .7, 1.5, 'h'),
 (8.75, [(5.9, (-.6, -6.4, 3.3), (.35, 0., 4.2), 46, 3), (6.7, (-1.1, -8.4, 2.9), (1.0, -2.6, 4.2), 46, 1), (7.5, (-2.9, -11.4, 2.6), (1.05, -5.9, 4.1), 48, -2), (8.2, (-5.8, -12.6, 2.4), (.8, -9.6, 4.0), 50, -3), (8.75, (-7.2, -11.6, 2.2), (.4, -12.2, 3.9), 50, -4)], .9, 2., 'v'),
 (10.35, [(8.75, (6.6, -9.6, 4.2), (.1, -12.7, 3.9), 48, -3), (10.35, (4.9, -9.2, 4.6), (.1, -12.9, 4.1), 44, -1)], .6, 1.8, 'e'),
 (11.50, [(10.35, (.95, -11.5, 4.92), (-.12, -14.4, 4.80), 38, 5), (11.5, (.70, -11.75, 4.88), (-.12, -14.4, 4.82), 33, 3)], .45, 1.8, 'e'),
 (13.62, [(11.5, (8.6, -8.6, 3.9), (.1, -12.6, 3.9), 54, -3), (12.1, (9.0, -10.2, 2.4), (.1, -12.7, 3.8), 54, 2), (12.68, (9.0, -11.6, 1.8), (.1, -13.2, 3.9), 55, 6), (13.1, (9.2, -12.8, 2.2), (.1, -14.4, 3.8), 58, 2), (13.62, (9.2, -13.0, 2.6), (.1, -14.6, 3.8), 60, 0)], 1.2, 2.6, 'v'),
 (14.42, [(13.62, (4.6, -21.6, 4.6), (-.1, -12.6, 4.1), 48, 4), (13.95, (4.0, -18.4, 4.2), (0, -11.2, 4.0), 48, 1), (14.42, (4.4, -15.4, 3.4), (.1, -10.8, 3.7), 50, -3)], 1.2, 2.2, 'v'),
 (15.28, [(14.42, (9.0, -11.6, 1.3), (.1, -13.8, 3.6), 56, -4), (14.98, (9.1, -13.6, 1.0), (.1, -15.0, 3.9), 54, 5), (15.28, (9.1, -14.4, 1.1), (.1, -15.2, 4.2), 54, 1)], 1.1, 2.6, 'v'),
 (17.05, [(15.28, (9.2, -12.6, 1.5), (.1, -14.8, 4.4), 54, 5), (15.62, (9.2, -12.2, 1.3), (.1, -15.4, 4.5), 54, 3), (16.2, (8.2, -9.4, 1.6), (.1, -17.4, 4.0), 56, -3), (17.05, (6.4, -8.2, 2.1), (.1, -17.4, 3.6), 54, 0)], 1.2, 2.6, 'v'),
 (18.50, [(17.05, (4.2, -21.4, 1.1), (-.5, -14.4, 5.2), 58, -4), (18.5, (3.3, -20.4, .9), (-.8, -14.4, 5.8), 58, 1)], .9, 2.4, 'v'),
 (19.40, [(18.5, (5.6, -9.6, 5.2), (-.2, -17.6, 4.1), 54, 3), (18.8, (5.3, -11.4, 4.6), (-.2, -20.4, 4.2), 54, -3), (19.4, (4.2, -15.4, 3.4), (-.1, -23.4, 5.1), 50, 1)], 1.4, 2.4, 'e'),
 (21.20, [(19.4, (3.0, -4.6, 4.3), (-.75, -.5, 4.4), 48, -4), (19.85, (4.0, -3.2, 4.5), (-.5, -.7, 4.4), 47, -2), (20.4, (4.2, -.4, 4.9), (-.2, -1.3, 4.4), 46, 2), (20.85, (3.1, 2.6, 5.2), (-.35, -2.6, 4.4), 46, 2), (21.2, (1.7, 3.5, 5.2), (-.3, -5., 4.5), 42, 0)], .6, 1.8, 'b'),
 (23.00, [(21.2, (4.6, -18.4, 6.4), (-.1, -24.0, 6.0), 50, 4), (21.62, (4.4, -18.6, 6.0), (-.1, -24.4, 6.0), 50, -3), (22.05, (4.6, -18.6, 4.0), (0, -23.3, 4.1), 54, 1), (23., (4.2, -18.8, 3.0), (.1, -22.9, 3.2), 50, 0)], 1.2, 2.4, 'e'),
 (99., [(23., (3.3, -34.2, 1.45), (1.6, -22.6, 2.9), 54, -2), (25.5, (3.35, -33.2, 2.3), (1.75, -22., 3.0), 52, 0)], .5, 2.4, 'e')]
CLEAR = lambda t: .2 if 14.9 < t < 16.2 else .4                             # shorter shutter through the kick, so the leg reads
AURA = lambda t: float(track([(1.0, [0]), (1.26, [1.5], 'hit'), (2.1, [.7], 'io'), (4.2, [.5]), (8.7, [.55]), (10.7, [.5]), (11.3, [1.15], 'io'), (12.1, [1.5], 'hit'), (12.5, [1.0]), (15.4, [1.1]), (15.62, [1.8], 'hit'), (16.4, [1.0]), (17.2, [.9]), (18.4, [1.7], 'io'), (18.6, [2.0], 'hit'), (19.38, [.9]), (20.0, [.55]), (21.2, [.8], 'io'), (25.5, [.6])], t)[0])
SG = lambda t: next(i for i, s in enumerate(SEG) if t < s[0]-1e-6)
def kick(t): return sum((A/12)*math.exp(-(t-h)*8) for h, _, A, _ in BURST+[(BLAST, 0, 12, 0), (HAT, 0, 14, 0)] if t >= h)
HOLD = {6: (1.5, 1.5), 8: (2.0, 1.6), 9: (2.7, 1.7)}          # angles where the operator keeps these in the picture: half width kept free round Veil, round the hunter
FITC = {}
def basis(c): d = c[3:6]-c[:3]; d = d/np.linalg.norm(d); s = np.cross(d, [0, 0, 1]); s /= np.linalg.norm(s); return d, s, np.cross(s, d)
def fitted(g):
    """aim and lens for one angle, worked out for every frame and smoothed like a human hand"""
    if g in FITC: return FITC[g]
    a, b = (0 if g == 0 else SEG[g-1][0])-.1, min(SEG[g][0], DUR)+.1; T = np.arange(a, b, 1/48); out = []
    for t in T:
        c = glide(SEG[g][1], t); d, s, u = basis(c); lo, hi = [], []
        if HOLD[g] == 'bolt': pts = [(np.array([.05, -2., 4.6]), 1.1), (np.array([-1.3+1.35, -1.6, 4.5]), .8), (np.array([-.1, -23.8, 5.6]), 2.2)]
        else: pts = [(np.array([*x['pos'], 4.]), w) for x, w in zip(poses(min(max(t, (0 if g == 0 else SEG[g-1][0])+.01), SEG[g][0]-.02)), HOLD[g])]
        for p, w in pts: q = p-c[:3]; z = max(1.5, q@d); lo.append((q@s-w)/z); hi.append((q@s+w)/z)
        out.append((( min(lo)+max(hi))/2, (max(hi)-min(lo))/2))
    X = np.array(out); k = np.hanning(25); k /= k.sum(); X = np.stack([np.convolve(np.pad(X[:, i], 12, 'edge'), k, 'valid') for i in (0, 1)], 1); FITC[g] = (T, X); return FITC[g]
def aimcam(t, g):
    c = glide(SEG[g][1], t)
    if g not in HOLD: return c
    T, X = fitted(g); m_, h = (np.interp(t, T, X[:, i]) for i in (0, 1)); d, s, u = basis(c); D = np.linalg.norm(c[3:6]-c[:3]); c = c.copy(); c[3:6] = c[:3]+(d+s*m_)*D; c[6] = min(74, max(c[6]*.8, 2*math.degrees(math.atan(h*16/9*math.cos(math.atan(m_)))))); return c
def camera(t, g=None):
    g = SG(t) if g is None else g; s = SEG[g]; c = aimcam(t, g); h, k = s[2], kick(t); n = lambda i, f: math.sin(t*f*6.283+i*2.1)
    w = np.array([.6*n(1, .23)+.4*n(2, .61)+.12*n(3, 2.9), .6*n(4, .29)+.4*n(5, .53)+.12*n(6, 3.3), .5*n(7, .31)+.4*n(8, .77)+.14*n(9, 3.7)])
    p = c[:3]+w*.075*h+np.array([math.sin(t*88), math.cos(t*79), math.cos(t*71)])*.05*k; D = np.linalg.norm(c[3:6]-c[:3])
    q = c[3:6]+np.array([n(3, .37)+.35*n(8, 1.3)+.16*n(4, 3.6), n(5, .41), .8*n(6, .33)+.35*n(2, 1.1)+.16*n(1, 4.1)])*.0075*h*D+np.array([math.sin(t*97+1), 0, math.sin(t*113)])*.012*k*D; return p, q, c[6]+1.2*k, c[7]+.7*h*n(9, .27)+1.1*k*math.sin(t*64)
EV = lambda t: 1.15*(1+.55*math.exp(-(t-BACK)*7) if t >= BACK else 1)
LOOKX = lambda t: float(track([(10.62, [0]), (10.70, [1], 'hit'), (11.05, [1]), (11.12, [.35], 'io')], t)[0])          # his eyes: dead ahead, then on Veil
