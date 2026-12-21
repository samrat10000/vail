"""THE LAST BOW in motion. Pure timing, no Blender: for a shot n and a time t it returns both poses, the camera and the light.
Every fighting pose comes from shots.py, so a still and the film always agree."""
import importlib.util, math
from pathlib import Path
import numpy as np
sp = importlib.util.spec_from_file_location('bowshots', Path(__file__).resolve().parent/'shots.py'); bow = importlib.util.module_from_spec(sp); sp.loader.exec_module(bow)
FPS = 24; B, BOW, GUARD, PUNCH, STILL, P = bow.S, bow.BOW, bow.GUARD, bow.PUNCH, bow.STILL, bow.P
NAMES = ('yaw', 'L', 'R', 'el', 'LL', 'LR', 'kn', 'torso', 'head', 'lean', 'roll', 'up', 'wind', 'pos')
def flat(p): return np.concatenate([np.atleast_1d(np.array(0. if p[k] is None else p[k], float)) for k in NAMES])
def full(v):
    o, i = {}, 0
    for k in NAMES:
        n = {'yaw': 0, 'lean': 0, 'roll': 0, 'up': 0, 'wind': 0, 'el': 2, 'kn': 2, 'pos': 2}.get(k, 3)
        o[k] = float(v[i]) if n == 0 else tuple(float(x) for x in v[i:i+n]); i += max(1, n)
    return o
EASE = dict(io=lambda t: t*t*(3-2*t), hit=lambda t: t**2.6, out=lambda t: 1-(1-t)**3, lin=lambda t: t, snap=lambda t: 1-(1-t)**3*math.cos(t*5.2), hold=lambda t: 0. if t < 1 else 1.)
def track(keys, t):
    """keys: (time, value, ease used on the way to this key)"""
    if t <= keys[0][0]: return np.array(keys[0][1], float)
    for (a, x, *_), (b, y, *e) in zip(keys, keys[1:]):
        if t <= b: u = EASE[e[0] if e else 'io']((t-a)/(b-a)); return np.array(x, float)*(1-u)+np.array(y, float)*u
    return np.array(keys[-1][1], float)
def glide(keys, t):
    """smooth path through all keys, never stops at one (for the camera)"""
    T = np.array([k[0] for k in keys]); X = np.array([np.concatenate([np.atleast_1d(np.array(v, float)).ravel() for v in k[1:]]) for k in keys]); t = min(max(t, T[0]), T[-1])
    if len(T) == 1: return X[0]
    D = np.diff(X, axis=0)/np.diff(T)[:, None]; M = np.zeros_like(X); M[0], M[-1] = D[0]*.6, D[-1]*.6
    for i in range(1, len(T)-1): a, b = D[i-1], D[i]; M[i] = np.where(a*b > 0, 2*a*b/(a+b+1e-12), 0)
    i = min(len(T)-2, max(0, np.searchsorted(T, t)-1)); h = T[i+1]-T[i]; u = (t-T[i])/h; return (1+2*u)*(1-u)**2*X[i]+u*(1-u)**2*h*M[i]+u*u*(3-2*u)*X[i+1]+u*u*(u-1)*h*M[i+1]
def pk(*ks): return [(k[0], flat(k[1]), k[2] if len(k) > 2 else 'io') for k in ks]
def m(p, **k): return dict(p, **k)
v, e = (lambda n: B[n]['v']), (lambda n: B[n]['e']); G = lambda x, yaw, **k: P(x, 0, yaw, **m(GUARD, **k))
UP = dict(L=(10, 5, 0), R=(10, 5, 0), el=(16, 16), torso=(0, 0, 0), head=(0, 0, 0))
WIND_E = dict(L=(40, 8, 20), R=(-34, 22, 10), el=(104, 104), LL=(30, 8, 0), LR=(-24, 8, 0), kn=(36, 18), torso=(6, 0, -34), head=(-4, 0, -20))            # fist drawn back
WIND_V = dict(L=(48, 10, 20), R=(-30, 16, 8), el=(96, 112), LL=(30, 8, 0), LR=(-30, 8, 0), kn=(40, 20), torso=(8, 0, -38), head=(0, 0, 36))
LEFT_E = dict(L=(84, 0, 10), R=(40, 8, 20), el=(6, 112), LL=(-38, 8, 0), LR=(52, 8, 0), kn=(14, 56), torso=(12, 0, -36), head=(-4, 0, -16), wind=1.)      # left-hand punch
PARRY = dict(L=(46, 6, 20), R=(80, 2, 34), el=(104, 66), LL=(44, 10, 0), LR=(-36, 10, 0), kn=(52, 22), torso=(0, 0, 30), head=(-4, 0, -14), wind=.8)
CROUCH = dict(L=(30, 30, 0), R=(50, 10, 20), el=(80, 100), LL=(70, 12, 0), LR=(66, 16, 0), kn=(124, 130), torso=(26, 0, 0), head=(-14, 0, 0), wind=.9)
JUMP = dict(L=(60, 40, 0), R=(40, 40, 0), el=(80, 80), LL=(58, 6, 0), LR=(20, 6, 0), kn=(84, 60), torso=(8, 0, 10), head=(0, 0, 0), wind=1.3)
LAND_E = dict(L=(50, 34, 0), R=(70, 20, 0), el=(60, 40), LL=(74, 14, 0), LR=(30, 14, 0), kn=(104, 96), torso=(30, 0, 0), head=(-22, 0, -24), wind=-.6)
REEL_E = dict(L=(70, 60, 0), R=(40, 70, 0), el=(30, 30), LL=(48, 12, 0), LR=(10, 14, 0), kn=(44, 60), torso=(26, 0, -10), head=(-18, 0, -30), wind=-1.)
X = B  # short name for the still table
F = {
 1: dict(name='bow-rise', dur=2.0, cam=[(0, (0, 27, 3.2), (0, 0, 5.4), 42, 0), (.9, (0, 23.5, 3.1), (0, 0, 5.1), 43, 0), (2.0, (-1.2, 14.5, 3.0), (0, 0, 4.3), 46, 2)],
         v=pk((0, v(1)), (.18, v(1)), (.85, P(-3.4, 0, 90, **UP), 'io'), (1.0, P(-3.4, 0, 90, **UP)), (1.42, G(-3.5, 90, wind=.6), 'snap'), (2., G(-3.4, 90, wind=.4))),
         e=pk((0, e(1)), (.26, e(1)), (.95, P(3.4, 0, -90, **m(UP, head=(0, 0, -26))), 'io'), (1.1, P(3.4, 0, -90, **m(UP, head=(0, 0, -26)))), (1.52, G(3.5, -90, wind=.7, head=(0, 0, -30)), 'snap'), (2., G(3.4, -90, wind=.5, head=(0, 0, -30)))), lit=1, moon=1., ev=1.),
 2: dict(name='the-stance', dur=1.25, fstop=1.2, cam=[(0, (2.9, 5.6, 4.0), (-2.2, .1, 3.4), 50, -6), (1.5, (2.3, 4.7, 4.7), (-2.4, .1, 3.9), 48, -3)],
         v=pk((0, m(v(2), L=(8, 8, 10), R=(4, 8, 10), el=(20, 20), head=(30, 0, 0), torso=(16, 0, 10))), (.22, m(v(2), L=(8, 8, 10), R=(0, 8, 10), el=(24, 24), head=(30, 0, 0), torso=(16, 0, 12))), (.72, v(2), 'snap'), (1.5, m(v(2), L=(36, 6, 30), el=(80, 86), head=(8, 0, 4)))),
         e=pk((0, e(2)), (1.5, m(e(2), pos=(4.6, -3.0)))), lit=1, moon=.8, ev=1.),
 3: dict(name='the-fight', dur=7.0, lit=1, moon=1.05, ev=1.05,
         cam=[(0, (-3.0, 15.5, 2.9), (0, 0, 3.9), 50, 2), (.68, (-3.2, 12, 3.4), (-.1, 0, 3.6), 49, 5), (1.25, (-.6, 11.2, 2.8), (-.1, 0, 3.7), 49, 0), (1.85, (3.4, 12, 2.2), (0, 0, 3.8), 48, -5), (2.5, (2.4, 12.5, 1.5), (.5, 0, 3.5), 50, 6), (3.2, (.6, 14.5, 1.6), (.9, 0, 3.7), 52, 2), (4.2, (2.8, 15.5, 1.2), (1.15, 0, 3.4), 54, -5), (4.6, (2.4, 16.4, 1.2), (1.5, 0, 3.6), 57, -4), (5.0, (1.8, 15, 1.3), (.9, 0, 3.8), 53, -2), (5.75, (1., 14.5, 1.3), (.4, 0, 4.), 52, 5), (6.2, (1.6, 16.2, 1.6), (1.7, 0, 3.9), 55, 2), (7., (1.6, 17.4, 2.2), (2.0, 0, 4.1), 55, 0)],
         v=pk((0, G(-3.9, 90, wind=.5)), (.42, G(-3.3, 90, wind=.8)), (.68, m(v(3), pos=(-2.1, 0)), 'hit'), (.80, m(v(3), pos=(-2.15, 0))), (1.0, G(-2.2, 90, wind=.8)), (1.22, P(-2.05, 0, 90, **PARRY), 'hit'), (1.34, P(-2.1, 0, 90, **PARRY)), (1.60, G(-2.1, 90, wind=.8)),
              (1.84, v(4), 'hit'), (2.02, m(v(4), pos=(-2.0, 0), torso=(-2, 0, -38))), (2.22, P(-2.1, -.05, 90, **WIND_V), 'io'), (2.42, v(5), 'hit'), (2.60, m(v(5), torso=(14, 0, -44))), (3.0, G(-1.7, 90, wind=.6)), (3.36, G(-1.8, 90, wind=.5)),
              (3.60, P(-1.8, .1, 205, **CROUCH), 'io'), (3.74, P(-1.8, .1, 212, **CROUCH)), (4.02, v(6), 'hit'), (4.22, m(v(6), yaw=72)), (4.62, P(-1.5, .1, 60, **CROUCH)), (5.0, G(-1.3, 90, wind=.4)), (5.22, P(-1.2, .1, 130, **m(CROUCH, kn=(70, 70), LL=(40, 8, 0), LR=(36, 8, 0)))),
              (5.50, m(P(-.7, .2, -70, **JUMP), up=1.1), 'io'), (5.75, m(v(7), yaw=-264), 'hit'), (5.92, m(v(7), yaw=-276, up=.62)), (6.25, m(P(-.4, .2, -290, **CROUCH), up=0), 'io'), (7., P(-.6, .1, -270, **m(GUARD, wind=.5)))),
         e=pk((0, G(4.2, -90, wind=.6, head=(0, 0, -30))), (.18, P(4.4, 0, -90, **m(WIND_E, wind=.4))), (.50, P(2.7, 0, -90, **m(WIND_E, wind=1.4)), 'hit'), (.68, e(3), 'hit'), (.80, m(e(3), pos=(2.3, -.1))), (1.02, P(2.35, -.1, -90, **m(WIND_E, L=(-30, 22, 10), R=(44, 8, 20), torso=(6, 0, 34), head=(-4, 0, -60), wind=.8))), (1.22, P(2.05, -.1, -90, **LEFT_E), 'hit'), (1.34, P(2.05, -.1, -90, **LEFT_E)), (1.62, P(2.4, -.1, -90, **m(WIND_E, wind=.6))),
              (1.84, e(4), 'hit'), (2.02, m(e(4), pos=(1.9, -.1))), (2.26, m(e(4), pos=(2.05, 0), R=(60, 10, 8), el=(90, 60), torso=(4, 0, 20))), (2.42, m(e(5), up=.15), 'hit'), (2.60, e(5), 'out'), (3.0, P(4.0, 0, -100, **REEL_E), 'out'), (3.30, P(3.7, 0, -90, **m(WIND_E, wind=.3))),
              (3.62, m(e(4), pos=(1.9, -.1), R=(92, 0, 10), wind=1.1), 'hit'), (3.92, m(e(4), pos=(1.5, -.2), R=(80, 0, 34), torso=(14, 0, 48))), (4.04, m(e(6), lean=-8, up=.5), 'hit'), (4.28, e(6), 'out'), (4.56, m(e(6), pos=(1.5, -.2), lean=-62, up=1.7)), (4.84, P(2.7, -.2, -90, **LAND_E), 'hit'), (5.10, P(2.9, -.2, -90, **LAND_E)), (5.40, P(2.8, -.1, -90, **m(WIND_E, wind=.8))),
              (5.72, m(e(7), R=(60, 10, 20), el=(88, 80), torso=(2, 0, -18)), 'hit'), (5.80, e(7), 'hit'), (6.30, P(4.6, -.1, -92, **REEL_E), 'out'), (7., P(4.7, -.1, -90, **m(LAND_E, kn=(70, 60), LL=(54, 12, 0), LR=(0, 12, 0), torso=(22, 0, 0), wind=.2)))),
         hits=[(.68, .25), (1.22, .3), (1.84, .75), (2.42, 1.), (3.62, .2), (4.03, .7), (4.84, .5), (5.76, 1.5)], sparks=[(1.84, (-.08, .35, 3.95), 1.), (1.22, (0, .2, 3.9), .35)], air=[(2.42, (.3, 0, 3.3), .7), (5.76, (1.2, 0, 4.6), 1.2)], out=[(2.42, .35), (4.03, .25), (5.76, 1.)], lantern=5.8),
 4: dict(name='in-the-dark', dur=2.3, lit=0, moon=.22, ev=1.6, core=1.5, eye=7, cam=[(0, (-1.0, 16.5, 4.0), (0, 0, 4.1), 48, 2), (.5, (0, 13, 4.2), (0, 0, 4.0), 43, 0), (1.2, (.4, 11.8, 4.2), (0, 0, 4.1), 43, -1), (1.55, (.8, 13.4, 4.0), (.35, 0, 4.0), 46, -2), (2.3, (1.6, 13.6, 3.7), (.35, 0, 4.0), 46, -4)],
         v=pk((0, P(-3.0, 0, 100, **m(WIND_V, wind=1.1))), (.42, v(8), 'hit'), (1.15, m(v(8), pos=(-1.68, 0), torso=(13, 0, -20))), (1.34, P(-2.0, 0, 96, **m(WIND_V, wind=.7))), (1.52, P(-1.8, -.1, 92, **m(PUNCH, torso=(8, 0, 34), head=(-4, 0, -10), wind=1.1)), 'hit'), (1.68, P(-1.8, 0, 92, **m(PUNCH, torso=(8, 0, 34), head=(-4, 0, -10), wind=1.1))), (1.86, P(-2.0, 0, 96, **m(CROUCH, wind=.8))), (2.3, P(-2.1, 0, 96, **m(WIND_V, wind=.5)))),
         e=pk((0, P(3.0, 0, -100, **m(WIND_E, head=(-4, 0, -34), wind=1.1))), (.42, e(8), 'hit'), (1.15, m(e(8), pos=(1.68, 0), torso=(13, 0, 20))), (1.36, G(2.2, -100, wind=.6, head=(0, 0, -20))), (1.52, P(2.2, -.1, -100, **m(v(4), pos=(0, 0), torso=(4, 0, 20), head=(0, 0, -50))) if 0 else G(2.3, -100, wind=-.8, head=(0, 0, -24), torso=(-4, 0, -24)), 'hit'), (1.70, P(2.2, 0, -100, **m(WIND_E, wind=.6))), (1.88, m(e(4), pos=(2.0, 0), R=(96, 0, 10), el=(100, 10)), 'hit'), (2.3, P(2.5, 0, -100, **m(STILL, torso=(10, 0, 20), head=(0, 0, -30), wind=.4)))),
         hits=[(.42, .8), (1.52, .4), (1.88, .25)]),
 5: dict(name='one-inch', dur=1.75, inch=.10, lit=0, moon=.55, ev=1.35, core=1.2, air=[(.42, (0, -1.6, 4.55), 1.)], eye=1.4, hits=[(.42, 1.)], cam=[(0, (6.4, 2.6, 4.2), (.2, -.4, 4.2), 55, 2), (.42, (5.7, 1.6, 4.5), (0, -1.2, 4.4), 55, 5), (1.75, (4.5, .8, 4.7), (-.05, -1.55, 4.55), 51, 9)],
         v=[(0, dict(dy=3.0, **WIND_V)), (.12, dict(dy=2.8, **WIND_V)), (.42, 'END', 'hit'), (2.2, 'END')], e=pk((0, m(e(9), wind=-.1, torso=(4, 0, 0))), (.36, m(e(9), wind=-.1, torso=(2, 0, 0))), (.50, m(e(9), wind=-2.6), 'hit'), (.80, m(e(9), wind=-1.4)), (1.75, m(e(9), wind=-.7, torso=(-8, 0, 0), head=(-7, 0, 0))))),
 6: dict(name='the-wall-breaks', dur=1.9, inch=.10, lit=0, moon=1.5, ev=1.15, core=.8, broken=1, lift=5, eye=1.4, hits=[(.04, 1.6)], cam=[(0, (4.7, 8.4, 2.3), (.05, -8, 5.2), 56, -3), (2.2, (5.2, 10.4, 2.0), (-.05, -8, 6.0), 60, -5)],
         v=[(0, 'END')], e=pk((0, e(10)), (1.2, m(e(10), wind=-2.0)), (2.2, m(e(10), wind=-1.0)))),
 7: dict(name='the-last-bow', dur=2.6, lit=1, moon=1.2, ev=1.05, broken=2, cam=[(0, (0, 24.4, 2.9), (0, 0, 5.0), 43, 0), (2.6, (0, 27, 3.2), (0, 0, 5.4), 42, 0)], relight=1.5,
         v=pk((0, P(-3.4, 0, 90, **UP)), (.45, P(-3.4, 0, 90, **UP)), (1.55, v(11)), (2.6, v(11))), e=pk((0, P(3.4, 0, -90, **m(UP, head=(0, 0, -26)))), (.55, P(3.4, 0, -90, **m(UP, head=(0, 0, -20)))), (1.65, e(11)), (2.6, e(11)))),
}
def frames(n): return round(F[n]['dur']*FPS)
def poses(n, t, end=None):
    """both fighters. end: solved pose of the stopped punch, for the shots that need it"""
    s = F[n]; K = s['v']
    if any(k[1] == 'END' if isinstance(k[1], str) else isinstance(k[1], dict) for k in K):
        o = [];
        for k in K:
            if isinstance(k[1], str): q = end
            else: d = dict(k[1]); dy = d.pop('dy'); q = P(end['pos'][0]+.1, end['pos'][1]+dy, 0, **d)
            o.append((k[0], flat(q), k[2] if len(k) > 2 else 'io'))
        K = o
    out = []
    for i, k in enumerate((K, s['e'])):
        x = track(k, t); w = NAMES.index('wind'); x[-3] = np.mean([track(k, t-d)[-3] for d in (0, .05, .10, .15, .20, .25)])                     # cloth answers late
        p = full(x); b = math.sin(t*(2.3+.4*i)+i*2); p['torso'] = (p['torso'][0]+.7*b, *p['torso'][1:]); p['head'] = (p['head'][0]-.5*b, *p['head'][1:])  # breath
        out.append(p)
    return out
def light(n, t):
    s = F[n]; r = dict(moon=s['moon'], ev=s['ev'], core=s.get('core', .32), eye=s.get('eye', 1.4), lit=float(s['lit']), gust=0., kick=0.)
    for h, a in s.get('hits', []):
        if t >= h: d = t-h; r['kick'] += a*math.exp(-d*9); r['gust'] += a*math.exp(-d*3.5)
    if 'out' in s: r['lit'] = max(0., 1-sum(a*min(1, max(0, (t-h)/.4)) for h, a in s['out']))
    if 'relight' in s: r['lit'] = min(1, max(0, (t-s['relight'])/.7))*.85+.1
    if n == 6: r['moon'] = 1.5*(1+.7*math.exp(-t*7)); r['ev'] = 1.15*(1+.4*math.exp(-t*9))
    return r
def camera(n, t):
    c = glide(F[n]['cam'], t); c[3] += 1.0*(1-EASE['io'](min(1, t/.62))) if n == 3 else 0                                                  # both fighters in frame at the start of the long take
    k = light(n, t)['kick']; s = lambda a, f: a*math.sin(t*f*6.283+a*99)
    if str(n) in FIT:
        q = FIT[str(n)]; T_ = np.arange(len(q['s']))/FPS; z, x = float(np.interp(t, T_, q['s'])), float(np.interp(t, T_, q['x'])); d = c[3:6]-c[:3]; D = np.linalg.norm(d); r_ = np.cross(d/D, [0, 0, 1]); r_ /= np.linalg.norm(r_)
        mv = r_*x*math.tan(math.radians(c[6])/2)*9/16*D; c[:6] += np.concatenate([mv, mv]); c[6] = 2*math.degrees(math.atan(math.tan(math.radians(c[6])/2)*z**.6)); c[:3] -= d*(z**.4-1)                  # part wider lens, part step back
    p = c[:3]+np.array([s(.06, 1.1), 0, s(.04, .8)])*.6+np.array([math.sin(t*88), 0, math.cos(t*71)])*.10*k; return p, c[3:6]+np.array([math.sin(t*97+1), 0, math.sin(t*113)])*.10*k, c[6]+1.5*k, c[7]+1.2*k*math.sin(t*64)
import json, os
FIT = {} if os.environ.get('NOFIT') or not (Path(__file__).resolve().parent/'fit.json').exists() else json.loads((Path(__file__).resolve().parent/'fit.json').read_text())
def air(n, t): return [((t-h), p, a) for h, p, a in F[n].get('air', []) if 0 <= t-h < 1.1]
