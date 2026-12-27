# The new opening: POWER NIGHT. Takes the place of 1A-1H when OPEN=1. Runs after fx4.py inside shots.py. No bpy at load.
# A girl throws a truck, a boy stops the rain, a runner climbs the drops, and the cleaner has one broken link.
V0 = (0., 7.); PR0 = (0., 0.)                      # Veil's place on the stage, Rosa's place
FR = (3.6, -3.4); GRAV_ = 3.7
AWAY = (0, 40, -30)
def yaw(a, b): from math import atan2, degrees; return degrees(atan2(b[0]-a[0], -(b[1]-a[1])))
def spring(e, k=4., w=6.): return exp(-k*e)*cos(w*e)
def tilt(d):
    from mathutils import Vector; import math; return [math.degrees(a) for a in Vector(d).to_track_quat('Z', 'Y').to_euler()]
def mopat(W, n, b, one=False):
    """the mop stands on the floor at b and goes through his hands"""
    h = W.hand(n, 'r'); g = W.hand(n, 'l'); m = h if one else tuple((x+y)/2 for x, y in zip(h, g)); W.put('mop', b, tilt((m[0]-b[0], m[1]-b[1], m[2]-b[2])))
def fallz(e):
    for a, h, d in ((0, .95, .5), (.5, .25, .45), (.95, .08, .3)):
        if a <= e < a+d: return .1+(h*(1-((e-a)/d)**2) if a == 0 else h*4*((e-a)/d)*(1-(e-a)/d))
    return .1 if e >= 0 else 1.05
LK = (V0[0]+.47, V0[1]-.67, .1)                    # where the link comes to rest
def still_rain(W, n, t, v=11): W.fallrain(n, t, v, (0, 0, -1.2))
# ---- the way up: from the floor to the roof of the truck
TZ = 3.0; ROOF = TZ+2.98
WAY = [(0, -11.8, -1.5, 0), (.42, -9.6, -1.1, 0), (2.45, -3.5, -.25, 5.1), (3.0, -1.7, 0, ROOF)]
def way(t):
    K = WAY; i = 0
    while i+2 < len(K) and K[i+1][0] <= t: i += 1
    a, b = K[i], K[i+1]; u = min(1, max(0, (t-a[0])/(b[0]-a[0]))); return tuple(lp(a[k], b[k], u) for k in (1, 2, 3))
STEP = [(.42+(2.45-.42)*(k+.5)/13) for k in range(13)]
def steps_(W, t, seen=True):
    for k, s in enumerate(STEP):
        p = way(s); e = t-s; q = .10*exp(-max(0, e)*5)*(e > 0); W.put('stp%d' % k, (p[0], p[1]+.16*(-1)**k, p[2]-.09-q+.015*sin(t*2+k)), (0, 0, k*40), (1+.35*exp(-max(0, e)*4)*(e > 0)))
# ---------------------------------------------------------------- the ten shots
NEW = []
def N(i, d, cast, L, fx, do, pts=None, camf=None, eff=None, note='', lit=None):
    q = dict(id=i, d=d, sets=['stadium'], cam=[(0, (0, -9, 1.2), (0, 0, 1.5), 28), (1, (0, -9, 1.2), (0, 0, 1.5), 28)], cast=cast, say=list(L), say0=list(L), fx=list(fx), do=do, note=note, cuts=[])
    if camf: q['camf'] = camf
    if pts: q['pts'] = pts; q['foc5'] = 0
    if lit: q['lit'] = lit
    def do_(W, t, u, do=do): W.set('bus', (0, 60, -40)); do(W, t, u)
    q['do'] = do_; wrap4(q, [eff] if eff else []); NEW.append(q); return q
TH = 1.55
def tz(e): return 1.50+8.2*e-.5*GRAV_*e*e
def f(W, t, u):
    e = t-TH; z = tz(e) if e > 0 else lp(1.36, 1.22, ss(t, .55, 1.2)) if t < 1.25 else lp(1.22, 1.50, ss(t, 1.25, TH)); W.set('truck', (.1, 0, z+.010*sin(t*31)*(e < 0)), (5*sin(t*1.3) if e < 0 else 26*min(1, e/2.4), 1.5*sin(t*1.7) if e < 0 else -13*min(1, e/2), 0 if e < 0 else 16*min(1, e/2.5)))
    W.score('ROSA'); W.rain(t); W.put('drone0', (-3.4+t*.35, -3.2, 3.6), (0, 0, 150)); W.shake = .035*exp(-abs(e)*5); W.light((-1.6, -3.4, .7), 95); W.light((0, -.9, .5), 14, True)
def fx_(W, t):
    e = t-TH; k = ss(t, .2, 1.4)*(1-.7*ss(e, .1, .8)); both(W, 'Rosa', .5+.8*k); hit(W, t, TH, (0, 0, .06), 1.3); E(W, 'mote', p=(0, 0, 1.1), b=(2.2, 2.2, 1.1), v=(0, 0, 1.6), k=.9*k, c=AMB, n=150)
    [E(W, 'arc', p=W.hand('Rosa', d), q=(x, -.2, 1.86), k=1.1*k, c=AMB, n=3, j=.35, s=2.) for d, x in (('r', 2.2), ('l', -2.2)) if e < 0]
N('1J', 5.4, {'Rosa': [(0, 0, 0, 0, 'hold5'), (.5, 0, 0, 0, 'hold5'), (1.2, 0, 0, 0, 'load'), (TH+.12, 0, 0, 0, 'hold5'), (2.6, 0, 0, 0, 'armsup'), (3.3, 0, 0, 0, 'up')]}, [(.25, 'Judge', 'Sixteen years old, and she throws trucks!'), (3.25, 'VO', 'In my city, everyone is born with something.')], [(0, 'crowd'), (0, 'busgroan'), (TH, 'heave'), (TH+.02, 'whoosh'), (TH+.05, 'thud'), (TH+.5, 'cheer')], f,
  camf=lambda t: (keys((0, (1.7, -3.7, .42)), (1.4, (1.5, -3.5, .40)), (2.6, (2.6, -6.4, .45)), (5, (3.1, -7.4, .55)))(t), (.1, 0, 1.5 if t < TH else lp(1.5, .53*tz(t-TH)+.8, ss(t, TH, TH+.7))), keys((0, 21.), (1.4, 22.), (2.6, 16.), (5, 15.5))(t), 2*sin(t*.8)), eff=fx_, note='A girl throws a truck into the sky')
TF = 1.15
def f(W, t, u):
    e = t-TF; z = 7.6-2.0*t*t if e < 0 else TZ+(7.6-2.0*TF*TF-TZ)*spring(e, 3.2, 3.6); k = ss(e, 0, 1.6); W.set('truck', (.1, 0, max(2.55, z)), (lp(24, 0, k), lp(-13, 3, k), 0)); W.score('SOREN'); W.rain(min(t, TF)); W.put('froz', (0, 0, 0) if e > -.04 else FARP, (0, 0, max(0, e)*.35)); W.light((FR[0]-1.6, FR[1]+1.5, 1.7), 60) if t < 1.95 else W.light((FR[0]-1.3, FR[1]-2.2, 1.9), 240)
    if e > .05: W.put('rain', FARP); W.put('rain2', FARP)
    W.shake = .03*exp(-abs(t-TF-.75)*5)*(e > 0)
def fx_(W, t): e = t-TF; both(W, 'Soren', .5+.9*ss(t, .5, TF), .18, ICE_); c = (FR[0], FR[1], 1.2); [E(W, 'wave', p=c, r=.3+11*(1-exp(-e*1.6)), k=1.5*exp(-e*1.8)) if e > 0 else 0]; E(W, 'flash', p=c, k=1.1*exp(-abs(e)*5), r=1.0, c=ICE_); E(W, 'flash', p=(.1, 0, TZ+.3), k=.6*exp(-abs(t-TF-.75)*4), r=2.4, c=ICE_)
SY = yaw(FR, PR0)
N('1K', 5.0, {'Rosa': [(0, 0, 0, 0, 'up'), (2.6, 0, 0, 0, 'up'), (3.3, 0, 0, 40, 'hips')], 'Soren': [(0, *FR, SY, 'relaxed'), (.45, *FR, SY, 'relaxed'), (TF, *FR, SY, 'stop')]}, [(2.2, 'Judge', 'He stopped the rain!')], [(0, 'crowdlow'), (0, 'rain'), (TF, 'freeze'), (TF+.75, 'boomsoft'), (2.6, 'cheer')], f,
  pts=[(0, 1.95, (2.15, -2.35, 1.02), (2.35, -2.45, 1.05), (FR[0], FR[1], 1.42), (FR[0], FR[1], 1.45), 32, 36), (1.95, 5.4, (3.6, -9.0, .45), (-3.4, -8.6, 1.7), (1.4, -1.0, 2.60), (.3, -.6, 2.65), 25, 25)], eff=fx_, note='A boy stops the rain. The truck lies on the hanging drops')
FARP = (0, -9999, 0)
def f(W, t, u):
    W.set('truck', (.1, 0, TZ-.10*exp(-max(0, t-3.0)*4)*(t > 3.0)), (0, 3, 0)); W.score('DASH'); W.put('froz', (0, 0, 0), (0, 0, .5)); steps_(W, t); p = way(t)
    W.shake = .04*exp(-max(0, t-3.0)*6)*(t > 3.0); W.light(add(p, (1.2, -2.4, 1.6)), 200)
def fx_(W, t):
    p = way(t); [tapr(W, t, s, add(way(s), (0, .16*(-1)**k, -.05)), .8, ICE_, .8) for k, s in enumerate(STEP)]; E(W, 'mote', p=add(p, (-.6, 0, .6)), b=(.8, .4, .7), v=(-3, 0, -1.6), k=.9*(t < 2.5), c=ICE_, n=90, s=.8); hit(W, t, 3.0, (-1.7, 0, ROOF+.05), .7, ICE_, floor=ROOF)
def cam_(t):
    p = way(t); o = keys((0, (3.6, -4.3, .55)), (1.2, (2.6, -4.6, .1)), (2.4, (.4, -4.8, .2)), (3.1, (-2.4, -4.6, 1.3)), (4.7, (-3.4, -5.2, 1.9)))(t); return add(p, (o[0], o[1], max(o[2], .35-p[2]))), add(p, keys((0, (.5, 0, .9)), (2.4, (.3, 0, .9)), (3.1, (.4, 0, .8)), (4.7, (.6, 0, .7)))(t)), keys((0, 23.), (2.4, 24.), (4.7, 25.))(t), -4*sin(t*1.3)
N('1L', 4.6, {'Dash': [(0, -11.8, -1.5, 90, 'run', 0), (.42, -9.6, -1.1, 90, 'run', 0), (2.45, -3.5, -.25, 90, 'leap', 5.1), (3.0, -1.7, 0, 90, 'crouch', ROOF), (3.35, -1.7, 0, 80, 'crouch', ROOF), (3.9, -1.7, 0, -30, 'armsup', ROOF)], 'Rosa': [(0, 0, 0, 0, 'up')], 'Soren': [(0, *FR, SY, 'stop')]}, [(3.05, 'Judge', "He's on the roof!")], [(0, 'crowd'), (0, 'run'), (.42, 'dropsteps'), (2.45, 'whoosh'), (3.0, 'thud'), (3.3, 'cheer')], f, camf=cam_, eff=fx_, note='A runner climbs the hanging drops')
RL = .9; TC = 1.75
def f(W, t, u):
    e = t-RL; d = 4.9*max(0, e)**2; W.put('froz', (0, 0, -d), (0, 0, .5)); W.score('DASH'); k = max(1.46, TZ-2.4*max(0, e)**2); W.set('truck', (.1, 0, k-.18*exp(-max(0, t-TC)*5)*(t > TC)), (0, 3*(1-ss(t, RL, TC)), 0)); W.shake = .04*exp(-abs(t-TC)*5)
    if e > .5: W.rain(t)
    s = 1.5*sin(t*2.4); mopat(W, 'Veil', (V0[0]+.9+.22*sin(t*2.4), V0[1]-.72, 0)); W.light((V0[0]+.6, V0[1]-2.6, 2.0), 190)
def fx_(W, t): both(W, 'Rosa', .8); hit(W, t, RL+.62, (-2, -2, .05), .5, ICE_, 1.6); hit(W, t, TC, (0, 0, .06), .9)
def rf(t): return ROOF+max(0, max(1.46, TZ-2.4*max(0, t-RL)**2)-TZ+0)
N('1M', 6.0, {'Dash': [(0, -1.7, 0, 20, 'armsup', ROOF), (RL, -1.7, 0, 20, 'armsup', ROOF), (TC, -1.7, 0, 20, 'crouch', ROOF-1.54), (2.4, -1.7, 0, 20, 'armsup', ROOF-1.54)], 'Rosa': [(0, 0, 0, 0, 'armsup')], 'Soren': [(0, *FR, 20, 'armsup')], 'Veil': [(0, V0[0]+.9, V0[1], 8, 'mop')]}, [(2.15, 'VO', 'Me? I clean the floor. Yes, in the rain.')], [(0, 'crowd'), (RL, 'rainback'), (TC, 'thud'), (TC, 'busgroan'), (3.0, 'mop')], f,
  pts=[(0, 2.05, (-5.0, -5.2, .75), (-4.6, -5.4, .75), (-.9, 0, 4.7), (-.9, 0, 4.0), 24, 25), (2.05, 9, (2.45, -5.6, .66), (2.25, -4.9, .70), (V0[0]+.9, V0[1]-.3, .95), (V0[0]+.9, V0[1]-.3, 1.02), 50, 74)], eff=fx_, lit=lambda W, t, L5: (L5.lamp('back', (V0[0]+2.6, V0[1]+3.2, 3.2), (V0[0]+.9, V0[1], 1.0), 1500, (.30, .74, 1)), L5.lamp('rim', (V0[0]-1.2, V0[1]+3.0, 2.6), (V0[0]+.9, V0[1], 1.0), 900, (1, .22, .50)), L5.lamp('torch1', (V0[0]-2, V0[1]-6, 9), (V0[0]+.9, V0[1], .9), 11000, (1, .86, .66)), L5.lamp('key', (V0[0]-1.4, V0[1]-3.0, 2.4), (V0[0]+.9, V0[1], 1.1), 330, (1, .82, .62))) if t > 2.05 else None, note='Behind them all, the cleaner')
def spot(k=1.): return lambda W, t, L5: (L5.lamp('torch1', (V0[0]-1.5, V0[1]-6, 13), (V0[0], V0[1], .4), 15000*k, (1, .95, .86)), L5.lamp('rim', (V0[0]+1.8, V0[1]+3.4, 3.4), (V0[0], V0[1], 1.0), 820, (.30, .70, 1)), L5.lamp('key', (V0[0]-2.2, V0[1]-3.0, 2.5), (V0[0], V0[1], 1.05), 300*max(k, .5) if k < 2 else 300, (1, .84, .64)))
SP = 2.35; JD = (4.7, 1.8)
def f(W, t, u): W.rain(t); W.score('LAST ONE' if t < SP else 'VEIL'); mopat(W, 'Veil', (V0[0]+.22*sin(min(t, SP+.1)*2.4), V0[1]-.72, 0)); W.hold('list', 'Judge', 'r', (-38, 0, yaw(JD, (3.4, -.6))+180), off=(-.05, -.10, .10)); W.light((JD[0]-1.6, JD[1]-2.2, 1.9), 150) if t < 1.95 else (W.light((V0[0]+1.2, V0[1]-2.6, 2.2), 620*(t > SP)), W.put('beam', V0+(0,)) if t > SP else None)
def fx_(W, t): E(W, 'flash', p=(V0[0]-1.2, V0[1]-4.6, 10.2), k=.5*(t > SP)*(1+exp(-(t-SP)*5) if t > SP else 0), r=.8, c=(.9, .85, .7))
N('1N', 4.8, {'Judge': [(0, *JD, yaw(JD, (3.4, -.6)), 'phone'), (1.95, *JD, yaw(JD, V0), 'phone')], 'Veil': [(0, *V0, 14, 'mop'), (SP+.35, *V0, 14, 'mop'), (SP+1.0, *V0, 14, 'mopup')]}, [(.35, 'Judge', 'One name left.'), (1.75, 'Judge', 'Veil.')], [(0, 'crowdlow'), (0, 'rain'), (SP, 'spoton')], f,
  pts=[(0, 1.95, (3.35, -.05, 1.15), (3.5, .15, 1.17), (JD[0], JD[1], 1.43), (JD[0], JD[1], 1.45), 37, 41), (1.95, 9, (2.6, -1.6, 1.9), (2.0, .4, 1.6), (V0[0]+.1, V0[1], 1.35), (V0[0]+.05, V0[1], 1.15), 32, 52)], eff=fx_, lit=lambda W, t, L5: (spot(6 if t > SP else .3)(W, t, L5), L5.lamp('back', (V0[0]-2.2, V0[1]+3, 3.2), (V0[0], V0[1], 1.1), 1500 if t > SP else 500, (.6, .8, 1))), note='The light finds the man with the mop')
JP = (1.55, V0[1]-.95); JY = yaw(JP, V0); VY_ = yaw(V0, JP)
def f(W, t, u): W.rain(t); W.score('VEIL'); h = W.hand('Veil', 'r'); W.put('mop', (h[0]-.10, h[1]-.10, 0), (-4, 5, 0)); W.hold('list', 'Judge', 'l', (-38, 0, JY+180), off=(-.10, .04, .12)); W.light((V0[0]+2.2, V0[1]-2.6, 1.7), 26) if t < 2.7 else W.light((V0[0]-.6, V0[1]-2.2, 1.9), 40)
N('1O', 6.2, {'Veil': [(0, *V0, VY_-12, 'mop1'), (.5, *V0, VY_-6, 'mop1')], 'Judge': [(0, JP[0]+2.5, JP[1]-1, JY, 'list'), (2.66, JP[0]+2.5, JP[1]-1, JY, 'list'), (2.69, *JP, JY, 'list'), (3.0, *JP, JY, 'list')]}, [(.5, 'Veil', "I'm just here for the floor."), (3.05, 'Judge', 'Everyone shows their power. City rules.')], [(0, 'crowdlow'), (0, 'rain')], f,
  pts=[(0, 2.7, (.62, V0[1]-2.75, 1.18), (.55, V0[1]-2.5, 1.20), (V0[0], V0[1], 1.36), (V0[0], V0[1], 1.40), 40, 45), (2.7, 9, (-.38, V0[1]+1.32, 1.50), (-.30, V0[1]+1.26, 1.48), (JP[0], JP[1], 1.40), (JP[0], JP[1], 1.43), 36, 41)], lit=lambda W, t, L5: (spot()(W, t, L5), L5.lamp('rim', (V0[0]+3.4, V0[1]+1.6, 3.0), (JP[0], JP[1], 1.2), 330, (.45, .70, 1)), L5.lamp('key', (V0[0]-.2, V0[1]-3.2, 2.3), (JP[0], JP[1], 1.3), 270, (1, .82, .62))) if t > 2.7 else spot()(W, t, L5), note="I'm just here for the floor")
DR = 2.0
def f(W, t, u):
    W.rain(t); W.score('VEIL'); e = t-DR; q = min(max(0, e), 1.25); W.put('link', (V0[0]+.32+q*.12, V0[1]-.55-q*.1, fallz(e)), (90 if e > 1.25 else e*420, 0, e*60 if e < 1.25 else 75)) if e > 0 else W.hold('link', 'Veil', 'r', (80, 0, 30))
    if t < DR: W.light((V0[0]+1.4, V0[1]-1.9, 1.5), 34)
def fx_(W, t): p = lambda q: (V0[0]+.32+min(q, 1.25)*.12, V0[1]-.55-min(q, 1.25)*.1, .08); tapr(W, t, DR+.5, p(.5), .5, s=.5); tapr(W, t, DR+.95, p(.95), .9, s=.7)
def lit_(W, t, L5): spot(.8 if t < DR else .3)(W, t, L5); L5.lamp('pass', (LK[0]+.55, LK[1]-.10, .85), (LK[0], LK[1], .05), 13*(t > DR), (1, .80, .55)); L5.lamp('back', (LK[0]-.75, LK[1]-.55, .5), (LK[0], LK[1], .05), 16*(t > DR), (.5, .72, 1))
N('1P', 5.8, {'Veil': [(0, *V0, 20, 'stand'), (.35, *V0, 20, 'stand'), (1.25, *V0, 20, 'open')]}, [], [(DR+.5, 'clink'), (DR+.95, 'clink2')], f,
  pts=[(0, DR+.12, (V0[0]+1.05, V0[1]-1.85, 1.10), (V0[0]+.98, V0[1]-1.70, 1.08), (V0[0]-.02, V0[1]-.25, 1.24), (V0[0]+.05, V0[1]-.30, 1.16), 36, 40), (DR+.12, DR+1.4, (V0[0]+1.45, V0[1]-2.0, .42), (V0[0]+1.35, V0[1]-1.85, .34), (V0[0]+.40, V0[1]-.60, .36), (V0[0]+.44, V0[1]-.66, .14), 45, 52), (DR+1.4, 9, (V0[0]+1.30, V0[1]-1.70, .74), (V0[0]+1.08, V0[1]-1.46, .62), (LK[0]-.02, LK[1], .05), (LK[0]-.02, LK[1], .05), 72, 82)], eff=fx_, lit=lit_, note='One broken link')
def f(W, t, u): W.rain(t); W.score('VEIL ?'); W.put('link', LK, (90, 0, 75)); W.light((LK[0]-1.0, LK[1]-1.5, 1.2), 85) if t < 3.1 else W.light((V0[0]+2.0, V0[1]-2.2, 1.6), 26)
N('1Q', 7.4, {'Veil': [(0, *V0, 26, 'stand'), (4.6, *V0, 34, 'stand')], 'Judge': [(0, *JP, JY+6, 'stand'), (.9, *JP, yaw(JP, LK), 'bend'), (3.3, *JP, yaw(JP, LK), 'bend'), (4.0, *JP, JY, 'stand')]}, [(.8, 'Judge', 'Did that... fall out of your pocket?'), (3.45, 'Veil', "No. That's it. That's my power.")], [], f,
  pts=[(0, 3.1, (LK[0]-.95, LK[1]-.85, .13), (LK[0]-.85, LK[1]-.80, .14), (JP[0]-.25, JP[1]+.02, 1.12), (JP[0]-.32, JP[1]+.02, 1.02), 24, 25), (3.1, 9, (V0[0]+1.05, V0[1]-2.35, 1.10), (V0[0]+.88, V0[1]-1.85, 1.16), (V0[0], V0[1], 1.38), (V0[0], V0[1], 1.42), 40, 47)], lit=spot(), note="That's my power")
CW = {'Rosa': (-3.6, 2.4), 'Soren': (-4.5, 3.0), 'Dash': (-2.8, 1.8)}
def f(W, t, u):
    W.rain(t); W.score('VEIL ?'); up = ss(t, 2.6, 3.1); W.put('link', LK, (90, 0, 75)) if t < 2.65 else W.hold('link', 'Veil', 'r', (80, 0, 30))
    if t < 1.9: W.light((-2.2, 4.4, 1.9), 60)
    else: W.light((V0[0]-.9, V0[1]-2.6, 1.7), 30)
N('1R', 6.0, {**{n: [(0, *p, yaw(p, V0), y0), (.8, *p, yaw(p, V0)+a, y1)] for (n, p), y0, y1, a in zip(CW.items(), ('bend', 'clap', 'point'), ('hips', 'relaxed', 'cross'), (0, 14, -10))}, 'Veil': [(0, *V0, 30, 'stand'), (1.6, *V0, 30, 'stand'), (2.6, V0[0]+.05, V0[1]-.12, 36, 'pick'), (3.4, *V0, VY_, 'stand')], 'Judge': [(0, *JP, JY, 'hips'), (4.9, *JP, JY, 'hips'), (5.5, JP[0]+.25, JP[1]-.2, JY, 'down')]}, [(3.45, 'Veil', "You're standing on the wet part.")], [(0, 'biglaugh'), (2.65, 'clinksoft')], f,
  pts=[(0, 1.9, (-1.9, 4.9, 1.05), (-1.75, 5.1, 1.05), (-3.75, 2.2, 1.18), (-3.75, 2.2, 1.18), 31, 33), (1.9, 9, (-1.55, V0[1]-2.5, .82), (-1.30, V0[1]-2.6, 1.0), (.72, V0[1]-.45, 1.20), (.78, V0[1]-.45, 1.26), 31, 34)], lit=lambda W, t, L5: spot()(W, t, L5) if t > 1.9 else None, note='The whole city laughs. He cleans')
T1, T2, T3 = 5.0, 5.9, 7.35                         # the drops tremble, hang as a link, fall
def oval_(k, n=24):
    """24 points of a chain link, upright, one gap"""
    R, H = .078, .085; P = 2*pi*R+4*H; g = .075; s = g/2+(P-g)*k/(n-1)   # starts just above the gap in the right side
    if s < H: return R, s
    s -= H
    if s < pi*R: return R*cos(s/R), H+R*sin(s/R)
    s -= pi*R
    if s < 2*H: return -R, H-s
    s -= 2*H
    if s < pi*R: return -R*cos(s/R), -H-R*sin(s/R)
    return R, -H+s-pi*R
def f(W, t, u):
    W.score('VEIL ?' if t < 3.4 else ''); mopat(W, 'Veil', (V0[0]-1.2*0+(-1.05 if t > 3.4 else 0)+.24*sin(t*2.4), V0[1]+(1.75 if t > 3.4 else .75), 0)); W.rain(t) if t < 3.4 else None
    if t < 3.4: W.light((V0[0]-1.5, V0[1]-2, 1.7), 120)
    else:
        W.light((LK[0]-.9, LK[1]+1.4, .9), 2.5)
        for k in range(24):
            x, z = oval_(k); g = ss(t, T2-.75+.02*k, T2+.02*k); fl = max(0, t-T3-.012*k); r = .10+.26*((k*7) % 11)/11; a = k*2.4; tr = .006*ss(t, T1, T1+.5)*sin(t*47+k*1.9)*(1-g*.8)
            p0 = (LK[0]+cos(a)*r, LK[1]+sin(a)*r*.7, .012); p1 = (LK[0]+x*.97, LK[1]+x*.20, .235+z); h = [lp(i, j, g) for i, j in zip(p0, p1)]; W.put('td%d' % k, (h[0]+tr, h[1], max(.010, h[2]+abs(tr)*1.5-4.9*fl*fl)), (0, 0, 0), 1 if t < T3+.4 else 1)
def fx_(W, t):
    if t > 3.4: g = ss(t, T2-.3, T2+.3)*(1-ss(t, T3, T3+.15)); E(W, 'flash', p=(LK[0], LK[1], .27), k=.30*g, r=.22, c=GLD); E(W, 'wave', p=(LK[0], LK[1], .02), r=.1+.7*((t-T1) % .8), k=.25*ss(t, T1, T1+.3)*(t < T3)); hit(W, t, T3+.2, (LK[0], LK[1], .02), .12, GLD, .3)
def lit_(W, t, L5):
    if t > 3.4: L5.lamp('pass', (LK[0]+.8, LK[1]-.5, .7), (LK[0], LK[1], .2), 2.2, (1, .80, .55)); L5.lamp('back', (LK[0]-.6, LK[1]+1.1, .8), (LK[0], LK[1], .2), 6, (.5, .72, 1))
    else: spot(.5)(W, t, L5); L5.lamp('back', (V0[0]-2.4, V0[1]+3.2, 2.8), (V0[0], V0[1], 1.1), 900, (.25, .72, 1)); L5.lamp('key', (V0[0]+2.8, V0[1]+1.5, 2.2), (V0[0], V0[1], 1.1), 260, (1, .66, .34))
N('1S', 8.0, {'Veil': [(0, *V0, 180, 'mop'), (3.4, *V0, 180, 'mop'), (3.42, V0[0]-1.05, V0[1]+1., 172, 'mop')]}, [(.4, 'VO', 'So I took the job nobody wants.'), (3.7, 'VO', 'I became a carrier.')], [(.6, 'mop'), (2.6, 'mop'), (T1-.1, 'tremble'), (T3+.2, 'dripfall')], f,
  pts=[(0, 3.4, (-1.9, .2, 1.15), (-2.7, -2.0, 2.0), (1.5, 9, 1.9), (1.7, 9, 2.2), 28, 26), (3.4, 9, (LK[0]+.35, LK[1]-1.32, .20), (LK[0]+.28, LK[1]-1.10, .21), (LK[0]-.06, LK[1], .20), (LK[0]-.04, LK[1], .24), 46, 50)], eff=fx_, lit=lit_, note='Only we see it: the water knows the link')
drop('1A', '1B', '1C', '1D', '1E', '1F', '1G', '1H'); SH[:0] = NEW
q = next(x for x in SH if x['id'] == '3B')
for k in ('say', 'say0'):
    if k in q: q[k] = [(s, w, "You're the broken chain guy!" if 'point nine' in l else l) for s, w, l in q[k]]
ACTS = {'1J': 'Rosa=firm>2.4:laugh', '1K': 'Soren=firm>2.6:smile Rosa=shock>2.6:smile', '1L': 'Dash=firm>3.4:laugh', '1M': 'Dash=laugh Rosa=laugh Soren=smile', '1N': 'Judge=calm', '1O': 'Judge=firm', '1Q': 'Judge=worry>3.6:shock', '1R': 'Rosa=laugh Soren=laugh Dash=laugh Judge=firm>5:shock'}
