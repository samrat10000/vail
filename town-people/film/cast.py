# Blender 4.3+  |  metres, +Z up, -Y forward
import bpy,sys,os,math,random, numpy as np
from math import pi,cos,sin,exp,sqrt
from mathutils import Vector as V,Matrix
from pathlib import Path
root=Path(__file__).resolve().parents[1]
os.chdir(root)
def init(name):
 global mats,parts,bones,who
 bpy.ops.wm.read_factory_settings(use_empty=True)
 random.seed(15);mats={};parts={};bones={};who=name
 bpy.context.preferences.filepaths.save_version=0
def C(s):return np.array(list(bytes.fromhex(s)),dtype=float)/255
def mat(n,c,style='',metal=0,rough=.7):
 m=bpy.data.materials.new(n);mats[n]=m;m.use_nodes=True
 b=m.node_tree.nodes['Principled BSDF'].inputs
 b['Metallic'].default_value=metal;b['Roughness'].default_value=rough
 b['Base Color'].default_value=(*C(c)**2.2,1)
 if not style:return
 N=512 if style=='face' else 128
 y,u=np.mgrid[0:N,0:N].astype('f')/N
 rng=np.random.default_rng(28)
 def noise(l,h):
  a=rng.normal(size=(l,h)).repeat(N//l,0).repeat(N//h,1)
  for _ in range(4):a=(a*2+np.roll(a,1,1)+np.roll(a,-1,1)+np.roll(a,1,0)+np.roll(a,-1,0))/6
  return a
 shade=.86+.135*np.cos(2*pi*(u-.46))-.11*(1-y)**6
 if style=='hair':
  shade=.63+.33*y+.46*np.exp(-((y-.57+.03*np.sin(u*14))/.087)**2)+.25*noise(8,64)+.24*noise(2,32)
 if style in ['cloth','leather','denim']:
  f=y+.056*np.cos(u*13+y*6)+.048*np.sin(u*6-y*5)
  shade+=.155*noise(16,16)+.067*noise(64,64)+.045*np.sin((u+y)*330)
  for d in [.12,.31,.67,.83]:
   shade+=.105*np.exp(-((f-d+.031)/.025)**2)-.17*np.exp(-((f-d)/.028)**2)
  if style=='denim':shade+=.09*np.sin(u*16)+.15*noise(8,4)
 if style=='rib':shade+=.068*np.cos(2*pi*u*42)
 rgb=shade[:,:,None]*C(c)
 if style=='face':rgb=portrait(u,y,C(c))
 im=bpy.data.images.new(n+' paint',N,N);arr=np.ones((N,N,4),'f');arr[:,:,:3]=np.clip(rgb,0,1)
 im.pixels.foreach_set(arr.ravel());im.pack()
 t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=im
 for s in ('Base Color','Emission Color'):m.node_tree.links.new(t.outputs[0],b[s])
 b['Emission Strength'].default_value=.16
def portrait(u,y,skin):
 # UV axis uses azimuth and height relative to the eyes
 x=np.sin((u-.5)*2*pi)*.73;z=y*2.36-1.07;a=abs(x)
 front=np.clip((.26-abs(u-.5))/.03,0,1)
 def G(X,Z,w,h):return np.exp(-((a-X)/w)**2-((z-Z)/h)**2)
 s=.93+.065*np.cos(u*2*pi-pi)-.16*a**2-.16*G(.34,.03,.27,.15)-.11*G(.50,-.47,.19,.32)+.07*G(.4,-.18,.17,.1)-.11*G(.104,-.22,.072,.23)-.11*G(0,-.4,.13,.048)+.08*G(.01,-.24,.05,.21)-.30*np.clip((-z-.86)*6,0,1)-.27*np.clip((z-.18)*2.6,0,1)
 rgb=s[:,:,None]*skin
 def ink(hex,w):
  rgb[:]+=np.clip(w*front,0,1)[:,:,None]*(C(hex)-rgb)
 def aa(d):return np.clip(.5+d*125,0,1)
 ink('6d3c2a',G(.052,-.36,.031,.016)*.87)
 ink('ffe0b3',G(.01,-.31,.027,.013)*.46)
 girl=who in ['Rika','Noa'];soft=who=='Jun'
 D=(a-.337)/(.183 if girl else .173)
 lid=(a-.337)*(.20 if not soft else .044)
 k=z-lid;w=np.maximum(0,1-D*D)
 top=(.072 if girl or soft else .037)*w;low=-.049*w
 mask=aa(1-abs(D))
 ink('603d32',.45*G(.34,.055,.235,.09))
 ink('41241e',mask*np.exp(-((k-top-.048)/.009)**2)*.6)
 eye=mask*aa(k-low)*aa(top-k)
 ink('cab4a2',eye)
 r=np.hypot(a-.325,z-.011)
 ink('21171a',eye*aa(.076-r));ink('714d38' if who!='Noa' else '827485',eye*aa(.062-r)*np.clip(.47-9*z,0,1))
 ink('0b0810',eye*aa(.035-r));ink('ffefe6',eye*np.exp(-((x-np.sign(x)*.327+.023)/.011)**2-((z-.014)/.01)**2))
 ink('190f16',aa(k-top+.006)*aa(top+.022+.009*D-k)*aa(1.14-abs(D+.0)))
 ink('29171c',mask*np.exp(-((k-low)/.008)**2)*.8)
 brow=.122+(a-.125)*(.18 if soft else [.345,.173,.044,.177,.096][idx])-.08*np.maximum(0,a-.427)*5
 line=aa((.036 if not girl else .024)-.043*(a-.135)-abs(z-brow))*aa(a-.117)*aa(.526-a)
 if who=='Ren':line*=aa(abs(x-.427+.24*(z-.2))-.014)
 ink('683122' if who=='Rika' else '29191c',line)
 if who=='Ren':
  scar=z+.228-(x-.47)*.72
  ink('934d48',np.exp(-(scar/.010)**2-((x-.47)/.075)**6))
 if who=='Rika':
  for j in range(7):ink('854535',G(.17+j*.042,-.17+.018*sin(j*24),.008,.008)*.8)
 ink('6e3929',G(.02,-.70,.133,.038)*.58)
 h=z+.58+[.013,-.035,-.018,.004,-.014][idx]*(a/.225)**2-.008*np.exp(-((a-.051)/.033)**2)
 ink('773333' if girl else '734136',np.exp(-((h-.014)/.026)**2-(a/.184)**6)*.77)
 ink('dea087',np.exp(-((h+.029)/.022)**2-(a/.142)**4)*.8)
 ink('2b1217',np.exp(-(h/.011)**2-(a/.245)**10))
 return rgb
# Batches hold connected lofts with per-ring skin weights and UVs.
def rings(group,color,rows,bone,loop=True,uv=None):
 pts,polys,UV,B=parts.setdefault((group,color),([],[],[],[]))
 off=len(pts);N=len(rows[0]);L=len(rows)
 for j,row in enumerate(rows):
  pts.extend(row);B.extend([bone[j] if isinstance(bone,list) else bone]*N)
  if j:
   for i in range(N if loop else N-1):
    p=off+(j-1)*N+i;q=off+(j-1)*N+(i+1)%N
    polys.append((p,q,q+N,p+N))
    UV.extend([(u/(N if loop else N-1),uv[v] if uv is not None else v/(L-1)) for u,v in [(i,j-1),(i+1,j-1),(i+1,j),(i,j)]])
def loft(group,color,bone,levels,n=20,fold=0,gap=0,power=1):
 rows=[]
 for j,(x,y,z,w,d,*g) in enumerate(levels):
  row=[];cut=g[0] if g else gap
  for i in range(n):
   a=cut+2*(pi-cut)*i/(n-1) if gap else 2*pi*(i/n-.5)
   f=1+fold*(sin(5*a+j*.9)+.52*sin(9*a-j*.7))
   F=lambda t:math.copysign(abs(t)**power,t)
   row.append((x+w*f*F(sin(a)),y-d*f*F(cos(a)),z+fold*.125*cos(4*a+j)))
  rows.append(row)
 rings(group,color,rows,bone,not gap)
def tube(group,color,bone,path,r,n=9,ratio=1):
 rows=[];p=list(map(V,path));A=None
 for i,c in enumerate(p):
  d=(p[min(i+1,len(p)-1)]-p[max(0,i-1)]).normalized()
  if A is None:A=d.cross(V((1,0,0)) if abs(d.x)<.93 else V((0,1,0))).normalized()
  A=(A-d*d.dot(A)).normalized();B=d.cross(A)
  R=r[i] if isinstance(r,list) else r
  rows.append([c+R*(A*cos(j*2*pi/n)*ratio+B*sin(j*2*pi/n)) for j in range(n)])
 rings(group,color,rows,bone)
def hoop(group,color,bone,c,a,b,r,n=16,m=6):
 tube(group,color,bone,[V(c)+V(a)*cos(i*2*pi/n)+V(b)*sin(i*2*pi/n) for i in range(n+1)],r,m)
def ball(g,c,b,o,s,n=16,l=10):
 x,y,z=o;w,d,h=s
 loft(g,c,b,[(x,y,z+h*sin(t),w*cos(t),d*cos(t)) for t in np.linspace(-1.566,1.566,l+1)],n)
def mix(a,b,t):return {a:1-t,b:t}
def bone(n,p,q,parent=None):bones[n]=(p,q,parent)
def build():
 rig=None
 if bones:
  data=bpy.data.armatures.new(who);rig=bpy.data.objects.new(who,data);bpy.context.collection.objects.link(rig)
  bpy.context.view_layer.objects.active=rig;rig.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
  for n,(p,q,f) in bones.items():
   e=data.edit_bones.new(n);e.head=p;e.tail=q
   if f:e.parent=data.edit_bones[f]
  bpy.ops.object.mode_set(mode='OBJECT')
 for (g,c),(vs,fs,UV,B) in parts.items():
  me=bpy.data.meshes.new(g+' '+c);me.from_pydata(vs,[],fs);me.update()
  ob=bpy.data.objects.new(g+' • '+c,me);bpy.context.collection.objects.link(ob)
  me.materials.append(mats[c]);layer=me.uv_layers.new()
  layer.data.foreach_set('uv',np.array(UV,dtype='f').ravel())
  for p in me.polygons:p.use_smooth=True
  if rig:
   ob.parent=rig;ob.modifiers.new('Skin','ARMATURE').object=rig
   for i,b in enumerate(B):
    for n,w in ({b:1} if isinstance(b,str) else b).items():
     if w:(ob.vertex_groups.get(n) or ob.vertex_groups.new(name=n)).add([i],w,'REPLACE')
  if g=='Face':expressions(ob)
 return rig


H='Head';T='Chest';P='Pelvis';Z=1.64;S=.118
def expressions(ob):
 ob.shape_key_add(name='Basis')
 for k in ['blink','brow','smile','smirk','open','pout','jaw_wide']:
  key=ob.shape_key_add(name=k)
  for p in key.data:
   x,y,z=p.co/S;z-=Z/S;a=abs(x)
   if y>-.24:continue
   f=min(1,(-y-.24)*4)
   def g(u,v,w,h):return exp(-((a-u)/w)**2-((z-v)/h)**2)
   d=z-(a-.337)*(.044 if who=='Jun' else .20)
   if k=='blink':p.co.z-=S*f*d*.96*min(1,exp(-(d/.121)**4-((a-.334)/.24)**6)*1.42)
   if k=='brow':p.co.z+=S*f*.09*g(.33,.174,.25,.071)
   if k in ('smile','smirk'):p.co.z+=S*f*.097*g(.238,-.587,.116,.116)*(1 if k=='smile' or x>0 else 0)
   if k=='open':
    h=z+.58+[.013,-.035,-.018,.004,-.014][idx]*(a/.225)**2
    p.co.z-=S*f*.132*min(1,max(0,.57-h*45))*exp(-(a/.24)**4)
   if k=='pout':p.co.y-=S*f*.063*g(0,-.58,.21,.108);p.co.x-=S*f*x*.35*g(.15,-.58,.21,.128)
   if k=='jaw_wide':p.co.x+=S*f*x*.17*g(.54,-.73,.33,.26)
def head():
 rows=[];uv=[]
 for z,w,d,y in [(-1.006,.025,.03,-.35),(-1,.45,.205,-.535),(-.968,.526,.33,-.412),(-.875,.584,.508,-.268),(-.751,.624,.613,-.161),(-.69,.639,.672,-.095),(-.641,.65,.693,-.088),(-.61,.658,.713,-.078),(-.591,.66,.706,-.073),(-.58,.662,.7,-.071),(-.568,.664,.721,-.07),(-.54,.67,.737,-.06),(-.506,.675,.74,-.05),(-.4,.70,.76,-.032),(-.36,.713,.77,-.024),(-.31,.727,.78,-.021),(-.2,.747,.798,-.01),(-.1,.75,.8,0),(-.055,.747,.798,0),(0,.739,.79,0),(.055,.734,.789,0),(.111,.73,.81,0),(.19,.73,.823,0),(.3,.742,.83,.012),(.51,.756,.83,.04),(.72,.721,.772,.052),(.94,.56,.63,.065),(1.1,.32,.39,.045),(1.16,.01,.01,.06)]:
  row=[];uv.append((z+1.07)/2.36)
  for a in np.linspace(-pi,pi,64,endpoint=False):
   c=cos(a);x=w*sin(a);r=max(0,(-z-.62)/.38)
   zz=z+r*(.17*sin(a)**2+.585*max(0,-c)**1.3)
   Y=y-d*c
   if c>0:
    if -.75<z<-.43:Y=Y*exp(-(x/.208)**4)+(-.794*c+.014)*(1-exp(-(x/.208)**4))
    Y-=.105*x*x*c
    Y-=([.168,.121,.142,.135,.181][idx]*exp(-((z+.306)/.125)**2)+.096*exp(-((z+.13)/.22)**2))*exp(-(x/.105)**2)
    Y-=.081*exp(-((z+.34)/.046)**2-((abs(x)-.099)/.057)**2)
    Y+=.028*exp(-((abs(x)-.33)/.195)**2-(z/.091)**2)
    Y+=.08*r*x*x
   else:Y+=.19*(-c)*exp(-((z-.195)/.67)**2)
   row.append((S*x*(1+[-.01,-.094,.055,-.065,.018][idx]*r),S*Y,Z+S*zz))
  rows.append(row)
 rings('Face','Portrait',rows,H,True,uv)
 for s in (-1,1):
  ball('Ear','Skin',H,(s*.086,.002,1.611),(.015,.018,.034))
  ball('Ear','Shadow',H,(s*.097,-.003,1.613),(.005,.011,.02))
  hoop('Piercing','Steel',H,(s*.092,-.009,1.58),(.009,0,0),(0,0,.013),.0022)
 loft('Neck','Skin',[T,T,'Neck','Neck',H],[(0,.014,z,w,w*.91) for z,w in [(1.397,.104),(1.45,.079),(1.496,.056),(1.552,.055),(1.624,.073)]])
def hair():
 ball('Roots','Hair',H,(0,.032,1.694),(.098,.108,.106),24,15)
 for i in range(13):
  t=(i-6)/6
  tube('Roots','Hair',H,[(.087*t,-.087+.045*t*t,1.718-.026*t*t+.005*cos(i*5)),(.085*t,-.083+.041*t*t,1.742-.037*t*t),(.083*t+.012,-.036,1.787-.048*t*t+.009*cos(13*t)),(.077*t+.014,.038,1.797-.041*t*t+.011*cos(15*t)),(.092*t+.003,.146,1.716-.043*t*t)],[.002,.018,.023,.019,.002],6)
 for i in range(25):
  a=2*pi*i/25;u=sin(a);v=-cos(a)
  if v<-.63:continue
  def pt(r,h):return (u*r,.01+v*r*1.14,h)
  for j in range(2):
   z=1.515+.04*random.random()+.117*j
   r=[.133,.155,.133,.118,.12][idx]
   if idx==3:z-=.22*(1-j);r=.149
   if idx==1:z+=.05;r=.107
   if idx==4:z+=.039;r=.096
   tube('Lengths','Light' if i%6==2 else 'Hair',H,[pt(.022,1.773),pt(.081,1.735),pt(.102,1.678),pt(.108,(z+1.66)/2),pt(r+.023*random.random(),z)],[.016,.037,.034,.024,.0002],6,.73)
 for s in [-1,1]:
  for i in range(5):
   t=i/4
   x=s*(.012+t*.108);z=[1.656,1.666,1.672,1.651,1.677][idx]-.041*t+.02*sin(7*t+s)
   if idx==3:z=1.667+.004*sin(18*t) if i<4 else 1.52;x=s*(.009+.087*t)
   if idx in [1,4]:x+=.044*(1-t);z+=.028*(1-t)
   tube('Fringe','Light' if i==3 else 'Hair',H,[(s*.015,.007,1.782),(s*(.025+.025*t),-.062,1.777),(s*(.043+.054*t),-.098+.049*t*t,1.727),(x*.86+s*.017,-.103+.048*t*t,1.714-.047*t),(x,-.115+.067*t*t,z)],[.018,.029,.019,.009,.0003],6,1.32)
  for j in range(4):
   tube('Fringe','Hair',H,[(0,.04,1.76),(s*.066,-.01,1.764-j*.018),(s*.108,-.01,1.727-j*.024),(s*(.142-j*.005),-.016,1.69-j*.033)],[.025,.039,.022,.0003],6)
 if idx==1:
  for i in range(9):
   a=2*pi*i/9
   tube('Lengths','Hair' if i%3 else 'Light',H,[(0,.072,1.77),(0,.145,1.825),(.045*sin(a),.19,1.77),(.058*sin(a),.201+.042*cos(a),1.59),(.08*sin(a),.26,1.41+.073*cos(a))],[.023,.025,.038,.031,.001],7)
  hoop('Lengths','Ink',H,(0,.122,1.809),(.045,0,0),(0,.027,-.039),.009)
 if idx in [2,4]:
  for (group,material),(vs,_,_,_) in parts.items():
   if group in ('Fringe','Lengths','Roots'):
    for j,(x,y,z) in enumerate(vs):
     if z>1.657:
      z=1.657+(z-1.657)*(.94 if group=='Roots' else .905)
      m=min(1,(.119-.6*max(0,z-1.73))/max(.01,math.hypot(x,(y-.011)/1.147)))
      vs[j]=(x*m,.011+(y-.011)*m,z)
  ball('Roots','Hair',H,(0,.007,1.723),(.102,.119,.091))
  loft('Hat','Accent',H,[(0,.011,z,r,r*1.147) for z,r in [(1.675,.112),(1.697,.126),(1.738,.129),(1.78,.113),(1.811,.083),(1.83,.04),(1.833,.002)]],28)
  loft('Hat','Band',H,[(0,.009,z,r,r*1.18) for z,r in [(1.674,.121),(1.679,.134),(1.718,.134),(1.721,.124)]])
  if idx==4:ball('Hat','Accent',H,(0,-.127,1.686),(.113,.083,.009))


def arms(s,suf):
 U='UpperArm'+suf;F='Forearm'+suf;W='Hand'+suf
 A=(s*.172,0,1.36);E=(s*.297,.012,1.103);D=(s*.377,-.048,.867)
 bone(U,A,E,T);bone(F,E,D,U);bone(W,D,(s*.404,-.064,.771),F)
 glove=idx in [0,3];skin='Ink' if glove else 'Skin'
 path=[(.11,0,1.391,.019),(.176,0,1.351,.078),(.211,0,1.32,.079),(.24,.002,1.25,.076),(.257,.003,1.205,.071),(.288,.01,1.14,.065),(.297,.012,1.103,.074),(.301,.007,1.076,.062),(.323,-.009,1.031,.068),(.353,-.028,.951,.06),(.367,-.04,.914,.057),(.373,-.045,.879,.046)]
 B=[T,mix(T,U,.72),U,U,U,mix(U,F,.11),mix(U,F,.5),mix(U,F,.84),F,F,F,F]
 def sleeve(group,c,p,b,r,off=0):tube(group,c,b,[(s*x,y-off*d,z) for x,y,z,d in p],[d*r for x,y,z,d in p],16 if not off else 6)
 sleeve('Base','Skin',path+[(.381,-.05,.846,.041)],B+[W],.64)
 sleeve('Tee','Shirt',path[:5],B,.91)
 sleeve('Tee','Shirt',path[4:5]+[(.26,0,1.2,.043)],[U,U],.92)
 stop=5 if idx==4 else len(path)
 sleeve('Outer','Accent',path[:stop],B[:stop],1.08)
 sleeve('Outer','Cream',path[2:stop],B[2:stop],.19,1.04)
 sleeve('Outer','Ink',path[3:5],B[3:5],1.105)
 sleeve('Outer','Band',path[stop-2:stop],B[stop-2:stop],1.124)
 tube('Palm',skin,W,[D,(s*.385,-.053,.843),(s*.394,-.059,.791),(s*.398,-.064,.771)],[.031,.042,.047,.034],12,.57)
 ball('Palm',skin,W,(s*.396,-.061,.792),(.024,.046,.029))
 hoop('Wrist','Steel' if idx!=3 else 'Ink',W,(s*.382,-.05,.851),(.028,0,.008*s),(0,.04,0),.004)
 for i,n in enumerate(['Index','Middle','Ring','Little','Thumb']):
  y=-.095+.022*i;l=[.083,.092,.084,.066,.061][i]
  start=V((s*.397,y,.781));direction=V((.19*s,(i-1.6)*.062,-1))
  if i==4:start=V((s*.381,-.08,.832));direction=V((-.35*s,-.78,-.69))
  p=[start+direction*l*t+V((-s*.031*t*t,0,0)) for t in (0,.45,.76,1)]
  prev=W
  for j in range(3):
   name=n+str(j+1)+suf;bone(name,p[j],p[j+1],prev);prev=name
   c=skin if j==0 else 'Skin';r=(.013 if i==4 else .0115)-.0013*j
   tube('Digits',c,name,[p[j],p[j+1]],[r,r*.92],8)
   ball('Digits',c,name,p[j],(r,r,r),8,5)
   if j==2:ball('Digits',c,name,p[3],(r*.93,)*3,8,5)
   if i in [1,2] and j==1 and idx!=4:hoop('Rings','Steel',name,(p[1]+p[2])*.5,(.011,0,0),(0,.011,0),.002,9,4)
def legs(s,suf):
 A='Thigh'+suf;B='Shin'+suf;D='Foot'+suf
 bone(A,(s*.089,0,.919),(s*.112,-.026,.498),P);bone(B,bones[A][1],(s*.138,0,.12),A);bone(D,bones[B][1],(s*.144,-.16,.061),B)
 def row(z,r):return (s*(.144-.061*z),-.026*max(0,1-abs(z-.49)*2),z,r,r*1.09)
 def wt(z):return mix(B,A,min(1,max(0,(z-.443)/.114))) if z<.84 else mix(A,P,min(1,(z-.84)*8))
 def pant(g,c,L,f=.0):loft(g,c,[wt(z) for z,r in L],[row(z,r) for z,r in L],16,f)
 L=[(.089,.111),(.115,.121),(.148,.116),(.19,.121),(.209,.106),(.286,.101),(.385,.106),(.438,.102),(.472,.113),(.496,.102),(.526,.11),(.599,.103),(.75,.109),(.88,.108),(.97,.086)]
 if idx in (1,2,3):
  pant('Leg','Ink' if idx==3 else 'Skin',[(.09,.038),(.21,.042),(.348,.061),(.49,.056),(.6,.069),(.81,.091),(.94,.085)])
  pant('Socks','Cream' if idx!=3 else 'Band',[( .114,.052),(.28,.061),(.34,.065)])
  if idx!=3:pant('Shorts','Denim',[(.437 if idx==2 else .702,.107),(.75,.105),(.889,.108),(.966,.083)],.036)
 else:
  L=[(z,r*(.79 if idx==4 else 1)) for z,r in L];pant('Jeans','Denim',L,.044)
  pant('Hem','Ink',[(L[0][0],L[0][1]*1.02),(.12,L[1][1]*1.04)])
  tube('Seam','Ink',[wt(z) for z,r in L],[(s*(row(z,r)[0]*s+r),0,z) for z,r in L],.003)
 x=s*.139
 if idx in (1,3):
  pant('Boot','Ink',[(.08,.074),(.18,.06),(.22,.066),(.255,.063),(.321,.073)],.03)
  for z in [.183,.235,.302]:pant('Boot','Accent',[(z,.072),(z+.017,.073)])
 loft('Sole','Cream' if idx!=3 else 'Ink',D,[(x,-.056,z,w,h) for z,w,h in [(0,.001,.002),(.004,.072,.147),(.035,.076,.151),(.045,.073,.149),(.046,.01,.012)]],20,power=.69)
 loft('Shoe','Ink' if idx==3 else 'Accent',D,[(x,y,z,w,h) for z,y,w,h in [(.036,-.056,.073,.146),(.073,-.056,.071,.144),(.09,-.044,.067,.13),(.127,-.002,.064,.085),(.158,0,.058,.067),(.16,0,.01,.02)]],20,power=.76)
 for i in range(5):
  tube('Lace','Cream',D,[(x+j*.037,-.154+.016*i+.008*abs(j),.102+.007*i-.008*abs(j)) for j in [-1,0,1]],.0036,6)


def outfit():
 girl=idx in (1,3);w=.132 if girl else .165
 def weight(z):return mix(P,T,min(1,max(0,(z-.971)/.275)))
 def torso(g,c,L,gap=0):loft(g,c,[weight(z) for z,r,d,*_ in L],[(0,0,*p) for p in L],32,.008,gap)
 torso('Waist','Denim',[(.834,.09,.072),(.905,.18,.118),(.985,w,.096)])
 torso('Belt','Ink',[(.955,w+.012,.106),(.991,w+.009,.109)])
 torso('Tee','Shirt',[(.962,w+.015,.114),(.986,w+.023,.119),(1.012,w+.018,.12),(1.104,w-.008,.099),(1.21,w+.003,.105),(1.286,w+.02,.125),(1.374,w+.032,.104),(1.412,.128,.087),(1.44,.069,.064)])
 torso('Collar','Band',[(1.419, .114,.086),(1.442,.073,.067)])
 if idx==3:
  loft('Skirt','Denim',P,[(0,0,z,r,r*.755) for z,r in [(.646,.248),(.682,.241),(.861,.193),(.996,.145)]],48,.062)
  torso('Lace','Cream',[(.64,.249,.188),(.661,.248,.187)])
  loft('Choker','Ink','Neck',[(0,.014,1.496,.06,.053),(0,.014,1.518,.058,.053)])
 if idx==4:
  for s in [-1,1]:
   tube('Outer','Cream',T,[(s*.088,-.077,1.424),(s*.042,-.129,1.36),(s*.004,-.145,1.316)],[.012,.022,.002],6)
  for i in range(5):ball('Outer','Cream',T if i<2 else P,(0,-.148,1.29-.058*i),(.006,.004,.006),8,5)
 if idx==2:ball('Outer','Band',T,(0,.103,1.361),(.162,.071,.093))
 base=[1.018,1.133,.949,1.169,.996][idx];gap=[.315,.37,.27,.49,.058][idx]
 L=[(base,w+.039,.143),(base+.031,w+.043,.14),((base+1.239)*.5,w+.026,.126),(1.24,w+.039,.139),(1.296,w+.043,.146),(1.374,w+.055,.126),(1.416,.154,.101),(1.434,.085,.08)]
 torso('Outer','Accent',L,gap)
 torso('Outer','Band',[(base,w+.042,.147),(base+.03,w+.048,.146)],gap)
 if idx in (0,1,4):
  for j,c in enumerate(['Cream','Ink','Cream']):
   torso('Outer',c,[(1.206+j*.023,w+.047,.148),(1.229+j*.023,w+.047,.149)],gap)
 for s in [-1,1]:
  tube('Outer','Steel',[weight(z) for z,r,d in L],[(s*r*sin(gap),-d*cos(gap)-.005,z) for z,r,d in L],.003)
  if idx in (0,2,4):tube('Outer','Ink',weight(1.135),[(s*.155,-.082,base+.051),(s*.118,-.115,base+.156)],.008)
 if idx==0:
  torso('Outer','Accent',[(1.39,.144,.108),(1.425,.112,.104),(1.507,.133,.127)],.67)
  torso('Outer','Cream',[(1.502,.133,.127),(1.509,.134,.128)],.67)
  for s in [-1,1]:tube('Outer','Cream',T,[(s*.07,-.085,1.408),(s*.083,-.1,1.506)],.003)
 if idx in [0,4]:
  def patch(x,z):return (x,-.149*sqrt(1-(x/.215)**2)+.22*(z-1.296),z)
  for path in [[(.081,1.307),(.081,1.36),(.15,1.36),(.15,1.307),(.081,1.307)],[(.091,1.317),(.091,1.35),(.109,1.35),(.109,1.317),(.091,1.317)],[(.118,1.35),(.139,1.35),(.124,1.317)]]:
   tube('Outer','Cream',T,[patch(x,z) for x,z in path],.0022 if len(path)==5 and path[0][0]==.081 else .0037,6)
  if idx==4:ball('Outer','Cream',T,(-.104,-.133,1.328),(.041,.006,.021))
 if idx==2:
  for s in (-1,1):
   tube('Outer','Cream',T,[(s*.064,-.09,1.421),(s*.069,-.15,1.31),(s*.076,-.158,1.208+s*.017)],.003)
 if idx in (0,2,3):
  for i in range(31):
   t=i/30
   hoop('Chain','Steel',P,(.096+.119*sin(t*2),-.111+.166*t,.978-.181*sin(pi*t)),(.006*cos(i*1.57),.006*sin(i*1.57),0),(0,0,.0105),.002,8,4)
 if girl:
  for i in range(2):
   tube('Pendant','Steel',T,[(s*.077,-.078,1.427) for s in [-1]]+[(0,-.147,1.29+.047*i),(.077,-.078,1.427)],.002)
  ball('Pendant','Steel',T,(0,-.148,1.29),(.012,.007,.018))
def gesture(rig):
 sc=bpy.context.scene;sc.render.fps=24;sc.frame_end=49
 for fr,v in [(1,0),(13,.54),(25,1),(37,.54),(49,0)]:
  for b in rig.pose.bones:
   n=b.name;right=n.endswith('.R')
   axis=(0,0,1);angle=0
   if n==H:angle=-.33
   elif n==T:angle=.11
   elif n.startswith('UpperArm'):axis=(0,1,0);angle=.51 if right else -.132
   elif n.startswith('Forearm'):axis=(1,0,0);angle=-2.18 if right else -.55
   elif n.startswith('Hand'):axis=(0,1,0);angle=-.43
   elif n[:-3] in ('Index','Middle','Ring','Little','Thumb'):
    axis=(0,1,0);angle=(-1 if right else 1)*(.41 if n.startswith('Thumb') else 1.1)*(1 if not right else .26)
   else:continue
   M=b.bone.matrix_local.to_3x3()
   b.rotation_quaternion=(M.inverted()@Matrix.Rotation(v*angle,3,axis)@M).to_quaternion()
   b.keyframe_insert('rotation_quaternion',frame=fr)
 sc.frame_set(1)
def render(name,angle,z,size,w=500,h=800,tilt=.04):
 sc=bpy.context.scene
 if not sc.camera:
  sc.render.engine='CYCLES';sc.cycles.samples=20 if name=='face' else 9;sc.cycles.max_bounces=1;sc.cycles.use_denoising=False
  sc.world=bpy.data.worlds.new('Slate');sc.world.color=(.18,.208,.24)
  sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
  for loc,p,col in [((-3,-4,4),390,(1,.84,.72)),((3,-2,2.6),135,(.72,.83,1)),((1,2,3),490,(1,.83,.71))]:
   bpy.ops.object.light_add(type='AREA',location=loc);a=bpy.context.object;a.data.energy=p;a.data.size=3;a.data.color=col;a.rotation_euler=(V((0,0,1))-a.location).to_track_quat('-Z','Y').to_euler()
  bpy.ops.object.camera_add();sc.camera=bpy.context.object
 a=sc.camera;a.data.type='ORTHO';a.data.ortho_scale=size
 d=V((sin(angle),-cos(angle),tilt));a.location=V((0,0,z))+d*4;a.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
 sc.render.resolution_x=w;sc.render.resolution_y=h;sc.render.resolution_percentage=100
 sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=94
 sc.render.filepath=str(root/'out'/(who+'-'+name+'.jpg'));bpy.ops.render.render(write_still=True)
names=['Ren','Rika','Jun','Noa','Kei']
def save():
 bpy.ops.wm.save_as_mainfile(filepath=str(root/'models'/(who+'.blend')),compress=True)
 bpy.ops.export_scene.gltf(filepath=str(root/'models'/(who+'.glb')),export_animation_mode='ACTIVE_ACTIONS',export_morph_normal=False)
def cast(name):
 global idx
 init(name);idx=names.index(name)
 def col(s):return s.split()[idx]
 skin=col('c48c6b e8ac89 b77650 e7b69f d7966c')
 mat('Skin',skin);mat('Portrait',skin,'face');mat('Shadow','965641')
 mat('Hair',col('271f25 a6311d 49302a 241e35 3d2c2c'),'hair')
 mat('Light',col('642835 e96532 75504a 583959 695349'),'hair')
 mat('Accent',col('662331 e19d42 315584 412846 157565'),'leather',0,.48)
 mat('Shirt',col('39333a f3dfc7 eac789 171622 e5e7df'),'cloth')
 mat('Denim',col('37343d 51495b 515c70 221928 403e43'),'denim')
 mat('Band',col('29232b 863528 bc6737 25202e 145448'),'rib')
 mat('Cream','e3c7a2','cloth');mat('Ink','211e24');mat('Steel','cec8bd','',.81,.29)
 bone(P,(0,0,.87),(0,0,1.06));bone(T,(0,0,1.06),(0,0,1.418),P);bone('Neck',(0,0,1.418),(0,0,1.555),T);bone(H,(0,0,1.555),(0,0,1.73),'Neck')
 head();hair();outfit()
 for s,suf in [(-1,'.R'),(1,'.L')]:arms(s,suf);legs(s,suf)
 rig=build();gesture(rig);save()
 render('face',.26,1.629,.488,570,570)
 render('front',0,.92,1.97)
 render('side',1.571,.92,1.97)
 render('back',pi,.92,1.97)
 bpy.context.scene.frame_set(25)
 bpy.data.objects['Face • Portrait'].data.shape_keys.key_blocks['smirk'].value=.8
 render('pose',-.57,.92,2.08,670)
 for ob in rig.children:ob.hide_render=ob.name.split(' •')[0] in ['Outer','Fringe','Hat']
 render('alt',.32,.92,1.97)
if __name__=='__main__':
 for name in sys.argv[sys.argv.index('--')+1:]:cast(name)

