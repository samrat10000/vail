"""SKYBREAK shots. Chest at the origin. Camera convention as moonfall/film/shots.py: yaw 0 looks along -Y, screen right is -X."""
import sys, os
from math import sin, cos, pi, radians
from pathlib import Path
MF = Path(__file__).resolve().parents[2]/'moonfall/film'          # inside the skill
if not (MF/'tex/noise3.npy').exists() or os.environ.get('VAIL_ENGINE'): MF = Path(os.environ.get('VAIL_ENGINE') or Path.home()/'.claude/skills/vail/engine')/'moonfall/film'          # this folder was copied into a project
sys.path.append(str(MF))
from shots import cam, SHOTS, basis
FPS = 24
def pose(L, R, legs=(2, 5), kick=(0, 0), head=0, twist=(0, 0, 0)): return dict(L=L, R=R, legs=legs, kick=kick, head=head, twist=twist)
# pose angles are (pitch forward, spread). 180 forward = straight overhead, along the flight line.
PUNCH = pose((184, -2), (-26, 11), (2, 5), (-4, 15), -40, (0, 0, -14))
BASE = dict(sun=(42, 64), cone=0, wisp=1, cover=.45, hole=0, hc=(0, 0), hr=380, core=.35, speed=95, t=1.0, ev=.70, trail=0, alt=0, storm=0, cs=1, spray=0, fire=0, M=(0, 0, 0), Mr=1, Md=(0, 0, -1), flash=0, spin=0, rg=(0, 0, 1, 0))
# heading 0 flies away from camera, 180 towards it. climb 90 = upright. dir = (elevation, azimuth) of travel when it is not head first.
FLY = {
 1: dict(name='the-fall', cam=cam((-.1, 3.6, 8.4), -66, 66, roll=9), heading=176, climb=168, bank=-12, pose=pose((62, 34), (74, 26), (9, 14), (22, 8), 8), dir=(-88, 0),
         sun=(48, 120), wisp=1.6, trail=0, core=.02, cover=.30, alt=-60, ev=.55),
 2: dict(name='the-thread', cam=cam((.5, 3.7, -.7), 10, 36, yaw=7, roll=-20), track=('Arm_R', (0, 0, -1.62)), heading=78, climb=14, bank=8, pose=PUNCH, macro=1, focus=3.55, fstop=.5,
         sun=(40, 130), wisp=.6, blur=26),
 3: dict(name='the-stop', cam=cam((.5, 5.6, -1.2), 13, 58, roll=3), heading=176, climb=86, bank=0, pose=pose((12, 24), (8, 26), (6, 9), (4, -4), 9), dir=(88, 0),
         sun=(46, 60), cone=.5, wisp=.4, core=1.5, blur=3),
 4: dict(name='sonic-launch', cam=cam((0, 22, -12), 33, 64, roll=-6), heading=-12, climb=82, bank=30, pose=PUNCH, sun=(44, 78), cone=0, cs=2.4, trail=.5, wisp=0, cover=.60, hc=(0, -70), hr=150, core=.3, ev=.64, speed=1),
 5: dict(name='the-chase', cam=cam((.3, 9.6, -2.6), 14, 76, roll=8), heading=122, climb=13, bank=58, pose=pose((182, 0), (-12, 10), (2, 6), (-3, 10), -38, (0, 0, -10)), sun=(40, 112), cone=0, trail=.2, cover=.60),
 6: dict(name='sky-flight', cam=cam((.1, 7.0, -3.1), 19.5, 80, yaw=-1, roll=-12), heading=-160, climb=24, bank=22, pose=PUNCH, cone=1, hole=.5, hc=(-60, -423), core=.5, ev=.68, trail=.45),
 7: dict(name='sea-splitter', cam=cam((-.1, 8.6, -1.5), 4, 82, roll=8), heading=-177, climb=5, bank=26, pose=PUNCH, sun=(30, 52), spray=.4, alt=-1496, wisp=0, cover=.4, speed=40),
 8: dict(name='storm-run', cam=cam((-.5, 8.6, -6.6), 39, 70, roll=8), heading=156, climb=52, bank=20, pose=PUNCH, sun=(50, 70), storm=1, cover=.66, trail=.7, cone=.5, flash=.04, core=.9, ev=1.25),
 9: dict(name='above-it-all', cam=cam((1.5, 25, 1.8), -1, 56), heading=-8, climb=90, bank=0, pose=pose((6, 22), (2, 24), (4, 8), (6, -5), -6), dir=(88, 0), sun=(9, -13), alt=640, wisp=0, cover=.56, ev=.72),
 10: dict(name='the-meteor', cam=cam((0, 34, -3), 17, 62, roll=-3), heading=6, climb=90, bank=0, pose=pose((-4, 20), (2, 18), (5, 7), (4, -4), -22), dir=(88, 0), sun=(52, -60), alt=640, wisp=0, cover=.56, ev=.60,
         M=(16, -240, 138), Mr=82, Md=(-.22, .74, -.63), fire=1),
 11: dict(name='six-chains', cam=cam((-2.6, 13.5, -3.6), 26, 74, roll=7), heading=8, climb=76, bank=0, pose=pose((128, 22), (128, 22), (10, 16), (-16, 14), -28), dir=(88, 0), sun=(52, -60), alt=640, wisp=.5, cover=.56, ev=.60,
          M=(-7, -78, 52), Mr=25, Md=(-.1, .80, -.59), fire=1, chains=1, core=1.),
 12: dict(name='skybreak', cam=cam((-1.2, 6.2, -1.0), 7, 88, yaw=-4, roll=-12), heading=170, climb=12, bank=20, pose=pose((169, -14), (-30, 14), (4, 6), (-6, 18), -52, (0, 0, -22)), sun=(50, -60), alt=640, wisp=.3, cone=0, cover=.5, ev=.60,
          M=(0, -30, 2), Mr=17, Md=(0, .9, -.1), fire=1, burst=1, core=1.1, trail=0),
}
DUR = {1: 2, 2: 2, 3: 2, 4: 2, 5: 3, 6: 2, 7: 2, 8: 3, 9: 2, 10: 3, 11: 3, 12: 2, 13: 2}        # 30 s, shot 13 is shot 1 picked up two seconds earlier
REF = {1: .9, 2: 1, 3: 1.1, 4: 1.15, 5: .7, 6: 1, 7: 1, 8: 1.02, 9: 1.2, 10: 1.6, 11: 1.6, 12: .8, 13: 1}
START = {n: sum(DUR[k] for k in range(1, n)) for n in DUR}
STRIKES = ((.22, 3, .33), (1.0, 8, 1.), (1.72, 5, .45), (2.42, 12, .85))                            # time, seed, force
def ease(s, a, b): t = min(1, max(0, (s-a)/(b-a))); return t*t*(3-2*t)
def out(s, a, b): t = min(1, max(0, (s-a)/(b-a))); return 1-(1-t)**3
def mix(a, b, t): return a+(b-a)*t
def strike(s):
    """lightning level now: hits hard, stutters once, dies"""
    return max([0]+[k*(min(1, 1.5*2.718**(-(s-t)*7))*(1 if (s-t) < .07 or (s-t) > .12 else .35)) for t, _, k in STRIKES if 0 <= s-t < .7])
def at(n, s):
    """Everything about shot n at s seconds. fly = distance covered through the air, alt = height, both in block units."""
    if n == 13: c = at(1, s-2); c['n'] = 113; c['T'] = s+1; return c
    c = dict(BASE, **FLY[n], n=100+n, s=s, T=s+3, wind=1.); c['macro'] = FLY[n].get('macro', 0); c['still_alt'] = c['alt']
    k = dict(c['cam']); x, y, z = k['pos']; P = dict(c['pose']); sh = .0; c['fly'] = c['speed']*20+95; v = 0; w = lambda f, p=0: sin(s*f+p)
    def arm(key, dp, ds): P[key] = (P[key][0]+dp, P[key][1]+ds)
    if n == 1:
        u = s-.9; v = 130; c['fly'] += v*u; c['alt'] = -60-26*u; k['roll'] = 9-7*u; m = 1+.10*u; x, y, z = x*m, y*m, z*m; c['heading'] += 7*u; c['bank'] += 9*u; c['climb'] += 3*sin(s*1.6)
        arm('L', 5*sin(s*2.1), 4*sin(s*1.7+1)); arm('R', 5*sin(s*1.9+2), 4*sin(s*2.3)); P['kick'] = (22+5*sin(s*2.2), 8+6*sin(s*1.8+1))
    elif n == 2:
        u = s/2; x += mix(.12, -.10, u); z += mix(.25, -.12, u); y += mix(.35, -.45, ease(s, 0, 2)); c['focus'] = y-.15; v = 260; c['fly'] += v*s; k['roll'] += 5*u; c['bank'] += 2.5*w(5); c['climb'] += 1.2*w(9, 1); sh = .004
    elif n == 3:
        g = ease(s, 0, .62); v = 210*(1-g); c['fly'] -= 105*min(s, .62)*2*(1-.5*g); b = out(s, .62, 1.0); y = mix(8.2, 5.6, ease(s, .15, 1.7)); z = mix(1.2, -1.2, ease(s, 0, .8)); k['pitch'] = mix(-6, 13, ease(s, 0, .8))
        c['alt'] = 40*(1-g); c['core'] = .03+1.5*b*(1+.5*2.718**(-max(0, s-.62)*6)); c['climb'] = mix(118, 86, g); P['L'] = (mix(96, 12, g), mix(40, 24, g)); P['R'] = (mix(104, 8, g), mix(34, 26, g)); P['head'] = mix(26, 9, g); P['kick'] = (mix(34, 4, g), mix(18, -4, g))
        c['cone'] = 0; c['rg'] = (-.4, 3+34*out(s, .62, 1.9), 1.1+3.2*out(s, .62, 1.9), .8*b*(1-ease(s, 1.0, 1.9))); sh = .012*(1-ease(s, .62, 1.3)) if s > .62 else .003
    elif n == 4:
        g = max(0, s-.42); d = 150*g*g*.62+26*g; c['d'] = d; f = .66; y = 22+d*.10; z = -12-d*(1-f); k['pitch'] = 33+14*(1-2.718**(-d/30)); c['alt'] = d*1.0; v = 60 if g else 0; c['climb'] = mix(88, 82, ease(s, .3, .6)); pr = ease(s, .16, .5)
        P['L'] = (mix(-30, 184, pr), mix(16, -2, pr)); P['kick'] = (mix(-26, -4, pr), mix(34, 15, pr)); P['head'] = mix(8, -40, pr); c['trail'] = .9*min(1, g*4); c['rg'] = (-d-2.5, 2+46*out(s, .42, 2.0), 1.4+5*out(s, .42, 2.0), .40*min(1, g*12)*(1-ease(s, 1.0, 1.8)))
        c['hole'] = 2.2*ease(s, .85, 1.25); c['hr'] = mix(30, 165, out(s, .85, 2.0)); c['fly'] += 8*s; sh = .010*ease(s, .40, .44)*(1-ease(s, .5, 1.5))
    elif n == 5:
        v = 430; c['fly'] += v*s; r = ease(s, 1.35, 2.35); c['bank'] += 8*sin(s*1.9)+360*r; m = mix(1.22, .90, ease(s, 0, 1.2))+.16*sin(pi*r); x, y, z = x*m, y*m, z*m; x -= .5*ease(s, 0, 3); k['roll'] += 5*sin(s*1.5); c['climb'] += 3*w(2.2); c['cone'] = .8*sin(pi*r); sh = .004
    elif n == 6:
        v = 330; c['fly'] += v*(s-1); y = mix(8.6, 6.3, ease(s, 0, 2)); z = mix(-3.6, -2.9, s/2); k['roll'] += 6*(s-1); c['bank'] += 7*sin(s*2.2-2.2); c['climb'] += 1.5*w(3, -3); c['cone'] = 1+.15*w(17); c['hc'] = (-60+57*.6*(s-1), -423+v*.35*(s-1)); sh = .005
    elif n == 7:
        v = 150; c['fly'] += v*s; c['bank'] += 12*sin(s*1.8+.3)-4; x += mix(-.8, -.3, ease(s, 0, 2)); k['roll'] += 7*sin(s*1.8-.6); y = mix(9.0, 7.6, s/2); c['climb'] += 2*w(3); sh = .006
    elif n == 8:
        v = 300; c['fly'] += v*s; c['alt'] = 40*s; l = strike(s); c['flash'] = .03+.55*l; c['bolt'] = l; r = ease(s, 1.45, 2.25); c['bank'] += 360*r+8*w(2); m = mix(1.12, .92, ease(s, 0, 3)); x, y, z = x*m, y*m, z*m; k['roll'] += 5*w(1.7); c['cone'] = .25+.5*sin(pi*r); sh = .005+.012*l
    elif n == 9:
        g = out(s, 0, 1.25); c['alt'] = mix(556, 640, g); v = 5; c['fly'] += v*s; y = mix(18, 27, ease(s, 0, 2)); z = mix(-2.4, 1.8, g); k['pitch'] = mix(7, -1, g); arm('L', mix(40, 0, g), mix(26, 0, g)+2*w(2)); arm('R', mix(36, 0, g), mix(26, 0, g)-2*w(2)); P['head'] = mix(-24, -6, g); c['wisp'] = .9*(1-ease(s, .2, 1.1)); c['trail'] = .5*(1-ease(s, .1, 1.2))
    elif n == 10:
        u = mix(1.75, .92, ease(s, 0, 3)**.9 if s > 0 else 0); X, Y, Z = c['M']; c['M'] = (X*u, Y*u, Z*u**.8+6*(1-u)); y = mix(40, 29, ease(s, 0, 3)); v = 3; c['fly'] += v*s; c['spin'] = .16*s; P['head'] = mix(4, -26, ease(s, .3, 1.2)); c['pose_wind'] = 1; pr = ease(s, 2.0, 2.7); arm('L', 70*pr, 4*pr); arm('R', 70*pr, 4*pr)
        c['core'] = .3+.8*ease(s, 2.1, 2.8); sh = .0012+.006*ease(s, .8, 3)
    elif n == 11:
        c['snare'] = out(s, .12, .62); t = ease(s, .62, .95); c['taut'] = t; pull = ease(s, 1.55, 2.7); X, Y, Z = c['M']; u = mix(1.14, 1.0, out(s, 0, .95))-.36*pull; c['M'] = (X*u, Y*u, Z*u); c['spin'] = .16*s+.5*pull
        P['L'] = (mix(128, 74, pull)-10*t, 22+8*pull); P['R'] = (mix(128, 74, pull)-10*t, 22+8*pull); P['kick'] = (mix(-16, -34, pull), mix(14, 30, pull)); c['climb'] = mix(76, 104, pull); P['head'] = mix(-28, -14, pull); v = 2; c['fly'] += v*s
        y = mix(14.6, 12.0, ease(s, 0, 3)); k['roll'] += 5*(s/3-.5); c['core'] = .8+.9*pull; c['rg'] = (-.5, 2+30*out(s, .80, 2.0), 1+3*out(s, .80, 2.0), .55*ease(s, .78, .84)*(1-ease(s, 1.2, 2.)));  sh = .002+.013*ease(s, .80, .84)*(1-ease(s, .9, 1.5))+.007*pull
    elif n == 12:
        g = out(s, 0, 1.2); c['blow'] = .18+1.0*g+.22*s; y = mix(11., 5.3, ease(s, 0, 1.2))-2.3*ease(s, 1.45, 1.98); z = mix(-1.6, -.9, ease(s, 0, 1.2))+.75*ease(s, 1.4, 1.98); x += .9*ease(s, 1.4, 1.98)*-1; k['roll'] = mix(-22, -6, ease(s, 0, 1.6)); v = 120; c['fly'] += v*s; c['fire'] = .75*(1-ease(s, .15, 1.2)); c['Mr'] = 17*(1+.5*g)
        c['core'] = 1.1+.9*2.718**(-s*4); c['rg'] = (-14, 6+90*out(s, 0, 1.6), 3+8*out(s, 0, 1.6), 3*(1-ease(s, .5, 1.6))); c['white'] = 2.4*2.718**(-s*13); sh = .016*(1-ease(s, .05, 1.1))+.003
    c['v'] = v; hx, hz = sh*(sin(s*41)+.6*sin(s*67+1)), sh*(cos(s*37)+.6*sin(s*59+2)); k['yaw'] += hx*28.6; k['pitch'] += hz*28.6; k['pos'] = (x, y, z); c['cam'] = k; c['pose'] = P; return c
def vec(el, az):
    """unit vector, azimuth measured like camera yaw"""
    el, az = radians(el), radians(az); return (-sin(az)*cos(el), -cos(az)*cos(el), sin(el))
def travel(c):
    if 'dir' in c: return vec(*c['dir'])
    a, e = radians(c['heading']), radians(c['climb']); return (sin(a)*cos(e), -cos(a)*cos(e), sin(e))

C6 = cam((.4, 9.6, -2.6), 13, 70, roll=6); T = dict(cam=C6, sun=(40, 112), cone=0, wisp=0, trail=0, cover=.52, heading=128, climb=13, bank=52)
P_ = {
 21: ('rocket-punch', pose((182, 6), (-34, 16), (3, 9), (-30, 22), -52, (0, 0, -24)), {}),
 22: ('double-fist', pose((176, -10), (176, -10), (3, 6), (-8, 16), -48), dict(bank=40)),
 23: ('swept-wings', pose((-42, 26), (-42, 26), (4, 7), (-6, 14), -56), dict(bank=42)),
 24: ('falcon', pose((24, 84), (24, 84), (14, 16), (-14, -4), -50), dict(bank=34)),
 25: ('dive-bomb', pose((172, 8), (-52, 30), (4, 12), (-34, 26), -58, (0, 0, -16)), dict(heading=152, climb=-38, bank=22, cam=cam((.6, 7.6, -7.4), 43, 70, roll=10))),
 26: ('air-sprint', pose((-58, 24), (104, 12), (4, 8), (-40, 66), -24, (0, 0, 18)), dict(climb=42, bank=30)),
 27: ('flying-kick', pose((-48, 34), (58, 40), (4, 10), (84, -30), 14, (0, 0, 16)), dict(climb=118, bank=24)),
 28: ('air-drift', pose((128, 46), (-30, 62), (16, 24), (-26, 34), -20, (0, 0, -26)), dict(climb=58, bank=64)),
}
for k_, (nm, p_, ov) in P_.items(): FLY[k_] = dict(T, name=nm, pose=p_, **{}) | ov; DUR[k_] = 1; REF[k_] = .5
S_ = dict(T, cam=cam((-3.0, 14.0, -8.5), 30, 76, roll=8), cover=.34, heading=116, climb=20, bank=52, pose=P_[21][1])
for i_, nm in enumerate(('ribbons', 'rocket-smoke', 'spiral', 'shock-cone', 'star-energy', 'smoke-rings')): FLY[31+i_] = dict(S_, name=nm, sm=i_+1); DUR[31+i_] = 1; REF[31+i_] = .5

# P1 snaps into P3. Short wind-up, five-frame whip with overshoot, then a boost.
FLY[41] = dict(S_, name='snap', sm=2, cam=cam((-2.0, 11.6, -7.0), 30, 74, roll=8)); DUR[41] = 2; REF[41] = .85
_at = at
def back_out(t, k=1.5): t = min(1, max(0, t)); return 1+(k+1)*(t-1)**3+k*(t-1)**2
def snap(c, s, t0, a=21, b=23, d=.22):
    """blend pose a into pose b, returns boost amount"""
    A, B = P_[a][1], P_[b][1]; w = ease(s, t0-.16, t0)*(1-ease(s, t0, t0+.08)); u = back_out((s-t0)/d); g = lambda x, y: tuple(mix(i, j, u) for i, j in zip(x, y)); lag = back_out((s-t0-.05)/(d+.06))
    P = dict(L=g(A['L'], B['L']), R=g(A['R'], B['R']), legs=g(A['legs'], B['legs']), kick=tuple(mix(i, j, lag) for i, j in zip(A['kick'], B['kick'])), head=mix(A['head'], B['head'], lag), twist=g(A['twist'], B['twist']))
    P['L'] = (P['L'][0]+9*w, P['L'][1]); P['R'] = (P['R'][0]-12*w, P['R'][1]+6*w); P['kick'] = (P['kick'][0]-16*w, P['kick'][1]+18*w); c['pose'] = P
    return ease(s, t0, t0+.12)*(1-.55*ease(s, t0+.2, t0+1.0))
def at(n, s):
    c = _at(n, s)
    if n == 42:
        b = snap(c, s, .85); k = c['cam']; x, y, z = k['pos']; c['rip'] = min(1, max(0, (s-.85)/1.05))**.8; c['v'] = 260; c['fly'] += 260*s+200*max(0, s-.85)*.8
        c['alt'] = mix(-176, -192, ease(s, 0, .85)); m = mix(1.22, .98, ease(s, 0, .85))+.22*b; sh = .002+.014*b*(1-ease(s, 1.05, 1.7)); k['pos'] = (x*m+.5*(s-1), y*m, z*m+1.6*ease(s, .85, 2.2)); k['fov'] += 8*b; k['roll'] = mix(5, -9, ease(s, .5, 1.6))
        k['pitch'] += -4*ease(s, .85, 2.2)+28*sh*(cos(s*37)+.6*sin(s*59)); k['yaw'] += 28*sh*(sin(s*41)+.6*sin(s*67)); c['bank'] += 6*sin(s*2.4)-26*ease(s, .74, .98)+26*ease(s, .98, 1.6); c['heading'] += 5*sin(s*1.4)
        p = c['pose']; w = sin(s*23)*1.3; p['L'] = (p['L'][0]+w, p['L'][1]); p['R'] = (p['R'][0]-w, p['R'][1]); p['kick'] = (p['kick'][0]+3*sin(s*6), p['kick'][1]+3*sin(s*6+2)); c['core'] = .4+1.1*b; return c
    if n != 41: return c
    b = snap(c, s, .80); k = c['cam']; x, y, z = k['pos']; h = b
    c['v'] = 300+260*b; c['fly'] += 300*s+260*max(0, s-.8)*.75; c['bank'] = 52+5*sin(s*2.6)-30*ease(s, .72, 1.0)+18*ease(s, 1.0, 1.9); c['heading'] += 6*sin(s*1.5); c['climb'] += 8*ease(s, .8, 1.3)+1.5*sin(s*7)
    p = c['pose']; w = sin(s*23)*1.3; p['L'] = (p['L'][0]+w, p['L'][1]+1.2*sin(s*17)); p['R'] = (p['R'][0]-w, p['R'][1]+1.2*sin(s*19)); p['kick'] = (p['kick'][0]+3*sin(s*6), p['kick'][1]+3*sin(s*6+2))
    m = mix(1.06, .92, ease(s, 0, .8))+.16*b; sh = .002+.011*b*(1-ease(s, 1.0, 1.6)); k['pos'] = (x*m, y*m, z*m); k['fov'] = k['fov']+9*b; k['roll'] += 6*(s-1); k['yaw'] += 28*sh*(sin(s*41)+.6*sin(s*67)); k['pitch'] += 28*sh*(cos(s*37)+.6*sin(s*59))
    c['core'] = .35+1.1*b; c['rg'] = (-3.5, 1.5+26*out(s, .8, 1.5), .7+2*out(s, .8, 1.5), .55*ease(s, .8, .84)*(1-ease(s, 1.05, 1.45)))
    return c

N_ = dict(T, cover=.36, heading=116, climb=20, bank=40, pose=P_[23][1], cam=cam((-2.2, 10.8, -6.4), 29, 76, roll=8), core=.9)
for i_, (nm, m_) in enumerate((('air-bend', 9), ('light-echo', 10), ('red-line', 7))): FLY[52+i_] = dict(N_, name=nm, sm=m_); DUR[52+i_] = 1; REF[52+i_] = .5
FLY[51] = dict(T, name='cloud-split', sm=8, sun=(30, 70), cover=.50, alt=-192, heading=172, climb=15, bank=14, pose=P_[23][1], cam=cam((.5, 8.4, 3.2), -13, 80, roll=-7), core=.9); DUR[51] = 1; REF[51] = .5; FLY[42] = dict(FLY[51], name='rip', ev=.80, heading=170, climb=24, bank=16, cover=.60, cam=cam((.4, 8.8, 3.0), -12, 80, roll=-7)); DUR[42] = 2.5; REF[42] = 1.6


# 60 overdrive: one eight-second take. Every beat is faster than the one before.
from functools import lru_cache
AZ = 2
P_[21] = ('rocket-punch', pose((181, 3), (-30, 17), (1, 5), (-12, 14), -50, (0, 0, -20)), {})
FLY[60] = dict(BASE, name='overdrive', fwd=1, sm=11, dir=(0, AZ), cam=cam((.5, 8.6, 5.3), -17, 66), sun=(44, 128), cone=0, wisp=0, trail=0, cover=.50, heading=-AZ, climb=20, bank=0, pose=P_[21][1], ev=.70); DUR[60] = 8; REF[60] = .8
SNAP, FLASH, BALL, NEG, GOLD, WHITE, CALM = 3.3, 4.45, 5.2, 5.8, 6.85, 7.5, 8.0
def speed60(s): return 240+260*ease(s, .6, 2.6)+520*ease(s, SNAP, SNAP+.3)+500*ease(s, FLASH, BALL)
@lru_cache(None)
def dist60(k): return 0. if k <= 0 else dist60(k-1)+speed60((k-.5)/96)/96
def fly60(s): k = int(s*96); return dist60(k)+(s-k/96)*speed60(s) if s > 0 else 0.
for _k in range(0, 1100, 100): dist60(_k)
def shake(k, s, a): k['yaw'] += 28*a*(sin(s*41)+.6*sin(s*67)); k['pitch'] += 28*a*(cos(s*37)+.6*sin(s*59))
def alive(c, s, a=1.): w = sin(s*23)*1.2*a; p = c['pose']; p['L'] = (p['L'][0]+w, p['L'][1]+a*sin(s*17)); p['R'] = (p['R'][0]-w, p['R'][1]+a*sin(s*19)); p['kick'] = (p['kick'][0]+3*a*sin(s*6), p['kick'][1]+3*a*sin(s*6+2))
_at2 = at
def at60(c, s):
    k = c['cam']; x, y, z = k['pos']; c['fly'] = 400+fly60(s); c['v'] = speed60(s); up = ease(s, 1.5, 2.9); b = snap(c, s, SNAP) if s < NEG else (snap(c, s, GOLD, 23, 21), 0)[1]
    tun = 1. if s >= NEG else 0.; c['tun'] = tun; c['gold'] = ease(s, GOLD-.05, GOLD+.35); rising = ease(s, 1.4, 1.8)*(1-ease(s, 2.45, 2.9)); orb = ease(s, SNAP-.10, SNAP+.62)*(1-tun)
    c['alt'] = mix(-70, 574, up); c['cover'] = mix(.50, .64, ease(s, 1.9, 2.4))
    c['climb'] = 9+30*rising+2*sin(s*2.1)+27*orb; c['heading'] = -AZ+4*sin(s*1.3)
    c['bank'] = 9*sin(s*1.7)+360*ease(s, .35, 1.15)-24*ease(s, SNAP-.14, SNAP+.04)+24*ease(s, SNAP+.1, SNAP+.8)+360*ease(s, NEG+.2, NEG+1.0)+360*ease(s, GOLD, GOLD+.45); alive(c, s)
    c['rip'] = min(1, max(0, (s-SNAP+.02)/.95))**.8 if s < NEG else 0; wide = b*ease(s, SNAP, SNAP+.2)
    m = mix(1.14, 1.02, ease(s, 0, 3.2))*(1-tun)+1.02*tun; sh = .0025+.004*rising+.011*wide*(1-ease(s, SNAP+.2, SNAP+.9))+.010*ease(s, BALL-.1, BALL)*(1-ease(s, NEG+.3, NEG+.8))+.003*tun
    th = radians(180*orb); R_ = y*m*mix(1, 1.04-.14*ease(s, FLASH, BALL), orb)+2.2*sin(pi*orb); px_, pz = x*m*cos(s*.5)*(1-orb), mix(z*m-3.4*rising+.5*sin(s*.9)-.6*tun, 3.0, orb)        # swings round his side to look back at what he tore open
    k['pos'] = (px_+R_*sin(th), R_*cos(th), pz); k['yaw'] = 180*orb; k['fov'] = 66+6*rising+12*wide+6*ease(s, FLASH, BALL)*(1-tun)+20*tun*(1-.25*ease(s, NEG, GOLD)); k['pitch'] = mix(-17+12*rising-2*tun, -12, orb); k['roll'] = 5*sin(s*1.1)+8*tun*sin((s-NEG)*1.6)-14*sin(pi*orb); shake(k, s, sh)
    c['zoom'] = (.02+.05*ease(s, 1.4, 2.6))*(1-orb)+.05*ease(s, FLASH+.3, BALL)+.06*tun
    u = s-SNAP; c['ring'] = (1.5+34*max(0, u)**.85, ease(s, SNAP, SNAP+.05)*(1-ease(s, SNAP+.25, SNAP+.75))); u = s-BALL; c['ball'] = (.2+24*max(0, u)**1.5, ease(s, BALL, BALL+.08)*(1. if s < NEG else 0.))
    c['flare'] = (.16*ease(s, FLASH, FLASH+.25)+.95*ease(s, FLASH+.25, BALL)**2+.8*ease(s, BALL, NEG)) if s < NEG else 1.2*ease(s, WHITE+.1, CALM)
    c['whiteout'] = 1.5*ease(s, BALL+.25, NEG)**2 if s < NEG else 6*ease(s, WHITE, CALM-.08)**2; c['neg'] = 1 if NEG <= s < NEG+.14 else 0
    day = 1-.92*tun; g = c['gold']; c['lamps'] = dict(LBlue=tun*(1-g), LGold=tun*g, LFront=tun*.8+(1-tun)*.16*orb, LFill=.55*day*(1-orb)+.25*tun, Sun=day); c['core'] = .5+.9*tun+.6*orb
    return c

# 70 meteor: one take. It starts as a spark far off, comes in at constant speed, and stops on the chains.
TC, VM, RM = 4.1, 900., 25.
MD = (-.075, -.83, .55); _l = sum(v*v for v in MD)**.5; MD = tuple(v/_l for v in MD)
FLY[70] = dict(BASE, name='meteor', cam=cam((.4, 12, 1.8), 6, 62), heading=4, climb=90, bank=0, pose=pose((6, 22), (2, 24), (4, 8), (6, -5), -6), dir=(88, 0), sun=(24, 38), alt=640, wisp=0, cover=.56, ev=.60, M=tuple(v*95 for v in MD), Mr=RM, Md=(.12, .80, -.59), fire=1, chains=1, core=.3); DUR[70] = 7.5; REF[70] = 4.2
def gap(s):
    """distance from his chest to the centre of the meteor"""
    if s < TC: return 95+VM*(TC-s)
    d = 95-35*(1-2.718**(-(s-TC)*17)); return d-18*ease(s, 4.75, 6.6)-21*ease(s, 6.75, 7.45)**1.4
def at70(c, s):
    k = c['cam']; D = gap(s); c['M'] = tuple(v*D for v in MD); see = ease(s, .9, 1.7); arm = ease(s, 3.0, 3.42); t = ease(s, TC-.05, TC+.12); pull = ease(s, 4.75, 6.6); go = ease(s, 6.7, 7.0); near = min(1, 95/D); c['Mr'] = RM
    up_ = lambda a, q: mix(mix(a, 128, arm)-10*t-54*pull, q, go); P = c['pose']
    P['L'] = (up_(6+3*sin(s*1.7), 181), mix(mix(22, 22, arm)+8*pull, 3, go)); P['R'] = (up_(2+3*sin(s*1.5+1), -30), mix(mix(24, 22, arm)+8*pull, 17, go)); P['head'] = mix(mix(mix(-2, -30, see), -26, arm)+14*pull, -50, go)
    P['legs'] = (mix(4, 10, arm), mix(8, 16, arm)); P['kick'] = (mix(6, -16, arm)-18*pull+3*sin(s*2), mix(-5, 14, arm)+16*pull+3*sin(s*2+2)); hit = 2.718**(-max(0, s-TC)*4.5) if s >= TC else 0
    c['climb'] = mix(mix(90, 76, arm)+28*pull-16*hit, 38, go); c['heading'] = 4+4*arm; c['bank'] = 3*sin(s*1.4)*(1-arm); c['alt'] = 640+3*sin(s*1.2); c['v'] = 3; c['fly'] += 4*s
    c['snare'] = out(s, 3.45, TC)*(1-ease(s, 6.85, 7.05)); c['taut'] = t; c['ct'] = (s-3.2) if s < 6.9 else max(0., (7.05-s)*1.1); c['spin'] = .30*min(s, TC)+.05*max(0, s-TC)+.5*pull
    a = ease(s, 1.5, 3.6); j = ease(s, TC, TC+.5); y = mix(mix(12.5, 14.5, a), 12.5, pull)-3.5*go; k['pos'] = (mix(mix(.5, -2.6, a), -.5, go), y, mix(1.8, -3.6, a)-.4*j); k['pitch'] = mix(11, 26, a); k['fov'] = mix(60, 74, a)+9*hit+10*go+1.5*sin(s*9)*pull*(1-go); k['roll'] = mix(-3, 7, a)+4*pull
    shake(k, s, .0010+.004*near*near+.016*hit+.009*pull*(1-go)+.014*go)
    c['mglow'] = ease(s, .55, 1.2)*min(1, .30+.7*min(1, 500/D))*(1-ease(s, 3.0, 3.8)); c['mr_px'] = RM/D/tan_(k['fov'])*.5; c['fire'] = ease(s, .6, 1.1); c['lamps'] = dict(Fire=near**1.6*(1-.85*pull)*(1-go), FireRim=near**1.6, LFill=.10+.50*j+.45*go, Wrap=1-.97*pull, WrapL=(1-.8*pull)*(1-go), LRim=(.10+.90*j)*(1-.97*go), LRim2=near**1.6*(1-.97*go))
    c['core'] = .25+.35*see+.5*arm+.7*pull; u = s-TC; c['ring'] = (1.5+32*max(0, u)**.85, .9*ease(s, TC, TC+.05)*(1-ease(s, TC+.25, TC+.8))); c['ball'] = (0, 0); c['flare'] = .5*ease(s, 7.2, 7.46); c['whiteout'] = 5*(1-ease(s, 0, .45))**2+5*ease(s, 7.3, 7.46)**2; c['zoom'] = .05*hit+.12*go
    return c
from math import tan
def tan_(f): return tan(radians(f)/2)

# 80 apex: out of the blast, straight up, hangs for a breath, tips over and drops into the clouds. Ends exactly where shot 13 begins.
FLY[80] = dict(BASE, name='apex', cam=cam((.6, 7.5, -5.5), 36, 74), heading=0, climb=90, bank=0, pose=P_[21][1], dir=(88, 0), sun=(48, 120), wisp=0, cover=.56, alt=620, ev=.60); DUR[80] = 2.5; REF[80] = 1.
def at80(c, s):
    e = _at2(13, 0.); k, q = c['cam'], e['cam']; g = ease(s, .75, 2.1); f = ease(s, .55, 1.5); c['alt'] = 540+470*s-205*s*s; c['v'] = 470-410*s; c['fly'] = e['fly']-0
    h = e['heading']; c['heading'] = h; c['climb'] = mix(90, e['climb'], g); c['bank'] = mix(-h, e['bank'], ease(s, .6, 2.1)); A, B = P_[21][1], e['pose']; u = lambda a, b: tuple(mix(i, j, f) for i, j in zip(a, b))
    c['pose'] = dict(L=u(A['L'], B['L']), R=u(A['R'], B['R']), legs=u(A['legs'], B['legs']), kick=u(A['kick'], B['kick']), head=mix(-30, B['head'], f), twist=u(A['twist'], B['twist']))
    al0, al1 = -36., 66.; al = radians(mix(al0, al1, ease(s, .35, 2.2))); X, Y, Z = q['pos']; r1 = (Y*Y+Z*Z)**.5; r = mix(5.4, r1, ease(s, .3, 2.1))+3.6*sin(pi*ease(s, -.25, 2.1)**.8); k['pos'] = (mix(.6, X, g), r*cos(al), r*sin(al)+(Z-r1*sin(radians(al1)))*g)
    w = ease(s, .35, 2.2); k['pitch'] = mix(36, q['pitch'], w); k['yaw'] = mix(0, q['yaw'], w); k['roll'] = mix(-8, q['roll'], w); k['fov'] = mix(78, q['fov'], ease(s, 0, 1.6)); shake(k, s, .010*(1-ease(s, 0, .7)))
    c['cl'] = mix(1, -1, ease(s, .85, 1.5)); c['core'] = mix(1.1, e['core'], ease(s, .5, 1.6)); c['ring'] = c['ball'] = (0, 0); c['flare'] = 0.; c['whiteout'] = 2.4*ease(s, 2.1, 2.46)**2; c['zoom'] = .09*(1-ease(s, .3, 1.0))+.03*ease(s, 1.9, 2.4); c['lamps'] = {}
    return c
# 90 dash: replaces the old launch. Moving from its first frame, no vapour, and its last frame is the first frame of shot 60.
FLY[90] = dict(FLY[60], name='dash'); DUR[90] = 2; REF[90] = .6; GO = .30
def speed90(s): return mix(30, 820, ease(s, GO-.06, GO+.22))-580*ease(s, GO+.35, 2.0)
@lru_cache(None)
def dist90(k): return 0. if k <= 0 else dist90(k-1)+speed90((k-.5)/96)/96
def fly90(s): k = int(s*96); return dist90(k)+(s-k/96)*speed90(s) if s > 0 else 0.
def at90(c, s):
    e = at60(_at2(60, 0.), 0.); k, q = c['cam'], e['cam']; H, B = dict(L=(12, 24), R=(8, 26), legs=(6, 9), kick=(4, -4), head=9, twist=(0, 0, 0)), e['pose']
    w = ease(s, 0, GO-.04)*(1-ease(s, GO-.04, GO+.10)); u = back_out((s-GO+.05)/.24, 1.3); f = ease(s, GO, 1.9); g = lambda a, b, x: tuple(mix(i, j, x) for i, j in zip(a, b))
    P = dict(L=g(H['L'], B['L'], u), R=g(H['R'], B['R'], u), legs=g(H['legs'], B['legs'], u), kick=g(H['kick'], B['kick'], u), head=mix(H['head'], B['head'], u), twist=g(H['twist'], B['twist'], u))
    P['L'] = (P['L'][0]-46*w, P['L'][1]+14*w); P['R'] = (P['R'][0]-40*w, P['R'][1]+12*w); P['kick'] = (P['kick'][0]-30*w, P['kick'][1]+46*w); P['head'] -= 24*w; c['pose'] = P
    tip = ease(s, GO-.10, GO+.16); c['climb'] = mix(88-24*w, e['climb'], tip)+10*sin(pi*ease(s, GO, GO+.7)); c['heading'] = e['heading']; c['bank'] = e['bank']-16*w+360*ease(s, GO+.05, GO+.62)
    c['alt'] = -70-7*w; c['fly'] = e['fly']-fly90(2.)+fly90(s); c['v'] = speed90(s); c['cover'] = e['cover']; b = ease(s, GO, GO+.12)*(1-ease(s, GO+.25, 1.3))
    lag = ease(s, GO, GO+.30)*(1-ease(s, GO+.35, 1.95)); m = mix(mix(.92, .80, ease(s, 0, GO)), 1., ease(s, GO, GO+.2))+1.25*lag; X, Y, Z = q['pos']; start = 1-ease(s, GO-.05, GO+.45)
    k['pos'] = (X*m, Y*m, Z*m*(1-.85*start)-2.2*lag); k['pitch'] = mix(q['pitch'], -2, start)+9*lag; k['fov'] = q['fov']-6*start+24*b; k['roll'] = q['roll']-9*lag; k['yaw'] = q['yaw']
    shake(k, s, .0025+.020*ease(s, GO-.01, GO+.02)*(1-ease(s, GO+.05, GO+.6))); c['zoom'] = .02+.16*b; c['core'] = 1.2; c['rip'] = 0; c['tun'] = 0
    x = s-GO; c['ring'] = (1.2+30*max(0, x)**.85, 1.15*ease(s, GO-.02, GO+.03)*(1-ease(s, GO+.22, GO+.75))); c['ball'] = (0, 0); c['flare'] = 0.; c['whiteout'] = 0.; c['lamps'] = e['lamps']
    return c
def at(n, s):
    if n in (60, 70, 80, 90): return {60: at60, 70: at70, 80: at80, 90: at90}[n](_at2(n, s), s)
    c = _at2(n, s)
    if n == 3: c['cone'] = c['wisp'] = c['trail'] = 0; c['rg'] = (0, 0, 1, 0); c['lens'] = 1; x = s-.62; c['ring'] = (.6+26*max(0, x)**.85, 1.*ease(s, .60, .66)*(1-ease(s, .9, 1.4))); c['ball'] = (0, 0); c['flare'] = 0; c['whiteout'] = 0      # the stop is felt in the air, not seen as smoke
    return c
