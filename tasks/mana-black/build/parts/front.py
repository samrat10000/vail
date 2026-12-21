# ---- front: upside-down fork, clamps, guards, hugger, caliper; headlight, screen and beak on the body; dash on the bars
FX = .105
def along(t0, t1, x, prof, n=24):
    """a turned part on the fork leg axis: prof = (t, r) pairs"""
    return grid([[L(t, x)+(Vector((1, 0, 0))*cos(2*pi*i/n)+BX*sin(2*pi*i/n))*r for i in range(n)] for t, r in prof], True, False, True)
gi, go, gf, gc = Geo(), Geo(), Geo(), Geo()
for x in (-FX, FX):
    s = np.sign(x)
    V, F = along(0, 0, x, [(.05, .0215), (.62, .0215)], 32); gi.add(V, F)                                             # 43 mm inner tube, bare metal
    V, F = along(0, 0, x, [(.355, .026), (.358, .0305), (.385, .0305), (.392, .0295), (.80, .0295), (.81, .0285), (.86, .0285), (.865, .022), (.872, .022)], 36); go.add(V, F)   # outer tube, seal holder, cap
    V, F = along(0, 0, x, [(.3555, .0225), (.362, .0255), (.362, .0215)], 32); gc.add(V, F)                          # dust seal lip
    # top cap: hex nut with a gold-anodised preload adjuster in its centre, as on the real fork
    V, F = along(0, 0, x, [(.8715, .0205), (.874, .0218), (.888, .0218), (.890, .0195), (.891, .0110), (.896, .0105), (.898, .0080)], 6); go.add(V, F)
    V, F = along(0, 0, x, [(.8975, .0070), (.905, .0070), (.906, .0045), (.906, .001)], 16); gc.add(V, F)
    V, F = along(0, 0, x, [(.78, .0300), (.783, .0306), (.792, .0306), (.795, .0300)], 36); gc.add(V, F)               # ring just under the top clamp
    # axle foot: a block round the axle with a pinch slot and two pinch bolts
    foot = [(-.040, .018), (-.032, .027), (.0, .029), (.035, .028), (.075, .0235), (.085, .0225)]
    V, F = along(0, 0, x, foot, 28); gf.add(V, F)
    V, F = box(L(.0, x)+BX*.028, (.034, .026, .05), Matrix.Rotation(-RAKE, 3, 'X')); gf.add(V, F)
    for dt in (-.012, .012): bolt(gf, L(dt, x)+BX*.032+Vector((s*.017, 0, 0)), (s, 0, 0), .0045, .004)
    # guard: a shell in front of and outside the inner tube, wider at the top, two bolts at the foot and a clamp at the top
    R2 = []
    for t in np.linspace(.07, .345, 20):
        c = L(t, x); w = 1+.25*(t-.07)/.275; row = []
        for a in np.linspace(-.15*pi, .75*pi, 16): row.append(c+((-BX)*cos(a)+Vector((s, 0, 0))*sin(a))*.0345*w)
        R2.append(row)
    V, F = grid(R2, False, False); o = mesh('Fork guard', V, F, M['grain'], 'Fork_Lower', sharp=0); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .0035; m.offset = 1
    gb = Geo()
    for t in (.09, .26):
        V, F = tube([L(t, x)+Vector((s*.010, 0, 0))-BX*.018, L(t, x)+Vector((s*.010, 0, 0))-BX*.036], .0055, 10); gb.add(V, F)
        bolt(gb, L(t, x)+Vector((s*.010, 0, 0))-BX*.037, -BX, .0045, .0035)
    gb.make('Guard bolts', M['blackbolt'], 'Fork_Lower', sharp=40)
    w_ = 1+.25*(.20-.07)/.275; rc = L(.20, x)+((-BX)*cos(.18*pi)+Vector((s, 0, 0))*sin(.18*pi))*(.0345*w_+.0055); R3 = Matrix.Rotation(-RAKE, 3, 'X') @ Matrix.Rotation(s*.18*pi, 3, 'Z')   # big orange reflector on the outer front face (photo 04/10)
    V, F = box(rc, (.006, .026, .072), R3); o = mesh('Fork reflector', V, F, M['orange'], 'Fork_Lower'); bevel(o, .0035, 3, 20)
gi.make('Fork inner tubes', M['slider'], 'Fork_Lower', sharp=0); gf.make('Fork feet', M['alu'], 'Fork_Lower', sharp=40)
go.make('Fork outer tubes', M['steel'], 'Steer', sharp=50); gc.make('Fork seals', M['grip'], 'Steer', sharp=40)
# clamps: bottom clamp under the head tube, top clamp with the bar risers, steering stem and nut
for nm, t, th in (('Bottom clamp', .60, .028), ('Top clamp', .80, .022)):
    pts = [(-.142, 0), (-.128, .030), (-.06, .044), (0, .050), (.06, .044), (.128, .030), (.142, 0), (.128, -.030), (.07, -.050), (0, -.058), (-.07, -.050), (-.128, -.030)]
    pts = smooth_path([Vector((a, b, 0)) for a, b in pts+pts[:1]], 4)[:-1]
    R2 = [[S(t+dt)+Vector((p.x, 0, 0))+BX*(p.y-OFF*.5) for p in pts] for dt in (-th/2, th/2)]
    V, F = grid(R2, True, False, True); o = mesh(nm, V, F, M['alu'], 'Steer', sharp=40); bevel(o, .004, 2)
    g = Geo()
    for x in (-FX, FX):
        for k in (-1, 1): bolt(g, L(t+k*th*.25, x)-BX*.021, -BX, .0042, .004)
    g.make(nm+' bolts', M['blackbolt'], 'Steer', sharp=40)
V, F = tube([S(.55), S(.835)], .021, 20); mesh('Steering stem', V, F, M['steel'], 'Steer')
g = Geo(); bolt(g, S(.811), AX, .016, .008); g.make('Stem nut', M['alu'], 'Steer', sharp=40)
for x in (-.035, .035):
    V, F = tube([S(.81, x), S(.865, x)], .0155, 18); mesh('Bar riser', V, F, M['alu'], 'Steer')
BC = S(.865)+AX*.005
V, F = box(BC, (.11, .034, .03), Matrix.Rotation(-RAKE, 3, 'X')); o = mesh('Bar clamp', V, F, M['alu'], 'Steer'); bevel(o, .008, 3)
g = Geo()
for x in (-.045, .045):
    for k in (-1, 1): bolt(g, BC+Vector((x, k*.009, .016)), AX, .004, .004, washer=False)
g.make('Bar clamp bolts', M['blackbolt'], 'Steer', sharp=40)
# front caliper: two pistons, two halves either side of the disc and a bridge over its edge; on the left leg behind the disc
o_dir = Vector((0, .118, -.062)).normalized(); tang = Vector((0, -o_dir.z, o_dir.y)); cal = AF+o_dir*.149+Vector((.066, 0, 0))
half = [(-.046, -.022), (-.040, -.028), (.040, -.028), (.047, -.020), (.050, .012), (.042, .026), (-.042, .026), (-.050, .012)]
fr = lambda u, v, w: cal+tang*u+o_dir*v+Vector((w, 0, 0))
g = Geo()
V, F = flat(half, [], .0065, .030, fr); g.add(V, F)                                         # outer half with the pistons
V, F = flat(half, [], -.022, -.0065, fr); g.add(V, F)                                       # inner half
V, F = flat([(-.040, .014), (.040, .014), (.044, .026), (-.044, .026)], [], -.022, .030, fr); g.add(V, F)   # bridge over the disc edge
o = g.make('Front caliper', M['alu'], 'Fork_Lower', sharp=40); bevel(o, .004, 2)
g = Geo()
for u in (-.022, .022): V, F = revolve([(.001, .030), (.0165, .030), (.0170, .037), (.001, .038)], 24, cal+tang*u, (1, 0, 0), False, True); g.add(V, F)
bolt(g, cal+o_dir*.027+Vector((.02, 0, 0)), o_dir, .0035, .006, washer=False)
V, F = tube([cal+tang*.0+o_dir*.018+Vector((-.02, 0, 0)), cal+o_dir*.018+Vector((.035, 0, 0))], .003, 8); g.add(V, F)        # pad pin
for u in (-.040, .040): V, F = tube([cal+tang*u+Vector((.030, 0, 0))-o_dir*.012, L(-.03 if u > 0 else .07, FX)+BX*.024], .010, 10); g.add(V, F)   # mount lugs to the leg
g.make('Front caliper details', M['alu'], 'Fork_Lower', sharp=40)
g = Geo()
for u in (-.040, .040): bolt(g, cal+tang*u+Vector((.030, 0, 0))-o_dir*.012, (1, 0, 0), .0055, .005)
g.make('Front caliper bolts', M['blackbolt'], 'Fork_Lower', sharp=40)
# front hugger: close over the tyre, long rear flap, two brackets to the guards
R2 = []
for a in np.linspace(radians(-20), radians(110), 56):
    d = Vector((0, sin(a), cos(a))); r = .380 if a < radians(60) else .380-.025*(a-radians(60)); c = AF+d*r
    hw = .076 if a < radians(80) else .076-.02*(a-radians(80))/radians(30); row = []
    for u in np.linspace(-1, 1, 17): row.append(c+Vector((u*hw*(1-.12*u*u), 0, 0))-d*(.010*u*u+.026*u**8))   # a channel: the side walls turn down toward the tyre
    R2.append(row)
V, F = grid(R2, False, False); o = mesh('Front hugger', V, F, M['satin'], 'Fork_Lower', sharp=0); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .0035
for s in (-1, 1):
    pa = AF+Vector((s*.058, .38*sin(radians(20)), .38*cos(radians(20))-.0095)); pb = L(.39, s*(FX-.030))
    V, F = tube([pa, pa.lerp(pb, .5)+Vector((s*.008, 0, 0)), pb], .0045, 8, prof=[(1.6, .6), (-1.6, .6), (-1.6, -.6), (1.6, -.6)]); mesh('Hugger bracket', V, F, M['steel'], 'Fork_Lower')
    g = Geo(); bolt(g, pa+Vector((0, 0, .004)), (0, 0, 1), .004, .003); g.make('Hugger bolt', M['blackbolt'], 'Fork_Lower', sharp=40)

# ---- headlight: round LED, ring, reflector and lens with depth; on a tower fixed to the frame
hc = Vector((0, -.612, .996)); hn = Vector((0, -1, -.06)).normalized()
V, F = revolve([(.001, -.070), (.045, -.070), (.070, -.052), (.084, -.025), (.089, .0), (.089, .028), (.001, .028)], 64, hc, hn, False, True); mesh('Headlight shell', V, F, M['satin'], sharp=30)
V, F = revolve([(.089, .026), (.093, .034), (.092, .040), (.083, .042), (.079, .036)], 64, hc, hn, True); mesh('Headlight ring', V, F, M['alu'], sharp=30)
V, F = revolve([(.001, .004), (.022, .004), (.030, .012), (.064, .020), (.078, .030), (.079, .033), (.001, .033)], 64, hc, hn, False, True); mesh('Headlight reflector', V, F, M['chrome'], sharp=30)
g = Geo()
V, F = revolve([(.001, .012), (.030, .012), (.030, .024), (.001, .028)], 40, hc+hn*.002, hn, False, True); g.add(V, F)
for i in range(3):
    V, F = box(hc+hn*.024+Vector((.04*cos(2*pi*i/3+pi/2), 0, .04*sin(2*pi*i/3+pi/2))), (.03, .006, .012)); g.add(V, F)
g.make('Headlight LEDs', M['glow'], sharp=40)
V, F = revolve([(.001, .038), (.079, .034), (.0805, .037), (.060, .044), (.001, .047)], 64, hc, hn, False, True); mesh('Headlight lens', V, F, M['lens'], sharp=30)
g = Geo()                                                                             # tower: one spine from the head tube, a plate behind the lamp
HS = S(.70)-BX*.030
for s in (-1, 1):                                                                     # side arms out round the fork's sweep to the front of the tank rails
    V, F = tube(smooth_path([hc+Vector((s*.050, .050, -.040)), hc+Vector((s*.11, .030, -.060)), P3(893, 312, s*.20), P3(899, 306, s*.236)], 6), .010, 12); g.add(V, F)
    V, F = tube(smooth_path([hc+Vector((s*.050, .050, .045)), hc+Vector((s*.13, .040, .010)), P3(880, 300, s*.250)], 6), .009, 12); g.add(V, F)
V, F = slab([(hc.y+.033, hc.z-.075), (hc.y+.044, hc.z-.075), (hc.y+.044, hc.z+.065), (hc.y+.033, hc.z+.065)], -.058, .058); g.add(V, F)
g.make('Headlight tower', M['steel'], sharp=40)
# screen: tall, clear, curved, on two side brackets, with four bolts
cl = [(924, 302), (925, 262), (921, 232), (912, 200), (899, 170), (885, 146), (871, 128)]
cl = smooth_path([Vector((0, *ph(*p))) for p in cl], 5); R2 = []
for i, c in enumerate(cl):
    v = i/(len(cl)-1); hw = .155-.065*v**2.0-.07*max(0, v-.82)/.18; row = []
    for u in np.linspace(-1, 1, 33): row.append(c+Vector((u*hw, .13*max(0, abs(u)-.3)**2/.49*(1-.9*v**1.5), -.01*u*u*(1-v))))
    R2.append(row)
V, F = grid(R2, False, False); o = mesh('Screen', V, F, M['screen'], sharp=0, mats=[M['screen'], M['screen_rim']]); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .004; m.material_offset_rim = 1
g, gb = Geo(), Geo()
for s in (-1, 1):
    pts = []
    for v in (.12, .50):
        i = int(v*(len(cl)-1)); c = cl[i]; hw = .155-.065*v**2.0; u = s*.80; p = c+Vector((u*hw, .13*max(0, abs(u)-.3)**2/.49*(1-.9*v**1.5)+.003, -.01*u*u*(1-v)))
        bolt(gb, p+Vector((0, -.007, 0)), (0, -1, .2), .0045, .003); pts.append(p)
    V, F = tube(smooth_path([pts[1], pts[0], pts[0]+Vector((-s*.03, .012, -.03)), Vector((s*.054, hc.y+.040, hc.z+.02))], 5), .0055, 8, prof=[(1.8, .7), (-1.8, .7), (-1.8, -.7), (1.8, -.7)]); g.add(V, F)
g.make('Screen bracket', M['steel'], sharp=40); gb.make('Screen bolts', M['blackbolt'], sharp=40)
# beak: the high mudguard under the headlight, with a ridge down the middle and a turned-down rear
btop = [(893, 322), (930, 320), (960, 326), (1000, 339), (1040, 350), (1047, 355)]; bbot = [(893, 352), (930, 347), (960, 350), (990, 358), (1040, 362), (1047, 357)]
bw = [(893, .052), (925, .088), (960, .092), (1000, .080), (1047, .040)]
R2 = []
for px in np.linspace(893, 1047, 40):
    y, zt = ph(px, it(btop, px)); _, zb = ph(px, it(bbot, px)); w = it(bw, px); row = []
    for a in np.linspace(-pi/2, pi/2, 23):
        ridge = .004*exp(-(a/.25)**2); row.append(Vector((w*sin(a), y, zb+(zt-zb)*abs(cos(a))**.30+ridge)))
    R2.append(row)
V, F = grid(R2, False, False); o = mesh('Beak', V, F, M['satin'], sharp=25); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .0035
g = Geo()
for s in (-1, 1):
    p = Vector((s*.04, ph(905, 0)[0], ph(0, 322)[1])); bolt(g, p+Vector((0, 0, .002)), (0, 0, 1), .0045, .003)
g.make('Beak bolts', M['blackbolt'], sharp=40)
V, F = tube([Vector((0, ph(897, 0)[0], ph(0, 330)[1])), hc+Vector((0, -.010, -.086))], .014, 10); mesh('Beak mount', V, F, M['steel'])
# dash: round TFT pod above the headlight (photo 04: px 830-867, py 157-210), facing the rider, on a bracket from the top clamp; it turns with the bars
dc = Vector((0, -.512, 1.158)); dn = Vector((0, .72, .69)).normalized()
V, F = revolve([(.001, -.040), (.030, -.040), (.046, -.034), (.055, -.020), (.059, -.004), (.059, .014), (.057, .019), (.001, .019)], 72, dc, dn, False, True); mesh('Dash', V, F, M['satin'], 'Steer', sharp=30)
_u = Vector((0, -dn.z, dn.y)); _w = dn.cross(_u); R2 = []                                # sun hood over the top two thirds of the dash, deepest at the top
for a in np.linspace(-.35*pi, 1.35*pi, 60):
    dep = .010+.024*max(0, sin(a))**.7; rd = _u*sin(a)+_w*cos(a)
    R2.append([dc+rd*r+dn*h for r, h in ((.048, .019), (.0585, .019), (.0585, .019+dep), (.0555, .019+dep+.004), (.0525, .019+dep), (.050, .021))])
V, F = grid(R2, True, False, True); mesh('Dash visor', V, F, M['satin'], 'Steer', sharp=30)
V, F = revolve([(.001, .0185), (.051, .0185), (.051, .0195), (.001, .0195)], 72, dc, dn, False, True); mesh('Dash glass', V, F, M['lens'], 'Steer', sharp=30)
V, F = revolve([(.0505, .0180), (.0535, .0180), (.0535, .0215), (.0505, .0215)], 72, dc, dn, True); mesh('Dash bezel', V, F, M['raw'], 'Steer', sharp=30)
g = Geo()
for k in range(4): a = 2*pi*k/4+pi/4; u = dn.orthogonal().normalized(); w = dn.cross(u); bolt(g, dc-dn*.040+(u*cos(a)+w*sin(a))*.020, -dn, .0035, .003)
g.make('Dash screws', M['blackbolt'], 'Steer', sharp=40)
V, F = tube(smooth_path([dc-dn*.036, dc-dn*.06+Vector((0, .03, -.03)), BC+Vector((0, -.02, -.01))], 4), .009, 10); mesh('Dash bracket', V, F, M['steel'], 'Steer')
# the round TFT behind the dash glass: a dim picture (a speed arc with ticks, a small panel), generated here, not copied
def tft_image(S_=384):
    yy, xx = np.mgrid[0:S_, 0:S_]; u = (xx+.5)/S_*2-1; v = (yy+.5)/S_*2-1; r = np.hypot(u, v); a = np.degrees(np.arctan2(u, v))     # a: 0 at the top
    img = np.zeros((S_, S_, 4), 'f4'); img[..., 3] = 1; base = np.full((S_, S_), .015, 'f4')
    arc = (np.abs(r-.80) < .035) & (np.abs(a) < 125); base[arc] = .55
    lit = arc & (a < -40); base[lit] = .90                                                   # the part of the arc that is lit
    for k in range(-120, 121, 20):
        t = (np.abs(a-k) < 1.6) & (r > .66) & (r < .74); base[t] = .45
    pan = (np.abs(u) < .30) & (v > -.32) & (v < .02); base[pan] = .30                     # the speed panel
    for i, x0 in enumerate((-.22, -.04, .14)): base[(u > x0) & (u < x0+.12) & (v > -.26) & (v < -.04)] = .85
    base[(np.abs(u) < .42) & (v > .26) & (v < .30)] = .25                                    # a thin line under it
    img[..., 0] = base*.80; img[..., 1] = base*.92; img[..., 2] = base
    im = bpy.data.images.new('Dash display', S_, S_, alpha=False); im.pixels.foreach_set(img[::-1].ravel()); im.pack(); return im
k_ = N('Dash display'); tx = k_.n('TexImage', interpolation='Linear'); tx.image = tft_image(); k_.l(k_.n('UVMap').outputs['UV'], tx.inputs['Vector'])
k_.set(**{'Base Color': (.01, .01, .012, 1), 'Roughness': .3, 'Emission Strength': .9}); k_.l(tx.outputs['Color'], k_.B['Emission Color']); M['tft'] = k_.m
up_ = (Vector((0, 0, 1))-dn*dn.z).normalized(); rt_ = dn.cross(up_); V, F, UV = [], [], []
nr, ns, R_ = 10, 72, .0465
V.append(dc+dn*.0197); UV.append((.5, .5))
for i in range(1, nr+1):
    for j in range(ns):
        a = 2*pi*j/ns; r = R_*i/nr; V.append(dc+dn*.0197+(up_*cos(a)+rt_*sin(a))*r); UV.append((.5+.5*(i/nr)*sin(a), .5+.5*(i/nr)*cos(a)))
for j in range(ns): F.append((0, 1+j, 1+(j+1) % ns))
for i in range(nr-1):
    for j in range(ns): a0 = 1+i*ns+j; a1 = 1+i*ns+(j+1) % ns; F.append((a0, a0+ns, a1+ns, a1))
vuv = np.array(UV, 'f4'); mesh('Dash display', V, F, M['tft'], 'Steer', smooth=False, uv=vuv)
