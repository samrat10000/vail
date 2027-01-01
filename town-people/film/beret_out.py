def portrait():
 pose(0)
 for n,x,y,z in [('head',-3,8,5),('shoulder1',0,-5,0),('shoulder-1',-4,5,0),('thigh1',-6,0,0),('knee1',8,0,0)]:
  rig.pose.bones[n].rotation_euler=tuple(map(radians,(x,y,z)))
 b.context.view_layer.update()
exec(open('film/beret_publish.py').read())
