shader_type spatial; render_mode unshaded, cull_back, ambient_light_disabled, depth_draw_never;
#include "common.gdshaderinc"
// the lettering on the back of a book, letter by letter, a hair in front of the cloth. td: every letter once; ld: where each letter goes, and the order of the books (bookatlas.py)
// UV.x: sort of title + place across; UV.y: number of the book in its shelf + place down. k: where this shelf begins in the orders: titles along the back, across it, rows of volumes across it, along it
uniform sampler2D td : filter_linear_mipmap_anisotropic, repeat_disable; uniform highp sampler2D ld : filter_nearest, repeat_disable; uniform ivec4 k;
uniform ivec4 at; uniform ivec2 q[6]; uniform ivec4 hv; uniform ivec4 hn;   // at: titles along, across, volume numbers along, across; q: first entry and length of each order; hv, hn: books put together from halves: first halves, second halves, writers, lines; writers across, how many first halves, second halves, lines
varying vec3 wp; varying vec3 wn; varying vec4 vc;
void vertex(){ wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=mat3(MODEL_MATRIX)*NORMAL; vc=COLOR; rm=froom(MODEL_MATRIX[3].xyz); vec3 q_=CAMERA_POSITION_WORLD-wp; float d=length(q_);
	POSITION=d>17.0?vec4(2.0,2.0,2.0,1.0):PROJECTION_MATRIX*(VIEW_MATRIX*vec4(wp+q_/d*(0.0012+0.0007*d),1.0)); }
ivec4 rd(int i){ return ivec4(texelFetch(ld,ivec2(i%2048,i/2048),0)*255.0+0.5); }
uint ru(int i){ uvec4 v=uvec4(rd(i)); return v.r<<24u|v.g<<16u|v.b<<8u|v.a; }
int cut(uint v,uint s,uint n){ return int(v>>s&((1u<<n)-1u)); }
float rule(float x,float p,float w,float f){ return clamp((w*0.5-abs(x-p))/f+0.5,0.0,1.0)*min(1.0,w/f); }
void fragment(){
	int t=int(UV.x), n=int(UV.y); vec2 l=clamp((vec2(UV.x-float(t),UV.y-float(n))-0.02)/0.96,0.0,1.0); vec2 lx=dFdx(UV)/0.96, ly=dFdy(UV)/0.96;
	bool along=t==0||t==3||t>=30; ivec2 o; int j=n, m=0; if(t>=30){ o=q[5]; j+=k.w; m=t-30; }else if(t>=10){ o=q[2]; j+=k.z; m=t-10; }else{ o=q[t]; j+=along?k.x:k.y; }
	j=o.x+j%o.y*2; uint e=ru(j), e2=ru(j+1); bool two=e>>31u>0u; int w=cut(e,16u,15u), vol=cut(e,0u,16u), v=cut(e,29u,2u); if(vol>0&&!two) vol+=m;
	vec2 sz=along?vec2(512.0,48.0):vec2(128.0,144.0), p=l*sz; lx*=sz; ly*=sz;
	float a=0.0, f=max(length(vec2(lx.x,ly.x)),0.001), g=max(length(vec2(lx.y,ly.y)),0.001), y=p.y, X=p.x, bT=0.0, iT=1.0, bS=0.0, iS=1.0; int c=-1, cm=int(p.x*0.25), sty;   // c: the letters' record, X: place in it, cm: its cells
	if(along){
		cm=128;
		if(two){
			sty=(n+v)%5; X=p.x-float(cut(e2,22u,9u)); float s1=float(cut(e2,13u,9u)), ax=float(cut(e2,4u,9u)); iT=1.5652; bT=30.4; cm=64;
			if(ax<510.0&&p.x>ax-5.0){ X=p.x-ax; c=hv.z+(cut(e,0u,9u)*2+cut(e2,31u,1u))*96; cm=48; iT=2.25; bT=29.4; }
			else if(X<s1-2.0) c=hv.x+(v*hn.y+cut(e,19u,10u))*128;
			else{ X-=s1; c=hv.y+(v*hn.z+cut(e,9u,10u))*128; }
		}else{
			int b=at.x+w*258; ivec4 h=rd(b); sty=rd(b+1).r; iT=float(h.r)/64.0; bT=float(h.g)/4.0; iS=float(h.b)/64.0; bS=float(h.a)/4.0; c=b+2;
			if(vol>0&&p.x>=384.0){ X=p.x-384.0; c=at.z+(vol-1)*64; cm=32; iT=1.8; bT=30.6; iS=iT; bS=bT; }
		}
		float xx=min(p.x,512.0-p.x); if(p.y>4.0&&p.y<44.0) a=sty==0||sty==3?max(rule(xx,8.2,2.5,f),rule(xx,1.8,1.6,f)):rule(xx,9.8,sty==1?2.5:1.5,f);
	}else{
		cm=32;
		if(two){
			sty=(n+v)%3; ivec4 z=ivec4(cut(e,19u,10u),cut(e,9u,10u),cut(e,0u,9u)*2+cut(e2,31u,1u),cut(e2,21u,10u)); int nl=z.z==1023?2:z.w==1023?3:4; float lh=min(91.0/float(nl),24.0), top=18.0+(91.0-lh*float(nl))*0.5;
			if(p.y>=108.0){ y=p.y-108.0; c=hn.x+cut(e2,11u,10u)*64; iT=2.6667; bT=14.6; }
			else if(p.y>=top){ int li=int((p.y-top)/lh); if(li<nl){ y=p.y-top-float(li)*lh; c=hv.w+(v*hn.w+z[li])*64; iT=1.8462; bT=lh*0.5+5.3; } }
		}else{
			int b=at.y+w*323; ivec4 h=rd(b), r=rd(b+1); sty=rd(b+2).r; iT=float(h.r)/64.0; bT=float(h.g)/4.0; iS=float(h.b)/64.0; bS=float(h.a)/4.0; float top=float(r.r)*0.5, lh=float(r.g)*0.5;
			if(p.y>=float(r.a)){ y=p.y-float(r.a); if(vol>0){ c=at.w+(vol-1)*64; iT=1.9; bT=16.0; iS=iT; bS=bT; }else c=b+259; }
			else if(p.y>=top){ int li=int((p.y-top)/lh); if(li<r.b){ y=p.y-top-float(li)*lh; c=b+3+li*64; } }
		}
		float yy=min(p.y,144.0-p.y); if(p.x>4.0&&p.x<124.0) a=sty==0?max(rule(yy,4.2,2.0,g),rule(yy,9.0,1.0,g)):rule(yy,5.5,2.2,g); if(sty==2) a=max(a,1.0-smoothstep(3.3-g*0.5,3.3+g*0.5,length(p-vec2(64.0,15.5))));
	}
	if(c>=0&&X>=0.0&&X<float(cm)*4.0){
		int ci=min(int(X*0.25),cm-1); float x0=float(ci)*4.0; ivec4 u=rd(c+ci*2), z=rd(c+ci*2+1); bool right=(X-x0)*0.25>float(z.b)/255.0; int r=right?z.g:z.r;
		if((r&63)!=63){ bool s=r>127; float i=s?iS:iT; vec2 ts=vec2(textureSize(td,0)), at_=vec2(float(right?u.b*256+u.a:u.r*256+u.g)/16.0+(X-x0)*i,(y-(s?bS:bT))*i+41.0);
			if(at_.y>0.5&&at_.y<57.5) a=max(a,textureGrad(td,(at_+vec2(0.0,float(r&63)*58.0))/ts,lx*i/ts,ly*i/ts).r); }
	}
	if(a<0.02) discard;
	vec3 nn=normalize(wn),vv=normalize(CAMERA_POSITION_WORLD-wp); vec3 cc=lit(vc.rgb,0.0,0.42,vc.a,nn,nn,wp,vv,amb(wp+nn*0.12,nn),0.0,FRAGCOORD.xy,1.0,1.0);
	ALBEDO=tone(cc); ALPHA=a*(1.0-smoothstep(12.0,17.0,length(CAMERA_POSITION_WORLD-wp)));
}
