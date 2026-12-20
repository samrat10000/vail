# ---- the off-white graffiti across sleeve, chest, chest and sleeve: ROCKSTAR in tall gothic blades, my own strokes traced by eye from photo 08.
# Each stroke is a blade whose width rises and falls along it; most end in long points, the feet hang down like drips and daggers.
# Strokes are merged with shapely, clipped to the cloth they are printed on, then laid on that surface as a thick screen print.
from shapely.geometry import Polygon, box as sbox, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
GL = {
 'R': [([(.20, 1.20), (.22, 1.0), (.22, .55), (.20, .10), (.14, -.38)], [0, .07, .08, .07, 0]),
       ([(.22, .98), (.50, 1.05), (.78, .92), (.84, .74), (.66, .58), (.30, .52)], [.035, .06, .075, .075, .06, .02]),
       ([(.40, .56), (.58, .36), (.74, .10), (.86, -.36)], [.02, .07, .075, 0]), ([(.82, .80), (1.02, .88)], [.03, 0]), ([(.20, .58), (.0, .68)], [.035, 0])],
 'O': [([(.55, 1.14), (.30, .96), (.14, .62), (.16, .24), (.34, .0), (.40, -.32)], [0, .05, .085, .08, .05, 0]),
       ([(.50, 1.02), (.76, .90), (.88, .56), (.80, .18), (.56, .0), (.40, -.02)], [0, .05, .075, .065, .04, 0]), ([(.86, .50), (1.04, .44)], [.03, 0]), ([(.16, .55), (-.04, .62)], [.035, 0])],
 'C': [([(.92, .86), (.84, .98), (.58, 1.06), (.30, .94), (.14, .62), (.14, .28), (.30, .04), (.58, -.02), (.88, .10)], [0, .04, .06, .075, .085, .08, .06, .04, 0]),
       ([(.24, .10), (.22, -.40)], [.05, 0]), ([(.40, 1.0), (.36, 1.24)], [.035, 0]), ([(.14, .50), (-.06, .56)], [.035, 0])],
 'K': [([(.20, 1.20), (.22, 1.0), (.22, .55), (.20, .10), (.14, -.38)], [0, .07, .08, .07, 0]),
       ([(.90, 1.16), (.62, .80), (.40, .60), (.24, .52)], [0, .06, .06, .02]), ([(.36, .60), (.56, .38), (.74, .10), (.88, -.36)], [.02, .07, .075, 0]), ([(.20, .58), (.0, .68)], [.035, 0])],
 'S': [([(.90, .90), (.80, 1.02), (.50, 1.06), (.24, .94), (.18, .74), (.34, .58), (.66, .46), (.84, .28), (.78, .08), (.50, -.02), (.20, .04), (.08, .16)],
        [0, .04, .06, .07, .07, .06, .07, .08, .07, .05, .03, 0]), ([(.70, .08), (.74, -.40)], [.05, 0]), ([(.20, .80), (.02, .96)], [.03, 0]), ([(.84, .30), (1.04, .36)], [.035, 0])],
 'T': [([(-.02, .96), (.20, 1.04), (.50, 1.04), (.80, 1.04), (1.02, .94)], [0, .05, .06, .05, 0]),
       ([(.50, 1.24), (.52, 1.0), (.52, .45), (.50, .05), (.46, -.42)], [0, .07, .085, .07, 0]), ([(.52, .58), (.32, .66)], [.03, 0]), ([(.52, .58), (.72, .66)], [.03, 0]), ([(1.0, .95), (1.08, .76)], [.025, 0])],
 'A': [([(.02, -.38), (.14, .10), (.32, .62), (.50, 1.18)], [0, .075, .07, 0]), ([(.48, 1.10), (.66, .62), (.82, .12), (.94, -.36)], [0, .06, .08, 0]),
       ([(.22, .40), (.50, .44), (.78, .38)], [.025, .04, .025]), ([(.50, 1.06), (.50, 1.30)], [.02, 0]), ([(.10, .22), (-.10, .30)], [.035, 0]), ([(.88, .12), (1.08, .20)], [.035, 0])],
}
def stroke(pts, ws, X, Z, h):
    """a blade along pts (cell units) with widths ws (in letter heights), placed by X(x), Z(z)"""
    P = smooth_path([Vector((X(x), 0, Z(z))) for x, z in pts], 10); n = len(P); W = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(ws)), ws)*h*1.3
    L, R = [], []
    for i in range(n):
        t = (P[min(i+1, n-1)]-P[max(i-1, 0)]).normalized(); nrm = Vector((-t.z, 0, t.x)); L.append((P[i]+nrm*W[i]).xz); R.append((P[i]-nrm*W[i]).xz)
    return Polygon([tuple(p) for p in L+R[::-1]]).buffer(0)
def word(text, xa, xb, z0, h, seed):
    g = random.Random(seed); n = len(text); cell = (xb-xa)/n; out = []
    for i, ch in enumerate(text):
        x0 = xa+cell*(i+.06); cw = cell*.88; zj = g.uniform(-.03, .03)*h; X = lambda x: x0+x*cw; Z = lambda z: z0+zj+z*h
        L = unary_union([stroke(p, w, X, Z, h) for p, w in GL[ch]]); out.append(affinity.rotate(L, g.uniform(-3, 3), origin=(x0+cw/2, z0+h/2)))
    return unary_union(out)
def lay(shape, clip, ysurf, name, parent, mat, lift=.0015, th=.0045, strip=.035):
    """cut the print into narrow vertical strips so it follows the curved cloth, then give it thickness; no walls inside the print"""
    sh = shape.intersection(clip); x0, z0, x1, z1 = sh.bounds; cuts = list(np.arange(x0-1e-4, x1+strip, strip)); V, F = [], []
    def edge_on_cut(a, b): return any(abs(a[0]-c) < 1e-7 and abs(b[0]-c) < 1e-7 for c in cuts)
    for k in range(len(cuts)-1):
        piece = sh.intersection(sbox(cuts[k], z0-1, cuts[k+1], z1+1))
        for pg in (piece.geoms if hasattr(piece, 'geoms') else [piece]):
            if pg.geom_type != 'Polygon' or pg.area < 1e-7: continue
            loops = [list(pg.exterior.coords)[:-1]]+[list(r.coords)[:-1] for r in pg.interiors]
            tri = mathutils.geometry.tessellate_polygon([[Vector((x, z, 0)) for x, z in L] for L in loops]); pts = [p for L in loops for p in L]; m = len(pts); b = len(V)
            V += [Vector((x, ysurf(x, z)-lift, z)) for x, z in pts]+[Vector((x, ysurf(x, z)-lift-th, z)) for x, z in pts]
            for a_, b_, c_ in tri: F += [(b+a_, b+b_, b+c_), (b+m+c_, b+m+b_, b+m+a_)]
            o_ = 0
            for L in loops:
                q_ = len(L)
                for i in range(q_):
                    j = (i+1) % q_
                    if not edge_on_cut(L[i], L[j]): F.append((b+o_+i, b+o_+j, b+m+o_+j, b+m+o_+i))
                o_ += q_
    return mesh(name, V, F, mat, parent, sharp=40)
H_, Z0_ = .88, 2.56
for txt, xa, xb, par, side in (('RO', -1.97, -1.08, 'Arm_L', -1), ('CK', -.99, -.06, 'Torso', -1), ('ST', .06, .99, 'Torso', 1), ('AR', 1.08, 1.97, 'Arm_R', 1)):
    shp = word(txt, xa, xb, Z0_, H_, sum(map(ord, txt)))
    if par == 'Torso':
        zz = np.linspace(2.26, ZT-.03, 40); edge = [(side*(gap(z)+.085), z) for z in zz]
        clip = Polygon([(side*.985, 2.26)]+edge+[(side*.985, ZT-.03)]); ys = lambda x, z: jy(x, z)-JO
    else:
        xc = side*1.52; clip = sbox(xc-.47, 2.45, xc+.47, 3.93); ys = (lambda xc_: (lambda x, z: sleeve_y(x-xc_, z)))(xc)
    lay(shp, clip, ys, 'Graffiti '+txt, par, S_['print'])
# shirt print: ROCKSTAR over a smaller second line, black on the white shirt, mostly hidden by the jacket like in the photo
def text_geo(body, size, ext=.0006, spacing=1.0):
    cu = bpy.data.curves.new('txt', 'FONT'); cu.body = body; cu.size = size; cu.extrude = ext; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.space_character = spacing
    ob = bpy.data.objects.new('txt', cu); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); V = [tuple(v.co) for v in me.vertices]; F = [tuple(p.vertices) for p in me.polygons]
    bpy.data.objects.remove(ob); bpy.data.curves.remove(cu); bpy.data.meshes.remove(me); return V, F
g = Geo()
for body, size, zc, sp in (('ROCKSTAR', .135, 3.66, 1.05), ('WORLDWIDE', .07, 3.53, 1.2)):
    V, F = text_geo(body, size, .0015, sp); g.add([(tx, -.4955-.0015-tz, zc+ty) for tx, ty, tz in V], F)
g.make('Shirt print', S_['printb'], 'Torso', sharp=30)
