"""Season one detail pass. Run python -B refine.py [optional asset names]."""
from pathlib import Path
import sys
exec(Path('forge.py').read_text().split('def cast(')[0])
from collections import defaultdict
rawmesh=mesh
# Group surfaces per socket and material. Keep joints, remove per-stud draw calls.
def mesh(parent,name,m,p,faces,uv=None,smooth=True):
 batches[parent,m,smooth].append((p,faces,uv))
def begin(name):
 global batches,iron,ash,bone,ivory,fire,amber,azure,gilt,void
 batches=defaultdict(list)
 p=start(name)
 iron=mat('Hammered basalt','343340',.38,.42)
 ash=mat('Cut bevel','555360',.5,.29)
 bone=mat('Old enamel','cbb89c',.05,.39)
 ivory=mat('Porcelain','f6e9cc',0,.26)
 void=mat('Carbon','090912',.07,.65)
 gilt=mat('Edge gold','ffcf72',.46,.24)
 fire=mat('Coals','ae0717');materials[fire]['emissiveFactor']=[.95,.009,.012]
 amber=mat('Molten rim','ffb04f');materials[amber]['emissiveFactor']=[1,.42,.065]
 azure=mat('Hot core','d0faff');materials[azure]['emissiveFactor']=[.5,.91,1]
 return p
def finish(name):
 for (parent,m,sm),pieces in batches.items():
  P=[];U=[];I=[]
  for pts,faces,uv in pieces:
   I.extend(np.array(faces)+len(P));P.extend(pts)
   if 'baseColorTexture' not in materials[m]['pbrMetallicRoughness']:continue
   if uv is not None:U.extend(uv)
   elif 'baseColorTexture' in materials[m]['pbrMetallicRoughness']:
    U.extend([(a%1,b%1) for a,b,c in pts])
  rawmesh(parent,materials[m]['name'],m,P,I,U or None,sm)
 save(name)
def riv(p,m,c,r=.04):
 surface(p,'Stud',m,lambda s,t:V(*c)+r*V(sin(2*pi*s)*sin(pi*t),cos(pi*t),cos(2*pi*s)*sin(pi*t)),7,4)
def stroke(p,m,arr,r=.016):
 tube(p,m,[V(*a) for a in arr],r,'Fillet',6)
def plate(p,m,arr,depth=.05,peak=.05):
 # Ordered boundary, outer face toward +Z. Crease facets at the raised ridge.
 a=np.array(arr,float);n=len(a);o=a.mean(0)+V(0,0,peak)
 f=[]
 for i in range(n):
  j=(i+1)%n;f.extend([(i,j,2*n),(j+n,i+n,2*n+1),(i,i+n,j+n),(i,j+n,j)])
 mesh(p,'Facet',m,[*a,*(a-V(0,0,depth)),o,o-V(0,0,peak+depth)],f,None,False)
def cable(p,m,arr,r=.022):
 stroke(p,m,arr,r)
def chain(p,m,fn,count,r):
 for i in range(count):
  t=(i+.5)/count;d=fn(t+.001)-fn(t-.001);d/=np.linalg.norm(d)
  a=np.cross(d,V(0,0,1));a/=max(1e-6,np.linalg.norm(a));b=np.cross(d,a)
  axis=a if i%2==0 else .45*a+.89*b
  stroke(p,m,[fn(t)+d*r*1.42*cos(j)+axis*r*.84*sin(j) for j in np.linspace(0,2*pi,15)],r*.242)
def bevel(p,m,c,size,r=.04):
 box(p,m,c,size,'Chamfer',r)
def crest(p,m,x,y,z,r):
 for i in range(8):
  a=i*pi/4
  spike(p,m,(x,y,z),(x+r*cos(a),y+r*sin(a),z),r*.124)
 ring(p,m,(x,y,z),(r*.55,r*.55),r*.055)
 riv(p,m,(x,y,z+.03),r*.18)
def shell(p,m,points,radii,sides=9):
 tube(p,m,[V(*a) for a in points],radii,'Carved',sides)
def core(p,c,r):
 x,y,z=c
 for k in range(3):
  ring(p,[G,S,iron][k],(x,y,z-.04*k),(r*(1+.16*k),)*2,.026,0)
 for i in range(12):
  a=i*pi/6
  riv(p,gilt,(x+1.15*r*cos(a),y+1.15*r*sin(a),z),r*.075)
 ell(p,C,c,(r*.58,r*.58,r*.47))
 crest(p,azure,x,y,z+r*.42,r*1.24)
def fracture(p,arr):
 stroke(p,void,arr,.036)
 stroke(p,F,[(x,y,z+.031) for x,y,z in arr],.014)
def beast():
 root=begin('Hound')
 # Distinct articulated legs, high shoulders, low head and recurved bone mask.
 trunk=node('Spine',root,(0,1.76,0))
 shell(trunk,void,[(0,-.18,-1.91),(0,-.03,-1.4),(0,0,-.62),(0,.23,.43),(0,.28,1.12),(0,.12,1.75)],[.3,.78,.62,.95,1,.62],12)
 for j in range(8):
  z=1.52-j*.43;y=.28-j*.065;w=.98-.04*j
  for s in [-1,1]:
   x=s*w
   a=[(0,y+w,z),(.72*x,y+w*.8,z+.12),(1.03*x,y+.16,z+.18),(x,y-.39,z-.13),(.67*x,y+.08,z-.36),(0,y+w*.84,z-.33)]
   plate(trunk,iron if j%2 else B,a,.12,.23)
   stroke(trunk,fire,a[1:4],.024)
   spike(trunk,B,(x*.59,y+w*.69,z),(x*.94,y+w+.2,z-.86),.18)
  spike(trunk,iron,(0,y+w-.08,z),(0,y+w+.4,z-.83),.19)
 for s in [-1,1]:
  for front in [True,False]:
   tag=('Fore' if front else 'Rear')+('_L' if s<0 else '_R')
   z=1.06 if front else -1.28;offset=.26*s
   leg=node(tag,root,(s*.86,1.92,z))
   q=-.45 if front else .46
   shell(leg,B,[(0,.48,0),(.15*s,.07,0),(.23*s,-.72,q),(.24*s,-.98,q-.17)],[.32,.55,.31,.26])
   ell(leg,iron,(.11*s,-.02,.02),(.51,.67,.54))
   for j in range(3):
    spike(leg,B,(.4*s,.16-j*.3,.09),(.93*s,.77-j*.31,-.49),.23)
   stroke(leg,fire,[(.42*s,.26,.42),(.52*s,.07,.29),(.48*s,-.16,.34),(.36*s,-.48,.25)],.024)
   foot=node(tag+'Hock',leg,(.22*s,-.89,q))
   end=(.64 if front else -.57)+offset
   shell(foot,iron,[(0,.13,0),(0,-.25,-.18),(0,-.75,end),(0,-.94,end+.11)],[.29,.32,.2,.25])
   for k in range(3):
    a=end+.21
    ell(foot,B,((k-1)*.235,-.85,a),(.153,.157,.32))
    spike(foot,bone,((k-1)*.235,-.84,a+.19),((k-1)*.29,-1.02,a+.55),.092)
 tail=node('Tail',trunk,(0,0,-1.57))
 for j in range(9):
  spike(tail,iron,(.09*j,.075*j,-.295*j),(.09*j+.19,.075*j+.28,-.295*j-.61),.31-j*.025)
 h=node('Skull',trunk,(0,.04,1.56))
 ell(h,void,(0,.05,.41),(.91,.88,1.06))
 jaw=node('Jaw',h,(0,-.24,.58))
 shell(jaw,B,[(0,0,0),(0,-.42,.48),(0,-.62,1.12),(0,-.62,1.31)],[.44,.42,.31,.15])
 for s in [-1,1]:
  for j in range(5):
   x=s*(.51-.041*j);z=.81+.254*j
   shell(h,ivory,[(x,-.12,z),(x*.98,-.37,z+.035),(x*.84,-.61-(.21 if j==3 else 0),z-.075)],[.127,.079,.006],6)
   spike(jaw,bone,(x*.81,-.34-.067*j,z-.51),(x*.86,-.07-.068*j,z-.45),.076)
  for j in range(4):
   y=.62-j*.25
   shell(h,iron if j%2 else B,[(s*.46,y,.81),(s*.87,y+.14,.45),(s*1.07,y+.4,-.36),(s*1.2,y+.58,-.8)],[.27,.32,.14,.008],6)
   stroke(h,fire,[(s*.52,y,.92),(s*.91,y+.09,.69),(s*1.05,y+.31,.15)],.022)
  # Eyeless broken porcelain face, pronounced sagittal ridges.
  for k in range(3):
   x=s*.245*k
   plate(h,[ivory,bone,ivory][k],[(x,.93-.07*k,.52),(x+s*.26,.68-.1*k,.69),(x+s*.22,.27,1.51-.15*k),(x+s*.09,-.32,2-.21*k),(x,-.14,1.88-.15*k)],.18,.17)
  spike(h,bone,(s*.69,.56,.3),(s*1.04,1.31,-.67),.18)
  stroke(h,fire,[(s*.59,.48,1.13),(s*.55,.36,1.42),(s*.5,.15,1.54)],.025)
 finish('Hound')

