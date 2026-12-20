"""Turn the wheels 37 deg, the bars 25 deg each way, push the fork up 8 cm; list parts that start to cut into each other.
blender -b --factory-startup --python motion_check.py -- BIKE.blend"""
import bpy, sys
import numpy as np
from math import radians
from mathutils.bvhtree import BVHTree
F = sys.argv[sys.argv.index('--')+1]; bpy.ops.wm.open_mainfile(filepath=F)
O = bpy.data.objects
def under(o, p):
    while o:
        if o.name == p: return True
        o = o.parent
    return False
def trees():
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); T = {}
    for o in O['Bike'].children_recursive:
        if o.type != 'MESH': continue
        e = o.evaluated_get(dg); me = e.to_mesh(); M = e.matrix_world
        v = [M @ x.co for x in me.vertices]; me.calc_loop_triangles(); f = [tuple(t.vertices) for t in me.loop_triangles]
        T[o.name] = (BVHTree.FromPolygons(v, f, epsilon=0.0), np.array([tuple(p) for p in v])); e.to_mesh_clear()
    return T
def pairs(T, movers):
    out = set(); names = list(T)
    for a in names:
        if a not in movers: continue
        ta, va = T[a]; lo, hi = va.min(0), va.max(0)
        for b in names:
            if b in movers: continue
            tb, vb = T[b]
            if np.any(vb.max(0) < lo) or np.any(vb.min(0) > hi): continue
            if ta.overlap(tb): out.add((a, b))
    return out
st, fl, wf, wr = O['Steer'], O['Fork_Lower'], O['Wheel_F'], O['Wheel_R']
hooked = lambda nd: {o.name for o in O if any(m.type == 'HOOK' and m.object and (m.object.name == nd or under(m.object, nd)) for m in o.modifiers)}
groups = {'steer': {o.name for o in O if under(o, 'Steer')} | hooked('Steer'), 'fork': {o.name for o in O if under(o, 'Fork_Lower')} | hooked('Fork_Lower'), 'wf': {o.name for o in O if under(o, 'Wheel_F')}, 'wr': {o.name for o in O if under(o, 'Wheel_R')}}
T0 = trees(); base = {k: pairs(T0, g) for k, g in groups.items()}
tests = [('wheel F 37', lambda: setattr(wf, 'rotation_euler', (radians(37), 0, 0)), 'wf'), ('wheel R 37', lambda: setattr(wr, 'rotation_euler', (radians(37), 0, 0)), 'wr'),
         ('steer +25', lambda: setattr(st.rotation_euler, 'z', radians(25)), 'steer'), ('steer -25', lambda: setattr(st.rotation_euler, 'z', radians(-25)), 'steer'), ('fork up 8 cm', lambda: setattr(fl.location, 'z', fl.location.z+.08), 'fork')]
for name, fn, g in tests:
    r0 = (wf.rotation_euler.copy(), wr.rotation_euler.copy(), st.rotation_euler.copy(), fl.location.copy())
    fn(); T = trees(); new = pairs(T, groups[g])-base[g]
    print(f'{name:14s}', 'clean' if not new else sorted(new))
    wf.rotation_euler, wr.rotation_euler, st.rotation_euler, fl.location = r0
