import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from cast import *
def start(n):
 init(n)
 for m,c,f in [('Steel','c8bfae',.81),('Gunmetal','595762',.73),('Black','19181d',0),('Wine','722635',.4),('Paint','24232a',.51),('Ivory','ffddb0',.18),('Glass','363745',.59),('Blue','315584',.22),('Red','e55227',.2)]:mat(m,c,'',f,.24 if f else .76)
def rod(g,m,p,r,n=12):tube(g,m,None,p,r,n)
def oval(g,m,p,s):ball(g,m,None,p,s,24,14)
def loop(g,m,p,r,d):hoop(g,m,None,p,(r,0,0),(0,0,r),d,48,9)
def bike():
 start('Racer07')
 for s in (-1,1):
  x=.7*s;g='Front' if s>0 else 'Rear'
  loop(g,'Black',(x,0,.326),.263,.063)
  for y in [-.032,.032]:
   loop(g,'Steel',(x,y,.326),.216,.012)
   loop(g,'Gunmetal',(x,y,.326),.205,.007)
   for i in range(14):
    t=i*pi/7
    rod(g,'Steel',[(x+.046*cos(t+.61),y,.326+.046*sin(t+.61)),(x+.211*cos(t),-y,.326+.211*sin(t))],.0027,5)
  rod(g,'Gunmetal',[(x,y,.326) for y in [-.113,-.112,-.084,-.061,-.06,.06,.061,.084,.112,.113]],[.001,.022,.022,.026,.054,.054,.026,.022,.022,.001],24)
  loop(g,'Steel',(x,-.061,.326),.116,.016)
  for i in range(8):
   a=pi*i/4
   rod(g,'Gunmetal',[(x,-.06,.326),(x+.118*sin(a),-.06,.326+.118*cos(a))],.008,6)
  oval(g,'Wine',(x-.094,-.068,.402),(.04,.021,.062))
  rows=[]
  for t in np.linspace(.58 if s==1 else .15,2.52 if s==1 else 2.7,22):
   rows.append([(x+(.359-.034*j*j)*cos(t),j*.079,.326+(.359-.034*j*j)*sin(t)) for j in np.linspace(-1,1,9)])
  rings('Mudguard','Paint',rows,None,False)
  y=s*.098
  rod('Fork','Steel',[(.70,y,.326),(.58,y,.665),(.472,y,.993)],.021)
  rod('Fork','Gunmetal',[(.7,y,.314),(.61,y,.61)],.034)
  for z in (.36,.605,.79,.95):
   X=.70-(z-.326)*.34
   rod('Fork','Steel',[(X,y,z),(X-.009,y,z+.026)],.038)
  rod('Frame','Paint',[(-.7,y,.326),(-.15,y,.331),(.186,y,.326),(.42,y,.84),(-.74,y,.708),(-.118,y,.336)],.023)
  rod('Shock','Steel',[(-.655,y,.332),(-.49,y,.715)],.019)
  rod('Shock','Gunmetal',[(-.626+.107*i/120+.032*cos(i*.58),y+.032*sin(i*.58),.412+.24*i/120) for i in range(121)],.006,6)
  rod('Header','Steel',[(.116,s*.074,.566),(.243,s*.074,.526),(.257,s*.08,.399),(.217,s*.103,.25),(.133,s*.126,.218),(-.19,s*.149,.218),(-.42,s*.165,.293)],.024)
  rod('Muffler','Gunmetal',[(-.34,s*.165,.269),(-.42,s*.165,.295),(-.812,s*.165,.417),(-.839,s*.165,.424)],[.027,.047,.057,.049],24)
  rod('Muffler','Steel',[(-.792,s*.165,.411),(-.817,s*.165,.419)],.058)
  rod('Bars','Steel',[(.478,0,.983),(.448,s*.178,1.04),(.393,s*.346,1.011)],.012)
  rod('Grips','Black',[(.43,s*.223,1.034),(.391,s*.35,1.011)],.021)
  rod('Levers','Steel',[(.446,s*.196,1.035),(.488,s*.222,1.03),(.461,s*.343,1.002)],.006)
  oval('Gauge','Gunmetal',(.504,s*.048,1.023),(.048,.046,.052))
  oval('Signal','Red',(.567,s*.158,.849),(.034,.024,.024))
  rod('Step','Black',[(-.21,0,.329),(-.21,s*.23,.329)],.016)
 oval('Tank','Paint',(.125,0,.849),(.316,.178,.174))
 oval('Tank','Ivory',(.123,0,.845),(.301,.182,.071))
 oval('Tank','Wine',(.122,0,.845),(.291,.185,.061))
 oval('Cap','Steel',(.143,0,1.019),(.046,.046,.009))
 oval('Seat','Black',(-.443,0,.775),(.359,.152,.079))
 for i in range(9):oval('Seat','Black',(-.601+i*.043,0,.813),(.033,.136,.044))
 oval('Crank','Gunmetal',(-.069,0,.406),(.228,.156,.156))
 oval('Cover','Steel',(-.076,-.131,.389),(.114,.051,.111))
 for i in range(9):
  rod('Cylinder','Gunmetal',[(.014,0,.464+i*.029),(.014,0,.494+i*.029)],.129)
  rod('Fins','Steel',[(.014,0,.48+i*.029),(.014,0,.489+i*.029)],.146,16)
 oval('Lamp','Paint',(.573,0,.881),(.119,.119,.119))
 oval('Lens','Ivory',(.649,0,.881),(.056,.098,.098))
 hoop('Lamp','Steel',None,(.665,0,.881),(0,.097,0),(0,0,.097),.011,30)
 for j in range(-5,6):
  v=j*.015
  rod('Lens','Steel',[(.649+.056*sqrt(max(.0,1-(v/.098)**2))*cos(a),v,.881+sqrt(.098**2-v*v)*sin(a)) for a in np.linspace(-1.13,1.13,12)],.0016,5)
 oval('Tail','Red',(-.788,0,.747),(.04,.079,.026))
 rod('Stand','Gunmetal',[(-.119,-.09,.277),(-.23,-.292,.012)],.014)
 build();save();render('studio',.56,.534,2.42,1050,640,.21)
def helmet():
 start('Helmet07')
 oval('Shell','Paint',(0,0,.152),(.143,.167,.152))
 oval('Visor','Glass',(0,-.096,.165),(.141,.092,.084))
 for s in [-1,1]:oval('Pivot','Steel',(s*.14,-.049,.16),(.009,.021,.021))
 for z,r in [(.058,.119),(.073,.128)]:hoop('Stripe','Wine',None,(0,0,z),(r,0,0),(0,r*1.17,0),.007,30)
 build();save();render('studio',.73,.151,.432,560,470,.25)
def board():
 start('Deck')
 for c,z in [('Black',.098),('Ivory',.092),('Blue',.086)]:
  rings('Deck',c,[[(x,y*(.097-.017*(x/.396)**8),z+.063*(x/.396)**8+.008*y*y) for y in np.linspace(1,-1,9)] for x in np.linspace(-.396,.396,31)],None,False)
 for x in [-.252,.252]:
  rod('Truck','Steel',[(x,-.094,.035),(x,.094,.035)],.011)
  oval('Truck','Gunmetal',(x,0,.065),(.042,.035,.028))
  for s in [-1,1]:rod('Wheels','Ivory',[(x,s*y,.035) for y in [.051,.052,.058,.089,.095,.096]],[.001,.028,.035,.035,.028,.001],20)
 build();save();render('studio',.43,.078,.92,800,322,.42)
bike();helmet();board()

