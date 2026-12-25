shader_type spatial; render_mode unshaded, cull_front, ambient_light_disabled;
uniform sampler2D t : filter_linear, repeat_enable; uniform float u0; uniform vec3 blo; uniform vec3 bhi; uniform bool ins=false; uniform vec3 skc=vec3(1.0); uniform vec3 hzc=vec3(0.0); uniform vec3 bgc=vec3(0.914,0.902,0.882); varying vec3 w;
float h2(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float ns(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y); }
void vertex(){ w=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; }
void fragment(){
	vec3 o=CAMERA_POSITION_WORLD; vec3 e=normalize(w-o); vec3 s=sign(e)*max(abs(e),vec3(1e-5)); vec3 lo=blo+0.04; vec3 hi=bhi-0.04;
	vec3 a=(lo-o)/s,b=(hi-o)/s; vec3 n=min(a,b),f=max(a,b); float t0=max(n.x,max(n.y,n.z)),t1=min(f.x,min(f.y,f.z));
	vec3 d=normalize(w); vec3 c=pow(textureLod(t,vec2(u0+atan(d.x,-d.z)/6.2831853,acos(d.y)/3.14159265),0.0).rgb,vec3(2.2))*1.9; c=mix(c,vec3(1.0),0.10);
	if(e.y<-0.004){   // dry sand around the house, running out into the sea and the hillside
		vec2 q=o.xz+e.xz*((-0.45-o.y)/e.y); vec2 r=max(abs(q-vec2(0.5,3.0))-vec2(9.6,8.0),vec2(0.0)); float dd=length(r)+(ns(q*0.55)-0.5)*1.8+(ns(q*2.3)-0.5)*0.5;
		float far2=clamp(length(q-o.xz)*0.05,0.0,1.0); float g=ns(q*1.3)*0.5+ns(q*5.0)*0.3+mix(ns(q*34.0),0.5,far2)*0.2;
		vec3 sa=vec3(0.80,0.66,0.48)*(0.72+0.5*g); sa=mix(sa,sa*vec3(0.55,0.56,0.6),smoothstep(1.6,3.2,dd)); c=mix(c,sa,1.0-smoothstep(3.0,3.7,dd)); } c=c*skc+hzc*exp(-abs(d.y)*5.0); c=pow(clamp(c/(1.0+c*0.45)*1.15,0.0,1.0),vec3(0.4545));
	ALBEDO=(!ins&&t1<max(t0,0.0))?bgc:c;
}
