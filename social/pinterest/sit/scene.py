"""Low angle sit: Veil on black stone, camera on the floor, one sole in the lens. blender -b --factory-startup --python scene.py -- OUT SCALE SAMPLES
Env CROP=x0,y0,x1,y1 renders one window. Veil.glb keeps its shape; only knees and elbows bend, as in the fight reels."""
import sys, os
from pathlib import Path
SH = Path(__file__).resolve().parent; _o = sys.argv[sys.argv.index('--')+1:]; sys.argv = sys.argv[:sys.argv.index('--')+1]+_o[:3]+['38', 'C', 'full']; __file__ = str(SH.parent/'fashion/scene.py')
_s = Path(__file__).read_text(encoding='utf8').split('\nCAM = dict')[0]
_i, _j = _s.index('    E = [((.40, -.63'), _s.index('    neck(J); pouch(J)'); _s = _s[:_i]+_s[_j:]                 # nothing may hang where the lap is
for a, b in (('neck(J); pouch(J)', 'neck(J)'), ('    belt(J, -1.12, .16, 9)\n', ''), ('belt(J, -.84, -.05, .05)', 'belt(J, -.84, -.05, 9)'), ('(.80, 1.50, .046)', '(.80, 1.12, .046)'), ('RIP = [(-.10, -1.00, .25, .105), (.14, -1.30, .15, .070)] if s < 0 else [(.08, -1.40, .23, .095)]', 'RIP = []')): assert a in _s, a; _s = _s.replace(a, b)
exec(compile(_s, 'fashion', 'exec')); S.render.film_transparent = False
for a in 'LR': cloth(f'../../sit/tex/white_{a}', .80, 420, 380, 0); M['pdenim_'+a] = M[f'p../../sit/tex/white_{a}']
cloth('../../sit/tex/moon_L', .82, 420, 230, 0); M['psleeve_L'] = M['p../../sit/tex/moon_L']; UP = Vector((0, 0, 1))
simple('solew', (.60, .60, .59), .46, 0, .25, 60); simple('soleb', (.050, .050, .052), .40, 0, .35, 70); simple('slab', (.020, .020, .022), .30, 0, .9, 7); simple('stage', (.012, .012, .013), .10, 0, .05, 3)
k = N('soleb'); k.co = k.n('NewGeometry').outputs['Position']; B = k.b.inputs; f, m_ = k.noise(38, 7, rough=.75), k.noise(3.5, 8, rough=.7); c = k.mix(k.ramp(m_, .35, .65), (.032, .032, .034), (.066, .066, .068)); wr = k.math('MULTIPLY', k.edge(.020), k.ramp(k.noise(14, 6, rough=.7), .36, .58)); c = k.mix(k.math('MULTIPLY', wr, .7), c, (.26, .26, .255)); c = k.mix(k.math('MULTIPLY', k.ramp(f, .60, .74), .35), c, (.20, .20, .195)); k.l(c, B['Base Color'])
mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (4, 60, 30); mp.inputs['Rotation'].default_value = (.4, .3, .5); k.l(k.co, mp.inputs[0]); sc_ = k.noise(1, 5, mp.outputs[0], .7); k.l(k.math('ADD', .34, k.math('MULTIPLY', m_, .30)), B['Roughness']); k.l(k.bump(sc_, .22, .010, k.bump(f, .35, .012)), B['Normal']); M['soleb'] = k.m      # scuffed rubber, dust in the grain
k = N('backdrop'); k.co = k.n('NewGeometry').outputs['Position']; g = k.noise(.5, 8, rough=.65); k.l(k.mix(g, (.05, .05, .052), (.12, .12, .122)), k.b.inputs['Base Color']); k.b.inputs['Roughness'].default_value = .9; M['backdrop'] = k.m

def flexmap(p, z0, L, ang, c, sg):
    """roll the limb round an axis just outside the inside of the joint. sg 1: shin goes back, -1: forearm comes forward"""
    s = -p.z-z0
    if s <= 0: return p
    th = min(s/L, 1)*ang; e = max(s-L, 0); d = c-sg*p.y; return Vector((p.x, sg*(c-d*cos(th)+e*sin(th)), -z0-d*sin(th)-e*cos(th)))
def under(o, J):
    while o: 
        if o == J: return True
        o = o.parent
def flex(J, z0, L, deg, c, sg, only=None):
    bpy.context.view_layer.update(); Ji = J.matrix_world.inverted(); f = lambda p: flexmap(p, z0, L, radians(deg), c, sg)
    for o in list(bpy.data.objects):
        if o.type not in ('MESH', 'CURVE') or not (under(o, J) if only is None else o in only): continue
        A_ = Ji @ o.matrix_world; B_ = A_.inverted()
        if o.data.users > 1: o.data = o.data.copy()
        if o.type == 'MESH':
            for v in o.data.vertices: v.co = B_ @ f(A_ @ v.co)
            o.data.update()
        else:
            for s in o.data.splines:
                for q in s.points: q.co = (*(B_ @ f(A_ @ q.co.xyz)), 1)
def aim(down, fwd):
    """rotation that sends the limb (-z) along down and its front (-y) towards fwd"""
    z = -Vector(down).normalized(); y = -Vector(fwd); y = (y-z*y.dot(z)).normalized(); return Matrix((y.cross(z), y, z)).transposed().to_quaternion()
def boot(Lg, big):
    """thick two-part sole: grooved white midsole, black tread with lugs, the crescent and his name"""
    ax = (.56, .60); z0, z1 = -1.86, -2.36
    prof = [(-.10, z0), (.02, z0), (.045, z0-.03), (.048, z0-.10)]
    for i in range(4): q = z0-.12-.045*i; prof += [(.040, q), (.052, q-.012), (.052, q-.030), (.040, q-.040)]
    prof += [(.062, z1+.14), (.066, z1+.11)]; shell('Midsole', prof, 'solew', Lg, ax, n=480); shell('Rand', [(.066, z1+.11), (.075, z1+.10), (.075, z1+.045), (.060, z1+.03), (-.02, z1+.03)], 'soleb', Lg, ax, n=480)
    H = [Vector((*rr(i/96, ax[0]+.05, ax[1]+.05, 9.), z1+.032)) for i in range(96)]; mesh('Bed', H, [tuple(range(96))], 'soleb', Lg, False); stitch(Lg, ringpath(z0-.055, ax[0]+.050, ax[1]+.050), .040, .0060, 'blackthread')
    v, f = [], []
    def lug(P, h=.075):
        n = len(P); c = sum((Vector(p) for p in P), Vector((0, 0)))/n; k_ = len(v)
        for w, z in ((1, z1+.034), (.97, z1+.034-h*.8), (.88, z1+.034-h)): v.extend(Vector((c.x+(p[0]-c.x)*w, c.y+(p[1]-c.y)*w, z)) for p in P)
        f.extend((k_+j*n+i, k_+j*n+(i+1) % n, k_+(j+1)*n+(i+1) % n, k_+(j+1)*n+i) for j in range(2) for i in range(n)); f.append(tuple(k_+2*n+i for i in range(n)))
    X, Y_ = ax
    for r in range(9):                                                        # chevrons, with a clear oval for the crescent and the name
        y = -Y_+.03+r*(2*Y_-.06)/9; h = .088
        for s in (-1, 1):
            for x0, x1 in ((.03, .19), (.215, .375), (.40, .555)):
                m = (x0+x1)/2; yc = y+h/2
                if (m/.40)**2+((yc+.02)/.40)**2 < 1: continue
                yy = lambda x: y+.055*(1-x/.56); P = [(s*x0, yy(x0)), (s*x1, yy(x1)), (s*x1, yy(x1)+h), (s*x0, yy(x0)+h)]; P = [(a, max(-Y_-.03, min(Y_+.03, b))) for a, b in P]; lug(P if s < 0 else P[::-1])
    mesh('Lugs', v, f, 'soleb', Lg, False); T_ = np.linspace(0, 2*pi, 97); E = lambda a, b: [Vector((a*cos(t), -.02+b*sin(t), z1-.012)) for t in T_]; yarn('Oval', [E(.375, .375), E(.335, .335)], .011, 'solew', Lg)
    v = []; n = 60                                                             # raised crescent
    for zz, w in ((z1+.03, 1.), (z1-.020, .96), (z1-.032, .86)):
        for i in range(n+1): t = radians(-130+260*i/n); a = R_ = .170; ww = .072*sin(pi*i/n)**.7*w+.002; v += [Vector((.03-(a+ww*.5)*cos(t), -.150+(a+ww*.5)*sin(t), zz)), Vector((.03-(a-ww)*cos(t), -.150+(a-ww)*sin(t), zz))]
    m_ = 2*(n+1); f = [(2*m_+2*i, 2*m_+2*i+1, 2*m_+2*i+3, 2*m_+2*i+2) for i in range(n)]
    for j in range(2): f += [(j*m_+2*i+a, j*m_+2*i+2+a, (j+1)*m_+2*i+2+a, (j+1)*m_+2*i+a) for i in range(n) for a in (0, 1)]
    mesh('Moon', v, f, 'solew', Lg, False)
    for t, sz, x, y in (('VEIL', .20, .0, .195),):
        d = bpy.data.curves.new('T', 'FONT'); d.body = t; d.font = bpy.data.fonts.load('C:/Windows/Fonts/impact.ttf'); d.size = sz; d.align_x = d.align_y = 'CENTER'; d.extrude = .010; d.bevel_depth = .002; d.space_character = 1.15; o = bpy.data.objects.new('T', d); COL.objects.link(o); d.materials.append(M['solew']); o.parent = Lg; o.rotation_euler = Matrix(((1, 0, 0), (0, -1, 0), (0, 0, -1))).to_euler(); o.location = (x, y, z1-.005); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); q = bpy.data.objects.new('Name', me); COL.objects.link(q); q.parent = Lg; q.matrix_basis = o.matrix_basis.copy(); q.pass_index = 1; bpy.data.objects.remove(o)
def block(lo, hi, bev=.045, seed=0):
    lo, hi = Vector(lo), Vector(hi); c, s = (lo+hi)/2, (hi-lo); o = mesh('Block', [(x*s.x/2, y*s.y/2, z*s.z/2) for z in (-1, 1) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], 'slab', None, False, 2); o.location = c; o.rotation_euler = (0, 0, radians(random.Random(seed).uniform(-3, 3))); m = o.modifiers.new('b', 'BEVEL'); m.width = bev; m.segments = 4; return o

YAW = 172
POSE = dict(torso=Euler((radians(14), radians(0), radians(4))), head=Euler((radians(-6), radians(-7), radians(-4))),
    leg_L=((-.13, -1, .24), (-.1, -.2, 1)), knee_L=62, leg_R=((.13, -1, -.16), (.05, -.1, 1)), knee_R=74,
    arm_L=((-.20, -.60, -.62), (.40, -.40, 1)), elbow_L=114, arm_R=((.42, -.34, -.64), (.0, -.9, -.42)), elbow_R=42)
KN, EL = (.62, .52, .74), (.36, .68, .62)                                      # where the limb starts to roll, how much of it rolls, axis distance
def sit():
    global thread
    D = POSE; Q = Matrix.Rotation(radians(YAW), 3, 'Z') @ D['torso'].to_matrix() @ aim(*D['arm_R']).to_matrix() @ Matrix.Rotation(radians(-D['elbow_R']), 3, 'X'); Qi = Q.inverted(); base = thread
    thread = lambda arm, wl, down, W, macro: base(arm, Qi @ Vector((-1, .25, 0)).normalized(), Qi @ Vector((0, 0, -1)), W, macro)      # the red thread hangs from the bent arm
    cfg = dict(SHOTS[38], n=38, s=0, T=17.6); V = Veil(cfg); J = V.J; wear(V, 'C'); V.update(cfg)
    for a in ('Leg_L', 'Leg_R'):
        boot(J[a], a == 'Leg_L')
        for o in bpy.data.objects:
            if o.parent == J[a] and o.name.startswith('Stitches') and o.data.materials[0] == M['waxed']: o.data.materials[0] = M['blackthread']
    for z_, tl in ((-1.27, .10), (-1.47, -.10)): links([(*rr(u, .605, .615, 9.), z_+tl*rr(u, 1, 1, 9.)[0]) for u in np.linspace(0, 1, 260)], .052, J['Arm_L'])      # his wrist chain, carried round the back
    yarn('Cord back', [[Vector((x, y, z_)) for x, y in ((-.582, .50), (-.582, .575), (-.565, .597), (.565, .597), (.582, .575), (.582, .50))] for z_ in (-1.13, -1.48)], .017, 'forged', J['Arm_L'])
    J['Torso'].rotation_quaternion = D['torso'].to_quaternion(); J['Head'].rotation_quaternion = D['head'].to_quaternion()
    for a in ('Leg_L', 'Leg_R', 'Arm_L', 'Arm_R'): q = aim(*D[a.lower()[:3]+a[3:]]) if False else aim(*D[{'Leg_L': 'leg_L', 'Leg_R': 'leg_R', 'Arm_L': 'arm_L', 'Arm_R': 'arm_R'}[a]]); J[a].rotation_quaternion = q
    V.flutter(cfg); flex(J['Leg_L'], KN[0], KN[1], D['knee_L'], KN[2], 1); flex(J['Leg_R'], KN[0], KN[1], D['knee_R'], KN[2], 1); flex(J['Arm_L'], EL[0], EL[1], D['elbow_L'], EL[2], -1); flex(J['Arm_R'], EL[0], EL[1], D['elbow_R'], EL[2], -1)
    flex(J['Torso'], .22, .42, 84, 1.02, -1, only=[c[0] for c in V.cloth])      # the scarf end turns forward over the thigh
    bpy.context.view_layer.update(); lo = min((o.matrix_world @ v.co).z for o in bpy.data.objects if o.type == 'MESH' and o.parent == J['Leg_R'] and o.name.startswith('Lugs') for v in o.data.vertices); V.rig.location.z -= lo; bpy.context.view_layer.update()
    for n in ('Leg_L', 'Arm_L', 'Arm_R', 'Head'): print('AT', n, [round(x, 2) for x in J[n].matrix_world.translation])
    groom(V, 'C'); return V
def set_(V):
    z = V.J['Leg_L'].matrix_world.translation.z-.56; print('SEAT', round(z, 2)); mesh('Stage', [(-60, -60, 0), (60, -60, 0), (60, 60, 0), (-60, 60, 0)], [(0, 1, 2, 3)], 'stage', None, False, 2); mesh('Back', [(-60, -9, -1), (60, -9, -1), (60, -9, 60), (-60, -9, 60)], [(0, 1, 2, 3)], 'backdrop', None, False, 2)
    block((-1.7, -2.6, 0), (1.75, .42, z), seed=1); block((-4.3, -2.9, 0), (-1.76, .55, z+1.0), seed=4); block((1.82, -3.1, 0), (3.9, -.1, z-.45), seed=6); block((-3.6, -4.6, 0), (2.4, -2.9, z+2.4), seed=9); block((-6.2, -3.6, 0), (-4.4, -.4, z-.2), seed=3); block((-4.9, .75, 0), (-3.1, 2.1, .62), seed=8)
    q = np.linspace(0, 1, 420)
    P = [(-4.1+3.9*t, .62+.10*sin(t*9), z+1.0+.13-1.7*sin(pi*t)**.8*0-(2.0*t**1.2 if t > .0 else 0)) for t in q]
    links([(4.6-9.4*t, 1.15+.28*sin(t*13)+.10*sin(t*31), .085) for t in q], .115, None, 'Floor')
def lights(V):
    w = S.world.node_tree.nodes['Background']
    for l in list(w.inputs[0].links): S.world.node_tree.links.remove(l)
    w.inputs[0].default_value = (.5, .53, .58, 1); w.inputs[1].default_value = .02; H = V.J['Head'].matrix_world.translation; T = Vector((0, .5, 3.0))
    lamp('Key', 'AREA', (5.2, 7.5, 8.5), (1, 1, 1), 1150, 1.6, T); lamp('Fill', 'AREA', (-5.5, 8, 3.2), (.94, .97, 1), 300, 4, T); lamp('Sole', 'AREA', (4.4, 6.6, .5), (1, 1, 1), 230, 1.0, (1.2, 2.6, 1.4))
    for x, e in ((-6, 1000), (6.2, 800)): lamp('Rim', 'AREA', (x, -5.5, 7.0), (.96, .98, 1), e, 1.3, H, sy=4)
    d = bpy.data.lights.new('Moon', 'SPOT'); d.energy = 15000; d.spot_size = radians(32); d.spot_blend = .10; d.shadow_soft_size = .12; o = bpy.data.objects.new('Moon', d); COL.objects.link(o); o.location = (-.4, 1.5, 15.5); o.rotation_euler = (Vector((-.15, -9, 10.2))-o.location).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False
pos, to, fov = (.40, 7.8, .55), (-.12, 0, 2.86), 57.5; d = Vector(to)-Vector(pos); f0 = d.normalized(); pitch = np.degrees(np.arcsin(f0.z)); yaw = np.degrees(np.arctan2(-f0.x, -f0.y))
SHOTS[38] = dict(name='sit', cam=dict(pos=pos, pitch=pitch, yaw=yaw, roll=2.5, fov=fov), yaw=YAW, z=0, wind=.04, core=0, pose=dict(L=(0, 0), R=(0, 0), legs=(0, 0), head=0, lean=0, twist=(0, 0, 0)), res=(1440, 2160), T=17.6, moon=(24, 28, 5), power=(), rise=0, focus=6.3, fstop=1.0)
for c in (bpy.data.objects, bpy.data.lights, bpy.data.cameras, bpy.data.curves):
    for x in list(c): c.remove(x)
V = sit(); cam = Camera(); cam.update(SHOTS[38]); set_(V); lights(V); bpy.context.view_layer.update()
S.render.filepath = f'{OUT}/sit.exr'; bpy.ops.render.render(write_still=True); print('DONE sit', flush=True)
