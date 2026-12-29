"""MOONFALL timeline: every shot as a function of time, shared by scene.py and comp.py.

Moves named in 'act' come from dist/actions.js, baked by moves.mjs. Powers come from dist/veil-fx.js.
"""
from math import sin, cos, pi
from shots import SHOTS

FPS = 24
DUR = {1: 2, 2: 2, 3: 2, 4: 2, 5: 2, 6: 2, 7: 2, 8: 2, 9: 2.5, 10: 1.5, 11: 2, 12: 2}
START = {n: sum(DUR[k] for k in range(1, n)) for n in DUR}
# the moment each still frame is taken from
REF = {1: 0, 2: 1.0, 3: 1.8, 4: 1.75, 5: 1.0, 6: 1.0, 7: 1.5, 8: 1.15, 9: 1.9, 10: 1.0, 11: .9, 12: .5}

for _n in (21, 22, 23, *range(31, 43)): DUR[_n], START[_n], REF[_n] = 2, SHOTS[_n]['T'], 0
def ease(s, a, b):
    t = min(1, max(0, (s-a)/(b-a))); return t*t*(3-2*t)
def out(s, a, b):
    t = min(1, max(0, (s-a)/(b-a))); return 1-(1-t)**3
def mix(a, b, t): return a+(b-a)*t
def shake(s, amp): return amp*(sin(s*41)+.6*sin(s*67+1)), amp*(cos(s*37)+.6*sin(s*59+2))

def at(n, s):
    """Everything about shot n at s seconds. act = (move name, time inside that move)."""
    c = dict(SHOTS[n], n=n, s=s); k = dict(c['cam']); x, y, z = k['pos']
    T = START[n]+s; c['T'] = T-24 if n == 12 else T                 # the sky clock meets itself at the loop
    T = c['T']; c['wind'] = c['wind']*(1+.13*sin(T*2.3)+.08*sin(T*5.1+1))
    hx, hz = .0025*sin(T*1.7), .002*sin(T*2.3+1)                    # operator breathing
    if n == 1: y -= 24*ease(s, 0, 2.6)            # leaves from the frame shot 12 ends on
    elif n == 2:
        x += mix(.22, -.10, ease(s, 0, 2)); y -= .35*ease(s, 0, 2); c['focus'] -= .35*ease(s, 0, 2)
        # Mira's signal: two short tugs, one long pull
        c['tug'] = sum(sin(pi*min(1, max(0, (s-a)/w)))*g for a, w, g in ((.35, .22, .6), (.72, .22, .6), (1.1, .62, 1.))); c['wind'] *= .7
    elif n == 3:
        y = mix(13.4, 11.9, ease(s, 0, 2)); c['focus'] = y-.8; c['core'] = .02+.22*ease(s, 1.72, 1.9); c['pose'] = dict(c['pose'], head=mix(1, 13, ease(s, .1, 1.3)))
    elif n == 4:
        k['pitch'] = mix(6, 25, ease(s, 0, .95)); c['act'] = ('Gravity well', .42*ease(s, 0, 1)); c['vortex'] = mix(.30, 1, ease(s, 0, 1.5))
        c['tip'] = 1-out(s, .85, 1.72); c['beam'] = .12*ease(s, .8, .9)      # tip 1 = at the moon, 0 = above the hood
    elif n == 5:
        y = mix(80, 93, out(s, 0, 2)); c['act'] = ('Rage ignition', .62*ease(s, 0, .5)); c['beamw'] = mix(.10, 1, out(s, 0, .17))*(1+.05*sin(s*31))
        c['ringr'] = 2+26*out(s, .08, 1.9); c['ringk'] = 1-ease(s, 1.1, 2); a, b = shake(s, .0045*(1-ease(s, 0, 1.2))); hx += a; hz += b
    elif n == 6:
        p = out(s, .42, .85); y = mix(10.8, 9.2, p); z += .25*p; c['act'] = ('Rage ignition', mix(.62, 1.30, ease(s, .30, .62))+.12*s); c['act_lift'] = .25
        c['core'] = .25+1.5*p*(1+.10*sin(s*23)); c['seams'] = p*(1.0+.35*sin(s*19)); c['aura'] = p; c['rise'] = 1.5*max(0, s-.5)-1.0
        a, b = shake(s, .010*ease(s, .4, .45)*(1-ease(s, .5, 1.3))); hx += a; hz += b
    elif n == 7:
        r = ease(s, 0, 1.7); c['z'] = mix(.3, 4.0, r); z = mix(.8, 1.7, r); k['pitch'] = mix(4, 8.6, r)
        c['act'] = ('Zero gravity', mix(.35, 1.10, ease(s, 0, 1.2))); c['act_lift'] = 0; c['power'] = ('eclipse', 'crystals'); c['grow'] = out(s, .15, 1.2); c['rise'] = 1.0*s-1.2
    elif n == 8:
        k['roll'] = mix(-20, -7, ease(s, 0, 2)); z -= 3*ease(s, 0, 2); c['act_lift'] = 0
        c['act'] = ('Gravity well', mix(.89, 1.35, ease(s, 0, .5)) if s < 1.2 else mix(1.35, 1.74, ease(s, 1.2, 1.5)))
        c['grow'] = out(s, 0, .35); c['snare'] = out(s, .30, .85); c['yank'] = ease(s, 1.22, 1.62); c['heave'] = ease(s, 1.26, 2.1)
        a, b = shake(s, .008*ease(s, 1.45, 1.5)*(1-ease(s, 1.6, 2))); hx += a; hz += b
    elif n == 9:
        p = ease(s, 0, 1.5); y = mix(43, 52, p); z = mix(8.4, 6.4, p); c['crown'] = mix(.15, 1, ease(s, 0, 1.6)); c['act'] = ('Solar lance', .29*ease(s, .1, 1.0)); c['act_lift'] = 0
    elif n == 10:
        x = mix(.5, .1, ease(s, 0, .9)); c['act'] = ('Orbit breaker', .25*ease(s, .05, .75)); c['act_lift'] = 0; c['pull'] = 1-ease(s, 1.36, 1.44)
        c['core'] = mix(1.0, 1.9, ease(s, 0, 1.3))*(1-.93*ease(s, 1.36, 1.46)); a, b = shake(s, .0035*ease(s, .2, 1)); hx += a; hz += b
    elif n == 11: c['z'] = 3.3*(1-ease(s, 0, 1.70)); c['core'] = .22+.03*sin(s*3)
    elif n == 12: c['frost'] = 1-ease(s, .8, 1.9); c['glint'] = 1-ease(s, 0, 1.2)
    c['ev'] = {3: 1.9, 4: 1.65, 11: 2.5}.get(n, SHOTS[n].get('ev', 1.35))
    k['pos'] = (x, y, z)
    if n not in (1, 12): k['pitch'] += hz*28.6; k['yaw'] += hx*28.6  # shots 1 and 12 are locked off so the loop closes
    c['cam'] = k; return c
