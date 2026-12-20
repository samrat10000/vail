// Bake named moves from dist/combat.js to tex/moves.json so Blender plays the repo's own choreography.
// node moves.mjs   Each sample holds local position and quaternion (three.js axes) for the seven pivots, 120 Hz.
import {readFileSync,writeFileSync} from 'node:fs'
import {pathToFileURL} from 'node:url'
import path from 'node:path'
const here=path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Z]:)/i,'$1')),D=path.resolve(here,'../../../dist')
const url=f=>JSON.stringify(pathToFileURL(path.join(D,f)).href)
const T=await import(JSON.parse(url('three.module.min.js')))
const src=readFileSync(path.join(D,'combat.js'),'utf8').replace("'three'",url('three.module.min.js')).replace("'./actions.js'",url('actions.js'))
const {moves,fighter}=await import('data:text/javascript;base64,'+Buffer.from(src).toString('base64'))
const want=['Rage ignition','Zero gravity','Gravity well','Solar lance','Orbit breaker','Starfall','World ender'],out={}
const b=readFileSync(path.join(D,'models/Veil.glb')),g=JSON.parse(b.subarray(20,20+b.readUInt32LE(12)))
const P=['Root','Torso','Head','Arm_L','Arm_R','Leg_L','Leg_R']
const objs=g.nodes.map(n=>{const o=new T.Group();o.name=n.name;o.position.fromArray(n.translation);return o})
g.nodes.forEach((n,i)=>n.children?.forEach(j=>{if(P.includes(objs[j].name))objs[i].add(objs[j])}))
const f=fighter(objs[0],new T.Scene(),new T.OrthographicCamera()),r=x=>+x.toFixed(5)
for(const name of want){
 const m=moves.find(a=>a.name===name);if(!m)throw Error(name);const s=[]
 for(let i=0;i<=Math.ceil(m.duration*120);i++){f.draw(m,Math.min(i/120,m.duration),0);s.push(P.map(n=>{const o=objs[0].name===n?objs[0]:objs[0].getObjectByName(n);return[...o.position.toArray(),...o.quaternion.toArray()].map(r)}))}
 out[name]={duration:m.duration,hits:m.hits,samples:s};console.log(name,m.duration,JSON.stringify(m.hits))
}
writeFileSync(path.join(here,'tex/moves.json'),JSON.stringify({pivots:P,moves:out}))
