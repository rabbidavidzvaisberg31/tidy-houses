shader_type spatial; render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, ambient_light_disabled;
// the middle of the ceiling, shown while something that hangs from it is picked
uniform float hit=0.0;
void fragment(){ vec2 p=(UV-0.5)*0.72; float r=length(p); float w=max(fwidth(r)*1.3,0.002); float a=smoothstep(w,0.0,abs(r-0.17)-0.007); a=max(a,smoothstep(w,0.0,r-0.028)); vec2 q=abs(p); a=max(a,smoothstep(w,0.0,min(q.x,q.y)-0.0045)*step(0.17,r)*(1.0-smoothstep(0.30,0.35,r)));
	float d=smoothstep(w*2.0,0.0,abs(r-0.17)-0.016); ALBEDO=mix(vec3(0.10,0.11,0.13),mix(vec3(1.0),vec3(1.0,0.72,0.16),hit),a); ALPHA=max(a,d*0.5); }
