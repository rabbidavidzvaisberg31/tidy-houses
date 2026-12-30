shader_type spatial; render_mode unshaded, cull_back, ambient_light_disabled;
#include "common.gdshaderinc"
uniform sampler2D td : filter_linear_mipmap_anisotropic, repeat_enable; uniform sampler2D tn : filter_linear_mipmap_anisotropic, repeat_enable;
#include "rug.gdshaderinc"
uniform bool tex=false; uniform bool own=false; uniform bool pic=false; uniform bool box=false; uniform vec3 col=vec3(1.0); uniform float rough=0.5; uniform float metal=0.0; uniform float rep=1.0; uniform float fab=0.0; uniform float glow=0.0; uniform bool rec=false; uniform vec4 gm=vec4(-9.0,9.0,-1.0,0.0);
varying vec3 wp; varying vec3 wn; varying vec4 vc; varying vec3 lp;
uniform vec3 dimx=vec3(1.0); uniform float twos=0.0;   // a door to the outside: each face takes the light of its own side
uniform vec2 emb=vec2(99.0,0.0);   // burning things: how high the embers reach, and how much they pulse
uniform float roll=0.0;   // how far a garage door has gone up its track, in meters
uniform vec4 cur=vec4(0.0);   // a shower curtain on its rod: how far it is pushed aside (below 0: drawn all the way round), where it starts, and its rod (half axes of a round one; for a straight one its line and 0)
void vertex(){ if(cur.x!=0.0){ float s=cur.x>0.0?1.0-0.82*cur.x:1.0-1.95*cur.x,g=cur.x>0.0?1.0+1.6*cur.x:1.0+0.3*cur.x; if(cur.w==0.0){ VERTEX.x=cur.y+(VERTEX.x-cur.y)*s; VERTEX.z=cur.z+(VERTEX.z-cur.z)*g; NORMAL=normalize(vec3(NORMAL.x/s,NORMAL.y,NORMAL.z/g)); }
		else { vec2 e=VERTEX.xz/cur.zw; float r=length(e),t=mod(atan(e.y,e.x)-cur.y+0.35,6.28318)-0.35,b=t*s-t,k=1.0+(r-1.0)*g+max(-cur.x,0.0)*0.13*smoothstep(1.0,0.72,VERTEX.y); t=t*s+cur.y; VERTEX.xz=vec2(cos(t),sin(t))*k*cur.zw; NORMAL.xz=mat2(vec2(cos(b),sin(b)),vec2(-sin(b),cos(b)))*NORMAL.xz; } }
	if(roll>0.0&&VERTEX.y<2.26){ float s=VERTEX.y+roll-2.1,z=VERTEX.z,a=clamp(s/0.2,0.0,1.5708); vec2 d=vec2(cos(a),sin(a)); vec2 p=s<0.0?vec2(s+2.1,0.0):vec2(2.1+0.2*d.y,0.2*(1.0-d.x)+max(s-0.31416,0.0)); vec3 n=NORMAL; VERTEX.yz=p+vec2(-d.y,d.x)*z; NORMAL=vec3(n.x,n.y*d.x-n.z*d.y,n.y*d.y+n.z*d.x); }
	 VERTEX.y=min(VERTEX.y,emb.x); wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=mat3(MODEL_MATRIX)*NORMAL; vc=COLOR; lp=VERTEX; rm=froom(MODEL_MATRIX[3].xyz+wn*twos); }
void fragment(){
	vec3 ng=normalize(wn); /* only front faces are drawn; a mirrored door would count as a back one */ vec3 n=ng; vec2 uv=pic||own?UV:UV/rep; if(box){ vec3 b=abs(ng); uv=(b.y>0.6?wp.xz:vec2(b.x>b.z?wp.z:wp.x,-wp.y))/rep; } vec3 a=col*vc.rgb; float r=rough,m=metal,ao=vc.a;
	if(tex){ vec4 d=texture(td,uv); vec3 q0=lin(d.rgb); if(rec){ float g0=max(dot(lin(textureLod(td,vec2(0.5),12.0).rgb),vec3(0.3,0.59,0.11)),0.004); a=min(a*pow(clamp(dot(q0,vec3(0.3,0.59,0.11))/g0,0.12,1.6),0.8),vec3(0.96)); } else { if(rgs.x>=0.0) q0=recolor(q0); a*=q0; }
		if(!pic){ vec4 q=texture(tn,uv); n=bump(ng,wp,uv,(q.xy*2.0-1.0)*0.95); r=clamp(q.z*(own?1.0:rough),0.05,1.0); if(own){ ao*=q.w; m=d.a; } } }
	if(wout(wp)) weather(wp,ng,fab>0.5,a,r,m);
	if(((wom[rm>>5]>>(rm&31))&1)==1) r=mix(max(r,0.45),r,m);   /* in the open, paint and varnish shine softly; they do not mirror a landscape */
	vec3 v=normalize(CAMERA_POSITION_WORLD-wp); if(dot(n,v)<0.0) n=normalize(n-1.02*dot(n,v)*v);
	vec3 irr=amb(wp+ng*0.12,n);
	vec3 c=lit(a,m,r,ao,n,ng,wp,v,irr,fab,FRAGCOORD.xy,1.0,1.0); if(glow>0.0&&lp.y>gm.x&&lp.y<gm.y&&length(lp.xz)>gm.z) c+=mix(a,vec3(1.0,0.86,0.66)*max(max(a.r,a.g),a.b),0.35)*glow*1.4*(1.0-emb.y*(0.5+0.5*sin(TIME*2.9+lp.x*37.0+sin(TIME*1.7+lp.y*31.0)*2.0)));
	ALBEDO=tone(c*dimx);
}
