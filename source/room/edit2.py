def cut(s,a,b): i=s.index(a);return i,s.index(b,i)
p='godot/main.gd';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
def fn(name,nxt,body):
    global s
    i,j=cut(s,name,nxt);s=s[:i]+body.strip('\n')+'\n'+s[j:]
r('var low = 0.0\n','''var low = 0.0
var allm = []; var sunmats = []; var lit_n = -1; var lsv = []; var day = {"t": 0.3, "b": 0.0, "w": 0.0, "k": 1.0}; var rot = {}; var finger = Vector2(); var blob: Texture2D; var white_env: Environment; var mir_n = 3
# what each camera sees: 1 everything, 2 sun shadows, 4 your eye only, 8 lamp shadows, 16 mirrors only
''')
r('cam.cull_mask = 1;','cam.cull_mask = 5;')
r('sel_q.visible = false; add_child(sel_q)\n','sel_q.visible = false; sel_q.layers = 4; add_child(sel_q)\n	var g = Gradient.new(); g.set_color(0, Color(0.35, 0.35, 0.35)); g.set_color(1, Color.WHITE); g.add_point(0.45, Color(0.6, 0.6, 0.6)); var gt2 = GradientTexture2D.new(); gt2.gradient = g; gt2.width = 64; gt2.height = 64; gt2.fill = GradientTexture2D.FILL_RADIAL; gt2.fill_from = Vector2(0.5, 0.5); gt2.fill_to = Vector2(1.0, 0.5); blob = gt2\n')
r('		"tip": _tip()\n','''		"tip": _tip()
		"rot": _rot(d)
		"straight": _straight()
		"lamp": _lamp(d)
		"light": for k in day: day[k] = float(d.get(k, day[k]))
			_light(); if d.get("done", false): _changed()
''')
r('			_light(); if d.get("done", false): _changed()\n','''			_light()
			if d.get("done", false): _changed()
''')
r('		"light": for k in day: day[k]','		"light":\n			for k in day: day[k]')
r('	for k in com: m.set_shader_parameter(k, com[k])\n','	allm.append(m)\n	for k in com: m.set_shader_parameter(k, com[k])\n')
r('func _mat(name: String, tint):','func _mat(name: String, tint, on = false):')
r('var key = name + "|" + str(tint)\n','var gl = GLOW.get(name, 0.0) if on else 0.0; var key = name + "|" + str(tint) + ("*" if gl > 0.0 else "")\n')
r('"col": tv * (1.0 if tint == null else 1.15)})','"col": tv * (1.0 if tint == null else 1.15), "glow": gl, "gm": Vector4(-0.62, -0.36, 0.2, 0) if name == "@chand0" else Vector4(-9, 9, -1, 0)})')
r('"glow": d.get("glow", 0.0)}','"glow": gl if GLOW.has(name) else d.get("glow", 0.0)}')
r('"levels": L, "shw": d.shw}','"levels": L, "shw": d.shw, "hull": buf(d.hull).to_vector3_array()}')
# room: sun set-up now lives in _light()
i,j=cut(s,'	scam.look_at_from_position(c + sd * 10.0, c)','	com = {"grid"');s=s[:i]+'	white_env = e2\n	get_viewport().disable_3d = not OS.has_feature("editor")\n'+s[j:]
r('"smap": svp.get_texture(), "sunm": Projection(fit * vt), "sund": sd, "sunc": Vector3(R.sunc[0], R.sunc[1], R.sunc[2]),','"smap": svp.get_texture(),')
r('var sd = Vector3(R.sun[0], R.sun[1], R.sun[2]); var c = Vector3(0, 1.2, 0)\n','_sun_basis()\n' if 0 else '\n')
r('sky.material_override = km; add_child(sky); _shell_look();','sky.material_override = km; add_child(sky); _light(); _shell_look();')
r('s.layers = 2; mi.add_child(s)','s.layers = 10; mi.add_child(s)')
r('m.set_shader_parameter("sunm", com.sunm); mcache[key] = m','m.set_shader_parameter("sunm", com.get("sunm", Projection())); mcache[key] = m; sunmats.append(m)')
r('"tip": Basis.IDENTITY, "p": 0, "wl": -1}','"tip": Basis.IDENTITY, "p": 0, "wl": -1, "on": LAMPS.has(id)}')
r('nm in ["linen", "velvet"]) else null))','nm in ["linen", "velvet"]) else null, it.on))')
r('	if solid: it.z = _depth(mi, lf)\n','''	if solid:
		it.z = _depth(mi, lf); if LAMPS.has(it.id): it.z.layers = 2
	if MIRRORS.has(it.id): _glass(it, a)
	if it.on and it.id in ["candle", "candst"]:
		var f = MeshInstance3D.new(); var fm = SphereMesh.new(); fm.radius = 0.0055; fm.height = 0.03; fm.radial_segments = 12; fm.rings = 8; f.mesh = fm; f.position = LAMPS[it.id][0]; f.layers = 1; f.material_override = _mat("glow", null, true); it.n.add_child(f)
''')
r('it.z = _depth(mi, lf); if LAMPS.has(it.id): it.z.layers = 2','it.z = _depth(mi, lf)\n		if LAMPS.has(it.id): it.z.layers = 2')
r('it.n.add_child(q); it.sh = q\n','it.n.add_child(q); it.sh = q\n		var q2 = MeshInstance3D.new(); var pm2 = PlaneMesh.new(); pm2.size = Vector2.ONE; q2.mesh = pm2; var m2 = m.duplicate(); m2.set_shader_parameter("t", blob); q2.material_override = m2; q2.top_level = true; it.n.add_child(q2); it.sh2 = q2\n')
r('	return Transform3D(it.n.basis, Vector3.ZERO) * AABB(a.lo, a.sp)\n','''	if it.get("eb") == it.n.basis and it.get("ea") == it.id: return it.ev
	var b = it.n.basis; var lo = Vector3.ONE * 1e6; var hi = -lo
	for v in a.hull: var q = b * v; lo = lo.min(q); hi = hi.max(q)
	it.eb = b; it.ea = it.id; it.ev = AABB(lo, hi - lo); return it.ev
''')
r('it.sh.visible = it.tip.is_equal_approx(Basis.IDENTITY) and it.wl < 0\n','it.sh.visible = it.tip.is_equal_approx(Basis.IDENTITY) and it.wl < 0; it.sh2.visible = not it.sh.visible and it.wl < 0\n')
# carrying what is on or in a piece
fn('func _drag(sp):','func _end_drag','''
func _drag(sp):
	var it = items.get(drag_uid)
	if it == null: return
	finger = sp; var g = _grip(it); _aim(it, sp + grab); _carry(it, g); _sel_box(); sm_dirty = 2; wake = 30
func _grip(it):   # remember how everything on this piece sits
	var ks = []; var inv = it.n.global_transform.affine_inverse()
	for k in kids(it.u): ks.append([k, inv * items[k].n.global_transform, items[k].yaw])
	return {"y": it.yaw, "ks": ks}
func _carry(it, g):
	for e in g.ks:
		var k = items[e[0]]; k.n.global_transform = (it.n.global_transform * e[1]).orthonormalized(); k.yaw = e[2] + it.yaw - g.y; k.tip = Basis(Vector3.UP, k.yaw).inverse() * k.n.basis
		if k.tip.is_equal_approx(Basis.IDENTITY): k.tip = Basis.IDENTITY
		if k.wl >= 0: k.wl = it.wl
''')
fn('func _turn(a):','func _tint(c):','''
func _turn(a):
	var it = items.get(sel)
	if it == null: return
	var g = _grip(it); var foot = it.n.position.y + ext(it).position.y; var pg = _peg_of(it)
	if it.k == "w" or it.wl >= 0: it.tip = Basis(Vector3(0, 0, 1), -a) * it.tip
	else: it.yaw += a
	_place(it); _fit(it, foot, pg); _carry(it, g); _sel_box(); _changed()
func _fit(it, foot, pg = null):   # after turning: stay on the peg, flat to the wall, up at the ceiling, or resting where it stood
	var e = ext(it); var p = it.n.position; var h = RS * 0.5
	if pg != null: it.n.position = pg[0] - it.n.basis * pg[1]; _off_wall(it, pg[2]); return
	if it.wl >= 0:
		var ax = 0 if it.wl % 2 == 0 else 2; var bx = 2 - ax
		p[bx] = -h[bx] - e.position[bx] if it.wl < 2 else h[bx] - e.end[bx]
		p[ax] = clampf(p[ax], minf(-h[ax] - e.position[ax], 0.0), maxf(h[ax] - e.end[ax], 0.0)); p.y = clampf(p.y, -e.position.y, maxf(-e.position.y, RS.y - e.end.y))
	elif it.k == "c": p = _clamp(it, p); p.y = RS.y - e.end.y
	else: p = _clamp(it, p); p.y = foot - e.position.y
	it.n.position = p
func _snap(b: Basis) -> Basis:   # click into place when nearly square
	var o = []
	for i in 3:
		var v = b[i]; var ax = v.abs().max_axis_index()
		if absf(v[ax]) < 0.9972: return b.orthonormalized()
		var q = Vector3.ZERO; q[ax] = signf(v[ax]); o.append(q)
	return Basis(o[0], o[1], o[2])
func _rot(d):   # the three dials
	var it = items.get(sel)
	if it == null: return
	if d.has("s") or rot.get("u") != sel:
		var f = Basis(Vector3.UP, it.yaw); var cr = cam.global_basis.x; var cz = cam.global_basis.z; var ax = Vector3.UP
		var xr = absf(f.x.dot(cr)) >= absf(f.z.dot(cr)) or it.wl >= 0
		if d.ax == "tip": ax = Vector3(signf(f.x.dot(cr)), 0, 0) if xr else Vector3(0, 0, signf(f.z.dot(cr)))
		elif d.ax == "roll": ax = -(Vector3(0, 0, signf(f.z.dot(cz))) if xr else Vector3(signf(f.x.dot(cz)), 0, 0))
		rot = {"u": sel, "ax": ax, "tip": it.tip, "yaw": it.yaw, "g": _grip(it), "foot": it.n.position.y + ext(it).position.y, "pg": _peg_of(it), "pos": it.n.position}
	var a = float(d.a)
	if d.ax == "spin" and it.wl < 0 and rot.pg == null:
		it.yaw = rot.yaw + a; var q = roundf(it.yaw / (PI / 2)) * PI / 2
		if absf(it.yaw - q) < 0.06: it.yaw = q
	else: it.tip = _snap(Basis(rot.ax, a) * rot.tip)
	it.n.position = rot.pos; _place(it); _fit(it, rot.foot, rot.pg); _carry(it, rot.g); _sel_box(); wake = 30
	if d.has("e"): rot = {}; _changed()
func _straight():
	var it = items.get(sel)
	if it == null: return
	var g = _grip(it); var foot = it.n.position.y + ext(it).position.y; var pg = _peg_of(it)
	if pg != null: it.tip = _hang(it)[0]
	else:
		it.tip = Basis.IDENTITY
		if it.wl < 0: it.yaw = roundf(it.yaw / (PI / 2)) * PI / 2
	_place(it); _fit(it, foot, pg); _carry(it, g); _sel_box(); _changed()
func _tip():
	_rot({"ax": "tip", "a": PI / 2, "s": 1, "e": 1})
''')
r('n.p = it.p; _place(n);','n.p = it.p; n.on = it.on; _place(n); if LAMPS.has(it.id) and assets.has(it.id): _dress(n)\n	')
r('n.on = it.on; _place(n); if LAMPS','n.on = it.on; _place(n)\n	if LAMPS')
r('		if items[k].k in "fh": items[k].wl = -1; _settle(items[k])\n','''		if items[k].k in "fh":
			var q = items[k]
			if q.wl >= 0 or q.has("pre"): q.tip = q.pre[0] if q.has("pre") else Basis.IDENTITY; q.erase("pre"); q.wl = -1; _place(q)
			_settle(q)
''')
r('"t": it.t, "k": it.k})','"t": it.t, "k": it.k, "lamp": LAMPS.has(it.id), "on": it.on})')
r('i.p, i.wl])\n','i.p, i.wl, 1 if i.on else 0])\n')
r('"f": floorn}\n','"f": floorn, "l": day.duplicate()}\n')
r('floorn = int(d.f); _shell_look()\n	for e in d.i:','floorn = int(d.f); _shell_look(); var dl = d.get("l", {"t": 0.3, "b": 0.0, "w": 0.0, "k": 1.0})\n	for k in day: day[k] = float(dl.get(k, day[k]))\n	_light()\n	for e in d.i:')
r('it.p = int(e[6]); var q','it.p = int(e[6]); it.on = LAMPS.has(e[1]) and e.size() > 8 and int(e[8]) == 1; var q')
# _new dresses before _load sets the lamp switch, so dress again
r('		_place(it); if it.has("settle") and assets.has(it.id): _settle(it)\n','		if LAMPS.has(it.id) and assets.has(it.id): _dress(it)\n		_place(it)\n		if it.has("settle") and assets.has(it.id): _settle(it)\n')
r('if it.wl >= 0 and it.k == "h": q.y += e.end.y\n','if it.wl >= 0 and it.k == "h": q.y += e.end.y\n					elif it.wl >= 0 and it.k == "f": q += e.get_center()\n')
r('func _vis(mi, v): mi.layers = 1 if v else 0','func _vis(mi, v): mi.layers = 1 if v else 16')
r('not ((it.wl >= 0 and out[wn[it.wl]]) or (it.k == "c" and out.ceil)))\n','not ((it.wl >= 0 and out[wn[it.wl]]) or (it.k == "c" and out.ceil)))\n		if it.has("mg"): it.mg.layers = 4 if it.mi.layers == 1 else 0\n')
r('	if sm_dirty > 0: sm_dirty -= 1; svp.render_target_update_mode = SubViewport.UPDATE_ONCE\n','''	if sm_dirty > 0:
		sm_dirty -= 1; svp.render_target_update_mode = SubViewport.UPDATE_ONCE; _lamps(); _blobs(); mir_n = 3
	if wake > 0: mir_n = 3
	if mir_n > 0: mir_n -= 1; _mirrors()
''')
r('thumb = true;','thumb = true; cam.cull_mask = 1;')
r('"yaw": items[u].yaw})','"yaw": items[u].yaw, "up": [items[u].n.basis.y.x, items[u].n.basis.y.y, items[u].n.basis.y.z], "low": items[u].n.position.y + ext(items[u]).position.y})')
r('"need": need.size(),','"need": need.size(), "lit": lit_n,')
# ---- placing: pegs first, keep the way it was turned
r('var w = _walls(o, d); it.p = 0; var was = it.wl; it.wl = -1\n','''var w = _walls(o, d); var hung = it.has("pre") or _peg_of(it) != null; var was = it.wl
	if _to_peg(it, sp, skip): return
	if hung:   # taken off a peg: back to how it was before
		if it.has("pre"): it.tip = it.pre[0]; it.yaw = it.pre[1]; it.erase("pre")
		else: it.tip = Basis.IDENTITY
		was = -1
	it.p = 0; it.wl = -1
''')
r('it.tip = Basis.IDENTITY; _place(it); p = _clamp(it, p); p.y = y; it.n.position = p; return','_place(it); p = _clamp(it, p); p.y = y - ext(it).end.y; it.n.position = p; return')
i,j=cut(s,'		it.yaw = WY[w.w]; it.wl = w.w; it.tip','	_place(it)\n	var p: Vector3; var on = 0')
s=s[:i]+'''		if it.k == "h" and was < 0: it.tip = Basis.IDENTITY
		it.yaw = WY[w.w]; it.wl = w.w; _place(it); var p = w.p
		if it.k == "h": p.y -= ext(it).end.y - 0.02
		it.n.position = p; _fit(it, 0.0); return
'''+s[j:]
s=s.replace('const DIR_KINDS = "wfc"\n','''const LAMPS = {   # bulb position, kind of shade (0 bare, 1 solid, 2 fabric), strength, which way it points
	"flamp": [Vector3(0, 1.37, 0), 2.0, 1.5], "arc": [null, 1.0, 2.6], "tlamp": [Vector3(0, 0.34, 0), 2.0, 0.8], "pend": [null, 1.0, 2.6], "globe": [Vector3(0, -0.8, 0), 0.0, 2.0],
	"chand": [Vector3(0, -0.45, 0), 0.0, 2.6], "dlamp": [Vector3(0.013, 0.75, -0.2), 1.0, 1.1, Vector3(0, -0.94, -0.34)], "candle": [Vector3(0, 0.1, 0), 0.0, 0.09], "candst": [Vector3(0, 0.236, 0), 0.0, 0.09]}
const GLOW = {"shade": 0.85, "glow": 3.0, "@globe0": 0.9, "@globe2": 3.0, "@chand1": 3.0, "@chand0": 0.7, "@dlamp1": 3.0}
const MIRRORS = {"mirr": Vector3(0, 0, 1), "mirg": Vector3(0, 0, 1), "mirf": Vector3(0, 0.0998334, 0.9950042)}
# time of day: when, daylight, sun, sky, glow at the horizon, sun height and direction (degrees), how far your eyes adapt
const DAY = [[0.0, Vector3(0.62, 0.57, 0.57), Vector3(0.72, 0.46, 0.25), Vector3(0.92, 0.78, 0.70), Vector3(0.45, 0.25, 0.12), 13.0, 60.0, 1.08], [0.3, Vector3.ONE, Vector3.ONE, Vector3.ONE, Vector3.ZERO, 31.51, 46.8, 1.0],
	[0.62, Vector3(0.56, 0.43, 0.37), Vector3(0.72, 0.32, 0.12), Vector3(0.80, 0.52, 0.38), Vector3(0.95, 0.36, 0.10), 10.0, 32.0, 1.15], [0.8, Vector3(0.11, 0.13, 0.22), Vector3.ZERO, Vector3(0.13, 0.17, 0.33), Vector3(0.22, 0.09, 0.09), 5.0, 28.0, 1.5], [1.0, Vector3(0.02, 0.027, 0.052), Vector3.ZERO, Vector3(0.010, 0.016, 0.042), Vector3.ZERO, 5.0, 28.0, 1.7]]
''')
s+='''
# ---------- light: time of day, lamps
func _light():
	var t = clampf(day.t, 0.0, 1.0); var i = 0
	while i < DAY.size() - 2 and t > DAY[i + 1][0]: i += 1
	var a = DAY[i]; var b = DAY[i + 1]; var f = clampf((t - a[0]) / (b[0] - a[0]), 0.0, 1.0); var v = []
	for k in 8: v.append(lerp(a[k], b[k], f))
	var el = deg_to_rad(v[5]); var az = deg_to_rad(v[6]); var sd = Vector3(-sin(az) * cos(el), sin(el), -cos(az) * cos(el)); var c = Vector3(0, 1.2, 0)
	scam.look_at_from_position(c + sd * 10.0, c); var fit = Transform3D(Basis(Vector3(1.0 / 9.4, 0, 0), Vector3(0, -1.0 / 9.4, 0), Vector3(0, 0, -1.0 / 20.0)), Vector3(0.5, 0.5, 0))
	var sm = Projection(fit * scam.global_transform.affine_inverse()); var ex = pow(2.0, day.b * 1.3)
	_push({"sunm": sm, "sund": sd, "sunc": Vector3(R.sunc[0], R.sunc[1], R.sunc[2]) * v[2], "dayc": v[1], "expo": 0.43 * v[7] * ex, "wb": Vector3(1.0 + 0.16 * day.w, 1.0 + 0.01 * day.w, 1.0 - 0.26 * day.w)})
	for m in sunmats: m.set_shader_parameter("sunm", sm)
	var g = clampf(v[1].x, 0.12, 1.0); var km = sky.material_override; km.set_shader_parameter("skc", v[3] * pow(ex, 0.6)); km.set_shader_parameter("hzc", v[4]); km.set_shader_parameter("bgc", Vector3(0.914, 0.902, 0.882) * pow(g, 0.6)); env.background_color = Color(0.914, 0.902, 0.882) * pow(g, 0.6)
	sm_dirty = 3; wake = 30
func _push(d):
	for k in d: com[k] = d[k]
	for m in allm: for k in d: m.set_shader_parameter(k, d[k])
func _bulb(it):
	var l = LAMPS[it.id]
	if l[0] != null: return l[0]
	var a = assets[it.id]
	if not a.has("bulb"): var i = a.mats.find("glow"); var bb = AABB(); var P = a.mesh.surface_get_arrays(i)[Mesh.ARRAY_VERTEX]; bb.position = P[0]; bb = _around(P); a.bulb = bb.get_center() - Vector3(0, bb.size.y * 0.5, 0)
	return a.bulb
func _around(P) -> AABB:
	var b = AABB(P[0], Vector3.ZERO)
	for v in P: b = b.expand(v)
	return b
func _lamps():
	var L = []
	for u in items: if items[u].on and items[u].has("mi") and items[u].n.visible: L.append(items[u])
	if L.is_empty() and lit_n == 0: return
	L.sort_custom(func(a, b): return LAMPS[a.id][2] > LAMPS[b.id][2] or (LAMPS[a.id][2] == LAMPS[b.id][2] and a.u < b.u)); L = L.slice(0, 8); lit_n = L.size()
	var pos = PackedVector4Array(); var col = PackedVector3Array(); var dir = PackedVector3Array(); var rt = PackedVector3Array(); var up = PackedVector3Array(); pos.resize(8); col.resize(8); dir.resize(8); rt.resize(4); up.resize(4); var amb = Vector3.ZERO; var o = {"ln": lit_n}
	for i in lit_n:
		var it = L[i]; var l = LAMPS[it.id]; var p = it.n.global_transform * _bulb(it); var dd = (it.n.global_basis * (l[3] if l.size() > 3 else Vector3.DOWN)).normalized(); var small = l[2] < 0.3
		var c = (Vector3(1.0, 0.52, 0.2) if small else Vector3(1.0, 0.73, 0.45)) * l[2] * day.k * 2.6; pos[i] = Vector4(p.x, p.y, p.z, l[1]); col[i] = c; dir[i] = dd; amb += c * 0.062
		if i > 3: continue
		if small: o["ls%d" % i] = null; continue
		if lsv.size() <= i:
			var vp = SubViewport.new(); vp.size = Vector2i(768, 768); vp.render_target_update_mode = SubViewport.UPDATE_DISABLED; add_child(vp); var lc = Camera3D.new(); lc.fov = 130; lc.near = 0.02; lc.far = 12.0; lc.cull_mask = 8; lc.environment = white_env; vp.add_child(lc); lsv.append([vp, lc])
		var q = lsv[i]; q[1].look_at_from_position(p, p + dd, Vector3.FORWARD if absf(dd.y) > 0.9 else Vector3.UP); rt[i] = q[1].global_basis.x; up[i] = q[1].global_basis.y; q[0].render_target_update_mode = SubViewport.UPDATE_ONCE; o["ls%d" % i] = q[0].get_texture()
	o.merge({"lpos": pos, "lcol": col, "ldir": dir, "lrt": rt, "lup": up, "lampa": amb}); _push(o)
func _lamp(d):   # one switch, or all of them
	for u in items:
		var it = items[u]
		if not LAMPS.has(it.id) or (not d.has("all") and u != sel): continue
		it.on = bool(d.all) if d.has("all") else not it.on
		if assets.has(it.id): _dress(it)
	sm_dirty = 3; _changed()
	if items.has(sel): _select(sel)
func _blobs():   # soft shadow under anything that lies tilted
	for u in items:
		var it = items[u]
		if it.has("sh2") and it.sh2.visible: var e = ext(it); var hung = _peg_of(it) != null; it.sh2.global_transform = Transform3D(Basis.from_scale(Vector3(e.size.x * 1.25, 1, e.size.z * 1.25) if not hung else Vector3(0.001, 1, 0.001)), it.n.position + Vector3(e.get_center().x, e.position.y + 0.005, e.get_center().z))

# ---------- mirrors: for each one, a camera stands where your reflected eye would be and looks out through the glass
func _glass(it, a):
	if not a.has("mm"):
		var n0 = MIRRORS[it.id]; var A = a.mesh.surface_get_arrays(a.mats.find("mirror")); var P = A[Mesh.ARRAY_VERTEX]; var N = A[Mesh.ARRAY_NORMAL]; var I = PackedInt32Array(); var src = A[Mesh.ARRAY_INDEX]
		var up = (Vector3.UP - n0 * n0.y).normalized(); var r = n0.cross(up); var lo = Vector2(9, 9); var hi = -lo; var top = -9.0
		for k in range(0, src.size(), 3): if N[src[k]].dot(n0) > 0.99 and N[src[k + 1]].dot(n0) > 0.99 and N[src[k + 2]].dot(n0) > 0.99: top = maxf(top, P[src[k]].dot(n0))
		for k in range(0, src.size(), 3):
			if N[src[k]].dot(n0) < 0.99 or P[src[k]].dot(n0) < top - 0.004: continue
			for j in 3: var v = P[src[k + j]]; I.append(src[k + j]); lo = lo.min(Vector2(v.dot(r), v.dot(up))); hi = hi.max(Vector2(v.dot(r), v.dot(up)))
		var mm = ArrayMesh.new(); mm.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, _arr(P, N, I)); a.mm = mm; var c = (lo + hi) / 2.0; a.mc = r * c.x + up * c.y + n0 * top; a.mr = r; a.mup = up; a.mn = n0; a.ms = hi - lo
	var vp = SubViewport.new(); vp.size = Vector2i(256, 256); vp.msaa_3d = Viewport.MSAA_4X; vp.render_target_update_mode = SubViewport.UPDATE_DISABLED; it.n.add_child(vp); var c2 = Camera3D.new(); c2.cull_mask = 17; vp.add_child(c2)
	var mg = MeshInstance3D.new(); mg.mesh = a.mm; mg.layers = 4; var m = ShaderMaterial.new(); m.shader = load("res://mirror.gdshader"); m.set_shader_parameter("mt", vp.get_texture()); mg.material_override = m; it.n.add_child(mg); it.mg = mg; it.mv = vp; it.mcam = c2
func _mirrors():
	var eye = cam.global_position; var vs = get_viewport().get_visible_rect().size
	for u in items:
		var it = items[u]
		if not it.has("mg") or it.mg.layers == 0: continue
		var a = assets[it.id]; var T = it.n.global_transform; var c = T * a.mc; var n = T.basis * a.mn; var up = T.basis * a.mup; var r = T.basis * a.mr; var d = (eye - c).dot(n)
		if d < 0.01: continue
		var seen = false
		for q in [Vector2.ZERO, Vector2(-0.5, -0.5), Vector2(0.5, -0.5), Vector2(-0.5, 0.5), Vector2(0.5, 0.5)]: seen = seen or cam.is_position_in_frustum(c + r * a.ms.x * q.x + up * a.ms.y * q.y)
		if not seen: continue
		var far = maxf((eye - c).length() - 0.3 * a.ms.length(), 0.15); var want = maxf(a.ms.x, a.ms.y) / far / (2.0 * tan(deg_to_rad(cam.fov * 0.5))) * vs.y * scale3; var px2 = 1536
		for q in [256, 384, 512, 768, 1024]: if want <= q: px2 = q; break
		var k = px2 / maxf(a.ms.x, a.ms.y); var sz = Vector2i(maxi(int(a.ms.x * k), 8), maxi(int(a.ms.y * k), 8))
		if it.mv.size != sz: it.mv.size = sz
		var h = a.ms.y; var w = h * sz.x / float(sz.y); var e2 = eye - n * d * 2.0; it.mcam.global_transform = Transform3D(Basis(r, up, -n), e2); it.mcam.set_frustum(h, Vector2((c - e2).dot(r), (c - e2).dot(up)), d, 80.0); it.mv.render_target_update_mode = SubViewport.UPDATE_ONCE
		var m = it.mg.material_override; m.set_shader_parameter("mo", c - r * w * 0.5 + up * h * 0.5); m.set_shader_parameter("mu", r / w); m.set_shader_parameter("mv", -up / h)

# ---------- pegs: things turn themselves to hang properly
const PEGS = {"hook": [[Vector3(0, 0.006, 0.04)], 0.0], "hooks": [[Vector3(-0.28, 0.006, 0.058), Vector3(-0.14, 0.006, 0.058), Vector3(0, 0.006, 0.058), Vector3(0.14, 0.006, 0.058), Vector3(0.28, 0.006, 0.058)], 0.018],
	"peg": [[Vector3(-0.35, 0.156, 0.062), Vector3(-0.25, 0.156, 0.062), Vector3(-0.15, 0.156, 0.062), Vector3(0.25, 0.156, 0.062), Vector3(0.35, 0.156, 0.062)], 0.022],
	"rail": [[Vector3(-0.465, 1.565, 0), Vector3(-0.335, 1.565, 0), Vector3(-0.205, 1.565, 0), Vector3(-0.075, 1.565, 0), Vector3(0.055, 1.565, 0), Vector3(0.185, 1.565, 0), Vector3(0.315, 1.565, 0), Vector3(0.445, 1.565, 0)], -9.0]}
func _strap(it, s: Vector3):   # hang by the far end of a strap that lies in direction s
	var e = null
	for v in assets[it.id].hull: if e == null or v.dot(s) > e.dot(s): e = v
	return [Basis(Vector3.UP, Vector3.BACK, Vector3.RIGHT) * Basis(s, Vector3.UP, s.cross(Vector3.UP)).inverse(), e - s * 0.007]
func _hang(it):   # [how it is turned against the wall, the spot on it that rests on the peg]
	var flat = Basis(Vector3.RIGHT, PI / 2)
	match it.id:
		"hat": return [flat, Vector3(0, 0.035, -0.078)]
		"tote": return [Basis.IDENTITY, Vector3(0, 0.592, 0)]
		"coat": return [Basis.IDENTITY, Vector3(0, 0.47, 0.035)]
		"phones": return [Basis.IDENTITY, Vector3(0, 0.186, 0)]
		"specs": return [Basis(Vector3.RIGHT, -PI / 2), Vector3(0, 0.038, 0.066)]
		"watch": return [flat, Vector3(0, 0.004, -0.1)]
		"gloves": return [flat, Vector3(0, 0.03, -0.135)]
		"uke": return [Basis.IDENTITY, Vector3(0.02, 0.455, 0)]
		"mug": return [Basis(Vector3(0, 0, 1), PI / 2), Vector3(0.048, 0.046, 0)]
		"clip": return [flat, Vector3(0, 0.02, -0.155)]
		"cam": return _strap(it, Vector3(-0.83, 0, 0.56).normalized())
		"binoc": return _strap(it, BINOC)
	var a = assets[it.id]; var z = a.sp; var c = a.lo + z / 2.0
	if defs[it.id].g == "Plants": return [Basis.IDENTITY, Vector3(c.x, a.lo.y + z.y - 0.015, c.z)]
	var thin = 2; var tall = 1   # anything else: flat side to the wall, long side down
	if z.y < z[thin] * 0.98: thin = 1
	if z.x < z[thin] * 0.98: thin = 0
	if thin == 1: tall = 2
	for i in 3: if i != thin and z[i] > z[tall] * 1.02: tall = i
	var va = Vector3.ZERO; var vb = Vector3.ZERO; va[tall] = -1.0 if tall == 2 else 1.0; vb[thin] = 1.0
	return [Basis(Vector3.UP, Vector3.BACK, Vector3.RIGHT) * Basis(va, vb, va.cross(vb)).inverse(), c + va * (z[tall] / 2.0 - 0.015)]
func _peg_of(it):   # the peg this is hanging on: [peg spot, spot on the thing, hook piece]
	if it.p == 0 or not items.has(it.p) or not PEGS.has(items[it.p].id) or not assets.has(it.id): return null
	var host = items[it.p]; var s = _hang(it)[1]; var n = host.n.global_basis.z; var g = it.n.transform * s
	for q in PEGS[host.id][0]:
		var w = host.n.global_transform * q; var d = g - w; d -= n * d.dot(n)
		if d.length() < 0.03: return [w, s, host]
	return null
func _off_wall(it, host):   # sit in front of the board, not inside it
	var n = host.n.global_basis.z; var back = 1e6; var b = it.n.basis
	for v in assets[it.id].hull: back = minf(back, (it.n.position + b * v - host.n.global_position).dot(n))
	it.n.position += n * clampf(PEGS[host.id][1] + 0.002 - back, 0.0, 0.055)
func _to_peg(it, sp, skip) -> bool:
	if not it.k in "fh" or not assets.has(it.id) or (it.k == "f" and not defs[it.id].g in ["Stuff", "Soft things", "Organizers", "Little things", "Plants"]): return false
	var z = assets[it.id].sp; var mn = minf(z.x, minf(z.y, z.z))
	if it.k == "f" and (maxf(z.x, maxf(z.y, z.z)) > 0.7 or mn > 0.3): return false
	var best = 0.13; var pick = null
	for s in [sp, finger]:
		var r = ray(s); var h = null; var looked = false
		for u in items:
			var host = items[u]
			if not PEGS.has(host.id) or u in skip or host.mi == null or host.mi.layers != 1: continue
			var rail = host.id == "rail"; var n = host.n.global_basis.z
			if (rail and not it.id in ["coat", "tote"]) or (not rail and (n.dot(r[1]) > -0.05 or absf(n.y) > 0.6)): continue
			for q in PEGS[host.id][0]:
				var g = host.n.global_transform * q; var t = (g - r[0]).dot(r[1]); var d = (g - r[0] - r[1] * t).length()
				if t < 0.0 or d >= best: continue
				if not looked: looked = true; h = _hit(r[0], r[1], skip)
				if h != null and h.t < t - 0.4 and h.u != u: continue
				var taken = false
				for o in items: if items[o].p == u and o != it.u: var po = _peg_of(items[o]); taken = taken or (po != null and po[0].distance_to(g) < 0.02)
				if not taken: best = d; pick = [host, g]
	if pick == null: return false
	if _peg_of(it) == null and not it.has("pre"): it.pre = [it.tip, it.yaw]
	var host = pick[0]; var H = _hang(it); var b = host.n.global_basis * (Basis(Vector3.UP, PI / 2) if host.id == "rail" else Basis.IDENTITY) * H[0]
	it.p = host.u; it.wl = host.wl; it.yaw = host.yaw; it.tip = (Basis(Vector3.UP, it.yaw).inverse() * b).orthonormalized(); _place(it); it.n.position = pick[1] - it.n.basis * H[1]; _off_wall(it, host); return true
'''
r('host.mi == null or host.mi.layers','not host.has("mi") or host.mi.layers')
open(p,'w').write(s)
