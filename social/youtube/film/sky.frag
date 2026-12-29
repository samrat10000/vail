#version 330
// MOONFALL sky: moon, stars, volumetric cloud sea, peaks and large weather effects.
// Same camera and world units as scene.py. Output is linear light.
in vec2 uv; out vec4 col;
uniform sampler3D N3; uniform sampler2D moonC, moonH, Depth, Bolt;
uniform vec3 eye, R, U, F, moonDir; uniform vec2 tanF; uniform float moonR, time, moonBlur;
uniform float detail,heave,crack; uniform int steps,front;            // 1: march only up to the rendered object
uniform float vortex, beam, ring, storm, crown, pull, black, focusSky;
uniform vec3 veil,J;            // chest position
const float PI = 3.14159265;
float sat(float x){return clamp(x,0.,1.);}
float hash(vec3 p){p=fract(p*.3183099+vec3(.1,.17,.13));p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
vec4 tx(vec3 p){return textureLod(N3,p,0.);}
float LOD=0.;vec4 tl(vec3 p,float s){return textureLod(N3,p,clamp(LOD+log2(s*128.),0.,5.));}
float fbm(vec3 p){float a=0.,w=.5;for(int i=0;i<5;i++){a+=w*tx(p).g;p=p*2.03+vec3(.17,.31,.07);w*=.5;}return a;}
// electric filament: bright where two noise fields cross zero
float fil(vec3 p,float k){vec3 q=p+.09*(vec3(tx(p*2.1).g,tx(p*2.1+.37).g,0.)-.5);
 float a=abs(tx(q).g-.5),b=abs(tx(q*1.9+.21).g-.5);return exp(-a*k)+.45*exp(-b*k*1.2);}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}

vec3 mR,mU;
vec3 moon(vec3 d,out float disc){
 float c=dot(d,moonDir);vec2 q=vec2(dot(d,mR),dot(d,mU))/sin(moonR);float r=length(q);
 float aa=fwidth(r)*1.2+moonBlur*.16;disc=1.-smoothstep(1.-aa,1.+aa,r);if(c<0.)disc=0.;
 vec3 col=vec3(0);
 if(disc>0.&&c>0.){
  vec2 e=q*min(1.,.9995/max(r,1e-4));float z=sqrt(max(0.,1.-dot(e,e)));
  float ro=-.12;vec2 w=mat2(cos(ro),-sin(ro),sin(ro),cos(ro))*e;
  float lon=atan(w.x,z)/(2.*PI)+.5,lat=asin(clamp(w.y,-1.,1.))/PI+.5;vec2 t=vec2(lon,1.-lat);
  float lod=moonBlur*2.5;
  float alb=textureLod(moonC,t,lod).r;
  vec2 px=vec2(1./4096.,1./2048.)*1.5;
  float hx=textureLod(moonH,t+vec2(px.x,0),lod).r-textureLod(moonH,t-vec2(px.x,0),lod).r;
  float hy=textureLod(moonH,t+vec2(0,px.y),lod).r-textureLod(moonH,t-vec2(0,px.y),lod).r;
  vec3 n=normalize(vec3(w,z)+vec3(-hx,hy,0.)*3.4);vec3 sun=normalize(vec3(-.44,.24,.865));
  float mu0=max(0.,dot(n,sun)),geo=max(0.,dot(vec3(w,z),sun));
  float ls=mu0/(mu0+.55*z+.06)*1.55*smoothstep(0.,.10,geo);          // Lommel-Seeliger, like real regolith
  alb=pow(alb,2.1)*1.30+.015;
  col=vec3(.93,.96,1.)*alb*ls*.80+vec3(.0012,.0018,.0030);
 }
 if(crack>0.&&disc>0.&&c>0.){                       // light bursting out through the crust
  vec2 g=q*2.3+.55*(vec2(tx(vec3(q*.21,.3)).g,tx(vec3(q*.21+.5,.7)).g)-.5)+.22*(vec2(tx(vec3(q*.9,.1)).g,tx(vec3(q*.9+.3,.6)).g)-.5);vec2 i0=floor(g),f0=fract(g);float a=9.,b=9.;
  for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 o=vec2(x,y);float h1=hash(vec3(i0+o+40.,2.3)),h2=hash(vec3(i0+o+40.,6.1));float e=length(o+vec2(h1,h2)-f0);if(e<a){b=a;a=e;}else b=min(b,e);}
  float w=b-a,k=smoothstep(-.9,.75,dot(q,normalize(vec2(.75,.62))));k*=k;
  col*=1.-.75*k*smoothstep(.16,.03,w);col+=crack*k*(vec3(.75,.90,1.)*3.4*exp(-w*w*1500.)+vec3(.12,.34,1.)*.75*exp(-w*13.));
 }
 return col;
}
vec3 stars(vec3 d){
 vec3 c=vec3(0);
 for(int k=0;k<3;k++){
  float s=190.+170.*float(k);vec3 p=d*s,i=floor(p);vec3 f=fract(p)-.5;float h=hash(i+float(k)*7.);
  float b=step(.9875,h);vec3 o=(vec3(hash(i+3.),hash(i+5.),hash(i+9.))-.5)*.6;
  float m=pow(hash(i+11.),7.)*2.6+.09;c+=b*m*exp(-dot(f-o,f-o)*95.)*mix(vec3(.6,.78,1.),vec3(1.,.97,.93),hash(i+2.));
 }
 vec3 ax=normalize(vec3(-.63,.50,.58));float g=dot(d,ax)+.10;float n=fbm(d*.62+.2),n2=fbm(d*1.9+.5);
 float mw=exp(-g*g*38.)*smoothstep(.30,.72,n)*(1.-.75*smoothstep(.50,.62,n2)*exp(-g*g*240.));
 c*=1.+3.5*mw;c+=mw*(vec3(.030,.056,.125)+vec3(.05,.07,.12)*pow(fbm(d*6.3+.7),2.)*.30);
 return c;
}
// ---------------------------------------------------------------- mountains
float ridge(vec2 p){float a=0.,w=.5;for(int i=0;i<5;i++){float n=1.-abs(2.*tx(vec3(p,.13+.11*float(i))).g-1.)*1.5;a+=w*n*n;p=rot(.6)*p*2.07;w*=.40;}return a;}
float land(vec2 p){
 // separate summits on a jittered grid, gullied by ridged noise
 float H=-90.;const float C=230.;vec2 g=floor(p/C);
 for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){
  vec2 c=g+vec2(i,j);float h=hash(vec3(c,3.1)),k=hash(vec3(c,8.7));
  vec2 o=(c+.5+.55*(vec2(h,k)-.5))*C;float rr=length(o);
  if(k>.80||rr<210.||(o.y<0.&&abs(o.x)<60.+.10*rr))continue;
  vec2 e=p-o;float r=length(e);float gul=1.+.35*sin(atan(e.y,e.x)*3.+h*20.);
  H=max(H,-16.+(16.+30.*hash(vec3(c,5.3)))*(1.+rr*.0011)-r*.60*gul);
 }
 return H+(ridge(p*.0016+.2)-.35)*26.*smoothstep(-75.,0.,H);
}
// ---------------------------------------------------------------- cloud sea
const float TOP=-15.,BOT=-44.;
vec2 eyeC=vec2(0.,-34.);
float density(vec3 p,bool fine,out float lit){
 lit=0.;vec3 q=p;float g0=tx(vec3(p.xy*.00185,.62)).g,g1=tx(vec3(p.xy*.0052,.17)).g;float top=TOP-13.+30.*smoothstep(.36,.74,g0*.62+g1*.38),wall=0.;
 if(storm>.5){
  // a cyclone: three heavy rain bands winding into a lit eye
  vec2 v=p.xy-eyeC+13.*(tx(p*.019+.3).rg-.5)+6.*(tx(p*.052+.1).br-.5);float r=length(v),a=atan(v.y,v.x),lr=log(r*.10+.25);q.xy=rot(1.15*lr-time*.16)*v;
  float arm=smoothstep(.22,.74,.5+.5*cos(3.*(a+1.9*lr)-time*.9+2.2*(g1-.5)));
  wall=mix(.1,1.,arm)*smoothstep(5.,13.,r);
  top=BOT+5.+(21.*mix(.06,1.,arm)+7.*(g1-.5))*smoothstep(3.,14.,r)+6.*exp(-pow((r-15.)/6.,2.))+heave*(20.*arm+6.)*exp(-pow((r-13.)/11.,2.));   // the pull lifts the eyewall
  lit=exp(-pow(r/11.,2.))*2.6+1.5*pow(1.-arm,2.)*exp(-r/24.)*(.55+.45*sin(time*17.+a*2.));
 }
 float h=(p.z-BOT)/(top-BOT);if(h<0.||h>1.)return 0.;
 vec4 a=tl(q*vec3(.0066,.0066,.0105)+vec3(time*.0062,0,0),.0066);
 if(storm>.5)a=mix(a,tl(p*vec3(.013,.013,.018)+.3,.013),.16);
 float big=tx(q*.0031+.4).g;
 float d=a.r*.62+a.g*.28+big*.34;
 float cov=mix(.42,.86,pow(h,1.15));if(storm>.5)cov=mix(.30,.86,pow(h,1.6))-.14*wall;
 d=(d-cov)/max(1.-cov,storm>.5?.14:.34)*1.5;
 if(d>0.&&fine){vec3 w=storm>.5?mix(q,p,.85):p;w+=3.*(tl(w*.02,.02).g-.5);float e=tl(w*.026,.026).b*.46+tl(w*.067,.067).b*.30+tl(w*.17,.17).b*.17+tl(w*.41,.41).b*.11+tl(w*.97,.97).b*.06;d-=e*.88*(1.-d*.30);}
 return sat(d*2.1)*smoothstep(0.,.06,h);
}
float hg(float c,float g){return (1.-g*g)/pow(1.+g*g-2.*g*c,1.5)*.0796;}
vec4 clouds(vec3 o,vec3 d,float far,float jit){
 float zt=TOP+(storm>.5?12.+26.*heave:18.),t0=0.,t1=1500.;
 if(abs(d.z)<1e-5)d.z=1e-5;
 float a=(zt-o.z)/d.z,b=(BOT-o.z)/d.z;
 if(o.z>zt){if(d.z>=0.)return vec4(0,0,0,1);t0=a;t1=min(t1,b);}
 else t1=min(t1,d.z>0.?a:b);
 t1=min(t1,far);if(t1<=t0)return vec4(0,0,0,1);
 vec3 L=normalize(vec3(moonDir.xy,max(.26,moonDir.z)));float mu=dot(d,L);
 float ph=hg(mu,.62)*1.25+hg(mu,-.18)*.55+.035;
 vec3 sum=vec3(0);float T=1.;float pix=2.*tanF.y/float(textureSize(Depth,0).y);
 // long strides through clear air, short ones inside cloud, so nearby billows keep their detail
 float a0=t0+max(.10,t0*detail)*3.*jit;bool in_=false;
 for(int i=0;i<steps&&T>.012&&a0<t1;i++){
  float dt=max(.10,a0*detail);LOD=log2(max(a0*pix,.02));vec3 p=o+d*a0;float lit;
  if(density(p,false,lit)<=0.){in_=false;a0+=dt*3.;continue;}
  if(!in_){in_=true;a0=max(t0,a0-dt*2.);p=o+d*a0;}
  float de=density(p,true,lit);
  if(de>.002){
   float sh=0.,l2;float st=1.8;vec3 q=p;for(int k=0;k<6;k++){q+=L*st;sh+=density(q,k<2,l2)*st;st*=1.75;}
   float beer=exp(-sh*.34)*1.0+exp(-sh*.055)*.085,pow_=1.-exp(-de*5.);
   float h=sat((p.z-BOT)/(zt-BOT));
   vec3 c=vec3(.90,.95,1.)*beer*ph*1.25*mix(.35,1.,pow_)+vec3(.0034,.0046,.0074)*(.12+1.8*h*h);
   c+=vec3(.16,.38,1.)*lit*(.16+.9*beer);
   float ex=de*dt*.30;float al=1.-exp(-ex);
   float fog=1.-exp(-a0*.0016);c=mix(c,vec3(.0085,.0115,.0175)*(1.+3.5*pow(sat(mu),14.)),fog*.80);
   sum+=T*al*c;T*=1.-al;
  }
  a0+=dt;
 }
 return vec4(sum,T);
}
// uneven eight-armed storm. The count is only legible once the eye looks for it
float arms(vec2 q,float z){
 float r=length(q);vec2 wq=q+1.15*(vec2(tx(vec3(q*.062,z*.11)).g,tx(vec3(q*.062+.45,z*.11+.3)).g)-.5)*smoothstep(.9,3.,r)*2.1;
 float a=atan(wq.x,wq.y)+.10*log(max(r,1.));float k0=floor(a/(PI/4.)+.5),arm=0.;
 for(int j=-1;j<=1;j++){
  float kk=k0+float(j),id=mod(kk,8.),h=hash(vec3(id,2.,7.)),h2=hash(vec3(id,5.,1.));
  float off=a-kk*PI/4.+(h-.5)*.22,len=(id==4.?2.5:2.7+2.7*h2)*mix(.35,1.,crown),wd=(.36+.30*h)*(1.+.28*r);
  arm=max(arm,exp(-pow(off*r/wd,2.))*smoothstep(len+1.5,len-1.3,r));
 }
 float body=max(arm,.40*smoothstep(5.8,2.,r)+.30*exp(-pow((r-1.5)/.5,2.)))*smoothstep(.70,1.15,r);
 vec3 s=vec3(wq*.135,z*.20+time*.012);s.xy-=normalize(q)*(time-17.5)*.012;float big=tx(s).r*.60+tx(s*2.1+.3).g*.40;
 float e=tx(s*3.1+.1).b*.46+tx(s*6.7+.6).b*.32+tx(s*14.).b*.22+tx(s*29.+.2).b*.12;
 return sat((big+.52*body-.80)*3.4-e*.80*(1.-.35*body))*smoothstep(.02,.25,body);
}
// clouds hung in the sky around the moon (vortex, aura fall, crown)
float jit0=0.;
vec4 skyVapour(vec3 d){
 vec2 q=vec2(dot(d,mR),dot(d,mU))/sin(moonR);float r=length(q),a=atan(q.x,q.y);float c=dot(d,moonDir);
 if(c<.05)return vec4(0,0,0,1);
 vec3 sum=vec3(0);float T=1.;
 float amt=max(vortex,max(crown,ring*.55));if(amt<=0.)return vec4(0,0,0,1);
 for(int i=0;i<30;i++){
  float z=(float(i)+jit0)/30.;float de=0.;vec3 lc;
  if(crown>0.){
   // a real storm cell: uneven arms of cumulus torn outward, lit by the moon and by lightning inside
   de=arms(q,z);float d1=arms(q*(1.-.10/r),z),d2=arms(q*(1.-.26/r),z);
   float sh=exp(-(d1*1.7+d2*2.3));
   float back=.62/(1.+.50*(r-1.)*(r-1.))+.05;
   vec3 b=textureLod(Bolt,uv,0.).rgb;
   lc=vec3(.88,.94,1.)*sh*back*(.30+.70*(1.-de))+vec3(.0035,.0048,.0080)
     +vec3(.13,.34,1.)*(b.g*.80+b.b*.80)*(.35+.9*(1.-de))+vec3(.55,.75,1.)*b.g*b.g*.28;
   if(i==9)sum+=T*vec3(.62,.80,1.)*b.r*3.2;
  }else{
   // clockwise opening
   float tw=a+1.55*log(r+.15)+.15+time*.22;vec3 s=vec3(cos(tw)*r,sin(tw)*r,0.)*.085+vec3(0,0,z*.14);s+=.10*(vec3(tx(vec3(q*.21,.3)).g,tx(vec3(q*.21+.5,.7)).g,0.)-.5);
   float n=fbm(s+.2)*.62+tx(s*1.7).r*.45;float bil=tx(s*5.1).b;
   float hole=smoothstep(1.02,2.5+.5*sin(tw*2.),r);
   float sky=smoothstep(-.10,.16,d.z);
   vec3 sq=vec3(q*.17,z*.16);float b2=tx(sq*2.6+.2).b*.5+tx(sq*6.3).b*.3+tx(sq*13.).b*.2;
   de=sat((n*1.05-mix(.86,.43,hole*amt))*3.1-bil*.14-b2*.62+.10)*hole*sky;
   float bl=tx(s+vec3(q/r*-.024,0.)).r;
   lc=vec3(.88,.94,1.)*(.66/(1.+.30*r*r))*(.22+1.9*sat((tx(s).r-bl)*3.4+.35))+vec3(.0040,.0055,.0090);
  }
  float al=1.-exp(-de*(crown>0.?.62:.40));sum+=T*al*lc;T*=1.-al;
 }
 return vec4(sum,T);
}
void main(){
 vec2 s=(uv+J.xy/vec2(textureSize(Depth,0)))*2.-1.;vec3 d=normalize(F+R*s.x*tanF.x+U*s.y*tanF.y);
 mR=normalize(cross(moonDir,vec3(0,0,1)));mU=cross(mR,moonDir);
 float jit=hash(vec3(gl_FragCoord.xy*.731,J.z*37.+1.));
 float far=1e6;if(front==1){far=texture(Depth,uv).r;if(far>1500.){col=vec4(0,0,0,1);return;}far/=dot(d,F);}
 if(black>.5){col=vec4(vec3(.0006,.0010,.0022),1);if(front==1)col=vec4(0,0,0,1);return;}
 vec4 c=clouds(eye,d,far,jit);
 if(front==1){col=c;return;}
 // sky
 float el=d.z;vec3 sky=mix(vec3(.0062,.0088,.0145),vec3(.0007,.0011,.0022),smoothstep(-.02,.55,el));
 float disc;vec3 m=moon(d,disc);float ang=acos(clamp(dot(d,moonDir),-1.,1.))/moonR;
 vec3 st=stars(d)*smoothstep(-.02,.10,el)*(1.-.9*exp(-max(0.,ang-1.)*1.6))*(1.-focusSky);
 sky+=st;float veil_=.35+1.3*smoothstep(.35,.65,fbm(d*vec3(2.2,2.2,7.)+.3));sky+=vec3(.20,.25,.34)*veil_*(.16*exp(-max(0.,ang-1.)*5.5)+.030*exp(-max(0.,ang-1.)*1.1));
 sky=mix(sky,m+sky*.75+vec3(.010,.013,.018),disc);
 // thin cirrus drifting in front of the disc, so it sits in the air
 float ci=fbm(vec3(dot(d,mR)*5.-time*.035,dot(d,mU)*19.,.4)+.11*fbm(d*9.));ci=smoothstep(.47,.74,ci)*(.30+.70*smoothstep(.25,-.9,dot(d,mU)/sin(moonR)));
 sky=mix(sky,sky*.45+vec3(.15,.18,.23)*exp(-max(0.,ang-.4)*1.0),ci*.75*mix(1.,.30,smoothstep(.30,.50,tanF.y))*smoothstep(3.2,.6,ang)*(1.-focusSky));
 jit0=jit;vec4 v=skyVapour(d);if(crown>.5||true)v=mix(v,vec4(0,0,0,1),disc);sky=sky*v.a+v.rgb;
 // peaks rising through the cloud sea
 float t=storm>.5?10.:130.,hit=-1.;float jt=jit*.6;
 for(int i=0;i<520;i++){vec3 p=eye+d*t;float h=p.z-land(p.xy);if(h<.02*t*.05){hit=t;break;}if(p.z>60.&&d.z>0.)break;t+=max(.9,h*.36)+t*.0015;if(t>1500.)break;}
 if(hit>0.&&storm<.5){
  vec3 p=eye+d*hit;float e=.9+hit*.0022;vec3 n=normalize(vec3(land(p.xy-vec2(e,0))-land(p.xy+vec2(e,0)),land(p.xy-vec2(0,e))-land(p.xy+vec2(0,e)),2.*e));
  vec3 L=normalize(vec3(moonDir.xy*1.+vec2(-.55,.25),.42));float snow=smoothstep(.45,.72,n.z+.25*(tx(p*.03).g-.5));
  vec3 c0=mix(vec3(.010,.013,.020),vec3(.24,.27,.31),snow)*(sat(dot(n,L))*1.5+.05)+vec3(.0018,.0025,.0042);
  c0=mix(c0,vec3(.0052,.0072,.0115),1.-exp(-hit*.0011));c0*=smoothstep(-40.,-18.,p.z);sky=c0;
 }
 sky=sky*c.a+c.rgb;
 if(storm>.5){vec3 b=textureLod(Bolt,uv,0.).rgb;float l=dot(c.rgb,vec3(.3));sky+=vec3(.13,.34,1.)*(b.g*.5+b.b*.6)*(.10+5.*l)+vec3(.62,.80,1.)*b.r*2.;}   // lightning under the deck
 // low haze where sky meets cloud
 sky+=vec3(.010,.0135,.020)*exp(-abs(el+.012)*18.)*(1.-disc*.6)*(storm>.5?0.:1.);
 col=vec4(sky,1.);
}
