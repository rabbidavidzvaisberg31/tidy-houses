shader_type spatial; render_mode unshaded, cull_back, ambient_light_disabled;
#include "wx.gdshaderinc"
global uniform float d_lit;
global uniform vec3 d_sky; global uniform vec3 d_out;
uniform sampler2D t : filter_linear, repeat_enable; uniform float u0; uniform vec3 dayc=vec3(1.0); uniform float nt=0.0; varying vec3 wp; varying vec3 wn; varying float ti;
uniform sampler2D see : filter_linear_mipmap, repeat_disable; uniform int rn=0; uniform vec3 rlo[56]; uniform vec3 rhi[56]; uniform vec4 at=vec4(0.0);   // the real rooms behind the glass: a strip of six pictures for each (see _peek in main.gd), and where the house stands
uniform int on=0; uniform vec3 olo[24]; uniform vec3 ohi[24];   // the parts of windows that stand open: no glass there, so no reflection
uniform vec3 yb=vec3(0.0);   // only the floors between x and y (z 1), or all but those (z 2)
varying flat int rm; varying vec3 lp;
vec3 turn(vec3 v){ float c=cos(at.w),s=sin(at.w); return vec3(v.x*c-v.z*s,v.y,v.x*s+v.z*c); }
void vertex(){ if(yb.z>0.5){ float y_=VERTEX.y-at.y; bool in_=y_>yb.x&&y_<yb.y; if(in_!=(yb.z<1.5)) VERTEX=vec3(0.0,-900.0,0.0); } wp=VERTEX; wn=NORMAL; ti=COLOR.a; rm=-1; if(rn>0){ lp=turn(VERTEX-at.xyz); vec3 q=lp-turn(NORMAL)*0.45; float b=0.7; for(int i=0;i<rn;i++){ float d=length(max(max(rlo[i]-q,q-rhi[i]),vec3(0.0))); if(d<b-0.001){ b=d; rm=i; } } } }
vec3 inside(vec3 d,float vd){   // where the look through the glass meets the far side of the room, and what the picture has there
	vec3 a=rlo[rm],b=rhi[rm]; d+=vec3(1e-5); vec3 p=clamp(lp,a+0.02,b-0.02); vec3 k=(mix(a,b,step(vec3(0.0),d))-p)/d; float tt=min(k.x,min(k.y,k.z)); vec3 c=vec3((a.x+b.x)*0.5,a.y+min(1.6,(b.y-a.y)*0.55),(a.z+b.z)*0.5); vec3 r=p+d*tt-c; vec3 m=abs(r); vec2 u; float f;
	if(m.x>=m.y&&m.x>=m.z){ float s=sign(r.x); f=s>0.0?0.0:1.0; u=vec2(r.z*s,r.y)/m.x; } else if(m.y>=m.z){ float s=sign(r.y); f=s>0.0?2.0:3.0; u=vec2(r.x,r.z*s)/m.y; } else { float s=sign(r.z); f=s>0.0?4.0:5.0; u=vec2(-r.x*s,r.y)/m.z; }
	u=clamp(vec2(0.5+0.5*u.x,0.5-0.5*u.y),0.012,0.988); return pow(textureLod(see,(vec2(f,float(rm))+u)/vec2(6.0,float(rn)),clamp(log2(vd/22.0),0.0,2.0)).rgb,vec3(2.2)); }

void fragment(){   // window glass seen from the street: a dim room behind, the sky in front, a lit lamp at night
	vec3 v=normalize(CAMERA_POSITION_WORLD-wp); vec3 n=normalize(wn); vec3 r=reflect(-v,n); r=normalize(r+vec3(0.0,0.06,0.0)); vec3 s=pow(textureLod(t,vec2(u0+atan(r.x,-r.z)/6.2831853,acos(clamp(r.y,-1.0,1.0))/3.14159265),1.0).rgb,vec3(2.2))*1.5; s=wsky(s,r); float lo_=1.0-smoothstep(0.10,0.24,r.y); if(lo_>0.0){ float az=atan(r.x,-r.z); float hl=0.045+0.055*wn_(vec2(az*2.6+20.0,3.0))+0.014*wn_(vec2(az*24.0+90.0,7.0)); vec3 wh_=vec3(0.80,0.84,0.90); vec3 g=mix(mix(vec3(0.150,0.200,0.085),wh_,d_wx.x*0.85),mix(vec3(0.105,0.150,0.085),wh_,d_wx.x*0.55),smoothstep(-0.30,-0.01,r.y)); g=mix(g,mix(vec3(0.62,0.76,0.92),vec3(0.62,0.66,0.72),d_cl),smoothstep(hl-0.012,hl+0.012,r.y)); s=mix(s,g,lo_); } s*=dayc*d_sky;   /* soft hills and lawns around here, not the ones of the photograph */
	float f=0.18+0.82*pow(1.0-max(dot(n,v),0.0),4.0); for(int i=0;i<on;i++){ if(all(greaterThan(wp,olo[i]))&&all(lessThan(wp,ohi[i]))) f=0.0; } float night=1.0-clamp(dayc.r*1.6,0.0,1.0); vec3 rp=vec3(0.0); float has=0.0; if(rm>=0){ rp=inside(-turn(v),length(CAMERA_POSITION_WORLD-wp)); has=1.0; } vec3 dk=mix(vec3(0.030,0.032,0.036),rp*0.62*clamp(dayc.g+0.15,0.2,1.0),has); vec3 c=mix(dk+mix(vec3(1.0,0.62,0.28)*0.7,rp*vec3(1.15,0.80,0.50),has)*night,s,f*mix(1.0,0.5,has)); if(nt>0.0){ float q_=ti,lq=0.42; if(rm>=0){ vec3 e_=rhi[rm]-rlo[rm]; q_=fract(sin(float(rm)*12.9898+at.x*0.713+at.z*0.317)*43758.5453); lq-=rm==0?1.0:min(e_.x*e_.z*0.0033,0.40); } float lit=step(lq,q_)*d_lit;   /* a whole room is lit or dark, the big ones mostly lit, and always the first one */
		 vec3 k=mix(vec3(0.010,0.012,0.020)+rp*0.03,mix(vec3(1.0,0.60,0.26)*(0.55+0.25*sin(wp.y*2.0+wp.x)),rp*vec3(1.55,1.08,0.66)+vec3(0.05,0.03,0.012),has),lit)+vec3(0.05,0.07,0.14)*f*0.5; c=mix(c,k,nt); } if(d_wx.w>0.0) c=wmist(c,length(CAMERA_POSITION_WORLD-wp),d_sky,nt); c=pow(clamp(c*d_out/(1.0+c*d_out*0.45)*1.15,0.0,1.0),vec3(0.4545)); ALBEDO=c;
}
