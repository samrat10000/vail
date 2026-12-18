import fs from 'node:fs'
import * as T from './dist/three.module.min.js'
const n=420,names=process.argv.slice(2),W=n*Math.min(names.length,3),H=n*Math.ceil(names.length/3)
const rgb=Buffer.alloc(W*H*3,175)
names.forEach((name,slot)=>{
const b=fs.readFileSync('dist/models/'+name+'.glb'),len=b.readUInt32LE(12),g=JSON.parse(b.subarray(20,20+len)),data=b.subarray(len+28),tri=[],all=[]
function acc(i){const a=g.accessors[i],v=g.bufferViews[a.bufferView],A=a.componentType===5126?Float32Array:Uint16Array;return new A(data.buffer,data.byteOffset+v.byteOffset,a.count*(a.type==='SCALAR'?1:3))}
function visit(id,M){
let o=g.nodes[id],mat=M.clone().multiply(new T.Matrix4().compose(new T.Vector3(...o.translation),new T.Quaternion(...o.rotation),new T.Vector3(1,1,1)))
for(const p of g.meshes[o.mesh]?.primitives||[]){
let a=acc(p.attributes.POSITION),ix=p.indices==null?null:acc(p.indices),m=g.materials[p.material],color=m.pbrMetallicRoughness.baseColorFactor?.slice(0,3).map(c=>255*c**.45)||[115,108,98],verts=[]
for(let i=0;i<a.length;i+=3){let q=new T.Vector3().fromArray(a,i).applyMatrix4(mat);verts.push(q);all.push(q)}
for(let i=0;i<(ix?ix.length:verts.length);i+=3)tri.push([verts[ix?ix[i]:i],verts[ix?ix[i+1]:i+1],verts[ix?ix[i+2]:i+2],color])
}
for(let i of o.children||[])visit(i,mat)}
visit(0,new T.Matrix4().makeRotationX(.16).multiply(new T.Matrix4().makeRotationY(name==='Hound'?-.89:-.36)))
let box=new T.Box3().setFromPoints(all),c=box.getCenter(new T.Vector3()),size=box.getSize(new T.Vector3()),zbuf=new Float32Array(n*n).fill(-Infinity)
all.forEach(q=>{q.sub(c).multiplyScalar(.91*n/Math.max(size.x,size.y));q.x+=n/2;q.y=n/2-q.y})
for(let [a,b,c,col] of tri){
let u=b.clone().sub(a),v=c.clone().sub(a),normal=u.clone().cross(v),d=normal.z;if(!d)continue;normal.normalize().multiplyScalar(Math.sign(d))
let l=.52+.62*Math.max(0,normal.dot(new T.Vector3(-.55,-.55,.6)))+.22*Math.max(0,normal.x)
for(let y=Math.max(0,Math.ceil(Math.min(a.y,b.y,c.y)));y<=Math.min(n-1,Math.max(a.y,b.y,c.y));y++)for(let x=Math.max(0,Math.ceil(Math.min(a.x,b.x,c.x)));x<=Math.min(n-1,Math.max(a.x,b.x,c.x));x++){
let i=((x-a.x)*v.y-(y-a.y)*v.x)/d,j=((y-a.y)*u.x-(x-a.x)*u.y)/d;if(i<0||j<0||i+j>1)continue
let z=a.z+i*u.z+j*v.z;if(z<zbuf[y*n+x])continue;zbuf[y*n+x]=z
let k=3*((y+Math.floor(slot/3)*n)*W+x+slot%3*n);col.forEach((val,h)=>rgb[k+h]=Math.min(255,l*val))
}}
})
fs.writeFileSync('rig.ppm',Buffer.concat([Buffer.from('P6\n'+W+' '+H+'\n255\n'),rgb]))
