# Continuous underlayer, stepped mid-lengths, feathered crown.
random.seed(71)
for tier,count in enumerate((27,23,17)):
 for i in range(count):
  a=pi*(i+.48+U(-.26,.26))/count
  c,d=cos(a),sin(a);phase=3*a+.67*tier+U(-.32,.32)
  end=(2.26,2.85,3.51)[tier]+.39*abs(c)**2+U(-.21,.21)
  lift=.087*tier
  drift=U(-.14,.14)
  pts=[(-.079+.09*c,.125+.112*d,5.49),(.334*c,.137+.435*d,5.483+lift*.46+U(-.035,.043)),(.599*c,.182+(.548+lift*.6)*d,5.233+U(-.095,.095))]
  for h in range(11):
   t=h/10;z=4.916+drift+(end-4.916-drift)*t
   yaw=phase+(4.81-z)*4.1
   e=min(1,max(0,(4.96-z)/1.18));e=e*e*(3-2*e)
   x=(.664+lift*.38+.052*sin(t*pi))*c+(.084*sin(yaw)+.098*c*t**4)*e+.032*sin(phase+t*3)
   y=.243+.216*e+(.532+lift*.68-.258*e)*d+.084*cos(yaw)*e+.029*sin(4*a+z)
   pts.append((x,y,z))
  lock(pts,U(.088,.134) if tier!=2 else U(.066,.115),i+2*tier,(c*.61,1,0))
  if i%3==1:
   lock([(x+.043*sin(z*6)+.05*c,y+.065,z-.065) for x,y,z in pts],.014,i,(c*.61,1,0))
# Face framing sections in front of the shoulders.
for s in [-1,1]:
 for i in range(8):
  q=tau*i/8
  pts=[(s*.455,-.109,5.211),(s*.608,-.197,4.695),(s*.656,-.265,4.227),(s*.742,-.457,3.943),(s*.811,-.478,3.614),(s*.727,-.526,3.309),(s*.817,-.503,2.99+U(-.16,.165))]
  lock([(x+.067*cos(q+j*.83),y+.052*sin(q+j*.83),z+.078*cos(q)) for j,(x,y,z) in enumerate(pts)],.064,i)

# Short surface sections sweep across the parting and end above the shoulder blades.
for i in range(15):
 a=pi*(i+.5)/15;c=cos(a);d=sin(a);v=U(-.093,.102)
 path=[(-.091,.17,5.522),(.265*c,.16+.421*d,5.56+v*.29),(.577*c,.221+.716*d,5.29+v),(.736*c+.033,.241+.763*d,4.92+v),(.766*c+.045,.268+.704*d,4.567+v),(.781*c-.035,.361+.629*d,4.225+v),(.846*c-.074,.467+.468*d,3.996+U(-.326,.196))]
 lock(path,U(.051,.088),i,(c*.8,1,0))
