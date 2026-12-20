# ---- the off-white graffiti letters across the sleeve fronts and the jacket fronts, spiky strokes with drips, and the small black print on the shirt
# glyphs: strokes in a unit cell, x 0..1, z 0..1 (z up). Each stroke is a ribbon that thins to a point at both ends.
GL = {
 'R': [[(.10, 0), (.12, .55), (.10, 1.0)], [(.10, 1.0), (.62, .98), (.80, .80), (.62, .58), (.14, .55)], [(.40, .56), (.78, .05), (.95, -.18)]],
 'O': [[(.50, 1.0), (.12, .80), (.08, .40), (.30, .02), (.70, .02), (.92, .40), (.86, .80), (.50, 1.0)]],
 'C': [[(.92, .86), (.55, 1.0), (.15, .80), (.08, .40), (.30, .04), (.70, .02), (.95, .20)]],
 'K': [[(.12, -.15), (.14, .50), (.10, 1.06)], [(.85, 1.0), (.16, .48)], [(.30, .60), (.80, .04), (.98, -.20)]],
 'S': [[(.92, .90), (.55, 1.0), (.15, .82), (.20, .58), (.75, .45), (.88, .20), (.55, .02), (.08, .12)]],
 'T': [[(-.05, .98), (.50, 1.04), (1.05, .96)], [(.52, 1.0), (.48, .40), (.50, -.25)]],
 'A': [[(.02, -.18), (.30, .55), (.52, 1.06)], [(.52, 1.06), (.75, .50), (.98, -.18)], [(.20, .35), (.82, .38)]],
}
def ribbon(pts, w):
    P = smooth_path([Vector((x, 0, z)) for x, z in pts], 6); n = len(P); L, R = [], []
    for i in range(n):
        t = (P[min(i+1, n-1)]-P[max(i-1, 0)]).normalized(); nrm = Vector((-t.z, 0, t.x)); u = i/(n-1)
        ww = w*min(1, 4*u, 4*(1-u))**.6*(1+.25*sin(i*1.7))                                  # pointed ends, a little rough along the stroke
        L.append(P[i]+nrm*ww); R.append(P[i]-nrm*ww)
    return [(p.x, p.z) for p in L+R[::-1]]
def glyph_polys(ch, x0, z0, wcell, hcell, w):
    out = []
    for st in GL[ch]:
        out.append(ribbon([(x0+x*wcell, z0+z*hcell) for x, z in st], w))
        x, z = st[-1]
        if z < .15:                                                                       # a drip below the stroke foot
            xd, zd = x0+x*wcell, z0+z*hcell; out.append([(xd-w*.45, zd+.02), (xd+w*.45, zd+.02), (xd+w*.25, zd-.12), (xd, zd-.16), (xd-w*.25, zd-.12)])
    return out
def print_panel(text, xa, xb, z0, h, yface, parent, w=.062):
    """lay the letters on a front face at y=yface, from xa to xb"""
    n = len(text); cell = (xb-xa)/n; g = Geo()
    for i, ch in enumerate(text):
        for poly in glyph_polys(ch, xa+cell*(i+.10), z0, cell*.80, h, w):
            if len(poly) < 3: continue
            V, F = flat(poly, [], 0, .006, lambda u, v, ww: Vector((u, yface-ww, v))); g.add(V, F)
    g.make('Graffiti '+text, S_['print'], parent, sharp=30)
print_panel('RO', -2.0, -1.06, 2.62, .92, -.508, 'Arm_L')
print_panel('CK', -1.0, -.32, 2.66, .88, -.551, 'Torso')
print_panel('ST', .32, 1.0, 2.66, .88, -.551, 'Torso')
print_panel('AR', 1.06, 2.0, 2.62, .92, -.508, 'Arm_R')
# the arms' letters must be built in the arm's own frame: Arm_L/Arm_R sit at x -1.52/1.52, z 3.92; mesh() keeps world placement, so the coordinates above are world
# shirt print: ROCKSTAR over a smaller second line, black on the white shirt between the jacket fronts
def text_geo(body, size, ext=.0006, spacing=1.0):
    cu = bpy.data.curves.new('txt', 'FONT'); cu.body = body; cu.size = size; cu.extrude = ext; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.space_character = spacing
    ob = bpy.data.objects.new('txt', cu); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); V = [tuple(v.co) for v in me.vertices]; F = [tuple(p.vertices) for p in me.polygons]
    bpy.data.objects.remove(ob); bpy.data.curves.remove(cu); bpy.data.meshes.remove(me); return V, F
g = Geo()
for body, size, zc in (('ROCKSTAR', .10, 3.55), ('WORLDWIDE', .065, 3.43)):
    V, F = text_geo(body, size, .003, 1.0); g.add([(tx, -.507-tz, zc+ty) for tx, ty, tz in V], F)
g.make('Shirt print', S_['printb'], 'Torso', sharp=30)
