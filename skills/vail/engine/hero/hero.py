# Any character in the film engine. Run by scene.py after rig.py when VAIL_HERO points at a .blend made by upgrade.py.
# It replaces the Veil class with one that has the same methods, so every shot, pose, power and camera works unchanged.
VeilBase = Veil
class Veil(VeilBase):
    def __init__(s, cfg):
        with bpy.data.libraries.load(str(Path(os.environ['VAIL_HERO']).resolve())) as (a, b): b.objects = a.objects
        s.parts = [o for o in b.objects if o]
        for o in s.parts: COL.objects.link(o); o.pass_index = 1
        s.J = J = {o.name.split('.')[0]: o for o in reversed(s.parts)}; h = json.loads(J['Root'].get('hero', '{}')); s.rig = empty('Rig', (0, 0, 0))
        for o in s.parts:
            if o.parent is None: o.parent = s.rig
        s.rest = {p: J[p].location.copy() for p in PIV}; s.cloth = []
        for p in PIV: J[p].rotation_mode = 'QUATERNION'
        for o in s.parts:
            if o.type == 'MESH' and o.get('cloth'):
                M0 = o.matrix_basis.copy(); v = np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co', v); R = np.array(M0.to_3x3()); t = np.array(M0.translation); s.cloth.append((o, v.reshape(-1, 3)@R.T+t, np.linalg.inv(R), t))
        s.pose(cfg); bpy.context.view_layer.update()
        if h.get('bands'):
            for i, a in enumerate(('Arm_L', 'Arm_R')): band(J[a], 11+i)
        if h.get('thread'): Ri = J['Arm_R'].matrix_world.to_3x3().inverted(); s.tassel = thread(J['Arm_R'], Ri @ Vector((-1, .25, 0)), Ri @ Vector((0, 0, -1)), 1, cfg.get('macro', 0))
        else: s.tassel = empty('NoTassel', (0, 0, 0), J['Arm_R'])
        c = Vector(h.get('chest', (0, -.60, .237))); s.star = star(J['Torso'], c, 1., 'star') if h.get('star') else empty('NoStar', c, J['Torso'])
        s.lamp = lamp('Core', 'POINT', c+Vector((0, -.25, -.1)), tuple(h.get('core', (.22, .48, 1))), 1, .12, parent=J['Torso']); s.seams = []
        if not h.get('star') and not h.get('core'): s.lamp.data.color = (.22, .48, 1)
        loose = {c[0] for c in s.cloth}; merge([o for o in s.parts if o not in loose]); s.moving = [s.rig, s.star, s.tassel]+[J[p] for p in PIV]
