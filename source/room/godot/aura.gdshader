shader_type spatial; render_mode unshaded, blend_mix, depth_test_disabled, cull_disabled, shadows_disabled;
stencil_mode read, write, compare_not_equal, 1;
uniform float px=1.0; varying flat int k;
void vertex(){ k=INSTANCE_ID/8; float a=(float(INSTANCE_ID%8)+0.5*float(k))*0.785398; vec4 p=PROJECTION_MATRIX*(MODELVIEW_MATRIX*vec4(VERTEX,1.0)); p.xy+=vec2(cos(a),sin(a))*(k==0?1.7:k==1?4.0:6.8)*px*2.0/VIEWPORT_SIZE*p.w; POSITION=p; }
void fragment(){ ALBEDO=k==0?vec3(1.0,0.80,0.25):vec3(1.0,0.66,0.10); ALPHA=k==0?1.0:k==1?0.55:0.25; }
