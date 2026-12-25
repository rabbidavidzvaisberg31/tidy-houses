shader_type spatial; render_mode unshaded, cull_disabled, ambient_light_disabled, blend_mix, depth_draw_never;
global uniform vec3 d_sun; global uniform vec3 d_amb; global uniform vec3 d_sky; global uniform vec3 d_hz; global uniform vec3 d_out;
uniform sampler2D t : filter_linear, repeat_enable; uniform float u0; uniform float nt=0.0; varying vec3 wp; varying vec3 wn;
void vertex(){ wp=VERTEX; wn=NORMAL; }
void fragment(){ vec3 v=normalize(CAMERA_POSITION_WORLD-wp); vec3 n=normalize(wn); if(dot(n,v)<0.0) n=-n; vec3 r=reflect(-v,n); r=normalize(r+vec3(0.0,0.06,0.0)); vec3 s=pow(textureLod(t,vec2(u0+atan(r.x,-r.z)/6.2831853,acos(clamp(r.y,-1.0,1.0))/3.14159265),1.0).rgb,vec3(2.2))*1.5*d_sky; s*=mix(vec3(1.0),vec3(0.03,0.04,0.08),nt); float f=0.07+0.8*pow(1.0-max(dot(n,v),0.0),4.0); ALBEDO=pow(clamp(s*d_out/(1.0+s*d_out*0.45)*1.15,0.0,1.0),vec3(0.4545)); ALPHA=f; }
