"""STARS ARE HANDMADE: a night-skinned demon blacksmith beats a living star on the anvil, a galaxy burns in the furnace behind."""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1]); q_ = os.environ.get
for f_ in ('kit.py', 'folk.py', 'gothkit.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(3); ST = float(q_('FS', .020))
# ---- materials
k = pbr('nskin', (.020, .022, .060), .5, 0, .35, coat=.08, sub=.0); c = k.mix(k.ramp(k.noise(1.4, 7, rough=.6), .35, .68), (.030, .022, .115), (.006, .007, .030)); c = k.mix(k.math('MULTIPLY', k.edge(.05), .5), c, (.20, .15, .42)); k.l(c, k.b.inputs['Base Color']); vo = k.n('TexVoronoi'); vo.inputs['Scale'].default_value = 9; k.l(k.coord(), vo.inputs['Vector']); st = k.math('MULTIPLY', k.ramp(vo.outputs['Distance'], .085, .02), k.ramp(k.noise(2.1, 3), .36, .52)); k.l(k.mix(st, (0, 0, 0), (.75, .88, 1.)), k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = 9.; k.l(k.bump(k.noise(26, 6, rough=.7), .28, .012), k.b.inputs['Normal'])
hide_('apron', (.13, .055, .024)); hide_('glove', (.075, .036, .018)); hide_('strap', (.040, .022, .013)); cloth('pants', (.050, .045, .055), weave=60); pbr('bootm', (.030, .022, .018), .5, 0, .5, coat=.2); pbr('soleb', (.02, .018, .016), .8); metal('iron', (.13, .13, .145), scale=2., r=.40, hammer=.7); metal('steel', (.62, .63, .66), scale=2., r=.24, hammer=.5); metal('gold', (.90, .58, .20), scale=3, r=.24); metal('brass', (.70, .46, .18), scale=2, r=.30); silver(); engraved('hamr', (.20, .20, .225), (.95, .60, .20), scale=.55)
stone('rock', (.050, .050, .066), (.17, .16, .19), 2.2, bump=.9); stone('rock2', (.080, .070, .072), (.24, .21, .20), 2.6, bump=.9); stone('cobble', (.040, .040, .052), (.14, .135, .15), 3., bump=.8, r=.55); hairmat('beard', (.60, .60, .66), (.92, .92, .96), .4); hairmat('hornm', (.030, .024, .030), (.26, .20, .17), .35); facemats((1., .50, .08), 5.); M.setdefault('lash', M['hornm'])
k = pbr('wood', (.12, .06, .03), .7); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (.5, 7, 7); k.l(k.coord(), mp.inputs[0]); wn = k.noise(1.6, 9, mp.outputs[0], .7); k.l(k.mix(k.ramp(wn, .32, .68), (.16, .080, .036), (.028, .014, .008)), k.b.inputs['Base Color']); k.l(k.bump(wn, .7, .03), k.b.inputs['Normal'])
def starm(name, a, b, e, crust=.0):
    k = pbr(name, (.02, .015, .02), .5, 0, .4); n = k.noise(2.2, 8, rough=.72); t = k.ramp(n, .32, .66); col = k.mix(t, a, b); k.l(col, k.b.inputs['Emission Color']); v = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value = 5.5; k.l(k.coord(), v.inputs['Vector']); cr = k.math('MULTIPLY', k.ramp(v.outputs['Distance'], .16, .02), 1.); k.l(k.math('MULTIPLY', k.math('ADD', k.math('MULTIPLY', cr, 1.0), k.math('SUBTRACT', 1.15-crust, k.math('MULTIPLY', t, .55))), e), k.b.inputs['Emission Strength']); k.l(k.bump(n, .5, .03), k.b.inputs['Normal'])
k = pbr('hotstar', (.03, .015, .01), .5, 0, .4); gn = k.n('NewGeometry'); dt = k.n('VectorMath', operation='DOT_PRODUCT'); k.l(gn.outputs['Normal'], dt.inputs[0]); dt.inputs[1].default_value = (.62, -.30, .72); fc = k.ramp(dt.outputs['Value'], -.55, .95); n = k.noise(3.2, 9, rough=.75); ed = k.edge(.05); hc = k.mix(fc, (1., .12, .008), (1., .62, .16)); hc = k.mix(k.math('MULTIPLY', k.ramp(n, .46, .62), .85), hc, (.35, .02, .002)); hc = k.mix(ed, hc, (1., .93, .70)); k.l(hc, k.b.inputs['Emission Color']); k.l(k.math('ADD', k.math('MULTIPLY', fc, 1.7), k.math('ADD', .55, k.math('MULTIPLY', ed, 7.))), k.b.inputs['Emission Strength']); k.l(k.bump(n, .5, .03), k.b.inputs['Normal']); starm('blue', (.55, .80, 1.), (.10, .30, 1.), 3.2, .5); starm('goldst', (1., .80, .30), (1., .32, .03), 3., .5); starm('redst', (1., .30, .08), (.55, .03, .01), 2.4, .6); starm('pink', (1., .55, .85), (.60, .06, .55), 2.8, .5); emit('spark', (1., .72, .30), 22); emit('sparkw', (.75, .90, 1.), 26); emit('coal', (1., .28, .04), 7)
k = pbr('galaxy', (0, 0, 0), 1.); im = k.n('TexImage'); im.image = bpy.data.images.load(str(R_.parent/'work/night/starsmith/gal.png')); im.extension = 'EXTEND'; tc = k.n('TexCoord'); k.l(tc.outputs['UV'], im.inputs[0]); k.l(im.outputs[0], k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = float(q_('GAL', 4.6))
M.setdefault('thread', M['gold'])
def riv(P_, n, r, m, par): return rivets(P_, [n]*len(P_), r, m, par)
# ---- a puffed five-point star with real facets
def star5(name, mat, R, parent=None, loc=(0, 0, 0), rot_=(0, 0, 0), puff=.34, inner=.47, step=None, dents=0.):
    A = [pi/2+i*pi/5 for i in range(10)]; pt = np.array([(R*(1 if i % 2 == 0 else inner)*cos(a), R*(1 if i % 2 == 0 else inner)*sin(a)) for i, a in enumerate(A)])
    def f(p):
        x, z, y = p[..., 0], p[..., 2], np.abs(p[..., 1]); r = np.hypot(x, z); th = (np.arctan2(z, x)-pi/2) % (2*pi/5); th = np.minimum(th, 2*pi/5-th); X_, Y_ = r*np.cos(th), r*np.sin(th); a = np.array([R, 0.]); b = np.array([R*inner*cos(pi/5), R*inner*sin(pi/5)]); e = b-a; n = np.array([-e[1], e[0]]); n = n/np.linalg.norm(n); n = -n if n@a < 0 else n; k_ = puff*R/(a@n); d = (y+k_*((X_-a[0])*n[0]+(Y_-a[1])*n[1]))/np.sqrt(1+k_*k_)
        return d-.02*R+(fnoise(p, 3/R, 4, 3)*dents if dents else 0)
    o = sculpt(name, f, (-R*1.1, -R*.6, -R*1.1), (R*1.1, R*.6, R*1.1), step or R/34, mat, parent); o.location = loc; o.rotation_euler = [D(a) for a in rot_]; return o
# ---- smith
G = empty('Smith', (0, 0, 0)); HR = V((-2.55, -.75, 5.30)); HL = V((1.52, -1.62, 3.05)); P = Person(G, dict(top='nskin', sleeve='nskin', fore='nskin', pants='pants', hand='glove', skin='nskin', boot='bootm', sole='soleb'), hip=(0, .05, 2.05), chest=(8, 0, 10), hands=(HR, HL), poles=((-1, .3, -.6), (1, .8, -.6)), feet=((-.75, -.3, .5), (.75, .35, .5)), head=(12, 0, -6), hand_dir=((( .25, -.15, 1), (0, -1, 0)), None), step=ST)
HB, C = P.HB, P.C
rbox('Nose', (.10, .11, .13), 'nskin', HB, (0, -.66, -.13), .06, taper=None); hn = []
for s in (-1, 1):
    H = spline([(s*.46, -.10, .42, .19), (s*.88, -.18, .62, .175), (s*1.22, -.30, 1.02, .14), (s*1.24, -.42, 1.52, .095), (s*1.02, -.50, 1.92, .012)], 300); H = H if s < 0 else H[:178]; u = np.linspace(0, 1, len(H)); hn.append((H[:, :3], H[:, 3]*(.94+.13*np.abs(np.sin(u*(40 if s < 0 else 25)))**.5)))
    if s > 0: tubes('Cap', [(H[-34:, :3], H[-34:, 3]*1.16), (H[-36:-28, :3], H[-36:-28, 3]*1.35)], 'gold', HB, 26); sculpt('CapEnd', lambda p, e=H[-1, :3]: ell(p, tuple(e), (.15, .15, .10)), tuple(H[-1, :3]-.3), tuple(H[-1, :3]+.3), .012, 'gold', HB)
    tubes('HRing', [ring_ for ring_ in [([tuple(H[60, :3]+.235*(cos(a)*npa([.55, 0, -.8])+sin(a)*npa([0, 1, 0]))) for a in np.linspace(0, 2*pi, 40)], .035)]], 'gold', HB, 10); sculpt('Ear', lambda p, s=s: su(ell(p, (s*.72, .05, -.02), (.20, .07, .14)), ell(p, (s*.98, .10, .10), (.18, .04, .06)), .1), (s*.8-.5, -.2, -.3), (s*.8+.5, .4, .4), .014, 'nskin', HB); ring((s*1.0, .02, -.02), .09, .018, 'gold', HB, (0, -1, 0))
tubes('Horns', hn, 'hornm', HB, 24)
# goggles pushed up on the brow
GZ = .10; k = pbr('gogl', (.004, .010, .022), .04, 0, 1., coat=1.); emit('gstar', (1., .72, .30), 6.)
for s in (-1, 1):
    c_ = lambda R1, y_, w_: ([(s*.295+R1*cos(a), y_, GZ+R1*.93*sin(a)) for a in np.linspace(0, 2*pi, 60)], w_)
    tubes('Gog', [c_(.235, -.74, .050), c_(.250, -.62, .068), c_(.205, -.77, .020)], 'brass', HB, 14); riv([(s*.295+.250*cos(a), -.785, GZ+.232*sin(a)) for a in np.linspace(0, 2*pi, 10, endpoint=False)], (0, -1, 0), .022, 'gold', HB); sculpt('GogL', lambda p, s=s: ell(p, (s*.295, -.66, GZ), (.215, .10, .20)), (s*.295-.26, -.82, GZ-.24), (s*.295+.26, -.5, GZ+.24), .012, 'gogl', HB); star5('GS', 'gstar', .115, HB, (s*.295, -.768, GZ-.015), (0, s*6, 0), .10, step=.005)
rim(.625, .615, GZ, .055, 'strap', HB); rbox('Bridge', (.07, .06, .05), 'brass', HB, (0, -.70, GZ), .015)
# beard: thick locks, two braids with rings, moustache
B = []
for i in range(760): x = q.uniform(-.56, .56); z = q.uniform(-.56, -.20); y = -.57 if abs(x) < .5 else -.50; B.append(ribbon([(x, y, z), (x*1.10, y-.22, z-.22), (x*.95, y-.26, z-.60-q.random()*.2), (x*.55+q.uniform(-.1, .1), y-.16, z-1.0-.45*(1-abs(x))-q.random()*.25)], q.uniform(.012, .030), .016, (1, q.uniform(-.4, .4), 0)))
for s in (-1, 1):
    for i in range(110): B.append(ribbon([(s*.03, -.68, -.24+q.uniform(-.03, .03)), (s*.25, -.80, -.30+q.uniform(-.04, .04)), (s*.50, -.76, -.46+q.uniform(-.06, .06)), (s*(.74+q.uniform(-.06, .06)), -.68, -.38+q.uniform(-.10, .10))], q.uniform(.012, .024), .016, (0, .3, 1)))
    for i in range(120): x = s*q.uniform(.45, .62); B.append(ribbon([(x, -.45+q.uniform(0, .4), -.1+q.uniform(-.2, .1)), (x*1.12, -.50+q.uniform(0, .4), -.5), (x*1.05, -.55+q.uniform(0, .3), -.85)], q.uniform(.014, .028), .016, (.2, 1, 0)))
for i in range(700): x = q.uniform(-.55, .55); y = q.uniform(-.60, .5); h_ = .20*(1-(x/.6)**2)*np.clip(.35+(y+.6)*1.6, 0, 1)+q.uniform(-.02, .05); B.append(ribbon([(x*.96, y, .47 if y < -.5 else .56), (x*1.0+q.uniform(-.04, .04), y+.05, .62+h_*.6), (x*1.10+q.uniform(-.06, .06), y+.50, .66+h_), (x*1.2, max(.80, y+.7), .30), (x*1.25, .88, -.3-q.random()*.6)], q.uniform(.014, .032), .018, (1, .2, 0)))
for s in (-1, 1):
    for i in range(60): B.append(ribbon([(s*q.uniform(.12, .46), -.60, .36+q.uniform(-.02, .05)), (s*q.uniform(.2, .55), -.74, .44+q.uniform(-.02, .06)), (s*q.uniform(.5, .74), -.70, .50+q.uniform(-.05, .10))], .014, .012, (0, .4, 1)))
locks('Beard', B, 'beard', HB)
for s in (-1, 1):
    t = np.linspace(0, 1, 160); ax = npa([s*.30-s*.10*t, -.92-.10*np.sin(t*3), -.75-1.05*t]).T if 0 else np.stack([s*(.32-.06*t), -.92-.10*np.sin(t*3), -.70-1.10*t], 1); tubes('Braid', [(ax+np.stack([.062*np.sin(t*24+j*2*pi/3), .045*np.sin(t*48+j*4*pi/3), 0*t], 1), .062*(1-.35*t)) for j in range(3)], 'beard', HB, 12); [tubes('BRing', [([(s*(.32-.06*z)+.125*cos(a), -.92-.10*sin(z*3)+.115*sin(a), -.70-1.10*z) for a in np.linspace(0, 2*pi, 30)], .032)], 'gold', HB, 10) for z in (.08, .55, .93)]
# apron, straps, pocket, belt with tools
def ap(u, v): x = (u-.5)*2; w = .80+.42*np.clip(v*1.5-.35, 0, 1); return (x*w, -.60-.10*np.clip(v-.45, 0, 1)-.14*np.cos(x*1.3)*np.clip(v-.4, 0, 1)-.028*np.sin(x*8+v*5)*np.clip(v-.3, 0, 1)*1.8+.10*x*x*np.clip(v-.5, 0, 1), .62-2.95*v)
drape('Apron', ap, 60, 90, 'apron', C, .05); 
for s_ in (.03, .97): stitch([ (a, b-.045, c_) for a, b, c_ in [ap(s_, v) for v in np.linspace(.02, .98, 60)]], 'gold', C, .075, .010)
stitch([(a, b-.045, c_) for a, b, c_ in [ap(u, .97) for u in np.linspace(.04, .96, 50)]], 'gold', C, .075, .010); rbox('PocketA', (.52, .05, .30), 'glove', C, (0, -.68, .10), .06); stitch([(-.47, -.74, .34), (-.47, -.74, -.15), (.47, -.74, -.15), (.47, -.74, .34)], 'gold', C, .06, .010); star5('Badge', 'gold', .17, C, (0, -.76, .12), step=.006)
for s in (-1, 1): tubes('Strap', [([(s*.66, -.60, .55), (s*.62, -.62, .85), (s*.60, -.40, 1.07), (s*.55, .1, 1.09), (s*.4, .52, .9), (0, .56, .2)], .075)], 'strap', C, 12); rbox('SB', (.12, .03, .10), 'brass', C, (s*.655, -.67, .60), .03); riv([(s*.655, -.71, .60)], (0, -1, 0), .035, 'gold', C)
belt(P.T, .10, 1.06, .62, .13, 'strap', 0, .18, 14)
for x, L in ((-.85, .75), (-.62, .60), (.70, .70), (.90, .55)): tubes('Tool', [([(x, -.82, .15), (x*1.03, -.92, .1-L)], .040)], 'wood', P.T, 10); rbox('ToolH', (.13, .07, .07), 'steel', P.T, (x, -.82, .22), .02)
# bare arms: leather bracers with rivets, wrap, gold tattoo bands
for i in (0, 1):
    e = P.lo[i]; rim(.475, .475, -.62, .05, 'strap', e); rim(.475, .475, -.22, .05, 'strap', e); sculpt('Bracer', lambda p: np.maximum(box(p, (0, 0, -.42), (.485, .485, .20), .15), -box(p, (0, 0, -.42), (.43, .43, .4), .13)), (-.6, -.6, -.7), (.6, .6, -.1), .016, 'glove', e); riv([(x, -.49, z) for x in (-.28, 0, .28) for z in (-.30, -.54)], (0, -1, 0), .035, 'brass', e); u = P.up[i]; [tubes('Tat', [([(x_, y_, z0+.05*sin(j*.8)) for j, (x_, y_) in enumerate(zip(*rrect(np.linspace(0, 1, 140), .468, .468, 5.)))], .013)], 'gold', u, 6) for z0 in (-.42, -.52, -.62)]
FS = []; fu = []                                                       # fur mantle on the shoulders
for i in range(1700):
    a = q.uniform(0, 2*pi)
    if sin(a) < 0 and abs(cos(a)) < .80: continue
    x, y = 1.02*cos(a), .52*sin(a); d = npa([cos(a)*1.1, sin(a)*.8-.05, .15]); L = q.uniform(.30, .58); p = npa([x*.82, y*.9, 1.02+q.uniform(-.06, .08)]); FS.append(ribbon([p, p+d*L*.5+npa([0, 0, .10]), p+d*L+npa([q.uniform(-.06, .06), 0, -.06]), p+d*L*1.25+npa([q.uniform(-.1, .1), 0, -.30])], q.uniform(.012, .030), .012, (-sin(a), cos(a), .2)))
hairmat('furm', (.012, .010, .014), (.11, .085, .10), .6); locks('Mantle', FS, 'furm', C); chain([(-.80, -.62, .82), (-.4, -.78, .60), (0, -.84, .52), (.4, -.78, .60), (.80, -.62, .82)], .05, 'gold', C)
# ---- hammer: long haft, huge engraved head
bpy.context.view_layer.update(); ax = V((.34, -.16, 1.)).normalized(); HM = empty('Hammer', HR); HM.matrix_world = Matrix.Translation(HR)@ax.to_track_quat('Z', 'Y').to_matrix().to_4x4()@Matrix.Rotation(D(20), 4, 'Z'); tubes('Haft', [([(0, 0, z) for z in np.linspace(-1.25, 1.9, 60)], .115*(1+.05*np.sin(np.linspace(0, 40, 60))))], 'wood', HM, 18); tubes('Wrap', [([(.125*cos(a), .125*sin(a), -.55+a*.0135) for a in np.linspace(0, 80, 700)], .024)], 'strap', HM, 6); sculpt('Pommel', lambda p: ell(p, (0, 0, -1.30), (.19, .19, .16)), (-.3, -.3, -1.6), (.3, .3, -1.), .014, 'gold', HM)
def hh(p): d = box(p, (0, 0, 2.05), (1.02, .50, .50), .06); d = np.maximum(d, -(np.abs(np.abs(p[..., 0])-.62)-.05)*1.0+0*d-.0) if 0 else d; g_ = np.abs(np.abs(p[..., 0])-.60)-.045; r_ = box(p, (0, 0, 2.05), (1.1, .455, .455), .05); d = np.maximum(d, -np.maximum(g_, -r_)); return d+fnoise(p, 6, 3, 3)*.008
sculpt('HeadH', hh, (-1.15, -.6, 1.45), (1.15, .6, 2.65), .014, 'hamr', HM); [rim(.52, .52, 0, .06, 'gold', empty('r', (x, 0, 2.05), (0, 90, 0), HM)) for x in (-.86, .86, -.36, .36)]; star5('HS', 'goldst', .30, HM, (0, -.50, 2.05), step=.01); rbox('Socket', (.24, .24, .12), 'gold', HM, (0, 0, 1.50), .04); rbox('SocketT', (.20, .20, .10), 'gold', HM, (0, 0, 2.60), .04)
# ---- anvil on a banded stump
AX, AY = .15, -2.75; AN = empty('Anvil', (AX, AY, 0)); wv = lathe_ = None
def stump(p): r = np.hypot(p[..., 0], p[..., 1]); a = np.arctan2(p[..., 1], p[..., 0]); d = np.maximum(r-(.92+.05*np.cos(a*5)+.03*np.sin(a*17+p[..., 2]*2)+.18*np.exp(-(p[..., 2])/.25)), np.abs(p[..., 2]-.55)-.55); return d*.8+fnoise(p*npa([1, 1, .25], 'f4'), 5, 2, 3)*.05
k = pbr('stumpm', (.10, .05, .03), .8); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (6, 6, .7); k.l(k.coord(), mp.inputs[0]); wn = k.noise(1.5, 9, mp.outputs[0], .7); k.l(k.mix(k.ramp(wn, .3, .7), (.15, .080, .040), (.022, .012, .008)), k.b.inputs['Base Color']); k.l(k.bump(wn, .9, .04), k.b.inputs['Normal'])
sculpt('Stump', stump, (-1.3, -1.3, -.05), (1.3, 1.3, 1.2), .022, 'stumpm', AN); [tubes('Band', [([(1.0*cos(a), 1.0*sin(a), z) for a in np.linspace(0, 2*pi, 80)], .055)], 'iron', AN, 8) for z in (.38, .86)]
def anv(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]; d = box(p, (.12, 0, 1.98), (1.02, .44, .20), .04); hw = np.clip((-x-.75)/1.15, 0, 1); horn = np.maximum(np.hypot(y, (z-2.02-.10*hw)*1.15)-.36*(1-hw)**.6, np.maximum(-x-1.92, x+.7)); d = su(d, horn, .08); d = su(d, box(p, (.05, 0, 1.58), (.50, .28, .30), .06), .16); d = su(d, box(p, (0, 0, 1.24), (.80, .46, .12), .05), .12); return np.maximum(d, -box(p, (.92, 0, 2.2), (.07, .07, .12), .01))+fnoise(p, 7, 5, 3)*.010
sculpt('AnvilB', anv, (-2.05, -.6, 1.05), (1.25, .6, 2.3), .016, 'iron', AN); S0 = V((AX, AY-.10, 2.86)); star5('Star', 'hotstar', 1.0, None, S0, (38, 0, 6), .44, dents=.05)
# tongs from the left glove to the star
a, b = HL+V((.25, .35, .10)), S0+V((.62, .12, -.02)); d = (b-a).normalized(); sd2 = d.cross(V((0, 0, 1))).normalized(); piv = a+(b-a)*.62; tubes('Tongs', [([tuple(a+sd2*.16*s), tuple(a+(piv-a)*.6+sd2*.13*s), tuple(piv), tuple(piv+(b-piv)*.4-sd2*.22*s), tuple(b-sd2*.05*s)], .050) for s in (-1, 1)], 'iron', None, 12); sculpt('Piv', lambda p: ell(p, (0, 0, 0), (.10, .10, .10)), (-.15,)*3, (.15,)*3, .012, 'brass').location = piv
# ---- sparks: long curved streaks, some end as tiny stars
SA, SB, tiny = [], [], []
for i in range(230):
    th = q.uniform(0, 2*pi); el = q.uniform(.05, 1.35); v = npa([cos(th)*cos(el), sin(th)*cos(el)*.75-.2, sin(el)])*q.uniform(2.2, 6.4); t0 = .22+.78*q.random()**.8; t1 = t0+q.uniform(.05, .17); ts = np.linspace(t0, t1, 9); p = npa(S0)[None]+v*ts[:, None]+npa([0, 0, -2.4])*ts[:, None]**2; w = q.uniform(.004, .013)*(1-.4*t0)
    if p[:, 2].min() < .1 or (abs(p[:, 0]-.1).min() < 1.15 and p[:, 2].max() > 3.7): continue
    (SA if q.random() < .62 else SB).append((p, w*np.sin(np.linspace(.15, pi-.05, 9)))); 
    if q.random() < .20: tiny.append(p[-1])
tubes('SparkA', SA, 'spark', None, 6); tubes('SparkB', SB, 'sparkw', None, 6); sv = [(0, 0, 0)]; sv = [(cos(i*pi/4)*(1 if i % 2 == 0 else .18), 0, sin(i*pi/4)*(1 if i % 2 == 0 else .18)) for i in range(8)]+[(0, -.2, 0), (0, .2, 0)]; stamp('Tiny', sv, [(i, (i+1) % 8, 8) for i in range(8)]+[((i+1) % 8, i, 9) for i in range(8)], npa([np.column_stack([np.eye(3)*q.uniform(.04, .11), t]) for t in tiny]), 'sparkw', smooth=False)
# ---- forge wall: rough blocks around a round furnace mouth with a galaxy in it
WY, FZ, FR = 2.7, 5.15, 2.75; variants = []
for i in range(5): o0 = sculpt('Blk', lambda p, i=i: box(p, (0, 0, 0), (.5, .5, .5), .07)+fnoise(p, 2.6, 20+i, 4)*.075+np.abs(fnoise(p, 7, 40+i, 2))*.03, (-.62,)*3, (.62,)*3, .035, 'rock'); variants.append((npa([v.co[:] for v in o0.data.vertices]), npa([p_.vertices[:] for p_ in o0.data.polygons]))); bpy.data.objects.remove(o0)
XS = [[] for _ in range(10)]; z = -.3; row = 0
while z < 11.5:
    h = q.uniform(.55, .78); x = -6.2-q.random()
    while x < 6.4:
        w = q.uniform(.75, 1.5); cx, cz = x+w/2, z+h/2
        if np.hypot(cx, cz-FZ) > FR+.62: XS[q.randrange(5)+(5 if q.random() < .3 else 0)].append(npa([[w*.985, 0, 0, cx], [0, .8, 0, WY+q.uniform(-.07, .07)], [0, 0, h*.98, cz]]))
        x += w
    z += h; row += 1
nv_ = 22; [XS[i % 5].append(np.column_stack([npa([-sin(a), 0, cos(a)])*(2*pi*(FR+.42)/nv_*.97), npa([0, 1.15, 0]), npa([cos(a), 0, sin(a)])*.80, npa([(FR+.42)*cos(a), WY-.22, FZ+(FR+.42)*sin(a)])])) for i, a in enumerate(np.linspace(0, 2*pi, nv_, endpoint=False))]
[stamp('Wall', *variants[i % 5], npa(XS[i]), 'rock' if i < 5 else 'rock2') for i in range(10) if XS[i]]; mesh('WallBack', [(-9, WY+.35, -2), (9, WY+.35, -2), (9, WY+.35, 14), (-9, WY+.35, 14)], [(0, 1, 2, 3)], 'soleb')
[tubes('FRim', [([(r_*cos(a), y_, FZ+r_*sin(a)) for a in np.linspace(0, 2*pi, 200)], w_)], m_, None, 12) for r_, y_, w_, m_ in ((FR+.02, WY-.80, .10, 'iron'), (FR+.86, WY-.72, .075, 'iron'), (FR-.10, WY-.70, .045, 'gold'))]; riv([((FR+.42)*cos(a), WY-.84, FZ+(FR+.42)*sin(a)) for a in np.linspace(pi/nv_, 2*pi+pi/nv_, nv_, endpoint=False)], (0, -1, 0), .10, 'brass', None)
gs = 40; ang = np.linspace(0, 2*pi, 160, endpoint=False); o = mesh('Gal', [(0, WY+.28, FZ)]+[((FR+.1)*cos(a), WY+.28, FZ+(FR+.1)*sin(a)) for a in ang], [(0, i+1, (i+1) % 160+1) for i in range(160)], 'galaxy', None, False); uv = o.data.uv_layers.new(name='uv')
for lp in o.data.loops: co = o.data.vertices[lp.vertex_index].co; uv.data[lp.index].uv = (.5+co.x/(FR+.1)*.5, .5+(co.z-FZ)/(FR+.1)*.5)
# ---- wooden beams, chains with finished stars in every heat
for z_, y_ in ((9.15, 1.2),): rbox('Beam', (6.5, .32, .34), 'wood', None, (0, y_, z_), .05)
for i, (x, z_, m_, R1, r_) in enumerate(((-3.05, 6.65, 'blue', .50, 14), (-3.55, 4.55, 'pink', .36, -10), (3.02, 6.95, 'goldst', .56, -12), (3.50, 4.95, 'redst', .40, 16), (1.95, 8.15, 'blue', .28, 5), (-1.75, 8.35, 'goldst', .26, -9), (2.45, 5.9, 'pink', .22, 9))): y_ = .9+.1*(i % 3); star5('Hang', m_, R1, None, (x, y_, z_), (0, r_, 0)); chain([(x, y_, 9.2), (x, y_, z_+R1*1.02)], .045, 'iron', None); ring((x, y_-.0, z_+R1*1.0), .08, .02, 'brass', None, (0, -1, .1)); point('SL', (x, y_-.6, z_), 26*R1*2, {'blue': (.3, .55, 1), 'pink': (1, .3, .8), 'goldst': (1, .6, .2), 'redst': (1, .25, .08)}[m_], .25)
# side shelves: hammers, tongs, jars of stardust, books, a crate of small stars
def shelf(x0, x1, z_): rbox('Shelf', ((x1-x0)/2, .42, .07), 'wood', None, ((x0+x1)/2, 1.9, z_), .03); [tubes('Br', [([(x, 2.25, z_-.55), (x, 1.95, z_-.40), (x, 1.62, z_-.08)], .045)], 'iron', None, 8) for x in (x0+.25, x1-.25)]
k = pbr('glass', (.75, .85, .95), .03, 0, .6); k.b.inputs['Transmission Weight'].default_value = 1.; k.b.inputs['IOR'].default_value = 1.35
def jar(x, z_, m_, s=1.): t = [(.0, 0), (.20, 0), (.23, .05), (.23, .42), (.17, .50), (.17, .56)]; n = 32; vv = [(r_*s*cos(a), r_*s*sin(a), h_*s) for a in np.linspace(0, 2*pi, n, endpoint=False) for r_, h_ in t]; o = mesh('Jar', vv, [(i*6+j, ((i+1) % n)*6+j, ((i+1) % n)*6+j+1, i*6+j+1) for i in range(n) for j in range(5)], 'glass'); o.location = (x, 1.72, z_); sculpt('Cork', lambda p: np.maximum(np.hypot(p[..., 0], p[..., 1])-.16*s, np.abs(p[..., 2]-.60*s)-.07*s), (-.3*s, -.3*s, .45*s), (.3*s, .3*s, .75*s), .014, 'wood').location = (x, 1.72, z_); L = [npa([[ (r1 := q.uniform(.02, .055)*s), 0, 0, x+(a_ := q.uniform(-.14, .14)*s)], [0, r1, 0, 1.72+q.uniform(-.12, .12)*s], [0, 0, r1, z_+.05*s+q.random()**1.6*.33*s]]) for _ in range(46)]; stamp('Dust', sv, [(i, (i+1) % 8, 8) for i in range(8)]+[((i+1) % 8, i, 9) for i in range(8)], npa(L), m_, smooth=False)
shelf(-5.2, -2.55, 2.75); shelf(2.65, 5.2, 2.95); jar(-3.05, 2.82, 'blue'); jar(-3.55, 2.82, 'goldst', 1.2); jar(3.05, 3.02, 'pink', 1.15); jar(3.6, 3.02, 'blue', .9)
def hang(x, z_, kind): L = 1.25; tubes('HT', [([(x, 2.05, z_), (x, 2.0, z_-L)], .045)] if kind == 'h' else [([(x-.07*s, 2.05, z_), (x+.05*s, 2.0, z_-L*.6), (x-.13*s, 2.0, z_-L*.85), (x, 2.0, z_-L)], .035) for s in (-1, 1)], 'wood' if kind == 'h' else 'iron', None, 9); rbox('HH', (.24, .12, .12), 'steel', None, (x, 2.0, z_-L), .03) if kind == 'h' else None; riv([(x, 2.0, z_+.03)], (0, -1, 0), .05, 'brass', None)
[hang(x, z_, k_) for x, z_, k_ in ((-3.9, 2.45, 'h'), (-3.45, 2.45, 't'), (-3.0, 2.45, 'h'), (2.95, 2.65, 't'), (3.4, 2.65, 'h'), (3.85, 2.65, 't'))]
CR = empty('Crate', (2.75, -2.0, .02), (0, 0, -14)); [rbox('Cr', (.80, .05, .13), 'wood', CR, (0, s*.62, z_), .02) for s in (-1, 1) for z_ in (.16, .47, .78)]; [rbox('Cr', (.05, .60, .13), 'wood', CR, (s*.80, 0, z_), .02) for s in (-1, 1) for z_ in (.16, .47, .78)]; [rbox('Cp', (.08, .08, .50), 'wood', CR, (sx*.76, sy*.66, .48), .02) for sx in (-1, 1) for sy in (-1, 1)]; [star5('Cs', q.choice(['blue', 'goldst', 'pink', 'redst']), q.uniform(.24, .36), CR, (q.uniform(-.55, .55), q.uniform(-.42, .42), .80+.12*(i % 3)), (q.uniform(20, 90), q.uniform(-40, 40), q.uniform(0, 72))) for i in range(13)]; text('SMALL', .24, 'gold', (0, -.685, .39), parent=CR, depth=.012); point('CrL', (2.75, -2.0, 1.4), 22, (1, .6, .5), .3)
# quench barrel
BR = empty('Barrel', (-2.85, -1.75, 0)); [rbox('Stave', (.16, .055, .62), 'wood', BR, (.80*cos(a), .80*sin(a), .62), .02, rot_=(0, 0, np.degrees(a)+90)) for a in np.linspace(0, 2*pi, 17, endpoint=False)]; [tubes('Hoop', [([(.88*cos(a), .88*sin(a), z_) for a in np.linspace(0, 2*pi, 80)], .045)], 'iron', BR, 8) for z_ in (.22, .66, 1.08)]; o = mesh('Water', [(0, 0, 1.10)]+[(.78*cos(a), .78*sin(a), 1.10) for a in ang], [(0, i+1, (i+1) % 160+1) for i in range(160)], 'galaxy', BR, False); uv = o.data.uv_layers.new(name='uv')
for lp in o.data.loops: co = o.data.vertices[lp.vertex_index].co; uv.data[lp.index].uv = (.5+co.x*.6, .5+co.y*.6)
star5('Dip', 'redst', .42, BR, (.18, -.1, 1.28), (30, 14, 20)); tubes('Tg', [([(.2, 0, 1.4), (.5, .5, 2.2), (.55, .75, 2.9)], .04), ([(.3, .05, 1.35), (.62, .5, 2.2), (.75, .7, 2.9)], .04)], 'iron', BR, 9)
# ---- cobbles and the front step with the words
XF = [[] for _ in range(5)]
for j in range(26):
    for i in range(24): x = -6+i*.52+(.26 if j % 2 else 0)+q.uniform(-.05, .05); y = -5.2+j*.36; XF[q.randrange(5)].append(npa([[.50, 0, 0, x], [0, .345, 0, y], [0, 0, .34, -.17+q.uniform(-.03, .03)]]))
[stamp('Cob', *variants[i], npa(XF[i]), 'cobble') for i in range(5)]; mesh('Under', [(-9, -5.3, -.12), (9, -5.3, -.12), (9, 4, -.12), (-9, 4, -.12)], [(0, 1, 2, 3)], 'soleb')
sculpt('Step', lambda p: box(p, (0, 0, 0), (4.8, .32, .62), .05)+fnoise(p, 2.4, 7, 5)*.05+np.abs(fnoise(p, 8, 9, 2))*.02, (-4.9, -.45, -.78), (4.9, .45, .78), .028, 'rock').location = (0, -5.35, -.50); emit('letters', (1., .46, .10), 2.2); t1 = text('STARS ARE HANDMADE', float(q_('TS', .555)), 'letters', (.22, -5.70, float(q_('TZ', -.72))), depth=.05, font='ariblk.ttf', spacing=1.0)
# ---- light
world((.10, .13, .30), .09); studio(.08); point('StarL', S0+V((0, -.75, .55)), 230, (1., .62, .28), .35); point('StarW', S0+V((0, .3, .9)), 130, (1, .55, .22), .3); lamp('GalB', (0, 1.6, 6.4), (0, -2, 3.5), 3.2, 240, (.50, .48, 1.)); lamp('Rim', (4.6, 1.2, 8), (0, 0, 4), 1.2, 520, (.55, .60, 1.)); lamp('RimW', (-4.8, .6, 6.5), (0, 0, 4), 1.2, 420, (1., .45, .22)); lamp('Key', (-4.5, -9, 9.5), (0, -.5, 4.6), 1.6, 330, (1, .86, .74)); lamp('Face', (1.5, -8, 5.5), (0, -.6, 4.7), .8, 60, (.85, .9, 1)); lamp('Step', (0, -10, 2.5), (0, -5.5, -.4), 2.5, 260, (1, .85, .7))
camera((float(q_('CX', .5)), -17.5, float(q_('CZ', 4.6))), (0, 0, float(q_('AZ', 2.86))), float(q_('LENS', 51.5)), fstop=5.6, focus=(0, -1.6, 4)); shoot(bounces=6)
