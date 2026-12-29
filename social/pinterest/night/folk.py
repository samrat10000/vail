"""Blocky people with sculpted clothes. Person(...) builds the body from a pose, hair() and face() finish the head."""
def folds(p, amp, seed, sc=2.2, ang=.5):
    """long pulled creases plus fine crumple"""
    q_ = p@np.array(Euler((0, ang, .3)).to_matrix(), 'f4'); a = fnoise(q_*np.array([.55, .8, 2.3], 'f4'), sc, seed, 3); b = fnoise(q_*np.array([1.5, 1., .5], 'f4'), sc*1.3, seed+7, 2); return amp*((1-np.abs(a)*2.6)*.75+(1-np.abs(b)*2.4)*.35)
def fist(p, s=1.):
    d = box(p, (0, 0, 0), (.40, .36, .34), .13)
    for i in range(4): x = -.285+.19*i; d = su(d, path(p, [((x, -.18, .20), .115), ((x, -.33, .02), .110), ((x, -.24, -.24), .10)], .03), .022)
    return su(d, path(p, [((-.36, -.10, .16), .11), ((-.30, -.36, .13), .10), ((-.05, -.43, .10), .085)], .03), .03)
def palm(p):
    """open hand, fingers along -Z spread, palm to -Y"""
    d = box(p, (0, 0, .06), (.38, .19, .30), .12)
    for i, (x, sp_, l) in enumerate(((-.29, -.16, .40), (-.10, -.05, .50), (.10, .05, .48), (.28, .16, .38))): d = su(d, path(p, [((x, 0, -.12), .105), ((x+sp_*.6, -.05, -.18-l*.5), .095), ((x+sp_, -.12, -.18-l), .080)], .03), .05)
    return su(d, path(p, [((-.34, -.05, .16), .12), ((-.56, -.16, -.04), .10), ((-.62, -.26, -.22), .08)], .03), .06)
def bootf(p, L=1.):
    """toe to -Y, sole at z=-.5"""
    d = box(p, (0, .02, -.02), (.47, .47, .40), .14); d = su(d, box(p, (0, -.26, -.25), (.46, .58, .20), .16), .12); d = d+.012*np.cos(p[..., 2]*30)*np.exp(-((p[..., 2]-.16)/.16)**2)+fnoise(p, 3, 5, 3)*.018
    for i in range(5): d = su(d, path(p, [((-.20, -.50-.02*i-.05*(4-i), -.04+.085*i-.0), .026), ((.20, -.50-.02*i-.05*(4-i), -.04+.085*i), .026)], .02), .012)
    return np.maximum(d, -(p[..., 2]+.38))
def solef(p):
    d = box(p, (0, -.20, -.44), (.50, .68, .085), .06); g_ = np.abs((p[..., 1]*4.2) % 1-.5)-.30; return np.maximum(d, -np.maximum(np.maximum(g_, p[..., 2]+.445), .44-np.abs(p[..., 0])-.10)*1.)
class Person:
    def __init__(s, root, m, hip=(0, 0, 2), chest=(0, 0, 0), waist=None, hands=((-1.6, -.2, 2), (1.6, -.2, 2)), poles=((-1, .6, -.4), (1, .6, -.4)), feet=((-.55, 0, .5), (.55, 0, .5)), knees=((-.2, -1, 0), (.2, -1, 0)), head=(0, 0, 0), toes=None, hand=('fist', 'fist'), hand_dir=(None, None), seed=1, step=.018, sleeve=True, boots=True, bare=(), clamp=False):
        """root units are studs: torso 2x1x2 above the hip point; hands and feet are points in root space"""
        s.r, s.m = root, m; s.T = empty('Torso', V(hip), chest, root); s.C = empty('Chest', (0, 0, 1), (0, 0, 0), s.T); bpy.context.view_layer.update(); inv = root.matrix_world.inverted(); W = lambda e, p: inv@(e.matrix_world@V(p))
        def torso(p): z = p[..., 2]; d = box(p, (0, 0, 0), (1.0, .50, 1.0), .15); return d+folds(p, .030, seed, 1.7, .9)*np.clip(1.2-np.abs(z)*.3, 0, 1)
        s.torso = sculpt('Torso', torso, (-1.15, -.65, -1.12), (1.15, .65, 1.12), step, m['top'], s.C); s.H = empty('Head', (0, 0, 1.04), head, s.C); s.HB = empty('HeadBlock', (0, 0, .60), (0, 0, 0), s.H); s.up, s.lo, s.ha, s.th, s.sh, s.ft = [], [], [], [], [], []
        def seg(L, hx, sd_, bend):
            def f(p): z = p[..., 2]; t = np.clip(-z/L, 0, 1); d = box(p, (0, 0, -L/2), (hx, hx, L/2+.10), .15); return d+folds(p, .034, sd_, 2.1, .6*(-1)**sd_)*(.45+.55*np.exp(-((t-bend)/.33)**2))
            return f
        for i, sg in enumerate((-1, 1)):
            a = W(s.C, (sg*1.47, 0, .66)); h = V(hands[i]); h = a+(h-a).normalized()*min((h-a).length, 1.99) if clamp else h; u, l = ik('Arm', a, h, 1.0, 1.02, poles[i], root); s.up.append(u); s.lo.append(l)
            sculpt('Upper', seg(1.0, .455, seed+3+i, 1), (-.62, -.62, -1.25), (.62, .62, .22), step, m.get('sleeve', m['top']), u); sculpt('Lower', seg(.86, .44, seed+5+i, 0), (-.60, -.60, -1.08), (.60, .60, .20), step, m.get('fore', m.get('sleeve', m['top'])), l)
            if clamp: bpy.context.view_layer.update()
            hd_ = hand_dir[i]; z_ = V(hd_[0]) if hd_ else -(l.matrix_local.to_3x3()@V((0, 0, 1))); y_ = V(hd_[1]) if hd_ else -(l.matrix_local.to_3x3()@V((0, 1, 0))); e = orient(empty('Hand', parent=root), h, z_, y_); s.ha.append(e); o = sculpt('HandMesh', fist if hand[i] == 'fist' else palm, (-.75, -.62, -.85), (.56, .5, .5), step*.8, m['hand'], e); o.scale = (sg*-1, 1, 1); 
            if hand[i] != 'fist': o.scale = (sg*-1.05, 1.05, 1.05)
            b = W(s.T, (sg*.50, 0, .02)); t, k_ = ik('Leg', b, V(feet[i])+V((0, 0, .30)), 1.0, .98, knees[i], root); s.th.append(t); s.sh.append(k_); sculpt('Thigh', seg(1.0, .47, seed+8+i, 1), (-.64, -.64, -1.25), (.64, .64, .22), step, m['pants'], t); sculpt('Shin', seg(.86, .46, seed+11+i, 0), (-.62, -.62, -1.08), (.62, .62, .20), step, m['pants'], k_)
            tf = toes[i] if toes else (0, -1, 0); f = empty('Foot', parent=root); orient(f, V(feet[i])+V((0, 0, .02)), (toes[i+2] if toes and len(toes) > 2 else (0, 0, -1)), tf); s.ft.append(f)
            if boots: sculpt('Boot', bootf, (-.6, -1.0, -.45), (.6, .6, .5), step*.8, m['boot'], f); sculpt('Sole', solef, (-.6, -1.0, -.6), (.6, .6, -.3), step*.7, m['sole'], f)
        def skull(p): d = box(p, (0, 0, 0), (.60, .59, .60), .20); return su(d, ell(p, (0, -.50, -.36), (.30, .16, .20)), .12)-.0
        s.skull = sculpt('Skull', skull, (-.75, -.85, -.75), (.75, .75, .75), .015, m['skin'], s.HB); rbox('Neck', (.30, .28, .16), m['skin'], s.H, (0, .02, -.04), .08)
def plate_on_face(name, pts, mat, HB, y=-.595, d=.004, y0=0.):
    """flat shape pressed on the front of the head; pts are (x, z)"""
    n = len(pts); v = [(x, y-d-.0*x*x+.05*max(0, abs(x)-.38)**1.0, z) for x, z in pts]; return mesh(name, v, [tuple(range(n))], mat, HB, False)
def eyes(HB, iris, x=.235, z=.0, w=.115, h=.150, tilt=.25, lid='lash', white='sclera', pupil='pupil', closed=False, brow='lash', brow_tilt=.35):
    """flat drawn eyes in the block-toy manner, layered for depth"""
    for s_ in (-1, 1):
        E = lambda a, b, dx=0, dz=0, cut=9.: [(s_*(x+dx)+a*cos(t), min(z+dz+b*sin(t), z+cut+tilt*(s_*(s_*(x+dx)+a*cos(t))-x))) for t in np.linspace(0, 2*pi, 48, endpoint=False)]
        c_ = h*.55; plate_on_face('White', E(w, h, cut=c_), white, HB, d=.004); plate_on_face('Iris', E(w*.72, h*.80, -.012, -.01, cut=c_), iris, HB, d=.007); plate_on_face('Pupil', E(w*.34, h*.42, -.012, -.01, cut=c_), pupil, HB, d=.009)
        for dx, dz, r in ((-.02, .045, .20), (.035, -.055, .11)): plate_on_face('Spark', E(w*r, w*r, dx*s_*0-.012+dx, dz), white, HB, d=.011)
        L = [(s_*(x+a), z+c_+tilt*a+b) for a, b in ((-w*1.12, -.012), (-w*1.05, .022), (0, .034), (w*1.30, .040), (w*1.55, .010), (w*1.2, -.004), (0, 0.))]; plate_on_face('Lid', L if s_ > 0 else L[::-1], lid, HB, d=.012)
        B_ = [(s_*(x+a), z+c_+.115+brow_tilt*a+b) for a, b in ((-w*1.2, -.022), (-w*1.2, .022), (w*.4, .034), (w*1.6, .012), (w*.4, -.010))]; plate_on_face('Brow', B_ if s_ > 0 else B_[::-1], brow, HB, d=.012)
def mouth(HB, z=-.30, w=.11, bend=.02, mat='lash', t=.011): xs = np.linspace(-w, w, 14); plate_on_face('Mouth', [(x, z+bend*(x/w)**2+t*(1-(x/w)**2)**.5) for x in xs]+[(x, z+bend*(x/w)**2-t*(1-(x/w)**2)**.5) for x in xs[::-1]], mat, HB, d=.083)
def shard(p, d, ln, w, th, curl, side_, n=16, g=(0, 0, 0), sharp=1.5):
    """one flat pointed lock: returns (verts, faces) with a ridge down the middle"""
    d = np.array(d, 'f4')/np.linalg.norm(d); sd2 = np.array(side_, 'f4'); c = [np.array(p, 'f4')]
    for i in range(n): f_ = i/n; dd = d+sd2*curl*sin(f_*3.6)+np.array(g, 'f4')*f_; c.append(c[-1]+dd/np.linalg.norm(dd)*ln/n)
    c = np.array(c); T = np.gradient(c, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; S2 = sd2-T*(T@sd2)[:, None]; S2 /= np.linalg.norm(S2, axis=1)[:, None]+1e-9; U = np.cross(S2, T); f_ = np.linspace(0, 1, n+1); W_ = w*np.sin(np.clip(f_*2.4+.55, 0, pi/2))*(1-f_**sharp)+.0006; H_ = th*(1-f_**1.6)+.0005; v = np.stack([c-S2*W_[:, None], c-S2*(W_*.45)[:, None]+U*(H_*.8)[:, None], c+U*H_[:, None], c+S2*(W_*.45)[:, None]+U*(H_*.8)[:, None], c+S2*W_[:, None], c-U*(H_*.7)[:, None]], 1).reshape(-1, 3); fc = [(i*6+j, i*6+(j+1) % 6, (i+1)*6+(j+1) % 6, (i+1)*6+j) for i in range(n) for j in range(6)]; return v, fc
def locks(name, L, mat, parent, smooth=True):
    v, f, o = [], [], 0
    for a, b in L: v.append(a); f.append(np.array(b)+o); o += len(a)
    return mesh(name, np.vstack(v), np.vstack(f), mat, parent, smooth)
def spiky(HB, mat, seed=1, up=1., size=1., back=1., fringe=True, wind=(0, 0, 0), n=150):
    """big wind-blown spikes: scalp shell, crown, sides, fringe"""
    g = rnd(seed); L = []; sculpt('Scalp', lambda p: np.maximum(box(p, (0, .04, .06), (.635, .60, .60), .22), -(p[..., 2]-.10+.45*np.clip(-p[..., 1]-.30, 0, 1)*0-np.clip(-p[..., 1]-.2, 0, 1)*.70+np.clip(p[..., 1], 0, 1)*.75)), (-.75, -.75, -.7), (.75, .8, .8), .02, mat, HB)
    for i in range(n):
        a = g.uniform(0, 2*pi); e = g.random()**.6*1.25; x, y, z = sin(a)*sin(e), -cos(a)*sin(e), cos(e); p = (np.clip(x*.95, -.60, .60), np.clip(y*.9, -.56, .60), .10+.52*z)
        if y < -.45 and z < .45: continue
        d = (x*1.0+wind[0], y*.9+.45*back+wind[1], z*.9*up+.45+wind[2]); L.append(shard(p, d, g.uniform(.42, .85)*size, g.uniform(.030, .100), .030, g.uniform(-.5, .5), (cos(a), sin(a), g.uniform(-.3, .3)), g=(0, .1, -.55)))
    if fringe:
        for i in range(58): x = -.61+1.22*(i+.5)/58+g.uniform(-.02, .02); L.append(shard((x*.9, -.52, .60), (x*.45+g.uniform(-.25, .25)+wind[0]*.4, -.55, .25), g.uniform(.44, .80)*(.62+.5*abs(x))*(1.25 if i % 5 == 0 else .9), g.uniform(.026, .075), .024, g.uniform(-.4, .4), (1, 0, 0), g=(0, .60, -3.4)))
        for s_ in (-1, 1):
            for i in range(26): y = -.52+.85*i/25; L.append(shard((s_*.60, y, .35), (s_*.7, .1+wind[1], -.2), g.uniform(.45, .85), g.uniform(.03, .08), .024, g.uniform(-.4, .4), (0, 1, 0), g=(0, .15, -1.6)))
    return locks('Hair', L, mat, HB)
def hairmat(name, c, tip, r=.34):
    k = pbr(name, c, r, 0, .5); g = k.n('NewGeometry'); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (55, 55, 5); k.l(k.coord(), mp.inputs[0]); st = k.noise(1, 5, mp.outputs[0], .7); sp = k.n('SeparateXYZ'); k.l(k.co, sp.inputs[0]); col = k.mix(k.ramp(k.math('ADD', sp.outputs[2], k.math('MULTIPLY', g.outputs['Random Per Island'], .4)), .2, 1.4), c, tip); col = k.mix(k.math('MULTIPLY', k.ramp(st, .45, .65), .5), col, tuple(x*.45 for x in c)); k.l(col, k.b.inputs['Base Color']); k.b.inputs['Anisotropic'].default_value = .5; k.l(k.bump(st, .15, .01), k.b.inputs['Normal']); return k
def facemats(iris=(.05, .3, .9), glow=0.):
    pbr('sclera', (.85, .85, .86), .4); pbr('lash', (.012, .010, .012), .5); pbr('pupil', (.003, .003, .004), .2)
    if glow: emit('iris', iris, glow)
    else: pbr('iris', iris, .3)
def skinmat(name, c, sub=.12):
    k = pbr(name, c, .48, 0, .4, sub=sub); a = k.noise(3, 6); f = k.noise(60, 4); k.l(k.mix(k.ramp(a, .3, .7), c, tuple(x*y for x, y in zip(c, (.86, .74, .70)))), k.b.inputs['Base Color']); k.b.inputs['Subsurface Radius'].default_value = (.10, .04, .02); k.b.inputs['Subsurface Scale'].default_value = .10; k.l(k.bump(f, .10, .004), k.b.inputs['Normal']); return k
def bolt(p0, p1, seed=1, r=.02, rough=.22, depth=3, forks=.12, taper=.7):
    """lightning: list of (points, radii) with forks"""
    g = np.random.default_rng(seed); P = np.array([p0, p1], 'f4'); a = np.linalg.norm(P[1]-P[0])*rough
    for _ in range(7): m = (P[:-1]+P[1:])/2+g.normal(size=(len(P)-1, 3))*a*np.array([1, .5, 1]); Q = np.empty((len(P)*2-1, 3), 'f4'); Q[::2] = P; Q[1::2] = m; P = Q; a *= .52
    n = len(P); out = [(P, r*(1-(1-taper)*np.linspace(0, 1, n)))]
    if depth:
        for i in range(6, n-6):
            if g.random() < forks*(10/n)*depth: d = P[min(n-1, i+4)]-P[i-4]; d /= np.linalg.norm(d)+1e-6; d = d+g.normal(size=3)*np.array([.75, .3, .75]); L = np.linalg.norm(P[-1]-P[0])*g.uniform(.10, .32); out += bolt(P[i], P[i]+d/np.linalg.norm(d)*L, int(g.integers(1e6)), r*.5, rough*.72, depth-1, forks, .1)
    return out
