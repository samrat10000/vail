from pathlib import Path
exec(Path('forge.py').read_text().split('for n,c,l in ')[0])
p=start('Thread');cord(p,0,.6);save('Thread')
p=start('Key')
ring(p,G,(0,.56,0),(.25,.25),.049);sun(p,0,.56,0,.18,G)
rod(p,G,(0,.33,0),(0,-.73,0),.057)
for j in range(3):box(p,G,(.08,-.42-.12*j,0),(.21 if j==1 else .32,.08,.13))
save('Key')
p=start('Cuff')
surface(p,'Iron',S,lambda s,t:V(.72*cos(2*pi*s),.59*t,.72*sin(2*pi*s)),48,4)
for y in [0,.59]:ring(p,B,(0,y,0),(.72,.72),.07,2)
for i in range(16):ell(p,G,(.72*cos(i*pi/8),.32,.72*sin(i*pi/8)),(.047,)*3)
box(p,B,(0,.29,.725),(.43,.49,.14));sun(p,0,.3,.82,.185,G)
for i in range(10):ring(p,S,(1.03+i*.52,.26,0),(.36,.185) if not i%2 else (.185,.36),.068,2 if i%2 else 0)
save('Cuff')
p=start('Signet');ring(p,G,(0,0,0),(.51,.51),.12)
box(p,G,(0,.54,0),(.69,.18,.69));box(p,B,(0,.645,0),(.58,.056,.58))
for i in range(12):rod(p,G,(0,.682,0),(.25*cos(i*pi/6),.682,.25*sin(i*pi/6)))
save('Signet')
for name in ['Spear','Blade']:
 p=start(name);blade=name=='Blade'
 rod(p,B,(0,-2,0),(0,1,0),.11 if blade else .06)
 for j in range(12):ring(p,G,(0,.72-j*.23,0),(.1,.1),.018,2)
 for s in [-1,1]:
  spike(p,G,(0,.76,0),(s*(.84 if blade else .26),1.03,0),.13)
  spike(p,F if blade else S,(s*(.16 if blade else .062),.94,0),(0,4.75 if blade else 2.15,0),.33 if blade else .126)
 sun(p,0,.82,.2,.23,G);save(name)
p=start('Heart')
for k in range(3):ring(p,G,(0,0,0),(.67,.67),.045,k)
sun(p,0,0,0,.91,C);ell(p,C,(0,0,0),(.33,)*3)
for i in range(16):ell(p,S,(.66*cos(i*pi/8),.66*sin(i*pi/8),.042),(.05,)*3)
save('Heart')
p=start('Rift')
for j in range(5):
 tube(p,F if j<3 else B,[V((1.42+j*.09)*cos(a)+.08*sin(19*a+j),3.4*sin(a)+.11*cos(21*a),.17*sin(33*a+j)) for a in np.linspace(0,2*pi,180)],.049)
for i in range(44):
 a=i*2.4;x=cos(a);y=sin(a)
 spike(p,B,(2*x,3.53*y,0),((2.14+i%4*.15)*x,(3.73+i%3*.25)*y,.25),.11)
save('Rift')
p=start('Hound')
bone=mat('Porcelain','d5c9ad')
box(p,B,(0,1.45,0),(1.46,1.22,2.89),'Body',.24)
for j in range(7):
 box(p,bone,(0,1.97,j*.41-1.29),(1.66,.37,.292),'Rib')
 spike(p,B,(0,2,j*.41-1.29),(0,2.6,j*.41-1.6),.19)
for s in [-1,1]:
 for z in [-1,1]:
  box(p,B,(s*.74,.89,z),(.53,1.7,.63));box(p,bone,(s*.74,.25,z+.16),(.61,.4,.97))
  for a in [-.16,0,.16]:spike(p,B,(s*.74+a,.29,z+.57),(s*.74+a,.06,z+.94),.09)
 spike(p,bone,(s*.42,1.91,1.83),(s*.78,2.78,1.16),.24)
box(p,bone,(0,1.61,1.81),(1.24,1.04,1.31),'Skull',.22)
box(p,B,(0,1.25,2.42),(.94,.57,.75),'Jaw')
rod(p,F,(-.47,1.42,2.81),(.47,1.42,2.81),.047)
for j in range(7):spike(p,bone,(j*.14-.42,1.37,2.8),(j*.14-.42,1.08,2.83),.069)
save('Hound')
for name in ['Kitchen','Bridge','Chamber','Metro','Vault','Street']:
 p=start(name);stone=mat('Slate','424452');glass=mat('Dusk','345571');cream=mat('Plaster','d5bf96')
 box(p,stone,(0,-.2,0),(10,.38,12))
 for i in range(11):rod(p,S,(-5,.01,i-5),(5,.01,i-5),.015)
 if name=='Kitchen':
  box(p,cream,(0,2.8,-5),(10,5.6,.29));box(p,glass,(0,3,-4.8),(4,3,.13))
  for x in [-2,0,2]:box(p,T,(x,3,-4.68),(.09,3.2,.12))
  for s in [-1,1]:
   box(p,T,(s*3.5,1,-4),(2.83,2,1.6));box(p,cream,(s*3.5,2,-4),(2.94,.16,1.76))
   box(p,T,(s*2.76,.86,0),(1.12,.21,1.4));box(p,T,(s*3.24,1.2,0),(.18,2.4,1.4))
   for j in range(10):ell(p,F,(s*2.25,4.7-j*.31,-4.53),(.13,)*3)
  box(p,T,(0,1.52,0),(4.4,.23,2.8))
  for x in [-1.76,1.76]:
   for z in [-1,1]:box(p,T,(x,.76,z),(.22,1.52,.22))
   ring(p,cream,(x*.76,1.68,0),(.51,.51),.05,2)
 elif name=='Metro':
  box(p,G,(0,1.94,0),(3.8,3.35,10),'Car',.22)
  box(p,glass,(0,2.38,5),(3.42,1.58,.1))
  for s in [-1,1]:
   ell(p,F,(s*1.25,1.1,5.09),(.23,.23,.07))
   for j in range(8):box(p,glass,(s*1.91,2.32,j*1.2-4.2),(.08,1.4,.96))
   rod(p,S,(s*1.3,.1,-6),(s*1.3,.1,6),.09)
 else:
  for s in [-1,1]:
   for z in [-5,-2,1,4]:
    x=s*4.26
    if name=='Street':
     box(p,stone,(x,3,z),(2,6,2.95))
     for a in range(4):box(p,F,(s*3.24,a*1.37+1,z),(.05,.68,1.73))
    elif name=='Vault':
     box(p,B,(x,2,z),(1.36,4,2.44))
     for a in range(3):
      for b in [-.6,.6]:ell(p,C,(s*3.56,.76+a*1.26,z+b),(.26,)*3)
    else:
     height=9 if name=='Chamber' else 2
     box(p,stone,(x,height/2,z),(.72,height,.72))
     for a in [.22,height-.32]:box(p,G,(x,a,z),(.87,.17,.87))
     if name=='Chamber':rod(p,S,(x,6,z),(s*.8,3,0),.057)
     else:ell(p,F,(x,2.26,z),(.19,.4,.19))
   if name=='Bridge':rod(p,G,(s*4.26,1.4,-6),(s*4.26,1.4,6),.09)
  if name=='Chamber':
   for r in [2.1,2.34,3]:ring(p,C,(0,.08,0),(r,r),.035,2)
   box(p,B,(0,.51,0),(2.46,1,4.16))
 save(name)

