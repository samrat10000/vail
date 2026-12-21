"""THE APPRENTICE, the moving reel. Builds S = {frame: shot dict} in the same form as ap_shots.S, so stills.py renders any frame.
Each shot has keys (local seconds) for both bodies, the camera and the effects; values in between are eased.
Run: APSHOTS=ap_reel.py blender -b --factory-startup --python stills.py -- OUTDIR SCALE SAMPLES FRAME...   (REEL_STEP picks every Nth frame when FRAME is 'all')."""
from pathlib import Path
exec(compile((Path(__file__).resolve().parent/'ap_shots.py').read_text(encoding='utf8'), 'ap_shots.py', 'exec'))
SHOTS_ = S
FPS = 24

def ease(u, kind='io'):
    u = min(1., max(0., u))
    if kind == 'in': return u**3                                                   # gathers, then hits
    if kind == 'out': return 1-(1-u)**3                                            # hits, then settles
    if kind == 'lin': return u
    return u*u*(3-2*u)

def lerp(a, b, u):
    if a is None and b is None: return None
    if isinstance(a, dict): return {k: lerp(a.get(k), b.get(k), u) for k in {**a, **b}}
    if isinstance(a, (tuple, list)) or isinstance(b, (tuple, list)): return tuple(lerp(x, y, u) for x, y in zip(a, b))
    if isinstance(a, str) or isinstance(b, str): return a if u < .5 else b
    return (a or 0.)+((b or 0.)-(a or 0.))*u

def track(keys, t):
    """keys: [(time, value, ease into this key)], sorted by time"""
    if t <= keys[0][0]: return keys[0][1]
    for (t0, a, _), (t1, b, k) in zip(keys, keys[1:]):
        if t <= t1: return lerp(a, b, ease((t-t0)/max(1e-6, t1-t0), k))
    return keys[-1][1]

def pose(x, y, yaw, base, **kw):
    return P(x, y, yaw, **dict(base, **kw))

STAND_ = dict(STAND, up=0.)
ARM_DIP = dict(ARM_OUT, L=(ARM_OUT['L'][0]-28, ARM_OUT['L'][1]-14, ARM_OUT['L'][2]))                                      # the arm tips down, so the band slides off by its own weight
BRACE = dict(L=(26, 30, 0), R=(20, 34, 0), el=(44, 40), LL=(34, 12, 0), LR=(-16, 12, 0), kn=(44, 26), torso=(10, 0, 0), head=(6, 0, 10), wind=.6)      # low and wide after the blast
SH = [
 # 1  Sam floats beyond the edge, Veil calm at the edge, the peak far ahead
 dict(n=1, dur=3.0, cam=[(0, ((12.0, -8.6, 2.4), 'fit', 30, -2), 'io'), (3.0, ((12.9, -11.9, 3.4), 'fit', 30, 1), 'io')], fit=(['e'], .12, (0, 0, 0)),
      v=[(0, pose(VX, VY+1.5, 0, CALM), 'io')],
      e=[(0, pose(1.6, -16.0, 132, FLOAT, up=1.15, head=(-6, 8, 0)), 'io'), (1.4, pose(1.6, -16.0, 122, FLOAT, up=1.7, L=(6, 4, 0), R=(-2, 4, 0), head=(4, -4, 0)), 'io'), (3.0, pose(1.6, -16.0, 112, FLOAT, up=1.35, head=(-2, 6, 0)), 'io')],
      fx=[(0, dict(glow=.4), 'io')], fstop=2.8),
 # 2  Sam lands by Veil, clenches his fist, the dragon wakes
 dict(n=2, dur=2.0, cam=[(0, ((SX+7.4, SY-5.6, 3.0), 'fit', 30, -3), 'io'), (2.0, ((SX+6.6, SY-5.0, 3.2), 'fit', 30, -2), 'io')], fit=(['e'], .1, (0, 0, 0)),
      v=[(0, pose(VX, VY, 0, CALM), 'io')],
      e=[(0, pose(SX, SY, 10, STAND_, up=.7), 'io'), (.4, pose(SX, SY, 10, STAND_, kn=(24, 20)), 'out'), (.8, pose(SX, SY, 10, STAND_), 'io'), (1.6, pose(SX, SY, 10, FIST_UP), 'io')],
      fx=[(0, dict(glow=.4), 'io'), (1.0, dict(glow=.6), 'io'), (1.8, dict(glow=3.), 'in')], fstop=1.4),
 # 3  the punch at the far peak
 dict(n=3, dur=1.5, cam=[(0, ((SX+7.5, SY+.8, 4.6), 'fit', 35, 0), 'io'), (1.5, ((SX+6.7, SY+.4, 4.5), 'fit', 35, 0), 'io')], fit=(['e'], .12, (0, -.8, 0)),
      v=[(0, pose(VX, VY, 0, CALM), 'io')],
      e=[(0, pose(SX, SY, 0, FIST_UP), 'io'), (.55, pose(SX, SY+.3, 0, PUNCH_R, R=(20, 0, 30), el=(110, 120), torso=(2, 0, -16)), 'io'), (.72, pose(SX, SY-.2, 0, PUNCH_R), 'in')],
      fx=[(0, dict(glow=3.), 'io'), (.72, dict(glow=4., air=0.), 'in'), (.73, dict(glow=4., air=.4), 'lin'), (1.5, dict(glow=3.5, air=1.3), 'out')], air=((SX+.5, SY-2.6, 4.5), (0, -1, 0)), fstop=4),
 # 4  far away, the face of the peak gives: a bowl, shock rings, rock thrown out
 dict(n=4, dur=2.5, cam=[(0, ((SX+1.4, SY+5.5, 6.6), 'dent', 12, 0), 'io'), (2.5, ((SX+1.4, SY+5.5, 6.6), 'dent', 9.5, 0), 'io')], focus=6600, debris='dent',
      v=[(0, pose(VX, VY, 0, CALM), 'io')], e=[(0, pose(SX, SY, 0, PUNCH_R), 'io')],
      fx=[(0, dict(dent=0., debt=0., glow=1.5), 'io'), (.45, dict(dent=0., debt=0., glow=1.5), 'io'), (.95, dict(dent=1., debt=.35, glow=1.5), 'out'), (2.5, dict(dent=1., debt=1.2, glow=1.5), 'out')], fstop=11),
 # 5  Veil holds his arm out; the iron band slides off his wrist and drops
 dict(n=5, dur=2.0, cam=[(0, ((-6.5, -9.5, 1.6), 'fit', 40, 2), 'io'), (2.0, ((-6.0, -9.0, 1.4), 'fit', 40, 2), 'io')], fit=(['v_head', 'v_handL', (VX+.6, VY-4.0, 1.9)], .1, (0, 0, .2)),
      v=[(0, pose(VX, VY, 0, CALM), 'io'), (.7, pose(VX, VY, 0, ARM_OUT), 'io'), (1.05, pose(VX, VY, 0, ARM_OUT), 'io'), (1.5, pose(VX, VY, 0, ARM_DIP), 'io')], e=[(0, pose(SX, SY, 0, STAND_), 'io')],
      fx=[(0, {}, 'io')], bandfall=(1.2, 1.6), fstop=1.8),
 # 6  the band lands: the ground blasts, cracks and sinks round them
 dict(n=6, dur=2.5, cam=[(0, ((8.5, VY-12, 10.5), 'fit', 50, 2), 'io'), (.12, ((8.8, VY-12.2, 10.8), 'fit', 50, -1), 'out'), (.3, ((8.5, VY-12, 10.5), 'fit', 50, 2), 'io'), (2.5, ((9.6, VY-12.6, 10.2), 'fit', 50, 2), 'io')], fit=(['v', 'e'], .12),
      v=[(0, pose(VX, VY, 0, ARM_DIP), 'io'), (.5, pose(VX, VY, 0, STAND_, L=(8, 14, 0), head=(14, 0, 0)), 'io')],
      e=[(0, pose(SX, SY, 0, STAND_), 'io'), (.35, pose(SX+.8, SY+.6, -20, STAGGER), 'out'), (1.0, pose(SX+1.0, SY+.6, -10, BRACE), 'io'), (2.5, pose(SX+1.0, SY+.6, -10, BRACE, head=(16, 0, 26), kn=(36, 20)), 'io')],
      fx=[(0, dict(crater=0., dent=1., debt=0.), 'io'), (.35, dict(crater=1., dent=1., debt=.4), 'out'), (2.5, dict(crater=1., dent=1., debt=1.), 'out')], debris='crater', band=((VX+.4, VY-.6, -.3), None, (12, 70, 0)), fstop=5),
 # 7  Veil's punch, too fast to see the wind-up
 dict(n=7, dur=1.5, cam=[(0, ((-10, -7.5, 4.2), 'fit', 40, -4), 'io'), (1.5, ((-9.0, -7.6, 4.0), 'fit', 40, -4), 'io')], fit=(['v', 'v_handL'], .18),
      v=[(0, pose(VX, VY, 0, STAND_, L=(8, 14, 0)), 'io'), (.45, pose(VX, VY+.2, 0, PUNCH_L, L=(20, 20, 0), el=(120, 30), torso=(2, 0, 20)), 'io'), (.55, pose(VX, VY-.2, 0, PUNCH_L), 'in')],
      e=[(0, pose(SX+1.0, SY+.6, -10, BRACE, head=(16, 0, 26), kn=(36, 20)), 'io'), (.6, pose(SX+1.0, SY+.6, -6, BRACE, head=(-8, 0, 6)), 'io')],
      fx=[(0, dict(crater=1., dent=1., air=0.), 'io'), (.55, dict(crater=1., dent=1., air=0.), 'io'), (.56, dict(crater=1., dent=1., air=.4), 'lin'), (1.5, dict(crater=1., dent=1., air=1.1), 'out')], air=('v_handL', (0, -1, 0)), fstop=4),
 # 8  the peak opens: a hole straight through, rock thrown out of it
 dict(n=8, dur=3.0, cam=[(0, ((-1.5, 9, 7.5), (0, -9000, 1550), 27, 0), 'io'), (3.0, ((-1.5, 7.5, 7.3), (0, -9000, 1500), 23, 0), 'io')], focus=40, debris='hole',
      v=[(0, pose(VX, VY, 0, PUNCH_L), 'io')], e=[(0, pose(SX+.8, SY+.6, -20, STAND_, head=(-6, 0, 0)), 'io')],
      fx=[(0, dict(crater=1., dent=1., hole=0., debt=0.), 'io'), (.3, dict(crater=1., dent=1., hole=0., debt=0.), 'io'), (.9, dict(crater=1., dent=1., hole=1., debt=.4), 'out'), (3.0, dict(crater=1., dent=1., hole=1., debt=1.4), 'out')], fstop=8),
 # 9  Veil rises and holds out his hand; Sam bows
 dict(n=9, dur=3.5, cam=[(0, ((2.2, 11, 3.0), 'fit', 40, 0), 'io'), (3.5, ((2.0, 9.6, 3.3), 'fit', 40, 0), 'io')], fit=(['v', 'e'], .08, (0, 0, .3)),
      v=[(0, pose(-3.0, -6.4, 90, STAND_), 'io'), (1.6, pose(-3.0, -6.4, 90, OFFER, up=1.7), 'io'), (3.5, pose(-3.0, -6.4, 90, OFFER, up=1.8), 'io')],
      e=[(0, pose(3.0, -6.2, -90, STAND_), 'io'), (1.2, pose(3.0, -6.2, -90, STAND_), 'io'), (2.4, pose(3.0, -6.2, -90, BOW), 'io')],
      fx=[(0, dict(crater=1., dent=1., hole=1.), 'io')], fstop=3.5),
 # 10 Sam looks up at his master
 dict(n=10, dur=3.0, cam=[(0, ((-5.6, -.6, 8.6), 'fit', 46, 0), 'io'), (3.0, ((-5.0, -.2, 7.6), 'fit', 46, 0), 'io')], fit=(['e', 'v_handL'], .06),
      v=[(0, pose(-3.0, -6.4, 90, OFFER, up=1.8), 'io')],
      e=[(0, pose(3.0, -6.2, -90, BOW), 'io'), (1.4, pose(3.0, -6.2, -90, LOOK_UP), 'io')],
      fx=[(0, dict(crater=1., dent=1., hole=1., glow=1.), 'io')], fstop=1.6),
 # 11 the same frame as the start, now with the scars: it loops
 dict(n=11, dur=2.5, cam=[(0, ((10.6, -10.6, 2.2), 'fit', 30, 1), 'io'), (2.5, ((12.0, -8.6, 2.4), 'fit', 30, -2), 'io')], fit=(['e'], .12, (0, 0, 0)),
      v=[(0, pose(VX, VY+1.5, 0, CALM), 'io')], e=[(0, pose(1.6, -16.0, 124, FLOAT, up=1.7, head=(4, -4, 0)), 'io'), (2.5, pose(1.6, -16.0, 132, FLOAT, up=1.15, head=(-6, 8, 0)), 'io')],
      fx=[(0, dict(crater=1., dent=1., hole=1., glow=.4), 'io')], fstop=2.8),
]

def at(sh, t):
    """the shot dict for local time t, in the form stills.py reads"""
    cam = track(sh['cam'], t); fx = track(sh['fx'], t)
    d = dict(name=f"{sh['n']}", cam=cam, v=track(sh['v'], t), e=track(sh['e'], t), fstop=sh['fstop'], T=3+sh['n']*7+t)
    for k in ('fit', 'focus', 'debris'):
        if k in sh: d[k] = sh[k]
    st = {k: fx[k] for k in ('dent', 'crater', 'hole') if fx.get(k)}
    d['st'] = st; d['glow'] = fx.get('glow', 1.); d['debt'] = fx.get('debt', 1.)
    if 'air' in sh and fx.get('air'): d['air'] = (*sh['air'], fx['air'])
    if 'band' in sh: d['band'] = sh['band']
    if sh['n'] > 6: d['band'] = ((0, 0, -900), None, (0, 0, 0))                    # it stays off: that arm is bare from here on
    if 'bandfall' in sh and t > sh['bandfall'][0]:                                  # slides down the arm and off the hand, then falls freely
        a, b = sh['bandfall']; d['band'] = ('slide', min(1., (t-a)/(b-a))**2, max(0., t-b))
    return d

S, CUT, f = {}, [], 0
for sh in SH:
    n = round(sh['dur']*FPS)
    for i in range(n): S[f+i] = at(sh, i/FPS)
    CUT.append((sh['n'], f, f+n)); f += n
FRAMES = f
