from collections import defaultdict
slot('Ponytail')
for i in range(24):
 a=tau*i/24
 lock([(-.12+.19*cos(a),.49,5.28+.17*sin(a)),(-.21+.27*cos(a),.811+.23*sin(a),5.361),(-.298+.32*cos(a),.966+.233*sin(a),4.879),(-.212+.34*cos(a+.42),.926+.222*sin(a+.42),4.334),(-.342+.321*cos(a+.93),.77+.17*sin(a+.93),3.823),(-.44+.249*cos(a+1.13),.66+.153*sin(a+1.13),3.34+U(-.22,.15)),(-.287+.179*cos(a+1.3),.662+.146*sin(a+1.3),3.08+U(-.237,.215))],.092,i)
slot('Loose waves')
exec(open('film/layers_g.py').read())
slot('Knit')
knit=mat('Rosewood',(.6,.27,.25));fabric(knit,'wardrobe/Oxblood','cotton')
trunk('Knit',knit,[(2.556,1.102,.736,.106),(2.6,1.111,.739,.1),(2.72,1.054,.707,.125),(3.04,.923,.666,.123),(3.51,1.126,.723,.124),(3.873,1.16,.707,.102),(3.933,1.123,.685,.117),(3.968,1.043,.621,.121),(3.99,.562,.473,.187),(4.065,.515,.47,.183)])
for s in [-1,1]:
 loft('Cap','shoulder'+str(s),knit,[(z,x*s,0,w,d,.095) for z,x,w,d in [(3.459,.781,.466,.592),(3.498,.778,.506,.623),(3.867,.706,.484,.612),(3.961,.693,.438,.589),(3.986,.683,.384,.512)]])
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
 box('Thumb',(s*1.131,-.163,2.089),(.083,.106,.165),skin,j,.036)
slot('Finish')
b.ops.object.armature_add();rig=b.context.object;rig.name='Headphones Girl'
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
 if j.startswith('wrist'):o.location.z+=.057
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
  if m==jean or m==grey:v.data.materials[k]=a
blue=mat('Vintage blue',(.31,.44,.58));fabric(blue,'wardrobe/Indigo','denim')
variant('Denim','Indigo',blue);variant('Cargo pockets','Indigo pockets',blue);variant('Sleeves','Wine sleeves',knit)
controls={'Hair style':(1,1,3,'1 Bun, 2 Ponytail, 3 Loose waves'),'Front curls':(1,0,1,'Long side curls'),'Top':(1,1,2,'1 Black tank, 2 Wine knit'),'Sleeves':(1,0,2,'0 Bare, 1 Ivory, 2 Wine'),'Jeans':(1,1,2,'1 Coal, 2 Indigo'),'Face':(0,0,6,'Smile, open, laugh, sad, tears, surprise, brave')}
for n in ['Bag','Glasses','Headphones','Chest star','Chain','Cargo pockets']:controls[n]=(1,0,1,'Show '+n.lower())
for key,(v,lo,hi,desc) in controls.items():
 rig[key]=v;rig.id_properties_ui(key).update(min=lo,max=hi,default=v,description=desc)
mapping={'Bun':('Hair style',1),'Ponytail':('Hair style',2),'Loose waves':('Hair style',3),'Tendrils':('Front curls',1),'Top':('Top',1),'Knit':('Top',2),'Sleeves':('Sleeves',1),'Wine sleeves':('Sleeves',2),'Denim':('Jeans',1),'Indigo':('Jeans',2)}
for n,o in pieces.items():
 group=1 if n in ['Hair','Fringe','Bun','Ponytail','Loose waves','Tendrils'] else 2 if n in mapping or 'pockets' in n or n=='Sneakers' else 4 if n.startswith('Expression') else 3 if n in controls else 0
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
 if k==4:turn('elbow-1',-90);rig.pose.bones['wrist-1'].location.z=-.16
 b.context.view_layer.update()
pose(1);change()

looks=[{}, {'Hair style':2,'Front curls':0,'Top':2,'Sleeves':0,'Jeans':2,'Glasses':0,'Headphones':0,'Bag':0,'Chain':0,'Chest star':0,'Face':1},{'Hair style':3,'Top':1,'Sleeves':2,'Jeans':2,'Bag':0,'Headphones':0,'Cargo pockets':0,'Face':2},{'Hair style':1,'Front curls':0,'Top':2,'Sleeves':1,'Chain':0,'Glasses':0,'Bag':0,'Chest star':0,'Face':6}]
def dress(i):
 change(**{n:v[0] for n,v in controls.items()});change(**looks[i])
