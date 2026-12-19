import {modelURL} from './models.js'
import {lightRoom,rainMirror,steam,disposeMaps} from './finish.js'
import {stage} from './stage.js'
import * as T from 'three'
import {OrbitControls} from './OrbitControls.js'
import {GLTFLoader} from './GLTFLoader.js'
import {moves,fighter} from './combat.js'
import {awaken} from './veil-fx.js'
const {chapters,catalog,next}=await (await fetch('season.json')).json()
const $=s=>document.querySelector(s),main=$('main'),num=n=>String(n).padStart(2,'0')
const nav={story:'Chapters',cast:'Characters',props:'Props & FX',sets:'Locations',future:'Season 2',guide:'Build notes'}
const type=i=>i<9?'cast':i<17?'props':'sets'
let cleanup=()=>{},version=0
const item=id=>catalog.findIndex(a=>a[0]===id)
const link=id=>'<a class="btn" href="#'+type(item(id))+'/'+id+'">'+catalog[item(id)][1]+' ↗</a>'
function route(){
 cleanup();cleanup=()=>{};version++
 const [raw,id]=location.hash.slice(1).split('/'),page=Object.hasOwn(nav,raw)?raw:'story'
 $('nav').innerHTML=Object.keys(nav).map(k=>'<a class="'+(page===k?'on':'')+'" href="#'+k+'">'+nav[k]+'</a>').join('')
 if(raw==='stage'){cleanup=stage(main,id)}else if(page==='story'){
 const i=chapters[+id-1]?+id-1:0,[title,place,assets,summary,...shots]=chapters[i],url='boards/'+num(i+1)+'.png'
 main.innerHTML='<div class="tabs">'+chapters.map(([n],j)=>'<a title="'+n+'" class="'+(j===i?'on':'')+'" href="#story/'+(j+1)+'">'+num(j+1)+'</a>').join('')+'</div><div class="row"><div><small>SEASON 01 &nbsp; / &nbsp; CHAPTER '+num(i+1)+' &nbsp; / &nbsp; '+place+'</small><h1>'+title+'</h1></div><div class="buttons"><a class="btn" href="'+url+'" download="Veil-'+num(i+1)+'.png">Board PNG ↓</a><a class="btn primary" href="'+(i===9?'#future':'#story/'+(i+2))+'">'+(i===9?'Season 2':'Next chapter')+' →</a></div></div><p>'+summary+'</p><div class="board">'+shots.map((s,j)=>'<button class="panel" aria-label="Enlarge shot '+(j+1)+'" style="background-image:url('+url+');background-position:'+j*100/3+'% center"><b>'+num(i+1)+' / '+num(j+1)+'</b></button>').join('')+'</div><div class="notes">'+shots.map((s,j)=>'<article><small>'+(i?['00–04','04–09','09–15','15–20']:['00–14','14–31','31–48','48–60'])[j]+' s</small><p>'+s+'</p></article>').join('')+'</div><div class="bar"><h3>In this chapter</h3><span>'+(i?20:60)+' SEC &nbsp; / &nbsp; 9:16</span></div><div class="buttons">'+assets.split(' ').map(link).join('')+'</div>'
 if(!i)main.querySelector('.buttons').insertAdjacentHTML('afterbegin','<a class="btn primary" href="#stage/1">Watch Chapter 1 · 60s</a>')
 document.querySelectorAll('.panel').forEach(b=>b.onclick=()=>{$('#large').style.cssText=b.style.cssText;$('dialog').showModal()})
 $('.tabs .on').scrollIntoView({block:'nearest',inline:'nearest'})
 }else if(page==='future'||page==='guide'){
 const future=page==='future'
 main.innerHTML='<small>'+(future?'Season 02 / Development':'Studio / Handoff')+'</small><h1>'+(future?'The drowned line':'Production desk')+'</h1>'+(future?'<p>Proposed story threads for the room. Season one closes at breakfast.</p>':'<p>One finished base rig, seven revised humanoid rigs, an articulated creature study, eight revised props and seven set or vehicle studies. Select any asset to see its next pass.</p><div class="links">'+['AGENTS.md','SEASON.md','ASSETS.md','ACTIONS.md','SEASON-2.md'].map(f=>'<a href="'+f+'" download>'+f+' ↓</a>').join('')+'<a href="https://github.com/samrat10000/vail">GitHub ↗</a></div>')+(future?next:catalog.map(([id,n,r,d])=>[link(id),d])).map(([n,d])=>'<div class="entry"><h3>'+n+'</h3><p>'+d+'</p></div>').join('')
 }else{
 const list=catalog.filter((a,i)=>type(i)===page),[key,n,role,d]=list.find(a=>a[0]===id)||list[0],rig=item(key)<8
 main.innerHTML='<small>Asset library / '+nav[page]+'</small><div class="bar"><h3>'+list.length+' models</h3><a class="btn" download href="'+modelURL(key)+'">Download GLB ↓</a></div><div class="viewer"><div class="rail">'+list.map(([k,name],i)=>'<button class="'+(key===k?'on':'')+'" data-key="'+k+'">'+num(i+1)+' &nbsp; '+name+'</button>').join('')+'</div><div class="stage"><canvas></canvas><small id="status">Loading geometry…</small></div><aside><small>'+role+'</small><h2>'+n+'</h2><p>'+d+'</p><div class="buttons"><button id="front">Front</button><button id="spin">Spin</button><button id="reset">Reset</button></div><br><div id="motion"></div><div class="links">'+chapters.map((c,i)=>c[2].split(' ').includes(key)?'<a href="#story/'+(i+1)+'">Ch '+num(i+1)+'</a>':'').join('')+'</div></aside></div>'
 document.querySelectorAll('.rail button').forEach(b=>b.onclick=()=>location.hash=page+'/'+b.dataset.key)
 $('.rail .on').scrollIntoView({block:'nearest',inline:'nearest'})
 preview(key,rig,version).catch(e=>{if($('#status'))$('#status').textContent=e.message})
 }
 window.scrollTo(0,0)
}
$('#close').onclick=()=>$('dialog').close()
window.onhashchange=route
route()
async function preview(key,rig,v){
 const canvas=$('canvas')
 const context=canvas.getContext('webgl2',{antialias:true,alpha:true})
 if(!context){
  const at={Before:10.52,Mira:38.85,Bus:31.28,Kitchen:1.12,Street:18.75,Blade:43.52,Regent:42.12,Hound:24.23,Rift:21.65,Thread:3.21}[key]
  for(const id of ['front','spin','reset'])$('#'+id).hidden=true
  $('#status').textContent='3D orbit needs WebGL 2. The GLB is available above.'
  if(at!=null){
   const video=document.createElement('video')
   video.playsInline=true;video.muted=true;video.controls=true;video.preload='auto'
   video.style='width:100%;height:calc(100% - 48px);position:absolute;object-fit:contain'
   video.onloadedmetadata=()=>video.currentTime=at
   video.src='Red-Thread.mp4?v=cut60'
   canvas.replaceWith(video)
   $('#motion').textContent='Chapter 1 film preview'
   cleanup=()=>video.pause()
  }
  return
 }
 const gl=new T.WebGLRenderer({canvas,context,antialias:true,alpha:true}),scene=new T.Scene(),cam=new T.PerspectiveCamera(32,1,.03,240)
 gl.setPixelRatio(Math.min(devicePixelRatio,1.6))
 const orbit=new OrbitControls(cam,canvas)
 let f,fx,m,elapsed=0,run=true,last=0,obs
 let reflection,mist,clearRoom,doors=0,open=false
 cleanup=()=>{clearRoom?.();reflection?.dispose();gl.setAnimationLoop(null);obs?.disconnect();orbit.dispose();f?.dispose();fx?.dispose();scene.traverse(o=>{o.geometry?.dispose();disposeMaps(o)});gl.dispose()}
 const model=(await new GLTFLoader().loadAsync(modelURL(key))).scene
 if(v!==version)return
 if(['Before','Mira','Kitchen','Street','Bus','Blade','Rift','Hound','Regent','Thread'].includes(key)){
  clearRoom=lightRoom(scene)
  gl.toneMapping=T.ACESFilmicToneMapping;gl.toneMappingExposure=1.2
 }
 if(key==='Kitchen')mist=steam(model)
 if(key==='Bus'){
  $('#motion').innerHTML='<button id="doors">Open doors</button>'
  $('#doors').onclick=e=>{open=!open;e.target.textContent=open?'Close doors':'Open doors'}
 }
 scene.add(model,new T.HemisphereLight(0xe4efff,0x897a82,1.75))
 for(const [x,y,z,c,p] of [[4,7,5,0xffe0b7,2.9],[-5,4,-3,0x85bcff,4],[-3,1,4,0xb6ccff,1]]){
  const l=new T.DirectionalLight(c,p);l.position.set(x,y,z);scene.add(l)
 }
 const keyLight=new T.DirectionalLight(0xffddbd,1.35)
 keyLight.position.set(-4,9,5);scene.add(keyLight)
 gl.shadowMap.enabled=true;gl.shadowMap.type=T.PCFShadowMap
 keyLight.castShadow=true;keyLight.shadow.normalBias=.023
 keyLight.shadow.mapSize.set(1024,1024)
 scene.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true}})
 const bounds=new T.Box3().setFromObject(model),focus=bounds.getCenter(new T.Vector3()),radius=bounds.getSize(new T.Vector3()).length()/2
 let snarl=true
 if(rig||key==='Hound'){
  const floor=new T.Mesh(new T.PlaneGeometry(40,40),new T.ShadowMaterial({opacity:.39}))
  floor.position.y=bounds.min.y-.02;floor.rotation.x=-Math.PI/2;floor.receiveShadow=true;scene.add(floor)
 }
 if(key==='Hound'){
  $('#motion').innerHTML='<button id="growl">Pause snarl</button>'
  $('#growl').onclick=e=>{snarl=!snarl;e.target.textContent=snarl?'Pause snarl':'Play snarl'}
 }
 function view(front=false){
  const distance=(rig?(m?5.35:3.5):radius*1.09)/(Math.sin(.279)*Math.min(1,cam.aspect))
  orbit.target.copy(focus);if(m)orbit.target.y+=.47
  cam.position.set(front?0:m?.79:key==='Hound'?.96:.38,front?0:rig?.12:.46,1).normalize().multiplyScalar(distance).add(orbit.target);orbit.update()
 }
 obs=new ResizeObserver(()=>{const w=canvas.clientWidth,h=canvas.clientHeight;if(!w||!h)return;gl.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix();view()});obs.observe(canvas)
 $('#front').onclick=()=>{orbit.autoRotate=false;view(true)}
 $('#reset').onclick=()=>{orbit.autoRotate=false;view()}
 $('#spin').onclick=()=>orbit.autoRotate=!orbit.autoRotate
 $('#status').textContent='Orbit • Drag   /   Zoom • Scroll'
 if(rig){
  $('#motion').innerHTML='<small>Motion / 100 actions</small><select aria-label="Action" id="act"><option value="">Neutral</option>'+[...new Set(moves.map(x=>x.group))].map(g=>'<optgroup label="'+g+'">'+moves.map((a,i)=>a.group===g?'<option value="'+i+'">'+a.name+'</option>':'').join('')+'</optgroup>').join('')+'</select><div id="transport" hidden><input aria-label="Timeline" type="range" min="0" step=".001" id="time"><div class="buttons"><button id="play">Pause</button><button id="again">Restart</button></div><select id="rate" aria-label="Speed"><option value="1">1× speed</option><option value=".5">½ speed</option><option value=".25">¼ speed</option></select></div>'+(key==='Veil'?'<small>Power</small><select id="power" aria-label="Power"><option>Power off</option><option>Void eclipse</option><option>Crystal orbit</option><option>Chain seals</option><option>Storm surge</option><option>Ascension</option><option>Rage aura</option></select>':'')
  const play=x=>{run=x;$('#play').textContent=run?'Pause':'Play'}
  $('#act').onchange=e=>{f?.dispose();f=null;m=moves[parseInt(e.target.value)];elapsed=0;play(true);$('#transport').hidden=!m;if(m){f=fighter(model,scene,cam);$('#time').max=m.duration}view()}
  $('#play').onclick=()=>play(!run);$('#again').onclick=()=>{elapsed=0;play(true)}
  $('#time').oninput=e=>{elapsed=+e.target.value;play(false)}
  if($('#power'))$('#power').onchange=e=>{fx?.dispose();fx=e.target.selectedIndex?awaken(scene,model,e.target.selectedIndex,cam):null}
 }
 if(key==='Street')reflection=rainMirror(gl,scene,model)
 let clock=0
 gl.setAnimationLoop(ms=>{
  const dt=Math.min(.075,(ms-last)/1000);last=ms
  if(run){clock+=dt;if(m)elapsed=(elapsed+dt*Number($('#rate').value))%m.duration}
  if(m){f.draw(m,elapsed,0x65caff);$('#time').value=elapsed}
  if(key==='Hound'&&snarl){
   model.getObjectByName('Jaw').rotation.x=.13+.13*Math.sin(clock*4)
   model.getObjectByName('Skull').rotation.y=.15*Math.sin(clock*1.7)
   model.getObjectByName('Spine').position.y=1.76+.022*Math.sin(clock*3)
   model.getObjectByName('Tail').rotation.y=.18*Math.cos(clock*2)
  }
  fx?.update(clock,!m,!!m);orbit.update()
  if(key==='Bus'){
   doors=T.MathUtils.damp(doors,Number(open),6,dt)
   model.getObjectByName('Door_A').position.z=1.05-2.14*doors
   model.getObjectByName('Door_B').position.z=3.15+2.14*doors
  }
  mist?.(clock);reflection?.update(cam,clock);gl.render(scene,cam)
 })
}
