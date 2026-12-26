# Rough world for THE WARDEN: characters, props and sets. Metres, Z up, characters face -Y at yaw 0.
import bpy, bmesh, math, random, os
from math import radians, sin, cos, pi
from mathutils import Vector, Matrix, Euler, noise
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..')); U = .31
MATS = {}; COLS = {}; CUR = [None]
def mat(n, c=(.5, .5, .5), r=.7, m=0., e=0., nz=0.):
    if n in MATS: return MATS[n]
    M = bpy.data.materials.new(n); M.use_nodes = True; t = M.node_tree; b = t.nodes['Principled BSDF']; c = (*c, 1)
    b.inputs['Base Color'].default_value = c; b.inputs['Roughness'].default_value = r; b.inputs['Metallic'].default_value = m
    if e: b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = e
    if nz:
        g = t.nodes.new('ShaderNodeTexCoord'); x = t.nodes.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value = nz; x.inputs['Detail'].default_value = 6; y = t.nodes.new('ShaderNodeMix'); y.data_type = 'RGBA'
        y.inputs[6].default_value = [k*.55 for k in c[:3]]+[1]; y.inputs[7].default_value = [min(1, k*1.35) for k in c[:3]]+[1]
        t.links.new(g.outputs['Object'], x.inputs['Vector']); t.links.new(x.outputs['Fac'], y.inputs[0]); t.links.new(y.outputs[2], b.inputs['Base Color'])
    MATS[n] = M; return M
def col(n):
    if n not in COLS: COLS[n] = bpy.data.collections.new(n); bpy.context.scene.collection.children.link(COLS[n])
    CUR[0] = COLS[n]; return COLS[n]
def add(o, loc=(0, 0, 0), rot=(0, 0, 0), par=None):
    CUR[0].objects.link(o); o.location = loc; o.rotation_euler = [radians(a) for a in rot]
    if par: o.parent = par
    return o
def empty(n, loc=(0, 0, 0), par=None): return add(bpy.data.objects.new(n, None), loc, par=par)
def mesh(n, bm, m, smooth=False):
    me = bpy.data.meshes.new(n); bm.to_mesh(me); bm.free()
    for k in (m if isinstance(m, (list, tuple)) else [m]): me.materials.append(k)
    if smooth: me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
    return bpy.data.objects.new(n, me)
def box(n, s, loc, m, bev=0., rot=(0, 0, 0), par=None):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=s, verts=bm.verts)
    if bev: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bev, segments=3, profile=.5, affect='EDGES')
    return add(mesh(n, bm, m, bool(bev)), loc, rot, par)
def cyl(n, r, h, loc, m, seg=24, r2=None, rot=(0, 0, 0), par=None, cap=True):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=cap, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h); return add(mesh(n, bm, m, True), loc, rot, par)
def ball(n, r, loc, m, s=(1, 1, 1), par=None, seg=16, rot=(0, 0, 0)):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg//2+2, radius=r); bmesh.ops.scale(bm, vec=s, verts=bm.verts); return add(mesh(n, bm, m, True), loc, rot, par)
def rock(n, s, loc, m, seed=0, par=None, rot=(0, 0, 0), j=.09):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.13, segments=1, affect='EDGES'); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=1)
    for v in bm.verts: v.co += noise.noise_vector(v.co*1.9+Vector((seed*7.3, seed, 0)))*j*2
    bmesh.ops.scale(bm, vec=s, verts=bm.verts); return add(mesh(n, bm, m), loc, rot, par)
def tube(n, pts, r, m, par=None, cyc=False):
    c = bpy.data.curves.new(n, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 3; s = c.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u = cyc
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    c.materials.append(m); return add(bpy.data.objects.new(n, c), par=par)
def lamp(n, k, loc, e, c=(1, 1, 1), size=1., rot=(0, 0, 0), par=None, spot=60):
    l = bpy.data.lights.new(n, k); l.energy = e; l.color = c
    if k == 'AREA': l.size = size
    elif k == 'SUN': l.angle = radians(size)
    else: l.shadow_soft_size = size
    if k == 'POINT': l.specular_factor = .25
    if k == 'SPOT': l.spot_size = radians(spot); l.spot_blend = .6
    return add(bpy.data.objects.new(n, l), loc, rot, par)
def text(n, s, size, loc, m, rot=(90, 0, 0), par=None):
    c = bpy.data.curves.new(n, 'FONT'); c.body = s; c.size = size; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = size*.01; c.materials.append(m); return add(bpy.data.objects.new(n, c), loc, rot, par)
def many(n, items, m, par=None):
    """items: (size, loc, material index) boxes merged in one mesh"""
    import numpy as np
    C = np.array([(x, y, z) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)]); F = np.array([(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); N = len(items)
    S_ = np.array([i[0] for i in items], float); L_ = np.array([tuple(i[1]) for i in items], float); v = (C[None]*S_[:, None]+L_[:, None]).reshape(-1, 3); f = (F[None]+8*np.arange(N)[:, None, None]).ravel()
    me = bpy.data.meshes.new(n); me.vertices.add(8*N); me.vertices.foreach_set('co', v.ravel()); me.loops.add(24*N); me.loops.foreach_set('vertex_index', f); me.polygons.add(6*N); me.polygons.foreach_set('loop_start', np.arange(6*N)*4)
    for k in (m if isinstance(m, (list, tuple)) else [m]): me.materials.append(k)
    me.polygons.foreach_set('material_index', np.repeat([i[2] for i in items], 6)); me.update(calc_edges=True); return add(bpy.data.objects.new(n, me), par=par)
def oval(w, h, gap=0.):
    """points of an oval link in XZ, straight sides and round ends. gap: metres of opening, right side"""
    R = w/2; H = h/2-R; P = [(R, 0, H*k/6) for k in range(7)]+[(R*cos(pi*k/14), 0, H+R*sin(pi*k/14)) for k in range(1, 15)]+[(-R, 0, H-2*H*k/12) for k in range(1, 13)]+[(-R*cos(pi*k/14), 0, -H-R*sin(pi*k/14)) for k in range(1, 15)]+[(R, 0, -H+H*k/6) for k in range(1, 7)]
    if gap: P = [p for p in P if not (p[0] > R*.99 and abs(p[2]) < gap*.5)]; P = [(R, 0, gap/2)]+P+[(R*1.02, 0, -gap/2)]
    return P
def chain(n, a, b, L, sag, m, par=None):
    a, b = Vector(a), Vector(b); d = (b-a).length; N = max(2, int(d/(L*.72))); bm = bmesh.new()
    P = [a.lerp(b, i/N)-Vector((0, 0, sag*4*(i/N)*(1-i/N))) for i in range(N+1)]
    for i in range(N):
        t = (P[i+1]-P[i]).normalized(); q = t.to_track_quat('X', 'Z').to_matrix().to_4x4(); M = Matrix.Translation((P[i]+P[i+1])/2) @ q @ Matrix.Rotation(radians(90*(i % 2)), 4, 'X'); R = []
        for j in range(14):
            g = 2*pi*j/14; c = Vector((cos(g)*L*.42, sin(g)*L*.25, 0)); o = Vector((cos(g), sin(g), 0)); R.append([bm.verts.new(M @ (c+(o*cos(h)+Vector((0, 0, 1))*sin(h))*L*.085)) for h in [2*pi*k/6 for k in range(6)]])
        for j in range(14):
            for k in range(6): bm.faces.new((R[j][k], R[(j+1) % 14][k], R[(j+1) % 14][(k+1) % 6], R[j][(k+1) % 6]))
    return add(mesh(n, bm, m, True), par=par)

# ---------------------------------------------------------------- characters
P0 = dict(al=(0, 4, 8), ar=(0, 4, 8), ll=(0, 0, 0), lr=(0, 0, 0), t=(0, 0, 0), h=(0, 0, 0), up=None, pitch=0, roll=0, gr=0, fd=0)
def ps(**k): d = dict(P0); d.update(k); return d
# arms and legs: forward swing, out to the side, bend. t and h: forward tilt, turn, side tilt. up: hip height when not standing
POSE = dict(
 stand=ps(), relaxed=ps(al=(6, 6, 20), ar=(-4, 6, 16), lr=(4, 3, 4), h=(6, 0, 0)), down=ps(al=(4, 3, 10), ar=(4, 3, 10), t=(4, 0, 0), h=(26, 0, 0)), up=ps(h=(-32, 0, 0), t=(-6, 0, 0)),
 armsup=ps(al=(165, 22, 12), ar=(165, 22, 12), ll=(0, 14, 0), lr=(0, 14, 0), t=(-5, 0, 0), h=(-22, 0, 0)), strain=ps(al=(150, 26, 34), ar=(150, 26, 34), ll=(12, 14, 22), lr=(12, 14, 22), t=(4, 0, 0), h=(-14, 0, 0)),
 open=ps(ar=(66, 0, 22), h=(20, 0, 0)), show=ps(ar=(80, 0, 30), h=(24, 0, 0)), phone=ps(ar=(58, -8, 62), h=(24, 0, 0)), film=ps(ar=(110, 0, 40), h=(-8, 0, 0)), clap=ps(al=(75, -14, 40), ar=(75, -14, 40)),
 mop=ps(al=(52, -16, 30), ar=(38, -14, 44), t=(16, 0, 0), h=(18, 0, 0), ll=(12, 4, 6), lr=(-10, 4, 6)), sit=ps(ll=(88, 4, 88), lr=(88, 4, 88), up=.47, al=(28, 2, 30), ar=(28, 2, 30)),
 sleep=ps(ll=(88, 4, 88), lr=(88, 4, 88), up=.47, al=(48, -4, 50), ar=(48, -4, 50), t=(20, 0, 0), h=(38, 0, 12)), sitphone=ps(ll=(88, 4, 88), lr=(88, 4, 88), up=.47, al=(30, 0, 40), ar=(52, -10, 66), h=(26, 0, 0)),
 hook=ps(al=(56, -10, 34), ar=(60, -10, 34), t=(8, 0, 0), h=(24, 0, 0)), tap=ps(ar=(78, 0, 46), h=(10, 0, 0)), reach=ps(ar=(84, 0, 6), t=(6, 0, 0)), scrape=ps(ar=(-16, 10, 10), h=(8, 0, 0)),
 point=ps(ar=(88, 6, 0)), radio=ps(al=(40, -20, 118), h=(6, 0, 0)), hips=ps(al=(-10, 34, 74), ar=(-10, 34, 74)), cross=ps(al=(42, -26, 96), ar=(42, -26, 96)),
 brace=ps(al=(96, 8, 14), ar=(96, 8, 14), ll=(24, 4, 18), lr=(-22, 6, 6), t=(12, 0, 0), h=(4, 0, 0)), crouch=ps(ll=(78, 10, 112), lr=(66, 10, 112), t=(24, 0, 0), al=(40, 0, 30), ar=(56, 0, 20), h=(6, 0, 0)),
 kneel=ps(ll=(84, 4, 92), lr=(6, 4, 92), t=(8, 0, 0), al=(22, 0, 30), ar=(30, 0, 30), h=(16, 0, 0)), press=ps(ll=(84, 6, 92), lr=(2, 6, 92), t=(20, 0, 0), al=(70, -14, 8), ar=(70, -14, 8), h=(20, 0, 0)),
 slump=ps(ll=(70, 6, 120), lr=(20, 6, 110), t=(34, 0, 0), al=(56, -14, 6), ar=(56, -14, 6), h=(44, 0, 6)), tapdown=ps(ll=(84, 4, 92), lr=(6, 4, 92), t=(30, 0, 0), ar=(58, 0, 10), al=(20, 0, 40), h=(12, 0, 0)),
 pull=ps(ll=(48, 10, 34), lr=(-6, 14, 24), t=(-26, 0, 0), al=(38, -16, 8), ar=(38, -16, 8), h=(26, 0, 0)), pullhard=ps(ll=(56, 12, 50), lr=(2, 16, 42), t=(-36, 0, 0), al=(14, -14, 48), ar=(14, -14, 48), h=(34, 0, 0)),
 dive=ps(up=.18, pitch=78, al=(160, 0, 6), ar=(160, 0, 6), ll=(-6, 4, 10), lr=(8, 4, 14), h=(-40, 0, 0)), crawl=ps(up=.36, pitch=66, al=(84, 4, 20), ar=(58, 4, 34), ll=(48, 6, 84), lr=(24, 6, 70), h=(-46, 0, 0)),
 hang=ps(up=.62, al=(172, 6, 10), ar=(172, 6, 10), ll=(16, 6, 30), lr=(-8, 6, 24), h=(-26, 0, 0)), fall=ps(up=.62, pitch=-34, al=(110, 50, 30), ar=(130, 40, 20), ll=(40, 10, 40), lr=(10, 10, 60)),
 slide=ps(up=.2, pitch=-62, al=(60, 50, 40), ar=(90, 50, 40), ll=(40, 8, 50), lr=(20, 8, 30), h=(30, 0, 0)), wide=ps(al=(20, 44, 20), ar=(20, 44, 20), ll=(16, 12, 24), lr=(16, 12, 24), h=(-12, 0, 0)),
 pulse=ps(ll=(84, 4, 92), lr=(6, 4, 92), t=(22, 0, 0), ar=(66, -8, 10), al=(50, 0, 50), h=(20, 0, 0)), float=ps(up=.62, al=(24, 34, 16), ar=(24, 34, 16), ll=(6, 6, 14), lr=(-4, 6, 22), h=(-10, 0, 0)))
SKIN = dict(Veil=(.55, .33, .21), Mira=(.58, .36, .24), Tess=(.47, .27, .17), Bram=(.17, .085, .05), Ines=(.36, .19, .115), Kit=(.62, .38, .25), Yuna=(.72, .49, .37))
KIT = dict(  # top, trousers, hair, scale
 Veil=((.035, .036, .04), (.03, .03, .032), (.012, .011, .012), 1.), Mira=((.62, .36, .035), (.045, .045, .05), (.012, .009, .009), .86), Tess=((.2, .022, .035), (.04, .035, .035), (.02, .013, .01), 1.02),
 Bram=((.62, .15, .02), (.05, .045, .04), (.012, .01, .01), 1.06), Ines=((.03, .08, .3), (.04, .045, .06), (.018, .011, .01), .97), Kit=((.72, .43, .02), (.05, .045, .04), (.03, .017, .012), 1.),
 Yuna=((.03, .15, .1), (.035, .05, .045), (.62, .64, .68), .96), Teen=((.02, .24, .26), (.03, .03, .03), (.02, .013, .01), .95), Judge=((.12, .12, .13), (.05, .05, .06), (.3, .3, .3), 1.))
class Char:
    def __init__(s, n):
        top, leg, hr, k = KIT[n]; s.n, s.k = n, k; sk = mat('skin'+n, SKIN.get(n, (.5, .3, .2)), .55); T = mat('top'+n, top, .85, nz=9); L = mat('leg'+n, leg, .9, nz=9); H = mat('hair'+n, hr, .5); B = mat('boot', (.02, .018, .016), .5); Y = mat('strip', (.75, .75, .7), .4, e=.25)
        col('C_'+n); s.root = empty(n); s.root.scale = (k,)*3; s.hip = empty(n+'hip', (0, 0, 2*U), s.root); s.tor = empty(n+'tor', (0, 0, 0), s.hip); s.J = {}
        box('torso', (2*U, .96*U, 2*U), (0, 0, U), T, .035, par=s.tor); crew = n in ('Tess', 'Bram', 'Ines', 'Kit', 'Yuna')
        if crew: box('strip', (2.02*U, .99*U, .1*U), (0, 0, .42*U), Y, .004, par=s.tor); box('radio', (.05, .05, .13), (.6*U, -.55*U, 1.5*U), B, .008, par=s.tor); box('belt', (2.03*U, 1.01*U, .16*U), (0, 0, .1*U), B, .006, par=s.tor)
        if n in ('Veil', 'Kit', 'Ines'): tube('collar', [(cos(a)*.62*U, sin(a)*.46*U, 0) for a in [2*pi*i/20 for i in range(20)]], .05, T, s.tor, True).location = (0, .02, 2.02*U)
        if n in ('Veil', 'Teen', 'Judge', 'Kit', 'Ines'): box('zip', (.035, .02, 1.8*U), (0, -.49*U, .95*U), mat('zipm', (.4, .4, .4), .35, .8), par=s.tor)
        if n == 'Veil': box('pocket', (1.3*U, .04, .5*U), (0, -.49*U, .42*U), mat('pocketm', (.05, .05, .055), .9), .012, par=s.tor); [tube('string', [(x*.24*U, -.52*U, 1.9*U), (x*.26*U, -.55*U, 1.3*U)], .009, Y, s.tor) for x in (-1, 1)]
        if n == 'Mira': cyl('neck', .6*U, .1, (0, 0, 2.05*U), T, par=s.tor); box('bag', (1.5*U, .5*U, 1.5*U), (0, .7*U, 1.1*U), mat('bag', (.03, .05, .12), .7), .03, par=s.tor)
        if n == 'Tess':
            for x in (-1, 1): box('pad', (.9*U, 1.05*U, .16*U), (x*1.45*U, 0, 2.03*U), mat('brass', (.5, .32, .1), .35, .9), .02, par=s.tor)
        if n == 'Yuna': box('med', (.8*U, .35*U, .7*U), (1.05*U, -.3*U, .1*U), mat('white', (.8, .8, .78), .7), .02, par=s.tor); tube('strap', [(-.9*U, -.52*U, 2*U), (.9*U, -.52*U, .4*U)], .018, MATS['white'], s.tor)
        for side, x in (('l', 1), ('r', -1)):
            a = empty(n+'a'+side, (x*1.5*U, 0, 1.75*U), s.tor); e = empty(n+'e'+side, (0, 0, -.8*U), a); s.J['a'+side], s.J['e'+side] = a, e
            box('upper', (.98*U, .96*U, 1.15*U), (0, 0, -.28*U), T, .035, par=a); ball('elbow', .47*U, (0, 0, 0), T, par=e); box('fore', (.96*U, .94*U, .62*U), (0, 0, -.3*U), T, .03, par=e); box('hand', (.86*U, .84*U, .55*U), (0, 0, -.8*U), sk, .045, par=e)
            if crew: box('cuff', (.985*U, .965*U, .1*U), (0, 0, -.35*U), Y, .004, par=e)
            if n == 'Veil' and side == 'l':
                for z in (-.62, -.74): tube('band', [(cos(q)*.5*U, sin(q)*.49*U, 0) for q in [2*pi*i/24 for i in range(24)]], .022, mat('red', (.55, .012, .012), .9), e, True).location = (0, 0, z*U)
            g = empty(n+'l'+side, (x*.5*U, 0, 0), s.hip); q = empty(n+'k'+side, (0, 0, -U), g); s.J['l'+side], s.J['k'+side] = g, q
            box('thigh', (.97*U, .95*U, 1.1*U), (0, 0, -.5*U), L, .03, par=g); ball('knee', .47*U, (0, 0, 0), L, par=q); box('shin', (.96*U, .94*U, .7*U), (0, 0, -.38*U), L, .03, par=q); box('boot', (.99*U, 1.15*U, .36*U), (0, -.08*U, -.82*U), B, .035, par=q)
        s.head = empty(n+'head', (0, 0, 2.05*U), s.tor); s.J['h'] = s.head; ball('skull', .62*U, (0, 0, .62*U), sk, (1, .97, 1), s.head, 24); s.mouth = None; s.hair(n, H)
        if n not in ('Veil', 'Mira'):
            K = mat('ink', (.01, .008, .008), .3); W = mat('eye', (.85, .85, .85), .3)
            for x in (-1, 1): ball('eye', .085*U, (x*.22*U, -.565*U, .68*U), K, (.8, .35, 1.3), s.head); ball('glint', .025*U, (x*.22*U+.006, -.6*U, .73*U), W, par=s.head); box('brow', (.2*U, .03*U, .045*U), (x*.22*U, -.575*U, .87*U), H if n != 'Bram' else K, rot=(0, x*6, 0), par=s.head)
            s.mouth = ball('mouth', .1*U, (0, -.585*U, .4*U), K, (1, .3, 1), s.head)
        s.sp = random.Random(n).random()*9
    def hair(s, n, H):
        h = s.head; r = random.Random(4)
        if n == 'Bram': ball('beard', .6*U, (0, -.06*U, .4*U), H, (.98, 1, .55), h); return
        cap = ball('cap', .68*U, (0, .05*U, .72*U), H, (1.03, 1.02, .98), h, 24)
        for v in cap.data.vertices:   # open the face
            if v.co.y < -.2*U and v.co.z < (.0 if n in ('Veil', 'Mira') else .24)*U: v.co.y *= .55; v.co.x *= .9
        if n in ('Veil', 'Teen', 'Judge', 'Yuna'):
            for i in range(90 if n == 'Veil' else 60):
                a = r.uniform(0, 2*pi); b = 1.35*r.random()**.6; d = Vector((sin(b)*cos(a), sin(b)*sin(a), cos(b))); q = d.to_track_quat('Z', 'Y').to_euler(); d2 = (d+Vector((r.uniform(-.5, .5), r.uniform(-.7, .1), r.uniform(-.5, .2)))).normalized(); o = cyl('spike', .21*U, .5*U, Vector((0, .05*U, .72*U))+d*.72*U, H, 7, .01, par=h); o.rotation_euler = d2.to_track_quat('Z', 'Y').to_euler()
        if n == 'Veil':
            for i in range(17): x = (i-8)*.075*U; cyl('fringe', .16*U, .6*U, (x, -.57*U*cos(x/U*1.15), .86*U+.04*r.random()), H, 7, .03, (186+6*r.random(), r.uniform(-12, 12), 0), h)
        if n == 'Mira':
            [cyl('fr', .1*U, .62*U, (i*.085*U, -.6*U*cos(i*.085*1.2), .8*U+(i % 3)*.008), H, 8, .055*U, (180-6, i*-.6, 0), h) for i in range(-7, 8)]; [cyl('sd', .11*U, 1.0*U, (x*(.62-.015*k)*U, (-.42+.13*k)*U, (.44-.01*(k % 2))*U), H, 8, .075*U, (180, x*4, 0), h) for x in (-1, 1) for k in range(8)]; ball('bobback', .74*U, (0, .14*U, .6*U), H, (1, .95, 1.05), h, 24); cyl('bobcut', .72*U, .5*U, (0, .12*U, .22*U), H, 24, .73*U, par=h)
            c = empty('clip', (.42*U, -.7*U, .98*U), h); ball('c', .06*U, (0, 0, 0), mat('seed', (.05, .02, .01)), (1, .5, 1), c)
            for i in range(10): a = 2*pi*i/10; ball('p', .06*U, (cos(a)*.12*U, .005, sin(a)*.12*U), mat('petal', (.9, .5, .02), .6), (1.1, .35, 1.1), c, 8)
        if n == 'Tess': ball('bun', .36*U, (0, .15*U, 1.5*U), H, par=h)
        if n == 'Ines':
            for i in range(9): ball('braid', .19*U*(1-.04*i), (.5*U, -.42*U-.012*i, (.3-.24*i)*U), H, (1, .8, .85), h, 10)
        if n == 'Kit':
            for i in range(60): a = r.uniform(0, 2*pi); b = r.uniform(0, 1.2); d = Vector((sin(b)*cos(a), sin(b)*sin(a), cos(b))); ball('curl', .16*U, Vector((0, .05*U, .74*U))+d*.66*U, H, par=h, seg=8)
            box('visor', (1.05*U, .2*U, .28*U), (0, -.66*U, 1.06*U), mat('visor', (.1, .5, .65), .1, e=.6), .02, (-12, 0, 0), h)
    def pose(s, p, t, talk=0., walk=None):
        """walk: distance travelled in metres"""
        J = s.J; b = sin(t*1.7+s.sp); r = lambda o, x, y, z: setattr(o, 'rotation_euler', (radians(x), radians(y), radians(z)))
        q = {k: (tuple(v) if isinstance(v, tuple) else v) for k, v in p.items()}
        if walk is not None:
            w = walk/(.42*s.k)*pi/2; run = p.get('run', 0); A = 30+18*run; sw = sin(w)
            q['ll'] = (A*sw, 0, 6+(30+46*run)*max(0, cos(w))); q['lr'] = (-A*sw, 0, 6+(30+46*run)*max(0, -cos(w))); q['up'] = None
            if not p.get('keep'): q['al'] = (-A*.8*sw, 4, 14+60*run); q['ar'] = (A*.8*sw, 4, 14+60*run); q['t'] = (4+12*run, 5*sw, 0)
        for d, x in (('l', 1), ('r', -1)):
            f, o, e = q['a'+d]; r(J['a'+d], -f-b*.8, -x*o, 0); r(J['e'+d], -e, 0, 0); f, o, e = q['l'+d]; r(J['l'+d], -f, -x*o, 0); r(J['k'+d], e, 0, 0)
        a, c, d = q['t']; r(s.tor, a+b*.7, d, c); a, c, d = q['h']; n = talk*(3.5*sin(t*9)+2*sin(t*5.3)); r(s.head, a+n, d+talk*2*sin(t*3.1), c+b*1.5)
        if q['up'] is None:
            f = lambda g: cos(radians(g[0]))*U+max(cos(radians(g[0]-g[2]))*U, .16); z = max(f(q['ll']), f(q['lr']))
        else: z = q['up']
        s.hip.location.z = z; r(s.hip, q.get('pitch', 0), q.get('roll', 0), 0)
        if s.mouth: s.mouth.scale = (1-.25*talk*abs(sin(t*11)), 1, .22+talk*.9*abs(sin(t*12.3)))
class Final(Char):
    """Veil.glb as shipped, with rough wrist bands and chest star"""
    def __init__(s):
        col('C_Warden'); s.n = 'Warden'; s.k = 1; s.sp = 0; s.mouth = None; old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(REPO, 'skills/vail/engine/models/Veil.glb')); new = [o for o in bpy.data.objects if o not in old]
        for o in new:
            for c in list(o.users_collection): c.objects.unlink(o)
            CUR[0].objects.link(o)
        g = lambda n: next(o for o in new if o.name.split('.')[0] == n); s.root = empty('Warden'); s.lift = empty('Wlift', par=s.root); s.lift.scale = (U,)*3; s.no = {}
        for o in new:
            if o.parent is None: o.parent = s.lift
        bpy.context.view_layer.update(); lo = min((o.matrix_world @ Vector(c)).z for o in new if o.type == 'MESH' for c in o.bound_box); s.base = -lo
        for k, n in dict(al='Arm_R', ar='Arm_L', ll='Leg_R', lr='Leg_L', h='Head', t='Torso').items(): o = g(n); o.rotation_mode = 'XYZ'; s.no[k] = (o, o.rotation_euler.copy())
        for k in ('al', 'ar'):
            q = s.no[k][0]; c = q.matrix_world.translation; e = [o for o in new if o.type == 'MESH' and q in rec(o)]; z = min((o.matrix_world @ Vector(v)).z for o in e for v in o.bound_box)
            w = add(bpy.data.objects.new('iron', bandmesh())); w.matrix_world = Matrix.Translation((c.x, c.y, z+.17)); w.parent = q; w.matrix_parent_inverse = q.matrix_world.inverted()
        h = s.no['t'][0]; st = tube('star', [(0, 0, -.16), (0, 0, .16)], .012, mat('star', (.5, .8, 1), e=9)); s.star = st
        for i in range(1, 4): a = i*pi/4; tube('star', [(-sin(a)*.09*(1+(i == 2)), 0, -cos(a)*.09), (sin(a)*.09*(1+(i == 2)), 0, cos(a)*.09)], .007, MATS['star'], st)
        st.location = (0, -.215, .98); st.parent = h; st.matrix_parent_inverse = h.matrix_world.inverted()
    def pose(s, p, t, talk=0., walk=None):
        for k, x in (('al', 1), ('ar', -1), ('ll', 1), ('lr', -1)):
            o, r0 = s.no[k]; f, a, e = p[k]; o.rotation_euler = (r0.x+radians(-f-e*.4*(k[0] == 'a')), r0.y+radians(-x*a), r0.z)
        for k in 'th': o, r0 = s.no[k]; a, c, d = p[k]; o.rotation_euler = (r0.x+radians(a+sin(t*1.6)*.8), r0.y+radians(d), r0.z+radians(c))
        s.lift.location.z = s.base+(0 if p['up'] is None else p['up']-2*U)
def rec(o):
    while o: yield o; o = o.parent
def bandmesh():
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=4, radius1=.245, radius2=.245, depth=.13, matrix=Matrix.Rotation(pi/4, 4, 'Z')); me = bpy.data.meshes.new('iron'); bm.to_mesh(me); bm.free(); me.materials.append(mat('ironband', (.12, .115, .11), .45, .9)); return me

# ---------------------------------------------------------------- props and sets
IRON = lambda: mat('iron', (.075, .06, .052), .6, .75, nz=6); RUST = lambda: mat('rust', (.2, .075, .03), .75, .35, nz=1.4); CONC = lambda: mat('concrete', (.17, .17, .172), .55, nz=.6); WET = lambda: mat('wet', (.075, .08, .088), .26, nz=.8); YEL = lambda: mat('rail', (.7, .4, .02), .45, nz=3); STEEL = lambda: mat('steel', (.42, .42, .43), .35, .9, nz=5); LIME = lambda: mat('lime', (.36, .33, .29), .9, nz=.012)
PROP = {}
def prop(n, f): col('P_'+n); e = empty(n); f(e); PROP[n] = e
def props():
    prop('link', lambda e: tube('l', oval(.115, .2, .022), .0165, mat('linkm', (.13, .105, .09), .45, .7, nz=30), e))
    def lunch(e): box('b', (.46, .13, .28), (0, 0, -.2), STEEL(), .03, par=e); tube('h', [(-.12, 0, -.06), (-.12, 0, 0), (.12, 0, 0), (.12, 0, -.06)], .011, STEEL(), e); ball('s', .024, (.12, -.068, -.24), mat('seed', (.05, .02, .01)), (1, .3, 1), e); [ball('p', .022, (.12+cos(i*pi/5)*.045, -.067, -.24+sin(i*pi/5)*.045), mat('petal', (.9, .5, .02), .6), (1.1, .2, 1.1), e, 8) for i in range(10)]
    prop('box', lunch)
    def pack(e): m = mat('pack', (.07, .065, .035), .95, nz=8); box('b', (.56, .3, .66), (0, 0, .33), m, .07, par=e); box('f', (.58, .33, .16), (0, 0, .62), m, .05, par=e); [box('p', (.12, .2, .3), (x*.32, 0, .2), m, .03, par=e) for x in (-1, 1)]; cyl('r', .08, .6, (0, 0, .74), mat('orange', (.85, .17, .01), .7), rot=(0, 90, 0), par=e)
    prop('pack', pack)
    prop('phone', lambda e: (box('b', (.13, .014, .26), (0, 0, 0), mat('black', (.01, .01, .01), .2), .006, par=e), box('s', (.115, .004, .24), (0, -.008, 0), mat('phone', (.12, .2, .32), .3, e=1.2), par=e), text('pt', '0.9 KG', .034, (0, -.012, .045), mat('amber', (1, .42, .03), e=5), par=e), text('pt', '2.1M views', .017, (0, -.012, -.02), mat('white2', (.8, .85, .9), e=1.2), par=e)))
    prop('glass', lambda e: (cyl('g', .04, .13, (0, 0, .065), mat('glass', (.6, .75, .8), .08), par=e), ))
    prop('bottle', lambda e: (cyl('b', .05, .24, (0, 0, .12), mat('bottle', (.05, .22, .3), .3), par=e), cyl('c', .03, .04, (0, 0, .26), STEEL(), par=e)))
    prop('mop', lambda e: (cyl('h', .018, 1.5, (0, 0, .75), mat('wood', (.3, .17, .08), .6), par=e), cyl('m', .16, .1, (0, 0, .05), mat('white', (.8, .8, .78), .7), r2=.06, par=e)))
    prop('coil', lambda e: [tube('c', [(cos(a)*.24, sin(a)*.24, 0) for a in [2*pi*i/28 for i in range(28)]], .024, mat('orange', (.85, .17, .01), .7), e, True).__setattr__('location', (0, 0, .03+.045*k)) for k in range(5)])
    prop('badrope', lambda e: (tube('a', [(-.35, 0, 0), (-.12, 0, .1), (0, 0, .16)], .026, mat('orange', (.85, .17, .01), .7), e), tube('b', [(.35, 0, 0), (.12, 0, .1), (.02, 0, .15)], .026, MATS['orange'], e), [tube('c', [(-.03+.012*i, 0, .15), (.02+.01*i, .03*(i % 3-1), .21+.01*i)], .005, mat('rot', (.05, .04, .03)), e) for i in range(6)]))
    def dron(e): m = mat('black', (.01, .01, .01), .2); box('b', (.4, .3, .13), (0, 0, 0), m, .04, par=e); ball('c', .07, (0, -.12, -.1), m, par=e); ball('l', .025, (0, -.185, -.1), mat('redled', (1, .05, .02), e=6), par=e); [(tube('a', [(0, 0, 0), (x*.34, y*.3, .05)], .02, m, e), cyl('r', .2, .008, (x*.34, y*.3, .08), mat('rotor', (.12, .12, .13), .5), par=e)) for x in (-1, 1) for y in (-1, 1)]
    for i in range(3): prop('drone%d' % i, dron)
    def beast(e):
        m = mat('pearl', (.55, .56, .6), .22, .25, nz=3); g = mat('gill', (.55, .12, .1), .6)
        for i in range(7): ball('s', .5-.05*abs(i-2), (0, i*.36-.9, .42), m, (1.15, .62, .62), e, 20)
        ball('h', .3, (0, -1.35, .34), m, (1, .9, .7), e); [ball('g', .1, (x*.27, -1.15+j*.12, .25), g, (.5, .5, 1.2), e, 8) for x in (-1, 1) for j in range(3)]
        for x in (-1, 1): tube('f', [(x*.1, -1.55, .42), (x*.35, -2.1, .75), (x*.5, -2.6, .6)], .014, m, e); [tube('l', [(x*.4, j*.4-.8, .3), (x*.8, j*.42-.85, .32), (x*.95, j*.45-.9, 0)], .045, m, e) for j in range(5)]
    for i in range(7): prop('beast%d' % i, beast)
    def ring(e): tube('r', [(cos(a), sin(a), 0) for a in [2*pi*i/96 for i in range(96)]], .012, mat('calm', (.5, .8, 1), e=3), e, True)
    prop('calm', ring)
    def column(e):
        r = random.Random(3); W = mat('water', (.12, .32, .4), .06, .2)
        for i in range(70): z = i*.75+r.random(); s = r.uniform(.6, 2.6); rock('k', (s, s, s), (r.gauss(0, 1.3), r.gauss(0, 1.3), z+1), mat('darkrock', (.2, .2, .21), .8, nz=2), i, e, (r.random()*90, 0, r.random()*90))
        for i in range(160): ball('d', r.uniform(.06, .24), (r.gauss(0, 1.8), r.gauss(0, 1.8), r.uniform(-3, 55)), W, par=e, seg=8)
    prop('column', column)
    prop('giantlink', lambda e: (tube('l', oval(6, 10, .0), .95, RUST(), e), ))
    prop('giantopen', lambda e: (tube('l', oval(6, 10, 1.1), .95, RUST(), e), ))
    def dr(e):
        r = random.Random(8); bm = bmesh.new()
        for i in range(700): s = r.uniform(.008, .03); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=s, matrix=Matrix.Translation((r.uniform(-9, 9), r.uniform(-9, 9), r.uniform(0, 10))))
        add(mesh('d', bm, mat('drop', (.55, .75, .9), .05, .1, e=.35), True), par=e)
    prop('drops', dr); prop('drops2', dr)
    def rn(e):
        r = random.Random(5); many('r', [((.0035, .0035, r.uniform(.25, .6)), (r.uniform(-14, 14), r.uniform(-14, 14), r.uniform(0, 14)), 0) for i in range(1500)], mat('rain', (.4, .5, .62), .3, e=.22), e)
    prop('kitlamp', lambda e: lamp('kl', 'POINT', (0, 0, 0), 45, (.6, .85, 1), .15, par=e)); prop('rain', rn); prop('rain2', rn); MR = mat('orange', (.85, .17, .01), .7); prop('rope', lambda e: tube('ropecurve', [(0, 0, 0)]*24, .024, MR, e)); prop('rope2', lambda e: tube('ropecurve2', [(0, 0, 0)]*24, .012, mat('cable', (.05, .05, .05), .4), e))
def towers(seed, n, r0, r1, h0, h1, z=0, arc=(0, 360)):
    r = random.Random(seed); T = []; W = []
    for i in range(n):
        a = radians(r.uniform(*arc)); d = r.uniform(r0, r1); w = r.uniform(10, 22)*(r0/80)**.5; h = r.uniform(h0, h1); x, y = cos(a)*d, sin(a)*d; T.append(((w, w, h), (x, y, z+h/2), 0))
        for k in range(int(h/3.4)):
            for j in range(5):
                if r.random() < .24:
                    for sx, sy, lx, ly in ((w*.13, .2, (j-2)*w*.18, w/2), (w*.13, .2, (j-2)*w*.18, -w/2), (.2, w*.13, w/2, (j-2)*w*.18), (.2, w*.13, -w/2, (j-2)*w*.18)): W.append(((sx, sy, 1.5), (x+lx, y+ly, z+k*3.4+2.5), 0 if r.random() < .7 else 1))
    many('towers', T, mat('tower', (.035, .05, .075), .25, .3)); many('windows', W, [mat('warmwin', (1, .62, .26), e=2.2), mat('coolwin', (.5, .75, 1), e=1.6)])
def bus(e):
    c = mat('cream', (.68, .64, .54), .3); t = mat('teal', (.01, .2, .2), .3); k = mat('dark', (.012, .014, .018), .12); w = mat('busin', (1, .72, .36), e=1.5)
    box('b', (12, 2.55, .95), (0, 0, .85), t, .12, par=e); box('m', (12, 2.53, 1.2), (0, 0, 1.95), k, .1, par=e); box('r', (12, 2.55, .45), (0, 0, 2.75), c, .16, par=e); box('s', (12.02, 2.57, .22), (0, 0, 1.35), c, .05, par=e); box('u', (5, 1.8, .3), (-1, 0, 3.1), c, .1, par=e)
    for i in range(6): [box('w', (1.4, .03, .55), (-4.9+i*1.85, y*1.28, 2.05), w, par=e) for y in (-1, 1)]
    for x in (-3.8, 3.6): [cyl('wh', .5, .3, (x, y*1.18, .45), mat('tyre', (.012, .012, .012), .8), rot=(90, 0, 0), par=e) for y in (-1, 1)]
    [box('hl', (.05, .5, .16), (6.02, y*.85, .9), mat('head', (1, .92, .75), e=8), par=e) for y in (-1, 1)]
SET = {}; WALL = []; DIST = {}; JAW = []
def person(I, x, y, z, r, phone):
    c = r.randrange(5); I += [((.45, .28, .62), (x, y, z+.3), c), ((.27, .27, .28), (x, y, z+.78), 5)]
    if phone: I += [((.06, .03, .11), (x+.2, y, z+1.05), 6)]
def stadium():
    col('S_stadium'); cyl('stage', 13, 1.2, (0, 0, -.6), mat('stage', (.035, .04, .05), .22, nz=1), 64); r = random.Random(1); I = []; D = []
    cyl('floor', 60, .2, (0, 0, -1.3), mat('dirt', (.03, .03, .035), .8), 64)
    for k in range(16):
        R = 24+k*1.7; z = -1+k*1.05; n = int(2*pi*R/1.05)
        for i in range(n):
            a = 2*pi*i/n+r.random()*.01
            if r.random() < .8: person(I, cos(a)*R, sin(a)*R, z, r, r.random() < .4)
        cyl('tier', R+1.7, .3, (0, 0, z-.2), mat('tier', (.045, .048, .055), .8), 72, cap=False)
    many('crowd', I, [mat('cr%d' % i, c, .9) for i, c in enumerate([(.03, .035, .05), (.06, .05, .05), (.1, .1, .11), (.08, .03, .03), (.03, .07, .08)])]+[mat('crskin', (.35, .2, .13), .7), mat('crphone', (.75, .85, 1), e=5)])
    for i in range(10): a = 2*pi*i/10+.3; p = (cos(a)*52, sin(a)*52, 27); o = box('flood', (6, .4, 2.4), p, mat('flood', (1, .86, .62), e=7)); o.rotation_euler = (radians(-25), 0, a-pi/2)
    for i in range(6): a = 2*pi*i/6+.2; l = lamp('L', 'SPOT', (cos(a)*48, sin(a)*48, 27), 60000, (1, .8, .56), 2, spot=50); l.rotation_euler = (Vector((0, 0, 1))-l.location).to_track_quat('-Z', 'Y').to_euler()
    lamp('sky', 'SUN', (0, 0, 50), .35, (.4, .55, 1), 30); towers(2, 22, 150, 300, 45, 110, -10, (15, 165)); e = empty('bus'); SET['bus'] = e; bus(e)
    s = empty('board', (16, 21, 0)); s.rotation_euler = (0, 0, radians(-32)); SET['board'] = s; box('b', (15, .8, 6), (0, .5, 7), mat('dark', (.012, .014, .018), .12), .1, par=s); [box('leg', (.5, .5, 6), (x*5, .6, 2), STEEL(), par=s) for x in (-1, 1)]; SET['score'] = text('score', '0', 3.2, (0, .02, 7), mat('amber', (1, .42, .03), e=5), par=s)
def kitchen():
    col('S_kitchen'); wl = mat('plaster', (.32, .29, .25), .85, nz=2); fl = mat('oak', (.17, .085, .04), .4, nz=2); cb = mat('cab', (.24, .26, .25), .6, nz=2); tp = mat('top', (.12, .08, .055), .4, nz=4)
    box('fl', (5.2, 4.2, .1), (0, 0, -.05), fl); box('bk1', (2.3, .1, 2.7), (-1.45, 2.05, 1.35), wl); box('bk2', (3, .1, .85), (1.1, 2.05, .42), wl); box('bk3', (3, .1, .35), (1.1, 2.05, 2.52), wl); box('lw', (.1, 4.2, 2.7), (-2.6, 0, 1.35), wl); box('ce', (5.2, 4.2, .1), (0, 0, 2.75), wl)
    box('rw1', (.1, 2.5, 2.7), (2.6, .85, 1.35), wl); box('rw2', (.1, .5, 2.7), (2.6, -1.85, 1.35), wl); box('rw3', (.1, 1.2, .5), (2.6, -1., 2.45), wl); [box('fr', (.07, .12, 1.5), (x, 2, 1.6), mat('dark', (.012, .014, .018), .12)) for x in (-.3, 1.1, 2.5)]; [box('fr', (2.9, .12, .07), (1.1, 2, z), MATS['dark']) for z in (.87, 2.33)]
    box('co', (3.4, .62, .84), (-.85, 1.7, .42), cb, .01); box('ct', (3.5, .68, .06), (-.85, 1.68, .87), tp, .01); [box('cu', (.78, .36, .7), (-2.15+i*.8, 1.82, 1.95), cb, .01) for i in range(2)]; box('st', (1.5, .05, .03), (-1.75, 1.66, 1.58), mat('strip2', (1, .68, .34), e=9)); box('sink', (.55, .4, .02), (-1.6, 1.66, .905), STEEL(), .005)
    tube('tap', [(-1.6, 1.9, .9), (-1.6, 1.9, 1.24), (-1.6, 1.8, 1.32), (-1.6, 1.68, 1.28)], .022, STEEL()); box('hob', (.6, .5, .02), (.35, 1.68, .91), MATS['dark'], .005); box('fridge', (.7, .66, 1.9), (-2.2, .95, .95), STEEL(), .03)
    box('tt', (1.6, .85, .06), (0, 0, .74), tp, .015); [box('tl', (.06, .06, .72), (x*.7, y*.34, .36), MATS['dark']) for x in (-1, 1) for y in (-1, 1)]
    for x, y, a in ((-.62, .55, 0), (.55, .55, 0)): box('cs', (.44, .42, .05), (x, y, .45), cb, .01); box('cb', (.44, .05, .5), (x, y+.22, .72), cb, .01); [box('cl', (.04, .04, .45), (x+i*.18, y+j*.17, .22), MATS['dark']) for i in (-1, 1) for j in (-1, 1)]
    h = empty('hall', (2.65, -1, 0)); SET['hall'] = h; box('hf', (1, 1.3, .1), (.5, 0, -.05), fl, par=h); box('hc', (1, 1.3, .1), (.5, 0, 2.45), wl, par=h); box('hw', (1, .1, 2.5), (.5, .65, 1.2), wl, par=h); SET['near'] = box('hw', (1, .1, 2.5), (.5, -.65, 1.2), wl, par=h); [box('hs', (1, .02, .025), (.5, y*.59, .06), mat('strip2', (1, .68, .34), e=9), par=h) for y in (-1, 1)]
    d = empty('door', (5.65, -1, 0)); SET['door'] = d; [box('ew', (.1, .14, 2.5), (.02, y*.62, 1.2), wl, par=d) for y in (-1, 1)]; box('ew', (.1, 1.3, .32), (.02, 0, 2.36), wl, par=d); box('of', (3, 1.3, .1), (1.6, 0, -.05), fl, par=d); box('ob', (3, .1, 2.6), (1.6, .7, 1.25), wl, par=d); lamp('ol', 'POINT', (1.2, -.2, 2.1), 12, (.6, .75, 1), .2, par=d); box('d', (.08, 1.1, 2.2), (0, 0, 1.1), mat('doorm', (.09, .14, .17), .5, nz=2), .01, par=d); ball('k', .04, (-.08, .42, 1), STEEL(), par=d); box('gl', (.02, .5, .3), (-.05, 0, 1.75), mat('coolwin', (.5, .75, 1), e=1.6), par=d)
    for i in range(12): box('hl', (.24, .24, .02), (3.2+i*8.2, -1, 2.38), mat('strip2', (1, .68, .34), e=9)); lamp('H', 'POINT', (3.2+i*8.2, -1, 2.2), 14, (1, .7, .42), .15)
    lamp('W', 'AREA', (-1.6, 1.4, 1.5), 32, (1, .66, .36), 1.2, (30, 0, 0)); lamp('K', 'AREA', (.2, -1.7, 2.6), 62, (1, .74, .5), 1.4, (28, 0, 0)); lamp('C', 'AREA', (1.1, 2.3, 1.7), 85, (.42, .62, 1), 2.2, (-80, 0, 0)); lamp('F', 'AREA', (-1.5, -2.6, 2.4), 28, (1, .76, .55), 2, (55, 0, -25)); lamp('H2', 'POINT', (4.5, -1, 2.25), 26, (1, .74, .48), .15); lamp('T', 'POINT', (0, .1, 2.3), 26, (1, .74, .48), .3)
    towers(6, 34, 45, 130, 30, 80, -45, (30, 150))
def entrance():
    col('S_entrance'); box('gr', (80, 60, .2), (0, 0, -.1), WET()); box('bl', (22, 8, 6), (0, 14, 3), CONC(), .05); [box('gw', (3.2, .1, 4.4), (-8.4+i*3.6, 9.9, 2.6), mat('glasswall', (.12, .22, .26), .1, e=.12)) for i in range(5)]; box('dr', (4, .2, 4.4), (9, 9.9, 2.2), mat('dark', (.012, .014, .018), .12)); text('sign', 'HALDEN DEEPWELL', .9, (-1.5, 9.8, 5.4), mat('white2', (.8, .85, .9), e=1.2))
    box('tb', (2.4, 1, .08), (0, 0, .82), STEEL(), .01); [box('l', (.07, .07, .8), (x*1.1, y*.42, .4), STEEL()) for x in (-1, 1) for y in (-1, 1)]; v = empty('van', (-7, 4, 0)); SET['van'] = v; c = mat('vanm', (.5, .54, .55), .3); box('v', (5.6, 2.1, 1.9), (0, 0, 1.4), c, .2, par=v); box('vw', (1.5, 2.12, .7), (1.7, 0, 1.85), MATS['dark'], .05, par=v); box('vs', (5.62, 2.13, .18), (0, 0, 1.1), mat('orange', (.85, .17, .01), .7), .02, par=v); [cyl('w', .42, .25, (x, y, .42), mat('tyre', (.012, .012, .012), .8), rot=(90, 0, 0), par=v) for x in (-1.7, 1.7) for y in (-1, 1)]
    lamp('S', 'SUN', (0, 0, 30), 1.7, (.62, .74, .95), 35, (35, 12, 0)); lamp('K', 'AREA', (3, -4, 4), 130, (1, .82, .62), 3, (45, 0, 30)); towers(9, 40, 70, 170, 25, 85, 0, (20, 160))
    for i in range(5): box('cone', (.35, .35, .7), (-3+i*3, 7, .35), mat('orange', (.85, .17, .01), .7), .05)
def vanin():
    col('S_van'); m = mat('vanin', (.1, .11, .12), .6); box('f', (4.4, 2.2, .1), (0, 0, -.05), m); box('c', (4.4, 2.2, .1), (0, 0, 2.2), m); box('b', (4.4, .1, .95), (0, 1.1, .45), m); box('b2', (4.4, .1, .5), (0, 1.1, 1.95), m); box('e', (.1, 2.2, 2.2), (-2.2, 0, 1.1), m); box('e2', (.1, 2.2, 2.2), (2.2, 0, 1.1), m); box('s', (4, .5, .42), (0, .78, .22), mat('seat', (.03, .035, .04), .8), .04); box('l', (3, .1, .04), (0, 0, 2.12), mat('coolstrip', (.75, .88, 1), e=7))
    lamp('A', 'AREA', (0, -.6, 2.05), 45, (.78, .88, 1), 2.4); lamp('B', 'AREA', (0, 1.6, 1.4), 70, (.55, .7, 1), 3, (-80, 0, 0)); e = empty('vancity'); SET['vancity'] = e; [box('t', (3, 1, 9), (i*6-60, 14, 2), mat('tower', (.035, .05, .075), .25, .3), par=e) for i in range(22)]; [box('w', (1.4, .1, .5), (i*2.1-60, 13.4, 1+(i*7 % 5)*.7), mat('warmwin', (1, .62, .26), e=2.2), par=e) for i in range(60)]
def rail(a, b, m, n=None):
    a, b = Vector(a), Vector(b); d = (b-a).length; [tube('r', [a+Vector((0, 0, z)), b+Vector((0, 0, z))], .035, m) for z in (.55, 1.1)]
    for i in range(max(2, int(d/2))+1): p = a.lerp(b, i/max(2, int(d/2))); tube('p', [p, p+Vector((0, 0, 1.1))], .04, m)
def lift():
    col('S_lift'); box('f', (4.4, 3.6, .15), (0, 0, -.075), WET()); m = mat('orangep', (.75, .2, .02), .45, nz=4); [rail(a, b, YEL()) for a, b in (((-2.1, 1.7, 0), (2.1, 1.7, 0)), ((-2.1, -1.7, 0), (-2.1, 1.7, 0)), ((2.1, 1.7, 0), (2.1, -1.7, 0)))]; [box('po', (.16, .16, 3), (x*2.15, y*1.75, 1.5), m) for x in (-1, 1) for y in (-1, 1)]; box('top', (4.6, 3.8, .12), (0, 0, 3), m); box('ll', (2.4, .14, .05), (0, 0, 2.9), mat('coolstrip', (.75, .88, 1), e=7)); lamp('a', 'AREA', (0, -.2, 2.8), 95, (.8, .9, 1), 2)
    e = empty('liftwall'); SET['liftwall'] = e
    for i in range(9):
        z = i*8-24; cyl('w', 16, 7.9, (0, 0, z), CONC(), 48, par=e, cap=False); tube('ring', [(cos(a)*15.8, sin(a)*15.8, z) for a in [2*pi*k/64 for k in range(64)]], .13, mat('coolstrip', (.75, .88, 1), e=7), e, True); lamp('r', 'POINT', (0, 9, z), 900, (.75, .88, 1), 2, par=e)
    [cyl('pipe', .5, 90, (x, 14, 0), mat('pipe', (.02, .13, .28), .4, nz=1), par=e) for x in (-5, -3.4)]
def deep():
    """shaft: centre 0,0. Deck between r 14 and 32.5, floor z 0. Pool in the middle, black below. North is +Y"""
    col('S_deep'); r = random.Random(2); C = CONC(); W = WET(); bm = bmesh.new(); N = 120
    bn = bmesh.new()
    for i in range(N):
        a0, a1 = 2*pi*i/N, 2*pi*(i+1)/N; bb = bm if sin((a0+a1)/2) < .02 else bn; f = lambda a, R, z: bb.verts.new((cos(a)*R, sin(a)*R, z)); j = lambda k: 14+.9*noise.noise((cos(2*pi*k/N)*7, sin(2*pi*k/N)*7, 0))
        bb.faces.new([f(a0, j(i), 0), f(a1, j((i+1) % N), 0), f(a1, 33, 0), f(a0, 33, 0)]); bb.faces.new([f(a0, j(i), 0), f(a1, j((i+1) % N), 0), f(a1, j((i+1) % N)+.4, -1.6), f(a0, j(i)+.4, -1.6)][::-1])
    dk = mesh('deck', bm, W); add(dk); SET['deck'] = dk; dn = mesh('deckN', bn, W); add(dn); SET['deckN'] = dn
    for i in range(60): a = radians(r.uniform(195, 345)); R = 14.2+r.random()*1.4; s = r.uniform(.1, .5); rock('rub', (s, s, s*.7), (cos(a)*R, sin(a)*R, s*.2), C, i)
    for i in range(16): a = radians(r.uniform(200, 340)); R = 14; tube('bar', [(cos(a)*(R+.5), sin(a)*(R+.5), -.5), (cos(a)*(R-.6), sin(a)*(R-.6), -.45), (cos(a)*(R-1.1), sin(a)*(R-1.1), -.2-.4*r.random())], .035, RUST())
    SET['black'] = cyl('black', 40, .1, (0, 0, -60), mat('void', (0, 0, 0), 1), 32); SET['inner'] = cyl('inner', 15.4, 58, (0, 0, -31), MATS['void'], 48, cap=False)
    NW = 36
    for lv in range(5):
        for i in range(NW):
            a = 2*pi*(i+.5)/NW; o = box('panel', (2*32.6*math.tan(pi/NW)+.02, .7, 15), (cos(a)*32.8, sin(a)*32.8, lv*15+7.5), C); o.rotation_euler = (0, 0, a-pi/2); WALL.append((o, a, lv, o.location.copy(), o.rotation_euler.copy()))
    rg = empty('rings'); SET['rings'] = rg
    for z in (6, 18, 30, 42, 54, 66):
        for h in range(2): tube('ring', [(cos(a)*32.2, sin(a)*32.2, z) for a in [pi*(k/40)+pi*h for k in range(41)]], .16, mat('coolstrip', (.75, .88, 1), e=7), rg if h == 0 else None)
    for z in (6, 30, 54): [lamp('rl', 'POINT', (cos(a)*24, sin(a)*24, z), 9500 if z == 6 else 5000, (.72, .86, 1), 3, par=rg if sin(a) > .1 else None) for a in (pi/2, 7*pi/6, -pi/6)]
    lid = cyl('lid', 34, .5, (0, 0, 76), C, 48); SET['lid'] = lid; g = empty('north'); SET['north'] = g
    for i in range(20):
        a = radians(192+i*8.2)
        if 246 < math.degrees(a) < 294: continue
        b = a+radians(8.2); rail((cos(a)*15.8, sin(a)*15.8, 0), (cos(b)*15.8, sin(b)*15.8, 0), YEL())
    [cyl('pipe', .9, 74, (cos(radians(a))*30.5, sin(radians(a))*30.5, 37), mat('pipe', (.02, .13, .28), .4, nz=1)) for a in (228, 233)]
    l = empty('liftcab', (15, -26, 0)); SET['cab'] = l; m = mat('orangep', (.75, .2, .02), .45, nz=4); box('f', (4, 4, .15), (0, 0, .05), m, par=l); box('t', (4, 4, .15), (0, 0, 3), m, par=l); [box('p', (.16, .16, 3), (x*1.9, y*1.9, 1.5), m, par=l) for x in (-1, 1) for y in (-1, 1)]; box('ll', (2, .14, .05), (0, 0, 2.9), MATS['coolstrip'], par=l); lamp('la', 'POINT', (0, 0, 2.6), 160, (1, .9, .75), .3, par=l)
    pl = cyl('pool', 14.6, 6, (0, 0, -3.7), mat('pool', (.015, .12, .15), .07, .1), 72); SET['pool'] = pl; gr = empty('grille', (0, -12.5, 0)); SET['grille'] = gr; [cyl('b', .06, 3, (x*.45, 0, .2), IRON(), par=gr) for x in range(-4, 5)]; [box('h', (4.2, .16, .16), (0, 0, z), IRON(), par=gr) for z in (-.9, 1.6)]; [ball('bolt', .15, (x*2.05, -.06, 1.6), RUST(), par=gr) for x in (-1, 1)]
    w = [((r.uniform(.15, .8),)*3, (r.gauss(0, 6), r.gauss(0, 6), r.uniform(0, 45)), 0) for i in range(500)]; bm = bmesh.new(); [bmesh.ops.create_icosphere(bm, subdivisions=2, radius=s[0], matrix=Matrix.Translation(p)) for s, p, _ in w]; b = add(mesh('blobs', bm, MATS['pool'], True)); SET['blobs'] = b
    x = empty('anchor', (-5, -17, 0)); SET['anchor'] = x; q = tube('biglink', oval(2.6, 5, 0), .42, RUST(), x); q.location = (0, 0, 1.1); q.rotation_euler = (0, radians(18), radians(90)); [rock('ar', (1.5, 1.2, .9), (cos(a)*1.5, sin(a)*1.7, .1), C, i, x) for i, a in enumerate((0.9, 2.1, 3, 4.2, 5.4))]
    k = many('crack', [((.12, 1.5, .02), (6+.5*math.sin(i*2.2), -15-i*1.4, .012), 0) for i in range(12)], mat('void', (0, 0, 0), 1)); SET['crack'] = k
    for i in range(3): a = empty('winch%d' % i, (3+i*1.6, -21, 0)); SET['winch%d' % i] = a; box('w', (.9, .7, .6), (0, 0, .3), YEL(), .05, par=a); d = cyl('d', .28, .8, (0, 0, .75), STEEL(), rot=(0, 90, 0), par=a); box('m', (.1, .5, .1), (.2, 0, .32), IRON(), par=d)
def prison():
    col('S_prison'); bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=230, y_segments=230, size=3600)
    for v in bm.verts:
        v.co.y += 3400; p = v.co/420; a = 1-abs(noise.noise(p)); b = 1-abs(noise.noise(p*2.3+Vector((9, 2, 0)))); c = noise.noise(p*6); d = min(1, max(0, (math.hypot(v.co.x*.9, v.co.y-1500)-620)/900)); n = min(1, max(0, (v.co.y+100)/500)); v.co.z = -270+(a*a*270+b*b*110+c*22)*(.16+.95*d)*(.25+.75*n)-(1-n)*160
    add(mesh('land', bm, mat('mount', (.05, .062, .085), .8, nz=.02))); bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=160, y_segments=160, size=6500)
    for v in bm.verts: v.co.y += 3500; v.co.z = 1350+70*noise.noise(v.co/500)+26*noise.noise(v.co/140)
    M = mat('ocean', (.01, .05, .1), .16); t = M.node_tree; b = t.nodes['Principled BSDF']; g = t.nodes.new('ShaderNodeTexCoord'); w = t.nodes.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = .0042; w.inputs['Detail'].default_value = 5; w.inputs['Distortion'].default_value = 1.6; w.noise_dimensions = '4D'; SET['oceannoise'] = w; q = t.nodes.new('ShaderNodeValToRGB'); q.color_ramp.elements[0].position = .52; q.color_ramp.elements[0].color = (.0015, .008, .02, 1); q.color_ramp.elements[1].position = .74; q.color_ramp.elements[1].color = (.12, .5, .72, 1)
    t.links.new(g.outputs['Object'], w.inputs['Vector']); t.links.new(w.outputs['Fac'], q.inputs[0]); t.links.new(q.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .8; oc = mesh('ocean', bm, M, True); add(oc); oc.visible_shadow = False; SET['ocean'] = oc
    for i, (x, y, s) in enumerate(((-1500, 2100, 420), (-820, 3000, 500), (1900, 2900, 560), (700, 3700, 600), (-2300, 3400, 700), (-520, 1000, 90), (900, 1050, 110))): box('cube', (s, s, s), (x, y, -170+s*.35), LIME(), s*.01, (0, 0, i*23))
    lamp('moon', 'SUN', (0, 0, 900), 3.4, (.66, .8, 1), 2, (52, 0, 48)); lamp('moon2', 'SUN', (0, 0, 900), 2.2, (.45, .66, 1), 8, (58, 0, 200))
    D = empty('Distance', (0, 1600, -265)); DIST['root'] = D; B = []
    def p(n, s, K, Bw, rk=(0, 0, 0), rb=(0, 0, 0), sd=0): o = rock(n, s, K, LIME(), sd, D, rk); B.append((o, Vector(K), Vector(Bw), rk, rb)); return o
    p('pelvis', (300, 240, 200), (0, 90, 190), (0, 170, 200)); p('chest', (400, 270, 330), (0, 50, 470), (0, 20, 440), rb=(48, 0, 0), sd=1); p('neck', (150, 150, 170), (0, 0, 690), (0, -170, 430), rb=(75, 0, 0), sd=2)
    for x in (-1, 1): p('sho', (240, 240, 240), (x*270, 40, 590), (x*265, -60, 540), sd=3+x); p('up', (165, 175, 260), (x*335, 10, 400), (x*365, -130, 370), (0, -x*8, 0), (22, -x*10, 0), 5+x); p('fo', (150, 160, 230), (x*350, -50, 195), (x*395, -215, 185), (14, 0, 0), (10, 0, 0), 8+x); p('ha', (190, 200, 130), (x*355, -90, 40), (x*400, -250, 40), sd=11+x); p('kn', (210, 330, 190), (x*140, -30, 90), (x*140, 20, 90), sd=14+x)
    for x in (-1, 1): o = cyl('sh', 108, 70, (0, 0, 0), RUST(), 20, par=D); B.append((o, Vector((x*352, -66, 122)), Vector((x*397, -230, 118)), (12, 0, 0), (8, 0, 0)))
    H = empty('gate', par=D); DIST['head'] = H; [rock('g', s, l, LIME(), 20+i, H, j=.04) for i, (s, l) in enumerate((((60, 150, 380), (-95, 0, 0)), ((60, 150, 380), (95, 0, 0)), ((250, 160, 70), (0, 0, 190)), ((250, 160, 50), (0, 0, -180))))]; box('void', (150, 10, 330), (0, 40, 0), mat('void', (0, 0, 0), 1), par=H); r = random.Random(7); many('stars', [((s, 2, s), (r.uniform(-65, 65), 30-r.random()*50, r.uniform(-150, 155)), 0) for s in [r.choice((.7, 1, 1.4, 2.4)) for _ in range(420)]], mat('stars', (.55, .75, 1), e=9), H); lamp('gl', 'POINT', (0, -120, 0), 6e6, (.4, .6, 1), 40, par=H)
    B.append((H, Vector((0, -30, 900)), Vector((0, -330, 250)), (0, 0, 0), (26, 0, 0))); DIST['B'] = B
    DIST['chain'] = chain('chainL', (-15, -5, -5), (-340, 1400, -170), 13, 90, RUST()); chain('chainR', (380, 1420, -150), (1500, 2100, 60), 60, 60, RUST()); chain('chainL2', (-380, 1420, -150), (-1300, 1900, 60), 60, 60, RUST())
    G = empty('Gravity', (1250, 1750, 260)); DIST['grav'] = G; ball('g', 210, (0, 0, 0), mat('hole', (.002, .002, .003), .05), par=G, seg=48); tube('gr', [(cos(a)*225, 0, sin(a)*225) for a in [2*pi*i/60 for i in range(60)]], 5, mat('calm', (.5, .8, 1), e=3), G, True)
    for s in (-1, 1):
        j = empty('jaw', (0, 160, 0), G); JAW.append((j, s)); bz = mat('bronze', (.2, .11, .04), .5, .8, nz=.02)
        for i in range(9): a = radians(-80+i*20); rock('jw', (110, 130, 170), (sin(a)*300, -160, s*cos(a)*300), bz, i, j, (0, math.degrees(a)*s, 0)); cyl('tooth', 26, 110, (sin(a)*225, -190, s*cos(a)*225), bz, 5, 2, (0, math.degrees(a)*s+(180 if s > 0 else 0), 0), j)
def build_all():
    import time
    for g in (props, stadium, kitchen, entrance, vanin, lift, deep, prison): t = time.time(); g(); print('  %s %.1f' % (g.__name__, time.time()-t), flush=True)
    return {**{n: Char(n) for n in KIT}, 'Warden': Final()}
