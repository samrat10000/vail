"""FREEFALL enemies, second design, made by Veil's rules: plain blocks, one clear outline, hidden face, real cloth, stone and iron, power around the body.
blender -b --factory-startup --python foes2.py -- OUT SCALE SAMPLES KITROOT ; env FOE=A|B VIEW=full|face|back"""
import sys, os; from pathlib import Path
_s = (Path(__file__).parent/'foes.py').read_text(encoding='utf8'); exec(compile(_s[:_s.index('# ================================================================ A.')], 'foes', 'exec')); PARTS = lambda: [o for o in bpy.data.objects if o.type == 'MESH']
def seams(par, pts, mat, r=.013, dash=.075, gap=.035, name='Stitches'):
    """hand stitches along a line"""
    C = spline(pts, 400)[:, :3]; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; it = []; a = 0
    while a+dash < s[-1]: t = np.linspace(a, a+dash, 5); it.append((np.stack([np.interp(t, s, C[:, i]) for i in range(3)], 1), [r*.5, r, r*1.1, r, r*.5])); a += dash+gap
    return tubes(name, it, mat, par, 6)
def ragblock(name, par, c, h, mat, seed, r=.07, step=.02, wr=.022, sag=(), hem=0.):
    """a block of thick cloth: soft corners, pressed folds that gather at the joints"""
    c, h = np.asarray(c, 'f4'), np.asarray(h, 'f4')
    def f(P):
        d = box(P, c, h, r); Q = (P-c)*np.array([1., 1., 2.1], 'f4'); n1 = fnoise(Q, 1.5, seed, 3); fold = np.abs(fnoise(Q+.5*n1[..., None], 2.3, seed+4, 2)); d = d-wr*(1-np.clip(fold*4, 0, 1))-wr*.5*n1
        for z, a in sag: d = d-a*np.exp(-((P[..., 2]-z-.05*n1)/.05)**2)
        return d
    return sculpt(name, f, c-h-.14, c+h+.14, step, mat, par)
def clothsim(name, par, mat, w, L, z0, y0, wind, seed, nu=84, nv=120, frames=46, spread=1.25, tear=.5, stiff=9., collide=(), arc=.35, x0=0., grav=1., fly=(0, .35, -.93), wave=.30):
    """real cloth: hung from the shoulders, blown by wind, then torn at the hem"""
    g = np.random.default_rng(seed); u, v = np.meshgrid(np.linspace(-1, 1, nu), np.linspace(0, 1, nv)); t_ = v[:, 0]; k_ = np.clip(t_/.45, 0, 1); k_ = (k_*k_*(3-2*k_))[:, None]; dr = np.array((0, .30, -.95))*(1-k_)+np.array(fly)*k_; dr /= np.linalg.norm(dr, axis=1)[:, None]; C0 = np.cumsum(dr, axis=0)*L/nv
    ph = seed*1.7; uu = u*w*(1+(spread-1)*v); nz_ = np.array([-dr[:, 2], 0*t_, dr[:, 0]]).T; nz_ = nz_/(np.linalg.norm(nz_, axis=1)[:, None]+1e-6); side = nz_                       # width runs across the flight
    amp = wave*np.minimum(1, .12+v*1.7); fold = amp*(np.sin(u*8.5+v*5+ph)+.45*np.sin(u*17-v*9+ph*2)+.6*np.sin(v*11-u*2.4+ph)); P = np.stack([C0[:, None, a]+uu*side[:, None, a] for a in range(3)], -1); P[..., 0] += x0; P[..., 1] += y0+fold; P[..., 2] += z0-.10*np.abs(u)**3+.35*fold*v; P = P.reshape(-1, 3); i, j = np.meshgrid(np.arange(nv-1), np.arange(nu-1), indexing='ij'); F_ = np.stack([i*nu+j, i*nu+j+1, (i+1)*nu+j+1, (i+1)*nu+j], -1).reshape(-1, 4)
    o = mesh(name, P, F_, mat, par); vg = o.vertex_groups.new(name='pin'); vg.add([int(k) for k in range(nu)], 1., 'ADD'); vg.add([int(k) for k in range(nu, 2*nu)], .8, 'ADD'); m = o.modifiers.new('c', 'CLOTH'); s = m.settings; s.quality = 6; s.mass = .06; s.tension_stiffness = s.compression_stiffness = 22; s.shear_stiffness = 6; s.bending_stiffness = stiff*.05; s.air_damping = 2.2; s.vertex_group_mass = 'pin'; s.effector_weights.gravity = grav; m.point_cache.frame_start = 1; m.point_cache.frame_end = frames+2; m.collision_settings.use_self_collision = False; m.collision_settings.distance_min = .03
    for b in collide: b.modifiers.new('k', 'COLLISION'); b.collision.thickness_outer = .03
    ws = []
    for d, st, nz in wind: bpy.ops.object.effector_add(type='WIND'); e = bpy.context.object; e.rotation_euler = V(d).to_track_quat('Z', 'Y').to_euler(); e.field.strength = st; e.field.noise = nz; e.field.seed = seed; e.field.flow = .5; ws.append(e)
    for fr in range(1, frames+1): S.frame_set(fr)
    ev = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); C = np.empty(len(P)*3, 'f4'); ev.data.vertices.foreach_get('co', C); C = C.reshape(-1, 3); print('AT cloth', name, 'moved', np.round(np.abs(C-P).mean(0), 2), 'max', np.round(np.abs(C-P).max(0), 2)); bpy.data.objects.remove(o); [bpy.data.objects.remove(e) for e in ws]; [b.modifiers.remove(b.modifiers['k']) for b in collide]; S.frame_set(1)
    ks = np.r_[0, np.sort(g.random(17)), 1]; e_ = np.interp(np.linspace(0, 1, nu-1), ks, np.where(np.arange(19) % 2 == 0, 1.02, 1-tear*g.random(19)))-.025*g.random(nu-1); keep = (i/(nv-1) < e_[j]).reshape(-1); hole = np.zeros_like(keep)
    for _ in range(7): a, b, q_ = g.uniform(.1, .9), g.uniform(.45, .9), g.uniform(.006, .018); hole |= ((((j/(nu-1)-a)*.6)**2+(i/(nv-1)-b)**2*.3) < q_**2*(1+.8*np.sin(i*1.7+j))).reshape(-1)
    o = mesh(name, C, F_[keep & ~hole], mat, par); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .035; m = o.modifiers.new('b', 'SUBSURF'); m.levels = 1; m.render_levels = 1; return o
def lightning(name, a, b, mat, seed, w=.022, rough=.17, depth=2, par=None):
    g = np.random.default_rng(seed); it = []
    def go(a, b, w, dep):
        P = [np.asarray(a, 'f8'), np.asarray(b, 'f8')]; amp = np.linalg.norm(P[1]-P[0])*rough
        for _ in range(6):
            Q = [P[0]]
            for p, q_ in zip(P, P[1:]): Q += [(p+q_)/2+g.normal(size=3)*amp*np.array([1, .6, 1]), q_]
            P = Q; amp *= .52
        P = np.array(P); it.append((P, w*np.linspace(1, .35, len(P))))
        for _ in range(3 if dep else 0): i = g.integers(6, len(P)-14); t = P[i+8]-P[i]; t = t/(np.linalg.norm(t)+1e-6)+g.normal(size=3)*.75; go(P[i], P[i]+t*np.linalg.norm(P[-1]-P[i])*g.uniform(.25, .6), w*.5, dep-1)
    go(a, b, w, depth); return tubes(name, it, mat, par, 5)
def rockm(name, c, c2, H=None, e=0, scale=1.1, w=.020, cover=(.52, .64)):
    """broken stone: matte, pitted, chipped pale edges, light deep in the cracks"""
    k = cracked(name, c, H or (0, 0, 0), e, scale, .78, 0, 0., w, cover, c2, 1.) ; B = k.b.inputs; B['Specular IOR Level'].default_value = .35; col = B['Base Color'].links[0].from_socket; f = k.noise(5, 9, rough=.75); k.l(k.mix(k.math('MULTIPLY', k.edge(.030), k.ramp(f, .38, .62)), col, tuple(min(1, x*3.2+.05) for x in c2)), B['Base Color']); k.l(k.math('ADD', .52, k.math('MULTIPLY', k.ramp(f, .3, .7), .34)), B['Roughness']); nrm = B['Normal'].links[0].from_socket; vo = k.n('TexVoronoi'); vo.inputs['Scale'].default_value = 13; k.l(k.coord(), vo.inputs['Vector']); k.l(k.bump(vo.outputs['Distance'], .35, .02, k.bump(f, .9, .05, nrm)), B['Normal']); return k
def hewn(name, par, c, h, mat, seed, step=.022, chip=.10, cuts=16, R=None):
    """a block of stone with broken corners"""
    c, h = np.asarray(c, 'f4'), np.asarray(h, 'f4'); g = np.random.default_rng(seed); pl = []
    for _ in range(cuts): sg = g.choice((-1, 1), 3); n = sg*g.uniform(.25, 1, 3)*np.array([1, 1, 1]); n[g.integers(3)] *= g.uniform(0, .4); n /= np.linalg.norm(n); pl.append((n.astype('f4'), float((np.abs(n)*h).sum()-g.uniform(.25, 1)*chip)))
    def f(P):
        q = (P-c); q = q@R if R is not None else q; d = (np.abs(q)-h).max(-1)
        for n, o in pl: d = np.maximum(d, q@n-o)
        return d+.016*fnoise(q, 2.6, seed, 3)+.007*fnoise(q, 11., seed+3, 2)
    m = float(np.linalg.norm(h))+.05 if R is not None else h+.06; return sculpt(name, f, c-m, c+m, step, mat, par)

# ================================================================ B. the Seraph: white cloth, no face, wings of swords
def seraph():
    G = (1., .36, .06); k = cloth('linen', (.56, .53, .48), (.36, .33, .29), 62, .94, .55, .12); B = k.b.inputs; col = B['Base Color'].links[0].from_socket; k.l(k.mix(k.math('MULTIPLY', k.ramp(k.noise(3.2, 9, rough=.75), .55, .72), .55), col, (.17, .145, .12)), B['Base Color']); B['Specular IOR Level'].default_value = .12
    vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = 1.35; nn = k.n('TexNoise'); nn.inputs['Scale'].default_value = 2.6; nn.inputs['Detail'].default_value = 6; k.l(k.coord(), nn.inputs['Vector']); wv = k.n('VectorMath', operation='ADD'); k.l(k.co, wv.inputs[0]); k.l(nn.outputs['Color'], wv.inputs[1]); k.l(wv.outputs[0], vo.inputs['Vector']); ln = k.math('MULTIPLY', k.ramp(vo.outputs['Distance'], .011, .002), k.ramp(k.noise(.9, 4), .54, .62)); B['Emission Color'].default_value = (*G, 1); k.l(k.math('MULTIPLY', ln, 8.), B['Emission Strength'])
    cloth('mantle', (.60, .57, .52), (.40, .37, .33), 60, .95, .5, .10); M['mantle'].node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = .1; metal('gold', (.72, .44, .15), dark=(.035, .016, .006), r=.30, wear=.8, hammer=.35, tone=(1., .80, .45)); metal('steel', (.46, .47, .49), dark=(.03, .028, .026), r=.20, wear=.8, hammer=.06, scale=1.3, tone=(.95, .96, 1.)); cloth('grip', (.055, .040, .032), None, 120); cloth('thread', (.62, .42, .16), None, 150); emit('hot', G, 13.); emit('line', (1., .55, .20), 34.); cloth('band', (.66, .63, .58), (.42, .39, .35), 90, .95, .5, .1)
    k = pbr('plaster', (.60, .575, .53), .72, 0, .3, sub=.05); a, f = k.noise(1.6, 8, rough=.65), k.noise(9, 8, rough=.72); k.l(k.mix(k.math('MULTIPLY', cavity(k, .12), .8), k.mix(k.math('MULTIPLY', k.ramp(f, .54, .70), .5), k.mix(k.ramp(a, .3, .7), (.62, .60, .555), (.48, .45, .40)), (.24, .20, .16)), (.12, .09, .07)), k.b.inputs['Base Color']); k.l(k.bump(f, .35, .012, k.bump(a, .3, .05)), k.b.inputs['Normal'])
    body(dict(Hip=(-6, 0, -12), Torso=(-3, 0, -4), Head=(10, 0, 10), ArmL=(-4, -30, 0), ForeL=(-10, -8, 0), ArmR=(-10, 26, 0), ForeR=(-16, 6, 0), LegL=(-10, -4, 0), ShinL=(16, 0, 0), LegR=(10, 5, 0), ShinR=(14, 0, 0))); T = J['Torso']
    tor = ragblock('Torso', T, (0, 0, 1.0), (.99, .50, 1.0), 'linen', 3, .07, .02, .020, ((.12, .03),)); seams(T, [(-.90, -.545, .06), (-.90, -.545, 1.9)], 'thread'); seams(T, [(.90, -.545, .06), (.90, -.545, 1.9)], 'thread'); seams(T, [(-.93, -.545, .14), (.93, -.545, .14)], 'thread')
    for i, (w, z, y) in enumerate(((1.10, 1.98, -.10), (1.06, 1.80, -.20), (.98, 1.60, -.28))): t = np.linspace(-pi*.02, pi*1.02, 60); tube('Cowl', np.stack([w*np.cos(t)*(1+.0*t), y-.44*np.sin(t)-.02*i, z-.22*np.sin(t)**2+.03*np.sin(t*7+i*2)], 1), .155+.02*np.sin(t*5+i), 'mantle', T, 24, prof=lambda s, a, i=i: 1+.16*np.sin(a*5+s*9+i)+.09*np.sin(a*11-s*14))
    for n in 'RL':
        s = SD(n); a, f, l, h = J['Arm'+n], J['Fore'+n], J['Leg'+n], J['Shin'+n]; ragblock('Upper'+n, a, (s*.16, 0, -.32), (.49, .49, .72), 'linen', 11+s, .07, .02, .022, ((-.86, .03),)); ragblock('Fore'+n, f, (0, 0, -.48), (.49, .49, .54), 'linen', 21+s, .07, .02, .016); seams(f, [(s*.535, -.40, .0), (s*.535, -.40, -.95)], 'thread')
        sculpt('Cuff'+n, lambda P: np.maximum(box(P, (0, 0, -.62), (.575, .575, .27), .05), -box(P, (0, 0, -.62), (.52, .52, .5), .03))-.012*fnoise(P, 5., 5, 2)-.03*np.maximum(0, 1-np.abs(np.abs(P[..., 2]+.62)-.23)/.03), (-.7, -.7, -1.), (.7, .7, -.25), .018, 'gold', f); rivets([(x, -.59, -.62+z) for x in (-.42, 0, .42) for z in (-.13, .13)], [(0, -1, 0)]*6, .05, 'gold', f)
        ragblock('Thigh'+n, l, (0, 0, -.46), (.50, .50, .58), 'linen', 31+s, .07, .02, .022, ((-.95, .03),)); ragblock('Shin'+n, h, (0, 0, -.48), (.50, .50, .54), 'linen', 41+s, .07, .02, .018, ((-.05, .03),)); seams(h, [(s*.40, -.545, .0), (s*.40, -.545, -.98)], 'thread')
    hd = J['Head']                                                          # the head: a plain white block, split by a line of light, eyes bound
    crack = np.array([(.02, 1.32), (.05, 1.12), (-.04, .98), (.06, .84), (.00, .68), (.09, .50), (.02, .36), (.07, .20), (.01, -.02)])
    def face(P): x = np.interp(P[..., 2], crack[::-1, 1], crack[::-1, 0]); w = np.interp(P[..., 2], (-.02, .3, .7, 1.0, 1.32), (.012, .036, .048, .054, .080)); d = box(P, (0, 0, .62), (.62, .60, .64), .13)+.006*fnoise(P, 3., 2, 3); d = np.maximum(d, -np.maximum(np.abs(P[..., 0]-x+.012*fnoise(P, 14., 8, 2))-w, P[..., 1]-.12)); return np.maximum(d, -(ell(P, (.60, -.46, 1.20), (.20, .30, .17))+.05*fnoise(P, 6., 9, 2)))
    sculpt('Head block', face, (-.75, -.75, -.1), (.75, .75, 1.4), .012, 'plaster', hd); mesh('Light inside', [(-.16, -.47, .0), (.20, -.47, .0), (.20, -.47, 1.24), (-.16, -.47, 1.24)], np.array([(0, 1, 2, 3)]), 'line', hd)
    for i, (z, tw) in enumerate(((.86, .05), (.72, -.05), (.60, .03))): t = np.linspace(0, 1, 140); x, y = rrect(t, .655+.012*i, .635+.012*i, 7.); tube('Blindfold', np.stack([x, y, z+tw*np.sin(2*pi*t+.6)], 1), .085, 'band', hd, 16, prof=lambda s, a, i=i: np.where(np.abs(np.cos(a)) > .5, .42, 1.)+.10*np.sin(a*3+s*30+i))
    for x, L, sd_, wd in ((-.10, 3.3, 5, .20), (.16, 2.6, 8, .15)): clothsim('Blindfold tail', hd, 'band', wd, L, .80, .70, (((-1.5, .7, .55), 420, 5.),), sd_, 9, 90, 40, 1.1, .2, 4., x0=x, grav=.3, fly=(-1., .15, .30+x), wave=.10)
    c = np.array([0, .62, .95]); an = np.linspace(.50, 2*pi+.12, 240); tubes('Halo', [(np.stack([np.sin(an)*1.34, 0*an, np.cos(an)*1.34], 1)+c, .030)], 'line', hd, 10); an = np.linspace(.62, 2*pi+.02, 240); tubes('Halo iron', [(np.stack([np.sin(an)*1.50, 0*an+.03, np.cos(an)*1.50], 1)+c, .045)], 'gold', hd, 10)
    clothsim('Mantle', T, 'mantle', 1.02, 6.4, 1.96, .56, (((-1.2, .62, .42), 560, 5.), ((-.2, 1., .8), 170, 8.)), 3, 110, 170, 52, 1.7, .42, 3., (tor,), grav=.35, fly=(-1., .25, -.28), wave=.24)
    def sword(Mx, L, w, seed):                                                # one plain giant sword, point outwards
        n = 60; v, f = [], []
        for i in range(n+1):
            t = i/n; ww = w*(1-.18*t)*(1-max(0, (t-.84)/.16)**1.5)+.002; th = .060*(1-.45*t); fu = .45*th*(t < .62); z = t*L+.42; g_n = .010*sin(t*41+seed)*(t > .1); v += [(-ww+g_n, 0, z), (-ww*.62, -th, z), (-ww*.18, -th+fu, z), (ww*.18, -th+fu, z), (ww*.62, -th, z), (ww-g_n, 0, z), (ww*.62, th, z), (ww*.18, th-fu, z), (-ww*.18, th-fu, z), (-ww*.62, th, z)]
        f = [(i*10+j, i*10+(j+1) % 10, (i+1)*10+(j+1) % 10, (i+1)*10+j) for i in range(n) for j in range(10)]; tr = lambda P: np.array([Mx@V(p) for p in P]); mesh('Sword blade', tr(v), np.array(f), 'steel', T, False); e = empty('Sword', parent=T); e.matrix_local = Mx
        tubes('Sword grip', [([(0, 0, -.62), (0, 0, -.2), (0, 0, .40)], [.075, .085, .075])], 'grip', e, 12); rbox('Sword guard', (.44, .085, .065), 'gold', e, (0, 0, .38), .03, 3); [rbox('Guard end', (.075, .10, .12), 'gold', e, (sx*.44, 0, .40), .03, 3) for sx in (-1, 1)]; rbox('Pommel', (.12, .12, .13), 'gold', e, (0, 0, -.70), .05, 3); tubes('Sword vein', [([(.012*sin(t*30+seed), -.036+.0*t, .55+t*L*.52) for t in np.linspace(0, 1, 60)], .012)], 'hot', e, 6)
    for s in (-1, 1):
        for i in range(6): th = D(26+22.5*i); L = (3.4, 3.9, 4.0, 3.6, 3.1, 2.6)[i]; r0 = 1.55+.10*(i % 2); p = np.array([s*(sin(th)*r0+.25), .95+.10*i, 1.05+cos(th)*r0*1.05]); sword(Matrix.Translation(p)@Matrix.Rotation(s*th, 4, 'Y')@Matrix.Rotation(D(-8), 4, 'X')@Matrix.Rotation(D(s*(14+4*i)), 4, 'Z'), L, .20, i+s)
    for i, (a, b) in enumerate((((-1.9, .4, 5.6), (-4.6, .8, 7.8)), ((1.8, .4, 5.4), (4.3, .9, 8.2)), ((-1.8, -.2, 2.2), (-3.8, .2, -.8)), ((1.9, -.2, 2.4), (3.6, .3, -1.2)))): lightning('Bolt', a, b, 'hot', 40+i, .012, depth=1)
    return dict(rim=(1., .74, .42), key=(.84, .90, 1.), back=(.34, .17, .055), aura=((1.10, .50, .12), .55))

# ================================================================ A. the Eclipse King: black stone, a burning eclipse where the face should be, an arm in pieces
def king():
    H = (1., .035, .006); rockm('basalt', (.030, .028, .030), (.012, .011, .013), H, 13., 1.0, .022, (.50, .60)); rockm('stone', (.040, .037, .038), (.016, .015, .017), H, 6., 1.7, .016, (.58, .70)); emit('hot', (1., .055, .010), 16.); emit('ring', (1., .15, .035), 42.); emit('void', (0, 0, 0), 0.); k = cloth('cloak', (.016, .013, .015), (.007, .006, .007), 55, .97, .6, .25); k.b.inputs['Specular IOR Level'].default_value = .12; metal('iron', (.10, .095, .092), dark=(.010, .008, .007), r=.40, wear=1., hammer=.5, rust=(.060, .018, .008), tone=(.55, .50, .46)); k = cracked('glass', (.010, .009, .011), H, 9., 2.2, .14, 0, .7, .016, (.55, .68)); k.b.inputs['Specular IOR Level'].default_value = .7
    body(dict(Hip=(-6, 0, -14), Torso=(2, 0, -5), Head=(9, 0, 13), ArmL=(-2, -24, 0), ForeL=(-22, -4, 0), ArmR=(-34, 34, 0), ForeR=(-30, 0, 0), LegL=(-12, -4, 0), ShinL=(18, 0, 0), LegR=(10, 5, 0), ShinR=(16, 0, 0))); T = J['Torso']
    tor = hewn('Torso', T, (0, 0, 1.0), (.99, .50, 1.0), 'basalt', 4, .02, .13, 20); sculpt('Belt', lambda P: np.maximum(box(P, (0, 0, .16), (1.07, .58, .13), .03), -box(P, (0, 0, .16), (1.0, .51, .4), .02))-.014*fnoise(P, 5., 5, 2), (-1.2, -.7, -.05), (1.2, .7, .4), .018, 'iron', T); rbox('Buckle', (.24, .07, .22), 'iron', T, (0, -.60, .16), .04, 3)
    n = 'L'; s = 1; a, f = J['ArmL'], J['ForeL']; hewn('UpperL', a, (s*.16, 0, -.32), (.50, .50, .72), 'basalt', 9, .02, .12, 16); hewn('ForeL', f, (0, 0, -.48), (.50, .50, .54), 'basalt', 10, .02, .12, 16); sculpt('Shackle', lambda P: np.maximum(box(P, (0, 0, -.60), (.60, .60, .22), .04), -box(P, (0, 0, -.60), (.52, .52, .5), .03))-.014*fnoise(P, 5., 5, 2), (-.7, -.7, -.9), (.7, .7, -.3), .018, 'iron', f)
    a, f = J['ArmR'], J['ForeR']; g = np.random.default_rng(8)                       # the broken arm: floating stones on a string of lightning, bigger towards the fist
    for i in range(5): z = .22-.29*i; hewn('Arm piece', a, (-.16+g.normal()*.07, g.normal()*.07, z), (.46-.02*i+g.normal()*.03, .45+g.normal()*.04, .115), 'basalt', 50+i, .02, .10, 14, rot('X', g.normal()*11)@rot('Y', g.normal()*13)@rot('Z', g.normal()*16))
    for i in range(4): hewn('Fore piece', f, (g.normal()*.08, g.normal()*.08, -.16-.36*i), (.50+.07*i, .50+.07*i, .14), 'basalt', 60+i, .02, .12, 14, rot('X', g.normal()*10)@rot('Y', g.normal()*11)@rot('Z', g.normal()*18))
    hewn('Fist', f, (0, 0, -1.86), (.78, .76, .44), 'basalt', 70, .022, .20, 24, rot('Z', 14)@rot('X', 6))
    for i in range(22): t = g.random(); an = g.uniform(0, 2*pi); r = .62+.45*g.random(); q_ = .05+.13*g.random()**2; hewn('Chip', f, (cos(an)*r, sin(an)*r, .3-2.3*t), (q_, q_*.8, q_*1.2), 'stone', 80+i, .02, q_*.8, 9, rot('X', g.uniform(0, 90))@rot('Z', g.uniform(0, 90)))
    [lightning('Arm bolt', (g.normal()*.1, g.normal()*.1, .15), (g.normal()*.2, g.normal()*.2, -1.7), 'hot', 20+i, .034, .13, 1, f) for i in range(4)]; [lightning('Arm bolt', (-.16+g.normal()*.1, g.normal()*.1, .4), (-.1, 0, -1.0), 'hot', 30+i, .034, .13, 1, a) for i in range(3)]; tubes('Arm heart', [([(-.16, 0, .3), (-.12, 0, -.9)], .07)], 'hot', a, 8); tubes('Fore heart', [([(0, 0, .1), (0, 0, -1.6)], .08)], 'hot', f, 8)
    for n in 'RL': s = SD(n); l, h = J['Leg'+n], J['Shin'+n]; hewn('Thigh'+n, l, (0, 0, -.46), (.50, .50, .57), 'basalt', 12+s, .02, .10, 14); hewn('Shin'+n, h, (0, 0, -.48), (.50, .50, .53), 'basalt', 15+s, .02, .12, 16)
    hd = J['Head']                                                          # no face: a round hole into nothing, with a burning rim
    def head(P): d = (np.abs(P-np.array([0, 0, .63], 'f4'))-np.array([.64, .62, .64], 'f4')).max(-1); g = np.random.default_rng(3); d = d+.018*fnoise(P, 2.4, 6, 3)+.007*fnoise(P, 12., 9, 2); hole = np.maximum(np.hypot(P[..., 0], P[..., 2]-.64)-.445-.02*fnoise(P, 7., 5, 2), P[..., 1]-.35); d = np.maximum(d, -hole); a = np.abs(P[..., 0]); d = np.maximum(d, a*.6+P[..., 2]*.8-1.32+.03*fnoise(P, 3., 1, 2)); return np.maximum(d, a*.8-P[..., 2]*.6-.40)
    sculpt('Head block', head, (-.75, -.75, -.1), (.75, .75, 1.4), .012, 'basalt', hd); an = np.linspace(0, 2*pi, 61)[:-1]; o = mesh('Nothing', [(.47*cos(q_), -.44, .64+.47*sin(q_)) for q_ in an], [tuple(range(60))], 'void', hd); an = np.linspace(0, 2*pi, 160); g2 = np.random.default_rng(4); r_ = .385+.006*np.sin(an*7)+.004*np.sin(an*17+1); th = .012+.030*np.clip(np.sin(an*.5+2.2), 0, 1)**2+.016*np.clip(np.sin(an*.5+.4), 0, 1)**6; tubes('Eclipse', [(np.stack([np.cos(an)*r_, 0*an-.52, .64+np.sin(an)*r_], 1), th)], 'ring', hd, 10)
    tubes('Flares', [(np.array([(cos(q_)*(.39+t*l_), -.52, .64+sin(q_)*(.39+t*l_)+.02*sin(t*3)) for t in np.linspace(0, 1, 8)]), .010*(1-np.linspace(0, 1, 8))+.001) for q_, l_ in zip(g2.uniform(0, 2*pi, 34), .03+.12*g2.random(34)**2)], 'ring', hd, 5)
    for i in range(7):                                                      # a crown that broke and never fell
        t = (i-3)/3; L = (1.05, 1.55, 1.95, 2.55, 2.05, 1.45, 1.15)[i]; x = t*.98; e = empty('Crown', (x, .06+.22*t*t, 1.62+.12*(1-t*t)), (-7, t*24, 20*sin(i*2.3)), hd); w = .150-.02*abs(t); ph = np.linspace(0, 2*pi, 7)[:-1]+i; v = [(cos(q_)*w*1.0, sin(q_)*w*.62, 0) for q_ in ph]+[(cos(q_)*w*(1.12+.1*sin(q_*3+i)), sin(q_)*w*.72, L*.30) for q_ in ph]+[(cos(q_)*w*.55, sin(q_)*w*.40, L*.72) for q_ in ph]+[(.03*sin(i), 0, L), (0, 0, -.30-.1*abs(sin(i*3)))]; f_ = [(r*6+j, r*6+(j+1) % 6, (r+1)*6+(j+1) % 6) for r in range(2) for j in range(6)]+[(r*6+j, (r+1)*6+(j+1) % 6, (r+1)*6+j) for r in range(2) for j in range(6)]+[(12+j, 12+(j+1) % 6, 18) for j in range(6)]+[((j+1) % 6, j, 19) for j in range(6)]; mesh('Shard', v, f_, 'glass', e, False)
    clothsim('Cloak', T, 'cloak', 1.16, 7.2, 2.02, .57, (((1.25, .62, .50), 620, 5.), ((.3, 1., .9), 180, 8.)), 7, 120, 190, 52, 1.75, .50, 3., (tor,), grav=.35, fly=(1., .22, .16), wave=.26)
    for i, (w, z, y) in enumerate(((1.12, 2.02, .02), (1.10, 1.86, -.08))): t = np.linspace(-pi*.02, pi*1.02, 60); tube('Cloak roll', np.stack([w*np.cos(t), y-.52*np.sin(t), z-.18*np.sin(t)**2+.03*np.sin(t*6+i*2)], 1), .14+.03*np.sin(t*5+i), 'cloak', T, 24, prof=lambda s, a, i=i: 1+.17*np.sin(a*5+s*9+i)+.10*np.sin(a*11-s*14))
    for s in (-1, 1): sculpt('Clasp', lambda P: ell(P, (s*.80, -.46, 1.80), (.20, .10, .20))-.012*fnoise(P, 6., 2, 2), (s*.80-.3, -.65, 1.5), (s*.80+.3, -.25, 2.1), .016, 'iron', T)
    an = np.linspace(0, pi, 15); links = []                                  # a chain across the chest
    for i in range(13): p = np.array([-.74+1.48*i/12, -.62, 1.66-.36*sin(pi*i/12)]); d_ = np.array([1., 0, -.36*pi/1.48*cos(pi*i/12)]); d_ /= np.linalg.norm(d_); sd_ = np.array([0, 1., 0]) if i % 2 else np.cross(d_, [0, 1., 0]); q_ = np.linspace(0, 2*pi, 25); links.append((p+np.outer(np.cos(q_)*.095, d_)+np.outer(np.sin(q_)*.055, sd_), .022))
    tubes('Chain', links, 'iron', T, 8); [lightning('Bolt', a, b, 'hot', 60+i, .024) for i, (a, b) in enumerate((((-.9, .3, 6.6), (-3.4, .8, 9.2)), ((1.0, .3, 6.4), (3.6, .9, 8.6)), ((1.6, -.2, 1.9), (3.9, .3, -.6)), ((-2.4, -1.4, 1.0), (-4.0, -.6, -1.4))))]
    return dict(rim=(1., .11, .04), key=(.66, .78, 1.), back=(1., .055, .012), aura=((1.25, .075, .018), 1.))

# ---------------------------------------------------------------- the picture
K = dict(A=king, B=seraph)[FOE](); [setattr(o, 'pass_index', 1) for o in PARTS()]; bpy.context.view_layer.update(); hp = np.array(J['Head'].matrix_world@V((0, -.3, .6)))
_p = _s[_s.index('world((.004'):_s.index("if VIEW == 'face'")]; _p = _p.replace("1050 if FOE != 'B' else 480", "1700 if FOE != 'B' else 820").replace("130 if FOE != 'B' else 60", "260 if FOE != 'B' else 60"); exec(compile(_p, 'stage', 'exec'))
g = np.random.default_rng(12); rockm('debris', (.050, .048, .050), (.020, .019, .021), K['rim'], 5., 1.5, .014, (.60, .70)); 
for i in range(30): a_ = g.uniform(0, 2*pi); r_ = g.uniform(2.6, 6.5); q_ = .05+.42*g.random()**3; hewn('Rock', None, (cos(a_)*r_, g.uniform(-2.5, 8), 3+sin(a_)*r_*1.2), (q_, q_*.75, q_*1.15), 'debris', 200+i, max(.02, q_*.06), q_*.8, 12, rot('X', g.uniform(0, 90))@rot('Z', g.uniform(0, 90)))
VC = dict(A=dict(full=((-2.4, -15.0, .1), (.15, 0, 3.75), 39, -4), back=((9.5, 11, 5.5), (0, 0, 3.4), 40, 4), face=((-.95, -5.6, 3.7), (0, 0, 4.85), 60, -3)), B=dict(full=((2.0, -16.4, .3), (0, 0, 3.6), 41, 3), back=((-10, 12, 6), (0, 0, 3.6), 38, -3), face=((1.25, -5.4, 3.9), (.05, 0, 4.75), 60, 3)))[FOE][VIEW]; camera(VC[0], VC[1], VC[2], VC[3], 3.2, tuple(hp))
import json; from bpy_extras.object_utils import world_to_camera_view as wc; r_ = S.render; r_.resolution_x, r_.resolution_y = 1440, 2160; bpy.context.view_layer.update(); q_ = [wc(S, S.camera, V(p)) for p in (tuple(J['Torso'].matrix_world@V((0, 0, 1.2))), (0, 0, 0))]; json.dump(dict(core=[q_[0].x*2-1, q_[0].y*2-1, q_[0].z], lens=VC[2], col=K['aura'][0], amt=K['aura'][1]), open(OUT+'/out.json', 'w')); S.view_layers[0].use_pass_object_index = True
shoot(z=True)
