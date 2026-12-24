"""THE BELL: everything that moves, as a function of reel time t (seconds). No Blender here.

Units: Veil is 5.78 tall, 1 unit is about 0.31 m, so g = 31 units/s^2.
Tower face is the plane y = 0, the tower is at y > 0. The balcony top is at z = HL, Veil faces -Y (out of the tower).
The bell falls on the line x = BX, y = BY. Shots: 1 look-up, 2 him dragged, 3 ground and the lock, 4 the gap, 5 him again and the tilt up to the belfry (loops to 1).
"""
from math import sin, cos, pi, exp, sqrt, radians, atan2, degrees
FPS = 24
G = 31.0
HL = 34.0                       # balcony top
BX, BY = 0.0, -8.7              # fall line of the bell axis once the chain holds it (clear of the balcony)
VOUT = 6.5                      # it was knocked out of the belfry arch: outward speed until the chain bites
TR = -0.55                      # the bell broke loose this long before frame 0, so it is already falling
ZC0 = 71.0                      # crown (top of the hook loop) when it broke loose, inside the belfry
TH = 0.95                       # the chain bites the crown
ZS = 7.01                       # crown height at rest: lip (6.68 below the crown) a hand (0.33) above the cobbles
LIP = 6.68                      # crown to lip
SHOTS = {1: (0.0, 1.30), 2: (1.30, 1.80), 3: (1.80, 4.60), 4: (4.60, 6.20), 5: (6.20, 8.00)}     # cut points
DUR = {n: b-a for n, (a, b) in SHOTS.items()}
TOTAL = 8.0

def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(t, a, b): u = clamp((t-a)/(b-a)); return u*u*(3-2*u)
def out(t, a, b): u = clamp((t-a)/(b-a)); return 1-(1-u)**3
def inn(t, a, b): u = clamp((t-a)/(b-a)); return u**3
def mix(a, b, u): return a+(b-a)*u
def bump(t, a, w): return exp(-((t-a)/w)**2)

def _free(t): s = t-TR; return ZC0-.5*G*s*s, G*s
Z_HIT, V_HIT = _free(TH)
# brake: stick-slip. The chain grips in three bites, each harder than the last, but the bell is still moving at V1 when the links lock at TS.
D = Z_HIT-ZS; V1 = 14.0
def _acc(u): return 1.0+0.9*exp(-((u-.15)/.06)**2)+1.2*exp(-((u-.45)/.07)**2)+1.6*exp(-((u-.78)/.06)**2)
_mean = sum(_acc(i/2000) for i in range(2000))/2000
def _sim(TBx, n=1500):
    a0 = (V_HIT-V1)/TBx/_mean; z, v, P = Z_HIT, V_HIT, []
    for i in range(n):
        u = i/n; P.append((u*TBx, z, v)); z -= v*TBx/n; v -= a0*_acc(u)*TBx/n
    return P, z
lo, hi = .2, 4.
for _ in range(60):
    mid = (lo+hi)/2; _, zend = _sim(mid)
    if zend < ZS: hi = mid
    else: lo = mid
TB = (lo+hi)/2; BRAKE, _ = _sim(TB); TS = TH+TB          # TS: the lock

def crown(t):
    """height of the crown and its downward speed"""
    if t < TH: return _free(t)
    if t < TS:
        u = (t-TH)/TB*len(BRAKE); i = min(len(BRAKE)-1, int(u)); return BRAKE[i][1], BRAKE[i][2]
    s = t-TS                                                   # the links lock: stretch down, spring back, ring out. Starts at speed V1
    w = 50.; return ZS-(V1/w)*exp(-6*s)*sin(w*s)-.05*exp(-2.5*s)*sin(13*s), 0.

def swing(t):
    """the bell swings on the chain like a 28-unit pendulum (period about 6 s), plus slow turn"""
    if t < TH: return 6.0*(t-TR)*.9, 3.0, (t-TR)*22           # tumbling a little as it falls: tilt deg, tilt direction rad, spin deg
    s = t-TH; k = exp(-.35*max(0, t-TS))
    tilt = 6.0*exp(-s*5)+(4.2*sin(2*pi*(t-TS)/6.1+.9)*k if t > TS else 1.8)
    return tilt, 3.0+.4*sin(s*.7), (TH-TR)*22+12*out(t, TH, TS+1.2)+3*sin(t*.6)

def bell(t):
    z, v = crown(t); tilt, dr, spin = swing(t)
    y = BY+VOUT*(TH-t) if t < TH else BY-VOUT*.15*(1-exp(-(t-TH)/.15))
    return dict(crown=(BX, y, z), v=v, tilt=tilt, tdir=dr, spin=spin)

# ---------------------------------------------------------------- Veil on the balcony
VY0 = -2.4                                          # where he stands, his feet slide toward the edge (y = -4.6) during the brake
def veil(t):
    """pose numbers for render. body: whole-body lean about the hips (- is back), lean: extra bend at the waist,
    R/L: (pitch forward, spread) of the chain arm and the other arm, legs: (front, back) leg angles relative to the body, y: where he stands"""
    # 0 to .28 looking up at the bell.  .28 to .44 wind-up back.  .44 whip up and forward (throw).
    # TH the yank pulls him forward.  TH to TS he leans back like a man on a rope and skids.  TS lock: jolt, overshoot, settle.  6.35 on he straightens and looks up.
    wind = ease(t, .28, .44); whip = out(t, .44, .58); yank = bump(t, TH+.05, .07); jolt = bump(t, TS+.05, .09)
    R = mix(mix(14, -36, wind), 150, whip); L = mix(6, -18, wind)+mix(0, 46, whip)
    body = mix(-3, 3, wind)-4*whip; lean = mix(-6, 6, wind)-6*whip
    if t > TH:
        g = out(t, TH, TH+.32); R = mix(150, 36, g)+10*yank+8*jolt; L = mix(L, 30, out(t, TH, TH+.4))
        hold = out(t, TH+.05, TH+.55); body = mix(body, -21, hold)+14*yank+9*jolt; lean = mix(lean, -6, hold)+6*yank
    if t > TS: body += -2.5*sin((t-TS)*3.3)*exp(-(t-TS)*1.2)
    up = ease(t, 6.35, 7.4); body = mix(body, -6, up); lean = mix(lean, -2, up)
    head = mix(-34, -20, whip)
    if t > TH: head = mix(head, 26, out(t, TH, TH+.6))
    head = mix(head, -44, ease(t, 6.9, 7.8))
    stance = ease(t, TH, TH+.45); legs = (mix(0, -3, stance), mix(0, 7, stance))          # front leg a little ahead of the body line, back leg under him
    slide = ease(t, TH, TS); y = VY0-1.3*slide**1.3-.10*bump(t, TS+.03, .08)
    sway = .02*sin(t*2.3)+.015*sin(t*3.7+1)
    return dict(R=(R, 10+4*yank), L=(L, -6*stance+12*(1-stance)), body=body, lean=lean, head=head, legs=legs, y=y, sway=sway, yank=yank,
                wind=.55+.5*yank+.35*jolt+.12*sin(t*1.9))

def chain_tip_progress(t):
    """0 when the chain leaves the wrist, 1 when it bites the crown"""
    return clamp((t-.46)/(TH-.46))

# ---------------------------------------------------------------- cameras  (pos, look-at, vertical fov deg, roll deg, focus distance or None)
def shake(t, t0, amp, f=17.):
    s = t-t0
    if s < 0: return 0., 0.
    k = amp*exp(-s*5.5); return k*sin(s*f*2*pi), k*cos(s*f*1.37*2*pi+.6)

def camera(n, t):
    z = crown(t)[0]
    if n == 1:      # 16 mm on the cobbles on the shadow side, tracking the bell as it comes down past the balcony: against the low sun, him in profile, the chain whips up
        u = ease(t, 0, 1.3); sx, sy = shake(t, TH, .05); b = bell(t)['crown']
        pos = (-12.5+.8*u, -12.0+.6*u, 1.35)
        look = (mix(b[0], -.5, .78)+sx*8, mix(b[1], -3.5, .78), mix(b[2]-2, HL+4, .78)+sy*8)      # the operator only half follows it: the bell drops through the frame
        return pos, look, 80, -3+4*u, None
    if n == 2:      # 35 mm drone off his right side, a short insert: he is dragged toward the edge, leaning into it
        u = ease(t, 1.3, 1.8); sx, sy = shake(t, TH, .05, 11)
        pos = (-9.8+.5*u, -6.2-.4*u, HL+2.2+.4*u)
        look = (-.3+sx*6, -2.7-.6*u, HL+2.3-.5*u+sy*6)          # framed on his leaning body, so the hood never touches the edge
        return pos, look, 50, 4-1.5*u, None
    if n == 3:      # 40 mm low on the setts, the sun to the right: the bell slams in from the top and stops a hand above the stones
        u = ease(t, 1.8, 4.6); a = radians(mix(-150, -128, u)); R = mix(19, 14, u); sx, sy = shake(t, TS, .09, 15)
        pos = (BX+R*cos(a), BY+R*sin(a), .40+.12*u)
        look = (BX+sx*5, BY, mix(3.9, 3.4, u)+sy*5)
        return pos, look, 56, 0, R
    if n == 4:      # 70 mm close on the lip from the shadow side: the low sun shines through the hand-high gap under it, the chips it brought down lie in the light
        u = ease(t, 4.6, 6.2); a = radians(mix(-146, -136, u)); R = mix(11.5, 10.0, u)
        pos = (BX+R*cos(a), BY+R*sin(a), mix(.62, .55, u))
        aim = (BX+3.0*cos(a), BY+3.0*sin(a), mix(1.25, 1.05, u))
        return pos, aim, 24, 0, R-3.2
    # 5: back up on the balcony, the drone rises as he straightens and looks up at the empty arch; the frame ends on the belfry, where shot 1 begins
    u = ease(t, 6.2, 8.0); up = ease(t, 6.9, 7.95)
    pos = (-11.5+1.2*u, -9.5+.8*u, HL+1.2+3.0*u)
    look = (mix(-.2, 0, up), mix(-4.0, -.6, up), mix(HL+2.9, 63, up**1.1))
    return pos, look, mix(40, 58, up), mix(3, 0, u), None

def shot_time(n, f): return round(SHOTS[n][0]*FPS)/FPS+f/FPS
def frames(n): return round(SHOTS[n][1]*FPS)-round(SHOTS[n][0]*FPS)

# hit times (reel seconds) for SOUND.md
HITS = dict(throw=.46, bite=TH, lock=TS, debris=None, cut12=1.3, cut23=1.8, cut34=4.6, cut45=6.2)

if __name__ == '__main__':
    print('hit', round(Z_HIT, 2), 'v', round(V_HIT, 1), 'brake s', round(TB, 3), 'lock at', round(TS, 3))
    for t in (0, .5, .95, 1.2, 1.5, 2, TS, TS+.1, TS+.3, 3, 4, 6, 8): print(round(t, 2), [round(x, 2) for x in crown(t)])
    print({n: frames(n) for n in SHOTS}, sum(frames(n) for n in SHOTS))
