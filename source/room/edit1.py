import re
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w').write(s)
# ---------------- shaders
ed('godot/common.gdshaderinc',[
('uniform float expo=0.43;','''uniform float expo=0.43; uniform vec3 wb=vec3(1.0); uniform vec3 dayc=vec3(1.0); uniform vec3 lampa=vec3(0.0);
uniform int ln=0; uniform vec4 lpos[8]; uniform vec3 lcol[8]; uniform vec3 ldir[8]; uniform vec3 lrt[4]; uniform vec3 lup[4];
uniform sampler2D ls0 : filter_nearest, repeat_disable; uniform sampler2D ls1 : filter_nearest, repeat_disable; uniform sampler2D ls2 : filter_nearest, repeat_disable; uniform sampler2D ls3 : filter_nearest, repeat_disable;'''),
('x*=expo; x=max','x*=expo*wb; x=max'),
('	return texture(grid,vec3(q.xy,(q.z+b.x)/6.0)).rgb*n2.x','	return lampa+dayc*(texture(grid,vec3(q.xy,(q.z+b.x)/6.0)).rgb*n2.x'),
('texture(grid,vec3(q.xy,(q.z+b.z)/6.0)).rgb*n2.z;','texture(grid,vec3(q.xy,(q.z+b.z)/6.0)).rgb*n2.z);'),
('vec3 lvl(vec2 uv, vec4 r){ return texture(atlas,(r.xy+clamp(uv*r.zw,vec2(0.6),r.zw-0.6))/vec2(512.0,320.0)).rgb; }',
 'vec3 lvl(vec2 uv, vec4 r){ vec3 c=texture(atlas,(r.xy+clamp(uv*r.zw,vec2(0.6),r.zw-0.6))/vec2(512.0,320.0)).rgb; return c*dayc+min(c,vec3(1.2))*lampa; }'),
('vec3 bump(vec3 n, vec3 p','''vec3 ltap(int i, vec2 u){ if(i==0) return textureLod(ls0,u,0.0).rgb; if(i==1) return textureLod(ls1,u,0.0).rgb; if(i==2) return textureLod(ls2,u,0.0).rgb; return textureLod(ls3,u,0.0).rgb; }
float lshadow(int i, vec3 p, vec2 fc){
	vec3 d=p-lpos[i].xyz; float z=dot(d,ldir[i]); if(z<0.02) return 1.0; vec2 u=vec2(dot(d,lrt[i]),-dot(d,lup[i]))/(z*2.1445)*0.5+0.5; vec2 e=min(u,1.0-u); float k=clamp(min(e.x,e.y)*14.0,0.0,1.0); if(k<=0.0) return 1.0;
	float w=length(d)/12.0-0.0022; float a=ign(fc)*6.2831853; float o=0.0;
	for(int j=0;j<6;j++){ float r=sqrt((float(j)+0.5)/6.0)*0.007; float t=a+float(j)*2.39996; o+=step(w,dot(ltap(i,u+r*vec2(cos(t),sin(t))),vec3(1.0,1.0/255.0,1.0/65025.0))); }
	return mix(1.0,o/6.0,k);
}
vec3 bump(vec3 n, vec3 p'''),
('	return dif+sp;','''	for(int i=0;i<8;i++){ if(i>=ln) break;   // lamps that are switched on
		vec3 L=lpos[i].xyz-p; float d2=dot(L,L); L*=inversesqrt(max(d2,1e-6)); float q=dot(n,L); if(q<=0.0||dot(ng,L)<-0.1) continue;
		float t=dot(-L,ldir[i]); float k=1.0/(d2+0.05); if(lpos[i].w>1.5) k*=mix(0.42,1.0,smoothstep(0.45,0.78,abs(t))); else if(lpos[i].w>0.5) k*=smoothstep(0.12,0.62,t);
		if(k*lcol[i].r<0.004) continue; if(i<4) k*=lshadow(i,p+ng*0.02,fc);
		vec3 h=normalize(v+L); float nh=max(dot(n,h),0.0); float al=max(rough*rough,0.06); float dn=nh*nh*(al*al-1.0)+1.0; float D=al*al/(3.1416*dn*dn); vec3 F=f0+(1.0-f0)*pow(1.0-max(dot(v,h),0.0),5.0);
		dif+=lcol[i]*k*q*(alb*(1.0-metal)*mix(ao,1.0,0.5)+min(D*0.25/(max(q,nv)*(1.0-al*0.5)+al*0.5),4.0)*F*kspec); }
	return dif+sp;''')])
s=open('godot/common.gdshaderinc').read()   # ign is needed before lshadow; it already stands above shadow()
assert s.index('float ign')<s.index('float lshadow')
ed('godot/shell.gdshader',[('vec3 irr=texture(lm,m/sz).rgb;','vec3 irr=texture(lm,m/sz).rgb*dayc+lampa;')])
for f in('item','leaf'):
    ed(f'godot/{f}.gdshader',[('uniform float glow=0.0;','uniform float glow=0.0; uniform vec4 gm=vec4(-9.0,9.0,-1.0,0.0);'),('varying vec4 vc;','varying vec4 vc; varying vec3 lp;'),('vc=COLOR; }','vc=COLOR; lp=VERTEX; }'),
     ('c+=a*glow*1.4;','if(glow>0.0&&lp.y>gm.x&&lp.y<gm.y&&length(lp.xz)>gm.z) c+=mix(a,vec3(1.0,0.86,0.66)*max(max(a.r,a.g),a.b),0.35)*glow*1.4;')])
open('godot/depth.gdshader','w').write('''shader_type spatial; render_mode unshaded, cull_disabled, ambient_light_disabled;
// the sun's camera writes depth along its direction; a lamp's camera (perspective) writes distance from the bulb
uniform mat4 sunm; uniform sampler2D td : filter_linear, repeat_enable; uniform bool leaf=false; varying vec3 w;
void vertex(){ w=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; }
void fragment(){ if(leaf&&texture(td,UV).a<0.45) discard; float z=PROJECTION_MATRIX[3][3]<0.5?length(w-CAMERA_POSITION_WORLD)/12.0:(sunm*vec4(w,1.0)).z; vec3 e=fract(clamp(z,0.0,0.9999)*vec3(1.0,255.0,65025.0)); e-=e.yzz*vec3(1.0/255.0,1.0/255.0,0.0); ALBEDO=e; }
''')
ed('godot/sky.gdshader',[('uniform vec3 rsize;','uniform vec3 rsize; uniform vec3 skc=vec3(1.0); uniform vec3 hzc=vec3(0.0); uniform vec3 bgc=vec3(0.914,0.902,0.882);'),('c=mix(c,vec3(1.0),0.10);','c=mix(c,vec3(1.0),0.10); c=c*skc+hzc*exp(-abs(d.y)*5.0);'),('?vec3(0.914,0.902,0.882):c','?bgc:c')])
open('godot/mirror.gdshader','w').write('''shader_type spatial; render_mode unshaded, cull_back, ambient_light_disabled;
// a flat mirror: shows the picture taken by a camera standing where your reflected eye would be
uniform sampler2D mt : filter_linear, repeat_disable; uniform vec3 mo; uniform vec3 mu; uniform vec3 mv; varying vec3 w;
void vertex(){ VERTEX+=NORMAL*0.0008; w=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; }
void fragment(){ vec3 d=w-mo; ALBEDO=textureLod(mt,vec2(dot(d,mu),dot(d,mv)),0.0).rgb*vec3(0.965,0.975,0.97); }
''')
