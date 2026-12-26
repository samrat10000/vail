# Set and prop work for version 4: no bag on Mira, the job alert, a real crew van, the arena floor, a roof that breaks by chance, the god that comes apart.
import bpy, math, random, numpy as np
from math import sin, cos, pi, radians, exp
from mathutils import Vector, Matrix, Euler, noise
import people, dress, world
from people import merge, rbox, sweep, glow
V3 = Vector; ss = lambda x, a=0., b=1.: (lambda u: u*u*(3-2*u))(min(1., max(0., (x-a)/(b-a))))
def build(w, CH, DIST):
    for o in list(w.COLS['C_Mira'].objects):   # the school bag goes
        if o.name.split('.')[0] in ('pack', 'packflap', 'packside', 'straps', 'buckles', 'pst', 'pst2', 'loop', 'strap', 'sb'): bpy.data.objects.remove(o, do_unlink=True)
    W1 = w.old('alertw', (.9, .95, 1), .4, 0, .9); AM = w.old('alerta', (1, .42, .03), .4, 0, 1.1); BL = w.old('alertb', (.02, .035, .06), .25, 0, .35); BK = w.old('alertk', (.012, .012, .014), .2, .4)
    def alert(e):
        w.box('b', (.150, .014, .300), (0, 0, 0), BK, .012, par=e); w.box('s', (.138, .004, .286), (0, -.0075, 0), BL, .004, par=e); w.box('bar', (.138, .003, .050), (0, -.010, .092), AM, .002, par=e)
        for s, z, k, m in (('NEW JOB', .083, .021, BK), ('HALDEN DEEPWELL', .036, .0125, W1), ('CARRIER', -.004, .025, AM), ('NEEDED', -.032, .025, AM), ('starts in 40 min', -.064, .0125, W1), ('YES', -.116, .022, BK)): w.text('at', s, k, (0, -.0135, z), m, par=e)
        w.box('btn', (.106, .003, .040), (0, -.0105, -.108), AM, .002, par=e)
    w.prop('alert', alert)
    van(w); arena(w); import set5; set5.build(w); set5.gravity(w); set5.window(w)
def van(w):
    dress.into(w, 'S_van'); w.CUR[0] = w.COLS['S_van']; S = w.STEEL(); D = w.MATS['dark']; Y = w.old('helmY', (.72, .42, .02), .38); O = w.MATS.get('orange') or w.old('orange', (.85, .17, .01), .7); P = w.old('vpad', (.05, .055, .06), .85); R = w.old('tankr', (.45, .03, .02), .35, .2); r = random.Random(4)
    w.box('rack', (4.2, .34, .03), (0, .90, 1.93), S, .008); w.tube('rackr', [(-2.1, .74, 1.99), (2.1, .74, 1.99)], .012, S)
    for i in range(6):   # one helmet with a lamp above every seat
        x = -1.75+i*.7; w.ball('helmet', .135, (x, .88, 2.0), Y, (1, 1.15, .82)); w.cyl('hl', .032, .04, (x, .72, 2.02), w.MATS['coolstrip'], rot=(90, 0, 0)); w.box('back', (.60, .06, .62), (x, 1.02, .78), P, .03); w.box('cush', (.60, .46, .08), (x, .76, .44), P, .03); w.box('div', (.02, .40, .30), (x+.35, .82, .56), S, .006)
    for i, x in enumerate((-1.95, -1.72)): w.cyl('tank', .10, .72, (x, -.15+.0*i, .42), R); w.cyl('valve', .03, .09, (x, -.15, .83), S)
    for k in range(5): w.tube('coilv', [(1.62+cos(a)*.23, -.32+sin(a)*.23, .035+k*.047) for a in [2*pi*j/30 for j in range(30)]], .023, O, None, True)
    w.box('case', (.62, .40, .30), (.75, -.34, .15), w.old('caseg', (.05, .09, .07), .5), .03); w.box('caset', (.64, .42, .03), (.75, -.34, .31), S, .008); w.text('ct', 'ROPE', .10, (.75, -.545, .14), w.old('stenc', (.7, .7, .66), .7))
    w.box('sign', (1.5, .02, .20), (0, 1.045, 1.80), w.old('signb', (.62, .16, .01), .5), .006); w.text('sg', 'DEEPWELL RESCUE   6 SEATS', .095, (0, 1.03, 1.775), w.old('signw', (.95, .93, .88), .5))
    for x in (-1.4, 0, 1.4): w.tube('hold', [(x-.08, .42, 2.18), (x-.06, .42, 2.02), (x+.06, .42, 2.02), (x+.08, .42, 2.18)], .011, w.MATS['rail'])
    for i in range(3): x = -.6-i*.33; w.tube('harn', [(x-.07, .985, 1.64), (x-.09, .97, 1.36), (x, .96, 1.24), (x+.09, .97, 1.36), (x+.07, .985, 1.64)], .013, O)
    w.lamp('vw', 'AREA', (-1.9, -.7, 1.7), 26, (1, .72, .42), .5, (60, 0, -60)); w.box('scr', (.5, .02, .30), (-2.13, .15, 1.5), D, .01, (0, 0, 90)); w.box('scr2', (.46, .004, .26), (-2.115, .15, 1.5), w.old('mapg', (.05, .5, .35), .3, 0, 1.6), 0, (0, 0, 90))
def arena(w):
    dress.into(w, 'S_stadium'); w.CUR[0] = w.COLS['S_stadium']; D = w.MATS['dark']; S = w.STEEL(); r = random.Random(3); I = []
    m = w.old('ledt', (1, .55, .12), .4, 0, 5.); m2 = w.old('ledc', (.15, .55, 1), .4, 0, 4.)
    n = 40
    for i in range(n):   # advertising wall round the stage
        a = 2*pi*i/n; R = 15.4; o = w.box('adv', (2*R*math.tan(pi/n)-.04, .16, .95), (cos(a)*R, sin(a)*R, .35), D, .02); o.rotation_euler = (0, 0, a-pi/2); a2 = a; t = w.text('advt', (('POWER NIGHT 2030', 'WHAT CAN YOU DO?') if __import__('os').environ.get('OPEN') == '1' else ('LIFT NIGHT 2030', 'HOW MUCH CAN YOU HOLD?'))[i % 2], .30 if i % 2 == 0 else .2, (cos(a)*(R-.10), sin(a)*(R-.10), .28), m if i % 2 == 0 else m2); t.rotation_euler = (pi/2, 0, a-pi/2)
    for k in range(3):   # front rows, close enough to see people
        R = 17.2+k*1.5
        for i in range(int(2*pi*R/.95)): a = i*.95/R+r.random()*.02; world.person(I, cos(a)*R, sin(a)*R, -.55+k*.45, r, r.random() < .55)
    w.many('crowdf', I, [w.old('crf%d' % i, c, .85) for i, c in enumerate([(.10, .02, .03), (.03, .06, .12), (.16, .15, .14), (.14, .09, .02), (.02, .09, .08)])]+[w.old('crfskin', (.42, .26, .17), .6), w.MATS['crphone']])
    w.box('desk', (3.4, .8, .95), (5.4, 3.2, .47), D, .04, (0, 0, -55)); w.box('deskl', (3.1, .02, .5), (5.05, 2.95, .5), w.MATS['dark'], 0, (0, 0, -55))
    for x, y, a in ((-5.4, -2.2, -60), (6.2, -3.6, 60), (-4.6, 5.4, -130)): [w.tube('tri', [(x, y, 1.35), (x+cos(q)*.45, y+sin(q)*.45, 0)], .022, D) for q in (0, 2.1, 4.2)]; w.box('camb', (.26, .5, .28), (x, y, 1.5), D, .03, (0, 0, a)); w.cyl('caml', .09, .2, (x-sin(radians(a))*-.3, y-cos(radians(a))*.0, 1.5), D, rot=(90, 0, a)); w.ball('rec', .022, (x, y, 1.68), w.MATS.get('redled') or D)
def attach(World, g):
    CH, SET, DIST, w = g['CH'], g['SET'], g['DIST'], g['world']; WALL = g['WALL']; lp = lambda a, b, u: a+(b-a)*u; d0 = World.dist
    B = DIST['B']; Rn = random.Random(12); K = [(Rn.random(), Rn.uniform(-1, 1), Rn.uniform(-1, 1), Rn.uniform(-1, 1)) for _ in range(400)]
    def dist(W, *a, unmake=0., **k):
        """unmake 0..1: the giant comes apart into its stones, they climb in a rising spiral and close into one point"""
        d0(W, *a, **k); import set5; tt = k.get('t', 0.)
        for o, v in set5.SPIN: o.rotation_euler = (0, 0, tt*v)
        if unmake <= 0: return
        for i, (o, *_) in enumerate(B):
            if o.parent and o.parent != DIST['root']: continue
            u, x, y, z = K[i]; q = ss(unmake, .30*u, .30*u+.45); s = ss(unmake, .52+.10*u, .86); p = V3(o.location); a = q*(2.2+3*u)+6*s; r = 1+1.1*q*(1-s); c = V3((0, 0, 0)); v = Matrix.Rotation(a, 3, 'Z') @ V3((p.x*r+x*120*q, p.y*r+y*120*q, 0)); h = p.z+q*(260+520*u)+z*60*q; e = V3((v.x*(1-s), v.y*(1-s), h*(1-s)+1130*s)); o.location = e; f = Euler((x*3*q, y*3*q, z*3*q)).to_matrix()
            o.rotation_euler = (f @ (o.rotation_quaternion.to_matrix() if o.rotation_mode == 'QUATERNION' else o.rotation_euler.to_matrix())).to_euler() if o.rotation_mode == 'XYZ' else o.rotation_euler; o.scale = tuple(v_*max(.001, 1-s) for v_ in S0[i])
    S0 = [tuple(o.scale) for o, *_ in B]; r0 = World.reset
    def reset(W):
        r0(W); W.brk = None
        for (o, *_), s in zip(B, S0): o.scale = s
    # panels break off one after another from a wound high in the wall. No rows, no order
    PN = []
    for i, (o, a, lv, l, r) in enumerate(WALL): d = math.hypot((a-1.45)*1.5, (lv-3.4)*.55); PN.append((max(0, .62*(d/4)+.42*(noise.noise(V3((a*3.1, lv*1.7, 4)))+.35)+.34*K[i % 400][0]-.1), K[i % 400]))
    def wall(W, T):
        """T: seconds since the first crack"""
        for (o, a, lv, l, r), (d, (u, x, y, z)) in zip(WALL, PN):
            if sin(a) <= -.02: continue
            e = T-d*7.2
            if e <= 0: o.location = l+V3((cos(a), sin(a), 0))*(-.05*ss(e, -.5, 0)); o.rotation_euler = r; continue
            o.location = l+V3((cos(a)*(1.6+4.5*u)*e+x*1.8*e, sin(a)*(1.6+4.5*u)*e+y*1.2*e, -4.9*e*e*.82)); o.rotation_euler = (r[0]+x*1.5*e+(.4+u)*e*-.8, r[1]+y*1.7*e, r[2]+z*1.1*e)
            if o.location.z < -140: o.location = (0, -9999, 0)
        return min(1., max(0., T/8.))
    def pour(W, t, c, spread=(6, 5), z0=26, n=26, s=(.25, 1.1), v=0., seed=0, i0=0, gap=.11, floor=0.):
        """stones that fall by chance: own size, start, spin. They hit the floor, jump once and stay"""
        q = random.Random(seed)
        for i in range(n):
            x, y, d, sz, a1, a2, a3 = c[0]+q.gauss(0, spread[0]*.5), c[1]+q.gauss(0, spread[1]*.5), i*gap*q.uniform(.4, 1.6), lp(s[0], s[1], q.random()**2.2), q.uniform(-4, 4), q.uniform(-4, 4), q.random()*6; hh = z0*q.uniform(.75, 1.25); e = t-d
            if e < 0: W.boulder(i0+i, (x, y, hh), sz, (a1, a2, a3)); continue
            T = math.sqrt(hh/4.9*(1-.0)); g_ = floor+sz*.34
            if e < T: W.boulder(i0+i, (x, y, max(g_, hh-4.9*e*e)), sz, (a1*e, a2*e, a3))
            else:
                b = e-T; W.stones.append((b, (x, y, floor+.05), sz)) if b < 1 and sz > .7 else None; vb = 1.6+2*q.random(); zz = max(0, vb*b-4.9*b*b); k = min(b, 2*vb/4.9*.5+.1); W.boulder(i0+i, (x+q.uniform(-1, 1)*k, y+q.uniform(-1, 1)*k, g_+zz), sz, (a1*(T+k), a2*(T+k), a3))
    for f in (dist, reset, wall, pour): setattr(World, f.__name__, f)
