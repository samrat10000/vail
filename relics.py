from pathlib import Path
exec(Path('craft.py').read_text())
p=begin('Thread')
for j in range(3):
 for k in range(2):
  stroke(p,[R,mat('Silk','f02e33')][k],[(.59*sin(a)+.013*sin(a*31),.033*sin(23*a+j*2.094)+.009*k,.59*cos(a)+.037*cos(23*a+j*2.094)) for a in np.linspace(0,2*pi,288)],.02 if not k else .008)
for s in [-1,1]:
 ring(p,R,(s*.083,-.015,.62),(.115,.084),.03)
 for k in range(8):stroke(p,R,[(s*.058,-.04,.62),(s*.085,-.22,.667),(s*.14+.006*k,-.37-.012*k,.69+.024*cos(k))],.008)
 riv(p,G,(s*.093,-.242,.678),.037)
crest(p,gilt,0,0,.72,.097);finish('Thread')
p=begin('Key')
for i in range(2):ring(p,[G,gilt][i],(0,.63,0),(.31-i*.065,)*2,.032)
crest(p,gilt,0,.63,.022,.285)
rod(p,G,(0,.42,0),(0,-.87,0),.068)
for y in [-.84,-.38,-.34,.26,.31]:ring(p,gilt,(0,y,0),(.076,.076),.016,2)
for j in range(4):bevel(p,G,(.112,-.43-j*.105,0),([.32,.18,.41,.28][j],.079,.127))
finish('Key')
p=begin('Cuff')
for j in range(2):
 b=node('Hinge'+str(j),p)
 surface(b,'Forged iron',iron,lambda u,v:V(.745*sin((j+u)*pi),v*.84,.745*cos((j+u)*pi)),46,6)
 for y in [0,.085,.755,.84]:
  stroke(b,S if y in [0,.84] else G,[(.75*sin((j+u)*pi),y,.75*cos((j+u)*pi)) for u in np.linspace(0,1,31)],.038)
for j in range(20):
 a=j*pi/10
 for y in [.174,.668]:riv(p,G,(.758*sin(a),y,.758*cos(a)),.035)
 stroke(p,C,[(.756*sin(a+q),y,.756*cos(a+q)) for q,y in [(-.081,.43),(0,.568),(.081,.43),(0,.31),(-.081,.43)]],.01)
bevel(p,B,(0,.42,.771),(.53,.64,.135))
ring(p,G,(0,.43,.856),(.198,.198),.032)
riv(p,G,(0,.46,.864),.087);bevel(p,void,(0,.406,.94),(.054,.21,.032))
for i in range(9):
 b=node('Shackle'+str(i),p,(.89+.51*i,.44,0))
 ring(b,S,(0,0,0),(.214,.365) if i%2 else (.365,.214),.068,2 if i%2 else 0)
finish('Cuff')
p=begin('Signet')
for z in [-.16,0,.16]:ring(p,G,(0,0,z),(.59,.59),.135)
bevel(p,G,(0,.591,0),(.987,.217,.806))
bevel(p,B,(0,.719,0),(.875,.062,.708));ring(p,gilt,(0,.756,0),(.31,.31),.018,2)
for i in range(16):spike(p,gilt,(0,.765,0),(.357*cos(i*pi/8),.77,.357*sin(i*pi/8)),.043)
riv(p,R,(0,.768,0),.107);finish('Signet')
for n in ['Blade','Spear']:
 p=begin(n);big=n=='Blade';w=.49 if big else .18;L=4.91 if big else 2.46
 rod(p,B,(0,-2,0),(0,.93,0),.122 if big else .066)
 for i in range(19):ring(p,G if i%5==0 else iron,(0,-1.96+i*.145,0),(.129 if big else .072,)*2,.02,2)
 for s in [-1,1]:
  spike(p,G,(0,.79,0),(s*w*2.15,1.26,0),.153)
  q=[(0,.886,.04),(s*w,1.24,.04),(s*w*.753,L-.86,.04),(0,L,.04)]
  plate(p,iron if big else S,q,.115,w*.43)
  stroke(p,amber if big else gilt,q,.034 if big else .016)
  if big:
   for j in range(6):
    y=1.44+j*.44
    stroke(p,F,[(0,y,.17),(.24*s,y+.164,.157),(.124*s,y+.267,.171),(.394*s,y+.451,.112)],.026)
  else:rod(p,G,(0,1,.12),(0,2.27,.12),.017)
 crest(p,G,0,.879,.247,.31 if big else .17)
 riv(p,F if big else C,(0,.889,.293),.083)
 finish(n)
p=begin('Heart');core(p,(0,0,0),.476)
for i in [1,2]:ring(p,gilt,(0,0,0),(.74,.74),.023,i)
for i in range(8):
 a=i*pi/4
 spike(p,G,(.63*cos(a),.63*sin(a),0),(.99*cos(a),.99*sin(a),0),.063)
finish('Heart')
p=begin('Rift')
for j in range(9):
 stroke(p,[amber,F,fire][j%3],[((1.26+j*.072)*cos(a)+.084*sin(19*a+j),3.52*sin(a)+.139*cos(21*a+j),.176*sin(33*a+j)) for a in np.linspace(0,2*pi,220)],.031)
for j in range(1):
 surface(p,'Event horizon',[void,B,iron][j%3],lambda u,v:V(1.38*v*cos(2*pi*u),3.41*v*sin(2*pi*u),-1.6*(1-v)-.34+.11*sin(13*u*pi+j)),42,2)
for i in range(81):
 a=i*2.4;x=cos(a);y=sin(a)
 spike(p,iron,(1.83*x,3.53*y,0),((2.04+i%4*.14)*x,(3.73+i%3*.26)*y,.25),.118)
 if i%4==0:stroke(p,F,[(x*(1.4+j*.205)+random.random()*.27,y*(3.49+j*.17)+random.random()*.34,.12) for j in range(6)],.019)
for j in range(3):stroke(p,F,[(.13*sin(v*3+j)+.051*sin(v*17+j),v,-.14) for v in np.linspace(-3.51,3.51,80)],.024)
finish('Rift')

