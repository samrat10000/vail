# Film-quality layer. rough.py uses it when CINE=1: same staging and cameras, film cast, real materials, Cycles.
import bpy, os, sys
from math import radians, pi
from mathutils import Vector
import people
from people import nodes, ramp, mixc, mth
MM = {}
def real(n, c, rough=.7, metal=0., s=1., cracks=0., streak=0., rust=0., pores=.5, wet=0., bump=.02, wear=.4, wearc=None, spots=0., var=.35, mott=1., seams=0, space='Object'):
    """worn hard surface. s: size of the pattern (1 = metre-sized stains). Three sizes of colour, stains that run down, cracks, rubbed edges, puddles"""
    if n in MM: return MM[n]
    M, t, b, N, l = nodes('real_'+n); MM[n] = M; g = N('NewGeometry').outputs['Position'] if space == 'World' else N('TexCoord').outputs['Object']
    def nz(sc, d=6., r=.6, st=None):
        v = g
        if st: m = N('Mapping'); m.inputs['Scale'].default_value = st; l(g, m.inputs[0]); v = m.outputs[0]
        q = N('TexNoise', i_Scale=sc*s, i_Detail=d, i_Roughness=r); l(v, q.inputs['Vector']); return q.outputs['Fac']
    A, B, C = nz(.55), nz(3.1, 8.), nz(26., 5., .7); lo = tuple(x*(1-var) for x in c); hi = tuple(min(1, x*(1+var)+.004) for x in c); q = ramp(N, l, A, (.3, lo), (.5, c), (.7, hi)); q = mixc(N, l, .42*mott, q, ramp(N, l, B, (.3, (.6,)*3), (.7, (1.2,)*3)), 'MULTIPLY'); q = mixc(N, l, .3*mott, q, ramp(N, l, C, (.35, (.6,)*3), (.65, (1.2,)*3)), 'MULTIPLY'); H = mth(N, l, 'ADD', mth(N, l, 'MULTIPLY', B, .9), mth(N, l, 'MULTIPLY', C, pores)); R = ramp(N, l, B, (.3, (max(.04, rough-.18*min(1, mott+.1)),)*3), (.7, (min(1, rough+.12*min(1, mott+.1)),)*3))
    if streak: k = mth(N, l, 'MULTIPLY', ramp(N, l, nz(1.6, 5., .6, (1, 1, .06)), (.5, (0,)*3), (.68, (streak,)*3)), ramp(N, l, A, (.35, (.3,)*3), (.6, (1,)*3))); q = mixc(N, l, k, q, tuple(x*.3 for x in c)); R = mixc(N, l, k, R, (rough*.6,)*3)
    if rust: k = ramp(N, l, nz(2.3, 9., .7), (.62-.2*rust, (0,)*3), (.70-.2*rust, (1,)*3)); q = mixc(N, l, k, q, ramp(N, l, C, (.3, (.07, .022, .008)), (.55, (.21, .07, .02)), (.75, (.34, .14, .05)))); R = mixc(N, l, k, R, (.88,)*3); H = mth(N, l, 'ADD', H, mth(N, l, 'MULTIPLY', k, .5))
    if cracks: v = N('TexVoronoi', feature='DISTANCE_TO_EDGE', i_Scale=.42*s); w = N('TexNoise', i_Scale=1.3*s, i_Detail=6.); l(g, w.inputs['Vector']); m = N('VectorMath', operation='MULTIPLY_ADD'); l(w.outputs['Color'], m.inputs[0]); m.inputs[1].default_value = (1.1/s,)*3; l(g, m.inputs[2]); l(m.outputs[0], v.inputs['Vector']); k = mth(N, l, 'MULTIPLY', ramp(N, l, v.outputs['Distance'], (.0, (1,)*3), (.007, (0,)*3)), ramp(N, l, A, (.52, (0,)*3), (.62, (cracks,)*3))); q = mixc(N, l, k, q, tuple(x*.12 for x in c)); H = mth(N, l, 'SUBTRACT', H, mth(N, l, 'MULTIPLY', k, 1.6))
    if wear: e = N('NewGeometry').outputs['Pointiness']; k = mth(N, l, 'MULTIPLY', ramp(N, l, e, (.515, (0,)*3), (.57, (1,)*3)), ramp(N, l, B, (.4, (0,)*3), (.6, (wear,)*3))); q = mixc(N, l, k, q, wearc or tuple(min(1, x*2.2+.04) for x in c))
    ao = N('AmbientOcclusion', samples=3, i_Distance=.5/s); q = mixc(N, l, ramp(N, l, ao.outputs['AO'], (.35, (.75,)*3), (.95, (0,)*3)), q, tuple(x*.25 for x in c))
    if wet: k = ramp(N, l, nz(.33, 4., .5), (.52-.2*wet, (0,)*3), (.60-.2*wet, (1,)*3)); q = mixc(N, l, k, q, mixc(N, l, 1., q, (.42, .45, .48), 'MULTIPLY')); R = mixc(N, l, k, R, ramp(N, l, B, (.3, (.10,)*3), (.7, (.22,)*3))); H = mth(N, l, 'MULTIPLY', H, ramp(N, l, k, (0, (1,)*3), (1, (.0,)*3)))
    if seams:
        x = N('SeparateXYZ'); l(g, x.inputs[0]); cc = N('CombineXYZ'); l(x.outputs[0], cc.inputs[0]); l(x.outputs[2], cc.inputs[1]); br = N('TexBrick', offset=0.); br.inputs['Scale'].default_value = 1; br.inputs['Brick Width'].default_value = 2.86; br.inputs['Row Height'].default_value = 2.5; br.inputs['Mortar Size'].default_value = .012; br.inputs['Mortar Smooth'].default_value = .2; l(cc.outputs[0], br.inputs['Vector']); f = br.outputs['Fac']; q = mixc(N, l, mth(N, l, 'MULTIPLY', f, .75), q, tuple(v*.2 for v in c)); H = mth(N, l, 'SUBTRACT', H, mth(N, l, 'MULTIPLY', f, 1.4))
        fr = lambda o, sz: mth(N, l, 'ABSOLUTE', mth(N, l, 'SUBTRACT', mth(N, l, 'FRACT', mth(N, l, 'ADD', mth(N, l, 'DIVIDE', o, sz), 100.25)), .5)); ho = N('CombineXYZ'); l(mth(N, l, 'MULTIPLY', fr(x.outputs[0], 1.43), 1.43), ho.inputs[0]); l(mth(N, l, 'MULTIPLY', fr(x.outputs[2], 1.25), 1.25), ho.inputs[1]); le = N('VectorMath', operation='LENGTH'); l(ho.outputs[0], le.inputs[0]); k = ramp(N, l, le.outputs['Value'], (.03, (1,)*3), (.036, (0,)*3)); q = mixc(N, l, k, q, tuple(v*.12 for v in c)); H = mth(N, l, 'SUBTRACT', H, mth(N, l, 'MULTIPLY', k, 2.))
    l(q, b.inputs['Base Color']); l(R, b.inputs['Roughness']); b.inputs['Metallic'].default_value = metal
    if rust and metal: l(mth(N, l, 'MULTIPLY', ramp(N, l, nz(2.3, 9., .7), (.62-.2*rust, (1,)*3), (.70-.2*rust, (0,)*3)), metal), b.inputs['Metallic'])
    bp = N('Bump', i_Strength=.8, i_Distance=bump/s); l(H, bp.inputs['Height']); l(bp.outputs[0], b.inputs['Normal']); return M
def wood(n, c, plank=.14, rough=.42):
    if n in MM: return MM[n]
    M, t, b, N, l = nodes('real_'+n); MM[n] = M; g = N('TexCoord').outputs['Object']; br = N('TexBrick', offset=.37); br.inputs['Scale'].default_value = 1; br.inputs['Brick Width'].default_value = 1.3; br.inputs['Row Height'].default_value = plank; br.inputs['Mortar Size'].default_value = .0025; br.inputs['Color1'].default_value = (.75, .75, .75, 1); br.inputs['Color2'].default_value = (1.2, 1.2, 1.2, 1); br.inputs['Mortar'].default_value = (.08, .08, .08, 1); l(g, br.inputs['Vector']); m = N('Mapping'); m.inputs['Scale'].default_value = (1.4, 22, 22); l(g, m.inputs[0]); a = N('TexNoise', i_Scale=1.6, i_Detail=8., i_Roughness=.65, i_Distortion=.8); l(m.outputs[0], a.inputs['Vector']); d = N('TexNoise', i_Scale=2.2, i_Detail=6.); l(g, d.inputs['Vector']); q = ramp(N, l, a.outputs['Fac'], (.3, tuple(x*.45 for x in c)), (.55, c), (.75, tuple(min(1, x*1.5) for x in c))); q = mixc(N, l, 1. if plank < 1 else 0., q, br.outputs['Color'], 'MULTIPLY'); q = mixc(N, l, .5, q, ramp(N, l, d.outputs['Fac'], (.3, (.65,)*3), (.7, (1.1,)*3)), 'MULTIPLY'); l(q, b.inputs['Base Color']); l(ramp(N, l, d.outputs['Fac'], (.35, (rough-.14,)*3), (.65, (rough+.16,)*3)), b.inputs['Roughness']); bp = N('Bump', i_Strength=.5, i_Distance=.004); l(mth(N, l, 'ADD', a.outputs['Fac'], mth(N, l, 'MULTIPLY', br.outputs['Fac'], -3. if plank < 1 else 0.)), bp.inputs['Height']); l(bp.outputs[0], b.inputs['Normal']); return M
def glassy(n, c, rough=.03, trans=1., ior=1.33):
    if n in MM: return MM[n]
    M, t, b, N, l = nodes('real_'+n); MM[n] = M; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Transmission Weight'].default_value = trans; b.inputs['IOR'].default_value = ior; return M
LOOK = {
 'concrete': lambda c: real('concrete', (.20, .198, .19), .8, s=.55, cracks=.6, streak=.6, var=.22, seams=1, bump=.03), 'wet': lambda c: real('wet', (.095, .098, .1), .6, s=.9, cracks=.7, wet=.75, bump=.02), 'lime': lambda c: real('lime', (.36, .335, .29), .92, s=.028, cracks=1., streak=.9, bump=.05, pores=.8), 'darkrock': lambda c: real('darkrock', (.17, .168, .165), .85, s=1.2, cracks=.6, bump=.04),
 'rust': lambda c: real('rust', (.13, .055, .028), .78, .55, s=1.3, rust=.7, bump=.02, wearc=(.42, .3, .22)), 'iron': lambda c: real('iron', (.09, .078, .07), .55, .85, s=3., rust=.25, bump=.006, wearc=(.4, .37, .34)), 'steel': lambda c: real('steel', (.46, .46, .46), .34, .95, s=6., rust=0., bump=.0015, wear=.2, var=.05, mott=.18), 'linkm': lambda c: real('linkm', (.12, .098, .085), .42, .9, s=22., rust=.22, bump=.02, wear=.9, wearc=(.62, .56, .5)), 'ironband': lambda c: real('ironband', (.12, .115, .11), .42, .9, s=34., rust=.12, bump=.008, wear=.8, wearc=(.5, .48, .45)),
 'rail': lambda c: real('rail', (.62, .36, .015), .5, s=3., rust=.32, bump=.006), 'orangep': lambda c: real('orangep', (.6, .15, .012), .48, s=2.5, rust=.28, bump=.006), 'pipe': lambda c: real('pipe', (.02, .10, .2), .45, s=1.2, rust=.3, streak=.6, bump=.01), 'plaster': lambda c: real('plaster', (.36, .325, .275), .88, s=1.4, cracks=.25, streak=.2, pores=.35, bump=.004, var=.06, mott=.22, space='World'), 'cab': lambda c: real('cab', (.21, .235, .225), .5, s=2.2, bump=.0015, var=.05, wear=.5, mott=.2), 'doorm': lambda c: real('doorm', (.05, .085, .10), .42, s=2., streak=.2, bump=.002, var=.08, wear=.5, mott=.3), 'mount': lambda c: real('mount', (.075, .085, .10), .9, s=.009, cracks=.4, bump=.12), 'bronze': lambda c: real('bronze', (.2, .11, .045), .45, .9, s=.02, streak=.5, bump=.08, wearc=(.55, .36, .16)),
 'oak': lambda c: wood('oak', (.2, .1, .048), .14, .4), 'top': lambda c: wood('top', (.16, .088, .045), 9, .38), 'wood': lambda c: wood('wood', (.3, .17, .08), 9, .5), 'drop': lambda c: glassy('drop', (.86, .95, 1)), 'onedrop': lambda c: glassy('onedrop', (.86, .95, 1)), 'water': lambda c: glassy('water', (.55, .85, .92)), 'glass': lambda c: glassy('glass', (.9, .96, .97), .02, 1., 1.45),
 'orange': lambda c: people.surface('ropeO', (.66, .16, .012), .85, 170, .6, .35, (.8, .4, .2), .3, .5, 0, 0, 200., .01), 'pack': lambda c: people.surface('packm', (.075, .07, .04), .9, 90, .5, .5, (.2, .18, .12), .4, .2), 'tyre': lambda c: real('tyre', (.02, .02, .02), .85, s=4., bump=.01), 'cream': lambda c: real('cream', (.62, .57, .46), .3, s=.9, streak=.4, bump=.0015, var=.06, mott=.25), 'teal': lambda c: real('teal', (.012, .15, .155), .3, s=.9, streak=.35, bump=.0015, var=.1, mott=.3), 'vanm': lambda c: real('vanm', (.5, .53, .54), .32, s=1., streak=.4, bump=.0015, var=.06, mott=.25)}
def water(n):
    if n in MM: return MM[n]
    M, t, b, N, l = nodes('real_'+n); MM[n] = M; b.inputs['Base Color'].default_value = (.006, .045, .055, 1); b.inputs['Roughness'].default_value = .04; b.inputs['Transmission Weight'].default_value = .35; b.inputs['IOR'].default_value = 1.33; g = N('TexCoord').outputs['Object']; a = N('TexNoise', i_Scale=1.1, i_Detail=5., i_Distortion=.6); l(g, a.inputs['Vector']); bp = N('Bump', i_Strength=.35, i_Distance=.05); l(a.outputs['Fac'], bp.inputs['Height']); l(bp.outputs[0], b.inputs['Normal']); return M
LOOK['pool'] = lambda c: water('pool')
class CChar:
    """film character behind the same handles as world.Char"""
    def __init__(s, n):
        import world; P = s.P = getattr(people, n.lower())(); s.n = n; s.k = P.k; s.root = P.root; s.sp = P.sp; world.COLS['C_'+n] = P.col; people.COL[0] = P.col; k = 1/.31
        def px(nm, par, z=0): e = people.link(bpy.data.objects.new(n+'px'+nm, None), par, (0, 0, z)); e.scale = (k,)*3; return e
        s.tor = px('t', P.tor); s.head = px('h', P.head); s.hip = P.hip; s.J = {'h': s.head}
        for d in 'lr': s.J['a'+d] = px('a'+d, P.J['a'+d]); s.J['e'+d] = px('e'+d, P.low['a'+d], -.65); s.J['l'+d] = px('l'+d, P.J['l'+d]); s.J['k'+d] = px('k'+d, P.low['l'+d], -1.)
    def pose(s, p, t, talk=0., walk=None):
        p = dict(p, face=mood(SHOT[0], s.n, t-SHOT[1]))
        s.P.pose(p, t, talk, walk)
def rock(n, s, loc, m, seed=0, par=None, rot=(0, 0, 0), j=.09):
    """eroded stone: soft broken block, layers, chips, then small relief in the material"""
    import bmesh, world; from mathutils import noise; big = max(s); lv = 5 if big > 100 else 4 if big > 1.5 else 3 if big > .5 else 2; bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=2**lv-1, use_grid_fill=True); o = Vector((seed*7.3, seed*1.7, seed*3.1)); S = Vector(s)/big
    import random; r = random.Random(seed*17+3); pl = []
    for i in range(16 if big > 100 else 12): d = Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized(); reach = abs(d.x)*.5+abs(d.y)*.5+abs(d.z)*.5; pl.append((d, reach*r.uniform(.70, .93)))
    for v in bm.verts:
        p = v.co.copy()
        for d, k in pl:
            e = p.dot(d)-k
            if e > 0: p = p-d*e*.96
        w = Vector((p.x*S.x, p.y*S.y, p.z*S.z)); n3 = noise.fractal(w*9+o, .8, 2.1, 5); st = noise.noise(Vector((w.x*.7, w.y*.7, w.z*21))+o); ch = min(0, noise.noise(w*6.5+o*2)+.3); v.co = p+p.normalized()*(n3*.016+st*.007+ch*.075)
    bmesh.ops.scale(bm, vec=s, verts=bm.verts); me = world.mesh(n, bm, m, True); me.data.set_sharp_from_angle(angle=radians(28)); return world.add(me, loc, rot, par)
AIR = dict(prison=(300, 7000, (.02, .055, .09), .72), stadium=(20, 300, (.075, .040, .12), .75) if __import__('os').environ.get('OPEN') == '1' else (25, 700, (.03, .045, .08), .75), kitchen=(12, 300, (.045, .06, .10), .8), entrance=(18, 260, (.055, .055, .080), .75) if __import__('os').environ.get('RB') == '1' else (18, 260, (.27, .31, .36), .85), van=(8, 200, (.2, .24, .3), .7), deep=(16, 130, (.12, .15, .175), .5), lift=(8, 60, (.12, .15, .175), .4))
def haze(sc, sets, clear=False):
    """air between the camera and far things, from the depth pass. Gives size without any smoke"""
    near, far, col, k = AIR['prison' if 'prison' in sets else sets[-1]]; on = True
    w = sc.world.mist_settings; w.start, w.depth, w.falloff = near, far, 'LINEAR'; bpy.context.view_layer.use_pass_mist = True; sc.use_nodes = True; t = sc.node_tree; t.nodes.clear(); L = t.links.new; r = t.nodes.new('CompositorNodeRLayers'); o = t.nodes.new('CompositorNodeComposite'); img = r.outputs['Image']
    if on and not clear: g = t.nodes.new('CompositorNodeMath'); g.operation = 'MULTIPLY'; g.inputs[1].default_value = k; L(r.outputs['Mist'], g.inputs[0]); m = t.nodes.new('CompositorNodeMixRGB'); L(g.outputs[0], m.inputs[0]); L(img, m.inputs[1]); m.inputs[2].default_value = (*col, 1); img = m.outputs[0]
    b = t.nodes.new('CompositorNodeGlare'); b.glare_type = 'BLOOM' if 'BLOOM' in [e.identifier for e in b.bl_rna.properties['glare_type'].enum_items] else 'FOG_GLOW'; b.quality = 'HIGH'
    if 'Threshold' in b.inputs: b.inputs['Threshold'].default_value = 1.4; b.inputs['Strength'].default_value = .16; b.inputs['Size'].default_value = .55
    else: b.threshold = 1.4; b.mix = -.8; b.size = 7
    L(img, b.inputs[0]); L(b.outputs[0], o.inputs[0])
SHOT = [None, 0.]
# who feels what, when: 'mood' or 'mood>seconds:mood'
ACT = {k: dict(x.split('=') for x in v.split()) for k, v in {
 '1A': 'Teen=firm>4:laugh', '1B': 'Judge=shock', '3C': 'Bram=firm Kit=smile', '3E': 'Kit=shock', '1C': 'Teen=firm>4:shock', '1D': 'Judge=firm', '1G': 'Judge=firm', '3A': 'Tess=firm Bram=calm Ines=calm Yuna=worry Kit=smile', '3B': 'Kit=shock>6:smile Ines=smile Bram=smile Yuna=calm Tess=firm', '3D': 'Kit=smile>6:worry', '3F': 'Tess=firm Kit=worry Ines=worry Bram=worry Yuna=worry',
 '3G': 'Tess=firm Bram=firm Kit=smile', '4A': 'Tess=firm Kit=smile Yuna=worry', '4B': 'Kit=smile>7:laugh>9:smile Bram=smile Tess=firm Ines=smile', '4C': 'Kit=firm>5:laugh Bram=smile Ines=smile', '4D': 'Tess=firm Kit=shock Bram=worry Ines=worry Yuna=shock', '4E': 'Kit=smile>7:worry>12:shock', '4F': 'Kit=worry', '5A': 'Bram=firm Ines=worry Tess=firm Kit=shock Yuna=worry', '5B': 'Bram=shock Ines=shock Kit=shock', '5C': 'Ines=shock',
 '5D': 'Tess=shock Ines=shock Bram=shock Kit=shock Yuna=shock', '5E': 'Bram=shock', '5F': 'Tess=firm Yuna=worry Bram=shock', '6A': 'Kit=shock', '6D': 'Kit=cry>1:worry', '6F': 'Bram=worry Tess=firm Yuna=worry', '6G': 'Bram=firm Kit=shock>6:worry', '6H': 'Kit=worry>5:smile', '6J': 'Kit=smile Bram=smile', '7A': 'Tess=shock Bram=shock Ines=shock Yuna=shock Kit=shock', '7D': 'Kit=shock', '7E': 'Kit=shock Bram=worry',
 '8B': 'Yuna=shock Kit=shock Bram=shock Ines=shock', '8E': 'Kit=worry Yuna=worry Bram=worry Ines=shock Tess=firm', '8F': 'Kit=worry>8:cry', '9B': 'Yuna=worry>8:cry Tess=worry', '9C': 'Kit=cry Yuna=cry Tess=worry Bram=worry Ines=cry', '9E': 'Kit=shock Yuna=shock Tess=shock Bram=shock Ines=shock', '2C': 'Mira=smile', '2D': 'Mira=firm', '2E': 'Mira=smile', '2G': 'Mira=firm>9:worry', '2H': 'Mira=worry>8:smile', '2I': 'Mira=smile', '7B': '', '9I': 'Kit=shock Yuna=shock Tess=shock Bram=shock Ines=shock', '9L': 'Kit=shock', '9M': 'Kit=shock>3:cry>5:smile', '11B': 'Kit=shock Tess=shock Bram=shock Yuna=shock Ines=shock', '11C': 'Tess=shock Bram=shock', '11E': 'Yuna=shock Tess=worry>4:cry Bram=shock Ines=shock', '11F': 'Tess=shock Bram=shock', '11G': 'Kit=shock', '11T': 'Kit=cry>1.2:worry', '11N': 'Kit=laugh Bram=shock Tess=firm Yuna=worry', '11P': 'Kit=smile Tess=shock Bram=worry Yuna=worry Ines=worry', '11Q': 'Kit=shock Tess=shock', '10A': 'Mira=worry', '10B': 'Mira=worry>4:shock', '10F': 'Mira=cry', '10G': 'Mira=worry>1.5:shock', '10D': 'Mira=cry>3.8:shock', '10I': 'Mira=shock', '9G': 'Kit=shock>8:worry Tess=shock Yuna=shock'}.items()}
def mood(q, n, t):
    m = ACT.get(q, {}).get(n, 'calm').split('>'); r = m[0]; w = None
    for x in m[1:]:
        a, b = x.split(':'); a = float(a); u = min(1, max(0, (t-a)/.35))
        if u > 0: A = people.MOOD[r] if isinstance(r, str) else r; u = u*u*(3-2*u); r = tuple(i+(j-i)*u for i, j in zip(A, people.MOOD[b]))
    return r
def patch(world):
    old, oldbox = world.mat, world.box; world.old = old
    def mat(n, c=(.5, .5, .5), r=.7, m=0., e=0., nz=0.):
        if n in world.MATS: return world.MATS[n]
        if n in LOOK: world.MATS[n] = LOOK[n](c); return world.MATS[n]
        return old(n, c, r, m, e, nz)
    def box(n, s, loc, m, bev=0., rot=(0, 0, 0), par=None): return oldbox(n, s, loc, m, max(bev, min(.012*max(1, max(s)/6), min(s)*.18)), rot, par)
    oc = world.cyl
    def cyl(*a, **k): o = oc(*a, **k); o.data.set_sharp_from_angle(angle=radians(38)); return o
    world.cyl = cyl; world.mat, world.box, world.rock = mat, box, rock; world.Char = CChar
def engine(sc, w, h, spp):
    sc.render.engine = 'CYCLES'; P = bpy.context.preferences.addons['cycles'].preferences; P.compute_device_type = 'OPTIX'; P.get_devices()
    for d in P.devices: d.use = d.type == 'OPTIX'
    c = sc.cycles; c.device = 'GPU'; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.use_denoising = True; c.denoiser = 'OPTIX'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.max_bounces = 6; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.transmission_bounces = 5; c.sample_clamp_indirect = 2.5; c.sample_clamp_direct = 12; c.blur_glossy = .6; c.caustics_reflective = c.caustics_refractive = False; c.use_light_tree = True; c.texture_limit_render = '2048'
    sc.render.resolution_x, sc.render.resolution_y = w, h; sc.render.resolution_percentage = 100
