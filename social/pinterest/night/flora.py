"""flowers, grass, vines"""
def petalmesh(n, L, w, cup, notch=0., layers=1, tw=0.):
    v, f = [], []; q_ = rnd(n+int(L*100))
    for la in range(layers):
        for i in range(n):
            a = 2*pi*(i+.5*la)/n+q_.uniform(-.08, .08); l = L*(1-.22*la)*q_.uniform(.9, 1.08); c_ = cup+.45*la+q_.uniform(-.12, .12); b = len(v); m = 11
            for j in range(m+1):
                t = j/m; r = .10*L+l*t; h = c_*l*t*t*.8+.02*la; wd = w*(sin(pi*(.12+.85*t))**.7)*(1-.25*t*notch)
                for s in (-1, 0, 1): rr2 = r-(notch*.12*l if (j == m and s == 0) else 0); x, y = rr2, s*wd; v.append((x*cos(a+tw*t)-y*sin(a+tw*t), x*sin(a+tw*t)+y*cos(a+tw*t), h+abs(s)*wd*.28))
            f += [(b+j*3+s, b+j*3+s+1, b+(j+1)*3+s+1, b+(j+1)*3+s) for j in range(m) for s in (0, 1)]
    return v, f
def domemesh(r, h, n=14):
    v = [(cos(a)*r*k, sin(a)*r*k, z*h) for k, z in ((1, 0), (.95, .35), (.72, .72), (.38, .94)) for a in np.linspace(0, 2*pi, n, endpoint=False)]+[(0, 0, h)]; f = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(3) for i in range(n)]+[(3*n+i, 3*n+(i+1) % n, 4*n) for i in range(n)]; return v, f
def petal_mat(name, c, c2, sss=.0, back=.5):
    k = pbr(name, c, .55, 0, .3, sheen=.2); sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); r = k.math('SQRT', k.math('ADD', k.math('POWER', sp.outputs[0], 2.), k.math('POWER', sp.outputs[1], 2.))); col = k.mix(k.ramp(r, .04, .5), c2, c); oi = k.n('ObjectInfo'); h = k.n('HueSaturation'); k.l(k.ramp(oi.outputs['Random'], -1.2, 1.1), h.inputs['Value']); k.l(col, h.inputs['Color']); k.l(h.outputs[0], k.b.inputs['Base Color'])
    tr = k.n('BsdfTranslucent'); k.l(h.outputs[0], tr.inputs[0]); mx = k.n('MixShader'); mx.inputs[0].default_value = back; k.l(k.b.outputs[0], mx.inputs[1]); k.l(tr.outputs[0], mx.inputs[2]); k.l(mx.outputs[0], k.out.inputs[0]); return k
def leaf_mat(name, c, c2, back=.45):
    k = pbr(name, c, .5, 0, .35); g = k.n('NewGeometry'); col = k.mix(g.outputs['Random Per Island'], c, c2); k.l(col, k.b.inputs['Base Color']); tr = k.n('BsdfTranslucent'); k.l(col, tr.inputs[0]); mx = k.n('MixShader'); mx.inputs[0].default_value = back; k.l(k.b.outputs[0], mx.inputs[1]); k.l(tr.outputs[0], mx.inputs[2]); k.l(mx.outputs[0], k.out.inputs[0])
def bloom(name, parts):
    """one mesh from [(verts, faces, material)], reused by every copy"""
    v, f, mi, ms = [], [], [], []
    for vv, ff, mt in parts: b = len(v); v += [tuple(p) for p in vv]; f += [tuple(i+b for i in g) for g in ff]; mi += [len(ms)]*len(ff); ms.append(mt)
    m = bpy.data.meshes.new(name); m.from_pydata(v, [], f)
    for mt in ms: m.materials.append(M[mt])
    m.polygons.foreach_set('material_index', mi); m.polygons.foreach_set('use_smooth', [True]*len(f)); m.update(); return m
def put(me, p, nrm, size, spin=0.):
    o = bpy.data.objects.new(me.name, me); COL.objects.link(o); o.location = V(p); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = V(nrm).to_track_quat('Z', 'Y')@Quaternion((0, 0, 1), spin); o.scale = (size,)*3; return o
def grass(name, pts, h, w, mat, seed=1, wind=(.25, 0), n=6):
    """curved blades as one mesh; pts (k,3)"""
    g = np.random.default_rng(seed); k = len(pts); t = np.linspace(0, 1, n+1); az = g.uniform(0, 2*pi, k); H_ = h*g.uniform(.55, 1.2, k); le = g.uniform(.10, .55, k)*H_; W_ = w*g.uniform(.6, 1.3, k); d = np.stack([np.cos(az)*le+wind[0]*H_, np.sin(az)*le+wind[1]*H_], 1); sd2 = np.stack([-np.sin(az), np.cos(az)], 1); v = np.empty((k, n+1, 2, 3), 'f4')
    for j, tt in enumerate(t):
        c = np.column_stack([pts[:, 0]+d[:, 0]*tt**1.8, pts[:, 1]+d[:, 1]*tt**1.8, pts[:, 2]+H_*(tt-.12*tt**3)]); ww = (W_*(1-tt**2.2)+.0008)[:, None]; v[:, j, 0] = c+np.column_stack([sd2*ww, 0*ww]); v[:, j, 1] = c-np.column_stack([sd2*ww, 0*ww])
    q0 = np.array([(2*j, 2*j+1, 2*j+3, 2*j+2) for j in range(n)]); return mesh(name, v.reshape(-1, 3), (q0[None]+(np.arange(k)*2*(n+1))[:, None, None]).reshape(-1, 4), mat)
LEAF = ([(0, 0, 0), (-.28, .35, .06), (0, .38, 0), (.28, .35, .06), (-.24, .70, .02), (0, .72, -.03), (.24, .70, .02), (0, 1.1, -.12)], [(0, 2, 1), (0, 3, 2), (1, 2, 5), (1, 5, 4), (2, 3, 6), (2, 6, 5), (4, 5, 7), (5, 6, 7)])
