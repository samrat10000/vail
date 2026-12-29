# Collector statue: turned plinth, sculpted rock, broken moon, forged chain, clear-resin lightning, brass plate.
# Run by scene.py with exec, after Veil is posed. Veil.glb itself is not edited.
from mathutils import noise as mn
BASE_Y, BASE_R, MOON, MOON_R = -1.15, 4.25, Vector((1.0, -3.7, 6.1)), 3.35

def grid(name, P, mat, closed=True, cap=False):
    """P[j, i] -> smooth mesh, i runs round"""
    nj, ni = P.shape[:2]; j, i = np.meshgrid(np.arange(nj-1), np.arange(ni if closed else ni-1), indexing='ij'); k = (i+1) % ni
    f = np.stack([j*ni+i, j*ni+k, (j+1)*ni+k, (j+1)*ni+i], -1).reshape(-1, 4)
    me = bpy.data.meshes.new(name); me.vertices.add(nj*ni); me.vertices.foreach_set('co', P.reshape(-1)); me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.ravel())
    me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(0, f.size, 4)); me.polygons.foreach_set('loop_total', np.full(len(f), 4)); me.update(calc_edges=True)
    me.polygons.foreach_set('use_smooth', [True]*len(f)); o = obj(name, me, mat, None, 2); return o

def crag(p):
    """fractured stone relief at a point: slabs, cracks, grit"""
    w = p+Vector((mn.fractal(p*1.3, 1., 2., 3), mn.fractal(p*1.3+Vector((7, 0, 0)), 1., 2., 3), 0))*.18
    h = 0
    for f, a in ((.62, .30), (1.7, .10)):                          # split blocks: each cell is a tilted flat facet with a sharp crack round it
        q_ = w*f+Vector((f, 2*f, 3)); d, c = mn.voronoi(q_); n = Vector((mn.cell(c[0]*3.1), mn.cell(c[0]*5.3+Vector((9, 0, 0))), mn.cell(c[0]*7.7+Vector((0, 9, 0)))))
        h += a*(n.z*.55+(q_-c[0]).dot(n)*.9-.9*max(0, 1-(d[1]-d[0])*9)**2)
    return h+.035*mn.fractal(p*2.2, 1., 2.1, 6)+.007*mn.fractal(p*13, .8, 2.1, 4)

FEET = []
def ground(x, y):
    """height of the rock. flat steps under his feet, a spire at the back that carries the moon"""
    r = np.hypot(x, y-BASE_Y); h = -.10-.55*max(0, r/3.7)**3+crag(Vector((x, y, 0)))
    for fx, fy, fz, w in FEET:
        k = np.exp(-(np.hypot(x-fx, y-fy)/w)**4); h = h*(1-k)+(fz+.02*mn.fractal(Vector((x*3, y*3, 1)), 1., 2., 4))*k
    d = np.hypot((x-MOON.x)*.9, y-MOON.y-.45); return h+3.6*np.exp(-(d/1.05)**2)*(1+.55*mn.fractal(Vector((x*1.1, y*1.1, 5)), 1., 2., 5))

def rockbase():
    na, nr = 900, 250; P = np.empty((nr+60, na, 3))
    for i in range(na):
        a = 2*pi*i/na; R = 3.62+.22*mn.fractal(Vector((cos(a)*1.6, sin(a)*1.6, 3)), 1., 2., 5)
        for j in range(nr):
            r = R*((j+.5)/nr)**.8; x, y = r*sin(a), BASE_Y+r*cos(a); P[j, i] = x, y, ground(x, y)
        zt = P[nr-1, i, 2]
        for j in range(60):                                                 # broken side wall down to the plinth
            t = (j+1)/60; z = zt+(-1.32-zt)*t; q = Vector((R*sin(a), BASE_Y+R*cos(a), z*1.5)); r = R+.10*t+crag(q)*.8*min(1, 4*t)
            P[nr+j, i] = r*sin(a), BASE_Y+r*cos(a), z
    grid('Sculpted rock', P[:, ::-1], 'stone')

def plinth():
    n = 256; a = np.linspace(0, 2*pi, n, endpoint=False)
    def turn(name, prof, mat): grid(name, np.stack([np.stack([r*np.sin(a), BASE_Y+r*np.cos(a), np.full(n, z)], -1) for r, z in prof])[:, ::-1], mat)
    def rnd(r0, r1, z0, z1, b=.05):
        c = [(r0, z1), (r1-b, z1)]+[(r1-b+b*sin(t), z1-b+b*cos(t)) for t in np.linspace(0, pi/2, 7)]+[(r1-b+b*cos(t), z0+b-b*sin(t)) for t in np.linspace(0, pi/2, 7)]; return c+[(r0, z0)]
    turn('Plinth top', rnd(.01, 4.02, -1.50, -1.28), 'gloss'); turn('Brass ring', rnd(3.9, 4.07, -1.60, -1.50, .03), 'brass'); turn('Plinth', rnd(3.5, BASE_R, -2.62, -1.60, .07), 'gloss')
    turn('Brass foot', rnd(3.9, 4.32, -2.72, -2.62, .04), 'brass')
    # curved brass plate with raised letters, wrapped onto the plinth at the front
    th0 = -.10
    def wrap(o, z0):
        bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); w = o.matrix_world
        for v in me.vertices: c = w @ v.co; t = th0-c.x/BASE_R; r = BASE_R+c.z; v.co = (r*sin(t), BASE_Y+r*cos(t), z0+c.y)
        return me
    S0 = Matrix.Identity(4); mats = []
    m = bpy.data.meshes.new('p'); nx = 80; W, H = 2.3, .74; vs, fs = [], []
    pr = [(0, .0), (0, .045), (.03, .06), (.07, .06), (.085, .045), (.11, .045)]      # stepped border
    for ins, z in pr:
        w, h = W/2-ins, H/2-ins; L = [(-w+2*w*i/nx, -h) for i in range(nx)]+[(w, -h+2*h*i/12) for i in range(12)]+[(w-2*w*i/nx, h) for i in range(nx)]+[(-w, h-2*h*i/12) for i in range(12)]; vs += [(x, y, z) for x, y in L]
    k = 2*nx+24; fs = [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(len(pr)-1) for i in range(k)]; b0 = (len(pr)-1)*k
    for i in range(nx): fs.append((b0+i, b0+i+1, b0+nx+12+nx-i-1, b0+nx+12+nx-i))
    m.from_pydata(vs, [], fs); o = bpy.data.objects.new('p', m); COL.objects.link(o); me = wrap(o, -2.11); bpy.data.objects.remove(o); obj('Nameplate', me, 'patina', None, 2)
    for txt, y, size, sp, font in (('VEIL', .085, .40, 1.35, 'georgiab.ttf'), ('THENIXSAM STUDIO', -.215, .115, 1.35, 'georgiab.ttf')):
        d = bpy.data.curves.new(txt, 'FONT'); d.body = txt; d.font = bpy.data.fonts.load('C:/Windows/Fonts/'+font); d.align_x = 'CENTER'; d.align_y = 'CENTER'; d.size = size; d.space_character = sp; d.extrude = .018; d.bevel_depth = .006; d.bevel_resolution = 2; d.resolution_u = 16
        o = bpy.data.objects.new(txt, d); COL.objects.link(o); o.location = (0, y, .055); me = wrap(o, -2.11); bpy.data.objects.remove(o); obj(txt, me, 'brassb', None, 2)
    for sx in (-1, 1):                                                       # screws
        d = bpy.data.meshes.new('screw'); import bmesh; bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=12, radius=.045); bmesh.ops.scale(bm, vec=(1, 1, .5), verts=bm.verts); bm.to_mesh(d); bm.free()
        o = bpy.data.objects.new('s', d); COL.objects.link(o); o.location = (sx*1.0, 0, .06); me = wrap(o, -2.11); bpy.data.objects.remove(o); obj('Screw', me, 'brassb', None, 2)

def moon():
    """real lunar relief on a sphere, then snapped along rough planes. attribute 'raw' marks the fresh break"""
    h = np.load(HERE/'tex/moon_height.npy').astype('f4'); h = (h-h.mean())/h.std(); H, W = h.shape; nj, ni = 520, 1040; P = np.empty((nj, ni, 3)); raw = np.zeros((nj, ni), 'f4'); uv = np.empty((nj, ni, 2), 'f4')
    cuts = [(Vector((.75, .25, .72)).normalized(), .74), (Vector((.93, .42, .15)).normalized(), .86), (Vector((.30, .15, .95)).normalized(), .90), (Vector((-.2, .35, -.9)).normalized(), .80)]
    for j in range(nj):
        la = pi*(j+.5)/nj
        for i in range(ni):
            lo = 2*pi*i/ni; n = Vector((sin(la)*cos(lo), sin(la)*sin(lo), cos(la))); u, v = ((lo/(2*pi)+.25) % 1)+.5, la/pi; uv[j, i] = u, 1-v
            p = n*(1+.0085*float(h[min(H-1, int(v*H)), int(u*W) % W])); g = 0.
            for c, d in cuts:
                e = p.dot(c)-(d+.045*mn.fractal(n*4+c*3, 1., 2., 6)+.02*mn.fractal(n*13, 1., 2., 4))
                if e > 0: p = p-c*e; g = 1.
            raw[j, i] = g; P[j, i] = MOON+p*MOON_R
    o = grid('Moon', P, 'lunar'); me = o.data; a = me.attributes.new('raw', 'FLOAT', 'POINT'); a.data.foreach_set('value', raw.ravel()); b = me.attributes.new('muv', 'FLOAT_VECTOR', 'POINT'); b.data.foreach_set('vector', np.concatenate([uv, np.zeros((nj, ni, 1), 'f4')], -1).ravel()); return o

def chainrun(path, size, name):
    path = np.array(path, float); ds = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]; n = int(ds[-1]/(size*1.42))+1; pos = np.arange(n)*ds[-1]/(n-1); at_ = lambda v: np.stack([np.interp(v, ds, path[:, j]) for j in range(3)], 1)
    A_, B_ = np.meshgrid(np.arange(32)*2*pi/32, np.arange(12)*2*pi/12, indexing='ij'); link = np.stack([np.cos(A_)*.62*(1+.30*np.cos(B_)), .27*np.sin(B_), np.sin(A_)*(1+.22*np.cos(B_))], -1).reshape(-1, 3)
    F = np.array([(i*12+k, i*12+(k+1) % 12, ((i+1) % 32)*12+(k+1) % 12, ((i+1) % 32)*12+k) for i in range(32) for k in range(12)])
    pp, tt = at_(pos), at_(pos+.05)-at_(pos-.05); tt /= np.linalg.norm(tt, axis=1)[:, None]+1e-9; a1 = np.cross(tt, [.1, 1, .3]); a1 /= np.linalg.norm(a1, axis=1)[:, None]; a2 = np.cross(tt, a1); al = (np.arange(n) % 2)[:, None]*pi/2+.5
    X = a1*np.cos(al)+a2*np.sin(al); Y = np.cross(tt, X); q = link*size; v = pp[:, None]+q[None, :, 0:1]*X[:, None]+q[None, :, 1:2]*Y[:, None]+q[None, :, 2:3]*tt[:, None]
    mesh(name, [tuple(p) for p in v.reshape(-1, 3)], [tuple(int(x) for x in g) for g in (F[None]+np.arange(n)[:, None, None]*len(link)).reshape(-1, 4)], 'forged', None, True, 2)

def chains(V):
    bpy.context.view_layer.update(); hi, lo = sorted((V.J[a].matrix_world @ Vector((0, 0, -2.0)) for a in ('Arm_L', 'Arm_R')), key=lambda p: -p.z)
    print('FIST', [round(q, 2) for q in hi], [round(q, 2) for q in lo]); u = np.linspace(0, 1, 300)[:, None]; w = np.sin(u*pi); A = np.array(hi)
    for k, (tx, ty, tz) in enumerate(((-.62, .62, .48), (-.15, .80, .58))):
        E = np.array(MOON+Vector((tx, ty, tz)).normalized()*MOON_R*.92); chainrun(A+(E-A)*u+w*np.array([-.25*k, .15, -.55-.35*k]), .15, 'Haul%d' % k)
    p = [np.array(lo)]; x, y = lo.x, lo.y; g = ground(x, y)+.14                 # hangs from the low fist, then lies in loops on the rock
    for z in np.linspace(lo.z, g, 40)[1:]: p.append(np.array([x+.03*sin(z*3), y, z]))
    for t in np.linspace(0, 1, 260)[1:]:
        a = 2.2*t*2*pi; r = .15+.95*t; X, Y_ = x-.1+r*sin(a)*1.05+.2*t, y+.35+r*(1-cos(a))*.62-.3*t; p.append(np.array([X, Y_, ground(X, Y_)+.12+.05*(1-t)]))
    p = np.array(p); 
    for _ in range(6): p[1:-1] = (p[:-2]+2*p[1:-1]+p[2:])/4
    chainrun(p, .15, 'Loose')

def bolts():
    """lightning cast in clear blue resin, rooted in the rock"""
    q = random.Random(17); L = []
    def grow(a, b, r, d):
        P = [a, b]; amp = (b-a).length*.17
        for _ in range(5):
            Q = [P[0]]
            for u, v in zip(P, P[1:]): Q += [(u+v)/2+Vector((q.gauss(0, amp), q.gauss(0, amp), q.gauss(0, amp*.6)))*.7, v]
            P = Q; amp *= .5
        L.append((P, r))
        if d:
            for _ in range(3):
                i = q.randrange(5, 24); t = (P[i+5]-P[i]).normalized()+Vector((q.gauss(0, .6), q.gauss(0, .6), q.gauss(.2, .4))); grow(P[i], P[i]+t.normalized()*(b-a).length*q.uniform(.22, .42), r*.55, d-1)
    for x, y, tx, ty, tz in ((-2.5, .5, -2.7, .3, 3.4), (2.6, .6, 2.9, .7, 3.2), (-2.7, -1.5, -2.55, -1.8, 5.2), (2.8, -.9, 2.95, -.6, 4.4), (-1.7, 1.6, -2.3, 2.0, 1.7), (1.9, 1.5, 2.6, 1.9, 1.6)):
        grow(Vector((x, y, ground(x, y)-.1)), Vector((tx, ty, tz)), .115, 2)
    for k, (P, r, mat_) in enumerate([(P, r, 'resin') for P, r in L]+[(P, r*.20, 'filament') for P, r in L]):      # clear cast resin with a lit filament inside
        Q = [P[0]]
        for a, b in zip(P, P[1:]): Q += [a.lerp(b, .25), a.lerp(b, .75)]
        P = Q+[P[-1]]
        d = bpy.data.curves.new('Resin', 'CURVE'); d.dimensions = '3D'; d.bevel_depth = r; d.bevel_resolution = 5; s = d.splines.new('POLY'); s.points.add(len(P)-1); m = len(P)-1
        for i, p in enumerate(P): s.points[i].co = (*p, 1); s.points[i].radius = max(.06, 1-.94*(i/m)**1.1)
        o = bpy.data.objects.new('Resin', d); COL.objects.link(o); o.pass_index = 4; d.materials.append(M[mat_])

def rubble():
    q = random.Random(9)
    for i in range(170):
        a = q.uniform(0, 6.283); r = 3.45*q.random()**.6; x, y = r*sin(a), BASE_Y+r*cos(a); s = q.choice((.03, .04, .06, .09, .14)); lun = q.random() < .45
        if any(np.hypot(x-f[0], y-f[1]) < f[3]*.8 for f in FEET): continue
        o = obj('Chip', shardmesh((s*q.uniform(.8, 1.6), s, s*q.uniform(.6, 1.)), 1500+i, 11), 'lunarchip' if lun else 'stone', None, 2); o.location = (x, y, ground(x, y)+s*.35); o.rotation_euler = [q.uniform(0, 6) for _ in range(3)]

def statue_materials():
    k = N('Stone'); k.co = k.n('NewGeometry').outputs['Position']; a, b, c = k.noise(.9, 9, rough=.66), k.noise(5, 9, rough=.72), k.noise(34, 6, rough=.7)
    col = k.mix(k.ramp(a, .32, .68), (.016, .017, .021), (.075, .078, .086)); col = k.mix(k.math('MULTIPLY', k.ramp(b, .50, .70), .6), col, (.20, .20, .205)); e = k.math('MULTIPLY', k.edge(.05), k.ramp(b, .35, .6)); col = k.mix(k.math('MULTIPLY', e, .75), col, (.42, .43, .45))   # dry-brushed edges
    k.l(col, k.b.inputs['Base Color']); k.l(k.math('SUBTRACT', .86, k.math('MULTIPLY', k.ramp(a, .5, .65), .38)), k.b.inputs['Roughness']); k.l(k.bump(c, .8, .025, k.bump(b, .9, .08)), k.b.inputs['Normal']); M['stone'] = k.m
    im = bpy.data.images.load(str(HERE/'tex/moon_color.png'))
    for name in ('lunar', 'lunarchip'):
        k = N(name); g = k.n('NewGeometry').outputs['Position']; k.co = g; f, d = k.noise(7, 9, rough=.72), k.noise(1.3, 8, rough=.66); raw = k.mix(k.ramp(d, .3, .7), (.10, .10, .11), (.27, .275, .29))
        if name == 'lunar':
            at1 = k.n('Attribute', attribute_name='muv'); t = k.n('TexImage', image=im); k.l(at1.outputs['Vector'], t.inputs['Vector']); at2 = k.n('Attribute', attribute_name='raw'); cv = k.mix(k.ramp(k.math('MULTIPLY', t.outputs['Color'], 1.), .22, .80), (.045, .048, .055), (.46, .46, .455)); base = k.mix(at2.outputs['Fac'], cv, raw)
            v = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value = .62; wv = k.n('VectorMath', operation='ADD'); nn = k.n('TexNoise'); nn.inputs['Scale'].default_value = 1.6; nn.inputs['Detail'].default_value = 6; k.l(g, nn.inputs['Vector']); sc = k.n('VectorMath', operation='SCALE'); sc.inputs['Scale'].default_value = .9; k.l(nn.outputs['Color'], sc.inputs[0]); k.l(g, wv.inputs[0]); k.l(sc.outputs[0], wv.inputs[1]); k.l(wv.outputs[0], v.inputs['Vector'])
            mask = k.ramp(k.noise(.42, 3), .47, .58); cr = k.math('MULTIPLY', k.ramp(v.outputs['Distance'], .022, .004), mask); base = k.mix(k.math('MULTIPLY', k.ramp(v.outputs['Distance'], .05, .012), mask), base, (.03, .035, .05))
            k.b.inputs['Emission Color'].default_value = (.10, .36, 1, 1); k.l(k.math('MULTIPLY', cr, 3.2), k.b.inputs['Emission Strength'])
        else: base = raw
        k.l(base, k.b.inputs['Base Color']); k.b.inputs['Roughness'].default_value = .82; k.l(k.bump(f, .45, .035), k.b.inputs['Normal']); M[name] = k.m
    for name, c, ro in (('brass', (.42, .27, .095), .30), ('brassb', (.95, .74, .38), .16), ('patina', (.055, .040, .026), .42)):
        k = N(name); k.co = k.n('NewGeometry').outputs['Position']; k.b.inputs['Metallic'].default_value = 1; t = k.ramp(k.noise(3.5, 8, rough=.7), .36, .66); k.l(k.mix(t, tuple(q*.45 for q in c), c), k.b.inputs['Base Color']); k.l(k.math('ADD', ro, k.math('MULTIPLY', k.noise(22, 6), .16)), k.b.inputs['Roughness']); M[name] = k.m
    k = N('forged'); k.co = k.n('NewGeometry').outputs['Position']; k.b.inputs['Metallic'].default_value = 1; t = k.noise(6, 8, rough=.72); k.l(k.mix(k.ramp(t, .34, .64), (.07, .068, .068), (.56, .57, .60)), k.b.inputs['Base Color']); k.l(k.math('SUBTRACT', .52, k.math('MULTIPLY', t, .30)), k.b.inputs['Roughness']); k.l(k.bump(k.noise(24, 6, rough=.7), .4, .012), k.b.inputs['Normal']); M['forged'] = k.m
    k = N('resin'); B = k.b.inputs; B['Base Color'].default_value = (.80, .92, 1, 1); B['Transmission Weight'].default_value = 1; B['Roughness'].default_value = .05; B['IOR'].default_value = 1.46; B['Emission Color'].default_value = (.06, .30, 1, 1); B['Emission Strength'].default_value = .04; M['resin'] = k.m; M['filament'] = glow('Filament', (.16, .46, 1), 3.2)
    k = N('table'); g = k.n('NewGeometry').outputs['Position']; sp = k.n('SeparateXYZ'); k.l(g, sp.inputs[0]); k.b.inputs['Base Color'].default_value = (.010, .011, .014, 1); k.l(k.math('ADD', .22, k.math('MULTIPLY', k.noise(5, 6), .14)), k.b.inputs['Roughness']); k.l(k.ramp(sp.outputs[1], -24, -4), k.b.inputs['Alpha']); M['table'] = k.m      # the table melts into the backdrop

def studio():
    """product photography: large soft key, strip rims, a low glow from inside the lightning"""
    T = Vector((0, -.5, 3.6)); lamp('Key', 'AREA', T+Vector((-9, 12, 9)), (1, .95, .88), 3300, 5, T); lamp('FillS', 'AREA', T+Vector((11, 10, 2)), (.70, .82, 1), 800, 7, T)
    lamp('RimA', 'AREA', T+Vector((-9, -8, 6)), (.42, .64, 1), 3600, 1.6, T, sy=9); lamp('RimB', 'AREA', T+Vector((10, -8, 5)), (.55, .72, 1), 2600, 1.6, T, sy=9); lamp('Top', 'AREA', T+Vector((0, 1, 13)), (.92, .96, 1), 1300, 4, T)
    lamp('Face', 'AREA', Vector((-3.5, 9, 7)), (1, .97, .93), 520, 2.2, Vector((0, 0, 4)))
    lamp('Plate', 'AREA', Vector((-1.5, 10, .5)), (1, .90, .76), 420, 2.5, Vector((-.4, 3.1, -2.1))); lamp('Warm', 'AREA', T+Vector((12, 2, -2)), (1, .22, .12), 700, 3, T)
    for x, y, z in ((-2.8, .4, 1.5), (2.9, .5, 1.4), (-3.0, -1.3, 3)): lamp('ResinGlow', 'POINT', (x, y, z), (.10, .36, 1), 45, .5)

def stand(V=None):
    bpy.context.view_layer.update(); FEET.clear()
    for n in ('Leg_L', 'Leg_R'):
        m = V.J[n].matrix_world; c = [m @ Vector((x, y, -2.0)) for x in (-.45, .45) for y in (-.45, .45)]; f = sum(c, Vector())/4; print('FOOT', n, [round(q, 2) for q in f], 'lowest', round(min(q.z for q in c), 3)); FEET.append((f.x, f.y, min(q.z for q in c)-.03, .85))
    statue_materials(); rockbase(); plinth(); moon(); chains(V); bolts(); rubble()
    mesh('Table', [(-60, -60, -2.72), (60, -60, -2.72), (60, 40, -2.72), (-60, 40, -2.72)], [(0, 1, 2, 3)], 'table', None, False, 2)
