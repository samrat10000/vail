# ---- rear caliper; brake lines, clutch and throttle cables, wiring, ABS sensors.
# Every line starts and ends on a fitting. A line that crosses a moving joint follows both sides with a hook, so it bends instead of breaking.
cr = AR+Vector((-.080, -.045, .108))         # on top of the disc, ahead of the axle and under the silencer: photo 04 shows nothing below the axle
g = Geo()
for x0, x1 in ((-.064, -.0755), (-.0845, -.1036)):        # two halves either side of the disc (disc x -.0775 to -.0825)
    V, F = flat([(-.038, -.020), (.038, -.020), (.040, .016), (-.040, .016)], [], x0, x1, lambda u, v, w: cr+Vector((w-cr.x, 0, 0))+Vector((0, cos(radians(157))*u, -sin(radians(157))*u))+Vector((0, sin(radians(157))*v, cos(radians(157))*v))); g.add(V, F)
V, F = box(cr+Vector((0, -.012, .030)), (.036, .070, .012), Matrix.Rotation(radians(-157), 3, 'X')); g.add(V, F)
o = g.make('Rear caliper', M['alu'], 'Swingarm', sharp=35); bevel(o, .004, 2)
V, F = slab([(AR.y+.03, AR.z-.01), (AR.y-.02, AR.z-.02), (cr.y-.03, cr.z-.005), (cr.y+.025, cr.z+.01)], -.1035, -.1105); o = mesh('Rear caliper bracket', V, F, M['alu'], 'Swingarm', sharp=35); bevel(o, .003, 2)
g = Geo()
for p in (cr+Vector((-.0175, -.02, -.006)), cr+Vector((-.0175, .022, .004))): bolt(g, Vector((-.1105, p.y, p.z)), (-1, 0, 0), .005, .003)
g.make('Rear caliper bolts', M['blackbolt'], 'Swingarm', sharp=40)
V, F = tube([Vector((-.110, AR.y-.020, AR.z+.004)), PIV.lerp(AR, .80)+Vector((-ARMX(.8)+.012, 0, -.02))], .006, 8); mesh('Caliper torque arm', V, F, M['steel'], 'Swingarm')

def ramp(u, a, b): return float(np.clip((u-a)/(b-a), 0, 1)) if b != a else float(u >= a)
def line(name, pts, r, mat, parent='Bike', hk=None, ends=('Bike', 'Bike'), clips=(), n=10, smooth=8):
    """hk = (node, u0, u1, rising): weight ramps 0->1 between u0 and u1 along the line (or 1->0 if not rising)"""
    P = smooth_path(pts, smooth); V, F = tube(P, r, n); o = mesh(name, V, F, mat, parent, sharp=0)
    if hk:
        nd, u0, u1, up = hk; W = [ramp(i/(len(P)-1), u0, u1) for i in range(len(P))]
        hook(o, nd, W if up else [1-w for w in W], n)
    for k, (a, b) in enumerate(((P[0], P[1]), (P[-1], P[-2]))):
        if ends[k] is None: continue
        d = (a-b).normalized(); g = Geo(); V, F = tube([a-d*.014, a+d*.002], r*1.6, 12); g.add(V, F); g.make(name+' fitting', M['raw'], ends[k], sharp=40)
    for t, nd in clips:
        i = int(t*(len(P)-1)); d = (P[min(i+1, len(P)-1)]-P[max(i-1, 0)]).normalized(); g = Geo(); torus(g, P[i], d, r+.0016, .0018, 16, 6); g.make(name+' clip', M['grain'], nd, sharp=40)
    return o
def FR(z, x=0., d=None):
    if d is None: d = .095
    """a point in front of the steering axis at height z: the bundle of bar cables runs down here, inside the fork's sweep"""
    t = (z-AF.z+sin(RAKE)*OFF-sin(RAKE)*d)/cos(RAKE); return S(t)-BX*d+Vector((x, 0, 0))

# front brake: right lever to the junction on the bottom clamp (all on the bars), then down the back of the left leg to the caliper
mo = Vector((-.237, -.336, 1.157)); J = S(.60)-BX*.082
line('Brake hose upper', [mo, Vector((-.19, -.40, 1.12)), FR(1.06, -.012), FR(.95, -.006), J+Vector((-.012, 0, .025)), J+Vector((-.012, 0, .0))], .0042, M['hose'], 'Steer', None, ('Steer', 'Steer'), ((.5, 'Steer'),))
V, F = box(J, (.040, .020, .020)); o = mesh('Brake junction', V, F, M['alu'], 'Steer', sharp=35); bevel(o, .004, 1)
ct_ = cal+o_dir*.028+tang*.030+Vector((.010, 0, 0))
hp_ = [J+Vector((.02, 0, 0)), J+Vector((.075, .008, -.035)), L(.50, FX+.012)+BX*.050, L(.40, FX+.012)+BX*.050, L(.30, FX+.012)+BX*.050, L(.16, FX+.010)+BX*.050, ct_+Vector((0, .01, .035)), ct_]
line('Brake hose leg', hp_, .0042, M['hose'], 'Steer', ('Fork_Lower', .40, .56, True), ('Steer', 'Fork_Lower'), ((.30, 'Steer'), (.70, 'Fork_Lower')))
V, F = tube([L(.475, FX+.012)+BX*.050, L(.475, FX)+BX*.024], .0035, 8); mesh('Hose guide', V, F, M['grain'], 'Steer')
V, F = tube([L(.20, FX+.012)+BX*.050, L(.20, FX)+BX*.018], .0035, 8); mesh('Hose guide', V, F, M['grain'], 'Fork_Lower')
# front ABS sensor on the right foot, its wire up the back of the right leg to a plug on the bottom clamp
sc = AF+Vector((-.0715, .045, .050)); V, F = tube([sc, sc+Vector((-.030, 0, 0))], .0068, 14); mesh('ABS sensor F', V, F, M['satin'], 'Fork_Lower', sharp=40)
V, F = tube([sc+Vector((-.030, 0, 0)), L(.02, -FX)+BX*.022], .0045, 8); mesh('ABS sensor F mount', V, F, M['alu'], 'Fork_Lower')
PL = S(.60)+BX*.030+Vector((-.05, 0, -.020)); V, F = box(PL, (.02, .016, .014)); mesh('ABS plug', V, F, M['satin'], 'Steer', sharp=35)
line('ABS wire F', [sc+Vector((-.030, 0, 0)), sc+Vector((-.038, .01, .03)), L(.12, -FX-.010)+BX*.048, L(.30, -FX-.010)+BX*.048, L(.46, -FX-.010)+BX*.048, PL+Vector((-.02, .0, -.04)), PL], .0022, M['cable'], 'Fork_Lower', ('Steer', .45, .62, True), ('Fork_Lower', 'Steer'), ((.4, 'Fork_Lower'),))
V, F = tube([L(.22, -FX-.010)+BX*.048, L(.22, -FX)+BX*.018], .0032, 8); mesh('ABS wire guide', V, F, M['grain'], 'Fork_Lower')
# clutch cable: left lever, down the front of the head inside the bundle, under the head, back over the radiator to the clutch arm on the right
CA = P3(603, 462, -.128)
line('Clutch cable', [Vector((.262, -.336, 1.135)), Vector((.19, -.40, 1.12)), FR(1.07, .035), FR(.95, .030), FR(.86, .020), Vector((.02, -.50, .80)), Vector((-.01, -.40, .79)), Vector((-.08, -.30, .785)), Vector((-.125, -.23, .74)), Vector((-.145, -.12, .66)), CA+Vector((0, -.04, .02)), CA], .0036, M['cable'], 'Bike', ('Steer', .30, .52, False), ('Steer', 'Bike'), ((.78, 'Bike'),))
V, F = box(CA+Vector((-.004, .012, -.01)), (.012, .035, .018)); o = mesh('Clutch arm', V, F, M['satin'], sharp=35); bevel(o, .003, 1)
# throttle cables: two, from the throttle housing to the pulley on the throttle body
for k, dz in enumerate((-.006, .006)):
    tp = TB+Vector((-.044, .035, .01+dz*1.5))
    line('Throttle cable', [Vector((-.288, -.262, 1.150+dz)), Vector((-.20, -.40, 1.125+dz)), FR(1.07, -.035+dz), FR(.95, -.035+dz), FR(.86, -.030+dz), Vector((-.03, -.50, .80+dz)), Vector((-.05, -.40, .795+dz)), Vector((-.07, -.30, .80+dz)), Vector((-.075, -.15, .78)), tp+Vector((-.02, -.03, .02)), tp], .0032, M['cable'], 'Bike', ('Steer', .28, .50, False), ('Steer', 'Bike'))
# wiring: each switch block into the bundle, then one loom over the radiator and under the tank to the air box
for s in (-1, 1):
    line('Switch wiring', [Vector((s*.248, -.268, 1.128)), Vector((s*.16, -.40, 1.11)), FR(1.04, s*.048), FR(.92, s*.044), FR(.85, s*.036), Vector((s*.03, -.50, .812)), Vector((s*.012, -.45, .80))], .0045, M['cable'], 'Bike', ('Steer', .35, .62, False), ('Steer', None))
line('Wiring loom', [Vector((0, -.46, .80)), Vector((0, -.38, .79)), Vector((0, -.30, .768)), Vector((0, -.22, .752)), Vector((0, -.10, .750)), Vector((0, .02, .748)), Vector((0, .04, .748))], .009, M['cable'], 'Bike', None, (None, 'Bike'), ((.25, 'Bike'), (.6, 'Bike')))
line('Headlight lead', [hc+Vector((.008, .052, -.07)), Vector((.008, -.575, .88)), Vector((.008, -.555, .82)), Vector((.006, -.47, .80))], .004, M['cable'], 'Bike', None, ('Bike', None))
# rear brake: reservoir to master cylinder, then a line that runs over the pivot and along the right arm to the caliper
line('Rear reservoir hose', [rr_+Vector((0, 0, -.002)), rr_+Vector((0, -.02, -.05)), rm+Vector((0, .005, .02)), rm+Vector((0, 0, .012))], .0045, M['hose'], 'Bike')
rb = [rm+Vector((-.008, -.012, -.05)), Vector((-.135, .262, .470)), Vector((-.130, PIV.y+.035, PIV.z+.02)), PIV.lerp(AR, .30)+Vector((-ARMX(.3), 0, .045)), PIV.lerp(AR, .70)+Vector((-ARMX(.7), 0, .040)), AR+Vector((-ARMX(.96)+.020, -.06, .03)), cr+Vector((-.012, -.02, .022))]
line('Rear brake line', rb, .0042, M['hose'], 'Bike', ('Swingarm', .18, .32, True), ('Bike', 'Swingarm'), ((.5, 'Swingarm'), (.75, 'Swingarm')))
sr_ = AR+Vector((-.100, -.060, .030)); V, F = tube([sr_, sr_+Vector((-.012, 0, 0))], .0062, 12); mesh('ABS sensor R', V, F, M['satin'], 'Swingarm', sharp=40)
V, F = tube([sr_+Vector((-.012, 0, 0)), AR+Vector((-.112, -.045, .03))], .004, 8); mesh('ABS sensor R mount', V, F, M['alu'], 'Swingarm')
