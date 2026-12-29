"""Veil's girlfriend for DROP 02 GETAWAY: grown woman, own look. Cropped pink leather jacket, black knit, bone cargo pants, moon boots, long black hair with one white streak.
exec after kit.py, folk.py, gothkit.py and knit(); girl(root, **pose) dresses a Person. All clothes hang on the bones, so any pose works."""
def girl_mats():
    skinmat('gskin', (.66, .50, .43), .12); hairmat('ghair', (.008, .007, .010), (.040, .034, .050), .26); hairmat('gwhite', (.62, .61, .62), (.92, .91, .92), .34); facemats((.62, .03, .22)); pbr('glip', (.36, .015, .06), .26, coat=.5); pbr('gnail', (.80, .04, .22), .12, coat=1.); pbr('gshade', (.40, .16, .17), .8)
    hide_('gjacket', (.74, .040, .235)); hide_('gleather', (.014, .013, .015)); knit('gknit', (.030, .029, .033), (.006, .006, .007), 15.); knit('grib', (.022, .021, .025), (.005, .005, .006), 24.); cloth('gcargo', (.66, .62, .56), (.40, .37, .33), weave=95, r=.85, dirt=.5, sheen=.2); pbr('gthread', (.80, .06, .26), .7); pbr('gblack', (.012, .012, .014), .7); cloth('gred', (.50, .006, .012), (.24, .002, .005), weave=120, r=.7)
def girl(G, seed=21, step=.015, **pose):
    q = rnd(6); g = np.random.default_rng(41); G.scale = (.93, .95, 1.13); P = Person(G, dict(top='gknit', sleeve='gjacket', fore='gjacket', hand='gskin', pants='gcargo', boot='gleather', sole='gblack', skin='gskin'), seed=seed, step=step, **pose); C_, HB, T_ = P.C, P.HB, P.T; HB.scale = (1., 1., .92); [setattr(h, 'scale', (.84, .84, .84)) for h in P.ha]
    # ---- body: fitted knit, drawn in at the waist
    P.torso.hide_render = True
    def tank(p): z = p[..., 2]; w = 1-.17*np.exp(-((z+.42)/.42)**2); r_ = np.stack([p[..., 0]/w, p[..., 1]/(w*.5+.5), z], -1); return box(r_, (0, 0, 0), (.965, .485, 1.0), .17)*.9+folds(p, .018, 5, 2.4, .3)
    sculpt('Tank', tank, (-1.15, -.65, -1.12), (1.15, .65, 1.12), .014, 'gknit', C_); sculpt('Turtle', lambda p: np.maximum(box(p, (0, .02, 1.05), (.40, .37, .19), .12), .84-p[..., 2]), (-.55, -.5, .8), (.55, .5, 1.3), .012, 'grib', C_)
    # ---- cropped jacket, open, big lapels
    def jk(p):
        x, y, z = p[..., 0], p[..., 1], p[..., 2]; d = box(p, (0, .02, .42), (1.17, .68, .64), .24)+folds(p, .034, 8, 1.8, .5); gap = np.abs(x)-(.36+.20*np.clip(z+.1, 0, 1)); d = np.maximum(d, -np.maximum(gap, y+.30)); d = np.maximum(d, -box(p, (0, .02, .40), (1.02, .54, .80), .15)); d = np.maximum(d, -box(p, (0, -.06, 1.0), (.56, .50, .45), .16)); return d
    sculpt('Jacket', jk, (-1.35, -.85, -.35), (1.35, .85, 1.2), .0145, 'gjacket', C_)
    def hem(p): x, y, z = p[..., 0], p[..., 1], p[..., 2]; d = np.maximum(box(p, (0, .02, -.235), (1.13, .65, .125), .10), -box(p, (0, .02, -.235), (1.00, .53, .4), .1)); d = d-.012*np.cos((np.abs(x)*(np.abs(y) > .5)+np.abs(y)*(np.abs(y) <= .5))*70); return np.maximum(d, -np.maximum(np.abs(x)-.38, y+.2))
    sculpt('Hem', hem, (-1.3, -.8, -.42), (1.3, .8, -.05), .012, 'grib', C_)
    for s in (-1, 1):
        lp = [(s*.40, 1.04), (s*.86, .98), (s*.98, .70), (s*.80, .62), (s*.90, .46), (s*.40, -.02), (s*.375, .20)]; lp = lp if s < 0 else lp[::-1]; o = slab('Lapel', lp, .045, 'gjacket', C_, .016); o.location.y = -.735; o.rotation_euler = (D(1.5), 0, 0)
        c_ = npa(lp+[lp[0]]); c0 = c_[:-1].mean(0); u = spline([(a, -.775, b) for a, b in (c0+(c_-c0)*.90)], 160); stitch(u, 'gblack', C_, .045, .0055)
        z_ = np.linspace(-.33, .10, 60); tubes('Zip', [([(s*(.375+.01), -.715, z) for z in z_], .018+.008*np.sign(np.sin(np.linspace(0, 190, 60))))], 'silver', C_, 6); ring((s*.385, -.745, -.02), .035, .010, 'silver', C_, (1, .4, 0)); rivets([(s*.80, -.79, .885)], [(0, -1, 0)], .040, 'silver', C_)
        tubes('PocketZip', [([(s*.62+s*.26*t, -.700, .02+.24*t) for t in np.linspace(0, 1, 40)], .014+.006*np.sign(np.sin(np.linspace(0, 130, 40))))], 'silver', C_, 6); tubes('Epaulet', [([(s*.62, -.12, 1.09), (s*1.12, -.12, 1.055)], .030)], 'gblack', C_, 8)
    for i, (u, l) in enumerate(zip(P.up, P.lo)):
        for o in (u, l):
            for c in o.children: c.hide_render = True
        sd_ = 60+7*i
        def su_(p): z = p[..., 2]; return box(p, (0, 0, -.44), (.505, .505, .70), .19)+folds(p, .034, sd_, 2.1, .6)
        def sl_(p): z = p[..., 2]; d = box(p, (0, 0, -.32), (.495, .495, .54), .16)+folds(p, .042, sd_+3, 2.1, -.5)*(1-np.clip((-z-.62)/.15, 0, 1)); return np.maximum(d, -box(p, (0, 0, -1.0), (.41, .41, .36), .1))
        sculpt('SleeveU', su_, (-.78, -.78, -1.32), (.78, .78, .42), .0145, 'gjacket', u); sculpt('SleeveL', sl_, (-.76, -.76, -1.0), (.76, .76, .34), .0145, 'gjacket', l); x_, y_ = rrect(np.linspace(0, 1, 260), .503, .503, 5.); [stitch(np.stack([x_, y_, np.full(260, z)], 1), 'gblack', l, .045, .0055) for z in (-.74, -.79)]; tubes('CuffZip', [([(.10, -.500, z) for z in np.linspace(-.84, -.40, 50)], .014+.006*np.sign(np.sin(np.linspace(0, 170, 50))))], 'silver', l, 6)
    # ---- red thread on her left wrist, to match his
    l = P.lo[0]; x_, y_ = rrect(np.linspace(0, 1, 200), .425, .425, 5.); tubes('RedThread', [(np.stack([x_, y_, np.full(200, z)+.008*np.sin(np.linspace(0, 80, 200))], 1), .026) for z in (-.885, -.935)], 'gred', l, 8)
    # ---- face
    eyes(HB, 'iris', tilt=.10, z=.0, w=.114, h=.126, brow='lash', brow_tilt=.09); mouth(HB, z=-.33, w=.120, bend=.026, mat='glip', t=.036)
    for s in (-1, 1): plate_on_face('Wing', [(s*.335, .055), (s*.355, .010), (s*.455, .115)], 'lash', HB, y=-.600); plate_on_face('Blush', [(s*(.40+.10*cos(a)), -.20+.035*sin(a)) for a in np.linspace(0, 2*pi, 24, endpoint=False)], 'gshade', HB, y=-.5955) if 0 else None
    plate_on_face('Mole', [(.20+.013*cos(a), -.235+.013*sin(a)) for a in np.linspace(0, 2*pi, 12, endpoint=False)], 'lash', HB, y=-.600)
    # ---- long hair: blunt fringe, sleek lengths, one white streak
    sculpt('Scalp', lambda p: np.maximum(box(p, (0, .04, .06), (.665, .655, .62), .23), -np.maximum(p[..., 2]-.0, -(p[..., 2]-.30-9*np.clip(p[..., 1]+.40, 0, 1)))*1. if False else np.minimum(9, .30-p[..., 2]-np.clip(p[..., 1]+.42, 0, 1)*2.0)), (-.8, -.8, -.75), (.8, .8, .8), .014, 'ghair', HB); L1, L2 = [], []
    for i in range(96):
        x = -.63+1.26*(i+.5)/96; ln = .155+.018*sin(i*2.1)+.05*max(0, abs(x)-.45); L1.append(ribbon([(x*.60, -.20, .698), (x*.86, -.52, .635), (x*.96, -.655, .52), (x*1.0, -.690, .36), (x*1.02, -.705, .36-ln)], q.uniform(.018, .030), .014, (1, 0, 0)))
    for s in (-1, 1):
        for i in range(150):
            y = -.64+1.28*(i/149); front = i < 62; ln = q.uniform(1.75, 2.05) if front else q.uniform(2.0, 2.4); u = i/61 if front else 0; yb = -.90-.05*sin(i*1.7)+.05*u if front else .84+.10*(i-62)/88; xb = s*(.44+.36*u+q.uniform(-.03, .03)) if front else s*(.76+q.uniform(-.05, .10)); w_ = .05*sin(i*.9)
            R = [(s*.015, y*.72, .690), (s*.36, y*.90, .692), (s*.60, y*.98, .590), (s*.692, y*1.02, .34), (s*.735, y*1.04-.03*front, .02), (s*(.755+.01*sin(i)), y*.8-.22*front+.12*(not front), -.36), (xb+s*.05, yb, -.72), (xb+s*w_*.4, yb-.03, -.72-ln*.35), (xb*.94+s*w_, yb+.02, -.40-ln*.72)]
            (L2 if s > 0 and 4 <= i <= 24 else L1).append(ribbon(R, q.uniform(.026, .046), .016, (.5*s if front else .1*s, 1 if not front else .5, 0)))
    for i in range(130): x = -.70+1.40*i/129; ln = q.uniform(2.0, 2.4); L1.append(ribbon([(x*.5, .10, .692), (x*.75, .48, .665), (x*.95, .665, .42), (x*1.02, .73, 0), (x*1.06, .80, -.5), (x*1.12, .92, -.4-ln*.45), (x*1.16, .95, -.4-ln*.85)], .040, .018, (1, 0, 0)))
    locks('Hair', L1, 'ghair', HB); locks('Streak', L2, 'gwhite', HB)
    # ---- jewellery: moon earrings, choker, two chains
    for s in (-1, 1): a = np.linspace(D(40), D(320), 40); tubes('EarMoon', [([(s*.86, -.60+.10*sin(b)*0-.02, -.42+.0) if 0 else (s*(.70)+.105*cos(b), -.88, -.36+.105*sin(b)) for b in a], .004+.024*np.sin(np.linspace(0, pi, 40)))], 'silver', HB, 10); chain([(s*.68, -.72, -.10), (s*.70, -.80, -.24)], .020, 'silver', HB)
    x_, y_ = rrect(np.linspace(0, 1, 160), .425, .395, 5.); tubes('Choker', [(np.stack([x_, y_+.02, np.full(160, 1.10)], 1), .036)], 'gleather', C_, 8); a = np.linspace(D(40), D(320), 40); tubes('ChokerMoon', [([(.075*cos(b), -.43, 1.03+.075*sin(b)) for b in a], .004+.020*np.sin(np.linspace(0, pi, 40)))], 'silver', C_, 10)
    for sag, r in ((.42, .026), (.66, .034)): t = np.linspace(0, 1, 70)[:, None]; chain(npa([-.34, -.55, .92])+npa([.68, 0, 0])*t+npa([0, 0, -sag])*4*t*(1-t)+npa([0, -.05, 0])*np.sin(t*pi), r, 'silver', C_)
    # ---- belt and hip chains
    belt(C_, -.90, .97, .52, .10, 'gleather', buckle=.15, studs=2); t = np.linspace(0, 1, 70)[:, None]
    for sag, r in ((.36, .040), (.58, .030)): chain(npa([-.86, -.60, .06])+npa([.80, -.02, 0])*t+npa([0, 0, -sag])*4*t*(1-t)+npa([0, -.14, 0])*np.sin(t*pi), r, 'silver', T_)
    # ---- cargo pants with bellows pockets, straps and pink stitching, gathered over the boots
    def leg(L, r0, r1, sd_, cut=0):
        def f(p):
            z = p[..., 2]; t = np.clip(-z/L, 0, 1); w = r0+(r1-r0)*t; r_ = (np.abs(p[..., 0])**5+np.abs(p[..., 1])**5)**.2; d = np.maximum(r_-w, np.maximum(z-.28, -L-(0 if cut else .16)-z)); d = np.maximum(d, -np.maximum(r_-w+.14, z+L-.30)) if cut else d; return d+folds(p, .036, sd_, 2.1, .7*(-1)**sd_)*(.5+.7*np.exp(-((t-(.05 if cut else .95))/.3)**2)+(.8*np.exp(-((t-.9)/.2)**2) if cut else 0))
        return f
    for i, s in enumerate((-1, 1)):
        th, sh, f = P.th[i], P.sh[i], P.ft[i]
        for o in (th, sh, f):
            for c in o.children: c.hide_render = True
        sculpt('CargoT', leg(1.0, .425, .455, 71+i), (-.9, -.9, -1.3), (.9, .9, .42), .0155, 'gcargo', th); sculpt('CargoS', leg(1.02, .45, .63, 75+i, 1), (-.95, -.95, -1.15), (.95, .95, .42), .0155, 'gcargo', sh)
        e = empty('Pocket', (s*.475, -.04, -.60), (0, s*-3, 0), th); sculpt('PocketB', lambda p: box(p, (0, 0, -.03), (.115, .36, .30), .07)+folds(p, .016, 90, 3, .2), (-.3, -.5, -.5), (.3, .5, .4), .012, 'gcargo', e); sculpt('Flap', lambda p: box(p, (s*.03, 0, .235), (.115, .385, .095), .035), (-.3, -.5, .05), (.3, .5, .4), .011, 'gcargo', e); rivets([(s*.150, y, .20) for y in (-.22, .22)], [(s, 0, 0)]*2, .036, 'silver', e); rbox('Strap', (.012, .035, .34), 'gblack', e, (s*.135, 0, -.06), .008)
        for x0 in (-s*.10, -s*.055): zs = np.linspace(-.12, -.98, 50); stitch(np.stack([np.full(50, x0), -(.452+.030*-zs), zs], 1), 'gthread', th, .055, .0085)
        zs = np.linspace(.0, -.96, 50); stitch(np.stack([np.full(50, -s*.08), -(.478+.180*np.clip(-zs/1.02, 0, 1)), zs], 1), 'gthread', sh, .055, .0085)
        e2 = empty('Knee', (s*.10, -.500, -.80), (-2, 0, s*0), th); sculpt('KneePatch', lambda p: box(p, (0, 0, 0), (.27, .035, .20), .03)+folds(p, .010, 91, 3, .2), (-.35, -.1, -.3), (.35, .1, .3), .011, 'gjacket', e2); x_, z_ = rrect(np.linspace(0, 1, 160), .235, .165, 8.); stitch(np.stack([x_, np.full(160, -.040), z_], 1), 'gblack', e2, .05, .0075)
        for zz in (-.30,): belt(sh, zz, .535, .535, .050, 'gblack', buckle=.09, studs=0)
        # moon boots
        sculpt('Shaft', lambda p: box(p, (0, 0, -.70), (.47, .47, .50), .14)+folds(p, .020, 50, 2.6, .2), (-.6, -.6, -1.25), (.6, .6, .0), .015, 'gleather', sh); sculpt('BootL', bootf, (-.6, -1.0, -.45), (.6, .6, .5), .0125, 'gleather', f); CR = []
        for r_, n_ in ((.11, 8), (.07, 16), (.04, 30)):
            for _ in range(n_*40):
                a = g.uniform(0, 2*pi); k_ = 1/((abs(cos(a))/.60)**4+(abs(sin(a))/.80)**4)**.25; x, y, z = cos(a)*k_, sin(a)*k_-.21, g.uniform(-.62, -.36)
                if all((x-b[0])**2+(y-b[1])**2+(z-b[2])**2 > ((r_+b[3])*1.12)**2 for b in CR): CR.append((x, y, z, r_)); n_ -= 1
                if not n_: break
        def sole(p, CR=CR):
            d = box(p, (0, -.21, -.49), (.59, .79, .215), .10)+fnoise(p, 3, 4, 3)*.03
            for x, y, z, r_ in CR: D_ = np.sqrt((p[..., 0]-x)**2+(p[..., 1]-y)**2+(p[..., 2]-z)**2); d = d-.15*r_*np.exp(-((D_-r_)/(.26*r_))**2); d = sd(d, D_-r_*.8, .025)
            return d
        sculpt('MoonSole', sole, (-.78, -1.2, -.80), (.78, .78, -.2), .0125, 'moon', f); [chain([(-.24, -.50-.07*(3-j), .02+.10*j), (0, -.56-.07*(3-j), .035+.10*j), (.24, -.50-.07*(3-j), .02+.10*j)], .032, 'silver', f) for j in range(4)]
    # ---- hands: rings, pink nails
    for i, h in enumerate(P.ha):
        if pose.get('hand', ('palm', 'palm'))[i] != 'palm': continue
        m_ = empty('Mir', parent=h); m_.scale = (1.05-2.10*i, 1.05, 1.05)
        for j, (x, sp1, l1) in enumerate(((-.29, -.16, .40), (-.10, -.05, .50), (.10, .05, .48), (.28, .16, .38))):
            b = npa([x+sp1*1.0, -.12, -.18-l1]); a = npa([x+sp1*.42, -.04, -.18-l1*.36]); sculpt('Nail', lambda p: ell(p, tuple(b+npa([0, .040, -.030])), (.052, .050, .100)), b-.18, b+.16, .008, 'gnail', m_)
            if j in (1, 2+i): ring(tuple(a), .104, .020, 'silver', m_, tuple(b-a))
    return P
