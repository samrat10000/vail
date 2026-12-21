# The temple hall: boards, lacquer columns, lattice walls, candles, lanterns and the round moon window. Run by fight.py with exec.
# Keep roughness above .28: below .274 the denoiser follows the reflection and leaves flickering grain
def wood(name, c, c2, rough, axis=2, gloss=.0):
    k = N(name); B = k.b.inputs; k.co = k.n('TexCoord').outputs['Object']; inf = k.n('ObjectInfo').outputs['Random']; off = k.n('CombineXYZ'); k.l(k.math('MULTIPLY', inf, 37.), off.inputs[0]); k.l(k.math('MULTIPLY', inf, 91.), off.inputs[2])
    ad = k.n('VectorMath', operation='ADD'); k.l(k.co, ad.inputs[0]); k.l(off.outputs[0], ad.inputs[1]); mp = k.n('Mapping'); sc = [7., 7., 7.]; sc[axis] = .45; mp.inputs['Scale'].default_value = sc; k.l(ad.outputs[0], mp.inputs[0])
    w = k.n('VectorMath', operation='ADD'); k.l(mp.outputs[0], w.inputs[0]); k.l(k.noise(.9, 3, ad.outputs[0]), w.inputs[1])
    g, f = k.noise(1.1, 8, w.outputs[0], .62), k.noise(6, 5, mp.outputs[0], .7); c_ = k.mix(k.ramp(g, .30, .70), c, c2); worn = k.math('MULTIPLY', k.edge(.04), k.ramp(k.noise(4, 7), .4, .62)); c_ = k.mix(k.math('MULTIPLY', worn, .6), c_, tuple(min(1, v*3+.03) for v in c2))
    x = k.n('Mix', data_type='RGBA', blend_type='MULTIPLY'); x.inputs[0].default_value = 1; k.l(c_, x.inputs[6]); k.l(k.mix(inf, (.62,)*3, (1.12,)*3), x.inputs[7]); k.l(x.outputs[2], B['Base Color'])
    k.l(k.math('ADD', rough, k.math('MULTIPLY', k.ramp(k.noise(.55, 8, rough=.7), .35, .65), .28)), B['Roughness']); B['Coat Weight'].default_value = gloss; B['Coat Roughness'].default_value = .12; k.l(k.bump(f, .22, .012, k.bump(g, .22, .02)), B['Normal']); return k.m
def simple(name, c, r, metal=0, sss=0):
    k = N(name); B = k.b.inputs; B['Roughness'].default_value = r; B['Metallic'].default_value = metal; k.l(k.mix(k.noise(5, 8, rough=.7), tuple(v*.55 for v in c), tuple(min(1, v*1.25) for v in c)), B['Base Color']); k.l(k.bump(k.noise(14, 7, rough=.7), .4, .03), B['Normal'])
    if sss: B['Subsurface Weight'].default_value = sss; B['Subsurface Radius'].default_value = (.3, .12, .05); B['Subsurface Scale'].default_value = .4
    return k.m
def paper():
    k = N('Paper'); B = k.b.inputs; fib = k.noise(9, 8, rough=.75); B['Base Color'].default_value = (.62, .50, .34, 1); B['Roughness'].default_value = .9; B['Emission Color'].default_value = (1, .43, .12, 1); k.l(k.math('ADD', .25, k.math('MULTIPLY', k.ramp(fib, .25, .8), 1.1)), B['Emission Strength']); k.l(k.bump(fib, .4, .02), B['Normal']); return k.m
def moonsky():
    k = N('Moon sky'); img = bpy.data.images.load(str(ENG/'moonfall/film/tex/moon_color.png')); co = k.n('TexCoord'); sep = k.n('SeparateXYZ'); k.l(co.outputs['Object'], sep.inputs[0]); x, z = sep.outputs[0], sep.outputs[2]; m = k.math
    r2 = m('ADD', m('MULTIPLY', x, x), m('MULTIPLY', z, z)); r = m('POWER', r2, .5); y = m('POWER', m('MAXIMUM', m('SUBTRACT', 1, r2), 0), .5); cv = k.n('CombineXYZ')
    k.l(m('ADD', m('MULTIPLY', m('ARCTAN2', x, y), 1/(2*pi)), .52), cv.inputs[0]); k.l(m('ADD', m('MULTIPLY', m('ARCSINE', m('MINIMUM', m('MAXIMUM', z, -1), 1)), 1/pi), .5), cv.inputs[1])
    im = k.n('TexImage'); im.image = img; k.l(cv.outputs[0], im.inputs[0]); disc = k.ramp(r, 1.004, .992); halo = m('POWER', m('MAXIMUM', m('SUBTRACT', 1, m('MULTIPLY', r, .28)), 0), 5); cl = k.ramp(k.noise(.5, 8, rough=.62), .42, .75)
    sky = k.mix(halo, (.004, .010, .026), (.10, .18, .34)); sky = k.mix(m('MULTIPLY', cl, halo), sky, (.16, .24, .38)); k.b.inputs['Base Color'].default_value = (0, 0, 0, 1); k.l(k.mix(disc, sky, im.outputs[0]), k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = 2.2; k.b.inputs['Specular IOR Level'].default_value = 0; return k.m
M.update(plank=wood('Plank', (.030, .014, .007), (.135, .066, .030), .295, 1, .22), lacquer=wood('Lacquer', (.055, .007, .004), (.17, .022, .011), .295, 2, .5), beam=wood('Beam', (.016, .009, .006), (.060, .033, .018), .55, 0), bar=wood('Bar', (.014, .008, .005), (.050, .026, .014), .5, 2), stone=simple('Stone', (.17, .17, .18), .8), iron2=simple('Old iron', (.06, .058, .06), .5, 1), wax=simple('Wax', (.72, .56, .36), .5, 0, .6), brass=simple('Brass', (.52, .30, .09), .32, 1),
         paper=paper(), plaster=simple('Plaster', (.085, .078, .072), .95), moonsky=moonsky(), flame=glow('Flame', (1, .46, .10), 34), core_=glow('Flame core', (1, .78, .42), 90), spark=glow('Spark', (1, .50, .14), 160), cloth_=simple('Banner', (.12, .010, .008), .95))
def newmesh(name, v, f): m = bpy.data.meshes.new(name); m.from_pydata(v, [], f); return m
def bx(name, c, s_, mat, bev=.05, rot=None):
    o = obj(name, newmesh(name, [(x*s_[0]/2, y*s_[1]/2, z*s_[2]/2) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]), mat, None, 2); o.location = c
    if rot: o.rotation_euler = rot
    if bev: b = o.modifiers.new('B', 'BEVEL'); b.width = bev; b.segments = 2
    return o
def lathe(name, prof, c, mat, n=40):
    me = newmesh(name, [(r*cos(2*pi*i/n), r*sin(2*pi*i/n), z) for r, z in prof for i in range(n)], [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.set_sharp_from_angle(angle=radians(35)); o = obj(name, me, mat, None, 2); o.location = c; return o
def copy_of(o, loc, rz=0): c = o.copy(); COL.objects.link(c); c.location = loc; c.rotation_euler = (0, 0, rz); return c
WY, WR, WZ = -27., 7.2, 9.2                                                        # window: wall position, radius, centre height
def hall(sh):
    q = random.Random(11); x = -12.; lit, br = sh['lit'], sh.get('broken', 0)
    while x < 12:                                                                  # floor boards, uneven by a hair
        w = q.uniform(.85, 1.25); y = -32-q.uniform(0, 9)
        while y < 34: l = q.uniform(9, 16); bx('Board', (x+w/2, y+l/2, -.11+q.uniform(-.008, .008)), (w-.022, l-.03, .22), 'plank', .018, (q.uniform(-.0015, .0015), q.uniform(-.004, .004), 0)); y += l
        x += w
    col = lathe('Column', [(.80, .0), (.80, .12), (.76, .75), (.74, 4), (.74, 13), (.80, 16)], (0, 0, .62), 'lacquer', 56); base = lathe('Base', [(1.28, 0), (1.32, .10), (1.30, .30), (1.12, .48), (1.02, .60), (.80, .64)], (0, 0, 0), 'stone', 48); hoop = lathe('Hoop', [(.80, 0), (.84, .03), (.84, .27), (.80, .30)], (0, 0, 1.6), 'brass', 56)
    for sx in (-1, 1):
        for y in range(-22, 30, 8):
            for o in (col, base, hoop): copy_of(o, (sx*8.3, y, o.location.z), q.uniform(0, 6))
            copy_of(hoop, (sx*8.3, y, 11.2)); bx('Bracket', (sx*8.3, y, 14.3), (3.4, .7, .6), 'beam', .06); bx('Bracket', (sx*8.3, y, 13.7), (2.2, .6, .5), 'beam', .06)
        bx('Rail', (sx*8.3, 2, 15.0), (.95, 62, .9), 'beam', .07); bx('Wall', (sx*12.6, 2, 9), (.3, 64, 19), 'plaster', 0)
        for y in np.arange(-28, 33, 2.0): bx('Post', (sx*12.35, float(y), 9), (.28, .28, 19), 'bar', .03)
        for z in (1.2, 4.2, 7.2, 10.2): bx('Slat', (sx*12.33, 2, z), (.20, 64, .24), 'bar', .03)
    for o in (col, base, hoop): bpy.data.objects.remove(o)
    for y in range(-22, 30, 8): bx('Cross', (0, y, 15.7), (26, .95, 1.0), 'beam', .07); bx('Cross', (0, y+4, 17.2), (26, .5, .6), 'beam', .05)
    for i in range(-5, 6): bx('Rafter', (i*2.3, 2, 17.8), (.36, 64, .5), 'beam', .04)
    bx('Roof', (0, 2, 18.3), (27, 64, .3), 'beam', 0)
    n = 128; hw, z1 = 12.7, 18.4; V2, F2 = [], []                                   # end wall with a round moon window
    for i in range(n): a = 2*pi*i/n; c, s_ = cos(a), sin(a); t = min(hw/max(abs(c), 1e-6), ((z1-WZ) if s_ > 0 else WZ)/max(abs(s_), 1e-6)); V2 += [(WR*c, WY, WZ+WR*s_), (t*c, WY, WZ+t*s_), (WR*c, WY-.6, WZ+WR*s_)]
    for i in range(n): j = (i+1) % n; F2 += [(3*i, 3*j, 3*j+1, 3*i+1), (3*i+2, 3*j+2, 3*j, 3*i)]
    obj('End wall', newmesh('End', V2, F2), 'plaster', None, 2)
    r = lathe('Window ring', [(WR-.25, -.5), (WR-.25, .35), (WR-.10, .5), (WR+.35, .5), (WR+.5, .35), (WR+.5, 0)], (0, WY, WZ), 'lacquer', 128); r.rotation_euler = (-pi/2, 0, 0); q = random.Random(3)
    for i in range(-5, 6):
        u = i*1.2; L = 2*(max(0, WR**2-u*u))**.5
        for hor in (0, 1):
            if br and abs(u) < 5:                                                  # only torn stubs are left round the edge
                for sd in (-1, 1): l = q.uniform(.5, 2.2); e = sd*(L/2-l/2); bx('Stub', (e if hor else u, WY+.1, WZ+(u if hor else e)), (l if hor else .15, .15, .15 if hor else l), 'bar', .02, (q.uniform(-.1, .1), q.uniform(-.1, .1), q.uniform(-.12, .12)))
            else: bx('Lattice', (0 if hor else u, WY+.1+.09*hor, WZ+(u if hor else 0)), (L if hor else .15, .15, .15 if hor else L), 'bar', .02)
    o = obj('Moon sky', newmesh('Sky', [(-9, 0, -9), (9, 0, -9), (9, 0, 9), (-9, 0, 9)], [(0, 1, 2, 3)]), 'moonsky', None, 5); o.location = (1.2, -95, 25); o.scale = (13.,)*3
    if br == 1:
        for i in range(230):                                                       # wall and lattice thrown out into the night
            t = q.random()**.7; a, rr_ = q.uniform(0, 2*pi), q.uniform(.1, 1)**.5*WR*(.75+.7*t); s_ = q.choice((.08, .12, .2, .3, .5, .8)); thin = q.random() < .55
            o = obj('Chip', shardmesh((.13, .13, 1.2*q.uniform(.5, 1.6)) if thin else (s_*1.3, s_*.5, s_), i, 7), 'bar' if thin else 'plaster', None, 3); o.location = (rr_*cos(a), WY-1-11*t*q.random()+q.choice((0, 0, 9))*q.random(), WZ+rr_*sin(a)-1.5*t); o.rotation_euler = [q.uniform(0, 6) for _ in range(3)]
    if br:
        for i in range(90): s_ = q.choice((.06, .1, .16, .28)); o = obj('Rubble', shardmesh((s_*1.6, s_, s_*.7), 500+i, 7), q.choice(('bar', 'plaster')), None, 3); o.location = (q.gauss(0, 4.5), WY+1+abs(q.gauss(0, 6 if br == 2 else 3)), s_*.35); o.rotation_euler = (q.uniform(-.3, .3), q.uniform(-.3, .3), q.uniform(0, 6))
    fl = [(.001, 0), (.030, .03), (.044, .085), (.036, .16), (.016, .25), (.001, .33)]                            # candles on iron stands between the columns
    for sx in (-1, 1):
        for k, y in enumerate(range(-18, 30, 4)):
            on = (k*5 % 12)/12 < lit; X = sx*6.15; lathe('Foot', [(.55, 0), (.55, .05), (.16, .13), (.055, .22), (.05, 2.1), (.10, 2.16), (.46, 2.2), (.48, 2.28), (.44, 2.28)], (X, y, 0), 'iron2', 28)
            for j in range(7):
                a = 2*pi*j/6; px, py = (0, 0) if j == 6 else (.31*cos(a), .31*sin(a)); h = q.uniform(.28, .85)+(.25 if j == 6 else 0); r0 = q.uniform(.075, .10)
                lathe('Candle', [(r0*1.5, 0), (r0*1.18, .04), (r0*1.05, h*.5), (r0, h-.03), (r0*.85, h), (r0*.5, h-.035), (.001, h-.04)], (X+px, y+py, 2.24), 'wax', 18)
                if on:
                    o = lathe('Flame', fl, (X+px, y+py, 2.24+h+.02), 'flame', 12); o.rotation_euler = (q.uniform(-.12, .12)+.35*sh.get('gust', 0), q.uniform(-.12, .12), 0); o.scale = (1.25, 1.25, 1.35); o.visible_shadow = False
                    i = lathe('Core', fl, (X+px, y+py, 2.24+h+.03), 'core_', 10); i.scale = (.55, .55, .6); i.visible_shadow = False
            if on: lamp('Candle', 'POINT', (X, y, 3.35), (1, .62, .34), 170, .28)
    lan = [(.30, 0), (.34, .05), (.62, .22), (.74, .55), (.76, .9), (.70, 1.3), (.50, 1.6), (.34, 1.72), (.30, 1.78)]; U = np.linspace(0, 1, 9)
    for sx in (-1, 1):
        for y in range(-18, 30, 8):
            prof = [(float(np.interp(u, U, [p[0] for p in lan]))*(1+.035*(i % 2)), float(np.interp(u, U, [p[1] for p in lan]))) for i, u in enumerate(np.linspace(0, 1, 34))]; at_ = (sx*6.1, y, 10.2)
            lathe('Lantern', prof, at_, 'paper' if lit > .5 else 'plaster', 40); lathe('Cap', [(.001, 1.95), (.30, 1.93), (.36, 1.80), (.32, 1.74)], at_, 'iron2', 24); lathe('Tassel', [(.32, .05), (.36, 0), (.30, -.1), (.04, -.12), (.035, -.8), (.001, -.82)], at_, 'cloth_', 20); bx('Cord', (sx*6.1, y, 13.8), (.035, .035, 3.6), 'iron2', 0)
            if lit > .5: lamp('Lantern', 'POINT', (sx*6.1, y, 10.9), (1, .55, .26), 230, .7)
    m = sh['moon']; lamp('MoonIn', 'AREA', (1.5, WY-9, 17), (.50, .68, 1), 13000*m, 5, (0, 2, 2)); lamp('MoonSoft', 'AREA', (0, WY+1.5, 9), (.42, .60, 1), 1300*m, 10, (0, 4, 4)).visible_glossy = False
