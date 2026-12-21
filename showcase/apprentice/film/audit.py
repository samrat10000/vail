"""Check the film without rendering: do feet touch the floor, are both fighters in the picture, does anything freeze.
blender -b --factory-startup --python audit.py -- OUTDIR 1 1 SHOT:1...   writes OUTDIR/audit_N.json and prints the faults"""
from pathlib import Path as A_P
MP = A_P(__file__).resolve().parent/'motion.py'; src_ = MP.read_text(encoding='utf8'); head, tail = src_.split("    MO = motes(n)\n    for f in range(lo-1, hi+1):\n        live(f/FW)\n"); loop = '''
    body = lambda F_: [o for o in F_.rig.children_recursive if o.type == 'MESH' and o not in {c[0] for c in F_.cloth}]
    def near_(F_, node): return [o for o in F_.J[node].children_recursive if o.type == 'MESH' and o not in {c[0] for c in F_.cloth}]
    def verts(L, k=1):
        out = []
        for o in L:
            v = np.empty(len(o.data.vertices)*3, 'f4'); o.data.vertices.foreach_get('co', v); M4 = np.array(o.matrix_world); out.append(v.reshape(-1, 3)[::k]@M4[:3, :3].T+M4[:3, 3])
        return np.concatenate(out) if out else np.zeros((0, 3))
    R = []
    for f in range(lo, hi, step):
        cv, ce, cp, ct, fov = live(f/FW); bpy.context.view_layer.update(); C = np.array(co.matrix_world); ty = tan(radians(fov)/2); row = dict(f=f, up=[cv['P']['up'] or 0, ce['P']['up'] or 0], cam=[*cp, *ct, float(fov)])
        for k, F_ in (('veil', A_), ('foe', B_)):
            legs = [verts(near_(F_, p)) for p in ('Leg_R', 'Leg_L')]; row[k+'_feet'] = [float(v[:, 2].min()) for v in legs]; v = verts(body(F_), 7); q = (v-C[:3, 3])@C[:3, :3]; z = np.maximum(.05, -q[:, 2]); x, y = q[:, 0]/z/(ty*9/16), q[:, 1]/z/ty; row[k+'_x'] = [float(np.percentile(x, 1)), float(np.percentile(x, 99))]; row[k+'_y'] = [float(y.min()), float(y.max())]; row[k+'_head'] = [float(a) for a in (lambda h: ((h-C[:3, 3])@C[:3, :3]))(np.array(F_.J['Head'].matrix_world.translation))]
        R.append(row)
    Path(OUT, f'audit_{n}.json').write_text(json.dumps(R)); print('AUDIT', n, len(R), flush=True)
'''
__file__ = str(MP); exec(compile(head+loop, 'audit', 'exec'))
