shader_type spatial; render_mode unshaded, cull_disabled, ambient_light_disabled, blend_mix, depth_draw_never;
#include "wx.gdshaderinc"
global uniform vec3 d_sun; global uniform vec3 d_sky; global uniform vec3 d_hz; global uniform vec3 d_out;
// open water: swell, sky in the surface, foam where it meets the sand
uniform sampler2D t : filter_linear, repeat_enable; uniform float u0; uniform vec3 sun; uniform float nt=0.0; uniform vec4 lp[24]; uniform int ln=0; 
varying vec3 wp;
float h2(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float ns(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y); }
float wv(vec2 p,float T){ return ns(p*0.28+vec2(T*0.32,T*0.05))*1.0+ns(p*mat2(vec2(0.8,0.6),vec2(-0.6,0.8))*0.75+vec2(T*0.5,-T*0.13))*0.42+ns(p*2.1+vec2(T*0.7,T*0.3))*0.16+ns(p*mat2(vec2(0.6,-0.8),vec2(0.8,0.6))*5.3-vec2(-T*1.1,T*0.4))*0.05; }
vec3 skyc(vec3 d){ vec3 e=normalize(vec3(d.x,0.25+0.75*max(d.y,0.0),d.z)); return wsky(mix(pow(textureLod(t,vec2(u0+atan(e.x,-e.z)/6.2831853,acos(clamp(e.y,-1.0,1.0))/3.14159265),2.0).rgb,vec3(2.2))*1.9,vec3(0.62,0.80,1.02),0.55*exp(-max(d.y,0.0)*14.0)),e); }
vec3 rim(vec3 d){ d=normalize(d); vec3 e=normalize(vec3(d.x,0.52,d.z)); return wsky(mix(pow(textureLod(t,vec2(u0+atan(e.x,-e.z)/6.2831853,acos(e.y)/3.14159265),0.0).rgb,vec3(2.2))*1.9,vec3(0.62,0.80,1.02),0.55),d); }   // the sky just above the horizon, exactly as it is painted there
global uniform float d_ze; uniform float zo=0.0;
float coast(float z){ float q=max(0.0,max(-330.0-z,z-d_ze-zo)); return (1.0-exp(-q/30.0))*(8.0*sin(q*0.027)+3.2*sin(q*0.081+0.6)+1.1*sin(q*0.23)); }   // the shoreline beyond the street, as in street.py
vec3 tone(vec3 c){ return pow(clamp(c*d_out/(1.0+c*d_out*0.45)*1.15,0.0,1.0),vec3(0.4545)); }
void vertex(){ wp=VERTEX; }
void fragment(){
	float T=TIME*0.9; vec3 q=wp-CAMERA_POSITION_WORLD; float ds=length(q); vec3 v=-q/ds; vec2 p=wp.xz; float far=smoothstep(8.0,120.0,ds);
	float e=0.06+0.5*far; float a=wv(p,T); vec2 g=vec2(wv(p+vec2(e,0.0),T)-a,wv(p+vec2(0.0,e),T)-a)/e; vec3 n=normalize(vec3(-g.x*0.17*(1.0-far*0.72),1.0,-g.y*0.17*(1.0-far*0.72)));
	float depth=0.045*(-40.0-wp.x+coast(wp.z))-0.35; float hz=smoothstep(0.42,0.10,v.y); float fr=0.02+0.98*pow(1.0-max(dot(n,v),0.0),5.0); vec3 r=reflect(-v,n); r.y=abs(r.y);
	vec3 sh=vec3(0.16,0.42,0.42),dp=vec3(0.018,0.105,0.155); vec3 body=mix(sh,dp,1.0-exp(-max(depth,0.0)*1.3)); body*=0.9+0.35*(a-0.8); body=mix(body,vec3(0.10,0.17,0.19),d_cl*0.7);
	vec3 h=normalize(v+sun); float gl=pow(max(dot(n,h),0.0),420.0)*9.0; vec3 c=mix(body,skyc(r),fr)+vec3(1.0,0.93,0.8)*d_sun*gl;
	float run=0.10*sin(T*0.75+ns(vec2(p.y*0.10,2.0))*7.0); float d2=depth+run+(ns(p*vec2(0.9,0.5)+T*0.1)-0.5)*0.05; float lace=ns(p*5.0+vec2(T*0.25,0.0))*0.6+ns(p*13.0)*0.4;
	float foam=smoothstep(0.085,0.0,d2)*smoothstep(0.30,0.55,lace+0.22*smoothstep(0.05,0.0,d2)); float br=fract(depth*0.75+T*0.055+ns(vec2(p.y*0.05,5.0))*0.8); foam=max(foam,smoothstep(0.90,0.985,br)*smoothstep(1.0,0.988,br)*smoothstep(0.42,0.62,lace)*smoothstep(1.6,0.3,depth)*smoothstep(0.02,0.15,depth)*0.85);
	c=mix(c,vec3(0.95,0.98,1.0)*1.35,foam); float al=clamp(0.30+0.70*(1.0-exp(-max(d2,0.0)*3.0))+fr,0.0,1.0)*smoothstep(-0.012,0.012,d2); al=max(al*step(0.0,d2+0.012),foam*step(0.0,d2+0.012));
	vec3 md=normalize(vec3(0.42,0.46,-0.78)); vec3 k=mix(vec3(0.004,0.010,0.016),vec3(0.022,0.030,0.062)+vec3(0.0,0.022,0.012)*d_au,fr)+vec3(0.8,0.85,1.0)*pow(max(dot(n,normalize(v+md)),0.0),260.0)*0.9+foam*vec3(0.07,0.085,0.12); for(int i=0;i<ln;i++){ vec3 dl=lp[i].xyz-wp; float qd=dot(dl,dl); if(qd<900.0) k+=vec3(1.0,0.7,0.4)*lp[i].w*pow(max(dot(r,dl)*inversesqrt(qd),0.0),60.0)*1.2/(1.0+qd*0.02); }
	c=mix(c,mix(mix(vec3(0.27,0.49,0.72),vec3(0.40,0.46,0.52),d_cl),rim(vec3(-v.x,0.0,-v.z)),0.97*exp(-v.y*42.0)),max(smoothstep(110.0,420.0,ds)*hz,smoothstep(260.0,560.0,ds))); c=c*d_sky+d_hz*mix(0.35,0.85,exp(-v.y*42.0))*smoothstep(30.0,240.0,ds)*mix(0.25,1.0,hz); k=mix(k,vec3(0.012,0.019,0.040),smoothstep(120.0,280.0,ds)); c=mix(c,k,nt); if(d_wx.w>0.0) c=wmist(c,ds,d_sky,nt); ALBEDO=tone(c); ALPHA=al;
}
