"""THE SEAMSTRESS: Victorian spider lady sews her own gown. Six chrome legs hold the tools, one red thread runs through all of it"""
import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py', 'gothkit.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(12); g = np.random.default_rng(17)
silver(); brocade('gown', (.0085, .009, .013), (.050, .056, .075), .6); satin('silk', (.012, .013, .019), (.002, .002, .003)); satin('blood', (.46, .006, .018), (.14, .002, .008)); hide_('leather', (.012, .012, .014)); cloth('ruffc', (.62, .63, .66), (.44, .45, .49), weave=80, dirt=.25); pbr('lacem', (.014, .015, .020), .6); pbr('lacew', (.72, .73, .77), .6); pbr('red', (.62, .008, .020), .55, sheen=.4); pbr('wood', (.030, .018, .014), .35, coat=.4)
skinmat('skin', (.64, .61, .62), .12); hairmat('hair', (.010, .010, .014), (.05, .05, .07), .28); facemats((.60, .008, .02)); pbr('lip', (.20, .004, .012), .28, coat=.4); pbr('ink', (.010, .012, .020), 1., 0, 0); pbr('net', (.006, .006, .008), .6)
G = empty('Root')
P = Person(G, dict(top='gown', sleeve='gown', hand='leather', pants='silk', skin='skin'), hip=(0, 0, 2.7), hands=((-.50, -1.22, 3.62), (.50, -1.22, 3.62)), poles=((-1.4, .2, -.7), (1.4, .2, -.7)), feet=((-.5, 0, .9), (.5, 0, .9)), hand=('fist', 'fist'), hand_dir=(((.75, -.60, .10), (.55, .75, 0)), ((-.75, -.60, .10), (-.55, .75, 0))), head=(4, 0, -5), seed=4, step=.015, boots=False)
for o in [*P.th, *P.sh]:
    for c in o.children: c.hide_render = True
C_, HB = P.C, P.HB; HB.location.z += .15
# ---- porcelain face: spider eyes on the brow, one stitched cheek
eyes(HB, 'iris', tilt=.16, z=-.03, w=.118, h=.142, brow='lash', brow_tilt=.02)
rivets([(s*x, facey(s*x, z)-.002, z) for x, z in ((.105, .225), (.245, .285)) for s in (-1, 1)], [(0, -1, 0)]*4, .046, 'ruby', HB)
for s in (-1, 1): tear(s*.235, -.165, .14, .012, 'lash', HB); [tear(s*(.235+dx), -.165, .07, .008, 'lash', HB) for dx in (-.05, .05)]
mouth(HB, z=-.365, w=.085, bend=.014, mat='lip', t=.030); sc = [(.10+.36*t, -.352+.115*t+.02*sin(t*3)) for t in np.linspace(0, 1, 24)]; tubes('Scar', [([(x, facey(x, z)-.003, z) for x, z in sc], .006)], 'lash', HB, 6); tubes('FaceStitch', [([(x+a*.018, facey(x+a*.018, z+a*.042)-(.004 if abs(a) > .9 else .016), z+a*.042) for a in (-1, -.5, 0, .5, 1)], .0085) for x, z in sc[2::4]], 'red', HB, 6)
# ---- hair: smooth rolls and ringlets
sculpt('Scalp', lambda p: np.maximum(su(box(p, (0, .05, .05), (.655, .625, .645), .24)+.012*np.sin(p[..., 0]*34+np.sin(p[..., 2]*5)*1.2), ell(p, (0, .62, -.10), (.44, .34, .42)), .1), -np.maximum(np.abs(p[..., 0])-.44+.35*np.clip(p[..., 2]-.05, 0, 1), np.maximum(p[..., 2]-.40, p[..., 1]+.25))), (-.8, -.8, -.8), (.8, 1.1, .8), .014, 'hair', HB)
RL = []
for s in (-1, 1):
    for i in range(6): y = -.50+.19*i; ln = 1.02+.12*sin(i*2); t = np.linspace(0, 1, 120); r = .085*(1-.45*t); RL.append((np.stack([s*(.66+.03*i*.3)+r*np.cos(t*34+i), y+r*np.sin(t*34+i)-.10*t, .12-ln*t], 1), .044*np.sin(np.clip(t*1.2+.35, 0, pi)*.98)**.6+.004))
tubes('Ringlets', RL, 'hair', HB, 10)
# ---- hat, tilted, with roses, pins and a net veil
Hh = empty('Hat', (.05, .02, .64), (-6, 11, 0), HB); hat = lambda p: su(np.maximum(ell(p, (0, 0, 0), (1.34, 1.20, .30)), np.abs(p[..., 2]-.13*(p[..., 0]**2)*.9+.05*p[..., 1]**2)-.022), np.maximum(box(p, (0, 0, .30), (.56-.0, .54, .36), .15), -(p[..., 2]+.01)), .07); sculpt('HatBody', hat, (-1.45, -1.3, -.3), (1.45, 1.3, .8), .015, 'gown', Hh)
bx, by = rrect(np.linspace(0, 1, 120), .585, .565, 5.); sculpt('Band', lambda p: np.maximum(box(p, (0, 0, .13), (.585, .565, .3), .15), np.abs(p[..., 2]-.13)-.085), (-.7, -.7, 0), (.7, .7, .3), .012, 'blood', Hh)
for (x, y, z, r, m_) in ((-.42, -.60, .20, .30, 'red'), (-.80, -.42, .20, .25, 'silk'), (-.12, -.68, .16, .20, 'silk'), (-.62, -.70, .13, .17, 'red')): rose((x, y, z), r, m_, Hh, (-.25, -.75, .75))
for x, y, tx, ty, h in ((.25, -.30, .20, -.25, .95), (.42, -.10, .42, -.05, .75), (.08, -.20, -.05, -.20, .70)): a = npa([x, y, .60]); b = a+npa([tx, ty, 1.])*h*.62; tubes('Pin', [([a, b], .011)], 'silver', Hh, 8); rivets([b], [(tx, ty, 1)], .055, 'ruby', Hh)
def veil(u, v): x = -.98+1.96*u; a = math.sqrt(max(0, 1-(x/1.12)**2)); return npa([x*(1-.13*v), -.99*a**.8-.04+.10*v*(1-abs(x)), .02+.12*x*x-.92*v*(.75+.25*a)])
N1 = []
for k_ in range(-16, 34): N1 += [([veil(k_/33+v*.5*d+(.0 if d > 0 else .5)*0, v) for v in np.linspace(0, 1, 26) if 0 <= k_/33+v*.5*d <= 1], .0042) for d in (1, -1)]
for k_ in range(33, 50): N1.append(([veil(k_/33-v*.5, v) for v in np.linspace(0, 1, 26) if 0 <= k_/33-v*.5 <= 1], .0042))
tubes('Veil', [n for n in N1 if len(n[0]) > 3], 'net', Hh, 5); rivets([veil(g.random(), g.random()) for _ in range(46)], [(0, -1, 0)]*46, .015, 'net', Hh); tubes('VeilHem', [([veil(u, 1) for u in np.linspace(0, 1, 60)], .010)], 'net', Hh, 6)
# ---- double ruff
for k_, (z, r0, r1, am, n) in enumerate(((.99, .46, .98, .070, 26), (1.075, .42, .78, .052, 24))):
    def ruff(u, v): a = 2*pi*u; r = r0+(r1-r0)*v; w = am*(.35+.65*v)*sin(a*n); return (r*cos(a)*1.04-.02*w, r*sin(a)*.94, z+w+.05*v)
    drape('Ruff', ruff, 780, 12, 'ruffc', C_, .008); tubes('RuffEdge', [([ruff(u, 1.) for u in np.linspace(0, 1, 1000)], .0085)], 'lacem', C_, 6)
# ---- corset: boning, busk, spider brooch
def cors(p):
    w = 1+.13*np.clip(1-np.abs(p[..., 2]+.80)/.55, 0, 1); q_ = np.stack([p[..., 0]*w, p[..., 1], p[..., 2]], -1); return np.maximum(box(q_, (0, 0, -.30), (1.02, .56, .80), .16)-.016*np.abs(np.cos(p[..., 0]*11))**10*(p[..., 1] < 0), p[..., 2]-.34-.20*np.exp(-((np.abs(p[..., 0])-.45)/.26)**2))
sculpt('Corset', cors, (-1.15, -.75, -1.15), (1.15, .75, .7), .013, 'silk', C_)
for z in np.linspace(.18, -.86, 7): rbox('Busk', (.085, .022, .030), 'silver', C_, (0, -.590, z), .014); rivets([(.05, -.61, z)], [(0, -1, 0)], .024, 'silver', C_)
lace(lambda t: (-.92+1.84*t, -.600, .30+.20*exp_(-((abs(-.92+1.84*t)-.45)/.26)**2)) if 0 else (-.92+1.84*t, -.605, .345+.20*math.exp(-((abs(-.92+1.84*t)-.45)/.26)**2)), 17, .11, 'lacew', C_)
br = empty('Brooch', (0, -.68, .62), (0, 0, 0), C_); sculpt('BroochBody', lambda p: su(ell(p, (0, 0, -.06), (.105, .070, .135)), ell(p, (0, 0, .115), (.066, .05, .062)), .02), (-.2, -.15, -.3), (.2, .15, .3), .007, 'silver', br); rivets([(0, -.045, -.06)], [(0, -1, 0)], .064, 'ruby', br)
tubes('BroochLegs', [(spline([(s*.05, 0, z0), (s*.22, -.05, z1), (s*.36, 0, z2)], 20), np.linspace(.015, .004, 20)) for s in (-1, 1) for z0, z1, z2 in ((.10, .28, .20), (.07, .16, .02), (.04, -.02, -.20), (.0, -.18, -.38))], 'silver', br, 8)
for sag, r in ((.30, .026), (.52, .026)): t = np.linspace(0, 1, 60)[:, None]; [chain(npa([0, -.64, .60])+(npa([s*.86, -.62, .74])-npa([0, -.64, .60]))*t+npa([0, 0, -sag])*4*t*(1-t)*.6, r, 'silver', C_) for s in (-1, 1)]
# ---- sleeves: huge gathered puffs, tight forearms with buttons
for i, s in enumerate((-1, 1)):
    u, l = P.up[i], P.lo[i]
    def puff(p): a = np.arctan2(p[..., 1], p[..., 0]); t = np.clip((p[..., 2]+.38)/.75, -1, 1); return ell(p, (0, 0, -.30), (.86, .82, .74))+.030*np.cos(a*17+np.sin(p[..., 2]*6)*.9)*(.35+.9*np.abs(t))+folds(p, .03, 61+i, 1.6, .2)
    sculpt('Puff', puff, (-1.05, -1.05, -1.2), (1.05, 1.05, .6), .016, 'gown', u); belt(u, -.93, .50, .50, .055, 'leather', buckle=.0, studs=1); rivets([(-.02, .47, z) for z in np.linspace(.0, -.80, 9)]+[(s*.47, 0, z) for z in np.linspace(.0, -.80, 9)], [(0, 1, 0)]*9+[(s, 0, 0)]*9, .034, 'silver', l)
    def cf(a_, v): x, y = rrect(npa([a_ % 1.]), .47+.24*v, .47+.24*v, 5.-1.5*v); w = 1+.10*v*cos(a_*2*pi*16); return (float(x[0])*w, float(y[0])*w, -.72-.30*v)
    drape('Cuff', cf, 420, 16, 'ruffc', l, .008); tubes('CuffEdge', [([cf(t, 1) for t in np.linspace(0, 1, 500)], .009)], 'lacem', l, 6)
# ---- gown: bell skirt split in front, laced shut with giant red stitches, flounces with lace
def Rz(z): t = np.clip((2.95-z)/2.95, 0, 1); return .90+1.62*t**.72, .52+1.62*t**.70
def ringp(t, z, off=0., n=0, am=0., ph=0.): hx, hy = Rz(z); a = 2*pi*t; k = 1/(abs(cos(a)/(hx+off))**2.6+abs(sin(a)/(hy+off))**2.6)**(1/2.6); k += am*cos(a*n+ph); return (k*cos(a), k*sin(a), z)
def skirt(u, v): z = 2.98-2.96*v; return ringp(u, z, 0, 24, .055*min(1, v*2.2)+.02*sin(u*31)*v, .7*sin(u*13))
drape('Skirt', skirt, 900, 90, 'gown', G, .02)
for k_, (zt, h) in enumerate(((2.02, .56), (1.56, .58), (1.08, .60), (.60, .58))):
    n = 44+6*k_
    def fl(u, v): return ringp(u, zt-h*v, .05+.17*v**1.4, n, .058*(.25+.75*v), .9*sin(u*19+k_))
    op = lambda u: 1                                       # flounces go all the way round
    drape('Flounce', fl, 1300, 16, 'silk', G, .012); lace(lambda t: fl(t, 1.), 150+12*k_, .115, 'lacew' if k_ % 2 else 'lacem', G, .0085); tubes('FlHead', [([ringp(u, zt, .07, n, .015, .9*sin(u*19+k_)) for u in np.linspace(0, 1, 900)], .022)], 'silver' if k_ == 0 else 'silk', G, 6)
def over(s):                                               # swept overskirt, pulled up at the sides
    def f(u, v): a0 = 1.5*pi+s*(.20+.42*v); a1 = 1.5*pi+s*2.75; a = a0+(a1-a0)*u; z = 2.99-(1.05+.75*u-.45*sin(u*pi)**2)*v; x, y, _ = ringp((a/(2*pi)) % 1, z, .10+.26*sin(v*pi*.8), 0); w = .05*sin(v*26+u*5)*sin(u*pi)*min(1, v*2); return (x*(1+w), y*(1+w), z-.07*sin(u*22)*v)
    return f
for s in (-1, 1): f_ = over(s); drape('Over', f_, 240, 110, 'gown', G, .024); tubes('OverEdge', [([f_(u, 1) for u in np.linspace(0, 1, 200)], .026), ([f_(0, v) for v in np.linspace(0, 1, 100)], .026)], 'blood', G, 8); c = f_(.30, .92); rose((c[0]*1.05, c[1]*1.06, c[2]), .24, 'red', G, (s*.6, -.8, .2))
pt = lambda s, z: npa(ringp((1.5*pi+s*(.30 if z < 2 else .24))/(2*pi) % 1, z, .32 if z < 1.9 else .20)); zs = np.linspace(2.62, .52, 10); ST = []
for i, z in enumerate(zs):
    for s in (-1, 1): p0 = pt(s, z); ring(tuple(p0), .052, .015, 'silver', G); z2 = zs[min(i+1, 9)]; ST.append((spline([p0+npa([0, .05, 0]), p0+npa([0, -.05, 0]), (p0+pt(-s, z2))/2+npa([0, -.10-.02*s, 0]), pt(-s, z2)+npa([0, -.05, 0]), pt(-s, z2)+npa([0, .05, 0])], 24), .026))
tubes('Lacing', ST[:-2], 'red', G, 10)
# ---- six chrome legs out of the back
TIPS = {}
def leg(name, s, base, knee, ank, tip):
    b, k_, a, t = [npa([s*p[0], p[1], p[2]], 'f8') for p in (base, knee, ank, tip)]
    for p0, p1, r0, r1, bulge in ((b, k_, .105, .085, .055), (k_, a, .085, .060, .040), (a, t, .058, .016, .010)):
        n = 26; w = np.linspace(0, 1, n)[:, None]; C = p0+(p1-p0)*w; up_ = npa([0, 0, 1.])*(np.sin(w*pi)*np.linalg.norm(p1-p0)*.05); w = w[:, 0]; tubes('Leg', [(C+up_, r0+(r1-r0)*w+bulge*np.sin(w*pi)**1.5)], 'silver', G, 22)
        d = (p1-p0)/np.linalg.norm(p1-p0); [ring(tuple(p0+(p1-p0)*f+up_[int(f*25)]), r0+(r1-r0)*f+bulge*sin(f*pi)**1.5+.006, .013, 'silver', G, tuple(d)) for f in (.12, .20, .80, .88)]; sp = []
        for j in range(9): f = .16+.075*j; o_ = npa(V(d).orthogonal().normalized()); o_ = o_ if o_[2] > 0 else -o_; sp.append((tuple(p0+(p1-p0)*f+up_[int(f*25)]+o_*(r0+(r1-r0)*f+bulge*sin(f*pi)**1.5)*.9), tuple(o_+d*.5), .020, .13*(1.2-f)))
        spikes(sp, 'silver', G)
    for p, r in ((b, .15), (k_, .125), (a, .085)): sculpt('Joint', lambda q_: ell(q_, tuple(p), (r,)*3), p-r-.03, p+r+.03, r/12, 'silver', G)
    rivets([k_+npa([0, -.115, 0]), a+npa([0, -.08, 0])], [(0, -1, 0)]*2, .045, 'ruby', G); TIPS[name] = t
for s, n in ((-1, 'L'), (1, 'R')):
    leg(n+'1', s, (.45, .55, 4.35), (1.75, .75, 6.10), (2.85, .10, 7.15), (2.62, -.75, 6.35)); leg(n+'2', s, (.62, .58, 4.05), (2.05, .65, 5.15), (3.25, .0, 4.95), (3.02, -.95, 4.22)); leg(n+'3', s, (.60, .58, 3.70), (2.45, .55, 3.95), (3.50, -.30, 2.80), (3.02, -1.55, 2.30))
# ---- tools
def scissors(p, s, tilt):
    e = empty('Scissors', p, (0, tilt, 0), G); e.scale = (s,)*3
    for k_ in (-1, 1):
        a = empty('Half', (0, .028*k_, 0), (0, k_*15, 0), e); slab('Blade', [(-.055, -.12), (.10, .0), (.105, .20), (.02, 1.42), (-.015, 1.46), (-.045, .30), (-.075, .05)] if k_ > 0 else [(.055, -.12), (.075, .05), (.045, .30), (.015, 1.46), (-.02, 1.42), (-.105, .20), (-.10, .0)], .040, 'silver', a, .010); tubes('Shank', [(spline([(0, 0, .04), (-k_*.05, 0, -.25), (-k_*.04, 0, -.55)], 20), np.linspace(.060, .045, 20))], 'silver', a, 14); c = npa([-k_*.21, 0, -.80]); tubes('Bow', [([c+npa([.215*cos(t), 0, .275*sin(t)]) for t in np.linspace(0, 2*pi, 60)], .046)], 'silver', a, 14); tubes('BowCurl', [([c+npa([.215*cos(t)*(1-.5*(t-pi/2)/6), 0, .275*sin(t)*(1-.5*(t-pi/2)/6)-.02]) for t in np.linspace(pi/2, pi/2+5, 40)], np.linspace(.022, .008, 40))], 'silver', a, 8)
    rivets([(0, -.052, .04)], [(0, -1, 0)], .062, 'ruby', e); return e
def needle(p, d, L):
    d = npa(d, 'f8'); d /= np.linalg.norm(d); p = npa(p, 'f8'); b = p-d*L; o = npa(V(d).orthogonal().normalized()); o = npa([d[2], 0, -d[0]]); o /= np.linalg.norm(o); w = np.linspace(0, 1, 40); tubes('Needle', [(p-d*L*.90+(d*L*.90)*w[:, None], .034*np.minimum(1, (1-w)*3.2)**.8+.002)], 'silver', G, 14); tubes('Eye', [([b+d*L*.05+d*L*.062*cos(t)+o*.042*sin(t) for t in np.linspace(0, 2*pi, 40)], .017)], 'silver', G, 10); return b+d*L*.05
t = TIPS['L1']; scissors((t[0], t[1]-.08, t[2]-.10), .92, 28); e1 = needle(TIPS['R1']+npa([-.75, -.10, -.80]), (-.62, 0, -.78), 1.75)
def spool(p, tilt):
    e = empty('Spool', p, (0, tilt, 0), G); prof = [(0, .40), (.27, .40), (.30, .37), (.27, .32), (.16, .29), (.13, .26), (.13, -.26), (.16, -.29), (.27, -.32), (.30, -.37), (.27, -.40), (0, -.40)]; n = 48; mesh('Core', [(r*cos(a), r*sin(a), z) for r, z in prof for a in np.linspace(0, 2*pi, n, endpoint=False)], npa([(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(11) for i in range(n)]), 'wood', e); w = np.linspace(0, 1, 2200); R = .215+.018*np.sin(w*pi*7)**2; tubes('Wound', [(np.stack([R*np.cos(w*2*pi*44), R*np.sin(w*2*pi*44), .265*np.sin(w*pi*3.5)], 1), .0115)], 'red', e, 6); rivets([(0, 0, .40)], [(0, 0, 1)], .06, 'silver', e); return e
t = TIPS['L2']; spool((t[0], t[1]-.05, t[2]-.42), 12); t2 = TIPS['R2']; w_ = empty('Watch', (t2[0], t2[1]-.03, t2[2]-1.15), (0, 0, 0), G); chain([tuple(t2+npa([0, -.03, .05])), tuple(t2+npa([0, -.03, -.72]))], .034, 'silver', G)
sculpt('WatchBody', lambda p: np.maximum(np.hypot(p[..., 0], p[..., 2])-.36, np.abs(p[..., 1])-.07)-.03, (-.45, -.15, -.45), (.45, .15, .45), .012, 'silver', w_); ring((0, 0, .44), .075, .02, 'silver', w_, (0, 1, 0)); mesh('Dial', [(.33*cos(a), -.105, .33*sin(a)) for a in np.linspace(0, 2*pi, 64, endpoint=False)], [tuple(range(64))[::-1]], 'ruffc', w_, False)
for k_ in range(12): a = k_*pi/6; tubes('Tick', [([(.27*cos(a), -.109, .27*sin(a)), (.31*cos(a), -.109, .31*sin(a))], .010 if k_ % 3 == 0 else .005)], 'lash', w_, 6)
tubes('HandsT', [([(0, -.115, 0), (0, -.115, .25)], [.014, .004]), ([(0, -.118, 0), (-.045, -.118, .17)], [.018, .006])], 'lash', w_, 6)
e3 = needle(TIPS['R3']+npa([-1.30, -.55, -.62]), (-.90, -.10, -.42), 1.45); tl = TIPS['L3']; [candle_ for candle_ in ()]; e4 = needle(tl+npa([.95, -.45, -.95]), (.70, -.1, -.70), 1.30)
# ---- red velvet heart in her hands, full of pins
hc = empty('Heart', (0, -1.52, 3.66), (6, 0, -4), G)
def heart(p): x = np.abs(p[..., 0]); z = p[..., 2]; d = su(ell(np.stack([x, p[..., 1], z], -1), (.20, 0, .13), (.27, .22, .25)), cap(np.stack([x, p[..., 1], z], -1), (.17, 0, .02), (0, 0, -.40), .205, .045), .08); return d+.012*np.abs(np.sin(np.arctan2(z, p[..., 0])*9))*0+folds(p, .010, 5, 4., .3)
sculpt('HeartM', heart, (-.6, -.35, -.6), (.6, .35, .55), .010, 'blood', hc); hp = [(.10, .16, .5, .9), (-.20, .20, -.5, .8), (.28, .0, .9, .2), (-.05, .02, -.1, .2), (-.28, -.02, -.9, .1), (.05, -.18, .2, -.3), (.20, .28, .5, 1.)]
for x, z, dx, dz in hp: a = npa([x, -.17, z]); b = a+npa([dx*.30, -.36, dz*.30]); tubes('HPin', [([a, b], .0075)], 'silver', hc, 6); rivets([b], [tuple(b-a)], .036, 'silver', hc)
# ---- the one red thread
sp_ = npa([TIPS['L2'][0]+.20, TIPS['L2'][1]-.22, TIPS['L2'][2]-.42]); TH = [spline([sp_, sp_+npa([.55, -.35, -.55]), (-1.3, -1.9, 3.05), (-.45, -1.8, 3.45), (-.10, -1.76, 3.62)], 90), spline([(.10, -1.76, 3.70), (.75, -1.95, 3.15), (1.75, -1.7, 4.0), (2.35, -1.3, 5.2), e1+npa([.05, -.05, -.25]), e1], 110), spline([e1, e1+npa([.35, .05, -.25]), (3.40, -1.2, 5.6), (3.62, -1.4, 3.6), (3.35, -1.9, 2.35), e3], 120), spline([sp_+npa([-.1, 0, -.1]), (-3.45, -1.5, 3.1), (-3.42, -1.9, 2.5), e4], 80), spline([e3, (1.55, -2.55, 1.3), (.9, -2.75, .85), pt(1, .60)+npa([0, -.06, 0])], 60)]
tubes('Thread', [(c, .016) for c in TH], 'red', None, 8)
# ---- web, wall, floor with scraps
W = []; cz = 5.65; ang = [2*pi*i/22+g.uniform(-.05, .05) for i in range(22)]; Rm = [6.6+g.uniform(-.4, .8) for _ in ang]; at_ = lambda a, r: npa([r*cos(a), 2.6, cz+r*sin(a)])
W += [([at_(a, .1), at_(a, 9.)], .013) for a in ang]; dr = []
for k_ in range(17):
    r = .55+.36*k_*(1+.012*k_)
    for i in range(22): a, b = at_(ang[i], r*(1+.04*sin(i*2.1+k_))), at_(ang[(i+1) % 22], r*(1+.04*sin((i+1) % 22*2.1+k_))); m_ = (a+b)/2; m_ = m_+(npa([0, 2.6, cz])-m_)*.09; c = spline([a, m_, b], 12); W.append((c, .008)); dr += [c[j] for j in range(1, 11, 2) if g.random() < .30]
tubes('Web', W, 'silver', None, 6); rivets(dr, [(0, -1, 0)]*len(dr), .022, 'silver', None)
k = pbr('wall', (.30, .34, .42), .9, 0, .1); k.l(k.mix(k.ramp(k.noise(.25, 8, rough=.62), .3, .7), (.17, .205, .275), (.265, .305, .38)), k.b.inputs['Base Color']); pr = [(-30, 0)]+[(4+2.5*sin(a), 2.5-2.5*cos(a)) for a in np.linspace(0, pi/2, 20)]+[(6.5, 40)]; mesh('Cyc', [(x, y, z) for y, z in pr for x in (-40, 40)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(pr)-1)], 'wall')
text('Seamstress', 2.02, 'ink', (0, 6.3, 9.62), font='OLDENGL.TTF', depth=.01)
for x, y, a in ((-2.75, -2.9, 20), (3.1, -2.7, -50), (2.55, -3.3, 80)): o = spool((x, y, .30), 0); o.rotation_euler = (D(90), 0, D(a))
rivets([(x, y, .03) for x, y in [(g.uniform(-3.5, 3.5), g.uniform(-4.2, -2.4)) for _ in range(26)]], [(0, 0, 1)]*26, .030, 'silver', None); tubes('LoosePins', [([(x, y, .012), (x+.30*cos(a), y+.30*sin(a), .012)], [.010, .003]) for x, y, a in [(g.uniform(-3.3, 3.3), g.uniform(-4.2, -2.6), g.uniform(0, 6.3)) for _ in range(34)]], 'silver', None, 6)
world((.50, .58, .75), .16); studio(.95, (.95, .97, 1.), (.55, .66, .90)); lamp('Key', (-6, -11, 10), (0, 0, 4), 2.6, 1650, (1, .97, .95)); lamp('Fill', (8, -10, 4), (0, 0, 3), 5, 420, (.72, .82, 1)); lamp('RimL', (-6, 4, 8), (0, 0, 4), 2.2, 1200, (.66, .80, 1)); lamp('RimR', (6, 4, 8), (0, 0, 4), 2.2, 1300, (.70, .82, 1)); lamp('Low', (0, -10, .6), (0, 0, 2), 3.5, 240, (.9, .92, 1)); lamp('Wall', (0, 0, 14), (0, 6, 6), 6, 900, (.82, .90, 1))
camera((0, -30, 4.6), (0, 0, 4.75), 92, fstop=16, focus=(0, -1, 4.6)); shoot()
