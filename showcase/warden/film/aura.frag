#version 330
// Veil's aura for THE WARDEN, grown from moonfall/film/fx.frag. Additive, linear light. layer 0 is behind the body, layer 1 in front.
in vec2 uv;out vec4 col;
uniform sampler3D N3;uniform sampler2D Far,Body,Str;   // Far: signed distance from the silhouette in blocks (inside is negative). Body: height above the line of change. Str: stream (d/width, u, near, on)
uniform float aspect,unit,time,coreP,aura,cover,low,beam,beamw,ringR,ringK,change,streamK,strmT,calm,grow,burstK,burstU,ringBK,ringBR,ringBU;uniform vec2 core,feet,flow,burstP,ringBP;uniform int layer,closeup;
float sat(float x){return clamp(x,0.,1.);}
vec4 tx(vec3 p){   // cubic B-spline in eight reads: soft flames without steps
 p=p*128.-.5;vec3 i=floor(p),f=p-i,q=1.-f;vec3 w0=q*q*q/6.,w1=(4.-6.*f*f+3.*f*f*f)/6.,w3=f*f*f/6.,w2=1.-w0-w1-w3;vec3 g0=w0+w1,g1=w2+w3,a=(i-.5+w1/g0)/128.,b=(i+1.5+w3/g1)/128.;
 vec4 r=g0.z*(g0.y*(g0.x*textureLod(N3,vec3(a.x,a.y,a.z),0.)+g1.x*textureLod(N3,vec3(b.x,a.y,a.z),0.))+g1.y*(g0.x*textureLod(N3,vec3(a.x,b.y,a.z),0.)+g1.x*textureLod(N3,vec3(b.x,b.y,a.z),0.)))+g1.z*(g0.y*(g0.x*textureLod(N3,vec3(a.x,a.y,b.z),0.)+g1.x*textureLod(N3,vec3(b.x,a.y,b.z),0.))+g1.y*(g0.x*textureLod(N3,vec3(a.x,b.y,b.z),0.)+g1.x*textureLod(N3,vec3(b.x,b.y,b.z),0.)));return r;}
float hash(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
float spark(vec2 p,float s,float dens,float size,float drift){float r=0.;for(int k=0;k<3;k++){vec2 q=p*s*(1.+.7*float(k))+vec2(float(k)*7.3,-time*drift);vec2 i=floor(q),f=fract(q)-.5;float h=hash(i+float(k)*13.);vec2 o=(vec2(hash(i+1.7),hash(i+4.1))-.5)*.7;vec2 e=f-o;e=rot(h*3.)*e*vec2(1.,1.+1.6*h);r+=step(1.-dens,h)*exp(-dot(e,e)/(size*size*(.4+hash(i+9.))))*(.3+hash(i+6.));}return r;}
void main(){
 vec2 s=uv*2.-1.;vec2 q0=(s-core)*vec2(aspect,1.)/unit;vec2 f=normalize(flow);vec2 p=vec2(dot(q0,vec2(f.y,-f.x)),dot(q0,f));   // y runs with the flames
 float sd=texture(Far,uv).r,far=max(0.,sd),fin=max(0.,-sd);vec3 c=vec3(0);vec3 blue=vec3(.05,.24,1.),ice=vec3(.55,.78,1.);
 if(aura>0.){
  float sp=1.+1.6*calm;float y=p.y+low,rise=sat(y/8.);vec2 w=p;w.x+=(tx(vec3(p*.055-vec2(0,time*.05*sp),.2)).g-.5)*2.4*(.3+rise)+(tx(vec3(p*.17-vec2(0,time*.13*sp),.6)).g-.5)*1.1;
  float reach=(1.35+2.6*rise*smoothstep(.30,.70,tx(vec3(w.x*.07,.3-time*.03,.8)).g))*grow;
  float env=exp(-pow(far/reach,1.35));
  float sm=tx(vec3(w.x*.13,p.y*.055-time*.10*sp,.35)).r*.55+tx(vec3(w.x*.30,p.y*.13-time*.18*sp,.1)).b*.30+tx(vec3(w.x*.75,p.y*.30-time*.34*sp,.7)).b*.15;sm-=.16*(tx(vec3(w.x*.95,p.y*.62-time*.55*sp,.45)).b-.4)+.12*(tx(vec3(w.x*2.3,p.y*1.6-time*.9*sp,.15)).b-.4);
  if(closeup==1){vec2 b=p*vec2(1.,.62)-vec2(0,time*1.7);b+=.5*(vec2(tx(vec3(b*.21,.2)).g,tx(vec3(b*.21+.4,.6)).g)-.5);sm=tx(vec3(b*.105,.3+time*.02)).r*.55+tx(vec3(b*.27,.6+time*.05)).b*.36+tx(vec3(b*.66,.1+time*.08)).b*.18+tx(vec3(b*1.6,.8)).b*.09-.10;}
  float smoke=smoothstep(.40,.72,sm+.12*env);float st=0.,g=1.;
  for(int i=0;i<4;i++){float k=pow(1.9,float(i));float n=tx(vec3(w.x*.085*k,p.y*.019*(1.+.4*float(i))-time*.05*sp,.13+.21*float(i))).g;st+=g*pow(1.-min(1.,abs(n-.5)*(7.+2.*float(i))),7.);g*=.66;}
  if(layer==0){
   c+=aura*env*(.95*(vec3(.085,.20,.62)*smoke*1.15+vec3(.38,.58,1.)*smoke*smoke*exp(-far*1.1)*1.15)+vec3(.45,.68,1.)*st*smoothstep(.30,.8,smoke+.25*env)*.24);
   c+=aura*vec3(.30,.52,1.)*.62*exp(-far*4.5)+aura*vec3(.03,.09,.30)*.10*exp(-far*.40);
  }else{
   c+=aura*vec3(.65,.82,1.)*spark(p,1.7,.06,.030,1.5*sp)*exp(-far*.5)*2.0;
   float in_=step(sd,0.);float rim=exp(-fin*5.5);float lick=smoothstep(.34,.66,sm+.10*rim);
   c+=aura*in_*(vec3(.22,.42,1.)*rim*lick*lick*.42);                                    // it wraps the edges of the cloth
   float hn=tx(vec3(w.x*.30,p.y*.20-time*.42,.27)).g-.5+.35*(tx(vec3(p*.9,time*.6)).g-.5);float hot=(exp(-abs(hn)*95.)*1.5+.10*exp(-abs(hn)*16.))*smoothstep(.40,.62,tx(vec3(p*.16,time*.5)).g+.05);
   float cv=cover*smoothstep(1.18-cover,.92-cover*.75,.55+.9*(sm-.5)+.12*rim*0.);
   c+=in_*(cover*vec3(.05,.15,.62)*(.05+.55*lick)+cv*vec3(.40,.64,1.)*lick*lick*.75+cover*vec3(.42,.68,1.)*hot*1.5);
   c+=cover*vec3(.30,.52,1.)*exp(-far*2.2)*(1.-in_)*lick*1.1;                      // and closes in front of them
  }
 }
 if(change>.0&&layer==1){float b=texture(Body,uv).r;if(b<50.){float n=(tx(vec3(p*.35,time*.2)).g-.5)*.9;float e=b+n;c+=change*(vec3(.55,.78,1.)*1.7*exp(-e*e*22.)+vec3(.12,.32,1.)*.85*exp(-abs(e)*2.2));}}
 if(beam>.0&&layer==0){
  float x=(s.x-feet.x)*aspect/unit;float y=(s.y-feet.y)/unit;float fl=tx(vec3(x*.03,y*.010-time*.5,.2)).g-.5;float xx=x+fl*1.6;
  float w0=2.3*beamw,den=tx(vec3(xx*.10,y*.013-time*.6,.6)).r*.6+tx(vec3(xx*.31,y*.035-time*1.1,.2)).b*.4;float shaft=exp(-pow(abs(xx)/w0,2.2)),skirt=exp(-pow(abs(xx)/(w0*2.2),2.))*smoothstep(.38,.68,den);
  float on=smoothstep(-1.0,.6,y),land_=exp(-max(0.,y)*.10);float stri=0.;for(int i=0;i<3;i++){float n=tx(vec3(xx*.16*pow(2.,float(i)),y*.006-time*.4,.3+.2*float(i))).g;stri+=pow(1.-min(1.,abs(n-.5)*6.),5.)/float(i+1);}
  c+=beam*on*(vec3(.60,.78,1.)*shaft*(.42+.95*den)*(.62+1.0*land_)+vec3(.14,.28,.70)*skirt*.55+vec3(.7,.85,1.)*stri*shaft*.30)+beam*vec3(.05,.10,.24)*exp(-abs(x)*.16)*.35*on;
 }
 if(ringK>.0&&layer==0){                                 // the wave that runs over the ground
  vec2 g=vec2((s.x-feet.x)*aspect,s.y-feet.y)/unit;float r=length(g*vec2(1.,4.6)),an=atan(g.y*4.6,g.x);float n=tx(vec3(cos(an),sin(an),.4)*.5).g-.5,m=tx(vec3(cos(an)*1.6,sin(an)*1.6,r*.1)).g;float e=r-ringR*(1.+.18*n);float w=.10+.05*ringR;
  c+=ringK*(vec3(.6,.80,1.)*1.7*exp(-abs(e)/w*2.4)*smoothstep(.30,.62,m)+vec3(.12,.28,.80)*.75*exp(-abs(e)/w*.7)*(g.y<.3?1.:.5));
 }
 if(streamK>0.&&layer==0){vec4 t=texture(Str,uv);float d=t.r,u=t.g;if(t.a>.5&&d<6.){
   float a=t.b;float dd=a*d;                              // dd: side to side, -1..1 inside
   dd+=(tx(vec3(u*1.4-time*.35,dd*.12,.2)).g-.5)*1.7;float env=exp(-dd*dd*.8);float front=smoothstep(strmT,strmT-.08,u)*smoothstep(3.,1.4,d)*smoothstep(1.,.95,u+(1.-min(1.,d))*.04);
   float sm=tx(vec3(dd*.20,u*1.1-time*.8,.35)).r*.6+tx(vec3(dd*.55,u*2.6-time*1.5,.1)).b*.4;float smoke=smoothstep(.36,.68,sm);float st=0.,g=1.;for(int i=0;i<4;i++){float k=pow(1.9,float(i));float n=tx(vec3(dd*.12*k,u*.45*(1.+.4*float(i))-time*.4,.13+.21*float(i))).g;st+=g*pow(1.-min(1.,abs(n-.5)*(6.+2.*float(i))),6.);g*=.7;}
   c+=streamK*front*env*(vec3(.10,.24,.80)*(.35+1.3*smoke)+vec3(.5,.74,1.)*(st*.95+.5*smoke*exp(-dd*dd*3.)))+streamK*vec3(.7,.86,1.)*2.2*exp(-pow((u-strmT)/.018,2.))*env*step(strmT,.995);}}
 if(burstK>.02&&layer==0){vec2 b=(s-burstP)*vec2(aspect,1.);float r=length(b)/burstU,k=min(burstK,6.);for(int i=0;i<4;i++){vec2 q=rot(float(i)*.785398+.03)*b/burstU;float L=(i%2==0?1.6:.7)*k;c+=vec3(.62,.80,1.)*.30*k*exp(-abs(q.x)/(.02+.012*k))*exp(-abs(q.y)/(L*.42));}c+=vec3(.70,.86,1.)*.05*k*k/(r*r+.02)*exp(-r*.8)+vec3(.12,.26,.75)*.10*k*exp(-r*.45);}
 if(ringBK>.0&&layer==0){vec2 g=(s-ringBP)*vec2(aspect,1.)/ringBU;float r=length(g*vec2(1.,2.6)),an=atan(g.y*2.6,g.x);float n=tx(vec3(cos(an),sin(an),.4)*.5).g-.5,m=tx(vec3(cos(an)*1.6,sin(an)*1.6,r*.1)).g;float e=r-ringBR*(1.+.14*n);float w=.05+.05*ringBR;c+=ringBK*(vec3(.6,.80,1.)*1.6*exp(-abs(e)/w*2.4)*smoothstep(.28,.60,m)+vec3(.10,.26,.80)*.8*exp(-abs(e)/w*.7));}
 if(coreP>.02&&layer==1){
  float r=length(q0);float k=min(coreP,3.);
  for(int i=0;i<4;i++){vec2 q=rot(float(i)*.785398+.03)*q0;float L=(i%2==0?.95:.45)*k;c+=vec3(.62,.80,1.)*.20*k*exp(-abs(q.x)/(.008+.007*k))*exp(-abs(q.y)/(L*.42));}
  c+=vec3(.70,.86,1.)*.011*k*k/(r*r+.008)*exp(-r*2.0)+vec3(.12,.26,.75)*.05*k*exp(-r*.9);
 }
 col=vec4(c,1);
}
