silver=mat('Sterling',(.87,.85,.83),.235,.94)
iron=mat('Black iron',(.12,.112,.115),.29,.8)
lens=mat('Smoked glass',(.045,.029,.027),.078,.12)
lens.node_tree.nodes.get('Principled BSDF').inputs['Specular IOR Level'].default_value=.085
def pipe(name,path,r,a=silver,j='head',N=32,K=8,axis=(0,1,0)):
 def f(t,v):
  d=(V(path(t+.00001))-V(path(t-.00001))).normalized()
  x=d.cross(V(axis)).normalized();y=x.cross(d)
  return V(path(t))+r*(x*cos(tau*v)+y*sin(tau*v))
 return grid(name,f,N,K,a,j)
def ball(name,p,d,a=silver,j='head',n=16):
 return grid(name,lambda t,v:V(p)+V((d[0]*sin(pi*t)*cos(tau*v),d[1]*sin(pi*t)*sin(tau*v),d[2]*cos(pi*t))),n//2,n,a,j)
def rod(p,q,r,a=silver,j='head',n='Bar'):
 p=V(p);q=V(q);return pipe(n,lambda t:p.lerp(q,t),r,a,j,2,10,(1,0,0) if abs((p-q).normalized().x)<.9 else (0,0,1))
