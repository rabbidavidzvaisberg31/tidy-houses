shader_type spatial;
render_mode ambient_light_disabled, specular_disabled;
uniform vec3 tint = vec3(1.0);
uniform int look = 0;          // 0 film, 1 candy, 2 storybook, 3 jewel
uniform bool item = true;
uniform vec4 wall = vec4(1.0,1.0,1.0,0.0);
uniform vec3 amb_up = vec3(0.8);
uniform vec3 amb_dn = vec3(0.5);
varying vec3 base; varying vec3 irr; varying vec3 wp; varying vec3 wn;
varying flat int pat; varying float ao;
varying vec3 fb; varying vec3 fa;
// The GLES3 renderer blends shadowed sun in display space, so tone mapping happens here and the sun pass adds only the difference.
vec3 enc(vec3 x){ return max(1.055*pow(max(x,vec3(0.0)),vec3(0.41667))-0.055,vec3(0.0)); }
vec3 dec(vec3 c){ return c*(c*(c*0.305306011+0.682171111)+0.012522878); }
vec3 tone(vec3 x){ x*=1.16; float g=dot(x,vec3(0.3,0.59,0.11)); x=max(mix(vec3(g),x,1.13),vec3(0.0)); return enc(mix(x,0.5+0.5*(1.0-exp(-(x-0.5)*2.0)),step(0.5,x))); }
float h21(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float vn(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y); }
void vertex(){
	float k=CUSTOM0.r; vec3 c=pow(vec3(floor(k/65536.0),floor(mod(k,65536.0)/256.0),mod(k,256.0))/255.0,vec3(2.2)); pat=int(UV.y+0.5);
	base=mix(c,c*tint,COLOR.a);
	if(!item && pat==2) base=mix(c,wall.rgb,wall.a);
	wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=normalize(mat3(MODEL_MATRIX)*NORMAL);
	ao=COLOR.r*4.0; irr=COLOR.rgb*4.0;
}
vec3 studio(vec3 r,float rough){
	// painted studio reflections: warm sky, soft floor, two softboxes
	vec3 c=mix(vec3(0.42,0.36,0.36),vec3(0.95,0.97,1.05),smoothstep(-0.4,0.9,r.y));
	float w=0.02+rough*0.5;
	vec2 q=vec2(r.x+0.45,r.y-0.55); float b=smoothstep(0.26+w,0.26-w*0.5,abs(q.x))*smoothstep(0.20+w,0.20-w*0.5,abs(q.y))*step(0.0,r.z);
	b*=1.0-0.75*(1.0-smoothstep(0.0,0.03+w,abs(q.x)))*(1.0-rough);
	vec2 q2=vec2(r.x-0.72,r.y-0.1); float b2=smoothstep(0.07+w,0.07-w*0.5,abs(q2.x))*smoothstep(0.42+w,0.42-w*0.5,abs(q2.y))*step(-0.2,r.z);
	return c*0.55+vec3(5.0,4.7,4.3)*b*(1.0-rough*0.7)+vec3(1.5,1.7,2.0)*b2*(1.0-rough*0.7);
}
void fragment(){
	vec3 a=base; float rough=UV.x; float metal=0.0; float fuzz=0.0; vec3 extra=vec3(0.0);
	vec3 vdir=normalize(CAMERA_POSITION_WORLD-wp); vec3 n=normalize(wn); float nv=clamp(dot(n,vdir),0.0,1.0);
	vec2 u=UV2;
	if(pat==3||pat==12){ // unlit sky, lamps, clouds
		float s=pat==12?mix(0.86,1.05,smoothstep(-0.6,0.7,n.y)):1.0; ALBEDO=vec3(1.0); fa=vec3(0.0); fb=vec3(0.0); EMISSION=enc(min(a*s*(item?1.25:1.06),vec3(1.0)));
	} else {
		if(pat==1){ float g=vn(vec2(u.x*3.0,u.y*70.0))*0.6+vn(vec2(u.x*9.0+4.0,u.y*160.0))*0.4; a*=0.86+0.24*g;
			if(!item&&wp.y<0.01){ float id=floor(u.y/0.24); float x=u.x+h21(vec2(id,3.0))*2.0; float bid=floor(x/1.7); a*=0.86+0.26*h21(vec2(id,bid)); float d=min(abs(fract(u.y/0.24)-0.5)*-1.0+0.5,1.0)*0.24; float e=(0.5-abs(fract(x/1.7)-0.5))*1.7; a*=mix(0.62,1.0,smoothstep(0.0,0.012,min(d,e))); } }
		else if(pat==2){
			if(look==0){ float d=(0.5-abs(fract(u.y/0.30)-0.5))*0.30; a*=mix(0.80,1.0,smoothstep(0.0,0.014,d)); }
			else if(look==1){ float d=(0.5-abs(fract(u.x/0.55)-0.5))*0.55; a*=mix(0.93,1.0,smoothstep(0.0,0.012,d)); }
			else if(look==2){ float k=fract(u.y/0.36); a*=0.80+0.24*sin(k*3.14159); a*=0.95+0.1*vn(vec2(u.x*2.0,u.y*50.0)); }
			else { vec2 q=vec2(u.x+u.y,u.x-u.y)/0.42; vec2 f=abs(fract(q)-0.5); float dm=smoothstep(0.03,0.0,0.5-max(f.x,f.y)); float dot1=smoothstep(0.11,0.07,length(fract(q)-0.5)); a=mix(a,a*1.35+vec3(0.05,0.03,0.0),dm*0.45+dot1*0.5); } }
		else if(pat==4){ float g=vn(u*(item?260.0:150.0)); a*=0.90+0.18*g; fuzz=1.0; }
		else if(pat==5){ metal=1.0; }
		else if(pat==7){ vec2 q=item?vec2(u.x*24.0,u.y*5.0):u/vec2(0.22,0.11); if(item){ a=mix(vec3(0.95),a,0.35+0.33*(step(0.5,fract(q.x*0.5))+step(0.5,fract(q.y*0.5)))); } else { q.x+=0.5*mod(floor(q.y),2.0); vec2 d=(0.5-abs(fract(q)-0.5))*vec2(0.22,0.11); a*=0.94+0.10*h21(floor(q)); a=mix(a*0.80,a,smoothstep(0.0,0.007,min(d.x,d.y))); } }
		else if(pat==9){ if(item||look==2){ float r=sin(u.x*230.0)*sin(u.y*110.0+floor(u.x*36.6)*3.14159); a*=0.90+0.13*r; } else { a=mix(a,a*1.22+0.03,smoothstep(0.46,0.54,abs(fract(u.x/0.26)-0.5)*2.0)); } }
		else if(pat==10){ vec2 q=u*vec2(150.0,55.0); vec2 c=floor(q); float r=h21(c); float tw=pow(max(0.0,sin(r*40.0+TIME*1.6+dot(vdir,vec3(37.0,29.0,17.0))*3.0)),14.0); extra=(vec3(0.5)+a)*tw*step(0.62,r)*smoothstep(0.5,0.12,length(fract(q)-0.5))*1.5; fuzz=0.7; }
		else if(pat==11){ float v=abs(vn(u*2.2+vn(u*5.0)*1.6)-0.5); if(!item&&look==3){ vec2 q=floor(u/0.62); a*=mix(vec3(0.74,0.64,0.95),vec3(1.0),mod(q.x+q.y,2.0)); vec2 d=(0.5-abs(fract(u/0.62)-0.5))*0.62; a*=mix(0.8,1.0,smoothstep(0.0,0.01,min(d.x,d.y))); } a*=mix(0.88,1.0,smoothstep(0.0,0.06,v)); }
		vec3 li;
		if(item){ float hemi=0.5+0.5*n.y; li=mix(amb_dn,amb_up,hemi)*(0.74+0.34*max(n.z,0.0))*mix(0.35,1.0,clamp((ao-0.25)/0.75,0.0,1.0)); li=mix(li,li*(a+0.55),0.35*(1.0-clamp(ao,0.0,1.0))); }
		else li=irr;
		if(look==2){ float l=dot(li,vec3(0.33)); float s=floor(l*7.0)/7.0+smoothstep(0.35,0.65,fract(l*7.0))/7.0; li*=mix(1.0,s/max(l,0.01),0.55); }
		float r2=rough; float f0=0.045; if(look==1){ r2*=0.7; f0=0.07; } if(look==2){ r2=mix(r2,1.0,0.45); }
		float occ=item?clamp(ao,0.0,1.0):clamp(dot(irr,vec3(0.33))*2.0,0.0,1.0);
		vec3 rr=reflect(-vdir,n); vec3 env=studio(rr,r2);
		float fr=f0+(1.0-f0)*pow(1.0-nv,5.0)*(1.0-r2); float gl=(1.0-r2)*(1.0-r2*0.5);
		vec3 spec=env*fr*gl*occ*(look==3?1.25:1.0);
		if(!item&&wp.y<0.01) spec=mix(vec3(0.0),vec3(0.9,0.86,0.84),(1.0-nv)*(1.0-nv)*(1.0-r2)*0.5)*occ;
		vec3 em=a*li;
		if(metal>0.5){ em=a*(li*0.35+env*(0.55+0.45*pow(1.0-nv,3.0))*occ); spec=vec3(0.0); }
		float rim=pow(1.0-nv,2.5); em+=a*li*rim*(fuzz*0.8+0.18);          // velvet and skin-like glow at the edges
		em+=a*a*li*0.12;                                                   // cheap colour bleed
		ALBEDO=vec3(1.0); fa=a*(metal>0.5?0.4:1.0); fb=em+spec+extra; EMISSION=tone(fb);
	}
	ROUGHNESS=1.0;
}
void light(){
	if(pat!=3&&pat!=12){
		float d=dot(NORMAL,LIGHT); float l;
		if(look==2) l=smoothstep(0.02,0.14,d)*0.82*smoothstep(0.25,0.6,ATTENUATION);
		else if(item) l=clamp((d+0.18)/1.18,0.0,1.0)*ATTENUATION; else l=max(d,0.0)*ATTENUATION;
		DIFFUSE_LIGHT+=dec(max(tone(fb+fa*LIGHT_COLOR/PI*l)-tone(fb),vec3(0.0)));
	}
}
