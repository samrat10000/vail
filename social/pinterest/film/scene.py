"""MOONFALL Blender pass: the shipped Veil.glb, cliff and floating rock.

blender -b --factory-startup --python scene.py -- OUTDIR SCALE SAMPLES SHOT [SHOT...]
SHOT is 8 (its still), 8@1.2 (one moment), 8:1 (animate on ones, 8:2 on twos) or 8:1:0:24 (frames 0 to 23).
Writes NN.exr or NN_fff.exr: combined RGBA, depth and object index (1 Veil, 2 cliff, 3 rocks, 4 powers).
Veil is dist/models/Veil.glb as shipped. The cotton thread, iron wrist bands and light are added here. See rig.py.
"""
import bpy, sys, random, json
import numpy as np
from math import pi, sin, cos, radians, tan
from pathlib import Path
from mathutils import Vector, Matrix, Euler, Quaternion, noise
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from shots import SHOTS, basis
from timeline import at, ease, REF, DUR, FPS

A = sys.argv[sys.argv.index('--')+1:]
OUT, SCALE, SAMPLES, WANT = A[0], float(A[1]), int(A[2]), A[3:]
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
COL = S.collection

# ---------------------------------------------------------------- materials
class N:
    """Tiny node helper."""
    def __init__(s, name):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True
        s.t = s.m.node_tree; s.b = s.t.nodes['Principled BSDF']; s.out = s.t.nodes['Material Output']
    def n(s, kind, **kw):
        x = s.t.nodes.new('ShaderNode'+kind)
        for k, v in kw.items():
            if k.startswith('i_'): x.inputs[k[2:].replace('_', ' ')].default_value = v
            else: setattr(x, k, v)
        return x
    def l(s, a, b): s.t.links.new(a, b)
    def math(s, op, a, b=None, clamp=False):
        x = s.n('Math', operation=op, use_clamp=clamp)
        for i, v in enumerate([a, b]):
            if v is None: continue
            if isinstance(v, (int, float)): x.inputs[i].default_value = v
            else: s.l(v, x.inputs[i])
        return x.outputs[0]
    def ramp(s, v, a, b):
        x = s.n('MapRange', interpolation_type='SMOOTHSTEP'); s.l(v, x.inputs[0])
        x.inputs[1].default_value = a; x.inputs[2].default_value = b
        return x.outputs[0]
    def mix(s, f, a, b):
        x = s.n('Mix', data_type='RGBA')
        for i, v in ((0, f), (6, a), (7, b)):
            if isinstance(v, (int, float)): x.inputs[i].default_value = v
            elif isinstance(v, tuple): x.inputs[i].default_value = (*v, 1)
            else: s.l(v, x.inputs[i])
        return x.outputs[2]
    def noise(s, scale, detail=5, vec=None, rough=.55):
        x = s.n('TexNoise'); x.inputs['Scale'].default_value = scale; x.inputs['Detail'].default_value = detail
        x.inputs['Roughness'].default_value = rough
        s.l(vec or s.coord(), x.inputs['Vector']); return x.outputs['Fac']
    def coord(s):
        if not hasattr(s, 'co'): s.co = s.n('TexCoord').outputs['Object']
        return s.co
    def bump(s, h, strength, dist, prev=None):
        x = s.n('Bump'); x.inputs['Strength'].default_value = strength; x.inputs['Distance'].default_value = dist
        s.l(h, x.inputs['Height'])
        if prev: s.l(prev, x.inputs['Normal'])
        return x.outputs[0]
    def edge(s, r=.03):
        """1 on worn corners."""
        bv = s.n('Bevel', samples=4); bv.inputs[0].default_value = r
        g = s.n('NewGeometry'); d = s.n('VectorMath', operation='DOT_PRODUCT')
        s.l(bv.outputs[0], d.inputs[0]); s.l(g.outputs['Normal'], d.inputs[1])
        return s.ramp(d.outputs['Value'], .995, .90)

def glow(name, c, e):
    k = N(name); x = k.n('Emission'); x.inputs[0].default_value = (*c, 1); x.inputs[1].default_value = e
    k.l(x.outputs[0], k.out.inputs[0]); return k.m

def rock():
    k = N('Wet slate'); co = k.coord()
    mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (.5, .5, 2.4); mp.inputs['Rotation'].default_value = (0, .3, 0); k.l(co, mp.inputs[0])
    b, f = k.noise(.55, 11, mp.outputs[0], .62), k.noise(3.2, 10, mp.outputs[0], .68)
    c = k.mix(k.ramp(b, .3, .7), (.004, .0045, .0065), (.022, .025, .032))
    g = k.n('NewGeometry'); sp = k.n('SeparateXYZ'); k.l(g.outputs['Normal'], sp.inputs[0])
    frost = k.math('MULTIPLY', k.ramp(sp.outputs[2], .45, .9), k.ramp(k.noise(1.7, 12, rough=.74), .56, .66))
    c = k.mix(k.math('MULTIPLY', frost, .7), c, (.52, .60, .72)); k.l(c, k.b.inputs['Base Color'])
    wet = k.ramp(k.noise(.8, 6), .42, .6)
    k.l(k.math('ADD', k.math('SUBTRACT', .56, k.math('MULTIPLY', wet, .40)), k.math('MULTIPLY', frost, .4)), k.b.inputs['Roughness'])
    k.b.inputs['Specular IOR Level'].default_value = .7
    k.l(k.bump(f, .75, .22, k.bump(b, .9, .9)), k.b.inputs['Normal']); return k.m

def water():
    k = N('Water'); k.b.inputs['Base Color'].default_value = (.92, .96, 1, 1); k.b.inputs['Roughness'].default_value = .03
    k.b.inputs['Transmission Weight'].default_value = 1; k.b.inputs['IOR'].default_value = 1.33; return k.m
M = dict(rock=rock(), star=glow('Star', (.62, .82, 1), 22), water=water())

# ---------------------------------------------------------------- geometry
def obj(name, data, mat, parent=None, idx=1):
    o = bpy.data.objects.new(name, data); COL.objects.link(o); o.parent = parent; o.pass_index = idx
    if mat and data is not None: data.materials.append(M[mat])
    return o
def empty(name, loc, parent=None):
    o = bpy.data.objects.new(name, None); COL.objects.link(o); o.location = loc; o.parent = parent; return o
def mesh(name, v, f, mat, parent=None, smooth=True, idx=1):
    m = bpy.data.meshes.new(name); m.from_pydata([tuple(p) for p in v], [], [tuple(int(i) for i in q) for q in f]); m.update()
    if smooth: m.polygons.foreach_set('use_smooth', [True]*len(m.polygons))
    return obj(name, m, mat, parent, idx)
def fbm(p, o=4): return noise.fractal(Vector(p), 1., 2., o)
def star(parent, loc, R, mat, depth=.02):
    v, f = [(0, -depth, 0)], []
    for i in range(16):
        a = pi*i/8; r = R*(1 if i % 4 == 0 else .52 if i % 4 == 2 else .052)
        v.append((r*sin(a), 0, r*cos(a)))
    f = [(0, i+1, (i+1) % 16+1) for i in range(16)]
    o = mesh('Star', v, f, mat, parent, False); o.location = loc; return o

MODELS = Path(__file__).resolve().parents[3]/'dist/models'
def glb(name):
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=str(MODELS/(name+'.glb')))
    new = [o for o in bpy.data.objects if o not in old]
    for o in new: o.pass_index = 1
    return {o.name.split('.')[0]: o for o in reversed(new)}, new

def weather(objs):
    """Photographic surface response for the shipped materials: weave, wear, damp and soft corners. Shapes and prints stay."""
    for m in {o.data.materials[0] for o in objs if o.type == 'MESH' and o.data.materials}:
        if 'aged' in m: continue
        m['aged'] = 1; name = m.name.split('.')[0]; k = N.__new__(N); k.m, k.t = m, m.node_tree
        k.b = next(n for n in k.t.nodes if n.type == 'BSDF_PRINCIPLED'); co = k.coord(); B = k.b.inputs
        src = B['Base Color'].links[0].from_socket if B['Base Color'].links else None
        if name in ('hood', 'knit', 'tunic', 'plain', 'sleeve', 'denim', 'Ink', 'Piping'):
            base = src or tuple(B['Base Color'].default_value)[:3]
            grime = k.noise(1.5, 8, rough=.65); fine = k.noise(48, 5, rough=.7)
            c = k.mix(k.ramp(grime, .34, .68), (.30, .30, .31), (.92, .90, .88))
            x = k.n('Mix', data_type='RGBA', blend_type='MULTIPLY'); x.inputs[0].default_value = 1
            if src: k.l(src, x.inputs[6])
            else: x.inputs[6].default_value = (*base, 1)
            k.l(c, x.inputs[7]); c = x.outputs[2]
            hs = k.n('HueSaturation'); hs.inputs['Saturation'].default_value = .50; k.l(c, hs.inputs['Color']); c = hs.outputs[0]
            worn = k.math('MULTIPLY', k.edge(.028), k.ramp(k.noise(17, 8, rough=.72), .42, .62))
            c = k.mix(k.math('MULTIPLY', worn, .55), c, (.17, .165, .16))
            lint = k.ramp(k.noise(75, 3), .70, .76); c = k.mix(k.math('MULTIPLY', lint, .22), c, (.30, .30, .30))
            k.l(c, B['Base Color'])
            damp = k.ramp(k.noise(.9, 7, rough=.6), .44, .62)
            k.l(k.math('SUBTRACT', .90, k.math('MULTIPLY', damp, .46)), B['Roughness'])
            tw = k.n('TexWave', wave_type='BANDS', bands_direction='DIAGONAL'); tw.inputs['Scale'].default_value = 42; tw.inputs['Distortion'].default_value = 1.6
            tw.inputs['Detail Scale'].default_value = 3; k.l(co, tw.inputs['Vector'])
            nr = k.n('Bevel', samples=4); nr.inputs[0].default_value = .030
            nr = k.bump(k.noise(2.6, 6, rough=.6), .40, .10, nr.outputs[0])
            if src:
                bw = k.n('RGBToBW'); k.l(src, bw.inputs[0]); nr = k.bump(bw.outputs[0], .75, .10, nr)
            k.l(k.bump(k.math('ADD', k.math('MULTIPLY', tw.outputs['Fac'], .5), fine), .42, .014, nr), B['Normal'])
            B['Sheen Weight'].default_value = .16; B['Sheen Roughness'].default_value = .45
            B['Specular IOR Level'].default_value = .35
        elif name in ('Pearl', 'Frosted ends', 'Shadow root', 'Moonlight'):
            mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (80, 80, 1.1); k.l(co, mp.inputs[0])
            st = k.noise(1, 6, mp.outputs[0], .7)
            g = {'Pearl': .40, 'Frosted ends': .56, 'Shadow root': .20, 'Moonlight': .47}[name]
            k.l(k.mix(k.ramp(st, .32, .68), (g*.62, g*.625, g*.64), (g, g, g*1.02)), B['Base Color'])
            B['Roughness'].default_value = .40; B['Specular IOR Level'].default_value = .45
            k.l(k.bump(st, .35, .02), B['Normal'])
        elif 'silver' in name:
            t = k.ramp(k.noise(9, 7, rough=.7), .38, .62)
            k.l(k.mix(t, (.07, .068, .065), (.46, .46, .47)), B['Base Color']); B['Metallic'].default_value = 1
            k.l(k.math('SUBTRACT', .58, k.math('MULTIPLY', t, .30)), B['Roughness'])
            k.l(k.bump(k.noise(26, 5), .25, .01), B['Normal'])

def cotton():
    k = N('Cotton yarn'); f = k.noise(38, 6, rough=.7); d = k.noise(2.2, 5)
    c = k.mix(k.ramp(d, .35, .65), (.16, .004, .006), (.36, .010, .012)); c = k.mix(k.math('MULTIPLY', k.ramp(f, .5, .72), .40), c, (.50, .045, .040))
    k.l(c, k.b.inputs['Base Color']); k.b.inputs['Roughness'].default_value = .92; k.b.inputs['Sheen Weight'].default_value = .35
    k.b.inputs['Sheen Tint'].default_value = (1, .45, .40, 1); k.b.inputs['Specular IOR Level'].default_value = .2
    k.l(k.bump(k.noise(120, 4, rough=.7), .6, .006), k.b.inputs['Normal']); return k.m

def rr(t, hx, hy, n=9.):
    a = 2*pi*t; c, s = cos(a), sin(a); k = (abs(c/hx)**n+abs(s/hy)**n)**(-1/n); return k*c, k*s
def yarn(name, lines, r, mat, parent, taper=False):
    d = bpy.data.curves.new(name, 'CURVE'); d.dimensions = '3D'; d.bevel_depth = r; d.bevel_resolution = 2
    for L in lines:
        s = d.splines.new('POLY'); s.points.add(len(L)-1); m = len(L)-1
        for i, p in enumerate(L): s.points[i].co = (*p, 1); s.points[i].radius = (1-.8*(i/m)**2) if taper else 1
    o = bpy.data.objects.new(name, d); COL.objects.link(o); o.parent = parent; o.pass_index = 1; d.materials.append(M[mat]); return o

def thread(arm, wl, down, W, macro):
    """Mira's braid in twisted cotton: yarn, plait, stray fibres, an overhand knot and a short frayed tassel."""
    q = random.Random(21); Z = -1.80; hx, hy = .523, .536
    def ring(t, z0): x, y = rr(t, hx, hy); n = Vector((x/hx**1.2, y/hy**1.2, 0)).normalized(); return Vector((x, y, z0+.020*sin(2*pi*t*2+z0*30)+.012*sin(2*pi*t*5))), n
    def plait(path, R, turns, ply=5):
        """three strands, each spun from several yarns. path(t) -> point, normal, across"""
        out = []; n = int(turns*18)
        for s in range(3):
            for y in range(ply):
                pts = []
                for i in range(n+1):
                    t = i/n; p, nn, ac = path(t); ph = 2*pi*(turns*t+s/3); tw = 2*pi*(turns*2.3*t+y/ply)
                    pts.append(p+ac*(R*sin(ph))+nn*(R*.52*sin(2*ph)+R*.6)+(ac*cos(tw)+nn*sin(tw))*R*.36)
                out.append(pts)
        return out
    up = Vector((0, 0, 1)); L = []
    for z0 in (Z, Z+.085):
        L += plait(lambda t, z0=z0: (*ring(t, z0), up), .034, 30)
    yarn('Plait', L, .0105, 'cotton', arm)
    K = Vector((.10, -hy-.045, Z+.035)); L = []
    for ply in range(5):                                           # overhand knot
        a = 2*pi*ply/5; pts = []
        for b in np.linspace(0, 2*pi, 70):
            c = Vector(((sin(b)+2*sin(2*b))*.034, -.030*sin(3*b)-.018, (cos(b)-2*cos(2*b))*.034)); pts.append(K+c+Vector((cos(a+6*b), sin(a+6*b), cos(a+6*b)*.4))*.011)
        L.append(pts)
    yarn('Knot', L, .0125, 'cotton', arm)
    H_ = empty('Loose ends', K, arm)                               # swings from the knot
    for e, (dx, ln) in enumerate(((-.045, .30), (.040, .24))):      # two loose ends, then fray
        g0 = W*(.35+.2*e); P = [K+Vector((dx, -.015, -.03))]
        for j in range(14):
            g = g0*(j/14)+.10*sin(j*.7+e*2); P.append(P[-1]+(down*cos(g)+wl*sin(g)+Vector((0, -.12*sin(j*.6), 0)))*ln/14)
        def path(t, P=P):
            i = min(len(P)-2, int(t*(len(P)-1))); f = t*(len(P)-1)-i; p = P[i].lerp(P[i+1], f); return p, Vector((0, -1, 0)), Vector((1, 0, 0))
        yarn('End%d' % e, plait(path, .022, 6, 4), .0085, 'cotton', arm)
        fr = []
        for _ in range(60):
            p = P[-1]+Vector((q.gauss(0, .012), q.gauss(0, .012), 0)); pts = [p]; a = q.gauss(0, .30); bb = q.gauss(0, .30); l = q.uniform(.10, .20)
            for j in range(8):
                a += q.gauss(0, .10); g = g0+.3*j/8; p = p+(down*cos(g+a)+wl*sin(g+a)+Vector((0, bb, 0))).normalized()*l/8; pts.append(p)
            fr.append(pts)
        yarn('Fray%d' % e, fr, .0030, 'cotton', arm, True)
    fz = []                                                        # stray fibres catch the moon
    for _ in range(3200 if macro else 300):
        p, nn = ring(q.random(), Z+q.choice((0, .085))); p = p+up*q.uniform(-.045, .045)+nn*.045; pts = [p]; v = (nn+Vector((q.gauss(0, .8), q.gauss(0, .8), q.gauss(0, .8)))).normalized()
        for j in range(5): v = (v+Vector((q.gauss(0, .4), q.gauss(0, .4), q.gauss(0, .4)))).normalized(); p = p+v*q.uniform(.006, .015); pts.append(p)
        fz.append(pts)
    yarn('Fuzz', fz, .0009 if macro else .0015, 'cotton', arm, True)
    for o in list(bpy.data.objects):
        if o.parent == arm and o.name.startswith(('End', 'Fray')): o.parent = H_; o.location = -K
    if not macro: return H_
    import bmesh
    v, f = [], []                                                  # rain beading on sleeve and cuff
    for _ in range(420):
        side = q.choice('yyyx'); z = q.uniform(-2.03, -.75); u = q.uniform(-.48, .48); r = .006+.020*q.random()**3.5
        on = -1.56 < z < -1.16; h = (.569 if on else .531 if z < -1.66 else .521) if side == 'y' else (.559 if on else .503 if z < -1.66 else .498)
        if not on and -1.66 < z < -1.06: continue
        c, n, t1 = (Vector((u, -h, z)), Vector((0, -1, 0)), Vector((1, 0, 0))) if side == 'y' else (Vector((-h, u, z)), Vector((-1, 0, 0)), Vector((0, 1, 0)))
        k0 = len(v); sx, sz = q.uniform(.85, 1.1), q.uniform(.95, 1.5)
        for a, b in ((1, 0), (.93, .30), (.70, .58), (.36, .74)): v += [c+n*b*r*.85+(t1*cos(2*pi*m/14)*sx+up*sin(2*pi*m/14)*sz)*a*r for m in range(14)]
        v.append(c+n*r*.66); f += [(k0+j*14+m, k0+j*14+(m+1) % 14, k0+(j+1)*14+(m+1) % 14, k0+(j+1)*14+m) for j in range(3) for m in range(14)]; f += [(k0+42+m, k0+42+(m+1) % 14, k0+56) for m in range(14)]
    me = bpy.data.meshes.new('Rain'); me.from_pydata([tuple(p) for p in v], [], f); me.polygons.foreach_set('use_smooth', [True]*len(f)); o = obj('Rain', me, 'water', arm); return H_

TINTS = []
def energise(objs):
    """Power effect only: light leaking through cracks in the cloth. Base materials stay as shipped."""
    vals = []
    for m in {o.data.materials[0] for o in objs if o.type == 'MESH' and o.data.materials}:
        if m.name.split('.')[0] not in ('tunic', 'sleeve', 'denim', 'plain') or 'glow' in m: continue
        m['glow'] = 1; k = N.__new__(N); k.m, k.t = m, m.node_tree
        k.b = next(n for n in k.t.nodes if n.type == 'BSDF_PRINCIPLED')
        k.co = k.n('TexCoord').outputs['Object']
        v = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value = 1.9
        w = k.n('VectorMath', operation='ADD'); n = k.n('TexNoise'); n.inputs['Scale'].default_value = 3; k.l(k.co, n.inputs['Vector'])
        sc = k.n('VectorMath', operation='SCALE'); sc.inputs['Scale'].default_value = .35
        k.l(n.outputs['Color'], sc.inputs[0]); k.l(k.co, w.inputs[0]); k.l(sc.outputs[0], w.inputs[1]); k.l(w.outputs[0], v.inputs['Vector'])
        hot = k.math('MULTIPLY', k.ramp(v.outputs['Distance'], .012, 0), k.ramp(k.noise(1.1, 3), .47, .60))
        TINTS.append(k.b.inputs['Emission Color']); k.b.inputs['Emission Color'].default_value = (.20, .44, 1, 1)
        val = k.n('Value'); vals.append(val); k.l(k.math('MULTIPLY', hot, val.outputs[0]), k.b.inputs['Emission Strength'])
    return vals

def lamp(name, kind, loc, col, e, size, target=None, parent=None, sy=None):
    d = bpy.data.lights.new(name, kind); d.color = col; d.energy = e
    if kind == 'AREA':
        d.size = size
        if sy: d.shape = 'RECTANGLE'; d.size_y = sy
    elif kind == 'SUN': d.angle = size
    else: d.shadow_soft_size = size
    o = bpy.data.objects.new(name, d); COL.objects.link(o); o.location = loc; o.parent = parent; o.visible_camera = False
    if target is not None: o.rotation_euler = (Vector(target)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o

def shardmesh(r, seed, cuts=9, flat=1.):
    import bmesh
    q = random.Random(seed); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2)
    for _ in range(cuts):
        n = Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1))).normalized()
        g = bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=n*q.uniform(.55, .95), plane_no=n, clear_outer=True)
        ed = [e for e in g['geom_cut'] if isinstance(e, bmesh.types.BMEdge)]
        if ed: bmesh.ops.contextual_create(bm, geom=ed)
    for v in bm.verts: v.co = Vector((v.co.x*r[0], v.co.y*r[1], v.co.z*r[2]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    m = bpy.data.meshes.new('shard'); bm.to_mesh(m); bm.free(); return m

def cliff():
    """Fractured blade sculpted by cliff.py."""
    D = np.load(Path(__file__).parent/'tex/cliff.npz'); me = bpy.data.meshes.get('Cliff')
    if me is None:
        me = bpy.data.meshes.new('Cliff'); v, f = D['v'], D['f']
        me.vertices.add(len(v)); me.vertices.foreach_set('co', v.ravel())
        me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.ravel())
        me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(0, f.size, 3)); me.polygons.foreach_set('loop_total', np.full(len(f), 3))
        me.update(); me.validate(); me.materials.append(M['rock'])
    o = bpy.data.objects.new('Cliff', me); COL.objects.link(o); o.pass_index = 2

exec(compile((HERE/'statue.py').read_text(encoding='utf8'), 'statue.py', 'exec'))
def ledge():
    """close-up cliff tip for the stills: a sculpted crag instead of the low-detail film cliff. flat landing at z 0, falling into the cloud"""
    statue_materials(); na, nr = 1000, 330; P = np.empty((nr, na, 3))
    for i in range(na):
        a = 2*pi*i/na; q_ = Vector((cos(a)*1.3, sin(a)*1.3, 7)); R = (3.6+2.6*max(0, sin(a+.35))**2+1.6*max(0, -sin(a-.2))**2)*(1+.30*mn.fractal(q_, 1., 2., 5))
        for j in range(nr):
            t = j/(nr-1)
            if t < .5: r = R*(.0004+.9996*(t*2)**.85); z = -.55*(r/R)**3; k = 1.
            else: u = (t-.5)*2; r = R*(1-.62*u**1.25)+.35*sin(u*9)*u*(1-u); z = -.55-9.5*u**1.15; k = 1.25
            x, y = r*sin(a), -1.6+r*cos(a); c_ = crag(Vector((x, y, z*1.2))*.8)*k; m_ = np.exp(-(np.hypot(x, y)/1.9)**4)
            P[j, i] = (x+(0 if t < .5 else sin(a)*c_*1.6), y+(0 if t < .5 else cos(a)*c_*1.6), z+(c_*1.5*(1-m_)-.02 if t < .5 else c_*.5))
    grid('Ledge', P[:, ::-1], 'stone')

def rocks(cfg):
    FL = []; q = random.Random(8); z0 = cfg['z']; near = cfg['rocks'] == 'near'
    for i in range(70 if near else 64):
        a = q.uniform(0, 2*pi); R = q.uniform(2.0, 3.6) if near else q.uniform(3.3, 6.0)
        x, y, z = R*cos(a), R*sin(a)*.6+(1.0 if near else 0), z0+(q.uniform(.6, 6.6) if near else q.uniform(-2.4, 6.4))
        s = q.choice((.05, .07, .10, .16)) if near else q.choice((.06, .08, .12, .2, .34, .62))
        if cfg.get('title') and (x < -1.6 and z-z0 > .2 or abs(x) < 3.4 and y > -.5 or x > 0 and s > .15 and z-z0 > -1.6): continue   # nothing in front of Veil or the title
        if cfg.get('pin') and (y > -.6 and abs(x) < 4.2 and s > .1 or s > .4): continue
        if abs(x) < (1.5 if near else 2.6) and y > 0 and s > .05: continue
        m = shardmesh((s*q.uniform(.8, 1.5), s, s*q.uniform(.7, 1.3)), 100+i, 11); o = obj('Float', m, 'rock', None, 3)
        o['r'] = [x, y, z-z0, q.uniform(.6, 1.5)]+[q.uniform(0, 6) for _ in range(3)]+[q.uniform(-.8, .8) for _ in range(3)]; FL.append(o)
    return FL
def drift(FL, cfg):
    t, up, orbit = cfg['s'], cfg.get('rise', 0), cfg.get('rocks') == 'orbit'
    for o in FL:
        r = o['r']; a = .16*t*r[3]*(1 if orbit else .3)
        o.location = (r[0]*cos(a)-r[1]*sin(a), r[1]*cos(a)+r[0]*sin(a), cfg['z']+r[2]+up*r[3]*(.6 if orbit else 1)); o.rotation_euler = [r[4+i]+r[7+i]*t for i in range(3)]

def light(n, cfg):
    if cfg.get('stand'): return studio()
    z = cfg['z']+3; el, az, _ = cfg['moon']
    md = Vector((-sin(radians(az)), -cos(radians(az)), tan(radians(min(el, 40)))))
    c = cfg['cam']; T = Vector((0, 0, z)); k = 1.0
    front = cfg['yaw'] != 0; blackout = cfg.get('black')
    far = (Vector(c['pos'])-T).length
    if blackout:
        lamp('Rim', 'AREA', T+Vector((-9, -9, 8)), (.62, .76, 1), 2200, 1.2, T)
        lamp('RimL', 'AREA', T+Vector((8, -10, 5)), (.55, .70, 1), 520, 1, T); return
    # one motivated source: the moon, from its lit side. Everything else is weak sky bounce.
    md = Vector((-sin(radians(az))+.34, -cos(radians(az)), tan(radians(min(el, 40)))+.30))
    lamp('Moon', 'SUN', (0, 0, 60), (.90, .95, 1), 3.0, .012, Vector((0, 0, 60))-md.normalized()*10)
    lamp('Rim', 'AREA', T+Vector((6.5, -6, 5)), (.86, .93, 1), {10: 420, 3: 420}.get(n, 330), 2.2, T)
    lamp('Deck', 'AREA', T+Vector((0, 4, -46)), (.75, .85, 1), 3200, 30, T)          # light coming back off the clouds
    f = {2: 70, 3: 150, 6: 110, 7: 170, 10: 120, 4: 170, 21: 300, 22: 430, 23: 520}.get(n, 120)
    lamp('Fill', 'AREA', T+Vector((6, 8, 5)), (.80, .89, 1), f, 6, T)
    if n == 2: lamp('Macro', 'AREA', Vector((2.6, 2.2, 4.6)), (.90, .95, 1), 120, .7, (-1.5, .4, 2.3)); lamp('Back', 'AREA', Vector((-4.5, -2.5, 4.2)), (.88, .94, 1), 160, 1, (-1.6, .5, 2.3))
    if n > 30:
        a = cfg['pin'][0] if 'pin' in cfg else None
        if n != 38: lamp('Face', 'AREA', T+Vector((-2.5, 9, 4)), (.95, .97, 1), 480, 3, T+Vector((0, 0, 1)))
        if a:
            col = tuple(.12+.88*q for q in a)
            for x in (-4.5, 4.5): lamp('PinRim', 'AREA', T+Vector((x, -3.5, 0)), col, 1300, 3, T)
            lamp('PinLow', 'AREA', T+Vector((0, 3.5, -4.2)), col, 160, 3, T)
    if n == 23: lamp('RedRim', 'AREA', T+Vector((6, -4, 1)), (1, .05, .06), 900, 2.5, T); lamp('IceRim', 'AREA', T+Vector((-6, -4, 3)), (.25, .55, 1), 900, 2.5, T); lamp('Face', 'AREA', T+Vector((-2.5, 9, 3.5)), (.95, .97, 1), 420, 3, T+Vector((0, 0, 1.6)))
    if cfg.get('beam', 0) > .5:
        lamp('Beam', 'AREA', (0, 0, 24), (.62, .80, 1), 15000, 5, (0, 0, 0))
        lamp('BeamBack', 'AREA', (0, -7, 6), (.35, .62, 1), 2200, 4, (0, 0, 2))
    elif cfg.get('beam'): lamp('Beam', 'AREA', (0, -.5, 13), (.40, .66, 1), 900, 1.2, (0, 0, 5))
    if cfg.get('aura'):
        for x in (-3, 3): lamp('Aura', 'AREA', T+Vector((x, -2.2, -.5)), (.28, .50, 1), 260, 2.5, T)
        lamp('AuraUp', 'AREA', T+Vector((0, -1, -5)), (.28, .50, 1), 300, 3, T)
    if cfg.get('storm'): lamp('Storm', 'AREA', T+Vector((0, -16, -26)), (.14, .38, 1), 15000, 16, T); lamp('StormRim', 'AREA', T+Vector((-7, -8, 7)), (.80, .90, 1), 1500, 3, T)
    if cfg.get('crown'): lamp('Crown', 'AREA', T+Vector((0, -20, 9)), (.55, .72, 1), 2600, 10, T)
    if cfg.get('pull'): lamp('Stream', 'AREA', T+Vector((6, 4, 3)), (.40, .60, 1), 170, 4, T)

def world():
    w = bpy.data.worlds.new('Night'); S.world = w; w.use_nodes = True; t = w.node_tree
    g = t.nodes.new('ShaderNodeTexCoord'); s = t.nodes.new('ShaderNodeSeparateXYZ'); r = t.nodes.new('ShaderNodeValToRGB')
    t.links.new(g.outputs['Generated'], s.inputs[0]); mp = t.nodes.new('ShaderNodeMapRange'); mp.inputs[1].default_value = -1
    t.links.new(s.outputs[2], mp.inputs[0]); t.links.new(mp.outputs[0], r.inputs[0])
    e = r.color_ramp.elements; e[0].color = (.012, .015, .021, 1); e[1].color = (.003, .004, .007, 1)
    x = e.new(.5); x.color = (.036, .045, .062, 1)
    t.links.new(r.outputs[0], t.nodes['Background'].inputs[0]); t.nodes['Background'].inputs[1].default_value = 1.5

def setup():
    p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'OPTIX'; p.get_devices()
    for d in p.devices: d.use = d.type == 'OPTIX'
    S.render.engine = 'CYCLES'; c = S.cycles; c.device = 'GPU'; c.samples = SAMPLES; c.use_adaptive_sampling = True
    c.adaptive_threshold = .02; c.use_denoising = True; c.denoiser = 'OPTIX'
    import os
    if os.environ.get('CPU'): c.device = 'CPU'; c.denoiser = 'OPENIMAGEDENOISE'; S.render.threads_mode = 'FIXED'; S.render.threads = max(2, os.cpu_count()-4); import ctypes; k32 = ctypes.windll.kernel32; k32.GetCurrentProcess.restype = ctypes.c_void_p; k32.SetPriorityClass(ctypes.c_void_p(k32.GetCurrentProcess()), 0x4000)   # the film render goes first
    c.max_bounces = 5; c.transparent_max_bounces = 8
    c.sample_clamp_indirect = 4; c.caustics_reflective = c.caustics_refractive = False
    r = S.render; r.resolution_x, r.resolution_y = SHOTS[int(WANT[0])].get('res', (1080, 1920)); r.resolution_percentage = int(SCALE*100); r.film_transparent = True
    r.use_persistent_data = False
    r.image_settings.file_format = 'OPEN_EXR_MULTILAYER'; r.image_settings.color_depth = '32'; r.image_settings.exr_codec = 'ZIP'
    v = S.view_layers[0]; v.use_pass_z = True; v.use_pass_object_index = True
    S.view_settings.view_transform = 'Raw'

def title(cfg):
    """The channel name as forged iron standing in the same air as Veil. title = (text, x px, y px from centre, width px, spacing, stretch)"""
    c = cfg['cam']; W, H = cfg['res']; y0 = cfg['titley']; D = c['pos'][1]-y0; cx = c['pos'][0]; mid = c['pos'][2]+D*tan(radians(c['pitch'])); k = 2*D*tan(radians(c['fov']/2))/H
    f = bpy.data.fonts.load('C:/Windows/Fonts/georgiab.ttf')
    for txt, px, py, w, sp, tall in cfg['title']:
        d = bpy.data.curves.new(txt, 'FONT'); d.body = txt; d.font = f; d.align_x = 'CENTER'; d.align_y = 'CENTER'; d.space_character = sp
        d.extrude = .10; d.bevel_depth = .014; d.bevel_resolution = 3; d.resolution_u = 24
        o = bpy.data.objects.new(txt, d); COL.objects.link(o); o.pass_index = 5; d.materials.append(M['letters']); bpy.context.view_layer.update()
        q = w*k/o.dimensions.x; o.scale = (q, q*tall, q); o.rotation_euler = (pi/2, 0, pi); o.location = (cx-(px-W/2)*k, y0, mid-py*k)
    _, px, py, w, _, _ = cfg['title'][0]; T = Vector((cx-(px-W/2)*k, y0, mid-py*k)); e = (w*k/6.5)**2
    lamp('TitleKey', 'AREA', T+Vector((3, 9, 7)), (.86, .93, 1), 2100*e, 4, T); lamp('TitleRim', 'AREA', T+Vector((-5, -3, 5)), (.35, .60, 1), 700*e, 2, T)
    lamp('TitleHeat', 'AREA', T+Vector((0, 1.2, -2.6*e**.5)), (1, .34, .08), 210*e, 3, T)

def shards(cfg):
    """The moon coming apart: slabs torn off its lit edge, far behind Veil, drifting outwards."""
    c = cfg['cam']; el, az, mr = cfg['moon']; el, az = radians(el), radians(az); D = 70.; R = D*tan(radians(mr)); q = random.Random(31)
    F = Vector((-sin(az)*cos(el), -cos(az)*cos(el), sin(el))); X = F.cross(Vector((0, 0, 1))).normalized(); Y = X.cross(F); C = Vector(c['pos'])+F*D
    for i in range(120):
        a = radians(q.gauss(38, 34)); far = q.random()**1.8; r = R*(1.0+1.5*far); s = R*q.choice((.02, .03, .045, .07, .12))*(1.15-.6*far)
        m = shardmesh((s*q.uniform(.8, 1.6), s, s*q.uniform(.6, 1.1)), 400+i, 12); o = obj('Moonrock', m, 'moonrock', None, 3)
        o.location = C+X*(r*cos(a))+Y*(r*sin(a))+F*q.uniform(-4, 4); o.rotation_euler = [q.uniform(0, 6) for _ in range(3)]
    lamp('ShardKey', 'AREA', C-F*22+X*(-14)+Y*12, (.93, .96, 1), 7500, 8, C+X*R)

def moonrock():
    k = N('Moon rock'); b, f = k.noise(1.2, 9, rough=.7), k.noise(6, 8, rough=.7); k.l(k.mix(k.ramp(b, .3, .7), (.20, .20, .21), (.55, .56, .58)), k.b.inputs['Base Color'])
    k.b.inputs['Roughness'].default_value = .92; k.l(k.bump(f, .6, .10, k.bump(b, .8, .3)), k.b.inputs['Normal'])
    k.b.inputs['Emission Color'].default_value = (.25, .52, 1, 1); k.l(k.math('MULTIPLY', k.ramp(k.noise(.8, 3), .60, .68), 3.), k.b.inputs['Emission Strength']); return k.m

def letters():
    k = N('Title iron'); B = k.b.inputs; B['Metallic'].default_value = 1; k.co = k.n('NewGeometry').outputs['Position']
    big, fine = k.noise(1.4, 9, rough=.68), k.noise(14, 7, rough=.7)
    k.l(k.mix(k.ramp(big, .32, .66), (.62, .64, .68), (.92, .93, .95)), B['Base Color'])
    k.l(k.math('SUBTRACT', .50, k.math('MULTIPLY', k.ramp(fine, .35, .65), .20)), B['Roughness']); k.l(k.bump(fine, .30, .02, k.bump(big, .35, .06)), B['Normal'])
    v = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value = 1.5; k.l(k.co, v.inputs['Vector'])
    B['Emission Color'].default_value = (1, .24, .035, 1)
    k.l(k.math('MULTIPLY', k.math('MULTIPLY', k.ramp(v.outputs['Distance'], .022, .002), k.ramp(k.noise(.9, 3), .54, .64)), 5), B['Emission Strength']); return k.m

def studio():
    """Product-photo light for the collector's figure: big soft key, two hard rims, a low kicker."""
    T = Vector((0, 0, 3)); lamp('Key', 'AREA', T+Vector((8, 10, 8)), (1, .96, .90), 2600, 5, T); lamp('FillS', 'AREA', T+Vector((-9, 9, 2)), (.70, .82, 1), 900, 6, T)
    lamp('RimA', 'AREA', T+Vector((-6, -7, 5)), (.45, .66, 1), 2200, 2, T, sy=6); lamp('RimB', 'AREA', T+Vector((7, -7, 4)), (1, .16, .12), 1500, 2, T, sy=6)

def stand():
    """Turned black base with a steel lip, broken stone on top, on a dark polished table."""
    def disc(name, prof, mat, y=.0):
        n = 160; v = [(r*sin(2*pi*i/n), r*cos(2*pi*i/n), z) for r, z in prof for i in range(n)]
        mesh(name, v, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(prof)-1) for i in range(n)], mat, None, True, 2)
    disc('Base', [(3.55, -1.1), (3.6, -1.06), (3.6, -.50), (3.50, -.40), (3.34, -.36), (0.001, -.36)], 'gloss'); disc('Lip', [(3.61, -.80), (3.66, -.78), (3.66, -.68), (3.61, -.66)], 'iron')
    q = random.Random(4)
    for i in range(95):
        a = q.uniform(0, 6.283); r = 2.95*q.random()**.55; s = q.uniform(.28, .62)*(1.15-.18*r); top = -.02 if r < 2.0 else -.02-.13*(r-2.0)
        o = obj('Stone', shardmesh((s, s*q.uniform(.7, 1), .30), 700+i, 10), 'rock', None, 2); o.location = (r*sin(a), r*cos(a), top-.27+q.uniform(-.04, .02)); o.rotation_euler = (q.uniform(-.10, .10), q.uniform(-.10, .10), q.uniform(0, 6))
    for i in range(16):
        a = q.uniform(2.0, 4.3); s = q.uniform(.22, .5); o = obj('Spike', shardmesh((s*.55, s*.5, s*2.1), 900+i, 12), 'rock', None, 2); o.location = (2.5*sin(a), 2.5*cos(a), q.uniform(-.2, .25)); o.rotation_euler = (.45*cos(a)*-1, .45*sin(a), q.uniform(0, 6))
    mesh('Table', [(-60, -60, -1.1), (60, -60, -1.1), (60, 40, -1.1), (-60, 40, -1.1)], [(0, 1, 2, 3)], 'table', None, False, 2)

class Camera:
    def __init__(s):
        s.d = bpy.data.cameras.new('Cam'); s.o = bpy.data.objects.new('Cam', s.d); COL.objects.link(s.o); s.o.rotation_mode = 'QUATERNION'; S.camera = s.o
        s.d.sensor_fit = 'VERTICAL'; s.d.clip_start = .05; s.d.clip_end = 2000
    def lens(s, cfg):
        s.d.angle_y = radians(cfg['cam']['fov']); s.d.dof.use_dof = 'focus' in cfg
        if 'focus' in cfg: s.d.dof.focus_distance = cfg['focus']; s.d.dof.aperture_fstop = cfg['fstop']
    def update(s, cfg):
        c = cfg['cam']; R, U, F = basis(c); s.o.location = c['pos']; s.o.rotation_quaternion = Matrix((R, U, tuple(-a for a in F))).transposed().to_quaternion(); s.lens(cfg)

def key(o, f):
    for p in ('location', 'rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler', 'scale'): o.keyframe_insert(p, frame=f)

M['cotton'] = cotton(); M['letters'] = letters(); M['moonrock'] = moonrock()
def plain(name, c, ro, coat=0):
    k = N(name); k.b.inputs['Base Color'].default_value = (*c, 1); k.b.inputs['Coat Weight'].default_value = coat; k.l(k.math('ADD', ro, k.math('MULTIPLY', k.noise(5, 6), .14)), k.b.inputs['Roughness']); return k.m
M['gloss'] = plain('Gloss base', (.012, .012, .014), .16, .5); M['table'] = plain('Table', (.010, .011, .014), .22)
setup(); world()
exec(compile((HERE/'rig.py').read_text(encoding='utf8'), 'rig.py', 'exec'))
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
S.render.motion_blur_shutter = .5; S.render.fps = FPS
for w in WANT:
    part = w.replace('@', ':').split(':'); n = int(part[0]); anim = ':' in w
    for c in (bpy.data.objects, bpy.data.actions, bpy.data.lights, bpy.data.cameras, bpy.data.curves):
        for x in list(c): c.remove(x)
    ref = at(n, REF[n]); V = Veil(ref); Pw = Powers(ref, V); light(n, ref); cam = Camera(); FL = []
    if n > 30 and n != 34: ledge()
    elif n == 34: pass
    elif n not in (2, 3, 6, 8, 10, 21, 22, 23): cliff()
    if ref.get('stand'): stand()
    for v in TINTS+[M[m].node_tree.nodes[q].inputs[c] for m, q, c in (('sigil', 'Emission', 0), ('crystal', 'Principled BSDF', 'Emission Color'), ('chain', 'Principled BSDF', 'Emission Color'))]: v.default_value = (*ref.get('tint', (.20, .44, 1)), 1)
    if ref.get('title'): title(ref)
    if ref.get('shards'): shards(ref)
    if ref.get('rocks'): FL = rocks(ref)
    LI = {o: (o.data.energy, o.location.z-ref['z']) for o in bpy.data.objects if o.type == 'LIGHT' and o.name != 'Core'}
    def live(cfg): V.update(cfg); Pw.update(cfg); cam.update(cfg); drift(FL, cfg)
    def settle(cfg, tag):
        """what needs no blur: cloth, chains, light levels. Also notes where the chest light is."""
        V.power(cfg); cam.lens(cfg); V.flutter(cfg); Pw.flail(cfg); t = cfg['s']
        for o, (e, dz) in LI.items():
            g, k = 1., o.name.split('.')[0]
            if k.startswith('Beam'): g = cfg['beamw'] if n == 5 else cfg['beam']/.12*(1-.7*cfg['tip'])
            elif k.startswith('Aura'): g = cfg['aura']*(1+.18*sin(t*27)+.1*sin(t*43))
            elif k == 'Crown': g = cfg['crown']*(1+.35*max(0, sin(t*21)*sin(t*8.3)))
            elif k == 'Stream': g = cfg['pull']
            o.data.energy = e*g
            if o.data.type == 'AREA' and not k.startswith('Beam'): o.location.z = cfg['z']+dz
        bpy.context.view_layer.update(); p = V.J['Torso'].matrix_world @ Vector((0, -.92, .237)); Path(OUT, tag+'.json').write_text(str(list(p)))
        S.render.filepath = f'{OUT}/{tag}.exr'; bpy.ops.render.render(write_still=True); print('DONE', tag, flush=True)
    if not anim:
        t = float(part[1]) if '@' in w else REF[n]; Path(OUT, f'{n:02}.time').write_text(str(t)); S.render.use_motion_blur = False
        live(at(n, t)); settle(at(n, t), f'{n:02}'); continue
    total = round(DUR[n]*FPS); step = int(part[1]); lo, hi = (int(part[2]), min(int(part[3]), total)) if len(part) > 3 else (0, total)
    mv = V.moving+Pw.moving+[cam.o]+FL
    for f in range(lo-1, hi+1):
        live(at(n, f/FPS))
        for o in mv: key(o, f)
    S.render.motion_blur_shutter = .28 if n == 1 else .5; S.render.use_motion_blur = True; S.render.image_settings.color_depth = '16'
    for f in range(lo, hi, step): S.frame_set(f); settle(at(n, f/FPS), f'{n:02}_{f:03}')
