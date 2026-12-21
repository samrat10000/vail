# Materials, built as node trees. Each one has its own reason to be rough: orange peel on paint, grain moulded into plastic,
# weave on the seat, casting skin on the engine, brushing on the silencer, heat on the header. Dust only low down; wear only on edges feet touch.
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

def paint(name, col=(.014, .014, .015), rough=.60, camo=None):
    k = N(name); pe = k.noise(420, 3, .5); big = k.noise(3, 4, .5)
    c = col
    if camo is not None:                                                              # printed camouflage, sampled in the panel's side projection
        xyz = k.sep(); u = k.math('MULTIPLY', xyz[1], camo[1])
        # the pattern runs up the side and on over the top, so the top is not stretched; the flat top itself is seen from above, so its two halves are not mirrored
        gn = k.n('NewGeometry'); sn = k.n('SeparateXYZ'); k.l(gn.outputs['Normal'], sn.inputs[0])
        up = k.math('MINIMUM', k.math('MAXIMUM', k.math('MULTIPLY', k.math('SUBTRACT', sn.outputs[2], .55), 3.), 0.), 1.)     # only where the surface faces up
        over = k.math('MULTIPLY', k.math('MULTIPLY', k.math('MAXIMUM', k.math('SUBTRACT', .235, k.math('ABSOLUTE', xyz[0])), 0.), .95), up)
        v = k.math('MULTIPLY', k.math('SUBTRACT', k.math('ADD', xyz[2], over), camo[2]), camo[4])
        cv = k.n('CombineXYZ'); k.l(k.math('ADD', u, camo[3]), cv.inputs[0]); k.l(v, cv.inputs[1])
        im = k.n('TexImage', interpolation='Linear', extension='EXTEND'); im.image = camo[0]; im.image.colorspace_settings.name = 'Non-Color'; k.l(cv.outputs[0], im.inputs[0])
        ct = k.n('CombineXYZ'); k.l(k.math('ADD', u, camo[3]+.31), ct.inputs[0]); k.l(k.math('ADD', k.math('MULTIPLY', xyz[0], camo[4]*.75), .40), ct.inputs[1])
        it_ = k.n('TexImage', interpolation='Linear', extension='EXTEND'); it_.image = camo[0]; k.l(ct.outputs[0], it_.inputs[0])
        tm = k.math('MINIMUM', k.math('MAXIMUM', k.math('MULTIPLY', k.math('SUBTRACT', sn.outputs[2], .86), 16.), 0.), 1.)       # the flat top: a top-down projection, one pattern across the centre line
        cm = k.mix(tm, im.outputs['Color'], it_.outputs['Color'])
        rgb = k.n('SeparateColor'); k.l(cm, rgb.inputs[0])
        c = k.mix(rgb.outputs[1], col, (.072, .075, .082)); c = k.mix(rgb.outputs[0], c, (.165, .172, .185))
        k.l(k.math('ADD', rough, k.math('MULTIPLY', rgb.outputs[0], -.08)), k.B['Roughness'])
    else:
        k.l(k.ramp(big, .3, .7, rough-.04, rough+.04), k.B['Roughness'])
    sc = k.noise(60, 2, .5, k.scale_vec(1, 1, 22)); scratch = k.math('MULTIPLY', k.ramp(sc, .70, .74), .25)
    c2 = k.mix(scratch, c, (.05, .05, .052))
    k.l(c2, k.B['Base Color']); k.set(**{'Coat Weight': .08, 'Coat Roughness': .50, 'Specular IOR Level': .36})
    k.l(k.bump(pe, .025, .0004), k.B['Normal']); return k.m

def plastic(name, col, rough, grain=0., gscale=900):
    k = N(name); c = col; r = rough
    if grain:
        v = k.voronoi(gscale, None, 'F1', 'Distance'); g2 = k.noise(gscale*.7, 2, .5)
        nrm = k.bump(k.math('ADD', v, k.math('MULTIPLY', g2, .5)), grain, .0003)
        k.l(nrm, k.B['Normal']); k.l(k.ramp(g2, .3, .7, rough-.06, rough+.06), k.B['Roughness'])
    else:
        k.l(k.ramp(k.noise(6, 3, .5), .3, .7, rough-.05, rough+.05), k.B['Roughness']); k.l(k.bump(k.noise(300, 2, .5), .015, .0003), k.B['Normal'])
    cc, f = k.dust(c if isinstance(c, tuple) else c, .30, .45)
    k.l(k.mix(k.math('MULTIPLY', k.edge(.53, .60), .35), cc, tuple(min(1, x*3+.03) for x in col)), k.B['Base Color']); k.set(**{'Specular IOR Level': .45}); return k.m

def rubber(name, col, rough, dusty=True, sipe=0.):
    k = N(name); n1 = k.noise(80, 4, .6); c = k.mix(k.ramp(n1, .4, .7), col, tuple(x*1.25 for x in col))
    if dusty: c, f = k.dust(c, .05, .55, (.085, .080, .070))       # only a little road dust: the bike in 04 is clean
    k.l(c, k.B['Base Color']); k.l(k.ramp(n1, .3, .7, rough-.05, rough+.04), k.B['Roughness']); k.set(**{'Specular IOR Level': .38, 'Sheen Weight': .05})
    k.l(k.bump(k.noise(600, 2, .5), .06, .0002, k.bump(n1, .05, .001)), k.B['Normal']); return k.m

def metal(name, col, rough, aniso=0., brushed_axis=None, worn=0.):
    k = N(name); vec = k.co
    if brushed_axis: vec = k.scale_vec(*brushed_axis)
    br = k.noise(900, 3, .6, vec); n2 = k.noise(30, 4, .6)
    k.l(k.ramp(br, .3, .7, rough-.05, rough+.05), k.B['Roughness']); c = k.mix(k.ramp(n2, .3, .7), col, tuple(min(1, x*1.08) for x in col))
    if worn: c = k.mix(k.math('MULTIPLY', k.edge(.53, .62), worn), c, (.55, .55, .56))
    k.l(c, k.B['Base Color']); k.set(Metallic=1.0)
    if aniso: k.set(Anisotropic=aniso)
    k.l(k.bump(br, .04, .0002), k.B['Normal']); return k.m

def casting(name, col=(.026, .026, .027), rough=.48):
    """black painted cast aluminium: sand-cast skin, paint thin on sharp edges"""
    k = N(name); skin = k.noise(220, 5, .7); big = k.noise(4, 3, .5)
    c = k.mix(k.math('MULTIPLY', k.edge(.535, .62), .45), col, (.10, .10, .105)); c, f = k.dust(c, .30, .40)
    k.l(c, k.B['Base Color']); k.set(Metallic=.35, **{'Coat Weight': .15, 'Coat Roughness': .45})
    k.l(k.ramp(big, .3, .7, rough-.06, rough+.06), k.B['Roughness']); k.l(k.bump(skin, .10, .0006), k.B['Normal']); return k.m

def header_mat(name, start, end):
    """heat colour along the header: straw and gold near the port, bronze, then brown"""
    k = N(name); g = k.n('NewGeometry'); d = k.n('VectorMath', operation='DISTANCE'); k.l(g.outputs['Position'], d.inputs[0]); d.inputs[1].default_value = start
    t = k.math('DIVIDE', d.outputs['Value'], (Vector(end)-Vector(start)).length); n1 = k.noise(18, 4, .6)
    tt = k.math('ADD', t, k.math('MULTIPLY', k.math('SUBTRACT', n1, .5), .18))
    cr = k.n('ValToRGB'); k.l(tt, cr.inputs[0]); e = cr.color_ramp.elements
    e[0].position, e[0].color = 0., (.40, .36, .28, 1); e[1].position, e[1].color = 1., (.17, .14, .12, 1)              # dull, as in photo 04: grey-tan, a little straw near the port
    for p, c in ((.12, (.44, .37, .24, 1)), (.28, (.34, .27, .19, 1)), (.45, (.27, .21, .18, 1)), (.62, (.23, .19, .16, 1))): x = e.new(p); x.color = c
    k.l(cr.outputs[0], k.B['Base Color']); k.set(Metallic=1.)
    k.l(k.ramp(n1, .3, .7, .44, .60), k.B['Roughness']); k.l(k.bump(k.noise(500, 3, .6), .05, .0002), k.B['Normal']); return k.m

def glass(name, col, rough, tw=1., ior=1.49):
    k = N(name); k.set(**{'Base Color': (*col, 1), 'Roughness': rough, 'Transmission Weight': tw, 'IOR': ior})
    sc = k.noise(40, 3, .6, k.scale_vec(1, 1, 30)); k.l(k.ramp(sc, .62, .70, rough, rough+.12), k.B['Roughness']); return k.m

def seat_mat(name):
    """grippy seat cover: fine pebbled weave, darker in the seams, a little sheen"""
    k = N(name); v = k.voronoi(700); w = k.noise(260, 3, .55); c = k.mix(k.ramp(w, .3, .7), (.011, .011, .012), (.020, .020, .021))
    k.l(c, k.B['Base Color']); k.l(k.ramp(w, .3, .7, .80, .90), k.B['Roughness']); k.set(**{'Sheen Weight': .10, 'Sheen Roughness': .5, 'Specular IOR Level': .35})
    k.l(k.bump(k.math('ADD', v, k.math('MULTIPLY', w, .6)), .18, .0004), k.B['Normal']); return k.m

def disc_mat(name, c):
    """brake disc: bright where the pads rub, concentric marks, darker heat ring"""
    k = N(name); g = k.n('NewGeometry'); d = k.n('VectorMath', operation='DISTANCE'); k.l(g.outputs['Position'], d.inputs[0]); d.inputs[1].default_value = c
    r = d.outputs['Value']; w = k.n('TexWave', wave_type='RINGS'); w.inputs['Scale'].default_value = 1; s_ = k.n('Mapping'); s_.inputs['Scale'].default_value = (900, 900, 900); k.l(r, s_.inputs['Vector']) if False else None
    rings = k.math('SINE', k.math('MULTIPLY', r, 2600)); rr = k.ramp(rings, -.2, 1., .34, .52)
    k.l(k.mix(k.ramp(r, .12, .135), (.11, .11, .115), (.19, .19, .195)), k.B['Base Color'])   # dark steel, the pad track a little brighter; k.set(Metallic=1.); k.l(rr, k.B['Roughness'])
    k.l(k.bump(rings, .02, .0001), k.B['Normal']); return k.m

CAMO = None                                                                            # filled in by parts/surfaces.py before the tank is painted
M = dict(
    paint=paint('Paint matte black'),
    satin=plastic('Plastic satin black', (.022, .022, .023), .40),
    grain=plastic('Plastic grained black', (.017, .017, .018), .72, .25, 900),
    seat=seat_mat('Seat cover'),
    tread=rubber('Rubber tread', (.017, .017, .017), .90),
    wall=rubber('Rubber sidewall', (.020, .020, .021), .55),
    grip=rubber('Rubber grip', (.014, .014, .014), .70, False),
    steel=plastic('Powder coat steel', (.014, .014, .015), .34),
    alu=casting('Cast aluminium black'),
    raw=metal('Machined aluminium', (.62, .62, .63), .26, .4, (1, 1, 40), 0),
    brushed=metal('Brushed steel silencer', (.56, .56, .57), .30, .6, (1, 30, 6)),
    bolt=metal('Machined bolt', (.40, .40, .41), .36),
    blackbolt=metal('Black bolt', (.035, .035, .036), .34, 0, None, .5),
    screen_rim=plastic('Screen edge smoke', (.07, .07, .075), .30),
    piping=plastic('Seat piping', (.011, .011, .012), .85, .2, 900),
    thread=plastic('Seat thread', (.040, .040, .042), .70),
    screen=glass('Smoked screen', (.40, .405, .41), .03, .92),        # light smoke tint, as in 04
    lens=glass('Lens', (.96, .96, .97), .01, 1., 1.5),
    orange=glass('Orange reflector', (.95, .38, .05), .12, .55, 1.55),
    red=glass('Red lamp', (.70, .02, .015), .10, .7, 1.55),
    spoke=metal('Spoke steel', (.56, .56, .57), .26),
    rim=metal('Rim black anodised', (.024, .024, .026), .30, 0, None, .3),
    chain=metal('Chain steel', (.11, .10, .095), .42),
    slider=metal('Fork slider', (.66, .66, .67), .10),
    chrome=metal('Mirror glass', (.92, .92, .93), .02),
    hose=rubber('Hose rubber', (.012, .012, .012), .60, False),
    cable=plastic('Cable sleeve', (.010, .010, .011), .45),
    radiator=metal('Radiator core', (.06, .06, .062), .45),
    glow=glass('LED', (1, 1, 1), .2, 0.),
    camo=plastic('Camo grey', (.19, .195, .205), .42),
)
M['disc'] = disc_mat('Disc steel', (0, -.755, .3435)); MATS['Disc steel rear'] = disc_mat('Disc steel rear', (0, .755, .324)); M['disc_r'] = MATS['Disc steel rear']
