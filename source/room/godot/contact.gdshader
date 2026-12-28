shader_type spatial; render_mode unshaded, blend_mul, depth_draw_never, cull_disabled, ambient_light_disabled;
global uniform vec4 d_wx; varying vec3 wp; uniform sampler2D t : filter_linear, repeat_disable ;uniform float k=0.92; uniform float g=0.8;
uniform float ms_=0.0;   // out of doors, haze lies over it
void vertex(){ wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; }
void fragment(){ float h_=ms_>0.0?exp(-length(CAMERA_POSITION_WORLD-wp)*d_wx.w*0.036):1.0; ALBEDO=vec3(mix(1.0,pow(texture(t,UV).r,g),k*h_)); }
