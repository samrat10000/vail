"""THE HUNT, chase rebuilt as one real place. chase.sh SHOT SCALE SAMPLES lo:hi:step
Everything lives in canyon coordinates (s along the canyon, n across, z up). Veil and the dragon really travel; the body of the dragon follows the track of its own head."""
import sys, os, re; from pathlib import Path; from math import degrees, atan2
CS = os.environ.get('CS', 'T'); os.environ['SHOT'] = '99'; HERE = Path(__file__).resolve().parent
src = (HERE/'hunt.py').read_text(encoding='utf8').split('# ---------------------------------------------------------------- canyon, river')[0]
REST = "SHOTS[99] = dict(v=(0, 0, 60), rot=(0, 0, 0), L=(0, 0), R=(0, 0), legs=(0, 0), head=0, h=(0, 0, 0), f=(0, -1, 0), ds=24, jaw=20, mk=1, eye=20, body=tuple((0, d, 0) for d in (34, 60, 95, 135, 180, 230, 290, 336)))\n"
src = src.replace('SH = SHOTS[N_]', REST+'SH = SHOTS[N_]', 1); exec(compile(src, 'hunt_prefix', 'exec'), globals())
mv = (HERE/'move.py').read_text(encoding='utf8'); A3 = lambda x: np.array(x, 'f8'); FPS = 24
def grab(a, b): i = mv.index(a); return mv[i:mv.index(b, i)]
exec(grab('def nearest', 'FPS = 24'), globals()); exec(grab('def tw(', 'hh = lambda'), globals())
exec(grab('def co(o)', '# body: every vertex'), globals())
# ---------------------------------------------------------------- the canyon line
sg_ = np.arange(-400, 2601, 1.); hx = lambda s: 78*np.sin(s/125.)+20*np.sin(s/52.+1); X0 = np.stack([hx(sg_), -sg_, 0*sg_], 1); T0 = np.gradient(X0, axis=0); T0 /= np.linalg.norm(T0, axis=1)[:, None]; N0 = np.stack([-T0[:, 1], T0[:, 0], 0*sg_], 1)
def lut(a, s): return np.stack([np.interp(s, sg_, a[:, i]) for i in range(3)], -1)
def W(s, n, z): s = np.asarray(s, 'f8'); r = lut(X0, s)+lut(N0, s)*np.asarray(n)[..., None]; r[..., 2] += z; return r
def width(s):
    w = 36+5*np.sin(s/37.)
    for c_, wd, a in ((880, 130, 34), (1235, 34, -13), (1560, 110, 26)): w = w+a*np.exp(-((s-c_)/wd)**2)
    return w
ARCH = 1235.
# ---------------------------------------------------------------- the story in numbers: s, n, z of each one
DUR, START = 17., 0.
SV = lambda t: float(tw(t, (-6, 60-630, 'l'), (3.4, 417, 'l'), (7., 748, 'l'), (10., 1040, 'l'), (13.2, 1372, 'l'), (14.1, 1440, 'o'), (17., 1448)))
def veil(t):
    n, z = tw(t, (0, (6, 6)), (1.6, (-5, -17)), (2.6, (-8, -20)), (3.6, (10, 2)), (4.6, (13, -8)), (5.7, (-9, 0)), (6.3, (-7, 0)), (6.75, (11, 12), 'b'), (7.3, (9, 10)), (8.2, (22, 4)), (9.2, (-18, -8)), (10.6, (3, -4)), (11.8, (0, -9)), (13.1, (-3, -4)), (14.0, (0, 22), 'i'), (17., (0, 235), 'l'))
    return W(SV(t), n, z)
def rel(q, s): return float(np.dot(q-lut(X0, s), lut(N0, s)))
def head(t):
    """nose of the dragon: Veil's own line, late, swinging wider; gap opens and closes"""
    g = float(tw(t, (0, 80), (2.4, 50), (4.6, 41), (6.1, 38), (6.52, 15, 'i'), (7.1, 46, 'o'), (8.2, 44), (9.4, 44), (11., 54), (12.3, 50), (13.2, 50)))
    if t < 13.2:
        td = t-g/100.; q = veil(td); loc = rel(q, SV(td))*1.25; zz = q[2]+3+float(tw(t, (1.8, 0), (2.8, 17), (4.6, 15), (5.6, 0))); m = float(tw(t, (5.8, 0), (6.5, 1, 'i'), (6.8, .6), (7.3, 0))); loc = loc*(1-m)-7*m; zz = zz*(1-m)+1*m
        a_ = float(tw(t, (11.3, 0), (12.2, 1), (12.8, 1), (13.2, 0))); return W(SV(t)-g, loc*(1-a_), zz*(1-a_)-2*a_)
    u = t-13.2; o = min(1., u/1.2); return W(float(tw(u, (0, 1322), (1.35, 1436, 'l'), (1.8, 1450, 'o'), (3.8, 1450)))+13*sin(u*2.4)*o, 14*sin(u*2.4+1.6)*o, float(tw(u, (0, -1), (1.1, -4), (1.9, 42, 'i'), (3.05, 158, 'l'), (3.35, 193, 'i'), (3.8, 186, 'o'))))
HIT, FLS = (6.52, 12.3, 16.55), (.5, 4.3, 6.52, 9.0, 12.3, 14.8, 16.55)
# ---------------------------------------------------------------- the cameraman: he flies too. Where he wants to be is a plan; mass, late eyes and shaking hands do the rest
def want(t):
    ds, n, z = tw(t, (-2, (112, 4, -20)), (0, (92, 4, -20)), (1.6, (3, 6, -20)), (2.4, (-28, 9, -28)), (3.1, (-42, 14, -29)), (3.8, (-38, 11, -28)), (4.5, (-26, -3, -24)), (5.2, (-6, -14, -14)), (5.9, (14, -5, -2)), (6.6, (16, 2, 4)), (7.0, (9, -3, 32)), (7.5, (-28, -6, 72)), (8.3, (-62, -7, 70)), (9.1, (-64, 2, 62)), (10.1, (-42, 14, 44)), (10.7, (-24, 9, 26)), (11.2, (-15, 5, 1)), (12.0, (-10, 5, -10)), (12.7, (16, 7, -14)), (13.3, (18, 9, -8)))
    p = W(SV(t)+ds, n, z)
    if t > 13: k_ = float(tw(t, (13, 0), (13.8, 1))); p = p*(1-k_)+(veil(t)+tw(t, (13, (14, -14, 6)), (14.2, (19, -15, 11)), (15.8, (14, -12, 19)), (16.5, (12, -11, 15)), (17, (15, -14, 11))))*k_
    return p
def look(t):
    """what the cameraman is trying to hold in frame"""
    v, h = veil(t), head(t); k_ = float(tw(t, (0, .25), (1.2, .0), (2.6, .0), (3.3, .62), (4.6, .75), (5.4, .62), (6.0, .42), (6.6, .45), (7.2, .5), (10., .35), (10.8, .0), (12.05, .0), (12.3, .85), (12.9, .75), (13.6, .40), (17, .36)))
    o = v*(1-k_)+h*k_; g_ = float(tw(t, (7., 0), (8., 1), (9.4, 1), (10.3, 0))); return o*(1-g_)+W(SV(t)-22, 0, -2)*g_
LENS = lambda t: float(tw(t, (0, 27), (1.5, 18), (2.6, 18), (3.2, 20), (5.2, 17), (6.1, 21), (6.9, 20), (8.2, 25), (10.4, 21), (12., 17), (12.6, 19), (14, 19), (16.4, 22), (17, 20)))
def film():
    """simulate him: 96 steps a second"""
    dt = 1/96.; ts = np.arange(-2, DUR+.3, dt); p = want(-2.); v = (want(-2+dt)-p)/dt; d = unit(look(-2.)-p); w = A3((0, 0, 0)); roll = rv = 0.; ln = LENS(0); out = []; r_ = np.random.default_rng(11); ph = r_.uniform(0, 6.28, (6, 9)); fq = np.array([.17, .31, .47, .83, 1.1, 1.46, 2.9, 3.5, 4.1]); am = np.array([.55, .45, .35, .30, .26, .20, .10, .09, .07])
    for t in ts:
        tg = want(t); vt = (want(t+dt)-tg)/dt; a = 46*(tg-p)+11.5*(vt-v); p, v = p+v*dt, v+a*dt                            # body: heavy, drifts wide, comes back
        e = unit(look(t-.10)+(look(t-.10)-look(t-.16))*.9-p); vd_ = unit(veil(t-.08)-p); an = np.arccos(np.clip(e@vd_, -1, 1)); lim = D(15 if not 7.6 < t < 10 else 24); e = e if an < lim else unit(vd_+(e-vd_*(e@vd_))/max(1e-6, np.linalg.norm(e-vd_*(e@vd_)))*np.tan(lim)); kq = 1+1.6*bump(t, 1.35, .15, 1.3)+1.6*bump(t, 11.95, .15, 1.0); w = w+(190*kq*(e-d)-20*kq**.5*w)*dt; d = unit(d+w*dt)                      # eyes: a tenth late, then overshoot
        f_ = unit(d); s_ = unit(np.cross(f_, (0, 0, 1)) if abs(f_[2]) < .97 else (1, 0, 0)); ra = float(np.clip(np.dot(a, s_)*(.11 if not 4.6 < t < 6.2 else .05), -22, 22)); rv += (34*(ra-roll)-8*rv)*dt; roll += rv*dt; ln += (LENS(t-.08)-ln)*dt*6
        sp = np.linalg.norm(v)/100; near = np.exp(-(np.linalg.norm(head(t)-p)/34)**2); N_s = (np.sin(2*pi*fq*t+ph)*am).sum(1); amp = .55+.5*min(sp, 1.4)+1.5*near
        hit = shake(t, *[(x+.03, k_) for x, k_ in zip(HIT, (1., 1.5, 1.1))]); out.append(np.r_[p+N_s[:3]*.13*amp+hit*.35, d, roll+N_s[3]*1.5*amp+hit[2]*2.2, (N_s[4]*.95*amp+hit[0]*1.5), (N_s[5]*.85*amp+hit[1]*1.7), ln])
    return ts, np.array(out)
CT, CF = film()
def cam(t):
    x = np.array([np.interp(t, CT, CF[:, i]) for i in range(10)]); p, d = x[:3], unit(x[3:6]); s_ = unit(np.cross(d, (0, 0, 1)) if abs(d[2]) < .985 else (1, 0, 0)); u_ = np.cross(s_, d); d = unit(d+s_*np.tan(np.radians(x[7]))+u_*np.tan(np.radians(x[8]))); return p, p+d*30, float(x[9]), float(x[6])
# ---------------------------------------------------------------- build the canyon
stone('rock', (.095, .104, .118), (.235, .255, .275), .16, None, bump=.9, lo=.15)
for x in M['rock'].node_tree.nodes:
    if x.type == 'BUMP': x.inputs['Distance'].default_value = min(x.inputs['Distance'].default_value, 1.8)
SR = (int(q_('S0', -390)), int(q_('S1', 1790))); FN = FL('FINE', 1.)
def wall(s_):
    s = np.arange(SR[0], SR[1], 1.0/FN); z = np.linspace(-54, 135, int(170*FN)); Y, Z = np.meshgrid(s, z, indexing='ij'); P0 = np.stack([np.full_like(Y, s_*30.), Y, Z], -1).astype('f4')
    nn = fnoise(P0*np.array([1, 1, .30], 'f4'), .030, 3+s_, 5); st = fnoise(P0*np.array([.2, .2, 1.6], 'f4'), .07, 9, 3); rg = 1-np.abs(fnoise(P0*np.array([1, 1, .2], 'f4'), .06, 21+s_, 4)); top = 95+22*fnoise(P0*np.array([0, 1, 0], 'f4'), .02, 31+s_, 3)
    w = width(Y)+.10*np.maximum(Z, 0)-nn*13-rg*7+np.round(st*5)/5*4+4-np.abs(fnoise(P0, .28, 5, 3))*2.2-np.abs(fnoise(P0, .9, 8, 2))*.7+np.maximum(Z-top, 0)*2.4-np.clip(-36-Z, 0, 12)*.8
    v = W(Y, s_*np.maximum(w, 15), Z).reshape(-1, 3); a, b = len(s), len(z); i, j = np.meshgrid(np.arange(a-1), np.arange(b-1), indexing='ij'); f = np.stack([i*b+j, (i+1)*b+j, (i+1)*b+j+1, i*b+j+1], -1).reshape(-1, 4); return mesh('Wall', v, f if s_ < 0 else f[:, ::-1], 'rock')
wall(-1); wall(1)
k = pbr('river', (.012, .020, .028), .17, 0, .6); k.l(k.bump(k.noise(.35, 8, rough=.68), 1., 1.6), k.b.inputs['Normal']); k.l(k.mix(k.ramp(k.noise(.14, 9, rough=.72), .53, .66), (.010, .020, .030), (.30, .38, .44)), k.b.inputs['Base Color'])
s = np.arange(SR[0], SR[1], 1.2); n = np.arange(-80, 80, 1.2); Y, Q_ = np.meshgrid(s, n, indexing='ij'); P0 = np.stack([Q_, Y*.6, 0*Y], -1).astype('f4'); a, b = Y.shape; i, j = np.meshgrid(np.arange(a-1), np.arange(b-1), indexing='ij')
mesh('River', W(Y, Q_, -45+fnoise(P0, .11, 3, 4)*1.7+np.abs(fnoise(P0, .4, 7, 3))*.6).reshape(-1, 3), np.stack([i*b+j, i*b+j+1, (i+1)*b+j+1, (i+1)*b+j], -1).reshape(-1, 4), 'river')
def haze(m, L=420., c_=(.30, .385, .49)):
    nt = M[m].node_tree; out = next(x for x in nt.nodes if x.type == 'OUTPUT_MATERIAL'); s0 = out.inputs['Surface'].links[0].from_socket; cd = nt.nodes.new('ShaderNodeCameraData'); a = nt.nodes.new('ShaderNodeMath'); a.operation = 'DIVIDE'; a.inputs[1].default_value = -L; nt.links.new(cd.outputs['View Distance'], a.inputs[0]); b = nt.nodes.new('ShaderNodeMath'); b.operation = 'EXPONENT'; nt.links.new(a.outputs[0], b.inputs[0]); em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (*c_, 1); mx = nt.nodes.new('ShaderNodeMixShader'); nt.links.new(b.outputs[0], mx.inputs[0]); nt.links.new(em.outputs[0], mx.inputs[1]); nt.links.new(s0, mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs['Surface'])
haze('rock'); haze('river'); CHK = []
def rockball(name, r, sd_): f = lambda p_: box(p_, (0, 0, 0), (.62, .5, .55), .05, rot('Z', sd_*37)@rot('X', sd_*71))+fnoise(p_, 1.1, sd_, 4)*.42+np.abs(fnoise(p_, 2.6, sd_+9, 3))*.14; o = sculpt(name, f, (-1.1,)*3, (1.1,)*3, .06, 'rock', smooth=False); o.scale = (r,)*3; return o
if True:                                                     # stone arch: two halves that break outwards
    pass; _ = 0; o = np.linspace(0, pi, 90); pth = W(ARCH+0*o, 27*np.cos(o), -16+33*np.sin(o)); 
if True:
    g = np.random.default_rng(3); base = [rockball('Chunk', 1, i) for i in range(8)]; [setattr(x, 'hide_render', True) for x in base]
    for i in range(560): th = g.uniform(0, pi); rr = 7*np.sqrt(g.random()); ph = g.uniform(0, 2*pi); p = W(ARCH+rr*cos(ph)*.9, (27+rr*sin(ph))*cos(th), -16+(33+rr*sin(ph))*sin(th)); o = base[i % 8].copy(); link_ = bpy.context.scene.collection.objects.link(o); o.hide_render = False; r = g.uniform(2.4, 6.0) if i < 270 else g.uniform(.5, 1.8); o.scale = (r,)*3; o.rotation_euler = g.uniform(0, 6, 3); d = unit(p-W(ARCH, 0, -6)); CHK.append((o, p.copy(), T0[int(ARCH+400)]*g.uniform(18, 75)+d*g.uniform(4, 30)+A3((0, 0, g.uniform(0, 16))), 12.28+abs(th-pi/2)*.07, g.uniform(-5, 5, 3), o.rotation_euler.copy()))
if True:
    g = np.random.default_rng(5); base = [rockball('Chunk', 1, i) for i in range(6)]; [setattr(x, 'hide_render', True) for x in base]
    for i in range(130): t1 = g.choice((4.5, 5.6))+g.uniform(0, .5); h_ = head(t1); sd_ = 1 if t1 < 5.4 else -1; s1 = -h_[1]; p = W(s1+g.uniform(-9, 9), sd_*(width(s1)-9), h_[2]+g.uniform(-14, 14)); o = base[i % 6].copy(); bpy.context.scene.collection.objects.link(o); r = g.gamma(2, .5)+.3; o.scale = (r,)*3; o.hide_render = False; CHK.append((o, p, -lut(N0, s1)*sd_*g.uniform(6, 26)+lut(T0, s1)*g.uniform(15, 60)+A3((0, 0, g.uniform(-4, 12))), t1, g.uniform(-6, 6, 3), o.rotation_euler.copy()))
g = np.random.default_rng(21); base = [rockball('Chunk', 1, 20+i) for i in range(6)]; [setattr(x, 'hide_render', True) for x in base]
for i in range(300):                                                # boulders and stone needles in the river
    s1 = g.uniform(-300, 1700); sd_ = g.choice((-1, 1)); r = g.gamma(2.2, 1.5)+1; o = base[i % 6].copy(); bpy.context.scene.collection.objects.link(o); o.name = 'Boulder'; o.hide_render = False; tall = g.random() < .18; o.scale = (r, r, r*(3.2 if tall else 1)); o.rotation_euler = (0, 0, g.uniform(0, 6)); o.location = V(W(s1, sd_*(width(s1)-g.uniform(8, 20)), -45+r*.2))
# lightning: real bolts behind the canyon, seen only while they flash
emit('bolt', (.70, .85, 1.), 60.); BOLT = []
for i, t0 in enumerate(FLS):
    g = np.random.default_rng(50+i); p_, a_, *_ = cam(t0+.06); d = a_-p_; d[2] = 0; d = unit(d); s_ = npa((d[1], -d[0], 0)); b0 = p_*npa((1, 1, 0))+d*620+s_*g.uniform(-70, 70)
    def zig(a, b, n, j): f = np.linspace(0, 1, n)[:, None]; k = np.cumsum(g.normal(size=(n, 3)), 0); k -= k[0]+(k[-1]-k[0])*f; return a+(b-a)*f+k*j
    m = zig(b0+npa((0, 0, 560)), b0+s_*g.uniform(-60, 60)+npa((0, 0, 20)), 42, 7.); it = [([tuple(x) for x in m], np.full(42, 1.5))]
    for _ in range(6): q0 = m[g.integers(5, 32)]; e = zig(q0, q0+s_*g.uniform(-130, 130)+npa((0, 0, -g.uniform(50, 160))), 16, 5.); it.append(([tuple(x) for x in e], np.linspace(.8, .15, 16)))
    o = tubes('Bolt', it, 'bolt', na=5); BOLT.append((t0, o))
# ---------------------------------------------------------------- the dragon rides its own track
def upframes(c, up): T_ = np.gradient(c, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; S_ = np.cross(T_, up); S_ /= np.linalg.norm(S_, axis=1)[:, None]+1e-9; return np.stack([T_, S_, np.cross(S_, T_)], -1)
C0 = np.array(C, 'f8'); FR0 = upframes(C0, npa((0, 0, 1))); SK = []; J0 = SH['jaw']; ARC = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C0, axis=0), axis=1))]; ARC = (ARC[-1]-ARC)*DS
for o in DRAG:
    if o.parent is MO: v = co(o); i_ = nearest(C0, v); SK.append((o, i_, np.einsum('nji,nj->ni', FR0[i_], v-C0[i_])))
TT = np.arange(-5, DUR+.3, 1/48.); HP = np.array([head(x) for x in TT])
HP = np.stack([np.convolve(np.pad(HP[:, i], 6, 'edge'), np.hanning(15)[1:-1]/np.hanning(15).sum(), 'valid') for i in range(3)], 1)
def track(t):
    """positions along the past track of the head, by distance"""
    ts = np.linspace(TT[0], t, 900); q_ = np.stack([np.interp(ts, TT, HP[:, i]) for i in range(3)], 1)[::-1]; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q_, axis=0), axis=1))]; return q_, L
def dragpose(t):
    q_, L = track(t); at_ = lambda a: np.stack([np.interp(a, L, q_[:, i]) for i in range(3)], -1); a = ARC+.0; c = at_(a); tz = np.clip(np.gradient(c, axis=0)[:, 2]/(np.linalg.norm(np.gradient(c, axis=0), axis=1)+1e-9), 0, 1)[:, None]; up = npa((0, 0, 1))*(1-tz)+npa((0, 1, 0))*tz; fr = upframes(c, up)
    k_ = np.clip((a-20)/110, 0, 1); ph = a*.045-t*7.5; c = c+fr[:, :, 1]*(k_*10*np.sin(ph))[:, None]+fr[:, :, 2]*(k_*5*np.sin(ph*.8+1))[:, None]; fr = upframes(c, up)
    for o, i_, l in SK: put(o, c[i_]/DS+np.einsum('nij,nj->ni', fr[i_], l))
    nose = c[-1]; f_ = unit(unit(fr[-1, :, 0])*.55+unit(veil(t)-nose)*.75); r_ = unit(np.cross(f_, up[-1])); u_ = np.cross(r_, f_); return nose, f_, r_, u_
JAW = lambda t: float(tw(t, (0, 20), (2.4, 32), (4.6, 16), (5.8, 36), (6.3, 50), (6.42, 51), (6.54, 2, 'i'), (6.8, 3), (7.6, 30), (11.6, 34), (12.2, 14), (12.6, 50, 'o'), (14, 26), (15.6, 42), (16.42, 53), (16.56, 2, 'i'), (17, 5)))
def veilpose(t):
    e = .04; v = veil(t); a, b = veil(t-e), veil(t+e); d = b-a; ac = veil(t+.12)-2*v+veil(t-.12); y = degrees(atan2(d[1], d[0]))+90; climb = degrees(atan2(d[2], np.hypot(d[0], d[1]))); sd_ = npa((d[1], -d[0], 0)); sd_ = sd_/(np.linalg.norm(sd_)+1e-6)
    bank = float(np.clip(-np.dot(ac, sd_)*9, -26, 26)); rl = (0, 0, 0); L, R_a, hd = (150, 12), (-42, 34), -22
    k_ = float(tw(t, (13.3, 0), (14., 1))); y0 = degrees(atan2(T0[1850, 1], T0[1850, 0]))+90; y = y*(1-k_)+y0*k_; climb = climb*(1-k_)+85*k_; L, R_a = tuple(A3(L)*(1-k_)+A3((172, -8))*k_), tuple(A3(R_a)*(1-k_)+A3((-14, 26))*k_)
    lean = 46-.45*max(0, climb); f_ = 4*sin(t*13); return (lean, bank, y), L, R_a, (24+f_, 6-f_), hd
# ---------------------------------------------------------------- light
def clouds():
    nt = S.world.node_tree; bg = nt.nodes['Background']; tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 2.2); no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 2.6; no.inputs['Detail'].default_value = 9; no.inputs['Roughness'].default_value = .58; no.inputs['Distortion'].default_value = .5; cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = .36; cr.color_ramp.elements[0].color = (.045, .065, .095, 1); cr.color_ramp.elements[1].position = .68; cr.color_ramp.elements[1].color = (.62, .74, .88, 1)
    nt.links.new(tc.outputs['Generated'], mp.inputs[0]); nt.links.new(mp.outputs[0], no.inputs['Vector']); nt.links.new(no.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], bg.inputs[0])
def sun(n, d, e, c_, a=3): l = bpy.data.lights.new(n, 'SUN'); l.energy = e; l.color = c_; l.angle = D(a); o = link(n, l); o.rotation_euler = V(d).to_track_quat('-Z', 'Y').to_euler(); return o
world((.30, .38, .48), 1.5, (.55, .65, .78)); clouds(); cp, ca, ln, rl = cam(START+DUR*.5); vd = unit(ca-cp); sun('Back', unit(npa((-vd[0]*.7, -vd[1]*.7, -.75))), 3.6, (.72, .86, 1.), 8); FLA = sun('Flash', (.3, .4, -.8), 0, (.75, .86, 1.), 2)
c = camera(tuple(cp), tuple(ca), ln, rl); c.data.clip_start = .1; c.data.clip_end = 4000; c.rotation_mode = 'QUATERNION'
LV = [(lamp('VK%d' % i, (0, 0, 0), (0, 1, 0), sz, pw, cl), of) for i, (sz, pw, cl, of) in enumerate(((3, 9000, (.9, .95, 1.), (-9, 5.5, 5.5)), (3, 9000, (.55, .78, 1.), (6, -6, 4)), (3, 7000, (.55, .78, 1.), (6, 6.5, -1))))]
LM = [(lamp('MK%d' % i, (0, 0, 0), (0, 1, 0), sz*DS, pw*DS*DS, cl), of) for i, (sz, pw, cl, of) in enumerate(((.5, 190, (.8, .92, 1.), (-1.35, 1.1, 1.2)), (.6, 330, (.55, .8, 1.), (1.2, -1.2, 1.3)), (.6, 60, (.45, .7, 1.), (-1.1, -1., -1.)))) ]
BLK = bpy.data.collections.new('Blockers'); [BLK.objects.link(o) for o in bpy.data.objects if o.type == 'MESH' and o.name.split('.')[0] not in ('Wall', 'River', 'Chunk', 'Arch', 'Boulder', 'Bolt')]
for o, _ in LV+LM: o.light_linking.blocker_collection = BLK
EYE = next(x for x in M['eye'].node_tree.nodes if x.type == 'BSDF_PRINCIPLED'); W0 = S.world.node_tree.nodes['Background'].inputs[1].default_value
def aim(o, p, at): o.location = V(p); o.rotation_euler = V(npa(at)-npa(p)).to_track_quat('-Z', 'Y').to_euler()
def rigid(t):
    rt_, L, R_a, lg, hd = veilpose(t); cfg.update(T=17.6+t, s=t, pose=dict(L=L, R=R_a, legs=(9, 12), head=hd, lean=0, twist=(0, 0, 0))); VV.update(cfg)
    J['Leg_L'].rotation_quaternion = Euler((D(lg[0]), D(8), 0)).to_quaternion(); J['Leg_R'].rotation_quaternion = Euler((D(lg[1]), D(-9), 0)).to_quaternion(); R3 = Euler([D(a) for a in rt_]).to_matrix(); VV.rig.rotation_euler = R3.to_euler(); v = veil(t); VV.rig.location = V(v)-R3@V((0, 0, 2.9))
    p, at, ln, rl = cam(t); q3 = (V(at)-V(p)).to_track_quat('-Z', 'Y')@Quaternion((0, 0, 1), D(rl))
    if c.get('lq'): q3.make_compatible(Quaternion(c['lq']))
    c['lq'] = list(q3); c.location = V(p); c.rotation_quaternion = q3; c.data.lens = ln; vd = unit(at-p); sd_ = unit(np.cross(vd, (0, 0, 1)) if abs(vd[2]) < .985 else (1, 0, 0)); u_ = np.cross(sd_, vd); h = head(t)
    for o, of in LV: aim(o, v+vd*of[0]+sd_*of[1]+u_*of[2], v)
    for o, of in LM: aim(o, h+(vd*of[0]+sd_*of[1]+u_*of[2])*DS, h)
    for o, p0, vel, t1, w, r0 in CHK:
        d = max(0, t-t1); o.location = V(p0+vel*d+A3((0, 0, -16*d*d))); o.rotation_euler = [r0[i]+w[i]*d for i in range(3)]
    return p
def headset(t, n_, f_, r_, u_):
    HD.matrix_basis = Matrix.Translation(V(n_/DS+f_*.30-u_*.10))@Matrix((V(r_), V(f_), V(u_))).transposed().to_4x4()@Matrix.Scale(.62, 4); JE.matrix_basis = Matrix.Translation(V((0, .05, -.22)))@Matrix.Rotation(D(-(JAW(t)-J0)), 4, 'X')@Matrix.Translation(V((0, -.05, .22)))
MOV = [VV.rig, HD, JE, c]+[x[0] for x in CHK]+[J[x] for x in F['PIV']]
def rkey(o, f): o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler', frame=f)
_k = (R_/'kit.py').read_text(encoding='utf8'); src_ = _k[_k.index('def shoot('):_k.index('# ------------------------------------------------------------ bodies')].replace('1440, 2160', '1080, 1920').replace('r.threads = 13', 'r.threads = 7').replace("bpy.ops.render.render(write_still=True)", "None"); exec(src_, globals()); shoot(bounces=3, transparent=False, z=True)
exec(grab('def gpu()', "q3 = q_("), globals()); gpu(); r = S.render; r.fps = FPS; r.use_motion_blur = True; r.motion_blur_shutter = .5; S.view_layers[0].use_pass_z = True
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'; lo, hi, st = [int(x) for x in os.environ['ANIM'].split(':')]; lst = list(range(lo, min(hi, round(DUR*FPS)), st))
for f in sorted({g_ for f in lst for g_ in (f-1, f, f+1)}):
    t = START+f/FPS; rigid(t); headset(t, *dragpose(t)); [rkey(o, f) for o in MOV]
r.use_persistent_data = True; from bpy_extras.object_utils import world_to_camera_view as w2c
r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'
for f in lst:
    out = OUT+'/%03d.png' % f
    if os.path.exists(out): continue
    a_ = time.time(); t = START+f/FPS; S.frame_set(f); rigid(t); dragpose(t); S.frame_set(f); VV.flutter(dict(cfg, T=17.6+t, s=t)); fl = flick(t, *FLS); FLA.data.energy = 7*fl; S.world.node_tree.nodes['Background'].inputs[1].default_value = W0*(1+.7*fl); EYE.inputs['Emission Strength'].default_value = 20
    for t0, o in BOLT: o.hide_render = not (0 <= t-t0 < .30 and flick(t, t0) > .3)
    bpy.context.view_layer.update(); a, b = w2c(S, c, V(veil(t))), w2c(S, c, V(head(t))); r.filepath = out; bpy.ops.render.render(write_still=True)
    print('FRAME %s%d %.1fs veil %.2f %.2f z%.0f  head %.2f %.2f z%.0f' % (CS, f, time.time()-a_, a.x, 1-a.y, a.z, b.x, 1-b.y, b.z), flush=True)
