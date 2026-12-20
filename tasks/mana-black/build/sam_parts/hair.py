# ---- hair: a mop of soft dark clumps. Each clump is a flat tapered ribbon that lifts off the scalp, then falls and flicks out at the tip.
CROWN = Vector((0, .12, 5.12))
def outside_head(p, m=.03):
    """push a point out of the head block so no clump cuts into the face or skull"""
    w, d, top = .545+m, .535+m, 5.10+m
    if abs(p.x) < w and abs(p.y) < d and 4.0 < p.z < top:
        dx, dy, dz = w-abs(p.x), d-abs(p.y), top-p.z; k = min(dx, dy, dz)
        if k == dz: p.z = top
        elif k == dx: p.x = np.sign(p.x)*w
        else: p.y = np.sign(p.y)*d
    return p
V, F = loft_loops(0, .015, np.linspace(4.80, 5.17, 14), lambda z: box_sec(.565*(1-.22*max(0, (z-5.02)/.15)**2), .555*(1-.22*max(0, (z-5.02)/.15)**2), 6, 56))
mesh('Scalp', V, F, S_['hair'], 'Head', sharp=0)
LENS = [(cos(2*pi*j/8), .30*sin(2*pi*j/8)*(1+.6*abs(cos(2*pi*j/8)))) for j in range(8)]   # a flat clump with thin edges and a fuller middle
g = Geo(); hq = random.Random(11)
def clump(root, out, L, r0, lift, droop, flick, twist, seg=12):
    """out: the horizontal direction the clump travels; lift: how far it rises first; droop: how far it falls; flick: tip turns outward"""
    out = out.normalized(); P = []
    for i in range(seg+1):
        t = i/seg
        p = root+out*L*t+Vector((0, 0, lift*sin(min(1, t*1.6)*pi/2)-droop*t**1.8))+out*flick*max(0, t-.6)**2*2.5
        p += out.cross(Vector((0, 0, 1))).normalized()*twist*sin(t*pi)
        P.append(outside_head(p))
    r = [r0*(1-t**1.4)+.004 for t in np.linspace(0, 1, seg+1)]
    up = out.cross(Vector((0, 0, 1))); up = up if up.length > 1e-3 else Vector((1, 0, 0))
    V, F = tube(P, r, 8, True, up=Vector((0, 0, 1)) if False else (out.cross(up)), prof=LENS); g.add(V, F)
# crown and top: clumps fan out from the crown and fall over the sides, building the dome
for k in range(190):
    a = hq.uniform(0, 2*pi); rr = hq.uniform(.05, .50)
    root = Vector((rr*cos(a)*1.05, .10+rr*sin(a), 5.17))
    out = Vector((cos(a), sin(a)*.85, 0)); front = sin(a) < -.55
    if front:   # fringe: falls forward over the brow, tips stop at the top of the eyes; it parts just right of the middle
        out = out+Vector((.35*np.sign(root.x-.06), 0, 0))
        clump(root, out+Vector((0, -.6, 0)), hq.uniform(.48, .62), hq.uniform(.075, .11), .10, hq.uniform(.36, .44), .02, hq.uniform(-.06, .06))
    else:
        clump(root, out, hq.uniform(.48, .70), hq.uniform(.09, .14), hq.uniform(.10, .20), hq.uniform(.55, .85), hq.uniform(.0, .05), hq.uniform(-.08, .08))
# sides and back: shorter clumps from lower down that make the outer layer and the nape
for k in range(90):
    side = hq.choice((-1, 1, 2, 2)); u = hq.uniform(-1, 1); z = hq.uniform(4.92, 5.12)
    if side == 2: root, out = Vector((u*.50, .57, z)), Vector((u*.4, 1, 0))
    else: root, out = Vector((side*.57, u*.5, z)), Vector((side, u*.3, 0))
    clump(root, out, hq.uniform(.22, .36), hq.uniform(.07, .11), .05, hq.uniform(.48, .66), hq.uniform(.0, .04), hq.uniform(-.06, .06))
# fringe front layer along the brow, a ragged edge
for x in [v for v in np.linspace(-.50, .50, 13) if abs(v-.06) > .06]:
    root = Vector((x+hq.uniform(-.03, .03), -.50, 5.14)); out = Vector((hq.uniform(-.25, .25)+.30*np.sign(x-.06), -1, 0))
    clump(root, out, hq.uniform(.22, .30), hq.uniform(.07, .10), .05, hq.uniform(.38, .46), .0, hq.uniform(-.05, .05))
# back and side layers that hang to the top of the mask, so no skin shows behind the ears or at the nape
for k in range(120):
    side = hq.choice((-1, 1, 2, 2, 2)); u = hq.uniform(-1, 1); z = hq.uniform(5.02, 5.16)
    if side == 2: root, out = Vector((u*.52, .52, z)), Vector((u*.25, 1, 0))
    else: root, out = Vector((side*.52, u*.48, z)), Vector((side, u*.2, 0))
    clump(root, out, hq.uniform(.10, .18), hq.uniform(.08, .12), .02, hq.uniform(.58, .70), .0, hq.uniform(-.05, .05))
g.make('Hair clumps', S_['hair'], 'Head', sharp=0)
gs = Geo()                                                                                 # fine flyaway strands, a few spiky ones on top as in the photo
for k in range(34):
    p = Vector((hq.uniform(-.4, .4), hq.uniform(-.3, .45), 5.24)); d = Vector((hq.uniform(-.8, .8), hq.uniform(-.5, .8), hq.uniform(.4, 1.0))).normalized()
    P = [p+d*t*hq.uniform(.30, .45)+Vector((0, 0, -.20*t*t)) for t in np.linspace(0, 1, 8)]; V, F = tube(P, [.008*(1-t)+.0015 for t in np.linspace(0, 1, 8)], 5); gs.add(V, F)
gs.make('Hair strands', S_['hair'], 'Head', sharp=0)
