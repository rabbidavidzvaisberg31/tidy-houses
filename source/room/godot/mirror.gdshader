shader_type spatial; render_mode unshaded, cull_back, ambient_light_disabled;
// a flat mirror: shows the picture taken by a camera standing where your reflected eye would be
uniform sampler2D mt : filter_linear, repeat_disable; uniform vec3 mo; uniform vec3 mu; uniform vec3 mv; varying vec3 w;
void vertex(){ VERTEX+=NORMAL*0.0008; w=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; }
void fragment(){ vec3 d=w-mo; ALBEDO=textureLod(mt,vec2(dot(d,mu),dot(d,mv)),0.0).rgb*vec3(0.965,0.975,0.97); }
