from e1h import sub
N='''uniform float nt=0.0; uniform vec4 lp[16]; uniform int ln=0;
vec3 lamps(vec3 p, vec3 m){ vec3 e=vec3(0.0); for(int i=0;i<ln;i++){ vec3 d=lp[i].xyz-p; float r=dot(d,d); if(r<330.0) e+=vec3(1.0,0.66,0.34)*lp[i].w*max(dot(m,d)*inversesqrt(r),0.0)/(1.0+r*0.16)*(1.0-smoothstep(150.0,330.0,r)); } return e; }
'''
sub('godot/street.gdshader',[
("varying vec3 wp; varying vec3 wn; varying vec4 vc;","uniform float em=0.0;\n"+N+"varying vec3 wp; varying vec3 wn; varying vec4 vc;"),
("	if(kind==4) e+=vec3(1.0,0.90,0.76)*1.1;","	if(kind==4) e+=vec3(1.0,0.90,0.76)*1.1;\n	if(nt>0.0){ vec3 k=vec3(0.30,0.42,0.80)*0.085*l.g+vec3(0.55,0.68,1.0)*0.12*l.r+vec3(0.35,0.35,0.42)*0.03*l.b+lamps(wp,kind==2?normalize(n+v*0.6):n)*(0.35+0.65*sqrt(max(l.g+l.b*0.5,0.0)))*1.9; if(kind==4) k+=vec3(1.0,0.84,0.62)*1.5; e=mix(e,k,nt); }"),
("	c*=1.0+hi*0.35;","	c+=em*vec3(1.0,0.74,0.42)*2.6*nt; c*=1.0+hi*0.35;"),
("	if(kind==3&&fz>0.0){ vec3 s=skyc(normalize(vec3(d.x,min(d.y,-0.02),d.z)));","	if(kind==3&&fz>0.0){ vec3 s=skyc(normalize(vec3(d.x,min(d.y,-0.02),d.z)))*mix(vec3(1.0),vec3(0.010,0.014,0.030),nt);"),
])
sub('godot/blades.gdshader',[
("uniform float nt=0.0;",N),
("	VERTEX=v*s","	vec3 al=mix(vec3(0.060,0.105,0.020),vec3(0.165,0.215,0.050),w);\n	VERTEX=v*s"),
("*mix(vec3(0.060,0.105,0.020),vec3(0.165,0.215,0.050),w);","; if(nt>0.0) c=mix(c,vec3(0.30,0.42,0.80)*0.085*l.g+vec3(0.55,0.68,1.0)*0.12*l.r+lamps(VERTEX,vec3(0.0,1.0,0.0))*1.9,nt); c*=al;"),
])
sub('godot/streetsky.gdshader',[
("uniform float u0;","uniform float u0; uniform float nt=0.0; float h1(vec3 p){ p=fract(p*0.3183099+0.1); p*=17.0; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }"),
("*1.9; ALBEDO","*1.9; if(nt>0.0){ float up=clamp(d.y,0.0,1.0); vec3 k=mix(vec3(0.030,0.040,0.085),vec3(0.004,0.007,0.022),pow(up,0.45))+c*vec3(0.010,0.013,0.024); vec3 g=d*170.0; vec3 i=floor(g); float s=h1(i); vec3 f=fract(g)-0.5; k+=step(0.9965,s)*smoothstep(0.35,0.0,length(f))*vec3(0.9,0.95,1.0)*(0.3+1.6*fract(s*7919.0))*smoothstep(0.02,0.25,d.y); vec3 md=normalize(vec3(0.42,0.46,-0.78)); float m=dot(d,md); k+=vec3(1.0,0.97,0.88)*1.9*smoothstep(0.99955,0.99965,m)*(0.80+0.20*sin(d.x*260.0)*sin(d.y*210.0))+vec3(0.35,0.42,0.60)*0.10*pow(max(m,0.0),180.0); c=mix(c,k,nt); } ALBEDO"),
])
sub('godot/pane.gdshader',[
("uniform float expo=0.43;","uniform float expo=0.43; uniform float nt=0.0;"),
("c=pow(clamp(c/","if(nt>0.0){ vec3 q=floor(vec3(wp.x*0.35,wp.y*0.32,wp.z*0.35)); float on=step(0.42,fract(sin(dot(q,vec3(12.9,78.2,37.7)))*43758.5)); vec3 k=mix(vec3(0.010,0.012,0.020),vec3(1.0,0.60,0.26)*(0.55+0.25*sin(wp.y*2.0+wp.x)),on)+vec3(0.05,0.07,0.14)*f*0.5; c=mix(c,k,nt); } c=pow(clamp(c/"),
])
s=open('godot/clearp.gdshader').read();s=s.replace("uniform float u0;","uniform float u0; uniform float nt=0.0;",1).replace("float f=0.07","s*=mix(vec3(1.0),vec3(0.03,0.04,0.08),nt); float f=0.07",1);open('godot/clearp.gdshader','w').write(s)
g=open('godot/street.gd').read()
def r(a,b):
    global g
    assert g.count(a)==1,(g.count(a),a[:60]);g=g.replace(a,b)
r("var nd = 0","var nd = 0; var nt = 0.0; var nt2 = 0.0; var lps = []; var glow")
r('	if R.has("gmask")','	lps = R.get("lamps", []).map(func(q): return Vector4(q[0], q[1], q[2], q[3])); _glows(R.get("lamps", []))\n	if R.has("gmask")')
r('				if g.m == "brickt"','				if g.m == "lampg": mt.set_shader_parameter("em", 1.0)\n				if g.m == "brickt"')
r('func _blades(gl, q):','''func _glows(L):   # soft light round every lamp at night
	var q = QuadMesh.new(); q.size = Vector2.ONE * 2.6; var mm = MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.mesh = q; L = L.filter(func(e): return e[4] > 0); mm.instance_count = L.size()
	for i in L.size(): mm.set_instance_transform(i, Transform3D(Basis(), Vector3(L[i][0], L[i][1], L[i][2])))
	var mt = ShaderMaterial.new(); mt.shader = load("res://glow.gdshader"); glow = MultiMeshInstance3D.new(); glow.multimesh = mm; glow.material_override = mt; glow.visible = false; add_child(glow)
func _night(v):
	nt = v; var m = [dome.material_override, glow.material_override] + ([blades.material_override] if blades else []) + grp.map(func(e): return e[1])
	for e in m: e.set_shader_parameter("nt", v)
	glow.visible = v > 0.02; M.wake = 20
func _blades(gl, q):''')
r('func cmd(d):\n	M.wake = 30\n','''func cmd(d):
	M.wake = 30
	if d.has("night"): nt2 = 1.0 if d.night else 0.0; if d.has("now"): _night(nt2)
''')
r('func _process(dt):\n','func _process(dt):\n	if nt != nt2: _night(move_toward(nt, nt2, dt * 0.7))\n')
i=g.index('	if pos != null: start_at(pos)')
g=g[:i]+'''	for e in grp + ([[null, blades.material_override]] if blades else []): e[1].set_shader_parameter("lp", lps); e[1].set_shader_parameter("ln", lps.size())
'''+g[i:]
open('godot/street.gd','w').write(g)
open('godot/glow.gdshader','w').write('''shader_type spatial; render_mode unshaded, blend_add, depth_draw_never, cull_disabled, ambient_light_disabled;
uniform float nt=0.0; varying vec2 q;
void vertex(){ q=UV*2.0-1.0; vec3 c=(MODEL_MATRIX*vec4(0.0,0.0,0.0,1.0)).xyz; vec3 v=(VIEW_MATRIX*vec4(c,1.0)).xyz; POSITION=PROJECTION_MATRIX*vec4(v+vec3(VERTEX.xy,0.35),1.0); }
void fragment(){ float r=length(q); float g=pow(max(1.0-r,0.0),3.0); ALBEDO=vec3(1.0,0.70,0.36)*g*0.55*nt; }
''')
sub('street.py',[
("for x,z in((-5.9,33),(5.9,20),(-5.9,5),(6.9,-3.6),(-11.6,-26.5),(11.6,-26.5)):   # street lamps\n","LAMPS=[]\nfor x,z in((-5.9,33),(5.9,20),(-5.9,5),(6.9,-3.6),(-11.6,-26.5),(11.6,-26.5)):   # street lamps\n    LAMPS.append([x,3.56,z,1.5,1]);"),
("sol=SOL,floor=FLR","sol=SOL,lamps=LAMPS+[[*spot(h,x_,z_,y_),w_,0] for h,L_ in dict(beach=[(-4.6,6.6,2.7,.8),(0,-6.4,2.7,.8)],vic=[(1.2,6.2,2.5,.75),(0,-6.0,2.6,.7)],craft=[(-1.4,6.4,2.4,.75),(-.6,-6.0,2.5,.7)],villa=[(.7,4.6,2.8,.8),(0,-7.0,2.6,.8)]).items() for x_,z_,y_,w_ in L_],floor=FLR"),
])
w=open('web/index.html').read()
def r(a,b,n=1):
    global w
    assert w.count(a)==n,(w.count(a),a[:60]);w=w.replace(a,b)
r("near(d){scard(d.h)}","near(d){scard(d.h,d.d)},out(d){visit('street','from',JSON.stringify({h:HN,p:[d.x,d.z],yaw:d.yaw}))}")
r("streetready(){send('show');","streetready(d){for(const q of d.h)SD[q.id]=q.doors||[];if(store.get('house.night'))send('st',{night:true,now:1});nbtn();send('show');")
r("let sh='';\nfunction scard(h){sh=h;$('sc').hidden=!h;if(!h)return;$('scn').textContent=sname(h);","let sh='',sd=0;const SD={},nbtn=()=>$('snt').textContent=store.get('house.night')?'Day':'Night';$('snt').onclick=()=>{const n=!store.get('house.night');store.set('house.night',n);nbtn();send('st',{night:n})};\nfunction scard(h,d=0){sh=h;sd=d;$('sc').hidden=!h;if(!h)return;$('scn').textContent=sname(h);const D=(SD[h]||[])[d];$('scg').textContent=D&&d?`Go in to the ${D.n.toLowerCase()}`:'Go inside';")
r("$('scg').onclick=()=>visit(sh,mode==='walk'?'in':'',1)","$('scg').onclick=()=>{const D=(SD[sh]||[])[sd];visit(sh,mode==='walk'?'in':'',D&&!D.f?JSON.stringify(D.i):1)}")
r("$('tst').onclick=()=>visit('street','from',HN);","$('tst').onclick=()=>mode==='walk'?send('out'):visit('street','from',JSON.stringify({h:HN}));")
r("if(trip('in')){const e=RMS.findIndex(r=>r.id===ENT[HN][0]);","const inn=trip('in');if(inn){const E=inn[0]==='['?JSON.parse(inn):ENT[HN],e=RMS.findIndex(r=>r.id===E[0]);")
r("{const[,x,z,yaw]=ENT[HN];send('view'","{const[,x,z,yaw]=E;send('view'")
r("OUTF.includes((RMS[here]||{}).id)","(q=>q&&q.out&&Math.abs(q.lo[1])<1)(RMS[here])")
r("f=(()=>{try{return sessionStorage.getItem('house.from')}catch(e){}})();","f=(()=>{try{const x=sessionStorage.getItem('house.from');return x&&(x[0]==='{'?JSON.parse(x):x)}catch(e){}})();")
open('web/index.html','w').write(w)
