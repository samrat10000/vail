import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(77); npa = np.array; g = np.random.default_rng(15)
PK, GR, CY, AM = (1., .05, .32), (.35, 1., .10), (.05, .75, 1.), (1., .42, .06)
emit('pink', PK, 7); emit('green', GR, 5.5); emit('cyan', CY, 6); emit('amber', AM, 6); emit('whiteg', (1, .92, .85), 9); emit('pinks', PK, 3); emit('blade', (1., .10, .40), 16); emit('bladec', (1., .80, .88), 30)
cloth('coat', (.010, .010, .013), (.004, .004, .006), weave=60, r=.42, dirt=.4, sheen=.05); cloth('kimono', (.60, .57, .54), (.30, .28, .27), weave=60, r=.6); cloth('hakama', (.020, .020, .026), (.008, .008, .011), weave=50, r=.5); cloth('obi', (.46, .010, .075), (.20, .004, .03), weave=50, r=.55); cloth('scarf', (.42, .012, .070), (.18, .004, .028), weave=50, r=.55, sheen=.15); pbr('lac', (.012, .012, .015), .16, 0, .6, coat=1.); metal('steel', (.42, .43, .46), scale=3, r=.24); metal('dark', (.05, .052, .058), scale=3, r=.30, tone=(.35, .35, .38)); metal('gold', (.80, .52, .20), scale=4, r=.24); engraved('goldp', (.75, .48, .18), (.92, .70, .36), scale=1.6, r=.26, deep=.012, dark=(.04, .015, .006)); pbr('rubber', (.014, .014, .016), .45); skinmat('skin', (.66, .43, .32)); hairmat('hair', (.010, .008, .012), (.035, .020, .035), .25); facemats((.28, .95, .10), 1.6); pbr('lip', (.45, .02, .06), .35); hairmat('hairp', (.55, .02, .16), (.85, .06, .28), .28)
# ---- umbrella material: oiled paper lit through
def paper(name, c, tr=.55): k = pbr(name, c, .45, 0, .35, coat=.3); n = k.noise(6, 8, rough=.7); n2 = k.noise(1.4, 5); col = k.mix(k.math('MULTIPLY', k.ramp(n, .35, .7), .35), c, tuple(x*.5 for x in c)); k.l(col, k.b.inputs['Base Color']); t = k.n('BsdfTranslucent'); k.l(col, t.inputs[0]); m = k.n('MixShader'); m.inputs[0].default_value = tr; k.l(k.b.outputs[0], m.inputs[1]); k.l(t.outputs[0], m.inputs[2]); k.l(m.outputs[0], k.out.inputs[0])
paper('ured', (.62, .018, .070)); paper('ucream', (.78, .70, .58))
# ---------------------------------------------------------------- her
G = empty('Ronin', (.10, 0, .03), (0, 0, -16)); P = Person(G, dict(top='kimono', sleeve='coat', fore='coat', hand='skin', pants='hakama', boot='lac', sole='rubber', skin='skin'), hip=(0, 0, 2.0), chest=(2, 2, 6), head=(4, -5, 24), hands=((-1.42, -1.05, 2.02), (1.12, -1.12, 2.92)), poles=((-1, .5, -.4), (1.2, .2, -.8)), feet=((-.66, -.28, .5), (.62, .26, .5)), knees=((-.2, -1, 0), (.25, -1, 0)), toes=((-.22, -1, 0), (.35, -1, 0)), seed=12, clamp=True, step=.016)
eyes(P.HB, 'iris', tilt=.30, z=.0, h=.150, w=.125, brow='hair', brow_tilt=.32); mouth(P.HB, z=-.33, w=.065, bend=-.004, t=.022, mat='lip'); mesh_ = [(-.42, -.14), (-.18, -.14), (-.20, -.18), (-.42, -.18)]; plate_on_face('Stripe', mesh_[::-1], 'pinks', P.HB, d=.006); plate_on_face('Stripe', [(-.42, -.21), (-.26, -.21), (-.28, -.25), (-.42, -.25)][::-1], 'pinks', P.HB, d=.006)
sculpt('Scalp', lambda p: np.maximum(box(p, (0, .05, .06), (.645, .63, .61), .22), -(p[..., 2]-.18-np.clip(-p[..., 1]-.2, 0, 1)*.50+np.clip(p[..., 1], 0, 1)*2.2)), (-.75, -.75, -.7), (.75, .8, .8), .018, 'hair', P.HB); Lh, Lp = [], []
for i in range(80): x = -.61+1.22*(i+.5)/80; L_ = .34+.22*(x+.6)/1.2+.03*q.random(); (Lp if .30 < x < .44 else Lh).append(shard((x*.97, -.56, .56), (x*.05-.10, -.5, -.05), L_, .026, .016, q.uniform(-.08, .08), (1, 0, 0), g=(-.1, .6, -3.2), sharp=6))
for s in (-1, 1):
    for i in range(60): y = -.57+1.15*i/59; Lh.append(shard((s*.60, y, .48), (s*.22, 0, -.5), (.86 if y < -.2 else 1.0)+.05*q.random(), .034, .018, q.uniform(-.06, .06), (0, 1, 0), 18, g=(-s*.15, 0, -1.4), sharp=6))
for i in range(60): x = -.6+1.2*i/59; Lh.append(shard((x, .60, .45), (0, .25, -.6), 1.0, .034, .018, q.uniform(-.06, .06), (1, 0, 0), 18, g=(0, -.1, -1), sharp=6))
KT = npa([.12, .36, .90])
for i in range(150): a = q.uniform(0, 6.3); Lh.append(shard((q.uniform(-.55, .55), q.uniform(-.4, .55), .58), (.12-q.uniform(-.5, .5), .4, .25), q.uniform(.3, .55), .05, .02, q.uniform(-.3, .3), (cos(a), sin(a), 0), g=(0, .2, .1)))
for i in range(150): a = q.uniform(0, 6.3); r = q.uniform(0, .16); (Lp if i % 9 == 0 else Lh).append(shard(tuple(KT+npa([r*cos(a), r*sin(a), .1])), (.55+q.gauss(0, .16), .45+q.gauss(0, .16), .75), q.uniform(1.4, 2.5), q.uniform(.03, .055), .022, q.uniform(-.25, .25), (.3, -.3, 1), 28, g=(.8, .25, q.uniform(-2.1, -1.2)), sharp=2.2))
locks('Hair', Lh, 'hair', P.HB); locks('Hair pink', Lp, 'hairp', P.HB); tubes('Tie', [([(KT[0]+.18*cos(a), KT[1]+.18*sin(a), KT[2]+.02+.03*j) for a in np.linspace(0, 6.3, 30)], .035) for j in range(4)], 'obi', P.HB, 10); tubes('Hair pin', [([(-.42, .30, 1.0), (.66, .42, .98)], [.018, .024])], 'gold', P.HB, 10); rivets([(-.44, .30, 1.0)], [(-1, 0, 0)], .07, 'pinks', P.HB); tubes('Pin tassel', [([(-.40+dx, .27, .98), (-.41+dx*2, .24, .62)], .008) for dx in np.linspace(-.04, .04, 9)], 'obi', P.HB, 5)
for s in (-1, 1): e = empty('Ear unit', (s*.625, .02, -.02), (0, 0, 0), P.HB); tubes('Ear', [([(0, 0, 0), (s*.05, 0, 0), (s*.05, 0, 0), (s*.07, 0, 0)], [.17, .17, .10, .001])], 'dark', e, 30); tubes('Ear ring', [([(s*.055, .13*cos(a), .13*sin(a)) for a in np.linspace(0, 6.3, 40)], .012)], 'green', e, 6)
C_ = P.C
# kimono collar crossing, coat, armoured shoulder
for s, o_ in ((1, .0), (-1, .030)):
    CL = spline([(s*.50, .30, 1.06), (s*.50, -.20, 1.08), (s*.44, -.50, .98), (s*.22, -.545, .62), (-s*.06, -.55, .16), (-s*.30, -.55, -.30), (-s*.42, -.55, -.55)], 70)
    for w0, w1, m, dy in ((-.115, .115, 'obi' if s > 0 else 'coat', 0), (-.150, -.112, 'gold', -.004), (.060, .075, 'gold', -.012)): drape('Collar', lambda u, v: tuple(CL[int(v*69)]+npa([s*(w0+(w1-w0)*u)*.92, -o_-.020+dy, (w0+(w1-w0)*u)*.40])), 6, 70, m, C_, .028)
def coat(p):
    d = box(p, (0, .03, -.05), (1.09, .60, 1.06), .17); d = np.maximum(d, -(d+.06)); x, y, z = p[..., 0], p[..., 1], p[..., 2]; d = np.maximum(d, -np.maximum(np.abs(x)-(.50+.10*z), y+.2)); d = np.maximum(d, -box(p, (0, 0, 1.05), (.56, .46, .3), .1)); return d+folds(p, .034, 71, 1.7, .7)*(d > -.02)
sculpt('Coat', coat, (-1.25, -.75, -1.2), (1.25, .78, 1.2), .0165, 'coat', C_)
for s in (-1, 1): ed = [(s*(.50+.10*z), -.605, z) for z in np.linspace(.95, -1.0, 40)]; tubes('Coat edge', [(ed, .024)], 'dark', C_, 8); tubes('Light seam', [([(x+s*.055, y-.005, z) for x, y, z in ed], .0085)], 'pink', C_, 6)
def tail(s_):
    def f(u, v): a = u; x0 = s_*(.42+.70*u) if u < .55 else s_*(.805+.27*(1-(u-.55)/.45)*0+.30); y0 = -.60 if u < .55 else -.60+1.2*(u-.55)/.45; w = v**1.3; return (x0*(1+.22*w)+.95*w*v*.9+.09*w*sin(u*13+v*3), y0*(1+.3*w)+.55*w+.09*w*cos(u*11+v*2), -1.0-1.95*v+.32*v*v*(1 if s_ > 0 else .55)+.05*sin(u*9)*v)
    return f
for s in (-1, 1): drape('Tail', tail(s), 90, 90, 'coat', C_, .022); hm = [tail(s)(u, 1.) for u in np.linspace(0, 1, 90)]; tubes('Tail hem', [(hm, .012)], 'pink', C_, 6)
rbox('Obi', (1.05, .56, .30), 'obi', C_, (0, 0, -.72), .10); [rim(1.06, .57, z, .016, 'gold', C_) for z in (-.46, -.98)]; tubes('Cord', [([(x, -.585, -.72+.02*sin(x*20)) for x in np.linspace(-1.0, 1.0, 60)], .030)], 'gold', C_, 8); rbox('Clasp', (.15, .035, .11), 'goldp', C_, (0, -.60, -.72), .03); [tubes('Obi cord', [(spline([(s*.02, -.63, -.76), (s*.10, -.70, -.95), (s*.07, -.68, -1.30), (s*.12, -.72, -1.62)], 50), .020)], 'gold', C_, 8) for s in (-1, 1)]; [tubes('Tassel', [([(s*.12+dx, -.72, -1.60), (s*.12+dx*1.9, -.73, -1.86)], .008) for dx in np.linspace(-.04, .04, 12)], 'gold', C_, 5) for s in (-1, 1)]
for lv in range(4):
    e = P.up[0]; b = rbox('Sode', (.56, .56, .10), 'lac', e, (-.05, 0, .06-.205*lv), .05, rot_=(0, -4, 0)); rim(.565, .565, -.085, .013, 'gold', b, 6., m=80); rivets([(x, -.565, .02) for x in (-.36, -.12, .12, .36)], [(0, -1, 0)]*4, .026, 'gold', b); [rbox('Lace', (.018, .012, .115), 'obi', e, (x, -.578, -.045-.205*lv), .006) for x in np.linspace(-.42, .42, 7) if lv < 3]
def sleeve(u, v): a = u*2*pi; x, y = [float(t[0]) for t in rrect(npa([u]), .485+.10*v, .485+.10*v, 5.)]; return (x, y*(1+.20*v)+.16*v*v*(y > 0), -.05-.72*v+.03*sin(a*5)*v)
for i in (0, 1): drape('Sleeve', sleeve, 100, 30, 'coat', P.lo[i], .02); tubes('Sleeve edge', [([sleeve(u, 1.) for u in np.linspace(0, 1, 100)], .012)], 'pink', P.lo[i], 6)
# steel right forearm (cyber arm) on the side that holds the umbrella
l = P.lo[1]; [rbox('Plate', (.42, .035, .17), 'steel', empty('S', (0, 0, -.93), (0, 0, 90*a), l), (0, -.42, 0), .03) for a in range(4)]; rim(.44, .44, -.86, .014, 'green', l); [rbox('Knuckle', (.075, .07, .09), 'steel', P.ha[1], (-.285+.19*j, -.37, .02), .028) for j in range(4)]; rbox('Back', (.32, .05, .14), 'dark', P.ha[1], (0, -.36, .23), .03)
# hakama pleats, sandals over tech boots
for i in (0, 1):
    t, sh = P.th[i], P.sh[i]; s = (-1, 1)[i]
    def hk(u, v): x, y = [float(t_[0]) for t_ in rrect(npa([u]), .53+.10*v, .53+.10*v, 5.)]; f_ = 1+.085*v**.6*abs(((u*22) % 1)-.5)*2; return (x*f_, y*f_, .08-1.10*v)
    def hk2(u, v): x, y = [float(t_[0]) for t_ in rrect(npa([u]), .43+.30*v**.45, .43+.30*v**.45, 5.)]; f_ = 1+.085*v**.5*abs(((u*22) % 1)-.5)*2; return (x*f_, y*f_, .34-1.0*v)
    drape('Hakama', hk, 260, 24, 'hakama', t, .02); drape('Hakama', hk2, 260, 24, 'hakama', sh, .02); sculpt('Knee', lambda p: box(p, (0, .0, .02), (.515, .515, .42), .17)+folds(p, .03, 31+i, 2.2, .8), (-.75, -.75, -.6), (.75, .75, .6), .016, 'hakama', sh); tubes('Hakama hem', [([hk2(u, 1.) for u in np.linspace(0, 1, 260)], .012)], 'gold', sh, 6); f = P.ft[i]; [rbox('Boot strap', (.505, .20, .035), 'obi', f, (0, -.30, z), .02) for z in (.02, .14)]; rbox('Sole light', (.52, .72, .018), 'pink', f, (0, -.12, -.30), .01)
# ---------------------------------------------------------------- blade in the left hand, pointing down
h = P.ha[0]; bpy.context.view_layer.update(); hp = h.matrix_world.translation.copy(); S1 = empty('Katana'); d_ = V((-.40, -.62, -1.)).normalized(); orient(S1, hp, d_, (1, -.2, 0)); n = 70; zz = np.linspace(.16, 2.95, n); cu = .10*(zz/2.95)**2; v = [(px*.105*min(1, (2.99-z)/.30)**.8+0*px, py*.020*min(1, (2.99-z)/.2), 0) for z in [0] for px, py in [(0, 0)]]
prf = [(-1, 0), (-.2, .9), (.75, 1), (1, .5), (1, -.5), (.75, -1), (-.2, -.9)]; v = [(py*.022*min(1, (3.0-z)/.25), px*.085*min(1, (3.0-z)/.35)**.7-c_, -z) for z, c_ in zip(zz, cu) for px, py in prf]; pbr('bladem', (.50, .52, .58), .13, 1); mesh('Blade', v, npa([(j*7+i, j*7+(i+1) % 7, (j+1)*7+(i+1) % 7, (j+1)*7+i) for j in range(n-1) for i in range(7)]), 'bladem', S1, False); [tubes('Groove', [([(s_*.021, .030-c_, -z) for z, c_ in zip(zz[3:-12], cu[3:-12])], .007)], 'dark', S1, 6) for s_ in (-1, 1)]; tubes('Hamon', [([(s_*.018, -.030+.012*sin(z*17)+.006*sin(z*41)-c_, -z) for z, c_ in zip(np.linspace(.2, 2.7, 300), .10*(np.linspace(.2, 2.7, 300)/2.95)**2)], .004) for s_ in (-1, 1)], 'pinks', S1, 5); tubes('Edge light', [([(0, -.090*min(1, (3.0-z)/.35)**.7-c_, -z) for z, c_ in zip(zz, cu)], .020)], 'blade', S1, 8); tubes('Edge core', [([(0, -.094*min(1, (3.0-z)/.35)**.7-c_, -z) for z, c_ in zip(zz, cu)], .010)], 'bladec', S1, 6)
tubes('Tsuba', [([(0, 0, -.11), (0, 0, -.11), (0, 0, -.16), (0, 0, -.16)], [.001, .21, .21, .001])], 'goldp', S1, 40); tubes('Grip', [([(0, 0, z) for z in np.linspace(-.10, 1.05, 60)], .070+.010*np.sign(np.sin(np.arange(60)*1.2)))], 'obi', S1, 12); tubes('Kashira', [([(0, 0, 1.03), (0, 0, 1.06), (0, 0, 1.12), (0, 0, 1.13)], [.07, .085, .075, .001])], 'gold', S1, 16)
bm_ = S1.matrix_basis; bp = bm_@V((0, -.1, -1.6)); point('Blade light', tuple(bp+V((-.15, -.5, 0))), 60, PK, .15).visible_glossy = False
# scabbard at the hip
SC_ = empty('Saya', (1.02, .10, -.80), (58, 0, 24), C_); tubes('Saya', [([(0, .10*(t/1.)**2-.05, -2.4*t+.55) for t in np.linspace(0, 1, 50)], .085)], 'lac', SC_, 14); [tubes('Saya ring', [([(0, .10*t**2-.05, -2.4*t+.55), (0, .10*t**2-.05, -2.4*t+.50)], .097)], m, SC_, 16) for t, m in ((.02, 'goldp'), (.16, 'gold'), (.20, 'pinks'), (.62, 'gold'), (.965, 'goldp'))]
# scarf flying
def sc(u, v): return ((u-.5)*.36*(1+.5*v)+.35*v+2.1*v**1.25, .45+.65*v+.22*sin(v*7+u), .95+.30*sin(v*5.5+.4+u*.8)*v**.6+.30*v)
drape('Scarf', sc, 26, 150, 'scarf', C_, .018); tubes('Scarf fringe', [([sc(u, 1.), tuple(npa(sc(u, 1.))+npa([.20, .04, -.06+.05*sin(u*40)]))], .010) for u in np.linspace(0, 1, 26)], 'scarf', C_, 5)
for j, (z0, r) in enumerate(((.90, .13), (1.03, .12))): sculpt('Wrap', lambda p: np.hypot((np.abs(np.abs(p[..., 0])/(.64)**1)**4+np.abs(p[..., 1]/.58)**4)**.25*.60-.60, p[..., 2]-.05*np.sin(np.arctan2(p[..., 1], p[..., 0])*2+j*2))-r+.022*np.sin(np.arctan2(p[..., 1], p[..., 0])*14+p[..., 2]*9+j), (-1.0, -1., -.3), (1., 1., .3), .02, 'scarf', C_).location = (0, 0, z0)
# ---------------------------------------------------------------- umbrella: 44 ribs, red with one cream ring and a painted crescent
bpy.context.view_layer.update(); hu = P.ha[1].matrix_world.translation.copy(); ax = V((.16, .20, 1.)).normalized(); U = empty('Umbrella'); orient(U, hu, -ax, (0, -1, 0)); UH, UR, UD = 2.95, 2.72, .82; prof = lambda t: (UR*t, UH+.05-UD*t**1.55); NR = 44
def canopy(t0, t1, mat, off=0.):
    m_ = 14; v = []
    for j in range(m_+1):
        t = t0+(t1-t0)*j/m_; r, z = prof(t)
        for i in range(NR*4): a = 2*pi*i/(NR*4); fr = (i % 4)/4; sag = .055*t*sin(pi*fr); v.append((r*cos(a)*(1-.012*sin(pi*fr)), r*sin(a)*(1-.012*sin(pi*fr)), z-sag+off))
    N4 = NR*4; o = mesh('Canopy', v, npa([(j*N4+i, j*N4+(i+1) % N4, (j+1)*N4+(i+1) % N4, (j+1)*N4+i) for j in range(m_) for i in range(N4)]), mat, U); return o
canopy(.02, .60, 'ured'); canopy(.60, .76, 'ucream'); canopy(.76, 1., 'ured'); rb = []
for i in range(NR): a = 2*pi*i/NR; rb.append(([(prof(t)[0]*cos(a), prof(t)[0]*sin(a), prof(t)[1]-.02) for t in np.linspace(.02, 1.015, 18)], .014)); rb.append(([(.07*cos(a), .07*sin(a), UH-1.0), (prof(.55)[0]*cos(a), prof(.55)[0]*sin(a), prof(.55)[1]-.03)], .010))
tubes('Umbrella ribs', rb, 'lac', U, 6); tubes('Rim thread', [([(prof(1.)[0]*cos(a), prof(1.)[0]*sin(a), prof(1.)[1]-.015) for a in np.linspace(0, 2*pi, 200)], .012)], 'gold', U, 6); tubes('Pole', [([(0, 0, -1.0), (0, 0, UH+.25)], .042)], 'lac', U, 14); tubes('Pole rings', [([(0, 0, z), (0, 0, z+.07)], r) for z, r in ((UH-1.04, .10), (UH-.02, .13), (UH+.16, .075), (-.95, .055), (-.40, .055))], 'gold', U, 18); point('Under umbrella', tuple(hu+ax*2.1+V((-.2, -.5, 0))), 55, (1., .30, .38), .3).visible_glossy = False
# ---------------------------------------------------------------- wet street
k = pbr('street', (.012, .012, .015), .5, 0, .5); n = k.noise(.42, 6, rough=.6); f = k.noise(14, 6, rough=.75); pud = k.ramp(n, .47, .53); B = k.b.inputs; k.l(k.mix(pud, (.022, .022, .026), (.005, .005, .007)), B['Base Color']); k.l(k.math('ADD', .025, k.math('MULTIPLY', k.math('SUBTRACT', 1, pud), k.math('ADD', .20, k.math('MULTIPLY', f, .28)))), B['Roughness']); rp = None
wn = k.n('TexVoronoi'); wn.inputs['Scale'].default_value = 1.9; k.l(k.coord(), wn.inputs['Vector']); rr_ = k.math('MULTIPLY', k.math('SINE', k.math('MULTIPLY', wn.outputs['Distance'], 95)), k.ramp(wn.outputs['Distance'], .22, .03)); hgt = k.math('ADD', k.math('MULTIPLY', k.math('MULTIPLY', f, .9), k.math('SUBTRACT', 1, pud)), k.math('MULTIPLY', k.math('MULTIPLY', rr_, .10), pud)); k.l(k.bump(hgt, .6, .03), B['Normal']); mesh('Street', [(-14, -13, 0), (14, -13, 0), (14, 40, 0), (-14, 40, 0)], [(0, 1, 2, 3)], 'street', None, False); [rbox('Line', (.09, 1.1, .004), 'kimono', None, (-1.75, y_, .003), .002) for y_ in (-6.5, -2.6, 1.6, 6, 11)]
# alley: walls packed with signs, pipes, cables, units, windows (abstract glyphs only)
stone('wallm', (.020, .020, .026), (.045, .044, .054), 1., bump=.5); pbr('dirtyg', (.03, .035, .045), .12, 0, .6); emit('winw', (1., .55, .22), 1.3); emit('winc', (.25, .60, .75), 1.0)
def word(par, s, x, z, size, mat, y=-.095):
    o = text(s, size, mat, (x, y, z), font='bahnschrift.ttf', parent=par); o.data.fill_mode = 'NONE'; o.data.bevel_depth = size*.030; o.data.bevel_resolution = 3; o.data.align_y = 'CENTER'; return o
WORDS = iter(['HOTEL', 'TEA', 'INN', 'NOODLES', 'OPEN 24H', 'RAMEN', 'NEON', 'KARAOKE', 'ARCADE', 'BATHS', 'ROOMS'])
def sign(x, y, z, w, h, rz, mat, vert=True, n=4, frame=True):
    e = empty('Sign', (x, y, z), (0, 0, rz)); rbox('Box', (w, .07, h), 'dark', e, (0, 0, 0), .03); L = npa([(-w+.06, -.085, -h+.06), (w-.06, -.085, -h+.06), (w-.06, -.085, h-.06), (-w+.06, -.085, h-.06), (-w+.06, -.085, -h+.06)]); frame and tubes('Sign frame', [(L, .016)], q.choice(('cyan', 'pink', 'green', 'amber')) if q.random() < .5 else mat, e, 8)
    wd = next(WORDS); m_ = len(wd); st = (2*h-.25)/m_
    if vert: [word(e, c, 0, h-.125-st*(i+.5), min(st*1.12, w*2.0), mat) for i, c in enumerate(wd)]
    else: word(e, wd, 0, 0, min(h*1.5, 2*w*.80/(m_*.56)), mat)
    p = {'pink': PK, 'green': GR, 'cyan': CY, 'amber': AM, 'whiteg': (1, .9, .8)}[mat]; l_ = lamp('Sign light', (x-cos(D(rz-90))*-.35, y+sin(D(rz-90))*.35, z), (x+cos(D(rz-90))*5, y+sin(D(rz-90))*5, z-2), max(w, h)*1.2, 46*w*h+16, p); l_.visible_glossy = False
for s in (-1, 1):
    for i, y0 in enumerate((1.5, 7.5, 14., 21.)):
        X = s*(4.3+.15*i); rbox('Building', (1., 3.0, 12), 'wallm', None, (X+s*1.0, y0+1.5, 12), .04)
        for z in np.arange(1.2, 20, 1.55):
            for y_ in np.arange(y0-1.0, y0+4.2, 1.25):
                if q.random() < .72: lit = q.random(); rbox('Window', (.02, .42, .52), 'winw' if lit < .13 else 'winc' if lit < .20 else 'dirtyg', None, (X-s*.01, y_, z), .01); rbox('Sill', (.07, .50, .035), 'dark', None, (X-s*.05, y_, z-.57), .01); q.random() < .35 and rbox('AC', (.20, .34, .24), 'dark', None, (X-s*.20, y_, z-.92), .03)
        for _ in range(5): y_ = q.uniform(y0-1.2, y0+4); tubes('Pipe', [([(X-s*.10, y_, 0), (X-s*.10, y_, 22)], q.uniform(.03, .08))], 'dark', None, 10)
sign(-3.35, 1.0, 5.3, .46, 2.0, 38, 'pink', True, 4); sign(3.45, .6, 5.9, .52, 1.8, -36, 'green', True, 3); sign(-3.0, 4.5, 8.9, .62, 1.5, 24, 'cyan', True, 2); sign(3.1, 4.0, 9.6, 1.0, .46, -22, 'amber', False, 4); sign(3.4, 3.2, 3.0, .75, .34, -40, 'cyan', False, 4); sign(-2.85, 2.6, 2.35, .70, .30, 40, 'amber', False, 4); sign(-2.5, 9.0, 6.2, .5, 1.7, 14, 'amber', True, 4); sign(2.6, 9.0, 6.7, .55, 1.9, -14, 'pink', True, 4); sign(1.9, 15, 9.3, .9, .5, -6, 'green', False, 3); sign(-1.9, 15.5, 9.8, .55, 1.7, 6, 'pink', True, 3); sign(2.2, 15.5, 4.6, .45, 1.3, -8, 'cyan', True, 3)
tubes('Cables', [([(-4.2+8.4*t, y_+dy*t, z_+dz*t-1.6*sg*t*(1-t)*2) for t in np.linspace(0, 1, 40)], q.uniform(.012, .026)) for y_, z_, dy, dz, sg in [(q.uniform(.5, 14), q.uniform(6.5, 12.5), q.uniform(-1.5, 1.5), q.uniform(-1, 1), q.uniform(.2, .7)) for _ in range(26)]], 'rubber', None, 6)
for i, x in enumerate(np.linspace(-3.7, 3.7, 9)): e = empty('Lantern', (x, 5.6+.3*sin(i), 7.35-.9*(1-(x/4)**2)), (0, 0, 0)); sculpt('Lantern', lambda p: ell(p, (0, 0, 0), (.24, .24, .31))+.010*np.sin(p[..., 2]*62), (-.35,)*3, (.35,)*3, .014, 'pinks' if i % 3 else 'amber', e); [tubes('Lantern cap', [([(0, 0, z-.03), (0, 0, z+.03)], .12)], 'gold', e, 16) for z in (-.31, .31)]
tubes('Lantern wire', [([(x, 5.6, 7.35-.9*(1-(x/4)**2)+.34) for x in np.linspace(-4.3, 4.3, 60)], .012)], 'rubber', None, 6)
# far glow and haze wall
k = emit('far', (1, 1, 1), 1); em = [n for n in k.t.nodes if n.type == 'EMISSION'][0]; sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); c = k.mix(k.ramp(sp.outputs[2], 0, 15), (.42, .035, .17), (.020, .016, .055)); c = k.mix(k.math('MULTIPLY', k.ramp(k.noise(.22, 7), .4, .7), .6), c, (.02, .10, .11)); k.l(c, em.inputs[0]); mesh('Far', [(-16, 34, -1), (16, 34, -1), (16, 34, 30), (-16, 34, 30)], [(0, 1, 2, 3)], 'far', None, False)
for i in range(16): w = q.uniform(.6, 1.5); rbox('Tower', (w, .5, q.uniform(5, 11)), 'wallm', None, (q.uniform(-7, 7), q.uniform(28, 32), 4), .05)
# rain: streaks, drips off the umbrella, splashes
pbr('rain', (.85, .88, 1), .08, 0, .7); k = N('drop'); M['drop'] = k.m; k.b.inputs['Base Color'].default_value = (.9, .92, 1, 1); k.b.inputs['Roughness'].default_value = .05; k.b.inputs['Emission Color'].default_value = (.95, .55, .75, 1); k.b.inputs['Emission Strength'].default_value = .35
rn = [([(x, y, z), (x-.07*l_, y, z-l_)], .0017*(1+max(0, -y)*.04)) for x, y, z, l_ in zip(g.uniform(-5, 5, 900), g.uniform(-9, 9, 900), g.uniform(0, 12, 900), g.uniform(.25, 1.0, 900))]; tubes('Rain', rn, 'drop', None, 4)
MU = lambda p: U.matrix_basis@V(p); dr = []
for i in range(NR*2): a = 2*pi*i/(NR*2); b = MU((UR*cos(a), UR*sin(a), prof(1.)[1]-.02)); [dr.append(([b+V((0, 0, -z)), b+V((-.01, 0, -z-l_))], [.007, .003])) for z, l_ in [(g.uniform(0, b.z-.1), g.uniform(.06, .22)) for _ in range(5)] if z+l_ < b.z]
tubes('Drips', dr, 'drop', None, 6); sp_ = []
for _ in range(110): x, y = g.uniform(-4, 4), g.uniform(-7, 5); [sp_.append(([(x, y, .01), (x+cos(a)*.010, y+sin(a)*.010, .030*g.uniform(.5, 1.6)), (x+cos(a)*.022, y+sin(a)*.022, .028)], [.0014, .0012, .0008])) for a in g.uniform(0, 6.3, 6)]
tubes('Splashes', sp_, 'drop', None, 4)
world((.035, .03, .06), .5); studio(.35, PK, (.10, .65, .55)); lamp('Key', (-3.8, -7, 6.2), (0, 0, 3.8), 1.5, 430, (1, .72, .74)); lamp('Rim pink', (-4.0, 4.2, 6.5), (0, 0, 3.6), 1.4, 900, PK); lamp('Rim green', (4.2, 3.8, 5.0), (0, 0, 3.2), 1.4, 720, (.40, 1., .35)); lamp('Fill', (4.5, -8, 2.6), (0, 0, 3), 2.5, 130, (.30, .75, .85)); lamp('Face', (-1.2, -5, 3.0), (0, 0, 4.7), 1, 60, (1, .85, .8))
camera((.15, -14.5, 1.05), (.22, 0, 3.78), 56, roll=-3, fstop=2.0, focus=(0, -.4, 4.6)); shoot()
