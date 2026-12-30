shader_type spatial; render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, shadows_disabled, ambient_light_disabled;
// the foam a boat leaves behind it
global uniform vec3 d_out; global uniform vec3 d_sky; uniform float nt=0.0; varying vec3 wp; varying vec4 vc;
float h2(vec2 p){ p=fract(p*vec2(0.1031,0.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x); }
float ns(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y); }
void vertex(){ wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; vc=COLOR; }
void fragment(){ float e=abs(UV.x); float n=ns(wp.xz*3.1+7.0)*0.6+ns(wp.xz*8.3)*0.4; float rim=smoothstep(0.45,0.86,e)*smoothstep(1.0,0.90,e); float mid=(1.0-smoothstep(0.0,0.75,e))*exp(-UV.y*0.9); float a=vc.a*(rim*0.75+mid*0.9)*smoothstep(0.30,0.62,n+0.25*mid); ALBEDO=vec3(0.80,0.88,0.90)*mix(1.0,0.10,nt)*min(d_out,vec3(1.0)); ALPHA=clamp(a,0.0,0.9); }
