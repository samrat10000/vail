"""cast5.py: people and things of the new opening (OPEN=1): Rosa, Soren, Dash, the truck, the hanging rain, the list, the puddle."""
import os, random
import numpy as np
from math import sin, cos, pi, radians
ON = os.environ.get('OPEN') == '1'
def before(world, people):
    """call before world.build_all()"""
    if not ON: return
    P = people; T = world.KIT['Teen']
    for n in ('Rosa', 'Soren', 'Dash'): world.KIT[n] = T
    def act(name, scale, top, legs, skin, hair, accent, kind, seed=5):
        s = P.Person(name, scale); m = P.surface('top'+name, top, .72, 80, .4, .5, tuple(min(1, x*1.6+.05) for x in top), .4, .3); tr = P.surface('leg'+name, legs, .82, 105, .45, .5, None, .4, .3); th = P.surface('th'+name, accent, .6, 0, 0, 0, None, 0, .4); sk = P.skinm('skin'+name, skin); bt = P.surface('shoe'+name, (.55, .54, .52), .5, 0, 0, .5, None, .4); ac = P.surface('acc'+name, accent, .55, 60, .3, .4, None, .3, .3); st = P.steel(); G, Y = P.tapes(s, 0, None)
        s.torso(m); s.zipper(); A = {}; B = {}
        for d in 'lr':
            A[d] = s.arm(d, m, sk); B[d] = s.leg(d, tr, bt)
            for z, h in ((-.24, .10), (-.42, .05)): P.ringband(s, A[d], z, h, ac if h > .06 else G, s.J['a'+d])
            P.ringband(s, B[d], -1.30, .10, ac, s.low['l'+d])
        for z, h, k in ((.60, .16, ac), (.72, .04, G), (.48, .04, G)): P.ringband(s, s.tv, z, h, k, s.tor)
        P.beltring(s, .24, P.surface('belt'+name, (.03, .028, .028), .6, 110, .4, .5, None, .4, .2), s.tor)
        s.skull(sk); H = P.hairm('hair'+name, *hair); girl = kind == 'girl'; s.face = P.Face(s, sk, H, thick=.85 if girl else 1.05, **({'lash': .8} if girl else {}))
        if kind == 'girl': P.collar(s, m); P.buckle(s, 0, s.front(0, .24)-.075, .24, .20, .12, P.surface('champ', (.62, .40, .10), .35, 0, 0, .4, None, .2, 0, 0, 0, 80., .004), s.tor); P.swept(s, H, bun=True)
        elif kind == 'hood': s.hood(m, th); s.fringe = 1.2; P.messy(s, H, seed, 1.0, 0)
        else: P.collar(s, m); P.curls(s, H)
        return s
    P.rosa = lambda: act('Rosa', .98, (.42, .018, .03), (.03, .028, .035), (.40, .215, .125), ((.085, .022, .010), (.30, .085, .035)), (.75, .48, .10), 'girl')
    P.soren = lambda: act('Soren', .93, (.16, .30, .42), (.05, .06, .08), (.66, .45, .35), ((.55, .56, .60), (.85, .88, .92)), (.75, .82, .88), 'hood', 9)
    P.dash = lambda: act('Dash', .97, (.17, .05, .36), (.028, .03, .036), (.20, .10, .06), ((.014, .010, .009), (.05, .03, .02)), (.45, .75, .06), 'curl')
def build(w, people):
    """call after set4.build, before HOME is saved"""
    if not ON: return
    import bpy, dress, cine; P = people; w.POSE.update(
        hold5=w.ps(al=(166, -16, 6), ar=(166, -16, 6), ll=(10, 12, 14), lr=(-8, 12, 10), t=(2, 0, 0), h=(-14, 0, 0)), load=w.ps(al=(150, -24, 34), ar=(150, -24, 34), ll=(40, 16, 62), lr=(40, 16, 62), t=(6, 0, 0), h=(-18, 0, 0)), stop=w.ps(al=(98, 14, 16), ar=(98, 14, 16), ll=(26, 8, 22), lr=(-20, 8, 8), t=(8, 0, 0), h=(-8, 0, 0)),
        leap=w.ps(al=(140, 30, 20), ar=(-30, 30, 40), ll=(70, 6, 60), lr=(-30, 6, 40), t=(10, 0, 0), h=(-6, 0, 0)), mopup=w.ps(al=(52, -16, 30), ar=(38, -14, 44), t=(4, 0, 0), h=(-16, 0, 0), ll=(6, 4, 4), lr=(-6, 4, 4)),
        mop1=w.ps(ar=(30, 8, 46), al=(4, 5, 12), h=(4, 0, 0), lr=(4, 3, 4)), list=w.ps(al=(52, -4, 70), ar=(-4, 5, 14), h=(8, 0, 0)), bend=w.ps(t=(30, 0, 0), h=(16, 0, 0), al=(34, 6, 40), ar=(34, 6, 40), ll=(10, 5, 14), lr=(6, 5, 14)), pick=w.ps(ll=(78, 10, 112), lr=(66, 10, 112), t=(34, 0, 0), al=(36, 0, 40), ar=(62, 0, 4), h=(10, 0, 0)))
    dress.into(w, 'S_stadium'); w.CUR[0] = w.COLS['S_stadium']; truck(w, bpy, P)
    D = water(w, 'dropm', .16); D2 = water(w, 'dropm2', .015); r = random.Random(8)
    def ball(p, a, b, k=6, n=8): return P.sweep([(p[0], p[1], p[2]-b*cos(pi*i/k)) for i in range(k+1)], lambda u: max(.0006, a*sin(pi*u)**(.75 if u < .5 else 1.0)), n)
    def froz(e):
        L = []
        for i in range(1300):
            x, y, z = r.uniform(-11, 9), r.uniform(-9, 9), r.uniform(.15, 9.5)
            if abs(x) < 3.4 and abs(y) < 1.4 and 3.1 < z < 9: continue
            if -3.4 < x < .2 and y < 1 and 5.6 < z < 8.4: continue   # nothing in front of the runner on the roof
            if -6 < x < -.6 and -6.2 < y < 1 and abs((x+1.7)-(y*.65)) < 1.5 and z > 5.8: continue   # the line from the lens to the roof stays free
            a = r.uniform(.028, .060)*(1.5 if r.random() < .12 else 1); L.append(ball((x, y, z), a, a*r.uniform(1.0, 1.5)))
        for i in range(260): x, y = r.uniform(-3.2, 3.2), r.uniform(-1.2, 1.2); a = r.uniform(.03, .075); L.append(ball((x, y, 3.0+.30-r.random()**2*.8), a, a*.9))   # the bed that carries the truck
        P.merge('fz', L, D, e)
    w.prop('froz', froz)
    for i in range(13): w.prop('stp%d' % i, lambda e: P.merge('sp', [ball((0, 0, 0), .34, .10, 10, 20)]+[ball((.30*cos(k*1.3), .30*sin(k*1.3), .03*sin(k*5)), .03, .03) for k in range(5)], D, e))
    for i in range(24): w.prop('td%d' % i, lambda e, i=i: P.merge('tdm', [ball((0, 0, 0), .0125+.004*(i % 3), .015+.004*(i % 3), 12, 16)], D2, e))
    w.prop('puddle', lambda e: w.cyl('pd', .95, .006, (0, 0, 0), w.old('puddlem', (.010, .014, .020), .025, 0), 64, par=e))
    pa = w.old('listp', (.80, .78, .70), .7); bk = w.old('listb', (.10, .055, .03), .6); ink = w.old('listi', (.03, .03, .035), .8)
    def lst(e):
        w.box('b', (.24, .012, .34), (0, .008, 0), bk, .006, par=e); w.box('p', (.215, .003, .30), (0, 0, -.008), pa, 0, par=e); w.box('c', (.09, .02, .03), (0, -.004, .155), w.STEEL(), .005, par=e); w.text('lt', 'POWER NIGHT 2030', .019, (0, -.004, .115), ink, par=e)
        for k in range(8): w.box('l', (.10+.02*(k % 3), .001, .006), (-.03, -.003, .085-.026*k), ink, 0, par=e); w.box('t', (.012, .001, .012), (.08, -.003, .085-.026*k), ink, 0, par=e)
        w.text('lv', 'VEIL', .022, (-.02, -.004, -.146), ink, par=e)
    w.prop('list', lst)
    def beam(e):   # the light of the stadium lamp in the wet air, and its pool on the floor. Light only
        m = bpy.data.materials.new('beamm'); m.use_nodes = True; t = m.node_tree; N = t.nodes; N.clear(); o = N.new('ShaderNodeOutputMaterial'); mx = N.new('ShaderNodeMixShader'); tr = N.new('ShaderNodeBsdfTransparent'); em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (1, .93, .78, 1); em.inputs[1].default_value = .55; lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; iv = N.new('ShaderNodeMath'); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = 1; pw = N.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 2.2; ml = N.new('ShaderNodeMath'); ml.operation = 'MULTIPLY'; ml.inputs[1].default_value = .055; L = t.links.new
        L(lw.outputs['Facing'], iv.inputs[1]); L(iv.outputs[0], pw.inputs[0]); L(pw.outputs[0], ml.inputs[0]); L(ml.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(em.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0])
        a = np.linspace(0, 2*pi, 64); top = (-1.5, -6., 13.); V = np.array([[(top[0]*u+cos(q)*(1.25-1.15*u), top[1]*u+sin(q)*(1.25-1.15*u), .01+top[2]*u) for q in a] for u in np.linspace(0, 1, 24)]); c = P.link(P.grid('beamc', V, m), e); c.visible_shadow = c.visible_diffuse = c.visible_glossy = False
    w.prop('beam', beam)
def water(w, n, glow):
    """clear water: dark in the middle, bright at the rim"""
    m = w.old(n, (.80, .90, 1.), .0, 0, glow); b = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'); b.inputs['Transmission Weight'].default_value = 1.; b.inputs['IOR'].default_value = 1.333; b.inputs['Roughness'].default_value = .02; b.inputs['Specular IOR Level'].default_value = 1.
    for x in ('Emission Color',): b.inputs[x].default_value = (.45, .70, 1., 1)
    return m
def truck(w, bpy, P):
    """a film-size delivery truck. Origin below the wheels. Front is +X"""
    e = w.empty('truck', (0, 40, -30)); w.SET['truck'] = e; b = lambda *a, **k: w.box(*a, par=e, **k); W_ = w.old('trw', (.62, .62, .58), .38); C = w.old('trc', (.50, .035, .025), .28); K = w.old('trk', (.018, .019, .022), .55); G = w.old('trg', (.015, .022, .03), .05); S = w.STEEL(); Y = w.old('trl', (1, .92, .74), .3, 0, 9.); R = w.old('trr', (1, .03, .015), .3, 0, 5.); A = w.old('tra', (1, .42, .03), .3, 0, 4.); T = w.old('trt', (.012, .012, .012), .85)
    for y in (-.42, .42): b('fr', (5.9, .12, .20), (0, y, .52), K, .01)
    for i in range(7): b('fx', (.10, .96, .14), (-2.7+i*.9, 0, .52), K, .01)
    b('eng', (.9, .6, .5), (2.1, 0, .60), S, .05); w.cyl('shaft', .055, 3.6, (-.1, 0, .46), S, rot=(0, 90, 0), par=e); w.cyl('tank', .24, 1.0, (.5, -.80, .52), S, rot=(0, 90, 0), par=e); w.cyl('exh', .06, 2.4, (-.6, .64, .48), S, rot=(0, 90, 0), par=e)
    b('box', (4.15, 2.22, 2.20), (-.98, 0, 1.84), W_, .05)
    for z in (.80, 2.90): b('rail', (4.20, 2.28, .10), (-.98, 0, z), S, .02)
    for x in (-3.02, 1.06): [b('post', (.10, .10, 2.1), (x, y*1.10, 1.85), S, .02) for y in (-1, 1)]
    for i in range(9): [b('rib', (.035, .02, 1.95), (-2.75+i*.46, y*1.12, 1.84), W_, .006) for y in (-1, 1)]
    b('roofs', (3.9, .05, .02), (-.98, .6, 2.955), S); b('roofs', (3.9, .05, .02), (-.98, -.6, 2.955), S)
    for y, a in ((-1.145, 0), (1.145, 180)):
        b('pan', (3.0, .012, .92), (-.98, y, 1.92), C, 0); o = w.text('trtx', 'POWER NIGHT', .40, (-.98, y*1.008, 1.98), w.old('trtw', (.9, .88, .8), .5), par=e); o.rotation_euler = (pi/2, 0, radians(a)); o = w.text('trtx', 'ONE CITY. EVERY GIFT.', .17, (-.98, y*1.008, 1.62), w.old('trtw', (.9, .88, .8), .5), par=e); o.rotation_euler = (pi/2, 0, radians(a))
    b('cab', (1.45, 2.06, 1.05), (2.02, 0, 1.06), C, .14); b('cabt', (1.15, 1.92, .85), (1.86, 0, 1.92), C, .16); b('ws', (.05, 1.68, .62), (2.44, 0, 1.92), G, .02); [b('sw', (.70, .03, .54), (1.92, y*.965, 1.92), G, .02) for y in (-1, 1)]
    b('bump', (.22, 2.14, .26), (2.80, 0, .56), K, .05); b('gril', (.05, 1.10, .34), (2.76, 0, 1.02), K, .02); [b('gb', (.03, 1.04, .025), (2.79, 0, .90+.08*i), S) for i in range(4)]
    for y in (-1, 1):
        b('hl', (.06, .34, .20), (2.75, y*.78, 1.02), Y, .03); b('ind', (.05, .10, .18), (2.74, y*1.0, 1.02), A, .02); b('tl', (.05, .26, .13), (-3.08, y*.90, .62), R, .02); b('mir', (.08, .16, .34), (2.36, y*1.20, 1.80), K, .03); b('mira', (.03, .20, .03), (2.36, y*1.10, 1.93), K); b('hdl', (.16, .03, .035), (1.62, y*1.04, 1.24), S, .008); b('mud', (.85, .30, .06), (-2.0, y*.98, 1.0), K, .02); b('stepb', (.6, .2, .05), (1.9, y*1.0, .52), S, .01)
        for x in (-2.0, 1.95): w.cyl('wh', .44, .28, (x, y*.94, .44), T, 40, rot=(90, 0, 0), par=e); w.cyl('hub', .23, .30, (x, y*.945, .44), S, 24, rot=(90, 0, 0), par=e); [w.cyl('nut', .022, .32, (x+.14*cos(a), y*.95, .44+.14*sin(a)), K, 8, rot=(90, 0, 0), par=e) for a in [2*pi*i/6 for i in range(6)]]
    for i in range(5): b('mk', (.03, .10, .05), (2.02, -.6+.3*i, 2.36), A, .01)
