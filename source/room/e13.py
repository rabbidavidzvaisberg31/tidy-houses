import re
from e1h import sub
G='global uniform vec3 d_sun; global uniform vec3 d_amb; global uniform vec3 d_sky; global uniform vec3 d_hz; global uniform vec3 d_out;\n'
p='godot/project.godot';s=open(p).read()
if 'shader_globals' not in s:s+='\n[shader_globals]\n'+''.join('%s={\n"type": "vec3",\n"value": Vector3(%s)\n}\n'%(n,v) for n,v in(('d_sun','1, 1, 1'),('d_amb','1, 1, 1'),('d_sky','1, 1, 1'),('d_hz','0, 0, 0'),('d_out','1, 1, 1')));open(p,'w').write(s)
R={}
for f in('street','yard','yardg','blades','sea','streetsky','pane','clearp','cast','contact'):
    p=f'godot/{f}.gdshader';s=open(p).read();assert 'd_sun' not in s;n0=s
    s=s.replace('vec3(1.0,0.90,0.76)*2.25','vec3(1.0,0.90,0.76)*d_sun*2.25').replace('vec3(0.62,0.78,1.0)*0.95','vec3(0.62,0.78,1.0)*d_amb*0.95').replace('0.31)*0.85','0.31)*d_amb*0.85').replace('0.5)*0.85*l.b','0.5)*d_amb*0.85*l.b')
    s=re.sub(r'clamp\((\w)/\(1\.0\+\1\*0\.45\)',r'clamp(\1*d_out/(1.0+\1*d_out*0.45)',s)
    if f in('street','yard','yardg'):
        i=s.index('vec3 skyc');j=s.index('\n',i);L=s[i:j];assert '*1.9;' in L;s=s[:i]+L.replace('*1.9;','*1.9*d_sky;')+s[j:]
    if f in('pane','clearp'):assert '*1.5' in s;s=s.replace('*1.5*dayc','*1.5*dayc*d_sky').replace('*1.5;','*1.5*d_sky;')
    if f=='street':
        s=s.replace('vec3(0.165,0.285,0.052),smoothstep(0.02,0.09,-d.y));','vec3(0.165,0.285,0.052)*d_sky,smoothstep(0.02,0.09,-d.y))+d_hz*exp(-abs(d.y)*6.0);').replace('0.10*l.r;','0.10*l.r*d_sun;')
    if f in('yard','yardg'):s=s.replace('vec3(1.0,0.92,0.8)*min','vec3(1.0,0.92,0.8)*d_sun*min').replace('vec3(1.0)*min(hs','d_sun*min(hs').replace('vec3(0.9,1.0,1.15)*0.9','vec3(0.9,1.0,1.15)*d_sky*0.9').replace('vec3(0.10,0.105,0.08)*','vec3(0.10,0.105,0.08)*d_amb*').replace('vec3(0.13,0.14,0.10)','vec3(0.13,0.14,0.10)*d_amb')
    if f=='sea':s=s.replace('+vec3(1.0,0.93,0.8)*gl;','+vec3(1.0,0.93,0.8)*d_sun*gl;').replace('smoothstep(60.0,240.0,ds));','smoothstep(60.0,240.0,ds)); c=c*d_sky+d_hz*0.35*smoothstep(30.0,240.0,ds);',1)
    if f=='streetsky':s=s.replace('if(nt>0.0){','c=c*d_sky+d_hz*(below>0.5?0.35:exp(-abs(d.y)*6.0)); if(nt>0.0){',1)
    if f=='cast':s=s.replace('mix(0.52,0.30,nt)','mix(0.52*clamp(d_sun.g*1.2,0.12,1.0),0.30,nt)')
    if s!=n0:
        k=s.index('\n')+1;s=s[:k]+G+s[k:];open(p,'w').write(s)
    print(f,s.count('d_')-10)
sub('godot/street.gd',[('func _night(v):\n','''const HOURS = [[0.0, Vector3(0.80, 0.58, 0.38), Vector3(0.72, 0.70, 0.74), Vector3(0.92, 0.80, 0.74), Vector3(0.40, 0.22, 0.10)], [0.3, Vector3.ONE, Vector3.ONE, Vector3.ONE, Vector3.ZERO], [0.62, Vector3(0.85, 0.42, 0.18), Vector3(0.62, 0.52, 0.50), Vector3(0.80, 0.55, 0.42), Vector3(0.80, 0.30, 0.08)], [0.8, Vector3(0.10, 0.05, 0.05), Vector3(0.28, 0.28, 0.36), Vector3(0.22, 0.22, 0.34), Vector3(0.25, 0.10, 0.10)], [1.0, Vector3.ZERO, Vector3.ONE * 0.15, Vector3.ONE * 0.1, Vector3.ZERO]]   # when, sun, open sky, what the sky shows, glow along the horizon
func _light(d):   # the same sliders as indoors: time of day, brightness, warmth, lamps
	var t = clampf(d.t, 0.0, 1.0); var i = 0
	while i < HOURS.size() - 2 and t > HOURS[i + 1][0]: i += 1
	var a = HOURS[i]; var c = HOURS[i + 1]; var f = clampf((t - a[0]) / (c[0] - a[0]), 0.0, 1.0); var nm = ["", "d_sun", "d_amb", "d_sky", "d_hz"]; var w = float(d.w)
	for k in range(1, 5): RenderingServer.global_shader_parameter_set(nm[k], a[k].lerp(c[k], f))
	RenderingServer.global_shader_parameter_set("d_out", Vector3(1.0 + 0.16 * w, 1.0 + 0.01 * w, 1.0 - 0.26 * w) * pow(2.0, float(d.b) * 1.3)); lampk = float(d.k); nt2 = smoothstep(0.62, 0.94, t); nt = nt2; _night(nt); yd.lamps(true)
func _night(v):
'''),
('var gmats = [];','var gmats = []; var lampk = 1.0;'),
('	if d.has("night"): nt2 = 1.0 if d.night else 0.0\n','	if d.has("light"): _light(d.light)\n	if d.has("night"): nt2 = 1.0 if d.night else 0.0\n')])
sub('godot/yard.gd',[("A = A.slice(0, 24).map(func(q): return q[1]);","A = A.slice(0, 24).map(func(q): return Vector4(q[1].x, q[1].y, q[1].z, q[1].w * S.lampk));"),
('		"lamp": var e = it.get(sel); if e:','''		"lamp" when d.has("all"):
			for u in it: if it[u].h == h and M.LAMPS.has(it[u].id): it[u].on = d.all; _dress(it[u])
			_emit(); _changed()
		"lamp": var e = it.get(sel); if e:''')])
sub('godot/main.gd',[(' or (not d.has("all") and u != sel) or RM[it.r].id in lock: continue',' or (not d.has("all") and u != sel): continue   # a switch works in a locked room too')])
sub('web/index.html',[
('<button class="pill" id="snt">Night</button>',''),('#snt{display:none}.street #snt{display:flex}',''),
('.street #light,',''),('.street #lp2,',''),
("nbtn=()=>$('snt').textContent=store.get('house.night')?'Day':'Night';$('snt').onclick=()=>{const n=!store.get('house.night');store.set('house.night',n);nbtn();send('st',{night:n})};","outl=()=>({t:store.get('house.night')?1:.3,b:0,w:0,k:1,...store.get('house.outlight',{})});"),
("if(store.get('house.night'))send('st',{night:true,now:1});nbtn();","send('st',{light:outl()});"),
("const LT=()=>({t:.3,b:0,w:0,k:1,...(JSON.parse(cur).l||{})}),lampsIn=()=>JSON.parse(cur).i.filter(x=>by[x[1]]&&by[x[1]].g==='Lamps'&&!['fan','fanbl','fanrat'].includes(x[1]));",
 "const LT=()=>SX?outl():({t:.3,b:0,w:0,k:1,...(JSON.parse(cur).l||{})}),isLamp=x=>{const b=by[x[1]]||by[zb[x[1]]];return!!b&&(!!b.l||b.g==='Lamps'&&!['fan','fanbl','fanrat'].includes(b.id))},lampsIn=()=>(SX&&!YD?Object.keys(SR).flatMap(yrows):JSON.parse(cur).i).filter(isLamp),\n setL=v=>{if(!SX)return send('light',v);const{t,b,w,k}=v;store.set('house.outlight',{t,b,w,k});send('st',{light:{t,b,w,k}})},allLamps=on=>{if(!SX||YD)return send('lamp',{all:on});for(const h in SR){const L=yrows(h);YD=h;ysave(L.map(r=>{if(isLamp(r)){r=[...r];r[8]=on?1:0}return r}));YD=''}send('st',{yards:Object.fromEntries(Object.keys(SR).map(h=>[h,yrows(h)]))});lightUI()};"),
("send('light',vals());if(k==='t')","setL(vals());if(k==='t')"),("()=>send('light',{...vals(),done:true})}\n","()=>setL({...vals(),done:true})}\n"),
("send('light',{...v,done:!(v.t===1&&off)});if(v.t===1&&off)send('lamp',{all:true})","setL({...v,done:!(v.t===1&&off)});if(v.t===1&&off)allLamps(true)"),
("send('lamp',{all:!!$('lall').dataset.on})","allLamps(!!$('lall').dataset.on)"),
("tod(.3);send('light',{...vals(),done:true})","tod(.3);setL({...vals(),done:true})"),
("const lp2=on=>{if(on&&brushOn)paint(false);","const lp2=on=>{if(on&&brushOn)paint(false);if(on)scard('');"),
(" ystate(d){if(d.h!==YD)return;"," ystate(d){if(d.h!==YD)return;setTimeout(()=>$('lp2').hidden||lightUI());"),
])
