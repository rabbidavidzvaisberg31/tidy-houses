extends Node3D
# An elevator in a glass shaft: tap it, choose a floor, ride. In walking mode you are carried along; otherwise you simply hop to that floor.
var M; var q; var Y = []; var rooms = []; var A = 0.0; var cab; var lev = 0; var at = 0.0; var gates = []; var tubes = []; var open_at = 0; var gap = 1.0; var busy = false; var plan = []; var told = false
const EYE = 1.55
func setup(m, d):
	M = m; q = d; A = float(d.a); rooms = d.rooms.map(func(x): return int(x)); Y = rooms.map(func(r): return M.RM[r].lo.y); position = Vector3(d.cx, 0, d.cz); var R = float(d.r); at = Y[0]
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
		[st, _arc(r - 0.05, A + 1.05, A + TAU - 1.05, 0.90, 0.94)], [st, _arc(r - 0.02, A + 0.72, A + 0.80, 0.0, 2.33)], [st, _arc(r - 0.02, A - 0.80, A - 0.72, 0.0, 2.33)], [st, _arc(r - 0.02, A + PI - 0.05, A + PI + 0.05, 0.0, 2.33)], [bk, _arc(r - 0.03, A + 0.86, A + 1.0, 0.95, 1.35)]])
	lev = 0; _pose()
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
	cab.position.y = at
	for i in gates.size():
		var o = gap if i == open_at else 0.0; o = o * o * (3.0 - 2.0 * o); var hw = 0.43 / float(q.r)
		for s in 2: gates[i][s].rotation.y = (1.0 if s == 0 else -1.0) * o * hw * 0.98
func see(now, vis):   # only what can be seen from here is drawn
	var any = false
	for i in Y.size():
		var v = vis and now[rooms[i]] == 1; tubes[i].visible = v; gates[i][0].visible = v; gates[i][1].visible = v; any = any or v and absf(Y[i] - at) < 3.6
	cab.visible = any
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
func stop(r): if not busy: lev = rooms.find(r); at = Y[lev]; open_at = lev; gap = 1.0; _pose()   # it waits where you arrive
func face() -> float: return atan2(cos(A), sin(A))   # looking back at its door
func ahead(i) -> float:   # stepping out, you look toward the first room of that floor
	var e = out(i, 1.46)
	for d in M.R.doors:
		if int(d.a) != rooms[i] and int(d.b) != rooms[i]: continue
		var m = (float(d.p) + float(d.q)) * 0.5; var z = int(d.wa) % 2 == 0; return atan2(e.x - (m if z else float(d.at)), e.z - (float(d.at) if z else m))
	return face() + PI
func ask(): M.emit("lift", {"names": q.names, "at": level(M.gt.y - 1.0) if M.vm == "walk" else rooms.find(M.cur), "open": 1})
func by() -> bool:   # is a walker standing at its door
	var v = Vector2(M.gt.x - position.x, M.gt.z - position.z); var i = level(M.gt.y - EYE); return absf(Y[i] - M.gt.y + EYE) < 0.3 and v.length() < 1.75 and absf(angle_difference(v.angle(), A)) < 0.6
func out(i, r) -> Vector3: return position + Vector3(cos(A) * r, Y[i] + EYE, sin(A) * r)
func go(i):
	i = clampi(int(i), 0, Y.size() - 1)
	if busy: return
	if M.vm != "walk":
		lev = i; at = Y[i]; open_at = i; gap = 1.0; _pose(); M._hop(rooms[i]); return
	M.pose.reset(); M.goal = null; M.stick = Vector2(); busy = true; var here = level(M.gt.y - EYE)
	plan = []
	if here != lev or gap < 1.0:
		if here != lev: at = Y[here] + clampf(at - Y[here], -2.4, 2.4)   # it was not far
		plan.append(["cab", here, 1.1 if here != lev else 0.0]); plan.append(["open", here, 0.7])
	plan.append(["in", here, 1.0]); plan.append(["shut", here, 0.7]); plan.append(["ride", i, 1.0 + 0.75 * absi(i - here)]); plan.append(["open", i, 0.7]); plan.append(["out", i, 1.0]); _next()
	M.emit("lift", {"busy": 1, "to": i})
func _turn(y, dt): var k = 1.0 - exp(-dt * 3.5); M.gy += angle_difference(M.gy, y) * k; M.gp = lerpf(M.gp, 0.0, k)
var T = 0.0; var a0 = 0.0; var p0 = Vector3()
func _next():
	T = 0.0; a0 = at; p0 = M.gt
	if plan.is_empty(): busy = false; told = false; M.emit("lift", {"busy": 0, "at": lev}); return
	if plan[0][0] in ["cab", "ride"]: open_at = -1
	if plan[0][0] == "open": open_at = plan[0][1]; gap = 0.0
func tick(dt):
	if not busy:
		var b = M.vm == "walk" and by()
		if b != told: told = b; M.emit("lift", {"near": int(b)})
		return
	var e = plan[0]; T += dt / maxf(e[2], 0.01); var t = minf(T, 1.0); var s = t * t * (3.0 - 2.0 * t); M.wake = 30; M.stroll = 0.3
	match e[0]:
		"cab": at = lerpf(a0, Y[e[1]], s)
		"open": gap = t
		"shut": gap = 1.0 - t; _turn(face() + PI, dt)
		"in": M.gt = p0.lerp(out(e[1], -0.12), s); _turn(face(), dt)
		"ride": _turn(face() + PI, dt if t < 0.4 else 0.0); at = lerpf(a0, Y[e[1]], s); M.gt = out(0, -0.12); M.gt.y = at + EYE; M.tgt = M.gt; lev = e[1]
		"out": M.gt = p0.lerp(out(e[1], 1.46), s); _turn(ahead(e[1]), dt * 1.6)
	if e[0] == "in" or e[0] == "out": M.tgt = M.gt
	_pose()
	if T >= 1.0: plan.pop_front(); _next()
