import * as T from 'three'
import {OrbitControls} from './OrbitControls.js'
import {GLTFLoader} from './GLTFLoader.js'
const shots=[
 ['The promise','Kitchen Before Mira',[-.02,4.75,11],[0,3.8,1.76]],
 ['The breach','Street Before Mira Rift',[0,3.45,12],[0,6.4,-4]],
 ['Last bus','Street Bus Before Mira Regent Blade Rift',[-3.25,2.16,11],[.1,5.48,-2.4]],
 ['Recovery','Street Before',[0,13,.01],[0,.08,0]]
]
export function stage(main,id){
 const i=Number(id)-1 in shots?Number(id)-1:0
 const [title,files,eye,target]=shots[i]
 main.innerHTML='<small>01 / The red thread &nbsp; • &nbsp; 3D blocking study</small><div class="bar"><h2>'+title+'</h2><a href="#story/1">Return to board</a></div><div class="tabs">'+shots.map(([n],j)=>'<a class="'+(j===i?'on':'')+'" href="#stage/'+(j+1)+'">0'+(j+1)+' '+n+'</a>').join('')+'</div><div class="take"><div class="stage"><canvas></canvas><small id="status">Loading set…</small></div><aside><div class="still"></div><small>Storyboard reference</small><p>Orbit the staging model to inspect scale and sightlines. Poses and effects are provisional.</p><button id="reset">Camera reset</button> <button id="stop">Pause</button></aside></div>'
 const get=s=>main.querySelector(s)
 get('.still').style.backgroundPosition=i*100/3+'% center'
 const canvas=get('canvas'),gl=new T.WebGLRenderer({canvas,antialias:true}),scene=new T.Scene(),cam=new T.PerspectiveCamera(47,1,.04,160),controls=new OrbitControls(cam,canvas)
 gl.setPixelRatio(Math.min(devicePixelRatio,1.6))
 gl.shadowMap.enabled=true;gl.shadowMap.type=T.PCFShadowMap
 scene.background=new T.Color(i?0x352332:0x754931);scene.fog=new T.FogExp2(i?0x43314a:0x8d6542,i?.026:.012)
 scene.add(new T.HemisphereLight(i?0xc1d2ff:0xffecdc,0x776066,i?1.45:1.9))
 function point(x,y,z,c,k){const p=new T.PointLight(c,k,45);p.position.set(x,y,z);scene.add(p);return p}
 const key=new T.DirectionalLight(i?0xffcca4:0xffdeb1,2.05);key.position.set(-4,9,6);scene.add(key)
 key.castShadow=true;key.shadow.normalBias=.024;key.shadow.mapSize.set(1024,1024)
 Object.assign(key.shadow.camera,{left:-9,right:9,bottom:-9,top:9});key.shadow.camera.updateProjectionMatrix()
 const glow=point(0,i?7:5,i?-5:-3,0xff712b,i?320:115)
 point(4,5,3,i?0x92afff:0xffb24e,82)
 function reset(){cam.position.set(...eye);controls.target.set(...target);controls.update()}
 get('#reset').onclick=reset;reset()
 let active=true,run=true,clock=0,rain,portal,seal
 get('#stop').onclick=e=>{run=!run;e.target.textContent=run?'Pause':'Play'}
 const obs=new ResizeObserver(()=>{const w=canvas.clientWidth,h=canvas.clientHeight;if(!w||!h)return;gl.setSize(w,h,false);cam.aspect=w/h;cam.fov=2*Math.atan(.436/Math.min(1,w/h))*180/Math.PI;cam.updateProjectionMatrix()});obs.observe(canvas)
 const loader=new GLTFLoader()
 Promise.all(files.split(' ').map(async n=>[n,(await loader.loadAsync('models/'+n+'.glb')).scene])).then(items=>{
  if(!active)return
  const assets=Object.fromEntries(items)
  function put(n,x,y,z,angle=0,s=1){
   const a=assets[n];a.position.set(x,y,z);a.rotation.y=angle;a.scale.setScalar(s)
   a.traverse(o=>{if(o.isMesh){o.castShadow=!['Kitchen','Street','Rift'].includes(n);o.receiveShadow=true}})
   scene.add(a);return a
  }
  put(i?'Street':'Kitchen',0,0,0)
  if(i===0){
   const v=put('Before',-1.98,.02,2.46,1.21),m=put('Mira',1.34,.02,2.67,-1.14,.8)
   v.getObjectByName('Arm_L').rotation.x=-1.32
   m.getObjectByName('Arm_R').rotation.x=-1.69;m.getObjectByName('Arm_L').rotation.x=-1.36
   v.getObjectByName('Head').rotation.x=.24
  }else if(i===1){
   put('Before',-1.58,.07,3.3,Math.PI);put('Mira',1.85,.07,3.5,Math.PI,.78)
   portal=put('Rift',0,12,-15,0,2.58);portal.rotation.z=-.27
  }else if(i===2){
   put('Bus',4.26,.07,-1.61)
   put('Mira',1.02,.14,1.08,1.57,.74)
   const v=put('Before',-1.91,.08,1.3,1.04);v.getObjectByName('Arm_L').rotation.x=-1.41
   put('Regent',-1.05,.07,-10,0,2.46)
   put('Blade',-4,5.35,-4.88,0,1.87).rotation.z=-1.23
   portal=put('Rift',0,14,-20,0,3.64)
  }else{
   const v=put('Before',0,.83,2.6);v.rotation.x=-Math.PI/2
   seal=new T.Group();scene.add(seal)
   for(let j=0;j<4;j++){
    const m=new T.Mesh(new T.RingGeometry(3.47+j*.23,3.5+j*.23,j===2?8:100),new T.MeshBasicMaterial({color:0xb5eaff,side:T.DoubleSide}))
    m.rotation.x=-Math.PI/2;m.position.y=.086;seal.add(m)
   }
   point(0,3,1,0x94baff,64)
  }
  if(i){
   const geo=new T.BufferGeometry(),points=[]
   for(let j=0;j<950;j++){const x=18*Math.sin(45*j),y=j%21,z=17*Math.sin(7*j);points.push(x,y,z,x+.027,y-.43,z)}
   geo.setAttribute('position',new T.Float32BufferAttribute(points,3))
   rain=new T.LineSegments(geo,new T.LineBasicMaterial({color:0xffe6cb,transparent:true,opacity:.28}));scene.add(rain)
  }
  get('#status').textContent='Drag to orbit / Scroll to zoom'
  let last=0
  gl.setAnimationLoop(ms=>{
   if(run)clock+=Math.min(.08,(ms-last)/1000);last=ms
   if(portal){portal.scale.x=portal.scale.y*(1+.067*Math.sin(clock*4));glow.intensity=340+100*Math.sin(clock*6)}
   if(seal)seal.rotation.y=clock*.29
   if(rain)rain.position.y=-(clock*12%5)
   controls.update();gl.render(scene,cam)
  })
 }).catch(e=>{if(active)get('#status').textContent=e.message})
 return ()=>{active=false;gl.setAnimationLoop(null);obs.disconnect();controls.dispose();scene.traverse(o=>{o.geometry?.dispose();o.material?.map?.dispose();o.material?.dispose()});key.shadow.dispose();gl.dispose()}
}

