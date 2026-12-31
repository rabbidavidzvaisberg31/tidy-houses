shader_type spatial; render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, ambient_light_disabled, shadows_disabled;
#include "wx.gdshaderinc"
#include "beam.gdshaderinc"
#include "flow.gdshaderinc"
global uniform vec3 d_sun; global uniform vec3 d_amb; global uniform vec3 d_sky; global uniform vec3 d_out;
// the same water outdoors, in the daylight of the street
uniform float nt=0.0; uniform vec4 lp[24]; uniform int ln=0; uniform vec3 sun=vec3(0.3,0.8,0.3); varying vec3 wp; varying vec3 wn;
vec3 tone(vec3 c){ return pow(clamp(c*d_out/(1.0+c*d_out*0.45)*1.15,0.0,1.0),vec3(0.4545)); }
void vertex(){ fu=UV; fl_=UV2.x; if(mode==3) VERTEX=vec3(mix(UV.x,VERTEX.x,lv),mix(yy.x,yy.y,lv),mix(UV.y,VERTEX.z,lv)); wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=mat3(MODEL_MATRIX)*NORMAL; }
void fragment(){
	vec3 v=normalize(CAMERA_POSITION_WORLD-wp); vec3 n=normalize(wn); if(dot(n,v)<0.0) n=-n; vec3 m; vec3 w=flw(wp,n,v,m); float f=0.04+0.96*pow(1.0-max(dot(m,v),0.0),4.0);
	vec3 e=vec3(0.62,0.78,1.0)*d_amb*0.95+vec3(1.0,0.90,0.76)*d_sun*1.1; vec3 o=vec3(0.30,0.42,0.80)*0.13+beams(wp,n); for(int i=0;i<ln;i++){ vec3 d=lp[i].xyz-wp; float q=dot(d,d); if(q<330.0) o+=vec3(1.0,0.66,0.34)*lp[i].w*0.9/(1.0+q*0.16)*(1.0-smoothstep(150.0,330.0,q)); } e=mix(e,o,nt);
	vec3 h=normalize(v+sun); vec3 s=mix(vec3(0.9,1.0,1.15)*d_sky*0.8,vec3(0.02,0.03,0.06),nt)+vec3(1.0,0.92,0.8)*d_sun*pow(max(dot(m,h),0.0),90.0)*3.0*(1.0-nt); vec3 c;
	if(mode==3){ c=mix(e*vec3(0.25,0.40,0.42),s,clamp(f*1.4,0.06,1.0)); ALPHA=clamp(0.30+f*0.7,0.0,0.92); } else { c=e*mix(vec3(0.42,0.50,0.54),vec3(0.80),w.x)+s*w.y*(0.12+f); ALPHA=clamp(w.z,0.0,1.0); }
	if(d_wx.w>0.0) c=wmist(c,length(wp-CAMERA_POSITION_WORLD),d_sky,nt); ALBEDO=tone(c); }
