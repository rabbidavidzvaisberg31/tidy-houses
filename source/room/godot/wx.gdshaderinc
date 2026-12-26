// weather, the same for everything outdoors
global uniform vec4 d_wx;   // snow lying, wet, ice, mist
global uniform float d_cl;   // how much of the sky the clouds cover
float wh(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float wn_(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(wh(i),wh(i+vec2(1,0)),f.x),mix(wh(i+vec2(0,1)),wh(i+vec2(1,1)),f.x),f.y); }
vec3 wsky(vec3 c, vec3 d){   // clouds in front of the painted sky
	if(d_cl<=0.0) return c; float y=max(d.y,0.0); vec2 q=d.xz/(y+0.22)*1.4; float f=wn_(q)*0.50+wn_(q*2.3+4.0)*0.30+wn_(q*5.1+9.0)*0.20; f=mix(0.5,f,smoothstep(0.0,0.12,y));
	vec3 g=mix(vec3(0.40,0.44,0.51),vec3(0.80,0.84,0.90),smoothstep(0.20,0.85,f))*mix(1.12,0.86,smoothstep(0.0,0.7,y)); g=mix(g,vec3(1.10,1.13,1.18),(1.0-d_cl)*0.75); float tr=mix(smoothstep(0.10,0.42,dot(c,vec3(0.3,0.6,0.1))),1.0,smoothstep(0.22,0.42,y)); vec3 c2=c*mix(vec3(1.0),vec3(0.62,0.70,0.82),d_cl); return mix(mix(c,c2,1.0-tr),mix(c2,g,tr),smoothstep(1.02-d_cl*1.10,1.30-d_cl*1.36,1.0-f)*mix(1.0,mix(0.72,1.0,tr),step(d.y,0.42))); }
float wsnow(vec3 p, float up, float open){   // how much of a spot is white
	if(d_wx.x<=0.0) return 0.0; float n=wn_(p.xz*0.9)*0.45+wn_(p.xz*3.7+p.y)*0.35+wn_(p.xz*17.0)*0.20; return smoothstep(0.0,mix(0.50,0.22,d_wx.x),d_wx.x*1.35-n)*smoothstep(0.30,0.62,up)*smoothstep(0.22,0.50,open); }
vec3 wwhite(vec3 p){ return vec3(0.80,0.84,0.90)*(0.90+0.10*wn_(p.xz*1.3)); }
vec3 wmist(vec3 c, float ds, vec3 sk, float nt){ float k=1.0-exp(-ds*d_wx.w*0.030); return mix(c,mix(vec3(0.66,0.70,0.75)*sk,vec3(0.030,0.036,0.055),nt),k); }
