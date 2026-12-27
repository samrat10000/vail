"""place5.py: new look for the places outside the prison (RB=1). Shadow under Veil's hair, a real hallway, night at the entrance, readable faces in the deep."""
import random
from math import sin, cos, pi, radians
import look5 as L5
G = {}
def build(w, bpy):
    face(w, bpy); hall(w, bpy); entrance(w, bpy)
    G['ent'] = [(o, o.data.energy) for o in w.COLS['S_entrance'].objects if o.type == 'LIGHT' and o.name.split('.')[0] in ('S', 'K')]
def face(w, bpy):
    """his hair throws a deep shadow over the upper half of his face; the jaw still catches light. The model is the same"""
    obs = [o for o in w.COLS['C_Veil'].objects if o.type == 'MESH' and o.name.split('.')[0] in ('skull', 'ear')]
    if not obs: raise SystemExit('place5: no head found')
    m = obs[0].data.materials[0].copy(); m.name = 'skinVeilShade'; t = m.node_tree; b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); i = b.inputs['Base Color']; N = t.nodes.new; K = t.links.new
    c = N('ShaderNodeTexCoord'); s = N('ShaderNodeSeparateXYZ'); K(c.outputs['Object'], s.inputs[0]); r = N('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .02; e[0].color = (.62, .62, .62, 1); e[1].position = .52; e[1].color = (.045, .04, .045, 1); q = e.new(.26); q.color = (.26, .25, .25, 1); r.color_ramp.interpolation = 'EASE'; K(s.outputs[2], r.inputs[0])
    x = N('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; A, B = [k for k in x.inputs if k.type == 'RGBA'][:2]; out = [k for k in x.outputs if k.type == 'RGBA'][0]
    if i.links: src = i.links[0].from_socket; K(src, A)
    else: A.default_value = i.default_value
    K(r.outputs[0], B); K(out, i)
    if not b.inputs['Specular IOR Level'].links: b.inputs['Specular IOR Level'].default_value = .12
    if not b.inputs['Subsurface Weight'].links: b.inputs['Subsurface Weight'].default_value = .03
    for o in obs: o.data.materials.clear(); o.data.materials.append(m)
def hall(w, bpy):
    """old rented flat: doors, meters, coats, pipes, a lamp in each piece. When the hall grows, the same piece comes again and again"""
    c = w.COLS['S_kitchen']; h = w.SET['hall']; r = random.Random(4); D = w.MATS['dark']; M = w.mat
    wood = M('h5wood', (.10, .055, .03), .55); frame = M('h5frame', (.045, .03, .022), .6); steel = M('h5steel', (.30, .30, .29), .4, .6); cream = M('h5cream', (.42, .36, .26), .8); damp = M('h5damp', (.10, .075, .05), .95); red = M('h5red', (.40, .05, .03), .8); navy = M('h5navy', (.03, .045, .10), .9); lamp = M('h5lamp', (1, .72, .40), e=7.); brass = M('h5brass', (.5, .33, .1), .35, .8); paper = M('h5paper', (.62, .58, .48), .9)
    def own(o):
        for k in list(o.users_collection): k.objects.unlink(o)
        c.objects.link(o); return o
    for y, z, R, m in ((.54, 2.30, .035, steel), (.47, 2.33, .022, brass), (-.55, 2.31, .030, steel)):   # pipes run the whole length: they stretch with the hall
        own(w.box('h5pipe', (1, 2*R, 2*R), (.5, y, z), m, 0, par=h))
    for y in (-.592, .592): own(w.box('h5dado', (1, .016, .05), (.5, y, .92), frame, 0, par=h)); own(w.box('h5low', (1, .010, .86), (.5, y*1.003, .47), M('h5low', (.13, .15, .12), .7), 0, par=h))
    own(w.box('h5run', (1, .62, .012), (.5, 0, .008), M('h5run', (.20, .045, .03), .95), 0, par=h)); [own(w.box('h5edge', (1, .03, .014), (.5, y, .009), M('h5edge', (.45, .30, .10), .95), 0, par=h)) for y in (-.28, .28)]
    P = []; far = -.415; near = -1.585   # wall faces
    def b(n, s, l, m, bev=0., rot=(0, 0, 0)): P.append(own(w.box(n, s, l, m, bev, rot)))
    b('h5df', (.94, .05, 2.08), (1.30, far+.01, 1.04), frame, .01); b('h5d', (.80, .06, 1.98), (1.30, far-.004, .99), wood, .01); [b('h5dp', (.56, .02, .62), (1.30, far-.036, z), frame, .015) for z in (.52, 1.42)]; b('h5k', (.05, .06, .05), (1.62, far-.06, .98), brass, .02); b('h5n', (.12, .012, .09), (1.30, far-.04, 1.82), brass, .005)
    b('h5mb', (.34, .10, .44), (.42, far-.03, 1.62), steel, .02); b('h5mg', (.16, .02, .12), (.42, far-.085, 1.70), D, .01); b('h5mc', (.025, .025, .46), (.36, far-.02, 2.07), D); b('h5mc', (.025, .025, .46), (.47, far-.02, 2.07), D)
    b('h5rack', (.62, .04, .09), (2.12, far-.01, 1.72), wood, .01); b('h5c1', (.22, .11, .74), (1.98, far-.055, 1.33), navy, .05, (0, 3, 0)); b('h5c2', (.20, .10, .60), (2.26, far-.05, 1.40), red, .05, (0, -4, 0))
    b('h5pf', (.30, .025, .38), (.62, near+.012, 1.50), frame, .006); b('h5pp', (.23, .02, .31), (.62, near+.020, 1.50), paper); b('h5pf', (.20, .025, .26), (.98, near+.012, 1.62), frame, .006); b('h5pp', (.15, .02, .20), (.98, near+.020, 1.62), navy)
    b('h5st', (.34, .006, .55), (1.75, near+.004, 1.95), damp, 0, (0, 7, 0)); b('h5st', (.22, .006, .38), (.10, far-.004, 2.05), damp, 0, (0, -9, 0)); b('h5sh', (.26, .10, .09), (.62, far-.08, .05), D, .03, (0, 0, 8)); b('h5sh', (.25, .10, .09), (.64, far-.19, .05), D, .03, (0, 0, -5))
    b('h5lb', (.22, .22, .05), (1.30, -1, 2.38), frame, .02); b('h5l', (.16, .16, .05), (1.30, -1, 2.345), lamp, .02)
    G['mod'] = [(o, tuple(o.location)) for o in P]; G['rep'] = []
    for k in range(1, 30):
        row = []
        for o, l in G['mod']: q = o.copy(); q.location = (l[0]+2.6*k, l[1], l[2]); c.objects.link(q); row.append((q, tuple(q.location)))
        G['rep'].append(row)
def hallway(W, L):
    """pieces behind the end door are put away"""
    if 'mod' not in G or G.get('L') == L: return
    G['L'] = L
    for row in [G['mod']]+G['rep']:
        for o, l in row: o.location = l if L > .1 and l[0]+2.65 < 2.65+L-.25 else (0, -9999, 0)
        for o, l in row:
            if o.location.y > -9000: o.location.x = l[0]+2.65
def entrance(w, bpy):
    """2030, before sunrise: site lamps, a crane, cable drums, wet ground"""
    c = w.COLS['S_entrance']; M = w.mat; r = random.Random(9); OR = M('e5or', (.80, .16, .01), .6); S = M('e5st', (.28, .29, .30), .4, .7); BL = M('e5bl', (.012, .013, .016), .6); L = M('e5lamp', (1, .74, .42), e=16.); R = M('e5red', (1, .03, .02), e=14.); W_ = M('e5wood', (.24, .14, .07), .85); Y = M('e5ye', (.75, .48, .02), .6)
    def b(n, s, l, m, bev=0., rot=(0, 0, 0)):
        o = w.box(n, s, l, m, bev, rot)
        for k in list(o.users_collection): k.objects.unlink(o)
        c.objects.link(o); return o
    for x, y, a in ((-9.5, 5.5, 20), (6.6, 6.4, -25), (12.5, 1.5, -60), (-13, -3, 60)):   # light towers
        b('e5base', (1.3, .8, .7), (x, y, .45), Y, .06, (0, 0, a)); b('e5mast', (.10, .10, 5.0), (x, y, 3.2), S); b('e5bar', (1.5, .10, .10), (x, y, 5.7), S, 0, (0, 0, a)); [b('e5fl', (.42, .10, .34), (x+cos(radians(a))*d, y+sin(radians(a))*d-.06, 5.95), L, .03, (18, 0, a)) for d in (-.5, .5)]
    for x, y in ((-11, 24), (19, 30)):   # tower cranes, far away
        b('e5cr', (1.1, 1.1, 34), (x, y, 17), BL); b('e5ji', (26, .8, .9), (x+7, y, 33), BL); b('e5cw', (3, 1.6, 2), (x-6, y, 32.4), BL); [b('e5be', (.7, .7, .7), (x+d, y-.8, 34.2), R) for d in (0, 19)]
    for i in range(14): x = r.uniform(-12, 13); y = r.uniform(4.6, 8.0); k = r.random(); go = not 6.2 < x < 10.4; z_ = 0 if go else -60; b('e5pal', (1.2, .9, .14), (x, y, .07+z_), W_, .01, (0, 0, r.uniform(-20, 20))); b('e5box', (r.uniform(.6, 1.0), r.uniform(.5, .8), r.uniform(.4, .9)), (x, y, .5+z_), OR if k < .3 else S if k < .6 else BL, .04, (0, 0, r.uniform(-20, 20)))
    w.CUR[0] = c; w.towers(9, 20, 60, 130, 22, 60, 0, (205, 335))   # the city behind the crew when the camera looks back
    for x, y in ((4.4, -9), (12.6, -10)): b('e5mast', (.10, .10, 5.0), (x, y, 3.2), S); [b('e5fl', (.42, .10, .34), (x+d, y+.06, 5.95), L, .03, (-18, 0, 0)) for d in (-.5, .5)]
    for i in range(5): b('e5bar', (1.7, .42, .8), (2.4+i*2.9, -7.4, .4), OR if i % 2 else S, .06)
    for x, y in ((-4.8, 5.2), (11.8, 4.4)):
        for d in (-.32, .32): o = w.cyl('e5dr', .62, .07, (x, y+d, .62), W_, 28, rot=(90, 0, 0)); [k.objects.unlink(o) for k in list(o.users_collection)]; c.objects.link(o)
        o = w.cyl('e5dc', .46, .60, (x, y, .62), BL, 28, rot=(90, 0, 0)); [k.objects.unlink(o) for k in list(o.users_collection)]; c.objects.link(o)
def light(q, W, t, CH, BG):
    S = q['sets'][-1]
    if S == 'entrance':
        for o, e in G['ent']: o.data.energy = e*(.22 if o.name[0] == 'S' else .5)
        L5.lamp('key', (-7.5, 3.4, 4.6), (0, -.2, 1.1), 1500, (1, .66, .36)); L5.lamp('rim', (6.5, 5.5, 4.4), (0, 0, 1.2), 1300, (.48, .68, 1)); L5.lamp('pass', (3, -7, 5), (0, 0, 1), 260, (.50, .66, 1))
    if S == 'deep' and 'prison' not in q['sets']:
        BG.inputs[1].default_value = .85
        for o, e in L5.G['base']: o.data.energy = max(o.data.energy, e*.27)
        if L5.G['strip']: L5.G['strip'].default_value = L5.G['strip0']*.34
    if q['id'] in ('7C', '7D', '7E', '7F', '8A'):   # the god's own light falls on the crew; the work lamps go down
        for o, e in L5.G['base']: o.data.energy *= .40
        if L5.G['strip']: L5.G['strip'].default_value = L5.G['strip0']*.12
        k = 1+.14*sin(t*1.7)+.06*sin(t*4.1); L5.lamp('back', (1.0, -9.5, 5.2), (1.8, -18, 1.2), 430*k, (.22, .55, 1)); L5.lamp('rim', (6.5, -12.5, 2.0), (2.4, -18, 1.2), 150*k, (.35, .72, 1))
    if q['id'] in ('8B', '8C', '8D', '8E', '8F', '8I'):   # gravity turns: the hall lamps fail, the concrete goes dark and cold
        for o, e in L5.G['base']: o.data.energy *= .45
        if L5.G['strip']: L5.G['strip'].default_value = L5.G['strip0']*(.22+.10*(sin(t*9) > .55))
    if q['id'] in ('10B', '10F', '10G'):   # a soft lamp runs with Mira so her face reads
        h = CH['Mira'].head.matrix_world.translation; c = L5.G['bpy'].context.scene.camera.matrix_world.translation
        d = (c-h); d.z = 0; d.normalize(); L5.lamp('pass', h+d*1.1+type(h)((.35, 0, .45)), h, 16, (1, .76, .50))
    if q['id'] == '7A': L5.lamp('key', (-6, -26, 6.5), (1.5, -18, 1.0), 1500, (1, .70, .42)); L5.lamp('rim', (8, -13, 5), (1.5, -18, 1.2), 900, (.25, .75, 1))
    if q['id'] == '3G': t3 = t-.6; u = min(1, t3/2.7); L5.lamp('pass', (10.4, 7.0+1.8*u, 2.5), (8.0, 3.9+1.9*u, 1.25), 420*(t3 < 2.3), (1, .74, .46)); L5.lamp('back', (5.6, 0+1.9*u, 3.0), (8.0, 3.9+1.9*u, 1.2), 520*(t3 < 2.3), (.35, .65, 1))
    if q['id'] == '3G' and t-.6 >= 2.3: L5.lamp('pass', (5.2, 2.2, 3.4), (8.4, 6.0, 1.2), 950, (1, .74, .46)); L5.lamp('back', (12.0, 9.2, 4.2), (8.4, 6.0, 1.3), 900, (.40, .68, 1))   # the backs get an edge while they walk to the door
    if q['id'] == '4A' and t < 3.2: L5.lamp('key', (-1.5, -3.3, 2.3), (0, -.2, 1.35), 150, (1, .76, .50)); L5.lamp('rim', (1.7, 1.5, 2.7), (0, -.3, 1.4), 90, (.45, .70, 1))
    if q['id'] == '8F': L5.lamp('back', (-5.0, -14.4, 3.0), (-3.1, -17, 1.0), 520, (.35, .66, 1)); L5.lamp('pass', (-3.9, -19.6, 1.9), (-3.1, -17, 1.0), 38, (1, .72, .44))   # Veil at the anchor was a black shape
    if q['id'] == '10H': L5.lamp('pass', (41.6, -.7, 2.05), (38.5, -1.0, .9), 46, (1, .74, .46))
    if q['id'] == '3E' and t < 3.5: L5.lamp('key', (-2.3, -1.5, 2.5), (-.6, .6, 1.15), 150, (1, .74, .48))   # his body was black behind the rope
    if q['id'] == '4C' and t < 2.4: L5.lamp('key', (-1.0, -2.1, 2.4), (-.3, 0, 1.25), 80, (1, .76, .50)); L5.lamp('rim', (1.6, 1.5, 2.7), (-.3, 0, 1.4), 80, (.45, .70, 1))
    for o in L5.G['bpy'].data.objects:   # the strip over the sink shines only downward: her head reached its level and a hard line crossed the hair. In 2D it hangs higher
        if o.type == 'LIGHT' and o.name.split('.')[0] == 'W':
            if 'z0' not in o: o['z0'] = o.location.z
            o.location.z = o['z0']+(.75 if q['id'] == '2D' else 0)
    import deep5; deep5.light(q, W, t)
    import show5; show5.light(q, W, t, CH, L5)
    if q.get('lit'): q['lit'](W, t, L5)
    if q['id'] == '1E': L5.lamp('pass', (1.0, -.75, .85), (.45, -.67, .05), 9, (1, .80, .55)); L5.lamp('rim', (-.3, -1.2, .5), (.45, -.67, .05), 7, (.5, .72, 1))
def turn(q, t, p, g, MOONS):
    """when the camera turns to the hall the great cold moonlight goes down, or the concrete burns white"""
    import storm5
    if 'prison' in q['sets'] and q['id'] not in storm5.IDS:
        for l, e, _ in storm5.G['gods']: l.energy = e
    if 'prison' in q['sets'] and q['id'] in '7C 7D 7E 7F 8A 8B 8C 8D 8E 8F 8I'.split():
        k = .30 if g.y < p.y else .62 if q['id'][0] == '8' else 1
        for l, e in MOONS: l.energy *= k
        import storm5
        for l, e, _ in storm5.G['gods']: l.energy = e*k
def fill(q, t, p, g, lens):
    """every close picture in the lift, the deep and outside gets a soft warm lamp on one cheek and a cold edge behind"""
    from mathutils import Vector
    S = q['sets'][-1]; D = (g-p).length
    if S not in ('deep', 'lift', 'entrance') or 'prison' in q['sets'] or D > 6 or 18/lens*D > 2.6: return
    f = (g-p).normalized(); r = f.cross(Vector((0, 0, 1))).normalized(); s = 1 if len(q['id']) and ord(q['id'][-1]) % 2 else -1; d = min(D, 2.6)
    L5.lamp('pass', g-f*d*.75+r*s*d*.75+Vector((0, 0, .55)), g, 13*d*d/1.7, (1, .76, .50)); L5.lamp('back', g+f*1.5-r*s*1.3+Vector((0, 0, 1.3)), g, 34, (.45, .70, 1))
def restage(Q):
    """crew talk: over the shoulder, low, from the side, one slow push. No row of heads in the middle"""
    def P(i, *a):
        if i in Q: Q[i]['cuts'] = []; Q[i]['pts'] = list(a)
    P('3B', (0, 2.2, (.50, -.95, 1.20), (.58, -.86, 1.20), (1.08, .62, 1.22), (1.08, .62, 1.24), 38, 42), (2.2, 4.1, (1.12, -.88, 1.10), (1.18, -.76, 1.10), (1.74, .62, 1.22), (1.74, .62, 1.24), 40, 45), (4.1, 9, (.30, -1.0, .95), (.38, -.94, .97), (1.38, .70, 1.12), (1.38, .70, 1.12), 27, 28))
    P('3C', (0, 3.1, (1.35, -.75, .85), (1.5, -.6, .9), (2.7, 1.2, 1.40), (2.7, 1.2, 1.42), 38, 43), (3.1, 9, (-4.3, -.5, .9), (-4.0, -.5, .95), (1.2, 1.0, 1.15), (1.2, 1.0, 1.15), 38, 40))
    P('3D', (0, 3.0, (-1.5, -1.0, 1.32), (-1.4, -.92, 1.32), (.45, .72, 1.34), (.45, .72, 1.36), 40, 44), (3.0, 9, (.95, -.85, 1.62), (.80, -.70, 1.60), (-.62, .75, 1.26), (-.62, .75, 1.28), 42, 48))
    P('3E', (2.9, 9, (-.95, -.65, 1.12), (-.80, -.52, 1.14), (.72, .74, 1.38), (.72, .74, 1.40), 42, 47))
    P('3F', (0, 2.1, (3.1, -1.7, .75), (2.8, -1.6, .8), (.1, .9, 1.18), (.1, .9, 1.2), 33, 36), (2.1, 4.1, (1.75, -.10, 1.46), (1.68, -.05, 1.46), (-.62, .76, 1.34), (-.62, .76, 1.36), 40, 44), (4.1, 10, (-1.55, -.25, 1.28), (-1.35, -.12, 1.30), (.92, .88, 1.38), (.92, .88, 1.42), 42, 50))
    P('3G', (0, 2.3, (8.45, 6.9, .82), (8.5, 7.75, .90), (8.1, 2.0, 1.18), (8.2, 4.0, 1.16), 27, 25), (2.3, 9, (6.7, -1.4, .30), (6.9, .2, .34), (8.6, 9.0, 2.5), (8.7, 9.6, 2.7), 23, 22))   # their faces first, then the black door takes them
    P('4A', (0, 2.8, (0, -4.6, .42), (0, -3.8, .5), (0, 0, 1.5), (0, 0, 1.45), 24, 25), (2.8, 5.0, (1.78, -.78, 1.22), (1.70, -.62, 1.25), (1.28, .88, 1.42), (1.28, .88, 1.44), 42, 47), (5.0, 9, (-2.1, -2.4, 2.25), (-2.0, -2.2, 2.2), (.1, .3, 1.0), (.1, .3, 1.0), 26, 28))
    P('4B', (0, 1.7, (.1, -2.6, .85), (.08, -2.45, .88), (0, -.2, 1.16), (0, -.2, 1.18), 36, 38), (1.7, 5.2, (1.38, -1.35, 1.42), (1.27, -1.25, 1.42), (-.58, -.45, 1.32), (-.58, -.45, 1.34), 42, 49), (5.2, 10, (-1.38, -1.35, 1.38), (-1.26, -1.25, 1.38), (.60, -.46, 1.34), (.60, -.46, 1.38), 44, 50))
    P('4C', (2.0, 3.8, (-1.35, -1.0, 1.20), (-1.25, -.92, 1.22), (.10, -.10, 1.34), (.10, -.10, 1.36), 42, 47), (3.8, 9, (-2.0, -1.5, .66), (-1.85, -1.4, .7), (-.35, .05, 1.12), (-.30, .05, 1.14), 30, 33))
    P('4E', (0, 3.5, (3.0, -20.4, .32), (2.8, -20.1, .36), (.9, -18.2, .82), (.9, -18.2, .85), 33, 37), (3.5, 5.3, (2.35, -19.3, 1.12), (2.25, -19.2, 1.14), (.1, -18.2, 1.34), (.1, -18.2, 1.36), 42, 47), (5.3, 7.4, (-.55, -19.4, 1.1), (-.42, -19.25, 1.1), (1.45, -18.0, .92), (1.45, -18.0, .95), 42, 49), (7.4, 11, (-3.4, -23.0, 5.2), (-3.0, -22.4, 5.0), (.8, -18, .6), (.8, -18, .5), 26, 28))
    P('4F', (0, 3.2, (2.4, -21.6, 1.0), (2.35, -21.55, 1.05), (-.9, -18.4, 1.0), (-.9, -18.4, 1.15), 36, 37), (3.2, 9, (-.15, -20.4, 1.0), (-.35, -20.25, 1.02), (-2.2, -18.95, 1.32), (-2.2, -18.95, 1.36), 42, 48))
    P('5C', (0, 2.3, (-2.95, -18.9, .85), (-3.05, -19.0, .88), (-3.95, -20.5, 1.34), (-3.95, -20.5, 1.36), 40, 43), (2.3, 9, (-4.25, -19.0, 1.0), (-4.40, -19.2, 1.02), (-5.08, -20.7, 1.34), (-5.08, -20.7, 1.38), 43, 52))
    P('5E', (1.0, 2.6, (9.7, -23.4, .68), (9.55, -23.25, .72), (8.0, -22.5, 1.38), (8.0, -22.5, 1.40), 36, 40))
    P('6C', (1.6, 3.6, (-1.0, -14.0, .50), (-.88, -14.15, .55), (0, -15.5, 1.12), (0, -15.5, 1.15), 38, 44))
    P('6D', (1.3, 3.4, (.75, -12.5, -5.1), (.68, -12.6, -5.3), (.05, -13.4, -6.8), (.05, -13.4, -6.8), 34, 39))
    P('6F', (0, 2.4, (-2.2, -13.6, .55), (-2.1, -13.7, .58), (.4, -16.3, 1.1), (.4, -16.3, 1.1), 33, 34), (2.4, 4.7, (.95, -16.8, 1.62), (1.05, -16.95, 1.62), (2.2, -18.6, 1.40), (2.2, -18.6, 1.42), 40, 45), (4.7, 12, (-1.6, -13.5, .68), (-1.0, -14.1, .76), (0, -15.5, 1.18), (0, -15.5, 1.24), 38, 48))
    P('6H', (2.1, 4.0, (-1.45, -15.9, 1.05), (-1.30, -16.0, 1.05), (.42, -17.1, 1.16), (.42, -17.1, 1.18), 37, 42), (4.0, 9, (-1.35, -17.55, 1.05), (-1.20, -17.35, 1.05), (0, -15.85, 1.20), (0, -15.85, 1.22), 37, 43))
    P('1E', (0, 1.25, (1.45, -2.0, .42), (1.35, -1.85, .34), (.40, -.60, .36), (.44, -.66, .14), 45, 52), (1.25, 7, (1.30, -1.70, .74), (1.08, -1.46, .62), (.45, -.67, .05), (.45, -.67, .05), 72, 82)); Q.get('1E', {})['foc5'] = 0
    P('1F', (0, 2.7, (-4.0, -.7, .75), (-4.5, -1.4, 1.1), (4.8, 3.1, 2.7), (4.8, 3.3, 2.9), 25, 27), (2.7, 7, (1.75, 2.0, .85), (1.35, 1.6, 1.0), (0, 0, 1.12), (0, 0, 1.18), 38, 46))
    P('2D', (0, 1.9, (-.35, .9, 1.4), (-.42, .95, 1.39), (-1.6, 1.5, 1.08), (-1.6, 1.5, 1.08), 32, 33), (1.9, 7, (-2.12, 1.92, 1.30), (-2.04, 1.84, 1.30), (-1.57, 1.08, 1.17), (-1.57, 1.08, 1.19), 35, 39))
    P('7B', (0, 6, (-1.7, -16.7, 1.0), (2.4, -14.2, 2.5), (-430, 1800, 230), (90, 1800, 530), 24, 20))
    P('6J', (0, 9, (-2.1, -15.5, .62), (-1.4, -16.0, .72), (.2, -17.5, .98), (.2, -17.5, 1.02), 36, 45))
    if '10B' in Q: P('10B', (0, 1.85, (5.30, -1.30, 1.18), (5.45, -1.22, 1.16), (3.3, -1.0, 1.05), (4.7, -1.0, 1.08), 27, 27), (1.85, 9, (4.05, -.60, 1.36), (5.70, -.62, 1.30), (5.45, -1.02, 1.04), (7.6, -1.02, 1.02), 30, 34))   # her face first, then her hand and the door that steps away
