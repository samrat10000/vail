"""DROP 02: GETAWAY. Veil leans on his car, his girlfriend sits on the bonnet, one red thread joins their wrists. Night petrol station, wet ground.
Assets come from bake.sh (girl, car, veil). CPU only."""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1]); BK = R_.parent/'work/night/getaway'; q_ = os.environ.get
for f_ in ('kit.py', 'folk.py', 'gothkit.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
from mathutils.bvhtree import BVHTree
silver(); g = np.random.default_rng(4)
def asset(name, loc, yaw, s=1.):
    with bpy.data.libraries.load(str(BK/(name+'.blend')), link=False) as (a, b): b.objects = [o for o in a.objects]
    e = empty('A_'+name, loc, (0, 0, yaw)); e.scale = (s, s, s); obs = [o for o in b.objects if o and (name == 'station' or o.type not in ('LIGHT', 'CAMERA'))]
    for o in obs:
        COL.objects.link(o)
        if o.parent is None: o.parent = e
    bpy.context.view_layer.update(); return e, obs
def btree(o, X): return BVHTree.FromPolygons([X@v.co for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons])
def cen(obs, nm): v = npa([o.matrix_world@w.co for o in obs if o.name.startswith(nm) and o.type == 'MESH' for w in o.data.vertices]); return v
YC = float(q_('CARYAW', 116)); C, co = asset('car', (0, 0, 0), YC, 1.08); X = C.matrix_world; tc = [btree(o, o.matrix_world) for o in co if o.name.startswith(('CarBody', 'CabinFrame'))]
def ground(p):                                                                 # height of the car under a point
    h = [t.ray_cast(V((p[0], p[1], 20)), V((0, 0, -1))) for t in tc]; h = [a[0].z for a in h if a[0]]; return max(h) if h else 0
for o in co:
    if o.name.startswith('Plate') and o.type == 'EMPTY': o.location = (-9.43, 2.42, 1.27); o.scale = (.72,)*3; o.rotation_euler = (D(4), 0, D(-96))      # plate sits off-centre over the intake, so her legs do not hide it
bpy.context.view_layer.update()
# ---- her: hips on the front edge of the bonnet
gp = X@V((float(q_('GX', -8.55)), float(q_('GY', .55)), 0)); z = max(ground(gp+V((a, b, 0))) for a in (-.4, 0, .4) for b in (0, .3)); G, go = asset('girl', (gp.x, gp.y, z-3.42), float(q_('GYAW', 12)), 1.0); print('AT bonnet', round(z, 2))
# ---- him: back against the door, hem pressed on the door top
if (BK/'veil.blend').exists():
    vp = X@V((float(q_('VX', -2.6)), 5.6, 0)); VY = float(q_('VYAW', -9)); E_, vo = asset('veil', (vp.x, vp.y, 0), VY); n_ = (X.to_3x3()@V((0, 1, 0))).normalized(); b_ = cen(vo, ('Hoodie', 'Rib')); b_ = b_[b_[:, 2] < 5.6]; Xi = X.inverted(); best = 9
    for p in b_[::23]:                                                         # nearest gap along the push direction
        for t in tc:
            h = t.ray_cast(V(p), -n_, 12)
            if h[0]: best = min(best, h[3])
    E_.location -= n_*(best+.10); bpy.context.view_layer.update(); print('AT lean gap', round(best, 2), 'at', [round(a, 2) for a in E_.location])
    P0 = cen(vo, 'Tassel2').mean(0); P0[2] += .12
else: P0 = npa([-3, -5, 4])
# ---- the red thread between their wrists: one long loose line
P1 = cen(go, 'Thread').mean(0)+npa([-.05, -.20, -.18]); cloth('redline', (.50, .004, .012), (.24, .002, .005), weave=120, r=.6); u = np.linspace(0, 1, 160)[:, None]; L_ = np.linalg.norm(P1-P0); print('AT thread', P0.round(2), P1.round(2)); c = P0+(P1-P0)*u+npa([0, 0, -1])*4*u*(1-u)*L_*.13+npa([0, -.35, 0])*np.sin(u*pi)+npa([0, .06, .05])*np.sin(u*17)*np.sin(u*pi)
for _ in range(3): c[:, 2] = np.maximum(c[:, 2], [ground(p)+.03 for p in c]); w_ = np.pad(c, ((6, 6), (0, 0)), 'reflect', reflect_type='odd'); c = np.stack([np.convolve(w_[:, i], np.ones(13)/13, 'valid') for i in range(3)], 1)      # it lies on the bonnet where it touches
c[:, 2] = np.maximum(c[:, 2], [ground(p)+.02 for p in c])
for k_ in range(3): a = u*L_*22+k_*2*pi/3; tubes('RedLine', [(c+.013*np.hstack([np.zeros_like(a), np.cos(a), np.sin(a)]), .0110)], 'redline', None, 6)
# ---- station and rain on the car
exec(compile((R_/'getaway_station.py').read_text(encoding='utf8'), 'station', 'exec')); YK, ZK = 9., 13.6; station_mats(); asset('station', (0, 0, 0), 0)
# ---- wet forecourt: worn asphalt, cracks, puddles, painted words, drain, litter
k = pbr('road', (.02, .02, .023), .6, 0, .5); B = k.b.inputs; a, f, fi = k.noise(.15, 8, rough=.58), k.noise(14, 9, rough=.80), k.noise(60, 4, rough=.8); vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = .16; wv = k.n('VectorMath', operation='ADD'); k.l(k.coord(), wv.inputs[0]); nn = k.n('TexNoise'); nn.inputs['Scale'].default_value = .9; nn.inputs['Detail'].default_value = 8; k.l(k.coord(), nn.inputs['Vector']); k.l(nn.outputs['Color'], wv.inputs[1]); k.l(wv.outputs[0], vo.inputs['Vector']); crk = k.math('SUBTRACT', 1, k.ramp(vo.outputs['Distance'], .002, .012)); crk = k.math('MULTIPLY', crk, k.ramp(k.noise(.3, 4), .46, .56))
hgt = k.math('SUBTRACT', k.math('ADD', a, k.math('MULTIPLY', f, .10)), k.math('MULTIPLY', crk, .10)); wet = k.math('SUBTRACT', 1, k.ramp(hgt, .505, .575)); agg = k.mix(k.ramp(fi, .40, .66), k.mix(k.ramp(f, .35, .65), (.012, .012, .014), (.040, .038, .042)), (.105, .100, .105)); agg = k.mix(k.math('MULTIPLY', crk, .9), agg, (.003, .003, .004))
k.l(k.mix(wet, agg, (.005, .005, .007)), B['Base Color']); k.l(k.math('ADD', .012, k.math('MULTIPLY', k.math('SUBTRACT', 1, wet), k.math('ADD', .26, k.math('MULTIPLY', f, .34)))), B['Roughness']); dry = k.math('SUBTRACT', 1, wet); k.l(k.bump(k.math('MULTIPLY', fi, dry), .55, .020, k.bump(k.math('MULTIPLY', f, dry), .55, .035, k.bump(crk, -.5, .03, k.bump(k.noise(1.4, 3), .025, .03)))), B['Normal'])
mesh('Road', [(-120, -60, 0), (120, -60, 0), (120, 108, 0), (-120, 108, 0)], [(0, 1, 2, 3)], 'road')
k = pbr('paintw', (.62, .59, .58), .5, 0, .5); wn = k.math('ADD', k.math('MULTIPLY', k.noise(1.6, 9, rough=.72), .6), k.math('MULTIPLY', k.noise(22, 6, rough=.8), .4)); k.l(k.ramp(wn, .47, .53), k.b.inputs['Alpha']); k.l(k.mix(k.noise(5, 6), (.30, .28, .29), (.72, .68, .68)), k.b.inputs['Base Color'])
t = text('VEIL ONLY', 1.42, 'paintw', (-.1, -17.2, .008), rot_=(0, 0, 0), font='bahnschrift.ttf', spacing=1.12); t.scale = (1, 2.5, 1); [mesh('Bay', [(x-.13, -60, .007), (x+.13, -60, .007), (x+.13, 8, .007), (x-.13, 8, .007)], [(0, 1, 2, 3)], 'paintw') for x in (-9.6, 9.8)]
Rp = []                                                                        # rings where the last drops land
for _ in range(46): x, y, r0 = g.uniform(-10, 10), g.uniform(-20, -8), g.uniform(.10, .42); Rp += [([(x+r_*cos(a), y+r_*sin(a), .001) for a in np.linspace(0, 2*pi, 40)], .0030) for r_ in (r0, r0*.62, r0*.30)]
pbr('ripple', (.006, .005, .008), .02, 0, .6); tubes('Ripple', Rp, 'ripple', None, 6)
v, f_ = [], []                                                                 # small stones and grit
gr = lathe([(0, 1), (.5, .8), (.8, .3), (.85, 0)], 6); Xg = []
for _ in range(1500): s = min(.014, .006*g.random()**-.45); a = g.uniform(0, 6.3); Xg.append(npa([[s*cos(a), -s*sin(a), 0, g.uniform(-11, 11)], [s*sin(a), s*cos(a), 0, g.uniform(-21, 6)], [0, 0, s*.7, 0]]))
stamp('Grit', npa(gr[0]), npa(gr[1]), npa(Xg), 'conc')
rbox('DrainF', (3.2, .42, .02), 'steel_', None, (6.9, -12.6, .012), .01); rbox('DrainH', (3.1, .34, .02), 'matt', None, (6.9, -12.6, .018), .005); [rbox('DrainB', (.035, .34, .022), 'steel_', None, (6.9+dx, -12.6, .024), .008) for dx in np.arange(-3.0, 3.05, .17)]
# a dropped can and a receipt
cn = empty('Can', (-6.6, -12.4, .27), (90, 0, 38)); v_, fc = lathe([(-.52, 0), (-.52, .20), (-.46, .27), (.44, .27), (.52, .21), (.52, .19), (.49, .18), (.49, 0)], 40); mesh('CanB', npa(v_), npa(fc), 'pinkm', cn); v_, fc = lathe([(-.18, .273), (.20, .273)], 40); mesh('CanL', npa(v_), npa(fc), 'paper', cn)
# ---- sky: one picture far away
k = pbr('sky', (0, 0, 0), 1., 0, 0); ti = k.n('TexImage', extension='EXTEND'); ti.image = bpy.data.images.load(str(BK/'sky.exr')); ti.image.colorspace_settings.name = 'Linear Rec.709'; k.l(k.n('UVMap').outputs[0], ti.inputs[0]); k.l(ti.outputs[0], k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = float(q_('SKY', 1.12)); o = mesh('Sky', [(-48, 110, 0), (48, 110, 0), (48, 110, 96), (-48, 110, 96)], [(0, 1, 2, 3)], 'sky'); uv = o.data.uv_layers.new(name='UVMap'); [setattr(uv.data[i], 'uv', c_) for i, c_ in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
world((.030, .016, .050), .8); studio(.55, (1., .72, .84), (.70, .66, 1.))
# ---- light
kl = lamp('Key', (-9, -20, 13), (0, -5, 4.5), 4, float(q_('KEY', 3000)), (1, .93, .92)); fl = lamp('Fill', (13, -19, 6), (2, -5, 4), 7, 520, (.62, .74, 1)); gf_ = lamp('GirlF', (3.5, -19, 8), (gp.x, gp.y, 6), 1.6, 420, (1, .95, .94))
for o in (kl, fl): o.visible_glossy = False
lamp('RimP', (-13, 5, 11), (-2, -4, 5), 2.4, 5200, (1, .14, .44)); lamp('RimC', (15, 4, 11), (3, -6, 5), 2.4, 4200, (.62, .55, 1)); lamp('Strip1', (-3, -30, 11), (0, -4, 2), 16, 700, (.9, .9, 1), size_y=.5); lamp('Hood', (2, 2, 13), (1, -3, 3), 9, 750, (1, .30, .55), size_y=1.2)
for s_ in (2.68, 1.95, -1.95, -2.68): p = X@V((-9.35, s_, 2.12)); d_ = X.to_3x3()@V((-1, 0, -.16)); spot('Beam', tuple(p), tuple(p+d_*4), 420, (1., .90, .88), 46, .06, .6)
cx, cz = float(q_('CX', .02)), float(q_('CZ', 6.7)); camera((cx-.3, float(q_('CY', -36)), float(q_('CH', 3.2))), (cx, -3, cz), float(q_('LENS', 56)), fstop=float(q_('FS', 5.6)), focus=(0, -7, 5)); shoot()
