"""Sam and the bike in one scene. The bike is scaled by 3 here only (1 m = 3 character units); Mana-Black.blend stays in metres.
blender -b --factory-startup --python together.py -- OUT.blend stand|ride
The riding pose bends the limbs with joints.py from the lastbow film (read, not changed). Pose numbers below were found with a
search that keeps every Sam part out of every bike part (see check() at the end: it counts touching triangles and must print 0)."""
import bpy, bmesh, sys, os, numpy as np
from math import radians, degrees, sin, cos, pi, atan2
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
HERE = os.path.dirname(os.path.abspath(__file__)); TASKD = os.path.dirname(HERE); REPO = os.path.dirname(os.path.dirname(TASKD))
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
A_ = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
OUT, MODE = (A_+['together.blend', 'ride'])[:2]
for f in ('Mana-Black.blend', 'Sam.blend'):
    with bpy.data.libraries.load(os.path.join(TASKD, 'models', f), link=False) as (src, dst): dst.objects = src.objects
    for o in dst.objects:
        if o: bpy.context.scene.collection.objects.link(o)
COL = bpy.context.scene.collection; O = bpy.data.objects
O['Bike'].scale = (3, 3, 3)
SAM = set(); st = [O['Root']]
while st: n = st.pop(); SAM.add(n); st += list(n.children)
exec(open(os.path.join(REPO, 'showcase', 'lastbow', 'film', 'joints.py')).read())
P = dict(   # the riding pose. Angles in degrees. Legs: flex forward, knee out (yaw), roll, knee bend, ankle. Arms: forward, inward, roll, elbow.
    root=(0, .90, 1.22), lean=10, head=-6,
    Leg_R=(43.7, 48.7, 4.5, 35.5, 10.6), Leg_L=(44.0, 48.3, 5.2, 42.9, 1.5),
    Arm_R=(31.4, 16.6, 10.4, 42.7), Arm_L=(31.4, 16.6, 10.4, 42.7),
)
def pose_leg(k, th, ps, rh, a, an):
    s = 1 if k == 'Leg_R' else -1; n = O[k]; n.rotation_mode = 'XYZ'; n.rotation_euler = (radians(-th), radians(-s*rh), radians(s*ps)); LIMB[k].bend(a, an)
def pose_arm(k, fw, inw, rl, el):
    s = 1 if k == 'Arm_R' else -1; n = O[k]; n.rotation_mode = 'XYZ'; n.rotation_euler = (radians(-fw), radians(s*inw), radians(s*rl)); LIMB[k].bend(el)
if MODE in ('ride', 'lib'):
    for o in [o for o in SAM if o.type == 'MESH' and o.name.startswith('Trouser leg')]:      # finer cloth where it meets the seat
        bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=2, use_grid_fill=True); bm.to_mesh(o.data); bm.free()
    LIMB = {k: Limb(O[k], 'Leg' if k.startswith('Leg') else 'Arm', set()) for k in ('Leg_R', 'Leg_L', 'Arm_R', 'Arm_L')}
    O['Root'].location = P['root']; O['Torso'].rotation_euler = (radians(P['lean']), 0, 0); O['Head'].rotation_euler = (radians(P['head']), 0, 0)
    for k in ('Leg_R', 'Leg_L'): pose_leg(k, *P[k])
    for k in ('Arm_R', 'Arm_L'): pose_arm(k, *P[k])
    bpy.context.view_layer.update()
else:
    O['Root'].location = (-2.35, 2.2, 0); O['Root'].rotation_euler = (0, 0, radians(-62))
bpy.context.view_layer.update()
def tris(objs, dg):
    V, F, W = [], [], []
    for o in objs:
        if o.type != 'MESH': continue
        oe = o.evaluated_get(dg); me = oe.to_mesh(); M = oe.matrix_world; n = len(V)
        V += [M @ v.co for v in me.vertices]; F += [[i+n for i in p.vertices] for p in me.polygons]; W += [o.name]*len(me.polygons); oe.to_mesh_clear()
    return V, F, W
def check():
    dg = bpy.context.evaluated_depsgraph_get(); from collections import Counter
    bv, bf, bw = tris([o for o in O if o not in SAM], dg); B = BVHTree.FromPolygons(bv, bf, epsilon=0.0)
    sv, sf, sw = tris([o for o in O if o in SAM], dg); S = BVHTree.FromPolygons(sv, sf, epsilon=0.0)
    pr = S.overlap(B); c = Counter((sw[i], bw[j]) for i, j in pr); print('TOUCHING TRIANGLE PAIRS', len(pr), c.most_common(12)); return len(pr)
def inside(Bt, p):
    """a point is inside a closed part if a ray from it upward crosses the surface an odd number of times"""
    n, q, d = 0, p.copy(), Vector((0.0123, 0.0071, 1)).normalized()
    while True:
        loc, nrm, i, dist = Bt.ray_cast(q, d, 50)
        if loc is None: return n % 2 == 1
        n += 1; q = loc+d*1e-4
def conform(objs, onto, off=.035):
    """soft cloth meets a hard part: trouser points that would sit inside the seat are laid on its surface, as the cloth presses on it.
    Each hard part is tested on its own, because the piping sits half inside the seat and two closed parts together fool the inside test."""
    dg = bpy.context.evaluated_depsgraph_get(); moved = 0
    for h in onto:
        bv, bf, _ = tris([h], dg); Bt = BVHTree.FromPolygons(bv, bf, epsilon=0.0)
        for o in objs:
            M = o.matrix_world; Mi = M.inverted()
            for v in o.data.vertices:
                p = M @ v.co; loc, nrm, i, d = Bt.find_nearest(p, .8)
                if loc is None: continue
                if inside(Bt, p): v.co = Mi @ (loc+(loc-p).normalized()*off); moved += 1
                elif d < off*.98: v.co = Mi @ (loc+(p-loc).normalized()*off); moved += 1
            o.data.update()
    return moved
if MODE == 'ride':
    # soft cloth against a hard bike: wherever a trouser point would sit inside the bike, it is pushed straight out sideways to the bike's
    # outer surface (found by a ray from outside at the same height and length), so the cloth lies on the seat, panel and tank like a squeezed thigh
    dg = bpy.context.evaluated_depsgraph_get(); bv, bf, _ = tris([o for o in O if o.type == 'MESH' and o not in SAM], dg); BB = BVHTree.FromPolygons(bv, bf, epsilon=0.0)
    soft = [o for o in SAM if o.type == 'MESH' and o.name.startswith(('Trouser', 'Waistband', 'Shoe', 'Sole', 'Toe'))]
    pushed = 0
    for o in soft:
        M = o.matrix_world; Mi = M.inverted(); sx = 1 if sum((M @ v.co).x for v in o.data.vertices) > 0 else -1
        for v in o.data.vertices:
            p = M @ v.co; loc = BB.ray_cast(Vector((sx*4, p.y, p.z)), Vector((-sx, 0, 0)), 8)[0]
            if loc is not None and sx*p.x < sx*loc.x+.06: v.co = Mi @ Vector((loc.x+sx*.06, p.y, p.z)); pushed += 1
        o.data.update()
    print('cloth points pressed against the bike', pushed)
    pv, pf, _ = tris([O[n] for n in ('Seat piping', 'Seat piping.001', 'Seat stitching') if n in O], dg); PB = BVHTree.FromPolygons(pv, pf, epsilon=0.0)
    for it in range(3):                                                                   # the round piping on the seat edge and the stitching on top: cloth bends round them
        for o in soft:
            M = o.matrix_world; Mi = M.inverted()
            for v in o.data.vertices:
                p = M @ v.co; loc, nrm, i, d = PB.find_nearest(p, .07)
                if loc is not None and d < .065: v.co = Mi @ (loc+(p-loc).normalized()*.065)
            o.data.update()
    # the waist chains no longer hang: they fall across the lap and lie on whatever is under them (thighs, seat, tank)
    sys.path.insert(0, HERE); import kit; kit.COL = COL
    cm = O['Waist chains'].active_material; pm = O['Cross pendant'].active_material
    clips = [O['Root'].matrix_world @ Vector(p) for p in ((-.62, -.535, 1.96), (.14, -.545, 1.96), (-.98, -.30, 1.96), (-.99, .35, 1.92))]
    for n in ('Waist chains', 'Cross pendant'): bpy.data.objects.remove(O[n])
    dg = bpy.context.evaluated_depsgraph_get(); under = [o for o in O if o.type == 'MESH' and (o not in SAM or o.name.startswith('Trouser'))]
    uv, uf, _ = tris(under, dg); U = BVHTree.FromPolygons(uv, uf, epsilon=0.0)
    def drape(a, b, sag, fwd, r):
        P = []
        for t in np.linspace(0, 1, 24):
            p = a.lerp(b, t)+Vector((0, -fwd, -sag))*sin(pi*t)
            loc = U.ray_cast(p+Vector((0, 0, .9)), Vector((0, 0, -1)), 3)[0]
            if loc is not None and loc.z+r > p.z: p.z = loc.z+r
            P.append(p)
        return P
    def chain_geo(g, path, pitch, wid, r):
        P = kit.resample(kit.smooth_path(path, 6), pitch)
        for i in range(len(P)-1):
            a, b = P[i], P[i+1]; c = (a+b)/2; t = (b-a).normalized(); up = Vector((0, 0, 1)) if abs(t.z) < .9 else Vector((1, 0, 0))
            n1 = (up-t*up.dot(t)).normalized(); n2 = t.cross(n1); side = n1 if i % 2 else n2
            L = (b-a).length*.66+r*2; ring = [c+t*(L/2-wid/2)*np.sign(cos(u))*min(1, abs(cos(u))*3)+t*wid/2*cos(u)+side*wid/2*sin(u) for u in np.linspace(0, 2*pi, 20, endpoint=False)]
            V, F = kit.tube(ring+[ring[0]], r, 6, False); g.add(V, F)
        return P
    g = kit.Geo(); front = chain_geo(g, drape(clips[0], clips[1], .30, .45, .06), .085, .055, .012); chain_geo(g, drape(clips[2], clips[3], .30, -.05, .025), .065, .04, .008)
    o = kit.mesh('Waist chains', g.V, g.F, cm, None, sharp=0); o.parent = O['Root']; o.matrix_parent_inverse = O['Root'].matrix_world.inverted()
    low = min(front, key=lambda p: p.z); gp = kit.Geo()                                    # the cross lies flat on the lap at the lowest link
    for c, sz in ((low+Vector((0, -.12, .02)), (.032, .20, .02)), (low+Vector((0, -.155, .02)), (.12, .032, .02))): V, F = kit.box(c, sz); gp.add(V, F)
    o = kit.mesh('Cross pendant', gp.V, gp.F, pm, None, sharp=40); o.parent = O['Root']; o.matrix_parent_inverse = O['Root'].matrix_world.inverted()
    SAM = set(); st = [O['Root']]
    while st: n = st.pop(); SAM.add(n); st += list(n.children)
    for nm in ('Cross pendant', 'Chain clips'):                                           # small hard pieces: lift them clear of the tank and seat
        if nm not in O: continue
        for k in range(12):
            dg = bpy.context.evaluated_depsgraph_get(); v_, f_, _ = tris([O[nm]], dg)
            if not BVHTree.FromPolygons(v_, f_, epsilon=0.0).overlap(BB): break
            O[nm].location.z += .012; bpy.context.view_layer.update()
if MODE == 'ride' and os.environ.get('DBG'):
    dg = bpy.context.evaluated_depsgraph_get(); seat = [O['Seat']]; bv, bf, _ = tris(seat, dg); Bt = BVHTree.FromPolygons(bv, bf, epsilon=0.0)
    tr = [o for o in SAM if o.type == 'MESH' and o.name.startswith('Trouser leg')]; tv, tf, tw = tris(tr, dg); T = BVHTree.FromPolygons(tv, tf, epsilon=0.0)
    pr = T.overlap(Bt); print('pairs', len(pr)); ins = sum(inside(Bt, Vector(p)) for p in tv); print('inside verts', ins)
    for i, j in pr[:5]: print([tuple(round(c, 3) for c in tv[x]) for x in tf[i]], [inside(Bt, Vector(tv[x])) for x in tf[i]], [round((Bt.find_nearest(Vector(tv[x]))[3]), 3) for x in tf[i]])
if MODE != 'lib':
    check()
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(OUT), compress=True); print('saved', OUT)
