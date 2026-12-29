import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py', 'flora.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(17)
# ---- lacquer, jade, cord, gold
def lacquer(name, c, c2, r=.16):
    k = pbr(name, c, r, 0, .5, coat=1.); B = k.b.inputs; a = k.noise(2.5, 8, rough=.66); f = k.noise(22, 6, rough=.75); col = k.mix(k.ramp(a, .32, .7), c, c2); e = k.math('MULTIPLY', k.edge(.012), k.ramp(f, .40, .58)); col = k.mix(k.math('MULTIPLY', e, .85), col, (.62, .40, .16)); col = k.mix(k.math('MULTIPLY', cavity(k, .08), .85), col, tuple(x*.12 for x in c)); k.l(col, B['Base Color']); k.l(k.math('ADD', r, k.math('MULTIPLY', k.ramp(f, .45, .70), .22)), B['Roughness']); k.l(k.bump(f, .10, .004, k.bump(a, .15, .03)), B['Normal']); return k
lacquer('black', (.010, .013, .013), (.022, .026, .026)); lacquer('green', (.006, .070, .050), (.012, .120, .080))
k = pbr('jade', (.05, .33, .22), .16, 0, .55, coat=.6, sub=.45); B = k.b.inputs; B['Subsurface Radius'].default_value = (.06, .20, .12); B['Subsurface Scale'].default_value = .16; a, b = k.noise(1.6, 9, rough=.62), k.noise(6, 8, rough=.7); c = k.mix(k.ramp(a, .32, .68), (.015, .17, .105), (.13, .46, .30)); c = k.mix(k.math('MULTIPLY', k.ramp(b, .55, .72), .6), c, (.42, .66, .50)); vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = 1.3; w = k.n('VectorMath', operation='ADD'); nn = k.n('TexNoise'); nn.inputs['Scale'].default_value = 1.8; nn.inputs['Detail'].default_value = 8; k.l(k.coord(), nn.inputs['Vector']); k.l(k.co, w.inputs[0]); k.l(nn.outputs['Color'], w.inputs[1]); k.l(w.outputs[0], vo.inputs['Vector']); cr = k.math('MULTIPLY', k.ramp(vo.outputs['Distance'], .016, .008), k.ramp(k.noise(.9, 3), .47, .53)); c = k.mix(cavity(k, .10, .35, .95), c, (.002, .035, .022)); c = k.mix(cr, c, (.90, .58, .18)); k.l(c, B['Base Color']); k.l(cr, B['Metallic']); k.l(k.bump(b, .10, .01), B['Normal'])
metal('gold', (.92, .60, .20), (.14, .06, .015), .20, 2.4, .5, .10); metal('goldfine', (.92, .60, .20), (.14, .06, .015), .22, 6, .5, .05); metal('steel', (.70, .72, .75), scale=2, r=.12, hammer=.02, wear=.2); metal('iron', (.12, .12, .125), scale=3, r=.36)
k = cloth('cord', (.62, .16, .24), (.36, .06, .10), weave=170, dirt=.6); tw = k.n('TexWave', wave_type='BANDS', bands_direction='DIAGONAL'); tw.inputs['Scale'].default_value = 34; tw.inputs['Distortion'].default_value = .6; k.l(k.coord(), tw.inputs['Vector']); src_ = k.b.inputs['Base Color'].links[0].from_socket; k.l(k.mix(k.ramp(tw.outputs['Fac'], .55, .1), src_, (.20, .03, .06)), k.b.inputs['Base Color']); k.l(k.bump(tw.outputs['Fac'], .9, .02), k.b.inputs['Normal'])
cloth('cordw', (.72, .68, .60), (.5, .44, .36), weave=170); cloth('under', (.016, .040, .036), (.006, .016, .014), weave=60, sheen=.1); cloth('wrap', (.02, .024, .024), weave=120, sheen=.05); hairmat('mane', (.52, .50, .46), (.88, .86, .82), .4); k = emit('eye', (1., .42, .04), 1); em = [n_ for n_ in k.t.nodes if n_.type == 'EMISSION'][0]; sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); rd = k.math('SQRT', k.math('ADD', k.math('POWER', sp.outputs[0], 2.), k.math('POWER', sp.outputs[2], 2.))); an_ = k.math('ARCTAN2', sp.outputs[2], sp.outputs[0]); fb = k.math('MULTIPLY', k.math('ADD', k.math('SINE', k.math('MULTIPLY', an_, 23.)), 1.), .5); c = k.mix(k.ramp(rd, .010, .050), (7., 3.8, .60), (2.6, .42, .02)); c = k.mix(k.math('MULTIPLY', fb, .35), c, (1.2, .16, .01)); c = k.mix(k.ramp(rd, .0135, .0115), c, (.01, .003, .0)); k.l(c, em.inputs[0]); pbr('dark', (.002, .003, .003), .6); pbr('fang', (.80, .74, .60), .22, 0, .5, coat=.5, sub=.1); pbr('pearl', (.8, .78, .72), .2, coat=.6)
k = pbr('petal', (.88, .44, .50), .6, 0, .3); g = k.n('NewGeometry'); c = k.mix(g.outputs['Random Per Island'], (.90, .50, .54), (.86, .70, .70)); k.l(c, k.b.inputs['Base Color']); t = k.n('BsdfTranslucent'); k.l(c, t.inputs[0]); mx = k.n('MixShader'); mx.inputs[0].default_value = .5; k.l(k.b.outputs[0], mx.inputs[1]); k.l(t.outputs[0], mx.inputs[2]); k.l(mx.outputs[0], k.out.inputs[0])
G = empty('Oni', (0, 0, 0), (0, 0, 13)); T_ = empty('Torso', (0, 0, 3), (2, 0, 0), G); rbox('Core', (.95, .45, 1.), 'under', T_, (0, 0, 0), .1)
# ---- laced plates: surface(u, z) gives a point and normal; rows of lacquer scales tied with cord
def laced(name, S_, rows, z0, dz, nu, par, mat='black', cord='cord', lap=1.32, thick=.030, u0=0., u1=1., pitch=26, scallop=True):
    v, f, cords, stitch = [], [], [], []; m = nu
    for r in range(rows):
        zt, zb = z0-r*dz+.0, z0-r*dz-dz*lap+.02; b = len(v)
        prof = ((0., .000), (.12, thick*.9), (.5, thick*1.35), (.88, thick*1.5), (1., thick*1.1), (1., thick*.2))
        for t, h in prof:
            for i in range(m): u = u0+(u1-u0)*i/(m-1); sc = 1+.0*u; bump_ = thick*.38*abs(sin(pi*pitch*(u-u0)/(u1-u0))) if scallop and .1 < t < .95 else 0; p, n = S_(u, zt+(zb-zt)*t+(.010*cos(2*pi*pitch*(u-u0)/(u1-u0)) if t == 1. else 0)); v.append(np.asarray(p)+np.asarray(n)*(h+bump_+.010*(rows-r)))
        f += [(b+j*m+i, b+j*m+i+1, b+(j+1)*m+i+1, b+(j+1)*m+i) for j in range(len(prof)-1) for i in range(m-1)]
        if r < rows-1:
            for i in range(pitch):
                u = u0+(u1-u0)*(i+.5)/pitch
                for du in (-.17, .17): uu = u+du*(u1-u0)/pitch; pts = []
                for du in (-.17, .17):
                    uu = u+du*(u1-u0)/pitch; pts = []
                    for t in np.linspace(0, 1, 7): z = zb+dz*.36-t*dz*.95*.72; p, n = S_(uu, z); pts.append(np.asarray(p)+np.asarray(n)*(thick*1.7+.010*(rows-r)+.022*sin(pi*t)))
                    cords.append((pts, (u1-u0)*.0+.0125))
        for e in (0,): p0 = [np.asarray(S_(u0+(u1-u0)*i/60, zb+.012)[0])+np.asarray(S_(u0+(u1-u0)*i/60, zb+.012)[1])*(thick*1.5+.010*(rows-r)) for i in range(61)]; stitch.append((p0, .0075))
    mesh(name, v, f, mat, par); tubes(name+' cords', cords, cord, par, 6); tubes(name+' edge', stitch, 'goldfine', par, 6)
def bodyS(grow=0., flare=0., zref=0.):
    def f(u, z): x, y = rrect(np.array([u]), 1.02+grow, .54+grow, 5.); x, y = float(x[0]), float(y[0]); k_ = 1+flare*max(0, zref-z); n = np.array([x/1.0**2, y/.40, .05]); n /= np.linalg.norm(n); return (x*k_, y*k_-.10*(max(0, 1-(x/.95)**2)*max(0, 1-((z-.15)/1.1)**2) if y < 0 else 0), z), n
    return f
# chest: green lacquer plate with a gold dragon-scroll, laced rows below
engraved('dou', (.012, .10, .072), (.92, .62, .22), scale=.55, r=.18, dark=(.002, .012, .010), deep=.03, wear=.2); B = M['dou'].node_tree.nodes['Principled BSDF'].inputs; B['Coat Weight'].default_value = 1.; [M['dou'].node_tree.links.remove(l) for l in list(B['Metallic'].links)]; B['Metallic'].default_value = .35
def dou(p): d = box(p, (0, 0, .30), (1.05, .57, .72), .18); d = su(d, ell(p, (0, -.36, .26), (.84, .40, .62)), .14); d = sd(d, ell(p, (0, -.2, 1.10), (.50, .70, .26)), .04); z = p[..., 2]; return su(d, np.maximum(d-.028, np.minimum(np.abs(z+.36)-.035, np.abs(z-.86+.0)-.0)), .01)
sculpt('Dou', dou, (-1.2, -.95, -.5), (1.2, .7, 1.12), .014, 'dou', T_, sym=True)
laced('Waist', bodyS(.03), 3, -.30, .20, 220, T_, 'black', 'cord', pitch=44); [laced('Kusazuri', bodyS(.09, .14, -.9), 5, -.95, .21, 60, T_, 'black', 'cord', u0=a+.006, u1=a+1/7-.006, pitch=9) for a in np.arange(0, 1, 1/7)]
rim(1.10, .66, -.90, .062, 'cordw', T_); o = [tubes('Bow', [([(s*(.02+.30*sin(t)), -.78-.05*sin(t), -.90+.12*sin(2*t)*1.2) for t in np.linspace(0, pi, 24)], .040), ([(s*.03, -.78, -.92), (s*.16, -.84, -1.2), (s*.12, -.84, -1.55)], .036)], 'cordw', T_, 10) for s in (-1, 1)]
for s in (-1, 1): rbox('Strap', (.13, .56, .045), 'black', T_, (s*.70, 0, 1.02), .03); tubes('Shoulder knot', [([(s*.70+.10*cos(t), -.62-.02*sin(t*2), .86+.10*sin(t)) for t in np.linspace(0, 2*pi, 30)], .026), ([(s*.70, -.62, .80), (s*.72, -.70, .50), (s*.68, -.70, .28)], .024)], 'cord', T_, 8); rivets([(s*.70, -.62, .86)], [(0, -1, 0)], .065, 'gold', T_)
# ---- arms drawing the sword across the chest
hands = {-1: V((-.86, -1.42, 3.02)), 1: V((1.02, -1.30, 3.30))}; ax = (hands[1]-hands[-1]).normalized()
for s, h in hands.items():
    u, l = ik('Arm', (s*1.46, .0, 3.72), h+V((s*.10, .16, -.06)), 1.02, 1.06, (s*1.0, .0, -.75), G); rbox('Sleeve', (.44, .44, .62), 'under', u, (0, 0, -.55), .1); sculpt('Kote', lambda p: box(p, (0, 0, -.45), (.45, .45, .60), .15)+folds(p, .03, 3, 2.2, .2), (-.6, -.6, -1.2), (.6, .6, .25), .018, 'under', l)
    def Ss(uu, z): a = (uu-.5)*1.75; return (s*(.56-.16*abs(uu-.5)**2*4*.4+.10*max(0, .25-z)*.5), (uu-.5)*1.34, z), np.array([s*1., (uu-.5)*.55, .12])
    P_ = empty('Sode', (s*1.50, -.10, 3.92), (-8, s*-10, s*-50), G); laced('Sode', Ss, 6, .18, .22, 90, P_, 'green' if 0 else 'black', 'cord', pitch=13, thick=.034)
    engraved('cap%d' % s, (.012, .10, .072), (.92, .62, .22), scale=1.1, r=.18, dark=(.002, .012, .010), deep=.02, wear=.2); M['cap%d' % s].node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 1.; cp = rbox('Kanmuri', (.34, .68, .13), 'cap%d' % s, P_, (s*.36, 0, .27), .06); rim(.345, .685, .13, .020, 'gold', cp, m=100); rim(.345, .685, -.13, .020, 'gold', cp, m=100)
    for i in range(3): rbox('Splint', (.115, .045, .40), 'black', l, (-.25+.25*i, -.455, -.42), .03); rivets([(-.25+.25*i, -.50, z) for z in (-.10, -.42, -.74)], [(0, -1, 0)]*3, .030, 'gold', l)
    [rim(.47, .47, -z, .022, 'cord', l, m=90) for z in (.86, .91, .96)]; H_ = orient(empty('Hand', parent=G), h, -ax if s < 0 else ax, (0, -1, .25)); H2 = sculpt('Fist', fist, (-.55, -.6, -.5), (.55, .5, .5), .0115, 'wrap', H_); H2.rotation_euler = (0, D(90*0), 0); rbox('Tekko', (.30, .05, .16), 'dou', H_, (0, -.43, .20), .05); rivets([(x, -.485, z) for x in (-.22, .22) for z in (.12, .28)], [(0, -1, 0)]*4, .026, 'gold', H_)
# ---- katana, half drawn: scabbard from the left hand, blade bare between the hands
K = empty('Katana', hands[1], (0, 0, 0), G); K.rotation_mode = 'QUATERNION'; K.rotation_quaternion = (-ax).to_track_quat('Z', 'X'); L = (hands[1]-hands[-1]).length; cv = lambda t: .055*(t/L)**2
bl, n = [], 80
for i in range(n): t = .42+(L+.35-.42)*i/(n-1); bl += [(-.115, 0+cv(t), t), (-.02, -.032+cv(t), t), (.10, -.024+cv(t), t), (.115, cv(t), t), (.10, .024+cv(t), t), (-.02, .032+cv(t), t)]
mesh('Blade', bl, [(i*6+j, i*6+(j+1) % 6, (i+1)*6+(j+1) % 6, (i+1)*6+j) for i in range(n-1) for j in range(6)], 'steel', K, False)
sculpt('Tsuba', lambda p: np.maximum(np.abs(p[..., 2])-.026, np.hypot(p[..., 0], p[..., 1])-(.27+.018*np.cos(np.arctan2(p[..., 1], p[..., 0])*8))), (-.33, -.33, -.05), (.33, .33, .05), .008, 'gold', K).location = (0, 0, .43); tubes('Habaki', [([(0, 0, .45), (0, 0, .60)], .125)], 'gold', K, 16); hd = [([(0, 0, .40), (0, 0, -.95)], .118)]; tubes('Tsuka', hd, 'pearl', K, 20); tubes('Ito', [([(.128*cos(a), .128*sin(a), .36-1.24*t) for t, a in [(j/160, sg*j/160*2*pi*5+o_) for j in range(161)]], .036) for sg in (1, -1) for o_ in (0, pi)], 'wrap', K, 8); tubes('Kashira', [([(0, 0, -.90), (0, 0, -1.03)], .138)], 'gold', K, 20)
sy = np.linspace(L-.02, L+2.3, 40); tubes('Saya', [([(0, cv(t)*.9, t) for t in sy], .158)], 'green', K, 28); tubes('Koiguchi', [([(0, cv(L), L-.05), (0, cv(L), L+.10)], .172)], 'gold', K, 28); tubes('Sageo', [([(.170*cos(a), cv(L+.5)+.170*sin(a), L+.42+.06*a/6.28) for a in np.linspace(0, 6.28*4, 120)], .026)], 'cord', K, 8)
# ---- helmet and mask
HD = empty('Head', (0, -.12, 4.72), (7, 0, -9), G); HD.scale = (1.14,)*3; rbox('Neck', (.40, .38, .3), 'under', HD, (0, .02, -.62), .1)
def mask(p):
    d = box(p, (0, .02, -.06), (.61, .60, .56), .20); d = su(d, box(p, (0, -.44, -.34), (.40, .26, .26), .13), .16)
    d = su(d, path(p, [((.04, -.70, .06), .075), ((.24, -.72, .16), .095), ((.46, -.62, .30), .085), ((.60, -.44, .40), .05)], .05), .07); d = su(d, path(p, [((0, -.68, .16), .07), ((0, -.80, -.06), .075), ((0, -.86, -.15), .085)], .05), .07); d = su(d, ell(p, (.095, -.80, -.17), (.075, .09, .065)), .04); d = sd(d, ell(p, (.075, -.90, -.215), (.036, .06, .036)), .015)
    d = su(d, path(p, [((.16, -.74, -.14), .05), ((.32, -.68, -.13), .085), ((.50, -.50, -.08), .075), ((.60, -.28, .02), .04)], .05), .06); d = su(d, path(p, [((.13, -.78, -.22), .035), ((.33, -.68, -.33), .045), ((.40, -.60, -.52), .04), ((.24, -.66, -.68), .035)], .04), .045)
    for i in range(3): d = su(d, path(p, [((.0, -.655, .20+.085*i), .022), ((.16, -.66, .235+.09*i), .030), ((.34, -.60, .34+.075*i), .018)], .02), .03)
    d = sd(d, ell(p, (.255, -.70, -.005), (.135, .16, .060), np.array(Matrix.Rotation(D(-16), 3, 'Y'), 'f4')), .025); mz = -.455+.10*(np.abs(p[..., 0])/.34)**2; d = sd(d, np.maximum(np.maximum(np.abs(p[..., 2]-mz)-.088, np.abs(p[..., 0])-.335), p[..., 1]+.50), .025)
    return d+fnoise(p, 9, 3, 3)*.006
sculpt('Mask', mask, (-.80, -1.05, -.85), (.80, .75, .72), .0095, 'jade', HD, sym=True); rbox('Mouth', (.34, .10, .12), 'dark', HD, (0, -.50, -.44), .05)
for s in (-1, 1): e = sculpt('Eye', lambda p: ell(p, (0, 0, 0), (.062, .035, .034)), (-.08,)*3, (.08,)*3, .006, 'eye', HD); e.location = (s*.245, -.615, -.005); rbox('Eye dark', (.15, .02, .075), 'dark', HD, (s*.255, -.555, 0), .015)
f8 = np.linspace(0, 1, 12); tt = []
for s in (-1, 1):
    for i in range(5): x = .035+.066*i; big = i == 3; z = -.455+.10*(x/.34)**2; y = -.665+.12*(x/.34)**2; l_ = .20 if big else .075; tt += [([(s*x, y+.035*(1-t), z+.155-(l_*1.25+.03)*t) for t in f8], (.040 if big else .030)*(1-f8**(1.6 if big else 3)*.96)), ([(s*(x+.02)*(.93 if i == 4 else 1), y+.055, z-.13+(.24 if i == 4 else .095)*t) for t in f8], (.042 if i == 4 else .029)*(1-f8**(1.6 if i == 4 else 3)*.96))]
tubes('Fangs', tt, 'fang', HD, 12); hn = []
for s in (-1, 1): H = spline([(s*.34, -.56, .40, .105), (s*.50, -.74, .66, .092), (s*.62, -.76, .98, .070), (s*.56, -.62, 1.30, .042), (s*.46, -.52, 1.52, .004)], 70); hn.append((H[:, :3], H[:, 3]*(1+.05*np.sin(np.arange(70)*.95)*np.linspace(1, .1, 70))))
tubes('Horns', hn, 'jade', HD, 22); [rim(.115, .115, 0, .022, 'gold', empty('Hring', (s*.345, -.575, .42), (28, s*24, 0), HD), n=2, m=50) for s in (-1, 1)]
def bowl(p):
    d = ell(p, (0, .06, .26), (.74, .78, .66)); a = np.arctan2(p[..., 0], p[..., 1]-.06); r = np.hypot(p[..., 0], p[..., 1]-.06); d = d-.020*np.clip(np.cos(a*32)*3-1.9, 0, 1)*np.clip(r*5-.4, 0, 1); return np.maximum(np.maximum(d, -(d+.05)), -(p[..., 2]-.22-.10*np.clip(-p[..., 1], 0, 1)))
sculpt('Bowl', bowl, (-.85, -.85, .15), (.85, .95, 1.02), .0115, 'black', HD); rivets([(sin(a)*.71*c_, .06+cos(a)*.75*c_, .26+.64*sqrt_) for a in np.linspace(0, 2*pi, 32, endpoint=False)+pi/32 for c_, sqrt_ in ((.93, .37), (.80, .60), (.62, .785))], [(sin(a), cos(a), .7) for a in np.linspace(0, 2*pi, 32, endpoint=False) for _ in range(3)], .019, 'gold', HD)
sculpt('Tehen', lambda p: np.maximum(np.abs(p[..., 2]-.925)-.035, np.hypot(p[..., 0], p[..., 1]-.06)-(.17+.025*np.cos(np.arctan2(p[..., 1]-.06, p[..., 0])*10))), (-.25, -.2, .85), (.25, .3, 1.), .009, 'gold', HD)
def brim(u, v): a = (u-.5)*2.5; r = .74+.26*v; return (sin(a)*r*.99, .06-cos(a)*r*1.05, .33-.13*v-.05*v*abs(sin(a)))
drape('Brim', brim, 60, 12, 'green', HD, .035); tubes('Brim edge', [([brim(u, 1) for u in np.linspace(0, 1, 70)], .020), ([brim(u, .05) for u in np.linspace(0, 1, 70)], .022)], 'gold', HD, 10)
def Sh(uu, z): a = (uu-.5)*D(236); fl = 1+.62*max(0, .30-z); return (sin(a)*.78*fl, .06+cos(a)*.80*fl, z), np.array([sin(a), cos(a), .35])
laced('Shikoro', Sh, 5, .34, .155, 150, HD, 'black', 'cord', pitch=27, thick=.026)
def cre(p):
    x, z = np.abs(p[..., 0]), p[..., 2]; d = path(np.stack([x, p[..., 1]*0, z], -1), [((.07, 0, .30), .05), ((.26, 0, .55), .075), ((.52, 0, .95), .085), ((.66, 0, 1.40), .060), ((.60, 0, 1.78), .004)], .02); return np.maximum(d, np.abs(p[..., 1])-.016)
o = sculpt('Kuwagata', cre, (-.85, -.05, .15), (.85, .05, 1.9), .0085, 'gold', HD); o.location = (0, -.86, .02); o.rotation_euler = (D(-9), 0, 0); o.scale = (1.35, 1, .95)
o = sculpt('Crest', lambda p: su(np.maximum(np.abs(np.hypot(p[..., 0], p[..., 2])-.155)-.028, np.abs(p[..., 1])-.03), np.maximum(np.hypot(p[..., 0], p[..., 2])-(.085+.03*np.cos(np.arctan2(p[..., 2], p[..., 0])*6)), np.abs(p[..., 1])-.045), .01), (-.25, -.08, -.25), (.25, .08, .25), .006, 'gold', HD); o.location = (0, -.91, .40)
L_ = []                                                            # white mane out of the helmet
for i in range(620):
    a = q.uniform(D(48), D(312)); r0 = .76; y = .06-cos(a)*r0*1.0; x = sin(a)*r0; L_.append(shard((x, y+.06, .30-q.uniform(0, .55)), (sin(a)*.8+.5, .5+max(0, -cos(a))*.4, -.25), q.uniform(1.0, 2.3), q.uniform(.014, .036), .014, q.uniform(-.45, .45), (0, .3, 1), 22, (.5, .2, -1.25+q.uniform(-.3, .3))))
locks('Mane', L_, 'mane', HD)
tubes('Chin cord', [(spline([(s*.60, -.28, -.20), (s*.52, -.52, -.52), (s*.20, -.66, -.74), (0, -.66, -.80)], 40), .026) for s in (-1, 1)]+[(spline([(s*.02, -.68, -.80), (s*.10, -.76, -1.02), (s*.07, -.74, -1.32)], 30), .024) for s in (-1, 1)], 'cord', HD, 10)
# ---- blossom branch and petals
stone('bark', (.035, .024, .020), (.10, .07, .055), 6., bump=.7); br = []
def limb(p, d, l, r, dep, g, tips):
    pts = [np.array(p, 'f4')]; d = np.array(d, 'f4')
    for i in range(8): d = d+np.array([g.gauss(0, .16), g.gauss(0, .10), g.gauss(0, .18)]); d /= np.linalg.norm(d); pts.append(pts[-1]+d*l/8); (dep < 2) and tips.append(pts[-1])
    br.append((pts, np.linspace(r, r*.5, 9)))
    if dep: [limb(pts[g.choice((3, 4, 5, 6, 7, 8))], (lambda x: x/np.linalg.norm(x))(d+np.array([g.gauss(0, .7), g.gauss(0, .3), g.gauss(0, .7)])), l*g.uniform(.5, .75), r*.55, dep-1, g, tips) for _ in range(4)]
tips = []; limb((3.1, 1.6, 6.2), (-1, -.1, -.10), 2.0, .13, 3, rnd(5), tips); limb((-3.1, 1.9, 2.2), (1, -.1, .35), 1.3, .10, 3, rnd(9), tips); limb((3.0, -2.6, 1.4), (-1, .1, .25), 1.1, .06, 2, rnd(12), tips); tubes('Branches', br, 'bark', None, 9)
v, f = petalmesh(5, .36, .17, .55, 1.2); blos = [(v, f)]; X = []
for p in tips:
    for _ in range(2 if q.random() < .75 else 0): e = Euler((q.gauss(1.4, .7), q.gauss(0, .6), q.uniform(0, 6.3))).to_matrix(); X.append(np.column_stack([np.array(e)*q.uniform(.16, .30), p+np.array([q.gauss(0, .06), q.gauss(0, .06), q.gauss(0, .06)])]))
stamp('Blossom', v, f, np.array(X), 'petal'); stamp('Stamen', *(lambda a: (a[0][:-1], [g_ for g_ in a[1] if len(g_) == 4]))(domemesh(.06, .06)), np.array(X), 'goldfine'); print('blossoms', len(X))
pv = [(0, 0, 0), (-.30, .35, .10), (0, .4, 0), (.30, .35, .10), (-.32, .75, .10), (0, .8, 0), (.32, .75, .10), (-.12, 1.0, .06), (0, .93, .02), (.12, 1., .06)]; pf = [(0, 2, 1), (0, 3, 2), (1, 2, 5), (1, 5, 4), (2, 3, 6), (2, 6, 5), (4, 5, 8), (4, 8, 7), (5, 6, 9), (5, 9, 8)]
stamp('Petals', pv, pf, np.array([np.column_stack([np.array(Euler([q.uniform(0, 6.3) for _ in range(3)]).to_matrix())*q.uniform(.06, .12), (q.uniform(-2.6, 2.6), q.uniform(-3.4, 1.8), q.uniform(1.2, 6.8))]) for _ in range(110)]), 'petal')
# ---- wall of gold leaf squares over deep green
k = pbr('leafwall', (.8, .5, .2), .35, 1.); br_ = k.n('TexBrick'); br_.inputs['Scale'].default_value = 1.; br_.inputs['Mortar Size'].default_value = .004; br_.inputs['Brick Width'].default_value = .95; br_.inputs['Row Height'].default_value = .95; br_.offset = 0; br_.inputs['Color1'].default_value = (0, 0, 0, 1); br_.inputs['Color2'].default_value = (1, 1, 1, 1); k.l(k.n('UVMap').outputs[0] if 0 else k.coord(), br_.inputs['Vector'])
a, f = k.noise(.75, 10, rough=.64), k.noise(4, 9, rough=.72); sp = k.n('SeparateXYZ'); k.l(k.co, sp.inputs[0]); cov = k.ramp(k.math('ADD', a, k.math('MULTIPLY', k.math('SUBTRACT', br_.outputs['Color'], .5), .12)), .515, .545); cov = k.math('MULTIPLY', cov, k.ramp(f, .30, .38)); gcol = k.mix(br_.outputs['Color'], (.60, .36, .11), (.92, .62, .24)); gcol = k.mix(br_.outputs['Fac'], gcol, (.25, .13, .04)); c = k.mix(cov, k.mix(k.ramp(f, .3, .7), (.004, .040, .032), (.010, .075, .058)), gcol); k.l(c, k.b.inputs['Base Color']); k.l(cov, k.b.inputs['Metallic']); k.l(k.math('SUBTRACT', .62, k.math('MULTIPLY', cov, .26)), k.b.inputs['Roughness']); k.l(k.bump(cov, .3, .01, k.bump(f, .2, .02)), k.b.inputs['Normal'])
w = mesh('Wall', [(-6, -6, 0), (6, -6, 0), (6, 6, 0), (-6, 6, 0)], [(0, 1, 2, 3)], 'leafwall', None, False); w.rotation_euler = (D(90), 0, 0); w.location = (0, 3.4, 4)
world((.30, .42, .40), .30); lamp('Key', (-4.2, -6.2, 7.8), (0, 0, 4.2), 1.5, 760, (1, .90, .78)); lamp('Fill', (5, -7, 3), (0, 0, 3.6), 3.5, 150, (.62, .95, .88)); lamp('Rim R', (4.2, 2.6, 6.2), (0, 0, 4.4), 1.3, 700, (1, .80, .52)); lamp('Rim L', (-4.4, 2.4, 4.8), (0, 0, 3.8), 1.3, 420, (.45, 1, .85)); lamp('Wall', (0, -1.5, 9), (0, 3.4, 4.5), 3, 420, (1, .85, .6)); lamp('Eyes', (1.0, -5, 4.2), (0, -.8, 4.7), .5, 26, (1, .9, .8))
camera((.2, -15, 4.15), (.02, 0, 4.06), 88, fstop=2.0, focus=(0, -.9, 4.7)); shoot()
