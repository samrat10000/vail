# More things in every place: a kitchen people live in, a shaft people work in, an entrance with signs, a rescue van
import bpy, math, random
from math import sin, cos, pi, radians
import dress
def build(w):
    r = random.Random(9); M = {}
    def m(n, c, ro=.6, me=0., e=0.):
        if n not in M: M[n] = w.old('s5_'+n, c, ro, me, e) if e else (w.old('s5_'+n, c, ro, me) if me else w.old('s5_'+n, c, ro))
        return M[n]
    def on(c): dress.into(w, c); w.CUR[0] = w.COLS[c]
    S, D = w.STEEL(), w.MATS['dark']; WH = m('white', (.78, .77, .72)); RED = m('red', (.55, .03, .02), .4); BLU = m('blue', (.03, .12, .35), .45); GRN = m('green', (.05, .20, .06), .8); WOO = m('wood', (.20, .10, .045), .5); YE = w.YEL(); BLK = m('blk', (.012, .012, .014), .45); OR = m('orange', (.80, .19, .015), .5); CR = m('cream', (.62, .52, .34), .8); PAP = m('paper', (.74, .70, .60), .9); GLS = m('jar', (.30, .38, .34), .12); STRP = w.MATS['coolstrip']; AMB = m('amber', (1, .45, .06), .4, 0, 7.)
    # ---- kitchen
    on('S_kitchen')
    for i in range(9):
        for j in range(3): w.box('tile', (.26, .012, .155), (-2.42+i*.275, 1.995, 1.0+j*.17), m('tile%d' % ((i*3+j*5) % 3), [(.42, .46, .43), (.36, .41, .39), (.47, .49, .45)][(i*3+j*5) % 3], .18), .006)
    w.box('rail', (1.5, .02, .02), (-.75, 1.965, 1.50), S)
    for i, (x, L) in enumerate(((-1.35, .24), (-1.15, .30), (-.95, .22), (-.72, .28), (-.5, .2))): w.tube('uten', [(x, 1.95, 1.50), (x, 1.94, 1.50-L)], .008, S if i % 2 else WOO); w.ball('uhead', .04, (x, 1.94, 1.48-L), S if i % 2 else WOO, (1, .35, 1.3))
    for i in range(7): x = -.15-i*.115; h = .10+.05*((i*3) % 4)/3; w.cyl('jar', .042, h, (x, 1.86, .90+h/2), [GLS, CR, GLS, RED, GLS, WOO, CR][i], 18); w.cyl('jlid', .044, .018, (x, 1.86, .91+h), S if i % 2 else WOO, 18)
    w.cyl('pot', .13, .13, (.35, 1.68, .99), S, 28); w.tube('poth', [(.48, 1.68, 1.01), (.66, 1.62, 1.02)], .012, BLK); w.cyl('kettle', .09, .17, (.14, 1.72, 1.0), RED, 24, .065); w.tube('ketth', [(.07, 1.72, 1.08), (.08, 1.72, 1.17), (.20, 1.72, 1.17), (.21, 1.72, 1.08)], .011, BLK)
    for i, (z, y, c, wd, hh) in enumerate(((1.62, .86, PAP, .13, .16), (1.42, 1.08, WH, .11, .13), (1.35, .80, m('yel', (.75, .55, .06)), .09, .09), (1.60, 1.12, m('pink', (.60, .18, .22)), .10, .10), (1.18, .98, PAP, .17, .12))): w.box('note', (.004, wd, hh), (-1.846, y, z), c, 0, (r.uniform(-7, 7), 0, 0)); w.ball('mag', .012, (-1.842, y, z+hh*.38), RED if i % 2 else BLU)
    w.box('bill', (.005, .18, .24), (-1.844, 1.02, .92), WH); w.box('billr', (.006, .15, .035), (-1.841, 1.02, 1.0), RED)
    # wall by the fridge: a calendar, a framed photo, a clock, a shelf with plants
    w.box('cal', (.012, .34, .44), (-2.543, -.35, 1.62), WH, .003); w.box('calt', (.014, .34, .10), (-2.541, -.35, 1.80), RED); [w.box('cald', (.015, .026, .022), (-2.538, -.35-.13+.043*i, 1.71-.052*j), m('ink', (.05, .05, .06)) if (i*j) % 5 else RED) for i in range(7) for j in range(5)]
    w.box('frame', (.03, .30, .24), (-2.535, -.95, 1.72), WOO, .006); w.box('photo', (.032, .25, .19), (-2.532, -.95, 1.72), m('sky', (.20, .32, .42), .3)); [w.ball('ph', .033, (-2.520, -.95+d, 1.70+z), c, (.2, 1, 1.4)) for d, z, c in ((-.045, 0, BLK), (.04, -.02, m('must', (.45, .27, .03))))]
    w.cyl('clock', .15, .03, (-2.53, .22, 2.12), WH, 36, rot=(0, 90, 0)); w.cyl('clockr', .165, .024, (-2.535, .22, 2.12), BLK, 36, rot=(0, 90, 0)); w.box('hand', (.012, .010, .10), (-2.508, .22, 2.16), BLK); w.box('hand', (.012, .075, .012), (-2.508, .255, 2.12), BLK)
    for z, y0 in ((1.30, -.75),): w.box('shelf', (.22, 1.0, .03), (-2.44, y0, z), WOO, .005); [w.box('book', (.15, .035, h), (-2.45, y0-.42+i*.041, z+.015+h/2), c, .003) for i, (h, c) in enumerate(zip((.22, .19, .24, .20, .17, .23, .21), (RED, BLU, CR, GRN, BLK, OR, PAP)))]; plant(w, r, (-2.44, y0+.12, z+.015), .07, WOO, GRN, 22, .22); w.cyl('jarc', .05, .11, (-2.44, y0+.36, z+.07), GLS, 20)
    plant(w, r, (1.95, 1.92, .88), .09, CR, GRN, 34, .34); plant(w, r, (.95, 1.93, .88), .06, RED, GRN, 20, .20)
    for i in range(9): x = -.28+.02*i; w.tube('curt', [(x+.012*sin(i*2), 1.93, 2.36), (x+.02*sin(i*2+1), 1.92, 1.6), (x-.03+.02*sin(i*3), 1.925, .92)], .022, CR)
    w.tube('crod', [(-.42, 1.92, 2.38), (2.5, 1.92, 2.38)], .012, BLK); [w.tube('curt', [(2.30+.024*i, 1.93, 2.36), (2.31+.024*i, 1.92, 1.6), (2.33+.024*i, 1.925, .92)], .022, CR) for i in range(8)]
    for i in range(8): w.box('rad', (.07, .07, .52), (.85+i*.10, 1.96, .42), WH, .02)
    w.tube('radp', [(.80, 1.96, .20), (1.66, 1.96, .20)], .018, S); w.box('mat', (1.9, 1.25, .012), (.05, -.05, .006), m('rug', (.22, .07, .05), .95), .004); w.box('mat2', (1.7, 1.05, .014), (.05, -.05, .007), m('rug2', (.36, .24, .12), .95), .004)
    w.tube('lampc', [(0, .1, 2.70), (0, .1, 2.36)], .008, BLK); w.cyl('lampsh', .19, .16, (0, .1, 2.33), OR, 32, .06, cap=False)
    for x, y, h in ((-.30, .12, .11), (.52, -.12, .11)): w.cyl('cup', .042, h, (x, y, .77+h/2), WH, 22, .036)
    w.cyl('bowl', .13, .06, (.33, .18, .80), WOO, 28, .07); [w.ball('fruit', .045, (.33+.06*cos(a), .18+.06*sin(a), .845), OR) for a in (0, 2.1, 4.2)]; w.cyl('buck', .15, .27, (1.35, 1.35, .135), BLU, 26, .12)
    # right wall: a low cupboard with a lamp, a plant and a radio; above it family pictures, Mira's sunflower drawings and a string of small lamps
    w.box('sidb', (.40, 1.30, .66), (2.34, 1.05, .37), WOO, .012); w.box('sidt', (.44, 1.38, .035), (2.33, 1.05, .715), m('wood2', (.13, .062, .028), .4), .006)
    for y in (.62, 1.05, 1.48): w.box('sidd', (.012, .40, .54), (2.136, y, .38), m('wood3', (.25, .13, .06), .5), .008); w.ball('sidk', .016, (2.122, y+.14, .42), S)
    w.cyl('tlb', .07, .16, (2.34, 1.50, .81), GRN, 26, .045); w.cyl('tls', .15, .17, (2.34, 1.50, 1.00), m('tlamp', (1, .66, .34), .8, 0., 2.2), 30, .10, cap=False)
    w.box('rdo', (.13, .30, .17), (2.36, 1.08, .82), RED, .025); w.cyl('rdg', .055, .012, (2.29, 1.02, .82), BLK, 22, rot=(0, 90, 0)); w.ball('rdk', .017, (2.29, 1.17, .85), S); w.tube('rda', [(2.38, 1.20, .90), (2.40, 1.30, 1.16)], .004, S)
    plant(w, r, (2.34, .62, .735), .075, CR, GRN, 26, .30)
    for i, (y, z, a, h, c) in enumerate(((1.62, 1.62, .34, .44, m('pic1', (.10, .22, .30), .5)), (1.18, 1.74, .28, .22, m('pic2', (.42, .20, .10), .5)), (1.18, 1.44, .28, .22, m('pic3', (.10, .20, .12), .5)))): w.box('rfr', (.03, a+.05, h+.05), (2.535, y, z), WOO if i else BLK, .006); w.box('rpm', (.034, a, h), (2.532, y, z), PAP); w.box('rpi', (.038, a*.72, h*.68), (2.530, y, z), c)
    for y, z, q in ((.80, 1.66, 5), (.52, 1.52, -7), (.24, 1.68, 4)):   # drawings held with tape
        w.box('drw', (.004, .24, .30), (2.546, y, z), PAP, 0, (q, 0, 0)); w.box('tape', (.006, .07, .025), (2.543, y, z+.15), YE, 0, (q, 0, 0)); w.box('stem', (.006, .012, .12), (2.543, y, z-.07), GRN); w.ball('sfc', .026, (2.543, y, z+.03), BLK, (.2, 1, 1)); [w.ball('sfp', .021, (2.543, y+.048*cos(a), z+.03+.048*sin(a)), YE, (.2, 1, 1)) for a in [2*pi*k/9 for k in range(9)]]
    pt = [(2.52, .05+i*.105, 2.20-.10*sin(pi*((i % 6)/6))) for i in range(19)]; w.tube('strg', pt, .005, BLK); [w.ball('strb', .020, (p[0], p[1], p[2]-.03), m('strg', (1, .62, .28), .4, 0., 7)) for p in pt[::2]]
    # ---- the hall behind the door frame, seen when the door opens
    d = w.SET['door']
    for i, (x, c) in enumerate(((.55, BLK), (.80, OR), (1.06, m('coat', (.05, .10, .14), .9)))): w.ball('hook', .02, (x, .635, 1.72), S, par=d); w.box('coat', (.20, .10, .62), (x, .59, 1.38), c, .045, par=d)
    w.box('meter', (.34, .10, .46), (1.55, .60, 1.55), m('mbox', (.30, .33, .33), .5), .01, par=d); w.box('mled', (.05, .012, .02), (1.50, .545, 1.68), AMB, par=d); w.tube('mp', [(1.45, .62, 1.78), (1.45, .62, 2.45)], .02, S, d); w.tube('mp', [(1.62, .62, 1.78), (1.62, .62, 2.45)], .02, S, d)
    [w.box('shoe', (.10, .26, .08), (.62+i*.14, .48, .045), (BLK, BLK, RED, RED)[i], .03, par=d) for i in range(4)]
    # ---- the lift shaft: cables, pipes, ladders, boxes, painted depth numbers. They pass by, so they show the speed
    on('S_lift'); e = w.SET['liftwall']; at = lambda a, R, z: (cos(a)*R, sin(a)*R, z)
    for a0, n, ra, mm in ((66, 5, .055, BLK), (118, 4, .07, m('cabo', (.35, .10, .02))), (140, 3, .16, S), (40, 3, .13, RED), (200, 5, .06, BLK), (330, 4, .07, BLK)):
        for i in range(n): a = radians(a0+i*(.55 if ra < .1 else 1.5)); w.tube('cab', [at(a, 15.55, -28), at(a, 15.55, 44)], ra, mm, e)
        for z in range(-26, 44, 4): a = radians(a0+(n-1)*(.55 if ra < .1 else 1.5)/2); b = w.box('clamp', (n*(.18 if ra < .1 else .48)+.25, .22, .12), at(a, 15.5, z), S, .02, par=e); b.rotation_euler = (0, 0, a-pi/2)
    for k, z in enumerate(range(-24, 44, 8)):
        for a0, s in ((52, 1), (128, 1), (96, 0)):
            a = radians(a0+(k % 2)*4); q = lambda n, sz, dz, da, mm, R=15.6: setattr(w.box(n, sz, at(a+da, R, z+dz), mm, .03, par=e), 'rotation_euler', (0, 0, a+da-pi/2))
            if s: q('jbox', (1.0, .35, 1.4), 2.6, 0, m('jb', (.22, .26, .25), .5)); q('jdoor', (.84, .05, 1.2), 2.6, 0, m('jd', (.30, .34, .32), .45), 15.38); q('jl', (.10, .04, .06), 3.0, .012, AMB if k % 2 else STRP, 15.34); q('jw', (.36, .03, .30), 2.5, -.006, YE, 15.34)
            else: t = w.text('depth', '-%d M' % (1200-150*k if k < 8 else 20), 1.5, at(a, 15.7, z+2.2), WH, par=e); t.rotation_euler = (pi/2, 0, a-pi/2)
        a = radians(80); b = w.box('beam', (3.2, .5, .35), at(a, 15.6, z-1.5), YE, .03, par=e); b.rotation_euler = (0, 0, a-pi/2); [setattr(w.box('haz', (.26, .04, .35), at(a+radians(-5+i*2.), 15.33, z-1.5), BLK, 0, par=e), 'rotation_euler', (0, radians(28), a-pi/2)) for i in range(6)]
    for a0 in (106,):
        for s in (-1, 1): w.tube('lad', [at(radians(a0+s*.9), 15.45, -28), at(radians(a0+s*.9), 15.45, 44)], .05, YE, e)
        for z in range(-56, 88): w.tube('rung', [at(radians(a0-.9), 15.45, z*.5), at(radians(a0+.9), 15.45, z*.5)], .03, YE, e)
    # lift cage: control box, buttons, notice, handholds, crates
    w.box('ctl', (.16, .34, .62), (2.02, .9, 1.35), m('ctl', (.10, .11, .12), .4), .02); [w.cyl('btn', .035, .03, (1.93, .82+.16*(i % 2), 1.50-.13*(i//2)), [m('bg', (.05, .8, .2), .4, 0, 3), RED, YE, S][i], 16, rot=(0, 90, 0)) for i in range(4)]; w.box('plate', (.9, .02, .3), (-1.2, 1.76, 2.55), YE, .01); w.text('pl', 'MAX 6 PERSONS', .10, (-1.2, 1.745, 2.51), BLK)
    for x, y, a, c in ((-1.65, 1.25, 8, OR), (-1.05, 1.35, -5, m('mil', (.08, .10, .06), .7))): w.box('crate', (.55, .5, .42), (x, y, .21), c, .04, (0, 0, a)); w.box('crb', (.57, .06, .44), (x, y-.12, .21), BLK, .01, (0, 0, a))
    # ---- deep chamber: only the south half, which stays when the north wall falls
    on('S_deep')
    for a0, n, ra, mm, z1 in ((206, 6, .09, BLK, 60), (214, 3, .30, RED, 60), (246, 5, .10, BLK, 40), (262, 2, .42, S, 74), (288, 6, .09, m('cabo2', (.35, .10, .02)), 60), (308, 3, .30, m('pipeg', (.07, .22, .17), .4), 74), (322, 5, .10, BLK, 60)):
        for i in range(n): a = radians(a0+i*(ra*4.6)); w.tube('cab', [at(a, 32.1, 0), at(a, 32.1, z1)], ra, mm)
        for z in range(3, z1, 6): a = radians(a0+(n-1)*ra*2.3); b = w.box('clamp', (n*ra*2.6+.4, .4, .2), at(a, 32.0, z), S, .03); b.rotation_euler = (0, 0, a-pi/2)
    for a0, z in ((221, 1.6), (240, 1.6), (255, 1.6), (283, 1.6), (298, 1.6), (315, 1.6)):
        a = radians(a0); f = lambda n, sz, dz, mm, R=32.0, da=0: setattr(w.box(n, sz, at(a+da, R, z+dz), mm, .04), 'rotation_euler', (0, 0, a+da-pi/2)); f('sw', (1.9, .7, 2.6), 0, m('jb', (.22, .26, .25), .5)); [f('swd', (.84, .06, 2.3), 0, m('jd', (.30, .34, .32), .45), 31.62, s*.0142) for s in (-1, 1)]; [f('swl', (.10, .05, .10), .85, (AMB, STRP, RED)[i], 31.58, -.02+.006*i) for i in range(3)]; f('swy', (.42, .04, .36), .1, YE, 31.58, .014)
    for a0, s in ((231, 'PUMP HALL 4'), (270, 'NO LONE WORK'), (303, 'DEEP INTAKE')): a = radians(a0); b = w.box('sgn', (5.2, .12, 1.1), at(a, 31.7, 5.2), YE, .03); b.rotation_euler = (0, 0, a-pi/2); t = w.text('sgt', s, .62, at(a, 31.6, 4.98), BLK); t.rotation_euler = (pi/2, 0, a-pi/2)
    for i in range(26): a = radians(r.uniform(200, 340)); R = r.uniform(24, 30.5); h = r.choice((.5, .7, 1.0)); w.box('crt', (r.uniform(.7, 1.3), r.uniform(.6, 1), h), at(a, R, h/2), r.choice((OR, S, m('mil', (.08, .10, .06), .7), BLU)), .04, (0, 0, r.uniform(0, 90))) if abs(cos(a)*R-15) > 4 and abs(cos(a)*R) > 10 else None
    for k in range(9):
        a = radians(208+k*14.5); R = r.uniform(18, 27)
        if abs(cos(a)*R+2.1) < 6 and abs(sin(a)*R+16) < 9: continue
        w.tube('hose', [(cos(a)*R+sin(j*.115+k)*1.5+.3*sin(j*.31), sin(a)*R+j*.058, .035) for j in range(78)], .032, r.choice((BLK, BLK, OR)))
    # ---- entrance and the van from outside
    on('S_entrance'); v = w.SET['van']
    w.text('dw', 'DEEPWELL RESCUE', .40, (-.35, -1.075, 1.38), OR, par=v); w.box('stripe', (5.4, .012, .10), (0, -1.068, .82), OR, par=v); [setattr(w.box('chev', (.16, .012, .34), (-2.5+i*.32, -1.074, .60), YE if i % 2 else RED, 0, par=v), 'rotation_euler', (0, radians(35), 0)) for i in range(9)]
    w.box('bar', (1.5, .34, .13), (1.1, 0, 2.43), BLK, .04, par=v); [w.box('blu', (.56, .30, .11), (1.1+s*.40, 0, 2.45), m('beac', (.05, .25, 1), .3, 0, 9.), .04, par=v) for s in (-1, 1)]
    [w.tube('rrail', [(-2.4, y, 2.48), (.2, y, 2.48)], .03, S, v) for y in (-.8, .8)]; [w.tube('rbar', [(x, -.8, 2.48), (x, .8, 2.48)], .025, S, v) for x in (-2.2, -1.4, -.6, .1)]; [w.tube('ladr', [(-2.3, y, 2.55), (.1, y, 2.55)], .03, YE, v) for y in (-.35, .05)]; [w.tube('ladq', [(-2.2+i*.25, -.35, 2.55), (-2.2+i*.25, .05, 2.55)], .02, YE, v) for i in range(10)]; w.cyl('rtube', .13, 2.2, (-1.2, .5, 2.62), OR, rot=(0, 90, 0), par=v)
    [w.box('hl', (.05, .34, .16), (2.80, y, .95), m('headl', (1, .9, .7), .3, 0, 8.), .02, par=v) for y in (-.72, .72)]; [w.box('tl', (.05, .16, .34), (-2.80, y, 1.0), m('taill', (1, .03, .02), .3, 0, 5.), .02, par=v) for y in (-.85, .85)]; w.box('bump', (.22, 2.0, .22), (2.82, 0, .55), BLK, .05, par=v); w.box('bump', (.20, 2.0, .22), (-2.80, 0, .55), BLK, .05, par=v); w.tube('dline', [(-.55, -1.062, .75), (-.55, -1.062, 2.2), (.65, -1.062, 2.2), (.65, -1.062, .75)], .012, BLK, v); w.box('dh', (.20, .05, .05), (-.40, -1.08, 1.12), BLK, .01, par=v); [w.box('mirr', (.10, .22, .30), (2.35, y, 1.75), BLK, .04, par=v) for y in (-1.2, 1.2)]
    [w.cyl('hub', .22, .27, (x, y, .42), S, 20, rot=(90, 0, 0), par=v) for x in (-1.7, 1.7) for y in (-1, 1)]
    for i in range(7): x = -6.5+i*2.4; w.box('jers', (2.1, .5, .8), (x, 8.6, .4), m('conc2', (.30, .30, .29), .9), .10); w.box('jw', (2.0, .02, .16), (x, 8.34, .58), OR if i % 2 else WH)
    for x, s in ((-6.6, 'AUTHORISED CREW ONLY'), (4.2, 'DEPTH 1200 M')): w.box('nb', (3.0, .08, .9), (x, 9.75, 3.2), YE, .02); w.text('nt', s, .20 if len(s) > 16 else .27, (x, 9.69, 3.1), BLK)
    for x in (-10, 6.9): w.cyl('pole', .07, 6, (x, 8.2, 3), S); w.box('flood', (.9, .25, .5), (x, 8.1, 6), STRP, .04)
    for x, y, a, c in ((3.6, 4.6, 12, OR), (4.4, 5.1, -20, m('mil', (.08, .10, .06), .7)), (3.8, 5.6, 40, BLU), (-2.8, 6, 8, S)): w.box('case', (.9, .6, .5), (x, y, .25), c, .05, (0, 0, a)); w.box('caseb', (.92, .07, .52), (x, y, .25), BLK, .01, (0, 0, a))
def plant(w, r, p, R, pot, leaf, n, h):
    x, y, z = p; w.cyl('ppot', R, R*1.7, (x, y, z+R*.85), pot, 20, R*1.2)
    for i in range(n):
        a = r.uniform(0, 2*pi); l = h*r.uniform(.5, 1); o = r.uniform(.25, .9)*l; q = [(x+cos(a)*o*t, y+sin(a)*o*t*.7, z+R*1.6+l*(1.3*t-.62*t*t)) for t in (0, .35, .7, 1)]; w.tube('leaf', q, .006, leaf); w.ball('lf', .034*h/.25, q[2], leaf, (1, .25, 1.7), rot=(r.uniform(-40, 40), r.uniform(-50, 50), math.degrees(a))); w.ball('lf', .030*h/.25, q[3], leaf, (1, .25, 1.6), rot=(r.uniform(-40, 40), r.uniform(-50, 50), math.degrees(a)))
def gravity(w):
    """Gravity again: a hole in the world with a burning disc, held in crooked black iron. No petals"""
    from mathutils import Vector as V, noise
    import people, bmesh
    from people import merge, sweep
    G = w.DIST['grav']; r = random.Random(21)
    for o in list(bpy.data.objects):
        if (o.parent in [j for j, _ in w.JAW] and o.name.split('.')[0] in ('jw', 'tooth')) or (o.parent == G and o.name.split('.')[0] == 'gr'): bpy.data.objects.remove(o, do_unlink=True)
    dress.into(w, 'S_prison'); iron = people.surface('giron', (.030, .027, .027), .52, 0, 0, .8, (.20, .15, .11), 0, .1, .2, .75, 3., .5); bone = people.surface('gfang', (.13, .115, .10), .38, 0, 0, .7, (.42, .36, .28), 0, .1, .2, .25, 3., .4)
    for j, s in w.JAW:
        P, F = [], []; arc = lambda a, R, y: V((sin(a)*R, y, s*cos(a)*R))
        for R, y, th in ((306, -90, 46), (330, -20, 38), (296, -150, 34)): P.append(sweep([arc(radians(-88+176*k/40), R+16*noise.noise(V((k*.31, R, s))), y+14*noise.noise(V((k*.27, s, R)))) for k in range(41)], lambda u, th=th, R=R: th*(.55+.75*sin(pi*u))*(1+.35*noise.noise(V((u*9, R, s)))), 12))
        for i in range(15):   # spikes and broken plates on the back, every one different
            a = radians(-84+168*(i+r.uniform(-.35, .35))/14); L = r.uniform(60, 210); b = arc(a, 318, r.uniform(-120, 20)); t = arc(a+r.uniform(-.25, .25), 318+L, r.uniform(-40, 130)); q = b.lerp(t, .5)+V((r.uniform(-18, 18), r.uniform(-30, 10), 0)); P.append(sweep([b, b.lerp(q, .6), q, q.lerp(t, .6), t], lambda u, z=r.uniform(26, 48): max(1.5, z*(1-u)**.8), 7))
        for i in range(17):   # fangs: long, short, crooked, some broken
            a = radians(-86+172*(i+r.uniform(-.3, .3))/16); L = r.choice((70, 110, 150, 190, 235))*r.uniform(.8, 1.15); y0 = r.uniform(-190, -120); b = arc(a, 300, y0); t = arc(a+r.uniform(-.18, .18), 300-L, y0-r.uniform(30, 120)); q = b.lerp(t, .5)+V((0, -r.uniform(20, 70), 0)); k = 9; Q = [b*(1-u)**2+q*(2*u*(1-u))+t*u*u for u in [x/(k-1) for x in range(k)]]; cut = .28 if r.random() < .22 else 0; F.append(sweep(Q, lambda u, z=r.uniform(20, 36), c=cut: max(1.2, z*((1-u)**.75+c)), 9))
        o1 = merge('jw', P, iron, j); o2 = merge('tooth', F, bone, j)
    def disc(n, r0, r1, tilt, e, col, y=0., spin=1):
        bm = bmesh.new(); N = 160; K = 10; vs = [[bm.verts.new((cos(2*pi*i/N)*(r0+(r1-r0)*k/K), sin(2*pi*i/N)*(r0+(r1-r0)*k/K), 0)) for i in range(N)] for k in range(K+1)]
        [bm.faces.new((vs[k][i], vs[k][(i+1) % N], vs[k+1][(i+1) % N], vs[k+1][i])) for k in range(K) for i in range(N)]; M = bpy.data.materials.new(n); M.use_nodes = True; t = M.node_tree; t.nodes.clear(); Nn = t.nodes.new; L = t.links.new
        g = Nn('ShaderNodeTexCoord'); sx = Nn('ShaderNodeSeparateXYZ'); L(g.outputs['Object'], sx.inputs[0]); ln = Nn('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; L(g.outputs['Object'], ln.inputs[0]); nr = Nn('ShaderNodeVectorMath'); nr.operation = 'NORMALIZE'; L(g.outputs['Object'], nr.inputs[0]); s2 = Nn('ShaderNodeSeparateXYZ'); L(nr.outputs[0], s2.inputs[0])
        rr = Nn('ShaderNodeMapRange'); rr.inputs[1].default_value = r0; rr.inputs[2].default_value = r1; L(ln.outputs['Value'], rr.inputs[0]); c = Nn('ShaderNodeCombineXYZ'); mu = Nn('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 7; L(rr.outputs[0], mu.inputs[0]); L(s2.outputs[0], c.inputs[0]); L(s2.outputs[1], c.inputs[1]); L(mu.outputs[0], c.inputs[2]); nz = Nn('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.6; nz.inputs['Detail'].default_value = 7; nz.inputs['Roughness'].default_value = .62; L(c.outputs[0], nz.inputs['Vector'])
        def m(op, a, b): q = Nn('ShaderNodeMath'); q.operation = op; [L(x, q.inputs[i]) if hasattr(x, 'links') else setattr(q.inputs[i], 'default_value', x) for i, x in enumerate((a, b))]; return q.outputs[0]
        inv = m('SUBTRACT', 1., rr.outputs[0]); st = m('MULTIPLY', m('POWER', m('MULTIPLY', nz.outputs['Fac'], 1.75), 5.), m('POWER', inv, 1.7)); cr = Nn('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*col[0], 1); cr.color_ramp.elements[1].color = (*col[1], 1); L(inv, cr.inputs[0]); em = Nn('ShaderNodeEmission'); L(cr.outputs[0], em.inputs[0]); L(m('MULTIPLY', st, e), em.inputs[1]); tr = Nn('ShaderNodeBsdfTransparent'); ad = Nn('ShaderNodeAddShader'); L(em.outputs[0], ad.inputs[0]); L(tr.outputs[0], ad.inputs[1]); ou = Nn('ShaderNodeOutputMaterial'); L(ad.outputs[0], ou.inputs[0]); M.cycles.emission_sampling = 'NONE'
        e_ = w.empty(n+'e', (0, y, 0), G); e_.rotation_euler = tilt; o = w.add(w.mesh(n, bm, M, True), par=e_); o.visible_shadow = False; SPIN.append((o, spin)); return o
    F_, W_ = (1, .16, .01), (1, .80, .48); disc('accr', 226, 470, (radians(9), radians(-7), 0), 9., (F_, W_), 0, 1.2); disc('halo', 208, 300, (radians(90), 0, 0), 11., (F_, W_), -40, .5)
SPIN = []
def window(w):
    """the first god's face: a deep night sky, not a grid of dots"""
    import bmesh; from mathutils import Matrix, noise
    H = w.DIST['head']; dress.into(w, 'S_prison'); w.CUR[0] = w.COLS['S_prison']; r = random.Random(77)
    for o in list(H.children):
        if o.name.split('.')[0] == 'stars': bpy.data.objects.remove(o, do_unlink=True)
    for n, k, lo, hi, e, c in (('st1', 230, .35, .9, 7., (.70, .82, 1)), ('st2', 34, 1.1, 2.1, 12., (.85, .92, 1)), ('st3', 6, 2.6, 4.2, 20., (1, .93, .80))):
        bm = bmesh.new()
        for i in range(k):
            for _ in range(30):
                x, z = r.uniform(-64, 64), r.uniform(-152, 155)
                if noise.noise((x*.018, z*.018, 3.1))+.9*math.exp(-((x*.8-z*.35+6)/26)**2) > r.uniform(-.35, .95): break
            bmesh.ops.create_icosphere(bm, subdivisions=2, radius=lo+(hi-lo)*r.random()**2, matrix=Matrix.Translation((x, 30-r.random()*46, z)))
        w.add(w.mesh(n, bm, w.old('s5'+n, c, .4, 0, e), True), par=H)
    M = bpy.data.materials.new('nebula'); M.use_nodes = True; t = M.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Roughness'].default_value = 1; b.inputs['Specular IOR Level'].default_value = 0; N = t.nodes.new; L = t.links.new
    g = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, radians(24), 0); mp.inputs['Scale'].default_value = (.016, .016, .007); L(g.outputs['Object'], mp.inputs[0]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.; n.inputs['Detail'].default_value = 8; n.inputs['Roughness'].default_value = .6; n.inputs['Distortion'].default_value = .8; L(mp.outputs[0], n.inputs['Vector']); cr = N('ShaderNodeValToRGB'); E = cr.color_ramp.elements; E[0].position = .42; E[0].color = (0, 0, 0, 1); E[1].position = .80; E[1].color = (.45, .62, 1, 1); q = E.new(.60); q.color = (.02, .07, .26, 1); L(n.outputs['Fac'], cr.inputs[0]); L(cr.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.6; M.cycles.emission_sampling = 'NONE'; w.box('neb', (150, 1, 330), (0, 33, 0), M, par=H)
