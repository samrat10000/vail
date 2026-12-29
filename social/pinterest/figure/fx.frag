#version 330
// Energy around Veil: aura, beam, heart flare, inward stream, frost. Additive, linear light.
in vec2 uv;out vec4 col;
uniform sampler3D N3;uniform sampler2D Far;   // Far: distance from Veil's silhouette in block units
uniform float tipk,beamw,ringR,ringK,glint,aspect,unit,time,coreP,roll,beam,ring,aura,pull,crown,storm,frost;uniform vec2 core,feet,moonP,hoodP;uniform int layer,shot;
float sat(float x){return clamp(x,0.,1.);}
vec4 tx(vec3 p){return textureLod(N3,p,0.);}
float hash(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
float line(float v,float w){return exp(-abs(v)/w);}
// flame-like web: domain-warped zero crossings, stretched along the rise
float web(vec2 p,float z,float w){
 vec2 q=p;q+=.55*(vec2(tx(vec3(p*.10,z)).g,tx(vec3(p*.10+.4,z+.2)).g)-.5)*4.;
 float a=tx(vec3(q*vec2(.125,.060),z+.1)).g-.5,b=tx(vec3(q*vec2(.21,.10)+.3,z+.5)).g-.5;
 return line(a,w)+.7*line(b,w*.9);
}
float spark(vec2 p,float s,float dens,float size,float drift){
 float r=0.;for(int k=0;k<3;k++){vec2 q=p*s*(1.+.7*float(k))+vec2(float(k)*7.3,-time*drift);vec2 i=floor(q),f=fract(q)-.5;
  float h=hash(i+float(k)*13.);vec2 o=(vec2(hash(i+1.7),hash(i+4.1))-.5)*.7;vec2 e=f-o;e=rot(h*3.)*e*vec2(1.,1.+1.6*h);
  r+=step(1.-dens,h)*exp(-dot(e,e)/(size*size*(.4+hash(i+9.))))*(.3+hash(i+6.));}
 return r;
}
void main(){
 vec2 s=uv*2.-1.;vec2 p=(s-core)*vec2(aspect,1.)/unit;   // block units from the chest
 p=rot(-roll)*p;float far=max(0.,texture(Far,uv).r);vec3 c=vec3(0);
 vec3 blue=vec3(.05,.24,1.),ice=vec3(.55,.78,1.);
 if(aura>0.){
  // charged vapour climbing off the cloth: smoke lit from inside, hair-fine filaments only where it is dense
  float y=p.y+3.4,rise=sat(y/8.);vec2 w=p;w.x+=(tx(vec3(p*.055-vec2(0,time*.04),.2)).g-.5)*2.4*(.3+rise)+(tx(vec3(p*.17-vec2(0,time*.09),.6)).g-.5)*1.1;
  float reach=(shot==6?1.9:1.35)+2.4*rise*smoothstep(.30,.70,tx(vec3(w.x*.07,.3,.8)).g);
  float env=exp(-pow(far/reach,1.35));
  float sm=tx(vec3(w.x*.13,p.y*.055-time*.06,.35)).r*.55+tx(vec3(w.x*.30,p.y*.13-time*.1,.1)).b*.30+tx(vec3(w.x*.75,p.y*.30-time*.2,.7)).b*.15;sm-=.16*(tx(vec3(w.x*.95,p.y*.62-time*.35,.45)).b-.4)+.12*(tx(vec3(w.x*2.3,p.y*1.6-time*.6,.15)).b-.4);
  if(shot==6||shot==7){                                          // close up: billows boiling past the hood
   vec2 b=p*(shot==6?vec2(1.,.72):vec2(.8,.42))-vec2(0,time*1.5);b+=.5*(vec2(tx(vec3(b*.21,.2)).g,tx(vec3(b*.21+.4,.6)).g)-.5);
   sm=tx(vec3(b*.105,.3+time*.02)).r*.55+tx(vec3(b*.27,.6+time*.05)).b*.36+tx(vec3(b*.66,.1+time*.08)).b*.18+tx(vec3(b*1.6,.8)).b*.09-.10;}
  float smoke=smoothstep(.42,.72,sm+.10*env);float st=0.,g=1.;
  for(int i=0;i<4;i++){float f=pow(1.9,float(i));float n=tx(vec3(w.x*.085*f,p.y*.019*(1.+.4*float(i))-time*.03,.13+.21*float(i))).g;
   st+=g*pow(1.-min(1.,abs(n-.5)*(7.+2.*float(i))),7.);g*=.66;}
  if(layer==0){
   c+=aura*env*((shot==6?.50:.72)*(vec3(.085,.20,.62)*smoke*1.05+vec3(.38,.58,1.)*smoke*smoke*exp(-far*1.5)*.85)+vec3(.45,.68,1.)*st*smoothstep(.35,.8,smoke+.25*env)*.13);
   c+=aura*vec3(.30,.52,1.)*.42*exp(-far*5.)+aura*vec3(.05,.10,.26)*.06*exp(-far*.40);
  }else{
   c+=aura*vec3(.10,.20,.55)*env*smoke*smoothstep(.55,.75,tx(vec3(p*.09,.95)).g)*.22;
   c+=aura*vec3(.65,.82,1.)*spark(p,1.7,.05,.030,1.1)*exp(-far*.5)*1.6;
  }
 }
 if(beam>0.){
  float x=(s.x-feet.x)*aspect/unit;float y=(s.y-feet.y)/unit;
  if(beam<.5){                                          // thin filament stops above the hood
   float top=(moonP.y-feet.y)/unit;float tip=mix((hoodP.y-feet.y)/unit+.75,(moonP.y-feet.y)/unit-.7,tipk);float on=smoothstep(tip-.03,tip+.12,y)*(1.-smoothstep(top-.6,top,y));
   if(layer==0){c+=on*(ice*2.6*exp(-x*x*900.)+blue*1.6*exp(-abs(x)*9.));{float dy=max(0.,tip-y);c+=blue*.22*exp(-length(vec2(x,dy))*1.5);}
    float r=length(vec2(x,y-tip-.1));c+=ice*.10/(r*r*18.+.04)*exp(-r*1.5);}
  }else{
   // a shaft of lit air: ragged edges, internal shear, dust. Brightest where it lands
   float fl=tx(vec3(x*.03,y*.010-time*.2,.2)).g-.5;float xx=x+fl*1.6;
   float w0=2.3*beamw,den=tx(vec3(xx*.10,y*.013,.6)).r*.6+tx(vec3(xx*.31,y*.035,.2)).b*.4;
   float shaft=exp(-pow(abs(xx)/w0,2.2)),skirt=exp(-pow(abs(xx)/(w0*2.0),2.))*smoothstep(.38,.68,den);
   float on=smoothstep(-1.0,.6,y),land_=exp(-max(0.,y)*.10);
   float stri=0.;for(int i=0;i<3;i++){float n=tx(vec3(xx*.16*pow(2.,float(i)),y*.006,.3+.2*float(i))).g;stri+=pow(1.-min(1.,abs(n-.5)*6.),5.)/float(i+1);}
   if(layer==0)c+=on*(vec3(.60,.78,1.)*shaft*(.42+.95*den)*(.62+1.0*land_)+vec3(.14,.28,.70)*skirt*.42+vec3(.7,.85,1.)*stri*shaft*.22)+vec3(.05,.10,.24)*exp(-abs(x)*.16)*.22*on;
   else c+=vec3(.30,.48,.95)*(.55*exp(-abs(y+.1)*1.3)*exp(-abs(x)*.30))+vec3(.16,.30,.75)*shaft*on*den*.10+vec3(.7,.85,1.)*spark(vec2(x,y),.55,.06,.035,1.5)*exp(-abs(x)*.12)*smoothstep(-2.,1.,y)*1.2;
  }
 }
 if(ring>.5&&layer==0){                                 // shockwave skimming the cloud tops
  vec2 g=vec2((s.x-feet.x)*aspect,s.y-feet.y)/unit-vec2(0.,-.6);float an=atan(g.y*7.,g.x);
  float r=length(g*vec2(1.,7.2));float n=tx(vec3(cos(an),sin(an),.4)*.5).g-.5,m=tx(vec3(cos(an)*1.6,sin(an)*1.6,r*.1)).g;
  float e=r-ringR-n*1.0;float near=g.y<0.?1.:.6;
  e+=(tx(vec3(g*vec2(.35,2.2),.2)).b-.5)*1.5;
  c+=near*1.9*ringK*(vec3(.6,.75,.95)*.55*exp(-abs(e)*3.2)*smoothstep(.35,.7,m)+vec3(.12,.24,.60)*.38*exp(-abs(e)*1.1)+vec3(.05,.12,.35)*.30*smoothstep(0.,-5.,e)*smoothstep(-11.,-5.,e)*m);
 }
 if(coreP>.05&&layer==1){
  // a small hot source seen through a lens: halation and faint diffraction, no graphic star
  float r=length(p);float k=min(coreP,1.6);
  for(int i=0;i<4;i++){vec2 q=rot(float(i)*.785398+.03)*p;float L=(i%2==0?.85:.42)*k;
   c+=vec3(.62,.80,1.)*.17*k*exp(-abs(q.x)/(.006+.006*k))*exp(-abs(q.y)/(L*.34));}
  c+=vec3(.70,.86,1.)*.0085*k*k/(r*r+.008)*exp(-r*2.6)+vec3(.12,.26,.75)*.028*k*exp(-r*1.1);
 }
 if(pull>.01){
  // vapour and charge dragged in from the storm: noise stretched along the flow, so it reads as long exposure
  float r=length(p),an=atan(p.y,p.x);float A=2.46+1.05*exp(-r*.62)+.10*sin(r*.8+.6);
  float dv=(mod(an-A+3.14159,6.28318)-3.14159)*r,W=.07+.30*pow(r,.92);float v=dv/W;
  v+=(tx(vec3(r*.055-time*.02,v*.06,.2)).g-.5)*2.3*sat(r*.4)+(tx(vec3(r*.16,v*.10,.7)).g-.5)*.8*sat(r*.4);
  float env=exp(-v*v*.75),st=0.,w=1.;
  for(int i=0;i<5;i++){float f=pow(2.,float(i));float n=tx(vec3(v*.075*f,r*.016*(1.+.35*float(i)),.13+.17*float(i))).g;
   st+=w*pow(1.-min(1.,abs(n-.5)*(5.+1.5*float(i))),5.);w*=.72;}
  float brk=smoothstep(.36,.66,tx(vec3(v*.11,r*.05,.9)).g);
  float smoke=smoothstep(.40,.74,tx(vec3(p*.075,.5)).r*.6+tx(vec3(p*.21,.2)).b*.4);
  float fade=smoothstep(.10,.9,r)*exp(-r*.055),conc=1./(.35+W*.8);
  float vis=layer==0?1.:smoothstep(2.0,.5,r)*.55;
  c+=pull*vis*env*fade*conc*(vec3(.10,.28,.85)*(.10+.42*smoke)+mix(vec3(.16,.40,1.),vec3(.72,.86,1.),sat(st*.5*env))*st*(.12+.75*brk)*.62);
  // grit streaking inward
  vec2 fq=vec2(v*2.2,r*.75+time*2.);float gr=0.;for(int k=0;k<3;k++){vec2 g=fq*(1.+.6*float(k))+float(k)*5.1,i=floor(g),f=fract(g)-.5;
   gr+=step(.82,hash(i))*exp(-f.x*f.x*260.-f.y*f.y*9.)*hash(i+3.);}
  c+=pull*vis*vec3(.62,.80,1.)*gr*env*.55*smoothstep(.6,2.,r);
 }
 
 
 if(frost>0.&&layer==1){
  vec2 q=s*vec2(aspect,1.);float f=spark(q,9.,.035,.045,.25)+.8*spark(q+3.,4.5,.020,.035,.2)+1.3*spark(q*.6+1.,16.,.02,.05,.2);
  c+=vec3(.75,.83,.95)*f*.30*frost;
  if(shot==12){vec2 g=(s-feet)*vec2(aspect,1.)/unit;c+=glint*(blue*.45*exp(-dot(g-vec2(.9,-.15),g-vec2(.9,-.15))*9.)+ice*1.2*exp(-dot(g-vec2(.9,-.15),g-vec2(.9,-.15))*160.));}
 }
 col=vec4(c,1);
}
