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
brow=mat('Cocoa',(.215,.116,.078))
for s in [-1,1]:
 slot('Expression 0')
 for i in range(4):
  x=.3+i*.021
  rod((s*x,-.504,4.548),(s*(x+.051),-.5,4.611-.012*i),.008,ink)
 slot('Brows')
 line('Brow',[(s*.115,-.494,4.732),(s*.24,-.492,4.765),(s*.366,-.48,4.734)],.011,brow)
colors=[mat('Espresso '+str(i),(v,v*.55,v*.41),.49) for i,v in enumerate([.131,.155,.187,.214,.242])]
def lock(pts,w,idx,norm=(0,-1,0),tip=.03):
 p=spline(pts)
 def ribbon(t,v):
  d=(p(t+.001)-p(t-.001)).normalized();x=d.cross(V(norm)).normalized();y=x.cross(d)
  r=w*(.56+.48*sin(t*pi))*(1-(1-tip)*t**4)
  return p(t)+r*(x*cos(tau*v)+y*.56*sin(tau*v))
 grid('Curl',ribbon,len(pts)*5,10,colors[idx%4])
 for k in [-.14,-.32]:
  pipe('Silk',lambda t:ribbon(.02+.955*t,k+.042*sin(t*6+idx)),.0025 if w>.05 else .0013,colors[(idx+2)%5],N=32,K=5)
slot('Fringe')
ball('Part',(-.366,-.34,4.996),(.233,.18,.217),mocha,n=36)
for s in [-1,1]:
 for i in range(10):
  v=i/9
  lock([(.17,-.36,5.247),(.17+s*.191,-.512,5.096+.225*v),(s*(.372+.078*s),-.563,4.723+.368*v),(s*.51,-.438,4.52+.388*v),(s*(.627+.064*v),-.302,4.247+.43*v)],.088,i)
slot('Hair')
for i in range(36):
 a=i*tau/36;c=cos(a);d=sin(a)
 lock([(-.086,.256,5.602),(.42*c,.12+.395*d,5.423+U(-.066,.066)),(.63*c,.08+.531*d,5.1),(.675*c,.18+.54*d,4.731),(.49*c,.295+.265*d,4.147+U(-.137,.105))] if d>-.53 else [(-.086,.256,5.59),(.42*c,.12+.395*d,5.42),(.59*c,.04+.519*d,5.05)],.114,i,(c,d,0))
slot('Bun')
for i in range(23):
 a=i*tau/23
 def pt(t):
  q=a+t*.75;r=.442*sin(t)*U(.98,1.1)
  return (-.126+r*cos(q),.315+r*sin(q),5.47+.429*cos(t))
 lock([pt(t) for t in [2.65,1.94,1.32,.685,.09,-.48]],.101,i,(cos(a+.8),sin(a+.8),0))
for s in [-1,1]:
 lock([(-.08,.18,5.66),(s*.176,.1,5.916),(s*.372,.09,5.84),(s*.47,.15,5.55)],.034,1)
slot('Tendrils')
wave=[(-.54,-.24,4.815),(-.581,-.38,4.316),(-.516,-.428,4.032),(-.658,-.531,3.732),(-.791,-.511,3.427),(-.691,-.556,3.115),(-.545,-.494,2.926),(-.577,-.443,2.71)]
for i in range(12):
 a=i*tau/12
 lock([(x+(.112-.01*k)*cos(a+k*1.14),y+.075*sin(a+k*1.14),z+U(-.053,.053)*(1+k*.38)) for k,(x,y,z) in enumerate(wave)],.061,i)
for i in range(6):
 lock([(.507,-.294,4.936),(.579,-.354,4.455),(.547+U(-.06,.06),-.346,4.149),(.465,-.281,3.924),(.496,-.306,3.735+U(-.111,.111))],.049,i)

slot('Fringe')
for i in range(4):
 lock([(.176,-.531,5.156),(.096-i*.021,-.591,4.883),(-.048-i*.065,-.567,4.69),(-.285-i*.056,-.518,4.536)],.007,i)
slot('Hair')
for s in [-1,1]:
 for i in range(8):
  lock([(0,.21,5.55),(s*.56,.09,5.339),(s*U(.664,.786),.157,4.79),(s*.585,.279,4.321),(s*U(.44,.68),.276,U(3.926,4.165)),(s*U(.53,.806),.233,U(3.91,4.077))],U(.009,.041),i)
slot('Tendrils')
for i in range(5):
 lock([(x+.177*cos(k*1.66+i),y-.037,z-.055) for k,(x,y,z) in enumerate(wave)],.009,i)

slot('Hair')
for s in [-1,1]:
 for i in range(8):
  t=i/7
  lock([(s*.26,-.18,5.394),(s*.54,-.348+.21*t,5.087),(s*(.557+.055*t),-.356+.52*t,4.674),(s*.564,-.301+.54*t,4.413),(s*.506,-.215+.51*t,4.136+.124*cos(i))],.076,i,(s,-.26,0))

slot('Hair')
for i in range(28):
 a=pi*(i+.3)/28;c=cos(a);d=sin(a)
 lock([(-.061,.225,5.58),(.456*c,.153+.441*d,5.38+U(-.077,.074)),(.633*c,.188+.542*d,5.019+U(-.132,.134)),(.657*c,.216+.503*d,4.688+U(-.115,.115)),(.551*c,.244+.441*d,4.357),(.413*c,.213+.226*d,4.07+U(-.093,.13))],.096,i,(c,d,0))
