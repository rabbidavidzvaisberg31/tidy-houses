shader_type spatial; render_mode unshaded, blend_add, depth_draw_never, cull_disabled, ambient_light_disabled;
global uniform float d_lit;
uniform float nt=0.0; uniform vec3 gc=vec3(1.0,0.70,0.36); varying vec2 q;
void vertex(){ q=UV*2.0-1.0; vec3 c=(MODEL_MATRIX*vec4(0.0,0.0,0.0,1.0)).xyz; vec3 v=(VIEW_MATRIX*vec4(c,1.0)).xyz; POSITION=PROJECTION_MATRIX*vec4(v+vec3(VERTEX.xy,0.35),1.0); }
void fragment(){ float r=length(q); float g=pow(max(1.0-r,0.0),3.0); ALBEDO=gc*g*0.55*nt*d_lit; }
