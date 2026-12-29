"""RAVE CRYPT: cyber goth in an open coffin. Vinyl puffer, tube hair, goggles, respirator, neon fluffy boots and a scythe made of neon"""
import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py', 'gothkit.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(21); g = np.random.default_rng(41); NEON = (.16, 1., .06)
silver(); emit('neon', NEON, 5.5); emit('neonlow', NEON, 1.6); emit('white', (.85, 1., .80), 5.); furmat('fluff', (.05, .50, .02), (.34, 1., .10), .6); pbr('fluffb', (.04, .34, .02), .9)
k = pbr('vinyl', (.010, .011, .010), .13, 0, .6, coat=.8); k.l(k.bump(k.noise(2.6, 6), .55, .05, k.bump(k.noise(11, 5), .25, .012)), k.b.inputs['Normal'])
k = pbr('tubeb', (.014, .015, .014), .22, 0, .5, coat=.5); pbr('tubeg', (.16, .86, .05), .25, 0, .5, coat=.5); hide_('leather', (.012, .013, .012)); cloth('pants', (.020, .022, .021), (.008, .009, .008), weave=70, r=.7); pbr('rubber', (.016, .017, .016), .48); pbr('gloss', (.008, .008, .008), .14, coat=.7); satin('quilt', (.075, .078, .080), (.010, .010, .011)); pbr('reflect', (.70, .74, .70), .25, .6); pbr('ink', (.004, .008, .004), 1., 0, 0); pbr('dash', (.45, .95, .20), .6)
skinmat('skin', (.62, .55, .53), .10); facemats((.10, .75, .06)); pbr('coffin', (.010, .011, .010), .12, 0, .6, coat=1.)
k = pbr('glass', (.02, .10, .015), .03, 0, 1.); k.b.inputs['Emission Color'].default_value = (*NEON, 1); k.b.inputs['Emission Strength'].default_value = .30
G = empty('Root')
P = Person(G, dict(top='vinyl', sleeve='vinyl', hand='leather', pants='pants', boot='gloss', sole='rubber', skin='skin'), hip=(0, 0, 2.62), hands=((-2.02, -.42, 2.84), (2.02, -.86, 3.52)), poles=((-1, .5, -.2), (1, .5, -.6)), feet=((-.66, -.05, .5), (.66, -.12, .5)), hand=('fist', 'fist'), hand_dir=(None, ((.42, -.90, 0), (-.90, -.42, 0))), toes=((-.24, -1, 0), (.24, -1, 0)), head=(3, 0, 0), seed=31, step=.015)
C_, HB = P.C, P.HB; bpy.context.view_layer.update()
for o in [*P.th, *P.sh]:
    for c in o.children: c.hide_render = True
# ---- head: goggles pushed on the brow, sharp liner, respirator with two filters
HB.location.z += .06; eyes(HB, 'iris', tilt=.34, z=.03, w=.120, h=.145, brow='lash', brow_tilt=.42)
for s in (-1, 1): mesh('Wing', [(s*x, facey(s*x, z)-.006, z) for x, z in ((.33, .07), (.40, .06), (.565, .185), (.42, .115))], [(0, 1, 2, 3)], 'lash', HB, False); [tear(s*x, -.125, l, .013, 'lash', HB) for x, l in ((.20, .10), (.30, .13))]
sculpt('Mask', lambda p: su(np.maximum(box(p, (0, -.30, -.40), (.555, .46, .235), .16), -box(p, (0, .2, -.40), (.50, .60, .19), .1)), ell(p, (0, -.68, -.36), (.27, .24, .23)), .10), (-.7, -1.05, -.75), (.7, .3, -.1), .011, 'rubber', HB)
for s in (-1, 1):
    f = empty('Filter', (s*.40, -.80, -.45), (0, 0, s*34), HB)
    def can(p): r = np.hypot(p[..., 0], p[..., 2]); d = np.maximum(r-.205, np.abs(p[..., 1])-.105)-.02; return np.maximum(d, -(np.maximum(np.abs(((r*17) % 1)-.5)-.22, np.abs(p[..., 1]+.13)-.022)*(1/17)+0*r) if 0 else -9)
    sculpt('Can', can, (-.3, -.2, -.3), (.3, .2, .3), .009, 'gloss', f); [ring((0, -.128, 0), r, .011, 'silver' if j % 2 else 'rubber', f) for j, r in enumerate((.045, .085, .125, .165))]; ring((0, -.110, 0), .205, .017, 'neon', f); rivets([(0, -.13, 0)], [(0, -1, 0)], .032, 'silver', f)
tubes('MaskStrap', [([(x, y, z) for x, y in zip(*rrect(np.linspace(0, 1, 120), .645, .635, 5.))], .036) for z in (-.34,)], 'rubber', HB, 8); rbox('Vent', (.105, .030, .075), 'gloss', HB, (0, -.905, -.35), .03); [rbox('Slot', (.080, .012, .009), 'neon', HB, (0, -.936, -.35+.040*i), .004) for i in (-1, 0, 1)]
gb = empty('Goggles', (0, 0, .40), (-9, 0, 0), HB); tubes('GStrap', [([(x, y, z) for x, y in zip(*rrect(np.linspace(0, 1, 140), .70, .70, 5.))], .030) for z in (-.045, 0, .045)], 'rubber', gb, 8)
for s in (-1, 1):
    e = empty('Eyecup', (s*.265, -.74, .0), (0, 0, s*8), gb); sculpt('Cup', lambda p: np.maximum(np.abs(np.hypot(p[..., 0], p[..., 2])-.185)-.040, np.abs(p[..., 1])-.105)-.014, (-.3, -.2, -.3), (.3, .2, .3), .009, 'silver', e); mesh('GLens', [(.185*r*cos(a), -.075-.045*(1-r*r), .185*r*sin(a)) for r in (0.001, .35, .7, 1.) for a in np.linspace(0, 2*pi, 40, endpoint=False)], [(j*40+i, j*40+(i+1) % 40, (j+1)*40+(i+1) % 40, (j+1)*40+i) for j in range(3) for i in range(40)], 'glass', e)
    spikes([((.215*cos(a), -.05, .215*sin(a)), (cos(a), -.25, sin(a)), .028, .17) for a in np.linspace(0, 2*pi, 13)[:-1]], 'silver', e)
rbox('GBridge', (.055, .035, .035), 'silver', gb, (0, -.80, 0), .015)
# ---- hair: hundreds of rubber tubes, black and neon, tied in two high tails
B, N_, Cr = [], [], []
sculpt('Scalp', lambda p: np.maximum(box(p, (0, .04, .06), (.640, .620, .625), .22), -np.maximum(np.maximum(np.abs(p[..., 0])-.555, p[..., 2]-.33), p[..., 1]+.30)), (-.75, -.75, -.7), (.75, .8, .8), .018, 'tubeb', HB)
for s in (-1, 1):
    root = npa([s*.62, .14, .58]); ring(tuple(root+npa([s*.05, 0, .04])), .20, .055, 'silver', HB, (s*.8, 0, .6)); ring(tuple(root+npa([s*.10, 0, .08])), .215, .022, 'neon', HB, (s*.8, 0, .6))
    for i in range(64):
        a = g.uniform(0, 2*pi); r = .15*math.sqrt(g.random()); p0 = root+npa([-s*.08, r*cos(a), r*sin(a)*.8]); fan = g.normal(0, 1, 3)*npa([.20, .34, .22]); p1 = root+npa([s*.42, 0, .34])+fan*.45; p2 = p1+npa([s*g.uniform(.25, .62), 0, -g.uniform(.10, .45)])+fan*.6; L = g.uniform(.9, 2.1); p3 = p2+npa([s*g.uniform(.0, .28), -.05, -L*.55])+fan*.2; p4 = p3+npa([-s*g.uniform(-.10, .22), -.05, -L*.50]); C = spline([p0, p1, p2, p3, p4], 90); rad = g.uniform(.024, .048); (N_ if i % 3 == 0 else B).append((C, rad*(1+.22*np.sign(np.sin(np.linspace(0, 90+60*L, 90)))) if i % 4 == 1 else np.full(90, rad)))
        if i % 6 == 0: Cr.append((C[-1], C[-1]-C[-4]))
for i in range(44): x = -.60+1.2*(i+.5)/44; B.append((spline([(x*.8, .10, .69), (x*.95, -.36, .68), (x, -.62, .54), (x*1.01, -.675, .34), (x*1.01, -.672, .27-.10*abs(sin(i*2.1))-.25*max(0, abs(x)-.45))], 40), .017))
for s in (-1, 1):
    for i in range(9): y = -.56+.075*i; ln = g.uniform(.9, 1.5); (N_ if i % 3 == 1 else B).append((spline([(s*.60, y, .50), (s*.69, y, .20), (s*.715, y-.02, -.25), (s*(.74+.05*sin(i)), y-.16, -.25-ln*.5), (s*(.72+.08*sin(i*2)), y-.22, -.25-ln)], 60), .028))
tubes('TubesB', B, 'tubeb', HB, 10); tubes('TubesG', N_, 'tubeg', HB, 10); spikes([(tuple(p), tuple(d), .046, .13) for p, d in Cr], 'silver', HB)
# ---- vinyl puffer: fat quilted rolls, high collar, neon piping and zip
def puffer(p):
    z = p[..., 2]; roll = np.abs(np.cos((z+.02)*pi/.44))**.75; w = .075*roll; d = box(p, (0, 0, .06), (1.10, .62, .96), .24)-w-.02+folds(p, .028, 77, 2.6, .3); op = np.maximum(np.abs(p[..., 0])-.05-.24*np.clip(z-.35, 0, 1), p[..., 1]+.30); return np.maximum(np.maximum(d, -op), -box(p, (0, 0, 1.05), (.52, .44, .5), .12))
sculpt('Puffer', puffer, (-1.35, -.9, -1.05), (1.35, .9, 1.25), .014, 'vinyl', C_); col = lambda p: np.maximum(np.maximum(box(p, (0, .03, 1.12), (.86, .76, .26), .20)-.05*np.abs(np.cos((p[..., 2]-1.12)*pi/.26)), -box(p, (0, .0, 1.2), (.665, .60, .6), .15)), -np.maximum(np.abs(p[..., 0])-.34, p[..., 1]+.2)); sculpt('CollarP', col, (-1.05, -1., .8), (1.05, 1., 1.5), .014, 'vinyl', C_)
for s in (-1, 1): tubes('Pipe', [(spline([(s*.07, -.705, -.86), (s*.07, -.715, -.2), (s*.07, -.71, .34), (s*.22, -.70, .72), (s*.34, -.70, .96)], 60), .020)], 'neon', C_, 10); rbox('Pocket', (.27, .022, .035), 'reflect', C_, (s*.62, -.735, -.30), .012, rot_=(0, s*16, 0)); [rbox('Tab', (.115, .030, .055), 'gloss', C_, (s*.23, -.74, z), .015) for z in (-.62, -.12)]
for z in (-.62, -.12): sculpt('Clasp', lambda p: np.maximum(box(p, (0, 0, 0), (.095, .035, .070), .02), -box(p, (0, -.03, 0), (.055, .03, .030), .01)), (-.12, -.06, -.1), (.12, .06, .1), .007, 'silver', empty('q', (0, -.765, z), parent=C_))
text('XIII', .30, 'dash', (.62, -.742, .20), font='impact.ttf', depth=.008, parent=C_); bat((-.62, -.77, .30), .22, 'silver', C_)
for i, s in enumerate((-1, 1)):
    u, l = P.up[i], P.lo[i]
    for b_, L, r_ in ((u, 1.0, .60), (l, .72, .59)): sculpt('PSleeve', lambda p: np.maximum(box(p, (0, 0, -L/2+.02), (r_, r_, L/2+.10), .22)-.070*np.abs(np.cos((p[..., 2]+.05)*pi/.36))**.75+folds(p, .024, 80+i, 2.6, .3), -(p[..., 2]+L+.06)), (-.8, -.8, -1.2), (.8, .8, .4), .015, 'vinyl', b_)
    tubes('ArmNeon', [([(x, y, -.47) for x, y in zip(*rrect(np.linspace(0, 1, 90), .635, .635, 5.))], .022)], 'neon', u, 8); rbox('Patch', (.022, .20, .15), 'reflect', u, (s*.665, 0, -.12), .01); spikes([((s*(.12+.16*j), y, .245), (s*.1, 0, 1), .058, .28) for j in range(3) for y in (-.28, 0, .28)], 'silver', u); belt(l, -.80, .475, .475, .075, 'leather', buckle=.0, studs=2)
    h = P.ha[i]; spikes([((-.285+.19*j, -.34, .125), (0, -.75, .65), .045, .14) for j in range(4)], 'silver', h)
# ---- trousers with reflective tape and hanging straps
for i, s in enumerate((-1, 1)):
    fx = V((s*.66, (-.05, -.12)[i], 0))
    def leg(p): t = np.clip((2.58-p[..., 2])/2.2, 0, 1); cx = s*.50+(fx.x-s*.50)*t; cy = fx.y*t; w = .51+.08*t; qx, qy = p[..., 0]-cx, p[..., 1]-cy; d = np.maximum((np.abs(qx)**5+np.abs(qy)**5)**.2-w, np.maximum(p[..., 2]-2.58, .9-p[..., 2])); return d+folds(np.stack([qx, qy, p[..., 2]], -1), .045, 21+i, 1.9, .8*s)
    sculpt('Trouser', leg, (s*.58-.85, -.85, .8), (s*.58+.85, .85, 2.65), .016, 'pants', G)
    for z in (2.02, 1.72): t = (2.58-z)/2.2; w = .515+.08*t; tubes('Tape', [([(s*.50+(fx.x-s*.50)*t+x, fx.y*t+y, z+dz) for x, y in zip(*rrect(np.linspace(0, 1, 90), w, w, 5.))], .026) for dz in (-.03, .0, .03)], 'reflect', G, 8)
    f = P.ft[i]; e = empty('Calf', (fx.x, fx.y, 0), (0, 0, s*13), G); legw = sculpt('Warmer', lambda p: box(p, (0, 0, .92), (.60+.12*np.clip(.95-0, 0, 1)*0, .60, .40), .25)-.13*np.clip((1.05-p[..., 2])/.6, 0, 1), (-.95, -.95, .3), (.95, .95, 1.5), .03, 'fluffb', e); bpy.context.view_layer.update(); fur([legw], 5200, .30, .0066, 'fluff', None, 60+i, .75, clump=.5)
    rbox('Platform', (.60, .80, .235), 'gloss', f, (0, -.22, -.62), .07); [rbox('Strip', (.612, .812, .020), 'neon', f, (0, -.22, z), .012) for z in (-.52, -.70)]; spikes([((x, -1.01+.4*max(0, abs(x)-.40), -.61), (x*.3, -1, 0), .046, .16) for x in np.linspace(-.48, .48, 7)], 'silver', f); sculpt('Toe', lambda p: np.maximum(np.maximum(bootf(p)-.030, p[..., 1]+.46), -(p[..., 2]+.34)), (-.62, -1., -.45), (.62, -.4, .2), .012, 'silver', f)
belt(P.T, -.04, 1.03, .54, .10, 'leather', buckle=.15, studs=2); t = np.linspace(0, 1, 60)[:, None]
for a, b, sag in (((-.7, -.62, -.06), (.2, -.62, -.06), .42), ((-.2, -.62, -.06), (.8, -.62, -.06), .60)): chain(npa(a)+(npa(b)-npa(a))*t+npa([0, 0, -sag])*4*t*(1-t)+npa([0, -.10, 0])*np.sin(t*pi), .040, 'silver', P.T)
# ---- neon scythe
W_ = npa(P.ha[1].matrix_local.translation); hx, hy = W_[0]+.0, W_[1]-.0; tubes('Pole', [([(hx, hy, z) for z in np.linspace(-.38, 7.05, 80)], .068+.012*(np.sin(np.linspace(0, 60, 80)) > .6))], 'gloss', G, 18); [ring((hx, hy, z), .085, .020, 'silver', G, (0, 0, 1)) for z in (.2, 1.3, 2.4, 4.5, 5.6, 6.3, 6.95)]; tubes('PoleNeon', [([(hx+.082*cos(a), hy+.082*sin(a), 4.6+1.6*a/14) for a in np.linspace(0, 14, 160)], .013)], 'neon', G, 8)
ou = spline([(hx+.18, hy, 6.72), (hx-.5, hy, 7.12), (hx-1.4, hy, 7.16), (hx-2.3, hy, 6.72), (hx-2.95, hy, 5.98)], 70); inn = spline([(hx-2.95, hy, 5.98), (hx-2.2, hy, 6.42), (hx-1.4, hy, 6.68), (hx-.6, hy, 6.62), (hx+.18, hy, 6.38)], 70); slab('Blade', [(x, z) for x, y, z in np.vstack([ou, inn[1:-1]])], .035, 'gloss', G, .010).location.y = hy
tubes('BladeNeon', [(ou+npa([0, -.03, 0]), .034), (inn+npa([0, -.03, 0]), .034), (np.vstack([ou[8:60]*.55+inn[::-1][8:60]*.45])+npa([0, -.04, 0]), .014)], 'neon', G, 12); sculpt('Socket', lambda p: ell(p, (hx, hy, 6.56), (.20, .16, .30)), (hx-.3, hy-.3, 6.1), (hx+.3, hy+.3, 7.), .014, 'silver', G); rivets([(hx, hy-.15, 6.56)], [(0, -1, 0)], .075, 'ruby', G)
# ---- the coffin: black shell, quilted lining, light strips, cables
Q = [(-.98, -.42), (-1.92, 5.05), (-1.22, 7.72), (1.22, 7.72), (1.92, 5.05), (.98, -.42)]; Q = [(x*1.18, z) for x, z in Q]; sh = lambda k_, dz=0: [(x*k_, 3.65+(z-3.65)*(1-(1-k_)*.62)+dz) for x, z in Q]
pr = [(1.10, 1.55), (1.10, .02), (1.085, -.03), (.985, -.03), (.97, .0), (.97, 1.35)]; v = [(x, y+.55, z) for k_, y in pr for x, z in sh(k_)]; o = mesh('Shell', v, npa([(j*6+i, j*6+(i+1) % 6, (j+1)*6+(i+1) % 6, (j+1)*6+i) for j in range(5) for i in range(6)]), 'coffin', None, False); b = o.modifiers.new('b', 'BEVEL'); b.width = .03; b.segments = 3
mesh('Back', [(x, 1.95, z) for x, z in sh(1.05)], [tuple(range(6))], 'quilt', None, False)
import bmesh
def inside(x, z): return all((Q[(i+1) % 6][0]*.97-Q[i][0]*.97)*(z-Q[i][1])-(Q[(i+1) % 6][1]-Q[i][1])*(x-Q[i][0]*.97) < .0 for i in range(6))
X = []; pad = [(cos(a)*r, -h, sin(a)*r) for r, h in ((1., 0), (.86, .30), (.55, .62), (.2, .74), (.012, .75)) for a in np.linspace(0, 2*pi, 24, endpoint=False)]+[(0, -.75, 0)]; sq = lambda x, z: (x/(abs(x)**2.6+abs(z)**2.6)**(1/2.6)*math.hypot(x, z) if x or z else 0, z/(abs(x)**2.6+abs(z)**2.6)**(1/2.6)*math.hypot(x, z) if x or z else 0); pad = [(sq(x, z)[0], y, sq(x, z)[1]) for x, y, z in pad]; pf = [(j*24+i, j*24+(i+1) % 24, (j+1)*24+(i+1) % 24, (j+1)*24+i) for j in range(4) for i in range(24)]; bt = []; c45 = cos(pi/4)
for i in range(-9, 10):
    for j in range(-2, 24):
        x, z = .36*i, .36*j-.3
        if (i+j) % 2 == 0 and inside(x*.98, z): X.append(npa([[c45*.262, 0, -c45*.262, x], [0, .30, 0, 1.94], [c45*.262, 0, c45*.262, z]]))
        elif inside(x, z): bt.append((x, 1.90, z))
stamp('Quilt', pad, pf, npa(X), 'quilt', None); 
Lr = [npa([x, .50, z]) for x, z in sh(1.035)]; tubes('CoffinNeon', [([Lr[i]+(Lr[(i+1) % 6]-Lr[i])*w for w in np.linspace(.02, .98, 20)], .042) for i in range(5)], 'neon', None, 12); L2 = [npa([x, 1.72, z]) for x, z in sh(.93)]; tubes('CoffinNeon2', [([L2[i]+(L2[(i+1) % 6]-L2[i])*w for w in np.linspace(.02, .98, 20)], .030) for i in range(5)], 'neon', None, 10)
for i in range(5):
    a, b = [npa([x, .515, z]) for x, z in (sh(1.092)[i], sh(1.092)[i+1])]; rivets([tuple(a+(b-a)*w) for w in np.linspace(.08, .92, 11)], [(0, -1, 0)]*11, .036, 'silver', None)
CB = []
for i in range(16): s = 1 if i % 2 else -1; x0 = s*g.uniform(1.0, 2.2); z0 = 7.55-abs(x0)*.4 if i < 6 else g.uniform(.5, 5.5); a = npa([s*g.uniform(1.6, 2.0), 1.7, g.uniform(2.5, 7.)]); b = npa([s*.6, .75, 2.9+g.uniform(.2, 1.6)]); CB.append((spline([a, (a+b)/2+npa([s*.2, 0, -g.uniform(.4, 1.1)]), b], 50), g.uniform(.028, .055)))
for i in range(10): s = -1 if i < 5 else 1; CB.append((spline([(s*1.35, .7, -.25), (s*g.uniform(1.6, 2.2), -.5, -.30), (s*g.uniform(2.4, 3.2), -g.uniform(.9, 2.2), -.31), (s*g.uniform(2.8, 4.4), -g.uniform(1.6, 3.4), -.31), (s*6., -g.uniform(1., 3.), -.31)], 80), g.uniform(.030, .052)))
tubes('Cables', CB, 'rubber', None, 12)
# ---- set: acid green room
k = pbr('wall', (.22, .62, .03), .9, 0, .1); k.l(k.mix(k.ramp(k.noise(.25, 8, rough=.6), .3, .7), (.085, .30, .012), (.15, .43, .026)), k.b.inputs['Base Color']); pr = [(-30, -.365)]+[(4.5+2.5*sin(a), 2.135-2.5*cos(a)) for a in np.linspace(0, pi/2, 20)]+[(7, 40)]; mesh('Cyc', [(x, y, z) for y, z in pr for x in (-40, 40)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(pr)-1)], 'wall')
text('Rave Crypt', 2.32, 'ink', (0, 6.8, 9.35), font='OLDENGL.TTF', depth=.01)
world((.45, .75, .35), .16); studio(1.0, (.95, 1., .92), (.45, .95, .35)); lamp('Key', (-6, -11, 9), (0, 0, 3.8), 2.4, 1500, (1, 1, .96)); lamp('Fill', (8, -10, 4), (0, 0, 3), 5, 380, (.80, 1, .72)); lamp('RimL', (-6, 2.2, 7), (0, 0, 4), 2, 900, (.55, 1, .40)); lamp('RimR', (6, 2.2, 7), (0, 0, 4), 2, 900, (.55, 1, .40)); lamp('Low', (0, -10, .4), (0, 0, 2), 3, 240, (.92, 1, .88)); lamp('Wall', (0, 0, 15), (0, 7, 6), 6, 900, (.95, 1, .85))
camera((0, -30, 3.7), (0, 0, 4.72), 92, fstop=16, focus=(0, -.8, 5)); shoot()
