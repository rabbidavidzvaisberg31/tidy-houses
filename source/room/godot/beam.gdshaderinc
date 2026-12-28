// the head lights of what is being driven: two cones, flat on top, that lie on the road ahead
global uniform vec4 d_hl;   // where, and how strong
global uniform vec4 d_hf;   // which way, and half the distance between the two
vec3 beams(vec3 p, vec3 m){
	if(d_hl.w<=0.0) return vec3(0.0); vec3 fw=normalize(d_hf.xyz),sd=normalize(cross(fw,vec3(0.0,1.0,0.0))); vec3 d0=p-d_hl.xyz; float f=dot(d0,fw); if(f<0.05||f>60.0) return vec3(0.0); float x=dot(d0,sd),y=dot(d0,cross(sd,fw)); float e=0.0;
	for(int i=0;i<2;i++){ float q=x+(i==0?d_hf.w:-d_hf.w); float a=q/(f*0.42+0.10),b=y/f; e+=exp(-a*a*1.6)*smoothstep(0.055,-0.03,b)*0.5; }
	float k=0.35+0.65*max(dot(m,normalize(-d0)),0.0); return vec3(1.0,0.95,0.84)*e*k*d_hl.w*smoothstep(0.0,0.8,f)*(1.0-smoothstep(30.0,60.0,f))*9.0/(1.0+f*f*0.014); }
