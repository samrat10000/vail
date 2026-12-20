# Sam's materials. The outfit is nearly all black, so jacket, mask and trousers part by weave and roughness, not by colour.
exec(compile(open(os.path.join(HERE, 'materials.py')).read().split("CAMO = None")[0], 'materials.py', 'exec'))     # reuse the node helpers
def cloth(name, col, rough, weave=(420, 420), twill=False, sheen=.3, fuzz=.0, var=1.6):
    k = N(name); v = k.co
    a = k.n('TexWave', wave_type='BANDS', bands_direction='X'); a.inputs['Scale'].default_value = weave[0]; k.l(v, a.inputs['Vector'])
    b = k.n('TexWave', wave_type='BANDS', bands_direction='DIAGONAL' if twill else 'Z'); b.inputs['Scale'].default_value = weave[1]; k.l(v, b.inputs['Vector'])
    w = k.math('MULTIPLY', a.outputs['Fac'], b.outputs['Fac']); n1 = k.noise(6, 4, .55); n2 = k.noise(90, 3, .6)
    c = k.mix(k.ramp(n1, .3, .75), col, tuple(min(1, x*var+.004) for x in col)); c = k.mix(k.math('MULTIPLY', k.ramp(n2, .5, .8), .25), c, tuple(min(1, x*(1+(var-1)*2)+.01) for x in col))
    k.l(c, k.B['Base Color']); k.l(k.ramp(n1, .3, .7, rough-.05, rough+.05), k.B['Roughness']); k.set(**{'Sheen Weight': sheen, 'Sheen Roughness': .45, 'Specular IOR Level': .35})
    k.l(k.bump(w, .22, .0012, k.bump(k.noise(3, 3, .5), .10, .01)), k.B['Normal']); return k.m
def skin_mat(name):
    k = N(name); n1 = k.noise(8, 5, .6); c = k.mix(k.ramp(n1, .35, .7), (.52, .30, .20), (.58, .36, .25))
    k.l(c, k.B['Base Color']); k.set(Roughness=.48, **{'Subsurface Weight': .25, 'Subsurface Radius': (.10, .045, .03), 'Subsurface Scale': .05, 'Specular IOR Level': .45})
    k.l(k.bump(k.noise(320, 3, .6), .05, .0004), k.B['Normal']); return k.m
def hair_mat(name):
    k = N(name); g = k.n('NewGeometry'); n1 = k.noise(40, 3, .5); c = k.mix(k.ramp(n1, .3, .7), (.018, .011, .008), (.040, .024, .016))
    k.l(c, k.B['Base Color']); k.set(Roughness=.60, Anisotropic=.5, **{'Specular IOR Level': .22, 'Sheen Weight': .06, 'Sheen Roughness': .5})
    st = k.noise(800, 2, .5, k.scale_vec(1, 1, 30)); k.l(k.bump(st, .25, .0006), k.B['Normal']); return k.m
S_ = dict(
    jacket=cloth('Jacket cotton', (.016, .016, .017), .78, (520, 520), False, .25),
    rib=cloth('Rib knit', (.014, .014, .015), .82, (90, 1600), False, .35),
    mask=cloth('Mask jersey', (.010, .010, .011), .74, (900, 900), False, .12),
    trousers=cloth('Trouser twill', (.017, .016, .016), .86, (300, 300), True, .2),
    shirt=cloth('Shirt cotton', (.70, .69, .66), .80, (700, 700), False, .25, var=1.08),
    print=plastic('Graffiti print', (.62, .61, .58), .62),
    printb=plastic('Shirt print black', (.012, .012, .012), .55),
    skin=skin_mat('Skin'),
    eye=plastic('Iris', (.016, .010, .008), .25), lid=plastic('Lash line', (.006, .005, .005), .45),
    eyew=plastic('Eye white', (.80, .78, .75), .30),
    brow=hair_mat('Brow'),
    hair=hair_mat('Hair'),
    chain=metal('Chain silver', (.82, .82, .83), .20),
    bead=metal('Bead dark', (.03, .03, .032), .28),
    canvas=cloth('Shoe canvas', (.014, .014, .015), .80, (260, 260)),
    sole=rubber('Shoe sole', (.66, .65, .62), .62, False),
    stripe=plastic('Shoe stripe', (.62, .62, .60), .55),
    zip=metal('Zip teeth', (.05, .05, .052), .32),
)
