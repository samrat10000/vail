"""Rebuild only the dragon rings on a fitted Sam.blend, for quick looks.  blender -b --python dragon_test.py -- Sam.blend OUT.blend"""
import bpy, sys, os
A = sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.open_mainfile(filepath=os.path.abspath(A[0])); O = bpy.data.objects
for o in [o for o in O if o.name.startswith('Dragon')]: bpy.data.objects.remove(o)
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import kit
kit.COL = bpy.context.scene.collection; kit.NODES.update({n: O[n] for n in ('Root', 'Torso', 'Head', 'Arm_L', 'Arm_R', 'Leg_L', 'Leg_R')})
SX, SY, KL, KT = .74, .86, 1.28, 1.38; zmap = lambda z: 2*KL+(z-2)*KT
G = {k: getattr(kit, k) for k in dir(kit) if not k.startswith('_')}
G.update(S_=dict(dragon=bpy.data.materials['Dragon blackened gold'], dragonedge=bpy.data.materials['Dragon gold'], dragonglow=bpy.data.materials['Dragon glow']),
         RW=.42*SX, RD=.44*SY, RX=1.52*SX, RZ0=zmap(1.93), RZ1=zmap(2.18))
exec(open(os.path.join(HERE, 'sam_parts', 'rings.py')).read(), G)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(A[1])); print('rings rebuilt')
