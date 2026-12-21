# ---- engine: Sherpa 450 single, upright cylinder with fins, round covers with bolts, radiator with fan, hoses with clamps
RX = lambda y, z: (y, z)
# crankcase core and the right-hand outer cover, traced from photo 04/11
def loop(P, n=6):
    """a closed outline made smooth (Catmull-Rom through the traced points)"""
    Q = [Vector((0, y, z)) for y, z in P]; S_ = smooth_path(Q[-1:]+Q+Q[:2], n); return [(p.y, p.z) for p in S_[n:-n-1]]
case = phs([(462, 505), (495, 482), (540, 468), (590, 462), (625, 470), (650, 492), (680, 503), (698, 515), (702, 545), (695, 585), (676, 608), (630, 618), (560, 618), (505, 611), (472, 590), (458, 548)])
V, F = slab(loop(case), -.128, .096); o = mesh('Crankcase', V, F, M['alu'], sharp=35); bevel(o, .016, 3)
rcov = phs([(522, 505), (540, 489), (572, 480), (610, 483), (640, 495), (661, 514), (670, 545), (666, 575), (652, 596), (616, 607), (572, 607), (536, 597), (519, 570), (514, 537)])
V, F = slab(loop(rcov), -.126, -.150); o = mesh('Right engine cover', V, F, M['alu'], sharp=35); bevel(o, .012, 4)
# the cover sits on a lower step of the case: a second, larger outline only a few millimetres proud, as in photo 11
rstep = phs([(505, 502), (530, 482), (575, 474), (622, 477), (655, 491), (675, 515), (682, 548), (676, 582), (659, 603), (615, 612), (566, 612), (522, 603), (503, 574), (498, 535)])
P_ = [Vector((-.1505, y, z)) for y, z in loop(rcov)]; c_ = sum(P_, Vector())/len(P_)
V, F = tube([p+(c_-p).normalized()*.004 for p in P_+[P_[0]]], .0028, 8, False); mesh('Cover rim', V, F, M['alu'], sharp=0)          # raised rim round the cover edge
lcov = phs([(520, 478), (600, 462), (640, 478), (660, 497), (697, 516), (705, 560), (680, 600), (600, 612), (530, 596)])
V, F = slab(loop(lcov), .094, .118); o = mesh('Left engine cover', V, F, M['alu'], sharp=35); bevel(o, .008, 3)
gb = Geo()
def cover_bolts(poly, x, s, n, inset=.010):
    P = [Vector((0, y, z)) for y, z in poly]; per = sum(((P[(i+1) % len(P)]-P[i]).length for i in range(len(P))))
    pts = resample(P+[P[0]], per/n)[:-1]; c = sum(pts, Vector())/len(pts)
    for p in pts: q = p+(c-p).normalized()*inset; bolt(gb, Vector((x, q.y, q.z)), (s, 0, 0), .0042, .0038)
cover_bolts(lcov, .118, 1, 12)
# right side bolt heads, placed where photo 04 shows them (flanged hex heads, bright zinc)
for px_, py_b, xx in [(575, 483, -.152), (545, 493, -.152), (528, 520, -.152), (518, 549, -.152), (540, 573, -.152), (578, 596, -.152), (608, 592, -.152), (632, 577, -.152),
                      (647, 548, -.152), (626, 504, -.152), (648, 519, -.152), (605, 493, -.152), (656, 548, -.136), (673, 531, -.136), (680, 555, -.136), (668, 582, -.136),
                      (658, 593, -.136), (641, 577, -.152), (615, 484, -.152)]:
    yb, zb = ph(px_, py_b); bolt(gb, Vector((xx, yb, zb)), (-1, 0, 0), .0046, .0042)
# clutch cover (big round), water pump cover (small round), on the right
cy, cz = ph(573, 528)
V, F = revolve([(.001, -.150), (.060, -.150), (.060, -.156), (.058, -.160), (.055, -.1625), (.050, -.1655), (.040, -.1675), (.025, -.1685), (.001, -.169)], 96, (0, cy, cz), (1, 0, 0), False, True); mesh('Clutch cover', V, F, M['alu'], sharp=25)
V, F = revolve([(.0585, -.1575), (.0605, -.1575), (.0605, -.1555), (.0585, -.1555)], 96, (0, cy, cz), (1, 0, 0), True); mesh('Clutch cover lip', V, F, M['satin'], sharp=40)
py_, pz_ = ph(624, 534)
V, F = revolve([(.001, -.150), (.037, -.150), (.037, -.158), (.034, -.1615), (.026, -.163), (.001, -.1635)], 64, (0, py_, pz_), (1, 0, 0), False, True); mesh('Pump cover', V, F, M['alu'], sharp=25)
oy2, oz2 = ph(548, 495); V, F = revolve([(.001, 0), (.011, 0), (.011, .010), (.008, .013), (.001, .014)], 18, (-.148, oy2, oz2), (-1, 0, 0), False, True); mesh('Oil level window', V, F, M['satin'], sharp=40)
oy, oz = ph(560, 472); V, F = revolve([(.001, 0), (.016, 0), (.016, .014), (.012, .018), (.001, .019)], 20, (-.10, oy, oz), (-.25, 0, 1), False, True); mesh('Oil filler cap', V, F, M['satin'], sharp=40)
# left: stator cover and the sprocket cover outside the front sprocket
sy, sz = ph(588, 522)
V, F = revolve([(.001, .118), (.094, .118), (.094, .136), (.088, .143), (.001, .145)], 72, (0, sy, sz), (1, 0, 0), False, True); mesh('Stator cover', V, F, M['alu'], sharp=30)
for i in range(8): a = 2*pi*i/8; bolt(gb, Vector((.140, sy+.080*sin(a), sz+.080*cos(a))), (1, 0, 0), .0042, .0035)
V, F = slab([(FS.y-.075, FS.z+.055), (FS.y+.020, FS.z+.070), (FS.y+.065, FS.z+.020), (FS.y+.040, FS.z-.060), (FS.y-.070, FS.z-.060)], .114, .128); o = mesh('Sprocket cover', V, F, M['alu'], sharp=35); bevel(o, .006, 2)
for dy, dz in ((-.06, .04), (.0, .05), (-.05, -.045)): bolt(gb, Vector((.128, FS.y+dy, FS.z+dz)), (1, 0, 0), .0042, .0035)
gb.make('Engine bolts', M['bolt'], sharp=45)
# cylinder: leans forward a little; barrel with horizontal fins, head, cam cover with tall ribs
cb = Vector((0, *ph(652, 472))); ct = Vector((0, *ph(688, 388))); ca = (ct-cb).normalized(); cp_ = Vector((0, ca.z, -ca.y))     # cp_ points backward
def cyl_pt(h, w, x): return cb+ca*h+cp_*w+Vector((x, 0, 0))
def cyl_box(name, h0, h1, w0, w1, xw, mat, bev=.006):
    V = [cyl_pt(h, w, x) for x in (-xw, xw) for w in (w0, w1) for h in (h0, h1)]; F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    o = mesh(name, V, F, mat, sharp=40); bevel(o, bev, 2); return o
H = (ct-cb).length
cyl_box('Cylinder barrel', -.02, .118, -.072, .066, .070, M['alu'])
g = Geo()
for k in range(2):                                                                    # water-cooled barrel: only a few shallow grooves (photo 11)
    h = .008+.020*k; V = [cyl_pt(hh, w, x) for x in (-.0745, .0745) for w in (-.076, .071) for hh in (h, h+.0040)]; F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]; g.add(V, F)
o = g.make('Cylinder fins', M['alu'], sharp=40); bevel(o, .0012, 1)
cyl_box('Cylinder head', .118, .160, -.088, .082, .086, M['alu'], .010)
cyl_box('Cylinder base', -.082, -.012, -.078, .064, .092, M['alu'], .007)              # the wide base of the barrel above the case, as in photo 04
g = Geo()
for hb in (-.066, -.050, -.034):
    V = [cyl_pt(hh, w, x) for x in (-.0945, .0945) for w in (-.080, .066) for hh in (hb, hb+.0045)]; g.add(V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
o = g.make('Cylinder base ribs', M['alu'], sharp=40); bevel(o, .0012, 1)
cyl_box('Cam cover', .160, H-.004, -.078, .070, .078, M['alu'], .012)
g = Geo()
for x in (-.081, .081):                                                               # the two hairpin ribs on each side of the cam cover
    for wc in (-.040, .014):
        P = [cyl_pt(.062, wc, x*.995)]+[cyl_pt(H-.026+.012*sin(a), wc+.011-.011*cos(a), x*.995) for a in np.linspace(0, pi, 9)]+[cyl_pt(.062, wc+.022, x*.995)]
        V, F = tube(smooth_path(P, 4), .0085, 12); g.add(V, F)
g.make('Cam cover ribs', M['alu'], sharp=50)
g = Geo()
for x in (-.0905, .0905): V, F = box(cyl_pt(.139, -.010, x), (.006, .060, .014), Matrix.Rotation(atan2(ca.y, ca.z), 3, 'X')); g.add(V, F)    # the parting line between head and barrel
for x in (-.0755, .0755): V, F = box(cyl_pt(.022, -.020, x), (.004, .030, .012), Matrix.Rotation(atan2(ca.y, ca.z), 3, 'X')); g.add(V, F)  # small slot cover low on the barrel
g.make('Cylinder details', M['satin'], sharp=40)
g = Geo()
for x in (-.070, .070):
    for wc in (-.065, .060): bolt(g, cyl_pt(H-.004, wc, x*.85), ca, .0045, .004)
for wc in (-.08, -.04, 0, .04, .075): bolt(g, cyl_pt(.139, wc, -.087), (-1, 0, 0), .0045, .004)
bolt(g, cyl_pt(H-.050, -.002, -.079), (-1, 0, 0), .0050, .004)
g.make('Head bolts', M['bolt'], sharp=45)
V, F = tube([cyl_pt(.125, -.083, -.03), cyl_pt(.130, -.110, -.03)], .022, 18); mesh('Exhaust port', V, F, M['alu'])
V, F = tube([cyl_pt(.128, .075, .0), cyl_pt(.128, .125, .01)], .026, 18); mesh('Intake boot', V, F, M['grip'])
TB = cyl_pt(.128, .125, .01)+Vector((0, .0, .0))
V, F = tube([TB, TB+Vector((0, .07, .015))], .027, 20); mesh('Throttle body', V, F, M['raw'])
V, F = box(TB+Vector((-.032, .035, .01)), (.025, .035, .04)); o = mesh('Throttle pulley', V, F, M['alu']); bevel(o, .006, 2)
V, F = tube([TB+Vector((.02, .03, .03)), TB+Vector((.045, .03, .045))], .006, 8); mesh('Injector', V, F, M['satin'])
AB = Vector((0, .135, .705))
V, F = box(AB, (.21, .20, .13)); o = mesh('Air box', V, F, M['satin'], sharp=35); bevel(o, .022, 3)
V, F = tube([TB+Vector((0, .065, .012)), AB+Vector((0, -.08, .0))], .03, 18); mesh('Air box boot', V, F, M['grip'])
# radiator: core with real fins and tubes, side tanks, fan and shroud behind, cap, guard frame
RC = Vector((0, *ph(757, 425))); rt = Vector((0, .985, .17)).normalized(); rn = Vector((0, -.17, .985)).normalized()   # rt: core normal (rearward), rn: core up
def rad_pt(u, v, w): return RC+Vector((u, 0, 0))+rn*v+rt*w
g = Geo()
V = [rad_pt(u, v, w) for u in (-.16, .16) for v in (-.115, .115) for w in (-.018, .018)]; F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
o = mesh('Radiator frame', V, F, M['steel'], sharp=40); bevel(o, .004, 2)
for k in range(76):
    u = -.145+.29*k/75; V = [rad_pt(uu, v, w) for uu in (u-.0003, u+.0003) for v in (-.105, .105) for w in (-.0195, -.0175)]; g.add(V, F)
for k in range(18):
    v = -.10+.20*k/17; V = [rad_pt(u, vv, w) for u in (-.15, .15) for vv in (v-.0016, v+.0016) for w in (-.0205, -.0180)]; g.add(V, F)
g.make('Radiator core', M['radiator'], sharp=60)
for s in (-1, 1):
    V = [rad_pt(u, v, w) for u in (s*.150, s*.172) for v in (-.118, .112) for w in (-.016, .022)]; o = mesh('Radiator tank', V, F, M['alu'], sharp=40); bevel(o, .006, 2)
V, F = revolve([(.001, .018), (.012, .018), (.012, .03), (.001, .03)], 20, rad_pt(.16, .118, 0), rn, False, True); mesh('Radiator cap', V, F, M['raw'], sharp=40)
fc = rad_pt(0, 0, .03)
V, F = revolve([(.088, 0), (.094, 0), (.094, .045), (.088, .045)], 64, fc, rt, True); mesh('Fan shroud', V, F, M['satin'], sharp=40)
g = Geo()
V, F = revolve([(.001, .010), (.022, .010), (.022, .032), (.001, .032)], 24, fc, rt, False, True); g.add(V, F)
U = rt.orthogonal().normalized(); W_ = rt.cross(U)
for i in range(7):
    a0 = 2*pi*i/7; pts = []
    for t in np.linspace(0, 1, 6):
        a = a0+.55*t; r = .022+.063*t; pts.append(fc+rt*(.018+.006*t)+(U*cos(a)+W_*sin(a))*r)
    R2 = [[p+(U*cos(a0+.55*t+pi/2)+W_*sin(a0+.55*t+pi/2))*(.016*(1-.3*t)) for p in [pp]] + [pp-(U*cos(a0+.55*t+pi/2)+W_*sin(a0+.55*t+pi/2))*(.016*(1-.3*t))] for pp, t in zip(pts, np.linspace(0, 1, 6))]
    V, F = grid(R2, False, False); g.add(V, F)
    V, F = tube([fc+rt*.02, fc+rt*.045+U*.0], .003, 6); g.add(V, F)
for i in range(3):
    a = 2*pi*i/3+.4; V, F = tube([fc+rt*.04+(U*cos(a)+W_*sin(a))*.020, fc+rt*.02+(U*cos(a)+W_*sin(a))*.092], .004, 6); g.add(V, F)
g.make('Fan', M['satin'], sharp=40)
# hoses with band clamps: top hose to the head, bottom hose to the pump
def hose(name, pts, r, mat=M['hose'], clamps=(0, 1)):
    P = smooth_path(pts, 8); V, F = tube(P, r, 14); o = mesh(name, V, F, mat, sharp=0); gc = Geo()
    for t in clamps:
        i = int(t*(len(P)-1)); j = min(len(P)-1, max(1, i)); d = (P[j]-P[j-1]).normalized(); c = P[i]+d*(.012 if t == 0 else -.012)
        torus(gc, c, d, r+.0012, .0017, 20, 6); bolt(gc, c+d.orthogonal().normalized()*(r+.002), d.orthogonal(), .003, .004, washer=False)
    gc.make(name+' clamps', M['raw'], sharp=40); return o
hose('Top hose', [rad_pt(-.16, .085, .005)+Vector((-.012, 0, 0)), rad_pt(-.19, .09, .05), cyl_pt(.150, -.10, -.09), cyl_pt(.142, -.08, -.087)], .0135)
hose('Bottom hose', [rad_pt(-.16, -.09, .005)+Vector((-.012, 0, 0)), rad_pt(-.17, -.12, .05), Vector((-.150, *ph(700, 500))), Vector((-.152, *ph(686, 532))), Vector((-.156, *ph(672, 556))), Vector((-.160, *ph(650, 552)))], .0105)
V, F = tube([Vector((-.160, *ph(652, 551))), Vector((-.158, *ph(638, 545)))], .009, 14); mesh('Pump spigot', V, F, M['alu'])
for s in (-1, 1):
    V, F = slab(phs([(744, 380), (770, 382), (774, 468), (758, 478), (746, 468)]), s*.172, s*.184); o = mesh('Radiator shroud', V, F, M['satin'], sharp=35); bevel(o, .004, 2)
    V, F = tube([rad_pt(s*.165, .10, -.01), S(.60, s*.04)+BX*.015], .008, 8); mesh('Radiator mount', V, F, M['steel'])
    V, F = tube([rad_pt(s*.165, -.105, 0), Vector((s*.10, -.20, .45))], .008, 8); mesh('Radiator mount low', V, F, M['steel'])
# engine mounts: the front hangers end on the head, the rear through the pivot plates
g = Geo()
for s in (-1, 1):
    bolt(g, Vector((s*.100, -.262, .735)), (s, 0, 0), .0075, .006)
V, F = tube([Vector((-.10, -.262, .735)), Vector((.10, -.262, .735))], .007, 10); g.add(V, F)
V, F = tube([Vector((-.144, .205, .325)), Vector((.144, .205, .325))], .008, 10); g.add(V, F)
V, F = tube([Vector((-.144, .225, .58)), Vector((.144, .225, .58))], .008, 10); g.add(V, F)
for s in (-1, 1):
    for p in (Vector((s*.145, .205, .325)), Vector((s*.145, .225, .58))): bolt(g, p, (s, 0, 0), .009, .007)
V, F = slab([(.10, .54), (.15, .62), (.235, .60), (.235, .56), (.16, .52)], -.12, .12); g.add(V, F)
V, F = slab([(.13, .36), (.20, .30), (.215, .34), (.15, .41)], -.12, .12); g.add(V, F)
V, F = slab([(-.23, .62), (-.15, .62), (-.12, .54), (-.20, .52)], -.075, .075); g.add(V, F)
V, F = tube([Vector((0, -.17, .62)), Vector((0, -.262, .72))], .014, 10); g.add(V, F)
g.make('Engine mounts', M['steel'], sharp=40)
# photo 04, below the barrel on the right: a small plate with two slots on the case top, and the coolant hose that climbs
# from the pump to the front of the barrel
def base_slab(h0, h1, w0, w1, x0, x1):
    V = [cyl_pt(h, w, x) for x in (x0, x1) for w in (w0, w1) for h in (h0, h1)]; return V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
V, F = base_slab(-.030, -.008, -.050, .004, -.091, -.0975); o = mesh('Case plate', V, F, M['alu'], sharp=35); bevel(o, .002, 2)
g = Geo()
for w0 in (-.042, -.020):
    V, F = base_slab(-.026, -.012, w0, w0+.012, -.0974, -.0985); g.add(V, F)
g.make('Case plate slots', M['grip'], sharp=40)
g = Geo()
for hh, ww in ((-.027, -.047), (-.027, .001), (-.011, -.047), (-.011, .001)): bolt(g, cyl_pt(hh, ww, -.0975), (-1, 0, 0), .0030, .0026)
g.make('Case plate bolts', M['bolt'], sharp=45)
hose('Barrel hose', [Vector((-.158, *ph(678, 556))), Vector((-.160, *ph(681, 530))), Vector((-.150, *ph(686, 505))), cyl_pt(-.004, -.098, -.104), cyl_pt(-.004, -.080, -.093)], .0105)
