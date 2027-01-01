shader_type spatial; render_mode unshaded, cull_back, ambient_light_disabled;
global uniform float d_lit;
#include "wx.gdshaderinc"
#include "beam.gdshaderinc"
global uniform vec3 d_sun; global uniform vec3 d_amb; global uniform vec3 d_sky; global uniform vec3 d_hz; global uniform vec3 d_out;
// kind: 0 flat faces with a light patch, 1 corners, 2 leaves, 3 ground, 4 lit from inside, 5 sign
uniform int kind=1; uniform sampler2D td : filter_linear_mipmap_anisotropic, repeat_enable; uniform sampler2D tn : filter_linear_mipmap, repeat_enable; uniform sampler2D lm : filter_linear, repeat_disable; uniform sampler2D t : filter_linear, repeat_enable; uniform float u0;
uniform vec3 col=vec3(0.8); uniform vec3 col2=vec3(0.8); uniform bool tex=false; uniform float rep=1.0; uniform vec4 gr; uniform vec3 sun; uniform float ex=0.62; uniform int gk=0; uniform float hi=0.0; uniform float room=0.0;
uniform vec4 lf=vec4(0.0,0.0,1.0,0.0); uniform float flow=0.0; uniform float em=0.0; uniform int pn_=0; uniform vec4 pal_[32];   // lf: where the lot lies and how it is turned
 uniform float pond=0.0; uniform float dec=0.0; uniform float shov=0.0;   // dec: leaves that turn and fall
 uniform float shine=0.0; uniform vec4 rk=vec4(0.0);   // rk: a curling pond, the two targets
uniform float nt=0.0; uniform vec4 lp[24]; uniform int ln=0;
vec3 lamps(vec3 p, vec3 m){ vec3 e=vec3(0.0); for(int i=0;i<ln;i++){ vec3 d=lp[i].xyz-p; float r=dot(d,d); if(r<330.0) e+=vec3(1.0,0.66,0.34)*lp[i].w*(max(dot(m,d)*inversesqrt(r),0.0)+0.55*smoothstep(-0.25,0.05,dot(m,d)*inversesqrt(r))/(1.0+r*0.9))/(1.0+r*0.16)*(1.0-smoothstep(150.0,330.0,r)); } return e; }
varying vec3 wp; varying vec3 wn; varying vec4 vc;
float h2(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float ns(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y); }
vec3 skyc(vec3 d){ return wsky(pow(textureLod(t,vec2(u0+atan(d.x,-d.z)/6.2831853,acos(clamp(d.y,-1.0,1.0))/3.14159265),0.0).rgb,vec3(2.2))*1.9,d)*d_sky; }
vec3 tone(vec3 c){ return pow(clamp(c*d_out/(1.0+c*d_out*0.45)*1.15,0.0,1.0),vec3(0.4545)); }
uniform int hn=0; uniform vec4 ha[12]; uniform vec4 hb[12]; uniform sampler2D hm : filter_linear, repeat_disable;
float hole(vec2 p){ for(int i=0;i<hn;i++){ vec2 d=p-ha[i].xy; if(dot(d,d)>dot(hb[i].xy,hb[i].xy)*0.27) continue; vec2 q=vec2(d.x*ha[i].z-d.y*ha[i].w,d.x*ha[i].w+d.y*ha[i].z)/hb[i].xy+0.5; if(q.x<0.0||q.y<0.0||q.x>1.0||q.y>1.0) continue; if(textureLod(hm,(hb[i].zw+q)/3.0,0.0).r>0.5) return 1.0; } return 0.0; }
float twig(vec2 u){   // where leaves have fallen: the bare twigs that held them
	vec2 p=u*2.0-1.0; float w=max(0.026,fwidth(u.x)*0.8); float x=abs(p.x+0.16*sin(p.y*2.6)); float s=step(x,w*(1.35-0.6*p.y)); float f=fract(p.y*1.6+(p.x>0.0?0.0:0.45)); float l=0.55*(1.0-0.45*p.y); s=max(s,step(abs(x-f*0.62),w)*step(x,l)*step(abs(p.y),0.95)); return s; }
void vertex(){ wp=VERTEX; wn=NORMAL; vc=COLOR; }
void fragment(){
	vec3 c1_=col,c2_=col2; float em_=em; if(pn_>0){ if(kind==2){ int i=int(UV2.x+0.5); c1_=pal_[i].rgb; c2_=pal_[i+16].rgb; } else { vec4 q=pal_[int(vc.a*255.0+0.5)]; c1_=q.rgb; em_=q.w; } } float dc_=dec; if(pn_>0&&kind==2) dc_=pal_[int(UV2.x+0.5)].w;   // a far house in one go: each corner knows its color
	vec3 a=c1_; vec3 n=normalize(wn); vec3 l; float sp=0.0; vec3 v=normalize(CAMERA_POSITION_WORLD-wp);
	if(kind==0){ l=texture(lm,UV2).rgb; if(tex){ a*=pow(texture(td,UV/rep).rgb,vec3(2.2)); vec3 q=texture(tn,UV/rep).rgb; l.r*=l.r; l.r*=clamp(1.0+(0.5-q.y)*1.6,0.4,1.6); l.r=sqrt(l.r); } }
	else if(kind==3){ if(hn>0&&hole(wp.xz)>0.5) discard; vec2 g=wp.xz-lf.xy; g=vec2(g.x*lf.z-g.y*lf.w,g.x*lf.w+g.y*lf.z); l=texture(lm,(g-gr.xy)/(gr.zw-gr.xy)).rgb; float far=clamp(length(CAMERA_POSITION_WORLD-wp)*0.02,0.0,1.0);
		if(gk==0||gk==4){ vec3 q=pow(texture(td,g/1.35).rgb,vec3(2.2)); vec3 q2=pow(texture(td,vec2(g.y,-g.x)/3.1+0.37).rgb,vec3(2.2)); q=mix(q,q2,0.30+0.35*far); float w=ns(g*0.13)*0.5+ns(g*0.45)*0.3+ns(g*1.7)*0.2; float st=gk==4?0.5:smoothstep(-0.25,0.25,sin(g.x*3.1416/0.95)); a=q*mix(vec3(1.02,0.93,0.95),vec3(1.62,1.30,1.45),w)*(0.94+0.10*st); a=mix(a,vec3(dot(a,vec3(0.33))),0.10); if(gk==4){ float k=ns(g*1.3); a*=vec3(1.0,0.92,0.80); vec2 c=vec2(g.x+g.y*0.8,wp.y*1.6); a=mix(a,mix(vec3(0.20,0.19,0.17),vec3(0.42,0.41,0.385),ns(c*1.3)*0.6+ns(c*vec2(5.0,9.0))*0.4)*(0.70+0.6*ns(c*vec2(13.0,21.0))),smoothstep(0.27,0.33,1.0-n.y+(k*0.6+ns(g*5.0)*0.4-0.5)*0.30)); } }
		else if(gk==3){ vec3 q=mix(pow(texture(td,g/1.7).rgb,vec3(2.2)),pow(texture(td,vec2(g.y,g.x)/5.3).rgb,vec3(2.2)),0.25+0.6*far); a=q*(0.92+0.16*ns(g*0.35)); float wet=smoothstep(-0.20,-0.33,wp.y+0.03*(ns(g*vec2(0.5,0.22))-0.5)); a=mix(a,a*vec3(0.50,0.50,0.52),wet); sp=wet; }
		else { a*=mix(pow(texture(td,g/rep).rgb,vec3(2.2)),vec3(1.0)*0.30,tex?0.0:1.0); a*=0.90+0.2*ns(g*0.7); if(gk==2){ float j=abs(fract((g.x+g.y*0.0)/1.5)-0.5)*1.5; float k=abs(fract(g.y/1.5)-0.5)*1.5; a*=1.0-0.45*(1.0-smoothstep(0.012,0.03,min(j,k)))*(1.0-far*0.7); } } }
	else { l=vc.rgb; if(kind==6){ vec2 u=vec2(wp.x+wp.z*0.7,wp.y*1.3+wp.z*0.5); float s=ns(u*1.7)*0.45+ns(u*6.0)*0.3+ns(u*23.0)*0.25; a*=0.55+0.85*s; float ck=abs(ns(u*vec2(1.1,2.3)+7.0)-0.5); a*=1.0-0.5*(1.0-smoothstep(0.0,0.018,ck)); a=mix(a,vec3(0.13,0.15,0.07),0.6*smoothstep(0.55,0.75,ns(u*2.3+3.0))*smoothstep(0.35,0.8,n.y)); } if(kind==1&&tex){ vec3 b=abs(n); vec2 u=b.y>0.6?wp.xz:vec2(b.x>b.z?wp.z/b.x*max(b.x,0.7):wp.x/b.z*max(b.z,0.7),-wp.y); a*=pow(texture(td,u/rep).rgb,vec3(2.2)); } }
	if(kind==2){ vec4 q=texture(td,UV); float tw_=0.0; if(dc_>0.5&&d_ws.w>0.0){ float h=wh(vec2(floor(vc.a*61.0),3.0)); if(h<d_ws.w){ q=vec4(vec3(h<0.62*d_ws.w?twig(UV):0.0),1.0); tw_=1.0; } } if(q.g<0.42) discard; if(tw_>0.5) a=vec3(0.085,0.062,0.046); else { a=mix(c1_,c2_,vc.a); if(dc_>0.5&&d_ws.z>0.0) a=wleaf(a,wp.xz,d_ws.z); a*=0.45+1.0*q.r; } float th=pow(max(dot(-v,sun),0.0),3.0); l.r=max(l.r,l.b*0.35); a*=1.0+0.9*th*l.r; if(!FRONT_FACING) a*=0.9; }
	if(kind==5) a=pow(texture(td,UV).rgb,vec3(2.2))*1.2;
	if(kind==3&&(gk==0||gk==4)&&d_ws.z+d_ws.w>0.0&&d_wx.x<0.9){ float ds_=length(CAMERA_POSITION_WORLD-wp); vec4 q=wlitter(wp.xz); float k=min(d_ws.z+d_ws.w,1.0)*(d_ws.z>0.0?1.0:0.22),fq_=smoothstep(12.0,34.0,ds_); a=mix(a,mix(q.rgb,vec3(0.30,0.19,0.075),fq_),fq_*0.22*k+q.a*(1.0-fq_)*step(wh(floor(wp.xz/0.17)+0.5),k)); }
	if(flow==0.0&&(d_wx.x+d_wx.y+d_wx.z>0.0&&kind<4||d_wx.x>0.0&&kind==6)){ float op=kind==3?1.0:l.g*l.g*1.6; float top=smoothstep(0.35,0.7,n.y)*smoothstep(0.2,0.5,op);
		if(d_wx.y>0.0){ float w=d_wx.y*(kind==2?0.3:0.35+0.65*top); a*=1.0-0.42*w; if(kind==3&&gk!=0&&gk!=4&&gk!=3){ float pu=smoothstep(0.56,0.62,wn_(wp.xz*0.42)*0.75+wn_(wp.xz*1.9)*0.25); sp=max(sp,w*(0.35+1.45*pu)); a*=1.0-0.45*pu*w; } else if(kind==0&&n.y>0.9) sp=max(sp,w*top*0.4); }
		if(d_wx.z>0.0&&n.y>0.4){ float ic=d_wx.z*top*smoothstep(0.38,0.58,wn_(wp.xz*0.7+3.0)*0.65+wn_(wp.xz*2.9)*0.35); if(kind==2||kind==3&&(gk==0||gk==4)) a=mix(a,vec3(0.50,0.58,0.60),d_wx.z*(0.22+0.20*wn_(wp.xz*3.0+wp.y))); else { a=mix(a,a*0.45+vec3(0.16,0.20,0.25),ic*0.85); sp=max(sp,ic*1.3); } }
		if(d_wx.x>0.0){ float s; if(kind==2) s=(1.0-d_wt.w*0.6)*d_wx.x*0.92*smoothstep(-0.25,0.55,n.y-0.05); else { s=wsnow(wp,n.y,op); if(gk==3&&kind==3) s*=1.0-sp; else if(shov>0.5) s*=wpave(wp.xz); } a=mix(a,wwhite(wp),s); sp*=1.0-s; } }
	float fz=0.0; if(rk.x!=rk.z||rk.y!=rk.w){ fz=smoothstep(0.12,0.45,max(d_wx.x,d_wx.z)); float q=min(distance(wp.xz,rk.xy),distance(wp.xz,rk.zw)); vec3 i_=vec3(0.52,0.62,0.68)*(0.90+0.16*wn_(wp.xz*1.7)+0.08*wn_(wp.xz*vec2(21.0,3.0))); i_=mix(i_,vec3(0.10,0.22,0.42),0.62*smoothstep(1.50,1.47,q)*smoothstep(1.00,1.03,q)); i_=mix(i_,vec3(0.46,0.07,0.06),0.66*smoothstep(0.50,0.47,q)*smoothstep(0.12,0.15,q)); a=mix(a,i_,fz); sp=mix(sp,0.55,fz); }
	l*=l; vec3 e=vec3(1.0,0.90,0.76)*d_sun*2.25*l.r+vec3(0.62,0.78,1.0)*d_amb*0.95*l.g+mix(vec3(0.40,0.39,0.31),vec3(0.74,0.80,0.90),d_wx.x*0.8)*d_amb*0.85*l.b;
	if(kind==4) e+=vec3(1.0,0.90,0.76)*1.1;
	if(nt>0.0){ vec3 k=(vec3(0.30,0.42,0.80)*0.15+vec3(0.0,0.048,0.024)*d_au)*l.g+vec3(0.55,0.68,1.0)*0.20*l.r+vec3(0.35,0.35,0.42)*0.03*l.b+lamps(wp,kind==2?normalize(n+v*0.6):n)*(0.35+0.65*sqrt(max(l.g+l.b*0.5,0.0)))*1.9+beams(wp,n); k+=room*vec3(1.0,0.86,0.66)*(0.55+0.45*n.y*n.y); if(kind==4) k+=d_lit*vec3(1.0,0.84,0.62)*1.5; e=mix(e,k,nt); }
	vec3 c=a*e*ex; vec3 h=normalize(v+sun); if(kind<2) c+=vec3(1.0,0.92,0.8)*pow(max(dot(n,h),0.0),40.0)*0.10*l.r*d_sun;
	if(shine>0.0){ vec3 r=reflect(-v,n); float fr=pow(1.0-max(dot(n,v),0.0),5.0); vec3 w=r.y>0.0?skyc(r):mix(vec3(0.16,0.20,0.19),skyc(vec3(r.x,0.03,r.z)),exp(r.y*7.0))*d_sky; c=mix(c,mix(w*mix(vec3(0.92),a*1.5,0.25),vec3(0.03,0.04,0.07),nt)*(0.45+0.55*l.g),shine*(shine<0.5?0.35+fr*2.0:0.85+0.15*fr)); }
	c+=d_lit*em_*vec3(1.0,0.74,0.42)*2.6*nt; c*=1.0+hi*0.35;
	if(pond>0.0&&n.y>0.9&&fz<0.5){ sp=pond; vec2 fl=flow*TIME*vec2(-0.55,0.12); float w1=ns(wp.xz*1.3+3.0+fl)+0.5*ns(wp.xz*3.7+fl*2.3); c*=0.82+0.24*w1; if(flow>0.0) c+=vec3(0.75,0.85,0.88)*(d_sun*l.r+d_amb*0.5)*(1.0-nt)*0.20*smoothstep(0.60,0.86,ns(wp.xz*vec2(1.1,3.1)+fl*3.0)*0.6+ns(wp.xz*5.0+fl*5.0)*0.4+vc.a*0.25-0.05); }
	if(sp>0.0){ vec3 r=reflect(-v,pond>0.0?normalize(vec3((ns(wp.xz*2.3+flow*TIME*vec2(-0.9,0.2))-0.5)*0.10,1.0,(ns(wp.zx*2.9+5.0+flow*TIME*vec2(0.3,-1.1))-0.5)*0.10)):vec3(0.0,1.0,0.0)); c=mix(c,mix(skyc(vec3(r.x,max(r.y,0.42),r.z)),vec3(0.02,0.03,0.06),nt),sp*(0.03+0.6*pow(1.0-max(v.y,0.0),5.0))); }
	if(flow>0.0&&wp.x<-46.0) c=mix(c,vec3(0.060,0.058,0.050)*e*ex,smoothstep(-46.5,-51.5,wp.x));   /* at the mouth the sea takes over */
	float hz=smoothstep(140.0,520.0,length(wp-CAMERA_POSITION_WORLD))*0.85*exp(min(-v.y,0.0)*16.0); if(hz>0.0){ vec3 s=mix(mix(vec3(0.25,0.36,0.42),vec3(0.27,0.30,0.31),d_cl)*d_sky+d_hz*0.5,vec3(0.020,0.028,0.058),nt); c=mix(c,s,hz); }
	if(d_wx.w>0.0) c=wmist(c,length(wp-CAMERA_POSITION_WORLD),d_sky,nt); ALBEDO=tone(c);
}
