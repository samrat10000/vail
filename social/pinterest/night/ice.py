"""DON'T LOOK DOWN: a small lantern walker on clear lake ice, a dragon koi as long as a ship swims right under it. Seen from high above."""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py', 'gothkit.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
from mathutils.bvhtree import BVHTree
q = rnd(7); g = np.random.default_rng(7); FOG = (.004, .070, .085); q_ = os.environ.get
def deep(k, c, z0=-1.0, z1=-8.5, amt=1.):
    """water takes the colour away with depth"""
    n = k.n('NewGeometry'); s = k.n('SeparateXYZ'); k.l(n.outputs['Position'], s.inputs[0]); t = k.math('MULTIPLY', k.ramp(s.outputs[2], z0, z1), amt); k.l(k.mix(t, c, (.0005, .006, .008)), k.b.inputs['Base Color']); k.l(k.mix(t, (0, 0, 0), FOG), k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = .42
def koic(k, sc=.17):
    """red and white patches in body space (world position), gold on the rims"""
    n = k.n('NewGeometry'); a = k.noise(sc, 3, n.outputs['Position'], .45); f = k.noise(1.6, 6, n.outputs['Position'], .6); m = k.ramp(k.math('ADD', a, k.math('MULTIPLY', f, .10)), .535, .560); c = k.mix(m, k.mix(k.ramp(f, .3, .7), (.86, .80, .70), (.70, .60, .50)), k.mix(k.ramp(f, .3, .7), (.78, .045, .012), (.50, .012, .008))); b = k.noise(.33, 4, n.outputs['Position'], .5); return k.mix(k.ramp(b, .665, .690), c, (.012, .013, .018))
k = pbr('kscale', (.8, .1, .05), .24, .10, .6, coat=.8); c = koic(k); gm = k.n('NewGeometry'); c = k.mix(k.math('MULTIPLY', k.edge(.035), .85), c, (.95, .62, .22)); hs = k.n('HueSaturation'); k.l(k.ramp(gm.outputs['Random Per Island'], -1.6, 1.), hs.inputs['Value']); k.l(c, hs.inputs['Color']); deep(k, hs.outputs[0]); k.l(k.bump(k.noise(9, 6, rough=.7), .20, .02), k.b.inputs['Normal'])
k = pbr('kskin', (.8, .1, .05), .30, 0, .6, coat=.7); c = koic(k); c = k.mix(k.math('MULTIPLY', cavity(k, .25, .4, .95), .75), c, (.05, .008, .006)); c = k.mix(k.math('MULTIPLY', k.edge(.05), .55), c, (.95, .62, .25)); deep(k, c); vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = 5.5; k.l(k.coord(), vo.inputs['Vector']); k.l(k.bump(k.ramp(vo.outputs['Distance'], 0, .10), .30, .03, k.bump(k.noise(5, 7), .35, .05)), k.b.inputs['Normal'])
k = pbr('kfin', (.8, .2, .1), .40, 0, .5, coat=.3); n_ = k.n('NewGeometry'); f = k.noise(.5, 5, n_.outputs['Position'], .6); c = k.mix(k.ramp(f, .38, .62), (.88, .72, .58), (.80, .07, .02)); deep(k, c); at_ = k.n('Attribute'); at_.attribute_name = 'edge'; k.l(k.math('SUBTRACT', .92, k.math('MULTIPLY', at_.outputs['Fac'], .72)), k.b.inputs['Alpha'])
k = pbr('kray', (.9, .5, .3), .35, 0, .5); deep(k, (.92, .55, .28)); k = pbr('khorn', (.7, .6, .42), .35, 0, .5, coat=.4); c = k.mix(k.ramp(k.noise(2.2, 8, rough=.7), .35, .66), (.74, .56, .32), (.20, .10, .05)); c = k.mix(cavity(k, .10, .4, .95), c, (.05, .02, .01)); k.l(k.bump(k.noise(16, 6, rough=.75), .5, .015), k.b.inputs['Normal']); deep(k, c)
k = pbr('keye', (0, 0, 0), .04, 0, .8, coat=1.); tc = k.n('TexCoord'); sp = k.n('SeparateXYZ'); k.l(tc.outputs['Object'], sp.inputs[0]); rd = k.math('SQRT', k.math('ADD', k.math('POWER', sp.outputs[0], 2.), k.math('POWER', sp.outputs[1], 2.))); an = k.math('ARCTAN2', sp.outputs[1], sp.outputs[0]); cb = k.n('CombineXYZ'); k.l(k.math('MULTIPLY', an, 4.), cb.inputs[0]); k.l(k.math('MULTIPLY', rd, 5.), cb.inputs[1]); fb = k.noise(2.2, 6, cb.outputs[0], .8); ir = k.mix(k.ramp(rd, .10, .40), (1., .78, .20), (.90, .16, .01)); ir = k.mix(k.ramp(fb, .42, .64), ir, (.30, .03, .003)); ir = k.mix(k.ramp(rd, .38, .44), ir, (.004, .002, .001)); sl = k.math('ADD', k.math('MULTIPLY', k.math('ABSOLUTE', sp.outputs[0]), 3.6), k.math('ABSOLUTE', sp.outputs[1])); ir = k.mix(k.ramp(sl, .37, .33), ir, (0, 0, 0)); k.l(ir, k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = 1.9
k = pbr('lid', (.03, .012, .012), .3, 0, .6, coat=.6); k.l(k.bump(k.noise(14, 6), .5, .01), k.b.inputs['Normal'])
# ---- body, tail to neck: x, y (up in the picture), z (depth), half width
P = [(-7.6, 11.6, -4.9, .30), (-5.4, 10.6, -4.6, .62), (-2.2, 9.7, -4.2, 1.05), (1.9, 8.8, -3.9, 1.55), (4.9, 6.0, -3.7, 1.98), (4.6, 2.2, -3.5, 2.22), (1.2, -.2, -3.35, 2.25), (-2.4, -2.2, -3.3, 2.12), (-3.6, -4.6, -3.2, 1.95)]
n = 700; B = spline(P, n); C, R = B[:, :3], B[:, 3]; T = np.gradient(C, axis=0); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; L_ = s[-1]; T /= np.linalg.norm(T, axis=1)[:, None]; Z = npa([0, 0, 1.]); SD = np.cross(T, Z); SD /= np.linalg.norm(SD, axis=1)[:, None]; UP = np.cross(SD, T); at = lambda x: tuple(npa([np.interp(x, s, a[:, i]) for i in range(3)]) for a in (C, T, UP, SD)); rad = lambda x: float(np.interp(x, s, R))
na = 40; v = [C[i]+R[i]*.95*(SD[i]*cos(a)+UP[i]*sin(a)*.86) for i in range(0, n, 4) for a in np.linspace(0, 2*pi, na, endpoint=False)]; m = len(range(0, n, 4)); mesh('Core', npa(v), npa([(i*na+j, i*na+(j+1) % na, (i+1)*na+(j+1) % na, (i+1)*na+j) for i in range(m-1) for j in range(na)]), 'kskin')
# one real scale: a fan with a raised keel, growth ridges and a turned-up lip
gs = 11; sv = []
for j in range(gs):
    t = j/(gs-1)
    for i in range(gs): u = i/(gs-1)*2-1; w = .62*(1-(abs(t-.42)/.62)**2.6)**.5 if abs(t-.42) < .62 else 0; e = max(abs(u), t); sv.append((u*w, t*1.18-.12*u*u*t-.1, .10*(1-u*u)*(.4+t)+.05*np.exp(-(u/.12)**2)*t+.010*sin(t*34)*(t > .25)-.05*u*u))
sf = [(j*gs+i, j*gs+i+1, (j+1)*gs+i+1, (j+1)*gs+i) for j in range(gs-1) for i in range(gs-1)]
X = []; x = .25; row = 0; NA = 15
while x < L_-.25:
    c, t, u, sd_ = at(x); r = rad(x); w = pi*r*1.18/NA
    for i in range(NA):
        a = pi/2+((i+.5*(row % 2))-(NA-1)/2)/NA*D(212)
        nr = sd_*cos(a)+u*sin(a)*1.1; nr /= np.linalg.norm(nr); tn = -sd_*sin(a)+u*cos(a); tn -= nr*(tn@nr); tn /= np.linalg.norm(tn); ti = D(11+q.uniform(-3, 3)); al = -t*cos(ti)+nr*sin(ti); hh = nr*cos(ti)+t*sin(ti); j = q.uniform(.96, 1.06); X.append(np.column_stack([tn*w*1.12*j, al*w*1.42*j, hh*w*1.2, c+r*.955*(sd_*cos(a)+u*sin(a)*.86)]))
    x += w*.80; row += 1
stamp('Scales', sv, sf, np.array(X), 'kscale'); print('AT scales', len(X))
# ---- fins: veils with rays, waving edge
def veil(name, root, dirs, ln, seed=1, wav=.5, nr=26, m=34, curl=.0, fork=0.):
    """root: points along the base. dirs: direction at first and last ray. ln(t): ray length"""
    r = np.random.default_rng(seed); Rt = spline(root, nr*3); d0, d1 = npa(dirs[0], 'f8'), npa(dirs[1], 'f8'); v, ed, rays = [], [], []; ph = r.uniform(0, 6)
    for i in range(nr*3):
        t = i/(nr*3-1); d = d0*(1-t)+d1*t; d /= np.linalg.norm(d); sd2 = npa([-d[1], d[0], 0]); l = ln(t)*(1+.05*sin(t*71)+.04*sin(t*127)); pts = []
        for j in range(m): f = j/(m-1); p = Rt[i]+d*l*f+sd2*curl*l*f*f+npa([0, 0, 1.])*wav*f*sin(t*13+f*4.2+ph)*.55+sd2*wav*.32*sin(f*5.0+t*5+ph)*f; pts.append(p); v.append(p); ed.append(f**1.8*(.55+.45*abs(sin(t*nr*pi*1.5))))
        if i % 3 == 0: rays.append((npa(pts)+npa([0, 0, .015]), np.linspace(.050, .006, m)))
    N_ = nr*3; o = mesh(name, npa(v), npa([(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(N_-1) for j in range(m-1)]), 'kfin'); o.data.attributes.new('edge', 'FLOAT', 'POINT').data.foreach_set('value', npa(ed, 'f4')); tubes(name+'Ray', rays, 'kray', None, 6)
c, t, u, sd_ = at(.15); back = -t
veil('TailA', [c+sd_*.35, c+back*.2, c-sd_*.35], (back*.9+sd_*1.15, back*1.2-sd_*.05), lambda t: 6.4-3.2*sin(t*pi)*.6, 3, .8, 30, 40, .10); veil('TailB', [c+sd_*.35+npa([0, 0, .1]), c+back*.2, c-sd_*.35], (back*1.2+sd_*.05, back*.9-sd_*1.15), lambda t: 3.8+2.4*t, 4, .8, 30, 40, -.12)
sp_ = np.linspace(L_*.40, L_*.76, 60); ds = npa([at(x)[0]+at(x)[2]*rad(x)*.84 for x in sp_]); v = []; ed = []; rays = []                      # tall folded back fin, leaning to one side
for i, x in enumerate(sp_):
    c, t, u, sd_ = at(x); h = 1.9*sin(pi*(i/59)**.7)**.6+.15; pts = [ds[i]+u*h*f*.50+sd_*h*f*(.55+.25*sin(i*.35))-t*h*f*.75 for f in np.linspace(0, 1, 16)]; v += pts; ed += list(np.linspace(0, 1, 16)**1.6*.8); rays += [(npa(pts), np.linspace(.055, .010, 16))] if i % 2 == 0 else []
o = mesh('Back', npa(v), npa([(i*16+j, i*16+j+1, (i+1)*16+j+1, (i+1)*16+j) for i in range(59) for j in range(15)]), 'kfin'); o.data.attributes.new('edge', 'FLOAT', 'POINT').data.foreach_set('value', npa(ed, 'f4')); tubes('BackR', rays, 'kray', None, 6)
for x, sg, ln, sd2, sc in ((L_-1.5, 1, 4.6, 11, 1.), (L_-1.5, -1, 4.6, 12, 1.), (L_*.60, 1, 2.6, 13, .6), (L_*.60, -1, 2.6, 14, .6)):
    c, t, u, sd_ = at(x); b0 = c+sd_*sg*rad(x)*.86-u*.35; veil('Pec', [b0+t*.55*sc, b0, b0-t*.55*sc], (sd_*sg*1.25+t*.30, sd_*sg*.35-t*1.1), lambda t, ln=ln: ln*(.80+.35*sin(t*pi*.8)), sd2, .7*sc, 22, 34, -.12*sg)
# ---- head in its own space: +Y forward, +Z up
c, t, u, sd_ = C[-1], T[-1], UP[-1], SD[-1]; HD = empty('Head'); HD.matrix_world = Matrix(np.column_stack([sd_, t, u, c]).tolist()+[[0, 0, 0, 1]]); HS = 1.95; HD.scale = (HS,)*3 if False else HD.scale; HD.matrix_world = HD.matrix_world@Matrix.Scale(HS, 4)
def skull(p):
    d = ell(p, (0, -.20, -.05), (1.02, 1.0, .82)); d = su(d, box(p, (0, .72, -.05), (.66, .78, .42), .34), .35); d = su(d, ell(p, (0, 1.42, -.10), (.60, .42, .36)), .22)
    for s in (-1, 1): pass
    d = su(d, path(p, [((.10, 1.45, .28), .07), ((.30, .95, .46), .11), ((.56, .55, .56), .15), ((.80, .10, .58), .13), ((.98, -.40, .62), .06)], .06), .12)             # brow
    d = su(d, path(p, [((0, 1.45, .20), .06), ((0, .9, .42), .08), ((0, .2, .72), .12), ((0, -.5, .80), .10)], .05), .14)
    for i in range(5): d = su(d, path(p, [((.10, 1.25-.21*i, .36+.05*i), .025), ((.38, 1.12-.21*i, .30+.03*i), .034)], .03), .06)
    d = sd(d, ell(p, (.66, .62, .36), (.24, .30, .20)), .08); d = sd(d, ell(p, (.26, 1.52, .20), (.07, .12, .08)), .04)                                                # eye socket, nostril
    gp_ = np.hypot((p[..., 1]+.42)/.62, (p[..., 2]+.10)/.70); d = d-.075*np.clip(1-np.abs(gp_-.86)/.20, 0, 1)*(p[..., 0] > .5); d = sd(d, np.maximum(np.abs(gp_-1.05)-.045, .55-p[..., 0]), .05)           # gill plate
    d = su(d, path(p, [((.0, 1.80, -.16), .09), ((.34, 1.66, -.18), .10), ((.58, 1.25, -.24), .09), ((.70, .80, -.26), .06)], .05), .07); d = su(d, path(p, [((.0, 1.76, -.40), .09), ((.34, 1.60, -.40), .09), ((.56, 1.20, -.42), .07)], .05), .06)
    for a, l in ((-.10, .55), (-.36, .70), (-.62, .55)): d = su(d, path(p, [((.92, a, .20), .12), ((1.18, a-l*.6, .26), .065), ((1.26, a-l, .36), .008)], .03), .08)
    return d+fnoise(p, 5, 1)*.018
SK = sculpt('Skull', skull, (-1.5, -1.5, -1.1), (1.5, 2.1, 1.2), .0165, 'kskin', HD, sym=True)
BV = BVHTree.FromPolygons([v.co[:] for v in SK.data.vertices], [p_.vertices[:] for p_ in SK.data.polygons]); X = []; y = 1.62; row = 0
while y > -1.25:
    w = .060+.075*np.clip((1.5-y)/2.4, 0, 1)
    for i in range(-24, 25):
        x = (i+.5*(row % 2))*w*1.02
        if (abs(x)-.68)**2/.115+(y-.60)**2/.150 < 1 or (abs(x)-.26)**2+(y-1.52)**2 < .014: continue
        h_ = BV.ray_cast(V((x, y, 3)), V((0, 0, -1)))
        if h_[0] is None or h_[1].z < .20: continue
        nr = npa(h_[1]); al = npa([x*.25, -1., 0]); al -= nr*(al@nr); al /= np.linalg.norm(al); tn = np.cross(nr, al); ti = D(9+q.uniform(-3, 3)); al2 = al*cos(ti)+nr*sin(ti); hh = nr*cos(ti)-al*sin(ti); j = q.uniform(.93, 1.08); X.append(np.column_stack([tn*w*1.10*j, al2*w*1.30*j, hh*w*1.15, npa(h_[0])-nr*.006]))
    y -= w*.70; row += 1
stamp('HeadScales', sv, sf, npa(X), 'kscale', HD); print('AT head scales', len(X))
for s_ in (-1, 1): e = empty('EyeE', (s_*.70, .60, .40), (0, s_*24, 0), HD); sculpt('Eye', lambda p: ell(p, (0, 0, -.12), (.25, .30, .25)), (-.35, -.4, -.45), (.35, .4, .25), .012, 'keye', e).data.transform(Matrix.Scale(1.0, 4)); tubes('Lid', [([(cos(a)*(.235+.035*j), sin(a)*(.285+.045*j)*(1+.16*(sin(a) < 0)*j*.5), .035-.050*j+.02*cos(2*a)) for a in np.linspace(0, 2*pi, 90)], (.020+.008*j)*(1+.25*np.sin(np.linspace(0, 40+9*j, 90)))) for j in range(4)], 'lid', e, 10)
hn = []
for s_ in (-1, 1):
    H = spline([(s_*.42, -.10, .62, .17), (s_*.72, -.62, .92, .145), (s_*1.18, -1.20, 1.02, .115), (s_*1.42, -1.95, 1.10, .08), (s_*1.22, -2.65, 1.25, .010)], 110); H4 = spline([tuple(h_) for h_ in H[::6]]+[tuple(H[-1])], 520); u4 = np.linspace(0, 1, 520); hn.append((H4[:, :3], H4[:, 3]*(1.02+.16*np.abs(np.sin(u4**.8*46))**.55-.10)*(1+.03*np.sin(u4*311)))); hn += [([H4[i, :3]+H4[i, 3]*1.0*(cos(a_+u4[i]*2.2)*npa([.3, .2, .93])+sin(a_+u4[i]*2.2)*npa([.9, -.4, 0])) for i in range(0, 505, 7)], [.010*(1-u4[i])+.003 for i in range(0, 505, 7)]) for a_ in np.linspace(0, 2*pi, 11, endpoint=False)]
    for i0, dv, l, r in ((36, (s_*1.2, -.10, .15), .95, .085), (58, (s_*1.0, -.75, .2), .85, .070), (76, (-s_*.5, -1., .2), .65, .055)): p0 = H[i0, :3]; dv = npa(dv)/np.linalg.norm(dv); t_ = np.linspace(0, 1, 24)[:, None]; hn.append((p0+dv*l*t_+npa([0, -.30*l, .10*l])*t_**2, r*(1-t_[:, 0]**1.5)+.004))
tubes('Antlers', hn, 'khorn', HD, 20)
wh = []
for s_ in (-1, 1):
    for W2 in ([(s_*.42, 1.62, -.10, .055), (s_*1.1, 2.25, .1, .046), (s_*1.9, 1.95, .25, .038), (s_*2.5, 1.05, .3, .028), (s_*3.2, .75, .35, .018), (s_*3.7, 1.25, .3, .003)], [(s_*.52, 1.35, -.3, .045), (s_*1.2, 1.35, -.1, .036), (s_*1.7, .6, 0, .026), (s_*2.3, .05, .1, .015), (s_*2.5, -.6, .1, .003)]): Q = spline(W2, 100); wh.append((Q[:, :3], Q[:, 3]))
tubes('Barbels', wh, 'kray', HD, 10)
mn = []                                                                        # mane streams back in the water
for i in range(300): a = q.uniform(-1.45, 1.45); y = q.uniform(-1.15, -.55); p = npa([.95*sin(a), y, .80*cos(a)-.02]); ln = q.uniform(.8, 1.9); w = q.uniform(-.35, .35); mn.append(ribbon([p, p+npa([sin(a)*.35, -ln*.35, cos(a)*.22]), p+npa([sin(a)*.42+w*.5, -ln*.70, cos(a)*.20]), p+npa([sin(a)*.40+w, -ln, cos(a)*.10])], q.uniform(.035, .075), .022, (cos(a), 0, -sin(a))))
o = locks('Mane', mn, 'kfin', HD); o.data.attributes.new('edge', 'FLOAT', 'POINT')
# ---- small koi far below, drowned trees and stones on the lake bed
mesh('Bed', [(-60, -60, -13), (60, -60, -13), (60, 60, -13), (-60, 60, -13)], [(0, 1, 2, 3)], 'bed') if 'bed' in M else None
k = pbr('bed', (.05, .06, .05), .9); deep(k, k.mix(k.ramp(k.noise(.3, 8), .35, .65), (.12, .13, .10), (.02, .03, .03)), -5, -13); mesh('Bed', [(-60, -60, -12), (60, -60, -12), (60, 60, -12), (-60, 60, -12)], [(0, 1, 2, 3)], 'bed')
fk = lambda p: su(ell(p, (0, 0, 0), (.20, .62, .20)), ell(p, (0, -.62, 0), (.05, .30, .16)), .08); o0 = sculpt('Fry', fk, (-.3, -1., -.3), (.3, .7, .3), .03, 'kskin'); fv = npa([v.co[:] for v in o0.data.vertices]); ff = npa([p.vertices[:] for p in o0.data.polygons]); o0.hide_render = True; X = []
for _ in range(70): a = q.uniform(-.7, .7)+(1.9 if q.random() < .7 else 4.); s_ = q.uniform(.35, .8); z = q.uniform(-8.5, -5.8); X.append(np.column_stack([npa([cos(a), sin(a), 0])*s_, npa([-sin(a), cos(a), 0])*s_, npa([0, 0, s_]), (q.uniform(-11, 11), q.uniform(-15, 15), z)]))
stamp('Shoal', fv, ff, npa(X), 'kskin')
# ---- ice: mirror skin over nothing, frost, cracks as white sheets, frozen gas bubbles
k = pbr('ice', (0, 0, 0)); nt = k.m.node_tree; tr = k.n('BsdfTransparent'); tr.inputs[0].default_value = (.86, .97, .98, 1); gl = k.n('BsdfAnisotropic'); gl.inputs['Roughness'].default_value = .05; fr = k.n('Fresnel'); fr.inputs['IOR'].default_value = 1.31; bp = k.bump(k.noise(.9, 5), .10, .05, k.bump(k.noise(6, 6, rough=.7), .10, .01)); k.l(bp, gl.inputs['Normal']); k.l(bp, fr.inputs['Normal']); mx = k.n('MixShader'); k.l(fr.outputs[0], mx.inputs[0]); k.l(tr.outputs[0], mx.inputs[1]); k.l(gl.outputs[0], mx.inputs[2])
fb = k.n('BsdfDiffuse'); fb.inputs[0].default_value = (.70, .86, .90, 1); f1, f2 = k.noise(.22, 9, rough=.62), k.noise(3.2, 9, rough=.74); msk = k.math('MULTIPLY', k.ramp(k.math('ADD', k.math('MULTIPLY', f1, .72), k.math('MULTIPLY', f2, .28)), .53, .66), .55); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (.5, 9, 1); mp.inputs['Rotation'].default_value = (0, 0, .5); k.l(k.coord(), mp.inputs[0]); sc_ = k.math('MULTIPLY', k.ramp(k.noise(1.6, 9, mp.outputs[0], .75), .64, .74), .22); m2 = k.n('MixShader'); k.l(k.math('MAXIMUM', msk, sc_), m2.inputs[0]); k.l(mx.outputs[0], m2.inputs[1]); k.l(fb.outputs[0], m2.inputs[2]); k.l(m2.outputs[0], next(x for x in nt.nodes if x.type == 'OUTPUT_MATERIAL').inputs[0])
mesh('Ice', [(-60, -60, 0), (60, -60, 0), (60, 60, 0), (-60, 60, 0)], [(0, 1, 2, 3)], 'ice')
def ghost(name, c, a0, a1, sc, lo=.35, hi=.7, e=.0): k = pbr(name, c, .5, 0, .3); k.l(k.math('ADD', a0, k.math('MULTIPLY', k.ramp(k.noise(sc, 7, rough=.7), lo, hi), a1-a0)), k.b.inputs['Alpha']); k.b.inputs['Emission Color'].default_value = (*c, 1); k.b.inputs['Emission Strength'].default_value = e; return k
ghost('crack', (.80, .95, .98), .03, .70, 3.4, e=.06); ghost('crackl', (.88, .97, 1.), .12, .95, 5., .38, .62, e=.06); ghost('bub', (.80, .94, 1.), .03, .34, 4., .42, .75, e=.03); pbr('bubr', (.90, .98, 1.), .25, 0, .6)
MAN = npa([1.15, -1.55, 0]); V_, F_, LN = [], [], []
def crackline(p, a, ln, w, dep, lv=0):
    pts = [npa(p)]; n = max(8, int(ln/.085)); sl = q.uniform(-.9, .9)
    for i in range(n): a += q.gauss(0, .13)+(q.uniform(-.8, .8) if q.random() < .045 else 0); pts.append(pts[-1]+npa([cos(a), sin(a), 0])*ln/n)
    pts = npa(pts); f = np.linspace(0, 1, len(pts)); de = dep*(1-f**2)*(.65+.35*np.abs(np.sin(f*23+q.random()*6)))+.02; nx = npa([-sin(a), cos(a), 0]); b = len(V_)
    for i in range(len(pts)):
        for j in range(4): V_.append(pts[i]+nx*sl*de[i]*(j/3)**1.3*.8+npa([0, 0, -.01-de[i]*j/3]))
    F_.extend([(b+i*4+j, b+i*4+j+1, b+(i+1)*4+j+1, b+(i+1)*4+j) for i in range(len(pts)-1) for j in range(3)]); LN.append((pts+npa([0, 0, .004]), (w*(1-f**2)+.002)*(.25+.75*np.abs(np.sin(f*31+q.random()*6))*np.array([q.uniform(.5, 1.2) for _ in f]))*.75))
    if lv < 3:
        for i in range(2, len(pts)-2):
            if q.random() < (.032, .034, .016)[lv]: crackline(pts[i], a+q.choice((-1, 1))*q.uniform(.5, 1.2), ln*q.uniform(.18, .45)*(1-f[i]*.5), w*.6, dep*.7, lv+1)
for a, l in ((.35, 9), (1.35, 7), (2.3, 11), (3.4, 10), (4.35, 6), (5.5, 9)): crackline(MAN+npa([cos(a), sin(a), 0])*.15, a, l, .026, 1.0)
for p, a, l in (((-12, 7, 0), -.12, 26), ((-10, -9.5, 0), .30, 22), ((7.5, 14, 0), -1.75, 16)): crackline(p, a, l, .034, 1.5)
mesh('Cracks', npa(V_), npa(F_), 'crack'); tubes('CrackLines', LN, 'crackl', None, 5)
bv, bf = [], []; m = 20
for h, r_ in ((0, .02), (.10, .55), (.05, .92), (-.05, 1.), (-.12, .80), (-.13, .02)): bv += [(r_*cos(a), r_*sin(a), h) for a in np.linspace(0, 2*pi, m, endpoint=False)]
bf = [(j*m+i, j*m+(i+1) % m, (j+1)*m+(i+1) % m, (j+1)*m+i) for j in range(5) for i in range(m)]; X = []; rg = []
for _ in range(34):
    cx, cy = q.uniform(-9, 9), q.uniform(-13, 13)
    if abs(cx-MAN[0]) < 1.6 and abs(cy-MAN[1]) < 1.8: continue
    for _ in range(q.randint(3, 16)):
        x, y = cx+q.gauss(0, .75), cy+q.gauss(0, .75); r0 = .05+.30*q.random()**2.4; z = -.06
        for j in range(q.randint(1, 7)): r_ = r0*q.uniform(.65, 1.1); X.append(npa([[r_*q.uniform(.9, 1.1), 0, 0, x+q.gauss(0, .02)], [0, r_*q.uniform(.9, 1.1), 0, y+q.gauss(0, .02)], [0, 0, r_*.8, z]])); rg.append(([(X[-1][0, 3]+r_*cos(a), X[-1][1, 3]+r_*sin(a), z+.01) for a in np.linspace(0, 2*pi, 26)], .006+.012*r_)) if j < 2 else None; z -= q.uniform(.10, .26)
stamp('Bubbles', npa(bv), npa(bf), npa(X), 'bub'); tubes('BubRim', rg, 'bubr', None, 5); print('AT bubbles', len(X))
# ---- wind-blown snow with footprints that stop where the walker stands
k = pbr('snow', (.60, .68, .75), .75, 0, .3, sub=.12, sheen=.1); k.l(k.bump(k.noise(22, 6, rough=.75), .45, .02, k.bump(k.noise(90, 3), .35, .006)), k.b.inputs['Normal']); a_h = k.n('Attribute'); a_h.attribute_name = 'hh'; nn_ = k.math('MULTIPLY', k.math('SUBTRACT', k.noise(9, 6, rough=.7), .5), .05); k.l(k.ramp(k.math('ADD', a_h.outputs['Fac'], nn_), .000, .010), k.b.inputs['Alpha'])
NX, NY = (1500, 1900) if int(q_('FINE', 0)) else (1000, 1270); xs, ys = np.linspace(-15, 15, NX), np.linspace(-16.5, 21.5, NY); XX, YY = np.meshgrid(xs, ys); PP = np.stack([XX*.8+YY*.35, YY*1.0-XX*.25, XX*0], -1).astype('f4'); h = fnoise(PP*npa([.34, .75, 1], 'f4'), .42, 5, 5)*.9+fnoise(PP, 1.6, 9, 3)*.16; edge = np.maximum(np.abs(XX)/(9.6+.10*(YY+6)), np.abs(YY-1.4)/15.2)
walk = [(-5.6, -15.5), (-3.6, -11.6), (-1.2, -8.2), (.2, -5.0), (1.15, -1.75)]; WK = spline([(a, b, 0) for a, b in walk], 300)[:, :2]; dw = np.full(XX.shape, 9.); 
for a, b in WK[::6]: dw = np.minimum(dw, np.hypot(XX-a, YY-b))
hz = h*.62-.20+.62*np.clip(edge-.70, 0, 1)*1.6+.20*np.exp(-(dw/.75)**2)*(YY < -3.2)-.50*np.exp(-(((XX+2.)/4.2)**2+((YY+3.8)/4.0)**2))-.35*np.exp(-(((XX-1.15)/2.0)**2+((YY+1.5)/2.0)**2)); hz = np.maximum(hz, .5*np.clip((-10.9-YY+.5*np.sin(XX*.7)+h*1.2)/1.2, -1, 1)); hz = np.where(hz > 0, .34*np.tanh(hz*2.4)*(1+.30*h), hz)
ss = np.r_[0, np.cumsum(np.hypot(*np.diff(WK, axis=0).T))]
for i, d in enumerate(np.arange(.1, ss[-1]-.15, .52)):
    a, b = np.interp(d, ss, WK[:, 0]), np.interp(d, ss, WK[:, 1]); a2, b2 = np.interp(d+.1, ss, WK[:, 0]), np.interp(d+.1, ss, WK[:, 1]); th = np.arctan2(b2-b, a2-a); s_ = (-1)**i*.13; a, b = a-sin(th)*s_, b+cos(th)*s_; u_, w_ = (XX-a)*cos(th)+(YY-b)*sin(th), -(XX-a)*sin(th)+(YY-b)*cos(th); f = np.maximum(np.abs(u_)/.175, np.abs(w_)/.095); hz = np.where(hz > 0, np.maximum(hz-.13*np.clip(1.25-f, 0, .5)*2, .012), hz)+.03*np.exp(-((f-1.35)/.22)**2)*(hz > .02)
TM = np.load(str(R_.parent/'work/night/ice/title.npy')); tw, tcy = 15.6, float(q_('TY', -12.75)); ix = (XX/tw+.5)*TM.shape[1]; iy = (.5-(YY-tcy)/(tw*TM.shape[0]/TM.shape[1]))*TM.shape[0]; inn = (ix > 0) & (ix < TM.shape[1]-1) & (iy > 0) & (iy < TM.shape[0]-1); tm = np.where(inn, TM[np.clip(iy, 0, TM.shape[0]-1).astype(int), np.clip(ix, 0, TM.shape[1]-1).astype(int)], 0)
hz = np.where(tm > .02, np.maximum(hz, .02)*(1-np.clip((tm-.35)/.3, 0, 1)*1.1)+.07*np.exp(-((tm-.12)/.12)**2), hz); HZ = hz.copy(); hz = np.maximum(hz, .002); ok = HZ > -.05; idx = np.arange(NX*NY).reshape(NY, NX); a_ = ok[:-1, :-1] & ok[1:, :-1] & ok[:-1, 1:] & ok[1:, 1:]; fs = np.stack([idx[:-1, :-1][a_], idx[:-1, 1:][a_], idx[1:, 1:][a_], idx[1:, :-1][a_]], 1); mesh('Snow', np.stack([XX, YY, hz], -1).reshape(-1, 3).astype('f4'), fs, 'snow').data.attributes.new('hh', 'FLOAT', 'POINT').data.foreach_set('value', HZ.reshape(-1).astype('f4'))
# ---- the walker: blocky, hooded, red cloak, lantern held low over the ice
cloth('coat', (.030, .032, .042), weave=70); cloth('cloak', (.86, .46, .035), (.50, .20, .010), weave=60, sheen=.5); cloth('pants', (.05, .045, .045), weave=80); hide_('leath', (.055, .032, .020)); pbr('soleb', (.02, .018, .016), .8); skinmat('mskin', (.72, .48, .35)); metal('brass', (.80, .52, .20), scale=2, r=.28); emit('flame', (1., .48, .12), 60.); silver()
W0 = empty('Walker', tuple(MAN), (0, 0, 158)); W0.scale = (.36,)*3; m_ = dict(top='coat', sleeve='coat', fore='coat', pants='pants', hand='leath', skin='mskin', boot='leath', sole='soleb'); Pn = Person(W0, m_, hip=(0, 0, 2.05), chest=(14, 0, 4), hands=((-1.75, -1.55, 2.2), (1.45, -.55, 2.0)), feet=((-.58, -.35, .5), (.62, .45, .5)), head=(24, 0, -10), step=.022)
HB = Pn.HB; sculpt('Hood', lambda p: su(np.maximum(box(p, (0, .08, .06), (.80, .80, .78), .30), -box(p, (0, -.42, -.10), (.56, .75, .60), .26)), path(p, [((0, .45, .70), .30), ((0, .95, .62), .16), ((0, 1.25, .30), .05)], .1), .2)+folds(p, .05, 5, 2., .5), (-1., -1.1, -1.), (1., 1.6, 1.1), .02, 'cloak', HB)
CP = []; nu, nv = 60, 40
for j in range(nv):
    f = j/(nv-1)
    for i in range(nu): u = i/(nu-1)*2-1; a = u*2.05; r_ = .78+.95*f**.8+.16*f*sin(a*7+f*3)+.08*f*sin(a*13+1); CP.append((r_*sin(a)*1.22+.75*f*f, .10+r_*cos(a)*.95+.9*f*f+.15*f*sin(a*3+f*5), 4.02-3.05*f+.45*f*f*(.6+.4*sin(a*4+2))))
mesh('Cape', CP, [(j*nu+i, j*nu+i+1, (j+1)*nu+i+1, (j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)], 'cloak', W0).modifiers.new('s', 'SOLIDIFY').thickness = .05
cloth('red', (.62, .018, .012), weave=70); cloth('roll', (.10, .16, .15), weave=60); pbr('rope', (.62, .50, .32), .8); metal('iron', (.45, .46, .48), scale=4, r=.35)
BK = empty('Pack', (0, 2.25, 3.05), (-30, 0, 0), W0); rbox('PackB', (.66, .34, .72), 'leath', BK, (0, 0, 0), .14); rbox('PackF', (.68, .20, .30), 'leath', BK, (0, .22, .42), .10); [rbox('PackP', (.20, .14, .26), 'leath', BK, (x_, .40, -.28), .07) for x_ in (-.34, .34)]; tubes('Roll', [([(x_, .10, .98) for x_ in np.linspace(-.95, .95, 40)], .27*(1+.05*np.sin(np.arange(40)*1.7)))], 'roll', BK, 26); tubes('RollS', [([(x_, .10+.30*cos(a), .98+.30*sin(a)) for a in np.linspace(0, 2*pi, 30)], .045) for x_ in (-.62, .62)], 'leath', BK, 8)
tubes('Coil', [([(.86+.10*cos(a*7.03), .12+.30*cos(a), -.1+.36*sin(a)) for a in np.linspace(0, 2*pi*5, 200)], .040)], 'rope', BK, 8); tubes('Haft', [([(-.95, .30, -.9), (-.72, .34, 1.35)], .055)], 'rope', BK, 10); tubes('Pick', [(spline([(-1.35, .20, 1.05, .02), (-1.02, .32, 1.30, .07), (-.70, .36, 1.36, .10), (-.38, .32, 1.28, .07), (-.10, .20, 1.02, .015)], 40)[:, :3], .10*np.sin(np.linspace(.12, pi-.12, 40))**.7)], 'iron', BK, 10); rbox('Buck', (.09, .05, .09), 'brass', BK, (-.3, .43, .25), .02); rbox('Buck', (.09, .05, .09), 'brass', BK, (.3, .43, .25), .02)
hem = [CP[(nv-1)*nu+i] for i in range(nu)]; tubes('Hem', [([(a[0], a[1], a[2]+.05) for a in hem], .050)], 'red', W0, 8); tubes('Stitch', [([(CP[(nv-4)*nu+i][0]*1.012, CP[(nv-4)*nu+i][1]*1.012+.01, CP[(nv-4)*nu+i][2]+.03), (CP[(nv-4)*nu+i+1][0]*1.012, CP[(nv-4)*nu+i+1][1]*1.012+.01, CP[(nv-4)*nu+i+1][2]+.03)], .022) for i in range(1, nu-2, 2)], 'red', W0, 6)
SCF = [ribbon([(q.uniform(-.3, .3), .5, 4.2), (1.2, 1.3+.2*i, 4.3), (2.4, 1.6+.3*i, 3.9+.2*sin(i)), (3.8, 2.4+.35*i, 4.2), (5.2, 2.5+.6*i, 3.6)], .30, .035, (.25, 1, .35)) for i in range(2)]; locks('Scarf', SCF, 'red', W0)
le = empty('Lantern', (-1.80, -1.72, 1.05), (4, 6, 0), W0); tubes('Bail', [([(0.34*cos(a), 0, .42+.55*sin(a)) for a in np.linspace(0, pi, 24)], .030)], 'brass', le, 8); rbox('LB', (.34, .34, .06), 'brass', le, (0, 0, -.45), .03); rbox('LT', (.36, .36, .07), 'brass', le, (0, 0, .40), .03, taper=None); [rbox('LP', (.03, .03, .42), 'brass', le, (sx*.29, sy*.29, 0), .01) for sx in (-1, 1) for sy in (-1, 1)]; sculpt('Flame', lambda p: ell(p, (0, 0, -.12), (.10, .10, .24)), (-.2, -.2, -.5), (.2, .2, .3), .02, 'flame', le)
bpy.context.view_layer.update(); lp = le.matrix_world.translation; point('LanternL', (lp.x, lp.y, .42), 95, (1., .50, .16), .06); point('LanternU', (lp.x, lp.y, -.8), 60, (1., .50, .18), .15)
# ---- words pressed into the frost
# ---- light: cold sky, low sun across the snow, a soft glow on the fish from both sides
world((.30, .50, .62), .30); lamp('Sun', (-26, 15, 10), (0, 0, 0), 1.6, 9500, (1, .86, .70)); lamp('Sky', (4, -8, 24), (0, 0, 0), 16, 900, (.72, .88, 1)); lamp('Walk', (4.5, -7, 7), tuple(MAN), .5, 420, (1, .93, .82)); a = lamp('Fish1', (-9, -8, 8), (0, -1, -4), 5, 5200, (1, .95, .88)); b = lamp('Fish2', (10, 8, 9), (1, 3, -4), 6, 4200, (.80, .95, 1)); [setattr(o, 'visible_glossy', False) for o in (a, b, bpy.data.objects.get('Walk')) if o]
for o in bpy.data.objects:
    if o.type == 'LIGHT' and o.name in ('Sky',): o.visible_glossy = False
camera((float(q_('CX', 0)), float(q_('CY', -15)), float(q_('CH', 34))), (0, float(q_('AY', -.6)), 0), float(q_('LENS', 48)), fstop=16, focus=(1, -1.5, 0)); shoot(bounces=8)
