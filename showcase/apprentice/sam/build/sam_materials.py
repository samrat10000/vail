# Sam's materials, self-contained (the node helper class is copied from materials.py so the bike's file can change freely).
# The outfit is nearly all black, so jacket, mask and trousers are told apart by weave, sheen and roughness, not by colour.
class N:
    def __init__(s, name):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree; s.b = s.t.nodes['Principled BSDF']; s.B = s.b.inputs; s.l = s.t.links.new
        s.co = s.n('TexCoord').outputs['Object']; MATS[name] = s.m
    def n(s, kind, **k):
        x = s.t.nodes.new('ShaderNode'+kind)
        for a, v in k.items(): setattr(x, a, v)
        return x
    def noise(s, scale, detail=6, rough=.6, vec=None, dist=0.):
        x = s.n('TexNoise'); x.inputs['Scale'].default_value = scale; x.inputs['Detail'].default_value = detail; x.inputs['Roughness'].default_value = rough
        if 'Distortion' in x.inputs: x.inputs['Distortion'].default_value = dist
        s.l(vec or s.co, x.inputs['Vector']); return x.outputs['Fac']
    def voronoi(s, scale, vec=None, feat='F1', out='Distance'):
        x = s.n('TexVoronoi', feature=feat); x.inputs['Scale'].default_value = scale; s.l(vec or s.co, x.inputs['Vector']); return x.outputs[out]
    def ramp(s, x, a, b, o0=0., o1=1.):
        r = s.n('MapRange', interpolation_type='SMOOTHSTEP'); s.l(x, r.inputs[0]); r.inputs[1].default_value, r.inputs[2].default_value, r.inputs[3].default_value, r.inputs[4].default_value = a, b, o0, o1; return r.outputs[0]
    def math(s, op, a, b=0.):
        x = s.n('Math', operation=op)
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)): x.inputs[i].default_value = v
            else: s.l(v, x.inputs[i])
        return x.outputs[0]
    def mix(s, f, a, b):
        x = s.n('Mix', data_type='RGBA')
        if isinstance(f, (int, float)): x.inputs[0].default_value = f
        else: s.l(f, x.inputs[0])
        for i, v in ((6, a), (7, b)):
            if isinstance(v, tuple): x.inputs[i].default_value = (*v, 1)
            else: s.l(v, x.inputs[i])
        return x.outputs[2]
    def bump(s, h, strength, dist, prev=None):
        x = s.n('Bump'); x.inputs['Strength'].default_value = strength; x.inputs['Distance'].default_value = dist; s.l(h, x.inputs['Height'])
        if prev: s.l(prev, x.inputs['Normal'])
        return x.outputs[0]
    def sep(s, vec=None):
        x = s.n('SeparateXYZ'); s.l(vec or s.co, x.inputs[0]); return x.outputs
    def scale_vec(s, sx, sy, sz, vec=None):
        x = s.n('Mapping'); x.inputs['Scale'].default_value = (sx, sy, sz); s.l(vec or s.co, x.inputs['Vector']); return x.outputs[0]
    def set(s, **k):
        for a, v in k.items(): s.B[a].default_value = v
    def edge(s, lo=.50, hi=.56):
        g = s.n('NewGeometry'); return s.ramp(g.outputs['Pointiness'], lo, hi)
    def dust(s, c, h=.30, amount=.55, col=(.16, .14, .12)):
        """light dust low down, broken up by noise"""
        z = s.sep(s.n('NewGeometry').outputs['Position'])[2]; f = s.math('MULTIPLY', s.ramp(z, h, .02), s.ramp(s.noise(14, 4, .6), .40, .70)); return s.mix(s.math('MULTIPLY', f, amount), c, col), f


def uvs(k):
    """UV as (u, v): hair runs u across a lock and v from root to tip; eyes use UV in character units around the eye"""
    s = k.n('SeparateXYZ'); k.l(k.n('UVMap').outputs[0], s.inputs[0]); return s.outputs[0], s.outputs[1]
def ao_crease(k, d, lo, hi):
    """1 deep in folds and under things that touch, 0 in the open"""
    n = k.n('AmbientOcclusion'); n.samples = 8; n.inputs['Distance'].default_value = d; return k.math('SUBTRACT', 1, k.ramp(n.outputs['AO'], lo, hi))

def cloth(name, col, lite, rough, twill=260, crumple=.18, sheen=.25, sheen_r=.5, fade=.5, speck=.35, fuzz=.0, scuff=0.):
    """woven cloth. col: the dye; lite: where it has faded (high points, edges, worn patches); twill: thread lines per unit;
    crumple: soft creases you see in the light; speck: light fibres caught in the weave"""
    k = N(name); B = k.B
    tw = k.n('TexWave', wave_type='BANDS', bands_direction='DIAGONAL'); tw.inputs['Scale'].default_value = twill; tw.inputs['Distortion'].default_value = 1.5; tw.inputs['Detail'].default_value = 1; k.l(k.co, tw.inputs['Vector'])
    big, mid = k.noise(1.4, 5, .55), k.noise(7, 6, .62); sp = k.noise(240, 2, .5)
    edge = k.edge(.515, .58); cr = ao_crease(k, .12, .55, 1.)
    f = k.math('ADD', k.math('MULTIPLY', k.ramp(big, .42, .72), fade*.7), k.math('MULTIPLY', edge, fade))     # fading on worn patches and edges
    c = k.mix(k.math('MINIMUM', f, 1.), col, lite)
    c = k.mix(k.math('MULTIPLY', k.ramp(sp, .66, .76), speck), c, tuple(min(1, x*1.9+.02) for x in lite))      # specks of lighter fibre
    c = k.mix(k.math('MULTIPLY', cr, .6), c, tuple(x*.45 for x in col))                                          # folds sit in their own shadow
    if scuff: c = k.mix(k.math('MULTIPLY', k.ramp(k.noise(16, 7, .72, None, .6), .66, .74), scuff), c, lite)                        # scuffed, washed-out patches
    k.l(c, B['Base Color']); k.l(k.ramp(mid, .3, .75, rough-.06, rough+.05), B['Roughness'])
    k.set(**{'Sheen Weight': sheen, 'Sheen Roughness': sheen_r, 'Specular IOR Level': .32})
    if fuzz: k.set(**{'Coat Weight': 0.})
    h = k.math('ADD', tw.outputs['Fac'], k.math('MULTIPLY', k.noise(90, 3, .6), .6))
    k.l(k.bump(h, .16, .0010, k.bump(k.noise(2.2, 5, .6), crumple, .02)), B['Normal']); return k.m

def knit(name, col, rough, ribs=0., sheen=.45):
    """jersey or rib knit: tiny V loops, soft sheen at grazing angles"""
    k = N(name); B = k.B; vo = k.voronoi(520, k.scale_vec(1, 1, .6)); n1 = k.noise(5, 5, .6)
    c = k.mix(k.ramp(n1, .3, .75), col, tuple(min(1, x*1.6+.006) for x in col))
    k.l(c, B['Base Color']); k.l(k.ramp(n1, .3, .7, rough-.05, rough+.05), B['Roughness'])
    k.set(**{'Sheen Weight': sheen, 'Sheen Roughness': .42, 'Specular IOR Level': .28})
    h = vo
    if ribs:
        w = k.n('TexWave', wave_type='BANDS', bands_direction='X'); w.inputs['Scale'].default_value = ribs; k.l(k.co, w.inputs['Vector']); h = k.math('ADD', vo, w.outputs['Fac'])
    k.l(k.bump(h, .20, .0008, k.bump(k.noise(3, 4, .6), .10, .01)), B['Normal']); return k.m

def skin_mat(name):
    k = N(name); n1, n2 = k.noise(6, 5, .6), k.noise(40, 4, .6); cr = ao_crease(k, .08, .5, 1.)
    c = k.mix(k.ramp(n1, .3, .7), (.50, .29, .19), (.57, .35, .24)); c = k.mix(k.math('MULTIPLY', k.ramp(n2, .55, .75), .3), c, (.52, .25, .17))
    c = k.mix(k.math('MULTIPLY', cr, .5), c, (.26, .12, .08))
    k.l(c, k.B['Base Color']); k.l(k.ramp(n2, .3, .7, .44, .56), k.B['Roughness'])
    k.set(**{'Subsurface Weight': .3, 'Subsurface Radius': (.10, .045, .03), 'Subsurface Scale': .04, 'Specular IOR Level': .42})
    k.l(k.bump(k.voronoi(900), .06, .0003, k.bump(n2, .05, .002)), k.B['Normal']); return k.m

def hair_mat(name, root=(.0045, .0030, .0024), tip=(.034, .021, .014)):
    """fibres run root to tip along each lock (UV v), the root sits in shade, a few lighter strands"""
    k = N(name); B = k.B; u, v = uvs(k)
    fib = k.n('Mapping'); fib.inputs['Scale'].default_value = (60, 1.2, 1); k.l(k.n('UVMap').outputs[0], fib.inputs[0]); fb = k.noise(1, 4, .6, fib.outputs[0])
    wide = k.n('Mapping'); wide.inputs['Scale'].default_value = (9, .6, 1); k.l(k.n('UVMap').outputs[0], wide.inputs[0]); wd = k.noise(1, 3, .5, wide.outputs[0])
    c = k.mix(k.ramp(v, .0, .75), root, tip); c = k.mix(k.math('MULTIPLY', k.ramp(fb, .35, .70), .55), c, tuple(x*.45 for x in root))
    c = k.mix(k.math('MULTIPLY', k.ramp(wd, .62, .78), .45), c, (.055, .036, .025))
    k.l(c, B['Base Color']); k.l(k.ramp(wd, .3, .7, .38, .50), B['Roughness'])
    k.set(**{'Specular IOR Level': .30, 'Anisotropic': .7, 'Coat Weight': 0., 'Sheen Weight': 0.})
    k.l(k.bump(fb, .35, .004), B['Normal']); return k.m

def eye_mat(name):
    """a printed eye like the avatar's: UV is (x, z) in character units from the iris centre.
    near-black brown iris with a darker rim and fine streaks, the pupil, white only at the corners, shadow under the upper lid, one catchlight"""
    k = N(name); B = k.B; u, v = uvs(k)
    vm = k.n('CombineXYZ'); k.l(u, vm.inputs[0]); k.l(v, vm.inputs[1]); ln = k.n('VectorMath', operation='LENGTH'); k.l(vm.outputs[0], ln.inputs[0]); d = ln.outputs['Value']
    ang = k.n('Math', operation='ARCTAN2'); k.l(v, ang.inputs[0]); k.l(u, ang.inputs[1])
    cx = k.n('CombineXYZ'); k.l(k.math('MULTIPLY', ang.outputs[0], 7), cx.inputs[0]); k.l(k.math('MULTIPLY', d, 30), cx.inputs[1]); st = k.noise(3, 3, .5, cx.outputs[0])
    iris = k.mix(k.ramp(d, .018, .088), (.008, .0045, .003), (.050, .026, .014))                                   # warm brown toward the rim
    iris = k.mix(k.math('MULTIPLY', k.ramp(st, .4, .7), .5), iris, (.012, .007, .005))
    iris = k.mix(k.ramp(d, .080, .094), iris, (.004, .003, .0025))                                                  # dark limbal ring
    pupil = k.ramp(d, .040, .034)
    c = k.mix(pupil, iris, (.002, .0018, .0016))
    white = k.mix(k.ramp(d, .10, .16), (.58, .54, .50), (.74, .71, .67))
    c = k.mix(k.ramp(d, .094, .100), c, white)
    lid = k.ramp(v, .010, .075)                                                                                       # the upper lid casts a soft shadow over the top
    c = k.mix(k.math('MULTIPLY', lid, .75), c, (.004, .003, .003))
    cl = k.n('CombineXYZ'); k.l(k.math('ADD', u, .030), cl.inputs[0]); k.l(k.math('SUBTRACT', v, .030), cl.inputs[1]); l2 = k.n('VectorMath', operation='LENGTH'); k.l(cl.outputs[0], l2.inputs[0])
    spot = k.ramp(l2.outputs['Value'], .016, .010)
    c = k.mix(spot, c, (.85, .84, .82))
    k.l(c, B['Base Color']); k.l(k.math('SUBTRACT', .30, k.math('MULTIPLY', spot, .2)), B['Roughness']); k.set(**{'Specular IOR Level': .55, 'Coat Weight': .6, 'Coat Roughness': .12})
    k.l(spot, B['Emission Color']); B['Emission Strength'].default_value = .6; return k.m

def print_mat(name, col, rough=.55, crack=.6):
    """thick screen print: cracked where the cloth flexed, a little lower where it cracked"""
    k = N(name); B = k.B; vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = 34; ns = k.n('VectorMath', operation='ADD'); k.l(k.co, ns.inputs[0]); nn = k.n('TexNoise'); nn.inputs['Scale'].default_value = 6; k.l(k.co, nn.inputs['Vector']); k.l(nn.outputs['Color'], ns.inputs[1]); k.l(ns.outputs[0], vo.inputs['Vector'])
    cr = k.math('MULTIPLY', k.ramp(vo.outputs['Distance'], .035, .0), crack); n1 = k.noise(4, 5, .6)
    c = k.mix(k.ramp(n1, .3, .75), tuple(x*.86 for x in col), col); c = k.mix(cr, c, (.045, .044, .046))
    k.l(c, B['Base Color']); k.l(k.math('ADD', k.ramp(n1, .3, .7, rough-.05, rough+.05), k.math('MULTIPLY', cr, .3)), B['Roughness']); k.set(**{'Specular IOR Level': .38})
    k.l(k.bump(k.math('SUBTRACT', 1, cr), .35, .002, k.bump(k.noise(220, 3, .6), .08, .0004)), B['Normal']); return k.m

def metal(name, col, rough, worn=0.):
    k = N(name); n1, n2 = k.noise(500, 3, .6), k.noise(18, 4, .6)
    c = k.mix(k.ramp(n2, .3, .7), tuple(x*.82 for x in col), col)
    if worn: c = k.mix(k.math('MULTIPLY', ao_crease(k, .03, .5, 1.), worn), c, tuple(x*.25 for x in col))       # tarnish in the gaps between links
    k.l(c, k.B['Base Color']); k.set(Metallic=1.); k.l(k.ramp(n1, .3, .7, rough-.05, rough+.07), k.B['Roughness']); k.l(k.bump(n1, .05, .0002), k.B['Normal']); return k.m

def leather(name, col, rough, grain=600):
    k = N(name); vo = k.voronoi(grain); n1 = k.noise(8, 5, .6); cr = ao_crease(k, .05, .5, 1.)
    c = k.mix(k.ramp(n1, .3, .7), col, tuple(min(1, x*1.12+.01) for x in col)); c = k.mix(k.math('MULTIPLY', cr, .5), c, tuple(x*.5 for x in col)); c, f = k.dust(c, .25, .35, (.30, .28, .25))
    k.l(c, k.B['Base Color']); k.l(k.ramp(n1, .3, .7, rough-.06, rough+.06), k.B['Roughness']); k.set(**{'Specular IOR Level': .45})
    k.l(k.bump(vo, .12, .0004, k.bump(k.noise(3, 4, .6), .08, .01)), k.B['Normal']); return k.m

def rubber_mat(name, col, rough):
    k = N(name); n1 = k.noise(40, 4, .6); c = k.mix(k.ramp(n1, .3, .7), tuple(x*.92 for x in col), col); c, f = k.dust(c, .06, .6, (.22, .20, .17))
    k.l(c, k.B['Base Color']); k.l(k.ramp(n1, .3, .7, rough-.05, rough+.05), k.B['Roughness']); k.set(**{'Specular IOR Level': .35})
    k.l(k.bump(k.noise(400, 2, .5), .08, .0003), k.B['Normal']); return k.m

def plain(name, col, rough, spec=.4):
    k = N(name); n1 = k.noise(30, 3, .5); k.l(k.mix(k.ramp(n1, .3, .7), tuple(x*.9 for x in col), col), k.B['Base Color']); k.l(k.ramp(n1, .3, .7, rough-.04, rough+.04), k.B['Roughness']); k.set(**{'Specular IOR Level': spec}); return k.m

def glow_mat(name, col, e):
    k = N(name); k.l(k.mix(k.ramp(k.noise(60, 3, .5), .3, .7), col, tuple(min(1, x*1.3+.1) for x in col)), k.B['Base Color']); k.set(**{'Emission Color': col+(1,), 'Emission Strength': e, 'Roughness': .3}); return k.m

S_ = dict(
    jacket=cloth('Jacket washed twill', (.016, .016, .018), (.050, .049, .052), .74, twill=230, crumple=.22, sheen=.07, fade=.40, speck=.35, scuff=.55),
    seam=cloth('Jacket seam', (.012, .012, .013), (.045, .044, .047), .70, twill=230, crumple=.1, sheen=.25, fade=.6, speck=.2),
    rib=knit('Rib knit', (.012, .012, .013), .86, ribs=0., sheen=.5),
    mask=knit('Mask jersey', (.0075, .0075, .0082), .70, sheen=.07),
    maskseam=plain('Mask seam tape', (.06, .06, .062), .32, .55),
    trousers=cloth('Trouser heavy cotton', (.013, .013, .014), (.040, .039, .041), .86, twill=320, crumple=.26, sheen=.30, fade=.35, speck=.45),
    shirt=cloth('Shirt cotton', (.62, .61, .58), (.74, .73, .70), .84, twill=600, crumple=.14, sheen=.30, fade=.3, speck=0.),
    print=print_mat('Graffiti print', (.70, .69, .66)),
    printb=print_mat('Shirt print black', (.012, .012, .012), .5, .4),
    skin=skin_mat('Skin'),
    eye=eye_mat('Eye print'),
    lash=plain('Lash line', (.004, .0035, .0035), .40, .5),
    brow=hair_mat('Brow'),
    hair=hair_mat('Hair'),
    scalp=plain('Scalp', (.006, .004, .0035), .85, .2),
    chain=metal('Chain silver', (.80, .80, .82), .16, .6),
    pendant=metal('Pendant silver', (.80, .80, .82), .48, .5),
    bead=metal('Bead hematite', (.045, .045, .050), .22),
    canvas=cloth('Shoe canvas', (.013, .013, .014), (.05, .05, .052), .78, twill=400, crumple=.05, sheen=.2, fade=.4),
    toe=leather('Shoe leather', (.50, .50, .48), .48),
    sole=rubber_mat('Shoe sole', (.66, .65, .61), .66),
    stripe=leather('Shoe stripe', (.66, .66, .64), .5),
    jeans=cloth('Jeans washed black', (.012, .012, .014), (.085, .085, .092), .84, twill=300, crumple=.30, sheen=.22, fade=.85, speck=.55, scuff=.95),
    dragon=metal('Dragon blackened gold', (.16, .10, .035), .30, .9),
    dragonedge=metal('Dragon gold', (.95, .66, .26), .22, .4),
    dragonglow=glow_mat('Dragon glow', (1., .32, .06), 6.),
    zip=metal('Zip teeth', (.06, .06, .064), .30),
    lace=knit('Lace', (.02, .02, .021), .8, sheen=.2),
    loop=metal('Grommet', (.10, .10, .105), .3),
)
for _k in ('dragon', 'dragonedge', 'dragonglow'): S_[_k].use_fake_user = True          # the rings are made later by sam_fit.py
