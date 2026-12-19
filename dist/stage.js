import {sequence,duration} from './edit.js'
import {modelURL} from './models.js'
import {lightRoom,rainMirror,steam,disposeMaps} from './finish.js'
import * as T from 'three'
import {OrbitControls} from './OrbitControls.js'
import {GLTFLoader} from './GLTFLoader.js'
import {cuts,titles,names,direct} from './red-thread.js'

export function stage(main,id,interactive=false,at=cuts[+id-1]??0){
 if(!interactive){
  main.innerHTML=`<small>01 &nbsp; / &nbsp; MUMBAI, 2026</small><div class="bar"><h2>The red thread</h2><a href="#story/1">Return to board</a></div>
  <section class="cutroom film"><div class="monitor"><video playsinline controls preload="auto" src="Red-Thread.mp4"></video></div>
  <aside><small>CHAPTER 01 &nbsp; / &nbsp; DIRECTOR’S CUT</small><h2 id="shot">The promise</h2>
  <div class="row"><button id="go">Play film</button><output></output><a href="Red-Thread.mp4" download>Save MP4 ↓</a></div>
  <select id="angles" aria-label="Camera cut">${sequence.slice(0,-1).map(([s,,n],j)=>'<option value="'+s+'">'+String(j+1).padStart(2,'0')+' &nbsp; '+n+' &nbsp; / &nbsp; '+s+'s</option>').join('')}</select>
  <div class="edits">${titles.map((n,j)=>'<button data-shot="'+j+'">0'+(j+1)+' &nbsp; '+n+'</button>').join('')}</div>
  <div class="compare"><div class="still"></div><div><small>BOARD / 9:16</small><p id="note"></p><button id="inspect">Inspect in 3D</button><p id="fallback"></p></div></div>
  </aside></section>`
  const el=q=>main.querySelector(q),video=el('video'),angles=el('#angles'),buttons=[...main.querySelectorAll('[data-shot]')]
  let dispose
  function update(t){
   const i=cuts.findLastIndex(c=>c<=t)
   el('#shot').textContent=titles[i]
   el('output').textContent=t.toFixed(1)+' / 42 s'
   el('.still').style.backgroundPosition=i*100/3+'% center'
   el('#note').textContent=['Two short pulls and one long pull.','The sky opens over the viaduct.','Mira boards as the Regent strikes.','The Order retrieves Veil.'][i]
   angles.selectedIndex=Math.min(sequence.length-2,sequence.findLastIndex(([s])=>s<=t))
   buttons.forEach((b,j)=>b.classList.toggle('selected',i===j))
  }
  function seek(t){video.currentTime=t;update(t)}
  update(at)
  video.onloadedmetadata=()=>seek(at)
  video.ontimeupdate=()=>update(video.currentTime)
  video.onplay=()=>el('#go').textContent='Pause'
  video.onpause=()=>el('#go').textContent=video.ended?'Replay':'Play film'
  video.onerror=()=>{el('#fallback').textContent='Video unavailable. Try the 3D camera.'}
  el('#go').onclick=()=>video.paused?video.play():video.pause()
  angles.onchange=()=>seek(+angles.value)
  buttons.forEach((b,j)=>b.onclick=()=>seek(cuts[j]))
  el('#inspect').onclick=()=>{
   const check=document.createElement('canvas').getContext('webgl2')
   if(!check){el('#fallback').textContent='3D inspection needs WebGL 2. You can still play the film and select any shot.';return}
   check.getExtension('WEBGL_lose_context')?.loseContext()
   video.pause();video.ontimeupdate=null;video.onpause=null
   dispose=stage(main,id,true,video.currentTime)
  }
  return ()=>{video.onpause=null;video.ontimeupdate=null;video.onerror=null;video.pause();dispose?.()}
 }

 let ambience
 let t=at,playing=false,active=true,orbit=false,index=-1,last=0,audio
 main.innerHTML=`<small>01 &nbsp; / &nbsp; MUMBAI, 2026</small><div class="bar"><h2>The red thread</h2><a href="#story/1">Return to board</a></div>
 <section class="cutroom"><div class="monitor"><canvas></canvas><div class="wash"></div><span class="sub"></span><span class="loading">Preparing the street…</span></div>
 <aside><small>CHAPTER 01 &nbsp; / &nbsp; DIRECTOR’S CUT</small><h2 id="shot"></h2>
 <div class="row"><button id="go" disabled>Play</button><output></output><button id="audio">Sound off</button></div>
 <input type="range" aria-label="Chapter time" min="0" max="42" step=".01" value="${t}">
 <select aria-label="Camera cut" id="angles">${sequence.slice(0,-1).map(([s,,n],j)=>'<option value="'+s+'">'+String(j+1).padStart(2,'0')+' &nbsp; '+n+' &nbsp; / &nbsp; '+s+'s</option>').join('')}</select>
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
 const clearRoom=lightRoom(scene)
 let again,frame,reflection,mist,dirty=true
 function show(){
  const {i,eye,target,fov,white,caption,idx}=frame(t)
  if(get('#angles').selectedIndex!==idx)get('#angles').selectedIndex=idx
  canvas.style.opacity=orbit?1:Math.min(1,t<.01?1:(duration-t)*1.32)
  if(index!==i){
   index=i;get('#shot').textContent=titles[i];get('.still').style.backgroundPosition=i*100/3+'% center'
   get('#note').textContent=['Two short pulls and one long pull.','The sky opens over the viaduct.','Mira boards as the Regent strikes.','The Order retrieves Veil.'][i]
   buttons.forEach((b,j)=>b.classList.toggle('selected',j===i))
  }
  if(!orbit){
   cam.position.set(...eye);cam.fov=fov;cam.updateProjectionMatrix();controls.target.set(...target);controls.update()
  }
  get('.wash').style.opacity=orbit?0:white;get('.sub').textContent=orbit?'':caption
  get('output').textContent=t.toFixed(2)+' / 42 s';slider.value=t;dirty=false
 }
 function stop(){playing=false;go.textContent=t>=duration?'Replay':'Play';audio?.suspend()}
 function inspect(on){controls.enabled=orbit=on;get('#reset').textContent=on?'Film camera':'Inspect in 3D';dirty=true}
 function seek(sec){t=sec;stop();inspect(false)}
 buttons.forEach((b,j)=>b.onclick=()=>seek(cuts[j]))
 get("#angles").onchange=e=>seek(+e.target.value)
 slider.oninput=()=>seek(+slider.value)
 get('#reset').onclick=()=>{stop();inspect(!orbit)}
 go.onclick=()=>{
  if(playing)return stop()
  if(t>=duration)t=0
  inspect(false);playing=true;go.textContent='Pause';last=performance.now()
  audio?.resume()
 }
 get('#audio').onclick=async e=>{
  if(audio){await audio.close();audio=null;e.target.textContent='Sound off';return}
  audio=new AudioContext()
  const noise=audio.createBuffer(1,3*audio.sampleRate,audio.sampleRate),data=noise.getChannelData(0)
  for(let j=0;j<data.length;j++)data[j]=Math.random()*2-1
  const bed=audio.createBufferSource(),filter=audio.createBiquadFilter()
  bed.buffer=noise;bed.loop=true;filter.type='lowpass';filter.frequency.value=2300
  ambience=audio.createGain();ambience.gain.value=0;bed.connect(filter).connect(ambience).connect(audio.destination);bed.start()
  e.target.textContent='Sound on'
  if(!playing)audio.suspend()
 }
 function sound(a,b){
  if(!audio)return
  ambience.gain.setTargetAtTime(b<9.64?.009:b<31.5?.072:b<35?.001:.022,audio.currentTime,.13)
  for(const [s,hz,end,d,g] of [[.1,196,196,4,.028],[.32,293.66,293.66,4,.018],[2.68,500,170,.1,.053],[3.45,500,170,.1,.053],[4.17,440,115,.5,.058],[5.4,246.94,246.94,4,.03],[5.58,369.99,369.99,3.5,.018],[11.64,143,31,4.2,.17],[13.21,71,42,3.3,.22],[16,62,32,3.6,.14],[18.14,95,38,.28,.13],[18.7,89,42,.27,.14],[19.48,880,880,.58,.08],[19.79,659,659,.64,.075],[21.26,82,44,.47,.1],[24.68,123,64,.25,.09],[25.18,140,59,.2,.075],[27.87,49,51,3.61,.16],[29,73,81,2.47,.075],[30.18,45,112,1.3,.11],[31.47,110,24,.19,.26],[31.81,880,880,.64,.08],[32.12,659,659,1.48,.064],[34.84,196,196,2,.021],[36.95,110,440,1.55,.077],[38.61,990,660,1.39,.043],[39.5,196,196,2.5,.027]]){
   if(s<=a||s>b)continue
   let now=audio.currentTime,o=audio.createOscillator(),gain=audio.createGain()
   o.frequency.setValueAtTime(hz,now);o.frequency.exponentialRampToValueAtTime(end,now+d)
   gain.gain.setValueAtTime(0,now);gain.gain.linearRampToValueAtTime(g,now+.02);gain.gain.exponentialRampToValueAtTime(.0001,now+d)
   o.connect(gain).connect(audio.destination);o.start();o.stop(now+d)
  }
 }
 const back=document.createElement('button');back.textContent='Return to film';get('#reset').after(back)
 back.onclick=()=>{release();again=stage(main,id,false,t)}
 const loader=new GLTFLoader()
 Promise.all(names.map(async n=>{
  let o=(await loader.loadAsync(modelURL(n))).scene
  o.traverse(x=>{if(x.isMesh){x.castShadow=!['Street','Kitchen','Rift'].includes(n);x.receiveShadow=true}})
  return [n,o]
 })).then(entries=>{
  if(!active)return
  const assets=Object.fromEntries(entries)
  frame=direct(scene,assets);reflection=rainMirror(gl,scene,assets.Street);mist=steam(assets.Kitchen);show();status.hidden=true;go.disabled=false
  controls.addEventListener('change',()=>{if(orbit)dirty=true})
  dirty=true
  gl.setAnimationLoop(now=>{
   if(playing){
    let start=t;t=Math.min(duration,t+Math.max(0,Math.min(.12,(now-last)/1000)));sound(start,t)
    dirty=true;if(t>=duration)stop()
   }
   last=now
   if(dirty){show();mist(t);reflection.update(cam,t);gl.render(scene,cam)}
  })
 }).catch(e=>{status.textContent=e.message})
 return ()=>again?again():release()
 function release(){active=false;reflection?.dispose();clearRoom();audio?.close();gl.setAnimationLoop(null);obs.disconnect();controls.dispose();scene.traverse(o=>{o.geometry?.dispose();disposeMaps(o);o.shadow?.dispose();if(o.isInstancedMesh)o.dispose()});gl.dispose()}
}
