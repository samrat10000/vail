import bmesh
apply(jaw)
me=jaw.data
bm=bmesh.new();bm.from_mesh(me)
for i in range(-14,4):
 bmesh.ops.bisect_plane(bm,geom=list(bm.edges)+list(bm.faces),plane_co=(0,0,i*.018),plane_no=(0,0,1),dist=.00001)
for i in range(-8,9):
 bmesh.ops.bisect_plane(bm,geom=list(bm.edges)+list(bm.faces),plane_co=(i*.021,0,0),plane_no=(1,0,0),dist=.00001)
bm.to_mesh(me);bm.free();me.update()
b.context.view_layer.objects.active=jaw
if me.has_custom_normals:b.ops.mesh.customdata_custom_splitnormals_clear()
for f in me.polygons:f.use_smooth=True
for v in me.vertices:
 t=min(1,max(0,-v.co.z/.26))
 v.co.x*=1-.205*t**1.52
 v.co.y*=1-.052*t
me.update()
# Seat the eyes and mouth on the front plane even at the corner bevels.
from mathutils.bvhtree import BVHTree
surface=BVHTree.FromPolygons([v.co.copy() for v in me.vertices],[list(f.vertices) for f in me.polygons])
faceMatrix=jaw.matrix_world.copy()
def fitface(o):
 inv=faceMatrix.inverted();local=o.matrix_world.inverted()
 for v in o.data.vertices:
  p=o.matrix_world@v.co
  q,_,_,_=surface.ray_cast(inv@V((p.x,-.5,p.z)),V((0,1,0)))
  if q is not None:
   p.y+=(faceMatrix@q).y+.2445
   v.co=local@p
skin.node_tree.nodes.get('Principled BSDF').inputs['Specular IOR Level'].default_value=.13
