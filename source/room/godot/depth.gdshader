shader_type spatial; render_mode unshaded, cull_disabled, ambient_light_disabled;
uniform mat4 sunm; uniform sampler2D td : filter_linear, repeat_enable; uniform bool leaf=false; varying float z;
void vertex(){ z=(sunm*MODEL_MATRIX*vec4(VERTEX,1.0)).z; }
void fragment(){ if(leaf&&texture(td,UV).a<0.45) discard; vec3 e=fract(clamp(z,0.0,0.9999)*vec3(1.0,255.0,65025.0)); e-=e.yzz*vec3(1.0/255.0,1.0/255.0,0.0); ALBEDO=e; }
