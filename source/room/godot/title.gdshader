shader_type spatial; render_mode unshaded, cull_back, ambient_light_disabled, depth_draw_never;
#include "common.gdshaderinc"
// the lettering on the back of a book: only the letters are drawn, a hair in front of the cloth
uniform sampler2D td : filter_linear_mipmap_anisotropic, repeat_disable; uniform float k=0.0;
varying vec3 wp; varying vec3 wn; varying vec4 vc;
void vertex(){ wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=mat3(MODEL_MATRIX)*NORMAL; vc=COLOR; rm=froom(MODEL_MATRIX[3].xyz); vec3 q=CAMERA_POSITION_WORLD-wp; float d=length(q);
	POSITION=d>17.0?vec4(2.0,2.0,2.0,1.0):PROJECTION_MATRIX*(VIEW_MATRIX*vec4(wp+q/d*(0.0012+0.0007*d),1.0)); }
void fragment(){
	vec2 uv=UV.y<0.703125?vec2(UV.x,mod(UV.y+k*0.046875,0.703125)):vec2(mod(UV.x+k*0.0625,1.0),UV.y);   // 15 rows of long titles, below them 16 labels to a row
	float a=texture(td,uv).r; if(a<0.02) discard;
	vec3 n=normalize(wn),v=normalize(CAMERA_POSITION_WORLD-wp); vec3 c=lit(vc.rgb,0.0,0.42,vc.a,n,n,wp,v,amb(wp+n*0.12,n),0.0,FRAGCOORD.xy,1.0,1.0);
	ALBEDO=tone(c); ALPHA=a*(1.0-smoothstep(12.0,17.0,length(CAMERA_POSITION_WORLD-wp)));
}
