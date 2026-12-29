import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(5)
cloth('coat', (.014, .013, .022), (.006, .0055, .010), weave=70, r=.62, dirt=.7, sheen=.04); cloth('lining', (.30, .10, .72), (.12, .03, .34), weave=60, r=.5); cloth('shirt', (.34, .32, .38), (.18, .17, .22), weave=60); cloth('pants', (.024, .023, .034), (.009, .0085, .013), weave=55, sheen=.04); pbr('leather', (.014, .011, .013), .62, 0, .3, coat=0.); pbr('rubber', (.018, .018, .020), .6); metal('steel', (.62, .62, .68), scale=4, r=.24); metal('gold', (.80, .55, .20), scale=4, r=.24)
skinmat('skin', (.66, .43, .31)); hairmat('hair', (.24, .23, .34), (.62, .60, .76)); facemats((.16, .035, .75), 1.3); emit('bolt', (.70, .62, 1.), 20); emit('bolt2', (.50, .35, 1.), 10); emit('seam', (.20, .06, .95), 1.6)
stone('slab', (.10, .095, .11), (.21, .20, .23), 1.6, bump=.9); pbr('rain', (.7, .75, 1), .1, 0, .6)
G = empty('Hero', (0, 0, .95), (0, 0, 14))
P = Person(G, dict(top='shirt', sleeve='coat', hand='leather', pants='pants', boot='leather', sole='rubber', skin='skin'), hip=(0, 0, 2.1), chest=(-7, 0, -10), head=(4, -4, -10), hands=((-1.95, -.75, 1.95), (1.62, -.55, 5.55)), poles=((-1, .7, -.2), (1, .4, -.2)), feet=((-.86, -.42, .42), (.62, .42, .16)), knees=((-.35, -1, 0), (.3, -1, .1)), toes=((-.25, -1, -.12), (.25, -1, -.35)), hand=('fist', 'fist'), seed=2)
eyes(P.HB, 'iris', tilt=.32, z=-.02, h=.135, brow='hair', brow_tilt=.55); mouth(P.HB, bend=-.012, w=.10)
spiky(P.HB, 'hair', 4, up=1.25, size=1.15, wind=(.55, .35, .25), n=340)
# ---- open coat: collar, lapels, front edges, tails
C_ = P.C
def coatb(p):
    d = box(p, (0, .02, -.02), (1.075, .575, 1.05), .17); d = np.maximum(d, -(d+.06)); x, y, z = np.abs(p[..., 0]), p[..., 1], p[..., 2]; op = np.maximum(x-(.34+.12*z), y+.2); d = np.maximum(d, -op); d = np.maximum(d, -box(p, (0, 0, 1.05), (.52, .42, .3), .1)); return d+folds(p, .026, 21, 1.6, .7)*(d > -.02)
sculpt('Coat', coatb, (-1.25, -.75, -1.2), (1.25, .75, 1.2), .0165, 'coat', C_)
def collar(p): z = p[..., 2]; a = box(p, (0, .06, 1.10), (.66+.10, .52+.08, .34), .16)-(z-1.0)*.16; d = np.maximum(a, -(a+.055)); d = np.maximum(d, -np.maximum(np.abs(p[..., 0])-.30-.35*(z-.9), p[..., 1]+.15)); return np.maximum(np.maximum(d, z-1.52+.16*np.abs(p[..., 0])*0-.22*np.clip(-p[..., 1], 0, 1)), .86-z)
sculpt('Collar', collar, (-1.05, -.9, .8), (1.05, .95, 1.7), .015, 'coat', C_)
for s_ in (-1, 1):
    E = [(s_*(.34+.12*z), -.60-.012, z) for z in np.linspace(.86, -1.02, 30)]; tubes('Piping', [(E, .022)], 'gold', C_, 8); rivets([(s_*(.56+.12*z), -.61, z) for z in (.50, .12, -.26)], [(0, -1, 0)]*3, .058, 'gold', C_)
    sh = rbox('Epaulette', (.40, .30, .045), 'coat', C_, (s_*1.12, 0, 1.10), .03, rot_=(0, s_*10, 0)); rim(.40, .30, .02, .020, 'gold', sh, m=80); rivets([(s_*1.12+s_*.22, 0, 1.13)], [(0, 0, 1)], .07, 'gold', C_)
rbox('Belt', (1.03, .54, .10), 'leather', C_, (0, 0, -.90), .03); rbox('Buckle', (.17, .03, .13), 'steel', C_, (0, -.565, -.90), .03); tubes('Belt chain', [([(x, -.60-.03*cos(x*3), -1.0-.13*cos((x-.52)/.36*pi/2)) for x in np.linspace(.18, .86, 40)], .020)], 'gold', C_, 6); rbox('Belt2', (1.06, .565, .055), 'leather', C_, (0, 0, -.68), .02, rot_=(0, 7, 0))
z_ = [(-.10, .30), (.12, .30), (.0, .06), (.14, .06), (-.10, -.34), (.02, -.04), (-.12, -.04)]; o = mesh('Mark', [(x, -.512, zz) for x, zz in z_], [(0, 1, 2), (0, 2, 5, 6), (2, 3, 4), (2, 4, 5)], 'seam', C_, False); o.scale = (1.15, 1.01, 1.15); o.location = (0, 0, .12)
ST = lambda pts, par, mat='thread', r=.0055, n=.042: tubes('Stitch', [([tuple(np.array(a)+(np.array(b)-np.array(a))*t0), tuple(np.array(a)+(np.array(b)-np.array(a))*min(1, t0+.6*n/np.linalg.norm(np.array(b)-np.array(a))))], r) for a, b in zip(pts[:-1], pts[1:]) for t0 in np.arange(0, 1, n/np.linalg.norm(np.array(b)-np.array(a)))], mat, par, 5)
cloth('thread', (.30, .27, .42), weave=200)
def braid(pts, r=.013, t=60, mat='gold', par=None):
    P_ = spline(pts, 160); n = len(P_); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]; tubes('Braid', [(np.stack([P_[:, 0]+r*.8*np.cos(L*t+k_*2.094), P_[:, 1]-r*.8*np.abs(np.sin(L*t+k_*2.094))*.7, P_[:, 2]+r*.8*np.sin(L*t+k_*2.094)], 1), r*.72) for k_ in range(3)], mat, par, 6)
for s_ in (-1, 1):
    for z in (.50, .12, -.26):   # frogging: braid from the button out to a trefoil
        x0 = .56+.12*z; braid([(s_*x0, -.612, z), (s_*(x0+.14), -.612, z+.012), (s_*(x0+.26), -.610, z+.055), (s_*(x0+.335), -.604, z+.030), (s_*(x0+.30), -.606, z-.030), (s_*(x0+.20), -.612, z-.045), (s_*(x0+.08), -.612, z-.020), (s_*x0, -.612, z)], .011, 70, 'gold', C_)
    ST([(s_*(.41+.12*z), -.602, z) for z in (.84, .1, -.62)], C_); ST([(s_*.92, -.592, z) for z in (.80, -.62)], C_)
    fr = [([(s_*1.12+x, -.31, 1.08), (s_*1.12+x, -.33, 1.00), (s_*1.12+x+.004, -.325, .88)], .0075) for x in np.linspace(-.37, .37, 44)]; tubes('Fringe', fr, 'gold', C_, 6)
for dz, x1 in ((0, 0), (.13, .05)): braid([(-.98, -.40, 1.10), (-.95, -.60, .95-dz*.4), (-.80, -.64, .48-dz), (-.56, -.645, .30-dz), (-.40-x1, -.64, .36-dz*.3), (-.36, -.62, .62)], .017, 46, 'gold', C_)
tubes('Tag', [([(-.95, -.64, .72), (-.95, -.645, .46)], [.012, .026])], 'steel', C_, 8)
for i in (0, 1):   # storm bracers and steel knuckles
    l, h = P.lo[i], P.ha[i]; [rim(.462, .462, z, r, 'steel', l) for z, r in ((-.30, .020), (-.72, .020))]; [rim(.458, .458, z, .012, 'seam', l) for z in (-.40, -.51, -.62)]
    for a in range(4): e = empty('Side', (0, 0, -.51), (0, 0, 90*a), l); rbox('Bar', (.045, .030, .235), 'steel', e, (-.24, -.462, 0), .015); rbox('Bar', (.045, .030, .235), 'steel', e, (.24, -.462, 0), .015); rivets([(x, -.492, z) for x in (-.24, .24) for z in (-.17, .17)], [(0, -1, 0)]*4, .020, 'gold', e)
    [rbox('Knuckle', (.076, .070, .070), 'gold', h, ((-.285+.19*j)*(1 if i else -1), -.40, .02), .03) for j in range(4)]
def tail(s_):
    def f(u, v):
        a = -.25+u*1.25; x, y = rrect(np.array([(a if s_ > 0 else .5-a)*.5+(.0 if s_ > 0 else 0)]), 1.08, .58); x, y = float(x[0]), float(y[0]); w = v**1.35; fl = .16*w*sin(u*15+v*3.5+s_)+.05*w*sin(u*37+v*6); L = 2.55-.5*abs(sin(u*2.4)); return (x*(1+.35*w)+1.55*w*v+fl*.6+s_*.25*w, y*(1+.7*w)+1.05*w+fl, -.98-L*v*(1-.30*v)+.35*v*v*sin(u*5+1))
    return f
for s_ in (1, -1): drape('Tail', tail(s_), 150, 110, 'coat', C_, .02); o = drape('Tail lining', tail(s_), 150, 110, 'lining', C_, .006); o.scale = (.985, .975, .998)
# ---- pants kit, knee pads, straps
for s_, t, l in ((-1, P.th[0], P.sh[0]), (1, P.th[1], P.sh[1])):
    rbox('Strap', (.50, .50, .045), 'leather', t, (0, 0, -.42), .02); rbox('Strap', (.50, .50, .045), 'leather', t, (0, 0, -.62), .02); rbox('Clip', (.08, .02, .06), 'steel', t, (0, -.515, -.42), .012); rbox('Pocket', (.10, .30, .26), 'pants', t, (s_*.50, 0, -.50), .06); o = sculpt('Knee', lambda p: (lambda d: su(d, np.maximum(d-.03, np.abs(np.abs(p[..., 2])-.20)-.035), .012))(box(p, (0, .1, 0), (.36, .20, .34), .12)+.10*np.abs(p[..., 2])**1.5), (-.5, -.4, -.45), (.5, .4, .45), .013, 'leather', l); o.location = (0, -.44, .02); rivets([(a, -.55, b+.02) for a in (-.25, .25) for b in (-.2, .2)], [(0, -1, 0)]*4, .03, 'steel', l)
for i in (0, 1): rbox('Cuff', (.425, .425, .13), 'leather', P.lo[i], (0, 0, -.86), .06); rim(.43, .43, -.76, .014, 'gold', P.lo[i], m=80)
bpy.context.view_layer.update()
hR = P.ha[1].matrix_world.translation.copy(); hL = P.ha[0].matrix_world.translation.copy()
# ---- lightning: a spear caught in the raised fist, arcs over the body and to the ground
B = bolt(hR+V((.25, 0, .1)), hR+V((-1.0, 3.2, 4.4)), 11, .055, .20, 3, .20, 1.5)+bolt(hR+V((-.2, 0, -.05)), hR+V((-1.35, -.55, -1.5)), 23, .030, .22, 2, .3, .2)+bolt(hR, hR+V((1.7, .2, -1.1)), 31, .022, .25, 2, .3, .04)
B += bolt(hL, (-2.9, -.9, .10), 5, .030, .25, 3, .25, .6)+bolt(hL, (-1.3, -1.6, .05), 6, .020, .28, 2, .3, .5)+bolt(hL+V((-.1, 0, .2)), hL+V((-1.6, .2, 1.3)), 9, .018, .28, 2, .3, .04)
tubes('Bolts', [(a, b) for a, b in B], 'bolt', None, 6); B2 = []
for i, (a, b) in enumerate((((-.9, -.8, 3.9), (.6, -.8, 4.6)), ((1.4, -.6, 4.9), (.7, -.5, 6.2)), ((-1.2, -.5, .6), (.4, -.9, 1.6)))): B2 += bolt(a, b, 40+i, .010, .3, 1, .3, .3)
tubes('Arcs', B2, 'bolt2', None, 5)
for p, e, c in ((hR+V((0, -.75, .35)), 260, (.62, .52, 1)), (hL+V((-.2, -.7, -.1)), 130, (.58, .46, 1)), (V((-2.6, -1.2, .5)), 60, (.6, .5, 1))): point('Bolt light', p, e, c, .12)
# ---- broken ground and lifted slabs
def chunk(name, loc, size, seed, flat=.35, spin=(0, 0, 0)):
    g = np.random.default_rng(seed); nn = g.normal(size=(13, 3)); nn /= np.linalg.norm(nn, axis=1)[:, None]; nn[:, 2] *= 1.; dd = g.uniform(.62, 1.0, 13); dd[np.abs(nn[:, 2]) > .8] *= flat
    def f(p): d = np.maximum.reduce([p@nn[i]-dd[i] for i in range(13)]); d = np.maximum(d, np.abs(p[..., 2])-flat); return d+np.abs(fnoise(p, 3.5, seed, 3))*.07
    o = sculpt(name, f, (-1.35, -1.35, -.7), (1.35, 1.35, .7), .045 if size < .3 else .028, 'slab', None, smooth=False); o.scale = (size,)*3; o.location = loc; o.rotation_euler = [D(a) for a in spin]; return o
for i, (x, y, z, s) in enumerate(((-1.9, -.8, 1.3, .34), (2.15, -.6, 1.15, .42), (2.6, .8, 2.6, .36), (-2.6, 1.0, 2.9, .40), (1.35, -1.8, .75, .22), (-1.1, -2.0, .62, .18), (-2.35, -.2, 4.6, .20), (2.4, .3, 4.5, .17), (.35, -2.3, .5, .14), (3.0, -.4, 3.5, .13), (-1.7, -1.4, 2.1, .11), (1.9, -1.2, 2.0, .12), (-3.0, .4, 3.7, .14), (-.6, -1.9, 1.15, .09), (.9, -1.7, 1.55, .08))): chunk('Slab', (x, y, z), s, i+3, q.uniform(.3, .6), [q.uniform(-60, 60) for _ in range(3)])
def ground(p):
    r = np.hypot(p[..., 0], p[..., 1]+.1); c_ = fnoise(p*np.array([1, 1, 0], 'f4'), .85, 9, 3)*.30; w = np.abs(((np.arctan2(p[..., 1], p[..., 0])*4.5/pi+fnoise(p, 1.1, 3, 2)*1.2) % 1)-.5); crack = np.clip(1-w*r*1.3/.055, 0, 1)*np.clip(1.6-r*.16, 0, 1); step_ = np.floor((np.arctan2(p[..., 1], p[..., 0])*4.5/pi+fnoise(p, 1.1, 3, 2)*1.2))*1.7 % .23; return p[..., 2]-c_*.35-step_*np.clip(r*.45, 0, 1)*.75+crack*.45+.42*np.exp(-(r/1.0)**2)+np.abs(fnoise(p, 2.8, 1, 3))*.09
sculpt('Ground', ground, (-5.5, -8.4, -1.0), (5.5, 6.5, .75), .042, 'slab', None, smooth=False); mesh('Glow under', [(-1.9, -1.9, -.42), (1.9, -1.9, -.42), (1.9, 1.9, -.42), (-1.9, 1.9, -.42)], [(0, 1, 2, 3)], 'bolt2')
g = np.random.default_rng(8); X = []; gv = [(-1, -.8, -.6), (1, -.7, -.5), (.6, .9, -.6), (-.7, .8, -.5), (0, 0, .8), (.2, -.1, -1)]; gf = [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (1, 0, 5), (2, 1, 5), (3, 2, 5), (0, 3, 5)]
for _ in range(260): a, r = g.uniform(0, 2*pi), g.uniform(.6, 3.6); X.append(np.column_stack([np.array(Euler(g.uniform(0, 6.3, 3)).to_matrix())*g.uniform(.010, .042)*(1 if g.random() > .08 else 2), (r*cos(a)+.55*np.sign(cos(a)), r*sin(a)*.8-.3, g.random()**1.7*6.2)]))
stamp('Grit', gv, gf, np.array(X), 'slab', smooth=False)
rn = [([(x, y, z), (x-.03, y, z-l)], .0022) for x, y, z, l in zip(g.uniform(-3.4, 3.4, 260), g.uniform(-5, 3, 260), g.uniform(0, 8, 260), g.uniform(.18, .5, 260))]; tubes('Rain', rn, 'rain', None, 4)
# ---- storm sky: billowed cloud lit from the strike
k = emit('sky', (1, 1, 1), 1); em = [n for n in k.t.nodes if n.type == 'EMISSION'][0]; co = k.coord(); sp = k.n('SeparateXYZ'); k.l(co, sp.inputs[0])
def bil(sc, off): 
    o = 0
    for i in range(5): mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (sc*2**i,)*3; mp.inputs['Location'].default_value = (off+i*3.1, 0, i*1.7); k.l(wv.outputs[0], mp.inputs[0]); x = k.math('MULTIPLY', k.math('ABSOLUTE', k.math('SUBTRACT', k.noise(1, 1, mp.outputs[0]), .5)), 2.*.54**i); o = x if i == 0 else k.math('ADD', o, x)
    return o
wn = k.n('TexNoise'); wn.inputs['Scale'].default_value = .10; k.l(co, wn.inputs['Vector']); sc_ = k.n('VectorMath', operation='SCALE'); sc_.inputs['Scale'].default_value = 4.; k.l(wn.outputs['Color'], sc_.inputs[0]); wv = k.n('VectorMath', operation='ADD'); k.l(co, wv.inputs[0]); k.l(sc_.outputs[0], wv.inputs[1]); h = bil(.16, 0); h2 = bil(.16, .16); lit = k.ramp(k.math('SUBTRACT', h, h2), -.22, .30); dx = k.math('SUBTRACT', sp.outputs[0], 2.6); dz = k.math('SUBTRACT', sp.outputs[2], 14.5); r1 = k.math('SQRT', k.math('ADD', k.math('MULTIPLY', dx, dx), k.math('MULTIPLY', dz, dz))); gl = k.ramp(r1, 13, 0); dark = k.mix(lit, (.0015, .0015, .005), (.022, .020, .050)); hot = k.mix(lit, (.016, .010, .050), (.42, .34, .86)); c = k.mix(gl, dark, hot); c = k.mix(k.math('MULTIPLY', k.ramp(h, .28, .10), gl), c, (.7, .58, 1.25)); hz = k.ramp(sp.outputs[2], 7, -1); c = k.mix(k.math('MULTIPLY', hz, .7), c, (.018, .015, .045)); k.l(c, em.inputs[0]); mesh('Sky', [(-40, 22, -12), (40, 22, -12), (40, 22, 45), (-40, 22, 45)], [(0, 1, 2, 3)], 'sky', None, False); emit('farbolt', (.75, .65, 1), 9); tubes('Far bolts', bolt((-6.2, 13, 26), (-4.4, 13, .3), 71, .034, .12, 3, .2, .6)+bolt((7.2, 13, 26), (5.4, 13, .3), 77, .028, .12, 3, .2, .5), 'farbolt', None, 5)
world((.10, .09, .17), .20); lamp('Rim L', (-5, 4.5, 6), (0, 0, 3.5), 1.4, 1500, (.55, .42, 1)); lamp('Rim R', (5, 4, 4.5), (0, 0, 3), 1.4, 1100, (.48, .55, 1)); lamp('Key', (3.2, -6.2, 7.5), (0, 0, 4), 1.3, 760, (.86, .82, 1)); lamp('Face', (-2.2, -6.5, 3.6), (0, 0, 4.6), 1.6, 130, (1, .86, .78))
camera((.55, -13.5, .85), (.22, 0, 3.50), 53, roll=-3, fstop=2.8, focus=(0, -.5, 4.6)); shoot()
