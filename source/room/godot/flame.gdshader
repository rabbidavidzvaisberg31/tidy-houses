shader_type spatial; render_mode unshaded, blend_premul_alpha, depth_draw_never, cull_disabled, ambient_light_disabled, shadows_disabled;
// a flame that always turns to you: a small one on a wick, or a fire (big) whose tongues rise and break off
uniform float big=0.0; varying vec2 q; varying float asp; varying float sd;
float h1(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float ns(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h1(i),h1(i+vec2(1.0,0.0)),f.x),mix(h1(i+vec2(0.0,1.0)),h1(i+vec2(1.0,1.0)),f.x),f.y); }
void vertex(){
	vec3 o=(MODEL_MATRIX*vec4(0.0,0.0,0.0,1.0)).xyz; float w=length(MODEL_MATRIX[0].xyz),h=length(MODEL_MATRIX[1].xyz); vec3 c=CAMERA_POSITION_WORLD-o; vec2 d=normalize(c.xz+vec2(1e-4)); vec3 up=normalize(vec3(0.0,1.0,0.0)+vec3(-d.x,0.0,-d.y)*clamp(c.y/max(length(c.xz),0.05),0.0,1.6)*0.55);
	q=vec2(VERTEX.x*2.0,VERTEX.y); asp=max(w/h,0.2); sd=fract(o.x*3.17+o.z*7.31)*40.0; vec3 rt=vec3(d.y,0.0,-d.x),ax=normalize(MODEL_MATRIX[0].xyz); rt=normalize(mix(rt,ax*(dot(ax,rt)<0.0?-1.0:1.0),smoothstep(1.5,2.6,asp)));   // a wide, flat fire stays in its frame
	vec3 p=o+rt*VERTEX.x*w+up*VERTEX.y*h; POSITION=PROJECTION_MATRIX*VIEW_MATRIX*vec4(p,1.0);
}
void fragment(){
	float t=TIME+sd; vec3 c; float a;
	if(big<0.5){ float y=q.y; float s=(sin(t*5.3)+sin(t*8.7+1.3)*0.6+sin(t*13.1)*0.3)*0.16*y*y; float tall=0.90+0.10*sin(t*3.7+sin(t*2.1)); y/=tall; float x=q.x-s; float r=0.52*pow(max(sin(3.1416*pow(clamp(y,0.0,1.0),0.62)),0.0),0.85)*mix(1.0,0.72,y)+0.001; float e=abs(x)/r;
		a=y>=1.0?0.0:smoothstep(1.0,0.45,e); c=mix(vec3(1.0,0.50,0.10),vec3(1.0,0.93,0.70),smoothstep(0.95,0.15,e)*smoothstep(0.02,0.30,y)); c=mix(vec3(0.20,0.26,0.62),c,smoothstep(0.0,0.16,y)); a*=mix(0.35,1.0,smoothstep(0.0,0.25,y)); }
	else { float y=q.y; vec2 p=vec2(q.x*asp,y); float n=ns(vec2(p.x*3.4+sd,p.y*2.6-t*2.1))*0.60+ns(vec2(p.x*7.5-sd,p.y*5.0-t*3.6))*0.28+ns(vec2(p.x*15.0,p.y*9.0-t*5.2))*0.12; float bend=(ns(vec2(t*0.9,sd+y*1.5))-0.5)*0.35*y; float ex=min(1.0,(1.0-abs(q.x+bend))*asp*1.15);
		float col=0.75+0.50*ns(vec2(p.x*2.6+sd*2.0,t*0.7)); float v=ex*col*1.12-y*1.05-(1.0-ex)*0.35+(n-0.5)*(0.50+1.15*y); v*=smoothstep(0.0,0.10,ex);
		a=smoothstep(0.03,0.22,v); c=mix(vec3(0.85,0.16,0.02),vec3(1.0,0.45,0.07),smoothstep(0.05,0.28,v)); c=mix(c,vec3(1.0,0.78,0.30),smoothstep(0.26,0.55,v)); c=mix(c,vec3(1.0,0.95,0.74),smoothstep(0.60,0.98,v)); a*=mix(1.0,0.72,y); a*=smoothstep(0.0,0.06,y); }
	ALBEDO=c*a; ALPHA=a*mix(0.45,0.8,big);
}
