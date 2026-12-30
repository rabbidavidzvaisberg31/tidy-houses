extends Node3D
# The builder's view: one room by itself, drawn in charcoal on white paper, with the pieces being fitted in their real colors.
var M; var on = false; var r = -1; var blue: ShaderMaterial; var paper: ShaderMaterial; var quad: MeshInstance3D; var was = {}; var bg: Color; var dims = []; var vp: SubViewport; var c2: Camera3D; var veil: ShaderMaterial
func setup(m):
	M = m; blue = ShaderMaterial.new(); blue.shader = load("res://blue.gdshader"); paper = blue.duplicate(); paper.set_shader_parameter("grid", 1.0); paper.set_shader_parameter("col", Vector3(0.94, 0.935, 0.92))
	quad = MeshInstance3D.new(); var q = QuadMesh.new(); q.size = Vector2.ONE; quad.mesh = q; quad.extra_cull_margin = 16384.0; quad.layers = 4; quad.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var lm = ShaderMaterial.new(); lm.shader = load("res://lines.gdshader"); lm.render_priority = 80; quad.material_override = lm; quad.visible = false; M.cam.add_child(quad); quad.position.z = -1.0
	vp = SubViewport.new(); vp.size = Vector2i(16, 16); vp.render_target_update_mode = SubViewport.UPDATE_DISABLED; vp.msaa_3d = Viewport.MSAA_DISABLED; add_child(vp); c2 = Camera3D.new(); c2.cull_mask = 65; var e2 = Environment.new(); e2.background_mode = Environment.BG_COLOR; e2.background_color = Color.BLACK; c2.environment = e2; vp.add_child(c2)
	veil = blue.duplicate(); veil.set_shader_parameter("mask", 0.0); lm.set_shader_parameter("dt", vp.get_texture())
func tick():   # the second camera goes where the first one goes
	if not on or M.wake <= 0: return
	var z = M.get_viewport().get_visible_rect().size * M.get_viewport().scaling_3d_scale; var q = Vector2i(maxi(int(z.x), 16), maxi(int(z.y), 16))
	if vp.size != q: vp.size = q
	var c = M.cam; c2.global_transform = c.global_transform; c2.projection = c.projection; c2.near = c.near; c2.far = c.far; c2.fov = c.fov; c2.size = c.size; c2.frustum_offset = c.frustum_offset; c2.keep_aspect = c.keep_aspect
	for it in M.items.values():
		if fitted(it.id) and it.has("mi") and is_instance_valid(it.mi) and it.mi.layers == 1: it.mi.layers = 4; it.ly = 4
	vp.render_target_update_mode = SubViewport.UPDATE_ONCE
func hold(p: Vector3) -> Vector3: var l = M.RM[r].lo; var h = M.RM[r].hi; return Vector3(clampf(p.x, l.x + 0.2, h.x - 0.2), p.y, clampf(p.z, l.z + 0.2, h.z - 0.2))
func far() -> float: var z = M.RM[r].hi - M.RM[r].lo; return clampf(maxf(z.x, z.z) * 1.9, 4.0, 22.0)
static func fitted(id) -> bool: return str(id).begins_with("cb_")
func show_plan(d):
	if on == bool(d.on): return
	on = d.on; quad.visible = on
	if on:
		r = int(d.get("r", M.cur)); bg = M.env.background_color; M.env.background_color = Color(1, 1, 1); paper.set_shader_parameter("org", M.RM[r].lo); quad.material_override.set_shader_parameter("w", maxf(1.0, roundf(M.px * M.scale3 * 0.8)))
		for e in M.SH:
			if not is_instance_valid(e.n) or e.m == "pane": continue
			was[e.n] = e.n.material_override; e.n.material_override = paper if e.m == "plane" else blue
	else:
		M.env.background_color = bg
		for n in was: if is_instance_valid(n): n.material_override = was[n]
		was = {}; mark([])
	for it in M.items.values(): item(it)
	M.sky.visible = not on and not (M.hood and M.hood.up); M.gh_k = 0; M.seen_key = null; M.sm_dirty = 3; M.wake = 40
func item(it):
	if not it.has("mi") or not is_instance_valid(it.mi): return
	var b = on and not fitted(it.id); it.mi.material_override = blue if b else null
	if it.has("gl"): for g in it.gl: g.mg.scale = Vector3.ZERO if b else Vector3.ONE
	for k in ["sh", "sh2", "fl"]: if it.has(k) and is_instance_valid(it[k]): it[k].transparency = 0.0; it[k].scale = Vector3.ZERO if b and k != "sh2" else it[k].scale if k == "sh2" else Vector3.ONE
	var v = it.mi.get_node_or_null("veil")
	if on and not b and (v == null or v.mesh != it.mi.mesh):
		if v == null: v = MeshInstance3D.new(); v.name = "veil"; v.layers = 64; v.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; it.mi.add_child(v)
		v.mesh = it.mi.mesh; v.material_override = veil
	elif not on and v: v.queue_free()
	if it.has("up"): for q in it.up: q[0].visible = q[0].visible and not b
# measuring lines: [[from, to, words], ...]
func mark(L):
	for n in dims: if is_instance_valid(n): n.queue_free()
	dims = []
	if L.is_empty(): return
	var im = ImmediateMesh.new(); im.surface_begin(Mesh.PRIMITIVE_TRIANGLES)
	for q in L:
		var a = Vector3(q[0][0], q[0][1], q[0][2]); var b = Vector3(q[1][0], q[1][1], q[1][2]); var d = (b - a).normalized(); var s = Vector3(q[3][0], q[3][1], q[3][2]) if q.size() > 3 else Vector3.UP; var t = 0.004
		for e in [[a, b, s * t], [a - s * 0.05, a + s * 0.05, d * t], [b - s * 0.05, b + s * 0.05, d * t]]:
			for v in [e[0] - e[2], e[1] - e[2], e[1] + e[2], e[0] - e[2], e[1] + e[2], e[0] + e[2]]: im.surface_add_vertex(v)
		var l = Label3D.new(); l.text = str(q[2]); l.billboard = BaseMaterial3D.BILLBOARD_ENABLED; l.fixed_size = true; l.pixel_size = 0.0011; l.font_size = 30; l.outline_size = 10; l.modulate = Color(0.72, 0.13, 0.05); l.outline_modulate = Color(1, 1, 1); l.no_depth_test = true; l.render_priority = 95; l.outline_render_priority = 94; l.layers = 4; l.position = (a + b) * 0.5 + s * 0.09; add_child(l); dims.append(l)
	im.surface_end(); var mi = MeshInstance3D.new(); mi.mesh = im; mi.layers = 4; var m = StandardMaterial3D.new(); m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED; m.cull_mode = BaseMaterial3D.CULL_DISABLED; m.albedo_color = Color(0.72, 0.13, 0.05); m.no_depth_test = true; m.render_priority = 93; m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; mi.material_override = m; add_child(mi); dims.append(mi); M.wake = 20
# what the walls of a room offer: how long, what is cut into them, and how high the ceiling is along them
func top(i, x, z) -> float:
	var y = M.RM[i].hi.y
	for e in M.slants:
		if e.r != i or e.sl == null: continue
		var b = e.n.get_aabb(); if x < b.position.x - 0.01 or x > b.end.x + 0.01 or z < b.position.z - 0.01 or z > b.end.z + 0.01: continue
		var n = e.sl.normal; if absf(n.y) > 0.05: y = minf(y, (e.sl.d - n.x * x - n.z * z) / n.y)
	return y
func walls(d):
	var i = int(d.r); var q = M.RM[i]; var W = []
	for w in 4:
		var al = w in [0, 2]; var a = q.lo.x if al else q.lo.z; var b = q.hi.x if al else q.hi.z; var at = q.lo.z if w == 0 else q.lo.x if w == 1 else q.hi.z if w == 2 else q.hi.x; var H = []; var C = []; var sg = 1.0 if w < 2 else -1.0
		for z in q.dr: if int(z[0]) == w and (z.size() < 7 or absf(z[6] - at) < 0.4): H.append([z[1], z[2], (z[7] if z.size() > 7 else q.lo.y) - q.lo.y, z[3] - q.lo.y, 0 if z.size() < 8 else 2])
		for z in M.R.get("win", []): if int(z[0]) == i and int(z[1]) == w: H.append([z[2], z[3], z[4], z[5], 1])
		for k in 25:
			var t = lerpf(a + 0.02, b - 0.02, k / 24.0); var h = 99.0
			for o in [0.05, 0.36, 0.62]: h = minf(h, top(i, t if al else at + sg * o, at + sg * o if al else t) - q.lo.y)
			C.append(snappedf(h, 0.01))
		W.append({"a": a, "b": b, "at": at, "ok": M._side(i, w), "holes": H, "top": C})
	M.emit("walls", {"need": M.need.size(), "st": M.state(), "r": i, "lo": [q.lo.x, q.lo.y, q.lo.z], "hi": [q.hi.x, q.hi.y, q.hi.z], "w": W, "wells": q.wells.filter(func(z): return z[4] < q.lo.y + 0.1).map(func(z): return [z[0], z[1], z[2], z[3]])})
