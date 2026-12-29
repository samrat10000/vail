import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py', 'flora.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(44); npa = np.array; g = np.random.default_rng(12)
def stars(k, vec, sc, r, bright, seed=0.):
    vo = k.n('TexVoronoi'); vo.inputs['Scale'].default_value = sc; k.l(vec, vo.inputs['Vector']); sp = k.n('SeparateColor'); k.l(vo.outputs['Color'], sp.inputs[0]); return k.math('MULTIPLY', k.ramp(vo.outputs['Distance'], r, r*.25), k.math('MULTIPLY', k.math('POWER', sp.outputs[0], 5.), bright))
def night(name, a, b, c, star=9., scale=1.):
    k = pbr(name, a, .62, 0, .3, sheen=.12); B = k.b.inputs; n = k.noise(.75*scale, 8, rough=.62); n2 = k.noise(1.6*scale, 9, rough=.68); col = k.mix(k.ramp(n, .32, .62), a, b); band = k.math('MULTIPLY', k.ramp(n2, .52, .72), k.ramp(n, .40, .60)); col = k.mix(k.math('MULTIPLY', band, .75), col, c); k.l(col, B['Base Color']); s = k.math('ADD', stars(k, k.coord(), 17*scale, .10, star), k.math('ADD', stars(k, k.coord(), 38*scale, .11, star*.55), stars(k, k.coord(), 7*scale, .055, star*1.8))); lw = k.n('LayerWeight'); lw.inputs[0].default_value = .28; em = k.mix(k.ramp(s, 0, 1), k.mix(.5, col, col), (1., .93, .78)); k.l(em, B['Emission Color']); k.l(k.math('ADD', s, k.math('ADD', k.math('MULTIPLY', band, .30), k.math('MULTIPLY', k.math('POWER', lw.outputs['Facing'], 3.), .55))), B['Emission Strength']); return k
night('body', (.010, .016, .070), (.022, .030, .135), (.17, .075, .30)); night('body2', (.007, .012, .055), (.016, .024, .105), (.09, .06, .24)); emit('gold', (1., .66, .24), 3.0); emit('goldl', (1., .62, .22), 1.5); emit('win', (1., .55, .16), 7); emit('fire', (1., .75, .28), 9)
cloth('cap', (.66, .33, .050), (.34, .14, .015), weave=26, r=.8, sheen=.3); cloth('capw', (.72, .62, .46), (.45, .36, .25), weave=26, r=.8, sheen=.3); metal('brass', (.82, .55, .22), scale=4, r=.28); metal('iron', (.10, .10, .11), scale=4, r=.4, tone=(.4, .38, .36))
k = pbr('moon', (.95, .82, .55), .9, 0, .1); n = k.noise(1.1, 8, rough=.6); n2 = k.noise(4, 8, rough=.65); c = k.mix(k.ramp(n, .40, .60), (1., .84, .52), (.66, .46, .22)); c = k.mix(k.math('MULTIPLY', k.ramp(n2, .5, .7), .30), c, (.45, .30, .14)); k.l(c, k.b.inputs['Base Color']); k.l(c, k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = .82
# ---------------------------------------------------------------- the giant
SC = 1.95; G = empty('Giant', (.10, 4.2, .75), (0, 0, 0)); G.scale = (SC,)*3
P = Person(G, dict(top='body', sleeve='body2', hand='body', pants='body', boot='body', sole='body', skin='body'), hip=(0, 0, 1.75), chest=(5, 0, 4), head=(7, -9, -10), hands=((-1.72, -1.75, 1.62), (2.10, -.86, 3.86)), poles=((-1.2, .2, -.6), (.10, .5, -1)), feet=((-.55, 0, .3), (.55, 0, .3)), seed=4, boots=False, clamp=True, hand=('palm', 'palm'), hand_dir=(((.35, -.55, -.75), (.55, -.25, -1.)), ((-.02, -.62, 1.), (-1., -.28, .15))), step=.016)
xs = np.linspace(-1, 1, 30)
for s in (-1, 1): tubes('Shut eye', [([(s*.25+x*.135, -.615-.02*(1-x*x), -.02-.060*(1-x*x)) for x in xs], .020*np.sqrt(np.clip(1.05-xs**2, .05, 1)))]+[([(s*.25+x*.135, -.62, -.02-.060*(1-x*x)), (s*.25+x*.175, -.66, -.055-.075*(1-x*x*.4))], [.011, .004]) for x in (-.9, -.45, 0, .45, .9)], 'gold', P.HB, 8); tubes('Brow', [([(s*(.25+x*.11), -.605, .215+.022*(1-x*x)+.02*x) for x in xs], .013)], 'goldl', P.HB, 8)
tubes('Smile', [([(x*.13, -.615, -.315+.040*x*x) for x in xs], .015)], 'gold', P.HB, 8); rivets([(s*(.40+dx), -.605, -.19+dz) for s in (-1, 1) for dx, dz in ((0, 0), (.05, .035), (.05, -.035))], [(0, -1, 0)]*6, .016, 'goldl', P.HB)
# night cap, long, striped, with a star on the end
CP = spline([(0, .02, .42, .69), (.02, .04, .72, .60), (.06, .08, 1.05, .44), (-.12, .12, 1.36, .31), (-.52, .10, 1.46, .23), (-.92, .02, 1.22, .165), (-1.14, -.08, .78, .115), (-1.18, -.12, .36, .07)], 170); cum = np.r_[0, np.cumsum(np.linalg.norm(np.diff(CP[:, :3], axis=0), axis=1))]
sq = lambda t, a: 1+.16*np.clip(1-t*3.2, 0, 1)*(np.abs(np.sin(2*a))**1.5)+.020*np.sin(a*7+t*22)+.03*np.sin(t*34+np.sin(a)*1.2)*np.clip(t*3, 0, 1)
for i in range(11): a, b = int(i*170/11), min(169, int((i+1)*170/11)); tube('Cap', CP[a:b+1, :3], CP[a:b+1, 3], 'cap' if i % 2 == 0 else 'capw', P.HB, 56, prof=lambda t, an, a=a, b=b: sq((a+t*(b-a))/169, an), up=None)
tubes('Cap brim', [([(x, y, .44+.02*sin(i)) for i, (x, y) in enumerate(zip(*rrect(np.linspace(0, 1, 140), .70, .69, 5.)))], .105)], 'capw', P.HB, 18); kn = [([(x*1.0, y, .36), (x*1.13, y*1.13, .42), (x*1.13, y*1.13, .48), (x, y, .54)], .017) for x, y in zip(*rrect(np.linspace(0, 1, 120, endpoint=False), .70, .69, 5.))]; tubes('Brim knit', kn, 'capw', P.HB, 5)
def star3(r, d, k_=.42): v = [(0, -d, 0), (0, d, 0)]+[((r if i % 2 == 0 else r*k_)*sin(i*pi/5), 0, (r if i % 2 == 0 else r*k_)*cos(i*pi/5)) for i in range(10)]; return v, [(0, 2+(i+1) % 10, 2+i) for i in range(10)]+[(1, 2+i, 2+(i+1) % 10) for i in range(10)]
o = mesh('Cap star', *star3(.26, .09), 'gold', P.HB, False); o.location = (-1.18, -.14, .16)
# constellations on the body
def constel(par, pts, links, y): tubes('Lines', [([(pts[a][0], y, pts[a][1]), (pts[b][0], y, pts[b][1])], .0055) for a, b in links], 'goldl', par, 5); v, f = star3(1, .35, .30); X = [np.column_stack([np.eye(3)*(.036+.022*((i*7) % 3)/2), (x, y-.012, z)]) for i, (x, z) in enumerate(pts)]; stamp('Nodes', v, f, npa(X), 'gold', par, False)
constel(P.C, [(-.72, .62), (-.45, .72), (-.18, .50), (-.30, .16), (-.62, .10), (-.05, -.10), (.22, -.32), (.52, -.22), (.74, -.50), (.42, .30), (.66, .58)], [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (3, 5), (5, 6), (6, 7), (7, 8), (2, 9), (9, 10)], -.548)
for l, pt, lk in ((P.up[1], [(-.22, -.15), (.18, -.42), (-.10, -.72), (.22, -.95)], [(0, 1), (1, 2), (2, 3)]), (P.lo[1], [(-.20, -.12), (.10, -.35), (.20, -.62), (-.15, -.70)], [(0, 1), (1, 2), (2, 3), (3, 1)]), (P.up[0], [(.15, -.20), (-.20, -.45), (.10, -.75)], [(0, 1), (1, 2)])): constel(l, pt, lk, -.505)
# scarf of loose knit
def scarf(a0, a1, n, z0, r): return [((.62+.22+.05*sin(a*3))*cos(a), (.58+.20)*sin(a), z0+.05*sin(a*2)) for a in np.linspace(a0, a1, n)]
for j, (z0, m) in enumerate(((.80, 'capw'), (.93, 'cap'))):
    C = npa(scarf(0, 2*pi, 260, z0, .15)); T_, N1, N2 = frames(C); tubes('Scarf core', [(C, .115)], m, P.C, 14); L = np.linspace(0, 2*pi*46, 260*6); I = np.linspace(0, 259, 260*6); ip = lambda A_: np.stack([np.interp(I, np.arange(260), A_[:, i]) for i in range(3)], 1); tubes('Scarf yarn', [(ip(C)+(ip(N1)*np.cos(L+p)[:, None]+ip(N2)*np.sin(L+p)[:, None])*.128, .030) for p in (0, 2.09, 4.19)], m, P.C, 6)
bpy.context.view_layer.update()
# ---------------------------------------------------------------- the line of stars and the moon
hR = P.ha[1].matrix_world.translation.copy(); LY = 2.2; line = lambda x: 12.75-.060*(x+5.2)+.030*(x-.2)**2; MX_ = 3.05; MZ = 9.25; MR = 1.42
tubes('Line', [([(x, LY, line(x)) for x in np.linspace(-6, 6.5, 120)], .016)], 'brass', None, 8)
CR = [(npa([a, b, c])/np.linalg.norm([a, b, c]), rr) for a, b, c, rr in ((-.4, -1, .5, .26), (.45, -1, .1, .20), (.05, -1, -.5, .30), (-.62, -1, -.25, .15), (.55, -1, .65, .16), (.1, -1, .25, .10), (.75, -1, -.45, .13), (-.15, -1, .82, .12), (-.85, -1, .3, .11), (.30, -1, -.15, .07), (-.25, -1, -.05, .08), (-.4, -1, -.75, .10))]
def moonf(p):
    d0 = np.linalg.norm(p, axis=-1)-1+.012*fnoise(p, 3, 2, 3)
    for c_, r in CR: d = np.linalg.norm(p-c_.astype('f4'), axis=-1); d0 = d0-.09*r*np.exp(-((d-r)/(.17*r))**2)+.17*r*np.clip(1-(d/r)**2, 0, 1)
    return d0
sculpt('Moon', moonf, (-1.1,)*3, (1.1,)*3, .016, 'moon').matrix_world = Matrix.Translation((MX_, LY, MZ))@Matrix.Scale(MR, 4)
top = V((MX_, LY, MZ+MR)); tubes('Moon eye', [([(MX_+.16*cos(a), LY, MZ+MR+.10+.16*sin(a)) for a in np.linspace(0, 6.3, 40)], .035), ([(MX_, LY, MZ+MR-.10), (MX_, LY, MZ+MR+.02)], [.16, .07])], 'brass', None, 12)
hook = [(MX_, MZ+MR+.13), (MX_-.10, MZ+MR+.05), (MX_-.17, MZ+MR+.20), (MX_-.02, MZ+MR+.42), (MX_, MZ+MR+.75)]; 
zc = MZ+MR+.30; it = []; zt = line(MX_)
for i, z in enumerate(np.arange(zc, zt-.02, .175)): a = np.linspace(0, 2*pi, 26); w = npa([cos(1.57*(i % 2)), sin(1.57*(i % 2)), 0]); it.append((npa([MX_, LY, z])+np.outer(np.cos(a)*.072, w)+np.outer(np.sin(a)*.125, (0, 0, 1)), .024))
tubes('Moon chain', it, 'brass', None, 8)
v, f = star3(1, .30, .46)
for i, x in enumerate((-4.6, -3.75, -2.75, -1.75, -.72, .35, 1.30, 4.75)):   # stars pegged to the line
    L_ = [.62, 1.05, .55, .95, .60, .85, .50, .75][i]; r = [.27, .20, .31, .22, .26, .19, .24, .25][i]; z = line(x)-L_-r; tubes('String', [([(x, LY, line(x)), (x, LY, z+r*.9)], .008)], 'brass', None, 6); o = mesh('Star', v, f, 'gold', None, False); o.scale = (r,)*3; o.location = (x, LY, z); o.rotation_euler = (0, D(q.uniform(-14, 14)), D(q.uniform(-30, 30))); rbox('Peg', (.035, .035, .10), 'capw', None, (x, LY-.03, line(x)-.02), .015); point('Star light', (x, LY-.5, z), 5, (1, .7, .35), .15)
# ---------------------------------------------------------------- hills, house
def hill(x, y): return 1.70*np.exp(-((x+1.55)/3.0)**2-((y+4.6)/3.4)**2)+.75*np.exp(-((x-3.6)/2.6)**2-((y+2.5)/2.8)**2)+.10*np.sin(x*1.4+y*.6)+.05*np.sin(x*3.1-y*1.7)-.55-.16*np.clip(-y-7.5, 0, 9)
leaf_mat('gr1', (.012, .055, .040), (.035, .115, .060)); leaf_mat('gr2', (.030, .085, .055), (.070, .150, .070)); pbr('soil', (.008, .028, .022), .95); xs2, ys2 = np.meshgrid(np.linspace(-8, 8, 120), np.linspace(-13, 3, 120), indexing='ij'); mesh('Hill', np.stack([xs2, ys2, hill(xs2, ys2)-.02], -1).reshape(-1, 3), npa([(i*120+j, (i+1)*120+j, (i+1)*120+j+1, i*120+j+1) for i in range(119) for j in range(119)]), 'soil')
N_ = 90000; yy = g.uniform(-12.5, 2.4, N_); xx = g.uniform(-1, 1, N_)*(4.0+.18*(yy+12)); HX, HY = -1.75, -4.4; keep = ~((np.abs(xx-HX) < .95) & (np.abs(yy-HY) < .75)) & ~((np.abs(xx-HX-.28-.22*np.sin(yy*1.3)-.05*(yy+5)) < .17) & (yy < HY)); pt = np.column_stack([xx, yy, hill(xx, yy)-.02])[keep]; grass('Grass', pt[::2], .26, .010, 'gr1', 1, (.2, .05)); grass('Grass', pt[1::2], .19, .011, 'gr2', 2, (.2, .05))
stone('path', (.10, .095, .11), (.20, .19, .20), 3., bump=.6)
for i, y in enumerate(np.arange(HY-1.0, -11.5, -.34)): x = HX+.28+.22*sin(y*1.3)+.05*(y+5); rbox('Step', (.15*q.uniform(.85, 1.15), .11, .035), 'path', None, (x, y, float(hill(x, y))+.02), .03, rot_=(q.uniform(-4, 4), q.uniform(-4, 4), q.uniform(-15, 15)))
def wood(name, a, b, s=1.): k = pbr(name, a, .7); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (2*s, 16*s, 16*s); k.l(k.coord(), mp.inputs[0]); w_ = k.noise(1.6, 7, mp.outputs[0], .7); k.l(k.mix(k.math('MULTIPLY', cavity(k, .08), .7), k.mix(k.ramp(w_, .35, .65), a, b), tuple(x*.2 for x in a)), k.b.inputs['Base Color']); k.l(k.bump(w_, .5, .012), k.b.inputs['Normal'])
wood('plank', (.20, .105, .055), (.36, .20, .105)); wood('plankd', (.085, .045, .028), (.15, .08, .045)); wood('shingle', (.16, .045, .035), (.28, .085, .055))
HZ = float(hill(HX, HY))-.12; H = empty('House', (HX, HY, HZ), (0, 0, 14)); HW, HD_, HH = .82, .62, .95
[rbox('Board', (HW, .028, .058), 'plank', H, (0, -HD_+q.uniform(-.006, .006), .10+.118*i), .012) for i in range(8)]; [rbox('Board', (.028, HD_, .058), 'plank', H, (s*HW, 0, .10+.118*i), .012) for i in range(8) for s in (-1, 1)]; [rbox('Corner', (.055, .055, HH/2+.02), 'plankd', H, (s*HW, t*HD_, HH/2), .015) for s in (-1, 1) for t in (-1, 1)]; rbox('Inside', (HW-.05, HD_-.05, HH/2), 'plankd', H, (0, .02, HH/2), .01)
mesh('Gable back', [(-HW-.02, -HD_+.012, HH-.03), (HW+.02, -HD_+.012, HH-.03), (0, -HD_+.012, HH+.86)], [(0, 1, 2)], 'plank', H, False); RP = .62   # gable to the front: planks fill the triangle
for i in range(6): z = HH+.03+.118*i; w = (HW+.02)*(1-(i+.5)/6.3); rbox('Gable', (w, .028, .058), 'plank', H, (0, -HD_, z), .010)
sl = math.atan2(.80, HW+.0); LR = math.hypot(HW+.22, .80+.17); 
for s in (-1, 1):
    R0 = empty('Roof', (0, 0, HH+.86), (0, s*math.degrees(sl), 0), H)
    for i in range(10):
        for j in range(9): rbox('Shingle', (.066, .088, .012), 'shingle', R0, (s*(.06+i*.108), -HD_-.14+(j+.5*(i % 2))*.178, .02+q.uniform(0, .012)), .008, 2, rot_=(q.uniform(-2, 2), s*-6, q.uniform(-3, 3)))
    rbox('Barge', (LR/2, .025, .045), 'plankd', R0, (s*LR/2, -HD_-.17, -.02), .012)
rbox('Ridge', (.06, HD_+.18, .035), 'plankd', H, (0, 0, HH+.90), .015)
def window(x, z, w, h, y=-HD_-.02): rbox('Pane', (w, .012, h), 'win', H, (x, y-.012, z), .004); [rbox('Frame', a, 'capw', H, (x+b, y-.03, z+c), .008) for a, b, c in (((w+.04, .02, .022), 0, h+.02), ((w+.055, .032, .022), 0, -h-.02), ((.020, .02, h+.03), w+.02, 0), ((.020, .02, h+.03), -w-.02, 0), ((.009, .012, h), 0, 0), ((w, .012, .009), 0, 0))]
window(-.42, .56, .17, .19); window(0, 1.24, .125, .135); rbox('Door', (.17, .02, .34), 'cap', H, (.32, -HD_-.035, .38), .02); [rbox('Door frame', a, 'plankd', H, b, .01) for a, b in (((.035, .03, .38), (.12, -HD_-.035, .38)), ((.035, .03, .38), (.52, -HD_-.035, .38)), ((.235, .03, .035), (.32, -HD_-.035, .76)))]; rivets([(.21, -HD_-.06, .38)], [(0, -1, 0)], .022, 'brass', H); rbox('Porch', (.34, .16, .035), 'plankd', H, (.32, -HD_-.18, .02), .012)
rbox('Chimney', (.11, .11, .30), 'path', H, (.50, .18, HH+.62), .02); rbox('Chimney cap', (.14, .14, .03), 'path', H, (.50, .18, HH+.94), .015); tubes('Lamp arm', [([(.62, -HD_, .72), (.62, -HD_-.12, .76), (.62, -HD_-.12, .70)], .010)], 'iron', H, 6); rbox('Lamp', (.035, .035, .05), 'fire', H, (.62, -HD_-.12, .63), .012)
bpy.context.view_layer.update(); wm = lambda p: tuple(H.matrix_world@V(p)); point('Window glow', wm((-.42, -HD_-.45, .50)), 13, (1, .52, .18), .12); point('Porch glow', wm((.62, -HD_-.30, .60)), 9, (1, .55, .2), .06); point('Attic glow', wm((0, -HD_-.35, 1.2)), 4, (1, .52, .18), .1)
# kid on the ridge, arms up to the giant
skinmat('skin', (.42, .22, .13)); hairmat('hair', (.02, .010, .007), (.08, .04, .02)); facemats(); cloth('pj', (.14, .36, .52), (.07, .20, .32), weave=60); cloth('pjw', (.70, .70, .66), weave=60)
KS = .118; K_ = empty('Kid', wm((0, -.18, HH+.93)), (0, 0, 160)); K_.scale = (KS,)*3; Q_ = Person(K_, dict(top='pj', sleeve='pj', hand='skin', pants='pj', boot='pjw', sole='pjw', skin='skin'), hip=(0, 0, 2.0), chest=(-8, 0, 0), head=(-16, 0, 0), hands=((-2.1, -.4, 5.4), (1.75, -.3, 2.9)), poles=((-1, .5, 0), (1, .5, -1)), feet=((-.5, 0, .5), (.5, 0, .5)), seed=8, clamp=True, step=.04); spiky(Q_.HB, 'hair', 3, up=.7, size=.75, n=90)
# round trees, far trees, lamps, flowers, fireflies
def tree(x, y, s, m='gr1'):
    z = float(hill(x, y)); tubes('Trunk', [([(x, y, z-.05), (x+.03*s, y, z+.45*s), (x, y, z+.95*s)], [.085*s, .06*s, .04*s])], 'plankd', None, 10); c0 = npa([x, y, z+1.28*s]); X = []; n_ = 1500
    for _ in range(n_): d = g.normal(size=3); d /= np.linalg.norm(d); r = (.50+.10*np.sin(d[0]*5+x)*np.sin(d[2]*6)+.05*g.normal())*s; p = c0+d*r*npa([1, 1, 1.12]); R = npa((V(d+g.normal(size=3)*.45)).to_track_quat('Z', 'Y').to_matrix())@npa(Matrix.Rotation(g.uniform(0, 6.3), 3, 'Z')); X.append(np.column_stack([R*.10*s, p]))
    stamp('Leaves', *LEAF, npa(X), m); o = sculpt('Crown', lambda p: ell(p, (0, 0, 0), (.46*s, .46*s, .52*s)), (-.6*s,)*3, (.6*s,)*3, .05*s, 'soil'); o.location = c0
for x, y, s, m in ((-3.35, -3.4, 1.05, 'gr1'), (-.35, -3.3, .85, 'gr2'), (2.75, -2.6, 1.15, 'gr1'), (3.75, -1.8, .95, 'gr2'), (3.45, -5.2, .62, 'gr1'), (-3.9, -6.2, .75, 'gr2')): tree(x, y, s, m)
petal_mat('white', (.80, .78, .84), (.95, .80, .40)); petal_mat('blue', (.25, .30, .85), (.75, .70, .95)); pbr('centre', (.9, .55, .08), .6); F1 = bloom('Daisy', [(*petalmesh(9, .5, .12, .15), 'white'), (*domemesh(.13, .09), 'centre')]); F2 = bloom('Bell', [(*petalmesh(5, .5, .22, .5), 'blue'), (*domemesh(.10, .08), 'centre')]); st = []
for _ in range(420):
    y = q.uniform(-11.5, -5.0); x = q.uniform(-1, 1)*3.6; 
    if abs(x-HX-.28-.22*sin(y*1.3)-.05*(y+5)) < .28: continue
    z = float(hill(x, y)); h = q.uniform(.16, .34); tp = V((x+q.gauss(.03, .03), y, z+h)); st.append(([V((x, y, z)), tp], .005)); put(F1 if q.random() < .6 else F2, tp, (q.gauss(.1, .3), -.6+q.gauss(0, .3), 1), q.uniform(.10, .17), q.uniform(0, 6.3))
tubes('Stems', st, 'gr2', None, 5); ff = [(g.uniform(-4, 4), g.uniform(-9, -2)) for _ in range(70)]; tubes('Fireflies', [([(x, y, (z := float(hill(x, y))+g.uniform(.25, 1.5))), (x+.012, y, z+.014)], g.uniform(.010, .018)) for x, y in ff], 'fire', None, 8)
# mountains behind the hill, in front of the giant's waist: layered paper hills
for i, (y, z0, am, col) in enumerate(((1.6, 4.35, .95, (.016, .042, .095)), (.9, 3.10, .70, (.012, .040, .074)), (.2, 1.95, .50, (.010, .042, .056)))): nm = 'ridge%d' % i; pbr(nm, col, .95, 0, .05); x = np.linspace(-9, 9, 3000); h = z0+am*fnoise(np.column_stack([x, x*0+i*3, x*0]).astype('f4'), .42, 20+i, 5)+.16*(1-2*np.abs(((x*(5+i)) % 1)-.5))*(.35+.65*np.abs(np.sin(np.floor(x*(5+i))*12.9898)*43758.5 % 1))+.05*(1-2*np.abs(((x*(11+i)+.3) % 1)-.5)); mesh('Ridge', np.concatenate([np.column_stack([x, x*0+y, h]), np.column_stack([x, x*0+y, h*0-2])]), npa([(j, 3000+j, 3001+j, j+1) for j in range(2999)]), nm, None, False)
# ---------------------------------------------------------------- night sky
k = emit('sky', (1, 1, 1), 1); em = [n for n in k.t.nodes if n.type == 'EMISSION'][0]; sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); z = sp.outputs[2]; base = k.mix(k.ramp(z, 0, 15), (.030, .085, .150), (.0045, .010, .038)); al = k.math('ADD', k.math('MULTIPLY', sp.outputs[0], .55), k.math('SUBTRACT', z, 13.)); nz = k.noise(.30, 9, rough=.64); mw = k.math('MULTIPLY', k.ramp(k.math('ABSOLUTE', k.math('ADD', al, k.math('MULTIPLY', k.math('SUBTRACT', nz, .5), 7.))), 4.5, 0), k.ramp(k.noise(.55, 10, rough=.7), .36, .70)); base = k.mix(k.math('MULTIPLY', mw, .75), base, (.13, .11, .24)); s = k.math('ADD', stars(k, k.co, 3.2, .045, 5.), k.math('ADD', stars(k, k.co, 6.5, .06, 2.4), stars(k, k.co, 1.3, .028, 10.))); k.l(k.mix(k.math('MINIMUM', s, 1), base, (1.3, 1.2, 1.05)), em.inputs[0]); mesh('Sky', [(-30, 22, -8), (30, 22, -8), (30, 22, 32), (-30, 22, 32)], [(0, 1, 2, 3)], 'sky', None, False)
world((.05, .075, .16), .55); point('Moon light', (MX_-.2, LY-2.6, MZ), 620, (1, .74, .40), .9).visible_glossy = False; lamp('Moon side', (MX_, LY-.2, MZ), (0, 3.5, 9.2), 1.4, 330, (1, .74, .42)); lamp('Blue key', (-9, -9, 13), (0, 2, 7), 4, 1500, (.42, .55, 1.)); lamp('Rim', (-6, 9, 13), (0, 4, 8), 2.5, 1700, (.40, .50, 1)); lamp('Rim R', (8, 9, 9), (0, 4, 7), 2.5, 900, (.65, .45, 1)); lamp('Hill moon', (3.5, -4, 13), (-1, -5, 1), 1.6, 560, (1, .80, .55)); lamp('Hill sky', (-4, -15, 8), (0, -6, 0), 4, 260, (.40, .58, 1))
text('SOMEBODY HAS TO HANG THE MOON', .165, 'goldl', (.05, -12.3, 1.17), font='georgiab.ttf', spacing=1.18)
camera((0, -31, 4.6), (0, 0, 6.32), 72, fstop=8, focus=(0, 1, 7)); shoot()
