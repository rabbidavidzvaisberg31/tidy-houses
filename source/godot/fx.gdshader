shader_type spatial;
render_mode unshaded, cull_disabled, shadows_disabled, depth_draw_never, blend_mix, depth_test_disabled;
uniform int kind = 0; // 0 star sparkle, 1 soft slot dot, 2 contact shadow, 3 ring, 4 sun shaft
void fragment(){
	vec2 p=UV*2.0-1.0; float r=length(p); ALBEDO=COLOR.rgb; float a=0.0;
	if(kind==0){ float s=max(0.0,1.0-abs(p.x)*abs(p.y)*22.0-r); a=clamp(s*1.6+smoothstep(0.35,0.0,r),0.0,1.0); }
	else if(kind==1){ a=smoothstep(1.0,0.72,r)*(0.35+0.65*smoothstep(0.55,0.9,r)); }
	else if(kind==2){ a=pow(max(0.0,1.0-r),1.3); }
	else if(kind==3){ a=smoothstep(1.0,0.93,r)*smoothstep(0.72,0.8,r); }
	else { a=smoothstep(0.0,0.35,UV.x)*smoothstep(1.0,0.65,UV.x)*smoothstep(1.0,0.2,UV.y); }
	ALPHA=a*COLOR.a;
}
