shader_type spatial; render_mode unshaded, cull_disabled, ambient_light_disabled;
// the sun's camera writes depth along its direction; a lamp's camera (perspective) writes distance from the bulb
uniform mat4 sunm; uniform sampler2D td : filter_linear, repeat_enable; uniform bool leaf=false; varying vec3 w;
void vertex(){ w=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; }
void fragment(){ if(leaf&&texture(td,UV).a<0.45) discard; float z=PROJECTION_MATRIX[3][3]<0.5?length(w-CAMERA_POSITION_WORLD)/12.0:(sunm*vec4(w,1.0)).z; vec3 e=fract((0.3+0.7*clamp(z,0.0,0.9998))*vec3(1.0,255.0,65025.0)); e-=e.yzz*vec3(1.0/255.0,1.0/255.0,0.0); ALBEDO=e; }
