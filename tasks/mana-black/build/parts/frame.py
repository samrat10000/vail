# ---- frame: steel tubes with weld beads, pivot plates, subframe; swingarm, shock and link; chain from links
g = Geo(); gw = Geo()
HT0, HT1 = S(.565), S(.818)
V, F = tube([HT0, HT1], .0295, 28); g.add(V, F)
torus(gw, HT0, AX, .0295, .003, 28, 6); torus(gw, HT1, AX, .0295, .003, 28, 6)
SP = {}
for s in (-1, 1):
    spar = smooth_path([S(.71)+Vector((s*.018, .022, 0)), Vector((s*.105, -.30, .89)), Vector((s*.125, -.08, .735)), Vector((s*.132, .14, .700)), Vector((s*.135, .235, .630)), Vector((s*.135, .245, .43)), Vector((s*.124, .205, .325))], 8)
    V, F = tube(spar, .0175, 16); g.add(V, F); SP[s] = spar
    weld(gw, ring_path(spar[0]+Vector((-s*.004, 0, 0)), (spar[1]-spar[0]).normalized(), .019, 18), .0035)
    fm = smooth_path([S(.625)+Vector((s*.018, .015, 0)), Vector((s*.072, -.305, .805)), Vector((s*.082, -.268, .742))], 6)
    V, F = tube(fm, .0135, 14); g.add(V, F)
    weld(gw, ring_path(fm[0], (fm[1]-fm[0]).normalized(), .015, 16), .003)
    V, F = slab([(-.292, .762), (-.248, .768), (-.240, .712), (-.282, .700)], s*.066, s*.098); o = Geo(); g.add(V, F)
    sub = smooth_path([Vector((s*.128, -.02, .728)), Vector((s*.115, .25, .785)), Vector((s*.102, .60, .823)), Vector((s*.078, .905, .857))], 8)
    V, F = tube(sub, .0125, 12); g.add(V, F)
    low = smooth_path([Vector((s*.135, .238, .600)), Vector((s*.118, .45, .705)), Vector((s*.102, .64, .820))], 6)
    V, F = tube(low, .0115, 12); g.add(V, F)
    weld(gw, ring_path(low[0], (low[1]-low[0]).normalized(), .013, 16), .003); weld(gw, ring_path(low[-1], (low[-1]-low[-2]).normalized(), .013, 16), .003)
    V, F = flat([(-.075, -.05), (-.02, -.085), (.05, -.06), (.07, .0), (.055, .075), (-.03, .11), (-.07, .06)], [circle2((0, 0), .016, 20)], s*.126, s*.140, lambda u, v, w: Vector((w, PIV.y+u, PIV.z+v))); g.add(V, F)   # pivot plate with the pivot hole
    pp = SP[s][len(SP[s])//2]
    bolt(gw, Vector((s*.141, PIV.y, PIV.z)), (s, 0, 0), .012, .009)
    for dy, dz in ((-.045, -.04), (.04, .085)): bolt(gw, Vector((s*.141, PIV.y+dy, PIV.z+dz)), (s, 0, 0), .007, .006)
for a, b in (((-.135, .23, .655), (.135, .23, .655)), ((-.10, .60, .823), (.10, .60, .823)), ((-.090, .30, .705), (.090, .30, .705)), ((-.08, .88, .855), (.08, .88, .855))):
    V, F = tube([Vector(a), Vector(b)], .011, 12); g.add(V, F)
    for p, q in ((Vector(a), Vector(b)), (Vector(b), Vector(a))): weld(gw, ring_path(p+(q-p).normalized()*.006, (q-p), .0125, 14), .0028)
V, F = tube([Vector((-.15, PIV.y, PIV.z)), Vector((.15, PIV.y, PIV.z))], .0105, 14); g.add(V, F)
g.make('Frame', M['steel'], sharp=45); gw.make('Frame welds', M['steel'], sharp=0)

ARMX = lambda t: .102+.034*t
# ---- swingarm: box section, tapered, with a brace ahead of the tyre, chain adjusters at the axle and a slider on the left
g = Geo(); ga = Geo()
for s in (-1, 1):
    R2 = []
    for t in np.linspace(0, 1, 26):
        c = PIV.lerp(AR, t)+Vector((s*ARMX(t), 0, .004*sin(pi*t))); h = .037-.013*t; w = .0215
        R2.append([c+Vector((x, 0, z)) for x, z in superring(0, 0, w, h, h, 24, 7)])
    V, F = grid(R2, True, False, True); g.add(V, F)
    e = AR+Vector((s*.137, .018, 0))
    V, F = box(e, (.034, .085, .046)); ga.add(V, F)                                                  # axle block
    V, F = flat([(-.035, -.022), (.03, -.026), (.042, .0), (.03, .026), (-.035, .022)], [circle2((0, 0), .013, 18)], s*.154, s*.160, lambda u, v, w: Vector((w, AR.y+u, AR.z+v))); ga.add(V, F)   # adjuster plate
    V, F = tube([e+Vector((0, .044, 0)), e+Vector((0, .062, 0))], .005, 8); ga.add(V, F)            # adjuster bolt and locknut
    bolt(ga, e+Vector((0, .062, 0)), (0, 1, 0), .0065, .005)
    V, F = flat([(-.035, -.02), (.025, -.03), (.025, .03), (-.035, .02)], [circle2((0, 0), .012, 18)], s*.083, s*.1225, lambda u, v, w: Vector((w, PIV.y+u, PIV.z+v))); ga.add(V, F)
c1 = PIV.lerp(AR, .30); V, F = tube([c1+Vector((-ARMX(.3), 0, .0)), c1+Vector((ARMX(.3), 0, 0))], .019, 16); g.add(V, F)
c2 = PIV.lerp(AR, .045); V, F = tube([c2+Vector((-.10, 0, 0)), c2+Vector((.10, 0, 0))], .026, 18); g.add(V, F)
o = g.make('Swingarm arms', M['steel'], 'Swingarm', sharp=40); ga.make('Swingarm ends', M['alu'], 'Swingarm', sharp=40)
gw = Geo()
for s in (-1, 1):
    for c, x_ in ((c1, ARMX(.3)-.022), (c2, .080)): weld(gw, ring_path(c+Vector((s*x_, 0, 0)), (1, 0, 0), .021 if c is c1 else .027, 18), .0032)
gw.make('Swingarm welds', M['steel'], 'Swingarm', sharp=0)
sl = [PIV.lerp(AR, t)+Vector((ARMX(t), 0, .040-.013*t)) for t in np.linspace(.04, .36, 10)]
V, F = tube(sl, .010, 10, prof=[(2.3, 1), (-2.3, 1), (-2.3, -.6), (2.3, -.6)]); mesh('Chain slider', V, F, M['grain'], 'Swingarm', sharp=40)
# shock: body, spring with seats, top eye on the frame cross tube, bottom on a rocker; two dog-bones to the frame
ST, SB = Vector((0, .300, .705)), Vector((0, .352, .455)); d = (SB-ST).normalized()
V, F = tube([ST, ST+d*.07, SB-d*.07, SB], [.017, .023, .023, .016], 20); mesh('Shock body', V, F, M['alu'])
V, F = tube([ST+d*.03, ST+d*.10], .028, 20); mesh('Shock reservoir', V, F, M['alu'])
sp = []
for i in range(260):
    t = i/259; p = ST.lerp(SB, .20+.54*t); a = t*2*pi*8.5; n1 = d.orthogonal().normalized(); n2 = d.cross(n1); sp.append(p+(n1*cos(a)+n2*sin(a))*.036)
V, F = tube(sp, .0062, 10); mesh('Shock spring', V, F, M['satin'], sharp=0)
g = Geo()
for t in (.19, .75): p = ST.lerp(SB, t); V, F = tube([p-d*.005, p+d*.005], .046, 28); g.add(V, F)
V, F = tube([ST-Vector((.018, 0, 0)), ST+Vector((.018, 0, 0))], .014, 14); g.add(V, F)
g.make('Spring seats', M['raw'], sharp=40)
RK = Vector((0, .372, .440)); g = Geo()
V, F = slab([(SB.y-.012, SB.z+.012), (RK.y+.03, RK.z+.01), (RK.y+.02, RK.z-.04), (SB.y-.03, SB.z-.035)], -.022, .022); g.add(V, F)
V, F = tube([RK, PIV.lerp(AR, .24)+Vector((0, 0, -.03))], .012, 12); g.add(V, F)
o = g.make('Shock rocker', M['alu'], 'Swingarm', sharp=40); bevel(o, .004, 2)
for s in (-1, 1):
    V, F = tube([SB+Vector((s*.026, -.018, -.03)), Vector((s*.026, .245, .40))], .009, 10, prof=[(1.8, 1), (-1.8, 1), (-1.8, -1), (1.8, -1)]); mesh('Dog bone', V, F, M['alu'])
V, F = tube([Vector((-.04, .245, .40)), Vector((.04, .245, .40))], .012, 12); mesh('Link pin', V, F, M['bolt'])
V, F = tube([Vector((0, .245, .40)), Vector((0, .225, .36))], .016, 12); mesh('Link mount', V, F, M['steel'])
V, F = tube([Vector((-.12, .205, .325)), Vector((.12, .205, .325))], .012, 12); mesh('Lower cross tube', V, F, M['steel'])
V, F = tube([Vector((0, .225, .36)), Vector((0, .205, .325))], .016, 12); mesh('Link mount lower', V, F, M['steel'])

# ---- chain: 520 chain, real links on both sprockets; front sprocket on the engine's output shaft
FS = Vector((CHX, .168, .452))
V, F = flat(sprocket(NFS, fpc, False), [circle2((0, 0), .013, 20)], -.004, .004, disc_frame(FS, (1, 0, 0))); mesh('Front sprocket', V, F, M['chain'], sharp=50)
def chain_loop():
    import math
    d = RS-FS; dist = d.length; e = d.normalized(); ang = math.asin((rpc-fpc)/dist); th = math.atan2(e.z, e.y)
    a_top, a_bot = th+pi/2+ang, th-pi/2-ang; pts = []
    for a in np.linspace(a_bot, a_top, 60): pts.append(RS+Vector((0, cos(a)*rpc, sin(a)*rpc)))
    t0, t1 = RS+Vector((0, cos(a_top)*rpc, sin(a_top)*rpc)), FS+Vector((0, cos(a_top)*fpc, sin(a_top)*fpc))
    for t in np.linspace(0, 1, 40)[1:-1]: pts.append(t0.lerp(t1, t))
    for a in np.linspace(a_top, a_bot+2*pi, 30): pts.append(FS+Vector((0, cos(a)*fpc, sin(a)*fpc)))
    b0, b1 = FS+Vector((0, cos(a_bot)*fpc, sin(a_bot)*fpc)), RS+Vector((0, cos(a_bot)*rpc, sin(a_bot)*rpc))
    for t in np.linspace(0, 1, 40)[1:-1]: pts.append(b0.lerp(b1, t))
    return pts
cp = chain_loop(); D_ = [0.]
for a, b in zip(cp, cp[1:]+cp[:1]): D_.append(D_[-1]+(b-a).length)
NL = int(round(D_[-1]/PITCH)); stp = D_[-1]/NL; CP = []
for k in range(NL):
    s_ = k*stp; i = min(max(0, int(np.searchsorted(D_, s_, 'right'))-1), len(cp)-1); a, b = cp[i], cp[(i+1) % len(cp)]; CP.append(a.lerp(b, (s_-D_[i])/max(1e-9, D_[i+1]-D_[i])))
gp, gr = Geo(), Geo()
def plate(p, q, xw, inner):
    """a figure-eight side plate between two roller centres, in the chain plane"""
    u = (q-p); ln = u.length; u.normalize(); nrm = Vector((0, -u.z, u.y)); c = (p+q)/2; R_ = .0062 if inner else .0060; W = .0044 if inner else .0040
    outl = []
    for a in np.linspace(-pi/2, pi/2, 9): outl.append((ln/2+R_*cos(a), R_*sin(a)))
    outl.append((0, W))
    for a in np.linspace(pi/2, 3*pi/2, 9): outl.append((-ln/2+R_*cos(a), R_*sin(a)))
    outl.append((0, -W))
    return flat(outl, [], -.00075, .00075, lambda a_, b_, w: c+u*a_+nrm*b_+Vector((xw-CHX+w, 0, 0)))
for k in range(NL):
    p, q = CP[k], CP[(k+1) % NL]; inner = k % 2 == 0
    for sx in (-1, 1):
        V, F = plate(p, q, CHX+sx*(.0050 if inner else .0068), inner); gp.add(V, F)
    V, F = tube([p-Vector((.0042, 0, 0)), p+Vector((.0042, 0, 0))], .0049, 10); gr.add(V, F)           # roller
    V, F = tube([p-Vector((.0080, 0, 0)), p+Vector((.0080, 0, 0))], .0022, 6); gr.add(V, F)            # pin, peened over the outer plates
gp.make('Chain plates', M['chain'], sharp=40); gr.make('Chain rollers', M['chain'], sharp=40)
# chain guard over the top run at the back, on the swingarm
gd0, gd1 = PIV.lerp(AR, .42), PIV.lerp(AR, .86)
R2 = []
for t in np.linspace(0, 1, 16):
    c = gd0.lerp(gd1, t)+Vector((CHX, 0, .052-.012*t)); row = [c+Vector((x, 0, .012*(1-(x/.02)**2))) for x in np.linspace(-.022, .022, 9)]; row = [row[0]+Vector((0, 0, -.022))]+row+[row[-1]+Vector((0, 0, -.022))]; R2.append(row)
V, F = grid(R2, False, False); o = mesh('Chain guard', V, F, M['grain'], 'Swingarm', sharp=0); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .003
for t in (.1, .85):
    c = gd0.lerp(gd1, t)+Vector((CHX+.022, 0, .03-.01*t)); tt_ = (c.y-PIV.y)/(AR.y-PIV.y); V, F = tube([c, Vector((ARMX(tt_), c.y, PIV.lerp(AR, tt_).z+.025))], .004, 8); mesh('Chain guard stay', V, F, M['steel'], 'Swingarm')
