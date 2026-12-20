# The Gaoler, our own villain: a chained giant with hair over his face, spiked shackles, a skull belt, rags and a mace he has to drag.
# Runs inside upgrade.py (--extra). Helpers, head and hair blades come from the vampire's file. The second half is gaoler_gear.py.
from math import exp as exp_
from mathutils import Euler
HERE = Path(opt('--extra')).resolve().parent; VP = HERE.parents[2]/'lastbow/film/vampire.py'; src_ = VP.read_text(encoding='utf8'); cut_ = lambda a, b: src_[src_.index(a):src_.index(b)]
exec(compile(cut_('# The vampire', '# ---- head').replace("Path(opt('--extra')).resolve().parent/'tex'", 'VP.parent/"tex"'), 'vampire.py', 'exec')); q = random.Random(31)
def image(k, f, vec=None, data=False):
    n = k.n('TexImage', extension='REPEAT'); p_ = HERE/'tex'/f; n.image = bpy.data.images.load(str(p_ if p_.exists() else TEX/f)); n.image.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; k.l(vec or k.n('UVMap').outputs[0], n.inputs[0]); return n.outputs[0]
def crease(k, d, lo, hi):
    """1 in creases and under things that touch, 0 in the open"""
    n = k.n('AmbientOcclusion'); n.samples = 6; n.inputs['Distance'].default_value = d; return k.math('SUBTRACT', 1, k.ramp(n.outputs['AO'], lo, hi))
# ---- materials. 'print' in the name tells upgrade.py to leave them alone
def flesh(name, tex=None):
    """cold grey skin: bruises, dirt, veins that show through"""
    k = N(name); B = k.b.inputs; a, b = k.noise(1.5, 7, rough=.62), k.noise(5, 8, rough=.7); v = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value = 1.7; w = k.n('VectorMath', operation='ADD'); nn = k.n('TexNoise'); nn.inputs['Scale'].default_value = 1.6; nn.inputs['Detail'].default_value = 4; k.l(k.coord(), nn.inputs['Vector']); k.l(k.co, w.inputs[0]); k.l(nn.outputs['Color'], w.inputs[1]); k.l(w.outputs[0], v.inputs['Vector']); vein = k.math('MULTIPLY', k.ramp(v.outputs['Distance'], .022, .0), k.ramp(a, .46, .62))
    c = image(k, tex) if tex else k.mix(k.ramp(a, .30, .70), (.048, .043, .040), (.200, .182, .165))
    if not tex: c = k.mix(k.math('MULTIPLY', vein, .55), c, (.030, .036, .050)); c = k.mix(k.math('MULTIPLY', k.ramp(b, .50, .70), .75), c, (.026, .021, .018))
    cr = crease(k, .24, .40, .97); f_ = k.noise(16, 8, rough=.75); raw_ = k.math('MULTIPLY', cr, k.ramp(b, .36, .60))
    if not tex:
        c = k.mix(k.math('MULTIPLY', k.ramp(f_, .46, .66), .72), c, (.040, .032, .028)); c = k.mix(k.math('MULTIPLY', raw_, .80), c, (.095, .016, .011)); c = k.mix(k.math('MULTIPLY', k.ramp(cr, .45, 1.), .85), c, (.016, .009, .007))
    k.l(c, B['Base Color']); k.l(k.math('SUBTRACT', .60, k.math('MULTIPLY', k.ramp(a, .42, .62), .24)), B['Roughness']); B['Specular IOR Level'].default_value = .50; B['Subsurface Weight'].default_value = .06; B['Subsurface Radius'].default_value = (.08, .05, .04); B['Subsurface Scale'].default_value = .08
    if tex: k.l(image(k, tex.replace('.png', '_glow.png')), B['Emission Color']); B['Emission Strength'].default_value = .75; B['Specular IOR Level'].default_value = .4; bw = k.n('RGBToBW'); k.l(c, bw.inputs[0])
    k.l(k.bump(bw.outputs[0], .55, .05, k.bump(k.noise(90, 4, rough=.6), .16, .004)) if tex else k.bump(vein, .55, .020, k.bump(f_, .42, .016, k.bump(k.noise(80, 5, rough=.7), .34, .006))), B['Normal']); return k.m
def iron(name, c=(.030, .029, .030), c2=(.12, .115, .11), rust=(.085, .030, .012), r=.46):
    """hammered black iron: dents, scratches, rust in the low places"""
    k = N(name); B = k.b.inputs; big, mid, fine = k.noise(1.7, 7, rough=.6), k.noise(7, 8, rough=.72), k.noise(40, 5, rough=.7); ru = k.math('MULTIPLY', k.ramp(mid, .52, .66), k.ramp(big, .40, .62)); ge = k.n('NewGeometry'); wear = k.math('MULTIPLY', k.ramp(ge.outputs['Pointiness'], .515, .60), k.ramp(mid, .30, .55)); cr = crease(k, .10, .3, .9); k.l(k.mix(k.math('MULTIPLY', cr, .8), k.mix(k.math('MULTIPLY', wear, .85), k.mix(ru, k.mix(k.ramp(fine, .45, .72), c, c2), rust), (.34, .32, .30)), (.020, .010, .006)), B['Base Color']); k.l(k.math('SUBTRACT', .95, k.math('MULTIPLY', ru, .85)), B['Metallic']); k.l(k.math('ADD', r, k.math('MULTIPLY', ru, .42)), B['Roughness'])
    k.l(k.bump(big, .45, .07, k.bump(mid, .60, .022, k.bump(fine, .35, .005))), B['Normal']); return k.m
def rag(name, c, c2, rough=.95):
    """rotten cloth: thin threads, stains that climb from the hem"""
    k = N(name); B = k.b.inputs; uv = k.n('UVMap').outputs[0]; s = k.n('SeparateXYZ'); k.l(uv, s.inputs[0]); a = k.noise(1.6, 8, rough=.68); st = k.ramp(k.math('ADD', s.outputs[1], k.math('MULTIPLY', a, .7)), .85, 1.35); k.l(k.mix(k.math('MULTIPLY', st, .75), k.mix(k.ramp(a, .34, .66), c, c2), tuple(v*.35 for v in c)), B['Base Color']); B['Roughness'].default_value = rough; B['Sheen Weight'].default_value = .18; B['Specular IOR Level'].default_value = .2
    mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (150, 16, 1); k.l(uv, mp.inputs[0]); k.l(k.bump(k.noise(2.2, 6), .42, .07, k.bump(k.noise(1, 4, mp.outputs[0], .7), .30, .006)), B['Normal']); return k.m
def bonem(name):
    k = N(name); B = k.b.inputs; a, b = k.noise(2.2, 7, rough=.6), k.noise(11, 8, rough=.72); c = k.mix(k.ramp(a, .32, .68), (.095, .078, .058), (.26, .23, .185)); k.l(k.mix(k.math('MULTIPLY', crease(k, .20, .30, .95), .92), k.mix(k.math('MULTIPLY', k.ramp(b, .48, .66), .85), c, (.070, .048, .030)), (.014, .009, .006)), B['Base Color']); B['Roughness'].default_value = .62; k.l(k.bump(b, .40, .014, k.bump(k.noise(50, 4), .2, .004)), B['Normal']); return k.m
face, skin, ironm, ironb = flesh('Face print', 'gaoler_stare.png'), flesh('Grey skin print'), iron('Black iron print'), iron('Mace iron print', (.028, .026, .025), (.15, .14, .13), (.10, .036, .014), .42); bone, dark_ = bonem('Bone print'), rag('Hollow print', (.006, .005, .005), (.010, .008, .007))
hairm, streak = hair_print('Hair print g', (.021, .019, .019), (.005, .0045, .005)), None; hb = hairm.node_tree.nodes['Principled BSDF'].inputs; hb['Roughness'].default_value = .50; hb['Specular IOR Level'].default_value = .38
wool, hide, bandage, shirt, shoe = rag('Rag print green', (.020, .028, .029), (.050, .064, .064)), rag('Rag print brown', (.050, .034, .027), (.105, .075, .060)), rag('Bandage print', (.12, .108, .092), (.27, .245, .21)), rag('Trouser print g', (.018, .017, .018), (.044, .042, .042)), rag('Shoe print', (.026, .020, .017), (.070, .054, .045), .7); cut = rag('Cut print', (.055, .006, .005), (.10, .012, .009), .4)

# ---- parts that repeat
def spike(name, par, p, d, l, r, mat, n=10):
    p, d = Vector(p), Vector(d).normalized(); return (name, par, [[(p-d*.02, r*1.35), (p+d*l*.06, r*1.25), (p+d*l*.10, r)]+[(p+d*l*t, r*(1-t)**.92+.002) for t in (.25, .45, .65, .85, 1)]], mat, n)
def spikes(L):
    g = {}
    for nm, par, P, mat, n in L: g.setdefault((nm, par, mat, n), []).extend(P)
    for (nm, par, mat, n), P in g.items(): tubes(nm, par, P, mat, n)
def chain(name, par, pts, mat, l=.20, w=.062, r=.021):
    """real links along a path, every second one turned"""
    P = [Vector(p) for p in pts]; D_ = [0.]
    for a, b in zip(P, P[1:]): D_.append(D_[-1]+(b-a).length)
    def at_(s): s = min(max(s, 0), D_[-1]-1e-6); i = min(max(0, int(np.searchsorted(D_, s, 'right'))-1), len(P)-2); return P[i].lerp(P[i+1], (s-D_[i])/max(1e-9, D_[i+1]-D_[i]))
    step = l-2.5*r; n = max(1, int(D_[-1]/step)); L = []; side = None
    for k in range(n):
        a, b = at_(k*step), at_((k+1)*step); d = (b-a).normalized(); c = (a+b)/2; side = (d.orthogonal() if side is None else side-d*side.dot(d)).normalized(); s1 = side if k % 2 == 0 else d.cross(side); h = l/2-w; R_ = [(i, h) for i in range(13)]+[(i, -h) for i in range(12, 25)]+[(0, h), (1, h)]
        L.append([(c+s1*cos(pi*i/12)*w+d*(sin(pi*i/12)*w+e), r) for i, e in R_])
    return tubes(name, par, L, mat, 8)
def skull_(name, par, c, s, rot=(0, 0, 0), jaw=True):
    """a skull, faces -Y: brain case, brow, deep sockets, nose hole, cheek arches, teeth"""
    nz, na = 70, 96; R = Euler([radians(a) for a in rot]).to_matrix(); c = Vector(c); v, f = [], []
    for j in range(nz+1):
        th = pi*j/nz; z = -cos(th)
        for i in range(na):
            a = 2*pi*i/na; x, y = sin(th)*sin(a), -sin(th)*cos(a); X, Y, Z_ = x*.80, y*1.0, z*.86; low = max(0, -z-.12); X *= 1-.42*low; Y = Y*(1-.30*low) if y < 0 else Y*(1-.62*low); fr = max(0, -y)**.5 if y < 0 else 0
            e = exp_(-((abs(X)-.31)/.165)**4-((Z_+.08)/.155)**4)*(y < 0); ns_ = exp_(-(X/(.075+.12*max(0, -.18-Z_)))**2-((Z_+.36)/.12)**2)*(y < 0); br = exp_(-((abs(X)-.30)/.24)**2-((Z_-.13)/.075)**2)*fr; ck = exp_(-((abs(X)-.56)/.13)**2-((Z_+.30)/.085)**2)*fr; tmp = exp_(-((abs(X)-.74)/.14)**2-((Z_-.02)/.22)**2)*(y < .3); sg = 1 if X > 0 else -1
            Y += .46*e+.30*ns_-.10*br-.12*ck; X += (.07*ck-.09*tmp)*sg; v.append(c+R @ Vector((X, Y, Z_))*s)
        if j < nz: f += [(j*na+i, j*na+(i+1) % na, (j+1)*na+(i+1) % na, (j+1)*na+i) for i in range(na)]
    raw(name, par, v, f, [bone]); tt = []
    for row, z0, n_ in ((0, -.64, 10), (1, -.79, 9)):
        if row and not jaw: break
        for i in range(n_):
            if q.random() < .14: continue
            a = (i/(n_-1)-.5)*1.9; p = c+R @ Vector((.36*sin(a), -.60*cos(a)-.10, z0))*s; d = R @ Vector((0, 0, -1)); tt.append([(p+d*s*t*.15, s*(.040 if t < .8 else .028)) for t in (0, .3, .7, 1)])
    tubes(name+' teeth', par, tt, bone, 7)
    if jaw: tubes(name+' jaw', par, [[(c+R @ Vector((.56*sin(a)*(1-.1*cos(a)), -.66*cos(a)+.04, -.93+.56*abs(sin(a))**3))*s, s*(.135+.045*cos(a))) for a in np.linspace(-1.75, 1.75, 40)]], bone, 10)
def ragged(name, par, f, mat, nu, nv, rows, seed, cut_lo=.55):
    """cloth whose hem is torn into long points: f(u, v) with v up to each thread's own end"""
    g = random.Random(seed); u_ = 0.; pts = [(0, g.uniform(cut_lo, 1))]
    while u_ < 1: u_ += g.uniform(.02, .09); pts.append((min(1, u_), g.uniform(cut_lo, .80) if len(pts) % 2 else g.uniform(.80, 1.0)))
    xs, ys = zip(*pts); E = lambda u: float(np.interp(u, xs, ys))-.02*abs(sin(u*210)); return sheet(name, par, lambda u, v: f(u, v*E(u)), nu, nv, mat, .022, None, rows)

# ---- head: hangs forward, the hair covers it
exec(compile(cut_('def skull', 'for s_ in (-1, 1):                                                             # long pointed ears'), 'head', 'exec'))
for s_ in (-1, 1):
    v, f, n, m = [], [], 14, 16; T = [Vector((s_*(.480+.42*t), .08+.20*t, .40+.66*t-.10*t*t)) for t in np.linspace(0, 1, m+1)]
    for i, c in enumerate(T): w = .135*(1-(i/m)**1.6)+.002; v += [c+Vector((s_*.034*sin(a)*(1-i/m)-s_*.03*(cos(a)**2)*(1-i/m), .30*w*cos(a), w*cos(a)+.06*w*sin(a))) for a in np.linspace(0, 2*pi, n+1)[:-1]]
    raw('Ear', 'Head', v, [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(m) for j in range(n)], [skin])
    tubes('Ear iron', 'Head', [[(T[4+3*k]+Vector((s_*.06*cos(b), -.05+.02*cos(b), -.10+.055*sin(b))), .014) for b in np.linspace(0, 2*pi, 21)] for k in range(3)], ironm, 7)
exec(compile(cut_('HC, HR', 'for i in range(30): a'), 'hair', 'exec'))
for i in range(44): a = D(60+240*i/43)+jit(.05); blade(a, 44, q.uniform(170, 226), q.uniform(.070, .115), .0, q.uniform(.02, .10), jit(.10), jit(.25), jit(.10), thick=.026)
for i in range(34): a = D(46+268*i/33)+jit(.06); blade(a, 20, q.uniform(112, 220), q.uniform(.045, .095), .045, q.uniform(.04, .22), jit(.26), jit(.35), jit(.14), thick=.026)
for i in range(26): a = D(44+272*i/25)+jit(.08); blade(a, 5, q.uniform(84, 190), q.uniform(.040, .090), .07, q.uniform(.08, .30), jit(.30), jit(.4), jit(.2), thick=.026)
for a, th1, w in ((-62, 224, .085), (-54, 190, .075), (-46, 212, .080), (-38, 176, .070), (-31, 204, .085), (-24, 158, .065), (-17, 188, .080), (-10, 150, .062), (-4, 172, .060), (2, 132, .042), (40, 168, .050), (44, 200, .062), (48, 172, .070), (52, 216, .080), (60, 186, .080)): blade(D(a), 8, th1+jit(8), w, .05, q.uniform(.02, .10), jit(.10), jit(.25), jit(.08), thick=.024)
for i in range(22): a = D(q.choice((q.uniform(-64, 2), q.uniform(40, 70), q.uniform(18, 26) if i % 9 == 0 else -30))); blade(a, 10, q.uniform(130, 236), q.uniform(.014, .026), .07, q.uniform(.04, .20), jit(.16), jit(.4), jit(.14), thick=.012)             # loose wet strings
for i in range(420):                                                        # fine loose hair breaks up the big locks; the gap over the eye stays thin
    d_ = q.uniform(-180, 180)
    if 3 < d_ < 39 and q.random() < .93: continue
    blade(D(d_), q.uniform(2, 60), q.uniform(95, 232), q.uniform(.006, .015), q.uniform(.035, .085), q.uniform(.01, .20), jit(.16), jit(.5), jit(.18), thick=.008)
for i in range(60): a = D(q.uniform(48, 312)); blade(a, q.uniform(0, 40), q.uniform(60, 130), q.uniform(.005, .010), q.uniform(.09, .16), q.uniform(.10, .34), jit(.35), jit(.6), jit(.4), thick=.007)
V_, U_, F_ = [], [], []
for v, u, f in LOCK[0]: n0 = len(V_); V_ += v; U_ += u; F_ += [tuple(i+n0 for i in g) for g in f]
raw('Hair', 'Head', V_, F_, [hairm], True, U_); v, f, u, na, nt = [], [], [], 72, 26
for j in range(nt+1):
    for i in range(na): a = 2*pi*i/na; fr = max(0, cos(a)); p, _ = onhead(a, (104-46*fr**.45)*j/nt, -.045); v.append(p); u.append((i/na*12, .36))
raw('Scalp', 'Head', v, [(j*na+i, (j+1)*na+i, (j+1)*na+(i+1) % na, j*na+(i+1) % na) for j in range(nt) for i in range(na)], [hairm], True, u)
for o in [o for o in J['Head'].children if o.type == 'MESH']: o.data.transform(Matrix.Translation((0, 0, .17)))
exec(compile((HERE/'gaoler_gear.py').read_text(encoding='utf8'), 'gaoler_gear.py', 'exec'))
print('REPORT gaoler: hair blades', len(LOCK[0])); bpy.context.view_layer.update()
