shader_type spatial; render_mode unshaded, cull_back, ambient_light_disabled;
// kind: 0 flat faces with a light patch, 1 corners, 2 leaves, 3 ground, 4 lit from inside, 5 sign
uniform int kind=1; uniform sampler2D td : filter_linear_mipmap_anisotropic, repeat_enable; uniform sampler2D tn : filter_linear_mipmap, repeat_enable; uniform sampler2D lm : filter_linear, repeat_disable; uniform sampler2D t : filter_linear, repeat_enable; uniform float u0;
uniform vec3 col=vec3(0.8); uniform vec3 col2=vec3(0.8); uniform bool tex=false; uniform float rep=1.0; uniform vec4 gr; uniform vec3 sun; uniform float ex=0.62; uniform int gk=0; uniform float hi=0.0;
varying vec3 wp; varying vec3 wn; varying vec4 vc;
float h2(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float ns(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y); }
vec3 skyc(vec3 d){ return pow(textureLod(t,vec2(u0+atan(d.x,-d.z)/6.2831853,acos(clamp(d.y,-1.0,1.0))/3.14159265),0.0).rgb,vec3(2.2))*1.9; }
vec3 tone(vec3 c){ return pow(clamp(c/(1.0+c*0.45)*1.15,0.0,1.0),vec3(0.4545)); }
void vertex(){ wp=VERTEX; wn=NORMAL; vc=COLOR; }
void fragment(){
	vec3 a=col; vec3 n=normalize(wn); vec3 l; float sp=0.0; vec3 v=normalize(CAMERA_POSITION_WORLD-wp);
	if(kind==0){ l=texture(lm,UV2).rgb; if(tex){ a*=pow(texture(td,UV/rep).rgb,vec3(2.2)); vec3 q=texture(tn,UV/rep).rgb; l.r*=l.r; l.r*=clamp(1.0+(0.5-q.y)*1.6,0.4,1.6); l.r=sqrt(l.r); } }
	else if(kind==3){ vec2 g=wp.xz; l=texture(lm,(g-gr.xy)/(gr.zw-gr.xy)).rgb; float far=clamp(length(CAMERA_POSITION_WORLD-wp)*0.02,0.0,1.0);
		if(gk==0){ vec3 q=pow(texture(td,g/1.7).rgb,vec3(2.2)); float m=dot(q,vec3(0.3,0.6,0.1))/0.085; float w=ns(g*0.22)*0.6+ns(g*0.9)*0.4; a=mix(vec3(0.088,0.118,0.030),vec3(0.150,0.178,0.058),w)*mix(clamp(m,0.3,2.0),1.0,0.15+0.6*far); }
		else { a*=mix(pow(texture(td,g/rep).rgb,vec3(2.2)),vec3(1.0)*0.30,tex?0.0:1.0); a*=0.90+0.2*ns(g*0.7); if(gk==2){ float j=abs(fract((g.x+g.y*0.0)/1.5)-0.5)*1.5; float k=abs(fract(g.y/1.5)-0.5)*1.5; a*=1.0-0.45*(1.0-smoothstep(0.012,0.03,min(j,k)))*(1.0-far*0.7); } } }
	else l=vc.rgb;
	if(kind==2){ vec4 q=texture(td,UV); if(q.g<0.42) discard; a=mix(col,col2,vc.a)*(0.45+1.0*q.r); float th=pow(max(dot(-v,sun),0.0),3.0); l.r=max(l.r,l.b*0.35); a*=1.0+0.9*th*l.r; if(!FRONT_FACING) a*=0.9; }
	if(kind==5) a=pow(texture(td,UV).rgb,vec3(2.2))*1.2;
	l*=l; vec3 e=vec3(1.0,0.90,0.76)*2.25*l.r+vec3(0.62,0.78,1.0)*0.95*l.g+mix(vec3(0.34,0.36,0.26),vec3(0.46,0.42,0.36),0.5)*0.85*l.b;
	if(kind==4) e+=vec3(1.0,0.90,0.76)*1.1;
	vec3 c=a*e*ex; vec3 h=normalize(v+sun); if(kind<2) c+=vec3(1.0,0.92,0.8)*pow(max(dot(n,h),0.0),40.0)*0.10*l.r;
	c*=1.0+hi*0.35;
	float fz=max(smoothstep(46.0,59.0,abs(wp.x)),max(smoothstep(-52.0,-65.0,wp.z),smoothstep(72.0,90.0,wp.z))); vec3 d=normalize(wp-CAMERA_POSITION_WORLD);
	if(kind==3&&fz>0.0){ vec3 s=skyc(normalize(vec3(d.x,min(d.y,-0.02),d.z))); c=mix(c,s,fz); }
	ALBEDO=tone(c);
}
