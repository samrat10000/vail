"""GALAXY RAMEN: a giant made of night sky slurps a spiral galaxy at a noodle stall in space"""
import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py', 'flora.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(21); npa = np.array; g = np.random.default_rng(4); K = 2.6
X_, Y_, Z_ = (lambda p: p[..., 0]), (lambda p: p[..., 1]), (lambda p: p[..., 2])
def cosmos(name, a, b, c, e=1., win=True, rimc=(.35, .85, 1.), rime=1.6, sc=1., stars=1.):
    """a window into space: nebula and stars fixed to the picture plane, with a lit edge so the form still reads"""
    k = pbr(name, (.003, .004, .010), .38, 0, .35, coat=.12); co = k.n('TexCoord').outputs['Window' if win else 'Object']; mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (10*sc, 15*sc, 1) if win else (sc,)*3; k.l(co, mp.inputs[0]); v = mp.outputs[0]; m = k.math
    n1, n2, n3 = k.noise(.42, 9, v, .62), k.noise(.75, 9, v, .66), k.noise(.30, 6, v, .6); col = k.mix(k.ramp(n1, .44, .74), a, b); col = k.mix(k.ramp(n2, .54, .76), col, c); col = k.mix(k.ramp(n3, .50, .30), col, tuple(x*.25 for x in a)); tot = col
    for s_, r_, th in ((3.2, .055, .55), (7.5, .075, .35), (15, .10, .30)):
        vo = k.n('TexVoronoi'); vo.inputs['Scale'].default_value = s_; k.l(v, vo.inputs['Vector']); sc_ = k.n('SeparateColor'); k.l(vo.outputs['Color'], sc_.inputs[0]); on = m('MULTIPLY', k.ramp(vo.outputs['Distance'], r_, r_*.25), k.ramp(sc_.outputs[0], th, th+.45)); tot = k.mix(m('MULTIPLY', on, stars), tot, (3.4, 3.1, 2.7))
    lw = k.n('LayerWeight'); lw.inputs[0].default_value = .28; f = m('POWER', lw.outputs['Facing'], 4.2); ad = k.mix(m('MULTIPLY', f, .85), tot, tuple(x*rime for x in rimc)); k.l(ad, k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = e; return k
cosmos('sky_', (.004, .020, .040), (.010, .115, .150), (.32, .07, .035), .50, False, rime=0, sc=.16); cosmos('body', (.010, .030, .10), (.03, .22, .42), (.52, .10, .34), .80)
def lacquer(name, c): k = pbr(name, c, .16, 0, .5, coat=.8); n = k.noise(2, 5); k.l(k.mix(k.ramp(n, .3, .7), c, tuple(x*.7 for x in c)), k.b.inputs['Base Color']); k.l(k.bump(k.noise(30, 3), .03, .01), k.b.inputs['Normal']); return k
lacquer('red', (.56, .022, .016)); lacquer('blk', (.012, .010, .012)); metal('gold', (.92, .62, .20), scale=2, r=.22, wear=.25)
def wood(name, a, b, sc=1., r=.55):
    k = pbr(name, a, r, 0, .4, coat=.15); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (.35*sc, 4.2*sc, 4.2*sc); k.l(k.coord(), mp.inputs[0]); n = k.noise(1.4, 9, mp.outputs[0], .68); f = k.noise(9, 5, mp.outputs[0], .7); e = k.mix(k.ramp(n, .32, .68), a, b); e = k.mix(k.math('MULTIPLY', k.ramp(f, .5, .7), .5), e, tuple(x*.4 for x in b)); e = k.mix(k.math('MULTIPLY', cavity(k, .15, .4, .95), .7), e, (.01, .006, .004)); k.l(e, k.b.inputs['Base Color']); k.l(k.bump(k.math('ADD', n, k.math('MULTIPLY', f, .5)), .45, .03), k.b.inputs['Normal']); return k
wood('wood', (.36, .165, .065), (.17, .065, .022)); wood('woodd', (.13, .050, .022), (.050, .018, .010)); wood('stick', (.55, .30, .12), (.34, .15, .05), 2.)
cloth('noren', (.018, .050, .115), (.008, .022, .055), weave=34, r=.92, sheen=.3); cloth('bib', (.82, .80, .74), (.55, .52, .46), weave=34, r=.9); pbr('cream', (.92, .86, .72), .6); pbr('white', (.88, .87, .84), .35, sub=.2); pbr('pink', (.86, .12, .28), .4, sub=.2); pbr('green', (.16, .50, .06), .35, sub=.2, coat=.4); pbr('dark', (.02, .02, .025), .4); pbr('orange', (.92, .30, .03), .4); emit('eye', (1., .95, .85), 6.); emit('win', (1., .55, .16), 7.); emit('starw', (1., .92, .75), 9.); emit('starb', (.45, .75, 1.), 9.); emit('starp', (1., .45, .75), 7.); emit('core', (1., .78, .42), 5.); emit('shk', (1., .85, .55), 2.2); emit('cy', (.2, .85, 1.), 5.)
# ---------------------------------------------------------------- the bowl and its galaxy
BC = npa([0, -2.75, 0.]); BR = 2.65; SZ = 1.72
def lathe(name, prof, mat, loc=(0, 0, 0), n=160, parent=None, wob=None):
    P = npa(prof, 'f4'); a = np.linspace(0, 2*pi, n, endpoint=False); v = np.stack([P[:, 0][:, None]*np.cos(a), P[:, 0][:, None]*np.sin(a), np.repeat(P[:, 1][:, None], n, 1)], -1).reshape(-1, 3); m = len(P); f = [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(m-1) for j in range(n)]; o = mesh(name, v, npa(f), mat, parent); o.location = loc; return o
o_ = spline([(.95, 0, 0), (1.05, 0, .10), (1.02, 0, .34), (1.45, 0, .46), (2.10, 0, .95), (2.50, 0, 1.55), (2.66, 0, 2.08), (2.70, 0, 2.20), (2.62, 0, 2.24), (2.55, 0, 2.18), (2.42, 0, 1.70), (2.0, 0, 1.0), (1.2, 0, .6), (.01, 0, .5)], 140)[:, [0, 2]]; lathe('Bowl', o_, 'red', BC)
for z, r in ((2.20, 2.70), (.33, 1.06)): tubes('Gold line', [([(BC[0]+r*cos(a), BC[1]+r*sin(a), z) for a in np.linspace(0, 2*pi, 200)], .035)], 'gold', None, 10)
def on_bowl(a, z): r = float(np.interp(z, o_[:52, 1], o_[:52, 0])); return (BC[0]+(r+.012)*cos(a), BC[1]+(r+.012)*sin(a), z)
W_ = []
for i in range(26):
    a0 = 2*pi*i/26
    for rr in (.30, .22, .14, .06): W_.append(([on_bowl(a0+rr*cos(t)*.42, 1.42+rr*1.05*sin(t)) for t in np.linspace(.0, pi, 24)], .016))
    a1 = a0+pi/26
    for rr in (.30, .22, .14, .06): W_.append(([on_bowl(a1+rr*cos(t)*.45, 1.12+rr*1.05*sin(t)) for t in np.linspace(.0, pi, 24)], .015))
tubes('Waves', W_, 'gold', None, 6)
k = cosmos('soup', (.008, .012, .05), (.05, .06, .30), (.36, .05, .26), .9, False, rime=0., sc=1.1, stars=.8); k.b.inputs['Roughness'].default_value = .06; k.b.inputs['Coat Weight'].default_value = .8; a = np.linspace(0, 2*pi, 120, endpoint=False); mesh('Soup', [(BC[0]+2.44*cos(t), BC[1]+2.44*sin(t), SZ) for t in a], [tuple(range(120))], 'soup', None, False)
def noodle_mat(name, a, b, e): 
    k = pbr(name, a, .22, 0, .5, coat=.6, sub=.2); ge = k.n('NewGeometry'); c = k.mix(ge.outputs['Random Per Island'], a, b); k.l(c, k.b.inputs['Base Color']); k.l(c, k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = e; return k
noodle_mat('nood', (1., .70, .26), (1., .86, .52), .62); noodle_mat('noodm', (1., .42, .30), (.95, .32, .60), .60); noodle_mat('noodb', (.30, .50, 1.), (.62, .30, 1.), .45)
arms = {'nood': [], 'noodm': [], 'noodb': []}
for i in range(300):                                             # strands laid along logarithmic spiral arms
    arm = i % 2; r0 = .16+2.05*g.random(); dr = g.uniform(.30, .60); th = lambda r: 2.7*math.log(r/.18+.35)+arm*pi+.5+off; off = g.normal(0, .15); n_ = 40; rr = np.linspace(r0, min(2.36, r0+dr), n_); P = []
    for j, r in enumerate(rr): t = th(r); P.append((BC[0]+r*cos(t), BC[1]+r*sin(t), SZ+.055+.10*math.exp(-(r/.8)**2)+.05*sin(j*.25+i)+.030*(i % 4)))
    m_ = 'nood' if r0 < .85 else ('noodm' if r0 < 1.45 else 'noodb'); arms[m_].append((P, .033*np.sin(np.linspace(.35, pi-.35, n_))**.4))
for m_, it in arms.items(): tubes('Arm', it, m_, None, 10)
o = sculpt('Core', lambda p: ell(p, (0, 0, 0), (.34, .34, .17)), (-.5, -.5, -.3), (.5, .5, .3), .02, 'core'); o.location = tuple(BC+npa([0, 0, SZ+.10]))
for m_, n_ in (('starw', 130), ('starb', 120), ('starp', 80)):
    pt = []
    for _ in range(n_): r = 2.3*g.random()**.6; t = g.uniform(0, 2*pi); pt.append((BC[0]+r*cos(t), BC[1]+r*sin(t), SZ+g.uniform(.03, .32)*(1-.3*r/2.3)))
    X = [np.column_stack([np.eye(3)*s_, p]) for p in pt for s_ in (g.uniform(.008, .022),)]; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1); d_ = bpy.context.object.data; v_ = [tuple(v.co) for v in d_.vertices]; f_ = [tuple(p.vertices) for p in d_.polygons]; bpy.data.objects.remove(bpy.context.object); stamp('Sparkle', v_, f_, npa(X), m_)
def ball(r, loc, m, parent=None, sub=5): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc); o = bpy.context.object; o.data.materials.append(M[m]); o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons)); o.parent = parent; return o
# toppings: a planet cut in half like an egg, a gas giant slice, fish cake, sea sheets, spring onion rings
k = pbr('planet', (.03, .22, .40), .45, 0, .4); n = k.noise(2.6, 9, rough=.62); c = k.mix(k.ramp(n, .50, .53), (.015, .13, .34), (.09, .28, .06)); c = k.mix(k.ramp(k.noise(3.4, 8, rough=.7), .56, .68), c, (.85, .87, .90)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(n, .4, .03), k.b.inputs['Normal'])
k = pbr('yolk', (1., .33, .03), .2, 0, .5, coat=.7); n = k.noise(5, 6); c = k.mix(k.ramp(n, .35, .65), (1., .24, .012), (1., .56, .08)); k.l(c, k.b.inputs['Base Color']); k.l(c, k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = 1.4
for (x, y, z), ro, s in (((-1.38, -3.25, 1.92), (52, -14, 10), .62), ((-1.75, -2.25, 1.98), (46, -20, -34), .58)):
    e = empty('EggP', (x, y, z), ro); e.scale = (s,)*3; sculpt('Half', lambda p: np.maximum(np.maximum(ell(p, (0, 0, 0), (1, 1.18, 1)), Z_(p)), -box(p, (0, 0, 0), (.0, .0, .0), 0)-9), (-1.1, -1.3, -1.1), (1.1, 1.3, .1), .03, 'planet', e); o = sculpt('White', lambda p: np.maximum(ell(p, (0, 0, 0), (.93, 1.10, .93)), np.abs(Z_(p)-.012)-.03), (-1.1, -1.3, -.1), (1.1, 1.3, .1), .02, 'white', e); o = ball(.50, (0, .05, .0), 'yolk', e, 4); o.scale = (1, 1, .42)
k = pbr('jove', (.8, .5, .3), .5, 0, .4, coat=.25, sub=.1); sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); m = k.math; rad = m('SQRT', m('ADD', m('POWER', sp.outputs[0], 2.), m('POWER', sp.outputs[1], 2.))); w = m('SINE', m('ADD', m('MULTIPLY', rad, 26), m('MULTIPLY', k.noise(2.4, 5), 9))); c = k.mix(k.ramp(w, -.6, .7), (.62, .22, .10), (.92, .72, .50)); c = k.mix(k.ramp(rad, .80, .93), c, (.34, .09, .04)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(w, .3, .02), k.b.inputs['Normal'])
for (x, y, z), ro, s in (((1.42, -1.95, 2.10), (38, 26, 0), .70), ((2.02, -2.60, 2.06), (34, 34, 30), .60)): e = empty('Slice', (x, y, z), ro); e.scale = (s,)*3; sculpt('Jove', lambda p: np.maximum(np.hypot(X_(p), Y_(p))-.95-.02*np.sin(np.arctan2(Y_(p), X_(p))*7), np.abs(Z_(p))-.085), (-1.1, -1.1, -.15), (1.1, 1.1, .15), .02, 'jove', e)
for (x, y, z), ro, s in (((1.10, -4.25, 2.02), (30, 6, 20), .46), ((.30, -4.62, 1.98), (24, -10, -15), .42)):
    e = empty('Naruto', (x, y, z), ro); e.scale = (s,)*3; sculpt('Cake', lambda p: np.maximum(np.hypot(X_(p), Y_(p))-.92-.07*np.cos(np.arctan2(Y_(p), X_(p))*14), np.abs(Z_(p))-.10), (-1.1, -1.1, -.15), (1.1, 1.1, .15), .02, 'white', e); t = np.linspace(0, 1, 90); tubes('Swirl', [([(.66*tt*cos(tt*13), .66*tt*sin(tt*13), .10) for tt in t], .060*np.sin(np.linspace(.3, 2.9, 90))**.5)], 'pink', e, 10)
k = pbr('nori', (.010, .022, .016), .55, 0, .4, coat=.2); k.l(k.bump(k.noise(16, 6, rough=.75), .8, .03), k.b.inputs['Normal'])
for (x, y), rz, tl in (((.95, -.72), -14, -8), ((1.62, -1.02), -34, -12), ((.25, -.50), 0, -6)): e = empty('Nori', (x, y-.12, 1.75), (tl, 0, rz)); drape('Sheet', lambda u, v: ((u-.5)*1.05, .06*sin(u*7+v*2)+.05*v*v, v*1.75), 24, 34, 'nori', e, .02)
for _ in range(26):
    t = q.uniform(0, 6.3); r = 2.15*q.random()**.6; e = empty('Onion', (BC[0]+r*cos(t), BC[1]+r*sin(t), SZ+.18), (q.uniform(-50, 50), q.uniform(-50, 50), 0)); s = q.uniform(.075, .125); tube('Ring', [(0, 0, -.05), (0, 0, -.045), (0, 0, .045), (0, 0, .05)], [s*.75, s, s, s*.75], 'green', e, 20)
BG = empty('BowlTip', tuple(BC+npa([0, -1.0, 0])), (0, 0, 0)); bpy.context.view_layer.update()
for o in list(COL.objects)+list(S.collection.all_objects):
    if o is not BG and o.parent is None and o.type in ('MESH', 'EMPTY') and not o.get('t'): o['t'] = 1; m_ = o.matrix_world.copy(); o.parent = BG; o.matrix_parent_inverse = BG.matrix_world.inverted(); 
BG.rotation_euler = (D(11), 0, 0); bpy.context.view_layer.update()
# ---------------------------------------------------------------- the guest
G = empty('Guest', (0, .35, -6.35)); G.scale = (K,)*3; loc = lambda x, y, z: ((x)/K, (y-.35)/K, (z+6.35)/K)
P = Person(G, dict(top='body', hand='body', pants='body', boot='body', sole='body', skin='body'), hip=(0, 0, 2.0), chest=(6, 0, 0), head=(9, 0, 0), hands=(loc(-2.98, -2.40, 1.45), loc(2.30, -2.35, 4.05)), poles=((-1., .4, -.7), (1.3, .2, .05)), seed=3, clamp=True, hand=('palm', 'fist'), hand_dir=(((.55, -.75, -.25), (.8, .55, .1)), None), step=.016, boots=False)
mo = [([(s_*.245+.115*cos(t), -.602, -.02+.085*sin(t)) for t in np.linspace(.12*pi, .88*pi, 26)], .020*np.sin(np.linspace(.25, pi-.25, 26))**.5) for s_ in (-1, 1)]; tubes('Smile eyes', mo, 'eye', P.HB, 10)
for s in (-1, 1): [plate_on_face('Blush', [(s*.42+dx+.012, -.17), (s*.42+dx+.032, -.10), (s*.42+dx+.012, -.10), (s*.42+dx-.008, -.17)], 'starp', P.HB, d=.012) for dx in (-.06, 0, .06)]
tubes('Lips', [([(.105*cos(t), -.665, -.36+.085*sin(t)) for t in np.linspace(0, 2*pi, 50)], .018)], 'eye', P.HB, 10)
# a napkin tied at the neck, with a bow behind
def bibf(u, v): x = (u-.5)*2; w = .80*(1-.0*v); z = 1.0-1.42*v; dn = z-.10*(1-x*x)*(v > .95); return (x*w*min(1, .55+.9*v), -.60-.05*sin(u*9)*v-.05*v-.06*(1-abs(x)), dn+.04*abs(x)*v)
drape('Bib', bibf, 60, 60, 'bib', P.C, .03); tubes('Bib tie', [([(.62*cos(a), -.05+.62*sin(a), .99) for a in np.linspace(0, 2*pi, 90)], .05)], 'bib', P.C, 12)
bpy.context.view_layer.update(); hb = P.HB.matrix_world; mouthw = npa(hb@V((0, -.66, -.36)))
# rings of rock and ice round the head
RG = empty('Rings', tuple(hb@V((0, 0, .47))), (-15, -13, 0)); nR = 9000; r = np.sqrt(g.uniform(2.28**2, 3.55**2, nR)); gap = (np.abs(r-2.95) < .07) | (np.abs(r-3.30) < .03); r = r[~gap]; nR = len(r); t = g.uniform(0, 2*pi, nR); s_ = .012+.040*g.random(nR)**5+.010; Q_ = [np.array(Euler(g.uniform(0, 6, 3)).to_matrix())*s_[i] for i in range(nR)]; X = npa([np.column_stack([Q_[i], (r[i]*cos(t[i]), r[i]*sin(t[i]), g.normal(0, .015))]) for i in range(nR)])
cu = [(-1, -1, -1), (1, -1, -.8), (1, 1, -1), (-1, 1, -.9), (-.9, -1, 1), (1, -.9, .8), (.9, 1, 1), (-1, .8, .9)]; cf = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
k = pbr('ice', (.75, .72, .66), .5, 0, .5); ge = k.n('NewGeometry'); c = k.mix(ge.outputs['Random Per Island'], (.90, .62, .34), (.55, .78, .90)); k.l(c, k.b.inputs['Base Color']); k.l(c, k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = .35; stamp('Ring stones', cu, cf, X, 'ice', RG, False)
# chopsticks and the pull of noodles
hw = npa(P.ha[1].matrix_world.translation); CP = npa([.05, -2.95, 3.42]); d = (CP-hw)/np.linalg.norm(CP-hw)
for off, y in ((.10, .0), (-.10, .12)): a_ = hw-d*1.7+npa([0, y, off*2.2]); b_ = CP+d*.75+npa([0, y*.6-.06, off]); tt = np.linspace(0, 1, 20)[:, None]; tubes('Chopstick', [(a_*(1-tt)+b_*tt, np.linspace(.115, .055, 20))], 'stick', None, 14); tubes('Stick band', [(np.stack([a_+(b_-a_)*x for x in (.02, .10)]), .122)], 'red', None, 14)
its = []
for i in range(44):
    a0 = g.uniform(0, 6.3); r0 = g.uniform(.05, .55); sx = g.normal(0, .15); b0 = (BC[0]+r0*cos(a0), BC[1]+r0*sin(a0)*.8, SZ+.35); cy = -2.95+g.normal(0, .10); jx = CP[0]+np.clip(g.normal(0, .17), -.32, .32); P_ = [b0, (b0[0]*.8+g.normal(0, .06), b0[1]*.5+cy*.5, 2.45), (jx, cy, 3.20), (jx*.95, cy-.05, 3.55), (mouthw[0]+jx*.55, (cy+mouthw[1])/2-.10, (3.6+mouthw[2])/2), (mouthw[0]+jx*.22, mouthw[1]+.02, mouthw[2]+g.normal(0, .035)), (mouthw[0]+jx*.1, mouthw[1]+.35, mouthw[2]+.05)]; its.append((spline(P_, 90), .042))
tubes('Pull', its, 'nood', None, 10)
for i in range(16): a0 = g.uniform(0, 6.3); x0 = CP[0]+g.uniform(-.5, .5); L_ = g.uniform(.3, .95); its2 = spline([(x0, -3.02, 3.50), (x0+g.normal(0, .05), -3.16, 3.40), (x0+g.normal(0, .08), -3.14, 3.4-L_*.6), (x0+g.normal(0, .12), -3.08, 3.4-L_)], 40); tubes('Loose', [(its2, .040)], 'nood', None, 10)
# ---------------------------------------------------------------- counter, stall, curtain, lanterns
for i in range(4): rbox('Plank', (7.5, .62, .17), 'wood', None, (q.uniform(-.3, .3), -4.75+1.26*i, -.17), .035, rot_=(0, 0, 0))
rbox('Under', (7.5, 2.4, .05), 'woodd', None, (0, -3., -.38), .02); rbox('Lip', (7.5, .10, .30), 'woodd', None, (0, -5.46, -.30), .04)
rbox('Back', (7.5, .05, 3), 'woodd', None, (0, -5.1, -3.2), .02)
text('GALAXY RAMEN', 1.05, 'cream', (0, -5.36, -1.92), font='impact.ttf', depth=.03, spacing=1.12); text('OPEN UNTIL THE LAST STAR', .30, 'cream', (0, -5.36, -2.55), font='arialbd.ttf', depth=.02, spacing=1.45)
for i in range(16): rbox('Panel', (.36, .06, 2.6), 'woodd', None, (-5.7+.76*i, -5.25, -3.2), .03)
for s in (-1, 1): rbox('Post', (.26, .26, 9), 'woodd', None, (s*5.35, -3.9, 3), .05)
rbox('Beam', (6.5, .24, .26), 'woodd', None, (0, -3.9, 12.45), .05); tubes('Rod', [([(-5.6, -4.25, 11.92), (5.6, -4.25, 11.92)], .075)], 'stick', None, 14)
for i in range(5):
    x0 = -4.15+2.08*i; f_ = lambda u, v, x0=x0, i=i: (x0+(u-.5)*1.98+.05*sin(v*3+i), -4.25-.10*sin(u*pi*3+i)*(.25+v)-.12*v*v, 11.90-1.95*v-.05*sin(u*pi)); drape('Noren', f_, 40, 40, 'noren', None, .03); tubes('Loop', [([(x0+dx+.10*cos(a), -4.25, 11.92+.11*sin(a)) for a in np.linspace(0, 6.28, 20)], .03) for dx in (-.8, 0, .8)], 'noren', None, 8)
    y_ = -4.52; z_ = 10.98
    if i in (0, 4): plate = [(x0+.46*cos(a), y_, z_+.46*sin(a)) for a in np.linspace(-.5*pi, .5*pi, 30)]+[(x0+.46*cos(.5*pi)+.30*cos(a), y_, z_+.46*sin(a)) for a in np.linspace(.5*pi, -.5*pi, 30)]; mesh('MoonI', [(x-.18, y, z) for x, y, z in plate], [tuple(range(60))], 'cream', None, False)
    elif i in (1, 3): mesh('StarI', [(x0+(.52 if j % 2 == 0 else .20)*cos(pi/2+j*pi/4), y_, z_+(.52 if j % 2 == 0 else .20)*sin(pi/2+j*pi/4)) for j in range(8)], [tuple(range(7, -1, -1))], 'cream', None, False)
    else: tubes('SwirlI', [([(x0+.50*t*cos(t*14), y_, z_+.50*t*sin(t*14)) for t in np.linspace(.03, 1, 120)], .055)], 'cream', None, 8)
k = pbr('paper', (.80, .05, .025), .6, 0, .2); lw = k.n('LayerWeight'); lw.inputs[0].default_value = .4; c = k.mix(lw.outputs['Facing'], (1., .16, .035), (.55, .012, .006)); k.l(c, k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = 1.7
for s in (-1, 1):
    x, y, z = s*3.98, -4.4, 8.6; zz = np.linspace(-1, 1, 160); lathe('Lantern', [(.80*(1-abs(a)**2.6)**.5*.92+.10+.030*abs(sin(a*28)), a*1.05) for a in zz*.96], 'paper', (x, y, z), 90); [lathe('Cap', [(.01, -.09), (.40, -.09), (.42, 0), (.40, .09), (.01, .09)], 'blk', (x, y, z+dz), 40) for dz in (-1.08, 1.08)]; tubes('Cord', [([(x, y, z+1.1), (x, y+.4, 11.9)], .025)], 'blk', None, 8); tubes('Tassel', [([(x+dx, y+dy, z-1.12), (x+dx*1.8, y+dy, z-1.75)], .016) for dx in np.linspace(-.09, .09, 7) for dy in (-.05, .05)], 'gold', None, 6); point('LL', (x, y-1.2, z), 60, (1, .30, .10), .5)
    mesh('StarL', [(x+(.38 if j % 2 == 0 else .15)*cos(pi/2+j*pi/4), y-.90+.0*j, z+(.38 if j % 2 == 0 else .15)*sin(pi/2+j*pi/4)) for j in range(8)], [tuple(range(7, -1, -1))], 'cream', None, False)
# on the counter: star shaker, nebula sauce, dish of moon dumplings
pg = pbr('glass', (.95, .97, 1.), .04, 0, .5); pg.b.inputs['Transmission Weight'].default_value = 1.; pg.b.inputs['IOR'].default_value = 1.35
sx = (3.55, -4.3, 0); lathe('Shaker', [(.01, .02), (.40, .02), (.44, .08), (.40, .95), (.36, 1.0)], 'glass', sx, 60); lathe('ShCap', [(.40, .96), (.42, 1.0), (.40, 1.22), (.28, 1.38), (.01, 1.42)], 'gold', sx, 60); rivets([(sx[0]+q.uniform(-.24, .24), sx[1]+q.uniform(-.24, .24), .06+q.random()**1.3*.62) for _ in range(130)], [(0, 0, 1)]*130, .030, 'shk', None)
cosmos('sauce', (.10, .01, .10), (.42, .03, .28), (.05, .20, .55), 1.1, False, rime=.6, rimc=(1, .5, .8), sc=2.4); bx = (4.45, -3.75, 0); lathe('Sauce', [(.01, .02), (.36, .02), (.40, .08), (.40, .80), (.30, 1.05), (.15, 1.25), (.14, 1.52), (.01, 1.52)], 'sauce', bx, 60); lathe('SCap', [(.16, 1.50), (.19, 1.52), (.19, 1.78), (.01, 1.82)], 'red', bx, 40)
dx_ = (-3.95, -4.45, 0); lathe('Dish', [(.01, .04), (.62, .04), (.66, .0), (.72, .02), (1.02, .20), (1.04, .24), (1.0, .25), (.70, .10), (.01, .09)], 'blk', dx_, 90); tubes('DLine', [([(dx_[0]+1.03*cos(a), dx_[1]+1.03*sin(a), .25) for a in np.linspace(0, 6.284, 90)], .02)], 'gold', None, 8)
k = pbr('moonm', (.72, .69, .60), .8, 0, .2, sub=.05); vo = k.n('TexVoronoi'); vo.inputs['Scale'].default_value = 3.4; k.l(k.coord(), vo.inputs['Vector']); cr = k.ramp(vo.outputs['Distance'], .10, .34); k.l(k.mix(cr, (.42, .39, .34), (.78, .75, .66)), k.b.inputs['Base Color']); k.l(k.bump(k.math('ADD', cr, k.math('MULTIPLY', k.noise(9, 6), .4)), .8, .05), k.b.inputs['Normal'])
[ball(r_, (dx_[0]+x, dx_[1]+y, .12+r_), 'moonm', None, 4) for x, y, r_ in ((-.38, -.22, .33), (.34, -.26, .32), (.02, .30, .34))]; ball(.30, (dx_[0]-.02, dx_[1]-.05, .75), 'moonm', None, 4)
# a tiny astronaut sits on the rim of the bowl; another rides a slice of star
def astro(loc_, rz, s=.30, sit=True, fl=(0, 0)):
    e = empty('Astro', loc_, (fl[0], fl[1], rz)); e.scale = (s,)*3; rbox('AT_', (.55, .36, .52), 'white', e, (0, 0, .55), .14); rbox('AP', (.42, .20, .50), 'dark', e, (0, .50, .62), .08); rbox('AH', (.44, .42, .40), 'white', e, (0, 0, 1.45), .20); rbox('AV', (.33, .06, .24), 'gold', e, (0, -.40, 1.46), .10); rbox('AB', (.24, .05, .12), 'orange', e, (0, -.37, .58), .03)
    for sg in (-1, 1): rbox('AA', (.18, .20, .44), 'white', e, (sg*.72, -.10, .55), .10, rot_=(22, sg*-12, 0)); rbox('AL', (.21, .46, .20), 'white', e, (sg*.27, -.55, .10), .10); rbox('ALl', (.20, .20, .36), 'white', e, (sg*.27, -.92, -.24), .10); rbox('AS', (.23, .32, .12), 'orange', e, (sg*.27, -1.0, -.62), .05)
    return e
an = radians_ = D(-62); astro((BC[0]+2.62*cos(an), BC[1]+2.62*sin(an), 2.30), 28, .30)
e = astro((-3.75, -4.4, 5.0), 40, .34, fl=(-30, 30)); tubes('Tether', [(spline([(-3.75, -4.2, 5.2), (-3.2, -4.4, 4.4), (-3.7, -4.5, 3.6), (-3.0, -4.5, 3.0), (-2.5, -3.9, 2.45)], 80), .018)], 'orange', None, 8)
# ---------------------------------------------------------------- space behind, light
mesh('Space', [(-60, 26, -40), (60, 26, -40), (60, 26, 50), (-60, 26, 50)], [(0, 1, 2, 3)], 'sky_', None, False)
for _ in range(26): s = q.uniform(.12, .5); o = sculpt('Rock', lambda p, z_=q.randint(0, 999): ell(p, (0, 0, 0), (1, .8, .7))+.22*fnoise(p, 1.3, z_, 4), (-1.4,)*3, (1.4,)*3, .10, 'moonm'); o.location = (q.choice((-1, 1))*q.uniform(3.5, 9), q.uniform(4, 12), q.uniform(0, 12)); o.scale = (s,)*3; o.rotation_euler = [q.uniform(0, 6) for _ in range(3)]
world((.10, .22, .30), .22); studio(.8, (1., .70, .42), (.35, .75, 1.)); lamp('Key', (-7, -14, 13), (0, -2, 3), 2.6, 1500, (1, .82, .60)); lamp('Front', (4, -18, 6), (0, -4, 1), 5, 420, (1, .80, .62)); lamp('RimL', (-8, 7, 9), (0, 0, 4), 3, 2200, (.25, .80, 1)); lamp('RimR', (8, 7, 8), (0, 0, 4), 3, 2200, (1, .42, .30)); point('Soup light', (0, -3.0, 2.75), 70, (1, .66, .35), .5)
spot('Sign', (0, -15, 1.5), (0, -5.3, -2.0), 700, (1, .86, .66), 34, .8, .9)
camera((0, -31.6, 19.1), (0, -1.2, 3.1), 80.5, fstop=16); shoot()
