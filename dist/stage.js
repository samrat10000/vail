import * as T from 'three'
import {OrbitControls} from './OrbitControls.js'
import {GLTFLoader} from './GLTFLoader.js'
import {cuts,titles,names,direct} from './red-thread.js'

export function stage(main,id){
 let t=cuts[+id-1]??0,playing=false,active=true,orbit=false,index=-1,last=0,audio
 main.innerHTML=`<small>01 &nbsp; / &nbsp; MUMBAI, 2026</small><div class="bar"><h2>The red thread</h2><a href="#story/1">Return to board</a></div>
 <section class="cutroom"><div class="monitor"><canvas></canvas><div class="wash"></div><span class="sub"></span><span class="loading">Preparing the street…</span></div>
 <aside><small>CHAPTER 01 &nbsp; / &nbsp; 3D ANIMATIC</small><h2 id="shot"></h2>
 <div class="row"><button id="go" disabled>Play</button><output></output><button id="audio">Sound off</button></div>
 <input type="range" aria-label="Chapter time" min="0" max="20" step=".01" value="${t}">
 <div class="edits">${titles.map((n,j)=>'<button data-shot="'+j+'">0'+(j+1)+' &nbsp; '+n+'</button>').join('')}</div>
 <div class="compare"><div class="still"></div><div><small>BOARD / 9:16</small><p id="note"></p><button id="reset">Inspect in 3D</button></div></div>
 </aside></section>`
 const get=q=>main.querySelector(q),canvas=get('canvas'),slider=get('input'),go=get('#go'),status=get('.loading')
 const gl=new T.WebGLRenderer({canvas,antialias:true}),scene=new T.Scene(),cam=new T.PerspectiveCamera(54,9/16,.05,110),controls=new OrbitControls(cam,canvas)
 gl.setPixelRatio(Math.min(devicePixelRatio,1.75));gl.shadowMap.enabled=true;gl.shadowMap.type=T.PCFShadowMap
 gl.toneMapping=T.ACESFilmicToneMapping;gl.toneMappingExposure=1.2
 controls.enabled=false
 const obs=new ResizeObserver(()=>{if(canvas.clientWidth){gl.setSize(canvas.clientWidth,canvas.clientHeight,false);dirty=true}})
 obs.observe(canvas)
 const buttons=[...main.querySelectorAll('[data-shot]')]
 let frame,dirty=true
 function show(){
  const {i,eye,target,fov,white,caption}=frame(t)
  if(index!==i){
   index=i;get('#shot').textContent=titles[i];get('.still').style.backgroundPosition=i*100/3+'% center'
   get('#note').textContent=['Two short pulls and one long pull.','The sky opens over the viaduct.','Mira boards as the Regent strikes.','The Order retrieves Veil.'][i]
   buttons.forEach((b,j)=>b.classList.toggle('selected',j===i))
  }
  if(!orbit){
   cam.position.set(...eye);cam.fov=fov;cam.updateProjectionMatrix();controls.target.set(...target);controls.update()
  }
  get('.wash').style.opacity=orbit?0:white;get('.sub').textContent=orbit?'':caption
  get('output').textContent=t.toFixed(2)+' / 20 s';slider.value=t;dirty=false
 }
 function stop(){playing=false;go.textContent=t>=20?'Replay':'Play';audio?.suspend()}
 function inspect(on){controls.enabled=orbit=on;get('#reset').textContent=on?'Film camera':'Inspect in 3D';dirty=true}
 function seek(sec){t=sec;stop();inspect(false)}
 buttons.forEach((b,j)=>b.onclick=()=>seek(cuts[j]))
 slider.oninput=()=>seek(+slider.value)
 get('#reset').onclick=()=>{stop();inspect(!orbit)}
 go.onclick=()=>{
  if(playing)return stop()
  if(t>=20)t=0
  inspect(false);playing=true;go.textContent='Pause';last=performance.now()
  audio?.resume()
 }
 get('#audio').onclick=async e=>{
  if(audio){await audio.close();audio=null;e.target.textContent='Sound off';return}
  audio=new AudioContext();e.target.textContent='Sound on'
  if(!playing)audio.suspend()
 }
 function sound(a,b){
  if(!audio)return
  for(const [s,hz,end,d,g] of [[.48,500,170,.1,.06],[1.05,500,170,.1,.06],[1.7,440,115,.5,.06],[4.52,143,31,3,.19],[5.4,71,42,2,.2],[8.46,880,880,.48,.08],[8.77,659,659,.6,.08],[12.8,45,112,1.78,.14],[14.61,110,24,.18,.3],[14.79,880,880,.64,.08],[15.12,659,659,1.28,.07],[17.31,110,440,.85,.09],[18.07,990,660,1.36,.05]]){
   if(s<=a||s>b)continue
   let now=audio.currentTime,o=audio.createOscillator(),gain=audio.createGain()
   o.frequency.setValueAtTime(hz,now);o.frequency.exponentialRampToValueAtTime(end,now+d)
   gain.gain.setValueAtTime(0,now);gain.gain.linearRampToValueAtTime(g,now+.02);gain.gain.exponentialRampToValueAtTime(.0001,now+d)
   o.connect(gain).connect(audio.destination);o.start();o.stop(now+d)
  }
 }
 const loader=new GLTFLoader()
 Promise.all(names.map(async n=>{
  let o=(await loader.loadAsync('models/'+n+'.glb')).scene
  o.traverse(x=>{if(x.isMesh){x.castShadow=!['Street','Kitchen','Rift'].includes(n);x.receiveShadow=true}})
  return [n,o]
 })).then(entries=>{
  if(!active)return
  frame=direct(scene,Object.fromEntries(entries));show();status.hidden=true;go.disabled=false
  controls.addEventListener('change',()=>{if(orbit)dirty=true})
  dirty=true
  gl.setAnimationLoop(now=>{
   if(playing){
    let start=t;t=Math.min(20,t+Math.max(0,Math.min(.12,(now-last)/1000)));sound(start,t)
    dirty=true;if(t>=20)stop()
   }
   last=now
   if(dirty){show();gl.render(scene,cam)}
  })
 }).catch(e=>{status.textContent=e.message})
 return ()=>{active=false;audio?.close();gl.setAnimationLoop(null);obs.disconnect();controls.dispose();scene.traverse(o=>{o.geometry?.dispose();o.material?.map?.dispose();o.material?.dispose();o.shadow?.dispose();if(o.isInstancedMesh)o.dispose()});gl.dispose()}
}
