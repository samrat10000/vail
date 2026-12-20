# ---- exhaust on the rider's right: header from the port, pressed shield along the bottom, link pipe with ribbed heat shield, silencer
port = cyl_pt(.130, -.110, -.03)
hp = [port, port+Vector((-.005, -.022, -.012)), P3(728, 495, -.045), P3(723, 532, -.052), P3(713, 574, -.055), P3(697, 600, -.056), P3(660, 613, -.057), P3(560, 616, -.060), P3(505, 611, -.074), P3(458, 598, -.110), P3(430, 590, -.140)]
HP = smooth_path(hp, 10)
M['header'] = header_mat('Heated header', tuple(port), tuple(HP[-1]))
V, F = tube(HP, .0195, 20); mesh('Exhaust header', V, F, M['header'], sharp=0)
g = Geo()
d0 = (HP[2]-HP[0]).normalized(); vv = Vector((0, -d0.z, d0.y))
V, F = flat([(-.030, -.020), (.030, -.020), (.035, .0), (.030, .020), (-.030, .020), (-.035, 0)], [circle2((0, 0), .0198, 24)], 0, .008, lambda u, v, w: port+Vector((u, 0, 0))+vv*v+d0*w); g.add(V, F)
for u in (-.026, .026): bolt(g, port+Vector((u, 0, 0))+d0*.008, d0, .0045, .006)
g.make('Exhaust flange', M['raw'], sharp=40)
# the silver shield that wraps the header below the engine and up its front
R2 = []; seg = [p for p in HP if True]
i0 = 6; i1 = len(HP)-18
for i in range(i0, i1):
    p = HP[i]; d = (HP[i+1]-HP[i-1]).normalized(); side = Vector((-1, 0, 0)); up = d.cross(side).normalized()
    if up.z < 0: up = -up
    row = [p+(side*cos(a)+up*sin(a))*.031 for a in np.linspace(-pi*.62, pi*.42, 14)]; R2.append(row)
V, F = grid(R2, False, False); o = mesh('Exhaust shield', V, F, M['brushed'], sharp=0); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .0018
g = Geo()
for i in range(i0+8, i1, 28):
    p = HP[i]; d = (HP[i+1]-HP[i-1]).normalized(); torus(g, p, d, .0215, .0025, 24, 6)
g.make('Shield clips', M['raw'], sharp=40)
# silencer: flattened body, angled rear end with a dark end cap and the outlet, raised heat shield on its face
S0 = Vector((-.200, *ph(255, 514))); S1 = Vector((-.201, *ph(400, 571))); sa = (S1-S0).normalized(); sup = Vector((0, -sa.z, sa.y))
if sup.z < 0: sup = -sup
def sil_sec(t, hw, hh, e=7.):                                                      # flat sides, as the angular silencer in 04
    c = S0.lerp(S1, t); return [c+Vector((x, 0, 0))+sup*z for x, z in superring(0, 0, hw, hh, hh, 40, e)]
R2 = []
for t in np.linspace(0, 1, 24):
    hh = .064-.004*t if t < .80 else .061-(t-.80)/.20*.028; hw = .052 if t < .8 else .052-(t-.8)/.2*.020
    drop = .016*min(1, max(0, (t-.15)/.45))                                           # the belly drops toward the front, as in 04
    sec = [p-sup*drop for p in sil_sec(t, hw, hh+drop*.5)]; cut = .035*(1-t*4) if t < .25 else 0
    sec = [p-sa*(.04*max(0, (p-S0).dot(sup))/.06*(1-t)*(t < .06)) for p in sec]; R2.append(sec)
V, F = grid(R2, True, False, False); o = mesh('Silencer', V, F, M['brushed'], sharp=30)
rear = R2[0]; c = sum(rear, Vector())/len(rear)
V, F = grid([rear, [c+(p-c)*.84-sa*.012 for p in rear], [c+(p-c)*.84-sa*.006 for p in rear]], True, False, True); mesh('Silencer end cap', V, F, M['alu'], sharp=40)
V, F = tube([c-sa*.005-sup*.012, c-sa*.032-sup*.016], .016, 20); mesh('Silencer outlet', V, F, M['raw'], sharp=40)
g = Geo()
for k in range(6): a = 2*pi*k/6; bolt(g, c+(rear[int(k*len(rear)/6)]-c)*.90-sa*.010, -sa, .0032, .003, washer=False)
g.make('End cap rivets', M['raw'], sharp=40)
hs = []
for t in np.linspace(.12, .86, 20):                                                   # a big raised shield over the upper side, its lower edge cut on a diagonal
    cc = S0.lerp(S1, t)+Vector((-.0545, 0, 0)); zlo = -.050+.075*t; hs.append([cc+sup*z+Vector((-.004*(1-((z-(zlo+.054)/2)/((.054-zlo)/2))**2), 0, 0)) for z in np.linspace(zlo, .054, 11)])
V, F = grid(hs, False, False); o = mesh('Silencer heat shield', V, F, M['brushed'], sharp=0); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .002
g = Geo()
for t, z in ((.22, .030), (.62, .035), (.80, .040)): bolt(g, S0.lerp(S1, t)+Vector((-.0585, 0, 0))+sup*z, (-1, 0, 0), .0042, .0035)
g.make('Heat shield screws', M['raw'], sharp=40)
# link pipe from the header into the silencer cone, with a ribbed shield and two band clamps
LP = smooth_path([HP[-1], S1+sa*.04+Vector((.02, 0, -.004)), S1-sa*.01], 8)
V, F = tube(LP, .021, 18); mesh('Exhaust link pipe', V, F, M['header'], sharp=0)
g = Geo()
for p, q in ((HP[-12], HP[-10]), (LP[3], LP[5])): d = (q-p).normalized(); torus(g, p, d, .0225, .003, 24, 6); bolt(g, p+Vector((-.026, 0, 0)), (-1, 0, 0), .0035, .006, washer=False)
g.make('Exhaust clamps', M['raw'], sharp=40)
R2 = []
for i, p in enumerate(HP[-30:]+LP[1:-2]):
    j = HP[-30:]+LP[1:-2]; k = min(len(j)-1, i+1); d = (j[k]-j[max(0, i-1)]).normalized(); side = Vector((-1, 0, 0)); up = d.cross(side).normalized()
    if up.z < 0: up = -up
    rib = .0025*(1+np.sign(sin(i*1.15)))
    R2.append([p+(side*cos(a)+up*sin(a))*(.027+rib) for a in np.linspace(-1.5, 1.9, 16)])
V, F = grid(R2, False, False); o = mesh('Link heat shield', V, F, M['brushed'], sharp=30); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .0015
V, F = tube(smooth_path([S0.lerp(S1, .52)+sup*.055, S0.lerp(S1, .52)+sup*.075+Vector((.02, -.01, 0)), Vector((-.152, .43, .56))], 6), .009, 10); mesh('Silencer hanger', V, F, M['steel'])   # to the pillion peg hanger, as on the real bike
g = Geo(); bolt(g, Vector((-.166, .43, .56)), (-1, 0, 0), .006, .005); g.make('Silencer hanger bolt', M['bolt'], sharp=40)
