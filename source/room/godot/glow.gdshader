shader_type spatial; render_mode unshaded, blend_add, depth_draw_never, cull_disabled, ambient_light_disabled;
global uniform float d_lit;
uniform float nt=0.0; uniform vec3 gc=vec3(1.0,0.70,0.36); varying vec2 q; varying float sm;
void vertex(){ q=UV*2.0-1.0; sm=1.0-min(length(MODEL_MATRIX[0].xyz),1.0); vec3 c=(MODEL_MATRIX*vec4(0.0,0.0,0.0,1.0)).xyz; vec3 v=(VIEW_MATRIX*vec4(c,1.0)).xyz; POSITION=PROJECTION_MATRIX*vec4(v*(1.0-0.35/max(length(v),0.7))+vec3(VERTEX.xy*length(MODEL_MATRIX[0].xyz),0.0),1.0); }
void fragment(){ float r=length(q); float g=pow(max(1.0-r,0.0),3.0)+sm*1.6*smoothstep(0.24,0.06,r); ALBEDO=gc*g*0.55*nt*d_lit; }
