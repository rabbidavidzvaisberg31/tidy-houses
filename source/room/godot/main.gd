extends Node3D
## A room you can do anything in. The page (index.html) loads files and draws the menus; this file owns the 3D room.
const DIR_KINDS = "wfc"
var js_g = null; var cb = null
var cam: Camera3D; var svp: SubViewport; var scam: Camera3D; var sel_q: MeshInstance3D; var env: Environment
var com = {}                 # shader values every surface shares
var mats = {}; var tex = {}; var assets = {}; var defs = {}; var mcache = {}; var need = {}
var R = {}; var RS = Vector3(6.4, 2.75, 5.4); var shell = {}; var trim = {}; var sky: MeshInstance3D
var items = {}; var uid = 1; var sel = 0
var yaw = -0.46; var pitch = 0.17; var dist = 5.6; var tgt = Vector3(0.45, 0.9, -0.35); var gy = -0.46; var gp = 0.17; var gd = 5.6; var gt = Vector3(0.45, 0.9, -0.35)
var touches = {}; var mode = ""; var start_p = Vector2(); var moved = false; var grab = Vector2(); var drag_uid = 0; var pinch = 0.0; var pinch_mid = Vector2(); var pinch_a = 0.0
var sm_dirty = 3; var wake = 0; var px = 1.0; var last_wall = -1; var fpsn = 0; var fpst = 0.0; var scale3 = 1.0; var thumb = false
var wallc = Color("#efece6"); var floorn = 0; var low = 0.0

func _ready():
	get_viewport().msaa_3d = Viewport.MSAA_4X
	cam = Camera3D.new(); cam.near = 0.05; cam.far = 80; cam.cull_mask = 1; add_child(cam)
	var we = WorldEnvironment.new(); env = Environment.new(); env.background_mode = Environment.BG_COLOR; env.background_color = Color("#e9e6e1"); env.tonemap_mode = Environment.TONE_MAPPER_LINEAR; we.environment = env; add_child(we)
	sel_q = MeshInstance3D.new(); var q = PlaneMesh.new(); q.size = Vector2.ONE; sel_q.mesh = q; var sm = ShaderMaterial.new(); sm.shader = load("res://sel.gdshader"); sm.render_priority = 20; sel_q.material_override = sm; sel_q.visible = false; add_child(sel_q)
	if OS.has_feature("web"):
		js_g = JavaScriptBridge.get_interface("G"); cb = JavaScriptBridge.create_callback(_js); js_g.setGodot(cb); px = float(js_g.dpr)
		scale3 = clampf(2.0 / px, 0.5, 1.0); get_viewport().scaling_3d_scale = scale3
		emit("ready", {})

func emit(n, d): if js_g: js_g.on(n, JSON.stringify(d))
func buf(k) -> PackedByteArray: return JavaScriptBridge.js_buffer_to_packed_byte_array(js_g.take(int(k)))
func _js(args):
	var d = JSON.parse_string(str(args[1])); wake = 30
	match str(args[0]):
		"defs": mats = d.mats; for c in d.cat: defs[c.id] = c
		"room": _room(d)
		"tex": _tex(d)
		"asset": _asset(d)
		"down": _spawn_drag(d.id, Vector2(d.x, d.y) * px, d.get("t"))
		"drag": if drag_uid: _drag(Vector2(d.x, d.y) * px)
		"up": _end_drag(d.get("cancel", false))
		"add": _add_center(d.id, d.get("t"))
		"turn": _turn(float(d.a))
		"tip": _tip()
		"tint": _tint(d.c)
		"copy": _copy()
		"del": _delete()
		"desel": _select(0)
		"wall": wallc = Color(d.c); _shell_look(); _changed()
		"floor": floorn = int(d.n); _shell_look(); _changed()
		"load": _load(d)
		"pile": _pile(d.ids)
		"sheet": low = float(d.f)
		"show": get_viewport().disable_3d = false; sm_dirty = 3
		"view": gy = d.yaw; gp = d.pitch; gd = d.dist; if d.has("t"): gt = Vector3(d.t[0], d.t[1], d.t[2]);
		"snapview": yaw = gy; pitch = gp; dist = gd; tgt = gt; _cam()
		"thumb": _thumb(d)
		"debug": emit("debug", _debug())

# ---------- pictures and models arriving from the page
func _img(k, w, h, f = Image.FORMAT_RGBA8, mip = true):
	var im = Image.create_from_data(w, h, false, f, buf(k)); if mip: im.generate_mipmaps()
	return ImageTexture.create_from_image(im)
func _tex(d):
	var t = {"d": _img(d.d, d.w, d.h)}; if d.has("n"): t.n = _img(d.n, d.w, d.h)
	tex[d.name] = t
	if d.name == "sky" and sky: sky.material_override.set_shader_parameter("t", t.d)
func _sp(m, extra = {}):
	for k in com: m.set_shader_parameter(k, com[k])
	for k in extra: m.set_shader_parameter(k, extra[k])
func _mat(name: String, tint):
	var leaf = name.ends_with("!"); var own = name.begins_with("@"); var key = name + "|" + str(tint)
	if mcache.has(key): return mcache[key]
	var m = ShaderMaterial.new(); var c = Vector3.ONE; var tc = Color(tint).srgb_to_linear() if tint != null else Color.WHITE; var tv = Vector3(tc.r, tc.g, tc.b)
	if own:
		m.shader = load("res://leaf.gdshader" if leaf else "res://item.gdshader"); var t = tex[name.trim_prefix("@").trim_suffix("!")]
		_sp(m, {"td": t.d, "tn": t.n, "tex": true, "own": true, "leaf": leaf, "col": tv * (1.0 if tint == null else 1.15)})
	else:
		var d = mats[name]
		if d.has("glass"): m.shader = load("res://clear.gdshader"); m.render_priority = 5; _sp(m)
		else:
			m.shader = load("res://item.gdshader"); c = Vector3(d.c[0], d.c[1], d.c[2]) * tv; var e = {"col": c, "rough": d.r, "metal": d.m, "fab": d.fab, "rep": maxf(d.rep, 0.01), "glow": d.get("glow", 0.0)}
			if d.has("t"):
				var t = tex[d.t]; e.td = t.d; e.tex = true; e.pic = d.has("pic")
				if t.has("n"): e.tn = t.n
			_sp(m, e)
	mcache[key] = m; return m
func _arr(P, N, I, U = null, C = null):
	var a = []; a.resize(Mesh.ARRAY_MAX); a[Mesh.ARRAY_VERTEX] = P; a[Mesh.ARRAY_NORMAL] = N; a[Mesh.ARRAY_INDEX] = I
	if U != null: a[Mesh.ARRAY_TEX_UV] = U
	if C != null: a[Mesh.ARRAY_COLOR] = C
	return a
func _asset(d):
	var am = ArrayMesh.new(); var ms = []
	for p in d.parts:
		var P = buf(p.P).to_vector3_array()
		am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, _arr(P, buf(p.N).to_vector3_array(), buf(p.I).to_int32_array(), buf(p.U).to_vector2_array(), buf(p.C).to_color_array())); ms.append(p.m)
	var tm = am.generate_triangle_mesh(); var L = []
	for l in d.levels: l.c = buf(l.c); L.append(l)
	var a = {"mesh": am, "mats": ms, "tri": tm, "lo": Vector3(d.lo[0], d.lo[1], d.lo[2]), "sp": Vector3(d.sp[0], d.sp[1], d.sp[2]), "levels": L, "shw": d.shw}
	if d.shw != null: a.sh = _img(d.sh, d.shr, d.shr, Image.FORMAT_R8, false)
	assets[d.id] = a
	var w = need.get(d.id, []); need.erase(d.id)
	for u in w:
		if not items.has(u): continue
		_dress(items[u])
		if items[u].get("settle", false): _settle(items[u])
	_sel_box(); sm_dirty = 2
func _room(d):
	var b = buf(d.b); var hl = b.decode_u32(0); R = JSON.parse_string(b.slice(4, 4 + hl).get_string_from_utf8()); var o = 4 + hl
	RS = Vector3(R.size[0], R.size[1], R.size[2]); var raw = []
	for p in R.parts:
		var v = int(p.v) * 12; var P = b.slice(o, o + v).to_vector3_array(); var N = b.slice(o + v, o + 2 * v).to_vector3_array(); var I = b.slice(o + 2 * v, o + 2 * v + int(p.i) * 4).to_int32_array(); o += 2 * v + int(p.i) * 4
		var am = ArrayMesh.new(); var C = PackedColorArray(); C.resize(P.size()); C.fill(Color.WHITE); var U = PackedVector2Array(); U.resize(P.size()); am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, _arr(P, N, I, U, C)); raw.append([p, am])
	var lms = {}
	for p in R.parts:
		if p.m != "plane": continue
		var n = int(p.lm[0] * p.lm[1]) * 6; lms[p.n] = _half(b.slice(o, o + n), p.lm[0], p.lm[1]); o += n
	var g = R.grid; var gl = int(g[0] * g[1]) * 6; var ims: Array[Image] = []
	for i in int(g[2]) * 6: ims.append(_half(b.slice(o, o + gl), g[0], g[1], true)); o += gl
	var t3 = ImageTexture3D.new(); t3.create(Image.FORMAT_RGBAH, int(g[0]), int(g[1]), ims.size(), false, ims)
	var at = _half(b.slice(o, o + int(R.atlas[0] * R.atlas[1]) * 6), R.atlas[0], R.atlas[1])
	var sd = Vector3(R.sun[0], R.sun[1], R.sun[2]); var c = Vector3(0, 1.2, 0)
	svp = SubViewport.new(); svp.size = Vector2i(2048, 2048); svp.msaa_3d = Viewport.MSAA_DISABLED; svp.render_target_update_mode = SubViewport.UPDATE_ONCE; add_child(svp)
	scam = Camera3D.new(); scam.projection = Camera3D.PROJECTION_ORTHOGONAL; scam.size = 9.4; scam.near = 0.1; scam.far = 20.0; scam.cull_mask = 2; var e2 = Environment.new(); e2.background_mode = Environment.BG_COLOR; e2.background_color = Color.WHITE; scam.environment = e2; svp.add_child(scam)
	scam.look_at_from_position(c + sd * 10.0, c); var vt = scam.global_transform.affine_inverse()
	var fit = Transform3D(Basis(Vector3(1.0 / 9.4, 0, 0), Vector3(0, -1.0 / 9.4, 0), Vector3(0, 0, -1.0 / 20.0)), Vector3(0.5, 0.5, 0))
	get_viewport().disable_3d = not OS.has_feature("editor")
	com = {"grid": t3, "atlas": at, "smap": svp.get_texture(), "sunm": Projection(fit * vt), "sund": sd, "sunc": Vector3(R.sunc[0], R.sunc[1], R.sunc[2]), "rsize": RS, "gdim": Vector3(g[0], g[1], g[2]), "c0": Vector3(R.c0[0], R.c0[1], R.c0[2])}
	for r in raw:
		var p = r[0]; var mi = MeshInstance3D.new(); mi.mesh = r[1]; add_child(mi); _depth(mi, null)
		if p.m == "plane":
			var m = ShaderMaterial.new(); m.shader = load("res://shell.gdshader"); _sp(m, {"lm": lms[p.n], "o": Vector3(p.o[0], p.o[1], p.o[2]), "ua": Vector3(p.ua[0], p.ua[1], p.ua[2]), "va": Vector3(p.va[0], p.va[1], p.va[2]), "sz": Vector2(p.sz[0], p.sz[1])}); mi.material_override = m; shell[p.n] = mi
		else: var tmt = _mat("white", null).duplicate(); tmt.set_shader_parameter("bk", 0.3); mi.material_override = tmt; trim[p.n] = mi
	sky = MeshInstance3D.new(); var sp = SphereMesh.new(); sp.radius = 40; sp.height = 80; sky.mesh = sp; var km = ShaderMaterial.new(); km.shader = load("res://sky.gdshader"); km.set_shader_parameter("u0", R.u0); km.set_shader_parameter("rsize", RS)
	if tex.has("sky"): km.set_shader_parameter("t", tex.sky.d)
	sky.material_override = km; add_child(sky); _shell_look(); var vz = get_viewport().get_visible_rect().size
	if vz.x < vz.y * 0.8: gd = 6.0; dist = 6.0; gt.x = 1.0; tgt.x = 1.0
	_cam(); emit("roomready", {})
func _half(b, w, h, img = false):
	var im = Image.create_from_data(int(w), int(h), false, Image.FORMAT_RGBH, b); im.convert(Image.FORMAT_RGBAH); return im if img else ImageTexture.create_from_image(im)
func _depth(mi, leaf):
	var s = MeshInstance3D.new(); s.mesh = mi.mesh; s.layers = 2; mi.add_child(s)
	for i in s.mesh.get_surface_count():
		var lf = leaf[i] if leaf != null else null; var key = "z" + str(lf)
		if not mcache.has(key):
			var m = ShaderMaterial.new(); m.shader = load("res://depth.gdshader"); m.set_shader_parameter("sunm", com.sunm); mcache[key] = m
			if lf: m.set_shader_parameter("leaf", true); m.set_shader_parameter("td", tex[lf].d)
		s.set_surface_override_material(i, mcache[key])
	return s
func _shell_look():
	for n in shell:
		var m = shell[n].material_override
		if n == "floor": var f = mats["floor%d" % floorn]; m.set_shader_parameter("td", tex[f.t].d); m.set_shader_parameter("tn", tex[f.t].n); m.set_shader_parameter("rep", f.rep); m.set_shader_parameter("wood", true); m.set_shader_parameter("rk", 1.15); m.set_shader_parameter("nk", 0.8)
		else:
			var c = (wallc if n != "ceil" else Color("#f4f3f0")).srgb_to_linear(); m.set_shader_parameter("col", Vector3(c.r, c.g, c.b) * 1.45); m.set_shader_parameter("td", tex.wall.d); m.set_shader_parameter("tn", tex.wall.n); m.set_shader_parameter("rep", 1.2); m.set_shader_parameter("nk", 0.35)

# ---------- things in the room
func _new(id, tint, u = 0):
	if u == 0: u = uid
	uid = maxi(uid, u + 1); var df = defs[id]; 
	if tint == null and df.has("t"): tint = df.t[0]
	var n = Node3D.new(); add_child(n); var it = {"u": u, "id": id, "k": df.k, "t": tint, "n": n, "yaw": 0.0, "tip": Basis.IDENTITY, "p": 0, "wl": -1}; items[u] = it
	if assets.has(id): _dress(it)
	else: 
		if not need.has(id):
			need[id] = []
			if js_g: js_g.need(id)
		need[id].append(u)
	return it
func _dress(it):
	for c in it.n.get_children(): c.queue_free()
	var a = assets[it.id]; var mi = MeshInstance3D.new(); mi.mesh = a.mesh; var lf = []; it.n.add_child(mi); var solid = false; var tinted = false
	for i in a.mats.size():
		var nm = a.mats[i]; var main = nm == _main(a.mats, it.id); mi.set_surface_override_material(i, _mat(nm, it.t if main or (it.id == "bed" and nm in ["linen", "velvet"]) else null)); lf.append(nm.trim_prefix("@").trim_suffix("!") if nm.ends_with("!") else null)
		if not (mats.has(nm) and mats[nm].has("glass")): solid = true
	it.mi = mi
	if solid: it.z = _depth(mi, lf)
	if a.shw != null:
		var q = MeshInstance3D.new(); var pm = PlaneMesh.new(); pm.size = Vector2(a.shw[2], a.shw[3]); q.mesh = pm; var m = ShaderMaterial.new(); m.shader = load("res://contact.gdshader"); m.set_shader_parameter("t", a.sh); m.set_shader_parameter("k", 0.92 if solid else 0.4); m.render_priority = 1; q.material_override = m; it.n.add_child(q); it.sh = q
	_place(it); sm_dirty = 2
func _main(ms, id):
	for m in ["linen", "velvet", "teddy", "knit", "cotton", "cord", "terry", "denim", "wool", "canvas", "enamel", "card", "ceramic", "white", "shade"]: if m in ms: return m
	return ms[0]
func ext(it) -> AABB:   # box around the piece as it is turned, relative to its spot
	var a = assets.get(it.id)
	if a == null: var s = defs[it.id].s; return AABB(Vector3(-s[0] / 2, 0, -s[2] / 2), Vector3(s[0], s[1], s[2]))
	return Transform3D(it.n.basis, Vector3.ZERO) * AABB(a.lo, a.sp)
func _place(it):
	it.n.basis = Basis(Vector3.UP, it.yaw) * it.tip
	if it.has("sh"): it.sh.position = Vector3(assets[it.id].shw[0] + assets[it.id].shw[2] / 2.0, 0.004, assets[it.id].shw[1] + assets[it.id].shw[3] / 2.0); it.sh.visible = it.tip.is_equal_approx(Basis.IDENTITY) and it.wl < 0
	sm_dirty = 2
func kids(u) -> Array:
	var o = []
	for k in items:
		if items[k].p == u: o.append(k); o.append_array(kids(k))
	return o
func ray(sp):
	var vs = get_viewport().get_visible_rect().size; var q = cam.get_camera_projection().inverse() * Vector4(sp.x / vs.x * 2.0 - 1.0, 1.0 - sp.y / vs.y * 2.0, 0.0, 1.0)
	return [cam.global_position, (cam.global_basis * (Vector3(q.x, q.y, q.z) / q.w)).normalized()]
func _hit(o, d, skip = [], far = 60.0):   # nearest thing along a ray
	var best = far; var res = null
	for u in items:
		if u in skip: continue
		var it = items[u]
		if not it.n.visible or not assets.has(it.id) or it.has("settle"): continue
		var a = assets[it.id]; var inv = it.n.global_transform.affine_inverse(); var lo = inv * o; var ld = inv.basis * d
		if not AABB(a.lo, a.sp).grow(0.01).has_point(lo) and AABB(a.lo, a.sp).grow(0.01).intersects_ray(lo, ld) == null: continue
		var h = a.tri.intersect_ray(lo, ld)
		if not h.is_empty():
			var p = it.n.global_transform * h.position; var t = (p - o).dot(d)
			if t > 0.0 and t < best:
				best = t; var n = (it.n.global_basis * h.normal).normalized(); res = {"u": u, "p": p, "n": n if n.dot(d) < 0.0 else -n, "t": t, "lp": h.position}
	return res
func _down(p: Vector3, skip):
	var h = _hit(p, Vector3.DOWN, skip, p.y + 0.01); return h if h != null else {"u": 0, "p": Vector3(p.x, 0, p.z), "n": Vector3.UP}
func _walls(o, d):   # where a ray leaves the room: 0 back 1 left 2 front 3 right 4 ceiling 5 floor
	var h = RS * 0.5; var best = 99.0; var r = {"w": 5, "p": Vector3.ZERO}
	for w in [[0, Vector3(0, 0, 1), -h.z], [1, Vector3(1, 0, 0), -h.x], [2, Vector3(0, 0, -1), -h.z], [3, Vector3(-1, 0, 0), -h.x], [4, Vector3(0, -1, 0), -RS.y], [5, Vector3(0, 1, 0), 0.0]]:
		var dn = d.dot(w[1]); if dn > -0.0001: continue
		var t = (w[2] - o.dot(w[1])) / dn
		if t > 0.0 and t < best:
			var p = o + d * t
			if absf(p.x) <= h.x + 0.01 and absf(p.z) <= h.z + 0.01 and p.y > -0.01 and p.y < RS.y + 0.01: best = t; r = {"w": w[0], "p": p, "t": t, "n": w[1]}
	return r
const WY = [0.0, PI / 2, PI, -PI / 2]
func _clamp(it, p: Vector3):
	var e = ext(it); var h = RS * 0.5
	for i in [0, 2]:
		var a = -h[i] - e.position[i] + 0.017; var b = h[i] - e.end[i] - 0.017
		p[i] = clampf(p[i], a, b) if a < b else (a + b) / 2.0
	p.y = clampf(p.y, 0.0, maxf(0.0, RS.y - e.end.y)); return p
func _aim(it, sp: Vector2):   # put a piece where the finger points
	var r = ray(sp); var o = r[0]; var d = r[1]; var skip = [it.u] + kids(it.u); var w = _walls(o, d); it.p = 0; var was = it.wl; it.wl = -1
	if it.k == "c":
		var y = RS.y; var t = (y - o.y) / d.y if d.y > 0.03 else 5.0; var p = o + d * clampf(t, 0.5, 7.0); it.tip = Basis.IDENTITY; _place(it); p = _clamp(it, p); p.y = y; it.n.position = p; return
	var h = _hit(o, d, skip, w.get("t", 60.0) + 0.01)
	if it.k == "w" or (it.k == "h" and w.w < 4 and (h == null or items[h.u].k == "w")):
		if w.w > 3: 
			var q = w.p; var hh = RS * 0.5; var di = [q.z + hh.z, q.x + hh.x, hh.z - q.z, hh.x - q.x]; var i = di.find(di.min()); w = {"w": i, "p": Vector3(q.x, 0.4 if w.w == 5 else 2.3, q.z), "n": [Vector3(0, 0, 1), Vector3(1, 0, 0), Vector3(0, 0, -1), Vector3(-1, 0, 0)][i]}
		it.yaw = WY[w.w]; it.wl = w.w; it.tip = Basis.IDENTITY; _place(it); var p = w.p; var e = ext(it)
		if it.k == "h": p.y -= e.end.y - 0.02
		if it.k == "h" or it.id == "coat": 
			var bd = 0.22
			for u in items:
				if not (items[u].id in ["hook", "hooks", "peg"]): continue
				for hp in ([Vector3(0, 0.02, 0.05)] if items[u].id == "hook" else [-0.28, -0.14, 0.0, 0.14, 0.28].map(func(x): return Vector3(x, 0.02, 0.07)) if items[u].id == "hooks" else [-0.35, -0.25, -0.15, 0.25, 0.35].map(func(x): return Vector3(x, 0.17, 0.07))):
					var g = items[u].n.global_transform * hp; var c = p + Vector3(0, e.end.y - 0.02, 0)
					if g.distance_to(c) < bd: bd = g.distance_to(c); p = Vector3(g.x, g.y - e.end.y + 0.02, g.z) - w.n * 0.03; it.p = u
		var ax = 0 if w.w in [0, 2] else 2; var lim = RS[ax] / 2.0; p[ax] = clampf(p[ax], -lim - e.position[ax], lim - e.end[ax]); p.y = clampf(p.y, -e.position.y if e.size.y < RS.y else 0.0, RS.y - e.end.y)
		if it.k == "h" and it.p == 0: p += w.n * (e.size[2 if ax == 0 else 0] / 2.0)
		it.n.position = p; return
	_place(it)
	var p: Vector3; var on = 0
	if h != null:
		on = h.u; p = h.p; var b = items[on]; var L = assets[b.id].levels
		if h.n.y < 0.6 and L.size() and b.tip.is_equal_approx(Basis.IDENTITY):   # pointed at the front of a shelf, bin or drawer unit: go inside
			var lp = h.lp; var pick = null
			for l in L: if l.y <= lp.y + 0.03 and (pick == null or l.y > pick.y): pick = l
			if pick == null: pick = L[0]
			var av = []; var me = ext(it).size; var mr = minf(me.x, me.z)
			for u in items:   # leave room for what is already on this shelf or in this bin
				if items[u].p != on or u in skip: continue
				var q = b.n.global_transform.affine_inverse() * items[u].n.global_position; var es = ext(items[u]).size
				if absf(q.y - pick.y) < 0.12: av.append(Vector3(q.x, q.z, (mr + minf(es.x, es.z)) * 0.46))
			var want = lp - (b.n.global_basis.inverse() * h.n) * minf(0.5 * minf(assets[b.id].sp.x, assets[b.id].sp.z), 0.16)
			var c = _cell(pick, want, av)
			if c == null:   # full: rest on top of the others
				c = _cell(pick, want)
				if c != null:
					var top = _down(b.n.global_transform * (c + Vector3(0, 0.28, 0)), skip)
					if top.u and items[top.u].p == on: c = b.n.global_transform.affine_inverse() * top.p
			if c != null: p = b.n.global_transform * c
		elif h.n.y < 0.6: p = h.p - h.n * 0.03; p = _down(Vector3(p.x, h.p.y + 0.25, p.z), skip).p
	else: p = w.p; if w.w < 4: p.y = 0.0
	if on == 0 and w.w < 4 and w.w != was and defs[it.id].g in ["Seating", "Storage", "Tables", "Beds", "Electronics"] and last_wall != w.w: it.yaw = WY[w.w]; last_wall = w.w; _place(it)
	var y0 = p.y; p = _clamp(it, p)
	if on == 0: p.y = 0.0
	if it.k == "f" and it.id.begins_with("rug") == false and on == 0:
		var dn = _down(Vector3(p.x, 0.06, p.z), skip)
		if dn.u and items[dn.u].id.begins_with("rug"): p.y = dn.p.y; on = dn.u
	if absf(p.y - y0) > 0.4 and on: p.y = y0
	p.y -= ext(it).position.y; it.p = on; it.n.position = p
func _cell(l, lp, avoid = []):   # nearest usable spot on a shelf level
	var i = clampi(int((lp.x - l.x) / l.s), 0, int(l.nx) - 1); var j = clampi(int((lp.z - l.z) / l.s), 0, int(l.nz) - 1); var best = 1e9; var r = null
	for y in range(int(l.nz)): 
		for x in range(int(l.nx)):
			var c = l.c[y * int(l.nx) + x]
			if c == 255: continue
			var cx = l.x + (x + 0.5) * l.s; var cz = l.z + (y + 0.5) * l.s; var bad = false
			for v in avoid: if (cx - v.x) * (cx - v.x) + (cz - v.y) * (cz - v.y) < v.z * v.z: bad = true; break
			if bad: continue
			var q = (x - i) * (x - i) + (y - j) * (y - j)
			if q < best: best = q; r = Vector3(l.x + (x + 0.5) * l.s, l.y + c * 0.0005, l.z + (y + 0.5) * l.s)
	return r
func _settle(it):   # let go: drop onto whatever is underneath
	it.erase("settle")
	if it.k in "wc" or it.wl >= 0: return
	var p = it.n.position; var e = ext(it); var h = _down(p + Vector3(0, e.position.y + 0.05, 0), [it.u] + kids(it.u)); p.y = h.p.y - e.position.y; it.p = h.u; it.n.position = _clamp(it, p) if e.position.y > -0.001 else p; sm_dirty = 2

# ---------- what the buttons do
func _spawn_drag(id, sp, t):
	var it = _new(id, t); last_wall = -1; drag_uid = it.u; grab = Vector2(0, -26 * px); mode = "tray"; _select(it.u); emit("dragging", {"on": 1}); _drag(sp)
func _drag(sp):
	var it = items.get(drag_uid)
	if it == null: return
	var old = it.n.global_transform; var ks = kids(it.u); var rel = []
	for k in ks: rel.append(old.affine_inverse() * items[k].n.global_transform)
	_aim(it, sp + grab); _carry(it, ks, rel, old); _sel_box(); sm_dirty = 2; wake = 30
func _carry(it, ks, rel, old):
	for i in ks.size():
		var k = items[ks[i]]; var nt = it.n.global_transform * rel[i]; k.n.global_transform = nt; k.yaw += Basis(old.basis.inverse() * it.n.global_basis).get_euler().y
func _end_drag(cancel):
	var it = items.get(drag_uid); drag_uid = 0; mode = ""; emit("dragging", {"on": 0})
	if it == null: return
	if cancel: _erase(it.u); _select(0); return
	emit("drop", {"n": 1 if it.p else 0}); _changed()
func _add_center(id, t):
	var it = _new(id, t); last_wall = -1; var vs = get_viewport().get_visible_rect().size; var y = {"w": 0.42, "c": 0.12}.get(it.k, 0.8) * (1.0 - low); _aim(it, vs * Vector2(0.5 + randf_range(-0.12, 0.12), y)); _select(it.u); emit("drop", {"n": 0}); _changed()
func _turn(a):
	var it = items.get(sel)
	if it == null: return
	var ks = kids(sel); var rel = []; var old = it.n.global_transform
	for k in ks: rel.append(old.affine_inverse() * items[k].n.global_transform)
	if it.k == "w" or it.wl >= 0: it.tip = Basis(Vector3(0, 0, 1), -a) * it.tip
	else: it.yaw += a
	_place(it)
	if it.k == "f": var p = _clamp(it, it.n.position); p.y = it.n.position.y; it.n.position = p
	_carry(it, ks, rel, old); _sel_box(); _changed()
func _tip():
	var it = items.get(sel)
	if it == null or it.k in "wc": return
	var y = it.n.position.y + ext(it).position.y; it.tip = Basis(Vector3(1, 0, 0), PI / 2) * it.tip; it.wl = -1; _place(it); it.n.position.y = y - ext(it).position.y; it.n.position = Vector3(it.n.position.x, it.n.position.y, it.n.position.z); _sel_box(); _changed()
func _tint(c):
	var it = items.get(sel); if it: it.t = c; _dress(it); _changed()
func _copy():
	var it = items.get(sel)
	if it == null: return
	var n = _new(it.id, it.t); n.yaw = it.yaw; n.tip = it.tip; n.wl = it.wl; n.p = it.p; _place(n); var e = ext(it); var s = cam.global_basis.x; s.y = 0; s = s.normalized() * (e.size.x * absf(s.x) + e.size.z * absf(s.z) + 0.02)
	if it.wl >= 0: var ax = [Vector3(1, 0, 0), Vector3(0, 0, 1)][it.wl % 2]; s = ax * signf(ax.dot(cam.global_basis.x)) * (absf(e.size.dot(ax)) + 0.03)
	var p = _clamp(n, it.n.position + s); p.y = it.n.position.y; n.n.position = p
	if n.wl < 0 and n.k != "c": _settle(n)
	_select(n.u); emit("drop", {"n": 0}); _changed()
func _erase(u):
	var ks = []
	for k in items: if items[k].p == u: ks.append(k)
	items[u].n.queue_free(); items[u].n.visible = false; items.erase(u); sm_dirty = 2
	for k in ks:
		if items[k].k in "fh": items[k].wl = -1; _settle(items[k])
func _delete():
	if items.has(sel): _erase(sel); _select(0); _changed()
func _pile(ids):
	var c = _walls(cam.global_position, ray(get_viewport().get_visible_rect().size * Vector2(0.5, (1.0 - low) * 0.74))[1]).p; c = Vector3(clampf(c.x, -1.9, 1.9), 0, clampf(c.z, -1.2, 1.6)); var us = []; _select(0)
	for id in ids:
		var it = _new(id, null if not defs[id].has("t") else defs[id].t.pick_random()); it.n.visible = false; it.yaw = randf() * TAU; it.tip = Basis(Vector3(randf() - 0.5, 0, randf() - 0.5).normalized(), randf_range(0.2, 1.25) if randf() < 0.6 else 0.0); us.append(it.u)
	for n in 75:
		if need.is_empty(): break
		await get_tree().create_timer(0.2).timeout
	var i = 0
	for u in us:   # biggest first, each one landing on the heap so far
		i += 1
		if not items.has(u): continue
		var it = items[u]; _place(it); var r = sqrt(randf()) * lerpf(0.75, 0.5, float(i) / us.size()); var a = randf() * TAU; var e = ext(it); var ys = []
		it.n.position = _clamp(it, Vector3(c.x + cos(a) * r, 0.0, c.z + sin(a) * r)); var top = 0; var ty = -1.0
		for o in [Vector2.ZERO, Vector2(0.28, 0), Vector2(-0.28, 0), Vector2(0, 0.28), Vector2(0, -0.28)]:
			var h = _down(it.n.position + Vector3(o.x * e.size.x, 1.6, o.y * e.size.z), [u]); ys.append(h.p.y)
			if h.p.y > ty: ty = h.p.y; top = h.u
		ys.sort(); it.n.position.y = ys[2] - e.position.y; it.p = top if ys[2] > 0.01 else 0; it.n.visible = true; sm_dirty = 2; wake = 30
		if i % 4 == 1: emit("drop", {"n": i % 8 / 4})
		await get_tree().create_timer(0.045).timeout
	_changed()
func _select(u):
	sel = u; _sel_box(); var it = items.get(u); emit("sel", {} if it == null else {"id": it.id, "t": it.t, "k": it.k})
func _sel_box():
	var it = items.get(sel); sel_q.visible = it != null
	if it == null: return
	var e = ext(it); var m = sel_q.material_override
	if it.wl >= 0 or it.k == "w":
		var ax = 0 if it.wl in [0, 2] else 2; var s = Vector2(e.size[ax] + 0.12, e.size.y + 0.12); sel_q.basis = Basis(Vector3.UP, WY[maxi(it.wl, 0)]) * Basis(Vector3.RIGHT, PI / 2) * Basis.from_scale(Vector3(s.x, 1, s.y)); m.set_shader_parameter("sz", s); sel_q.position = it.n.position + e.get_center()
	else:
		var s = Vector2(e.size.x + 0.14, e.size.z + 0.14); sel_q.basis = Basis.from_scale(Vector3(s.x, 1, s.y)); m.set_shader_parameter("sz", s); sel_q.position = it.n.position + Vector3(e.get_center().x, (e.position.y if it.k != "c" else e.end.y) + 0.01, e.get_center().z)
func state():
	var o = []
	for u in items: var i = items[u]; var q = i.n.global_basis.get_rotation_quaternion(); var p = i.n.position; o.append([u, i.id, i.t, [snappedf(p.x, 0.001), snappedf(p.y, 0.001), snappedf(p.z, 0.001)], snappedf(i.yaw, 0.0001), [snappedf(q.x, 0.0001), snappedf(q.y, 0.0001), snappedf(q.z, 0.0001), snappedf(q.w, 0.0001)], i.p, i.wl])
	return {"i": o, "w": "#" + wallc.to_html(false), "f": floorn}
func _changed(): emit("state", state())
func _load(d):
	for u in items: items[u].n.queue_free()
	items = {}; need = {}; _select(0); wallc = Color(d.w); floorn = int(d.f); _shell_look()
	for e in d.i:
		if not defs.has(e[1]): continue
		var it = _new(e[1], e[2], int(e[0])); it.yaw = e[4]; it.wl = int(e[7]); it.p = int(e[6]); var q = Quaternion(e[5][0], e[5][1], e[5][2], e[5][3]).normalized(); it.tip = Basis(Vector3.UP, it.yaw).inverse() * Basis(q)
		if it.tip.get_rotation_quaternion().angle_to(Quaternion.IDENTITY) < 0.003: it.tip = Basis.IDENTITY
		it.n.position = Vector3(e[3][0], e[3][1], e[3][2])
		if d.get("settle", false) and it.k == "f": it.settle = true
		_place(it); if it.has("settle") and assets.has(it.id): _settle(it)
	sm_dirty = 3

# ---------- fingers
func _unhandled_input(ev):
	if thumb or R.is_empty(): return
	wake = 30
	if ev is InputEventMouseButton and ev.pressed and ev.button_index in [MOUSE_BUTTON_WHEEL_UP, MOUSE_BUTTON_WHEEL_DOWN]: gd = clampf(gd * (0.92 if ev.button_index == MOUSE_BUTTON_WHEEL_UP else 1.087), 0.9, 9.0)
	elif ev is InputEventScreenTouch:
		if ev.pressed:
			touches[ev.index] = ev.position
			if touches.size() == 1:
				start_p = ev.position; moved = false; mode = "tap"; var r = ray(ev.position); var w = _walls(r[0], r[1]); var h = _hit(r[0], r[1], [], w.get("t", 60.0) + 0.3); drag_uid = 0; var hu = h.u if h != null else 0; set_meta("hu", hu)
			elif touches.size() == 2: 
				if mode == "move": _end_drag(false)
				mode = "pinch"; var v = touches.values(); pinch = v[0].distance_to(v[1]); pinch_mid = (v[0] + v[1]) / 2.0
		else:
			touches.erase(ev.index)
			if mode == "tap" and not moved: _select(get_meta("hu"))
			elif mode == "move": _end_drag(false)
			if touches.is_empty(): mode = ""
			elif mode == "pinch": mode = "done"
	elif ev is InputEventScreenDrag and touches.has(ev.index):
		touches[ev.index] = ev.position
		if mode == "pinch" and touches.size() == 2:
			var v = touches.values(); var l = v[0].distance_to(v[1]); var m = (v[0] + v[1]) / 2.0; gd = clampf(gd * pinch / maxf(l, 1.0), 0.9, 9.0); var dm = (m - pinch_mid) * gd * 0.9 / get_viewport().get_visible_rect().size.y; var f = cam.global_basis.z; f.y = 0; f = f.normalized()
			gt += -cam.global_basis.x * dm.x + Vector3(0, dm.y * 0.5, 0) - f * dm.y * 0.9; gt = Vector3(clampf(gt.x, -2.9, 2.9), clampf(gt.y, 0.3, 2.0), clampf(gt.z, -2.4, 2.4)); pinch = l; pinch_mid = m
		elif mode in ["tap", "look", "move"]:
			if not moved and ev.position.distance_to(start_p) > 7.0 * px:
				moved = true; var hu = get_meta("hu")
				if hu and items.has(hu):
					mode = "move"; emit("dragging", {"on": 1}); drag_uid = hu; last_wall = items[hu].wl; _select(hu); var it = items[hu]; var e = ext(it); var q = it.n.position + (Vector3(0, e.position.y, 0) if it.wl < 0 and it.k != "w" else Vector3.ZERO)
					if it.wl >= 0 and it.k == "h": q.y += e.end.y
					grab = cam.unproject_position(q) - start_p
				else: mode = "look"
			if mode == "look": var s = 0.0042 / px; gy -= ev.relative.x * s; gp = clampf(gp + ev.relative.y * s * 0.8, -0.12, 1.25)
			elif mode == "move": _drag(ev.position)

func _cam():
	var vs = get_viewport().get_visible_rect().size; var asp = vs.x / maxf(vs.y, 1.0); cam.fov = clampf(rad_to_deg(2.0 * atan(tan(deg_to_rad(33.0)) / maxf(asp, 0.62))), 42.0, 74.0)
	var dir = Vector3(sin(yaw) * cos(pitch), sin(pitch), cos(yaw) * cos(pitch)); cam.position = tgt + dir * dist; cam.position.y = clampf(cam.position.y, 0.12, 6.5); cam.look_at(tgt); var kk = tan(deg_to_rad(cam.fov * 0.5)); cam.set_frustum(2.0 * kk * cam.near, Vector2(0, -kk * cam.near * low * 0.9), cam.near, cam.far)
	var c = cam.position; var h = RS * 0.5; var out = {"back": c.z < -h.z, "front": c.z > h.z, "left": c.x < -h.x, "right": c.x > h.x, "ceil": c.y > RS.y}
	for n in shell: if out.has(n): shell[n].visible = true
	for n in trim: trim[n].transparency = 0.0; _vis(trim[n], not out[n])
	var wn = ["back", "left", "front", "right"]
	for u in items:
		var it = items[u]
		if it.has("mi"): _vis(it.mi, not ((it.wl >= 0 and out[wn[it.wl]]) or (it.k == "c" and out.ceil)))
func _vis(mi, v): mi.layers = 1 if v else 0
func _process(dt):
	if R.is_empty() or thumb: return
	var k = 1.0 - exp(-dt * 14.0); yaw = lerpf(yaw, gy, k); pitch = lerpf(pitch, gp, k); dist = lerpf(dist, gd, k); tgt = tgt.lerp(gt, k); _cam()
	if absf(yaw - gy) + absf(pitch - gp) + absf(dist - gd) > 0.001: wake = 20
	if sm_dirty > 0: sm_dirty -= 1; svp.render_target_update_mode = SubViewport.UPDATE_ONCE
	wake -= 1; Engine.max_fps = 0 if wake > 0 else 12
	if wake > 0 and need.is_empty():
		fpsn += 1; fpst += dt
		if fpst > 2.0: 
			if fpsn / fpst < 27.0 and scale3 * px > 1.05: scale3 = maxf(scale3 * 0.85, 1.0 / px); get_viewport().scaling_3d_scale = scale3
			fpsn = 0; fpst = 0.0
	else: fpsn = 0; fpst = 0.0
func _thumb(d):
	thumb = true; get_viewport().disable_3d = false; cam.projection = Camera3D.PROJECTION_PERSPECTIVE; sel_q.visible = false; env.background_color = Color("#f3f1ed"); sky.visible = false
	for n in shell: shell[n].visible = false
	for n in trim: trim[n].visible = false
	for u in items: items[u].n.queue_free()
	items = {}; var it = _new(d.id, null); await get_tree().process_frame
	while not assets.has(d.id): await get_tree().process_frame
	it.n.position = Vector3(0, 0.9, 0)
	if it.has("sh"): it.sh.visible = false
	var e = ext(it); var c = it.n.position + e.get_center(); var r = e.size.length() / 2.0; cam.fov = 24.0; var dir = Vector3(0.45, 0.32, 1.0) if it.k != "w" else Vector3(0.3, 0.08, 1.0)
	if e.size.y < 0.06: dir.y = 0.9
	cam.position = c + dir.normalized() * r / sin(deg_to_rad(12.0)) * 0.93; cam.near = maxf(0.01, r); cam.look_at(c); svp.render_target_update_mode = SubViewport.UPDATE_ONCE
	for i in 3: await get_tree().process_frame
	emit("thumbok", {"id": d.id})
func _debug():
	var o = []
	for u in items: var p = cam.unproject_position(items[u].n.position + ext(items[u]).get_center()) / px; o.append({"u": u, "id": items[u].id, "x": p.x, "y": p.y, "pos": [items[u].n.position.x, items[u].n.position.y, items[u].n.position.z], "p": items[u].p, "wl": items[u].wl, "yaw": items[u].yaw})
	return {"items": o, "sel": sel, "fps": Engine.get_frames_per_second(), "scale": scale3, "need": need.size(), "view": [yaw, pitch, dist, tgt.x, tgt.y, tgt.z]}
