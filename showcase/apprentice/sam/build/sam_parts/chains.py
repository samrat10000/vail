# ---- metal: a heavy curb chain hanging in a loop across the front with a dagger and a cross on a fine chain, a thin chain with a buckle charm
# on the right, one chain at the left side, and a V of dark beads over the shirt. Every link is a closed ring.
def chain(g, path, pitch=.075, wid=.05, r=.011, flat_=1., twist=0.):
    """closed links along a path, every second one turned 90 degrees. flat_ < 1 presses the links (curb chain)"""
    P = resample(smooth_path([Vector(p) for p in path], 8), pitch)
    for i in range(len(P)-1):
        a, b = P[i], P[i+1]; c = (a+b)/2; t = (b-a).normalized(); up = Vector((0, -1, 0)) if abs(t.y) < .9 else Vector((1, 0, 0))
        n1 = (up-t*up.dot(t)).normalized(); n2 = t.cross(n1); side = n1 if i % 2 == 0 else n2
        tw = twist*(1 if i % 2 else -1); side = side*cos(tw)+t.cross(side)*sin(tw)
        L = (b-a).length*.66+r*2; ring = []
        for k in range(24):
            u = 2*pi*k/24; ring.append(c+t*(L/2-wid/2)*np.sign(cos(u))*min(1, abs(cos(u))*3)+t*wid/2*cos(u)+side*wid/2*sin(u))
        pn = t.cross(side).normalized(); R = []                                                # the link as one closed ring of tube, no seam
        for k in range(24):
            T = (ring[(k+1) % 24]-ring[k-1]).normalized(); out = pn.cross(T).normalized()
            R.append([ring[k]+(out*cos(2*pi*j/8)+pn*sin(2*pi*j/8)*flat_)*r for j in range(8)])
        V, F = grid(R, True, True); g.add(V, F)
YC = -.545                                                                                # chains hang just in front of the trousers (front at y -.50 plus folds)
g = Geo()
# the curb chain: from the left front belt loop down to about mid thigh, back up to a clip right of the fly (photo 08)
LOOP_L, LOOP_R = Vector((-.615, -.530, 1.74)), Vector((.115, -.530, 1.74))
CURB = [LOOP_L, (-.63, -.56, 1.66), (-.53, -.58, 1.44), (-.36, -.585, 1.33), (-.18, -.585, 1.31), (-.03, -.58, 1.42), (.08, -.565, 1.62), LOOP_R]
chain(g, CURB, .078, .060, .0135, .62, .35)
# thin side chain on the left hip, front loop to back loop
chain(g, [(-.995, -.36, 1.74), (-1.025, -.28, 1.58), (-1.035, -.05, 1.42), (-1.025, .22, 1.52), (-.995, .38, 1.74)], .060, .040, .008)
# thin chain on the right with a buckle charm near the top (photo 08)
chain(g, [(.30, -.530, 1.74), (.315, -.555, 1.68), (.32, -.56, 1.60)], .050, .032, .0065)
g.make('Waist chains', S_['chain'], 'Root', sharp=0)
gp = Geo()                                                                                 # from the low point: a fine chain, a dagger, a ring, a cross
low = Vector((-.20, -.59, 1.305))
chain(gp, [low, low+Vector((.0, -.008, -.10)), low+Vector((.01, -.010, -.16))], .036, .022, .0045)
dg = low+Vector((.01, -.012, -.19))
for c, s in ((dg, (.07, .016, .022)), (dg+Vector((0, 0, -.035)), (.022, .016, .05))):           # cross guard and grip
    V, F = box(c, s); gp.add(V, F)
V, F = revolve([(.001, 0), (.018, 0), (.018, .012), (.001, .012)], 14, dg+Vector((0, .006, .022)), (0, 1, 0), False, True); gp.add(V, F)       # pommel disc
blade_ = [dg+Vector((0, 0, -.06))+Vector((w_, 0, -L_)) for L_, w_ in ((0, -.022), (.18, -.012), (.25, 0), (.18, .012), (0, .022))]
V = [p+Vector((0, dy, 0)) for dy in (-.008, .008) for p in blade_]; F = [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5)]+[(i, (i+1) % 5, 5+(i+1) % 5, 5+i) for i in range(5)]; gp.add(V, F)
ct = dg+Vector((0, 0, -.33)); torus(gp, ct+Vector((0, 0, .03)), (0, 1, 0), .014, .004, 16, 6)
for c, s in ((ct+Vector((0, 0, -.045)), (.026, .016, .13)), (ct+Vector((0, 0, -.015)), (.085, .016, .026))):
    V, F = box(c, s); gp.add(V, F)
gp.make('Cross pendant', S_['pendant'], 'Root', sharp=40)
gc = Geo()                                                                                  # clips on the belt loops, and the charms
for c in (LOOP_L, LOOP_R, Vector((.30, -.530, 1.74)), Vector((-.995, -.36, 1.74)), Vector((-.995, .38, 1.74))):
    torus(gc, c+Vector((0, -.004, 0)), (1, 0, 0), .030, .0075, 20, 8)
bk = Vector((.32, -.565, 1.56))                                                             # buckle charm: a rectangle frame with a bar
for c, s in ((bk+Vector((0, 0, .05)), (.08, .014, .014)), (bk+Vector((0, 0, -.05)), (.08, .014, .014)), (bk+Vector((-.033, 0, 0)), (.014, .014, .11)), (bk+Vector((.033, 0, 0)), (.014, .014, .11)), (bk, (.012, .016, .09))):
    V, F = box(c, s); gc.add(V, F)
for (x, z), kind in (((-.49, 1.40), 'ring'), ((.03, 1.46), 'tag')):
    p = Vector((x, -.585, z)); torus(gc, p, (0, 1, 0), .012, .0035, 12, 6)
    if kind == 'ring': torus(gc, p+Vector((0, 0, -.05)), (0, 1, 0), .034, .008, 24, 8)
    else: V, F = box(p+Vector((0, 0, -.062)), (.05, .008, .085)); gc.add(V, F)
gc.make('Chain clips', S_['chain'], 'Root', sharp=40)
# bead necklace: comes out from under the mask at the neck and falls as a long V over the shirt to the bottom of the jacket's V
gb = Geo()
for s in (-1, 1):
    P = resample(smooth_path([Vector((s*.22, -.30, 4.012)), Vector((s*.205, -.508, 3.975)), Vector((s*.16, -.514, 3.70)), Vector((s*.075, -.514, 3.30)), Vector((0, -.514, 3.08))], 10), .042)
    for p in P:
        V, F = revolve([(.001, -.018), (.014, -.012), (.018, 0), (.014, .012), (.001, .018)], 10, p, (0, 0, 1), False, True); gb.add(V, F)
gb.make('Bead necklace', S_['bead'], 'Torso', sharp=0)
