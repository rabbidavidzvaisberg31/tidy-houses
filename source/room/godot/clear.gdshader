shader_type spatial; render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, ambient_light_disabled;
#include "common.gdshaderinc"
uniform vec3 col=vec3(1.0); varying vec3 wp; varying vec3 wn;
uniform bool twos=false;   // a door to the outside: each face takes the light of its own side
uniform float roll=0.0;   // how far a garage door has gone up its track, in meters
void vertex(){ if(roll>0.0&&VERTEX.y<2.26){ float s=VERTEX.y+roll-2.1,z=VERTEX.z,a=clamp(s/0.2,0.0,1.5708); vec2 d=vec2(cos(a),sin(a)); vec2 p=s<0.0?vec2(s+2.1,0.0):vec2(2.1+0.2*d.y,0.2*(1.0-d.x)+max(s-0.31416,0.0)); vec3 n=NORMAL; VERTEX.yz=p+vec2(-d.y,d.x)*z; NORMAL=vec3(n.x,n.y*d.x-n.z*d.y,n.y*d.y+n.z*d.x); }
	 wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=mat3(MODEL_MATRIX)*NORMAL; rm=froom(MODEL_MATRIX[3].xyz+(twos?wn*0.35:vec3(0.0))); }
void fragment(){ vec3 n=normalize(wn); vec3 v=normalize(CAMERA_POSITION_WORLD-wp); if(dot(n,v)<0.0) n=-n; float f=0.05+0.95*pow(1.0-max(dot(n,v),0.0),4.0); vec3 c=refl(wp,reflect(-v,n),0.08); float a=clamp(0.10+f*0.55,0.0,0.8); ALBEDO=tone(mix(amb(wp,n)*0.5*col,c,clamp(f*1.6,0.12,1.0))); ALPHA=a; }
