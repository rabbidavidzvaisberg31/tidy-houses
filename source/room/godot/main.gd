extends Node3D
## A room you can do anything in. The page (index.html) loads files and draws the menus; this file owns the 3D room.
const LAMPS = {   # bulb position, kind of shade (0 bare, 1 solid, 2 fabric), strength, which way it points
	"flamp": [Vector3(0, 1.37, 0), 2.0, 1.5], "arc": [null, 1.0, 2.6], "tlamp": [Vector3(0, 0.34, 0), 2.0, 0.8], "pend": [null, 1.0, 2.6], "globe": [Vector3(0, -0.8, 0), 0.0, 2.0],
	"chand": [Vector3(0, -0.45, 0), 0.0, 2.6], "dlamp": [Vector3(0.013, 0.75, -0.2), 1.0, 1.1, Vector3(0, -0.94, -0.34)], "candle": [Vector3(0, 0.1, 0), 0.0, 0.09], "candst": [Vector3(0, 0.236, 0), 0.0, 0.09]}
const GLOW = {"shade": 0.85, "glow": 3.0, "@globe0": 0.9, "@globe2": 3.0, "@chand1": 3.0, "@chand0": 0.7, "@dlamp1": 3.0}
const MIRRORS = {"mirr": Vector3(0, 0, 1), "mirg": Vector3(0, 0, 1), "mirf": Vector3(0, 0.0998334, 0.9950042)}
# time of day: when, daylight, sun, sky, glow at the horizon, sun height and direction (degrees), how far your eyes adapt
const DAY = [[0.0, Vector3(0.62, 0.57, 0.57), Vector3(0.72, 0.46, 0.25), Vector3(0.92, 0.78, 0.70), Vector3(0.45, 0.25, 0.12), 13.0, 60.0, 1.08], [0.3, Vector3.ONE, Vector3.ONE, Vector3.ONE, Vector3.ZERO, 31.51, 46.8, 1.0],
	[0.62, Vector3(0.56, 0.43, 0.37), Vector3(0.72, 0.32, 0.12), Vector3(0.80, 0.52, 0.38), Vector3(0.95, 0.36, 0.10), 10.0, 32.0, 1.15], [0.8, Vector3(0.11, 0.13, 0.22), Vector3.ZERO, Vector3(0.13, 0.17, 0.33), Vector3(0.22, 0.09, 0.09), 5.0, 28.0, 1.5], [1.0, Vector3(0.02, 0.027, 0.052), Vector3.ZERO, Vector3(0.010, 0.016, 0.042), Vector3.ZERO, 5.0, 28.0, 1.7]]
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
var allm = []; var sunmats = []; var lit_n = -1; var lsv = []; var day = {"t": 0.3, "b": 0.0, "w": 0.0, "k": 1.0}; var rot = {}; var finger = Vector2(); var blob: Texture2D; var white_env: Environment; var mir_n = 3
# what each camera sees: 1 everything, 2 sun shadows, 4 your eye only, 8 lamp shadows, 16 mirrors only

func _ready():
	get_viewport().msaa_3d = Viewport.MSAA_4X
	cam = Camera3D.new(); cam.near = 0.05; cam.far = 80; cam.cull_mask = 5; add_child(cam)
	var we = WorldEnvironment.new(); env = Environment.new(); env.background_mode = Environment.BG_COLOR; env.background_color = Color("#e9e6e1"); env.tonemap_mode = Environment.TONE_MAPPER_LINEAR; we.environment = env; add_child(we)
	sel_q = MeshInstance3D.new(); var q = PlaneMesh.new(); q.size = Vector2.ONE; sel_q.mesh = q; var sm = ShaderMaterial.new(); sm.shader = load("res://sel.gdshader"); sm.render_priority = 20; sel_q.material_override = sm; sel_q.visible = false; sel_q.layers = 4; add_child(sel_q)
	var g = Gradient.new(); g.set_color(0, Color(0.35, 0.35, 0.35)); g.set_color(1, Color.WHITE); g.add_point(0.45, Color(0.6, 0.6, 0.6)); var gt2 = GradientTexture2D.new(); gt2.gradient = g; gt2.width = 64; gt2.height = 64; gt2.fill = GradientTexture2D.FILL_RADIAL; gt2.fill_from = Vector2(0.5, 0.5); gt2.fill_to = Vector2(1.0, 0.5); blob = gt2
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
		"rot": _rot(d)
		"straight": _straight()
		"lamp": _lamp(d)
		"light":
			for k in day: day[k] = float(d.get(k, day[k]))
			_light()
			if d.get("done", false): _changed()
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
	allm.append(m)
	for k in com: m.set_shader_parameter(k, com[k])
	for k in extra: m.set_shader_parameter(k, extra[k])
func _mat(name: String, tint, on = false):
	var leaf = name.ends_with("!"); var own = name.begins_with("@"); var gl = GLOW.get(name, 0.0) if on else 0.0; var key = name + "|" + str(tint) + ("*" if gl > 0.0 else "")
	if mcache.has(key): return mcache[key]
	var m = ShaderMaterial.new(); var c = Vector3.ONE; var tc = Color(tint).srgb_to_linear() if tint != null else Color.WHITE; var tv = Vector3(tc.r, tc.g, tc.b)
	if own:
		m.shader = load("res://leaf.gdshader" if leaf else "res://item.gdshader"); var t = tex[name.trim_prefix("@").trim_suffix("!")]
		_sp(m, {"td": t.d, "tn": t.n, "tex": true, "own": true, "leaf": leaf, "col": tv * (1.0 if tint == null else 1.15), "glow": gl, "gm": Vector4(-0.62, -0.36, 0.2, 0) if name == "@chand0" else Vector4(-9, 9, -1, 0)})
	else:
		var d = mats[name]
		if d.has("glass"): m.shader = load("res://clear.gdshader"); m.render_priority = 5; _sp(m)
		else:
			m.shader = load("res://item.gdshader"); c = Vector3(d.c[0], d.c[1], d.c[2]) * tv; var e = {"col": c, "rough": d.r, "metal": d.m, "fab": d.fab, "rep": maxf(d.rep, 0.01), "glow": gl if GLOW.has(name) else d.get("glow", 0.0)}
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
	var a = {"mesh": am, "mats": ms, "tri": tm, "lo": Vector3(d.lo[0], d.lo[1], d.lo[2]), "sp": Vector3(d.sp[0], d.sp[1], d.sp[2]), "levels": L, "shw": d.shw, "hull": buf(d.hull).to_vector3_array()}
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
	
	svp = SubViewport.new(); svp.size = Vector2i(2048, 2048); svp.msaa_3d = Viewport.MSAA_DISABLED; svp.render_target_update_mode = SubViewport.UPDATE_ONCE; add_child(svp)
	scam = Camera3D.new(); scam.projection = Camera3D.PROJECTION_ORTHOGONAL; scam.size = 9.4; scam.near = 0.1; scam.far = 20.0; scam.cull_mask = 2; var e2 = Environment.new(); e2.background_mode = Environment.BG_COLOR; e2.background_color = Color.WHITE; scam.environment = e2; svp.add_child(scam)
	white_env = e2
	get_viewport().disable_3d = not OS.has_feature("editor")
	com = {"grid": t3, "atlas": at, "smap": svp.get_texture(), "rsize": RS, "gdim": Vector3(g[0], g[1], g[2]), "c0": Vector3(R.c0[0], R.c0[1], R.c0[2])}
	for r in raw:
		var p = r[0]; var mi = MeshInstance3D.new(); mi.mesh = r[1]; add_child(mi); _depth(mi, null)
		if p.m == "plane":
			var m = ShaderMaterial.new(); m.shader = load("res://shell.gdshader"); _sp(m, {"lm": lms[p.n], "o": Vector3(p.o[0], p.o[1], p.o[2]), "ua": Vector3(p.ua[0], p.ua[1], p.ua[2]), "va": Vector3(p.va[0], p.va[1], p.va[2]), "sz": Vector2(p.sz[0], p.sz[1])}); mi.material_override = m; shell[p.n] = mi
		else: var tmt = _mat("white", null).duplicate(); tmt.set_shader_parameter("bk", 0.3); mi.material_override = tmt; trim[p.n] = mi
	sky = MeshInstance3D.new(); var sp = SphereMesh.new(); sp.radius = 40; sp.height = 80; sky.mesh = sp; var km = ShaderMaterial.new(); km.shader = load("res://sky.gdshader"); km.set_shader_parameter("u0", R.u0); km.set_shader_parameter("rsize", RS)
	if tex.has("sky"): km.set_shader_parameter("t", tex.sky.d)
	sky.material_override = km; add_child(sky); _light(); _shell_look(); var vz = get_viewport().get_visible_rect().size
	if vz.x < vz.y * 0.8: gd = 6.0; dist = 6.0; gt.x = 1.0; tgt.x = 1.0
	_cam(); emit("roomready", {})
func _half(b, w, h, img = false):
	var im = Image.create_from_data(int(w), int(h), false, Image.FORMAT_RGBH, b); im.convert(Image.FORMAT_RGBAH); return im if img else ImageTexture.create_from_image(im)
func _depth(mi, leaf):
	var s = MeshInstance3D.new(); s.mesh = mi.mesh; s.layers = 10; mi.add_child(s)
	for i in s.mesh.get_surface_count():
		var lf = leaf[i] if leaf != null else null; var key = "z" + str(lf)
		if not mcache.has(key):
			var m = ShaderMaterial.new(); m.shader = load("res://depth.gdshader"); m.set_shader_parameter("sunm", com.get("sunm", Projection())); mcache[key] = m; sunmats.append(m)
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
	var n = Node3D.new(); add_child(n); var it = {"u": u, "id": id, "k": df.k, "t": tint, "n": n, "yaw": 0.0, "tip": Basis.IDENTITY, "p": 0, "wl": -1, "on": LAMPS.has(id)}; items[u] = it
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
		var nm = a.mats[i]; var main = nm == _main(a.mats, it.id); mi.set_surface_override_material(i, _mat(nm, it.t if main or (it.id == "bed" and nm in ["linen", "velvet"]) else null, it.on)); lf.append(nm.trim_prefix("@").trim_suffix("!") if nm.ends_with("!") else null)
		if not (mats.has(nm) and mats[nm].has("glass")): solid = true
	it.mi = mi
	if solid:
		it.z = _depth(mi, lf)
		if LAMPS.has(it.id): it.z.layers = 2
	if MIRRORS.has(it.id) and a.mats.has("mirror"): _glass(it, a)
	if it.on and it.id in ["candle", "candst"]:
		var f = MeshInstance3D.new(); var fm = SphereMesh.new(); fm.radius = 0.0055; fm.height = 0.03; fm.radial_segments = 12; fm.rings = 8; f.mesh = fm; f.position = LAMPS[it.id][0]; f.layers = 1; f.material_override = _mat("glow", null, true); it.n.add_child(f)
	if a.shw != null:
		var q = MeshInstance3D.new(); var pm = PlaneMesh.new(); pm.size = Vector2(a.shw[2], a.shw[3]); q.mesh = pm; var m = ShaderMaterial.new(); m.shader = load("res://contact.gdshader"); m.set_shader_parameter("t", a.sh); m.set_shader_parameter("k", 0.92 if solid else 0.4); m.render_priority = 1; q.material_override = m; it.n.add_child(q); it.sh = q
		var q2 = MeshInstance3D.new(); var pm2 = PlaneMesh.new(); pm2.size = Vector2.ONE; q2.mesh = pm2; var m2 = m.duplicate(); m2.set_shader_parameter("t", blob); q2.material_override = m2; q2.top_level = true; it.n.add_child(q2); it.sh2 = q2
	_place(it); sm_dirty = 2
func _main(ms, id):
	for m in ["linen", "velvet", "teddy", "knit", "cotton", "cord", "terry", "denim", "wool", "canvas", "enamel", "card", "ceramic", "white", "shade"]: if m in ms: return m
	return ms[0]
func ext(it) -> AABB:   # box around the piece as it is turned, relative to its spot
	var a = assets.get(it.id)
	if a == null: var s = defs[it.id].s; return AABB(Vector3(-s[0] / 2, 0, -s[2] / 2), Vector3(s[0], s[1], s[2]))
	if it.get("eb") == it.n.basis and it.get("ea") == it.id: return it.ev
	var b = it.n.basis; var lo = Vector3.ONE * 1e6; var hi = -lo
	for v in a.hull: var q = b * v; lo = lo.min(q); hi = hi.max(q)
	it.eb = b; it.ea = it.id; it.ev = AABB(lo, hi - lo); return it.ev
func _place(it):
	it.n.basis = Basis(Vector3.UP, it.yaw) * it.tip
	if it.has("sh"): it.sh.position = Vector3(assets[it.id].shw[0] + assets[it.id].shw[2] / 2.0, 0.004, assets[it.id].shw[1] + assets[it.id].shw[3] / 2.0); it.sh.visible = it.tip.is_equal_approx(Basis.IDENTITY) and it.wl < 0; it.sh2.visible = not it.sh.visible and it.wl < 0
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
	var r = ray(sp); var o = r[0]; var d = r[1]; var skip = [it.u] + kids(it.u); var w = _walls(o, d); var hung = it.has("pre") or _peg_of(it) != null; var was = it.wl; var was0 = it.wl
	if _to_peg(it, sp, skip): return
	if it.k == "h":   # the finger decides: over the floor means put it down
		var fr = ray(finger); var fw = _walls(fr[0], fr[1])
		if fw.w == 5: o = fr[0]; d = fr[1]; w = fw
	if hung:   # taken off a peg: back to how it was before
		if it.has("pre"): it.tip = it.pre[0]; it.yaw = it.pre[1]; it.erase("pre")
		else: it.tip = Basis.IDENTITY
		was = -1
	it.p = 0; it.wl = -1
	if it.k == "c":
		var y = RS.y; var t = (y - o.y) / d.y if d.y > 0.03 else 5.0; var p = o + d * clampf(t, 0.5, 7.0); _place(it); p = _clamp(it, p); p.y = y - ext(it).end.y; it.n.position = p; return
	var h = _hit(o, d, skip, w.get("t", 60.0) + 0.01)
	if it.k == "w" or (it.k == "h" and w.w < 4 and (h == null or items[h.u].k == "w")):
		if w.w > 3: 
			var q = w.p; var hh = RS * 0.5; var di = [q.z + hh.z, q.x + hh.x, hh.z - q.z, hh.x - q.x]; var i = di.find(di.min()); w = {"w": i, "p": Vector3(q.x, 0.4 if w.w == 5 else 2.3, q.z), "n": [Vector3(0, 0, 1), Vector3(1, 0, 0), Vector3(0, 0, -1), Vector3(-1, 0, 0)][i]}
		if it.k == "h" and was < 0: it.tip = _hang(it)[0] if assets.has(it.id) else Basis.IDENTITY
		it.yaw = WY[w.w]; it.wl = w.w; _place(it); var p = w.p
		if it.k == "h": p.y -= ext(it).end.y - 0.02
		it.n.position = p; _fit(it, 0.0); return
	if it.k == "h" and was0 >= 0 and not hung: it.tip = Basis.IDENTITY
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
func _end_drag(cancel):
	var it = items.get(drag_uid); drag_uid = 0; mode = ""; emit("dragging", {"on": 0})
	if it == null: return
	if cancel: _erase(it.u); _select(0); return
	emit("drop", {"n": 1 if it.p else 0}); _where(); _changed()
func _add_center(id, t):
	var it = _new(id, t); last_wall = -1; var vs = get_viewport().get_visible_rect().size; var y = {"w": 0.42, "c": 0.12}.get(it.k, 0.8) * (1.0 - low); _aim(it, vs * Vector2(0.5 + randf_range(-0.12, 0.12), y)); _select(it.u); emit("drop", {"n": 0}); _changed()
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
func _tint(c):
	var it = items.get(sel); if it: it.t = c; _dress(it); _changed()
func _copy():
	var it = items.get(sel)
	if it == null: return
	var n = _new(it.id, it.t); n.yaw = it.yaw; n.tip = it.tip; n.wl = it.wl; n.p = it.p; n.on = it.on; _place(n)
	if LAMPS.has(it.id) and assets.has(it.id): _dress(n)
	var e = ext(it); var s = cam.global_basis.x; s.y = 0; s = s.normalized() * (e.size.x * absf(s.x) + e.size.z * absf(s.z) + 0.02)
	if it.wl >= 0: var ax = [Vector3(1, 0, 0), Vector3(0, 0, 1)][it.wl % 2]; s = ax * signf(ax.dot(cam.global_basis.x)) * (absf(e.size.dot(ax)) + 0.03)
	var p = _clamp(n, it.n.position + s); p.y = it.n.position.y; n.n.position = p
	if n.wl < 0 and n.k != "c": _settle(n)
	_select(n.u); emit("drop", {"n": 0}); _changed()
func _erase(u):
	var ks = []
	for k in items: if items[k].p == u: ks.append(k)
	items[u].n.queue_free(); items[u].n.visible = false; items.erase(u); sm_dirty = 2
	for k in ks:
		if items[k].k in "fh":
			var q = items[k]
			if q.wl >= 0 or q.has("pre"): q.tip = q.pre[0] if q.has("pre") else Basis.IDENTITY; q.erase("pre"); q.wl = -1; _place(q)
			_settle(q)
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
	sel = u; _sel_box(); var it = items.get(u); emit("sel", {} if it == null else {"u": it.u, "id": it.id, "t": it.t, "k": it.k, "lamp": LAMPS.has(it.id), "on": it.on}); _where()
func _where():   # lets the page keep its buttons off the selected piece
	var it = items.get(sel)
	if it == null: return
	var e = ext(it); var hi = -1e6
	for i in 8: var p = it.n.position + e.get_endpoint(i); if not cam.is_position_behind(p): hi = maxf(hi, cam.unproject_position(p).y)
	emit("where", {"y": hi / px})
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
	for u in items: var i = items[u]; var q = i.n.global_basis.get_rotation_quaternion(); var p = i.n.position; o.append([u, i.id, i.t, [snappedf(p.x, 0.001), snappedf(p.y, 0.001), snappedf(p.z, 0.001)], snappedf(i.yaw, 0.0001), [snappedf(q.x, 0.0001), snappedf(q.y, 0.0001), snappedf(q.z, 0.0001), snappedf(q.w, 0.0001)], i.p, i.wl, 1 if i.on else 0])
	return {"i": o, "w": "#" + wallc.to_html(false), "f": floorn, "l": day.duplicate()}
func _changed(): emit("state", state())
func _load(d):
	for u in items: items[u].n.queue_free()
	items = {}; need = {}; _select(0); wallc = Color(d.w); floorn = int(d.f); _shell_look(); var dl = d.get("l", {"t": 0.3, "b": 0.0, "w": 0.0, "k": 1.0})
	for k in day: day[k] = float(dl.get(k, day[k]))
	_light()
	for e in d.i:
		if not defs.has(e[1]): continue
		var it = _new(e[1], e[2], int(e[0])); it.yaw = e[4]; it.wl = int(e[7]); it.p = int(e[6]); it.on = LAMPS.has(e[1]) and e.size() > 8 and int(e[8]) == 1; var q = Quaternion(e[5][0], e[5][1], e[5][2], e[5][3]).normalized(); it.tip = Basis(Vector3.UP, it.yaw).inverse() * Basis(q)
		if it.tip.get_rotation_quaternion().angle_to(Quaternion.IDENTITY) < 0.003: it.tip = Basis.IDENTITY
		it.n.position = Vector3(e[3][0], e[3][1], e[3][2])
		if d.get("settle", false) and it.k == "f": it.settle = true
		if LAMPS.has(it.id) and assets.has(it.id): _dress(it)
		_place(it)
		if it.has("settle") and assets.has(it.id): _settle(it)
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
					elif it.wl >= 0 and it.k == "f": q += e.get_center()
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
		if it.has("mg"): it.mg.layers = 4 if it.mi.layers == 1 else 0
func _vis(mi, v): mi.layers = 1 if v else 16
func _process(dt):
	if R.is_empty() or thumb: return
	var k = 1.0 - exp(-dt * 14.0); yaw = lerpf(yaw, gy, k); pitch = lerpf(pitch, gp, k); dist = lerpf(dist, gd, k); tgt = tgt.lerp(gt, k); _cam()
	if absf(yaw - gy) + absf(pitch - gp) + absf(dist - gd) > 0.001: wake = 20
	if sm_dirty > 0:
		sm_dirty -= 1; svp.render_target_update_mode = SubViewport.UPDATE_ONCE; _lamps(); _blobs(); mir_n = 3
	if wake > 0: mir_n = 3
	if mir_n > 0: mir_n -= 1; _mirrors()
	wake -= 1; Engine.max_fps = 0 if wake > 0 else 12
	if wake > 0 and need.is_empty():
		fpsn += 1; fpst += dt
		if fpst > 2.0: 
			if fpsn / fpst < 27.0 and scale3 * px > 1.05: scale3 = maxf(scale3 * 0.85, 1.0 / px); get_viewport().scaling_3d_scale = scale3
			fpsn = 0; fpst = 0.0
	else: fpsn = 0; fpst = 0.0
func _thumb(d):
	thumb = true; cam.cull_mask = 1; get_viewport().disable_3d = false; cam.projection = Camera3D.PROJECTION_PERSPECTIVE; sel_q.visible = false; env.background_color = Color("#f3f1ed"); sky.visible = false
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
	for u in items: var p = cam.unproject_position(items[u].n.position + ext(items[u]).get_center()) / px; o.append({"u": u, "id": items[u].id, "x": p.x, "y": p.y, "pos": [items[u].n.position.x, items[u].n.position.y, items[u].n.position.z], "p": items[u].p, "wl": items[u].wl, "yaw": items[u].yaw, "up": [items[u].n.basis.y.x, items[u].n.basis.y.y, items[u].n.basis.y.z], "low": items[u].n.position.y + ext(items[u]).position.y})
	return {"items": o, "sel": sel, "fps": Engine.get_frames_per_second(), "scale": scale3, "need": need.size(), "lit": lit_n, "view": [yaw, pitch, dist, tgt.x, tgt.y, tgt.z]}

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
		var c = (Vector3(1.0, 0.52, 0.2) if small else Vector3(1.0, 0.78, 0.56)) * l[2] * day.k * 1.55; pos[i] = Vector4(p.x, p.y, p.z, l[1]); col[i] = c; dir[i] = dd; amb += c * 0.045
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
	var e = -s
	for v in assets[it.id].hull: if v.dot(s) > e.dot(s): e = v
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
		"cam": return _strap(it, Vector3(-0.4, 0, 0.92).normalized())
		"binoc": return _strap(it, Vector3(0, 0, -1))
	var a = assets[it.id]; var z = a.sp; var c = a.lo + z / 2.0
	if defs[it.id].g == "Plants": return [Basis.IDENTITY, Vector3(c.x, a.lo.y + z.y - 0.015, c.z)]
	var thin = 2; var tall = 1   # anything else: flat side to the wall, long side down
	if z.y < z[thin] * 0.98: thin = 1
	if z.x < z[thin] * 0.98: thin = 0
	if thin == 1: tall = 2
	for i in 3: if i != thin and z[i] > z[tall] * 1.02: tall = i
	var va = Vector3.ZERO; var vb = Vector3.ZERO; va[tall] = -1.0 if tall == 2 else 1.0; vb[thin] = 1.0
	return [Basis(Vector3.UP, Vector3.BACK, Vector3.RIGHT) * Basis(va, vb, va.cross(vb)).inverse(), c + va * (z[tall] / 2.0 - 0.015)]
func _peg_of(it) -> Variant:   # the peg this is hanging on: [peg spot, spot on the thing, hook piece]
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
	var best = 0.13; var pick = []
	for s in [sp, finger]:
		var r = ray(s); var h = null; var looked = false
		for u in items:
			var host = items[u]
			if not PEGS.has(host.id) or u in skip or not host.has("mi") or host.mi.layers != 1: continue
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
	if pick.is_empty(): return false
	if _peg_of(it) == null and not it.has("pre"): it.pre = [it.tip, it.yaw]
	var host = pick[0]; var H = _hang(it); var b = host.n.global_basis * (Basis(Vector3.UP, PI / 2) if host.id == "rail" else Basis.IDENTITY) * H[0]
	it.p = host.u; it.wl = host.wl; it.yaw = host.yaw; it.tip = (Basis(Vector3.UP, it.yaw).inverse() * b).orthonormalized(); _place(it); it.n.position = pick[1] - it.n.basis * H[1]; _off_wall(it, host); return true
