"""Bake tactile surfaces into the glTF itself, including independent roughness and normal maps."""
def weather(name):
 if name not in 'Street Kitchen Bus Regent Hound Blade Before Mira Thread Rift'.split():return
 rng=np.random.default_rng(301)
 N=192
 y,x=np.mgrid[:N,:N]
 def noise(scale):
  a=rng.integers(0,256,size=(scale,scale),dtype=np.uint8)
  return np.asarray(Image.fromarray(a).resize((N,N),Image.Resampling.BICUBIC),float)/255-.5
 grain=noise(N);cloud=noise(9)+.47*noise(31);pits=noise(76)
 def texture(rgb):
  buf=BytesIO();Image.fromarray(np.clip(rgb,0,255).astype('uint8')).save(buf,'JPEG',quality=87,subsampling=0)
  images.append(dict(bufferView=blob(buf.getvalue()),mimeType='image/jpeg'))
  return dict(index=len(images)-1)
 cache={}
 def maps(kind):
  if kind in cache:return cache[kind]
  h=.38*grain+.29*pits+.26*cloud;r=198+52*cloud+32*grain
  if kind=='asphalt':h=grain+pits*.76+.3*cloud;r=116+99*cloud+55*pits
  if kind=='grain':h=.21*grain+.53*np.sin(y*.81+cloud*3)+.18*pits
  if kind=='cloth':h=.53*np.sin(x*1.36)*np.cos(y*1.36)+.21*grain;r=231+24*pits
  if kind=='steel':
   h=.19*grain+.24*pits+.18*cloud;r=157+64*cloud+28*grain
   for j in range(26):
    k=rng.integers(0,N);a=rng.integers(0,N);h[k,a:a+rng.integers(6,52)]-=.68
  if kind=='enamel':h=.14*grain+.09*pits;r=145+53*cloud+45*pits
  dx,dy=np.gradient(h);vec=np.stack([-dy,-dx,np.ones_like(dx)],axis=2)
  norm=texture(127.5+127.5*vec/np.linalg.norm(vec,axis=2)[:,:,None])
  orm=texture(np.stack([np.full_like(r,255),r,np.full_like(r,255)],axis=2))
  cache[kind]=(norm,orm);return norm,orm
 def read(a):
  v=views[access[a]['bufferView']]
  return np.frombuffer(data,dtype='<f4',count=3*access[a]['count'],offset=v['byteOffset']).reshape(-1,3).copy()
 for mesh in meshes:
  for p in mesh['primitives']:
   m=materials[p['material']];label=m['name'];b=m['pbrMetallicRoughness'];a=p['attributes']
   if label=='Wet road':kind='asphalt'
   elif label in ['Teak','Teak grain','Walnut']:kind='grain'
   elif label in ['Cement','Brick','Limewash','Hammered basalt','Obsidian']:kind='stone'
   elif label in ['Old enamel','Transit ochre','Porcelain','Monsoon glass']:kind='enamel'
   elif label in ['sleeve','hood','tunic','denim','Silk','Vermilion','Transit blue']:kind='cloth'
   elif b['metallicFactor']>.31:kind='steel'
   else:continue
   if 'TEXCOORD_0' not in a:
    xyz=read(a['POSITION']);normal=read(a['NORMAL']);uv=xyz[:,[0,1]].copy()
    if 'indices' in p:uv+=xyz[:,2:3]*[.69,.39]
    else:
     axis=np.abs(normal).argmax(axis=1)
     uv[axis==0,0]=xyz[axis==0,2];uv[axis==1,1]=xyz[axis==1,2]
    a['TEXCOORD_0']=acc(uv/{'asphalt':5,'steel':1.4,'cloth':1.1,'enamel':2,'stone':3,'grain':4}[kind])
   if 'normalTexture' in m:continue
   nm,orm=maps(kind)
   m['normalTexture']=dict(**nm,scale={'asphalt':.68,'stone':.64,'steel':.48,'cloth':.37,'grain':.21,'enamel':.17}[kind])
   b['metallicRoughnessTexture']=orm
   b['roughnessFactor']={'asphalt':.76,'steel':.62,'stone':.79,'cloth':.94,'grain':.79,'enamel':.62}[kind]
   if label=='Monsoon glass':b.update(metallicFactor=.67,roughnessFactor=.28)
   if label=='Wet road':
    b['baseColorTexture']=texture(np.repeat((113+grain*69+cloud*62+pits*53)[:,:,None],3,axis=2))
    b['baseColorFactor']=[.19,.22,.26,1]
   if label in ['Cement','Brick','Hammered basalt','Transit ochre','Limewash']:
    b['baseColorTexture']=texture(np.repeat((222+grain*36+cloud*39+pits*29)[:,:,None],3,axis=2))
