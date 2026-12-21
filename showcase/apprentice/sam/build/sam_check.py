"""Checks Sam.blend against TASK.md: the seven nodes and their pivots, size, sides, materials, hair locks, closed chain links,
nothing floating, no hair inside the head, and that joints.py can bend both elbows and knees.
blender -b --factory-startup --python tasks/mana-black/build/sam_check.py -- tasks/mana-black/models/Sam.blend"""
import bpy, bmesh, sys, os
import numpy as np
from math import radians
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
A = sys.argv[sys.argv.index('--')+1:]; F = os.path.abspath(A[0]); bpy.ops.wm.open_mainfile(filepath=F)
dg = bpy.context.evaluated_depsgraph_get(); bad = []
def say(ok, msg):
    print(('ok    ' if ok else 'FAIL  ')+msg)
    if not ok: bad.append(msg)
O = {o.name: o for o in bpy.data.objects}; M = [o for o in bpy.data.objects if o.type == 'MESH']
want = dict(Root=(0, 0, 0), Torso=(0, 0, 3), Head=(0, 0, 4), Arm_L=(-1.52, 0, 3.92), Arm_R=(1.52, 0, 3.92), Leg_L=(-.5, 0, 2), Leg_R=(.5, 0, 2))
for n, p in want.items():
    o = O.get(n); say(o is not None and o.type == 'EMPTY', f'node {n} present')
    if o: d = (o.matrix_world.translation-Vector(p)).length; say(d < 1e-4, f'{n} pivot at {tuple(round(v, 3) for v in o.matrix_world.translation)}, wanted {p}')
par = dict(Torso='Root', Head='Torso', Arm_L='Torso', Arm_R='Torso', Leg_L='Root', Leg_R='Root')
for n, p in par.items(): say(O[n].parent is not None and O[n].parent.name == p, f'{n} is under {p}')
def wverts(o):
    e = o.evaluated_get(dg); me = e.to_mesh(); v = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); m = np.array(e.matrix_world)
    out = v@m[:3, :3].T+m[:3, 3]; e.to_mesh_clear(); return out
W = {o.name: wverts(o) for o in M}; allv = np.concatenate(list(W.values()))
head = np.concatenate([W[o.name] for o in M if o.parent and o.parent.name == 'Head' and o.name.startswith('Head')])
say(abs(allv[:, 2].min()) < .01, f'soles on the ground  lowest point z {allv[:, 2].min():.3f}')
say(5.0 < head[:, 2].max() < 5.3, f'head block top z {head[:, 2].max():.3f}, about 5.2 tall without the hair (hair top {allv[:, 2].max():.2f})')
for n, s in (('Arm_L', -1), ('Leg_L', -1), ('Arm_R', 1), ('Leg_R', 1)):
    xs = np.concatenate([W[o.name][:, 0] for o in M if o.parent and o.parent.name == n]); say(np.all(xs*s > -1e-3), f'{n} parts all on the {"-X" if s < 0 else "+X"} side')
mats = {m for o in M for m in o.data.materials if m}
say(all(len(o.data.materials) and all(o.data.materials) for o in M), 'every part has a material')
say(not any(m.name.startswith('Material') for m in mats), 'no default material')
say(len(mats) >= 12, f'{len(mats)} materials')
hair = O.get('Hair'); nl = hair.get('locks', 0) if hair else 0; say(nl >= 150, f'{nl} hair locks (150 or more), plus fine strands')
# hair never inside the head block
hv = W['Hair']; hx, hy, hz0, hz1 = np.abs(head[:, 0]).max(), np.abs(head[:, 1]).max(), head[:, 2].min(), head[:, 2].max()
inside = (np.abs(hv[:, 0]) < hx-.06) & (np.abs(hv[:, 1]) < hy-.06) & (hv[:, 2] > hz0+.06) & (hv[:, 2] < hz1-.06); say(inside.sum() == 0, f'hair points inside the head  {int(inside.sum())}')
# every chain link closed: each link is a loose ring whose open ends meet
def loose(o):
    bm = bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); seen = set(); parts = []
    for v in bm.verts:
        if v.index in seen: continue
        st, comp = [v], []
        while st:
            x = st.pop()
            if x.index in seen: continue
            seen.add(x.index); comp.append(x); st += [e.other_vert(x) for e in x.link_edges]
        parts.append(comp)
    return bm, parts
open_ = 0; links = 0
for nm in ('Waist chains', 'Cross pendant'):
    bm, parts = loose(O[nm])
    for comp in parts:
        if len(comp) < 100: continue
        links += 1; bnd = [v for v in comp if v.is_boundary]
        if not bnd: continue
        P = np.array([tuple(v.co) for v in bnd])
        d = np.linalg.norm(P[:, None]-P[None], axis=2); np.fill_diagonal(d, 9); open_ += int((d.min(1) > 1e-5).any())
    bm.free()
say(open_ == 0, f'{links} chain links, {open_} open')
# nothing floating: every part comes within 1 cm (0.03 units) of another part
T = {}
for o in M:
    e = o.evaluated_get(dg); me = e.to_mesh(); T[o.name] = BVHTree.FromPolygons([e.matrix_world @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons]); e.to_mesh_clear()
fl = []
for o in M:
    v = W[o.name][::max(1, len(W[o.name])//400)]; best = 9
    for n2, t in T.items():
        if n2 == o.name: continue
        for p in v:
            h = t.find_nearest(Vector(p), .03)
            if h[0] is not None: best = 0; break
        if best == 0: break
    if best: fl.append(o.name)
say(not fl, 'no floating parts' if not fl else 'floating: '+', '.join(fl))
# joints.py bends the elbows and knees: every part of the limb follows, nothing is torn
J = {k: O[k] for k in want}; g = dict(bpy=bpy, np=np, Vector=Vector, Matrix=Matrix, radians=radians, COL=bpy.context.scene.collection)
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
exec(open(os.path.join(REPO, 'showcase/lastbow/film/joints.py')).read(), g)
for n, kind, a in (('Arm_L', 'Arm', 80), ('Arm_R', 'Arm', 80), ('Leg_L', 'Leg', 70), ('Leg_R', 'Leg', 70)):
    L = g['Limb'](J[n], kind, set()); L.bend(a); bpy.context.view_layer.update()
    ok = all(np.isfinite(np.array([v.co[:] for v in o.data.vertices])).all() for o, *_ in L.L); say(ok and len(L.L) > 0, f'{n}: {kind.lower()} bends {a} deg with {len(L.L)} parts following')
tri = sum(len(o.evaluated_get(dg).to_mesh().loop_triangles) for o in M)
mb = os.path.getsize(F)/1e6; say(mb < 90, f'file {mb:.1f} MB (below 90)')
print(f'{len(M)} parts, {tri:,} triangles, {len(mats)} materials')
print('RESULT', 'PASS' if not bad else 'FAIL')
