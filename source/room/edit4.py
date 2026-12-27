import re
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:110]);s=s.replace(a,b)
    open(p,'w').write(s)
def fn(s,name,new):   # swap a whole function
    m=re.search(r'^func '+name+r'\(.*?(?=^(?:func|const|var|# -----)|\Z)',s,re.S|re.M);assert m,name;return s[:m.start()]+new.strip('\n')+'\n'+s[m.end():]
# ---- shaders
ed('godot/common.gdshaderinc',[("uniform vec3 rsize; uniform vec3 gdim; uniform vec3 c0;","uniform vec3 gdim; uniform int rn=1; uniform vec3 rlo[10]; uniform vec3 rsz[10]; uniform vec3 rc0[10]; uniform vec3 rla[10]; uniform int rfix=-1; uniform vec3 smk=vec3(0.0024,0.0011,0.0); varying flat int rm;"),
(" uniform vec3 lampa=vec3(0.0);"," uniform int lrm[8];"),
("vec3 lin(vec3 c)","int froom(vec3 p){ if(rfix>=0) return rfix; int b=0; float d=1e9; for(int i=0;i<rn;i++){ vec3 q=max(max(rlo[i]-p,p-rlo[i]-rsz[i]),vec3(0.0)); float e=dot(q.xz,q.xz); if(e<d-1e-5){ d=e; b=i; } } return b; }\nvec3 lin(vec3 c)"),
("vec3 q=clamp((p+vec3(rsize.x*0.5,0.0,rsize.z*0.5))/rsize,0.5/gdim,1.0-0.5/gdim);","vec3 q=clamp((p-rlo[rm])/rsz[rm],0.5/gdim,1.0-0.5/gdim); q.x=(q.x+float(rm))/float(rn);"),
("return lampa+dayc","return rla[rm]+dayc"),("r.zw-0.6))/vec2(512.0,320.0)","r.zw-0.6)+vec2(0.0,320.0*float(rm)))/vec2(512.0,320.0*float(rn))"),("min(c,vec3(1.2))*lampa","min(c,vec3(1.2))*rla[rm]"),
("vec3 h=vec3(rsize.x*0.5,rsize.y,rsize.z*0.5); vec3 lo=vec3(-h.x,0.0,-h.z);","vec3 lo=rlo[rm]; vec3 h=lo+rsz[rm];"),("0.0)-c0);","0.0)-rc0[rm]);"),
("float z=s.z-0.0011*bk;","float z=s.z-smk.y*bk;"),("/10.0)*0.0024;","/10.0)*smk.x;"),
("float lshadow(int i, vec3 p, vec2 fc){","float lshadow(int i, vec3 p, vec2 fc){ float own=lrm[i]==rm?1.0:0.0;"),("if(z<0.02) return 1.0;","if(z<0.02) return own;"),("if(k<=0.0) return 1.0;","if(k<=0.0) return own;"),("mix(1.0,o/6.0,k)","mix(own,o/6.0,k)"),
("if(k*lcol[i].r<0.004) continue; if(i<4)","if(k*lcol[i].r<0.004||(i>3&&lrm[i]!=rm)) continue; if(i<4)")])
for f in('item','leaf'):ed(f'godot/{f}.gdshader',[("lp=VERTEX; }","lp=VERTEX; rm=froom(MODEL_MATRIX[3].xyz); }")])
ed('godot/clear.gdshader',[("wn=mat3(MODEL_MATRIX)*NORMAL; }","wn=mat3(MODEL_MATRIX)*NORMAL; rm=froom(MODEL_MATRIX[3].xyz); }")])
ed('godot/shell.gdshader',[("wn=NORMAL; }","wn=NORMAL; rm=rfix; }"),("+lampa;","+rla[rm];"),("wood?0.9:0.35","kspec"),("uniform bool wood=false;","uniform bool wood=false; uniform float kspec=0.35; uniform float fuzz=0.0;"),("v,irr,0.0,FRAG","v,irr,fuzz,FRAG"),("clamp(q.z*rk,0.30,1.0)","clamp(q.z*rk,0.07,1.0)")])
ed('godot/sky.gdshader',[("uniform vec3 rsize;","uniform vec3 blo; uniform vec3 bhi; uniform bool ins=false;"),("vec3 lo=vec3(-rsize.x*0.5,0.0,-rsize.z*0.5)+0.04; vec3 hi=vec3(rsize.x*0.5,rsize.y,rsize.z*0.5)-0.04;","vec3 lo=blo+0.04; vec3 hi=bhi-0.04;"),("(t1<max(t0,0.0))?bgc:c","(!ins&&t1<max(t0,0.0))?bgc:c")])
open('godot/cap.gdshader','w').write("shader_type spatial; render_mode unshaded, cull_back, ambient_light_disabled;\nuniform vec3 c=vec3(0.60,0.585,0.56); uniform vec3 dayc=vec3(1.0);\nvoid fragment(){ ALBEDO=c*mix(0.35,1.0,clamp(dayc.r*1.2,0.0,1.0)); }\n")
# ---- scene
s=open('godot/main.gd').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r('"mirf": Vector3(0, 0.0998334, 0.9950042)}','"mirf": Vector3(0, 0.0998334, 0.9950042), "mirw": Vector3(0, 0, 1)}\nconst PULL = {"kdraw": [[0.1, 0.43, 0.42, 0.0], [0.43, 0.68, 0.30, 0.0], [0.68, 0.86, 0.18, 0.0]], "kdraw2": [[0.1, 0.43, 0.42, 0.0], [0.43, 0.68, 0.30, 0.0], [0.68, 0.86, 0.18, 0.0]], "vanity": [[0.29, 0.56, 0.28, 0.2], [0.56, 0.82, 0.16, 0.2]], "fridge": [[0.1, 0.64, 0.36, 0.0]]}   # drawers: from, to, how far they slide, only beyond this x')
r('var RS = Vector3(6.4, 2.75, 5.4); var shell = {}; var trim = {};','var RM = []; var HB = AABB(); var SH = []; var cur = 0; var st = []; var inside = false; var surf = {}; var brush = null; var vm = "orbit"; var stick = Vector2(); var goal = null; var stuck = 0.0; var ssz = 9.4; var seen_key = "";')
r('var wallc = Color("#efece6"); var floorn = 0; var low','var low')
r('		"wall": wallc = Color(d.c); _shell_look(); _changed()\n		"floor": floorn = int(d.n); _shell_look(); _changed()\n','''		"brush": brush = d if d.has("f") else null
		"open": _open()
		"walk": _walk(d.on)
		"stick": stick = Vector2(d.x, d.y); goal = null
		"over": _over(d.on)
		"hop": _hop(int(d.r))
		"at": emit("at", _at())
''')
r('or items[k].k','or items[k].k',0)
# models: remember which triangles belong to which part
r('var am = ArrayMesh.new(); var ms = []\n','var am = ArrayMesh.new(); var ms = []; var fc = []; var nf = 0\n')
r('buf(p.C).to_color_array())); ms.append(p.m)','buf(p.C).to_color_array())); ms.append(p.m); nf += am.surface_get_array_index_len(ms.size() - 1) / 3; fc.append(nf)')
r('"tri": tm,','"tri": tm, "fc": fc,')
s=fn(s,'_room','''
func _v(a) -> Vector3: return Vector3(a[0], a[1], a[2])
func _room(d):
	var b = buf(d.b); var hl = b.decode_u32(0); R = JSON.parse_string(b.slice(4, 4 + hl).get_string_from_utf8()); var o = 4 + hl; var raw = []
	for q in R.rooms: RM.append({"id": q.id, "lo": _v(q.lo), "hi": _v(q.hi), "yaw": q.yaw, "dr": []}); st.append(1); HB = AABB(_v(q.lo), _v(q.hi) - _v(q.lo)) if RM.size() == 1 else HB.merge(AABB(_v(q.lo), _v(q.hi) - _v(q.lo)))
	for q in R.doors: RM[int(q.a)].dr.append([int(q.wa), q.p, q.q, q.h, int(q.b)]); RM[int(q.b)].dr.append([int(q.wb), q.p, q.q, q.h, int(q.a)])
	for p in R.parts:
		var v = int(p.v) * 12; var P = b.slice(o, o + v).to_vector3_array(); var N = b.slice(o + v, o + 2 * v).to_vector3_array(); var I = b.slice(o + 2 * v, o + 2 * v + int(p.i) * 4).to_int32_array(); o += 2 * v + int(p.i) * 4
		var am = ArrayMesh.new(); var C = PackedColorArray(); C.resize(P.size()); C.fill(Color.WHITE); var U = PackedVector2Array(); U.resize(P.size()); am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, _arr(P, N, I, U, C)); raw.append([p, am])
	var lms = []
	for p in R.parts:
		if p.m != "plane": lms.append(null); continue
		var n = int(p.lm[0] * p.lm[1]) * 6; lms.append(_half(b.slice(o, o + n), p.lm[0], p.lm[1])); o += n
	var rn = RM.size(); var g = R.grid; var gl = int(g[0] * g[1]) * 6 * rn; var ims: Array[Image] = []
	for i in int(g[2]) * 6: ims.append(_half(b.slice(o, o + gl), g[0] * rn, g[1], true)); o += gl
	var t3 = ImageTexture3D.new(); t3.create(Image.FORMAT_RGBAH, int(g[0]) * rn, int(g[1]), ims.size(), false, ims)
	var at = _half(b.slice(o, o + int(R.atlas[0] * R.atlas[1]) * 6), R.atlas[0], R.atlas[1])
	var ms = 2048 if rn == 1 else 2560
	svp = SubViewport.new(); svp.size = Vector2i(ms, ms); svp.msaa_3d = Viewport.MSAA_DISABLED; svp.render_target_update_mode = SubViewport.UPDATE_ONCE; add_child(svp)
	scam = Camera3D.new(); scam.projection = Camera3D.PROJECTION_ORTHOGONAL; scam.near = 0.1; scam.cull_mask = 2; var e2 = Environment.new(); e2.background_mode = Environment.BG_COLOR; e2.background_color = Color.WHITE; scam.environment = e2; svp.add_child(scam)
	white_env = e2
	get_viewport().disable_3d = not OS.has_feature("editor")
	var lo = PackedVector3Array(); var sz = PackedVector3Array(); var c0 = PackedVector3Array(); var la = PackedVector3Array()
	for a in [lo, sz, c0, la]: a.resize(10)
	for i in rn: lo[i] = RM[i].lo; sz[i] = RM[i].hi - RM[i].lo; c0[i] = _v(R.rooms[i].c0)
	com = {"grid": t3, "atlas": at, "smap": svp.get_texture(), "rn": rn, "rlo": lo, "rsz": sz, "rc0": c0, "rla": la, "gdim": Vector3(g[0], g[1], g[2])}
	for k in raw.size():
		var p = raw[k][0]; var mi = MeshInstance3D.new(); mi.mesh = raw[k][1]; add_child(mi); var e = {"r": int(p.r), "w": int(p.w), "m": p.m, "n": mi}; SH.append(e)
		if p.m != "cap": _depth(mi, null)
		if p.m == "plane":
			var m = ShaderMaterial.new(); m.shader = load("res://shell.gdshader"); _sp(m, {"rfix": int(p.r), "lm": lms[k], "o": _v(p.o), "ua": _v(p.ua), "va": _v(p.va), "sz": Vector2(p.sz[0], p.sz[1])}); mi.material_override = m
		elif p.m == "cap": var m = ShaderMaterial.new(); m.shader = load("res://cap.gdshader"); allm.append(m); mi.material_override = m
		else: var tmt = _mat("white", null).duplicate(); tmt.set_shader_parameter("bk", 0.3); tmt.set_shader_parameter("rfix", int(p.r)); allm.append(tmt); mi.material_override = tmt
	sky = MeshInstance3D.new(); var sp = SphereMesh.new(); sp.radius = 60; sp.height = 120; sky.mesh = sp; var km = ShaderMaterial.new(); km.shader = load("res://sky.gdshader"); km.set_shader_parameter("u0", R.u0)
	if tex.has("sky"): km.set_shader_parameter("t", tex.sky.d)
	sky.material_override = km; add_child(sky); _light()
	_frame(0); yaw = gy; pitch = gp; dist = gd; tgt = gt; _cam(); emit("roomready", {"rooms": R.rooms, "doors": R.doors})
''')
s=fn(s,'_shell_look','''
func _key(r, w) -> String: return "%s.%d" % [RM[r].id, w]
func _shell_look():   # put the chosen finish on every wall, floor and ceiling
	for e in SH:
		if e.m != "plane": continue
		var f = surf.get(_key(e.r, e.w), ["w_wood_deck" if e.w == 6 else "paint", "#f4f3f0"])
		if e.w == 6: f = ["darkpl", null]
		if not mats.has(f[0]) or not tex.has(mats[f[0]].t): f = ["paint", f[1]]
		var d = mats[f[0]]; var m = e.n.material_override; var c = Color(f[1]).srgb_to_linear() if f[1] != null else Color.WHITE; var fl = e.w > 4
		m.set_shader_parameter("td", tex[d.t].d); m.set_shader_parameter("tn", tex[d.t].n); m.set_shader_parameter("rep", d.rep); m.set_shader_parameter("col", Vector3(c.r * d.c[0], c.g * d.c[1], c.b * d.c[2]) * (Vector3(1.5, 1.3, 1.15) if e.w == 6 else Vector3.ONE)); m.set_shader_parameter("wood", fl)
		m.set_shader_parameter("rk", d.r); m.set_shader_parameter("nk", 0.35 if d.t == "wall" else 0.8); m.set_shader_parameter("kspec", d.get("ks", 0.35)); m.set_shader_parameter("fuzz", d.fab * 0.6)
	wake = 30
''')
# rooms and positions
r('"wl": -1, "on": LAMPS.has(id)}; items[u] = it','"wl": -1, "on": LAMPS.has(id), "r": cur, "f": {}}; items[u] = it')
r('_mat(nm, it.t if main or (it.id == "bed" and nm in ["linen", "velvet"]) else null, it.on)','_mat(it.f[nm][0] if it.f.has(nm) and not nm.begins_with("@") else nm, it.f[nm][1] if it.f.has(nm) else it.t if main or (it.id in ["bed", "bedt"] and nm in ["linen", "velvet"]) else null, it.on)')
r('for m in ["linen", "velvet",','for m in ["front", "linen", "velvet",');r('"white", "shade"]: if m in ms','"white", "shade", "oak"]: if m in ms')
r('func _hit(o, d, skip = [], far = 60.0):','func _hit(o, d, skip = [], far = 60.0, eye = true):');r('if not it.n.visible or not assets','if it.has("wait") or (eye and not it.n.visible) or not assets')
r('p.y + 0.01); return h if','p.y + 0.01, false); return h if')
s=fn(s,'_walls','''
func _near(p: Vector3) -> int:   # the room a spot belongs to
	var b = 0; var d = 1e9
	for i in RM.size():
		var q = Vector2(maxf(maxf(RM[i].lo.x - p.x, p.x - RM[i].hi.x), 0.0), maxf(maxf(RM[i].lo.z - p.z, p.z - RM[i].hi.z), 0.0)).length()
		if q < d - 0.0001: d = q; b = i
	return b
func _hole(i, w, p) -> bool:   # doorways and skylights
	for q in RM[i].dr:
		if q[0] == w: var a = p.x if w in [0, 2] else p.z; if a > q[1] and a < q[2] and p.y < q[3]: return true
	if w == 4: for q in R.sky: if int(q[0]) == i and p.x > q[1] and p.x < q[2] and p.z > q[3] and p.z < q[4]: return true
	return false
func _walls(o, d):   # where a ray meets the house: 0 back 1 left 2 front 3 right 4 ceiling 5 floor, and in which room
	var best = 99.0; var res = {"w": 5, "p": Vector3(RM[cur].lo.x + RM[cur].hi.x, 0, RM[cur].lo.z + RM[cur].hi.z) * 0.5, "r": cur, "n": Vector3.UP, "miss": true}
	for i in RM.size():
		if st[i] != 1: continue
		var l = RM[i].lo; var h = RM[i].hi
		for w in [[0, Vector3(0, 0, 1), l.z], [1, Vector3(1, 0, 0), l.x], [2, Vector3(0, 0, -1), -h.z], [3, Vector3(-1, 0, 0), -h.x], [4, Vector3(0, -1, 0), -h.y], [5, Vector3(0, 1, 0), 0.0]]:
			var dn = d.dot(w[1]); if dn > -0.0001: continue
			var t = (w[2] - o.dot(w[1])) / dn
			if t > 0.0 and t < best:
				var p = o + d * t
				if p.x > l.x - 0.01 and p.x < h.x + 0.01 and p.z > l.z - 0.01 and p.z < h.z + 0.01 and p.y > -0.01 and p.y < h.y + 0.01 and not (R.doors.size() and _hole(i, w[0], p)): best = t; res = {"w": w[0], "p": p, "t": t, "n": w[1], "r": i}
	return res
''')
s=fn(s,'_clamp','''
func _clamp(it, p: Vector3):
	var e = ext(it); var l = RM[it.r].lo; var h = RM[it.r].hi
	for i in [0, 2]:
		var a = l[i] - e.position[i] + 0.017; var b = h[i] - e.end[i] - 0.017
		p[i] = clampf(p[i], a, b) if a < b else (a + b) / 2.0
	p.y = clampf(p.y, 0.0, maxf(0.0, h.y - e.end.y)); return p
''')
r('	it.p = 0; it.wl = -1\n	if it.k == "c":\n		var y = RS.y;','	it.p = 0; it.wl = -1; it.r = w.r; var l = RM[it.r].lo; var hh = RM[it.r].hi\n	if it.k == "c":\n		var y = hh.y;')
r('var q = w.p; var hh = RS * 0.5; var di = [q.z + hh.z, q.x + hh.x, hh.z - q.z, hh.x - q.x];','var q = w.p; var di = [q.z - l.z, q.x - l.x, hh.z - q.z, hh.x - q.x];')
r('on = h.u; p = h.p; var b = items[on];','on = h.u; p = h.p; it.r = items[on].r; var b = items[on];')
r('"Beds", "Electronics"]','"Beds", "Electronics", "Kitchen", "Bathroom"]')
r('var e = ext(it); var p = it.n.position; var h = RS * 0.5\n','var e = ext(it); var p = it.n.position; var l = RM[it.r].lo; var h = RM[it.r].hi\n')
r('p[bx] = -h[bx] - e.position[bx] if it.wl < 2 else h[bx] - e.end[bx]','p[bx] = l[bx] - e.position[bx] if it.wl < 2 else h[bx] - e.end[bx]')
r('p[ax] = clampf(p[ax], minf(-h[ax] - e.position[ax], 0.0), maxf(h[ax] - e.end[ax], 0.0)); p.y = clampf(p.y, -e.position.y, maxf(-e.position.y, RS.y - e.end.y))','var md = (l[ax] + h[ax]) * 0.5; p[ax] = clampf(p[ax], minf(l[ax] - e.position[ax], md), maxf(h[ax] - e.end[ax], md)); p.y = clampf(p.y, -e.position.y, maxf(-e.position.y, h.y - e.end.y))')
r('p = _clamp(it, p); p.y = RS.y - e.end.y','p = _clamp(it, p); p.y = h.y - e.end.y')
r('		if k.wl >= 0: k.wl = it.wl\n','		if k.wl >= 0: k.wl = it.wl\n		k.r = it.r\n')
r('	var it = items.get(sel); if it: it.t = c; _dress(it); _changed()','	var it = items.get(sel); if it: it.t = c; it.f.erase(_main(assets[it.id].mats, it.id)); _dress(it); _changed()')
r('n.p = it.p; n.on = it.on; _place(n)','n.p = it.p; n.on = it.on; n.r = it.r; n.f = it.f.duplicate(true); _place(n)');r('if LAMPS.has(it.id) and assets.has(it.id): _dress(n)','if assets.has(it.id): _dress(n)')
r('c = Vector3(clampf(c.x, -1.9, 1.9), 0, clampf(c.z, -1.2, 1.6)); var us = []; _select(0)','var rr = _near(c); var lo = RM[rr].lo + Vector3.ONE * 1.25; var hi = RM[rr].hi - Vector3.ONE * 1.25; c = Vector3(clampf(c.x, minf(lo.x, hi.x), maxf(lo.x, hi.x)), 0, clampf(c.z, minf(lo.z, hi.z), maxf(lo.z, hi.z))); var us = []; _select(0)')
r('it.n.visible = false; it.yaw = randf() * TAU;','it.r = rr; it.wait = true; it.n.visible = false; it.yaw = randf() * TAU;');r('it.p = top if ys[2] > 0.01 else 0; it.n.visible = true;','it.p = top if ys[2] > 0.01 else 0; it.erase("wait"); it.n.visible = true;')
r('"lamp": LAMPS.has(it.id), "on": it.on})','"lamp": LAMPS.has(it.id), "on": it.on, "open": 2 if it.id.ends_with("_o") else 1 if defs.has(it.id + "_o") else 0})')
r('i.p, i.wl, 1 if i.on else 0])\n	return {"i": o, "w": "#" + wallc.to_html(false), "f": floorn, "l": day.duplicate()}','i.p, i.wl, 1 if i.on else 0, i.f if i.f.size() else null])\n	return {"i": o, "s": surf.duplicate(true), "l": day.duplicate()}')
r('wallc = Color(d.w); floorn = int(d.f); _shell_look();','surf = d.get("s", {}).duplicate(true); _shell_look();')
r('		it.n.position = Vector3(e[3][0], e[3][1], e[3][2])\n','		it.n.position = Vector3(e[3][0], e[3][1], e[3][2]); it.r = _near(it.n.position)\n		if e.size() > 9 and e[9] != null: it.f = e[9]\n')
r('if LAMPS.has(it.id) and assets.has(it.id): _dress(it)\n		_place(it)','if (LAMPS.has(it.id) or it.f.size()) and assets.has(it.id): _dress(it)\n		_place(it)')
r('	sm_dirty = 3\n\n# ---------- fingers','	sm_dirty = 3; seen_key = ""\n\n# ---------- fingers')
# ---- fingers and camera
r('gd = clampf(gd * (0.92 if ev.button_index == MOUSE_BUTTON_WHEEL_UP else 1.087), 0.9, 9.0)','_zoom(0.92 if ev.button_index == MOUSE_BUTTON_WHEEL_UP else 1.087)')
r('if mode == "tap" and not moved: _select(get_meta("hu"))','if mode == "tap" and not moved: _tap(ev.position)')
r('gd = clampf(gd * pinch / maxf(l, 1.0), 0.9, 9.0); var dm','_zoom(pinch / maxf(l, 1.0)); var dm')
r('gt += -cam.global_basis.x * dm.x + Vector3(0, dm.y * 0.5, 0) - f * dm.y * 0.9; gt = Vector3(clampf(gt.x, -2.9, 2.9), clampf(gt.y, 0.3, 2.0), clampf(gt.z, -2.4, 2.4)); pinch = l','''
			if vm != "walk": gt += -cam.global_basis.x * dm.x + Vector3(0, dm.y * 0.5, 0) - f * dm.y * 0.9; gt = Vector3(clampf(gt.x, HB.position.x + 0.3, HB.end.x - 0.3), clampf(gt.y, 0.3, 2.0), clampf(gt.z, HB.position.z + 0.3, HB.end.z - 0.3))
			pinch = l''')
r('				if hu and items.has(hu):\n','				if hu and items.has(hu) and brush == null and vm != "over" and (vm != "walk" or hu == sel):\n')
r('gy -= ev.relative.x * s; gp = clampf(gp + ev.relative.y * s * 0.8, -0.12, 1.25)','gy -= ev.relative.x * s * (-1.0 if vm == "walk" else 1.0); gp = clampf(gp + ev.relative.y * s * (-0.8 if vm == "walk" else 0.8), -0.12 if vm != "walk" else -1.1, 1.35 if vm != "walk" else 1.1)')
r('h = _hit(r[0], r[1], [], w.get("t", 60.0) + 0.3); drag_uid = 0;','h = _hit(r[0], r[1], [], w.get("t", 60.0) + 0.3); drag_uid = 0; goal = null;')
i=s.index('func _cam():');j=s.index('func _vis(mi, v)');s=s[:i]+'''func _zoom(k):
	if vm == "walk": return
	gd = clampf(gd * k, 0.9, 9.0 if RM.size() == 1 else 24.0)
	if vm == "orbit" and gd > 10.5 and k > 1.0: _over(true)
	elif vm == "over" and gd < 9.5 and k < 1.0: vm = "orbit"; emit("mode", {"m": vm})
func _tap(sp):
	var hu = get_meta("hu"); var ry = ray(sp); var w = _walls(ry[0], ry[1])
	if vm == "over": _hop(w.r if not w.has("miss") else cur); return
	if brush != null: _paint(sp); return
	if vm == "walk" and not hu and not sel and w.w == 5 and not w.has("miss"): goal = Vector3(w.p.x, 0, w.p.z); stuck = 0.0; emit("goal", {}); return
	_select(hu)
func _frame(i):   # stand back and look at one room
	var q = RM[i]; var s = q.hi - q.lo; var vz = get_viewport().get_visible_rect().size; var tall = vz.x < vz.y * 0.8; cur = i
	if RM.size() == 1: gy = -0.46; gp = 0.17; gd = 6.0 if tall else 5.6; gt = Vector3(1.0 if tall else 0.45, 0.9, -0.35); return
	gy = q.yaw; gp = 0.24; gt = (q.lo + q.hi) * 0.5; gt.y = 0.95; gd = clampf(maxf(s.x, s.z) * (0.98 if tall else 0.9) + 0.4, 3.6, 6.4)
func _hop(i):
	_select(0); goal = null; stick = Vector2()
	if vm == "over": vm = "orbit"
	if vm == "walk": cur = i; gt = (RM[i].lo + RM[i].hi) * 0.5; gt.y = 1.55; gy = RM[i].yaw; gp = 0.0; gd = 0.02; var f = Vector3(sin(gy), 0, cos(gy)); gt = _step(gt, f * 1.2)
	else: _frame(i)
	yaw = gy; pitch = gp; dist = gd; tgt = gt; seen_key = ""; sm_dirty = 3; wake = 30; emit("mode", {"m": vm}); emit("room", {"r": cur})
func _over(on):   # the whole house from above, roof off
	_select(0); goal = null
	if on: vm = "over"; gt = HB.get_center(); gt.y = 0.5; gy = 0.0; gp = 1.02; var vz = get_viewport().get_visible_rect().size; gd = clampf(HB.size.x * 0.62 / tan(deg_to_rad(33.0)) / clampf(vz.x / vz.y, 0.62, 1.25), 14.0, 24.0)
	else: vm = "orbit"; _frame(cur)
	emit("mode", {"m": vm})
func _walk(on):
	_select(0); goal = null; stick = Vector2()
	if on:
		var c = RM[cur]; var p = Vector3(clampf(cam.position.x, c.lo.x + 0.4, c.hi.x - 0.4), 1.55, clampf(cam.position.z, c.lo.z + 0.4, c.hi.z - 0.4)); vm = "walk"; gt = p; gd = 0.02; gp = 0.05; tgt = cam.position; dist = 0.02; pitch = clampf(pitch, -1.0, 1.0)
	else: vm = "orbit"; var y = gy; _frame(cur); gy = y; tgt = gt; dist = minf(gd, 2.0)
	emit("mode", {"m": vm})
func _free(p) -> bool:   # floor you can walk on: rooms, and the doorways between them
	for q in RM: if p.x > q.lo.x + 0.25 and p.x < q.hi.x - 0.25 and p.z > q.lo.z + 0.25 and p.z < q.hi.z - 0.25: return true
	for q in R.doors:
		var al = p.x if int(q.wa) in [0, 2] else p.z; var ac = p.z if int(q.wa) in [0, 2] else p.x
		if al > q.p + 0.2 and al < q.q - 0.2 and absf(ac - q.at) < 0.4: return true
	return false
func _step(p, v):
	if _free(p + v): return p + v
	for a in [Vector3(v.x, 0, 0), Vector3(0, 0, v.z)]: if a.length() > 0.0001 and _free(p + a): return p + a
	return p
func _stroll(dt):
	var v = Vector3.ZERO; var k = Vector2(float(Input.is_physical_key_pressed(KEY_D) or Input.is_physical_key_pressed(KEY_RIGHT)) - float(Input.is_physical_key_pressed(KEY_A) or Input.is_physical_key_pressed(KEY_LEFT)), float(Input.is_physical_key_pressed(KEY_S) or Input.is_physical_key_pressed(KEY_DOWN)) - float(Input.is_physical_key_pressed(KEY_W) or Input.is_physical_key_pressed(KEY_UP))); var q = stick if stick.length() > 0.05 else k
	if q.length() > 0.05: goal = null; v = (Vector3(cos(yaw), 0, -sin(yaw)) * q.x + Vector3(sin(yaw), 0, cos(yaw)) * q.y).limit_length(1.0) * 2.4 * dt
	elif goal != null:
		var g = goal - gt; g.y = 0
		if g.length() < 0.06 or stuck > 0.35: goal = null; emit("goal", {"done": 1})
		else: v = g.normalized() * minf(2.6 * dt, g.length())
	if v.length() > 0.0: var p = _step(gt, v); stuck = 0.0 if p.distance_to(gt) > v.length() * 0.2 else stuck + dt; gt = p; wake = 30
func _at(): return {"r": cur, "x": (tgt if vm == "walk" else cam.position).x, "z": (tgt if vm == "walk" else cam.position).z, "yaw": yaw, "m": vm}
func _cam():
	var vs = get_viewport().get_visible_rect().size; var asp = vs.x / maxf(vs.y, 1.0); cam.fov = clampf(rad_to_deg(2.0 * atan(tan(deg_to_rad(33.0)) / maxf(asp, 0.62))), 42.0, 74.0)
	var dir = Vector3(sin(yaw) * cos(pitch), sin(pitch), cos(yaw) * cos(pitch)); cam.position = tgt + dir * dist; cam.position.y = clampf(cam.position.y, 0.12, 6.5 if RM.size() == 1 else 22.0); cam.look_at(cam.position - dir if vm == "walk" else tgt); var kk = tan(deg_to_rad(cam.fov * 0.5)); cam.set_frustum(2.0 * kk * cam.near, Vector2(0, -kk * cam.near * low * 0.9), cam.near, cam.far)
	if RM.size() > 1:
		var n = -1
		for i in RM.size(): if tgt.x > RM[i].lo.x and tgt.x < RM[i].hi.x and tgt.z > RM[i].lo.z and tgt.z < RM[i].hi.z: n = i
		if n >= 0 and n != cur and vm != "over": cur = n; emit("room", {"r": cur})
	_see()
	var a = Vector2(sky.position.x, sky.position.z); if a.distance_to(Vector2(cam.position.x, cam.position.z)) > 0.001: sky.position = Vector3(cam.position.x, 0, cam.position.z) * 0.85
func _thru(i, rect, path, out):   # rooms you can see through the open doorways
	out[i] = 1; var T = cam.get_camera_projection() * Projection(cam.global_transform.affine_inverse())
	for q in RM[i].dr:
		if q[4] in path: continue
		var al = q[0] in [0, 2]; var at = [RM[i].lo.z, RM[i].lo.x, RM[i].hi.z, RM[i].hi.x][q[0]]; var lo = Vector2(9, 9); var hi = -lo; var behind = 0
		for c in [[q[1], 0.0], [q[2], 0.0], [q[1], q[3]], [q[2], q[3]]]:
			var v = T * (Vector4(c[0], c[1], at, 1) if al else Vector4(at, c[1], c[0], 1))
			if v.w < 0.02: behind += 1; continue
			var p = Vector2(v.x, v.y) / v.w; lo = lo.min(p); hi = hi.max(p)
		if behind == 4: continue
		if behind: lo = rect.position; hi = rect.end
		var z = Rect2(lo, hi - lo).intersection(rect)
		if z.size.x > 0.0 and z.size.y > 0.0: _thru(q[4], z, path + [q[4]], out)
func _see():
	var c = cam.position; var q0 = RM[cur]; inside = vm != "over" and c.x > q0.lo.x and c.x < q0.hi.x and c.z > q0.lo.z and c.z < q0.hi.z and c.y < q0.hi.y; var n = RM.size(); var now = []; now.resize(n); now.fill(1)
	if n > 1 and vm != "over":
		if inside or vm == "walk":
			now.fill(0); var i0 = cur if inside else _near(c); _thru(i0, Rect2(-1, -1, 2, 2), [i0], now)
		else:
			var b0 = AABB(q0.lo, q0.hi - q0.lo).grow(-0.4); var ps = [b0.get_center()]
			for k in 8: ps.append(b0.get_endpoint(k))
			for i in n:
				if i == cur: continue
				var bx = AABB(RM[i].lo, RM[i].hi - RM[i].lo).grow(0.06)
				for p in ps: if bx.has_point(c) or bx.intersects_segment(c, p): now[i] = 0; break
		for u in items:   # a mirror can show rooms that you are not facing
			if items[u].has("mg") and now[items[u].r] == 1:
				for q in RM[items[u].r].dr:
					if now[q[4]] == 0: now[q[4]] = 2
					for z in RM[q[4]].dr: if now[z[4]] == 0: now[z[4]] = 2
	var hides = [] ; var outs = []
	for i in n:
		var l = RM[i].lo; var h = RM[i].hi; var o = [false, false, false, false, false, false, false, false]
		if not inside and vm != "walk": o[0] = c.z < l.z; o[1] = c.x < l.x; o[2] = c.z > h.z; o[3] = c.x > h.x; o[4] = c.y > h.y
		outs.append(o); hides.append(now[i])
	var key = str(hides) + str(outs) + str(items.size()) + str(inside) + str(cur) + ("w" if sel else "")
	var km = sky.material_override; km.set_shader_parameter("ins", inside or vm == "walk"); km.set_shader_parameter("blo", q0.lo); km.set_shader_parameter("bhi", q0.hi)
	if key == seen_key and sm_dirty == 0: return
	if now != st: st = now; sm_dirty = maxi(sm_dirty, 2)
	seen_key = key
	for e in SH:
		var v = now[e.r]
		if e.m == "cap": e.n.visible = c.y > HB.end.y; continue
		if e.w == 6: e.n.visible = true; continue
		e.n.layers = 16 if v == 2 or (v == 1 and e.m == "trim" and outs[e.r][e.w]) else v
	for u in items:
		var it = items[u]; var v = now[it.r]
		if not it.has("wait"): it.n.visible = v > 0
		if it.has("mi"): it.mi.layers = 16 if v == 2 or (it.wl >= 0 and outs[it.r][it.wl]) or (it.k == "c" and outs[it.r][4]) else 1
		if it.has("mg"): it.mg.layers = 4 if it.mi.layers == 1 else 0
'''+s[s.index('func _process(dt):'):]
r('dist = lerpf(dist, gd, k); tgt = tgt.lerp(gt, k); _cam()','dist = lerpf(dist, gd, k)\n	if vm == "walk": _stroll(dt)\n	tgt = tgt.lerp(gt, k); _cam()')
r('absf(dist - gd) > 0.001: wake = 20','absf(dist - gd) + tgt.distance_to(gt) > 0.001: wake = 20')
r('	for n in shell: shell[n].visible = false\n	for n in trim: trim[n].visible = false\n','	for e in SH: e.n.visible = false\n')
r('for u in items: items[u].n.queue_free()\n	items = {}; var it = _new(d.id, null)','for u in items: items[u].n.queue_free()\n	items = {}; var it = _new(d.id, null)')
r('"lit": lit_n, "view"','"lit": lit_n, "st": st, "cur": cur, "mode": vm, "in": inside, "view"')
r('"id": items[u].id, "x": p.x','"id": items[u].id, "r": items[u].r, "x": p.x')
# ---- light
r('var c = Vector3(0, 1.2, 0)\n	scam.look_at_from_position(c + sd * 10.0, c); var fit = Transform3D(Basis(Vector3(1.0 / 9.4, 0, 0), Vector3(0, -1.0 / 9.4, 0), Vector3(0, 0, -1.0 / 20.0)), Vector3(0.5, 0.5, 0))','''var c = HB.get_center(); c.y = 1.2; var one = RM.size() == 1; var far = 20.0 if one else 32.0
	scam.look_at_from_position(c + sd * far * 0.5, c); ssz = 9.4
	if not one:
		var ex2 = 0.0; var B = HB.grow(0.3)
		for k in 8: var q = scam.global_transform.affine_inverse() * B.get_endpoint(k); ex2 = maxf(ex2, maxf(absf(q.x), absf(q.y)))
		ssz = ex2 * 2.0
	scam.size = ssz; scam.far = far; var fit = Transform3D(Basis(Vector3(1.0 / ssz, 0, 0), Vector3(0, -1.0 / ssz, 0), Vector3(0, 0, -1.0 / far)), Vector3(0.5, 0.5, 0))''')
r('"sund": sd,','"sund": sd, "smk": Vector3(0.0024 * 9.4 / ssz, 0.022 / far * (1.0 if one else 1.3), 0),')
r('''	if L.is_empty() and lit_n == 0: return
	L.sort_custom(func(a, b): return LAMPS[a.id][2]''','''	if L.is_empty() and lit_n == 0: return
	var all = L.duplicate(); var pr = func(a): return LAMPS[a.id][2] + (20.0 if a.r == cur else 10.0 if st[a.r] == 1 else 0.0)
	L.sort_custom(func(a, b): return pr.call(a) > pr.call(b) or (pr.call(a) == pr.call(b) and a.u < b.u)); L = L.slice(0, 8); lit_n = L.size()
	#''')
r('for u in items: if items[u].on and items[u].has("mi") and items[u].n.visible: L.append','for u in items: if items[u].on and items[u].has("mi") and not items[u].has("wait"): L.append')
r('var amb = Vector3.ZERO; var o = {"ln": lit_n}','var amb = PackedVector3Array(); amb.resize(10); var rms = PackedInt32Array(); rms.resize(8); var o = {"ln": lit_n}\n	for it in all:   # soft light that fills the room, with a little for the rooms next door\n		var c = (Vector3(1.0, 0.52, 0.2) if LAMPS[it.id][2] < 0.3 else Vector3(1.0, 0.78, 0.56)) * LAMPS[it.id][2] * day.k * (0.07 if it in L else 0.2); amb[it.r] += c\n		for q in RM[it.r].dr: amb[q[4]] += c * 0.16')
r('dir[i] = dd; amb += c * 0.045\n','dir[i] = dd; rms[i] = it.r\n')
r('"lup": up, "lampa": amb})','"lup": up, "rla": amb, "lrm": rms})')
r('		if not LAMPS.has(it.id) or (not d.has("all") and u != sel): continue','		if not LAMPS.has(it.id) or (not d.has("all") and u != sel): continue')
# ---- hanging rails, coats
r('const PEGS = {','const RAILS = ["rail", "wardr", "wardr_o", "closet"]\nconst PEGS = {"wardr": [[Vector3(-0.4, 1.79, 0), Vector3(-0.27, 1.79, 0), Vector3(-0.14, 1.79, 0), Vector3(0, 1.79, 0), Vector3(0.13, 1.79, 0), Vector3(0.26, 1.79, 0), Vector3(0.39, 1.79, 0)], -9.0], "wardr_o": [[Vector3(-0.4, 1.79, 0), Vector3(-0.27, 1.79, 0), Vector3(-0.14, 1.79, 0), Vector3(0, 1.79, 0), Vector3(0.13, 1.79, 0), Vector3(0.26, 1.79, 0), Vector3(0.39, 1.79, 0)], -9.0],\n	"closet": [[Vector3(-0.78, 1.71, 0), Vector3(-0.67, 1.71, 0), Vector3(-0.56, 1.71, 0), Vector3(-0.45, 1.71, 0), Vector3(-0.36, 1.71, 0), Vector3(0.36, 1.71, 0), Vector3(0.45, 1.71, 0), Vector3(0.56, 1.71, 0), Vector3(0.67, 1.71, 0), Vector3(0.78, 1.71, 0)], -9.0], ')
r('if not it.k in "fh" or not assets.has(it.id)','if not (it.k in "fh" or it.id == "coat") or not assets.has(it.id)')
r('var rail = host.id == "rail";','var rail = host.id in RAILS;');r('if host.id == "rail" else Basis.IDENTITY) * H[0]','if host.id in RAILS else Basis.IDENTITY) * H[0]')
r('it.p = host.u; it.wl = host.wl;','it.p = host.u; it.r = host.r; it.wl = host.wl;')
s+='''
# ---------- paint: any finish on any surface
func _paint(sp):
	var ry = ray(sp); var w = _walls(ry[0], ry[1]); var h = _hit(ry[0], ry[1], [], w.get("t", 60.0) + 0.01); var f = [brush.f, brush.get("c")]
	if h != null:
		var it = items[h.u]; var a = assets[it.id]; var i = 0
		while i < a.fc.size() - 1 and h.f >= a.fc[i]: i += 1
		var nm = a.mats[i]
		if nm == "mirror" or (mats.has(nm) and mats[nm].has("glass")): emit("painted", {"no": "glass"}); return
		var own = nm.begins_with("@")
		if own: f = ["tint", brush.get("c") if brush.get("c") != null else brush.a]
		for u in items:
			var o = items[u]
			if u != it.u and not (brush.all and o.r == it.r and defs[o.id].g == defs[it.id].g and assets.has(o.id) and nm in assets[o.id].mats and not own): continue
			o.f[nm] = f.duplicate(); _dress(o)
		emit("painted", {"photo": own})
	elif not w.has("miss"):
		for k in range(4) if brush.all and w.w < 4 else [w.w]: surf[_key(w.r, k)] = f.duplicate()
		_shell_look(); emit("painted", {})
	else: return
	sm_dirty = 2; _changed()

# ---------- cupboards, drawers and doors that open
func _open():
	var it = items.get(sel)
	if it == null: return
	var was = it.id.ends_with("_o"); var id = it.id.trim_suffix("_o"); var nx = id if was else id + "_o"
	if not defs.has(nx): return
	if PULL.has(id):   # what is in a drawer comes out with it
		var inv = it.n.global_transform.affine_inverse()
		for u in items.keys():
			if items[u].p != it.u: continue
			var lp = inv * items[u].n.global_position
			for q in PULL[id]:
				if lp.y >= q[0] and lp.y < q[1] and absf(lp.x) > q[3]:
					var mv = it.n.global_basis.z * q[2] * (-1.0 if was else 1.0)
					for k in [u] + kids(u): items[k].n.position += mv
					break
	it.id = nx; it.erase("eb")
	if assets.has(nx): _dress(it)
	else:
		if not need.has(nx): need[nx] = []; js_g.need(nx)
		need[nx].append(it.u)
	emit("opened", {"o": not was}); _select(it.u); _changed()
'''
r('"t": t, "lp": h.position}','"t": t, "lp": h.position, "f": int(h.get("face_index", 0))}')
open('godot/main.gd','w').write(s)
# ---- kit: lighter boxes, no bins on the fridge doors, same middle whether open or shut
k=open('kit.py').read()
k=k.replace("from math import pi\n","from math import pi\nimport make as _K\ndef B(m,mat,w,h,d,c,C=(1,1,1),**k):\n    if k.get('r',.006)<=.009:k.setdefault('rs',1);k['seg']=9\n    return _K.B(m,mat,w,h,d,c,C,**k)\n",1)
i=k.index("        if o:\n            for y in(-.4");j=k.index("        bar(d,-s*(W-.05),0,.027");k=k[:i]+k[j:];open('kit.py','w').write(k)
ed('conv.py',[("    for p in src:p['P']=p['P']+sh\n","    if id in KID:sh[0]=0;sh[2]=-lo[2] if kind=='w' else 0\n    for p in src:p['P']=p['P']+sh\n"),("import kit;C+=","import kit;KID={k[0] for k in kit.KIT};C+=")])
