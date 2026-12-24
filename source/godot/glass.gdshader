shader_type spatial;
render_mode unshaded, blend_mix, cull_back, shadows_disabled, depth_draw_never;
varying vec3 wn; varying vec3 wp;
void vertex(){ wn=normalize(mat3(MODEL_MATRIX)*NORMAL); wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; }
void fragment(){ vec3 v=normalize(CAMERA_POSITION_WORLD-wp); vec3 r=reflect(-v,normalize(wn)); float f=pow(1.0-abs(dot(normalize(wn),v)),3.0);
	float b=smoothstep(0.30,0.22,abs(r.x+0.45))*smoothstep(0.3,0.2,abs(r.y-0.5)); ALBEDO=vec3(1.0); ALPHA=clamp(0.08+f*0.6+b*0.6,0.0,0.9); }
