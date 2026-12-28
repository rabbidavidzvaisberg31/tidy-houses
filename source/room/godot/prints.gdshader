shader_type spatial; render_mode unshaded, blend_mul, depth_draw_never, cull_disabled, ambient_light_disabled, shadows_disabled;
// a footprint, or a length of tire track, pressed into the snow: it only darkens what lies there
global uniform vec4 d_wt; varying float kd; varying float al;
void vertex(){ kd=INSTANCE_CUSTOM.x; al=INSTANCE_CUSTOM.y*(1.0-smoothstep(35.0,60.0,length((MODEL_MATRIX*vec4(VERTEX,1.0)).xyz-CAMERA_POSITION_WORLD))); }
void fragment(){ vec2 u=UV*2.0-1.0; float a;
	if(kd<0.5){ float w=u.y<0.15?0.92-0.25*smoothstep(-0.55,0.15,u.y):0.66; float s=length(vec2(u.x/w,(u.y+0.34)/0.66)),h=length(vec2(u.x/0.66,(u.y-0.52)/0.47)); a=max(1.0-smoothstep(0.80,1.0,s),1.0-smoothstep(0.80,1.0,h)); a*=0.88+0.12*step(0.5,fract(u.y*5.0)); }
	else { a=1.0-smoothstep(0.78,1.0,abs(u.x)); a*=0.72+0.28*step(0.45,fract(UV.y*4.0+abs(u.x)*0.8)); }
	vec3 d=mix(vec3(0.74,0.79,0.87),vec3(0.70,0.66,0.60),d_wt.w); ALBEDO=mix(vec3(1.0),d,a*al); }
