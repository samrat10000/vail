"""DROP 01: Veil in our own clothes. Pink raw-seam hoodie, black-wash wide pants, moon-rock sneakers laced with chain.
Veil.glb is not edited: his grey hood and scarf are only switched off, every new piece is a separate object on his joints."""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1]); SOC = R_.parent; VIEW = os.environ.get('VIEW', 'full')
# ---- 1. Veil with his film materials, in his own namespace
FIG = SOC/'figure/scene.py'; _av = list(sys.argv); sys.argv[-1] = '38'; sys.path.insert(0, str(FIG.parent)); F = dict(__name__='fig', __file__=str(FIG)); exec(compile(FIG.read_text(encoding='utf8').split('\nbpy.context.preferences.edit.keyframe')[0], 'figure', 'exec'), F); F['statue_materials'](); sys.argv = _av
_s = (SOC/'sit/scene.py').read_text(encoding='utf8'); exec(compile(_s[_s.index('def flexmap('):_s.index('def boot(')], 'sit', 'exec'), F)
# ---- 2. the poster kit, on the same scene
_k = (R_/'kit.py').read_text(encoding='utf8').replace('bpy.ops.wm.read_factory_settings(use_empty=True); S = ', 'S = '); exec(compile(_k, 'kit', 'exec'))
for f_ in ('folk.py', 'gothkit.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
_t = (R_/'threeam.py').read_text(encoding='utf8'); exec(_t[_t.index('def knit('):_t.index('\nskinmat(')])
from mathutils.bvhtree import BVHTree
q = rnd(5); g = np.random.default_rng(12)
# ---- materials
def wash(name, mid, hi, lo, amt=.75):
    """pigment-washed fleece: pale on raised folds and edges, deep dye left in the creases"""
    k = pbr(name, mid, .92, 0, .2, sheen=.45); B = k.b.inputs; a = k.noise(1.3, 8, rough=.66); f = k.noise(9, 7, rough=.72); c = k.mix(k.ramp(a, .34, .68), mid, tuple(x*.80+y*.20 for x, y in zip(mid, hi))); c = k.mix(k.math('MULTIPLY', k.ramp(f, .50, .72), .30), c, hi)
    c = k.mix(k.math('MULTIPLY', k.math('MULTIPLY', k.edge(.055), k.ramp(f, .30, .58)), amt), c, hi); c = k.mix(k.math('MULTIPLY', cavity(k, .13, .40, .95), .85), c, lo); sp = k.noise(130, 3, rough=.8); c = k.mix(k.math('MULTIPLY', k.ramp(sp, .56, .72), .22), c, hi); k.l(c, B['Base Color'])
    w = k.n('TexWave', wave_type='BANDS', bands_direction='DIAGONAL'); w.inputs['Scale'].default_value = 46; w.inputs['Distortion'].default_value = 1.2; k.l(k.coord(), w.inputs['Vector']); k.l(k.bump(w.outputs['Fac'], .22, .006, k.bump(sp, .30, .006, k.bump(k.noise(6, 6), .22, .03))), B['Normal']); return k
silver(); wash('pink', (.80, .075, .285), (.96, .40, .58), (.30, .008, .075)); wash('pinkin', (.50, .025, .14), (.75, .15, .34), (.14, .003, .03)); wash('black', (.030, .029, .033), (.20, .195, .21), (.004, .004, .005), .85); pbr('raw', (.95, .52, .66), .95, 0, .1, sheen=.5); pbr('seam', (.22, .006, .06), .8); pbr('mark', (.94, .92, .90), .6)
k = cloth('rib', (.72, .055, .235), (.42, .015, .10), weave=20, r=.92, sheen=.4)
hide_('bone', (.60, .57, .53)); wash('suede', (.80, .075, .285), (.95, .34, .52), (.30, .008, .07), .5); pbr('rubberp', (.86, .07, .27), .42, 0, .5, coat=.15); pbr('gloss', (.010, .009, .011), .10, coat=1.); pbr('lens', (.012, .008, .016), .03, 0, .9, coat=1.); pbr('lining', (.62, .05, .19), .95, sheen=.6)
k = pbr('moon', (.6, .6, .58), .93, 0, .2); a_, b_ = k.noise(1.6, 10, rough=.66), k.noise(9, 9, rough=.72); c = k.mix(k.ramp(a_, .34, .66), (.36, .355, .35), (.62, .61, .59)); c = k.mix(k.math('MULTIPLY', k.ramp(b_, .52, .70), .5), c, (.82, .81, .78)); c = k.mix(k.math('MULTIPLY', cavity(k, .12), .60), c, (.16, .158, .16)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(b_, .8, .035, k.bump(k.noise(38, 6, rough=.75), .5, .008)), k.b.inputs['Normal'])
# ---- Veil
OFF = ('Storm hood', 'French seam', 'Hood gusset', 'Lining', 'Rear pleat', 'Embroidery', 'Bias wrap', 'Long drape', 'Tassel', 'Welt'); _merge = F['merge']; HID = []
def merge2(objs):
    for o in objs:
        p = o.parent.name if o.parent else ''
        if o.name.startswith(OFF) or p in ('Scarf', 'Torso', 'Leg_L', 'Leg_R', 'Heart') or o.name.startswith('Gathered silk') or (p == 'Head' and o.name.startswith(('Cord', 'Topstitch'))): HID.append(o)
    _merge([o for o in objs if o not in HID])
F['merge'] = merge2
F['SHOTS'][38] = dict(name='drop', cam=dict(pos=(0, 25, 4), pitch=0, yaw=0, roll=0, fov=17), yaw=0, z=.66, wind=.05, core=0, pose=dict(L=(4, 9), R=(-3, 10), legs=(5, 5), head=2, lean=0, twist=(0, 0, 0)), res=(1440, 2160), T=17.6, moon=(24, 28, 5), power=(), rise=0)
cfg = dict(F['SHOTS'][38], n=38, s=0, T=17.6); VV = F['Veil'](cfg); J = VV.J; VV.update(cfg); VV.flutter(cfg)
for o in HID+[c_[0] for c_ in VV.cloth]: o.hide_render = True
VV.star.hide_render = True; OLD = set(bpy.data.objects); HEADX = float(os.environ.get('HEADX', 6)); BIG = npa([1.10, 1.12, 1.12]); LX = float(os.environ.get('LX', 1.45)); T, H_ = J['Torso'], J['Head']
# ---- tools: draw on a sculpted surface
def tree(o): m = o.data; return BVHTree.FromPolygons([v.co for v in m.vertices], [tuple(p.vertices) for p in m.polygons])
def cast(t, O, d, lift=.0):
    """points where rays meet the cloth, and the normals there"""
    P, N_ = [], []
    for i, a in enumerate(O):
        dd = V([float(x) for x in (d[i] if hasattr(d[0], '__len__') else d)]).normalized(); h = t.ray_cast(V([float(x) for x in a]), dd)
        if h[0] is None: continue
        n = h[1] if h[1].dot(dd) < 0 else -h[1]; P.append(np.array(h[0]+n*lift)); N_.append(np.array(n))
    return npa(P, 'f8'), npa(N_, 'f8')
def smooth_(P, k=5):
    if len(P) < 3*k: return P
    Q = np.pad(P, ((k, k), (0, 0)), 'edge'); return np.stack([np.convolve(Q[:, i], np.ones(2*k+1)/(2*k+1), 'valid') for i in range(3)], 1)
def rawseam(t, O, d, par, mat='pink', w=.030, fr=.075, twin=.055, fray_='raw', lab=''):
    """outside seam: curled raw edge, loose threads and twin-needle stitching beside it"""
    P, N_ = cast(t, O, d); P = smooth_(P); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = max(12, int(s[-1]/.016)); u = np.linspace(0, s[-1], n); P = np.stack([np.interp(u, s, P[:, i]) for i in range(3)], 1); N_ = np.stack([np.interp(u, s, N_[:, i]) for i in range(3)], 1); N_ = smooth_(N_); N_ /= np.linalg.norm(N_, axis=1)[:, None]; T_ = np.gradient(P, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]+1e-9; X = np.cross(N_, T_); f1 = fnoise(np.stack([u, u*0, u*0+3], 1).astype('f4'), 5., 3, 3)[:, None]; f2 = fnoise(np.stack([u, u*0, u*0+9], 1).astype('f4'), 13., 5, 2)[:, None]
    a = P-N_*.012; b = P+N_*(w*(.9+.5*f1))+X*(.018*f2); e = P+N_*(w*(1.25+.9*f1))+X*(w*(.9+.8*f2+.6*f1)); th = N_*.0; v = np.stack([a-X*.010, b-X*.009, e-X*.004+N_*.008, e, b+X*.009, a+X*.016], 1).reshape(-1, 3); m = 6; mesh('RawEdge', v, npa([(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(n-1) for j in range(m-1)]), mat, par).modifiers.new('s', 'SOLIDIFY').thickness = .006
    it = []
    for i in g.integers(0, n, int(s[-1]*70)):
        L_ = fr*g.uniform(.25, 1.1); p = e[i]-X[i]*.006; dr = X[i]*1.+N_[i]*g.uniform(-.1, .8)+T_[i]*g.normal(0, .7); pts = [p]
        for _ in range(4): dr = dr/np.linalg.norm(dr)+g.normal(0, .32, 3)+npa([0, 0, -.12]); pts.append(pts[-1]+dr/np.linalg.norm(dr)*L_/4)
        it.append((pts, [.0030, .0028, .0024, .0018, .0008]))
    tubes('Fray', it, fray_, par, 4); return P, N_, X
def twin(P, N_, X, par, offs=(-.045, -.080), mat='seam', step=.040, r=.0058):
    for o_ in offs: stitch(P+X*o_+N_*.004, mat, par, step, r)
def groove(t, O, d, par, mat='seam', r=.010, lift=.0):
    P, N_ = cast(t, O, d, lift); tubes('Groove', [(smooth_(P, 3), r)], mat, par, 6); return P, N_
sst = lambda x, a, b: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
# ---- hoodie body
UX, UB = .84, .02                                                              # the U of the cowl panel
zU = lambda x: UB+.86*(1-np.sqrt(np.clip(1-(x/UX)**2, 0, 1)))
PK = lambda x, z: np.minimum(np.minimum(sst(z, -1.27, -1.22), 1-sst(z, -.55+.05*np.cos(x*3), -.51+.05*np.cos(x*3))), 1-sst(np.abs(x)-(.70+.30*np.clip((-.58-z)/.42, 0, 1)), -.02, .03))
def body(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]; bal = .15*np.exp(-((z+1.12)/.30)**2)+.05*np.exp(-((z+.45)/.4)**2)
    d = box(p, (0, -.05, -.26), (1.24, .90, 1.24), .34)-.08*sst(-z, -.6, .6)-bal; d = np.maximum(d, -(z+1.47)); d = d+.045*np.sin(np.arctan2(y, x)*26+3*np.sin(x*3+y*2))*np.exp(-((z+1.42)/.17)**2); keep = 1-.8*np.exp(-((x/.50)**2+((z+.25)/.20)**2))*(y < 0); d = d+folds(p, .150, 11, .95, .55)*keep*(.55+.8*sst(-z, .1, 1.1))+folds(p, .050, 77, 2.2, -.6)*keep*sst(-z, .0, .7)
    cw = box(p, (0, .02, .92), (1.12, .94, .38), .34); cw = su(cw, ell(p, (0, -.62, .56), (.82, .46, .52)), .16); cw = cw+.050*np.sin((z-.42*np.abs(x)**1.6)*13+1.3*np.sin(x*2.2))*sst(z, .35, .75)*(y < .2); d = su(d, cw, .12); front = (y < -.1)
    d = d-.030*sst(z-zU(x), -.012, .020)*(np.abs(x) < UX)*front-.050*PK(x, z)*front
    return sd(np.maximum(d, -box(p, (0, -.10, 1.42), (.90, .86, .46), .22)), ell(p, (0, -1.0, 1.16), (.74, .62, .36)), .08)
HB_ = sculpt('Hoodie', body, (-1.75, -1.65, -1.65), (1.75, 1.35, 1.4), .0165, 'pink', T); tb = tree(HB_)
def ribs(z0, z1, hx, hy, n, par, sw=.0):
    """knitted rib band: real raised cords"""
    t = np.linspace(0, 1, n*10+1)[:-1]; x, y = rrect(t, hx, hy, 6.); w = np.abs(np.sin(t*n*pi)); nn = np.stack([np.abs(x/hx)**5*np.sign(x), np.abs(y/hy)**5*np.sign(y)], 1); nn /= np.linalg.norm(nn, axis=1)[:, None]; v = []; Zs = np.linspace(z0, z1, 15)
    for z in list(Zs)+[z1, z1]: 
        s = (z-z0)/(z1-z0); pf = .030*sin(pi*min(1, s))**.5+sw*(1-s); o_ = pf+.026*w; o_ = o_ if len(v) < 15 else o_-.05*(len(v)-14); v.append(np.stack([x+nn[:, 0]*o_, y+nn[:, 1]*o_, np.full(len(t), z)], 1))
    m = len(t); return mesh('Rib', np.vstack(v), npa([(j*m+i, j*m+(i+1) % m, (j+1)*m+(i+1) % m, (j+1)*m+i) for j in range(len(v)-1) for i in range(m)]), 'rib', par)
ribs(-1.32, -1.70, 1.23, 1.02, 140, T, .05)
fr = (0, 1, 0); th = np.linspace(0, pi, 90); U_ = [(-UX*cos(a), -3, UB+.86*(1-sin(a))) for a in th]
P, N_ = cast(tb, U_, fr); P = smooth_(P); X_ = np.cross(N_, np.gradient(P, axis=0)); X_ /= np.linalg.norm(X_, axis=1)[:, None]+1e-9; [tubes('Welt', [(P+X_*o_+N_*.004, .0135)], 'seam', T, 7) for o_ in (0, .050)]; stitch(P+X_*.025+N_*.012, 'raw', T, .042, .0055)
topz = lambda x: -.53+.05*cos(x*3); P, N_, X_ = rawseam(tb, [(x, -3, topz(x)) for x in np.linspace(-.72, .72, 130)], fr, T); twin(P, N_, X_, T, (-.05, -.085))
P, N_, X_ = rawseam(tb, [(x, -3, -1.255+.012*sin(x*5)) for x in np.linspace(-1.04, 1.04, 160)], fr, T); twin(P, N_, X_, T, (-.05,))
for s in (-1, 1):
    ln = [(s*(.70+.30*min(1, max(0, (-.58-z)/.42))+.005), -3, z) for z in np.linspace(-.56, -1.23, 70)]; groove(tb, ln, fr, T, r=.016); P, N_ = cast(tb, [(x-s*.055, y, z) for x, y, z in ln], fr, .004); stitch(smooth_(P, 3), 'seam', T, .040, .0058)
    P, N_, X_ = rawseam(tb, [(s*(.88+.38*t), -3, .74-.80*t-.14*t*t) for t in np.linspace(0, 1, 70)], fr, T); twin(P, N_, X_, T, (.05,) if s > 0 else (-.05,))      # raglan
def ontext(txt, size, x, z, t, par, mat, font, sp=1., lift=.004, th=.010, roll=0):
    o = text(txt, size, mat, (0, 0, 0), font=font, spacing=sp); o.data.align_y = 'CENTER'; o.data.resolution_u = 6; bpy.context.view_layer.update(); m = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); import bmesh; bm = bmesh.new(); bm.from_mesh(m); bmesh.ops.triangulate(bm, faces=bm.faces)
    for _ in range(3): bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if e.calc_length() > .035], cuts=1); bmesh.ops.triangulate(bm, faces=bm.faces)
    for v in bm.verts:
        a, b = v.co.x*cos(D(roll))-v.co.y*sin(D(roll)), v.co.x*sin(D(roll))+v.co.y*cos(D(roll)); h = t.ray_cast(V((a+x, -3, b+z)), V((0, 1, 0))); v.co = V((a+x, (h[0].y if h[0] else -.7)-lift, b+z))
    bm.to_mesh(m); bm.free(); m.materials.clear(); o = link('Print', m, mat, par); o.modifiers.new('s', 'SOLIDIFY').thickness = th; return o
ontext('VEIL', .47, 0, -.235, tb, T, 'mark', 'impact.ttf', 1.12)
# ---- sleeves: cut far too long, stacked in folds and hanging past the fingertips, so the hands are swallowed
for i, a in enumerate(('Arm_L', 'Arm_R')):
    s = -1 if i == 0 else 1; A_ = J[a]; kids = [o for o in OLD if o.type == 'MESH' and o.parent == A_ and not o.hide_render and len(o.data.vertices)]; zb = min(v.co.z for o in kids for v in o.data.vertices if abs(v.co.x) < .7 and abs(v.co.y) < .7)
    hb = -1.98; print('AT hand', a, round(zb, 2), [(o.name, round(min(v.co.z for v in o.data.vertices), 2)) for o in kids][:6]); E0 = -hb+.14
    for o in kids: o.hide_render = True
    def sleeve(p, sd_=20+7*i):
        x, y, z = p[..., 0], p[..., 1], p[..., 2]; w = .650+.10*sst(-z, .2, 1.0)+.170*np.exp(-((z+E0-.62)/.34)**2); r = (np.abs(x)**4+np.abs(y)**4)**.25; d = np.maximum(r-w, np.maximum(z-.16, -z-E0+.22)); d = np.maximum(d, box(p, (0, 0, -E0/2+.10), (1.1, 1.1, E0/2+.10), .26))
        st = (z+.16*np.sin(np.arctan2(y, x)*1.0+1.1+i*2)+.07*np.sin(np.arctan2(y, x)*3+i))*2*pi/.30; d = d-.062*(np.abs(np.sin(st/2))**.7-.55)*sst(-z, .75, 1.15)*(1-sst(-z, E0-.42, E0-.26))         # stacking
        d = d+.040*np.sin(np.arctan2(y, x)*20+2*np.sin(x*4))*np.exp(-((z+E0-.26)/.14)**2); d = d+folds(p, .150, sd_, 1.1, .35*(-1)**i)*(.45+.6*sst(-z, .2, .85))+folds(p, .050, sd_+40, 2.3, -.5); return np.maximum(d, -np.maximum(r-.58, z+E0-.62))
    o = sculpt('Sleeve', sleeve, (-1.2, -1.2, -E0-.1), (1.2, 1.2, .34), .0165, 'pink', A_); t = tree(o); ribs(-E0+.36, -E0, .640, .650, 66, A_, .06); pbr('shadow', (.006, .004, .006), 1., 0, 0); rbox('Dark', (.622, .632, .04), 'shadow', A_, (0, 0, -E0+.17), .03)
    ringo = lambda z, n=150: ([(2*cos(u), 2*sin(u), z) for u in np.linspace(0, 2*pi, n)], [(-cos(u), -sin(u), 0) for u in np.linspace(0, 2*pi, n)])
    O, dd = ringo(-.26); P, N_, X_ = rawseam(t, O, dd, A_); twin(P, N_, X_, A_, (.045, .08))
    for x in (-.24, .28): P, N_ = cast(t, [(x+.03*sin(z*6), -2, z) for z in np.linspace(-.30, -E0+.34, 90)], fr, .003); [tubes('Welt', [(smooth_(P, 3)+npa([dx, 0, 0]), .011)], 'seam', A_, 6) for dx in (0, .045)]
# ---- hood up, over his own hair
def hoodf(p, inner=0):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]; pk = np.stack([x, y+.16*sst(z, .75, 1.6)*(1-sst(y, -.3, .5)), z-.36*np.clip(1-np.abs(x)/.95, 0, 1)*sst(z, .5, 1.5)], -1); d = box(pk, (0, .20, .70), (1.16, 1.08, 1.17), .54); face = np.maximum(np.maximum(np.abs(x)-(.70-.18*sst(z, .7, 1.4)), z-1.36+.62*np.abs(x)**1.2), y-.30); hol = box(p, (0, .14, .62), (.93, .84, .96), .36); d = np.maximum(d, -np.minimum(hol, 9)); d = np.maximum(d, -su(face, hol, .02)); return d+folds(p, .075, 41, 1.1, .4)*sst(y, -.75, .1)
o = sculpt('Hood', hoodf, (-1.45, -1.2, -.6), (1.45, 1.6, 2.5), .0155, 'pink', H_); th_ = tree(o)
def rimpt(x, z): return (x, -3, z)
side = [(.70-.18*sst(z, .7, 1.4)+.075, z) for z in np.linspace(-.05, 1.05, 44)]; arch = [(x, 1.44-.62*abs(x)**1.2) for x in np.linspace(-.64, .64, 70)]
P, N_ = cast(th_, [rimpt(x, z) for x, z in [(-x, z) for x, z in side]+arch+side[::-1]], fr, .004); tubes('HoodWelt', [(smooth_(P, 4), .0125)], 'seam', H_, 7); stitch(smooth_(P, 4)*npa([1.035, 1, 1.03]), 'raw', H_, .042, .0056)
P, N_, X_ = rawseam(th_, [(0, .1-3*cos(a), .7+3*sin(a)) for a in np.linspace(.28, 2.6, 130)], [(0, cos(a), -sin(a)) for a in np.linspace(.28, 2.6, 130)], H_); twin(P, N_, X_, H_, (-.05, .05))
def liner(p): d = box(p, (0, .14, .62), (.945, .855, .975), .37); return np.maximum(np.maximum(d, -box(p, (0, .14, .62), (.90, .81, .93), .34)), -(p[..., 1]+.30))
sculpt('Hoodliner', liner, (-1.05, -.4, -.5), (1.05, 1.1, 1.7), .022, 'black', H_)      # black inside, so his face sits in shadow
# ---- no glasses and no added face: his own shipped hair hangs over his eyes, as in the sitting picture
# ---- wide black-wash pants
for i, a in enumerate(('Leg_L', 'Leg_R')):
    s = -1 if i == 0 else 1; L_ = J[a]
    def pant(p, sd_=61+9*i):
        x, y, z = p[..., 0], p[..., 1], p[..., 2]; t_ = np.clip(-z/1.75, 0, 1); w = .535+.255*t_**1.5; r = (np.abs(x-s*.06*t_)**6+np.abs(y)**6)**(1/6); d = np.maximum(r-w, np.maximum(z-.10, -z-1.70-.05*np.cos(y*3))); d = d+folds(p, .095, sd_, 1.25, .7*(-1)**i)*(.4+.9*sst(-z, .7, 1.6)); return np.maximum(d, -np.maximum(r-w+.10, z+1.0))
    o = sculpt('Pant', pant, (-1.02, -1.0, -1.9), (1.02, 1.0, .16), .0155, 'black', L_); t = tree(o)
    P, N_, X_ = rawseam(t, [(s*.30, -2, z) for z in np.linspace(-.10, -1.70, 140)], fr, L_, 'black'); twin(P, N_, X_, L_, (-.05, .06), 'pinkin')
    P, N_, X_ = rawseam(t, [(x, -2, -.92+.10*x*s) for x in np.linspace(-.56, .29, 70)][::1], fr, L_, 'black'); twin(P, N_, X_, L_, (-.05,), 'pinkin')
    O, dd = ([(2*cos(u), 2*sin(u), -1.64) for u in np.linspace(0, 2*pi, 160)], [(-cos(u), -sin(u), 0) for u in np.linspace(0, 2*pi, 160)]); P, N_ = cast(t, O, dd, .004); stitch(smooth_(P), 'pinkin', L_, .045, .006)
    P, N_ = cast(t, O, dd, -.02); it = []
    for j in g.integers(0, len(P), 900): p0 = npa([P[j][0], P[j][1], -1.70-.05*cos(P[j][1]*3)+.02])+g.normal(0, .008, 3); it.append(([p0, p0+npa([g.normal(0, .02), g.normal(0, .02), -.04]), p0+npa([g.normal(0, .035), g.normal(0, .035), -g.uniform(.05, .11)])], [.0034, .0028, .001]))
    tubes('HemFray', it, 'raw', L_, 4)
    if s > 0: ontext('VEIL', .16, .02, -.60, t, L_, 'mark', 'impact.ttf', 1.12) if 0 else None
# ---- moon sneakers
CR = []
for r_, n_ in ((.150, 9), (.105, 14), (.065, 26), (.038, 40)):                     # big craters first, small ones fill the gaps
    for _ in range(n_*30):
        a = g.uniform(0, 2*pi); z = g.uniform(-2.50, -2.13); k_ = 1/((abs(cos(a))/.72)**3.2+(abs(sin(a))/1.08)**3.2)**(1/3.2); x, y = cos(a)*k_, sin(a)*k_-.27
        if all((x-b[0])**2+(y-b[1])**2+(z-b[2])**2 > ((r_+b[3])*1.12)**2 for b in CR): CR.append((x, y, z, r_*g.uniform(.85, 1.1))); n_ -= 1
        if not n_: break
def shoe(L_, i):
    s = -1 if i == 0 else 1; cx = s*.05; e = empty('Shoe', (cx, 0, 0), (0, 0, s*5), L_)
    oval = lambda p, w, l0, l1, n=3.2: ((np.abs(p[..., 0])/w)**n+(np.abs(p[..., 1]-(l0+l1)/2)/((l1-l0)/2))**n)**(1/n)
    def slabf(p, w, l0, l1, z0, z1, r=.06): dd_ = (oval(p, w, l0, l1)-1)*w*.92; dz = np.abs(p[..., 2]-(z0+z1)/2)-(z1-z0)/2; a, b = dd_+r, dz+r; return np.sqrt(np.maximum(a, 0)**2+np.maximum(b, 0)**2)+np.minimum(np.maximum(a, b), 0)-r
    cr = []
    for x, y, z, r in CR:                                                      # push each crater to the side wall
        cr.append((x*s, y, z, r))
    def sole(p):
        bulge = .035*np.sin((p[..., 2]+2.56)/.52*pi); d = slabf(p, .70, -1.33, .79, -2.58, -2.05, .11)-bulge; d = d+fnoise(p, 2.6, 3, 4)*.030
        for x, y, z, r in cr:
            D_ = np.sqrt((p[..., 0]-x)**2+(p[..., 1]-y)**2+(p[..., 2]-z)**2); d = d-.32*r*np.exp(-((D_-r)/(.26*r))**2)*.55; d = sd(d, D_*1.0-r*.80, .03)
        return d
    sculpt('MoonSole', sole, (-.92, -1.55, -2.72), (.92, 1.0, -1.92), .0135, 'moon', e)
    sculpt('Foxing', lambda p: slabf(p, .665, -1.27, .74, -2.10, -1.985, .035), (-.8, -1.4, -2.2), (.8, .9, -1.9), .012, 'rubberp', e); sculpt('Outsole', lambda p: np.maximum(slabf(p, .68, -1.30, .77, -2.70, -2.53, .04), -np.maximum(np.abs((p[..., 1]*4.0+np.abs(p[..., 0])*1.6) % 1-.5)-.17, p[..., 2]+2.625)), (-.8, -1.45, -2.78), (.8, .95, -2.45), .012, 'rubberp', e)
    # upper: rounded toe, high collar, tongue
    def upper(p, g_=0.):
        z = p[..., 2]; toe = ell(p, (0, -.62, -2.02), (.615+g_, .66+g_, .50+g_)); mid = box(p, (0, -.05, -1.86), (.57+g_, .66+g_, .36+g_), .22); neck = box(p, (0, .16, -1.58), (.52+g_, .50+g_, .40+g_), .20); d = su(su(toe, mid, .20), neck, .16); return np.maximum(d, -(z+2.03))
    def main(p): return np.maximum(upper(p), -box(p, (0, .16, -1.2), (.45, .43, .40), .12))
    up = sculpt('Upper', main, (-.75, -1.4, -2.1), (.75, .85, -1.1), .0125, 'bone', e); tu = tree(up)
    cut = lambda f, gr: (lambda p: np.maximum(upper(p, gr), f(p)))
    sculpt('ToeCap', cut(lambda p: np.maximum(p[..., 1]+.98-.5*p[..., 0]**2, -upper(p, -.02)), .028), (-.75, -1.45, -2.1), (.75, -.4, -1.3), .0115, 'suede', e)
    sculpt('Heel', cut(lambda p: np.maximum(-(p[..., 1]-.36-.20*np.clip(-1.62-p[..., 2], 0, 1)), np.maximum(p[..., 2]+1.40, -upper(p, -.02))), .028), (-.75, .0, -2.1), (.75, .95, -1.2), .0115, 'suede', e)
    for sx in (-1, 1): sculpt('Eyestay', cut(lambda p: np.maximum(np.maximum(np.abs(sx*p[..., 0]-.315)-.115, p[..., 1]+.12-.0), np.maximum(-(p[..., 1]+.95), -upper(p, -.02))), .030), (-.6, -1.2, -2.05), (.6, .1, -1.1), .0115, 'suede', e)
    # crescent on the side, stitched on
    for sx in (-1, 1):
        n = 60; M_ = [(cos(a)*.215, sin(a)*.215) for a in np.linspace(D(50), D(310), n)]+[(cos(a)*.185+.075, sin(a)*.185) for a in np.linspace(D(302), D(58), n)]; P, N_ = cast(tu, [(sx*2, .06+y, -1.80+z) for y, z in M_], (-sx, 0, 0), .012)
        if len(P) > 100: tubes('Moon', [(np.vstack([P, P[:1]]), .014)], 'seam', e, 8); c_ = [[P[j]*(1-u)+P[-1-j]*u for u in np.linspace(0, 1, 9)] for j in range(min(n, len(P)//2))]; v = npa(c_).reshape(-1, 3)+npa([sx*.010, 0, 0]); mesh('MoonFill', v, npa([(j*9+k_, j*9+k_+1, (j+1)*9+k_+1, (j+1)*9+k_) for j in range(len(c_)-1) for k_ in range(8)]), 'rubberp', e).modifiers.new('s', 'SOLIDIFY').thickness = .020
    # tongue
    sculpt('Tongue', lambda p: su(box(p, (0, -.44, -1.55), (.255, .085, .26), .08, rot('X', -14)), box(p, (0, -.45, -1.36), (.27, .10, .10), .09, rot('X', -14)), .06), (-.4, -.8, -1.8), (.4, -.1, -.9), .011, 'suede', e)
    # chain laces through steel eyelets
    rows = [(-.86, 0), (-.72, 0), (-.58, 0), (-.46, 0), (-.40, 1)]; eye = []
    for j, u in enumerate(np.linspace(0, 1, 6)):
        y0 = -.92+.58*u; pr = []
        for sx in (-1, 1):
            hit, nn = cast(tu, [(sx*.30, -1.05+.62*u-1.2, -1.95+.62*u+1.4)], (0, 1.2, -1.4), .045)
            if len(hit): pr.append(hit[0]); ring(tuple(hit[0]), .046, .017, 'silver', e, tuple(nn[0]))
        eye.append(pr)
    for j in range(len(eye)):
        if len(eye[j]) < 2: continue
        A1, B1 = eye[j]; t_ = np.linspace(0, 1, 40)[:, None]; bow = npa([0, -.040, .050]); chain(A1+(B1-A1)*t_+bow*np.sin(t_*pi), .050, 'silver', e)
        if False:
            for a_, b_2 in ((eye[j][0], eye[j+1][1]), (eye[j][1], eye[j+1][0])): chain(a_+(b_2-a_)*t_+bow*1.5*np.sin(t_*pi), .036, 'silver', e)
    for y in (.0, .03): pass
    P, N_ = cast(tu, [(2*cos(u), .1+2*sin(u)*1.0, -1.36) for u in np.linspace(0, 2*pi, 120)], [(-cos(u), -sin(u), 0) for u in np.linspace(0, 2*pi, 120)], .004); stitch(P, 'seam', e, .042, .006)
    ring((0, .69, -1.46), .085, .020, 'silver', e, (1, 0, 0)); return e
for i, a in enumerate(('Leg_L', 'Leg_R')): shoe(J[a], i)
# ---- hip chain with a crescent
t_ = np.linspace(0, 1, 80)[:, None]; A1, B1 = npa([-1.05, -1.02, -1.60]), npa([-.22, -1.08, -1.62])
for sg, r in ((.36, .050), (.56, .040)): chain(A1+(B1-A1)*t_+npa([0, 0, -sg])*4*t_*(1-t_)+npa([0, -.17, 0])*np.sin(t_*pi)**.6, r, 'silver', T)
exec(compile((R_/'drop1_detail.py').read_text(encoding='utf8'), 'drop1_detail', 'exec'))
# ---- size up: everything sewn to the body grows wider and longer from the shoulder line
for o in [o for o in bpy.data.objects if o.parent == T and o not in OLD and o.type == 'MESH']:
    v = np.empty(len(o.data.vertices)*3, 'f4'); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); k_ = sst(-v[:, 2], -.75, -.1)[:, None]; v = v*(1-k_)+v*BIG*k_; o.data.vertices.foreach_set('co', v.astype('f4').ravel()); o.data.update()
# ---- taller: the leg grows between hip and ankle, the shoe moves down with it
for a in ('Leg_L', 'Leg_R'):
    for o in [o for o in bpy.data.objects if o.parent == J[a] and o not in OLD]:
        if o.type != 'MESH': o.location.z -= LX; continue
        v = np.empty(len(o.data.vertices)*3, 'f4'); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); v[:, 2] -= LX*np.clip(-v[:, 2]/1.45, 0, 1); o.data.vertices.foreach_set('co', v.ravel()); o.data.update()
# ---- pose
rq = lambda x=0, y=0, z=0: Euler((D(x), D(y), D(z))).to_quaternion()
VV.rig.rotation_euler = (0, 0, D(-14)); T.rotation_quaternion = rq(0, 0, -4); H_.rotation_quaternion = rq(HEADX, -4, 8)
J['Leg_L'].rotation_quaternion = rq(3, 5, 0); J['Leg_R'].rotation_quaternion = rq(-15, -6, 0)
J['Arm_L'].rotation_quaternion = rq(5, 19, 0); J['Arm_R'].rotation_quaternion = rq(-5, -19, 0)
F['flex'](J['Arm_R'], .36, .68, 16, .68/D(16), -1); F['flex'](J['Arm_L'], .36, .68, 12, .68/D(12), -1); bpy.context.view_layer.update()
lo = min((o.matrix_world@v.co).z for o in bpy.data.objects if o.name.startswith('Outsole') for v in o.data.vertices); VV.rig.location.z -= lo-.0; print('AT lowest', lo); bpy.context.view_layer.update()
# ---- fleece fuzz on the hoodie, so its outline is soft
pbr('fuzz', (.92, .36, .55), .95, 0, .1, sheen=.5); fur([o for o in bpy.data.objects if o.name.startswith(('Hoodie', 'Hood.', 'Sleeve')) or o.name == 'Hood'], 900, .015, .0009, 'fuzz', None, 3, .5, None, .9)
# ---- set: one clean blue studio
k = pbr('wall', (.055, .25, .70), .95, 0, .1); v = []; pr = [(-40, 0)]+[(7-3+3*sin(a), 3-3*cos(a)) for a in np.linspace(0, pi/2, 24)]+[(7, 50)]; mesh('Cyc', [(x, y, z) for y, z in pr for x in (-50, 50)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(pr)-1)], 'wall')
pbr('ink', (.95, .94, .92), 1., 0, 0)
if VIEW == 'full': text('HEAVY', 4.75, 'ink', (0, 6.9, 10.1), font='impact.ttf', depth=.01, spacing=1.03)
world((.62, .74, .95), .16); studio(1.1, (1., .97, .94), (.62, .76, 1.))
lamp('Key', (-6.5, -10, 10), (0, 0, 3.6), 1.7, 1500, (1, .97, .94)); lamp('Fill', (8, -9, 3.5), (0, 0, 3), 5, 170, (.86, .92, 1)); lamp('RimL', (-6, 4.2, 8), (0, 0, 4.2), 2, 1100, (1, .95, .92)); lamp('RimR', (6, 4.2, 8), (0, 0, 4.2), 2, 1300, (.92, .95, 1)); lamp('Low', (.5, -17.5, .7), (0, 0, 1.2), 4, 330); lamp('Wall', (0, -1, 14), (0, 7, 7), 7, 900, (.9, .95, 1))
if VIEW == 'full': camera((.4, -19, 1.2), (.05, 0, 4.25), 57.5, fstop=11, focus=(0, -.8, 4.8))
elif VIEW == 'shoe': camera((3.4, -9, 1.5), (.55, -.9, .85), 80, fstop=11)
elif VIEW == 'sole': camera((1.0, -10, .9), (.62, -1.6, .9), 95, fstop=11)
elif VIEW == 'chest': camera((-1.5, -12, 4.6), (0, 0, 4.7), 75, fstop=11)
shoot()
