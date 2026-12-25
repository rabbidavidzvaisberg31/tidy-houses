extends Node3D
## The street that joins the houses: look from above and tap a house, or walk up to its front door.
var M; var cam: Camera3D; var H = []; var sol = []; var gr = [] ; var grp = []; var sun = Vector3.UP; var look = {}; var b: PackedByteArray; var o0 = 0
var walk = false; var yaw = 0.0; var pitch = 0.50; var dist = 74.0; var tgt = Vector3(0, 2, -10); var gy = 0.0; var gp = 0.50; var gd = 74.0; var gt = Vector3(0, 2, -10); var goal = null; var near = ""; var picked = ""; var lastk = ""; var fast = false
var touches = {}; var pinch = 0.0; var mid = Vector2(); var moved = false; var start = Vector2(); var many = false; var dome
const COL = {"white": [0.80, 0.79, 0.76], "black": [0.030, 0.031, 0.034], "walnut": [0.20, 0.105, 0.055], "doorw": [0.23, 0.105, 0.050], "brickt": [0.36, 0.17, 0.12], "brass": [0.62, 0.45, 0.20], "bark": [0.16, 0.115, 0.080], "curbc": [0.50, 0.49, 0.46], "stonec": [0.52, 0.50, 0.46], "cedarc": [0.42, 0.22, 0.115], "modgrass": [0.12, 0.24, 0.05], "mred": [0.50, 0.07, 0.05], "mblue": [0.10, 0.22, 0.36], "mstone": [0.68, 0.55, 0.36], "mgreen": [0.12, 0.24, 0.16], "mslate": [0.09, 0.10, 0.12], "mterra": [0.52, 0.19, 0.09], "lampg": [1.6, 1.35, 0.95], "copper": [0.5, 0.25, 0.14]}
const LEAF = {"leafA": [[0.050, 0.110, 0.018], [0.155, 0.235, 0.045]], "leafB": [[0.026, 0.075, 0.022], [0.080, 0.150, 0.040]], "leafP": [[0.60, 0.30, 0.36], [0.86, 0.62, 0.66]], "leafF": [[0.10, 0.19, 0.04], [0.92, 0.42, 0.50]]}
const FIXED = {"white": ["paint", "#f1efe9"], "sfloor": ["polconc", null], "stoneb": ["concr", null], "roofw": ["concr", null], "cedars": ["cedar", null]}
func _arr(k, n, t): var s = b.slice(o0 + k, o0 + k + n); return s
func _img(q) -> ImageTexture:
	var w = int(q[0]); var h = int(q[1]); return ImageTexture.create_from_image(Image.create_from_data(w, h, false, Image.FORMAT_RGB8, b.slice(o0 + int(q[2]), o0 + int(q[2]) + w * h * 3)))
func build(m, bytes, lk, pos = null):
	M = m; b = bytes; look = lk; cam = M.cam; var hl = b.decode_u32(0); o0 = 4 + hl; var R = JSON.parse_string(b.slice(4, 4 + hl).get_string_from_utf8()); H = R.houses; sol = R.sol; sun = M._v(R.sun); var at = _img(R.atlas); var gl = _img(R.glight); gr = R.ground
	var u0 = 0.604 - atan2(sun.x, -sun.z) / TAU; var sk = M.tex["sky"].d; var S = load("res://street.gdshader")
	var dm = MeshInstance3D.new(); var sp = SphereMesh.new(); sp.radius = 300; sp.height = 600; dm.mesh = sp; var sm = ShaderMaterial.new(); sm.shader = load("res://streetsky.gdshader"); sm.set_shader_parameter("t", sk); sm.set_shader_parameter("u0", u0); sm.render_priority = -20; dm.material_override = sm; dm.extra_cull_margin = 9999; add_child(dm); dome = dm
	for g in R.groups:
		var n = int(g.n); var a = []; a.resize(Mesh.ARRAY_MAX); var P = PackedVector3Array(); P.resize(n); var N = PackedVector3Array(); N.resize(n); var lo = M._v(g.lo); var sz = M._v(g.sp) / 65535.0; var p = o0 + int(g.P); var q = o0 + int(g.N)
		for i in n:
			P[i] = lo + Vector3(b.decode_u16(p), b.decode_u16(p + 2), b.decode_u16(p + 4)) * sz; p += 6
			N[i] = Vector3(b.decode_s8(q), b.decode_s8(q + 1), b.decode_s8(q + 2)) / 127.0; q += 3
		a[Mesh.ARRAY_VERTEX] = P; a[Mesh.ARRAY_NORMAL] = N; a[Mesh.ARRAY_INDEX] = b.slice(o0 + int(g.I), o0 + int(g.I) + int(g.i) * 4).to_int32_array()
		if g.has("X"):
			var f = b.slice(o0 + int(g.X), o0 + int(g.X) + n * 16).to_float32_array(); var U = PackedVector2Array(); var V = PackedVector2Array(); U.resize(n); V.resize(n)
			for i in n: U[i] = Vector2(f[i * 4], f[i * 4 + 1]); V[i] = Vector2(f[i * 4 + 2], f[i * 4 + 3])
			a[Mesh.ARRAY_TEX_UV] = U; a[Mesh.ARRAY_TEX_UV2] = V
		if g.has("C"):
			var c = o0 + int(g.C); var C = PackedColorArray(); C.resize(n)
			for i in n: C[i] = Color8(b[c], b[c + 1], b[c + 2], b[c + 3]); c += 4
			a[Mesh.ARRAY_COLOR] = C
		var me = ArrayMesh.new(); me.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a); var mi = MeshInstance3D.new(); mi.mesh = me; var mt = ShaderMaterial.new()
		if g.m in ["pane", "clearp"]: mt.shader = load("res://pane.gdshader" if g.m == "pane" else "res://clearp.gdshader"); mt.set_shader_parameter("t", sk); mt.set_shader_parameter("u0", u0)
		else:
			mt.shader = S; mt.set_shader_parameter("t", sk); mt.set_shader_parameter("u0", u0); mt.set_shader_parameter("sun", sun); mt.set_shader_parameter("lm", gl if g.t == "ground" else at); mt.set_shader_parameter("gr", Vector4(gr[0], gr[1], gr[2], gr[3]))
			if g.t == "leaf": mt.set_shader_parameter("kind", 2); mt.set_shader_parameter("col", M._v(LEAF[g.m][0])); mt.set_shader_parameter("col2", M._v(LEAF[g.m][1])); mt.set_shader_parameter("td", M.tex["pic_leaf"].d)
			elif g.m == "sign": mt.set_shader_parameter("kind", 5); mt.set_shader_parameter("td", M.tex["pic_sign"].d)
			elif g.t == "ground":
				mt.set_shader_parameter("kind", 3); var k = {"lawn": ["grass", 0, 1.0], "road": ["pic_asph", 1, 4.0], "walk": ["concr", 2, 2.2], "drive": ["concr", 2, 2.2], "curb": ["concr", 1, 2.2], "bed": ["pic_asph", 1, 1.3]}[g.m]; mt.set_shader_parameter("tex", true); mt.set_shader_parameter("td", M.tex[k[0]].d); mt.set_shader_parameter("gk", k[1]); mt.set_shader_parameter("rep", k[2]); mt.set_shader_parameter("col", {"road": Vector3(0.62, 0.63, 0.66), "walk": Vector3(1.05, 1.03, 0.98), "drive": Vector3(0.92, 0.90, 0.86), "curb": Vector3(1.0, 0.98, 0.94), "bed": Vector3(0.62, 0.40, 0.26)}.get(g.m, Vector3.ONE))
			elif g.t == "plane": mt.set_shader_parameter("kind", 0); _finish(mt, look.get(g.h, {}).get(g.k, FIXED.get(g.k, ["paint", "#f1efe9"])))
			else:
				var c = M._v(COL.get(g.m, [0.7, 0.69, 0.66]))
				if g.k != "": var f = look.get(g.h, {}).get(g.k, ["paint", "#f1efe9"]); var tc = Color(f[1] if f[1] != null else "#b08a6a").srgb_to_linear(); c = Vector3(tc.r, tc.g, tc.b) * 0.92
				mt.set_shader_parameter("kind", 4 if g.h == "show" and g.k == "" else 1); mt.set_shader_parameter("col", c)
			if g.h == "show" and g.k == "white" or g.k in ["sfloor", "cedars"]: mt.set_shader_parameter("ex", 0.85)
		mi.material_override = mt; mi.layers = 1; add_child(mi); grp.append([g.h, mt])
	b = PackedByteArray(); cam.far = 400; cam.near = 0.2; cam.cull_mask = 1; cam.projection = Camera3D.PROJECTION_PERSPECTIVE; get_viewport().disable_3d = false
	if pos != null: start_at(pos)
	else: _home(); tgt = gt; dist = gd; yaw = gy; pitch = gp
	_cam(); M.emit("streetready", {"h": H})
func _finish(mt, f):
	if not M.mats.has(f[0]) or not M.tex.has(M.mats[f[0]].get("t", "")): f = ["paint", f[1]]
	var d = M.mats[f[0]]; var c = Color(f[1]).srgb_to_linear() if f[1] != null else Color.WHITE; mt.set_shader_parameter("tex", true); mt.set_shader_parameter("td", M.tex[d.t].d); mt.set_shader_parameter("tn", M.tex[d.t].n); mt.set_shader_parameter("rep", d.rep); mt.set_shader_parameter("col", Vector3(c.r * d.c[0], c.g * d.c[1], c.b * d.c[2]))
func start_at(id):   # just outside a front door, looking back at the street
	for h in H:
		if h.id == id: var d = Vector3(sin(h.a), 0, cos(h.a)); gt = Vector3(h.door[0], 1.62, h.door[1]) + d * 1.6; tgt = gt; gy = h.a + PI; yaw = gy; walk = true; gp = 0.0; pitch = 0.0; near = id; M.emit("near", {"h": id}); return
func cmd(d):
	M.wake = 30
	if d.has("walk"):
		walk = d.walk; goal = null; near = ""
		if walk: gt = Vector3(0, 1.62, 24); tgt = gt; gy = 0.0; yaw = 0.0; gp = 0.0; pitch = 0.0
		else: _home(); tgt = gt; dist = gd; yaw = gy; pitch = gp
	if d.has("pick"): pick(d.pick)
	if d.has("go"): _to(d.go)
	if d.has("at"): gt = M._v(d.at); tgt = gt; gy = d.get("yaw", gy); yaw = gy
	if d.has("info"): M.emit("streetinfo", {"at": [tgt.x, tgt.y, tgt.z], "yaw": yaw, "walk": walk, "near": near, "pick": picked, "dist": dist, "fps": Engine.get_frames_per_second(), "draws": RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME)})
func pick(id):
	picked = id
	for g in grp: g[1].set_shader_parameter("hi", 0.0)
	for h in H:
		if h.id == id and not walk: gt = Vector3(h.x, 2.5, h.z); gd = {"show": 27.0, "vic": 39.0}.get(id, 34.0); gp = 0.30; gy = lerp_angle(0.0, h.a, 0.62); gt += Vector3(sin(h.a), 0, cos(h.a)) * 3.0
	if id == "" and not walk: _home()
	M.emit("picked", {"h": id})
func _home():   # the whole street
	var v = get_viewport().get_visible_rect().size; var up = v.x < v.y * 0.9; gt = Vector3(0, 2, 2 if up else -10); gd = 78.0 if up else 74.0; gp = 0.62 if up else 0.50; gy = 0.0
func _to(id):
	for q in H: if q.id == id: goal = Vector3(q.door[0], gt.y, q.door[1]) + Vector3(sin(q.a), 0, cos(q.a)) * 1.2
func _blocked(p: Vector3) -> bool:
	if absf(p.x) > 44 or p.z < -56 or p.z > 44: return true
	for s in sol:
		if s[0] == "c":
			if Vector2(p.x - s[1], p.z - s[2]).length() < s[3] + 0.3: return true
		else:
			var x = p.x - s[1]; var z = p.z - s[2]; var c = cos(s[3]); var q = sin(s[3]); var lx = x * c - z * q; var lz = x * q + z * c
			if lx > s[4] - 0.3 and lx < s[5] + 0.3 and lz > s[6] - 0.3 and lz < s[7] + 0.3: return true
	return false
func _go(d: Vector3):   # one step, sliding along whatever is in the way
	for a in [0.0, 0.6, -0.6, 1.1, -1.1, 1.45, -1.45]:
		var q = gt + d.rotated(Vector3.UP, a) * cos(a * 0.8)
		if not _blocked(q): gt = q; return true
	return false
func _process(dt):
	var k = 1.0 - exp(-dt * (14.0 if walk or not touches.is_empty() else 5.0))
	if walk:
		var v = Vector3()
		if M.stick.length() > 0.05: gy -= M.stick.x * dt * 1.5; v = Vector3(-sin(gy), 0, -cos(gy)) * -M.stick.y * dt * 3.6; goal = null
		elif goal != null:
			var d = goal - gt; d.y = 0
			if d.length() < 0.15: goal = null
			else: v = d.normalized() * minf(d.length(), dt * 4.0); gy = lerp_angle(gy, atan2(-d.x, -d.z), 1.0 - exp(-dt * 3.0))
		if v.length() > 0.0001: M.wake = 30; if not _go(v): goal = null
		var nh = ""
		for h in H: if Vector2(gt.x - h.door[0], gt.z - h.door[1]).length() < 3.4: nh = h.id
		if nh != near: near = nh; M.emit("near", {"h": nh})
	yaw = lerp_angle(yaw, gy, k); pitch = lerpf(pitch, gp, k); dist = lerpf(dist, gd, k); tgt = tgt.lerp(gt, k); _cam()
	if absf(angle_difference(yaw, gy)) + absf(pitch - gp) + absf(dist - gd) * 0.05 + tgt.distance_to(gt) > 0.002: M.wake = 20
	M.wake -= 1; Engine.max_fps = 0 if M.wake > 0 else 12
	if M.wake > 0:
		M.fpsn += 1; M.fpst += dt
		if M.fpst > 2.0:
			if M.fpsn / M.fpst < 27.0 and M.scale3 * M.px > 1.05: M.scale3 = maxf(M.scale3 * 0.85, 1.0 / M.px); get_viewport().scaling_3d_scale = M.scale3
			M.fpsn = 0; M.fpst = 0.0
	var key = str(cam.global_transform) + str(get_viewport().get_visible_rect().size)
	if key != lastk:
		lastk = key; var L = []
		for h in H:
			var p = M._v(h.lab); var f = not cam.is_position_behind(p); var q = cam.unproject_position(p) / M.px if f else Vector2(); L.append([h.id, roundf(q.x), roundf(q.y), int(f and cam.position.distance_to(p) < 130.0)])
		M.emit("labels", {"l": L})
func _cam():
	var vs = get_viewport().get_visible_rect().size; var asp = vs.x / maxf(vs.y, 1.0); var tall = 1.0 + 0.32 * clampf((1.1 - asp) / 0.6, 0.0, 1.0) * smoothstep(40.0, 70.0, dist); cam.fov = 60.0 if walk else lerpf(42.0, 62.0, clampf((1.1 - asp) / 0.6, 0.0, 1.0)); var dir = Vector3(sin(yaw) * cos(pitch), sin(pitch), cos(yaw) * cos(pitch))
	cam.set_perspective(cam.fov, 0.2, 400.0)
	if walk: cam.position = tgt; cam.look_at(tgt - dir)
	else: cam.position = tgt + dir * dist * tall; cam.look_at(tgt)
	dome.position = cam.position
func _ground(p: Vector2):
	var o = cam.project_ray_origin(p); var d = cam.project_ray_normal(p); return o + d * (-o.y / d.y) if d.y < -0.01 else null
func _house(p: Vector2) -> String:   # which house is under the finger
	var o = cam.project_ray_origin(p); var d = cam.project_ray_normal(p); var best = 1e9; var r = ""
	for h in H:
		var c = Vector3(h.x, 0, h.z); var q = (o - c).rotated(Vector3.UP, -h.a); var e = d.rotated(Vector3.UP, -h.a); var bx = AABB(Vector3(-9, 0, -9.5), Vector3(18, 9.5 if h.id == "vic" else 7.0, 18)); if h.id == "show": bx = AABB(Vector3(-12, 0, -9), Vector3(24, 7, 14))
		var t = bx.intersects_ray(q, e); if t != null and t.distance_to(q) < best: best = t.distance_to(q); r = h.id
	return r
func input(ev):
	M.wake = 30
	if ev is InputEventMouseButton and ev.pressed and ev.button_index in [MOUSE_BUTTON_WHEEL_UP, MOUSE_BUTTON_WHEEL_DOWN] and not walk: gd = clampf(gd * (0.92 if ev.button_index == MOUSE_BUTTON_WHEEL_UP else 1.087), 16.0, 92.0)
	elif ev is InputEventScreenTouch:
		if ev.pressed:
			touches[ev.index] = ev.position
			if touches.size() == 1: start = ev.position; moved = false; many = false
			elif touches.size() == 2: many = true; var v = touches.values(); pinch = v[0].distance_to(v[1]); mid = (v[0] + v[1]) * 0.5
		else:
			touches.erase(ev.index)
			if not moved and not many:
				var h = _house(ev.position); var g = _ground(ev.position)
				if walk and g != null and Vector2(g.x - gt.x, g.z - gt.z).length() < 45.0 and h == "": goal = Vector3(g.x, gt.y, g.z)
				elif walk and h != "":
					_to(h)
				elif not walk: pick(h)
	elif ev is InputEventScreenDrag and touches.has(ev.index):
		touches[ev.index] = ev.position
		if touches.size() == 2:
			var v = touches.values(); var l = v[0].distance_to(v[1]); var m = (v[0] + v[1]) * 0.5
			if not walk:
				gd = clampf(gd * pinch / maxf(l, 1.0), 16.0, 92.0); var s = gd * 0.9 / get_viewport().get_visible_rect().size.y; var f = cam.global_basis.z; f.y = 0; f = f.normalized(); gt += (-cam.global_basis.x * (m.x - mid.x) - f * (m.y - mid.y) * 1.3) * s; gt = Vector3(clampf(gt.x, -30, 30), 2, clampf(gt.z, -45, 32))
			pinch = l; mid = m
		elif touches.size() == 1:
			if ev.position.distance_to(start) > 7.0 * M.px: moved = true
			if moved: var s = 0.0042 / M.px; gy -= ev.relative.x * s * (-1.0 if walk else 1.0); gp = clampf(gp + ev.relative.y * s * (-0.8 if walk else 0.8), -1.0 if walk else 0.12, 1.0 if walk else 1.35)
