"""Motion for FREEFALL. Loaded by ff.py when ANIM=1. Every shot: seconds, keys, and the shot's build function run again for each frame at time T_.
A key is (time, value, ease): 's' smooth, 'l' even, 'o' fast then slow, 'i' slow then fast, 'c' cut. Keys not named keep the value of the still."""
E_ = dict(s=lambda x: x*x*(3-2*x), l=lambda x: x, o=lambda x: 1-(1-x)**3, i=lambda x: x**3, c=lambda x: 0*x)
def kf(t, K):
    if t <= K[0][0]: return np.array(K[0][1], 'f8')
    for a, b in zip(K, K[1:]):
        if t < b[0]: x = E_[b[2] if len(b) > 2 else 's']((t-a[0])/(b[0]-a[0])); return np.array(a[1], 'f8')*(1-x)+np.array(b[1], 'f8')*x
    return np.array(K[-1][1], 'f8')
def run_(t, f=2.6, a=46): p = 2*pi*f*t; return a*sin(p), -a*sin(p)
STEP = lambda t0, f, n: [t0+i/f for i in range(n)]
BLOW = (.55, 1.45, 2.3, 3.2, 4.15)                                                   # shot 8, one blow per room
MOVES = {
 1: dict(T=2.0, k=dict(sv=[(0, (.56, .43, 15)), (.72, (.60, .45, 12.5)), (.80, (.61, .47, 13.4), 'o'), (2., (.585, .48, 15.5), 'o')], L=[(0, (12, 34)), (.42, (30, 40)), (.72, (98, -12), 'i')], R=[(0, (8, 38)), (.42, (26, 44)), (.72, (98, -12), 'i')], head=[(0, -4), (.6, 8), (2, 2)], rot=[(0, (2, 0, 4)), (.72, (-4, 4, 8)), (.95, (14, 5, 8), 'o'), (2., (6, 2, 6))], cam=[(0, (2.2, -14.5, 1.2), ), (.75, (0, -12, 2.2)), (2., (-1.2, -12.6, 2.4))], roll=[(0, 14), (.75, -9), (2., -5)], lens=[(0, 21), (.75, 25), (2, 26)]), hits=[(.74, 1.)], bd=[(0, (18, 18, 20, 30)), (.72, (4, 4, 14, 22)), (.85, (34, 34, 30, 40), 'o'), (2, (18, 18, 20, 28))]),
 2: dict(T=3.0, k={'sv': [(0, (.40, .60, 6.5)), (1.5, (.31, .67, 15)), (3., (.30, .675, 16))], 'B.sp': [(0, (.58, .30, 74)), (1.5, (.59, .33, 23)), (3., (.585, .335, 20))], 'cam': [(0, (-3.4, -14, -3.6)), (1.5, (-2.6, -19, -5.4)), (3., (-2., -20.2, -5.8))], 'roll': [(0, -8), (1.6, 4), (3, 6)], 'B.ArmL': [(0, (-4, -8, 0)), (1.0, (-4, -8, 0)), (1.6, (-20, -62, 0), 'o')], 'B.ArmR': [(0, (-4, 8, 0)), (1.0, (-4, 8, 0)), (1.6, (-20, 62, 0), 'o')], 'B.Head': [(0, (34, 0, 0)), (1.2, (34, 0, 0)), (1.8, (8, 0, 0))]}, wings=.62, bd=[(0, (14, 14, 14, 14))]),
 3: dict(T=4.0, k=dict(sv=[(0, (.50, .60, 13.5)), (1.2, (.62, .50, 12.3)), (2.3, (.60, .47, 11.6)), (2.65, (.50, .26, 13), 'o'), (3.15, (.42, .42, 12)), (4., (.46, .55, 9.5))], cam=[(0, (-7, -13, 6.5)), (1.4, (-4.4, -11.5, 4.6)), (2.6, (-2.5, -11, 3.4)), (4, (1.5, -10.5, 5.2))], at=[(0, (.5, 9, 2.)), (4., (1.2, 9, 3.4))], roll=[(0, 14), (1.4, -9), (2.7, -14), (4., 12)], head=[(0, -26)], rot=[(0, (30, 8, 172)), (1.3, (34, -6, 172)), (2.4, (30, -4, 174)), (2.7, (14, -16, 180)), (3.2, (36, 12, 184)), (4, (32, 4, 180))], off=[(0, (800, 300)), (4, (900, 1500), 'l')], **{'B.sp': [(0, (.30, .22, 46)), (4., (.60, .22, 25))]}), gait=[(0, 1), (2.3, 1), (2.45, 0), (3.05, 0), (3.2, 1)], hits=[(2.38, .4), (3.12, .6)], bd=[(0, (60, 60, 46, 46))]),
 4: dict(T=3.0, k={'sv': [(0, (.10, .60, 46)), (.55, (.12, .60, 44)), (.56, (.18, .58, 28), 'l'), (1.35, (.20, .58, 27)), (1.36, (.23, .56, 18), 'l'), (2.0, (.28, .545, 15), 'i'), (2.2, (.25, .55, 15.4), 'o'), (3., (.20, .55, 16.5))], 'B.sp': [(0, (.90, .42, 46)), (.55, (.88, .42, 44)), (.56, (.82, .44, 28), 'l'), (1.35, (.80, .44, 27)), (1.36, (.80, .46, 19), 'l'), (2.0, (.72, .47, 15.5), 'i'), (2.2, (.75, .46, 16), 'o'), (3., (.82, .44, 17.5))], 'L': [(0, (30, 30)), (1.7, (40, 30)), (2.0, (108, 10), 'i')], 'R': [(0, (-20, 30)), (1.7, (-60, 30)), (2.0, (96, 6), 'i')], 'off': [(0, (4200, 900)), (3, (4900, 1300), 'l')], 'roll': [(0, -3), (2., 7), (3, 12)]}, fl=[(0, .06), (.12, .06), (.17, 1.1, 'l'), (.55, .06, 'o'), (.95, .06), (1.0, 1.2, 'l'), (1.35, .08, 'o'), (1.96, .10), (2.02, 1.5, 'l'), (2.9, .42, 'o')], hits=[(2.02, 1.3)], bd=[(0, (20, 40, 20, 30)), (2, (6, 6, 14, 30))]),
 5: dict(T=3.0, k={'sv': [(0, (.36, .66, 9.5)), (1.2, (.27, .68, 11)), (3., (.25, .70, 11.5))], 'B.sp': [(0, (.64, .33, 18)), (1.45, (.60, .40, 16)), (1.52, (.585, .41, 16.5), 'l'), (1.9, (.50, .33, 23), 'o'), (3, (.46, .24, 34), 'o')], 'B.rot_': [(0, (6, 0, 6)), (1.45, (-6, 6, 10)), (1.75, (-34, 40, 30), 'o'), (3, (-50, 96, 44), 'o')], 'L': [(0, (60, 40)), (.45, (120, 30), 'i'), (.9, (70, 60)), (1.45, (128, 4), 'i'), (3, (92, 30))], 'R': [(0, (20, 30)), (.9, (60, 40)), (1.45, (84, 0), 'i'), (3, (40, 30))], 'rot': [(0, (-4, 6, 178)), (.9, (-16, -26, 214)), (1.45, (10, 14, 186), 'i'), (3, (-4, 2, 190))], 'cam': [(0, (-3.2, -12.5, -5.5)), (1.5, (-5.6, -12.5, -7.6)), (3, (-7.6, -11.4, -6.4))], 'roll': [(0, 8), (1.45, -14), (3, -4)], 'off': [(0, (4200, 900)), (3, (4600, 1500), 'l')]}, fl=[(0, .16), (1.44, .14), (1.5, .9, 'l'), (2.1, .16, 'o')], hits=[(.45, .4), (1.48, 1.6)], bd=[(0, (30, 30, 20, 34)), (1.45, (8, 8, 20, 40)), (3, (26, 30, 16, 24))]),
 6: dict(T=3.0, k={'sv': [(0, (.36, .72, 9)), (3, (.27, .77, 14))], 'B.sp': [(0, (.80, .62, 24)), (3, (.76, .73, 17))], 'A.sp': [(0, (.52, .33, 120)), (3, (.5, .30, 36), 's')], 'cam': [(0, (-2.2, -13.5, -4.6)), (3, (-1.2, -13.5, -4.6))], 'lens': [(0, 31), (3, 25)], 'A.Head': [(0, (34, 0, 0)), (1.4, (30, 0, 0)), (2.6, (12, 0, 0))], 'head': [(0, -6), (1.6, -22)], 'rot': [(0, (2, 0, 158)), (1.6, (0, 0, 172))], 'off': [(0, (4200, 900)), (3, (4260, 1000), 'l')]}, lit={'A': [(0, .02), (1.1, .10), (2.4, 1.)]}, fl=[(0, .03), (3, .05)], shake=.4, bd=[(0, (14, 14, 14, 14))]),
 7: dict(T=3.0, k={'sv': [(0, (.40, .52, 10)), (.62, (.38, .56, 10)), (.72, (.36, .64, 10.5), 'o'), (3, (.42, .60, 14))], 'A.sp': [(0, (.40, -.10, 46)), (.64, (.42, .33, 21), 'i'), (.8, (.42, .37, 24), 'o'), (3, (.45, .33, 30))], 'rot': [(0, (2, 0, 172)), (.62, (-4, 0, 180)), (.8, (-26, 10, 186), 'o'), (3, (-10, 24, 196))], 'L': [(0, (30, 30)), (.5, (40, 40)), (.72, (74, 50), 'o'), (3, (88, 60))], 'R': [(0, (26, 34)), (.5, (36, 44)), (.72, (66, 54), 'o'), (3, (60, 70))], 'legs': [(0, (10, 6)), (.72, (-26, 30), 'o'), (3, (10, 34))], 'roll': [(0, -4), (.62, 0), (.8, 12, 'o'), (3, 26)], 'off': [(0, (2200, 5200)), (.66, (2300, 5300), 'l'), (3, (2700, 6400), 'l')], 'alt': [(0, 420), (.66, 400), (3, -250, 'l')]}, fl=[(0, .08), (.62, .08), (.70, .9, 'l'), (1.3, .12, 'o')], hits=[(.68, 2.)], shake=1.6, bd=[(0, (20, 20, 14, 20)), (.75, (50, 44, 20, 50), 'o')]),
 8: dict(T=5.0, k={'sv': [(0, (.40, .62, 13)), (.55, (.42, .56, 12.6), 'i'), (.8, (.32, .68, 12.5), 'o'), (1.45, (.50, .55, 12.5), 'i'), (1.75, (.62, .66, 12.8), 'o'), (2.3, (.50, .52, 12.4), 'i'), (2.6, (.36, .64, 12.5), 'o'), (3.2, (.46, .50, 12), 'i'), (3.5, (.34, .66, 12), 'o'), (4.15, (.46, .52, 11), 'i'), (5, (.58, .62, 10), 'o')], 'B.sp': [(0, (.62, .16, 20)), (.55, (.60, .32, 16), 'i'), (.8, (.64, .28, 16.5), 'o'), (1.45, (.38, .30, 16), 'i'), (1.8, (.32, .26, 17), 'o'), (2.3, (.60, .31, 16), 'i'), (2.6, (.68, .26, 17), 'o'), (3.2, (.62, .31, 16), 'i'), (3.6, (.66, .24, 17.4), 'o'), (4.15, (.58, .30, 15.5), 'i'), (5., (.30, .12, 24), 'o')], 'R': [(0, (96, 40)), (.45, (20, 60)), (.55, (118, 10), 'i'), (1.3, (40, 60)), (2.2, (0, 60)), (2.3, (120, 10), 'i'), (3.1, (60, 50)), (4., (-40, 60)), (4.15, (130, 0), 'i'), (5, (60, 40))], 'L': [(0, (60, 40)), (1.3, (-30, 50)), (1.45, (124, 6), 'i'), (2.2, (60, 50)), (3.05, (-30, 60)), (3.2, (124, 0), 'i'), (4., (70, 40)), (5, (110, 30))], 'rot': [(0, (-20, 0, 170)), (.8, (-28, -10, 150), 'o'), (1.45, (-6, 16, 190)), (1.8, (-24, 24, 214), 'o'), (2.3, (-4, -8, 176)), (2.6, (-26, -18, 146), 'o'), (3.2, (-4, 6, 180)), (3.6, (-28, -6, 156), 'o'), (4.15, (2, 0, 176)), (5, (-14, 16, 196))], 'B.rot_': [(0, (54, 0, 6)), (1.45, (48, -14, -10)), (2.4, (54, 10, 14)), (4.15, (50, 8, 10)), (5, (10, 60, 30), 'o')], 'B.ArmR': [(0, (-150, 20, 0)), (.55, (-70, 6, 0), 'i'), (1.2, (-150, 20, 0)), (1.45, (-80, 0, 0), 'i'), (2.1, (-150, 20, 0)), (2.3, (-70, 6, 0), 'i'), (3., (-150, 20, 0)), (3.2, (-70, 6, 0), 'i'), (4., (-150, 20, 0)), (5, (-20, 70, 0))], 'roll': [(0, 6), (.8, -7), (1.8, 9), (2.7, -8), (3.6, 7), (5, -10)]}, fall=(0, 78), hits=[(x, .9) for x in BLOW], shake=1.3, bd=[(0, (30, 30, 30, 40)), (5, (36, 30, 40, 30))]),
 9: dict(T=3.0, k=dict(v=[(0, (.8, -3.3, 62)), (3, (-.4, -3.3, -34), 'l')], cam=[(0, (-2.6, -5.0, 72)), (3, (-2.4, -6.0, -21), 'l')], at=[(0, (1.6, -5.2, 36)), (3, (.8, -6.1, -57), 'l')], roll=[(0, 64), (1.4, 34), (3, 14)], rot=[(0, (112, 0, 4)), (3, (108, 0, -4))], head=[(0, -34)], **{'B.sp': [(0, (.80, .20, 60)), (3, (.66, .22, 26))]}), gait=[(0, 1.)], hits=[(x, .45) for x in (.3, .8, 1.3, 1.85, 2.4)], shake=1.3, bd=[(0, (60, 60, 46, 46))]),
 10: dict(T=3.0, k={'orb': [(0, -118), (2.6, 0, 's'), (3, 7)], 'B.sp': [(0, (.18, .06, 34)), (2.4, (.30, .24, 20)), (3, (.31, .25, 19))], 'A.sp': [(0, (.80, .40, 46)), (2.4, (.74, .36, 34)), (3, (.735, .355, 33))], 'L': [(0, (30, 40)), (2.4, (74, 66))], 'R': [(0, (26, 44)), (2.4, (70, 72))], 'head': [(0, 14), (2.6, -6)], 'rot': [(0, (4, 0, 14)), (2.4, (-8, 0, 14))]}, shake=.5, bd=[(0, (20, 20, 6, 14))]),
 11: dict(T=2.0, k={'L': [(0, (-40, 60)), (.42, (-56, 60)), (.66, (100, 26), 'i')], 'R': [(0, (-34, 60)), (.42, (-50, 60)), (.66, (96, 34), 'i'), (2, (60, 44))], 'rot': [(0, (-14, 0, 180)), (.42, (-20, 0, 178)), (.66, (18, -8, 190), 'i'), (2, (10, -8, 190))], 'sv': [(0, (.40, .66, 9)), (.45, (.36, .69, 9.5)), (.8, (.27, .73, 13), 'o'), (2, (.26, .74, 13.6))], 'A.Head': [(0, (6, 0, 0)), (.84, (4, 0, 0)), (.98, (-26, 14, 10), 'o'), (2, (-14, 8, 6))], 'A.sp': [(0, (.58, .33, 32)), (.84, (.57, .33, 32)), (1.05, (.56, .36, 37), 'o'), (2, (.56, .37, 40))], 'roll': [(0, 6), (.8, -8), (2, -11)]}, hits=[(.88, 2.)], ink=.90, bd=[(0, (40, 40, 16, 26)), (.66, (4, 4, 14, 30), 'i'), (2, (20, 20, 14, 26))]),
 12: dict(T=3.0, k={'v': [(0, (.4, 3.0, 46)), (.5, (.4, 3., 6.9), 'i'), (.62, (.4, 3., 6.5), 'o'), (3, (.4, 3., 6.9))], 'A.pos': [(0, (.4, -1, 41.6)), (.5, (.4, -1, 2.2), 'i'), (.62, (.4, -1, 2.6), 'o'), (3, (.4, -1, 2.4))], 'cam': [(0, (7.5, -13, 57.)), (.5, (4.4, -12.5, 16.), 'i'), (.8, (2.8, -11.5, 9.), 'o'), (3, (1.2, -14.5, 11.8))], 'at': [(0, (.2, 2.2, 44)), (.5, (.1, 3.2, 6.5), 'i'), (3, (.1, 3.2, 6.2))], 'L': [(0, (-44, 34)), (.34, (-54, 30)), (.5, (24, 4), 'i'), (3, (20, 8))], 'R': [(0, (-44, 34)), (.34, (-54, 30)), (3, (-70, 34))], 'rot': [(0, (4, 0, 4)), (.5, (26, 0, 6), 'i'), (3, (18, 0, 6))], 'roll': [(0, -10), (.5, 5), (3, 1)]}, crater=[(0, .02), (.49, .02), (.62, 1., 'o')], hits=[(.5, 2.6)], bd=[(0, (20, 30, 40, 20)), (.5, (6, 40, 60, 40), 'i')]),
 13: dict(T=4.0, k=dict(v=[(0, (-.2, 6.6, 2.95)), (4., (0, -1.4, 2.95), 'l')], cam=[(0, (-2.6, .6, 4.6)), (1.4, (-2.4, -3.4, 3.4)), (4, (-1.5, -14.6, 1.7))], at=[(0, (.5, 9, 4.7)), (1.4, (.3, 7.5, 4.6)), (4, (.2, 6, 5.0))], lens=[(0, 38), (4, 27)], roll=[(0, -6), (4, -2)], head=[(0, 10), (2, 2), (4, 4)]), gait=[(0, .36)], gf=.95, shake=.35, bd=[(0, (14, 14, 14, 14))]),
 14: dict(T=3.0, k=dict(cam=[(0, (1.7, -9.2, 3.0)), (1., (1.8, -9.6, 2.8)), (3, (2.4, -12.4, 2.3))], L=[(0, (40, 10)), (.62, (92, 2)), (.72, (74, 4), 'o'), (1.4, (74, 4)), (2.4, (6, 10))], head=[(0, 8), (.7, 12), (1.8, 2)], roll=[(0, -3), (3, 3)]), hits=[(1.42, 1.3)], shake=.4, bd=[(0, (20, 14, 6, 6)), (.62, (30, 12, 6, 6)), (.72, (56, 12, 6, 6), 'o'), (2.4, (14, 14, 6, 6))], black=(2.72, 2.95)),
}
if q_('SET', '1') == '2': exec(compile((ME/'ff2_move.py').read_text(encoding='utf8'), 'ff2_move', 'exec'))
MV = MOVES[N_]; KEYS = MV['k']
# ---------------------------------------------------------------- limbs, cloth, wings
if 'COL' not in F: F['COL'] = COL
_J = J; J = JV; exec(compile((ME/'../../../skills/vail/engine/fight/joints.py').read_text(encoding='utf8'), 'joints', 'exec'), F); _c = (ME.parents[1]/'hunt/film/chase.py').read_text(encoding='utf8'); exec(compile(_c[_c.index('def limbs():'):_c.index("if 'COL' not in F")], 'limbs', 'exec')); KL = limbs(); VEIL = [o for o in VEIL if o.name in bpy.data.objects]
def cov(o): v = np.empty(len(o.data.vertices)*3, 'f4'); o.data.vertices.foreach_get('co', v); return v.reshape(-1, 3)
FLAGS = [(o, cov(o), f['s']) for f in FOES.values() for o in f['obs'] if o.name.split('.')[0] in ('Mantle', 'Cloak', 'Blindfold tail')]
def wave(t):
    for i, (o, v, s) in enumerate(FLAGS): d = np.linalg.norm(v-v[:1], axis=1); w = np.minimum(d/2.4, 1.4)**1.5; q = v.copy(); sp = 9. if s < 2 else 3.6; q[:, 1] += w*.20*np.sin(d*2.1-t*sp+i); q[:, 2] += w*.15*np.sin(d*1.7-t*sp*.83+2*i+v[:, 0]); o.data.vertices.foreach_set('co', q.ravel()); o.data.update()
WINGS = []
if 'B' in FOES:
    f = FOES['B']; T0_ = f['J']['Torso']; bl = [o for o in T0_.children if o.name.startswith('Sword blade')]; gr = [o for o in T0_.children if o.name.split('.')[0] == 'Sword']; WINGS = [(b, e, e.matrix_local.copy()) for b, e in zip(sorted(bl, key=lambda o: o.name), sorted(gr, key=lambda o: o.name))]
def wings(t):
    for i, (b, e, Mx) in enumerate(WINGS):
        x = 1. if 'wings' not in MV else max(.001, min(1, (t-MV['wings']-.075*(i % 6))/.32)); x = x if x >= 1 else 1.001*(1+2.7*(x-1)**3+1.7*(x-1)**2) if x > .001 else .001; bob = D(1.6*sin(t*3.1+i*1.3)); Mn = Mx@Matrix.Rotation(bob, 4, 'Y')@Matrix.Scale(max(x, .001), 4); e.matrix_local = Mn; b.matrix_local = Mn@Mx.inverted(); b.hide_render = e.hide_render = x < .01; [setattr(c_, 'hide_render', x < .01) for c_ in e.children]
# ---------------------------------------------------------------- every frame: camera, bodies, things in the air
from mathutils import noise as mn
TG0 = sum(MOVES[k]['T'] for k in MOVES if k < N_) if q_('SET', '1') == '2' else 0.
def jit(t, s): return np.array([mn.noise(V(((t+TG0)*s, 7.3*k+1.7, .5))) for k in range(3)])
still = {k: (list(v) if isinstance(v, (tuple, list)) else v) for k, v in SH.items()}; FD = {f['kind']: dict(f) for f in still.get('foes', ())}; SKY = dict(SH['sky']) if SH.get('sky') else None; ORB0 = None; rng = SH.get('sky')
SUNS = [(o, o.data.energy) for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'SUN']; W0_ = W0[1]; ROAD = [o for o in bpy.data.objects if o.name.startswith('Road')]
for o in [o for o in bpy.data.objects if o.type == 'LIGHT' and o.name.split('.')[0] in ('Key', 'RimL', 'RimR', 'Low')]: bpy.data.objects.remove(o)
TMP = [o for o in _bt if o not in KEEP]; bpy.context.scene.camera = c; pos0 = None
def clear():
    for o in TMP:
        try: d = o.data; bpy.data.objects.remove(o); (d and d.users == 0) and (bpy.data.meshes.remove(d) if isinstance(d, bpy.types.Mesh) else bpy.data.lights.remove(d) if isinstance(d, bpy.types.Light) else None)
        except ReferenceError: pass
    TMP.clear()
for C_ in [x for x in bpy.data.collections if x.name.startswith('Lit')]: bpy.data.collections.remove(C_)
LITC.clear()
def camlocal(t):
    q = (V(SH['at'])-V(SH['cam'])).to_track_quat('-Z', 'Y')@Quaternion((0, 0, 1), D(SH.get('roll', 0))); return V(SH['cam']), q
def put(t):
    global T_
    T_ = t; G_ = globals(); clear()
    for k, K in KEYS.items():
        if '.' in k: continue
        if k in ('off', 'alt', 'dark', 'cover', 'storm'): SKY[k] = tuple(kf(t, K)) if k == 'off' else float(kf(t, K)); continue
        if k == 'seam': cfg['seams'] = float(kf(t, K)); continue
        x = kf(t, K); SH[k] = float(x) if x.ndim == 0 else tuple(x)
    if 'fall' in MV: z = -MV['fall'][0]-MV['fall'][1]*(t/MV['T']); G_['FALLZ'] = z; SH['cam'] = tuple(npa(still['cam'])+npa((0, 0, z))); SH['at'] = tuple(npa(still['at'])+npa((0, 0, z)))
    v = V(UW(*SH['sv'])) if 'sv' in SH else V(SH['v']); SH['v'] = tuple(v)
    R3 = Euler([D(a) for a in npa(SH['rot'])+jit(t, 1.1)*4]).to_matrix(); g_ = float(kf(t, MV['gait'])) if 'gait' in MV else 0; lg = np.array(SH['legs'], 'f8'); L, R = npa(SH['L']).astype('f8'), npa(SH['R']).astype('f8')
    if g_: a, b = run_(t, MV.get('gf', 2.9)); lg = lg*(1-min(1, g_))+npa((a, b))*g_; L = L*(1-min(1, g_)*.8)+npa((b*1.1*g_, 0)); R = R*(1-min(1, g_)*.8)+npa((a*1.1*g_, 0)); v = v+V((0, 0, abs(sin(2*pi*MV.get('gf', 2.9)*t))*(-.10 if g_ < .5 else -.0)))
    cfg.update(T=17.6+t+TG0, s=t+TG0, wind=still.get('wind', 1.7), pose=dict(L=tuple(L+jit(t+3, 1.7)[:2]*4), R=tuple(R+jit(t+9, 1.7)[:2]*4), legs=(9, 12), head=float(SH['head']), lean=0, twist=(0, 0, 0))); VV.update(cfg); JV['Leg_L'].rotation_quaternion = Euler((D(lg[0]), D(8 if g_ < .1 else 2), 0)).to_quaternion(); JV['Leg_R'].rotation_quaternion = Euler((D(lg[1]), D(-9 if g_ < .1 else -2), 0)).to_quaternion(); VV.rig.rotation_euler = R3.to_euler(); VV.rig.location = v-R3@V((0, 0, 2.9)); VV.flutter(cfg)
    bd = kf(t, MV['bd']); kn = (0, 0) if not g_ else (max(0, -lg[0])*.9*g_, max(0, -lg[1])*.9*g_); KL['Arm_R'].bend(float(bd[0])); KL['Arm_L'].bend(float(bd[1])); KL['Leg_L'].bend(float(bd[2]*(1-g_)+kn[0]+6*g_)); KL['Leg_R'].bend(float(bd[3]*(1-g_)+kn[1]+6*g_)); bpy.context.view_layer.update()
    for kd, f in FOES.items():
        d = FD[kd]; gk = lambda n, df: (kf(t, KEYS[kd+'.'+n]) if kd+'.'+n in KEYS else npa(df))
        for n in f['pose0']: f['J'][n].rotation_euler = [D(a) for a in gk(n, f['pose0'][n])+(jit(t+len(n)*3, .8)*3 if n != 'Hip' else 0)]
        f['root'].rotation_euler = [D(a) for a in gk('rot_', d.get('rot_', (0, 0, 0)))+jit(t+5, .7)*3]; bpy.context.view_layer.update(); an = d.get('anchor', ('Torso', (0, 0, 1.2))); tg = V(UW(*(gk('sp', d['sp'])))) if 'sp' in d else V(gk('pos', d.get('pos', (0, 0, 0)))); f['root'].location += tg-f['J'][an[0]].matrix_world@V(an[1])
    wings(t); wave(t); bpy.context.view_layer.update()
    if 'crater' in MV:
        for o in ROAD: o.scale.z = float(kf(t, MV['crater']))
    # camera, with a hand holding it and the shock of every hit
    p, q = camlocal(t)
    if 'orb' in SH: Mo = Matrix.Rotation(D(SH['orb']), 4, 'Z'); p = v+Mo@(p-v); q = (Mo.to_quaternion())@q
    sk = MV.get('shake', 1.); hit = sum(a*math.exp(-(t-h)*7) for h, a in MV.get('hits', ()) if t >= h); n1, n2 = jit(t, 1.3), jit(t+40, 11.); p = p+q@V((n1*.16*sk+n2*.42*hit).tolist()); q = q@Euler([D(a) for a in n1[::-1]*.9*sk+n2[::-1]*3.4*hit]).to_quaternion(); c.location = p; c.rotation_mode = 'QUATERNION'; c.rotation_quaternion = q; c.data.lens = SH['lens']; c.data.dof.focus_distance = max(1., (v-p).length); G_['vd'] = np.array(q@V((0, 0, -1)))
    fl = float(kf(t, MV['fl'])) if 'fl' in MV else None
    if SKY and fl is not None: SKY['flash'] = fl
    for o, e in SUNS: o.data.energy = e*(1 if fl is None or not o.name.startswith('Flash') else .15+2.2*fl)
    old = set(bpy.data.objects); CNT.clear()
    for k_, o_ in CACHE.items():
        if k_[0] == 'sword': o_.matrix_world = Matrix.Translation((0, -900, -900))
    if still.get('build'): still['build'](G_)
    if not still.get('noveil'): vk = still.get('vk', 1.15)*(1 if fl is None or N_ != 4 else .25+fl); rig3(np.array(v), 1, 800*vk, 2500*vk**.5, (.86, .93, 1.), (.45, .70, 1.), 1, still.get('vs', 1), VEIL)
    for kd, fk in still.get('fl', {}).items(): f = FOES[kd]; li = float(kf(t, MV['lit'][kd])) if kd in MV.get('lit', {}) else 1; rig3(np.array(f['J']['Torso'].matrix_world@V((0, 0, 1.2))), 1.25*f['s'], fk[0]*li, fk[1]*li, (.86, .92, 1.), f['K']['rim'], 1, fk[2] if len(fk) > 2 else -1, f['obs'])
    TMP.extend(o for o in set(bpy.data.objects)-old-KEEP); bpy.context.view_layer.update()
    mw = q.to_matrix(); pr = lambda P: (lambda a: [a.x*2-1, a.y*2-1, a.z])(w2c(S, c, V(P))); jd = dict(t=t+100*N_, shot=N_, eye=list(p), R=list(mw.col[0]), U=list(mw.col[1]), F=list(-mw.col[2]), lens=SH['lens'], sky=SKY, core={'1': pr(v)}, amt=still.get('aura', {}), flow=still.get('flow', (.1, 1.)), haze=still.get('haze'), ev=still.get('ev', 1.), grade=still.get('grade', []))
    if 'hs' in MV: jd['hs'] = float(kf(t, MV['hs']))
    if 'DUMP' in MV: A_ = FOES['A']['J']['ForeR'].matrix_world@V((0, 0, -1.2)); q3 = pr(A_); print('DUMP', round(t, 3), [round((q3[0]+1)/2, 4), round((1-q3[1])/2, 4), round(q3[2], 3)], flush=True)
    if 'au1' in MV: jd['amt'] = dict(jd['amt'], **{'1': jd['amt'].get('1', 0)*float(kf(t, MV['au1']))})
    if 'black' in MV: a, b = MV['black']; jd['ev'] *= max(0., 1-max(0, (t-a)/(b-a)))
    if 'ink' in MV and abs(t-MV['ink']) < .5/FPS+1e-4: jd['ink'] = 1
    for kd, f in FOES.items(): a = pr(f['J']['Torso'].matrix_world@V((0, 0, 1.2))); jd['core']['2' if kd == 'B' else '3'] = [a[0], a[1], a[2]/f['s']]; (kd in MV.get('lit', {})) and jd['amt'].__class__ and jd.update(amt=dict(jd['amt'], **{'2' if kd == 'B' else '3': jd['amt']['2' if kd == 'B' else '3']*float(kf(t, MV['lit'][kd]))}))
    return jd
FPS = FL('FPS', 12); a, b = [float(x) for x in q_('SPAN', '0:99').split(':')]; OFF = sum(MOVES[k]['T'] for k in MOVES if k < N_); exec(src_.replace('bpy.ops.render.render(write_still=True)', 'None'), globals()); shoot(bounces=int(FL('BN', 4)), transparent=bool(SH.get('sky')), z=True); S.cycles.use_denoising = True; done = 0; t0 = time.time()
if q_('GPU'): S.cycles.denoising_use_gpu = True
bpy.context.preferences.edit.use_global_undo = False
for i in range(int(round(MV['T']*FPS))):
    n = int(round(OFF*FPS))+i; fp = '%s/%04d' % (OUT, n)
    if not (a <= i/FPS < b) or (i % int(FL('EVERY', 1))) or os.path.exists(fp+'.exr') or os.path.exists(fp+'.png') or os.path.exists('%s/../p/%04d.png' % (OUT, n)): continue
    jd = put(i/FPS); S.render.filepath = fp+'.tmp.exr'; bpy.ops.render.render(write_still=True); json.dump(jd, open(fp+'.json', 'w')); os.replace(fp+'.tmp.exr', fp+'.exr'); done += 1
print('MOVED shot %d frames %d in %.0f s' % (N_, done, time.time()-t0))
