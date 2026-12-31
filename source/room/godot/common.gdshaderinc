#include "wx.gdshaderinc"
uniform ivec2 wom=ivec2(0); uniform ivec2 nsm=ivec2(0); uniform int wcn=0; uniform vec4 wcb[12]; uniform float wch[12];
uniform sampler3D grid : filter_linear, repeat_disable;
uniform sampler2D atlas : filter_linear, repeat_disable;
uniform sampler2D smap : filter_nearest, repeat_disable;
uniform mat4 sunm; uniform vec3 sund; uniform vec3 sunc; uniform vec3 gdim; uniform int rn=1; uniform vec3 rlo[56]; uniform vec3 rsz[56]; uniform vec3 rc0[56]; uniform vec3 rla[56]; uniform int rfix=-1; uniform int acol=1; uniform vec3 smk=vec3(0.0024,0.0011,0.0); varying flat int rm; uniform float expo=0.43; uniform vec3 wb=vec3(1.0); uniform vec3 dayc=vec3(1.0); uniform int lrm[8];
global uniform vec4 d_lsk; uniform int ln=0; uniform vec4 lpos[8]; uniform vec3 lcol[8]; uniform vec3 ldir[8]; uniform vec3 lrt[4]; uniform vec3 lup[4];
uniform sampler2D ls0 : filter_nearest, repeat_disable; uniform sampler2D ls1 : filter_nearest, repeat_disable; uniform sampler2D ls2 : filter_nearest, repeat_disable; uniform sampler2D ls3 : filter_nearest, repeat_disable; uniform float bk=1.0;
vec3 tone(vec3 x){ x*=expo*wb; x=max(mix(vec3(dot(x,vec3(0.3,0.59,0.11))),x,1.10),vec3(0.0)); x=(x*(2.51*x+0.03))/(x*(2.43*x+0.59)+0.14); x=clamp(x,0.0,1.0); return mix(12.92*x,1.055*pow(x,vec3(0.41667))-0.055,step(0.0031308,x)); }
int froom(vec3 p){ if(rfix>=0) return rfix; int b=0; float d=1e9; for(int i=0;i<rn;i++){ vec3 q=max(max(rlo[i]-p,p-rlo[i]-rsz[i])-vec3(0.0,0.1,0.0),vec3(0.0)); float e=dot(q,q); if(e<d-1e-5){ d=e; b=i; } } return b; }
vec3 lin(vec3 c){ return pow(c,vec3(2.2)); }
vec3 amb(vec3 p, vec3 n){
	vec3 q=clamp((p-rlo[rm])/rsz[rm],0.5/gdim,1.0-0.5/gdim); q.x=(q.x+float(rm))/float(rn); vec3 n2=n*n;
	vec3 b=vec3(n.x<0.0?1.0:0.0,n.y<0.0?3.0:2.0,n.z<0.0?5.0:4.0);
	return rla[rm]+dayc*(texture(grid,vec3(q.xy,(q.z+b.x)/6.0)).rgb*n2.x+texture(grid,vec3(q.xy,(q.z+b.y)/6.0)).rgb*n2.y+texture(grid,vec3(q.xy,(q.z+b.z)/6.0)).rgb*n2.z);
}
vec3 lvl(vec2 uv, vec4 r){ vec3 c=texture(atlas,(r.xy+clamp(uv*r.zw,vec2(0.6),r.zw-0.6)+vec2(512.0*float(rm%acol),320.0*float(rm/acol)))/vec2(512.0*float(acol),320.0*float((rn+acol-1)/acol))).rgb; return c*dayc+min(c,vec3(1.2))*rla[rm]; }
vec3 refl(vec3 p, vec3 r, float rough){
	vec3 lo=rlo[rm]; vec3 h=lo+rsz[rm]; vec3 s=sign(r)*max(abs(r),vec3(1e-4));
	vec3 t=max((h-p)/s,(lo-p)/s); vec3 d=normalize(p+s*max(min(t.x,min(t.y,t.z)),0.0)-rc0[rm]);
	vec2 uv=vec2(0.5+atan(d.x,-d.z)/6.2831853,acos(clamp(d.y,-1.0,1.0))/3.14159265);
	vec3 a=lvl(uv,vec4(0,0,512,256)),b=lvl(uv,vec4(0,256,128,64)); 
	if(rough<0.3) return mix(a,b,smoothstep(0.06,0.3,rough));
	vec3 c=lvl(uv,vec4(130,256,64,32)); if(rough<0.5) return mix(b,c,(rough-0.3)/0.2);
	vec3 e=lvl(uv,vec4(196,256,32,16)); if(rough<0.72) return mix(c,e,(rough-0.5)/0.22);
	return mix(e,lvl(uv,vec4(230,256,32,16)),(rough-0.72)/0.28);
}
const vec2 KS[8]={vec2(0.2500,0.0000),vec2(-0.3193,0.2925),vec2(0.0489,-0.5569),vec2(0.4024,0.5249),vec2(-0.7385,-0.1306),vec2(0.6996,-0.4450),vec2(-0.2340,0.8705),vec2(-0.4463,-0.8593)};
const vec2 KL[6]={vec2(0.2887,0.0000),vec2(-0.3687,0.3377),vec2(0.0564,-0.6430),vec2(0.4647,0.6061),vec2(-0.8528,-0.1508),vec2(0.8078,-0.5139)};
float ign(vec2 p){ return fract(52.9829189*fract(dot(p,vec2(0.06711056,0.00583715)))); }
// distances are kept between .3 and 1: the engine's color curve bends smaller numbers by up to a hundredth (see depth.gdshader)
float dep(vec2 u){ vec3 c=textureLod(smap,u,0.0).rgb; return (dot(c,vec3(1.0,1.0/255.0,1.0/65025.0))-0.3)/0.7; }
float shadow(vec3 p, vec3 n, vec2 fc){
	vec3 s=(sunm*vec4(p+n*0.018*bk,1.0)).xyz; if(s.x<0.0||s.y<0.0||s.x>1.0||s.y>1.0) return 1.0; float z=s.z-smk.y*bk; float a=ign(fc)*6.2831853; vec2 e=vec2(cos(a),sin(a))*smk.x; mat2 k=mat2(e,vec2(-e.y,e.x)); float o=0.0;
	for(int i=0;i<8;i++) o+=step(z,dep(s.xy+k*KS[i]));
	return o*0.125;
}
vec3 ltap(int i, vec2 u){ if(i==0) return textureLod(ls0,u,0.0).rgb; if(i==1) return textureLod(ls1,u,0.0).rgb; if(i==2) return textureLod(ls2,u,0.0).rgb; return textureLod(ls3,u,0.0).rgb; }
float lshadow(int i, vec3 p, vec2 fc){ float own=lrm[i]==rm?1.0:0.0;
	vec3 d=p-lpos[i].xyz; float z=dot(d,ldir[i]); if(z<0.02||d_lsk[i]<=0.0) return own; vec2 u=vec2(dot(d,lrt[i]),-dot(d,lup[i]))/(z*2.1445)*0.5+0.5; vec2 e=min(u,1.0-u); float k=clamp(min(e.x,e.y)*14.0,0.0,1.0); if(k<=0.0) return own;
	float w=0.3+0.7*(length(d)/12.0-0.0022); float a=ign(fc)*6.2831853; vec2 c=vec2(cos(a),sin(a))*0.007; mat2 m=mat2(c,vec2(-c.y,c.x)); float o=0.0;
	for(int j=0;j<6;j++) o+=step(w,dot(ltap(i,u+m*KL[j]),vec3(1.0,1.0/255.0,1.0/65025.0)));
	return mix(own,o/6.0,k*d_lsk[i]);
}
vec3 bump(vec3 n, vec3 p, vec2 uv, vec2 t){
	vec3 a=dFdx(p),b=dFdy(p); vec2 c=dFdx(uv),d=dFdy(uv); vec3 bp=cross(b,n),ap=cross(n,a); vec3 T=bp*c.x+ap*d.x,B=bp*c.y+ap*d.y;
	float k=inversesqrt(max(max(dot(T,T),dot(B,B)),1e-20)); float z=sqrt(max(1.0-dot(t,t),0.05)); return normalize(T*k*t.x-B*k*t.y+n*z);
}
vec3 lit(vec3 alb, float metal, float rough, float ao, vec3 n, vec3 ng, vec3 p, vec3 v, vec3 irr, float fuzz, vec2 fc, float kspec, float ksun){
	float nv=clamp(dot(n,v),0.02,1.0); vec3 f0=mix(vec3(0.04),alb,metal); vec4 r=rough*vec4(-1.0,-0.0275,-0.572,0.022)+vec4(1.0,0.0425,1.04,-0.04); float a4=min(r.x*r.x,exp2(-9.28*nv))*r.x+r.y; vec2 ab=vec2(-1.04,1.04)*a4+r.zw;
	vec3 fs=f0*ab.x+ab.y; float so=clamp(pow(nv+ao,exp2(-16.0*rough-1.0))-1.0+ao,0.0,1.0);
	ao=pow(ao,1.35); vec3 dif=alb*(1.0-metal)*irr*mix(vec3(ao),vec3(1.0),alb*(1.0-ao)*0.6*(1.0-metal));
	vec3 sp=refl(p,reflect(-v,n),rough)*fs*so*kspec;
	dif+=alb*irr*ao*fuzz*pow(1.0-nv,3.0)*0.9;
	float nl=dot(n,sund); if(ksun>0.0&&((nsm[rm>>5]>>(rm&31))&1)==0&&sunc.r>0.0&&nl>0.0&&dot(ng,sund)>-0.1){ float s=shadow(p,ng,fc); if(s>0.0){ vec3 h=normalize(v+sund); float nh=max(dot(n,h),0.0); float al=max(rough*rough,0.02); float dn=nh*nh*(al*al-1.0)+1.0; float D=al*al/(3.1416*dn*dn); vec3 F=f0+(1.0-f0)*pow(1.0-max(dot(v,h),0.0),5.0); dif+=sunc*nl*s*(alb*(1.0-metal)*0.62+min(D*0.25/(max(nl,nv)*(1.0-al*0.5)+al*0.5),6.0)*F*kspec); } }
	for(int i=0;i<8;i++){ if(i>=ln) break;   // lamps that are switched on
		vec3 L=lpos[i].xyz-p; float d2=dot(L,L); L*=inversesqrt(max(d2,1e-6)); float q=dot(n,L); if(q<=0.0||dot(ng,L)<-0.1) continue;
		float t=dot(-L,ldir[i]); float k=1.0/(d2+0.05); if(lpos[i].w>1.5) k*=mix(0.42,1.0,smoothstep(0.45,0.78,abs(t))); else if(lpos[i].w>0.5) k*=smoothstep(0.12,0.62,t); else if(lpos[i].w<-0.5){ float tq=TIME+float(i)*1.7; k*=0.90+0.07*sin(tq*7.3+sin(tq*3.1)*2.0)+0.05*sin(tq*12.7); }   // firelight wavers

		if(k*lcol[i].r<0.004||(i>3&&lrm[i]!=rm)) continue; if(i<4) k*=lshadow(i,p+ng*0.02,fc);
		vec3 h=normalize(v+L); float nh=max(dot(n,h),0.0); float al=max(rough*rough,0.06); float dn=nh*nh*(al*al-1.0)+1.0; float D=al*al/(3.1416*dn*dn); vec3 F=f0+(1.0-f0)*pow(1.0-max(dot(v,h),0.0),5.0);
		dif+=lcol[i]*k*q*(alb*(1.0-metal)*mix(ao,1.0,0.5)+min(D*0.25/(max(q,nv)*(1.0-al*0.5)+al*0.5),4.0)*F*kspec); }
	return dif+sp;
}

bool wout(vec3 p){   // an outdoor spot with nothing over it
	if(d_wx.x+d_wx.y+d_wx.z<=0.0||((wom[rm>>5]>>(rm&31))&1)==0) return false; for(int i=0;i<wcn;i++) if(p.x>wcb[i].x&&p.z>wcb[i].y&&p.x<wcb[i].z&&p.z<wcb[i].w&&p.y<wch[i]) return false; return true; }
void weather(vec3 p, vec3 ng, bool soft, inout vec3 a, inout float r, inout float m){
	float tp=smoothstep(0.35,0.7,ng.y); float w=d_wx.y*(0.35+0.65*tp); a*=1.0-0.38*w; if(!soft) r=mix(r,min(r,0.16),max(w,d_wx.z*tp*smoothstep(0.38,0.58,wn_(p.xz*0.7+3.0)*0.65+wn_(p.xz*2.9)*0.35))); float s=wsnow(p,ng.y,1.0); a=mix(a,wwhite(p),s); r=mix(r,0.92,s); m*=1.0-s; }
