exec(open('film/studio.py').read())
exec(open('film/detail.py').read())
exec(open('film/hardware.py').read())
exec(open('film/cloth.py').read())
H=Matrix.Identity(4)
S.view_settings.exposure=-.64
skin=mat('Caramel',(.81,.545,.39));ink=mat('Lashes',(.042,.022,.024))
white=mat('Porcelain',(.96,.9,.89),.32);sole=mat('Rubber',(.66,.58,.58))
jean=mat('Carbon denim',(.16,)*3);seam=mat('Top stitch',(.32,.286,.26))
fabric(jean,'wardrobe/Charcoal','denim');fabric(grey,'wardrobe/Ivory','flax');fabric(black,'cotton','cotton')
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
slot('Top')
trunk('Tank',black,[(2.68,.86,.621,.12),(2.71,.88,.623,.12),(2.96,.789,.605,.13),(3.35,1.063,.701,.14),(3.62,1.115,.715,.13),(3.66,1.1,.713,.13)])
for s in [-1,1]:
 box('Strap',(s*.427,0,3.813),(.101,.68,.32),black,w=.045)
 slot('Arms')
 u=str(s);j='shoulder'+u
 loft('Arm',j,skin,[(3.03,s*.833,-.018,.381,.411,.09),(3.83,s*.701,0,.407,.554,.08),(3.918,s*.7,0,.38,.505,.08),(3.945,s*.7,0,.303,.445,.07)])
 loft('Forearm','elbow'+u,skin,[(z,s*x,-.034,.365,.388,.076) for z,x in [(2.23,1.18),(2.86,.926),(3.06,.84)]])
 box('Wrist',(s*1.246,-.05,2.19),(.38,.424,.39),skin,'elbow'+u,.063,(0,-s*23,0))
 slot('Sleeves')
 loft('Bell',j,grey,[(z,s*x,-.035,w,w+.025,.103) for z,x,w in [(2.15,1.213,.56),(2.18,1.213,.625),(2.23,1.192,.64),(2.27,1.17,.607),(2.36,1.14,.626),(2.84,.924,.5),(2.98,.869,.498),(3.04,.862,.552),(3.11,.84,.5),(3.145,.837,.566),(3.22,.82,.545),(3.24,.82,.495),(3.36,.813,.496),(3.38,.811,.47)]])
 slot('Denim')
 j='thigh'+u
 loft('Wide',j,jean,[(z,s*x,0,w,d,.092) for z,x,w,d in [(.135,.359,.687,.739),(.17,.36,.728,.78),(.235,.36,.73,.802),(.28,.36,.689,.755),(.39,.36,.721,.77),(1.19,.353,.68,.735),(1.31,.35,.675,.731),(1.55,.352,.68,.722),(1.83,.343,.666,.715),(2.12,.32,.637,.695),(2.39,.296,.588,.687),(2.587,.261,.519,.654)]])
 slot('Sneakers')
 j='ankle'+u
 for z,w,d,a,h in [(.073,.651,.968,white,.146),(.155,.642,.956,sole,.04),(.209,.62,.925,white,.15)]:
  box('Sneaker',(s*.36,-.133,z),(w,d,h),a,j,.068)
 slot('Top')
slot('Denim')
trunk('Belt',jean,[(2.462,1.113,.719,.089),(2.58,1.084,.7,.086)])
slot('Hair')
mocha=mat('Mocha',(.124,.061,.042),.43)
ball('Roots',(0,.07,4.974),(.67,.565,.545),mocha,n=48)
ball('Back',(0,.32,4.716),(.565,.325,.57),mocha,n=48)
slot('Bun')
ball('Knot',(-.1,.284,5.46),(.447,.45,.401),mocha,n=40)
slot('Expression 0')
for s in [-1,1]:
 pipe('Smile eyes',lambda t:(s*(.102+.283*t),-.491,4.534+.041*sin(t*pi)),.031,ink)
pipe('Smile',lambda t:(.117*(t-.5),-.494,4.285-.018*sin(t*pi)),.006,ink)
slot('Brows')
exec(open('film/locks_g.py').read())
exec(open('film/acc_g.py').read())
exec(open('film/denim_g.py').read())
exec(open('film/rig_g.py').read())
exec(open('film/jaw_options_g.py').read())
exec(open('film/deliver_g.py').read());deliver()
