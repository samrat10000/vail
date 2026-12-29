"""COLOSSUS: four designs for the giant machine. Runs inside freefall/film/ff.py (SET=c SHOT=1..4), see beast.sh.
Each giant is built about 10 units tall on joints, then scaled by BS (13), so it stands 130 units over a street where Veil is 5.6."""
BS = 13.; BJ = {}
def m_cube(c=.965):
    v, idx = [], {}
    for i, s in enumerate((a, b, d) for a in (-1, 1) for b in (-1, 1) for d in (-1, 1)):
        for ax in range(3): idx[s, ax] = len(v); v.append([s[k] if k == ax else s[k]*c for k in range(3)])
    f = []; S_ = (-1, 1)
    for ax in range(3):
        b, d = [k for k in range(3) if k != ax]
        for s in S_:
            q = []
            for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1)): t = [0, 0, 0]; t[ax] = s; t[b] = x; t[d] = y; q.append(idx[tuple(t), ax])
            f.append(q)
        for x in S_:
            for y in S_: p, r = [0, 0, 0], [0, 0, 0]; p[ax], r[ax] = -1, 1; p[b] = r[b] = x; p[d] = r[d] = y; p, r = tuple(p), tuple(r); f.append([idx[p, b], idx[p, d], idx[r, d], idx[r, b]])
    v = np.array(v, 'f4'); o = []
    for q in f: a, b, c_ = v[q[0]], v[q[1]], v[q[2]]; o.append(q if np.cross(b-a, c_-a)@v[q].mean(0) > 0 else q[::-1])
    return v, np.array(o)
def m_put(name, X, mat, par, warp=None):
    """many chamfered boxes: X is a list of (centre, half size[, 3x3 turn])"""
    if not X: return
    v, f = m_put.cube; A = np.array([np.column_stack([(x[2] if len(x) > 2 else np.eye(3))@np.diag(x[1]), x[0]]) for x in X], 'f4'); w = (np.einsum('nij,vj->nvi', A[:, :, :3], v)+A[:, None, :, 3]).reshape(-1, 3); F_ = (f[None]+(np.arange(len(A))*len(v))[:, None, None]).reshape(-1, 4); return mesh(name, warp(w) if warp else w, F_, mat, par, False)
def m_split(g, a, b, c, d, m):
    """cut a rectangle into plates of uneven size"""
    w, h = b-a, d-c
    if (w < m*1.5 and h < m*1.5) or (max(w, h) < m*2.6 and g.random() < .22): return [(a, b, c, d)]
    if w > h: k = a+w*g.uniform(.32, .68); return m_split(g, a, k, c, d, m)+m_split(g, k, b, c, d, m)
    k = c+h*g.uniform(.32, .68); return m_split(g, a, b, c, k, m)+m_split(g, a, b, k, d, m)
def m_block(par, loc, h, seed, rot_=(0, 0, 0), m=.42, warp=None, open_=.16, mat='arm', mat2='arm2', skip=(), thick=1., lampn=5):
    """one part of the machine: a dark iron core under plates of uneven size, open panels with works inside, bolts, small lamps"""
    g = np.random.default_rng(seed); e = empty('Part', loc, rot_, par); h = np.array(h, float); m = m*1.05; P1, P2, Dk, Bo, La = [], [], [], [], []; Dk.append(((0, 0, 0), h*.965))
    for ax in range(3):
        b, d = [k for k in range(3) if k != ax]
        for s in (-1, 1):
            if (ax, s) in skip: continue
            half = m_split(g, 0., h[b], -h[d], h[d], m); mid = [(-w_, w_, v0, v1) for _, w_, v0, v1 in [q_ for q_ in half if q_[0] == 0. and q_[1] < h[b]*.45]]; base = [q_ for q_ in half if not (q_[0] == 0. and q_[1] < h[b]*.45)]; op = g.random(len(base)+len(mid)) < open_; tk = g.choice((.030, .036, .060), p=(.45, .35, .20), size=len(op)); m2 = g.random(len(op)) < .10; cells = []
            for i_, q_ in enumerate(base+mid): cells += [(q_, i_)]+([((-q_[1], -q_[0], q_[2], q_[3]), i_)] if i_ < len(base) else [])
            for (u0, u1, v0, v1), i_ in cells:                               # both halves of a face mirror each other, like something engineered
                c = np.zeros(3); c[ax] = s*h[ax]; c[b] = (u0+u1)/2; c[d] = (v0+v1)/2; q = np.zeros(3); q[b] = (u1-u0)/2-.009; q[d] = (v1-v0)/2-.009
                if q[b] < .02 or q[d] < .02: continue
                if op[i_]:                                       # an open panel: frame, pipes and small works
                    for _ in range(int(7+40*q[b]*q[d])): z = np.zeros(3); z[ax] = g.uniform(.01, .05); z[b] = g.uniform(.02, .3)*q[b]+.008; z[d] = g.uniform(.02, .3)*q[d]+.008; p = c.copy(); p[b] += g.uniform(-1, 1)*(q[b]-z[b]); p[d] += g.uniform(-1, 1)*(q[d]-z[d]); Dk.append((p, z))
                    lo = b if q[b] > q[d] else d; sh = d if lo == b else b
                    for k in range(g.integers(2, 5)): z = np.zeros(3); z[ax] = .02; z[lo] = q[lo]*.96; z[sh] = .012; p = c.copy(); p[sh] += g.uniform(-.8, .8)*q[sh]; p[ax] += s*.05; P2.append((p, z))
                    continue
                t = thick*tk[i_]; q[ax] = t; (P2 if m2[i_] else P1).append((c, q))
                if min(q[b], q[d]) > .075:
                    for x in (-1, 1):
                        for y in (-1, 1): p = c.copy(); p[ax] += s*t; p[b] += x*(q[b]-.035); p[d] += y*(q[d]-.035); z = np.full(3, .011); Bo.append((p, z))
                    if i_ % 3 == 0: z = q*.72; z[ax] = .012; p = c.copy(); p[ax] += s*t; P1.append((p, z))
                    elif i_ % 4 == 1:
                        lo = b if q[b] > q[d] else d; sh = d if lo == b else b
                        for k in np.linspace(-.6, .6, 5): z = np.zeros(3); z[ax] = .014; z[lo] = q[lo]*.7; z[sh] = q[sh]*.055; p = c.copy(); p[ax] += s*t; p[sh] += k*q[sh]; Dk.append((p, z))
    for _ in range(lampn): ax = g.integers(3); s = g.choice((-1, 1)); p = g.uniform(-.9, .9, 3)*h; p[ax] = s*(h[ax]+.05); La.append((p, (.016, .016, .016)))
    m_put('Core iron', Dk, 'dark', e, warp); m_put('Plates', P1, mat, e, warp); m_put('Plates b', P2, mat2, e, warp); m_put('Bolts', Bo, 'chrome', e, warp); m_put('Lamps', La, 'warn', e, warp); return e
def m_piston(par, a, b, r=.10):
    a, b = np.array(a, float), np.array(b, float); d = b-a; tubes('Sleeve', [([a, a+d*.08, a+d*.09, a+d*.55, a+d*.56, a+d*.60], [r*1.25, r*1.25, r, r, r*1.18, r*1.18])], 'arm2', par, 18); tubes('Rod', [([a+d*.5, b], r*.62)], 'chrome', par, 18); tubes('End', [([b-d*.06, b+d*.02], r*1.15)], 'dark', par, 18)
def m_cable(par, L, mat='rubber'):
    it = []
    for a, b, sag, r in L: t = np.linspace(0, 1, 22)[:, None]; P = np.array(a)*(1-t)+np.array(b)*t; P[:, 2] -= sag*4*(t*(1-t))[:, 0]; it.append((P, r))
    tubes('Cables', it, mat, par, 10)
def m_ring(par, c, R, r0, w, n, mat, tooth=.10, rot_=(90, 0, 0), duty=.5):
    """a toothed iron ring: outer R, inner r0, half width w"""
    e = empty('Ring', c, rot_, par); N_t = n*8; a = np.linspace(0, 2*pi, N_t, endpoint=False); ph = (np.arange(N_t) % 8)/8; Ro = R+tooth*(ph < duty); ch = .02*R; pr_ = [(r0, -w), (Ro-ch, -w), (Ro, -w+ch), (Ro, w-ch), (Ro-ch, w), (r0, w)]; v = np.stack([np.stack([np.cos(a)*p, np.sin(a)*p, 0*a+z], 1) for p, z in pr_]); i, j = np.meshgrid(np.arange(6), np.arange(N_t), indexing='ij'); f = np.stack([i*N_t+j, i*N_t+(j+1) % N_t, ((i+1) % 6)*N_t+(j+1) % N_t, ((i+1) % 6)*N_t+j], -1).reshape(-1, 4); mesh('Toothed ring', v.reshape(-1, 3), f[:, ::-1], mat, e, False)
    m_put('Ring bolts', [((cos(q)*(R*.55+r0*.45), sin(q)*(R*.55+r0*.45), s*w), (.03*R, .03*R, .025*R)) for q in np.linspace(0, 2*pi, n, endpoint=False) for s in (-1, 1)], 'chrome', e); return e
def m_joint(par, p, r, w, rot_=(0, 90, 0)): m_ring(par, p, r, r*.30, w, 16, 'arm2', r*.07, rot_); m_ring(par, p, r*.62, r*.1, w*1.22, 9, 'dark', r*.06, rot_); m_ring(par, p, r*.26, .01, w*1.34, 6, 'chrome', 0, rot_)
def m_chain(par, a, b, s=.12, mat='chrome', sag=0.):
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b-a); n = max(3, int(L/(s*1.45))); an = np.linspace(0, 2*pi, 17); it = []; d = (b-a)/L; u = np.cross(d, (0, 1, .1)); u /= np.linalg.norm(u); w = np.cross(d, u)
    for i in range(n): t = (i+.5)/n; c = a+(b-a)*t-np.array((0, 0, sag*4*t*(1-t))); q = u if i % 2 else w; it.append((c+np.outer(np.cos(an)*s, d)+np.outer(np.sin(an)*s*.58, q), s*.19))
    tubes('Heart chain', it, mat, par, 8)
def m_cabin(par, loc, s=.30, rot_=(0, 0, 0)):
    """the glass room of the man who built it: warm light, his outline inside"""
    e = empty('Cabin', loc, rot_, par); X = [((x*s, -s*.8, 0), (.022*s*2, .03, s)) for x in (-1, -.5, 0, .5, 1)]+[((0, -s*.8, z*s), (s*1.05, .035, .03)) for z in (-1, 1)]+[((0, 0, z*s*1.08), (s*1.15, s*.95, s*.10)) for z in (-1, 1)]; m_put('Cabin frame', X, 'arm2', e); mesh('Cabin light', [(-s, s*.5, -s), (s, s*.5, -s), (s, s*.5, s), (-s, s*.5, s)], np.array([(0, 1, 2, 3)]), 'room', e); m_put('The man', [((s*.05, 0, -s*.35), (s*.20, s*.12, s*.55)), ((s*.05, 0, s*.38), (s*.13, s*.12, s*.15)), ((-s*.24, 0, -s*.25), (s*.06, s*.1, s*.36)), ((s*.34, 0, -s*.25), (s*.06, s*.1, s*.36))], 'black', e)
def m_mats(glow, arm=(.046, .048, .053), arm2=(.115, .095, .070), rust=(.095, .034, .012), e=30.):
    metal('arm', arm, dark=(.008, .008, .009), r=.40, scale=1.4, wear=.75, hammer=.12, rust=rust, edge=.010, tone=(.42, .42, .43)); metal('arm2', arm2, dark=(.010, .008, .006), r=.36, scale=1.8, wear=.8, hammer=.10, rust=tuple(x*.7 for x in rust), edge=.010, tone=(.62, .50, .34)); metal('dark', (.028, .028, .031), r=.50, scale=2., wear=.35, hammer=.2, rust=(.040, .016, .008)); metal('chrome', (.40, .39, .37), r=.24, scale=2., wear=.6, hammer=.03, rust=(.10, .045, .018)); pbr('rubber', (.012, .012, .013), .55); pbr('black', (0, 0, 0), 1., spec=0.)
    emit('warn', (1., .10, .03), 40.); emit('room', (1., .62, .26), 7.); emit('core', glow, e); emit('core2', glow, e*.30); emit('corew', tuple(.35+.65*x for x in glow), e*2.2); m_put.cube = m_cube()
def m_begin(y=92., yaw=0.):
    m_begin.old = set(bpy.data.objects); m_begin.om = set(M); BJ['R'] = empty('Beast', (0, y, 0), (0, 0, yaw)); return BJ['R']
def m_end():
    R = BJ['R']; R.scale = (BS,)*3
    for n in set(M)-m_begin.om:
        for x in M[n].node_tree.nodes:
            if x.type in ('BUMP', 'AMBIENT_OCCLUSION'): x.inputs['Distance'].default_value *= BS*.6
            if x.type == 'BEVEL': x.inputs['Radius'].default_value *= BS
    bpy.context.view_layer.update()
def m_glow(p, pw, c, r=6.): point('Glow', tuple(np.array(BJ['R'].location)+BS*np.array(p)), pw*.42, c, r).visible_glossy = False
def m_leg(R, s, hip, knee, ank, w1, w2, seed, foot=(.95, 1.35, .42), m=.42):
    """thigh, shin, foot with gears at the joints and pistons behind"""
    hip, knee, ank = [np.array((s*p[0], p[1], p[2]), float) for p in (hip, knee, ank)]
    for a, b, w, k in ((hip, knee, w1, 0), (knee, ank, w2, 1)):
        d = b-a; L = np.linalg.norm(d); ry = math.degrees(math.atan2(-d[0], -d[2])); rx = math.degrees(math.asin(np.clip(d[1]/L, -1, 1))); m_block(R, (a+b)/2, (w[0], w[1], L/2-.18), seed+k+(5 if s > 0 else 0), (rx, -ry if False else ry*-1, 0), m, (lambda v, q=w[2]: v*np.stack([1+q*v[:, 2], 1+q*v[:, 2], 1+0*v[:, 2]], 1)))
        m_joint(R, a, w[0]*.92, w[0]*1.02)
    m_joint(R, ank, w2[0]*.80, w2[0]*.95); m_block(R, (ank[0], ank[1]-.25, foot[2]), foot, seed+9, (0, 0, 0), m, (lambda v: v*np.stack([1-.22*v[:, 2], 1-.35*v[:, 2], 1+0*v[:, 2]], 1)))
    for x in (-1, 1): m_piston(R, hip+(x*w1[0]*.55, w1[1]*1.05, -.35), knee+(x*w1[0]*.5, w2[1]*1.15, -.5), .10); m_piston(R, knee+(x*w2[0]*.6, -w2[1]*1.0, -.45), ank+(x*w2[0]*.6, -w2[1]*1.0-.1, .15), .085)
# ================================================================ 1. FURNACE: a walking iron works. The belly door burns everything he is fed
def m_furnace():
    m_mats((1., .22, .035), e=34.); R = m_begin(94., 6)
    for s in (-1, 1): m_leg(R, s, (1.05, .1, 3.75), (1.35, -.35, 2.05), (1.30, .05, .72), (.66, .66, .06), (.80, .78, -.10), 20)
    m_block(R, (0, .1, 3.95), (1.25, .85, .50), 3); m_block(R, (0, .15, 5.85), (1.95, 1.25, 1.50), 5, (6, 0, 0), .5, lambda v: v*np.stack([1+.16*v[:, 2], 1+.10*v[:, 2], 1+0*v[:, 2]], 1), skip=((1, -1),))
    m_block(R, (0, -1.02, 7.02), (1.55, .30, .36), 7, (18, 0, 0), .4); fc = (0, -1.42, 5.55)          # the door
    m_ring(R, fc, 1.42, 1.08, .26, 28, 'arm2', .10); m_ring(R, (0, -1.60, 5.55), 1.20, 1.02, .16, 18, 'chrome', .05); e = empty('Door', fc, (90, 0, 0), R); an = np.linspace(0, 2*pi, 64, endpoint=False); mesh('Fire', np.vstack([[(0, 0, -.12)], np.stack([1.08*np.cos(an), 1.08*np.sin(an), 0*an-.12], 1)]), [(0, 1+i, 1+(i+1) % 64) for i in range(64)], 'corefire', e) if 'corefire' in M else None
    k = N('fire'); x = k.n('Emission'); a = k.noise(3.2, 9, rough=.7); b = k.noise(9., 6, rough=.7); k.l(k.mix(k.ramp(a, .42, .62), (1., .07, .008), (1., .42, .09)), x.inputs[0]); k.l(k.math('ADD', 2., k.math('MULTIPLY', k.math('MULTIPLY', k.ramp(a, .40, .66), k.ramp(b, .3, .7)), 52.)), x.inputs[1]); k.l(x.outputs[0], k.out.inputs[0]); M['fire'] = k.m
    mesh('Fire', np.vstack([[(0, 0, -.12)], np.stack([1.08*np.cos(an), 1.08*np.sin(an), 0*an-.12], 1)]), [(0, 1+i, 1+(i+1) % 64) for i in range(64)], 'fire', e)
    for i in range(10): q = 2*pi*i/10+.2; T = np.array([[cos(q), -sin(q), 0], [sin(q), cos(q), 0], [0, 0, 1.]]); mesh('Iris blade', [T@V_ for V_ in np.array([(1.12, -.36, .06), (1.12, .36, .06), (.40, .10, .10), (1.12, -.36, .14), (1.12, .36, .14), (.40, .10, .16)])], [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], 'arm', e, False)
    for s in (-1, 1):
        m_joint(R, (s*2.50, .05, 6.95), .82, .55); m_block(R, (s*2.86, .05, 7.25), (.78, 1.0, .80), 30+s, (0, s*14, 0), .45, lambda v: v*np.stack([1+.1*v[:, 2], 1+.1*v[:, 2], 1+0*v[:, 2]], 1)); m_block(R, (s*3.20, -.05, 5.60), (.52, .56, .80), 33+s, (6, s*-6, 0)); m_joint(R, (s*3.30, -.15, 4.65), .58, .62)
        m_block(R, (s*3.42, -.50, 3.40), (.78, .82, 1.05), 36+s, (14, s*-3, 0), .45, lambda v: v*np.stack([1-.16*v[:, 2], 1-.16*v[:, 2], 1+0*v[:, 2]], 1)); m_ring(R, (s*3.45, -.72, 2.42), 1.02, .3, .13, 20, 'arm2', .08, (14, 0, 0)); m_block(R, (s*3.47, -.86, 1.72), (.90, .92, .56), 39+s, (10, 0, s*4), .55, thick=1.4); [m_piston(R, (s*3.2+x, .62, 6.0), (s*3.42+x, .30, 3.9), .11) for x in (-.3, .3)]
        m_put('Knuckles', [((s*3.47+x, -1.80, 1.55), (.19, .16, .40)) for x in (-.66, -.22, .22, .66)], 'arm2', R); m_cable(R, [((s*1.7, 1.1, 7.0), (s*2.9, .9, 5.2), .5, .06), ((s*1.5, 1.2, 6.6), (s*2.9, .8, 4.2), .7, .05), ((s*1.3, -1.3, 4.5), (s*1.2, -.7, 3.4), .15, .07)])
    hd = empty('Head', (0, -1.05, 8.02), (12, 0, 0), R); m_block(hd, (0, 0, 0), (.66, .62, .56), 44, (0, 0, 0), .24, lambda v: v*np.stack([1+.12*v[:, 2], 1+.1*v[:, 2], 1+0*v[:, 2]], 1)); m_put('Slit', [((s*.27, -.72, .08), (.20, .03, .050), rot('Y', s*-12)) for s in (-1, 1)], 'corew', hd); m_put('Brow', [((0, -.70, .27), (.74, .16, .11)), ((0, -.66, -.10), (.60, .10, .07)), ((0, -.64, -.36), (.46, .14, .15))], 'arm2', hd); m_put('Teeth bars', [((x, -.76, -.24), (.035, .05, .13)) for x in np.linspace(-.42, .42, 7)], 'chrome', hd)
    for i, (x, h, r) in enumerate(((-2.05, 10.6, .32), (-1.30, 11.7, .38), (.05, 10.9, .30), (1.35, 12.1, .40), (2.10, 10.3, .32))): y = .95+.12*(i % 2); tubes('Stack', [([(x, y, 6.6), (x, y, 8.), (x, y, 8.02), (x, y, 8.2), (x, y, 8.22), (x, y, h-.35), (x, y, h-.34), (x, y, h)], [r*1.1, r*1.1, r*1.25, r*1.25, r, r*.92, r*1.15, r*1.15])], 'arm', R, 28); tubes('Bands', [([(x, y, z), (x, y, z+.07)], r*1.06) for z in np.arange(8.5, h-.5, .45)], 'arm2', R, 28); tubes('Stack glow', [([(x, y, h-.12), (x, y, h+.002)], r*1.0)], 'fire', R, 28); m_glow((x, y, h+.6), 9000, (1., .30, .06), 3)
    m_cabin(R, (1.30, -1.36, 7.55), .26, (0, 0, 10)); m_end(); m_glow((0, -2.6, 5.4), 900000, (1., .34, .08), 8.); m_glow((0, -3.4, 1.6), 260000, (1., .30, .07), 9.); return (1., .35, .10)
# ================================================================ 2. HEARTCAGE: tall and thin, open ribs round a stolen star on chains, a blank iron mask
def m_heart():
    m_mats((.16, 1., .42), arm=(.050, .055, .060), arm2=(.12, .125, .12), rust=(.045, .030, .018), e=26.); R = m_begin(90., -5)
    for s in (-1, 1): m_leg(R, s, (.62, .1, 4.9), (.92, -.75, 2.75), (.88, .25, .62), (.40, .44, .10), (.36, .40, -.05), 120, (.50, .95, .34), .30)
    m_block(R, (0, .15, 5.05), (.80, .50, .34), 103, m=.3); [m_block(R, (0, .42-.05*sin(i*.45), 5.55+.34*i), (.26-.008*i, .30, .13), 110+i, (0, 0, 0), .2) for i in range(10)]; c = np.array((0, -.42, 7.0))
    for i, (z, w, d) in enumerate(((5.72, .82, .78), (6.12, 1.12, 1.0), (6.55, 1.34, 1.16), (6.98, 1.46, 1.22), (7.42, 1.48, 1.16), (7.86, 1.38, 1.0))):
        for s in (-1, 1): t = np.linspace(0, 1, 40); an = pi*.5-t*pi*.80; P = np.stack([s*w*np.cos(an*1.0), .38-.0*t+d*(np.sin(an)-1)*.86, z+.20*np.sin(t*pi)-.42*t], 1); tube('Rib', P, .125*(1-.55*t)+.02, 'arm', R, 14, prof=lambda u, a: 1+.35*np.abs(np.cos(a))); m_put('Rib plates', [((P[k]+P[k+4])/2*np.array((1.045, 1.0, 1.)), (.05, .13, .085), rot('Z', -s*math.degrees(math.atan2(P[k+4][0]*s-P[k][0]*s, -(P[k+4][1]-P[k][1]))))) for k in range(4, 30, 6)], 'arm2', R)
    k = N('star'); x = k.n('Emission'); vo = k.noise(2.6, 9, rough=.7); lw = k.n('LayerWeight'); lw.inputs[0].default_value = .35; k.l(k.mix(k.ramp(vo, .42, .60), (.04, .75, .28), (.70, 1., .80)), x.inputs[0]); k.l(k.math('ADD', 5., k.math('MULTIPLY', k.ramp(vo, .42, .62), 40.)), x.inputs[1]); k.l(x.outputs[0], k.out.inputs[0]); M['star'] = k.m
    sculpt('Star', lambda P: ell(P, tuple(c), (.52, .52, .52))-.05*fnoise(P, 4., 3, 3), c-.7, c+.7, .02, 'star', R); g = np.random.default_rng(4)
    for i, p in enumerate(((-1.25, -.3, 7.7), (1.25, -.3, 7.7), (-1.3, -.3, 6.3), (1.3, -.3, 6.3), (0, .3, 8.4), (0, .3, 5.6))): d = np.array(p)-c; d /= np.linalg.norm(d); m_chain(R, c+d*.50, p, .085)
    for i in range(9): a = g.normal(size=3); a /= np.linalg.norm(a); a[1] = -abs(a[1])*.4; lightning('Heart bolt', c+a*.5, c+a*np.array((1.35, .9, 1.25)), 'corew', 300+i, .012, .18, 1, R)
    m_block(R, (0, .25, 8.42), (1.10, .40, .22), 130, m=.3)
    for s in (-1, 1):
        m_joint(R, (s*1.45, .2, 8.42), .42, .34); m_block(R, (s*1.62, .2, 8.62), (.46, .50, .30), 140+s, (0, s*20, 0), .3); m_block(R, (s*1.92, .0, 7.15), (.24, .26, 1.0), 143+s, (-8, s*-10, 0), .28); m_joint(R, (s*2.12, -.16, 6.02), .30, .32); m_block(R, (s*2.16, -.50, 4.75), (.27, .29, 1.10), 146+s, (16, s*-2, 0), .28, lambda v: v*np.stack([1-.12*v[:, 2], 1-.12*v[:, 2], 1+0*v[:, 2]], 1)); [m_piston(R, (s*1.92+q, .30, 7.8), (s*2.12+q, .10, 5.4), .06) for q in (-.14, .14)]
        for j in range(4): x = s*2.18+(j-1.5)*.19; b = np.array((x, -.85+.05*abs(j-1.5), 3.62)); P = np.array([b, b+(0, -.10, -.55), b+(.02*(j-1.5), -.06, -1.05), b+(.04*(j-1.5), .22, -1.70)]); tube('Finger', spline(P, 30), np.linspace(.095, .012, 30), 'arm2', R, 8, prof=lambda u, a: 1+.4*np.abs(np.cos(a))); m_put('Finger joint', [(P[k], (.10, .10, .06)) for k in (0, 1, 2)], 'dark', R)
        m_cable(R, [((s*.5, .5, 8.3), (s*1.9, .3, 6.6), .5, .04), ((s*.3, .55, 6.2), (s*.6, .4, 5.0), .1, .05), ((s*.4, .6, 7.8), (s*1.3, .5, 8.3), .4, .035)])
    def mask(P): a = np.abs(P[..., 0]); z = P[..., 2]; d = box(P, (0, 0, 0), (.46, .50, .82), .05); d = np.maximum(d, a*.90+(-z)*.42-.60); d = np.maximum(d, -P[..., 1]*.75+a*.62-.47); return np.maximum(d, -np.maximum(np.abs(a-.0)-.018-.02*(z > -.2)*(z+.2), np.maximum(-P[..., 1]-9, z-.55)*0+np.abs(z+.05)-.62))
    h = empty('Head', (0, -.35, 9.45), (14, 0, 0), R); sculpt('Mask', mask, (-.6, -.7, -.95), (.6, .6, .95), .012, 'arm', h); m_put('Split light', [((0, -.30, -.05), (.03, .05, .60))], 'corew', h); m_put('Mask bands', [((0, 0, z), (.50-.10*(z < 0), .53, .035)) for z in (.62, -.35)], 'arm2', h); [m_block(R, (0, .05, 8.72+.17*i), (.20, .22, .065), 160+i, m=.2) for i in range(3)]
    for i in range(9): t = (i-4)/4; L = (.7, 1.05, 1.5, 2.0, 2.6, 2.0, 1.5, 1.05, .7)[i]; a = D(t*52); b = np.array((sin(a)*.42, .10, .70+.12*cos(a))); q = b+L*np.array((sin(a)*.85, .22, cos(a))); tubes('Pylon', [([b, b+(q-b)*.6, q], [.060, .040, .006])], 'arm2', h, 6); tubes('Coils', [([b+(q-b)*u, b+(q-b)*(u+.03)], .085*(1-u*.7)) for u in np.arange(.12, .8, .10)], 'chrome', h, 12)
    m_cabin(R, (0, -.72, 8.50), .20); m_end(); m_glow((0, -1.9, 7.0), 700000, (.35, 1., .55), 7.); m_glow((0, -2.6, 2.4), 200000, (.30, 1., .50), 9.); return (.45, 1., .62)
# ================================================================ 3. MAW: a six-legged tunnel eater. The whole front is a turning mouth
def m_maw():
    m_mats((1., .06, .02), arm=(.044, .042, .042), arm2=(.17, .125, .045), rust=(.11, .036, .010), e=30.); R = m_begin(104., 4); mc = np.array((0, -2.2, 6.1)); e = empty('Mouth', tuple(mc), (90-12, 0, 0), R)
    for i, (Ro, ri, w, z, n, mat) in enumerate(((2.95, 2.45, .42, -.30, 40, 'arm'), (2.50, 2.05, .34, -.55, 32, 'arm2'), (2.08, 1.62, .32, -.85, 26, 'arm'), (1.64, 1.20, .30, -1.20, 20, 'arm2'), (1.22, .80, .28, -1.55, 14, 'arm'))):
        m_ring(e, (0, 0, z), Ro, ri, w, n, mat, .07, (0, 0, i*9)); T = []
        for q in np.linspace(0, 2*pi, n, endpoint=False)+i*.1: r_ = ri+.10; d = np.array((cos(q), sin(q), 0)); t = np.array((-sin(q), cos(q), 0)); b = d*r_+(0, 0, z+w); tip = d*(r_-.42)+(0, 0, z+w+.36); T.append(([b+d*.16-(0, 0, .1), b+(0, 0, .08), (b+tip)/2+d*.07+(0, 0, .06), tip], [.115, .105, .065, .008]))
        tubes('Teeth', T, 'chrome', e, 6)
    k = N('throat'); x = k.n('Emission'); a = k.noise(2.2, 9, rough=.7); k.l(k.mix(k.ramp(a, .42, .62), (1., .02, .004), (1., .25, .05)), x.inputs[0]); k.l(k.math('ADD', 3., k.math('MULTIPLY', k.ramp(a, .42, .64), 44.)), x.inputs[1]); k.l(x.outputs[0], k.out.inputs[0]); M['throat'] = k.m; an = np.linspace(0, 2*pi, 48, endpoint=False); mesh('Throat', np.vstack([[(0, 0, -1.8)], np.stack([.95*np.cos(an), .95*np.sin(an), 0*an-1.9], 1)]), [(0, 1+i, 1+(i+1) % 48) for i in range(48)], 'throat', e)
    for i in range(18): q = 2*pi*i/18; tubes('Glow gap', [([(cos(q)*ro, sin(q)*ro, z), (cos(q+.22)*ro, sin(q+.22)*ro, z)], .03) for ro, z in ((2.47, -.02), (2.06, -.32), (1.63, -.62), (1.21, -.98))], 'core', e, 6)
    m_block(R, (0, 1.75, 6.7), (2.35, 1.7, 1.55), 203, (-10, 0, 0), .55, lambda v: v*np.stack([1-.10*np.abs(v[:, 2])+.0*v[:, 0], 1+0*v[:, 2], 1+0*v[:, 2]], 1), skip=((1, -1),)); m_block(R, (0, 4.2, 6.5), (1.75, 1.3, 1.2), 204, (4, 0, 0), .5); m_block(R, (0, .2, 8.45), (1.25, 1.35, .40), 205, (-10, 0, 0), .4)
    for i in range(9): a = D(-64+16*i); m_block(R, (sin(a)*3.05, -1.75, 6.1+cos(a)*3.05), (.34, .62, .20), 210+i, (0, math.degrees(a), 0), .3, thick=1.5)
    for s in (-1, 1):
        for j, (y, kx, ky, kz, fx, fy) in enumerate(((.2, 3.75, -1.6, 9.9, 3.15, -3.0), (1.6, 3.3, 2.2, 11.0, 3.3, 2.0), (3.2, 2.9, 5.6, 10.2, 3.2, 7.0))):
            a, kn, f = np.array((s*1.9, y, 6.9)), np.array((s*kx, ky, kz)), np.array((s*fx, fy, .35)); 
            for p, q, w, sd in ((a, kn, (.34, .38), 0), (kn, f, (.30, .34), 1)):
                d = q-p; L = np.linalg.norm(d); Q = V(d).to_track_quat('-Z', 'Y').to_euler(); m_block(R, (p+q)/2, (w[0], w[1], L/2-.1), 230+j*4+sd+(20 if s > 0 else 0), [math.degrees(v) for v in Q], .34, (lambda v, L=L, sd=sd: v*np.stack([1+(.22 if sd else -.08)*v[:, 2]/L*2, 1+(.22 if sd else -.08)*v[:, 2]/L*2, 1+0*v[:, 2]], 1)))
            m_joint(R, kn, .60, .52); m_joint(R, a, .62, .50); u = (kn-a)/np.linalg.norm(kn-a); m_piston(R, a+(0, 0, -.65), a+(kn-a)*.8+(0, 0, -.55), .13); m_piston(R, kn+(f-kn)*.10+(-s*.55, 0, 0), kn+(f-kn)*.62+(-s*.45, 0, 0), .11); tubes('Spike', [([f+(0, 0, 1.4), f+(0, 0, .5), f-(0, 0, .5)], [.42, .36, .03])], 'chrome', R, 8); m_cable(R, [(a+(0, .3, .5), kn+(0, .3, .3), .5, .05), (kn+(0, .4, 0), kn+(f-kn)*.5+(0, .45, 0), .3, .05)])
    m_cabin(R, (0, -.6, 9.35), .34); m_end(); m_glow((0, -3.6, 5.8), 420000, (1., .16, .05), 8.); m_glow((0, -4.2, 1.4), 240000, (1., .14, .04), 9.); return (1., .20, .08)
# ================================================================ 4. TAKER: he tears towers out of the city and wears them. A stopped clock for a face
def m_taker():
    m_mats((.80, .90, 1.), arm=(.080, .080, .082), arm2=(.20, .10, .055), rust=(.12, .038, .010), e=24.); R = m_begin(94., -6); g = np.random.default_rng(8); [windows('bw%d' % i, *a) for i, a in enumerate(((2.6, 3.4, .74, (1., .50, .16), 7.), (3.4, 4.0, .66, (1., .62, .28), 6.), (1.9, 3.6, .70, (1., .78, .50), 5.), (3.0, 3.0, .62, (1., .42, .12), 7.5)))]; stone('conc', (.20, .19, .175), (.10, .095, .09), .10); stone('brk', (.17, .16, .15), (.08, .075, .07), .2)
    def tow(loc, h, rot_, w, seed, dark=False):
        """a real tower, windows still lit, torn at both ends, clamped in iron"""
        e = empty('Tower part', loc, rot_, R); q = empty('unscale', parent=e); q.scale = (1/BS,)*3; H = np.array(h)*BS; rbox('Tower body', tuple(H), w, q, (0, 0, 0), .35, 2); G_ = np.random.default_rng(seed)
        hewn('Torn end', q, (0, 0, H[2]-.5), (H[0]*1.02, H[1]*1.02, 2.6), 'brk', seed, .55, 3.2, 30); hewn('Torn end', q, (0, 0, -H[2]+.5), (H[0]*1.02, H[1]*1.02, 2.4), 'brk', seed+1, .55, 3., 30); tubes('Bars', [([(x, y, s*(H[2]+1.)), (x+G_.normal()*1.2, y+G_.normal()*1.2, s*(H[2]+4.5+3*G_.random()))], .16) for s in (-1, 1) for x, y in G_.uniform(-.9, .9, (22, 2))*H[:2]], 'arm2', q, 5)
        X = [];
        for z in (-.52, .52):
            for s in (-1, 1): X += [((s*(h[0]+.05), 0, z*h[2]), (.07, h[1]+.12, .13)), ((0, s*(h[1]+.05), z*h[2]), (h[0]+.12, .07, .13))]
        m_put('Clamps', X, 'arm', e); m_put('Clamp bolts', [((x*h[0], -h[1]-.13, z*h[2]+y), (.035, .035, .035)) for x in np.linspace(-.85, .85, 6) for z in (-.52, .52) for y in (-.07, .07)], 'chrome', e); m_put('Straps', [((x*h[0]*.98, -h[1]-.06, 0), (.045, .045, h[2]*.9)) for x in (-1, 1)], 'arm2', e); return e
    for s in (-1, 1):
        tow((s*1.12, .1, 4.05-.0*s), (.66, .62, 1.05), (4, s*-5, 0), 'bw1' if s > 0 else 'bw0', 400+s); m_joint(R, (s*1.24, -.05, 2.78), .60, .70); tow((s*1.30, .0, 1.62), (.70, .66, .92), (-4, 0, 0), 'bw3' if s > 0 else 'bw2', 410+s); m_block(R, (s*1.32, -.25, .34), (.98, 1.35, .34), 420+s, m=.4, thick=1.4); [m_piston(R, (s*1.2+x, .85, 4.4), (s*1.3+x, .85, 2.0), .10) for x in (-.4, .4)]
        m_joint(R, (s*2.35, .05, 7.72), .72, .60); tow((s*2.95, .0, 6.35), (.50, .52, 1.05), (4, s*-9, 0), 'bw2' if s > 0 else 'bw3', 430+s); m_joint(R, (s*3.16, -.1, 5.12), .50, .60); tow((s*3.22, -.45, 3.75), (.62, .62, 1.10), (14, 0, 0), 'bw0' if s > 0 else 'bw1', 440+s); m_block(R, (s*3.25, -.85, 2.30), (.74, .78, .46), 450+s, (12, 0, 0), .4)
        for j in range(4): x = s*3.25+(j-1.5)*.40; m_put('Fingers', [((x, -1.25, 1.70), (.155, .20, .34)), ((x, -1.10, 1.10), (.14, .17, .34), np.array(Matrix.Rotation(D(-28), 3, 'X')))], 'arm2', R)
        m_cable(R, [((s*.9, .8, 7.9), (s*2.9, .6, 6.2), .9, .06), ((s*1.0, 1., 7.2), (s*3.1, .5, 5.0), .9, .05), ((s*.6, -.9, 5.2), (s*1.1, -.7, 4.2), .2, .06)])
    m_block(R, (0, .1, 5.20), (1.45, .80, .38), 460, m=.4); tow((-.98, .1, 6.75), (.76, .85, 1.35), (0, 3, 0), 'bw0', 470); tow((.98, .2, 6.60), (.78, .80, 1.25), (0, -4, 0), 'bw2', 474); m_block(R, (0, .0, 6.7), (.34, .95, 1.30), 478, m=.3); m_cabin(R, (0, -1.02, 6.55), .42)
    y0 = -.15; b = []                                                          # a bridge bent over the shoulders
    for yy in (-.62, .62):
        U = np.array([(x, yy+y0, 8.12+.30*cos(x*.55)) for x in np.linspace(-3.0, 3.0, 25)]); Lw = U-(0, 0, .46); b += [(U, .055), (Lw, .055)]+[([U[i], Lw[i]], .030) for i in range(25)]+[([U[i], Lw[i+1]], .024) for i in range(0, 24, 2)]+[([Lw[i], U[i+1]], .024) for i in range(1, 24, 2)]
    tubes('Bridge', b, 'arm2', R, 6); m_put('Deck', [((x, y0, 7.95+.30*cos(x*.55)), (.13, .62, .05), rot('Y', math.degrees(.165*sin(x*.55)))) for x in np.linspace(-3.0, 3.0, 25)], 'dark', R); m_put('Bridge lamps', [((x, -.80, 8.22+.30*cos(x*.55)), (.022, .022, .022)) for x in np.linspace(-2.9, 2.9, 13)], 'room', R)
    h = empty('Clock head', (0, -.30, 9.35), (8, 0, 5), R); q = empty('unscale', parent=h); q.scale = (1/BS,)*3; hewn('Clock tower', q, (0, 0, 0), (.80*BS, .72*BS, .82*BS), 'conc', 500, .30, 1.6, 20); m_ring(h, (0, -.78, .02), .70, .60, .09, 24, 'arm2', .03)
    an = np.linspace(0, 2*pi, 64, endpoint=False); k = N('dial'); x = k.n('Emission'); a = k.noise(2.4, 9, rough=.7); k.l(k.mix(k.ramp(a, .35, .65), (.72, .84, 1.), (1., .92, .78)), x.inputs[0]); k.l(k.math('ADD', 1.6, k.math('MULTIPLY', k.ramp(a, .3, .7), 3.2)), x.inputs[1]); k.l(x.outputs[0], k.out.inputs[0]); M['dial'] = k.m; mesh('Dial', np.vstack([[(0, -.80, .02)], np.stack([.61*np.cos(an), 0*an-.80, .02+.61*np.sin(an)], 1)]), [(0, 1+(i+1) % 64, 1+i) for i in range(64)], 'dial', h)
    tk = lambda q_, r0, r1, w: ((sin(q_)*(r0+r1)/2, -.83, .02+cos(q_)*(r0+r1)/2), (w, .02, (r1-r0)/2), rot('Y', math.degrees(q_))); m_put('Marks', [tk(2*pi*i/12, .46, .57, .022 if i % 3 else .04) for i in range(12)]+[tk(D(-38), -.10, .34, .034), tk(D(52), -.10, .48, .024)], 'black', h); m_put('Hub', [((0, -.85, .02), (.055, .03, .055))], 'chrome', h)
    v = []; [v.append((sx*.86, sy*.78, .82)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; v.append((.05, 0, 2.15)); mesh('Roof', v, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (3, 2, 1, 0)], 'arm', h, False); tubes('Spire', [([(.05, 0, 2.0), (.12, 0, 2.95)], [.05, .01])], 'chrome', h, 8); m_put('Eaves', [((0, -.80, .82), (.92, .06, .06)), ((0, .80, .82), (.92, .06, .06)), ((-.88, 0, .82), (.06, .84, .06)), ((.88, 0, .82), (.06, .84, .06))], 'arm2', h); [m_block(R, (0, .1, 8.40+.16*i), (.42, .42, .06), 510+i, m=.25) for i in range(2)]
    m_end(); m_glow((0, -2.0, 9.4), 160000, (.85, .92, 1.), 6.); m_glow((0, -2.2, 6.5), 60000, (1., .62, .28), 4.); return (.70, .82, 1.)
# ---------------------------------------------------------------- the pictures
FK = {4: .8, 3: 1.25, 2: 1.0}
def m_scene(fn, seed):
    def go(G):
        c = fn(); g = np.random.default_rng(seed); R = BJ['R']; p = np.array(R.location)
        [setattr(o, 'pass_index', 3) for o in bpy.data.objects if o.type == 'MESH' and o not in m_begin.old]
        rockm('debris', (.050, .048, .050), (.020, .019, .021), c, 0., 1.5, .014, (.60, .70)); G['rocks'](150, (0, p[1]-34, .6), (38, 30, .8), 3.0, 'debris', seed, 3., .7); G['rocks'](90, (0, 6, .15), (30, 26, .2), .8, 'debris', seed+1, 3., .7)
        col = bpy.data.collections.new('Giant'); [col.objects.link(o) for o in bpy.data.objects if o.type == 'MESH' and o.pass_index == 3]; k = FK.get(seed-39, 1.); q = p+(0, 0, 78)
        L_ = [lamp('RimL', p+(-95, 70, 135), q, 46, 2700000*k**.4, (.42, .62, 1.)), lamp('RimR', p+(100, 60, 110), q, 46, 2300000*k**.4, (.50, .68, 1.)), lamp('Key', p+(-85, -95, 150), q, 60, 520000*k, (.70, .80, 1.)), lamp('Side', p+(110, -60, 60), p+(0, 0, 60), 50, 300000*k, tuple(.35+.65*x for x in c)), lamp('Low', p+(10, -90, 6), p+(0, 0, 40), 40, 130000*k, tuple(.25+.75*x for x in c))]
        for l in L_: l.light_linking.receiver_collection = col; l.light_linking.blocker_collection = col
    return go
CB = dict(place='city', pargs=(9, 1, True, 3, 48., (90, 190))); SKC = dict(sun=(.30, .60, .74), cover=.46, storm=.6, alt=420, flash=0., off=(4200, 900), dark=.30, moon=1)
BV = dict(sv=(.27, .80, 21.), rot=(2, 0, 176), L=(-6, 26), R=(-6, 26), legs=(6, -6), bd=(14, 14, 10, 14), head=-10, cam=(-3, -52, 3.2), roll=-2, vk=1.25, aura={'1': .5}, sky=SKC, haze=(520., (.120, .066, .040), (.012, .020, .046), .85), world=((.020, .028, .048), 1.), **CB)
CAM = {1: dict(lens=22, at=(0, 94, 66)), 2: dict(lens=23, at=(0, 94, 68)), 3: dict(lens=20, at=(0, 94, 70)), 4: dict(lens=23, at=(0, 94, 68))}
SHOTS_ = {i+1: dict(BV, build=m_scene(f, 40+i), **CAM[i+1]) for i, f in enumerate((lambda: m_furnace(), lambda: m_heart(), lambda: m_maw(), lambda: m_taker()))}
