shader_type spatial; render_mode unshaded, cull_front, ambient_light_disabled, depth_draw_never;
uniform sampler2D t : filter_linear, repeat_enable; uniform float u0; varying vec3 w;
void vertex(){ w=VERTEX; }
void fragment(){ vec3 d=normalize(w); vec3 c=pow(textureLod(t,vec2(u0+atan(d.x,-d.z)/6.2831853,acos(clamp(d.y,-1.0,1.0))/3.14159265),0.0).rgb,vec3(2.2))*1.9; ALBEDO=pow(clamp(c/(1.0+c*0.45)*1.15,0.0,1.0),vec3(0.4545)); }
