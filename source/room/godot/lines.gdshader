shader_type spatial; render_mode unshaded, blend_mix, depth_draw_never, depth_test_disabled, cull_disabled, shadows_disabled, fog_disabled;
// charcoal wherever the second camera's picture jumps from one face to another: a firm stroke that wavers a little, and a fainter one beside it
uniform sampler2D dt : source_color, filter_nearest, repeat_disable; uniform float w=1.0; uniform vec3 col=vec3(0.020,0.018,0.017);
void vertex(){ POSITION=vec4(VERTEX.xy*2.0,1.0,1.0); }
float jump(vec3 a,vec3 b){ if(b.r<0.04&&b.g<0.04) return 0.0; vec3 d=abs(a-b); float n=max(d.x,d.y); return max(smoothstep(0.10,0.22,n),n<0.02?smoothstep(0.018,0.05,d.z):0.0); }
float h2(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
float ns(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h2(i),h2(i+vec2(1.0,0.0)),f.x),mix(h2(i+vec2(0.0,1.0)),h2(i+vec2(1.0,1.0)),f.x),f.y); }
float edge(vec2 u,vec2 p){ vec3 c=textureLod(dt,u,0.0).rgb; if(max(c.r,c.g)<=0.04) return 0.0; return max(max(jump(c,textureLod(dt,u+vec2(p.x,0.0),0.0).rgb),jump(c,textureLod(dt,u+vec2(0.0,p.y),0.0).rgb)),0.7*max(jump(c,textureLod(dt,u-vec2(p.x,0.0),0.0).rgb),jump(c,textureLod(dt,u-vec2(0.0,p.y),0.0).rgb))); }
void fragment(){ vec2 px=1.0/VIEWPORT_SIZE,f=SCREEN_UV/px/w; vec2 v=vec2(ns(f/34.0),ns(f/34.0+71.0))-0.5; float g=ns(f*0.9)*0.55+h2(floor(f))*0.45;
	float a=edge(SCREEN_UV+v*px*w*1.8,px*w*1.05),b=edge(SCREEN_UV+(v.yx*4.5+vec2(1.6,-1.2))*px*w,px*w*0.8);
	ALBEDO=col; ALPHA=clamp(max(a*(0.62+0.55*g),b*(0.05+0.42*smoothstep(0.35,0.8,g))),0.0,0.95); }
