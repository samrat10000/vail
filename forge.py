"""Run from the project root. Inherit Veil's surface authoring and GLB exporter."""
from pathlib import Path
exec(Path('veil.py').read_text().split("root=node('Root')")[0])
D=Path('dist/models')
D.mkdir(exist_ok=True)
def start(name):
 global nodes,materials,views,meshes,images,access,data,G,S,B,R,F,C,T
 nodes=[];materials=[];views=[];meshes=[];images=[];access=[];data=bytearray()
 random.seed(name)
 G=mat('Burnished sun','d8a450',.64,.29);S=mat('Nickel','adb6c6',.7,.29)
 B=mat('Obsidian','191c27',.26,.35);R=mat('Vermilion','c51a2e');F=mat('Furnace','ff7637')
 C=mat('Star','67cdfd');T=mat('Walnut','713e2b')
 materials[C]['emissiveFactor']=[.09,.56,1];materials[F]['emissiveFactor']=[1,.18,.016]
 return node(name)
def rod(p,m,a,b,r=.018):tube(p,m,[V(*a),V(*b)],r)
def ring(p,m,c,r,t,plane=0):
 tube(p,m,[V(*c)+np.roll(V(r[0]*cos(a),r[1]*sin(a),0),plane) for a in np.linspace(0,2*pi,41)],t,'Link',9)
def sun(p,x,y,z,size,m):
 for i in range(8):
  a=i*pi/4
  rod(p,m,(x,y,z),(x+size*cos(a),y+size*sin(a),z),size*.064)
 ring(p,m,(x,y,z),(size*.48,size*.48),size*.07)
 ell(p,m,(x,y,z),(.23*size,)*3)
def spike(p,m,a,b,w):
 tube(p,m,[V(*a),V(*b)],[w,.004],'Point',5)
def lock(p,hair,a,b,width):
 q=V(*a);e=V(*b)
 tube(p,hair,[q*(1-t)+e*t+V(.07*sin(t*pi),.08*sin(t*pi),.1*sin(t*pi)) for t in np.linspace(0,1,9)],[width*f for f in [.46,.85,1,1,.9,.74,.56,.3,.015]],'Lock',7)
def cord(p,y,r):
 for j in range(3):
  tube(p,R,[V(r*sin(a),y+.026*sin(a*11+j*2),r*cos(a)) for a in np.linspace(0,2*pi,112)],.019)
 ell(p,G,(0,y,r),(.068,.068,.04))
 for i in [-1,1]:rod(p,R,(0,y,r),(i*.09,y-.32,r+.065),.021)
def crown(p,dark):
 for j in range(2):ring(p,G if not dark else F,(0,.92+.07*j,0),(.89,.86),.028,2)
 for i in range(12):
  a=i*pi/6;x=.86*sin(a);z=.86*cos(a)
  spike(p,B if dark else G,(x,.89,z),(x*1.15,1.12+(.64 if dark else .15)*(1+i%2*.43),z*1.15),.22 if dark else .1)
def cast(name,col,hair):
 root=start('Root')
 t=node('Torso',root,(0,3,0));h=node('Head',t,(0,1,0))
 king=name=='Aurelius';guard=name in ['Ishan','Sentinel'];monster=name=='Regent';doctor=name=='Elara';girl=name=='Mira'
 metal=F if monster else G
 skin=mat('Skin','c69071' if not monster else '18151b')
 coat=weave('knit' if girl else 'sleeve',col,76)
 jeans=weave('denim',[39,40,52] if not girl else [58,76,101],56)
 box(t,coat,(0,0,0),(2,2,1),'Jacket')
 for s,k in [(-1,'L'),(1,'R')]:
  arm=node('Arm_'+k,t,(s*1.522,.924,0));leg=node('Leg_'+k,root,(s*.511,2,0))
  box(leg,jeans,(0,-.96,0),(.992,1.91,.99),'Trouser')
  box(leg,B,(0,-1.883,.025),(1,.24,1.04),'Toe')
  box(arm,coat,(0,-.85,0),(1,1.85,1),'Sleeve')
  box(arm,skin,(0,-1.868,0),(.91,.22,.93),'Hand')
  for y in [-1.72,-1.57]:
   box(arm,metal if guard or king or monster else coat,(0,y,0),(1.012,.052,1.012),'Welt')
  if name=='Before' and s<0:cord(arm,-1.75,.592)
  if guard or monster:
   box(arm,B,(0,-.02,0),(1.08,.36,1.08),'Pauldron')
   rod(arm,metal,(-.49,-.12,.55),(.49,-.12,.55),.025)
   if monster:
    for a in [-.32,0,.32]:spike(arm,B,(a,.12,0),(a*1.45+s*.24,.84-abs(a),0),.21)
  if king or doctor or guard:
   rod(t,B,(s*.9,.99,.526),(s*.2,.18,.53),.06)
   rod(t,metal if not doctor else S,(s*.91,.99,.57),(s*.18,.19,.576),.013)
   box(t,coat,(s*.57,-.54,.522),(.58,.28,.05),'Pocket')
   rod(t,B,(s*.83,-.45,.556),(s*.32,-.45,.556),.012)
 if not girl:
  rod(t,S if name=='Before' else B,(0,.92,.52),(0,-.96,.52),.024)
  for j in range(6):ell(t,metal if guard or king else S,(.07,.32-j*.22,.54),(.038,.038,.022))
 if guard or king:
  sun(t,.6,.45,.56,.198,G)
  for i in range(3):rod(t,G,(-.72,.4-.074*i,.55),(-.37,.4-.074*i,.55),.021)
 if king or doctor:
  box(t,mat('Scrubs','205453' if doctor else 'f4ebe3'),(0,.685,.528),(.55,.62,.045))
  if king:box(t,mat('Wine','761937'),(0,.565,.573),(.167,.84,.064),'Silk tie')
  else:
   box(t,S,(.64,.34,.563),(.36,.44,.06),'Badge')
   for a in [0,1]:box(t,R,(.64,.34,.602),(.24 if a else .06,.06 if a else .24,.02))
 if girl:
  for j in range(4):rod(t,metal,(-.94,-.87+j*.04,.514),(.94,-.87+j*.04,.514),.012)
 surface(h,'Face',skin,lambda u,v:V(.72*sin(2*pi*u),.04+1.19*v,.71*cos(2*pi*u)),40,7)
 ell(h,skin,(0,.09,0),(.72,.121,.71))
 if monster:
  crown(h,True);sun(t,0,.14,.65,.42,C)
  for s in [-1,1]:
   rod(h,F,(.11*s,.52,.72),(.56*s,.59,.48),.032)
   for j in range(3):rod(t,F,(s*.95,.81-.5*j,.55),(s*.48,.44-.43*j,.57),.023)
 elif name=='Sentinel':
  ell(h,B,(0,.61,0),(.81,.76,.78));box(h,G,(0,.59,.769),(1.14,.06,.055),'Visor')
  ell(h,coat,(0,1.12,0),(.96,.29,.94));box(h,B,(0,.97,.67),(1.58,.09,.81),'Peak')
  sun(h,0,1.16,.96,.15,G)
 else:
  hairm=[mat('Hair',c) for c in hair]
  ell(h,hairm[0],(0,1,0),(.856,.65,.834))
  for j in range(34):
   a=j*2*pi/34;x=sin(a);z=cos(a)
   length=.39 if z>.62 else (-.21 if doctor or girl else .17)
   if king:length=.96 if z>.6 else .47
   lock(h,random.choice(hairm),(.31*x,1.43,.25*z),(.85*x+(.21 if king else -.055),length+random.uniform(-.15,.15),.841*z),.186)
  if girl:sun(h,.61,.95,.765,.238,G)
  if king:crown(h,False)
  if doctor:
   for s in [-1,1]:ell(h,hairm[1],(s*.706,.57,-.13),(.25,.71,.57))
 save(name)
black=['17151d','25212a','131218']
for n,c,l in [('Before',[61,62,69],black),('Mira',[228,148,30],black),('Aurelius',[34,36,45],['716e70','b3b0ad','858793']),('Elara',[224,224,219],['682e20','873e29','53281e']),('Sentinel',[26,33,47],black),('Ishan',[38,43,56],black),('Regent',[32,28,34],black)]:cast(n,c,l)

