shader_type spatial; render_mode unshaded, cull_back, ambient_light_disabled;
#include "common.gdshaderinc"
uniform sampler2D td : filter_linear_mipmap_anisotropic, repeat_enable; uniform sampler2D tn : filter_linear_mipmap_anisotropic, repeat_enable; uniform sampler2D lm : filter_linear, repeat_disable;
uniform vec3 o; uniform vec3 ua; uniform vec3 va; uniform vec2 sz; uniform vec3 col=vec3(1.0); uniform float rep=2.0; uniform float nk=1.0; uniform float rk=1.0; uniform bool wood=false; uniform float kspec=0.35; uniform float fuzz=0.0; uniform sampler2D pm : filter_linear, repeat_disable; uniform bool pon=false; uniform bool crv=false; uniform bool vlt=false; uniform vec3 crn=vec3(0.0,1.0,1.0);
varying vec3 wp; varying vec3 wn;
void vertex(){ wp=VERTEX; wn=NORMAL; rm=rfix; }
void fragment(){
	vec2 m=crv?UV:vec2(dot(wp-o,ua),dot(wp-o,va)); vec2 uv=m/rep; if(vlt){ vec3 q1=vec3(-wn.z,0.0,wn.x); float ql=length(q1); if(ql>0.03){ q1/=ql; if(abs(q1.x)>abs(q1.z)?q1.x<0.0:q1.z<0.0) q1=-q1; uv=vec2(dot(wp,q1),dot(wp,cross(wn,q1)))/rep; } } if(crv){ float n=max(1.0,round(crn.z/rep)); uv.x=(crn.x+crn.y*m.x)/crn.z*n; } vec3 a=lin(texture(td,uv).rgb)*col; vec4 q=texture(tn,uv); vec3 ng=normalize(wn); vec3 n=bump(ng,wp,uv,(q.xy*2.0-1.0)*nk); float r=clamp(q.z*rk,0.07,1.0);
	if(pon){ vec4 pt=texture(pm,m/sz); float pa=clamp(pt.a,0.0,1.0); if(pa>0.004){ vec3 pc=clamp(pt.rgb/pa,0.0,1.0); a=mix(a,lin(pc)*mix(0.94,1.03,q.z),pa); r=mix(r,0.55,pa*0.6); } }
	if(((wom[rm>>5]>>(rm&31))&1)==1) { r=max(r,0.62); a*=1.0-0.30*clamp(ng.y,0.0,1.0)*smoothstep(0.35,0.85,dot(a,vec3(0.3,0.59,0.11))); }   // pale stone in the open keeps its pattern, and a tiled court does not mirror the sky like a pane of glass
	float mm=0.0; if(wout(wp)) weather(wp,ng,false,a,r,mm);
	vec3 v=normalize(CAMERA_POSITION_WORLD-wp); vec3 irr=texture(lm,m/sz).rgb*dayc+rla[rm]; irr*=mix(1.0,clamp(0.5+0.5*dot(n,ng)*1.0,0.0,1.0),0.6)*(1.0+dot(n-ng,vec3(0.0,0.0,-0.25)));
	float ks=1.0; if(wood&&min(min(m.x,m.y),min(sz.x-m.x,sz.y-m.y))<0.03||!wood&&(m.y<0.07||m.x<0.07||m.x>sz.x-0.07)) ks=0.0; ALBEDO=tone(lit(a,0.0,r,1.0,n,ng,wp,v,irr,fuzz,FRAGCOORD.xy,kspec,ks));
}
