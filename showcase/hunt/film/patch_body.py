import re
s = open('chase_final2_backup.py', encoding='utf8').read()
# 1. head path after 17 s: one smooth line, three slow pulls against the chain, one wide arch, the dive
a = s.index('    if t > 17.: return W(*tw(t, (17., H17)'); b = s.index('\n', a)
s = s[:a]+'    if t > 17.: return W(*hspline(t)) if t < 23.3 else W(*tw(t, (23.3, HK_[-1][1]), (24.2, (1500, 2, -62)), (25.2, (1497, 2, -44)), (26.5, (1496.5, 2, -43.6))))'+s[b:]
h = s.index("HIT, FLS = (6.52"); s = s[:h]+'''HK_ = [(17., H17), (17.7, (1449, -7, 196)), (18.3, (1447, -6, 201)), (18.7, (1447, -4, 209)), (18.95, (1447, -3, 218)), (19.25, (1447, -5, 220)), (19.65, (1441, 2, 213)), (20.0, (1443, 1, 217)), (20.3, (1449, 4, 231)), (20.6, (1457, 8, 250)), (20.87, (1475, 11, 258)), (21.13, (1493, 11, 250)), (21.38, (1501, 10, 231)), (21.7, (1502, 8, 190)), (22.1, (1501.5, 6, 125)), (22.55, (1500.5, 5, 42)), (22.97, (1500, 4, -38)), (23.3, (1502, 4, -62))]
def _spl():
    x = npa([k[0] for k in HK_]); y = npa([k[1] for k in HK_]); n = len(x); h_ = np.diff(x); A_ = np.zeros((n, n)); r = np.zeros((n, 3)); v0 = npa((0, 14*2.4*cos(3.8*2.4+1.6), 0)); v1 = npa((3, 0, -25))
    A_[0, 0], A_[0, 1] = 2*h_[0], h_[0]; r[0] = 6*((y[1]-y[0])/h_[0]-v0); A_[-1, -1], A_[-1, -2] = 2*h_[-1], h_[-1]; r[-1] = 6*(v1-(y[-1]-y[-2])/h_[-1])
    for i in range(1, n-1): A_[i, i-1], A_[i, i], A_[i, i+1] = h_[i-1], 2*(h_[i-1]+h_[i]), h_[i]; r[i] = 6*((y[i+1]-y[i])/h_[i]-(y[i]-y[i-1])/h_[i-1])
    return x, y, np.linalg.solve(A_, r)
SPL = _spl()
def hspline(t):
    x, y, m = SPL; i = int(np.clip(np.searchsorted(x, t)-1, 0, len(x)-2)); h_ = x[i+1]-x[i]; a, b = (x[i+1]-t)/h_, (t-x[i])/h_; return a*y[i]+b*y[i+1]+((a**3-a)*m[i]+(b**3-b)*m[i+1])*h_*h_/6
'''+s[h:]
# 2. the kick stops the head dead: the body takes that corner wide
a = s.index('def track(t):'); s = s[:a]+'''def _wide():
    k = np.hanning(43)[1:-1]; k /= k.sum(); L = np.stack([np.convolve(np.pad(HP[:, i], 20, 'edge'), k, 'valid') for i in range(3)], 1); w = np.clip(np.minimum((TT-5.9)/.4, (7.9-TT)/.5), 0, 1); w = (w*w*(3-2*w))[:, None]; return HP*(1-w)+L*w
HP0 = HP; HP = _wide()
'''+s[a:]
# 3. from 15 s the body is a heavy rope that the neck pulls
a = s.index('def dragpose(t):'); b = s.index("    k_ = np.clip((a-20)/110, 0, 1); ph =", a); s = s[:a]+'''T0S, DN, RM, RB = 15., 3., 20., 6.7
def ropesim():
    """nodes every 3 units from the nose back. Air holds a body sideways but lets it slide along itself; it cannot stretch, bend tighter than RM or pass through itself. When the chain has won it is dead weight"""
    dt = 1/240.; n = int(ARC.max()/DN)+2; ar = np.arange(n)*DN; st0 = lambda t_: (lambda q_, L: np.stack([np.interp(ar, L, q_[:, i]) for i in range(3)], 1))(*track(t_)); x = st0(T0S); v = (x-st0(T0S-dt))/dt
    tz = -np.gradient(x, axis=0); tz /= np.linalg.norm(tz, axis=1)[:, None]; u = npa((0, 0, 1))*(1-abs(tz[:, 2:]))+npa((0, 1, 0))*tz[:, 2:]; out, ups, tt = [x.copy()], [u.copy()], [T0S]; ids = np.arange(n); far = np.abs(ids[:, None]-ids[None])*DN > 3.*RM; t = T0S; st = 0
    CH = [(k, 2*RM*np.sin(k*DN/(2*RM))) for k in (4, 7, 10, 14, 18)]; bed = np.where(ar < 40, -66., -50.5+2.6*np.sin(ar*.05)); sm = lambda t, a, b: (lambda k: k*k*(3-2*k))(min(1., max(0., (t-a)/(b-a))))
    while t < DUR+.15:
        t += dt; st += 1; dead = sm(t, 20.6, 22.2); T_ = np.gradient(x, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]+1e-9; al = (v*T_).sum(1)[:, None]*T_; pr = v-al; wet = (x[:, 2] < -46)[:, None]
        v = al*np.exp(-dt*(.35+4*wet))+pr*np.exp(-dt*(9.*(1-.72*dead)+5*wet)); v[:, 2] -= 70*dead*dt*(1-.75*wet[:, 0]); p = x+v*dt; H_ = head(t); rl = min(1., (t-T0S)/.8)
        for it in range(16):
            p[0] = H_
            for o in (0, 1): i = np.arange(o, n-1, 2); d = p[i+1]-p[i]; l = np.linalg.norm(d, axis=1)[:, None]+1e-9; e = d/l*(l-DN); w0 = np.where(i == 0, 0., .5)[:, None]; p[i] += e*w0; p[i+1] -= e*(1-w0)
            for k, c0 in CH[it % 2::2]: d = p[k:]-p[:-k]; l = np.linalg.norm(d, axis=1)[:, None]+1e-9; e = d/l*np.minimum(l-c0, 0)*.25*rl; f = np.zeros_like(p); f[:-k] += e; f[k:] -= e; p += f
            b_ = np.zeros_like(p); b_[1:-1] = (p[2:]+p[:-2])*.5-p[1:-1]; p += b_*.01
            if it % 5 == 0: D_ = p[:, None]-p[None]; l = np.linalg.norm(D_, axis=2)+1e-9; m = np.where(far & (l < 3.1*RB), (3.1*RB-l)/l, 0); p += (D_*m[..., None]).sum(1)*.18*rl
            p[:, 2] = np.maximum(p[:, 2], bed)
        p[0] = H_; v = np.clip((p-x)/dt, -420, 420); x = p
        tn = -np.gradient(x, axis=0); tn /= np.linalg.norm(tn, axis=1)[:, None]+1e-9; u = u-(u*tn).sum(1)[:, None]*tn; u /= np.linalg.norm(u, axis=1)[:, None]+1e-9                                   # the skin turns with the body, never flips
        if t > 22.: w = (.004+.05*np.exp(-(ar/45)**2)*sm(t, 22.6, 23.4))[:, None]; u = u*(1-w)+npa((0, 0, 1))*w
        s_ = u.copy(); s_[1:-1] = (u[2:]+u[:-2]+2*u[1:-1])/4; u = s_
        if st % 5 == 0: out.append(x.copy()); ups.append(u.copy()); tt.append(t)
    X_ = npa(out); hits = []                                                       # where and when the body meets the river
    for j in range(8, n, 2):
        z_ = X_[:, j, 2]; q = [i for i in range(330, len(z_)-1) if z_[i] > -43 >= z_[i+1]]
        if q: hits.append((tt[q[0]], X_[q[0], j, 0], X_[q[0], j, 1], min(1.6, (z_[q[0]]-z_[q[0]+1])*48/70.)))
    return npa(tt), X_, npa(ups), ar, hits
ROPE = None
LIVE = lambda t: float(tw(t, (18.9, 1), (19.4, 1.15), (20.4, .5), (21.6, .2), (23.2, 0)))
PHT = np.cumsum(np.r_[0, [7.5*float(tw(x, (18.6, 1), (20., .5), (23.5, .15)))/48. for x in np.arange(0, DUR+1, 1/48.)]])
def dragpose(t):
    global ROPE
    a = ARC+.0; tw_ = float(np.interp(t, np.arange(len(PHT))/48., PHT))/7.5
    if t >= T0S:
        if ROPE is None: ROPE = ropesim()
        tt, X_, U_, ar, _h = ROPE; f = np.clip((t-T0S)*48, 0, len(tt)-1.001); i = int(f); f -= i; X1 = X_[i]*(1-f)+X_[i+1]*f; U1 = U_[i]*(1-f)+U_[i+1]*f; gx = np.convolve(np.arange(7)*0+1/7., [1])
        X1 = np.stack([np.convolve(np.pad(X1[:, j], 3, mode='reflect', reflect_type='odd'), gx, 'valid') for j in range(3)], 1); c = np.stack([np.interp(a, ar, X1[:, j]) for j in range(3)], -1); up = np.stack([np.interp(a, ar, U1[:, j]) for j in range(3)], -1); c = np.stack([np.convolve(np.pad(c[:, j], 7, mode='reflect', reflect_type='odd'), np.ones(15)/15, 'valid') for j in range(3)], 1); c = c+(head(t)-c[-1])*np.exp(-(a/12)**2)[:, None]
    else:
        q_, L = track(t); c = np.stack([np.interp(a, L, q_[:, i]) for i in range(3)], -1); c = c+(head(t)-c[-1])*np.exp(-(a/34)**2)[:, None]; tz = np.clip(np.gradient(c, axis=0)[:, 2]/(np.linalg.norm(np.gradient(c, axis=0), axis=1)+1e-9), -1, 1)[:, None]; up = npa((0, 0, 1))*(1-abs(tz))+npa((0, 1, 0))*tz
    fr = upframes(c, up)
'''+s[b:].replace("(k_*10*np.sin(ph))", "(LIVE(t)*k_*10*np.sin(ph))", 1).replace("(k_*5*np.sin(ph*.8+1))", "(LIVE(t)*k_*5*np.sin(ph*.8+1))", 1)
# 4. head: slow heavy pulls instead of a fast shake
old = "f_ = unit(f_+lut(N0, 1450.)*.30*sin(t*21)*float(tw(t, (18.9, 0), (19., 1), (20., .8), (20.4, 0)))+A3((0, 0, .22))*sin(t*27+1)*float(tw(t, (18.9, 0), (19., 1), (20., .8), (20.4, 0))))"
assert old in s; s = s.replace(old, "pl = float(tw(t, (18.95, 0), (19.2, 1), (20., .9), (20.5, 0))); f_ = unit(f_+lut(N0, 1450.)*.42*sin(2*pi*1.15*(t-18.95))*pl+A3((0, 0, .26))*sin(2*pi*.9*(t-18.95)+.6)*pl)")

def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:80]); s = s.replace(o, n)
# 5. last two cameras stand in front of the dragon: the body comes down behind its head
rep("lambda t: W(1440, -13, -39.5), lambda t: W(1500, 3, float(tw(t, (22.5, 14), (23.05, -15, 'i'), (24.3, -14)))), lambda t: 21.", "lambda t: W(1562, 13, -39.), lambda t: W(1496, 4, float(tw(t, (22.5, 22), (23.05, -4, 'i'), (24.3, -14)))), lambda t: 21.")
rep("lambda t: W(float(tw(t, (24.3, 1446), (26.5, 1450))), 1.0, -38.5), lambda t: W(1490, float(tw(t, (24.3, 3.8), (26.5, 5.3))), -34.2)", "lambda t: W(float(tw(t, (24.3, 1548), (26.5, 1544))), 3.0, -38.), lambda t: W(1504, float(tw(t, (24.3, .2), (26.5, -1.3))), -34.2)")
rep("unit(-lut(T0, 1490.)+lut(N0, 1490.)*.42+A3((0, 0, .10)))", "unit(lut(T0, 1500.)-lut(N0, 1500.)*.42+A3((0, 0, .10)))")
rep("(22.85, 30), (24.6, 17))), n, z+FLOAT(t))", "(22.85, 30), (24.5, 81))), n, z+FLOAT(t))")
rep("(23.4, (-6, 14), 'o'), (24.5, (6.5, -31)), (26.5, (6.5, -32))", "(23.4, (-12, 14), 'o'), (24.5, (-1.0, -31)), (26.5, (-1.0, -32))")
rep("return (A[0]+1.5*w2, bank, y+A[2])", "y += 180*float(tw(t, (22.9, 0), (24.1, 1))); return (A[0]+1.5*w2, bank, y+A[2])")
# 6. every part of the body throws its own water
rep("    if .01 < tau < 3.2:\n", """    if ROPE is not None and tau > -.3:
        P3, R3, V3 = [], [], []; cq = cam(t+1e-4)[0]
        for j, (th, hx_, hy_, pw_) in enumerate(ROPE[4]):
            ta = t-th
            if not .01 < ta < 2.6: continue
            g = np.random.default_rng(100+j); n = 2600; a = g.random(n)*2*pi; vr = 2+g.random(n)**1.3*13*pw_; vz = (5+26*g.random(n)**.8)*pw_; dl = g.exponential(.08, n); q = np.maximum(ta-dl, 0); X = hx_+(5+vr*q)*np.cos(a)+g.normal(size=n)*1.5; Y = hy_+(5+vr*q)*np.sin(a)+g.normal(size=n)*1.5; Z = -44.5+vz*q-15*q*q; ok = (Z > -45) & (q > 0) & (np.sqrt((X-cq[0])**2+(Y-cq[1])**2+(Z-cq[2])**2) > 20)
            P3.append(np.stack([X, Y, Z], 1)[ok]); R3.append((np.minimum(g.gamma(1., .55, n), 1.7)*.045)[ok]); V3.append(np.stack([np.cos(a)*vr, np.sin(a)*vr, vz-30*q], 1)[ok])
            r_ = np.hypot(v[:, 0]-hx_, v[:, 1]-hy_); v[:, 2] += .55*pw_*np.exp(-ta*1.6)*np.exp(-((r_-6-15*ta)/3.5)**2)
        put(o, v); BODYDROPS = (np.concatenate(P3), np.concatenate(R3), np.concatenate(V3)) if P3 else None
    else: BODYDROPS = None
    if .01 < tau < 3.2:
""")
a = s.index("        drops(np.stack([c0[0]+Rr*np.cos(a)"); b = s.index('\n', a); ln_ = s[a:b]; inner = ln_.strip()[len('drops('):-len(', stretch=2.4)')]
s = s[:a]+'        CROWN = ('+inner+')\n    else: CROWN = None\n    both = [x for x in (CROWN, BODYDROPS) if x]\n    if both: drops(*[np.concatenate([x[i] for x in both]) for i in range(3)], stretch=2.4)'+s[b:]
open('chase.py', 'w', encoding='utf8').write(s)
