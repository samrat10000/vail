import * as T from '../dist/three.module.min.js'
import {direct,names} from '../dist/red-thread.js'
import {sequence,edit} from '../dist/edit.js'
import fs from 'node:fs'
import assert from 'node:assert/strict'
function load(n){
 const b=fs.readFileSync('dist/models/'+n+'.glb'),l=b.readUInt32LE(12),g=JSON.parse(b.subarray(20,20+l)),data=b.subarray(l+28)
 function attr(i){
  const a=g.accessors[i],v=g.bufferViews[a.bufferView],C=a.componentType===5126?Float32Array:Uint16Array,k=a.type==='SCALAR'?1:a.type==='VEC2'?2:3
  return new T.BufferAttribute(new C(data.buffer,data.byteOffset+v.byteOffset,a.count*k),k)
 }
 function walk(i){
  const o=g.nodes[i],p=g.meshes[o.mesh]?.primitives[0],obj=new T.Group()
  obj.name=o.name;obj.position.fromArray(o.translation);obj.quaternion.fromArray(o.rotation)
  if(p){
   let geo=new T.BufferGeometry().setAttribute('position',attr(p.attributes.POSITION))
   geo.setAttribute("normal",attr(p.attributes.NORMAL))
   if(p.attributes.TEXCOORD_0!=null)geo.setAttribute("uv",attr(p.attributes.TEXCOORD_0))
   geo.userData={n,mat:g.materials[p.material]}
   if(p.indices!=null)geo.setIndex(attr(p.indices))
   const mat=g.materials[p.material].pbrMetallicRoughness,col=mat.baseColorFactor||[.26,.23,.2]
   obj.add(new T.Mesh(geo,new T.MeshBasicMaterial({color:new T.Color(...col)})))
  }
  for(let j of o.children||[])obj.add(walk(j))
  return obj
 }
 const root=new T.Group();root.add(walk(0));return root
}
const assets=Object.fromEntries(names.map(n=>[n,load(n)])),scene=new T.Scene(),frame=direct(scene,assets)
const cam=new T.PerspectiveCamera(54,9/16,.05,110)
function set(t){
 const a=frame(t)
 cam.position.set(...a.eye);cam.lookAt(...a.target);cam.fov=a.fov;cam.updateProjectionMatrix();cam.updateMatrixWorld();scene.updateMatrixWorld()
 return a
}
const dir='../frames/',geos=new Map(),fd=fs.openSync(dir+'scene','w')
const write=a=>fs.writeSync(fd,new Float32Array(a))
const imgs=[]
scene.traverse(o=>{
 if(!o.isMesh||geos.has(o.geometry))return
 const g=o.geometry,{mat,n}=g.userData,m=mat?.pbrMetallicRoughness
 let tex=-1
 if(m?.baseColorTexture){
  tex=imgs.length;imgs.push([n,m.baseColorTexture.index])
 }
 geos.set(g,geos.size)
 const a=g.attributes
 write([a.position.count,g.index?.count||a.position.count,tex,...(m?.baseColorFactor?.slice(0,3)||(!m?o.material.color.toArray():[1,1,1])),...(mat?.emissiveFactor||(!m?o.material.color.toArray():[0,0,0])),m?.metallicFactor||0,m?.roughnessFactor||.7,mat?.name==='Wet road'?1:0])
 write(a.position.array);write(a.normal.array);write(a.uv?.array||new Float32Array(a.position.count*2));write(g.index?.array||Array.from({length:a.position.count},(_,i)=>i))
})
fs.closeSync(fd);fs.writeFileSync(dir+'images.json',JSON.stringify(imgs))
const mat=new T.Matrix4()
for(let i=0;i<1440;i++){
 const t=i/24,r=set(t),rows=[...cam.matrixWorldInverse.elements,cam.projectionMatrix.elements[5],...r.eye,r.white,r.i,t,cam.position.distanceTo(new T.Vector3(...r.target))]
 scene.traverseVisible(o=>{
  if(!o.isMesh||o.material.opacity<.035)return
  if(o.isInstancedMesh){
   for(let j=0;j<o.count;j++){o.getMatrixAt(j,mat);mat.premultiply(o.matrixWorld);rows.push(geos.get(o.geometry),...mat.elements)}
  }else rows.push(geos.get(o.geometry),...o.matrixWorld.elements)
 })
 fs.writeFileSync(dir+i+'.bin',new Float32Array(rows))
}
