"""storm5.py: the rule-book look for the scene where Veil comes back and fights Gravity (9H to 11R).
Two colours fight each other: Veil and the first god are cold blue, Gravity is a burning orange sun. Everything else stays near black."""
from math import sin, cos, pi, exp, radians
import look5 as L5
from look5 import ss
IDS = '9A 9B 9C 9D 9H 9I 9J 9K 9N 9L 9M 11A 11B 11C 11E 11F 11G 11H 11I 11J 11K 11T 11L 11M 11N 11O 11P 11Q 11R'.split()
# how open the burning god is, at the start and at the end of each shot
FIRE = {'9H': (.10, .10), '9I': (.10, .10), '9J': (.10, .10), '9K': (.10, .10), '9N': (.10, .10), '9L': (.10, .12), '9M': (.12, .28), '11A': (.3, 1.), '11O': (1., 1.), '11P': (.05, .05), '11Q': (.05, .03), '11R': (.03, .03)}
G = {}
def build(w, bpy, sc):
    G.update(w=w, bpy=bpy); c = L5.G['key'].users_collection[0]
    def lamp(n, kind, col, size):
        l = bpy.data.lights.new('s5'+n, kind); l.energy = 0; l.color = col
        if kind == 'SUN': l.angle = radians(size)
        elif kind == 'AREA': l.size = size
        else: l.shadow_soft_size = size
        o = bpy.data.objects.new('s5'+n, l); c.objects.link(o); o.visible_camera = False; G[n] = o
    lamp('ember', 'SUN', (1, .34, .07), 5); lamp('godl', 'POINT', (.42, .70, 1), 60); lamp('godr', 'POINT', (.25, .55, 1), 60); lamp('work', 'AREA', (1, .60, .26), .9); lamp('edge', 'AREA', (.42, .68, 1), 1.6); lamp('heart', 'POINT', (1, .36, .08), 90)
    V = w.Vector; G['ember'].rotation_euler = V((-2250, -1917, -600)).to_track_quat('-Z', 'Y').to_euler()
    # the ball of Gravity: black skin, and fire in the cracks
    m = w.MATS['hole']; t = m.node_tree; b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); N = t.nodes.new; k = t.links.new
    co = N('ShaderNodeTexCoord'); no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = .012; no.inputs['Detail'].default_value = 5; no.noise_dimensions = '4D'; k(co.outputs['Object'], no.inputs['Vector'])
    mx = N('ShaderNodeVectorMath'); mx.operation = 'MULTIPLY_ADD'; k(no.outputs['Color'], mx.inputs[0]); mx.inputs[1].default_value = (230, 230, 230); k(co.outputs['Object'], mx.inputs[2])
    vo = N('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = .0085; k(mx.outputs[0], vo.inputs['Vector'])
    ra = N('ShaderNodeValToRGB'); e = ra.color_ramp.elements; e[0].position = 0; e[0].color = (1, .42, .07, 1); e[1].position = .085; e[1].color = (0, 0, 0, 1); q = e.new(.018); q.color = (.75, .10, .006, 1); k(vo.outputs['Distance'], ra.inputs[0])
    k(ra.outputs[0], b.inputs['Emission Color']); G['hole'] = b.inputs['Emission Strength']; G['holew'] = no.inputs['W']; b.inputs['Roughness'].default_value = .42
    rg = m.copy(); rg.name = 'gravring'; bb = next(n for n in rg.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); [rg.node_tree.links.remove(l) for l in list(bb.inputs['Emission Color'].links)]; bb.inputs['Emission Color'].default_value = (1, .30, .05, 1); G['ring'] = bb.inputs['Emission Strength']
    for o in bpy.data.objects:
        if o.name.split('.')[0] == 'gr' and o.type in ('MESH', 'CURVE'): o.data.materials.clear(); o.data.materials.append(rg)
    oc = w.MATS['ocean'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; G['ocean'] = oc
    G['gods'] = [(l, l.energy, .16 if l.name.startswith('godlG') else .8) for l in bpy.data.lights if l.name.startswith('godl')]; G['moons'] = [l for l in bpy.data.lights if l.name.startswith('moon')]
    G['far'] = [(o, o.data.energy) for o in w.COLS['S_prison'].objects if o.type == 'LIGHT' and o.data.type != 'SUN' and not o.name.startswith('moon')] if 'S_prison' in w.COLS else []
def spare(i):
    """the big far lamps light the place but not his black coat"""
    bpy = G['bpy']; c = bpy.data.collections.get('noveil')
    if not c:
        c = bpy.data.collections.new('noveil'); c.children.link(G['w'].COLS['C_Warden']); c.collection_children[0].light_linking.link_state = 'EXCLUDE'
        G['big'] = [o for o in G['w'].COLS['S_prison'].objects if o.type == 'LIGHT' and o.name.split('.')[0] in ('L', 'S', 'moon')]+[o for o in bpy.data.objects if o.type == 'LIGHT' and o.name.startswith(('godl', 's5god'))]
    for o in G['big']: o.light_linking.receiver_collection = c if i in ('11C', '11E', '11F', '11O') else None
def off():
    for n in ('ember', 'godl', 'godr', 'work', 'edge', 'heart'): G[n].data.energy = 0
def aim(n, p, q, e, col=None):
    V = G['w'].Vector; o = G[n]; o.location = p; o.rotation_euler = (V(q)-V(p)).to_track_quat('-Z', 'Y').to_euler(); o.data.energy = e
    if col: o.data.color = col
def probe(q):
    """which lamps reach his coat (PROBE=1)"""
    bpy = G['bpy']; bpy.context.view_layer.update(); p = L5.G['CH']['Warden'].root.matrix_world.translation; r = []
    for o in bpy.context.view_layer.objects:
        if o.type != 'LIGHT' or not o.visible_get() and o.hide_render: continue
        l = o.data; d = (o.matrix_world.translation-p).length; r.append((l.energy if l.type == 'SUN' else l.energy/(4*pi*pi*max(d, .3)**2), o.name, l.type, round(l.energy, 2), round(d, 1), [round(c, 2) for c in l.color]))
    print('PROBE', q['id'], tuple(round(c, 1) for c in p)); [print('  %.3f' % x[0], *x[1:]) for x in sorted(r, reverse=True)[:9]]
def air(q):
    """far air: cold while he sleeps, smoky orange when Gravity burns"""
    import cine; i = q['id']; hot = i in FIRE and FIRE[i][1] >= .9 or i not in FIRE; cine.AIR['prison'] = (300, 7000, (.02, .055, .09), .72) if i not in IDS else (500, 7000, (.085, .034, .016), .62) if hot else (300, 7000, (.010, .032, .065), .66)
def light(q, W, t, CH, BG, lift=None):
    off(); i = q['id']
    spare(i)
    if 'prison' not in q['sets'] or i not in IDS: G['ocean'].default_value = .8; return
    d = q.get('src', q['d']); a, b = FIRE.get(i, (1., 1.)); f = a+(b-a)*ss(t, .2, min(d, 3.2)); f *= 1+.10*sin(t*9.7)+.07*sin(t*23.1+1)
    for l in G['moons']: l.energy *= .20 if i in ('9M', '11R') else .14 if i == '11B' else .30 if f > .5 else .42
    BG.inputs[0].default_value = (.004, .008, .020, 1) if f < .5 else (.011, .007, .016, 1); BG.inputs[1].default_value = .55; G['ocean'].default_value = .55 if f < .5 else .34
    for l, e, k in G['gods']: l.energy = e*k
    if L5.G['strip']: L5.G['strip'].default_value = L5.G['strip0']*.30
    if i == '11T': return (aim('work', (-1.9, -15.5, 1.7), (.4, -17.6, .9), 75), aim('edge', (2.6, -19.4, 2.4), (.4, -17.6, 1.), 170, (1, .40, .12)))
    G['ember'].data.energy = 5.2*f; G['hole'].default_value = 5.5*f; G['holew'].default_value = t*.12; G['ring'].default_value = 9*f; G['heart'].location = (2500, 1500, 260); G['heart'].data.energy = 5e7*f
    god = 0 if i in ('11G', '11H', '11I', '11J', '11K', '11L', '11M', '11O') else .25 if i in ('11C', '11E', '11F') else 1
    if i in ('11C', '11E', '11F'):
        for l in G['moons']: l.energy *= .6
    G['godl'].location = (-520, 1220, 760); G['godl'].data.energy = 6e7*god; G['godr'].location = (420, 1900, 900); G['godr'].data.energy = 1.4e8*god
    if i == '11K': T = q['top']; aim('work', (T[0]+2.6, T[1]-1.2, T[2]+1.5), (T[0], T[1], T[2]+.7), 150, (1, .42, .12)); aim('edge', (T[0]-3.2, T[1]-.6, T[2]+2.4), (T[0], T[1], T[2]+.7), 120)
    # the crew ledge: one warm work lamp low on the left, a cold edge from behind
    if i in ('9H', '9I', '9J', '9L', '9M', '9N', '11N', '11P', '11Q', '11R', '11B', '11C', '11F'):
        k = {'9H': .9, '9J': .35, '9L': .5, '9I': .7, '9M': .28, '11R': .30, '11P': .45, '11F': .6, '11B': .35}.get(i, 1); aim('work', (-6.6, -21.5, 1.3), (0, -17.4, 1), 620*k); aim('edge', (3.2, -11.5, 4.2), (.6, -17.4, 1.1), 900*(.35 if i == '11B' else 1))
# ------------------------------------------------------------ shots staged again
def restage(shots, POSE, ps, Q):
    import cine, people; people.MOOD['tears'] = (.11, -.05, -.12, .0, -.85, .35); cine.ACT['9M'] = {'Kit': 'shock>3:tears>5.2:smile'}   # wide wet eyes, not shut
    keys, off_, add = shots.keys, shots.off, shots.add; TOP, HOV, HT = shots.TOP, shots.HOV, shots.HT
    def pts(i, *a): Q[i]['pts'] = list(a)
    H = lambda x, y, z: add(HOV, (x, y, z)); T = lambda x, y, z: add(TOP, (x, y, z)); U = lambda x, y, z: add(HT, (x, y, z)); D = lambda i: Q[i].get('src', Q[i]['d'])+1
    # 9M: low, close, her hand down to him. The burning god wakes between them
    pts('9M', (0, 2.0, (-2.9, -20.0, .50), (-2.75, -19.7, .55), (-1.4, -17.1, 1.25), (-1.4, -17.1, 1.22), 27, 29), (2.0, 3.2, (-3.5, -18.3, .95), (-3.35, -18.1, .95), (-1.0, -17.4, 1.02), (-1.0, -17.4, 1.05), 34, 36))
    old9 = Q['9M']['do']
    def do9(W, t, u):
        old9(W, t, u)
        if t > 2 and W.fx.get('bolts'): W.fx['bolts'] = 0   # no lightning across a face
    Q['9M']['do'] = do9
    # 11B: outside, then with them inside the falling lift
    import __main__ as MM
    now = lambda t: MM.CLIPT[0] if hasattr(MM, 'CLIPT') else t   # a cut happens between two frames, never inside the blur of one
    cp = shots.cabp
    def camB(t):
        c, r = cp(t); n = now(t)
        if n < 2.0: return keys((0, (6.4, -23.4, .5)), (2, (5.4, -22.8, .6)))(t), add(c, (0, 0, 1.7)), 26, 3*sin(t*9)*ss(t, .6, 1.2)
        if n < 3.7: return add(c, (.45+.05*sin(t*13), 1.75, 1.45)), add(c, (-1.0, -.4, 1.35+.05*sin(t*17))), 17, 14*sin(t*2.6)
        return add(c, (-4.6, -6.4, 1.2)), add(c, (.2, 0, 1.4)), 24, 10*sin(t*1.7)
    Q['11B']['camf'] = camB; Q['11B']['cuts'] = []
    # 11C: he crouches at the lens, then the camera flies beside him
    PA = shots.PA
    def camC(t):
        n = now(t)
        if n < 1.05: return keys((0, (-1.0, -19.3, .34)), (1.05, (-.75, -19.0, .30)))(t), (shots.LL[0], shots.LL[1], 1.05), 25, 0
        if n < 1.4: return (2.6, -24.8, .5), PA(t), 24, 5*sin(t*31)*exp(-(t-1.05)*4)
        k = keys((1.4, (3.4, 2.4, .9)), (4.6, (4.2, -1.2, 1.3)))(t); return off_(PA, t, *k), off_(PA, t, -.4, 0, .1), 24, 6*sin(t*2)
    Q['11C']['camf'] = camC
    # 11E: his hands under the lift, their faces above him
    hold = shots.hold_
    def camE(t):
        c = hold(t)[0]
        return add(c, keys((0, (-5.4, -6.4, -.6)), (1.7, (-4.5, -4.6, .2)), (5.4, (-3.9, -4.0, .5)))(t)), add(c, keys((0, (-1.2, -.4, 1.2)), (1.7, (-2.2, -.9, 1.05)), (5.4, (-1.9, -.6, 1.25)))(t)), 27, 4*sin(t*1.3)*(1-ss(t, 1.7, 3))
    Q['11E']['camf'] = camE
    Q['11F']['camf'] = lambda t: (keys((0, (4.4, -25.0, .55)), (5.2, (5.2, -24.5, .6)))(t), keys((0, (9, 10, 13)), (1.4, (9.4, -8, 9)), (2.9, (8.6, -20.9, 1.6)), (5.2, (8.2, -21.2, 1.45)))(t), keys((0, 28.), (2.9, 24.), (5.2, 29.))(t), 3*sin(t*37)*exp(-abs(t-2.9)*5))
    # 11J: he is seen before the hit, and close after it
    Q['11J']['camf'] = lambda t: (add(HT, keys((0, (10, 4, 8)), (.55, (41, 29, 18)), (1.2, (15, 9, 7.5)), (1.5, (-5.4, -7.6, 1.5)), (3.6, (-3.0, -4.3, 1.1)))(t)), keys((0, add(HT, (14, 11, 9))), (.55, add(HT, (46, 36, 20))), (1.2, add(HT, (20, 16, 9))), (1.6, U(0, 0, .8)), (3.6, U(0, 0, .6)))(t), keys((0, 30.), (.6, 34.), (1.5, 22.), (3.6, 27.))(t), 6*sin(t*23)*exp(-abs(t-1.6)*2))
    Q['11K']['top'] = TOP
    # 11K: down, a hand, then up in front of the burning god
    pts('11K', (0, 2.0, T(-2.7, -1.5, .30), T(-2.4, -1.4, .32), T(0, 0, .62), T(0, 0, .60), 26, 28), (2.0, 3.4, T(-1.5, -2.3, 1.15), T(-1.35, -2.1, 1.05), T(0, -.2, .55), T(0, -.2, .60), 34, 38), (3.4, D('11K'), T(-2.3, -2.6, .22), T(-2.7, -3.0, .10), T(0, 0, .85), T(.1, .1, 1.35), 25, 23))
    shots.pull2.__defaults__ = (300, False)
    # 11L: his answer to the lens. Then the lens goes behind his shoulder
    pts('11L', (0, 1.15, H(2.2, 1.35, -.35), H(1.8, 1.1, -.30), H(0, 0, .50), H(0, 0, .55), 25, 27), (1.15, D('11L'), H(-1.6, -4.0, -.35), H(-2.4, -5.0, -.8), H(3.0, .9, .15), H(3.0, .7, .3), 22, 20))
    pts('11O', (0, 1.45, H(2.3, .7, -.6), H(1.9, .55, -.55), H(0, 0, .45), H(0, 0, .45), 24, 27), (1.45, D('11O'), H(-1.5, -3.9, -.5), H(-2.8, -5.6, -.2), H(3.0, .9, .2), H(3.0, .7, .2), 21, 21))
    # 11T: low, tight, his hand on the stone
    pts('11T', (0, 1.1, (-.45, -18.7, .28), (-.35, -18.6, .28), (.2, -17.7, .42), (.2, -17.7, .46), 32, 35), (1.1, D('11T'), (-.75, -15.9, .70), (-.62, -16.1, .74), (.35, -17.6, .98), (.35, -17.6, 1.0), 40, 45))
    # 11N: three depths instead of a row
    q = Q['11N']; q['cast'] = {'Kit': [(a, 1.0, -18.5, 205, p) for a, p in ((0, 'fists'), (.4, 'armsup'), (.9, 'fists'), (1.4, 'armsup'), (1.9, 'fists'))], 'Bram': [(a, 2.9, -16.9, 215, p) for a, p in ((0, 'armsup'), (.5, 'fists'), (1, 'armsup'), (1.5, 'fists'), (2, 'armsup'))], 'Yuna': [(0, 4.6, -15.6, 215, 'wide')], 'Tess': [(0, -.4, -16.0, 205, 'fists')]}
    pts('11N', (0, 9, (-.55, -20.9, .55), (-.40, -20.5, .58), (1.45, -17.4, 1.35), (1.45, -17.4, 1.35), 25, 27)); q['near5'] = [(0, 9, -1, .08, .5, .45)]
    # 11P: he walks out of the dark towards them
    q = Q['11P']; q['cast'] = {**q['cast'], 'Kit': [(0, 1.15, -18.6, 196, 'relaxed')], 'Tess': [(0, 2.7, -17.2, 222, 'relaxed')], 'Bram': [(0, 4.0, -18.6, 222, 'relaxed')], 'Yuna': [(0, -2.4, -17.2, 140, 'relaxed')], 'Ines': [(0, -3.5, -15.8, 125, 'relaxed')]}
    pts('11P', (0, 2.3, (-.7, -21.5, .70), (-.55, -21.0, .72), (.15, -14.8, 1.15), (.15, -15.0, 1.2), 27, 29), (2.3, 4.4, (1.55, -15.3, 1.2), (1.6, -15.5, 1.2), (2.7, -17.2, 1.32), (2.7, -17.2, 1.32), 38, 41), (4.4, 6.2, (2.1, -16.5, 1.15), (2.0, -16.65, 1.15), (1.15, -18.6, 1.32), (1.15, -18.6, 1.34), 38, 42), (6.2, D('11P'), (-1.3, -19.6, .40), (-1.1, -19.3, .36), (0, -17, 1.25), (0, -17, 1.35), 25, 23))
    q['cuts'] = []; q['near5'] = [(6.2, 99, 1, .10, .5, .6)]

AIR_ = {'11C': .12, '11E': .10, '11F': .10, '11G': .22, '11H': .3, '11I': .25, '11J': .4, '11L': .4, '11M': .5, '11O': .4}
def soft(k): return k if k < .2 else (k+1)/2
def cloth(World):
    """his coat is black: in the air the lamps beside him only draw the edge"""
    lt, gl = World.light, World.glowl; k = lambda: AIR_.get((L5.G.get('q') or {}).get('id'), 1)
    World.light = lambda W, p, e, *a, **kw: lt(W, p, e*k(), *a, **kw)
    World.glowl = lambda W, p, e, q=None, e2=0.: gl(W, p, e*soft(k()), q, e2*soft(k()))
