from pathlib import Path
exec(Path('craft.py').read_text())
def block(p,m,c,size):
 a=V(*c);d=V(*size)/2
 pts=[a+d*V(x,y,z) for x in [-1,1] for y in [-1,1] for z in [-1,1]]
 mesh(p,'Solid',m,pts,[(0,1,3),(0,3,2),(4,6,7),(4,7,5),(0,4,5),(0,5,1),(2,3,7),(2,7,6),(0,2,6),(0,6,4),(1,5,7),(1,7,3)],None,False)
def sets(n):
 global p,plaster,glass,light,tea,wood,green
 p=begin(n);plaster=mat('Limewash','c48e61');glass=mat('Monsoon glass','2c455a',.29,.16)
 light=mat('Lamp','ffd682');materials[light]['emissiveFactor']=[1,.57,.214]
 tea=mat('Black tea','64281a');wood=mat('Teak','43231c');green=mat('Holy basil','476740')
def b(m,x,y,z,w,h,d):block(p,m,(x,y,z),(w,h,d))
def woodgrain(col):
 a=np.random.default_rng(42);y,x=np.mgrid[0:384,0:768]
 d=y+5*np.sin(x*.017+y*.013)+3*np.cos(.029*x)
 val=1+.1*np.sin(d*1.6)+.08*np.cos(d*.27)+a.normal(0,.036,y.shape)
 return mat('Teak grain',Image.fromarray((val[:,:,None]*col).astype('uint8')))
def sign(text,c,w,h,side=0):
 img=Image.new('RGB',(640,112),'#10161d');draw=ImageDraw.Draw(img)
 try:font=ImageFont.truetype('DejaVuSans-Bold.ttf',61)
 except OSError:font=ImageFont.load_default(size=61)
 draw.text((320,55),text,anchor='mm',font=font,fill='#ffbd59')
 m=mat('Amber display '+text,img);materials[m]['emissiveTexture']=materials[m]['pbrMetallicRoughness']['baseColorTexture']
 materials[m]['emissiveFactor']=[1,.86,.65]
 u=V(0,0,-side*w/2) if side else V(w/2,0,0);v=V(0,h/2,0)
 mesh(p,'Route',m,[V(*c)+a*u+d*v for a,d in [(-1,-1),(1,-1),(1,1),(-1,1)]],[(0,1,2),(0,2,3)],[(0,1),(1,1),(1,0),(0,0)],False)
def kitchen():
 sets('Kitchen');table=woodgrain([122,66,38])
 b(wood,0,-.16,0,16,.29,14)
 for i in range(12):
  for j in range(10):b(plaster if (i+j)%2 else T,-7.32+i*1.33,0,-6.3+j*1.4,1.32,.029,1.39)
 b(T,0,4.32,-7,16,8.64,.29)
 for s in [-1,1]:
  b(plaster,s*7.91,4.2,-2,.19,8.4,10)
  for j in range(5):
   x=s*(.8+j*1.53)
   b(table,x,1.06,-5.76,1.5,2.08,1.95)
   b(wood,x,1.08,-4.764,1.38,1.86,.084)
   b(table,x,1.08,-4.705,1.24,1.68,.061)
   rod(p,G,(x-.26,1.72,-4.62),(x+.26,1.72,-4.62),.043)
  b(iron,s*3.88,2.26,-5.78,7.77,.27,2.26)
  for k in range(2):
   b(wood,s*5.87,4.31+k*2,-6.11,3.62,.155,1.34)
   for j in range(5):
    x=s*(4.56+j*.65);y=4.4+k*2;h=.6+.12*((j+k)%4)
    bevel(p,[tea,ivory,T,glass,green][j],(x,y+h/2,-6),(.5,h,.47),.09)
    b(G,x,y+h,-6,.54,.101,.53);b(bone,x,y+.36,-5.753,.31,.21,.026)
  for j in range(22):
   a=.32*j
   riv(p,F if j%4 else G,(s*(3.92+.14*sin(a)),7.64-j*.221,-6.12),.145)
  b(wood,s*3.58,1.56,0,1.92,.24,1.98)
  for z in [-.8,.8]:
   for x in [2.8,4.38]:b(T,s*x,.795,z,.166,1.59,.166)
   b(wood,s*4.38,2.72,z,.144,2.34,.164)
  for j in range(4):b(T,s*4.38,2.36+j*.371,0,.143,.178,1.64)
 b(glass,0,5.41,-6.73,7.6,5.57,.091)
 for j in range(16):
  x=-3.5+.46*j;h=1+.16*(j*7%13)
  b(iron,x,2.72+h*.5,-6.62,.434,h,.044)
  for k in range(int(h*2.6)):b(light if (j+k)%3 else glass,x,2.94+.34*k,-6.58,.164,.103,.023)
 for x in [-3.8,-1.9,0,1.9,3.8]:b(wood,x,5.47,-6.44,.118,5.65,.164)
 for y in [2.71,5.52,8.18]:b(wood,0,y,-6.4,7.71,.127,.18)
 for j in range(84):
  x=random.uniform(-3.64,3.64);y=random.uniform(3,7.99)
  rod(p,glass,(x,y,-6.35),(x+.024,y+.145,-6.35),.012)
 for i in range(9):b(table,0,2.28,-1.6+i*.4,5.2,.229,.399)
 for s in [-1,1]:
  for z in [-1.45,1.45]:b(wood,2.28*s,1.13,z,.233,2.27,.233)
  x=1.66*s
  for j in range(2):ring(p,ivory,(x,2.446+.047*j,-.15),(.69,.69),.034,2)
  ell(p,ivory,(x,2.51,-.15),(.58,.07,.58))
  for k in range(3):ell(p,plaster,(x,2.56+.054*k,-.15),(.41,.044,.39))
  mx=1.19*s
  surface(p,'Chai',ivory,lambda u,v:V(mx+.225*cos(2*pi*u),2.41+.49*v,.87+.225*sin(2*pi*u)),20,4)
  ring(p,ivory,(mx+s*.231,2.65,.87),(.141,.16),.036)
  ell(p,tea,(mx,2.846,.87),(.222,.014,.222))
 for x in [-4.7,4.7]:
  rod(p,void,(x,8.4,-2),(x,6.55,-2),.03)
  shell(p,wood,[(x,6.83,-2),(x,6.4,-2)],[.18,.62]);ell(p,light,(x,6.36,-2),(.37,.18,.37))
 b(iron,2.89,2.46,-5.75,2.48,.16,1.51)
 for x in [2.27,3.56]:
  ring(p,void,(x,2.57,-5.75),(.48,.48),.053,2)
  riv(p,S,(x,2.41,-4.96),.083)
 ell(p,S,(2.27,2.97,-5.75),(.525,.51,.525))
 ring(p,void,(2.27,3.36,-5.75),(.334,.334),.037,2)
 riv(p,void,(2.27,3.53,-5.75),.107)
 stroke(p,void,[(2.27+.59*cos(a),3.1+.84*sin(a),-5.75) for a in np.linspace(0,pi,20)],.06)
 shell(p,S,[(2.66,2.86,-5.75),(2.97,3.06,-5.75),(3.12,3.38,-5.75)],[.18,.116,.088])
 for k in range(3):
  x=-2.15-.8*k
  shell(p,ivory,[(x,2.42,-5.51),(x,3.02+.15*k,-5.51)],[.31,.31],18)
  ell(p,wood,(x,3.02+.15*k,-5.51),(.327,.093,.327))
 for s in [-1,1]:
  x=s*2.43
  ell(p,S,(x,2.44,-.52),(.093,.025,.158))
  rod(p,S,(x,2.437,-.45),(x,2.437,.47),.03)
  for r in [.204,.226]:ring(p,G,(1.19*s,2.874,.87),(r,r),.009,2)
 finish('Kitchen')
def bus():
 global p
 sets('Bus');seat=mat('Transit blue','274c64',0,.8);yellow=mat('Transit ochre','ee9b1f',.23,.43)
 # Full-depth opening on the boarding side, z = 0 to 4.2.
 for z,d in [(-3.31,6.62),(5.405,2.41)]:bevel(p,yellow,(0,1.53,z),(4.8,1.69,d),.14)
 b(yellow,2.24,1.53,2.1,.32,1.69,4.2)
 for j in range(3):b(ash,-2.6+j*.71,1.02+.24*j,2.1,.75,.17,4.14)
 b(iron,.89,1.5,2.1,2.82,.17,4.2)
 for z in [-.06,4.26]:
  b(yellow,-2.35,3.15,z,.18,4.72,.14)
  rod(p,G,(-2.58,1.16,z),(-2.58,5.33,z),.063)
 for j in range(3):b(light,0,5.49,1.1+j,.94,.04,.12)
 b(B,0,.845,0,4.92,.36,13.41);bevel(p,bone,(0,5.68,0),(4.91,.32,13.37),.148)
 b(glass,0,3.98,6.55,4.63,3.1,.125);b(B,0,4,6.67,.08,3.11,.07)
 b(iron,0,5.12,6.68,3.69,.54,.12)
 sign('27   CENTRAL',(0,5.12,6.754),3.51,.47)
 for j in range(6):b(iron,0,1.11+j*.146,6.648,2.29,.077,.067)
 for s in [-1,1]:
  for z in [-4.33,5.24]:
   x=s*2.39
   for m,r,w in [(void,.867,.11),(ash,.504,.21),(iron,.338,.25)]:
    shell(p,m,[(x-.25*s,.872,z),(x+s*w,.872,z)],[r,r],32)
    ell(p,m,(x+s*w,.872,z),(.035,r,r))
   for j in range(8):riv(p,S,(x+.31*s,.872+.271*cos(j*pi/4),z+.271*sin(j*pi/4)),.044)
  for j in range(8):
   z=-5.71+j*1.64
   if s<0 and j in [4,5,6]:continue
   b(glass,s*2.35,3.991,z,.119,3.15,1.56)
   b(yellow,s*2.41,3.991,z-.8,.132,3.24,.106)
   b(S,s*2.44,4.7,z,.066,.044,1.56)
   if z<0:
    bevel(p,iron,(s*1.42,2.96,z),(1.19,1.71,.21),.082)
    bevel(p,seat,(s*1.42,2.41,z+.45),(1.18,.23,1.03),.08)
    bevel(p,seat,(s*1.42,3.1,z+.12),(1.08,1.18,.15),.059)
    stroke(p,G,[(s*1.72,3.69,z),(s*1.72,3.96,z),(s*1.12,3.96,z),(s*1.12,3.69,z)],.038)
  for y in [2.26,2.47,5.48]:
   for z,d in ([(-3.3,6.6),(5.4,2.4)] if s<0 and y<5 else [(0,13.15)]):b(iron,s*2.435,y,z,.086,.093,d)
  b(B,s*2.4,4.02,6.47,.14,3.21,.28)
  rod(p,B,(s*.13,2.52,6.7),(s*1.97,3.28,6.7),.047)
  b(iron,s*2.69,4.55,6.72,.67,.083,.11);b(B,s*2.98,4.19,6.7,.35,.81,.22)
  for x in [1.44,1.98]:ell(p,light,(s*x,1.63,6.645),(.217,.216,.081))
  for j in range(17):
   z=-6.24+j*.766
   if s<0 and -.1<z<4.26:continue
   b(bone,s*2.41,1.86,z,.04,.116,.65)
   riv(p,S,(s*2.43,2.11,z),.036)
  rod(p,G,(s*.79,5.18,-6),(s*.79,5.18,-.23),.045)
  for j in range(5):
   z=-5.6+j*1.29
   rod(p,iron,(s*.79,5.18,z),(s*.79,4.94,z),.032)
   ring(p,G,(s*.79,4.81,z),(.137,.137),.032)
  for z in [-4.33,5.24]:
   for j in range(23):
    a=j*2*pi/23
    rod(p,ash,(s*2.505,.87+.71*sin(a),z+.71*cos(a)),(s*2.505,.87+.81*sin(a+.04),z+.81*cos(a+.04)),.022)
  b(iron,s*1.32,5.92,-1,.93,.27,3.76)
  for j in range(14):b(S,s*1.32,6.068,-2.58+.24*j,.76,.036,.075)
  b(iron,s*2.49,4.88,-2.52,.083,.56,3.38)
  sign('27   CENTRAL',(s*2.54,4.88,-2.52),3.26,.49,s)
 sign('MH 01 V 2726',(0,.86,6.754),1.53,.264)
 b(glass,0,3.95,-6.53,4.77,3.13,.154)
 root=p
 for s,label in [(-1,'A'),(1,'B')]:
  p=node('Door_'+label,root,(-2.5,0,2.1+1.05*s))
  b(B,0,3.24,0,.13,4.43,2.09)
  b(glass,-.08,3.58,0,.06,3.38,1.82)
  b(yellow,-.11,1.51,0,.03,.46,1.83)
  b(light,-.12,3.25,-s*.98,.035,4.22,.038)
 p=root
 finish('Bus')
def avenue():
 sets('Street');road=mat('Wet road','252932',.27,.21);concrete=mat('Cement','575767');red=mat('Brick','733e32')
 b(road,0,-.185,0,35,.35,48)
 for j in range(12):b(bone,-8.29+1.51*j,.014,0,.78,.032,4.4)
 for s in [-1,1]:
  b(concrete,s*13.5,.18,0,8,.39,48)
  for z in range(-21,22,4):b(bone,s*4.74,.017,z,.119,.02,1.9)
  for j in range(6):
   z=j*8-20;x=s*15;h=random.choice([12,17,22,26])
   b([red,iron,T][j%3],x,h*.5,z,5,h,7.89)
   for k in range(1,int(h/3)):
    b(concrete,s*12.45,k*3,z,.697,.201,7.96)
    for l in range(3):
     b(random.choice([glass,light,glass]),s*12.427,k*3+1.34,z+2.34*(l-1),.2,1.65,1.44)
   for l in range(8):b([R,bone][l%2],s*11.46,3.52,z-3.35+l*.96,2.18,.146,.96)
   b(wood,s*11.348,1.47,z,1.61,1.21,5.8)
   for k in range(18):riv(p,[F,G,green][k%3],(s*10.77,2.16,z-2.39+.28*k),.166)
  for z in [-17,-5,7,19]:
   rod(p,B,(s*9.82,.39,z),(s*9.82,8,z),.094)
   rod(p,B,(s*9.82,8,z),(s*8.06,8,z),.11)
   b(light,s*8,7.87,z,1.25,.18,.41)
   b(concrete,s*7.8,5.5,z-1,1.22,11,1.65)
  b(concrete,s*7.8,10.81,0,3.93,1,48)
  for x in [6.6,8.9]:b(S,s*x,11.45,0,.11,.21,48)
  for j,z in enumerate([-18,-10,-2,6,14]):
   b(iron,s*11.24,5.15,z,.28,1.29,5.43)
   sign(['METRO','TEA HOUSE','CHEMIST','NIGHT BUS','MARKET'][j],(s*11.08,5.14,z),5.17,1.06,-s)
   for a in range(3):
    stroke(p,void,[(s*(9.9+.17*a),7.81-(.61+.15*a)*sin(pi*u),z+1+8*u) for u in np.linspace(0,1,15)],.021)
   b(iron,s*9.01,.012,z,.72,.047,1.51)
   for a in range(9):b(void,s*9.01,.04,z-.62+.155*a,.59,.023,.079)
  for j in range(35):
   z=-22+1.3*j
   b(iron if j%2 else bone,s*9.48,.18,z,.23,.37,1.285)
 finish('Street')
if __name__=='__main__':kitchen();bus();avenue()

