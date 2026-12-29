"""The fourteen frames of FREEFALL. v = chest, rot = (lean towards the nose, roll, yaw; 0 looks to -Y, 180 to +Y), L/R = arm (pitch, spread), legs = swing"""
NIGHT = [('Moon', (.35, .55, -.75), 1.5, (.60, .74, 1.), 2), ('Back', (-.25, -.85, -.42), 1.6, (.50, .68, 1.), 3)]
SER = dict(ArmL=(-20, -62, 0), ForeL=(-10, -6, 0), ArmR=(-20, 62, 0), ForeR=(-10, 6, 0), LegL=(-8, -4, 0), LegR=(8, 5, 0), Head=(14, 0, 0))
import numpy as np
def W_(G, h): return h if G['T_'] is None else G['T_']
ea = lambda x: float(np.clip(x, 0, 1)); io = lambda x: (lambda y: y*y*(3-2*y))(ea(x)); eo = lambda x: 1-(1-ea(x))**3
def drift(v=(0, 0, 0), sp=.0, t=0.):
    v = np.array(v, float); return lambda P, r: P+(v+r*sp)*t
def burst(c, t, k=1., g=0., q=2.2):
    """starts packed at c, flies to its place in the still and hangs on"""
    c = np.array(c, float); e = 0. if t <= 0 else (1-np.exp(-t*q))/(1-np.exp(-1.6*q)); return lambda P, r: c+(P-c)*(.02+k*e)-np.array((0, 0, .5*g*max(t, 0)**2))
def zap(G, t, a, b, col, w, seed, on, fps=12., **k):
    """lightning that jumps to a new path every few frames, only between on[0] and on[1]"""
    if G['T_'] is not None and not (on[0] <= t < on[1]): return
    n = 0 if G['T_'] is None else int(t*fps); f = 1. if G['T_'] is None else max(.15, 1-.7*(t-on[0])/(on[1]-on[0])); G['bolt'](a, b, col, w*f, seed+n*31, **k)
def s1(G):
    t = W_(G, 1.05); npa = G['npa']; G['swordmats'](); wl, al = G['wrist']('Arm_R'); wr, ar = G['wrist']('Arm_L'); tip = (wl+wr)/2-al*.35-npa((0, 0, .55)); d = G['unit']((.42, 1., .46)); go = 26*(1-ea(t/.74))**1.15 if G['T_'] is not None and t < .74 else 0
    if go: tip = npa(G['SH']['v'])+npa((-.3, -2.5, -.35))
    G['freesword'](tuple(tip+d*(.4-go)), d, 2.5, 4.2, 40+go*5, 3, .30); G['sparks'](170, tip, -d+npa((0, 0, .5)), 4, 9., .022, 'g', .75, tb=.74, life=1.); G['sparks'](50, tip, -d+npa((0, 0, .3)), 14, 5., .016, 'g', .6, tb=1.05, life=.9)
    zap(G, t, tip, tip+npa((-3.4, -.8, 2.4)), 'b', .035, 3, (.74, 1.7)); zap(G, t, tip, tip+npa((3.0, -.6, -2.6)), 'b', .03, 8, (.74, 1.5))
def s2(G): pass
S3 = (((5.2, -2, 3.6), (-.10, -1., -.10), 3., 40, .55), ((-6.5, 14, 6), (.35, -1., -.35), 3., 70, 1.0), ((8.5, 22, 9), (-.3, -1., -.4), 3., 20, 1.5), ((-3.8, -4, -4.2), (.05, -1., .10), 3., 100, 1.9), ((-10, 30, 13), (.3, -1., -.4), 3., 50, 2.9), ((3.2, 34, 14), (-.1, -1., -.45), 3., 10, 3.5))
FOOT = -2.62
def s3(G):
    t = W_(G, 1.35); npa = G['npa']; G['swordmats'](); v = npa(G['SH']['v']); on = G['T_'] is not None; f = np.array((0, 0, FOOT)); d1 = npa((.12, 1., .02)); jump = ea((t-2.40)/.55)
    G['freesword'](tuple(v+f+d1*(24-13.5*t if on else 9.5)+npa((0, 0, -7*jump**1.4))), d1, 3.6, 4.2, 90, 1, .30)
    d2 = npa((-.16, 1., .04)); c2 = 1-io((t-2.2)/.9) if on else 1; G['freesword'](tuple(v+f+d2*(26-13.*(t-3.1) if on else 60)+npa((-5*c2, 0, 5*c2))), d2, 3.6, 4.2, 90, 2, .30)
    for i, (p, d, s, r, h) in enumerate(S3): p, d = npa(p), npa(d); q = p+d/np.linalg.norm(d)*(52*(t-h) if on else 0); G['freesword'](q, d, s, 3.9, r+t*90*(i % 2), 10+i, .22)
    G['sparks'](90, v+f+npa((0, .4, 0)), (0, -1, .6), 5, 5., .018, 'g', .5, tb=2.36, life=.6); G['sparks'](90, v+f+npa((0, .4, 0)), (0, -1, .6), 6, 5., .018, 'g', .5, tb=3.12, life=.6)
def s4(G):
    t = W_(G, 2.15); UW = G['UW']; npa = G['npa']; G['swordmats'](); a = 1 if G['T_'] is None else ea((t-1.36)/.64)**2; b = UW(.45, .49, 14.6); f = npa(UW(.88, .40, 24)); q = f*(1-a)+npa(b)*a; G['freesword'](tuple(q), (-1., -.15, -.30), 1.9, 3.9, 30, 2); G['sparks'](260, b, (.2, -.3, 1.), 5, 9., .024, 'g', 1.1, tb=2.0, life=1.); zap(G, t, npa(b), npa(b)+npa((3.5, .8, 5.6)), 'b', .05, 2, (2.0, 2.8)); zap(G, t, npa(b), npa(b)+npa((-5., .5, -4)), 'g', .04, 6, (2.0, 2.6))
    if t < 1.36 and G['T_'] is not None:
        for tt, x in ((.17, .30), (1.0, .66)):
            if tt-.02 <= t < tt+.16: G['bolt'](UW(x, -.05, 60), UW(x+.12, .75, 64), 'b', .16, int(tt*50), e=30.)
def s5(G):
    t = W_(G, 1.15); on = G['T_'] is not None; npa = G['npa']; UW = G['UW']; G['swordmats'](); wl, al = G['wrist']('Arm_R'); wr, ar = G['wrist']('Arm_L'); f = G['FOES']['B']; hp = np.array(f['J']['Head'].matrix_world@G['V']((0, .3, .9)))
    e = npa(UW(.80, .30, 14)); d = G['unit']((.10, .75, .62))
    if on: a0, a1, a2 = npa(UW(.88, .44, 15)), npa(UW(.98, .14, 12)), hp; x = io(t/.95); y = ea((t-.95)/.53)**2; e = (a0*(1-x)+a1*x)*(1-y)+a2*y if t < 1.48 else npa(UW(.42, .30, 13))*eo((t-1.48)/.8)+G.setdefault('_h5', a2)*(1-eo((t-1.48)/.8)); d = G['unit'](npa((.10, .75, .62))*(1-y)+npa((-.9, .55, .10))*y) if t < 1.48 else G['unit']((-1., .3, -.35+.4*(t-1.48)))
    if on and t < 1.48: G['_h5'] = hp
    G['freesword'](tuple(e+d*9.), d, 2.6, 4.0, 65, 4, .24); h = e-d*2.2; a = np.linspace(0, 5*np.pi, 60); sd = G['unit'](np.cross(d, (0, 0, 1))); up = np.cross(sd, d); fl_ = ea(t/.32) if on else 1; h1 = wl+(h-wl)*fl_; sag = (.25+.75*(1-ea((t-.3)/.3))) if on else 1
    G['chain']([wl-al*.3, wl+(h1-wl)*.2+npa((.3, -.2, .2)), (wl+h1)/2+npa((.6, -.6, -1.2))*sag, h1-npa((.6, .7, .5))*fl_]+([tuple(h+d*(t_/a[-1]*2.2)+sd*np.cos(t_)*.75+up*np.sin(t_)*.62) for t_ in a[::3]] if fl_ >= 1 else [tuple(h1)]), .46); G['chain']([wr-ar*.3, wr+npa((.7, -.4, -1.4)), (wl+wr)/2+npa((0, -.7, -1.7)), wl+npa((-.5, -.3, -.8)), wl-al*.2], .40)
    p = G.setdefault('_h5b', hp) if t < 1.48 or not on else G.get('_h5', hp); k = 0 if not on else t-1.48; G['sparks'](300, p, (.1, -.3, .9), 7, 11., .03, 'g', 1.1, tb=1.48, life=1.2)
    if k >= 0: G['shards'](90, p+npa((-.4, -.5, .4)), (2.6, 2., 2.4), .5, 3, 'gold', mo=burst(p, k, 1.2, 2.) if on else None, spin=200*max(k, 0))
    for o in f['obs']:
        if o.name.startswith('Halo'): o.hide_render = on and k >= 0
    zap(G, t, p, p+npa((6, 1, 6)), 'g', .05, 4, (1.48, 2.2)); zap(G, t, p, p+npa((-6, 1, 3)), 'b', .05, 14, (1.48, 2.3))
def s6(G):
    t = W_(G, 2.9); UW = G['UW']; zap(G, t, UW(.22, .08, 48), UW(.02, .62, 50), 'r', .35, 5, (1.9, 9.), 6., e=30.); zap(G, t, UW(.80, .05, 48), UW(.98, .58, 50), 'r', .35, 9, (2.2, 9.), 6., e=30.)
def s7(G):
    t = W_(G, .95); on = G['T_'] is not None; npa = G['npa']; UW = G['UW']; G['rockm']('debris', (.050, .048, .050), (.020, .019, .021), (1., .05, .01), 7., 1.2, .016, (.55, .68)); k = t-.68; c = npa(UW(.38, .50, 15)); G['rocks'](110, (0, 15, 10), (9, 3, 8), 1.6, 'debris', 12, 3., mo=burst(c, k, 1., 0., 1.4) if on else None, spin=70*max(k, 0)); G['sparks'](260, UW(.38, .53, 14), (0, -.4, -.5), 9, 13., .04, 'r', 1., tb=.68, life=1.2); q = UW(.38, .54, 13); zap(G, t, q, (-6, 0, -6), 'b', .06, 4, (.68, 1.5)); zap(G, t, q, (6, -1, -5), 'r', .07, 6, (.68, 1.7))
BLOW_ = (.55, 1.45, 2.3, 3.2, 4.15)
def s8(G):
    t = W_(G, .85); on = G['T_'] is not None; npa = G['npa']; UW = G['UW']; z0 = npa((0, 0, G.get('FALLZ', 0) if on else 0)); G['rockm']('debris', (.115, .112, .108), (.060, .060, .062), None, 0, .8, .001, (.9, .95))
    fall = (lambda P, r: P+z0+np.column_stack([r[:, 0]*.3*t, r[:, 1]*.2*t, 6-(2.6+.9*r[:, 2])*t])) if on else None; G['rocks'](110, (1.2, 6, 5), (3.6, 2.2, 9), .95, 'debris', 6, 3.4, mo=fall, spin=90*t); G['shards'](260, (0, 3, 2), (6, 3, 12), .55, 5, mo=(lambda P, r: P+z0+np.column_stack([r[:, 0]*.5*t, r[:, 1]*.3*t, 5-(2+1.2*r[:, 2])*t])) if on else None, spin=160*t)
    G['swordmats']()
    for i, b in enumerate(BLOW_ if on else (.55,)): p = npa(UW(.47, .50, 13)); G['sparks'](150, p, (0, -.6, .8), 6+i, 8., .024, 'g', 1., tb=b, life=.7); zap(G, t, p, p+npa(((-1)**i*4, -.5, 3)), 'b', .04, 5+i*7, (b, b+.35))
    y = (t*1.3) % 1 if on else 0; G['freesword'](UW(.18, .62-(.9*(.5-y) if on else 0), 12), (.15, .1, -1.), 2.4, 3.9, 20, 5); G['freesword'](UW(.88, .55-(1.1*(.55-(t*1.05+.4) % 1) if on else 0), 13), (-.2, 0, -1.), 2.4, 3.9, 70, 8)
    G['lamp']('Shaft', tuple(z0+npa((0, 4, 40))), tuple(z0+npa((0, 4, 0))), 6, 17000, (.6, .76, 1.)); G['point']('Room', tuple(z0+npa((-5, 9, -9))), 2600, (1., .70, .42), 2.); G['point']('Room2', tuple(z0+npa((6, 12, -2))), 2200, (.62, .78, 1.), 2.); h = max([0]+[np.exp(-(t-b)*6) for b in BLOW_ if t >= b]) if on else 1; G['point']('Hit', UW(.45, .55, 11), 150+1100*h, (1., .6, .25), .3); G['point']('Fill', UW(.5, .2, 9), 700, (.75, .85, 1.), 1.5)
S9 = ((3.2, 1.1, .30), (-3.6, -3., .80), (3.8, -6., 1.30), (-2.4, -9., 1.85), (4.4, -13., 2.40))
def s9(G):
    t = W_(G, 1.9); on = G['T_'] is not None; npa = G['npa']; G['swordmats'](); g = np.random.default_rng(3); vz = lambda x: 62-32*x if on else 1.2
    for i, (x, dz, h) in enumerate(S9):
        z = vz(h)+dz-2.5; d = npa((g.normal()*.12, 1., -.45)); k = t-h if on else .4; back = 60*max(0, -k); quiver = .10*np.exp(-max(k, 0)*5)*np.sin(k*70) if k > 0 else 0; G['freesword'](npa((x, 1.6, z))-G['unit'](d)*back+npa((quiver, 0, 0)), d, 2.4, 3.9, 20+30*i, i)
        if k >= 0: G['shards'](90, (x, -1.4, z-.5), (1.9, 1.5, 2.6), .55, 20+i, mo=burst((x, -.2, z), k, 1., 7.) if on else None, spin=240*k); G['sparks'](50, (x, -.3, z), (0, -1., .3), 40+i, 6., .02, 'g', .7, tb=h, life=.6)
        else: G['shards'](90, (x, -1.4, z-.5), (1.9, 1.5, 2.6), .55, 20+i, mo=lambda P, r: P*0+np.array((0, 60, 0)))
    v = npa(G['SH']['v']) if on else npa((0, -3.3, 0)); G['sparks'](50, v+npa((0, 2.9, 1.0)), (0, -.5, 1.), 4+int(t*12), 4., .018, 'b', .6)
def s10(G):
    t = W_(G, 2.6); on = G['T_'] is not None; npa = G['npa']; G['swordmats']()
    for i, (p, d) in enumerate((((-1.7, -.4, 3.6), (.42, .10, -1.)), ((.6, .8, 4.0), (-.10, -.20, -1.)), ((-3.6, .8, 1.6), (.85, -.10, -.6)), ((4.2, 1.2, 1.4), (-.90, -.2, -.5)))): d = G['unit'](d); G['freesword'](npa(p)-d*(9*(1-io(t/2.4)) if on else 0), d, 2.3, 3.9, 30*i+t*25, i)
    G['drops'](3800, (0, 2, 2), (15, 15, 17), .045, 4, 1.2, mo=drift((0, 0, -1.0), .06, t) if on else None); G['rockm']('debris', (.050, .048, .050), (.020, .019, .021), None, 0, 1.2, .001, (.9, .95)); G['rocks'](60, (0, 6, -8), (9, 6, 4), .9, 'debris', 5, 3., mo=drift((0, 0, .8), .2, t) if on else None, spin=25*t)
def s11(G):
    t = W_(G, 1.1); on = G['T_'] is not None; npa = G['npa']; UW = G['UW']; G['swordmats'](); f = G['FOES']['A']; g = np.random.default_rng(5); hd = f['J']['Head'].matrix_world; T = f['J']['Torso'].matrix_world; v = npa(G['SH']['v'])
    for i, (p, J_) in enumerate((((.10, -.60, .70), hd), ((-.55, -.55, 1.5), T), ((.42, -.55, 1.15), T), ((-.20, -.55, .72), T), ((.70, -.55, 1.72), T))):
        q = np.array(J_@G['V'](p)); d = G['unit'](q-npa((-8.+i*4., -26, 6.+7*(i%3)))); hit = .88+.05*i; e = q+d*4.0
        if on and t < hit: st = v+npa((-4+2.2*i, 1.5, 3.2-1.1*abs(i-2))); x = ea((t-.56)/(hit-.56))**2.; d0 = npa((.4-.2*i, .2, -1.)); tw_ = io((t-.15)/.4); d = G['unit'](d0/np.linalg.norm(d0)*(1-tw_)+d*tw_); e = st*(1-x)+e*x
        G['freesword'](tuple(e), d, 3.0 if not on else 2.2+.8*ea((t-.5)/.4), 3.9, 40*i, i); G['sparks'](40, q, -d, 30+i, 10., .05, 'g' if i else 'r', .8, tb=hit, life=.9)
    q = np.array(hd@G['V']((0, -.9, 1.1))); [zap(G, t, q, q+npa((14*np.cos(a), -5, 12*np.sin(a))), 'r', .10, 50+i, (.88, 2.2), 8.) for i, a in enumerate((.7, 2.6))]; G['rockm']('debris', (.045, .043, .045), (.018, .017, .019), (1., .05, .01), 8., 1.2, .016, (.52, .66)); k = t-.88
    if on and k < 0: G['rocks'](130, (0, 12, 8), (9, 5, 9), 1.5, 'debris', 8, 3., mo=lambda P, r: P*0+np.array((0, 60, -200)))
    else: G['rocks'](130, UW(.56, .40, 31), (9, 5, 9), 1.5, 'debris', 8, 3., mo=burst(q, k, 1., 1.5, 1.8) if on else None, spin=80*max(k, 0)); G['point']('Break', tuple(q-npa((0, 3, 0))), 4000*np.exp(-max(k, 0)*1.5)+800, (1., .16, .05), 1.)
CARS = (((-9.6, 15, 7.5), (28, -24, 62)), ((9.8, 24, 11.), (-34, 38, 120)), ((-8.2, 46, 9), (14, 50, 20)), ((8.6, 58, 5.), (40, 12, 80)))
def s12(G):
    t = W_(G, 1.9); on = G['T_'] is not None; npa = G['npa']; k = t-.5 if on else 1.4; L = []
    for i, (p, r) in enumerate(CARS): x = eo((k-.05-.012*p[1])/1.5) if on else 1; L.append(((p[0], p[1], .15+(p[2]-.15)*x), (r[0]*x, r[1]*x, 90+(r[2]-90)*x), .82))
    G['cars'](L); G['rockm']('debris', (.034, .035, .037), (.016, .017, .018), None, 0, 1., .001, (.9, .95)); hid = lambda P, r: P*0+np.array((0, 0, -60.)); G['rocks'](190, (0, 6, 5), (8.5, 8, 4.), 1.5, 'debris', 6, 2.8, .45, mo=None if not on else hid if k < 0 else burst((0, 2, -.6), k, 1., 1.0, 2.6), spin=60*max(k, 0)); G['shards'](420, (0, 14, 9), (13, 14, 7), .5, 5, mo=None if not on else hid if k < 0 else (lambda P, r: np.column_stack([np.sign(P[:, 0])*15+(P[:, 0]-np.sign(P[:, 0])*15)*eo(k/1.4), P[:, 1], P[:, 2]+2-1.2*k])), spin=120*max(k, 0)); G['drops'](3000, (0, 4, 8), (14, 16, 9), .05, 4, 2.5, mo=(lambda P, r: P-np.array((0, 0, 1.))*(16*t if t < .5 else 8+2.0*eo((t-.5)/1.6))+np.array((0, 0, 8.))) if on else None)
    c = npa((.2, .4, 3.6)); G['sparks'](160, c, (0, -.2, 1.), 3, 10., .03, 'b', 1., tb=.5, life=1.1); [zap(G, t, npa((.2, .4, 3.2)), p, 'b', .030, 60+i, (.5, .95)) for i, p in enumerate(((-8, 3, .8), (8.5, 2, .7)))]; (k >= 0) and G['point']('Fist', (.2, .2, 4.4), 300+1800*np.exp(-k*2.5), (.35, .60, 1.), .3)
CARS13 = (((-7.8, 9, 6.4), (24, -18, 70)), ((8.0, 14, 9.6), (-28, 30, 110)), ((-9.5, 36, 12), (10, 60, 20)), ((7.5, 48, 5.), (30, 10, 85)))
def s13(G):
    t = W_(G, 3.2); on = G['T_'] is not None; npa = G['npa']; G['lamp']('CarL', (-1, 1, 15), (-8, 10, 6), 5, 7000, (.55, .72, 1.)); G['lamp']('CarR', (9, 5, 1.5), (8, 15, 9), 4, 5000, (1., .62, .30)); G['lamp']('Far', (0, 60, 30), (0, 10, 4), 14, 14000, (.45, .64, 1.)); G['cars']([((p[0], p[1], p[2]+.12*t), (r[0]+2.2*t*(-1)**i, r[1]+1.5*t, r[2]+1.8*t), .82) for i, (p, r) in enumerate(CARS13)])
    G['rockm']('debris', (.034, .035, .037), (.016, .017, .018), None, 0, 1., .001, (.9, .95)); keep = lambda p: abs(p[0]) > 1.9 or p[2] > 7; G['rocks'](120, (0, 12, 6), (9, 9, 4.), 1.2, 'debris', 7, 3., .45, mo=(lambda P, r: np.where((np.abs(P[:, :1]) < 2.4) & (P[:, 2:] < 7.5), P+np.array((4.5, 0, 0))*np.sign(P[:, :1]+1e-6), P)+r*.05*t) if on else None, spin=9*t); G['shards'](520, (0, 6, 6), (9, 10, 5), .42, 6, keep=keep, mo=drift((0, 0, .03), .05, t) if on else None, spin=14*t); G['drops'](5200, (0, 5, 7), (13, 14, 7), .035, 5, 1.05, mo=drift((0, 0, -.04), .015, t) if on else None)
def s14(G):
    t = W_(G, 1.9); on = G['T_'] is not None; npa = G['npa']; k = t-.72; fall = 0 if k < 0 else 5.2*k*k; op = 0 if on and t < 1.42 else (eo((t-1.42)/.5) if on else 1); G['emit']('third', (.62, .30, 1.), 60.); a = np.linspace(-1, 1, 80)
    if op: G['tubes']('Slit', [(np.stack([.16*np.sin(a*9+t*3)*(1-a*a), 0*a, 0*a], 1)+npa(G['UW'](.66, .33, 72))+np.stack([0*a, 0*a, 17*a*op], 1), (.60*(1-a*a)+.03)*(.3+.7*op))], 'third', None, 12); G['lamp']('Third', (0, 94, 27), (0, 0, 3), 9, 90000*op, (.60, .32, 1.))
    G['lamp']('Night', (0, 60, 30), (0, 10, 4), 14, 9000, (.45, .64, 1.)); down = lambda P, r: np.column_stack([P[:, 0]+r[:, 0]*.04*t, P[:, 1], np.maximum(P[:, 2]-fall, .05)]); G['shards'](320, (0, 7, 5), (7, 8, 6), .40, 6, keep=lambda p: p[1] > 1.5 or abs(p[0]) > 3, mo=down if on else None, spin=14*t+260*min(max(k, 0), 1.1)); G['drops'](3600, (0, 5, 6), (11, 12, 8), .022, 5, 1.1 if on and k < 0 else 9., mo=(lambda P, r: np.column_stack([P[:, 0], P[:, 1], (P[:, 2]+2-(9.*k if k > 0 else 0)*(1.3+.2*r[:, 0])) % 16-1.])) if on else None)
    G['rockm']('debris', (.034, .035, .037), (.016, .017, .018), None, 0, 1., .001, (.9, .95)); G['rocks'](90, (0, 16, 5.5 if on else 1.5), (9, 9, 3. if on else 1.4), 1.1, 'debris', 7, 3., .45, mo=down if on else None, spin=9*t+90*min(max(k, 0), .8)); y = lambda z: max(z-fall, .15); G['cars']([((-9.4, 26, y(6.) if on else 2.6), (12, 168, 70), .82), ((8.8, 36, y(8.) if on else 1.8), (-20, 20, 120), .82)])
STORM = dict(sun=(.25, .75, .42), cover=.62, storm=1., alt=300, flash=.12, off=(4200, 900), dark=.40)
CITY = (300., (.150, .085, .050), (.012, .020, .046), .92); WN = ((.012, .018, .034), 1.)
SUNB = [('Sun', (-.70, .55, -.40), 3.4, (1., .95, .88), .6)]
SHOTS_ = {
 1: dict(sv=(.60, .47, 12.5), rot=(-4, 4, 8), L=(98, -12), R=(98, -12), legs=(24, 8), head=8, cam=(0, -12, 2.2), at=(0, 8, -1.), lens=25, roll=-9, place='space', earth=95, build=s1, aura={'1': .75}, flow=(.3, 1.), suns=SUNB, world=((.010, .016, .030), 1.), wind=.8),
 2: dict(sv=(.31, .67, 15), rot=(8, 6, 168), L=(18, 34), R=(14, 38), legs=(12, 8), head=-14, cam=(-2.6, -19, -5.4), at=(.1, 8, 1.9), lens=27, roll=4, place='space', earth=70, foes=[dict(kind='B', sp=(.59, .33, 21), rot_=(10, 0, -8), pose=SER, ws=2.0)], fl={'B': (520, 1700)}, aura={'1': .7, '2': .5}, suns=SUNB, world=((.010, .016, .030), 1.), wind=.7),
 3: dict(v=(0, 0, 3.5), rot=(34, -6, 172), L=(40, 34), R=(-50, 30), legs=(46, 40), head=-26, cam=(-4.4, -11.5, 4.6), at=(.7, 9, 2.6), lens=22, roll=-9, vk=1.9, foes=[dict(kind='B', sp=(.34, .25, 36), rot_=(10, 0, 0), pose=SER, ws=2.1)], fl={'B': (500, 1800)}, build=s3, sky=dict(sun=(-.45, .85, .13), cover=.52, storm=0., alt=880, flash=0., off=(800, 300), dark=.72), aura={'1': .7, '2': .5}, flow=(0, -.5), suns=[('Sun', (.45, -.85, -.22), 3.6, (1., .72, .46), 1.)], world=((.12, .16, .26), 1.), ev=.72),
 4: dict(sv=(.29, .54, 14.5), rot=(26, 10, 96), L=(108, 10), R=(96, 6), legs=(34, 6), head=-14, cam=(0, -15, -3.4), at=(.2, 0, .7), lens=30, roll=7, foes=[dict(kind='B', sp=(.72, .47, 15.5), rot_=(-4, -10, -66), pose=dict(ArmR=(-96, 14, 0), ForeR=(-8, 0, 0), ArmL=(20, -48, 0), LegL=(-24, 0, 0), LegR=(26, 0, 0)), ws=1.7)], fl={'B': (200, 2200)}, build=s4, vk=.6, sky=dict(STORM, flash=.30, cover=.58, dark=.42), aura={'1': .7, '2': .4}, suns=[('Flash', (.10, .9, -.35), 1.6, (.70, .82, 1.), 2)], world=((.012, .018, .030), 1.), wind=1.4),
 5: dict(sv=(.27, .68, 11), rot=(-10, -16, 200), L=(118, 24), R=(60, 20), legs=(-16, 34), head=-8, cam=(-5.6, -12.5, -7.6), at=(1.7, 6, 1.9), lens=22, roll=-14, foes=[dict(kind='B', sp=(.60, .40, 16), rot_=(-14, 16, 14), pose=dict(SER, Head=(-16, 14, 20)), ws=1.9)], fl={'B': (520, 1900)}, build=s5, sky=dict(STORM, cover=.55), aura={'1': .7, '2': .4}, suns=[('Flash', (.4, .6, -.5), 1.2, (.6, .75, 1.), 3)], wind=1.6),
 6: dict(sv=(.27, .77, 14), rot=(0, 0, 170), L=(12, 26), R=(8, 28), legs=(8, 5), head=-22, cam=(-1.2, -13.5, -4.6), at=(-.2, 30, 9.5), lens=25, roll=0, foes=[dict(kind='B', sp=(.76, .73, 17), rot_=(2, 0, -8), pose=SER, ws=1.1), dict(kind='A', sp=(.5, .30, 36), anchor=('Head', (0, -.6, .6)), rot_=(24, 0, 0), s=7., pose=dict(Head=(12, 0, 0)))], fl={'B': (260, 1500), 'A': (900, 2300)}, build=s6, sky=dict(STORM, cover=.60, flash=.05, dark=.28), aura={'1': .6, '2': .35, '3': .32}, wind=1.1),
 7: dict(sv=(.36, .66, 10.5), rot=(-12, 8, 184), L=(74, 50), R=(66, 54), legs=(-26, 30), head=-16, cam=(3.2, -9.5, -7.4), at=(-.2, 7, 5.6), lens=19, roll=10, foes=[dict(kind='A', sp=(.42, .37, 24), anchor=('ForeR', (0, 0, -1.2)), rot_=(14, 0, 10), s=7., pose=dict(ArmR=(-88, -8, 0), ForeR=(-4, 0, 0), ArmL=(30, -40, 0), Head=(4, 0, -16)), fly=(.5, .8, .5))], fl={'A': (900, 2300)}, build=s7, sky=dict(STORM, cover=.55, off=(2200, 5200), dark=.34), aura={'1': .8, '3': .32}, wind=1.9, suns=[('Flash', (-.3, .5, -.6), .9, (.6, .75, 1.), 3)]),
 8: dict(sv=(.36, .64, 12.5), rot=(-28, -10, 150), L=(118, 34), R=(96, 40), legs=(-30, 24), head=14, cam=(1.6, -11.5, 1.2), at=(.2, 6, 6.6), lens=20, roll=-7, place='floors', foes=[dict(kind='B', sp=(.62, .31, 16), rot_=(54, 8, 14), pose=dict(ArmR=(-140, 14, 0), ArmL=(-30, -50, 0), LegL=(20, 0, 0), LegR=(34, 0, 0), Head=(-26, 0, 0)), ws=1.2, fly=(-.2, .5, 1.))], fl={'B': (520, 1600)}, build=s8, aura={'1': .7, '2': .4}, flow=(0, 1.), wind=1.9, world=((.085, .10, .14), 1.), ev=1.3),
 9: dict(v=(0, -3.3, 0), rot=(108, 0, 0), L=(46, 30), R=(-60, 24), legs=(44, 40), head=-34, cam=(-2.5, -5.6, 11.5), at=(.5, -5.8, -24), lens=20, roll=34, place='facade', foes=[dict(kind='B', sp=(.74, .27, 34), rot_=(-62, 0, 160), pose=SER, ws=1.7)], fl={'B': (460, 1700)}, build=s9, aura={'1': .7, '2': .5}, suns=NIGHT, wind=1.9, world=WN, haze=(900., (.10, .062, .040), (.012, .020, .046), .9)),
 10: dict(sv=(.42, .60, 13.5), rot=(-8, 0, 14), L=(74, 66), R=(70, 72), legs=(10, 26), head=-6, cam=(-5, -14, -3), at=(1.5, 6, 2.6), lens=22, roll=-6, place='city', pargs=(9, 1, True, 3, 34., (100, 210)), lift=46, foes=[dict(kind='B', sp=(.30, .24, 20), rot_=(40, 0, 14), pose=SER, wing=range(0, 6, 2), ws=1.6), dict(kind='A', sp=(.74, .36, 34), anchor=('Head', (0, -.6, .6)), rot_=(16, 0, 14), s=7., pose=dict(ArmR=(6, 58, 0), ForeR=(-16, 0, 0), Head=(4, 0, 4)), fly=(.8, .5, .3))], fl={'B': (420, 1700), 'A': (900, 2200)}, build=s10, aura={'1': .7, '2': .4, '3': .32}, suns=NIGHT, wind=.5, world=WN, haze=CITY),
 11: dict(sv=(.27, .73, 13), rot=(14, -8, 190), L=(100, 26), R=(-24, 44), legs=(26, 10), head=-18, cam=(-3, -22, 0), at=(1.2, 8, 8.), lens=24, roll=-8, place='city', pargs=(9, 1, True, 3, 34., (100, 210)), lift=46, foes=[dict(kind='A', sp=(.56, .36, 36), anchor=('Head', (0, -.6, .6)), rot_=(-6, 0, -4), s=7., pose=dict(Head=(-14, 8, 6), ArmL=(10, -58, 0), ArmR=(8, 60, 0), ForeR=(-20, 0, 0)), fly=(.6, .6, .5))], fl={'A': (900, 2300)}, build=s11, aura={'1': .9, '3': .32}, suns=NIGHT, world=WN, haze=CITY),
 12: dict(v=(.4, 3.0, 6.9), rot=(26, 0, 6), vk=1.1, L=(24, 4), R=(-70, 34), legs=(-34, 26), head=8, cam=(2.8, -11.5, 11.), at=(.1, 3.2, 5.2), lens=22, roll=5, place='city', crater=(0, 3, 13, 2.0), foes=[dict(kind='A', pos=(.4, -1, 2.6), anchor=('Head', (0, -.6, .6)), rot_=(-84, 0, 176), s=7., pose=dict(ArmL=(-20, -70, 0), ArmR=(-20, 70, 0)))], fl={'A': (260, 700)}, build=s12, aura={'1': .9, '3': .12}, suns=NIGHT, wind=1.6, world=WN, haze=CITY),
 13: dict(v=(0, 0, 2.95), rot=(3, 0, 4), L=(-10, 9), R=(12, 9), legs=(16, 14), head=4, cam=(-1.7, -13., 1.7), at=(.2, 6, 5.0), lens=27, roll=-2, place='city', build=s13, aura={'1': .35}, suns=NIGHT, wind=.25, world=WN, fst=4., haze=CITY),
 14: dict(v=(.3, 0, 2.95), rot=(2, 0, -14), L=(74, 4), R=(-4, 12), legs=(4, 4), head=6, cam=(2.2, -11.6, 2.4), at=(-.5, 6, 5.6), lens=26, roll=3, place='city', build=s14, aura={'1': .5}, suns=NIGHT, wind=.6, world=WN, fst=4., haze=CITY),
}
