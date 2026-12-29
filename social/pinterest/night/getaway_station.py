"""The MOONFUEL petrol station, built in detail. exec after kit.py, gothkit.py. All marks are our own. station(YK, ZK): canopy front edge at y = YK, underside at z = ZK."""
def grime(name, c, r=.4, m=0., coat=0., wear=(.45, .43, .42), dirt=.55, streak=.5, bump=.10):
    """painted metal that has lived outdoors: edge wear, dirt in corners, rain streaks running down"""
    k = pbr(name, c, r, m, .5, coat=coat); a, f = k.noise(.9, 8, rough=.66), k.noise(12, 7, rough=.74); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (7, 7, .28); k.l(k.coord(), mp.inputs[0]); s = k.noise(1, 7, mp.outputs[0], .68); dk = tuple(x*.22+.012 for x in c)
    cc = k.mix(k.math('MULTIPLY', k.ramp(s, .50, .74), streak), c, dk); cc = k.mix(k.math('MULTIPLY', cavity(k, .16, .40, .95), dirt), cc, dk); cc = k.mix(k.math('MULTIPLY', k.ramp(a, .50, .72), .25), cc, tuple(x*.55 for x in c)); cc = k.mix(k.math('MULTIPLY', k.math('MULTIPLY', k.edge(.035), k.ramp(f, .46, .58)), .8), cc, wear); k.l(cc, k.b.inputs['Base Color'])
    k.l(k.math('ADD', r*.8, k.math('MULTIPLY', k.ramp(f, .35, .7), .22)), k.b.inputs['Roughness']); k.l(k.bump(f, bump, .006, k.bump(k.noise(70, 3), .04, .002)), k.b.inputs['Normal']); return k
def lathe(pr, n=16): return [(b*cos(a), b*sin(a), z) for a in np.linspace(0, 2*pi, n, endpoint=False) for z, b in pr], [(i*len(pr)+j, ((i+1) % n)*len(pr)+j, ((i+1) % n)*len(pr)+j+1, i*len(pr)+j+1) for i in range(n) for j in range(len(pr)-1)]
def neon(items, mat, back=None, par=None, r=.05):
    """glass tube with metal clips behind it. items: list of point lists (y is the depth)"""
    tubes('Tube', [(p, r) for p in items], mat, par, 10); cl = []
    for p in items:
        p = npa(p); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
        for u in np.arange(.25, s[-1], 1.1): q_ = npa([np.interp(u, s, p[:, i]) for i in range(3)]); cl.append(([q_+npa([0, .02, 0]), q_+npa([0, .20, 0])], .022))
    if cl: tubes('Clip', cl, 'steel_', par, 6)
def crescent_(x, y, z, R, mat, par=None, tube=True):
    n = 60; o_ = [(x+R*cos(a), y, z+R*sin(a)) for a in np.linspace(D(48), D(312), n)]; i_ = [(x+R*.37+R*.82*cos(a), y, z+R*.82*sin(a)) for a in np.linspace(D(294), D(66), n)]
    if tube: neon([o_+i_+o_[:1]], mat, par=par, r=.045); return
    mesh('Cresc', npa([p for q2 in zip(o_, i_[::-1]) for p in q2]), npa([(2*j, 2*j+1, 2*j+3, 2*j+2) for j in range(n-1)]), mat, par).modifiers.new('s', 'SOLIDIFY').thickness = .04
def station_mats():
    grime('enamel', (.66, .64, .66), .30, coat=.3); grime('pinkm', (.74, .045, .22), .32, coat=.4, wear=(.62, .55, .55)); grime('blackm', (.022, .020, .026), .36, coat=.3, wear=(.28, .27, .28)); grime('steel_', (.42, .42, .44), .34, 1., dirt=.7); grime('ribs', (.40, .39, .42), .45, .3, streak=.3); grime('yellowm', (.80, .50, .03), .5); grime('redm', (.60, .02, .02), .35, coat=.4)
    cloth('conc', (.23, .22, .225), (.10, .095, .10), weave=3, r=.88, dirt=.8, sheen=0); pbr('rubber', (.012, .012, .013), .55, 0, .4); pbr('matt', (.006, .006, .007), .9, 0, .1); pbr('paper', (.80, .77, .72), .8); metal('chromes', (.78, .78, .80), scale=.8, r=.12, wear=.2, hammer=.03)
    for n_, c, e in (('neonp', (1., .045, .30), 15.), ('neonw', (1., .70, .82), 7.), ('neonb', (.25, .62, 1.), 9.), ('neong', (.25, 1., .55), 8.), ('panel', (1., .86, .92), 3.4), ('lcd', (.42, .85, 1.), 1.6), ('led', (1., .10, .08), 7.), ('strip', (1., .84, .68), 4.5), ('fridge', (.55, .80, 1.), 1.5), ('deepneon', (.22, .006, .06), .35)): emit(n_, c, e)
    for n_, c in (('pr1', (.42, .02, .04)), ('pr2', (.02, .12, .38)), ('pr3', (.55, .22, .015)), ('pr4', (.02, .20, .10)), ('pr5', (.62, .05, .24)), ('pr6', (.52, .48, .47)), ('pr7', (.10, .03, .16)), ('pr8', (.24, .11, .04))): pbr(n_, c, .28, 0, .5, coat=.4)
    pbr('shopwall', (.46, .34, .33), .8); pbr('shoptile', (.50, .42, .40), .3)
PRM = ('pr1', 'pr2', 'pr3', 'pr4', 'pr5', 'pr6', 'pr7', 'pr8')
def goods(rows, seed=1):
    """fill shelves. rows: (x0, x1, y, z, max height). Bottles, cans, cartons, each with a label and cap"""
    r = np.random.default_rng(seed); bot = lathe([(0, 0), (0, .9), (.05, 1.), (.62, 1.), (.74, .72), (.84, .36), (.95, .34), (.95, 0)], 14); can = lathe([(0, 0), (0, .86), (.05, 1.), (.93, 1.), (1., .84), (1., 0)], 14); lab = lathe([(.18, 1.03), (.54, 1.03)], 14); cap_ = lathe([(.93, 0), (.93, .42), (1.03, .42), (1.03, 0)], 10); cu = ([(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (0, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); B = {}
    def put(kind, m, X): B.setdefault((kind, m), []).append(X)
    for x0, x1, y, z, hm in rows:
        x = x0
        while x < x1:
            t = r.integers(0, 3); m, l = PRM[r.integers(0, 8)], PRM[r.integers(0, 8)]; h = hm*r.uniform(.62, .94); w = h*(.17 if t == 0 else .27 if t == 1 else r.uniform(.22, .34)); h = h if t != 1 else h*.72
            for i in range(r.integers(2, 6)):                                  # the same thing stands several times next to itself
                if x+2*w > x1: break
                c = x+w; X = lambda s=1., h_=h, dz=0: npa([[w*s, 0, 0, c], [0, w*s*(1 if t < 2 else .8), 0, y+r.uniform(-.03, .03)], [0, 0, h_, z+dz]]); X0 = X()
                if t == 0: put('b', m, X0); put('l', l, X0); put('c', 'pr6', X0)
                elif t == 1: put('n', m, X0); put('l', l, X0)
                else: put('u', m, X0); X1 = X0.copy(); X1[0, 0] *= .72; X1[1, 1] *= 1.02; X1[2, 2] *= .34; X1[2, 3] += h*.42; put('u', l, X1)
                x += 2*w+.03
            x += r.uniform(.02, .10)
    for (kd, m), X in B.items(): v, f = dict(b=bot, n=can, l=lab, c=cap_, u=cu)[kd]; stamp('Goods', npa(v), npa(f), npa(X), m, None, kd != 'u')
def pump(x, y, seed=0, tall=10.4, no='3'):
    """fuel pump about 3.4 wide: light box, price screens, grade buttons, card reader, nozzles in holsters, hoses on a swing arm"""
    e = empty('Pump', (x, y, .44)); r = np.random.default_rng(seed); W, Dp = 1.42, .78
    rbox('Plinth', (W+.22, Dp+.22, .24), 'conc', e, (0, 0, .24), .06); rbox('Body', (W, Dp, 4.0), 'enamel', e, (0, 0, 4.4), .16); rbox('Kick', (W+.02, Dp+.02, .34), 'blackm', e, (0, 0, .82), .05)
    for z in (3.15, 6.35): rbox('Seam', (W+.012, Dp+.012, .018), 'matt', e, (0, 0, z), .004)
    for s in (-1, 1): rbox('Edge', (.055, .05, 3.7), 'chromes', e, (s*(W-.03), -Dp-.01, 4.6), .03); rivets([(s*(W-.20), -Dp-.004, z) for z in np.arange(1.4, 3.1, .42)], [(0, -1, 0)]*4+[(0, -1, 0)], .032, 'chromes', e) if False else None
    [rbox('Louvre', (.62, .03, .022), 'matt', e, (0, -Dp-.005, 1.5+.13*i), .006, rot_=(18, 0, 0)) for i in range(9)]; crescent_(0, -Dp-.012, 2.78, .20, 'pinkm', e, False); rivets([(sx*1.18, -Dp-.004, z) for sx in (-1, 1) for z in (1.35, 2.0, 2.65, 3.35, 6.15)], [(0, -1, 0)]*10, .035, 'chromes', e)
    # head: bezel, two price screens, buttons, reader
    rbox('Bezel', (W-.10, .07, 1.02), 'blackm', e, (0, -Dp-.03, 7.42), .09); 
    for z, t_, lb in ((7.98, '24.12', 'THIS SALE'), (7.42, '08.30', 'LITRES')):
        rbox('LCDf', (.80, .03, .235), 'chromes', e, (-.38, -Dp-.10, z), .03); rbox('LCD', (.75, .02, .195), 'lcd', e, (-.38, -Dp-.125, z), .01); text(t_, .40, 'matt', (-.38, -Dp-.150, z-.135), font='consolab.ttf', depth=.004, parent=e, spacing=1.05); text(lb, .105, 'enamel', (-1.16, -Dp-.105, z+.265), font='bahnschrift.ttf', depth=.002, parent=e, align='LEFT')
    for j, (n_, m_) in enumerate((('91', 'pinkm'), ('95', 'enamel'), ('98', 'yellowm'))): rbox('Grade', (.225, .035, .165), m_, e, (-.92+.53*j, -Dp-.115, 6.80), .035); text(n_, .22, 'matt', (-.92+.53*j, -Dp-.158, 6.725), font='bahnschrift.ttf', depth=.003, parent=e)
    rbox('Reader', (.32, .07, .74), 'steel_', e, (.92, -Dp-.10, 7.55), .05); rbox('RScr', (.24, .02, .16), 'neong', e, (.92, -Dp-.175, 8.05), .01); [rbox('Key', (.052, .02, .042), 'enamel', e, (.92+.15*(i % 3-1), -Dp-.180, 7.66-.125*(i//3)), .012) for i in range(12)]; rbox('Slot', (.20, .025, .020), 'matt', e, (.92, -Dp-.178, 7.08), .004); rbox('SlotL', (.24, .02, .05), 'neonb', e, (.92, -Dp-.172, 7.00), .01)
    # light box on top
    rbox('Neck', (W-.25, Dp-.2, .22), 'steel_', e, (0, 0, 8.55), .04); rbox('Top', (W+.24, Dp+.10, .66), 'pinkm', e, (0, 0, 9.32), .20); rbox('TopR', (W+.12, .04, .50), 'chromes', e, (0, -Dp-.10, 9.32), .06); rbox('TopL', (W+.05, .035, .435), 'deepneon', e, (0, -Dp-.125, 9.32), .05); text('MOONFUEL', .56, 'neonw', (.20, -Dp-.175, 9.12), font='impact.ttf', depth=.008, parent=e, spacing=1.06); crescent_(-1.10, -Dp-.175, 9.32, .22, 'neonw', e, False)
    tubes('TopN', [([(-W-.20, -Dp-.16, z), (W+.20, -Dp-.16, z)], .028) for z in (8.74, 9.90)], 'neonp', e, 8)
    # nozzles on both sides, hoses hang from a swing arm
    for s in (-1, 1):
        rbox('Holster', (.17, .34, .62), 'blackm', e, (s*(W+.16), -.25, 5.9), .07); rbox('HolsterL', (.02, .22, .10), ('pinkm', 'yellowm')[s > 0], e, (s*(W+.34), -.25, 6.36), .01)
        sculpt('Nozzle', lambda p, s=s: su(su(box(p, (s*(W+.42), -.30, 6.62), (.13, .30, .17), .09), path(p, [((s*(W+.42), -.55, 6.62), .085), ((s*(W+.42), -.78, 6.35), .065), ((s*(W+.42), -.80, 5.95), .055)], .04), .05), path(p, [((s*(W+.42), -.02, 6.60), .10), ((s*(W+.42), .08, 6.20), .085), ((s*(W+.42), -.05, 5.75), .08)], .05), .06), (min(s*(W+.1), s*(W+.75)), -1., 5.5), (max(s*(W+.1), s*(W+.75)), .35, 7.0), .022, ('pinkm', 'blackm')[s > 0], e)
        tubes('Trigger', [(spline([(s*(W+.42), -.42, 6.45), (s*(W+.42), -.38, 6.15), (s*(W+.42), -.20, 5.95), (s*(W+.42), -.06, 5.80)], 20), .024)], 'chromes', e, 8); tubes('Arm', [(spline([(s*(W-.2), .2, 8.5), (s*(W+.3), .2, 8.75), (s*(W+.85), .05, 8.72)], 24), .055)], 'chromes', e, 10)
        h = spline([(s*(W+.42), -.05, 5.75), (s*(W+.45), -.10, 4.6), (s*(W+.72), -.25, 3.0), (s*(W+1.05), -.25, 2.4), (s*(W+1.25), -.1, 3.4), (s*(W+1.05), .05, 6.6), (s*(W+.85), .05, 8.70)], 130); tubes('Hose', [(h, .072+.006*(np.arange(130) % 2))], 'rubber', e, 12); [tubes('Clamp', [([h[i], h[i+3]], .098)], 'chromes', e, 14) for i in (2, 66, 122)]
    for (sx, sz, w, h_, m_, t_) in ((-.75, 5.55, .42, .30, 'yellowm', 'NO FLAME'), (.72, 5.60, .34, .42, 'paper', 'PUMP '+no), (.1, 4.4, .55, .36, 'pinkm', 'VEIL PAYS')): rbox('Sticker', (w, .008, h_), m_, e, (sx, -Dp-.008, sz), .02, rot_=(0, r.uniform(-4, 4), 0)); text(t_, w*.36, 'matt', (sx, -Dp-.022, sz-.06), font='impact.ttf', depth=.002, parent=e)
    return e
def frame_shop(YS):
    """lit shop with a real inside: tiled back wall, fridges, shelf rows, ceiling tubes, window frames, signs"""
    HW, Z0, Z1, DP = 19., 1.7, 12.6, 8.5
    rbox('SFloor', (HW, DP/2, .1), 'shoptile', None, (0, YS+DP/2, .5), .02); rbox('SBack', (HW, .1, 7), 'shopwall', None, (0, YS+DP, 6.8), .02); rbox('SCeil', (HW, DP/2, .1), 'shopwall', None, (0, YS+DP/2, 13.1), .02); [rbox('SSide', (.3, DP/2, 7), 'conc', None, (s*HW, YS+DP/2, 7), .03) for s in (-1, 1)]
    for x in np.arange(-15, 16, 6.): [rbox('Strip', (2.0, .10, .05), 'strip', None, (x, YS+y, 12.95), .02) for y in (2., 5.5)]
    for x in np.arange(-16.5, 17, 5.5): lamp('SL', (x, YS+3.5, 12.6), (x, YS+4.2, 0), 4.5, 210, (1, .70, .52), size_y=2.5)
    rows = []                                                                  # back wall: fridges in the middle, shelves at the sides
    for i in range(8):
        x = -14+4*i; fr_ = 2 <= i <= 6
        rbox('CaseB', (1.92, .05, 5.2), 'fridge' if fr_ else 'shopwall', None, (x, YS+DP-.15, 6.4), .02); [rbox('CaseF', (.09, .55, 5.4), 'blackm' if fr_ else 'steel_', None, (x+s*1.95, YS+DP-.6, 6.5), .03) for s in (-1, 1)]
        for z in np.arange(1.9, 11., 1.72): rbox('CaseS', (1.86, .52, .045), 'steel_', None, (x, YS+DP-.65, z), .01); rows.append((x-1.8, x+1.8, YS+DP-.85, z+.05, 1.45)); rbox('Tag', (1.86, .012, .085), 'paper', None, (x, YS+DP-1.18, z-.02), .005)
        if fr_: rbox('FTop', (1.95, .5, .42), 'pinkm', None, (x, YS+DP-.62, 12.1), .04); text(('COLD', 'MOON MILK', 'ICE', 'COLA', 'STATIC')[i-2], .52, 'neonw', (x, YS+DP-1.15, 11.93), font='impact.ttf', depth=.01)
    for x0, x1 in ((-17, -10.5), (-8.7, -1.6), (3.6, 9.4), (11, 17)):           # low shelf rows near the window
        for z in (2.3, 4.0, 5.7, 7.4): rbox('Gon', ((x1-x0)/2, .5, .05), 'enamel', None, ((x0+x1)/2, YS+1.9, z), .015); rows.append((x0+.08, x1-.08, YS+1.72, z+.05, 1.38)); rbox('GonT', ((x1-x0)/2, .012, .10), 'pinkm', None, ((x0+x1)/2, YS+1.39, z-.01), .005)
        [rbox('GonP', (.06, .5, 4.4), 'steel_', None, (x, YS+1.9, 4.8), .02) for x in (x0, (x0+x1)/2, x1)]; rbox('GonH', ((x1-x0)/2, .05, .36), 'blackm', None, ((x0+x1)/2, YS+1.6, 9.15), .03); text('SNACKS   *   TAPES   *   OIL', .40, 'neonw', ((x0+x1)/2, YS+1.53, 9.02), font='bahnschrift.ttf', depth=.004)
    goods(rows, 5)
    # front: sill, frames, sign band with ribbed cladding, awning
    rbox('Sill', (HW, .35, Z0/2), 'conc', None, (0, YS, Z0/2), .05); rbox('SillC', (HW, .42, .07), 'steel_', None, (0, YS, Z0+.03), .02)
    for x in np.arange(-19, 19.1, 3.8): rbox('MullV', (.10, .16, (Z1-Z0)/2), 'blackm', None, (x, YS, (Z0+Z1)/2), .03)
    for z in (Z0+.15, 9.9, Z1): rbox('MullH', (HW, .14, .10), 'blackm', None, (0, YS, z), .03)
    rbox('Band', (HW+.2, .5, 1.95), 'blackm', None, (0, YS+.1, 14.75), .06); [rbox('BandR', (.055, .05, 1.85), 'blackm', None, (x, YS-.44, 14.75), .02) for x in np.arange(-19, 19.1, .42)]; [rbox('BandT', (HW+.3, .62, .10), 'steel_', None, (0, YS+.1, z), .03) for z in (12.85, 16.75)]
    neon([[(-19, YS-.70, z), (19, YS-.70, z)] for z in (13.10, 16.45)], 'neonp', r=.055)
    t_ = lambda **k_: text('NIGHT SHOP', 2.35, **k_); t_(mat='enamel', loc=(.6, YS-.62, 13.92), depth=.12, spacing=1.12); t_(mat='neonw', loc=(.6, YS-.76, 13.92), depth=.004, spacing=1.12); crescent_(-6.6, YS-.75, 14.75, .85, 'neonp'); crescent_(8.0, YS-.75, 14.75, .85, 'neonp')
    # window signs
    rbox('OpenB', (1.45, .03, .62), 'matt', None, (-3.2, YS-.22, 11.2), .06); o = text('OPEN 24H', .82, 'neonp', (-3.2, YS-.30, 10.90), font='bahnschrift.ttf'); o.data.fill_mode = 'NONE'; o.data.bevel_depth = .026; neon([[(-3.2+1.38*cos(a)*abs(cos(a))**-.6, YS-.29, 11.2+.54*sin(a)*abs(sin(a))**-.6) for a in np.linspace(.01, 2*pi+.01, 60)]], 'neonb', r=.024)
    for x, z, w, h_, m_, a_, b_ in ((5.2, 11.2, .75, 1.0, 'pinkm', 'DROP 01', 'HEAVY'), (7.6, 11.2, .75, 1.0, 'paper', 'LOST', 'ONE MOON'), (12.5, 11., 1.1, .8, 'yellowm', 'HOT', 'NOODLES'), (-12.6, 11.1, 1.1, .8, 'paper', 'CASH', 'OR SOULS')): rbox('Poster', (w, .012, h_), m_, None, (x, YS-.17, z), .01, rot_=(0, g.uniform(-2.5, 2.5), 0)); text(a_, w*.50, 'matt', (x, YS-.19, z+h_*.30), depth=.002); text(b_, w*.42, 'matt', (x, YS-.19, z-h_*.55), depth=.002); crescent_(x, YS-.19, z+.02, w*.22, 'matt', None, False)
    # roof plant
    for x in (-13, -7.6, 12.5): rbox('AC', (1.3, 1., .8), 'enamel', None, (x, YS+2.5, 17.7), .08); [rbox('ACl', (1.1, .02, .03), 'matt', None, (x, YS+1.49, 17.25+.14*i), .005) for i in range(7)]
def canopy(YK, ZK):
    HX, DY = 19., 9.
    rbox('Slab', (HX, DY, .78), 'ribs', None, (0, YK+DY, ZK+1.02), .05); 
    for x in np.arange(-HX+1.9, HX, 3.8): rbox('Fas', (1.875, .07, .80), 'blackm', None, (x, YK-.06, ZK+.95), .035); rivets([(x+sx*1.72, YK-.135, ZK+.95+sz*.66) for sx in (-1, 1) for sz in (-1, 1)], [(0, -1, 0)]*4, .040, 'chromes', None)
    [rbox('Gutter', (HX+.1, .16, .09), 'steel_', None, (0, YK-.10, z), .03) for z in (ZK+.06, ZK+1.84)]; neon([[(-HX, YK-.36, z), (HX, YK-.36, z)] for z in (ZK+.22, ZK+.36)], 'neonp', r=.042); neon([[(-HX, YK-.36, ZK+1.68), (HX, YK-.36, ZK+1.68)]], 'neonp', r=.05)
    text('MOONFUEL', .98, 'enamel', (-5.7, YK-.20, ZK+.62), font='impact.ttf', depth=.05, spacing=1.12); text('MOONFUEL', .98, 'neonw', (-5.7, YK-.262, ZK+.62), font='impact.ttf', depth=.002, spacing=1.12); crescent_(-9.1, YK-.24, ZK+.97, .42, 'neonp')
    for x, a_, b_ in ((3.2, '91', '19.8'), (6.2, '95', '24.1'), (9.2, '98', '27.3')): rbox('PriceB', (1.32, .05, .46), 'matt', None, (x, YK-.18, ZK+.97), .04); text(a_, .44, 'enamel', (x-.86, YK-.245, ZK+.81), font='bahnschrift.ttf', depth=.004); text(b_, .72, 'led', (x+.32, YK-.245, ZK+.73), font='consolab.ttf', depth=.004)
    for y in np.arange(YK+.4, YK+2*DY, .46): rbox('Rib', (HX, .13, .045), 'ribs', None, (0, y, ZK+.20), .03)                                             # ribbed ceiling
    for x in (-12.4, -4.2, 4.2, 12.4): rbox('BeamB', (.16, DY, .035), 'enamel', None, (x, YK+DY, ZK-.36), .015); rbox('BeamW', (.045, DY, .26), 'enamel', None, (x, YK+DY, ZK-.10), .01)
    for x in (-8.3, 0, 8.3):
        for y in (YK+2.6, YK+7.6, YK+12.6):
            rbox('LF', (1.62, .92, .13), 'enamel', None, (x, y, ZK+.0), .05); rbox('LP', (1.46, .76, .03), 'panel', None, (x, y, ZK-.125), .01); [rbox('LV', (.016, .76, .06), 'steel_', None, (x+dx, y, ZK-.17), .004) for dx in np.linspace(-1.46, 1.46, 13)]; [rbox('LH', (1.46, .016, .06), 'steel_', None, (x, y+dy, ZK-.17), .004) for dy in np.linspace(-.76, .76, 7)]; lamp('CL', (x, y, ZK-.35), (x, y, 0), 2.6, 330, (1, .84, .91), size_y=1.4)
    tubes('Conduit', [([(-HX, YK+1.2, ZK-.02), (HX, YK+1.2, ZK-.02)], .05), ([(-HX, YK+1.42, ZK-.02), (HX, YK+1.42, ZK-.02)], .032)]+[([(x, YK+1.2, ZK-.02), (x, YK+2, ZK-.02)], .032) for x in (-8.3, 0, 8.3)], 'steel_', None, 10); [rbox('JBox', (.16, .16, .09), 'enamel', None, (x, YK+1.2, ZK-.04), .02) for x in (-8.3, -2, 0, 5.5, 8.3)]
    for x in (-2, 5.5): sculpt('Cam', lambda p, x=x: su(box(p, (x, YK+.75, ZK-.62), (.16, .38, .15), .08), cap(p, (x, YK+1.0, ZK-.5), (x, YK+1.2, ZK-.05), .04), .06), (x-.4, YK+.1, ZK-.95), (x+.4, YK+1.4, ZK), .02, 'enamel'); tubes('Lens', [([(x, YK+.36, ZK-.64), (x, YK+.33, ZK-.64)], .10)], 'matt', None, 16); rbox('Rec', (.02, .01, .02), 'led', None, (x+.11, YK+.36, ZK-.54), .005)
def column(x, y, ZK, no):
    rbox('ColK', (1.5, 1.5, .24), 'conc', None, (x, y, .24), .10); rbox('Col', (.70, .70, ZK/2-.2), 'enamel', None, (x, y, ZK/2+.2), .09); [rbox('ColS', (.708, .708, .016), 'matt', None, (x, y, z), .004) for z in (3.3, 6.6, 9.9)]; [rbox('ColE', (.045, .045, ZK/2-.3), 'steel_', None, (x+sx*.68, y-.68, ZK/2+.2), .015) for sx in (-1, 1)]
    rbox('ColB', (.73, .73, .62), 'pinkm', None, (x, y, 8.6), .05); text(no, 1.02, 'enamel', (x, y-.745, 8.22), font='impact.ttf', depth=.01); rbox('ColG', (.80, .80, .9), 'yellowm', None, (x, y, 1.35), .05); [rbox('Haz', (.12, .02, .95), 'matt', None, (x+dx, y-.805, 1.35), .005, rot_=(0, 28, 0)) for dx in (-.5, -.05, .4)]
    rivets([(x+sx*.52, y-.705, z+dz) for sx in (-1, 1) for z in (3.3, 6.6, 9.9) for dz in (-.18, .18)], [(0, -1, 0)]*12, .034, 'chromes', None); tubes('Down', [([(x+.50, y-.80, ZK), (x+.50, y-.80, 2.4)], .06)], 'steel_', None, 12); [ring((x+.50, y-.80, z), .075, .022, 'chromes', None, (0, 0, 1)) for z in (4, 7.2, 10.8, 12.8)]
    rbox('Pap', (.40, .008, .54), 'paper', None, (x-.12, y-.712, 11.4), .005, rot_=(0, 3, 0)); text('MISSING', .185, 'matt', (x-.12, y-.725, 11.70), depth=.002); crescent_(x-.12, y-.725, 11.38, .18, 'matt', None, False); rbox('Horn', (.26, .16, .18), 'blackm', None, (x-.35, y-.85, 12.7), .05); rbox('HornL', (.05, .01, .03), 'led', None, (x-.35, y-1.02, 12.7), .005)
def roofsign(YK, ZK, size=3.3, x=0):
    """GETAWAY: metal channel letters, twin glass tubes, standing on a braced steel frame"""
    z = ZK+2.55; s_ = np.load(R_.parent/'work/night/getaway/sign.npy'); PP = 120; hh, ww = s_.shape; X0, Z0 = x-ww/PP/2, z-.5
    def sdf(p):
        u, v = np.clip((p[..., 0]-X0)*PP, 0, ww-1.01), np.clip((p[..., 2]-Z0)*PP, 0, hh-1.01); i, j = v.astype(int), u.astype(int); a, b = v-i, u-j; return (s_[i, j]*(1-a)*(1-b)+s_[i+1, j]*a*(1-b)+s_[i, j+1]*(1-a)*b+s_[i+1, j+1]*a*b).astype('f4')
    lo, hi = (X0, YK-.1, Z0), (X0+ww/PP, YK+.9, Z0+hh/PP); wall = lambda p: np.maximum(np.maximum(np.abs(sdf(p)+.03)-.035, np.abs(p[..., 1]-YK-.48)-.33), -9); sculpt('SignRim', wall, lo, hi, .021, 'blackm'); sculpt('SignBack', lambda p: np.maximum(sdf(p)+.02, np.abs(p[..., 1]-YK-.62)-.04), lo, hi, .021, 'deepneon')
    for off, r_, m_, y_ in ((.085, .040, 'neonp', .24), (.225, .026, 'neonw', .28)): sculpt('SignTube', lambda p: np.hypot(sdf(p)+off, p[..., 1]-YK-y_)-r_, lo, hi, .0165, m_)
    L_ = 7.6; it = [([(x-L_, YK+.95, zz), (x+L_, YK+.95, zz)], .055) for zz in (z+.35, z+size*.70)]; P = np.linspace(-L_, L_, 9)
    for i, a in enumerate(P): it += [([(x+a, YK+.95, ZK+1.8), (x+a, YK+.95, z+size*.82)], .06), ([(x+a, YK+.95, z+size*.70), (x+a, YK+3.2, ZK+1.8)], .04)]; it += [([(x+a, YK+1., ZK+1.85), (x+P[i+1], YK+1., z+size*.70)], .03)] if i < 8 else []
    tubes('Frame', it, 'steel_', None, 10); tubes('Cable', [(spline([(x-7, YK+.7, z+.2), (x-4, YK+.75, z-.35), (x, YK+.7, z-.1), (x+4, YK+.75, z-.4), (x+7.3, YK+.7, z+.1)], 60), .03)], 'rubber', None, 6); [rbox('Trafo', (.32, .2, .22), 'steel_', None, (x+a, YK+.8, ZK+2.1), .04) for a in (-5.6, 0, 5.6)]
def props(YK):
    """things that live on a forecourt"""
    for x, y in ((-1.7, YK+2.2), (3.2, YK+2.2)): tubes('Bollard', [([(x, y, 0), (x, y, 2.9), (x, y, 3.02), (x, y, 3.08)], [.26, .26, .20, .01])], 'yellowm', None, 24)
    for i, (x, y) in enumerate(((-10.2, YK+4), (-10.2, YK+5.6))): [tubes('OldTyre', [([(x+.95*cos(a), y+.95*sin(a), .36+.68*j) for a in np.linspace(0, 2*pi, 60)], .33)], 'rubber', None, 14) for j in range(4-i)]
def station(YK, ZK):
    station_mats(); canopy(YK, ZK); [column(x, YK+6, ZK, n_) for x, n_ in ((-8.4, '3'), (8.4, '4'))]; roofsign(YK, ZK); rbox('Island', (4.6, 1.9, .22), 'conc', None, (1.4, YK+6, .22), .12); pump(1.35, YK+6, 1, no='4'); pump(-5.4, YK+6, 2); pump(12.4, YK+6, 3, no='5'); frame_shop(YK+17); props(YK)
def beads(o, X, n, seed=3, r=(.016, .055), zmin=.25, mat='water'):
    """rain drops sitting on a surface: squashed domes along the normal"""
    me = o.data; rr = np.random.default_rng(seed); ar = np.array([p.area for p in me.polygons]); no = npa([p.normal for p in me.polygons]); co_ = npa([p.center for p in me.polygons]); R3 = npa(X.to_3x3()); nw = no@R3.T; nw /= np.linalg.norm(nw, axis=1)[:, None]; pw = npa([X@V(c) for c in co_]); w = ar*np.clip((nw[:, 2]-zmin)/(1-zmin), 0, 1)**.5*(pw[:, 1] < 2); w = np.nan_to_num(w); idx = rr.choice(len(ar), n, p=w/w.sum()); M_ = []
    for i in idx:
        s = min(r[1], r[0]*rr.random()**(-1/2.6)); N_ = nw[i]; a = np.cross(N_, [1, .3, .2]); a /= np.linalg.norm(a); b = np.cross(N_, a); j = rr.normal(0, .018, 2); p = pw[i]+a*j[0]+b*j[1]; M_.append(np.stack([a*s*rr.uniform(.85, 1.2), b*s*rr.uniform(.85, 1.2), N_*s*.55, p], 1))
    v, f = lathe([(0, 1.), (.35, .94), (.7, .70), (.92, .36), (1., .0)], 10); stamp('Beads', npa(v), npa(f), npa(M_), mat)
