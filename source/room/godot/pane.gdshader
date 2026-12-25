shader_type spatial; render_mode unshaded, cull_back, ambient_light_disabled;
global uniform float d_lit;
global uniform vec3 d_sun; global uniform vec3 d_amb; global uniform vec3 d_sky; global uniform vec3 d_hz; global uniform vec3 d_out;
uniform sampler2D t : filter_linear, repeat_enable; uniform float u0; uniform vec3 dayc=vec3(1.0); uniform float expo=0.43; uniform float nt=0.0; varying vec3 wp; varying vec3 wn; varying float ti;
void vertex(){ wp=VERTEX; wn=NORMAL; ti=COLOR.a; }
void fragment(){   // window glass seen from the street: a dim room behind, the sky in front, a lit lamp at night
	vec3 v=normalize(CAMERA_POSITION_WORLD-wp); vec3 n=normalize(wn); vec3 r=reflect(-v,n); r=normalize(r+vec3(0.0,0.06,0.0)); vec3 s=pow(textureLod(t,vec2(u0+atan(r.x,-r.z)/6.2831853,acos(clamp(r.y,-1.0,1.0))/3.14159265),1.0).rgb,vec3(2.2))*1.5*dayc*d_sky;
	float f=0.18+0.82*pow(1.0-max(dot(n,v),0.0),4.0); float night=1.0-clamp(dayc.r*1.6,0.0,1.0); vec3 c=mix(vec3(0.030,0.032,0.036)+vec3(1.0,0.62,0.28)*night*0.7,s,f); if(nt>0.0){ float on=step(0.42,ti)*d_lit; vec3 k=mix(vec3(0.010,0.012,0.020),vec3(1.0,0.60,0.26)*(0.55+0.25*sin(wp.y*2.0+wp.x)),on)+vec3(0.05,0.07,0.14)*f*0.5; c=mix(c,k,nt); } c=pow(clamp(c*d_out/(1.0+c*d_out*0.45)*1.15,0.0,1.0),vec3(0.4545)); ALBEDO=c;
}
