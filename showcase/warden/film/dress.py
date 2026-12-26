# Film dressing: runs after world.build_all(). Replaces rough props and adds set detail, keeping every handle that shots.py uses.
import bpy, bmesh, math, random, numpy as np
from math import sin, cos, pi, radians
from mathutils import Vector, Matrix, noise
import people, cine
from people import rbox, sweep, bar, merge, stitches, surface, glow, nodes, ramp, mixc, mth
def kill(o):
    for c in list(o.children): kill(c)
    bpy.data.objects.remove(o, do_unlink=True)
def named(w, col, *n): return [o for o in w.COLS[col].objects if o.name.split('.')[0] in n]
def into(w, col): people.COL[0] = w.COLS[col]
def ring(r, n=60, z=0): return [(cos(2*pi*i/n)*r, sin(2*pi*i/n)*r, z) for i in range(n)]
# ------------------------------------------------------------ props
def props(w):
    P = w.PROP; st = cine.real('propsteel', (.5, .5, .49), .32, .95, s=14., bump=.0008, wear=.5, var=.04, mott=.25); dark = surface('plastic', (.018, .018, .02), .42, 0, 0, .7, (.12, .12, .12), .1, 0, 0, 0, 200., .004); lea = surface('leather', (.1, .042, .018), .5, 0, 0, .6, (.3, .16, .08), .2, 0, 0, 0, 60., .01); br = surface('brass', (.62, .38, .12), .38, 0, 0, .3, (.9, .65, .3), 0, 0, 0, 1., 80., .003); th = surface('goldthread', people.GOLDC, .6, 0, 0, 0, None, 0, .4, 0, 0, 200., .006); org = w.MATS['orange']; pk = w.MATS['pack']
    def new(n):
        into(w, 'P_'+n)
        for c in list(P[n].children): kill(c)
        return P[n]
    e = new('box'); B = [rbox((.46, .13, .235), .028, 5, (0, 0, -.225), cuts=3), rbox((.468, .138, .06), .024, 5, (0, 0, -.082), cuts=2), rbox((.472, .142, .010), .004, 2, (0, 0, -.112))]
    for x in (-1, 1): B += [rbox((.055, .012, .07), .004, 2, (x*.15, -.073, -.112)), rbox((.04, .012, .022), .004, 2, (x*.15, -.080, -.09)), rbox((.03, .05, .022), .006, 2, (x*.12, 0, -.048))]
    for x in (-.2, .2): B.append(rbox((.012, .004, .19), .002, 1, (x, -.066, -.23)))
    merge('lunch', B, st, e); merge('handle', [sweep([(-.12, 0, -.05), (-.122, 0, -.012), (-.10, 0, .004), (.10, 0, .004), (.122, 0, -.012), (.12, 0, -.05)], .010, 10), sweep([(-.075, 0, .004), (.075, 0, .004)], .016, 12)], dark, e)
    pm = surface('stickY', (.85, .5, .03), .5, 0, 0, .3, (.9, .8, .6), .1, 0, 0, 0, 90., .002); merge('sticker', [rbox((.020, .004, .046), .0018, 2, (.12+cos(a)*.038, -.068, -.235+sin(a)*.038), lambda p, a=a: tuple(Matrix.Rotation(-(a-pi/2), 3, 'Y') @ Vector(p))) for a in [i*2*pi/13 for i in range(13)]], pm, e); merge('stickc', [sweep([(.12, -.066, -.235), (.12, -.0715, -.235)], .023, 24)], surface('stickB', (.09, .035, .012), .6, 0, 0, 0, None, 0), e)
    e = new('pack'); B = [rbox((.56, .30, .60), .085, 6, (0, 0, .31), lambda p: (p.x*(1+.05*sin(p.z*9)), p.y*(1+.08*(p.z < 0)), p.z), 6), rbox((.42, .10, .30), .045, 5, (0, -.17, .22), cuts=3), rbox((.60, .35, .17), .07, 5, (0, -.01, .62), cuts=4)]+[rbox((.12, .21, .30), .045, 5, (x*.325, 0, .2), cuts=3) for x in (-1, 1)]; merge('bagb', B, pk, e); merge('bstr', [rbox((.045, .016, .34), .006, 2, (x*.15, -.225, .42)) for x in (-1, 1)]+[rbox((.05, .4, .02), .006, 2, (x*.15, -.02, .715)) for x in (-1, 1)], lea, e); merge('bbk', [sweep([(x*.15+a*.036, -.24, .4+b*.03) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .006, 6, True) for x in (-1, 1)], br, e)
    stitches('bs', [(-.18, -.223, .11), (.18, -.223, .11), (.18, -.223, .33), (-.18, -.223, .33), (-.18, -.223, .11)], th, e, .022, .014, .003); stitches('bs2', [(-.27, -.188, .56), (.27, -.188, .56)], th, e, .022, .014, .003)
    V = []; roll = [(-.31+.62*u, 0, .775) for u in np.linspace(0, 1, 26)]; merge('roll', [sweep(roll, lambda u: .078+.006*sin(u*40)-.012*(math.exp(-((u-.25)/.03)**2)+math.exp(-((u-.75)/.03)**2)), 24)], surface('rollm', (.52, .13, .012), .8, 110, .5, .4, (.8, .4, .2), .3, .4), e); merge('rstr', [sweep([(x*.155, cos(a)*.074, .775+sin(a)*.074) for a in np.linspace(0, 2*pi, 26, endpoint=False)], .009, 6, True) for x in (-1, 1)], lea, e)
    for sp in range(2): merge('spir', [sweep([(s*(.055-.006*t)*cos(t*2.2), 0, 0) for t in np.linspace(0, 5, 3)], .001, 3) for s in (1,)], lea, e)
    e = new('phone'); merge('b', [rbox((.132, .012, .262), .010, 4)], dark, e); gl = people.glow('phonescr', (.10, .17, .26), .9); merge('s', [rbox((.122, .003, .25), .008, 3, (0, -.0055, 0))], gl, e); r = random.Random(4); C = []; p0 = Vector((.03, -.0078, -.06))
    for i in range(11):
        a = r.uniform(0, 6.28); p = p0.copy(); L = [tuple(p)]
        for j in range(6): a += r.uniform(-.35, .35); p = p+Vector((cos(a), 0, sin(a)))*r.uniform(.012, .03); p.x = max(-.06, min(.06, p.x)); p.z = max(-.122, min(.122, p.z)); L.append(tuple(p))
        C.append(sweep(L, .00022, 4))
    merge('crack', C, glow('crackw', (.8, .9, 1), .35), e); A = w.MATS['amber']; W2 = w.MATS['white2']; w.CUR[0] = w.COLS['P_phone']; NEWP = __import__('os').environ.get('OPEN') == '1'; w.text('pt', 'BROKEN CHAIN' if NEWP else '0.9 KG', .0175 if NEWP else .034, (0, -.0085, .045), A, par=e); w.text('pt', '2.1M views', .017, (0, -.0085, -.02), W2, par=e); w.text('pt', 'WORST POWER EVER?' if NEWP else '"0.9 guy"', .0115 if NEWP else .015, (0, -.0085, .09), W2, par=e); merge('bar', [rbox((.09, .002, .004), .001, 1, (0, -.0085, -.06))], w.MATS['white2'], e)
    e = new('coil'); merge('c', [sweep([(cos(t)*(.24+.012*sin(t*.37)), sin(t)*(.24+.012*cos(t*.41)), .026+.215*t/(2*pi*5)+.004*sin(t*3)) for t in np.linspace(0, 2*pi*5, 260)], .025, 12), sweep([(.24, 0, .03), (.36, -.06, .026), (.47, -.02, .026), (.52, .08, .026)], .025, 12)], org, e); merge('cw', [sweep([(.24+cos(a)*.045, .02, .13+sin(a)*.125) for a in np.linspace(0, 2*pi, 20, endpoint=False)], .012, 6, True)], dark, e)
    e = new('bottle'); prof = [(.001, 0), (.046, 0), (.05, .008), (.05, .17), (.046, .195), (.03, .215), (.027, .235)]; V = np.array([[(cos(a)*q, sin(a)*q, z) for a in np.linspace(0, 2*pi, 40, endpoint=False)] for q, z in prof]); people.link(people.grid('bo', V, cine.real('bottlem', (.03, .17, .21), .34, .5, s=20., wear=.5, var=.05, mott=.2, bump=.0006)), e); merge('cap', [sweep([(0, 0, .232), (0, 0, .272)], .032, 24), sweep([(cos(a)*.018, 0, .275+sin(a)*.018) for a in np.linspace(0, pi, 10)], .005, 6)], st, e)
    e = new('glass'); V = np.array([[(cos(a)*q, sin(a)*q, z) for a in np.linspace(0, 2*pi, 48, endpoint=False)] for q, z in ((.001, 0), (.032, 0), (.035, .004), (.041, .13), (.0385, .13), (.033, .012), (.001, .010))]); people.link(people.grid('gl', V, w.MATS['glass']), e); V = np.array([[(cos(a)*q, sin(a)*q, z) for a in np.linspace(0, 2*pi, 48, endpoint=False)] for q, z in ((.001, .0105), (.0325, .0125), (.0365, .075), (.001, .075))]); people.link(people.grid('wa', V, cine.glassy('drink', (.93, .98, 1))), e)
    e = new('badrope'); r = random.Random(3); lay = lambda a, b, n0: [sweep([tuple(Vector(a).lerp(Vector(b), u)+Vector((0, cos(u*26+k*2.09), sin(u*26+k*2.09)))*.0125) for u in np.linspace(0, 1, 60)], .0145, 8) for k in range(3)]; merge('a', lay((-.35, 0, 0), (-.03, 0, .15), 0)+lay((.35, 0, 0), (.03, 0, .15), 1), org, e); F = []
    for s in (-1, 1):
        for i in range(46): a = r.uniform(0, 6.28); L = r.uniform(.03, .085); p = Vector((s*.03, cos(a)*.018*r.random(), .15+sin(a)*.018*r.random())); d = Vector((-s*.9, r.gauss(0, .55), .35+r.gauss(0, .55))).normalized(); F.append(sweep([tuple(p+d*L*u+Vector((0, 0, -.03*u*u*r.random()))) for u in np.linspace(0, 1, 5)], lambda u: .0022*(1-u*.7), 4))
    merge('fr', F, surface('rot', (.05, .032, .018), .95, 0, 0, 0, None, 0, .4), e)
    for i in range(3):
        e = new('drone%d' % i); merge('b', [rbox((.34, .26, .10), .045, 5, cuts=2), rbox((.2, .16, .05), .02, 4, (0, .02, .065), cuts=1)]+[sweep([(x*.1, y*.09, 0), (x*.24, y*.21, .035), (x*.34, y*.30, .045)], .017, 10) for x in (-1, 1) for y in (-1, 1)]+[sweep([(x*.34, y*.3, .02), (x*.34, y*.3, .085)], .03, 14) for x in (-1, 1) for y in (-1, 1)]+[sweep([(x*.12, -.13, -.05), (x*.13, -.1, -.13), (x*.13, .1, -.13), (x*.12, .13, -.05)], .008, 6) for x in (-1, 1)], dark, e); merge('cam', [sweep([(0, -.13, -.075), (0, -.19, -.075)], .035, 18)], dark, e); merge('l', [rbox((.03, .01, .03), .012, 3, (0, -.193, -.075))], w.MATS['redled'], e); merge('g', [sweep([(x*.34+cos(a)*.2, y*.3+sin(a)*.2, .07) for a in np.linspace(0, 2*pi, 40, endpoint=False)], .007, 6, True) for x in (-1, 1) for y in (-1, 1)], dark, e); merge('ro', [rbox((.36, .028, .004), .0015, 1, (x*.34, y*.3, .083)) for x in (-1, 1) for y in (-1, 1)], w.MATS['rotor'], e)
    # pearl animal: segmented shell that glows a little from inside, soft gills, long feelers
    M, t, b, N, l = nodes('pearl2'); g = N('TexCoord').outputs['Object']; a = N('TexNoise', i_Scale=7., i_Detail=6.); l(g, a.inputs['Vector']); lw = N('LayerWeight', i_Blend=.35).outputs['Facing']; q = mixc(N, l, ramp(N, l, a.outputs['Fac'], (.35, (0,)*3), (.65, (1,)*3)), (.34, .36, .40), (.62, .60, .56)); q = mixc(N, l, ramp(N, l, lw, (.2, (0,)*3), (.8, (.8,)*3)), q, (.42, .30, .46)); l(q, b.inputs['Base Color']); b.inputs['Roughness'].default_value = .24; b.inputs['Subsurface Weight'].default_value = .35; b.inputs['Subsurface Radius'].default_value = (.3, .22, .3); b.inputs['Subsurface Scale'].default_value = .12; b.inputs['Coat Weight'].default_value = .7; b.inputs['Coat Roughness'].default_value = .08; bp = N('Bump', i_Strength=.4, i_Distance=.012); l(a.outputs['Fac'], bp.inputs['Height']); l(bp.outputs[0], b.inputs['Normal'])
    GI = surface('gillm', (.5, .09, .07), .4, 0, 0, 0, None, 0, .2, 0, 0, 60., .01, .4); EY = surface('beye', (.004, .004, .006), .05, 0, 0, 0, None, 0)
    for i in range(7):
        e = new('beast%d' % i); S = []
        for k in range(9):
            y0 = -1.15+k*.27; R = .47*sin(pi*(.24+.70*k/9))**.8+.06; n, c = 14, 36; V = np.array([[(cos(p)*R*1.12*s_, y0+.36*u-.10*(1-abs(cos(p)))*u, .10+max(-.12, sin(p))*R*s_*1.0+.12) for p in np.linspace(0, 2*pi, c, endpoint=False)] for u, s_ in zip(np.linspace(0, 1, n), [.80+.24*math.sqrt(max(0, 1-(1-x)**2)) if x < .82 else 1.04-(x-.82)*.9 for x in np.linspace(0, 1, n)])]); S.append((V.reshape(-1, 3), [(a_*c+j, a_*c+(j+1) % c, a_*c+c+(j+1) % c, a_*c+c+j) for a_ in range(n-1) for j in range(c)]))
        S.append(rbox((.5, .5, .34), .16, 6, (0, -1.32, .26), lambda p: (p.x*(1+.5*p.y), p.y, p.z*(1+.4*p.y)), 4)); merge('shell', S, M, e)
        merge('gills', [sweep([(x*(.30+.02*k), -1.05+j*.10, .16+.0*k), (x*(.42+.03*k), -1.02+j*.1, .20+.05*k), (x*(.50+.03*k), -.98+j*.1, .12+.1*k)], lambda u: .022*(1-u*.8), 6) for x in (-1, 1) for j in range(4) for k in range(3)], GI, e); merge('eyes', [rbox((.09, .09, .10), .044, 5, (x*.20, -1.46, .33)) for x in (-1, 1)], EY, e); L = []
        for x in (-1, 1): L.append(sweep([(x*.08, -1.55, .36), (x*.25, -1.95, .68), (x*.42, -2.35, .74), (x*.52, -2.75, .52)], lambda u: .017*(1-u*.8), 8)); L += [sweep([(x*.36, j*.27-.95, .20), (x*.62, j*.29-1.02, .40), (x*.80, j*.30-1.03, .28), (x*.92, j*.32-1.06, .0)], lambda u: .036*(1-u*.72), 8) for j in range(7)]
        merge('legs', L, M, e)
# ------------------------------------------------------------ people in the stands
def scatter(name, protos, items, m):
    """protos: list of (verts, faces, role per vert). items: (proto, loc, yaw, scale, [colours per role])"""
    V, F, C, k = [], [], [], 0
    PR = []
    for parts in protos:
        v, f, r, q = [], [], [], 0
        for (a, b), role in parts: v += [tuple(x) for x in a]; f += [tuple(i+q for i in p) for p in b]; r += [role]*len(a); q += len(a)
        T = [(p[0], p[i], p[i+1]) for p in f for i in range(1, len(p)-1)]; PR.append((np.array(v, 'f4'), np.array(T, 'i4'), np.array(r)))
    for p, loc, yaw, s, cols in items: v, f, r = PR[p]; c, q = cos(yaw), sin(yaw); V.append((v @ np.array([[c, q, 0], [-q, c, 0], [0, 0, 1]], 'f4'))*s+np.array(loc, 'f4')); F.append(f+k); C.append(np.array(cols, 'f4')[r]); k += len(v)
    V, F, C = np.concatenate(V), np.concatenate(F), np.concatenate(C); me = bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(len(F)*3); me.loops.foreach_set('vertex_index', F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(len(F))*3); me.polygons.foreach_set('use_smooth', [True]*len(F)); me.update(); a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', C.ravel()); me.materials.append(m); return people.link(bpy.data.objects.new(name, me))
def crowdmat():
    M, t, b, N, l = nodes('crowdm'); a = N('VertexColor', layer_name='Col'); l(a.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .8; l(a.outputs[0], b.inputs['Emission Color']); l(mth(N, l, 'MULTIPLY', mth(N, l, 'SUBTRACT', 1., a.outputs[1]), 14.), b.inputs['Emission Strength']); return M
PRS = []
def stadium(w):
    into(w, 'S_stadium'); [kill(o) for o in named(w, 'S_stadium', 'crowd')]; U = .31; r = random.Random(5)
    B = lambda s, l, b=.03: rbox(tuple(x*U for x in s), b*U*3, 2, tuple(x*U for x in l)); body = [(B((2, 1, 2), (0, 0, 1)), 0), (B((1.25, 1.2, 1.2), (0, 0, 2.7), .12), 1), (B((1.32, 1.26, .62), (0, .04, 3.12), .1), 2), (B((2, 1.5, .9), (0, -.5, -.1)), 3)]; dn = lambda x: [(B((.9, .9, 1.7), (x*1.5, 0, 1.1)), 0), (B((.8, .8, .5), (x*1.5, 0, .1)), 1)]; up = lambda x: [(B((.9, .9, 1.7), (x*1.45, -.3, 2.5)), 0), (B((.8, .8, .5), (x*1.45, -.35, 3.5)), 1)]; ph = [(B((.62, .10, 1.0), (1.45, -.85, 3.75), .01), 4)]
    PR = [body+dn(1)+dn(-1), body+up(1)+dn(-1)+ph, body+up(1)+up(-1)]; I = []; tops = [(.03, .035, .05), (.07, .05, .05), (.12, .12, .13), (.10, .03, .03), (.03, .08, .09), (.16, .11, .04), (.05, .06, .11)]; sk = [(.5, .3, .19), (.32, .17, .1), (.14, .07, .045), (.6, .4, .28)]; ha = [(.012, .01, .009), (.04, .022, .012), (.14, .08, .03), (.3, .29, .28)]
    NEW_ = __import__('os').environ.get('OPEN') == '1'; PRS[:] = [PR]
    if NEW_: tops = [tuple(min(1, x*2.1+.01) for x in c) for c in tops]+[(.42, .05, .08), (.05, .22, .38), (.45, .27, .04), (.36, .36, .34)]
    for k in range(-3 if NEW_ else 0, 16):
        R = 24+k*1.7 if k >= 0 else 21.4+(k+1)*1.55; z = -1+k*1.05 if k >= 0 else -.75+(k+3)*.32; n = int(2*pi*R/.98)
        for i in range(n):
            a = 2*pi*(i+r.uniform(-.12, .12))/n
            if r.random() < .84: p = r.choices((0, 1, 2), (.52, .34, .14))[0]; j = r.uniform(.8, 1.2); I.append((p, (cos(a)*R, sin(a)*R, z+.35), a-pi/2+r.uniform(-.25, .25), r.uniform(.9, 1.06), [(*[x*j for x in r.choice(tops)], 1), (*r.choice(sk), 1), (*r.choice(ha), 1), (.02, .02, .025, 1), (.62, .78, 1, 0)]))
    scatter('crowd', PR, I, crowdmat()); C = w.CONC(); S = w.STEEL(); D = w.MATS['dark']
    for k in range(16): R = 24+k*1.7-.75; z = -1+k*1.05; merge('step', [sweep([(cos(a)*R, sin(a)*R, z-.05) for a in np.linspace(0, 2*pi, 120, endpoint=False)], .16, 4, True)], C, None)
    merge('railf', [sweep([(cos(a)*22.6, sin(a)*22.6, z) for a in np.linspace(0, 2*pi, 160, endpoint=False)], .035, 6, True) for z in (-.3, .1)]+[bar((cos(a)*22.6, sin(a)*22.6, -1.2), (cos(a)*22.6, sin(a)*22.6, .1), .03) for a in np.linspace(0, 2*pi, 90, endpoint=False)], S, None)
    merge('led', [sweep([(cos(a)*13.05, sin(a)*13.05, -.12) for a in np.linspace(0, 2*pi, 160, endpoint=False)], .045, 6, True)], glow('stageled', (.35, .7, 1), 5), None); merge('seams', [rbox((26, .018, .006), .002, 1, (0, y, .001)) for y in np.arange(-12, 13, 2.4)]+[rbox((.018, 26, .006), .002, 1, (x, 0, .001)) for x in np.arange(-12, 13, 2.4)], D, None)
    for o in named(w, 'S_stadium', 'flood'):
        a = math.atan2(o.location.y, o.location.x); c, s = cos(a), sin(a); X = lambda u, h, d=0: (c*(52.3+d)-s*u, s*(52.3+d)+c*u, h); merge('truss', [bar(X(u, 12), X(u, 28.6), .11) for u in (-3, 3)]+[bar(X(-3, 13+k*2.2), X(3, 15.2+k*2.2), .06) for k in range(7)]+[bar(X(-3.2, 28.4), X(3.2, 28.4), .1), bar(X(-3.2, 25.6), X(3.2, 25.6), .1)], S, None)
# ------------------------------------------------------------ the shaft
def shaft(w):
    into(w, 'S_deep'); S = w.STEEL(); C = w.CONC(); Y = w.YEL(); D = w.MATS['dark']; RU = w.RUST(); R = 32.35; at = lambda d, r=R, z=0: (cos(radians(d))*r, sin(radians(d))*r, z)
    for d in (200, 214, 262, 281, 305, 322): merge('conduit', [sweep([at(d+k*.55, 32.3, z) for z in (.3, 74)], .055, 8) for k in range(4)]+[rbox((1.3, .16, .10), .02, 1, (0, 0, 0), lambda p, d=d, z=z: tuple(Matrix.Rotation(radians(d+.8-90), 3, 'Z') @ Vector(p)+Vector(at(d+.8, 32.3, z)))) for z in range(3, 74, 6)], S, None)
    for d in (247, 338):
        c = radians(d); t = Vector((-sin(c), cos(c), 0)); n = Vector((-cos(c), -sin(c), 0)); o = Vector(at(d, 32.3)); L = [bar(o+n*.25+t*s*.3+Vector((0, 0, .2)), o+n*.25+t*s*.3+Vector((0, 0, 72)), .035) for s in (-1, 1)]+[bar(o+n*.25-t*.3+Vector((0, 0, z)), o+n*.25+t*.3+Vector((0, 0, z)), .018) for z in np.arange(.5, 40, .34)]+[sweep([tuple(o+n*(.25+.62*sin(a))+t*.42*cos(a)*1.1+Vector((0, 0, z))) for a in np.linspace(0, pi, 12)], .022, 6) for z in np.arange(2.6, 40, 1.1)]; merge('ladder', L, Y, None)
    for d, tx in ((273, '-1200 M'), (295, 'LOCK 4'), (218, 'PUMP 2')):
        c = radians(d-90); f = lambda p, d=d, c=c: tuple(Matrix.Rotation(c, 3, 'Z') @ Vector(p)+Vector(at(d, 32.25))); merge('door', [rbox((2.6, .35, 3.4), .05, 3, (0, 0, 0), lambda p, f=f: f((p.x, p.y, p.z+1.7)), 1)], w.MATS['orangep'], None); merge('doorin', [rbox((2.1, .3, 2.95), .06, 3, (0, 0, 0), lambda p, f=f: f((p.x, p.y-.12, p.z+1.5)), 1)]+[rbox((.12, .16, 1.0), .03, 2, (0, 0, 0), lambda p, f=f: f((p.x+.75, p.y-.32, p.z+1.5)))], S, None); w.CUR[0] = w.COLS['S_deep']; o = w.text('sg', tx, .85, f((0, -.24, 4.2)), w.MATS['white']); o.rotation_euler = (pi/2, 0, c)
    r = random.Random(11); K = []
    for i in range(420): a = radians(r.uniform(188, 352)); q = 14.4+abs(r.gauss(0, 2.6)); s = r.uniform(.03, .16); K.append(((cos(a)*q, sin(a)*q, s*.3), s, i))
    B = []
    for p, s, i in K: M_ = Matrix.Rotation(i*1.3, 3, 'Z') @ Matrix.Rotation(i*.7, 3, 'X'); B.append(rbox((s, s*.8, s*.6), s*.12, 1, p, lambda v, M_=M_: tuple(M_ @ Vector((v.x+v.y*.25, v.y, v.z+v.x*.2))))); 
    merge('grit', B, C, None)
    for o in w.COLS['S_deep'].objects:
        if o.type == 'LIGHT' and o.name.startswith('rl'): o.data.energy *= .42; o.visible_glossy = False
    dome = cine.glassy('water', (.72, .93, .97)); b = w.SET['blobs']; b.data.materials[0] = dome
    for v in b.data.vertices: v.co += noise.noise_vector(v.co*1.1)*.11
    for i in range(3):   # winches
        a = w.SET['winch%d' % i]; d = a.children[1]; [kill(c) for c in list(d.children)]; kill(a.children[0] if a.children[0] != d else a.children[1]); d.data.materials[0] = S; merge('wb', [rbox((1.0, .74, .10), .02, 2, (0, 0, .05)), rbox((.10, .62, .8), .04, 3, (-.46, 0, .48), lambda p: (p.x, p.y*(1-.35*p.z), p.z), 2), rbox((.10, .62, .8), .04, 3, (.46, 0, .48), lambda p: (p.x, p.y*(1-.35*p.z), p.z), 2), rbox((.34, .34, .36), .05, 3, (.68, 0, .75))], Y, a); k = [sweep([(-.36+.72*u, 0, 0), (-.36+.72*u+.02, 0, 0)], .1, 6) for u in (0,)]
        merge('wc', [sweep([(cos(t)*.31, sin(t)*.31, -.34+.68*t/(2*pi*15)) for t in np.linspace(0, 2*pi*15, 420)], .021, 6)], D, d); merge('wf', [sweep([(0, 0, z), (0, 0, z+.035)], .40, 28) for z in (-.40, .37)], S, d)
def giant(w):
    into(w, 'S_prison'); L = w.LIME(); r = random.Random(9)
    for o, K, Bw, rk, rb in list(w.DIST['B']):
        if o.type != 'MESH' or o.name.startswith('sh'): continue
        V = [v.co for v in o.data.vertices]
        for i in range(9): p = r.choice(V); s = r.uniform(14, 46); people.COL[0].objects.link(q := cine_rock(w, (s*r.uniform(.8, 1.5), s, s*r.uniform(.6, 1.1)), i+int(K.z), L)); q.parent = o; q.location = Vector(p)*1.0; q.rotation_euler = (r.random()*3, r.random()*3, r.random()*3)
    for i in range(90): a = r.uniform(0, 6.28); d = 420+abs(r.gauss(0, 330)); s = r.uniform(14, 75); q = cine_rock(w, (s, s*r.uniform(.6, 1.2), s*r.uniform(.4, .9)), i, L); people.COL[0].objects.link(q); q.location = (cos(a)*d, 1600+sin(a)*d*.8, -262+s*.1); q.rotation_euler = (r.random()*3, r.random()*3, r.random()*3)
_R = {}
def cine_rock(w, s, seed, m):
    k = seed % 9
    if k not in _R: w.CUR[0] = people.COL[0]; o = cine.rock('peb', (3, 3, 3), (0, 0, 0), m, k); _R[k] = o.data; bpy.data.objects.remove(o)
    q = bpy.data.objects.new('peb', _R[k]); q.scale = tuple(x/3 for x in s); return q
def sky(w, col, lo, hi, cl, z0=-.05, R=5000., dens=.5):
    """painted air: colour from horizon to top with torn cloud. Only the camera and mirrors see it"""
    into(w, col); M = bpy.data.materials.new('sky_'+col); M.use_nodes = True; t = M.node_tree; t.nodes.clear(); L = t.links.new
    def N(k, **a):
        q = t.nodes.new('ShaderNode'+k)
        for x, y in a.items(): q.inputs[x[2:]].default_value = y
        return q
    g = N('TexCoord'); n = N('VectorMath'); n.operation = 'NORMALIZE'; L(g.outputs['Object'], n.inputs[0]); x = N('SeparateXYZ'); L(n.outputs[0], x.inputs[0]); q = ramp(N, L, x.outputs[2], (.0, lo), (.55, hi)); m = N('Mapping'); m.inputs['Scale'].default_value = (1, 1, 3.4); L(n.outputs[0], m.inputs[0]); c = N('TexNoise', i_Scale=2.6, i_Detail=9., i_Roughness=.58, i_Distortion=.4); L(m.outputs[0], c.inputs['Vector']); y = N('Mix'); y.data_type = 'RGBA'; L(ramp(N, L, c.outputs['Fac'], (dens-.08, (0,)*3), (dens+.2, (1,)*3)), y.inputs[0]); L(q, y.inputs[6]); y.inputs[7].default_value = (*cl, 1); e = N('Emission'); L(y.outputs[2], e.inputs[0]); o = t.nodes.new('ShaderNodeOutputMaterial'); L(e.outputs[0], o.inputs[0]); V = np.array([[(cos(a)*sin(b)*R, sin(a)*sin(b)*R, cos(b)*R) for a in np.linspace(0, 2*pi, 48, endpoint=False)] for b in np.linspace(.001, 1.75, 16)]); d = people.link(people.grid('skyd', V, M)); d.visible_diffuse = d.visible_shadow = False
def stitchgold(w, V, mat):
    """thread of light that follows Veil's own cloth. Returns pieces in the order they light"""
    P = V.P; O = []; people.COL[0] = P.col; T = P.tv; z = T[:, 0, 2]; X = lambda r: np.concatenate([r, r[:1]])*np.array([1.014, 1.014, 1])
    for h in np.arange(.2, 1.75, .19): O.append(stitches('gold', X(T[np.argmin(abs(z-h))]), mat, P.tor, .062, .05, .010))
    for d in 'lr':
        L = P.L['a'+d]; A = L.V.reshape(-1, 150, 3); za = A[:140, :, 2].mean(1)
        for h in (.02, -.12, -.24, -.47): O.append(stitches('gold', X(A[np.argmin(abs(za-h))]), mat, P.J['a'+d], .055, .045, .009))
    return O
def kitchen(w):
    into(w, 'S_kitchen'); w.CUR[0] = w.COLS['S_kitchen']; wl = w.MATS['plaster']; D = w.MATS['dark']; tp = w.MATS['top']; S = w.STEEL(); so = w.empty('south', (0, -9999, 0)); w.SET['south'] = so
    w.box('sw', (5.2, .1, 2.7), (0, 0, 1.35), wl, par=so); w.box('shelf', (1.5, .24, .035), (.2, .16, 1.55), tp, par=so); r = random.Random(4)
    for i in range(13): h = r.uniform(.17, .27); w.box('book', (r.uniform(.025, .05), .17, h), (-.40+i*.052, .17, 1.57+h/2), w.old('bk%d' % (i % 5), [(.20, .05, .04), (.05, .10, .14), (.30, .24, .14), (.04, .09, .06), (.12, .12, .13)][i % 5], .7), par=so)
    w.box('frame', (.34, .02, .26), (.62, .07, 1.72), D, par=so); w.box('photo', (.29, .022, .21), (.62, .073, 1.72), w.old('photo', (.30, .22, .14), .4), par=so)
    # skirting, handles, sockets, hanging lamp, window frame depth
    for s_, l in (((5.1, .02, .09), (0, 1.99, .045)), ((.02, 4, .09), (-2.54, 0, .045))): w.box('skirt', s_, l, w.MATS['cab'])
    for i in range(5): w.box('hd', (.16, .025, .018), (-2.2+i*.68, 1.375, .74), S); w.box('gap', (.006, .01, .74), (-2.53+i*.68, 1.386, .44), D)
    w.box('hd', (.025, .03, .5), (-1.93, .605, 1.2), S); w.box('gapf', (.70, .012, .006), (-2.2, .616, 1.32), D); [w.box('hd', (.14, .025, .016), (-2.15+i*.8, 1.62, 1.66), S) for i in range(2)]
    w.tube('cord', [(.1, .1, 2.7), (.1, .1, 2.12)], .006, D); V = np.array([[(.1+cos(a)*q, .1+sin(a)*q, z) for a in np.linspace(0, 2*pi, 40, endpoint=False)] for q, z in ((.02, 2.13), (.06, 2.12), (.17, 1.98), (.175, 1.975), (.165, 1.98), (.05, 2.10))]); people.link(people.grid('shade', V, cine.real('shade', (.05, .12, .11), .4, .3, s=9., mott=.2, var=.05))); merge('bulb', [rbox((.07, .07, .09), .034, 5, (.1, .1, 2.03))], glow('bulb', (1, .62, .3), 14), None)
def lights(w):
    for o in w.COLS['S_prison'].objects:
        if o.type == 'LIGHT': o.data.energy *= dict(moon=2.6, moon2=.16, gl=3.2).get(o.name.split('.')[0], 1)
        if o.type == 'LIGHT' and o.name.split('.')[0] == 'moon': o.rotation_euler = Vector((.62, -.60, -.52)).to_track_quat('-Z', 'Y').to_euler()
    for c in ('S_kitchen', 'S_lift', 'S_entrance', 'S_van'):
        for o in w.COLS[c].objects:
            if o.type == 'LIGHT' and o.data.type in ('POINT', 'AREA'): o.visible_glossy = o.data.type != 'POINT'; o.visible_camera = False
            if o.type == 'LIGHT' and o.name.startswith('C') and c == 'S_kitchen': o.location.y = 2.7; o.data.energy *= .8
def all_(w):
    props(w); stadium(w); shaft(w); giant(w); kitchen(w); lights(w); sky(w, 'S_stadium', *(((.30, .10, .16), (.018, .014, .060), (.17, .060, .14)) if __import__('os').environ.get('OPEN') == '1' else ((.035, .05, .09), (.004, .008, .02), (.05, .055, .075)))); sky(w, 'S_kitchen', (.045, .06, .10), (.01, .02, .05), (.06, .075, .11)); sky(w, 'S_entrance', *(((.075, .06, .075), (.008, .013, .035), (.10, .085, .10)) if __import__('os').environ.get('RB') == '1' else ((.30, .33, .38), (.10, .14, .20), (.38, .40, .43))), dens=.44); sky(w, 'S_van', (.2, .24, .3), (.08, .11, .16), (.28, .3, .33))
_all = all_
def all_(w):
    _all(w)   # tiny or far glows are seen but do not count as lamps: much faster, no visible change
    for m in bpy.data.materials:
        if m.name.split('.')[0] in ('crowdm', 'warmwin', 'coolwin', 'stars', 'hud', 'screen', 'ledr', 'ocean', 'eyelight', 'crackw', 'rain') or m.name.startswith('sky_'): m.cycles.emission_sampling = 'NONE'
