# Veil leaning back on his car: replaces the pose block of drop1.py. Faces -Y, both soles flat on z = 0
rq = lambda x=0, y=0, z=0: Euler((D(x), D(y), D(z))).to_quaternion(); LEAN = 15
print('AT tree', [(a, J[a].parent.name if J[a].parent else None) for a in ('Torso', 'Head', 'Arm_L', 'Leg_L')], VV.rig.name, VV.rig.parent)
VV.rig.rotation_euler = (D(-LEAN), D(5), 0); T.rotation_quaternion = rq(0, 0, 5); H_.rotation_quaternion = rq(15, 7, 26)
J['Leg_L'].rotation_quaternion = rq(6, 4, 0); J['Leg_R'].rotation_quaternion = rq(-17, 13, 0)
J['Arm_L'].rotation_quaternion = rq(-8, 13, 0); J['Arm_R'].rotation_quaternion = rq(-10, -36, 0)
F['flex'](J['Arm_R'], .36, .68, 14, .68/D(14), -1); F['flex'](J['Arm_L'], .36, .68, 34, .68/D(34)*.6+.4, -1); bpy.context.view_layer.update()
def low(e): return min((o.matrix_world@v.co).z for o in e.children for v in o.data.vertices if o.name.startswith('Outsole'))
sh = [o for o in bpy.data.objects if o.type == 'EMPTY' and o.name.startswith('Shoe')]
for e, yaw in zip(sorted(sh, key=lambda o: o.parent.name), (-14, 12)):         # ankles turn so the soles stay flat
    p = e.matrix_world@V((0, .1, -1.75)); R_e = Euler((0, 0, D(yaw))).to_matrix().to_4x4(); sc = e.matrix_world.to_scale(); M0 = Matrix.Translation(e.matrix_world.translation)@R_e@Matrix.Diagonal((*sc, 1)); M0 = Matrix.Translation(p-M0@V((0, .1, -1.75)))@M0; e.matrix_world = M0; bpy.context.view_layer.update(); print('AT shoe', e.name, e.parent.name, round(low(e), 2))
lw = [low(e) for e in sh]; VV.rig.location.z -= max(lw); bpy.context.view_layer.update()
for e in sh: m_ = e.matrix_world.copy(); m_.translation.z -= low(e); e.matrix_world = m_; bpy.context.view_layer.update()
