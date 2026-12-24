shader_type spatial;
render_mode unshaded, cull_front, shadows_disabled;
uniform float w = 0.0045;
void vertex(){ int p=int(UV.y+0.5); VERTEX+=NORMAL*((p==3||p==12)?-0.02:w); }
void fragment(){ ALBEDO=vec3(0.36,0.17,0.11); }
