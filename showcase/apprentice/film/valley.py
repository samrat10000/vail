# THE APPRENTICE, the set. Run by stills.py and motion.py with exec, after the engine's scene.py.
# A cliff-top plateau high above a wide valley at golden hour. The fighters stand near the cliff edge at the origin and look
# along -Y over the valley at a mountain range; the target peak stands straight ahead. Units are the film's: Veil is about 5.5 tall.
# State flags (from the shot): dent (Sam's punch: a round crater on the target face), hole (Veil's punch: a tunnel through the peak),
# crater (the dropped band: a dent in the plateau round Veil, cracks, lifted slabs), debris (rocks in the air, 0..1).
import bmesh
SUN = (radians(10), radians(238))                                # elevation, azimuth of the low sun: ahead and to the left, over the range
MTN = Vector((0, -9000, 0))                                     # the target peak, straight ahead, about 3 km away (1 unit is about a third of a metre)
PEAK = 2600                                                      # its height above the plateau
VALLEY = -1500                                                   # valley floor under the plateau
TUN = dict(z=1330, r=660, x=40., slope=.148)                       # Veil's tunnel through the peak; it climbs along the line of sight from the cliff, so the sky shows through it
def tun_z(y): return TUN['z']-(y-MTN.y)*TUN['slope']
def tun_r(a):
    """the torn outline, the same for the cut and the walls: broken at every size, no repeat"""
    a = np.asarray(a); c = np.stack([np.cos(a)+3, np.sin(a)+3], -1).reshape(-1, 2); return .80+.42*fbm2(c, 1.3, 6, 83).reshape(a.shape)+.12*(fbm2(c, 5.5, 4, 87, True).reshape(a.shape)-.4)
DENT = dict(x=-450, z=1100, r=380, depth=300)                       # Sam's dent on the face

def sstep(a, b, x): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
def vnoise(P, f, seed):
    """cheap smooth value noise on points P (n,2), frequency f"""
    q = random.Random(seed); g = {}
    def h(i, j): return g.setdefault((i, j), q.random()) if False else ((np.sin(i*127.1+j*311.7+seed*74.7)*43758.5453) % 1)
    x, y = P[:, 0]*f, P[:, 1]*f; i, j = np.floor(x), np.floor(y); u, v = x-i, y-j; u, v = u*u*(3-2*u), v*v*(3-2*v)
    return (h(i, j)*(1-u)+h(i+1, j)*u)*(1-v)+(h(i, j+1)*(1-u)+h(i+1, j+1)*u)*v
def fbm2(P, f, n, seed, ridge=False):
    s, a, tot = 0., 1., 0.
    for k in range(n):
        v = vnoise(P, f*2**k, seed+k*13)
        if ridge: v = 1-abs(v*2-1); v = v*v
        s = s+a*v; tot += a; a *= .5
    return s/tot

def haze_mix(nt, shader_out, far=1500., col=(.56, .63, .78)):
    """aerial perspective: far terrain fades into warm haze by its distance from the camera"""
    N, L = nt.nodes, nt.links; cd = N.new('ShaderNodeCameraData'); mr = N.new('ShaderNodeMath'); mr.operation = 'DIVIDE'; L.new(cd.outputs['View Distance'], mr.inputs[0]); mr.inputs[1].default_value = -far
    ex = N.new('ShaderNodeMath'); ex.operation = 'EXPONENT'; L.new(mr.outputs[0], ex.inputs[0]); inv = N.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1; L.new(ex.outputs[0], inv.inputs[1])
    cl = N.new('ShaderNodeMath'); cl.operation = 'MULTIPLY'; cl.inputs[1].default_value = .88; L.new(inv.outputs[0], cl.inputs[0])
    em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (*col, 1); em.inputs[1].default_value = HAZE_E
    mx = N.new('ShaderNodeMixShader'); L.new(cl.outputs[0], mx.inputs[0]); L.new(shader_out, mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2])
    out = [n for n in N if n.type == 'OUTPUT_MATERIAL'][0]; L.new(mx.outputs[0], out.inputs[0])
HAZE_E = .85

def terrain_mat(name, far=1500., snow=None, grass=0., wet=0., sc=1., forest=0, dentfx=0):
    """rock by slope, grass or forest on the flats, snow high up. Every layer has its own breakup, all in world space."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links; B = N['Principled BSDF']
    tc = N.new('ShaderNodeTexCoord'); geo = N.new('ShaderNodeNewGeometry'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Normal'], sp.inputs[0])
    pz = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Position'], pz.inputs[0])
    def noise(sc, det=8, rough=.6, vec=None):
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = det; n.inputs['Roughness'].default_value = rough; L.new(vec or tc.outputs['Object'], n.inputs['Vector']); return n.outputs['Fac']
    def ramp(x, a, b):
        r = N.new('ShaderNodeMapRange'); r.inputs[1].default_value = a; r.inputs[2].default_value = b; L.new(x, r.inputs[0]); return r.outputs[0]
    def mix(f, a, b):
        x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(f, x.inputs[0])
        for i, v in ((6, a), (7, b)):
            if isinstance(v, tuple): x.inputs[i].default_value = (*v, 1)
            else: L.new(v, x.inputs[i])
        return x.outputs[2]
    def mul(a, b):
        x = N.new('ShaderNodeMath'); x.operation = 'MULTIPLY'; L.new(a, x.inputs[0])
        if isinstance(b, float): x.inputs[1].default_value = b
        else: L.new(b, x.inputs[1])
        return x.outputs[0]
    n1, n2, n3 = noise(.004*sc, 6), noise(.05*sc, 10, .65), noise(.6*sc, 12, .7)
    strata = N.new('ShaderNodeTexWave'); strata.wave_type = 'BANDS'; strata.bands_direction = 'Z'; strata.inputs['Scale'].default_value = .012*sc; strata.inputs['Distortion'].default_value = 6; strata.inputs['Detail'].default_value = 6; L.new(tc.outputs['Object'], strata.inputs['Vector'])
    rock = mix(ramp(n2, .3, .75), (.055, .048, .043), (.16, .14, .125)); rock = mix(mul(ramp(strata.outputs['Fac'], .3, .8), .12), rock, (.20, .17, .145)); rock = mix(mul(ramp(n3, .5, .8), .5), rock, (.025, .022, .02))
    c = rock; flat = ramp(sp.outputs['Z'], .62, .80)
    if grass:
        g = mix(ramp(n2, .35, .7), (.022, .042, .010), (.055, .075, .020)); g = mix(mul(ramp(n3, .5, .75), .6), g, (.12, .10, .045))         # alpine grass, dry patches
        if forest: g = mix(ramp(n3, .3, .7), (.010, .018, .009), (.028, .036, .016)); flat = ramp(sp.outputs['Z'], .55, .75); lo = ramp(pz.outputs['Z'], 300, -200); flat = mul(flat, lo)
        c = mix(mul(mul(flat, ramp(n1, .3, .55) if not forest else ramp(n1, .1, .3)), grass), c, g)
    if snow:
        hs = ramp(pz.outputs['Z'], snow, snow+600); sf = mul(hs, ramp(sp.outputs['Z'], .45, .75)); sf = mul(sf, ramp(n2, .25, .55))
        c = mix(sf, c, (.78, .80, .86))
    if dentfx:                                                                   # the blow stripped the face: fresh pale rock in the bowl, dark scars along the shock rings
        def m2(op, a, b):
            x = N.new('ShaderNodeMath'); x.operation = op
            for i, v in ((0, a), (1, b)):
                if isinstance(v, (int, float)): x.inputs[i].default_value = v
                else: L.new(v, x.inputs[i])
            return x.outputs[0]
        cx = N.new('ShaderNodeCombineXYZ'); L.new(m2('SUBTRACT', pz.outputs['X'], DENT['x']), cx.inputs[0]); L.new(m2('SUBTRACT', pz.outputs['Z'], DENT['z']), cx.inputs[1])
        ln = N.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; L.new(cx.outputs[0], ln.inputs[0]); dist = ln.outputs['Value']; Rd = DENT['r']*dentfx
        front = ramp(pz.outputs['Y'], MTN.y+400, MTN.y+1100)
        inside = mul(mul(ramp(dist, Rd*1.04, Rd*.88), front), ramp(n3, .1, .45))
        c = mix(inside, c, mix(ramp(n2, .3, .7), (.30, .24, .18), (.42, .35, .27)))
        for f in (1.0, 1.3, 1.6, 1.95):
            sc_ = mul(mul(ramp(m2('ABSOLUTE', m2('SUBTRACT', dist, Rd*f), 0), 26, 7), front), ramp(n2, .2, .5)); c = mix(sc_, c, (.03, .025, .022))
    L.new(c, B.inputs['Base Color']); B.inputs['Roughness'].default_value = .86 - .3*wet
    bm = N.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .9; bm.inputs['Distance'].default_value = .25/sc; L.new(n3, bm.inputs['Height'])
    bm2 = N.new('ShaderNodeBump'); bm2.inputs['Strength'].default_value = .15; bm2.inputs['Distance'].default_value = .8/sc; L.new(strata.outputs['Fac'], bm2.inputs['Height']); L.new(bm2.outputs[0], bm.inputs['Normal'])
    L.new(bm.outputs[0], B.inputs['Normal'])
    haze_mix(nt, B.outputs[0], far); return m

def grid_mesh(name, X, Y, Z, mat, faces_keep=None):
    ny, nx = X.shape; V = np.stack([X, Y, Z], -1).reshape(-1, 3)
    i = np.arange(nx-1); j = np.arange(ny-1); I, J = np.meshgrid(i, j); a = (J*nx+I).ravel()
    F = np.stack([a, a+1, a+nx+1, a+nx], -1)
    if faces_keep is not None: F = F[faces_keep(V, F)]
    me = bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(np.float32).ravel())
    me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, 4, dtype=np.int32)); me.polygons.foreach_set('loop_total', np.full(len(F), 4, np.int32))
    me.update(); me.validate(); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.materials.append(mat)
    o = bpy.data.objects.new(name, me); COL.objects.link(o); return o

def warp(u, A, p=2.2): return np.sign(u)*A*np.abs(u)**p

def plateau(st):
    """the cliff top: fine near the fighters, coarse far away; the edge breaks off at y = -9 into a 230-deep face"""
    u = np.linspace(-1, 1, 420); v = np.linspace(-1, 1, 420); U, Vv = np.meshgrid(u, v)
    X = warp(U, 140, 2.0); Y = warp(Vv, 110, 2.0)+20
    P = np.stack([X, Y], -1).reshape(-1, 2)
    edge = -9-6*fbm2(P, .03, 3, 3).reshape(X.shape)-4*np.sin(X*.05)
    lump = 1.2*fbm2(P, .06, 5, 7).reshape(X.shape)+.25*fbm2(P, .6, 4, 11).reshape(X.shape)-.6
    Z = lump*sstep(2, 26, np.hypot(X, Y-2))*1.0+.10*fbm2(P, 2.2, 3, 5).reshape(X.shape)*sstep(1, 4, np.hypot(X, Y))         # flat where they stand
    Z = Z+18*sstep(30, 120, np.hypot(X, Y-40))*fbm2(P, .015, 4, 9).reshape(X.shape)                                           # rises into the hills behind
    drop = sstep(edge, edge-9, Y); face = fbm2(np.stack([X, Z+Y], -1).reshape(-1, 2), .08, 5, 13, True).reshape(X.shape)
    Z = Z*(1-drop)+drop*(VALLEY*sstep(edge, edge-60, Y)+(VALLEY*-.06)*face*sstep(edge, edge-60, Y)+Z*0); Y = Y-drop*(6*face)
    if st.get('crater'): Z = crater(X, Y, Z, st)
    return grid_mesh('Plateau', X, Y, Z, M_['ground'])

CR = dict(x=-2.4, y=-5.0, r=7.0, depth=.7)                    # round Veil's feet
def crater(X, Y, Z, st):
    """the dropped band: a bowl, a raised torn rim, and cracks running out from it"""
    k = st['crater']; dx, dy = X-CR['x'], Y-CR['y']; r = np.hypot(dx, dy); a = np.arctan2(dy, dx); R = CR['r']*k
    bowl = -CR['depth']*k*np.clip(1-(r/R)**2, 0, 1)**1.3; rim = .55*k*np.exp(-((r-R)/(.22*R))**2)
    q = random.Random(41); cr = np.zeros_like(r)
    for i in range(14):
        a0 = q.uniform(-pi, pi); L_ = R*q.uniform(1.4, 3.2)*k; w = q.uniform(.05, .11)
        da = np.angle(np.exp(1j*(a-a0-.25*np.sin(r*q.uniform(.6, 1.4)+i)))); d = np.abs(da)*r
        cr = np.minimum(cr, -q.uniform(.25, .5)*np.exp(-(d/w)**2)*sstep(L_, L_*.6, r)*sstep(R*.5, R*.8, r))
    return Z+bowl+rim+cr

def range_(st):
    """the mountains across the valley: the target peak ahead, shoulders either side, a higher snowy range behind"""
    u = np.linspace(-1, 1, 900); v = np.linspace(0, 1, 560); U, Vv = np.meshgrid(u, v)
    X = warp(U, 36000, 2.2); Y = -3500-Vv**1.3*40000
    q_ = random.Random(77)
    peaks = [(MTN.x, MTN.y, PEAK+1500, 3000), (-6800, -11000, 2600, 3600), (7700, -10000, 2300, 3300), (-15000, -16500, 4200, 6000), (16500, -18700, 4600, 6200), (14000, -25000, 6200, 9000), (-26000, -28600, 5600, 9000), (28600, -31900, 6200, 10000)]
    peaks += [(q_.uniform(-16000, 16000), q_.uniform(-6200, -4200), q_.uniform(500, 1100), q_.uniform(900, 1700)) for _ in range(26)]   # forested foothills between: layers of haze give depth
    def hf(X, Y):
        P = np.stack([X, Y], -1).reshape(-1, 2); H = np.zeros_like(X)
        for px, py, ph, pr in peaks: H = np.maximum(H, ph*np.exp(-((X-px)**2+(1.4*(Y-py))**2)/(2*pr**2))**.8)
        H = H+900*fbm2(P, .00011, 4, 21).reshape(X.shape)
        Pw = P+np.stack([fbm2(P, .00015, 3, 41), fbm2(P, .00015, 3, 43)], -1)*2500                       # warped, so ridges bend like real ones
        det = fbm2(Pw, .00030, 7, 23, True).reshape(X.shape); gul = fbm2(Pw*np.array([1, .35]), .0011, 5, 29, True).reshape(X.shape)
        H = H*(.55+.55*det)+H/3000*(420*gul)+200*fbm2(P, .0027, 4, 25).reshape(X.shape)
        return VALLEY+np.maximum(0, H)*sstep(-3500, -5000, Y)
    FX, FY0, FY1 = 2600, MTN.y+3600, MTN.y-3900                                  # the target face gets a fine patch (12 units), so the dent and the hole have real shape
    def outside(c):
        dx, dz = c[:, 0]-TUN['x'], c[:, 2]-tun_z(c[:, 1]); return np.hypot(dx, dz) > TUN['r']*st['hole']*tun_r(np.arctan2(dz, dx))
    def keep(V, F):
        c = V[F].mean(1); k_ = ~((np.abs(c[:, 0]) < FX-90) & (c[:, 1] < FY0-90) & (c[:, 1] > FY1+90))
        if st.get('hole'):
            k_ &= outside(c)
        return k_
    for nm, (X, Y) in (('Range', (X, Y)), ('Range face', np.meshgrid(np.linspace(-FX, FX, 434), np.linspace(FY0, FY1, 560)))):
        Z = hf(X, Y)
        if st.get('dent'): Z, Y = dent(X, Y, Z, st['dent'])
        if nm == 'Range': o = grid_mesh(nm, X, Y, Z, M_['range'], keep)
        else:
            def kh(V, F):
                return outside(V[F].mean(1))
            grid_mesh(nm, X, Y, Z, M_['range'], kh if st.get('hole') else None)
    if st.get('hole'): tunnel(st['hole'], hf)
    return o

def dent(X, Y, Z, k):
    """Sam's dent: the face is pressed back in a round bowl with a lip and two rings of shock ridges round it"""
    d = DENT; r = np.hypot(X-d['x'], Z-d['z']); R = d['r']*k
    face = sstep(MTN.y+3200, MTN.y+900, Y)*(Y > MTN.y-1500)                                 # only the near face of the peak
    push = -d['depth']*k*np.clip(1-(r/R)**2, 0, 1)**.55+48*k*np.exp(-((r-R)/(.09*R))**2)                   # a steep bowl with a torn lip
    rings = sum(k*(34-8*i)*np.exp(-((r-R*f)/(.045*R))**2)-k*14*np.exp(-((r-R*f+.07*R)/(.04*R))**2) for i, f in enumerate((1.3, 1.6, 1.95)))   # terraced shock rings
    a = np.arctan2(Z-d['z'], X-d['x']); q = random.Random(17)
    for i in range(18):                                                                                   # cracks running out from the lip
        a0 = q.uniform(-pi, pi); L_ = R*q.uniform(1.6, 2.6); da = np.angle(np.exp(1j*(a-a0-.12*np.sin(r*.02+i)))); dd = np.abs(da)*r
        rings = rings-k*q.uniform(18, 34)*np.exp(-(dd/q.uniform(6, 12))**2)*sstep(L_, L_*.55, r)*sstep(R*.85, R*1.02, r)
    rings = rings+k*10*(fbm2(np.stack([X, Z], -1).reshape(-1, 2), .03, 4, 61).reshape(X.shape)-.5)*np.clip(1.2-r/R, 0, 1)       # rubble on the floor
    sel = (r < R*.35)&(face > .5)
    if sel.any(): DENT['pos'] = (float(X[sel].mean()), float((Y+(push+rings)*face)[sel].mean()), float(Z[sel].mean()))
    return Z, Y+(push+rings)*face

def tunnel(k, hf):
    """the walls of the hole, rough broken rock, kept only where they are inside the mountain"""
    n, m = 220, 220; a, y = np.meshgrid(np.linspace(-pi, pi, n), np.linspace(MTN.y+5400, MTN.y-5000, m))
    u = np.stack([np.cos(a)*2.2+y*.0031, np.sin(a)*2.2+y*.0017], -1).reshape(-1, 2)
    R0 = TUN['r']*k*tun_r(a); H = hf(TUN['x']+R0*np.cos(a), y); deep = sstep(0, 260, H-tun_z(y)-R0*np.sin(a))          # meets the cut exactly at the mouth, rough further in
    R = R0*1.012-k*deep*110*(1-fbm2(u, 1.1, 5, 71, True).reshape(a.shape)); X, Z = TUN['x']+R*np.cos(a), tun_z(y)+R*np.sin(a); H = hf(X, y)
    X[:, -1], Z[:, -1] = X[:, 0], Z[:, 0]; H[:, -1] = H[:, 0]; ok = (Z < H+60).ravel()
    return grid_mesh('Tunnel', X, y, Z, M_['range'], lambda V, F: ok[F].all(1))

def valley_floor():
    X, Y = np.meshgrid(np.linspace(-40000, 40000, 260), np.linspace(-40, -9000, 160)); P = np.stack([X, Y], -1).reshape(-1, 2)
    Z = VALLEY-10+120*fbm2(P, .0006, 5, 31).reshape(X.shape)
    return grid_mesh('Valley', X, Y, Z, M_['forest'])

def boulders(st, seed=8, n=160):
    """loose rocks on the plateau, bigger toward the hills"""
    q = random.Random(seed); g = []
    for i in range(n):
        while True:
            x, y = q.uniform(-60, 60), q.uniform(-8, 70)
            if np.hypot(x, y) > 9 and not (abs(x) < 16 and -9 < y < 10): break
        s = q.uniform(.15, .6)*(1+np.hypot(x, y)/40); g.append((x, y, s, q.uniform(0, 6.3)))
    return [rock('Boulder', Vector((x, y, -s*.35)), s, r, M_['boulder']) for x, y, s, r in g]

def rock(name, loc, s, rot, mat, sub=2):
    bm_ = bmesh.new(); bmesh.ops.create_icosphere(bm_, subdivisions=sub, radius=1.)
    q = random.Random(int(rot*1000))
    for v_ in bm_.verts: v_.co = Vector((v_.co.x*q.uniform(.8, 1.3), v_.co.y*q.uniform(.8, 1.3), v_.co.z*q.uniform(.5, .85)))*(1+.18*sin(v_.co.x*4+rot)*cos(v_.co.y*3))
    me = bpy.data.meshes.new(name); bm_.to_mesh(me); bm_.free(); me.materials.append(mat)
    o = bpy.data.objects.new(name, me); COL.objects.link(o); o.location = loc; o.scale = (s, s, s); o.rotation_euler = (q.uniform(-.3, .3), q.uniform(-.3, .3), rot); return o

def sky(ev=1.):
    w = bpy.data.worlds.new('Golden'); S.world = w; w.use_nodes = True; nt = w.node_tree; N = nt.nodes
    sk = N.new('ShaderNodeTexSky'); sk.sky_type = 'NISHITA'; sk.sun_elevation, sk.sun_rotation = SUN; sk.altitude = 1500; sk.air_density = 1.4; sk.dust_density = 3.2; sk.sun_size = radians(1.6); sk.sun_intensity = .5
    bg = N['Background']; bg.inputs[1].default_value = .32*ev; nt.links.new(sk.outputs[0], bg.inputs[0])
    d = Vector((cos(SUN[0])*sin(SUN[1]), cos(SUN[0])*cos(SUN[1]), sin(SUN[0])))             # toward the sun, as Nishita places it (measured)
    lamp('Sun', 'SUN', (0, 0, 50), (1, .70, .44), 5.2*ev, .012, Vector((0, 0, 50))-d*10)
    return d

def grass(pl, st):
    """real ground round the fighters: blades of alpine grass and loose pebbles, none in the crater or on the cliff face"""
    g = pl.copy(); g.data = pl.data.copy(); g.name = 'Grass ground'; COL.objects.link(g)
    bm_ = bmesh.new(); bm_.from_mesh(g.data)
    bmesh.ops.delete(bm_, geom=[v for v in bm_.verts if not (abs(v.co.x) < 40 and -24 < v.co.y < 24)], context='VERTS'); bm_.to_mesh(g.data); bm_.free()
    V = g.data.vertices; vg = g.vertex_groups.new(name='dens'); k = st.get('crater', 0); R = CR['r']*k
    for v in V:
        w = min(1., max(0., (v.normal.z-.80)/.12))*min(1., max(0., (v.co.z+.8)/.6))
        if k: w *= min(1., max(0., (np.hypot(v.co.x-CR['x'], v.co.y-CR['y'])-R*1.05)/(R*.25)))
        vg.add([v.index], w, 'REPLACE')
    m = bpy.data.materials.new('Grass blades'); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links; B = N['Principled BSDF']
    hi = N.new('ShaderNodeHairInfo'); cr = N.new('ShaderNodeValToRGB'); L.new(hi.outputs['Random'], cr.inputs[0]); e = cr.color_ramp.elements
    e[0].color = (.030, .050, .012, 1); e[1].color = (.20, .17, .075, 1); e.new(.45).color = (.055, .080, .020, 1); e.new(.8).color = (.10, .105, .035, 1)
    tip = N.new('ShaderNodeMix'); tip.data_type = 'RGBA'; L.new(hi.outputs['Intercept'], tip.inputs[0]); L.new(cr.outputs[0], tip.inputs[6]); tip.inputs[7].default_value = (.26, .22, .11, 1)
    mi = N.new('ShaderNodeMath'); mi.operation = 'POWER'; L.new(hi.outputs['Intercept'], mi.inputs[0]); mi.inputs[1].default_value = 3; L.new(mi.outputs[0], tip.inputs[0])
    L.new(tip.outputs[2], B.inputs['Base Color']); B.inputs['Roughness'].default_value = .55
    try: B.inputs['Subsurface Weight'].default_value = .15
    except KeyError: pass
    g.data.materials.append(m)
    def system(name, count, length, kids):
        md = g.modifiers.new(name, 'PARTICLE_SYSTEM'); ps = md.particle_system; ps.vertex_group_density = 'dens'; s = ps.settings; s.type = 'HAIR'; s.count = count; s.hair_length = length
        s.emit_from = 'FACE'; s.use_emit_random = True; s.distribution = 'RAND'; s.use_advanced_hair = False; s.hair_step = 5; s.display_step = 2
        if kids: s.child_type = 'INTERPOLATED'; s.rendered_child_count = kids; s.child_percent = 1; s.child_radius = .35; s.roughness_1 = .04; s.roughness_1_size = .8; s.roughness_endpoint = .06; s.child_length = .55; s.child_length_threshold = .35; s.clump_factor = -.1
        return s
    s = system('Grass', 120000, .32, 14); s.material_slot = m.name; s.root_radius = 1.; s.tip_radius = 0.; s.radius_scale = .012; s.use_close_tip = True
    g.show_instancer_for_render = False
    peb = [rock('Pebble', Vector((i*3, 0, -5000)), 1, i*1.7, M_['boulder'], 2) for i in range(3)]
    col = bpy.data.collections.new('Pebbles'); [col.objects.link(o) for o in peb]
    s = system('Pebbles', 5000, .05, 0); s.render_type = 'COLLECTION'; s.instance_collection = col; s.particle_size = .05; s.size_random = .85
    s.use_rotations = True; s.rotation_mode = 'NOR'; s.phase_factor_random = 2.; s.rotation_factor_random = .6
    return g

M_ = {}
def valley(st):
    M_['ground'] = terrain_mat('Plateau rock', 600., None, 1.)
    M_['range'] = terrain_mat('Range rock', 18000., 1700, 1., sc=.09, forest=1, dentfx=st.get('dent', 0))      # snow above 1700 so the dent and the hole open in dark rock
    M_['forest'] = terrain_mat('Valley forest', 12000., None, 1., sc=.2, forest=1)
    M_['boulder'] = terrain_mat('Boulder', 600.)
    d = sky(st.get('ev', 1.)); pl = plateau(st); range_(st); valley_floor(); boulders(st); grass(pl, st)
    return d
