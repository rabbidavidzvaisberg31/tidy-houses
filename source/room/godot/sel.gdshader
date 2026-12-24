shader_type spatial; render_mode unshaded, blend_mix, depth_test_disabled, cull_disabled, ambient_light_disabled;
uniform vec2 sz=vec2(1.0);
void fragment(){ vec2 p=(UV-0.5)*sz; vec2 q=abs(p)-(sz*0.5-0.09); float d=length(max(q,0.0))+min(max(q.x,q.y),0.0)-0.07; float w=max(fwidth(d)*1.6,0.006); ALBEDO=vec3(1.0); ALPHA=0.95*smoothstep(w,w*0.4,abs(d)); }
