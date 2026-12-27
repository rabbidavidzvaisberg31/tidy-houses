shader_type spatial; render_mode unshaded, blend_mix, depth_draw_never, cull_back, shadows_disabled;
void fragment(){ float f=1.0-abs(dot(normalize(NORMAL),normalize(VIEW))); ALBEDO=vec3(0.80,0.84,0.88); ALPHA=0.07+0.38*f*f; }
