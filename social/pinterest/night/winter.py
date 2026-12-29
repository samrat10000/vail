import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(33)
stone('ice', (.055, .085, .115), (.17, .225, .27), 1.5, (.80, .87, .94), .55, 1.); stone('rock', (.040, .055, .075), (.12, .15, .18), .8, (.80, .86, .93), .8, .8); M['ice'].node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = .25
stone('ridge', (.030, .042, .060), (.10, .13, .165), .8, (.80, .86, .93), .8, .7, -.32)
k = pbr('snow', (.80, .86, .94), .7, 0, .3, sub=.25, sheen=.2); B = k.b.inputs; B['Subsurface Radius'].default_value = (.05, .09, .14); B['Subsurface Scale'].default_value = .10; k.l(k.bump(k.noise(26, 4, rough=.8), .35, .006, k.bump(k.noise(3, 7), .4, .05)), B['Normal'])
k = pbr('bone', (.40, .45, .48), .45, 0, .45, coat=.2, sub=.08); a = k.noise(3, 9, rough=.68); c = k.mix(k.ramp(a, .34, .68), (.46, .52, .55), (.14, .17, .20)); c = k.mix(cavity(k, .10, .35, .95), c, (.010, .018, .028)); g = k.n('NewGeometry'); sp = k.n('SeparateXYZ'); k.l(g.outputs['Normal'], sp.inputs[0]); c = k.mix(k.ramp(k.math('ADD', sp.outputs[2], k.math('MULTIPLY', k.math('SUBTRACT', k.noise(9, 6), .5), .8)), .45, .62), c, (.80, .87, .94)); k.l(c, k.b.inputs['Base Color']); vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = 3.2; wv = k.n('VectorMath', operation='ADD'); nn = k.n('TexNoise'); nn.inputs['Scale'].default_value = 3.; nn.inputs['Detail'].default_value = 6; k.l(k.coord(), nn.inputs['Vector']); k.l(k.co, wv.inputs[0]); k.l(nn.outputs['Color'], wv.inputs[1]); k.l(wv.outputs[0], vo.inputs['Vector']); k.l(k.bump(k.ramp(vo.outputs['Distance'], 0, .03), .8, .03, k.bump(k.noise(24, 8, rough=.78), .9, .03, k.bump(a, .8, .08))), k.b.inputs['Normal'])
k = pbr('icicle', (.72, .88, .98), .08, 0, .6, coat=.5); k.b.inputs['Transmission Weight'].default_value = .55; k.b.inputs['IOR'].default_value = 1.31; k.l(k.bump(k.noise(12, 5), .3, .02), k.b.inputs['Normal'])
hairmat('fur', (.10, .13, .16), (.62, .70, .78), .6); emit('eye', (.30, .80, 1.), 16); emit('crack', (.18, .62, 1.), 5); emit('window', (1., .50, .12), 26); emit('flare', (1., .22, .04), 160); pbr('wood', (.12, .06, .03), .8); pbr('bark', (.05, .035, .03), .9); leaf = pbr('pine', (.018, .045, .040), .8); cloth('parka', (.85, .24, .03), (.55, .13, .02), weave=400); cloth('jean', (.04, .05, .08), weave=400); skinmat('skin', (.58, .36, .25)); pbr('gear', (.03, .03, .035), .6); pbr('flake', (.9, .95, 1), .6)
W = empty('Giant', (0, 1.6, 0), (0, 0, 0))
def rough(p, a, s, seed, st=1.): n = np.abs(fnoise(p, s, seed, 4)); m = fnoise(p*np.array([.7, .7, 2.6], 'f4'), s*.9, seed+3, 3); return a*(n*1.3-.25)+a*.55*st*np.round(m*4)/4
# ---- body: stacked blocks of rock and ice
def torso(p):
    d = box(p, (0, 0, 0), (1.12, .66, 1.05), .16); d = su(d, box(p, (0, -.40, .45), (.90, .42, .42), .16), .12)
    for i in range(4): d = su(d, box(p, (.30+.02*i, -.56-.02*(i % 2), -.02-.27*i), (.25, .16, .115), .05), .04)
    d = su(d, path(p, [((.12, -.84, .84), .10), ((.62, -.80, .78), .13), ((1.12, -.48, .92), .13)], .06), .06); return d+rough(p, .085, 2.4, 4)
sculpt('Torso', torso, (-1.45, -1.15, -1.3), (1.45, .95, 1.3), .020, 'ice', W, sym=False).location = (0, 0, .62)
def shoulder(p): d = box(p, (0, 0, 0), (.80, .80, .58), .22); d = su(d, box(p, (.14, -.30, .30), (.52, .46, .34), .14), .10); d = su(d, path(p, [((.45, -.1, .3), .20), ((.85, -.15, .62), .11), ((1.0, -.15, 1.02), .015)], .05), .08); return d+rough(p, .10, 2.2, 14)
def arm(L, h): return lambda p: su(box(p, (0, 0, -L/2), (h, h, L/2+.12), .14), box(p, (0, -.10, -L+.12), (h+.10, h+.06, .16), .08), .05)+rough(p, .075, 2.6, int(L*20))
hands = []
for s, h in ((-1, (-1.62, -2.05, .16)), (1, (1.70, -1.95, .02))):
    u, l = ik('Arm', (s*1.62, .05, 1.30), h, 1.35, 1.40, (s*1.2, .4, .6), W); o = sculpt('Shoulder', shoulder, (-1.1, -1.15, -.9), (1.35, 1.1, 1.35), .021, 'ice', W); o.location = (s*1.62, .02, 1.36); o.scale = (s, 1, 1); sculpt('Upper', arm(1.35, .50), (-.85, -.85, -1.7), (.85, .85, .4), .021, 'ice', u); sculpt('Lower', arm(1.30, .56), (-.95, -.95, -1.65), (.95, .95, .4), .021, 'ice', l)
    H_ = empty('Hand', V(h)+V((0, 0, .10)), (0, 0, s*-10), W); hands.append(H_)
    def hand(p):
        d = box(p, (0, .22, .05), (.58, .52, .30), .13)
        for i in range(4): x = -.44+.295*i; y = -.30-.10*sin(pi*(i+.7)/4.2); d = su(d, box(p, (x, y, .10), (.130, .30, .20), .06), .03); d = su(d, box(p, (x, y-.34, -.10), (.122, .16, .28), .05), .03); d = su(d, path(p, [((x, y-.46, -.28), .085), ((x, y-.52, -.52), .055), ((x, y-.46, -.78), .008)], .03), .03)
        d = su(d, box(p, (-s*.66, -.10, .02), (.16, .36, .18), .07), .05); return d+rough(p, .045, 3.6, 40)
    sculpt('Hand', hand, (-1.05, -1.1, -.95), (1.05, .95, .55), .017, 'ice', H_)
# ---- skull head
HD = empty('Head', (0, -.62, 2.18), (20, 0, -5), W); HD.scale = (1.12,)*3
def head(p):
    d = box(p, (0, .02, .12), (.66, .66, .52), .20); d = su(d, box(p, (0, -.36, -.30), (.42, .36, .30), .12), .14); d = su(d, path(p, [((.02, -.78, .10), .10), ((.32, -.76, .225), .13), ((.70, -.50, .34), .13)], .05), .08); d = su(d, path(p, [((.60, -.52, .0), .09), ((.46, -.62, -.16), .10), ((.66, -.2, -.14), .09)], .05), .07)
    d = sd(d, ell(p, (.31, -.70, .045), (.17, .26, .105)), .05); d = sd(d, ell(p, (.085, -.76, -.20), (.062, .16, .12)), .03); d = su(d, path(p, [((0, -.78, .20), .07), ((0, -.82, -.02), .05), ((0, -.74, -.10), .02)], .03), .04)
    d = np.maximum(d, -(p[..., 2]+.52)); return d+np.abs(fnoise(p, 4.2, 5, 4))*.075-.018-.030*np.clip(1-np.abs(fnoise(p*np.array([1.4, 1, .6], 'f4'), 2.6, 77, 2))/.035, 0, 1)+np.abs(fnoise(p*np.array([1, 1, .4], 'f4'), 11, 8, 2))*.014
sculpt('Skull', head, (-.95, -1.1, -.62), (.95, .85, .85), .0125, 'bone', HD, sym=True)
def jaw(p): d = path(p, [((0, -.66, -.72), .13), ((.28, -.60, -.70), .14), ((.52, -.25, -.55), .13), ((.62, .12, -.30), .11)], .06); return d+np.abs(fnoise(p, 4.5, 9, 4))*.045
sculpt('Jaw', jaw, (-.85, -.95, -1.0), (.85, .4, -.05), .0125, 'bone', HD, sym=True)
for row, z0, hh, n in ((1, -.478, .098, 9), (-1, -.655, .085, 9)):
    for i in range(n):
        x = (i-(n-1)/2)*.112; y = -.725+.9*max(0, abs(x)-.26)**1.3; o = rbox('Tooth', (.050*q.uniform(.86, 1.02), .055, hh*q.uniform(.72, 1.08)), 'bone', HD, (x, y+(.03 if row < 0 else 0), z0), .018, 3, (.82, .9) if row > 0 else None, (q.uniform(-5, 5), q.uniform(-5, 5), x*-38))
for s in (-1, 1): o = sculpt('Eye', lambda p: ell(p, (0, 0, 0), (.050, .04, .036)), (-.1,)*3, (.1,)*3, .008, 'eye', HD); o.location = (s*.31, -.60, .035); point('Eye light', (W.matrix_world@HD.matrix_basis)@V((s*.31, -.82, .04)), 1.5, (.25, .70, 1), .05)
an, ic = [], []
def branch(p, d, l, r, depth, g, s):
    pts = [np.array(p, 'f4')]; d = np.array(d, 'f4'); up_ = np.array([s*-.10, 0, .20])
    for i in range(12): d = d+up_*.42+np.array([g.gauss(0, .07), g.gauss(0, .07), 0]); d /= np.linalg.norm(d); pts.append(pts[-1]+d*l/12)
    an.append((pts, r*(1-.75*np.linspace(0, 1, 13)**1.3)*(1+.05*np.sin(np.arange(13)*2.4))+.002))
    for i in range(2, 12, 2):
        if g.random() < .6: L = g.uniform(.05, .20); ic.append(([pts[i]+np.array([0, 0, -r*.5]), pts[i]+np.array([0, 0, -r*.5-L*.5]), pts[i]+np.array([0, 0, -r*.5-L])], [.016, .010, .001]))
    if depth:
        for i, sg in zip((3, 6, 8), (1, -1, 1)): dd = d*.55+np.array([sg*s*.75, g.uniform(-.5, .1), .55]); branch(pts[i], dd/np.linalg.norm(dd), l*g.uniform(.42, .62), r*.62, depth-1, g, s)
for s in (-1, 1): branch((s*.50, .0, .50), (s*1.0, .02, .42), 1.60, .125, 2, rnd(7+s), s)
tubes('Antlers', an, 'bone', HD, 12); 
for i in range(70): a = (i/69-.5)*2.9; x, y = .56*sin(a), -.70*cos(a)+.10; L = q.uniform(.16, .80)*(1.35-.5*abs(sin(a))); ic.append(([(x, y, -.74+.42*abs(sin(a))**3), (x*1.02, y-.01, -.74-L*.5), (x*1.02, y+.02, -.74-L)], [q.uniform(.022, .042), .02, .002]))
tubes('Icicles', ic, 'icicle', HD, 9)
# fur mantle round the neck
L = []
for i in range(1500): a = q.uniform(0, 2*pi); r = q.uniform(.55, 1.0); x, y = 1.18*r*sin(a), -.80*r*cos(a); z = 1.72-.42*r**2+q.uniform(-.05, .05); L.append(shard((x, y, z), (sin(a)*.9, -cos(a)*.9, -.35), q.uniform(.22, .48), q.uniform(.014, .034), .012, q.uniform(-.6, .6), (cos(a), sin(a), 0), 9, (0, 0, -1.3)))
locks('Mantle', L, 'fur', W)
# ---- cracks of light in the chest
ck = []
for s0, p0, p1 in ((3, (-.30, -.90, .82), (.22, -.80, -.55)), (5, (.35, -.92, .95), (.10, -.86, .25)), (8, (-.62, -.84, .50), (-.25, -.86, .15))): ck += bolt(V(p0)+V((0, 1.6, 0)), V(p1)+V((0, 1.6, 0)), s0, .016, .16, 1, .2, .4)
0 and tubes('Cracks', [(np.asarray(a), b) for a, b in ck], 'crack', None, 5)
# ---- the ridge he leans on, and lower snow in front
def ridge(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]; h = -.10+.16*np.cos(x*1.3+.4)-.10*np.abs(x)*.6+.10*fnoise(p*np.array([1, 1, 0], 'f4'), 1.3, 2, 4); d = np.maximum(z-h-.55*np.clip(y+.1, -9, .0)*0, -(y+.62+.42*(h-z)+.20*fnoise(p, 1.4, 6, 4))); d = np.maximum(d, y-1.0); return (d+rough(p, .11, 1.9, 31, .25))*.7
sculpt('Ridge', ridge, (-3.0, -2.8, -3.4), (3.0, .9, .45), .026, 'ridge')
def drift(p): x, y, z = p[..., 0], p[..., 1], p[..., 2]; h = -1.92+.30*np.abs(x-.35)**1.15*.55-.10*(y+3.4)+.13*fnoise(p*np.array([1, .6, 0], 'f4'), 1.1, 71, 3)+.018*np.sin(x*9+y*22+3*fnoise(p*np.array([1, 1, 0], 'f4'), 1.5, 3, 2)); return (z-h)*.8
sculpt('Drift', drift, (-3.4, -6.4, -3.2), (3.4, -1.6, -.3), .030, 'snow')
# ---- pines
def pine(seed):
    g = rnd(seed); v, f, mi = [], [], []; n = 9
    for j in range(n):
        z0 = .16+.84*j/n; r = .27*(1-j/n)**.85+.018; m = 11; b = len(v); v.append((0, 0, z0+.17))
        for i in range(m*2): a = pi*i/m+g.uniform(-.1, .1)+j; rr_ = r*(1 if i % 2 == 0 else .52)*g.uniform(.82, 1.15); v.append((rr_*cos(a), rr_*sin(a), z0-(.075 if i % 2 == 0 else .0)))
        f += [(b, b+1+i, b+1+(i+1) % (2*m)) for i in range(2*m)]
    return v, f
stone('pinesnow', (.016, .040, .040), (.030, .062, .055), 8., (.78, .86, .94), .8, .3); PN = [pine(i) for i in range(4)]; TR = [[] for _ in PN]
def plant(p, h): e = Euler((q.gauss(0, .05), q.gauss(0, .05), q.uniform(0, 6.3))).to_matrix(); TR[q.randrange(4)].append(np.column_stack([np.array(e)*h, np.array(p)-np.array([0, 0, .03*h])]))
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
def drop(x, y, z0=6, names=()):
    hit, p, n, i, ob, m = S.ray_cast(dg, V((x, y, z0)), V((0, 0, -1))); return (p, n, ob.name.split('.')[0]) if hit else (None, None, '')
for _ in range(900):
    s = q.choice((-1, 1)); x, y = s*q.uniform(1.0, 2.45), 1.6+q.uniform(-.75, .75); p, n, nm = drop(x, y)
    if nm in ('Shoulder', 'Upper') and abs(n.z) > .55 and not (x > 1.25 and x < 1.75 and y < 1.45): plant(p, q.uniform(.16, .34))
for _ in range(520):
    x, y = q.uniform(-2.6, 2.6), q.uniform(-.55, .4); p, n, nm = drop(x, y, .7)
    if nm == 'Ridge' and abs(n.z) > .5 and all((V((x, y, 0))-V((*h_.matrix_world.translation.xy, 0))).length > .75 for h_ in hands): plant(p, q.uniform(.10, .24))
for _ in range(260):
    x = q.choice((-1, 1))*q.uniform(.95, 2.7); y = q.uniform(-4.4, -2.1); p, n, nm = drop(x, y, -.2)
    if nm == 'Drift': plant(p, q.uniform(.30, .72)*(1.15 if abs(x) > 1.5 else .7))
for (v, f), X in zip(PN, TR):
    if X: stamp('Pines', v, f, np.array(X), 'pinesnow', smooth=False)
print('pines', [len(x) for x in TR])
# ---- cabin on his shoulder
p, n, nm = drop(1.50, 1.22); C_ = empty('Cabin', p+V((0, 0, -.02)), (0, 0, -16)); c = .092; print('cabin on', nm, p)
rbox('Walls', (1.25*c, 1.0*c, .75*c), 'wood', C_, (0, 0, .75*c), .006); [rbox('Log', (1.32*c, .05*c, .06*c), 'bark', C_, (0, -1.02*c, z*c), .004) for z in np.arange(.15, 1.5, .19)]; mesh('Gable', [(-1.25*c, y*c, 1.5*c) for y in (-1, 1)]+[(1.25*c, y*c, 1.5*c) for y in (-1, 1)]+[(-1.25*c, 0, 2.5*c), (1.25*c, 0, 2.5*c)], [(0, 1, 4), (2, 5, 3)], 'wood', C_, False)
for s in (-1, 1): rbox('Roof', (1.55*c, .86*c, .10*c), 'snow', C_, (0, s*.62*c, 2.08*c), .010, rot_=(s*-45, 0, 0))
rbox('Window', (.26*c, .04*c, .24*c), 'window', C_, (-.62*c, -1.06*c, .85*c), .003); rbox('Door', (.26*c, .04*c, .48*c), 'bark', C_, (.45*c, -1.06*c, .50*c), .004); rbox('Chimney', (.17*c, .17*c, .55*c), 'rock', C_, (.7*c, .35*c, 2.5*c), .005); bpy.context.view_layer.update(); point('Window light', C_.matrix_world@V((-.62*c, -1.9*c, .8*c)), .55, (1, .5, .15), .02)
# ---- the climber with a flare
p, n, nm = drop(.12, -4.75, -.2); u = .078; G_ = empty('Climber', p+V((0, 0, -.01)), (0, 0, 10))
rbox('T', (1*u, .56*u, 1*u), 'parka', G_, (0, 0, 3*u), .014); rbox('Hood', (.70*u, .68*u, .66*u), 'parka', G_, (0, .03*u, 4.66*u), .022); rbox('Pack', (.72*u, .40*u, .85*u), 'gear', G_, (0, -.90*u, 3.15*u), .012); rbox('Roll', (.80*u, .20*u, .20*u), 'jean', G_, (0, -.90*u, 4.15*u), .014); [rbox('L', (.47*u, .47*u, 1*u), 'jean', G_, (s*.52*u, s*.18*u, 1*u), .012, rot_=(s*8, 0, 0)) for s in (-1, 1)]; rbox('A', (.46*u, .46*u, 1*u), 'parka', G_, (-1.55*u, 0, 3*u), .012, rot_=(0, 8, 0)); rbox('A', (.46*u, .46*u, 1*u), 'parka', G_, (1.70*u, 0, 4.38*u), .012, rot_=(0, -160, 0)); tubes('Flare stick', [([(2.0*u, 0, 5.2*u), (2.28*u, 0, 6.15*u)], .010)], 'gear', G_, 8); o = sculpt('Flare', lambda p: ell(p, (0, 0, 0), (.024, .024, .036)), (-.045,)*3, (.045,)*3, .006, 'flare', G_); o.location = (2.33*u, 0, 6.35*u); bpy.context.view_layer.update(); point('Flare light', o.matrix_world.translation+V((0, .02, .03)), 34, (1, .26, .06), .03)
for i in range(16): y = -4.95-.10*i; x = .10+.05*sin(i*.7)+(.035 if i % 2 else -.035); p2, n2, nm = drop(x, y, -.2); (p2 is not None) and rbox('Print', (.018, .032, .010), 'rock', None, p2+V((0, 0, -.004)), .005)
# ---- mountains behind, snowfall
def range_(y, base, amp, seed, w, m):
    xs = np.linspace(-w, w, 700); h = np.array([base+amp*(1-abs(noise.noise(V((x*.16*12/w, seed, 0)))*2))*1.0+amp*.45*noise.fractal(V((x*.7*12/w, seed, 3)), 1, 2, 6) for x in xs]); rows = []
    for j, t in enumerate(np.linspace(0, 1, 40)): rows += [(x, y-3.0*t*(amp)+.5*noise.noise(V((x*.8, t*4, seed))), hh-(hh-base+2.0)*t+.30*amp*noise.fractal(V((x*.9*12/w, t*6, seed)), 1, 2, 4)*min(1, t*4)) for x, hh in zip(xs, h)]
    mesh('Range', rows, np.array([(j*700+i, j*700+i+1, (j+1)*700+i+1, (j+1)*700+i) for j in range(39) for i in range(699)]), m)
range_(16, .4, 2.6, 3, 9, 'rock'); range_(30, 2.0, 4.6, 8, 14, 'rock')
fl = np.random.default_rng(5); X = [np.column_stack([np.eye(3)*s, p]) for s, p in zip(fl.uniform(.003, .010, 1500), np.column_stack([fl.uniform(-3, 3, 1500), fl.uniform(-9, 2, 1500), fl.uniform(-2.6, 5.4, 1500)]))]; stamp('Snowfall', [(cos(a)*sin(b), sin(a)*sin(b), cos(b)) for b in (.05, .8, 1.57, 2.34, 3.09) for a in np.linspace(0, 2*pi, 10, endpoint=False)], [(j*10+i, j*10+(i+1) % 10, (j+1)*10+(i+1) % 10, (j+1)*10+i) for j in range(4) for i in range(10)], np.array(X), 'flake')
world((.42, .56, .74), .32, (.10, .19, .33)); lamp('Moon', (-6, 7, 9), (0, 1, 1.5), 1.4, 5200, (.72, .86, 1)); lamp('Rim', (6, 6, 5), (0, 1.5, 1.5), 1.4, 2600, (.55, .75, 1)); lamp('Key', (-5, -8, 7), (0, 1, 1.4), 1.8, 380, (.80, .90, 1)); lamp('Low', (3, -7, -.5), (0, 1, 1.5), 2, 90, (.6, .8, 1))
camera((.25, -21, -.05), (0, 0, .96), 106); shoot(z=True)
