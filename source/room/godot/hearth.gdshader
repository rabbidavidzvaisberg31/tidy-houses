shader_type spatial; render_mode unshaded, ambient_light_disabled, shadows_disabled;
// what glows inside a stove or a brazier: flames behind an upright pane, embers on a flat bed of coals
varying vec3 lp; varying vec3 ln; varying float sd;
float h1(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float ns(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h1(i),h1(i+vec2(1.0,0.0)),f.x),mix(h1(i+vec2(0.0,1.0)),h1(i+vec2(1.0,1.0)),f.x),f.y); }
void vertex(){ lp=VERTEX; ln=NORMAL; vec3 o=(MODEL_MATRIX*vec4(0.0,0.0,0.0,1.0)).xyz; sd=fract(o.x*3.17+o.z*7.31)*40.0; }
uniform float y0=0.0; uniform float y1=0.3;
void fragment(){
	float t=TIME+sd,up=smoothstep(0.5,0.8,abs(ln.y)); float x=abs(ln.x)>abs(ln.z)?lp.z:lp.x,y=clamp((lp.y-y0)/max(y1-y0,0.02),0.0,1.0);
	float n=ns(vec2(x*22.0+sd,lp.y*13.0-t*2.0))*0.62+ns(vec2(x*34.0,lp.y*24.0-t*3.6))*0.38; float v=clamp(0.86-y*0.85+(n-0.5)*1.25,0.0,1.0);
	vec3 a=mix(vec3(0.16,0.03,0.01),vec3(0.93,0.30,0.05),smoothstep(0.15,0.50,v)); a=mix(a,vec3(1.0,0.70,0.24),smoothstep(0.50,0.80,v)); a=mix(a,vec3(1.0,0.92,0.66),smoothstep(0.85,1.0,v));
	float e=ns(lp.xz*38.0)*0.6+ns(lp.xz*85.0+3.0)*0.4,p=0.5+0.5*sin(t*1.3+ns(lp.xz*22.0+7.0)*12.0); vec3 b=mix(vec3(0.12,0.03,0.015),vec3(1.0,0.34,0.06),smoothstep(0.30,0.72,e+0.16*(p-0.5)))+vec3(0.35,0.22,0.05)*smoothstep(0.66,0.9,e)*p;
	ALBEDO=mix(a,b,up);
}
