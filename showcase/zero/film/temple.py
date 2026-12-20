# The ruined temple at golden hour: granite slabs, two rows of carved pillars with brackets and beams, a stepped tower, boulder hills, grass in the cracks, a clouded evening sky. Run by still.py with exec.
# The open court runs along Y, the tower stands at -Y. The sun is low, see SUN.
SUN = Vector((-.50, -.80, .33)).normalized()
def granite(name, c, c2, dirt=(.10, .052, .026), sc=1., joint=0):
    k = N(name); B = k.b.inputs; k.co = k.n('TexCoord').outputs['Object']; inf = k.n('ObjectInfo').outputs['Random']; ad = k.n('VectorMath', operation='ADD'); off = k.n('CombineXYZ'); k.l(k.math('MULTIPLY', inf, 61.), off.inputs[0]); k.l(k.math('MULTIPLY', inf, 23.), off.inputs[1]); k.l(k.co, ad.inputs[0]); k.l(off.outputs[0], ad.inputs[1]); P = ad.outputs[0]; k.co = P
    mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (1.7*sc, 1.7*sc, .22*sc); k.l(P, mp.inputs[0]); run = k.ramp(k.noise(1, 8, mp.outputs[0], .66), .50, .74); big, mid, fine = k.noise(.55*sc, 8, rough=.62), k.noise(3.4*sc, 9, rough=.7), k.noise(30*sc, 5, rough=.7)
    col = k.mix(k.ramp(big, .30, .70), c, c2); col = k.mix(k.math('MULTIPLY', run, .72), col, dirt); col = k.mix(k.math('MULTIPLY', k.ramp(mid, .56, .70), .40), col, tuple(v*.45 for v in c)); col = k.mix(k.math('MULTIPLY', k.ramp(fine, .60, .72), .30), col, tuple(min(1, v*1.5) for v in c2))
    worn = k.math('MULTIPLY', k.edge(.05), k.ramp(k.noise(6, 7, rough=.7), .36, .60)); col = k.mix(k.math('MULTIPLY', worn, .65), col, tuple(min(1, v*1.45) for v in c2)); x = k.n('Mix', data_type='RGBA', blend_type='MULTIPLY'); x.inputs[0].default_value = 1; k.l(col, x.inputs[6]); k.l(k.mix(inf, (.74,)*3, (1.14, 1.12, 1.08)), x.inputs[7]); k.l(x.outputs[2], B['Base Color'])
    k.l(k.math('ADD', .70, k.math('MULTIPLY', big, .22)), B['Roughness']); B['Specular IOR Level'].default_value = .35; nr = k.n('Bevel', samples=4); nr.inputs[0].default_value = .035; k.l(k.bump(big, .35, .30/sc, k.bump(mid, .55, .06/sc, k.bump(fine, .45, .010/sc, nr.outputs[0]))), B['Normal']); return k.m
def earth():
    k = N('Earth'); B = k.b.inputs; a, b = k.noise(.07, 9, rough=.62), k.noise(1.4, 8, rough=.7); k.l(k.mix(k.ramp(a, .38, .62), k.mix(b, (.20, .105, .050), (.34, .20, .105)), k.mix(b, (.10, .085, .030), (.21, .17, .065))), B['Base Color']); B['Roughness'].default_value = .95; k.l(k.bump(b, .7, .12), B['Normal']); return k.m
def grassm(): k = N('Grass'); B = k.b.inputs; inf = k.n('ObjectInfo').outputs['Random']; k.l(k.mix(inf, (.34, .26, .085), (.17, .185, .05)), B['Base Color']); B['Roughness'].default_value = .75; B['Subsurface Weight'].default_value = .0; B['Transmission Weight'].default_value = .0; return k.m
M.update(gran=granite('Granite', (.30, .190, .112), (.47, .33, .205)), gran2=granite('Granite dark', (.21, .130, .080), (.36, .25, .155)), slab=granite('Slab', (.27, .175, .108), (.42, .30, .195), sc=.8), far=granite('Boulder', (.30, .185, .110), (.48, .33, .205), sc=.35), fresh=granite('Fresh break', (.50, .38, .26), (.64, .51, .37), (.42, .30, .20), 1.6), earth=earth(), grass=grassm(),
         ribbon=simple('Ribbon steel', (.62, .64, .66), .16, 1), spark2=glow('Hot spark', (1, .55, .16), 30), crackg=glow('Crack light', (.14, .55, 1), 26), beam1=glow('Beam', (.30, .72, 1), 60), beam0=glow('Beam core', (.62, .88, 1), 45), threadg=glow('Thread light', (1, .035, .025), 1.5), shade=simple('Dry wood', (.10, .06, .035), .9))
def weld(parts, name, mat):
    """many boxes in one mesh"""
    V2, F2 = [], []
    for c, s_ in parts:
        n0 = len(V2); V2 += [(c[0]+x*s_[0]/2, c[1]+y*s_[1]/2, c[2]+z*s_[2]/2) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]; F2 += [tuple(n0+i for i in f) for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
    o = obj(name, newmesh(name, V2, F2), mat, None, 2); b = o.modifiers.new('B', 'BEVEL'); b.width = .035; b.segments = 2; b.limit_method = 'ANGLE'; return o
def rockmesh(seed, kind='ball', r=1.):
    """boulder or broken block, shaped by real noise"""
    bm = bmesh.new(); q = random.Random(seed); off = Vector((q.uniform(0, 99),)*3)
    if kind == 'ball': bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1)
    else: bmesh.ops.create_cube(bm, size=1.5); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=11, use_grid_fill=True)
    if kind != 'ball':
        for _ in range(5):                                                         # planes of fracture
            n_ = Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1))).normalized(); d_ = q.uniform(.46, .74)
            for v in bm.verts:
                h = v.co.dot(n_)-d_
                if h > 0: v.co -= n_*h
    for v in bm.verts:
        n_ = v.co.normalized(); p = v.co*1.1+off; v.co += n_*((.20 if kind == 'ball' else .05)*fbm(p, 3)+(.05 if kind == 'ball' else .035)*fbm(p*4, 3)); v.co *= r
    me = bpy.data.meshes.new('Rock'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.set_sharp_from_angle(angle=radians(40)) if kind != 'ball' else None; return me
def put(me, loc, rot, s_, mat=None, name='Stone', idx=3):
    o = bpy.data.objects.new(name, me); COL.objects.link(o); o.location = loc; o.rotation_euler = rot; o.scale = s_ if hasattr(s_, '__len__') else (s_,)*3; o.pass_index = idx
    if not me.materials: me.materials.append(M[mat or 'gran'])
    return o
def chunks():
    global CH
    CH = [rockmesh(40+i, 'block') for i in range(7)]
    for i, m_ in enumerate(CH): m_.materials.append(M['fresh' if i % 3 == 0 else 'gran'])
def ribbon(P, w=.10, name='Ribbon', turn=0., th=.012):
    """spring steel strip along a smooth path"""
    P = [Vector(p) for p in P]; Q = []; P = [P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]
    for i in range(1, len(P)-2):
        for t in np.linspace(0, 1, 26, endpoint=i == len(P)-3): a, b, c, d = P[i-1:i+3]; Q.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    V2, side = [], None; n = len(Q)
    for i, p in enumerate(Q):
        d = (Q[min(i+1, n-1)]-Q[max(i-1, 0)]).normalized(); side = (d.orthogonal() if side is None else side-d*side.dot(d)).normalized(); s2 = side*cos(turn+i*.012)+d.cross(side)*sin(turn+i*.012); u = d.cross(s2); k = min(1, (n-i)/14)**.7; V2 += [p-s2*w*k/2, p+u*th, p+s2*w*k/2, p-u*th]
    o = obj(name, newmesh(name, V2, [(i*4+j, i*4+(j+1) % 4, i*4+4+(j+1) % 4, i*4+4+j) for i in range(n-1) for j in range(4)]), 'ribbon', None, 4); o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons)); o.data.set_sharp_from_angle(angle=radians(30)); return o
def pillar_parts(h=10.5):
    """square carved shaft: plinth, panels, eight-sided waist with rings, cushion and brackets"""
    L = [((0, 0, .30), (2.5, 2.5, .6)), ((0, 0, .72), (2.2, 2.2, .24)), ((0, 0, 1.75), (1.86, 1.86, 1.85)), ((0, 0, 5.0), (1.80, 1.80, 1.25)), ((0, 0, 8.35), (1.74, 1.74, .95))]
    for z, sz, w in ((1.75, 1.35, 1.30), (5.0, .86, 1.26), (8.35, .62, 1.2)):                         # framed panels with a figure-like boss
        for a in range(4):
            c, s_ = round(cos(a*pi/2)), round(sin(a*pi/2)); f = .93 if z < 3 else .90 if z < 7 else .87
            for u, v, su, sv in ((0, sz/2, w, .10), (0, -sz/2, w, .10), (w/2-.05, 0, .10, sz), (-w/2+.05, 0, .10, sz)): L.append(((c*f-s_*u, s_*f+c*u, z+v), (abs(s_)*su+abs(c)*.10, abs(c)*su+abs(s_)*.10, sv)))
            L += [((c*f, s_*f, z-.05*sz), (abs(s_)*.34+abs(c)*.16, abs(c)*.34+abs(s_)*.16, sz*.52)), ((c*f, s_*f, z+.28*sz), (abs(s_)*.24+abs(c)*.18, abs(c)*.24+abs(s_)*.18, sz*.16))]
    return [p for p in L if p[0][2]+p[1][2]/2 < h+.01]
def temple(sh):
    q = random.Random(7); chunks(); bx('Bed', (0, -12, -.62), (46, 120, .8), 'earth', 0); V2 = []; n = 90; R = 240.
    for j in range(n+1):
        for i in range(n+1): x, y = (i/n-.5)*2*R, (j/n-.5)*2*R; r = max(abs(x)/24, abs(y+12)/62); V2.append((x, y, -.30+min(1, max(0, r-1))*(3.5*fbm((x*.012, y*.012, 3), 4)+1.0*fbm((x*.05, y*.05, 9), 3))))
    g = obj('Land', newmesh('Land', V2, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(n) for i in range(n)]), 'earth', None, 2); g.data.polygons.foreach_set('use_smooth', [True]*n*n)
    kill = sh.get('hole')                                                          # (x, y, r): paving torn out here
    x = -21.
    while x < 21:                                                                   # paving
        w = q.uniform(1.9, 2.9); y = -70-q.uniform(0, 3)
        while y < 46:
            l = q.uniform(2.0, 4.4); cx, cy = x+w/2, y+l/2; dz = q.uniform(-.045, .03); rt = (q.uniform(-.010, .010), q.uniform(-.010, .010), 0); d_ = np.hypot(cx-kill[0], cy-kill[1]) if kill else 99
            if d_ < (kill[2] if kill else 0): k = 1-d_/kill[2]; dz += .9*k*q.random()-.5*k; rt = (q.gauss(0, .35)*k, q.gauss(0, .35)*k, q.gauss(0, .15)*k)
            if q.random() > .018: bx('Slab', (cx, cy, -.20+dz), (w-.045, l-.045, .42), 'slab', .035, rt)
            y += l
        x += w
    pil = weld(pillar_parts(), 'Pillar', 'gran'); wst = [lathe('Waist', [(.84, 2.65), (.84, 2.80), (.74, 2.86), (.74, 3.5), (.82, 3.58), (.82, 3.74), (.74, 3.82), (.74, 4.20), (.84, 4.28), (.84, 4.42)], (0, 0, 0), 'gran', 16), lathe('Waist', [(.82, 5.6), (.82, 5.8), (.70, 5.88), (.72, 6.9), (.80, 6.98), (.80, 7.14), (.70, 7.22), (.70, 7.7), (.80, 7.8), (.80, 7.9)], (0, 0, 0), 'gran', 16), lathe('Cushion', [(.74, 8.8), (1.0, 8.95), (1.16, 9.2), (1.0, 9.45), (.80, 9.55), (1.2, 9.7), (1.2, 9.85), (.5, 9.85)], (0, 0, 0), 'gran', 24)]
    arm = weld([((0, 0, 10.12), (1.5, 3.9, .52)), ((0, 0, 10.0), (3.9, 1.5, .34)), ((0, 1.75, 9.82), (1.1, .5, .4)), ((0, -1.75, 9.82), (1.1, .5, .4))], 'Bracket', 'gran'); drum = [lathe('Drum', [(.001, 0), (.80, 0), (.84, .06), (.84, 1.9), (.80, 2.), (.001, 2.)], (0, 0, 0), 'gran', 16)]
    gone = set(sh.get('gone', ())); half = set(sh.get('half', ())) | {(1, 3), (-1, -5)}
    for sx in (-1, 1):
        for k in range(-9, 6):
            y = k*7.; X = sx*9.6; rz = q.choice((0, pi/2, pi)); key_ = (sx, k)
            for row, xx in ((0, X), (1, sx*17.2)):
                if row == 0 and key_ in gone: continue
                if row == 0 and key_ in half: o = copy_of(wst[0], (xx, y, 0), rz); continue_ = [bx('Stump', (xx, y, .36), (2.5, 2.5, .72), 'gran', .05), bx('Stump', (xx, y, 1.75), (1.86, 1.86, 1.85), 'gran', .05), put(CH[k % 7], (xx, y, 4.5), (q.random(), q.random(), q.random()), .62)]; continue
                for o in (pil, *wst, arm): copy_of(o, (xx, y, 0), rz if o is not arm else 0)
            if k < 5:
                a_, b_ = key_, (sx, k+1)
                if not ({a_, b_} & (gone | half)): bx('Beam', (X, y+3.5, 10.86), (1.7, 6.94, .94), 'gran', .06, (q.uniform(-.006, .006), 0, 0)); bx('Cornice', (X, y+3.5, 11.52), (2.5, 6.9, .36), 'gran2', .08) if q.random() < .8 else None
                if q.random() < .85: bx('Beam', (sx*17.2, y+3.5, 10.86), (1.7, 6.94, .94), 'gran2', .06)
            if not ({key_} & (gone | half)) and q.random() < .8: bx('Roof', (sx*13.4, y, 10.95), (6.6, 1.5, .7), 'gran2', .05); bx('Roof slab', (sx*13.4, y+q.uniform(-1, 1), 11.5), (8.8, 5.6, .34), 'gran2', .06)
    for o in (pil, *wst, arm, *drum): o.location.z = -200
    for i in range(16): x, y = q.choice((-1, 1))*q.uniform(5.8, 8.4), q.uniform(-58, 26); put(q.choice(CH), (x, y, .25), (q.uniform(0, 6), q.uniform(0, 6), q.uniform(0, 6)), q.uniform(.25, .95))
    tow, z, w, d_ = [], 0., 30., 18.                                                # tower in eleven steps, every step with niches
    tow.append(((-9.4, 0, 7), (11.2, d_, 14))); tow.append(((9.4, 0, 7), (11.2, d_, 14))); tow.append(((0, 0, 12.2), (9, d_*.8, 3.6))); z = 14.
    for i in range(9):
        h = 4.6*.90**i; w *= .885; d_ *= .90; tow += [((0, 0, z+h*.42), (w*.93, d_*.93, h*.84)), ((0, 0, z+h*.90), (w, d_, h*.20)), ((0, 0, z+h*.06), (w*.98, d_*.98, h*.12))]; m_ = max(5, int(w/2.3)) | 1
        for c in range(m_):
            x_ = (c-(m_-1)/2)*w*.92/m_; ww = w*.92/m_; b = .5 if abs(c-(m_-1)/2) > .6 else .9; tow += [((x_, d_*.47, z+h*.40), (ww*.66, .7*b+.5, h*.60)), ((x_, d_*.47, z+h*.74), (ww*.44, .7*b+.7, h*.20)), ((x_, d_*.47+.4*b+.2, z+h*.36), (ww*.30, .5, h*.36))]
        z += h
    o = weld(tow, 'Tower', 'far'); o.location = (0, -86, 0); r_ = lathe('Barrel', [(.1, -1), (1., -.96), (1.06, -.8), (1., -.6), (1., .6), (1.06, .8), (1., .96), (.1, 1)], (0, -86, z+1.3), 'far', 32); r_.rotation_euler = (0, pi/2, 0); r_.scale = (2.5, 2.5, w*.46)
    for i in range(5): f_ = lathe('Finial', [(.02, 0), (.30, .1), (.42, .5), (.2, .9), (.26, 1.1), (.02, 2.0)], (-w*.36+i*w*.18, -86, z+3.6), 'far', 16)
    B = [rockmesh(i) for i in range(6)]                                             # boulder hills
    for m_ in B: m_.materials.append(M['far'])
    for i in range(260):
        a = q.uniform(0, 2*pi); r = q.uniform(75, 190); x, y = r*cos(a), r*sin(a)-12; hill_ = 26*max(0, sin(a*3+1.1))**1.5*min(1, (r-70)/60)+9*max(0, sin(a*7))*min(1, (r-70)/60); s_ = q.uniform(2.5, 9)*(1 if r > 100 else .6)
        if abs(x) < 24 and y < 60: continue
        put(q.choice(B), (x, y, hill_*q.uniform(.15, 1)-1), (q.uniform(-.4, .4), q.uniform(-.4, .4), q.uniform(0, 6)), (s_, s_*q.uniform(.8, 1.2), s_*q.uniform(.6, .95)), name='Boulder', idx=2)
    T = []                                                                          # dry grass in the joints
    for t in range(5):
        V2, F2 = [], []
        for b in range(26): a = q.uniform(0, 2*pi); r = abs(q.gauss(0, .13)); l = q.uniform(.25, .85); c = Vector((r*cos(a), r*sin(a), 0)); d2 = Vector((cos(a)*q.uniform(.1, .6), sin(a)*q.uniform(.1, .6), 1)).normalized(); sd = Vector((-sin(a), cos(a), 0))*.012; n0 = len(V2); V2 += [c-sd, c+sd, c+d2*l*.55+sd*.8, c+d2*l*.55-sd*.8, c+d2*l+Vector((cos(a), sin(a), -.3))*l*.25]; F2 += [(n0, n0+1, n0+2, n0+3), (n0+3, n0+2, n0+4)]
        me = newmesh('Tuft', V2, F2); me.materials.append(M['grass']); T.append(me)
    for i in range(900): e = q.random(); x, y = (q.gauss(0, 1)*2+q.choice((-1, 1))*9.6, q.uniform(-66, 40)) if e < .6 else (q.uniform(-21, 21), q.uniform(-66, 44)); put(q.choice(T), (x, y, 0), (0, 0, q.uniform(0, 6)), q.uniform(.5, 1.5) if abs(x) > 6 else q.uniform(.25, .6), name='Tuft', idx=2)
def evening():
    """low sun, warm horizon, high blue, lit clouds"""
    w = S.world; t = w.node_tree; t.nodes.clear(); k = N.__new__(N); k.t = t; out = k.n('OutputWorld'); bg = k.n('Background'); k.l(bg.outputs[0], out.inputs[0]); co = k.n('TexCoord').outputs['Generated']; k.co = co; sp = k.n('SeparateXYZ'); k.l(co, sp.inputs[0]); z = sp.outputs[2]; d = k.n('VectorMath', operation='DOT_PRODUCT'); k.l(co, d.inputs[0]); d.inputs[1].default_value = SUN; c = k.math('MAXIMUM', d.outputs['Value'], 0); m = k.math
    sky = k.mix(k.ramp(z, .0, .62), (.98, .58, .28), (.115, .235, .46)); sky = k.mix(k.ramp(z, -.02, .16), (1.15, .60, .25), sky); sky = k.mix(m('MULTIPLY', m('POWER', c, 5), .75), sky, (1.5, .82, .36)); sky = k.mix(m('POWER', c, 60), sky, (4., 2.5, 1.2))
    dv = m('ADD', m('MAXIMUM', z, .02), .16); pl = k.n('CombineXYZ'); k.l(m('DIVIDE', sp.outputs[0], dv), pl.inputs[0]); k.l(m('DIVIDE', sp.outputs[1], dv), pl.inputs[1]); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (.85, 1.5, 1); mp.inputs['Location'].default_value = (3.1, 1.2, 0); k.l(pl.outputs[0], mp.inputs[0]); cl = k.noise(1.15, 12, mp.outputs[0], .60); cv = k.ramp(cl, .47, .66); thick = k.ramp(cl, .55, .78)
    lit = k.mix(thick, k.mix(m('POWER', c, 3), (1.05, .66, .44), (2.4, 1.45, .75)), (.40, .28, .29)); sky = k.mix(m('MULTIPLY', cv, k.ramp(z, .015, .14)), sky, lit); k.l(sky, bg.inputs[0]); bg.inputs[1].default_value = 1.; w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 1024
