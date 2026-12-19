import * as T from './three.module.min.js'
import {edit} from './edit.js'
export const cuts=[0,14,31,48], titles=['The promise','The breach','Last bus','Recovery']
export const names='Kitchen Street Before Mira Thread Bus Regent Blade Rift Hound'.split(' ')
const {sin,cos,PI}=Math, V=(...a)=>new T.Vector3(...a)
const ease=(x,a,b)=>T.MathUtils.smoothstep(x,a,b)
const part=(o,n)=>{let p=o.getObjectByName(n);if(!p)throw Error(n+' missing');return p}
export function direct(scene,A){
 const {Kitchen,Street,Before:v,Mira:m,Thread,Bus,Regent:k,Blade,Rift,Hound}=A
 const arm=part(v,'Arm_L'),hand=part(k,'Arm_L'),head=part(v,'Head')
 scene.add(Kitchen,Street,v,m,Bus,k,Rift,Hound)
 hand.add(Blade);Blade.position.set(0,-1.84,.15);Blade.scale.setScalar(.82)
 arm.add(Thread);Thread.position.y=-1.747;Thread.rotation.y=PI*.6
 const pack=[Hound,...Array.from({length:4},()=>Hound.clone())]
 scene.add(...pack.slice(1))
 const seal=new T.Group();scene.add(seal)
 const line=new T.MeshBasicMaterial({color:0x99eaff,transparent:true,side:T.DoubleSide,depthWrite:false})
 function arc(r,w,n,start=0,span=2*PI){
  const a=new T.Mesh(new T.RingGeometry(r,r+w,n,1,start,span),line)
  a.rotation.x=-PI/2;seal.add(a)
 }
 for(let r of [3.2,3.48,3.77])arc(r,.026,128)
 for(let j=0;j<64;j++)arc(3.51,j%8?.09:.23,2,j*PI/32,.012)
 for(let j=0;j<2;j++)arc(2.85,.036,4,j*PI/4)
 seal.position.y=.055
 const shards=new T.InstancedMesh(new T.OctahedronGeometry(1),new T.MeshStandardMaterial({color:0x482336,emissive:0x611e07}),110)
 const dust=new T.InstancedMesh(new T.BoxGeometry(1,1,1),line,190)
 const tmp=new T.Object3D()
 scene.add(shards,dust)
 const rainGeo=new T.BufferGeometry(),pts=[]
 for(let j=0;j<2100;j++){
  let x=12*sin(j*119.71),z=18*cos(j*56.31),y=24*((j*.618034)%1)
  pts.push(x,y,z,x+.048,y-.64,z+.01)
 }
 rainGeo.setAttribute('position',new T.Float32BufferAttribute(pts,3))
 const rain=new T.LineSegments(rainGeo,new T.LineBasicMaterial({color:0xbedaf4,transparent:true,opacity:.22,depthWrite:false}))
 scene.add(rain)
 const sky=new T.HemisphereLight(0xc1d2ff,0x705a66,1.25)
 const key=new T.DirectionalLight(0xffdfbc,2)
 key.position.set(-5,10,7);key.castShadow=true;key.shadow.mapSize.set(1536,1536);key.shadow.normalBias=.022
 Object.assign(key.shadow.camera,{left:-10,right:10,top:11,bottom:-11});key.shadow.camera.updateProjectionMatrix()
 const flare=new T.PointLight(0xff5421,300,55),fill=new T.PointLight(0xffc66d,95,22)
 scene.add(sky,key,flare,fill)
 scene.background=new T.Color();scene.fog=new T.FogExp2()
 const pose=(o,x,y,z,yaw=0,s=1)=>{o.position.set(x,y,z);o.rotation.set(0,yaw,0);o.scale.setScalar(s)}
 function stride(o,u,f){
  for(let side of ['L','R']){
   const q=sin(u)*(side==='L'?1:-1)*f
   part(o,'Leg_'+side).rotation.x=q
   part(o,'Arm_'+side).rotation.set(-q*.72,0,0)
  }
  o.position.y+=.12*f*Math.abs(cos(u))
 }
 return function frame(seconds){
  const shot=edit(seconds),t=shot.pose
  const i=t<4?0:t<9?1:t<15?2:3,u=t-[0,4,9,15][i],home=i===0,impact=ease(seconds,45.6,47.36)
  let white=0
  Kitchen.visible=home;Street.visible=rain.visible=!home
  const drops=rainGeo.attributes.position
  for(let j=0;j<drops.count;j+=2){
   const h=24*((j*.309017+100-seconds*(.55+.13*sin(j)))%1)
   drops.setY(j,h);drops.setY(j+1,h-.29-.14*cos(j))
  }
  drops.needsUpdate=true;rain.material.opacity=i===3?.095:.18
  Bus.visible=k.visible=i===2;Rift.visible=shards.visible=i===1||i===2
  seal.visible=dust.visible=i===3;v.visible=true;m.visible=i!==3
  for(const h of pack)h.visible=i===1
  scene.background.set(home?0x885333:i===3?0x111c2b:0x432037)
  scene.fog.color.copy(scene.background);scene.fog.density=home?.014:.024
  key.color.set(home?0xffd6a1:0xabcfff);sky.intensity=home?1.7:1.12
  fill.position.set(3,5,4);fill.color.set(home?0xffc66d:0x89bfff)
  flare.position.set(0,6,-4);flare.color.set(0xff6329);flare.intensity=home?110:360
  stride(v,0,0);stride(m,0,0);head.rotation.set(0,0,0);part(m,'Head').rotation.set(0,0,0)
  Thread.scale.setScalar(1.02)
  if(home){
   let pull=0
   for(const [a,d] of [[.42,.32],[1,.32],[1.61,.86]])pull+=sin(PI*ease(t,a,a+d))
   const back=ease(t,1.93,3.96)
   pose(v,-1.82,.02,3.45,PI/2);pose(m,1.72,.02,3.78,-PI/2,.8)
   arm.rotation.x=-1.16-.064*pull
   part(m,'Arm_R').rotation.x=-1.59+.14*pull
   part(m,'Arm_L').rotation.x=-.62+.38*back
   part(m,'Head').rotation.x=.12-.4*back;head.rotation.x=.36-.21*back+.046*sin(seconds*2.1);head.rotation.y=-.08*sin(seconds*.87)
   head.rotation.x-=.18*ease(seconds,7,9.75);head.rotation.x+=.13*sin(PI*ease(seconds,10.1,11.31))
   head.rotation.y-=.21*ease(seconds,7.1,9.7)
   part(m,'Head').rotation.y=.22*ease(seconds,6.8,7.65)
   Thread.scale.setScalar(1.09-.07*pull-.06*ease(t,2,2.5))
  }else if(i<3){
   const open=ease(t,4.49,6.59),wave=.03*sin(t*6)
   pose(Rift,0,11.4,-16,0,2.87);Rift.rotation.z=-.23
   Rift.scale.x*=.002+open*(1+wave);Rift.visible=t>4.49
   flare.intensity=18+open*(470+105*sin(t*5)+650*sin(PI*ease(t,5,5.6)))
   shards.visible=Rift.visible
   for(let j=0;j<110;j++){
    const a=j*2.4+t*.24,r=1+(j%17)*.06
    tmp.position.set(5.1*cos(a)*r*open,11+9*sin(a)*r,-14+(j%13)*.52)
    tmp.rotation.set(a,t,j);tmp.scale.setScalar(open*(.036+.057*(j%5)))
    tmp.updateMatrix();shards.setMatrixAt(j,tmp.matrix)
   }
   shards.instanceMatrix.needsUpdate=true;shards.frustumCulled=false
   if(i===1){
    const stop=ease(u,0,1.62),lift=ease(u,.56,3.24)
    pose(v,-1.57,.05,4-2*stop,PI);pose(m,1.67,.05,4.14-2*stop,PI,.78)
    stride(v,u*6,.34*(1-stop));stride(m,u*7,.45*(1-stop))
    head.rotation.x=-.53*lift;part(m,'Head').rotation.x=-.64*lift
    const turn=ease(seconds,25.65,27.2),run=ease(seconds,26.33,31)
    if(seconds>25.65){
     const stridePhase=(seconds-26.33)*8.8,pace=sin(PI*run)**.46
     v.rotation.y=PI-PI*turn+PI*.5*ease(seconds,29.6,31)
     m.rotation.y=PI-PI*ease(seconds,26,27.38)+PI*.5*ease(seconds,29.6,31)
     v.position.z+=8.62*run;m.position.z+=8.56*run
     v.position.x-=.81*run;m.position.x-=1.71*run
     stride(v,stridePhase,.57*pace);stride(m,stridePhase*1.16,.66*pace)
     head.rotation.x=-.53*(1-turn)+.14*pace
     head.rotation.y=-.68*sin(PI*turn)
     part(m,'Head').rotation.x=-.64*(1-turn)+.17*pace
     Bus.visible=true;pose(Bus,4.2,.04,8.6)
     part(Bus,'Door_A').position.z=-1.09;part(Bus,'Door_B').position.z=5.29
    }
    pack.forEach((h,j)=>{
     const a=u-1.13-.34*j,g=a*10+j
     h.visible=a>0
     pose(h,[-.5,3.55,-4.4,1.65,-2.3][j],.06+7*(1-ease(a,0,.91))+.12*Math.abs(sin(g)),-15.6+3.5*a+5.8*run,0,.68)
     for(const n of ['Fore_L','Rear_R','Rear_L','Fore_R']){
      const q=sin(g)*(n==='Fore_L'||n==='Rear_R'?1:-1)
      part(h,n).rotation.x=q*.56;part(h,n+'Hock').rotation.x=-.42*Math.max(q,0)
     }
     part(h,'Spine').rotation.x=.1*cos(g);part(h,'Skull').rotation.x=-.09*cos(g);part(h,'Jaw').rotation.x=.29+.23*sin(g);part(h,'Tail').rotation.x=.26*cos(g)
    })
   }else{
    const board=ease(u,1.22,4.38),door=1-.42*ease(u,0,.84)+.42*ease(u,.84,1.54)-ease(u,4.41,5.56)
    const push=ease(u,.7,1.7),reach=ease(u,1.2,2.63)
    pose(Bus,4.2,.04,-1.4+1.7*ease(u,5.25,6))
    part(Bus,'Door_A').position.z=1.05-2.14*door;part(Bus,'Door_B').position.z=3.15+2.14*door
    pose(m,-.04+4.53*board,.06+1.06*ease(board,.12,.4)+.46*ease(board,.42,.8),.7,PI/2,.71)
    stride(m,u*8,.46*sin(PI*board));part(m,'Head').rotation.y=-1.49*ease(u,2.82,3.67);m.rotation.y-=1.38*ease(u,2.89,3.75)
    pose(v,-2.38+1.29*reach,.05,.62,PI/2-.46*impact)
    stride(v,u*6,.27*sin(PI*reach));arm.rotation.x=-.11-.74*push+.57*impact
    head.rotation.y=.04+1.19*ease(u,4.12,4.85)
    pose(k,.07,.04,-11+2.6*ease(u,0,4.1),0,2.22)
    hand.rotation.x=-1.46-1.05*ease(u,.2,3.84)+1.19*impact
    // Inverse-transform the strike target into the rotating grip.
    const tip=hand.worldToLocal(V(-1.12,3.45,.64)).sub(Blade.position)
    Blade.quaternion.setFromUnitVectors(V(0,1,0),tip.normalize())
    const raised=new T.Quaternion().setFromEuler(new T.Euler(-hand.rotation.x+.21,0,.24))
    Blade.quaternion.slerp(raised,1-impact)
    Blade.scale.set(.92,.656,.92)
    part(k,'Head').rotation.x=.32
    white=ease(seconds,47.42,47.73)
   }
  }else{
   const pulse=ease(u,.4,1.93),lift=ease(u,2.31,3.19)
   pose(v,0,.89+lift*.89,2.72);v.rotation.x=-PI/2
   arm.rotation.z=-.21;part(v,'Arm_R').rotation.z=.22
   v.visible=u<3.06
   seal.rotation.y=.26*u+lift*1.7;seal.scale.setScalar(.06+.94*pulse-.99*ease(u,3.45,4.51))
   line.opacity=pulse*(1-ease(u,3.58,4.29))
   for(let j=0;j<190;j++){
    let a=j*2.4+u,r=(j%37)/11,y=(j*.618+u*.57)%1
    tmp.position.set(r*cos(a),y*(.4+lift*6),r*sin(a))
    tmp.scale.set(.021,.14*y+.02,.021);tmp.updateMatrix();dust.setMatrixAt(j,tmp.matrix)
   }
   dust.frustumCulled=false;dust.instanceMatrix.needsUpdate=true
   flare.color.set(0x73dfff);flare.position.set(0,3,0);flare.intensity=18+line.opacity*(82+lift*319)
   white=Math.max(1-ease(u,0,.39),ease(u,2.8,3.04)*(1-ease(u,3.12,3.46)))
  }
  for(const [actor,phase] of [[v,.5],[m,1.2]]){
   const blink=Math.pow(Math.max(0,cos(seconds*1.89+phase)),180)
   part(actor,'Mouth').scale.y=i===0?1:i===3?.15:-1.35
   if(shot.caption&&actor===(seconds<10?m:v))part(actor,'Mouth').scale.y=1.1+1.5*sin(seconds*16)
   part(actor,'Eyelids').scale.y=(i===3&&actor===v)?.075:1-.93*blink
   part(actor,'Expression').position.y=.68+(i===0?.014:.074)+.012*sin(phase+seconds*3)
  }
  if(seconds>=58){
   Kitchen.visible=true;Street.visible=seal.visible=dust.visible=rain.visible=false
   fill.color.set(0x5384cd);flare.intensity=22
  }
  return {...shot,i,white}
 }
}

