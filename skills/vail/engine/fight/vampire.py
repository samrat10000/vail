# The vampire count, our own villain, second design. Runs inside upgrade.py (--extra). Textures come from vampire_paint.py.
# Any block GLB can be the input: only its joints are used, every mesh of it is thrown away first.
for o in meshes(): bpy.data.objects.remove(o)
q = random.Random(8); TEX = Path(opt('--extra')).resolve().parent/'tex'
def raw(name, par, v, f, mats, smooth=True, uv=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in v], [], f)
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('use_smooth', [smooth]*len(f)); L = me.uv_layers.new(name='UVMap')
    if uv is not None: ix = np.empty(len(me.loops), 'i4'); me.loops.foreach_get('vertex_index', ix); L.data.foreach_set('uv', np.asarray(uv, 'f4')[ix].ravel())
    o = bpy.data.objects.new(name, me); COL.objects.link(o); o.parent = J[par]; o['dress'] = 1; return o
def block(name, par, c, s, mat, w=.05, seg=5, keep=False, rot=None):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=s, verts=bm.verts); bmesh.ops.bevel(bm, geom=bm.edges[:]+bm.verts[:], offset=min(w, min(s)*.48), segments=seg, profile=.5, affect='EDGES', clamp_overlap=True)
    v = [p.co.copy() for p in bm.verts]; f = [[p.index for p in g.verts] for g in bm.faces]; bm.verts.index_update(); bm.free(); o = raw(name, par, v, f, [mat], True, [(p.x/s[0]+.5, p.z/s[2]+.5) for p in v]); o.location = c
    if rot: o.rotation_euler = [radians(a) for a in rot]
    n = o.modifiers.new('Normals', 'WEIGHTED_NORMAL'); n.keep_sharp = True
    if not keep or o.get('dress'): o['dress'] = 0 if keep else 1
    if keep: del o['dress']
    return o
def sheet(name, par, f, nu, nv, mat, th=.03, lining=None, rep=(1, 1)):
    v = [f(i/nu, j/nv) for j in range(nv+1) for i in range(nu+1)]; w = nu+1
    o = raw(name, par, v, [(j*w+i, j*w+i+1, (j+1)*w+i+1, (j+1)*w+i) for j in range(nv) for i in range(nu)], [mat]+([lining] if lining else []), True, [(i/nu*rep[0], j/nv*rep[1]) for j in range(nv+1) for i in range(nu+1)])
    if th: m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = th; m.offset = 0; m.material_offset = 1 if lining else 0
    return o
def tubes(name, par, paths, mat, n=6):
    V_, F_ = [], []
    for P in paths:
        k0 = len(V_); side = None
        for i, (p, r) in enumerate(P):
            d = (P[min(i+1, len(P)-1)][0]-P[max(i-1, 0)][0]).normalized(); side = (d.orthogonal() if side is None else side-d*side.dot(d)).normalized(); b = d.cross(side); V_ += [p+(side*cos(2*pi*j/n)+b*sin(2*pi*j/n))*r for j in range(n)]
        F_ += [(k0+i*n+j, k0+i*n+(j+1) % n, k0+(i+1)*n+(j+1) % n, k0+(i+1)*n+j) for i in range(len(P)-1) for j in range(n)]
    return raw(name, par, V_, F_, [mat])
def gem(name, par, c, r, mat, rim=None):
    """polished oval stone in a round setting"""
    v, f, n, m = [], [], 28, 8
    for j in range(m+1): a = pi/2*j/m; v += [Vector((c[0]+r[0]*cos(a)*cos(2*pi*i/n), c[1]-r[1]*sin(a), c[2]+r[2]*cos(a)*sin(2*pi*i/n))) for i in range(n)]
    raw(name, par, v, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(m) for i in range(n)], [mat])
    if rim: tubes(name+' rim', par, [[(Vector((c[0]+r[0]*1.06*cos(t), c[1]-.006, c[2]+r[2]*1.06*sin(t))), .020) for t in np.linspace(0, 2*pi, 41)]], rim, 8)
# ---- materials. 'print' tells upgrade.py that the surface is finished and must not be changed
def image(k, f, vec=None, data=False): n = k.n('TexImage', extension='REPEAT'); n.image = bpy.data.images.load(str(TEX/f)); n.image.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; k.l(vec or k.n('UVMap').outputs[0], n.inputs[0]); return n.outputs[0]
def face_print():
    k = N('Face print'); B = k.b.inputs; k.l(image(k, 'face.png'), B['Base Color']); k.l(image(k, 'face_glow.png'), B['Emission Color']); B['Emission Strength'].default_value = .55; B['Roughness'].default_value = .58; B['Specular IOR Level'].default_value = .22
    B['Subsurface Weight'].default_value = .18; B['Subsurface Radius'].default_value = (.10, .035, .02); B['Subsurface Scale'].default_value = .10; return k.m
def hair_print(name, tip, root):
    """long fibres run from root to tip, the root sits in shade"""
    k = N(name); B = k.b.inputs; uv = k.n('UVMap').outputs[0]; s = k.n('SeparateXYZ'); k.l(uv, s.inputs[0]); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (34, .9, 1); k.l(uv, mp.inputs[0]); fb = k.noise(1, 5, mp.outputs[0], .65); mp2 = k.n('Mapping'); mp2.inputs['Scale'].default_value = (7, .5, 1); k.l(uv, mp2.inputs[0]); wide = k.noise(1, 3, mp2.outputs[0], .5)
    c = k.mix(k.ramp(s.outputs[1], -.05, .62), root, tip); x = k.n('Mix', data_type='RGBA', blend_type='MULTIPLY'); x.inputs[0].default_value = 1; k.l(c, x.inputs[6]); k.l(k.mix(k.math('ADD', k.math('MULTIPLY', k.ramp(fb, .30, .65), .55), k.math('MULTIPLY', k.ramp(wide, .3, .7), .45)), (.34, .33, .40), (1.06,)*3), x.inputs[7]); k.l(x.outputs[2], B['Base Color'])
    B['Roughness'].default_value = .36; B['Specular IOR Level'].default_value = .55; B['Anisotropic'].default_value = .5; k.l(k.bump(fb, .30, .008), B['Normal']); return k.m
def cloth_print(name, c, f, c2, rep=1, metal=0, rough=.62, rough2=.34, sheen=.0, raised=.4):
    """satin with a pattern woven or stitched in"""
    k = N(name); B = k.b.inputs; mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (rep, rep, 1); k.l(k.n('UVMap').outputs[0], mp.inputs[0]); m = image(k, f, mp.outputs[0], True); w = k.noise(3, 6, rough=.6); dark = k.mix(k.ramp(w, .3, .7), tuple(v*.62 for v in c), c)
    k.l(k.mix(m, dark, c2), B['Base Color']); k.l(k.math('SUBTRACT', rough, k.math('MULTIPLY', m, rough-rough2)), B['Roughness']); k.l(k.math('MULTIPLY', m, metal), B['Metallic']); B['Sheen Weight'].default_value = sheen
    k.l(k.bump(m, raised, .012, k.bump(k.noise(60, 4, rough=.7), .18, .006)), B['Normal']); return k.m
def velvet(name, c, rim, rough=.85):
    """short deep pile: dark straight on, a soft bright edge where it turns away, with brushed patches"""
    k = N(name); B = k.b.inputs; br = k.ramp(k.noise(1.3, 6, rough=.6), .38, .62); k.l(k.mix(br, tuple(v*.55 for v in c), c), B['Base Color']); k.l(k.math('SUBTRACT', rough, k.math('MULTIPLY', br, .16)), B['Roughness']); B['Sheen Weight'].default_value = .55; B['Sheen Roughness'].default_value = .38; B['Sheen Tint'].default_value = (*rim, 1); B['Specular IOR Level'].default_value = .25
    k.l(k.bump(k.noise(2.2, 5, rough=.5), .22, .10, k.bump(k.noise(150, 3), .16, .003)), B['Normal']); return k.m
def silk_print(): k = N('Silk print'); B = k.b.inputs; k.l(k.mix(k.noise(2, 5), (.46, .44, .45), (.72, .70, .69)), B['Base Color']); B['Roughness'].default_value = .55; B['Sheen Weight'].default_value = .2; k.l(k.bump(k.noise(90, 3), .12, .004), B['Normal']); return k.m
face, hairm, streak = face_print(), hair_print('Hair print', (.74, .74, .80), (.10, .095, .13)), hair_print('Streak print', (.36, .006, .014), (.05, .002, .006))
black, wine, lace, trous, boot = velvet('Velvet black print', (.010, .009, .013), (.10, .10, .14)), velvet('Velvet red print', (.165, .004, .010), (.55, .06, .08), .6), silk_print(), velvet('Trouser print', (.014, .013, .016), (.07, .07, .09), .9), tint('Boot leather', (.012, .010, .011), .3)
silver, glove, skin = tint('Silver metal', (.62, .60, .58), .28, 1), tint('Glove leather', (.016, .013, .014), .4), tint('Neck skin', (.78, .70, .68), .5)
vest, trim, trimr = cloth_print('Vest print', (.075, .003, .008), 'damask.png', (.22, .012, .020), 1, 0, .55, .26), cloth_print('Trim print', (.012, .011, .014), 'trim.png', (.66, .63, .60), 1, 1, .7, .30, raised=.8), cloth_print('Trim red print', (.10, .003, .008), 'trim.png', (.66, .63, .60), 1, 1, .6, .30, raised=.8)
def ruby_(): m = tint('Ruby glow', (.42, .002, .008), .06); B = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED').inputs; B['Emission Color'].default_value = (1, .006, .012, 1); B['Emission Strength'].default_value = .30; B['Coat Weight'].default_value = 1; return m
ruby = ruby_()

# ---- head
def skull():
    """sculpted face on a block body: flat temples, high cheekbones, a jaw that runs to a narrow chin. Horizontal slices, then soft hills and hollows"""
    Zs = [-.06, -.035, .03, .12, .215, .30, .45, .55, .70, .90, 1.05, 1.14, 1.19, 1.205]; W_ = [.10, .170, .250, .368, .472, .505, .540, .548, .540, .530, .49, .39, .21, .01]
    F_ = [-.49, -.535, -.555, -.548, -.545, -.550, -.550, -.545, -.555, -.54, -.47, -.35, -.17, 0]; B_ = [-.36, -.27, -.12, .04, .20, .38, .52, .55, .57, .56, .48, .36, .18, .01]
    nz, na = 230, 260; z = np.interp(np.linspace(0, 1, nz)**1.0, [0, .06, .93, 1], [-.06, 0, 1.14, 1.205]); G = lambda a: np.convolve(np.pad(a, 4, 'edge'), np.array([1, 4, 8, 11, 12, 11, 8, 4, 1])/60, 'valid'); w, f, b = (G(np.interp(z, Zs, a)) for a in (W_, F_, B_))
    a = np.linspace(0, 2*pi, na, endpoint=False); n = 2.75; r = (np.abs(np.cos(a))**n+np.abs(np.sin(a))**n)**(-1/n); X = w[:, None]*(r*np.cos(a))[None]; Y = ((f+b)/2)[:, None]+((b-f)/2)[:, None]*(r*np.sin(a))[None]; ZZ = np.repeat(z[:, None], na, 1); fr = np.clip((.05-Y)/.35, 0, 1); ax = np.abs(X)
    g = lambda x0, sx, z0, sz, x=ax: np.exp(-((x-x0)/sx)**2-((ZZ-z0)/sz)**2); t_ = np.clip((.63-ZZ)/.26, 0, 1); nose = (.014+.078*t_**1.25)*np.exp(-(X/(.023+.021*t_**2))**2)*np.clip((ZZ-.335)/.035, 0, 1)*np.clip((.66-ZZ)/.06, 0, 1)+.013*g(.038, .018, .370, .018)
    d = -nose+.024*g(.225, .125, .545, .075)-.020*g(.20, .17, .665, .038)-.026*g(.385, .09, .425, .055)+.020*g(.335, .080, .262, .075)-.020*g(0, .10, .218, .035)-.014*g(0, .07, .180, .022)+.016*g(0, .10, .135, .022)-.034*g(0, .105, .045, .050)
    Y = Y+d*fr; X = X*(1+.030*np.exp(-((ZZ-.43)/.07)**2)-.035*np.exp(-((ZZ-.28)/.06)**2)*np.clip((.1-Y)/.4, 0, 1))
    v = np.stack([X, Y, ZZ], -1).reshape(-1, 3); fc = [(k*na+i, k*na+(i+1) % na, (k+1)*na+(i+1) % na, (k+1)*na+i) for k in range(nz-1) for i in range(na)]+[tuple(range(na))[::-1], tuple(range((nz-1)*na, nz*na))]
    uv = np.where((Y.ravel() < .12)[:, None], np.stack([X.ravel()/1.2+.5, (ZZ.ravel()+.06)/1.2], -1), np.array([[.01, .01]])); v[:, 0] *= .925; o = raw('Skull', 'Head', v, fc, [face], True, uv); del o['dress']; return o
skull()
v, f, n = [], [], 48                                                           # neck, with the two cords that meet at the collar bone
for k in range(13):
    z_ = .94+.50*k/12
    for i in range(n): a = 2*pi*i/n; r = .265+.045*(1-k/12)**2+.016*np.exp(-((abs(a-1.5*pi)-.55+.25*k/12)/.16)**2); v.append((r*cos(a), .03+r*.95*sin(a), z_))
raw('Neck', 'Torso', v, [(k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i) for k in range(12) for i in range(n)], [skin])
for s_ in (-1, 1):                                                             # long pointed ears
    v, f, n, m = [], [], 12, 12; T = [Vector((s_*(.470+.135*t), .07+.15*t, .49+.40*t-.10*t*t)) for t in np.linspace(0, 1, m+1)]
    for i, c in enumerate(T): w = .125*(1-(i/m)**1.5)+.002; v += [c+Vector((s_*.030*sin(a)*(1-i/m)-s_*.02*(cos(a)**2)*(1-i/m), .25*w*cos(a), w*cos(a)+.06*w*sin(a))) for a in np.linspace(0, 2*pi, n+1)[:-1]]
    raw('Ear', 'Head', v, [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(m) for j in range(n)], [skin]); gem('Ear gem', 'Head', (s_*.550, -.045, .385), (.030, .030, .040), ruby, silver)

# ---- hair: wide blades that grow from one whorl, lie on the skull and flip out at the tips
HC, HR = Vector((0, .02, .60)), Vector((.645, .735, .755)); AX = Vector((.10, .06, 1)).normalized()
def onhead(a, th, up=0.):
    """a: compass angle, 0 is the face. th: degrees from the whorl. Past the widest line the hair hangs straight down"""
    t = radians(min(th, 92)); e = Vector((sin(a), -cos(a), 0)); e = (e-AX*e.dot(AX)).normalized(); d = AX*cos(t)+e*sin(t); n = 2.45; r = (abs(d.x)**n+abs(d.y)**n+abs(d.z)**n)**(-1/n); p = HC+Vector((d.x*HR.x, d.y*HR.y, d.z*HR.z))*r*(1+up); nrm = Vector((d.x/HR.x, d.y/HR.y, d.z/HR.z)).normalized()
    if th > 92: p.z -= radians(th-92)*.75
    return p, nrm
def blade(a, th0, th1, w, up=.02, flip=.10, curl=0., roll=0., bend=0., mat=0, thick=.034, drop=0.):
    """one lock: lens-shaped, ridged, widest before the middle, needle tip"""
    ns, nc = 22, 11; P, Nn = [], []
    for i in range(ns+1):
        t = i/ns; aa = a+bend*t**1.6/max(.35, sin(radians(min(90, max(20, th0+(th1-th0)*t))))); p, nn = onhead(aa, th0+(th1-th0)*t, up*sin(pi*min(1, .25+t*.75))); k = max(0, (t-.52)/.48); sd = Vector((cos(aa), sin(aa), 0)); P.append(p+nn*flip*k**1.9+sd*curl*k**1.7+Vector((0, 0, flip*.35*k**3-drop*k*k))); Nn.append(nn)
    v, uvs, off = [], [], q.uniform(0, 40)
    for i in range(ns+1):
        t = i/ns; T = (P[min(ns, i+1)]-P[max(0, i-1)]).normalized(); n_ = (Nn[i]-T*Nn[i].dot(T)).normalized(); B_ = T.cross(n_); rr_ = roll*(.3+.7*t); n2 = n_*cos(rr_)+B_*sin(rr_); B2 = B_*cos(rr_)-n_*sin(rr_); W = w*(.34+.66*min(1, t/.34)**.8)*(1-max(0, (t-.30)/.70)**1.75)**.95+.0015; H = thick*min(1, W/w*1.3)
        for j in range(nc+1): s = 2*j/nc-1; gr = .16*sin(s*9+off)*(1-s*s); v.append(P[i]+B2*W*s+n2*(H*(1-abs(s)**1.6)*(1+gr)-W*.32*s*s)); uvs.append((off+(s+1)*w*2.2, t))
        for j in range(1, nc): s = 1-2*j/nc; v.append(P[i]+B2*W*s+n2*(-H*.30*(1-s*s)-W*.32*s*s)); uvs.append((off+(s+1)*w*2.2, t))
    m = 2*nc; LOCK[mat].append((v, uvs, [(i*m+j, (i+1)*m+j, (i+1)*m+(j+1) % m, i*m+(j+1) % m) for i in range(ns) for j in range(m)]+[tuple(range(ns*m, ns*m+m))]))
LOCK = {0: [], 1: []}; D = radians; jit = lambda s: q.uniform(-s, s)
for i in range(30): a = D(62+236*i/29)+jit(.05); blade(a, 48, q.uniform(112, 131), q.uniform(.105, .135), .0, q.uniform(.0, .05), jit(.06), jit(.22), jit(.05))                    # nape and sides, long and close
for i in range(25): a = D(48+264*i/24)+jit(.06); blade(a, 26, q.uniform(100, 118), q.uniform(.105, .140), .035, q.uniform(.10, .20), jit(.10), jit(.30), jit(.10))                # middle layer
for i in range(19): a = D(40+280*i/18)+jit(.08); blade(a, 8, q.uniform(72, 104), q.uniform(.100, .145), .08, q.uniform(.18, .36), jit(.20), jit(.36), jit(.24))                    # top layer, tips stand off
for i in range(15): a = D(52+256*i/14)+jit(.10); blade(a, 5, q.uniform(48, 80), q.uniform(.085, .120), .10, q.uniform(.24, .40), jit(.18), jit(.35), jit(.30))
for i in range(12): a = D(56+248*i/11)+jit(.08); blade(a, 30, q.uniform(96, 112), q.uniform(.070, .100), .09, q.uniform(.24, .36), jit(.18), jit(.4), jit(.12))     # flicks at the sides                       # crown spikes
for a, th1, w, bd, fl, cu in ((-60, 108, .105, -.10, .05, -.05), (-47, 104, .105, -.16, .06, -.07), (-35, 97, .115, -.20, .07, -.08), (-23, 87, .105, -.18, .06, -.07), (-12, 80, .095, -.16, .05, -.07), (-2, 92, .070, -.10, .05, -.07), (10, 80, .090, .12, .05, .06), (20, 84, .105, .20, .06, .08), (32, 95, .105, .22, .07, .08), (45, 104, .105, .16, .06, .07), (59, 110, .105, .10, .05, .05)): blade(D(a), 10, th1, w, .035, fl, cu, (.16 if a > 4 else -.16), bd)   # fringe, parted off the middle
for a, th1, w, bd, cu in ((-41, 96, .080, -.26, -.12), (-17, 80, .075, -.22, -.10), (-5, 74, .075, -.16, -.06), (6, 76, .075, .12, .07), (17, 78, .075, .24, .11), (-29, 86, .080, -.24, -.10), (27, 85, .080, .25, .11), (38, 94, .080, .28, .13)): blade(D(a), 6, th1, w, .075, .12, cu, (.25 if a > 4 else -.25), bd)   # second fringe layer
blade(D(4), 7, 62, .085, .045, .06, .03, .1, .04); blade(D(29), 8, 104, .058, .115, .07, .05, .2, .16, 1); blade(D(34), 8, 98, .040, .120, .10, .07, .25, .18, 1)                          # blood-red streak
blade(D(-28), 3, 46, .060, .12, .20, -.10, .1, -.3, thick=.018); blade(D(62), 3, 38, .044, .12, .30, .14, .1, .3, thick=.018)            # cowlick
for k, L in LOCK.items():
    V_, U_, F_ = [], [], []
    for v, u, f in L: n0 = len(V_); V_ += v; U_ += u; F_ += [tuple(i+n0 for i in g) for g in f]
    raw('Hair' if k == 0 else 'Hair streak', 'Head', V_, F_, [(hairm, streak)[k]], True, U_)
v, f, u, na, nt = [], [], [], 72, 26                                           # scalp under the blades, open over the face
for j in range(nt+1):
    for i in range(na): a = 2*pi*i/na; fr = max(0, cos(a)); p, _ = onhead(a, (104-54*fr**.45)*j/nt, -.045); v.append(p); u.append((i/na*12, .36))
raw('Scalp', 'Head', v, [(j*na+i, (j+1)*na+i, (j+1)*na+(i+1) % na, j*na+(i+1) % na) for j in range(nt) for i in range(na)], [hairm], True, u)

for o in [o for o in J['Head'].children if o.type == 'MESH']: o.data.transform(Matrix.Translation((0, 0, .17)))                        # room for the neck under the jaw

# ---- body
block('Chest', 'Torso', (0, 0, 0), (1.98, 1.0, 2.), black, .10, 6, True)
for s_, a in ((-1, 'Arm_L'), (1, 'Arm_R')):
    block('Sleeve', a, (0, 0, -.66), (.96, .98, 1.46), black, .10, 6, True); block('Glove', a, (0, 0, -1.62), (.90, .92, .62), glove, .12, 7)
def box_loop(hx, hy, n=9):
    """point on a rounded box outline, u in 0..1, starting in the middle of the back"""
    def f(u, g=0): t = 2*pi*u+pi/2; r = (abs(cos(t))**n+abs(sin(t))**n)**(-1/n); return (hx+g)*r*cos(t), (hy+g)*r*sin(t)
    return f
arm_, leg_ = box_loop(.48, .49), box_loop(.495, .50)
def wrap(name, par, f, z0, z1, g0, g1, mat, rep, th=.022, hem=None, n=120, nv=10, u0=0, u1=1, lining=None, cz=0):
    def s(u, v): u_ = u0+(u1-u0)*u; x, y = f(u_, g0+(g1-g0)*v); return (x, y, z0+(z1-z0)*v+(hem(u_)*v if hem else 0))
    return sheet(name, par, s, n, nv, mat, th, lining, (rep, 1))
for s_, a in ((-1, 'Arm_L'), (1, 'Arm_R')):
    wrap('Cuff', a, arm_, -1.40, -1.00, .030, .075, trim, 2, hem=lambda u: .06*abs(sin(2*pi*u))); wrap('Cuff lining', a, arm_, -1.42, -1.05, .022, .060, wine, 1)
    wrap('Frill', a, arm_, -1.38, -1.53, .012, .050, lace, 1, .012, hem=lambda u: -.016*abs(sin(52*pi*u)), n=420, nv=5)
    for k in range(3): gem('Cuff stud', a, (-.24+.24*k, -.555, -1.36), (.028, .022, .028), silver)
    block('Knuckle', a, (0, -.470, -1.62), (.74, .045, .085), silver, .020, 4); gem('Ring gem', a, (0, -.492, -1.62), (.050, .035, .040), ruby, silver)
    for k in range(4):                                                         # silver finger guards that end in claws
        x = -.285+.19*k; tubes('Claw', a, [[(Vector((x, -.470-.085*sin(pi*min(1, t*1.1))**.8+.02*t, -1.66-.44*t)), .052*(1-t**1.6)**.8+.0015) for t in np.linspace(0, 1, 16)]], silver, 10)
        tubes('Claw ring', a, [[(Vector((x+.056*cos(b), -.478-.052-.0*b+.056*sin(b), -1.76)), .011) for b in np.linspace(0, 2*pi, 17)]], boot, 6)
    u0, u1 = (-.115, .615) if s_ < 0 else (.385, 1.115)                              # short cape over the shoulder, pointed hem
    cap = lambda u, s_=s_: -.20*abs(cos(3*pi*(u-.25)*2))**2.2
    wrap('Mantle', a, arm_, .10, -.50, .018, .085, wine, 1, .022, hem=cap, u0=u0, u1=u1, n=130, nv=16, lining=black)
    wrap('Mantle trim', a, arm_, -.335, -.475, .082, .102, trim, 3.2, .010, hem=cap, u0=u0, u1=u1, n=130, nv=4)
    block('Shoulder lid', a, (s_*.02, 0, .085), (.99, 1.01, .05), black, .024, 4)
for s_, l in ((-1, 'Leg_L'), (1, 'Leg_R')):
    block('Trouser', l, (0, 0, -.56), (.95, .96, 1.14), trous, .08, 6, True); block('Boot', l, (0, 0, -1.45), (.93, .94, .96), boot, .13, 8, True)
    block('Toe', l, (0, -.045, -1.825), (.94, 1.00, .20), boot, .085, 8); block('Sole', l, (0, -.205, -1.965), (.95, .71, .07), glove, .025); block('Heel', l, (0, .335, -1.945), (.90, .27, .11), glove, .022)   # slim riding boot with a real heel
    wrap('Boot top', l, leg_, -1.14, -.94, .010, .022, trim, 2, hem=lambda u: .16*max(0, -sin(2*pi*u+pi/2))**6)
    boot_ = box_loop(.465, .47, 6); wrap('Strap', l, boot_, -1.665, -1.595, .012, .012, glove, 1, .022); gem('Strap stud', l, (s_*.16, -.492, -1.63), (.045, .026, .045), silver)
    tubes('Toe edge', l, [[(Vector((x, -.548+.03*abs(x/.43)**6, -1.765)), .009) for x in np.linspace(-.41, .41, 30)]], silver, 6)

# ---- front of the coat
def vestf(u, v): x = (u-.5)*.86; return (x, -.515-.028*cos(pi*(u-.5)), .80-1.72*v-.20*v**6*(1-abs(abs(2*u-1)-.5)*2))
sheet('Vest', 'Torso', vestf, 40, 60, vest, .03, None, (2.1, 4.4))
for s_ in (-1, 1):
    for k in range(5): gem('Vest button', 'Torso', (s_*(.115+.012*k*0), -.548, .12-.21*k), (.034, .026, .034), silver)
    def edge(v, g, s_=s_): z = .97-1.98*v; w = .20+.34*min(1, (v/.40))**.8 if v < .40 else .54-.13*min(1, (v-.40)/.25)**.7; return s_*(w+g), z
    def lap(u, v, s_=s_): vv = v*.56; x, z = edge(vv, 0); o = .40*(1-v)**.55*min(1, .55+v*2.2); notch = .07*max(0, 1-abs(v-.27)/.05)*u; return (x+s_*(o-notch)*u, -.552-.040*sin(pi*u)*(1-v*.6), z+.02*u)
    sheet('Lapel', 'Torso', lap, 22, 70, trimr, .032, None, (1, 1)); e = [(Vector(lap(1, v)), .012) for v in np.linspace(0, 1, 60)]; tubes('Lapel edge', 'Torso', [e], silver, 7)
    sheet('Front trim', 'Torso', lambda u, v, s_=s_: (edge(.50+.5*v, .01+.17*u)[0], -.532, edge(.50+.5*v, 0)[1]), 8, 30, trim, .022, None, (1, 1))
for o in [o for o in bpy.data.objects if o.name.startswith(('Lapel', 'Front trim')) and 'edge' not in o.name]:  # the strip pattern runs along the length
    for d in o.data.uv_layers[0].data: a_, b_ = d.uv; d.uv = (b_*(.95 if 'Lapel' in o.name else .8), a_)
def jab(k): return lambda u, v: ((u-.5)*(.16+.06*k+(.20+.02*k)*v**.7)+.012*sin(u*9+k*2)*v, -.575-.020*(3-k)-.050*(.25+.75*v)*(.5+.5*cos(2*pi*u*(4+k % 2)+k))-.05*sin(pi*u)*(1-v*.4), .95-.15*k-(.30+.03*k)*v-.05*v*(1-abs(2*u-1))-.010*cos(2*pi*u*(4+k % 2)+k)*v)
for k in range(4): sheet('Jabot', 'Torso', jab(k), 90, 16, lace, .014)
sheet('Stock', 'Torso', lambda u, v: ((.385-.065*v+.014*sin(v*19+1.2*sin(u*12)))*sin(2*pi*u), .02+(.385-.065*v+.014*sin(v*19+1.2*sin(u*12)))*cos(2*pi*u), .97+.19*v-.035*cos(2*pi*u+pi)*v), 90, 24, lace, .02); gem('Brooch', 'Torso', (0, -.700, .90), (.085, .060, .110), ruby, silver)
for s_ in (-1, 1): gem('Clasp', 'Torso', (s_*.70, -.600, .74), (.070, .050, .070), ruby, silver)
for k in range(2):
    L = []; n = 46+6*k; dr = .16+.15*k; pt = lambda t: Vector((-.70+1.40*t, -.615-.14*(1-(2*t-1)**2)**.5, .70-dr*(1-(2*t-1)**2)))
    for i in range(n): a_, b_ = pt(i/n), pt((i+1)/n); c = (a_+b_)/2; d = (b_-a_).normalized(); s1 = d.cross(Vector((0, 1, 0))).normalized(); s1 = s1 if i % 2 else d.cross(s1); L.append([(c+d*.027*cos(t)+s1*.015*sin(t), .0058) for t in np.linspace(0, 2*pi, 13)])
    tubes('Chain', 'Torso', L, silver, 5)
body = box_loop(.99, .50); wrap('Belt', 'Torso', body, -.80, -.93, .016, .016, boot, 1, .03); gem('Belt gem', 'Torso', (0, -.565, -.865), (.070, .045, .055), ruby, silver)

# ---- collar wings, coat skirt and cape
def wing(u, v):
    a = radians(-146+292*u); c = abs(2*u-1); h = .25+.31*max(0, 1-abs(c-.60)/.30)**1.25+.12*(1-c); f = v**1.2; return ((.82+.40*f)*sin(a), (.80+.26*f)*cos(a)*(1 if cos(a) > 0 else .80)-.10*f*c**3, .93+h*v-.06*c**4)
sheet('Collar', 'Torso', wing, 120, 18, wine, .04, black); tubes('Collar edge', 'Torso', [[(Vector(wing(u, 1)), .015) for u in np.linspace(0, 1, 121)]], silver, 8)
def skirt(s_): return lambda u, v: (s_*(.50+.56*min(1, u*1.35)+.20*v*(.4+u)+.05*sin(u*15)*v), (-.63+1.21*max(0, u*1.35-.35)/1.0)*(1+.20*v)-.06*v*(1-u), -.90-(1.42+.10*sin(u*pi)-.16*(1-u))*v)
for s_ in (-1, 1): sheet('Coat tail', 'Torso', skirt(s_), 44, 34, wine if s_ > 0 else black, .028, black if s_ > 0 else wine); tubes('Tail edge', 'Torso', [[(Vector(skirt(s_)(u, 1))+Vector((0, 0, 0)), .010) for u in np.linspace(0, 1, 60)]], silver, 6)
def cape(u, v): s = 2*u-1; fold = sin(s*20+.8*sin(s*4)); return (s*(1.28+1.02*v**.75)+.05*fold*v, .56+.36*v**.7*(1-.3*s*s)+.14*fold*v**.7-(.30*abs(s)**3)*(1-v), 1.02-.07*s*s-(3.78-.42*abs(sin(pi*3.5*(s+1)))**.8-.15*abs(s))*v)
sheet('Cape coat', 'Torso', cape, 180, 90, black, .028, wine); print('REPORT vampire: hair blades', sum(map(len, LOCK.values())))
bpy.context.view_layer.update()
