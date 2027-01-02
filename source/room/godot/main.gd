extends Node3D
## A room you can do anything in. The page (index.html) loads files and draws the menus; this file owns the 3D room.
var LAMPS = {   # bulb position, kind of shade (0 bare, 1 solid, 2 fabric), strength, which way it points
	"flamp": [Vector3(0, 1.37, 0), 2.0, 1.5], "arc": [null, 1.0, 2.6], "tlamp": [Vector3(0, 0.34, 0), 2.0, 0.8], "pend": [null, 1.0, 2.6], "globe": [Vector3(0, -0.8, 0), 0.0, 2.0],
	"chand": [Vector3(0, -0.45, 0), 0.0, 2.6], "dlamp": [Vector3(0.013, 0.75, -0.2), 1.0, 1.1, Vector3(0, -0.94, -0.34)], "candle": [Vector3(0, 0.1, 0), 0.0, 0.09], "candst": [Vector3(0, 0.236, 0), 0.0, 0.09]}
const GLOW = {"shade": 0.85, "glow": 3.0, "@globe0": 0.9, "@globe2": 3.0, "@chand1": 3.0, "@chand0": 0.7, "@dlamp1": 3.0, "neon": 0.8}
var MIRRORS = {"mirr": [Vector3(0, 0, 1)], "mirg": [Vector3(0, 0, 1)], "mirf": [Vector3(0, 0.0998334, 0.9950042)], "mirw": [Vector3(0, 0, 1)], "bc_mir": [Vector3(0, 0, 1)], "bc_war": [Vector3(0, 0, 1)]}
const BOX = {"kdraw": [[0.0], 0.24, 0.3, [0.133, 0.463, 0.713]], "kdraw2": [[0.0], 0.39, 0.3, [0.133, 0.463, 0.713]], "vanity": [[-0.4, 0.4], 0.155, 0.26, [0.32, 0.59]], "fridge": [[0.0], 0.37, 0.36, [0.205]], "ts_dr1": [[0.0], 0.2, 0.316, [0.045]], "ts_dr2": [[0.0], 0.2, 0.316, [0.045, 0.365]]}   # open drawers: middles, half width, cabinet front, floors
const PULL = {"kdraw": [[0.1, 0.43, 0.42, 0.0], [0.43, 0.68, 0.30, 0.0], [0.68, 0.86, 0.18, 0.0]], "kdraw2": [[0.1, 0.43, 0.42, 0.0], [0.43, 0.68, 0.30, 0.0], [0.68, 0.86, 0.18, 0.0]], "vanity": [[0.29, 0.56, 0.28, 0.2], [0.56, 0.82, 0.16, 0.2]], "fridge": [[0.1, 0.64, 0.36, 0.0]], "ts_dr1": [[0.0, 0.17, 0.4, 0.0]], "ts_dr2": [[0.0, 0.33, 0.44, 0.0], [0.33, 0.61, 0.28, 0.0]]}   # drawers: from, to, how far they slide, only beyond this x
# time of day: when, daylight, sun, sky, glow at the horizon, sun height and direction (degrees), how far your eyes adapt
const DAY = [[0.0, Vector3(0.62, 0.57, 0.57), Vector3(0.72, 0.46, 0.25), Vector3(0.92, 0.78, 0.70), Vector3(0.45, 0.25, 0.12), 13.0, 60.0, 1.08], [0.3, Vector3.ONE, Vector3.ONE, Vector3.ONE, Vector3.ZERO, 31.51, 46.8, 1.0],
	[0.62, Vector3(0.56, 0.43, 0.37), Vector3(0.72, 0.32, 0.12), Vector3(0.80, 0.52, 0.38), Vector3(0.95, 0.36, 0.10), 10.0, 32.0, 1.15], [0.8, Vector3(0.11, 0.13, 0.22), Vector3.ZERO, Vector3(0.13, 0.17, 0.33), Vector3(0.22, 0.09, 0.09), 5.0, 28.0, 1.5], [1.0, Vector3(0.02, 0.027, 0.052), Vector3.ZERO, Vector3(0.010, 0.016, 0.042), Vector3.ZERO, 5.0, 28.0, 1.7]]
var js_g = null; var cb = null
var cam: Camera3D; var svp: SubViewport; var scam: Camera3D; var looking = false; var aura; var ghm: ShaderMaterial; var ghosts = {}; var gh_k = 0; var cen_q: MeshInstance3D; var env: Environment
var com = {}                 # shader values every surface shares
var roam = preload("res://roam.gd").new().setup(self)   # out of the door and onto the street
var pose = preload("res://pose.gd").new().setup(self)   # sitting, crouching, jumping while walking
var mats = {}; var tex = {}; var assets = {}; var defs = {}; var mcache = {}; var need = {}; var began = null
var stairs = []; var tall = false; var R = {}; var RM = []; var HB = AABB(); var SH = []; var cur = 0; var st = []; var inside = false; var surf = {}; var brush = null; var pin = -1; var auto = []; var vm = "orbit"; var stick = Vector2(); var goal = null; var stuck = 0.0; var ssz = 9.4; var seen_key = null; var sm_wait = 0.0; var sky: MeshInstance3D
var items = {}; var uid = 1; var sel = 0
var yaw = -0.46; var pitch = 0.17; var dist = 5.6; var tgt = Vector3(0.45, 0.9, -0.35); var gy = -0.46; var gp = 0.17; var gd = 5.6; var gt = Vector3(0.45, 0.9, -0.35)
var touches = {}; var mode = ""; var start_p = Vector2(); var moved = false; var grab = Vector2(); var drag_uid = 0; var pinch = 0.0; var pinch_mid = Vector2()
var sm_left = 3; var see_all = true; var sm_dirty = 3: set = _stale, get = _left
var wake = 0; var px = 1.0; var last_wall = -1; var fpsn = 0; var fpst = 0.0; var scale3 = 1.0; var thumb = false
var low = 0.0
var pen = null; var pp = {}; var pb = {}; var dab = {}; var stroke = null   # brushwork: strokes for each surface, and the pictures they make
var tap1 = false   # things move only once they have been tapped
var lock = []   # rooms that may not be changed
var WX = null; var HN = ""; var hood = null   # the street again, standing round the house you are in
var plan = null   # the builder's drawing, while something is being built in
var strt = null   # the street, when that is what is shown
func _lk(i) -> bool:
	if not RM[int(i)].id in lock: return false
	emit("locked", {"r": int(i)}); return true
var allm = []; var sunmats = []; var lit_n = -1; var lsv = []; var day = {"t": 0.3, "b": 0.0, "w": 0.0, "k": 1.0}; var rot = {}; var finger = Vector2(); var blob: Texture2D; var white_env: Environment; var mir_n = 3
# what each camera sees: 1 everything, 2 sun shadows, 4 your eye only, 8 lamp shadows, 16 mirrors only

var clk = load("res://tick.gd").new()   # clocks
var wat = load("res://water.gd").new()   # running water
func _ready():
	clk.M = self
	get_viewport().msaa_3d = Viewport.MSAA_4X
	cam = Camera3D.new(); cam.near = 0.05; cam.far = 80; cam.cull_mask = 5; add_child(cam)
	var we = WorldEnvironment.new(); env = Environment.new(); env.background_mode = Environment.BG_COLOR; env.background_color = Color("#e9e6e1"); env.tonemap_mode = Environment.TONE_MAPPER_LINEAR; we.environment = env; add_child(we)
	cen_q = MeshInstance3D.new(); var cq = PlaneMesh.new(); cq.size = Vector2.ONE * 0.72; cen_q.mesh = cq; var cm = ShaderMaterial.new(); cm.shader = load("res://center.gdshader"); cm.render_priority = 6; cen_q.material_override = cm; cen_q.visible = false; add_child(cen_q)
	aura = load("res://aura.gd").new(); aura.set_layer(4); add_child(aura); ghm = ShaderMaterial.new(); ghm.shader = load("res://ghost.gdshader"); ghm.render_priority = 90
	var g = Gradient.new(); g.set_color(0, Color(0.35, 0.35, 0.35)); g.set_color(1, Color.WHITE); g.add_point(0.45, Color(0.6, 0.6, 0.6)); var gt2 = GradientTexture2D.new(); gt2.gradient = g; gt2.width = 64; gt2.height = 64; gt2.fill = GradientTexture2D.FILL_RADIAL; gt2.fill_from = Vector2(0.5, 0.5); gt2.fill_to = Vector2(1.0, 0.5); blob = gt2
	if OS.has_feature("web"):
		js_g = JavaScriptBridge.get_interface("G"); cb = JavaScriptBridge.create_callback(_js); js_g.setGodot(cb); px = float(js_g.dpr)
		hq = bool(js_g.hq); desk = bool(js_g.desk); scale3 = clampf(2.0 / px, 0.5, 1.0); fine = scale3; var last = float(js_g.sc)
		if not desk: scale3 = clampf(last * 1.05 if last > 0.2 else sqrt((1.6e6 if _pix() > 3.4e6 else 1.15e6) / _pix()), 0.8 / px, fine)   # an iPad has four times the dots of a phone
		if desk: scale3 = clampf(sqrt(2.4e6 / _pix()), 0.4, scale3); var was = float(js_g.sc); if was > 0.2: scale3 = clampf(was * 1.12, 0.35, scale3)   # a big window on a computer is a great deal more to draw than a phone; and what ran well last time
		get_viewport().scaling_3d_scale = scale3; get_viewport().mesh_lod_threshold = 0.8
		if px > 1.5 and not desk: get_viewport().msaa_3d = Viewport.MSAA_2X   # so fine a screen needs no more
		pq = str(js_g.pq)   # the player's own choice of picture quality
		if pq == "h": scale3 = fine if desk else clampf(2.4 / px, 0.5, 1.0); fine = scale3; get_viewport().scaling_3d_scale = scale3; get_viewport().msaa_3d = Viewport.MSAA_4X; get_viewport().mesh_lod_threshold = 0.4
		elif pq == "l": scale3 = minf(scale3, clampf(sqrt(7.0e5 / _pix()), 0.4, 1.0)); fine = scale3; get_viewport().scaling_3d_scale = scale3; get_viewport().msaa_3d = Viewport.MSAA_DISABLED if px > 1.5 else Viewport.MSAA_2X; get_viewport().mesh_lod_threshold = 1.6
		var low = int(js_g.low)   # this device ran out of graphics memory lately: 1 lighter, 2 lightest
		if low > 0: fine = 0.0; scale3 = minf(scale3, 1.25 / px if low == 1 else 1.0 / px); get_viewport().scaling_3d_scale = scale3; get_viewport().msaa_3d = Viewport.MSAA_DISABLED; lite = low > 1; blind = lite
		emit("ready", {})

var slow = 0.0; var jobs = []; var got_at = 0.0; var few = false; var lamp_dirty = false; var lamp_key = null; var lamp_at = [null, null, null, null]   # which lamps light the rooms in sight
var tl = 0; var tf = -9; var pq = ""; var hq = false; var desk = false; var lite = false; var blind = false; var hold = false
func _casters(f: bool):   # while something is being carried, only the rooms in sight throw shadows
	if f == few: return
	few = f
	for u in items: var it = items[u]; if it.has("z"): it.z.layers = 0 if f and not it.get("see", true) else 2 if LAMPS.has(it.id) else 10
func _pix() -> float: var s = get_viewport().get_visible_rect().size; return maxf(s.x * s.y, 1.0)
var fine = 0.0; var crisp = false; var calm = 0.0; var calm_n = 0   # the sharpness for a view that stands still
func _calm(dt, still: bool):
	if fine < scale3 * 1.12 or hq or desk or lite: return
	if calm_n > 0: calm_n -= 1; still = still or wake <= calm_n   # the few pictures that sharpening itself asks for are no movement
	calm = calm + dt if still and touches.is_empty() and need.is_empty() and jobs.is_empty() and sm_left == 0 else 0.0
	if crisp != (calm > 0.3): crisp = calm > 0.3; get_viewport().scaling_3d_scale = fine if crisp else scale3; fpsn = 0; fpst = 0.0; wake = maxi(wake, 3 if crisp else 1); calm_n = wake if crisp else 0; if crisp: mir_n = 2
var up_n = 0; var up_was = 0.0
var eased = []; var cap_at = -99999   # what was eased, and when easing last turned out to be no help
func tune(dt):   # when the pictures come too slowly, ease off a step at a time: sharpness, smooth edges, then the street beyond the windows
	var tn = Time.get_ticks_msec(); var fr = Engine.get_process_frames(); var gone = fr != tf + 1; tf = fr; dt = (tn - tl) / 1000.0; tl = tn   # by the clock: the engine never owns up to more than an eighth of a second
	if gone: fpsn = 0; fpst = 0.0; return
	fpsn += 1; fpst += dt
	if fpst < 1.2 or fpsn < 4: return
	var f = fpsn / fpst; fpsn = 0; fpst = 0.0; var v = get_viewport()
	if hq or crisp or not need.is_empty() and f > 14.0: eased = []; return   # things still arriving make small hitches of their own
	if eased.size():   # did the last step help? A phone saving its battery shows 30 a second whatever is drawn, and may as well be sharp
		if f < eased[0] * 1.07 and f > 22.0: scale3 = eased[1]; v.scaling_3d_scale = scale3; v.msaa_3d = eased[2]; cap_at = tn; eased = []; emit("eased", {"s": scale3}); return
		eased = []
	if f > 55.0 and not desk and scale3 < fine * 0.97 and up_n < 9:   # room to spare: a little sharper, unless that turns out too much
		up_n += 1
		if up_n % 3 == 0: up_was = scale3; scale3 = minf(scale3 * 1.14, fine); v.scaling_3d_scale = scale3; emit("eased", {"s": scale3})
		return
	if f < 50.0 and up_was > 0.0: scale3 = up_was; up_was = 0.0; up_n = 9; v.scaling_3d_scale = scale3; emit("eased", {"s": scale3}); return
	if f > 50.0 or f > 22.0 and tn - cap_at < 60000 or pq == "h" and f > 24.0: return   # whoever asked for the sharpest picture keeps it unless it really drags
	var lo = clampf(sqrt((7.0e5 if f < 29.0 else 1.1e6) / _pix()), 0.35, 1.0) if desk else clampf(sqrt((5.0e5 if f < 29.0 else 8.0e5) / _pix()), 0.7 / px, 1.4 / px)
	eased = [f, scale3, v.msaa_3d]
	if scale3 > lo * 1.04: scale3 = maxf(scale3 * (0.72 if f < 15.0 else 0.85), lo); v.scaling_3d_scale = scale3; emit("eased", {"s": scale3})
	elif v.msaa_3d == Viewport.MSAA_4X: v.msaa_3d = Viewport.MSAA_2X
	elif f < 22.0 and v.msaa_3d == Viewport.MSAA_2X: v.msaa_3d = Viewport.MSAA_DISABLED
	elif f < 16.0 and hood and hood.up and not blind and not hold:   # first a plainer street, and only if that is still too much, none from indoors
		if lite: blind = true
		else: lite = true; hood.thin()
	else: eased = []
func vdraws(v): return [RenderingServer.viewport_get_render_info(v.get_viewport_rid(), RenderingServer.VIEWPORT_RENDER_INFO_TYPE_VISIBLE, RenderingServer.VIEWPORT_RENDER_INFO_DRAW_CALLS_IN_FRAME), RenderingServer.viewport_get_render_info(v.get_viewport_rid(), RenderingServer.VIEWPORT_RENDER_INFO_TYPE_VISIBLE, RenderingServer.VIEWPORT_RENDER_INFO_PRIMITIVES_IN_FRAME)] if v else null
func _stale(v): see_all = true; sm_left = maxi(sm_left, v)   # something moved: look over what is in sight, and draw the shadows again (v times, for what is still settling)
func _left(): return sm_left
func still() -> String:   # what is on the screen now, small
	var im = get_viewport().get_texture().get_image(); if im == null or im.is_empty(): return ""
	var k = minf(1.0, 720.0 / maxf(im.get_width(), im.get_height())); im.convert(Image.FORMAT_RGBA8); im.resize(int(im.get_width() * k), int(im.get_height() * k), Image.INTERPOLATE_BILINEAR); return "%d,%s" % [im.get_width(), Marshalls.raw_to_base64(im.get_data())]   # the page makes a jpeg of it
func emit(n, d): if js_g: js_g.on(n, JSON.stringify(d))
func buf(k) -> PackedByteArray: return JavaScriptBridge.js_buffer_to_packed_byte_array(js_g.take(int(k)))
func _js(args):
	var d = JSON.parse_string(str(args[1])); wake = 30
	if str(args[0]) in ["turn", "tip", "rot", "straight", "del", "size", "send", "split", "tie", "center", "nudge"] and items.has(sel) and items[sel].get("pk", false): return
	if strt and strt.yd and strt.yd.h != "" and strt.yd.cmd(str(args[0]), d): return
	match str(args[0]):
		"defs":
			mats = d.mats; wat.M = self
			for c in d.cat:
				defs[c.id] = c
				if c.has("fl"): fires[c.id] = c.fl; LAMPS.erase(c.id)
				if c.has("wa"): wat.W[c.id] = c.wa
				if c.has("il"): inner[c.id] = [Vector3(c.il[0], c.il[1], c.il[2]), 0.0, float(c.il[3]), Vector3.DOWN, int(c.il[4])]
				if c.has("l") and not LAMPS.has(c.id): LAMPS[c.id] = [Vector3(c.l[0], c.l[1], c.l[2]), float(c.l[3]), float(c.l[4])]
				if c.has("hs"): HANG[c.id] = _v(c.hs)
				if c.has("pg"):
					var q = []
					for j in range(0, c.pg.size(), 3): q.append(Vector3(c.pg[j], c.pg[j + 1], c.pg[j + 2]))
					PEGS[c.id] = [q, -9.0]; RAILS.append(c.id)
				if c.has("ph"): HATS[c.id] = _v(c.ph)
				if c.has("pt"): PEGS[c.id] = [[_v(c.pt)], -9.0]; STANDS[c.id] = true
				if c.has("pk"):
					var q = []
					for j in range(1, c.pk.size(), 3): q.append(Vector3(c.pk[j], c.pk[j + 1], c.pk[j + 2]))
					PEGS[c.id] = [q, c.pk[0]]
				if c.has("mi"): MIRRORS[c.id] = range(0, c.mi.size(), 3).map(func(i): return Vector3(c.mi[i], c.mi[i + 1], c.mi[i + 2]))   # which way each of its glasses faces
		"room": _room(d)
		"street": strt = Node3D.new(); strt.set_script(load("res://street.gd")); add_child(strt); strt.build(self, buf(d.b), d.look, d.get("from"), "", _lots(d), d.get("built", []))
		"hood":
			if d.has("b"): hood = Node3D.new(); hood.set_script(load("res://street.gd")); add_child(hood); hood.build(self, buf(d.b), d.look, null, d.h, _lots(d), d.get("built", []))
			elif hood: hood.cmd(d)
		"st":
			if strt: strt.cmd(d)
			elif hood and d.has("lot"): d.lot.b = buf(d.lot.b); hood.queue.append(d.lot)
			elif hood and d.has("peek"): hood._peek(d.peek); wake = 20
			elif hood and d.has("drive"): roam.drive()
		"weather":
			if not WX: WX = Node3D.new(); WX.set_script(load("res://weather.gd")); add_child(WX); WX.setup(self)
			WX.set_to(d); if strt: strt._light(strt.day2)
			elif RM.size(): _push(WX.covers({})); _light()
			wake = 30
		"tex": _tex(d)
		"asset": _asset(d)
		"down": _spawn_drag(d.id, Vector2(d.x, d.y) * px, d.t if d.get("t") != null else defs[d.id].get("t0"))
		"drag": if drag_uid: _drag(Vector2(d.x, d.y) * px)
		"up": _end_drag(d.get("cancel", false))
		"add": _add_center(d.id, d.t if d.get("t") != null else defs[d.id].get("t0"), d.get("f", {}))   # t0: the color a thing starts out in
		"turn": _turn(float(d.a))
		"tip": _tip()
		"rot": _rot(d)
		"straight": _straight()
		"lamp": _lamp(d)
		"switch": if not strt and int(d.r) < RM.size(): _room_lamps(int(d.r))
		"dusk": _dusk(d)
		"plates":
			if plates: plates.queue_free()
			plates = null
			if RM.size() and d.get("r", []).size(): plates = load("res://plates.gd").new(); add_child(plates); plates.setup(self, d); see_all = true
		"light":
			for k in day: day[k] = float(d.get(k, day[k]))
			if clock >= 0.0: clock = day.t
			_light()
			if d.get("done", false): _changed()
		"now": clk.set_now(d)   # the hour for every clock in the house
		"clock":   # what time it is, the same in the house and round it
			clock = float(d.t); day.t = clock; if RM.size(): _light()
		"tint": _tint(d.c)
		"cloth": _cloth(d)
		"glim": _glim(d)
		"copy": _copy()
		"del": _delete()
		"desel": _select(0)
		"brush": brush = d if d.has("f") else null
		"pen": pen = d if d.has("k") or d.has("look") else null
		"open": _open()
		"center": _center()
		"pin": _pin(d)
		"reach": _reach(d)
		"survey": roam.survey(d)
		"tapfirst": tap1 = d.on
		"size": _resize(d.id)
		"fit": _span_fit(d)
		"send": _send(int(d.r))
		"doors": _all_doors()
		"window": _window(int(d.w), d.get("on"))
		"tie": _tie(d)
		"split": _split()
		"lock": lock = d.k; _select(0)
		"scheme": _scheme(d)
		"walk":
			_walk(d.on)
			if d.on and d.get("out", false): roam.begin()
		"pose": pose.act(d)
		"lift": _lift(d)
		"sit": _sit(d)
		"stick":   # x, y: the pad. t turns, v looks up and down, s steps sideways, run goes faster: the keys and the mouse
			stick = Vector2(d.x, d.y); gas = d.get("g"); keys = Vector3(d.get("t", 0.0), d.get("v", 0.0), d.get("s", 0.0)); run = d.has("run"); stk = 0.0 if d.has("hb") else -1.0; wake = 30
			if stick != Vector2() or keys.z: goal = null
		"gaze": _gaze(Vector2(d.x, d.y) * px)
		"zoomby":
			wake = 30
			if strt: strt.zoom(float(d.k))
			else: _zoom(float(d.k))
		"nudge": _nudge(Vector2(d.x, d.y))
		"clip": if items.has(sel): emit("clip", {"id": items[sel].id.trim_suffix("_o"), "t": items[sel].t, "f": items[sel].f})
		"lift":   # the page has lost sight of the fingers (another app, a call): none of them is down any more
			stick = Vector2(); keys = Vector3(); stk = -1.0
			if vm == "walk": touches.clear()
			if strt: strt.touches.clear()
		"over": _over(d.on)
		"outside": _outside(d.on)
		"hop": _hop(int(d.r))
		"at": emit("at", _at())
		"out": emit("out", _at())
		"load": _load(d)
		"pile": _pile(d.ids, float(d.get("w", 1.0)))
		"sheet": low = float(d.f)
		"hide": get_viewport().disable_3d = true
		"show": get_viewport().disable_3d = false; sm_dirty = 3
		"view": gy = d.yaw; gp = d.pitch; gd = d.dist; if d.has("t"): gt = Vector3(d.t[0], d.t[1], d.t[2]);
		"snapview": yaw = gy; pitch = gp; dist = gd; tgt = gt; _cam()
		"thumb": _thumb(d)
		"peek": _peek(d)
		"boxes":
			wake = 9
			var bx = []; for i in RM.size(): bx.append({"i": i, "id": RM[i].id, "lo": [RM[i].lo.x, RM[i].lo.y, RM[i].lo.z], "hi": [RM[i].hi.x, RM[i].hi.y, RM[i].hi.z], "out": RM[i].out != null, "need": need.size()})
			emit("boxes", bx)
		"looking": looking = d.get("on", true); _select(0)
		"tput": tput = d.on
		"bring": _bring(d)
		"awake": _awake(d)
		"spotat":   # on foot, glide to one spot and look at one thing
			if vm == "walk": goal = null; stick = Vector2(); gt = Vector3(d.at[0], d.at[1], d.at[2]); gy = d.yaw; gp = d.pitch; wake = 30
		"plan":
			if not plan: plan = Node3D.new(); plan.set_script(load("res://plan.gd")); add_child(plan); plan.setup(self)
			if d.has("on"): plan.show_plan(d)
			if d.has("walls"): plan.walls({"r": d.walls})
			if d.has("dims"): plan.mark(d.dims)
		"swap": _swap(d)
		"select": _select(int(d.u) if items.has(int(d.u)) else 0)
		"swings":   # for the tests: every door, how it hangs and what is in its way
			var o = []
			for u in items:
				if items[u].k != "d" or _gar(items[u]): continue
				_swing(items[u]); var it = items[u]; o.append([u, it.id, RM[it.r].id, it.wl, it.get("mir", false), it.get("sw", -1), snappedf(it.n.position.x, 0.01), snappedf(it.n.position.y, 0.01), snappedf(it.n.position.z, 0.01)])
			emit("debug", {"doors": o})
		"debug":
			if d.has("fov"): set_meta("fov", d.fov)
			hold = d.get("hold", hold); lite = lite and not hold; blind = lite and blind; _thin(d.get("thin", false)); emit("debug", _debug())
		"pick": emit("pick", {"u": _pick(Vector2(d.x, d.y) * px), "g": ghosts.keys()})
		"cost": emit("cost", _cost())
		"perf":
			if d.get("tx"):   # what fills the memory for pictures
				var o = {}
				for k in tex: if tex[k] is Texture2D: o[k] = [tex[k].get_width(), tex[k].get_height(), tex[k].get_format() if tex[k] is ImageTexture else -1]
				if strt != null:
					for k in strt.peeps: o["peep " + k] = [strt.peeps[k].t.get_width(), strt.peeps[k].t.get_height(), 4]
				emit("texs", o); return
			var ri = RenderingServer; emit("perf", {"draws": ri.get_rendering_info(ri.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME), "tris": ri.get_rendering_info(ri.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME), "objs": ri.get_rendering_info(ri.RENDERING_INFO_TOTAL_OBJECTS_IN_FRAME), "tex": ri.get_rendering_info(ri.RENDERING_INFO_TEXTURE_MEM_USED) / 1048576.0, "buf": ri.get_rendering_info(ri.RENDERING_INFO_BUFFER_MEM_USED) / 1048576.0, "proc": Performance.get_monitor(Performance.TIME_PROCESS) * 1000.0, "nodes": Performance.get_monitor(Performance.OBJECT_NODE_COUNT), "ram": OS.get_static_memory_usage() / 1048576.0, "size": [get_viewport().get_visible_rect().size.x, get_viewport().get_visible_rect().size.y], "scale": scale3, "frames": Engine.get_process_frames(), "sd": sm_left, "sun": vdraws(svp), "main": vdraws(get_viewport()), "lamps": lsv.map(func(q): return vdraws(q[0])), "mir": items.values().filter(func(i): return i.has("gl")).map(func(i): return vdraws(i.gl[0].mv))})
		"spot": var q = cam.unproject_position(Vector3(d.p[0], d.p[1], d.p[2])) / px; emit("spot", {"x": q.x, "y": q.y})

# ---------- pictures and models arriving from the page
func _img(k, w, h, f = Image.FORMAT_RGBA8, mip = true, gray = false):
	var im = Image.create_from_data(w, h, false, f, buf(k)); if gray: im.convert(Image.FORMAT_R8)
	if mip: im.generate_mipmaps()
	return ImageTexture.create_from_image(im)
func _tex(d):
	var t = {"d": _img(d.d, d.w, d.h, Image.FORMAT_RGBA8, true, d.name == "pic_titles")}; if d.has("n"): t.n = _img(d.n, d.get("nw", d.w), d.get("nh", d.h))
	if d.has("l"): t.l = _img(d.l, 2048, int(d.q.h), Image.FORMAT_RGBA8, false); t.q = d.q   # where the letters of every book title go
	tex[d.name] = t
	if d.name == "sky" and sky: sky.material_override.set_shader_parameter("t", t.d)
func _sp(m, extra = {}):
	allm.append(m)
	for k in com: m.set_shader_parameter(k, com[k])
	for k in extra: m.set_shader_parameter(k, extra[k])
func _dealt(it) -> bool: return it.f.has("title") and it.f.title.size() > 2 and it.f.title[2] == tex.pic_titles.q.reg   # a stretch from the lists of this house's own languages
func _first(it) -> Vector4i:   # where this shelf begins in the lists of titles: along the back, across it, rows of matching volumes across, along
	if not _dealt(it): _deal()
	var k = int(it.f.title[1]) if _dealt(it) else 0; return Vector4i(k & 16383, (k >> 14) & 16383, (k >> 28) & 2047, k >> 39)
func _deal():   # every shelf gets its own stretch of the lists, so that no book stands twice in one home; it is saved with the shelf, and a book taken out of its row keeps its title
	var Q = tex.pic_titles.q; var us = items.keys(); us.sort(); var h = str(RM.map(func(r): return r.id)).hash(); var occ = {}
	for ph in 2:
		for u in us:
			var it = items[u]; if not Q.n.has(it.id) or _dealt(it) == (ph == 1): continue
			var c = Q.n[it.id]; var one = c.size() == 2; var kid = c[0] in [3, 4] if one else c[4] == 1; var L = ["qK" if kid else "qS", "qJ" if kid else "qL", "qV", "qU"]; var k = [0, 0, 0, 0]
			if ph == 0: var p = int(it.f.title[1]); k = [p & 16383, (p >> 14) & 16383, (p >> 28) & 2047, p >> 39]
			for j in 4:
				var off = int(c[1]) if one else 0; var n = int(c[j]) if not one else 1 if j == (3 if c[0] >= 30 else 2 if c[0] >= 10 else int(c[0]) % 3) else 0
				if n == 0: continue
				if ph == 1: k[j] = _gap(occ.get(L[j], []), n, int(Q[L[j]][0]), int(Q[L[j]][1]), h, off)
				if not occ.has(L[j]): occ[L[j]] = []
				occ[L[j]].append([k[j] + off, k[j] + off + n])
			if ph == 1: it.f.title = ["title", k[0] | k[1] << 14 | k[2] << 28 | k[3] << 39, Q.reg]
func _gap(o: Array, n: int, len_: int, m: int, h: int, off: int) -> int:   # the next free stretch: first among the single titles, from a place of this house's own, then among the rest
	var b = h % m
	for s in [[b, m], [0, b], [m, len_], [0, len_]]:
		var p = maxi(s[0], off)
		while p + n <= s[1]:
			var hit = o.filter(func(q): return q[0] < p + n and q[1] > p)
			if hit.is_empty(): return p - off
			p = hit.map(func(q): return q[1]).max()
	return (h + o.size() * 97) % maxi(1, len_ - n)
func _titles(it):   # the lettering on the backs of books
	var k = _first(it); var key = "title|%s" % k
	if not mcache.has(key):
		var m = ShaderMaterial.new(); var t = tex.pic_titles; m.shader = load("res://title.gdshader"); m.render_priority = -1; _sp(m, {"td": t.d, "ld": t.l, "k": k, "at": Vector4i(t.q.s, t.q.l, t.q.xs, t.q.xl), "hv": Vector4i(t.q.ca, t.q.cb, t.q.cu, t.q.cl), "hn": Vector4i(t.q.cm, t.q.nh[0], t.q.nh[1], t.q.nh[2]), "q": PackedInt32Array([t.q.S[0], t.q.qS[0], t.q.L[0], t.q.qL[0], t.q.V[0], t.q.qV[0], t.q.K[0], t.q.qK[0], t.q.J[0], t.q.qJ[0], t.q.U[0], t.q.qU[0]])}); mcache[key] = m
	return mcache[key]
func _mat(name: String, tint, on = false):
	var leaf = name.ends_with("!"); var own = name.begins_with("@"); var gl = GLOW.get(name, 0.0) if on else 0.0; var key = name + "|" + str(tint) + ("*" if gl > 0.0 else "")
	if mcache.has(key): return mcache[key]
	var m = ShaderMaterial.new(); var c = Vector3.ONE; var rec = str(tint).begins_with("="); var tc = Color(str(tint).trim_prefix("=")).srgb_to_linear() if tint != null else Color.WHITE; var tv = Vector3(tc.r, tc.g, tc.b)
	if own:
		m.shader = load("res://leaf.gdshader" if leaf else "res://item.gdshader"); var t = tex[name.trim_prefix("@").trim_suffix("!")]
		_sp(m, {"td": t.d, "tn": t.n, "tex": true, "own": true, "leaf": leaf, "rec": rec, "col": tv * (1.0 if tint == null or rec else 1.15), "glow": gl, "gm": Vector4(-0.62, -0.36, 0.2, 0) if name == "@chand0" else Vector4(-9, 9, -1, 0)})
	else:
		var d = mats[name]
		if d.has("glass"): m.shader = load("res://clear.gdshader"); m.render_priority = 5; _sp(m)
		else:
			m.shader = load("res://item.gdshader"); c = tv * 0.95 if rec else Vector3(d.c[0], d.c[1], d.c[2]) * tv; var e = {"rec": rec, "col": c, "rough": d.r, "metal": d.m, "fab": d.fab, "rep": maxf(d.rep, 0.01), "glow": gl if GLOW.has(name) else d.get("glow", 0.0)}
			if d.has("t"):
				var t = tex[d.t]; e.td = t.d; e.tex = true; e.pic = d.has("pic")
				if t.has("n"): e.tn = t.n
			if d.has("rg"): _rug(e, d, tint, tc)
			_sp(m, e)
	mcache[key] = m; return m
static func _rug(e, d, tint, c):   # a patterned rug: the picked color takes the place of the main one in its pattern, everything else stays
	e.rec = false; e.col = Vector3(d.c[0], d.c[1], d.c[2])
	if tint == null or str(tint) == "#ffffff": return
	var l = pow(0.4122214708 * c.r + 0.5363325363 * c.g + 0.0514459929 * c.b, 1.0 / 3.0); var m = pow(0.2119034982 * c.r + 0.6806995451 * c.g + 0.1073969566 * c.b, 1.0 / 3.0); var s = pow(0.0883024619 * c.r + 0.2817188376 * c.g + 0.6299787005 * c.b, 1.0 / 3.0)
	e.rgs = Vector3(d.rg[0], d.rg[1], d.rg[2]); e.rgt = Vector3(0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s, 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s, 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)
func _arr(P, N, I, U = null, C = null):
	var a = []; a.resize(Mesh.ARRAY_MAX); a[Mesh.ARRAY_VERTEX] = P; a[Mesh.ARRAY_NORMAL] = N; a[Mesh.ARRAY_INDEX] = I
	if U != null: a[Mesh.ARRAY_TEX_UV] = U
	if C != null: a[Mesh.ARRAY_COLOR] = C
	return a
func tri(a) -> TriangleMesh:   # for touch: worked out the first time a finger comes near
	if not a.has("tri"): a.tri = a.mesh.generate_triangle_mesh()
	return a.tri
func _asset(d):
	var am = ArrayMesh.new(); var ms = []; var fc = []; var nf = 0
	var go = []   # hands and pendulums
	for p in d.parts:
		if p.get("h") != null: go.append(clk.take(p, buf(p.P).to_vector3_array(), func(q): return _arr(q, buf(p.N).to_vector3_array(), buf(p.I).to_int32_array(), buf(p.U).to_vector2_array(), buf(p.C).to_color_array()))); continue
		var P = buf(p.P).to_vector3_array(); var J = buf(p.I).to_int32_array(); var far = {}
		for l in p.get("l", []): var lj = buf(l[1]).to_int32_array(); if lj.size() < J.size(): far[float(l[0])] = lj   # lighter versions for when it is far away
		am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, _arr(P, buf(p.N).to_vector3_array(), J, buf(p.U).to_vector2_array(), buf(p.C).to_color_array()), [], far); ms.append(p.m); nf += am.surface_get_array_index_len(ms.size() - 1) / 3; fc.append(nf)
	var L = []
	for l in d.levels: l.c = buf(l.c); L.append(l)
	var a = {"mesh": am, "mats": ms, "fc": fc, "lo": Vector3(d.lo[0], d.lo[1], d.lo[2]), "sp": Vector3(d.sp[0], d.sp[1], d.sp[2]), "levels": L, "shw": d.shw, "hull": buf(d.hull).to_vector3_array()}
	if go.size(): a.go = go
	if d.get("pg") != null:   # rods to hang clothes on
		var pq = []
		for j in range(0, d.pg.size(), 3): pq.append(Vector3(d.pg[j], d.pg[j + 1], d.pg[j + 2]))
		PEGS[d.id] = [pq, -9.0]; if not d.id in RAILS: RAILS.append(d.id)
	if d.get("pull") != null: a.pull = d.pull
	if d.get("op"): a.op = true
	if d.get("so") != null: a.so = buf(d.so).to_int32_array()
	if d.shw != null: a.sh = _img(d.sh, d.shr, d.shr, Image.FORMAT_R8, false)
	assets[d.id] = a
	if strt and strt.yd: strt.yd.got(d.id)
	if hood and hood.yd: hood.yd.got(d.id)
	var w = need.get(d.id, []); need.erase(d.id)
	for u in w:
		if not items.has(u): continue
		_dress(items[u])
		var i7 = items[u]
		if i7.k == "h" and i7.wl >= 0 and i7.p == 0 and i7.tip == Basis.IDENTITY: i7.tip = _hang(i7)[0]; _place(i7)   # let go on a wall before it had arrived
	if need.is_empty() and vm == "walk" and began != null and goal == null and gt.distance_to(began) < 0.02: gt = _clear(gt); began = gt   # the walk began before the furniture stood here
	if need.is_empty():   # everything is here: let the unsettled things down, lowest first, so each finds its shelf
		var q = items.values().filter(func(i): return i.has("settle")); q.sort_custom(func(a, b): return a.n.position.y < b.n.position.y)
		for i in q: _settle(i)
	_sel_box(); sm_dirty = 2
func _v(a) -> Vector3: return Vector3(a[0], a[1], a[2])
func _room(d):
	HN = str(d.get("h", ""))
	var b = buf(d.b); var hl = b.decode_u32(0); R = JSON.parse_string(b.slice(4, 4 + hl).get_string_from_utf8()); var o = 4 + hl; var raw = []
	wat.wells.call_deferred(self, str(R.get("name", "")), null, true)
	for q in R.rooms: RM.append({"id": q.id, "lo": _v(q.lo), "hi": _v(q.hi), "yaw": q.yaw, "dr": [], "wn": [], "wells": [], "out": q.get("out"), "rd": null}); st.append(1); HB = AABB(_v(q.lo), _v(q.hi) - _v(q.lo)) if RM.size() == 1 else HB.merge(AABB(_v(q.lo), _v(q.hi) - _v(q.lo)))
	for i in R.rooms.size(): if R.rooms[i].has("vault"): RM[i].vt = R.rooms[i].vault.map(func(q): return _v(q))   # a ceiling of many planes
	for i in R.rooms.size(): if R.rooms[i].has("sides"): RM[i].rd = load("res://ring.gd").new(); RM[i].rd.setup(R.rooms[i])
	for q in R.doors: RM[int(q.a)].dr.append([int(q.wa), q.p, q.q, q.h + RM[int(q.a)].lo.y, int(q.b), int(q.get("way", 0))]); RM[int(q.b)].dr.append([int(q.wb), q.p, q.q, q.h + RM[int(q.a)].lo.y, int(q.a), int(q.get("way", 0))])
	for q in R.get("over", []): RM[int(q.a)].dr.append([int(q.wa), q.p, q.q, q.hi, int(q.b), 0, q.at, q.lo]); RM[int(q.b)].dr.append([int(q.wb), q.p, q.q, q.hi, int(q.a), 0, q.at, q.lo])   # high in the wall, where a loft looks down
	for q in R.get("win", []): winr[int(q[0])] = true
	for i in RM.size(): if RM[i].out != null: winr[i] = true
	court_ = RM.any(func(r): return r.id == "court")
	tall = HB.position.y < -0.6 or RM.any(func(q): return q.lo.y > 0.6)
	stairs = R.get("stairs", [])   # a below, b above; ax 0 along x, 1 along z; s the way up
	for q in stairs:
		q.a = int(q.a); q.b = int(q.b); q.y0 = RM[q.a].lo.y; q.y1 = RM[q.b].lo.y; q.n = int(q.n)
		if q.has("ys"): q.y0 = q.ys[0]; q.y1 = q.ys[1]   # half a flight, inside a stairwell that is a room of its own
		if not q.has("well"): continue
		var w = q.well; var cw = Vector3(q.cx, q.cz, q.r1 + 0.03) if q.has("cx") else null; var wx = int(q.get("ax", 1)) == 0 and cw == null; RM[q.a].wells.append([w[0], w[1], w[2], w[3], RM[q.a].hi.y, q.b, cw, wx, q.get("s", -1)]); RM[q.b].wells.append([w[0], w[1], w[2], w[3], RM[q.b].lo.y, q.a, cw, wx, q.get("s", -1)])   # cw: a round opening
	for q in R.get("win", []):   # windows that look out on a deck or patio, seen from both sides
		var a = int(q[0]); var w = int(q[1]); var ax = [2, 0, 2, 0][w]; var at = RM[a].lo[ax] if w < 2 else RM[a].hi[ax]
		for i in RM.size():
			if RM[i].out == null or absf(RM[i].lo.y - RM[a].lo.y) > 0.6 or (at - RM[i].lo[ax] if w < 2 else RM[i].hi[ax] - at) < 0.3: continue
			var fy = RM[a].lo.y; RM[a].wn.append([w, q[2], q[3], q[5] + fy, i, 0, at, q[4] + fy]); RM[i].wn.append([w, q[2], q[3], q[5] + fy, a, 0, at, q[4] + fy])
	sash = load("res://sash.gd").new(); sash.setup(R.get("leaf", []))
	var more = []
	for p in R.parts:
		var v = int(p.v) * 12; var P = b.slice(o, o + v).to_vector3_array(); var N = b.slice(o + v, o + 2 * v).to_vector3_array(); var I = b.slice(o + 2 * v, o + 2 * v + int(p.i) * 4).to_int32_array(); o += 2 * v + int(p.i) * 4
		var am = ArrayMesh.new(); var C = PackedColorArray(); C.resize(P.size()); C.fill(Color.WHITE); if p.get("mat", "") == "stain": for j in N.size(): C[j] = Color(N[j].x, N[j].y, N[j].z); N[j] = Vector3.UP
		var U = PackedVector2Array(); U.resize(P.size())
		if p.m == "trim" and mats.get({"brickt": "brick"}.get(p.get("mat", ""), p.get("mat", "")).get_slice("#", 0), {}).has("t"): for j in P.size(): var q = P[j]; var nn = N[j].abs(); U[j] = Vector2(q.x, q.z) if nn.y > 0.7 else Vector2(q.z, q.y) if nn.x > 0.7 else Vector2(q.x, q.y)
		if p.get("mat", "") == "pine":   # round timbers: the grain runs along each log
			for j in range(0, I.size(), 3):
				var q = [P[I[j]], P[I[j + 1]], P[I[j + 2]]]; var dr = Vector3.ZERO
				for e in 3:
					var w = q[(e + 1) % 3] - q[e]
					if w.length_squared() > dr.length_squared(): dr = w
				dr = dr.normalized(); if dr.x + dr.y * 1.1 + dr.z * 1.2 < 0.0: dr = -dr
				var e1 = dr.cross(Vector3.UP if absf(dr.y) < 0.8 else Vector3.RIGHT).normalized(); var e2 = dr.cross(e1)
				for e in 3: U[I[j + e]] = Vector2(q[e].dot(e1) + q[e].dot(e2) * 0.8, q[e].dot(dr))
		if p.has("crv"): for j in P.size(): U[j] = Vector2(N[j].y, p.o[1] - P[j].y); N[j].y = 0.0
		var rd = RM[int(p.r)].rd if int(p.r) < RM.size() else null
		if p.m == "trim" and int(p.w) < 4 and rd != null and rd.hole == null:   # woodwork on a round wall, by stretches; window leaves stay together
			var g = {}; var v0 = int(p.lf[0][1]) if p.has("lf") else P.size(); var JL = PackedInt32Array()
			for j in range(0, I.size(), 3):
				if I[j] >= v0: JL.append_array(I.slice(j, j + 3)); continue
				var m = (P[I[j]] + P[I[j + 1]] + P[I[j + 2]]) / 3.0; g.get_or_add(rd.sec(Vector2(m.x, m.z)), PackedInt32Array()).append_array(I.slice(j, j + 3))
			for k in g:
				var o_ = {}; var J = PackedInt32Array(); var P_ = PackedVector3Array(); var N_ = PackedVector3Array(); var U_ = PackedVector2Array(); var C_ = PackedColorArray(); var q = p.duplicate(); q.sec = k; q.erase("sl"); q.erase("lf")
				for i in g[k]:
					if not o_.has(i): o_[i] = P_.size(); P_.append(P[i]); N_.append(N[i]); U_.append(U[i]); C_.append(C[i])
					J.append(o_[i])
				var a2 = ArrayMesh.new(); a2.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, _arr(P_, N_, J, U_, C_)); more.append([q, a2])
			if p.has("lf"): I = JL
			else: raw.append(more.pop_back() if not more.is_empty() else [p, am]); continue
		var ar = _arr(P, N, I, U, C); am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, ar); raw.append([p, am])
		if p.has("lf"): sash.add(am, ar, p.lf)
		if p.m == "trim" and int(p.w) < 4 and am.get_aabb().size.y > 0.8 and minf(am.get_aabb().size.x, am.get_aabb().size.z) > 0.8:   # a slanting ceiling: where its underside lies
			var ba = 0.15
			for t in range(0, I.size(), 3):
				var x = (P[I[t + 1]] - P[I[t]]).cross(P[I[t + 2]] - P[I[t]]).length() * 0.5; var nn = N[I[t]]
				if x > ba and nn.y < -0.25 and nn.y > -0.95: ba = x; p.sl = Plane(nn.normalized(), P[I[t]])
	var lms = []; raw.append_array(more)
	for p in R.parts:
		if p.m != "plane": lms.append(null); continue
		var n = int(p.lm[0] * p.lm[1]) * 6; lms.append(_half(b.slice(o, o + n), p.lm[0], p.lm[1])); o += n
	var rn = RM.size(); var g = R.grid; var gl = int(g[0] * g[1]) * 6 * rn; var ims: Array[Image] = []
	for i in int(g[2]) * 6: ims.append(_half(b.slice(o, o + gl), g[0] * rn, g[1], true)); o += gl
	var t3 = ImageTexture3D.new(); t3.create(Image.FORMAT_RGBAH, int(g[0]) * rn, int(g[1]), ims.size(), false, ims)
	var at = _half(b.slice(o, o + int(R.atlas[0] * R.atlas[1]) * 6), R.atlas[0], R.atlas[1])
	var ms = 2048 if rn == 1 or (px > 1.5 and not desk) else 2816
	svp = SubViewport.new(); svp.size = Vector2i(ms, ms); svp.msaa_3d = Viewport.MSAA_DISABLED; svp.mesh_lod_threshold = 3.0; svp.render_target_update_mode = SubViewport.UPDATE_ONCE; add_child(svp)
	scam = Camera3D.new(); scam.projection = Camera3D.PROJECTION_ORTHOGONAL; scam.near = 0.1; scam.cull_mask = 2; var e2 = Environment.new(); e2.background_mode = Environment.BG_COLOR; e2.background_color = Color.WHITE; scam.environment = e2; svp.add_child(scam)
	white_env = e2
	get_viewport().disable_3d = not OS.has_feature("editor")
	var lo = PackedVector3Array(); var sz = PackedVector3Array(); var c0 = PackedVector3Array(); var la = PackedVector3Array()
	for a in [lo, sz, c0, la]: a.resize(56)
	for i in rn: lo[i] = RM[i].lo; sz[i] = RM[i].hi - RM[i].lo; c0[i] = _v(R.rooms[i].c0)
	var ns = 0   # rooms wholly under the ground and without windows never see the sun
	for i in rn:
		if RM[i].out == null and RM[i].hi.y < -0.1 and not R.get("win", []).any(func(q): return int(q[0]) == i): ns |= 1 << i
	com = {"nsm": bits(ns), "grid": t3, "atlas": at, "smap": svp.get_texture(), "rn": rn, "rlo": lo, "rsz": sz, "rc0": c0, "rla": la, "gdim": Vector3(g[0], g[1], g[2]), "acol": int(R.atlas[0]) / 512}
	for k in raw.size():
		var p = raw[k][0]; var mi = MeshInstance3D.new(); mi.mesh = raw[k][1]; add_child(mi); var e = {"r": int(p.r), "w": int(p.w), "m": p.m, "n": mi, "top": p.get("top", HB.end.y), "x": int(p.w) >= 20, "mat": p.get("mat", ""), "sl": p.get("sl"), "sec": p.get("sec", -1)}; SH.append(e); if p.get("mat", "") in ["sailw", "saild", "sailr"]: turns.append(mi)
		if p.has("sl"): slants.append(e)
		if p.get("mat", "") == "stain": var gm = ShaderMaterial.new(); gm.shader = load("res://stain.gdshader"); gm.render_priority = 4; mi.material_override = gm; allm.append(gm); continue
		if not p.m in ["cap", "pane"]: _depth(mi, null)
		if p.m == "plane":
			var m = ShaderMaterial.new(); m.shader = load("res://shell.gdshader"); _sp(m, {"rfix": int(p.r), "lm": lms[k], "o": _v(p.o), "ua": _v(p.ua), "va": _v(p.va), "sz": Vector2(p.sz[0], p.sz[1]), "crv": p.has("crv"), "vlt": p.has("vlt"), "crn": _v(p.crv) if p.get("crv") is Array else Vector3(0, 1, 1)}); mi.material_override = m
		elif p.m == "cap": var m = ShaderMaterial.new(); m.shader = load("res://cap.gdshader"); allm.append(m); mi.material_override = m
		elif p.m == "pane":
			var m = ShaderMaterial.new(); m.shader = load("res://pane.gdshader"); m.set_shader_parameter("u0", R.u0); m.set_shader_parameter("t", tex.sky.d); allm.append(m); mi.material_override = m
		else: var tmn = {"sailw": "white#e6e1d4", "saild": "white#3d5043", "sailr": "white#a83a2c", "pcop": "white#6d9c8a", "sgra": "white#7c7167", "pblu": "white#7c9cb3", "ppin": "white#d29f90", "ext": "white", "brickt": "brick", "skin": "white", "trenc": "white", "pflo": "white#d0302c", "pgre": "white#4d6b4b", "poch": "white#c99f55", "pred": "white#94452f", "stonec": "white#b5aa97", "slate": "white#5a606c", "terra": "white#b0593a", "copper": "white#9a6a4a", "turf": "mgrass"}.get(p.get("mat", "white"), p.get("mat", "white")); var tmt = _mat(tmn.get_slice("#", 0), "#" + tmn.get_slice("#", 1) if "#" in tmn else null).duplicate(); tmt.set_shader_parameter("bk", 0.3); tmt.set_shader_parameter("box", SKIN.has(p.get("mat", ""))); tmt.set_shader_parameter("rfix", int(p.r)); allm.append(tmt); mi.material_override = tmt
	sky = MeshInstance3D.new(); var sp = SphereMesh.new(); sp.radius = 60; sp.height = 120; sky.mesh = sp; var km = ShaderMaterial.new(); km.shader = load("res://sky.gdshader"); km.set_shader_parameter("u0", R.u0); km.set_shader_parameter("gk", int(R.get("ground", 0))); var gr = R.get("lot", [0.5, 3.0, 9.6, 8.0]); km.set_shader_parameter("lot", Vector4(gr[0], gr[1], gr[2], gr[3])); km.set_shader_parameter("gy", R.get("gy", -0.45)); var pt = R.get("path", [0, -1, 9]); km.set_shader_parameter("path", Vector3(pt[0], pt[1], pt[2])); var dv = R.get("drive", [0, -1, 9]); km.set_shader_parameter("drive", Vector3(dv[0], dv[1], dv[2])); var ft = R.get("foot", [0, 0, 6, 6]); km.set_shader_parameter("foot", Vector4(ft[0], ft[1], ft[2], ft[3]))
	if tex.has("sky"): km.set_shader_parameter("t", tex.sky.d)
	sky.material_override = km; add_child(sky); _light()
	if WX: _push(WX.covers({}))
	if R.has("lift"): lift = load("res://lift.gd").new(); add_child(lift); lift.setup(self, R.lift)
	_frame(0); yaw = gy; pitch = gp; dist = gd; tgt = gt; _cam(); emit("roomready", {"rooms": R.rooms, "doors": R.doors, "stairs": stairs, "win": R.get("win", []), "cross": R.get("cross", [])})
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
func _key(r, w) -> String:
	if w >= 20: return "ext.%d" % (w - 20)
	if R.get("ext", false) and RM[r].out != null and w < 4: return "ext.0"
	return "%s.%d" % [RM[r].id, w]
const SKIN = {"skin": "ext.0", "trenc": "ext.1"}   # curved walls and mosaics that take a finish the way the flat outside walls do
func _shell_look():   # put the chosen finish on every wall, floor and ceiling
	for e in SH:
		if e.mat == "ext": var tc = Color(surf.get("ext.4", ["paint", "#f4f3f0"])[1]).srgb_to_linear(); e.n.material_override.set_shader_parameter("col", Vector3(tc.r, tc.g, tc.b) * 0.95); continue
		if e.m == "trim" and e.mat != "" and not SKIN.has(e.mat) and (e.x or RM[e.r].out != null) and (e.has("mo") or surf.has("ext." + e.mat)):   # posts, logs, stone and the like that got a color of their own
			var g = surf.get("ext." + e.mat)
			if g == null: e.n.material_override = e.mo; e.erase("mo"); continue
			if not e.has("mo"): e.mo = e.n.material_override; e.n.material_override = e.mo.duplicate(); e.n.material_override.set_shader_parameter("box", true); allm.append(e.n.material_override)
		elif e.m != "plane" and not SKIN.has(e.mat): continue
		var f = surf.get("ext." + e.mat if e.has("mo") else SKIN.get(e.mat, _key(e.r, 0 if e.w == 8 else e.w)), ["paint", "#f4f3f0"])
		if not mats.has(f[0]) or not tex.has(mats[f[0]].t): f = ["paint", f[1]]
		var d = mats[f[0]]; var m = e.n.material_override; var c = Color(f[1]).srgb_to_linear() if f[1] != null else Color.WHITE; var fl = e.w == 5
		m.set_shader_parameter("td", tex[d.t].d); m.set_shader_parameter("tn", tex[d.t].n); m.set_shader_parameter("rep", d.rep); m.set_shader_parameter("col", Vector3(c.r * d.c[0], c.g * d.c[1], c.b * d.c[2])); m.set_shader_parameter("wood", fl)
		if e.m != "plane": m.set_shader_parameter("tex", true); m.set_shader_parameter("rough", d.r); continue
		m.set_shader_parameter("rk", d.r); m.set_shader_parameter("nk", 0.35 if d.t == "wall" else 0.8); m.set_shader_parameter("kspec", d.get("ks", 0.35)); m.set_shader_parameter("fuzz", d.fab * 0.6)
	if hood and hood.up:
		var o = {}
		for k in surf: if str(k).begins_with("ext.") or RM.any(func(q): return q.out != null and str(k).begins_with(q.id + ".")) or str(k).begins_with("garage."): o[k] = surf[k]
		hood.relook(o)
	wake = 30
# ---------- things in the room
func _new(id, tint, u = 0):
	if u == 0: u = uid
	uid = maxi(uid, u + 1); var df = defs[id]; 
	if tint == null and df.has("t"): tint = df.t[0]
	var n = Node3D.new(); add_child(n); var it = {"u": u, "id": id, "k": df.k, "t": tint, "n": n, "yaw": 0.0, "tip": Basis.IDENTITY, "p": 0, "wl": -1, "on": LAMPS.has(id), "r": cur, "f": {}}; items[u] = it
	if assets.has(id): _dress(it)
	else: 
		if not need.has(id):
			need[id] = []
			if js_g: js_g.need(id)
		need[id].append(u)
	return it
var clock = -1.0
var plates = null   # light switches and outlets
var fires = {}; var burn = false   # what burns: kind (1 candles, 2 a fire, 3 coals or a pane), its flames, how high the embers reach; and whether any is lit in sight
var outf = []   # flames burning outdoors
func _flick() -> bool:
	if outf.is_empty(): return false
	outf = outf.filter(func(o): return is_instance_valid(o)); var c = get_viewport().get_camera_3d()
	return c != null and outf.any(func(o): return o.is_visible_in_tree() and o.global_position.distance_squared_to(c.global_position) < 900.0)
func _burn(n, id, on, mi, own):   # the flames of a lit fire, or a cold hearth. own: the materials belong to this piece alone (outdoors)
	var q = fires.get(id); if q == null: return null
	var L = assets[id].mats
	for i in L.size():
		if not L[i] in ["glow", "neon"]: continue
		var key = "burn|%s|%s|%s|%s" % [id, L[i], on, own]
		if not mcache.has(key):
			var m = mi.get_surface_override_material(i)
			if not own and (int(q[0]) == 3) != on: m = m.duplicate(); allm.append(m); 
			if on and int(q[0]) == 3:
				m = ShaderMaterial.new(); m.shader = load("res://hearth.gdshader"); var bx = AABB(); var vs = assets[id].mesh.surface_get_arrays(i)[Mesh.ARRAY_VERTEX]
				if vs.size(): bx.position = vs[0]
				for v in vs: bx = bx.expand(v)
				m.set_shader_parameter("y0", bx.position.y); m.set_shader_parameter("y1", bx.end.y)
			elif on and int(q[0]) == 2: m.set_shader_parameter("emb", Vector2(float(q[2]), 0.45)); m.set_shader_parameter("col", Vector3(1.0, 0.20, 0.03)); m.set_shader_parameter("glow", GLOW.get(L[i], 1.0) * 0.55)
			else: m = ShaderMaterial.new(); m.shader = load("res://nil.gdshader")
			if not on and int(q[0]) == 3: m.set_shader_parameter("col", Vector3(0.05, 0.035, 0.03)); m.set_shader_parameter("glow", 0.0)
			if own: mi.set_surface_override_material(i, m); continue
			mcache[key] = m
		mi.set_surface_override_material(i, mcache[key])
	if not on or q[1].is_empty(): return null
	var k = "flame%d" % int(q[0])
	if not mcache.has(k): mcache[k] = ShaderMaterial.new(); mcache[k].shader = load("res://flame.gdshader"); mcache[k].set_shader_parameter("big", 1.0 if int(q[0]) == 2 else 0.0); mcache[k].render_priority = 3
	if not mcache.has("mm" + id):
		var g = QuadMesh.new(); g.size = Vector2.ONE; g.center_offset = Vector3(0, 0.5, 0); var mm = MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.mesh = g; mm.instance_count = q[1].size(); var fk = 1.3 if int(q[0]) == 2 else 1.1
		for i in q[1].size(): var f = q[1][i]; mm.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3(f[3] * (1.0 if f[3] > f[4] * 2.4 else fk), f[4] * (fk if fk > 1.0 else 1.15), 0.01)), Vector3(f[0], f[1], f[2])))
		mcache["mm" + id] = mm
	var o = MultiMeshInstance3D.new(); o.multimesh = mcache["mm" + id]; o.material_override = mcache[k]; o.extra_cull_margin = 0.5; n.add_child(o)
	if own: outf.append(o)
	return o
func _lit(it, nm, t):   # a lamp with a color of its own: its shade and bulb glow in it
	if not it.on or not GLOW.has(nm) or not it.f.has("@lc"): return t
	var s = str(t) if t != null else "#ffffff"; var a = Color(s.trim_prefix("=")); var b = Color(it.f["@lc"][1]); return ("=" if s.begins_with("=") else "") + "#" + (a * b).to_html(false)
func _lcv(it):
	return [Vector3(1.0, 0.80, 0.55), Vector3(0.92, 0.97, 1.0)][inner[it.id][4]] if inner.has(it.id) and not LAMPS.has(it.id) else _lcv_(it)
func _lcv_(it):   # the color of its light, a deep one made a little stronger so that the room does not go dark
	if not it.f.has("@lc"): return null
	var c = Color(it.f["@lc"][1]).srgb_to_linear(); var v = Vector3(c.r, c.g, c.b); return v * clampf(0.8 / maxf(v.x * 0.3 + v.y * 0.6 + v.z * 0.1, 0.05), 1.0, 2.4)
func _glim(d):
	var it = items.get(sel); if it == null: return
	for u in items:
		var o = items[u]
		if not LAMPS.has(o.id) or fires.has(o.id) or (u != sel and not (d.get("room", false) and o.r == it.r)): continue
		if d.get("c") == null: o.f.erase("@lc")
		else:
			o.f["@lc"] = ["", d.c]
			if u == sel: o.on = true
		if assets.has(o.id): _dress(o)
	lamp_key = []; sm_dirty = 3; _changed(); _emit_sel()
func _cloths(it):   # the parts of a piece made of cloth, the main one first
	if not assets.has(it.id): return []
	var ms = assets[it.id].mats; var o = []; var mm = _main(ms, it.id)
	for m in ms: if not m.begins_with("@") and mats.has(m) and mats[m].get("fab", 0) and m != "leather" and not mats[m].has("pic"): o.append(m)
	if mm in o: return [mm, "velvet"] if it.id in ["bed", "bedt", "canop"] and mm == "linen" and "velvet" in o else [mm]
	return [] if o.is_empty() else [o[0]]
func _cloth(d):
	var it = items.get(int(d.u) if d.has("u") else sel); if it == null: return
	for m in _cloths(it):
		var t = it.f[m][1] if it.f.has(m) else it.t if m == _main(assets[it.id].mats, it.id) else null
		if d.get("m") == null: it.f.erase(m)
		else: it.f[m] = [d.m, d.t if d.has("t") else t]
	_dress(it); _changed(); _emit_sel()
func _dress(it):
	for c in it.n.get_children(): c.queue_free()
	for k in ["ly", "fl", "sh", "sh2", "gl", "hd"]: it.erase(k)
	var a = assets[it.id]; var mi = MeshInstance3D.new(); mi.mesh = a.mesh; var lf = []; it.n.add_child(mi); var solid = false
	for i in a.mats.size():
		if a.mats[i] == "title": mi.set_surface_override_material(i, _titles(it)); lf.append(null); continue
		var nm = a.mats[i]; var main = nm == _main(a.mats, it.id) or (nm.begins_with("@") and not nm.ends_with("!") and _main(a.mats, it.id).begins_with("@")); mi.set_surface_override_material(i, _mat(it.f[nm][0] if it.f.has(nm) and not nm.begins_with("@") else nm, _lit(it, nm, it.f[nm][1] if it.f.has(nm) else it.t if main or (it.id in ["bed", "bedt", "canop"] and nm in ["linen", "velvet"]) else null), (it.on or inner.has(it.id)))); lf.append(nm.trim_prefix("@").trim_suffix("!") if nm.ends_with("!") else null)
		if not (mats.has(nm) and mats[nm].has("glass")): solid = true
	it.mi = mi; if CURT.has(it.id): it.cu = 1.0 if it.f.has("@cu") else 0.0; _cloth_up(it)
	if a.sp.length() < 0.16 and defs[it.id].k == "c": mi.visibility_range_end = 20.0   # sprinkler heads in a big hall: nothing to see from farther away
	it.erase("up")
	if defs[it.id].has("up"):   # flues, ducts and pipes: a piece of each that _ups() stretches up to the ceiling
		it.up = []; var top = 0.0
		for v in a.hull: top = maxf(top, v.y)
		for q in defs[it.id].up:
			var c = MeshInstance3D.new(); var me
			if q[3] > 0.0: me = BoxMesh.new(); me.size = Vector3(q[2] * 2.0, 1, q[3] * 2.0)
			else: me = CylinderMesh.new(); me.top_radius = q[2]; me.bottom_radius = q[2]; me.height = 1.0; me.radial_segments = 24 if q[2] > 0.03 else 10; me.rings = 1; me.cap_top = false; me.cap_bottom = false
			c.mesh = me; c.position = Vector3(q[0], 0, q[1]); c.visible = false; var um = _main(a.mats, it.id); c.material_override = _mat(q[5], q[6] if q[6] else null) if q.size() < 8 or (it.t == null and not it.f.has(um)) else _mat(it.f[um][0] if it.f.has(um) else q[5], it.f[um][1] if it.f.has(um) else it.t); it.n.add_child(c); it.up.append([c, top - q[4] - 0.004])
	if _gar(it):   # its own copies, so that it can roll up by itself
		for i in a.mats.size(): mi.set_surface_override_material(i, mi.get_surface_override_material(i).duplicate())
	_faces(it, mi)
	if a.has("go"): it.hd = clk.hang(a, mi, func(nm): return _mat(nm, it.t if nm == _main(a.mats, it.id) else null, it.on))
	if solid:
		it.z = _depth(mi, lf)
		if LAMPS.has(it.id): it.z.layers = 2
	if MIRRORS.has(it.id) and a.mats.has("mirror"): _glass(it, a)
	if fires.has(it.id): it.fl = _burn(it.n, it.id, it.on, mi, false); if it.fl == null: it.erase("fl")
	if wat.W.has(it.id): var wq = wat.pour(it.n, it.id, it.on, mi, null, it.get("lv")); it.lv = wq.lv; wq.it = it
	if a.shw != null:
		var q = MeshInstance3D.new(); var pm = PlaneMesh.new(); pm.size = Vector2(a.shw[2], a.shw[3]); q.mesh = pm; var kk = 0.92 if solid else 0.4
		if not a.has("shm"): a.shm = ShaderMaterial.new(); a.shm.shader = load("res://contact.gdshader"); a.shm.set_shader_parameter("t", a.sh); a.shm.set_shader_parameter("k", kk); a.shm.render_priority = 1
		var m = a.shm; q.material_override = m; it.n.add_child(q); it.sh = q
		var q2 = MeshInstance3D.new(); var pm2 = PlaneMesh.new(); pm2.size = Vector2.ONE; q2.mesh = pm2; var bk = "blob" + str(kk)
		if not mcache.has(bk): mcache[bk] = m.duplicate(); mcache[bk].set_shader_parameter("t", blob)
		q2.material_override = mcache[bk]; q2.top_level = true; it.n.add_child(q2); it.sh2 = q2
	if it.has("rl"): _rollmat(it)
	_place(it); sm_dirty = 2; if plan and plan.on: plan.item(it)
func _hooded(it) -> bool:   # a range with a hood over it cooks with gas or electricity: no smoke pipe up through the hood
	if it.wl >= 0 or it.k != "f" or defs[it.id].g != "Kitchen": return false
	for o in items.values(): if o.wl >= 0 and o.r == it.r and o.has("up") and o.n.position.y > it.n.position.y + 0.9 and Vector2(o.n.position.x - it.n.position.x, o.n.position.z - it.n.position.z).length() < 0.62: return true
	return false
func _ups():
	for it in items.values():
		if not it.has("up") or it.r >= RM.size(): continue
		var r = RM[it.r]; var ok = r.out == null and it.tip.is_equal_approx(Basis.IDENTITY) and not _hooded(it)
		for q in it.up:
			var u_ = it.n.position + it.n.basis * Vector3(q[0].position.x, 0, q[0].position.z); var h = _top_y(it.r, u_.x, u_.z) - it.n.position.y - q[1] * it.n.scale.y; q[0].visible = ok and h > 0.012 and h < 12.0
			if q[0].visible: h /= it.n.scale.y; q[0].scale.y = h; q[0].position.y = q[1] + h * 0.5
func _main(ms, id):
	if defs[id].has("mm") and defs[id].mm in ms: return defs[id].mm
	for m in ["front", "linen", "velvet", "teddy", "knit", "cotton", "cord", "terry", "denim", "wool", "canvas", "enamel", "card", "ceramic", "white", "shade", "oak"]: if m in ms: return m
	for m in ms: if not m.ends_with("!") and not m in ["glow", "neon", "led", "clear", "water", "mirror", "leafm", "petal", "soil", "title"]: return m
	return ms[0]
func ext(it) -> AABB:   # box around the piece as it is turned, relative to its spot
	var a = assets.get(it.id)
	if a == null: var s = defs[it.id].s; return AABB(Vector3(-s[0] / 2, 0, -s[2] / 2), Vector3(s[0], s[1], s[2]))
	if it.get("eb") == it.n.basis and it.get("ea") == it.id: return it.ev
	if it.k != "d" and it.id.ends_with("_o"):   # an open door or drawer does not count: the piece itself stays where it stands
		var c = it.id.trim_suffix("_o")
		if assets.has(c): a = assets[c]
		elif it.k == "f" and _known(c): var s = defs[c].s; var bx = it.n.basis * AABB(Vector3(-s[0] / 2, 0, -s[2] / 2), Vector3(s[0], s[1], s[2])); it.erase("ea"); return bx
	var b = it.n.basis; var lo = Vector3.ONE * 1e6; var hi = -lo
	for v in a.hull: var q = b * v; lo = lo.min(q); hi = hi.max(q)
	it.eb = b; it.ea = it.id; it.ev = AABB(lo, hi - lo); return it.ev
func _place(it):
	it.n.basis = Basis(Vector3.UP, it.yaw) * it.tip
	if it.k == "d": it.n.basis = it.n.basis * Basis.from_scale(_dscale(it))
	if it.has("sh"): it.sh.position = Vector3(assets[it.id].shw[0] + assets[it.id].shw[2] / 2.0, 0.004, assets[it.id].shw[1] + assets[it.id].shw[3] / 2.0); it.sh.visible = it.tip.is_equal_approx(Basis.IDENTITY) and it.wl < 0; it.sh2.visible = not it.sh.visible and it.wl < 0
	sm_dirty = 2
func kids(u) -> Array:
	var o = []
	for k in items:
		if items[k].p == u: o.append(k); o.append_array(kids(k))
	return o
func movers(u) -> Array:   # what comes along when this is picked up: everything on it that was not unticked or just heaped there
	var o = []
	for k in items:
		if items[k].p == u and not items[k].get("lo", false): o.append(k); o.append_array(movers(k))
	return o
const HOLD = ["Seating", "Tables", "Storage", "Beds", "Kitchen", "Bathroom", "Organizers", "Rugs"]
func _holds(u) -> bool: return u == 0 or not items.has(u) or defs[items[u].id].g in HOLD or (defs[items[u].id].g == "Music" and defs[items[u].id].s[0] > 0.9)
func _fall(k, skip = []):   # nothing holds this up any more: down it goes, with whatever stands on it
	var q = items[k]
	if q.k in "wcd" and not q.has("pre"): q.p = 0; q.erase("lo"); return
	var g = {"y": q.yaw, "ks": []}; var inv = q.n.global_transform.affine_inverse()
	for j in kids(k): g.ks.append([j, inv * items[j].n.global_transform, items[j].yaw])
	if q.wl >= 0 or q.has("pre"): q.tip = q.pre[0] if q.has("pre") else Basis.IDENTITY; q.erase("pre"); q.wl = -1; _place(q)
	_settle(q, skip); _carry(q, g)
	if _holds(q.p): q.erase("lo")
	else: q.lo = true
	if _rt(q) == 1 and _misfit(q): _go_back.call_deferred(k)
func _shed(u):   # leave behind what is not coming along
	var mv = [u] + movers(u); var L = []
	for k in items: if items[k].p in mv and items[k].get("lo", false): L.append(k)
	L.sort_custom(func(a, b): return items[a].n.position.y < items[b].n.position.y)
	for k in L: _fall(k, mv)
func _early(u):   # picked up before everything has arrived: it and what stands on it find their places first
	if need.is_empty() or not items[u].has("settle"): return
	var b = AABB(items[u].n.position + ext(items[u]).position, ext(items[u]).size); var q = items.values().filter(func(i): return i.has("settle") and assets.has(i.id) and (i.u == u or b.grow(0.03).has_point(i.n.position + Vector3(0, ext(i).position.y, 0)))); q.sort_custom(func(m, n): return m.n.position.y < n.n.position.y)
	for i in q: _settle(i)
func _resettle(u):   # after a turn: heaped things find their feet again
	for k in kids(u): if items.has(k) and items[k].get("lo", false) and items[k].wl < 0: _fall(k)
func _tie(d):   # tick or untick what comes along; no "u" means all of it
	if not items.has(sel): return
	for k in kids(sel) if not d.has("u") else [int(d.u)]:
		if not items.has(k): continue
		if d.on:
			while k != sel and items.has(k): items[k].erase("lo"); k = items[k].p
		elif d.has("u") or items[k].p == sel: items[k].lo = true
	_emit_sel(); _changed()
func _split():   # take a set apart into its pieces, each left where it was
	var it = items.get(sel)
	if it == null or not defs[it.id].has("sp") or not assets.has(it.id): return
	var u0 = it.u; var us = []; _select(0)
	for q in defs[it.id].sp:
		var c = _new(q[0], it.t); c.r = it.r; c.yaw = it.yaw; c.tip = it.tip; c.wl = it.wl; c.p = it.p; c.f = it.f.duplicate(true); c.n.visible = false
		if assets[it.id].mats.has("title"): _first(it); c.f.title = it.f.title.duplicate()
		_place(c); c.n.position = it.n.transform * Vector3(q[1], q[2], q[3]); us.append(c.u)
	for n in 300:
		if us.all(func(u): return not items.has(u) or assets.has(items[u].id)): break
		await get_tree().create_timer(0.1).timeout
	if not items.has(u0): return
	us = us.filter(func(u): return items.has(u))
	for u in us: _dress(items[u]); items[u].n.visible = true
	var ks = []
	for k in items: if items[k].p == u0: ks.append(k)
	it.n.queue_free(); it.n.visible = false; items.erase(u0)
	if it.wl < 0 and it.k != "w":
		us.sort_custom(func(a, b): return items[a].n.position.y < items[b].n.position.y)
		for i in us.size():
			var c = items[us[i]]; var y = c.n.position.y
			if not assets.has(c.id): continue   # still on its way: it stays where it stood
			_settle(c, us.slice(i + 1))
			if absf(c.n.position.y - y) < 0.012: c.n.position.y = y
	for k in ks: _fall(k)
	sm_dirty = 2; wake = 30; emit("drop", {"n": 1}); emit("splitted", {"n": us.size()}); _changed()
func ray(sp):
	var vs = get_viewport().get_visible_rect().size; var q = cam.get_camera_projection().inverse() * Vector4(sp.x / vs.x * 2.0 - 1.0, 1.0 - sp.y / vs.y * 2.0, 0.0, 1.0)
	return [cam.global_position, (cam.global_basis * (Vector3(q.x, q.y, q.z) / q.w)).normalized()]
func _hit(o, d, skip = [], far = 60.0, eye = true):   # nearest thing along a ray
	var best = far; var res = null
	for u in items:
		if u in skip: continue
		var it = items[u]
		if it.has("wait") or (eye and not (it.n.visible and it.get("see", true) and (it.get("ly", 1) != 16 or u == sel))) or not assets.has(it.id) or (it.has("settle") and not eye): continue
		var a = assets[it.id]; var inv = it.n.global_transform.affine_inverse(); var lo = inv * o; var ld = inv.basis * d
		if not AABB(a.lo, a.sp).grow(0.01).has_point(lo) and AABB(a.lo, a.sp).grow(0.01).intersects_ray(lo, ld) == null: continue
		var h = tri(a).intersect_ray(lo, ld)
		if not h.is_empty():
			var p = it.n.global_transform * h.position; var t = (p - o).dot(d)
			if t > 0.0 and t < best:
				best = t; var n = (it.n.global_basis * h.normal).normalized(); res = {"u": u, "p": p, "n": n if n.dot(d) < 0.0 else -n, "t": t, "lp": h.position, "f": int(h.get("face_index", 0))}
	return res
func _tread(q, p) -> Variant:   # how high the stairs are here, or nothing
	if p.x < q.x0 or p.x > q.x1 or p.z < q.z0 or p.z > q.z1: return null
	if q.has("cx"):   # a winding one: how far round
		var r = Vector2(p.x - q.cx, p.z - q.cz); if r.length() < q.r0 or r.length() > q.r1: return null
		var a = fposmod(q.s * (r.angle() - q.a0), TAU) / q.sw; return a if a <= 1.0 else null
	var t = (p.x - q.x0) / (q.x1 - q.x0) if int(q.ax) == 0 else (p.z - q.z0) / (q.z1 - q.z0); return t if q.s > 0 else 1.0 - t
func _in_well(w, p, m = 0.0) -> bool:   # over the opening in a floor
	return Vector2(p.x - w[6].x, p.z - w[6].y).length() < w[6].z + m if w[6] != null else p.x > w[0] - m and p.x < w[1] + m and p.z > w[2] - m and p.z < w[3] + m
func _beneath(q, p, t) -> bool:   # under the high end of a straight flight, on the way to the flight that goes on down below it
	if q.has("cx") or int(q.ax) != 0 or t * (q.y1 - q.y0) < 2.05 or p.z < q.z0 + 0.2 or p.z > q.z1 - 0.2: return false
	for w in stairs:
		if int(w.b) != int(q.a) or w.has("cx") or int(w.ax) != 0 or absf(w.z0 - q.z0) > 0.1 or w.s != q.s: continue
		if (p.x >= q.x0 and p.x <= w.x0 + 0.05) if w.s < 0 else (p.x <= q.x1 and p.x >= w.x1 - 0.05): return true
	return false
func _landing(i, p, m) -> bool:   # the last slice of a winding stair's circle, level with this floor
	for q in stairs:
		if q.b != i or not q.has("cx"): continue
		var r = Vector2(p.x - q.cx, p.z - q.cz); var a = fposmod(q.s * (r.angle() - q.a0), TAU)
		if r.length() > q.r0 + 0.06 and r.length() < q.r1 + 0.4 and a > q.sw - 0.12 and a < TAU - (m / maxf(r.length(), 0.3) if r.length() > q.r1 else 0.0) and (r.length() < q.r1 - 0.02 or a > q.sw + m / maxf(r.length(), 0.3)): return true
	return false
func _step_y(q, k) -> float: return q.y0 + (q.y1 - q.y0) * (k + 1.0) / (q.n + 1.0)
func _ground(p: Vector3) -> float:   # the floor or stair under a spot
	var y = -1e6
	for q in RM: if q.lo.y <= p.y + 0.06 and q.lo.y > y and p.x > q.lo.x - 0.2 and p.x < q.hi.x + 0.2 and p.z > q.lo.z - 0.2 and p.z < q.hi.z + 0.2: y = q.lo.y
	for q in stairs:
		var t = _tread(q, p)
		if t != null: var ty = _step_y(q, mini(int(t * q.n), q.n - 1)); if ty <= p.y + 0.06 and ty > y: y = ty
	return y if y > -1e5 else RM[cur].lo.y
func _base(i, p) -> float:   # the same, within one room
	var y = RM[i].lo.y
	for q in stairs:
		if q.a != i: continue
		var t = _tread(q, p); if t != null: y = maxf(y, _step_y(q, mini(int(t * q.n), q.n - 1)))
	return y
func _down(p: Vector3, skip):
	var g = _ground(p); var h = _hit(p, Vector3.DOWN, skip, p.y - g + 0.01, false); return h if h != null else {"u": 0, "p": Vector3(p.x, g, p.z), "n": Vector3.UP}
func _top_y(i, x, z) -> float:   # how high the ceiling is over a spot
	var y = RM[i].hi.y
	if RM[i].has("vt"): for v in RM[i].vt: y = minf(y, v.x * x + v.y * z + v.z)
	return y
func _lid(it, p: Vector3) -> float:   # the same for a whole piece on a wall: the lowest spot over it
	var y = RM[it.r].hi.y
	if RM[it.r].has("vt"): for c in _corners(it, p): y = minf(y, _top_y(it.r, c.x, c.y))
	return y
func _near(p: Vector3) -> int:   # the room a spot belongs to
	var b = 0; var d = 1e9
	for i in RM.size():
		var q = Vector3(maxf(maxf(RM[i].lo.x - p.x, p.x - RM[i].hi.x), 0.0), maxf(maxf(RM[i].lo.y - 0.1 - p.y, p.y - RM[i].hi.y - 0.1), 0.0) if tall else 0.0, maxf(maxf(RM[i].lo.z - p.z, p.z - RM[i].hi.z), 0.0)).length()
		if RM[i].rd != null:
			if RM[i].rd.hole != null: q = maxf(q, -RM[i].rd.off(Vector2(p.x, p.z)))
			elif q < 0.001 and RM[i].rd.gone(Vector2(p.x, p.z)) > 0.0: q = 0.0005   # the corner of the square beside a round room belongs to another room that has it, if there is one
		if q < d - 0.0001: d = q; b = i
	return b
func _hole(i, w, p) -> bool:   # doorways and skylights
	for q in RM[i].dr:
		if q[0] == w: var a = p.x if w in [0, 2] else p.z; if a > q[1] and a < q[2] and p.y < q[3] and (q.size() < 8 or p.y > q[7]): return true
	for q in R.get("bare", []): if int(q[0]) == i and int(q[1]) == w: var a = p.x if w in [0, 2] else p.z; if a > q[2] and a < q[3]: return true
	if w > 3: for q in RM[i].wells: if absf(p.y - q[4]) < 0.1 and _in_well(q, p): return true
	if w == 4: for q in R.sky: if int(q[0]) == i and p.x > q[1] and p.x < q[2] and p.z > q[3] and p.z < q[4]: return true
	return false
func _walls(o, d):   # where a ray meets the house: 0 back 1 left 2 front 3 right 4 ceiling 5 floor, and in which room
	var best = 99.0; var res = {"w": 5, "p": Vector3((RM[cur].lo.x + RM[cur].hi.x) * 0.5, RM[cur].lo.y, (RM[cur].lo.z + RM[cur].hi.z) * 0.5), "r": cur, "n": Vector3.UP, "miss": true}
	for i in RM.size():
		if (st[i] != 1 and i != pin) or (pin >= 0 and i != pin): continue
		var l = RM[i].lo; var h = RM[i].hi
		for w in [[0, Vector3(0, 0, 1), l.z], [1, Vector3(1, 0, 0), l.x], [2, Vector3(0, 0, -1), -h.z], [3, Vector3(-1, 0, 0), -h.x], [4, Vector3(0, -1, 0), -h.y], [5, Vector3(0, 1, 0), l.y]]:
			if RM[i].out != null and w[0] != 5 and not w[0] in RM[i].out.map(func(x): return int(x)): continue
			if RM[i].rd != null and w[0] < 4:
				var c = RM[i].rd.hit(o, d, w[0]); if c == null or c[0] >= best: continue
				var p = o + d * c[0]; var pc = Vector3(c[2], p.y, 0) if w[0] in [0, 2] else Vector3(0, p.y, c[2])
				if p.y > l.y - 0.01 and p.y < _top_y(i, p.x, p.z) + 0.01 and (pin >= 0 or not _hole(i, w[0], pc)): best = c[0]; res = {"w": w[0], "p": p, "t": best, "n": c[1], "r": i, "l": c[3]}
				continue
			if w[0] == 4 and RM[i].has("vt"):   # out through the first of its planes
				for v in RM[i].vt:
					var n = Vector3(v.x, -1, v.y); var f = d.dot(n); if f > -0.0001: continue
					var t = -(o.dot(n) + v.z) / f; if t <= 0.0 or t >= best: continue
					var p = o + d * t
					if p.x > l.x - 0.01 and p.x < h.x + 0.01 and p.z > l.z - 0.01 and p.z < h.z + 0.01 and p.y > l.y and absf(p.y - _top_y(i, p.x, p.z)) < 0.02 and (RM[i].rd == null or RM[i].rd.depth(Vector2(p.x, p.z)) > -0.01): best = t; res = {"w": 4, "p": p, "t": t, "n": n.normalized(), "r": i}
				continue
			var dn = d.dot(w[1]); if dn > -0.0001: continue
			var t = (w[2] - o.dot(w[1])) / dn
			if t > 0.0 and t < best:
				var p = o + d * t
				if RM[i].rd != null and RM[i].rd.depth(Vector2(p.x, p.z)) < -0.01: continue
				if p.x > l.x - 0.01 and p.x < h.x + 0.01 and p.z > l.z - 0.01 and p.z < h.z + 0.01 and p.y > l.y - 0.01 and p.y < (h.y if w[0] > 3 else _top_y(i, p.x, p.z)) + 0.01 and ((pin >= 0 and w[0] < 5) or not (R.doors.size() and _hole(i, w[0], p))): best = t; res = {"w": w[0], "p": p, "t": t, "n": w[1], "r": i}
	for q in stairs:
		if (st[q.a] != 1 and q.a != pin) or (pin >= 0 and q.a != pin) or d.y > -0.001: continue
		for k in q.n:
			var y = _step_y(q, k); var t = (y - o.y) / d.y; var p = o + d * t; var f = _tread(q, p) if t > 0.0 and t < best else null
			if f != null and int(f * q.n) == k: best = t; res = {"w": 5, "p": p, "t": t, "n": Vector3.UP, "r": q.a}
	if res.has("miss") and (RM[cur].out != null or pin >= 0):   # past the railing: the nearest spot on the deck
		var l = RM[cur].lo; var h = RM[cur].hi; var t = clampf((l.y - o.y) / d.y, 0.0, 14.0) if d.y < -0.02 else 14.0; var p = o + d * t; res.p = Vector3(clampf(p.x, l.x, h.x), l.y, clampf(p.z, l.z, h.z))
		if RM[cur].rd != null: var g = RM[cur].rd.push([Vector2(res.p.x, res.p.z)], 0.0); res.p += Vector3(g.x, 0, g.y)
	return res
func _side(i, w) -> bool:   # is there a wall there
	return RM[i].out == null or w in RM[i].out.map(func(x): return int(x))
const WY = [0.0, PI / 2, PI, -PI / 2]
func _corners(it, p: Vector3) -> Array:   # the outline of a piece on the floor plan: a curved back lies along a curved wall
	var a = assets.get(it.id); var b = Basis(Vector3.UP, it.yaw); var c = it.get("oc"); var k = [it.id, it.tip, a != null]
	if c == null or it.ok != k:
		if a == null: var s = defs[it.id].s; var x = s[0] / 2; var z = s[2] / 2; c = [Vector3(-x, 0, -z), Vector3(x, 0, -z), Vector3(x, 0, z), Vector3(-x, 0, z)]
		else:
			var h = PackedVector2Array(); for v in a.hull: var q = it.tip * v; h.append(Vector2(q.x, q.z))
			h = Geometry2D.convex_hull(h); if h.size() > 1: h.remove_at(h.size() - 1)
			c = []; for v in h: c.append(Vector3(v.x, 0, v.y))
		it.oc = c; it.ok = k
	return c.map(func(v): var q = p + b * v; return Vector2(q.x, q.z))
func _ringed(it, p: Vector3, gap: float) -> Vector3:   # the same in a round room
	var rd = RM[it.r].rd; if rd == null: return p
	var g = rd.push(_corners(it, p), gap); return p + Vector3(g.x, 0, g.y)
func _curve(it, p: Vector3) -> Vector3:   # hang it on a round wall: turned to face the room there, both its ends touching
	var q = RM[it.r].rd.near(Vector2(p.x, p.z)); it.wl = q[0]; it.yaw = atan2(q[2].x, q[2].y); _place(it); var c = _corners(it, Vector3(q[1].x, p.y, q[1].y)); var back = 1e9
	for v in c: back = minf(back, (v - q[1]).dot(q[2]))
	var o = Vector3(q[1].x, p.y, q[1].y) - Vector3(q[2].x, 0, q[2].y) * (back + 0.06); return _ringed(it, o, 0.0)
func _clamp(it, p: Vector3):
	var e = ext(it); var l = RM[it.r].lo; var h = RM[it.r].hi
	for i in [0, 2]:
		var a = l[i] - e.position[i] + (0.017 if _side(it.r, 0 if i == 2 else 1) else 0.19); var b = h[i] - e.end[i] - (0.017 if _side(it.r, 2 if i == 2 else 3) else 0.19)
		p[i] = clampf(p[i], a, b) if a < b else (a + b) / 2.0
	p = _ringed(it, p, 0.017 if RM[it.r].out == null else 0.19)
	if it.k == "f": for q in RM[it.r].wells:   # not over the stairwell
		if q[6] != null:   # a round one: away from its middle
			if q[4] > l.y + 0.1: continue
			var c = _corners(it, p); var m = Vector2(q[6].x, q[6].y); var d = 1e9; var b = Vector2(1, 0)
			for k in c.size(): var v = Geometry2D.get_closest_point_to_segment(m, c[k], c[(k + 1) % c.size()]); if v.distance_to(m) < d: d = v.distance_to(m); b = v - m
			if Geometry2D.is_point_in_polygon(m, PackedVector2Array(c)): b = -b; d = -d
			if d < q[6].z + 0.1 and b.length() > 0.001: b = b.normalized() * (q[6].z + 0.1 - d); p += Vector3(b.x, 0, b.y); p = _ringed(it, p, 0.017)
			continue
		if q[4] > l.y + 0.1 or p.x + e.position.x > q[1] or p.x + e.end.x < q[0] or p.z + e.position.z > q[3] or p.z + e.end.z < q[2]: continue
		var c = [[q[0] - e.end.x - 0.05, 0], [q[1] - e.position.x + 0.05, 0], [q[2] - e.end.z - 0.05, 2], [q[3] - e.position.z + 0.05, 2]].filter(func(v): return v[0] + e.position[v[1]] >= l[v[1]] and v[0] + e.end[v[1]] <= h[v[1]])
		if c.size(): c.sort_custom(func(a, b): return absf(a[0] - p[a[1]]) < absf(b[0] - p[b[1]])); p[c[0][1]] = c[0][0]
	if RM[it.r].has("vt") and it.k == "f" and it.p == 0 and defs[it.id].g != "Rugs":   # tall things stand where there is room for them
		for n in 3: for v in RM[it.r].vt:
			var over = 0.0; var y = l.y + e.size.y + 0.02; var g = Vector2(v.x, v.y); if y > h.y - 0.05 or g.length() < 0.05: continue
			for c in _corners(it, p): over = maxf(over, y - (v.x * c.x + v.y * c.y + v.z))
			if over > 0.0: g *= over / g.length_squared(); p.x += g.x; p.z += g.y
		p = _ringed(it, p, 0.017)
	p.y = clampf(p.y, l.y, maxf(l.y, h.y - e.end.y)); return p
func _aim(it, sp: Vector2):   # put a piece where the finger points
	if it.k == "d": _to_door(it, sp); return
	if _rt(it) == 2: _to_post(it, sp); return
	var r = ray(sp); var o = r[0]; var d = r[1]; var skip = [it.u] + kids(it.u); pin = cur if vm != "over" else -1
	for u in items: if items[u].k == "d" or (pin >= 0 and items[u].r != pin): skip.append(u)   # only this room counts, never the ones you can see from it
	_aim_in(it, sp, o, d, skip); pin = -1
func _aim_in(it, sp, o, d, skip):
	if it.k != "c": for u in items: if items[u].id in ["pergo", "umbp", "umbb", "spole", "hj_suk", "hj_su2"]: skip.append(u)   # things go under these, not on them
	var w = _walls(o, d); var hung = it.has("pre") or _peg_of(it) != null; var was = it.wl; var was0 = it.wl
	if _to_peg(it, sp, skip): return
	if it.has("fold"): it.k = "f"; it.tip = Basis.IDENTITY; it.erase("pre"); it.wl = -1; hung = false; _swap_to(it, it.fold); it.erase("fold")
	if it.k == "h":   # the finger decides: over the floor means put it down
		var fr = ray(finger); var fw = _walls(fr[0], fr[1])
		if fw.w == 5: o = fr[0]; d = fr[1]; w = fw
	if hung:   # taken off a peg: back to how it was before
		if it.has("pre"): it.tip = it.pre[0]; it.yaw = it.pre[1]; it.erase("pre")
		else: it.tip = Basis.IDENTITY
		was = -1
	it.p = 0; it.wl = -1; it.r = w.r; var rl = RM[it.r].lo; var hh = RM[it.r].hi
	if it.k == "c" and not _side(it.r, 4):   # nothing overhead outside, unless there is a pergola
		_place(it); var p = _clamp(it, w.p); var up = _hit(Vector3(p.x, rl.y + 1.9, p.z), Vector3.UP, skip, 1.2, false)
		if up != null: p.y = up.p.y - ext(it).end.y; it.p = up.u
		else: p.y = rl.y - ext(it).position.y
		it.n.position = p; return
	if it.k == "c":
		var y = hh.y; var t = (y - o.y) / d.y if d.y > 0.03 else 5.0; var p = o + d * clampf(t, 0.5, 7.0) if w.w != 4 or not RM[it.r].has("vt") else w.p; _place(it); p = _clamp(it, p); p = _to_mid(it, p, 0.3, 0.1); p.y = _top_y(it.r, p.x, p.z) - ext(it).end.y; it.n.position = p; return
	var h = _hit(o, d, skip, w.get("t", 60.0) + 0.01)
	if it.k == "f" and str(it.id).begins_with("cb_") and not str(it.id).substr(0, 4) in ["cb_k", "cb_w"]: h = null   # fitted cabinets stand on the floor, never on something
	if it.k == "w" or (it.k == "h" and w.w < 4 and (h == null or items[h.u].k == "w")):
		if w.w > 3: 
			var q = w.p; var di = [q.z - rl.z, q.x - rl.x, hh.z - q.z, hh.x - q.x]; 
			for k in 4: if not _side(it.r, k): di[k] = 99.0
			var i = di.find(di.min()); w = {"w": i, "p": Vector3(q.x, rl.y + (0.4 if w.w == 5 else 2.3), q.z), "n": [Vector3(0, 0, 1), Vector3(1, 0, 0), Vector3(0, 0, -1), Vector3(-1, 0, 0)][i]}
			if RM[it.r].rd != null: var z = RM[it.r].rd.near(Vector2(q.x, q.z)); w.w = z[0]; w.p = Vector3(z[1].x, w.p.y, z[1].y); w.n = Vector3(z[2].x, 0, z[2].y)
		if it.k == "h" and was < 0: it.tip = _hang(it)[0] if assets.has(it.id) else Basis.IDENTITY
		it.yaw = atan2(w.n.x, w.n.z); it.wl = w.w; _place(it); var p = w.p
		if it.k == "h": p.y -= ext(it).end.y - 0.02
		for q in RM[it.r].dr:   # nothing hangs in an open doorway: beside it instead
			var al = w.w in [0, 2]; var m = p.x if al else p.z
			if RM[it.r].rd != null:   # on a round wall: along it
				var c = RM[it.r].rd.near(Vector2(p.x, p.z)); var z = _corners(it, p); var hw = 0.12; for u in z: for v in z: hw = maxf(hw, u.distance_to(v) * 0.5 + 0.12)
				if q[0] != c[0] or c[3] < q[1] or c[3] > q[2] or p.y > q[3]: continue
				var k = RM[it.r].rd.at(c[0], q[1] - hw if c[3] < (q[1] + q[2]) * 0.5 else q[2] + hw); p.x = k[0].x; p.z = k[0].y; continue
			if q[0] == w.w and not q[5] and m > q[1] and m < q[2] and p.y < q[3] and (q.size() < 8 or p.y > q[7]):
				var hs = (ext(it).size.x if al else ext(it).size.z) * 0.5 + 0.08; m = q[1] - hs if m < (q[1] + q[2]) * 0.5 else q[2] + hs
				if al: p.x = m
				else: p.z = m
		it.n.position = p; _fit(it, 0.0); return
	if it.k == "h" and was0 >= 0 and not hung: it.tip = Basis.IDENTITY
	_place(it)
	var p: Vector3; var on = 0; var dq = _drawer(it, h.u, o, d) if h != null else null
	if dq != null:
		on = h.u; it.r = items[on].r; it.wl = -1; it.p = on; _place(it); var dd = _down(dq, skip)
		if dd.u: p = dd.p; on = dd.u; it.p = on; it.n.position = p - Vector3(0, ext(it).position.y, 0); return
	elif h != null:
		on = h.u; p = h.p; it.r = items[on].r; var b = items[on]; var L = assets[b.id].levels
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
			var up = null if c == null else _top(it, b, h, skip) if _tight(it, b, pick, c) else null
			if up != null: p = up.p; on = up.u   # too big for the shelf: on top instead
			elif c != null: p = b.n.global_transform * c
		elif h.n.y < 0.6:
			p = h.p - h.n * 0.03; var a = _down(Vector3(p.x, h.p.y + 0.25, p.z), skip); var up = _top(it, b, h, skip) if a.u == 0 or a.p.y < h.p.y - 0.02 else null
			p = a.p if up == null else up.p
			if up != null: on = up.u
	else:
		p = w.p
		if w.w < 4:
			var a = {"u": 0} if defs[it.id].g in ["Seating", "Storage", "Tables", "Beds", "Rugs"] else _down(p + w.n * (minf(ext(it).size.x, ext(it).size.z) * 0.5 + 0.03), skip)
			if a.u and a.n.y > 0.6 and a.p.y > rl.y + 0.2 and _holds(a.u): p = a.p; on = a.u   # the wall just above a dresser means on the dresser
			else: p.y = _base(it.r, p)
	if not defs[it.id].g in ["Seating", "Storage", "Tables", "Beds", "Rugs"] and ext(it).size.y < 1.1:   # no headroom there: it belongs on top
		var c = _clamp(it, p); c.y = p.y; var u = _hit(c + Vector3(0, 0.02, 0), Vector3.UP, skip, ext(it).size.y - 0.03, false)
		if u != null and defs[items[u.u].id].g in ["Storage", "Tables", "Kitchen"]:
			var y = items[u.u].n.position.y + ext(items[u.u]).end.y; var a = _down(Vector3(c.x, y + 0.3, c.z), skip)
			if y < rl.y + 1.6 and a.u and a.n.y > 0.6 and a.p.y > p.y + 0.05: p = a.p; on = a.u; it.r = items[on].r
	if on and defs[it.id].g == "Electronics" and items[on].wl < 0 and items[on].tip.is_equal_approx(Basis.IDENTITY):
		if it.get("onto") != on and defs[items[on].id].g in ["Storage", "Tables", "Kitchen"]: it.yaw = items[on].yaw; _place(it)   # screens face the way the furniture does
		p = _inside(it, items[on], p, skip)
	it.onto = on
	if on == 0 and w.w < 4 and (w.w != was or RM[w.r].rd != null) and defs[it.id].g in ["Seating", "Storage", "Tables", "Beds", "Electronics", "Music", "Kitchen", "Bathroom", "Kids"] and (last_wall != w.w or RM[w.r].rd != null): it.yaw = atan2(w.n.x, w.n.z); last_wall = w.w; _place(it)
	var y0 = p.y; p = _clamp(it, p)
	if on == 0: p.y = _base(it.r, p)
	if it.k == "f" and defs[it.id].g != "Rugs" and on == 0:
		var dn = _down(Vector3(p.x, p.y + 0.06, p.z), skip)
		if dn.u and defs[items[dn.u].id].g == "Rugs": p.y = dn.p.y; on = dn.u
	if absf(p.y - y0) > 0.4 and on: p.y = y0
	p.y -= ext(it).position.y; it.p = on; it.n.position = p
func _tight(it, b, l, c) -> bool:   # a shelf with a board above it, too low or too narrow for this
	var e = ext(it).size; var q = b.n.global_transform * (c + Vector3(0, 0.01, 0)); var oth = items.keys(); oth.erase(b.u); var up = _hit(q, Vector3.UP, oth, 3.0, false)
	return up != null and (up.p.y - q.y < e.y - 0.015 or minf(e.x, e.z) > minf(l.nx, l.nz) * l.s + 0.04 or maxf(e.x, e.z) > maxf(l.nx, l.nz) * l.s + 0.04)
func _top(it, b, h, skip) -> Variant:   # the spot on top of a piece above where the finger points
	var e = ext(b); var y = b.n.position.y + e.end.y; var me = ext(it).size
	if y > 1.6 or h.n.y < -0.3: return null
	var n = Vector3(h.n.x, 0, h.n.z).normalized(); var dp = absf(e.size.x * n.x) + absf(e.size.z * n.z); var q = h.p - n * minf(dp * 0.5, minf(me.x, me.z) * 0.5 + 0.04); var a = _down(Vector3(q.x, y + 0.3, q.z), skip)
	return a if a.u and a.n.y > 0.6 else null
func _inside(it, b, p, skip) -> Vector3:   # keep the whole base on the piece when it fits
	var B = AABB(assets[b.id].lo, assets[b.id].sp); var q = b.n.global_transform.affine_inverse() * p; var t = Basis(Vector3.UP, it.yaw - b.yaw); var e = ext(it).size; var s = [absf(assets[it.id].sp.x * t.x.x) + absf(assets[it.id].sp.z * t.z.x), 0.0, absf(assets[it.id].sp.x * t.x.z) + absf(assets[it.id].sp.z * t.z.z)] if assets.has(it.id) else [e.x, 0.0, e.z]
	for i in [0, 2]:
		var a = B.position[i] + s[i] * 0.5; var c = B.end[i] - s[i] * 0.5; q[i] = clampf(q[i], a, c) if a < c else (a + c) * 0.5
	var o = b.n.global_transform * q; var dn = _down(o + Vector3(0, 0.03, 0), skip)
	return Vector3(o.x, p.y, o.z) if dn.u and absf(dn.p.y - p.y) < 0.03 else p
func _drawer(it, u, o, d) -> Variant:   # over an open drawer: aim inside it, clear of the rims and handles
	var b = items[u]; var id = b.id.trim_suffix("_o")
	if not b.id.ends_with("_o") or not BOX.has(id): return null
	var inv = b.n.global_transform.affine_inverse(); var lo = inv * o; var ld = inv.basis * d; var B = BOX[id]; var es = ext(it).size
	if ld.y > -0.05: return null
	for k in range(B[3].size() - 1, -1, -1):
		var q = PULL[id][k]; var up = B[2] + (PULL[id][k + 1][2] if k + 1 < B[3].size() else 0.0); var out = B[2] + q[2]; var a = lo + ld * ((q[1] - 0.05 - lo.y) / ld.y)
		for m in B[0]:
			if absf(a.x - m) > B[1] + 0.02 or a.z < up - 0.03 or a.z > out + 0.04: continue
			var hx = maxf(0.0, B[1] - es.x * 0.5); var z1 = out - 0.025 - es.z * 0.5
			return b.n.global_transform * Vector3(clampf(a.x, m - hx, m + hx), q[1] - 0.005, clampf(a.z, minf(up + es.z * 0.5, z1), z1))
	return null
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
func _settle(it, more = []):   # let go: drop onto whatever is underneath
	it.erase("settle")
	if it.k in "wcd" or it.wl >= 0: return
	var p = it.n.position; var e = ext(it); var h = _down(p + Vector3(0, e.position.y + 0.05, 0), [it.u] + kids(it.u) + more); p.y = h.p.y - e.position.y; it.p = h.u; it.n.position = _clamp(it, p) if e.position.y > -0.001 else p; sm_dirty = 2

# ---------- what the buttons do
func _spawn_drag(id, sp, t):
	var it = _new(id, t); last_wall = -1; drag_uid = it.u; grab = Vector2(0, -26 * px); mode = "tray"; _select(it.u); emit("dragging", {"on": 1}); _drag(sp)
func _drag(sp):
	var it = items.get(drag_uid)
	if it == null: return
	finger = sp; var g = _grip(it); _aim(it, sp + grab); _carry(it, g); _sel_box(); sm_dirty = 2; wake = 30
func _grip(it):   # remember how everything on this piece sits
	var ks = []; var inv = it.n.global_transform.affine_inverse()
	for k in movers(it.u): ks.append([k, inv * items[k].n.global_transform, items[k].yaw])
	return {"y": it.yaw, "ks": ks}
func _carry(it, g):
	for e in g.ks:
		var k = items[e[0]]; k.n.global_transform = (it.n.global_transform * e[1]).orthonormalized(); k.yaw = e[2] + it.yaw - g.y; k.tip = Basis(Vector3.UP, k.yaw).inverse() * k.n.basis
		if k.tip.is_equal_approx(Basis.IDENTITY): k.tip = Basis.IDENTITY
		if k.wl >= 0: k.wl = it.wl
		k.r = it.r
func _end_drag(cancel):
	var it = items.get(drag_uid); drag_uid = 0; mode = ""; emit("dragging", {"on": 0})
	if it == null: return
	if cancel: _erase(it.u); _select(0); return
	if _lk(it.r): _select(0); emit("revert", {}); return
	var why = _misfit(it); if why: _select(0); emit("rest", {"why": why}); emit("revert", {}); return
	if it.k == "d": _one_door(it)
	if _rt(it) == 2: _one_post(it)
	emit("drop", {"n": 1 if it.p else 0}); _emit_sel(); _where(); _changed()
func _add_center(id, t, f = {}):
	var it = _new(id, t); it.f = f.duplicate(true); it.fresh = true; last_wall = -1; var vs = get_viewport().get_visible_rect().size; var y = {"w": 0.42, "c": 0.12}.get(it.k, 0.8) * (1.0 - low); _aim(it, vs * Vector2(0.5 + randf_range(-0.12, 0.12), y))
	if _lk(it.r): _erase(it.u); return
	if not _find_rest(it, vs): return
	if it.k == "d": it.erase("fresh"); _one_door(it)
	if it.k == "c" and _side(it.r, 4) and not items.values().any(func(o): return o.u != it.u and o.k == "c" and o.r == it.r and Vector2(o.n.position.x, o.n.position.z).distance_to(_mid(it.r)) < 0.6): it.n.position = _to_mid(it, it.n.position, 1e3, 0.0)   # the first one goes in the middle
	_select(it.u); emit("drop", {"n": 0}); _changed()
func _turn(a):
	var it = items.get(sel)
	if it == null: return
	var g = _grip(it); var foot = it.n.position.y + ext(it).position.y; var pg = _peg_of(it)
	if it.k == "d": it.yaw = wrapf(it.yaw + PI, -PI, PI); _place(it); _sel_box(); _changed(); return   # opens the other way
	if it.k == "w" or it.wl >= 0: it.tip = Basis(Vector3(0, 0, 1), -a) * it.tip
	else: it.yaw += a
	_place(it); _fit(it, foot, pg); _carry(it, g); _sel_box(); _changed()
func _fit(it, foot, pg = null):   # after turning: stay on the peg, flat to the wall, up at the ceiling, or resting where it stood
	var e = ext(it); var p = it.n.position; var l = RM[it.r].lo; var h = RM[it.r].hi
	if pg != null: it.n.position = pg[0] - it.n.basis * pg[1]; _off_wall(it, pg[2]); return
	if it.wl >= 0 and RM[it.r].rd != null: p = _curve(it, p); e = ext(it); p.y = clampf(p.y, l.y - e.position.y, maxf(l.y - e.position.y, _lid(it, p) - e.end.y))
	elif it.wl >= 0:
		var ax = 0 if it.wl % 2 == 0 else 2; var bx = 2 - ax
		p[bx] = l[bx] - e.position[bx] if it.wl < 2 else h[bx] - e.end[bx]
		var md = (l[ax] + h[ax]) * 0.5; p[ax] = clampf(p[ax], minf(l[ax] - e.position[ax], md), maxf(h[ax] - e.end[ax], md)); p.y = clampf(p.y, l.y - e.position.y, maxf(l.y - e.position.y, _lid(it, p) - e.end.y))
	elif it.k == "c" and _side(it.r, 4): p = _clamp(it, p); p.y = _top_y(it.r, p.x, p.z) - e.end.y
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
	if d.has("e"): rot = {}; _resettle(it.u); _changed()
func _straight():
	var it = items.get(sel)
	if it == null: return
	var g = _grip(it); var foot = it.n.position.y + ext(it).position.y; var pg = _peg_of(it)
	if pg != null: it.tip = _hang(it, items[it.p])[0]
	else:
		it.tip = Basis.IDENTITY
		if it.wl < 0: it.yaw = roundf(it.yaw / (PI / 2)) * PI / 2
	_place(it); _fit(it, foot, pg); _carry(it, g); _resettle(it.u); _sel_box(); _changed()
func _tip():
	_rot({"ax": "tip", "a": PI / 2, "s": 1, "e": 1})
func _tint(c):
	var it = items.get(sel)
	if it:
		var mm = _main(assets[it.id].mats, it.id); it.t = c; var cl = _cloths(it)
		if it.f.has(mm) and mats.has(it.f[mm][0]) and mats[it.f[mm][0]].get("fab", 0): it.f[mm][1] = c
		else: it.f.erase(mm)
		for m in cl: if m != mm and it.f.has(m): it.f[m][1] = c
		_dress(it); _changed()
func _copy():
	var it = items.get(sel)
	if it == null: return
	var n = _new(it.id, it.t); n.yaw = it.yaw; n.tip = it.tip; n.wl = it.wl; n.p = it.p; n.on = it.on; n.r = it.r; n.f = it.f.duplicate(true); n.f.erase("title"); _place(n)
	if assets.has(it.id): _dress(n)
	var e = ext(it); var s = cam.global_basis.x; s.y = 0; s = s.normalized() * (e.size.x * absf(s.x) + e.size.z * absf(s.z) + 0.02)
	if it.wl >= 0: var ax = [Vector3(1, 0, 0), Vector3(0, 0, 1)][it.wl % 2]; s = ax * signf(ax.dot(cam.global_basis.x)) * (absf(e.size.dot(ax)) + 0.03)
	var p = _clamp(n, it.n.position + s); p.y = it.n.position.y; n.n.position = p
	if n.wl < 0 and n.k != "c": _settle(n)
	if not _find_rest(n, get_viewport().get_visible_rect().size): return
	_select(n.u); emit("drop", {"n": 0}); _changed()
func _erase(u):
	var ks = []
	for k in items: if items[k].p == u: ks.append(k)
	items[u].n.queue_free(); items[u].n.visible = false; items.erase(u); sm_dirty = 2
	for k in ks: _fall(k)
func _pin(d):   # fix a piece, or all the furniture in this room, so that it cannot be moved
	if _lk(cur): return
	var n = 0
	for u in items if d.has("all") else [sel]:
		var it = items.get(int(u))
		if it == null or RM[it.r].id in lock: continue
		if d.has("all") and (it.r != cur or (d.on and it.p != 0)): continue
		if it.get("pk", false) == d.on: continue
		n += 1
		if d.on: it.pk = true
		else: it.erase("pk")
	if n: _changed()
	if d.has("all"): _select(0); emit("pinned", {"n": n, "on": d.on})
	else: _emit_sel(); _where()
func _delete():
	if items.has(sel): _erase(sel); _select(0); _changed()
func _pile(ids, wide = 1.0):
	var c = _walls(cam.global_position, ray(get_viewport().get_visible_rect().size * Vector2(0.5, (1.0 - low) * 0.74))[1]).p; var rr = _near(c); var lo = RM[rr].lo + Vector3.ONE * 1.25; var hi = RM[rr].hi - Vector3.ONE * 1.25; c = Vector3(clampf(c.x, minf(lo.x, hi.x), maxf(lo.x, hi.x)), RM[rr].lo.y, clampf(c.z, minf(lo.z, hi.z), maxf(lo.z, hi.z))); var us = []; _select(0)
	if _lk(rr): return
	for id in ids:
		var it = _new(id, null if not defs[id].has("t") else defs[id].t.pick_random()); it.r = rr; it.wait = true; it.n.visible = false; it.yaw = randf() * TAU; it.tip = Basis(Vector3(randf() - 0.5, 0, randf() - 0.5).normalized(), randf_range(0.2, 1.25) if randf() < 0.6 else 0.0); us.append(it.u)
	var i = 0; var wt = us.duplicate(); var tm = 30.0
	while wt.size():   # biggest first, each one landing on the heap so far, and none waits for the ones still on their way
		var k = 0
		while k < wt.size() and items.has(wt[k]) and tm > 0.0 and not assets.has(items[wt[k]].id): k += 1
		if k == wt.size(): tm -= 0.2; await get_tree().create_timer(0.2).timeout; continue
		var u = wt.pop_at(k); i += 1
		if not items.has(u): continue
		var it = items[u]; _place(it); var r = sqrt(randf()) * lerpf(0.75, 0.5, float(i) / us.size()) * wide; var a = randf() * TAU; var e = ext(it); var ys = []
		it.n.position = _clamp(it, Vector3(c.x + cos(a) * r, c.y, c.z + sin(a) * r)); var top = 0; var ty = -1.0
		for o in [Vector2.ZERO, Vector2(0.28, 0), Vector2(-0.28, 0), Vector2(0, 0.28), Vector2(0, -0.28)]:
			var h = _down(it.n.position + Vector3(o.x * e.size.x, 1.6, o.y * e.size.z), [u]); ys.append(h.p.y)
			if h.p.y > ty: ty = h.p.y; top = h.u
		ys.sort(); it.n.position.y = ys[2] - e.position.y; it.p = top if ys[2] > c.y + 0.01 else 0; it.erase("lo"); it.erase("wait")
		if not _holds(it.p): it.lo = true   # only heaped on it, not part of it
		it.n.visible = true; sm_dirty = 2; wake = 30
		if i % 4 == 1: emit("drop", {"n": i % 8 / 4})
		await get_tree().create_timer(0.045).timeout
	_changed(); emit("piled", {"u": us})
var tput = false   # tap a thing, then tap where it goes
func _put_at(sp):
	var it = items[sel]; last_wall = it.wl; _early(sel); _shed(sel); it.erase("lo"); grab = Vector2(); drag_uid = sel; _drag(sp); _end_drag(false); _select(0)
func _big(a, b) -> bool:   # is a roomy enough to put b on or in it
	var s = ext(items[a]).size; var t = ext(items[b]).size; return s.x * s.z > t.x * t.z * 1.15 and _holds(a)
func _bring(d):   # something, with all that stands on it, comes in from elsewhere: it goes down in the middle of the view
	var us = []
	for e in d.rows:
		_row(e); if items.has(int(e[0])): us.append(int(e[0]))
	if us.is_empty(): return
	var it = items[us[0]]; it.p = 0; it.r = cur; it.fresh = true; var g = _grip(it); if it.wl < 0: it.yaw = snappedf(gy, PI * 0.5); _place(it)
	last_wall = -1; var vs = get_viewport().get_visible_rect().size; var y = {"w": 0.42, "c": 0.12}.get(it.k, 0.8) * (1.0 - low)
	_aim(it, vs * Vector2(0.5 + randf_range(-0.15, 0.15), y)); var ok = not _lk(it.r) and _find_rest(it, vs)
	if not items.has(us[0]): ok = false
	if not ok:
		for u in us:
			if items.has(u): items[u].n.queue_free(); items.erase(u)
		emit("brought", {"ok": false, "k": d.get("k", 0)}); return
	_beside(it, us); _carry(it, g); _select(it.u); emit("drop", {"n": 0}); _changed(); emit("brought", {"ok": true, "k": d.get("k", 0), "u": it.u})
func _beside(it, us):   # not inside what stands there already: the nearest free spot on the floor round about, if there is one
	if it.p != 0 or it.wl >= 0 or it.k in ["w", "c", "d"]: return
	var e = ext(it); if e.size.y < 0.06: return
	var at = it.n.position; var lo = RM[it.r].lo; var hi = RM[it.r].hi; var L = []
	for u in items:
		var o = items[u]; if u in us or o.p != 0: continue
		var b = ext(o); b.position += o.n.position
		if b.size.y > 0.06 and b.position.y < at.y + e.end.y - 0.03 and b.end.y > at.y + e.position.y + 0.03: L.append(b.grow(0.03))
	for i in 97:
		var a = TAU * (i - 1) / 12.0; var r = 0.0 if i == 0 else 0.3 * (1 + (i - 1) / 12); var p = at + Vector3(sin(a), 0, cos(a)) * r
		var b = AABB(e.position + p, e.size)
		if b.position.x < lo[0] + 0.02 or b.position.z < lo[2] + 0.02 or b.end.x > hi[0] - 0.02 or b.end.z > hi[2] - 0.02: continue
		if not L.any(func(o): return o.intersects(b)): it.n.position = p; return
func _awake(d):   # the house wakes up, or goes to sleep, one thing after another, outward from where you are
	var L = []; var o = cam.global_position; var on = d.on; var n = 0
	for u in items:
		var it = items[u]; var far = it.n.position.distance_to(o) + absf(it.n.position.y - o.y) * 1.5
		if LAMPS.has(it.id) and it.on != on: L.append([far, u, "lamp"])
		elif wat.W.has(it.id) and int(wat.W[it.id].k) == 3 and it.on != on: L.append([far, u, "water"])
		elif wat.W.has(it.id) and it.on and not on: L.append([far, u, "water"])
		elif CURT.has(it.id) and not it.id == "no_cft" and it.f.has("@cu") == on: L.append([far + 0.5, u, "cloth"])
	L.sort_custom(func(a, b): return a[0] < b[0]); waking += 1; var me = waking; var wait = clampf(9.0 / maxf(L.size(), 1), 0.02, 0.35)
	for q in L:
		if me != waking: return
		if not items.has(q[1]): continue
		n += 1
		if q[2] == "cloth": _curtain(items[q[1]])
		else: _put(items[q[1]], on, true)
		wake = 30; if n % 3 == 1: emit("waking", {"k": q[2]})
		await get_tree().create_timer(wait).timeout
	if not looking: _changed()
	emit("awake", {"on": on, "n": n})
var waking = 0
func _select(u):
	sel = u; _sel_box(); _emit_sel(); _where()
func _emit_sel():
	var it = items.get(sel); var mv = [] if it == null else movers(sel); var w = [] if it == null else kids(sel).map(func(k): return [k, items[k].id, items[k].t, k in mv])
	emit("sel", {} if it == null else {"w": w, "u": it.u, "id": it.id, "t": it.t, "k": it.k, "lamp": LAMPS.has(it.id) or wat.W.has(it.id), "on": it.on, "wa": 0 if LAMPS.has(it.id) or not wat.W.has(it.id) else int(wat.W[it.id].k), "lc": null if not LAMPS.has(it.id) or fires.has(it.id) else it.f["@lc"][1] if it.f.has("@lc") else "", "cl": _clo(it), "tk": [_first(it).x, _first(it).y, _first(it).z, _first(it).w] if tex.has("pic_titles") and it.f.has("title") else [0, 0, 0, 0], "pk": it.get("pk", false), "open": 2 if it.id.ends_with("_o") or (CURT.has(it.id) and it.f.has("@cu") != (it.id == "no_cft")) else 1 if CURT.has(it.id) else 1 if defs.has(it.id + "_o") or (assets.has(it.id) and assets[it.id].get("op", false)) else 0})
func _clo(it):   # null: no cloth on it; otherwise the cloth picked for it
	var c = _cloths(it); return null if c.is_empty() else it.f[c[0]][0] if it.f.has(c[0]) else ""
func _where():   # lets the page keep its buttons off the selected piece
	var it = items.get(sel)
	if it == null: return
	var e = ext(it); var hi = -1e6; var lo = 1e6
	for i in 8:
		var p = it.n.position + e.get_endpoint(i)
		if not cam.is_position_behind(p): var y = cam.unproject_position(p).y; hi = maxf(hi, y); lo = minf(lo, y)
	emit("where", {"y": hi / px, "t": lo / px})
func _sel_box():
	var it = items.get(sel); cen_q.visible = it != null and it.k == "c" and _side(it.r, 4) and vm != "over"; _aura()
	if it == null: return
	if cen_q.visible: var c = _mid(it.r); var o = it.n.position + ext(it).get_center(); cen_q.position = Vector3(c.x, _top_y(it.r, c.x, c.y) - 0.012, c.y); cen_q.material_override.set_shader_parameter("hit", 1.0 if Vector2(o.x, o.z).distance_to(c) < 0.01 else 0.0)
func _aura():   # the glow follows the thing you have picked
	var it = items.get(sel)
	if it == null or not it.has("mi") or not is_instance_valid(it.mi): aura.put(null, Transform3D.IDENTITY, 1.0); return
	aura.put(it.mi.mesh, it.mi.global_transform, px * scale3)
func _ghosts():   # whatever stands between you and the thing you have picked turns to glass
	var it = items.get(sel); var c = cam.position; var now = {}
	if it != null and it.has("mi") and vm in ["orbit", "walk"] and not (plan and plan.on):
		var k = hash([sel, c.snapped(Vector3.ONE * 0.06), it.n.position.snapped(Vector3.ONE * 0.06)])
		if k == gh_k: return
		gh_k = k; var e = ext(it); var m = it.n.position + e.get_center(); var h = e.size * 0.3; var sk = [sel] + kids(sel); var x = cam.global_basis.x * maxf(h.x, h.z)
		for p in [m, m + x, m - x, m + Vector3(0, h.y, 0), m - Vector3(0, h.y, 0)]:
			var d = p - c; var l = d.length(); var skip = sk.duplicate()
			for n in 3:
				var q = _hit(c, d / l, skip, l - 0.05)
				if q == null: break
				skip.append(q.u); now[q.u] = now.get(q.u, 0) + 1
	elif ghosts.is_empty(): return
	else: gh_k = 0
	for u in ghosts: if items.has(u) and not now.get(u, 0) > 1 and items[u].has("mi") and is_instance_valid(items[u].mi): items[u].mi.material_override = null
	ghosts = {}
	for u in now: if now[u] > 1 and items[u].has("mi"): items[u].mi.material_override = ghm; ghosts[u] = true
func _arm(o, d) -> float:   # how far a finger reaches: to the far side of this room, and on through an open doorway
	var l = RM[cur].lo; var h = RM[cur].hi; var a = 0.0; var b = 1e9; var w = -1
	for k in 3:
		if absf(d[k]) < 1e-6:
			if o[k] < l[k] or o[k] > h[k]: a = 1e9
			continue
		var t0 = (l[k] - o[k]) / d[k]; var t1 = (h[k] - o[k]) / d[k]; a = maxf(a, minf(t0, t1)); if maxf(t0, t1) < b: b = maxf(t0, t1); w = [[1, 3], [5, 4], [0, 2]][k][int(d[k] > 0.0)]
	if a < b and RM[cur].out == null and not _hole(cur, w, o + d * b): return b + 0.3
	return _walls(o, d).get("t", 60.0) + 0.3
func _pick(sp) -> int:   # what the finger means: the thing under it, or a small thing close by
	if looking: return 0   # a showroom house is for walking through
	var no = []
	for u in items: if not _mine(u): no.append(u)
	var r = ray(sp); var h = _hit(r[0], r[1], no, _arm(r[0], r[1])); var u0 = h.u if h != null else 0
	if u0 and (u0 == sel or _span(u0) < 44.0 * px): return u0
	var best = 1e9; var res = u0; var rr = 9.0 if desk else 21.0
	for k in 16:
		var o = Vector2.from_angle(k * PI / 4 + (0.39 if k > 7 else 0.0)) * (rr if k > 7 else rr * 0.5) * px; r = ray(sp + o); h = _hit(r[0], r[1], no, _arm(r[0], r[1]))
		if h == null or h.u == u0 or items[h.u].k == "d": continue
		if h.u == sel and not (u0 and items[u0].p == sel): return sel   # the picked thing wins, so it is easy to take hold of
		var s = _span(h.u); if u0 and s > 60.0 * px: continue   # over something big, only a little thing beside the finger counts
		var d = o.length() + s * 0.05; if d < best: best = d; res = h.u
	if not res: r = ray(sp); h = _hit(r[0], r[1], [], _walls(r[0], r[1]).get("t", 60.0) + 0.3); res = h.u if h != null else 0
	return res
func _span(u) -> float:   # how wide a thing looks on the screen, its narrow way
	var it = items[u]; var e = ext(it); var lo = Vector2(1e9, 1e9); var hi = -lo
	for i in 8:
		var p = it.n.position + e.get_endpoint(i); if cam.is_position_behind(p): return 1e9
		var v = cam.unproject_position(p); lo = lo.min(v); hi = hi.max(v)
	return minf(hi.x - lo.x, hi.y - lo.y)
func state():
	var o = []
	for u in items: var i = items[u]; var q = i.n.global_basis.get_rotation_quaternion(); var p = i.n.position; o.append([u, i.id, i.t, [snappedf(p.x, 0.001), snappedf(p.y, 0.001), snappedf(p.z, 0.001)], snappedf(i.yaw, 0.0001), [snappedf(q.x, 0.0001), snappedf(q.y, 0.0001), snappedf(q.z, 0.0001), snappedf(q.w, 0.0001)], i.p, i.wl, 1 if i.on else 0, i.f if i.f.size() else null] + ([1 if i.get("lo", false) else 0] if i.get("lo", false) or i.get("pk", false) else []) + ([1] if i.get("pk", false) else []))
	var s = {"i": o, "s": surf.duplicate(true), "l": day.duplicate()}; if lock.size(): s.k = lock.duplicate()
	if pp.size(): s.p = pp.duplicate(true)
	if sash and sash.all().size(): s.w = sash.all()
	return s
func _changed(auto_ = false):   # auto_: nothing the player did, so nothing to save or to undo
	_ask_swings(); var s = state(); if auto_: s.auto = true
	emit("state", s)
func _load(d):
	for u in items: items[u].n.queue_free()
	items = {}; need = {}; lock = d.get("k", []); _select(0); surf = d.get("s", {}).duplicate(true); _shell_look(); pp = d.get("p", {}).duplicate(true); _murals(); var dl = d.get("l", {"t": 0.3, "b": 0.0, "w": 0.0, "k": 1.0})
	for k in day: day[k] = float(dl.get(k, day[k]))
	if clock >= 0.0: day.t = clock
	_light()
	for e in d.i: _row(e, d.get("settle", false))
	if not d.get("settle", false): _mend()
	if sash: sash.put(d.get("w", [])); _air()
	sm_dirty = 3; seen_key = null; at_r = -1; _ask_swings(); if dark: _evening()
func _mend():   # a home furnished before some of its walls became round: whatever would stand in a wall or in the winding stairs steps aside, and doors go to the nearest doorway
	if not RM.any(func(q): return q.rd != null): return
	for u in items.keys():
		var it = items[u]; var p = it.n.position
		if it.k == "d":
			if _dw(it) != null: continue
			var best = 2.5; var to = null
			for q in R.doors:
				var m = (q.p + q.q) * 0.5; var c = Vector3(m, RM[int(q.a)].lo.y, q.at) if int(q.wa) in [0, 2] else Vector3(q.at, RM[int(q.a)].lo.y, m)
				if int(q.way) or _gar(it) != (_fits(q) == 3) or c.distance_to(p) > best or _doorway_free(q, u): continue
				best = c.distance_to(p); to = q
			if to != null: _hang_door(it, to)
			continue
		if it.p or RM[it.r].rd == null: continue
		var to = p
		if it.k == "w" and it.wl in [0, 1, 2, 3]:
			var q = RM[it.r].rd.near(Vector2(p.x, p.z)); if q[1].distance_to(Vector2(p.x, p.z)) < 0.2: continue
			to = _curve(it, p)
		else: to = _clamp(it, p); to.y = p.y
		var by = to - p; if by.length() < 0.06: continue
		it.n.position = to
		for k in kids(u): items[k].n.position += by
func _row(e, settle = false):   # one saved piece, back where it stood
		if not _known(e[1]): return
		var it = _new(e[1], e[2], int(e[0])); it.yaw = e[4]; it.wl = int(e[7]); it.p = int(e[6]); it.on = (LAMPS.has(e[1]) or wat.W.has(e[1])) and e.size() > 8 and int(e[8]) == 1; var q = Quaternion(e[5][0], e[5][1], e[5][2], e[5][3]).normalized(); it.tip = Basis(Vector3.UP, it.yaw).inverse() * Basis(q)
		if it.tip.get_rotation_quaternion().angle_to(Quaternion.IDENTITY) < 0.003: it.tip = Basis.IDENTITY
		it.n.position = Vector3(e[3][0], e[3][1], e[3][2]); it.r = _near(it.n.position)
		if e.size() > 9 and e[9] != null: it.f = e[9]
		if e.size() > 10 and e[10]: it.lo = true
		if e.size() > 11 and e[11]: it.pk = true
		if settle and it.k == "f": it.settle = true
		if (LAMPS.has(it.id) or wat.W.has(it.id) or it.f.size()) and assets.has(it.id): _dress(it)
		_place(it)
func _swap(d):   # the builder: some pieces out, some in, everything else stays
	for u in d.get("del", []):
		if not items.has(int(u)): continue
		var id = items[int(u)].id; if need.has(id): need[id].erase(int(u)); if need[id].is_empty(): need.erase(id)
		items[int(u)].n.queue_free(); items.erase(int(u))
	for e in d.get("add", []): _row(e)
	if sel and not items.has(sel): _select(0)
	elif sel: _sel_box()
	sm_dirty = 3; seen_key = null; wake = 30

# ---------- fingers
func _unhandled_input(ev):
	if strt: strt.input(ev); return
	if thumb or R.is_empty(): return
	wake = 30
	if ev is InputEventMouseButton and ev.pressed and ev.button_index in [MOUSE_BUTTON_WHEEL_UP, MOUSE_BUTTON_WHEEL_DOWN]: _zoom(0.92 if ev.button_index == MOUSE_BUTTON_WHEEL_UP else 1.087)
	elif ev is InputEventMouseMotion and ev.button_mask & MOUSE_BUTTON_MASK_RIGHT and vm == "over": gy -= ev.relative.x * 0.0042 / px; gp = clampf(gp + ev.relative.y * 0.0034 / px, 0.5, 1.45)
	elif ev is InputEventScreenTouch:
		if ev.pressed:
			touches[ev.index] = ev.position
			if touches.size() == 1:
				start_p = ev.position; moved = false; mode = "tap"; var r = ray(ev.position); if pen != null and not pen.has("look") and _pen_down(ev.position): mode = "pen"; return
				drag_uid = 0; goal = null; var hu = _pick(ev.position); set_meta("far", hu if hu and not _mine(hu) else 0)
				if hu and not _mine(hu): hu = 0
				set_meta("hu", hu)
			elif touches.size() == 2: 
				if mode == "move": _end_drag(false)
				if mode == "pen": _pen_up(true)
				mode = "pinch"; var v = touches.values(); pinch = v[0].distance_to(v[1]); pinch_mid = (v[0] + v[1]) / 2.0; turn2 = (v[1] - v[0]).angle()
		else:
			touches.erase(ev.index)
			if mode == "tap" and not moved: _tap(ev.position)
			elif mode == "move": _end_drag(false)
			elif mode == "pen": _pen_up(false)
			if touches.is_empty(): mode = ""
			elif mode == "pinch": mode = "done"
	elif ev is InputEventScreenDrag and touches.has(ev.index):
		var by = ev.position - touches[ev.index]; touches[ev.index] = ev.position   # (ev.relative mixes up two fingers in a browser)
		if mode == "pinch" and touches.size() == 2:
			var v = touches.values(); var l = v[0].distance_to(v[1]); var m = (v[0] + v[1]) / 2.0; _zoom(pinch / maxf(l, 1.0)); var dm = (m - pinch_mid) * gd * 0.9 / get_viewport().get_visible_rect().size.y; var f = cam.global_basis.z; f.y = 0; f = f.normalized()
			
			if pen != null: var s = 0.0042 / px; var dd = m - pinch_mid; gy -= dd.x * s * (-1.0 if vm == "walk" else 1.0); gp = clampf(gp + dd.y * s * (-0.8 if vm == "walk" else 0.8), -0.12 if vm != "walk" else -1.1, 1.35 if vm != "walk" else 1.1)
			elif vm == "over": _slide(m - pinch_mid); gy -= wrapf((v[1] - v[0]).angle() - turn2, -PI, PI) * -1.0; turn2 = (v[1] - v[0]).angle()
			elif vm != "walk" and vm != "ext": gt += -cam.global_basis.x * dm.x + Vector3(0, dm.y * 0.5, 0) - f * dm.y * 0.9; gt = Vector3(clampf(gt.x, HB.position.x + 0.3, HB.end.x - 0.3), clampf(gt.y, RM[cur].lo.y + 0.3, RM[cur].lo.y + 2.0), clampf(gt.z, HB.position.z + 0.3, HB.end.z - 0.3)); gt = plan.hold(gt) if plan and plan.on else gt
			pinch = l; pinch_mid = m
		elif mode == "pen": _pen_move(ev.position)
		elif mode in ["tap", "look", "move"]:
			if not moved and ev.position.distance_to(start_p) > 7.0 * px:
				moved = true; var hu = get_meta("hu")
				if hu and items.has(hu) and not RM[items[hu].r].id in lock and brush == null and pen == null and not vm in ["over", "ext"] and (vm != "walk" or hu == sel) and not items[hu].get("pk", false) and (not tap1 or hu == sel):
					mode = "move"; _early(hu); emit("dragging", {"on": 1}); drag_uid = hu; last_wall = items[hu].wl; _select(hu); _shed(hu); items[hu].erase("lo"); var it = items[hu]; var e = ext(it); var q = it.n.position + (Vector3(0, e.position.y, 0) if it.wl < 0 and it.k != "w" else Vector3.ZERO)
					if it.wl >= 0 and it.k == "h": q.y += e.end.y
					elif it.wl >= 0 and it.k == "f": q += e.get_center()
					grab = cam.unproject_position(q) - start_p
				else:
					mode = "look"
					if hu and items.has(hu) and brush == null and pen == null and vm == "orbit":
						if items[hu].get("pk", false): emit("fixed", {})
						elif tap1 and not RM[items[hu].r].id in lock: emit("tapfirst", {})
			if mode == "look" and vm == "over" and pen == null: _slide(by)   # the whole floor from above moves like a map
			elif mode == "look": var s = 0.0042 / px; gy -= by.x * s * (-1.0 if vm == "walk" else 1.0); gp = clampf(gp + by.y * s * (-0.8 if vm == "walk" else 0.8), -0.12 if vm != "walk" else -1.1, 1.35 if vm != "walk" else 1.1)
			elif mode == "move": _drag(ev.position)

var over_d = 20.0; var turn2 = 0.0
func _slide(d):   # the floor stays under the finger
	var h = get_viewport().get_visible_rect().size.y; var k = 2.0 * gd * tan(deg_to_rad(cam.fov) * 0.5) / h; var b = Basis(Vector3.UP, gy); gt += b * Vector3(-d.x * k, 0, -d.y * k / maxf(sin(gp), 0.4)); gt.x = clampf(gt.x, HB.position.x - 1.0, HB.end.x + 1.0); gt.z = clampf(gt.z, HB.position.z - 1.0, HB.end.z + 1.0)
func _zoom(k):
	if vm == "walk": return
	if plan and plan.on: gd = clampf(gd * k, 0.9, plan.far()); return   # the builder never leaves its room
	if vm == "ext":
		gd = clampf(gd * k, 11.0, 90.0 if hood and hood.up else 44.0)
		if gd <= 11.0 and k < 1.0: _over(true)
		return
	if vm == "over" and R.get("ext", false) and k > 1.0 and gd * k > over_d * 1.25: _outside(true); return
	gd = clampf(gd * k, 0.9, 9.0 if RM.size() == 1 else 34.0)
	if vm == "orbit" and gd > 10.5 and k > 1.0: _over(true)
	elif vm == "over" and gd < 9.5 and k < 1.0: vm = "orbit"; emit("mode", {"m": vm})
func _mine(u) -> bool:   # in the room you are in; a door belongs to both of its rooms
	var it = items[u]
	if RM.size() == 1 or it.r == cur: return true
	if it.k == "d": var q = _dw(it); return q != null and (int(q.a) == cur or int(q.b) == cur)
	return false
func _send(i):   # to another room, with everything on it
	var it = items.get(sel)
	if it == null or it.k == "d" or i == it.r or _lk(i) or _lk(it.r): return
	if _rt(it) == 2: emit("rest", {"why": 5}); return
	if _wash(i) and ([it.u] + movers(it.u)).any(func(k): return _rt(items[k])): emit("rest", {"why": 2}); return
	var u = it.u; _shed(u); it.erase("lo"); var g = _grip(it); _hop(i); _cam(); _see()
	if vm == "walk": pin = i
	it.r = i; last_wall = -1; finger = Vector2(-9e3, -9e3); var vs = get_viewport().get_visible_rect().size; _aim(it, vs * Vector2(0.5, {"w": 0.4, "c": 0.12}.get(it.k, 0.62) * (1.0 - low)))
	if _misfit(it) and not _find_rest(it, vs, false): pin = -1; _select(0); emit("revert", {}); return
	pin = -1; _carry(it, g); seen_key = null; sm_dirty = 3
	_select(u); emit("drop", {"n": 0}); _changed()
# ---------- things used in a ritual: they rest on a table, a shelf or a wall, never on a floor or in a bathroom; a mezuzah goes on a doorpost
func _rt(it) -> int: return int(defs[it.id].get("rt", 0)) if defs.has(it.id) else 0
func _wash(i: int) -> bool: return RM[i].id in ["wc", "powder", "wash"] or RM[i].id.contains("bath")
func _misfit(it) -> int:   # 0 = it may stay here
	var b = _rt(it)
	if b == 2: return 0
	if _wash(it.r) and ([it.u] + movers(it.u)).any(func(k): return _rt(items[k]) == 1): return 2
	if b == 0 or it.wl >= 0: return 0
	if it.p and items.has(it.p) and defs[items[it.p].id].g == "Rugs": return 1
	return 0 if it.n.position.y + ext(it).position.y > RM[it.r].lo.y + 0.24 else 1
func _find_rest(it, vs: Vector2, fresh = true) -> bool:   # look for a tabletop or a shelf in view, nearest the middle first
	if _rt(it) == 2:
		if it.has("post"): _one_post(it); return true
		if fresh: _erase(it.u); _select(0); emit("rest", {"why": 5})
		return false
	var why = _misfit(it)
	if why == 0 and (_rt(it) == 0 or not fresh or it.wl >= 0 or not items.has(it.p) or not defs[items[it.p].id].g in ["Seating", "Beds"]): return true
	if why < 2:   # a table is better than a chair
		var pts = []
		for i in 9: for j in 8: pts.append(Vector2(0.1 + 0.1 * i, (0.2 + 0.1 * j) * (1.0 - low)))
		pts.sort_custom(func(a, b): return a.distance_squared_to(Vector2(0.5, 0.5)) < b.distance_squared_to(Vector2(0.5, 0.5)))
		for q in pts:
			_aim(it, vs * q)
			if it.p and items.has(it.p) and defs[items[it.p].id].g in ["Tables", "Storage", "Kitchen", "Music"] and _misfit(it) == 0: return true
		for q in pts:
			_aim(it, vs * q)
			if _misfit(it) == 0: return true
		why = 3
	if fresh: _erase(it.u); _select(0)
	emit("rest", {"why": why}); return false
func _go_back(k):   # what it stood on was taken away: it does not end up on the floor
	if not items.has(k) or drag_uid == k or _misfit(items[k]) == 0: return
	if sel == k: _select(0)
	_erase(k); emit("rest", {"why": 4}); _changed()
const SMALL = ["closet", "dress", "cloak", "mech", "boiler", "store", "pantry", "threecl"]
const WAYS = ["hall", "hway", "landing", "stair", "entry", "foyer", "gallery", "pass", "over", "mud"]
func _named(i: int, l) -> bool:
	for w in l: if RM[i].id.contains(w): return true
	return false
func _inner(q) -> int:   # the room this doorway leads into, -1 when none
	var a = int(q.a); var b = int(q.b)
	if RM[a].out != null or RM[b].out != null: return -1 if RM[a].out != null and RM[b].out != null else (b if RM[a].out != null else a)
	if _named(a, SMALL) or _named(b, SMALL) or _wash(a) or _wash(b): return -1
	if _named(a, WAYS) != _named(b, WAYS): return b if _named(a, WAYS) else a
	var u = RM[a].hi - RM[a].lo; var v = RM[b].hi - RM[b].lo
	return a if u.x * u.z < v.x * v.z else b
func _to_post(it, sp):   # the right-hand doorpost as you go in, on the side you come from, a third of the way down, its top leaning in
	var best = 1e9; var pick = null; it.erase("post")
	for ps in 2:
		for q in R.doors:
			var n = _inner(q)
			if int(q.way) or n < 0 or _fits(q) == 3 or (ps == 0 and vm != "over" and int(q.a) != cur and int(q.b) != cur): continue
			var al = int(q.wa) in [0, 2]; var m = (q.p + q.q) * 0.5; var y = RM[int(q.a)].lo.y + q.h * 0.5; var c = Vector3(m, y, q.at) if al else Vector3(q.at, y, m)
			var d = 9e4 + c.distance_to(cam.position) if cam.is_position_behind(c) else cam.unproject_position(c).distance_to(sp)
			if it.has("fresh") and _posted(q, it.u): d += 5e4
			if d < best: best = d; pick = [q, n]
		if pick != null: break
	if pick == null: return
	var s = _post(pick[0], pick[1]); it.r = s[0]; it.wl = s[1]; it.p = 0; it.yaw = WY[s[1]]; it.tip = Basis(Vector3(0, 0, 1), 0.33); it.post = [pick[1], pick[0]]; _place(it); it.n.position = s[2]
func _post(q, n: int) -> Array:   # [room it hangs in, wall, spot]
	var out = int(q.b) if n == int(q.a) else int(q.a); var w = int(q.wb) if out == int(q.b) else int(q.wa); var x = q.q + 0.05 if w in [0, 3] else q.p - 0.05; var y = RM[int(q.a)].lo.y + q.h * 0.68; var l = RM[out].lo; var h = RM[out].hi; var g = 0.021
	return [out, w, Vector3(x, y, l.z + g) if w == 0 else Vector3(l.x + g, y, x) if w == 1 else Vector3(x, y, h.z - g) if w == 2 else Vector3(h.x - g, y, x)]
func _posted(q, but) -> int:
	var c = _post(q, _inner(q))[2]
	for u in items:
		if u != but and _rt(items[u]) == 2 and items[u].n.position.distance_to(c) < 0.12: return u
	return 0
func _one_post(it):   # one to a doorway
	it.erase("fresh")
	if not it.has("post"): return
	var u = _posted(it.post[1], it.u); if u: _erase(u)
	emit("rest", {"why": 6, "r": it.post[0]})
# ---------- doors fill the doorway they are put in
func _dw(it) -> Variant:   # the doorway this door stands in
	var p = it.n.position
	for q in R.doors:
		if int(q.way): continue
		var al = int(q.wa) in [0, 2]; if Vector2((p.x if al else p.z) - (q.p + q.q) * 0.5, (p.z if al else p.x) - q.at).length() < 0.1 and absf(p.y - RM[int(q.a)].lo.y) < 0.6: return q
	return null
func _gar(it) -> bool: return it.id.begins_with("drga")   # a garage door
func _fits(q) -> int: return 0 if q.q - q.p < 1.3 else 1 if q.q - q.p < 2.5 else 3 if q.q - q.p >= 4.0 or RM[int(q.a)].id == "garage" and RM[int(q.b)].out != null else 2   # one leaf, two, four, or a garage door
func _dscale(it) -> Vector3:
	var q = _dw(it); if q == null: return Vector3.ONE
	var id = it.id.trim_suffix("_o")
	var mx = -1.0 if it.get("mir", false) else 1.0   # hinged on the other side
	if _gar(it): return Vector3((q.q - q.p + 0.05) / (3.02 if id.begins_with("drgas") else 4.68), (q.h + 0.025) / 2.2, 1)   # it laps over the opening a little, all round
	var b = id.left(5); var tall = b in ["drpan", "drfla", "drgla", "drlou"]; var n = 0 if defs[id].s[0] < 1.5 else 1 if defs[id].s[0] < 2.6 else 2   # the size the door itself was made in
	return Vector3(mx * (q.q - q.p - 0.01) / ([0.92, 1.7, 3.4] if tall or b in ["drsho", "drplm"] else [0.92, 1.62, 2.72])[n], (q.h - 0.004) / (2.45 if tall and n else 2.12), 1)
func _shut(it) -> bool: return it.k == "d" and not it.id.ends_with("_o") and not it.id.begins_with("drgla") and not it.id.begins_with("drysg") and not it.id.begins_with("drcnl") and assets.has(it.id) and it.get("rl", 0.0) < 0.05
func _hang_door(it, q):
	var al = int(q.wa) in [0, 2]; var f = [q.a, q.wa, q.b, q.wb]
	if minf(RM[int(q.a)].hi.x - RM[int(q.a)].lo.x, RM[int(q.a)].hi.z - RM[int(q.a)].lo.z) < 1.8: f = [q.b, q.wb, q.a, q.wa]   # swing into the room, not the hallway
	it.r = int(f[0]); it.wl = int(f[1]); it.p = 0; it.tip = Basis.IDENTITY; it.yaw = WY[it.wl]; var m = (q.p + q.q) * 0.5; var s = 0.01 if it.wl < 2 else -0.01
	it.n.position = Vector3(m, RM[it.r].lo.y, q.at + s) if al else Vector3(q.at + s, RM[it.r].lo.y, m)
	var o = it.id.ends_with("_o"); var b = it.id.trim_suffix("_o").trim_suffix("w").trim_suffix("q"); var id = b + ["", "w", "q", ""][_fits(q)] + ("_o" if o else "")
	if id != it.id: _swap_to(it, id)
	if it.has("mi") and is_instance_valid(it.mi) and assets.has(it.id): _dress(it)   # its two faces may look into other rooms now
	_place(it)
const SLIDE = ["drbar", "drsho", "drplm", "drmun"]
var swq = []; var sw_t = 0.0
func _sweep(it, q, r, wl, mir) -> int:   # how much stands where this door would swing, if it were hung like that: 0 is a door that opens all the way
	var fy = RM[r].lo.y; var al = wl in [0, 2]; var m = (q.p + q.q) * 0.5; var o = Vector3(m, fy, q.at) if al else Vector3(q.at, fy, m); var W = q.q - q.p; var n = _fits(q); var id5 = it.id.left(5); var sl = id5 in SLIDE
	var L = 0.12 if sl else [0.92, 0.86, 0.9 if id5 in ["drpan", "drfla", "drgla", "drlou"] else 0.72, 0.0][n]; var inv = Basis(Vector3.UP, -WY[wl]); var hs = [W * 0.5] if n == 0 and mir else [-W * 0.5] if n == 0 else [-W * 0.5, W * 0.5]; var c = 0
	var ex = W * (1.7 if sl else 0.5) + 0.05; var bd = L + 0.1
	for u in items:
		var t = items[u]
		if t.k == "d" or t.k == "c" or t.u == it.u: continue
		var y = t.n.position.y - fy
		if y > 2.2 or y < -0.6: continue
		var e = ext(t); var lc = inv * (t.n.position + e.get_center() - o); var hx = (e.size.x if al else e.size.z) * 0.5; var hz = (e.size.z if al else e.size.x) * 0.5
		if absf(lc.x) - hx > ex or lc.z - hz > bd or lc.z + hz < 0.04: continue
		if y + e.end.y < 0.05 or y + e.position.y > 2.05: continue   # rugs
		var cells = _solid(t, fy)
		if cells == null:
			if assets.has(t.id): continue
			cells = {}; var S = t.n.position; var a = floori(e.position.x / CELL)   # not here yet: its box
			for i in range(a, ceili(e.end.x / CELL)): for k in range(floori(e.position.z / CELL), ceili(e.end.z / CELL)): c += _in_sweep(inv * (S + Vector3((i + 0.5) * CELL, 0, (k + 0.5) * CELL) - o), hs, L, W, sl, mir)
			continue
		var tb = inv * Basis(Vector3.UP, t.yaw)
		var tp = inv * (t.n.position - o)
		for k in cells: c += _in_sweep(tp + tb * Vector3((k.x + 0.5) * CELL, 0, (k.y + 0.5) * CELL), hs, L, W, sl, mir)
	return c
func _in_sweep(p, hs, L, W, sl, mir) -> int:
	if p.z < 0.05: return 0
	if sl and hs.size() > 1: return 0
	if sl: return int(p.z < L and absf(p.x) > W * 0.5 and absf(p.x) < W * 1.5 and (p.x > 0.0) == mir)
	for h in hs: if Vector2(p.x - h, p.z).length() < L and absf(p.x) < W * 0.5 + 0.03: return 1
	return 0
func _swing(it, now = false):   # every door is hung so that it swings clear: hinged on the side of the nearer wall, opening into the room it serves; the other side, then the other room, if something is in its way
	if _gar(it) or it.id.left(5) in ["drysg", "drcnv", "drlin"]: return
	var q = _dw(it)
	if q == null: return
	var n = _fits(q); var best = 1e9; var pk = null
	for f in [[q.a, q.wa], [q.b, q.wb]]:
		var r = int(f[0]); var wl = int(f[1]); var rm = RM[r]; var al = wl in [0, 2]; var L = 0.12 if it.id.left(5) in SLIDE else 0.92
		var side = 0.0 if wl == it.wl else 400.0 if rm.out != null or RM[int(q.a)].out != null or RM[int(q.b)].out != null else 30.0
		if rm.id.begins_with("closet") or rm.id == "cl" or (rm.hi.z - rm.lo.z if al else rm.hi.x - rm.lo.x) < L + 0.1: side += 300.0
		var m = (q.p + q.q) * 0.5; var x0 = rm.lo.x if al else rm.lo.z; var x1 = rm.hi.x if al else rm.hi.z
		for s in stairs:   # never out over the way down
			var bx = s.get("well") if int(s.b) == r else [s.x0, s.x1, s.z0, s.z1] if int(s.a) == r else null
			if bx == null: if int(s.b) == r: bx = [s.x0, s.x1, s.z0, s.z1]
			if bx == null or s.has("cx"): continue
			var a0 = q.p if al else minf(q.at, q.at + (L if wl in [0, 1] else -L)); var a1 = q.q if al else maxf(q.at, q.at + (L if wl in [0, 1] else -L)); var b0 = q.p if not al else minf(q.at, q.at + (L if wl in [0, 1] else -L)); var b1 = q.q if not al else maxf(q.at, q.at + (L if wl in [0, 1] else -L))
			if a0 < bx[1] - 0.05 and a1 > bx[0] + 0.05 and b0 < bx[3] - 0.05 and b1 > bx[2] + 0.05: side += 200.0 if int(s.b) == r else 25.0
		for mir in ([false, true] if n == 0 else [false]):
			var c = side + (0.0 if mir == it.get("mir", false) else 1.0)
			if n == 0: var near = (x1 - m < m - x0) != (wl in [1, 2]); c += 0.0 if near == mir else 4.0
			if c >= best: continue
			var k = _sweep(it, q, r, wl, mir); if k > 1: c += 1000.0 + k * 4.0
			if c < best: best = c; pk = [r, wl, mir, k]
	it.sw = pk[3]
	var md = (q.p + q.q) * 0.5; var ax = 0 if int(q.wa) in [0, 2] else 2
	if absf(it.n.position[ax] - md) > 0.05 and _fits(q) != 3: it.n.position[ax] = md; _place(it); seen_key = null; wake = 20   # hung beside its frame: back onto it
	if pk[1] == it.wl and pk[2] == it.get("mir", false): return
	it.r = pk[0]; it.wl = pk[1]; it.mir = pk[2]; it.yaw = WY[it.wl]; it.tip = Basis.IDENTITY; it.eb = null; var s = 0.01 if it.wl < 2 else -0.01; var mm = (q.p + q.q) * 0.5
	it.n.position = Vector3(mm, RM[it.r].lo.y, q.at + s) if int(q.wa) in [0, 2] else Vector3(q.at + s, RM[it.r].lo.y, mm)
	_place(it); seen_key = null; wake = 20
func _swings():   # a door a frame, after a home is opened or something in it is moved
	if swq.is_empty(): return
	var u = swq.pop_back()
	if items.has(u) and u != sel and (not items[u].id.ends_with("_o") or not items[u].has("sw")): _swing(items[u])
func _ask_swings():
	swq = []
	for u in items: if items[u].k == "d": swq.append(u)
func _doorway_free(q, but = 0) -> int:   # the door that is already there
	for u in items: if u != but and items[u].k == "d" and _dw(items[u]) == q: return u
	return 0
func _to_door(it, sp):   # the nearest doorway of this room
	var best = 1e9; var pick = null; var ga = _gar(it)
	for ps in 2:
		for q in R.doors:
			if ga != (_fits(q) == 3): continue
			if int(q.way) or (ps == 0 and vm != "over" and int(q.a) != cur and int(q.b) != cur): continue
			var al = int(q.wa) in [0, 2]; var m = (q.p + q.q) * 0.5; var qy = RM[int(q.a)].lo.y + q.h * 0.5; var c = Vector3(m, qy, q.at) if al else Vector3(q.at, qy, m)
			if not ga and st[int(q.a)] != 1 and st[int(q.b)] != 1: continue
			var d = 9e4 + c.distance_to(cam.position) if cam.is_position_behind(c) else cam.unproject_position(c).distance_to(sp)
			if it.has("fresh") and _doorway_free(q, it.u): d += 5e4
			if d < best: best = d; pick = q
		if pick != null: break
	if pick != null: _hang_door(it, pick)
func _one_door(it):   # a new door takes the place of the old one
	var q = _dw(it); if q == null: return
	var u = _doorway_free(q, it.u); if u: _erase(u)
func _all_doors():   # the same door in every empty doorway
	var it = items.get(sel)
	if it == null or it.k != "d": return
	var n = 0
	for q in R.doors:
		if _gar(it) != (_fits(q) == 3): continue
		if int(q.way) or _doorway_free(q) or _lk(int(q.a)) or _lk(int(q.b)): continue
		var e = _new(it.id, it.t); e.f = it.f.duplicate(true); _hang_door(e, q); n += 1
	emit("doors", {"n": n}); _changed()
var crossed = false
func _cross():   # a building in parts: here the way goes on in the next one
	if crossed: return
	var f = gt.y - 1.55
	for q in R.get("cross", []):
		var p = gt
		if q.has("room"):
			if cur != int(q.room) or absf(f - RM[cur].lo.y) > 0.25: continue
		else:
			var b = q.box
			if p.x < b[0] or p.x > b[1] or p.z < b[2] or p.z > b[3] or absf(f - b[4]) > 0.4: continue
			p = Vector3(q.at[0], q.at[3], clampf(p.z, q.at[1] - 0.2, q.at[1] + 0.2))
		crossed = true; stick = Vector2(); goal = null; emit("cross", {"to": q.to, "r": q.r, "x": p.x, "y": p.y - (1.55 if q.has("room") else 0.0), "z": p.z, "yaw": gy, "j": still()}); return
func _walk_doors():   # closed doors open as you come up to them, and close behind you
	for u in items:
		var it = items[u]
		if it.k != "d": continue
		if _gar(it):   # measured from the door's whole width, and it takes a moment to roll up
			var l = Basis(Vector3.UP, -it.yaw) * (gt - it.n.position); var e = absf(l.z) + maxf(0.0, absf(l.x) - 2.2) + absf(l.y - 1.55); var up = it.id.ends_with("_o") or it.get("rd", 0.0) > 0.0
			if e < 3.0 and not up: auto.append(u); _roll(it, true)
			elif e > 4.2 and up and u in auto: auto.erase(u); _roll(it, false)
			continue
		var p = it.n.position; var d = Vector2(p.x - gt.x, p.z - gt.z).length() + absf(p.y + 1.55 - gt.y)
		if d < 0.95 and not it.id.ends_with("_o"): auto.append(u); _swing(it); _swap_to(it, it.id + "_o"); emit("opened", {"o": true})
		elif d > 1.7 and u in auto and it.id.ends_with("_o"): auto.erase(u); _swap_to(it, it.id.trim_suffix("_o")); emit("opened", {"o": false})
const ROLL = 2.385   # how far a garage door travels
func _roll(it, up: bool):   # a garage door on its way up along the ceiling, or down again
	var id = it.id.trim_suffix("_o")
	if not assets.has(id + "_o") and not need.has(id + "_o"): need[id + "_o"] = []; js_g.need(id + "_o")
	if not assets.has(id):
		_swap_to(it, id + ("_o" if up else "")); emit("opened", {"o": up}); seen_key = null; sm_dirty = 2; wake = 20
		if it.get("rs", false): it.erase("rs"); _changed()
		if sel == it.u: _select(it.u)
		return
	it.rl = ROLL if it.id.ends_with("_o") else it.get("rl", 0.0); it.rd = ROLL if up else 0.0; rolling = true
	if it.id != id: _swap_to(it, id)
	emit("opened", {"o": up, "g": 1}); seen_key = null
const CURT = {"ct_shwr": ["linen", -0.035, 0.365, 0.365, [-0.36, -0.03, 0.42, 0.42]], "no_cft": ["cotton", 2.25, 0.4, 0.76, [-0.45, -0.8, 0.45, 0.8]], "rc_shw": ["cotton", -0.42, 0.45, 0.0, [-0.44, 0.38, 0.44, 0.5]]}   # shower curtains: their cloth, where they gather, their rod, and where a finger finds them
var drawn = {}   # curtains on their way
func _cloth_up(it):   # every curtain has a cloth of its own, so that it can hang open while another is closed
	var q = CURT[it.id]
	for i in assets[it.id].mats.size():
		if assets[it.id].mats[i] != q[0]: continue
		var m = it.mi.get_surface_override_material(i); var key = "cu|%d|%d" % [it.u, m.get_instance_id()]
		if not key in mcache and not m.has_meta("cu"): var c = m.duplicate(); c.set_meta("cu", true); allm.append(c); mcache[key] = c
		if mcache.has(key): m = mcache[key]; it.mi.set_surface_override_material(i, m)
		m.set_shader_parameter("cur", Vector4(it.cu * it.cu * (3.0 - 2.0 * it.cu) * (-1.0 if it.id == "no_cft" else 1.0), q[1], q[2], q[3]))
func _curtain(it):
	var o = not it.f.has("@cu")
	if o: it.f["@cu"] = ["1"]
	else: it.f.erase("@cu")
	drawn[it.u] = 1.0 if o else 0.0; emit("curtain", {"o": o != (it.id == "no_cft")})
	if not looking: _changed()
	if sel == it.u: _emit_sel()
func _on_curtain(it, ro, rd) -> bool:   # is the finger on the cloth, or on the tub or tray below it
	var q = CURT[it.id][4]; var i = it.n.global_transform.affine_inverse(); var o = i * ro; var d = i.basis * rd; var lo = Vector3(q[0], 0.62 if it.id == "no_cft" else 0.12, q[1]); return AABB(lo, Vector3(q[2], 2.12, q[3]) - lo).intersects_ray(o, d) != null
func _draw_curtains(dt):
	for u in drawn.keys():
		var it = items.get(u)
		if it == null or not it.has("cu") or not is_instance_valid(it.mi): drawn.erase(u); continue
		it.cu = move_toward(it.cu, drawn[u], dt / 1.1); _cloth_up(it); wake = 20; seen_key = null
		if it.cu == drawn[u]: drawn.erase(u); sm_dirty = 2
var rolling = false
func _rolls(dt):
	if drawn.size(): _draw_curtains(dt)
	if not rolling: return
	rolling = false
	for u in items:
		var it = items[u]
		if not it.has("rl"): continue
		rolling = true; it.rl = move_toward(it.rl, it.rd, dt * 1.5); wake = 20
		if it.rl == it.rd and (it.rd == 0.0 or assets.has(it.id.trim_suffix("_o") + "_o")):   # what it looks like rolled up may still be on its way
			var up = it.rd > 0.0; it.erase("rl"); it.erase("rd"); _swap_to(it, it.id.trim_suffix("_o") + ("_o" if up else "")); seen_key = null; sm_dirty = 2
			if it.get("rs", false): it.erase("rs"); _changed()
			if sel == u: _select(u)
		else: _rollmat(it)
func _rollmat(it):
	if not it.has("mi") or not is_instance_valid(it.mi): return
	for i in assets[it.id].mats.size():
		if not assets[it.id].mats[i] in ["steel", "alu"]: it.mi.get_surface_override_material(i).set_shader_parameter("roll", it.rl)
	if it.has("z") and is_instance_valid(it.z): it.z.visible = false
func _mid(r) -> Vector2: return Vector2(RM[r].lo.x + RM[r].hi.x, RM[r].lo.z + RM[r].hi.z) * 0.5   # the middle of a ceiling
func _to_mid(it, p: Vector3, near: float, line: float) -> Vector3:   # what hangs from the ceiling clicks to its middle, or to a line through it
	var m = _mid(it.r); var e = ext(it).get_center(); var d = Vector2(p.x + e.x, p.z + e.z) - m
	if absf(d.x) < near and absf(d.y) < near: return Vector3(m.x - e.x, p.y, m.y - e.z)
	if absf(d.x) < line: p.x = m.x - e.x
	if absf(d.y) < line: p.z = m.y - e.z
	return p
func _center():
	var it = items.get(sel)
	if it == null or it.k != "c" or _lk(it.r) or not _side(it.r, 4): return
	var p = _to_mid(it, it.n.position, 1e3, 0.0); p.y = _top_y(it.r, p.x, p.z) - ext(it).end.y; it.p = 0; it.n.position = p; sm_dirty = 2; _sel_box(); emit("drop", {"n": 0}); _changed()
func _tap(sp):
	var hu = get_meta("hu"); var ry = ray(sp); var w = _walls(ry[0], ry[1])
	if vm == "ext":
		if brush != null: _paint_ext(ry)
		elif hood and hood.up: emit("nbr", {"h": hood._house(sp)})
		return
	if vm == "over": _hop(w.r if not w.has("miss") else cur); return
	if not hu and not sel and pen == null and brush == null and wat.made.size() and wat.tap(ry[0], ry[1], minf(5.0 if vm == "walk" else 24.0, INF if w.has("miss") else w.t + 0.3)): return
	if pen != null: return
	if brush != null: _paint(sp); return
	var sr = plates.at(ry[0], ry[1], 60.0 if w.has("miss") else w.t, st) if plates and not sel and not roam.on and (not hu or vm == "walk") else -1
	if sr >= 0: _room_lamps(sr); return
	if tput and sel and items.has(sel) and not items[sel].get("pk", false) and vm != "over" and (not hu or (hu != sel and items.has(hu) and _big(hu, sel))): _put_at(sp); return
	if looking and vm == "walk" and not roam.on:   # curtains open in a showroom house too
		var cu = _hit(ry[0], ry[1], [], _arm(ry[0], ry[1]))
		if cu != null and items.has(cu.u) and CURT.has(items[cu.u].id) and _on_curtain(items[cu.u], ry[0], ry[1]): _curtain(items[cu.u]); return
		if cu != null and items.has(cu.u) and wat.W.has(items[cu.u].id) and wat.near(items[cu.u], ry[0], ry[1]) and (cam.global_position - cu.p).length() < 3.6: _tap_on(items[cu.u]); return   # taps and fountains run
		if cu != null and items.has(cu.u) and _opens(items[cu.u]) and (cam.global_position - cu.p).length() < 3.2: _open(items[cu.u]); return   # and so do cabinets, chests and drawers within reach
		if cu != null and items.has(cu.u) and (cam.global_position - cu.p).length() < 3.6: emit("touched", {"id": items[cu.u].id, "g": defs[items[cu.u].id].g}); if defs[items[cu.u].id].g in ["Music", "Electronics"]: return
	if vm == "walk" and (roam.on or not hu and not sel and _win_at(ry[0], ry[1], (60.0 if w.has("miss") else w.t) + 0.3) < 0) and roam.tap(sp, 60.0 if w.has("miss") or w.w == 5 else w.t): return   # a window under the finger opens or closes instead
	if lift and not hu and not sel and lift.hit(ry[0], ry[1]) < (60.0 if w.has("miss") else w.t): lift.ask(); return
	if vm == "walk" and not hu and not sel and w.w == 5 and not w.has("miss") and _win_at(ry[0], ry[1], w.t) < 0 and _walk_to(w.p): return
	if not hu and not sel:
		var q = _win_at(ry[0], ry[1], (60.0 if w.has("miss") else w.t) + 0.3)
		if q >= 0: _window(q); return
	if vm == "walk" and not hu and not sel and _toward(ry[0], ry[1], 60.0 if w.has("miss") else w.t): return
	if hu and items.has(hu) and _lk(items[hu].r): _select(0); return
	if vm == "walk" and not sel and hu and items.has(hu) and CURT.has(items[hu].id) and _on_curtain(items[hu], ry[0], ry[1]): _curtain(items[hu]); return
	if vm == "walk" and not sel and hu and items.has(hu) and wat.W.has(items[hu].id) and int(wat.W[items[hu].id].k) != 3 and wat.near(items[hu], ry[0], ry[1]): _tap_on(items[hu]); return
	if get_meta("far", 0) and items.has(get_meta("far")): emit("far", {"r": items[get_meta("far")].r})
	_select(hu)
func _win_at(o, d, far) -> int:   # the window under the finger, unless something stands before it
	var best = far; var res = -1; var W = R.get("win", [])
	for i in W.size():
		if not sash or not sash.has(i): continue
		var q = W[i]; var r = int(q[0]); var w = int(q[1]); var al = w in [0, 2]; var n = Vector3(0, 0, 1) if al else Vector3(1, 0, 0); var at = [RM[r].lo.z, RM[r].lo.x, RM[r].hi.z, RM[r].hi.x][w]
		if (absf(d.dot(n)) < 0.02 and RM[r].rd == null) or (st[r] != 1 and not q[6].any(func(x): return st[int(x)] == 1)): continue
		var t = (at - o.dot(n)) / d.dot(n); var p = o + d * t; var a = p.x if al else p.z; var y = p.y - RM[r].lo.y
		if RM[r].rd != null:   # a flat stretch of a round wall
			var k = RM[r].rd.at(w, (q[2] + q[3]) * 0.5); var m = Vector3(k[1].x, 0, k[1].y); var b = Vector3(k[0].x, 0, k[0].y); if absf(d.dot(m)) < 0.02: continue
			t = (b - o).dot(m) / d.dot(m); p = o + d * t; y = p.y - RM[r].lo.y; a = (q[2] + q[3]) * 0.5 + (p - b).dot(Vector3(absf(m.z), 0, -m.x * signf(m.z)) if al else Vector3(-m.z * signf(m.x), 0, absf(m.x)))
		if t > 0.0 and t < best and a > q[2] and a < q[3] and y > q[4] and y < q[5]: best = t; res = i
	return res
func _lift(d):   # ride to a floor, or ask which
	if lift == null: return
	if d.has("to"): lift.go(d.to)
	elif d.has("far"): lift.leave(float(d.far))
	elif d.has("arr"): lift.arrive(d.arr)
	else: lift.ask()
func _window(i, on = null):   # open it, or close it again
	if on != null and sash.on(i) == on: return
	var o = sash.flip(i); wake = 60; emit("window", {"on": o, "k": sash.leaf[sash.of_w[int(i)][0]].k, "n": sash.all().size()}); _air()
	if not looking: _changed()
func _air():   # the same windows stand open seen from the street
	if hood and hood.up: hood.sashes(hood.own, sash.all())
func _frame(i):   # stand back and look at one room
	var q = RM[i]; var s = q.hi - q.lo; var vz = get_viewport().get_visible_rect().size; var tall = vz.x < vz.y * 0.8; cur = i
	if RM.size() == 1: gy = -0.46; gp = 0.17; gd = 6.0 if tall else 5.6; gt = Vector3(1.0 if tall else 0.45, 0.9, -0.35); return
	gy = q.yaw; gp = 0.24; gt = (q.lo + q.hi) * 0.5; gt.y = q.lo.y + 0.95; var wide = clampf(vz.x / vz.y - 1.5, 0.0, 0.6) / 0.6; gd = clampf(maxf(s.x, s.z) * (0.98 if tall else 0.9 - 0.26 * wide) + 0.4, 3.6 - 0.6 * wide, 6.4 - 1.9 * wide); gp -= 0.05 * wide   # a phone held sideways sees far to both sides: closer, so the edge of the floor stays out of the picture
func _hop(i):
	if lift: i = lift.hall(i)
	pose.reset(); roam.off()
	_select(0); goal = null; stick = Vector2()
	if vm in ["over", "ext"]: vm = "orbit"
	if vm == "walk":
		if lift and i in lift.rooms: lift.stop(i); cur = i; gt = lift.out(lift.lev, 1.5); gy = lift.face(); gp = 0.0; gd = 0.02; yaw = gy; pitch = gp; dist = gd; tgt = gt; seen_key = null; sm_dirty = 3; wake = 30; emit("mode", {"m": vm}); emit("room", {"r": cur}); return
		cur = i; gt = (RM[i].lo + RM[i].hi) * 0.5; gt.y = RM[i].lo.y + 1.55; gy = RM[i].yaw; gp = 0.0; gd = 0.02; var f = Vector3(sin(gy), 0, cos(gy)); gt = _step(gt, f * 1.2); var nr = RM[i].hi.z - RM[i].lo.z < 1.8
		if nr: gy = PI / 2; gt.x = RM[i].hi.x - 1.2; gt.z = (RM[i].lo.z + RM[i].hi.z) * 0.5   # a hallway: look down its length
		gt = Vector3(clampf(gt.x, RM[i].lo.x + 0.3, RM[i].hi.x - 0.3), RM[i].lo.y + 1.55, clampf(gt.z, RM[i].lo.z + 0.3, RM[i].hi.z - 0.3))
		if RM[i].rd != null: var g = RM[i].rd.push([Vector2(gt.x, gt.z)], 0.35); gt += Vector3(g.x, 0, g.y)
		gt = _clear(gt); began = gt
	else: _frame(i)
	yaw = gy; pitch = gp; dist = gd; tgt = gt; seen_key = null; sm_dirty = 3; wake = 30; emit("mode", {"m": vm}); emit("room", {"r": cur})
func _story() -> AABB:   # the floor you are on
	var b = AABB(RM[cur].lo, RM[cur].hi - RM[cur].lo)
	for q in RM: if absf(q.lo.y - RM[cur].lo.y) < 0.6: b = b.merge(AABB(q.lo, q.hi - q.lo))
	return b
func _over(on):   # the whole house from above, roof off
	pose.reset()
	_select(0); goal = null
	if on: vm = "over"; var HB = _story(); gt = HB.get_center(); gt.y = HB.position.y + 0.5; gy = 0.0; gp = 1.02; var vz = get_viewport().get_visible_rect().size; var asp = maxf(vz.x / vz.y, 0.1); var tv = tan(deg_to_rad(clampf(rad_to_deg(2.0 * atan(tan(deg_to_rad(33.0)) / maxf(asp, 0.62))), 42.0, 74.0) * 0.5)); gd = clampf(maxf(HB.size.x * 0.6 / (tv * asp), HB.size.z * 0.6 / (tv * (1.0 - low * 0.7))), 14.0, 34.0); over_d = gd
	else: vm = "orbit"; _frame(cur)
	emit("mode", {"m": vm})
func _outside(on):   # the whole house from the street, roof and all
	pose.reset()
	_select(0); goal = null; roam.off()
	if on:
		vm = "ext"; gt = Vector3(0, 4.4, 0.5); gy = 0.42; gp = 0.24 if hood and hood.up else 0.13; var vz = get_viewport().get_visible_rect().size; gd = clampf(22.0 / minf(vz.x / vz.y / 1.3, 1.0) ** 0.8, 22.0, 42.0)
		if hood and hood.up: gy = hood.front(vz.x / vz.y); gd = 36.0 if vz.x > vz.y else 46.0
		yaw = gy; pitch = gp; dist = gd; tgt = gt
	else: vm = "orbit"; _frame(cur); yaw = gy; pitch = gp; dist = gd; tgt = gt
	seen_key = null; sm_dirty = 3; wake = 30; emit("mode", {"m": vm})
func _lots(d): return d.get("lots", []).map(func(l): return {"id": l.id, "h": l.get("h", ""), "b": buf(l.b), "far": l.get("far", false)}.merged({"on": l.on, "off": l.off, "hw": l.hw} if l.has("on") else {}))
func hood_up():   # the painted backdrop makes way for the real street
	sky.visible = false; cam.far = 1000; seen_key = null; _shell_look(); _light(); if lite: hood.thin()
func _paint_ext(ry):
	if hood and hood.up:   # the house as it stands in the street
		var kk = hood.coat_at(hood.OX * ry[0], hood.OX.basis * ry[1], hood.own, [brush.f, brush.get("c")])
		if kk == "": emit("painted", {"no": 1}); return
		surf[kk] = [brush.f, brush.get("c")]; _shell_look(); emit("painted", {}); sm_dirty = 2; _changed(); return
	var best = 1e9; var pick = null
	for e in SH:
		if not e.x or e.m == "pane": continue
		if not e.has("tri"): e.tri = e.n.mesh.generate_triangle_mesh()
		var h = e.tri.intersect_ray(ry[0], ry[1])
		if not h.is_empty() and ry[0].distance_to(h.position) < best: best = ry[0].distance_to(h.position); pick = e
	if pick == null: return
	if SKIN.has(pick.mat): surf[SKIN[pick.mat]] = [brush.f, brush.get("c")]
	elif pick.m == "trim" and pick.mat != "ext": surf["ext." + pick.mat] = [brush.f, brush.get("c")]
	elif pick.m == "trim": surf["ext.4"] = ["paint", brush.get("c") if brush.get("c") != null else brush.a]
	else: surf[_key(pick.r, pick.w)] = [brush.f, brush.get("c")]
	_shell_look(); emit("painted", {}); sm_dirty = 2; _changed()
func _walk(on):
	pose.reset(); roam.off()
	_select(0); goal = null; stick = Vector2()
	if on:
		var c = RM[cur]; var p = Vector3(clampf(cam.position.x, c.lo.x + 0.4, c.hi.x - 0.4), c.lo.y + 1.55, clampf(cam.position.z, c.lo.z + 0.4, c.hi.z - 0.4)); vm = "walk"; gt = _clear(p); began = gt; gd = 0.02; gp = 0.05; tgt = cam.position; dist = 0.02; pitch = clampf(pitch, -1.0, 1.0)
	else: vm = "orbit"; var y = gy; _frame(cur); gy = y; tgt = gt; dist = minf(gd, 2.0)
	emit("mode", {"m": vm})
func _foot(p) -> Variant:   # the floor to stand on here, no more than a step up or down: rooms, the doorways between them, and stairs
	if lift and lift.shaft(p): return null
	var y = p.y - 1.55; var c = []; var on = []
	for q in stairs:
		var g = 0.2 if int(q.ax) == 0 else 0.0; var f = 0.2 - g; var t = _tread(q, p)
		if t == null:   # just past either end of a straight flight, where it meets the edge of the room it leads to
			if q.has("cx"):
				if not q.has("lift") and q.r0 < 90.0 and Vector2(p.x - q.cx, p.z - q.cz).length() < q.r0 + 0.12: on.append(q.a); on.append(q.b)   # the pole
				continue
			var al = p.x if int(q.ax) == 0 else p.z; var ac = p.z if int(q.ax) == 0 else p.x; var lo = q.x0 if int(q.ax) == 0 else q.z0; var hi = q.x1 if int(q.ax) == 0 else q.z1
			var e = lo - al if al < lo else al - hi; if e > 0.45 or ac < (q.z0 if int(q.ax) == 0 else q.x0) + 0.2 or ac > (q.z1 if int(q.ax) == 0 else q.x1) - 0.2: continue
			var upper = (al > hi) == (q.s > 0); var rm = RM[int(q.b if upper else q.a)]; if p.x > rm.lo.x and p.x < rm.hi.x and p.z > rm.lo.z and p.z < rm.hi.z: c.append(q.y1 if upper else q.y0)
			continue
		if _beneath(q, p, t): c.append(q.y0)   # on the floor under it; its own treads count as well
		if not q.has("cx") or q.has("lift") or t * (q.y1 - q.y0) < 2.1: on.append(q.a)   # room to stand under the high end of a winding one
		if q.has("cx"):   # a winding stair: step on and off where it is low, and keep off its edge higher up
			var r = Vector2(p.x - q.cx, p.z - q.cz).length(); if r > q.r0 + 0.1 and (r < q.r1 - 0.14 or t * (q.y1 - q.y0) < 0.4 and not _landing(q.a, p, 0.1)): c.append(lerpf(q.y0, q.y1, t))
			continue
		if p.z >= q.z0 + g and p.z <= q.z1 - g and p.x >= q.x0 + f and p.x <= q.x1 - f: c.append(lerpf(q.y0, q.y1, t))
		elif q.has("lo") and t * (int(q.n) + 1) < q.lo + 0.2 and p.x < RM[int(q.a)].hi.x - 0.25 and p.x > RM[int(q.a)].lo.x + 0.25: c.append(lerpf(q.y0, q.y1, t))   # its first steps are open at the side
	var tr = c.any(func(v): return absf(v - y) < 0.42)   # standing on a stair, not only above or below one
	for i in RM.size():
		var q = RM[i]
		if p.x < q.lo.x + 0.25 or p.x > q.hi.x - 0.25 or p.z < q.lo.z + 0.25 or p.z > q.hi.z - 0.25: continue
		if q.rd != null and q.rd.depth(Vector2(p.x, p.z)) < 0.24: continue
		if q.has("vt") and _top_y(i, p.x, p.z) < q.lo.y + 1.62: continue   # no headroom under the slope
		if absf(q.lo.y - y) < 0.5 and _landing(i, p, 0.16): c.append(q.lo.y); continue
		if i in on: continue
		if q.wells.any(func(w): return w[4] < q.lo.y + 0.1 and w[6] != null and _in_well(w, p, 0.2)): continue
		if q.wells.any(func(w): return w[4] < q.lo.y + 0.1 and w[6] == null and not w[7] and p.x > w[0] - 0.15 and p.x < w[1] + 0.15 and p.z > w[2] + 0.02 and p.z < w[3] + 0.05): continue
		if q.wells.any(func(w): return w[4] < q.lo.y + 0.1 and w[6] == null and w[7] and p.z > w[2] - 0.15 and p.z < w[3] + 0.15 and p.x > w[0] + (0.02 if w[8] < 0 else -0.05) and p.x < w[1] + (0.05 if w[8] < 0 else -0.02)): continue
		c.append(q.lo.y)
	for q in R.doors:
		var al = p.x if int(q.wa) in [0, 2] else p.z; var ac = p.z if int(q.wa) in [0, 2] else p.x
		if al > q.p + 0.2 and al < q.q - 0.2 and _within(q, ac): c.append(RM[int(q.a)].lo.y)
	for q in R.get("over", []):   # where half a flight begins or ends
		if not q.get("way"): continue
		var al = p.x if int(q.wa) in [0, 2] else p.z; var ac = p.z if int(q.wa) in [0, 2] else p.x
		if al > q.p + 0.2 and al < q.q - 0.2 and absf(ac - q.at) < (0.12 if tr else 0.4): c.append(q.lo)
	var b = null
	for v in c: if absf(v - y) < 0.42 and (b == null or absf(v - y) < absf(b - y)): b = v
	return b
func _within(q, ac) -> bool:   # in a doorway, from one room's face to the other's: a stone wall takes a step or two to walk through
	var f = func(i, w): return [RM[i].lo.z, RM[i].lo.x, RM[i].hi.z, RM[i].hi.x][w]
	var a = f.call(int(q.a), int(q.wa)); var b = f.call(int(q.b), int(q.wb)); var lo = minf(a, b); var hi = maxf(a, b)
	return absf(ac - q.at) < 0.4 or (hi - lo < 1.1 and q.at > lo - 0.1 and q.at < hi + 0.1 and ac > lo - 0.33 and ac < hi + 0.33)
const CELL = 0.08
static func bits(b: int) -> Vector2i: return Vector2i((b & 0x7fffffff) - (b & 0x80000000), ((b >> 32) & 0x7fffffff) - ((b >> 32) & 0x80000000))   # one bit a room, for up to 64 rooms
func _solid(it, fy) -> Variant:   # where a piece is in the way of someone walking on a floor at this height, as cells in its own frame; null when they can walk over it, step across it or pass under it
	if it.k == "d" or it.has("wait") or it.has("settle") or not assets.has(it.id) or it.id in ["curt", "curtv", "sv_bed"]: return null
	var y = it.n.position.y - fy; var e = ext(it); var b0 = y + e.position.y; var b1 = y + e.end.y
	if b1 < 0.13 or b0 > 1.62: return null   # rugs and mats; lamps and shelves overhead
	if b1 < 0.36 and maxf(e.size.x, e.size.z) < 0.55: return null   # shoes, balls, books: step over
	var key = [it.id, snappedf(y, 0.04), it.tip]
	if it.get("wk") == key: return it.wc
	var c = {}; var b = it.tip; var lo = 0.13 - y; var hi = 1.62 - y; var upright = b.is_equal_approx(Basis.IDENTITY)
	if upright and assets[it.id].has("so"):   # worked out as the model arrived
		var so = assets[it.id].so; var j0 = clampi(ceili((lo - assets[it.id].lo.y) * 20.0 - 0.2), 0, 64); var j1 = clampi(floori((hi - assets[it.id].lo.y) * 20.0 + 0.2), 0, 64); var m = 0
		for j in range(j0, j1): m |= 1 << j
		if m: for i in range(0, so.size(), 4): if ((so[i + 3] << 32) | (so[i + 2] & 0xffffffff)) & m: c[Vector2i(so[i], so[i + 1])] = true
		it.wk = key; it.wc = c; return c
	var F = assets[it.id].mesh.get_faces()
	for i in range(0, F.size(), 3):
		var p = F[i]; var q = F[i + 1]; var t = F[i + 2]
		if not upright: p = b * p; q = b * q; t = b * t
		if (p.y < lo and q.y < lo and t.y < lo) or (p.y > hi and q.y > hi and t.y > hi): continue
		var u = q - p; var v = t - p; var n = clampi(ceili(maxf(maxf(u.length_squared(), v.length_squared()), (t - q).length_squared()) ** 0.5 / CELL), 1, 40)
		for a in n + 1:
			for d in n + 1 - a:
				var o = p + u * (float(a) / n) + v * (float(d) / n)
				if o.y >= lo and o.y <= hi: c[Vector2i(floori(o.x / CELL), floori(o.z / CELL))] = true
	it.wk = key; it.wc = c; return c
func _bump(p) -> int:   # how much furniture is where someone at p would stand
	var n = 0; var fy = p.y - 1.55
	for u in items:
		var it = items[u]; var o = it.n.position; var e = ext(it)
		if p.x < o.x + e.position.x - 0.2 or p.x > o.x + e.end.x + 0.2 or p.z < o.z + e.position.z - 0.2 or p.z > o.z + e.end.z + 0.2: continue
		var c = _solid(it, fy)
		if c == null or c.is_empty() or _under(it, p): continue
		n += _bump_one(it, c, p)
	return n
func _under(it, p) -> bool:   # a cupboard or drawer that fits below the steps does not bar the way to someone who is on them, or in front of the first one
	for q in stairs:
		if q.has("cx") or not _along(q, p): continue
		var o = it.n.position; var t = _tread(q, o)
		if t != null and o.y + ext(it).end.y < _step_y(q, mini(int(t * q.n + 0.02), q.n - 1)) + 0.03: return true
	return false
func _along(q, p) -> bool: return (p.z > q.z0 and p.z < q.z1) if int(q.ax) == 0 else (p.x > q.x0 and p.x < q.x1)
func _bump_one(it, c, p) -> int:
	var n = 0; var q = Basis(Vector3.UP, -it.yaw) * (p - it.n.position); var ix = floori(q.x / CELL); var iz = floori(q.z / CELL)
	for a in range(-3, 4):
		for b in range(-3, 4):
			if c.has(Vector2i(ix + a, iz + b)) and Vector2((ix + a + 0.5) * CELL - q.x, (iz + b + 0.5) * CELL - q.z).length_squared() < 0.0324: n += 1
	return n
func _step(p, v):
	var here = _bump(p); var w = v.length()
	for a in [v, v.rotated(Vector3.UP, 0.7) * 0.8, v.rotated(Vector3.UP, -0.7) * 0.8, Vector3(v.x, 0, 0), Vector3(0, 0, v.z), v.rotated(Vector3.UP, 1.3) * 0.5, v.rotated(Vector3.UP, -1.3) * 0.5]:
		if a.length() < w * 0.05: continue
		var f = _foot(p + a)
		if f == null: continue
		var o = p + a; o.y = f + 1.55
		if _bump(o) <= (here if here == 0 else here - (0 if a == v else 1)): return o   # if something was put down on top of you, you can still get out
	return p
func _clear(p) -> Vector3:   # the nearest spot with nothing in it, and with a way out of any corner closed off by furniture
	var best = null; var bn = 0; var been = []   # the widest place found, and everywhere already looked at
	for k in range(0, 17):
		for a in (12 if k else 1):
			var o = p + Vector3(sin(a * TAU / 12), 0, cos(a * TAU / 12)) * k * 0.25; var f = _foot(o)
			if f == null or absf(f + 1.55 - p.y) >= 0.1 or _near(o - Vector3(0, 1.0, 0)) != cur or _bump(o) != 0: continue
			o.y = f + 1.55
			if been.any(func(q): return absf(q.x - o.x) < 0.15 and absf(q.z - o.z) < 0.15): continue
			var w = _path(o, null, 320)
			if w.size() >= 320: return o
			been.append_array(w)
			if w.size() > bn: bn = w.size(); best = o
	return p if best == null else best
func _spot(o) -> Variant:   # the eyes of someone standing here: on the floors of the house, and from a porch or the yard on the ground too; null where nobody can stand
	var f = _foot(o)
	if f == null and (roam.on or RM[cur].out != null) and roam.ready(): f = roam._ground(o, o.y - 1.55)
	if f == null: return null
	var p = Vector3(o.x, f + 1.55, o.z); return p if _bump(p) == 0 else null
func _ahead(h: Vector3, far: float) -> bool:   # straight on that way, or a little to the side of it, as far as there is room
	for a in [0.0, 0.5, -0.5, 1.0, -1.0]:
		var e = h.rotated(Vector3.UP, a); var o = gt; var l = 0.0
		while l < far * cos(a):
			var p = _spot(o + e * 0.12)
			if p == null: break
			o = p; l += 0.12
		if l > 0.35: goal = [o]; stuck = 0.0; emit("goal", {}); return true
	return false
func _walk_to(g: Vector3) -> bool:   # to a spot on the floor or the ground; if there is no way, as near as it gets
	var L = _path(gt, g); var d = Vector3(g.x - gt.x, 0, g.z - gt.z)
	if L.size() and Vector2(L[-1].x - gt.x, L[-1].z - gt.z).length() > minf(0.3, d.length() * 0.5): goal = L; stuck = 0.0; emit("goal", {}); return true
	return d.length() > 0.05 and _ahead(d.normalized(), d.length())
func _toward(o: Vector3, d: Vector3, far: float) -> bool:   # a finger on a wall, a railing or the sky: walk that way
	var h = Vector3(d.x, 0, d.z); var k = h.length()
	if k < 0.05: return false
	if d.y < -0.03 and 1.55 / -d.y < far + 1.0: return _walk_to(Vector3(gt.x + d.x * 1.55 / -d.y, gt.y - 1.55, gt.z + d.z * 1.55 / -d.y))
	return _ahead(h / k, clampf(far * k - 0.35, 0.0, 12.0))
func _path(a, g, cap = 1500) -> Array:   # a way round the furniture from a to g, or as near as it gets; with no g, everywhere that can be reached
	var S = 0.2; var all = g == null
	if not all:   # straight there if nothing is in the way
		var n = ceili((g - a).length() / 0.12); var o = a; var free = true
		for i in range(1, n + 1):
			var p = a.lerp(g, float(i) / n); p.y = o.y; p = _spot(p)
			if p == null: free = false; break
			o = p
		if free: return [g]
	var came = {Vector3i.ZERO: null}; var at = {Vector3i.ZERO: a}; var cost = {Vector3i.ZERO: 0.0}; var open = [[0.0, Vector3i.ZERO]]; var near = Vector3i.ZERO; var nd = 1e9; var seen = 0
	while open.size() and seen < cap:
		var k = open.pop_back()[1]; seen += 1; var p = at[k]
		if not all:
			var d = Vector2(p.x - g.x, p.z - g.z).length() + absf(p.y - 1.55 - g.y)
			if d < nd: nd = d; near = k
			if d < S * 0.75: break
		for m in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1), Vector2i(1, 1), Vector2i(1, -1), Vector2i(-1, 1), Vector2i(-1, -1)]:
			var c = Vector3i(k.x + m.x, k.y + m.y, roundi((p.y - 1.55) / 1.2) if all else 0)   # floors apart, so none hides another
			if cost.has(c) and cost[c] <= cost[k] + m.length() * S + 0.001: continue
			var o = Vector3(a.x + c.x * S, p.y, a.z + c.y * S); o = _spot(o)
			if o == null: continue
			came[c] = k; at[c] = o; cost[c] = cost[k] + m.length() * S; var h = cost[c] + (0.0 if all else Vector2(o.x - g.x, o.z - g.z).length() * 1.2)
			open.insert(open.bsearch_custom([h, c], func(x, y): return x[0] > y[0]), [h, c])
	if all: return at.values()
	var L = []; var k = near
	while k != null and k != Vector3i.ZERO: L.push_front(at[k]); k = came[k]
	if nd < S and L.size(): L[-1] = g if _bump(Vector3(g.x, L[-1].y, g.z)) == 0 else L[-1]
	return L
func _sit(d):   # on the thing with this number, or up again
	if strt: strt.sit(d); return
	if vm != "walk" or not items.has(int(d.get("u", 0))): return
	var it = items[int(d.u)]; _select(0); goal = null; stick = Vector2(); gy = yaw + wrapf(pose.sit(it.n, it.id, gt, gy) - yaw, -PI, PI); gp = 0.05 if pose.seat == null or pose.seat.k != 2 else -0.12; pose.seat = pose.seat if pose.seat == null else pose.seat.merged({"t": it.n.global_transform})
var gas = null   # the pedals: 1 go, -1 back, 0 neither (then the pad only steers); null: only the pad is used
func wheel() -> Vector2:   # driving and steering boats: x to the left, y ahead. Soft in the middle, so that a thumb that wobbles does not make the car swerve
	var t = clampf((absf(stick.x) - 0.1) / 0.9, 0.0, 1.0); var x = -signf(stick.x) * (0.4 * t + 0.6 * t * t * t); var l = minf(stick.length(), 1.0)
	if gas != null: return Vector2(x, gas if gas != 0 else -signf(stick.y) if absf(stick.y) > 0.6 else 0.0)
	if l < 0.15: return Vector2.ZERO
	return Vector2(x, -l if stick.y > 0.3 and stick.y > absf(stick.x) * 0.6 else l)   # pushed to the side it goes on, in a bend
var keys = Vector3(); var run = false   # from the keyboard: turn, look up and down, sideways; running
func _keylook(dt):
	if keys.x or keys.y: gy -= keys.x * dt * 1.9; gp = clampf(gp - keys.y * dt * 1.2, -1.1, 1.1); wake = 30
func _gaze(by):   # a mouse, two fingers on a trackpad: by is how far the picture is pulled
	wake = 30
	if strt: strt.gaze(by / px * 0.0042); return
	if vm == "over" and not (plan and plan.on): _slide(by); return
	var s = 0.0042 / px; gy -= by.x * s * (-1.0 if vm == "walk" else 1.0); gp = clampf(gp + by.y * s * (-0.8 if vm == "walk" else 0.8), -0.12 if vm != "walk" else -1.1, 1.35 if vm != "walk" else 1.1)
func _nudge(d):   # the arrow keys push the piece you have picked, as you see it
	var it = items.get(sel)
	if it == null or it.k == "d" or drag_uid or _lk(it.r): return
	var g = _grip(it); var p = it.n.position
	if it.wl >= 0: var ax = [Vector3(1, 0, 0), Vector3(0, 0, 1)][it.wl % 2]; p += ax * signf(ax.dot(cam.global_basis.x)) * d.x; p.y -= d.y
	else: var a = snappedf(yaw, PI / 2); p += Vector3(cos(a), 0, -sin(a)) * d.x + Vector3(sin(a), 0, cos(a)) * d.y
	var q = _clamp(it, p); q.y = p.y if it.wl < 0 else q.y
	if it.p and items.has(it.p) and it.wl < 0:   # what stands on a table stays on the table
		var o = items[it.p]; var b = AABB(o.n.position + ext(o).position, ext(o).size); q.x = clampf(q.x, b.position.x, b.end.x); q.z = clampf(q.z, b.position.z, b.end.z)
	it.n.position = q; _carry(it, g); sm_dirty = 2; _sel_box(); _changed()
func _stroll(dt):
	_keylook(dt)
	if pose.step(dt): wake = 30
	pose.look(func(): return items.keys().map(func(u): return [items[u].n, items[u].id, u]), gt, yaw, gt.y - 1.55, dt)
	if pose.seat != null:
		goal = null; stick = Vector2()
		if not is_instance_valid(pose.seat.n) or not pose.seat.n.is_inside_tree() or not pose.seat.n.global_transform.is_equal_approx(pose.seat.t): pose.act({"up": 1})
		return
	var v = Vector3.ZERO; var q = stick + Vector2(keys.z, 0)
	if q.length() > 0.05: goal = null; v = (Vector3(cos(yaw), 0, -sin(yaw)) * q.x + Vector3(sin(yaw), 0, cos(yaw)) * q.y).limit_length(1.0) * (1.3 if pose.low else 3.4 if roam.on else 2.4) * (1.6 if run else 1.0) * dt
	elif goal != null:
		var left = (3.8 if roam.on else 2.6) * dt
		while goal.size() and Vector2(goal[0].x - gt.x, goal[0].z - gt.z).length() < 0.06: goal.pop_front()
		if goal.is_empty() or stuck > 0.35: goal = null; emit("goal", {"done": 1})
		else: var g = goal[0] - gt; g.y = 0; v = g.normalized() * minf(left, g.length())
	if v.length() > 0.0: var p = roam.step(gt, v); var mv = p.distance_to(gt) > v.length() * 0.2; stuck = 0.0 if mv else stuck + dt; gt = p; roam.tick(dt, v, mv); wake = 30; stroll = 0.5; _walk_doors(); _cross()   # shadows are drawn again when you stop: doing it in mid-step is what made the picture hitch
func _reach(d):   # for the tests: which rooms can be walked to from here
	if d.has("to"): goal = _path(gt, _v(d.to)); stuck = 0.0; emit("reach", {"way": 0 if goal == null else goal.size()}); return
	var rs = {}; var cl = 0
	var pts = []
	for o in _path(gt, null, 150000): rs[_near(o - Vector3(0, 1.0, 0))] = true; cl += 1; pts.append([snappedf(o.x, 0.01), snappedf(o.y - 1.55, 0.01), snappedf(o.z, 0.01)])
	emit("reach", {"drs": R.doors, "rm": RM.map(func(q): return [q.lo.x, q.lo.y, q.lo.z, q.hi.x, q.hi.y, q.hi.z]), "ids": RM.map(func(q): return q.id), "r": rs.keys(), "n": cl, "pts": pts, "at": d.get("at", []).map(func(q): return [q, _foot(Vector3(q[0], q[1] + 1.55, q[2])), items.keys().filter(func(u): var c = _solid(items[u], q[1]); return c != null and not c.is_empty() and _bump_one(items[u], c, Vector3(q[0], q[1] + 1.55, q[2])) > 0).map(func(u): return items[u].id)])})
func _at(): return {"r": cur, "y": tgt.y, "x": (tgt if vm == "walk" else cam.position).x, "z": (tgt if vm == "walk" else cam.position).z, "yaw": yaw, "m": vm}
func _cam():
	var vs = get_viewport().get_visible_rect().size; var asp = vs.x / maxf(vs.y, 1.0); cam.fov = clampf(rad_to_deg(2.0 * atan(tan(deg_to_rad(33.0)) / maxf(asp, 0.62))), 42.0, 74.0) if not has_meta("fov") else get_meta("fov")
	var dir = Vector3(sin(yaw) * cos(pitch), sin(pitch), cos(yaw) * cos(pitch)); cam.position = tgt + dir * dist; cam.position.y = cam.position.y if roam.on else clampf(cam.position.y, (RM[cur].lo.y if vm != "ext" else -0.3) + 0.12, 6.5 if RM.size() == 1 else RM[cur].lo.y + 32.0); cam.position = pose.at(cam.position) if vm == "walk" else cam.position; cam.look_at(cam.position - dir if vm == "walk" else tgt); var kk = tan(deg_to_rad(cam.fov * 0.5)); cam.set_frustum(2.0 * kk * cam.near, Vector2(0, -kk * cam.near * low * 0.9), cam.near, cam.far)
	if RM.size() > 1:
		var n = -1
		for i in RM.size(): if (not tall or (tgt.y > RM[i].lo.y - 0.1 and tgt.y < RM[i].hi.y + 0.1)) and tgt.x > RM[i].lo.x and tgt.x < RM[i].hi.x and tgt.z > RM[i].lo.z and tgt.z < RM[i].hi.z and (RM[i].rd == null or RM[i].rd.hole == null or RM[i].rd.depth(Vector2(tgt.x, tgt.z)) > 0.0): n = i
		if n >= 0 and n != cur and not roam.on and not vm in ["over", "ext"]: cur = n; emit("room", {"r": cur})
	_see()
	if roam.want: roam.begin()
	if hood and hood.up: hood.follow("ext" if roam.lk else vm); hood.visible = (view_out or roam.on) and not (plan and plan.on) and (not blind or roam.lk or vm in ["ext", "over"] or RM[cur].out != null or RM[cur].id == "garage"); sky.visible = not hood.visible and not (plan and plan.on); cam.near = 0.2 if vm in ["ext", "over"] else 0.1 if roam.on else 0.05
	var a = Vector2(sky.position.x, sky.position.z); if a.distance_to(Vector2(cam.position.x, cam.position.z)) > 0.001: sky.position = Vector3(cam.position.x, 0, cam.position.z) * 0.85
func _thru(i, rect, path, out):   # rooms you can see through the open doorways
	out[i] = 1; var shut = thr_shut; var T = thr_T
	for q in RM[i].dr + RM[i].wn:
		if q[4] in path or q[5]: continue
		var al = q[0] in [0, 2]; var hl = RM[i].rd.hole if RM[i].rd != null else null; var at = q[6] if q.size() > 6 else [hl.y + hl.z, hl.x + hl.z, hl.y - hl.z, hl.x - hl.z][q[0]] if hl != null else [RM[i].lo.z, RM[i].lo.x, RM[i].hi.z, RM[i].hi.x][q[0]]; var lo = Vector2(9, 9); var hi = -lo; var behind = 0; var by = q[7] if q.size() > 7 else RM[i].lo.y
		for c in [[q[1], by], [q[2], by], [q[1], q[3]], [q[2], q[3]]]:
			var v = T * (Vector4(c[0], c[1], at, 1) if al else Vector4(at, c[1], c[0], 1))
			if v.w < 0.02: behind += 1; continue
			var p = Vector2(v.x, v.y) / v.w; lo = lo.min(p); hi = hi.max(p)
		if behind == 4: continue
		if behind: lo = rect.position; hi = rect.end
		var z = Rect2(lo, hi - lo).intersection(rect)
		if shut.size() and q.size() < 7 and shut.any(func(p): return absf(p.y - RM[i].lo.y) < 0.6 and Vector2((p.x if al else p.z) - (q[1] + q[2]) * 0.5, (p.z if al else p.x) - at).length() < 0.2 and (vm != "walk" or Vector2(p.x - cam.position.x, p.z - cam.position.z).length() > 1.3)):
			if z.size.x > 0.0 and z.size.y > 0.0: edge[int(q[4])] = true
			continue   # a closed door: only the bare room behind it, for the cracks around the door
		if z.size.x > 0.004 and z.size.y > 0.004 and path.size() < 6: _thru(q[4], z, path + [q[4]], out)
	for q in RM[i].wells:   # up or down the stairs
		if q[5] in path or path.size() > 5: continue
		var lo = Vector2(9, 9); var hi = -lo; var behind = 0
		for c in [[q[0], q[2]], [q[1], q[2]], [q[0], q[3]], [q[1], q[3]]]:
			var v = T * Vector4(c[0], q[4], c[1], 1)
			if v.w < 0.02: behind += 1; continue
			var p = Vector2(v.x, v.y) / v.w; lo = lo.min(p); hi = hi.max(p)
		if behind == 4: continue
		if behind: lo = rect.position; hi = rect.end
		var z = Rect2(lo, hi - lo).intersection(rect)
		if z.size.x > 0.004 and z.size.y > 0.004: _thru(q[5], z, path + [q[5]], out)
func _blocks(it, o, cut = null) -> bool:   # tall things against a wall that is out of the way go with it, and so does what is on them
	if RM.size() == 1 or it.k == "d": return false
	var g = 0
	while it.p and items.has(it.p) and g < 6: it = items[it.p]; g += 1
	if RM[it.r].rd != null:   # in a round room
		if cut == null: return false
		var q = Vector2(it.n.position.x, it.n.position.z); var tall_ = ext(it).size; return cut[RM[it.r].rd.sec(q)] and (it.wl >= 0 or (tall_.y > 1.15 and tall_.x * tall_.z > 0.1 and RM[it.r].rd.depth(q) < 0.55))
	if it.wl >= 0: return o[it.wl]
	var e = ext(it); if e.size.y < 1.15 or e.size.x * e.size.z < 0.1: return false
	var p = it.n.position; var l = RM[it.r].lo; var h = RM[it.r].hi
	var hx = e.size.x > (0.3 if it.has("up") else 0.8) and e.size.z < 1.3   # seen from the front or the back: wide and shallow like a cupboard goes; a bed or a narrow thing hides little and stays
	var hz = e.size.z > (0.3 if it.has("up") else 0.8) and e.size.x < 1.3
	return (o[0] and hx and p.z + e.position.z - l.z < 0.3) or (o[1] and hz and p.x + e.position.x - l.x < 0.3) or (o[2] and hx and h.z - p.z - e.end.z < 0.3) or (o[3] and hz and h.x - p.x - e.end.x < 0.3)
var edge = {}   # rooms behind closed doors
var sash = null   # windows that open
var lift = null   # an elevator, in a house that has one
var view_out = true
var thr_shut = []; var thr_T = Projection(); var see_n = 0; var see_k = 0; var winr = {}; var pushed = {}
func _faces(it, mi):   # a door to the outside takes the light of the open air on its outer side, and that of the room on the other
	for m in it.get("tws", []): allm.erase(m)
	it.erase("tws")
	if it.k != "d": return
	var q = _dw(it); var gar = _gar(it)
	if q == null and not gar or q != null and (RM[int(q.a)].out != null) == (RM[int(q.b)].out != null): return
	var tw = 0.35; it.tws = []
	if q != null:
		for e in [[q.a, q.wa], [q.b, q.wb]]:
			var wt = R.rooms[int(e[0])].get("wt")
			if wt != null: tw = maxf(tw, float(wt[int(e[1])]) + 0.25)   # through a thick wall it is further to the open air
	for i in mi.get_surface_override_material_count():
		var m = mi.get_surface_override_material(i)
		if not gar: m = m.duplicate(); mi.set_surface_override_material(i, m)
		m.set_shader_parameter("twos", tw); allm.append(m); it.tws.append(m)
func _once(m, k, v):   # tell a surface something only when it is news
	if pushed.has(k) and pushed[k] == v: return
	pushed[k] = v
	if m == null: RenderingServer.global_shader_parameter_set(k, v)
	else: m.set_shader_parameter(k, v)
var court_ = false   # galleries round a court: from the upper one you look down on the doors of the lower
var cwl = null; var cws = []   # a court seen from above: the walls round it, which are the outside of the house, cut off as high as those of the rooms
func _court(q0):
	var lv = snappedf(q0.lo.y, 0.01)
	if cwl == lv: return
	cwl = lv; var bb = null; var top = 99.0; var cb = null
	for q in RM: if q.out == null and absf(q.lo.y - q0.lo.y) < 0.6: var a = AABB(q.lo, q.hi - q.lo); bb = a if bb == null else bb.merge(a)
	if bb != null: for q in RM: if q.out != null and q.lo.y < q0.lo.y + 0.6 and q.lo.x > bb.position.x - 0.05 and q.lo.z > bb.position.z - 0.05 and q.hi.x < bb.end.x + 0.05 and q.hi.z < bb.end.z + 0.05: var a = AABB(q.lo, q.hi - q.lo); cb = a if cb == null else cb.merge(a)
	for w in cws: w[0].visible = cb != null
	if cb == null: return
	var near = cb.grow(0.6)
	for q in RM: if q.out == null and absf(q.lo.y - q0.lo.y) < 0.6 and near.intersects(AABB(q.lo, q.hi - q.lo)): top = minf(top, maxf(q.hi.y, q.lo.y + 2.6))
	if top > 90.0: top = q0.hi.y
	var lo = cb.position - Vector3(0.45, 0.25, 0.45); var hi = Vector3(cb.end.x + 0.45, top - 0.01, cb.end.z + 0.45)
	if cws.is_empty():
		var S2 = {}; var wb = AABB(lo, hi - lo); wb.position.y = -99.0; wb.size.y = 198.0
		for e in SH:
			if not e.m in ["plane", "trim"] or not (e.x or (RM[e.r].id == "court" and e.w == 4)) or not e.n.mesh or not wb.intersects(e.n.mesh.get_aabb()): continue
			var m0 = e.n.material_override; if m0 == null or not m0 is ShaderMaterial or m0.shader == null: continue
			var k = m0.shader.resource_path
			if not S2.has(k):
				var s = Shader.new(); var sc = m0.shader.code; if not "varying vec3 wp" in sc: sc = sc.replace("void fragment(){", "varying vec3 wp; void vertex(){ wp=VERTEX; }\nvoid fragment(){")
				s.code = sc.replace("void fragment(){", "uniform vec3 clo; uniform vec3 chi;\nvoid fragment(){ if(any(lessThan(wp,clo))||any(greaterThan(wp,chi))) discard;")
				S2[k] = s
			var m = m0.duplicate(); m.shader = S2[k]; allm.append(m); var n = MeshInstance3D.new(); n.mesh = e.n.mesh; n.material_override = m; n.layers = 0; add_child(n); cws.append([n, m, e])
	for w in cws: w[1].set_shader_parameter("clo", lo); w[1].set_shader_parameter("chi", hi)
func _see():
	var k0 = hash([vm, roam.on, cur, items.size(), need.size(), sel != 0, seen_key == null]); see_n += 1
	if k0 == see_k and not see_all and seen_key != null and see_n % 3: return   # while only the view turns, every third picture is plenty
	see_k = k0; edge = {}
	var c = cam.position; var q0 = RM[cur]; inside = not roam.on and not vm in ["over", "ext"] and c.x > q0.lo.x and c.x < q0.hi.x and c.z > q0.lo.z and c.z < q0.hi.z and c.y < _top_y(cur, c.x, c.z) and c.y > q0.lo.y and (q0.rd == null or q0.rd.depth(Vector2(c.x, c.z)) > 0.0); var n = RM.size(); var now = []; now.resize(n); now.fill(1)
	if tall and vm == "over": for i in n: now[i] = int(absf(RM[i].lo.y - q0.lo.y) < 0.6 or (court_ and RM[i].out != null and RM[i].id == "court" and RM[i].lo.y < q0.lo.y))
	if tall and vm == "over" and court_: for i in n: if RM[i].id == "court" and RM[i].lo.y < q0.lo.y - 0.6: for q in RM[i].dr: now[q[4]] = 1   # and what its doors and arches open on
	if n > 1 and not vm in ["over", "ext"]:
		if inside or vm == "walk":
			now.fill(0); var i0 = cur if inside else _near(c); thr_T = cam.get_camera_projection() * Projection(cam.global_transform.affine_inverse()); thr_shut = []
			for u in items: if items[u].k == "d" and _shut(items[u]): thr_shut.append(items[u].n.position)
			_thru(i0, Rect2(-1.12, -1.12, 2.24, 2.24), [i0], now)
			if range(n).any(func(i): return now[i] > 0 and (RM[i].out != null or winr.has(i))): for i in n: if RM[i].out != null and (absf(RM[i].lo.y - q0.lo.y) < 1.6 or (q0.out != null and court_)) and now[i] != 1: now[i] = 1   # out in the open, or through a window, every deck and porch has its floor
		else:
			var b0 = AABB(q0.lo, q0.hi - q0.lo).grow(-0.4); var ps = [b0.get_center()]
			for k in 8: ps.append(b0.get_endpoint(k))
			for i in n:
				if i == cur: continue
				if absf(RM[i].lo.y - q0.lo.y) > 0.6: now[i] = int((q0.wells.any(func(q): return q[5] == i) or q0.dr.any(func(q): return q.size() > 7 and q[4] == i)) and (c.y < q0.hi.y if RM[i].lo.y > q0.lo.y else true)); continue   # other floors, unless the stairs lead there
				if RM[i].out != null and not (RM[cur].dr + RM[cur].wn).any(func(q): return q[4] == i): now[i] = 0; continue   # a deck you could not see from here anyway
				var bx = AABB(RM[i].lo, RM[i].hi - RM[i].lo).grow(0.06)
				for p in ps: if bx.has_point(c) or bx.intersects_segment(c, p): now[i] = 0; break
			for i in n:   # and look down (or up) the stairwell of any room in sight
				if now[i] == 1: for q in RM[i].wells: if now[q[5]] == 0 and RM[q[5]].lo.y < RM[i].lo.y: now[q[5]] = 1
		for u in items:   # a mirror can show rooms that you are not facing
			if items[u].has("gl") and now[items[u].r] == 1:
				for q in RM[items[u].r].dr + RM[items[u].r].wn:
					if now[q[4]] == 0: now[q[4]] = 2
					for z in RM[q[4]].dr: if now[z[4]] == 0: now[z[4]] = 2
	if vm == "ext": for i in n: now[i] = int(RM[i].out != null)
	if plan and plan.on: now.fill(0); now[plan.r] = 1; edge = {}
	roam.lk = roam.on or (vm == "walk" and roam.ready() and not (plan and plan.on) and (RM[cur].out != null if blind else range(n).any(func(i): return now[i] == 1 and (RM[i].out != null or winr.has(i)))))   # on foot the outside of the house is the one you see from the street, through every window and on every porch
	roam.cut(c)
	var hides = [] ; var outs = []; var cuts = {}
	for i in n: if RM[i].rd != null and RM[i].rd.hole == null and now[i] == 1 and not inside and not vm in ["walk", "ext"]: cuts[i] = RM[i].rd.behind(Vector2(c.x, c.z))
	for i in n:
		var l = RM[i].lo; var h = RM[i].hi; var o = [false, false, false, false, false, false, false, false, true]
		if not inside and not vm in ["walk", "ext"]:
			o[4] = c.y > h.y or (RM[i].has("vt") and not inside and vm != "walk" and c.y > _top_y(i, c.x, c.z))
			if vm == "over" or not (h.y < RM[cur].lo.y + 0.2 and c.y > h.y or l.y > RM[cur].hi.y - 0.2 and c.y < l.y): o[0] = c.z < l.z; o[1] = c.x < l.x; o[2] = c.z > h.z; o[3] = c.x > h.x; if RM[i].rd != null and RM[i].rd.hole == null: for w in 4: var k = RM[i].rd.at(w, (RM[i].lo[w % 2 * 2] + RM[i].hi[w % 2 * 2]) * 0.5); o[w] = (Vector2(c.x, c.z) - k[0]).dot(k[1]) < 0.0   # another floor, seen through the stairwell, keeps its walls
		o[8] = vm == "over" or not (inside or vm == "walk" or (i == cur and RM[i].out != null and not o[int(RM[i].out[0])] and c.y < h.y - 0.1))
		outs.append(o); hides.append(now[i])
	var bsl = slants.map(func(e): return vm != "walk" and e.sl.distance_to(c) < 0.06)   # looking from above a slanting ceiling: it steps aside
	var key = hash([vm, roam.on, roam.lk, bsl, hides, edge.keys(), outs, cuts, items.size(), need.size(), inside, cur, sel != 0])
	var km = sky.material_override; var ins = inside or vm in ["walk", "ext"] or (q0.out != null and vm != "over"); _once(km, "ins", ins); _once(km, "blo", q0.lo); _once(km, "bhi", q0.hi)
	if hood and hood.up:
		_once(null, "d_ins", 1.0 if ins or (vm == "over" and absf(q0.lo.y) < 0.6) else 0.0); _once(null, "d_blo", q0.lo); _once(null, "d_bhi", q0.hi)
		view_out = roam.on or vm in ["over", "ext"] or range(n).any(func(i): return now[i] > 0 and (winr.has(i) or RM[i].id == "garage"))   # the cars in a garage are part of the street
	if peeping or (key == seen_key and not see_all): return
	see_all = false
	if now != st: st = now; lamp_dirty = true; mir_n = 3
	if vm == "over" and n > 1: _court(q0)
	for w in cws: w[0].layers = 1 if vm == "over" else 0
	seen_key = key; var xon = inside or vm == "walk" or (q0.out != null and vm == "orbit" and not outs[cur][int(q0.out[0])])
	if lift: lift.see(now, vm != "ext")
	if plates: plates.see(now, outs, vm == "ext")
	for e in SH:
		var v = 1 if edge.has(e.r) else now[e.r]   # (also when a mirror wants that room for itself)
		if roam.lk and (e.x or RM[e.r].out != null or e.m == "cap"): e.n.layers = 1 if e.mat == "stain" and roam.ks == 2 else 16; if e.m in ["cap", "pane"]: e.n.visible = false
		if roam.lk and (e.x or RM[e.r].out != null or e.m == "cap"): continue
		if e.x or vm == "ext":
			e.n.layers = 1 if (e.x and (vm == "ext" or (e.m != "pane" and xon))) or (not e.x and vm == "ext" and RM[e.r].out != null and e.m != "cap") else 16
			if e.m in ["cap", "pane"]: e.n.visible = vm == "ext" and e.m == "pane" and not (hood and hood.up)
			if vm == "ext" and hood and hood.up: e.n.layers = 16
			continue
		if e.m == "cap": e.n.visible = vm == "over" and c.y > e.top and absf(RM[e.r].lo.y - q0.lo.y) < 0.6; continue
		e.n.layers = 16 if v == 2 or (v == 1 and (((e.m == "trim" or e.w == 8) and (outs[e.r][e.w] if e.sec < 0 else cuts.has(e.r) and cuts[e.r][e.sec])) or (e.sl != null and bsl[slants.find(e)]) or (e.m == "trim" and e.w == 4 and not inside and vm != "walk" and (c.y > RM[e.r].hi.y - 0.35 or (e.r != cur and c.y > RM[e.r].lo.y and c.x > RM[e.r].lo.x and c.x < RM[e.r].hi.x and c.z > RM[e.r].lo.z and c.z < RM[e.r].hi.z))))) else v
	var gop = {}   # a garage standing open, seen from the street
	if vm == "ext": for u in items: if _gar(items[u]) and not _shut(items[u]): gop[items[u].r] = true
	for u in items:
		var it = items[u]; var v = now[it.r]
		if _gar(it) and it.has("mi") and is_instance_valid(it.mi): for i in it.mi.get_surface_override_material_count(): it.mi.get_surface_override_material(i).set_shader_parameter("dimx", Vector3(0.36, 0.28, 0.27) if vm == "ext" else Vector3.ONE)   # from the street, the light of the street
		if vm == "ext":
			var dq = _dw(it) if it.k == "d" else null; v = int(RM[it.r].out != null or gop.has(it.r) or (dq != null and (RM[int(dq.a)].out != null or RM[int(dq.b)].out != null)))
		var dhide = false
		if it.k == "d":
			var q = _dw(it)
			if q != null: v = maxi(int(now[int(q.a)] == 1), int(now[int(q.b)] == 1)); var ha = now[int(q.a)] == 1 and outs[int(q.a)][int(q.wa)]; var hb = now[int(q.b)] == 1 and outs[int(q.b)][int(q.wb)]; dhide = v == 0 or (ha if int(q.a) == cur else hb if int(q.b) == cur else ha or hb)
		it.see = v > 0
		if not it.has("mi"): continue
		var ly = 0 if v <= 0 else (16 if dhide else 1) if it.k == "d" else 16 if v == 2 or _blocks(it, outs[it.r], cuts.get(it.r)) or (it.wl >= 0 and RM[it.r].rd == null and outs[it.r][it.wl]) or (it.k == "c" and outs[it.r][4]) else 1
		if it.mi.layers == ly and it.get("ly") == ly: continue
		it.ly = ly; it.mi.layers = ly
		if it.has("fl"): it.fl.layers = ly
		if it.has("hd"): for q in it.hd: q.layers = ly
		if it.has("gl"): for g in it.gl: g.mg.layers = 4 | (g.mg.layers & 128) if ly == 1 else 0
		if it.has("up"): for q in it.up: q[0].layers = ly
		if it.has("sh"): it.sh.layers = ly; it.sh2.layers = ly
var turns = []; var sa = 0.0   # the sails of a mill
var stk = -1.0
func _process(dt):
	if stk >= 0.0 and (stick != Vector2() or gas or keys != Vector3()):   # the page says several times a second that the stick is held; when it falls silent, stop
		stk += minf(dt, 0.1)
		if stk > 1.0: stick = Vector2(); keys = Vector3(); gas = null; stk = -1.0
	if R.is_empty() or thumb: return
	if drag_uid == 0: _swings()
	var k = 1.0 - exp(-dt * 14.0); yaw = lerpf(yaw, gy, k); pitch = lerpf(pitch, gp, k); dist = lerpf(dist, gd, k)
	if vm != "walk" and not strt and (keys.x or keys.y or stick != Vector2()):   # the keys while looking from above
		wake = 30
		if vm == "over" and not (plan and plan.on): _slide(-Vector2(stick.x + keys.x, stick.y) * 620.0 * px * minf(dt, 0.05))
		else: gy -= (stick.x + keys.x) * dt * 1.5; gp = clampf(gp - keys.y * dt, -0.12, 1.35); _zoom(1.0 + stick.y * minf(dt, 0.05) * 1.3)
	if vm == "walk" and not (lift and lift.busy): _stroll(dt)
	if cur != at_r and items.size() and not roam.on and vm in ["orbit", "walk"] and not (plan and plan.on): _enter(cur)
	_rolls(dt)
	if sash and sash.tick(dt): wake = 20
	if lift: lift.tick(dt)
	if turns.size() and (view_out or RM[cur].id == "cap" or roam.on): sa = wrapf(sa + dt * (0.30 + 0.55 * absf(WX.wind if WX else 0.0)), 0.0, TAU); var hu = load("res://street.gd").SPIN[HN.get_slice("~", 0)]; var bz = Basis(Vector3.BACK, sa); for s in turns: s.transform = Transform3D(bz, hu - bz * hu)
	tgt = tgt.lerp(gt, k); _cam()
	if sunat != null and sunat.distance_to(Vector2(gt.x, gt.z)) > 8.0: sm_dirty = 1
	if plan and plan.on: plan.tick()
	if sel or ghosts.size(): _aura(); if wake > 0 and Engine.get_process_frames() % 6 == 0: _ghosts()
	if absf(yaw - gy) + absf(pitch - gp) + absf(dist - gd) + tgt.distance_to(gt) > 0.001: wake = 20; if not drag_uid and touches.size(): stroll = maxf(stroll, 0.25)
	sm_wait -= dt; slow = lerpf(slow, minf(dt, 0.2), 0.1)
	if not need.is_empty(): got_at = 0.8
	elif got_at > 0.0: got_at -= dt
	if stroll > 0.0:
		stroll -= dt; held += dt
		if held > 5.0: stroll = 0.0   # though not for ever, while the house is still filling up
	else: held = 0.0
	if sm_left > 0 and sm_wait <= 0.0 and jobs.is_empty() and stroll <= 0.0:   # (never in mid-step)
		held = 0.0   # a thing carried about has its shadow follow at a pace the device can keep; things arriving wait for each other
		sm_wait = clampf(slow * 3.0, 0.03, 0.12) if drag_uid else 1.0 if got_at > 0.0 else 0.1
		sm_left = 0 if drag_uid or got_at > 0.0 else sm_left - 1; if sunbig: _sunfit()
		_casters(drag_uid != 0); jobs = [svp]; lamp_dirty = false; _lamps(true); _blobs(); _ups(); mir_n = maxi(mir_n, 7)
	elif lamp_dirty: lamp_dirty = false; _lamps(false)
	if jobs.size():
		var j = jobs.pop_front(); j.render_target_update_mode = SubViewport.UPDATE_ONCE; wake = maxi(wake, 3)
		if late.has(j): lsk_to[late[j][0]] = 1.0; late.erase(j)   # one shadow picture at a time
	if lsk != lsk_to:
		for i in 4:
			var was = lsk[i]; lsk[i] = move_toward(was, lsk_to[i], minf(dt, 0.05) * 2.2)
			if was > 0.0 and lsk[i] == 0.0: lamp_dirty = true
		RenderingServer.global_shader_parameter_set("d_lsk", lsk); wake = maxi(wake, 3)
	if wake > 0: mir_n = maxi(mir_n, 3)
	if mir_n > 0: mir_n -= 1; if desk or mir_n < 2 or Engine.get_process_frames() % 2: var mc = _mirrors(); if wake > 0 and mc > 1: mir_n = (6 if mir_in else 2) * mc
	_calm(dt, wake <= 0); wake -= 1; var wf = WX and WX.follow(cam.global_position, view_out or RM[cur].out != null or vm == "ext"); var tk = clk.tick(); var wt = wat.tick(dt, cam.global_position); Engine.max_fps = 0 if wake > 0 else 30 if tk or wf or burn or wt or _flick() or (view_out and WX and WX.lights()) else 12
	if wake > 0:
		tune(dt)
	else: fpsn = 0; fpst = 0.0
var peeping = false
func _peek(d):   # a small picture in all six directions from the middle of a room, for looking in from the street: one strip a room
	var n = int(d.get("px", 96)); var vp = SubViewport.new(); vp.size = Vector2i(n, n); vp.msaa_3d = Viewport.MSAA_2X; vp.render_target_update_mode = SubViewport.UPDATE_DISABLED; add_child(vp); var c = Camera3D.new(); c.fov = 90; c.near = 0.08; c.far = 40.0; c.cull_mask = 32; vp.add_child(c)
	var e2 = env.duplicate(); e2.background_color = Color(0.46, 0.52, 0.58); c.environment = e2; var t0 = Time.get_ticks_msec(); var done = []; var all = Image.create(n * 6, n * d.r.size(), false, Image.FORMAT_RGB8); var L = []
	for e in SH: if not e.m in ["cap", "pane"] and not e.x and is_instance_valid(e.n): L.append(e.n)
	for u in items: for k in ["mi", "fl", "sh", "sh2"]: if items[u].has("mi") and items[u].has(k) and is_instance_valid(items[u][k]): L.append(items[u][k])
	for m in L: m.layers |= 32
	peeping = true; var F = [[Vector3.RIGHT, Vector3.UP], [Vector3.LEFT, Vector3.UP], [Vector3.UP, Vector3.BACK], [Vector3.DOWN, Vector3.FORWARD], [Vector3.BACK, Vector3.UP], [Vector3.FORWARD, Vector3.UP]]
	for r in d.r:
		var q = RM[int(r)]; var at = Vector3((q.lo.x + q.hi.x) / 2.0, q.lo.y + minf(1.6, (q.hi.y - q.lo.y) * 0.55), (q.lo.z + q.hi.z) / 2.0)
		for k in 6:
			c.global_transform = Transform3D(Basis(F[k][0].cross(F[k][1]), F[k][1], -F[k][0]), at); vp.render_target_update_mode = SubViewport.UPDATE_ONCE; wake = maxi(wake, 4)
			await RenderingServer.frame_post_draw
			var im = vp.get_texture().get_image(); im.convert(Image.FORMAT_RGB8); all.blit_rect(im, Rect2i(0, 0, n, n), Vector2i(k * n, done.size() * n))
		done.append(int(r))
		if d.has("ms") and Time.get_ticks_msec() - t0 > int(d.ms): break
	for m in L: if is_instance_valid(m): m.layers &= ~32
	peeping = false; vp.queue_free(); emit("seen", {"r": done, "px": n, "rgb": Marshalls.raw_to_base64(all.get_region(Rect2i(0, 0, n * 6, n * done.size())).get_data())})
func _thumb(d):
	thumb = true; cam.cull_mask = 1; get_viewport().disable_3d = false; cam.projection = Camera3D.PROJECTION_PERSPECTIVE; aura.put(null, Transform3D.IDENTITY, 1.0); env.background_color = Color("#a79f94") if defs[d.id].g == "Lamps" else Color("#f3f1ed"); sky.visible = false
	for e in SH: e.n.visible = false
	for u in items: items[u].n.queue_free()
	items = {}; var it = _new(d.id, defs[d.id].get("t0")); await get_tree().process_frame
	while not assets.has(d.id): await get_tree().process_frame
	it.n.position = Vector3(0, 0.9, 0)
	if HANG.has(d.id): it.tip = _hang(it)[0]; _place(it)
	if it.has("sh"): it.sh.visible = false
	var big = Vector3(defs[d.id].s[0], defs[d.id].s[1], defs[d.id].s[2]).length()
	if big > 2.4: it.n.basis = it.n.basis.scaled(Vector3.ONE * 1.5 / big); it.eb = null; it.n.position.y = 1.2   # small enough for the room it is pictured in
	var e = ext(it); var c = it.n.position + e.get_center(); var r = e.size.length() / 2.0; cam.fov = 24.0; var dir = Vector3(0.45, 0.32, 1.0) if it.k != "w" else Vector3(0.3, 0.08, 1.0)
	if it.k == "c" and e.size.y < 0.18: dir.y = -0.7   # flat pieces on the ceiling are seen from below
	elif e.size.y < 0.06: dir.y = 0.9
	cam.position = c + dir.normalized() * r / sin(deg_to_rad(12.0)) * (1.05 if e.size.y > maxf(e.size.x, e.size.z) * 1.4 else 0.95); cam.near = maxf(0.01, r); cam.look_at(c); svp.render_target_update_mode = SubViewport.UPDATE_ONCE
	for i in 3: await get_tree().process_frame
	emit("thumbok", {"id": d.id})
func _cost():   # for the tests: what weighs most
	var T = []; var tot = 0.0
	for k in tex: for q in tex[k]: var i = tex[k][q].get_image(); var mb = i.get_data_size() / 1048576.0; tot += mb; T.append([k + "." + q, i.get_width(), i.get_height(), mb])
	var O = {}
	for u in items:
		var it = items[u]
		if not it.has("mi") or not assets.has(it.id): continue
		var a = assets[it.id]; var e = O.get(it.id, [0, 0, a.fc[-1], a.mats.size(), 0]); e[0] += 1; e[1] += int(it.get("see", true)); e[4] = int(it.has("sh")); O[it.id] = e
	var S2 = []
	for e in SH: S2.append([e.m, e.r, e.n.mesh.surface_get_array_index_len(0) / 3, int(e.n.visible)])
	return {"tex": T, "tot": tot, "items": O, "shell": S2, "mats": mcache.size(), "allm": allm.size(), "hood": hood.groups_info() if hood else null, "smap": [svp.size.x, lsv.size()]}
func _debug():
	var o = []
	for u in items: var p = cam.unproject_position(items[u].n.position + ext(items[u]).get_center()) / px; o.append({"u": u, "id": items[u].id, "r": items[u].r, "x": p.x, "y": p.y, "pos": [items[u].n.position.x, items[u].n.position.y, items[u].n.position.z], "p": items[u].p, "wl": items[u].wl, "lo": items[u].get("lo", false), "yaw": items[u].yaw, "up": [items[u].n.basis.y.x, items[u].n.basis.y.y, items[u].n.basis.y.z], "low": items[u].n.position.y + ext(items[u]).position.y})
	return {"items": o, "sel": sel, "fps": Engine.get_frames_per_second(), "scale": scale3, "need": need.size(), "lit": lit_n, "st": st, "cur": cur, "mode": vm, "eye": [cam.position.x, cam.position.y, cam.position.z], "in": inside, "view": [yaw, pitch, dist, tgt.x, tgt.y, tgt.z]}

# ---------- light: time of day, lamps
func _light():
	var t = clampf(day.t, 0.0, 1.0); var i = 0
	while i < DAY.size() - 2 and t > DAY[i + 1][0]: i += 1
	var a = DAY[i]; var b = DAY[i + 1]; var f = clampf((t - a[0]) / (b[0] - a[0]), 0.0, 1.0); var v = []
	for k in 8: v.append(lerp(a[k], b[k], f))
	var el = deg_to_rad(v[5]); var az = deg_to_rad(v[6]); var sd = Vector3(-sin(az) * cos(el), sin(el), -cos(az) * cos(el)); sund = sd; _sunfit()
	var ex = pow(2.0, day.b * 1.3)
	_push({"sund": sd, "sunc": Vector3(R.sunc[0], R.sunc[1], R.sunc[2]) * v[2] * (WX.sun() if WX else 1.0), "dayc": v[1] * (WX.shade() if WX else Vector3.ONE), "expo": 0.43 * v[7] * ex, "wb": Vector3(1.0 + 0.16 * day.w, 1.0 + 0.01 * day.w, 1.0 - 0.26 * day.w)})
	if hood and hood.up: hood._light(day); RenderingServer.global_shader_parameter_set("d_bg", Vector3(0.914, 0.902, 0.882) * pow(clampf(v[1].x, 0.12, 1.0), 0.6))
	var g = clampf(v[1].x, 0.12, 1.0); var km = sky.material_override; km.set_shader_parameter("skc", v[3] * pow(ex, 0.6)); km.set_shader_parameter("hzc", v[4]); km.set_shader_parameter("nt", clampf((0.32 - v[1].x) / 0.2, 0.0, 1.0)); km.set_shader_parameter("bgc", Vector3(0.914, 0.902, 0.882) * pow(g, 0.6)); env.background_color = Color(0.914, 0.902, 0.882) * pow(g, 0.6)
	sm_dirty = 3; wake = 30
var sund = Vector3.UP; var sunbig = false; var sunat = null   # sunat: where the sun's shadow picture is centred, in homes too big for one picture (null: the whole house fits)
func _sunfit():
	var c = HB.get_center(); if not tall: c.y = 1.2
	var one = RM.size() == 1; var far = 20.0 if one else 44.0 if tall else 32.0
	scam.look_at_from_position(c + sund * far * 0.5, c); ssz = 9.4; sunat = null; sunbig = false
	if not one:
		var ex2 = 0.0; var B = HB.grow(0.3)
		for k in 8: var q = scam.global_transform.affine_inverse() * B.get_endpoint(k); ex2 = maxf(ex2, maxf(absf(q.x), absf(q.y)))
		ssz = ex2 * 2.0
		if ssz > 56.0:   # a castle: fine shadows round the player, moved along as they go
			sunbig = true; far = B.size.length() + 4.0
			if vm in ["over", "ext"]: scam.look_at_from_position(c + sund * far * 0.5, c)
			else: sunat = Vector2(gt.x, gt.z); var w = Vector3(gt.x, c.y, gt.z); far += (w - c).length() * 2.0; ssz = minf(ssz, 84.0 if RM[cur].out != null else 48.0); scam.look_at_from_position(w + sund * far * 0.5, w)
	scam.size = ssz; scam.far = far; var fit = Transform3D(Basis(Vector3(1.0 / ssz, 0, 0), Vector3(0, -1.0 / ssz, 0), Vector3(0, 0, -1.0 / far)), Vector3(0.5, 0.5, 0))
	var sm = Projection(fit * scam.global_transform.affine_inverse())
	_push({"sunm": sm, "smk": Vector3(maxf(0.0024 * 9.4 / ssz, 0.8 / svp.size.x if ssz > 40.0 else 0.0), maxf(0.022 * (1.0 if one else 1.3), 1.7 * ssz / svp.size.x if ssz > 40.0 else 0.0) / far, 0)})
	for m in sunmats: m.set_shader_parameter("sunm", sm)
var inner = {}   # the light inside a refrigerator, an oven, a drinks machine: no switch, it is on while the thing stands open
func _lmp(id): return inner[id] if inner.has(id) else LAMPS[id]
func _push(d):
	for k in d: com[k] = d[k]
	for m in allm: for k in d: m.set_shader_parameter(k, d[k])
func _bulb(it):
	var l = _lmp(it.id)
	if l[0] != null: return l[0]
	var a = assets[it.id]
	if not a.has("bulb"): var i = a.mats.find("glow"); var bb = AABB(); var P = a.mesh.surface_get_arrays(i)[Mesh.ARRAY_VERTEX]; bb.position = P[0]; bb = _around(P); a.bulb = bb.get_center() - Vector3(0, bb.size.y * 0.5, 0)
	return a.bulb
func _around(P) -> AABB:
	var b = AABB(P[0], Vector3.ZERO)
	for v in P: b = b.expand(v)
	return b
var slants = []; var stroll = 0.0; var held = 0.0; var late = {}; var lsk = Vector4.ZERO; var lsk_to = Vector4.ZERO   # how strongly the shadows of the first four lamps show: they fade in and out
func _lamps(moved: bool):
	var L = []
	for u in items: if (items[u].on and LAMPS.has(items[u].id) or inner.has(items[u].id)) and items[u].has("mi") and not items[u].has("wait"): L.append(items[u])
	burn = fires.size() > 0 and L.any(func(a): return fires.has(a.id) and st[a.r] > 0)
	if L.is_empty() and lit_n == 0: return
	var all = L.duplicate(); var pr = func(a): return _lmp(a.id)[2] + (20.0 if a.r == cur else 10.0 if st[a.r] == 1 else 0.0)
	L.sort_custom(func(a, b): return pr.call(a) > pr.call(b) or (pr.call(a) == pr.call(b) and a.u < b.u)); var inl = L.filter(func(a): return inner.has(a.id) and not LAMPS.has(a.id) and a.r == cur).slice(0, 2); L = L.filter(func(a): return not inner.has(a.id) or LAMPS.has(a.id))
	var weak = L.filter(func(a): return _lmp(a.id)[2] < 0.15); var mine = L.filter(func(a): return a.r == cur and not a in weak); var seen = L.filter(func(a): return a.r != cur and st[a.r] == 1 and not a in weak); var far = L.filter(func(a): return a.r != cur and st[a.r] != 1 and not a in weak)   # up to five here, then the rooms seen from here get theirs, then the rest
	L = (mine.slice(0, 5) + seen.slice(0, 3) + mine.slice(5) + seen.slice(3) + weak + far).slice(0, 8 - inl.size()) + inl
	var hd = L.slice(0, 4); var o4 = [null, null, null, null]   # a lamp that already has its shadows keeps its place, and one that must give it up lets them fade first
	for i in 4:
		if lamp_at[i] == null: continue
		for a in L:
			if a.u != lamp_at[i][0]: continue
			if a in hd:
				o4[i] = a
				if not late.values().any(func(q): return q[0] == i): lsk_to[i] = 1.0
			elif lsk[i] > 0.0:
				o4[i] = a; lsk_to[i] = 0.0
	for a in hd: if not a in o4 and null in o4: o4[o4.find(null)] = a
	L = o4 + L.filter(func(a): return not a in o4); L = L.slice(0, 8)
	while L.size() and L[-1] == null: L.pop_back()
	lit_n = L.size(); var lk = L.map(func(a): return a.u if a != null else 0)
	if not moved and lk == lamp_key: return   # the same lamps, and nothing has moved
	lamp_key = lk; if hood and hood.yd and hood.own != "": hood.yd.lamps(true)   # the walls of its courts are lit out there
	for j in late: jobs.erase(j); lamp_at[late[j][0]] = null
	late = {}; var first = true
	for i in range(lit_n, 4): lamp_at[i] = null
	var pos = PackedVector4Array(); var col = PackedVector3Array(); var dir = PackedVector3Array(); var rt = PackedVector3Array(); var up = PackedVector3Array(); pos.resize(8); col.resize(8); dir.resize(8); rt.resize(4); up.resize(4); var amb = PackedVector3Array(); amb.resize(56); var rms = PackedInt32Array(); rms.resize(8); var o = {"ln": lit_n}
	if R.get("lift") != null: for c in R.lift.get("cells", []): amb[int(c)] = Vector3(1.0, 0.80, 0.60) * 0.8 * day.k   # an elevator has a light of its own
	for it in all:   # soft light that fills the room, with a little for the rooms next door
		var lv = _lcv(it); var c = (lv if lv != null else Vector3(1.0, 0.52, 0.2) if fires.has(it.id) else Vector3(1.0, 0.78, 0.56)) * _lmp(it.id)[2] * day.k * (0.07 if it in L else 0.2); amb[it.r] += c
		var nb = {}; for q in RM[it.r].dr: nb[q[4]] = 1   # once for each room next door, however many openings lead there
		for q in nb: amb[q] += c * 0.16
		for q in RM[it.r].wells: amb[q[5]] += c * 0.3
	for i in lit_n:
		if L[i] == null: rms[i] = -1; lamp_at[i] = null; continue
		var it = L[i]; var l = _lmp(it.id); var p = it.n.global_transform * _bulb(it); var dd = (it.n.global_basis * (l[3] if l.size() > 3 else Vector3.DOWN)).normalized(); var small = l[2] < 0.3
		var lv = _lcv(it); var c = (lv if lv != null else Vector3(1.0, 0.52, 0.2) if small else Vector3(1.0, 0.78, 0.56)) * l[2] * day.k * 1.55; if fires.has(it.id): c = Vector3(1.0, 0.56, 0.24) * l[2] * day.k * 1.75
		pos[i] = Vector4(p.x, p.y, p.z, -1.0 if fires.has(it.id) else l[1]); col[i] = c; dir[i] = dd; rms[i] = it.r
		if i > 3: continue
		if lamp_at[i] == null or lamp_at[i][0] != it.u: lsk[i] = 0.0
		if small: o["ls%d" % i] = null; lamp_at[i] = [it.u, p, dd]; lsk_to[i] = 1.0; continue
		if lsv.size() <= i:
			var vp = SubViewport.new(); vp.size = Vector2i(768, 768); vp.mesh_lod_threshold = 3.0; vp.render_target_update_mode = SubViewport.UPDATE_DISABLED; add_child(vp); var lc = Camera3D.new(); lc.fov = 130; lc.near = 0.02; lc.far = 8.0; lc.cull_mask = 8; lc.environment = white_env; vp.add_child(lc); lsv.append([vp, lc])
		var q = lsv[i]; q[1].look_at_from_position(p, p + dd, Vector3.FORWARD if absf(dd.y) > 0.9 else Vector3.UP); rt[i] = q[1].global_basis.x; up[i] = q[1].global_basis.y; var at = [it.u, p, dd]
		if moved and lamp_at[i] == at: jobs.append(q[0])   # the same lamp in the same place can wait its turn
		elif lamp_at[i] == at: pass   # nothing about it has changed
		elif first or (lamp_at[i] != null and lamp_at[i][0] == it.u): q[0].render_target_update_mode = SubViewport.UPDATE_ONCE; first = false; lsk_to[i] = 1.0
		else: jobs.append(q[0]); late[q[0]] = [i]; lsk_to[i] = 0.0   # lamps of a room just entered get their shadows one a picture
		lamp_at[i] = at; o["ls%d" % i] = q[0].get_texture()
	RenderingServer.global_shader_parameter_set("d_lsk", lsk); o.merge({"lpos": pos, "lcol": col, "ldir": dir, "lrt": rt, "lup": up, "rla": amb, "lrm": rms}); _push(o)
var dark = false; var put_out = {}; var at_r = -1   # after sunset; the lamps the player has put out by hand; the room the lamps were last chosen for
func _lamp(d):   # one switch, or all of them
	for u in items:
		var it = items[u]
		if u == sel and wat.W.has(it.id) and not LAMPS.has(it.id) and not d.has("all"): _tap_on(it); continue
		if not LAMPS.has(it.id) or (not d.has("all") and u != sel): continue   # a switch works in a locked room too
		_put(it, bool(d.all) if d.has("all") else not it.on, true)
	sm_dirty = 3; _changed()
	if items.has(sel): _select(sel)
func _tap_on(it):   # the water runs, or stops
	it.on = not it.on; it.lv = it.get("lv", 0.0); if assets.has(it.id): _dress(it)
	emit("tapped", {"on": wat.runs(it.id, it.on), "k": int(wat.W[it.id].k)}); if not looking: _changed()
func _self(it) -> bool:   # comes on by itself and obeys the wall switch: every lamp, candle chandeliers and sconces too, but no fireplace, stove or loose candle
	return LAMPS.has(it.id) and (not fires.has(it.id) or it.k == "c" or it.k == "w" and int(fires[it.id][0]) == 1)
func _room_lamps(r: int):   # the switch on the wall
	var L = items.keys().filter(func(u): return items[u].r == r and _self(items[u])); var on = not L.any(func(u): return items[u].on)
	for u in L: _put(items[u], on, true)
	if L.size():
		sm_dirty = 3
		if not looking: _changed()
	emit("switch", {"r": r, "on": on, "n": L.size()})
func _put(it, on: bool, hand: bool):
	if hand and _self(it):
		if on: put_out.erase(it.u)
		else: put_out[it.u] = true
		emit("putout", {"u": put_out.keys()})
	if it.on == on: return
	it.on = on; if assets.has(it.id): _dress(it)
func _dusk(d):   # after sunset the lamps are lit, but for those the player has put out
	put_out = {}; at_r = -1; dark = bool(d.dark)
	for u in d.get("out", []): put_out[int(u)] = true
	if dark: _evening()
func _evening():
	var n = 0
	for u in items: var it = items[u]; if not it.on and not put_out.has(u) and _self(it): _put(it, true, false); n += 1
	if n: sm_dirty = 3; _changed(true)
func _enter(r: int):   # into a room: the lamps there come first, and where no daylight reaches somebody has left a light on
	at_r = r; lamp_dirty = true; lamp_key = null
	if RM[r].out != null or winr.has(r) and not dark: return
	var L = items.values().filter(func(it): return it.r == r and _self(it)); if L.any(func(it): return it.on): return
	L = L.filter(func(it): return not put_out.has(it.u)); if L.is_empty(): return
	for it in L: _put(it, true, false)
	sm_dirty = 3; _changed(true)
func _blobs():   # soft shadow under anything that lies tilted
	for u in items:
		var it = items[u]
		if it.has("sh2") and it.sh2.visible: var e = ext(it); var hung = _peg_of(it) != null; it.sh2.global_transform = Transform3D(Basis.from_scale(Vector3(e.size.x * 1.25, 1, e.size.z * 1.25) if not hung else Vector3(0.001, 1, 0.001)), it.n.position + Vector3(e.get_center().x, e.position.y + 0.005, e.get_center().z))

# ---------- mirrors: for each one, a camera stands where your reflected eye would be and looks out through the glass
func _glass(it, a):
	if not a.has("gl"):
		var A = a.mesh.surface_get_arrays(a.mats.find("mirror")); var P = A[Mesh.ARRAY_VERTEX]; var N = A[Mesh.ARRAY_NORMAL]; var src = A[Mesh.ARRAY_INDEX]; a.gl = []
		for n0 in MIRRORS[it.id]:
			var I = PackedInt32Array(); var up = (Vector3.UP - n0 * n0.y).normalized(); var r = n0.cross(up); var lo = Vector2(9, 9); var hi = -lo; var top = -9.0
			for k in range(0, src.size(), 3): if N[src[k]].dot(n0) > 0.99 and N[src[k + 1]].dot(n0) > 0.99 and N[src[k + 2]].dot(n0) > 0.99: top = maxf(top, P[src[k]].dot(n0))
			for k in range(0, src.size(), 3):
				if N[src[k]].dot(n0) < 0.99 or P[src[k]].dot(n0) < top - 0.004: continue
				for j in 3: var v = P[src[k + j]]; I.append(src[k + j]); lo = lo.min(Vector2(v.dot(r), v.dot(up))); hi = hi.max(Vector2(v.dot(r), v.dot(up)))
			if I.is_empty(): continue
			var mm = ArrayMesh.new(); mm.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, _arr(P, N, I)); var c = (lo + hi) / 2.0; a.gl.append({"mm": mm, "mc": r * c.x + up * c.y + n0 * top, "mr": r, "mup": up, "mn": n0, "ms": hi - lo})
	it.gl = []
	for q in a.gl:
		var vp = SubViewport.new(); vp.size = Vector2i(256, 256); vp.msaa_3d = Viewport.MSAA_2X if px > 1.5 else Viewport.MSAA_4X; vp.render_target_update_mode = SubViewport.UPDATE_DISABLED; it.n.add_child(vp); var c2 = Camera3D.new(); c2.cull_mask = 17 | 128; vp.add_child(c2)
		var mg = MeshInstance3D.new(); mg.mesh = q.mm; mg.layers = 4; var m = ShaderMaterial.new(); m.shader = load("res://mirror.gdshader"); m.set_shader_parameter("mt", vp.get_texture()); mg.material_override = m; it.n.add_child(mg); it.gl.append({"mg": mg, "mv": vp, "cam": c2, "a": q, "n": it.n, "eo": Vector3.INF, "t": 0})
var mir_at = 0
var mir_in = false; var mir_no = 0
func _mirrors() -> int:   # one looking glass a picture, whichever has aged the most: each is a second look at the whole room. Says how many are in view
	var eye = cam.global_position; var vs = get_viewport().get_visible_rect().size; var L = []; var G = []
	for u in items: if items[u].has("gl"): for g in items[u].gl: if g.mg.layers != 0: G.append(g)
	for g in G:
		var a = g.a; var T = g.n.global_transform; var c = T * a.mc; var n = T.basis * a.mn; var up = T.basis * a.mup; var r = T.basis * a.mr; var d = (eye - c).dot(n)
		if d < 0.01: continue
		var seen = false
		for q in [Vector2.ZERO, Vector2(-0.5, -0.5), Vector2(0.5, -0.5), Vector2(-0.5, 0.5), Vector2(0.5, 0.5)]: seen = seen or cam.is_position_in_frustum(c + r * a.ms.x * q.x + up * a.ms.y * q.y)
		if not seen:   # close up none of those five may be in view: try the glass all over
			var fw = -cam.global_basis.z; var o = eye - c; var fd = -fw.dot(n)
			for p in [o, o + fw * (d / fd) if fd > 0.05 else o] + range(35).map(func(i): return r * a.ms.x * ((i % 5) / 4.0 - 0.5) + up * a.ms.y * ((i / 5) / 6.0 - 0.5)):
				if cam.is_position_in_frustum(c + r * clampf(p.dot(r), -a.ms.x * 0.5, a.ms.x * 0.5) + up * clampf(p.dot(up), -a.ms.y * 0.5, a.ms.y * 0.5)): seen = true; break
		if seen: L.append([g, a, c, n, up, r, d, eye])
	if L.is_empty(): return 0
	var n0 = L.size(); mir_in = false   # a glass that faces another one: it is pictured as the first one sees it, and each shows the other's last picture, so the two go on into the distance
	for k in n0:
		var z = L[k]; var e1 = eye - z[3] * z[6] * 2.0
		for g in G:
			if is_same(g, z[0]): continue
			var a = g.a; var T = g.n.global_transform; var c = T * a.mc; var n = T.basis * a.mn
			if n.dot(z[3]) > -0.5 or (c - z[2]).dot(z[3]) < 0.05 or (z[2] - c).dot(n) < 0.05 or (c - z[2]).length() > 7.0: continue
			var t = z[6] / maxf((c - e1).dot(z[3]), 0.01); var h = e1 + (c - e1) * t - z[2]; var o = a.ms * t * 0.5   # where it stands in the first glass
			if absf(h.dot(z[5])) > z[1].ms.x * 0.5 + o.x or absf(h.dot(z[4])) > z[1].ms.y * 0.5 + o.y: continue
			mir_in = true
			if L.any(func(q): return is_same(q[0], g)): continue
			L.append([g, a, c, n, T.basis * a.mup, T.basis * a.mr, (e1 - c).dot(n), e1])
	mir_no += 1; var z = L[0]; var worst = -1.0
	for q in L:   # how far off its picture has become, for where the eye is now
		var off = mir_no - q[0].t + 40.0 * minf(q[7].distance_to(q[0].eo), 9.0) / maxf((q[7] - q[2]).length(), 0.2)
		if off > worst: worst = off; z = q
	var g = z[0]; var a = z[1]; var c = z[2]; var n = z[3]; var up = z[4]; var r = z[5]; var d = z[6]; eye = z[7]; g.t = mir_no; g.eo = eye
	var far = maxf((eye - c).length() - 0.3 * a.ms.length(), 0.15); var want = maxf(a.ms.x, a.ms.y) / far / (2.0 * tan(deg_to_rad(cam.fov * 0.5))) * vs.y * (fine if crisp else scale3); var px2 = 1536
	for q in [256, 384, 512, 768, 1024]: if want <= q: px2 = q; break
	var k = px2 / maxf(a.ms.x, a.ms.y); var sz = Vector2i(maxi(int(a.ms.x * k), 8), maxi(int(a.ms.y * k), 8))
	if g.mv.size != sz: g.mv.size = sz
	var h = a.ms.y; var w = h * sz.x / float(sz.y); var e2 = eye - n * d * 2.0; g.cam.global_transform = Transform3D(Basis(r, up, -n), e2); g.cam.set_frustum(h, Vector2((c - e2).dot(r), (c - e2).dot(up)), d, 80.0); g.mv.render_target_update_mode = SubViewport.UPDATE_ONCE; g.mg.layers |= 128
	var m = g.mg.material_override; m.set_shader_parameter("mo", c - r * w * 0.5 + up * h * 0.5); m.set_shader_parameter("mu", r / w); m.set_shader_parameter("mv", -up / h); m.set_shader_parameter("eo", eye); m.set_shader_parameter("mn", n); m.set_shader_parameter("ms", minf(a.ms.x, a.ms.y))
	return L.size()

# ---------- pegs: things turn themselves to hang properly
var HANG = {}
var HATS = {}      # hats: [height and depth of the spot a peg holds, inside top of the crown]
var STANDS = {}    # things a hat sits on
var RAILS = ["rail", "wardr", "wardr_o", "closet"]
var PEGS = {"wardr": [[Vector3(-0.4, 1.79, 0), Vector3(-0.27, 1.79, 0), Vector3(-0.14, 1.79, 0), Vector3(0, 1.79, 0), Vector3(0.13, 1.79, 0), Vector3(0.26, 1.79, 0), Vector3(0.39, 1.79, 0)], -9.0], "wardr_o": [[Vector3(-0.4, 1.79, 0), Vector3(-0.27, 1.79, 0), Vector3(-0.14, 1.79, 0), Vector3(0, 1.79, 0), Vector3(0.13, 1.79, 0), Vector3(0.26, 1.79, 0), Vector3(0.39, 1.79, 0)], -9.0],
	"closet": [[Vector3(-0.78, 1.71, 0), Vector3(-0.67, 1.71, 0), Vector3(-0.56, 1.71, 0), Vector3(-0.45, 1.71, 0), Vector3(-0.36, 1.71, 0), Vector3(0.36, 1.71, 0), Vector3(0.45, 1.71, 0), Vector3(0.56, 1.71, 0), Vector3(0.67, 1.71, 0), Vector3(0.78, 1.71, 0)], -9.0], "hook": [[Vector3(0, 0.006, 0.04)], 0.0], "hooks": [[Vector3(-0.28, 0.006, 0.058), Vector3(-0.14, 0.006, 0.058), Vector3(0, 0.006, 0.058), Vector3(0.14, 0.006, 0.058), Vector3(0.28, 0.006, 0.058)], 0.018],
	"peg": [[Vector3(-0.35, 0.156, 0.062), Vector3(-0.25, 0.156, 0.062), Vector3(-0.15, 0.156, 0.062), Vector3(0.25, 0.156, 0.062), Vector3(0.35, 0.156, 0.062)], 0.022],
	"halltr": [[Vector3(-0.36, 1.586, -0.15), Vector3(-0.18, 1.586, -0.15), Vector3(0, 1.586, -0.15), Vector3(0.18, 1.586, -0.15), Vector3(0.36, 1.586, -0.15)], -0.188],
	"rail": [[Vector3(-0.465, 1.565, 0), Vector3(-0.335, 1.565, 0), Vector3(-0.205, 1.565, 0), Vector3(-0.075, 1.565, 0), Vector3(0.055, 1.565, 0), Vector3(0.185, 1.565, 0), Vector3(0.315, 1.565, 0), Vector3(0.445, 1.565, 0)], -9.0]}
func _strap(it, s: Vector3):   # hang by the far end of a strap that lies in direction s
	var e = -s
	for v in assets[it.id].hull: if v.dot(s) > e.dot(s): e = v
	return [Basis(Vector3.UP, Vector3.BACK, Vector3.RIGHT) * Basis(s, Vector3.UP, s.cross(Vector3.UP)).inverse(), e - s * 0.007]
func _hang(it, host = null):   # [how it is turned against the wall, the spot on it that rests on the peg]
	var flat = Basis(Vector3.RIGHT, PI / 2)
	if HANG.has(it.id): return [flat, HANG[it.id]]
	if HATS.has(it.id): var h = HATS[it.id]; return [Basis.IDENTITY, Vector3(0, h.z, 0)] if host != null and STANDS.has(host.id) else [flat, Vector3(0, h.x, h.y)]
	match it.id:
		"hat": return [flat, Vector3(0, 0.035, -0.078)]
		"tote": return [Basis.IDENTITY, Vector3(0, 0.592, 0)]
		"coat": return [Basis.IDENTITY, Vector3(0, 0.47, 0.035)]
		"dress": return [Basis.IDENTITY, Vector3(0, assets[it.id].lo.y + assets[it.id].sp.y - 0.008, assets[it.id].lo.z + 0.045)]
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
	var host = items[it.p]; var s = _hang(it, host)[1]; var n = host.n.global_basis.z; var g = it.n.transform * s
	for q in PEGS[host.id][0]:
		var w = host.n.global_transform * q; var d = g - w; d -= n * d.dot(n)
		if d.length() < 0.03: return [w, s, host]
	return null
func _off_wall(it, host):   # sit in front of the board, not inside it
	var n = host.n.global_basis.z; var back = 1e6; var b = it.n.basis
	for v in assets[it.id].hull: back = minf(back, (it.n.position + b * v - host.n.global_position).dot(n))
	it.n.position += n * clampf(PEGS[host.id][1] + 0.002 - back, 0.0, 0.055)
func _to_peg(it, sp, skip) -> bool:
	var fo = "htee" if it.id == "tee" or it.id.begins_with("tees-") else ""
	if not (it.k in "fh" or it.id in ["coat", "dress"]) or not assets.has(it.id) or (it.k == "f" and not defs[it.id].g in ["Stuff", "Soft things", "Organizers", "Little things", "Plants", "Food", "Dishes", "Kids", "Bathroom", "Music"]): return false
	var z = assets[it.id].sp; var mn = minf(z.x, minf(z.y, z.z))
	if it.k == "f" and (maxf(z.x, maxf(z.y, z.z)) > 0.7 or mn > 0.3): return false
	var best = 0.13; var pick = []
	for s in [sp, finger]:
		var r = ray(s); var h = null; var looked = false
		for u in items:
			var host = items[u]
			if not PEGS.has(host.id) or u in skip or not host.has("mi") or host.mi.layers != 1: continue
			var rail = host.id in RAILS; var n = host.n.global_basis.z
			if (rail and not it.id in ["coat", "tote", "dress"] and not HANG.has(it.id) and fo == "") or (not rail and not STANDS.has(host.id) and (n.dot(r[1]) > -0.05 or absf(n.y) > 0.6)): continue
			for q in PEGS[host.id][0]:
				var g = host.n.global_transform * q; var t = (g - r[0]).dot(r[1]); var d = (g - r[0] - r[1] * t).length()
				if t < 0.0 or d >= best or (STANDS.has(host.id) and not HATS.has(it.id)): continue
				if not looked: looked = true; h = _hit(r[0], r[1], skip)
				if h != null and h.t < t - 0.4 and h.u != u: continue
				var taken = false
				for o in items: if items[o].p == u and o != it.u: var po = _peg_of(items[o]); taken = taken or (po != null and po[0].distance_to(g) < 0.02)
				if not taken: best = d; pick = [host, g]
	if pick.is_empty(): return false
	if fo != "" and pick[0].id in RAILS: it.fold = it.id; it.k = "h"; _swap_to(it, fo)   # a folded shirt goes onto a hanger
	if _peg_of(it) == null and not it.has("pre"): it.pre = [it.tip, it.yaw]
	var host = pick[0]; var H = _hang(it, host); var b = host.n.global_basis * (Basis(Vector3.UP, PI / 2) if host.id in RAILS else Basis.IDENTITY) * H[0]
	it.p = host.u; it.r = host.r; it.wl = host.wl; it.yaw = host.yaw; it.tip = (Basis(Vector3.UP, it.yaw).inverse() * b).orthonormalized(); _place(it); it.n.position = pick[1] - it.n.basis * H[1]; _off_wall(it, host); return true

# ---------- paint: any finish on any surface
func _paint(sp):
	var ry = ray(sp); var w = _walls(ry[0], ry[1]); var h = _hit(ry[0], ry[1], [], w.get("t", 60.0) + 0.01); var f = [brush.f, brush.get("c")]
	if h != null or not w.has("miss"): if _lk(items[h.u].r if h != null else w.r): return
	if h != null:
		var it = items[h.u]; var a = assets[it.id]; var i = 0
		while i < a.fc.size() - 1 and h.f >= a.fc[i]: i += 1
		var nm = a.mats[i]; if nm == "title": nm = "leather" if "leather" in a.mats else "card"   # painting a title paints the book
		if nm == "mirror" or (mats.has(nm) and mats[nm].has("glass")): emit("painted", {"no": "glass"}); return
		var own = nm.begins_with("@")
		if own: f = ["tint", "=" + str(brush.get("c") if brush.get("c") != null else brush.a).trim_prefix("=")]
		for u in items:
			var o = items[u]
			if u != it.u and not (brush.all and o.r == it.r and defs[o.id].g == defs[it.id].g and assets.has(o.id) and nm in assets[o.id].mats and not own): continue
			o.f[nm] = f.duplicate(); _dress(o)
		emit("painted", {"photo": own})
	elif not w.has("miss"):
		for k in range(4) if brush.all and w.w < 4 else [w.w]: 
			if not _side(w.r, k): continue
			surf[_key(w.r, k)] = f.duplicate(); pp.erase(_key(w.r, k))
		_shell_look(); _murals(); emit("painted", {})
	else: return
	sm_dirty = 2; _changed()

# ---------- brushwork: strokes are kept in half centimeters on the wall and drawn into a picture laid over its finish
func _face(k):
	for e in SH: if e.m == "plane" and e.w < 8 and not (R.get("ext", false) and RM[e.r].out != null and e.w < 4) and _key(e.r, e.w) == k: return e
	return null
func _board(k):
	if pb.has(k): return pb[k]
	var e = _face(k)
	if e == null: return null
	var m = e.n.material_override; var z = m.get_shader_parameter("sz"); var s = minf(180.0, 2048.0 / maxf(z.x, z.y)); var vp = SubViewport.new(); vp.size = Vector2i(int(z.x * s), int(z.y * s)); vp.disable_3d = true; vp.transparent_bg = true; vp.render_target_clear_mode = SubViewport.CLEAR_MODE_ONCE; vp.render_target_update_mode = SubViewport.UPDATE_ONCE; add_child(vp)
	m.set_shader_parameter("pm", vp.get_texture()); pb[k] = {"vp": vp, "s": s * 0.005, "m": m, "had": ""}; return pb[k]
func _murals():   # redraw whatever differs from what is on the walls
	for k in pb.keys() + pp.keys():
		if not pb.has(k) and _board(k) == null: continue
		var b = pb[k]; var l = pp.get(k, []); var now = JSON.stringify(l) if l.size() else ""
		if b.had == now: continue
		b.had = now; b.m.set_shader_parameter("pon", l.size() > 0); b.vp.render_target_clear_mode = SubViewport.CLEAR_MODE_ONCE; b.vp.render_target_update_mode = SubViewport.UPDATE_ONCE
		for t in l: _ink(b, t, 0, false)
		wake = 30; mir_n = 3
func _dab(k) -> Texture2D:
	if dab.has(k): return dab[k]
	var im = Image.create_empty(64, 64, false, Image.FORMAT_RGBA8); var g = RandomNumberGenerator.new(); g.seed = 5; var row = []; var col = []
	for i in 64: row.append(g.randf()); col.append(g.randf())
	for y in 64: for x in 64:
		var u = (x - 31.5) / 32.0; var v = (y - 31.5) / 32.0; var a = 0.0
		match k:
			"b": var ed = 0.86 + 0.13 * (row[y] - 0.5) * 2.0; a = clampf((ed - Vector2(u, v).length()) * 14.0, 0.0, 1.0) * (0.8 + 0.2 * row[(y * 3) % 64])
			"r": a = clampf((0.95 + 0.04 * (col[x] - 0.5) - absf(v)) * 24.0, 0.0, 1.0) * clampf((0.95 - absf(u)) * 6.0, 0.0, 1.0)
			"s": a = 0.16 * exp(-(u * u + v * v) * 4.5) * (1.0 if u * u + v * v < 0.96 else 0.0)
			_: a = clampf((0.94 - Vector2(u, v).length()) * 16.0, 0.0, 1.0)
		im.set_pixel(x, y, Color(1, 1, 1, a) if k != "e" else Color(1 - a, 1 - a, 1 - a, 1 - a))
	im.generate_mipmaps(); dab[k] = ImageTexture.create_from_image(im); return dab[k]
func _ink(b, t, from, more = true):   # t: [tool, color, width, [x, y, x, y ...]]; draws the part from this point on
	var P = t[3]; var n = P.size() / 2; var s = b.s; var w = float(t[2]) * s; var kd = t[0]; var tx = _dab(kd); var c = Color.WHITE if kd == "e" else Color(t[1]); var nd = Node2D.new(); nd.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
	if kd == "e": var cm = CanvasItemMaterial.new(); cm.blend_mode = CanvasItemMaterial.BLEND_MODE_MUL; nd.material = cm
	var gap = maxf(w * (0.09 if kd != "r" else 0.07), 0.8); var sx = 0.24 if kd == "r" else 1.0; var D = []
	for i in range(maxi(from, 0), n):
		var q = Vector2(P[i * 2], P[i * 2 + 1]) * s
		if i == 0:
			var a0 = (Vector2(P[2], P[3]) * s - q).angle() if n > 1 else (PI / 2 if kd == "r" else 0.0); D.append([q, a0])
			if n == 1 and kd == "s": for z in 5: D.append([q, a0])
			continue
		var o = Vector2(P[i * 2 - 2], P[i * 2 - 1]) * s; var l = o.distance_to(q); var a = (q - o).angle(); var m = maxi(1, int(ceil(l / gap)))
		for j in m: D.append([o.lerp(q, float(j + 1) / m), a])
	nd.draw.connect(func():
		for e in D: nd.draw_set_transform(e[0], e[1], Vector2(sx, 1.0)); nd.draw_texture_rect(tx, Rect2(-w * 0.5, -w * 0.5, w, w), false, c))
	b.vp.add_child(nd); b.vp.render_target_update_mode = SubViewport.UPDATE_ONCE; b.m.set_shader_parameter("pon", true); wake = 30; mir_n = 3; _wipe(nd)
func _wipe(nd):   # once it is in the picture the stroke itself can go
	await RenderingServer.frame_post_draw
	nd.queue_free()
func _pen_at(sp) -> Variant:
	var ry = ray(sp); var w = _walls(ry[0], ry[1])
	if w.has("miss"): return null
	var k = _key(w.r, w.w); if k.begins_with("ext"): return null
	var e = _face(k)
	if e == null: return null
	var m = e.n.material_override; var d = w.p - m.get_shader_parameter("o"); if w.has("l"): return {"k": k, "r": w.r, "q": Vector2(w.l, -d.y) * 200.0}
	return {"k": k, "r": w.r, "q": Vector2(d.dot(m.get_shader_parameter("ua")), d.dot(m.get_shader_parameter("va"))) * 200.0}
func _pen_down(sp) -> bool:
	var a = _pen_at(sp)
	if a == null: return false
	if RM[a.r].id in lock: _lk(a.r); return false
	_pen_start(a); return true
func _pen_start(a):
	var t = [pen.k, pen.c, int(pen.w), [roundi(a.q.x), roundi(a.q.y)]]; stroke = {"k": a.k, "t": t, "o": a.q, "ax": -1, "r": a.r}
	if not pp.has(a.k): pp[a.k] = []
	pp[a.k].append(t); emit("brushing", {"on": 1})
func _pen_move(sp):
	var a = _pen_at(sp)
	if stroke == null: return
	if a == null or a.r != stroke.r: stroke.off = true; return   # through a doorway or a window: the brush is off the wall
	if a.k != stroke.k or stroke.has("off"): _pen_done(); _pen_start(a); return
	var q = a.q; var P = stroke.t[3]; var last = Vector2(P[-2], P[-1])
	if pen.get("s", false):   # keep it level or upright
		if stroke.ax < 0:
			if q.distance_to(stroke.o) < 10.0: return
			stroke.ax = 0 if absf(q.x - stroke.o.x) > absf(q.y - stroke.o.y) else 1
		if stroke.ax == 0: q.y = stroke.o.y
		else: q.x = stroke.o.x
	if q.distance_to(last) < maxf(2.0, stroke.t[2] * 0.12): return
	P.append(roundi(q.x)); P.append(roundi(q.y)); var i = P.size() / 2 - 1; _ink(_board(stroke.k), stroke.t, 0 if i == 1 else i)
func _pen_done():
	if stroke.t[3].size() == 2: _ink(_board(stroke.k), stroke.t, 0)
	pb[stroke.k].had = JSON.stringify(pp[stroke.k]); stroke = null
func _pen_up(cancel):
	if stroke == null: return
	emit("brushing", {"on": 0})
	if cancel and stroke.t[3].size() < 12:   # a second finger came down: that was a pinch, not a stroke
		var k = stroke.k; pp[k].pop_back(); _board(k).had = "-"; stroke = null
		if pp[k].is_empty(): pp.erase(k)
		_murals(); return
	_pen_done(); _changed()

# ---------- cupboards, drawers and doors that open
func _opens(it) -> bool:   # does it have doors, drawers or a lid
	return it.k != "d" and not CURT.has(it.id) and (it.id.ends_with("_o") or _known(it.id + "_o"))
func _open(what = null):
	var it = what if what != null else items.get(sel)
	if it == null: return
	if CURT.has(it.id): _curtain(it); return
	if _gar(it): it.rs = true; auto.erase(it.u); _roll(it, not (it.id.ends_with("_o") or it.get("rd", 0.0) > 0.0)); return
	var was = it.id.ends_with("_o"); var id = it.id.trim_suffix("_o"); var nx = id if was else id + "_o"
	if not _known(nx): return
	if it.k == "d" and not was: _swing(it)
	if assets.has(it.id) and assets[it.id].has("pull"):
		var inv = it.n.global_transform.affine_inverse()
		for u in items.keys():
			if items[u].p != it.u: continue
			var lp = inv * items[u].n.global_position
			for q in assets[it.id].pull:
				if lp.y >= q[0] and lp.y < q[1] and (was or lp.z < assets[id].lo.z + assets[id].sp.z):
					var mv = it.n.global_basis.z * q[2] * (-1.0 if was else 1.0)
					for k in [u] + kids(u): items[k].n.position += mv
					break
	if PULL.has(id):   # what is in a drawer comes out with it
		var inv = it.n.global_transform.affine_inverse()
		for u in items.keys():
			if items[u].p != it.u: continue
			var lp = inv * items[u].n.global_position
			for q in PULL[id]:
				if lp.y >= q[0] and lp.y < q[1] and absf(lp.x) >= q[3]:
					var mv = it.n.global_basis.z * q[2] * (-1.0 if was else 1.0)
					for k in [u] + kids(u): items[k].n.position += mv
					break
	it.id = nx; it.erase("eb")
	if assets.has(nx): _dress(it)
	else:
		if not need.has(nx): need[nx] = []; js_g.need(nx, true)
		need[nx].append(it.u)
	emit("opened", {"o": not was}); wake = 30
	if what == null: _select(it.u); _changed()

# ---------- rugs in other sizes, and dressing a room in one set of colors
func _known(id) -> bool:   # a piece from the menu, or one made to measure: its size is written in its name (see made.js)
	if defs.has(id): return true
	var q = str(id).trim_suffix("_o").split("~"); if q.size() != 2 or not defs.has(q[0]): return false
	var d = defs[q[0]].duplicate(true); d.id = id; d.erase("zs"); d.h = 1
	if q[1].begins_with("h"): d.s[1] = float(q[1].substr(1)) / 100.0
	else:
		var v = q[1].split("x"); if v.size() < 3: return false
		d.s = [float(v[0]) / 100.0, float(v[1]) / 100.0, float(v[2]) / 100.0]
	if d.s[0] < 0.01 or d.s[1] < 0.02 or d.s[2] < 0.01 or d.s[0] > 12.1 or d.s[1] > 9.1 or d.s[2] > 1.6: return false
	defs[id] = d; return true
func _span_fit(d):   # wall to wall, or floor to ceiling: how much room there is, and stand in the middle of it
	var it = items.get(sel); if it == null or RM[it.r].out != null and d.has("h"): return
	var r = RM[it.r]; var p = it.n.position; var e = ext(it)
	if d.has("h"): emit("fit", {"h": _lid(it, p) - p.y - 0.004}); return
	var ax = 0 if absf(cos(it.yaw)) > 0.7 else 2; var o = 2 - ax
	if it.k == "f" and _side(it.r, (0 if cos(it.yaw) > 0 else 2) if ax == 0 else (1 if sin(it.yaw) > 0 else 3)):   # with its back to the wall
		var bk = (cos(it.yaw) if ax == 0 else sin(it.yaw)) > 0; p[o] = r.lo[o] - e.position[o] + 0.002 if bk else r.hi[o] - e.end[o] - 0.002
	var c = p[ax] + e.get_center()[ax]; var a = r.lo[ax] + (0.004 if _side(it.r, 1 if ax == 0 else 0) else 0.18); var b = r.hi[ax] - (0.004 if _side(it.r, 3 if ax == 0 else 2) else 0.18)
	var o0 = p[o] + e.position[o]; var o1 = p[o] + e.end[o]; var y0 = p.y + e.position.y; var y1 = p.y + e.end.y; var S = []
	for q in r.dr:   # leave the doorways free: those in the wall behind it, and those in the walls it would run into
		if q.size() > 7 and q[7] > y1: continue
		var al = q[0] in [0, 2]
		if al == (ax == 0):
			if (o0 - r.lo[o] < 0.2 and q[0] in [0, 1]) or (r.hi[o] - o1 < 0.2 and q[0] in [2, 3]): S.append([q[1] - 0.09, q[2] + 0.09])
		elif q[1] < o1 and q[2] > o0: S.append([r.lo[ax], r.lo[ax] + 0.85] if q[0] in [0, 1] else [r.hi[ax] - 0.85, r.hi[ax]])
	for w in r.wells: if w[4] < r.lo.y + 0.1 and it.k == "f" and w[0 if o == 0 else 2] < o1 and w[1 if o == 0 else 3] > o0: S.append([w[0 if ax == 0 else 2], w[1 if ax == 0 else 3]])
	var skip = [it.u] + kids(it.u)
	for u in items:
		var i = items[u]; if i.r != it.r or u in skip or i.k == "c" or i.k == "d" or i.p in skip or not assets.has(i.id): continue
		var z = ext(i); var q = i.n.position; if z.size.y < 0.25 or q.y + z.position.y > y1 - 0.02 or q.y + z.end.y < y0 + 0.05 or q[o] + z.position[o] > o1 - 0.03 or q[o] + z.end[o] < o0 + 0.03: continue
		S.append([q[ax] + z.position[ax], q[ax] + z.end[ax]])
	for s in S:
		if (s[0] + s[1]) * 0.5 < c: a = maxf(a, s[1])
		else: b = minf(b, s[0])
	if b - a < 0.3: emit("nofit", {}); return
	var g = _grip(it); p[ax] = (a + b) * 0.5 - e.get_center()[ax]; it.n.position = p; _carry(it, g); emit("fit", {"w": minf(b - a - 0.006, 12.0)})
func _swap_to(it, nx):
	it.id = nx; it.erase("eb")
	if assets.has(nx): _dress(it)
	else:
		if not need.has(nx): need[nx] = []; js_g.need(nx)
		need[nx].append(it.u)
func _resize(id):
	var it = items.get(sel)
	if it == null or not _known(id) or it.id == id: return
	_swap_to(it, id)
	if "~" in id: for k in kids(it.u): items[k].settle = true   # what stood on it finds its shelf again
	if assets.has(id): _place(it)
	if PEGS.has(id): for k in kids(it.u): if items.has(k) and items[k].p == it.u and _peg_of(items[k]) == null: _fall(k)   # past the end of a shorter rod
	it.n.position = _clamp(it, it.n.position); _sel_box()
	_select(it.u); _changed()
func _scheme(d):   # c: {thing: color}, s: {surface: [finish, color]}
	for u in d.c:
		var it = items.get(int(u))
		if it == null or RM[it.r].id in lock: continue
		it.t = d.c[u]
		if assets.has(it.id): it.f.erase(_main(assets[it.id].mats, it.id)); _dress(it)
	for k in d.s: if not k.get_slice(".", 0) in lock: surf[k] = d.s[k]
	_shell_look(); sm_dirty = 3; _changed()
func _thin(v):   # for tests: the plainer street a slow device gets
	if v and hood: lite = true; hood.thin()
