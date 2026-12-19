// CPU raster pass. Compile with g++ -std=c++17 -O3 -ffast-math -fopenmp
#include<bits/stdc++.h>
using namespace std;
struct V{
 float x=0,y=0,z=0;
 V operator+(V b)const{return{x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return{x-b.x,y-b.y,z-b.z};}
 V operator*(float a)const{return{x*a,y*a,z*a};}
 V operator*(V b)const{return{x*b.x,y*b.y,z*b.z};}
 float dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 V unit()const{return *this*(1/sqrtf(dot(*this)+1e-15f));}
};
float sat(float x){return max(0.f,min(1.f,x));}
float sq(float x){return x*x;}
V mix(V a,V b,float t){return a*(1-t)+b*t;}
V transform(float*m,V a,float w=1){return{a.x*m[0]+a.y*m[4]+a.z*m[8]+m[12]*w,a.x*m[1]+a.y*m[5]+a.z*m[9]+m[13]*w,a.x*m[2]+a.y*m[6]+a.z*m[10]+m[14]*w};}
struct Mat{V c,e;float metal,rough,road;};
struct Geometry{int n,f,tex;Mat mat;V *p,*norm;float *uv,*ix;};
struct Vertex{V pos,n,p;float u,v;};
struct Pixel{V p,n;float u,v;int id=-1;float inv=0;};
vector<Geometry> gs;
using B=unsigned char;
vector<B> readfile(string file){
 ifstream in("../frames/"+file,ios::binary|ios::ate);assert(in);vector<B> d(in.tellg());in.seekg(0);in.read((char*)d.data(),d.size());return d;
}
const int W=720,H=1280,S=1024;
V sun=V{-.49,1,.52}.unit();
V light(V p){return{(p.x+.49f*p.y)*30+S/2,(p.z-.52f*p.y)*30+S/2,p.y};}
float rnd(int i){unsigned k=i*2654435761u;k^=k>>16;k*=2246822519u;k^=k>>13;return (k&65535)/65535.f;}
V white={1,1,1};
int main(int argc,char**argv){
 auto raw=readfile("scene"),tex=readfile("tex");
 for(float*r=(float*)raw.data();r<(float*)(raw.data()+raw.size());){
  Geometry g;g.n=r[0];g.f=r[1];g.tex=r[2];memcpy(&g.mat,r+3,sizeof(Mat));r+=12;
  g.p=(V*)r;r+=g.n*3;g.norm=(V*)r;r+=g.n*3;g.uv=r;r+=2*g.n;g.ix=r;r+=g.f;gs.push_back(g);
 }
 vector<int> jobs;
 if(argc==1)for(int i=0;i<1440;i++)jobs.push_back(i);
 else for(int j=1;j<argc;j++)jobs.push_back(atoi(argv[j]));
 #pragma omp parallel for schedule(dynamic)
 for(int fr:jobs){
  auto data=readfile(to_string(fr)+".bin");
  float*c=(float*)data.data(),f=c[16]*H*.5,flash=c[20],t=c[22],focus=c[23];
  V eye{c[17],c[18],c[19]};int beat=c[21];bool home=!beat||t>=58;
  vector<Pixel> pix(W*H);vector<float> shadow(S*S,-100);
  vector<V> rgb(W*H),temp(W*H),blur(W*H);
  vector<Vertex> vs;
  for(float*o=c+24;o<(float*)(data.data()+data.size());o+=17){
   int id=o[0];auto& g=gs[id];vs.resize(g.n);
   for(int j=0;j<g.n;j++){
    auto& v=vs[j];v.pos=transform(o+1,g.p[j]);v.n=transform(o+1,g.norm[j],0).unit();
    v.u=g.uv[2*j];v.v=g.uv[2*j+1];
   }
   for(int pass=0;pass<2;pass++){
    int w=pass?W:S,h=pass?H:S;
    for(auto&v:vs){
     if(!pass)v.p=light(v.pos);
     else{auto a=transform(c,v.pos);float r=-1.f/a.z;v.p={w*.5f+f*r*a.x,h*.5f-f*r*a.y,r};}
    }
    for(int j=0;j<g.f;j+=3){
     auto&a=vs[g.ix[j]],&b=vs[g.ix[j+1]],&d=vs[g.ix[j+2]];
     V x=a.p,y=b.p,z=d.p;
     if(pass&&min({x.z,y.z,z.z})<0)continue;
     int l=max(0,(int)ceilf(min({x.x,y.x,z.x}))),r=min(w-1,(int)floorf(max({x.x,y.x,z.x})));
     if(l>r)continue;
     int top=max(0,(int)ceilf(min({x.y,y.y,z.y}))),bot=min(h-1,(int)floorf(max({x.y,y.y,z.y})));
     if(top>bot)continue;
     V u=y-x,v=z-x;float det=u.x*v.y-u.y*v.x;
     if(abs(det)<.0001)continue;
     float di=1/det;
     for(int row=top;row<=bot;row++)for(int col=l;col<=r;col++){
      float e=((col-x.x)*v.y-(row-x.y)*v.x)*di,k=(u.x*(row-x.y)-u.y*(col-x.x))*di;
      if(e<0||k<0||e+k>1)continue;
      int at=row*w+col;float depth=x.z+e*u.z+k*v.z;
      if(!pass){shadow[at]=max(shadow[at],depth);continue;}
      auto& p=pix[at];if(depth<=p.inv)continue;
      p.id=id;p.inv=depth;
      e*=y.z/depth;k*=z.z/depth;float q=1-e-k;
      p.p=a.pos*q+b.pos*e+d.pos*k;p.n=(a.n*q+b.n*e+d.n*k).unit();
      p.u=a.u*q+b.u*e+d.u*k;p.v=a.v*q+b.v*e+d.v*k;
     }
    }
   }
  }
  V fog=home?V{.38,.195,.09}:beat==3?V{.032,.07,.14}:V{.086,.042,.079};
  for(int i=0;i<W*H;i++){
   auto& a=pix[i];int x=i%W,y=i/W;
   if(!home && a.id<0){
    V ray{(x-W*.5f)/f,(H*.5f-y)/f,-1};
    V dir{ray.dot({c[0],c[1],c[2]}),ray.dot({c[4],c[5],c[6]}),ray.dot({c[8],c[9],c[10]})};
    if(dir.y<-.01){
     float dist=-eye.y/dir.y;
     a.p=eye+dir*dist;a.inv=1/dist;a.n={0,1,0};a.u=a.p.x/5;a.v=a.p.z/5;
     static int road=find_if(gs.begin(),gs.end(),[](const Geometry&g){return g.mat.road>0;})-gs.begin();a.id=road;
    }
   }
   if(a.id<0){rgb[i]=fog*(.5f+float(y)/H);continue;}
   auto&g=gs[a.id];auto m=g.mat;
   V base=m.c;
   if(g.tex>=0){
    int u=int(floorf(a.u*512))&511,v=int(floorf(a.v*512))&511;
    auto p=&tex[((g.tex*512+v)*512+u)*3];V al{p[0]/255.f,p[1]/255.f,p[2]/255.f};base=al*al*base;
   }
   V p=a.p,n=a.n,view=(eye-p).unit();
   if(n.dot(view)<0)n=n*-1;
   V l=light(p);float sh=1;
   if(l.x>3&&l.x<S-4&&l.y>3&&l.y<S-4){
    for(int j=-1;j<=1;j++)for(int k=-1;k<=1;k++)if(shadow[(int(l.y+.5)+j)*S+int(l.x+.5)+k]>l.z+.084)sh-=.083;
   }
   float ao=1;
   for(int off:{-8,8,-W*8,W*8,17*W+9,-17*W-9,12*W-14,-12*W+14}){
    if(i+off>=0&&i+off<W*H&&pix[i+off].id>=0){
     V d=pix[i+off].p-p;
     ao-=.105*sat(n.dot(d.unit())-.16f)*sat(1-d.dot(d)*1.9f);
    }
   }
   V color=base*(home?V{.38,.26,.18}:V{.18,.23,.36})*(ao*(.82+.27*n.y));
   float fres=powf(1-sat(view.dot(n)),4);
   auto lit=[&](V dir,V col){
    float diff=sat(n.dot(dir)),spec=powf(sat(n.dot((view+dir).unit())),8+76*(1-m.rough));
    color=color+col*(base*(diff*(1-.38*m.metal))+mix(white,base,m.metal)*(spec*(.048+.38*m.metal+.21*fres)));
   };
   lit(sun,(home?V{1.64,1.09,.62}:V{.78,.99,1.58})*sh);
   auto point=[&](V a,V col){V b=a-p;lit(b.unit(),col*(1/(1+b.dot(b))));};
   if(t>=58){color=color*V{.22,.32,.47};point({0,5,-4},{2,5,10});}
   else if(home){point({3,5,4},{12,7.5,4.3});point({0,5,-4},{6,7,13});}
   else{
    point({3,6,5},{10,17,29});
    if(beat==3)point({0,3,0},V{4,13,26}*(1+3*sat(t-51)*(1-sat(t-55.3))));
    else{
     point({0,7,-5},V{131,28,6}*(sat(t-15.63f)*(.9+.14*sin(t*5))));
     if(beat==2)point({2,5,1},{5,2.1,.83});
    }
   }
   color=color*ao+m.e*2.4f+V{.15,.21,.32}*(fres*(m.metal+.095));
   float fogMix=1-expf(-sq((home?.018f:.029f)/a.inv));
   rgb[i]=mix(color,fog,fogMix);
  }
  // Wisps over the cup, occluded by the actual rim. The last shot is cold.
  if(t<2.4){
   for(int k=0;k<3;k++)for(int j=0;j<92;j++){
    float a=j/92.f,phase=6*a-2*t+2.1*k;
    V center=transform(c,V{1.19f+.088f*sinf(phase),2.881f+a*.92f,.87f+.065f*cosf(phase)});
    int x=W*.5-f*center.x/center.z,y=H*.5+f*center.y/center.z;
    float radius=18+28*a;
    for(int r=max(0,y-int(radius));r<min(H,y+int(radius));r++)for(int b=max(0,x-int(radius));b<min(W,x+int(radius));b++){
     int i=r*W+b;if(pix[i].inv> -1/center.z)continue;
     float w=sat(1-(sq(b-x)+sq(r-y))/sq(radius));
     rgb[i]=mix(rgb[i],V{1.1,.95,.83},.013f*w*w*(1-a));
    }
   }
  }
  if(!home){
   for(int y=H-1;y>=0;y--)for(int x=0;x<W;x++){
    int i=y*W+x;auto&p=pix[i];if(p.id<0||p.p.y>.055)continue;
    int horizon=int(H*.49+f*c[9]);
    int yy=horizon*2-y+int((rnd(y)*2-1)*13);
    if(yy>0&&yy<H)rgb[i]=mix(rgb[i],rgb[yy*W+x],.19*sat(1-p.n.dot((eye-p.p).unit())));
   }
   for(int j=0;j<1370;j++){
    int x=rnd(j*3)*W,y=fmodf(rnd(j+89)+t*(.66+.71*rnd(j+7)),1)*H;
    for(int k=0;k<5+12*rnd(j*31);k++){
     int a=(y+k)*W+x-k/6;
     if(a>0&&a<W*H)rgb[a]=rgb[a]+V{.063,.077,.084}*(.78*rnd(j+693));
    }
   }
  }
  for(int y=0;y<H;y++){
   V sum;for(int x=-6;x<W;x++){
    if(x+6<W)sum=sum+rgb[y*W+x+6];
    if(x>6)sum=sum-rgb[y*W+x-7];
    if(x>=0)temp[y*W+x]=sum*(1/13.f);
   }
  }
  for(int x=0;x<W;x++){
   V sum;for(int y=-6;y<H;y++){
    if(y+6<H)sum=sum+temp[(y+6)*W+x];
    if(y>6)sum=sum-temp[(y-7)*W+x];
    if(y>=0)blur[y*W+x]=sum*(1/13.f);
   }
  }
  vector<B> out(W*H*3);
  for(int i=0;i<W*H;i++){
   float coc=sat((abs(pix[i].inv-1/focus)-.015)*min(focus,6.f)*.55);
   V c=mix(rgb[i],blur[i],coc)+blur[i]*.14;
   float vignette=1-.134*(sq((i%W-W*.5f)/(W*.5f))+sq((i/W-H*.5f)/(H*.5f)));
   auto tone=[&](float x){
    x=max(0.f,x*vignette);
    float s=sqrtf(sat(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14)));
    return B(255*sat((s*(1-flash)+flash+.015*(rnd(i+fr*183)-.5))*sat((60-t)*1.32)*sat(1.75f*abs(t-58)+.06f)));
   };
   out[i*3]=tone(c.x);out[i*3+1]=tone(c.y);out[i*3+2]=tone(c.z);
  }
  char path[64];sprintf(path,"../frames/%04d.ppm",fr);
  ofstream file(path,ios::binary);file<<"P6\n"<<W<<" "<<H<<"\n255\n";file.write((char*)out.data(),out.size());
 }
}
