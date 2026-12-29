uniform float cz=1e6; uniform float cy=1e6; uniform float cf=1e6; uniform float er=0.0; uniform float up=1.0; uniform float y0=0.0;
// a house part being built. hf: where the house stands and how it is turned; bx: its middle and half its size; yr: from which height to which this part goes; rm: how it looks unfinished; rp: size of one piece; so, rh: in which order it goes up and by what steps, ra: how far that is; sf, fh, fi: the same for the finished face
uniform int hg=0; uniform vec4 pr_[3]; uniform vec4 hf=vec4(0.0,0.0,1.0,0.0); uniform vec4 bx=vec4(0.0,0.0,5.0,5.0); uniform vec2 yr=vec2(0.0,6.0); uniform int rm=-1; uniform vec2 rp=vec2(0.6,1.3); uniform int so=0; uniform float rh=1.0; uniform vec3 rc=vec3(0.4); uniform float ra=-1.0; uniform int sf=5; uniform float fh=1.0; uniform float fi=9.0; uniform float sq=1.0;
varying float gone_;
vec3 hloc(vec3 p){ vec2 d=p.xz-hf.xy; return vec3(d.x*hf.z-d.y*hf.w,p.y,d.x*hf.w+d.y*hf.z); }
float when(int s,vec2 st,vec3 p,vec3 n,float u){
	float H=max(yr.y-yr.x,0.1); float h=clamp((p.y-yr.x)/H,0.0,0.999);
	if(s==0){ float N=max(ceil(H/st.y),1.0); return (floor((p.y-yr.x)/st.y)+atan(p.x-bx.x,p.z-bx.y)/6.2831853+0.5)/N; }
	if(s==1||s==2){ float W=2.0*(s==1?bx.w:bx.z); float L=s==1?p.z-bx.y+bx.w:p.x-bx.x+bx.z; if(st.x<0.2) return clamp(L/W,0.0,0.999); float M=max(ceil(W/st.x),1.0); return (floor(clamp(L/st.x,0.0,M-0.001))+h)/M; }
	if(s==3){ vec2 c=floor(vec2(u,p.y-yr.x)/st); return (max(c.y,0.0)+h2(c+floor(n.xz*3.0)*7.0+3.0))/max(ceil(H/st.y),1.0); }
	if(s==4) return 0.80*clamp(n.y,0.0,1.0)+0.199*h2(floor(n.xz*21.0)+5.0);
	return h; }
float raw(out vec3 k){   // -1 nothing here yet, 1 unfinished (its color in k), 0 done
	k=rc; if(gone_>0.5) return -1.0; if(fi>1.5) return 0.0;
	vec3 p=hloc(wp); vec3 n=normalize(wn); n=vec3(n.x*hf.z-n.z*hf.w,n.y,n.x*hf.w+n.z*hf.z); vec3 b=abs(n); float hl_=length(n.xz); vec2 w; bool slope=b.y>0.30;
	if(!slope) w=vec2(b.x>b.z?p.z:p.x,p.y-yr.x); else if(hl_<0.06) w=p.xz; else { vec2 g=n.xz/hl_; w=vec2(-g.y*p.x+g.x*p.z,(p.y-yr.x)/max(hl_,0.25)); }
	if(when(sf,vec2(fh),p,n,w.x)<fi) return 0.0;
	if(rm<0) return -1.0; float f=when(so,vec2(rh,so==3?rh:rh),p,n,w.x); if(rm==12){ if(f*0.45>=ra) return -1.0; vec2 e_=rp*0.5-abs((fract(w/rp)-0.5)*rp); if(0.52+f*0.45<ra){ k=vec3(0.42,0.41,0.39)*(0.88+0.24*ns(w*3.0)); return 1.0; } float t_=max(0.024,max(fwidth(w.x),fwidth(w.y))*0.5); return e_.x>t_&&e_.y>t_?-1.0:1.0; } if(f>=ra) return -1.0;
	float px=max(fwidth(w.x),fwidth(w.y)); float v=0.86+0.28*ns(w*vec2(7.0,9.0)); vec2 c=w/rp;
	if(rm==1){ if(fract(c.x)>max(0.17,px*1.2/rp.x)&&fract(c.y)>max(0.075,px/rp.y)) return -1.0; k=rc*v*(0.9+0.2*h2(floor(c))); }
	else if(rm==2){ vec2 q=(fract(c)-0.5)*rp; vec2 e=rp*0.5-abs(q); float br=abs((rp.x*0.5-abs(q.x))-(q.y+rp.y*0.5)*0.0-(rp.y*0.5-q.y)*0.9); if(e.x>0.13&&e.y>0.13&&!(br<0.09&&q.y>0.0&&rp.y*0.5-q.y<rp.x*0.5)) return -1.0; k=rc*v; }
	else if(rm==3){ vec2 e=rp*0.5-abs((fract(c)-0.5)*rp); if(e.x>0.10&&e.y>0.15) return -1.0; k=rc*(e.y<0.15&&e.y>0.05?0.72:1.0); }
	else if(rm==4){ vec2 e=rp*0.5-abs((fract(c)-0.5)*rp); float t_=max(0.022,px*0.45); if(e.x>t_&&e.y>t_) return -1.0; }
	else if(rm==7){ bool r=fract(c.x)<max(0.17,px*1.2/rp.x); bool l_=f+0.10<ra&&fract(c.y)<0.20; if(!r&&!l_) return -1.0; k=rc*v*(r?1.0:0.80); }
	else if(rm==8){ float y=fract(w.y/rp.y); k=rc*(0.42+0.75*sqrt(max(1.0-pow(abs(y-0.45)*1.9,2.0),0.0)))*(0.80+0.4*ns(vec2(w.x*0.8,floor(w.y/rp.y)*3.7)))*(0.9+0.2*ns(vec2(w.x*2.0,w.y*30.0))); }
	else if(rm==10){ k=rc*(0.75+0.5*ns(w*vec2(14.0,17.0)))*(fract(c.y)<0.07?0.72:1.0); if(f+1.0/max(ceil((yr.y-yr.x)/rh),1.0)>ra) k=vec3(0.50,0.34,0.19)*(fract(w.y/0.2)<0.10?0.6:1.0)*(0.85+0.3*h2(floor(vec2(w.x/2.4,w.y/0.2)))); }
	else if(rm==11){ k=rc*(0.80+0.36*h2(floor(n.xz*21.0)+1.7))*(0.92+0.16*ns(vec2(w.x*1.5,w.y*18.0))); }
	else { float r=floor(c.y); vec2 q=vec2(c.x+0.5*mod(r,2.0),c.y); vec2 e=0.5-abs(fract(q)-0.5); e*=rp; float j=min(rp.x,rp.y)*0.055; float m=1.0-smoothstep(j,j+px*1.2,min(e.x,e.y)); k=rc*mix(1.0,0.72+0.56*h2(floor(q)+0.5),clamp(1.0-px/rp.y*1.5,0.25,1.0))*(0.90+0.2*ns(w*11.0)); k=mix(k,rc*0.62,m*clamp(1.2-px/rp.y*2.0,0.0,1.0)); }
	return 1.0; }
