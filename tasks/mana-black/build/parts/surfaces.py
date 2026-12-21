# ---- surfaces: the camouflage (generated here, not copied from the photo), lettering, small prints
def vnoise(h, w, cy, cx, seed):
    """smooth value noise on an h x w grid with cy x cx cells"""
    r = np.random.default_rng(seed); g = r.random((cy+3, cx+3))
    y = np.linspace(0, cy, h, endpoint=False); x = np.linspace(0, cx, w, endpoint=False); iy, ix = y.astype(int), x.astype(int); fy, fx = y-iy, x-ix
    sy, sx = fy*fy*(3-2*fy), fx*fx*(3-2*fx)
    a, b = g[iy][:, ix], g[iy][:, ix+1]; c, d = g[iy+1][:, ix], g[iy+1][:, ix+1]
    top = a+(b-a)*sx[None]; bot = c+(d-c)*sx[None]; return top+(bot-top)*sy[:, None]
def blocky(m, by, bx):
    """sample a mask on a coarse grid and blow it back up: the stepped, square-cornered edges of a printed digital camouflage"""
    h, w = m.shape; ys = (np.arange(h)//by)*by+by//2; xs = (np.arange(w)//bx)*bx+bx//2
    return m[np.minimum(ys, h-1)][:, np.minimum(xs, w-1)]
def camo_image(W=2048, H=960):
    """digital camouflage as in photo 04: light-grey patches, a mid-grey band round them, stepped square edges that break into
    small square islands; dense on the rear two thirds of the tank, fading toward the front. Generated from noise, not copied."""
    out = np.zeros((H, W, 4), 'f4'); out[..., 3] = 1
    for side in (0, 1):
        sl = slice(side*W//2, (side+1)*W//2); w = W//2; seed = 11+side*7
        f = .24*vnoise(H, w, 16, 13, seed)+.46*vnoise(H, w, 37, 30, seed+1)+.18*vnoise(H, w, 87, 70, seed+2)+.10*vnoise(H, w, 200, 160, seed+3)
        rank = f.argsort(axis=None).argsort().reshape(f.shape)/f.size
        fray = .6*vnoise(H, w, 190, 150, seed+6)+.4*vnoise(H, w, 450, 360, seed+7)
        q = vnoise(H, w, 87, 70, seed+4)
        y = np.linspace(0, .6, w)-.45; z = np.linspace(.60, 1.35, H)[:, None]; px = 596-y*PPM
        pf = 650+(1.0-z)*200                                                                          # front edge of the pattern: further forward low down, as in 04
        cover = np.clip((pf-px[None])/28, 0, 1)**.8; frac = .52*cover*np.clip((z-.66)/.06, 0, 1)
        shroud = np.exp(-((px[None]-708)/18)**2-((z-.925)/.05)**2)                                      # the small grey patch high on the front shroud
        r = rank+.035*(q-.5)+.06*(fray-.5)
        B1, B2 = (5, 6), (3, 3)                                                                       # print cells about 4 and 2 mm
        light = blocky(r > 1-frac, *B1) | blocky((r > 1-frac-.03) & (fray > .62), *B2)
        light &= ~blocky((r < 1-frac+.03) & (vnoise(H, w, 300, 240, seed+8) > .72), *B2)               # square bites out of the edges
        mid = blocky((r > 1-frac-.06) & (vnoise(H, w, 40, 32, seed+5) > .52), *B1) & ~light
        mid |= blocky((shroud*(.60+.9*fray) > .60) & (vnoise(H, w, 300, 240, seed+9) > .35), *B2) & ~light
        mid |= blocky((r > 1-frac-.14) & (fray > .70), *B2) & ~light
        isl = blocky((r > 1-frac-.18) & (fray > .80) & (q > .5) & (frac > .02), *B2) & ~light & ~mid
        out[:, sl, 0] = light | isl; out[:, sl, 1] = mid
    im = bpy.data.images.new('Mana camouflage', W, H, alpha=False, float_buffer=False); im.pixels.foreach_set(out.ravel()); im.pack(); return im
CAMO = camo_image()
su, sv = .5/.6, 1/.75
M['camo_paint'] = paint('Paint camo', camo=(CAMO, su, .60, .45*su, sv))
for o in bpy.data.objects:
    if o.type == 'MESH' and (o.name.startswith('Tank') and 'rail' not in o.name and 'lower' not in o.name or o.name.startswith('Under seat panel')):
        o.data.materials[0] = M['camo_paint']
# ---- lettering, as raised geometry
def text_geo(body, size, ext=.0004, spacing=1.0):
    cu = bpy.data.curves.new('txt', 'FONT'); cu.body = body; cu.size = size; cu.extrude = ext; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.space_character = spacing
    ob = bpy.data.objects.new('txt', cu); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); V = [tuple(v.co) for v in me.vertices]; F = [tuple(p.vertices) for p in me.polygons]
    bpy.data.objects.remove(ob); bpy.data.curves.remove(cu); bpy.data.meshes.remove(me); return V, F
M['print'] = plastic('Print off-white', (.55, .55, .53), .55)
M['print_grey'] = plastic('Print grey', (.16, .16, .165), .5)
# HIMALAYAN along the outer face of each fork guard, reading downwards as in photo 10
for x in (-FX, FX):
    s = np.sign(x); V, F = text_geo('HIMALAYAN', .016, .0004, 1.05); V2 = []
    for tx, ty, tz in V:
        t = .225-tx; w = 1+.25*(t-.07)/.275; a = pi/2+(ty*s)/(.0345*w); r = .0345*w+.0036+tz
        V2.append(L(t, x)+((-BX)*cos(a)+Vector((s, 0, 0))*sin(a))*r)
    mesh('Guard lettering', V2, F, M['print'], 'Fork_Lower', sharp=30)
# faint HIMALAYAN on the side of the seat near the back, a small 450 on each side-panel inset
for s in (-1, 1):
    V, F = text_geo('HIMALAYAN', .012, .0003, 1.1); y0, z0 = ph(278, 307); so = bpy.data.objects['Seat']; V2 = []
    for tx, ty, tz in V:                                                              # printed on the seat's curved side: cast in to find it
        q = Vector((s*.3, y0+s*tx, z0+ty)); hit, loc, nrm, _ = so.ray_cast(q, Vector((-s, 0, 0))); V2.append(Vector((loc.x+s*(.0002+tz), q.y, q.z)) if hit else Vector((s*.0905, q.y, q.z)))
    mesh('Seat lettering', V2, F, M['print_grey'], sharp=30)
    V, F = text_geo('450', .010, .0002, 1.0); y1, z1 = ph(305, 398)
    mesh('Panel mark', [Vector((s*(.1263+tz), y1+s*tx, z1+ty)) for tx, ty, tz in V], F, M['print'], sharp=30)
# raised size and TUBELESS lettering on both sidewalls of both tyres
for tag, A, rb, R, txts, par, bw in (('F', AF, .2667, .3475, (('90/90-21', .012, .30, .25), ('TUBELESS', .012, .30, 1.15), ('CEAT', .030, .52, .62), ('CEAT', .030, .52, 1.62), ('GRIPP F', .019, .62, 1.95), ('GRIPP F', .019, .62, .95)), 'Wheel_F', .029),
                                      ('R', AR, .2159, .328, (('140/80-17', .012, .30, .25), ('TUBELESS', .012, .30, 1.15), ('CEAT', .034, .50, .62), ('CEAT', .034, .50, 1.62), ('GRIPP R', .021, .60, 1.95), ('GRIPP R', .021, .60, .95)), 'Wheel_R', .039)):
    g = Geo()
    def sw(r): t = (r-rb)/(.5*(R-rb)); return bw+((.0405 if tag == 'F' else .0642)-bw)*sin(pi/2*min(1, max(0, t)))**.8
    for s in (-1, 1):
        for txt, size, rf, ang in txts:                                                   # brand and pattern name large, size and TUBELESS small, raised from the wall
            V, F = text_geo(txt, size, .0007, 1.15); a0 = pi*ang; rt = rb+rf*(R-rb)
            V2 = []
            for tx, ty, tz in V:
                r = rt+ty; a = a0+s*tx/r; V2.append(A+Vector((s*(sw(r)+.0002+tz), r*sin(a), r*cos(a))))
            g.add(V2, F)
    o = g.make('Tyre lettering '+tag, M['wall'], par, sharp=30)
    o.data.vertices.foreach_set('co', np.array([(x, y, max(z, 0.)) for x, y, z in (v.co for v in o.data.vertices)]).ravel())
# the sidewalls take the polished sidewall rubber; the tread keeps the tread rubber
for nm in ('Tyre_F', 'Tyre_R'):
    o = bpy.data.objects[nm]; me = o.data; me.materials.append(M['wall']); A = AF if nm == 'Tyre_F' else AR; Rr = .3475 if nm == 'Tyre_F' else .328
    c = np.zeros(len(me.polygons)*3); me.polygons.foreach_get('center', c); c = c.reshape(-1, 3); M_ = np.array(o.matrix_world)
    rr = np.hypot(c[:, 1]-0, c[:, 2]-0)                                                    # object coordinates = world at rest
    w = np.hypot(c[:, 1]-A.y, c[:, 2]-A.z); idx = (w < Rr-.028).astype(int); me.polygons.foreach_set('material_index', idx)
