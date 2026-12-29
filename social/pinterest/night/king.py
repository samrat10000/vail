import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(66); npa = np.array; g = np.random.default_rng(9)
k = pbr('bone', (.62, .54, .40), .55, 0, .4, sub=.05); a = k.noise(2.2, 9, rough=.68); f = k.noise(24, 6, rough=.75); vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = 3.2; wv = k.n('VectorMath', operation='ADD'); nn = k.n('TexNoise'); nn.inputs['Scale'].default_value = 3.; k.l(k.coord(), nn.inputs['Vector']); k.l(k.co, wv.inputs[0]); k.l(nn.outputs['Color'], wv.inputs[1]); k.l(wv.outputs[0], vo.inputs['Vector']); cr = k.math('MULTIPLY', k.ramp(vo.outputs['Distance'], .016, 0), k.ramp(a, .48, .58)); c = k.mix(k.ramp(a, .32, .68), (.66, .58, .44), (.36, .27, .165)); c = k.mix(k.math('MULTIPLY', cavity(k, .16), .85), c, (.055, .034, .020)); c = k.mix(k.math('MULTIPLY', cr, .8), c, (.04, .025, .015)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(k.math('SUBTRACT', 1, cr), .6, .02, k.bump(f, .22, .008, k.bump(a, .35, .05))), k.b.inputs['Normal'])
cloth('red', (.185, .0045, .0070), (.060, .0015, .003), weave=46, r=.72, dirt=.6, sheen=.22); cloth('redin', (.12, .004, .006), (.05, .002, .003), weave=46, r=.8); metal('iron', (.060, .062, .068), scale=2.2, r=.36, tone=(.36, .36, .38)); metal('steel', (.40, .41, .44), scale=3, r=.26); engraved('gold', (.80, .52, .19), (.95, .74, .38), scale=1.35, r=.26, deep=.016, dark=(.05, .02, .006)); metal('goldp', (.84, .56, .21), scale=4, r=.24); engraved('eiron', (.075, .075, .082), (.42, .30, .14), scale=.62, r=.36, deep=.03); stone('slab', (.050, .048, .052), (.12, .115, .12), 1.1, bump=.9); stone('pillar', (.040, .040, .046), (.095, .093, .10), .8, bump=.8); pbr('wax', (.72, .62, .46), .45, 0, .4, sub=.25); emit('flame', (1., .58, .18), 24); emit('ember', (1., .10, .02), 9); pbr('ruby', (.50, .004, .010), .06, 0, .7, coat=1.); pbr('black', (.006, .006, .007), .45); pbr('feather', (.012, .012, .016), .34, 0, .5, sheen=.3); pbr('ermine', (.70, .66, .58), .85, 0, .2, sheen=.4); pbr('ermineb', (.02, .018, .018), .8)
G = empty('King', (0, 0, 1.62)); ST_ = 1.0
def bn(par, a, b, r, mat='bone', knob=1.55, n=18):
    t = np.linspace(0, 1, n); a, b = npa(a, 'f4'), npa(b, 'f4'); L = np.linalg.norm(b-a); w = .20*min(1, .9/L); return tubes('Bone', [(a+(b-a)*t[:, None], r*(1+(knob-1)*(np.exp(-(t/.10)**2)+np.exp(-((1-t)/.10)**2)))*np.sqrt(np.clip(np.minimum(t, 1-t)*22+.25, 0, 1)))], mat, par, 14)
# spine and ribs: a blocky chest, leaning on one elbow
T = empty('Torso', (0, .25, 1.55), (6, 9, 5), G); C_ = empty('Chest', (0, 0, 1.12), (0, 0, 0), T)
for i in range(9): z = -1.05+.235*i; rbox('Vertebra', (.13, .12, .085), 'bone', C_, (0, .24+.05*cos(i*.5), z), .04); [bn(C_, (s*.10, .28, z), (s*.27, .36, z-.04), .035) for s in (-1, 1)]; bn(C_, (0, .32, z), (0, .50, z-.07), .035)
for i in range(4): rbox('Lumbar', (.15, .13, .09), 'bone', C_, (.02*i, .25-.05*i, -1.28-.215*i), .04); [bn(C_, (s*.12, .26-.05*i, -1.28-.215*i), (s*.34, .30-.05*i, -1.30-.215*i), .036) for s in (-1, 1)]
def pelv(p):
    d = path(p, [((.10, .12, .05), .13), ((.42, .10, .28), .10), ((.74, -.02, .34), .085), ((.86, -.20, .12), .075), ((.62, -.34, -.16), .085), ((.22, -.42, -.34), .08), ((.0, -.44, -.36), .07)], .07); d = su(d, path(p, [((.62, -.30, -.16), .09), ((.42, -.10, -.46), .09)], .06), .08); sh = np.maximum(box(p, (.46, .06, .10), (.36, .05, .26), .05), -9); return su(su(d, sh, .08), box(p, (0, .14, -.05), (.17, .10, .28), .08), .07)
sculpt('Pelvis', pelv, (-1.05, -.65, -.65), (1.05, .4, .55), .018, 'bone', C_, sym=True).location = (.08, .02, -2.02)
RB = []
for i in range(7):
    z = .72-.205*i; hx = (.72, .84, .92, .95, .94, .88, .76)[i]; hy = .44; 
    for s in (-1, 1):
        t = np.linspace(.0, 1, 40); an = pi/2-t*pi*(.93 if i < 5 else .70); c_, s_ = np.cos(an), np.sin(an); kk = (np.abs(c_)**3.4+np.abs(s_)**3.4)**(-1/3.4); RB.append((np.column_stack([s*np.maximum(kk*c_*hx, .03), kk*s_*hy, z-.30*np.sin(np.clip(t, 0, 1)*pi*.75)*.9+.06*t]), .050*(1-.35*np.abs(t-.35))*np.sqrt(np.clip(np.minimum(t, 1-t)*26+.02, 0, 1))))
tubes('Ribs', RB, 'bone', C_, 10); sculpt('Sternum', lambda p: su(box(p, (0, -.46, .28), (.105, .055, .46), .05), box(p, (0, -.46, .62), (.20, .055, .10), .05), .06), (-.3, -.6, -.3), (.3, -.35, .85), .014, 'bone', C_); [tubes('Clavicle', [(spline([(s*.08, -.46, .70), (s*.45, -.47, .80), (s*.80, -.25, .84), (s*1.10, -.02, .84)], 30), .052)], 'bone', C_, 12) for s in (-1, 1)]; [sculpt('Scapula', lambda p: box(p, (0, 0, 0), (.30, .045, .34), .04)+.02*fnoise(p, 4, 2, 2), (-.45, -.15, -.5), (.45, .15, .5), .02, 'bone', C_).__setattr__('location', (s*.72, .42, .42)) for s in (-1, 1)]
o = sculpt('Heart', lambda p: ell(p, (0, 0, 0), (.13, .11, .16))+.03*fnoise(p, 9, 2, 2), (-.25,)*3, (.25,)*3, .012, 'ember', C_); o.location = (.14, .06, .10); point('Heart glow', (0, 0, 0), 1, (1, .1, .02)).parent = C_; bpy.data.objects['Heart glow'].location = (.12, -.10, .16); bpy.data.objects['Heart glow'].data.energy = 14
# skull
H = empty('Head', (0, -.10, 1.10), (6, -4, 8), C_); HB = empty('Skull', (0, -.05, .56), (0, 0, 0), H); [rbox('Neck', (.12, .11, .07), 'bone', H, (0, .12, z), .035) for z in (-.24, -.08, .08)]
def skull(p):
    d = box(p, (0, .05, .10), (.62, .60, .50), .20); d = su(d, box(p, (0, -.10, -.32), (.46, .46, .17), .10), .10); d = su(d, path(p, [((.10, -.55, .19), .07), ((.34, -.57, .23), .085), ((.58, -.38, .15), .07)], .05), .06); d = su(d, path(p, [((.30, -.52, -.24), .07), ((.52, -.42, -.12), .08), ((.62, -.10, -.06), .05)], .05), .05)
    d = sd(d, ell(p, (.265, -.60, .00), (.175, .26, .155)), .04); d = sd(d, ell(p, (.055, -.62, -.235), (.055, .18, .085)), .025); d = sd(d, box(p, (.62, -.12, -.36), (.12, .26, .14), .06), .05); return d+.010*fnoise(p, 5, 3, 3)
sculpt('Skull', skull, (-.85, -.85, -.65), (.85, .85, .8), .0115, 'bone', HB, sym=True); [rivets([(s*.262, -.43, .01)], [(0, -1, 0)], .055, 'ember', HB) for s in (-1, 1)]; [point('Eye', tuple(HB.matrix_basis@V((0, 0, 0))), .1, (1, .1, .02)) for s in ()]
def tooth(x, z, h, y, up): return rbox('Tooth', (.040, .045, h), 'bone', HB, (x, y, z), .016, rot_=(q.uniform(-3, 3), q.uniform(-4, 4), x*30))
for i in range(9): x = -.36+.09*i; y = -.535+.16*(x/.40)**2*.7; tooth(x, -.475, .060*q.uniform(.85, 1.1), y, 1); tooth(x, -.598, .055*q.uniform(.85, 1.1), y+.015, 0)
sculpt('Jaw', lambda p: su(np.maximum(box(p, (0, -.10, -.72), (.45, .45, .115), .08), -box(p, (0, .12, -.70), (.32, .44, .4), .1)), path(p, [((.44, .16, -.70), .08), ((.50, .22, -.36), .06)], .04), .05), (-.65, -.7, -.9), (.65, .5, -.2), .013, 'bone', HB, sym=True)
# crown: engraved, leaning a little
CW = empty('Crown', (0, .02, .60), (-5, 7, 0), HB); t = np.linspace(0, 1, 260, endpoint=False); x, y = rrect(t, .665, .645, 5.); pk = .34+.44*np.abs(np.cos(t*pi*8))**2.2*(1+.38*np.exp(-((t-.75)/.05)**2)+.0); chips = pk*(1-.55*np.exp(-((t-.83)/.012)**2)); n = len(t); lv = np.linspace(0, 1, 26); v = np.concatenate([np.column_stack([x*(1+.10*l), y*(1+.10*l), chips*l]) for l in lv]); o = mesh('Crown', v, npa([(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(25) for i in range(n)]), 'gold', CW); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .045
rim(.690, .670, .03, .038, 'goldp', CW, 5.); rim(.700, .680, .20, .018, 'goldp', CW, 5.); tubes('Crown edge', [(np.vstack([np.column_stack([x*1.10, y*1.10, chips]), [[x[0]*1.10, y[0]*1.10, chips[0]]]]), .017)], 'goldp', CW, 8)
for i in range(8): j = int((i/8+.0)*n) % n; xx, yy_, zz = x[j]*1.10, y[j]*1.10, chips[j]; tubes('Crown pearl', [([(xx, yy_, zz-.02+.055*(1-cos(a_))) for a_ in np.linspace(0, pi, 14)], [max(.001, .055*sin(a_)) for a_ in np.linspace(0, pi, 14)])], 'goldp', CW, 16); jj = int((i/8+1/16)*n) % n; nr = V((x[jj], y[jj], 0)).normalized(); rivets([(x[jj]*1.02, y[jj]*1.02, .115)], [tuple(nr)], .062, 'ruby', CW); rivets([(x[j]*1.02, y[j]*1.02, .115)], [tuple(V((x[j], y[j], 0)).normalized())], .035, 'goldp', CW)
# arms of bone
def arm(a, h, pole, hand): a = V(a); u, l = ik('Arm', a, h, 1.12, 1.15, pole, G); bn(u, (0, 0, 0), (0, 0, -1.10), .078, n=30); bn(l, (-.055, 0, -.02), (-.075, 0, -1.02), .050); bn(l, (.055, .02, -.02), (.085, .0, -1.04), .042); [rim(.20, .20, z, r, 'goldp', l, 2.6) for z, r in ((-.80, .030), (-.90, .018))]; tubes('Bracer', [([(0, 0, -.62), (0, 0, -.80)], .19)], 'gold', l, 40); return u, l
bpy.context.view_layer.update(); WG = lambda e, p: G.matrix_world.inverted()@(e.matrix_world@V(p)); sR, sL = WG(C_, (-1.12, 0, .84)), WG(C_, (1.12, 0, .84))
chin = WG(HB, (-.50, -.30, -.98)); u, l = arm(sR, chin+V((-.04, -.05, -.10)), (-1.3, -.5, -1.2), 0); uL, lL = arm(sL, (1.95, -1.62, 2.22), (1.3, .5, -.4), 1)
def hand(p, d, front, sg, curl):
    e = orient(empty('Hand', parent=G), p, d, front)
    for i in range(6): rbox('Carpal', (.045, .04, .04), 'bone', e, (-.08+.08*(i % 3), 0, -.02-.075*(i//3)), .02)
    for i in range(4):
        x = (-.135+.09*i)*sg; p0 = V((x*.7, 0, -.13)); ang = 0
        for j, (L, r) in enumerate(((.24, .030), (.17, .027), (.12, .024), (.09, .020))): ang += D(curl[j]); p1 = p0+V((x*.10 if j == 0 else 0, -sin(ang)*L, -cos(ang)*L)); bn(e, p0, p1, r, knob=1.45, n=14); p0 = p1
    p0 = V((-.13*sg, -.02, -.06)); [(bn(e, p0, p0+V(dv), .030, n=12), p0 := p0+V(dv)) if 0 else None for dv in ()]
    for dv in ((-.12*sg, -.10, -.10), (-.05*sg, -.13, -.09), (.03*sg, -.10, -.07)): bn(e, p0, p0+V(dv), .029, n=12); p0 = p0+V(dv)
    return e
hand(chin+V((-.02, -.04, -.06)), (.25, .10, 1), (1, .2, -.1), -1, (12, 62, 74, 40)); hand((1.95, -1.66, 2.20), (0, -.35, -1), (-.2, -1, .3) if 0 else (0, 1, -.35), 1, (8, 38, 40, 28))
# greatsword under the left hand
SW = empty('Sword', (1.95, -1.98, 1.86), (0, 0, 0), G); SW.rotation_euler = (D(3), D(-2), D(8)); BL = 3.05; z = np.linspace(-.30, -BL, 60); w = np.where(z > -BL+.5, .165-.02*(z+.3)/-BL, .155*((z+BL)/.5)**.7+.001); w = np.maximum(w+.006*np.sin(z*37)*np.sin(z*11), .001); pr = [(-1, 0), (-.72, .45), (-.20, .55), (0, .34), (.20, .55), (.72, .45), (1, 0), (.72, -.45), (.20, -.55), (0, -.34), (-.20, -.55), (-.72, -.45)]; v = [(px*wi, py*.055*min(1, wi/.10), zi) for zi, wi in zip(z, w) for px, py in pr]; mesh('Blade', v, npa([(j*12+i, j*12+(i+1) % 12, (j+1)*12+(i+1) % 12, (j+1)*12+i) for j in range(59) for i in range(12)]), 'steel', SW, False)
rbox('Guard', (.58, .065, .055), 'gold', SW, (0, 0, -.25), .03); [rbox('Guard end', (.075, .085, .085), 'goldp', SW, (s*.58, 0, -.25), .03) for s in (-1, 1)]; rivets([(0, -.07, -.25)], [(0, -1, 0)], .055, 'ruby', SW); tubes('Grip', [([(0, 0, zz) for zz in np.linspace(-.20, .26, 40)], .050+.006*np.sign(np.sin(np.arange(40)*1.4)))], 'black', SW, 14); rivets([(0, 0, .26)], [(0, 0, 1)], .10, 'goldp', SW); tubes('Pommel', [([(0, 0, .25), (0, 0, .30), (0, 0, .38), (0, 0, .42)], [.05, .10, .10, .04])], 'goldp', SW, 20)
# ---------------------------------------------------------------- robe over the knees, running down the steps
SY = [(-1.55, 1.62), (-2.75, 1.22), (-3.85, .82), (-4.95, .42), (-6.05, .02)]
def ground(y):
    h = 1.62
    for yy, zz in SY: h = np.where(y < yy, zz, h) if isinstance(y, np.ndarray) else (zz if y < yy else h)
    return h
def smoothg(y, w=.10):   # cloth lies on the stairs with soft corners
    h = 1.62
    for (yy, zz), up in zip(SY, [1.62]+[z for _, z in SY[:-1]]): h = h+(zz-up)/(1+np.exp((y-yy+.05)/w*2.2))
    return h
def robe(u, v):
    x = (u-.5)*2; d = v*9.0   # travel: lap, knees, shins, steps
    P_ = [(.0, .10, 2.72), (.9, -.75, 2.86), (1.75, -1.52, 2.74), (2.25, -1.86, 2.30), (3.1, -2.12, 1.66), (3.75, -2.55, 1.35)]
    if d < 3.75: i = max(j for j in range(5) if d >= P_[j][0]); t = (d-P_[i][0])/(P_[i+1][0]-P_[i][0]); y = P_[i][1]+(P_[i+1][1]-P_[i][1])*t; z = P_[i][2]+(P_[i+1][2]-P_[i][2])*t; z += .0
    else: y = -2.55-(d-3.75)*.86; z = smoothg(y)+.05
    wd = 1.12+.10*d if d < 2.2 else 1.34+(d-2.2)*.30; kn = np.exp(-((abs(x)-.50)/.30)**2); lap = np.clip(1-abs(d-1.6)/2.2, 0, 1); z += lap*(kn*.34-.20)+(-.5*lap*max(0, abs(x)-.82)**1.*4 if d < 3 else 0); fo = np.clip((d-1.2)/3., 0, 1); z += fo*(.070*sin(x*14+.5*sin(d*.9))+.030*sin(x*31-d*.5+2))*(1.0 if d > 3.4 else .9); y2 = y-fo*(.10*sin(x*14+.5*sin(d*.9))*(1 if d < 3.75 else .15)); xx = x*wd+.07*sin(d*1.9+x*3)*fo+.10*sin(d*.8)*fo; 
    if d > 3.75: z = max(z, float(ground(y2))+.03+.03*(.5+.5*sin(x*17+d)))
    return (xx, y2, z-1.62)
def srf(nu, nv, off): 
    A_ = npa([[robe(i/(nu-1), j/(nv-1)) for i in range(nu)] for j in range(nv)], 'f4'); return A_
R1 = srf(230, 420, 0)
for _ in range(3): R1[1:-1, 1:-1] = R1[1:-1, 1:-1]*.5+(R1[:-2, 1:-1]+R1[2:, 1:-1]+R1[1:-1, :-2]+R1[1:-1, 2:])*.125
nv_, nu_ = R1.shape[:2]; o = mesh('Robe', R1.reshape(-1, 3), npa([(j*nu_+i, j*nu_+i+1, (j+1)*nu_+i+1, (j+1)*nu_+i) for j in range(nv_-1) for i in range(nu_-1)]), 'red', G); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .05; m.offset = 1.
Nr = np.cross(np.gradient(R1, axis=1), np.gradient(R1, axis=0)); Nr /= np.linalg.norm(Nr, axis=-1)[..., None]+1e-9; Nr *= np.sign(Nr[..., 2:3]+1e-6-Nr[..., 1:2]*.5)
def on(i, j, off=.035): i = np.clip(i, 0, nu_-1.001); j = np.clip(j, 0, nv_-1.001); i0, j0 = int(i), int(j); fi, fj = i-i0, j-j0; L = lambda A_: (A_[j0, i0]*(1-fi)+A_[j0, i0+1]*fi)*(1-fj)+(A_[j0+1, i0]*(1-fi)+A_[j0+1, i0+1]*fi)*fj; return L(R1)+L(Nr)*off
# gold borders and embroidered crowns, suns
for i in (5, 22, 224, 207): tubes('Border', [([on(i, j, .03) for j in np.linspace(20, nv_-6, 420)], .016)], 'goldp', G, 6)
E = []
for sd_ in (13.5, 215.5):
    cl = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(R1[:, int(sd_)], axis=0), axis=1))]); at = lambda q_: float(np.interp(q_, cl, np.arange(nv_)))
    for s0 in np.arange(at.__call__(0)*0+cl[40], cl[-14], .46):
        E.append(([on(sd_+x_, at(s0+z_), .032) for x_, z_ in [(5*(1-abs(1-2*((t+.0) % 1)))*(1 if t < 1 else -1)*1., .19*cos(pi*t)) for t in np.linspace(0, 2, 41)]], .009)); E.append(([on(sd_+2.0*cos(a_), at(s0+.055*sin(a_)), .034) for a_ in np.linspace(0, 6.3, 16)], .010))
for jj, j0 in enumerate(np.arange(176, nv_-22, 30)):
    for ii in range(5):
        i0 = 42+36*ii+(18 if jj % 2 else 0); 
        if i0 > 0: continue
        cr_ = [(-6, 3), (-7, -3.6), (-3.2, .2), (0, -5.2), (3.2, .2), (7, -3.6), (6, 3), (-6, 3)]; pt = []; [pt.extend([(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t) for t in np.linspace(0, 1, 6)]) for a, b in zip(cr_[:-1], cr_[1:])]; E.append(([on(i0+x_*.9, j0+y_*1.0, .032) for x_, y_ in pt], .010)); E.append(([on(i0-5.4+10.8*t, j0+4.6, .032) for t in np.linspace(0, 1, 8)], .010))
tubes('Embroidery', E, 'goldp', G, 6)
# mantle of ermine on the shoulders and red sleeves hanging behind
MF, MB = [], []
for _ in range(15000):
    a = g.uniform(-.25*pi, 1.25*pi); s_ = g.random(); hx, hy = 1.12+.42*s_, .50+.24*s_; x_, y_ = cos(a)*hx, sin(a)*hy+.12; z_ = 1.02-.10*abs(cos(a))-.55*s_**1.5; d = npa([cos(a)*.5, sin(a)*.5, -.55])+g.normal(size=3)*.22; l_ = g.uniform(.10, .19); p0 = npa([x_, y_, z_]); tail_ = (np.abs(((a*7) % 1)-.5) < .09) and .35 < s_ < .8 and False; (MB if tail_ else MF).append(([p0, p0+d*l_*.5, p0+d*l_+npa([0, 0, -.03])], [.009, .007, .0012]))
tubes('Ermine', MF, 'ermine', C_, 4); tl = [(a, s_) for s_ in (.35, .72) for a in np.arange(-.70, 3.9, .30)]; tubes('Ermine tails', [([(cos(a+s_)*(1.17+.42*s_), sin(a+s_)*(.55+.24*s_)+.12, 1.04-.10*abs(cos(a+s_))-.55*s_**1.5), (cos(a+s_)*(1.24+.42*s_), sin(a+s_)*(.62+.24*s_)+.12, .90-.10*abs(cos(a+s_))-.55*s_**1.5)], [.030, .010]) for a, s_ in tl], 'ermineb', C_, 8); sculpt('Mantle core', lambda p: np.maximum(np.maximum(box(p, (0, .12, .76), (1.16, .46, .22), .20), -box(p, (0, -.45, .7), (.62, .52, .6), .2)), -9), (-1.6, -.7, .3), (1.6, 1., 1.2), .03, 'red', C_)
def cape(u, v): x = (u-.5)*2; return (x*(1.42+.95*v)+.05*sin(x*15+v*4)*v, .72+.30*v-.35*abs(x)**3+.10*sin(x*15+v*2)*v, .92-3.0*v)
drape('Cape', cape, 180, 90, 'red', C_, .04); tubes('Mantle chain ends', [(spline([(s*.62, -.56, .72), (s*.70, -.44, .84), (s*.66, -.12, .98), (s*.52, .20, 1.02)], 24), .024) for s in (-1, 1)], 'goldp', C_, 8); tubes('Mantle chain', [([(x_, -.56-.08*(1-(x_/.62)**2), .72-.36*(1-(x_/.62)**2)) for x_ in np.linspace(-.62, .62, 60)], .024)], 'goldp', C_, 8); rivets([(0, -.68, .33)], [(0, -1, 0)], .10, 'goldp', C_); rivets([(0, -.76, .33)], [(0, -1, 0)], .065, 'ruby', C_)
# sleeves: short torn red cloth on the upper arms
for e in (u, uL):
    def sl(uu, v): a = uu*2*pi; r_ = .30+.13*v+.03*sin(a*7+v*3); return (r_*cos(a), r_*sin(a), .16-.86*v-(.10*abs(sin(a*4.5))+.05*sin(a*17))*v**3)
    drape('Sleeve', sl, 140, 40, 'red', e, .025); tubes('Sleeve hem', [([npa(sl(t_, 1.))*npa([1.01, 1.01, 1]) for t_ in np.linspace(0, 1, 141)], .014)], 'goldp', e, 6)
# ---------------------------------------------------------------- the throne
TH = empty('Throne', (0, .95, 1.62)); rbox('Seat', (1.72, 1.35, .30), 'eiron', TH, (0, -.62, 1.08-.32), .08); rbox('Seat base', (1.60, 1.22, .42), 'iron', TH, (0, -.62, .34), .06); [rbox('Seat rim', (1.76, 1.39, .035), 'goldp', TH, (0, -.62, z), .02) for z in (.47, 1.055)]
def arch(p, w, h, d): x_, z_ = np.abs(p[..., 0]), p[..., 2]; c0 = w*.75; R = w+c0; top_ = np.hypot(x_+c0, np.maximum(z_-h, 0))-R; return np.maximum(np.maximum(np.where(z_ > h, top_, x_-w), np.abs(p[..., 1])-d), -z_-.0)
def back(p): d = arch(p, 1.62, 3.4, .20); d = sd(d, arch(p-npa([0, -.20, .55], 'f4'), 1.30, 2.85, .12), .02); return d
sculpt('Back', back, (-1.8, -.35, -.05), (1.8, .35, 6.6), .028, 'iron', TH, sym=True); sculpt('Back panel', lambda p: arch(p, 1.34, 2.9, .06), (-1.5, -.12, -.05), (1.5, .12, 6.0), .03, 'eiron', TH, sym=True).location = (0, -.05, .5)
def archline(w, h, n=80): c0 = w*.75; R = w+c0; zt = h+math.sqrt(R*R-c0*c0); an = np.linspace(0, math.acos(c0/R), n//2); r_ = [(R*cos(a)-c0, h+R*sin(a)) for a in an]; return [(-w, 0)]+[(-x_, z_) for x_, z_ in r_]+[(x_, z_) for x_, z_ in r_[::-1]]+[(w, 0)], zt
for w_, h_, y_, r_, z0 in ((1.62, 3.4, -.20, .050, 0), (1.32, 2.87, -.24, .030, .53), (1.18, 2.72, -.13, .016, .60)): L_, zt = archline(w_, h_); tubes('Arch rim', [([(x_, y_, z_+z0) for x_, z_ in L_], r_)], 'goldp', TH, 10)
L_, zt = archline(1.62, 3.4); cf = []; pts = npa([(x_, z_) for x_, z_ in L_]); pts = spline(np.column_stack([pts, pts[:, :1]*0]), 60)[:, :2]
for i in range(6, 54, 1):   # crockets: iron thorns all along the arch
    t_ = pts[i+1]-pts[i-1]; n_ = npa([-t_[1], t_[0]]); n_ /= np.linalg.norm(n_); c0 = npa([0, 2.6]); n_ = n_ if n_@(pts[i]-c0) > 0 else -n_; ln = .30+.34*(i % 3 == 0)+.55*np.exp(-((i-29.5)/2.)**2); p0 = pts[i]; p2 = p0+n_*ln+npa([0, .10]); cf.append(([(p0[0], 0, p0[1]), ((p0+n_*ln*.5)[0], -.02, (p0+n_*ln*.5)[1]), (p2[0], 0, p2[1])], [.058, .036, .003]))
tubes('Thorns', cf, 'iron', TH, 8)
for s in (-1, 1):
    rbox('Post', (.17, .17, 2.05), 'iron', TH, (s*1.80, -.05, 2.05), .04); [rbox('Post ring', (.21, .21, .05), 'goldp', TH, (s*1.80, -.05, z), .02) for z in (.15, 1.2, 2.6, 4.05)]; tubes('Spire', [([(s*1.80, -.05, 4.1), (s*1.80, -.05, 4.35), (s*1.80, -.05, 5.5)], [.17, .13, .004])], 'iron', TH, 4); rbox('Arm', (.20, 1.05, .11), 'iron', TH, (s*1.62, -.95, 1.95), .05); rbox('Arm pad', (.15, .95, .05), 'red', TH, (s*1.62, -.95, 2.07), .04); [rbox('Arm post', (.12, .12, .45), 'eiron', TH, (s*1.62, y_, 1.42), .03) for y_ in (-1.85, -.4)]
    sk = empty('Arm skull', (s*1.62, -2.05, 1.98), (0, 0, 0), TH); sk.scale = (.42,)*3; sculpt('Arm skull', skull, (-.85, -.85, -.65), (.85, .85, .8), .03, 'goldp', sk, sym=True)
    ch = spline([(s*1.80, -.15, 4.0), (s*2.35, -.25, 2.9), (s*2.75, -.4, 2.75), (s*3.3, -.2, 3.6), (s*3.9, 0, 5.4)], 420); L_c = np.linspace(0, 419, 62).astype(int); it = []
    for i, ii in enumerate(L_c[:-1]): c_, t_ = ch[ii], ch[ii+1]-ch[ii]; t_ = t_/np.linalg.norm(t_); w1 = np.cross(t_, (0, 1, 0)); w1 /= np.linalg.norm(w1); w2 = np.cross(t_, w1); w = w1 if i % 2 else w2; a = np.linspace(0, 2*pi, 22); it.append((c_+np.outer(np.cos(a)*.065, w)+np.outer(np.sin(a)*.115, t_), .022))
    tubes('Chain', it, 'iron', TH, 7)
# steps, candles
for i, (yy, zz) in enumerate([(.0, 1.62)]+SY): w = 5.6; rbox('Step', (w, 4.0, .20), 'slab', None, (0, (yy if i else 0)+(4.0 if i else 2.45), zz-.20), .045, 3)
rbox('Floor', (12, 6, .2), 'slab', None, (0, -9, -.19), .02, 2); rbox('Dais', (5.6, 4., .20), 'slab', None, (0, 2.45, 1.42), .045, 3); cn, dr, fl = [], [], []
def candle(x_, y_, z_, h, r): cn.append(([(x_, y_, z_), (x_, y_, z_+h), (x_, y_, z_+h), (x_, y_, z_+h-.03)], [r*1.12, r, r*.75, .001])); fl.append((x_, y_, z_+h+.03)); [dr.append(([(x_+r*cos(a), y_+r*sin(a), z_+h-.01), (x_+r*1.08*cos(a), y_+r*1.08*sin(a), z_+h*(1-ln))], [.022, .012])) for a, ln in [(g.uniform(0, 6.3), g.uniform(.2, .8)) for _ in range(7)]]
for i, (yy, zz) in enumerate([(-.2, 1.62)]+SY[:-1]):
    for s in (-1, 1):
        for _ in range(9 if i else 7): x_ = s*g.uniform(2.35+.10*i, 3.6+.12*i); candle(x_, yy-.25-g.uniform(.05, .65) if i else g.uniform(-1.2, .6), zz, g.uniform(.16, .75), g.uniform(.055, .10))
for s in (-1, 1): [candle(s*x_, y_, .02, h, r) for x_, y_, h, r in ((2.95, -6.6, .55, .12), (3.35, -6.9, .85, .13), (2.65, -7.0, .30, .11), (3.05, -7.4, .42, .12), (3.75, -6.5, .6, .11))]
tubes('Candles', cn, 'wax', None, 20); tubes('Wax drips', dr, 'wax', None, 8); tubes('Flames', [([(x_, y_, z_), (x_, y_, z_+.035), (x_+.004, y_, z_+.075), (x_+.010, y_, z_+.155)], [.008, .022, .018, .001]) for x_, y_, z_ in fl], 'flame', None, 10); tubes('Wicks', [([(x_, y_, z_-.05), (x_, y_, z_+.02)], .006) for x_, y_, z_ in fl], 'black', None, 5)
for i, (x_, y_, z_) in enumerate(fl): 
    if i % 4 == 0: l_ = point('Candle', (x_, y_-.02, z_+.12), 9, (1, .52, .20), .06); l_.visible_glossy = False
metal('rust', (.30, .27, .25), scale=3, r=.42, rust=(.22, .075, .025)); wd = metal('worn', (.52, .52, .54), scale=3, r=.30, rust=(.18, .07, .03)); cloth('ragb', (.05, .07, .12), weave=60); cloth('ragw', (.38, .34, .27), weave=60)
def stuck(x_, y_, s, rx, ry, rz, kind, blade='worn', cut=1.):
    z0 = float(smoothg(npa([y_]))[0]) if True else 0; e = empty('Stuck', (x_, y_, z0-.12), (rx, ry, rz)); e.scale = (s,)*3; L = 2.1*cut; zz = np.linspace(0, L, 50); w = .105+.018*zz/2.1+.004*np.sin(zz*31)*np.sin(zz*13); v = [(px*wi, py*.040, zi) for zi, wi in zip(zz, w) for px, py in pr]; mesh('Stuck blade', v, npa([(j*12+i, j*12+(i+1) % 12, (j+1)*12+(i+1) % 12, (j+1)*12+i) for j in range(49) for i in range(12)]), blade, e, False)
    if kind == 0: rbox('Guard', (.40, .055, .045), 'goldp', e, (0, 0, L+.03), .02); tubes('Grip', [([(0, 0, L+a) for a in np.linspace(.06, .46, 30)], .040+.005*np.sign(np.sin(np.arange(30)*1.4)))], 'black', e, 12); tubes('Pommel', [([(0, 0, L+.45), (0, 0, L+.50), (0, 0, L+.58), (0, 0, L+.62)], [.04, .08, .08, .03])], 'goldp', e, 16)
    elif kind == 1: tubes('Guard', [(spline([(-.42, 0, L+.20), (-.30, 0, L+.05), (0, 0, L), (.30, 0, L+.05), (.42, 0, L+.20)], 40), .042)], 'rust', e, 12); tubes('Grip', [([(0, 0, L+a) for a in np.linspace(.03, .55, 30)], .040+.005*np.sign(np.sin(np.arange(30)*1.4)))], 'black', e, 12); tubes('Ring', [([(.09*cos(a), 0, L+.64+.09*sin(a)) for a in np.linspace(0, 6.3, 30)], .024)], 'rust', e, 8)
    else: tubes('Round guard', [([(0, 0, L-.02), (0, 0, L-.02), (0, 0, L+.03), (0, 0, L+.03)], [.001, .20, .20, .001])], 'gold', e, 40); tubes('Grip', [([(0, 0, L+a) for a in np.linspace(.03, .62, 40)], .045+.005*np.sign(np.sin(np.arange(40)*1.9)))], 'ragb', e, 12)
    return e, L
for a in ((-1.05, -3.35, .80, -6, -9, 20, 0), (1.18, -3.75, .92, 5, 11, -14, 1, 'rust'), (-1.95, -4.65, .95, -9, 8, -10, 2), (.42, -5.15, .72, -5, -13, 30, 1), (2.25, -5.45, .98, -4, -6, 16, 0, 'rust'), (-.62, -5.85, .90, 6, 9, -22, 0), (1.35, -6.75, .82, -7, 7, 12, 2, 'worn'), (-2.35, -6.65, .85, 4, -10, 15, 1, 'rust')): e, L = stuck(*a)
[drape('Rag', lambda u, v, s=s: (.10*sin(u*6.28)+(.10+.10*v)*(u-.5)*2+.10*v, -.06-.03*sin(u*9+v*5), 1.92-.55*v+.05*sin(u*11)*v), 24, 20, 'ragw' if s else 'ragb', [o for o in bpy.data.objects if o.name.startswith('Stuck') and o.data is None][i_], .012) for i_, s in ((1, 1), (5, 0))]
# a crow on the arm of the throne
CR = empty('Crow', (-1.62, -1.35, 1.62+2.12), (0, 0, -35)); CR.scale = (.86,)*3; CR.location = (-1.62, -1.02, 1.62+2.13)
sculpt('Crow', lambda p: su(su(box(p, (0, .05, .34), (.17, .34, .19), .13, rot('X', -24)), box(p, (0, -.30, .68), (.145, .16, .14), .09), .10), box(p, (0, .55, .20), (.10, .28, .035), .03, rot('X', -20)), .06), (-.4, -.7, 0), (.4, 1., 1.), .016, 'feather', CR); tubes('Beak', [([(0, -.44, .68), (0, -.58, .665), (0, -.72, .61)], [.055, .040, .003])], 'black', CR, 8); rivets([(s*.148, -.36, .72) for s in (-1, 1)], [(s, 0, 0) for s in (-1, 1)], .024, 'ember', CR); tubes('Crow legs', [([(s*.07, .02, .18), (s*.07, -.02, .0), (s*.07, -.14, .0)], .014) for s in (-1, 1)], 'black', CR, 6)
fe = [([(s*.18, -.12+.10*j, .48-.05*i), (s*(.20+.01*i), .12+.10*j, .36-.05*i), (s*.15, .40+.09*j, .20-.05*i)], [.030, .038, .004]) for s in (-1, 1) for i in range(4) for j in range(4)]; tubes('Crow feathers', fe, 'feather', CR, 6)
# ---------------------------------------------------------------- hall: pillars and a tall window
for s in (-1, 1):
    for y_, x_ in ((3.2, 4.6), (7.5, 5.0)):
        [tubes('Shaft', [([(s*x_+.42*cos(a), y_+.42*sin(a), 0), (s*x_+.42*cos(a), y_+.42*sin(a), 16)], .20)], 'pillar', None, 16) for a in np.arange(0, 6.2, pi/3)]; [rbox('Base', (.85, .85, .16), 'pillar', None, (s*x_, y_, z), .05) for z in (.4, 1.75)]
emit('glass', (.50, .58, .72), 1.0); k = emit('glass', (.5, .58, .72), 1.); em = [n for n in k.t.nodes if n.type == 'EMISSION'][0]; vo = k.n('TexVoronoi'); vo.inputs['Scale'].default_value = 2.2; k.l(k.coord(), vo.inputs['Vector']); sp = k.n('SeparateColor'); k.l(vo.outputs['Color'], sp.inputs[0]); ve = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); ve.inputs['Scale'].default_value = 2.2; k.l(k.co, ve.inputs['Vector']); c = k.mix(sp.outputs[0], (.30, .37, .48), (.78, .82, .86)); c = k.mix(k.ramp(sp.outputs[1], .86, .88), c, (.75, .06, .05)); c = k.mix(k.ramp(ve.outputs['Distance'], .035, .018), c, (.004, .004, .005)); c = k.mix(k.ramp(k.noise(.35, 6), .35, .7), c, (.12, .15, .20)); k.l(c, em.inputs[0]); em.inputs[1].default_value = .55
WN = empty('Window', (0, 11.5, 1.0)); L_, zt = archline(4.1, 7.2, 160); mesh('Glass', [(x_, .1, z_) for x_, z_ in L_], [tuple(range(len(L_)))], 'glass', WN, False); tubes('Window rim', [([(x_, 0, z_) for x_, z_ in L_], .20)], 'pillar', WN, 10); tr_ = []
for x0 in (-2.05, 0, 2.05): tr_.append(([(x0, 0, 0), (x0, 0, 8.2)], .085))
for x0 in (-3.08, -1.03, 1.03, 3.08): L2, _ = archline(1.02, 5.4, 60); tr_.append(([(x0+x_, 0, z_) for x_, z_ in L2], .070)); tr_.append(([(x0+.62*cos(a), 0, 7.45+.62*sin(a)) for a in np.linspace(0, 6.3, 50)], .06))
tr_ += [([(R*cos(a), 0, 10.2+R*sin(a)) for a in np.linspace(0, 6.3, 80)], .09) for R in (1.55, .55)]+[([(.55*cos(a), 0, 10.2+.55*sin(a)), (1.55*cos(a), 0, 10.2+1.55*sin(a))], .055) for a in np.arange(12)*pi/6]; tubes('Tracery', tr_, 'pillar', WN, 10); mesh('Wall', [(-14, 11.9, -2), (14, 11.9, -2), (14, 11.9, 22), (-14, 11.9, 22)], [(0, 1, 2, 3)], 'pillar', None, False)
tubes('Embers', [([p, p+npa([.004, 0, .02])], .0055) for p in g.uniform((-4, -7, .5), (4, 2, 9), (160, 3))], 'ember', None, 5)
world((.20, .24, .32), .16); studio(.55, (1, .62, .32), (.45, .58, .85)); lamp('Window light', (0, 10.5, 9), (0, 0, 4.5), 5, 1500, (.62, .74, 1)); lamp('Key', (-4.2, -8.5, 9.5), (0, -.6, 4.6), 1.4, 900, (1, .82, .62)); lamp('Fill', (6.5, -9, 5), (0, -1, 3.6), 3, 260, (.55, .66, 1)); lamp('Rim L', (-5, 4, 8.5), (0, 0, 5), 1.2, 650, (.60, .72, 1)); lamp('Rim R', (5, 4, 8.5), (0, 0, 5), 1.2, 650, (.60, .72, 1)); lamp('Robe', (2.5, -12, 5), (0, -5, .8), 2, 260, (1, .75, .6))
camera((0, -20.5, 3.35), (0, 0, 4.02), 58, fstop=4, focus=(0, -.8, 5.3)); shoot()
