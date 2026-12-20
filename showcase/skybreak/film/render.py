"""Blender pass. blender -b --factory-startup --python render.py -- OUTDIR SCALE SAMPLES SHOT...
Runs on MOONFALL's scene.py and rig.py, so Veil is the same shipped Veil.glb with the same bands and thread."""
import sys
from pathlib import Path
ME = Path(__file__).resolve().parent; sys.path.insert(0, str(ME)); import flight
src = (flight.MF/'scene.py'); __file__ = str(src)
exec(compile(src.read_text(encoding='utf8').split('for w in WANT:')[0].replace(*(("c.device = 'GPU'", "c.device = 'CPU'") if __import__('os').environ.get('CPU') else ('', ''))).replace(*(("c.denoiser = 'OPTIX'", "c.denoiser = 'OPENIMAGEDENOISE'") if __import__('os').environ.get('CPU') else ('', ''))), 'scene.py', 'exec'))
from flight import at, vec, travel, FLY, REF, DUR

class Flyer(Veil):
    def pose(s, cfg):
        P, J = cfg['pose'], s.J
        M3 = Matrix.Rotation(radians(cfg['heading']), 4, 'Z') @ Matrix.Rotation(radians(90-cfg['climb']), 4, 'X') @ Matrix.Rotation(radians(cfg['bank']), 4, 'Z')
        s.rig.matrix_world = M3 @ Matrix.Translation((0, 0, -3.2))
        for p in PIV: J[p].location = s.rest[p]; J[p].rotation_quaternion = (1, 0, 0, 0)
        def turn(name, *deg): J[name].rotation_quaternion = Euler([radians(d) for d in deg]).to_quaternion()
        turn('Head', P['head'], 0, 0); turn('Torso', *P.get('twist', (0, 0, 0))); k = P.get('kick', (0, 0))
        for node, key_, g in (('Arm_R', 'L', 1), ('Arm_L', 'R', -1)): turn(node, -P[key_][0], -g*P[key_][1], 0)
        turn('Leg_R', k[0], -P['legs'][0], 0); turn('Leg_L', k[1], P['legs'][1], 0)
    def flutter(s, cfg):
        """slipstream: loose cloth is pulled straight back along the body and whips at the tips"""
        T = cfg['T']*26
        for i, (o, p, Ri, t0) in enumerate(s.cloth):
            x, y, z = p.T; d = np.maximum(0, -z); a = np.minimum(1.5, d/1.6)**1.4
            q = np.stack([x+a*(.30*np.sin(3.1*d-T+i)+.07*np.sin(7.3*d-T*1.7)), y+(cfg['cl'] if 'cl' in cfg else -1 if 'dir' in cfg and not cfg.get('fwd') else 1)*a*(.62+.34*np.sin(3.7*d-T*1.1+1+x)+.09*np.sin(9*d-T*2)), z-.10*a], -1)
            o.data.vertices.foreach_set('co', ((q-t0)@Ri.T).ravel()); o.data.update()

def daylight(cfg):
    L = Vector(vec(*cfg['sun'])); lamp('Sun', 'SUN', (0, 0, 60), (1, .925, .82), 6.2, .010, Vector((0, 0, 60))-L*10)
    c = basis(cfg['cam']); back = Vector(c[2])*9+Vector(c[0])*5+Vector(c[1])*7            # bright cloud behind him wraps round the edges
    lamp('Wrap', 'AREA', back, (1, .95, .88), 1500, 5, (0, 0, 0)); lamp('WrapL', 'AREA', Vector(c[2])*8-Vector(c[0])*9+Vector(c[1])*1, (.72, .84, 1), 900, 5, (0, 0, 0))
    t = S.world.node_tree; r = next(n for n in t.nodes if n.type == 'VALTORGB').color_ramp; e = r.elements
    e[0].color = (.16, .24, .33, 1); e[1].color = (.42, .50, .60, 1); e[2].color = (.22, .36, .62, 1)
    t.nodes['Background'].inputs[1].default_value = .95

def lava():
    """Scorched iron-rock with melt showing through the cracks."""
    k = N('Meteor'); co = k.coord(); B = k.b.inputs; big = k.noise(2.2, 10, rough=.68)
    w = k.n('VectorMath', operation='ADD'); sc = k.n('VectorMath', operation='SCALE'); sc.inputs['Scale'].default_value = .28; z = k.n('TexNoise'); z.inputs['Scale'].default_value = 4; z.inputs['Detail'].default_value = 6
    k.l(co, z.inputs['Vector']); k.l(z.outputs['Color'], sc.inputs[0]); k.l(co, w.inputs[0]); k.l(sc.outputs[0], w.inputs[1]); hot = None
    for s_, wd, g in ((2.6, .055, 1.), (7.5, .040, .6)):
        v = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value = s_; k.l(w.outputs[0], v.inputs['Vector'])
        h = k.math('MULTIPLY', k.ramp(v.outputs['Distance'], wd, 0), g); hot = h if hot is None else k.math('ADD', hot, h)
    hot = k.math('MULTIPLY', hot, k.ramp(k.noise(1.7, 6, rough=.62), .47, .66)); k.l(k.mix(k.ramp(big, .35, .7), (.006, .005, .005), (.050, .040, .034)), B['Base Color']); B['Roughness'].default_value = .85
    k.l(k.mix(k.ramp(hot, .15, .9), (1, .10, .008), (1, .50, .12)), B['Emission Color']); k.l(k.math('MULTIPLY', hot, 8), B['Emission Strength']); k.l(k.bump(k.noise(9, 9, rough=.7), .9, .06, k.bump(big, .8, .18)), B['Normal']); return k.m
M['lava'] = lava()
def meteor(cfg):
    import bmesh
    made = []; c, r = Vector(cfg['M']), FLY[cfg['n']-100]['Mr']; d = Vector(cfg['Md']).normalized()
    if not cfg.get('burst'):
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=7, radius=1)
        for v in bm.verts:
            p = v.co.copy(); v.co = p*(1+.34*fbm(p*1.2, 3)+.17*(1-2*abs(fbm(p*2.6+Vector((5, 1, 2)), 4)))+.05*fbm(p*8, 4))
        m = bpy.data.meshes.new('Meteor'); bm.to_mesh(m); bm.free(); m.polygons.foreach_set('use_smooth', [True]*len(m.polygons)); o = obj('Meteor', m, 'lava', None, 3); made.append(o); o.location = c; o.scale = (r,)*3
    else:                                                          # blown open around his path
        q = random.Random(5)
        for i in range(150):
            a, b = q.uniform(0, 2*pi), q.uniform(.35, 1.); s_ = q.choice((.3, .5, .8, 1.3, 2.4, 4.2, 5.5)); t = q.uniform(-1, 1.5)
            x = Vector((cos(a), 0, sin(a)))*r*b*(1.15+.35*t); p = c+x+Vector((0, r*t, -.3*r*t))
            if Vector((p.x, 0, p.z)).length < 5.5+1.6*s_: continue
            o = obj('Shard', shardmesh((1.2, 1, .9), 300+i, 12), 'lava', None, 3); o.location = p; o.scale = (s_,)*3; o['r'] = list(p-c)+[q.uniform(0, 6) for _ in range(3)]+[q.uniform(-3, 3)/max(1, s_*.7) for _ in range(3)]; made.append(o)
    to = (c-Vector((0, 0, 0))).normalized(); lamp('Fire', 'AREA', to*16, (1, .42, .13), 5200, 9, (0, 0, 0)); lamp('FireRim', 'AREA', to*9+Vector((6, -2, 2)), (1, .50, .20), 900, 3, (0, 0, 0)); return made
class Chains:
    """Six power chains, three a palm. They lash out, bite the meteor, then snap dead straight. Links swell towards the far end so the weight reads."""
    def __init__(s, V):
        s.V, s.N, s.sig = V, 150, []; A_, B_ = np.meshgrid(np.arange(14)*2*pi/14, np.arange(8)*2*pi/8, indexing='ij'); s.link = np.stack([np.cos(A_)*.60*(1+.36*np.cos(B_)), .30*np.sin(B_), np.sin(A_)*(1+.25*np.cos(B_))], -1).reshape(-1, 3)
        for a in ('Arm_L', 'Arm_R'): e = seal(1.15, V.J[a], 'Sigil'+a); e.location = (0, 0, -2.45); s.sig.append(e)
        F = np.array([(i*8+k, i*8+(k+1) % 8, ((i+1) % 14)*8+(k+1) % 8, ((i+1) % 14)*8+k) for i in range(14) for k in range(8)]); f = (F[None]+np.arange(s.N*6)[:, None, None]*112).reshape(-1, 4)
        s.o = mesh('Chains', np.zeros((112*s.N*6, 3)), f, 'chain', None, True, 4)
    def update(s, cfg):
        bpy.context.view_layer.update(); C, r, go, t, T = np.array(cfg['M']), cfg['Mr'], cfg['snare'], cfg['taut'], cfg.get('ct', cfg['s']); VV = []
        for i, a in enumerate(('Arm_L', 'Arm_R')):
            s.sig[i].rotation_euler = (pi/2, 0, T*(1.6 if i else -1.6)); s.sig[i].scale = (max(.01, min(1, T*6)),)*3; P0 = np.array(s.V.J[a].matrix_world @ Vector((0, 0, -2.3))); sd = -1 if i == 0 else 1
            for m, (ex, ez) in enumerate(((.50, .55), (.74, -.02), (.42, -.56))):
                D = (C+np.array([sd*ex, .52, ez])*r-P0)*max(.02, min(1, go*(1.12-.06*m))); L = np.linalg.norm(D); u = np.linspace(0, 1, 900)[:, None]; w = np.sin(u*pi); ph = i*1.7+m*2.1
                path = P0+D*u+w*(1-t)*L*(.07*np.sin(u*7-T*15+ph)*np.array([1, .1, .5])+.03*np.sin(u*17-T*22+ph)*np.array([.3, 0, 1]))+w*t*.10*np.sin(u*30-T*80)*np.array([1, 0, 1])*(.25+np.exp(-max(0, T-.8)*4))
                g = np.cumsum(.30+.62*np.linspace(0, 1, s.N)); ds = (g-g[0])/(g[-1]-g[0]); sz = np.gradient(ds)*L/1.42*min(1, go*8); at_ = lambda v: np.stack([np.interp(v, u[:, 0], path[:, j]) for j in range(3)], 1)
                pp, tt = at_(ds), at_(np.minimum(1, ds+.003))-at_(np.maximum(0, ds-.003)); tt /= np.linalg.norm(tt, axis=1)[:, None]+1e-9; a1 = np.cross(tt, [0, .3, 1]); a1 /= np.linalg.norm(a1, axis=1)[:, None]+1e-9; a2 = np.cross(tt, a1); al = (np.arange(s.N) % 2)[:, None]*pi/2
                X = a1*np.cos(al)+a2*np.sin(al); Y = np.cross(tt, X); q = s.link[None]*sz[:, None, None]; VV.append((pp[:, None]+q[..., 0:1]*X[:, None]+q[..., 1:2]*Y[:, None]+q[..., 2:3]*tt[:, None]).reshape(-1, 3))
        s.o.data.vertices.foreach_set('co', np.concatenate(VV).ravel()); s.o.data.update()

for w in WANT:
    part = w.replace('@', ':').split(':'); n = int(part[0]); anim = ':' in w; ref = at(n, REF[n]); t = float(part[1]) if '@' in w else REF[n]
    for c in (bpy.data.objects, bpy.data.actions, bpy.data.lights, bpy.data.cameras, bpy.data.curves):
        for x in list(c): c.remove(x)
    SHOTS[ref['n']] = ref; V = Flyer(ref); V.rig.rotation_mode = 'QUATERNION'; daylight(ref); cam_ = Camera(); Ch = Chains(V) if ref.get('chains') else None; S.cycles.filter_width = 1.3
    if ref['storm']:
        bpy.data.objects['Sun'].data.energy = .9; S.world.node_tree.nodes['Background'].inputs[1].default_value = .16; lamp('Bolt', 'AREA', (-7, -8, 4), (.62, .76, 1), 4200, 2, (0, 0, 0)); lamp('BoltKey', 'AREA', (6, 8, 5), (.66, .80, 1), 420, 3, (0, 0, 0)); lamp('BoltSide', 'AREA', (-9, 3, 1), (.70, .82, 1), 2600, 1.5, (0, 0, 0))
    if n == 4: lamp('Key', 'AREA', Vector((9, 10, -9)), (1, .95, .88), 1400, 5, (0, 0, 0))
    if n == 5 or n > 20: lamp('Key', 'AREA', Vector((2, 10, -5)), (.90, .95, 1), 620, 4, (0, 0, 0))
    if n in (60, 90):
        lamp('LBlue', 'AREA', Vector((5, 9, 6)), (.16, .28, 1), 2600, 5, (0, 0, 0)); lamp('LGold', 'AREA', Vector((5, 9, 6)), (1, .52, .20), 2600, 5, (0, 0, 0)); lamp('LFront', 'AREA', Vector((0, -13, 3)), (.80, .90, 1), 7000, 7, (0, 0, 0)); lamp('LFill', 'AREA', Vector((-5, 11, 3)), (.86, .93, 1), 560, 5, (0, 0, 0))
    if n == 70:
        lamp('LFill', 'AREA', Vector((-6, 10, 4)), (.62, .78, 1), 1500, 4, (0, 0, 0)); lamp('LRim', 'AREA', Vector((7, 1, 7)), (.45, .70, 1), 2600, 3, (0, 0, 0)); lamp('LRim2', 'AREA', Vector((-7, -1, 5)), (1, .55, .22), 1800, 3, (0, 0, 0))
    if n == 12: lamp('Key', 'AREA', Vector((5, 8, -3)), (.85, .92, 1), 620, 4, (0, 0, 1.5))
    if n in (2, 3): lamp('Key', 'AREA', Vector((-7, 7, 8)), (1, .95, .88), 900, 4, (0, 0, 0))
    if n in (1, 13) : lamp('Key', 'AREA', Vector((5, 6, 9)), (.80, .89, 1), 260, 5, (0, 0, 0))
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.visible_camera = False
    ROCK = meteor(ref) if ref['fire'] else []; E0 = {o: o.data.energy for o in bpy.data.objects if o.type == 'LIGHT' and o.name != 'Core'}; last = [None]
    def live(cfg):
        V.update(cfg); q = V.rig.rotation_quaternion.copy()
        if last[0] and q.dot(last[0]) < 0: q.negate()
        V.rig.rotation_quaternion = q; last[0] = q; cam_.update(cfg)
        if 'track' in cfg: bpy.context.view_layer.update(); cam_.o.location = V.rig.matrix_world.translation*0+V.J[cfg['track'][0]].matrix_world @ Vector(cfg['track'][1])+Vector(cfg['cam']['pos'])
        for o in ROCK:
            if o.name.startswith('Meteor'): o.location = cfg['M']; o.rotation_euler = (cfg['spin']*.6, cfg['spin'], 0)
            else:
                r = o['r']; p = Vector(r[:3]); o.location = Vector(cfg['M'])+p*(cfg['blow']/1.18); o.rotation_euler = [r[3+i]+r[6+i]*cfg['s'] for i in range(3)]
    def settle(cfg, tag):
        V.power(cfg); cam_.lens(cfg); V.flutter(cfg); l = cfg.get('bolt', 0)
        if Ch: Ch.update(cfg)
        for o, e in E0.items():
            k = o.name.split('.')[0]; o.data.energy = e*(cfg['lamps'][k] if k in cfg.get('lamps', {}) else (.22+1.6*l) if k in ('Bolt', 'BoltKey') else (.04+2.2*l) if k == 'BoltSide' else cfg['fire']*(1+.14*sin(cfg['s']*23)+.1*sin(cfg['s']*37)) if k.startswith('Fire') else 1)
        bpy.context.view_layer.update(); Path(OUT, tag+'.json').write_text(str([list(cam_.o.matrix_world.translation)]+[list(V.J[j].matrix_world @ Vector(v)) for j, v in (('Torso', (0, -.92, .237)), ('Arm_R', (0, 0, -1.4)), ('Arm_L', (0, 0, -1.9)))]))
        S.render.filepath = f'{OUT}/{tag}.exr'; bpy.ops.render.render(write_still=True); print('DONE', tag, flush=True)
    if not anim: S.render.use_motion_blur = False; live(at(n, t)); settle(at(n, t), f'{n:02}'); continue
    lo, hi, step = int(part[2]), min(int(part[3]), round(DUR[n]*FPS)), int(part[1]); mv = V.moving+[cam_.o]+ROCK
    bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'; S.render.image_settings.color_depth = '16'; S.render.use_motion_blur = True; S.render.motion_blur_shutter = .5; last[0] = None
    for f in range(lo-1, hi+1):
        live(at(n, f/FPS))
        for o in mv: key(o, f)
    for f in range(lo, hi, step): S.frame_set(f); settle(at(n, f/FPS), f'{n:02}_{f:03}')
