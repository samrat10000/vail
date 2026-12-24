"""THE BELL, Blender pass.  blender -b --factory-startup --python bell.py -- OUTDIR SCALE SAMPLES SHOT:STEP:FROM:TO ...   (or SHOT@SECONDS for one still)
Veil is the shipped Veil.glb with his iron bands and red thread, built by MOONFALL's scene.py and rig.py, unchanged.
Everything else (tower, balcony, plaza, bell, chain, chips) is made here. Cycles, real sky, one sun.
Writes TAG.exr (RGBA, depth, object index) and TAG.json (camera) for finish.py."""
import sys, os, json
from pathlib import Path
ME = Path(__file__).resolve().parent; sys.path.insert(0, str(ME))
ENG = Path(os.environ.get('VAIL_ENGINE') or ME.parents[3]/'skills/vail/engine'); MF = ENG/'moonfall/film'; sys.path.insert(1, str(MF))
src = MF/'scene.py'; __file__ = str(src)
code = src.read_text(encoding='utf8').split('for w in WANT:')[0]
if os.environ.get('CPU', '1'): code = code.replace("c.device = 'GPU'", "c.device = 'CPU'").replace("c.denoiser = 'OPTIX'", "c.denoiser = 'OPENIMAGEDENOISE'")
exec(compile(code, 'scene.py', 'exec'))
import belltime as TL
from belltime import HL, FPS
FX, FY = TL.BX, TL.BY          # fall line (rig.py already uses the names BX, BY for the iron bands)
import bmesh
from math import exp, sqrt, atan2

# ---------------------------------------------------------------- render settings: opaque frame, real sky
S.render.film_transparent = False; S.cycles.max_bounces = 3; S.cycles.diffuse_bounces = 1; S.cycles.glossy_bounces = 1; S.cycles.transmission_bounces = 1
S.cycles.adaptive_threshold = .035; S.cycles.sample_clamp_indirect = 6; S.cycles.blur_glossy = 1.0
S.cycles.use_denoising = True; S.cycles.denoiser = 'OPENIMAGEDENOISE'; S.cycles.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
S.render.threads_mode = 'AUTO'
SUN_EL, SUN_AZ = 6.0, 62.0          # low golden sun from +X and a little in front of the tower face: it rakes the stone

def sky():
    """Nishita sky for a sun low over the town, plus a thin high cloud layer lit warm toward the sun and grey-blue away from it."""
    w = bpy.data.worlds.new('Dusk'); S.world = w; w.use_nodes = True; t = w.node_tree; bg = t.nodes['Background']; L = t.links.new
    def n(kind, **kw):
        x = t.nodes.new('ShaderNode'+kind)
        for k, v in kw.items(): setattr(x, k, v)
        return x
    def m(op, a, b):
        x = n('Math', operation=op)
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)): x.inputs[i].default_value = v
            else: L(v, x.inputs[i])
        return x.outputs[0]
    sk = n('TexSky', sky_type='NISHITA'); sk.sun_elevation = radians(SUN_EL); sk.sun_rotation = radians(SUN_AZ)
    sk.altitude = 30; sk.air_density = 1.8; sk.dust_density = 4.5; sk.ozone_density = 1.4; sk.sun_disc = True; sk.sun_size = radians(1.6); sk.sun_intensity = .30
    tc = n('TexCoord'); sp = n('SeparateXYZ'); L(tc.outputs['Generated'], sp.inputs[0])
    dz = m('ADD', m('MAXIMUM', sp.outputs[2], 0.), .06); px, py = m('DIVIDE', sp.outputs[0], dz), m('DIVIDE', sp.outputs[1], dz)
    cv = n('CombineXYZ'); L(px, cv.inputs[0]); L(py, cv.inputs[1]); cv.inputs[2].default_value = 0
    mp = n('Mapping'); mp.inputs['Scale'].default_value = (.55, 1.6, 1); mp.inputs['Rotation'].default_value = (0, 0, .5); L(cv.outputs[0], mp.inputs[0])
    nz = n('TexNoise'); nz.inputs['Scale'].default_value = 1.1; nz.inputs['Detail'].default_value = 9; nz.inputs['Roughness'].default_value = .62; nz.inputs['Distortion'].default_value = .6; L(mp.outputs[0], nz.inputs['Vector'])
    mr = n('MapRange', interpolation_type='SMOOTHSTEP'); mr.inputs[1].default_value = .56; mr.inputs[2].default_value = .78; L(nz.outputs['Fac'], mr.inputs[0])
    hor = n('MapRange', interpolation_type='SMOOTHSTEP'); hor.inputs[1].default_value = .02; hor.inputs[2].default_value = .25; L(sp.outputs[2], hor.inputs[0])
    dens = m('MULTIPLY', mr.outputs[0], m('MULTIPLY', hor.outputs[0], .85))
    d = sun_dir(); dot = n('VectorMath', operation='DOT_PRODUCT'); L(tc.outputs['Generated'], dot.inputs[0]); dot.inputs[1].default_value = tuple(d)
    toward = m('POWER', m('MAXIMUM', dot.outputs['Value'], 0.), 5.)
    cc = n('Mix', data_type='RGBA'); L(toward, cc.inputs[0]); cc.inputs[6].default_value = (.36, .33, .36, 1); cc.inputs[7].default_value = (2.4, 1.0, .42, 1)
    mx = n('Mix', data_type='RGBA'); L(dens, mx.inputs[0]); L(sk.outputs[0], mx.inputs[6]); L(cc.outputs[2], mx.inputs[7])
    L(mx.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = .22
def sun_dir():
    e, a = radians(SUN_EL), radians(SUN_AZ); return Vector((sin(a)*cos(e), -cos(a)*cos(e), sin(e)))      # direction toward the sun
def sunlamp():
    d = sun_dir(); lamp('Sun', 'SUN', (0, 0, 80), (1, .70, .45), 7.5, radians(1.6), Vector((0, 0, 80))-d*10)

# ---------------------------------------------------------------- materials
def stone():
    """Weathered limestone blocks: two noise sizes, mortar, rain streaks, grime at the foot and under ledges, rubbed corners."""
    k = N('Tower stone'); B = k.b.inputs; P = k.n('TexCoord').outputs['Object']; k.co = P
    sp = k.n('SeparateXYZ'); k.l(P, sp.inputs[0]); u = k.math('ADD', sp.outputs[0], sp.outputs[1]); cv = k.n('CombineXYZ'); k.l(u, cv.inputs[0]); k.l(sp.outputs[2], cv.inputs[1])
    br = k.n('TexBrick'); br.offset = .5; br.inputs['Scale'].default_value = .36; br.inputs['Mortar Size'].default_value = .018; br.inputs['Mortar Smooth'].default_value = .4
    br.inputs['Bias'].default_value = 0; br.inputs['Brick Width'].default_value = 1.0; br.inputs['Row Height'].default_value = .42; k.l(cv.outputs[0], br.inputs['Vector'])
    br.inputs['Color1'].default_value = (.46, .40, .33, 1); br.inputs['Color2'].default_value = (.36, .31, .26, 1); br.inputs['Mortar'].default_value = (.20, .18, .16, 1)
    big, fine = k.noise(.35, 8, rough=.6), k.noise(6, 10, rough=.7)
    c = k.mix(k.ramp(big, .35, .68), br.outputs['Color'], (.55, .50, .43)); c = k.mix(k.math('MULTIPLY', k.ramp(fine, .4, .7), .35), c, (.25, .22, .19))
    mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (2.2, 2.2, .07); k.l(P, mp.inputs[0]); streak = k.ramp(k.noise(1, 6, mp.outputs[0], .6), .48, .66)  # rain marks down the face
    c = k.mix(k.math('MULTIPLY', streak, .55), c, (.10, .095, .085))
    foot = k.ramp(sp.outputs[2], 3.5, .0); c = k.mix(k.math('MULTIPLY', foot, .6), c, (.08, .075, .06))        # splash grime at the bottom
    mo = k.math('SUBTRACT', 1., br.outputs['Fac']); c = k.mix(k.math('MULTIPLY', mo, .5), c, (.05, .045, .04))
    worn = k.math('MULTIPLY', k.ramp(k.n('NewGeometry').outputs['Pointiness'], .52, .60), k.ramp(k.noise(9, 6), .40, .62)); c = k.mix(k.math('MULTIPLY', worn, .5), c, (.62, .57, .50))   # rubbed corners, without a bevel node
    k.l(c, B['Base Color'])
    k.l(k.math('ADD', .62, k.math('SUBTRACT', k.math('MULTIPLY', k.ramp(fine, .3, .7), .25), k.math('MULTIPLY', streak, .22))), B['Roughness'])
    h = k.math('ADD', k.math('MULTIPLY', br.outputs['Fac'], .7), k.math('ADD', k.math('MULTIPLY', fine, .35), k.math('MULTIPLY', k.noise(28, 6, rough=.75), .18)))
    k.l(k.bump(h, .85, .12, k.bump(big, .5, .5)), B['Normal']); B['Specular IOR Level'].default_value = .4; return k.m

def cobbles():
    """Granite setts, each a little different, dirt packed in the joints, damp patches and two shallow puddles that mirror the bell."""
    k = N('Cobbles'); B = k.b.inputs; P = k.n('TexCoord').outputs['Object']; k.co = P
    mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (1.7, 2.5, 1); k.l(P, mp.inputs[0])
    v = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value = 1.0; v.inputs['Randomness'].default_value = .55; k.l(mp.outputs[0], v.inputs['Vector'])
    v2 = k.n('TexVoronoi'); v2.inputs['Scale'].default_value = 1.0; v2.inputs['Randomness'].default_value = .55; k.l(mp.outputs[0], v2.inputs['Vector'])
    gap = k.ramp(v.outputs['Distance'], .008, .045)                           # 0 in the joint, 1 on the stone
    cell = v2.outputs['Color']; hs = k.n('HueSaturation'); hs.inputs['Saturation'].default_value = .12; hs.inputs['Value'].default_value = .42; k.l(cell, hs.inputs['Color'])
    base = k.mix(.55, hs.outputs[0], (.30, .28, .26)); fine = k.noise(14, 8, rough=.7); big = k.noise(.08, 6, rough=.6)
    c = k.mix(k.math('MULTIPLY', k.ramp(fine, .35, .7), .45), base, (.14, .13, .12)); c = k.mix(k.math('MULTIPLY', k.ramp(big, .3, .7), .5), c, (.20, .17, .14))
    c = k.mix(k.math('SUBTRACT', 1., gap), c, (.075, .065, .052))             # packed dirt and grit in the joints
    wet = k.ramp(k.noise(.11, 5, rough=.55), .50, .58)                       # puddles in the low places
    damp = k.ramp(k.noise(.32, 6, rough=.6), .42, .60)
    c = k.mix(k.math('MULTIPLY', k.math('MAXIMUM', wet, k.math('MULTIPLY', damp, .5)), .55), c, (.025, .024, .022))
    k.l(c, B['Base Color'])
    r = k.math('SUBTRACT', .78, k.math('ADD', k.math('MULTIPLY', damp, .26), k.math('MULTIPLY', k.ramp(fine, .4, .8), .12)))
    r = k.math('MAXIMUM', .29, k.math('SUBTRACT', r, k.math('MULTIPLY', wet, .60))); k.l(r, B['Roughness'])
    dome = k.math('POWER', k.ramp(v.outputs['Distance'], 0, .32), .55)
    h = k.math('ADD', k.math('MULTIPLY', dome, .9), k.math('ADD', k.math('MULTIPLY', fine, .18), k.math('MULTIPLY', k.noise(60, 4, rough=.7), .06)))
    h = k.math('MULTIPLY', h, k.math('SUBTRACT', 1., k.math('MULTIPLY', wet, .85)))           # water fills and flattens the puddles
    k.l(k.bump(h, .9, .10), B['Normal']); B['Specular IOR Level'].default_value = .5; return k.m

def bronze():
    """Old cast bronze: verdigris in the hollows and the top, rubbed bright on the lip and strike band, drip stains, one crack."""
    k = N('Bell bronze'); B = k.b.inputs; P = k.n('TexCoord').outputs['Object']; k.co = P
    sp = k.n('SeparateXYZ'); k.l(P, sp.inputs[0]); z = sp.outputs[2]
    gm = k.n('NewGeometry'); pt = k.n('ColorRamp' if False else 'Math', operation='MULTIPLY'); k.l(gm.outputs['Pointiness'], pt.inputs[0]); pt.inputs[1].default_value = 1
    hollow = k.ramp(pt.outputs[0], .50, .44)
    big, fine = k.noise(1.2, 8, rough=.62), k.noise(9, 8, rough=.7)
    metal = k.mix(k.ramp(big, .3, .7), (.20, .11, .05), (.40, .24, .11))
    mpz = k.n('Mapping'); mpz.inputs['Scale'].default_value = (3.5, 3.5, .18); k.l(P, mpz.inputs[0]); drip = k.ramp(k.noise(1, 6, mpz.outputs[0], .6), .50, .68)
    pat = k.math('MAXIMUM', k.math('MULTIPLY', hollow, .9), k.math('MULTIPLY', k.ramp(z, 3.0, 6.0), k.ramp(big, .40, .58)))
    pat = k.math('MAXIMUM', pat, k.math('MULTIPLY', drip, .7)); pat = k.math('MULTIPLY', pat, k.ramp(fine, .25, .45))
    rub = k.math('MAXIMUM', k.ramp(z, .55, .25), k.math('MULTIPLY', k.ramp(z, .75, .95), k.ramp(z, 1.45, 1.25)))      # lip and strike band rubbed by hands and the clapper
    pat = k.math('MULTIPLY', pat, k.math('SUBTRACT', 1., rub))
    green = k.mix(k.ramp(fine, .3, .7), (.10, .20, .16), (.22, .36, .29))
    c = k.mix(pat, metal, green); c = k.mix(k.math('MULTIPLY', rub, .6), c, (.70, .48, .24))
    wig = k.math('MULTIPLY', k.math('SUBTRACT', k.noise(1.6, 6, rough=.6), .5), .55)
    line = k.math('ABSOLUTE', k.math('ADD', sp.outputs[1], wig), None)
    side = k.math('MULTIPLY', k.ramp(sp.outputs[0], .8, 1.8), k.ramp(z, 3.4, 2.4))                 # one crack climbs from the lip on one side
    crack = k.math('MULTIPLY', k.ramp(line, .045, .010), side)
    c = k.mix(crack, c, (.012, .008, .005)); k.l(c, B['Base Color'])
    k.l(k.math('SUBTRACT', 1., k.math('MULTIPLY', pat, .85)), B['Metallic'])
    rough = k.math('ADD', .44, k.math('SUBTRACT', k.math('MULTIPLY', pat, .36), k.math('MULTIPLY', rub, .14)))
    k.l(k.math('ADD', rough, k.math('MULTIPLY', k.ramp(fine, .3, .7), .08)), B['Roughness'])
    bands = k.n('TexWave', wave_type='RINGS', rings_direction='Z'); bands.inputs['Scale'].default_value = .9; bands.inputs['Distortion'].default_value = 0; k.l(P, bands.inputs['Vector'])
    h = k.math('ADD', k.math('MULTIPLY', fine, .3), k.math('ADD', k.math('MULTIPLY', pat, .25), k.math('MULTIPLY', crack, -1.2)))
    k.l(k.bump(h, .6, .05, k.bump(k.noise(40, 5, rough=.7), .25, .01)), B['Normal']); return k.m

def oak():
    k = N('Old oak'); B = k.b.inputs; P = k.n('TexCoord').outputs['Object']; k.co = P
    mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (14, 14, .6); k.l(P, mp.inputs[0]); g = k.noise(1, 8, mp.outputs[0], .7)
    k.l(k.mix(k.ramp(g, .35, .65), (.05, .032, .018), (.16, .10, .055)), B['Base Color']); B['Roughness'].default_value = .78
    k.l(k.bump(g, .7, .06), B['Normal']); return k.m

def dark():
    k = N('Belfry dark'); k.b.inputs['Base Color'].default_value = (.02, .018, .016, 1); k.b.inputs['Roughness'].default_value = .9; return k.m

def glass():
    k = N('Window glass'); B = k.b.inputs; B['Base Color'].default_value = (.025, .028, .032, 1); B['Roughness'].default_value = .30; B['Specular IOR Level'].default_value = .9
    oi = k.n('ObjectInfo'); B['Emission Color'].default_value = (1, .60, .30, 1)
    k.l(k.math('MULTIPLY', k.ramp(oi.outputs['Random'], .78, .80), k.math('ADD', 4., k.math('MULTIPLY', k.noise(2, 2), 4.))), B['Emission Strength']); return k.m

_noise = N.noise
def _lean(s, scale, detail=5, vec=None, rough=.55): return _noise(s, scale, min(detail, 5), vec, rough)     # 5 octaves is all a frame this size shows, and it renders much faster
N.noise = _lean
M.update(stone=stone(), cobbles=cobbles(), bronze=bronze(), oak=oak(), dark=dark(), glass=glass())
N.noise = _noise                                                                                          # Veil's own surface response keeps its full detail

# ---------------------------------------------------------------- geometry
def box(name, lo, hi, mat, idx=2, bevel=.06, seed=0, rough=0.):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector([mix(a, b, c+.5) for a, b, c in zip(lo, hi, v.co)])
    if bevel: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=2, affect='EDGES')
    if rough:
        q = random.Random(seed)
        for v in bm.verts: v.co += Vector((q.uniform(-rough, rough) for _ in range(3)))
    m = bpy.data.meshes.new(name); bm.to_mesh(m); bm.free(); o = obj(name, m, mat, None, idx); return o
def mix(a, b, u): return a+(b-a)*u

def tower():
    W = 7.5; D = 15
    box('Tower', (-W, 0, -1), (W, D, 58), 'stone', bevel=.15)
    for z in (20, 46): box('Band', (-W-.35, -.35, z), (W+.35, D, z+.9), 'stone', bevel=.12)        # string courses
    box('PierL', (-W, 0, 58), (-W+1.9, D, 70.5), 'stone', bevel=.1); box('PierR', (W-1.9, 0, 58), (W, D, 70.5), 'stone', bevel=.1)
    box('Sill', (-W, -.4, 57.4), (W, D, 58.3), 'stone', bevel=.1)
    box('Belfry back', (-W, 3, 58), (W, D, 70.5), 'dark', bevel=0)
    box('Cornice', (-W-.6, -.6, 70.5), (W+.6, D+.6, 72), 'stone', bevel=.12)
    # spire, plain pyramid
    v = [(-W-.3, -.3, 72), (W+.3, -.3, 72), (W+.3, D+.3, 72), (-W-.3, D+.3, 72), (0, D/2, 96)]; mesh('Spire', v, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (3, 2, 1, 0)], 'stone', None, False, 2)
    b = box('Headstock', (-W+1.9, 4.6, 69.0), (W-1.9, 6.0, 70.2), 'oak', bevel=.05, seed=3, rough=.03)          # the oak beam the bell hung from
    br = box('Snapped bracket', (-.5, 3.9, 68.0), (.5, 4.6, 69.0), 'iron', bevel=.03)
    # the balcony and its two corbels
    box('Balcony', (-4.2, -4.9, HL-1.1), (4.2, .2, HL), 'stone', bevel=.09, seed=5, rough=.02)
    for x in (-3.0, 3.0): box('Corbel', (x-.55, -3.6, HL-3.2), (x+.55, 0, HL-1.1), 'stone', bevel=.08)
    box('Door', (-1.6, -.05, HL), (1.6, .3, HL+6.2), 'dark', bevel=.0)
    box('Door frame', (-2.0, -.25, HL+6.2), (2.0, .2, HL+6.9), 'stone', bevel=.06)

def town():
    """the square: setts, a step, and the houses across it with a few warm windows"""
    g = bpy.data.meshes.new('Square'); bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=110); bm.to_mesh(g); bm.free()
    o = obj('Square', g, 'cobbles', None, 2); o.location = (0, -40, 0)
    box('Plinth', (-8.3, -.9, -1), (8.3, 15.5, .55), 'stone', bevel=.08)
    q = random.Random(4)
    for i in range(16):                                         # facades round the square, far enough to soften in the haze
        a = radians(-160+i*21); R = q.uniform(46, 58); cx, cy = R*cos(a), -30+R*sin(a)*.8
        if cy > -6 and abs(cx) < 20: continue
        w, h = q.uniform(8, 13), q.uniform(14, 26); o = box('House', (-w/2, -3, 0), (w/2, 3, h), 'stone', bevel=.1); o.location = (cx, cy, 0); o.rotation_euler = (0, 0, atan2(-cy-30, -cx)+pi/2)
        for r in range(int(h//4.5)):
            for c in range(int(w//3)):
                if q.random() < .55:
                    wo = box('Window', (-.6, -.12, 0), (.6, .12, 1.9), 'glass', bevel=0); wo.parent = o; wo.location = (-w/2+1.6+c*3, -3.05, 2.2+r*4.5)
from math import atan2

def bell_mesh():
    """lathe of a real bell profile: lip, sound bow, waist, shoulder, crown; inside hollow. Hook loop on top."""
    prof = [(3.25, 0), (3.30, .12), (3.22, .40), (3.02, .80), (2.70, 1.25), (2.42, 1.80), (2.24, 2.50), (2.12, 3.30), (2.06, 4.10), (2.03, 4.70), (1.96, 5.20), (1.80, 5.55), (1.45, 5.80), (.90, 5.94), (0, 5.98)]
    inner = [(0, 5.66), (.85, 5.62), (1.62, 5.30), (1.80, 4.70), (1.86, 4.00), (1.92, 3.20), (2.02, 2.40), (2.20, 1.70), (2.50, 1.10), (2.82, .55), (2.98, .12)]
    P = prof+inner; n = 96; v, f = [], []
    for r, z in P:
        for i in range(n): a = 2*pi*i/n; v.append((r*cos(a), r*sin(a), z))
    for j in range(len(P)-1):
        for i in range(n): f.append((j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i))
    j = len(P)-1; f += [(j*n+i, j*n+(i+1) % n, (i+1) % n, i) for i in range(n)]          # the lip closes the inside to the outside
    m = bpy.data.meshes.new('Bell'); m.from_pydata(v, [], f); m.polygons.foreach_set('use_smooth', [True]*len(m.polygons)); m.update()
    o = obj('Bell', m, 'bronze', None, 5)
    bpy.ops.mesh.primitive_cylinder_add(radius=.62, depth=.32, location=(0, 0, 6.12)); cr = bpy.context.object; cr.data.materials.append(M['bronze']); cr.parent = o; cr.pass_index = 5
    bpy.ops.mesh.primitive_torus_add(major_radius=.36, minor_radius=.11, location=(0, 0, 6.32+.25), rotation=(pi/2, 0, 0)); lp = bpy.context.object; lp.data.materials.append(M['bronze']); lp.parent = o; lp.pass_index = 5
    for o2 in (cr, lp): o2.data.polygons.foreach_set('use_smooth', [True]*len(o2.data.polygons))
    return o

class Chain:
    """forged links from his wrist to the hook loop: one mesh rebuilt every frame"""
    NL = 170; SIZE = .21
    def __init__(s):
        A_, B_ = np.meshgrid(np.arange(14)*2*pi/14, np.arange(6)*2*pi/6, indexing='ij')
        s.link = np.stack([np.cos(A_)*.62*(1+.27*np.cos(B_)), .25*np.sin(B_), np.sin(A_)*(1+.20*np.cos(B_))], -1).reshape(-1, 3)
        F = np.array([(i*6+k, i*6+(k+1) % 6, ((i+1) % 14)*6+(k+1) % 6, ((i+1) % 14)*6+k) for i in range(14) for k in range(6)])
        f = (F[None]+np.arange(s.NL)[:, None, None]*84).reshape(-1, 4); s.o = mesh('Chain', np.zeros((84*s.NL, 3)), f, 'iron', None, True, 4)
    def set(s, P0, P1, t):
        g = TL.chain_tip_progress(t); P0, P1 = np.array(P0), np.array(P1)
        u = np.linspace(0, 1, 600)[:, None]; w = np.sin(u*pi); D = P1-P0; L = np.linalg.norm(D)
        side = np.cross(D/L, [0, 0, 1.]); side = side/(np.linalg.norm(side)+1e-9)
        if g < 1:                                              # thrown: the tip leads, the body whips behind it in an S
            tip = P0+D*g; D2 = tip-P0; path = P0+D2*u+w*np.sin(u*2*pi*1.5-t*14)*side*(.9*(1-g))+w*np.array([0, 0, 1.])*(1.6*(1-g)*g*L*.08)
        else:                                                  # taut: a thin vibration that rings out after the bite and the lock
            k = 0.14*exp(-6*(t-TL.TH))+.10*exp(-5*max(0, t-TL.TS))*(t > TL.TS)
            path = P0+D*u+w*np.sin(u*pi*5-t*60)*side*k+w*np.sin(u*pi*3-t*41)*np.array([0, 1., 0])*k*.6
        ds = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]; pos = np.arange(s.NL)*s.SIZE*1.45
        at_ = lambda v: np.stack([np.interp(v, ds, path[:, j]) for j in range(3)], 1)
        pp, tt = at_(pos), at_(pos+.04)-at_(pos-.04); tt /= np.linalg.norm(tt, axis=1)[:, None]+1e-9
        a1 = np.cross(tt, [.3, 1, .2]); a1 /= np.linalg.norm(a1, axis=1)[:, None]+1e-9; a2 = np.cross(tt, a1); al = (np.arange(s.NL) % 2)[:, None]*pi/2; X = a1*np.cos(al)+a2*np.sin(al); Y = np.cross(tt, X)
        q = s.link*s.SIZE; v = pp[:, None]+q[None, :, 0:1]*X[:, None]+q[None, :, 1:2]*Y[:, None]+q[None, :, 2:3]*tt[:, None]
        v[pos > ds[-1]+1e-3] = P0                               # links not paid out yet stay inside the band
        s.o.data.vertices.foreach_set('co', v.ravel()); s.o.data.update()

class Chips:
    """stone and mortar from the broken belfry fall with the bell; more break off the balcony edge at the lock; one last chip at 6.6 s"""
    def __init__(s):
        q = random.Random(17); s.L = []
        for i in range(46):
            r = q.choice((.035, .05, .07, .10, .15)) if i < 30 else q.choice((.12, .18, .25, .34)); m = shardmesh((r*q.uniform(.8, 1.4), r, r*q.uniform(.7, 1.2)), 300+i, 9); o = obj('Chip', m, 'stone', None, 3)
            if i < 30:   # belfry: they left with the bell, a little slower and spread out
                o['p'] = [FX+q.uniform(-4.5, 4.5), q.uniform(-1.2, .6), 60+q.uniform(-1, 8), q.uniform(-1.5, 1.5), q.uniform(-8, -2.5), q.uniform(-4, 3), TL.TR+q.uniform(0, .25)]
            elif i < 45: # balcony lip at the lock
                o['p'] = [q.uniform(-2.2, 2.2), -4.85, HL-.2+q.uniform(-.4, .1), q.uniform(-1.2, 1.2), q.uniform(-2.5, -.4), q.uniform(0, 2.5), TL.TS+q.uniform(0, .06)]
            else:        # the last chip, seen in the macro: drops from the bell's shoulder onto the setts
                o["p"] = [FX+2.3, FY-1.6, 5.1, 0, 0, 0, 6.18]; o.scale = (.35, .35, .35)
            o['r'] = [q.uniform(0, 6) for _ in range(3)]+[q.uniform(-9, 9) for _ in range(3)]; s.L.append(o)
    def update(s, t):
        for o in s.L:
            x, y, z, vx, vy, vz, t0 = o['p']; d = t-t0
            if d < 0: d = 0
            Z = z+vz*d-.5*TL.G*d*d; X, Y = x+vx*d, y+vy*d; fl = .12*o.scale[0]
            if Z < fl:                                             # hit the setts: tiny bounce then rest
                tl = (vz+sqrt(vz*vz+2*TL.G*(z-fl)))/TL.G; vb = (TL.G*tl-vz)*.22; e = d-tl; X, Y = x+vx*(tl+e*.3*(e < .3)), y+vy*(tl+e*.3*(e < .3))
                Z = fl+max(0, vb*e-.5*TL.G*e*e); d = tl+min(e, .15)
            o.location = (X, Y, Z); r = o['r']; o.rotation_euler = [r[i]+r[3+i]*d for i in range(3)]

# ---------------------------------------------------------------- Veil on the balcony
class Holder(Veil):
    def pose(s, cfg):
        """the whole body leans about the hips, the legs swing from the hips, and the hips are set so the lower foot stands on the balcony"""
        J, P = s.J, cfg['vp']
        for p in PIV: J[p].location = s.rest[p]; J[p].rotation_quaternion = (1, 0, 0, 0)
        def turn(name, *deg): J[name].rotation_quaternion = Euler([radians(d) for d in deg]).to_quaternion()
        turn('Torso', P['lean'], 0, P['sway']*40); turn('Head', P['head'], 0, 0)
        turn('Arm_L', -P['R'][0], P['R'][1], 0); turn('Arm_R', -P['L'][0], -P['L'][1], 0)
        fr, bk = P['legs']; turn('Leg_R', fr, 0, 0); turn('Leg_L', bk, 0, 0)
        a = P['body']; wf, wb = -a+fr*-1, -a-bk                       # world angles of the feet forward of the hips (degrees)
        hz = 2*max(cos(radians(wf)), cos(radians(wb)))                 # hip height that puts the lower foot on the stone
        s.rig.matrix_world = Matrix.Translation((0, P['y'], HL+hz+.004)) @ Matrix.Rotation(radians(a), 4, 'X') @ Matrix.Translation((0, 0, -2))
    def hand(s):
        bpy.context.view_layer.update(); return tuple(s.J['Arm_L'].matrix_world @ Vector((0, .0, -2.25)))

class Camera2(Camera):
    def update(s, cfg):
        pos, look, fov, roll, focus = cfg['camera']; s.o.location = pos
        d = Vector(look)-Vector(pos); q = d.to_track_quat('-Z', 'Y'); q = q @ Quaternion((0, 0, 1), radians(roll)); s.o.rotation_quaternion = q
        s.d.angle_y = radians(fov); s.d.dof.use_dof = focus is not None
        if focus: s.d.dof.focus_distance = focus; s.d.dof.aperture_fstop = 5.6 if fov < 30 else 2.8
    def lens(s, cfg): pass

def cfg_at(n, t):
    vp = TL.veil(t); c = dict(n=3, s=t, T=t, z=HL, yaw=0, core=0., wind=vp['wind'], pose=dict(L=(0, 0), R=(0, 0), legs=(0, 0), head=0, lean=0), vp=vp, camera=TL.camera(n, t), tug=0)
    return c

# ---------------------------------------------------------------- build once, then animate
A = sys.argv[sys.argv.index('--')+1:]; OUT, SCALE, SAMPLES, WANT = A[0], float(A[1]), int(A[2]), A[3:]
S.cycles.samples = SAMPLES; S.render.resolution_percentage = int(SCALE*100); os.makedirs(OUT, exist_ok=True)
sky(); sunlamp(); tower(); town()
cfg0 = cfg_at(1, 0.); V = Holder(cfg0); BELL = bell_mesh(); CH = Chain(); CHIPS = Chips(); cam = Camera2()
V.star.hide_render = True; V.lamp.data.energy = 0          # no chest light in this reel: every light comes from the sun and sky
lamp('Balcony bounce', 'AREA', (0, -4.4, HL+.35), (1, .74, .50), 140, 3.2, (0, -2.8, HL+4)).visible_glossy = False   # the sunlit balcony stone bouncing warm light up into his dark side
lamp('Sky fill', 'AREA', (-14, -9, HL+8), (.55, .66, .85), 220, 8, (0, -3, HL+3)).visible_glossy = False          # the open blue sky on his shadow side

def live(n, t):
    c = cfg_at(n, t); V.update(c); cam.update(c); b = TL.bell(t); CHIPS.update(t)
    BELL.rotation_mode = 'XYZ'; tl, dr, sp = radians(b['tilt']), b['tdir'], radians(b['spin'])
    R = Matrix.Rotation(dr, 4, 'Z') @ Matrix.Rotation(tl, 4, 'X') @ Matrix.Rotation(-dr, 4, 'Z') @ Matrix.Rotation(sp, 4, 'Z')
    top = Vector(b['crown']); BELL.matrix_world = Matrix.Translation(top) @ R @ Matrix.Translation((0, 0, -6.68)); return c
def settle(n, t, tag, c):
    V.flutter(c); bpy.context.view_layer.update(); H = V.hand(); top = BELL.matrix_world @ Vector((0, 0, 6.66))
    CH.set(H, tuple(top), t)
    if os.environ.get("DBG"): print("DBG", tag, "hand", [round(x, 2) for x in H], "top", [round(x, 2) for x in top], "prog", TL.chain_tip_progress(t))
    pos, look, fov, roll, focus = c['camera']; Mw = cam.o.matrix_world
    Path(OUT, tag+'.json').write_text(json.dumps(dict(cam=[list(r) for r in Mw], fov=fov, t=t, n=n, sun=list(sun_dir()))))
    S.render.filepath = f'{OUT}/{tag}.exr'; bpy.ops.render.render(write_still=True); print('DONE', tag, flush=True)

bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'; S.render.fps = FPS; S.render.motion_blur_shutter = .5
mv = [V.rig, BELL, cam.o]+[V.J[p] for p in PIV]+CHIPS.L+[V.tassel]
for w in WANT:
    if '@' in w:
        n, t = w.split('@'); n = int(n); t = float(t); S.render.use_motion_blur = False; S.render.image_settings.color_depth = '32'
        c = live(n, t); settle(n, t, f'{n:02}@{t:.2f}', c); continue
    part = w.split(':'); n = int(part[0]); st = int(part[1]); tot = TL.frames(n); lo, hi = (int(part[2]), min(int(part[3]), tot)) if len(part) > 3 else (0, tot)
    for f in range(lo-1, hi+1):
        live(n, TL.shot_time(n, f))
        for o in mv: key(o, f)
    S.render.use_motion_blur = True; S.render.image_settings.color_depth = '16'
    for f in range(lo, hi, st):
        S.frame_set(f); t = TL.shot_time(n, f); c = cfg_at(n, t); settle(n, t, f'{n:02}_{f:03}', c)
