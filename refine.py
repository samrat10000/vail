from pathlib import Path
exec(Path('craft.py').read_text())
def rig():
 r=begin('Root');t=node('Torso',r,(0,3,0));h=node('Head',t,(0,1,0))
 return r,t,h,[(s,node('Arm_'+k,t,(s*1.522,.924,0)),node('Leg_'+k,r,(s*.511,2,0))) for s,k in [(-1,'L'),(1,'R')]]
def regent():
 root,t,h,pairs=rig()
 rock=weave('hood',[39,35,42],129,.44)
 cloak=weave('sleeve',[51,32,38],19)
 bevel(t,rock,(0,0,0),(2,2,1))
 # Fractured helm, scorched inlay, tall asymmetric pointed crown.
 surface(h,'Basalt mask',rock,lambda u,v:V((.71+.14*v)*sin(u*pi*2),.04+1.28*v,(.71+.14*v)*cos(u*pi*2)),48,12)
 ell(h,void,(0,1.2,0),(.82,.17,.82))
 for j in range(12):
  a=j*pi/6;x=sin(a);z=cos(a)
  height=[.78,.5,1.14,.61][j%4]
  shell(h,iron,[(x*.83,1.02,z*.83),(x*.94,1.31,z*.94),(x*1.07,1.31+height,z*1.07)],[.244,.195,.008],5)
  stroke(h,F,[(x*1.07,1.03,z*1.07),(x*1.131,1.32,z*1.131),(x*1.07,1.31+height,z*1.07)],.018)
 for i,m in enumerate([G,F,amber]):
  ring(h,m,(0,.96+i*.06,0),(.99,.99),.038,2)
 for s,a,l in pairs:
  plate(h,B,[(0,.98,.88),(s*.74,.96,.52),(s*.58,.16,.54),(s*.14,-.05,.79),(0,.19,.89)],.09,.1)
  fracture(h,[(s*.44,.94,.767),(s*.28,.71,.895),(s*.35,.52,.872),(s*.14,.21,.835)])
  stroke(h,amber,[(s*.17,.53,.924),(s*.55,.659,.75)],.024)
  bevel(a,rock,(0,-.98,0),(1,1.98,1))
  bevel(l,rock,(0,-1,0),(.995,2,1))
  for j in range(3):
   y=.91-j*.22
   plate(t,iron,[(s*.13,y,.58),(s*.95,y+.11,.57),(s*.89,y-.18,.62),(s*.52,y-.33,.67)],.08,.11)
   bevel(a,iron,(0,.038-.148*j,0),(1.14+.063*j,.16,1.21+.049*j))
   for k in [-1,1]:riv(a,G,(k*.41,.04-.148*j,.66+j*.023))
   spike(a,B,(s*(.48-.28*j),.06,.14),(s*(1.01-.36*j),.69+.18*j,.19),.188)
  for j in range(4):
   y=-.34-j*.36
   plate(l,iron if j%2 else B,[(-.46,y,.52),(.46,y,.52),(.42,y-.31,.55),(0,y-.42,.63),(-.44,y-.32,.56)],.1,.062)
   stroke(l,G,[(-.44,y,.536),(0,y-.06,.62),(.44,y,.536)],.012)
  for y in [-1.23,-1.7]:bevel(a,G,(0,y,0),(1.035,.086,1.035))
  bevel(l,iron,(0,-1.84,.06),(.998,.31,1.16))
  fracture(a,[(s*.26,-.4,.523),(s*.07,-.72,.526),(s*.24,-.95,.522),(-s*.24,-1.45,.524),(-s*.14,-1.78,.52)])
  chain(t,G,lambda u:V(s*(.35+.74*u),.56+.27*u-.58*sin(pi*u),.83-.1*u),11,.07)
  for j in range(3):
   y=-.34-j*.21
   stroke(t,G,[(s*.93,y+.12,.55),(s*.34,y,.62),(0,y-.12,.63)],.025)
 core(t,(0,.13,.861),.302)
 cape=node('Mantle',t,(0,.91,-.46))
 def fold(u,v):
  return V((u-.5)*(2.3+1.3*v)+.46*v*v,-v*(3.53-.28*sin(8*u)**2-.22*sin(21*u)**8),-.14-.85*v+.104*sin(38*u+v*2))
 surface(cape,'Torn wool',cloak,fold,82,18)
 for u in [.018,.043,.956,.982]:stroke(cape,G,[fold(u,v) for v in np.linspace(0,1,18)],.013)
 finish('Regent')
# Fringe, temple and nape lengths, followed by the sweep of each cut.
haircuts = {
 'Before': (1.65, 2.49, 2.76, .78),
 'Mira': (1.61, 3.06, 3.05, .20),
 'Elara': (1.91, 3.0, 2.84, -.57),
 'Ishan': (2.06, 2.24, 2.43, .93),
 'Aurelius': (1.82, 2.27, 2.71, -.83),
}


def sculpt_hair(head, name, colors):
 fringe, temple, nape, sweep = haircuts[name]
 base, shadow, mid, highlight = [
  mat('Hair ' + layer, color, 0, roughness)
  for layer, color, roughness in zip(
   ('foundation', 'shadow', 'body', 'highlight'), colors, (.68, .65, .6, .57))
 ]

 def hairline(a):
  front = max(0, cos(a))
  back = max(0, -cos(a))
  return (temple + (fringe-temple)*front**2 + (nape-temple)*back
          + .065*sin(a)*front + .025*sin(7*a))

 def contour(a, t, lift=0):
  # The cylindrical sides wrap the block head beneath the rounded crown.
  radius = sin(min(t, pi/2)) * (.816 - .062*max(0, t-1.72))
  height = .94 + .718*cos(min(t, pi))
  if name == 'Before':
   height += .082*sin(3*a+.45)*sin(min(t, pi))*max(0, cos(t))
  height -= .56*max(0, t-2.75)
  return V((radius+lift)*sin(a), height+lift*cos(min(t, pi/2)),
           (radius+lift)*.982*cos(a))

 surface(head, 'Continuous hair foundation', base,
         lambda u,v: contour(2*pi*u, .001+v*(hairline(2*pi*u)-.001)),
         72, 24)

 # Broad rolling locks follow the scalp. Rounded ridges taper down into the
 # preceding row, with the tips carrying the silhouette at the hairline.
 layers = [(16, .78, 1, .081), (13, .46, .8, .108), (10, .19, .59, .109),
           (7, .025, .34, .093)]
 if name == 'Mira':
  layers = [(24, .18, 1, .042), (14, .035, .43, .038)]
 for row, (count, start, length, volume) in enumerate(layers):
  for i in range(count):
   angle = 2*pi*(i+.39*row)/count
   if row == 0:
    end = hairline(angle) + (.041 if name == 'Mira' else .19+.075*sin(i*4.7))
   else:
    end = hairline(angle)*length + .11*sin(2.38*i+row)
   width = pi/count*(1.53+.18*cos(i*3.2))
   turn = sweep*(.82+.24*sin(i*2.9))
   material = (mid, mid, shadow, mid, highlight, mid)[(i+2*row)%6]

   def lock_surface(u, v):
    edge = (2*u-1)
    tip_amount = .24 if name == 'Mira' else .70
    breadth = .78 + .36*sin(pi*v) - tip_amount*v**3
    a = angle + turn*(v-1) + width*breadth*edge
    t = start + (end-start)*v - .08*edge*edge*v
    ridge = max(0, 1-edge*edge)**1.25
    strands = 1 - .21*sin(3*pi*u+.85*v)**2
    lift = (.024 + volume*ridge*strands*(.40+.60*sin(pi*v))
            + .020*v**4)
    if name == 'Before' and row in (2, 3):
     lift += (.04+.10*max(0, sin(2.4*i+row))**3)*ridge*v**4
    elif name == 'Ishan' and row > 0:
     lift += .029*ridge*v**4
    return contour(a, t, lift)

   surface(head, 'Swept hair lock', material, lock_surface, 10, 14)


def person(name,col,hair):
 r,t,h,pairs=rig()
 girl=name=='Mira';king=name=='Aurelius';doc=name=='Elara';guard=name in ['Sentinel','Ishan'];worker=name=='Before'
 skin=mat('Skin','d79d75' if not king else 'c38e72')
 coat=weave('knit' if girl else 'tunic',col,17)
 arms=weave('knit' if girl else 'sleeve',col,35)
 trim=mat('Binding','ad6719' if girl else 'b7bfca' if doc else '22222c')
 legmat=weave('denim',[65,78,96] if girl or worker else [34,41,55],56)
 detail=gilt if guard or king else ivory if girl else S
 stitch=G if guard or girl else ash
 bevel(t,coat,(0,0,0),(2,2,1))
 for s,a,l in pairs:
  bevel(l,legmat,(0,-.922,0),(.986,1.84,.99))
  bevel(l,trim,(0,-1.83,.042),(.996,.32,1.104))
  bevel(l,B,(0,-1.966,.046),(1,.087,1.117))
  for i in range(3):rod(l,ash,(-.24,-1.73-i*.06,.604),(.24,-1.73-i*.06,.604),.008)
  stroke(l,stitch,[(s*.37,-.1,.505),(s*.23,-.34,.506),(s*.03,-.41,.506)],.013)
  bevel(a,arms,(0,-.846,0),(1,1.82,1))
  bevel(a,skin if name!='Sentinel' else B,(0,-1.853,0),(.93,.27,.937))
  bevel(a,trim,(0,-1.668,0),(1.016,.19,1.015))
  for j in range(3):
   riv(a,detail,(s*.34,-1.62+j*.083,.52),.029)
  if guard or king:
   for j in range(2):bevel(a,G,(0,-1.52+j*.083,0),(1.02,.036,1.015))
  if guard:
   bevel(a,B,(0,-.03,0),(1.057,.21,1.077))
   bevel(a,G,(0,.052,0),(1.069,.044,1.086))
   crest(a,G,0,-.46,.52,.245)
   for j in range(3):
    y=-.87-j*.095
    stroke(a,G,[(-.23,y+.1,.512),(0,y,.519),(.23,y+.1,.512)],.022)
  if worker and s<0:
   cord(a,-1.748,.58)
  if king and s>0:
   bevel(a,G,(0,-1.839,.494),(.356,.29,.08))
   bevel(a,void,(0,-1.839,.544),(.288,.225,.044));crest(a,gilt,0,-1.84,.578,.103)
  if not girl:
   bevel(t,coat,(s*.619,-.476,.534),(.601,.35,.057))
   rod(t,trim,(s*.32,-.36,.571),(s*.92,-.36,.571),.024)
   if not worker:riv(t,detail,(s*.6,-.427,.58),.031)
 if girl:
  for y in [-.9,-.81]:bevel(t,trim,(0,y,0),(2.01,.042,1.01))
  for j in range(5):
   for s in [-1,1]:
    x=s*(.12+j*.181)
    stroke(t,trim,[(x+.039*sin(v*26),v,.51) for v in np.linspace(-.73,.93,44)],.009)
  for j in range(3):ring(t,coat,(0,.98+.055*j,0),(.86-.016*j,.69),.086,2)
 if worker:
  for j in range(2):ring(t,coat,(0,.953+.086*j,-.083),(.935,.761),.119,2)
  bevel(t,void,(0,-.01,.52),(.097,1.92,.059))
  for j in range(40):
   y=.89-j*.045
   rod(t,S,(-.031,y,.558),(.031,y,.558),.01)
  ring(t,S,(0,.64,.578),(.043,.086),.014)
  for s in [-1,1]:
   stroke(t,trim,[(s*.44,.92,.58),(s*.31,.77,.619),(s*.34,.275,.589)],.022)
   rod(t,S,(s*.34,.275,.589),(s*.34,.19,.589),.024)
  bevel(t,B,(.663,.36,.52),(.403,.225,.07))
  for j in range(3):rod(t,S,(.54,.42-j*.06,.568),(.75,.42-j*.06,.568))
 if king or doc or guard:
  shirt=mat('Inner','2b5955' if doc else 'eee2d5' if king else '191f2a')
  plate(t,shirt,[(-.59,.99,.525),(.59,.99,.525),(0,-.04,.53)],.014,0)
  if king:
   plate(t,mat('Burgundy','711c2d'),[(-.145,.98,.586),(.145,.98,.586),(.069,.75,.6),(.11,.23,.601),(0,.1,.6),(-.11,.23,.601),(-.069,.75,.6)],.025,.039)
   chain(t,G,lambda u:V(.43+.47*u,.44-.22*sin(pi*u),.647),12,.026)
  for s in [-1,1]:
   pts=[(s*.48,1.018,.565),(s*.916,.82,.561),(s*.64,.691,.57),(s*.751,.583,.56),(s*.031,-.084,.581)]
   plate(t,trim,pts,.04,.037);stroke(t,stitch,pts,.011)
  for i in range(3):riv(t,detail,(0,-.19-i*.285,.541),.045)
  if doc:
   stroke(t,B,[(-.65,.94,.67),(-.59,.52,.69),(-.47,.31,.684),(-.31,.51,.69),(-.36,.924,.67)],.036)
   stroke(t,B,[(.68,.95,.628),(.74,.52,.629),(.81,-.13,.634)],.032)
   ell(t,S,(.81,-.13,.65),(.117,.117,.044));riv(t,B,(.81,-.13,.689),.062)
   bevel(t,shirt,(.44,.18,.659),(.329,.418,.066))
   for w,v in [(.206,.054),(.054,.206)]:bevel(t,ivory,(.44,.21,.708),(w,v,.03))
   for s in [-1,1]:bevel(t,coat,(s*.554,-1.109,.44),(.862,.328,.133))
  else:
   crest(t,gilt,.634,.5,.654,.205)
   if guard:
    bevel(t,void,(0,-.82,0),(2.047,.226,1.06))
    bevel(t,G,(0,-.82,.555),(.448,.234,.065))
    bevel(t,B,(0,-.82,.601),(.374,.145,.04))
    chain(t,G,lambda u:V(-.89+.798*u,.73-.158*u-.28*sin(pi*u),.719),17,.032)
    for j in range(3):bevel(t,[G,R,S][j],(-.713+j*.14,.175,.577),(.12,.157,.06))
 surface(h,'Face',skin,lambda u,v:V(.72*sin(2*pi*u),.04+1.23*v,.717*cos(2*pi*u)),48,9)
 ell(h,skin,(0,.084,0),(.72,.12,.717))
 if name=='Sentinel':
  ell(h,void,(0,.678,0),(.78,.73,.745))
  for s in [-1,1]:
   plate(h,iron,[(0,.5,.794),(s*.71,.65,.36),(s*.52,.06,.6),(0,-.046,.789)],.08,.05)
   stroke(h,gilt,[(0,.55,.803),(s*.58,.632,.57)],.027)
  ell(h,coat,(0,1.18,0),(.95,.37,.887))
  for y in [.986,1.08]:ring(h,G,(0,y,0),(.85,.826),.024,2)
  ell(h,B,(0,.96,.555),(.836,.073,.6));crest(h,G,0,1.19,.906,.222)
 else:
  sculpt_hair(h,name,hair)
  if worker or girl:
   eyes=node('Eyelids',h,(0,.492,.0))
   brows=node('Expression',h,(0,.69,0))
   for s in [-1,1]:
    x=.262*s
    ell(eyes,void,(x,0,.667),(.063,.106 if girl else .089,.034))
    riv(eyes,ivory,(x-.017,.034,.704),.017)
    stroke(brows,void,[(s*.14,0,.716),(s*.286,.032,.668),(s*.379,.015,.616)],.021)
   mouth=node('Mouth',h,(0,.26,0));stroke(mouth,void,[(x,(1.25 if girl else .45)*x*x,.73-.75*x*x) for x in np.linspace(-.124,.124,11)],.014)
  if king:
   ring(h,G,(0,1.134,0),(.93,.935),.034,2)
   stroke(h,gilt,[(-.71,1.18,.67),(0,.919,.978),(.71,1.18,.67)],.042)
   plate(h,G,[(0,1.29,1),(.128,1.13,1),(0,.899,1),(-.128,1.13,1)],.068,.064)
   riv(h,R,(0,1.105,1.07),.061)
  if girl:
   for i in range(14):
    a=i*pi/7
    spike(h,gilt,(.606,.883,.817),(.606+.219*cos(a),.883+.219*sin(a),.822),.057)
   riv(h,T,(.606,.883,.849),.101)
 finish(name)
people={'Before':([55,56,62],('171517','1b1819','252121','2e2827')),'Mira':([231,156,37],('1b1314','201416','302023','3c2929')),'Elara':([226,225,219],('47251f','552a21','683526','784230')),'Aurelius':([33,35,46],('625c61','777174','958c8e','a49c9e')),'Sentinel':([25,33,48],[]),'Ishan':([38,43,56],('18161b','1f1d24','2c2931','37323b'))}
if __name__=='__main__':
 for n in sys.argv[1:] or ['Regent','Hound',*people]:
  if n=='Regent':regent()
  elif n=='Hound':beast()
  else:person(n,*people[n])

