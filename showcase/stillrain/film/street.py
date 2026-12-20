# Rain street at night: wet asphalt with puddles, brick and shutters, our own neon signs, street lamps, wires, hanging rain. Run by still.py with exec. Street runs along Y.
def asphalt():
    k = N('Asphalt'); B = k.b.inputs; big, pud, gr = k.noise(.16, 6, rough=.55), k.noise(.42, 5, rough=.5), k.noise(22, 6, rough=.75); wet = k.ramp(pud, .50, .56); k.l(k.mix(wet, k.mix(gr, (.018, .019, .022), (.052, .053, .058)), (.008, .009, .011)), B['Base Color']); k.l(k.math('SUBTRACT', .46, k.math('MULTIPLY', wet, .43)), B['Roughness']); B['Specular IOR Level'].default_value = .6; B['Coat Weight'].default_value = .35; B['Coat Roughness'].default_value = .18
    inv = k.math('SUBTRACT', 1, wet); k.l(k.bump(k.math('MULTIPLY', gr, inv), .55, .035, k.bump(big, .12, .2)), B['Normal']); return k.m
def brick(c, c2):
    k = N('Brick'); B = k.b.inputs; t = k.n('TexBrick'); co = k.n('TexCoord').outputs['Object']; sp = k.n('SeparateXYZ'); k.l(co, sp.inputs[0]); cv = k.n('CombineXYZ'); k.l(sp.outputs[1], cv.inputs[0]); k.l(sp.outputs[2], cv.inputs[1]); k.l(cv.outputs[0], t.inputs['Vector']); t.inputs['Scale'].default_value = 1.; t.inputs['Brick Width'].default_value = .62; t.inputs['Row Height'].default_value = .22; t.inputs['Mortar Size'].default_value = .018; t.inputs['Color1'].default_value = (*c, 1); t.inputs['Color2'].default_value = (*c2, 1); t.inputs['Mortar'].default_value = (.02, .02, .02, 1)
    x = k.n('Mix', data_type='RGBA', blend_type='MULTIPLY'); x.inputs[0].default_value = 1; k.l(t.outputs[0], x.inputs[6]); k.l(k.mix(k.ramp(k.noise(.5, 8, rough=.7), .3, .7), (.35,)*3, (1.1,)*3), x.inputs[7]); k.l(x.outputs[2], B['Base Color']); B['Roughness'].default_value = .5; k.l(k.bump(t.outputs[1], -.5, .03, k.bump(k.noise(18, 6), .4, .02)), B['Normal']); return k.m
def sheetmetal(name, c): k = N(name); B = k.b.inputs; n_ = k.noise(1.3, 8, rough=.7); k.l(k.mix(k.ramp(n_, .45, .7), c, (.05, .025, .012)), B['Base Color']); B['Metallic'].default_value = .5; B['Roughness'].default_value = .42; k.l(k.bump(n_, .3, .02), B['Normal']); return k.m
def water():
    k = N('Water drop'); B = k.b.inputs; B['Base Color'].default_value = (1, 1, 1, 1); B['Roughness'].default_value = 0; B['IOR'].default_value = 1.33; B['Transmission Weight'].default_value = 1; return k.m
def window_(): k = N('Lit window'); B = k.b.inputs; inf = k.n('ObjectInfo').outputs['Random']; k.l(k.mix(inf, (1, .42, .13), (.30, .55, 1)), B['Emission Color']); k.l(k.math('MULTIPLY', k.ramp(inf, .35, .9), 1.1), B['Emission Strength']); B['Base Color'].default_value = (.01, .012, .016, 1); B['Roughness'].default_value = .08; return k.m
M.update(asphalt=asphalt(), brick=brick((.085, .032, .022), (.14, .055, .035)), brick2=brick((.045, .05, .06), (.08, .085, .095)), shutter=sheetmetal('Shutter', (.05, .075, .085)), steel_=sheetmetal('Dark steel', (.04, .042, .045)), curb=simple('Curb', (.13, .13, .135), .5), dropm=water(), win=window_(), boltm=simple('Silver', (.62, .64, .68), .18, 1), fletch=simple('Fletch', (.35, .02, .015), .8),
         neonR=glow('Neon red', (1, .035, .03), 13), neonC=glow('Neon teal', (.03, .75, 1), 10), neonA=glow('Neon amber', (1, .42, .06), 11), lampg=glow('Lamp glass', (1, .62, .30), 26), bone_=simple('Paint', (.45, .44, .40), .5))
def words(txt, loc, size, mat, rz, depth=.02, vertical=False):
    c = bpy.data.curves.new('Sign', 'FONT'); c.body = '\n'.join(txt) if vertical else txt; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.size = size; c.space_line = .82; c.fill_mode = 'NONE'; c.bevel_depth = depth; c.bevel_resolution = 2; o = bpy.data.objects.new('Sign', c); COL.objects.link(o); c.materials.append(M[mat]); o.location = loc; o.rotation_euler = (pi/2, 0, rz); return o
def droplet(nu=10, nv=7, hang=0.):
    """one rain drop. hang 0: round, 1: long with a tail"""
    v = []
    for j in range(nv+1):
        a = pi*j/nv; r = sin(a)*(1-.45*hang*(cos(a) > 0)*cos(a)); z = -cos(a)*(1+.6*hang*(cos(a) < 0)*0+1.1*hang*(cos(a) > 0)); v += [(r*cos(2*pi*i/nu), r*sin(2*pi*i/nu), -z*-1) for i in range(nu)]
    f = [(j*nu+i, j*nu+(i+1) % nu, (j+1)*nu+(i+1) % nu, (j+1)*nu+i) for j in range(nv) for i in range(nu)]; return np.array(v), f
def rain(n, seed, box_, stretch=1., r0=.020, keep=None, shift=None, hang=.16):
    """thousands of drops as one mesh. keep(p) says which ones stay, shift(p) moves them"""
    g = np.random.default_rng(seed); lo, hi = np.array(box_[0]), np.array(box_[1]); p = g.uniform(lo, hi, (n, 3)); p = p[keep(p)] if keep else p; p = shift(p) if shift else p; n = len(p); dv, df = droplet(hang=hang); r = r0*g.lognormal(0, .38, n)
    V_ = (dv[None]*r[:, None, None]*np.array([1, 1, stretch])+p[:, None]).reshape(-1, 3); df = np.array(df); F_ = (df[None]+np.arange(n)[:, None, None]*len(dv)).reshape(-1, 4); me = bpy.data.meshes.new('Rain'); me.from_pydata(V_.tolist(), [], F_.tolist()); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); o = obj('Rain', me, 'dropm', None, 4); o.visible_shadow = False; return o
def crown_(x, y, s, q):
    """splash frozen on the ground"""
    n = 40; V_ = []; F_ = []; H = [(1.0, 0), (1.02, .25), (1.10, .55), (1.22, .80)]
    for j, (r, h) in enumerate(H):
        for i in range(n): a = 2*pi*i/n; k = 1+.35*sin(a*9+1)*h; V_.append((x+s*r*cos(a)*(1+.05*sin(a*5)), y+s*r*sin(a), .006+s*h*.75*k))
    F_ = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(3) for i in range(n)]; me = newmesh('Crown', V_, F_); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); o = obj('Crown', me, 'dropm', None, 4); m_ = o.modifiers.new('S', 'SOLIDIFY'); m_.thickness = .010*s/.12; o.visible_shadow = False
def bolt(p, d, s=1.):
    """the silver crossbow bolt"""
    d = Vector(d).normalized(); L = []; o1 = lathe('Bolt', [(.001, 0), (.020, .02), (.020, .95), (.050, .96), (.060, 1.0), (.034, 1.15), (.001, 1.38)], (0, 0, 0), 'boltm', 24); o1.scale = (s,)*3; o1.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); o1.location = Vector(p)-d*1.38*s
    for i in range(3): o = bx('Fletch', (0, 0, 0), (.006, .11, .22), 'fletch', 0); o.parent = o1; o.rotation_euler = (0, 0, i*2*pi/3); o.location = Vector((-sin(i*2*pi/3)*.06, cos(i*2*pi/3)*.06, .13))
    return o1
def street(sh):
    q = random.Random(4); bx('Road', (0, -10, -.25), (40, 120, .5), 'asphalt', 0)
    for y in range(-60, 45, 5): bx('Dash', (0, y, .004), (.16, 2.4, .012), 'bone_', 0)
    for i in range(9): bx('Zebra', (-5.6+1.4*i, 11., .004), (.7, 3.6, .012), 'bone_', 0)
    for sx in (-1, 1):
        for y in range(-60, 45, 3): bx('Kerb', (sx*7.6, y, .10), (.42, 2.96, .30), 'curb', .04)
        bx('Walk', (sx*9.6, -10, .10), (3.6, 120, .22), 'curb', 0); y = 26.
        while y > -62:
            w = q.choice((7, 8.5, 10)); h = q.choice((14, 18, 23, 28)); m_ = q.choice(('brick', 'brick2')); X = sx*(11.4+2.); bx('House', (X, y-w/2, h/2), (4, w-.1, h), m_, .03); bx('Ledge', (sx*11.3, y-w/2, 4.9), (.5, w, .22), 'curb', .03)
            for k in range(int(w*2.2)): bx('Slat', (sx*11.36, y-w/2, .4+.19*k*1.02), (.09, w*.72, .17), 'shutter', .02) if .4+.19*k < 3.9 else None
            for f_ in range(int((h-6)//3.4)):
                for c_ in range(int(w//2.3)): bx('Window', (sx*11.36, y-1.4-2.3*c_, 7+3.4*f_), (.10, 1.25, 1.9), 'win', 0); bx('Sill', (sx*11.30, y-1.4-2.3*c_, 5.95+3.4*f_), (.3, 1.5, .12), 'curb', .02)
            aw = q.random()
            if aw < .6: o = bx('Awning', (sx*10.5, y-w/2, 4.35), (1.9, w*.8, .07), 'shutter', .01, (0, sx*.22, 0))
            for _ in range(2): yy = y-q.uniform(.5, w-.5); bx('Pipe', (sx*11.28, yy, h/2), (.13, .13, h), 'steel_', .05)
            bx('Unit', (sx*11.0, y-q.uniform(1.5, w-1.5), 5.7), (.8, 1.1, .8), 'steel_', .05); y -= w
    for sx, y0 in ((-1, 2.), (1, -7.), (-1, -18.), (1, -30.), (-1, -44)):
        lathe('Post', [(.17, 0), (.15, .5), (.085, .7), (.07, 8.2)], (sx*8.3, y0, .2), 'steel_', 20); bx('Arm', (sx*7.5, y0, 8.4), (1.8, .10, .10), 'steel_', .03); bx('Head', (sx*6.8, y0, 8.34), (.95, .36, .16), 'steel_', .04); bx('Glass', (sx*6.8, y0, 8.24), (.80, .26, .05), 'lampg', 0); lamp('Street', 'SPOT' if 0 else 'AREA', (sx*6.8, y0, 8.1), (1, .64, .34), 620*sh.get('lamps', 1), .6, (sx*6.6, y0, 0))
    W = [('TEA', -10.9, 1.2, 7.4, 1.5, 'neonR', 1), ('NOODLES', 10.9, -2.6, 8.4, .95, 'neonC', 1), ('HOTEL', -10.9, -11., 8.8, 1.2, 'neonA', 1), ('OPEN', 10.9, -15., 7., 1.15, 'neonR', 1), ('24 H', -10.9, -24., 7.6, 1.4, 'neonC', 0), ('BAR', 10.9, -27., 8., 1.7, 'neonA', 1)]
    for t, x, y, z, s, m_, v in W:
        sg = 1 if x < 0 else -1; n_ = len(t) if v else 1; hh = n_*s*.82+.5 if v else s+.5; ww = s*.95 if v else s*.62*len(t)+.4; px = x+sg*(ww/2+.35)
        bx('Panel', (px, y-.12, z), (ww, .16, hh), 'steel_', .04); words(t, (px, y+.03, z), s*.92, m_, pi, .030, bool(v)); words(t, (px, y-.27, z), s*.92, m_, 0, .030, bool(v)); bx('Stay', (x+sg*.2, y-.12, z+hh*.3), (.5, .06, .06), 'steel_', 0); col = dict(neonR=(1, .06, .05), neonC=(.05, .7, 1), neonA=(1, .42, .08))[m_]; lamp('Neon', 'AREA', (px, y+.7, z), col, 240*sh.get('neon', 1), 1.5, (0, y+7, 1.5))
    for i in range(6):                                                              # wires between the houses
        y = 6-9*i; z = 10.5+q.uniform(0, 3); bars = [(Vector((x_, y+q.uniform(-.02, .02), z-1.1*(1-(x_/11.3)**2)))) for x_ in np.linspace(-11.3, 11.3, 24)]; cu = bpy.data.curves.new('Wire', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .022; s_ = cu.splines.new('POLY'); s_.points.add(23)
        for a, b in zip(s_.points, bars): a.co = (*b, 1)
        o = bpy.data.objects.new('Wire', cu); COL.objects.link(o); cu.materials.append(M['steel_'])
    for i in range(sh.get('crowns', 26)): x, y = q.gauss(0, 3.5), q.uniform(-9, 9); crown_(x, y, q.uniform(.05, .13), q)
    lamp('Sky', 'AREA', (0, -30, 30), (.30, .42, .75), 9000*sh.get('sky', 1), 24, (0, -6, 0)).visible_glossy = False; bpy.data.objects[[o.name for o in bpy.data.objects if o.name.startswith('Sky')][0]].visible_transmission = False
