"""Sam's float, from photo 01: hanging in the air, arms loose and a little out, legs hanging, one knee soft, toes pointing down.
blender -b --factory-startup --python float_pose.py -- SAM.blend OUT.blend [lift]"""
import bpy, sys, os, numpy as np
from math import radians
from mathutils import Vector, Matrix
A = sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.open_mainfile(filepath=os.path.abspath(A[0])); O = bpy.data.objects
g = dict(bpy=bpy, np=np, Vector=Vector, Matrix=Matrix, radians=radians, COL=bpy.context.scene.collection)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'joints.py')).read(), g)
POSE = {'Arm_L': ((4, 7, 0), 10, 0), 'Arm_R': ((2, -6, 0), 14, 0), 'Leg_L': ((3, -2, 0), 8, -38), 'Leg_R': ((-6, 3, 0), 22, -44)}   # swing (deg), bend, ankle
for n, (sw, b, an) in POSE.items():
    L = g['Limb'](O[n], 'Arm' if n.startswith('Arm') else 'Leg', set()); L.bend(b, an); O[n].rotation_euler = [radians(v) for v in sw]
O['Head'].rotation_euler = (radians(-6), 0, radians(4)); O['Torso'].rotation_euler = (radians(3), 0, 0)
O['Root'].location.z += float(A[2]) if len(A) > 2 else 1.2
bpy.context.view_layer.update(); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(A[1])); print('posed', A[1])
