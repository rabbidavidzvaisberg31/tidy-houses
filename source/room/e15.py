import re
def sub(f,pairs):
    s=open(f).read()
    for a,b in pairs:
        assert s.count(a)==1,(f,s.count(a),a[:90]);s=s.replace(a,b)
    open(f,'w').write(s)
# ---- shader globals
s=open('godot/project.godot').read()
if 'd_ins' not in s:
    m='Projection(1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)'
    s=s.rstrip()+''.join('\n%s={\n"type": "%s",\n"value": %s\n}'%q for q in(('d_w','mat4',m),('d_iw','mat4',m),('d_blo','vec3','Vector3(0, 0, 0)'),('d_bhi','vec3','Vector3(0, 0, 0)'),('d_bg','vec3','Vector3(0.914, 0.902, 0.882)'),('d_ins','float','1.0')))+'\n';open('godot/project.godot','w').write(s)
# ---- street.gd: can also stand round a house
s=open('godot/street.gd').read()
s=re.sub(r'load\("res://pane\.gdshader" if g\.m == "pane" else "res://clearp\.gdshader"\)','sh("pane" if g.m == "pane" else "clearp")',s)
s=re.sub(r'load\("res://yardg\.gdshader" if (.*?) else "res://yard\.gdshader"\)',r'sh("yardg" if \1 else "yard")',s)
s=re.sub(r'load\("res://(\w+)\.gdshader"\)',r'sh("\1")',s)
s=s.replace('''func build(m, bytes, lk, pos = null):''','''const CLIP = "vec3 hp_=(INV_VIEW_MATRIX*vec4(VERTEX,1.0)).xyz,ho_=CAMERA_POSITION_WORLD,hq_=hp_-ho_; float hl_=length(hq_); vec3 hs_=hq_/hl_; hs_=mix(vec3(-1.0),vec3(1.0),step(0.0,hs_))*max(abs(hs_),vec3(1e-5)); vec3 ha_=(d_blo+0.04-ho_)/hs_,hb_=(d_bhi-0.04-ho_)/hs_,hn_=min(ha_,hb_),hf_=max(ha_,hb_); float h0_=max(hn_.x,max(hn_.y,hn_.z)),h1_=min(hf_.x,min(hf_.y,hf_.z)); bool hc_=d_ins<0.5&&(h1_<max(h0_,0.0)||hl_<h1_); "
var own = ""; var up = false; var shc = {}; var mine = []; var OX = Transform3D(); var holes = []
func sh(n) -> Shader:   # round a house, the same surfaces are drawn in the house's own frame, and only where the windows let you see out
	if own == "": return load("res://" + n + ".gdshader")
	if shc.has(n): return shc[n]
	var c = load("res://" + n + ".gdshader").code; var i = c.find(";", c.find("shader_type spatial;") + 20) + 1
	c = c.substr(0, i) + "\\nglobal uniform mat4 d_w; global uniform mat4 d_iw; global uniform vec3 d_blo; global uniform vec3 d_bhi; global uniform vec3 d_bg; global uniform float d_ins; " + ("uniform int fn_=0; uniform vec4 fr_[8]; " if n == "street" else "") + c.substr(i)
	c = c.replace("CAMERA_POSITION_WORLD", "((d_w*vec4(CAMERA_POSITION_WORLD,1.0)).xyz)")
	if n == "cast": c = c.replace("(MODEL_MATRIX*", "(d_w*MODEL_MATRIX*").replace("VIEW_MATRIX*vec4(w", "VIEW_MATRIX*d_iw*vec4(w")
	elif n != "glow": c = c.replace("MODEL_MATRIX", "(d_w*MODEL_MATRIX)")
	var j = c.find("void fragment(){") + 16; var k = c.rfind("}"); var ex = "if(kind==3) for(int i=0;i<fn_;i++) if(hp_.x>fr_[i].x&&hp_.x<fr_[i].z&&hp_.z>fr_[i].y&&hp_.z<fr_[i].w) hc_=true; " if n == "street" else ""
	c = c.substr(0, j) + CLIP + (ex + "if(hc_) discard; " + c.substr(j) if n != "streetsky" else c.substr(j, k - j) + " if(hc_) ALBEDO=d_bg; }")
	var s = Shader.new(); s.code = c; shc[n] = s; return s
func loc(t: Transform3D) -> Transform3D: return OX * t   # from the scene into the street's own frame
func relook(l):   # the house you are in has new colors outside
	look[own].merge(l, true)
	for q in mine:
		var g = q[1]
		if g.k == "": continue
		if g.t == "plane": _finish(q[2], look[own].get(g.k, FIXED.get(g.k, ["paint", "#f1efe9"])))
		else: var f = look[own].get(g.k, ["paint", "#f1efe9"]); var tc = Color(f[1] if f[1] != null else "#b08a6a").srgb_to_linear(); q[2].set_shader_parameter("col", Vector3(tc.r, tc.g, tc.b) * 0.92)
func follow(vm):
	dome.position = OX * M.cam.global_position; var e = vm == "ext"
	if mine.size() and mine[0][0].visible != e: for q in mine: q[0].visible = e
func build(m, bytes, lk, pos = null, hood = ""):
	var t0 = Time.get_ticks_msec(); own = hood''')
s=s.replace('H = R.houses; sol = R.sol;','''H = R.houses
	if own != "":
		visible = false; set_process(false)
		for h in H: if h.id == own: OX = Transform3D(Basis(Vector3.UP, h.a), Vector3(h.x, h.y, h.z))
		transform = OX.affine_inverse(); RenderingServer.global_shader_parameter_set("d_w", Projection(OX)); RenderingServer.global_shader_parameter_set("d_iw", Projection(transform))
		for q in M.RM: if q.lo.y < -0.6 and holes.size() < 8: holes.append(Vector4(q.lo.x, q.lo.z, q.hi.x, q.hi.z))
	sol = R.sol;''')
s=s.replace('''			P[i] = lo + Vector3(b.decode_u16(p),''','''			if own != "" and i & 1023 == 1023 and Time.get_ticks_msec() - t0 > 7: await get_tree().process_frame; t0 = Time.get_ticks_msec()   # a little at a time, so the house stays lively
			P[i] = lo + Vector3(b.decode_u16(p),''')
s=s.replace('''add_child(mi); grp.append([g.h, mt]);''','''add_child(mi); grp.append([g.h, mt]); if own != "" and g.h == own: mine.append([mi, g, mt]); mi.visible = false
		if holes.size() and g.t == "ground": mt.set_shader_parameter("fn_", holes.size()); mt.set_shader_parameter("fr_", holes)
		''')
s=s.replace('if R.has("gmask"): _blades','if R.has("gmask") and own == "": _blades')
s=s.replace('''	b = PackedByteArray(); cam.far = 400;''','''	if own != "":
		b = PackedByteArray(); yd.set_process(false)
		for e in grp: e[1].set_shader_parameter("lp", lps); e[1].set_shader_parameter("ln", lps.size())
		visible = true; up = true; M.hood_up(); M.emit("hoodready", {"h": H, "park": R.get("park", [])}); return
	b = PackedByteArray(); cam.far = 400;''')
open('godot/street.gd','w').write(s)
s=open('godot/yard.gd').read();s=re.sub(r'load\("res://(cast|none)\.gdshader"\)',r'S.sh("\1")',s)
s=s.replace('var g = e.n.global_transform; var r = hs[e.h]','var g = S.loc(e.n.global_transform); var r = hs[e.h]').replace('var g = e.n.global_transform; var w = hs[e.h].a','var g = S.loc(e.n.global_transform); var w = hs[e.h].a').replace('var q = e.n.global_transform * M.LAMPS[e.id][0]; L.append','var q = S.loc(e.n.global_transform) * M.LAMPS[e.id][0]; L.append')
assert s.count('S.loc(')==3;open('godot/yard.gd','w').write(s)
sub('godot/main.gd',[
('var strt = null   #','var hood = null   # the street again, standing round the house you are in\nvar strt = null   #'),
('		"st": if strt: strt.cmd(d)','''		"hood":
			if d.has("b"): hood = Node3D.new(); hood.set_script(load("res://street.gd")); add_child(hood); hood.build(self, buf(d.b), d.look, null, d.h)
			elif hood: hood.cmd(d)
		"st": if strt: strt.cmd(d)'''),
('	if strt and strt.yd: strt.yd.got(d.id)','	if strt and strt.yd: strt.yd.got(d.id)\n	if hood and hood.yd: hood.yd.got(d.id)'),
('func _paint_ext(ry):','''func hood_up():   # the painted backdrop makes way for the real street
	sky.visible = false; cam.far = 400; seen_key = ""; _shell_look(); _light()
func _paint_ext(ry):'''),
('	_see()\n	var a = Vector2(sky','	_see()\n	if hood and hood.up: hood.follow(vm); cam.near = 0.2 if vm in ["ext", "over"] else 0.05\n	var a = Vector2(sky'),
('	if key == seen_key and sm_dirty == 0: return\n','''	if hood and hood.up:
		var gs = RenderingServer; gs.global_shader_parameter_set("d_ins", 1.0 if inside or vm in ["walk", "ext"] or (q0.out != null and vm != "over") or (vm == "over" and absf(q0.lo.y) < 0.6) else 0.0); gs.global_shader_parameter_set("d_blo", q0.lo); gs.global_shader_parameter_set("d_bhi", q0.hi)
	if key == seen_key and sm_dirty == 0: return
'''),
('			if e.m in ["cap", "pane"]: e.n.visible = vm == "ext" and e.m == "pane"\n','			if e.m in ["cap", "pane"]: e.n.visible = vm == "ext" and e.m == "pane" and not (hood and hood.up)\n			if vm == "ext" and hood and hood.up: e.n.layers = 16\n'),
('* pow(g, 0.6); env.background','* pow(g, 0.6)\n	if hood and hood.up: hood._light(day); var bg = env.background_color; RenderingServer.global_shader_parameter_set("d_bg", Vector3(bg.r, bg.g, bg.b))\n	if 0: env.background') if 0 else ('	for m in sunmats: m.set_shader_parameter("sunm", sm)\n','	for m in sunmats: m.set_shader_parameter("sunm", sm)\n	if hood and hood.up: hood._light(day); RenderingServer.global_shader_parameter_set("d_bg", Vector3(0.914, 0.902, 0.882) * pow(clampf(v[1].x, 0.12, 1.0), 0.6))\n'),
('	wake = 30\n# ---------- things in the room','	if hood and hood.up:\n		var o = {}\n		for k in surf: if str(k).begins_with("ext.") or RM.any(func(q): return q.out != null and str(k).begins_with(q.id + ".")): o[k] = surf[k]\n		hood.relook(o)\n	wake = 30\n# ---------- things in the room'),
('gd = clampf(gd * k, 11.0, 44.0)\n','gd = clampf(gd * k, 11.0, 90.0 if hood and hood.up else 44.0)\n'),
('		if brush != null: _paint_ext(ry)\n		return','		if brush != null: _paint_ext(ry)\n		elif hood and hood.up: emit("nbr", {"h": hood._house(sp)})\n		return'),
('gy = 0.42; gp = 0.13;','gy = 0.42; gp = 0.24 if hood and hood.up else 0.13;'),
])
s=open('godot/street.gd').read()
a='	var o = cam.project_ray_origin(p); var d = cam.project_ray_normal(p); var best = 1e9; var r = ""';assert s.count(a)==1
s=s.replace(a,'	var o = OX * cam.project_ray_origin(p); var d = OX.basis * cam.project_ray_normal(p); var best = 1e9; var r = ""');open('godot/street.gd','w').write(s)
# ---- page
s=open('web/index.html').read()
a=s.index('async function street(){');b=s.index('\n',a);f=s[a:b]
i=f.index("const L=['beach'");j=f.index("let n=0;const all")
body=f[i:j]
f2="/* the four houses as they were left: colors outside, and what those need */\nasync function looks(){YDEF=await(await get('yards.json')).json();"+body+"return{look,want}}\n"+f[:i].replace("YDEF=await(await get('yards.json')).json();",'')+"const{look,want}=await looks();"+f[j:]
s=s[:a]+f2+s[b:]
s=s.replace("async function parked(hs){const Y={};for(const h of hs)if(SR[h.id])Y[h.id]=yrows(h.id);","async function parked(hs,to='st'){const Y={};for(const h of hs)if(SR[h.id])Y[h.id]=yrows(h.id,to==='hood'&&h.id===HN);")
s=s.replace("send('st',{things:PARK,yards:Y})}","send(to,{things:PARK,yards:Y})}\n/* the real street stands round the house you are in */\nasync function hood(){try{const{look,want}=await looks();await Promise.all(['sky2',...want].map(t=>tex(t)));const b=await inflate('h_street.bin');send('hood',{b:put(b),look,h:HN})}catch(e){console.error(e)}}")
s=s.replace("const yrows=h=>{const D=(SR[h].i).filter(r=>{","const yrows=(h,bare)=>{const D=bare?[]:(SR[h].i).filter(r=>{")
s=s.replace(" ystate(d){"," hoodready(d){PARK=d.park||[];for(const q of d.h){OUT[q.id]=q.out||[];GYD[q.id]=q.y}parked(d.h,'hood').then(()=>window.HOOD=1)},nbr(d){scard(d.h===HN?'':d.h)},\n ystate(d){",1)
s=s.replace("window.READY=1};$('lm').textContent='Bringing in","window.READY=1;if(!TH&&HO.n!=='Test room')setTimeout(hood,600)};$('lm').textContent='Bringing in",1)
assert s.count('setTimeout(hood')==1
s=s.replace("$('scy').hidden=s||mode==='walk'","$('scy').hidden=s||!SX||mode==='walk'")
s=s.replace("$('scx').onclick=()=>{scard('');if(mode!=='walk')send","$('scx').onclick=()=>{scard('');if(SX&&mode!=='walk')send")
# menus on a computer
css="""@media(hover:hover) and (pointer:fine){#chips,#row,#pt .x,.sw,#sizes,#mcl,#lvs{scrollbar-width:thin;scrollbar-color:#b9b2a7 transparent}#row{flex-wrap:wrap;overflow:hidden auto;max-height:236px;align-content:start;row-gap:10px;justify-content:center}#row button:hover img,#chips button:hover{background:#e9e4da}#chips button[aria-pressed=true]:hover{background:var(--ink)}}
@media(hover:hover) and (pointer:fine) and (min-height:640px){#chips{flex-wrap:wrap;gap:2px;justify-content:center;max-height:104px;overflow:hidden auto}#chips button{min-height:30px;padding:0 10px;font-size:14px}}
@media(hover:hover) and (pointer:fine) and (max-height:900px){#row{max-height:150px}}@media(hover:hover) and (pointer:fine) and (max-height:640px){#row{max-height:104px}}
</style>"""
assert s.count('</style>')==1;s=s.replace('</style>',css)
s=s.replace("document.addEventListener('gesturestart'","/* a mouse wheel moves any strip that runs past the edge */\ndocument.addEventListener('wheel',e=>{if(e.ctrlKey)return;for(let n=e.target;n&&n.nodeType===1&&n.id!=='canvas'&&n!==document.body;n=n.parentElement){const v=n.scrollHeight>n.clientHeight+2&&/auto|scroll/.test(getComputedStyle(n).overflowY);if(v)return;if(n.scrollWidth>n.clientWidth+2&&/auto|scroll/.test(getComputedStyle(n).overflowX)){if(Math.abs(e.deltaY)>Math.abs(e.deltaX)){n.scrollLeft+=e.deltaY*(e.deltaMode===1?24:1);e.preventDefault()}return}}},{passive:false});\ndocument.addEventListener('gesturestart'",1)
open('web/index.html','w').write(s)
