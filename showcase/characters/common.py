# Shared helpers for Sam's seven characters. Runs inside upgrade.py (--extra) through each character's own file.
import os
# Takes the proven helpers from the vampire (raw, block, sheet, tubes, gem, wrap, hair blades) and the Gaoler (chain, spikes, iron, crease).
from mathutils import Euler
from math import exp as exp_
VAILR = Path(os.environ.get('VAILREPO', '/tmp/work/vail'))
VP = VAILR/'showcase/lastbow/film/vampire.py'; src_ = VP.read_text(encoding='utf8'); cut_ = lambda a, b: src_[src_.index(a):src_.index(b, src_.index(a))]
exec(compile(cut_('# The vampire', '# ---- head').replace("Path(opt('--extra')).resolve().parent/'tex'", 'VP.parent/"tex"'), 'vampire.py', 'exec'))
exec(compile(cut_('def box_loop', 'for s_, a in'), 'vampire-body', 'exec'))
GP = VAILR/'showcase/villains/gaoler/film/gaoler.py'; gsrc = GP.read_text(encoding='utf8'); gcut = lambda a, b: gsrc[gsrc.index(a):gsrc.index(b, gsrc.index(a))]
exec(compile(gcut('def crease', '# ---- materials'), 'g1', 'exec')); exec(compile(gcut('def iron', 'def rag'), 'g2', 'exec')); exec(compile(gcut('def rag', 'def bonem'), 'g3', 'exec'))
exec(compile(gcut('def spike(', 'def skull_'), 'g4', 'exec')); exec(compile(gcut('def bonem', 'face, skin, ironm'), 'g5', 'exec')); exec(compile(gcut('def skull_', 'def ragged'), 'g6', 'exec'))
exec(compile(cut_('HC, HR', 'for i in range(30): a'), 'hair', 'exec'))
q = random.Random(int(os.environ.get('SEED', '11')))
def L(h, k=1.):
    """sRGB hex to linear colour"""
    return tuple(k*(int(h[i:i+2], 16)/255)**2.2 for i in (1, 3, 5))
# ------------------------------------------------------------------ materials ('print' keeps upgrade.py's hands off)
def leather(name, c, hi, rough=.46, grain=60, coat=.12):
    k = N(name+' print'); B = k.b.inputs; v = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value = grain; k.l(k.coord(), v.inputs['Vector']); gr = k.ramp(v.outputs['Distance'], 0, .10)
    big, mid = k.noise(1.4, 6, rough=.6), k.noise(6, 7, rough=.68); col = k.mix(k.ramp(big, .35, .70), tuple(x*.62 for x in c), c)
    wear = k.math('MULTIPLY', k.edge(.03), k.ramp(k.noise(14, 7, rough=.7), .40, .62)); col = k.mix(k.math('MULTIPLY', wear, .85), col, hi)
    col = k.mix(k.math('MULTIPLY', crease(k, .18, .35, .95), .75), col, tuple(x*.35 for x in c)); k.l(col, B['Base Color'])
    k.l(k.math('ADD', rough-.12, k.math('MULTIPLY', k.ramp(mid, .3, .7), .26)), B['Roughness']); B['Specular IOR Level'].default_value = .5; B['Coat Weight'].default_value = coat; B['Coat Roughness'].default_value = .35
    k.l(k.bump(gr, .22, .006, k.bump(mid, .32, .02, k.bump(k.noise(2.5, 5, rough=.6), .30, .06))), B['Normal']); return k.m
def twill(name, c, hi, rough=.9, sheen=.25, scale=55):
    """woven cotton: diagonal twill, soft folds, worn lighter on edges"""
    k = N(name+' print'); B = k.b.inputs; tw = k.n('TexWave', wave_type='BANDS', bands_direction='DIAGONAL'); tw.inputs['Scale'].default_value = scale; tw.inputs['Distortion'].default_value = .8; k.l(k.coord(), tw.inputs['Vector'])
    big, fine = k.noise(1.3, 7, rough=.62), k.noise(40, 5, rough=.7); col = k.mix(k.ramp(big, .32, .70), tuple(x*.6 for x in c), c)
    wear = k.math('MULTIPLY', k.edge(.035), k.ramp(k.noise(11, 7, rough=.7), .38, .62)); col = k.mix(k.math('MULTIPLY', wear, .75), col, hi)
    col = k.mix(k.math('MULTIPLY', crease(k, .2, .35, .95), .7), col, tuple(x*.35 for x in c)); k.l(col, B['Base Color']); B['Roughness'].default_value = rough; B['Sheen Weight'].default_value = sheen; B['Sheen Roughness'].default_value = .5; B['Specular IOR Level'].default_value = .3
    mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (1.4, 1.4, .7); k.l(k.coord(), mp.inputs[0]); folds = k.noise(2.2, 5, mp.outputs[0], .55)
    k.l(k.bump(tw.outputs['Fac'], .30, .004, k.bump(fine, .25, .006, k.bump(folds, .55, .12))), B['Normal']); return k.m
def knit(name, c, hi, rib=28):
    """ribbed knit: vertical ribs, fuzzy sheen"""
    k = N(name+' print'); B = k.b.inputs; uv = k.n('UVMap').outputs[0]; s = k.n('SeparateXYZ'); k.l(uv, s.inputs[0]); w = k.n('TexWave', wave_type='BANDS', bands_direction='X'); w.inputs['Scale'].default_value = rib; w.inputs['Distortion'].default_value = .4; k.l(uv, w.inputs['Vector'])
    st = k.noise(90, 4, rough=.7); col = k.mix(k.ramp(k.noise(2, 6, rough=.6), .3, .7), tuple(x*.6 for x in c), c); col = k.mix(k.math('MULTIPLY', k.ramp(w.outputs['Fac'], .6, 1), .5), col, hi)
    col = k.mix(k.math('MULTIPLY', crease(k, .15, .35, .95), .7), col, tuple(x*.3 for x in c)); k.l(col, B['Base Color']); B['Roughness'].default_value = .96; B['Sheen Weight'].default_value = .35; B['Sheen Roughness'].default_value = .4; B['Specular IOR Level'].default_value = .2
    k.l(k.bump(w.outputs['Fac'], .55, .012, k.bump(st, .35, .004, k.bump(k.noise(3, 5), .35, .05))), B['Normal']); return k.m
def furm(name, root, tip):
    """fur fibres: dark root, lighter tip, glossy sheen along the strand"""
    k = N(name+' print'); B = k.b.inputs; uv = k.n('UVMap').outputs[0]; s = k.n('SeparateXYZ'); k.l(uv, s.inputs[0]); c = k.mix(k.ramp(s.outputs[1], .05, 1.0), root, tip)
    c = k.mix(k.math('MULTIPLY', k.ramp(k.noise(6, 5), .35, .7), .5), c, tuple(x*.55 for x in tip)); k.l(c, B['Base Color']); B['Roughness'].default_value = .42; B['Specular IOR Level'].default_value = .5; B['Anisotropic'].default_value = .6; B['Sheen Weight'].default_value = .5; return k.m
def steel(name, c=(.55, .56, .60), rough=.22):
    k = N(name+' print'); B = k.b.inputs; B['Metallic'].default_value = 1; mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (60, 3, 3); k.l(k.coord(), mp.inputs[0]); sc = k.noise(1, 5, mp.outputs[0], .7)
    k.l(k.mix(k.ramp(k.noise(8, 6), .3, .7), tuple(x*.75 for x in c), c), B['Base Color']); k.l(k.math('ADD', rough, k.math('MULTIPLY', k.ramp(sc, .4, .7), .14)), B['Roughness']); k.l(k.bump(sc, .12, .004, k.bump(k.noise(30, 6), .1, .003)), B['Normal']); return k.m
def glow(name, c, e=3., base=None):
    k = N(name+' print'); B = k.b.inputs; B['Base Color'].default_value = (*(base or c), 1); B['Emission Color'].default_value = (*c, 1); B['Emission Strength'].default_value = e; B['Roughness'].default_value = .3; return k.m
def skinm(name, c):
    k = N(name+' print'); B = k.b.inputs; k.l(k.mix(k.ramp(k.noise(3.2, 5), .3, .7), tuple(x*.9 for x in c), c), B['Base Color']); B['Roughness'].default_value = .5; B['Subsurface Weight'].default_value = .18; B['Subsurface Radius'].default_value = (.10, .04, .02); B['Subsurface Scale'].default_value = .2
    k.l(k.bump(k.noise(120, 4, rough=.6), .12, .004), B['Normal']); return k.m
def glossy(name, c, rough=.25, metal=0., coat=0.):
    m = tint(name+' print', c, rough, metal); b = m.node_tree.nodes['Principled BSDF'].inputs; b['Coat Weight'].default_value = coat; return m
# ------------------------------------------------------------------ shapes
def superhead(name, par, mat, a=.60, b=.56, c=.60, cz=.62, n=3.0, nu=96, nv=64):
    """a rounded block head, like a soft cube"""
    v, f = [], []
    for j in range(nv+1):
        th = pi*j/nv
        for i in range(nu):
            ph = 2*pi*i/nu; d = Vector((sin(th)*sin(ph), -sin(th)*cos(ph), cos(th))); r = (abs(d.x/a)**n+abs(d.y/b)**n+abs(d.z/c)**n)**(-1/n); v.append(Vector((0, 0, cz))+d*r)
    f = [(j*nu+i, j*nu+(i+1) % nu, (j+1)*nu+(i+1) % nu, (j+1)*nu+i) for j in range(nv) for i in range(nu)]
    o = raw(name, par, v, f, [mat]); return o
def strands(name, par, paths, mat, n=5):
    """tapered fibres with a root to tip UV, for fur and loose hair. paths: [[(Vector, r), ...], ...]"""
    V_, F_, U_ = [], [], []
    for P in paths:
        k0 = len(V_); side = None; m = len(P)
        for i, (p, r) in enumerate(P):
            d = (P[min(i+1, m-1)][0]-P[max(i-1, 0)][0]).normalized(); side = (d.orthogonal() if side is None else side-d*side.dot(d)).normalized(); bb = d.cross(side)
            for j in range(n): V_.append(p+(side*cos(2*pi*j/n)+bb*sin(2*pi*j/n))*r); U_.append((j/n, i/(m-1)))
        F_ += [(k0+i*n+j, k0+i*n+(j+1) % n, k0+(i+1)*n+(j+1) % n, k0+(i+1)*n+j) for i in range(m-1) for j in range(n)]
    return raw(name, par, V_, F_, [mat], True, U_)
def fibre(root, dirs, length, r0, segs=6, curl=Vector((0, 0, 0)), droop=.0):
    """one fibre path from a root along dir, with curl and a little gravity"""
    d = dirs.normalized(); P = []
    for i in range(segs+1):
        t = i/segs; P.append((root+d*length*t+curl*t*t+Vector((0, 0, -droop*t*t)), r0*(1-t)**1.15+.0012))
    return P
def ribbon(name, par, pts, width, mat, th=.03, nu=10, nv=40, wav=.0, twist=0., lining=None, end=None):
    """a strip of cloth along a path (Catmull-Rom), width across, lying flat to 'up' vectors"""
    P = [Vector(p) for p in pts]
    def cr(t):
        t = min(max(t, 0), 1)*(len(P)-1); i = min(int(t), len(P)-2); u = t-i; p0, p1, p2, p3 = P[max(i-1, 0)], P[i], P[i+1], P[min(i+2, len(P)-1)]
        return .5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3)
    def f(u, v):
        p = cr(v); d = (cr(v+.01)-cr(v-.01)).normalized(); s = d.cross(Vector((0, 1, 0)) if abs(d.y) < .9 else Vector((1, 0, 0))).normalized(); s = s*cos(twist*v)+d.cross(s)*sin(twist*v); nn = d.cross(s)
        w = width*(1-.25*v)*(1 if end is None else end(u, v)); return tuple(p+s*w*(u-.5)+nn*wav*sin(9*u+7*v)*v)
    return sheet(name, par, f, nu, nv, mat, th, lining)
def buckle(name, par, c, w, h, mat, r=.022, prong=True, ax='y'):
    """square frame buckle facing -Y with a prong"""
    c = Vector(c); x0, x1, z0, z1 = -w/2, w/2, -h/2, h/2; P = []
    for (a, b), (cc, dd) in zip([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], [(x1, z0), (x1, z1), (x0, z1), (x0, z0)]):
        P += [Vector((a+(cc-a)*t, 0, b+(dd-b)*t)) for t in np.linspace(0, 1, 8)[:-1]]
    P.append(P[0]); tubes(name, par, [[(c+p, r) for p in P]], mat, 8)
    if prong: tubes(name+' prong', par, [[(c+Vector((x0+.01, -.01, 0)), r*.7), (c+Vector((x1*.6, -.025, 0)), r*.6)]], mat, 6)
def stitches(name, par, pts, mat, gap=.055, ln=.03, r=.0055):
    P = [Vector(p) for p in pts]; out = []; acc = 0.
    for a, b in zip(P, P[1:]):
        d = (b-a); l = d.length; d.normalize(); s = acc
        while s < l: out.append([(a+d*s, r), (a+d*min(l, s+ln), r)]); s += gap
        acc = s-l
    return tubes(name, par, out, mat, 5)
def extrude(name, par, outline, th, mat, M, bev=.02, seg=3):
    """flat outline (x, y) extruded th along z, bevelled, placed by matrix M"""
    bm = bmesh.new(); vs = [bm.verts.new((x, y, -th/2)) for x, y in outline]; fa = bm.faces.new(vs); bmesh.ops.recalc_face_normals(bm, faces=[fa])
    r = bmesh.ops.extrude_face_region(bm, geom=[fa]); top = [e for e in r['geom'] if isinstance(e, bmesh.types.BMVert)]; bmesh.ops.translate(bm, verts=top, vec=(0, 0, th))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bev, segments=seg, profile=.5, affect='EDGES', clamp_overlap=True)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); bm.transform(M); v = [p.co.copy() for p in bm.verts]; bm.verts.index_update(); f = [[p.index for p in g.verts] for g in bm.faces]; bm.free()
    o = raw(name, par, v, f, [mat], False); w = o.modifiers.new('Normals', 'WEIGHTED_NORMAL'); w.keep_sharp = True; o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons)); return o
def frame(p0, p1, up=Vector((0, 1, 0))):
    """matrix whose x runs from p0 towards p1 and whose z is 'up' (the flat face normal)"""
    x = (Vector(p1)-Vector(p0)).normalized(); z = (up-x*up.dot(x)).normalized(); y = z.cross(x); M = Matrix((x, y, z)).transposed().to_4x4(); M.translation = Vector(p0); return M
def lathe(name, par, prof, M, mat, n=24):
    """surface of revolution along local x: prof [(x, r)]"""
    v = [M @ Vector((x, r*cos(2*pi*j/n), r*sin(2*pi*j/n))) for x, r in prof for j in range(n)]; m = len(prof)
    return raw(name, par, v, [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(m-1) for j in range(n)], [mat])
def lock_mesh(name, par, mat, key=0):
    V_, U_, F_ = [], [], []
    for v, u, f in LOCK[key]: n0 = len(V_); V_ += v; U_ += u; F_ += [tuple(i+n0 for i in g) for g in f]
    LOCK[key] = []; return raw(name, par, V_, F_, [mat], True, U_)
for o in meshes(): bpy.data.objects.remove(o)
def cloth_tube(name, par, loop, z0, z1, gfun, mat, n=140, nv=60, th=.035, rep=2, lining=None):
    """a tube of cloth around a limb whose offset gfun(u, v) carries soft folds, so folds are in the surface, not stuck on"""
    return sheet(name, par, lambda u, v: (lambda x, y: (x, y, z0+(z1-z0)*v))(*loop(u, gfun(u, v))), n, nv, mat, th, lining, (rep, 1))
def soft(x, a, b):
    t = min(1, max(0, (x-a)/(b-a))); return t*t*(3-2*t)
def lock_ribbon(name, par, pts, w, mat, seed=0):
    """a long lock of hair as a soft ribbon that lies over whatever it follows"""
    g = random.Random(seed); P = [Vector(p)+Vector((g.uniform(-.02, .02), g.uniform(-.02, .02), 0)) for p in pts]
    return ribbon(name, par, P, w, mat, .018, 6, 40, .02, g.uniform(-.6, .6), None, lambda u, v: (1-.85*v**1.6)*(1-.25*abs(2*u-1)))
