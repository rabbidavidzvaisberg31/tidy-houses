shader_type spatial; render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, ambient_light_disabled, shadows_disabled;
#include "common.gdshaderinc"
#include "flow.gdshaderinc"
varying vec3 wp; varying vec3 wn;
void vertex(){ fu=UV; fl_=UV2.x; if(mode==3) VERTEX=vec3(mix(UV.x,VERTEX.x,lv),mix(yy.x,yy.y,lv),mix(UV.y,VERTEX.z,lv)); wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=mat3(MODEL_MATRIX)*NORMAL; rm=froom(MODEL_MATRIX[3].xyz); }
void fragment(){ vec3 v=normalize(CAMERA_POSITION_WORLD-wp); vec3 n=normalize(wn); if(dot(n,v)<0.0) n=-n; vec3 m; vec3 w=flw(wp,n,v,m); float f=0.05+0.95*pow(1.0-max(dot(m,v),0.0),4.0); vec3 l=amb(wp,mode==0||mode==2?normalize(n+vec3(0.0,0.6,0.0)):vec3(0.0,1.0,0.0)); vec3 r=refl(wp,reflect(-v,m),0.10);
	if(mode==3){ ALBEDO=tone(mix(l*vec3(0.40,0.62,0.66),r,clamp(f*1.5,0.08,1.0))); ALPHA=clamp(0.30+f*0.7,0.0,0.92); }
	else { ALBEDO=tone(mix(l*vec3(0.72,0.82,0.86),l*1.15,w.x)+r*w.y*(0.25+f)); ALPHA=clamp(w.z,0.0,1.0); } }
