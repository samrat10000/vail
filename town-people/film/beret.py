exec(open('film/studio.py').read())
exec(open('film/detail.py').read())
exec(open('film/hardware.py').read())
exec(open('film/cloth.py').read())
H=Matrix.Identity(4)
S.view_settings.exposure=-.29
skin=mat('Pearl',(.983,.87,.839));ink=mat('Lashes',(.042,.022,.024))
white=mat('Porcelain',(.96,.9,.89),.32);sole=mat('Rubber',(.66,.58,.58))
jean=mat('Carbon denim',(.16,)*3);seam=mat('Top stitch',(.32,.286,.26))
fabric(jean,'wardrobe/Ivory','denim');fabric(grey,'wardrobe/Ivory','flax');fabric(black,'cotton','cotton')
slots={};active='Body'
def slot(n):
 global active
 for o,j in parts:slots.setdefault(o,active)
 active=n
def loft(n,j,a,rows):
 # rounded rectangular horizontal sections, bottom to top
 pts=[];uv=[];fs=[];K=28
 for i,(z,x,y,w,d,r) in enumerate(rows):
  for k in range(K+1):
   h=k%K;u=h//7;t=(u+h%7/6)*pi/2
   X=(w/2-r)*(1 if u in [0,3] else -1)+r*cos(t)
   Y=(d/2-r)*(1 if u<2 else -1)+r*sin(t)
   pts.append((x+X,y+Y,z));uv.append((k/K,(z-rows[0][0])/(rows[-1][0]-rows[0][0])))
   l=len(pts)-1
   if i*k:fs.append((l-K-2,l-K-1,l,l-1))
 for i in [0,len(rows)-1]:
  ids=list(range(i*(K+1),i*(K+1)+K))
  fs.append(ids if i else ids[::-1])
 o=mesh(n,pts,fs,a,j,uv)
 for f in list(o.data.polygons)[-2:]:f.use_smooth=False
 return o
def trunk(n,a,rows):loft(n,'chest',a,[(z,0,0,w,d,r) for z,w,d,r in rows])
jaw=box('Head',(0,0,4.62),(1.12,.978,1.04),skin,'head',.224)
exec(open('film/chin_g.py').read())
trunk('Neck',skin,[(3.85,.338,.343,.15),(4.13,.338,.343,.15)])
trunk('Torso',skin,[(2.49,.85,.56,.12),(3.05,.72,.56,.12),(3.82,1.06,.64,.13),(3.93,1.04,.61,.12),(3.96,.96,.55,.1)])
random.seed(44);U=random.uniform
def spline(points):
 ps=[V(p) for p in points];N=len(ps)-1;ps=[ps[0]]+ps+[ps[-1]]
 def path(t):
  i=max(0,min(N-1,int(t*N)));u=t*N-i
  a,b,c,d=ps[i:i+4]
  return b+.5*u*((c-a)+u*((2*a-5*b+4*c-d)+u*(3*(b-c)+d-a)))
 return path
def line(n,pts,r,a,j='head',axis=(0,1,0)):
 return pipe(n,spline(pts),r,a,j,len(pts)*6,8,axis)
colors=[mat('Espresso '+str(i),(v,v*.818,v*.991),.49) for i,v in enumerate([.065,.092,.113,.137,.169])]
def lock(pts,w,idx,norm=(0,-1,0),tip=.03):
 p=spline(pts)
 def ribbon(t,v):
  d=(p(t+.001)-p(t-.001)).normalized();x=d.cross(V(norm)).normalized();y=x.cross(d)
  r=w*(.56+.48*sin(t*pi))*(1-(1-tip)*t**4)
  return p(t)+r*(x*cos(tau*v)+y*.56*sin(tau*v))
 grid('Curl',ribbon,len(pts)*5,10,colors[idx%4])
 for k in [-.14,-.32]:
  pipe('Silk',lambda t:ribbon(.02+.955*t,k+.042*sin(t*6+idx)),.0025 if w>.05 else .0013,colors[(idx+2)%5],N=32,K=5)
def star(p,r,a,j='chest',axis=0):
 pts=[]
 for k in range(10):
  q=k*pi/5;v=r*(.466 if k%2 else 1)
  pts.append(V(p)+V((v*sin(q) if not axis else 0,v*sin(q)*axis,v*cos(q))))
 o=mesh('Star',pts,[list(range(10))],a,j)
 o.modifiers.new('Cast','SOLIDIFY').thickness=.012
 m=o.modifiers.new('Polish','BEVEL');m.width=.002;m.segments=3
from collections import defaultdict
exec(open('film/beret_detail.py').read())
slot('Face')
for i in range(1,7):
 slot('Expression '+str(i))
 for s in [-1,1]:
  if i==2:pipe('Joy',lambda t:(s*(.103+.27*t),-.49,4.5+.083*sin(t*pi)),.023,ink)
  else:
   x=s*.234;h=[0,.072,0,.045,.065,.098,.051][i]
   ball('Eye',(x,-.49,4.532),(.078,.018,h),ink,n=28)
   ball('Glint',(x-.021,-.509,4.554),(.014,.005,.012),white)
   pipe('Lid',lambda t:(s*(.129+.231*t),-.498,4.529+.87*h*sin(pi*t)+(.036*(.5-t) if i in (3,4,6) else .012*t)),.012,ink)
   if i==4:ball('Tear',(s*.299,-.493,4.426),(.014,.012,.05),white)
 if i in (2,5):ball('Mouth',(0,-.49,4.298),(.073 if i==2 else .035,.014,.049),ink)
 else:pipe('Lip',lambda t:(.127*(t-.5),-.49,4.277+(.019 if i in (3,4) else -.015)*sin(pi*t)),.006,ink)
slot('Hands')
for s in [-1,1]:
 j='wrist'+str(s)
 box('Palm',(s*1.23,-.04,2.163),(.235,.245,.184),skin,j,.034)
 for k in range(4):box('Finger',(s*1.23,-.167+.081*k,2.043),(.208,.08,.134),skin,j,.028)
 box('Thumb',(s*1.144,-.129,2.03),(.083,.1,.119),skin,j,.036)
slot('Finish')
b.ops.object.armature_add();rig=b.context.object;rig.name='Beret Girl'
b.ops.object.mode_set(mode='EDIT');eb=rig.data.edit_bones;eb.remove(eb[0])
def bone(n,p,parent=None):
 a=eb.new(n);a.head=V(p)*.5;a.tail=a.head+V((0,.14,0))
 if parent:a.parent=eb[parent]
bone('hips',(0,0,2.46));bone('spine',(0,0,2.66),'hips');bone('chest',(0,0,3.16),'spine');bone('neck',(0,0,3.93),'chest');bone('head',(0,0,4.06),'neck')
for s in [-1,1]:
 u=str(s)
 bone('shoulder'+u,(s*.691,0,3.802),'chest');bone('elbow'+u,(s*.862,0,3.017),'shoulder'+u);bone('wrist'+u,(s*1.22,-.04,2.113),'elbow'+u)
 bone('thigh'+u,(s*.304,0,2.339),'hips');bone('knee'+u,(s*.35,.137,1.299),'thigh'+u);bone('ankle'+u,(s*.36,0,.19),'knee'+u)
b.ops.object.mode_set(mode='OBJECT')
groups=defaultdict(list)
b.context.view_layer.update()
for o,j in parts:
 if j.startswith('wrist'):o.location.z+=.006
 if o.modifiers:apply(o)
 n=slots[o]
 if n.startswith('Expression') or n=='Brows':fitface(o)
 if j=='head':o.location.z-=.054
 if n=='Denim' and j=='chest':j='hips'
 vg=o.vertex_groups.new(name=j)
 if o.name.startswith('Wide'):
  hi=o.vertex_groups.new(name='hips')
  for v in o.data.vertices:
   z=v.co.z*2
   if z>2.12:hi.add([v.index],min(1,(z-2.12)/.31),'REPLACE')
 if o.name.startswith(('Wide','Bell','Patch','Flap')) or (n=='Cargo pockets' and j.startswith('thigh')):
  leg=j.startswith('thigh');other=o.vertex_groups.new(name=j.replace('thigh','knee').replace('shoulder','elbow'))
  for v in o.data.vertices:
   z=(o.matrix_world@v.co).z*2
   w=min(1,max(0,(z-(1.095 if leg else 2.895))/(.4 if leg else .24)))
   vg.add([v.index],w*(max(0,min(1,(2.43-z)/.31)) if leg else 1),'REPLACE');other.add([v.index],1-w,'REPLACE')
 else:vg.add(list(range(len(o.data.vertices))),1,'REPLACE')
 groups[n].append(o)
def folder(n):
 c=b.data.collections.new(n);S.collection.children.link(c);return c
folders={n:folder(n) for n in ['01 Body','02 Hair','03 Clothing','04 Accessories','05 Expressions']}
pieces={}
for n,obs in groups.items():
 b.ops.object.select_all(action='DESELECT')
 for o in obs:o.select_set(True)
 b.context.view_layer.objects.active=o=obs[0]
 if len(obs)>1:b.ops.object.join()
 o.name=n;o.parent=rig;o.modifiers.new('Skin','ARMATURE').object=rig;pieces[n]=o
def variant(n,label,a):
 o=pieces[n];v=o.copy();v.data=o.data.copy();S.collection.objects.link(v);v.name=label;pieces[label]=v
 for k,m in enumerate(v.data.materials):
  if m in [jean,black]:v.data.materials[k]=a
wine=mat('Bordeaux',(.36,.079,.126));fabric(wine,'wardrobe/Oxblood','cotton')
variant('Denim','Ink trousers',black);variant('Jacket','Berry jacket',wine)
controls={'Top':(1,1,2,'Black or wine'),'Trousers':(1,1,2,'Ivory or charcoal'),'Hair length':(1,1,2,'Long or bob'),'Face':(0,0,6,'Portrait, open, laugh, sad, tears, surprise, brave')}
for key in ['Beret','Glasses','Pendant','Waist chain','Pleats','Embroidery','Pins']:
 controls[key]=(1,0,1,key)
for key,(v,lo,hi,desc) in controls.items():
 rig[key]=v;rig.id_properties_ui(key).update(min=lo,max=hi,default=v,description=desc)
rig.update_tag();b.context.view_layer.update()
mapping={'Denim':('Trousers',1),'Ink trousers':('Trousers',2),'Jacket':('Top',1),'Berry jacket':('Top',2),'Lengths':('Hair length',1),'Bob':('Hair length',2)}
for n,o in pieces.items():
 group=1 if n in ['Hair','Fringe','Lengths','Bob'] else 2 if n in mapping or 'pockets' in n or n=='Sneakers' else 4 if n.startswith('Expression') else 3 if n in controls else 0
 list(folders.values())[group].objects.link(o);S.collection.objects.unlink(o)
 if n.startswith('Expression'):mapping[n]=('Face',int(n[-1]))
 if n not in mapping and n not in controls and n!='Indigo pockets':continue
 key,k=mapping.get(n,(n,1))
 if 'pockets' in n:key='Cargo pockets'
 for attr in ['hide_viewport','hide_render']:
  dr=o.driver_add(attr).driver
  def target(v,p):
   a=dr.variables.new();a.name=v;a.type='SINGLE_PROP';a.targets[0].id=rig;a.targets[0].data_path='["'+p+'"]'
  target('pick',key);expr='pick != '+str(k)
  if 'pockets' in n:target('pants','Jeans');expr+=' or pants != '+str(1 if n=='Cargo pockets' else 2)
  if n=='Waist chain':target('skirt','Pleats');expr+=' or skirt == 0'
  if n=='Pins':target('hat','Beret');expr+=' or hat == 0'
  dr.expression=expr
def change(**kw):
 for n,v in kw.items():rig[n]=v
 rig.update_tag();b.context.view_layer.update()
def pose(k):
 for a in rig.pose.bones:a.rotation_mode='XYZ';a.rotation_euler=(0,0,0);a.location=(0,0,0)
 def turn(n,x=0,y=0,z=0):rig.pose.bones[n].rotation_euler=tuple(map(radians,(x,y,z)))
 if k==1:
  turn('head',-1,2,10);turn('thigh1',-9);turn('knee1',5);turn('shoulder-1',-11,8);turn('elbow-1',-11)
 if k==2:turn('elbow-1',-80);turn('elbow1',-43)
 if k==3:turn('thigh1',-23);turn('thigh-1',13);turn('knee-1',47);turn('shoulder-1',-21)
 if k==4:turn('elbow-1',-90);rig.pose.bones['wrist-1'].location.z=-.042
 b.context.view_layer.update()
exec(open('film/jaw_options_g.py').read())
pose(0);change(**{key:row[0] for key,row in controls.items()})
S.frame_set(1)
for n,o in pieces.items():
 if o.animation_data:
  for curve in o.animation_data.drivers:
   curve.driver.expression=curve.driver.expression.strip()+' '
   curve.is_valid=True
  o.update_tag()
rig.update_tag();b.context.view_layer.update()
for n,o in pieces.items():print(n,o.hide_render)
exec(open('film/beret_out.py').read())
