"""3 AM: a sleepless kid whose head opens like a toy box, with a whole game world inside"""
import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py', 'flora.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(33); npa = np.array; K = 5.
X_, Y_, Z_ = (lambda p: p[..., 0]), (lambda p: p[..., 1]), (lambda p: p[..., 2])
def toy(name, c, r=.45, var=.25, bump_=.15, sc=6):
    k = pbr(name, c, r, 0, .45, coat=.1); n = k.noise(sc, 6, rough=.65); e = k.mix(k.ramp(n, .3, .7), c, tuple(x*(1-var*1.6) for x in c)); e = k.mix(k.math('MULTIPLY', cavity(k, .12, .4, .95), .65), e, tuple(x*.15 for x in c)); k.l(e, k.b.inputs['Base Color']); k.l(k.bump(k.noise(sc*5, 5), bump_, .02), k.b.inputs['Normal']); return k
def knit(name, c, d, sc=9.):
    # rows of small V stitches: two slanted sine bands folded about each column
    k = pbr(name, c, .92, 0, .15, sheen=.6); sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); m = k.math; wob = m('MULTIPLY', k.noise(1.2, 3), .25); x = m('MULTIPLY', m('ADD', sp.outputs[0], wob), sc); fx = m('ABSOLUTE', m('SUBTRACT', m('FRACT', x), .5)); z = m('ADD', m('MULTIPLY', m('ADD', sp.outputs[2], wob), sc*1.25), m('MULTIPLY', fx, -1.5)); w = m('ABSOLUTE', m('SUBTRACT', m('FRACT', z), .5)); st = m('MULTIPLY', m('SUBTRACT', 1, m('POWER', m('MULTIPLY', w, 2), 2.)), k.ramp(m('MINIMUM', fx, m('SUBTRACT', .5, fx)), .0, .14)); fz = k.noise(70, 3, rough=.8); e = k.mix(st, d, c); e = k.mix(m('MULTIPLY', k.ramp(k.noise(.7, 5), .35, .7), .25), e, tuple(v*.6 for v in c)); k.l(e, k.b.inputs['Base Color']); k.l(k.bump(m('ADD', st, m('MULTIPLY', fz, .35)), .9, .05), k.b.inputs['Normal']); return k
skinmat('skin', (.62, .37, .25)); pbr('cutskin', (.72, .30, .24), .5, sub=.2); knit('hood', (.95, .56, .11), (.50, .24, .04)); cloth('hood2', (.60, .33, .06), (.36, .18, .03), weave=22, r=.9, sheen=.5); hairmat('hair', (.016, .012, .016), (.07, .045, .06), .32); facemats((.07, .05, .04)); metal('brass', (.82, .55, .18), scale=3, r=.24, wear=.3)
pbr('tired', (.30, .13, .17), .6); toy('grass', (.16, .34, .055), .8, .5, .6, 9); toy('rock', (.30, .27, .28), .8, .5, .8, 4); toy('sand', (.72, .56, .32), .8); toy('stonew', (.62, .59, .55), .7, .3, .5, 12); toy('roof', (.62, .07, .09), .5); toy('roofb', (.07, .18, .52), .5); toy('wood', (.26, .13, .06), .7, .4, .5, 14); toy('leafa', (.06, .24, .09), .7, .5, .6, 14); toy('leafb', (.72, .20, .26), .7, .4, .6, 14); toy('leafc', (.13, .33, .06), .7, .5, .6, 14); toy('snow', (.86, .88, .92), .6, .1); toy('red', (.75, .05, .04)); toy('blue', (.04, .20, .68)); toy('teal', (.02, .42, .42)); toy('yel', (.90, .56, .05)); toy('whitep', (.85, .84, .80)); toy('dark', (.03, .03, .04)); toy('purp', (.30, .10, .52)); toy('volc', (.10, .065, .07), .85, .5, .9, 7); pbr('chrome', (.75, .77, .82), .16, 1.); toy('phone', (.055, .055, .07), .35, .1, .05); toy('phone2', (.55, .12, .62), .3, .1, .05)
cloth('thread', (.10, .045, .16), (.05, .02, .09), weave=40, r=.7); emit('lava', (1., .20, .02), 9.); emit('win', (1., .62, .20), 9.); emit('star', (1., .90, .66), 7.); emit('moon', (1., .84, .52), 3.2); emit('beam', (.35, 1., .60), 5.); emit('flame', (1., .50, .10), 12.); emit('cy', (.15, .8, 1.), 6.)
k = pbr('water', (.03, .30, .44), .07, 0, .6, coat=.6); n = k.noise(2.2, 6, rough=.6); k.l(k.mix(k.ramp(n, .42, .66), (.015, .20, .36), (.12, .55, .62)), k.b.inputs['Base Color']); k.l(k.bump(k.noise(5, 4), .25, .04), k.b.inputs['Normal']); pbr('foam', (.88, .94, .95), .5, sub=.2)
k = pbr('night', (.03, .03, .12), .75, 0, .2); sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); n = k.noise(.55, 7, rough=.62); c = k.mix(k.ramp(n, .40, .72), (.012, .016, .085), (.17, .055, .30)); c = k.mix(k.ramp(k.noise(.9, 7, rough=.6), .56, .80), c, (.04, .24, .42)); k.l(c, k.b.inputs['Base Color']); k.l(c, k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = .55
# ---------------------------------------------------------------- the head: a box with a hinged lid
CUT = 1.25
def skull(p): p_ = p/K; return K*su(box(p_, (0, 0, 0), (.60, .59, .60), .20), ell(p_, (0, -.50, -.36), (.30, .16, .20)), .12)
low = lambda p: np.maximum(su(-(-skull(p)), -10, .01) if False else np.maximum(skull(p), Z_(p)-CUT), -box(p, (0, 0, 2.2), (2.62, 2.57, 1.55), .55))
sculpt('Head', low, (-3.3, -3.9, -3.3), (3.3, 3.3, 1.5), .045, 'skin'); t = np.linspace(0, 1, 200); x, y = rrect(t, 2.98, 2.93, 6.)
def ring(hx, hy, z, r, m, par=None, n=7.): x, y = rrect(np.linspace(0, 1, 260), hx, hy, n); return tubes('Ring', [(np.stack([x, y, 0*x+z], 1), r)], m, par, 12)
ring(2.80, 2.75, CUT+.0, .13, 'brass'); LID = empty('Lid', (0, 2.98, CUT+.05), (-97, 0, 0)); LO = empty('LidO', (0, -2.98, -CUT-.05), (0, 0, 0), LID)
lid = lambda p: np.maximum(np.maximum(skull(p), CUT+.1-Z_(p)), -box(p, (0, 0, .4), (2.62, 2.57, 2.15), .7)); sculpt('LidShell', lid, (-3.3, -3.3, 1.0), (3.3, 3.3, 3.3), .045, 'skin', LO); ring(2.80, 2.75, CUT+.12, .13, 'brass', LO)
sculpt('Sky', lambda p: np.maximum(np.maximum(box(p, (0, 0, .4), (2.63, 2.58, 2.16), .7), CUT+.12-Z_(p)), -box(p, (0, 0, .4), (2.58, 2.53, 2.10), .7)), (-2.8, -2.8, 1.2), (2.8, 2.8, 2.7), .04, 'night', LO)
for s in (-1.7, 0, 1.7): rbox('Hinge', (.42, .10, .30), 'brass', None, (s, 3.02, CUT-.1), .05); tubes('Pin', [([(s-.45, 3.05, CUT+.06), (s+.45, 3.05, CUT+.06)], .11)], 'brass', None, 16)
st = []; [st.append((q.uniform(-2.2, 2.2), q.uniform(-2.2, 2.0), 2.46)) for _ in range(150)]; rivets(st, [(0, 0, -1)]*150, .017, 'star', LO); rivets(q.sample(st, 24), [(0, 0, -1)]*24, .038, 'star', LO)
for c_ in (((-1.9, -1.7), (-1.35, -1.95), (-.85, -1.6), (-.35, -1.9), (.1, -1.5)), ((1.15, .3), (1.6, -.1), (2.05, .35), (1.7, .8), (1.15, .3))): tubes('Constellation', [([(a, b, 2.45) for a, b in c_], .010)], 'star', LO, 6); rivets([(a, b, 2.45) for a, b in c_], [(0, 0, -1)]*len(c_), .055, 'star', LO)
# face
F = empty('Face', (0, 0, 0)); F.scale = (K,)*3; ez = -.055; eyes(F, 'iris', tilt=-.10, z=ez, h=.120, w=.120, brow='hair', brow_tilt=-.12); mouth(F, z=-.375, w=.07, bend=-.012, t=.010)
for s in (-1, 1):
    pl = [(s*.235+a_, ez+b_) for a_, b_ in ((-.15, -.005), (.15, -.005), (.15, .085), (-.15, .085))]; plate_on_face('Eyelid', pl, 'skin', F, d=.0145); tubes('Lash', [([(s*.235+a_, -.6115, ez-.005) for a_ in np.linspace(-.15, .15, 14)], .009)], 'lash', F, 8)
    for j, (w_, z_) in enumerate(((.115, -.165), (.085, -.205))): tubes('Bag', [([(s*.235+a_, -.598, ez+z_+.045*(a_/w_)**2) for a_ in np.linspace(-w_, w_, 20)], .0045-.001*j)], 'tired', F, 8)
    plate_on_face('Ear', [(0, 0)]*3, 'skin', F) if False else None; o = sculpt('EarS', lambda p: su(ell(p, (0, 0, 0), (.05, .10, .14)), ell(p, (.02, .02, -.08), (.05, .07, .08)), .03), (-.12, -.16, -.22), (.12, .16, .2), .008, 'skin', F); o.location = (s*.615, .02, -.06)
# hair: a crown of spikes on the lid, sideburns below the cut
LH = empty('LidHair', (0, 0, 0), (0, 0, 0), LO); LH.scale = (K,)*3; g = rnd(7); Lk = []
sculpt('Scalp', lambda p: np.maximum(np.maximum(box(p, (0, .0, .02), (.632, .622, .625), .21), -(Z_(p)-.285)), -box(p, (0, 0, .0), (.592, .582, .592), .19)), (-.75, -.75, .2), (.75, .75, .75), .014, 'hair', LH)
for i in range(330):
    a = g.uniform(0, 2*pi); e = g.random()**.5*1.45; x, y, z = sin(a)*sin(e), -cos(a)*sin(e), cos(e); p = (np.clip(x*.95, -.60, .60), np.clip(y*.95, -.58, .60), max(.34, .60*z**.5 if z > 0 else .34)); d = (x*1.0+.15*x, y*1.0, z*.55-.12); Lk.append(shard(p, d, g.uniform(.24, .46), g.uniform(.022, .070), .022, g.uniform(-.5, .5), (cos(a), sin(a), g.uniform(-.3, .3)), g=(0, 0, -.35)))
for i in range(90): x = -.60+1.2*(i+.5)/90+g.uniform(-.02, .02); Lk.append(shard((x, -.58, .33), (x*.5+g.uniform(-.25, .25), -1, .10), g.uniform(.18, .40), g.uniform(.022, .060), .020, g.uniform(-.4, .4), (1, 0, 0), g=(0, 0, -.7)))
for s in (-1, 1): [Lk.append(shard((s*.60, y_, .33), (s*1, g.uniform(-.3, .3), .05), g.uniform(.18, .36), g.uniform(.022, .060), .02, g.uniform(-.4, .4), (0, 1, 0), g=(0, 0, -.8))) for y_ in np.linspace(-.55, .55, 44)]
locks('HairLid', Lk, 'hair', LH); Lk = []
for s in (-1, 1):
    for i in range(46): y_ = -.42+.9*i/45; Lk.append(shard((s*.595, y_, .225), (s*.22, -.12, -1), g.uniform(.16, .30)*(1 if y_ > -.25 else 1.25), g.uniform(.022, .055), .020, g.uniform(-.3, .3), (0, 1, 0), g=(0, 0, -.3)))
locks('Sideburn', Lk, 'hair', F)
# ---------------------------------------------------------------- the world inside
def hgt(x, y):
    h = 1.10+.22*np.sin(x*1.3+.6)*np.cos(y*1.1)+.12*np.sin(x*2.9+y*2.1); r = lambda cx, cy, s_: np.exp(-((x-cx)**2+(y-cy)**2)/s_**2)
    h = h+1.25*r(1.35, .75, .95)+.55*r(-1.5, 1.4, 1.1)-1.15*r(-1.15, -1.35, .95)-.8*r(-1.55, -2.3, .62); return h
def ground(p): h = hgt(X_(p), Y_(p)); d = (Z_(p)-h-.05*fnoise(p, 2.4, 3, 4))*.7; return np.maximum(d, box(p, (0, 0, 1.6), (2.66, 2.61, 2.2), .55))
sculpt('Ground', ground, (-2.7, -2.7, .0), (2.7, 2.7, 3.2), .036, 'grass'); WLV = .78
mesh('Lake', [(-2.6, -2.55, WLV), (.6, -2.55, WLV), (.6, .4, WLV), (-2.6, .4, WLV)], [(0, 1, 2, 3)], 'water', None, False)
def H(x, y): return float(hgt(npa(x, 'f4'), npa(y, 'f4')))
# water spills over the rim and runs down his face
C = spline([(-1.72, -1.7, WLV+.02), (-1.76, -2.5, 1.16), (-1.80, -2.86, 1.42), (-1.84, -3.14, 1.02), (-1.86, -3.10, .2), (-1.90, -3.08, -.7), (-1.93, -3.08, -1.45)], 200); tt = np.linspace(0, 1, 200); R = .33*(1-.45*tt)+.010*np.sin(tt*34); R[-14:] *= np.sqrt(np.linspace(1, .02, 14)); tube('Fall', C, R, 'water', None, 28, prof=lambda t_, a_: (.42+.58*np.abs(np.sin(a_)))*(1+.05*np.sin(a_*7+t_*14)))
[tubes('FoamL', [(C[i:i+n_]+npa([dx, -.17, 0]), .020*np.sin(np.linspace(.1, 3.0, n_)))], 'foam', None, 8) for dx, i, n_ in ((-.13, 60, 70), (.08, 75, 90), (.17, 58, 50), (-.03, 110, 60), (-.19, 100, 40))]
for x, z, r in ((-1.98, -1.86, .13), (-1.72, -1.78, .07), (-2.0, -2.3, .09)): o = sculpt('Drop', lambda p: su(ell(p, (0, 0, 0), (1, .75, 1)), cap(p, (0, 0, .4), (0, .1, 1.7), .55, .05), .4), (-1.3, -1.2, -1.3), (1.3, 1.2, 2), .08, 'water'); o.location = (x, -3.06, z); o.scale = (r,)*3
rivets([(-1.8+q.gauss(0, .24), -2.8+q.gauss(0, .14), 1.40+q.gauss(0, .07)) for _ in range(70)], [(0, -.4, 1)]*70, .045, 'foam', None); rivets([(-1.78+q.gauss(0, .33), -2.3+q.gauss(0, .1), WLV+.0) for _ in range(40)], [(0, 0, 1)]*40, .05, 'foam', None)
def cone(r, h, loc): bpy.ops.mesh.primitive_cone_add(vertices=9, radius1=r, depth=h, location=loc, rotation=(0, 0, q.uniform(0, 3))); bpy.context.object.data.materials.append(M['leafa'])
def tree(x, y, s, kind):
    z = H(x, y)-.03; tubes('Trunk', [([(x, y, z), (x+.02, y, z+.30*s)], [.045*s, .03*s])], 'wood', None, 8)
    if kind == 'p': [cone(r*s, .30*s, (x, y, z+zz*s)) for r, zz in ((.24, .34), (.19, .52), (.13, .68))]
    else: [setattr(sph(r*s, (x+dx*s, y+dy*s, z+dz*s), kind), 'name', 'Leaf') for r, dx, dy, dz in ((.20, 0, 0, .46), (.14, .13, .03, .38), (.14, -.12, -.04, .40), (.12, .02, -.10, .56))]
def sph(r, loc, m): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=r, location=loc); o = bpy.context.object; o.data.materials.append(M[m]); return o
def castle(cx, cy):
    z = H(cx, cy)-.10; e = empty('Castle', (cx, cy, z), (0, 0, 16))
    def tower(x, y, r, h, roof, rh=.55):
        n_ = 14; tube('Tower', [(x, y, 0), (x, y, h*.5), (x, y, h-.12), (x, y, h-.10), (x, y, h)], [r*1.06, r, r, r*1.22, r*1.22], 'stonew', e, n_); bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=r*1.42, depth=rh, location=(x, y, h+rh/2)); o = bpy.context.object; o.data.materials.append(M[roof]); o.parent = e; tubes('Pole', [([(x, y, h+rh-.05), (x, y, h+rh+.24)], .012)], 'brass', e, 6); mesh('Flag', [(x, y, h+rh+.23), (x+.22, y-.03, h+rh+.17), (x, y, h+rh+.10)], [(0, 1, 2)], 'yel', e, False)
        for i, a in enumerate((-1.9, -1.2)): rbox('W', (r*.16, .02, .062), 'win', e, (x+cos(a)*r*1.0, y+sin(a)*r*1.0, h*(.42+.28*i)), .01, 2, rot_=(0, 0, math.degrees(a)+90))
    rbox('Keep', (.42, .34, .55), 'stonew', e, (0, 0, .55), .02); [rbox('Merlon', (.05, .05, .06), 'stonew', e, (x, y, 1.14), .01, 2) for x in np.linspace(-.38, .38, 5) for y in (-.31, .31)]; rbox('Gate', (.13, .03, .20), 'wood', e, (0, -.345, .28), .03); [rbox('W', (.05, .02, .08), 'win', e, (x, -.345, .80), .01, 2) for x in (-.22, 0, .22)]
    tower(-.52, -.32, .20, 1.10, 'roofb'); tower(.52, -.32, .20, 1.25, 'roofb'); tower(-.40, .34, .19, 1.55, 'roof'); tower(.42, .34, .21, 1.75, 'roof', .65); tower(0, .10, .24, 2.0, 'roofb', .75)
castle(1.38, .78)
# volcano with lit crater and lava streams
vz = H(-1.5, 1.45)-.2; ca = np.linspace(0, 2*pi, 60)
o = sculpt('Volcano', lambda p: np.maximum((np.hypot(X_(p), Y_(p))-(.20+.95*np.clip(1-Z_(p)/1.5, 0, 1)**1.5)+.05*fnoise(p, 3, 4, 3)+.03*np.sin(np.arctan2(Y_(p), X_(p))*9))*.6, np.maximum(Z_(p)-1.42, -np.maximum(np.hypot(X_(p), Y_(p))-.17, 1.2-Z_(p)))), (-1.4, -1.4, -.1), (1.4, 1.4, 1.6), .03, 'volc'); o.location = (-1.5, 1.45, vz)
o = sph(.18, (-1.5, 1.45, vz+1.28), 'lava'); o.scale = (1, 1, .4); tubes('Lavas', [(spline([(-1.5+cos(a)*r, 1.45+sin(a)*r+.0, vz+z) for a, r, z in ((a0, .17, 1.42), (a0+.1, .27, 1.18), (a0-.15, .42, .82), (a0+.1, .64, .46), (a0+.0, .88, .18))], 40), .055*(1-.4*np.linspace(0, 1, 40))) for a0 in (-1.9, -1.1, -2.7)], 'lava', None, 10); [sph(q.uniform(.02, .05), (-1.5+q.gauss(0, .22), 1.45+q.gauss(0, .1), vz+1.5+abs(q.gauss(0, .38))), 'lava') for _ in range(16)]
for x, y, s, kd in ((.45, -.5, 1., 'p'), (.75, -.75, .85, 'leafb'), (.2, -.95, .9, 'leafc'), (1.0, -1.15, 1.05, 'p'), (1.45, -.9, 1., 'leafc'), (2.05, -.75, 1.05, 'p'), (2.25, -.2, .9, 'leafb'), (.1, .5, 1., 'p'), (.35, .95, 1.1, 'p'), (-.25, 1.05, .9, 'leafc'), (2.2, .4, 1., 'p'), (.6, -1.75, .8, 'leafb'), (2.25, -1.6, .95, 'p'), (1.9, -1.35, .9, 'leafc'), (-.35, .45, .85, 'leafb'), (-2.2, .5, .9, 'p'), (-1.85, .25, .75, 'leafc'), (.0, 1.8, 1.2, 'p'), (.7, 1.9, 1.2, 'p'), (-.5, 1.9, 1.1, 'p')): tree(x, y, s*1.05, kd)
def guy(loc, m, pants='dark', s=.17, rz=0, sit=False, arms=(20, -20), sword=None, hat=None):
    e = empty('Guy', loc, (0, 0, rz)); e.scale = (s,)*3; b = -.0 if sit else 1.; rbox('T', (.5, .25, .5), m, e, (0, 0, b+.5), .06, 2); rbox('Hd', (.31, .30, .30), 'yel' if hat != 'red' else 'yel', e, (0, 0, b+1.33), .09, 3)
    for i, sg in enumerate((-1, 1)):
        rbox('L', (.24, .25, .5), pants, e, (sg*.25, -.5 if sit else 0, 0 if sit else .5), .05, 2, rot_=((90 if sit else 0), 0, 0)); a = empty('A', (sg*.74, 0, b+.88), (arms[i], 0, 0), e); rbox('Ar', (.23, .24, .5), m, a, (0, 0, -.40), .05, 2); rbox('Hn', (.22, .23, .12), 'yel', a, (0, 0, -.98), .05, 2)
        if sword and i == 1: rbox('Sw', (.05, .75, .11), sword, a, (0, -.85, -1.0), .02, 2); rbox('Gd', (.12, .06, .26), 'brass', a, (0, -.18, -1.0), .02, 2)
        rbox('Ey', (.045, .02, .085), 'dark', e, (sg*.12, -.30, b+1.36), .01, 2)
    if hat: rbox('Hat', (.35, .34, .14), hat, e, (0, 0, b+1.62), .06, 2); rbox('Brim', (.35, .52, .04), hat, e, (0, -.12, b+1.50), .03, 2)
    return e
# lake life: ship and a sea serpent
S_ = empty('Ship', (-1.35, -.92, WLV-.02), (0, 0, 28)); S_.scale = (.62,)*3; sculpt('Hull', lambda p: np.maximum(np.maximum(ell(p, (0, 0, .28), (.82, .28, .40)), Z_(p)-.26-.22*X_(p)**2), -np.maximum(ell(p, (0, 0, .34), (.74, .21, .33)), .16-Z_(p))), (-.9, -.35, -.2), (.9, .35, .6), .016, 'wood', S_); tubes('Mast', [([(x, 0, .1), (x, 0, h)], .025) for x, h in ((-.05, 1.5), (.42, 1.1))], 'wood', S_, 8)
for x, z, w, h in ((-.05, .62, .40, .46), (-.05, 1.10, .28, .28), (.42, .55, .26, .36)): drape('Sail', lambda u, v: (x-.14*sin(pi*v)*sin(pi*u)*1.0-.02, (u-.5)*2*w*.9, z+v*h), 10, 10, 'whitep', S_, .012)
mesh('Pirate', [(-.05, 0, 1.50), (.22, .05, 1.42), (-.05, 0, 1.34)], [(0, 1, 2)], 'red', S_, False)
C = spline([(-.75, -1.95, .55), (-.62, -1.9, 1.0), (-.45, -1.85, 1.12), (-.30, -1.8, .95), (-.18, -1.72, .55), (.0, -1.62, .55), (.10, -1.55, .92), (.25, -1.5, .92), (.35, -1.45, .55)], 160); 
def srp(pts, r): tube('Serpent', pts, r, 'teal', None, 18); [mesh('Fin', [tuple(pts[i]+npa([0, 0, r_*.8])), tuple(pts[i]+npa([.03, 0, r_+.09])), tuple(pts[i+5]+npa([0, 0, r_*.8]))], [(0, 1, 2)], 'yel', None, False) for i in range(8, len(pts)-8, 7) for r_ in (float(np.mean(r)),)]
srp(spline([(-1.05, -2.0, .5), (-1.05, -2.0, 1.05), (-1.0, -2.05, 1.45), (-1.13, -2.18, 1.62)], 60), .105); o = sculpt('SHead', lambda p: su(ell(p, (0, 0, 0), (.13, .20, .11)), ell(p, (0, -.17, -.02), (.10, .13, .07)), .05), (-.2, -.4, -.2), (.2, .3, .2), .012, 'teal'); o.location = (-1.14, -2.28, 1.64); [sph(.028, (-1.14+s*.09, -2.37, 1.71), 'win') for s in (-1, 1)]; srp(spline([(-.80, -1.9, .5), (-.62, -1.85, 1.02), (-.40, -1.8, 1.02), (-.22, -1.75, .5)], 60), .10); srp(spline([(-.02, -1.7, .5), (.10, -1.65, .86), (.26, -1.6, .86), (.36, -1.55, .5)], 60), .075)
# roller coaster that leaves the head and loops back in
P_ = [(2.35, .1, 1.7), (2.55, -1.2, 1.95), (2.35, -2.45, 2.0), (1.35, -2.95, 2.05), (.55, -2.75, 1.85), (.15, -2.45, 2.25), (.38, -2.25, 3.05), (.95, -2.15, 3.35), (1.45, -2.2, 2.95), (1.40, -2.35, 2.25), (.75, -2.40, 1.75), (-.10, -2.30, 1.80), (-.60, -1.2, 2.35), (-.55, .2, 3.05), (.1, 1.5, 3.6), (1.4, 2.0, 3.9), (2.5, 1.4, 3.1), (2.45, .5, 2.0), (2.35, .1, 1.7)]; C = spline(P_, 700); T_ = np.gradient(C, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; cen = npa([.8, -2.3, 2.6]); up = np.tile(npa([0, 0, 1.]), (700, 1)); 
for i in range(700):
    w = math.exp(-(np.linalg.norm(C[i]-cen)/.95)**4); up[i] = (1-w)*up[i]+w*(cen-C[i])*1.6
B_ = np.cross(T_, up); B_ /= np.linalg.norm(B_, axis=1)[:, None]; U_ = np.cross(B_, T_); tubes('Rails', [(C+B_*.085, .020), (C-B_*.085, .020)], 'red', None, 8); tubes('Spine', [(C-U_*.09, .032)], 'red', None, 10); tubes('Ties', [([tuple(C[i]+B_[i]*.085), tuple(C[i]-U_[i]*.09), tuple(C[i]-B_[i]*.085)], .012) for i in range(0, 700, 7)], 'whitep', None, 6)
tubes('Posts', [([tuple(C[i]-U_[i]*.09), (C[i][0], C[i][1], H(C[i][0], C[i][1])-.1)], .022) for i in range(10, 700, 34) if abs(C[i][0]) < 2.4 and abs(C[i][1]) < 2.3], 'whitep', None, 8)
for n_, i in enumerate((262, 276, 290)):
    e = empty('Car', tuple(C[i]+U_[i]*.07)); e.matrix_world = Matrix.Translation(V(C[i]+U_[i]*.07))@Matrix(np.column_stack([B_[i], -T_[i], U_[i]]).tolist()).to_4x4(); rbox('Body', (.12, .155, .07), ('yel', 'blue', 'purp')[n_], e, (0, 0, .03), .03); a = guy((0, .02, .06), ('red', 'teal', 'whitep')[n_], s=.095, sit=True, arms=(170, 170)); a.parent = e
# tiny people
guy((-.42, -2.80, CUT+.13), 'red', 'blue', .21, 14, True, (-60, -75), None, 'blue'); tubes('Rod', [([(-.29, -3.02, 1.46), (.0, -3.9, 2.05)], [.014, .006])], 'wood', None, 6); tubes('Line', [([(.0, -3.9, 2.05), (.0, -3.9, -.55)], .006)], 'whitep', None, 4); o = sculpt('Fish', lambda p: su(ell(p, (0, 0, 0), (.09, .05, .17)), np.maximum(np.abs(Y_(p))-.02, cap(p, (0, 0, -.16), (0, 0, -.27), .02, .10)), .03), (-.2, -.1, -.4), (.2, .1, .25), .012, 'yel'); o.location = (.0, -3.9, -.75); o.scale = (1.25,)*3; [sph(.022, (s_*.045, -3.965, -.64), 'dark') for s_ in (-1, 1)]; mesh('Tail', [(0, -3.9, -1.0), (-.14, -3.92, -1.20), (.14, -3.92, -1.20)], [(0, 1, 2)], 'yel', None, False)
guy((.85, -2.80, CUT+.11), 'blue', 'dark', .20, 78, False, (-30, -80), 'cy'); guy((1.50, -2.82, CUT+.11), 'dark', 'red', .20, -78, False, (-20, -95), 'lava'); 
# rope ladder down his cheek with a climber
for s in (-1, 1): tubes('Rope', [([(2.44+s*.12, -2.86, CUT+.12), (2.44+s*.12, -3.06, CUT-.08), (2.44+s*.12, -3.03, -2.1)], .018)], 'whitep', None, 6)
[tubes('Rung', [([(2.31, -3.05, z), (2.57, -3.05, z)], .020)], 'wood', None, 6) for z in np.arange(-2.0, 1.1, .20)]; guy((2.44, -3.16, -.62), 'purp', 'dark', .21, 180, False, (150, 170), None, 'red')
# flying saucer taking a cow, rocket, planets on strings
U = empty('Ufo', (-.72, -.35, 4.15), (10, 8, 0)); tube('Saucer', [(0, 0, z) for z in (-.14, -.10, -.02, .02, .08, .14)], [.12, .34, .62, .62, .34, .22], 'chrome', U, 40); o = sph(.24, (0, 0, .12), 'cy'); o.parent = U; [setattr(sph(.040, (.50*cos(a), .50*sin(a), -.055), 'win'), 'parent', U) for a in np.linspace(0, 6.28, 13)[:-1]]
k = pbr('ray', (.3, 1., .6), .5); tr = k.n('BsdfTransparent'); em = k.n('Emission'); em.inputs[0].default_value = (.35, 1., .62, 1); em.inputs[1].default_value = 1.1; mx = k.n('MixShader'); mx.inputs[0].default_value = .16; k.l(tr.outputs[0], mx.inputs[1]); k.l(em.outputs[0], mx.inputs[2]); k.l(mx.outputs[0], k.out.inputs[0]); tube('Ray', [(-.74, -.35, 4.0), (-.72, -.30, 2.0)], [.12, .50], 'ray', None, 40)
W_ = empty('Cow', (-.70, -.35, 2.95), (20, 30, 40)); W_.scale = (.62,)*3; rbox('CB', (.30, .17, .17), 'whitep', W_, (0, 0, 0), .05); [rbox('Cp', (.10, .02, .08), 'dark', W_, (x, -.165, z), .02) for x, z in ((-.12, .05), (.12, -.03))]; rbox('CH', (.12, .11, .12), 'whitep', W_, (-.40, 0, .12), .04); rbox('CN', (.05, .09, .06), 'leafb', W_, (-.52, 0, .08), .03); [rbox('Cl', (.045, .045, .12), 'dark', W_, (x, y, -.26), .015) for x in (-.22, .22) for y in (-.11, .11)]
Rk = empty('Rocket', (-2.05, -.55, 5.05), (0, -20, 0)); tube('RB', [(0, 0, z) for z in np.linspace(-.45, .55, 24)], [.17*(1-max(0, (z-.05)/.5)**2)**.5*(1-.25*max(0, -z-.2))+.004 for z in np.linspace(-.45, .55, 24)], 'whitep', Rk, 28); tube('RN', [(0, 0, z) for z in np.linspace(.30, .56, 10)], [.175*(1-min(1, (z-.05)/.5)**2)**.5+.006 for z in np.linspace(.30, .549, 10)], 'red', Rk, 28); [mesh('Fin', [(cos(a)*.13, sin(a)*.13, -.10), (cos(a)*.36, sin(a)*.36, -.50), (cos(a)*.13, sin(a)*.13, -.42)], [(0, 1, 2)], 'red', Rk, False).modifiers.new('s', 'SOLIDIFY') for a in (.5, 2.6, 4.7)]; o = sph(.075, (0, -.15, .10), 'cy'); o.parent = Rk; tube('Flame', [(0, 0, z) for z in np.linspace(-.44, -1.05, 14)], [.12*sin(pi*(.35+.65*i/13))+.002 for i in range(14)], 'flame', Rk, 16)
for (x, y, z, r, m) in ((1.95, .2, 5.75, .30, 'leafb'), (.75, .6, 6.25, .19, 'teal'), (-.55, .8, 6.35, .13, 'yel')): sph(r, (x, y, z), m); bpy.context.object.modifiers.new('s', 'SUBSURF').levels = 2; tubes('String', [([(x, y, z+r), (x, y+.6, 7.35)], .008)], 'whitep', None, 4)
tubes('PlanetRing', [([(1.95+.50*cos(a), .2+.42*sin(a), 5.75+.17*cos(a)) for a in np.linspace(0, 2*pi, 80)], .028)], 'yel', None, 8); o = sculpt('Moon', lambda p: np.maximum(np.maximum(np.hypot(X_(p), Z_(p))-.42, -(np.hypot(X_(p)-.20, Z_(p)-.08)-.36)), np.abs(Y_(p))-.07), (-.5, -.12, -.5), (.5, .12, .5), .014, 'moon'); o.location = (.30, 1.6, 5.15)
# ---------------------------------------------------------------- hoodie, hood, headphones round the neck
def torso(p):
    x = np.abs(X_(p)); a = np.stack([x, Y_(p), Z_(p)], -1); d = box(a, (0, .2, -7.6), (5.0, 2.5, 4.2), .9); d = su(d, box(a, (6.0, .2, -7.9), (1.5, 2.4, 4.2), .8), .12); d = d+folds(p/5+3, .15, 9, 1.8, .7)
    h = np.sqrt((x/3.15)**2+((Y_(p)-.3)/2.6)**2); t_ = np.hypot((h-1)*2.7, (Z_(p)+3.75+.35*np.clip(-Y_(p)/2.6, -1, 1)))-.72; return su(d, t_+.10*fnoise(p, .9, 3, 3), .35)
sculpt('Hoodie', torso, (-7.6, -3.6, -11), (7.6, 3.4, -2.2), .07, 'hood'); rbox('Neck', (1.5, 1.4, .8), 'skin', None, (0, .1, -3.2), .4)
for s in (-1, 1): C = spline([(s*.95, -2.95, -4.05), (s*1.05, -3.05, -4.7), (s*1.12, -2.85, -5.2), (s*1.05+.1, -2.80, -5.95)], 80); tubes('Cord', [(C, .085+.012*np.sin(np.linspace(0, 150, 80)))], 'whitep', None, 12); rbox('Aglet', (.10, .10, .22), 'brass', None, tuple(C[-1]-npa([0, 0, .12])), .06)
tubes('Band', [(spline([(-3.15, -2.45, -3.3), (-3.75, -1.7, -2.72), (-4.05, -.4, -2.55), (-3.7, 1.8, -2.6), (0, 3.4, -2.6), (3.7, 1.8, -2.6), (4.05, -.4, -2.55), (3.75, -1.7, -2.72), (3.15, -2.45, -3.3)], 200), .25)], 'phone', None, 20); [tubes('BandRing', [(spline([(s*3.12, -2.48, -3.36), (s*3.5, -2.1, -2.95)], 8), .30)], 'chrome', None, 20) for s in (-1, 1)]
for s in (-1, 1): e = empty('Cup', (s*3.05, -2.55, -3.95), (0, 0, s*30)); e.scale = (1.15,)*3; [tube('CupP', [(0, -y_, 0) for y_ in ys], rs, m, e, 40) for ys, rs, m in (((-.10, .0, .18, .30, .34), (.0, .88, .95, .88, .0), 'phone'), ((.30, .36, .42, .43), (.62, .62, .52, .0), 'phone2'), ((-.55, -.50, -.20, -.05, .0), (.0, .72, .86, .82, .0), 'dark'))]; tubes('CupRing', [([(.75*cos(a), -.345, .75*sin(a)) for a in np.linspace(0, 2*pi, 80)], .035)], 'cy', e, 8)
bpy.context.view_layer.update(); hit = S.ray_cast(bpy.context.evaluated_depsgraph_get(), V((0, -20, -6.9)), V((0, 1, 0)))[1]; print('chest', hit); o = text('3 AM', 1.05, 'thread', (0, hit.y+.02, -7.2), font='ariblk.ttf', depth=.09, spacing=1.05); o.data.bevel_depth = .03; o.data.bevel_resolution = 3
# ---------------------------------------------------------------- lilac room and light
k = pbr('wall', (.20, .13, .42), .9, 0, .1); mesh('Wall', [(-60, 14, -40), (60, 14, -40), (60, 14, 40), (-60, 14, 40)], [(0, 1, 2, 3)], 'wall', None, False)
world((.50, .42, .95), .20); studio(.4); lamp('Key', (-10, -17, 9), (0, 0, 0), 4.5, 2600, (1, .90, .80)); lamp('Fill', (12, -14, 0), (0, 0, -1), 8, 700, (.62, .60, 1)); lamp('Rim L', (-10, 8, 6), (0, 0, 2), 3, 1700, (.65, .55, 1)); lamp('Rim R', (10, 8, 5), (0, 0, 1), 3, 2100, (1, .55, .75)); lamp('Wall', (0, 4, 12), (0, 14, 1), 9, 1500, (.85, .60, 1))
point('Glow', (.2, -1.6, 4.4), 150, (1, .72, .40), .5); point('Glow2', (-1.4, .9, 4.1), 45, (1, .4, .12), .3); point('Glow3', (1.9, -.9, 4.6), 80, (1, .80, .55), .4)
camera((0, -42, 5.2), (0, 0, .55), 85, fstop=16); shoot()
