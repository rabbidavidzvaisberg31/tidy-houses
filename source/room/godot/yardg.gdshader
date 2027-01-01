shader_type spatial; render_mode unshaded, cull_back, blend_mix, depth_draw_never, ambient_light_disabled;
#include "wx.gdshaderinc"
#include "beam.gdshaderinc"
global uniform vec3 d_sun; global uniform vec3 d_amb; global uniform vec3 d_sky; global uniform vec3 d_out;
// anything standing outdoors: cars, garden pieces. Same daylight as the street
uniform sampler2D td : filter_linear_mipmap_anisotropic, repeat_enable; uniform sampler2D tn : filter_linear_mipmap_anisotropic, repeat_enable; uniform sampler2D lm : filter_linear, repeat_disable; uniform sampler2D t : filter_linear, repeat_enable; uniform float u0; uniform vec4 gr; uniform vec3 sun; 
uniform bool tex=false; uniform bool own=false; uniform bool leaf=false; uniform bool pic=false; uniform vec3 col=vec3(1.0); uniform float rough=0.5; uniform float metal=0.0; uniform float rep=1.0; uniform float fab=0.0; uniform float glow=0.0; uniform bool rec=false; 
uniform bool wat=false; uniform float nt=0.0; uniform vec4 lp[24]; uniform int ln=0; uniform float hi=0.0; uniform float cov=0.0; uniform float veh=0.0;
varying vec3 wp; varying vec3 wn; varying vec4 vc;
vec3 lamps(vec3 p, vec3 m){ vec3 e=vec3(0.0); for(int i=0;i<ln;i++){ vec3 d=lp[i].xyz-p; float r=dot(d,d); if(r<330.0) e+=vec3(1.0,0.66,0.34)*lp[i].w*(max(dot(m,d)*inversesqrt(r),0.0)+0.55*smoothstep(-0.25,0.05,dot(m,d)*inversesqrt(r))/(1.0+r*0.9))/(1.0+r*0.16)*(1.0-smoothstep(150.0,330.0,r)); } return e; }
vec3 lampr(vec3 p, vec3 r, float sh){ vec3 e=vec3(0.0); for(int i=0;i<ln;i++){ vec3 d=lp[i].xyz-p; float q=dot(d,d); if(q<700.0) e+=vec3(1.0,0.72,0.42)*lp[i].w*pow(max(dot(r,d)*inversesqrt(q),0.0),sh)*3.0/(1.0+q*0.03); } return e; }
vec3 lin(vec3 c){ return pow(c,vec3(2.2)); }
vec3 skyc(vec3 d,float lod){ return wsky(lin(textureLod(t,vec2(u0+atan(d.x,-d.z)/6.2831853,acos(clamp(d.y,-1.0,1.0))/3.14159265),lod).rgb)*1.9,d)*d_sky; }
vec3 tone(vec3 c){ return pow(clamp(c*d_out/(1.0+c*d_out*0.45)*1.15,0.0,1.0),vec3(0.4545)); }
uniform float roll=0.0;   // how far a garage door has gone up its track, in meters
void vertex(){ if(roll>0.0&&VERTEX.y<2.26){ float s=VERTEX.y+roll-2.1,z=VERTEX.z,a=clamp(s/0.2,0.0,1.5708); vec2 d=vec2(cos(a),sin(a)); vec2 p=s<0.0?vec2(s+2.1,0.0):vec2(2.1+0.2*d.y,0.2*(1.0-d.x)+max(s-0.31416,0.0)); vec3 n=NORMAL; VERTEX.yz=p+vec2(-d.y,d.x)*z; NORMAL=vec3(n.x,n.y*d.x-n.z*d.y,n.y*d.y+n.z*d.x); }
	 wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=mat3(MODEL_MATRIX)*NORMAL; vc=COLOR; }
void fragment(){
	vec3 ng=normalize(wn); if(!FRONT_FACING) ng=-ng; vec3 n=ng; vec2 uv=pic||own?UV:UV/rep; vec3 a=col*vc.rgb; float r=rough,m=metal,ao=vc.a;
	if(tex){ vec4 d=texture(td,uv); vec3 q0=lin(d.rgb); if(rec){ float g0=max(dot(lin(textureLod(td,vec2(0.5),12.0).rgb),vec3(0.3,0.59,0.11)),0.004); a=min(a*pow(clamp(dot(q0,vec3(0.3,0.59,0.11))/g0,0.12,1.6),0.8),vec3(0.96)); } else a*=q0; if(leaf&&d.a<0.45) discard;
		if(!pic){ vec4 q=texture(tn,uv); r=clamp(q.z*(own?1.0:rough),0.05,1.0); vec3 dx=dFdx(wp),dy=dFdy(wp); vec2 du=dFdx(uv),dv=dFdy(uv); vec3 T=dx*dv.y-dy*du.y; float tl=length(T); if(tl>1e-9){ T=normalize(T-dot(T,ng)*ng)*sign(du.x*dv.y-du.y*dv.x); vec3 B=cross(ng,T); vec2 k=(q.xy*2.0-1.0)*0.8; n=normalize(ng+T*k.x+B*k.y); } if(own){ ao*=q.w; if(!leaf) m=d.a; } } }
	if(wat&&n.y>0.7&&d_wx.x+d_wx.z<0.5){ vec2 q=wp.xz; float T=TIME*0.9; vec2 k=vec2(cos(q.x*5.1+q.y*2.3+T)+0.6*cos(q.x*11.0-q.y*7.0-T*1.7)+0.5*cos(q.x*3.0+q.y*13.0+T*1.3),cos(q.y*4.7-q.x*2.9+T*1.1)+0.6*cos(q.y*12.0+q.x*6.0-T*1.5)+0.5*cos(q.y*9.0-q.x*10.0+T)); n=normalize(n+vec3(k.x,0.0,k.y)*0.035); }
	if(cov<0.5&&d_wx.x+d_wx.y+d_wx.z>0.0&&glow<=0.0){ float tp=smoothstep(0.35,0.7,ng.y); if(fab>0.5||leaf) a*=1.0-0.30*d_wx.y; else { a*=1.0-0.25*d_wx.y; r=mix(r,min(r,0.18),max(d_wx.y*(0.3+0.7*tp),d_wx.z*tp)); } float s=leaf?d_wx.x*0.9*smoothstep(0.0,0.6,ng.y):wsnow(wp,ng.y,1.0)*(veh>0.5?d_ws.y:1.0); a=mix(a,wwhite(wp),s); r=mix(r,0.9,s); m*=1.0-s; ao=mix(ao,1.0,s*0.5); }
	vec3 v=normalize(CAMERA_POSITION_WORLD-wp); float nv=max(dot(n,v),0.0); float s=clamp(texture(lm,(wp.xz+normalize(sun.xz)*0.6-gr.xy)/(gr.zw-gr.xy)).r*1.25,0.0,1.0);
	float up=n.y*0.5+0.5; float ld=max(dot(n,sun),0.0); if(leaf) ld=max(ld,0.35+0.3*max(dot(-n,sun),0.0));
	vec3 sunc=vec3(1.0,0.90,0.76)*d_sun*2.25*s*s*ld*mix(1.0,ao,0.35); vec3 am=(vec3(0.62,0.78,1.0)*d_amb*0.95*up*up+mix(vec3(0.40,0.39,0.31),vec3(0.74,0.80,0.90),d_wx.x*0.8)*d_amb*0.85*(1.0-up)*(0.45+0.55*s))*ao;
	vec3 e=sunc+am; vec3 mo=((vec3(0.30,0.42,0.80)*0.15+vec3(0.0,0.048,0.024)*d_au)*up+vec3(0.55,0.68,1.0)*0.20*ld*s*s)*ao+lamps(wp+n*0.05,n)*1.7+beams(wp,n); e=mix(e,mo,nt);
	vec3 rf=reflect(-v,n); float fr=pow(1.0-nv,5.0); vec3 f0=mix(vec3(0.04),a,m); vec3 F=f0+(max(vec3(1.0-r),f0)-f0)*fr; if(fab>0.5) F*=0.3;
	vec3 sk=rf.y>-0.02?mix(skyc(vec3(rf.x,max(rf.y,0.0),rf.z),r*7.0),vec3(0.9,1.0,1.15)*d_sky*0.9,r*0.5):vec3(0.10,0.105,0.08)*d_amb*(0.5+s); sk=mix(sk,vec3(0.13,0.14,0.10)*d_amb,smoothstep(0.06,-0.02,rf.y)); vec3 nk=vec3(0.020,0.028,0.058)*(0.6+0.6*max(rf.y,0.0)); sk=mix(sk,nk,nt)*mix(1.0,ao,0.6);
	vec3 hv=normalize(v+sun); float sh=mix(900.0,6.0,sqrt(r)); float hs=pow(max(dot(n,hv),0.0),sh)*(sh+8.0)*0.04*s*s;
	vec3 c=a*(1.0-m)*e*0.62+F*(sk*0.75*(1.0-r*0.75)+vec3(1.0,0.92,0.8)*d_sun*min(hs,6.0)*(1.0-nt)+lampr(wp,rf,mix(160.0,6.0,sqrt(r)))*nt);
	if(m>0.0) c+=a*m*e*0.10; if(glow>0.0) c+=a*glow*mix(0.55,1.5,nt);
	{ ALPHA=clamp(0.10+0.9*fr+0.25*(1.0-nv),0.0,1.0); c=sk*0.7+d_sun*min(hs,3.0)*(1.0-nt); if(wat&&d_wx.x+d_wx.z>0.3&&cov<0.5){ float fz=smoothstep(0.3,0.7,d_wx.x+d_wx.z); ALPHA=mix(ALPHA,0.94,fz); c=mix(c,mix(vec3(0.42,0.52,0.60),vec3(0.80,0.84,0.90),0.35*wn_(wp.xz*2.0)+0.6*wsnow(wp,1.0,1.0))*e*0.55+sk*fr,fz); } else if(wat){ ALPHA=clamp(0.20+0.9*fr+0.45*(1.0-nv)+min(hs,3.0)*0.3,0.0,1.0); c+=vec3(0.02,0.10,0.12)*(1.0-nt); } }
	c*=1.0+hi*0.35; if(d_wx.w>0.0) c=wmist(c,length(wp-CAMERA_POSITION_WORLD),d_sky,nt); ALBEDO=tone(c);
}
