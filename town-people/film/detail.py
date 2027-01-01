def mesh(n,verts,faces,a,j='head',uv=None):
 me=b.data.meshes.new(n);me.from_pydata([V(p)*.5 for p in verts],[],faces);me.update()
 if uv:
  layer=me.uv_layers.new()
  layer.data.foreach_set('uv',[c for l in me.loops for c in uv[l.vertex_index]])
 for f in me.polygons:f.use_smooth=True
 o=b.data.objects.new(n,me);S.collection.objects.link(o)
 return finish(o,a,n,j)
def grid(n,F,m,k,a,j='head'):
 vs=[];fs=[];uv=[]
 for i in range(m+1):
  for h in range(k+1):
   u,v=i/m,h/k;vs.append(F(u,v));uv.append((v,1-u));z=len(vs)-1
   if i*h:fs.append((z-k-2,z-1,z,z-k-1))
 return mesh(n,vs,fs,a,j,uv)
def tex(a,name,key='Base Color'):
 nt=a.node_tree;bs=nt.nodes.get('Principled BSDF')
 u=nt.nodes.new('ShaderNodeTexImage');u.image=b.data.images.load(D+'/film/'+name+'.png',check_existing=True)
 nt.links.new(u.outputs[0],bs.inputs[key])
 return u
def apply(o):
 b.context.view_layer.objects.active=o
 for mod in list(o.modifiers):b.ops.object.modifier_apply(modifier=mod.name)
