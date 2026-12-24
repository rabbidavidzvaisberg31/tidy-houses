shader_type spatial; render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, ambient_light_disabled;
#include "common.gdshaderinc"
uniform vec3 col=vec3(1.0); varying vec3 wp; varying vec3 wn;
void vertex(){ wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=mat3(MODEL_MATRIX)*NORMAL; rm=froom(MODEL_MATRIX[3].xyz); }
void fragment(){ vec3 n=normalize(wn); vec3 v=normalize(CAMERA_POSITION_WORLD-wp); if(dot(n,v)<0.0) n=-n; float f=0.05+0.95*pow(1.0-max(dot(n,v),0.0),4.0); vec3 c=refl(wp,reflect(-v,n),0.08); float a=clamp(0.10+f*0.55,0.0,0.8); ALBEDO=tone(mix(amb(wp,n)*0.5*col,c,clamp(f*1.6,0.12,1.0))); ALPHA=a; }
