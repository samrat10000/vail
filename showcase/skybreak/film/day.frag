#version 330
// SKYBREAK daylight: two decks of volumetric cumulus, sea far below, vapour around a supersonic body.
// World: Veil's chest is the origin, Z up, 1 unit = 1 block unit. off = how far he has flown.
in vec2 uv; out vec4 col;
uniform sampler3D N3; uniform sampler2D Depth;
uniform vec3 eye,R,U,F,sun,off,dir,J; uniform vec2 tanF; uniform float time,cone,wisp,cover,hole; uniform int front,steps; uniform vec3 H0,H1; uniform float trail,alt,storm,hr,cs,spray,fire,Mr,flash; uniform vec3 hc,M,Md; uniform float phase,spin; uniform vec4 rg; uniform sampler2D Bolt;
uniform int sm;uniform float rip,tun,gold,tt;
const float PI=3.14159265;
float sat(float x){return clamp(x,0.,1.);}
float hash(vec3 p){p=fract(p*.3183099+vec3(.1,.17,.13));p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float LOD=0.;
vec4 tx(vec3 p){return textureLod(N3,p,0.);}
vec4 tl(vec3 p,float s){return textureLod(N3,p*s,clamp(LOD+log2(s*128.),0.,6.));}
const float B1=95.,T1=560.,T2=-210.,B2=-520.;
vec3 skyc(vec3 d){
 float e=max(d.z,0.);vec3 c=mix(vec3(.27,.45,.74),vec3(.018,.070,.25),1.-exp(-e*4.4));
 c=mix(c,vec3(.56,.67,.80),exp(-abs(d.z)*11.)*.8);
 float m=max(0.,dot(d,sun));c+=vec3(1.,.86,.66)*(.16*pow(m,6.)+.5*pow(m,60.)+1.6*pow(m,900.)+smoothstep(.25,.05,sun.z)*vec3(1.4,.75,.30)*(.35*pow(m,14.)+.10*pow(m,3.)))+vec3(1.,.95,.85)*60.*smoothstep(.99985,.99996,m);return c;
}
float density(vec3 w,bool fine){
 vec3 p=vec3(w.xy+off.xy,w.z+phase);float h,cov,lo;
 float big=tl(vec3(p.xy,40.),.00021).g*.6+tl(vec3(p.xy,900.),.00063).g*.4;
 float z=w.z+alt;if(z>(B1+T2)*.5){h=(z-B1)/(T1-B1);if(h<0.||h>1.)return 0.;cov=cover+(big-.5)*.75;lo=1.;
  {float r=length(w.xy-hc.xy)/hr;cov-=hole*exp(-r*r*(hole>1.?r*r:1.));if(hole>1.)cov+=.42*exp(-pow((r-1.35)/.22,2.));}cov+=storm*.12;
  if(sm==11&&rip>0.){vec2 f=normalize(dir.xy);float b=-dot(w.xy,f),y=abs(dot(w.xy,vec2(-f.y,f.x)))+18.*(tl(p,.0060).g-.5)*min(1.,max(b,0.)*.02),re=22.*pow(400.,rip),c0=(5.2*sqrt(max(b+3.,0.))+.085*max(b,0.))*smoothstep(0.,.10,rip);   // his wake tears the deck open behind him and races back to the horizon
   float i_=smoothstep(-3.,9.,b)*smoothstep(re,re*.6,b);cov-=1.4*i_*smoothstep(c0*1.05,c0*.6,y);cov+=.30*i_*exp(-pow((y-c0*1.4)/(c0*.3+1.),2.));}
 }
 else{h=(z-B2)/(T2-B2);if(h<0.||h>1.)return 0.;cov=cover-.02+(big-.5)*1.7;lo=0.;if(sm==11&&rip>0.){vec2 f=normalize(dir.xy);float b=-dot(w.xy,f),y=abs(dot(w.xy,vec2(-f.y,f.x)));cov-=1.5*step(-40.,b)*smoothstep(30.*pow(400.,rip),10.*pow(400.,rip),b)*smoothstep(130.+.16*max(b,0.),60.+.10*max(b,0.),y);}
  if(sm==8){vec2 f=normalize(dir.xy);float b=-dot(w.xy,f),y=abs(dot(w.xy,vec2(-f.y,f.x)))+16.*(tl(p,.0060).g-.5)*min(1.,b*.02),c0=(4.2*sqrt(max(b+3.,0.))+.085*max(b,0.))*mix(.35,1.,smoothstep(0.,1.,rip*1.5-.5*sat(b/(22.*pow(260.,rip)))));          // his pressure wave tears the deck open behind him
   float in_=smoothstep(-4.,10.,b)*smoothstep(0.,.05,rip)*smoothstep(1.,.6,b/(22.*pow(260.,rip)));cov=mix(cov,max(cov,.66),smoothstep(260.,60.,length(w.xy)));cov-=1.3*in_*smoothstep(c0*1.05,c0*.62,y);cov+=.34*in_*exp(-pow((y-c0*1.35)/(c0*.28+1.),2.))*smoothstep(900.,100.,b);}}
 float prof=smoothstep(0.,.09,h)*pow(1.-h,.42);
 float n=tl(p*vec3(1.,1.,1.1),.00125).r*.58+tl(p+170.,.0034).r*.42;
 float d=n-(1.-cov*prof*1.02);if(d<-.16)return 0.;
 if(fine){vec3 q=p+22.*(tl(p,.0042).g-.5);
  d-=(1.-tl(q,.0071).b)*.230+(1.-tl(q,.0173).b)*.140+(1.-tl(q,.043).b)*.080+(1.-tl(q,.11).b)*.040-.215;}
 return sat(d*11.)*mix(.55,1.,h);
}
float hg(float c,float g){return (1.-g*g)/pow(1.+g*g-2.*g*c,1.5)*.0796;}
vec4 slab(vec3 o,vec3 d,float far,float jit,float lo,float hi){
 if(abs(d.z)<1e-4)d.z=1e-4;float ta=(lo-o.z)/d.z,tb=(hi-o.z)/d.z;float t0=max(0.,min(ta,tb)),t1=min(min(far,15000.),max(ta,tb));
 if(t1<=t0)return vec4(0,0,0,1);
 float mu=dot(d,sun),pix=2.*tanF.y/float(textureSize(Depth,0).y);
 float ph=hg(mu,.70)*.9+hg(mu,-.25)*.9+.055;vec3 sum=vec3(0);float T=1.,a=t0+max(2.5,t0*.006)*3.*jit;bool in_=false;
 for(int i=0;i<steps&&T>.012&&a<t1;i++){
  float dt=max(2.2,a*.0040);LOD=log2(max(a*pix,.02));vec3 p=o+d*a;
  if(density(p,false)<=0.){in_=false;a+=dt*2.6;continue;}
  if(!in_){in_=true;a=max(t0,a-dt*1.8);p=o+d*a;}
  float de=density(p,true);
  if(de>.003){
   float sh=0.,st=9.;vec3 q=p;for(int k=0;k<6;k++){q+=sun*st;sh+=density(q,k<3)*st;st*=1.8;}
   float be=exp(-sh*.062)+.26*exp(-sh*.016)+.07*exp(-sh*.004),pw=1.-.72*exp(-de*5.);
   float h=sat((p.z-lo)/(hi-lo));
   vec3 c=vec3(1.,.955,.89)*be*ph*4.9*pw+mix(vec3(.105,.140,.205),vec3(.21,.30,.45),sqrt(h))*(.30+.70*exp(-de*1.6));
   c*=mix(vec3(1.),vec3(.065,.080,.105),storm);{vec3 b=textureLod(Bolt,uv,0.).rgb;c+=vec3(.50,.66,1.)*(b.g*.9+b.b*1.5)*(.3+.7*exp(-sh*.01))+vec3(.55,.70,1.)*flash*exp(-a*.004);}float al=1.-exp(-de*dt*.052);c=mix(skyc(normalize(vec3(d.xy,max(.015,d.z)))),c,exp(-a*.00017));
   sum+=T*al*c;T*=1.-al;}
  a+=dt;}
 return vec4(sum,T);
}
vec4 clouds(vec3 o,vec3 d,float far,float jit){
 vec4 a=slab(o,d,far,jit,B1-alt,T1-alt),b=slab(o,d,far,jit,B2-alt,T2-alt);bool up=o.z<(B1+T2)*.5-alt?false:true;
 if(up){if(a.a<.012)return a;return vec4(a.rgb+a.a*b.rgb,a.a*b.a);}return vec4(b.rgb+b.a*a.rgb,a.a*b.a);}
// burning sheath and tail of the meteor
vec4 burn(vec3 o,vec3 d,float far,float jit){
 if(fire<=0.)return vec4(0,0,0,1);vec3 s=vec3(0);float T=1.,c0=length(M-o),t0=max(0.,c0-Mr*2.2),t1=min(far,c0+Mr*7.),dt=(t1-t0)/170.;if(t1<=t0)return vec4(0,0,0,1);
 for(int i=0;i<170&&T>.02;i++){
  vec3 p=(o+d*(t0+(float(i)+jit)*dt)-M)/Mr;float x=-dot(p,Md);vec3 e=p+Md*x;float r=length(e);if(x<-1.5||r>3.)continue;
  vec3 q=p*.21-Md*(-x*.14)+Md*time*.5;q+=.10*(tx(q*1.7).rgb-.5);float n=tx(q).r*.5+tx(q*2.7).b*.3+tx(q*6.5).b*.2;
  float R0=x<0.?sqrt(max(0.,1.16-x*x)):1.08+.20*x;float edge=(R0-r)+(n-.5)*(1.1+.25*max(x,0.));
  float de=smoothstep(0.,.30,edge)*smoothstep(.36,.62,n+.10);de*=mix(.10,1.,max(smoothstep(.80,1.02,r),smoothstep(.2,1.1,x)));if(de<.004)continue;
  float heat=sat(1.15-.19*max(x,0.)-.55*r/max(R0,.1)+(n-.5)*1.7);
  vec3 c=mix(vec3(.020,.016,.015),vec3(1.5,.22,.018),smoothstep(.18,.55,heat))+vec3(5.5,2.5,.65)*pow(heat,5.);c+=vec3(.13,.12,.12)*(1.-heat)*smoothstep(1.2,2.6,x);
  float al=1.-exp(-de*dt/Mr*(x>1.?1.7:2.3)*fire);s+=T*al*c;T*=1.-al;}
 return vec4(s,T);
}
// torn vapour close to the body: shock cone, streamers off the limbs, scraps of cloud going past the lens
float vap(vec3 p,out float hot){
 p/=cs;
 float x=dot(p,dir);vec3 e=p-dir*x;float r=length(e);hot=0.;float de=0.;
 vec3 q=p;q-=dir*x*.86;q+=dir*time*14.;                       // noise drawn out along the flight
 if(cone>0.){
  float b=1.4-x;                                             // distance behind the shock front
  float rad=2.7+2.5*pow(max(b,0.),.62),th=.17+.14*max(b,0.);vec3 ax=normalize(cross(dir,vec3(0,0,1))),ay=cross(dir,ax);vec2 an=vec2(dot(e,ax),dot(e,ay))/max(r,.01);
  rad+=(tx(vec3(an*.55,x*.02-time*.3)).g-.5)*1.6*min(1.,b*.4);
  float n=tx(vec3(an*1.15,x*.035+time*.5)).r*.5+tx(vec3(an*3.1,x*.05+time*.5)).b*.5;n=smoothstep(.47,.74,n);
  float sh=exp(-pow((r-rad)/th,2.))*smoothstep(0.,.5,b)*exp(-max(b,0.)*.30);
  de+=cone*sh*(n*3.4+.10);hot=sh;}
 if(trail>0.)for(int i=0;i<2;i++){                            // condensation peeling off both fists
  vec3 g=p-(i==0?H0:H1);float b=-dot(g,dir);if(b<0.)continue;vec3 c=g+dir*b;c+=(tx(vec3(b*.05-time*.6,float(i)*.3,.2)).rgb-.5)*min(b*.16,1.2);
  float w=.16+.075*b,m=tx(vec3(c.xy*.16,b*.035-time*.5)).b*.6+tx(vec3(c.yz*.42,b*.07-time*.5)).b*.4;de+=trail*exp(-dot(c,c)/(w*w))*smoothstep(.30,.62,m)*smoothstep(0.,.8,b)*exp(-b*.10)*1.5;}
 if(wisp>0.){float n=tx((p*vec3(1)-dir*x*.80+off*.6)*.021).r*.6+tx((p-dir*x*.80+off*.6)*.064).b*.4;
  de+=wisp*smoothstep(.60,.80,n)*smoothstep(5.,12.,r)*.045;}
 if(spray>0.){vec3 sd=normalize(cross(dir,vec3(0,0,1)));float b=-x+2.,y=dot(p,sd),sl=-1500.-alt,zz=p.z-sl;if(b>0.&&zz>-.3){
   float sg=y>0.?.2:.7,xs=x+time*46.,c0=1.5+.52*b,lean=.30*zz;
   float tall=8.5*smoothstep(0.,9.,b)*exp(-b*.018)*(.30+1.35*tx(vec3(xs*.016,sg,.5)).g)*(.55+.9*tx(vec3(xs*.07,sg,.2)).b);   // ragged crest, plume by plume
   float up=sat(zz/max(tall,.1));vec3 q=vec3(xs*.30,y*.34,zz*.11-time*1.1);q.xy+=.25*(tx(vec3(xs*.05,y*.08,zz*.05)).rg-.5);
   float nn=tx(q*.42).r*.30+tx(q*1.2).b*.30+tx(q*3.1).b*.24+tx(q*7.).b*.16;
   float wl=(abs(y)-c0-lean)/(.45+.05*b+.55*up);float body=exp(-wl*wl)*(1.-up);
   de+=spray*smoothstep(.50,.66,nn*.86+body*.22)*smoothstep(.02,.30,body)*smoothstep(0.,6.,b)*7.;
   de+=spray*.9*exp(-zz*2.6)*exp(-pow((abs(y)-c0)/1.2,2.))*smoothstep(.42,.6,nn)*smoothstep(0.,6.,b);}}
 de/=cs;
 if(rg.w>0.){vec3 w=p*cs;float xx=dot(w,dir);vec3 g=w-dir*xx;float rr=length(g);vec3 ax=normalize(cross(dir,vec3(.3,0,1))),ay=cross(dir,ax);vec2 an=vec2(dot(g,ax),dot(g,ay))/max(rr,.01);  // blast ring left hanging in the air
  float n=tx(vec3(an*.9,rr*.018-time*.12)).r*.55+tx(vec3(an*2.6,rr*.05+xx*.06)).b*.45;float dx=(xx-rg.x)/(rg.z*.55),dr=(rr-rg.y*(1.+.16*(n-.5)))/rg.z;if(dr<0.)dr*=.85;
  de+=rg.w*exp(-dx*dx-dr*dr)*smoothstep(.36,.66,n)*1.6/rg.z;}
 return de;
}
// candidate wakes. b = distance behind the source, s = the same point fixed in the air, so smoke streams back instead of sliding with him
float wake(vec3 p,out float hot){
 hot=0.;float fl=time*45.,de=0.;vec3 ax=normalize(cross(dir,vec3(0,0,1))),ay=cross(dir,ax);
 if(sm==1||sm==5)for(int i=0;i<2;i++){vec3 g=p-(i==0?H0:H1);float b=-dot(g,dir);if(b<0.)continue;vec3 c=g+dir*b;float s=b-fl;
  c+=(tx(vec3(s*.011,float(i)*.37,.2)).rgb-.5)*min(b*.10,1.6);float w=(sm==1?.17:.26)+(sm==1?.030:.055)*b,r2=dot(c,c)/(w*w);if(r2>9.)continue;vec2 k=vec2(dot(c,ax),dot(c,ay))/w;
  float n=tx(vec3(k*.11,s*.020)).r*.55+tx(vec3(k*.26,s*.055)).b*.45;
  de+=exp(-r2*1.2)*smoothstep(.30,.62,n+.22*exp(-b*.12))*smoothstep(0.,.5,b)*exp(-b*.045)*(sm==1?4.2:1.1)*.17/w*1.6;
  if(sm==5){vec3 z=c+(tx(vec3(s*.045,.6,float(i)*.4)).rgb-.5)*min(.2+b*.10,1.5);hot+=exp(-dot(z,z)/(.012+.0011*b))*exp(-b*.06)*3.+exp(-r2*1.6)*.16*exp(-b*.10)*smoothstep(.3,.6,n);}}
 if(sm==2){vec3 g=p+dir*3.4;float b=-dot(g,dir);if(b<0.)return 0.;vec3 c=g+dir*b;float s=b-fl,rad=.42+.62*pow(b,.68),r=length(c);if(r>rad*1.7)return 0.;
  vec3 q=vec3(dot(c,ax),dot(c,ay),s*.85);q/=mix(1.,rad,.45);q.z=s*.5;float n=tx(q*.060).r*.46+(1.-tx(q*.15).b)*.30+(1.-tx(q*.37).b)*.16+(1.-tx(q*.9).b)*.08;
  de=smoothstep(.02,.30,1.-r/rad+(n-.5)*2.1)*smoothstep(0.,.8,b)*3.6*exp(-b*.030);}
 if(sm==3)for(int i=0;i<2;i++){vec3 g=p+dir*.6;float b=-dot(g,dir);if(b<0.)continue;vec3 c=g+dir*b;float s=b-fl,a=b*.85-time*9.+float(i)*PI,R0=.9+.6*smoothstep(0.,5.,b)+.05*b;c-=R0*(cos(a)*ax+sin(a)*ay);
  c+=(tx(vec3(s*.02,float(i)*.4,.7)).rgb-.5)*min(b*.07,1.);float w=.26+.040*b,r2=dot(c,c)/(w*w);if(r2>9.)continue;float n=tx(vec3(dot(c,ax)/w*.12,dot(c,ay)/w*.12,s*.03)).r*.5+tx(vec3(dot(c,ax)/w*.3,dot(c,ay)/w*.3,s*.09)).b*.5;
  de+=exp(-r2)*smoothstep(.30,.60,n+.12)*exp(-b*.045)*smoothstep(0.,1.,b)*5.5*.26/w*1.5;}
 if(sm==4){float x=dot(p,dir);vec3 e=p-dir*x;float r=length(e);vec2 an=vec2(dot(e,ax),dot(e,ay))/max(r,.01);
  for(int i=0;i<2;i++){float b=(i==0?4.6:i==1?.6:-4.0)-x;if(b<0.||b>6.)continue;float rad=.25+(i==0?1.5:i==1?2.2:1.5)*pow(b,.70),n=tx(vec3(an*.9,b*.03-time*.8)).r*.5+tx(vec3(an*3.,b*.05-time*.8)).b*.5;
   de+=exp(-pow((r-rad)/(.10+.07*b),2.))*smoothstep(0.,.4,b)*exp(-b*(i==1?.50:.85))*(.35+1.5*smoothstep(.36,.66,n))*(i==1?1.2:1.5);}}
 if(sm==6){vec3 g=p+dir*2.8;float b=-dot(g,dir);if(b<0.)return 0.;vec3 c=g+dir*b;float s=b-fl*.5,r=length(c),sj=mod(s,6.5)-3.25,R0=1.0+.95*pow(b,.52),th=.30+.030*b;vec2 an=vec2(dot(c,ax),dot(c,ay))/max(r,.01);
  float id=floor(s/6.5),n=tx(vec3(an*.8,id*.37+s*.04)).r*.5+tx(vec3(an*2.4+r*.2,id*.21+s*.12)).b*.5;float dr=r-R0*(1.+.25*(n-.5));
  de=exp(-(dr*dr+sj*sj*.8)/(th*th))*smoothstep(.28,.55,n+.10)*4.5*smoothstep(0.,1.5,b)*exp(-b*.028);
  float w=.22+.03*b;de+=exp(-r*r/(w*w))*smoothstep(.35,.65,tx(vec3(c.xy*.3,s*.04)).r)*1.1*exp(-b*.06);}
 if(sm==7){vec3 g=p-H0;float b=-dot(g,dir);if(b<0.)return 0.;vec3 c=g+dir*b;float s=b-fl*.35;c+=min(b*.07,1.1)*(ax*sin(s*.62)+ay*cos(s*.47+1.))+(tx(vec3(s*.008,.3,.6)).rgb-.5)*min(b*.05,1.1);float w=.045+.0035*b;hot=exp(-dot(c,c)/(w*w))*smoothstep(0.,.25,b)*(1.-smoothstep(42.,60.,b));}
 return de;}
vec4 vapour(vec3 o,vec3 d,float far,float jit){
 vec3 s=vec3(0);float T=1.,t1=min(far,62.*cs),dt=t1/(sm==7?900.:340.),mu=dot(d,sun);float ph=hg(mu,.6)*3.6+.50;
 for(int i=0;i<(sm==7?900:340)&&T>.02;i++){vec3 p=o+d*(float(i)+jit)*dt;float hot,h2,de=vap(p,hot);if(sm==7){wake(p,h2);float al=1.-exp(-h2*dt*38.);s+=T*al*vec3(.85,.022,.028);T*=1.-al;}else if(sm>0&&sm<7){de+=wake(p,h2);s+=T*h2*dt*vec3(.10,.42,1.)*9.+T*h2*h2*dt*vec3(.5,.7,1.)*1.5;}if(de>.002){
  float sh=vap(p+sun*.8*cs,hot)+vap(p+sun*2.*cs,hot);if(sm>0&&sm<7)sh+=(wake(p+sun*.25,h2)*.4+wake(p+sun*.8,h2)*.8+wake(p+sun*1.9,h2)*1.3)*.9;vec3 c=(vec3(1.,.97,.92)*ph*exp(-sh*(spray>0.?1.5:.8))+vec3(.24,.31,.42))*mix(1.,.16,storm)+vec3(.5,.65,1.)*flash*.5;float al=1.-exp(-de*dt);s+=T*al*c;T*=1.-al;}}
 return vec4(s,T);
}
// light tunnel: rays on two cylinders round the flight line, rushing past
vec3 tunnel(vec3 d){
 vec3 ax=normalize(cross(dir,vec3(0,0,1))),ay=cross(dir,ax);vec2 o=vec2(dot(eye,ax),dot(eye,ay)),q=vec2(dot(d,ax),dot(d,ay));float dz=dot(d,dir),ez=dot(eye,dir);vec3 s=vec3(0);
 vec3 ca=mix(vec3(.05,.07,.85),vec3(.95,.36,.10),gold),cb=mix(vec3(.30,.50,1.9),vec3(2.0,1.15,.50),gold),deep=mix(vec3(.006,.010,.10),vec3(.10,.035,.030),gold);
 float A=max(dot(q,q),1e-6),B=dot(o,q);
 for(int i=0;i<3;i++){float R0=i==0?10.:i==1?19.:40.,C=dot(o,o)-R0*R0,t=(-B+sqrt(max(B*B-A*C,0.)))/A;vec2 c=normalize(o+q*t);float z=ez+dz*t,fz=float(i)*.31;
  float tw=.0035*z;c=mat2(cos(tw),-sin(tw),sin(tw),cos(tw))*c;
  float n=tx(vec3(c*.62+fz,z*.0011-tt*(.9-.2*float(i)))).r,m=tx(vec3(c*2.3+fz,z*.0016-tt*1.3)).b,k=tx(vec3(c*6.1,z*.0022-tt*1.7+fz)).g;
  float ray=smoothstep(.46,.74,n*.62+m*.38);float thin=smoothstep(.66,.80,k)*smoothstep(.45,.6,m);float f=exp(-abs(z)*.0012);
  s+=(ca*ray*.85+cb*thin*exp(-abs(z)*.0045))*f*(i==0?.9:.75);}
 float e=acos(clamp(dot(d,dir),-1.,1.));s+=deep+cb*(.55*exp(-e*5.5)+3.5*exp(-e*22.))+vec3(1.)*9.*exp(-e*e*900.);return s;}
vec3 sea(vec3 d,float t){
 vec3 p=eye+d*t+off;float fw=t*2.*tanF.y/float(textureSize(Depth,0).y)/max(.08,-d.z);LOD=log2(max(fw,.02));vec3 q=vec3(p.xy,300.);
 vec2 g=(tl(q,.0019).rg-.5)*.20+(tl(q,.0071).gr-.5)*.16+(tl(q,.021).rg-.5)*.12+((tl(q,.085).rg-.5)*.30+(tl(q,.33).gr-.5)*.26+(tl(q,1.3).rg-.5)*.16)*spray;vec3 n=normalize(vec3(g,1.));
 vec3 r=reflect(d,n);r.z=abs(r.z);float f=.03+.9*pow(1.-sat(dot(-d,n)),5.);vec3 c=mix(vec3(.006,.038,.085),skyc(r)*.8,f);
 if(spray>0.){vec3 sd=normalize(cross(dir,vec3(0,0,1)));vec3 w=p-off;float b=-dot(w,dir)+.5,y=abs(dot(w,sd)),c0=.9+.50*b;float m=tl(p,.11).b*.45+tl(p,.37).b*.35+tl(p,1.2).b*.2;
  float fo=smoothstep(-1.,2.5,b)*(smoothstep(c0+.5,c0-1.2,y)*.75+exp(-pow((y-c0)/(.7+.06*b),2.)));float lace=1.-smoothstep(.0,.13,abs(tl(p,.16).g-.5))+.8*(1.-smoothstep(.0,.16,abs(tl(p,.43).g-.5)));c=mix(c,vec3(.62,.70,.76)*(.45+.8*m),sat(fo*(.75*lace*smoothstep(.36,.62,m)+smoothstep(.58,.74,m+.10*fo))));}
 return mix(c,vec3(.40,.54,.72),1.-exp(-t*.00006));
}
void main(){
 vec2 s=(uv+J.xy/vec2(textureSize(Depth,0)))*2.-1.;vec3 d=normalize(F+R*s.x*tanF.x+U*s.y*tanF.y);float jit=hash(vec3(gl_FragCoord.xy*.731,J.z*37.+1.));
 if(front==1){float z=texture(Depth,uv).r;if(z>3500.){col=vec4(0,0,0,1);return;}z/=dot(d,F);vec4 f=burn(eye,d,z,jit),v=vapour(eye,d,z,jit);f.rgb=v.rgb+v.a*f.rgb;f.a*=v.a;float h=1.-exp(-max(0.,z-30.)*.0011);col=vec4(f.rgb+skyc(normalize(vec3(d.xy,max(.02,d.z))))*h*f.a,f.a*(1.-h));return;}
 if(tun>=1.){col=vec4(tunnel(d),1);return;}
 vec3 c=skyc(d);if(d.z<-.002)c=sea(d,(-1500.-alt-eye.z)/d.z);
 c*=mix(1.,.10,storm);vec4 k=clouds(eye,d,1e6,jit);{vec3 b=textureLod(Bolt,uv,0.).rgb;c+=vec3(.5,.66,1.)*(b.g+b.b)*.5;}c=c*k.a+k.rgb;c=mix(c,vec3(.56,.67,.80),(1.-storm)*.45*exp(-abs(d.z+.004)*30.));
 {float r_=textureLod(Bolt,uv,0.).r;c+=vec3(.80,.88,1.)*r_*9.;}vec4 fb=burn(eye,d,1e6,jit);c=c*fb.a+fb.rgb;vec4 v=vapour(eye,d,1e6,jit);c=c*v.a+v.rgb;if(tun>0.)c=mix(c,tunnel(d),tun);col=vec4(c,1);
}
