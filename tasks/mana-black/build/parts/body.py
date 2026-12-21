# ---- body: tank with front lobes and rails, seat, tail, side panels, plate holder, lamps, rear hugger
top = [(540, 346), (560, 330), (575, 313), (590, 292), (610, 272), (630, 256), (650, 245), (670, 238), (690, 236), (710, 237), (728, 241), (745, 250), (760, 262), (768, 272)]
bot = [(540, 372), (560, 377), (600, 381), (650, 381), (700, 379), (740, 376), (760, 372), (768, 362)]
wid = [(540, .12), (560, .15), (600, .19), (650, .225), (700, .232), (740, .22), (760, .18), (768, .12)]
R2 = []
for px in np.linspace(540, 768, 56):
    tz = it(top, px); bz = it(bot, px); y, zt = ph(px, tz); _, zb = ph(px, bz); cz = zb+.42*(zt-zb); knee = max(0, 1-(px-540)/110)
    R2.append([Vector((x, y, z)) for x, z in superring(0, cz, it(wid, px), cz-zb, zt-cz, 64, 3.2, .42, .10+.35*knee)])
V, F = grid(R2, True, False, True); o = mesh('Tank', V, F, M['paint'], sharp=40)
# lower black edge of the tank: a separate trim band along the bottom with a crisp step
R3 = []
for px in np.linspace(548, 762, 40):
    y, zb = ph(px, it(bot, px)); w = it(wid, px); knee = max(0, 1-(px-540)/110); hb = .022
    R3.append([Vector((s*(w*(1-(.10+.35*knee)*.5)+.0025), y, zb+h)) for s, h in [(-1, hb), (-1, .002), (1, .002), (1, hb)]])
V, F = grid(R3, False, False); o = mesh('Tank lower edge', V, F, M['satin'], sharp=0); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .003
for s in (-1, 1):                                                                       # front lobes, outside the fork's sweep
    R2 = []
    for px in np.linspace(652, 806, 34):                                                # starts on the tank side (photo 04: rear edge at px 653, sweeping forward low down)
        y, _ = ph(px, 0); zt = ph(px, it([(652, 262), (700, 262), (740, 268), (780, 282), (800, 300), (806, 318)], px))[1]; zb = ph(px, it([(652, 338), (675, 348), (700, 360), (730, 362), (760, 364), (790, 360), (806, 345)], px))[1]
        q = min(1, (px-652)/45); w = (.008+.036*q*q*(3-2*q))*(1-((px-700)/112)**4 if px > 700 else 1)**.5+.003; cx = s*(.222+.008*max(0, px-700)/106); cz = (zt+zb)/2
        R2.append([Vector((x, y, z)) for x, z in superring(cx, cz, w, cz-zb, zt-cz, 40, 2.6)])
    V, F = grid(R2, True, False, True); mesh('Tank shroud', V, F, M['paint'], sharp=40)
    # the black blade-shaped shroud ahead of the tank, inside the rail loop (photo 04: px 745-852, py 288-330)
    blade = phs([(746, 312), (750, 295), (775, 290), (805, 288), (835, 291), (850, 297), (853, 306), (846, 316), (820, 321), (790, 324), (760, 330), (748, 326)])
    V, F = slab(blade, s*.256, s*.278); o = mesh('Tank wing', V, F, M['satin'], sharp=35); bevel(o, .007, 3)
    V, F = slab(phs([(760, 304), (800, 301), (838, 303), (836, 308), (800, 307), (762, 311)]), s*.2785, s*.2805); mesh('Tank wing groove', V, F, M['grain'], sharp=40)
fc_ = Vector((0, ph(718, 0)[0], ph(0, 238)[1]-.006))
V, F = revolve([(.001, 0), (.034, 0), (.036, .005), (.033, .010), (.024, .012), (.001, .013)], 48, fc_, (0, -.1, 1), False, True); mesh('Filler cap', V, F, M['alu'], sharp=35)
g = Geo()
for i in range(6): a = 2*pi*i/6; bolt(g, fc_+Vector((.040*cos(a), .040*sin(a), .0)), (0, -.1, 1), .003, .002, washer=False)
g.make('Filler cap screws', M['bolt'], sharp=40)
for s in (-1, 1):                                                                       # tank rails around the front lobes, with clamps
    rp = [(712, 384, .262), (708, 330, .288), (716, 276, .290), (760, 268, .292), (840, 282, .292), (896, 298, .270), (902, 312, .262), (885, 324, .262), (820, 330, .292), (760, 352, .292), (730, 384, .282), (712, 384, .262)]   # outboard of the tank and its shrouds
    RP = smooth_path([P3(px, py, s*x) for px, py, x in rp], 8); V, F = tube(RP, .0127, 14); mesh('Tank rail', V, F, M['steel'], sharp=0)
    V, F = tube(smooth_path([P3(800, 275, s*.292), P3(789, 278, s*.240), P3(781, 284, s*.17), Vector((s*.084, -.366, .905)), Vector((s*.072, -.361, .913))], 6), .011, 10); mesh('Tank rail brace', V, F, M['steel'])   # over the blade and ahead of the shroud to the frame spar
    V, F = tube(smooth_path([P3(712, 384, s*.262), P3(716, 392, s*.17), Vector((s*.090, -.268, .742))], 6), .011, 10); mesh('Tank rail foot', V, F, M['steel'])   # down and in to the frame's lower front mount
    g = Geo()
    for p in (P3(800, 275, s*.292), P3(716, 391, s*.15)):
        torus(g, p, (1, 0, 0), .016, .004, 20, 6); bolt(g, p+Vector((s*.005, 0, -.02)), (s, 0, 0), .005, .005)
    g.make('Rail clamps', M['alu'], sharp=40)
# seat: one piece, long, flat, rises to the tail; piping along the edge
stp = [(192, 299), (230, 298), (270, 299), (300, 302), (350, 305), (400, 310), (440, 318), (470, 325), (495, 329), (520, 327), (545, 318), (565, 309), (580, 300), (590, 293)]
sbp = [(192, 311), (230, 314), (270, 318), (300, 322), (350, 330), (400, 340), (450, 350), (500, 358), (540, 360), (570, 345), (590, 318)]
swp = [(192, .070), (230, .080), (270, .090), (300, .10), (400, .13), (480, .155), (540, .14), (575, .10), (590, .05)]
R2 = []; pipe_l, pipe_r = [], []
for px in np.linspace(192, 590, 80):
    y, zt = ph(px, it(stp, px)); _, zb = ph(px, it(sbp, px)); cz = zb+.55*(zt-zb); sec = superring(0, cz, it(swp, px), cz-zb, zt-cz, 48, 4.2, .25, .05)
    R2.append([Vector((x, y, z)) for x, z in sec])
    k = 48//8; pipe_r.append(Vector((sec[k-1][0], y, sec[k-1][1]))); pipe_l.append(Vector((sec[48//2-k+1][0], y, sec[48//2-k+1][1])))
V, F = grid(R2, True, False, True); mesh('Seat', V, F, M['seat'], sharp=40)
for P_ in (pipe_l, pipe_r): V, F = tube(P_[1:-1], .0021, 8); mesh('Seat piping', V, F, M['piping'], sharp=0)
st_l, st_r = [], []                                                                    # stitch lines along the top, a finger inboard of the piping
for px in np.linspace(200, 585, 160):
    y, zt = ph(px, it(stp, px)); _, zb = ph(px, it(sbp, px)); cz = zb+.55*(zt-zb); sec = superring(0, cz, it(swp, px), cz-zb, zt-cz, 48, 4.2, .25, .05)
    for idx, L_ in ((8, st_r), (16, st_l)):
        x, z = sec[idx]; c = Vector((0, y, cz)); q = Vector((x, y, z)); L_.append(q+(q-c).normalized()*.0007)
g = Geo()
for L_ in (st_l, st_r):
    seg = resample(L_, .003)
    for i in range(0, len(seg)-2, 3): V, F = tube([seg[i], seg[i+2]], .0011, 6); g.add(V, F)
g.make('Seat stitching', M['thread'], sharp=0)
ttp = [(132, 301), (200, 305), (260, 312), (300, 318)]; tbp = [(132, 312), (160, 326), (200, 334), (260, 340), (300, 346)]; twp = [(132, .035), (160, .07), (220, .09), (300, .105)]
R2 = []
for px in np.linspace(132, 300, 30):
    y, zt = ph(px, it(ttp, px)); _, zb = ph(px, it(tbp, px)); cz = (zt+zb)/2
    R2.append([Vector((x, y, z)) for x, z in superring(0, cz, it(twp, px), cz-zb, zt-cz, 40, 5)])
V, F = grid(R2, True, False, True); o = mesh('Tail', V, F, M['satin'], sharp=35)
V, F = slab(phs([(136, 296), (194, 296), (194, 303), (136, 303)]), -.066, .066); o = mesh('Luggage plate', V, F, M['grain'], sharp=35); bevel(o, .004, 2)
pan = phs([(150, 310), (300, 316), (400, 330), (455, 345), (470, 352), (468, 372), (430, 392), (398, 412), (380, 422), (356, 427), (320, 423), (291, 414), (260, 392), (226, 365), (190, 340), (160, 322)])
ins = phs([(206, 344), (258, 341), (323, 368), (334, 404), (292, 408), (247, 382)])
ptop = [(150, 310), (300, 316), (400, 330), (455, 345), (470, 352)]
pbot = [(150, 318), (160, 322), (190, 340), (226, 365), (260, 392), (291, 414), (320, 423), (356, 427), (380, 422), (398, 412), (430, 392), (468, 372), (470, 360)]
def crease(px): return 332+(398-332)*(px-205)/(450-205)
def panel_x(px, py):
    """outer face of the side panel: the upper part bulges out and ends in a crisp crease (photo 04), the lower part steps in around the grey inset"""
    zt, zb = it(ptop, px), it(pbot, px); c = min(max(crease(px), zt+4), zb-2)
    if py <= c: u = (py-zt)/max(1, c-zt); return .121+.021*sin(pi*min(1, u*.9+.1))**.6
    u = (py-c)/max(1, zb-c); return .124+.004*(1-u)-.010*u*u
gb = Geo()
for s in (-1, 1):
    R2 = []
    for px in np.linspace(150, 470, 70):
        zt, zb = it(ptop, px), it(pbot, px); c = min(max(crease(px), zt+4), zb-2)
        col = [zt+(c-zt)*k/14 for k in range(14)]+[c+.6]+[c+.6+(zb-c-.6)*k/10 for k in range(1, 11)]
        R2.append([Vector((s*panel_x(px, py), *ph(px, py))) for py in col])
    V, F = grid(R2, False, False); o = mesh('Side panel', V, F, M['satin'], sharp=28); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .030; m.offset = -1
    V, F = slab(ins, s*.1215, s*.1265); o = mesh('Side panel inset', V, F, M['camo'], sharp=35); bevel(o, .0015, 1)
    c_ = sum((Vector(p) for p in ins), Vector((0, 0)))/len(ins); lip = [tuple(c_+(Vector(p)-c_)*1.10) for p in ins]
    V, F = flat([tuple(p) for p in lip], [[tuple(p) for p in ins]], s*.120, s*.1295, lambda u, v, w: Vector((w, u, v))); o = mesh('Inset frame', V, F, M['satin'], sharp=35); bevel(o, .002, 1)
    V, F = slab(phs([(462, 392), (520, 386), (562, 386), (576, 398), (560, 416), (480, 422)]), s*.10, s*.145); o = mesh('Under seat panel', V, F, M['paint'], sharp=35); bevel(o, .008, 2)
    for px, py, r in ((318, 316, .0095), (216, 323, .0080), (372, 402, .0085)):
        c = P3(px, py, s*(panel_x(px, py)-.001)); V, F = revolve([(.001, 0), (r*1.6, 0), (r*1.6, .003), (r, .004), (r, .009), (r*.7, .011), (.001, .011)], 24, c, (s, 0, 0), False, True); gb.add(V, F)
gb.make('Side panel bolts', M['blackbolt'], sharp=40)
V, F = slab(phs([(140, 310), (128, 312), (118, 326), (104, 336), (96, 342), (100, 348), (112, 342), (126, 332), (142, 322)]), -.030, .030); o = mesh('Plate holder', V, F, M['satin'], sharp=35); bevel(o, .004, 2)
pc = P3(82, 373); V, F = box(pc, (.19, .005, .16)); V = [(Matrix.Rotation(radians(24), 3, 'X') @ (Vector(v)-pc))+pc for v in V]; o = mesh('Number plate', V, F, M['satin'], sharp=35); bevel(o, .003, 2)
V, F = box(pc+Vector((0, -.006, .0)), (.205, .006, .175)); V = [(Matrix.Rotation(radians(24), 3, 'X') @ (Vector(v)-pc))+pc for v in V]; o = mesh('Plate frame', V, F, M['grain'], sharp=35); bevel(o, .004, 2)
for s in (-1, 1):                                                                       # rear indicators on stalks; the tail lamps sit inside them
    c0, c1 = P3(130, 318, s*.085), P3(86, 320, s*.098)
    V, F = tube([P3(140, 318, s*.02), c0], .0075, 10); mesh('Indicator stalk', V, F, M['grain'])
    V, F = tube([c0, c0.lerp(c1, .55), c1], [.008, .012, .0145], 20); mesh('Indicator body', V, F, M['satin'], sharp=40)
    V, F = revolve([(.001, 0), (.0145, 0), (.0135, .007), (.001, .009)], 24, c1, (0, 1, 0), False, True); mesh('Indicator lens', V, F, M['orange'], sharp=40)
    V, F = revolve([(.001, .0), (.0075, .0), (.0075, .0035), (.001, .0045)], 20, c1+Vector((0, .0075, .0)), (0, 1, 0), False, True); mesh('Tail lamp', V, F, M['red'], sharp=40)
V, F = tube([P3(222, 330, -.10), P3(222, 296, -.07), P3(222, 294, .07), P3(222, 330, .10)], .006, 8, prof=[(1.6, .5), (-1.6, .5), (-1.6, -.5), (1.6, -.5)]); mesh('Seat strap', V, F, M['grain'])
R2 = []                                                                             # rear hugger: close over the front of the tyre, bolted to the swingarm
for a in np.linspace(radians(4), radians(74), 34):
    d = Vector((0, -sin(a), cos(a))); c = AR+d*(.360+.006*(a-radians(4)))
    R2.append([c+Vector((x, 0, 0))-d*.012*(x/.088)**2 for x in np.linspace(-.088, .088, 13)])
V, F = grid(R2, False, False); o = mesh('Rear hugger', V, F, M['satin'], 'Swingarm', sharp=0); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .0035
for s in (-1, 1):
    a = radians(74); p = AR+Vector((s*.080, -sin(a)*.367, cos(a)*.367)); q = PIV.lerp(AR, (p.y-PIV.y)/(AR.y-PIV.y))+Vector((s*ARMX((p.y-PIV.y)/(AR.y-PIV.y)), 0, .03))
    V, F = slab([(p.y-.02, p.z+.01), (p.y+.02, p.z+.01), (q.y+.025, q.z), (q.y-.025, q.z)], s*.075, s*(ARMX(.5)+.0)); o = mesh('Hugger bracket', V, F, M['satin'], 'Swingarm', sharp=35); bevel(o, .003, 1)
