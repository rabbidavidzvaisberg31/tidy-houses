extends Node3D
const Roll = preload("res://roll.gd")
const Raise = preload("res://raise.gd")
## A house is put down: if its lot lies beyond the end of the road, the road is built on to it first (behind a road roller, over hills and bridges), then the house goes up, each kind in its own way (raise.gd); a home on wheels is driven or towed in, and the crew builds what belongs around it. A tap ends it.
var S; var M; var on = false; var sail_ = false; var t = 0.0; var end = 0.0; var road = 0.0; var laid = 0.0; var id = ""; var hs = null; var house = []; var land = []; var panes = []; var mats = []; var crew = []; var dust; var puffs = []; var y0 = 0.0; var top = 8.0; var down = Vector2(); var kn = 0.0; var part = ""; var pit; var nth = -1
const OPEN = Vector3(0.839, 0.992, 0.12)
var T; var sd = 1.0; var P = PackedVector3Array(); var D = PackedFloat32Array(); var U = []; var boat = false; var base = 0.0; var roll = null; var late = 0.0; var dug = false; var bare = []; var open_ = false; var rz = null; var way = {}; var talk = -1; var len_ = 9.4; var hold = false; var still = false; var rope = null
func start(s, d):   # d: {id: lot, road: [pieces of road in the order they are built]}
	S = s; M = s.M; id = d.id; boat = not S.LT.has(id); var new = d.get("road", []); if not new is Array: new = []
	for h in S.H: if h.id == S.packs_at.get(id, ""): hs = h
	if hs == null or not S.lotn.has(id): return
	on = true; t = 0.0; free = d.has("free"); T = S.at_of(id); sd = 1.0 if boat else S.LT[id].s; base = hs.g; _path(new)
	if P.size() > 1: laid = clampf(D[-1] / 14.0, 5.0, 15.0); road = laid + 1.8   # built all the way, then a moment to look at it, and only then the house
	var k0 = "" if boat else Roll.kind(hs.id); late = Roll.TIME + 0.6 if k0 != "" else 0.0; way = {} if boat else Raise.of(hs.id); len_ = 9.4 if boat or not way.has("w") else float(way.get("T", 14.0))
	end = road + late + (0.0 if boat else len_); y0 = maxf(base, hs.y - 0.6); top = y0 + float(hs.lot.bb[4]) + 0.6
	if free: M.emit("bsteps", {"s": (way.get("s", []) if not boat else []).map(func(q): return [snappedf((q[0] + late) / maxf(end - road, 0.1), 0.001), q[2]])})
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
		if way.has("w"): rz = Raise.new(); add_child(rz); rz.setup(S, self, hs, d.get("plan", {}), house, panes); _dig(true)
		for n in land:
			if rz == null and pit == null and n.get_meta("g").t == "ground":   # bare earth where the house will stand
				var x = hs.lot.bb; var a = []; a.resize(Mesh.ARRAY_MAX); var y = maxf(base, y0) + 0.09; a[Mesh.ARRAY_VERTEX] = PackedVector3Array([_at(x[0], y, x[2]), _at(x[1], y, x[2]), _at(x[1], y, x[3]), _at(x[0], y, x[3])]); a[Mesh.ARRAY_NORMAL] = PackedVector3Array([Vector3.UP, Vector3.UP, Vector3.UP, Vector3.UP]); a[Mesh.ARRAY_INDEX] = PackedInt32Array([0, 1, 2, 0, 2, 3])
				var me = ArrayMesh.new(); me.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a); pit = MeshInstance3D.new(); pit.mesh = me; pit.material_override = n.material_override.duplicate(); pit.material_override.set_shader_parameter("er", 1.0); add_child(pit)
	for i in [["rd_roll", 0], ["rd_truck", 1], ["rd_dig", 2], ["rd_crane", 3]]:
		if M.assets.has(i[0]) and (road > 0.0 if i[1] < 2 else not boat and ((i[1] == 2 and (rz == null or (way.get("d", true) and rz.pitd > 0.0))) or (i[1] == 3 and rz == null and roll == null))): var n = Node3D.new(); add_child(n); S._piece(n, i[0], "#e9a820", {}, false); n.visible = false; crew.append([n, i[1]])
	if not boat: _stand()
	var q = QuadMesh.new(); q.size = Vector2.ONE; dust = MultiMesh.new(); dust.transform_format = MultiMesh.TRANSFORM_3D; dust.use_colors = true; dust.mesh = q; dust.instance_count = 70; dust.visible_instance_count = 0
	var sh = Shader.new(); sh.code = "shader_type spatial; render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled; global uniform vec3 d_out; varying vec4 c; void vertex(){ c=COLOR; mat4 m=MODEL_MATRIX; vec3 s=vec3(length(m[0].xyz)); POSITION=PROJECTION_MATRIX*(VIEW_MATRIX*vec4(m[3].xyz,1.0)+vec4(VERTEX.xy*s.x,0.0,0.0)); } void fragment(){ float r=length(UV-0.5)*2.0; ALBEDO=vec3(0.80,0.72,0.60)*min(d_out,vec3(1.2)); ALPHA=c.a*(1.0-smoothstep(0.25,1.0,r)); }"
	var mt = ShaderMaterial.new(); mt.shader = sh; mt.render_priority = 4; var mi = MultiMeshInstance3D.new(); mi.multimesh = dust; mi.material_override = mt; mi.custom_aabb = AABB(Vector3(-100, -5, -400), Vector3(600, 100, 900)); add_child(mi)
	_yard(false); _show(0.0)
	if road > 0.0: var g = _front(0.0); S.gt = g[0] + Vector3(0, 2, 0); S.gy = atan2(-g[1].x, -g[1].z) + 0.45; S.gd = 58.0; S.gp = 0.42
	else: S.gt = Vector3(hs.x, base + 2.0, hs.z); S.gd = 64.0; S.gp = 0.42; _clear(); S.gy = T.basis.get_euler().y + sweep[0]; S.gp = maxf(0.42, sweep[2])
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
func _stand():   # what stands about on the site
	for i in [["rd_lumb", 0.0], ["ws_saw2", 0.4]]:
		if rz == null and M.assets.has(i[0]): var n = Node3D.new(); add_child(n); S._piece(n, i[0], null, {}, false); n.visible = false; var p = _lp(9.0 + i[1] * 3.0, -7.5 - i[1] * 2.0); n.position = p; n.rotation.y = T.basis.get_euler().y + i[1]; crew.append([n, 9])
var drum = null
func _rope(b, dt):   # from the windlass to the pulley
	var v = b > 0.2 and b < len_ - 0.8 and rz != null and rz.crane != null and way.has("m") and way.m[0].contains("p") and rz.cable.visible
	if rope == null:
		if not v: return
		var k = rz.mk(); k.box(Vector3(0, 0, 0.5), Vector3(0.02, 0, 0), Vector3(0, 0.02, 0), Vector3(0, 0, 0.5), 7); rope = rz.give(k); k = rz.mk()
		for s in [-0.55, 0.55]: k.bar(Vector3(s, 0, -0.45), Vector3(s, 0.85, 0), 0.10, 2); k.bar(Vector3(s, 0, 0.45), Vector3(s, 0.85, 0), 0.10, 2)
		var w = rz.give(k); k = rz.mk(); k.rod(Vector3(-0.72, 0, 0), Vector3(0.72, 0, 0), 0.09, 2, 10)
		for s in [-0.66, 0.66]: k.bar(Vector3(s, -0.42, 0), Vector3(s, 0.42, 0), 0.05, 2); k.bar(Vector3(s, 0, -0.42), Vector3(s, 0, 0.42), 0.05, 2)
		drum = rz.give(k); var x = hs.lot.bb; var t_ = hs.lot.has("turn"); var g = _at(lerpf(x[0], x[1], 0.62), 0.0, x[2] - 4.2 if t_ else x[3] + 4.2); g.y = maxf(base, S.hill(g)); w.position = g; w.rotation.y = hs.a; drum.position = g + Vector3(0, 0.80, 0)
	rope.visible = v
	if not v: return
	drum.rotation = Vector3(t * 2.6, hs.a, 0); var a = drum.position; var c = rz.cable.position; rope.look_at_from_position(a, c, Vector3.UP, true); rope.scale = Vector3(1, 1, a.distance_to(c))
func jump(x):   # for tests: stand still at one moment
	hold = true; var b0 = maxf(t, 0.0); while b0 < x: b0 = minf(b0 + 0.05, x); t = b0; _show(0.05)
	t = x
func film(x):   # one picture of a film: go on to this moment, the view with it
	still = true; hold = true
	while t < x and on:
		var d = minf(x - t, 0.05); t += d
		if t >= end: _done(); return
		_show(d); _aim(d)
func _dig(v):   # no meadow in the pit
	var a = Vector2(1e6, 1e6); var b = -a; for p in rz.geo.get("g", []) + rz.geo.get("e", []): for q in p: a = a.min(Vector2(q[0], q[1])); b = b.max(Vector2(q[0], q[1]))
	if a.x > b.x or not (rz.pit or rz.cover): return
	for s in rz.q.get("sh", []): a = a.min(Vector2(s[0] - s[2], s[1] - s[2])); b = b.max(Vector2(s[0] + s[2], s[1] + s[2]))
	var c = rz.w3(Vector3((a.x + b.x) * 0.5, 0, (a.y + b.y) * 0.5)); for m in [S.tmt, S.tmw]: m.set_shader_parameter("pt_", Vector4(c.x, c.z, cos(hs.a), sin(hs.a))); m.set_shader_parameter("ps_", (b - a) * 0.5 if v else Vector2())
func _open(v):   # the lawn of the lot without the shadow of what is not there yet
	open_ = v; var l = S.LT[id]
	for m in [S.tmt, S.tmw]:
		m.set_shader_parameter("nl_", Vector4(l.x, l.z, cos(l.a), sin(l.a))); m.set_shader_parameter("nd_", Vector4(-46.0 if l.s < 0 else 6.0, -6.0 if l.s < 0 else 46.0, l.hw + 4.0, 1.0 if v else 0.0)); m.set_shader_parameter("op_", OPEN)
func _yard(v):   # what stands in the yard waits until the house is done
	for u in S.yd.it: if S.yd.it[u].h == hs.id: S.yd.it[u].n.visible = v
	if boat: return
	M.wat.seen(hs.id, v)
	var l = S.LT[id]; for n in S.things:
		var q = l.inv * n.position; var fl = n.has_meta("id") and S.HELM.W.has(n.get_meta("id"))
		if absf(q.z) < l.hw + (70.0 if fl and str(hs.id).begins_with("marin") else 0.0) and q.x * sd > 6.0 and q.x * sd < l.dp + (8.0 if fl else 0.0): n.visible = v or fl and sail_
func tap(ev) -> bool:   # a tap ends it, a drag looks round
	if free:
		if ev is InputEventScreenTouch and ev.pressed: down = ev.position
		elif ev is InputEventScreenTouch and ev.position.distance_to(down) < 8.0 * M.px: S.touches.erase(ev.index); return true
		return false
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
	var gu = smoothstep(len_ - 3.0, len_ - 1.0, b)
	if way.has("tg"):   # gardens high up: their earth is brought in floor by floor, once the floors are there
		var hg = hs.y + 2.0 + (top - hs.y) * smoothstep(len_ - 5.2, len_ - 2.8, b)
		for n in land: if n.get_meta("g").t == "ground": for k in ["cy", "cf"]: n.material_override.set_shader_parameter(k, hg)
	for n in land:
		var hill = rz and rz.geo.get("g", []).is_empty(); n.visible = t >= road and (roll == null or b > -0.4) and (rz == null or hill or gu > 0.04 or n.get_meta("g").t == "ground"); n.material_override.set_shader_parameter("er", (1.0 - smoothstep(len_ - 3.2, len_ - 1.2, b)) * (1.0 if roll == null and not hill else 0.8 if not hill else 0.55)); n.material_override.set_shader_parameter("up", 1.0 if rz and (hill or n.get_meta("g").t == "ground") else gu * (1.0 + 0.12 * sin(clampf((b - len_ + 1.8) / 1.2, 0.0, 1.0) * PI)))
	if pit: pit.visible = b > (0.0 if roll == null else -0.4) and b < 4.2
	var bare0 = b <= -0.4 if roll else t < road
	if not boat and (roll or rz or road > 0.0): for n in S.tn: if n[1] == "lot" + id or n[1] == "bk" + id and S.coves.has(id): n[0].visible = bare0   # the empty lot, until work begins
	if roll: for n in bare: n.visible = b > -0.4
	if not boat and (roll or road > 0.0) and open_ != bare0: _open(bare0)
	var sg = S.things.size() + S.yd.it.size() * 1000 + (S.things[0].get_instance_id() if S.things.size() else 0) + (S.things[-1].get_instance_id() if S.things.size() else 0)
	var sl = t > end - 2.4 and str(hs.id).begins_with("marin")   # the last step there: the boats come in
	if sg != nth or sl != sail_: nth = sg; sail_ = sl; _yard(false)   # laid out anew meanwhile
	var f = lerpf(y0 - 0.1, top, smoothstep(0.5, 3.2, b)); var k = lerpf(y0 - 0.1, top + 0.1, smoothstep(2.9, 6.4, b))
	if rz:
		for n in house: n.visible = b > 0.3
		rz.pose(b, dt)
	else: for n in house: n.visible = b > 0.5; n.material_override.set_shader_parameter("cf", f); n.material_override.set_shader_parameter("cy", k)
	if rz == null: for n in panes: n.visible = b > 6.3
	if rz and bare.size(): for n in bare: n.visible = b > len_ - 4.4
	var a0 = T.basis.get_euler().y; _rope(b, dt)
	for c in crew:
		var n = c[0]
		match c[1]:
			0: var w = _front(maxf(x - BED - 1.0, 0.0)); _mach(n, w[0] + w[1].cross(Vector3.UP).normalized() * 1.7 + Vector3(0, 0.03, 0), w[1], u < 1.0)
			1: var w = _front(maxf(x - 3.5, 0.0)); _mach(n, w[0] - w[1].cross(Vector3.UP).normalized() * 1.9 + Vector3(0, 0.03, 0), w[1], u < 1.0)
			2: var g = smoothstep(7.4, 9.0, b) if rz == null else smoothstep(2.6, 4.2, b); n.visible = b > (0.0 if roll == null or roll.car == null else 5.8) and g < 1.0; n.position = _lp(lerpf(8.0, 3.0, g), lerpf(8.0 + sin(b * 1.1) * 0.8, 24.0, g)); n.rotation.y = a0 + lerpf(-sd * 1.2 + sin(b * 1.6) * 0.5, 0.0, smoothstep(0.0, 0.3, g))
			9: n.visible = b > 0.0 and b < 7.6
			3: var g = smoothstep(0.0, 0.8, b) * (1.0 - smoothstep(7.2, 8.4, b)); n.visible = g > 0.01; n.scale = Vector3(1, maxf(0.02, g), 1); n.position = _lp(26.5, -9.5); n.rotation.y = a0 + (PI * 0.5 if sd < 0 else -PI * 0.5) + sin(b * 0.85) * 0.55
	if dt > 0.0:
		var p2 = "road" if t < road else "roll" if roll and b < 0.0 else "crew" if roll and b < 6.4 else "frame" if b < len_ - 6.2 else "walls" if b < len_ - 3.0 else "garden"; var w = Raise.line(way, b) if b >= 0.0 and not boat else [-1, null]
		if p2 != part or w[0] != talk:
			var e = {"p": p2, "h": hs.id}; if w[1]: e["say"] = w[1][2]; e["snd"] = w[1][1]
			part = p2; talk = w[0]; M.emit("built", e)
		kn -= dt
		if kn < 0.0:
			kn = {"road": 0.10, "frame": 0.16, "walls": 0.12, "garden": 0.22, "roll": 0.12, "crew": 0.16}[part]
			if part == "road" and u >= 1.0: pass
			elif part == "road": _puff(g0[0] + g0[1].cross(Vector3.UP) * randf_range(-6, 6) + Vector3(0, 0.1, 0), 1, 1.0, 1.5)
			elif part == "roll":
				if t - road < late - 1.6: _puff(roll.at + Vector3(0, 0.1 - hs.y + base, 0), 1, 1.6, 0.9)
			elif not boat:
				var x_ = hs.lot.bb; var r = randi() % 4; var s = randf()
				if rz:
					var N = rz.near(b); var E = rz._walk(N[0][0], 2.0) if N[0].size() else []
					if E.size() and b < len_ - 3.0: var q = E[randi() % E.size()]; _puff(_at(q[0] + q[2] * 0.4, maxf(base, hs.y + N[1] - randf() * 1.5), q[1] + q[3] * 0.4), 1, 0.6, 1.0)
				var hh = f if part == "frame" else k if part == "walls" else y0
				if rz == null: _puff(_at(lerpf(x_[0], x_[1], s) if r < 2 else x_[r - 2], hh if part in ["walls", "crew"] and randf() < 0.6 else y0 + 0.1, x_[2 + r] if r < 2 else lerpf(x_[2], x_[3], s)), 1, 0.6, 1.2)
	for q in puffs: q[2] += dt; q[0] += q[1] * dt; q[1] *= 1.0 - dt
	puffs = puffs.filter(func(q): return q[2] < q[3]); dust.visible_instance_count = puffs.size()
	for i in puffs.size(): var q = puffs[i]; var w = q[2] / q[3]; dust.set_instance_transform(i, Transform3D(Basis().scaled(Vector3.ONE * q[4] * (0.6 + 1.6 * w)), q[0])); dust.set_instance_color(i, Color(1, 1, 1, 0.55 * sin(PI * pow(w, 0.6))))
var free = false; var play = true; var rate = 0.6; var said = 0.0; var eyes = false   # How it is built: forward, back, stop, as the player likes
func cmd(d):
	if d.has("free"): free = true
	if d.has("play"):
		play = d.play; if play and t > end - 0.1: t = road
	if d.has("rate"): rate = float(d.rate)
	if d.has("t"): t = clampf(road + float(d.t) * (end - road), 0.0, end - 0.02); _show(0.001); said = 0.0
	if d.has("end"): free = false; t = end; _done()
func _free(dt):
	if play: t = minf(t + dt * rate, end - 0.02); _show(dt * rate); if t > end - 0.05: play = false
	if S.touches.size(): eyes = true
	if not eyes: _aim(dt)
	said -= dt; if said <= 0.0: said = 0.12; M.emit("bat", {"t": snappedf((t - road) / maxf(end - road, 0.1), 0.001), "play": play})
func _process(dt):
	if not on: return
	if free: M.wake = 30; _free(minf(dt, 0.1)); return
	dt = minf(dt, 0.1); M.wake = 30; if still: M.wake = 30; return
	if hold: _aim(4.0); return
	t += dt
	if t >= end: _done(); return
	_show(dt)
	if S.touches.is_empty(): _aim(dt)
func _gd() -> float: return clampf(maxf(26.0 + (top - y0) * (1.7 if rz == null else 2.0), 13.0 + 1.25 * (0.0 if rz == null else maxf(hs.lot.bb[1] - hs.lot.bb[0], hs.lot.bb[3] - hs.lot.bb[2]))), 34.0, 118.0)
var sweep = null   # from which side to look on: [first turn, last turn, height of the eye]
func _clear():   # a view that no other building stands in the way of. Houses in one row keep the view from the road
	sweep = [-sd * 1.10, sd * (0.95 if hs.lot.has("turn") else -0.70), 0.30]
	if id.contains("."): sweep = [-sd * 1.25, -sd * 1.25, 0.30]; return
	var B = []; var c = Vector3(hs.x, hs.y, hs.z); var far = _gd() * 1.32
	for o in S.H:
		if o == hs or not o.has("lot") or not o.lot.has("bb") or Vector2(o.x - c.x, o.z - c.z).length() > far + 60.0: continue
		var b = o.lot.bb; B.append([o, AABB(Vector3(b[0], -4.0, b[2]), Vector3(b[1] - b[0], 4.0 + (float(b[4]) if b.size() > 4 else 7.0), b[3] - b[2])).grow(0.6)])
	if B.is_empty() or boat: return
	var b0 = hs.lot.bb; var P0 = []; for x in [b0[0], b0[1]]: for z in [b0[2], b0[3]]: for f in [0.08, 0.5, 0.95]: P0.append(_at(x * 0.95, lerpf(y0, top, f), z * 0.95))
	for f in [0.1, 0.5, 0.95]: P0.append(Vector3(c.x, lerpf(y0, top, f), c.z))
	var e0 = T.basis.get_euler().y; var N = 48; var best = 1e9; var mid = (sweep[0] + sweep[1]) * 0.5; var go = signf(sweep[1] - sweep[0]); var W = [7, 5, 3, 1] if hs.lot.has("turn") else [2, 1, 0]; var way_ = sweep
	for gp in [0.30, 0.45, 0.62, 0.85]:
		var bad = []
		for i in N:
			var a = e0 + TAU * i / N; var eye = Vector3(c.x, y0 + (top - y0) * 0.5, c.z) + Vector3(sin(a) * cos(gp), sin(gp), cos(a) * cos(gp)) * far; var k = 0
			for p in P0:
				for q in B:
					var u = p - Vector3(q[0].x, q[0].y, q[0].z); var v = eye - Vector3(q[0].x, q[0].y, q[0].z)
					if q[1].intersects_segment(v.rotated(Vector3.UP, -q[0].a), u.rotated(Vector3.UP, -q[0].a)) != null: k += 1; break
			bad.append(float(k) / P0.size())
		for i in N:
			for w in W:   # half the turn, in steps of 7.5 degrees
				var m = 0.0; for j in range(-w, w + 1): m = maxf(m, bad[posmod(i + j, N)])
				var a = TAU * i / N; var cost = m * 12.0 + absf(wrapf(a - mid, -PI, PI)) * 0.8 + (W[0] - w) * 0.16 + (gp - 0.30) * 3.0
				if cost < best - 0.001: best = cost; way_ = [a - go * w * TAU / N, a + go * w * TAU / N, gp]
	sweep = way_
func _aim(dt):
	if true:
		if sweep == null: _clear()
		var e = 1.0 - exp(-dt * 1.6)
		if t < road: var g = _front(maxf(_far(clampf(t / laid, 0.0, 1.0)) - 4.0, 0.0)); S.gt = S.gt.lerp(g[0] + Vector3(0, 2, 0) - g[1] * 6.0, 1.0 - exp(-dt * 3.0)); S.gd = 58.0; S.gy = lerp_angle(S.gy, atan2(-g[1].x, -g[1].z) + 0.45, 1.0 - exp(-dt * 0.9))
		else: S.gt = S.gt.lerp(Vector3(hs.x, y0 + (top - y0) * (0.35 if rz == null else lerpf(0.78, 0.40, smoothstep(14.0, 32.0, top - y0))), hs.z) if roll == null or t - road > late else roll.at.lerp(Vector3(hs.x, hs.y + 1.0, hs.z), 0.45), e); S.gd = lerpf(S.gd, _gd(), 1.0 - exp(-dt * 1.2)); S.gp = lerpf(S.gp, sweep[2], 1.0 - exp(-dt)); S.gy = lerp_angle(S.gy, T.basis.get_euler().y + lerpf(sweep[0], sweep[1], clampf((t - road - late) / len_, 0.0, 1.0)), 1.0 - exp(-dt * 0.9))
func _done():
	on = false
	if open_: _open(false)
	if rz: _dig(false)
	for q in U:
		for n in q.s + q.m: n[0].material_override = n[1]
	S.flora.wait = {}; S.refresh()
	for m in mats: m[0].shader = m[1]; for k in ["cz", "cy", "cf", "er", "up", "y0"] + (Raise.USED if rz else []): m[0].set_shader_parameter(k, null)
	if roll: for n in house + panes: n.material_override.set_shader_parameter("bn_", 0)
	for n in land + house + panes: n.visible = true
	_yard(true); S.lastk = null
	if boat: S.sailin(id); M.emit("built", {"p": "road", "h": hs.id})
	else: S.pick(hs.id); M.emit("built", {"p": "done", "h": hs.id})
	S.grow = null; queue_free()
