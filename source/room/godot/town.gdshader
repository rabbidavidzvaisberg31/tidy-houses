shader_type spatial; render_mode unshaded, cull_back, ambient_light_disabled;
#include "wx.gdshaderinc"
#include "beam.gdshaderinc"
global uniform vec3 d_sun; global uniform vec3 d_amb; global uniform vec3 d_sky; global uniform vec3 d_hz; global uniform vec3 d_out;
// all the ground of the town in one go: the color of a corner says what it is (red * 255 / 16: 0 lawn 1 meadow 2 road 3 curb 4 walk 5 drive 6 gravel 7 sand 8 bed), green where across the road and blue that cars pass there; on a walk green and alpha how far along it is, for the joints
uniform sampler2D t_lawn : filter_linear_mipmap_anisotropic, repeat_enable; uniform sampler2D t_asph : filter_linear_mipmap_anisotropic, repeat_enable; uniform sampler2D t_conc : filter_linear_mipmap_anisotropic, repeat_enable; uniform sampler2D t_grav : filter_linear_mipmap_anisotropic, repeat_enable; uniform sampler2D t_sand : filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D lm : filter_linear, repeat_disable; uniform sampler2D t : filter_linear, repeat_enable; uniform float u0; uniform vec4 gr; uniform vec3 sun; uniform float ex=0.62; uniform float hi=0.0; uniform bool wild=false; uniform vec4 nl_=vec4(0.0); uniform vec4 nd_=vec4(0.0); uniform vec3 op_=vec3(0.0);
uniform float nt=0.0; uniform vec4 lp[24]; uniform int ln=0; uniform vec4 cut=vec4(0.0); uniform float cuts=0.0; uniform float dz_=0.0;   // cut: the road is built up to a line across it
vec3 lamps(vec3 p, vec3 m){ vec3 e=vec3(0.0); for(int i=0;i<ln;i++){ vec3 d=lp[i].xyz-p; float r=dot(d,d); if(r<330.0) e+=vec3(1.0,0.66,0.34)*lp[i].w*(max(dot(m,d)*inversesqrt(r),0.0)+0.55*smoothstep(-0.25,0.05,dot(m,d)*inversesqrt(r))/(1.0+r*0.9))/(1.0+r*0.16)*(1.0-smoothstep(150.0,330.0,r)); } return e; }
varying vec3 wp; varying vec3 wn; varying vec4 vc;
float h2(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float ns(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y); }
vec3 skyc(vec3 d){ return wsky(pow(textureLod(t,vec2(u0+atan(d.x,-d.z)/6.2831853,acos(clamp(d.y,-1.0,1.0))/3.14159265),0.0).rgb,vec3(2.2))*1.9,d)*d_sky; }
vec3 tone(vec3 c){ return pow(clamp(c*d_out/(1.0+c*d_out*0.45)*1.15,0.0,1.0),vec3(0.4545)); }
uniform int hn=0; uniform vec4 ha[12]; uniform vec4 hb[12]; uniform sampler2D hm : filter_linear, repeat_disable;
float hole(vec2 p){ for(int i=0;i<hn;i++){ vec2 d=p-ha[i].xy; if(dot(d,d)>dot(hb[i].xy,hb[i].xy)*0.27) continue; vec2 q=vec2(d.x*ha[i].z-d.y*ha[i].w,d.x*ha[i].w+d.y*ha[i].z)/hb[i].xy+0.5; if(q.x<0.0||q.y<0.0||q.x>1.0||q.y>1.0) continue; if(textureLod(hm,(hb[i].zw+q)/3.0,0.0).r>0.5) return 1.0; } return 0.0; }
void vertex(){ wp=VERTEX; wn=NORMAL; vc=COLOR; }
vec3 px(sampler2D s,vec2 u,vec2 dx,vec2 dy,float k){ return pow(textureGrad(s,u/k,dx/k,dy/k).rgb,vec3(2.2)); }
vec3 land(vec2 g,float k){   // meadow and woods beyond the lawns, seen from above
	float a=ns(g*0.018)*0.6+ns(g*0.06+7.0)*0.4; float m=ns(g*0.22)*0.5+ns(g*0.7)*0.3+ns(g*1.9)*0.2; vec3 c=vec3(0.165,0.285,0.052)*mix(1.0,0.72+0.56*m,k); c=mix(c,vec3(0.235,0.285,0.085),k*0.55*smoothstep(0.50,0.72,a));
	float ed=max(max(g.x-512.0,-330.0-g.y),g.y-414.0); float wood=smoothstep(0.0,14.0,ed+10.0*(ns(g*0.05+3.0)-0.5))*smoothstep(0.46,0.56,ns(g*0.024+11.0)*0.65+ns(g*0.09)*0.35);
	vec2 q=g/5.5; vec2 i=floor(q); float cr=9.0; for(int x=-1;x<2;x++) for(int y=-1;y<2;y++){ vec2 o=i+vec2(float(x),float(y)); vec2 e=q-o-vec2(h2(o),h2(o+17.0)); cr=min(cr,dot(e,e)); } float cn=1.0-clamp(cr*1.3,0.0,1.0); vec3 tr=vec3(0.045,0.095,0.026)*(0.45+1.25*cn)*(0.75+0.5*ns(g*1.3));
	return mix(mix(c,tr,wood*k),vec3(0.78,0.82,0.88)*(1.0-0.45*wood*k),d_wx.x*0.92); }
uniform vec4 pt_=vec4(0.0); uniform vec2 ps_=vec2(0.0); bool dug(vec2 p){ vec2 d=p-pt_.xy; return abs(d.x*pt_.z-d.y*pt_.w)<ps_.x&&abs(d.x*pt_.w+d.y*pt_.z)<ps_.y; }   /* where a pit is dug for a house */ uniform vec4 rw_=vec4(0.0); uniform int rn_=0; uniform vec2 ri_[10];   // a row lot: where houses stand along it
void fragment(){
	if(rn_>0){ float z_=(wp.x-rw_.x)*rw_.w+(wp.z-rw_.y)*rw_.z; for(int i=0;i<rn_;i++) if(z_>ri_[i].x&&z_<ri_[i].y) discard; }
	if(cuts!=0.0&&(dot(wp.xz-cut.xy,cut.zw)+(ns(wp.xz*0.8)-0.5)*1.2*step(0.0,-cuts))*cuts>0.0) discard;
	if(hn>0&&hole(wp.xz)>0.5||ps_.x>0.0&&dug(wp.xz)) discard;
	int m=int(vc.r*255.0/16.0+0.5); if(wild&&m==0) m=1; if(cuts>0.5&&m>=2&&m<=4){ float b_=-dot(wp.xz-cut.xy,cut.zw)+(ns(wp.xz*0.9)-0.5)*1.4; if(b_<4.0) m=8; else if(b_<11.0) m=6; } /* the bed of a new road: earth, then gravel, then asphalt */ vec2 g=wp.xz; vec2 dx=dFdx(g),dy=dFdy(g); vec3 n=normalize(wn); vec2 g_=n.y<0.6?vec2(dot(g,normalize(vec2(-n.z,n.x+0.0001))),wp.y):g; vec2 dx_=dFdx(g_),dy_=dFdy(g_);   // curb faces are seen from the side
	 vec3 v=normalize(CAMERA_POSITION_WORLD-wp); float ds=length(CAMERA_POSITION_WORLD-wp); float far=clamp(ds*0.02,0.0,1.0); float sp=0.0; vec3 a;
	vec3 l=texture(lm,(g-gr.xy)/(gr.zw-gr.xy)).rgb; if(nd_.w>0.5){ vec2 e_=g-nl_.xy; e_=vec2(e_.x*nl_.z-e_.y*nl_.w,e_.x*nl_.w+e_.y*nl_.z); if(e_.x>nd_.x&&e_.x<nd_.y&&abs(e_.y)<nd_.z) l=max(l,op_); }   // a lot whose house is still on its way: no shadow of it yet
	if(m<=1){ vec3 q=px(t_lawn,g,dx,dy,1.35); vec3 q2=px(t_lawn,vec2(g.y,-g.x)+1.1,vec2(dx.y,-dx.x),vec2(dy.y,-dy.x),3.1); q=mix(q,q2,0.30+0.35*far); float w=ns(g*0.13)*0.5+ns(g*0.45)*0.3+ns(g*1.7)*0.2; float st=m==1?0.5:smoothstep(-0.25,0.25,sin(g.x*3.1416/0.95)); a=q*mix(vec3(1.02,0.93,0.95),vec3(1.62,1.30,1.45),w)*(0.94+0.10*st); a=mix(a,vec3(dot(a,vec3(0.33))),0.10);
		if(m==1){ float k=ns(g*1.3); float big=ns(g*0.021+4.0); a*=mix(vec3(0.96,1.0,0.90),vec3(1.12,1.02,0.80),smoothstep(0.35,0.8,big)); a*=0.86+0.28*ns(g*vec2(0.9,0.7)+9.0); vec2 c=vec2(g.x+g.y*0.8,wp.y*1.6); a=mix(a,mix(vec3(0.20,0.19,0.17),vec3(0.42,0.41,0.385),ns(c*1.3)*0.6+ns(c*vec2(5.0,9.0))*0.4)*(0.70+0.6*ns(c*vec2(13.0,21.0))),smoothstep(0.27,0.33,1.0-n.y+(k*0.6+ns(g*5.0)*0.4-0.5)*0.30)); } }
	else if(m==7){ vec3 q=mix(px(t_sand,g,dx,dy,1.7),px(t_sand,g.yx,dx.yx,dy.yx,5.3),0.25+0.6*far); a=q*(0.92+0.16*ns(g*0.35)); float wet=smoothstep(-0.20,-0.33,wp.y+0.03*(ns(g*vec2(0.5,0.22))-0.5)); a=mix(a,a*vec3(0.50,0.50,0.52),wet); sp=wet; }
	else { float w=0.90+0.2*ns(g*0.7); g=g_; dx=dx_; dy=dy_;
		if(m==2){ a=vec3(0.62,0.63,0.66)*px(t_asph,g,dx,dy,4.0)*w; float r=abs(vc.g-0.5)*7.6; a*=1.0-0.10*vc.b*exp(-pow((min(abs(r-0.95),abs(r-2.6)))*3.0,2.0)); }
		else if(m==6){ a=vec3(1.0,0.88,0.72)*px(t_grav,g,dx,dy,1.4)*w; }
		else if(m==11) a=vec3(1.55)*px(t_conc,g,dx,dy,2.2);
		else if(m>=8) a=(m==8?vec3(0.62,0.40,0.26):m==9?vec3(0.22,0.66,1.55):vec3(0.30,0.92,0.58))*px(t_asph,g,dx,dy,m==8?1.3:2.6)*w;
		else { a=(m==3?vec3(1.0,0.98,0.94):m==4?vec3(1.05,1.03,0.98):vec3(0.92,0.90,0.86))*px(t_conc,g,dx,dy,2.2)*w; if(m==4&&vc.b>0.5){ float s_=(vc.g*65280.0+vc.a*255.0)/655.35; float j=abs(fract(s_/1.5)-0.5)*1.5; a*=1.0-0.45*(1.0-smoothstep(0.012,0.03,j))*(1.0-far*0.7); } } }
	if(d_ws.z+d_ws.w>0.0&&m!=7&&m!=2&&d_wx.x<0.9){ vec4 q=wlitter(g); float k=min(d_ws.z+d_ws.w,1.0)*(d_ws.z>0.0?1.0:0.22)*(m<=1?1.0:0.35); a=mix(a,mix(q.rgb,vec3(0.30,0.19,0.075),smoothstep(12.0,34.0,ds)),smoothstep(12.0,34.0,ds)*0.22*k*(m<=1?1.0:0.3)+q.a*(1.0-smoothstep(12.0,34.0,ds))*step(wh(floor(g/0.17)+0.5),k)); }
	if(d_wx.x+d_wx.y+d_wx.z>0.0){ float top=smoothstep(0.35,0.7,n.y); bool hard=m>1&&m!=7;
		if(d_wx.y>0.0){ float w=d_wx.y*(0.35+0.65*top); a*=1.0-0.42*w; if(hard){ float pu=smoothstep(0.56,0.62,wn_(g*0.42)*0.75+wn_(g*1.9)*0.25); sp=max(sp,w*(0.35+1.45*pu)); a*=1.0-0.45*pu*w; } }
		if(d_wx.z>0.0&&n.y>0.4){ float ic=d_wx.z*top*smoothstep(0.38,0.58,wn_(g*0.7+3.0)*0.65+wn_(g*2.9)*0.35); if(m<=1) a=mix(a,vec3(0.50,0.58,0.60),d_wx.z*(0.22+0.20*wn_(g*3.0+wp.y))); else { a=mix(a,a*0.45+vec3(0.16,0.20,0.25),ic*0.85); sp=max(sp,ic*1.3); } }
		if(d_wx.x>0.0){ float s=wsnow(wp,n.y,1.0); if(m>1&&m!=7&&m!=8){ float w_=d_wt.w>0.5?0.45:wpave(g); if(m==2) w_=max(w_,smoothstep(3.25,3.65,abs(vc.g-0.5)*7.6)*0.9); s*=w_; } if(m==2&&d_ws.x>0.5){ float r=abs(vc.g-0.5)*7.6; float tr=vc.b*(1.0-smoothstep(0.16,0.42,min(abs(r-0.95),abs(r-2.6)))); s*=1.0-0.88*tr*(0.75+0.25*wn_(g*2.0)); } if(m==7) s*=1.0-sp; a=mix(a,wwhite(wp),s); sp*=1.0-s; } }
	l*=l; vec3 e=vec3(1.0,0.90,0.76)*d_sun*2.25*l.r+vec3(0.62,0.78,1.0)*d_amb*0.95*l.g+mix(vec3(0.40,0.39,0.31),vec3(0.74,0.80,0.90),d_wx.x*0.8)*d_amb*0.85*l.b;
	if(nt>0.0){ vec3 k=(vec3(0.30,0.42,0.80)*0.15+vec3(0.0,0.048,0.024)*d_au)*l.g+vec3(0.55,0.68,1.0)*0.20*l.r+vec3(0.35,0.35,0.42)*0.03*l.b+lamps(wp,n)*(0.35+0.65*sqrt(max(l.g+l.b*0.5,0.0)))*1.9+beams(wp,n); e=mix(e,k,nt); }
	vec3 c=a*e*ex; c*=1.0+hi*0.35;
	if(sp>0.0){ vec3 r=reflect(-v,vec3(0.0,1.0,0.0)); c=mix(c,mix(skyc(vec3(r.x,max(r.y,0.42),r.z)),vec3(0.02,0.03,0.06),nt),sp*(0.03+0.6*pow(1.0-max(v.y,0.0),5.0))); }
	float hz=smoothstep(140.0,520.0,ds)*0.85*exp(min(-v.y,0.0)*16.0); vec3 s=mix(vec3(0.25,0.36,0.42),vec3(0.27,0.30,0.31),d_cl)*d_sky+d_hz*0.5; s=mix(s,vec3(0.020,0.028,0.058),nt); c=mix(c,s,hz);   // far hills in the haze
	float fz=max(max(smoothstep(455.0,511.0,wp.x),(1.0-smoothstep(-329.0,-275.0,wp.z))),smoothstep(360.0,413.0,wp.z)); if(m!=7&&fz>0.0){ vec3 b=land(wp.xz,smoothstep(0.06,0.22,v.y)); b=mix(b,vec3(0.25,0.36,0.42),0.85*exp(-max(v.y,0.0)*16.0))*d_sky+d_hz*exp(-abs(v.y)*6.0); c=mix(c,mix(b,vec3(0.020,0.028,0.058)+b*0.012,nt),fz*smoothstep(60.0,160.0,ds)); }   // runs over into the land beyond the map
	if(d_wx.w>0.0) c=wmist(c,ds,d_sky,nt); ALBEDO=tone(c);
}
