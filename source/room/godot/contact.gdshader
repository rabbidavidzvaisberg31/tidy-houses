shader_type spatial; render_mode unshaded, blend_mul, depth_draw_never, cull_disabled, ambient_light_disabled;
uniform sampler2D t : filter_linear, repeat_disable ;uniform float k=0.92;
void fragment(){ ALBEDO=vec3(mix(1.0,pow(texture(t,UV).r,0.8),k)); }
