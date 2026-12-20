# ---- controls: tapered bar, ribbed grips, levers on perches, switch blocks, master cylinder, hand guards, mirrors; pegs, pedals, stand
BAR = [Vector((-.425, -.228, 1.163)), Vector((-.29, -.27, 1.155)), Vector((-.22, -.30, 1.135)), Vector((-.12, -.335, 1.10)), Vector((0, BC.y, BC.z))]
BAR = BAR+[Vector((-p.x, p.y, p.z)) for p in reversed(BAR[:-1])]
BP = smooth_path(BAR, 14); rad = [.0112 if abs(p.x) > .25 else .0112+.0030*min(1, (.25-abs(p.x))/.06) for p in BP]
V, F = tube(BP, rad, 22); mesh('Handlebar', V, F, M['steel'], 'Steer', sharp=0)
for s in (-1, 1):
    a0, a1 = Vector((s*.29, -.27, 1.155)), Vector((s*.425, -.228, 1.163)); d = (a1-a0).normalized(); g0 = a0+d*.010
    prof = [(.0118, -.002)]+[(.0165+.0011*(k % 2), .004+.0045*k) for k in range(25)]+[(.0185, .118), (.0185, .124), (.0118, .126)]
    V, F = revolve([(r, z) for r, z in prof], 28, g0, d, False, True); mesh('Grip', V, F, M['grip'], 'Steer', sharp=40)
    V, F = revolve([(.006, 0), (.0165, .0), (.018, .004), (.018, .022), (.014, .026), (.006, .026)], 24, g0+d*.124, d, False, True); mesh('Bar end', V, F, M['satin'], 'Steer', sharp=40)
    # switch block, clamped on the bar inboard of the grip, with buttons
    sb = Vector((s*.262, -.288, 1.150)); V, F = box(sb, (.046, .052, .050)); o = mesh('Switch block', V, F, M['satin'], 'Steer', sharp=35); bevel(o, .010, 3)
    g = Geo()
    for dz, dy, w_ in ((.012, -.028, .010), (-.006, -.028, .012), (.016, .0, .008)):
        V, F = box(sb+Vector((s*.006, dy, dz)), (.016, .008, w_)); g.add(V, F)
    V, F = box(sb+Vector((s*-.004, .02, .028)), (.02, .01, .01)); g.add(V, F)
    o = g.make('Switch buttons', M['grip'], 'Steer', sharp=35); bevel(o, .002, 1)
    # lever perch with the pivot, and the lever blade (dog-leg) ahead of the grip
    pc = Vector((s*.232, -.312, 1.148)); V, F = tube([pc-Vector((s*.012, 0, 0)), pc+Vector((s*.012, 0, 0))], .016, 18); mesh('Lever perch', V, F, M['alu'], 'Steer', sharp=40)
    pv = pc+Vector((s*.028, -.036, 0)); V, F = tube([pv-Vector((0, 0, .012)), pv+Vector((0, 0, .012))], .009, 14); mesh('Lever pivot', V, F, M['alu'], 'Steer', sharp=40)
    g = Geo(); bolt(g, pv+Vector((0, 0, .012)), (0, 0, 1), .004, .004); bolt(g, pv-Vector((0, 0, .012)), (0, 0, -1), .004, .004); g.make('Pivot bolt', M['bolt'], 'Steer', sharp=40)
    V, F = slab([(pv.y-.006, -.010), (pv.y+.012, -.008), (pv.y+.006, .010), (pv.y-.012, .010)], pc.x, pv.x); o = mesh('Perch arm', [(x, y, pv.z+z) for x, y, z in V], F, M['alu'], 'Steer', sharp=35); bevel(o, .003, 1)
    lev = smooth_path([pv, pv+Vector((s*.03, -.015, -.002)), Vector((s*.34, -.340, 1.145)), Vector((s*.405, -.322, 1.138))], 6)
    V, F = tube(lev, [.0085]+[.0062]*(len(lev)-2)+[.0058], 10, prof=[(1, .55), (.3, 1), (-.3, 1), (-1, .55), (-1, -.55), (-.3, -1), (.3, -1), (1, -.55)]); mesh('Lever', V, F, M['alu'], 'Steer', sharp=40)
    V, F = revolve([(.001, 0), (.0068, 0), (.0068, .006), (.001, .006)], 14, lev[-1], (lev[-1]-lev[-2]).normalized(), False, True); mesh('Lever ball end', V, F, M['alu'], 'Steer', sharp=40)
    # hand guard: a curved shell from the bar end forward and round to the perch
    hp = smooth_path([Vector((s*.432, -.232, 1.160)), Vector((s*.447, -.300, 1.155)), Vector((s*.432, -.395, 1.150)), Vector((s*.380, -.438, 1.150)), Vector((s*.305, -.432, 1.148)), Vector((s*.262, -.376, 1.172)), Vector((s*.244, -.338, 1.186))], 8)
    P_, T_, N_, B_ = frames(hp, (0, 0, 1)); R2 = []
    for i, p in enumerate(P_):
        u = i/(len(P_)-1); q = min(1, max(0, (u-.30)/.22)); sm = q*q*(3-2*q); hh = (.0085+.034*sm)*(1-.55*max(0, u-.72)/.28); tt = (.009+.003*sm)*(1-.5*max(0, u-.8)/.2)
        lo = 1-.75*max(0, u-.55)/.45; R2.append([p+Vector((0, 0, -.004*sm))+N_[i]*z*hh*(1 if z > 0 else lo)+B_[i]*(x*tt+.006*(1-z*z)) for x, z in superring(0, 0, 1, 1, 1, 24, 3.2)])   # an arm at the bar end that swells into a rounded shield
    V, F = grid(R2, True, False, True); o = mesh('Hand guard', V, F, M['grain'], 'Steer', sharp=30)
    V, F = tube([Vector((s*.432, -.232, 1.160)), Vector((s*.432, -.250, 1.160))], .012, 14); mesh('Hand guard mount', V, F, M['satin'], 'Steer')
    # mirror: stalk with a ball joint, round head, glass
    ms = [Vector((s*.255, -.300, 1.176)), Vector((s*.270, -.285, 1.25)), Vector((s*.300, -.255, 1.33)), Vector((s*.318, -.236, 1.365))]
    V, F = tube(smooth_path(ms, 6), .0058, 10); mesh('Mirror stalk', V, F, M['steel'], 'Steer', sharp=0)
    V, F = revolve([(.001, -.008), (.009, -.004), (.009, .004), (.001, .008)], 14, ms[-1], (0, 0, 1), False, True); mesh('Mirror joint', V, F, M['alu'], 'Steer', sharp=40)
    mc = Vector((s*.322, -.226, 1.385)); mn = Vector((s*.62, 1, .12)).normalized()      # turned out so the rider sees past the shoulder; from the side the round face shows, as in 04
    V, F = revolve([(.001, -.016), (.030, -.016), (.044, -.010), (.0475, -.002), (.0465, .006), (.044, .008), (.001, .008)], 48, mc, mn, False, True); mesh('Mirror head', V, F, M['satin'], 'Steer', sharp=30)
    V, F = revolve([(.001, .0078), (.0425, .0078), (.0425, .0088), (.001, .0088)], 48, mc, mn, False, True); mesh('Mirror glass', V, F, M['chrome'], 'Steer', sharp=30)
    V, F = tube([ms[-1], mc-mn*.012], .006, 10); mesh('Mirror neck', V, F, M['alu'], 'Steer')
# right: brake master cylinder with its reservoir and cap; left: clutch cable adjuster; right: throttle housing
mc_ = Vector((-.225, -.300, 1.162)); V, F = tube([mc_+Vector((.012, 0, 0)), mc_+Vector((-.012, -.035, -.005))], .011, 16); mesh('Master cylinder', V, F, M['alu'], 'Steer')
rv = Vector((-.215, -.292, 1.192)); V, F = box(rv, (.040, .030, .030)); o = mesh('Brake reservoir', V, F, M['satin'], 'Steer', sharp=35); bevel(o, .006, 2)
V, F = box(rv+Vector((0, 0, .017)), (.036, .026, .005)); o = mesh('Reservoir cap', V, F, M['raw'], 'Steer', sharp=35); bevel(o, .0015, 1)
g = Geo()
for dx in (-.012, .012): bolt(g, rv+Vector((dx, 0, .0195)), (0, 0, 1), .002, .0015, washer=False)
g.make('Reservoir screws', M['bolt'], 'Steer', sharp=40)
V, F = tube([rv-Vector((0, 0, .015)), mc_+Vector((0, .004, .006))], .008, 10); mesh('Reservoir stem', V, F, M['alu'], 'Steer')
V, F = tube([Vector((-.282, -.268, 1.156)), Vector((-.300, -.262, 1.157))], .022, 20); mesh('Throttle housing', V, F, M['satin'], 'Steer', sharp=40)
V, F = tube([Vector((.282, -.300, 1.150)), Vector((.262, -.336, 1.135))], .007, 10); mesh('Clutch adjuster', V, F, M['raw'], 'Steer')

# ---- foot controls
for s in (-1, 1):
    pc = PEG*Vector((s, 1, 1)); 
    prof = [(-1, .55), (-.9, .75), (.9, .75), (1, .55), (1, -.55), (-1, -.55)]
    V, F = tube([pc+Vector((-s*.050, 0, 0)), pc+Vector((s*.060, 0, 0))], .021, 6, True, (0, 0, 1), prof); o = mesh('Foot peg', V, F, M['satin'], sharp=35)
    g = Geo()
    for k in range(5):
        V, F = box(pc+Vector((s*(-.035+.022*k), 0, .019)), (.016, .040, .010)); g.add(V, F)
    o = g.make('Peg rubber', M['grip'], sharp=35); bevel(o, .003, 2)
    V, F = tube([pc+Vector((-s*.050, -.012, 0)), pc+Vector((-s*.050, .012, 0))], .009, 12); mesh('Peg pivot', V, F, M['bolt'])
    hz = [(pc.y-.055, pc.z+.020), (pc.y+.030, pc.z+.035), (PIV.y+.025, PIV.z+.02), (PIV.y-.045, PIV.z-.030), (pc.y-.060, pc.z-.025)]
    V, F = slab(hz, s*.141, s*.123); o = mesh('Peg hanger', V, F, M['alu'], sharp=35); bevel(o, .006, 2)
    V, F = tube([Vector((s*.141, pc.y, pc.z)), pc+Vector((-s*.050, 0, 0))], .012, 12); mesh('Peg bracket', V, F, M['alu'])
    g = Geo()
    for dy, dz in ((-.035, .0), (.03, .02), (PIV.y-pc.y-.01, PIV.z-pc.z)): bolt(g, Vector((s*.142, pc.y+dy, pc.z+dz)), (s, 0, 0), .0055, .005)
    g.make('Hanger bolts', M['bolt'], sharp=40)
    # folded pillion peg on its own hanger from the subframe
    pp = Vector((s*.150, .415, .505)); V, F = tube([Vector((s*.118, .44, .70)), Vector((s*.130, .42, .56)), pp], .010, 12, prof=[(1.6, 1), (-1.6, 1), (-1.6, -1), (1.6, -1)]); mesh('Pillion peg hanger', V, F, M['alu'])
    V, F = tube([pp, pp+Vector((0, -.012, .095))], .015, 6, True, None, prof); mesh('Pillion peg', V, F, M['grip'], sharp=35)
# brake pedal (right), with the rear master cylinder and its reservoir on the hanger
bp0 = Vector((-.128, .248, .438)); bp = smooth_path([bp0, Vector((-.140, .17, .405)), Vector((-.150, .07, .395)), Vector((-.162, .035, .398))], 6)
V, F = tube(bp, .0085, 10, prof=[(1, .5), (-1, .5), (-1, -.5), (1, -.5)]); mesh('Brake pedal', V, F, M['alu'], sharp=35)
V, F = box(Vector((-.170, .035, .402)), (.045, .028, .010)); o = mesh('Brake pedal tip', V, F, M['raw'], sharp=35); bevel(o, .003, 1)
V, F = tube([bp0+Vector((.012, 0, 0)), bp0+Vector((-.012, 0, 0))], .013, 16); mesh('Pedal pivot', V, F, M['bolt'])
rm = Vector((-.122, .29, .50)); V, F = tube([rm, rm+Vector((0, -.012, -.065))], .011, 14); mesh('Rear master cylinder', V, F, M['alu'])
V, F = tube([rm+Vector((0, -.012, -.065)), Vector((-.128, .225, .425))], .004, 8); mesh('Master pushrod', V, F, M['bolt'])
rr_ = Vector((-.128, .33, .58)); V, F = tube([rr_, rr_+Vector((0, 0, .045))], .014, 16); mesh('Rear reservoir', V, F, M['satin'], sharp=40)
# gear lever (left) with the toe peg and the link rod to the shift shaft
gp0 = Vector((.130, .250, .445)); gl = smooth_path([gp0, Vector((.140, .16, .465)), Vector((.150, .075, .452)), Vector((.155, .060, .45))], 6)
V, F = tube(gl, .0075, 10, prof=[(1, .5), (-1, .5), (-1, -.5), (1, -.5)]); mesh('Gear lever', V, F, M['alu'], sharp=35)
V, F = tube([Vector((.150, .062, .452)), Vector((.205, .062, .452))], .009, 6, True, None, [(-1, .55), (-.9, .75), (.9, .75), (1, .55), (1, -.55), (-1, -.55)]); mesh('Gear toe peg', V, F, M['grip'], sharp=35)
V, F = tube([gp0+Vector((-.012, 0, 0)), gp0+Vector((.012, 0, 0))], .012, 16); mesh('Gear pivot', V, F, M['bolt'])
ss = Vector((.132, .118, .505)); V, F = tube([gl[len(gl)//2]+Vector((0, 0, .01)), ss], .004, 8); mesh('Shift rod', V, F, M['bolt'])
V, F = tube([ss, ss+Vector((-.012, 0, 0))], .009, 12); mesh('Shift shaft', V, F, M['alu'])
# side stand (left): leg with a foot pad and a return spring, folded up
sp = NODES['Stand'].location; se = sp+Vector((.016, .300, .070))
V, F = tube([sp, sp.lerp(se, .5)+Vector((.004, 0, .004)), se], [.016, .013, .011], 14); mesh('Side stand leg', V, F, M['steel'], 'Stand')
V, F = box(se+Vector((.002, .012, -.006)), (.034, .060, .010)); o = mesh('Side stand foot', V, F, M['steel'], 'Stand', sharp=35); bevel(o, .003, 1)
V, F = tube([se+Vector((.014, -.01, .0)), se+Vector((.034, -.02, .018))], .006, 8); mesh('Side stand tab', V, F, M['steel'], 'Stand')
sps = []
for i in range(120):
    t = i/119; c = (sp+Vector((.024, .03, .012))).lerp(Vector((.140, .19, .33)), t); a = t*2*pi*14; sps.append(c+Vector((0, .0045*cos(a), .0045*sin(a))))
V, F = tube(sps, .0013, 6); mesh('Stand spring', V, F, M['bolt'], sharp=0)
V, F = tube([sp+Vector((-.012, 0, .002)), Vector((.110, .030, .310)), Vector((.110, .10, .36)), Vector((.12, .19, .33))], .012, 10); mesh('Side stand bracket', V, F, M['steel'])
V, F = tube([sp+Vector((-.012, 0, 0)), sp+Vector((.028, 0, 0))], .010, 12); mesh('Stand pivot bolt', V, F, M['bolt'], 'Stand')
# footrest plate on the right: a black cast plate that carries the peg, the brake pedal pivot and the rear master cylinder (photo 04, px 445-522);
# it hides the frame behind it. Lightening holes, a hole for the peg, bolt heads where the photo shows them.
gp, gb_ = Geo(), Geo()
fp = [(455, 470), (492, 465), (515, 478), (522, 515), (517, 556), (506, 598), (490, 614), (471, 609), (462, 578), (449, 548), (444, 505)]
holes = [circle2(ph(462, 530), .033, 24), circle2(ph(498, 503), .012, 16), circle2(ph(500, 575), .011, 16)]
V, F = flat(phs(fp), holes, -.168, -.177, lambda u, v, w: Vector((w, u, v))); gp.add(V, F)
o = gp.make('Footrest plate', M['satin'], sharp=35); bevel(o, .003, 2)
for px_, py_ in ((480, 478), (508, 486), (513, 530), (500, 547), (470, 596), (493, 604), (452, 512)):
    y_, z_ = ph(px_, py_); bolt(gb_, Vector((-.177, y_, z_)), (-1, 0, 0), .0050, .0045)
gb_.make('Footrest plate bolts', M['bolt'], sharp=40)
V, F = revolve([(.033, -.168), (.037, -.168), (.037, -.180), (.033, -.180)], 28, (0, *ph(462, 530)), (1, 0, 0), True); mesh('Peg boss', V, F, M['satin'], sharp=40)
