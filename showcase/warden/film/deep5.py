"""deep5.py: the underground hall gets size and colour (OPEN=1): two walkways with warm lamps, big pumps, falling water, turning warning lights, warm light up the wall. No smoke."""
import os, random, math
from math import sin, cos, pi, radians
import numpy as np
ON = os.environ.get('OPEN') == '1'; G = {'bea': [], 'up': [], 't': []}
at = lambda d, R, z=0.: (cos(radians(d))*R, sin(radians(d))*R, z)
def build(w, people, bpy):
    if not ON: return
    import dress, show5; P = people; c = w.COLS['S_deep']; dress.into(w, 'S_deep'); w.CUR[0] = c; S = w.STEEL(); Y = w.YEL(); D = w.MATS['dark']; RU = w.RUST(); G['bpy'] = bpy
    WA = P.glow('d5warm', (1, .50, .16), 7.); AM = P.glow('d5amb', (1, .30, .03), 9.); TE = P.glow('d5teal', (.06, .85, .80), 3.5); PU = P.surface('d5pump', (.035, .16, .15), .38, 0, 0, .6, (.10, .30, .28), .3); PO = P.surface('d5or', (.62, .15, .02), .42, 0, 0, .6, (.5, .3, .2), .3)
    arc = lambda R, z, a0=196, a1=344, n=110: [at(a, R, z) for a in np.linspace(a0, a1, n)]
    for z in (9.4, 21.):   # walkways
        V = np.array([[at(a, R, z) for R in (29.0, 32.2)] for a in np.linspace(196, 344, 110)]); P.link(P.grid('walk5', V, D, False)); L = [P.sweep(arc(29.0, z-.10), .11, 6), P.sweep(arc(32.0, z-.10), .08, 6)]+[P.bar(at(a, 32.4, z-2.3), at(a, 29.1, z-.15), .07) for a in range(198, 344, 6)]+[P.bar(at(a, 29.0, z-.12), at(a, 32.3, z-.12), .05) for a in range(196, 345, 3)]; P.merge('walks5', L, S, None)
        P.merge('walkr5', [P.sweep(arc(29.0, z+h), .035, 6) for h in (.55, 1.1)]+[P.bar(at(a, 29.0, z), at(a, 29.0, z+1.1), .035) for a in np.arange(196, 344.5, 3)], Y, None)
        for a in range(201, 344, 12): w.box('wl5', (.50, .22, .10), at(a, 29.4, z-.26), WA, .02, (0, 0, a-90)); w.box('wlb', (.62, .32, .08), at(a, 29.4, z-.17), S, .02, (0, 0, a-90))
    for a, m in ((209, PU), (233, PO), (322, PU)):   # pumps, as high as a house
        x, y, _ = at(a, 28.6); w.cyl('pu', 1.7, 4.6, (x, y, 2.5), m, 48); w.cyl('puc', 1.95, .35, (x, y, 4.9), S, 48); w.cyl('pub', 2.05, .40, (x, y, .20), S, 48); w.ball('pud', 1.6, (x, y, 5.0), m, (1, 1, .55), seg=32); w.cyl('pur', 1.76, .10, (x, y, 3.6), TE, 48); w.cyl('pur', 1.76, .06, (x, y, 1.3), TE, 48)
        [w.cyl('pun', .08, .5, (x+1.86*cos(q), y+1.86*sin(q), 4.95), S, 8) for q in np.linspace(0, 2*pi, 16, endpoint=False)]; k = at(a, 26.88, 2.5); w.cyl('gau', .34, .10, k, S, 28, rot=(90, 0, a-90)); w.cyl('gaf', .29, .12, at(a, 26.86, 2.5), w.MATS['white'], 28, rot=(90, 0, a-90)); w.box('gah', (.03, .02, .24), at(a, 26.78, 2.56), w.MATS['orange'] if 'orange' in w.MATS else RU, 0, (0, 35, a-90))
        P.merge('pup', [P.sweep([(x, y, 5.6), (x, y, 7.2), at(a, 30.4, 8.0), at(a, 32.6, 8.0)], .42, 14), P.sweep([at(a+4, 28.2, 1.0), at(a+8, 28.6, 1.0), at(a+11, 30.5, 1.1), at(a+12, 32.6, 1.2)], .34, 14)], RU, None)
    # water that falls from broken pipes: light runs down in it
    m = bpy.data.materials.new('fall5'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N = t.nodes.new; K = t.links.new; o = N('ShaderNodeOutputMaterial'); mx = N('ShaderNodeMixShader'); tr = N('ShaderNodeBsdfTransparent'); e = N('ShaderNodeEmission'); e.inputs[0].default_value = (.20, .72, .82, 1); e.inputs[1].default_value = .75; g = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (5, 5, .35); G['t'].append(mp.inputs['Location']); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.6; n.inputs['Detail'].default_value = 4; r = N('ShaderNodeValToRGB'); q = r.color_ramp.elements; q[0].position = .46; q[0].color = (0, 0, 0, 1); q[1].position = .72; q[1].color = (.45, .45, .45, 1)
    K(g.outputs['Object'], mp.inputs[0]); K(mp.outputs[0], n.inputs['Vector']); K(n.outputs[0], r.inputs[0]); K(r.outputs[0], mx.inputs[0]); K(tr.outputs[0], mx.inputs[1]); K(e.outputs[0], mx.inputs[2]); K(mx.outputs[0], o.inputs[0])
    for a, z, b in ((236, 17, 1.0), (251, 29, .7), (296, 33, .8), (330, 16, 1.1)):
        t_ = (-sin(radians(a)), cos(radians(a))); V = np.array([[(at(a, 31.4-1.4*min(1, u*5)**.6)[0]+t_[0]*x*(1+.25*u), at(a, 31.4-1.4*min(1, u*5)**.6)[1]+t_[1]*x*(1+.25*u), z*(1-u)) for x in np.linspace(-b/2, b/2, 7)] for u in np.linspace(0, 1, 30)]); s = P.link(P.grid('fallw', V, m)); s.visible_shadow = False; w.cyl('fpipe', b*.62, 1.6, at(a, 32.0, z+.15), RU, 28, rot=(90, 0, a-90)); w.cyl('fpool', b*1.3, .02, at(a, 29.9, .012), w.MATS.get('blackwater') or D, 32)
    for i, a in enumerate((218, 247, 293, 322)):   # turning warning lights with a beam in the wet air
        p = at(a, 31.2, 7.2); w.cyl('bcb', .20, .16, (p[0], p[1], p[2]-.18), D, 20); w.cyl('bcl', .15, .26, p, AM, 20); o = show5.cone(w, P, bpy, 'bcn%d' % i, (1, .30, .03), 15, 1.7); o.location = p; G['bea'].append((o, i))
    for i, a in enumerate((212, 240, 270, 304, 332)):   # warm light that climbs the wall
        l = bpy.data.lights.new('up5', 'SPOT'); l.color = ((1, .46, .16), (.10, .72, .80))[i % 2]; l.energy = 0; l.spot_size = radians(62); l.spot_blend = .9; l.shadow_soft_size = .3; o = bpy.data.objects.new('up5', l); c.objects.link(o); o.location = at(a, 27.5, .5); from mathutils import Vector; o.rotation_euler = (Vector(at(a, 32.8, 11))-o.location).to_track_quat('-Z', 'Y').to_euler(); G['up'].append(o)
    north(w, P, S, Y, D, RU, WA, TE)
    for nd in w.MATS['coolstrip'].node_tree.nodes:
        for k in ('Emission Color', 'Base Color'):
            if k in nd.inputs: nd.inputs[k].default_value = (.42, .86, 1, 1)
def north(w, P, S, Y, D, RU, WA, TE):
    """the wall that breaks later: walkways, pipes, lamps and signs hang on its panels and fall with them"""
    r = random.Random(17); GR = P.surface('d5gr', (.05, .20, .17), .45, 0, 0, .6, (.3, .3, .28), .3); OR = P.surface('d5or2', (.55, .13, .02), .45, 0, 0, .6, (.4, .3, .2), .3); BK = w.MATS['dark']
    rb = lambda s, l: P.rbox(s, min(s)*.2, 1, l)
    for i, (o, a, lv, l, ro) in enumerate(w.WALL):
        if sin(a) <= -.02 or lv > 2: continue
        k = i % 36; put = lambda n, B, m: P.merge(n, B, m, o); z = {0: 1.9, 1: -1.5, 2: 0.}[lv]; L = 5.74; y0 = -.36
        if lv < 2:
            put('nw', [rb((L, 2.6, .07), (0, y0-1.3, z))], BK); put('ns', [P.bar((-L/2, y0-2.6, z-.09), (L/2, y0-2.6, z-.09), .10), P.bar((-L/2, y0-.1, z-.09), (L/2, y0-.1, z-.09), .07)]+[P.bar((x, y0, z-2.0), (x, y0-2.5, z-.12), .07) for x in (-1.9, 1.9)], S)
            put('nr', [P.bar((-L/2, y0-2.6, z+h), (L/2, y0-2.6, z+h), .035) for h in (.55, 1.1)]+[P.bar((x, y0-2.6, z), (x, y0-2.6, z+1.1), .035) for x in (-2.8, -1.4, 0, 1.4, 2.8)], Y); put('nl', [rb((.62, .20, .10), (0, y0-2.2, z-.24))], WA)
        if k % 3 == 0: put('np', [P.bar((x, y0-.22, -7.5), (x, y0-.22, 7.5), .15) for x in (-1.9, -1.45, -1.0)], (GR, OR)[k % 2]); put('nc', [rb((1.6, .30, .16), (-1.45, y0-.2, h)) for h in (-5.4, -2.2, 3.6, 6.4)], S)
        if k % 3 == 1: put('nb', [P.bar((x, y0-.12, -7.5), (x, y0-.12, 7.5), .055) for x in (.6, .78, .96, 1.14, 1.32)], BK); put('nt', [rb((.10, .07, 4.2), (2.3, y0-.05, -4.6))], TE)
        if k % 3 == 2 and lv == 0: put('nd', [rb((2.3, .24, 3.3), (0, y0-.05, -5.8))], S); put('ndi', [rb((1.8, .10, 2.9), (0, y0-.20, -5.9))], OR); put('ndl', [rb((1.0, .10, .10), (0, y0-.22, -3.9))], WA)
def light(q, W, t):
    if not ON or not G['bea'] or q['sets'][-1] != 'deep' and 'deep' not in q['sets']: return
    from mathutils import Vector
    pr = 'prison' in q['sets']; T = t+ord(q['id'][1])
    for s in G['t']: s.default_value = (0, 0, T*2.6)
    for o, i in G['bea']: a = T*2.4+i*1.7; o.rotation_euler = Vector((cos(a), sin(a), -.16)).to_track_quat('-Z', 'Y').to_euler(); o.hide_render = pr
    for o in G['up']: o.data.energy = 550 if pr else 5200
