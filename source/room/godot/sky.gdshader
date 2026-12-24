shader_type spatial; render_mode unshaded, cull_front, ambient_light_disabled;
uniform sampler2D t : filter_linear, repeat_enable; uniform float u0; uniform vec3 rsize; uniform vec3 skc=vec3(1.0); uniform vec3 hzc=vec3(0.0); uniform vec3 bgc=vec3(0.914,0.902,0.882); varying vec3 w;
void vertex(){ w=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; }
void fragment(){
	vec3 o=CAMERA_POSITION_WORLD; vec3 e=normalize(w-o); vec3 s=sign(e)*max(abs(e),vec3(1e-5)); vec3 lo=vec3(-rsize.x*0.5,0.0,-rsize.z*0.5)+0.04; vec3 hi=vec3(rsize.x*0.5,rsize.y,rsize.z*0.5)-0.04;
	vec3 a=(lo-o)/s,b=(hi-o)/s; vec3 n=min(a,b),f=max(a,b); float t0=max(n.x,max(n.y,n.z)),t1=min(f.x,min(f.y,f.z));
	vec3 d=normalize(w); vec3 c=pow(textureLod(t,vec2(u0+atan(d.x,-d.z)/6.2831853,acos(d.y)/3.14159265),0.0).rgb,vec3(2.2))*1.9; c=mix(c,vec3(1.0),0.10); c=c*skc+hzc*exp(-abs(d.y)*5.0); c=pow(clamp(c/(1.0+c*0.45)*1.15,0.0,1.0),vec3(0.4545));
	ALBEDO=(t1<max(t0,0.0))?bgc:c;
}
