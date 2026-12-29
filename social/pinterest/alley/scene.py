"""Dark alley: Veil in his full outfit under one tube light. blender -b --factory-startup --python scene.py -- OUT SCALE SAMPLES
Env CROP=x0,y0,x1,y1 renders one window. Units: Veil is 6.2 high. World +y is toward the camera, screen right is -x."""
import sys, os
from pathlib import Path
AH = Path(__file__).resolve().parent; _o = sys.argv[sys.argv.index('--')+1:]; sys.argv = sys.argv[:sys.argv.index('--')+1]+_o[:3]+['38', 'C', 'full']; __file__ = str(AH.parent/'fashion/scene.py')
exec(compile(Path(__file__).read_text(encoding='utf8').split('\nCAM = dict')[0], 'fashion', 'exec'))
S.render.film_transparent = False
A35 = radians(35); K0 = Vector((1.1, -9, 0)); dL = Vector((cos(A35), sin(A35), 0)); dR = Vector((-sin(A35), cos(A35), 0)); UP = Vector((0, 0, 1)); nL, nR = dR, dL     # each wall faces along the other one
wallL = lambda t, z, o=0: K0+dL*t+nL*o+UP*z
wallR = lambda t, z, o=0: K0+dR*t+nR*o+UP*z

def surface_mat(name, paint, kind):
    k = N(name); B = k.b.inputs; pos = k.n('NewGeometry').outputs['Position']; k.co = pos; uv = k.n('UVMap').outputs[0]; sp = k.n('SeparateXYZ'); k.l(uv, sp.inputs[0]); big, mid, fine = k.noise(.35, 8, rough=.62), k.noise(1.6, 9, rough=.68), k.noise(11, 8, rough=.7)
    mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (2.6, 2.6, .16); k.l(pos, mp.inputs[0]); run = k.ramp(k.noise(1, 8, mp.outputs[0], .7), .50, .68)          # rain streaks
    z = k.n('SeparateXYZ'); k.l(pos, z.inputs[0]); z = z.outputs[2]; damp = k.ramp(k.math('ADD', z, k.math('MULTIPLY', mid, 3.5)), 4.2, 1.2)                       # rising damp at the foot
    if kind == 'wall':
        base = k.mix(k.ramp(big, .32, .68), (.13, .13, .135), (.27, .27, .275)); base = k.mix(k.math('MULTIPLY', k.ramp(mid, .52, .66), .5), base, (.09, .09, .092)); base = k.mix(k.math('MULTIPLY', run, .50), base, (.055, .055, .058))
        fx, fz = (k.math('ABSOLUTE', k.math('SUBTRACT', k.math('FRACT', k.math('DIVIDE', sp.outputs[i], w)), .5)) for i, w in ((0, 3.5/14), (1, 4.6/14))); seam = k.math('MAXIMUM', k.ramp(fx, .4925, .4965), k.ramp(fz, .4943, .4975))     # cast panels
        v = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value = .42; w_ = k.n('VectorMath', operation='ADD'); nz = k.n('TexNoise'); nz.inputs['Scale'].default_value = 2.2; nz.inputs['Detail'].default_value = 6; k.l(pos, nz.inputs['Vector']); sc = k.n('VectorMath', operation='SCALE'); sc.inputs['Scale'].default_value = .9; k.l(nz.outputs['Color'], sc.inputs[0]); k.l(pos, w_.inputs[0]); k.l(sc.outputs[0], w_.inputs[1]); k.l(w_.outputs[0], v.inputs['Vector'])
        crack = k.math('MULTIPLY', k.ramp(v.outputs['Distance'], .010, .001), k.ramp(big, .50, .60)); pore = k.ramp(k.noise(17, 3, rough=.4), .70, .76); cut = k.math('MAXIMUM', seam, crack); base = k.mix(k.math('MULTIPLY', k.math('MAXIMUM', cut, k.math('MULTIPLY', pore, .6)), .9), base, (.012, .012, .013)); h = k.math('SUBTRACT', 1., k.math('MAXIMUM', cut, k.math('MULTIPLY', pore, .5))); ro = .78
    else:
        base = k.mix(k.ramp(mid, .35, .68), (.10, .10, .105), (.20, .20, .21)); rust = k.math('MULTIPLY', k.ramp(fine, .50, .68), k.ramp(mid, .48, .62)); base = k.mix(rust, base, (.045, .040, .038)); h = k.math('SUBTRACT', 1., rust); ro = .46
    t = k.n('TexImage', image=bpy.data.images.load(str(AH/f'tex/{paint}.png'))); t.image.colorspace_settings.name = 'Non-Color'; t.extension = 'CLIP'; k.l(uv, t.inputs[0]); c = k.n('SeparateColor'); k.l(t.outputs[0], c.inputs[0]); r, g, b = c.outputs; tone = k.math('POWER', r, 1.9); hue = k.n('CombineColor'); [k.l(tone, hue.inputs[i]) for i in range(3)]
    cover = k.math('MULTIPLY', g, k.math('SUBTRACT', 1., k.math('MULTIPLY', run, .28))); col = k.mix(cover, base, hue.outputs[0]); col = k.mix(k.math('MULTIPLY', damp, .62), col, (.028, .028, .030)); k.l(col, B['Base Color'])
    rr_ = k.math('ADD', k.math('SUBTRACT', ro, k.math('MULTIPLY', g, .22)), k.math('MULTIPLY', fine, .16)); k.l(k.math('SUBTRACT', rr_, k.math('MULTIPLY', k.math('MAXIMUM', damp, run), .28)), B['Roughness'])
    n = k.bump(mid, .5, .12); n = k.bump(fine, .40, .035, n); n = k.bump(h, .9, .06, n); n = k.bump(b, .8, .05, n); k.l(k.bump(g, .35, .008, n), B['Normal']); M[name] = k.m
def ground():
    k = N('ground'); B = k.b.inputs; pos = k.n('NewGeometry').outputs['Position']; k.co = pos; big, mid, fine = k.noise(.24, 7, rough=.6), k.noise(1.5, 9, rough=.7), k.noise(15, 7, rough=.75)
    lvl = k.math('ADD', k.math('MULTIPLY', big, .74), k.math('MULTIPLY', mid, .26)); pud = k.ramp(lvl, .512, .490)                                                 # water stands in the low parts
    sh = k.ramp(lvl, .58, .50); v = k.n('TexVoronoi'); v.inputs['Scale'].default_value = 11; k.l(pos, v.inputs['Vector']); st = k.ramp(v.outputs['Distance'], .1, .7); c = k.mix(k.ramp(fine, .3, .7), (.030, .030, .032), (.105, .105, .108)); c = k.mix(k.math('MULTIPLY', k.ramp(mid, .55, .68), .6), c, (.15, .15, .152)); c = k.mix(k.math('MULTIPLY', sh, .72), c, (.012, .012, .013)); k.l(c, B['Base Color'])
    dry = k.math('SUBTRACT', .74, k.math('MULTIPLY', sh, .38)); inv = k.math('SUBTRACT', 1., pud); k.l(k.math('ADD', k.math('MULTIPLY', dry, inv), .018), B['Roughness']); B['Specular IOR Level'].default_value = .55; n = k.bump(k.math('MULTIPLY', st, inv), .8, .035); n = k.bump(k.math('MULTIPLY', fine, inv), .8, .05, n); n = k.bump(k.math('MULTIPLY', mid, inv), .55, .22, n); k.l(k.bump(k.noise(.9, 3), .05, .03, n), B['Normal']); M['ground'] = k.m
surface_mat('wallR', 'right', 'wall'); surface_mat('wallL', 'left', 'wall'); surface_mat('shutter', 'shutter', 'metal'); ground()
simple('rubber', (.012, .012, .013), .42, 0, .2, 40); simple('zinc', (.30, .30, .31), .38, .9, .4, 14); simple('paper', (.34, .335, .32), .55, 0, .3, 20); simple('plate', (.70, .70, .69), .40, 0, .15, 9, .2); M['tube'] = glow('tube', (1., .985, .95), 125)

def quad(name, P, mat, uv):
    o = mesh(name, P, [(0, 1, 2, 3)], mat, None, False, 2); o.data.uv_layers.new().data.foreach_set('uv', np.array(uv, float).ravel()); return o
def box(c, ax, sz, mat, bev=.02):
    """bevelled block: centre, (right, out) axes, (width, depth, height)"""
    o = mesh('Box', [(x, y, z) for z in (-.5, .5) for x, y in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat, None, False, 2); X, Y = ax
    for v in o.data.vertices: v.co = Vector((v.co.x*sz[0], v.co.y*sz[1], v.co.z*sz[2]))
    o.data.flip_normals() if X.cross(Y).z < 0 else None; o.matrix_world = Matrix((X, Y, UP)).transposed().to_4x4(); o.location = c; m = o.modifiers.new('b', 'BEVEL'); m.width = bev; m.segments = 3; return o
def cable(P, r=.035, mat='rubber'):
    P = [Vector(p) for p in P]; out = []
    for i in range(len(P)-1):
        a, b, c, d = P[max(i-1, 0)], P[i], P[i+1], P[min(i+2, len(P)-1)]
        for t in np.linspace(0, 1, 14, endpoint=False): out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return yarn('Cable', [out+[P[-1]]], r, mat, None)
def alley():
    Z = 14
    quad('WallR', [wallR(0, 0), wallR(Z, 0), wallR(Z, Z), wallR(0, Z)], 'wallR', ((0, 0), (1, 0), (1, 1), (0, 1))); quad('WallL', [wallL(Z, 0), wallL(0, 0), wallL(0, Z), wallL(Z, Z)], 'wallL', ((0, 0), (1, 0), (1, 1), (0, 1)))
    for w, m in ((wallR, 'wallR'), (wallL, 'wallL')): quad('Upper', [w(0, Z), w(Z, Z), w(Z, 28), w(0, 28)], m, ((0, 1), (1, 1), (1, 2), (0, 2)))
    f = mesh('Ground', [(-40, -20, 0), (40, -20, 0), (40, 40, 0), (-40, 40, 0)], [(0, 1, 2, 3)], 'ground', None, False, 2)
    t0, t1, h = 1.0, 10.0, 7.0; rows = [(z/42*h, .10+.055*abs(cos(z*pi/3))**.6) for z in range(43)]; v = [wallL(t, z, o) for z, o in rows for t in (t1, t0)]; o = mesh('Shutter', v, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(42)], 'shutter', None, False, 2)      # roller shutter slats
    uv = [(x, rows[j][0]/h) for i in range(42) for x, j in ((0, i), (1, i), (1, i+1), (0, i+1))]; o.data.uv_layers.new().data.foreach_set('uv', np.array(uv).ravel())
    for t in (t0-.12, t1+.12): box(wallL(t, h/2, .14), (dL, nL), (.26, .30, h+.1), 'zinc')
    box(wallL((t0+t1)/2, h+.35, .32), (dL, nL), (t1-t0+.6, .66, .78), 'zinc', .05)
    # tube light and its fitting
    a, b, z = 3.4, 7.7, 11.65; box(wallR((a+b)/2, z+.17, .15), (dR, nR), (b-a+.3, .26, .20), 'zinc', .04); yarn('Tube', [[wallR(a+(b-a)*i/8, z, .34) for i in range(9)]], .075, 'tube', None).visible_shadow = False
    for t in (a-.06, b+.06): box(wallR(t, z+.02, .30), (dR, nR), (.16, .22, .34), 'plate', .04)
    cable([wallR(b+.1, z+.2, .12), wallR(b+.8, z+.5, .10), wallR(b+1.3, z+2.4, .1), wallR(b+1.4, 26, .1)], .045); cable([wallR(a-.1, z+.2, .12), wallR(1.6, z+.7, .3), wallL(.6, z+.3, .3), wallL(3.4, z+1.2, .3), wallL(9, z+.4, .3)], .045)
    for i in range(3): cable([wallL(12, 13.2+i*.5, .4), wallL(5, 12.3+i*.75, 1.2+i*.6), wallR(4+i*1.4, 14.3+i*.7, .2)], .03+.012*i)
    # drain pipe in the corner, brackets, conduit, switch box
    p = K0+(dL+dR)*.42; yarn('Pipe', [[p+UP*q for q in (0.25, 9, 27)]], .24, 'zinc', None)
    for q in (1.1, 5.6, 10.1): yarn('Collar', [[p+UP*(q-.13), p+UP*(q+.13)]], .285, 'zinc', None)
    yarn('Conduit', [[wallR(9.6, q, .08) for q in (5.7, 9, 27)]], .065, 'zinc', None); box(wallR(9.6, 5.35, .16), (dR, nR), (.62, .30, .82), 'zinc', .05)
    # steel sign under the stencil
    sc, sz = wallR(6.75, 6.02, .10), (3.9, .07, .98); box(sc, (dR, nR), sz, 'plate', .03); q0 = Matrix((dR, UP, nR)).transposed().to_quaternion()
    for t in (-1.82, 1.82):
        for u in (-.36, .36): ball(None, [sc+dR*t+UP*u+nR*.04], .035, 'zinc')
    def sign(txt, x, u, size, font='impact.ttf'):
        d = bpy.data.curves.new('S', 'FONT'); d.body = txt; d.font = bpy.data.fonts.load('C:/Windows/Fonts/'+font); d.size = size; d.align_y = 'CENTER'; d.extrude = .004; o = bpy.data.objects.new('S', d); COL.objects.link(o); d.materials.append(M['enamel']); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q0; o.location = sc+dR*x+UP*u+nR*.042
    sign('MOON GATE', -1.68, .10, .52); sign('LAST TRAIN 03:33', -1.66, -.28, .21, 'arialbd.ttf'); yarn('Arrow', [[sc+dR*x+UP*u+nR*.045 for x, u in P] for P in (((.75, -.24), (1.45, .22)), ((1.0, .24), (1.47, .24), (1.47, -.18)))], .045, 'enamel', None)
    # litter: posters fallen on the floor, flakes in the air
    q = random.Random(12)
    for i in range(46):
        w = q.uniform(.08, .30); x, y = q.uniform(-6, 7), q.uniform(-7.5, 6.5)
        if abs(x) < 2.6 and abs(y) < 1.6: continue
        c, n = [], 6; r = q.uniform(0, 6)
        for j in range(n+1):
            for m in range(n+1): a_, b_ = (j/n-.5)*w*1.4, (m/n-.5)*w; c.append((x+a_*cos(r)-b_*sin(r), y+a_*sin(r)+b_*cos(r), .010+.07*w*(1+fbm((a_*2.2+i, b_*2.2, 0), 2))+max(0, a_/w-.25)**2*.5*w))
        mesh('Scrap', c, [(j*7+m, j*7+m+1, j*7+m+8, j*7+m+7) for j in range(n) for m in range(n)], 'paper', None, True, 2)
    for i in range(70):
        s = q.uniform(.014, .055); p = Vector((q.uniform(-5, 6), q.uniform(-6, 11), q.uniform(.6, 13)))
        if abs(p.x) < 2.7 and p.z < 7.4 and p.y > -1: continue
        o = mesh('Flake', [(-s, -s*.6, 0), (s, -s*.5, s*.3), (s*.8, s*.6, 0), (-s*.7, s*.5, s*.4)], [(0, 1, 2, 3)], 'paper', None, False, 2); o.location = p; o.rotation_euler = [q.uniform(0, 6) for _ in range(3)]
def held(V):
    """heavy chain: wound round the raised wrist, over the fist, down to the floor and out past the lens"""
    m = V.J['Arm_L'].matrix_world; C = [m @ Vector((*rr(u % 1, .60, .61, 7.), -1.86-.17*u/1.0)) for u in np.linspace(.1, 2.62, 260)]; e = C[-1]; fl = .080; P = list(C); top = e+Vector((0, .10, -.05))
    for t in np.linspace(0, 1, 120)[1:]: P.append(top.lerp(Vector((top.x+.05, top.y+.45, fl)), t)+Vector((0, .22*sin(pi*t)**1.5*(1-t), 0)))
    x0, y0 = P[-1].x, P[-1].y
    for t in np.linspace(0, 1, 260)[1:]: P.append(Vector((x0-8.6*t+.25*sin(t*11), y0+1.25*sin(pi*min(1, t*1.25))+1.6*t+.22*sin(t*9), fl+.02*sin(t*60))))
    links(np.array([tuple(p) for p in P]), .115, None, 'Heavy')
def lights():
    w = S.world.node_tree.nodes['Background']
    for l in list(w.inputs[0].links): S.world.node_tree.links.remove(l)
    w.inputs[0].default_value = (.5, .54, .60, 1); w.inputs[1].default_value = .010; T = Vector((0, 0, 3.6))
    N_ = [o for o in bpy.data.objects if o.name.startswith(('Wall', 'Upper', 'Shutter', 'Box', 'Ground', 'Pipe'))]; g = bpy.data.collections.new('Walls'); [g.objects.link(o) for o in N_]
    def only_veil(o):                                                        # small beauty lights that do not flatten the walls
        o.light_linking.receiver_collection = g; [setattr(x.light_linking, 'link_state', 'EXCLUDE') for x in g.collection_objects]
    only_veil(lamp('Fill', 'AREA', (5.5, 11, 8.5), (.93, .96, 1), 620, 3.2, T+UP)); only_veil(lamp('Low', 'AREA', (-5, 11, 1.6), (.93, .96, 1), 110, 3, (0, 0, 2.2))); only_veil(lamp('RimL', 'AREA', (6.4, -3.4, 7.2), (.95, .97, 1), 900, 1.1, T, sy=3)); only_veil(lamp('RimR', 'AREA', (-2.6, -1.3, 9.3), (.95, .97, 1), 700, 1.2, T+UP, sy=2.5))
    lamp('Street', 'AREA', (8, 6, 12), (.93, .96, 1), 330, 2.0, wallL(4.2, 4.2)); lamp('StreetR', 'AREA', (4.5, 9, 7), (.93, .96, 1), 210, 1.6, wallR(7.5, 4.2))
    dry = bpy.data.collections.new('Dry'); [dry.objects.link(o) for o in N_ if not o.name.startswith('Ground')]; wet = lamp('Wet', 'AREA', (-.2, -6.6, 7.6), (.95, .97, 1), 620, 1.4, (-.6, 4, 0), sy=2.6); wet.light_linking.receiver_collection = dry; [setattr(x.light_linking, 'link_state', 'EXCLUDE') for x in dry.collection_objects]

if __name__ == '__main__':
    pos, to, fov = (-.7, 13.4, 2.3), (-.12, 0, 4.22), 45.; d = Vector(to)-Vector(pos); f0 = d.normalized(); pitch = np.degrees(np.arcsin(f0.z)); yaw = np.degrees(np.arctan2(-f0.x, -f0.y))
    SHOTS[38] = dict(name='alley', cam=dict(pos=pos, pitch=pitch, yaw=yaw, roll=-3.5, fov=fov), yaw=158, z=0, wind=.18, core=0, pose=dict(L=(6, 8), R=(36, 11), legs=(4, 5), head=3, lean=0, twist=(0, 0, 6)), res=(1440, 2160), T=17.6, moon=(24, 28, 5), power=(), rise=0, focus=12.7, fstop=.38)
    for c in (bpy.data.objects, bpy.data.lights, bpy.data.cameras, bpy.data.curves):
        for x in list(c): c.remove(x)
    cfg = dict(SHOTS[38], n=38, s=0, T=17.6); V = Veil(cfg); wear(V, 'C'); cam = Camera(); V.update(cfg); cam.update(cfg); V.J['Head'].rotation_quaternion = Euler((radians(4), 0, radians(12))).to_quaternion(); V.flutter(cfg); bpy.context.view_layer.update(); groom(V, 'C'); alley(); held(V); lights(); bpy.context.view_layer.update()
    S.render.filepath = f'{OUT}/alley.exr'; bpy.ops.render.render(write_still=True); print('DONE alley', flush=True)
