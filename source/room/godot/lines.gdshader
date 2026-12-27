shader_type spatial; render_mode unshaded, blend_mix, depth_draw_never, depth_test_disabled, cull_disabled, shadows_disabled, fog_disabled;
// pale lines wherever the second camera's picture jumps from one face to another
uniform sampler2D dt : source_color, filter_nearest, repeat_disable; uniform float w=1.0; uniform vec3 col=vec3(0.80,0.91,1.0);
void vertex(){ POSITION=vec4(VERTEX.xy*2.0,1.0,1.0); }
float jump(vec3 a,vec3 b){ if(b.r<0.04&&b.g<0.04) return 0.0; vec3 d=abs(a-b); float n=max(d.x,d.y); return max(smoothstep(0.10,0.22,n),n<0.02?smoothstep(0.018,0.05,d.z):0.0); }
void fragment(){ vec2 p=w/VIEWPORT_SIZE,u=SCREEN_UV; vec3 c=textureLod(dt,u,0.0).rgb; float m=0.0;
	if(max(c.r,c.g)>0.04){ m=max(max(jump(c,textureLod(dt,u+vec2(p.x,0.0),0.0).rgb),jump(c,textureLod(dt,u+vec2(0.0,p.y),0.0).rgb)),0.55*max(jump(c,textureLod(dt,u-vec2(p.x,0.0),0.0).rgb),jump(c,textureLod(dt,u-vec2(0.0,p.y),0.0).rgb))); }
	ALBEDO=col; ALPHA=m*0.8; }
