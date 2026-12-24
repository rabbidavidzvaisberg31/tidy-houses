shader_type spatial; render_mode unshaded, cull_back, ambient_light_disabled;
uniform vec3 c=vec3(0.60,0.585,0.56); uniform vec3 dayc=vec3(1.0);
void fragment(){ ALBEDO=c*mix(0.35,1.0,clamp(dayc.r*1.2,0.0,1.0)); }
