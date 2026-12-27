from e1h import sub
sub('godot/yard.gd',[('if e: var g = _grip(sel); e.tip = Basis.IDENTITY; if e.wl < 0: e.yaw = roundf(e.yaw / (PI / 2)) * PI / 2; _refoot(e, g); _changed()','if e: var g = _grip(sel); e.tip = Basis.IDENTITY; e.yaw = roundf(e.yaw / (PI / 2)) * PI / 2 if e.wl < 0 else e.yaw; _refoot(e, g); _changed()')])
sub('godot/main.gd',[
('	match str(args[0]):\n		"defs":','	if strt and strt.yd and strt.yd.h != "" and strt.yd.cmd(str(args[0]), d): return\n	match str(args[0]):\n		"defs":'),
('	assets[d.id] = a\n','	assets[d.id] = a\n	if strt and strt.yd: strt.yd.got(d.id)\n'),
])
sub('godot/street.gd',[
('var base = {}\n','var base = {}; var yd = null; var meshes = []; var gmats = []; var lamp_all = []\n'),
('mi.layers = 1; add_child(mi); grp.append([g.h, mt])','mi.layers = 1; add_child(mi); grp.append([g.h, mt]); meshes.append([g.h, g.m, me])\n		if g.t == "ground" and g.m in ["lawn", "bed", "drive", "walk"]: gmats.append(mt)'),
('	if R.has("gmask"): _blades(gl, R.gmask)\n','	if R.has("gmask"): _blades(gl, R.gmask); gmats.append(blades.material_override)\n	lamp_all = lps; yd = Node3D.new(); yd.set_script(load("res://yard.gd")); add_child(yd); yd.setup(self)\n'),
('m.set_shader_parameter("lp", lps); m.set_shader_parameter("ln", lps.size()); m.set_shader_parameter("nt", nt); return m\n','m.set_shader_parameter("lp", lamp_all); m.set_shader_parameter("ln", lamp_all.size()); m.set_shader_parameter("nt", nt); return m\n'),
('func _things(L):','''func _piece(n, id, tint, f, on) -> Array:   # a thing standing outdoors, put together under n; gives back its materials
	var a = M.assets[id]; var ms = []; var mi = MeshInstance3D.new(); mi.mesh = a.mesh; n.add_child(mi); mi.visibility_range_end = clampf(a.sp.length() * 24.0, 14.0, 160.0) if a.sp.length() < 6.0 else 0.0; var mn = M._main(a.mats, id)
	for i in a.mats.size():
		var nm = a.mats[i]; var own = nm.begins_with("@"); var m = _smat(f[nm][0] if f.has(nm) and not own else nm, f[nm][1] if f.has(nm) else tint if nm == mn or (own and not nm.ends_with("!") and mn.begins_with("@")) else null)
		if M.GLOW.has(nm): m.set_shader_parameter("glow", M.GLOW[nm] * 0.6 if on else 0.0)
		mi.set_surface_override_material(i, m); ms.append(m)
	if a.shw != null:
		var s = MeshInstance3D.new(); var pm = PlaneMesh.new(); pm.size = Vector2(a.shw[2], a.shw[3]); s.mesh = pm; var m = ShaderMaterial.new(); m.shader = load("res://contact.gdshader"); m.set_shader_parameter("t", a.sh); m.set_shader_parameter("g", 2.0); m.render_priority = 1; s.material_override = m; s.position = Vector3(a.shw[0] + a.shw[2] / 2, a.lo.y + 0.02, a.shw[1] + a.shw[3] / 2); n.add_child(s); s.visibility_range_end = 60.0
	return ms
func _things(L):'''),
('	var al = lps + more.slice(0, 24 - lps.size())\n	for m in tmat','	var al = lamp_all + more.slice(0, 24 - lamp_all.size())\n	for m in tmat'),
('	glow.visible = v > 0.02; M.wake = 20\n','	yd.night(v); glow.visible = v > 0.02; M.wake = 20\n'),
('	if d.has("night"): nt2','	if d.has("yards"): for h in d.yards: yd.load_rows(h, d.yards[h])\n	if d.has("edit"): _edit(d.edit)\n	if d.has("night"): nt2'),
('	if d.has("walk"):\n','	if d.has("walk"):\n		if yd.h != "": yd.edit("")\n'),
('func pick(id):','''func _edit(id):   # come close to one house and change what stands round it
	for g in grp: g[1].set_shader_parameter("hi", 0.0)
	yd.edit(id)
	if id == "": gd = 34.0; return
	walk = false; goal = null
	for h in H: if h.id == id: gt = Vector3(h.x, 1.2, h.z) + Vector3(sin(h.a), 0, cos(h.a)) * 7.0; gd = 24.0; gp = 0.42; gy = h.a + 0.35
func pick(id):'''),
('"things": things.size(), ','"things": things.size(), "yard": yd.it.size(), "sel": yd.sel, "edit": yd.h, "want": yd.want.size(), "rows": yd.rows(yd.h) if yd.h != "" else [], '),
('	for q in tbox:\n','	for q in tbox + yd.boxes:\n'),
('	var keep = [sol, tbox]; ','	var keep = [sol, tbox, yd.boxes]; '),
('	sol = sol.filter(func(s): return Vector2(s[1] - c.x','	yd.boxes = yd.boxes.filter(func(q): var o = q[0].affine_inverse().origin; return Vector2(o.x - c.x, o.z - c.z).length() < rr + q[2])\n	sol = sol.filter(func(s): return Vector2(s[1] - c.x'),
('	sol = keep[0]; tbox = keep[1]; ','	sol = keep[0]; tbox = keep[1]; yd.boxes = keep[2]; '),
('	if absf(angle_difference(yaw, gy)) + absf(pitch - gp)','	yd.lamps()\n	if walk: yd.walk_gates(gt)\n	if absf(angle_difference(yaw, gy)) + absf(pitch - gp)'),
('	else: cam.position = tgt + dir * dist * tall; cam.look_at(tgt)\n','	else:\n		cam.position = tgt + dir * dist * tall; cam.look_at(tgt)\n		if yd and yd.h != "":   # keep clear of the menu, and above the ground\n			cam.position -= cam.global_basis.y * (M.low * dist * tall * tan(deg_to_rad(cam.fov / 2.0)) * 0.9); cam.position.y = maxf(cam.position.y, 0.35)\n'),
('func input(ev):\n	M.wake = 30\n','func input(ev):\n	M.wake = 30\n	if yd.h != "": yd.input(ev); return\n'),
('		M.emit("labels", {"l": L})\n','		M.emit("labels", {"l": L})\n		if yd.sel: yd._where()\n'),
])
# holes
H='''uniform int hn=0; uniform vec4 ha[12]; uniform vec4 hb[12]; uniform sampler2D hm : filter_linear, repeat_disable;
float hole(vec2 p){ for(int i=0;i<hn;i++){ vec2 d=p-ha[i].xy; if(dot(d,d)>dot(hb[i].xy,hb[i].xy)*0.27) continue; vec2 q=vec2(d.x*ha[i].z-d.y*ha[i].w,d.x*ha[i].w+d.y*ha[i].z)/hb[i].xy+0.5; if(q.x<0.0||q.y<0.0||q.x>1.0||q.y>1.0) continue; if(textureLod(hm,(hb[i].zw+q)/3.0,0.0).r>0.5) return 1.0; } return 0.0; }
'''
s=open('godot/street.gdshader').read();i=s.index('void vertex()');s=s[:i]+H+s[i:]
j=s.index('else if(kind==3){')+len('else if(kind==3){');s=s[:j]+' if(hn>0&&hole(wp.xz)>0.5) discard;'+s[j:];open('godot/street.gdshader','w').write(s)
s=open('godot/blades.gdshader').read();i=s.index('const float W');s=s[:i]+H+s[i:]
s=s.replace('vec3 v=VERTEX-o; up','if(hn>0&&s>0.0) s*=1.0-hole(q); vec3 v=VERTEX-o; up');assert 'hole(q)' in s;open('godot/blades.gdshader','w').write(s)
