# Elbows, knees and ankles for block characters. Run by fight.py with exec.
# The limb stays one skin. It curves through a soft zone, the cloth bunches on the inside and stretches on the outside.
import bmesh
ZONE = dict(Arm=(-.52, -.94), Leg=(-.82, -1.12)); ANK = (-1.66, -1.80)
def arc(y, z, hi, lo, a):
    """bend the (y, z) plane by angle a between heights hi and lo. Below lo everything moves as one rigid piece."""
    if abs(a) < 1e-4: return y, z, np.zeros_like(z)
    w = hi-lo; t = np.clip((hi-z)/w, 0, 1); th = a*t; R = w/a
    cy, cz = R*(1-np.cos(th)), hi-R*np.sin(th); rest = np.where(z > hi, z-hi, np.where(z < lo, z-lo, 0.))
    return np.where(z > hi, y, cy+y*np.cos(th)+rest*-np.sin(th)*-1*-1), np.where(z > hi, z, cz+y*np.sin(th)+rest*np.cos(th)), t
class Limb:
    def __init__(s, node, kind, skip):
        s.node, s.kind, s.L = node, kind, []; s.k = float(node.get('len', 1.)); hi, lo = ZONE[kind];   # 'len': limb length against the stock 2 units, all heights scale with it
        bpy.context.view_layer.update(); inv = node.matrix_world.inverted()
        for o in node.children_recursive:
            if o.type != 'MESH' or o in skip: continue
            M_ = inv @ o.matrix_world; o.data = o.data.copy() if o.data.users > 1 else o.data; me = o.data; bm = bmesh.new(); bm.from_mesh(me); Mi = M_.inverted(); nz = (M_.to_3x3().transposed() @ Vector((0, 0, 1))).normalized()
            cuts = [c*s.k for c in list(np.linspace(hi+.10, lo-.10, 30))+([-1.64, -1.69, -1.73, -1.77, -1.82] if kind == 'Leg' else [])]
            for z in cuts: bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=Mi @ Vector((0, 0, z)), plane_no=nz, dist=1e-5)
            bm.to_mesh(me); bm.free()
            if me.has_custom_normals: bpy.context.view_layer.objects.active = o; bpy.ops.mesh.customdata_custom_splitnormals_clear()
            me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.set_sharp_from_angle(angle=radians(38))
            v = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', v); R = np.array(M_.to_3x3()); t = np.array(M_.translation); s.L.append((o, v.reshape(-1, 3)@R.T+t, np.linalg.inv(R), t))
        s.low = bpy.data.objects.new('Low', None); COL.objects.link(s.low); s.low.parent = node
    def shape(s, p, a, an=0.):
        """a: degrees of flex. Elbow brings the forearm forward, knee takes the shin back."""
        hi, lo = ZONE[s.kind]; p = np.asarray(p)/s.k; x, y, z = p.T; g = radians(a)*(-1 if s.kind == 'Arm' else 1); b = abs(a)/90
        if s.kind == 'Leg' and an: y, z, _ = arc(y, z, *ANK, radians(an))
        z0 = z.copy(); m = np.clip((hi-z0)/(hi-lo), 0, 1); m = 4*m*(1-m); inner = np.clip(-y*np.sign(g)*-1*2+.1, 0, 1.2)            # 1 on the side that folds
        fold = b*m*(.055*np.sin((z0-hi)*62+2.2*x)*inner+.045*(1-.5*inner)); r = np.maximum(np.hypot(x, y), .05); x = x+fold*x/r; y = y+fold*y/r*(1-.4*inner)
        y, z, _ = arc(y, z0, hi, lo, g); return np.stack([x, y, z], -1)*s.k
    def bend(s, a, an=0.):
        for o, p, Ri, t in s.L: o.data.vertices.foreach_set('co', ((s.shape(p, a, an)-t)@Ri.T).ravel()); o.data.update()
        q = s.shape(s.k*(np.array([[0, 0, -1.5], [0, -1, -1.5], [0, 0, -2.5]]) if s.kind == 'Arm' else np.array([[0, 0, -1.5], [0, -1, -1.5], [0, 0, -1.6]])), a); g = radians(a)*(-1 if s.kind == 'Arm' else 1); s.low.rotation_euler = (g, 0, 0); s.low.location = Vector(q[0])-Matrix.Rotation(g, 3, 'X') @ Vector((0, 0, -1.5*s.k))
    def tip(s, a, an=0.):
        """corners of the hand or sole, in limb space"""
        return s.shape(s.k*np.array([[x, y, -2.] for x in (-.5, .5) for y in (-.58, .5)]), a, an)
