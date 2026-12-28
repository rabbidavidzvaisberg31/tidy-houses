shader_type spatial; render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, skip_vertex_transform, shadows_disabled, ambient_light_disabled;
#include "common.gdshaderinc"
// you, as far as anyone can see: faint tufts of cloud in the shape of a person
uniform sampler2D puff : filter_linear, repeat_disable; uniform float tt=0.0; uniform float open=0.0; uniform vec3 sky_=vec3(0.85); varying vec3 lt; varying float al;
void vertex(){ vec3 c=VERTEX; float ph=UV2.y*6.2831853; float s=UV2.x; vec2 k=UV*2.0-1.0;
	c+=vec3(sin(tt*0.55+ph+c.y*2.0),0.6*sin(tt*0.41+ph*1.7),cos(tt*0.47+ph*1.3+c.y*1.6))*0.014*(0.6+s*3.0);
	vec3 w=(MODEL_MATRIX*vec4(c,1.0)).xyz; rm=froom(w); vec3 a=open>0.5?sky_:(amb(w,vec3(0.0,1.0,0.0))+amb(w,vec3(0.0,0.0,1.0))+amb(w,vec3(1.0,0.0,0.0))+amb(w,vec3(0.0,0.0,-1.0))+amb(w,vec3(-1.0,0.0,0.0)))*0.2; lt=a; al=COLOR.a;
	float r=ph+0.10*sin(tt*0.3+ph); mat2 m=mat2(vec2(cos(r),sin(r)),vec2(-sin(r),cos(r)));
	VERTEX=(VIEW_MATRIX*vec4(w,1.0)).xyz+vec3(m*k*s*(1.0+0.05*sin(tt*0.6+ph)),0.0); UV=vec2((k.x*0.5+0.5+floor(UV2.y*3.999))*0.25,k.y*0.5+0.5); NORMAL=vec3(0.0,0.0,1.0); }
void fragment(){ vec4 t=texture(puff,UV); vec3 c=lt*mix(0.62,0.98,t.r); ALBEDO=open>0.5?c:tone(c); ALPHA=t.a*al; }
