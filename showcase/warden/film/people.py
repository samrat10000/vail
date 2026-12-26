# Film-quality cast for THE WARDEN. Same joints as the rough (world.Char), so every pose works on both.
# One unit here is one block unit (0.31 m); the root empty is scaled. Characters face -Y; their left is +X.
import bpy, bmesh, numpy as np, random, math
from math import sin, cos, pi, radians, hypot
from mathutils import Vector, Matrix, noise
MT = {}; COL = [None]
def link(o, par=None, loc=(0, 0, 0), rot=None):
    COL[0].objects.link(o); o.location = loc
    if rot: o.rotation_euler = rot
    if par: o.parent = par
    return o
def grid(n, V, m, cu=True, uv=None, caps=(0, 0)):
    """V: (rows, cols, 3) surface. cu closes the columns"""
    R, C = V.shape[:2]; F = []; cc = C if cu else C-1
    i = np.arange(R-1)[:, None]*C; j = np.arange(cc)[None]; k = (j+1) % C; f = np.stack([i+j, i+k, i+C+k, i+C+j], -1).reshape(-1, 4)
    me = bpy.data.meshes.new(n); L = [tuple(q) for q in f.tolist()]
    if caps[0]: L.append(tuple(range(C-1, -1, -1)))
    if caps[1]: L.append(tuple(range((R-1)*C, R*C)))
    me.from_pydata(V.reshape(-1, 3).tolist(), [], L); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.materials.append(m)
    u = me.uv_layers.new(name='UV'); co = np.zeros((len(me.loops), 2)); vi = np.empty(len(me.loops), int); me.loops.foreach_get('vertex_index', vi); a = (vi % C)/C; b = (vi//C)/(R-1)
    q = np.arange(len(vi)).reshape(-1)[:len(f)*4].reshape(-1, 4)
    if cu: wrap = (a[q].max(1)-a[q].min(1)) > .5; w = a[q]; w[wrap] = np.where(w[wrap] < .5, w[wrap]+1, w[wrap]); a[q] = w
    co[:, 0] = a; co[:, 1] = b; u.data.foreach_set('uv', co.ravel()); me.update(); return bpy.data.objects.new(n, me)
def fnoise(P, f, s=0.): return np.array([noise.noise(Vector(p)*f+Vector((s, s*1.7, -s))) for p in P.reshape(-1, 3)]).reshape(P.shape[:-1])
def sq(t, n): c, s = np.cos(t), np.sin(t); return np.sign(c)*np.abs(c)**(2/n), np.sign(s)*np.abs(s)**(2/n)
# ------------------------------------------------------------ materials
def nodes(n):
    M = bpy.data.materials.new(n); M.use_nodes = True; t = M.node_tree; b = t.nodes['Principled BSDF']; MT[n] = M
    def N(k, **a):
        q = t.nodes.new('ShaderNode'+k)
        for x, y in a.items():
            if isinstance(x, str) and x.startswith('i_'): q.inputs[x[2:].replace('_', ' ')].default_value = y
            else: setattr(q, x, y)
        return q
    return M, t, b, N, t.links.new
def ramp(N, l, fac, *st):
    r = N('ValToRGB'); e = r.color_ramp.elements
    while len(e) < len(st): e.new(.5)
    for q, (p, c) in zip(e, st): q.position = p; q.color = (*c, 1) if len(c) == 3 else c
    l(fac, r.inputs[0]); return r.outputs[0]
def mixc(N, l, f, a, b, mode='MIX'):
    m = N('Mix', data_type='RGBA', blend_type=mode)
    for i, x in ((0, f), (6, a), (7, b)):
        if hasattr(x, 'links'): l(x, m.inputs[i])
        else: m.inputs[i].default_value = (*x, 1) if isinstance(x, tuple) and len(x) == 3 else x
    return m.outputs[2]
def mth(N, l, op, a, b=0.):
    m = N('Math', operation=op)
    for i, x in ((0, a), (1, b)):
        if hasattr(x, 'links'): l(x, m.inputs[i])
        else: m.inputs[i].default_value = x
    return m.outputs[0]
def surface(n, c, rough=.8, weave=70., wt=.35, wear=.35, wearc=None, lint=.5, sheen=.35, wet=0., metal=0., grain=None, bump=.012, sss=0., coat=0.):
    """general worn surface: two sizes of colour change, weave, grime in hollows, rubbed edges, roughness that varies"""
    if n in MT: return MT[n]
    M, t, b, N, l = nodes(n); g = N('TexCoord').outputs['Object']; big = N('TexNoise', i_Scale=1.7, i_Detail=6., i_Roughness=.62); l(g, big.inputs['Vector']); mid = N('TexNoise', i_Scale=9., i_Detail=8., i_Roughness=.7); l(g, mid.inputs['Vector'])
    dk = tuple(x*(.88 if sss else .62) for x in c); lt = tuple(min(1, x*(1.08 if sss else 1.28)+.004) for x in c); q = ramp(N, l, big.outputs['Fac'], (.32, dk), (.5, c), (.72, lt)); q = mixc(N, l, .10 if sss else .55, q, ramp(N, l, mid.outputs['Fac'], (.3, (.55,)*3), (.7, (1.15,)*3)), 'MULTIPLY')
    ao = N('AmbientOcclusion', samples=4, i_Distance=.16); q = mixc(N, l, ramp(N, l, ao.outputs['AO'], (.45, (1,)*3), (.95, (0,)*3)), q, tuple(x*.35 for x in c)); geo = N('NewGeometry').outputs['Pointiness']
    if wear: k = mth(N, l, 'MULTIPLY', ramp(N, l, geo, (.52, (0,)*3), (.6, (1,)*3)), ramp(N, l, mid.outputs['Fac'], (.42, (0,)*3), (.62, (wear,)*3))); q = mixc(N, l, k, q, wearc or tuple(min(1, x*2.6+.03) for x in c))
    H = None
    if weave:
        nx = N('SeparateXYZ'); l(N('TexCoord').outputs['Normal'], nx.inputs[0]); H = None
        for i, ax in enumerate('XYZ'): w1 = N('TexWave', wave_type='BANDS', bands_direction=ax, i_Scale=weave*.32, i_Distortion=1.2, i_Detail=2.); l(g, w1.inputs[0]); fd = ramp(N, l, mth(N, l, 'ABSOLUTE', nx.outputs[i]), (.45, (0,)*3), (.8, (1,)*3)); w1 = mixc(N, l, fd, w1.outputs['Fac'], (.75,)*3); H = w1 if H is None else mth(N, l, 'MULTIPLY', H, w1)
        q = mixc(N, l, wt, q, ramp(N, l, H, (.1, (.45,)*3), (.6, (1.3,)*3)), 'MULTIPLY')
    if lint:
        v = N('TexVoronoi', feature='F1', i_Scale=23., i_Randomness=1.); s = N('Mapping'); s.inputs['Scale'].default_value = (1, 1, .28); l(g, s.inputs[0]); l(s.outputs[0], v.inputs['Vector']); d = mth(N, l, 'MULTIPLY', ramp(N, l, v.outputs['Distance'], (.035, (1,)*3), (.06, (0,)*3)), ramp(N, l, mid.outputs['Fac'], (.5, (0,)*3), (.6, (lint,)*3))); q = mixc(N, l, d, q, (.42, .36, .27))
    l(q, b.inputs['Base Color']); rr = ramp(N, l, mid.outputs['Fac'], (.3, (max(.05, rough-.16),)*3), (.7, (min(1, rough+.1),)*3))
    if wet: rr = mixc(N, l, ramp(N, l, big.outputs['Fac'], (.42, (wet,)*3), (.62, (0,)*3)), rr, (.3, .3, .3))
    l(rr, b.inputs['Roughness']); b.inputs['Metallic'].default_value = metal
    if sheen: b.inputs['Sheen Weight'].default_value = sheen*.3; b.inputs['Sheen Tint'].default_value = (*[min(1, x*5+.03) for x in c], 1); b.inputs['Sheen Roughness'].default_value = .45
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (1, .32, .16); b.inputs['Subsurface Scale'].default_value = .035
    if coat: b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .2
    fine = N('TexNoise', i_Scale=grain or 160., i_Detail=4.); l(g, fine.inputs['Vector']); h = mth(N, l, 'ADD', mth(N, l, 'MULTIPLY', fine.outputs['Fac'], .5), mth(N, l, 'MULTIPLY', mid.outputs['Fac'], .8))
    if H is not None: h = mth(N, l, 'ADD', h, mth(N, l, 'MULTIPLY', H, 1.1))
    bp = N('Bump', i_Strength=.75, i_Distance=bump); l(h, bp.inputs['Height']); l(bp.outputs[0], b.inputs['Normal']); return M
def hairm(n, c, tip):
    if n in MT: return MT[n]
    M, t, b, N, l = nodes(n); u = N('UVMap').outputs[0]; s = N('Mapping'); s.inputs['Scale'].default_value = (34, 1.3, 1); l(u, s.inputs[0]); f = N('TexNoise', i_Scale=1., i_Detail=5., i_Roughness=.6); l(s.outputs[0], f.inputs['Vector']); x = N('SeparateXYZ'); l(u, x.inputs[0])
    q = mixc(N, l, ramp(N, l, f.outputs['Fac'], (.35, (0,)*3), (.68, (1,)*3)), tuple(k*.45 for k in c), c); q = mixc(N, l, ramp(N, l, x.outputs[1], (.55, (0,)*3), (1., (.75,)*3)), q, tip); ob = N('ObjectInfo').outputs['Random']
    l(q, b.inputs['Base Color']); l(ramp(N, l, f.outputs['Fac'], (.3, (.44,)*3), (.7, (.66,)*3)), b.inputs['Roughness']); b.inputs['Specular IOR Level'].default_value = .32; bp = N('Bump', i_Strength=.9, i_Distance=.012); l(f.outputs['Fac'], bp.inputs['Height']); l(bp.outputs[0], b.inputs['Normal']); return M
def skinm(n, c): return surface(n, c, .5, 0, 0, .0, None, 0, .08, 0, 0, 240., .004, .22)
def glow(n, c, e):
    if n in MT: return MT[n]
    M, t, b, N, l = nodes(n); b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = e; return M
def steel(): return surface('steel', (.4, .4, .41), .34, 0, 0, .5, (.75, .74, .72), 0, 0, 0, 1., 90., .004)
# ------------------------------------------------------------ building blocks
def merge(n, B, m, par, loc=(0, 0, 0)):
    """B: list of (verts, faces)"""
    V, F, k = [], [], 0
    for v, f in B: V += [tuple(p) for p in v]; F += [tuple(i+k for i in q) for q in f]; k += len(v)
    me = bpy.data.meshes.new(n); me.from_pydata(V, [], F); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.materials.append(m); return link(bpy.data.objects.new(n, me), par, loc)
def bar(a, b, r, r2=None, k=6):
    a, b = Vector(a), Vector(b); d = b-a; q = d.to_track_quat('Z', 'X').to_matrix(); r2 = r2 or r; V = []
    for h, s in ((0, .55), (.12, 1), (.88, 1), (1, .55)): V += [a+d*h+q @ Vector((cos(2*pi*i/k)*r*s, sin(2*pi*i/k)*r2*s, 0)) for i in range(k)]
    F = [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for j in range(3) for i in range(k)]+[tuple(range(k-1, -1, -1)), tuple(range(3*k, 4*k))]; return V, F
def stitches(n, path, m, par, L=.075, gap=.045, r=.011, off=None):
    """dashes of thread along a path"""
    P = np.array([tuple(p) for p in path], float)
    if len(P) < 2: return None
    D = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); at = lambda q: Vector([np.interp(q, D, P[:, i]) for i in range(3)]); B = []; t = 0.
    while t+L < D[-1]: B.append(bar(at(t), at(t+L), r, r*.8, 5)); t += L+gap
    return merge(n, B, m, par) if B else None
def sweep(path, r, k=8, closed=False, flat=1.):
    P = [Vector(p) for p in path]; n = len(P); V = []; up = None
    for i, p in enumerate(P):
        a, b = (P[(i-1) % n], P[(i+1) % n]) if closed else (P[max(0, i-1)], P[min(n-1, i+1)]); d = (b-a).normalized(); up = up if up else (Vector((0, 0, 1)) if abs(d.z) < .9 else Vector((0, 1, 0))); s = d.cross(up).normalized(); up = s.cross(d).normalized(); R = r(i/(n-1)) if callable(r) else r
        V += [p+s*cos(2*pi*j/k)*R+up*sin(2*pi*j/k)*R*flat for j in range(k)]
    F = [(i*k+j, i*k+(j+1) % k, ((i+1) % n)*k+(j+1) % k, ((i+1) % n)*k+j) for i in range(n if closed else n-1) for j in range(k)]
    if not closed: F += [tuple(range(k-1, -1, -1)), tuple(range((n-1)*k, n*k))]
    return V, F
def rbox(s, b=.06, seg=4, loc=(0, 0, 0), fn=None, cuts=0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=s, verts=bm.verts)
    if cuts: bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True)
    e = [q for q in bm.edges if q.calc_face_angle(0) > .5]; bmesh.ops.bevel(bm, geom=e, offset=b, segments=seg, profile=.5, affect='EDGES')
    if fn:
        for v in bm.verts: v.co = Vector(fn(v.co))
    V = [v.co+Vector(loc) for v in bm.verts]; bm.verts.index_update(); F = [[v.index for v in f.verts] for f in bm.faces]; bm.free(); return V, F
def lock(path, w, t, nrm, ridge=.3, k=14, crease=3):
    """one lock of hair. path: points, w and t: width and thickness along it, nrm: outward direction at each point"""
    n = len(path); V = np.zeros((n, k, 3))
    for i, p in enumerate(path):
        d = (path[min(n-1, i+1)]-path[max(0, i-1)]).normalized(); o = nrm[i]; o = (o-d*o.dot(d)).normalized(); s = d.cross(o); a = i/(n-1); W, H = w(a), t(a)
        for j in range(k): q = 2*pi*j/k; g = 1+ridge*(abs(sin(crease*q+.4))-.5)*(1 if sin(q) > -.2 else .2); V[i, j] = p+s*cos(q)*W+o*sin(q)*H*g
    return V
def hairset(n, L, m, par):
    """L: list of lock vertex grids, joined in one mesh with UVs along each lock"""
    V, F, U, k = [], [], [], 0
    for G in L:
        R, C = G.shape[:2]; V.append(G.reshape(-1, 3)); rnd = random.random()*5
        for i in range(R-1):
            for j in range(C): F.append((k+i*C+j, k+i*C+(j+1) % C, k+(i+1)*C+(j+1) % C, k+(i+1)*C+j)); U += [(rnd+j/C, i/(R-1)), (rnd+(j+1)/C, i/(R-1)), (rnd+(j+1)/C, (i+1)/(R-1)), (rnd+j/C, (i+1)/(R-1))]
        k += R*C
    me = bpy.data.meshes.new(n); me.from_pydata(np.concatenate(V).tolist(), [], F); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); u = me.uv_layers.new(name='UV'); u.data.foreach_set('uv', np.array(U).ravel()); me.materials.append(m); return link(bpy.data.objects.new(n, me), par)
def braid(rx, ry, r, waves, strands=3, n=360, ex=5, amp=1.):
    """a round braid that runs round a square wrist"""
    B = []
    for s in range(strands):
        P = []
        for i in range(n): t = 2*pi*i/n; ph = waves*t+2*pi*s/strands; c, q = sq(np.array(t), ex); o = 1+.0; P.append(((rx+amp*r*.95*sin(2*ph)*.55)*float(c), (ry+amp*r*.95*sin(2*ph)*.55)*float(q), amp*r*1.15*sin(ph)))
        B.append(sweep(P, r, 8, True))
    return B
class Limb:
    """a skin that bends along a soft zone. rest: (rows, cols, 3) with the joint at the origin, hanging down -Z"""
    def __init__(s, o, V, hi, lo, sign, fold=.05): s.o, s.V, s.hi, s.lo, s.g, s.f, s.last = o, V.reshape(-1, 3), hi, lo, sign, fold, None
    def map(s, P, a):
        a = radians(a)*s.g; x, y, z = P.T
        if abs(a) < 1e-3: return P
        w = s.hi-s.lo; q = np.clip((s.hi-z)/w, 0, 1); f = a*q; R = w/a; cy = -R*(1-np.cos(f)); cz = np.where(z > s.hi, z, s.hi-R*np.sin(f)); rest = np.where(z < s.lo, s.lo-z, 0.)
        return np.stack([x, cy+y*np.cos(f)-rest*np.sin(f), cz-y*np.sin(f)-rest*np.cos(f)], -1)
    def bend(s, a):
        if s.last is not None and abs(a-s.last) < .02: return
        s.last = a; P = s.V.copy(); k = abs(a)/90; m = np.clip((s.hi-P[:, 2])/(s.hi-s.lo), -.35, 1.35); m = np.exp(-((m-.5)/.42)**2); inner = np.clip(-P[:, 1]*s.g*2, 0, 1); r = np.maximum(np.hypot(P[:, 0], P[:, 1]), .05); d = k*m*s.f*(np.sin((P[:, 2]-s.hi)*30+P[:, 0]*2.4)*inner*1.1+.5*(1-inner)); P[:, 0] += P[:, 0]/r*d; P[:, 1] += P[:, 1]/r*d*(1-.35*inner); s.o.data.vertices.foreach_set('co', s.map(P, a).ravel()); s.o.data.update()
    def low(s, e, a):
        g = radians(a)*s.g; p = s.map(np.array([[0, 0, -1.5]]), a)[0]; e.rotation_euler = (-g, 0, 0); e.location = Vector(p)-Matrix.Rotation(-g, 3, 'X') @ Vector((0, 0, -1.5))
def even(n, ex):
    """angles that give equal steps along a soft square, so flat sides keep enough points"""
    t = np.linspace(0, 2*pi, 20001); c, q = sq(t, ex); d = np.concatenate([[0], np.cumsum(np.hypot(np.diff(c), np.diff(q)))]); return np.interp(np.arange(n)/n*d[-1], d, t)
def tubeform(z, wx, wy, ex, n=96, fold=None, seed=0., amp=.02, cy=None):
    """rings of a soft square section. z, wx, wy: lists. fold(z, t) adds cloth folds"""
    t = even(n, ex); c, s = sq(t, ex); Z = np.array(z)[:, None]*np.ones(n); X = np.array(wx)[:, None]*c; Y = np.array(wy)[:, None]*s+(np.array(cy)[:, None] if cy is not None else 0); V = np.stack([X, Y, Z], -1)
    d = fnoise(V*np.array([1, 1, 1.9]), 1.7, seed)*amp*1.5+fnoise(V, 4.6, seed+3)*amp*.55
    if fold: d = d+fold(Z, t[None]*np.ones_like(Z))
    r = np.maximum(np.hypot(X, Y), .05); V[..., 0] += X/r*d; V[..., 1] += Y/r*d; return V
def ip(z, *k): return np.interp(-np.array(z), [-a for a, _ in k], [b for _, b in k])
GOLDC = (.36, .2, .06)
class Person:
    """hierarchy: root, hip, tor, J[al er ...] like world.Char, so pose() below is a drop-in"""
    def E(s, n, loc=(0, 0, 0), par=None): return link(bpy.data.objects.new(s.n+n, None), par, loc)
    def __init__(s, name, scale=1.):
        s.n = name; s.k = scale; COL[0] = bpy.data.collections.new('C_'+name); bpy.context.scene.collection.children.link(COL[0]); s.col = COL[0]; s.root = s.E(''); s.root.scale = (.31*scale,)*3; s.hip = s.E('hip', (0, 0, 2), s.root); s.tor = s.E('tor', (0, 0, 0), s.hip); s.head = s.E('head', (0, 0, 2.05), s.tor); s.J = {}; s.L = {}; s.mouth = None; s.sp = random.Random(name).random()*9; s.low = {}
        for d, x in (('l', 1), ('r', -1)):
            s.J['a'+d] = s.E('a'+d, (x*1.44, 0, 1.75), s.tor); s.low['a'+d] = s.E('e'+d, (0, 0, 0), s.J['a'+d]); s.J['l'+d] = s.E('l'+d, (x*.5, 0, 0), s.hip); s.low['l'+d] = s.E('k'+d, (0, 0, 0), s.J['l'+d])
    # ---- body parts
    def torso(s, m, hem=.0, w=1., dep=.5, fold=1., rib=None, res=1):
        z = np.concatenate([np.linspace(-.1, 1.62, 90*res), 1.62+.42*np.sin(np.linspace(0, pi/2, 26))[1:]]); top = np.clip((z-1.62)/.42, 0, 1); sh = np.sqrt(np.clip(1-top**2.2, .0, 1)); wx = w*(ip(-z, (1e-6, 1.0)) if False else 1.)*(1.+.02*np.cos(z*2))*(.42+.58*sh); wy = dep*(1.0+.05*np.sin(z*1.7))*(.62+.38*sh); band = np.exp(-((z-.07)/.11)**4); wx = wx-.02*band+.035*np.exp(-((z-.27)/.1)**2); wy = wy-.02*band+.035*np.exp(-((z-.27)/.1)**2)
        def fo(Z, t):
            side = np.abs(np.cos(t)); g = np.sin(Z*9+np.cos(t)*3.2+np.sin(t*2+Z*2)*1.6); lowm = np.exp(-((Z-.42)/.3)**2); arm = np.exp(-((Z-1.45)/.28)**2)*side; d = .022*fold*g*(lowm+.9*arm)+.012*fold*np.sin(Z*5-t*3)
            return d*(Z > .19)*(Z < 1.8)+(.012*np.sin(t*70)*(Z < .17) if rib is None else 0)
        V = tubeform(z, wx, wy, 5.2, 260*res, fo, 1., .022); s.tv = V; return link(grid('torso', V, m), s.tor)
    def front(s, x, z, off=.0):
        """y of the torso front (-Y side) at x, z"""
        V = s.tv; i = np.argmin(np.abs(V[:, 0, 2]-z)); r = V[i]; f = r[r[:, 1] < 0]; return f[np.argmin(np.abs(f[:, 0]-x)), 1]-off
    def back(s, x, z, off=.0): V = s.tv; i = np.argmin(np.abs(V[:, 0, 2]-z)); r = V[i]; f = r[r[:, 1] > 0]; return f[np.argmin(np.abs(f[:, 0]-x)), 1]+off
    def arm(s, d, m, skin, cuff=1.15, fold=1., rib=True, wide=.0, fn=None, cols=150, rows=130):
        x = 1 if d == 'l' else -1; J = s.J['a'+d]; top = .3; zt = top*np.cos(np.linspace(0, pi/2, 18)); z = np.concatenate([zt, np.linspace(0, -cuff, rows)[1:]]); dome = np.where(z > 0, np.sqrt(np.clip(1-(z/top)**2, .0, 1)), 1.); w0 = .44*(.02+.98*dome); bag = .045*np.exp(-((z+cuff-.3)/.13)**2)+(.035+wide)*np.clip(-z/cuff, 0, 1); band = np.exp(-((z+cuff-.07)/.095)**4)
        def fo(Z, t):
            g = np.sin(Z*17+np.sin(t+.6)*2.2+np.cos(2*t)*.9); d_ = .026*fold*g*(np.exp(-((Z+.72)/.2)**2)*.75+np.exp(-((Z+cuff-.27)/.13)**2)*1.1)+.012*fold*np.sin(Z*6+t*2); return d_*(Z < .05)*(Z > -cuff+.16)+(.01*np.sin(t*46)*(Z < -cuff+.15) if rib else 0)
        V = tubeform(z, w0+bag-.035*band, w0*.98+bag-.035*band, 5., cols, fo, 2.+x, .02)
        if fn: q = around(V)+pi/18; dd = fn(V[..., 2], q % (2*pi)); rr = np.maximum(np.hypot(V[..., 0], V[..., 1]), .05); V[..., 0] += V[..., 0]/rr*dd; V[..., 1] += V[..., 1]/rr*dd
        g = np.clip((V[..., 2]+.55)/.85, 0, 1)**1.3; V[..., 2] -= g*.3*np.clip(V[..., 0]*x+.34, 0, 1); k = np.linspace(1, .72, 6)[1:]; inn = np.repeat(V[-1:], 5, 0)*np.array([1, 1, 1]); inn[..., :2] *= k[:, None, None]; inn[..., 2] += np.linspace(.0, .1, 5)[:, None]; V = np.concatenate([V, inn])
        o = link(grid('sleeve', V, m, caps=(1, 0)), J); s.L['a'+d] = Limb(o, V, -.5, -1.02, 1); hv, hf = rbox((.84, .8, .74), .085, 5, (0, 0, -1.63), cuts=3); h = merge('hand', [(hv, hf)], skin, s.low['a'+d]); return V
    def leg(s, d, m, bm, fold=1., wide=.03, cols=150):
        x = 1 if d == 'l' else -1; J = s.J['l'+d]; z = np.linspace(.12, -1.6, 150); w = .47+wide*np.clip(-z/1.7, 0, 1)**1.4+.02*np.exp(-((z+1.43)/.1)**2); w = np.where(z > 0, w*np.sqrt(np.clip(1-(z/.14)**2, .05, 1)), w); hem = np.exp(-((z+1.54)/.05)**4)
        def fo(Z, t): g = np.sin(Z*15+np.sin(t*1.+x)*2.4+np.cos(2*t)); return (.024*fold*g*(np.exp(-((Z+.95)/.2)**2)*.6+np.exp(-((Z+1.45)/.17)**2)*1.15)+.014*fold*np.sin(Z*4+t*2+x))*(Z > -1.48)
        V = tubeform(z, w-.012*hem, w*.97-.012*hem, 5., cols, fo, 5.+x, .022); k = np.linspace(1, .7, 6)[1:]; inn = np.repeat(V[-1:], 5, 0); inn[..., :2] *= k[:, None, None]; inn[..., 2] += np.linspace(0, .12, 5)[:, None]; V = np.concatenate([V, inn]); o = link(grid('trouser', V, m), J); s.L['l'+d] = Limb(o, V, -.74, -1.2, -1); s.boot(d, bm)
        return V
    def boot(s, d, m):
        k = s.low['l'+d]
        def up(p): x, y, z = p; f = max(0, -y-.1)/.55; z = z-.15*f**2.*min(1, max(0, (z+.16)/.3)); x = x*(1-.09*max(0, f-.35)); return (x+.004*sin(y*30+z*9), y-.02*sin(x*5), z)
        B = [rbox((.98, 1.2, .46), .17, 7, (0, -.12, -1.68), up, 5), rbox((.9, .9, .3), .1, 5, (0, .0, -1.5), None, 3)]; sole = [rbox((1.0, 1.2, .1), .03, 3, (0, -.1, -1.92))]
        for i in range(9):
            for x in (-1, 1): sole.append(rbox((.14, .085, .055), .012, 1, (x*.45, -.62+i*.13, -1.975)))
        for i in range(6): sole += [rbox((.1, .12, .055), .012, 1, (-.36+i*.145, y, -1.975)) for y in (-.655, .455)]
        merge('boot', B, m, k); merge('sole', sole, surface('rubber', (.022, .02, .019), .72, 0, 0, .4, (.16, .14, .12), .7, 0, 0, 0, 120., .008), k)
    def skull(s, skin):
        n, c = 60, 80; b = np.linspace(.001, pi-.001, n); t = np.linspace(0, 2*pi, c, endpoint=False); cx, sy = sq(t, 2.9); r = np.sin(b)**.62; V = np.stack([.6*r[:, None]*cx, .585*r[:, None]*sy, .62+.62*(np.sign(np.cos(b))*np.abs(np.cos(b))**.8)[:, None]*np.ones(c)], -1); tp = 1-.2*np.clip((V[..., 2]-.72)/.5, 0, 1)**1.5; V[..., 0] *= tp; V[..., 1] *= tp; o = link(grid('skull', V, skin, caps=(1, 1)), s.head); merge('neck', [sweep([(0, .02, -.25), (0, .02, .15)], .32, 24)], skin, s.head)
        for x in (-1, 1): merge('ear', [rbox((.09, .2, .26), .045, 4, (x*.61, .03, .56), cuts=2)], skin, s.head)
    def hood(s, m, thread=None):
        n, k = 110, 34; V = np.zeros((n, k, 3))
        for i in range(n):
            a = 2*pi*i/n; bk = (1+sin(a))/2; fr = max(0, -sin(a)); cx = cos(a)*(.60+.07*bk); cy = sin(a)*(.40 if sin(a) < 0 else .47)+.05; r = .115+.17*bk**1.7; zc = 1.99+.05*bk-.16*fr**6; o = Vector((cos(a), sin(a)*1.05, 0)).normalized()
            for j in range(k):
                b = 2*pi*j/k; q = r*(1+.10*sin(a*7+b*2)*bk+.05*sin(a*13+b)); rr = cos(b); u = sin(b); hang = -.34*bk**2.5*max(0, rr)**1.2*(1-.35*u); V[i, j] = Vector((cx, cy, zc))+o*q*rr*(1+.25*bk)+Vector((0, 0, u*q*(1.05 if u > 0 else 1.0)+hang))
        W = np.concatenate([V, V[:1]]); W += (fnoise(W, 3.1, 4)*.03)[..., None]*np.array([.6, .6, 1]); W[-1] = W[0]; o = link(grid('hood', W, m), s.tor)
        if thread: j = 9; stitches('hs', [W[i, j]*1.0+np.array([0, 0, .006]) for i in range(0, n+1)], thread, s.tor); stitches('hs2', [Vector((0, s.back(0, 1.5)+.0, 0))], thread, s.tor)
        return W
    def zipper(s, z0=.02, z1=1.72, m=None):
        S = m or steel(); T = []; tape = surface('tape', (.02, .02, .021), .9, 60); P = []
        for i in range(int((z1-z0)/.027)): z = z0+i*.027; y = s.front(0, z); T.append(rbox((.05, .028, .014), .004, 1, ((-1)**i*.012, y-.018, z)))
        merge('teeth', T, S, s.tor); Z = np.linspace(z0, z1, 40); merge('tape', [sweep([(0, s.front(0, z)-.004, z) for z in Z], .045, 6, False, .3)], tape, s.tor); y = s.front(0, z1)-.05; merge('pull', [rbox((.1, .05, .11), .018, 3, (0, y, z1)), rbox((.055, .02, .15), .012, 2, (0, y-.035, z1-.1)), sweep([(cos(a)*.03, y-.04, z1-.02+sin(a)*.03) for a in np.linspace(0, 2*pi, 14)], .01, 6)], S, s.tor)
    def patch(s, pts, m, thread, par, yf, puff=.03, sgn=-1, rows=1):
        """raised cloth panel on the front. pts: outline (x, z). yf(x, z): surface"""
        c = Vector((sum(p[0] for p in pts)/len(pts), sum(p[1] for p in pts)/len(pts))); O = []
        for a, b in zip(pts, pts[1:]+pts[:1]): O += [(a[0]+(b[0]-a[0])*i/8, a[1]+(b[1]-a[1])*i/8) for i in range(8)]
        R = []; 
        for sc, h in ((1.015, -.01), (1.02, puff*.6), (.99, puff), (.9, puff*1.05), (.6, puff*1.2), (.02, puff*1.2)): R.append([(c.x+(x-c.x)*sc, yf(c.x+(x-c.x)*sc, c.y+(z-c.y)*sc)+sgn*h, c.y+(z-c.y)*sc) for x, z in O])
        o = link(grid('patch', np.array(R), m, caps=(0, 1)), par)
        for q in range(rows): sc = .93-.06*q; stitches('ps', [(c.x+(x-c.x)*sc, yf(c.x+(x-c.x)*sc, c.y+(z-c.y)*sc)+sgn*(puff*1.05+.006), c.y+(z-c.y)*sc) for x, z in O+O[:1]], thread, par)
        return o
    def cargo(s, d, m, th):
        x = 1 if d == 'l' else -1; J = s.J['l'+d]; V = s.L['l'+d].V.reshape(-1, 150, 3); f = x*.51; B = [rbox((.1, .56, .56), .035, 4, (f, -.02, -.66), cuts=2)]; F = [rbox((.12, .6, .17), .03, 3, (f+x*.02, -.02, -.41), cuts=1)]; merge('cargo', B, m, J); merge('flap', F, m, J); X = f+x*.055
        stitches('cs', [(X, -.27, -.5), (X, -.27, -.91), (X, .23, -.91), (X, .23, -.5)], th, J); stitches('cf', [(X+x*.03, -.29, -.35), (X+x*.03, -.29, -.47), (X+x*.03, .25, -.47), (X+x*.03, .25, -.35)], th, J); merge('stud', [sweep([(X+x*.025, -.02, -.44), (X+x*.045, -.02, -.44)], .03, 12)], steel(), J)
    def hemstitch(s, th, z=-1.45):
        for d in 'lr':
            V = s.L['l'+d].V.reshape(-1, 150, 3); i = np.argmin(np.abs(V[:145, 0, 2]-z)); r = V[i]; r = np.concatenate([r, r[:1]]); stitches('hem', r*np.array([1.012, 1.012, 1]), th, s.low['l'+d])
    def sleevestitch(s, th, z=-.36):
        for d in 'lr':
            L = s.L['a'+d]; V = L.V.reshape(-1, 150, 3)
            for q in (z, z-.055): i = np.argmin(np.abs(V[18:140, 0, 2]-q))+18; r = np.concatenate([V[i], V[i][:1]]); stitches('ss', r*np.array([1.013, 1.013, 1]), th, s.J['a'+d])
    def thread(s, z=-1.24):
        m = surface('rakhi', (.52, .012, .014), .9, 150, .5, .3, (.8, .08, .07), 0, .8, 0, 0, 220., .012)
        for i, q in enumerate((z, z-.135)): o = merge('thread', braid(.455, .44, .036, 21+i, 3), m, s.low['al'], (0, 0, q)); o.rotation_euler = (radians(2-3*i), radians(1.5), i*.2)
    # ---- posing: same poses as the rough
    def pose(s, p, t, talk=0., walk=None):
        import world; J = s.J; b = sin(t*1.7+s.sp); r = lambda o, x, y, z: setattr(o, 'rotation_euler', (radians(x), radians(y), radians(z))); q = dict(p)
        if walk is not None:
            w = walk/(.42*s.k)*pi/2; run = p.get('run', 0); A = 30+18*run; sw = sin(w); q['ll'] = (A*sw, 0, 6+(30+46*run)*max(0, cos(w))); q['lr'] = (-A*sw, 0, 6+(30+46*run)*max(0, -cos(w))); q['up'] = None
            if not p.get('keep'): q['al'] = (-A*.8*sw, 4, 14+60*run); q['ar'] = (A*.8*sw, 4, 14+60*run); q['t'] = (4+12*run, 5*sw, 0)
        for d, x in (('l', 1), ('r', -1)):
            f, o, e = q['a'+d]; r(J['a'+d], -f-b*.8, -x*o, 0); s.L['a'+d].bend(e); s.L['a'+d].low(s.low['a'+d], e); f, o, e = q['l'+d]; r(J['l'+d], -f, -x*o, 0); s.L['l'+d].bend(e); s.L['l'+d].low(s.low['l'+d], e)
        if getattr(s, 'sk', None): s.sk(q['ll'][0], q['lr'][0])
        if getattr(s, 'face', None): s.face.at(p.get('face', 'calm'), t, talk, p.get('look', (0, 0)))
        a, c, d = q['t']; r(s.tor, a+b*.7, d, c); a, c, d = q['h']; n = talk*(3.5*sin(t*9)+2*sin(t*5.3)); r(s.head, a+n, d, c+b*1.5)
        f = lambda g: cos(radians(g[0]))*1.+max(cos(radians(g[0]-g[2]))*1., .5); s.hip.location.z = max(f(q['ll']), f(q['lr'])) if q['up'] is None else q['up']/.31; r(s.hip, q.get('pitch', 0), q.get('roll', 0), 0)
# ------------------------------------------------------------ hair styles
def onhead(a, b, R=.70, c=(0, .03, .66), sc=(1.0, .97, 1.0)): return Vector((cos(a)*sin(b)*R*sc[0]+c[0], sin(a)*sin(b)*R*sc[1]+c[1], cos(b)*R*sc[2]+c[2]))
def messy(s, m, seed=3, k=1., low=1.0):
    """Veil: long curved locks from the crown in layers. Tips hook outward, the fringe falls over the eyes"""
    r = random.Random(seed); random.seed(seed); L = []; c0 = Vector((0, .03, .66))
    for b0, b1, R, w0, n, lift in ((.75, 2.0, .69, .15, 30, .05), (.45, 1.72, .72, .15, 30, .10), (.2, 1.38, .75, .145, 26, .15), (.06, 1.02, .775, .135, 18, .2), (.0, .66, .79, .115, 11, .24)):
        for i in range(int(n*k)):
            a = 2*pi*(i+r.uniform(-.35, .35))/int(n*k)+b0*2; fr = max(0, -sin(a))**1.5; fz = getattr(s, 'fringe', 9); e = b1+r.uniform(-.16, .16)+(.06*fr if b1 > 1.6 else .24*fr if b1 > 1.3 else .1*fr)*low; sw = r.choice((-1, 1, 1))*r.uniform(.15, .55)*(1-.5*fr); e = min(e, fz+r.uniform(-.1, .1)) if fr > .22 else e; e += .34*max(0, sin(a))**1.2*(b1 > 1.3); hook = r.uniform(.12, .3)*(1-.6*fr)*(.45 if b1 < 1.1 else 1); e += .3*(b1 < 1.1); P, Nn = [], []; ph = r.uniform(0, 6)
            for j in range(20):
                u = j/19; p = onhead(a+sw*u**1.6+.05*sin(u*5+ph), b0+(e-b0)*u, R+lift*.55*sin(min(1, u*1.25)*pi)); o = (p-c0).normalized(); f = max(0, u-.6)/.4; P.append(p+o*hook*f**1.7+Vector((0, 0, hook*.9*f**2.4))); Nn.append(o)
            W = w0*r.uniform(.75, 1.2); L.append(lock(P, lambda u, W=W: W*(.5+.5*sin(min(1, u*2.2)*pi*.5))*max(0, 1-u**2.6)**.8+.002, lambda u: .07*(1-u**2)+.003, Nn, .22, 16, 2))
    for i in range(26):
        a = pi/2+(i/25-.5)*2.7; P, Nn = [], []; e = 2.62+r.uniform(-.1, .1)
        for j in range(12): u = j/11; p = onhead(a+.12*sin(i)*u, 1.35+(e-1.35)*u, .70-.05*u); P.append(p); Nn.append((p-c0).normalized())
        L.append(lock(P, lambda u: .1*(1-u**3)**.8+.003, lambda u: .05*(1-u*u)+.003, Nn, .22, 12, 2))
    V = [onhead(2*pi*j/24, .001+i/14*(1.05 if getattr(s, 'fringe', 9) < 2 and -sin(2*pi*j/24) > .3 else 2.0), .66) for i in range(15) for j in range(24)]; L.append(np.array([tuple(p) for p in V]).reshape(15, 24, 3)); return hairset('hair', L, m, s.head)
def bob(s, m):
    random.seed(5); r = random.Random(5); L = []; c0 = Vector((0, .03, .66))
    for ly, (k, R, zend) in enumerate(((66, .735, .0), (58, .705, .03))):
        for i in range(k):
            a = 2*pi*(i+.5*ly)/k; fr = -sin(a) > .62; P, Nn = [], []; ze = (.55+.03*r.random()) if fr else zend-.03*r.random()
            for j in range(18):
                u = j/17; b = .04+u*1.5; p = onhead(a, min(b, 1.5), R)
                if u > .45: v = (u-.45)/.55; q = onhead(a, 1.42, R); zt = q.z+(.0); p = Vector((q.x*(1+.10*sin(v*pi*.75)), q.y*(1+.09*sin(v*pi*.75)), q.z+.0)); base = onhead(a, .04+.45*1.5, R); p = base.lerp(p, min(1, v*2.2)**.8) if v < .45 else p; p.z = base.z+(ze-base.z)*v**1.05; cl = max(0, v-.82)/.18; p.x *= 1-.09*cl; p.y *= 1-.09*cl
                P.append(p); Nn.append((p-Vector((0, .03, p.z*.6+.26))).normalized())
            W = 2*pi*R/k*.78; L.append(lock(P, lambda u, W=W: W*min(1, .12+u*2.4)*(1-.35*max(0, u-.93)/.07), lambda u: .03*(1-.4*u)+.006, Nn, .35, 12))
    V = [onhead(2*pi*j/24, .001+i/14*1.6, .66) for i in range(15) for j in range(24)]; L.append(np.array([tuple(p) for p in V]).reshape(15, 24, 3)); return hairset('hair', L, m, s.head)
def sunflower(s, loc, rot, k=1.):
    e = s.E('clip', loc, s.head); e.rotation_euler = rot; e.scale = (k,)*3; pm = surface('petal', (.86, .46, .012), .55, 0, 0, .3, (1, .75, .2), 0, .2, 0, 0, 120., .006, .1); B = []
    for ring, (n, L, z) in enumerate(((13, .145, 0), (13, .12, -.012))):
        for i in range(n): a = 2*pi*(i+.5*ring)/n; P = [Vector((cos(a)*(.05+L*u), z-.012*sin(u*pi)-.01*ring, sin(a)*(.05+L*u))) for u in np.linspace(0, 1, 8)]; G = lock(P, lambda u: .03*sin(min(1, u*1.15+.12)*pi)**.7+.002, lambda u: .007, [Vector((0, -1, 0))]*8, .5, 8, 1); f = [(i_*8+j, i_*8+(j+1) % 8, i_*8+8+(j+1) % 8, i_*8+8+j) for i_ in range(7) for j in range(8)]; B.append((G.reshape(-1, 3), f))
    merge('petals', B, pm, e); D = []
    for i in range(70): q = i*2.39996; rr = .062*math.sqrt(i/70); D.append(rbox((.014, .02, .014), .004, 1, (cos(q)*rr, -.022-.012*(1-(rr/.062)**2), sin(q)*rr)))
    merge('seeds', D, surface('seeds', (.045, .018, .008), .8, 0, 0, .4, (.2, .1, .03), 0), e)
# ------------------------------------------------------------ cast
def veil():
    s = Person('Veil'); cl = surface('hoodie', (.02, .02, .022), .86, 95, .55, .5, (.085, .08, .075), .32, .5); tr = surface('trousers', (.02, .0195, .0205), .9, 120, .5, .6, (.1, .09, .078), .4, .3); th = surface('goldthread', GOLDC, .6, 0, 0, 0, None, 0, .4, 0, 0, 200., .006); sk = skinm('skinVeil', (.5, .285, .18)); bt = surface('boots', (.024, .021, .02), .55, 0, 0, .7, (.12, .1, .085), .55, 0, 0, 0, 70., .012)
    s.torso(cl); s.zipper(); s.hood(cl, th)
    for x in (-1, 1): s.patch([(x*.1, .3), (x*.1, .84), (x*.42, .84), (x*.74, .5), (x*.74, .3)], cl, th, s.tor, s.front, .03)
    for d in 'lr': s.arm(d, cl, sk); s.leg(d, tr, bt); s.cargo(d, tr, th)
    s.sleevestitch(th); s.hemstitch(th); s.thread(); s.skull(sk); messy(s, hairm('hairVeil', (.017, .0135, .013), (.05, .032, .022)))
    for x in (-1, 1): merge('cord', [sweep([(x*.2, s.front(.2, 1.8)-.05, 1.86), (x*.215, s.front(.2, 1.7)-.045, 1.7), (x*.235+.01*x, s.front(.2, 1.5)-.03, 1.5), (x*.22, s.front(.2, 1.36)-.03, 1.36)], .016, 8)], surface('cord', (.03, .03, .032), .85, 200, .5), s.tor); merge('aglet', [bar((x*.22, s.front(.2, 1.36)-.03, 1.37), (x*.218, s.front(.2, 1.3)-.03, 1.28), .02)], steel(), s.tor)
    return s

def around(V):
    """0..2pi by real distance round each ring"""
    d = np.linalg.norm(np.roll(V, -1, 1)-V, axis=2); c = np.cumsum(d, 1)-d; return c/d.sum(1, keepdims=True)*2*pi
def knit(Z, t, f=1.):
    """cable knit: three plaited columns, ribs between"""
    u = t/(2*pi)*18; c = np.floor(u); v = u-c-.5; cab = (c % 3 == 0); w = np.sin(Z*17); a = np.abs(v-.2*w); b = np.abs(v+.2*w); front = np.cos(Z*17) > 0
    k = np.where(front, np.maximum(np.exp(-(a/.13)**2), .7*np.exp(-(b/.13)**2)), np.maximum(.7*np.exp(-(a/.13)**2), np.exp(-(b/.13)**2))); rib = .45*np.abs(np.sin(v*pi*3))+.12*np.sin(Z*95); return f*(.05*np.where(cab, k, rib*.55)-.012)
def pack(s, m, lea, br, th):
    y = .74; B = [rbox((1.12, .42, 1.12), .11, 6, (0, y, 1.0), lambda p: (p.x*(1-.05*p.z), p.y*(1+.12*(p.z < 0)*-p.z), p.z), 4), rbox((.8, .14, .5), .05, 4, (0, y+.25, .78), cuts=2)]; merge('pack', B, m, s.tor); merge('packflap', [rbox((1.14, .47, .42), .1, 5, (0, y+.02, 1.42), cuts=3)], m, s.tor)
    for x in (-1, 1): merge('packside', [rbox((.14, .3, .42), .05, 4, (x*.6, y, .74), cuts=1)], m, s.tor)
    merge('straps', [rbox((.09, .03, .46), .012, 2, (x*.3, y+.3, 1.18)) for x in (-1, 1)], lea, s.tor); merge('buckles', [sweep([(x*.3+px*.085, y+.325, 1.06+pz*.075) for px, pz in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .014, 6, True) for x in (-1, 1)], br, s.tor)
    stitches('pst', [(-.5, y+.265, 1.26), (.5, y+.265, 1.26)], th, s.tor); stitches('pst2', [(-.36, y+.325, .58), (.36, y+.325, .58), (.36, y+.325, .97), (-.36, y+.325, .97), (-.36, y+.325, .58)], th, s.tor)
    merge('loop', [sweep([(cos(a)*.17, y+.02, 1.6+sin(a)*.2) for a in np.linspace(0, pi, 18)], .035, 8)], lea, s.tor)
    for x in (-1, 1):
        P = [Vector(q) for q in over(s, x*.52, .045, 1.6)[::-1]]+[ Vector((x*.6, s.front(.6, 1.4)-.05, 1.4)), Vector((x*.68, s.front(.68, 1.0)-.05, 1.0)), Vector((x*.8, s.front(.8, .72)-.02, .75)), Vector((x*.98, s.front(.95, .6)-.03, .6)), Vector((x*1.05, 0, .55)), Vector((x*.98, .5, .52)), Vector((x*.55, .6, .55))]; D = np.concatenate([[0], np.cumsum([(b-a).length for a, b in zip(P, P[1:])])]); D = D/D[-1]; Q = [Vector([np.interp(u, D, [p[k] for p in P]) for k in range(3)]) for u in np.linspace(0, 1, 60)]; Q = [sum((Q[max(0, min(59, i+j))] for j in range(-3, 4)), Vector())/7 for i in range(60)]
        V = []; F = []
        for i, p in enumerate(Q):
            d = (Q[min(59, i+1)]-Q[max(0, i-1)]).normalized(); w = Vector((1, 0, 0)); w = (w-d*w.dot(d)).normalized(); o = d.cross(w); V += [p+w*a+o*b for a, b in ((-.1, -.02), (.1, -.02), (.11, 0), (.1, .02), (-.1, .02), (-.11, 0))]
        F = [(i*6+j, i*6+(j+1) % 6, i*6+6+(j+1) % 6, i*6+6+j) for i in range(59) for j in range(6)]; merge('strap', [(V, F)], m, s.tor); y1 = s.front(.6, 1.4)-.09; merge('sb', [sweep([(x*.6+a*.1, y1, 1.4+b*.065) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .016, 6, True)], br, s.tor)
def mira():
    s = Person('Mira', .86); kn = surface('knitY', (.68, .33, .022), .88, 130, .35, .1, (.9, .55, .1), .12, .5, 0, 0, 220., .008); tr = surface('trouM', (.03, .029, .031), .92, 110, .5, .4, (.11, .1, .09), .4, .4); sk = skinm('skinMira', (.55, .32, .205)); bt = surface('bootM', (.026, .022, .02), .6, 0, 0, .6, (.13, .1, .08), .5, 0, 0, 0, 70., .012); nv = surface('navy', (.02, .027, .055), .8, 90, .45, .6, (.1, .1, .12), .4, .2); le = surface('leather', (.1, .042, .018), .5, 0, 0, .6, (.3, .16, .08), .2, 0, 0, 0, 60., .01); br = surface('brass', (.62, .38, .12), .38, 0, 0, .3, (.9, .65, .3), 0, 0, 0, 1., 80., .003); th = surface('goldthread', GOLDC, .6, 0, 0, 0, None, 0, .4, 0, 0, 200., .006)
    z0 = lambda Z: 1.*(Z > .26)*(Z < 1.85); s.torso(kn, fold=.35, res=2); V = s.tv; t = around(V); t = t-t[:, [np.argmin(V[40, :, 1]+np.abs(V[40, :, 0]))]]+pi/18; t = t % (2*pi); Z = V[..., 2]; d = knit(Z, t)*z0(Z)+.03*np.abs(np.sin(t*27))*(Z <= .26); r = np.maximum(np.hypot(V[..., 0], V[..., 1]), .05); V[..., 0] += V[..., 0]/r*d; V[..., 1] += V[..., 1]/r*d; bpy.data.objects[[o.name for o in s.col.objects if o.name.startswith('torso')][0]].data.vertices.foreach_set('co', V.ravel())
    for d in 'lr': s.arm(d, kn, sk, fold=.4, fn=lambda Z, t: knit(Z, t, .85)*(Z < .0)*(Z > -.93)+.03*np.abs(np.sin(t*18))*(Z < -.93), cols=280, rows=230, wide=.03); s.leg(d, tr, bt, wide=.07)
    s.hemstitch(th); R0 = [Vector((cos(a)*.44, sin(a)*.42+.02, 2.09)) for a in np.linspace(0, 2*pi, 120, endpoint=False)]; C = np.zeros((40, 160, 3))
    for i in range(40):
        q = 2*pi*i/39
        for j in range(160): a = 2*pi*j/160; rr = .43+.075*cos(q)+.016*abs(sin(a*30)); C[i, j] = (cos(a)*rr, sin(a)*rr*.95+.02, 2.11+.17*sin(q))
    link(grid('collar', C, kn), s.tor); s.skull(sk); bob(s, hairm('hairMira', (.014, .011, .011), (.03, .022, .018))); s.face = Face(s, sk, hairm('hairMira', (.014, .011, .011), (.03, .022, .018))); [setattr(o[0], 'hide_render', k not in 'mtnq') for k, o in s.face.o.items()]; sunflower(s, (-.5, -.56, .98), (radians(-12), 0, radians(-40)), 1.25); pack(s, nv, le, br, th); return s

# ------------------------------------------------------------ faces: modelled, not painted
MOOD = dict(calm=(0, 0, .13, .0, .25, 0), smile=(.02, .01, .1, .0, .8, .25), laugh=(.05, .03, .92, .0, 1., .6), worry=(.075, -.03, .02, .0, -.55, .16), shock=(.10, .09, -.28, .0, -.1, .5), cry=(.09, -.045, .9, .0, -.9, .4), firm=(-.03, .0, .12, .0, -.1, 0), sleep=(0, 0, 1., 0, .1, 0))
class Face:
    """inner brow lift, outer brow lift, lid closed, -, mouth corners, mouth open"""
    def __init__(s, P, skin, brow, iris=(.09, .035, .014), thick=1., lash=0., beard=False):
        s.P = P; h = P.head; s.key = None; s.b, s.lash = thick, lash; s.beard = beard; W = surface('eyewhite', (.82, .8, .77), .22, 0, 0, 0, None, 0, 0, 0, 0, 200., .001); K = surface('pupil', (.006, .005, .005), .12, 0, 0, 0, None, 0, 0, 0, 0, 200., .001); I = surface('iris%s' % P.n, iris, .16, 0, 0, 0, None, 0, 0, 0, 0, 60., .003); HL = glow('eyelight', (1, 1, 1), 1.2); MU = surface('mouthin', (.09, .008, .009), .45, 0, 0, 0, None, 0, 0); TE = surface('teeth', (.8, .77, .7), .25, 0, 0, 0, None, 0, 0); TG = surface('tongue', (.5, .09, .08), .35, 0, 0, 0, None, 0, 0); s.o = {}
        def mk(n, r, c, m, cu=False): s.o[n] = (link(grid(n, np.zeros((r, c, 3)), m, cu), h), r, c)
        for x in 'lr': mk('w'+x, 9, 25, W); mk('i'+x, 7, 28, I, True); mk('p'+x, 5, 24, K, True); mk('g'+x, 3, 12, HL, True); mk('u'+x, 14, 10, K, True); mk('b'+x, 16, 12, brow, True); mk('k'+x, 7, 25, skin)
        mk('m', 7, 29, MU); mk('t', 4, 25, TE); mk('n', 4, 21, TG); mk('q', 29, 8, K, True)
    def y(s, x, z):
        q = np.clip(np.abs((z-.62)/.62), 0, .999); r = np.sin(np.arccos(q**1.25))**.62; X = np.clip(np.abs(x)/(.6*r), 0, .995); tp = 1-.2*np.clip((z-.72)/.5, 0, 1)**1.5; return -.585*r*(1-X**2.9)**(1/2.9)*tp
    def put(s, n, x, z, off): o, r, c = s.o[n]; V = np.stack([x, s.y(x, z)-off, z], -1); o.data.vertices.foreach_set('co', V.reshape(-1).astype('f4')); o.data.update()
    def at(s, mood, t, talk=0., look=(0, 0)):
        m = MOOD[mood] if isinstance(mood, str) else mood; sp = s.P.sp; bl = (t*.27+sp) % 1.; blink = max(0, 1-abs(bl-.5)/.018); lid = max(m[2], blink) if m[2] < .8 else m[2]; dart = int(t*1.3+sp)*12.9898; gx = look[0]+.012*sin(dart); gy = look[1]+.006*sin(dart*2.1); op = m[5]*.115; crn = m[4]*.045
        if talk: op = .02+.085*abs(sin(t*12.3+sp))*(.55+.45*sin(t*7.1))*talk+m[5]*.05
        k = tuple(round(v, 3) for v in (m[0], m[1], lid, gx, gy, op, crn))
        if k == s.key: return
        s.key = k; ez, ex, rw, rh = .585, .235, .125, .125
        for d, sd in (('l', 1), ('r', -1)):
            u = np.linspace(-1, 1, 25); arc = np.sqrt(np.clip(1-np.abs(u)**2.6, 0, 1)); c = min(1., max(-.3, lid)); top = ez+rh*arc*(1-c*1.0)-(rh*.38*arc if c > .5 else 0)*c; bot = ez-rh*.92*arc+(rh*.52*arc)*(c if c > 0 else 0); top = np.maximum(top, bot+.001); X = sd*(ex+rw*u); f = np.linspace(0, 1, 9)[:, None]; s.put('w'+d, np.repeat(X[None], 9, 0), bot+(top-bot)*f, .006)
            lo = lambda x: np.interp((x*sd-ex)/rw, u, bot); hi = lambda x: np.interp((x*sd-ex)/rw, u, top); a = np.linspace(0, 2*pi, 28, endpoint=False); cx, cz = sd*(ex-.022)+gx, ez-.004+gy
            def disc(n, r0, off, k, dx=0, dz=0): a = np.linspace(0, 2*pi, k, endpoint=False); rr = np.linspace(.001, 1, s.o[n][1])[:, None]*r0; x = cx+dx+rr*np.cos(a); z = cz+dz+rr*1.12*np.sin(a); x = np.clip(x, sd*ex-rw*.97, sd*ex+rw*.97); s.put(n, x, np.clip(z, lo(x)+.001, hi(x)-.001), off)
            disc('i'+d, .083, .010, 28); disc('p'+d, .05, .013, 24); disc('g'+d, .02 if c < .7 else .0004, .016, 12, .03, .036)
            u2 = np.linspace(-1.06, 1.1, 14); ph = np.linspace(0, 2*pi, 10, endpoint=False); lx = sd*(ex+rw*u2); lz = np.interp(u2, u, top); lz = lz+(.035+.04*s.lash)*np.clip(u2-.6, 0, 1)**1.3; th = (.006+.010*np.sin(np.linspace(.05, pi-.4, 14)))*(1+.5*s.lash); s.put('u'+d, lx[:, None]+0*ph[None], lz[:, None]+th[:, None]*np.sin(ph), .012+.010*np.cos(ph)[None])
            ku = np.linspace(-1.1, 1.1, 25); r = np.linspace(0, 1, 7)[:, None]; base = np.interp(ku, u, top); s.put('k'+d, np.repeat((sd*(ex+rw*ku))[None], 7, 0), base+.055*np.sqrt(np.clip(1-(ku/1.1)**2, 0, 1))*r, .003+.012*np.sin(r*pi))
            v = np.linspace(-1, 1, 16); bz = ez+.185+.03*(1-v**2)+m[0]*(1-v)/2+m[1]*(1+v)/2-.012*v; ph = np.linspace(0, 2*pi, 12, endpoint=False); bw = .028*s.b*(1-.75*np.clip(v, 0, 1)**2)*(1-.5*np.clip(-v-.75, 0, 1)*4*.5); s.put('b'+d, (sd*(ex+.01+.15*v))[:, None]+0*ph[None], bz[:, None]+bw[:, None]*np.sin(ph)*(1+.12*np.sin(v*31))[:, None], .010+.020*np.cos(ph)[None])
        mz = .285; mw = .125+.02*max(0, m[4])-.35*op*(m[4] < .2); u = np.linspace(-1, 1, 29); mid = mz+crn*(u**2-.35); arc = np.sqrt(np.clip(1-np.abs(u)**2.4, 0, 1)); tp = mid+op*.45*arc; bt = mid-op*.75*arc; f = np.linspace(0, 1, 7)[:, None]; s.put('m', np.repeat((mw*u)[None], 7, 0), bt+(tp-bt)*f, .007 if op > .006 else -.02)
        ut = np.linspace(-.8, .8, 25); T = np.interp(ut, u, tp); B = np.interp(ut, u, bt); h = np.minimum(.032, (T-B)*.45); s.put('t', np.repeat((mw*ut)[None], 4, 0), T-h+h*np.linspace(0, .94, 4)[:, None], .011 if op > .015 else -.03); un = np.linspace(-.55, .55, 21); B = np.interp(un, u, bt); h = (np.interp(un, u, tp)-B)*.34*np.sqrt(np.clip(1-(un/.55)**2, 0, 1)); s.put('n', np.repeat((mw*un)[None], 4, 0), B+.004+h*np.linspace(0, 1, 4)[:, None], .011 if op > .03 else -.03)
        ph = np.linspace(0, 2*pi, 8, endpoint=False); lw = .008*np.sqrt(np.clip(1.08-u**2, 0, 1)); s.put('q', (mw*1.04*u)[:, None]+0*ph[None], tp[:, None]+lw[:, None]*np.sin(ph), .009+.006*np.cos(ph)[None])
# ------------------------------------------------------------ work clothes
def ringband(s, V, z, h, m, par, out=.012, n=6, shift=None):
    """flat reflective tape that follows the cloth"""
    zs = V[:, :, 2].mean(1); I = [np.argmin(np.abs(zs-(z+h*(k/(n-1)-.5)))) for k in range(n)]; R0 = V[I].copy(); r = np.maximum(np.hypot(R0[..., 0], R0[..., 1]), .05); o = np.array([-.01]+[out]*(n-2)+[-.01])[:, None]; R0[..., 0] += R0[..., 0]/r*o; R0[..., 1] += R0[..., 1]/r*o; return link(grid('tape', R0, m), par)
def tapes(s, z, m, y=None):
    G = surface('reflect', (.55, .56, .56), .3, 170, .3, .3, (.75, .75, .75), .2, 0, 0, .25, 200., .004); Y = surface('hiviz', (.72, .62, .03), .5, 120, .3, .2, None, .25, .2); return G, Y
def leftbreast(s, x, z): return s.front(x, z)
def radio(s, x=.52, z=1.42):
    P = surface('plastic', (.018, .018, .02), .42, 0, 0, .7, (.12, .12, .12), .1, 0, 0, 0, 200., .004); y = s.front(x, z)-.1; merge('radio', [rbox((.24, .13, .42), .03, 3, (x, y, z)), rbox((.17, .02, .12), .008, 2, (x, y-.07, z+.1)), bar((x+.07, y, z+.2), (x+.07, y, z+.62), .02, .02, 10), sweep([(x-.06, y, z+.2), (x-.06, y, z+.27)], .03, 10)]+[rbox((.04, .02, .025), .006, 1, (x-.055+.055*i, y-.07, z-.03-.045*j)) for i in range(3) for j in range(3)], P, s.tor); merge('rscreen', [rbox((.13, .01, .07), .004, 1, (x, y-.081, z+.1))], glow('screen', (.25, .7, .9), 1.6), s.tor); merge('led', [rbox((.02, .02, .02), .006, 1, (x+.0, y, z+.225))], glow('ledr', (1, .1, .04), 6), s.tor)
def ribbonstrap(s, pts, w, m, par, th=.02, n=90):
    D = np.concatenate([[0], np.cumsum([math.dist(a, b) for a, b in zip(pts, pts[1:])])]); D = D/D[-1]; Q = np.array([[np.interp(u, D, [p[k] for p in pts]) for k in range(3)] for u in np.linspace(0, 1, n)]); Q = np.array([Q[max(0, i-2):i+3].mean(0) for i in range(n)]); V = []; c = Vector((0, 0, 0))
    for i in range(n):
        p = Vector(Q[i]); d = (Vector(Q[min(n-1, i+1)])-Vector(Q[max(0, i-1)])).normalized(); o = Vector((p.x*.25, p.y, 0 if abs(p.z) < 1.85 else .6)); o = (o-d*o.dot(d)).normalized(); a = d.cross(o); V += [p+a*w*q+o*th*b for q, b in ((-1, -.6), (1, -.6), (1.05, .3), (.9, 1), (-.9, 1), (-1.05, .3))]
    F = [(i*6+j, i*6+(j+1) % 6, i*6+6+(j+1) % 6, i*6+6+j) for i in range(n-1) for j in range(6)]; return merge('strap', [(V, F)], m, par)
def around_torso(s, z, off=.03, n=80):
    V = s.tv; i = np.argmin(np.abs(V[:, 0, 2]-z)); r = V[i][::max(1, V.shape[1]//n)]; k = 1+off/np.maximum(np.hypot(r[:, 0], r[:, 1]), .1); return [(a*q, b*q, z) for (a, b, _), q in zip(r, k)]
def beltring(s, z, m, par, h=.075, th=.045):
    P = around_torso(s, z, .0); n = len(P); R0 = np.array([[(x*(1+o/max(.3, hypot(x, y))), y*(1+o/max(.3, hypot(x, y))), z+dz) for x, y, _ in P] for o, dz in ((-.01, -h), (th, -h*.95), (th*1.1, 0), (th, h*.95), (-.01, h))]); return link(grid('belt', R0, m), par)
def buckle(s, x, y, z, w, h, m, par, r=.018): merge('buckle', [sweep([(x+a*w, y, z+b*h) for a, b in ((-1, -1), (0, -1), (1, -1), (1, 1), (0, 1), (-1, 1))], r, 6, True), rbox((r, r*1.6, h*2), .004, 1, (x, y, z))], m, par)
def harness(s, m, metal, chest=1.32):
    for x in (-1, 1):
        ribbonstrap(s, [(x*.42, s.front(.42, .3)-.03, .28), (x*.44, s.front(.44, .8)-.03, .8), (x*.5, s.front(.5, 1.3)-.03, 1.3), *over(s, x*.52), (x*.2, s.back(.2, 1.25)+.03, 1.25), (x*.42, s.back(.42, .7)+.03, .7), (x*.5, s.back(.5, .28)+.03, .28)], .08, m, s.tor); buckle(s, x*.5, s.front(.5, 1.12)-.075, 1.12, .1, .08, metal, s.tor)
    ribbonstrap(s, [(-.5, s.front(.5, chest)-.05, chest), (0, s.front(0, chest)-.05, chest), (.5, s.front(.5, chest)-.05, chest)], .055, m, s.tor); buckle(s, 0, s.front(0, chest)-.085, chest, .1, .06, metal, s.tor); merge('dring', [sweep([(cos(a)*.1, s.back(0, 1.25)+.07, 1.22+sin(a)*.1) for a in np.linspace(0, 2*pi, 24, endpoint=False)], .02, 8, True)], metal, s.tor)
def biner(par, loc, metal, k=1., acc=None): o = merge('biner', [sweep([(cos(a)*.075*k*(1.15 if sin(a) > 0 else .9), 0, sin(a)*.15*k) for a in np.linspace(0, 2*pi, 30, endpoint=False)], .022*k, 8, True), sweep([(.072*k, 0, -.06*k), (.085*k, 0, .07*k)], .032*k, 10)], metal, par, loc); return o
def coil(par, loc, m, k=1.): r = random.Random(2); return merge('coil', [sweep([(cos(a)*(.13+.012*i)*k+.01*sin(a*3+i), (i % 3-1)*.045*k+.008*sin(a*2+i), sin(a)*(.24+.012*i)*k-.02*i*k) for a in np.linspace(0, 2*pi, 40, endpoint=False)], .024*k, 8, True) for i in range(7)], m, par, loc)
def pouch(s, x, z, m, met, th, w=.36, h=.36, ybase=None):
    y = (s.front(x, max(.05, z)) if ybase is None else ybase)-.12; merge('pouch', [rbox((w, .22, h), .05, 4, (x, y, z), cuts=1), rbox((w*1.05, .25, h*.45), .05, 4, (x, y-.005, z+h*.3), cuts=1)], m, s.tor); stitches('po', [(x-w*.44, y-.135, z+h*.12), (x+w*.44, y-.135, z+h*.12)], th, s.tor); merge('pbk', [rbox((.07, .03, .1), .01, 2, (x, y-.135, z+h*.08))], met, s.tor)
def skirt(s, m, L=.55, flare=.1, res=200, tape=None):
    z = np.linspace(.06, -L, 60); g = np.clip(-z/L, 0, 1); V = tubeform(z, 1.02+flare*g, .52+flare*1.1*g, 5., res, lambda Z, t: .03*np.sin(t*9+1)*np.clip(-Z/L, 0, 1)+.012*np.sin(Z*12+t*3), 8., .02); front = (V[..., 1] < 0)*np.exp(-(V[..., 0]/.03)**2); V[..., 1] += .05*front; k = np.linspace(1, .93, 5)[1:]; inn = np.repeat(V[-1:], 4, 0); inn[..., :2] *= k[:, None, None]; inn[..., 2] += np.linspace(.01, .2, 4)[:, None]; W = np.concatenate([V, inn]); O = [(link(grid('skirt', W, m), s.hip), W)]
    if tape: 
        for zz, h, tm in tape: q = ringband(s, V, zz, h, tm, s.hip); v = np.empty(len(q.data.vertices)*3); q.data.vertices.foreach_get('co', v); O.append((q, v.reshape(-1, 3)))
    def deform(fl, fr):
        for o, w in O:
            P = w.reshape(-1, 3).copy(); a = np.where(P[:, 0] > 0, fl, fr); mid = np.clip(np.abs(P[:, 0])/.3, 0, 1); a = a*(.5+.5*mid)+(1-mid)*.5*(fl+fr)/2; dp = np.clip(-P[:, 2], 0, 1); fw = P[:, 1] < 0; a = np.radians(np.where(fw, np.maximum(a, a*.35), np.minimum(a, a*.35))); P[:, 1] -= np.sin(a)*(dp+.05)*1.05; P[:, 2] += (1-np.cos(a))*dp; o.data.vertices.foreach_set('co', P.ravel()); o.data.update()
    s.sk = deform; return V
def collar(s, m, h=.24):
    C = np.zeros((14, 80, 3)); 
    for i in range(14):
        q = i/13; f = min(1, q*2) if q < .5 else 1; up = h*min(1, q*2) if q < .5 else h*(1-(q-.5)*1.9)
        for j in range(80): a = 2*pi*j/80; op = max(0, -sin(a))**8; r = (.44+.1*q*(1 if q < .5 else 1.0)+(.05 if q > .5 else 0)); C[i, j] = (cos(a)*r*(1.05), sin(a)*r*.95+.02, 1.93+up*(1-.75*op))
    link(grid('collar', C, m), s.tor)
def curls(s, m, seed=4, n=130):
    r = random.Random(seed); random.seed(seed); L = []; c0 = Vector((0, .03, .66))
    for i in range(n):
        b = math.acos(1-1.28*(i+.5)/n); a = i*2.39996; fr = max(0, -sin(a)); 
        if fr > .4 and b > 1.06: b = 1.06
        o = (onhead(a, b)-c0).normalized(); t1 = o.orthogonal().normalized(); t2 = o.cross(t1); ph = r.uniform(0, 6.3); R0 = r.uniform(.07, .115); P, Nn = [], []; c = onhead(a, b, .7)
        for j in range(18): u = j/17; q = ph+u*5.6; k = R0*(1-.55*u); p = c+o*(.02+.13*u+.03*sin(q))+t1*cos(q)*k+t2*sin(q)*k; P.append(p); Nn.append((p-c+o*.05).normalized())
        W = r.uniform(.05, .07); L.append(lock(P, lambda u, W=W: W*(.7+.3*sin(u*pi))*(1-u**3)**.7+.002, lambda u: .042*(1-u**2)+.003, Nn, .2, 10, 2))
    V = [onhead(2*pi*j/24, .001+i/14*(1.0 if -sin(2*pi*j/24) > .3 else 1.85), .68) for i in range(15) for j in range(24)]; L.append(np.array([tuple(p) for p in V]).reshape(15, 24, 3)); return hairset('hair', L, m, s.head)
def swept(s, m, bun=False, braidside=False, seed=6):
    """long hair pulled back: strands from the parting to the back"""
    r = random.Random(seed); random.seed(seed); L = []; c0 = Vector((0, .03, .66)); G = Vector((0, .5, 1.12)) if bun else Vector((-.42, .3, .1))
    for ly in range(2):
        for i in range(64):
            a = 2*pi*i/64+.05*ly; fr = max(0, -sin(a)); b0 = (.98+.13*abs(cos(a))+r.uniform(-.05, .05)) if fr > .3 else 1.72; p0 = onhead(a, b0-.12*ly, .705); P, Nn = [], []
            if not bun: p0 = onhead(a, .12, .7); p1 = onhead(a, 1.75 if fr < .45 else 1.05, .74)
            for j in range(16):
                u = j/15
                if bun: d = (p0-c0).normalized().lerp((G-c0).normalized(), u**1.1).normalized(); p = c0+d*(.72+.05*sin(u*pi)-.03*ly)
                else: b = .1+u*(1.95 if fr < .45 else 1.0+.25*(cos(a) > 0)); p = onhead(a-.55*u*u*(1 if cos(a) < .3 else .7), b, .72+.06*sin(u*pi)+.03*u)
                P.append(p); Nn.append((p-c0).normalized())
            L.append(lock(P, lambda u: .062*min(1, .15+u*4)*(1-.35*u if bun else (1-u**5)**.6)+.003, lambda u: .012+.03*min(1, u*3), Nn, .35, 10, 2))
    if bun:
        for i in range(26):
            a = i*2.39996; P, Nn = [], []; o = Vector((cos(a)*sin(.3+i*.09), sin(a)*sin(.3+i*.09), cos(.3+i*.09))); t1 = o.orthogonal().normalized()
            for j in range(16): u = j/15; q = Matrix.Rotation(u*3.2, 3, t1) @ o; P.append(Vector((0, .26, 1.5))+q*(.24+.02*r.random())); Nn.append(q)
            L.append(lock(P, lambda u: .055*sin(min(1, u+.1)*pi)**.5+.004, lambda u: .04, Nn, .3, 10, 2))
        for x in (-1, 1): P = [Vector((x*(.60+.045*sin(u*3)-.03*u), -.30-.09*sin(u*2.6), 1.05-u*.95)) for u in np.linspace(0, 1, 14)]; L.append(lock(P, lambda u: .05*(1-u**2)+.004, lambda u: .025, [Vector((x, -.4, 0)).normalized()]*14, .3, 10, 2))
    if braidside:
        for i in range(9):
            for sd in (-1, 1): z = .06-i*.15; k = 1.55-.075*i; c = Vector((-.56, -.50-.13*min(1, i/3), z)); P = [c+Vector((sd*.13*k*cos(v), -.08*k*sin(v), -.15+.24*u)) for u, v in ((u, u*pi*.75) for u in np.linspace(0, 1, 12))]; L.append(lock(P[::-1], lambda u: .1*(1.55-.075*0)/1.55*sin(min(1, u*.9+.12)*pi)**.6+.004, lambda u: .075*sin(min(1, u*.9+.12)*pi)**.6+.004, [Vector((sd*.5, -1, 0)).normalized()]*12, .3, 12, 3))
        P = [Vector((-.56, -.63, -1.22-u*.26)) for u in np.linspace(0, 1, 8)]; L.append(lock(P, lambda u: .07*(1-u**2)+.004, lambda u: .06*(1-u**2)+.004, [Vector((0, -1, 0))]*8, .4, 12, 4))
    V = [onhead(2*pi*j/24, .001+i/14*(.92 if -sin(2*pi*j/24) > .3 else 1.9), .68) for i in range(15) for j in range(24)]; L.append(np.array([tuple(p) for p in V]).reshape(15, 24, 3)); return hairset('hair', L, m, s.head)
def beard(s, m):
    r = random.Random(3); random.seed(3); L = []
    for row in range(5):
        for i in range(30-row*2):
            v = (i+.5*(row % 2))/(29-row*2)*2-1; x = v*.57; z = .36-.075*row-.10*(1-v*v)*(row > 0)+.18*abs(v)**3
            if abs(v) < .4: z = .17-.055*row
            y = float(s.face.y(np.array(x), np.array(max(.08, z)))); o = Vector((x*.8, y, -.15)).normalized(); P = [Vector((x, y, z))+o*(.02+.05*sin(u*2.4)+.015*row)+Vector((0, 0, -(.16+.05*row*(1-abs(v)))*u)) for u in np.linspace(0, 1, 9)]; W = r.uniform(.036, .055); L.append(lock(P, lambda u, W=W: W*(1-u**2.4)**.8+.002, lambda u: .03*(1-u*u)+.003, [o]*9, .3, 9, 2))
    for i in range(16):
        v = (i+.5)/8-1; x = v*.17; y = float(s.face.y(np.array(x), np.array(.36))); o = Vector((x*.5, y, 0)).normalized(); P = [Vector((x+v*.10*u, y+.03*abs(v)*u, .385-.02*abs(v)-.055*u*(.55+1.5*abs(v))))+o*(.015+.03*sin(u*2.5)) for u in np.linspace(0, 1, 8)]; L.append(lock(P, lambda u: .026*(1-u**2.5)**.8+.002, lambda u: .018*(1-u*u)+.003, [o]*8, .3, 8, 1))
    return hairset('beard', L, m, s.head)
def goggles(s):
    e = s.E('goggles', (0, 0, .98), s.head); e.rotation_euler = (radians(-14), 0, 0); f = surface('gogframe', (.62, .36, .02), .42, 0, 0, .6, (.2, .15, .08), .3, 0, 0, 0, 60., .008); st_ = surface('gogstrap', (.035, .025, .02), .7, 90, .4, .4, None, .3); L = 40; a = np.linspace(-1.12, 1.12, L); R0 = .83; pt = lambda q, z, r=R0: (sin(q)*r*.9, -cos(q)*r*.98+.03, z); up = lambda q: .15*(1-abs(q/1.12)**5)**.5; dn = lambda q: -.13*(1-abs(q/1.12)**5)**.5+.075*np.exp(-(q/.2)**2)
    P = [pt(q, up(q)) for q in a]+[pt(q, dn(q)) for q in a[::-1]]; merge('gf', [sweep(P, .04, 8, True)], f, e); gl = surface('gogglass', (.02, .09, .13), .08, 0, 0, 0, None, 0, 0, 0, 0, 200., .001, 0, .6); V = np.array([[pt(q, dn(q)+(up(q)-dn(q))*k, R0+.012*sin(k*pi)) for q in a] for k in np.linspace(0, 1, 8)]); link(grid('gl', V, gl, False), e); H = []
    r = random.Random(1)
    for i in range(22): q = r.choice((-1, 1))*r.uniform(.3, .95); z = r.uniform(-.06, .09); w = r.uniform(.01, .05); H.append(([pt(q-w, z, R0+.016), pt(q+w, z, R0+.016), pt(q+w, z+.007, R0+.016), pt(q-w, z+.007, R0+.016)], [(0, 1, 2, 3)]))
    merge('hud', H, glow('hud', (.2, .75, 1), 3), e); b = np.linspace(1.05, 2*pi-1.05, 50); merge('gs', [(lambda VF: VF)(sweep([(sin(q)*.80, -cos(q)*.84+.03, -.0) for q in b], .085, 8, False, .25))], st_, e)
    return e
def crew(name, scale, jc, tc, skin, hair, w=1., cuff=None, long=0.):
    s = Person(name, scale); jk = surface('jk'+name, jc, .72, 60, .3, .6, tuple(min(1, x*1.7+.05) for x in jc), .45, .2, 0, 0, 90., .012); tr = surface('tr'+name, tc, .85, 100, .45, .6, tuple(x*2.4+.05 for x in tc), .5, .25); sk = skinm('skin'+name, skin); bt = surface('bootsC', (.034, .025, .018), .58, 0, 0, .8, (.16, .11, .06), .7, 0, 0, 0, 60., .016); G, Y = tapes(s, 0, None); ink = surface('strapC', (.026, .024, .023), .6, 110, .4, .6, (.12, .1, .07), .5, .1); br = surface('brassC', (.45, .28, .1), .4, 0, 0, .5, (.75, .55, .28), .2, 0, 0, 1., 80., .004); th = surface('goldthread', GOLDC, .6, 0, 0, 0, None, 0, .4, 0, 0, 200., .006)
    s.torso(jk, w=w, dep=.5+.04*(w > 1)); A = {}; B = {}
    for d in 'lr': A[d] = s.arm(d, jk, sk); B[d] = s.leg(d, tr, bt); s.cargo(d, tr, th)
    for d in 'lr':
        for z, h, m in ((-.33, .13, G), (-1.3, .1, G)):
            if z > -1: ringband(s, A[d], z, h, m, s.J['a'+d])
            else: o = ringband(s, B[d], z, h, m, s.low['l'+d])
        ringband(s, B[d], -1.385, .055, Y if name in ('Tess', 'Kit', 'Bram') else G, s.low['l'+d], .014, 5)
        if name in ('Tess', 'Bram'): ringband(s, A[d], -.43, .05, Y, s.J['a'+d], .014, 5); ringband(s, A[d], -.235, .05, Y, s.J['a'+d], .014, 5)
    s.zipper(z0=.02); s.skull(sk); s.m = dict(jk=jk, tr=tr, sk=sk, G=G, Y=Y, ink=ink, br=br, th=th, st=steel()); s.hairm = hairm('hair'+name, *hair); return s
def kit():
    s = crew('Kit', 1.0, (.6, .3, .015), (.03, .027, .025), (.58, .35, .23), ((.03, .017, .011), (.09, .05, .03))); m = s.m; s.hood(m['jk'], m['th']); harness(s, m['ink'], m['br']); beltring(s, .3, m['ink'], s.tor); buckle(s, 0, s.front(0, .3)-.075, .3, .12, .09, m['br'], s.tor); radio(s); coil(s.tor, (-.62, s.front(.6, .2)-.14, -.02), surface('ropeY', (.6, .36, .02), .8, 160, .5, .3, None, .3, .4)); biner(s.tor, (.55, s.front(.55, .2)-.1, .08), m['st'], 1.15); s.face = Face(s, m['sk'], s.hairm, thick=1.1); curls(s, s.hairm); goggles(s); return s
def tess():
    s = crew('Tess', 1.02, (.115, .012, .017), (.032, .028, .026), (.52, .29, .175), ((.016, .011, .010), (.05, .03, .02))); m = s.m; skirt(s, m['jk'], .8, .1, tape=[(-.62, .11, m['G']), (-.7, .045, m['Y']), (-.54, .045, m['Y'])]); collar(s, m['jk']); beltring(s, .42, m['ink'], s.tor); buckle(s, 0, s.front(0, .42)-.075, .42, .12, .1, m['br'], s.tor); radio(s, .55, 1.4); P = surface('plastic', (.018, .018, .02), .42); y = s.front(.45, 1.35)-.07; merge('bodycam', [rbox((.24, .1, .3), .03, 3, (-.45, y, 1.35)), sweep([(-.45, y-.04, 1.4), (-.45, y-.09, 1.4)], .06, 16)], P, s.tor); merge('camled', [rbox((.025, .02, .025), .006, 1, (-.38, y-.05, 1.25))], glow('ledr', (1, .1, .04), 6), s.tor)
    pl = surface('pauldron', (.36, .24, .11), .42, 0, 0, .8, (.65, .48, .26), .6, 0, 0, .7, 60., .01)
    for d, x in (('l', 1), ('r', -1)): merge('pauldron', [rbox((.86, .92, .14), .06, 4, (x*.02, 0, .27), lambda p, x=x: (p.x, p.y, p.z-.28*max(0, p.x*x+.1)-.12*(abs(p.y)/.46)**3), 5)]+[sweep([(x*(a+.02), b, .295-.28*max(0, a+.1)), (x*(a+.02), b, .335-.28*max(0, a+.1))], .035, 10) for a in (-.25, .28) for b in (-.3, .3)], pl, s.J['a'+d])
    s.face = Face(s, m['sk'], s.hairm, thick=.8, lash=.8); swept(s, s.hairm, bun=True); return s
def bram():
    s = crew('Bram', 1.06, (.62, .16, .015), (.028, .025, .024), (.17, .08, .046), ((.013, .010, .009), (.035, .024, .018)), 1.08); m = s.m; dk = surface('bramhood', (.024, .024, .026), .88, 90, .5, .4, None, .4, .4); s.hood(dk, m['th']); harness(s, m['ink'], m['st'], 1.3); ringband(s, s.tv, .56, .13, m['G'], s.tor); ringband(s, s.tv, .655, .05, m['Y'], s.tor, .014, 5); ringband(s, s.tv, .465, .05, m['Y'], s.tor, .014, 5); beltring(s, .28, m['ink'], s.tor); buckle(s, 0, s.front(0, .28)-.075, .28, .13, .1, m['br'], s.tor); radio(s, .56, 1.45); biner(s.tor, (-.5, s.front(.5, .2)-.1, .06), m['br'], 1.3); pouch(s, .62, .02, surface('canvas', (.12, .075, .035), .85, 90, .5, .5, None, .4, .2), m['br'], m['th'], .42, .4); s.face = Face(s, m['sk'], s.hairm, thick=1.45); beard(s, s.hairm); return s
def ines():
    s = crew('Ines', .97, (.022, .05, .165), (.026, .03, .045), (.36, .185, .11), ((.018, .012, .010), (.055, .034, .024))); m = s.m; skirt(s, m['jk'], .42, .07, tape=[(-.27, .12, m['G'])]); s.hood(m['jk'], m['th']); beltring(s, .3, m['ink'], s.tor, .06); buckle(s, 0, s.front(0, .3)-.075, .3, .1, .07, m['st'], s.tor); radio(s, .55, 1.4); pouch(s, .62, .12, m['ink'], m['br'], m['th'], .34, .36); s.face = Face(s, m['sk'], s.hairm, thick=.85, lash=.8); swept(s, s.hairm, braidside=True); return s
def yuna():
    s = crew('Yuna', .96, (.022, .085, .055), (.02, .05, .036), (.66, .44, .33), ((.5, .48, .49), (.75, .72, .73))); m = s.m; skirt(s, m['jk'], .3, .05, tape=[(-.17, .12, m['G'])]); s.hood(m['jk'], m['th']); radio(s, .6, 1.4); W = surface('medbag', (.6, .56, .47), .75, 80, .3, .6, (.3, .24, .16), .5, .2); GR = surface('medgreen', (.01, .16, .08), .6, 0, 0, .2, None, .2); WH = surface('medwhite', (.8, .8, .78), .6, 0, 0, 0, None, .2)
    ribbonstrap(s, [(-.72, s.front(.7, .15)-.06, .15), (-.35, s.front(.35, .7)-.04, .7), (.1, s.front(.1, 1.3)-.04, 1.3), *over(s, .47, .04), (-.2, s.back(.2, .8)+.04, .8), (-.8, .5, .2)], .06, W, s.tor); y = s.front(.66, .1)-.2; merge('bag', [rbox((.56, .3, .5), .08, 5, (-.68, y, -.05), cuts=2), rbox((.59, .33, .22), .07, 4, (-.68, y-.005, .12), cuts=2)], W, s.tor)
    cr = lambda x, yy, z, k: [rbox((.05*k, .015, .15*k), .004, 1, (x, yy, z)), rbox((.15*k, .015, .05*k), .004, 1, (x, yy, z))]; merge('mpatch', [rbox((.22, .02, .22), .02, 2, (-.68, y-.16, -.08)), rbox((.24, .02, .24), .02, 2, (-.5, s.front(.5, 1.42)-.02, 1.42))], GR, s.tor); merge('mcross', cr(-.68, y-.172, -.08, 1)+cr(-.5, s.front(.5, 1.42)-.035, 1.42, 1), WH, s.tor); s.face = Face(s, m['sk'], hairm('browY', (.16, .14, .14), (.2, .18, .18)), (.05, .03, .02), .75, .6); s.fringe = 1.22; messy(s, s.hairm, 8, 1.05, 0); return s

def over(s, x, off=.035, z0=1.5):
    """points from the chest over the shoulder to the back, always outside the cloth"""
    P = [(x, s.front(x, z, off), z) for z in np.linspace(z0, 1.99, 9)]; Q = [(x, s.back(x, z, off), z) for z in np.linspace(1.99, z0, 9)]; a, b = P[-1][1], Q[0][1]; return P+[(x, a+(b-a)*u, 2.0+off+.05*sin(u*pi)) for u in np.linspace(.12, .88, 7)]+Q

def civil(name, scale, top, legs, skin, hair, hoodie=True, seed=11, fringe=1.25):
    s = Person(name, scale); cl = surface('top'+name, top, .85, 95, .5, .4, None, .3, .4); tr = surface('leg'+name, legs, .88, 110, .5, .4, None, .3, .3); th = surface('th'+name, tuple(x*2.5+.05 for x in top), .7, 0, 0, 0, None, 0, .3); sk = skinm('skin'+name, skin); bt = surface('shoe'+name, (.03, .03, .032), .5, 0, 0, .5, None, .3); s.torso(cl); s.zipper()
    for d in 'lr': s.arm(d, cl, sk); s.leg(d, tr, bt)
    s.hood(cl, th) if hoodie else collar(s, cl); s.skull(sk); H = hairm('hair'+name, *hair); s.face = Face(s, sk, H, thick=1.); s.fringe = fringe; messy(s, H, seed, .95, 0); return s
def teen(): return civil('Teen', .95, (.30, .035, .03), (.03, .04, .08), (.62, .38, .26), ((.06, .03, .015), (.16, .08, .04)))
def judge(): return civil('Judge', 1.02, (.03, .034, .045), (.02, .02, .024), (.5, .3, .19), ((.10, .09, .085), (.22, .2, .19)), False, 21, 1.1)
