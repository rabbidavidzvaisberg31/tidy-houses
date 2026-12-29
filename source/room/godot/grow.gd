extends Node3D
const Roll = preload("res://roll.gd")
## A house is put down: if its lot lies beyond the end of the road, the road is built on to it first (behind a road roller, over hills and bridges), then the house goes up, frame first; a home on wheels is driven or towed in, and the crew builds what belongs around it. A tap ends it.
var S; var M; var on = false; var t = 0.0; var end = 0.0; var road = 0.0; var laid = 0.0; var id = ""; var hs = null; var house = []; var land = []; var panes = []; var mats = []; var crew = []; var dust; var puffs = []; var y0 = 0.0; var top = 8.0; var down = Vector2(); var kn = 0.0; var part = ""; var pit; var nth = -1
const OPEN = Vector3(0.839, 0.992, 0.12)
var T; var sd = 1.0; var P = PackedVector3Array(); var D = PackedFloat32Array(); var U = []; var boat = false; var base = 0.0; var roll = null; var late = 0.0; var men = []; var spots = []; var dug = false; var bare = []; var open_ = false
func start(s, d):   # d: {id: lot, road: [pieces of road in the order they are built]}
	S = s; M = s.M; id = d.id; boat = not S.LT.has(id); var new = d.get("road", []); if not new is Array: new = []
	for h in S.H: if h.id == S.packs_at.get(id, ""): hs = h
	if hs == null or not S.lotn.has(id): return
	on = true; t = 0.0; T = S.at_of(id); sd = 1.0 if boat else S.LT[id].s; base = hs.g; _path(new)
	if P.size() > 1: laid = clampf(D[-1] / 14.0, 5.0, 15.0); road = laid + 1.8   # built all the way, then a moment to look at it, and only then the house
	var k0 = "" if boat else Roll.kind(hs.id); late = Roll.TIME + 0.6 if k0 != "" else 0.0
	end = road + late + (0.0 if boat else 9.4); y0 = maxf(base, hs.y - 0.6); top = y0 + float(hs.lot.bb[4]) + 0.6
	if not boat:
		for n in S.lotn[id].n:
			if not n.has_meta("g"): bare.append(n); continue
			var g = n.get_meta("g"); var m0 = n.material_override.shader
			if g.m in ["pane", "clearp"]: panes.append(n)
			elif g.h == "" or g.t == "ground": land.append(n)
			else: house.append(n); var b = n.mesh.get_aabb(); y0 = minf(y0, maxf(base, b.position.y)); top = maxf(top, b.end.y)
			mats.append([n.material_override, m0])
		for m in mats:
			if m[1] in [S.sh("street"), S.sh("streetf")]: m[0].shader = S.shcut(); m[0].set_shader_parameter("y0", base)
		if k0 != "": top = hs.y + 3.4; roll = Roll.new(); roll.setup(S, hs, k0, house + panes, self)
		for n in land:
			if pit == null and n.get_meta("g").t == "ground":   # bare earth where the house will stand
				var x = hs.lot.bb; var a = []; a.resize(Mesh.ARRAY_MAX); var y = maxf(base, y0) + 0.09; a[Mesh.ARRAY_VERTEX] = PackedVector3Array([_at(x[0], y, x[2]), _at(x[1], y, x[2]), _at(x[1], y, x[3]), _at(x[0], y, x[3])]); a[Mesh.ARRAY_NORMAL] = PackedVector3Array([Vector3.UP, Vector3.UP, Vector3.UP, Vector3.UP]); a[Mesh.ARRAY_INDEX] = PackedInt32Array([0, 1, 2, 0, 2, 3])
				var me = ArrayMesh.new(); me.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a); pit = MeshInstance3D.new(); pit.mesh = me; pit.material_override = n.material_override.duplicate(); pit.material_override.set_shader_parameter("er", 1.0); add_child(pit)
	for i in [["rd_roll", 0], ["rd_truck", 1], ["rd_dig", 2], ["rd_crane", 3]]:
		if M.assets.has(i[0]) and (road > 0.0 if i[1] < 2 else not boat and (i[1] == 2 or roll == null)): var n = Node3D.new(); add_child(n); S._piece(n, i[0], "#e9a820", {}, false); n.visible = false; crew.append([n, i[1]])
	if not boat: _team()
	var q = QuadMesh.new(); q.size = Vector2.ONE; dust = MultiMesh.new(); dust.transform_format = MultiMesh.TRANSFORM_3D; dust.use_colors = true; dust.mesh = q; dust.instance_count = 70; dust.visible_instance_count = 0
	var sh = Shader.new(); sh.code = "shader_type spatial; render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled; global uniform vec3 d_out; varying vec4 c; void vertex(){ c=COLOR; mat4 m=MODEL_MATRIX; vec3 s=vec3(length(m[0].xyz)); POSITION=PROJECTION_MATRIX*(VIEW_MATRIX*vec4(m[3].xyz,1.0)+vec4(VERTEX.xy*s.x,0.0,0.0)); } void fragment(){ float r=length(UV-0.5)*2.0; ALBEDO=vec3(0.80,0.72,0.60)*min(d_out,vec3(1.2)); ALPHA=c.a*(1.0-smoothstep(0.25,1.0,r)); }"
	var mt = ShaderMaterial.new(); mt.shader = sh; mt.render_priority = 4; var mi = MultiMeshInstance3D.new(); mi.multimesh = dust; mi.material_override = mt; mi.custom_aabb = AABB(Vector3(-100, -5, -400), Vector3(600, 100, 900)); add_child(mi)
	_yard(false); _show(0.0)
	if road > 0.0: var g = _front(0.0); S.gt = g[0] + Vector3(0, 2, 0); S.gy = atan2(-g[1].x, -g[1].z) + 0.45; S.gd = 58.0; S.gp = 0.42
	else: S.gt = Vector3(hs.x, base + 2.0, hs.z); S.gd = 64.0; S.gp = 0.42; S.gy = T.basis.get_euler().y - 0.35 * sd
	S.tgt = S.gt; S.dist = S.gd; S.yaw = S.gy; S.pitch = S.gp; S._cam()
	if end <= 0.0: _done()
func _path(new):   # the middle line of all new pieces, one after the other, each from the side where it is joined on
	var got = {}; for u in S.built: if not u in new: got[u] = true
	var by = {}; for u in S.TOWN.units: by[u.id] = u
	for u in new:
		if not by.has(u): continue
		var e = null; for q in S.TOWN.edges: if (q[0] == u and got.has(q[1])) or (q[1] == u and got.has(q[0])): e = q; break
		got[u] = true; var L = by[u].L; var l = []
		var at = Vector3(e[2], 0, e[3]) if e != null else Vector3(L[0][0][0], 0, L[0][0][2])
		var rv = []
		if by[u].k == "node":   # to the middle of the crossing and out on the side where it goes on; it is laid straight across meanwhile, as far as its longest arm
			var c = M._v(L[0][0]); var a = at; a.y = S.ht(at.x, at.z); var v = c - a; v.y = 0; var o = c + v.normalized() * 14.0; var nx = new.find(u) + 1; var turn = false
			if nx < new.size():
				for q in S.TOWN.edges:
					if (q[0] == u and q[1] == new[nx]) or (q[1] == u and q[0] == new[nx]): o = Vector3(q[2], c.y, q[3]); turn = true
			l = [a, c, o]
			rv = [a, c + v.normalized() * 15.0]; if turn: o.y = S.ht(o.x, o.z)
		else:
			l = L[0].map(func(p): return M._v(p)); if Vector2(l[-1].x - at.x, l[-1].z - at.z).length() < Vector2(l[0].x - at.x, l[0].z - at.z).length(): l.reverse()
		var i0 = D[-1] if D.size() else 0.0; var pr = null; var n0 = P.size()
		for p in l:
			var x = i0 if pr == null else D[-1] + Vector2(p.x - pr.x, p.z - pr.z).length(); P.append(p); D.append(x); pr = p
		var q = {"id": u, "a": i0, "b": D[-1], "n0": n0, "n1": P.size(), "s": [], "m": [], "rv": rv, "up": []}
		for n in S.tn:
			if n[1] == "s" + u and n[0].has_meta("g"): q.up.append(n[0]); n[0].visible = false; continue   # lamps, signs and rails come once the stretch is done
			if n[1] == "s" + u or n[1] == "m" + u:
				var m = n[0].material_override.duplicate(); q[n[1][0]].append([n[0], n[0].material_override]); n[0].material_override = m; m.set_shader_parameter("cuts", 1.0 if n[1][0] == "s" else -1.0); n[0].visible = true
		U.append(q); S.flora.wait[u] = true
	if U.size(): S.flora.who()
func _front(x) -> Array:   # where the road ends after x meters, and which way it goes
	for i in range(1, P.size()):
		if D[i] < x and i < P.size() - 1: continue
		var j = i
		while j > 1 and P[j].distance_to(P[j - 1]) < 0.05: j -= 1
		var v = P[j] - P[j - 1]
		if v.length() < 0.05: continue
		return [P[j - 1].lerp(P[j], clampf((x - D[j - 1]) / maxf(D[j] - D[j - 1], 0.01), 0.0, 1.0)), v.normalized()]
	return [P[0], Vector3.FORWARD]
const BED = 11.0
func _far(u: float) -> float: return (D[-1] + BED + 1.0) * lerpf(u, u * u * (3.0 - 2.0 * u), 0.7)
func _at(x, y, z) -> Vector3: var p = S._wd(hs, Vector3(x, 0, z)); return Vector3(p.x, y, p.z)   # from the house's own frame
func _lp(x, z) -> Vector3: var p = T * Vector3(sd * x, 0, z); p.y = S.hill(p) + 0.03; return p   # from the lot's: x away from the road
func _team():   # the crew: wisps of cloud like everyone here, in hard hats, at work round what is being built
	var x = hs.lot.bb; var o = 1.1; var L = hs.get("out", []) if roll else [[x[0], x[1], x[2], x[3]]]
	for r in L:
		for i in 6: var f = (i + 0.5) / 6.0; spots.append([Vector3(lerpf(r[0], r[1], f), 0, r[3] + o), 0.0]); spots.append([Vector3(r[0] - o, 0, lerpf(r[2], r[3], f)), PI * 0.5 * -1.0]); spots.append([Vector3(r[1] + o, 0, lerpf(r[2], r[3], f)), PI * 0.5])
	if roll: spots = spots.filter(func(p): return p[0].x < x[0] - 0.6 or p[0].x > x[1] + 0.6 or p[0].z > x[3] or p[0].z < x[2] - 0.6)
	if spots.is_empty(): return
	for i in 5:
		var w = Node3D.new(); add_child(w); w.scale = Vector3.ONE * 1.2; var c = preload("res://wisp.gd").new().setup(M, 1); add_child(c); c.mt.set_shader_parameter("open", 1.0); c.visible = false; w.visible = false
		if M.assets.has("ws_hat"): S._piece(w, "ws_hat", ["#f2c230", "#e8762c", "#f4f4f0"][i % 3], {}, false)
		var p = spots[(i * 7) % spots.size()]; men.append({"c": c, "w": w, "p": p[0], "to": p, "a": p[1], "t": randf() * 2.0})
	for i in [["rd_lumb", 0.0], ["ws_saw2", 0.4]]:
		if M.assets.has(i[0]): var n = Node3D.new(); add_child(n); S._piece(n, i[0], null, {}, false); n.visible = false; var p = _lp(9.0 + i[1] * 3.0, -7.5 - i[1] * 2.0); n.position = p; n.rotation.y = T.basis.get_euler().y + i[1]; crew.append([n, 9])
func _men(b, dt):
	for m in men:
		var on_ = b > 0.2 and b < 8.6; m.c.visible = on_; m.w.visible = on_; if not on_: continue
		var v = m.to[0] - m.p; var l = v.length(); var up = 0.0; var a = m.a
		if l > 0.15: m.p += v / l * minf(l, dt * 2.6); a = atan2(-v.x, -v.z); up = absf(sin(t * 9.0 + m.t)) * 0.04; m.t = 0.8 + randf() * 1.4
		else:
			m.t -= dt; up = -0.05 - 0.06 * absf(sin(t * 7.0 + m.p.x)); a = m.to[1]
			if m.t < 0.0: var L = spots.filter(func(s): return s[0].distance_to(m.p) < 4.0); m.to = L[randi() % L.size()] if L.size() else m.to
		m.a = lerp_angle(m.a, a, 1.0 - exp(-dt * 8.0)); var g = _at(m.p.x, 0.0, m.p.z); g.y = maxf(base, S.hill(g)) + up + 0.02
		m.c.show_at(g, hs.a + m.a, false, 1.0, dt); m.w.position = g + Vector3(0, 1.70, 0); m.w.rotation.y = hs.a + m.a
func _open(v):   # the lawn of the lot without the shadow of what is not there yet
	open_ = v; var l = S.LT[id]
	for m in [S.tmt, S.tmw]:
		m.set_shader_parameter("nl_", Vector4(l.x, l.z, cos(l.a), sin(l.a))); m.set_shader_parameter("nd_", Vector4(-46.0 if l.s < 0 else 6.0, -6.0 if l.s < 0 else 46.0, l.hw + 4.0, 1.0 if v else 0.0)); m.set_shader_parameter("op_", OPEN)
func _yard(v):   # what stands in the yard waits until the house is done
	for u in S.yd.it: if S.yd.it[u].h == hs.id: S.yd.it[u].n.visible = v
	if boat: return
	var l = S.LT[id]; for n in S.things: var q = l.inv * n.position; if absf(q.z) < l.hw and q.x * sd > 6.0 and q.x * sd < l.dp: n.visible = v
func tap(ev) -> bool:   # a tap ends it, a drag looks round
	if ev is InputEventScreenTouch:
		if ev.pressed: down = ev.position
		elif ev.position.distance_to(down) < 8.0 * M.px: t = maxf(t, end)
		return false if not ev.pressed and ev.position.distance_to(down) >= 8.0 * M.px else ev.pressed == false
	return false
func _puff(p, n, r, s = 1.0):
	for i in n: if puffs.size() < 70: puffs.append([p + Vector3(randf_range(-r, r), randf_range(0.0, 0.5), randf_range(-r, r)), Vector3(randf_range(-0.7, 0.7), randf_range(0.3, 0.9), randf_range(-0.7, 0.7)), 0.0, randf_range(0.9, 1.7), s * randf_range(0.8, 1.8)])
func _mach(n, p, v, vis):   # a machine on the road, tilted with it
	n.visible = vis; if not vis: return
	n.position = p; n.rotation = Vector3(-asin(clampf(v.y, -1.0, 1.0)), atan2(v.x, v.z), 0)
func _show(dt):
	var u = clampf(t / maxf(laid, 0.001), 0.0, 1.0) if road > 0.0 else 1.0; var x = _far(u) if D.size() else 0.0; var g0 = null
	if road > 0.0:
		g0 = _front(x)
		for q in U:
			var c = x > q.a and x <= q.b + BED; var g = g0   # the asphalt comes some way behind the gravel
			if x > q.b: g = _front(q.b); g = [g[0] + g[1] * (x - q.b), g[1]]
			if q.rv.size(): var v = (q.rv[1] - q.rv[0]).normalized(); g = [q.rv[0] + v * ((x - q.a) / maxf(q.b - q.a, 0.01) * q.rv[0].distance_to(q.rv[1]) if x <= q.b else q.rv[0].distance_to(q.rv[1]) + x - q.b), v]
			for n in q.s:
				n[0].visible = x > q.a; n[0].material_override.set_shader_parameter("cut", Vector4(g[0].x, g[0].z, g[1].x, g[1].z)); n[0].material_override.set_shader_parameter("cuts", 1.0 if c else 0.0)
			for n in q.m:
				n[0].visible = x <= q.b; n[0].material_override.set_shader_parameter("cut", Vector4(g[0].x, g[0].z, g[1].x, g[1].z)); n[0].material_override.set_shader_parameter("cuts", -1.0 if x > q.a else 0.0)
			for n in q.up: n.visible = x > q.b
			if x > q.b and S.flora.wait.has(q.id): S.flora.wait.erase(q.id); S.flora.who()
	var b = clampf(t - road - late, -1.0, 99.0)
	if roll: roll.show(maxf(t - road, 0.0))
	if roll and b > -0.4 and not dug: dug = true; for i in 40: _puff(_lp(randf_range(8.0, 24.0), randf_range(-9.0, 9.0)), 1, 1.0, 1.6)
	for n in land: n.visible = t >= road and (roll == null or b > -0.4); n.material_override.set_shader_parameter("er", (1.0 - smoothstep(6.2, 8.2, b)) * (1.0 if roll == null else 0.8)); n.material_override.set_shader_parameter("up", smoothstep(6.4, 8.4, b) * (1.0 + 0.12 * sin(clampf((b - 7.6) / 1.2, 0.0, 1.0) * PI)))
	if pit: pit.visible = b > (0.0 if roll == null else -0.4) and b < 4.2
	var bare0 = b <= -0.4 if roll else t < road
	if not boat and (roll or road > 0.0): for n in S.tn: if n[1] == "lot" + id: n[0].visible = bare0   # the empty lot, until work begins
	if roll: for n in bare: n.visible = b > -0.4
	if not boat and (roll or road > 0.0) and open_ != bare0: _open(bare0)
	if S.things.size() + S.yd.it.size() != nth: nth = S.things.size() + S.yd.it.size(); _yard(false)
	var f = lerpf(y0 - 0.1, top, smoothstep(0.5, 3.2, b)); var k = lerpf(y0 - 0.1, top + 0.1, smoothstep(2.9, 6.4, b))
	for n in house: n.visible = b > 0.5; n.material_override.set_shader_parameter("cf", f); n.material_override.set_shader_parameter("cy", k)
	for n in panes: n.visible = b > 6.3
	var a0 = T.basis.get_euler().y; _men(b, dt)
	for c in crew:
		var n = c[0]
		match c[1]:
			0: var w = _front(maxf(x - BED - 1.0, 0.0)); _mach(n, w[0] + w[1].cross(Vector3.UP).normalized() * 1.7 + Vector3(0, 0.03, 0), w[1], u < 1.0)
			1: var w = _front(maxf(x - 3.5, 0.0)); _mach(n, w[0] - w[1].cross(Vector3.UP).normalized() * 1.9 + Vector3(0, 0.03, 0), w[1], u < 1.0)
			2: var g = smoothstep(7.4, 9.0, b); n.visible = b > (0.0 if roll == null or roll.car == null else 5.8) and g < 1.0; n.position = _lp(lerpf(8.0, 3.0, g), lerpf(8.0 + sin(b * 1.1) * 0.8, 24.0, g)); n.rotation.y = a0 + lerpf(-sd * 1.2 + sin(b * 1.6) * 0.5, 0.0, smoothstep(0.0, 0.3, g))
			9: n.visible = b > 0.0 and b < 7.6
			3: var g = smoothstep(0.0, 0.8, b) * (1.0 - smoothstep(7.2, 8.4, b)); n.visible = g > 0.01; n.scale = Vector3(1, maxf(0.02, g), 1); n.position = _lp(26.5, -9.5); n.rotation.y = a0 + (PI * 0.5 if sd < 0 else -PI * 0.5) + sin(b * 0.85) * 0.55
	if dt > 0.0:
		var p2 = "road" if t < road else "roll" if roll and b < 0.0 else "crew" if roll and b < 6.4 else "frame" if b < 3.2 else "walls" if b < 6.4 else "garden"
		if p2 != part: part = p2; M.emit("built", {"p": p2, "h": hs.id})
		kn -= dt
		if kn < 0.0:
			kn = {"road": 0.10, "frame": 0.16, "walls": 0.12, "garden": 0.22, "roll": 0.12, "crew": 0.16}[part]
			if part == "road" and u >= 1.0: pass
			elif part == "road": _puff(g0[0] + g0[1].cross(Vector3.UP) * randf_range(-6, 6) + Vector3(0, 0.1, 0), 1, 1.0, 1.5)
			elif part == "roll":
				if t - road < late - 1.6: _puff(roll.at + Vector3(0, 0.1 - hs.y + base, 0), 1, 1.6, 0.9)
			elif not boat:
				var x_ = hs.lot.bb; var r = randi() % 4; var s = randf(); var hh = f if part == "frame" else k if part == "walls" else y0
				_puff(_at(lerpf(x_[0], x_[1], s) if r < 2 else x_[r - 2], hh if part in ["walls", "crew"] and randf() < 0.6 else y0 + 0.1, x_[2 + r] if r < 2 else lerpf(x_[2], x_[3], s)), 1, 0.6, 1.2)
	for q in puffs: q[2] += dt; q[0] += q[1] * dt; q[1] *= 1.0 - dt
	puffs = puffs.filter(func(q): return q[2] < q[3]); dust.visible_instance_count = puffs.size()
	for i in puffs.size(): var q = puffs[i]; var w = q[2] / q[3]; dust.set_instance_transform(i, Transform3D(Basis().scaled(Vector3.ONE * q[4] * (0.6 + 1.6 * w)), q[0])); dust.set_instance_color(i, Color(1, 1, 1, 0.55 * sin(PI * pow(w, 0.6))))
func _process(dt):
	if not on: return
	dt = minf(dt, 0.1); t += dt; M.wake = 30
	if t >= end: _done(); return
	_show(dt)
	if S.touches.is_empty():
		var e = 1.0 - exp(-dt * 1.6)
		if t < road: var g = _front(maxf(_far(clampf(t / laid, 0.0, 1.0)) - 4.0, 0.0)); S.gt = S.gt.lerp(g[0] + Vector3(0, 2, 0) - g[1] * 6.0, 1.0 - exp(-dt * 3.0)); S.gd = 58.0; S.gy = lerp_angle(S.gy, atan2(-g[1].x, -g[1].z) + 0.45, 1.0 - exp(-dt * 0.9))
		else: S.gt = S.gt.lerp(Vector3(hs.x, y0 + (top - y0) * 0.35, hs.z) if roll == null or t - road > late else roll.at.lerp(Vector3(hs.x, hs.y + 1.0, hs.z), 0.45), e); S.gd = lerpf(S.gd, clampf(26.0 + (top - y0) * 1.7, 34.0, 60.0), 1.0 - exp(-dt * 1.2)); S.gp = lerpf(S.gp, 0.30, 1.0 - exp(-dt)); S.gy = lerp_angle(S.gy, T.basis.get_euler().y - sd * 0.95, 1.0 - exp(-dt * 0.9))
func _done():
	on = false
	if open_: _open(false)
	for q in U:
		for n in q.s + q.m: n[0].material_override = n[1]
	S.flora.wait = {}; S.refresh()
	for m in mats: m[0].shader = m[1]; for k in ["cz", "cy", "cf", "er", "up", "y0"]: m[0].set_shader_parameter(k, null)
	if roll: for n in house + panes: n.material_override.set_shader_parameter("bn_", 0)
	for n in land + house + panes: n.visible = true
	_yard(true); S.lastk = null
	if boat: S.sailin(id); M.emit("built", {"p": "road", "h": hs.id})
	else: S.pick(hs.id); M.emit("built", {"p": "done", "h": hs.id})
	S.grow = null; queue_free()
