extends Node3D
# An elevator in a glass shaft: call it, watch it come, choose a floor, ride. In walking mode you are carried along; otherwise you simply hop to that floor.
var M; var q; var Y = []; var rooms = []; var A = 0.0; var cab; var lev = 0; var at = 0.0; var gates = []; var tubes = []; var open_at = 0; var gap = 1.0; var busy = false; var plan = []; var told = false
var car = 0   # the floor where the cab stands; lev is the floor where you are
var seen = []; var vis = false; var sign_: Node3D; var bars = []
const EYE = 1.55
var solid = false; var cells = []; var leaf = []; var hand: Node3D   # an elevator of a tall building: closed doors, a paneled cab and a dial over the door instead of a glass shaft
var look = ""   # how that one is finished: "" bronze ribs of the 1930s, "wood" paneled doors, "steel" plain and new, with a lit number for a dial
func setup(m, d):
	M = m; q = d; A = float(d.a); rooms = d.rooms.map(func(x): return int(x)); Y = rooms.map(func(r): return M.RM[r].lo.y); position = Vector3(d.cx, 0, d.cz); var R = float(d.r); at = Y[0]
	solid = d.has("solid"); cells = d.get("cells", []).map(func(x): return int(x))
	look = d.get("look", ""); if solid: _closed(R); return
	for r in rooms: if M.RM[r].rd != null: M.RM[r].rd.post = Vector3(d.cx, d.cz, R + 0.03)
	var hw = 0.43 / R; var g = M._mat("clear", null); var st = M._mat("steel", null)
	for i in Y.size():
		var top = (Y[i - 1] if i > 0 else M.RM[rooms[0]].hi.y) - Y[i]
		var t = _mesh(self, [[g, _arc(R - 0.02, A + hw, A + TAU - hw, 0.0, top)], [g, _arc(R - 0.02, A - hw, A + hw, 2.2, top)]]); t.position.y = Y[i]; tubes.append(t); var two = []
		for s in 2:   # two leaves that slide round the shaft
			var n = _mesh(self, [[g, _arc(R - 0.05, A - hw + s * hw, A + s * hw, 0.04, 2.10)], [st, _arc(R - 0.045, A - 0.022 + s * 0.022, A + s * 0.022, 0.03, 2.11)], [st, _arc(R - 0.045, A - hw + s * hw, A + s * hw, 0.03, 0.12)], [st, _arc(R - 0.045, A - hw + s * hw, A + s * hw, 2.05, 2.11)]]); n.position.y = Y[i]; two.append(n)
		gates.append(two)
	var r = R - 0.10; var bk = M._mat("black", null)
	cab = _mesh(self, [[M._mat("concr" if M.mats.has("concr") and not M.mats.concr.has("t") else "black", null), _disc(r, 0.012, true)], [bk, _disc(r, -0.10, false)], [st, _arc(r, 0, TAU, -0.10, 0.012, 48)], [st, _arc(r, 0, TAU, 2.32, 2.42, 48)], [M._mat("white", null), _disc(r, 2.33, false)], [bk, _disc(r, 2.42, true)], [M._mat("glow", null, true), _ring_flat(r * 0.55, r * 0.66, 2.322)],
		[M._mat("white", null), _arc(r - 0.03, A + 1.0, A + TAU - 1.0, 0.0, 0.80)], [st, _arc(r - 0.028, A + 1.0, A + TAU - 1.0, 0.0, 0.10)], [st, _arc(r - 0.05, A + 1.05, A + TAU - 1.05, 0.90, 0.94)], [st, _arc(r - 0.02, A + 0.72, A + 0.80, 0.0, 2.33)], [st, _arc(r - 0.02, A - 0.80, A - 0.72, 0.0, 2.33)], [st, _arc(r - 0.02, A + PI - 0.05, A + PI + 0.05, 0.0, 2.33)], [bk, _arc(r - 0.03, A + 0.86, A + 1.0, 0.95, 1.35)]])
	_plate()
	sign_.rotation.y = face(); lev = 0; car = mini(4, Y.size() - 1); open_at = car; at = Y[car]; _pose()
func _plate():   # a small dark plate with the number of the floor in light
	var bk = M._mat("black", null)
	sign_ = Node3D.new(); add_child(sign_); var pl = _box(sign_, Vector3(0.17, 0.20, 0.03), Vector3(0, 0, -0.004), bk); pl.name = "plate"; var lit = M._mat("neon", "#ffb84a", true)
	for b in [[0, 0.06, 1], [0.032, 0.03, 0], [0.032, -0.03, 0], [0, -0.06, 1], [-0.032, -0.03, 0], [-0.032, 0.03, 0], [0, 0, 1]]: bars.append(_box(sign_, Vector3(0.052, 0.011, 0.008) if b[2] else Vector3(0.011, 0.048, 0.008), Vector3(b[0], b[1], 0.013), lit))
func _closed(R):
	var hw = 0.45 / R; var br = M._mat("brass", null); var dk = M._mat("brass", "#7d5f3a"); var bk = M._mat("black", null); var wood = M._mat("oak", "#7a4a2c"); var pale = M._mat("oak", "#b98a5a")
	for i in Y.size():
		var t = Node3D.new(); add_child(t); tubes.append(t); var two = []
		for s in 2: var n = _leaf(self, R - 0.05, hw, s, dk, br); n.position.y = Y[i]; two.append(n)
		gates.append(two)
	var r = R - 0.09; var h0 = 0.50 / r; var z = A + h0; var y = A + TAU - h0; var L = [[M._mat("white", "#6e3f33" if look == "wood" else "#5d5148"), _disc(r, 0.012, true)], [bk, _disc(r, -0.10, false)], [br, _arc(r, 0, TAU, -0.10, 0.012, 48)], [br, _arc(r, z, y, 2.26, 2.42, 40)], [M._mat("white", "#efe4cc"), _disc(r, 2.36, false)], [bk, _disc(r, 2.42, true)], [M._mat("glow", null, true), _ring_flat(0.0, r * 0.34, 2.352)], [br, _ring_flat(r * 0.34, r * 0.40, 2.350)], [br, _arc(r, A - h0, A + h0, 2.14, 2.42)],
		[wood, _arc(r - 0.02, z, y, 0.0, 2.26, 40)], [br, _arc(r - 0.028, z, y, 0.0, 0.12, 40)], [br, _arc(r - 0.06, z + 0.1, y - 0.1, 0.92, 0.95, 40)], [bk, _arc(r - 0.03, A + 0.72, A + 0.86, 1.0, 1.42)]]
	for k in 9: var c = A + PI + (k - 4) * 0.52; L.append([pale, _arc(r - 0.026, c - 0.17, c + 0.17, 0.22, 0.84)]); L.append([pale, _arc(r - 0.026, c - 0.17, c + 0.17, 1.02, 2.10)]); L.append([br, _arc(r - 0.03, c - 0.012, c + 0.012, 1.02, 2.10)])
	if look == "steel":
		var st = M._mat("white", "#a2b0b8"); var w = M._mat("white", "#dfe9ee")
		L = [[M._mat("white", "#83898c"), _disc(r, 0.012, true)], [bk, _disc(r, -0.10, false)], [st, _arc(r, 0, TAU, -0.10, 0.012, 48)], [st, _arc(r, z, y, 2.26, 2.42, 40)], [M._mat("white", null), _disc(r, 2.36, false)], [bk, _disc(r, 2.42, true)], [M._mat("glow", null, true), _ring_flat(r * 0.58, r * 0.70, 2.352)], [st, _arc(r, A - h0, A + h0, 2.14, 2.42)],
			[w, _arc(r - 0.02, z, y, 0.0, 2.26, 40)], [st, _arc(r - 0.026, z, y, 0.0, 0.86, 40)], [st, _arc(r - 0.06, z + 0.1, y - 0.1, 0.92, 0.96, 40)], [bk, _arc(r - 0.03, A + 0.72, A + 0.86, 1.0, 1.42)]]
		for k in 6: var c = A + PI + (k - 2.5) * 0.78; L.append([bk, _arc(r - 0.032, c - 0.005, c + 0.005, 0.0, 2.26)])
	cab = _mesh(self, L); for s in 2: leaf.append(_leaf(cab, R - 0.085, hw, s, dk, br))
	if look == "steel": _plate(); sign_.rotation.y = face(); lev = 0; car = maxi(Y.size() - 2, 0); open_at = car; at = Y[car]; _pose(); return
	sign_ = Node3D.new(); add_child(sign_); _fan(sign_, 0.0, 0.25, 0.0, bk); _fan(sign_, 0.225, 0.25, 0.012, br); _fan(sign_, 0.0, 0.03, 0.02, br)
	for y9 in q.get("span", Y): var a = _dial(y9); var m = _box(sign_, Vector3(0.012, 0.035, 0.006), Vector3(sin(a) * 0.195, cos(a) * 0.195, 0.010), br); m.rotation.z = -a
	hand = Node3D.new(); hand.position.z = 0.016; sign_.add_child(hand); _box(hand, Vector3(0.012, 0.165, 0.005), Vector3(0, 0.0825, 0), M._mat("neon", "#ffb84a", true)); bars.clear()
	sign_.rotation.y = face(); lev = 0; car = maxi(Y.size() - 2, 0); open_at = car; at = Y[car]; _pose()
func _dial(y) -> float: var s = q.get("span", Y); return lerpf(-1.25, 1.25, clampf((y - s[-1]) / (s[0] - s[-1]), 0.0, 1.0))
func _fan(to, r0, r1, z, m):   # half a disc, standing up
	var P = PackedVector3Array(); var N = PackedVector3Array(); var F = PackedInt32Array(); var n = 28
	for i in n + 1: var a = PI * i / n; for r in [r0, r1]: P.append(Vector3(cos(a) * r, sin(a) * r, z)); N.append(Vector3(0, 0, 1))
	for i in n: var k = i * 2; F.append_array([k, k + 2, k + 1, k + 1, k + 2, k + 3])
	_mesh(to, [[m, [P, N, F]]])
func _leaf(to, r, hw, s, dk, br) -> MeshInstance3D:   # one leaf of a pair of bronze doors, with stepped ribs
	var a = A - hw + s * hw
	if look == "steel": var st = M._mat("white", "#a2b0b8"); return _mesh(to, [[st, _arc(r, a, a + hw, 0.0, 2.14)], [M._mat("black", null), _arc(r + 0.006, A - 0.006 + 0.006 * s, A + 0.006 * s, 0.0, 2.14)]])
	if look == "wood":   # oak doors, two panels in each leaf, a brass plate below
		var o = M._mat("oak", "#7a4a2c"); var o2 = M._mat("oak", "#94603a"); var W = [[o, _arc(r, a, a + hw, 0.0, 2.14)]]
		for e in [0.004, -0.004]:
			W.append([br, _arc(r + e, a, a + hw, 0.0, 0.16)])
			for v in [[0.26, 0.88], [1.0, 2.02]]: W.append([o2, _arc(r + e, a + 0.2 * hw, a + 0.8 * hw, v[0], v[1])])
		return _mesh(to, W)
	var L = [[dk, _arc(r, a, a + hw, 0.0, 2.14)], [br, _arc(r + 0.004, a, a + hw, 0.0, 0.14)], [br, _arc(r + 0.004, a, a + hw, 2.04, 2.14)], [br, _arc(r - 0.004, a, a + hw, 0.0, 0.14)]]
	for k in 5:
		var c = a + (0.10 + 0.2 * k) * hw; var e = k if s == 1 else 4 - k; L.append([br, _arc(r + 0.004, c - 0.010, c + 0.010, 0.14, 1.90 - 0.22 * e)]); L.append([br, _arc(r - 0.004, c - 0.010, c + 0.010, 0.14, 1.90 - 0.22 * e)])
	return _mesh(to, L)
func shaft(p) -> bool: return solid and not busy and absf(p.x - position.x) < float(q.r) + 0.05 and absf(p.z - position.z) < float(q.r) + 0.05
func hall(i) -> int: return rooms[cells.find(i)] if i in cells else i   # the elevator's own little room is no place to stay: you get the hall in front of it
func _box(to, z, p, m) -> MeshInstance3D: var n = MeshInstance3D.new(); var b = BoxMesh.new(); b.size = z; n.mesh = b; n.position = p; n.material_override = m; to.add_child(n); return n
const SEG = {"1": 0x06, "2": 0x5b, "3": 0x4f, "4": 0x66, "5": 0x6d, "6": 0x7d, "7": 0x07, "8": 0x7f, "9": 0x6f, "B": 0x7c, "C": 0x39, "G": 0x3d, "L": 0x38, "P": 0x73}   # the lit bars of each floor's sign
func _arc(r, a0, a1, y0, y1, n = 0) -> Array:   # a strip of wall, seen from both sides
	n = n if n else maxi(1, ceili(absf(a1 - a0) / 0.13)); var P = PackedVector3Array(); var N = PackedVector3Array(); var F = PackedInt32Array()
	for s in [1.0, -1.0]:
		var b = P.size()
		for i in n + 1:
			var a = lerpf(a0, a1, float(i) / n); var d = Vector3(cos(a), 0, sin(a)); var e = d * (r + 0.004 * s)
			P.append(e + Vector3(0, y0, 0)); P.append(e + Vector3(0, y1, 0)); N.append(d * s); N.append(d * s)
		for i in n: var k = b + i * 2; F.append_array([k, k + 1, k + 3, k, k + 3, k + 2] if s < 0 else [k, k + 3, k + 1, k, k + 2, k + 3])
	return [P, N, F]
func _disc(r, y, up) -> Array: return _ring_flat(0.0, r, y, up)
func _ring_flat(r0, r1, y, up = false) -> Array:
	var P = PackedVector3Array(); var N = PackedVector3Array(); var F = PackedInt32Array(); var n = 40; var s = 1.0 if up else -1.0
	for i in n + 1: var a = TAU * i / n; for r in [r0, r1]: P.append(Vector3(cos(a) * r, y, sin(a) * r)); N.append(Vector3(0, s, 0))
	for i in n: var k = i * 2; F.append_array([k, k + 1, k + 3, k, k + 3, k + 2] if up else [k, k + 3, k + 1, k, k + 2, k + 3])
	return [P, N, F]
func _mesh(to, L) -> MeshInstance3D:
	var m = ArrayMesh.new()
	for e in L:
		var a = []; a.resize(Mesh.ARRAY_MAX); a[Mesh.ARRAY_VERTEX] = e[1][0]; a[Mesh.ARRAY_NORMAL] = e[1][1]; var u = PackedVector2Array(); var c = PackedColorArray(); for v in e[1][0]: u.append(Vector2(v.x + v.z, v.y)); c.append(Color.WHITE)
		a[Mesh.ARRAY_TEX_UV] = u; a[Mesh.ARRAY_COLOR] = c; a[Mesh.ARRAY_INDEX] = e[1][2]; m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a); m.surface_set_material(m.get_surface_count() - 1, e[0])
	var n = MeshInstance3D.new(); n.mesh = m; to.add_child(n); return n
func _pose():
	cab.position.y = at; if not seen.is_empty(): see(seen, vis)
	if hand: hand.rotation.z = -_dial(at)
	else: var g = _seg(level(at)); for i in 7: bars[i].visible = (g >> i) & 1 == 1
	for s in leaf.size(): var o = gap if open_at >= 0 and absf(at - Y[open_at]) < 0.01 else 0.0; leaf[s].rotation.y = (1.0 if s == 0 else -1.0) * o * o * (3.0 - 2.0 * o) * 0.46
	for i in gates.size():
		var o = gap if i == open_at else 0.0; o = o * o * (3.0 - 2.0 * o); var hw = (0.45 if solid else 0.43) / float(q.r)
		for s in 2: gates[i][s].rotation.y = (1.0 if s == 0 else -1.0) * o * hw * 0.98
func see(now, v_):   # only what can be seen from here is drawn
	var any = false; seen = now; vis = v_; var near = -1
	for i in Y.size():
		var v = vis and now[rooms[i]] == 1; tubes[i].visible = v; gates[i][0].visible = v; gates[i][1].visible = v; any = any or v and absf(Y[i] - at) < 3.6
		if v and (near < 0 or absf(Y[i] + 1.5 - M.cam.global_position.y) < absf(Y[near] + 1.5 - M.cam.global_position.y)): near = i
	sign_.visible = near >= 0; var a = float(q.r) + (0.178 if solid else 0.012)
	if near >= 0: sign_.position = Vector3(cos(A) * a, Y[near] + (2.30 if solid else 2.34), sin(A) * a)
	cab.visible = any or (busy and vis and not plan.is_empty() and plan[0][0] in ["in", "shut", "ride", "open", "out", "away"])   # you are standing in it
func _seg(i) -> int: return SEG.get(str(q.tags[i]) if q.has("tags") else str(i + 1), 0x40)   # which of the seven bars are lit
func level(y) -> int:
	var b = 0
	for i in Y.size(): if absf(Y[i] - y) < absf(Y[b] - y): b = i
	return b
func hit(o: Vector3, d: Vector3) -> float:   # where a finger meets the shaft, on a floor that shows
	var a = Vector2(o.x - position.x, o.z - position.z); var b = Vector2(d.x, d.z); var R = float(q.r); var k = b.length_squared(); if k < 1e-6: return 1e9
	var h = a.dot(b); var c = h * h - k * (a.length_squared() - R * R); if c < 0.0: return 1e9
	var t = (-h - sqrt(c)) / k; if t < 0.0: return 1e9
	var y = o.y + d.y * t
	for i in Y.size(): if M.st[rooms[i]] == 1 and y > Y[i] and y < Y[i] + 2.9: return t
	return 1e9
func stop(r): if not busy: lev = rooms.find(r)   # you arrive on foot: the cab stays where it was
func face() -> float: return atan2(cos(A), sin(A))   # looking back at its door
func ahead(i) -> float:   # stepping out, you look toward the first room of that floor
	var e = out(i, 1.46); var o = face() + PI; var best = o; var bd = 9.0
	for d in M.R.doors:
		if int(d.a) != rooms[i] and int(d.b) != rooms[i]: continue
		var m = (float(d.p) + float(d.q)) * 0.5; var z = int(d.wa) % 2 == 0; var g = atan2(e.x - (m if z else float(d.at)), e.z - (float(d.at) if z else m))
		if not q.has("span"): return g
		if absf(angle_difference(g, o)) < bd: bd = absf(angle_difference(g, o)); best = g   # a landing with many doors: the one most nearly straight ahead
	return best
func ask():   # in walking mode the cab comes to you first, opens, and then asks where to
	if M.vm != "walk": M.emit("lift", {"names": q.names, "tags": q.get("tags"), "at": rooms.find(M.cur), "open": 1}); return
	if busy: return
	var here = level(M.gt.y - EYE); _still(); plan = _come(here); plan.append(["ask", here, 0.0]); M.emit("lift", {"busy": 1, "call": int(car != here)}); _next()
func _still(): M.pose.reset(); M.goal = null; M.stick = Vector2(); busy = true
func _come(here) -> Array:
	var p = []; var far = Vector2(M.gt.x - position.x, M.gt.z - position.z).length() - 1.75
	if far > 0.0: p.append(["to", here, clampf(far * 0.5, 0.6, 2.5)])
	if car != here: p.append(["cab", here, clampf(2.0 + 0.35 * absi(here - car), 2.4, 4.6) if not solid else 2.6])
	if car != here or open_at != here or gap < 1.0: p.append(["open", here, 0.7])
	return p
func by() -> bool:   # is a walker standing at its door
	var v = Vector2(M.gt.x - position.x, M.gt.z - position.z); var i = level(M.gt.y - EYE); return absf(Y[i] - M.gt.y + EYE) < 0.3 and v.length() < 1.75 and absf(angle_difference(v.angle(), A)) < 0.6
func out(i, r) -> Vector3: return position + Vector3(cos(A) * r, Y[i] + EYE, sin(A) * r)
func go(i):
	i = clampi(int(i), 0, Y.size() - 1)
	if busy: return
	if M.vm != "walk":
		lev = i; car = i; at = Y[i]; open_at = i; gap = 1.0; _pose(); M._hop(rooms[i]); return
	_still(); var here = level(M.gt.y - EYE); plan = _come(here)
	plan.append(["in", here, 1.0]); plan.append(["shut", here, 0.7]); plan.append(["ride", i, 1.2 + 0.13 * absf(Y[i] - Y[here]) if solid else 1.0 + 0.75 * absi(i - here)]); plan.append(["open", i, 0.7]); plan.append(["out", i, 1.0]); _next()
	M.emit("lift", {"busy": 1, "to": i})
func leave(way):   # to a floor that is in another part of the building: the doors close, the cab sets off, and the page brings the other part
	if busy: return
	if M.vm != "walk": M.emit("lift", {"gone": 1}); return
	_still(); var here = level(M.gt.y - EYE); plan = _come(here); plan.append(["in", here, 1.0]); plan.append(["shut", here, 0.7]); plan.append(["away", signf(way), 1.3]); _next(); M.emit("lift", {"busy": 1, "to": here})
func arrive(y):   # and there you come out of it
	var i = level(float(y)); _still(); car = i; lev = i; at = Y[i]; open_at = i; gap = 0.0; M.gt = out(i, -0.12); M.tgt = M.gt; M.gy = face() + PI; M.gp = 0.0; M.yaw = M.gy; M.pitch = 0.0; _pose(); plan = [["open", i, 0.9], ["out", i, 1.0]]; _next(); M.emit("lift", {"busy": 1}); M.emit("lift", {"ding": 1})
func _turn(y, dt): var k = 1.0 - exp(-dt * 3.5); M.gy += angle_difference(M.gy, y) * k; M.gp = lerpf(M.gp, 0.0, k)
var T = 0.0; var a0 = 0.0; var p0 = Vector3()
func _next():
	T = 0.0; a0 = at; p0 = M.gt
	if plan.is_empty(): busy = false; told = false; M.emit("lift", {"busy": 0, "at": lev}); return
	if plan[0][0] == "ask": plan.clear(); busy = false; told = false; M.emit("lift", {"busy": 0}); M.emit("lift", {"names": q.names, "tags": q.get("tags"), "at": lev, "open": 1}); return
	if plan[0][0] == "away": open_at = -1
	if plan[0][0] in ["cab", "ride"]: open_at = -1; car = plan[0][1]
	if plan[0][0] == "open": open_at = plan[0][1]; gap = 0.0
func tick(dt):
	if not busy:
		var b = M.vm == "walk" and by()
		if b != told: told = b; M.emit("lift", {"near": int(b)})
		return
	var e = plan[0]; T += dt / maxf(e[2], 0.01); var t = minf(T, 1.0); var s = t * t * (3.0 - 2.0 * t); M.wake = 30; M.stroll = 0.3
	match e[0]:
		"to": M.gt = p0.lerp(out(e[1], 1.5), s); _turn(face(), dt)
		"cab":   # it glides in from its own floor, slowing down; you look toward where it comes from
			at = lerpf(Y[e[1]], a0, pow(1.0 - t, 3.0)); lev = e[1]; _turn(face(), dt * 1.4); var d = at - Y[e[1]]; M.gp = lerpf(M.gp, -0.30 if solid else -clampf(d * 0.2, -0.42, 0.42), 1.0 - exp(-dt * 5.0))
		"open": gap = t; _turn(face() if plan.size() > 1 and plan[1][0] != "out" else M.gy, dt * 1.4)
		"shut": gap = 1.0 - t; _turn(face() + PI, dt)
		"in": M.gt = p0.lerp(out(e[1], -0.12), s); _turn(face(), dt)
		"ride": _turn(face() + PI, dt if t < 0.4 else 0.0); at = lerpf(a0, Y[e[1]], s); M.gt = out(0, -0.12); M.gt.y = at + EYE; M.tgt = M.gt; lev = e[1]
		"away": _turn(face() + PI, dt); at = a0 + float(e[1]) * 0.75 * t * t; M.gt = out(0, -0.12); M.gt.y = at + EYE; M.tgt = M.gt
		"out": M.gt = p0.lerp(out(e[1], 1.46), s); _turn(ahead(e[1]), dt * 1.6)
	if e[0] in ["in", "out", "to"]: M.tgt = M.gt
	_pose()
	if T >= 1.0:
		if e[0] == "away": plan = [["away", e[1], 1e9]]; a0 = at - 0.0; T = 0.0; M.emit("lift", {"gone": 1, "j": M.still()}); return
		if e[0] in ["cab", "ride"]: M.emit("lift", {"ding": 1})
		plan.pop_front(); _next()
