shader_type spatial; render_mode unshaded, cull_front, ambient_light_disabled;
#include "wx.gdshaderinc"
#include "aurora.gdshaderinc"
uniform float nt=0.0;   // how far into the night it is
uniform sampler2D t : filter_linear, repeat_enable; uniform float u0; uniform vec3 blo; uniform vec3 bhi; uniform bool ins=false; uniform int gk=0; uniform vec4 lot=vec4(0.5,3.0,9.6,8.0); uniform float gy=-0.45; uniform vec3 drive=vec3(0.0,-1.0,9.0); uniform vec3 path=vec3(0.0,-1.0,9.0); uniform vec4 foot=vec4(0.0,0.0,6.0,6.0); uniform vec3 skc=vec3(1.0); uniform vec3 hzc=vec3(0.0); uniform vec3 bgc=vec3(0.914,0.902,0.882); varying vec3 w;
float h2(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float ns(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y); }
void vertex(){ w=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; }
void fragment(){
	vec3 o=CAMERA_POSITION_WORLD; vec3 e=normalize(w-o); vec3 s=sign(e)*max(abs(e),vec3(1e-5)); vec3 lo=blo+0.04; vec3 hi=bhi-0.04;
	vec3 a=(lo-o)/s,b=(hi-o)/s; vec3 n=min(a,b),f=max(a,b); float t0=max(n.x,max(n.y,n.z)),t1=min(f.x,min(f.y,f.z));
	vec3 d=normalize(w); vec3 c=pow(textureLod(t,vec2(u0+atan(d.x,-d.z)/6.2831853,acos(d.y)/3.14159265),0.0).rgb,vec3(2.2))*1.9; c=mix(c,vec3(1.0),0.10); c=wsky(c,d);
	if(e.y<-0.004){   // dry sand around the house, running out into the sea and the hillside
		vec2 q=o.xz+e.xz*((gy-o.y)/e.y); vec2 r=max(abs(q-lot.xy)-lot.zw,vec2(0.0)); float dd=length(r)+(ns(q*0.55)-0.5)*1.8+(ns(q*2.3)-0.5)*0.5;
		float far2=clamp(length(q-o.xz)*0.05,0.0,1.0); float g=ns(q*1.3)*0.5+ns(q*5.0)*0.3+mix(ns(q*34.0),0.5,far2)*0.2;
		vec3 sa=vec3(0.80,0.66,0.48)*(0.72+0.5*g); sa=mix(sa,sa*vec3(0.55,0.56,0.6),smoothstep(1.6,3.2,dd)); if(gk==0) c=mix(c,sa,1.0-smoothstep(3.0,3.7,dd)); else if(o.y>gy){ vec2 bq=q*vec2(58.0,64.0)+vec2(ns(q*9.0)*3.0); float bl=mix(ns(bq)*0.6+ns(bq*2.3)*0.4,0.5,far2); float cl=ns(q*0.35); vec3 gs=mix(vec3(0.075,0.135,0.030),vec3(0.165,0.235,0.065),g*0.6+cl*0.4)*(0.45+1.10*bl); gs=mix(gs,vec3(0.125,0.185,0.060)*(0.8+0.4*cl),far2*0.75);
			vec2 pq=q-vec2(path.x,path.z); float pw=max(abs(pq.x)-path.y,-pq.y); vec2 p2=q-vec2(drive.x,drive.z); float dw=max(abs(p2.x)-drive.y,-p2.y); if(dw<pw){ pw=dw; pq=vec2(p2.x,p2.y*0.36); } if(pw<0.12){ float jn=min(abs(fract(pq.y/0.92+0.5)-0.5)*0.92,1.0); vec3 pc=vec3(0.52,0.50,0.46)*(0.80+0.25*ns(q*60.0)*(1.0-far2)+0.18*(ns(q*3.0)-0.5)); pc*=1.0-0.55*(1.0-smoothstep(0.008,0.022,jn))*(1.0-far2); gs=mix(pc,gs,smoothstep(-0.015,0.03+0.05*bl,pw)); }
			vec2 hb=max(abs(q-foot.xy)-foot.zw,vec2(0.0)); gs*=1.0-0.45*exp(-length(hb)*1.6); c=mix(c,gs*1.55,1.0-smoothstep(14.0,30.0,length(q-lot.xy)-6.0)); } } if(e.y<-0.004&&gk!=0) c=mix(c,vec3(0.80,0.84,0.90),d_wx.x*0.9); if(d_wx.w>0.0) c=mix(c,vec3(0.66,0.70,0.75)*d_wt.rgb,min(d_wx.w*1.4,1.0)*exp(-max(d.y,0.0)*3.0)*0.95); c=c*skc+hzc*exp(-abs(d.y)*5.0); if(d_au>0.0&&nt>0.0&&d.y>0.0) c+=aurora(d,FRAGCOORD.xy)*d_au*nt*0.8; c=pow(clamp(c/(1.0+c*0.45)*1.15,0.0,1.0),vec3(0.4545));
	ALBEDO=(!ins&&t1<max(t0,0.0))?bgc:c;
}
