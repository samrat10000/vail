"""SOME ASSEMBLY REQUIRED: a fox-helmed hero snaps himself out of the model-kit frame he was cast in"""
import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(12); npa = np.array
def plastic(name, c, r=.34, sub=.06, coat=.25, grime=.0):
    k = pbr(name, c, r, 0, .5, coat=coat, sub=sub); n = k.noise(7, 5, rough=.6); k.l(k.bump(n, .06, .01), k.b.inputs['Normal']); a = cavity(k, .10, .35, .95); f = cavity(k, .030, .55, .92); e = k.mix(k.math('MULTIPLY', a, .60), c, tuple(x*.30 for x in c)); e = k.mix(k.math('MULTIPLY', f, .75), e, tuple(x*.10 for x in c)); k.l(e, k.b.inputs['Base Color']); return k
plastic('sprue', (.78, .74, .66), .36, .10); plastic('white', (.84, .82, .78), .38); plastic('coral', (.86, .085, .045), .33); plastic('black', (.022, .023, .028), .36, 0); plastic('grey', (.20, .21, .23), .42, 0); plastic('gold', (.80, .46, .10), .25, 0); M['gold'].node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = .9; metal('steel', (.62, .64, .68), scale=3, r=.22, wear=.3); cloth('under', (.030, .031, .038), (.012, .012, .016), weave=80, r=.75, sheen=.2); pbr('rubber', (.02, .02, .022), .6); emit('cyan', (.05, .75, 1.), 5.); pbr('ink', (.02, .02, .025), .5)
def gv(d, c, w=.022, h=.040): return d+h*np.clip(1-np.abs(c)/w, 0, 1)            # engraved panel line
X_, Y_, Z_ = (lambda p: p[..., 0]), (lambda p: p[..., 1]), (lambda p: p[..., 2])
# ------------------------------------------------- shared part shapes (painted on the hero, bare on the frame)
def helm(p):
    x, y, z = np.abs(X_(p)), Y_(p), Z_(p); d = box(p, (0, .02, .06), (.70, .66, .62), .20); a = np.stack([x, y, z], -1)
    ear = cap(a, (.46, .05, .55), (.60, .02, 1.36), .27, .03); ear = np.maximum(ear, np.abs(y-.04)-.15); ear = np.maximum(ear, -cap(a, (.47, -.16, .66), (.58, -.14, 1.18), .13, .02)); d = su(d, ear, .06)
    d = su(d, cap(a, (0, -.55, -.22), (0, -.98, -.34), .30, .12), .12); d = su(d, cap(a, (.62, -.30, -.10), (.86, .30, -.02), .16, .05), .08)                       # snout, cheek blade
    d = np.maximum(d, -box(a, (.33, -.70, .08), (.25, .16, .085), .04, npa(Matrix.Rotation(.33, 3, 'Y'), 'f4')))                                                      # eye slot
    d = np.maximum(d, -(z+.56)); d = gv(d, x-.115*(1+np.clip(z, 0, 1))); d = gv(d, np.where(y > -.35, z-.30, 1)); d = gv(d, np.where((x > .3) & (z < .3), y-.12, 1)); return d
def pad(p): x, z = X_(p), Z_(p); d = box(p, (0, 0, 0), (.62, .62, .40), .16); d = np.maximum(d, -box(p, (0, 0, -.32), (.50, .50, .40), .08)); d = su(d, box(p, (0, 0, .33), (.36, .48, .12), .06), .03); return gv(gv(gv(d, z+.18), np.where(z > -.18, np.abs(x)-.40, 1)), np.where(z > .1, np.abs(Y_(p))-.52, 1))
def gaunt(p): x, z = X_(p), Z_(p); d = box(p, (0, 0, 0), (.555, .555, .38), .12); d = su(d, box(p, (0, -.50, .02), (.26, .16, .30), .06), .03); d = su(d, box(p, (0, 0, -.32), (.59, .59, .07), .05), .02); return gv(gv(d, z-.18), np.where(z < .18, np.abs(x)-.33, 1))
def greave(p): x, z = X_(p), Z_(p); d = box(p, (0, 0, 0), (.555, .555, .46), .12); d = su(d, cap(p, (0, -.46, .52), (0, -.60, -.30), .27, .12), .05); d = su(d, box(p, (0, 0, -.42), (.60, .60, .07), .05), .02); return gv(gv(d, z+.12), np.where(z > -.12, np.abs(x)-.36, 1))
def mboot(p): d = box(p, (0, -.20, -.24), (.55, .70, .24), .13); d = su(d, box(p, (0, .05, .06), (.52, .50, .26), .12), .08); d = su(d, box(p, (0, -.66, -.20), (.40, .30, .17), .09), .04); d = np.maximum(d, -(Z_(p)+.46)); return gv(gv(d, Y_(p)+.46), np.where(Y_(p) > -.46, Z_(p)+.10, 1))
def cplate(p):
    x, y, z = np.abs(X_(p)), Y_(p), Z_(p); a = np.stack([x, y, z], -1); d = box(p, (0, 0, .30), (1.08, .60, .66), .16); d = su(d, box(a, (.48, -.58, .42), (.38, .14, .32), .09, npa(Matrix.Rotation(-.16, 3, 'X'), 'f4')), .04)
    d = np.maximum(d, -(z+.30-.42*np.clip(x-.25, 0, 1))); d = np.maximum(d, -box(p, (0, 0, 1.05), (.48, .48, .22), .10)); return gv(gv(d, np.where(z < .1, z+.06, 1)), x-.92)
def skirt(p): d = box(p, (0, 0, 0), (.34, .10, .34), .07); return gv(gv(d, Z_(p)-.12), np.where(Z_(p) < .12, np.abs(X_(p))-.20, 1))
def pack(p):
    x = np.abs(X_(p)); a = np.stack([x, Y_(p), Z_(p)], -1); d = box(p, (0, 0, 0), (.60, .26, .66), .10); d = su(d, cap(a, (.44, -.04, .40), (.44, -.04, -.62), .27, .25), .05); d = su(d, cap(a, (.44, -.04, -.62), (.44, -.04, -.98), .17, .29), .02); d = np.maximum(d, -cap(a, (.44, -.04, -.84), (.44, -.04, -1.1), .15, .25)); return gv(gv(gv(d, Z_(p)-.30), Z_(p)+.30), x-.12)
def wing(p):
    d = None
    for i, (a, l) in enumerate(((78, 1.75), (58, 1.55), (38, 1.28), (18, .98))): b = box(p, (.55*l*cos(D(a))+.02, .02*i, .55*l*sin(D(a))), (.55*l, .045, .145), .04, npa(Matrix.Rotation(-D(a), 3, 'Y'), 'f4')); b = gv(b, X_(p)*sin(D(a))-Z_(p)*cos(D(a))-.05, .024, .030); d = b if d is None else np.minimum(d, b)
    return su(d, cap(p, (0, -.12, 0), (0, .14, 0), .24), .04)
def blaster(p):
    d = box(p, (0, 0, 0), (.24, .20, .62), .06); d = su(d, cap(p, (0, 0, .5), (0, 0, 1.42), .13, .11), .03); d = su(d, box(p, (0, 0, 1.38), (.17, .17, .14), .05), .02); d = np.maximum(d, -cap(p, (0, 0, 1.4), (0, 0, 1.7), .075)); d = su(d, box(p, (.34, 0, -.34), (.26, .11, .12), .05, npa(Matrix.Rotation(.35, 3, 'Y'), 'f4')), .03); d = su(d, cap(p, (-.30, 0, .05), (-.30, 0, .55), .09), .03); return gv(gv(d, Z_(p)-.2), Z_(p)+.25)
def gearf(p): r = np.hypot(X_(p), Z_(p)); a = np.arctan2(Z_(p), X_(p)); d = np.maximum(r-.40-.06*np.clip(np.cos(a*12)*3, -1, 1), np.abs(Y_(p))-.09); return np.maximum(d, -(r-.15))
BB = {'helm': (helm, (-1.0, -1.2, -.7), (1.0, .85, 1.5)), 'pad': (pad, (-.75,)*3, (.75,)*3), 'gaunt': (gaunt, (-.72,)*3, (.72,)*3), 'greave': (greave, (-.75, -.95, -.65), (.75, .75, .95)), 'mboot': (mboot, (-.7, -1.1, -.55), (.7, .7, .5)), 'cplate': (cplate, (-1.25, -.9, -.5), (1.25, .8, 1.15)), 'skirt': (skirt, (-.45, -.2, -.45), (.45, .2, .45)), 'pack': (pack, (-.85, -.45, -1.2), (.85, .45, .85)), 'wing': (wing, (-.4, -.25, -.4), (1.9, .3, 2.1)), 'blaster': (blaster, (-.5, -.3, -.75), (.75, .3, 1.65)), 'gear': (gearf, (-.55, -.15, -.55), (.55, .15, .55)), 'fist': (fist, (-.75, -.62, -.6), (.56, .5, .5)), 'palm': (palm, (-.8, -.5, -.85), (.6, .4, .5))}
CACHE = {}
def part(n, mat, parent=None, loc=(0, 0, 0), rot_=(0, 0, 0), s=1.):
    key = (n, mat)
    if key not in CACHE: f, lo, hi = BB[n]; CACHE[key] = sculpt(n, f, lo, hi, .0120, mat, parent); o = CACHE[key]
    else: o = link(n, CACHE[key].data, None, parent)
    o.location = loc; o.rotation_euler = [D(a) for a in rot_]; o.scale = (s if not isinstance(s, tuple) else s,)*3 if not isinstance(s, tuple) else s; return o
# ------------------------------------------------- the frame
FR = empty('Frame', (0, .5, 0)); RR = .135
def bar(pts, r=RR, gap=None): pts = npa(pts, 'f4'); g_ = np.random.default_rng(int(abs(pts).sum()*100)); return tubes('Runner', [(pts, r)], 'sprue', FR, 16)
W, H = 5.0, 7.62; a = np.linspace(0, 2*pi, 400); x, z = np.cos(a), np.sin(a); k_ = (np.abs(x/W)**14+np.abs(z/H)**14)**(-1/14); bar(np.stack([k_*x, 0*a, k_*z], 1), .17)
L = lambda p0, p1, n=30: [tuple(V(p0).lerp(V(p1), i/(n-1))) for i in range(n)]
bar(L((-W, 0, 4.72), (W, 0, 4.72))); bar(L((-W, 0, -4.72), (W, 0, -4.72)))
def snapped(p0, p1, bend):                                          # a bar that ends in a torn, bent tip
    t = np.linspace(0, 1, 60); P = npa(p0)[None]*(1-t[:, None])+npa(p1)[None]*t[:, None]+npa(bend)[None]*(np.clip((t-.45)/.55, 0, 1)**2)[:, None]; r = np.full(60, RR); r[-4:] = (.12, .10, .075, .002); tubes('Snapped', [(P, r)], 'sprue', FR, 16)
    for _ in range(5): s_ = empty('s', tuple(P[-3]), (0, 0, 0), FR); rbox('Burr', (.025, .02, .07), 'sprue', s_, (q.uniform(-.06, .06), q.uniform(-.06, .06), 0), .008, rot_=(q.uniform(-40, 40), q.uniform(-40, 40), 0))
snapped((-2.85, 0, 4.72), (-2.85, 0, 2.55), (.42, -.95, .25)); snapped((-2.85, 0, -4.72), (-2.85, 0, -1.2), (.28, -.55, 0)); snapped((2.85, 0, 4.72), (2.85, 0, .7), (-.25, -.6, 0)); snapped((2.85, 0, -4.72), (2.85, 0, -2.2), (-.55, -1.05, -.2)); snapped((-W, 0, .22), (-2.9, 0, .22), (.2, -.5, -.3)); snapped((W, 0, -.45), (2.95, 0, -.45), (-.25, -.6, .3)); snapped((-.95, 0, 4.72), (-.95, 0, 3.75), (.1, -.3, 0)); snapped((1.35, 0, -4.72), (1.35, 0, -3.9), (-.2, -.5, .1)); snapped((-1.3, 0, -4.72), (-1.3, 0, -4.1), (.2, -.35, 0))
def gate(p0, p1): t = np.linspace(0, 1, 12); tubes('Gate', [([tuple(V(p0).lerp(V(p1), x)) for x in t], .095-.045*t)], 'sprue', FR, 10)
def tag(s, x, z): rbox('Tag', (.24, .05, .17), 'sprue', FR, (x, -.10, z), .03); text(s, .24, 'sprue', (x, -.155, z-.085), font='ariblk.ttf', depth=.018, parent=FR)
# top band: long blade and scabbard, open hand, spare helmet
def blade(p):
    x = X_(p); y0 = .05*x*x*.35; q_ = np.stack([x, Y_(p), Z_(p)-y0], -1); d = box(q_, (.55, 0, 0), (2.2, .055, .15), .02); d = np.maximum(d, (x-2.75)*.75+(q_[..., 2])*.8+.04); d = su(d, box(q_, (-1.72, 0, 0), (.055, .19, .27), .04), .01); d = su(d, box(q_, (-2.40, 0, 0), (.66, .095, .11), .06), .01)
    return d+np.where(x < -1.80, .014*np.cos(x*36), 0)+np.where(x > -1.6, .012*np.clip(1-np.abs(q_[..., 2]-.05)/.014, 0, 1), 0)
def scab(p): x = X_(p); q_ = np.stack([x, Y_(p), Z_(p)-.05*x*x*.35], -1); d = box(q_, (.45, 0, 0), (2.25, .11, .19), .09); d = su(d, box(q_, (-1.7, 0, 0), (.12, .14, .23), .05), .01); d = su(d, box(q_, (2.55, 0, 0), (.16, .14, .23), .06), .01); return gv(gv(d, x+1.0), x-1.6)
o = sculpt('Blade', blade, (-3.2, -.3, -.4), (2.9, .3, .6), .016, 'sprue', FR); o.location = (.05, 0, 6.72); o = sculpt('Scabbard', scab, (-2.0, -.25, -.4), (2.9, .25, .6), .018, 'sprue', FR); o.location = (-.45, 0, 5.52)
for x in (-1.9, .3, 2.3): gate((x, 0, 7.62), (x, 0, 6.8)); gate((x-.2, 0, 4.72), (x-.2, 0, 5.55))
part('palm', 'sprue', FR, (-4.0, 0, 6.05), (90, 180, 0), .98).rotation_euler = (0, D(180), 0); gate((-5, 0, 6.0), (-4, 0, 6.0)); gate((-4.0, 0, 4.72), (-4.0, 0, 6.0)); part('helm', 'sprue', FR, (3.92, .0, 5.88), (0, 0, 24), .80); gate((5, 0, 5.8), (4, 0, 5.8)); gate((3.9, 0, 4.72), (3.9, 0, 5.4))
# side columns
part('pad', 'sprue', FR, (-3.95, 0, 3.72), (8, 0, 18), .92); part('pad', 'sprue', FR, (-3.95, 0, 2.18), (8, 0, -18), .92); part('blaster', 'sprue', FR, (-3.98, 0, -1.35), (0, 0, 0), .92); part('mboot', 'sprue', FR, (-3.95, .1, -3.75), (0, 0, 62), .92)
part('pack', 'sprue', FR, (3.95, 0, 3.32), (0, 0, 0), .98); part('gaunt', 'sprue', FR, (3.95, 0, .88), (6, 0, -20), .92); part('wing', 'sprue', FR, (3.12, 0, -2.75), (0, 0, 0), .84); part('gear', 'sprue', FR, (4.05, 0, -3.72), (0, 0, 0), .9)
for x0, x1, z in ((-5, -4, 3.7), (-2.85, -4, 3.7), (-5, -4, 2.2), (-5, -4, -1.1), (-5, -4, -3.8), (5, 4, 3.9), (2.85, 4, 3.9), (5, 4, 2.9), (5, 4, .9), (2.85, 4, 1.15), (5, 3.4, -1.7), (2.85, 3.3, -2.8), (5, 4.42, -3.75)): gate((x0, 0, z), (x1, 0, z))
gate((-3.95, 0, .22), (-3.95, 0, -.3)); gate((-3.95, 0, -4.72), (-3.95, 0, -4)); gate((3.95, 0, -.45), (3.95, 0, .6)); gate((4.05, 0, -4.72), (4.05, 0, -4.12))
[tag(s, x, z) for s, x, z in (('A1', -5, 4.72), ('A2', 5, 4.72), ('B1', -5, .22), ('B2', 5, -.45), ('C1', -5, -4.72), ('C2', 5, -4.72), ('A', 0, 7.62))]
# bottom band: raised title plate, small parts
rbox('Plate', (3.25, .09, .98), 'sprue', FR, (0, 0, -6.15), .07); rim_ = [(-3.08, -.10, -7.0), (3.08, -.10, -7.0), (3.08, -.10, -5.3), (-3.08, -.10, -5.3), (-3.08, -.10, -7.0)]; tubes('Plate line', [(L(rim_[i], rim_[i+1], 8), .028) for i in range(4)], 'sprue', FR, 8)
text('SOME ASSEMBLY', .70, 'coral', (0, -.12, -6.02), font='ariblk.ttf', depth=.05, parent=FR); text('REQUIRED', .70, 'coral', (0, -.12, -6.78), font='ariblk.ttf', depth=.05, parent=FR, spacing=1.24)
for x in (-2.2, 0, 2.2): gate((x, 0, -7.62), (x, 0, -7.0)); gate((x, 0, -4.72), (x, 0, -5.3))
part('fist', 'sprue', FR, (-4.12, 0, -5.55), (0, 0, 15), .85); part('gear', 'sprue', FR, (-4.12, 0, -6.72), (0, 0, 0), .85); part('skirt', 'sprue', FR, (4.12, 0, -5.55), (0, 0, 0), 1.); part('gear', 'sprue', FR, (4.12, 0, -6.72), (0, 0, 0), .85)
for s in (-1, 1): gate((s*5, 0, -5.55), (s*4, 0, -5.55)); gate((s*5, 0, -6.72), (s*4.50, 0, -6.72))
# ------------------------------------------------- the hero, painted, climbing out
G = empty('Hero', (.05, -1.15, -4.36), (0, 0, 10)); G.scale = (1.36,)*3
P = Person(G, dict(top='under', fore='under', hand='black', pants='under', boot='black', sole='rubber', skin='black'), hip=(0, -.10, 1.92), chest=(9, 5, -8), head=(-6, -5, 8), hands=((-1.86, -.75, 4.86), (1.52, -1.50, 2.62)), poles=((-1, .5, -.6), (1.2, .3, -.7)), feet=((-.86, .10, .5), (.92, -1.05, .74)), knees=((-.35, -1, 0), (.35, -1, .1)), toes=((-.35, -1, 0), (.35, -1, .06)), seed=4, clamp=True, hand=('fist', 'fist'), step=.017)
P.skull.hide_render = True
for o in bpy.data.objects:
    if o.name.split('.')[0] in ('Boot', 'Sole'): o.hide_render = True
for f_ in P.ft: sculpt('Ankle', lambda p: gv(gv(gv(cap(p, (0, .02, 0), (0, .02, .62), .34), Z_(p)-.34), Z_(p)-.44), Z_(p)-.54), (-.45, -.45, -.4), (.45, .45, 1.02), .016, 'grey', f_)
part('helm', 'white', P.HB, (0, 0, .02)); rbox('Eye bed', (.60, .05, .20), 'black', P.HB, (0, -.52, .08), .03)
for s in (-1, 1):
    plate = [(s*x, z) for x, z in ((.12, -.02), (.52, .10), (.56, .20), (.44, .17), (.16, .07))]; mesh('Eye', [(x, -.585, z) for x, z in plate], [tuple(range(5)) if s < 0 else tuple(range(4, -1, -1))], 'cyan', P.HB, False); mesh('Ear fill', [(s*x, -.105, z) for x, z in ((.36, .66), (.60, .70), (.585, 1.20))], [(0, 1, 2)], 'coral', P.HB, False); rbox('Ear disc', (.07, .20, .20), 'coral', P.HB, (s*.74, .10, .02), .06); rivets([(s*.81, .10, .02)], [(s, 0, 0)], .10, 'gold', P.HB); mesh('Cheek mark', [(s*x, y, z) for x, y, z in ((.44, -.655, -.24), (.62, -.63, -.20), (.60, -.635, -.12), (.44, -.655, -.16))], [(0, 1, 2, 3)], 'coral', P.HB, False)
o = sculpt('Nose', lambda p: ell(p, (0, 0, 0), (.10, .07, .07)), (-.2,)*3, (.2,)*3, .012, 'black', P.HB); o.location = (0, -1.07, -.30); mesh('Brow gem', [(0, -.655, .60), (.10, -.665, .44), (0, -.67, .30), (-.10, -.665, .44)], [(0, 3, 2, 1)], 'coral', P.HB, False)
C_ = P.C; part('cplate', 'white', C_); rbox('Core ring', (.24, .05, .24), 'black', C_, (0, -.64, .10), .10); o = sculpt('Core', lambda p: np.maximum(np.abs(X_(p))+np.abs(Z_(p))-.17, np.abs(Y_(p))-.05), (-.22, -.1, -.22), (.22, .1, .22), .012, 'cyan', C_); o.location = (0, -.68, .10)
for s in (-1, 1): rbox('Vent', (.24, .03, .022), 'black', C_, (s*.50, -.735, .52), .01); rbox('Vent', (.24, .03, .022), 'black', C_, (s*.50, -.735, .43), .01); rbox('Collar', (.10, .36, .20), 'coral', C_, (s*.60, .02, 1.02), .05, rot_=(0, s*14, 0)); rivets([(s*.80, -.73, .62), (s*.18, -.73, .62)], [(0, -1, 0)]*2, .032, 'gold', C_)
text('07', .24, 'coral', (.50, -.728, .22), font='impact.ttf', depth=.003, parent=C_); [rbox('Ab', (.46-.05*i, .05, .11), 'grey', C_, (0, -.53, -.30-.25*i), .04) for i in range(3)]; rbox('Belt', (1.05, .56, .10), 'black', C_, (0, 0, -.98), .04); rbox('Buckle', (.24, .06, .15), 'gold', C_, (0, -.58, -.98), .04); part('pack', 'white', C_, (0, .82, .25))
for s in (-1, 1): part('wing', 'coral', C_, (s*.55, .95, .55), (0, 0, 0), 1.0).scale = (s*1.0, 1, 1.0)
for i, s in enumerate((-1, 1)):
    part('pad', 'white', P.up[i], (0, 0, -.06)); rbox('Pad stripe', (.17, .635, .03), 'coral', P.up[i], (0, 0, .40), .02); rbox('Pad band', (.635, .635, .045), 'coral', P.up[i], (0, 0, -.38), .02); part('gaunt', 'white', P.lo[i], (0, 0, -.52)); rbox('Gaunt light', (.05, .02, .16), 'cyan', P.lo[i], (0, -.665, -.50), .01); rbox('Elbow', (.30, .10, .14), 'grey', P.lo[i], (0, .46, 0), .05)
    part('greave', 'white', P.sh[i], (0, 0, -.44)); rbox('Knee', (.22, .10, .17), 'coral', P.sh[i], (0, -.70, .10), .07); part('mboot', 'white', P.ft[i], (0, 0, 0)); rbox('Toe', (.30, .12, .11), 'coral', P.ft[i], (0, -.90, -.24), .05); rbox('Sole2', (.57, .74, .06), 'black', P.ft[i], (0, -.22, -.49), .04); part('skirt', 'white', C_, (s*.58, -.60, -1.30), (-12, 0, 0)); rbox('Skirt mark', (.20, .02, .035), 'coral', C_, (s*.58, -.72, -1.44), .01, rot_=(-12, 0, 0))
    rivets([(x, -.560, z) for x in (-.42, .42) for z in (.22, .02)], [(0, -1, 0)]*4, .030, 'grey', P.sh[i])
for s in (-1, 1):
    [tubes('Hose', [(spline([(s*(.58+.13*j), -.50, -.80), (s*(.72+.13*j), -.68, -.55), (s*(.74+.12*j), -.60, -.20), (s*(.70+.10*j), -.50, .05)], 60), .055+.007*np.sign(np.sin(np.linspace(0, 90, 60))))], 'grey', C_, 12) for j in range(2)]
    [mesh('Hazard', [(s*.80+.05*j-.07+dx, -.627, z) for dx, z in ((0, .02), (.028, .02), (.058, .10), (.030, .10))], [(0, 1, 2, 3)], 'ink', C_, False) for j in range(4)]
for i in (0, 1):
    text('FOX-07', .15, 'ink', (0, -.632, .02), font='ariblk.ttf', depth=.002, parent=P.up[i]); text('NO STEP', .075, 'ink', (0, -.568, -.20), font='arialbd.ttf', depth=.002, parent=P.sh[i]); rivets([(x, -.628, -.10) for x in (-.5, .5)], [(0, -1, 0)]*2, .032, 'gold', P.up[i]); rivets([(x, -.562, z) for x in (-.45, .45) for z in (-.24, -.76)], [(0, -1, 0)]*4, .028, 'grey', P.lo[i])
    [rbox('Knuckle', (.075, .03, .06), 'grey', P.ha[i], (-.285+.19*j, -.44, .02), .025) for j in range(4)]
# gate stubs still on him, unpainted
def stub(e, p, d): d = V(d).normalized(); t = np.linspace(0, 1, 8); tubes('Stub', [([tuple(V(p)+d*.34*x) for x in t], .085-.02*t)], 'sprue', e, 10); rivets([tuple(V(p)+d*.325)], [tuple(d)], .070, 'sprue', e)
stub(P.HB, (.30, 0, .64), (.1, 0, 1)); stub(P.up[1], (.58, 0, .02), (1, 0, .1)); stub(P.up[0], (-.58, 0, .02), (-1, 0, .1)); stub(P.lo[1], (.52, 0, -.5), (1, 0, 0)); stub(P.sh[0], (-.54, 0, -.45), (-1, 0, 0)); stub(P.sh[1], (.54, 0, -.45), (1, 0, 0))
# a torn length of runner in his raised fist, chips in the air
bpy.context.view_layer.update(); hp = P.ha[0].matrix_world.translation; C = spline([tuple(hp+V(o)) for o in ((-1.25, -.25, -.52), (-.6, -.12, -.22), (0, -.05, 0), (.75, -.1, .32), (1.5, -.35, .42))], 60); r = np.full(60, RR); r[:4] = (.03, .08, .10, .12); r[-4:] = (.12, .10, .08, .03); r[0] = r[-1] = .002; tubes('Torn bar', [(C, r)], 'sprue', None, 16)
for _ in range(70): c_ = q.choice(((-2.4, 2.4), (-2.5, -1.), (2.5, .5), (2.4, -2.2), (-1, 3.8), (1.2, -3.7))); s = q.uniform(.02, .075); rbox('Chip', (s, s*.7, s*q.uniform(.8, 2.4)), 'sprue', None, (c_[0]+q.gauss(0, .55), -.6+q.gauss(0, .9), c_[1]+q.gauss(0, .55)), s*.2, 2, rot_=(q.uniform(0, 180), q.uniform(0, 180), 0))
# ------------------------------------------------- flat colour wall and light
k = pbr('wall', (.72, .055, .040), .75, 0, .2); mesh('Wall', [(-40, 3.2, -40), (40, 3.2, -40), (40, 3.2, 40), (-40, 3.2, 40)], [(0, 1, 2, 3)], 'wall', None, False)
world((1, .86, .80), .16); studio(.7); lamp('Key', (-9, -13, 13), (0, 0, 0), 1.8, 3000, (1, .94, .87)); lamp('Fill', (11, -14, -2), (0, 0, 0), 6, 420, (.90, .93, 1)); lamp('Top', (3, -3, 13), (0, 0, 0), 3, 1100, (1, .95, .9)); lamp('Wall', (0, -24, 0), (0, 3, 0), 14, 560, (1, .93, .88))
camera((0, -36, 0), (0, 0, 0), 73, fstop=16); shoot()
