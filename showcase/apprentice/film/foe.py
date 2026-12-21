# The masked master: Sentinel.glb turned into a fighter. Runs inside upgrade.py.
def paint(n, c, e=0):
    for m in bpy.data.materials:
        if m.name.startswith(n):
            B = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED').inputs; B['Base Color'].default_value = (*c, 1)
paint('Skin', (.012, .012, .014))                                              # the head is fully wrapped, no bare skin
paint('Hammered basalt', (.16, .16, .18))
bone, ochre, steel, coat = tint('Wrap cloth bone', (.36, .30, .22), .9), tint('Sash cloth', (.30, .135, .020), .8), tint('Pauldron metal', (.075, .078, .088), .4, 1), tint('Coat cloth', (.014, .016, .022), .9)
gold = next(m for m in bpy.data.materials if m.name.startswith('Burnished sun')); eye = tint('Eye glow', (1, .42, .06)); B = next(x for x in eye.node_tree.nodes if x.type == 'BSDF_PRINCIPLED').inputs; B['Emission Color'].default_value = (1, .36, .04, 1); B['Emission Strength'].default_value = 9
def tilt(o, x, y): o.rotation_euler = (radians(x), radians(y), 0)
q = random.Random(4)
for i, p in enumerate(('Arm_L', 'Arm_R')):
    for k in range(13): tilt(ring('Wrap', p, -1.99+k*.060, -1.90+k*.060, .046+.010*(k % 3), bone, 20+i*19+k, .35), q.uniform(-1.4, 1.4), q.uniform(-1.8, 1.8))
    for k, (a, b, g) in enumerate(((-.16, .12, .13), (-.40, -.13, .10))): ring('Lame', p, a, b, g, steel, 40+k, .2); ring('Lame edge', p, a-.015, a+.025, g+.022, gold, 44+k, .9)
for i, p in enumerate(('Leg_L', 'Leg_R')):
    for k in range(9): tilt(ring('Wrap', p, -1.66+k*.060, -1.57+k*.060, .034+.010*(k % 3), bone, 60+i*19+k, .35), q.uniform(-1.4, 1.4), q.uniform(-1.8, 1.8))
for k in range(3): ring('Sash', 'Torso', -1.0+k*.13, -.86+k*.13, .075+.014*(k % 2), ochre, 80+k, .8)
def sheet(name, par, f, nu, nv, mat, th=.035):
    v = [f(i/nu, j/nv) for j in range(nv+1) for i in range(nu+1)]; w = nu+1; F_ = [(j*w+i, j*w+i+1, (j+1)*w+i+1, (j+1)*w+i) for j in range(nv) for i in range(nu)]
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], F_); me.materials.append(mat); me.polygons.foreach_set('use_smooth', [True]*len(F_)); o = bpy.data.objects.new(name, me); COL.objects.link(o); o.parent = J[par]; o['dress'] = 1
    m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = th; m.offset = 0; return o
for sd in (-1, 1):                                                             # two long coat tails behind, one short panel at each hip
    sheet('Coat tail', 'Torso', lambda u, v, sd=sd: (sd*(.03+u*1.02+.10*v*u), .56+.10*v+.05*sin(u*13+sd)*v*(1-.3*v), -.86-1.75*v-.07*sin(u*9)*v-.05*(abs(sin(u*31)) > .7)*(v > .97)), 26, 44, coat)
    sheet('Coat tail', 'Torso', lambda u, v, sd=sd: (sd*(1.08+.16*v+.03*sin(u*11)*v), .54-1.02*u, -.86-(.85+.35*(1-u))*v), 20, 24, coat)
    sheet('Sash tail', 'Torso', lambda u, v, sd=sd: (.62+sd*.13+(u-.5)*.22+sd*.07*v, -.64-.05*v-.02*sin(v*9+sd), -.80-(1.15+.18*sd)*v), 6, 26, ochre, .03)
bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=.15); m = bpy.data.meshes.new('Knot'); bm.to_mesh(m); bm.free(); m.materials.append(ochre); m.polygons.foreach_set('use_smooth', [True]*len(m.polygons)); o = bpy.data.objects.new('Knot', m); COL.objects.link(o); o.parent = J['Torso']; o.scale = (1.15, .65, .9); o.location = (.62, -.66, -.80); o['dress'] = 1
for sd in (-1, 1):                                                             # narrow burning eyes under the brow bar
    v = [(sd*.13, -.800, .505), (sd*.47, -.705, .575), (sd*.46, -.700, .630), (sd*.14, -.805, .560)]; v += [(x, y+.05, z) for x, y, z in v]; f = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
    me = bpy.data.meshes.new('Eye'); me.from_pydata(v, [], f if sd > 0 else [t[::-1] for t in f]); me.materials.append(eye); o = bpy.data.objects.new('Eye', me); COL.objects.link(o); o.parent = J['Head']; o['dress'] = 1
