"""Turn any character GLB into a film-ready hero.

blender -b --factory-startup --python upgrade.py -- IN.glb OUT.blend [--cfg hero.json] [--views DIR] [--raw] [--report]
--report   print what is inside the model and stop
--views    render the four review pictures into DIR (front, back, face, hand)
--extra    a Python file that adds hand-made parts (uses J, ring, tint, N from here). Runs before surfaces are made
--raw      change nothing except size and joints: the "before" side of the comparison
The input file is never written to. Everything hero.json can hold is listed in references/model-upgrade.md.
"""
import bpy, bmesh, sys, re, json, random
import numpy as np
from math import pi, sin, cos, radians
from pathlib import Path
from mathutils import Vector, Matrix
A = sys.argv[sys.argv.index('--')+1:]
def opt(k): return A[A.index(k)+1] if k in A else None
SRC, OUT, VIEWS, RAW = A[0], A[1], opt('--views'), '--raw' in A
CFG = json.loads(Path(opt('--cfg')).read_text(encoding='utf8')) if opt('--cfg') else {}
HERE = Path(__file__).resolve().parent; src = (HERE.parent/'moonfall/film/scene.py').read_text(encoding='utf8')
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; COL = S.collection
exec(src[src.index('class N:'):src.index('def rock():')])                       # the same node helper the films use
PIVOTS = ('Root', 'Torso', 'Head', 'Arm_L', 'Arm_R', 'Leg_L', 'Leg_R')
bpy.ops.import_scene.gltf(filepath=str(Path(SRC).resolve())); bpy.context.view_layer.update()
meshes = lambda: [o for o in bpy.data.objects if o.type == 'MESH']
def wv(o): v = np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co', v); M = np.array(o.matrix_world); return v.reshape(-1, 3)@M[:3, :3].T+M[:3, 3]
def box(L): P = np.concatenate([wv(o) for o in L]); return P.min(0), P.max(0)

# ------------------------------------------------------------------ what is in it
tris = sum(len(p.vertices)-2 for o in meshes() for p in o.data.polygons); lo, hi = box(meshes())
print(f'REPORT {Path(SRC).name}: {len(meshes())} meshes, {tris} triangles, size {np.round(hi-lo, 2)}, armature {any(o.type == "ARMATURE" for o in bpy.data.objects)}')
print('REPORT materials:', [(m.name, [i.image.size[:] for i in m.node_tree.nodes if i.type == 'TEX_IMAGE' and i.image] if m.use_nodes else []) for m in bpy.data.materials if m.users])
print('REPORT nodes:', [o.name for o in bpy.data.objects][:60])
if '--report' in A: sys.exit()

# ------------------------------------------------------------------ joints
def limb(name):
    """which rigid block a node or bone belongs to, from its name. Sides come from geometry, not names."""
    n = re.sub(r'([a-z])([A-Z])', r'\1 \2', name.split(':')[-1]).lower(); n = re.sub(r'[^a-z]+', ' ', n)
    for k, v in CFG.get('map', {}).items():
        if k.lower() in name.lower(): return v
    if re.search(r'\b(hips?|torso|spine|chest|pelvis|waist|body|shoulder|clavicle|collar)\b', n): return 'Torso'
    if re.search(r'\b(head|neck|jaw|eyes?|brow|hair|face|hood|hat|helmet|mask|horns?)\b', n): return 'Head'
    if re.search(r'\b(arm|forearm|upperarm|lowerarm|hand|wrist|elbow|finger|thumb|index|middle|ring|pinky|palm|sleeve|glove)\b', n): return 'Arm'
    if re.search(r'\b(leg|upperleg|lowerleg|upleg|thigh|shin|calf|knee|foot|ankle|toe|boot|shoe)\b', n): return 'Leg'
ready = all(p in bpy.data.objects for p in PIVOTS)
if ready: J = {p: bpy.data.objects[p] for p in PIVOTS}
else:
    arms = [o for o in bpy.data.objects if o.type == 'ARMATURE']
    for a in arms: a.data.pose_position = 'REST'
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); groups = {p: [] for p in PIVOTS}; made = []
    turn = Matrix.Rotation(radians(CFG.get('turn', 0)), 4, 'Z')
    for o in meshes():                                                          # bake to plain world-space meshes
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); me.transform(turn @ o.matrix_world)
        if o.matrix_world.determinant() < 0: me.flip_normals()
        own, p = None, o
        while p and not own: own = limb(p.name) or limb(p.data.name if p.data else ''); p = p.parent
        vg = {g.index: limb(g.name) for g in o.vertex_groups} if o.vertex_groups else {}
        tag = [max(((g.weight, vg.get(g.group)) for g in v.groups), default=(0, None))[1] or own for v in me.vertices] if vg else [own]*len(me.vertices)
        made.append((o.name, me, tag))
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    V = [np.array([v.co for v in me.vertices]) for _, me, _ in made]; lo, hi = np.concatenate(V).min(0), np.concatenate(V).max(0); mid, hgt = (lo+hi)/2, hi[2]-lo[2]
    for (name, me, tag), P in zip(made, V):
        bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table();
        # separate pieces are found on welded positions, because exports split every vertex at every hard edge.
        # an edge used by more than two faces is where two boxes only touch, so it does not join them
        key_ = {}; root = list(range(len(P))); wid = [key_.setdefault(tuple(np.round(p/hgt*4000).astype(int)), i) for i, p in enumerate(P)]; edges = {}
        def find(i):
            while root[i] != i: root[i] = root[root[i]]; i = root[i]
            return i
        for f in bm.faces:
            I = [v.index for v in f.verts]
            for i in I[1:]: root[find(i)] = find(I[0])
            for a, b in zip(I, I[1:]+I[:1]): edges.setdefault(frozenset((wid[a], wid[b])), []).append((a, b))
        for L in edges.values():
            if len(L) == 2:
                (a, b), (c_, d) = L
                if wid[a] != wid[c_]: c_, d = d, c_
                root[find(a)] = find(c_); root[find(b)] = find(d)
        bm.normal_update(); isl, nrm_, flat = {}, {}, {}
        for f in bm.faces: r = find(f.verts[0].index); nrm_[r] = nrm_.get(r, Vector())+f.normal*f.calc_area(); flat[r] = flat.get(r, 0)+f.calc_area()
        for i in range(len(P)): isl.setdefault(find(i), []).append(i)
        for r, L in isl.items():
            c = (P[L].min(0)+P[L].max(0))/2; one = len({tag[i] for i in L}) == 1
            if flat.get(r) and nrm_[r].length > .95*flat[r]: c = c-np.array(nrm_[r].normalized())*hgt*.04   # a loose wall belongs to the box behind it
            for i in L:
                t = tag[i]
                if not t:                                                       # nameless part: judge it by where it sits on a blocky body
                    h = (c[2]-lo[2])/hgt; w = abs(c[0]-mid[0])/hgt; t = 'Head' if h > .76 else 'Arm' if w > .20 and h > .36 else 'Leg' if h < .38 else 'Torso'
                x = c[0] if one else P[i][0]; tag[i] = t+('_L' if x < mid[0] else '_R') if t in ('Arm', 'Leg') else t
        for p in PIVOTS[1:]:
            b2 = bm.copy(); kill = [f for f in b2.faces if max(set(x := [tag[v.index] for v in f.verts]), key=x.count) != p]; bmesh.ops.delete(b2, geom=kill, context='FACES')
            if b2.faces:
                m2 = bpy.data.meshes.new(f'{name}_{p}')
                for m in me.materials: m2.materials.append(m)
                b2.to_mesh(m2); o = bpy.data.objects.new(m2.name, m2); COL.objects.link(o); groups[p].append(o)
            b2.free()
        bm.free()
    miss = [p for p in PIVOTS[1:] if not groups[p]]
    if miss: print('REPORT WARNING no geometry found for', miss, '- add a "map" to the cfg (node name part -> Head/Torso/Arm/Leg)')
    bpy.context.view_layer.update()
    for p, sg in (('Arm_L', -1), ('Arm_R', 1)):                                  # T-pose arms are laid down beside the body
        if not groups[p]: continue
        a, b = box(groups[p]); e = b-a
        if e[0] > e[2]*1.25:
            sh = Vector((b[0] if sg < 0 else a[0], (a[1]+b[1])/2, b[2])); R = Matrix.Translation(sh) @ Matrix.Rotation(radians(90*sg), 4, 'Y') @ Matrix.Translation(-sh)
            for o in groups[p]: o.data.transform(R)
            c0, c1 = box(groups[p]); push = (a[0] if sg > 0 else b[0])-(c0[0] if sg > 0 else c1[0])
            for o in groups[p]: o.data.transform(Matrix.Translation((push, 0, b[2]-c1[2])))
    top = np.mean([box(groups[p])[1][2] for p in ('Arm_L', 'Arm_R') if groups[p]] or [lo[2]+hgt*.76]); k = CFG.get('scale', 4/(top-lo[2])); ty = box(groups['Torso'] or meshes()); cy = (ty[0][1]+ty[1][1])/2   # shoulders at 4 units, like every block body here
    M0 = Matrix.Scale(k, 4) @ Matrix.Translation((-mid[0], -cy, -lo[2]))
    for L in groups.values():
        for o in L: o.data.transform(M0)
    for p, L in groups.items():                                                  # upper arm, lower arm and hand become one clean block: no brick gaps
        if not L or RAW or sum(len(o.data.polygons) for o in L) > CFG.get('dense', 6000): continue
        for o in bpy.context.view_layer.objects: o.select_set(o in L)
        bpy.context.view_layer.objects.active = L[0]
        if len(L) > 1: bpy.ops.object.join()
        groups[p] = [L[0]]; me = L[0].data; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.004)
        bmesh.ops.join_triangles(bm, faces=[f for f in bm.faces if len(f.verts) == 3], angle_face_threshold=radians(1), angle_shape_threshold=radians(40), cmp_seam=False, cmp_sharp=False, cmp_uvs=False, cmp_vcols=False, cmp_materials=True)
        same = {}
        for f in bm.faces: same.setdefault(tuple(np.round(f.calc_center_median(), 2)), []).append(f)
        twin = {f for q in same.values() if len(q) > 1 for f in q}                # walls where two boxes touch. A lone double-sided sheet (cape, decal) has only twins around it and stays
        bmesh.ops.delete(bm, geom=[f for f in twin if any(g not in twin for e in f.edges for g in e.link_faces)], context='FACES'); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bmesh.ops.dissolve_limit(bm, angle_limit=radians(1), verts=bm.verts, edges=bm.edges, delimit={'MATERIAL', 'UV', 'SEAM'}); bm.to_mesh(me); bm.free()
        if me.has_custom_normals: bpy.ops.mesh.customdata_custom_splitnormals_clear()
    J = {}; par = dict(Root=None, Torso='Root', Head='Torso', Arm_L='Torso', Arm_R='Torso', Leg_L='Root', Leg_R='Root')
    for p in PIVOTS:
        at_ = Vector((0, 0, {'Torso': 3, 'Head': 4}.get(p, 0)))
        if p[:3] in ('Arm', 'Leg') and groups[p]: a, b = box(groups[p]); at_ = Vector(((a[0]+b[0])/2, 0, b[2]-(.076 if p[:3] == 'Arm' else 0)))
        e = bpy.data.objects.new(p, None); COL.objects.link(e); J[p] = e; q = par[p]
        if q: e.parent = J[q]; e.location = at_-W[q]
        else: W = {}
        W[p] = at_
        for o in groups[p]: o.data.transform(Matrix.Translation(-at_)); o.parent = e; o.matrix_parent_inverse = Matrix()
    bpy.context.view_layer.update()
def owner(o):
    while o and o.name not in PIVOTS: o = o.parent
    return o.name if o else 'Root'

# ------------------------------------------------------------------ shape: soft cushioned corners, dressing
def soften(o):
    n = sum(len(p.vertices)-2 for p in o.data.polygons)
    if n > CFG.get('dense', 6000): return                                        # already modelled in detail
    if o.data.users > 1: o.data = o.data.copy()
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4/max(1e-6, o.matrix_world.median_scale)); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
    if o.data.has_custom_normals: bpy.context.view_layer.objects.active = o; bpy.ops.mesh.customdata_custom_splitnormals_clear()
    d = sorted(o.dimensions); w = min(CFG.get('bevel', .055), .16*max(d[0], .02) if d[0] > .004 else .004)
    o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons))
    b = o.modifiers.new('Bevel', 'BEVEL'); b.width = w/max(1e-6, o.matrix_world.median_scale); b.segments = 4; b.limit_method = 'ANGLE'; b.angle_limit = radians(32); b.harden_normals = False; b.use_clamp_overlap = True
    w_ = o.modifiers.new('Normals', 'WEIGHTED_NORMAL'); w_.keep_sharp = True; w_.weight = 80
def ring(name, p, z0, z1, grow, mat, seed=0, puff=.5):
    """soft collar that follows a limb's own outline: hems, cuffs, soles and belts"""
    L = [o for o in J[p].children_recursive if o.type == 'MESH' and owner(o) == p and not o.get('dress')]
    if not L: return
    P = np.concatenate([wv(o) for o in L])-np.array(J[p].matrix_world.translation); s = P[(P[:, 2] > min(z0, z1)-.25) & (P[:, 2] < max(z0, z1)+.25)]; s = s if len(s) > 8 else P
    a, b = np.percentile(s, 2, 0), np.percentile(s, 98, 0); c, h = (a+b)/2, (b-a)/2; n, m, v, f = 144, 14, [], []; q = random.Random(seed)
    for j in range(m):
        u = 2*pi*j/m; o_, z = grow*(.35+puff*.65*cos(u)), (z0+z1)/2+(z1-z0)/2*(abs(sin(u))**.55*(1 if sin(u) > 0 else -1))
        for i in range(n):
            t = 2*pi*i/n; e = 9; r = (abs(cos(t))**e+abs(sin(t))**e)**(-1/e); w = .10*grow*sin(i*.9+seed)*sin(i*.37+j)
            v.append((c[0]+(h[0]+o_+w)*r*cos(t), c[1]+(h[1]+o_+w)*r*sin(t), z))
    f = [(j*n+i, j*n+(i+1) % n, (j+1) % m*n+(i+1) % n, (j+1) % m*n+i) for j in range(m) for i in range(n)]
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.materials.append(mat); me.polygons.foreach_set('use_smooth', [True]*len(f)); o = bpy.data.objects.new(name, me); COL.objects.link(o); o.parent = J[p]; o['dress'] = 1; return o
def tint(name, c, rough=.8, metal=0):
    k = N(name); B = k.b.inputs; B['Base Color'].default_value = (*c, 1); B['Roughness'].default_value = rough; B['Metallic'].default_value = metal; return k.m
def colour(p, z):
    """base colour of the material that covers most of the block, so added parts belong to the outfit"""
    area = {}
    for o in J[p].children_recursive:
        if o.type == 'MESH' and owner(o) == p and not o.get('dress'):
            for f in o.data.polygons:
                if f.material_index < len(o.data.materials): m = o.data.materials[f.material_index]; area[m] = area.get(m, 0)+f.area
    for m in sorted(area, key=area.get, reverse=True):
        B = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None) if m and m.use_nodes else None
        if not B: continue
        if not B.inputs['Base Color'].links: return np.array(B.inputs['Base Color'].default_value)[:3]
        im = next((n.image for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image and n.image.size[0]), None)
        if im: a = np.array(im.pixels[:]).reshape(-1, im.channels); a = a[a[:, 3] > .5] if im.channels == 4 else a; return np.median(a[::97, :3], 0)**2.2
    return np.array((.08, .08, .09))
if not RAW:
    for o in meshes(): soften(o)
    D = CFG.get('dress', []); low = {p: (box([o for o in J[p].children_recursive if o.type == 'MESH'])[0][2]-J[p].matrix_world.translation.z) if any(o.type == 'MESH' for o in J[p].children_recursive) else -2 for p in PIVOTS[1:]}
    for i, p in enumerate(('Arm_L', 'Arm_R')):
        if 'cuffs' in D: ring('Cuff', p, low[p]+.46, low[p]+.66, .050, tint('Dress cloth cuff', colour(p, 0)*.55), i)
    for i, p in enumerate(('Leg_L', 'Leg_R')):
        if 'hems' in D: ring('Hem', p, low[p]+.30, low[p]+.50, .045, tint('Dress cloth hem', colour(p, 0)*.7), 4+i)
        if 'soles' in D: ring('Sole', p, low[p]-.01, low[p]+.15, .055, tint('Dress rubber', (.035, .035, .038), .75), 8+i, .9)
    if 'belt' in D:
        ring('Belt', 'Torso', -1., -.80, .050, tint('Dress leather', (.035, .020, .012), .5), 12, .8); y = box([o for o in J['Torso'].children_recursive if o.type == 'MESH' and owner(o) == 'Torso' and not o.get('dress')])[0][1]
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); m = bpy.data.meshes.new('Buckle'); bm.to_mesh(m); bm.free(); m.materials.append(tint('Dress metal', (.50, .47, .42), .35, 1)); o = bpy.data.objects.new('Buckle', m); COL.objects.link(o); o.parent = J['Torso']; o.scale = (.34, .07, .25); o.location = (0, y-.055, -.90); o['dress'] = 1; b = o.modifiers.new('Bevel', 'BEVEL'); b.width = .03; b.segments = 4
    if 'collar' in D: ring('Collar', 'Torso', .86, 1.05, .035, tint('Dress cloth collar', colour('Torso', .9)*.6), 16)

if opt('--extra') and not RAW: exec(compile(Path(opt('--extra')).read_text(encoding='utf8'), opt('--extra'), 'exec'))          # hand-made parts for this one character

# ------------------------------------------------------------------ surface: what each material is made of
KINDS = (('keep', r'screen|face ?decal|star|print'), ('glow', r'glow|neon|emis|furnace|coals|hot|molten|lava|laser'), ('metal', r'metal|silver|gold|iron|steel|nickel|chrome|chain|buckle|sun|blade|armou?r|bevel'), ('hair', r'hair|fringe|braid|beard|pearl|fur\b'),
         ('skin', r'skin|flesh|face|porcelain'), ('leather', r'leather|belt|boot|strap|walnut|binding|glove'), ('rubber', r'rubber|sole|carbon|obsidian'), ('cloth', r'cloth|shirt|pants|hood|tunic|sleeve|denim|knit|cape|scarf|fabric|robe|coat'))
def kind(m, B, use):
    for k, v in CFG.get('looks', {}).items():
        if k.lower() in m.name.lower(): return v
    for k, r in KINDS:
        if re.search(r, m.name, re.I): return k
    if not B.inputs['Emission Color'].links and B.inputs['Emission Strength'].default_value > .5 and max(B.inputs['Emission Color'].default_value[:3]) > .2: return 'glow'
    if B.inputs['Metallic'].links == () and B.inputs['Metallic'].default_value > .4: return 'metal'
    c = B.inputs['Base Color'].default_value; tex = bool(B.inputs['Base Color'].links)
    if use == {'Head'}: return 'skin' if tex or (c[0] > c[2]*1.2 and c[0] > .15) else 'hair'
    return 'cloth'
def surface(m, use):
    B = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None) if m.use_nodes else None
    if not B: return 'none'
    g = kind(m, B, use)
    if g in ('keep', 'glow'): return g
    k = N.__new__(N); k.m, k.t, k.b = m, m.node_tree, B; k.co = k.n('TexCoord').outputs['Object']; I = B.inputs; src = I['Base Color'].links[0].from_socket if I['Base Color'].links else None
    old = I['Normal'].links[0].from_socket if I['Normal'].links else None
    for n in k.t.nodes:
        if n.type == 'TEX_IMAGE': n.interpolation = 'Cubic'
    soc = src
    if not soc: r = k.n('RGB'); r.outputs[0].default_value = I['Base Color'].default_value; soc = r.outputs[0]
    def times(c, t, lo_, hi_): x = k.n('Mix', data_type='RGBA', blend_type='MULTIPLY'); x.inputs[0].default_value = 1; k.l(c, x.inputs[6]); k.l(k.mix(t, (lo_,)*3, (hi_,)*3), x.inputs[7]); return x.outputs[2]
    def nrm(*layers, r=.03):
        b = k.n('Bevel', samples=4); b.inputs[0].default_value = r; p = b.outputs[0]
        if old: p = old
        if src: bw = k.n('RGBToBW'); k.l(src, bw.inputs[0]); p = k.bump(bw.outputs[0], .45, .03, p)                # painted folds and seams gain real depth
        for h, s, d in layers: p = k.bump(h, s, d, p)
        k.l(p, I['Normal'])
    for s in ('Roughness', 'Metallic'):
        for l in list(I[s].links): k.t.links.remove(l) if g != 'metal' else None
    if g == 'cloth' or g == 'rubber':
        grime, fine = k.noise(1.5, 8, rough=.65), k.noise(48, 5, rough=.7); c = times(soc, k.ramp(grime, .32, .68), .52, 1.); worn = k.math('MULTIPLY', k.edge(.028), k.ramp(k.noise(17, 8, rough=.72), .42, .62))
        x = k.n('HueSaturation'); x.inputs['Saturation'].default_value = CFG.get('sat', .96); k.l(c, x.inputs['Color']); pale = times(soc, worn, 1.7, 1.7); k.l(k.mix(k.math('MULTIPLY', worn, .55), x.outputs[0], pale), I['Base Color'])          # rubbed corners fade to a lighter shade of the same cloth
        k.l(k.math('SUBTRACT', .92 if g == 'cloth' else .72, k.math('MULTIPLY', k.ramp(k.noise(.9, 7, rough=.6), .44, .62), .30)), I['Roughness']); I['Metallic'].default_value = 0
        tw = k.n('TexWave', wave_type='BANDS', bands_direction='DIAGONAL'); tw.inputs['Scale'].default_value = 42; tw.inputs['Distortion'].default_value = 1.6; tw.inputs['Detail Scale'].default_value = 3; k.l(k.co, tw.inputs['Vector'])
        wr = k.n('Mapping'); wr.inputs['Scale'].default_value = (1.6, 1.6, .75); k.l(k.co, wr.inputs[0]); folds = k.noise(2.1, 5, wr.outputs[0], .55)
        if g == 'cloth': nrm((folds, .62, .16), (k.math('ADD', k.math('MULTIPLY', tw.outputs['Fac'], .5), fine), .42, .014)); I['Sheen Weight'].default_value = .14; I['Sheen Roughness'].default_value = .45; k.l(soc, I['Sheen Tint'])
        else: nrm((fine, .25, .008))
        I['Specular IOR Level'].default_value = .35
    elif g == 'skin':
        pores, blot = k.noise(120, 4, rough=.6), k.noise(3.2, 5); k.l(times(soc, k.ramp(blot, .3, .7), .84, 1.04), I['Base Color']); k.l(k.math('ADD', .36, k.math('MULTIPLY', blot, .22)), I['Roughness']); I['Metallic'].default_value = 0
        I['Subsurface Weight'].default_value = .16; I['Subsurface Radius'].default_value = (.10, .035, .016); I['Subsurface Scale'].default_value = .5; nrm((k.noise(7, 5), .10, .03), (pores, .16, .006))
    elif g == 'hair':
        mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (70, 70, 1.1); k.l(k.co, mp.inputs[0]); st = k.noise(1, 6, mp.outputs[0], .7); k.l(times(soc, k.ramp(st, .30, .70), .50, 1.12), I['Base Color']); I['Roughness'].default_value = .38; I['Metallic'].default_value = 0; I['Specular IOR Level'].default_value = .5; nrm((st, .42, .022), r=.015)
    elif g == 'leather':
        v = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value = 34; k.l(k.co, v.inputs['Vector']); gr = k.ramp(v.outputs['Distance'], 0, .12); c = times(soc, k.ramp(k.noise(2, 8, rough=.7), .32, .68), .5, 1.1); w = k.math('MULTIPLY', k.edge(.022), k.ramp(k.noise(13, 7), .4, .6)); k.l(k.mix(k.math('MULTIPLY', w, .5), c, (.26, .17, .10)), I['Base Color'])
        k.l(k.math('ADD', .34, k.math('MULTIPLY', k.noise(4, 6), .34)), I['Roughness']); I['Metallic'].default_value = 0; nrm((k.noise(4, 5), .25, .04), (gr, .28, .008))
    elif g == 'metal':
        t = k.ramp(k.noise(9, 8, rough=.72), .36, .64); w = k.edge(.02); c = times(soc, t, .34, 1.); k.l(k.mix(k.math('MULTIPLY', w, .6), c, times(soc, w, 1.5, 1.5)), I['Base Color'])
        for l in list(I['Roughness'].links)+list(I['Metallic'].links): k.t.links.remove(l)
        I['Metallic'].default_value = 1; mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (4, 4, 70); k.l(k.co, mp.inputs[0]); k.l(k.math('SUBTRACT', .52, k.math('MULTIPLY', t, .26)), I['Roughness']); nrm((k.noise(22, 6, rough=.7), .28, .012), (k.noise(1, 4, mp.outputs[0], .7), .14, .006), r=.02)
    return g
if not RAW:
    use = {}
    for o in meshes():
        for m in o.data.materials:
            if m: use.setdefault(m, set()).add(owner(o))
    print('REPORT surfaces:', {m.name: surface(m, u) for m, u in use.items()})

# ------------------------------------------------------------------ save, then review pictures
for o in meshes():
    if any(re.search(p, o.name, re.I) for p in CFG.get('cloth', [])): o['cloth'] = 1
bpy.context.view_layer.update(); root = J['Root']; root['hero'] = json.dumps({k: CFG[k] for k in ('chest', 'hand', 'core', 'star', 'bands', 'thread', 'height') if k in CFG})
dg = bpy.context.evaluated_depsgraph_get()
for o in meshes():                                                               # bevels become real geometry so the film loads fast
    if o.modifiers: m = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); o.modifiers.clear(); o.data = m
Path(OUT).parent.mkdir(parents=True, exist_ok=True); bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=str(Path(OUT).resolve()), compress=True)
t2 = sum(len(p.vertices)-2 for o in meshes() for p in o.data.polygons); print(f'REPORT saved {OUT}: {tris} -> {t2} triangles, joints', {p: tuple(round(v, 2) for v in J[p].matrix_world.translation) for p in PIVOTS})
if VIEWS:
    Path(VIEWS).mkdir(parents=True, exist_ok=True); import os
    p = bpy.context.preferences.addons['cycles'].preferences; cpu = os.environ.get('CPU'); S.render.engine = 'CYCLES'; c = S.cycles
    if not cpu:
        p.compute_device_type = 'OPTIX'; p.get_devices()
        for d in p.devices: d.use = d.type == 'OPTIX'
        c.device = 'GPU'
    c.samples = 48; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE' if cpu else 'OPTIX'; S.render.resolution_x, S.render.resolution_y = 540, 720; S.view_settings.view_transform = 'AgX'
    w = bpy.data.worlds.new('W'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.045, .055, .07, 1)
    top = box([o for o in meshes()])[1][2]; hx = J['Arm_R'].matrix_world.translation
    def light(loc, to, col, e, size): d = bpy.data.lights.new('L', 'AREA'); d.energy = e; d.color = col; d.size = size; o = bpy.data.objects.new('L', d); COL.objects.link(o); o.location = loc; o.rotation_euler = (Vector(to)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False
    light((-5, -8, 8), (0, 0, 3), (1, .93, .84), 900, 3); light((7, 3, 6), (0, 0, 3), (.6, .78, 1), 900, 2); light((-6, 6, 5), (0, 0, 3), (.8, .9, 1), 500, 2); light((5, -8, 2), (0, 0, 3), (.7, .8, 1), 120, 5)
    cd = bpy.data.cameras.new('C'); cam = bpy.data.objects.new('C', cd); COL.objects.link(cam); S.camera = cam; cd.lens = 70
    for name, pos, to in (('1-front', (-4.5, -15.5, 4.2), (0, 0, top*.5)), ('2-back', (5, 15.5, 4.2), (0, 0, top*.5)), ('3-face', (-1.9, -7.2, 4.9), (0, 0, 4.55)), ('4-hand', (3.6, -6, 2.6), (hx.x, 0, 2.25))):
        cam.location = pos; cam.rotation_euler = (Vector(to)-Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); S.render.filepath = str(Path(VIEWS).resolve()/f'{name}.png'); bpy.ops.render.render(write_still=True)
