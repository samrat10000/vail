"""NO SUN CLUB: mall goth street look. Fur coat, striped knit, giant jeans, bat beanie, sitting on candle-covered amps"""
import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py', 'gothkit.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
src_ = (R_/'threeam.py').read_text(encoding='utf8'); exec(src_[src_.index('def knit('):src_.index("\nskinmat(")])
q = rnd(8); g = np.random.default_rng(29)
silver(); stripes('knit', (.20, .030, .42), (.014, .012, .017), 21., 46.); knit('beanie', (.030, .026, .034), (.006, .005, .007), 11.); hide_('leather', (.013, .012, .014)); hide_('tolex', (.016, .015, .017)); pbr('gloss', (.010, .009, .011), .18, coat=.6); pbr('rubber', (.030, .028, .034), .55); furmat('fur', (.006, .005, .007), (.060, .050, .075)); pbr('furbase', (.005, .004, .006), .9)
k = cloth('denim', (.070, .068, .078), (.022, .021, .026), weave=95, r=.78, dirt=.7, sheen=.15); b_ = k.b.inputs['Base Color'].links[0].from_socket; k.l(k.mix(k.math('MULTIPLY', k.edge(.05), k.ramp(k.noise(5, 7, rough=.7), .35, .62)), b_, (.27, .26, .30)), k.b.inputs['Base Color'])
skinmat('skin', (.66, .54, .50), .10); hairmat('hair', (.012, .010, .014), (.045, .035, .06), .3); hairmat('purple', (.26, .03, .55), (.42, .10, .80), .32); facemats((.36, .05, .80)); pbr('lip', (.09, .012, .05), .3, coat=.3); pbr('shade', (.13, .04, .16), .7); glasslens('lens', (.62, .34, .95), .10); pbr('waxed', (.80, .74, .82), .42, 0, .5, sub=.4); emit('flame', (1., .62, .22), 16.); cloth('grille', (.050, .046, .056), (.024, .022, .028), weave=34, r=.7); pbr('cone', (.018, .017, .020), .5); pbr('knob', (.72, .68, .74), .3); pbr('label', (.62, .56, .70), .5); emit('led', (.72, .12, 1.), 7.)
G = empty('Root')
P = Person(G, dict(top='knit', sleeve='furbase', hand='skin', pants='denim', boot='gloss', sole='rubber', skin='skin'), hip=(0, .10, 2.02), chest=(13, 0, 0), hands=((-1.36, -1.42, 2.52), (1.42, -1.50, 2.42)), poles=((-1, .5, -.1), (1, .5, -.1)), feet=((-1.10, -1.52, .5), (1.12, -1.44, .5)), knees=((-.35, -1, .9), (.35, -1, .9)), hand=('palm', 'palm'), hand_dir=(((.10, -.85, -.55), (0, .55, -.85)), ((-.10, -.85, -.55), (0, .55, -.85))), toes=((-.30, -1, 0), (.34, -1, 0)), head=(-10, 0, 7), seed=14, step=.015)
C_, HB = P.C, P.HB
for h in P.ha:
    pass
# ---- face: half-shut violet eyes behind small tinted glasses, lip ring
eyes(HB, 'iris', tilt=.02, z=.02, w=.112, h=.135, brow='lash', brow_tilt=.12)
for s in (-1, 1): [tear(s*x, -.10, l, w, 'lash', HB) for x, l, w in ((.24, .15, .016),)]
mouth(HB, z=-.37, w=.13, bend=.016, mat='lip', t=.021); ring((.075, -.700, -.392), .032, .009, 'silver', HB, (1, .3, 0)); rbox('Plaster', (.085, .006, .030), 'label', HB, (-.40, -.594, -.20), .008, rot_=(0, 24, 0))
gx, gz = .262, -.045
for s in (-1, 1):
    R = [(s*gx+.205*cos(a), -.80-.02*cos(2*a), gz+.118*sin(a)) for a in np.linspace(0, 2*pi, 61)]; tubes('Frame', [(R, .017)], 'silver', HB, 10); mesh('Lens', [(x, y+.004, z) for x, y, z in R[:-1]], [tuple(range(60))], 'lens', HB, False); tubes('Temple', [(spline([(s*(gx+.200), -.80, gz+.02), (s*.600, -.74, gz+.03), (s*.655, -.45, gz+.05), (s*.655, .10, gz+.06)], 30), .014)], 'silver', HB, 8)
tubes('Bridge', [(spline([(-.065, -.81, gz+.04), (0, -.835, gz+.075), (.065, -.81, gz+.04)], 14), .014)], 'silver', HB, 8)
# ---- beanie with bat ears, wolf-cut hair under it
def beanie(p):
    d = box(p, (0, .02, .18), (.690, .680, .64), .27); d = np.maximum(d, -(p[..., 2]-.30-.10*np.clip(p[..., 1], -1, 1)*-1)); br = np.maximum(box(p, (0, .02, .18), (.745, .735, .70), .25), np.abs(p[..., 2]-.40-.10*p[..., 1]*-1*0)-.135); d = su(d, br, .03)
    a = np.stack([np.abs(p[..., 0]), p[..., 1], p[..., 2]], -1); ear = path(a, [((.43, .02, .78), .20), ((.52, .03, 1.02), .115), ((.585, .03, 1.235), .022)], .05); ear = np.maximum(ear, -(ell(a, (.50, -.20, .98), (.085, .10, .17)))); return su(d, ear, .06)
sculpt('Beanie', beanie, (-1., -.95, .1), (1., .95, 1.4), .0135, 'beanie', HB); bat((-.26, -.745, .40), .15, 'silver', HB); [spikes([((.18+.12*i, -.735, .40), (0, -1, 0), .034, .09)], 'silver', HB) for i in range(3)]
L1, L2 = [], []
for i in range(60):
    x = -.62+1.24*(i+.5)/60+q.uniform(-.015, .015); ln = .085+.09*abs(sin(i*2.3))+1.15*max(0, abs(x)-.38); (L1 if i % 9 else L2).append(ribbon([(x*.96, -.660, .36), (x*1.0+.02, -.695, .24), (x*1.03+.03*sin(i*1.3), -.700, .24-ln*.45), (x*1.02+.05*sin(i*1.3), -.690, .225-ln)], q.uniform(.022, .042), .018, (1, 0, 0)))
for s in (-1, 1):
    for i in range(80):
        y = -.60+1.2*i/79; ln = q.uniform(.75, 1.25)*(1-.25*abs(y)); fl = q.uniform(.05, .34); (L2 if i % 4 == 0 else L1).append(ribbon([(s*.655, y*.95, .34), (s*.715, y, .10), (s*.74, y*1.05-.02, -.30), (s*(.72+fl*.4), y*1.1-.06, -.34-ln*.42), (s*(.70+fl), y*1.15-.10*(y < 0), -.32-ln*.75)], q.uniform(.03, .058), .022, (.1*s, 1, 0)))
for i in range(60): x = -.6+1.2*i/59; ln = q.uniform(.9, 1.3); L1.append(ribbon([(x, .655, .34), (x*1.05, .73, 0), (x*1.1, .74, -.5), (x*1.2, .86, -.4-ln*.6)], .05, .02, (1, 0, 0)))
locks('Hair', L1, 'hair', HB); locks('HairP', L2, 'purple', HB)
# ---- fur coat, worn open
def coat(p): 
    d = box(p, (0, .03, -.12), (1.20, .72, 1.12), .26); op = box(p, (0, -.80, -.2), (.42+.06*0, .52, 1.6), .1); d = np.maximum(d, -op); d = np.maximum(d, -box(p, (0, 0, .95), (.62, .52, .40), .15)); col_ = np.maximum(box(p, (0, .12, 1.02), (.98, .74, .30), .22), -box(p, (0, -.10, 1.05), (.66, .62, .6), .15)); return su(d, np.maximum(col_, -op), .08)
F_ = [sculpt('CoatBase', coat, (-1.4, -.95, -1.4), (1.4, 1., 1.5), .035, 'furbase', C_)]
for u in P.up: F_.append(sculpt('SleeveU', lambda p: box(p, (0, 0, -.44), (.60, .60, .70), .20), (-.75, -.75, -1.3), (.75, .75, .4), .035, 'furbase', u))
for l in P.lo: F_.append(sculpt('SleeveL', lambda p: np.maximum(box(p, (0, 0, -.24), (.66, .66, .46), .18), -box(p, (0, 0, -.80), (.50, .50, .30), .1)), (-.8, -.8, -1.), (.8, .8, .4), .035, 'furbase', l))
bpy.context.view_layer.update(); fur(F_, 3400, .30, .0062, 'fur', None, 4, .55)
for s in (-1, 1): tubes('CoatZip', [([(s*.44, -.70, z) for z in np.linspace(-1.15, .75, 90)], .020+.007*np.sign(np.sin(np.linspace(0, 280, 90))))], 'silver', C_, 6)
# ---- necklaces, belt, safety pins on the knit
for z, sag, r in ((.78, .34, .040), (.84, .62, .030), (.88, .92, .036)): t = np.linspace(0, 1, 70)[:, None]; w = .36+.06*sag; chain(npa([-w, -.60, z])+npa([2*w, 0, 0])*t+npa([0, 0, -sag])*4*t*(1-t)+npa([0, -.07, 0])*np.sin(t*pi), r, 'silver', C_)
bat((0, -.71, -.13), .22, 'silver', C_); bat((.0, -.70, .37), .12, 'silver', C_)
for x, z, a in ((-.24, -.42, 20), (.22, -.52, -30), (.05, -.62, 8)):
    e = empty('Pin', (x, -.545, z), (0, a, 0), C_); tubes('PinWire', [(spline([(.13, 0, .035), (-.12, -.015, .035), (-.155, -.015, 0), (-.12, -.015, -.035), (.13, 0, -.035)], 40), .0085)], 'silver', e, 8); rbox('PinCap', (.030, .014, .048), 'silver', e, (.145, -.005, 0), .012)
belt(C_, -.93, 1.02, .52, .10, 'leather', buckle=.15, studs=2)
# ---- giant jeans: wide legs that swallow the boots
def wide(L, r0, r1, sd_, cut=0):
    def f(p):
        z = p[..., 2]; t = np.clip(-z/L, 0, 1); w = r0+(r1-r0)*t**1.3; a = np.arctan2(p[..., 1], p[..., 0]); d = (np.abs(p[..., 0])**6+np.abs(p[..., 1])**6)**(1/6)-w-(0 if cut else .035)*np.cos(a*6+sd_)*t; d = np.maximum(d, np.maximum(z-.30, -L-(.0 if cut else .16)-z)); 
        if cut: d = np.maximum(d, -np.maximum((np.abs(p[..., 0])**6+np.abs(p[..., 1])**6)**(1/6)-w+.15, z+L-.40))
        hm = np.clip((z+L-.16)/.22, 0, 1) if cut else 1.; return d+hm*folds(p, .058, sd_, 1.7, .7*(-1)**sd_)*(.55+.75*(np.exp(-((t-(.05 if cut else .95))/.3)**2)+(np.exp(-((t-.85)/.2)**2) if cut else 0)))
    return f
for i, s in enumerate((-1, 1)):
    for o in (P.th[i], P.sh[i]):
        for c in o.children: c.hide_render = True
    sculpt('JeanT', wide(1.0, .52, .62, 31+i), (-1, -1, -1.3), (1, 1, .4), .016, 'denim', P.th[i]); sh = P.sh[i]; sculpt('JeanS', wide(1.10, .60, .82, 35+i, 1), (-1.1, -1.1, -1.25), (1.1, 1.1, .45), .016, 'denim', sh)
    for zz in (-1.00, -1.045): w_ = .60+.22*(-zz/1.1)**1.3+.006; x, y = rrect(np.linspace(0, 1, 500), w_, w_, 6.); stitch(np.stack([x, y, np.full(500, zz)], 1), 'thread', sh, .05, .007)
    bat((s*.22, -.775, -.74), .20, 'silver', sh)
    sculpt('Shaft', lambda p: box(p, (0, 0, -.62), (.47, .47, .56), .14)+folds(p, .020, 50, 2.6, .2), (-.6, -.6, -1.25), (.6, .6, .1), .016, 'leather', sh)
    for zz in (-.46, -.66, -.86): belt(sh, zz, .475, .475, .062, 'leather', buckle=.10, studs=0)
    f = P.ft[i]; rbox('Platform', (.57, .78, .20), 'rubber', f, (0, -.22, -.40), .07); [rbox('Tread', (.585, .055, .055), 'gloss', f, (0, -.92+.20*j, -.545), .02) for j in range(8)]; spikes([((x, -1.0+.25*max(0, abs(x)-.36), -.36), (x*.3, -1, 0), .052, .16) for x in np.linspace(-.44, .44, 6)], 'silver', f); sculpt('Toe', lambda p: np.maximum(np.maximum(bootf(p)-.030, p[..., 1]+.50), -(p[..., 2]+.34)), (-.62, -1., -.45), (.62, -.4, .2), .012, 'silver', f)
sg = 1; T_ = P.T; t = np.linspace(0, 1, 70)[:, None]
for sag, r in ((.42, .046), (.74, .040), (1.02, .048)): A_, B_ = npa([-.36, -.66, .05]), npa([.36, -.66, .05]); chain(A_+(B_-A_)*t+npa([0, 0, -sag])*4*t*(1-t)+npa([0, -.16, 0])*np.sin(t*pi), r, 'silver', T_)
# ---- hands: rings and black nails
for i, h in enumerate(P.ha):
    m_ = empty('Mir', parent=h); m_.scale = (1.05-2.10*i, 1.05, 1.05)
    for j, (x, sp1, l1) in enumerate(((-.29, -.16, .40), (-.10, -.05, .50), (.10, .05, .48), (.28, .16, .38))):
        b = npa([x+sp1*1.0, -.12, -.18-l1]); a = npa([x+sp1*.42, -.04, -.18-l1*.36]); sculpt('Nail', lambda p: ell(p, tuple(b+npa([0, .040, -.012])), (.056, .055, .078)), b-.16, b+.16, .008, 'gloss', m_)
        if i or j in (0, 2): ring(tuple(a), .104, .022, 'silver', m_, tuple(b-a))
# ---- amps, with candles melting over them
def amp(cx, cy, z0, hx, hy, hz, cones_, seed):
    e = empty('Amp', (cx, cy, z0+hz)); rbox('Case', (hx, hy, hz), 'tolex', e, r=.07); rbox('Grille', (hx-.13, .03, hz-(.30 if cones_ else .13)), 'grille', e, (0, -hy+.005, -.17 if cones_ else 0), .03); w, h = hx-.13, hz-.30
    if cones_:
        rbox('Panel', (hx-.13, .03, .115), 'silver', e, (0, -hy, hz-.20), .02); n = max(3, int((hx-.3)*4.2))
        for i in range(n): x = -hx+.32+i*(2*hx-.64)/(n-1); tubes('Knob', [([(x, -hy-.02, hz-.20), (x, -hy-.085, hz-.20), (x, -hy-.10, hz-.20)], [.062, .056, .001])], 'gloss', e, 20); rbox('Tick', (.007, .012, .024), 'knob', e, (x, -hy-.092, hz-.175), .003)
        tubes('Led', [([(hx-.19, -hy-.03, hz-.20), (hx-.19, -hy-.062, hz-.20)], [.026, .010])], 'led', e, 12)
    for sx in (-1, 1):
        for sz in (-1, 1): sculpt('Corner', lambda p: np.maximum(box(p, (0, 0, 0), (.16, .16, .16), .05), -box(p, (-.03, .03, -.03), (.16, .16, .16), .03)), (-.2, -.2, -.2), (.2, .2, .2), .012, 'silver', (c := empty('q', (sx*(hx-.135), -hy+.095, sz*(hz-.135)), parent=e))); c.scale = (sx, 1, sz)
    zc = -.17 if cones_ else 0
    for x in ([0] if hx < 1 else [-hx*.46, hx*.46]):
        R = min(h, hx*.40 if hx > 1 else hx-.2)*.86; [ring((x, -hy-.040, zc), R*k_, w_, 'cone', e) for k_, w_ in ((1, .022), (.66, .012), (.34, .012))]
    for sx in (-1, 1): rivets([(sx*(hx-.09), -hy-.0, z) for z in (-hz*.4, 0, hz*.4)], [(0, -1, 0)]*3, .026, 'silver', e)
    return e
amp(0, .35, 0, 1.62, .95, .78, 1, 1); amp(-2.35, .95, 0, .98, .75, 1.38, 0, 2); amp(-2.30, 1.0, 2.76, .90, .62, .55, 1, 3); amp(2.42, 1.15, 0, 1.0, .75, 1.10, 0, 4); amp(2.75, -.85, 0, .62, .55, .48, 1, 5)
cn, dr, fl = [], [], []
def candle(x, y, z, h, r):
    cn.append(([(x, y, z), (x, y, z+h), (x, y, z+h), (x, y, z+h-.03)], [r*1.10, r, r*.78, .001])); fl.append((x, y, z+h+.02))
    for _ in range(9): a = g.uniform(0, 6.3); ln = g.uniform(.15, .95); dr.append(([(x+r*.98*cos(a), y+r*.98*sin(a), z+h-.01), (x+r*1.05*cos(a), y+r*1.05*sin(a), z+h*(1-ln*.6)), (x+r*1.10*cos(a), y+r*1.10*sin(a), z+h*(1-ln))], [.020, .022, .034]))
def group(cx, cy, z, w, d, n, hm, edge=None):
    P_ = []
    while len(P_) < n:
        x, y, r = cx+g.uniform(-w, w), cy+g.uniform(-d, d), g.uniform(.075, .15)
        if all(math.hypot(x-a, y-b) > r+c+.02 for a, b, c in P_): P_.append((x, y, r)); candle(x, y, z, g.uniform(.18, hm), r)
        else: w *= 1.004; d *= 1.002
    if edge is not None:
        for _ in range(n*3): x = cx+g.uniform(-w, w); ln = g.uniform(.15, .75); dr.append((spline([(x, cy-d*.4, z+.015), (x, edge-.02, z+.02), (x, edge-.045, z-.04), (x, edge-.045, z-ln)], 20), np.r_[np.full(8, .045), np.linspace(.040, .026, 9), .034, .038, .012]))
        rbox('Pool', (w+.12, d+.12, .022), 'waxed', None, (cx, cy, z+.01), .02)
group(-2.30, .85, 3.86, .66, .34, 8, .85, .38); group(2.50, .85, 2.20, .70, .32, 9, 1.05, .40); group(2.75, -1.05, .96, .40, .24, 5, .55, -1.40); group(-1.42, -.35, 1.56, .12, .18, 2, .42, -.60)
for x, y, h, r in ((-3.0, -1.7, .62, .16), (-2.62, -2.1, .34, .13), (-3.3, -2.3, .28, .14), (3.35, -2.3, .30, .14)): candle(x, y, 0, h, r); rbox('Pool', (r*1.9, r*1.8, .02), 'waxed', None, (x, y, .012), .018)
tubes('Candles', cn, 'waxed', None, 28); tubes('Drips', dr, 'waxed', None, 9); tubes('Flames', [([(x, y, z), (x, y, z+.045), (x+.004, y, z+.10), (x+.012, y, z+.21)], [.010, .030, .024, .001]) for x, y, z in fl], 'flame', None, 12); tubes('Wicks', [([(x, y, z-.06), (x, y, z+.03)], .008) for x, y, z in fl], 'lash', None, 5)
for x, y, z in fl[::3]: point('C', (x, y-.05, z+.16), 5, (1, .58, .24), .05)
# ---- set
k = pbr('wall', (.20, .13, .32), .9, 0, .1); k.l(k.mix(k.ramp(k.noise(.25, 7, rough=.6), .3, .7), (.150, .092, .255), (.215, .140, .345)), k.b.inputs['Base Color']); v = []; pr = [(-30, 0)]+[(6-2.5+2.5*sin(a), 2.5-2.5*cos(a)) for a in np.linspace(0, pi/2, 20)]+[(6, 40)]; mesh('Cyc', [(x, y, z) for y, z in pr for x in (-40, 40)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(pr)-1)], 'wall')
pbr('ink', (.018, .008, .035), 1., 0, 0); text('NO SUN', 5.15, 'ink', (0, 5.9, 7.15), font='impact.ttf', depth=.01, spacing=.96); text('Club', .60, 'label', (-2.72, .165, .52), font='OLDENGL.TTF', depth=.018)
world((.60, .52, .78), .22); studio(.8, (1., .92, .98), (.70, .62, .95)); lamp('Key', (-6, -9, 9), (0, 0, 3.4), 2.4, 1350, (1, .96, .98)); lamp('Fill', (7, -9, 3), (0, 0, 2.4), 5, 380, (.86, .78, 1)); lamp('RimL', (-5.5, 4, 7), (0, 0, 3.6), 2, 1000, (.85, .70, 1)); lamp('RimR', (5.5, 4, 7), (0, 0, 3.8), 2, 1100, (.80, .66, 1)); lamp('Low', (0, -9, .5), (0, 0, 2.), 3, 150, (1, .88, .95)); lamp('Wall', (0, -2, 13), (0, 6, 6), 6, 520, (.95, .9, 1))
camera((.3, -15, 1.25), (.05, 0, 3.75), 53, fstop=11, focus=(0, -.8, 4.2)); shoot()
