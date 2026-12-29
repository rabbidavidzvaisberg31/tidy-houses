// weather, the same for everything outdoors
global uniform vec4 d_wx;   // snow lying, wet, ice, mist
global uniform vec4 d_ws;   // snow left on pavement, snow left on cars, fall colors, leaves fallen
global uniform vec4 d_wt;   // the color of the mist, and whether what lies there is sand
global uniform float d_au;   // northern lights, how strong
global uniform float d_cl;   // how much of the sky the clouds cover
float wh(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float wn_(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(wh(i),wh(i+vec2(1,0)),f.x),mix(wh(i+vec2(0,1)),wh(i+vec2(1,1)),f.x),f.y); }
vec3 wsky(vec3 c, vec3 d){   // clouds in front of the painted sky
	if(d_cl<=0.0) return c; float y=max(d.y,0.0); vec2 q=d.xz/(y+0.22)*1.4; float f=wn_(q)*0.50+wn_(q*2.3+4.0)*0.30+wn_(q*5.1+9.0)*0.20; f=mix(0.5,f,smoothstep(0.0,0.12,y));
	vec3 g=mix(vec3(0.40,0.44,0.51),vec3(0.80,0.84,0.90),smoothstep(0.20,0.85,f))*mix(1.12,0.86,smoothstep(0.0,0.7,y)); g=mix(g,vec3(1.10,1.13,1.18),(1.0-d_cl)*0.75); float tr=mix(smoothstep(0.10,0.42,dot(c,vec3(0.3,0.6,0.1))),1.0,smoothstep(0.22,0.42,y)); vec3 c2=c*mix(vec3(1.0),vec3(0.62,0.70,0.82),d_cl); return mix(mix(c,c2,1.0-tr),mix(c2,g,tr),smoothstep(1.02-d_cl*1.10,1.30-d_cl*1.36,1.0-f)*mix(1.0,mix(0.72,1.0,tr),step(d.y,0.42))); }
float wsnow(vec3 p, float up, float open){   // how much of a spot is white
	if(d_wx.x<=0.0) return 0.0; float n=wn_(p.xz*0.9)*0.45+wn_(p.xz*3.7+p.y)*0.35+wn_(p.xz*17.0)*0.20; return smoothstep(0.0,mix(0.50,0.22,d_wx.x),d_wx.x*1.35-n)*smoothstep(0.30,0.62,up)*smoothstep(0.22,0.50,open); }
vec3 wwhite(vec3 p){ return mix(vec3(0.80,0.84,0.90),vec3(0.52,0.36,0.20),d_wt.w)*(0.90+0.10*wn_(p.xz*1.3)); }
float wfar(float ds){ return ds<50.0?ds:50.0+(ds-50.0)*mix(0.22,0.80,smoothstep(0.35,0.9,d_wx.w)); }   // rain and snow leave the far side of the street in sight, fog does not
vec3 wmist(vec3 c, float ds, vec3 sk, float nt){ float k=min(1.0-exp(-wfar(ds)*d_wx.w*0.018),mix(0.46,0.90,smoothstep(130.0,420.0,ds)));   // a thin veil: what lies behind it stays clear
	vec3 m=mix(mix(vec3(0.66,0.70,0.75)*mix(0.52,0.92,smoothstep(0.15,0.8,d_wx.w)),vec3(0.98,1.03,1.09),d_wx.x*(1.0-d_wt.w))*d_wt.rgb*sk,vec3(0.030,0.036,0.055),nt); vec3 q=mix(sqrt(max(c,vec3(0.0))),sqrt(max(m,vec3(0.0))),k); return q*q; }

float wpave(vec2 p){ return d_ws.x>=1.0?1.0:mix(smoothstep(0.60,0.98,wn_(p*0.6)*0.55+wn_(p*2.7)*0.25+wn_(p*11.0)*0.20)*0.45,1.0,d_ws.x); }   // shoveled: only thin leftovers here and there
vec3 wleaf(vec3 a, vec2 p, float k){   // a tree in the fall: each its own color, some still green
	float h=wn_(p*0.16+31.0),q=wn_(p*0.55+7.0)*0.35+h*0.65; vec3 y=vec3(0.86,0.52,0.05),o=vec3(0.80,0.24,0.025),r=vec3(0.52,0.055,0.022); vec3 t=q<0.5?mix(y,o,smoothstep(0.26,0.48,q)):mix(o,r,smoothstep(0.50,0.68,q)); float g=dot(a,vec3(0.3,0.6,0.1))/0.15; return mix(a,t*clamp(g,0.35,1.5),k*mix(1.0,smoothstep(0.30,0.46,h),0.55*(1.0-smoothstep(0.7,1.0,k)))); }
vec4 wlitter(vec2 p){   // fallen leaves on the grass: color, and whether there is one here
	vec2 c=p/0.17,i=floor(c); float n=wn_(p*0.33+3.0)*0.6+wn_(p*1.1)*0.4; vec4 o=vec4(0.0); float h=wh(i+0.5); if(h>smoothstep(0.18,0.75,n)*0.95) return o; vec2 f=fract(c)-0.5-(vec2(wh(i+3.7),wh(i+9.1))-0.5)*0.4; float a=wh(i+5.3)*6.283; f=vec2(f.x*cos(a)-f.y*sin(a),f.x*sin(a)+f.y*cos(a)); float d=length(f*vec2(1.0,1.7))+0.05*sin(atan(f.y,f.x)*5.0);
	float k=wh(i+1.9); o.rgb=(k<0.4?vec3(0.62,0.36,0.05):k<0.75?vec3(0.50,0.16,0.03):vec3(0.24,0.13,0.05))*(0.7+0.6*wh(i+7.7)); o.a=1.0-smoothstep(0.30,0.36,d); return o; }
