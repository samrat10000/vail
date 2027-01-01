import sys,os,bpy as b, random,math,subprocess
from math import *
from mathutils import Vector as V,Matrix
R=int(sys.argv[-2]); mode=sys.argv[-1]
D=os.getcwd()
sys.path.insert(0,D+'/film')
b.ops.wm.read_factory_settings(use_empty=True)
S=b.context.scene
S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=5; S.cycles.max_bounces=3
S.cycles.use_denoising=True; S.render.film_transparent=True
S.render.resolution_percentage=100
S.world=b.data.worlds.new('Pearl');S.world.color=(.48,.48,.48)
S.view_settings.view_transform='AgX'
S.view_settings.look='AgX - Medium High Contrast'
def aim(o,p,t):
 o.location=p;o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()
def light(p,e,c,w):
 b.ops.object.light_add(type='AREA');o=b.context.object;aim(o,p,(0,0,1.5));o.data.energy=e;o.data.color=c;o.data.size=w;o.visible_camera=False
light((-3,-4,5),370,(1,.86,.76),4);light((4,-3,3),190,(.81,.9,1),3);light((2,2,5),470,(1,.86,.75),2)
b.ops.object.camera_add();cam=S.camera=b.context.object
def mat(name,c,r=.62,m=0):
 a=b.data.materials.new(name);a.use_nodes=True;bs=a.node_tree.nodes.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=(*[x**2.2 for x in c],1)
 bs.inputs['Roughness'].default_value=r;bs.inputs['Metallic'].default_value=m
 return a
black=mat('Carbon',(.14,.134,.15));grey=mat('Flax',(.61,.6,.62));skin=mat('Apricot',(.97,.82,.73));hair=mat('Clay',(.39,)*3)
parts=[]
jawStyle=R%10 if mode=='jaw' else 2
cut=R-24 if mode=='hair' else 1
taper,depth,raiseChin,radius=[(0,1,0,.39),(.12,.93,.024,.295),(.225,.88,.037,.24),(.31,.85,.065,.27)][jawStyle]
H=Matrix.Translation((.07,-.06,2.2475))@Matrix.Rotation(radians(22),4,'Z')@Matrix.Rotation(radians(-10),4,'X')@Matrix.Translation((0,0,-2.27))
if jawStyle:
 H=Matrix.Translation((.012,-.012,2.245))@Matrix.Rotation(radians(25),4,'Z')@Matrix.Rotation(radians(-3),4,'X')@Matrix.Translation((0,0,-2.27))
def finish(o,a,n,j):
 if j=='head':o.matrix_world=H@o.matrix_basis
 o.name=n;o.data.materials.append(a);parts.append((o,j))
 return o
def box(n,p,d,a,j='chest',w=.054,rot=(0,0,0)):
 b.ops.mesh.primitive_cube_add(size=1,location=V(p)*.5)
 o=b.context.object
 for v in o.data.vertices:v.co=V([v.co[i]*d[i]*.5 for i in range(3)])
 o.rotation_euler=tuple(radians(q) for q in rot)
 mod=o.modifiers.new('Tailored edge','BEVEL');mod.width=w*.5;mod.segments=5 if w<.1 else 12;mod.harden_normals=True
 o.modifiers.new('Planes','WEIGHTED_NORMAL')
 return finish(o,a,n,j)
def view(name,az,el,dist,h,w=420,y=560,t=(0,0,2.86),samples=5):
 a,e=map(radians,(az,el)); t=V(t)*.5
 aim(cam,t+V((sin(a)*cos(e),-cos(a)*cos(e),sin(e)))*dist*.5,t)
 cam.data.sensor_height=36;cam.data.lens=36*dist/h;cam.data.sensor_fit='VERTICAL'
 S.render.resolution_x=w;S.render.resolution_y=y;S.cycles.samples=samples
 S.render.filepath=D+'/out/'+str(R)+name+'.png';b.ops.render.render(write_still=True)
