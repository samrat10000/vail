# ---- engine: Sherpa 450 single, upright cylinder with fins, round covers with bolts, radiator with fan, hoses with clamps
RX = lambda y, z: (y, z)
# crankcase core and the right-hand outer cover, traced from photo 04/11
case = phs([(458, 500), (492, 478), (545, 462), (600, 452), (652, 455), (702, 470), (722, 505), (722, 560), (712, 600), (690, 625), (620, 632), (540, 628), (490, 612), (463, 585), (453, 545)])
V, F = slab(case, -.128, .096); o = mesh('Crankcase', V, F, M['alu'], sharp=35); bevel(o, .016, 3)
rcov = phs([(492, 492), (545, 470), (604, 463), (655, 468), (697, 486), (712, 520), (712, 566), (700, 604), (664, 622), (566, 624), (510, 610), (488, 572), (484, 528)])
V, F = slab(rcov, -.126, -.156); o = mesh('Right engine cover', V, F, M['alu'], sharp=35); bevel(o, .010, 3)
lcov = phs([(520, 478), (600, 462), (660, 470), (700, 500), (705, 560), (680, 600), (600, 612), (530, 596)])
V, F = slab(lcov, .094, .118); o = mesh('Left engine cover', V, F, M['alu'], sharp=35); bevel(o, .008, 3)
gb = Geo()
def cover_bolts(poly, x, s, n, inset=.010):
    P = [Vector((0, y, z)) for y, z in poly]; per = sum(((P[(i+1) % len(P)]-P[i]).length for i in range(len(P))))
    pts = resample(P+[P[0]], per/n)[:-1]; c = sum(pts, Vector())/len(pts)
    for p in pts: q = p+(c-p).normalized()*inset; bolt(gb, Vector((x, q.y, q.z)), (s, 0, 0), .0042, .0038)
cover_bolts(rcov, -.156, -1, 16); cover_bolts(lcov, .118, 1, 12)
# clutch cover (big round), water pump cover (small round), on the right
cy, cz = ph(583, 523)
V, F = revolve([(.001, -.156), (.088, -.156), (.088, -.166), (.083, -.171), (.070, -.174), (.066, -.180), (.064, -.188), (.058, -.191), (.001, -.192)], 72, (0, cy, cz), (1, 0, 0), False, True); mesh('Clutch cover', V, F, M['alu'], sharp=30)
for i in range(8): a = 2*pi*i/8+.2; bolt(gb, Vector((-.170, cy+.076*sin(a), cz+.076*cos(a))), (-1, 0, 0), .0042, .0035)
for i in range(5): a = 2*pi*i/5; bolt(gb, Vector((-.186, cy+.052*sin(a), cz+.052*cos(a))), (-1, 0, 0), .0036, .003)
py_, pz_ = ph(643, 533)
V, F = revolve([(.001, -.156), (.047, -.156), (.047, -.172), (.042, -.178), (.001, -.180)], 56, (0, py_, pz_), (1, 0, 0), False, True); mesh('Pump cover', V, F, M['alu'], sharp=30)
for i in range(4): a = 2*pi*i/4+.6; bolt(gb, Vector((-.176, py_+.037*sin(a), pz_+.037*cos(a))), (-1, 0, 0), .0036, .003)
oy, oz = ph(563, 456); V, F = revolve([(.001, 0), (.016, 0), (.016, .014), (.012, .018), (.001, .019)], 20, (-.10, oy, oz), (-.25, 0, 1), False, True); mesh('Oil filler cap', V, F, M['satin'], sharp=40)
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
for k in range(9):
    h = .016+.0115*k; V = [cyl_pt(hh, w, x) for x in (-.079, .079) for w in (-.080, .075) for hh in (h, h+.0030)]; F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]; g.add(V, F)
o = g.make('Cylinder fins', M['alu'], sharp=40); bevel(o, .0015, 1)
cyl_box('Cylinder head', .118, .160, -.088, .082, .086, M['alu'], .010)
cyl_box('Cam cover', .160, H-.004, -.078, .070, .078, M['alu'], .012)
g = Geo()
for x in (-.081, .081):
    for wc in (-.030, .012): V, F = tube([cyl_pt(.006, wc, x), cyl_pt(.168, wc, x)], .0085, 12); g.add(V, F)
g.make('Cylinder bosses', M['alu'], sharp=50)
g = Geo()
for x in (-.042, -.016, .016, .042):
    for wc in (-.035, .030):
        P0, P1 = cyl_pt(.163, wc, x), cyl_pt(H-.006, wc, x); V, F = tube([P0, P1], .0065, 10); g.add(V, F)
g.make('Cam cover ribs', M['alu'], sharp=50)
g = Geo()
for x in (-.070, .070):
    for wc in (-.065, .060): bolt(g, cyl_pt(H-.004, wc, x*.85), ca, .0045, .004)
for wc in (-.08, -.04, 0, .04, .075): bolt(g, cyl_pt(.139, wc, -.087), (-1, 0, 0), .0045, .004)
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
hose('Bottom hose', [rad_pt(-.16, -.09, .005)+Vector((-.012, 0, 0)), rad_pt(-.19, -.12, .06), Vector((-.17, py_-.06, pz_+.03)), Vector((-.17, py_-.035, pz_+.012))], .0135)
V, F = tube([Vector((-.17, py_-.04, pz_+.015)), Vector((-.17, py_-.015, pz_+.002))], .012, 14); mesh('Pump spigot', V, F, M['alu'])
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
