import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py', 'flora.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(3)
metal('steel', (.62, .64, .68), scale=2.5, r=.20, hammer=.05, wear=.5); metal('dark', (.10, .10, .115), scale=3, r=.30, wear=.8, tone=(.5, .5, .55)); metal('gold', (.90, .58, .20), (.12, .05, .01), .20, 3, .5, .10); metal('brass', (.86, .60, .28), (.16, .09, .03), .34, 3, .6, .08); metal('silver', (.78, .80, .86), (.03, .03, .05), .16, 3, .5, .06); metal('red', (.42, .03, .025), (.02, .002, .002), .24, 3, .7, .12, tone=(.9, .5, .25))
engraved('egold', (.86, .55, .18), (.95, .72, .34), scale=2.2, r=.22, deep=.010); engraved('esteel', (.34, .35, .39), (.75, .52, .22), scale=1.7, r=.24, deep=.012); engraved('ehammer', (.20, .23, .29), (.70, .74, .82), scale=1.5, r=.26, deep=.016); engraved('esilver', (.50, .52, .60), (.80, .82, .90), scale=2., r=.2, deep=.010, dark=(.03, .02, .06))
cloth('wrapr', (.42, .03, .03), weave=260); cloth('wrapb', (.03, .045, .10), weave=260); cloth('wrapk', (.035, .032, .035), weave=260); pbr('leather', (.13, .055, .025), .48, 0, .5, coat=.1)
def gem(name, c, e): k = pbr(name, c, .04, 0, .7, coat=1); B = k.b.inputs; B['Transmission Weight'].default_value = .5; B['IOR'].default_value = 1.6; n = k.noise(4, 5); em = k.mix(k.ramp(n, .3, .7), tuple(x*.25 for x in c), c); k.l(em, B['Emission Color']); B['Emission Strength'].default_value = e; return k
gem('sun', (1., .36, .03), 2.2); gem('ruby', (.9, .02, .03), 1.6); gem('storm', (.06, .32, 1.), 2.6); gem('violet', (.34, .05, 1.), 1.8); gem('leafg', (.10, .9, .12), 1.8); emit('stringg', (.2, 1., .25), 2.5); emit('arc', (.45, .70, 1.), 14)
k = pbr('ice', (.55, .80, .95), .06, 0, .6, coat=.6); B = k.b.inputs; B['Transmission Weight'].default_value = .62; B['IOR'].default_value = 1.31; B['Subsurface Weight'].default_value = .2; n = k.noise(5, 9, rough=.7); vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = 5; k.l(k.coord(), vo.inputs['Vector']); fr = k.ramp(vo.outputs['Distance'], .035, 0); k.l(k.mix(fr, k.mix(k.ramp(n, .4, .65), (.10, .34, .58), (.50, .74, .90)), (1, 1, 1)), B['Base Color']); k.l(k.math('ADD', .05, k.math('MULTIPLY', k.ramp(n, .45, .65), .4)), B['Roughness']); B['Emission Color'].default_value = (.10, .42, .70, 1); B['Emission Strength'].default_value = .05; k.l(k.bump(fr, .5, .01, k.bump(n, .4, .02)), B['Normal'])
k = pbr('wood', (.20, .10, .045), .5, 0, .4, coat=.25); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (28, 28, 2.4); k.l(k.coord(), mp.inputs[0]); n = k.noise(1, 7, mp.outputs[0], .7); c = k.mix(k.ramp(n, .33, .68), (.30, .15, .065), (.075, .035, .016)); k.l(k.mix(cavity(k, .05), c, (.02, .01, .005)), k.b.inputs['Base Color']); k.l(k.bump(n, .6, .012), k.b.inputs['Normal'])
leaf_mat('vine', (.06, .17, .035), (.16, .28, .05), .25); petal_mat('white', (.86, .84, .80), (.8, .75, .55)); pbr('pollen', (.85, .48, .05), .8)
def bladed(d2, y, th, bev): return np.maximum(d2, (np.abs(y)-th*np.clip(-d2/bev, 0, 1)**.9))*.72
def poly2(x, z, pts):
    """signed distance to a closed 2d outline"""
    P = np.array(pts, 'f4'); d = np.full(x.shape, 1e9, 'f4'); s = np.ones_like(x); j = len(P)-1
    for i in range(len(P)):
        ex, ez = P[j]-P[i]; wx, wz = x-P[i, 0], z-P[i, 1]; h = np.clip((wx*ex+wz*ez)/(ex*ex+ez*ez), 0, 1); d = np.minimum(d, (wx-ex*h)**2+(wz-ez*h)**2); c1, c2, c3 = z >= P[i, 1], z < P[j, 1], ex*wz > ez*wx; fl = (c1 & c2 & c3) | (~c1 & ~c2 & ~c3); s = np.where(fl, -s, s); j = i
    return s*np.sqrt(d)
def outline(rows, n=60): return [tuple(p[:2]) for p in spline([(a, b, 0) for a, b in rows], n)]
def grip(par, z0, z1, r, mat, turns=16, rr_=.018, core='dark'): tubes('Grip', [([(0, 0, z0), (0, 0, z1)], r)], core, par, 20); tubes('Wrap', [([(cos(a+o_)*r*1.05, sin(a+o_)*r*1.05, z0+(z1-z0)*t) for t in np.linspace(0, 1, 420) for a in [t*2*pi*turns]], rr_) for o_ in (0, pi)], mat, par, 7)
def bead(par, z, r, h, mat='gold'): tubes('Bead', [([(0, 0, z-h), (0, 0, z-h*.6), (0, 0, z), (0, 0, z+h*.6), (0, 0, z+h)], [r*.72, r*.95, r, r*.95, r*.72])], mat, par, 24)
def jewel(par, x, z, r, mat, y=-.06, rim_='gold'):
    a = np.linspace(0, 2*pi, 8, endpoint=False)+pi/8; v = [(cos(t)*r*k, -h, sin(t)*r*k) for k, h in ((1, 0), (.78, r*.55), (.45, r*.75)) for t in a]+[(0, -r*.75, 0)]; o = mesh('Gem', v, [(j*8+i, j*8+(i+1) % 8, (j+1)*8+(i+1) % 8, (j+1)*8+i) for j in (0, 1) for i in range(8)]+[(16+i, 16+(i+1) % 8, 24) for i in range(8)], mat, par, False); o.location = (x, y, z); tubes('Gem rim', [([(x+cos(t)*r*1.06, y+.004, z+sin(t)*r*1.06) for t in np.linspace(0, 2*pi, 50)], r*.16)], rim_, par, 8)
# ---- 1 sword of the sun
def sword(E):
    def f(p):
        x, y, z = np.abs(p[..., 0]), p[..., 1], p[..., 2]; w = .165-.040*np.clip(z/3.2, 0, 1)+.035*np.exp(-((z-.22)/.13)**2)+.012*np.cos(z*9)*0; tip = np.clip((3.32-z)/.55, 0, 1)**.75; d2 = x-w*tip; d = bladed(d2, y, .042, .070); d = np.maximum(d, -z+.02); d = np.maximum(d, -(np.maximum(x-.020, np.maximum(np.abs(y)*-1+.022, np.maximum(z-2.35, .42-z)))))
        for c in (.50, .72, .94): d = np.maximum(d, -(np.hypot(x, z-c)-.030))
        return np.maximum(d, z-3.32)
    sculpt('Blade', f, (-.30, -.07, -.02), (.30, .07, 3.36), .0075, 'steel', E); mesh('Light', [(-.017, -.0235, .42), (.017, -.0235, .42), (.017, -.0235, 2.34), (-.017, -.0235, 2.34)], [(0, 1, 2, 3)], 'sun', E, False)
    def g(p):
        x, y, z = np.abs(p[..., 0]), p[..., 1], p[..., 2]; d = np.maximum(poly2(x, z, [(0, -.14), (.10, -.12), (.30, -.02), (.52, .02), (.60, .16), (.46, .12), (.47, .24), (.35, .15), (.33, .26), (.22, .15), (.14, .19), (0, .22)]), np.abs(y)-.060+.05*np.clip(x-.15, 0, 1)); return d-.012
    sculpt('Guard', g, (-.68, -.12, -.22), (.68, .12, .34), .0075, 'egold', E); jewel(E, 0, .03, .085, 'sun', -.075); grip(E, -.72, -.14, .050, 'wrapr'); bead(E, -.15, .072, .035); bead(E, -.74, .070, .03); o = sculpt('Pommel', lambda p: np.maximum(np.hypot(p[..., 0], p[..., 2])-(.105+.022*np.cos(np.arctan2(p[..., 2], p[..., 0])*12)), np.abs(p[..., 1])-.05)-.01, (-.18, -.08, -.18), (.18, .08, .18), .007, 'gold', E); o.location = (0, 0, -.87); jewel(E, 0, -.87, .05, 'ruby', -.06)
    for s in (-1, 1): mesh('Inlay', [(s*.030, -.0428, .34), (s*.092, -.0428, .34), (s*.066, -.0428, 1.9), (s*.030, -.0428, 2.05)], [(0, 1, 2, 3)], 'egold', E, False)
# ---- 2 moon scythe
def scythe(E):
    C = [(.05*sin(z*1.3), 0, z) for z in np.linspace(-1.0, 3.05, 80)]; tubes('Pole', [(C, .040*(1+.10*np.sin(np.arange(80)*.9)**8))], 'dark', E, 18); tubes('Pole twist', [([(c[0]+cos(t*60+o_)*.045, sin(t*60+o_)*.045, c[2]) for t, c in zip(np.linspace(0, 1, 80), C)], .010) for o_ in (0, 2.1, 4.2)], 'silver', E, 6)
    def f(p):
        x, y, z = p[..., 0], p[..., 1], p[..., 2]; d2 = np.maximum(np.hypot(x-.18, z-2.18)-.98, -(np.hypot(x-.33, z-1.94)-.93)); d2 = np.maximum(d2, 1.62-z+.55*np.clip(-x-.2, 0, 1)); d = bladed(d2, y, .040, .055)
        for i in range(4): a = D(118+17*i); d = np.maximum(d, -(np.hypot(x-.18-.885*cos(a), z-2.18-.885*sin(a))-(.030-.004*i)))
        return d
    sculpt('Crescent', f, (-.92, -.07, 1.4), (1.25, .07, 3.25), .0085, 'silver', E); o = sculpt('Collar', lambda p: su(ell(p, (0, 0, 0), (.13, .10, .20)), ell(p, (.02, 0, .14), (.17, .08, .06)), .04), (-.25, -.15, -.25), (.25, .15, .28), .008, 'silver', E); o.location = (.0, 0, 2.93); jewel(E, 0, 2.93, .070, 'violet', -.10, 'silver'); L = []
    for i in range(9): L.append(shard((q.uniform(-.05, .08), q.uniform(-.03, .03), 2.98), (q.uniform(-.2, 1.), q.uniform(-.2, .2), q.uniform(.1, .9)), q.uniform(.16, .36), .032, .030, 0, (0, 0, 1), 4))
    locks('Crystals', L, 'violet', E, False); [bead(E, z, .066, .03, 'silver') for z in (-.98, -.30, .45, 2.62)]; grip(E, -.25, .40, .046, 'wrapk'); tubes('Spike', [([(0, 0, -1.0), (0, 0, -1.30)], [.05, .002])], 'silver', E, 12)
# ---- 3 storm hammer
def hammer(E):
    def f(p):
        d = box(p, (0, 0, 0), (.56, .27, .33), .055); x = np.abs(p[..., 0]); d = su(d, np.maximum(box(p, (0, 0, 0), (.60, .30, .36), .05), np.abs(x-.50)-.050), .01); d = su(d, np.maximum(box(p, (0, 0, 0), (.60, .30, .36), .05), np.abs(x-.24)-.028), .01); d = np.maximum(d, -(np.hypot(p[..., 0], p[..., 2])-.150)*1.); return d
    o = sculpt('Head', f, (-.66, -.35, -.42), (.66, .35, .42), .0095, 'ehammer', E); o.location = (0, 0, 2.35); jewel(E, 0, 2.35, .150, 'storm', -.235, 'silver'); rivets([(s*.50, -.305, 2.35+z) for s in (-1, 1) for z in (-.24, 0, .24)], [(0, -1, 0)]*6, .034, 'silver', E); bl = []
    for i in range(7): a = q.uniform(0, 6.3); bl += bolt((cos(a)*.16, -.30, 2.35+sin(a)*.16), (cos(a)*q.uniform(.42, .62), -.33, 2.35+sin(a)*q.uniform(.30, .44)), i+3, .0055, .25, 1, .3, .2)
    tubes('Arcs', bl, 'arc', E, 5); grip(E, -.80, 1.95, .056, 'leather', 40, .020); bead(E, 1.98, .10, .05, 'silver'); bead(E, .60, .080, .035, 'silver'); bead(E, -.84, .105, .06, 'silver'); tubes('Loop', [([(.02+.12*sin(t), 0, -1.02-.16*cos(t)+.02) for t in np.linspace(-2.9, 2.9, 40)], .018)], 'leather', E, 8); o = rbox('Cap', (.12, .12, .05), 'silver', E, (0, 0, 2.75), .02)
# ---- 4 frost axe
def axe(E):
    def f(p):
        x, y, z = np.abs(p[..., 0]), p[..., 1], p[..., 2]; d2 = poly2(x, z, outline([(.0, .22), (.14, .13), (.28, .26), (.44, .66), (.62, .74), (.66, .30), (.68, -.10), (.60, -.80), (.42, -.50), (.28, -.20), (.14, -.12), (0, -.20)], 46)); d2 = d2+.022*fnoise(p*np.array([1, 0, 1], 'f4'), 9, 3, 2); return bladed(d2, y, .10, .24)+.030*np.abs(fnoise(p, 5.5, 8, 2))+.012*np.abs(fnoise(p, 13, 4, 1))
    o = sculpt('Ice blades', f, (-.82, -.12, -.80), (.82, .12, .80), .0095, 'ice', E, smooth=False); o.location = (0, 0, 2.30); L = []
    for i in range(16): L.append(shard((q.uniform(-.06, .06), q.uniform(-.05, .05), 2.42+q.uniform(-.1, .2)), (q.uniform(-.55, .55), q.uniform(-.3, .3), 1), q.uniform(.22, .62), .042, .040, 0, (1, 0, 0), 4))
    locks('Crown ice', L, 'ice', E, False); o = sculpt('Socket', lambda p: box(p, (0, 0, 0), (.115, .105, .25), .04), (-.16, -.15, -.3), (.16, .15, .3), .008, 'ehammer', E); o.location = (0, 0, 2.30); jewel(E, 0, 2.30, .065, 'storm', -.11, 'silver'); grip(E, -.62, 2.05, .048, 'wrapb', 44, .017); [bead(E, z, .072, .035, 'silver') for z in (2.03, .72, -.64)]; ic = [([(x, 0, z), (x*1.01, 0, z-l*.5), (x, 0, z-l)], [.018, .011, .001]) for x, z, l in [(s*q.uniform(.40, .66), 1.74+q.uniform(-.02, .05), q.uniform(.08, .22)) for s in (-1, 1) for _ in range(5)]]; tubes('Drips', ic, 'ice', E, 8); tubes('Spike', [([(0, 0, -.66), (0, 0, -1.02)], [.055, .002])], 'ice', E, 6)
# ---- 5 dragon spear
def spear(E):
    def f(p):
        x, y, z = p[..., 0], p[..., 1], p[..., 2]; xc = x-.040*np.sin(z*11)*np.clip(1.1-z, 0, 1); w = .140*np.sin(np.clip(z*1.35+.42, 0, pi/2))*np.clip((1.12-z)/1.12, 0, 1)**.62; return np.maximum(bladed(np.abs(xc)-w, y, .038, .050), -z)
    o = sculpt('Flame blade', f, (-.25, -.06, -.02), (.25, .06, 1.16), .0065, 'steel', E); o.location = (0, 0, 2.25)
    def g(p):
        x, y, z = np.abs(p[..., 0]), p[..., 1], p[..., 2]; q_ = np.stack([x, y, z], -1); d = path(q_, [((0, 0, -.32), .070), ((0, 0, 0), .085), ((0, 0, .10), .07)], .03); d = su(d, path(q_, [((.05, 0, .02), .055), ((.22, 0, .06), .045), ((.33, 0, .24), .030), ((.29, 0, .46), .004)], .03), .03); d = su(d, path(q_, [((.05, 0, -.10), .045), ((.17, 0, -.14), .034), ((.24, 0, -.28), .004)], .03), .03); return d-.006*np.cos(z*55)
    o = sculpt('Dragon collar', g, (-.42, -.13, -.42), (.42, .13, .52), .0075, 'gold', E); o.location = (0, 0, 2.20); jewel(E, 0, 2.22, .058, 'ruby', -.085); tubes('Pole', [([(0, 0, -1.05), (0, 0, 1.95)], .042)], 'red', E, 20); [bead(E, z, .062, .028) for z in (-1.05, -.60, .10, .80, 1.50, 1.88)]; L = []
    for i in range(170): a = q.uniform(0, 6.3); L.append(shard((cos(a)*.05, sin(a)*.05, 1.90), (cos(a), sin(a)*.6, -.6), q.uniform(.34, .58), .011, .006, q.uniform(-.3, .3), (-sin(a), cos(a), 0), 10, (0, 0, -2.6)))
    locks('Tassel', L, 'wrapr', E); tubes('Butt', [([(0, 0, -1.07), (0, 0, -1.30)], [.05, .002])], 'gold', E, 12); tubes('Dragon band', [([(cos(t*2*pi*2.5)*.052, sin(t*2*pi*2.5)*.052, .15+.60*t) for t in np.linspace(0, 1, 160)], .015*np.sin(np.linspace(.15, 3.1, 160)))], 'gold', E, 8)
# ---- 6 living bow
def bow(E):
    P = lambda t: V((.62-1.02*(1-abs(t)**1.7)*1.0+.30*max(0, abs(t)-.72)/.28*-.9, 0, 1.05+2.05*t)); C = np.array([P(t) for t in np.linspace(-1, 1, 160)]); tt = np.linspace(-1, 1, 160); its = [(C, .060*(1-.72*np.abs(tt)**1.5)*(1+.10*np.sin(tt*31)))]
    for o_ in (0, 2.1, 4.2): its.append((C+np.stack([np.cos(tt*13+o_)*.050*(1-.6*abs(tt)), np.sin(tt*13+o_)*.050*(1-.6*abs(tt)), 0*tt], 1), .022*(1-.7*np.abs(tt))))
    for t0, dx, dz in ((.52, -.35, .35), (-.58, -.35, -.3), (.80, -.30, .28), (-.85, -.28, -.25)): p = np.array(P(t0)); its.append(([p, p+np.array([dx*.5, -.02, dz*.35]), p+np.array([dx, -.04, dz])], [.026, .016, .002]))
    tubes('Limbs', its, 'wood', E, 10); tubes('String', [([C[2], C[-3]], .0065)], 'stringg', E, 6); X = []
    for i in range(170): j = q.randrange(6, 154); a = q.uniform(0, 6.3); e = Euler((q.uniform(-1, 1), q.uniform(-.8, .8), a)).to_matrix(); X.append(np.column_stack([np.array(e)*q.uniform(.07, .14), C[j]+np.array([q.gauss(0, .03), -.03, q.gauss(0, .03)])]))
    stamp('Leaves', *LEAF, np.array(X), 'vine', E); fl = bloom('Flower', [(*petalmesh(5, .36, .17, .4, 1.), 'white'), (*domemesh(.08, .08), 'pollen')])
    for i in range(9): j = q.randrange(20, 140); o = put(fl, C[j]+np.array([-.02, -.07, 0]), (q.gauss(0, .4), -1, q.gauss(.2, .4)), q.uniform(.12, .20)); o.parent = E
    jewel(E, C[80][0], 1.05, .058, 'leafg', -.085); grip_ = [bead]; tubes('Bands', [([(C[80][0]+cos(a)*.070, sin(a)*.070, z) for a in np.linspace(0, 6.3, 40)], .016) for z in (.80, .86, 1.24, 1.30)], 'gold', E, 8)
# ---- the rack
NAMES = (('LAST LIGHT', sword), ('MOONFALL', scythe), ('THUNDERHEAD', hammer), ('FROSTBITE', axe), ('RED TONGUE', spear), ('HEARTWOOD', bow)); POS = ((-1.92, .55), (0, .62), (1.95, .55), (-1.92, -3.88), (0, -3.64), (1.98, -3.75)); SC = ((.98, 0), (.84, 0), (1., 0), (.98, 0), (.98, 0), (.98, 0))
k = pbr('wall', (.02, .021, .024), .62, 0, .4); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (18, 1.1, 1.); k.l(k.coord(), mp.inputs[0]); n = k.noise(1, 9, mp.outputs[0], .68); c = k.mix(k.ramp(n, .32, .70), (.034, .020, .013), (.007, .005, .004)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(n, .5, .015), k.b.inputs['Normal']); M['wall'] = k.m
k = cloth('felt', (.022, .030, .042), (.010, .013, .020), weave=130, dirt=.6, sheen=.35)
emit('ink', (.02, .012, .005), .2); pbr('etch', (.012, .008, .005), .7)
mesh('Back', [(-9, .47, -9), (9, .47, -9), (9, .47, 9), (-9, .47, 9)], [(0, 1, 2, 3)], 'etch', None, False)
for i in range(7): w = mesh('Plank', [(-.62, 0, -6.6), (.62, 0, -6.6), (.62, 0, 6.6), (-.62, 0, 6.6)], [(0, 1, 2, 3)], 'wall', None, False); w.location = ((i-3)*1.26, .42, 0)
for (nm, fn), (x, z), (sc, r) in zip(NAMES, POS, SC):
    pz = z+1.08-(.16 if nm == 'RED TONGUE' else 0); panel = rbox('Panel', (.86, .05, 2.02), 'felt', None, (x, .33, pz), .05); t_ = [(x-.88, .27, pz-2.04), (x+.88, .27, pz-2.04), (x+.88, .27, pz+2.04), (x-.88, .27, pz+2.04)]; tubes('Frame', [([t_[j], t_[(j+1) % 4]], .030) for j in range(4)], 'brass', None, 10); tubes('Frame in', [([(a*.0+x+(a-x)*.945, b, pz+(c_-pz)*.975) for a, b, c_ in (t_[j], t_[(j+1) % 4])], .009) for j in range(4)], 'brass', None, 6)
    for cx in (-1, 1):
        for cz in (-1, 1): o = sculpt('Corner', lambda p: np.maximum(np.hypot(p[..., 0], p[..., 2])-(.085+.022*np.cos(np.arctan2(p[..., 2], p[..., 0])*4)), np.abs(p[..., 1])-.03)-.008, (-.14, -.06, -.14), (.14, .06, .14), .008, 'gold'); o.location = (x+cx*.88, .26, pz+cz*2.04)
    E = empty(nm, (x+(.12 if nm == 'HEARTWOOD' else -.18 if nm == 'MOONFALL' else 0), .06, z+(.14 if nm != 'MOONFALL' else .12)), (0, r, 0)); E.scale = (sc*1.30, sc*1.30, sc*.90); fn(E)
    pl = rbox('Plate', (.66, .022, .135), 'brass', None, (x, .235, pz-2.04), .018); rivets([(x+s*.60, .212, pz-2.04) for s in (-1, 1)], [(0, -1, 0)]*2, .016, 'gold', None); text(nm, .148, 'etch', (x, .2105, pz-2.098), font='BASKVILL.TTF', spacing=1.06)
for s in (-1, 1): tubes('Rule', [([(s*2.02, .30, 5.02), (s*2.84, .30, 5.02)], [.016, .003])], 'brass', None, 8)
o = text('CHOOSE ONE', .54, 'gold', (0, .34, 4.88), font='BASKVILL.TTF', depth=.03, spacing=1.18); o.data.bevel_depth = .006; o.data.bevel_resolution = 2
world((.30, .34, .42), .16); studio(1.15); lamp('Key', (-4.5, -6.5, 7.5), (0, 0, .2), 1.6, 950, (1, .90, .76)); lamp('Fill', (5.5, -7, -2), (0, 0, 0), 3.5, 190, (.60, .75, 1)); lamp('Strip', (4.5, -3, 4), (0, 0, 0), .5, 300, (.85, .92, 1), 6); lamp('Low', (-3.5, -5, -7), (0, 0, -2), 2, 240, (1, .72, .45))
for (x, z), c, e in zip(POS, ((1, .55, .15), (.5, .2, 1), (.2, .5, 1), (.25, .6, 1), (1, .15, .08), (.35, 1, .35)), (12, 12, 13, 5, 8, 11)): point('Aura', (x, .02, z+1.6), e*.8, c, .3).visible_glossy = False
camera((0, -30, .13), (0, 0, .13), 98.5); shoot(bounces=8)
