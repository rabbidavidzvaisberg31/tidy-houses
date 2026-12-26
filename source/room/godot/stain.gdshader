shader_type spatial; render_mode unshaded, blend_mul, depth_draw_never, cull_disabled, shadows_disabled;
// colored window glass: it tints whatever is seen through it
void fragment(){ ALBEDO=COLOR.rgb; }
