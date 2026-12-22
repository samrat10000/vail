"""Real-world detail for MIRROR LAKE: eroded snow mountains, deep black ice (methane bubbles, white fracture sheets, snow lying in patches),
broken ice with chipped white insides, wet rims, and the noise they are made of. Used by lake.py."""
import bpy, bmesh, math, random, numpy as np
from math import pi, sin, cos, radians
from mathutils import Vector


def vnoise(P, f, seed):
    def h(i, j): return (np.sin(i*127.1+j*311.7+seed*74.7)*43758.5453) % 1
    x, y = P[:, 0]*f, P[:, 1]*f; i, j = np.floor(x), np.floor(y); u, v = x-i, y-j; u, v = u*u*(3-2*u), v*v*(3-2*v)
    return (h(i, j)*(1-u)+h(i+1, j)*u)*(1-v)+(h(i, j+1)*(1-u)+h(i+1, j+1)*u)*v


def fbm(P, f, n, seed, ridge=False):
    s, a, tot = 0., 1., 0.
    for k in range(n):
        c, d = cos(.6*k), sin(.6*k); Q = np.stack([P[:, 0]*c-P[:, 1]*d, P[:, 0]*d+P[:, 1]*c], -1); v = vnoise(Q, f*2.03**k, seed+k*13)
        if ridge: v = 1-abs(v*2-1); v = v*v
        s = s+a*v; tot += a; a *= .5
    return s/tot


def mesh(name, V, F, smooth=True):
    me = bpy.data.meshes.new(name); V = np.asarray(V, np.float32); F = np.asarray(F, np.int32); k = F.shape[1]
    me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel())
    me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, k, dtype=np.int32)); me.polygons.foreach_set('loop_total', np.full(len(F), k, np.int32))
    me.update(); me.validate(); me.polygons.foreach_set('use_smooth', [smooth]*len(me.polygons)); return me


class G:
    """small helper to write node graphs in one line each"""
    def __init__(s, m): s.nt = m.node_tree; s.N, s.L = s.nt.nodes, s.nt.links
    def n(s, t, **k):
        x = s.N.new('ShaderNode'+t)
        for a, v in k.items(): setattr(x, a, v)
        return x
    def put(s, x, i, v):
        if hasattr(v, 'is_output'): s.L.new(v, x.inputs[i])
        else: x.inputs[i].default_value = v
    def math(s, op, a, b=0., clamp=False): x = s.n('Math', operation=op, use_clamp=clamp); s.put(x, 0, a); s.put(x, 1, b); return x.outputs[0]
    def ramp(s, v, a, b, lo=0., hi=1.):
        x = s.n('MapRange')
        for i, q in enumerate((v, a, b, lo, hi)): s.put(x, i, q)
        return x.outputs[0]
    def noise(s, vec, scale, det=8, rough=.6, dist=0.):
        x = s.n('TexNoise'); s.L.new(vec, x.inputs['Vector']); x.inputs['Scale'].default_value = scale; x.inputs['Detail'].default_value = det; x.inputs['Roughness'].default_value = rough; x.inputs['Distortion'].default_value = dist; return x.outputs['Fac']
    def mix(s, f, a, b):
        x = s.n('Mix', data_type='RGBA'); s.put(x, 0, f)
        for i, v in ((6, a), (7, b)): s.put(x, i, (*v, 1) if isinstance(v, tuple) else v)
        return x.outputs[2]
    def shader(s, f, a, b): x = s.n('MixShader'); s.put(x, 0, f); s.L.new(a, x.inputs[1]); s.L.new(b, x.inputs[2]); return x.outputs[0]
    def bump(s, h, k, d, nrm=None):
        x = s.n('Bump'); x.inputs['Strength'].default_value = k; x.inputs['Distance'].default_value = d; s.L.new(h, x.inputs['Height'])
        if nrm is not None: s.L.new(nrm, x.inputs['Normal'])
        return x.outputs[0]


def new_mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; g = G(m); g.N.clear(); g.out = g.n('OutputMaterial'); return m, g


# ---------------------------------------------------------------- mountains
def mountain_mat(name, air):
    """dark rock ribs with snow in the gullies and on every ledge; air = how much cold night air lies between us and it (colour only)"""
    m, g = new_mat(name); ge = g.n('NewGeometry'); P, nz = ge.outputs['Position'], g.n('SeparateXYZ'); g.L.new(ge.outputs['Normal'], nz.inputs[0]); pz = g.n('SeparateXYZ'); g.L.new(P, pz.inputs[0])
    up = g.math('ABSOLUTE', nz.outputs[2]); h = g.math('ABSOLUTE', pz.outputs[2])
    n1, n2, n3 = g.noise(P, .0045, 10, .65), g.noise(P, .03, 10, .7), g.noise(P, .16, 6, .7)
    rock = g.mix(g.ramp(n2, .35, .7), (.010, .011, .014), (.050, .052, .058))
    slope = g.math('ADD', up, g.math('MULTIPLY', g.math('SUBTRACT', n2, .5), .55)); snow = g.ramp(slope, .52, .66)
    snow = g.math('MULTIPLY', snow, g.ramp(g.math('ADD', h, g.math('MULTIPLY', n1, 300.)), 120., 330.)); snow = g.math('MULTIPLY', snow, g.ramp(n3, .22, .42))
    c = g.mix(snow, rock, (.62, .66, .74)); b = g.n('BsdfPrincipled'); g.L.new(c, b.inputs['Base Color']); b.inputs['Roughness'].default_value = .85; b.inputs['Specular IOR Level'].default_value = .15
    g.L.new(g.bump(n2, .9, 22., g.bump(n3, .7, 5.)), b.inputs['Normal'])
    e = g.n('Emission'); e.inputs[0].default_value = (.020, .030, .052, 1); e.inputs[1].default_value = 1.
    g.L.new(g.shader(air, b.outputs[0], e.outputs[0]), g.out.inputs[0]); return m


def mountains(c, cm, obj, camonly):
    """two rings of eroded ridges round the lake, each with its camera-only mirror copy under the ice"""
    for ring, (r0, r1, hmax, air, seed) in enumerate(((2300, 4300, 820, .10, 3), (4300, 8200, 1750, .32, 17))):
        seg, rows = 1500, 150; a, u = np.meshgrid(np.linspace(0, 2*pi, seg, endpoint=False), np.linspace(0, 1, rows)); r = r0+(r1-r0)*u; X, Y = r*np.cos(a), r*np.sin(a); P = np.stack([X, Y], -1).reshape(-1, 2)
        warp = np.stack([fbm(P, .0011, 3, seed+1), fbm(P, .0011, 3, seed+2)], -1)*700; Q = P+warp
        big = fbm(P, .00042, 3, seed+5).reshape(X.shape); rid = fbm(Q, .00085, 8, seed+7, True).reshape(X.shape); gul = fbm(Q, .0055, 5, seed+9, True).reshape(X.shape)
        prof = np.clip(u/.45, 0, 1)**1.25*np.clip((1-u)/.4, 0, 1)**.6; Z = hmax*prof*(.12+1.25*np.clip(big-.22, 0, 1))*(.30+1.35*rid)+hmax*.07*prof*(gul-.4)-12*(u < .01)-6
        i = np.arange(seg); F = np.concatenate([np.stack([j*seg+i, j*seg+(i+1) % seg, (j+1)*seg+(i+1) % seg, (j+1)*seg+i], -1) for j in range(rows-1)])
        me = mesh('Range', np.stack([X, Y, Z], -1).reshape(-1, 3), F); m = mountain_mat('Mountain %d' % ring, air)
        obj('Range%d' % ring, me, c, m); mo = obj('Range%d mirror' % ring, me, cm); mo.scale.z = -1; camonly(mo)


# ---------------------------------------------------------------- ice
def ice_material(keep=(2., -3.)):
    """black ice: a clear dark window. Snow lies in patches away from the action, frost feathers, skate-thin scratches, a faint skin of light."""
    m, g = new_mat('Black ice'); P = g.n('TexCoord').outputs['Object']; sp = g.n('SeparateXYZ'); g.L.new(P, sp.inputs[0])
    tr = g.n('BsdfTransparent'); tr.inputs[0].default_value = (.66, .74, .80, 1)
    # cloudy depth: the ice is not equally clear everywhere
    cl = g.noise(P, .16, 7, .62, .6); L_ = g.mix(g.ramp(cl, .35, .75), (.88, .93, .96), (.66, .75, .81)); g.L.new(L_, tr.inputs[0])
    n1, n1b, fine = g.noise(P, .075, 8, .6, .4), g.noise(P, .55, 9, .68), g.noise(P, 9., 6, .75)
    dx, dy = g.math('SUBTRACT', sp.outputs[0], keep[0]), g.math('SUBTRACT', sp.outputs[1], keep[1]); dist = g.math('SQRT', g.math('ADD', g.math('MULTIPLY', g.math('MULTIPLY', dx, dx), .45), g.math('MULTIPLY', dy, dy)))
    far = g.ramp(dist, 8., 26.); cover = g.math('ADD', g.math('MULTIPLY', n1, .72), g.math('MULTIPLY', n1b, .28)); th = g.ramp(far, 0., 1., .66, .545)
    snow = g.ramp(g.math('SUBTRACT', cover, th), 0., .035); edge = g.ramp(g.math('SUBTRACT', cover, th), -.09, .01, 0., .20)           # a hard drift edge with a thin dusting round it
    dust = g.math('MULTIPLY', edge, g.ramp(fine, .42, .62))
    def scratches(rot, dens, k):
        mp = g.n('Mapping'); mp.inputs['Scale'].default_value = (.25, 14., 1.); mp.inputs['Rotation'].default_value = (0, 0, radians(rot)); g.L.new(P, mp.inputs[0]); return g.ramp(g.noise(mp.outputs[0], 2.6, 10, .7), dens, dens+.05, 0., k)
    sc = g.math('MAXIMUM', scratches(28, .66, .10), scratches(-51, .69, .07))
    mask = g.math('MAXIMUM', g.math('MAXIMUM', snow, dust), sc); mask = g.math('ADD', mask, .012, True)
    wh = g.n('BsdfPrincipled'); wh.inputs['Base Color'].default_value = (.56, .62, .70, 1); wh.inputs['Roughness'].default_value = .8; wh.inputs['Specular IOR Level'].default_value = .3
    g.L.new(g.bump(cover, .6, 1.2, g.bump(fine, .5, .05)), wh.inputs['Normal'])
    # the skin of the ice: a weak real reflection, only strong at grazing angles, broken by ripples frozen into it
    gl = g.n('BsdfGlossy'); gl.inputs['Roughness'].default_value = .11; gl.inputs[0].default_value = (.8, .9, 1, 1); g.L.new(g.bump(g.noise(P, .8, 5, .55), .12, .3), gl.inputs['Normal'])
    fr = g.n('Fresnel'); fr.inputs[0].default_value = 1.25; skin = g.shader(g.math('MULTIPLY', fr.outputs[0], .13), tr.outputs[0], gl.outputs[0])
    g.L.new(g.shader(mask, skin, wh.outputs[0]), g.out.inputs[0]); return m


def inside_mat(name, dens=.6, col=(.62, .72, .80)):
    """white fracture inside the ice: lights up, casts nothing, thin and uneven"""
    m, g = new_mat(name); P = g.n('NewGeometry').outputs['Position']; d = g.n('BsdfDiffuse'); d.inputs[0].default_value = (*col, 1); t = g.n('BsdfTranslucent'); t.inputs[0].default_value = (*col, 1)
    ad = g.shader(.5, d.outputs[0], t.outputs[0]); tr = g.n('BsdfTransparent'); at = g.n('Attribute'); at.attribute_name = 'a'
    k = g.math('MULTIPLY', at.outputs['Fac'], g.ramp(g.noise(P, 2.2, 8, .72, .8), .38, .68)); g.L.new(g.shader(g.math('MULTIPLY', k, dens), tr.outputs[0], ad), g.out.inputs[0]); return m


def quiet(o):
    o.visible_shadow = False; o.visible_diffuse = False; o.visible_glossy = False; return o


def deep_ice(c, obj, hole=None, n=26, seed=21, span=44):
    """long fracture sheets that run down into the ice, with a bright hairline where they meet the surface, and columns of frozen bubbles"""
    q = random.Random(seed); V, F, A = [], [], []; LV, LF = [], []
    clear = lambda x, y: hole is None or math.hypot(x-hole[0], y-hole[1]) > hole[2]*1.45
    for i in range(n):
        x, y = q.uniform(-span, span)+4, q.uniform(-span*.45, span*.5)-3; a = q.choice((.35, 1.9, 2.7))+q.gauss(0, .25); D = q.uniform(.35, 1.5); lean = q.uniform(-.5, .5); k = q.randint(24, 80); prev = None
        for s in range(k):
            a += q.gauss(0, .10); x += cos(a)*.42; y += sin(a)*.42; nx, ny = -sin(a), cos(a); end = min(1, s/6, (k-1-s)/6); dd = D*(.55+.45*sin(s*.37+i)+.12*q.random()); b = len(V); ok = clear(x, y)
            for j in range(5): u = j/4; V.append((x+nx*(lean*dd*u+.06*sin(s*.9+j)), y+ny*(lean*dd*u+.06*cos(s*.7+j)), -.015-dd*u)); A.append(max(0, end)*(1-u)**1.2)
            w = .012*(.4+q.random())*(.3+end); lb = len(LV); LV += [(x+nx*w, y+ny*w, .004), (x-nx*w, y-ny*w, .004)]
            if prev is not None and ok: F += [(prev[0]+j, b+j, b+j+1, prev[0]+j+1) for j in range(4)]; LF.append((prev[1], prev[1]+1, lb+1, lb))
            prev = (b, lb) if ok else None
    me = mesh('Fracture sheets', V, F); at = me.attributes.new('a', 'FLOAT', 'POINT'); at.data.foreach_set('value', np.array(A, np.float32)); quiet(obj('Fracture sheets', me, c, inside_mat('Fracture sheet', .5)))
    me = mesh('Hairlines', LV, LF); at = me.attributes.new('a', 'FLOAT', 'POINT'); at.data.foreach_set('value', np.ones(len(LV), np.float32)); quiet(obj('Hairlines', me, c, inside_mat('Hairline', .8, (.75, .82, .9))))
    # bubbles: stacks of flat white discs, as methane freezes in lake ice
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=6, radius=1.); U = np.array([v.co[:] for v in bm.verts]); bmesh.ops.triangulate(bm, faces=bm.faces); T = np.array([[v.index for v in f.verts] for f in bm.faces]); bm.free()
    VV, FF, nn = [], [], 0
    for _ in range(46):
        cx, cy = q.uniform(-26, 30), q.uniform(-15, 9)
        if not clear(cx, cy): continue
        for _ in range(q.randint(5, 26)):
            x, y = cx+q.gauss(0, .7), cy+q.gauss(0, .7); r = min(.15, .02+q.expovariate(24)); z = -.05
            for _ in range(q.randint(1, 5)):
                z -= q.uniform(.05, .22); s = r*q.uniform(.6, 1.1); VV.append(U*np.array([s, s*q.uniform(.8, 1.1), s*.16])+np.array([x+q.gauss(0, .02), y+q.gauss(0, .02), z])); FF.append(T+nn); nn += len(U)
    m, g = new_mat('Bubbles'); d = g.n('BsdfPrincipled'); d.inputs['Base Color'].default_value = (.55, .64, .72, 1); d.inputs['Roughness'].default_value = .3; tr = g.n('BsdfTransparent'); lw = g.n('LayerWeight'); lw.inputs[0].default_value = .45
    g.L.new(g.shader(g.ramp(lw.outputs['Facing'], 0., 1., .05, .32), tr.outputs[0], d.outputs[0]), g.out.inputs[0]); quiet(obj('Bubbles', mesh('Bubbles', np.concatenate(VV), np.concatenate(FF)), c, m))


def broken_ice(name='Shard ice', white=.45):
    """a broken plate: clear ice with white crushed zones, veins and frosted chipped edges"""
    m, g = new_mat(name); P = g.n('TexCoord').outputs['Object']; gl = g.n('BsdfPrincipled'); gl.inputs['Base Color'].default_value = (.72, .86, .95, 1); gl.inputs['Transmission Weight'].default_value = 1.; gl.inputs['IOR'].default_value = 1.31
    n1, n2 = g.noise(P, 2.4, 10, .7, 1.2), g.noise(P, 14., 6, .7); g.L.new(g.ramp(n1, .3, .7, .04, .35), gl.inputs['Roughness']); g.L.new(g.bump(n1, .35, .12, g.bump(n2, .25, .02)), gl.inputs['Normal'])
    wh = g.n('BsdfPrincipled'); wh.inputs['Base Color'].default_value = (.66, .74, .82, 1); wh.inputs['Roughness'].default_value = .6; wh.inputs['Subsurface Weight'].default_value = .4; wh.inputs['Subsurface Radius'].default_value = (.1, .2, .3)
    vo = g.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = 2.2; g.L.new(P, vo.inputs['Vector']); vein = g.ramp(vo.outputs['Distance'], .035, .0)
    pt = g.ramp(g.n('NewGeometry').outputs['Pointiness'], .52, .60); k = g.math('MAXIMUM', g.math('MAXIMUM', g.math('MULTIPLY', vein, .7), pt), g.ramp(n1, .66-white*.25, .80-white*.25))
    g.L.new(g.shader(g.math('MULTIPLY', k, .9), gl.outputs[0], wh.outputs[0]), g.out.inputs[0]); return m


def chip(o, s):
    """thickness and chipped edges for a convex shard"""
    b = o.modifiers.new('chip', 'BEVEL'); b.width = .05*s; b.segments = 2; b.limit_method = 'ANGLE'; b.angle_limit = radians(25); return o


def torn(n, r, seed, k=.22):
    """a broken outline: big bites and small chips, no repeat"""
    a = np.linspace(0, 2*pi, n, endpoint=False); c = np.stack([np.cos(a)+3, np.sin(a)+3], -1); return r*(1+k*2*(fbm(c, 1.5, 2, seed)-.5)+k*.8*(fbm(c, 7., 3, seed+3, True)-.35))


def wet_rim(c, obj, cx, cy, r, seed=9):
    """water that ran over the edge and lies on the ice round the hole"""
    n = 160; a = np.linspace(0, 2*pi, n, endpoint=False); i = np.arange(n); inn, out = r*.92, torn(n, r*1.62, seed, .20)
    V = np.concatenate([np.stack([cx+inn*np.cos(a), cy+inn*np.sin(a), np.full(n, .010)], -1), np.stack([cx+out*np.cos(a), cy+out*np.sin(a), np.full(n, .006)], -1)]); F = np.stack([i, (i+1) % n, n+(i+1) % n, n+i], -1)
    m, g = new_mat('Wet rim'); P = g.n('NewGeometry').outputs['Position']; gl = g.n('BsdfGlossy'); gl.inputs['Roughness'].default_value = .03; g.L.new(g.bump(g.noise(P, 1.6, 4, .5), .25, .1), gl.inputs['Normal']); tr = g.n('BsdfTransparent'); tr.inputs[0].default_value = (.7, .78, .84, 1)
    fr = g.n('Fresnel'); fr.inputs[0].default_value = 1.33; g.L.new(g.shader(g.math('ADD', fr.outputs[0], .05), tr.outputs[0], gl.outputs[0]), g.out.inputs[0]); o = obj('Wet rim', mesh('Wet rim', V, F), c, m); o.visible_shadow = False; return o
