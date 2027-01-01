def star(p,r,a,j='chest',axis=0):
 pts=[]
 for k in range(10):
  q=k*pi/5;v=r*(.466 if k%2 else 1)
  pts.append(V(p)+V((v*sin(q) if not axis else 0,v*sin(q)*axis,v*cos(q))))
 o=mesh('Star',pts,[list(range(10))],a,j)
 o.modifiers.new('Cast','SOLIDIFY').thickness=.012
 m=o.modifiers.new('Polish','BEVEL');m.width=.002;m.segments=3
slot('Headphones')
for y in [-.226,-.141]:
 pipe('Headband',lambda t:(.73*cos(pi*t),y,4.701+.905*sin(pi*t)),.043,white,N=50)
for s in [-1,1]:
 for x,r,d,a in [(.662,.284,.175,sole),(.755,.286,.135,white),(.827,.243,.039,white)]:
  b.ops.mesh.primitive_cylinder_add(vertices=56,radius=r/2,depth=d/2,location=(s*x*.5,-.05,2.349),rotation=(0,pi/2,0))
  o=b.context.object;m=o.modifiers.new('Round','BEVEL');m.width=.015;m.segments=5;o.modifiers.new('Normals','WEIGHTED_NORMAL')
  finish(o,a,'Cup','head')
 box('Slider',(s*.699,-.092,5.019),(.108,.152,.181),white,'head',.024,(0,-s*18,0))
 star((s*.851,-.098,4.696),.163,silver,'head',s)
slot('Glasses')
for s in [-1,1]:
 rot=Matrix.Rotation(radians(29*s),3,'Z')@Matrix.Rotation(radians(-32),3,'X')@Matrix.Rotation(radians(10*s),3,'Y')
 def pt(x,y,z):return V((s*.268,-.65,5.374))+rot@V((s*x,y,z))
 pipe('Oval',lambda t:pt(.224*cos(tau*t),0,.104*sin(tau*t)),.021,white,N=48,axis=rot@V((0,1,0)))
 grid('Tint',lambda t,v:pt(.222*sin(pi*t)*cos(tau*v),.027*cos(pi*t),.104*sin(pi*t)*sin(tau*v)),14,36,lens)
 line('Temple',[pt(.219,0,0),(s*.623,-.19,5.226),(s*.664,.043,5.053)],.018,white)
rod((-.103,-.744,5.421),(.103,-.744,5.421),.018,white)
slot('Chest star');star((0,-.375,3.499),.081,silver)
slot('Chain')
line('Necklace',[(-.136,.078,3.99),(-.219,-.314,3.971),(-.199,-.38,3.908),(0,-.386,3.774),(.199,-.38,3.908),(.219,-.314,3.971),(.136,.078,3.99)],.006,silver,'chest')
for s in [-1,1]:
 for z in [3.758,3.715]:
  ball('Butterfly',(s*.03,-.39,z),(.036,.013,.026 if z>3.74 else .021),silver,'chest')
slot('Bag')
bag=mat('Lambskin',(.097,.074,.083),.39)
box('Purse',(.678,-.456,2.616),(.394,.303,.556),bag,w=.075)
line('Strap',[(.709,-.562,2.916),(.602,-.466,3.458),(.457,-.371,3.923),(.46,.25,3.986),(.611,.348,3.57),(.695,.33,2.925),(.699,-.312,2.793)],.05,bag,'chest',axis=(1,0,0))
for x,z,r in [(.673,3.01,.089),(.676,2.89,.039)]:
 pipe('Buckle',lambda t:(x+r*cos(t*tau),-.577,z+r*sin(t*tau)),.014,silver,'chest')
rod((.766,-.616,2.814),(.821,-.627,2.637),.007,silver,'chest')
star((.821,-.63,2.607),.073,silver)
slot('Extras')
