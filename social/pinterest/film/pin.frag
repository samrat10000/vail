#version 330
// Energy aura for the Pinterest stills: tongues of charge that follow Veil's outline. Clear edges and filaments, never smoke.
in vec2 uv;out vec4 col;
uniform sampler3D N3;uniform sampler2D Far;
uniform float aspect,unit,time,power,reach;uniform vec2 core;uniform vec3 deep,hot;
float n1(vec3 p){return texture(N3,p).g;}
void main(){
 vec2 s=uv*2.-1.;vec2 p=(s-core)*vec2(aspect,1.)/unit;float far=max(0.,texture(Far,uv).r);
 float up=clamp((p.y+3.6)/9.,0.,1.);
 vec2 q=p;q.x*=1.-.10*up;q+=.9*(vec2(n1(vec3(p*.07-vec2(0,time),.2)),n1(vec3(p*.07+.4,.6)))-.5)*(1.+up);
 q+=.35*(vec2(n1(vec3(p*.23-vec2(0,time),.7)),n1(vec3(p*.23+.3,.1)))-.5);
 float lick=n1(vec3(q.x*.17,q.y*.045-time,.31))*.65+n1(vec3(q.x*.42,q.y*.10-time,.77))*.35;
 float R=reach*(.35+1.5*up)*smoothstep(.30,.72,lick)+.10;
 float t=far/R,body=smoothstep(1.,.0,t),edge=exp(-pow((t-.86)/.10,2.));
 float st=0.,w=1.;for(int i=0;i<4;i++){float f=pow(1.8,float(i));float n=n1(vec3(q.x*.16*f,q.y*.030*f-time,.13+.2*float(i)));st+=w*pow(1.-min(1.,abs(n-.5)*9.),6.);w*=.7;}
 vec3 c=deep*body*(.22+.55*body)+mix(deep,hot,.35)*edge*.55*smoothstep(4.5,.5,far)+mix(deep,hot,.55)*st*body*1.25+hot*exp(-far*9.)*1.1+deep*exp(-far*.55)*.10;
 col=vec4(c*power*smoothstep(2.6,1.5,far),1);   // no loose flames far from the body
}
