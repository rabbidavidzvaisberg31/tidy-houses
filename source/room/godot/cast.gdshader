shader_type spatial; render_mode unshaded, cull_disabled, blend_mix, depth_draw_never, shadows_disabled, ambient_light_disabled;
global uniform vec3 d_sun; global uniform vec3 d_amb; global uniform vec3 d_sky; global uniform vec3 d_hz; global uniform vec3 d_out;
stencil_mode read, compare_not_equal, write, 1;
// a thing's own shadow, laid flat on the lawn away from the sun; the stencil keeps every spot from being darkened twice
uniform sampler2D td; uniform bool leaf=false; uniform vec3 sun; uniform float nt=0.0; uniform float gy=0.075;
varying float hh;
void vertex(){ vec3 w=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; float t=max(w.y-gy,0.0)/max(sun.y,0.2); hh=t; w.xz-=sun.xz*t; w.y=gy; POSITION=PROJECTION_MATRIX*VIEW_MATRIX*vec4(w,1.0); }
void fragment(){ if(leaf&&texture(td,UV).a<0.45) discard; ALBEDO=vec3(0.004,0.010,0.006); ALPHA=mix(0.52*clamp(d_sun.g*1.2,0.12,1.0),0.30,nt); }
