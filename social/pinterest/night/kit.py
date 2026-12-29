"""Shared kit for the poster set: sculpting by distance fields, tubes, scales, blocky bodies, materials, lights, camera, render.
A scene file starts with: exec(open(kit).read()) and ends with shoot(). Usage: poster.sh NAME SCALE SAMPLES [EV]"""
import bpy, sys, os, random, math, time
import numpy as np
from math import pi, sin, cos, tan, radians as D
from pathlib import Path
from mathutils import Vector as V, Matrix, Euler, Quaternion, noise
A = sys.argv[sys.argv.index('--')+1:]; OUT, SCALE, SAMPLES = A[0], float(A[1]), int(A[2])
ROOT = Path(A[3]);
import ctypes; k32 = ctypes.windll.kernel32; k32.GetCurrentProcess.restype = ctypes.c_void_p; k32.SetPriorityClass(ctypes.c_void_p(k32.GetCurrentProcess()), 0x4000)   # the film render goes first
src = (ROOT.parent/'figure/scene.py').read_text(encoding='utf8')
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; COL = S.collection; M = {}
Vector = V; exec(src[src.index('class N:'):src.index('def glow(')])
def rnd(s): return random.Random(s)

# ------------------------------------------------------------ materials
def pbr(name, c, r=.5, m=0., spec=.5, coat=0., sub=0., sheen=0.):
    k = N(name); B = k.b.inputs; B['Base Color'].default_value = (*c, 1); B['Roughness'].default_value = r; B['Metallic'].default_value = m; B['Specular IOR Level'].default_value = spec; B['Coat Weight'].default_value = coat; B['Coat Roughness'].default_value = .08; B['Subsurface Weight'].default_value = sub; B['Sheen Weight'].default_value = sheen; M[name] = k.m; return k
def emit(name, c, e):
    k = N(name); x = k.n('Emission'); x.inputs[0].default_value = (*c, 1); x.inputs[1].default_value = e; k.l(x.outputs[0], k.out.inputs[0]); M[name] = k.m; return k
def cavity(k, d=.05, lo=.45, hi=.95):
    n = k.n('AmbientOcclusion'); n.samples = 6; n.inputs['Distance'].default_value = d; return k.math('SUBTRACT', 1, k.ramp(n.outputs['AO'], lo, hi))
def metal(name, c, dark=(.012, .011, .010), r=.30, scale=1., wear=.5, hammer=.25, rust=None, edge=.012, tone=None):
    """forged metal: soot in the cavities, bright worn corners, scratches, hammer marks"""
    k = pbr(name, c, r, 1.); B = k.b.inputs; a = k.noise(2.2*scale, 8, rough=.68); f = k.noise(26*scale, 6, rough=.72)
    mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (90*scale, 7*scale, 22*scale); mp.inputs['Rotation'].default_value = (.4, .7, .3); k.l(k.coord(), mp.inputs[0]); sc = k.noise(1, 4, mp.outputs[0], .7)
    cv = cavity(k, .10/scale); col = k.mix(k.math('MULTIPLY', k.ramp(a, .40, .66), .55), c, tuple(x*.42 for x in c)); col = k.mix(k.math('MULTIPLY', cv, .92), col, dark)
    if rust: col = k.mix(k.math('MULTIPLY', k.ramp(k.noise(3.4*scale, 9, rough=.74), .52, .62), .85), col, rust)
    e = k.math('MULTIPLY', k.edge(edge), k.ramp(f, .30, .55)); col = k.mix(k.math('MULTIPLY', e, wear), col, tone or tuple(min(1, x*1.6+.12) for x in c)); k.l(col, B['Base Color'])
    rr_ = k.math('ADD', r-.08, k.math('MULTIPLY', k.ramp(a, .35, .70), .26)); rr_ = k.math('ADD', rr_, k.math('MULTIPLY', cv, .3)); rr_ = k.math('ADD', rr_, k.math('MULTIPLY', k.ramp(sc, .55, .75), .12)); k.l(rr_, B['Roughness'])
    k.l(k.bump(sc, .10, .004/scale, k.bump(f, .16, .008/scale, k.bump(k.noise(6.5*scale, 2), hammer, .03/scale))), B['Normal']); return k
def cloth(name, c, c2=None, weave=70., r=.88, dirt=.5, sheen=.3):
    k = pbr(name, c, r, 0, .25, sheen=sheen); B = k.b.inputs; w1 = k.n('TexWave', wave_type='BANDS', bands_direction='X'); w2 = k.n('TexWave', wave_type='BANDS', bands_direction='Z')
    for w in (w1, w2): w.inputs['Scale'].default_value = weave; w.inputs['Distortion'].default_value = 1.2; k.l(k.coord(), w.inputs['Vector'])
    h = k.math('ADD', w1.outputs['Fac'], w2.outputs['Fac']); a = k.noise(1.8, 8, rough=.66); col = k.mix(k.math('MULTIPLY', k.ramp(a, .36, .68), dirt), c, c2 or tuple(x*.35 for x in c)); col = k.mix(k.math('MULTIPLY', cavity(k, .15), .8), col, tuple(x*.18 for x in c)); k.l(col, B['Base Color'])
    k.l(k.bump(h, .22, .006, k.bump(k.noise(5, 6), .3, .03)), B['Normal']); return k
def stone(name, c, c2, scale=1., snow=None, r=.85, bump=.8, lo=.25):
    k = pbr(name, c, r, 0, .35); B = k.b.inputs; a, b = k.noise(.8*scale, 11, rough=.62), k.noise(5*scale, 10, rough=.7); col = k.mix(k.ramp(a, .32, .68), c, c2); col = k.mix(k.math('MULTIPLY', cavity(k, .35/scale), .75), col, tuple(x*.25 for x in c))
    vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = 1.3*scale; wv = k.n('VectorMath', operation='ADD'); nn = k.n('TexNoise'); nn.inputs['Scale'].default_value = 2*scale; k.l(k.coord(), nn.inputs['Vector']); k.l(k.co, wv.inputs[0]); k.l(nn.outputs['Color'], wv.inputs[1]); k.l(wv.outputs[0], vo.inputs['Vector']); crack = k.ramp(vo.outputs['Distance'], .0, .035)
    if snow:
        g = k.n('NewGeometry'); sp = k.n('SeparateXYZ'); k.l(g.outputs['Normal'], sp.inputs[0]); s = k.ramp(k.math('ADD', sp.outputs[2], k.math('MULTIPLY', k.math('SUBTRACT', b, .5), .9)), lo, lo+.25); col = k.mix(s, col, snow)
    k.l(col, B['Base Color']); k.l(k.bump(b, bump*.7, .10/scale, k.bump(a, bump, .5/scale, k.bump(crack, bump*.8, .08/scale))), B['Normal']); return k

# ------------------------------------------------------------ geometry
def link(name, d, mat=None, parent=None):
    o = bpy.data.objects.new(name, d); COL.objects.link(o); o.parent = parent
    if mat and d is not None: d.materials.append(M[mat] if isinstance(mat, str) else mat)
    return o
def empty(name, loc=(0, 0, 0), rot=(0, 0, 0), parent=None):
    o = link(name, None, None, parent); o.location = loc; o.rotation_euler = [D(a) for a in rot]; return o
def mesh(name, v, f, mat, parent=None, smooth=True):
    """v (n,3) array, f (m,3|4) array or list of tuples; fast path for arrays"""
    m = bpy.data.meshes.new(name); v = np.asarray(v, 'f4')
    if isinstance(f, np.ndarray):
        m.vertices.add(len(v)); m.vertices.foreach_set('co', v.ravel()); n = f.shape[1]; m.loops.add(f.size); m.loops.foreach_set('vertex_index', f.astype('i4').ravel()); m.polygons.add(len(f)); m.polygons.foreach_set('loop_start', np.arange(0, f.size, n, dtype='i4')); m.update(calc_edges=True); m.validate()
    else: m.from_pydata([tuple(p) for p in v.tolist()], [], [tuple(int(i) for i in q) for q in f]); m.update()
    m.polygons.foreach_set('use_smooth', [bool(smooth)]*len(m.polygons)); return link(name, m, mat, parent)
def rot(ax, deg): return np.array(Matrix.Rotation(D(deg), 3, ax), 'f4')
def fnoise(P, scale, seed=0, oct=3):
    """cheap vectorised value noise, about -1..1"""
    out = 0; amp = 1.; tot = 0
    for o in range(oct):
        Q = P*scale*2**o+seed*17.3+o*5.1; I = np.floor(Q).astype('i8'); F = (Q-I).astype('f4'); F = F*F*(3-2*F); r = 0
        for dx in (0, 1):
            for dy in (0, 1):
                for dz in (0, 1):
                    h = ((I[..., 0]+dx)*374761393+(I[..., 1]+dy)*668265263+(I[..., 2]+dz)*2147483647+seed*974711) & 0xffffffff; h = (h ^ (h >> 13))*1274126177 & 0xffffffff; h = ((h ^ (h >> 16)) & 0xffff)/65535.
                    r = r+h.astype('f4')*((F[..., 0] if dx else 1-F[..., 0])*(F[..., 1] if dy else 1-F[..., 1])*(F[..., 2] if dz else 1-F[..., 2]))
        out = out+amp*(r*2-1); tot += amp; amp *= .5
    return out/tot
def su(a, b, k=.1): h = np.clip(.5+.5*(b-a)/k, 0, 1); return b+(a-b)*h-k*h*(1-h)       # smooth join
def sd(a, b, k=.1): return -su(-a, b, k)                                                 # a without b
def ell(P, c, r, R=None):
    q = P-np.asarray(c, 'f4'); q = q@R if R is not None else q; r = np.asarray(r, 'f4'); k0 = np.linalg.norm(q/r, axis=-1); k1 = np.linalg.norm(q/(r*r), axis=-1); return k0*(k0-1)/(k1+1e-6)
def box(P, c, h, r=.05, R=None):
    q = P-np.asarray(c, 'f4'); q = np.abs(q@R if R is not None else q)-np.asarray(h, 'f4')+r; return np.linalg.norm(np.maximum(q, 0), axis=-1)+np.minimum(q.max(-1), 0)-r
def cap(P, a, b, ra, rb=None):
    a, b = np.asarray(a, 'f4'), np.asarray(b, 'f4'); rb = ra if rb is None else rb; pa, ba = P-a, b-a; h = np.clip(pa@ba/(ba@ba), 0, 1); return np.linalg.norm(pa-h[..., None]*ba, axis=-1)-(ra+(rb-ra)*h)
def path(P, pts, k=.06):
    """tapered chain of (point, radius)"""
    d = None
    for (a, ra), (b, rb) in zip(pts, pts[1:]): c = cap(P, a, b, ra, rb); d = c if d is None else su(d, c, k)
    return d
def sculpt(name, f, lo, hi, step, mat, parent=None, sym=False, smooth=True):
    """distance function to quad mesh by OpenVDB. Evaluated in slabs to keep memory low"""
    import openvdb
    lo, hi = np.asarray(lo, 'f4'), np.asarray(hi, 'f4'); n = np.ceil((hi-lo)/step).astype(int)+1; arr = np.empty(n, 'f4'); ax = [lo[i]+np.arange(n[i])*step for i in range(3)]
    for i in range(0, n[0], 24):
        P = np.stack(np.meshgrid(ax[0][i:i+24], ax[1], ax[2], indexing='ij'), -1).astype('f4')
        if sym: P[..., 0] = np.abs(P[..., 0])
        arr[i:i+24] = f(P)
    w = 4*step; g = openvdb.FloatGrid(w); g.copyFromArray(np.clip(arr, -w, w), tolerance=0); v, q = g.convertToQuads(0.); del arr
    return mesh(name, v*step+lo, q.astype('i4'), mat, parent, smooth)
def frames(C):
    """parallel frames along a polyline: tangent, normal, binormal"""
    C = np.asarray(C, 'f4'); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]+1e-9; Nn = np.empty_like(C); u = np.array([0, -1, 0], 'f4'); 
    if abs(T[0]@u) > .95: u = np.array([1, 0, 0], 'f4')
    for i, t in enumerate(T): u = u-t*(u@t); u /= np.linalg.norm(u)+1e-9; Nn[i] = u
    return T, Nn, np.cross(T, Nn)
def spline(P, n):
    """smooth curve through control rows of any width, evenly spaced on the first 3 columns"""
    from numpy.linalg import norm
    P = np.asarray(P, 'f8'); Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(1, len(Q)-2):
        a, b, c, d = Q[i-1:i+3]
        for t in np.linspace(0, 1, 60, endpoint=False): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o = np.array(o+[P[-1]]); s = np.r_[0, np.cumsum(norm(np.diff(o[:, :3], axis=0), axis=1))]; t = np.linspace(0, s[-1], n); return np.stack([np.interp(t, s, o[:, j]) for j in range(o.shape[1])], 1).astype('f4')
def tube(name, C, R, mat, parent=None, na=20, prof=None, up=None):
    C = np.asarray(C, 'f4'); R = np.broadcast_to(np.asarray(R, 'f4'), (len(C),)); T, Nn, Bb = frames(C) if up is None else up; a = np.linspace(0, 2*pi, na, endpoint=False); pr = np.ones((len(C), na)) if prof is None else prof(np.linspace(0, 1, len(C))[:, None], a[None])
    v = C[:, None]+(R[:, None]*pr)[..., None]*(np.cos(a)[None, :, None]*Nn[:, None]+np.sin(a)[None, :, None]*Bb[:, None]); n = len(C); i, j = np.meshgrid(np.arange(n-1), np.arange(na), indexing='ij'); q = np.stack([i*na+j, i*na+(j+1) % na, (i+1)*na+(j+1) % na, (i+1)*na+j], -1).reshape(-1, 4)
    return mesh(name, v.reshape(-1, 3), q, mat, parent)
def tubes(name, items, mat, parent=None, na=8):
    """many tapered tubes in one mesh: items of (points, radii)"""
    vs, fs, o = [], [], 0
    for C, R in items:
        C = np.asarray(C, 'f4'); R = np.broadcast_to(np.asarray(R, 'f4'), (len(C),)); T, Nn, Bb = frames(C); a = np.linspace(0, 2*pi, na, endpoint=False); v = C[:, None]+R[:, None, None]*(np.cos(a)[None, :, None]*Nn[:, None]+np.sin(a)[None, :, None]*Bb[:, None]); n = len(C)
        i, j = np.meshgrid(np.arange(n-1), np.arange(na), indexing='ij'); fs.append(np.stack([i*na+j, i*na+(j+1) % na, (i+1)*na+(j+1) % na, (i+1)*na+j], -1).reshape(-1, 4)+o); vs.append(v.reshape(-1, 3)); o += n*na
    return mesh(name, np.vstack(vs), np.vstack(fs), mat, parent)
def stamp(name, v, f, X, mat, parent=None, smooth=True):
    """copy one small mesh by many 3x4 matrices X (n,3,4) into a single mesh"""
    v, f, X = np.asarray(v, 'f4'), np.asarray(f, 'i4'), np.asarray(X, 'f4'); w = np.einsum('nij,vj->nvi', X[:, :, :3], v)+X[:, None, :, 3]; F_ = (f[None]+(np.arange(len(X))*len(v))[:, None, None]).reshape(-1, f.shape[1]); return mesh(name, w.reshape(-1, 3), F_, mat, parent, smooth)
def rbox(name, h, mat, parent=None, loc=(0, 0, 0), r=.06, seg=4, taper=None, rot_=(0, 0, 0), sub=0):
    """rounded block with half sizes h. taper=(x,y) scales the bottom"""
    d_ = bpy.data.meshes.new(name); d_.from_pydata([(x*h[0], y*h[1], z*h[2]) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], [], [(0, 1, 3, 2), (2, 3, 7, 6), (6, 7, 5, 4), (4, 5, 1, 0), (2, 6, 4, 0), (7, 3, 1, 5)]); o = bpy.data.objects.new(name, d_); COL.objects.link(o)
    if taper:
        for p in o.data.vertices:
            if p.co.z < 0: p.co.x *= taper[0]; p.co.y *= taper[1]
    b = o.modifiers.new('b', 'BEVEL'); b.width = r; b.segments = seg; b.harden_normals = False; o.data.polygons.foreach_set('use_smooth', [True]*6); o.data.materials.append(M[mat]); o.parent = parent; o.location = loc; o.rotation_euler = [D(a) for a in rot_]; o.modifiers.new('w', 'WEIGHTED_NORMAL'); return o
def text(s, size, mat, loc, rot_=(90, 0, 0), font='impact.ttf', depth=.0, align='CENTER', parent=None, spacing=1.):
    d = bpy.data.curves.new(s[:12], 'FONT'); d.body = s; d.size = size; d.extrude = depth; d.align_x = align; d.space_character = spacing; d.font = bpy.data.fonts.load('C:/Windows/Fonts/'+font); o = link(s[:12], d, mat, parent); o.location = loc; o.rotation_euler = [D(a) for a in rot_]; return o

# ------------------------------------------------------------ light, camera, render
def lamp(name, loc, at, size, power, c=(1, 1, 1), size_y=None, spread=None, cam=False):
    d = bpy.data.lights.new(name, 'AREA'); d.energy = power; d.color = c; d.size = size; d.shape = 'RECTANGLE' if size_y else 'DISK'
    if size_y: d.size_y = size_y
    if spread: d.spread = D(spread)
    o = link(name, d); o.location = loc; o.rotation_euler = (V(at)-V(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = cam; return o
def spot(name, loc, at, power, c=(1, 1, 1), ang=40, r=.1, blend=.4):
    d = bpy.data.lights.new(name, 'SPOT'); d.energy = power; d.color = c; d.spot_size = D(ang); d.spot_blend = blend; d.shadow_soft_size = r; o = link(name, d); o.location = loc; o.rotation_euler = (V(at)-V(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def point(name, loc, power, c, r=.1): d = bpy.data.lights.new(name, 'POINT'); d.energy = power; d.color = c; d.shadow_soft_size = r; o = link(name, d); o.location = loc; return o
def camera(loc, at, lens=70, roll=0, fstop=None, focus=None, shift=(0, 0)):
    d = bpy.data.cameras.new('C'); o = link('Camera', d); o.location = loc; q = (V(at)-V(loc)).to_track_quat('-Z', 'Y'); o.rotation_euler = (q@Quaternion((0, 0, 1), D(roll))).to_euler(); d.lens = lens; d.sensor_fit = 'VERTICAL'; d.sensor_height = 36; d.shift_x, d.shift_y = shift; d.clip_end = 5000
    if fstop: d.dof.use_dof = True; d.dof.aperture_fstop = fstop; d.dof.focus_distance = (V(focus or at)-V(loc)).length
    S.camera = o; return o
def world(c=(0, 0, 0), e=1., top=None):
    w = bpy.data.worlds.new('W'); S.world = w; w.use_nodes = True; t = w.node_tree; b = t.nodes['Background']; b.inputs[0].default_value = (*c, 1); b.inputs[1].default_value = e
    if top:
        g = t.nodes.new('ShaderNodeTexCoord'); s = t.nodes.new('ShaderNodeSeparateXYZ'); r = t.nodes.new('ShaderNodeMix'); r.data_type = 'RGBA'; r.inputs[6].default_value = (*c, 1); r.inputs[7].default_value = (*top, 1); t.links.new(g.outputs['Generated'], s.inputs[0]); m = t.nodes.new('ShaderNodeMapRange'); m.inputs[1].default_value = -.3; m.inputs[2].default_value = .8; t.links.new(s.outputs[2], m.inputs[0]); t.links.new(m.outputs[0], r.inputs[0]); t.links.new(r.outputs[2], b.inputs[0])
    return w
def studio(e=1., warm=(1., .82, .60), cool=(.55, .72, 1.), scale=2.2):
    """soft-box reflections for shiny things: only mirror rays see them"""
    t = S.world.node_tree; b = t.nodes['Background']; o = t.nodes['World Output']; n = lambda k: t.nodes.new('ShaderNode'+k); g = n('TexCoord'); mp = n('Mapping'); mp.inputs['Scale'].default_value = (scale, scale, scale*.35); t.links.new(g.outputs['Generated'], mp.inputs[0]); w = n('TexNoise'); w.inputs['Scale'].default_value = 1.; w.inputs['Detail'].default_value = 1.5; t.links.new(mp.outputs[0], w.inputs['Vector']); r = n('ValToRGB'); r.color_ramp.elements[0].position = .44; r.color_ramp.elements[0].color = (.012, .014, .020, 1); r.color_ramp.elements[1].position = .60; r.color_ramp.elements[1].color = (*warm, 1); m_ = r.color_ramp.elements.new(.50); m_.color = (*[x*.35 for x in cool], 1); t.links.new(w.outputs['Fac'], r.inputs[0]); b2 = n('Background'); b2.inputs[1].default_value = e; t.links.new(r.outputs[0], b2.inputs[0]); lp = n('LightPath'); mx = n('MixShader'); t.links.new(lp.outputs['Is Glossy Ray'], mx.inputs[0]); t.links.new(b.outputs[0], mx.inputs[1]); t.links.new(b2.outputs[0], mx.inputs[2]); t.links.new(mx.outputs[0], o.inputs[0])
def shoot(bounces=6, transparent=False, z=False):
    r = S.render; r.engine = 'CYCLES'; c = S.cycles; c.device = 'CPU'; c.samples = SAMPLES; c.use_adaptive_sampling = True; c.adaptive_threshold = .015; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_use_gpu = False; c.max_bounces = bounces; c.diffuse_bounces = 3; c.glossy_bounces = 4; c.transmission_bounces = min(8, bounces+2); c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 6; c.use_auto_tile = True; c.tile_size = 1024
    r.threads_mode = 'FIXED'; r.threads = 13; r.resolution_x, r.resolution_y = 1440, 2160; r.resolution_percentage = int(SCALE*100); r.film_transparent = transparent; r.use_persistent_data = False
    cr = os.environ.get('CROP')
    if cr: r.use_border = True; r.use_crop_to_border = True; r.border_min_x, y0, r.border_max_x, y1 = [float(q) for q in cr.split(',')]; r.border_min_y, r.border_max_y = 1-y1, 1-y0
    S.view_settings.view_transform = 'Raw'; i = r.image_settings; i.file_format = 'OPEN_EXR'; i.color_depth = '16'; i.color_mode = 'RGBA' if transparent else 'RGB'; r.filepath = OUT+'/out.exr'
    if z: S.view_layers[0].use_pass_z = True; i.file_format = 'OPEN_EXR_MULTILAYER'
    t = sum(len(o.data.polygons) for o in bpy.data.objects if o.type == 'MESH'); print('AT polygons', t, 'objects', len(bpy.data.objects)); a = time.time(); bpy.ops.render.render(write_still=True); print('DONE %.0f s' % (time.time()-a))

# ------------------------------------------------------------ bodies
def ik(name, a, b, l1, l2, pole, parent=None):
    """two bones from a to b, bending towards pole. Returns (upper, lower) empties: origin at the joint, local -Z runs down the bone, local -Y faces the pole side"""
    a, b, pole = V(a), V(b), V(pole); d = b-a; L = min(d.length, (l1+l2)*.9995); dn = d.normalized(); x = (l1*l1-l2*l2+L*L)/(2*L); h = math.sqrt(max(0, l1*l1-x*x)); pn = (pole-pole.dot(dn)*dn).normalized(); e = a+dn*x+pn*h; end = a+dn*L; out = []
    for i, (p0, p1) in enumerate(((a, e), (e, end))):
        z = (p0-p1).normalized(); y = -(pn if i == 0 else pn); y = (y-y.dot(z)*z).normalized(); xx = y.cross(z); o = link(name+'.%d' % i, None, None, parent); o.matrix_local = Matrix.Translation(p0)@Matrix((xx, y, z)).transposed().to_4x4(); out.append(o)
    return out
def orient(o, p, down, front):
    """place empty o at p with local -Z along down and local -Y towards front (parent space)"""
    z = -V(down).normalized(); y = -V(front); y = (y-y.dot(z)*z).normalized(); o.matrix_local = Matrix.Translation(V(p))@Matrix((y.cross(z), y, z)).transposed().to_4x4(); return o
def rrect(t, hx, hy, n=6.):
    a = 2*pi*np.asarray(t); c, s = np.cos(a), np.sin(a); k = (np.abs(c/hx)**n+np.abs(s/hy)**n)**(-1/n); return k*c, k*s
def rim(hx, hy, z, r, mat, parent, n=6., wave=None, m=160, name='Rim'):
    """rolled edge round a block"""
    t = np.linspace(0, 1, m+1); x, y = rrect(t, hx, hy, n); zz = np.full(m+1, z, 'f4') if wave is None else z+wave(t); return tubes(name, [(np.stack([x, y, zz], 1), r)], mat, parent, 10)
def rivets(pts, nrm, r, mat, parent, name='Rivets'):
    """domed heads: points and outward normals"""
    a = np.linspace(0, 2*pi, 12, endpoint=False); v = [(cos(x)*k, sin(x)*k, h) for k, h in ((1, 0), (.92, .32), (.6, .62)) for x in a]+[(0, 0, .74)]; f = [(j*12+i, j*12+(i+1) % 12, (j+1)*12+(i+1) % 12, (j+1)*12+i) for j in range(2) for i in range(12)]; f = [t for (a_, b, c, d) in f for t in ((a_, b, c), (a_, c, d))]+[(24+i, 24+(i+1) % 12, 36) for i in range(12)]; X = []
    for p, n in zip(pts, nrm): z = V(n).normalized(); x = z.orthogonal().normalized(); y = z.cross(x); X.append(np.column_stack([np.array(x)*r, np.array(y)*r, np.array(z)*r, p]))
    return stamp(name, v, f, np.array(X), mat, parent)
def img(k, file, scale, box_=.15, mode='MIRROR', data=True, offset=(0, 0, 0)):
    t = k.n('TexImage', projection='BOX', projection_blend=box_, extension=mode); t.image = bpy.data.images.load(str(ROOT/'tex'/file), check_existing=True); t.image.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; m = k.n('Mapping'); m.inputs['Scale'].default_value = (scale,)*3; m.inputs['Location'].default_value = offset; k.l(k.coord(), m.inputs[0]); k.l(m.outputs[0], t.inputs[0]); s = k.n('SeparateColor'); k.l(t.outputs[0], s.inputs[0]); return s.outputs
def engraved(name, c, inlay, file='fil1.png', scale=.6, r=.28, dark=(.010, .009, .008), deep=.05, wear=.6, offset=(0, 0, 0), rust=None):
    """plate with raised scrolls, hatched ground, inlay metal on the scrolls, soot in the ground"""
    k = metal(name, c, dark, r, 1.6, wear, .10, rust); B = k.b.inputs; t = img(k, file, scale, offset=offset); base = B['Base Color'].links[0].from_socket; g = k.mix(k.math('MULTIPLY', k.math('SUBTRACT', 1, t[1]), .62), base, dark); f = k.noise(9, 7, rough=.7); inl = k.mix(k.ramp(f, .35, .7), inlay, tuple(x*.45 for x in inlay)); g = k.mix(k.math('MULTIPLY', t[1], .92), g, inl); wn = k.math('MULTIPLY', k.edge(.014), k.ramp(f, .35, .6)); g = k.mix(k.math('MULTIPLY', wn, wear), g, tuple(min(1, x*1.5+.15) for x in c)); k.l(g, B['Base Color']); nrm = B['Normal'].links[0].from_socket
    h = k.math('ADD', t[0], k.math('MULTIPLY', t[2], .10)); k.l(k.bump(h, 1., deep, nrm), B['Normal']); return k
def mail(name, f, n, m, r, mat, parent=None, tube_=.17):
    """knitted rings laid over a surface f(u, v) -> point, normal, u-direction"""
    na, nb = 12, 5; v = [((1+tube_*cos(b))*cos(a), (1+tube_*cos(b))*sin(a), tube_*sin(b)) for a in np.linspace(0, 2*pi, na, endpoint=False) for b in np.linspace(0, 2*pi, nb, endpoint=False)]; fc = [(i*nb+j, ((i+1) % na)*nb+j, ((i+1) % na)*nb+(j+1) % nb, i*nb+(j+1) % nb) for i in range(na) for j in range(nb)]; X = []
    for j in range(m):
        for i in range(n):
            p, nr, tu = [np.asarray(x, 'f4') for x in f((i+.5*(j % 2))/n, j/m)]; nr = nr/np.linalg.norm(nr); tu = tu-nr*(tu@nr); tu /= np.linalg.norm(tu); tv = np.cross(nr, tu); s = .5 if j % 2 else -.5; X.append(np.column_stack([tu*r, (tv*cos(s)+nr*sin(s))*r, (nr*cos(s)-tv*sin(s))*r, p]))
    return stamp(name, v, fc, np.array(X), mat, parent)
def drape(name, f, nu, nv, mat, parent=None, thick=.012):
    """cloth surface f(u, v) -> point, given a little thickness"""
    v = [f(i/(nu-1), j/(nv-1)) for j in range(nv) for i in range(nu)]; o = mesh(name, v, np.array([(j*nu+i, j*nu+i+1, (j+1)*nu+i+1, (j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)]), mat, parent); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = thick; return o
def surface_points(n, sampler, seed=1):
    """shoot rays into the scene; sampler(rng) -> origin, direction. Returns [(point, normal, object)]"""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); g = rnd(seed); o = []
    for _ in range(n):
        a, d = sampler(g); hit, p, nr, i, ob, m = S.ray_cast(dg, V(a), V(d).normalized())
        if hit: o.append((np.array(p), np.array(nr if nr.dot(V(d)) < 0 else -nr), ob.name))
    return o
