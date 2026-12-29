shader_type spatial; render_mode unshaded, cull_disabled, world_vertex_coords, ambient_light_disabled;
#include "wx.gdshaderinc"
#include "beam.gdshaderinc"
global uniform vec3 d_sun; global uniform vec3 d_amb; global uniform vec3 d_out;
// grass blades that stay round the camera: each tuft keeps its own spot on the lawn and is moved on when it falls behind
uniform sampler2D lm : filter_linear, repeat_disable; uniform sampler2D gm : filter_linear, repeat_disable; uniform vec4 gr; uniform float ex=0.62; uniform float nt=0.0; uniform vec4 lp[24]; uniform int ln=0;
vec3 lamps(vec3 p, vec3 m){ vec3 e=vec3(0.0); for(int i=0;i<ln;i++){ vec3 d=lp[i].xyz-p; float r=dot(d,d); if(r<330.0) e+=vec3(1.0,0.66,0.34)*lp[i].w*max(dot(m,d)*inversesqrt(r),0.0)/(1.0+r*0.16)*(1.0-smoothstep(150.0,330.0,r)); } return e; }
 uniform int hn=0; uniform vec4 ha[12]; uniform vec4 hb[12]; uniform sampler2D hm : filter_linear, repeat_disable;
float hole(vec2 p){ for(int i=0;i<hn;i++){ vec2 d=p-ha[i].xy; if(dot(d,d)>dot(hb[i].xy,hb[i].xy)*0.27) continue; vec2 q=vec2(d.x*ha[i].z-d.y*ha[i].w,d.x*ha[i].w+d.y*ha[i].z)/hb[i].xy+0.5; if(q.x<0.0||q.y<0.0||q.x>1.0||q.y>1.0) continue; if(textureLod(hm,(hb[i].zw+q)/3.0,0.0).r>0.5) return 1.0; } return 0.0; }
const float W=13.0; uniform sampler2D hg : filter_nearest, repeat_disable;
float hr(ivec2 p){ vec2 q=texelFetch(hg,p,0).rg*255.0; float v=q.x+floor(q.y+0.5)*256.0; return (v>32767.0?v-65536.0:v)*0.01; }   // the height of the land, in centimeters, one spot every meter
float ht(vec2 p){ p+=vec2(52.0,330.0); ivec2 i=ivec2(floor(p)); vec2 f=fract(p); return mix(mix(hr(i),hr(i+ivec2(1,0)),f.x),mix(hr(i+ivec2(0,1)),hr(i+ivec2(1,1)),f.x),f.y); }
varying vec3 c; varying float up;
void vertex(){
	vec3 o=MODEL_MATRIX[3].xyz; vec3 k=CAMERA_POSITION_WORLD; vec2 q=mod(o.xz-k.xz+W*0.5,W)-W*0.5; float d=length(q); q+=k.xz; vec2 u=(q-gr.xy)/(gr.zw-gr.xy);
	float s=(1.0-d_wx.x)*(1.0-smoothstep(W*0.30,W*0.5,d))*step(0.6,texture(gm,u).r); if(hn>0&&s>0.0) s*=1.0-hole(q); vec3 v=VERTEX-o; up=UV.y; float w=fract(o.x*7.3+o.z*3.1);
	vec3 al=mix(vec3(0.060,0.105,0.020),vec3(0.165,0.215,0.050),w);
	VERTEX=v*s+vec3(q.x,(s>0.0?ht(q):0.0)-0.004,q.y); vec3 l=texture(lm,u).rgb; l*=l; c=(vec3(1.0,0.90,0.76)*d_sun*2.25*l.r+vec3(0.62,0.78,1.0)*d_amb*0.95*l.g+vec3(0.40,0.40,0.31)*d_amb*0.85*l.b); if(nt>0.0) c=mix(c,(vec3(0.30,0.42,0.80)*0.15+vec3(0.0,0.048,0.024)*d_au)*l.g+vec3(0.55,0.68,1.0)*0.20*l.r+lamps(VERTEX,vec3(0.0,1.0,0.0))*1.9+beams(VERTEX,vec3(0.0,1.0,0.0))*0.8,nt); c*=al;
}
void fragment(){ vec3 a=c*(0.45+0.95*up)*ex; ALBEDO=pow(clamp(a*d_out/(1.0+a*d_out*0.45)*1.15,0.0,1.0),vec3(0.4545)); }
