extends Node3D
## A house is put down: if there was no lot left, the road is built on first (the end of the street moves away and a new stretch appears behind a road roller), then the house goes up, frame first. A tap ends it.
var S; var M; var on = false; var t = 0.0; var end = 0.0; var road = 0.0; var id = ""; var hs = null; var tail = []; var bay = []; var house = []; var land = []; var panes = []; var mats = []; var crew = []; var dust; var puffs = []; var tl = 0.0; var y0 = 0.0; var top = 8.0; var zb = 0.0; var down = Vector2(); var kn = 0.0; var last = 0.0; var part = ""; var pit; var nth = -1
const L = 28.0
func start(s, d):
	S = s; M = s.M; id = d.id; road = 4.2 if d.get("road", false) else 0.0; end = road + 9.4; on = true; t = 0.0
	for l in S.lots: if l.id == id: zb = l.z
	for h in S.H: if h.id == S.packs_at.get(id, ""): hs = h
	if hs == null or not S.lotn.has(id): on = false; return
	y0 = maxf(0.0, hs.y - 0.6); top = y0 + float(hs.lot.bb[4]) + 0.6
	if road > 0.0:
		tail = S.lotn[""].n + S.things.filter(func(n): return n.position.z > S.zt); for n in tail: n.set_meta("z0", n.position.z)
		bay = S.lotn[str(S.nb)].n
	for n in S.lotn[id].n:
		var g = n.get_meta("g"); var sd = n.material_override.shader
		if g.m in ["pane", "clearp"]: panes.append(n)
		elif g.h == "" or g.t == "ground": land.append(n)
		else: house.append(n); var b = n.mesh.get_aabb(); y0 = minf(y0, maxf(0.0, b.position.y)); top = maxf(top, b.end.y)
		mats.append([n.material_override, sd])
	for n in bay: mats.append([n.material_override, n.material_override.shader])
	for m in mats: if m[1] in [S.sh("street"), S.sh("streetf")]: m[0].shader = S.shcut()
	for n in land:
		if pit == null and n.get_meta("g").t == "ground":   # bare earth where the house will stand
			var x = hs.lot.bb; var a = []; a.resize(Mesh.ARRAY_MAX); var y = maxf(0.0, y0) + 0.09; a[Mesh.ARRAY_VERTEX] = PackedVector3Array([_at(x[0], y, x[2]), _at(x[1], y, x[2]), _at(x[1], y, x[3]), _at(x[0], y, x[3])]); a[Mesh.ARRAY_NORMAL] = PackedVector3Array([Vector3.UP, Vector3.UP, Vector3.UP, Vector3.UP]); a[Mesh.ARRAY_INDEX] = PackedInt32Array([0, 1, 2, 0, 2, 3])
			var me = ArrayMesh.new(); me.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a); pit = MeshInstance3D.new(); pit.mesh = me; pit.material_override = n.material_override.duplicate(); pit.material_override.set_shader_parameter("er", 1.0); add_child(pit)
	for i in [["rd_roll", 0], ["rd_truck", 1], ["rd_dig", 2], ["rd_crane", 3]]:
		if M.assets.has(i[0]) and (road > 0.0 or i[1] > 1): var n = Node3D.new(); add_child(n); S._piece(n, i[0], "#e9a820", {}, false); n.visible = false; crew.append([n, i[1]])
	var q = QuadMesh.new(); q.size = Vector2.ONE; dust = MultiMesh.new(); dust.transform_format = MultiMesh.TRANSFORM_3D; dust.use_colors = true; dust.mesh = q; dust.instance_count = 70; dust.visible_instance_count = 0
	var sh = Shader.new(); sh.code = "shader_type spatial; render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled; global uniform vec3 d_out; varying vec4 c; void vertex(){ c=COLOR; mat4 m=MODEL_MATRIX; vec3 s=vec3(length(m[0].xyz)); POSITION=PROJECTION_MATRIX*(VIEW_MATRIX*vec4(m[3].xyz,1.0)+vec4(VERTEX.xy*s.x,0.0,0.0)); } void fragment(){ float r=length(UV-0.5)*2.0; ALBEDO=vec3(0.80,0.72,0.60)*min(d_out,vec3(1.2)); ALPHA=c.a*(1.0-smoothstep(0.25,1.0,r)); }"
	var mt = ShaderMaterial.new(); mt.shader = sh; mt.render_priority = 4; var mi = MultiMeshInstance3D.new(); mi.multimesh = dust; mi.material_override = mt; mi.custom_aabb = AABB(Vector3(-100, -5, -100), Vector3(200, 60, 1200)); add_child(mi)
	_yard(false); _show(0.0); S.gt = Vector3(0, 2, zb - 4.0) if road > 0.0 else S.gt; S.tgt = S.gt; S.dist = 64.0; S.gd = 64.0; S.yaw = -0.35 * _side(); S.gy = S.yaw; S.pitch = 0.42; S.gp = 0.42; S._cam()
func _at(x, y, z) -> Vector3: var p = S._wd(hs, Vector3(x, 0, z)); return Vector3(p.x, y, p.z)   # from the house's own frame
func _side() -> float: return 1.0 if hs.x > 0.0 else -1.0
func _yard(v):   # what stands in the yard waits until the house is done
	for u in S.yd.it: if S.yd.it[u].h == hs.id: S.yd.it[u].n.visible = v
	for n in S.things: if absf(n.position.z - zb) < 13.4 and n.position.x * hs.x > 0.0 and absf(n.position.x) > 6.0: n.visible = v
func tap(ev) -> bool:   # a tap ends it, a drag looks round
	if ev is InputEventScreenTouch:
		if ev.pressed: down = ev.position
		elif ev.position.distance_to(down) < 8.0 * M.px: t = maxf(t, end)
		return false if not ev.pressed and ev.position.distance_to(down) >= 8.0 * M.px else ev.pressed == false
	return false
func _e(a, b) -> float: return smoothstep(a, b, t)
func _puff(p, n, r, s = 1.0):
	for i in n: if puffs.size() < 70: puffs.append([p + Vector3(randf_range(-r, r), randf_range(0.0, 0.5), randf_range(-r, r)), Vector3(randf_range(-0.7, 0.7), randf_range(0.3, 0.9), randf_range(-0.7, 0.7)), 0.0, randf_range(0.9, 1.7), s * randf_range(0.8, 1.8)])
func _show(dt):
	var u = clampf(t / maxf(road, 0.001), 0.0, 1.0) if road > 0.0 else 1.0; var e = u * u * (3.0 - 2.0 * u); var cz = S.zt - L * (1.0 - e)
	if road > 0.0:
		for n in tail: n.position.z = (n.get_meta("z0", 0.0)) - L * (1.0 - e)
		for n in bay: n.material_override.set_shader_parameter("cz", cz if u < 1.0 else 1e6)
		S.sea.set_shader_parameter("zo", -L * (1.0 - e)); S.dome.material_override.set_shader_parameter("zo", -L * (1.0 - e))
	var a = t - road; var b = clampf(a, -1.0, 99.0)
	for n in land: n.visible = road == 0.0 or u > 0.98; n.material_override.set_shader_parameter("er", 1.0 - smoothstep(6.2, 8.2, b)); n.material_override.set_shader_parameter("up", smoothstep(6.4, 8.4, b) * (1.0 + 0.12 * sin(clampf((b - 7.6) / 1.2, 0.0, 1.0) * PI)))
	if pit: pit.visible = b > 0.0 and b < 4.2
	if S.things.size() + S.yd.it.size() != nth: nth = S.things.size() + S.yd.it.size(); _yard(false)
	var f = lerpf(y0 - 0.1, top, smoothstep(0.5, 3.2, b)); var k = lerpf(y0 - 0.1, top + 0.1, smoothstep(2.9, 6.4, b))
	for n in house: n.visible = b > 0.5; n.material_override.set_shader_parameter("cf", f); n.material_override.set_shader_parameter("cy", k)
	for n in panes: n.visible = b > 6.3
	var sd = _side(); var o = Vector3(hs.x, 0, hs.z)
	for c in crew:
		var n = c[0]
		match c[1]:
			0: n.visible = u < 1.0; n.position = Vector3(1.7, 0.03, cz - 4.6); n.rotation.y = 0.0
			1: n.visible = u < 1.0; n.position = Vector3(-1.9, 0.03, cz - 9.5); n.rotation.y = 0.0
			2: var g = smoothstep(7.4, 9.0, b); n.visible = b > 0.0 and g < 1.0; n.position = Vector3(sd * lerpf(8.0, 3.0, g), S.hill(Vector3(sd * 8.0, 0, zb + 8.0)) if S.hills.size() else 0.03, zb + lerpf(8.0 + sin(b * 1.1) * 0.8, 30.0, g)); n.rotation.y = lerpf(-sd * 1.2 + sin(b * 1.6) * 0.5, 0.0, smoothstep(0.0, 0.3, g))
			3: var g = smoothstep(0.0, 0.8, b) * (1.0 - smoothstep(7.2, 8.4, b)); n.visible = g > 0.01; n.scale = Vector3(1, maxf(0.02, g), 1); n.position = Vector3(sd * 26.5, S.hill(Vector3(sd * 26.5, 0, zb - 9.5)) if S.hills.size() else 0.0, zb - 9.5); n.rotation.y = (PI * 0.5 if sd < 0 else -PI * 0.5) + sin(b * 0.85) * 0.55
	if dt > 0.0:
		var p2 = "road" if u < 1.0 else "frame" if b < 3.2 else "walls" if b < 6.4 else "garden"
		if p2 != part: part = p2; M.emit("built", {"p": p2})
		kn -= dt
		if kn < 0.0:
			kn = {"road": 0.10, "frame": 0.16, "walls": 0.12, "garden": 0.22}[part]
			if part == "road": _puff(Vector3(randf_range(-6, 6), 0.1, cz), 1, 1.0, 1.5)
			else:
				var x = hs.lot.bb; var r = randi() % 4; var s = randf(); var hh = f if part == "frame" else k if part == "walls" else y0
				_puff(_at(lerpf(x[0], x[1], s) if r < 2 else x[r - 2], hh if part == "walls" and randf() < 0.6 else y0 + 0.1, x[2 + r] if r < 2 else lerpf(x[2], x[3], s)), 1, 0.6, 1.2)
	for q in puffs: q[2] += dt; q[0] += q[1] * dt; q[1] *= 1.0 - dt
	puffs = puffs.filter(func(q): return q[2] < q[3]); dust.visible_instance_count = puffs.size()
	for i in puffs.size(): var q = puffs[i]; var w = q[2] / q[3]; dust.set_instance_transform(i, Transform3D(Basis().scaled(Vector3.ONE * q[4] * (0.6 + 1.6 * w)), q[0])); dust.set_instance_color(i, Color(1, 1, 1, 0.55 * sin(PI * pow(w, 0.6))))
func _process(dt):
	if not on: return
	dt = minf(dt, 0.1); t += dt; M.wake = 30
	if t >= end: _done(); return
	_show(dt)
	if S.touches.is_empty():
		if t < road: S.gt = Vector3(0, 2, zb - 12.0 + 12.0 * t / road); S.gd = 64.0; S.gy += dt * 0.05 * _side()
		else: S.gt = S.gt.lerp(Vector3(hs.x * 0.8, y0 + (top - y0) * 0.35, zb), 1.0 - exp(-dt * 1.6)); S.gd = lerpf(S.gd, clampf(26.0 + (top - y0) * 1.7, 34.0, 60.0), 1.0 - exp(-dt * 1.2)); S.gp = lerpf(S.gp, 0.30, 1.0 - exp(-dt)); S.gy = lerp_angle(S.gy, -_side() * 0.95, 1.0 - exp(-dt * 0.5))
func _done():
	on = false
	for n in tail: n.position.z = n.get_meta("z0", 0.0)
	for m in mats: m[0].shader = m[1]; for k in ["cz", "cy", "cf", "er", "up"]: m[0].set_shader_parameter(k, null)
	S.sea.set_shader_parameter("zo", 0.0); S.dome.material_override.set_shader_parameter("zo", 0.0)
	for n in land + house + panes: n.visible = true
	_yard(true); S.lastk = null; S.pick(hs.id); M.emit("built", {"p": "done", "h": hs.id}); S.grow = null; queue_free()
