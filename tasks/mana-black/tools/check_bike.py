"""Measure the bike.  blender -b --factory-startup --python check_bike.py -- BIKE.blend
Bike in metres, facing -Y, ground at z 0. Ends with PASS or FAIL, exit code 1 on FAIL."""
import bpy, sys
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
F = sys.argv[sys.argv.index('--')+1]; bpy.ops.wm.open_mainfile(filepath=F); bpy.context.view_layer.update(); bad = []
def check(name, ok, info=''):
    print(('ok    ' if ok else 'FAIL  ')+name+('  '+str(info) if info != '' else ''))
    if not ok: bad.append(name)
NODES = 'Bike Steer Fork_Lower Wheel_F Swingarm Wheel_R Stand Seat_Point Grip_L Grip_R Peg_L Peg_R'.split()
miss = [n for n in NODES+['Tyre_F', 'Tyre_R'] if n not in bpy.data.objects]; check('all nodes present', not miss, miss or '')
if miss: print('RESULT FAIL: add the missing nodes first'); sys.exit(1)
O = bpy.data.objects; root = O['Bike']; dg = bpy.context.evaluated_depsgraph_get(); P, T = {}, {}; tris = 0
for o in root.children_recursive:
    if o.type not in ('MESH', 'CURVE', 'FONT') or o.hide_render: continue
    e = o.evaluated_get(dg); me = e.to_mesh()
    if me is None or not len(me.vertices): continue
    v = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', v); M = np.array(e.matrix_world); v = v.reshape(-1, 3)@M[:3, :3].T+M[:3, 3]; me.calc_loop_triangles(); t = np.empty(len(me.loop_triangles)*3, 'i4'); me.loop_triangles.foreach_get('vertices', t); P[o.name], T[o.name] = v, t.reshape(-1, 3); tris += len(t)//3; e.to_mesh_clear()
pos = lambda n: O[n].matrix_world.translation; box = lambda L: (np.concatenate(L).min(0), np.concatenate(L).max(0))
near = lambda name, v, want, tol, mm=True: check(name, abs(v-want) <= tol, f'{v*1000:.0f} mm, wanted {want*1000:.0f} +-{tol*1000:.0f}')
def under(o, p):
    while o:
        if o.name == p: return True
        o = o.parent
    return False
for c, p in (('Fork_Lower', 'Steer'), ('Wheel_F', 'Fork_Lower'), ('Wheel_R', 'Swingarm'), ('Tyre_F', 'Wheel_F'), ('Tyre_R', 'Wheel_R'), ('Grip_L', 'Steer'), ('Grip_R', 'Steer')): check(f'{c} is under {p}', under(O[c], p))
near('wheelbase', pos('Wheel_R').y-pos('Wheel_F').y, 1.510, .008)
for n, dia, wid in (('F', .695, .090), ('R', .656, .140)):
    lo, hi = box([P['Tyre_'+n]]); c = (lo+hi)/2; a = pos('Wheel_'+n); near(f'tyre {n} across', hi[1]-lo[1], dia, .012); near(f'tyre {n} width', hi[0]-lo[0], wid, .012); near(f'tyre {n} touches the ground', lo[2], 0, .006); check(f'Wheel_{n} sits in the middle of its tyre', abs(c[1]-a.y) < .006 and abs(a.x) < .006, f'y off {1000*(c[1]-a.y):.0f} mm, x {1000*a.x:.0f} mm')
part = lambda *w: [P[n] for n in P if any(k in n.lower() for k in w)]; noglass = [P[n] for n in P if 'mirror' not in n.lower()]
lo, hi = box(noglass); near('length', hi[1]-lo[1], 2.225, .065); near('width', hi[0]-lo[0], .875, .060); near('height without mirrors', hi[2], 1.290, .045); check('nothing is below the ground', lo[2] > -.006, f'{1000*lo[2]:.0f} mm')
near('seat height', pos('Seat_Point').z, .860, .020)
for key, side in (('chain', 1), ('exhaust', -1), ('silencer', -1), ('stand', 1)):                     # rider's left is +X
    L = part(key)
    if not L: check(f'a part named "{key}" exists', False); continue
    x = np.concatenate(L)[:, 0].mean(); check(f'{key} on the {"left" if side > 0 else "right"}', x*side > 0, f'x {1000*x:.0f} mm')
for w, side in (('F', 1), ('R', -1)):
    L = [P[n] for n in P if 'disc' in n.lower() and under(O[n], 'Wheel_'+w)]; check(f'brake disc {w} on the {"left" if side > 0 else "right"}', bool(L) and np.concatenate(L)[:, 0].mean()*side > 0)
mats = {s.material.name for n in P for s in O[n].material_slots if s.material}; none = [n for n in P if not any(s.material for s in O[n].material_slots)]; check('at least 12 materials', len(mats) >= 12, len(mats)); check('every part has a material', not none, none[:8] or '')
check('triangles between 0.4 and 8 million', 4e5 <= tris <= 8e6, f'{tris:,}')
names = list(P); V = {n: BVHTree.FromPolygons(P[n].tolist(), T[n].tolist()) if len(T[n]) else None for n in names}; B = {n: (P[n].min(0)-.004, P[n].max(0)+.004) for n in names}; link = {n: n for n in names}   # floating parts: each part must reach the rest of the bike within 4 mm
def root_(n):
    while link[n] != n: link[n] = link[link[n]]; n = link[n]
    return n
def touch(a, b):
    if V[a] is None or V[b] is None: return False
    if V[a].overlap(V[b]): return True
    for s, d in ((a, b), (b, a)):
        q = P[s]; q = q[np.all((q >= B[d][0]) & (q <= B[d][1]), 1)]
        for p in q[::max(1, len(q)//1500)]:
            if V[d].find_nearest(Vector(p), .004)[0] is not None: return True
    return False
for i, a in enumerate(names):
    for b in names[i+1:]:
        if root_(a) != root_(b) and np.all(B[a][0] <= B[b][1]) and np.all(B[b][0] <= B[a][1]) and touch(a, b): link[root_(a)] = root_(b)
G = {}
for n in names: G.setdefault(root_(n), []).append(n)
G = sorted(G.values(), key=len, reverse=True); check('no floating parts', len(G) == 1, [g[:3] for g in G[1:9]] if len(G) > 1 else '')
print(f'{len(P)} parts, {tris:,} triangles, {len(mats)} materials'); print('RESULT '+('FAIL: '+', '.join(bad) if bad else 'PASS')); sys.exit(1 if bad else 0)
