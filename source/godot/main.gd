extends Node3D
## One engine, four houses, three rule styles. The web page talks to this through JavaScriptBridge.
const Rooms = preload("res://rooms.gd")
const Puzzles = preload("res://puzzles.gd").P
const HUES = ["#ff4f58","#ff8636","#ffc62e","#74cc52","#22c09a","#36adf2","#5474f5","#9562f0","#e35fcd","#ff8db4"]
const WALLS = ["", "#ffb7a8", "#ffe08a", "#b8e6a0", "#9adcf0", "#c9b8ff", "#ffc4dd", "#fff6ea"]
const CX = [-1.7, 1.7]
const LOOK = {"beach": 0, "pent": 1, "tree": 2, "castle": 3}

class Item:
	var node: Node3D; var mi: MeshInstance3D; var kind = ""; var cat = ""; var hue = 0; var hang = false
	var w = 0.0; var h = 0.0; var d = 0.0; var lo = 0.0
	var state = "queue"   # queue, tray, drag, placed
	var surf = null; var slot = -1; var home = Vector3.ZERO; var hscale = 1.0; var area = 0
	var fold = 0; var tw: Tween; var spin = 0.0; var want = ""

var game = ""; var rule = "relaxed"; var area = 0
var world: Node3D; var items = []; var surfs = []; var sources = []; var extras = []; var room_mat: ShaderMaterial
var cam: Camera3D; var sun: DirectionalLight3D; var env: Environment
var mats = {}; var meshes = {}; var sh_look; var sh_ink; var sh_glass; var ink: ShaderMaterial
var cam_pos = Vector3(0, 1.8, 14); var cam_tgt = Vector3(0, 1.8, 14); var zoom = 1.0; var pan = Vector2.ZERO; var intro = 0.0; var outro = false
var touches = {}; var pinch0 = 0.0; var drag: Item = null; var drag_from = {}; var press_pos = Vector2.ZERO; var press_t = 0.0; var press_item: Item = null; var press_obj = null; var panning = false; var finger = Vector2.ZERO
var target = null; var tilt = Vector3.ZERO
var total = 0; var done_n = 0; var finished = false; var started = false; var busy = 0.0; var streak = 0
var js_g = null; var cb = null; var rules = []; var px = 1.0
var fx: MultiMesh; var fxp = []; var dots: MultiMesh; var blobs: MultiMesh; var ring: MeshInstance3D
var idle = 0.0; var wall_i = 0; var fps_t = 0.0; var fps_n = 0; var slow = 0; var hold_sound = 0.0; var rng = RandomNumberGenerator.new(); var t = 0.0

func _ready():
	sh_look = load("res://look.gdshader"); sh_ink = load("res://ink.gdshader"); sh_glass = load("res://glass.gdshader")
	ink = ShaderMaterial.new(); ink.shader = sh_ink
	cam = Camera3D.new(); cam.fov = 28; cam.near = 0.3; cam.far = 60; add_child(cam)
	sun = DirectionalLight3D.new(); sun.shadow_enabled = true; sun.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL
	sun.shadow_bias = 0.03; sun.shadow_normal_bias = 1.2; sun.shadow_blur = 1.6; sun.directional_shadow_fade_start = 1.0; add_child(sun)
	var we = WorldEnvironment.new(); env = Environment.new(); env.background_mode = Environment.BG_COLOR; env.background_color = Color("ffe6d8")
	env.tonemap_mode = Environment.TONE_MAPPER_LINEAR; we.environment = env; add_child(we)
	fx = _mm(180, "res://fx.gdshader", 0); dots = _mm(64, "res://fx.gdshader", 1); blobs = _mm(90, "res://fxd.gdshader", 2, true)
	ring = MeshInstance3D.new(); ring.mesh = _quad(false); var rm = ShaderMaterial.new(); rm.shader = load("res://fx.gdshader"); rm.set_shader_parameter("kind", 3); ring.material_override = rm; ring.visible = false; add_child(ring)
	for i in 180: fxp.append({"l": 0.0})
	get_tree().root.size_changed.connect(_fit); _fit()
	if OS.has_feature("web"):
		js_g = JavaScriptBridge.get_interface("G"); cb = JavaScriptBridge.create_callback(_js); js_g.setGodot(cb)
		var dpr = float(js_g.dpr); px = dpr; get_viewport().scaling_3d_scale = clampf(2.0 / dpr, 0.5, 1.0)
		emit("ready", {})
	else:
		var a = {}
		for s in OS.get_cmdline_user_args(): var q = s.split("="); a[q[0]] = q[1] if q.size() > 1 else "1"
		start(a.get("game", "beach"), a.get("rule", "relaxed")); set_area(int(a.get("area", "0")))
		if a.has("shot"): _shots(a)

func _shots(a):
	intro = 0.0; await get_tree().process_frame
	if a.has("fill"): autofill()
	elif a.has("pop"): for s in sources: if s.area == area: _tap_source(s); s.opened = 9.0; _tap_source(s); _tap_source(s)
	if a.has("wide"): outro = true
	cam_pos = _cam_goal(); await get_tree().create_timer(3.0).timeout
	get_viewport().get_texture().get_image().save_png(a["shot"]); get_tree().quit()

# ---------- bridge
func emit(n, d):
	if js_g: js_g.on(n, JSON.stringify(d))
func sfx(n, p = 0): 
	if js_g: js_g.sfx(n, p)
func _js(args):
	var c = str(args[0]); var d = JSON.parse_string(str(args[1])) if args.size() > 1 else {}
	match c:
		"start": start(d.game, d.rule)
		"stop": _clear(); set_process(true); Engine.max_fps = 4
		"area": set_area(int(d.n))
		"finish": finish()
		"wall": cycle_wall()
		"wide": outro = d.on
		"pics": _snap(d.name)
		"debug": emit("debug", _debug())
		"autofill": autofill()

# ---------- helpers
func _quad(flat):
	var a = []; a.resize(Mesh.ARRAY_MAX); var v = [Vector3(-1,-1,0),Vector3(1,-1,0),Vector3(1,1,0),Vector3(-1,1,0)]
	if flat: v = [Vector3(-1,0,1),Vector3(1,0,1),Vector3(1,0,-1),Vector3(-1,0,-1)]
	a[Mesh.ARRAY_VERTEX] = PackedVector3Array(v); a[Mesh.ARRAY_TEX_UV] = PackedVector2Array([Vector2(0,1),Vector2(1,1),Vector2(1,0),Vector2(0,0)]); a[Mesh.ARRAY_INDEX] = PackedInt32Array([0,1,2,0,2,3])
	a[Mesh.ARRAY_COLOR] = PackedColorArray([Color.WHITE,Color.WHITE,Color.WHITE,Color.WHITE])
	var m = ArrayMesh.new(); m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a); return m
func _mm(n, sh, kind, flat = false):
	var m = MultiMesh.new(); m.transform_format = MultiMesh.TRANSFORM_3D; m.use_colors = true; m.mesh = _quad(flat); m.instance_count = n; m.visible_instance_count = 0
	var i = MultiMeshInstance3D.new(); i.multimesh = m; var s = ShaderMaterial.new(); s.shader = load(sh); s.set_shader_parameter("kind", kind); s.render_priority = 10 if kind != 2 else -5; i.material_override = s; i.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; i.custom_aabb = AABB(Vector3(-8,-2,-3), Vector3(16,10,12)); add_child(i); return m
func mesh(n):
	if not meshes.has(n): meshes[n] = load("res://mesh/%s.res" % n)
	return meshes[n]
func hue_color(i):
	var c = Color(HUES[int(i) % 10])
	if game == "pent": c = c.lerp(Color.WHITE, 0.16)
	if game == "tree": c = c.lerp(Color("c98a52"), 0.12)
	return c
func mat(c: Color):
	var k = game + c.to_html()
	if mats.has(k): return mats[k]
	var m = ShaderMaterial.new(); m.shader = sh_look; var l = c.srgb_to_linear(); m.set_shader_parameter("tint", Vector3(l.r, l.g, l.b)); m.set_shader_parameter("look", LOOK[game]); m.set_shader_parameter("item", true)
	var e = Rooms.D[game].light.env; var v = Vector3(e[0], e[1], e[2]); m.set_shader_parameter("amb_up", v * 0.86); m.set_shader_parameter("amb_dn", v * 0.50)
	if LOOK[game] == 2: m.next_pass = ink
	mats[k] = m; return m
func part(n, c = Color.WHITE, parent = null):
	var m = MeshInstance3D.new(); m.mesh = mesh("item_" + n); m.material_override = mat(c); (parent if parent else world).add_child(m); return m
func pop_scale(n: Node3D, a, b, s = 0.35):
	n.scale = Vector3.ONE * a; var w = create_tween(); w.tween_property(n, "scale", Vector3.ONE * b, s).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT); return w

# ---------- setup
func _clear():
	if world: world.queue_free()
	world = null; items = []; surfs = []; sources = []; extras = []; mats = {}; drag = null; target = null; started = false; rules = []; touches = {}
	ring.visible = false; dots.visible_instance_count = 0; blobs.visible_instance_count = 0
func start(g, r):
	_clear(); Engine.max_fps = 0; game = g; rule = r; area = 0; zoom = 1.0; pan = Vector2.ZERO; finished = false; outro = false; wall_i = 0; streak = 0; slow = 0; intro = 2.6; rng.seed = hash(g + r)
	world = Node3D.new(); add_child(world)
	var L = Rooms.D[g].light; var rmi = MeshInstance3D.new(); rmi.mesh = mesh("room_" + g); room_mat = ShaderMaterial.new(); room_mat.shader = sh_look; room_mat.set_shader_parameter("look", LOOK[g]); room_mat.set_shader_parameter("item", false); rmi.material_override = room_mat; world.add_child(rmi)
	if LOOK[g] == 2: room_mat.next_pass = ink
	if ResourceLoader.exists("res://mesh/glass_%s.res" % g): var gl = MeshInstance3D.new(); gl.mesh = mesh("glass_" + g); var gm = ShaderMaterial.new(); gm.shader = sh_glass; gl.material_override = gm; world.add_child(gl)
	sun.look_at_from_position(Vector3(L.key[0], L.key[1], L.key[2]), Vector3.ZERO); sun.light_color = Color(L.keyc[0], L.keyc[1], L.keyc[2]); sun.light_energy = 1.0; sun.directional_shadow_max_distance = 30
	for s in Rooms.D[g].surfaces:
		var q = s.duplicate(); q.cols = int(q.cols); q.rows = int(q.rows); q.area = int(q.area); q.full = false; surfs.append(q)
	for i in 2: surfs.append({"id": "floor%d" % i, "area": i, "x": CX[i], "y": 0.035, "z": 2.5 if _portrait() else 1.72, "w": 2.9, "d": 2.9 if _portrait() else 1.3, "h": 3.0, "cols": 8, "rows": 2, "accept": [], "label": "Rug", "kind": "stand", "full": false, "floor": true})
	if rule == "puzzle":
		rules = []
		for ar in 2:
			var P = Puzzles[g][ar]
			for id in P.set:
				var s = surf(id); if s.rows == 1: s.cols = P.set[id].size()
				for k in P.set[id]: var q = k.split(":"); _spawn(q[0], int(q[1]), ar).want = id
			for ru in P.rules: rules.append({"r": ru, "ok": false, "area": ar, "text": ru[-1]})
	else:
		for s in surfs:
			if s.accept.is_empty(): continue
			var n = s.cols * s.rows; var off = rng.randi() % 10; var perm = range(6); _shuffle(perm)
			for i in n:
				var k = s.accept[i % s.accept.size()]
				if k == "book": k = "book%d" % perm[i % 6]
				elif k == "plush": k = ["plush_bear","plush_bunny","plush_cat","plush_ele"][i % 4]
				elif k == "gown": k = "gown%d" % (i % 3)
				var hu = (off + i) % 10 if n > 4 else (off + i * 3) % 10
				if k == "duck": hu = 2
				if n >= 10: hu = i % 10
				if s.id == "gowns": hu = [0,1,2,3,4,5,7,9][i]
				_spawn(k, hu, s.area)
	for ar in 2:
		var q = items.filter(func(i): return i.area == ar); _shuffle(q)
		if g == "tree": _scatter(q, ar)
		else: _make_sources(q, ar)
	_make_extras(); _count(); started = true; _layout_slots(); set_area(0); cam_pos = _cam_goal(); cam.rotation_degrees.x = -1.5; _before()
	emit("started", {"game": g, "rule": r, "total": total, "labels": ["", ""]}); _push()
func _shuffle(a):
	for i in range(a.size() - 1, 0, -1): var j = rng.randi() % (i + 1); var x = a[i]; a[i] = a[j]; a[j] = x
func _spawn(k, hue, ar):
	var it = Item.new(); it.kind = k; it.hue = hue; it.area = ar
	it.cat = "book" if k.begins_with("book") else ("plush" if k.begins_with("plush") else ("gown" if k.begins_with("gown") else k))
	it.node = Node3D.new(); world.add_child(it.node); it.mi = part(k, hue_color(hue), it.node); var b = it.mi.mesh.get_aabb()
	it.w = b.size.x; it.h = b.size.y; it.d = b.size.z; it.lo = b.position.y; it.hang = b.position.y < -0.2; it.node.visible = false; items.append(it)
	if k == "folded": it.fold = 2; it.mi.mesh = mesh("item_crumple")
	return it
func surf(id):
	for s in surfs: if s.id == id: return s
	return null
func _layout_slots():
	for s in surfs:
		var a = []
		for r in s.rows: for c in s.cols: a.append(Vector3(s.x + ((c + 0.5) / s.cols - 0.5) * s.w, s.y, s.z + (0.0 if s.rows == 1 else (0.5 - r) * s.d * 0.55)))
		s.slots = a
func _make_sources(q, ar):
	var n = 3; var per = int(ceil(q.size() / float(n)))
	for i in n:
		var s = {"area": ar, "q": q.slice(i * per, (i + 1) * per), "opened": 0.0, "pos": Vector3(CX[ar] - 1.12, 0.03, 2.1 if _portrait() else 1.75), "active": i == 0, "gone": false, "i": i}
		var nd = Node3D.new(); world.add_child(nd); s.node = nd; nd.position = s.pos; nd.visible = i == 0
		if game == "beach":
			part("_box", Color.WHITE, nd); s.flaps = []
			for sd in [1, -1]: var p = Node3D.new(); nd.add_child(p); p.position = Vector3(0, 0.45, -0.25 * sd); p.rotation.y = 0.0 if sd > 0 else PI; part("_flap", Color.WHITE, p); s.flaps.append(p)
			s.tape = part("_tape", Color.WHITE, nd); s.tape.position.y = 0.452
		elif game == "pent": part("_bag", Color.WHITE, nd)
		else: part("_trunk", Color.WHITE, nd); var p = Node3D.new(); nd.add_child(p); p.position = Vector3(0, 0.40, -0.25); var l = part("_trunklid", Color.WHITE, p); l.position.z = 0.5; s.lid = p
		sources.append(s)
func _scatter(q, ar):
	var n = q.size(); var cols = 6 if _portrait() else 7; var i = 0; var gx = 3.0 / cols; var gz = 0.85 if _portrait() else 0.42
	for it in q:
		var r = i / cols; var c = i % cols
		_to_tray(it, Vector3(CX[ar] + (c - (cols - 1) * 0.5) * gx + rng.randf_range(-0.05, 0.05) + (0.1 if r % 2 else -0.1), 0.035, 1.0 + r * gz + rng.randf_range(-0.04, 0.04)), true); i += 1
		it.node.rotation = Vector3(0, rng.randf_range(-0.7, 0.7), 0.0)
func _make_extras():
	if game == "pent":
		for i in 4:
			var nd = Node3D.new(); world.add_child(nd); nd.position = Vector3(CX[1] - 1.2 + i * 0.36, 0.95, 0.40); nd.scale = Vector3.ONE * 1.35
			var col = hue_color([9, 2, 4, 7][i]); var f = part("_jarfill", col, nd); f.scale = Vector3(1, 0.02, 1); f.position.y = 0.008
			var gl = part("_jarglass", Color.WHITE, nd); var gm = ShaderMaterial.new(); gm.shader = sh_glass; gl.material_override = gm; var lid = part("_jarlid", Color.WHITE, nd); lid.position.y = 0.285; lid.visible = false
			extras.append({"t": "jar", "node": nd, "fill": f, "lid": lid, "v": 0.0, "done": false, "area": 1, "col": col, "r": 0.17, "c": Vector3(0, 0.14, 0)})
	if game == "tree":
		var ps = [[0,-2.9,2.75,0.03,0],[0,-1.2,3.05,0.03,0],[0,-0.2,1.5,0.03,0],[1,2.55,3.35,0.03,0],[1,0.32,1.25,0.03,0],[1,2.35,1.9,0.03,0],[0,-2.75,0.03,2.55,1],[0,-0.95,0.03,2.6,1],[1,1.05,0.03,2.55,1],[1,2.75,0.03,2.6,1]]
		for p in ps:
			var nd = Node3D.new(); world.add_child(nd); nd.position = Vector3(p[1], p[2], p[3]); var m = part("_smudge" if p[4] == 0 else "_leaves", Color.WHITE, nd); m.material_override = m.material_override.duplicate(); m.material_override.next_pass = null if p[4] == 0 else ink; m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; m.scale = Vector3.ONE * 1.3
			extras.append({"t": "dirt", "node": nd, "v": 1.0, "done": false, "area": p[0], "leaf": p[4] == 1, "r": 0.26, "c": Vector3.ZERO})
		for p in [[0,-1.7,3.2,14.0,4],[1,-0.12,2.95,-12.0,0]]:
			var nd = Node3D.new(); world.add_child(nd); nd.position = Vector3(p[1], p[2], 0.05); nd.rotation_degrees.z = p[3]; part("_picture", hue_color(p[4]), nd)
			extras.append({"t": "pic", "node": nd, "done": false, "area": p[0], "r": 0.34, "c": Vector3.ZERO})
func _count(): 
	total = items.size() + extras.size()

# ---------- layout & camera
func _fit(): cam_tgt = _cam_goal()
func set_area(n):
	area = clampi(n, 0, 1); zoom = 1.0; pan = Vector2.ZERO; _push()
func _cam_goal():
	var vs = get_viewport().get_visible_rect().size; var asp = maxf(vs.x / maxf(vs.y, 1.0), 0.2); var th = tan(deg_to_rad(cam.fov * 0.5)); var portrait = asp < 0.9
	if outro or intro > 0.9:
		var d = maxf(2.75 / th, (3.6 if portrait else 5.0) / (th * asp)); return Vector3(0, 2.45 if not portrait else 2.3, d + 0.6)
	var hw = 1.60 if portrait else 1.95; var hh = 2.02 if portrait else 2.32
	var dd = maxf(hh / th, hw / (th * asp)) / zoom
	return Vector3(CX[area] + pan.x, (1.66 if portrait else 1.78) + pan.y + 0.06 * dd, dd + 0.75)
func _portrait(): var v = get_viewport().get_visible_rect().size; return v.x < v.y * 0.9
func proj(p: Vector3): return cam.unproject_position(p)

# ---------- sources & tray
func _tray_pos(ar):
	var spots = []
	var tall = _portrait()
	for r in (3 if tall else 2): for c in (4 if tall else 5): spots.append(Vector3(CX[ar] + (-0.45 + c * 0.53 if tall else -0.52 + c * 0.44) + (0.12 if r == 1 else 0.0) - (0.35 if r == 2 else 0.0), 0.035, (1.6 + r * 1.1) if tall else (1.45 + r * 0.62)))
	for s in spots:
		var ok = true
		for it in items: if it.state == "tray" and it.home.distance_to(s) < 0.3: ok = false; break
		if ok: return s
	return null
func _to_tray(it: Item, p, instant = false):
	it.state = "tray"; it.surf = null; it.slot = -1; it.home = p; it.hscale = 0.72 if it.h > 0.9 else 1.0; it.node.visible = true
	var y = p.y + (-it.lo if it.hang else 0.0) * it.hscale; it.home = Vector3(p.x, y, p.z)
	if instant: it.node.position = it.home; it.node.scale = Vector3.ONE * it.hscale
func _tap_source(s):
	if s.gone: return
	if s.opened == 0.0:
		s.opened = 0.01; sfx("tape" if game == "beach" else ("paper" if game == "pent" else "chest")); burst(s.node.position + Vector3(0, 0.5, 0.2), 8)
		if game == "beach":
			var w = create_tween(); w.tween_property(s.tape, "position", Vector3(0.9, 0.9, 0.3), 0.35).set_ease(Tween.EASE_IN); w.parallel().tween_property(s.tape, "scale", Vector3(0.05, 1, 1), 0.35)
			for f in s.flaps: var w2 = create_tween(); w2.tween_property(f, "rotation:x", -deg_to_rad(205), 0.6).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT).set_delay(0.22)
		elif game == "castle": var w = create_tween(); w.tween_property(s.lid, "rotation:x", -deg_to_rad(100), 0.7).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
		s.opened = t + 0.35; get_tree().create_timer(0.4).timeout.connect(func(): if is_instance_valid(s.node): _pop_items(s, 4)); return
	if t < s.opened and s.opened < 9: return
	_pop_items(s, 4)
func _pop_items(s, n):
	var k = 0
	while k < n and not s.q.is_empty():
		var p = _tray_pos(s.area)
		if p == null: break
		var it = s.q.pop_front(); _to_tray(it, p); it.node.position = s.node.position + Vector3(0, 0.3, 0); it.node.scale = Vector3.ONE * 0.2; _arc(it, it.home, 0.5 + k * 0.06, k * 0.09); k += 1
		var kk = k; get_tree().create_timer(k * 0.09).timeout.connect(func(): sfx("pop", kk))
	if k == 0 and not s.q.is_empty(): sfx("thunk"); emit("toast", {"text": "Put a few things away first"})
	if k > 0: s.node.scale = Vector3(1.08, 0.9, 1.08); var w = create_tween(); w.tween_property(s.node, "scale", Vector3.ONE, 0.45).set_trans(Tween.TRANS_ELASTIC).set_ease(Tween.EASE_OUT)
	if s.q.is_empty() and not s.gone:
		s.gone = true; var w = create_tween(); w.tween_interval(0.7); w.tween_callback(func(): sfx("flatten")); w.tween_property(s.node, "scale", Vector3(1.25, 0.06, 1.15), 0.22).set_ease(Tween.EASE_IN); w.tween_interval(0.12)
		w.tween_property(s.node, "position:x", s.node.position.x - 5.0 if s.area == 0 else s.node.position.x + 9.0, 0.5).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_CUBIC); w.tween_callback(func(): s.node.visible = false; _next_source(s.area))
func _next_source(ar):
	for s in sources:
		if s.area == ar and not s.gone:
			s.node.visible = true; s.active = true; s.node.position = s.pos + Vector3(0, 2.4, 0); var w = create_tween(); w.tween_property(s.node, "position", s.pos, 0.5).set_trans(Tween.TRANS_BOUNCE).set_ease(Tween.EASE_OUT); sfx("drop"); return
func _arc(it: Item, to, dur, delay = 0.0):
	if it.tw: it.tw.kill()
	var from = it.node.position; var hs = it.hscale; var n = it.node; var fs = n.scale.x; var hgt = 0.55 + from.distance_to(to) * 0.12; it.tw = create_tween()
	if delay > 0: it.tw.tween_interval(delay)
	it.tw.tween_method(func(k): n.position = from.lerp(to, k) + Vector3(0, sin(k * PI) * hgt, 0); n.scale = Vector3.ONE * lerpf(fs, hs, minf(1.0, k * 1.6)); n.rotation = Vector3(0, (1.0 - k) * 2.5, 0), 0.0, 1.0, dur).set_ease(Tween.EASE_IN_OUT).set_trans(Tween.TRANS_SINE)
	it.tw.tween_property(n, "scale", Vector3(hs * 1.13, hs * 0.84, hs * 1.13), 0.07); it.tw.tween_property(n, "scale", Vector3.ONE * hs, 0.3).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)

# ---------- rules for where things may go
func can(it: Item, s):
	if (s.kind == "hang") != it.hang: return false
	if s.area != area and rule != "free": pass
	if rule == "free": return it.h <= s.h + 0.06
	return it.cat in s.accept or it.kind in s.accept
func occupant(s, i):
	for it in items: if it.surf != null and it.surf.id == s.id and it.slot == i and it.state == "placed": return it
	return null
func slot_scale(it: Item, s):
	if rule == "free": return 1.0
	if s.id == "hamper" or it.hang: return 1.0
	var tall = 0.475 if it.cat == "book" else it.h   # books share one scale so their heights still compare
	return clampf(minf(s.w / s.cols * 0.94 / it.w, (s.h - 0.05) / tall), 0.6, 1.28)
func rest_pos(it: Item, s, i):
	var p = s.slots[i]; var o = Vector3.ZERO
	if s.id == "hamper": o = Vector3(0, 0.05 * (i % 2), 0)
	return p + o
func surf_rect(s):
	var y1 = s.y + (minf(s.h, 0.55) if s.kind != "hang" else 0.1); var y0 = s.y - (0.0 if s.kind != "hang" else minf(s.h, 0.95)); var z = s.z; var r = Rect2(proj(Vector3(s.x - s.w / 2, y0, z)), Vector2.ZERO)
	for c in [Vector3(s.x + s.w / 2, y0, z), Vector3(s.x - s.w / 2, y1, z), Vector3(s.x + s.w / 2, y1, z)]: r = r.expand(proj(c))
	if s.has("floor"): r = r.expand(proj(Vector3(s.x - s.w / 2, y0, z + s.d / 2))); r = r.expand(proj(Vector3(s.x, y0, z - s.d / 2)))
	return r
func find_target(it: Item, p: Vector2):
	var best = null; var bd = 1e9; var unit = proj(Vector3(cam.position.x + 1.0, 1.6, 0.3)).distance_to(proj(Vector3(cam.position.x, 1.6, 0.3)))
	for s in surfs:
		if not can(it, s): continue
		var r = surf_rect(s); var inside = r.grow(unit * 0.12).has_point(p); var dr = 0.0 if inside else p.distance_to(r.get_center().clamp(p, p)) 
		if not inside: var q = p.clamp(r.position, r.end); dr = p.distance_to(q); 
		if dr > unit * 0.32: continue
		if rule == "free":
			var f = _free_spot(it, s, p); if f == null: continue
			var sc = dr * 3.0 + p.distance_to(proj(f + Vector3(0, (it.h * 0.5 if not it.hang else -it.h * 0.5), 0))) * 0.5
			if sc < bd: bd = sc; best = {"s": s, "i": -1, "p": f, "k": 1.0}
		else:
			for i in s.slots.size():
				var oc = occupant(s, i)
				if oc and oc != it and rule == "relaxed" and not (drag_from.get("state", "") == "placed" and drag_from.surf.id == s.id): continue
				var pos = rest_pos(it, s, i); var sc = dr * 3.0 + p.distance_to(proj(pos + Vector3(0, (minf(it.h, 0.5) * 0.5 if not it.hang else -minf(it.h, 0.6) * 0.5), 0)))
				if oc and oc != it: sc += unit * 0.05
				if sc < bd: bd = sc; best = {"s": s, "i": i, "p": pos, "k": slot_scale(it, s)}
	return best
func _free_spot(it: Item, s, p: Vector2):
	var o = cam.project_ray_origin(p); var n = cam.project_ray_normal(p); var z = s.z; var x
	if s.has("floor"):
		var tt = (s.y + it.h * 0.4 - o.y) / n.y; var q = o + n * tt; z = clampf(q.z, s.z - s.d / 2, s.z + s.d / 2); x = q.x
		if tt < 0: return null
	else: x = (o + n * ((s.z - o.z) / n.z)).x
	var hw = it.w * 0.5; var lim = s.w / 2 - minf(hw * 0.85, s.w / 2 - 0.01); x = clampf(x, s.x - lim, s.x + lim)
	var others = []
	for q in items:
		if q != it and q.state in ["placed", "tray"] and ((q.surf != null and q.surf.id == s.id) or (s.has("floor") and q.state == "tray")): 
			if absf(q.node.position.z - z) < (q.d + it.d) * 0.42: others.append(q)
	var cand = [x]
	for q in others: var g = (q.w + it.w) * (0.5 if not it.hang else 0.19); cand.append(q.node.position.x + g); cand.append(q.node.position.x - g)
	var best = null; var bd = 0.6
	for c in cand:
		if c < s.x - lim - 0.001 or c > s.x + lim + 0.001: continue
		var ok = true
		for q in others: if absf(q.node.position.x - c) < (q.w + it.w) * (0.49 if not it.hang else 0.18): ok = false; break
		if ok and absf(c - x) < bd: bd = absf(c - x); best = c
	return null if best == null else Vector3(best, s.y, z)

# ---------- input
func _input(e):
	if not started or world == null or finished: return
	if e is InputEventScreenTouch:
		if e.pressed:
			touches[e.index] = e.position
			if touches.size() == 2: _cancel_drag(); var v = touches.values(); pinch0 = v[0].distance_to(v[1]) / zoom; panning = false; press_obj = null; press_item = null
			elif touches.size() == 1: _press(e.position)
		else:
			touches.erase(e.index)
			if touches.is_empty(): _release(e.position)
	elif e is InputEventScreenDrag:
		if not touches.has(e.index): return
		touches[e.index] = e.position
		if touches.size() >= 2: var v = touches.values(); zoom = clampf(v[0].distance_to(v[1]) / maxf(pinch0, 1.0), 0.75, 2.6); pan -= _px2world(e.relative) * 0.5; _clamp_pan(); return
		_move(e.position, e.relative)
	elif e is InputEventMouseButton and e.pressed and e.button_index in [MOUSE_BUTTON_WHEEL_UP, MOUSE_BUTTON_WHEEL_DOWN]:
		zoom = clampf(zoom * (1.08 if e.button_index == MOUSE_BUTTON_WHEEL_UP else 0.926), 0.75, 2.6); _clamp_pan()
func _px2world(d): var vs = get_viewport().get_visible_rect().size; var k = 2.0 * cam.position.z * tan(deg_to_rad(cam.fov * 0.5)) / vs.y; return Vector2(d.x * k, -d.y * k)
func _clamp_pan(): pan = Vector2(clampf(pan.x, -1.6, 1.6), clampf(pan.y, -1.5, 1.6))
func item_rect(it: Item):
	var k = it.node.scale.x; var p = it.node.position; var y0 = p.y + it.lo * k; var y1 = y0 + it.h * k; var w = it.w * k * 0.5; var z = p.z + it.d * 0.25; var r = Rect2(proj(Vector3(p.x - w, y0, z)), Vector2.ZERO)
	for c in [Vector3(p.x + w, y0, z), Vector3(p.x + w, y1, z), Vector3(p.x - w, y1, z)]: r = r.expand(proj(c))
	return r
func pick(p: Vector2):
	var best = null; var bs = 1e9
	for it in items:
		if not (it.state in ["tray", "placed"]) or not it.node.visible: continue
		if absf(it.node.position.x - cam.position.x) > 4.5: continue
		var r = item_rect(it); var g = r.grow(9.0 * px)
		if not g.has_point(p): continue
		var c = r.get_center(); var s = Vector2((p.x - c.x) / maxf(g.size.x, 1), (p.y - c.y) / maxf(g.size.y, 1)).length() - it.node.position.z * 0.28 + (0.0 if r.has_point(p) else 0.25)
		if s < bs: bs = s; best = it
	return best
func pick_obj(p: Vector2):
	for s in sources:
		if s.active and not s.gone and s.node.visible:
			var a = proj(s.pos + Vector3(-0.42, 0, 0.2)); var b = proj(s.pos + Vector3(0.42, 0.68, 0.2)); if Rect2(a, Vector2.ZERO).expand(b).grow(8 * px).has_point(p): return s
	for x in extras:
		if x.done: continue
		var c = proj(x.node.position + x.c); var e = proj(x.node.position + x.c + Vector3(x.r, 0, 0)); if c.distance_to(p) < c.distance_to(e) + 10 * px: return x
	return null
func _press(p):
	idle = 0.0; press_pos = p; finger = p; press_t = t; panning = false; press_item = pick(p); press_obj = null
	if press_item == null or press_item.state == "placed":
		var o = pick_obj(p)   # boxes, smudges and jars sit in front of whatever is already on the shelves
		if o != null: press_obj = o; press_item = null
	if intro > 0.0: intro = 0.0
func _move(p, rel):
	finger = p; idle = 0.0
	if drag: return
	if press_obj != null and press_obj.has("t") and press_obj.t == "dirt" or (press_obj == null and press_item == null and game == "tree"):
		var hit = false
		for x in extras:
			if x.t == "dirt" and not x.done:
				var c = proj(x.node.position); var e = proj(x.node.position + Vector3(x.r, 0, 0))
				if c.distance_to(p) < c.distance_to(e) + 16 * px: hit = true; _scrub(x, rel)
		if hit or press_obj != null: press_obj = press_obj if press_obj != null else {"t": "wipe"}; return
	if press_obj != null and press_obj.has("t"): return
	if press_item and p.distance_to(press_pos) > 7.0 * px: _begin_drag(press_item); return
	if press_item == null and (panning or p.distance_to(press_pos) > 9.0 * px): panning = true; pan -= _px2world(rel); _clamp_pan()
func _release(p):
	if drag: _drop(); press_item = null; return
	var moved = p.distance_to(press_pos) > 14.0 * px
	if press_obj != null and not moved:
		if press_obj.has("q"): _tap_source(press_obj)
		elif press_obj.t == "pic": _level(press_obj)
	elif press_item and not moved: _tap_item(press_item)
	press_obj = null; press_item = null; panning = false
func _tap_item(it: Item):
	if it.fold > 0: _fold(it); return
	if it.state == "placed" and rule == "free":
		it.spin += PI / 4; var w = create_tween(); w.tween_property(it.node, "rotation:y", it.spin, 0.25).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT); sfx("tick"); return
	jiggle(it); sfx("boop", it.hue)
func jiggle(it: Item, hop = 0.0):
	if it.tw: it.tw.kill()
	var k = it.node.scale.x if it.state == "placed" else it.hscale; k = it.hscale; it.tw = create_tween(); var p = it.home
	if hop > 0: it.tw.tween_property(it.node, "position", p + Vector3(0, hop, 0), 0.11).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_SINE); it.tw.parallel().tween_property(it.node, "scale", Vector3(0.94, 1.09, 0.94) * k, 0.11); it.tw.tween_property(it.node, "position", p, 0.13).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_SINE)
	it.tw.tween_property(it.node, "scale", Vector3(1.12, 0.86, 1.12) * k, 0.07); it.tw.tween_property(it.node, "scale", Vector3.ONE * k, 0.42).set_trans(Tween.TRANS_ELASTIC).set_ease(Tween.EASE_OUT)
func _fold(it: Item):
	it.fold -= 1; var k = it.hscale; sfx("cloth", 2 - it.fold); var w = create_tween(); w.tween_property(it.node, "scale", Vector3(1.25, 0.35, 1.2) * k, 0.1)
	if it.fold == 0: w.tween_callback(func(): it.mi.mesh = mesh("item_folded"); burst(it.node.position + Vector3(0, 0.12, 0.1), 7); sfx("snap", 3))
	w.tween_property(it.node, "scale", (Vector3.ONE if it.fold == 0 else Vector3(1.05, 0.7, 1.0)) * k, 0.35).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
func _begin_drag(it: Item):
	if it.tw: it.tw.kill()
	drag = it; drag_from = {"state": it.state, "surf": it.surf, "slot": it.slot, "home": it.home, "k": it.hscale, "rot": it.node.rotation}; it.state = "drag"; target = null; tilt = Vector3.ZERO; sfx("pick", it.hue)
	if it.fold > 0: it.fold = 1; _fold(it)
	it.hscale = 1.0; _check_state(false)
func _cancel_drag():
	if drag: target = null; _drop()
func _drop():
	var it = drag; drag = null; ring.visible = false; dots.visible_instance_count = 0
	if target == null:
		it.state = drag_from.state; it.surf = drag_from.surf; it.slot = drag_from.slot; it.home = drag_from.home; it.hscale = drag_from.k; var back = drag_from.rot; _arc(it, it.home, 0.32); it.tw.parallel().tween_property(it.node, "rotation", back if it.state == "tray" else Vector3(0, it.spin, 0), 0.2); sfx("whoosh"); streak = 0; _check_state(false); return
	var s = target.s; var oc = occupant(s, target.i) if target.i >= 0 else null
	if oc != null and oc != it:  # swap
		if drag_from.state == "placed" and drag_from.slot >= 0 and can(oc, drag_from.surf): _put(oc, drag_from.surf, drag_from.slot, rest_pos(oc, drag_from.surf, drag_from.slot), slot_scale(oc, drag_from.surf)); _arc(oc, oc.home, 0.3)
		else:
			var tp = _tray_pos(oc.area); _to_tray(oc, tp if tp != null else Vector3(CX[oc.area] + 1.2, 0.035, 2.4)); _arc(oc, oc.home, 0.35)
	_put(it, s, target.i, target.p, target.k); streak += 1
	if it.tw: it.tw.kill()
	var n = it.node; var k = it.hscale; it.tw = create_tween(); it.tw.set_parallel(true); it.tw.tween_property(n, "position", it.home, 0.13).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD); it.tw.tween_property(n, "rotation", Vector3(0, it.spin, 0), 0.13); it.tw.tween_property(n, "scale", Vector3(0.92, 1.1, 0.92) * k, 0.13); it.tw.set_parallel(false)
	it.tw.tween_callback(func(): burst(it.home + Vector3(0, 0.04 if not it.hang else -0.1, it.d * 0.5), 9, hue_color(it.hue)); sfx("snap", mini(streak, 14)); sfx("mat_" + _material(it)))
	it.tw.tween_property(n, "scale", Vector3(1.14, 0.82, 1.14) * k, 0.07); it.tw.tween_property(n, "scale", Vector3.ONE * k, 0.4).set_trans(Tween.TRANS_ELASTIC).set_ease(Tween.EASE_OUT)
	if it.hang: var sw = create_tween(); sw.tween_property(it.mi, "rotation:z", 0.16, 0.12).set_delay(0.13); sw.tween_property(it.mi, "rotation:z", 0.0, 0.9).set_trans(Tween.TRANS_ELASTIC).set_ease(Tween.EASE_OUT)
	target = null; get_tree().create_timer(0.24).timeout.connect(func(): if started: _check_state(true))
func _material(it: Item):
	if it.cat in ["pillow","plush","towels","crumple","folded","coat","gown","sunhat","bag_tote"]: return "soft"
	if it.cat in ["mug","vase","bottle","perfume","jam","spice","globe","candle","shell_fan","shell_spiral"]: return "glass"
	if it.cat in ["can","tin","lantern","tiara","necklace","heels"]: return "metal"
	return "wood"
func _put(it: Item, s, i, p, k): it.state = "placed"; it.surf = s; it.slot = i; it.home = p; it.hscale = k; it.node.visible = true
func _scrub(x, rel):
	x.v -= clampf(rel.length() / px * 0.0045, 0.0, 0.12); x.node.scale = Vector3.ONE * lerpf(0.35, 1.0, maxf(x.v, 0.0)); x.node.rotation.z += rel.x * 0.002 if not x.leaf else 0.0
	if t > hold_sound: hold_sound = t + 0.11; sfx("leaf" if x.leaf else "scrub", int((1.0 - x.v) * 8)); burst(x.node.position + Vector3(rng.randf_range(-0.2, 0.2), rng.randf_range(-0.1, 0.15), 0.08), 2, Color("ffe9b0"))
	if x.v <= 0: x.done = true; x.node.visible = false; burst(x.node.position + Vector3(0, 0.05, 0.1), 16); sfx("sparkle"); _check_state(true)
func _level(x):
	x.done = true; var w = create_tween(); w.tween_property(x.node, "rotation:z", 0.0, 0.6).set_trans(Tween.TRANS_ELASTIC).set_ease(Tween.EASE_OUT); sfx("snap", 6); burst(x.node.position + Vector3(0, 0.1, 0.1), 14); _check_state(true)

# ---------- progress
func _check_state(celebrate):
	var n = 0; for i in items: if i.state == "placed" and not (i.surf != null and i.surf.has("floor")): n += 1
	for x in extras: if x.done: n += 1
	done_n = n
	for s in surfs:
		if s.accept.is_empty(): continue
		var inn = items.filter(func(i): return i.state == "placed" and i.surf != null and i.surf.id == s.id); var f = inn.size() >= s.cols * s.rows and rule != "free"
		if f:
			inn.sort_custom(func(a, b): return a.slot < b.slot)
			var sorted = inn.size() >= 5 and _mono(inn.map(func(i): return i.hue)) and not s.get("rainbow", false)
			if (not s.full or sorted) and celebrate:
				if sorted: s.rainbow = true
				_wave(inn); if rule != "puzzle": emit("toast", {"text": (s.label + " in rainbow order!") if sorted else (s.label + " done"), "big": sorted})
		s.full = f
	if rule == "puzzle":
		for r in rules:
			var ok = _rule_ok(r.r)
			if ok and not r.ok and celebrate: sfx("clue"); emit("toast", {"text": "Clue solved", "big": true})
			r.ok = ok
	_push()
	if celebrate and not finished:
		if rule == "puzzle":
			if done_n >= total and rules.all(func(r): return r.ok): finish()
		elif rule == "relaxed":
			if done_n >= total: finish()
func _mono(a):
	var u = true; var dn = true; var diff = false
	for i in range(1, a.size()): u = u and a[i] >= a[i-1]; dn = dn and a[i] <= a[i-1]; diff = diff or a[i] != a[i-1]
	return (u or dn) and diff
func _wave(l):
	var i = 0
	for it in l: var q = it; var j = i; get_tree().create_timer(0.15 + i * 0.055).timeout.connect(func(): if is_instance_valid(q.node) and q.state == "placed": jiggle(q, 0.07); burst(q.home + Vector3(0, q.h * 0.6 if not q.hang else -0.2, 0.15), 3); sfx("arp", j)); i += 1
func _push():
	if world == null: return
	var left = [0, 0]
	for it in items: if it.state != "placed": left[it.area] += 1
	for x in extras: if not x.done: left[x.area] += 1
	emit("hud", {"done": done_n, "total": total, "area": area, "left": left, "rules": rules.map(func(r): return {"t": r.text, "ok": r.ok, "a": r.area})})
func finish():
	if finished: return
	_cancel_drag(); finished = true; busy = 0.0; emit("finishing", {}); await get_tree().create_timer(0.7).timeout
	if world == null: return
	outro = true; sfx("win"); var l = items.filter(func(i): return i.state == "placed"); l.sort_custom(func(a, b): return a.home.x < b.home.x); _wave(l.slice(0, 60))
	for k in 5: get_tree().create_timer(0.4 + k * 0.35).timeout.connect(func(): burst(Vector3(rng.randf_range(-3, 3), rng.randf_range(1.5, 3.4), 1.2), 22, hue_color(rng.randi() % 10)))
	await get_tree().create_timer(3.0).timeout
	if world == null: return
	await _snap("after"); emit("finished", {"done": done_n, "total": total})
func _snap(n):
	await RenderingServer.frame_post_draw
	var im = get_viewport().get_texture().get_image(); if im == null: return
	if im.get_height() > im.get_width(): im = im.get_region(Rect2i(0, int(im.get_height() * 0.21), im.get_width(), int(im.get_height() * 0.46)))
	im.convert(Image.FORMAT_RGBA8); var s = minf(1.0, 900.0 / maxf(im.get_width(), im.get_height())); im.resize(int(im.get_width() * s), int(im.get_height() * s), Image.INTERPOLATE_BILINEAR)
	emit("pic", {"name": n, "w": im.get_width(), "h": im.get_height(), "b": Marshalls.raw_to_base64(im.get_data())})
func _before():   # same camera spot as the finishing shot, so the before and after line up
	await get_tree().process_frame; await get_tree().process_frame
	if world and js_g: _snap("before")
func cycle_wall():
	wall_i = (wall_i + 1) % WALLS.size(); var c = Color(1, 1, 1); if wall_i > 0: c = Color(WALLS[wall_i]).srgb_to_linear()
	room_mat.set_shader_parameter("wall", Vector4(c.r, c.g, c.b, 0.0 if wall_i == 0 else 1.0)); sfx("paint"); for k in 4: burst(Vector3(cam.position.x + rng.randf_range(-1.6, 1.6), rng.randf_range(2.6, 3.6), 0.3), 8, Color.WHITE if wall_i == 0 else Color(WALLS[wall_i]))

# ---------- puzzle clues
func _in(id):
	var s = surf(id); var a = []; a.resize(s.cols * s.rows)
	for it in items: if it.state == "placed" and it.surf.id == id and it.slot >= 0: a[it.slot] = it
	return a
func _is(it, pred): 
	if it == null: return false
	var q = pred.split(":"); return (q[0] == "" or it.kind == q[0]) and (q.size() < 2 or it.hue == int(q[1]))
func _full(a): return not a.has(null)
func _rule_ok(r):
	match r[0]:
		"warm": var a = _in(r[1]); return _full(a) and a.all(func(i): return i.hue in [0, 1, 2, 9])
		"steps": 
			for id in r[1]: var a = _in(id); if not _full(a) or not _climb(a, 1): return false
			return true
		"down": var a = _in(r[1]); return _full(a) and _climb(a, -1)
		"rainbow": var a = _in(r[1]); return _full(a) and _mono(a.map(func(i): return i.hue))
		"mirror":
			for id in r[1]:
				var a = _in(id); if not _full(a): return false
				for i in a.size() / 2: if a[i].hue != a[-1 - i].hue or a[i].kind != a[-1 - i].kind: return false
			return true
		"alt": var a = _in(r[1]); return _full(a) and range(1, a.size()).all(func(i): return a[i].hue != a[i-1].hue)
		"altkind": var a = _in(r[1]); return _full(a) and range(1, a.size()).all(func(i): return a[i].kind != a[i-1].kind)
		"pairs": var a = _in(r[1]); return _full(a) and range(0, a.size(), 2).all(func(i): return a[i].hue == a[i+1].hue)
		"pairs2": var a = _in(r[2]); return range(1, a.size()).any(func(i): return _is(a[i], r[1]) and _is(a[i-1], r[1]))
		"end": var a = _in(r[2]); var i = {"left": 0, "right": a.size() - 1, "mid": a.size() / 2}[r[3]]; return _is(a[i], r[1])
		"ends": var a = _in(r[2]); return _is(a[0], r[1]) and _is(a[-1], r[1])
		"apart", "beside":
			var near = false; var seen = 0
			for it in items:
				if not (_is(it, r[1]) or _is(it, r[2])): continue
				if it.state != "placed": return false
				if _is(it, r[1]): for o in items: if _is(o, r[2]) and o.state == "placed" and o.surf.id == it.surf.id and absi(o.slot - it.slot) == 1: near = true
			return near if r[0] == "beside" else not near
		"single": for i in r[2].size(): if not _is(_in(r[2][i])[0], "%s:%d" % [r[1], r[3][i]]): return false
		"match": var a = _in(r[1]); var b = _in(r[2]); return _full(a) and _full(b) and range(a.size()).all(func(i): return a[i].hue == b[i].hue)
	return r[0] == "single"
func _climb(a, sg): return range(1, a.size()).all(func(i): return (a[i].h - a[i-1].h) * sg >= -0.001)

# ---------- tests and previews
func autofill():
	for s in sources: s.q = []; s.gone = true; s.node.visible = false
	for s in surfs:
		if s.has("floor") or s.accept.is_empty(): continue
		var l = items.filter(func(i): return i.state != "placed" and (i.want == s.id if rule == "puzzle" else (i.cat in s.accept or i.kind in s.accept)))
		for i in mini(l.size(), s.slots.size()):
				var it = l[i]; it.fold = 0
				if it.kind == "folded": it.mi.mesh = mesh("item_folded")
				_put(it, s, i, rest_pos(it, s, i), slot_scale(it, s)); it.node.position = it.home; it.node.rotation = Vector3.ZERO; it.node.scale = Vector3.ONE * it.hscale
	for x in extras:
		x.done = true
		if x.t == "jar": x.v = 1.0; x.fill.scale.y = 0.24; x.lid.visible = true
		elif x.t == "dirt": x.node.visible = false
		else: x.node.rotation.z = 0
	_check_state(false)
func _debug():
	var o = []
	for i in items.size():
		var it = items[i]; var r = item_rect(it) if it.state != "queue" else Rect2(); var tg = []
		if it.state == "tray":
			for s in surfs: 
				if s.has("floor") or not can(it, s) or (rule == "puzzle" and it.want != s.id): continue
				for k in s.slots.size(): if occupant(s, k) == null: var c = proj(rest_pos(it, s, k) + Vector3(0, minf(it.h, 0.5) * 0.5 if not it.hang else -minf(it.h, 0.6) * 0.5, 0)); tg = [c.x, c.y]; break
				if tg.size(): break
		o.append({"i": i, "k": it.kind, "hue": it.hue, "st": it.state, "a": it.area, "x": r.get_center().x, "y": r.get_center().y, "to": tg, "s": it.surf.id if it.surf != null else ""})
	return {"items": o, "area": area, "src": sources.filter(func(s): return s.active and not s.gone).map(func(s): var c = proj(s.pos + Vector3(0, 0.2, 0.25)); return {"a": s.area, "x": c.x, "y": c.y, "n": s.q.size()}), "ex": extras.map(func(x): var c = proj(x.node.position + x.c); return {"t": x.t, "a": x.area, "d": x.done, "x": c.x, "y": c.y}), "rules": rules.map(func(r): return r.ok), "done": done_n, "total": total, "fps": Engine.get_frames_per_second(), "scale": get_viewport().scaling_3d_scale, "zoom": zoom}

# ---------- every frame
func burst(p, n, c = Color("fff3b8")):
	for f in fxp:
		if n <= 0: break
		if f.l > 0: continue
		n -= 1; f.l = rng.randf_range(0.45, 0.95); f.m = f.l; f.p = p; f.v = Vector3(rng.randf_range(-1, 1), rng.randf_range(-0.2, 1.3), rng.randf_range(0, 0.6)) * rng.randf_range(0.3, 0.95); f.s = rng.randf_range(0.03, 0.085); f.c = c.lerp(Color.WHITE, rng.randf_range(0.2, 0.75)); f.r = rng.randf() * 3
func _process(dt):
	t += dt; if world == null: return
	dt = minf(dt, 0.05); idle += dt
	if intro > 0: intro -= dt; if intro <= 0.9 and intro + dt > 0.9: pass
	cam_tgt = _cam_goal(); cam_pos = cam_pos.lerp(cam_tgt, 1.0 - exp(-dt * (3.2 if outro or intro > 0 else 6.5)))
	cam.position = cam_pos + Vector3(sin(t * 0.35) * 0.035, cos(t * 0.27) * 0.02, 0); var tilt_deg = -4.5 if not outro and intro <= 0.9 else -1.5; cam.rotation_degrees.x = lerpf(cam.rotation_degrees.x, tilt_deg, 1.0 - exp(-dt * 4))
	sun.directional_shadow_max_distance = cam_pos.z + 3.5
	if drag: _update_drag(dt)
	elif press_obj != null and press_obj.has("t") and press_obj.t == "jar" and not press_obj.done: _pour(press_obj, dt)
	# sparkles
	var n = 0
	for f in fxp:
		if f.l <= 0: continue
		f.l -= dt; f.p += f.v * dt; f.v.y -= 1.5 * dt; f.v *= 1.0 - dt * 1.4; var k = maxf(f.l / f.m, 0.0); var s = f.s * sin(minf(k * 1.4, 1.0) * PI * 0.5) * 1.25; fx.set_instance_transform(n, Transform3D(Basis(Vector3(0, 0, 1), f.r + t).scaled(Vector3.ONE * s), f.p)); fx.set_instance_color(n, Color(f.c.r, f.c.g, f.c.b, minf(1.0, k * 2))); n += 1
	fx.visible_instance_count = n
	n = 0
	for it in items:
		if it.state == "queue" or it.hang and it.state == "placed" or n >= 90: continue
		var gy = 0.036 if it.state == "tray" else (it.home.y if it.state == "placed" else -9.0)
		if gy < 0:
			if target == null or it.hang: continue
			gy = target.p.y
		if it.surf != null and it.surf.id == "hamper": continue
		var up = clampf((it.node.position.y + it.lo * it.node.scale.x - gy) * 1.5, 0.0, 1.0); var k = it.node.scale.x * (0.68 + up * 0.3); blobs.set_instance_transform(n, Transform3D(Basis.from_scale(Vector3(it.w * k, 1, maxf(it.d, 0.16) * k)), Vector3(it.node.position.x, gy + 0.004, it.node.position.z))); blobs.set_instance_color(n, Color(0.13, 0.05, 0.10, 0.50 * (1.0 - up * 0.7))); n += 1
	blobs.visible_instance_count = n
	# gentle nudge toward the box when nothing is happening
	if idle > 6.0 and not finished:
		idle = 3.5
		for s in sources: if s.active and not s.gone and s.area == area: s.node.scale = Vector3(1.1, 0.88, 1.1); create_tween().tween_property(s.node, "scale", Vector3.ONE, 0.6).set_trans(Tween.TRANS_ELASTIC).set_ease(Tween.EASE_OUT); break
	# keep it smooth on older devices
	fps_t += dt; fps_n += 1
	if fps_t > 2.0 and OS.has_feature("web"):
		var fps = fps_n / fps_t; fps_t = 0.0; fps_n = 0
		if fps < 40 and slow < 4 and intro <= 0: slow += 1; var v = get_viewport(); v.scaling_3d_scale = maxf(v.scaling_3d_scale * 0.85, 0.4); if slow == 2: v.msaa_3d = Viewport.MSAA_DISABLED if px > 2 else Viewport.MSAA_2X
func _update_drag(dt):
	var it = drag; var p = finger - Vector2(0, 34.0 * px); target = find_target(it, p); var o = cam.project_ray_origin(p); var n = cam.project_ray_normal(p); var pos = o + n * ((1.35 - o.z) / n.z); var mid = (it.lo + it.h * 0.5); pos.y -= mid
	var rot = 0.0
	if target != null: 
		var hov = target.p + Vector3(0, 0.05 if not it.hang else 0.0, 0.16 if not target.s.has("floor") else 0.0); pos = pos.lerp(hov, 0.82); ring.visible = true; var c = target.p; ring.position = c + Vector3(0, 0.03 if not it.hang else 0.0, 0.05); var rs = 0.10 + 0.012 * sin(t * 9); ring.scale = Vector3(maxf(it.w * 0.55, rs), rs * 0.55, 1); 
		if it.hang: ring.scale = Vector3(rs, rs, 1)
		it.hscale = lerpf(it.hscale, target.k, 1 - exp(-dt * 14))
	else: ring.visible = false; it.hscale = lerpf(it.hscale, 1.0 if it.h < 0.9 else 0.85, 1 - exp(-dt * 10))
	var old = it.node.position; it.node.position = old.lerp(pos, 1.0 - exp(-dt * 22)); var vel = (it.node.position - old) / maxf(dt, 0.001)
	tilt = tilt.lerp(Vector3(clampf(vel.y * 0.03, -0.25, 0.25), 0, clampf(-vel.x * 0.06, -0.4, 0.4)), 1 - exp(-dt * 10)); it.node.rotation = Vector3(tilt.x, it.spin if rule == "free" else lerp_angle(it.node.rotation.y, 0.0, 0.2), tilt.z); it.node.scale = it.node.scale.lerp(Vector3.ONE * it.hscale * 1.06, 1 - exp(-dt * 16))
	# glowing dots on every open spot that fits
	var k = 0
	if rule != "free":
		for s in surfs:
			if s.has("floor") or not can(it, s): continue
			for i in s.slots.size():
				if k >= 64 or occupant(s, i) != null: continue
				var r = 0.045 + 0.012 * sin(t * 6 + i); dots.set_instance_transform(k, Transform3D(Basis.from_scale(Vector3(r, r, 1)), s.slots[i] + Vector3(0, 0.05 if s.kind != "hang" else 0.0, 0.12))); dots.set_instance_color(k, Color(1, 1, 0.92, 0.85)); k += 1
	dots.visible_instance_count = k
func _pour(x, dt):
	x.v = minf(1.0, x.v + dt * 0.42); x.fill.scale.y = 0.02 + 0.225 * x.v
	if t > hold_sound:
		hold_sound = t + 0.055; sfx("pour", int(x.v * 20)); var b = part("_bead", x.col, x.node); b.position = Vector3(rng.randf_range(-0.05, 0.05), 0.62, rng.randf_range(-0.03, 0.03)); var w = create_tween(); w.tween_property(b, "position:y", 0.03 + x.fill.scale.y, 0.22).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD); w.tween_callback(b.queue_free)
	if x.v >= 1.0: x.done = true; press_obj = null; x.lid.visible = true; x.lid.position.y = 0.7; var w = create_tween(); w.tween_property(x.lid, "position:y", 0.285, 0.3).set_trans(Tween.TRANS_BOUNCE).set_ease(Tween.EASE_OUT); w.tween_callback(func(): burst(x.node.position + Vector3(0, 0.35, 0.1), 16, x.col)); sfx("snap", 9); _check_state(true)
