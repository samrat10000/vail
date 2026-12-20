# ---- wheels: tyres with real tread blocks, tubeless spoked rims, hubs, drilled discs, ABS rings, sprocket
def crown(R, rb, hw, depth, t):
    """point on the tyre crown at t in [0, 1] (0 and 1 are the shoulders): (r, s)"""
    rc = rb+.50*(R-rb); th = pi*t; c, s = cos(th), sin(th)
    return rc+(R-depth-rc)*abs(s)**.62, -hw*np.sign(c)*abs(c)**.70

def tyre(name, A, R, rb, hw, bw, depth, nb, blocks, parent, nseg=720):
    h = R-rb; rc = rb+.50*h; prof = []
    side = [(rb, bw), (rb+.004, bw+.002), (rb+.010, bw+.0045), (rb+.0125, bw+.0068), (rb+.015, bw+.0045)]          # bead, rim protector line
    for k in range(3): r0 = rb+.026+.007*k; side += [(r0-.0015, None), (r0, 'rib'), (r0+.0015, None)]              # three fine ribs
    side.append((rc, None))
    def sw(r): t = (r-rb)/(rc-rb); return bw+(hw-bw)*sin(pi/2*min(1, max(0, t)))**.8
    S_ = []
    for r, s in side: S_.append((r, (s if isinstance(s, float) else sw(r)+(.0008 if s == 'rib' else 0))))
    S_ = sorted(S_)
    for r, s in S_[:-1]: prof.append((r, -s))
    for t in np.linspace(0, 1, 61): prof.append(crown(R, rb, hw, depth, t))
    for r, s in reversed(S_[:-1]): prof.append((r, s))
    prof += [(rb-.002, bw*.5), (rb-.002, -bw*.5)]
    rows = [[(A.x+s, A.y+r*sin(2*pi*k/nseg), A.z+r*cos(2*pi*k/nseg)) for k in range(nseg)] for r, s in prof]
    g = Geo(); V, F = grid(rows, True, True); g.add(V, F)
    def P(phi, t, d):
        r, s = crown(R, rb, hw, depth, t); r2, s2 = crown(R, rb, hw, depth, min(1, t+.002)); r1, s1 = crown(R, rb, hw, depth, max(0, t-.002))
        n = Vector((s2-s1, -(r2-r1))); n = n.normalized() if n.length else Vector((0, 1))
        if n.x < 0 and abs(t-.5) < .45: n = -n
        if (t < .5 and n.y > 0) or (t > .5 and n.y < 0): pass
        rr, ss = r+n.x*d*1, s+n.y*d*1
        return Vector((A.x+ss, A.y+rr*sin(phi), A.z+rr*cos(phi)))
    for k in range(nb):
        for f0, f1, t0, t1, sk in blocks:
            def corner(f, t, d, sh=0.):
                return P(2*pi*(k+f+sk*(t-.5))/nb, t, d)
            nf, nt = 4, 4; top = []; base = []
            for i in range(nf+1):
                f = f0+(f1-f0)*i/nf; rt, rbs = [], []
                for j in range(nt+1):
                    t = t0+(t1-t0)*j/nt; fi = f0+(f1-f0)*(.04+.92*i/nf); ti = t0+(t1-t0)*(.04+.92*j/nt)
                    rt.append(corner(fi, ti, depth)); rbs.append(corner(f, t, -.0008))
                top.append(rt); base.append(rbs)
            V, F = grid(top, False, False); g.add(V, F)
            ring_t = [top[i][0] for i in range(nf+1)]+[top[nf][j] for j in range(1, nt+1)]+[top[i][nt] for i in range(nf-1, -1, -1)]+[top[0][j] for j in range(nt-1, 0, -1)]
            ring_b = [base[i][0] for i in range(nf+1)]+[base[nf][j] for j in range(1, nt+1)]+[base[i][nt] for i in range(nf-1, -1, -1)]+[base[0][j] for j in range(nt-1, 0, -1)]
            V, F = grid([ring_t, ring_b], True, False); g.add(V, F)
    g.V = [(x, y, max(z, 0.)) for x, y, z in g.V]                         # the weight flattens the contact patch
    return g.make(name, M['tread'], parent, sharp=30)

BL_F = [(0, .60, .41, .59, .7), (.06, .76, .04, .37, .5), (.56, 1.26, .63, .96, -.5)]
BL_R = [(.00, .58, .35, .49, .7), (.50, 1.08, .51, .65, -.7), (.18, .90, .03, .32, .45), (.68, 1.40, .68, .97, -.45)]
tf = tyre('Tyre_F', AF, .3475, .2667, .0405, .029, .0050, 58, BL_F, 'Wheel_F')
tr = tyre('Tyre_R', AR, .3280, .2159, .0642, .039, .0060, 50, BL_R, 'Wheel_R')

def wheel(tag, A, rb, hw, w, rf, n, parent, disc_x, d_ro, d_ri, d_rows, carrier, ring_x):
    rr = rb-.018
    p = [(rb-.003, -hw), (rb+.012, -hw), (rb+.0135, -hw+.0035), (rb+.0025, -hw+.0065), (rb-.004, -.014), (rb-.0085, -.006), (rb-.009, 0), (rb-.0085, .006), (rb-.004, .014), (rb+.0025, hw-.0065), (rb+.0135, hw-.0035), (rb+.012, hw), (rb-.003, hw), (rb-.012, hw-.002), (rb-.020, hw-.007), (rb-.024, hw-.016), (rb-.026, 0), (rb-.024, -hw+.016), (rb-.020, -hw+.007), (rb-.012, -hw+.002)]
    V, F = revolve(p, 240, A, (1, 0, 0)); mesh('Rim_'+tag, V, F, M['rim'], parent, sharp=35)
    # hub: barrel, two spoke flanges, bearing caps, axle spacers
    hp = [(.013, -w-.016), (.026, -w-.016), (.027, -w-.010), (.032, -w-.006), (.034, -w), (rf+.004, -w+.002), (rf+.006, -w+.006), (rf+.004, -w+.010), (.046, -w+.014), (.040, -w+.024), (.036, 0), (.040, w-.024), (.046, w-.014), (rf+.004, w-.010), (rf+.006, w-.006), (rf+.004, w-.002), (.034, w), (.032, w+.006), (.027, w+.010), (.026, w+.016), (.013, w+.016)]
    V, F = revolve(hp, 64, A, (1, 0, 0), False, False); mesh('Hub_'+tag, V, F, M['alu'], parent, sharp=40)
    # spokes: three-cross, leading and trailing alternate; heads hook into the flange, nipples sit in bosses on the rim's outer flanges
    gs, gn, gb = Geo(), Geo(), Geo()
    for k in range(n):
        sd = 1 if k % 2 else -1; a_r = 2*pi*k/n; lead = 1 if (k//2) % 2 else -1; a_h = a_r-lead*radians(62)
        H = A+Vector((sd*(w-.006), rf*sin(a_h), rf*cos(a_h))); Rp = A+Vector((sd*(hw-.0075), rr*sin(a_r), rr*cos(a_r))); d = (Rp-H).normalized()
        V, F = tube([H+d*.003, Rp-d*.011], .0021, 6, True); gs.add(V, F)
        V, F = tube([H-Vector((sd*.004, 0, 0)), H+d*.004], .0024, 6, True); gs.add(V, F)            # the bent head through the flange
        V, F = tube([Rp-d*.013, Rp+d*.002], .0029, 6, True); gn.add(V, F)                           # nipple
        V, F = tube([Rp-d*.003, Rp+d*.009], .0052, 10, True); gb.add(V, F)                          # boss on the rim flange
    gs.make('Spokes_'+tag, M['spoke'], parent, sharp=0); gn.make('Nipples_'+tag, M['spoke'], parent, sharp=60); gb.make('Spoke bosses_'+tag, M['rim'], parent, sharp=50)
    # brake disc with real drilled holes
    sx = np.sign(disc_x); holes = []
    for j, (r0, m_, off) in enumerate(d_rows):
        for i in range(m_): a = 2*pi*(i+off)/m_; holes.append(circle2((r0*cos(a), r0*sin(a)), .0031, 10))
    fr = disc_frame(A+Vector((disc_x, 0, 0)), (1, 0, 0))
    outer = circle2((0, 0), d_ro, 180); inner = circle2((0, 0), d_ri, 120)
    V, F = flat(outer, holes+[inner], -.0025, .0025, fr); mesh('Disc_'+tag, V, F, M['disc'] if tag == 'F' else M['disc_r'], parent, sharp=60)
    g = Geo()
    if carrier:                                                                                        # black carrier, six windows, rivets/buttons
        cr = d_ri+.006; win = [circle2(((cr*.62)*cos(2*pi*i/6+pi/6), (cr*.62)*sin(2*pi*i/6+pi/6)), cr*.18, 18) for i in range(6)]
        V, F = flat(circle2((0, 0), cr, 96), win+[circle2((0, 0), .036, 40)], -.004, .004, disc_frame(A+Vector((disc_x-sx*.0015, 0, 0)), (1, 0, 0))); mesh('Disc carrier_'+tag, V, F, M['alu'], parent, sharp=60)
        gr = Geo()
        for i in range(12):
            a = 2*pi*i/12; c = A+Vector((disc_x, (d_ri+.001)*sin(a), (d_ri+.001)*cos(a)))
            V, F = revolve([(.001, -.0045), (.0045, -.0045), (.0045, .0045), (.001, .0045)], 12, c, (1, 0, 0), False, True); gr.add(V, F)
        gr.make('Disc rivets_'+tag, M['raw'], parent, sharp=60)
    else:
        V, F = flat(circle2((0, 0), d_ri+.002, 96), [circle2(((d_ri*.66)*cos(2*pi*i/5), (d_ri*.66)*sin(2*pi*i/5)), d_ri*.17, 16) for i in range(5)]+[circle2((0, 0), .036, 40)], -.0025, .0025, fr); mesh('Disc centre_'+tag, V, F, M['disc_r'], parent, sharp=60)
    gb2 = Geo()
    nbolt = 6 if carrier else 5
    for i in range(nbolt):
        a = 2*pi*i/nbolt+.3; c = A+Vector((disc_x+sx*.004, .046*sin(a), .046*cos(a))); bolt(gb2, c, (sx, 0, 0), .0045, .004)
    V, F = revolve([(.033, disc_x-sx*.012), (.050, disc_x-sx*.012), (.050, disc_x+sx*.0005), (.033, disc_x+sx*.0005)], 48, A, (1, 0, 0)); gb2.add(V, F)   # disc boss on the hub
    gb2.make('Disc bolts_'+tag, M['blackbolt'], parent, sharp=50)
    # ABS tone ring with slots
    rings = []
    for i in range(44):
        a0, a1 = 2*pi*i/44, 2*pi*(i+.55)/44; rings.append([(cos(a), sin(a)) for a in (a0, a1)])
    ab = Geo(); rp = A+Vector((ring_x, 0, 0)); sr = np.sign(ring_x)
    V, F = revolve([(.050, -.0015), (.064, -.0015), (.064, .0015), (.050, .0015)], 88, rp, (1, 0, 0)); ab.add(V, F)
    for i in range(44):
        a = 2*pi*(i+.5)/44; c = rp+Vector((0, .0675*sin(a), .0675*cos(a))); V, F = box(c, (.003, .005, .005), Matrix.Rotation(-a, 3, 'X')); ab.add(V, F)
    V, F = revolve([(.036, -sr*.010), (.051, -sr*.010), (.051, 0), (.036, 0)], 48, rp, (1, 0, 0)); ab.add(V, F)
    ab.make('ABS ring_'+tag, M['steel'], parent, sharp=50)

wheel('F', AF, .2667, .031, .052, .050, 36, 'Wheel_F', .066, .160, .118, [(.127, 24, 0), (.138, 24, .5), (.149, 24, .25)], True, -.068)
wheel('R', AR, .2159, .043, .064, .058, 36, 'Wheel_R', -.080, .135, .095, [(.104, 20, 0), (.114, 20, .5), (.124, 20, .25)], False, -.090)
V, F = revolve([(.0105, -.128), (.0105, .128)], 16, AF, (1, 0, 0), False, True); mesh('Axle_F', V, F, M['bolt'], 'Fork_Lower')
V, F = revolve([(.012, -.172), (.012, .172)], 16, AR, (1, 0, 0), False, True); mesh('Axle_R', V, F, M['bolt'], 'Swingarm')
g = Geo()
for A_, x in ((AF, .124), (AF, -.124)): bolt(g, A_+Vector((x, 0, 0)), (np.sign(x), 0, 0), .011, .010)
g.make('Axle nuts F', M['bolt'], 'Fork_Lower', sharp=40)
g = Geo()
for x in (.168, -.168): bolt(g, AR+Vector((x, 0, 0)), (np.sign(x), 0, 0), .013, .011)
g.make('Axle nuts R', M['bolt'], 'Swingarm', sharp=40)

# rear sprocket, 45 teeth on the rider's left, on a carrier with bolts
CHX = .104; NFS, NRS = 15, 45; PITCH = .015875
rpc = PITCH/sin(pi/NRS)/2; fpc = PITCH/sin(pi/NFS)/2
def sprocket(N, rpitch, inner_holes):
    pts = []
    for i in range(N):
        for f, dr in ((-.5, -.0048), (-.30, -.0045), (-.20, .0005), (-.10, .0050), (.10, .0050), (.20, .0005), (.30, -.0045)):
            a = 2*pi*(i+.5+f)/N; pts.append(((rpitch+dr)*cos(a), (rpitch+dr)*sin(a)))
    return pts
RS = AR+Vector((CHX, 0, 0))
holes = [circle2(((rpc*.62)*cos(2*pi*i/5+.3), (rpc*.62)*sin(2*pi*i/5+.3)), rpc*.20, 22) for i in range(5)]+[circle2((0, 0), .045, 40)]
V, F = flat(sprocket(NRS, rpc, True), holes, -.003, .003, disc_frame(RS, (1, 0, 0))); mesh('Rear sprocket', V, F, M['chain'], 'Wheel_R', sharp=50)
V, F = revolve([(.040, .060), (.068, .064), (.068, CHX-.003), (.046, CHX-.003), (.040, .072)], 48, AR, (1, 0, 0), True); mesh('Sprocket carrier', V, F, M['alu'], 'Wheel_R', sharp=40)
g = Geo()
for i in range(5): a = 2*pi*i/5; bolt(g, RS+Vector((.003, .056*sin(a), .056*cos(a))), (1, 0, 0), .006, .005)
g.make('Sprocket nuts', M['bolt'], 'Wheel_R', sharp=40)
