"""NO ADULTS: a treehouse town at blue hour. Two kids talk over a red string tin-can phone, a cat in a colander guards the door."""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1]); q_ = os.environ.get
for f_ in ('kit.py', 'folk.py', 'gothkit.py', 'getaway_station.py', 'flora.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
T_ = (R_/'town.py').read_text(encoding='utf8').split('\n'); exec('\n'.join(T_[23:28]+T_[102:110])); exec('\n'.join(T_[111:115]))
FL = lambda n, d: float(q_(n, d)); PS = FL('PS', .06); TS = FL('TS', PS*1.5); DN = FL('DN', .35); g = np.random.default_rng(5)
# ---------------------------------------------------------------- materials
def wood(name, a, b, r=.68, paint=None, worn=.5):
    """board wood: grain runs along each board through the 'gr' attribute, every board has its own tone"""
    k = pbr(name, a, r, 0, .3); at = k.n('Attribute'); at.attribute_name = 'gr'; mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (.55, 9, 9); k.l(at.outputs['Vector'], mp.inputs[0]); mp2 = k.n('Mapping'); mp2.inputs['Scale'].default_value = (2.2, 60, 60); k.l(at.outputs['Vector'], mp2.inputs[0])
    n1 = k.noise(1, 7, mp.outputs[0], .66); n2 = k.noise(1, 4, mp2.outputs[0], .7); ge = k.n('NewGeometry'); c = k.mix(ge.outputs['Random Per Island'], a, b); c = k.mix(k.math('MULTIPLY', k.ramp(n1, .42, .66), .72), c, tuple(x*.38 for x in a)); c = k.mix(k.math('MULTIPLY', k.ramp(n2, .5, .72), .4), c, tuple(x*.45 for x in b)); wr = k.noise(3.2, 9, rough=.74)
    if paint: m_ = k.ramp(k.math('ADD', wr, k.math('MULTIPLY', n1, .5)), .62+.2*worn, .54+.2*worn); c = k.mix(m_, c, k.mix(ge.outputs['Random Per Island'], paint, tuple(x*.62 for x in paint)))
    c = k.mix(k.math('MULTIPLY', cavity(k, .22), .8), c, tuple(x*.14 for x in a)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(n2, .35, .012, k.bump(n1, .55, .03)), k.b.inputs['Normal']); return k
wood('wd', (.36, .20, .10), (.24, .13, .065)); wood('wdl', (.55, .36, .19), (.40, .24, .12)); wood('wdg', (.30, .26, .22), (.20, .17, .145)); wood('wdr', (.40, .22, .12), (.3, .17, .09), paint=(.52, .075, .05)); wood('wdb', (.40, .24, .14), (.3, .18, .10), paint=(.075, .26, .33)); wood('wdy', (.42, .26, .14), (.3, .18, .10), paint=(.82, .50, .10)); wood('wdc', (.46, .30, .17), (.34, .21, .12), paint=(.86, .80, .66)); wood('sgn', (.30, .16, .075), (.24, .125, .06)); wood('sh1', (.13, .28, .33), (.06, .15, .20)); wood('sh2', (.58, .12, .06), (.36, .06, .04))
k = pbr('bark', (.18, .115, .075), .86, 0, .25); s_ = k.n('SeparateXYZ'); k.l(k.coord(), s_.inputs[0]); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (3.4, 3.4, .55); k.l(k.coord(), mp.inputs[0]); n1 = k.noise(1, 10, mp.outputs[0], .68); n2 = k.noise(9, 9, rough=.75); vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = 1.6; k.l(mp.outputs[0], vo.inputs['Vector']); cr = k.ramp(vo.outputs['Distance'], 0, .10); ms = k.noise(.55, 9, rough=.7)
c = k.mix(k.ramp(n1, .3, .7), (.30, .195, .125), (.115, .070, .045)); c = k.mix(k.math('MULTIPLY', k.math('SUBTRACT', 1, cr), .7), c, (.035, .020, .014)); ge = k.n('NewGeometry'); up = k.n('SeparateXYZ'); k.l(ge.outputs['Normal'], up.inputs[0]); mo = k.ramp(k.math('ADD', k.math('ADD', k.math('MULTIPLY', up.outputs[2], .35), ms), k.math('MULTIPLY', n2, .3)), .72, .86); c = k.mix(k.math('MULTIPLY', mo, .9), c, k.mix(n2, (.09, .15, .03), (.26, .32, .07))); c = k.mix(k.math('MULTIPLY', cavity(k, .5), .75), c, (.018, .012, .010)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(n2, .6, .05, k.bump(cr, .8, .10, k.bump(n1, .8, .22))), k.b.inputs['Normal'])
for i, (a, b) in enumerate((((.90, .36, .035), (.70, .17, .02)), ((.96, .58, .07), (.84, .36, .03)), ((.62, .10, .025), (.40, .045, .02)))): leaf_mat('lf%d' % i, a, b, .5)
leaf_mat('lfb', (.10, .115, .20), (.055, .075, .15), .3); leaf_mat('lfc', (.20, .13, .16), (.11, .09, .15), .3); leaf_mat('gr1', (.10, .16, .035), (.23, .24, .05), .35); leaf_mat('fern', (.06, .16, .05), (.14, .26, .07), .4)
emit('bulb', (1., .62, .22), 9.); emit('fly', (.95, 1., .35), 14.); emit('glow', (1., .58, .20), 3.2); emit('farw', (1., .50, .15), 1.5); pbr('blk', (.012, .012, .014), .5); pbr('bulbc', (.02, .02, .02), .4, .6); metal('tin', (.62, .63, .65), scale=2., r=.24, wear=.5); metal('iron', (.10, .10, .11), scale=1.6, r=.42, rust=(.22, .075, .025)); metal('brass', (.78, .50, .16), scale=1.8, r=.24); metal('redm', (.60, .05, .035), scale=1.2, r=.35, wear=.4); cloth('rope', (.50, .36, .20), (.30, .20, .10), 40, .9); cloth('red', (.70, .010, .014), (.40, .004, .008), 90, .6)
cloth('tarp', (.80, .72, .56), (.6, .5, .36), 60); cloth('qa', (.74, .42, .07), None, 70); cloth('qb', (.10, .28, .36), None, 70); cloth('qc', (.62, .10, .07), None, 70); pbr('tyre', (.022, .022, .024), .72, 0, .35); pbr('capr', (.66, .05, .03), .32, 0, .5, coat=.5); pbr('capw', (.84, .78, .66), .6, sub=.2); pbr('pump', (.86, .28, .025), .42, 0, .45, coat=.25); pbr('stem', (.16, .20, .06), .8)
# ---------------------------------------------------------------- boards and ropes
_S = npa([(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], 'f4'); _T = []
def _cb():
    idx = {(tuple(s), a): i*3+a for i, s in enumerate(_S.astype(int).tolist()) for a in range(3)}; F_ = []
    for a in range(3):
        for sg in (-1, 1): b, c = (a+1) % 3, (a+2) % 3; q4 = []; [q4.append(idx[(tuple(sg if j == a else (u if j == b else w) for j in range(3)), a)]) for u, w in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; F_.append(q4 if sg > 0 else q4[::-1])
        for u in (-1, 1):
            for w in (-1, 1): b, c = (a+1) % 3, (a+2) % 3; P0 = tuple(-1 if j == a else (u if j == b else w) for j in range(3)); P1 = tuple(1 if j == a else (u if j == b else w) for j in range(3)); q4 = [idx[(P0, b)], idx[(P1, b)], idx[(P1, c)], idx[(P0, c)]]; F_.append(q4 if u*w < 0 else q4[::-1])
    return npa([t for q4 in F_ for t in ((q4[0], q4[1], q4[2]), (q4[0], q4[2], q4[3]))]+[((i*3, i*3+1, i*3+2) if np.prod(_S[i]) > 0 else (i*3, i*3+2, i*3+1)) for i in range(8)], 'i4')
_F = _cb()
def boards(name, B, mat, parent=None, ch=.018, jit=.012):
    """many chamfered boards in one mesh. each: (centre, half sizes, euler degrees or 3x3, grain axis)"""
    vs, gr, fs = [], [], []
    for i, b_ in enumerate(B):
        c, h, r_, ax = (list(b_)+[None, None])[:4]; h = npa(h, 'f4'); ax = int(np.argmax(h)) if ax is None else ax; R3 = np.eye(3) if r_ is None else (npa(r_) if np.ndim(r_) == 2 else npa(Euler([D(a) for a in r_]).to_matrix())); cc = min(ch, h.min()*.45); v = np.repeat(_S*h, 3, 0); m_ = np.tile(1-np.eye(3), (8, 1)); v = v-np.repeat(_S, 3, 0)*m_*cc; j_ = npa(Euler(g.normal(0, jit, 3)).to_matrix()); w = v@(R3@j_).T+npa(c)
        vs.append(w); gr.append(v[:, [ax, (ax+1) % 3, (ax+2) % 3]]+g.uniform(-60, 60, 3)); fs.append(_F+24*i)
    o = mesh(name, np.vstack(vs), np.vstack(fs), mat, parent, False); a = o.data.attributes.new('gr', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', np.vstack(gr).astype('f4').ravel()); return o
def along(p0, p1, w, t, side=(0, 1, 0)):
    p0, p1 = npa(p0, 'f8'), npa(p1, 'f8'); d = p1-p0; L = np.linalg.norm(d); d = d/L; s = npa(side, 'f8'); s = s-d*(s@d); s /= np.linalg.norm(s); return ((p0+p1)/2, (L/2, w, t), np.column_stack([d, s, np.cross(d, s)]), 0)
RP = []
def rope(C, r=.045, n=None):
    C = np.asarray(C, 'f8'); L = np.linalg.norm(np.diff(C, axis=0), axis=1).sum(); n = n or max(8, int(L/(r*1.6))); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; t = np.linspace(0, L, n); Q = np.stack([np.interp(t, s, C[:, i]) for i in range(3)], 1); T, A_, B_ = frames(Q); ph = t/(r*9)*2*pi
    for i in range(3): a = ph+2*pi*i/3; RP.append((Q+(A_*np.cos(a)[:, None]+B_*np.sin(a)[:, None])*r*.55, r*.62))
def sag(a, b, s, n=40): a, b = npa(a, 'f8'), npa(b, 'f8'); t = np.linspace(0, 1, n)[:, None]; return a*(1-t)+b*t-npa([0, 0, 1])*4*s*t*(1-t)
BL = []; BW = []
def lights(a, b, s, n):
    C = sag(a, b, s, n*6); BW.append((C, .014))
    for i in range(n): p = C[int((i+.5)*6)]; BL.append(p-npa([0, 0, .13])); BW.append(([p, p-npa([0, 0, .07])], .030))
# ---------------------------------------------------------------- the tree
TR = [((0, 0, -1.2), 3.0), ((-.15, 0, 2.2), 2.05), ((.25, .15, 7), 1.75), ((-.25, .25, 12), 1.5), ((.25, .3, 17), 1.15), ((-.1, .4, 22), .75), ((.4, .4, 26), .4)]
BR = [[((0, .3, 6.0), 1.0), ((-2.6, .6, 6.9), .62), ((-5.2, .3, 7.6), .48), ((-9, .8, 9.6), .32)], [((0, .3, 10.2), 1.0), ((2.6, .6, 11.0), .64), ((5.4, .3, 11.7), .48), ((9.2, .8, 13.6), .30)], [((0, .4, 13.6), .9), ((-3., .9, 15.6), .58), ((-6, .8, 18.6), .38), ((-8.5, .5, 21.2), .22)], [((.1, .4, 16.4), .8), ((3.0, .9, 18.2), .5), ((6., .8, 20.4), .34), ((8.5, .5, 22.6), .2)], [((0, .4, 19.5), .6), ((-2.4, .2, 22.0), .36), ((-4.5, 0, 24.5), .2)], [((0, .4, 20.5), .6), ((2.4, .2, 23.2), .34), ((4.2, 0, 25), .2)]]
RT = [[((cos(a)*1.4, sin(a)*1.4, 1.5), .75), ((cos(a)*2.9, sin(a)*2.9, .45), .52), ((cos(a+w)*l*.75, sin(a+w)*l*.75, .10), .34), ((cos(a+w*1.7)*l, sin(a+w*1.7)*l, -.25), .16)] for a, w, l in ((-2.75, .25, 6.6), (-2.2, -.3, 5.4), (-1.0, .32, 5.4), (-.35, -.25, 6.8), (.5, .2, 5), (2.6, -.2, 5), (-3.3, .1, 5))]
DX, DZ = -.05, 1.5
def treef(p):
    tw = p[..., 2]*.22; x, y = p[..., 0], p[..., 1]; q = np.stack([x*np.cos(tw)-y*np.sin(tw), x*np.sin(tw)+y*np.cos(tw), p[..., 2]*.16], -1); d = path(p, TR, .5)
    for b in BR: d = su(d, path(p, b, .35), .55)
    for r_ in RT: d = su(d, path(p, r_, .3), .45)
    a = fnoise(q, 1.5, 3, 2); b = fnoise(q*npa([1, 1, 1.6], 'f4'), 3.6, 8, 2); d = d-.30*(1-np.abs(a)*3.0)*np.clip(d+1.2, 0, 1)*.8-.10*(1-np.abs(b)*3.0)
    for c, r in (((-.9, -1.75, 9.4), .36), ((1.05, -1.5, 14.4), .28)): d = su(d, ell(p, c, (r*1.5, r, r*1.7)), .2); d = sd(d, ell(p, npa(c)-npa([0, .35, 0]), (r*.75, r*1.1, r*.95)), .12)
    dr = np.maximum(np.hypot(x-DX, np.maximum(p[..., 2]-DZ, 0))-.98, .10-p[..., 2]); dr = np.maximum(dr, y+.6); return sd(d, np.maximum(dr, -y-9), .08)
sculpt('Tree', treef, (-9.6, -7.2, -.6), (9.8, 6., 26.4), TS, 'bark')
# round door, half open, warm hollow behind it
yd = -2.15; boards('DoorIn', [((DX, -.62, 1.3), (1.1, .04, 1.4))], 'wdl'); point('HollowL', (DX, -1.35, 1.9), 95, (1., .55, .20), .25)
DE = empty('Door', (DX-.98, yd-.05, 0), (0, 0, -52)); db = []
for i in range(7):
    x = .14+.28*i; zt = DZ+math.sqrt(max(0, .96**2-(x-.98)**2)); db.append(((x, 0, (zt+.12)/2), (.133, .05, (zt-.12)/2)))
boards('DoorB', db, 'wdr', DE); boards('DoorC', [((.98, -.075, .65), (.86, .035, .09)), ((.98, -.075, 1.75), (.90, .035, .09)), ((.98, -.075, 1.2), (.95, .03, .07), (0, -32, 0))], 'wdl', DE); rivets([(x, -.12, z) for z in (.65, 1.75) for x in (.3, .75, 1.2, 1.65)], [(0, -1, 0)]*8, .035, 'iron', DE); ring((1.72, -.16, 1.2), .11, .024, 'brass', DE); tubes('Peep', [([(.98+.19*cos(a), -.07, 2.02+.19*sin(a)) for a in np.linspace(0, 2*pi, 30)], .035)], 'iron', DE, 8)
fr = [(DX+1.06*cos(a), yd-.02, DZ+1.06*sin(a)) for a in np.linspace(0, pi, 12)]; boards('Frame', [along(fr[i], fr[i+1], .16, .11) for i in range(11)]+[((DX+s*1.06, yd-.02, .75), (.11, .16, .78), None, 2) for s in (-1, 1)]+[((DX, yd-.35, .07), (1.35, .42, .07))], 'wdl', None, .03)
# ---------------------------------------------------------------- huts
def wall(W, H, holes, sw=.27, o_=lambda u, z: (u, 0, z), flip=False, gable=0.):
    """vertical boards over width W, leaving holes (u0, u1, z0, z1)"""
    out = []; n = int(round(W/sw)); s = W/n
    for i in range(n):
        u = -W/2+s*(i+.5); top = H+(gable*(1-abs(u)/(W/2)) if gable else 0); cuts = sorted([(z0, z1) for u0, u1, z0, z1 in holes if u0-.02 < u < u1+.02]); z = 0
        for z0, z1 in cuts+[(top, top)]:
            if z0-z > .05: a = z+g.uniform(-.02, .02); out.append((u, a, z0+g.uniform(-.02, .03), s/2-.012))
            z = z1
    return out
def winframe(hs, y, E, mat='wdc', cur='qc'):
    B = []; GL = []
    for u0, u1, z0, z1 in hs:
        B += [((( u0+u1)/2, y-.04, z0-.03), ((u1-u0)/2+.16, .09, .055)), (((u0+u1)/2, y-.03, z1+.03), ((u1-u0)/2+.13, .06, .06)), ((u0-.03, y-.03, (z0+z1)/2), (.055, .06, (z1-z0)/2)), ((u1+.03, y-.03, (z0+z1)/2), (.055, .06, (z1-z0)/2)), (((u0+u1)/2, y, (z0+z1)/2), (.022, .025, (z1-z0)/2)), (((u0+u1)/2, y, (z0+z1)/2), ((u1-u0)/2, .025, .022))]
        for s, c in ((-1, u0), (1, u1)): w_ = (u1-u0)*.34; drape('Cur', lambda a, b, s=s, c=c, w_=w_: (c-s*w_*a*(1-.45*sin(b*pi)), y+.13+.035*sin(a*26), z1-(z1-z0)*b), 26, 12, cur, E, .008)
    boards('WinF', B, mat, E, .014, .004)
def hut(E, W, Dp, H, wm, rm, front, side, sgs, gab=False, cur='qc', RH=1.5, lum=FL('LUM', 210)):
    y = -Dp/2; F = wall(W, H, front, gable=RH if gab else 0); boards('WF', [((u, y, (a+b)/2), (w, .045, (b-a)/2), None, 2) for u, a, b, w in F], wm, E); boards('WB', [((0, -y, H/2), (W/2, .04, H/2))], 'wdl', E)
    for s in (-1, 1): boards('WS', [((s*W/2, u, (a+b)/2), (.045, w, (b-a)/2), None, 2) for u, a, b, w in wall(Dp, H, side if s == sgs else [], gable=0 if gab else RH)], wm, E)
    boards('Post', [((s*(W/2+.02), t*(Dp/2+.02), H/2), (.10, .10, H/2+.04), None, 2) for s in (-1, 1) for t in (-1, 1)]+[((0, y-.05, H-(.0 if gab else .16)), (W/2+.12, .07, .09)), ((0, y-.05, .06), (W/2+.12, .07, .08))], 'wd', E, .025); winframe([h for h in front if h[2] > .3], y, E, cur=cur)
    # shingled roof
    ov = .42; half, long_ = (W/2, Dp) if gab else (Dp/2, W); an = math.atan2(RH, half); sl = math.hypot(RH, half)+ov/cos(an)*.9; rows = int(sl/.27); B = []
    for sg in (-1, 1):
        for r_ in range(rows+1):
            t = r_/rows*sl; dist = t*cos(an); z = H+RH-t*sin(an)+.07; n = int((long_+2*ov)/.30)
            for i in range(n+1):
                l = -(long_/2+ov)+(i+.5*(r_ % 2))*.30+g.uniform(-.02, .02)
                if abs(l) > long_/2+ov: continue
                hs = (.142, .20+g.uniform(-.02, .03), .022)
                if gab: B.append(((sg*dist, l, z), (hs[1], hs[0], hs[2]), (0, sg*(an*57.3-5)+g.normal()*1.6, g.normal()*1.6), 0))
                else: B.append(((l, sg*dist, z), hs, (-sg*(an*57.3-5)+g.normal()*1.6, 0, g.normal()*1.6), 1))
    boards('Roof', B, rm, E, .010, .02); R0 = long_/2+ov
    boards('Ridge', [((0, 0, H+RH+.13), (.10, R0+.06, .06) if gab else (R0+.06, .10, .06))]+[along((sg*0, ye, H+RH+.02), (sg*sl*cos(an), ye, H+RH-sl*sin(an)+.02), .05, .11, (0, 1, 0)) if gab else along((xe, 0, H+RH+.02), (xe, sg*sl*cos(an), H+RH-sl*sin(an)+.02), .05, .11, (1, 0, 0)) for sg in (-1, 1) for ye in ((-R0, R0) if gab else (0,)) for xe in ((0,) if gab else (-R0, R0))], 'wdc', E, .02, .002)
    e_ = E.matrix_world@V((0, .1, H*.72)); point('HutL', tuple(e_), lum, (1., .56, .20), .22)
    it = [((x, -y-.25, z), (.07, .10, h)) for z in (.95, 1.75) for x, h in zip(np.arange(-W/2+.3, W/2-.2, .17), g.uniform(.14, .24, 40))]; boards('Books', [((c[0], c[1], c[2]+h[2]), h, (0, g.normal()*4, 0), 2) for c, h in it], 'wdb', E); boards('Shelf', [((0, -y-.25, z-.03), (W/2-.1, .16, .025)) for z in (.95, 1.75)], 'wdl', E)
def deck(E, x0, x1, y0, y1, posts, mat='wdg', rail=True, gap=None):
    n = int((x1-x0)/.30); s = (x1-x0)/n; boards('Dk', [((x0+s*(i+.5), (y0+y1)/2+g.uniform(-.05, .05), -.05), (s/2-.014, (y1-y0)/2, .05), None, 1) for i in range(n)], mat, E, .016, .008); boards('Dj', [(((x0+x1)/2, y, -.20), ((x1-x0)/2+.12, .08, .11)) for y in np.linspace(y0+.15, y1-.15, 4)]+[((x, (y0+y1)/2, -.40), (.10, (y1-y0)/2+.1, .10)) for x in (x0+.5, x1-.5)], 'wd', E, .02)
    if rail:
        pt = [(x, y0+.08) for x in np.linspace(x0+.08, x1-.08, posts)]+[(x, y) for x in (x0+.08, x1-.08) for y in np.linspace(y0+.08, y1, 4)[1:]]; tubes('RP', [([(x+g.normal()*.02, y, -.3), (x+g.normal()*.03, y, .4), (x+g.normal()*.03, y, 1.06+g.uniform(0, .12))], (.062, .054, .046)) for x, y in pt], 'bark', E, 9); MW = E.matrix_world
        L_ = [pt[i:i+2] for i in range(posts-1)]+[[pt[0]]+[pt[posts]], pt[posts:posts+2], pt[posts+1:posts+3], [pt[posts-1], pt[posts+3]], pt[posts+3:posts+5], pt[posts+4:posts+6]]
        for a, b in L_:
            if gap and gap[0] < (a[0]+b[0])/2 < gap[1] and a[1] == b[1]: continue
            for z, r_ in ((.98, .036), (.58, .028)): rope([tuple(MW@V(tuple(p))) for p in sag((*a, z), (*b, z), .07, 14)], r_)
def braces(E, x0, x1, yb, L): boards('Br', [along((x, y, -.45), (tx, .3, -L), .10, .09) for x, tx in ((x0, x0*.12+x1*.0), (x1, x1*.12)) for y in (-1.4, .8)], 'wd', E, .02)
A_ = empty('HutA', (-4.75, -.9, 7.75), (0, 0, 9)); B_ = empty('HutB', (4.75, -.8, 12.05), (0, 0, -10)); C_ = empty('HutC', (-.6, -.7, 17.3), (0, 0, 4)); bpy.context.view_layer.update()
def sub(E, x, y): e = empty('Sub', (x, y, 0), (0, 0, 0), E); bpy.context.view_layer.update(); return e
hut(sub(A_, -.55, .35), 3.3, 2.3, 2.35, 'wdb', 'sh2', [(-1.15, -.05, 1.0, 1.95), (.45, 1.25, .08, 2.05)], [(-.6, .5, .95, 1.9)], 1, cur='qc'); deck(A_, -2.6, 2.7, -2.35, 1.6, 7)
hut(sub(B_, .55, .35), 3.2, 2.3, 2.3, 'wdy', 'sh1', [(.05, 1.15, 1.0, 1.95), (-1.25, -.45, .08, 2.05)], [(-.6, .5, .95, 1.9)], -1, gab=True, cur='qb', RH=1.75); deck(B_, -2.7, 2.6, -2.35, 1.6, 7)
deck(C_, -2.4, 2.4, -2.1, 1.7, 7)
boards('Str', [along(p, q_2, .11, .10) for p, q_2 in (((-6.9, -2.6, 7.3), (-1.3, -.9, 4.7)), ((-2.6, -2.7, 7.3), (-.9, -1.4, 5.2)), ((6.9, -2.6, 11.6), (1.4, -.6, 9.0)), ((2.6, -2.6, 11.6), (.9, -1.2, 9.6)), ((-2.7, -2.3, 16.9), (-.7, -.8, 14.6)), ((1.6, -2.2, 16.9), (.6, -.8, 14.8)))], 'wd', None, .025)
LN0, LN1 = npa(A_.matrix_world@V((-2.55, -2.3, 2.2))), npa([-9.4, -2.6, 9.7]); rope(sag(LN0, LN1, .22), .024)
def pot(E, x, y, s=1.): v, f = lathe([(0, 0), (0, .16), (.30, .22), (.31, .25), (.38, .25), (.38, .20), (.33, .19), (.33, 0)], 30); o = mesh('Pot', v, f, 'potm', E); o.location = (x, y, 0); o.scale = (s,)*3; bpy.context.view_layer.update(); W0 = npa(o.matrix_world); X = []; [X.append(np.column_stack([W0[:3, :3]@rot('Z', i*47)@rot('X', 15+50*(i % 5)/5.)*.42*(.7+.1*(i % 4)), W0[:3, :3]@npa([.05*cos(i), .05*sin(i), .34])+W0[:3, 3]])) for i in range(26)]; stamp('PotL', *LEAF, npa(X), 'fern'); v, f = petalmesh(8, .11, .035, .5); stamp('PotF', v, f, npa([np.column_stack([W0[:3, :3]@rot('Z', i*47)@rot('X', 30), W0[:3, :3]@npa([.20*cos(i*2.1), .20*sin(i*2.1), .62+.05*(i % 3)])+W0[:3, 3]]) for i in range(9)]), 'lf%d' % (i_ % 3))
pbr('potm', (.50, .17, .07), .75); i_ = 0
for E, L_ in ((A_, ((-2.2, -1.6, .8), (-.3, -1.75, 1.), (2.35, -2.0, .7))), (B_, ((-2.35, -2.0, .75), (.35, -1.75, 1.), (2.3, -1.3, .9))), (C_, ((-2.0, -1.8, .9), (-1.6, -1.75, .7)))):
    for x, y, s in L_: pot(E, x, y, s); i_ += 1
boards('Crt', [c for x, y, s, r_ in ((1.25, -.9, .30, 10), (1.3, -.85, .27, -20)) for c in (((x, y, (.30 if r_ > 0 else .88)), (s, s*.9, s*.9), (0, 0, r_)),)], 'wdl', C_, .02); boards('CrS', [((1.25, -1.2, .30+.2*i), (.32, .02, .07), (0, 0, 10)) for i in (-1, 0, 1)], 'wdr', C_, .01)
# patched tarp over the lookout
pts = [(-2.3, -2., 3.35), (2.3, -2., 3.65), (2.3, 1.6, 4.2), (-2.3, 1.6, 4.0)]
def tf(u, v): a = (npa(pts[0])*(1-u)+npa(pts[1])*u)*(1-v)+(npa(pts[3])*(1-u)+npa(pts[2])*u)*v; e = max(0, .10-v)/.10; return tuple(a+npa([0, -.10*e, -.42*sin(pi*u)*sin(pi*v)-.40*e*(1-.0)+.035*sin(u*60)*e+.05*sin(u*17+v*9)]))
drape('Tarp', tf, 120, 50, 'tarp', C_, .02)
for u0, v0, w, h, mt in ((.10, .02, .20, .20, 'qa'), (.42, .0, .16, .16, 'qb'), (.66, .03, .22, .24, 'qc'), (.28, .3, .2, .3, 'qc'), (.6, .4, .2, .3, 'qa')): drape('Patch', lambda u, v, u0=u0, v0=v0, w=w, h=h: tuple(npa(tf(u0+w*u, v0+h*v))+npa([0, -.022, -.005])), 24, 24, mt, C_, .012)
tubes('Pole', [([(x, y, -.2), (x+.03, y, z*.5), (x, y, z+.12)], (.07, .06, .05)) for x, y, z in pts], 'bark', C_, 9); tubes('Mast', [([(1.9, 1.5, 0), (1.95, 1.5, 6.2)], (.06, .03))], 'wdl', C_, 9)
drape('Flag', lambda u, v: (1.95+2.1*u, 1.5+.22*sin(u*7)*u, 6.1-1.25*v*(1-.0*u)-.22*u+.06*sin(u*9+v)), 60, 24, 'qc', C_, .012); fl_ = lambda x, z: (x, 1.5+.22*sin((x-1.95)/2.1*7)*(x-1.95)/2.1-.03, z)
plate = lambda P_, n, mt: mesh(n, [fl_(1.95+1.05+a, 5.38+b) for a, b in P_], [tuple(range(len(P_)))], mt, C_, False)
plate([(.34*cos(t)*(1 if sin(t) > -.35 else .72), .30*sin(t)+.04) for t in np.linspace(0, 2*pi, 40, endpoint=False)], 'Skl', 'capw'); [plate([(s*.13+.075*cos(t), .02+.085*sin(t)) for t in np.linspace(0, 2*pi, 20, endpoint=False)], 'SkE', 'blk').__setattr__('location', (0, -.01, 0)) for s in (-1, 1)]; [plate([(x-.025, -.30), (x+.025, -.30), (x+.025, -.18), (x-.025, -.18)], 'SkT', 'blk').__setattr__('location', (0, -.01, 0)) for x in (-.10, 0, .10)]
# ---------------------------------------------------------------- spiral steps, rope ladder, swing, bucket
st = []
SA = lambda i: (-2.72+i*.178, 7.95+.335*i)
for i in range(13): a, z = SA(i); st.append(((cos(a)*2.15, sin(a)*2.15, z), (.82, .25, .055), (0, 0, a*57.3)))
boards('Steps', st, 'wdg', None, .02); rope([(cos(SA(i)[0])*2.9, sin(SA(i)[0])*2.9, SA(i)[1]+1.0) for i in range(13)], .034); tubes('StP', [([(cos(a)*2.9, sin(a)*2.9, z-.05), (cos(a)*2.9, sin(a)*2.9, z+1.1)], .042) for a, z in map(SA, range(13))], 'bark', None, 8); boards('StB', [along((cos(a)*2.7, sin(a)*2.7, z-.06), (cos(a)*1.5, sin(a)*1.5, z-.62), .05, .05) for a, z in map(SA, range(13))], 'wd', None, .012)
LX = -7.45; lz = np.linspace(0, 7.6, 30); lx = lambda z, s: (LX+s*.34+.05*sin(z*1.1), -2.75-.10*sin(z*.7), z); [rope([lx(z, s) for z in lz], .042) for s in (-1, 1)]; boards('Rung', [along(npa(lx(z, -1))-npa([.10, 0, 0]), npa(lx(z, 1))+npa([.10, 0, 0]), .06, .035) for z in np.arange(.5, 7.5, .52)], 'wdl', None, .012)
SX, SY, SZ = FL('SX', 6.15), -3.0, FL('SZ', 2.3); sw_ = npa([.55, -.1, 0]); [rope([(SX-.9+s*.72, SY+.25, 11.5), (SX+s*.72, SY, SZ+.05)], .045) for s in (-1, 1)]; boards('Seat', [((SX, SY, SZ), (.95, .32, .055))], 'wdr', None, .02)
BX = 2.55; rope([(BX, -3.3, 11.55), (BX, -3.35, 7.45)], .032); v, f = lathe([(.0, .24), (.02, .25), (.52, .34), (.55, .36), (.52, .32), (.06, .23), (.05, 0)], 40); o = mesh('Bkt', v, f, 'tin'); o.location = (BX, -3.35, 6.6); tubes('BkH', [([(BX+.35*cos(a), -3.35, 7.12+.36*sin(a)) for a in np.linspace(0, pi, 20)], .016)], 'iron', None, 7); v, f = petalmesh(9, .42, .10, .4); stamp('BkF', v, f, npa([np.column_stack([rot('Z', i*40)@rot('X', 20*(i % 3-1))*.8, (BX+.16*cos(i*2.4), -3.35+.14*sin(i*2.4), 7.22+.06*(i % 3))]) for i in range(8)]), 'lf1')
# ---------------------------------------------------------------- the sign
SG = empty('Sign', (0, -3.55, FL('SGZ', 4.95)), (3, 0, -1.6)); boards('SgB', [((g.uniform(-.12, .12), 0, .78), (4.55, .07, .40), (0, .5, 0)), ((g.uniform(-.1, .1), -.01, .0), (4.75, .07, .38), (0, -.4, 0)), ((.06, 0, -.77), (4.5, .07, .37), (0, .3, 0))], 'sgn', SG, .035, .003); boards('SgC', [((x, .12, 0), (.14, .06, 1.25), None, 2) for x in (-3.6, 0, 3.6)], 'wd', SG, .02); rivets([(x+dx, -.08, z) for x in (-3.6, 0, 3.6) for dx in (-.07, .07) for z in (-.8, .0, .8)], [(0, -1, 0)]*18, .042, 'iron', SG)
k = pbr('pnt', (.90, .85, .72), .6, 0, .3); n1 = k.noise(5, 9, rough=.75); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (.8, 14, 14); k.l(k.co, mp.inputs[0]); n2 = k.noise(1, 6, mp.outputs[0], .7); wm_ = k.ramp(k.math('ADD', n1, k.math('MULTIPLY', n2, .6)), .98, 1.04); t_ = k.n('BsdfTransparent'); mx = k.n('MixShader'); k.l(wm_, mx.inputs[0]); k.l(k.b.outputs[0], mx.inputs[1]); k.l(t_.outputs[0], mx.inputs[2]); k.l(mx.outputs[0], k.out.inputs[0]); k.l(k.mix(n2, (.92, .87, .74), (.74, .68, .55)), k.b.inputs['Base Color'])
xs = {'N': .98, 'O': 1.0, 'A': 1.02, 'D': 1.0, 'U': .98, 'L': .78, 'T': .86, 'S': .92, ' ': .45}; W_ = 'NO ADULTS'; tot = sum(xs[c] for c in W_); x = -tot/2
for i, c_ in enumerate(W_):
    if c_ != ' ': text(c_, 2.05+.12*(i % 3), 'pnt', ((x+xs[c_]/2)*1.05, -.095, -.80+.07*((i*7) % 3-1)), (90, (-3, 2.4, -1.5, 3, -2)[i % 5], 0), 'impact.ttf', .004, 'CENTER', SG)
    x += xs[c_]
bpy.context.view_layer.update(); SM = SG.matrix_world; [rope([tuple(SM@V((x, .02, 1.12))), tuple(SM@V((x*1.0, .05, 2.0))), (tx, -3.1, tz)], .05) for x, tx, tz in ((-3.6, -3.9, 7.4), (3.6, 3.5, 11.6))]
S2 = empty('Sign2', (.05, -3.62, FL('SGZ', 4.95)-1.72), (3, 0, 2.2)); boards('Sg2', [((0, 0, 0), (2.75, .055, .30))], 'wdc', S2, .025, .002); text('password changes every night', .40, 'blk', (0, -.066, -.11), (90, 0, 0), 'segoeprb.ttf', .002, 'CENTER', S2); [rope([(x, -3.6, 4.1), (x, -3.62, 3.55)], .028) for x in (-2.3, 2.35)]
# ---------------------------------------------------------------- the kids
skinmat('s0', (.80, .54, .39)); skinmat('s1', (.42, .23, .14)); facemats((.10, .055, .03)); pbr('cheek', (.90, .34, .28), .6); pbr('lip', (.12, .02, .02), .5); hairmat('h0', (.030, .014, .010), (.22, .09, .04)); hairmat('h1', (.42, .13, .03), (.80, .36, .10)); hairmat('h2', (.55, .36, .12), (.9, .68, .30)); pbr('whitep', (.82, .78, .70), .9); cloth('jean', (.06, .11, .22), (.03, .05, .11), 60); cloth('cord', (.34, .19, .09), None, 50); pbr('boot1', (.20, .09, .04), .45, 0, .4); pbr('boot2', (.62, .035, .03), .25, 0, .5, coat=.7); pbr('gum', (.80, .74, .62), .5); knit('kng', (.10, .32, .30)); knit('kno', (.80, .27, .05))
KS = FL('KS', .47); PSK = PS*.55/KS*.6
def kid(E, x, y, rz, top, pants, skin, boot, seed, **kw): G = empty('Kid', (x, y, 0), (0, 0, rz), E); G.scale = (KS,)*3; P = Person(G, dict(top=top, pants=pants, hand=skin, skin=skin, boot=boot, sole='gum', sleeve=top, fore=top), seed=seed, step=PSK, clamp=True, **kw); cute(P.HB, look=.0, o=kw and .055); [rim(.48, .48, -.80, .07, top, l) for l in P.lo]; rim(1.03, .53, -.92, .08, top, P.C); return G, P
def can(p, d, s, par):
    """tin can, open end towards d"""
    v, f = lathe([(0, 0), (0, .30), (.03, .33), (.10, .31), (.22, .325), (.30, .305), (.38, .325), (.46, .305), (.58, .33), (.62, .335), (.60, .29), (.05, .28)], 36); o = mesh('Can', v, f, 'tin', par); o.location = p; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = V(d).to_track_quat('Z', 'Y'); o.scale = (s,)*3; bpy.context.view_layer.update(); return npa(o.matrix_world.translation)
GA, PA = kid(A_, FL('KAX', 1.35), -1.78, FL('KAR', 24), 'kny', 'jean', 's0', 'boot2', 3, hip=(0, 0, 1.95), chest=(4, 0, 0), hands=((-1.15, -1.05, 2.75), (.42, -1.12, 3.98)), head=(-14, 0, 10), feet=((-.55, 0, .10), (.6, .25, .10))); beanie(PA.HB, 'knr'); gh = rnd(8)
mesh_join([shard((x, -.56, .30), (x*.3+gh.uniform(-.2, .2), -.14, -1), gh.uniform(.10, .20), .085, .035, 0, (0, -1, 0), g=(0, 0, 0)) for x in np.linspace(-.52, .52, 15)]+[shard((sx*.61, y, .30), (sx*.05, -.05, -1), gh.uniform(.5, .8), .09, .035, 0, (0, 1, 0), g=(0, 0, 0)) for sx in (-1, 1) for y in np.linspace(-.45, .5, 9)], 'h1', PA.HB); scarf(PA.C, 'kng', 4)
GB, PB = kid(B_, FL('KBX', -1.35), -1.78, FL('KBR', -24), 'kng', 'cord', 's1', 'boot1', 7, hip=(0, 0, 1.95), chest=(8, 0, 0), hands=((-1.02, -.35, 4.62), (.95, -1.0, 3.3)), head=(16, 0, 0), feet=((-.55, .15, .10), (.6, -.1, .10))); spiky(PB.HB, 'h0', seed=9, n=150)
c0 = can((.10, -1.36, 4.16), (0, 1, .1), .95, GA); c1 = can((-1.42, -.32, 4.66), (1, .1, .02), .95, GB); C0 = sag(c0, c1, .22, 300); C0[:, 2] += .012*np.sin(np.linspace(0, 200, 300)); tubes('RedStr', [(C0, .030)], 'red', None, 8)
GC, PC = kid(C_, FL('KCX', -.35), -1.35, FL('KCR', 62), 'kno', 'jean', 's0', 'boot1', 11, hip=(0, 0, 1.95), chest=(2, 0, 0), hands=((-1.2, -1.15, 2.7), (.30, -1.62, 4.86)), head=(-6, 0, 0), feet=((-.55, .1, .10), (.6, -.15, .10))); spiky(PC.HB, 'h2', seed=4, n=120); v, f = lathe([(0, .14), (.12, .17), (.16, .13), (.9, .15), (.92, .19), (1.7, .20), (1.74, .25), (2.35, .26), (2.38, .30), (2.55, .31), (2.5, .26), (1.9, .2)], 40); o = mesh('Tele', v, f, 'brass', GC); o.location = (.18, -.70, 4.72); o.rotation_euler = (D(83), 0, 0)
GS = empty('SwK', (SX, SY-.05, SZ-.62*KS*0-.30), (-9, 0, -24)); GS.scale = (KS,)*3; PSw = Person(GS, dict(top='knr', pants='cord', hand='s0', skin='s0', boot='boot1', sole='gum'), hip=(0, 0, 1.05), chest=(-6, 0, 0), hands=((-1.45, -.35, 3.4), (1.45, -.35, 3.4)), poles=((-1, .3, -.8), (1, .3, -.8)), feet=((-.55, -1.80, .75), (.55, -1.86, .30)), toes=((0, -.75, .65), (0, -.85, .5), (0, -.65, -.75), (0, -.5, -.85)), head=(-6, 0, 8), seed=15, step=PSK, clamp=True); cute(PSw.HB, look=.0, o=.075); [rim(.48, .48, -.80, .07, 'knr', l) for l in PSw.lo]
gh = rnd(21); mesh_join([shard((x, -.58, .52), (x*.4+gh.uniform(-.2, .2), -.10, -1), gh.uniform(.26, .44), .09, .04, 0, (0, -1, 0), g=(0, 0, 0)) for x in np.linspace(-.54, .54, 17)], 'h0', PSw.HB); sculpt('HSh', lambda p: np.maximum(box(p, (0, .05, .05), (.67, .64, .64), .26)-.012*np.abs(np.sin(p[..., 0]*30)), np.minimum(-(p[..., 1]+.42+0*p[..., 2]), .50-p[..., 2])*-1*0+np.minimum(p[..., 1]*0+(-.40-p[..., 1]), .44-p[..., 2])), (-.9, -.9, -.9), (.9, .9, .9), .025, 'h0', PSw.HB)
for sx in (-1, 1): sculpt('Pig', lambda p, sx=sx: path(p, [((sx*.62, .1, .25), .16), ((sx*.98, .15, .15), .25), ((sx*1.12, .2, -.25), .22), ((sx*1.08, .22, -.62), .05)], .1)-.02*np.abs(np.sin(p[..., 2]*3+p[..., 0]*22)), (-1.5, -.4, -.9), (1.5, .7, .7), .03, 'h0', PSw.HB); tubes('PgT', [([(sx*.72, .1+.17*cos(a), .23+.17*sin(a)) for a in np.linspace(0, 2*pi, 20)], .05)], 'kny', PSw.HB, 8)
# ---------------------------------------------------------------- the guard cat, wearing a colander
P7 = (R_/'popup.py').read_text(encoding='utf8').split('\n'); CT = empty('Cat', (FL('CTX', 2.55), FL('CTY', -5.3), .02), (0, 0, FL('CTR', -14))); CT.scale = (FL('CTS', .95),)*3; pbr('catb', (.55, .24, .06), .7, 0, .3); exec(next(l for l in P7 if l.startswith('def catf')).replace('((-.20, -.30, 1.0), .16), ((-.32, -.72, 1.02), .12), ((-.36, -1.0, 1.30), .13)', '((-.20, -.25, .8), .17), ((-.22, -.48, .35), .13), ((-.22, -.60, .10), .14)')); cb_ = sculpt('CatB', catf, (-.9, -1.25, -.1), (1.5, 1.2, 2.3), PS*.55, 'catb', CT); furmat('catfur', (.50, .20, .045), (.95, .52, .18), .5); bpy.context.view_layer.update(); fur([cb_], int(14000*(DN+.2)), .085, .0045, 'catfur', CT, droop=.45); emit('cate', (.55, 1., .30), .9); pbr('core', (1, 1, 1), .3)
for sx in (-1, 1): e = empty('CE', (sx*.17, -.735, 1.70), (0, 0, sx*14), CT); mesh('E', [(.112*cos(a), 0, min(.060, .110*sin(a))) for a in np.linspace(0, 2*pi, 40, endpoint=False)], [tuple(range(40))], 'cate', e, False); mesh('EP', [(.036*cos(a), -.008, min(.05, .080*sin(a))) for a in np.linspace(0, 2*pi, 40, endpoint=False)], [tuple(range(40))], 'blk', e, False)
tubes('Wh', [(spline([(sx*.10, -.74, 1.55+dz), (sx*.38, -.80, 1.56+dz*2.2), (sx*.62, -.70, 1.52+dz*4)], 10), .006) for sx in (-1, 1) for dz in (-.03, 0, .03)], 'whitep', CT, 5); mesh('Ns', [(-.045, -.752, 1.60), (.045, -.752, 1.60), (0, -.755, 1.55)], [(0, 1, 2)], 'blk', CT).location = (0, -.06, 0); tubes('CMt', [([(sx*.10*t, -.80+.02*t, 1.545-.05*sin(pi*t)) for t in np.linspace(0, 1, 10)], .008) for sx in (-1, 1)], 'blk', CT, 6)
v, f = lathe([(0, .50), (.03, .52), (.05, .47), (.18, .45), (.32, .35), (.42, .18), (.45, 0)], 60); o = mesh('Col', v, f, 'tin', CT); o.location = (0, -.20, 2.02); o.rotation_euler = (D(10), D(6), 0); H_ = [((r_*cos(a), r_*sin(a), z), (cos(a)*c, sin(a)*c, s)) for r_, z, n, c, s in ((.462, .12, 26, .97, .2), (.44, .20, 26, .9, .4), (.395, .28, 22, .8, .6), (.30, .365, 16, .6, .8), (.18, .42, 9, .3, .95)) for a in np.linspace(0, 2*pi, n, endpoint=False)]; rivets([h[0] for h in H_], [h[1] for h in H_], .020, 'blk', o); [tubes('ColH', [([(s*.50, -.12, .03), (s*.68, -.09, .05), (s*.68, .09, .05), (s*.50, .12, .03)], .025)], 'tin', o, 8) for s in (-1, 1)]
boards('Spoon', [((.62, -.62, 1.05), (.035, .035, 1.05), (4, 5, 0), 2)], 'wdl', CT); sculpt('SpH', lambda p: ell(p, (0, 0, 0), (.17, .06, .24)), (-.25, -.2, -.3), (.25, .2, .3), .02, 'wdl', CT).location = (.72, -.70, 2.2)
# ---------------------------------------------------------------- ground, plants, mushrooms, wagon, mailbox
def gz(x, y): x, y = np.asarray(x, 'f8'), np.asarray(y, 'f8'); return .10*np.sin(x*.7+y*.3)+.07*np.sin(y*1.1-x*.4)-.05-.02*np.maximum(0, -y-6)
X_, Y_ = np.meshgrid(np.linspace(-26, 26, 260), np.r_[np.linspace(-15, 6, 160), np.linspace(6.4, 60, 60)]); n_, m_ = X_.shape; ii, jj = np.meshgrid(np.arange(n_-1), np.arange(m_-1), indexing='ij'); Fq = np.stack([ii*m_+jj, ii*m_+jj+1, (ii+1)*m_+jj+1, (ii+1)*m_+jj], -1).reshape(-1, 4)
k = pbr('soil', (.06, .04, .025), .95); n1 = k.noise(.9, 9, rough=.7); n2 = k.noise(12, 8, rough=.75); k.l(k.mix(k.ramp(n1, .4, .62), k.mix(n2, (.035, .022, .014), (.12, .075, .04)), k.mix(n2, (.035, .05, .012), (.11, .12, .03))), k.b.inputs['Base Color']); k.l(k.bump(n2, .8, .06), k.b.inputs['Normal']); mesh('Ground', np.stack([X_, Y_, gz(X_, Y_)], -1).reshape(-1, 3), Fq, 'soil')
def free(P, r=1.0): d = np.hypot(P[:, 0], P[:, 1]); return P[(d > 2.4) & ~((np.abs(P[:, 0]-.2) < 1.35) & (P[:, 1] < -2))]
def scat(n, x=(-11, 11), y=(-9.5, 5)): P = np.column_stack([g.uniform(*x, n), g.uniform(*y, n), np.zeros(n)]); P[:, 2] = gz(P[:, 0], P[:, 1]); return P
P0 = free(scat(int(90000*DN))); P0 = P0[fnoise(P0.astype('f4'), .8, 4, 2) > -.12]; grass('Grass', P0, .42, .013, 'gr1', 2, (.12, 0)); P1 = free(scat(int(9000*DN))); grass('GrassT', P1[fnoise(P1.astype('f4'), .8, 4, 2) > .05], .85, .016, 'gr1', 3, (.2, 0))
fr_ = [];                                                                                     # ferns
for x, y in [(-3.9, -5.6), (-5.6, -4.2), (-8.4, -5.4), (4.3, -4.3), (8.2, -4.4), (7.6, -6.4), (-6.8, -7.4), (8.9, -7.9), (-4.6, 1.8), (6.0, 1.5), (9.2, -1), (-9.4, -2.2)]:
    for j in range(11):
        a = 2*pi*j/11+g.uniform(-.2, .2); L = g.uniform(1.1, 1.8); C = spline([(x, y, 0), (x+cos(a)*L*.45, y+sin(a)*L*.45, L*.62), (x+cos(a)*L, y+sin(a)*L, L*.42)], 26); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
        for i in range(2, 26):
            for s in (-1, 1): sd_ = np.cross(T[i], (0, 0, 1)); sd_ /= np.linalg.norm(sd_)+1e-9; yy = sd_*s*.85+T[i]*.5; yy /= np.linalg.norm(yy); zz = np.cross(sd_*s, T[i]); zz = zz if zz[2] > 0 else -zz; k_ = L*.23*sin(pi*(i/26)**.8)+.02; fr_.append(np.column_stack([np.cross(yy, zz)*k_*.75, yy*k_, zz*k_, C[i]]))
stamp('Ferns', *LEAF, npa(fr_), 'fern')
MS = [(-2.75, -4.6, .62), (-3.3, -5.0, .42), (-2.4, -5.1, .30), (3.55, -5.6, .40), (4.0, -5.9, .28), (5.2, -5.2, .55), (-6.2, -5.7, .5), (-6.7, -5.4, .34), (1.7, -7.2, .30), (1.95, -7.4, .20), (-1.7, -7.0, .24), (-8.6, -6.6, .4)]
for x, y, s in MS:
    v, f = lathe([(-.1, .16), (.3, .13), (.62, .11), (.72, .14)], 24); o = mesh('MSt', v, f, 'capw'); o.location = (x, y, 0); o.scale = (s*1.6,)*3; v, f = lathe([(.60, .10), (.56, .52), (.62, .56), (.78, .48), (.95, .28), (1.02, 0)], 40); c_ = mesh('MCp', v, f, 'capr'); c_.location = (x, y, 0); c_.scale = (s*1.6,)*3; c_.rotation_euler = o.rotation_euler = (g.normal()*.1, g.normal()*.1, 0)
    q2 = [((.56-.30*u)*cos(a), (.56-.30*u)*sin(a), .70+.23*u) for a, u in zip(np.arange(11)*2.4, np.linspace(.05, .9, 11))]; rivets(q2, [(p[0], p[1], .35) for p in q2], .062, 'capw', c_)
WG = empty('Wagon', (FL('WGX', -4.9), -6.7, .0), (0, 0, 24)); boards('WgS', [((0, s*.78, .82), (1.35, .04, .26)) for s in (-1, 1)]+[((s*1.35, 0, .82), (.04, .78, .26), None, 1) for s in (-1, 1)]+[((0, 0, .58), (1.35, .76, .04))], 'wdr', WG, .02)
for sx in (-.9, .9):
    for sy in (-.95, .95): v, f = lathe([(-.09, 0), (-.09, .30), (-.10, .33), (-.06, .40), (.06, .40), (.10, .33), (.09, .30), (.09, 0)], 40); o = mesh('Whl', v, f, 'tyre', WG); o.location = (sx, sy, .40); o.rotation_euler = (D(90), 0, 0); v, f = lathe([(-.11, 0), (-.115, .22), (-.09, .28), (.09, .28), (.115, .22), (.11, 0)], 30); o = mesh('Hub', v, f, 'redm', WG); o.location = (sx, sy, .40); o.rotation_euler = (D(90), 0, 0)
tubes('WgH', [([(1.35, 0, .55), (2.1, .1, .35), (2.9, .2, .15)], .035), ([(2.88, -.05, .15), (2.92, .45, .15)], .035)], 'iron', WG, 8)
def pumpkin(p, s, par, rz=0):
    def pf(q): a = np.arctan2(q[..., 1], q[..., 0]); return ell(q, (0, 0, 0), (1., 1., .78))+.075*(1-np.abs(np.sin(a*5.5)))*np.clip(np.hypot(q[..., 0], q[..., 1])*1.4, 0, 1)+.28*np.exp(-(q[..., 0]**2+q[..., 1]**2)/.06)*(q[..., 2] > 0)
    o = sculpt('Pmk', pf, (-1.15, -1.15, -1.0), (1.15, 1.15, 1.0), .045, 'pump', par); o.location = p; o.scale = (s,)*3; o.rotation_euler = (g.normal()*.12, g.normal()*.12, rz); tubes('PmS', [([(0, 0, .45), (.02, 0, .8), (.16, .05, 1.02)], (.14, .09, .11))], 'stem', o, 9)
for p, s in (((-.7, -.1, 1.15), .55), ((.35, .1, 1.2), .62), ((-.1, -.35, 1.75), .42), ((.95, -.3, 1.05), .36)): pumpkin(p, s, WG, g.uniform(0, 6))
pumpkin((-7.3, -6.0, .45), .62, None); MB = empty('Mail', (4.55, -6.6, 0), (0, 0, -18)); boards('MbP', [((0, 0, .8), (.09, .09, .9), (0, 3, 0), 2)], 'wdg', MB); a = np.linspace(0, pi, 14); pr_ = [(-.33, 1.62)]+[(-.33*cos(t), 1.95+.33*sin(t)) for t in a]+[(.33, 1.62)]; slab('MbB', pr_, 1.1, 'redm', MB, .02); text('KIDS', .24, 'pnt', (0, -.565, 1.86), (90, 0, 0), 'impact.ttf', .002, 'CENTER', MB); boards('MbF', [((.36, -.1, 2.25), (.02, .03, .34), None, 2), ((.36, -.24, 2.48), (.02, .16, .10))], 'wdy', MB)
def lantern(p, s=1., e=26):
    o = empty('Lan', p); o.scale = (s,)*3; v, f = lathe([(0, 0), (0, .26), (.08, .28), (.12, .20)], 30); mesh('LB', v, f, 'iron', o); v, f = lathe([(.60, .20), (.64, .27), (.76, .12), (.84, .10), (.86, 0)], 30); mesh('LT', v, f, 'iron', o); tubes('LW', [([(.21*cos(a), .21*sin(a), .1), (.24*cos(a), .24*sin(a), .36), (.21*cos(a), .21*sin(a), .62)], .013) for a in np.arange(6)*pi/3]+[([(.2*cos(a), 0, .84+.26*sin(a)) for a in np.linspace(0, pi, 16)], .014)], 'iron', o, 6); v, f = lathe([(.14, 0), (.18, .055), (.30, .06), (.44, .02), (.50, 0)], 16); mesh('LF', v, f, 'bulb', o); point('LnL', tuple(npa(p)+npa([0, -.05*s, .34*s])), e, (1., .55, .18), .08)
for p, s, e in (((-1.75, -4.1, .05), 1., 40), ((3.75, -7.0, .02), .9, 34), ((-7.9, -4.9, .05), .9, 30)): lantern(p, s, e)
A2 = lambda E, p: tuple(E.matrix_world@V(p)); lantern(A2(A_, (-2.2, -2.05, 0)), .8, 22); lantern(A2(B_, (2.15, -2.0, 0)), .8, 22); lantern(A2(C_, (1.75, -1.7, 0)), .8, 26)
# ---------------------------------------------------------------- string lights
for a, b, s, n in ((A2(A_, (-2.7, -2.4, -.15)), A2(A_, (2.7, -2.4, -.15)), .42, 15), (A2(B_, (-2.7, -2.4, -.15)), A2(B_, (2.6, -2.4, -.15)), .42, 15), (A2(C_, (-2.4, -2.15, -.15)), A2(C_, (2.4, -2.15, -.15)), .38, 13), ((-9.2, -1.4, 14.5), A2(C_, (-2.3, -2.05, 2.7)), 1.6, 20), (A2(C_, (2.3, -2.05, 3.0)), (9.2, -1.2, 19.4), 1.5, 19), ((-9.4, -2.6, 6.4), (-4.4, -3.6, 6.3), .5, 13), ((4.6, -3.6, 6.2), (9.4, -2.6, 8.6), .8, 13)): lights(a, b, s, n)
a = np.linspace(0, 2*pi, 10, endpoint=False); v = [(cos(t)*r, sin(t)*r, z) for r, z in ((.035, .10), (.075, .02), (.085, -.05), (.05, -.12)) for t in a]+[(0, 0, -.14)]; f = [t for j in range(3) for i in range(10) for t in ((j*10+i, (j+1)*10+i, (j+1)*10+(i+1) % 10), (j*10+i, (j+1)*10+(i+1) % 10, j*10+(i+1) % 10))]+[(30+i, 40, 30+(i+1) % 10) for i in range(10)]; stamp('Bulbs', v, f, npa([np.column_stack([np.eye(3), p]) for p in BL]), 'bulb'); tubes('BWire', BW, 'blk', None, 6); [point('SL', tuple(npa(BL[i])-npa([0, .25, .1])), 16, (1., .56, .20), .15) for i in range(5, len(BL), 11)]
tubes('Ropes', RP, 'rope', None, 6)
# washing on the line: socks, a cape, a shirt
def hang(t, w, h, mt, f_): c = LN0*(1-t)+LN1*t-npa([0, 0, 1])*4*.22*t*(1-t); d = (LN1-LN0)/np.linalg.norm(LN1-LN0); drape('Wash', lambda u, v: tuple(c+d*(f_(u, v)*w)+npa([0, -.03+.07*sin(u*9+v*3)*v, -h*v])), 30, 30, mt, None, .014)
hang(.22, .50, .95, 'qc', lambda u, v: (u-.5)*(1+.6*v)); hang(.45, .42, .75, 'qa', lambda u, v: (u-.5)*(1.9 if v < .32 else 1.05)); [hang(.60+.10*i, .15, .55, ('kng', 'kno', 'knr')[i], lambda u, v: (u-.5)+(.75*max(0, v-.62)/.38 if v > .62 else 0)) for i in range(3)]
# ---------------------------------------------------------------- leaves
def leaves(name, P, s, mt, seed, drop=.35):
    q3 = np.random.default_rng(seed); n = len(P); y = q3.normal(size=(n, 3))+npa([0, 0, -drop]); y /= np.linalg.norm(y, axis=1)[:, None]; z = q3.normal(size=(n, 3))+npa([0, -.5, .7]); z -= y*(z*y).sum(1)[:, None]; z /= np.linalg.norm(z, axis=1)[:, None]; x = np.cross(y, z); s_ = s*q3.uniform(.6, 1.25, n)[:, None]; return stamp(name, *LEAF, np.stack([x*s_, y*s_, z*s_, P], -1), mt)
CL = [(-8.2, .6, 11.4, 2.4), (-9.3, 0, 14.2, 2.2), (8.8, .8, 15.4, 2.2), (9.4, .2, 9.6, 1.9), (-7.2, 1.2, 20.0, 2.8), (-4.6, .8, 22.8, 2.8), (-8.6, -.8, 23.2, 2.8), (-1.4, 1.2, 24.6, 2.6), (2.2, .9, 24.4, 2.7), (5.4, .9, 22.6, 2.7), (8.4, .2, 21.4, 2.7), (7.0, -.8, 24.6, 2.8), (9.0, 1.0, 18.4, 2.0), (3.8, 2.2, 18.6, 1.9), (-4.2, 2.2, 16.0, 1.9), (-9.6, 1, 17.4, 1.9), (0, -1.0, 26, 2.8), (3.6, -1.6, 26, 2.4), (-4.0, -1.8, 26, 2.6), (-9.8, 1.4, 8.6, 1.7)]
LP = []
for x, y, z, r in CL:
    n = int(5200*DN*r); v = g.normal(size=(n, 3)); v /= np.linalg.norm(v, axis=1)[:, None]; rr_ = r*(.55+.5*g.random(n)**.6)[:, None]; lump = 1+.28*fnoise((v*2.).astype('f4')+x, 1.4, int(abs(z)*3), 2)[:, None]; LP.append(npa([x, y, z])+v*rr_*lump*npa([1.1, .9, .82])); tw = g.normal(size=(14, 3)); tw /= np.linalg.norm(tw, axis=1)[:, None]; tubes('Twg', [([(x, y, z-r*.5), npa([x, y, z])+t*r*.5, npa([x, y, z])+t*r*1.0], (.07, .04, .012)) for t in tw], 'bark', None, 6)
LP = np.vstack(LP); sel = g.random(len(LP)); tone = fnoise(LP.astype('f4'), .35, 9, 2)+g.normal(size=len(LP))*.18
for i, (a, b) in enumerate(((-.16, .14), (.14, 9), (-9, -.16))): leaves('Lv%d' % i, LP[(tone >= a) & (tone < b)], .30, 'lf%d' % i, 30+i)
P2 = free(scat(int(9000*DN))); P2[:, 2] += .03+g.random(len(P2))*.10
for i in range(3): leaves('Fall%d' % i, P2[i::3], .24, 'lf%d' % i, 40+i, 0.)
P3 = np.column_stack([g.uniform(-9, 9, 70), g.uniform(-6, 1, 70), g.uniform(1, 19, 70)]); [leaves('Air%d' % i, P3[i::3], .24, 'lf%d' % i, 50+i, .1) for i in range(3)]
for E, x0, x1 in ((A_, -2.5, 2.6), (B_, -2.6, 2.5), (C_, -2.3, 2.3)): Q = np.column_stack([g.uniform(x0, x1, 60), g.uniform(-2.2, 0, 60), np.full(60, .03)]); MW = npa(E.matrix_world); leaves('DkL', (MW[:3, :3]@Q.T).T+MW[:3, 3], .22, 'lf0', 60, 0.)
# ---------------------------------------------------------------- the wood behind
def far(name, c, e): k = pbr(name, c, .9, 0, .1); x_ = k.n('Emission'); x_.inputs[0].default_value = (*e, 1); ad = k.n('AddShader'); k.l(k.b.outputs[0], ad.inputs[0]); k.l(x_.outputs[0], ad.inputs[1]); k.l(ad.outputs[0], k.out.inputs[0]); return k
LAY = ((13, 6, .75, (.016, .022, .045), 0), (22, 8, .85, (.060, .062, .110), 1), (34, 9, 1.0, (.20, .135, .17), 2))
for y0, n, r0, c, li in LAY:
    far('tk%d' % li, tuple(x*.8 for x in c), c); far('lv%d' % li, tuple(x*1.6+.01 for x in c), tuple(x*.9 for x in c)); TK, LV = [], []; sp_ = 26+y0*.6
    for i in range(n):
        x = -sp_/2+sp_*(i+.5)/n+g.uniform(-1, 1)
        if li == 0 and abs(x) < 3: continue
        y = y0+g.uniform(-2, 2); ln = g.uniform(-1.5, 1.5); TK.append((spline([(x, y, -1), (x+ln*.3, y, 9), (x+ln, y, 18), (x+ln*1.4, y, 30)], 40), np.linspace(r0*1.5, r0*.45, 40)*g.uniform(.7, 1.2)))
        for j in range(6): z = g.uniform(7, 28); s = g.choice((-1, 1)); a_ = (x+ln*z/18, y, z); L = g.uniform(3, 6); TK.append((spline([a_, (a_[0]+s*L*.5, y, z+L*.3), (a_[0]+s*L, y, z+L*.7)], 14), np.linspace(.32, .06, 14)*r0)); m_ = int(900*DN+150); v = g.normal(size=(m_, 3)); LV.append(npa([a_[0]+s*L*.8, y, z+L*.6])+v*npa([1.6, 1.0, 1.0])*(.9+.022*y0))
        for j in range(4): m_ = int(500*DN+80); LV.append(npa([x+g.uniform(-3, 3), y+g.uniform(-1, 1), g.uniform(0, 1.4)])+np.abs(g.normal(size=(m_, 3)))*npa([1.6, .6, .9])*npa([g.choice((-1, 1)), 1, 1]))
    tubes('FT%d' % li, TK, 'tk%d' % li, None, 12); leaves('FL%d' % li, np.vstack(LV), .42+.012*y0, 'lv%d' % li, 70+li)
# neighbours: small lit huts far in the wood
for x, y, z, s in ((-7.6, 12.3, 5.4, 1.0), (9.0, 20.5, 8.2, 1.15), (-13.2, 21, 11.6, 1.2), (3.4, 31, 6.4, 1.4), (-4.4, 32, 13.4, 1.4), (13.5, 32, 15., 1.4)):
    e = empty('Nb', (x, y, z), (0, 0, g.uniform(-20, 20))); e.scale = (s,)*3; li = 0 if y < 15 else 1 if y < 25 else 2; boards('NbB', [((0, 0, .9), (1.2, .9, .9)), ((0, -.3, -.1), (1.8, 1.4, .08))]+[((sx*.72, 0, 2.15), (1.02, 1.15, .06), (0, sx*42, 0)) for sx in (-1, 1)]+[((x_, -1.6, .3), (.05, .05, .4), None, 2) for x_ in np.linspace(-1.7, 1.7, 7)]+[((0, -1.6, .68), (1.75, .04, .04))], 'tk%d' % li, e); boards('NbW', [((-.5, -.92, 1.05), (.28, .02, .34)), ((.55, -.92, .85), (.24, .02, .62))], 'farw', e); boards('NbM', [((-.5, -.95, 1.05), (.02, .02, .34)), ((-.5, -.95, 1.05), (.28, .02, .02))], 'tk%d' % li, e)
P4 = np.column_stack([g.uniform(-10, 10, 90), g.uniform(-6, 14, 90), g.uniform(.4, 9, 90)]); stamp('Flies', npa([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)])*.035, [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)], npa([np.column_stack([np.eye(3)*s, p]) for p, s in zip(P4, g.uniform(.6, 1.4, 90))]), 'fly')
# ---------------------------------------------------------------- sky, light, camera
k = pbr('sky', (0, 0, 0), 1., 0, 0); s_ = k.n('SeparateXYZ'); ge = k.n('NewGeometry'); k.l(ge.outputs['Position'], s_.inputs[0]); h = k.math('ADD', k.math('MULTIPLY', s_.outputs[2], 1/62.), .10); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (.018, .018, .075); k.l(ge.outputs['Position'], mp.inputs[0]); cl = k.noise(1, 9, mp.outputs[0], .6); c = k.mix(k.ramp(h, .02, .30), (1.0, .46, .20), (.62, .36, .42)); c = k.mix(k.ramp(h, .24, .55), c, (.115, .20, .38)); c = k.mix(k.ramp(h, .50, 1.0), c, (.018, .040, .115)); c = k.mix(k.math('MULTIPLY', k.ramp(cl, .52, .72), .55), c, k.mix(k.ramp(h, .1, .7), (1.0, .55, .34), (.16, .16, .30)))
st_ = k.n('TexVoronoi'); st_.inputs['Scale'].default_value = .55; k.l(ge.outputs['Position'], st_.inputs['Vector']); sr = k.math('MULTIPLY', k.ramp(st_.outputs['Distance'], .075, .02), k.ramp(h, .45, .8)); sr = k.math('MULTIPLY', sr, k.ramp(k.noise(.35, 3), .52, .75)); c = k.mix(sr, c, (1., .95, .85)); x_ = k.n('Emission'); k.l(c, x_.inputs[0]); x_.inputs[1].default_value = FL('SKE', 1.0); k.l(x_.outputs[0], k.out.inputs[0]); o = mesh('Sky', [(-90, 75, -12), (90, 75, -12), (90, 75, 75), (-90, 75, 75)], [(0, 1, 2, 3)], 'sky', None, False); o.visible_shadow = False
world((.20, .20, .30), FL('AMB', .75), top=(.10, .17, .36)); lamp('Cool', (-10, -26, 26), (0, 0, 10), 12, FL('KEY', 5200), (.50, .66, 1.)); lamp('Rim', (17, 14, 15), (0, -1, 12), 9, FL('RIM', 9000), (1., .52, .26)); lamp('RimL', (-17, 13, 17), (0, -1, 13), 9, FL('RIML', 4200), (.95, .55, .48)); lamp('SgnL', (0, -9, 8.6), (0, -3.5, 4.8), 1.2, FL('SGL', 420), (1., .72, .42)); lamp('Gnd', (0, -13, 5), (0, -5, .8), 5, FL('GND', 420), (1., .70, .44))
for E, x, y in ((A_, 1.6, -4.6), (B_, -1.6, -4.6), (C_, -.2, -4.4)): lamp('KL', A2(E, (x, y, 3.0)), A2(E, (x*.8, -1.6, 1.7)), .8, FL('KL', 170), (1., .74, .48))
lamp('KLs', (SX-1.2, SY-3.4, SZ+2.6), (SX, SY, SZ+1.2), .8, FL('KL', 170)*.8, (1., .74, .46))
camera((FL('CX', 0), -44, FL('CZ', 8.2)), (0, 0, FL('AZ', 11.7)), FL('LENS', 58), fstop=FL('FST', .32), focus=(0, -2.6, 8)); shoot(bounces=6)
