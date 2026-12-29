"""Gothic wardrobe parts: silver, brocade, chains, belts with buckles, spikes, roses, bats, stitching, hair ribbons"""
npa = np.array
def silver(): 
    metal('silver', (.72, .71, .73), (.016, .014, .016), r=.17, scale=2.6, wear=.35, hammer=.05); pbr('ruby', (.55, .004, .012), .06, 0, .7, coat=1.); pbr('thread', (.34, .32, .31), .7); pbr('hole', (.002, .002, .002), .9)
def brocade(name, a, b, scale=.55):
    """matte velvet ground with satin scrolls"""
    k = pbr(name, a, .85, 0, .3, sheen=.35); B = k.b.inputs; t = img(k, 'fil1.png', scale); f = k.noise(7, 6); c = k.mix(t[1], a, b); c = k.mix(k.math('MULTIPLY', cavity(k, .12), .7), c, tuple(x*.2 for x in a)); k.l(c, B['Base Color']); k.l(k.math('SUBTRACT', k.math('ADD', .74, k.math('MULTIPLY', f, .12)), k.math('MULTIPLY', t[1], .42)), B['Roughness']); w = k.n('TexWave', wave_type='BANDS', bands_direction='Z'); w.inputs['Scale'].default_value = 60; k.l(k.coord(), w.inputs['Vector']); k.l(k.bump(t[0], .55, .018, k.bump(w.outputs['Fac'], .12, .004, k.bump(k.noise(4, 6), .25, .03))), B['Normal']); return k
def satin(name, a, b):
    k = pbr(name, a, .30, 0, .5, sheen=.25); B = k.b.inputs; c = k.mix(k.ramp(k.noise(1.6, 6), .3, .7), a, tuple(x*.6 for x in a)); c = k.mix(k.math('MULTIPLY', cavity(k, .14), .8), c, b); k.l(c, B['Base Color']); B['Anisotropic'].default_value = .5; k.l(k.bump(k.noise(3.2, 5), .35, .03, k.bump(k.noise(90, 3), .08, .003)), B['Normal']); return k
def hide_(name, a):
    k = pbr(name, a, .36, 0, .55); B = k.b.inputs; v = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value = 40; k.l(k.coord(), v.inputs['Vector']); gr = k.ramp(v.outputs['Distance'], 0, .16); cr = k.noise(5, 8, rough=.72); wr = k.math('MULTIPLY', k.edge(.02), k.ramp(k.noise(16, 6, rough=.7), .38, .6)); c = k.mix(k.ramp(cr, .35, .7), a, tuple(x*2.3 for x in a)); c = k.mix(k.math('MULTIPLY', wr, .6), c, (.16, .15, .15)); k.l(c, B['Base Color']); k.l(k.math('ADD', .26, k.math('MULTIPLY', cr, .28)), B['Roughness']); k.l(k.bump(gr, .35, .007, k.bump(cr, .4, .035)), B['Normal']); return k
def spikes(items, mat, parent):
    """items of (point, direction, radius, height): turned studs with a collar"""
    n = 20; rows = ((1.15, 0), (1.15, .05), (.92, .08), (.86, .12), (.52, .52), (.16, .90), (.05, .985)); v = [(cos(a)*r, sin(a)*r, z) for r, z in rows for a in np.linspace(0, 2*pi, n, endpoint=False)]+[(0, 0, 1)]; f = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(rows)-1) for i in range(n)]; f = [t for a, b, c, d in f for t in ((a, b, c), (a, c, d))]+[((len(rows)-1)*n+i, (len(rows)-1)*n+(i+1) % n, len(rows)*n) for i in range(n)]; X = []
    for p, d, r, h in items: z = V([float(w) for w in d]).normalized(); x = z.orthogonal().normalized(); y = z.cross(x); X.append(np.column_stack([npa(x)*r, npa(y)*r, npa(z)*h, npa([float(w) for w in p])]))
    return stamp('Spikes', v, f, npa(X), mat, parent)
def chain(C, r, mat, parent):
    """oval links, every second one turned a quarter. r = half width of a link"""
    C = np.asarray(C, 'f8'); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; n = max(2, int(s[-1]/(r*2.15))); t = (np.arange(n)+.5)*s[-1]/n; Q = np.stack([np.interp(t, s, C[:, i]) for i in range(3)], 1); e = s[-1]*.01; T = np.stack([np.interp(np.clip(t+e, 0, s[-1]), s, C[:, i])-np.interp(np.clip(t-e, 0, s[-1]), s, C[:, i]) for i in range(3)], 1); T /= np.linalg.norm(T, axis=1)[:, None]
    na, nb = 28, 9; v = []; w = .27
    for a in np.linspace(0, 2*pi, na, endpoint=False):
        c = npa([cos(a)*.78, sin(a)*.78+.62*np.tanh(sin(a)*3.), 0]); o = npa([cos(a), sin(a), 0])
        for b in np.linspace(0, 2*pi, nb, endpoint=False): v.append(c+o*w*cos(b)+npa([0, 0, w*sin(b)]))
    f = [(i*nb+j, ((i+1) % na)*nb+j, ((i+1) % na)*nb+(j+1) % nb, i*nb+(j+1) % nb) for i in range(na) for j in range(nb)]; X = []; u = npa([0, -1., 0.])
    for i in range(n): y = T[i]; u = u-y*(u@y); u /= np.linalg.norm(u)+1e-9; b = np.cross(y, u); c, d = (cos(.35), sin(.35)) if i % 2 else (cos(.35+pi/2), sin(.35+pi/2)); x = u*c+b*d; X.append(np.column_stack([x*r, y*r, np.cross(x, y)*r, Q[i]]))
    return stamp('Chain', v, f, npa(X), mat, parent)
def ring(p, R, r, mat, parent, nrm=(0, -1, 0)):
    z = V([float(w) for w in nrm]).normalized(); x = z.orthogonal().normalized(); y = z.cross(x); return tubes('Ring', [([tuple(V([float(w) for w in p])+x*R*cos(a)+y*R*sin(a)) for a in np.linspace(0, 2*pi, 49)], r)], mat, parent, 10)
def stitch(C, mat, parent, step=.05, r=.006):
    C = np.asarray(C, 'f8'); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; at_ = lambda t: npa([np.interp(t, s, C[:, i]) for i in range(3)]); n = int(s[-1]/step); return tubes('Stitch', [([at_((i+a)*step) for a in (.15, .4, .65, .85)], [r*.6, r, r, r*.6]) for i in range(n)], mat, parent, 6)
def belt(parent, z, hx, hy, h, mat, tilt=0., buckle=.12, studs=0):
    """leather strap round a block, stitched on both edges, with a real buckle in front. h = half height"""
    o = empty('Belt', (0, 0, z), (0, D(0)+tilt*57.3*.35, 0), parent); n = 200; T_ = np.linspace(0, 1, n+1); pr = ((0, -1), (.6, -1), (1, -.84), (1, .84), (.6, 1), (0, 1)); th = .032; v = []
    for a, b in pr: x, y = rrect(T_, hx+a*th, hy+a*th, 6.); v += [(x[i], y[i], b*h) for i in range(n+1)]
    mesh('Strap', v, npa([(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(5) for i in range(n)]), mat, o)
    for b in (-.72, .72): x, y = rrect(np.linspace(0, 1, 400), hx+th+.002, hy+th+.002, 6.); stitch(np.stack([x, y, np.full(400, b*h)], 1), 'thread', o, .045, .0050)
    if studs:
        t = np.linspace(0, 1, 45)[:-1]; x, y = rrect(t, hx+th, hy+th, 6.); P_, N_ = [], []
        for i in range(44):
            if buckle and y[i] < 0 and abs(x[i]) < buckle*1.8: continue
            nn = (0, -1, 0) if y[i] < -hy*.9 else (0, 1, 0) if y[i] > hy*.9 else (np.sign(x[i]), 0, 0)
            for b in ((0,) if studs == 1 else (-.32, .32)): P_.append((x[i], y[i], b*h)); N_.append(nn)
        rivets(P_, N_, .022, 'silver', o)
    if buckle:
        b, y0 = buckle, -hy-th-.022; x, z_ = rrect(np.linspace(0, 1, 90), b*1.10, max(b*.86, h*1.35), 5.); tubes('Buckle', [(np.stack([x, np.full(90, y0), z_], 1), b*.15)], 'silver', o, 12); tubes('Prong', [([(-b*1.05, y0-.03, 0), (0, y0-.055, 0), (b*1.12, y0-.03, 0)], b*.09)], 'silver', o, 10); rbox('Keeper', (b*.16, .030, h*1.22), 'silver', o, (b*2.0, y0+.012, 0), .012); [ring((b*(2.7+.62*i), y0+.018, 0), b*.12, b*.045, 'silver', o) for i in range(3)]
    return o
def bat(p, s, mat, parent):
    """small cast bat charm"""
    h = [(0, .30), (.07, .46), (.12, .28), (.20, .22), (.42, .40), (1., .52), (.86, .16), (.66, .10), (.60, -.12), (.42, -.02), (.30, -.26), (.14, -.12), (0, -.42)]; pts = h+[(-x, z) for x, z in h[-2:0:-1]]; n = len(pts); v = [(x*s, y, z*s) for y in (-.030, .030) for x, z in pts]; import bmesh; bm = bmesh.new(); a = [bm.verts.new(q_) for q_ in v]; bm.faces.new(a[:n]); bm.faces.new(a[n:][::-1]); [bm.faces.new((a[i], a[n+i], a[n+(i+1) % n], a[(i+1) % n])) for i in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); m = bpy.data.meshes.new('Bat'); bm.to_mesh(m); bm.free(); o = link('Bat', m, mat, parent); o.location = p; b = o.modifiers.new('b', 'BEVEL'); b.width = .010; b.segments = 3; ring((p[0], p[1], p[2]+s*.42), s*.13, s*.035, mat, parent, (1, 0, 0)); return o
def ribbon(P_, w, th, side):
    """flat hair lock along a curve; tip runs to a point"""
    c = spline(P_, 34); n = len(c); T = np.gradient(c, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; s = npa(side, 'f4'); S2 = s-T*(T@s)[:, None]; S2 /= np.linalg.norm(S2, axis=1)[:, None]+1e-9; U = np.cross(S2, T); f_ = np.linspace(0, 1, n); W = (w*(1-np.clip((f_-.62)/.38, 0, 1)**1.8)+.0008)[:, None]; H = (th*(1-.7*f_**2)+.0004)[:, None]
    v = np.stack([c-S2*W, c-S2*W*.45+U*H*.8, c+U*H, c+S2*W*.45+U*H*.8, c+S2*W, c-U*H*.7], 1).reshape(-1, 3); return v, [(i*6+j, i*6+(j+1) % 6, (i+1)*6+(j+1) % 6, (i+1)*6+j) for i in range(n-1) for j in range(6)]
def petal_(R, L, w, curl, n=12, m=9):
    v = []
    for j in range(n):
        t = j/(n-1)
        for i in range(m): s = i/(m-1)*2-1; a = s*w*(sin(pi*(.16+.62*t))**.7); r = R*(.55+.5*sin(t*pi*.55))+curl*max(0, t-.62)**1.5*2.6; z = L*t-curl*max(0, t-.74)**1.6*2.2-.10*L*s*s*t; v.append((r*cos(a), r*sin(a), z))
    return v, [(j*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i) for j in range(n-1) for i in range(m-1)]
def rose(p, s, mat, parent, up=(0, -.6, .8)):
    """spiral rose: tight heart, then rolled outer petals"""
    v, f = [], []; q_ = rnd(4); N_ = 34
    for k in range(N_):
        t = k/(N_-1); a = k*2.39996; vv, ff = petal_(.06+.62*t**1.05, .92-.34*t, 1.35-.62*t, .02+.42*t**1.4); b = len(v); tl = .75*t**2.4; c, d = cos(a), sin(a)
        for x, y, z in vv: x, z = x*cos(tl)+z*sin(tl), z*cos(tl)-x*sin(tl); v.append(((x*c-y*d)*s, (x*d+y*c)*s, (z-.45)*s+q_.uniform(-.003, .003)))
        f += [tuple(i+b for i in g_) for g_ in ff]
    o = mesh('Rose', v, npa(f), mat, parent); o.location = p; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = V(up).to_track_quat('Z', 'Y'); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .010; m = o.modifiers.new('u', 'SUBSURF'); m.levels = m.render_levels = 1; return o
def leaf_(p, d, L, mat, parent):
    v = [(s*.24*L*sin(pi*min(1, t*.96+.03))**.8*(1+.10*(j % 2)), L*t, .10*L*abs(s)-.22*L*t*t) for j, t in enumerate(np.linspace(0, 1, 15)) for s in (-1, -.5, 0, .5, 1)]; o = mesh('Leaf', v, npa([(j*5+i, j*5+i+1, (j+1)*5+i+1, (j+1)*5+i) for j in range(14) for i in range(4)]), mat, parent); o.location = p; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = V(d).to_track_quat('Y', 'Z'); o.modifiers.new('s', 'SOLIDIFY').thickness = .008; return o
def petals(XY, z, s, mat, parent, seed=1):
    r = np.random.default_rng(seed); v, f = petal_(.5, 1., .8, .3); v = npa(v)-npa([.7, 0, .5]); v = v[:, [1, 2, 0]]; X = []
    for x, y in XY: k = s*r.uniform(.7, 1.3); X.append(np.column_stack([npa(Euler((r.uniform(-.2, .2), r.uniform(-.2, .2), r.uniform(0, 6.3))).to_matrix())*k, (x, y, z+k*.22)]))
    o = stamp('Petals', v, f, npa(X), mat, parent); o.modifiers.new('s', 'SOLIDIFY').thickness = .008; return o
def facey(x, z):
    """front of the face block at (x, z), muzzle included"""
    ys = np.linspace(-.80, -.35, 400, dtype='f4'); p = np.stack([np.full(400, x, 'f4'), ys, np.full(400, z, 'f4')], -1); d = su(box(p, (0, 0, 0), (.60, .59, .60), .20), ell(p, (0, -.50, -.36), (.30, .16, .20)), .12); return float(ys[np.argmax(d < 0)])
def tear(x, z0, ln, w, mat, HB, lift=.006):
    """inked line that follows the curve of the face and ends in a point"""
    n = 22; v = []
    for i in range(n): t = i/(n-1); z = z0-ln*t; k = w*(1-max(0, t-.55)/.45)**.8+.0006; v += [(x+k*s, facey(x+k*s, z)-lift, z) for s in (-1, 0, 1)]
    return mesh('Tear', v, npa([(i*3+j, i*3+j+1, i*3+j+4, i*3+j+3) for i in range(n-1) for j in (0, 1)]), mat, HB)
def fur(objs, n, L, w, mat, parent, seed=1, droop=.7, keep=None, clump=.35):
    """strands grown from sculpted meshes: vectorised blades that lean down and clump. Attribute 'tip' runs 0..1 along a strand"""
    r = np.random.default_rng(seed); bpy.context.view_layer.update(); out = []
    for o in objs:
        m = o.data; v = np.empty(len(m.vertices)*3, 'f4'); m.vertices.foreach_get('co', v); v = v.reshape(-1, 3); m.calc_loop_triangles(); t = np.empty(len(m.loop_triangles)*3, 'i4'); m.loop_triangles.foreach_get('vertices', t); t = t.reshape(-1, 3); X = np.array(o.matrix_world); v = v@X[:3, :3].T+X[:3, 3]; a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]; nr = np.cross(b-a, c-a); ar = np.linalg.norm(nr, axis=1); nr /= ar[:, None]+1e-12
        k = int(n*ar.sum()); i = r.choice(len(t), k, p=ar/ar.sum()); u, s = r.random((2, k)); f = u+s > 1; u[f], s[f] = 1-u[f], 1-s[f]; P = a[i]+(b[i]-a[i])*u[:, None]+(c[i]-a[i])*s[:, None]; N_ = nr[i]
        if keep is not None: q_ = keep(P, N_); P, N_ = P[q_], N_[q_]
        out.append((P, N_))
    P = np.vstack([o[0] for o in out]).astype('f4'); N_ = np.vstack([o[1] for o in out]).astype('f4'); k = len(P); cl = np.stack([fnoise(P, 5.5, seed+j, 2) for j in range(3)], 1); d = N_+cl*clump*2.2+r.normal(0, .16, (k, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; l = L*r.uniform(.6, 1.15, k)[:, None]; g_ = npa([0, 0, -1.], 'f4'); sd_ = np.cross(d, r.normal(size=(k, 3))); sd_ /= np.linalg.norm(sd_, axis=1)[:, None]; m = 6; V_ = np.empty((k, m, 2, 3), 'f4')
    for j in range(m): t = j/(m-1); c = P+(d*(t-.30*t*t)+g_*droop*t*t)*l; ww = w*(1-t**2.0)+.0006; V_[:, j, 0] = c-sd_*ww; V_[:, j, 1] = c+sd_*ww
    q0 = npa([(2*j, 2*j+1, 2*j+3, 2*j+2) for j in range(m-1)]); o = mesh('Fur', V_.reshape(-1, 3), (q0[None]+(np.arange(k)*2*m)[:, None, None]).reshape(-1, 4), mat, None); at = o.data.attributes.new('tip', 'FLOAT', 'POINT'); at.data.foreach_set('value', np.tile(np.repeat(np.linspace(0, 1, m), 2), k).astype('f4')); print('fur', k); return o
def furmat(name, root, tip, r=.5):
    k = pbr(name, root, r, 0, .4); a = k.n('Attribute'); a.attribute_name = 'tip'; g_ = k.n('NewGeometry'); k.l(k.mix(k.math('MULTIPLY', k.ramp(a.outputs['Fac'], .35, 1.), k.math('ADD', .35, k.math('MULTIPLY', g_.outputs['Random Per Island'], .65))), root, tip), k.b.inputs['Base Color']); k.b.inputs['Anisotropic'].default_value = .4; return k
def stripes(name, a, b, freq, weave=60.):
    k = cloth(name, a, a, weave=weave, r=.9); B = k.b.inputs; sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); s = k.ramp(k.math('SINE', k.math('MULTIPLY', sp.outputs[2], freq)), -.05, .05); c = k.mix(s, a, b); c = k.mix(k.math('MULTIPLY', cavity(k, .12), .75), c, tuple(x*.15 for x in b)); k.l(c, B['Base Color']); return k
def glasslens(name, c, a=.45):
    k = pbr(name, c, .04, 0, .8); t = k.n('BsdfTransparent'); t.inputs[0].default_value = (*c, 1); m = k.n('MixShader'); m.inputs[0].default_value = a; k.l(t.outputs[0], m.inputs[1]); k.l(k.b.outputs[0], m.inputs[2]); k.l(m.outputs[0], k.out.inputs[0]); return k
def slab(name, pts, th, mat, parent=None, bev=.012, seg=3):
    """flat outline in x, z extruded along y with soft edges"""
    import bmesh; n = len(pts); bm = bmesh.new(); a = [bm.verts.new((x, y, z)) for y in (-th/2, th/2) for x, z in pts]; bm.faces.new(a[:n]); bm.faces.new(a[n:][::-1]); [bm.faces.new((a[i], a[n+i], a[n+(i+1) % n], a[(i+1) % n])) for i in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); m = bpy.data.meshes.new(name); bm.to_mesh(m); bm.free(); o = link(name, m, mat, parent); b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = .5; o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons)); o.modifiers.new('w', 'WEIGHTED_NORMAL'); return o
def lace(f, n, size, mat, parent, r=.0075):
    """scalloped edging along a closed hem. f(t) -> point; every scallop is an arc, a ring and three picots"""
    it, dots = [], []
    for i in range(n):
        a, b = npa(f(i/n)), npa(f((i+1)/n)); c = (a+b)/2; u = (b-a)/2; d = npa([0, 0, -size]); arc = lambda k: [c+u*k*cos(t)+d*k*sin(t) for t in np.linspace(0, pi, 15)]
        it += [(arc(1.), r), (arc(.72), r*.7)]; m = c+d*.36; it.append(([m+u*.26*cos(t)+d*.26*sin(t) for t in np.linspace(0, 2*pi, 15)], r*.7)); it += [([m+(u*cos(t)+d*sin(t))*.26, c+(u*cos(t)+d*sin(t))*.72], r*.5) for t in np.linspace(.25, pi-.25, 6)]; dots += [c+(u*cos(t)+d*sin(t))*1.08 for t in (.6, pi/2, pi-.6)]
    L_ = tubes('Lace', it, mat, parent, 6); rivets(dots, [(0, -1, 0)]*len(dots), r*2.3, mat, parent); return L_
def feathers(items, mat, parent, barbs=46, name='Feathers'):
    """items of (points, width, side): shaft tube plus two vanes with split barbs, built as thin blades"""
    v, f, sh, o = [], [], [], 0
    for C, w, side in items:
        c = spline(C, barbs); T = np.gradient(c, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; s = npa(side, 'f4'); S2 = s-T*(T@s)[:, None]; S2 /= np.linalg.norm(S2, axis=1)[:, None]+1e-9; U = np.cross(T, S2); t = np.linspace(0, 1, barbs); W = w*np.sin(np.clip(t*1.02+.10, 0, 1)*pi)**.62*np.where(t < .12, t/.12, 1); r = np.random.default_rng(o % 9973); L = np.linalg.norm(c[-1]-c[0])/barbs; sh.append((c, .010*w/.12*(1-t*.8)+.001))
        for sg in (-1, 1):
            k = 1.; b = len(v)
            for i in range(1, barbs-1):
                k = r.uniform(.72, 1.) if r.random() < .10 else k*.6+.4; tip = c[i]+S2[i]*sg*W[i]*k+T[i]*W[i]*1.05-U[i]*W[i]*.16; mid = c[i]+S2[i]*sg*W[i]*.5*k+T[i]*W[i]*.42+U[i]*W[i]*.05; a = T[i]*L*.80; n = len(v); v += [c[i]-a*.6, c[i]+a*.6, mid-a*.66, mid+a*.66, tip-a*.30, tip+a*.30]; f += [(n, n+1, n+3, n+2), (n+2, n+3, n+5, n+4)]
        o += 1
    p = mesh(name, npa(v, 'f4'), npa(f, 'i4'), mat, parent); tubes(name+'Shaft', sh, mat, parent, 6); return p
