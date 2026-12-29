"""NOCTURNE: gothic fashion cover. Brocade coat with a blood lining, chrome rib cage, rose window halo, one black rose"""
import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py', 'gothkit.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(3); g = np.random.default_rng(13)
silver(); brocade('coat', (.0075, .007, .008), (.040, .036, .040)); satin('lining', (.50, .008, .020), (.16, .002, .008)); hide_('leather', (.012, .011, .012)); hide_('vest', (.020, .018, .020)); cloth('pants', (.016, .015, .017), (.007, .007, .008), weave=64, r=.8, sheen=.2); cloth('bone', (.74, .70, .64), (.50, .46, .41), weave=70, dirt=.35)
pbr('gloss', (.008, .007, .008), .16, coat=.6); pbr('rubber', (.012, .012, .013), .5); skinmat('skin', (.74, .66, .62), .10); hairmat('hair', (.60, .58, .57), (.88, .86, .84), .36); facemats((.75, .010, .015)); pbr('lip', (.030, .004, .008), .28, coat=.3); pbr('roseb', (.16, .003, .010), .50, 0, .3); pbr('stem', (.012, .022, .012), .5)
G = empty('Root')
P = Person(G, dict(top='vest', sleeve='coat', hand='leather', pants='pants', boot='gloss', sole='rubber', skin='skin'), hip=(0, 0, 2.62), hands=((-2.06, -.34, 2.86), (2.02, -.86, 3.92)), poles=((-1, .5, -.2), (.35, .5, -1)), feet=((-.60, -.05, .5), (.60, -.18, .5)), hand=('palm', 'palm'), hand_dir=(((-.12, -.12, -1), (.35, -1, 0)), ((.72, -.62, .30), (-.25, .05, 1))), toes=((-.22, -1, 0), (.22, -1, 0)), head=(0, 0, 0), seed=9, step=.015)
C_, HB = P.C, P.HB
# ---- head: pale face, heavy lashes, ink tears, long white hair cut blunt
eyes(HB, 'iris', tilt=.10, z=-.02, w=.120, h=.150, brow='lash', brow_tilt=.10)
for s in (-1, 1):
    for x, l, w in ((.180, .20, .015), (.240, .40, .022), (.305, .17, .014)): tear(s*x, -.15, l, w, 'lash', HB)
mouth(HB, z=-.375, w=.135, bend=-.022, mat='lip', t=.019)
sculpt('Scalp', lambda p: np.maximum(box(p, (0, .03, .04), (.650, .625, .640), .22), -np.maximum(np.maximum(np.abs(p[..., 0])-.57, p[..., 2]-.36), p[..., 1]+.30)), (-.75, -.75, -.75), (.75, .8, .8), .018, 'hair', HB)
L = []
for i in range(74):                                                    # fringe
    x = -.60+1.20*(i+.5)/74+q.uniform(-.012, .012); e = .118+.030*sin(i*1.7)+q.uniform(-.03, .03)-.10*max(0, abs(x)-.42)
    L.append(ribbon([(x*.35, .02, .715), (x*.72, -.36, .705), (x*.95, -.60, .56), (x, -.672, .36), (x*1.01, -.680, e)], q.uniform(.016, .034), .016, (1, 0, 0)))
for s in (-1, 1):                                                      # curtains in front of the shoulders
    for i in range(58):
        t = i/57; y = -.60+.52*t; x0 = .66+.03*q.random(); xe = .70+.16*t+q.uniform(-.06, .06); ln = -1.75-.55*(1-t)+q.uniform(-.28, .12); yf = -.845-.05*q.random()-.02*sin(i)
        L.append(ribbon([(s*.25, y*.4, .715), (s*.56, y*.85, .67), (s*x0, y, .42), (s*(x0+.015), y*.6-.26, -.08), (s*(x0+.01-.05*(1-t)), yf+.03, -.46), (s*(xe-.13), yf-.01, -.95), (s*(xe-.17+q.uniform(-.03, .03)), yf-.02, ln)], q.uniform(.018, .045), .018, (.25*s, 1, 0) if t > .15 else (1, .5*s, 0)))
    for i in range(60): y = -.45+1.05*i/59; L.append(ribbon([(s*.2, y*.6, .72), (s*.60, y, .62), (s*.675, y, .20), (s*(.69+.02*q.random()), y, -.35), (s*.66, y+.02, -.78+q.uniform(-.1, .1))], q.uniform(.02, .04), .016, (0, 1, 0)))
locks('Hair', L, 'hair', HB); part = tubes('Clip', [([(.665, -.42, .20), (.700, -.30, .24), (.690, -.12, .22)], .022)], 'silver', HB, 8)
for s in (-1, 1): chain([(s*.72, -.30, -.10), (s*.73, -.31, -.30), (s*.735, -.32, -.52)], .030, 'silver', HB); bat((s*.74, -.36, -.62), .17, 'silver', HB)
# ---- rose window halo
H_ = empty('Halo', (0, .62, .10), (0, 0, 0), HB); c_ = lambda r, x=0, z=0, n=160, a0=0, a1=2*pi: [(x+r*cos(a), 0, z+r*sin(a)) for a in np.linspace(a0, a1, n)]
tubes('Rings', [(c_(1.02), .036), (c_(1.09), .016), (c_(1.62), .050), (c_(1.70), .018)], 'silver', H_, 12); it = []; sp_ = []
for i in range(16):
    a = 2*pi*i/16; b = a+pi/16; it.append((c_(.195, 1.355*cos(a), 1.355*sin(a), 40), .026)); it.append((c_(.085, 1.355*cos(a), 1.355*sin(a), 30), .016)); it.append(([(r*cos(b), 0, r*sin(b)) for r in (1.02, 1.62)], .020))
    for k in range(4): w = a+k*pi/2; it.append(([(1.355*cos(a)+r*cos(w), 0, 1.355*sin(a)+r*sin(w)) for r in (.085, .195)], .012))
for i in range(48):
    a = 2*pi*i/48; l = (.78, .24, .44, .24)[i % 4]; sp_.append(((1.68*cos(a), 0, 1.68*sin(a)), (cos(a), 0, sin(a)), .062 if i % 4 == 0 else .038, l))
tubes('Tracery', it, 'silver', H_, 10); spikes(sp_, 'silver', H_); rivets([(1.62*cos(a), -.05, 1.62*sin(a)) for a in np.linspace(0, 2*pi, 65)[:-1]], [(0, -1, 0)]*64, .022, 'silver', H_)
rivets([(1.355*cos(a), -.03, 1.355*sin(a)) for a in np.linspace(0, 2*pi, 17)[:-1]], [(0, -1, 0)]*16, .050, 'ruby', H_)
# ---- coat: open front, waist held in, skirt with deep folds and a torn hem
def side(u, v, off=0., op=0.):
    """u runs from the left front edge round the back to the right front edge"""
    gap = .33+.10*np.clip(1-v*3, 0, 1)-.05*np.exp(-((v-.40)/.10)**2)+.36*np.clip(v-.42, 0, 1); a = 1.5*pi+gap+u*(2*pi-2*gap); fl = max(0, v-.33); hx, hy = 1.09+.02*v+1.02*fl**1.25+off, .60+.06*v+1.25*fl**1.2+off; x, y = rrect(np.array([a/(2*pi)]), hx, hy, 5.-2.4*min(1, fl*2.2)); x, y = float(x[0]), float(y[0])
    am = .17*min(1, fl*1.9); ph = u*2*pi*9+.6*sin(u*21)+v*.8; w = am*(cos(ph)+.35*cos(2*ph+1))+.018*sin(u*95+v*7)*min(1, v*3); r = math.hypot(x, y); x += x/r*w; y += y/r*w; ed = max(0, 1-min(u, 1-u)/.045); y -= .10*ed*(.3+fl*1.5); x += (1 if u < .5 else -1)*0
    return x, y
def coatf(u, v, off=0.): x, y = side(u, v, off); return (x, y, 1.03-4.56*v-(.16*abs(sin(u*41))**3+.07*sin(u*133)*sin(u*57))*max(0, v-.93)/.07+.05*max(0, 1-v*8)*0)
drape('Coat', lambda u, v: coatf(u, v), 620, 190, 'coat', C_, .022); drape('Lining', lambda u, v: coatf(u, v*.995, -.040), 420, 140, 'lining', C_, .012)
for u in (.0, 1.): tubes('Edge', [([coatf(u, v, .012) for v in np.linspace(0, .985, 200)], .026)], 'silver', C_, 10); stitch([coatf(abs(u-.012), v, .016) for v in np.linspace(.01, .98, 400)], 'thread', C_)
rivets([coatf(u, v, .02) for u in (.030, .970) for v in np.linspace(.30, .95, 34)], [(0, -1, 0)]*68, .026, 'silver', C_)
for s in (-1, 1):                                                      # wide lapels, blood side out
    def lap(u, v): x = s*(.40+.13*v+(.10+.42*sin(min(1, v*1.12)*pi*.86)**.8)*u); return (x, -.655-.10*sin(u*pi*.75)-.02*v+.10*max(0, abs(x)-.92), .98-1.55*(1-v)-.16*u*(1-v)+.05*u)
    drape('Lapel', lap, 30, 90, 'lining', C_, .022); tubes('LapelEdge', [([lap(1, v) for v in np.linspace(.0, 1, 90)], .016)], 'silver', C_, 8); [rivets([lap(.86, v)], [(0, -1, 0)], .034, 'silver', C_) for v in np.linspace(.25, .92, 7)]
# ---- standing collar
def col(u, v, off=0.):
    a = 1.5*pi+1.02+u*(2*pi-2.04); hx, hy = .92+.46*v**1.3+off, .54+.44*v**1.3+off; x, y = rrect(np.array([a/(2*pi)]), hx, hy, 3.6); f = abs(2*u-1); h = .92-.10*sin(pi*f)+.30*max(0, f-.72)/.28; return (float(x[0]), float(y[0])-.10*v*f**4, .97+h*v)
drape('Collar', lambda u, v: col(u, v), 240, 50, 'leather', C_, .026); drape('CollarIn', lambda u, v: col(u, v*.985, -.036), 240, 50, 'lining', C_, .014)
tubes('CollarEdge', [([col(u, 1.) for u in np.linspace(0, 1, 260)], .026), ([col(0, v) for v in np.linspace(0, 1, 40)], .026), ([col(1, v) for v in np.linspace(0, 1, 40)], .026)], 'silver', C_, 10); spikes([(col(u, 1.), npa(col(u, 1.))-npa(col(u, .8)), .036, .20) for u in np.linspace(.02, .98, 30)], 'silver', C_)
# ---- chrome rib cage over a laced corset
R = []
for i in range(6):
    z0 = .66-.205*i; o = 1-.055*i-.02*max(0, i-3)
    for s in (-1, 1): C = spline([(s*.045, -.60, z0), (s*.20, -.70, z0+.055), (s*.42*o, -.74, z0+.035), (s*.66*o, -.70, z0-.075), (s*.80*o, -.60, z0-.21)], 40); R.append((C, .046*np.sin(np.linspace(.75, 2.75, 40))**.7+.006))
tubes('Ribs', R, 'silver', C_, 16); sculpt('Sternum', lambda p: su(path(p, [((0, -.62, .74), .085), ((0, -.66, .40), .060), ((0, -.66, -.10), .055), ((0, -.62, -.52), .030), ((0, -.60, -.70), .008)], .05), path(np.stack([np.abs(p[..., 0]), p[..., 1], p[..., 2]], -1), [((0, -.63, .76), .060), ((.24, -.62, .86), .050), ((.50, -.55, .90), .030)], .04), .06), (-.65, -.85, -.8), (.65, -.45, 1.02), .012, 'silver', C_)
rivets([(0, -.725, z) for z in np.linspace(.62, -.42, 6)], [(0, -1, 0)]*6, .030, 'ruby', C_)
for i in range(7):
    z = -.55-.075*i
    for s in (-1, 1): ring((s*.17, -.545, z), .024, .009, 'silver', C_)
tubes('Laces', [([(s*.17, -.55, -.55-.075*i), (0, -.60, -.5875-.075*i), (-s*.17, -.55, -.625-.075*i)], .013) for i in range(6) for s in (-1, 1)], 'lining', C_, 8)
# ---- choker, belts, chains
for z, r in ((1.045, .075),): tubes('Choker', [([(x, y, z) for x, y in zip(*rrect(np.linspace(0, 1, 120), .40, .38, 4.))], r)], 'leather', C_, 14); spikes([((x*1.13, y*1.13, z), (x, y, 0), .034, .15) for x, y in zip(*rrect(np.linspace(0, 1, 23)[:-1], .40, .38, 4.))], 'silver', C_)
belt(C_, -1.00, 1.03, .53, .105, 'leather', tilt=.0, buckle=.16); belt(P.T, -.16, 1.05, .55, .085, 'leather', tilt=.16, buckle=0, studs=2)
for a, b, sag, r in (((-.62, -.66, -1.02), (.66, -.66, -1.02), .34, .048), ((-.70, -.68, -1.04), (.52, -.68, -1.03), .58, .040), ((-.34, -.69, .52), (.34, -.69, .52), .30, .026), ((-.44, -.70, .60), (.44, -.70, .60), .52, .030)): t = np.linspace(0, 1, 60)[:, None]; A_, B_ = npa(a), npa(b); chain(A_+(B_-A_)*t+npa([0, 0, -sag])*4*t*(1-t)+npa([0, -.10, 0])*np.sin(t*pi), r, 'silver', C_)
bat((0, -.86, .02), .24, 'silver', C_); bat((-.08, -.80, -1.70), .30, 'silver', C_)
# ---- shoulders and sleeves
for i, s in enumerate((-1, 1)):
    u, l = P.up[i], P.lo[i]; sculpt('Cap', lambda p: np.maximum(su(box(p, (0, 0, -.10), (.560, .560, .42), .17), ell(p, (0, 0, .20), (.50, .50, .24)), .12), -(p[..., 2]+.30+.10*np.abs(p[..., 0]))), (-.7, -.7, -.5), (.7, .7, .6), .015, 'leather', u); rim(.565, .565, -.315, .028, 'silver', u, 6.); Q = []
    for r_, n_, h_ in ((.15, 5, .42), (.36, 11, .30)):
        for k in range(n_): a = 2*pi*k/n_+.3; x, y = r_*cos(a)*1.1, r_*sin(a)*1.1; Q.append(((x, y, .40-.55*r_*r_), (x*1.5, y*1.5, 1), .062, h_))
    for t in np.linspace(0, 1, 21)[:-1]: x, y = [float(w[0]) for w in rrect(npa([t]), .56, .56, 6.)]; Q.append(((x, y, -.06), (x, y, .1), .045, .13))
    spikes(Q, 'silver', u)
    for z, m_ in ((-.60, 1), (-.80, 0)): belt(u, z, .50, .50, .060, 'leather', buckle=.10 if m_ else 0, studs=1)
    def cuff(t, v, off=0., m=9, am=.075): x, y = rrect(npa([t]), .49+.36*v**1.5+off, .49+.36*v**1.5+off, 5.-1.8*v); w = 1+am*v*cos(t*2*pi*m)/.8; return (float(x[0])*w, float(y[0])*w, -.28-.62*v)
    drape('Cuff', lambda a, v: cuff(a, v), 260, 40, 'coat', l, .02); drape('CuffIn', lambda a, v: cuff(a, v*.99, -.034), 260, 40, 'lining', l, .012); tubes('CuffRim', [([cuff(t, 1) for t in np.linspace(0, 1, 300)], .022)], 'silver', l, 8); drape('Frill', lambda a, v: cuff(a, .15+v*(1.02+.07*abs(sin(a*2*pi*18))), -.10, 18, .13), 500, 34, 'bone', l, .010); belt(l, -.24, .50, .50, .055, 'leather', buckle=.09 if i else .1)
# chrome claws on both open hands
for h, mr in ((P.ha[0], 1), (P.ha[1], -1)):
    m_ = empty('Mir', parent=h); m_.scale = (1.05*mr, 1.05, 1.05)
    for (x, sp1, l1) in ((-.29, -.16, .40), (-.10, -.05, .50), (.10, .05, .48), (.28, .16, .38)):
        a = npa([x+sp1*.72, -.075, -.18-l1*.68]); b = npa([x+sp1*1.02, -.12, -.18-l1*1.0]); tip = b+npa([sp1*.35, -.16, -.34]); C = spline([a, b, (b+tip)/2+npa([0, -.02, 0]), tip], 30); tubes('Claw', [(C, np.r_[np.linspace(.112, .098, 14), .098*(1-np.linspace(0, 1, 16)**1.3)+.003])], 'silver', m_, 18); ring(tuple(a), .108, .020, 'silver', m_, tuple(b-a))
h = P.ha[0]
spikes([((-.27+.18*i, -.20, .12), (0, -1, .1), .045, .13) for i in range(4)], 'silver', h)
for o in [*P.th, *P.sh]:
    for c in o.children: c.hide_render = True
# ---- wide trousers with cross straps, platform boots
for i, s in enumerate((-1, 1)):
    fx = V((s*.60, (-.05, -.18)[i], 0))
    def leg(p):
        t = np.clip((2.58-p[..., 2])/2.35, 0, 1); cx = s*.50+(fx.x-s*.50)*t; cy = fx.y*t; w = .50+.20*t**1.6; qx, qy = p[..., 0]-cx, p[..., 1]-cy; a = np.arctan2(qy, qx); d = np.maximum((np.abs(qx)**5+np.abs(qy)**5)**.2-w-.045*np.cos(a*7+s+t*2)*t, np.maximum(p[..., 2]-2.58, .235+.02*np.sin(a*9)-p[..., 2])); pp = np.stack([qx, qy, p[..., 2]], -1); return d+folds(pp, .040, 21+i, 1.7, .8*s)
    sculpt('Wide', leg, (s*.55-1.0, -1.05, .15), (s*.55+1.0, .95, 2.65), .017, 'pants', G)
    for z, w, b_ in ((1.80, .545, .11), (1.30, .60, .11), (.76, .655, .10)): t = (2.58-z)/2.35; e = empty('B', (s*.50+(fx.x-s*.50)*t, fx.y*t, z), (0, s*5, 0), G); belt(e, 0, w, w, .055, 'leather', buckle=b_, studs=1)
    f = P.ft[i]
    rbox('Platform', (.57, .76, .16), 'gloss', f, (0, -.22, -.685), .07); rbox('Heel', (.50, .22, .12), 'silver', f, (0, .40, -.70), .03); rim(.585, .775, -.225, .020, 'silver', empty('q', (0, -.22, -.46), parent=f), 5.); spikes([((x, -.985+.12*max(0, abs(x)-.38)*4, -.69), (x*.3, -1, 0), .050, .15) for x in np.linspace(-.46, .46, 7)], 'silver', f)
    sculpt('Toe', lambda p: np.maximum(np.maximum(bootf(p)-.030, p[..., 1]+.46), -(p[..., 2]+.34)), (-.62, -1., -.45), (.62, -.4, .2), .012, 'silver', f)
for a, b in (((-.20, -.70, 1.80), (.20, -.72, 1.80)), ((-.24, -.78, 1.30), (.24, -.82, 1.30))): t = np.linspace(0, 1, 40)[:, None]; chain(npa(a)+(npa(b)-npa(a))*t+npa([0, -.06, -.16])*4*t*(1-t), .036, 'silver', G)
# ---- the black rose
bpy.context.view_layer.update(); W_ = P.ha[1].matrix_local@V((0, -.20, -.18)); rose((W_.x, W_.y, W_.z+.44), .56, 'roseb', G, (-.28, -.80, .72)); [leaf_((W_.x, W_.y, W_.z+.16), d, .52, 'stem', G) for d in ((1, -.5, .05), (-1, -.45, .10), (.1, -1, -.15), (-.6, .6, .2))]
l = P.lo[1]; w = np.linspace(0, 1, 110); a_ = w*4.4*pi+.6; rr_ = .56+.10*(1-w); vx, vy = rrect((a_/(2*pi)) % 1, 1, 1, 5.); C = np.stack([vx*rr_, vy*rr_, -.95+1.15*w], 1); tubes('Briar', [(C, .034*(1-.5*w))], 'stem', l, 10); spikes([(tuple(C[k]), (C[k][0], C[k][1], .25), .026, .14) for k in range(3, 108, 6)], 'stem', l)
# ---- set: blood red room, black floor like glass, petals
k = pbr('wall', (.42, .006, .012), .85, 0, .15); k.l(k.mix(k.ramp(k.noise(.30, 8, rough=.65), .30, .72), (.20, .002, .005), (.36, .005, .010)), k.b.inputs['Base Color']); mesh('Wall', [(-40, 5, -20), (40, 5, -20), (40, 5, 40), (-40, 5, 40)], [(0, 1, 2, 3)], 'wall', None, False)
k = pbr('floor', (.010, .004, .005), .14, 0, .5, coat=.5); k.l(k.math('ADD', .10, k.math('MULTIPLY', k.noise(1.2, 8, rough=.7), .16)), k.b.inputs['Roughness']); mesh('Floor', [(-40, -30, -.352), (40, -30, -.352), (40, 5, -.352), (-40, 5, -.352)], [(0, 1, 2, 3)], 'floor', None, False)
pbr('ink', (.002, .001, .002), 1., 0, 0); text('Nocturne', 2.62, 'ink', (0, 4.9, 8.02), font='OLDENGL.TTF', depth=.01); 
for s, t_ in ((-1, 'WORN AFTER'), (1, 'MIDNIGHT')): text(t_, .26, 'ink', (s*2.62, 4.9, 7.12), font='georgiab.ttf', spacing=1.25)
X = []
for _ in range(46): x = g.uniform(-3.4, 3.4); y = g.uniform(-2.6, 1.6); X.append((x, y))
petals(X, -.345, .15, 'roseb', None, 5)
world((.20, .10, .11), .10); studio(.9, (1., .94, .90), (.75, .70, .80)); lamp('Key', (-6, -10, 10), (0, 0, 4.2), 2.6, 1500, (1, .96, .93)); lamp('Fill', (8, -11, 4), (0, 0, 2.6), 5, 420, (1, .86, .84)); lamp('RimL', (-6.5, 3.6, 6), (0, 0, 4.2), 2.2, 1500, (1, .75, .72)); lamp('RimR', (6.5, 3.6, 7), (0, 0, 4.2), 2.2, 1700, (1, .80, .78)); lamp('WallL', (0, -1, 13), (0, 5, 5), 6, 620, (1, .70, .68)); lamp('Low', (0, -9, .3), (0, 0, 1.4), 3.5, 260, (1, .88, .86))
camera((0, -30, 3.7), (0, 0, 4.45), 97, fstop=14, focus=(0, -.7, 5.0)); shoot()
