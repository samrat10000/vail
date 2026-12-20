"""A bend test for Sam: elbows and knees bent with joints.py, arms and legs swung, saved as a new file to look at.
blender -b --factory-startup --python tasks/mana-black/build/sam_pose.py -- tasks/mana-black/models/Sam.blend OUT.blend"""
import bpy, sys, os
import numpy as np
from math import radians
from mathutils import Vector, Matrix
A = sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.open_mainfile(filepath=os.path.abspath(A[0]))
O = {o.name: o for o in bpy.data.objects}; g = dict(bpy=bpy, np=np, Vector=Vector, Matrix=Matrix, radians=radians, COL=bpy.context.scene.collection)
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
exec(open(os.path.join(REPO, 'showcase/lastbow/film/joints.py')).read(), g)
for n, kind, swing, bend in (('Arm_L', 'Arm', (-55, 0, -8), 75), ('Arm_R', 'Arm', (-20, 0, 6), 35), ('Leg_L', 'Leg', (-35, 0, 0), 60), ('Leg_R', 'Leg', (12, 0, 0), 15)):
    L = g['Limb'](O[n], kind, set()); L.bend(bend); O[n].rotation_euler = [radians(a) for a in swing]
bpy.context.view_layer.update(); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(A[1])); print('posed', A[1])
