"""FREEFALL enemy designs. blender -b --factory-startup --python foes.py -- OUT SCALE SAMPLES KITROOT ; env FOE=A|B|C, GPU=1, VIEW=full|face
Blocky bodies, 5.4 units tall, facing -Y: legs 0..2, torso 2..4, head 4..5.3. Everything hangs on joints so the same model can fight later."""
import sys, os; from pathlib import Path
KIT = Path(sys.argv[-1])/'kit.py'; exec(compile(KIT.read_text(encoding='utf8'), 'kit', 'exec'))
FOE, VIEW = os.environ.get('FOE', 'A'), os.environ.get('VIEW', 'full'); g_ = np.random.default_rng(5)

# ---------------------------------------------------------------- materials
def cracked(name, c, glow, e, scale=1.2, r=.2, m=0., coat=.6, w=.03, cover=(.46, .60), c2=None, bump=.5):
    """hard shell with light in its cracks: wide cracks in some areas, none in others"""
    k = pbr(name, c, r, m, .6, coat=coat); B = k.b.inputs; a = k.noise(1.1*scale, 6, rough=.6); f = k.noise(9*scale, 7, rough=.7); nn = k.n('TexNoise'); nn.inputs['Scale'].default_value = 2.4*scale; nn.inputs['Detail'].default_value = 5; k.l(k.coord(), nn.inputs['Vector']); mv = k.n('VectorMath', operation='SCALE'); mv.inputs['Scale'].default_value = .55; k.l(nn.outputs['Color'], mv.inputs[0]); wv = k.n('VectorMath', operation='ADD'); k.l(k.co, wv.inputs[0]); k.l(mv.outputs[0], wv.inputs[1])
    def edges(s): vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = s; k.l(wv.outputs[0], vo.inputs['Vector']); return vo.outputs['Distance']
    big, small = edges(1.6*scale), edges(4.2*scale); where = k.ramp(a, *cover); ln = k.math('ADD', k.math('MULTIPLY', k.ramp(big, w, w*.15), where), k.math('MULTIPLY', k.math('MULTIPLY', k.ramp(small, w*.9, w*.1), k.ramp(a, cover[1], cover[1]+.10)), .8)); halo = k.math('MULTIPLY', k.ramp(big, w*5, 0.), where)
    col = k.mix(k.math('MULTIPLY', k.ramp(f, .42, .70), .6), c, c2 or tuple(x*.4 for x in c)); col = k.mix(k.math('MULTIPLY', cavity(k, .12), .85), col, tuple(x*.15 for x in c)); k.l(col, B['Base Color']); k.l(k.mix(ln, (0, 0, 0), glow), B['Emission Color']); k.l(k.math('ADD', k.math('MULTIPLY', ln, e), k.math('MULTIPLY', halo, 0.)), B['Emission Strength'])
    k.l(k.math('ADD', r, k.math('MULTIPLY', k.ramp(f, .4, .7), .22)), B['Roughness']); k.l(k.bump(ln, -.9, .03, k.bump(f, bump*.5, .012, k.bump(a, bump, .06))), B['Normal']); return k
# ---------------------------------------------------------------- skeleton
ROOT_ = empty('Root'); J = {}
def joint(n, p, par, rot_=(0, 0, 0)): J[n] = empty(n, p, rot_, J.get(par, ROOT_)); return J[n]
def body(P):
    g = lambda n: P.get(n, (0, 0, 0)); joint('Hip', (0, 0, 2.0), None, g('Hip')); joint('Torso', (0, 0, 0), 'Hip', g('Torso')); joint('Head', (0, 0, 2.02), 'Torso', g('Head'))
    for s, n in ((-1, 'R'), (1, 'L')):
        joint('Arm'+n, (s*1.36, 0, 1.72), 'Torso', g('Arm'+n)); joint('Fore'+n, (s*.16, 0, -.98), 'Arm'+n, g('Fore'+n)); joint('Leg'+n, (s*.52, 0, 0), 'Hip', g('Leg'+n)); joint('Shin'+n, (0, 0, -1.0), 'Leg'+n, g('Shin'+n))
SD = lambda n: 1 if n == 'L' else -1
def pr(a, b, x0=.0): return np.maximum(a, b)
def chamfer(P, c, h, k): q = np.abs(P-np.asarray(c, 'f4'))-np.asarray(h, 'f4'); d = q.max(-1); return np.maximum(d, np.maximum(np.maximum(q[..., 0]+q[..., 2], q[..., 0]+q[..., 1]), q[..., 1]+q[..., 2])*.7071+k*.7071)       # block with cut corners
def plate(name, par, c, h, k, mat, R=None, step=.022, extra=None, groove=()):
    """a cut-cornered armour plate with a raised rim and optional grooves"""
    R = np.eye(3, dtype='f4') if R is None else R; h = np.asarray(h, 'f4'); m = float(np.linalg.norm(h))+.1
    def f(P):
        q = (P-np.asarray(c, 'f4'))@R; d = chamfer(q, (0, 0, 0), h, k); inn = chamfer(q, (0, 0, 0), h*np.array([.80, 1.2, .80], 'f4'), k*.8); d = sd(d, np.maximum(inn, -(q[..., 1]+h[1]-.05)) if False else np.maximum(inn, q[..., 1]+h[1]-.035), .012)
        for z, w in groove: d = sd(d, np.maximum(np.abs(q[..., 2]-z)-w, q[..., 1]+h[1]-.09), .01)
        return extra(P, d) if extra else d
    return sculpt(name, f, np.asarray(c)-m, np.asarray(c)+m, step, mat, par)
def horn(par, pts, mat, na=18, rg=0., name='Horn'):
    C = spline(pts, 90); return tube(name, C[:, :3], C[:, 3], mat, par, na, prof=(lambda t, a: 1+rg*np.sin(t*70)*(1-t)) if rg else None)
def blade(name, par, L, w, th, mat, M_, tip=.25, belly=0., curve=0.):
    """flat double-edged blade along +Z, placed with matrix M_"""
    n = 40; v, f = [], []
    for i in range(n+1):
        t = i/n; ww = w*(1-max(0, (t-(1-tip))/tip)**1.6)*(1+belly*sin(pi*t)); x0 = curve*t*t*L; r = th*(1-.6*t); v += [(x0-ww, 0, t*L), (x0-ww*.35, -r, t*L), (x0+ww*.35, -r, t*L), (x0+ww, 0, t*L), (x0+ww*.35, r, t*L), (x0-ww*.35, r, t*L)]
    f = [(i*6+j, i*6+(j+1) % 6, (i+1)*6+(j+1) % 6, (i+1)*6+j) for i in range(n) for j in range(6)]+[(5, 4, 3, 2), (2, 1, 0, 5)]; v = np.array([M_@V(p) for p in v]); return mesh(name, v, np.array(f), mat, par, smooth=False)
MX = lambda p, r=(0, 0, 0), s=1.: Matrix.Translation(p)@Euler([D(a) for a in r]).to_matrix().to_4x4()@Matrix.Scale(s, 4)
def hand(n, mat, claw=None, cl=.16, curl=30):
    """a square gauntlet with four plated fingers"""
    par = J['Fore'+n]; s = SD(n); rbox('Palm'+n, (.34, .36, .16), mat, par, (0, 0, -1.02), .06); it = []
    for i in range(4):
        y = -.27+i*.18; a = D(curl+6*i); p = np.array([s*.10, y, -1.14]); d = np.array([-s*sin(a), 0, -cos(a)]); p1 = p+d*.17; a2 = a+D(38); d2 = np.array([-s*sin(a2), 0, -cos(a2)]); p2 = p1+d2*.15; it.append(([p, p+d*.08, p1], [.085, .092, .080])); it.append(([p1, p1+d2*.08, p2], [.080, .084, .066]))
        if claw: tubes('Claw', [([p2-d2*.02, p2+d2*cl*.5, p2+d2*cl], [.05, .036, .004])], claw, par, 8)
    tubes('Fingers'+n, it, mat, par, 8); tubes('Thumb'+n, [([(-s*.24, -.30, -1.0), (-s*.32, -.36, -1.16), (-s*.24, -.34, -1.30)], [.10, .09, .06])], mat, par, 8)
def cape(par, mat, w, L, z0, y0, seed, rows=90, cols=90, wind=1., tear=.45, spread=1.6, lift=.5):
    g = np.random.default_rng(seed); ks = np.sort(g.random(26)); ends = np.interp(np.linspace(0, 1, cols), np.r_[0, ks, 1], np.r_[.9, 1-tear*g.random(26)*(np.arange(26) % 2), .9]); v = np.zeros((rows, cols, 3)); u = np.linspace(-1, 1, cols)
    for i in range(rows):
        t = i/(rows-1)*ends; x = u*w*(1+(spread-1)*t); fold = .16*np.sin(u*11+2.2*t*3)*(.3+t)+.10*np.sin(u*23+1+4*t)*t; v[i, :, 0] = x+.22*np.sin(t*5+seed)*t*wind; v[i, :, 1] = y0+.10+fold+t*L*.42*wind+.20*np.sin(t*7+u*2)*t*wind; v[i, :, 2] = z0-t*L*(1-.30*wind)+lift*np.sin(t*4.2+u*1.5)*t*wind*.5
    i, j = np.meshgrid(np.arange(rows-1), np.arange(cols-1), indexing='ij'); o = mesh('Cape', v.reshape(-1, 3), np.stack([i*cols+j, i*cols+j+1, (i+1)*cols+j+1, (i+1)*cols+j], -1).reshape(-1, 4), mat, par); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .018; return o
def eye(par, pts, mat, r=.03): return tubes('Eye', [(p, w) for p, w in pts], mat, par, 10)

# ================================================================ A. the Eclipse King
def king():
    H = (1., .040, .006); cracked('obs', (.010, .009, .011), H, 9., 1.15, .16, .0, .8, .026, (.50, .63)); cracked('obs2', (.018, .016, .018), H, 5., 2., .30, .3, .35, .016, (.56, .70)); metal('steel', (.070, .066, .070), r=.26, wear=.9, hammer=.18, tone=(.42, .38, .36)); metal('gun', (.030, .028, .031), r=.34, wear=.7, tone=(.26, .24, .24)); emit('hot', (1., .060, .010), 11.); emit('core', (1., .13, .030), 20.); cloth('cape', (.060, .004, .005), (.010, .002, .002), 60, .95, .8, .15); M['cape'].node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = .1; pbr('void', (.002, .002, .002), .7)
    body(dict(Hip=(-8, 0, -14), Torso=(4, 0, -6), Head=(9, 0, 22), ArmL=(16, -26, 0), ForeL=(-40, 8, 0), ArmR=(-20, 34, 0), ForeR=(-58, -6, 0), LegL=(-24, -5, 0), ShinL=(34, 0, 0), LegR=(8, 6, 0), ShinR=(26, 0, 0)))
    T = J['Torso']
    def chest(P):
        d = chamfer(P, (0, 0, 1.0), (.98, .50, 1.0), .16); a = np.abs(P[..., 0]); Q = np.stack([a, P[..., 1], P[..., 2]], -1); pc = chamfer((Q-np.array([.50, -.50, 1.42], 'f4'))@rot('Y', 14), (0, 0, 0), (.44, .15, .36), .10); d = np.minimum(d, pc)
        for i, z in enumerate((.86, .58, .30, .04)): d = np.minimum(d, chamfer((Q-np.array([.24, -.50, z], 'f4'))@rot('Y', 12), (0, 0, 0), (.27-.02*i, .10, .11), .05))
        for i, z in enumerate((.78, .46, .14)): d = np.minimum(d, chamfer((Q-np.array([.76, -.42, z], 'f4'))@rot('Y', -24), (0, 0, 0), (.24, .16, .09), .05))
        d = np.minimum(d, chamfer((Q-np.array([.40, .46, 1.40], 'f4'))@rot('Y', 10), (0, 0, 0), (.44, .16, .46), .10)); core = np.maximum(np.linalg.norm((P-np.array([0, -.62, 1.36], 'f4'))*np.array([1.6, 1, 1], 'f4'), axis=-1)-.27, -9); return sd(d, core, .03)
    sculpt('Chest', chest, (-1.25, -.85, -.12), (1.25, .8, 2.2), .018, 'obs', T); blade('Core', T, .50, .085, .06, 'core', MX((0, -.52, 1.11)), .5, .6)
    tubes('Core rim', [([(.21*sin(a)*.72, -.655, 1.36+.33*cos(a)) for a in np.linspace(0, 2*pi, 7)], .028)], 'steel', T, 8)
    for s in (-1, 1):
        for i in range(3): horn(T, [(s*(.46+.18*i), .06+.10*i, 1.95, .13), (s*(.60+.24*i), .10+.16*i, 2.28, .10), (s*(.62+.34*i), .06+.16*i, 2.66+.06*i, .05), (s*(.56+.40*i), -.02+.12*i, 2.98+.10*i, .004)], 'gun', 8, name='Collar')
        horn(T, [(s*.9, -.1, .1, .12), (s*1.12, -.05, -.18, .10), (s*1.20, .1, -.52, .05), (s*1.12, .22, -.86, .003)], 'steel', 6)
    plate('Buckle', T, (0, -.56, -.06), (.34, .10, .24), .10, 'steel'); rbox('Belt', (1.02, .56, .12), 'gun', T, (0, 0, -.04), .04)
    for n in 'RL':
        s = SD(n); a, f = J['Arm'+n], J['Fore'+n]
        sculpt('Upper'+n, lambda P: np.minimum(chamfer(P, (s*.16, 0, -.42), (.40, .42, .56), .10), np.minimum(chamfer(P, (s*.16, 0, -.50), (.45, .47, .10), .06), chamfer(P, (s*.16, 0, -.76), (.45, .47, .08), .05))), (s*.16-.55, -.55, -1.1), (s*.16+.55, .55, .25), .02, 'obs2', a)
        for i, (w, z, t) in enumerate(((.66, .34, 20), (.60, .06, 12), (.52, -.20, 6))):
            R = rot('Y', s*t); plate('Pauldron', a, (s*(.22+.05*i), 0, z), (w, .64-.05*i, .17), .13, 'obs' if i != 1 else 'steel', R)
        for i, (x, l) in enumerate(((.30, 1.15), (.58, .86), (.02, .66))): horn(a, [(s*x, .0, .42, .17), (s*(x+.16), .04, .42+l*.42, .13), (s*(x+.20), .10, .42+l*.78, .065), (s*(x+.10), .16, .42+l, .003)], 'gun', 6)
        sculpt('Gauntlet'+n, lambda P: np.minimum(np.minimum(chamfer(P, (0, 0, -.44), (.42, .44, .50), .10), chamfer(P, (0, 0, -.10), (.49, .51, .13), .07)), np.minimum(chamfer(P, (s*.10, 0, -.50), (.42, .36, .34), .12), chamfer(P, (0, 0, -.86), (.46, .48, .07), .05))), (-.65, -.65, -1.05), (.65, .65, .15), .02, 'obs', f); hand(n, 'gun', 'steel', .22)
        for i in range(3): blade('Fin', f, .62-.10*i, .10, .03, 'steel', MX((s*.44, .12, -.80+.28*i), (-24, s*34, 0)), .7)
        l, h = J['Leg'+n], J['Shin'+n]
        sculpt('Thigh'+n, lambda P: np.minimum(chamfer(P, (0, 0, -.46), (.44, .44, .56), .10), chamfer(P, (s*.04, -.10, -.40), (.36, .42, .32), .12)), (-.6, -.65, -1.15), (.6, .6, .2), .02, 'obs2', l); plate('Tasset', l, (s*.10, -.50, -.22), (.38, .09, .42), .14, 'obs', rot('X', -10)); plate('Tasset side', l, (s*.52, 0, -.20), (.40, .09, .40), .14, 'steel', rot('Z', s*90))
        sculpt('Shin'+n, lambda P: np.minimum(np.minimum(chamfer(P, (0, 0, -.50), (.43, .44, .46), .10), chamfer((P-np.array([0, -.42, -.42], 'f4'))@rot('X', 4), (0, 0, 0), (.27, .14, .46), .12)), chamfer(P, (0, -.10, -.90), (.47, .58, .13), .08)), (-.6, -.8, -1.1), (.6, .6, .15), .02, 'obs', h)
        horn(h, [(0, -.44, -.02, .20), (0, -.62, .16, .15), (0, -.70, .44, .07), (0, -.66, .70, .003)], 'steel', 6)
    hd = J['Head']
    def helm(P):
        a = np.abs(P[..., 0]); Q = np.stack([a, P[..., 1], P[..., 2]], -1); d = chamfer(P, (0, 0, .62), (.60, .60, .62), .16); d = np.minimum(d, chamfer((Q-np.array([.30, -.56, .34], 'f4'))@rot('Y', -28), (0, 0, 0), (.24, .14, .34), .08)); brow = chamfer((Q-np.array([.31, -.60, .86], 'f4'))@rot('Y', 20), (0, 0, 0), (.36, .13, .13), .06); d = np.minimum(d, brow); d = np.minimum(d, chamfer(P, (0, -.62, .92), (.10, .16, .40), .05)); d = np.minimum(d, chamfer(P, (0, .02, 1.16), (.10, .56, .14), .05))
        sl = np.maximum(np.maximum(np.abs((Q[..., 2]-.655)-.36*(a-.27))-.062, np.abs(a-.30)-.23), P[..., 1]+.42); d = sd(d, sl, .012)
        for z in (.10, .20, .30): d = sd(d, np.maximum(np.maximum(np.abs(Q[..., 2]-z-.3*a)-.020, a-.22), P[..., 1]+.60), .008)
        return d
    sculpt('Helm', helm, (-.85, -.95, -.10), (.85, .8, 1.45), .014, 'obs', hd); eye(hd, [([(s*.09, -.50, .592), (s*.28, -.52, .655), (s*.50, -.49, .738)], [.018, .046, .010]) for s in (-1, 1)], 'core')
    for s in (-1, 1):
        for i, (x, l, o) in enumerate(((.16, .78, 0), (.36, 1.12, .16), (.54, .82, .42))): horn(hd, [(s*x, -.40+.30*i, 1.10-.05*i, .11), (s*(x+.10+o*.3), -.42+.36*i, 1.10+l*.40, .085), (s*(x+.12+o*.6), -.34+.42*i, 1.10+l*.75, .045), (s*(x+.02+o*.7), -.24+.46*i, 1.10+l, .003)], 'gun', 6, name='Crown')
    cape(T, 'cape', .95, 5.4, 1.92, .60, 3, wind=1.15, tear=.6, spread=2.1, lift=.9)
    # the broken ring of night behind him
    it = []; cz = np.array([0, 1.5, 2.6])
    for i in range(46):
        a = 2*pi*i/46+g_.normal()*.02
        if 1.10 < a < 1.75: continue
        r = 2.55+g_.normal()*.05; s_ = .16+.15*g_.random(); o = rbox('Shard', (s_*.9, .10+.06*g_.random(), s_*(1.1+1.5*g_.random())), 'obs2', T, cz+np.array([cos(a)*r, g_.normal()*.08, sin(a)*r]), .03, 2, (.2, .5), (g_.normal()*10, 90-math.degrees(a)+g_.normal()*9, 0))
    for r, w in ((2.30, .034), (2.88, .014)): A_ = np.linspace(1.80, 1.02+2*pi, 220); tubes('Ring', [(np.stack([np.cos(A_)*r, 0*A_+0, np.sin(A_)*r], 1)+cz, w*(.5+.5*np.sin(np.linspace(0, pi, 220))**.4))], 'hot', T, 8)
    return dict(rim=(1., .10, .035), key=(.70, .80, 1.), back=(1., .055, .012))

# ================================================================ B. the Fallen Seraph
def seraph():
    G = (1., .42, .08); cracked('porc', (.50, .47, .43), (1., .050, .010), 8., .9, .20, 0, .7, .016, (.47, .60), (.33, .30, .27), .20); engraved('gold', (.86, .56, .20), (1., .74, .32), scale=.30, r=.26, dark=(.03, .014, .005)); metal('goldp', (.88, .58, .22), dark=(.06, .03, .01), r=.20, wear=.6, hammer=.08); metal('wing', (.80, .78, .76), dark=(.10, .08, .06), r=.17, wear=.5, hammer=.05, scale=1.4); cloth('silk', (.40, .36, .32), (.16, .13, .10), 80, .85, .6, .2); emit('hot', G, 9.); emit('eye', (1., .070, .012), 24.); pbr('void', (.004, .003, .003), .6); cloth('under', (.030, .026, .028), None, 80)
    body(dict(Hip=(-6, 0, 10), Torso=(-4, 0, 4), Head=(12, 0, -16), ArmL=(-8, -48, 0), ForeL=(-26, -18, 0), ArmR=(-24, 44, 0), ForeR=(-46, 16, 0), LegL=(6, -3, 0), ShinL=(14, 0, 0), LegR=(-14, 3, 0), ShinR=(30, 0, 0))); T = J['Torso']
    def chest(P):
        Q = np.stack([np.abs(P[..., 0]), P[..., 1], P[..., 2]], -1); d = box(P, (0, 0, 1.0), (.96, .48, 1.0), .16); d = su(d, ell(Q, (.44, -.44, 1.40), (.46, .20, .38)), .07); d = su(d, box(P, (0, -.40, .55), (.55, .16, .5), .12), .08); 
        for z in (.30, .58, .84): d = sd(d, np.maximum(np.abs(P[..., 2]-z-.12*Q[..., 0]**2)-.012, P[..., 1]+.40), .02)
        return sd(d, np.maximum(Q[..., 0]-.012, P[..., 1]+.42), .02)
    sculpt('Chest', chest, (-1.1, -.8, -.1), (1.1, .65, 2.1), .018, 'porc', T); rbox('Waist', (.99, .52, .16), 'gold', T, (0, 0, .02), .05); C_ = lambda z, w, d: [(w*c_, d*s_-.0, z) for c_, s_ in ((cos(a), sin(a)) for a in np.linspace(0, 2*pi, 60))]
    plate('Gorget', T, (0, -.50, 1.86), (.62, .10, .20), .12, 'gold'); tubes('Collar gold', [([(x, -.60, 1.72-.42*(1-(x/.86)**2)) for x in np.linspace(-.86, .86, 40)], .035), ([(x, -.62, 1.58-.62*(1-(x/.80)**2)) for x in np.linspace(-.80, .80, 40)], .022)], 'goldp', T, 8)
    blade('Heart', T, .46, .11, .06, 'eye', MX((0, -.60, .92)), .6, .4); tubes('Heart ring', [([(.24*sin(a), -.63, 1.14+.30*cos(a)) for a in np.linspace(0, 2*pi, 48)], .026)], 'goldp', T, 8)
    for n in 'RL':
        s = SD(n); a, f = J['Arm'+n], J['Fore'+n]; sculpt('Upper'+n, lambda P: su(box(P, (s*.16, 0, -.42), (.38, .40, .56), .12), ell(P, (s*.18, 0, .02), (.48, .48, .36)), .08), (s*.16-.6, -.6, -1.1), (s*.16+.6, .6, .5), .02, 'porc', a)
        for i in range(4): plate('Feather plate', a, (s*(.26+.05*i), 0, .34-.22*i), (.56-.04*i, .56-.03*i, .10), .09, 'gold' if i % 2 == 0 else 'porc', rot('Y', s*(26-5*i)))
        sculpt('Vambrace'+n, lambda P: box(P, (0, 0, -.46), (.40, .42, .50), .11), (-.55, -.55, -1.05), (.55, .55, .12), .02, 'porc', f)
        for z, h in ((-.06, .09), (-.86, .07)): rbox('Cuff', (.45, .47, h), 'gold', f, (0, 0, z), .04)
        plate('Arm gem', f, (s*.44, 0, -.46), (.24, .07, .30), .14, 'gold', rot('Z', s*90)); hand(n, 'goldp', 'goldp', .20, 16)
        l, h = J['Leg'+n], J['Shin'+n]; sculpt('Thigh'+n, lambda P: box(P, (0, 0, -.46), (.43, .43, .56), .12), (-.55, -.55, -1.1), (.55, .55, .15), .02, 'porc', l); sculpt('Shin'+n, lambda P: su(box(P, (0, 0, -.48), (.41, .42, .48), .11), ell(P, (0, -.36, -.40), (.22, .16, .46)), .06), (-.6, -.7, -1.05), (.6, .6, .1), .02, 'porc', h)
        for z, q_ in ((.0, .10), (-.90, .10)): rbox('Greave', (.46, .48, q_), 'gold', h, (0, -.02, z), .04)
        horn(h, [(0, -.42, -.06, .15), (0, -.58, .14, .11), (0, -.60, .42, .003)], 'goldp', 6)
    for i, (x, w, L) in enumerate(((0, .36, 2.3), (-.70, .30, 1.9), (.70, .30, 1.9))): drape('Sash', lambda u, v, x=x, w=w, L=L, i=i: (x+(u-.5)*2*w*(1-.25*v)+.12*sin(v*5+i), -.58+.05*sin(u*14)+.16*sin(v*4+i)*v+.9*v*v, -.05-L*v*(1-.12*abs(u-.5)) ), 24, 60, 'silk', T)
    hd = J['Head']
    def mask(P):
        a = np.abs(P[..., 0]); Q = np.stack([a, P[..., 1], P[..., 2]], -1); d = box(P, (0, 0, .62), (.58, .56, .62), .20); d = su(d, cap(Q, (0, -.53, .88), (0, -.655, .46), .022, .050), .11); d = su(d, cap(Q, (.09, -.535, .83), (.42, -.50, .90), .045, .03), .10); d = su(d, ell(Q, (.27, -.50, .40), (.22, .12, .16)), .10); d = su(d, cap(Q, (0, -.585, .235), (.13, -.565, .245), .040, .015), .05); d = su(d, cap(Q, (0, -.585, .165), (.10, -.565, .175), .040, .012), .04); d = su(d, ell(P, (0, -.52, .04), (.20, .12, .10)), .08)
        d = sd(d, np.maximum(ell(Q, (.265, -.60, .690), (.165, .20, .050), rot('Y', 8)), -9), .02); hole = np.maximum(ell(P, (.40, -.50, .84), (.26, .34, .30))+.05*fnoise(P, 5., 3, 2), -9); return np.maximum(d, -np.where(P[..., 1] < -.25, hole, 9))
    sculpt('Mask', mask, (-.75, -.95, -.15), (.75, .7, 1.4), .012, 'porc', hd); sculpt('Inside', lambda P: box(P, (0, 0, .62), (.47, .44, .52), .12), (-.6, -.6, 0), (.6, .6, 1.25), .03, 'void', hd); eye(hd, [([(-.41, -.485, .700), (-.27, -.52, .685), (-.12, -.50, .672)], [.008, .026, .008])], 'eye'); tubes('Bare eye', [([(.34, -.47, .73), (.36, -.50, .73)], [.075, .05])], 'eye', hd, 16)
    tubes('Tears', [([(-.26, -.575, .63), (-.27, -.625, .50), (-.25, -.60, .34), (-.24, -.56, .10)], [.016, .020, .014, .004])], 'goldp', hd, 8)
    hair = []
    for i in range(170):
        a = g_.uniform(-2.5, 2.5)+pi; r0 = .56; p0 = np.array([sin(a)*r0*.95, -cos(a)*r0*.9, 1.14-.02*g_.random()]); L = g_.uniform(1.1, 2.7); t = np.linspace(0, 1, 22); sw = g_.uniform(-.2, .5); out = np.array([sin(a), -cos(a)*1., 0]); hair.append((p0+np.outer(np.sin(t*1.6)*.26, out)+np.stack([.25*np.sin(t*4+a)*t, t*t*L*.55+0*t, -L*t*(.80)+sw*t*t], 1), .042*(1-t)**.6*g_.uniform(.5, 1.2)+.002))
    pbr('hair', (.70, .66, .60), .34, 0, .5, sheen=.3); tubes('Hair', hair, 'hair', hd, 6); rbox('Hair cap', (.585, .56, .16), 'hair', hd, (0, .03, 1.105), .14); tubes('Circlet', [([(.62*sin(a), -.62*cos(a)*.98, 1.05+.07*cos(a*2)) for a in np.linspace(0, 2*pi, 90)], .040)], 'goldp', hd, 8); [blade('Spike', hd, .34+.26*cos(a*.8), .055, .03, 'goldp', MX((.62*sin(a), -.61*cos(a), 1.08), (12*cos(a), 16*sin(a), 0)), .8) for a in np.linspace(-1.25, 1.25, 7)]
    c = np.array([0, .75, 1.10]); an = np.linspace(0, 2*pi, 200); ring = lambda r: np.stack([np.sin(an)*r, 0*an, np.cos(an)*r], 1)+c; tubes('Halo', [(ring(1.22), .030)], 'hot', hd, 8); tubes('Halo gold', [(ring(1.36), .050), (ring(1.05), .020)], 'goldp', hd, 8)
    for i in range(32): a = 2*pi*i/32; blade('Ray', hd, (.62 if i % 2 == 0 else .34)*(1 if i % 8 else 1.45), .05, .02, 'goldp', Matrix.Translation(c)@Matrix.Rotation(a, 4, 'Y')@Matrix.Translation((0, 0, 1.38)), .85)
    for s in (-1, 1):                                                       # six wings of swords
        for w_, (z, base, span, L0, n, y) in enumerate(((1.70, 40, 58, 3.5, 13, .75), (1.25, 88, 46, 2.9, 11, .92), (.70, 128, 40, 2.4, 9, .80))):
            root = np.array([s*.45, y, z]); arm = [root]; ad = D(base-22); 
            for i in range(n):
                t = i/(n-1); th = D(base+span*(t-.35)); p = root+np.array([s*sin(ad), .10, cos(ad)])*(.25+1.45*(1-t))*L0*.42; L = L0*(.60+.40*sin(pi*(.25+.6*(1-t)))); blade('Feather', T, L, .125, .018, 'wing' if i % 3 else 'goldp', Matrix.Translation(p)@Matrix.Rotation(s*th, 4, 'Y')@Matrix.Rotation(D(-10-3*i*.6), 4, 'X')@Matrix.Rotation(D(s*16), 4, 'Z'), .45, .25, s*.05)
            e = root+np.array([s*sin(ad), .10, cos(ad)])*1.75*L0*.42; tubes('Wing bone', [([root, (root+e)/2+np.array([0, -.05, .14]), e], [.13, .11, .05])], 'gold', T, 10)
            for i in range(n): t = i/(n-1); p = root+np.array([s*sin(ad), .06, cos(ad)])*(.25+1.45*(1-t))*L0*.42; th = D(base+span*(t-.35)); blade('Covert', T, L0*.36, .13, .022, 'porc', Matrix.Translation(p-np.array([0, .06, 0]))@Matrix.Rotation(s*th, 4, 'Y')@Matrix.Rotation(D(-8), 4, 'X'), .6, .3)
    return dict(rim=(1., .62, .28), key=(.86, .90, 1.), back=(1., .50, .16))

# ================================================================ C. the Ember Ronin
def ronin():
    E = (1., .13, .015); k = pbr('lac', (.16, .006, .006), .18, 0, .6, coat=.8); B = k.b.inputs; a = k.noise(3, 7, rough=.65); wn = k.math('MULTIPLY', k.edge(.018), k.ramp(a, .32, .55)); k.l(k.mix(wn, k.mix(k.math('MULTIPLY', cavity(k, .08), .9), k.mix(k.ramp(a, .35, .7), (.20, .008, .007), (.050, .003, .004)), (.006, .002, .002)), (.42, .26, .12)), B['Base Color']); k.l(k.bump(a, .15, .02), B['Normal']); k = pbr('blk', (.010, .009, .010), .22, 0, .6, coat=.7); a = k.noise(3, 7, rough=.65); wn = k.math('MULTIPLY', k.edge(.018), k.ramp(a, .32, .55)); k.l(k.mix(wn, (.011, .010, .011), (.30, .22, .14)), k.b.inputs['Base Color'])
    metal('iron', (.10, .095, .095), r=.30, wear=.9, tone=(.5, .46, .42)); metal('brass', (.62, .40, .15), dark=(.04, .02, .01), r=.28, wear=.7); cracked('blade', (.030, .026, .026), E, 11., 1.5, .28, .9, 0, .05, (.36, .52)); emit('hot', E, 14.); emit('eye', (1., .20, .030), 24.); cloth('cord', (.42, .28, .10), None, 160); cloth('hak', (.018, .016, .020), (.006, .005, .007), 60); cloth('scarf', (.22, .010, .008), (.06, .004, .004), 60); pbr('mane', (.80, .77, .72), .38, 0, .5, sheen=.4); pbr('bone', (.52, .42, .30), .42, 0, .5, coat=.2); pbr('void', (.003, .002, .002), .6); cracked('oni', (.075, .012, .010), E, 12., 2.2, .30, 0, .5, .018, (.56, .70))
    body(dict(Hip=(-4, 0, 16), Torso=(12, 0, -12), Head=(4, 0, -8), ArmL=(-34, -30, 0), ForeL=(-44, 10, 0), ArmR=(26, 40, 0), ForeR=(-20, -4, 0), LegL=(-46, -10, 0), ShinL=(62, 0, 0), LegR=(18, 8, 0), ShinR=(30, 0, 0))); T = J['Torso']
    rbox('Core body', (.94, .46, 1.0), 'hak', T, (0, 0, 1.0), .10)
    def lam(par, x0, x1, z0, rows, y, w=.105, h=.17, mats=('lac', 'blk'), curve=.0, name='Lamellae', ang=0, tilt=9):
        """rows of small lacquered plates, laced with cord"""
        v = [(-w/2, 0, 0), (w/2, 0, 0), (w/2, 0, -h), (-w/2, 0, -h), (-w/2+.012, -.030, -.012), (w/2-.012, -.030, -.012), (w/2-.012, -.030, -h+.030), (-w/2+.012, -.030, -h+.030)]; f = np.array([(4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]); R = rot('Z', ang)
        for i in range(rows):
            n = int(abs(x1-x0)/w); X, cd = [], []
            for j in range(n+1): x = x0+(x1-x0)*j/n; Rt = R@rot('X', -tilt); p = R@np.array([x, -y-.030*i+curve*x*x, 0])+np.array([0, 0, z0-i*h*.80]); X.append(np.column_stack([Rt, p])); cd.append(([p+R@np.array([0, -.045, -.02]), p+R@np.array([0, -.052, -h*.55])], .014))
            stamp(name, v, f, np.array(X), mats[i % 2 if len(mats) > 1 else 0], par, smooth=False); tubes('Cord', cd, 'cord', par, 5)
    plate('Breast', T, (0, -.50, 1.46), (.92, .13, .46), .22, 'blk', None, .018); tubes('Crest', [([(.30*sin(a), -.66, 1.46+.30*cos(a)) for a in np.linspace(0, 2*pi, 50)], .034)]+[([(0, -.66, 1.46), (.28*sin(a), -.67, 1.46+.28*cos(a))], [.05, .018]) for a in np.linspace(0, 2*pi, 7)[:-1]], 'brass', T, 8); lam(T, -.88, .88, 1.02, 7, .50); lam(T, -.45, .45, 1.8, 11, .93, ang=90); lam(T, -.45, .45, 1.8, 11, .93, ang=-90); lam(T, -.88, .88, 1.9, 13, .47, ang=180)
    for i, x in enumerate((-.66, 0, .66)): lam(T, x-.27, x+.27, -.14, 6, .56, tilt=16)
    tubes('Rope belt', [([((1.02+.02*sin(a*30))*cos(a), .60*sin(a), -.06+z) for a in np.linspace(0, 2*pi, 120)], .062) for z in (0, .11)]+[([(.1, -.62, -.04), (.16, -.70, -.4), (.1, -.70, -.8)], [.045, .045, .04]), ([(-.1, -.62, -.04), (-.14, -.70, -.34), (-.12, -.70, -.66)], [.045, .045, .04])], 'cord', T, 10)
    for n in 'RL':
        s = SD(n); a, f = J['Arm'+n], J['Fore'+n]; rbox('Sleeve'+n, (.38, .40, .54), 'hak', a, (s*.16, 0, -.42), .10); e = empty('Sode', (s*.54, 0, .26), (0, s*(26 if s > 0 else 34), 0), a); lam(e, -.56, .56, .10, 8, .02, ang=s*90, w=.112, h=.19); plate('Sode top', e, (s*.03, 0, .16), (.62, .09, .15), .07, 'blk', rot('Z', s*90)); rbox('Shoulder', (.44, .46, .14), 'lac', a, (s*.18, 0, .16), .08)
        rbox('Fore'+n, (.38, .40, .50), 'hak', f, (0, 0, -.46), .09); plate('Kote', f, (0, -.40, -.46), (.32, .07, .42), .10, 'lac', None, .02, None, ((.16, .012), (-.02, .012), (-.20, .012))); plate('Kote side', f, (s*.40, 0, -.46), (.32, .07, .42), .10, 'blk', rot('Z', s*90)); hand(n, 'blk', 'iron', .20, 62 if n == 'R' else 40)
        l, h = J['Leg'+n], J['Shin'+n]; rbox('Thigh'+n, (.46, .48, .56), 'hak', l, (0, 0, -.46), .10); plate('Haidate', l, (s*.04, -.50, -.50), (.40, .06, .42), .10, 'lac', None, .02, None, ((.14, .012), (-.04, .012), (-.22, .012))); rbox('Shin'+n, (.38, .40, .48), 'hak', h, (0, 0, -.46), .08)
        for i in range(3): plate('Suneate', h, ((i-1)*.27, -.42+.05*abs(i-1), -.42), (.13, .06, .42), .04, 'blk' if i != 1 else 'lac', rot('Z', (i-1)*-14), .018)
        plate('Knee', h, (0, -.46, .06), (.30, .10, .20), .12, 'lac'); rbox('Boot'+n, (.42, .56, .12), 'blk', h, (0, -.12, -.92), .05)
    hd = J['Head']; rbox('Skull', (.54, .50, .56), 'void', hd, (0, .02, .58), .14)
    def oni(P):
        a = np.abs(P[..., 0]); Q = np.stack([a, P[..., 1], P[..., 2]], -1); d = box(P, (0, -.30, .50), (.56, .26, .50), .14); d = su(d, cap(Q, (.05, -.62, .80), (.46, -.55, 1.02), .085, .06), .05); d = su(d, cap(Q, (0, -.60, .70), (0, -.74, .50), .06, .10), .07); d = su(d, ell(Q, (.10, -.66, .49), (.09, .08, .065)), .05); d = su(d, ell(Q, (.36, -.54, .50), (.19, .13, .13)), .08); d = su(d, cap(Q, (.12, -.62, .38), (.42, -.50, .18), .05, .05), .06); d = su(d, box(P, (0, -.54, .05), (.30, .10, .09), .06), .08)
        for i in range(3): d = su(d, cap(Q, (.04, -.62, .90+.07*i), (.34-.05*i, -.54, 1.02+.07*i), .020, .012), .03)
        d = sd(d, ell(Q, (.26, -.62, .690), (.165, .16, .062), rot('Y', -20)), .02); return sd(d, np.maximum(box(Q, (.0, -.62, .225), (.34, .16, .085), .05)-.05*Q[..., 0], -9), .02)
    sculpt('Oni mask', oni, (-.75, -1.0, -.15), (.75, 0, 1.3), .012, 'oni', hd); eye(hd, [([(s*.13, -.515, .650), (s*.27, -.535, .69), (s*.41, -.505, .745)], [.012, .034, .010]) for s in (-1, 1)], 'eye')
    tubes('Teeth', [([(x, -.58, .30), (x, -.60, .22)], [.034, .024]) for x in np.linspace(-.27, .27, 9)]+[([(x, -.57, .13), (x, -.59, .20)], [.032, .022]) for x in np.linspace(-.24, .24, 8)], 'bone', hd, 8); [horn(hd, [(s*.27, -.58, .13, .055), (s*.31, -.70, .26, .045), (s*.33, -.72, .46, .003)], 'bone', 10) for s in (-1, 1)]; [horn(hd, [(s*.20, -.58, .31, .045), (s*.22, -.67, .20, .036), (s*.23, -.66, .05, .003)], 'bone', 10) for s in (-1, 1)]
    a = np.linspace(-1, 1, 120); th = np.linspace(0, 1, 40); vv = []                                     # helmet bowl and its wide neck guard
    sculpt('Bowl', lambda P: np.maximum(su(ell(P, (0, .02, .92), (.72, .72, .56)), box(P, (0, .02, .95), (.62, .60, .10), .08), .05), -(P[..., 2]-.90)), (-.85, -.85, .80), (.85, .85, 1.6), .016, 'blk', hd); tubes('Ribs', [([(.735*sin(q_)*cos(b), .02-.735*cos(q_)*cos(b), .92+.575*sin(b)) for b in np.linspace(.05, pi/2, 20)], .014) for q_ in np.linspace(0, 2*pi, 25)[:-1]], 'brass', hd, 6); plate('Visor', hd, (0, -.74, 1.00), (.56, .20, .05), .05, 'lac', rot('X', 14), .016)
    for i in range(4):
        r = .80+.13*i; X = []; w = .12
        for q_ in np.linspace(.75, 2*pi-.75, 34+5*i): Rz = rot('Z', math.degrees(q_)); X.append(np.column_stack([Rz@rot('X', -34), Rz@np.array([0, -r, 0])+np.array([0, .04, .92-.14*i])]))
        stamp('Shikoro', [(-w/2, 0, 0), (w/2, 0, 0), (w/2, 0, -.22), (-w/2, 0, -.22), (-w/2+.012, -.030, -.012), (w/2-.012, -.030, -.012), (w/2-.012, -.030, -.19), (-w/2+.012, -.030, -.19)], np.array([(4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]), np.array(X), 'lac' if i % 2 == 0 else 'blk', hd, False)
    [horn(hd, [(s*.30, -.62, 1.16, .15), (s*.72, -.74, 1.42, .13), (s*1.02, -.70, 1.90, .085), (s*.94, -.62, 2.42, .040), (s*.74, -.60, 2.74, .003)], 'oni', 22, .05) for s in (-1, 1)]; tubes('Disc', [([(.17*sin(a_), -.80, 1.30+.17*cos(a_)) for a_ in np.linspace(0, 2*pi, 40)], .045)], 'brass', hd, 8)
    mane = []
    for i in range(520):
        q_ = g_.uniform(.7, 2*pi-.7); r0 = .66; L = g_.uniform(1.4, 3.6); t = np.linspace(0, 1, 26); o = np.array([sin(q_), -cos(q_), 0]); p0 = np.array([sin(q_)*r0, -cos(q_)*r0, 1.02+.25*g_.random()]); ph = g_.random()*6; mane.append((p0+np.outer(.55*np.sin(t*1.5)+.05*np.sin(t*9+ph)*t, o)+np.stack([.30*np.sin(t*3.6+ph*.3)*t+t*t*.9, t*t*L*.62, .30*np.sin(t*3)-L*t*.62+.8*t*t], 1), .024*(1-t)**.5*g_.uniform(.4, 1.3)+.0015))
    tubes('Mane', mane, 'mane', hd, 5)
    [drape('Scarf', lambda u, v, x=x, w=w, L=L: (x+(u-.5)*w+.5*sin(v*4+x*3)*v+1.3*v, .55+.08*sin(u*9)+v*L*.7, 1.75+.35*sin(v*6+x)*v+.8*v*v-L*.25*v), 16, 80, 'scarf', T) for x, w, L in ((-.35, .42, 4.2), (.2, .34, 3.4))]
    f = J['ForeR']; sw = empty('Sword', (0, -.05, -1.24), (96, 0, 14), f); L = 5.4; blade('Great blade', sw, L, .30, .055, 'blade', MX((0, 0, .62)), .22, .12, .06); tubes('Hot edge', [([(-.30*(1+.12*sin(pi*t))*(1-max(0, (t-.78)/.22)**1.6)+.06*t*t*L-.004, 0, .62+t*L) for t in np.linspace(0, .995, 70)], .020)], 'hot', sw, 8); tubes('Grip', [([(0, 0, -1.15), (0, 0, .55)], .085)], 'hak', sw, 12); tubes('Wrap', [([(.095*cos(a_*s_), .095*sin(a_*s_), -1.1+1.6*a_/60) for a_ in np.linspace(0, 60, 400)], .016) for s_ in (-1, 1)], 'cord', sw, 5); sculpt('Guard', lambda P: chamfer(P, (0, 0, .58), (.46, .20, .05), .10), (-.6, -.35, .45), (.6, .35, .7), .015, 'brass', sw)
    return dict(rim=(1., .30, .07), key=(.80, .87, 1.), back=(1., .20, .035))

# ---------------------------------------------------------------- the picture
K = dict(A=king, B=seraph, C=ronin)[FOE](); bpy.context.view_layer.update(); hp = np.array(J['Head'].matrix_world@V((0, -.3, .6))); world((.004, .005, .008)); studio(.55, tuple(.5+.5*x for x in K['rim']), (.45, .60, 1.), 1.6)
k = N('sky'); x = k.n('Emission'); sp = k.n('VectorMath', operation='LENGTH'); k.l(k.coord(), sp.inputs[0]); d_ = sp.outputs['Value']; RR = 8.6; ed = k.n('TexNoise'); ed.inputs['Scale'].default_value = .5; ed.inputs['Detail'].default_value = 8; k.l(k.coord(), ed.inputs['Vector']); out_ = k.math('MAXIMUM', 0, k.math('SUBTRACT', d_, RR)); on = k.math('GREATER_THAN', d_, RR)
cor = k.math('ADD', k.math('MULTIPLY', k.math('EXPONENT', k.math('MULTIPLY', out_, -5.)), 3.6), k.math('MULTIPLY', k.math('EXPONENT', k.math('MULTIPLY', out_, -.42)), k.math('ADD', .10, k.math('MULTIPLY', ed.outputs['Fac'], .32)))); cor = k.math('MULTIPLY', cor, on); k.l(k.mix(1., (0, 0, 0), K['back']), x.inputs[0]); k.l(k.math('ADD', cor, .0025), x.inputs[1]); k.l(x.outputs[0], k.out.inputs[0]); M['sky'] = k.m
o = mesh('Sky', [(-60, 0, -60), (60, 0, -60), (60, 0, 60), (-60, 0, 60)], np.array([(0, 1, 2, 3)]), 'sky'); o.location = (.6, 24, 5.4); o.visible_diffuse = o.visible_glossy = o.visible_shadow = False
lamp('Key', (-7, -5.5, 8.5), (0, 0, 3.6), 1.6, 1050 if FOE != 'B' else 480, K['key']); lamp('Fill', (6, -10, 3), (0, 0, 3), 6, 130 if FOE != 'B' else 60, (.45, .60, 1.)); lamp('Rim L', (-5.5, 6, 7), (0, 0, 3.6), 1.6, 2300, K['rim']); lamp('Rim R', (6.5, 4.5, 4.5), (0, 0, 3.4), 1.4, 1700, K['rim'] if FOE == 'A' else (.50, .68, 1.)); lamp('Top', (.5, 2.5, 12), (0, 0, 4), 2., 620, (.75, .85, 1.)); lamp('Under', (0, -4, -3.5), (0, 0, 3), 2.5, 120, K['rim'])
emit('ember', K['rim'], 9.); n = 170; P = np.stack([g_.uniform(-6, 6, n), g_.uniform(-9, 14, n), g_.uniform(-2, 11, n)], 1); P = P[(np.abs(P[:, 0]) > 1.6) | (P[:, 1] > 3)]; tubes('Embers', [([p, p+np.array([g_.normal()*.03, .01, ln])], [.004+.012*g_.random()**3, .002]) for p, ln in ((p, .02+.30*g_.random()**3) for p in P)], 'ember')
if VIEW == 'face': c = hp+np.array([-1.15, -5.0, -.15]); camera(c, hp+np.array([0, 0, .10]), 74, 0, 2.8, tuple(hp+np.array([0, -.35, 0])))
else: camera(dict(A=(-2.2, -13.0, .2), B=(1.6, -15.5, .6), C=(-3.0, -12.8, .3))[FOE], dict(A=(.1, 0, 3.35), B=(0, 0, 3.75), C=(-.45, 0, 3.25))[FOE], dict(A=50, B=45, C=46)[FOE], dict(A=-4, B=3, C=-6)[FOE], 2.8, tuple(hp))
if VIEW == 'save': bpy.ops.wm.save_as_mainfile(filepath=OUT+'/foe.blend')
_r = bpy.ops.render.render
if os.environ.get('GPU'):
    shoot_src = None; p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'OPTIX'; p.get_devices(); [setattr(d, 'use', d.type == 'OPTIX') for d in p.devices]
    bpy.app.handlers.render_init.append(lambda *a: None); _t = KIT.read_text(encoding='utf8'); i = _t.index('def shoot('); exec(_t[i:_t.index('# ------------------------------------------------------------ bodies')].replace("c.device = 'CPU'", "c.device = 'GPU'").replace("'OPENIMAGEDENOISE'; c.denoising_use_gpu = False", "'OPTIX'"))
shoot()
