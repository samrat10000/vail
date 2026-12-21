# ---- hair: a thick messy mop, close to black. Every lock is a lens-shaped blade with a ridge, widest before the middle, with a needle tip.
# Locks start near the whorl, run over a rounded shell that sits off the block head, and past its widest line they hang.
# Layers from the inside out: nape and sides, middle, top, crown spikes, side flicks, a parted fringe, then fine loose strands.
HC, HR, HN = Vector((0, .01, fz(5.00))), Vector((.72*KX, .68*KX, .76*KZ)), 6.0
AX = Vector((0, .14, 1)).normalized(); hq = random.Random(23); D = radians; jit = lambda s: hq.uniform(-s, s)
HB = (HW, HD, HZ0, HZ1)                                                              # the head block: half width, half depth, bottom, top
def head_gap(p):
    """how far a point is outside the (bevelled) head block; negative inside"""
    dx, dy = max(0, abs(p.x)-(HB[0]-.06)), max(0, abs(p.y)-(HB[1]-.06)); dz = max(0, p.z-(HB[3]-.06), (HB[2]+.06)-p.z)
    return sqrt(dx*dx+dy*dy+dz*dz)-.06
def push_out(p, m):
    """move a point straight out of the head until it is m clear of it"""
    for _ in range(6):
        g = head_gap(p)
        if g >= m: break
        c = Vector((max(-HB[0]+.06, min(HB[0]-.06, p.x)), max(-HB[1]+.06, min(HB[1]-.06, p.y)), max(HB[2]+.06, min(HB[3]-.06, p.z))))
        d = p-c; d = d.normalized() if d.length > 1e-6 else Vector((0, 0, 1)); p = c+d*(.06+m)
    return p
def onhead(a, th, up=0.):
    """a: compass angle, 0 is the face (-Y). th: degrees from the whorl. Past the widest line the hair hangs and comes in toward the head"""
    t = radians(min(th, 92)); e = Vector((sin(a), -cos(a), 0)); e = (e-AX*e.dot(AX)).normalized(); d = AX*cos(t)+e*sin(t)
    r = (abs(d.x)**HN+abs(d.y)**HN+abs(d.z)**HN)**(-1/HN); p = HC+Vector((d.x*HR.x, d.y*HR.y, d.z*HR.z))*r*(1+up)
    nrm = Vector((d.x/HR.x, d.y/HR.y, d.z/HR.z)).normalized()
    if th > 92:
        k = min(1., (th-92)/14.); p.z -= radians(th-92)*.75*KZ
        h = Vector((p.x-HC.x, p.y-HC.y, 0)); hb = h.normalized(); s_ = min(HB[0]/max(1e-6, abs(hb.x)), HB[1]/max(1e-6, abs(hb.y)))
        tgt = s_+.035+up*.5; L = h.length; L = L+(tgt-L)*k*.85; p = Vector((HC.x+hb.x*L, HC.y+hb.y*L, p.z)); nrm = nrm.lerp(Vector((hb.x, hb.y, 0)), k).normalized()
    return p, nrm
LOCKS = []
def blade(a, th0, th1, w, up=.02, flip=.10, curl=0., roll=0., bend=0., thick=.030, drop=0., ns=16, nc=8, wave=None):
    """one lock. flip: the tip turns away from the head; curl: the tip swings sideways; roll: the blade twists; bend: the lock drifts round the head"""
    P, Nn = [], []; wv = hq.uniform(.015, .045) if wave is None else wave; ph = hq.uniform(0, 6.3)
    for i in range(ns+1):
        t = i/ns; aa = a+bend*t**1.6/max(.35, sin(radians(min(90, max(20, th0+(th1-th0)*t)))))
        p, nn = onhead(aa, th0+(th1-th0)*t, up*sin(pi*min(1, .25+t*.75))); k = max(0, (t-.52)/.48); sd = Vector((cos(aa), sin(aa), 0))
        p = p+nn*flip*k**1.9+sd*curl*k**1.7+Vector((0, 0, flip*.35*k**3-drop*k*k))+sd*wv*sin(t*pi*2.2+ph)*t; P.append(push_out(p, thick*.8+.006)); Nn.append(nn)
    v, uv, off = [], [], hq.uniform(0, 40)
    for i in range(ns+1):
        t = i/ns; T = (P[min(ns, i+1)]-P[max(0, i-1)]).normalized(); n_ = (Nn[i]-T*Nn[i].dot(T)).normalized(); B_ = T.cross(n_); rr = roll*(.3+.7*t)
        n2 = n_*cos(rr)+B_*sin(rr); B2 = B_*cos(rr)-n_*sin(rr); W = w*(.34+.66*min(1, t/.34)**.8)*(1-max(0, (t-.30)/.70)**1.75)**.95+.0015; H = thick*min(1, W/w*1.3)
        for j in range(nc+1): s = 2*j/nc-1; gr = .16*sin(s*9+off)*(1-s*s); v.append(P[i]+B2*W*s+n2*(H*(1-abs(s)**1.6)*(1+gr)-W*.30*s*s)); uv.append((off+(s+1)*w*2.2, t))
        for j in range(1, nc): s = 1-2*j/nc; v.append(P[i]+B2*W*s+n2*(-H*.30*(1-s*s)-W*.30*s*s)); uv.append((off+(s+1)*w*2.2, t))
    m = 2*nc; LOCKS.append((v, uv, [(i*m+j, (i+1)*m+j, (i+1)*m+(j+1) % m, i*m+(j+1) % m) for i in range(ns) for j in range(m)]+[tuple(range(ns*m, ns*m+m))]))
# nape, sides and back: long and close, they make the outline down to the top of the mask
for i in range(46): a = D(58+244*i/45)+jit(.05); blade(a, 44, hq.uniform(116, 130), hq.uniform(.105, .135), .0, hq.uniform(.02, .08), jit(.06), jit(.22), jit(.06))
# middle layer: lifts a little, tips start to stand off
for i in range(34): a = D(44+272*i/33)+jit(.06); blade(a, 22, hq.uniform(100, 116), hq.uniform(.105, .140), .06, hq.uniform(.16, .30), jit(.10), jit(.30), jit(.10))
# top layer: the volume of the mop, tips stand well off
for i in range(40): a = D(30+300*i/39)+jit(.08); blade(a, 7, hq.uniform(80, 110), hq.uniform(.105, .150), .17, hq.uniform(.18, .34), jit(.26), jit(.5), jit(.30), drop=.04)
# curls: short locks that swing round on themselves, the curly mop of photo 01
for i in range(36): a = D(hq.uniform(-160, 160)); blade(a, hq.uniform(10, 40), hq.uniform(70, 100), hq.uniform(.07, .10), .19, hq.uniform(.25, .42), hq.choice((-1, 1))*hq.uniform(.10, .18), hq.uniform(.6, 1.4)*hq.choice((-1, 1)), jit(.3), drop=.02)
for i in range(16): a = D(hq.uniform(0, 360)); blade(a, 3, hq.uniform(50, 85), hq.uniform(.060, .090), .20, hq.uniform(.16, .30), jit(.22), jit(.45), jit(.30), drop=.03)   # crown spikes
# side flicks at eye level: the locks that make the mop wide in the picture
for i in range(40):
    sd_ = 1 if i % 2 else -1; a = D(90*sd_+hq.uniform(-48, 48)); blade(a, hq.uniform(18, 36), hq.uniform(96, 110), hq.uniform(.075, .110), .10, hq.uniform(.16, .30), sd_*hq.uniform(.02, .08), jit(.4), jit(.14))
# fringe: falls over the forehead to the top of the eyes, parted just off the middle (photo 08), tips swing out to the sides
for a, th1, w, bd, fl, cu in ((-64, 108, .105, -.10, .07, -.05), (-52, 104, .110, -.16, .07, -.07), (-41, 102, .115, -.20, .07, -.08), (-30, 101, .110, -.18, .06, -.07),
                              (-19, 100, .100, -.16, .05, -.07), (-9, 99, .090, -.12, .05, -.06), (1, 98, .075, -.06, .05, -.04), (12, 100, .095, .12, .05, .06),
                              (23, 101, .110, .20, .06, .08), (34, 102, .110, .22, .07, .08), (46, 104, .110, .16, .07, .07), (58, 108, .105, .10, .07, .05)):
    blade(D(a), 9, th1+9+jit(5), w, .04, fl, cu, (.16 if a > 6 else -.16), bd)
for a, th1, w, bd, cu in ((-44, 100, .080, -.26, -.12), (-20, 98, .078, -.22, -.10), (-6, 97, .070, -.12, -.05), (16, 98, .075, .16, .08), (30, 99, .080, .26, .11), (40, 100, .080, .28, .13)):
    blade(D(a), 6, th1+10, w, .08, .10, cu, (.25 if a > 6 else -.25), bd)
blade(D(4), 8, 113, .060, .05, .04, .02, .1, .03)                                           # the lock that falls between the eyes
for i in range(16): a = D(hq.uniform(-70, 70)); blade(a, hq.uniform(4, 14), hq.uniform(104, 118), hq.uniform(.045, .075), .05, hq.uniform(.03, .10), jit(.06), jit(.4), jit(.20), thick=.022)   # thin fringe locks that break the edge
# fine loose strands that break up the big locks; long thin ones arc up off the top (photo 08)
for i in range(170):
    a = D(hq.uniform(-180, 180)); th0 = hq.uniform(2, 50); front = abs(a) < D(70)
    blade(a, th0, hq.uniform(70, 104 if front else 118), hq.uniform(.010, .022), hq.uniform(.03, .10), hq.uniform(.05, .30), jit(.18), jit(.5), jit(.20), thick=.008, ns=12, nc=4)
for i in range(14):
    a = D(hq.uniform(-150, 150)); blade(a, hq.uniform(0, 12), hq.uniform(40, 75), hq.uniform(.012, .020), hq.uniform(.16, .26), hq.uniform(.20, .40), jit(.35), jit(.6), jit(.4), thick=.007, ns=14, nc=4)
V_, U_, F_ = [], [], []
for v, u, f in LOCKS: n0 = len(V_); V_ += v; U_ += u; F_ += [tuple(i+n0 for i in g) for g in f]
o = mesh('Hair', V_, F_, S_['hair'], 'Head', sharp=0, uv=U_); o['locks'] = len([L for L in LOCKS if len(L[0]) > 200])
# scalp under the locks, open over the face, so no skin shows between them
v, u, na, nt = [], [], 72, 22
for j in range(nt+1):
    for i in range(na): a = 2*pi*i/na; fr = max(0, cos(a)); p, _ = onhead(a, (122-34*fr**.5)*j/nt, -.03); v.append(push_out(p, .004)); u.append((i/na*12, .04))
mesh('Scalp', v, [(j*na+i, (j+1)*na+i, (j+1)*na+(i+1) % na, j*na+(i+1) % na) for j in range(nt) for i in range(na)], S_['scalp'], 'Head', sharp=0, uv=u)
print('hair locks', len(LOCKS))
