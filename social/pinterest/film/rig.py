# Moving parts of the Blender pass: Veil, his iron bands and his powers.
# Run by scene.py with exec, so it shares that file's materials and helpers.
LIB = json.loads((HERE/'tex/moves.json').read_text())
PIV = LIB['pivots']
def library(act):
    """Pose from the repo's own choreography, converted from three.js to Blender axes."""
    name, t = act; L = LIB['moves'][name]['samples']; f = min(max(t, 0)*120, len(L)-1.001); i = int(f); f -= i; R = {}
    for p, a, b in zip(PIV, L[i], L[i+1]):
        qa, qb = (Quaternion((q[6], q[3], -q[5], q[4])) for q in (a, b))
        R[p] = (Vector((a[0], -a[2], a[1])).lerp(Vector((b[0], -b[2], b[1])), f), qa.slerp(qb, f))
    return R

# ---------------------------------------------------------------- iron bands
BX, BY, BZ0, BZ1 = .555, .565, -1.645, -1.075
def band(arm, seed):
    """Riveted iron wrist band from 00-veil-reference.png. A separate part: Veil.glb itself is not edited."""
    q = random.Random(seed); n = 288; h = BZ1-BZ0
    P = [(-.035, 0), (.018, 0), (.030, .008), (.030, .060), (.020, .070), (.002, .074), (0, .080),
         (.004, h/2), (0, h-.080), (.002, h-.074), (.020, h-.070), (.030, h-.060), (.030, h-.008), (.018, h), (-.035, h)]
    v, f = [], []
    for o, z in P:
        for i in range(n):
            x, y = rr(i/n, BX, BY); L = (abs(x/BX)**8*BX+1e-9, abs(y/BY)**8*BY+1e-9); l = (L[0]**2+L[1]**2)**.5
            d = .004*fbm((x*3+seed, y*3, z*4), 3) if 5 < P.index((o, z)) < 9 else 0        # hammered, not machined
            v.append((x+(o+d)*L[0]/l*(1 if x > 0 else -1), y+(o+d)*L[1]/l*(1 if y > 0 else -1), BZ0+z))
    f = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(P)-1) for i in range(n)]
    o = mesh('Iron band', v, f, 'iron', arm); s = o.data
    rv, rf = [], []
    def rivet(c, nn, r):
        t = Vector((0, 0, 1)); u = t.cross(nn); k = len(rv)
        for a, b in ((1, 0), (.92, .34), (.66, .62), (.30, .78)): rv.extend(c+nn*b*r*.8+(u*cos(2*pi*m/12)+t*sin(2*pi*m/12))*a*r for m in range(12))
        rv.append(c+nn*r*.66); rf.extend((k+j*12+m, k+j*12+(m+1) % 12, k+(j+1)*12+(m+1) % 12, k+(j+1)*12+m) for j in range(3) for m in range(12)); rf.extend((k+36+m, k+36+(m+1) % 12, k+48) for m in range(12))
    for nn, u, hu, H in ((Vector((0, -1, 0)), Vector((1, 0, 0)), BX, BY), (Vector((0, 1, 0)), Vector((1, 0, 0)), BX, BY), (Vector((1, 0, 0)), Vector((0, 1, 0)), BY, BX), (Vector((-1, 0, 0)), Vector((0, 1, 0)), BY, BX)):
        for z in (BZ0+.034, BZ1-.034):
            for i in range(7): rivet(nn*(H+.028)+u*hu*(i-3)*.28+Vector((0, 0, z)), nn, .0135*q.uniform(.9, 1.1))
        for a in (-.80, .80):
            for z in (BZ0+.135, BZ1-.135): rivet(nn*(H-.004)+u*hu*a+Vector((0, 0, z)), nn, .026)
    mesh('Rivets', rv, rf, 'iron', arm)

def iron():
    k = N('Forged iron'); k.co = k.n('TexCoord').outputs['Object']; B = k.b.inputs; B['Metallic'].default_value = 1
    big, fine = k.noise(3.2, 9, rough=.68), k.noise(22, 7, rough=.7)
    c = k.mix(k.ramp(big, .34, .66), (.085, .084, .088), (.36, .365, .385)); worn = k.edge(.018); c = k.mix(k.math('MULTIPLY', worn, .8), c, (.62, .62, .64))
    # chased cracks with old gilt left in them
    w = k.n('VectorMath', operation='ADD'); sc = k.n('VectorMath', operation='SCALE'); sc.inputs['Scale'].default_value = .16; nz = k.n('TexNoise'); nz.inputs['Scale'].default_value = 6
    k.l(k.co, nz.inputs['Vector']); k.l(nz.outputs['Color'], sc.inputs[0]); k.l(k.co, w.inputs[0]); k.l(sc.outputs[0], w.inputs[1])
    vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = 6.5; k.l(w.outputs[0], vo.inputs['Vector'])
    crack = k.math('MULTIPLY', k.ramp(vo.outputs['Distance'], .050, .012), k.ramp(k.noise(4.5, 4), .43, .55))
    c = k.mix(crack, c, (.24, .13, .045)); rust = k.math('MULTIPLY', k.ramp(k.noise(7, 8, rough=.74), .56, .70), .55); c = k.mix(rust, c, (.050, .026, .015)); k.l(c, B['Base Color'])
    k.l(k.math('ADD', k.math('SUBTRACT', .50, k.math('MULTIPLY', k.ramp(fine, .35, .65), .22)), k.math('MULTIPLY', rust, .5)), B['Roughness'])
    mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (5, 5, 90); k.l(k.co, mp.inputs[0]); scratch = k.noise(1, 4, mp.outputs[0], .7)
    k.l(k.bump(scratch, .18, .008, k.bump(fine, .30, .012, k.bump(k.math('SUBTRACT', 1., crack), .7, .016))), B['Normal']); return k.m

# ---------------------------------------------------------------- power materials
def crystal():
    k = N('Power crystal'); B = k.b.inputs; B['Base Color'].default_value = (.10, .13, .19, 1); B['Metallic'].default_value = .5; B['Roughness'].default_value = .16
    e = k.edge(.035); B['Emission Color'].default_value = (.30, .56, 1, 1)
    k.l(k.math('ADD', k.math('MULTIPLY', e, 4.), k.math('MULTIPLY', k.ramp(k.noise(5, 5), .52, .7), .5)), B['Emission Strength']); return k.m
def chain_iron():
    k = N('Power chain'); B = k.b.inputs; k.co = k.n('NewGeometry').outputs['Position']
    k.l(k.mix(k.noise(7, 6, rough=.7), (.06, .065, .08), (.40, .42, .46)), B['Base Color']); B['Metallic'].default_value = 1; B['Roughness'].default_value = .34
    B['Emission Color'].default_value = (.16, .42, 1, 1); k.l(k.math('MULTIPLY', k.ramp(k.noise(.5, 4), .46, .68), .55), B['Emission Strength']); return k.m
def void():
    k = N('Void'); k.b.inputs['Base Color'].default_value = (.0015, .002, .004, 1); k.b.inputs['Roughness'].default_value = .6; return k.m
M.update(iron=iron(), sigil=glow('Sigil', (.36, .62, 1), 7), crystal=crystal(), chain=chain_iron(), void=void())

def merge(objs):
    """Join rigid parts that share a pivot. Same geometry, far fewer objects for Cycles to track every frame."""
    G = {}
    for o in objs:
        if o.type == 'MESH': G.setdefault(o.parent, []).append(o)
    for L in G.values():
        L.sort(key=lambda o: (o.matrix_basis-Matrix()).to_translation().length+abs(o.scale.x-1))
        if len(L) < 2: continue
        for o in bpy.context.view_layer.objects: o.select_set(False)
        for o in L: o.data = o.data.copy() if o.data.users > 1 else o.data; o.select_set(True)
        bpy.context.view_layer.objects.active = L[0]; bpy.ops.object.join()

class Veil:
    """The shipped Veil.glb on its own pivots, plus the thread and the iron bands."""
    def __init__(s, cfg):
        s.J, s.parts = glb('Veil'); s.rig = empty('Rig', (0, 0, 0)); J = s.J
        for o in s.parts:
            if o.parent is None: o.parent = s.rig
        s.rest = {p: J[p].location.copy() for p in PIV}
        for p in PIV: J[p].rotation_mode = 'QUATERNION'
        s.cloth = []
        for o in s.parts:
            n = o.name.split('.')[0]
            if o.type != 'MESH': continue
            if n in ('Long drape', 'Tassel') or (n == 'Cord' and o.parent == J['Scarf']):
                o.data = o.data.copy(); M0 = o.matrix_basis.copy(); v = np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co', v)
                R = np.array(M0.to_3x3()); t = np.array(M0.translation); s.cloth.append((o, v.reshape(-1, 3)@R.T+t, np.linalg.inv(R), t))
            elif n in ('Forged link', 'Cord') and o.parent in (J['Arm_L'], J['Arm_R']): o.scale = (1.13, 1.13, 1)   # his wrist chain now sits on the iron
        weather(s.parts); s.pose(cfg); bpy.context.view_layer.update(); Ri = J['Arm_R'].matrix_world.to_3x3().inverted()
        for i, a in enumerate(('Arm_L', 'Arm_R')): band(J[a], 11+i)
        s.tassel = thread(J['Arm_R'], Ri @ Vector((-1, .25, 0)), Ri @ Vector((0, 0, -1)), SHOTS[cfg['n']]['wind'], cfg.get('macro', 0))
        s.star = star(J['Torso'], (0, -.90, .237), 1., 'star'); s.lamp = lamp('Core', 'POINT', (0, -1.15, .10), (.22, .48, 1), 1, .12, parent=J['Torso'])
        s.seams = energise(s.parts) if 'seams' in SHOTS[cfg['n']] else []
        loose = {c[0] for c in s.cloth}; merge([o for o in s.parts if o not in loose])
        s.moving = [s.rig, s.star, s.tassel]+[J[p] for p in PIV]
    def pose(s, cfg):
        P, J = cfg['pose'], s.J; s.rig.location = (0, 0, cfg['z']); s.rig.rotation_euler = (radians(P['lean']), 0, radians(cfg['yaw']))
        if 'act' in cfg:
            L = library(cfg['act']); k = cfg.get('act_lift', 1)
            for p in PIV: J[p].location, J[p].rotation_quaternion = L[p]
            J['Root'].location.z *= k
            if k < 1: J['Root'].location.x *= .4; J['Root'].location.y *= .4
            return
        for p in PIV: J[p].location = s.rest[p]; J[p].rotation_quaternion = (1, 0, 0, 0)
        def turn(name, *deg): J[name].rotation_quaternion = Euler([radians(d) for d in deg]).to_quaternion()
        turn('Head', P['head'], 0, 0); turn('Torso', *P.get('twist', (0, 0, 0))); sw = 1.1*sin(cfg['T']*pi/2)
        # Anatomical left is +X, which the rig names Arm_R / Leg_R.
        for node, key_, sgn in (('Arm_R', 'L', 1), ('Arm_L', 'R', -1)): turn(node, -P[key_][0]+sw, -sgn*(P[key_][1]+.4*sin(cfg['T']*pi/2)), 0)
        turn('Leg_R', 0, -P['legs'][0], 0); turn('Leg_L', 0, P['legs'][1], 0)
    def power(s, cfg):
        c = max(cfg['core'], 0); s.lamp.data.energy = 13*c**1.2
        for v in s.seams: v.outputs[0].default_value = 7*cfg.get('seams', 0)
    def update(s, cfg):
        s.pose(cfg); s.power(cfg); c = max(cfg['core'], 0); k = .07+.17*min(1, c)**.6 if c > .01 else 1e-4; s.star.scale = (k, k, k)
        T, g = cfg['T'], cfg.get('tug', 0); s.tassel.rotation_euler = (.10*sin(T*3.1)-.30*g, .16*sin(T*2.4+1)*cfg['wind']+.10*sin(T*6.3), .05*sin(T*4))
    def flutter(s, cfg):
        """wind on the loose scarf end and its tassels, rooted at the neck"""
        W, T = cfg['wind'], cfg['T']*4.2; w = (Matrix.Rotation(-radians(cfg['yaw']), 3, 'Z') @ Vector((-1, 0, 0))).x
        for o, p, Ri, t0 in s.cloth:
            x, y, z = p.T; d = np.maximum(0, -z); t = np.minimum(1.2, d/1.9); g = W*1.15*t*(1+.12*np.sin(T*.8-2*t))
            q = np.stack([x+w*d*np.sin(g)*.80, y-.28*W*t*(1+.5*np.sin(5*t+3*x-T)), z+d*(1-np.cos(g))*.85+.07*W*np.sin(6*t+4*x-T*1.3)*t], -1)
            o.data.vertices.foreach_set('co', ((q-t0)@Ri.T).ravel()); o.data.update()

# ---------------------------------------------------------------- powers
def lines(name, L, r, mat, parent):
    o = yarn(name, [[Vector(p) for p in q] for q in L], r, mat, parent); o.pass_index = 4; return o
def seal(r, parent, name):
    """Port of seal() in dist/veil-fx.js: three rings, 48 ticks, gems and two squares."""
    e = empty(name, (0, 0, 0), parent); L = []
    for k in (1, .96, .78): L.append([(k*r*sin(a), 0, k*r*cos(a)) for a in np.linspace(0, 2*pi, 97)])
    for j in (0, 1): L.append([(.78*r*cos(k*pi/2+j*pi/4), 0, .78*r*sin(k*pi/2+j*pi/4)) for k in range(5)])
    lines(name+'Rings', L, .0062*r**.5, 'sigil', e); L = []
    for j in range(48):
        a = 2*pi*j/48; h = (.159 if j % 4 == 0 else .052)*r/2; L.append([((.868*r+q)*sin(a), 0, (.868*r+q)*cos(a)) for q in (-h, h)])
    lines(name+'Ticks', L, .0075*r**.5, 'sigil', e)
    for j in range(8):
        a = 2*pi*j/8; o = gem(.058*r, e); o.location = (.868*r*sin(a), 0, .868*r*cos(a)); o.rotation_euler = (0, a, 0)
    return e
def gem(s, parent, sc=(.55, .5, 1.8)):
    v = [(s*sc[0], 0, 0), (-s*sc[0], 0, 0), (0, s*sc[1], 0), (0, -s*sc[1], 0), (0, 0, s*sc[2]), (0, 0, -s*sc[2])]
    f = [(a, b, 4) for a, b in ((0, 2), (2, 1), (1, 3), (3, 0))]+[(b, a, 5) for a, b in ((0, 2), (2, 1), (1, 3), (3, 0))]
    return mesh('Crystal', v, f, 'crystal', parent, False, 4)

class Powers:
    """Void eclipse, Crystal orbit and Chain seals from dist/veil-fx.js as lit geometry."""
    NL = 190                                                        # links per chain
    def __init__(s, cfg, V):
        s.V = V; s.moving = []; kind = cfg.get('power', ()); s.sig, s.cr = [], []; s.chains = s.iris = None
        if 'eclipse' in kind:
            s.iris = seal(3.5, V.rig, 'Eclipse'); s.iris.location = (0, 1.9, 3.6); s.moving.append(s.iris); C = [(2.46*sin(a), .05, 2.46*cos(a)) for a in np.linspace(0, 2*pi, 121)]
            mesh('Void', [(0, .05, 0)]+C[:-1], [(0, i+1, (i+1) % 120+1) for i in range(120)], 'void', s.iris, False, 4); lines('Corona', [C], .022, 'sigil', s.iris)
        if 'crystals' in kind: s.cr = [gem(cfg.get('gem', .27), V.rig, (.56, .49, 2.07)) for _ in range(7)]; s.moving += s.cr
        if cfg['n'] != 8 and not cfg.get('chains'): return
        for a in ('Arm_L', 'Arm_R'): e = seal(1.15, V.J[a], 'Sigil'+a); e.location = (0, 0, -2.45); s.sig.append(e); s.moving.append(e)
        A_, B_ = np.meshgrid(np.arange(14)*2*pi/14, np.arange(6)*2*pi/6, indexing='ij')
        s.link = np.stack([np.cos(A_)*.62*(1+.27*np.cos(B_)), .25*np.sin(B_), np.sin(A_)*(1+.20*np.cos(B_))], -1).reshape(-1, 3)
        F = np.array([(i*6+k, i*6+(k+1) % 6, ((i+1) % 14)*6+(k+1) % 6, ((i+1) % 14)*6+k) for i in range(14) for k in range(6)])
        f = (F[None]+np.arange(s.NL*6)[:, None, None]*84).reshape(-1, 4); s.chains = mesh('Chains', np.zeros((84*s.NL*6, 3)), f, 'chain', None, True, 4)
    def update(s, cfg):
        t = cfg['s']; g = max(1e-3, cfg.get('grow', 1))
        if s.iris: s.iris.scale = (g,)*3; s.iris.rotation_euler = (0, .34*t, 0)
        for j, o in enumerate(s.cr):
            a = t*1.25+2*pi*j/7+(.225 if cfg['n'] > 30 else 0); o.location = (3.8*cos(a)*g, -2.4*sin(a)*g, 2.9+.75*sin(a*2+t)); o.rotation_euler = (.16, -.25*cos(a), t*1.6+j); o.scale = (g,)*3
        for i, e in enumerate(s.sig): e.scale = (g,)*3; e.rotation_euler = (pi/2, 0, t*(1.6 if i else -1.6))
    def flail(s, cfg):
        """Three chains fly from each palm, bite into the storm below, then snap taut and drag it up."""
        if not s.chains: return
        if cfg.get('chains'): return s.taut(cfg)
        bpy.context.view_layer.update(); k, y, t = cfg['snare'], cfg['yank'], cfg['s']; V_ = []; rest = np.array(s.V.J['Torso'].matrix_world.translation)
        for i, a in enumerate(('Arm_L', 'Arm_R')):
            P0 = np.array(s.V.J[a].matrix_world @ Vector((0, 0, -2.3))); sd = 1 if i else -1
            for m, (ex, ey, ez) in enumerate(((4, -27, -62), (13, -33, -62), (8, -45, -62))):
                go = min(1, max(0, (k-.10*m)/.72)); D = (np.array([sd*ex, ey, ez+10*y])-P0)*go; L = np.linalg.norm(D)+1e-6
                u = np.linspace(0, 1, 900)[:, None]; w = np.sin(u*pi); ph = i*1.3+m*2.1
                path = P0+D*u+w*(1-y)*(.13-.095*ease(go, .55, 1))*L*np.array([sd*(.6-.5*m), .35, -.25])+w*np.sin(u*(9+2*m)-t*13+ph)*np.array([.8, .6, .3])*(1-.85*y)*(1.15-.7*go)+w*np.sin(u*40-t*70)*np.array([.10, .08, .03])*y
                ds = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]; size = .27; pos = np.arange(s.NL)*size*1.45
                if pos[-1] < ds[-1]: size *= ds[-1]/pos[-1]; pos *= ds[-1]/pos[-1]
                at_ = lambda v: np.stack([np.interp(v, ds, path[:, j]) for j in range(3)], 1)
                pp, tt = at_(pos), at_(pos+.05)-at_(pos-.05); tt /= np.linalg.norm(tt, axis=1)[:, None]+1e-9
                a1 = np.cross(tt, [0, 1, .3]); a1 /= np.linalg.norm(a1, axis=1)[:, None]+1e-9; a2 = np.cross(tt, a1); al = (np.arange(s.NL) % 2)[:, None]*pi/2; X = a1*np.cos(al)+a2*np.sin(al); Y = np.cross(tt, X)
                q = s.link*size; v = pp[:, None]+q[None, :, 0:1]*X[:, None]+q[None, :, 1:2]*Y[:, None]+q[None, :, 2:3]*tt[:, None]
                v[(pos > ds[-1]+1e-3) | (go < .02)] = rest; V_.append(v)
        s.chains.data.vertices.foreach_set('co', np.concatenate(V_).ravel()); s.chains.data.update()
    def taut(s, cfg):
        """Banner: chains pulled tight from both palms, out past the lens and back into the storm."""
        bpy.context.view_layer.update(); V_ = []; cx, cy, cz = cfg['cam']['pos']
        ENDS = {0: ((-13.5, 9.5, 3.4), (-3.2, -10, 19), (-13, -26, -10)), 1: ((4.6, 11.0, 5.0), (12, -10, 15), (14, -26, -4))}
        for i, a in enumerate(('Arm_L', 'Arm_R')):
            P0 = np.array(s.V.J[a].matrix_world @ Vector((0, 0, -2.3)))
            rel = cfg.get('ends'); side = 0 if P0[0] < 0 else 1
            for m, E in enumerate([P0+np.array(e) for e in rel[side]] if rel else ENDS[side]):
                u = np.linspace(0, 1, 900)[:, None]; D = np.array(E)-P0; w = np.sin(u*pi); path = P0+D*u+w*np.array([0, 0, -.35-.25*m])+w*np.sin(u*9+m*2+i)*np.array([.10, .18, .16])
                ds = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]; size = .21; pos = np.arange(s.NL)*size*1.45
                if pos[-1] < ds[-1]: size *= ds[-1]/pos[-1]; pos *= ds[-1]/pos[-1]
                at_ = lambda v: np.stack([np.interp(v, ds, path[:, j]) for j in range(3)], 1)
                pp, tt = at_(pos), at_(pos+.05)-at_(pos-.05); tt /= np.linalg.norm(tt, axis=1)[:, None]+1e-9
                a1 = np.cross(tt, [0, 1, .3]); a1 /= np.linalg.norm(a1, axis=1)[:, None]+1e-9; a2 = np.cross(tt, a1); al = (np.arange(s.NL) % 2)[:, None]*pi/2+.35; X = a1*np.cos(al)+a2*np.sin(al); Y = np.cross(tt, X)
                q = s.link*size; v = pp[:, None]+q[None, :, 0:1]*X[:, None]+q[None, :, 1:2]*Y[:, None]+q[None, :, 2:3]*tt[:, None]
                v[pos > ds[-1]+1e-3] = P0; V_.append(v)
        s.chains.data.vertices.foreach_set('co', np.concatenate(V_).ravel()); s.chains.data.update()
