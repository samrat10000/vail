# The awakened Veil from MOONFALL inside this film, the slow change from hoodie to hood, the crater, and the numbers the aura pass needs.
import bpy, bmesh, os, math, random, json, numpy as np
from math import radians, sin, cos, pi, exp
from mathutils import Vector, Matrix, Euler, noise
import world, people
V3 = Vector; HERE = os.path.dirname(os.path.abspath(__file__)); U = world.U; FAR = V3((0, -9999, 0)); D = {}; SEAM = []
class Final(world.Final):
    """the MOONFALL Veil: shipped Veil.glb, riveted iron on both wrists, red braid on the left"""
    def __init__(s):
        world.col('C_Warden'); s.n = 'Warden'; s.k = 1; s.sp = 0; s.mouth = None
        with bpy.data.libraries.load(os.path.join(HERE, '../work/moonveil.blend')) as (a, b): b.objects = a.objects
        new = [o for o in b.objects if o]
        for o in new: world.CUR[0].objects.link(o)
        bpy.context.view_layer.update(); g = lambda n: next(o for o in new if o.name.split('.')[0] == n); s.root = world.empty('Warden'); s.lift = world.empty('Wlift', par=s.root); s.lift.scale = (U,)*3; s.no = {}
        for o in new:
            if o.parent is None: o.parent = s.lift
        bpy.context.view_layer.update(); s.base = -min((o.matrix_world @ V3(c)).z for o in new if o.type == 'MESH' for c in o.bound_box)
        for k, n in dict(al='Arm_R', ar='Arm_L', ll='Leg_R', lr='Leg_L', h='Head', t='Torso').items(): o = g(n); o.rotation_mode = 'XYZ'; s.no[k] = (o, o.rotation_euler.copy())
        for o in new:
            if o.name.split('.')[0] in ('Iron band', 'Rivets'): o.name = 'iron_'+o.name.replace(' ', '')
        s.star = world.empty('starpt', par=s.no['t'][0]); s.star.location = (0, -.92, .237); s.new = new
        for m in {x.material for o in new for x in o.material_slots if x.material}:
            v = m.node_tree.nodes.get('SEAM')
            if v: v.outputs[0].default_value = 0; SEAM.append(v.outputs[0]); m.cycles.emission_sampling = 'NONE'
    def joints(s):
        """elbows and knees like in THE LAST BOW. The model is not changed, its cloth only folds"""
        ns = dict(bpy=bpy, np=__import__('numpy'), Vector=Vector, Matrix=Matrix, radians=radians, COL=bpy.data.collections['C_Warden']); exec(compile(open(os.path.join(HERE, '../../../skills/vail/engine/fight/joints.py'), encoding='utf8').read(), 'joints.py', 'exec'), ns); s.np = ns['np']; s.K = {k: ns['Limb'](s.no[k][0], 'Arm' if k[0] == 'a' else 'Leg', set()) for k in ('al', 'ar', 'll', 'lr')}; s.last = {}
        for k in ('al', 'ar'):
            for o in [o for o in s.no[k][0].children if o.type == 'CURVE']: M = o.matrix_parent_inverse.copy(); o.parent = s.K[k].low; o.matrix_parent_inverse = M
    def belt(s, a):
        """the body folds at the belt, not in mid chest"""
        o = s.no['t'][0]; s.tr = getattr(s, 'tr', None) or o.location.copy(); a = radians(a); o.location = s.tr+V3((0, -sin(a), cos(a)-1))*.85
    def pose(s, p, t, talk=0., walk=None):
        if not hasattr(s, 'K'): s.joints()
        np = s.np; q = dict(p)
        for k, x in (('al', 1), ('ar', -1), ('ll', 1), ('lr', -1)): o, r0 = s.no[k]; f, a, e = q[k]; o.rotation_euler = (r0.x+radians(-f), r0.y+radians(-x*a), r0.z)
        for k in 'th': o, r0 = s.no[k]; a, c, d = q[k]; o.rotation_euler = (r0.x+radians(a+sin(t*1.6)*.8), r0.y+radians(d), r0.z+radians(c))
        s.belt(q['t'][0]); gr = q.get('gr', 0); B = {k: (q[k][2], (max(-56, min(56, q[k][0]-q[k][2]))*gr-18*(1-gr)*min(1, abs(q[k][2])/40)) if k[0] == 'l' else 0.) for k in s.K}
        for k, b in B.items():
            if s.last.get(k) != b: s.K[k].bend(*b); s.last[k] = b
        z = s.base
        if gr:   # the lowest of both soles and both knees stands on the floor
            s.lift.location.z = 0; bpy.context.view_layer.update(); R = np.array(s.root.matrix_world.inverted()); L = []
            for k in ('ll', 'lr'): W = R @ np.array(s.no[k][0].matrix_world); T = np.concatenate([s.K[k].tip(*B[k]), s.K[k].shape(np.array([[x, -.5, h] for x in (-.5, .5) for h in (-.86, -.97, -1.08)]), *B[k])]); L.append((T@W[:3, :3].T+W[:3, 3])[:, 2].min())
            z = lp1(s.base, -min(L), gr)
        s.lift.location.z = z+(0 if q['up'] is None else q['up']-2*U)
        if q.get('fd'):   # he leans until the fist is on the stone
            (o, r0), (oa, ra) = s.no['t'], s.no['al']; a0 = q['t'][0]; f0 = q['al'][0]; R = s.root.matrix_world.inverted(); best = a0
            for a in np.arange(a0, 76, 1.5):   # the arm stays upright while the back bends
                s.belt(a); o.rotation_euler.x = r0.x+radians(a); oa.rotation_euler.x = ra.x+radians(-a-8); bpy.context.view_layer.update(); W = np.array(R @ oa.matrix_world); best = a; low = (s.K['al'].tip(*B['al'])@W[:3, :3].T+W[:3, 3])[:, 2].min()
                if low < .03: break
            s.belt(lp1(a0, best, q['fd'])); o.rotation_euler.x = r0.x+radians(lp1(a0, best, q['fd'])); oa.rotation_euler.x = ra.x-radians(lp1(f0, best+8, q['fd']))
            if os.environ.get('DRY'): print('SHOT FIST lean', round(a0), best, 'gap', round(float(low), 3))
def lp1(a, b, u): return a+(b-a)*u
def group(n, sign):
    """hides one side of a ragged line that climbs along the body, and lights the line itself"""
    t = bpy.data.node_groups.new(n, 'ShaderNodeTree'); t.interface.new_socket('S', in_out='INPUT', socket_type='NodeSocketShader'); t.interface.new_socket('S', in_out='OUTPUT', socket_type='NodeSocketShader'); N = t.nodes.new; L = t.links.new; gi, go = N('NodeGroupInput'), N('NodeGroupOutput')
    def M(op, a, b): q = N('ShaderNodeMath'); q.operation = op; [L(v, q.inputs[i]) if hasattr(v, 'links') else setattr(q.inputs[i], 'default_value', v) for i, v in enumerate((a, b))]; return q.outputs[0]
    g = N('ShaderNodeNewGeometry').outputs['Position']; o = N('ShaderNodeCombineXYZ'); o.name = 'O'; a = N('ShaderNodeCombineXYZ'); a.name = 'A'; T = N('ShaderNodeValue'); T.name = 'T'; s = N('ShaderNodeVectorMath'); s.operation = 'SUBTRACT'; L(g, s.inputs[0]); L(o.outputs[0], s.inputs[1]); d = N('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; L(s.outputs[0], d.inputs[0]); L(a.outputs[0], d.inputs[1])
    nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 7; nz.inputs['Detail'].default_value = 5; nz.inputs['Roughness'].default_value = .65; L(g, nz.inputs['Vector']); h = M('SUBTRACT', M('ADD', d.outputs['Value'], M('MULTIPLY', M('SUBTRACT', nz.outputs['Fac'], .5), .55)), T.outputs[0])
    tr = N('ShaderNodeBsdfTransparent'); em = N('ShaderNodeEmission'); em.inputs[0].default_value = (.30, .58, 1, 1); em.inputs[1].default_value = 16; hid = M('GREATER_THAN', M('MULTIPLY', h, sign), 0.); near = M('LESS_THAN', M('ABSOLUTE', h, 0), .018)
    m1 = N('ShaderNodeMixShader'); L(near, m1.inputs[0]); L(gi.outputs[0], m1.inputs[1]); L(em.outputs[0], m1.inputs[2]); m2 = N('ShaderNodeMixShader'); L(hid, m2.inputs[0]); L(m1.outputs[0], m2.inputs[1]); L(tr.outputs[0], m2.inputs[2]); L(m2.outputs[0], go.inputs[0]); T.outputs[0].default_value = 1000*sign; return t
def inject(objs, t):
    C = {}
    for o in objs:
        for s in o.material_slots:
            m = s.material
            if not m or not m.use_nodes: continue
            if m.name not in C:
                c = m.copy(); c.name = m.name+'_d'; C[m.name] = C[c.name] = c; n = c.node_tree; out = next((x for x in n.nodes if x.type == 'OUTPUT_MATERIAL' and x.is_active_output), None)
                if not out or not out.inputs[0].links: continue
                f = out.inputs[0].links[0].from_socket; q = n.nodes.new('ShaderNodeGroup'); q.node_tree = t; n.links.new(f, q.inputs[0]); n.links.new(q.outputs[0], out.inputs[0])
            s.link = 'OBJECT'; s.material = C[m.name]
def build(w, CH, DIST):
    D['v'], D['w'] = group('DISV', -1), group('DISW', 1); inject([o for o in w.COLS['C_Veil'].objects if o.type in ('MESH', 'CURVE')], D['v']); inject([o for o in w.COLS['C_Warden'].objects if o.type == 'MESH'], D['w']); SEAM[:] = [m.node_tree.nodes['SEAM'].outputs[0] for m in bpy.data.materials if m.name.endswith('_d') and m.node_tree.nodes.get('SEAM')]
    for n in ('C_Veil', 'C_Warden'):
        for o in w.COLS[n].objects: o.pass_index = 1
    for o, *_ in DIST['B']:
        for q in [o]+list(o.children_recursive): q.pass_index = 5
    # the crater: the floor of the ledge breaks into plates around him
    import dress; dress.into(w, 'P_calm'); r = random.Random(7); m = w.MATS['wet']; PL = []
    R = [0, .55, 1.15, 1.95, 2.9]; K = [5, 9, 13, 17]
    for i, n in enumerate(K):
        off = r.random()*6
        for j in range(n):
            a0, a1 = off+2*pi*j/n, off+2*pi*(j+1)/n; r0, r1 = R[i], R[i+1]; j0 = [r.uniform(-.12, .12) for _ in range(6)]; P = [(r0, a0), (r1+j0[0], a0+j0[1]*.6), (r1+j0[2]*2, (a0+a1)/2), (r1+j0[3], a1+j0[4]*.3), (r0, a1)]; Q = [V3((cos(a)*q, sin(a)*q, 0)) for q, a in P]; c = sum(Q, V3())/len(Q); Q = [c+(q-c)*.985-c for q in Q]; bm = bmesh.new(); th = .16+.10*r.random(); lo = [bm.verts.new((q.x*.86, q.y*.86, -th)) for q in Q]; hi = [bm.verts.new((q.x, q.y, 0)) for q in Q]; k = len(Q)
            bm.faces.new(hi); bm.faces.new(lo[::-1]); [bm.faces.new((lo[x], lo[(x+1) % k], hi[(x+1) % k], hi[x])) for x in range(k)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.012, segments=2, affect='EDGES'); o = w.mesh('plate', bm, m, False); people.link(o, None, FAR); PL.append((o, c, r.random(), r.uniform(.6, 1.4), i, (r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1))))
    D['pl'] = PL; g = people.glow('cratglow', (.16, .42, 1), 5); bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=48, radius=1.7); o = w.mesh('craterg', bm, g, False); people.link(o, None, FAR); D['cg'] = o; D['cm'] = next(n for n in g.node_tree.nodes if n.type in ('EMISSION', 'BSDF_PRINCIPLED'))
    D['rim'] = w.lamp('fkeyA', 'POINT', FAR, 1, (.50, .72, 1), .6); D['rim2'] = w.lamp('fkeyB', 'POINT', FAR, 1, (.50, .72, 1), .6)
    for o in (D['rim'], D['rim2']): o.visible_camera = o.visible_glossy = o.visible_transmission = False
def attach(World, CH):
    r0 = World.reset
    def reset(W):
        r0(W); W.fx = {}; W.stones = []
        for k, s in (('v', -1), ('w', 1)): D[k].nodes['T'].outputs[0].default_value = 1000*s
        for v in SEAM: v.default_value = 0
        for p in D['pl']: p[0].location = FAR
        D['cg'].location = D['rim'].location = D['rim2'].location = FAR
    def body(W, n, c, yaw=0., pitch=0., roll=0., h=1.15):
        """place somebody by the middle of the body. pitch -90 lies on the back. Turn order: roll, pitch, then yaw"""
        r = CH[n].root; R = Matrix.Rotation(radians(yaw), 3, 'Z') @ Matrix.Rotation(radians(pitch), 3, 'X') @ Matrix.Rotation(radians(roll), 3, 'Y'); r.rotation_mode = 'XYZ'; r.rotation_euler = R.to_euler(); r.location = V3(c)-R @ V3((0, 0, h)); bpy.context.view_layer.update(); return R @ V3((0, 0, 1))
    def flyv(W, n, p, f, bank=0.):
        """hood along f, face to the ground, bank turns him round his own length"""
        z = V3(f).normalized(); up = V3((0, 0, 1)); y = (up-z*up.dot(z)).normalized(); R = Matrix((y.cross(z), y, z)).transposed(); R = R @ Matrix.Rotation(radians(bank), 3, 'Z'); r = CH[n].root; r.rotation_mode = 'XYZ'; r.rotation_euler = R.to_euler(); r.location = V3(p)-R @ V3((0, 0, 1.15)); bpy.context.view_layer.update()
    def change(W, k):
        """0: nothing changed. 1: all changed. Climbs from the soles to the hood"""
        r = CH['Warden'].root; A = (r.matrix_world.to_3x3() @ V3((0, 0, 1))).normalized(); O = r.matrix_world.translation; T = -.35+k*2.75
        for g in (D['v'], D['w']):
            for n, v in (('O', O), ('A', A)): [setattr(g.nodes[n].inputs[i], 'default_value', v[i]) for i in range(3)]
            g.nodes['T'].outputs[0].default_value = T
        W.fx.update(O=list(O), A=list(A), T=T)
    def seams(W, k):
        for v in SEAM: v.default_value = 7*k
    def aura(W, k, **kw): W.fx.update(aura=k, **kw)
    def glowl(W, p, e, q=None, e2=0.):
        D['rim'].location = p; D['rim'].data.energy = max(.01, e)
        if q: D['rim2'].location = q; D['rim2'].data.energy = max(.01, e2)
    def crater(W, p, t, force=1., glow=1.):
        """t: seconds since the hit. Plates jump, tip outwards and settle"""
        if t < 0: return
        for o, c, u, s, i, a in D['pl']:
            d = max(0, t-.03*i); up = (1.5-.30*i)*s*force; z = up*d-4.9*d*d; T = 2*up/9.8; rest = .05*force*(1.5-.2*i)*u; z = max(z, rest) if d < T else rest; q = min(1, d/T); out = V3((c.x, c.y, 0)).normalized() if c.length > .01 else V3((0, 1, 0)); tip = (.05+.22*u)*force*q; ax = V3((-out.y, out.x, 0)); o.location = V3(p)+c*(1+.16*q*force)+V3((0, 0, z+.03)); o.rotation_euler = (Matrix.Rotation(-tip, 3, ax) @ Euler((a[0]*.9*sin(pi*q), a[1]*.9*sin(pi*q), a[2]*.3*q)).to_matrix()).to_euler()
        D['cg'].location = V3(p)+V3((0, 0, .015)) if glow > .01 else FAR; n = D['cm']; s = n.inputs['Emission Strength'] if 'Emission Strength' in n.inputs else n.inputs['Strength']; s.default_value = 9*glow
    def starpos(W): bpy.context.view_layer.update(); return CH['Warden'].star.matrix_world.translation
    P = world.ps
    for n_ in ('land', 'beaten', 'hero', 'shield', 'reachdown', 'stand', 'relaxed', 'lookhand'):
        if n_ in world.POSE: world.POSE[n_]['gr'] = 1
    world.POSE.update(onehand=P(al=(165, 14, 6), ar=(8, 40, 30), ll=(4, 14, 6), lr=(-4, 14, 6), t=(-3, 0, 4), h=(-8, 18, 0)), dead=P(ar=(150, 38, 10), al=(2, 22, 10), ll=(2, 16, 6), lr=(-4, 9, 4), h=(6, 38, 10)), limp=P(al=(-52, 26, 6), ar=(-60, 22, 6), ll=(-16, 9, 10), lr=(-26, 7, 22), t=(-10, 0, 0), h=(-34, 0, 6)), power=P(al=(4, 38, 6), ar=(4, 38, 6), ll=(3, 10, 4), lr=(-3, 10, 4), t=(-3, 0, 0), h=(4, 0, 0)), drop=P(al=(20, 62, 6), ar=(150, 20, 6), ll=(38, 8, 20), lr=(-14, 8, 20), t=(6, 0, 0), h=(16, 0, 0)), fist=P(ll=(-8, 14, 84), lr=(82, 24, 84), t=(50, 0, 0), al=(56, 8, 4), ar=(-62, 44, 30), h=(-14, 0, 0), gr=1, fd=1), firm=P(ll=(-12, 9, 76), lr=(76, 13, 78), t=(16, 0, 0), al=(-14, 22, 26), ar=(-6, 20, 30), h=(-4, 0, 0), gr=1), catch=P(al=(92, 10, 4), ar=(100, 6, 4), ll=(-6, 6, 10), lr=(-18, 6, 20), t=(8, 0, 0), h=(-14, 0, 0)), cast=P(al=(96, 24, 4), ar=(96, 24, 4), ll=(6, 12, 8), lr=(-16, 10, 16), t=(4, 0, 0), h=(2, 0, 0)), haul=P(al=(46, 34, 8), ar=(46, 34, 8), ll=(20, 14, 20), lr=(-22, 12, 24), t=(-16, 0, 0), h=(18, 0, 0)), fly=P(al=(178, 0, 4), ar=(-22, 12, 4), ll=(-4, 4, 4), lr=(-12, 6, 10), h=(-40, 0, 0)), glide=P(al=(-24, 26, 4), ar=(-24, 26, 4), ll=(-4, 6, 4), lr=(-10, 6, 8), h=(-38, 0, 0)))
    for f in (reset, starpos, flyv, body, change, seams, aura, glowl, crater): setattr(World, f.__name__, f)
def dump(W, cam, sc, path, T, face=None):
    """screen numbers for the aura pass"""
    w, h = sc.render.resolution_x, sc.render.resolution_y; M = cam.matrix_world; R, Up, F = (M.to_3x3() @ V3(a) for a in ((1, 0, 0), (0, 1, 0), (0, 0, -1))); e = M.translation; s = 18/cam.data.lens; tx, ty = (s, s*h/w) if w >= h else (s*w/h, s)
    def P(p): v = V3(p)-e; z = v.dot(F); z = z if abs(z) > 1e-3 else 1e-3; return [v.dot(R)/z/tx, v.dot(Up)/z/ty, z]
    q = {k: v for k, v in W.fx.items()}; q.update(T=q.get('T', 0), time=T, tx=tx, ty=ty, eye=list(e), R=list(R), U=list(Up), F=list(F), blk=U)
    for k in ('core', 'feet', 'gcore', 'burstP', 'ringP'):
        if k in q: q[k+'_s'] = P(q[k])
    if 'flowv' in q: a, b = P(q['core']), P(V3(q['core'])+V3(q['flowv']).normalized()*.5); q['flow'] = [(b[0]-a[0])*w/h, b[1]-a[1]]
    if 'stream' in q: q['stream_s'] = [P(p)+[r/max(.05, abs(P(p)[2]))/ty] for p, r in q['stream']]; q.pop('stream')
    if q.get('coreP') and face: q['coreP'] *= max(0., min(1., -V3(face).dot((V3(q['core'])-e).normalized())*2.2+.1))
    json.dump({k: (list(v) if isinstance(v, (tuple, Vector)) else v) for k, v in q.items()}, open(path, 'w'))
