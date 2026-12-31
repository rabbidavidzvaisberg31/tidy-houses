// water that moves. mode 0: a stream or a jet, 1: where it lands, 2: a shower, 3: the water standing in a tub
uniform int mode=0; uniform float lv=1.0; uniform vec2 yy=vec2(0.0); varying vec2 fu; varying float fl_;
float wh_(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float wv_(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(wh_(i),wh_(i+vec2(1.0,0.0)),f.x),mix(wh_(i+vec2(0.0,1.0)),wh_(i+vec2(1.0,1.0)),f.x),f.y); }
vec3 flw(vec3 p, vec3 n, vec3 v, out vec3 m){   // how white, how much it shines, how solid; and the way it faces
	float T=TIME; m=n;
	if(mode==1){ float r=length(fu); if(r>1.0) return vec3(0.0); float w=sin(r*17.0-T*11.0)*(1.0-r); float f=smoothstep(0.42,0.0,r+0.22*wv_(fu*5.0+vec2(T*3.0,-T*2.3))); m=normalize(n+vec3(fu.x,0.0,fu.y)/max(r,0.05)*w*0.55); return vec3(f*0.9+max(w,0.0)*0.35,0.6,(f*0.75+(0.10+0.34*abs(w)))*(1.0-smoothstep(0.7,1.0,r))); }
	if(mode==2){ float c=floor(fu.x),x=fract(fu.x)-0.5,s=wh_(vec2(c,3.7)); float y=fract(fu.y*(1.5+s)-T*(4.6+s)+s*9.0); float w=max(fwidth(fu.x)*0.7,0.11); float a=smoothstep(w+0.05,w*0.3,abs(x+(s-0.5)*0.5))*smoothstep(0.0,0.12,y)*smoothstep(0.75,0.25,y); return vec3(0.8,0.3,a*0.62*min(1.0,0.16/w)); }
	if(mode==3){ vec2 q=p.xz*9.0; float a=wv_(q+vec2(T*0.8,T*0.5))+0.5*wv_(q*2.3-vec2(T,T*0.7)),k=0.03+0.12*fl_; m=normalize(vec3((a-0.75)*k,1.0,(wv_(q.yx+vec2(-T*0.7,T))-0.5)*k)); return vec3(0.0,1.0,0.0); }
	float g=atan(n.x,n.z)*1.6; float s=wv_(vec2(g*2.0+3.0,p.y*7.0+T*8.0))*0.65+wv_(vec2(g*5.0,p.y*21.0+T*17.0))*0.35; float e=1.0-abs(dot(n,v)); m=normalize(n+vec3(0.0,(s-0.5)*0.9,0.0)); return vec3(smoothstep(0.48,0.85,s)*0.8+0.10,0.35+0.5*e*e,0.24+0.34*e+0.42*smoothstep(0.45,0.8,s));
}
