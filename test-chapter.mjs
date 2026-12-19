import * as T from './dist/three.module.min.js'
import {direct,names} from './dist/red-thread.js'
import {sequence,edit} from './dist/edit.js'
import fs from 'node:fs'
import assert from 'node:assert/strict'
function load(n){
 const b=fs.readFileSync('dist/models/'+n+'.glb'),l=b.readUInt32LE(12),g=JSON.parse(b.subarray(20,20+l)),data=b.subarray(l+28)
 function attr(i){
  const a=g.accessors[i],v=g.bufferViews[a.bufferView],C=a.componentType===5126?Float32Array:Uint16Array,k=a.type==='SCALAR'?1:3
  return new T.BufferAttribute(new C(data.buffer,data.byteOffset+v.byteOffset,a.count*k),k)
 }
 function walk(i){
  const o=g.nodes[i],p=g.meshes[o.mesh]?.primitives[0],obj=new T.Group()
  obj.name=o.name;obj.position.fromArray(o.translation);obj.quaternion.fromArray(o.rotation)
  if(p){
   let geo=new T.BufferGeometry().setAttribute('position',attr(p.attributes.POSITION))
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
const markers=new Set()
for(let i=0;i<=1440;i++){
 const t=i/24,a=set(t)
 markers.add(a.idx)
 assert([...a.eye,...a.target,a.fov,a.pose].every(Number.isFinite))
 assert(a.fov>25&&a.fov<75)
 assert(a.pose>=0&&a.pose<=20)
 if(t>=58)assert(assets.Kitchen.visible&&!assets.Street.visible)
 if(t>=27&&t<31)assert(assets.Bus.visible&&assets.Mira.visible&&assets.Before.visible)
 assert.equal(a.i,t<14?0:t<31?1:t<48?2:3)
 for(let o of Object.values(assets))assert(o.matrixWorld.elements.every(Number.isFinite))
 if(a.i===2){
  let z=assets.Mira.position.z-assets.Bus.position.z
  if(Math.abs(assets.Mira.position.x-assets.Bus.position.x+2.5)<.86){
   assert(z-.74>assets.Bus.getObjectByName('Door_A').position.z+1.045)
   assert(z+.74<assets.Bus.getObjectByName('Door_B').position.z-1.045)
  }
 }
}
assert.equal(markers.size,sequence.length-1)
assert.equal(assets.Before.visible,false)
set(47.36)
const tip=assets.Blade.localToWorld(new T.Vector3(0,4.91,0))
const miss=tip.distanceTo(new T.Vector3(-1.12,3.45,.64))
console.log('Tip distance from intended strike',miss)
assert(miss<1.0)
for(const time of [2.75,3.58,4.7]){
 set(time)
 const wrist=assets.Thread.getWorldPosition(new T.Vector3())
 const hand=assets.Mira.getObjectByName('Arm_R').localToWorld(new T.Vector3(0,-1.85,0))
 assert(wrist.distanceTo(hand)<.84)
}
console.log('1441 frames checked at 24 fps')
if(process.argv.includes('--proof')){
 const W=162,H=288,out=Buffer.alloc(W*H*30*3,42)
 const V=T.Vector3
 ;sequence.slice(0,-1).map(([t],j)=>(t+sequence[j+1][0])/2).forEach((t,slot)=>{
  set(t)
  const zbuf=new Float32Array(W*H).fill(2)
  scene.traverseVisible(o=>{
   if(!o.isMesh||o.isInstancedMesh)return
   const g=o.geometry,p=g.attributes.position,ix=g.index,verts=[]
   const col=o.material.color.toArray().map(x=>255*x**.45)
   for(let i=0;i<p.count;i++){
    const v=new V().fromBufferAttribute(p,i).applyMatrix4(o.matrixWorld).project(cam)
    verts.push(new V((1+v.x)*W/2,(1-v.y)*H/2,v.z))
   }
   for(let i=0;i<(ix?.count||p.count);i+=3){
    const a=verts[ix?ix.getX(i):i],b=verts[ix?ix.getX(i+1):i+1],c=verts[ix?ix.getX(i+2):i+2]
    if(Math.max(a.z,b.z,c.z)>=1)continue
    const u=b.clone().sub(a),v=c.clone().sub(a),d=u.x*v.y-u.y*v.x
    if(!d)continue
    const l=.56+.4*Math.abs(d)/Math.hypot(d,18000*(u.y*v.z-u.z*v.y),18000*(u.z*v.x-u.x*v.z))
    for(let y=Math.max(0,Math.ceil(Math.min(a.y,b.y,c.y)));y<=Math.min(H-1,Math.max(a.y,b.y,c.y));y++)
     for(let x=Math.max(0,Math.ceil(Math.min(a.x,b.x,c.x)));x<=Math.min(W-1,Math.max(a.x,b.x,c.x));x++){
      const j=((x-a.x)*v.y-(y-a.y)*v.x)/d,k=((y-a.y)*u.x-(x-a.x)*u.y)/d
      if(j<0||k<0||j+k>1)continue
      const z=a.z+j*u.z+k*v.z;if(z>=zbuf[y*W+x])continue
      zbuf[y*W+x]=z;const q=3*((y+Math.floor(slot/6)*H)*W*6+x+slot%6*W)
      col.forEach((v,c)=>out[q+c]=v*l)
     }
   }
  })
 })
 fs.writeFileSync('../proof.ppm',Buffer.concat([Buffer.from('P6\n'+W*6+' '+H*5+'\n255\n'),out]))
}
