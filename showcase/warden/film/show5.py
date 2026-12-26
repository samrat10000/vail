"""show5.py: POWER NIGHT as a real night show (OPEN=1). Colour in the crowd, moving show lights, a roof with light, live screens, banners, people who float, a wet stage with light lines. No smoke."""
import os, random, math
from math import sin, cos, pi, radians
import numpy as np
ON = os.environ.get('OPEN') == '1'; IDS = '1J 1K 1L 1M 1N 1O 1P 1Q 1R 1S'.split()
CY, MG, GO, VI = (.05, .62, 1.), (1., .07, .36), (1., .52, .09), (.38, .14, 1.)
PAL = [CY, MG, GO, VI]; G = {'t': [], 'beam': [], 'spot': [], 'img': {}}
ART = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'screens')
def tval(t):
    v = t.nodes.new('ShaderNodeValue'); G['t'].append(v.outputs[0]); return v.outputs[0]
def build(w, people, bpy):
    if not ON: return
    import dress; P = people; col = w.COLS['S_stadium']; dress.into(w, 'S_stadium'); w.CUR[0] = col; D = w.MATS['dark']; S = w.STEEL(); r = random.Random(21); G['bpy'] = bpy; G['w'] = w
    for o in list(col.objects):
        if o.name.split('.')[0] == 'crowdf': bpy.data.objects.remove(o, do_unlink=True)
    crowd(bpy, w); floor(w, P)
    gl = [P.glow('show%d' % i, c, 3.2) for i, c in enumerate(PAL)]; dim = [P.glow('showd%d' % i, c, 1.1) for i, c in enumerate(PAL)]
    # roof: ribs over the stands, a light line on the inner edge
    B = []; n = 44
    for i in range(n):
        a = 2*pi*i/n; X = lambda R, z: (cos(a)*R, sin(a)*R, z); B += [P.bar(X(55, 13), X(54, 27), .22), P.bar(X(54, 27), X(35, 25.2), .16), P.bar(X(54, 23.5), X(35, 25.0), .10), P.bar(X(47, 26.2), X(47, 24.3), .07), P.bar(X(41, 25.7), X(41, 24.8), .06)]
    for R, z in ((35, 25.1), (41, 25.8), (47, 26.4), (54, 27)): B.append(P.sweep([(cos(a)*R, sin(a)*R, z) for a in np.linspace(0, 2*pi, 132, endpoint=False)], .14, 6, True))
    P.merge('roof5', B, S, None)
    for k in range(4):   # four long pieces of the light line, one colour each
        a0 = k*pi/2+.35; P.merge('rim5', [P.sweep([(cos(a)*34.8, sin(a)*34.8, 24.75) for a in np.linspace(a0, a0+pi/2-.05, 40)], .13, 6)], gl[(k+1) % 4], None)
    # tall light columns between the advertising wall and the crowd
    for i in range(20):
        a = 2*pi*(i+.5)/20; c, s = cos(a)*22.2, sin(a)*22.2; w.box('tot', (.62, .34, 6.2), (c, s, 1.9), D, .04, (0, 0, math.degrees(a)-90)); m = gl[i % 4]
        for j in range(9): w.box('totl', (.44, .05, .10+.055*j), (c-cos(a)*.20, s-sin(a)*.20, -.5+.62*j), m, 0, (0, 0, math.degrees(a)-90))
    cloth = [P.surface('ban%d' % i, c, .8, 60, .3, .4, None, .3, .3) for i, c in enumerate([(.02, .16, .26), (.34, .015, .07), (.42, .19, .02), (.10, .03, .30)])]; em = w.old('bane', (1, .86, .62), .5, 0, .8)
    for i in range(24):   # long banners under the roof, each with the sign of the night: an open ring
        a = 2*pi*(i+.5)/24; R = 35.4; t = (-sin(a), cos(a)); V = np.array([[(cos(a)*(R+.18*sin(u*5+i))+t[0]*x, sin(a)*(R+.18*sin(u*5+i))+t[1]*x, 24.4-u*7.4-(.8*(1-abs(x)/1.15) if u == 1 else 0)) for x in np.linspace(-1.15, 1.15, 9)] for u in np.linspace(0, 1, 22)]); P.link(P.grid('ban', V, cloth[i % 4], False)); P.merge('bans', [P.sweep([(cos(a)*(R-.35)+t[0]*.62*cos(q), sin(a)*(R-.35)+t[1]*.62*cos(q), 21.2+.62*sin(q)) for q in np.linspace(.6, 2*pi+.05, 26)], .07, 6)], em, None)
    # live screens
    for k, (a, who) in enumerate(((127, 'Rosa'), (228, 'Soren'), (316, 'Dash'))):
        a = radians(a); e = w.empty('scr', (cos(a)*26.4, sin(a)*26.4, 0)); e.rotation_euler = (0, 0, a-pi/2); w.box('b', (15, .8, 8.6), (0, .5, 7.6), D, .1, par=e); [w.box('leg', (.5, .5, 6), (x*5, .6, 1.6), S, par=e) for x in (-1, 1)]
        for x in (-7.35, 7.35): w.box('sl', (.10, .06, 8.2), (x, .06, 7.6), gl[k], 0, par=e)
        m, tex = screen(bpy, 'live%d' % k); me = bpy.data.meshes.new('live'); me.from_pydata([(-7.1, .04, 3.6), (7.1, .04, 3.6), (7.1, .04, 11.6), (-7.1, .04, 11.6)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[i], 'uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; me.materials.append(m); o = bpy.data.objects.new('live', me); col.objects.link(o); o.parent = e; G['img'][k] = tex
    floaters(w, P, r)
    for i in range(18):   # show lights: a cone that you see in the wet air
        a = 2*pi*i/18; o = cone(w, P, bpy, 'bm%d' % i, PAL[(i*3+i//4) % 4], 46 if i % 3 else 90, 2.1 if i % 3 else 3.2); o.location = (cos(a)*35, sin(a)*35, 24.6); G['beam'].append((o, a, i))
    for i in range(6):   # and real coloured light that runs over the stands
        l = bpy.data.lights.new('sweep', 'SPOT'); l.energy = 0; l.color = PAL[i % 4]; l.spot_size = radians(46); l.spot_blend = .8; l.shadow_soft_size = .5; o = bpy.data.objects.new('sweep', l); col.objects.link(o); a = 2*pi*i/6+.3; o.location = (cos(a+pi)*8, sin(a+pi)*8, 22); G['spot'].append((o, a, i))
    G['L'] = [(o, o.data.energy, i) for i, o in enumerate([o for o in col.objects if o.type == 'LIGHT' and o.name.split('.')[0] == 'L'])]
def crowd(bpy, w):
    m = bpy.data.materials.get('crowdm'); t = m.node_tree; b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); N = t.nodes.new; L = t.links.new
    def M(op, a, b_=0.):
        q = N('ShaderNodeMath'); q.operation = op
        for i, x in enumerate((a, b_)):
            if isinstance(x, (int, float)): q.inputs[i].default_value = x
            else: L(x, q.inputs[i])
        return q.outputs[0]
    g = N('ShaderNodeNewGeometry'); s = N('ShaderNodeSeparateXYZ'); L(g.outputs['Position'], s.inputs[0]); a = M('ARCTAN2', s.outputs[1], s.outputs[0]); T = tval(t); u = M('FRACT', M('ADD', M('DIVIDE', a, 2*pi), 1.)); rp = N('ShaderNodeValToRGB'); rp.color_ramp.interpolation = 'EASE'; e = rp.color_ramp.elements; cols = [CY, MG, GO, VI, CY, GO, MG, VI]; e[0].position = 0; e[0].color = (*cols[0], 1); e[1].position = .97; e[1].color = (*cols[0], 1)
    for i in range(1, 8): q = e.new(i/8+.02); q.color = (*cols[i], 1)
    L(u, rp.inputs[0]); wv = M('POWER', M('ADD', M('MULTIPLY', M('SINE', M('SUBTRACT', M('ADD', M('MULTIPLY', a, 7.), M('MULTIPLY', s.outputs[2], .45)), M('MULTIPLY', T, 3.2))), .5), .5), 2.); k = M('ADD', M('MULTIPLY', wv, 1.), .12)
    old = b.inputs['Emission Strength'].links[0].from_socket; L(M('MULTIPLY', M('MULTIPLY', old, k), .55), b.inputs['Emission Strength']); L(rp.outputs[0], b.inputs['Emission Color'])
def floor(w, P):
    m = w.MATS['stage']; t = m.node_tree; b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); N = t.nodes.new; L = t.links.new   # rain water lies in flat pools between rougher places
    c = N('ShaderNodeTexCoord'); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .55; n.inputs['Detail'].default_value = 5; L(c.outputs['Object'], n.inputs['Vector']); r = N('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .38; e[0].color = (.05,)*3+(1,); e[1].position = .68; e[1].color = (.27,)*3+(1,); L(n.outputs[0], r.inputs[0]); L(r.outputs[0], b.inputs['Roughness'])
    f = lambda R, a0=0, a1=2*pi, z=.004: [(cos(a)*R, sin(a)*R, z) for a in np.linspace(a0, a1, 90)]
    gl = [P.glow('fl%d' % i, c, 1.5) for i, c in enumerate(PAL)]
    for R, k, q in ((11.9, 0, 4), (9.2, 2, 3), (4.3, 1, 2)):
        for j in range(q): a = 2*pi*j/q+R; P.merge('ring5', [P.sweep(f(R, a, a+2*pi/q-.16), .028, 5, False, .3)], gl[(k+(j % 2)*3) % 4 if R > 10 else k], None)
    for i in range(36): a = 2*pi*i/36; P.merge('tick5', [P.bar((cos(a)*12.15, sin(a)*12.15, .003), (cos(a)*12.6, sin(a)*12.6, .003), .02)], gl[0 if i % 3 else 2], None)
def screen(bpy, n):
    m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N = t.nodes.new; L = t.links.new; o = N('ShaderNodeOutputMaterial'); e = N('ShaderNodeEmission'); i = N('ShaderNodeTexImage'); i.extension = 'EXTEND'; L(i.outputs[0], e.inputs[0]); e.inputs[1].default_value = 2.0; L(e.outputs[0], o.inputs[0]); return m, i
def cone(w, P, bpy, n, c, ln, R):
    m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N = t.nodes.new; L = t.links.new; o = N('ShaderNodeOutputMaterial'); mx = N('ShaderNodeMixShader'); tr = N('ShaderNodeBsdfTransparent'); e = N('ShaderNodeEmission'); e.inputs[0].default_value = (*c, 1); e.inputs[1].default_value = 1.6
    lw = N('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; g = N('ShaderNodeTexCoord'); s = N('ShaderNodeSeparateXYZ'); L(g.outputs['Object'], s.inputs[0])
    def M(op, a, b): q = N('ShaderNodeMath'); q.operation = op; [L(x, q.inputs[i]) if not isinstance(x, (int, float)) else setattr(q.inputs[i], 'default_value', x) for i, x in enumerate((a, b))]; return q.outputs[0]
    f = M('POWER', M('SUBTRACT', 1., lw.outputs['Facing']), 2.4); fade = M('POWER', M('MAXIMUM', 0., M('ADD', 1., M('DIVIDE', s.outputs[2], ln))), 1.7); L(M('MULTIPLY', M('MULTIPLY', f, fade), .30), mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(e.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0])
    a = np.linspace(0, 2*pi, 40); V = np.array([[(cos(q)*(.16+R*u), sin(q)*(.16+R*u), -ln*u) for q in a] for u in np.linspace(0, 1, 14)]); c_ = P.link(P.grid(n, V, m)); c_.visible_shadow = c_.visible_diffuse = False; return c_
def floaters(w, P, r):
    """some people in the stands float: everyone in this city has something"""
    import dress; PR = dress.PRS[0]; G['fly'] = []
    for i in range(22):
        a = r.uniform(20, 160) if i % 3 else r.uniform(200, 340)
        while min(abs(a-b) for b in (52, 127, 228, 316)) < 21: a = r.uniform(0, 360)   # never in front of a screen
        a = radians(a); R = r.uniform(19, 31); z = max(2.6, (R-24)*.62)+r.uniform(2.2, 4.6); q = PAL[r.randrange(4)]; top = r.choice([(.30, .05, .07), (.06, .16, .28), (.35, .22, .04), (.14, .07, .28), (.34, .33, .30)])
        o = dress.scatter('floater', PR, [(r.choice((0, 1, 2)), (0, 0, 0), a-pi/2+r.uniform(-.5, .5), 1.1, [(*top, 1), (.45, .27, .17, 1), (.05, .03, .02, 1), (.03, .03, .04, 1), (*q, 0)])], dress.bpy.data.materials['crowdm']); o.location = (cos(a)*R, sin(a)*R, z); G['fly'].append((o, z, r.random()*6))
        for z_, s in ((-.10, .55), (-.28, .36)): e = P.merge('halo', [P.sweep([(cos(x)*s, sin(x)*s, z_) for x in np.linspace(0, 2*pi, 28, endpoint=False)], .022, 5, True)], P.glow('show%d' % PAL.index(q), q, 3.2), None); e.parent = o
WHO = {'1J': ('Rosa',)*3, '1K': ('Soren', 'Rosa', 'Soren'), '1L': ('Dash', 'Rosa', 'Soren'), '1M': ('Dash', 'Rosa', 'Soren'), '1N': ('Rosa', 'Soren', 'Dash')}
STAR = {'1J': [(0, 'Rosa')], '1K': [(0, 'Soren'), (1.95, 'Rosa')], '1L': [(0, 'Dash')], '1M': [(0, 'Dash')], '1R': [(0, 'Rosa')]}
def star(q, W, t, CH, L5):
    """the person who shows a power gets a warm lamp in front and two colours on the edges"""
    L = [n for s, n in STAR.get(q['id'], []) if t >= s]
    if not L or (q['id'] == '1M' and t > 2.05) or (q['id'] == '1R' and t > 1.9): return
    from mathutils import Vector
    p = CH[L[-1]].root.matrix_world.translation.copy()+Vector((0, 0, 1.15)); c = G['bpy'].context.scene.camera.matrix_world.translation; d = c-p; d.z = 0; d = d.normalized() if d.length > .1 else Vector((0, -1, 0)); s = Vector((-d.y, d.x, 0)); k = 1.15 if q['id'] == '1R' else 1
    L5.lamp('key', p+d*2.8+s*2.3+Vector((0, 0, -.35 if q['id'] == '1J' else 1.3)), p, (170 if q['id'] == '1J' else 330)*k, (1, .80, .58)); L5.lamp('rim', p-d*2.4+s*2.2+Vector((0, 0, 1.5)), p, 620*k, (.20, .70, 1)); L5.lamp('back', p-d*2.4-s*2.4+Vector((0, 0, 1.2)), p, 620*k, (1, .20, .50))
def light(q, W, t, CH, L5):
    if not ON or q['id'] not in IDS or not G['beam']: return
    from mathutils import Vector
    star(q, W, t, CH, L5); i_ = q['id']; dead = i_ == '1S'; spot = i_ in ('1N', '1O', '1P', '1Q', '1R') and not (i_ == '1N' and t < 2.35); T = t+IDS.index(i_)*5.3
    for s in G['t']: s.default_value = T
    for o, a, i in G['beam']:
        up = i % 3 == 0; h = .55*sin(T*.7+i*1.3); d = Vector((cos(a+pi+h)*(.55 if up else 1), sin(a+pi+h)*(.55 if up else 1), 1.0 if up else -.55+.18*sin(T*.9+i*2))); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); o.hide_render = dead or (spot and not up)
    k = 0 if dead else .16 if spot else 1
    for o, a, i in G['spot']: z = Vector((cos(a+.5*sin(T*.6+i))*34, sin(a+.5*sin(T*.6+i))*34, 5)); o.rotation_euler = (z-o.location).to_track_quat('-Z', 'Y').to_euler(); o.data.energy = 42000*k
    for o, e, i in G['L']: o.data.energy = e*(.20 if spot else .45 if dead else .8)
    for o, z, p in G['fly']: o.location.z = z+.22*sin(T*1.4+p); o.hide_render = dead; [setattr(c, 'hide_render', dead) for c in o.children]
    for k_, tex in G['img'].items():
        n = 'off' if dead else WHO.get(i_, ('Veil',)*3)[k_]; n = 'one' if i_ == '1N' and t >= 2.35 else n; f = os.path.join(ART, n+'.png')
        if os.path.exists(f): tex.image = G['bpy'].data.images.load(f, check_existing=True)
