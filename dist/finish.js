import * as T from './three.module.min.js'
export function lightRoom(scene){
 const w=256,h=128,p=new Uint16Array(w*h*4)
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){
  const a=x/w,b=y/h,lift=.035+.16*b
  const strip=(u,v,du,dv)=>Math.exp(-(((a-u)/du)**4+((b-v)/dv)**4))
  const warm=4*strip(.22,.62,.026,.22)+1.7*strip(.45,.78,.17,.04)
  const cool=3.2*strip(.77,.57,.057,.21)+1.4*strip(.94,.59,.019,.19)
  ;[lift+warm+.52*cool,lift+.75*warm+.77*cool,lift+.48*warm+cool,1].forEach((v,i)=>p[(y*w+x)*4+i]=T.DataUtils.toHalfFloat(v))
 }
 const map=new T.DataTexture(p,w,h,T.RGBAFormat,T.HalfFloatType)
 map.mapping=T.EquirectangularReflectionMapping;map.needsUpdate=true
 scene.environment=map;scene.environmentIntensity=.58
 return ()=>{scene.environment=null;map.dispose()}
}
export function rainMirror(gl,scene,street){
 const mirror=new T.PerspectiveCamera(),target=new T.WebGLRenderTarget(270,480)
 const matrix=new T.Matrix4(),look=new T.Vector3(),time={value:0}
 const plane=new T.Mesh(new T.PlaneGeometry(18.5,43),new T.ShaderMaterial({
  transparent:true,depthWrite:false,
  uniforms:{reflected:{value:target.texture},mirrorVP:{value:matrix},time},
  vertexShader:`uniform mat4 mirrorVP;varying vec4 projected;varying vec3 point;
   void main(){vec4 world=modelMatrix*vec4(position,1.);point=world.xyz;projected=mirrorVP*world;gl_Position=projectionMatrix*viewMatrix*world;}`,
  fragmentShader:`uniform sampler2D reflected;uniform float time;varying vec4 projected;varying vec3 point;
   float hash(vec2 v){return fract(sin(dot(v,vec2(31.81,72.73)))*43758.54);}
   float mistNoise(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
    return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);}
   void main(){
    vec2 p=point.xz;
    vec2 q=p*1.75;vec2 cell=floor(q);float seed=hash(cell);
    float age=fract(time*1.7+seed*7.1);
    vec2 off=fract(q)-.25-.5*vec2(seed,hash(cell+1.));
    float ring=(1.-smoothstep(.0,.043,abs(length(off)-.24*age)))*(1.-age)*step(.56,seed);
    float grain=mistNoise(p*vec2(9.,66.));
    float wet=smoothstep(.29,.72,mistNoise(p*vec2(.43,.82))+.16*grain);
    vec2 uv=projected.xy/projected.w*.5+.5;
    uv+=vec2(.002,.012)*(grain-.5)+off*ring*.12;
    vec3 c=texture2D(reflected,clamp(uv,0.,1.)).rgb;
    float f=1.-clamp(normalize(cameraPosition-point).y,0.,1.);
    gl_FragColor=vec4(c+ring*.45,(.08+.45*wet)*(.32+.68*f));
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
   }`
 }))
 plane.rotation.x=-Math.PI/2;plane.position.y=.048;plane.visible=false;street.add(plane)
 const hide=[]
 street.traverse(o=>{
  if(!o.isMesh||o===plane)return
  o.geometry.computeBoundingBox()
  if(o.geometry.boundingBox.min.y<.05)hide.push(o)
 })
 return {
  update(cam,t){
   time.value=t;plane.visible=false
   if(!street.visible||cam.position.y<.1)return
   mirror.copy(cam);mirror.position.y*=-1
   cam.getWorldDirection(look);look.y*=-1;look.add(mirror.position)
   mirror.up.set(0,-1,0);mirror.lookAt(look);mirror.updateMatrixWorld()
   matrix.multiplyMatrices(mirror.projectionMatrix,mirror.matrixWorldInverse)
   const old=gl.getRenderTarget(),shadows=gl.shadowMap.autoUpdate
   const states=hide.map(o=>o.visible)
   for(const o of hide)o.visible=false
   gl.shadowMap.autoUpdate=false
   try{gl.setRenderTarget(target);gl.render(scene,mirror)}
   finally{gl.setRenderTarget(old);gl.shadowMap.autoUpdate=shadows;hide.forEach((o,j)=>o.visible=states[j]);plane.visible=true}
  },
  dispose(){target.dispose()}
 }
}
export function steam(kitchen){
 const geo=new T.PlaneGeometry(.55,1.24)
 const mat=new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,uniforms:{time:{value:0}},
  vertexShader:`varying vec2 st;void main(){st=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
  fragmentShader:`varying vec2 st;uniform float time;void main(){
   float y=st.y,x=st.x-.5;float s=sin(7.*y-time*1.9+x);
   float a=exp(-70.*pow(abs(x-.20*y*s),2.))+.55*exp(-102.*pow(abs(x+.15*s),2.));
   gl_FragColor=vec4(.97,.89,.78,.18*a*(1.-y)*smoothstep(0.,.17,y));}`})
 for(const x of [-1.19,1.19]){
  const mist=new T.Mesh(geo,mat);mist.position.set(x,3.49,.87);mist.rotation.y=x*.29;kitchen.add(mist)
 }
 return t=>{mat.uniforms.time.value=t}
}
export function disposeMaps(o){
 if(!o.material)return
 for(const texture of new Set(Object.values(o.material).filter(v=>v?.isTexture)))texture.dispose()
 o.material.dispose()
}
