extends Node3D
# driving: the golf cart, which stands where it was left, every car, truck and motorcycle in the street or a yard, and (with helm.gd) every boat that lies in the water
var S; var M; var on = false; var v = 0.0; var st = 0.0; var a = 0.0; var y = 0.0; var tip = 0.0; var wh: Node3D; var near = false; var stuck = 0.0; var hum = -1.0
const WH = preload("res://wheels.gd").W
var nd: Node3D = self; var car = {}   # what is being driven: the cart itself, or something else with wheels {n, id, key or u}
var fast = 9.5; var base = 1.78; var ax = -0.86; var R = PackedVector2Array(); var cuts = {}; var parts = []; var spin = 0.0; var roll = 0.0; var tk = 0.0; var nearby = -1.0; var cand = null; var look_ = 0.0; var grip = {}
const HB = preload("res://beams.gd").B; var lit = []; var beam = 0.0   # head and tail lights
const EYE = Vector3(0.27, 1.53, -0.24); const DZ = 0.0855; const BACK = 3.0
func start(s, d):
	S = s; M = s.M; var b = Node3D.new(); add_child(b); ms.append_array(S._piece(b, "gc_body", d.get("c"), {}, true))
	wh = Node3D.new(); var h = Node3D.new(); h.position = Vector3(0.27, 0.97, 0.32 + DZ); h.rotation.x = 0.62; add_child(h); h.add_child(wh)
	var w = Node3D.new(); w.position = Vector3(0, -0.179, 0.102); wh.add_child(w); ms.append_array(S._piece(w, "gc_whl", null, {}, false)); if w.get_child_count() > 1: w.get_child(1).queue_free()   # no shadow of its own
	keep(); put(Vector3(d.at[0], d.get("y", -99.0), d.at[1]), d.yaw)
	on = true; var stay = may_stay(); on = false   # (standing, it would count as in its own way)
	if not stay: home(position)   # something was built there since
	S.relight()
var ms = []; var room = false; var hm_ = null
func helm():   # the water
	if hm_ == null: hm_ = load("res://helm.gd").new().setup(S, M, self)
	return hm_
func keep(): S.tmat.append_array(ms)   # the street's things were laid out anew: stay among those that are lit
func put(p: Vector3, turn: float):
	a = turn; var g = S.hill(p); y = S._floor(p, maxf(g, p.y) + 0.4); if y > 90.0: y = g
	position = Vector3(p.x, y, p.z); rotation = Vector3(0, a, 0)
func home(p: Vector3):   # to the side of the nearest road
	var r = S._road(p); var d = S._along(r); var q = r + d.cross(Vector3.UP) * 2.3; put(q, atan2(d.x, d.z))
func ahead() -> Vector3: return Vector3(sin(a), 0, cos(a))
func inside(p: Vector3) -> bool: var l = (p - position).rotated(Vector3.UP, -rotation.y); return absf(l.x) < 0.95 and l.z < 1.75 and l.z > -1.75
func hit(o: Vector3, d: Vector3) -> bool: var i = global_transform.affine_inverse(); return AABB(Vector3(-0.7, 0, -1.5), Vector3(1.4, 2.0, 3.0)).intersects_ray(i * o, i.basis * d) != null
func _foot():   # the points underneath that must stand free on fairly level ground
	R = PackedVector2Array([Vector2(0, 0), Vector2(0.42, 1.2), Vector2(-0.42, 1.2), Vector2(0.42, -1.2), Vector2(-0.42, -1.2), Vector2(0.45, 0), Vector2(-0.45, 0)])
	if car.is_empty(): return
	var s = M.assets[car.id]; var x = maxf(s.sp.x * 0.5 - 0.42, 0.04); var z0 = s.lo.z + 0.32; var z1 = s.lo.z + s.sp.z - 0.32; R.resize(1); var n = maxi(1, ceili((z1 - z0) / 1.3))
	for i in n + 1: var z = lerpf(z0, z1, float(i) / n); R.append(Vector2(x, z)); R.append(Vector2(-x, z))
	if x > 0.7: R.append(Vector2(0, z0)); R.append(Vector2(0, z1))
func free_at(p: Vector3, turn: float, from: float) -> bool:   # every corner on level ground, and nothing in the way
	var lo = 99.0; var hi = -99.0; var sl = -tan(tip) if on else 0.0
	if R.is_empty(): _foot()
	for q in R:
		var w = p + Vector3(q.x, 0, q.y).rotated(Vector3.UP, turn); var g = from + sl * q.y; var f = S._floor(w, g)
		if f > 90.0 or absf(f - g) > 0.32 + (0.12 if f > g else 0.3) * maxf(0.0, absf(q.y) - 1.2) or S._blocked(w, f): return false   # over the brow of a hill the ends hang free
		f -= sl * q.y; lo = minf(lo, f); hi = maxf(hi, f)
	return hi - lo < 0.55 + 0.25 * maxf(0.0, R[R.size() - 1].y - 1.2)
func may_stay() -> bool:   # where it was driven to is good enough, tight or not, unless it now stands inside something
	var n = 0
	for q in [Vector3(0, 0, 0), Vector3(0, 0, 0.8), Vector3(0, 0, -0.8), Vector3(0.4, 0, 0), Vector3(-0.4, 0, 0)]:
		var w = position + q.rotated(Vector3.UP, a); var f = S._floor(w, y + 0.2)
		if f > 90.0 or S._blocked(w, f): n += 1
	return n < 3
func come():   # called from afar: it draws up beside you
	for r in 60:
		for j in 12:
			var p = Vector3(S.gt.x, S.fy, S.gt.z) + Vector3(0, 0, 0.3 * r).rotated(Vector3.UP, j * TAU / 12.0)
			for t in [S.gy + PI, S.gy + PI * 0.5, S.gy]:
				if free_at(p, t, S.fy): y = S.fy; put(p, t); return
			if r == 0: break
func get_in(c = null):   # c: something other than the golf cart
	car = {} if c == null else c; R.clear(); fast = 9.5; base = 1.78; ax = -0.86; parts = []; roll = 0.0; tip = 0.0; grip = {}; nd = self if c == null else c.n
	if c == null:
		a = rotation.y; y = position.y
		if Vector2(S.gt.x - position.x, S.gt.z - position.z).length() > 14.0: on = true; come(); on = false
	elif c.has("b"):
		var f = nd.global_basis.z; a = atan2(f.x, f.z); hum = -1.0; look_ = 0.0; helm().start(c.id)
		if nd.has_meta("tb"): S.tbox.erase(nd.get_meta("tb"))
		if c.has("u"): S.yd.it[c.u].drv = true; grip = S.yd._grip(c.u); S.yd._world()
	else:
		_foot(); _wheels(); var f = nd.global_basis.z; a = atan2(f.x, f.z); y = nd.global_position.y; tip = -asin(clampf(f.y, -0.5, 0.5))
		if nd.has_meta("tb"): S.tbox.erase(nd.get_meta("tb"))
		if c.has("u"): S.yd.it[c.u].drv = true; grip = S.yd._grip(c.u); S.yd._world()
	aim = []; bk = 0.0; stuck = 0.0; zip = 1.0; clt = [-1.0, -1.0]; on = true; v = 0.0; st = 0.0; S.goal = null; S.way = []; S.face = null; S.gy = a + PI + (hm_.off if c != null and c.has("b") else 0.0); S.gp = 0.16 if c == null else 0.10 if c.has("b") and not hm_.big else 0.24; near = false; seat(); M.emit("cart", {"on": true, "at": [position.x, position.z], "y": position.y, "yaw": rotation.y, "id": car.get("id", ""), "b": car.has("b"), "big": car.has("hs")})
func seat():
	S.fy = y
	if car.is_empty(): S.gt = global_transform * EYE; return
	if car.has("b"): hm_.seat(); return
	var s = M.assets[car.id].sp; var lw = S.pit(nd.global_position); var c = nd.global_position + Vector3(0, s.y * 0.7 + 0.5, 0); var u = minf(S.gp, 0.02) if lw else S.gp; var d = Vector3(sin(S.gy) * cos(u), sin(u), cos(S.gy) * cos(u))   # below a house the view stays under its ceiling
	var far = s.z * 0.75 + 3.0; var r = s.z * 0.5 + 0.2
	while r < far:   # from behind, as far back as nothing stands between
		var p = c + d * (r + 0.4)
		if p.y < S.hill(p) + 0.5 or S._blocked(p, p.y - 1.0): break
		r += 0.4
	look_ = lerpf(look_, minf(r, far), 0.12) if look_ > 0.0 else minf(r, far); S.gt = c + d * look_; S.gt.y = maxf(S.gt.y, S.hill(S.gt) + 0.6)
func _beams(dt: float):   # they come on by themselves when it gets dark
	var id = car.get("id", "gc_body"); var h = hm_.lamp() if car.has("b") else HB.get(id); var to = smoothstep(0.12, 0.5, S.nt) if h != null and on else 0.0; beam = move_toward(beam, to, dt * 2.5); var tw = Basis(Vector3.UP, hm_.off if car.has("b") else 0.0)
	if beam > 0.0 and lit.is_empty():
		for k in 2:
			if h[k] == null: continue
			for s in ([1.0, -1.0] if h[k][0] > 0.0 else [0.0]):
				var g = MeshInstance3D.new(); var q = QuadMesh.new(); q.size = Vector2.ONE * (1.1 if k == 0 else 0.7); g.mesh = q; var m = S.sm("glow"); m.set_shader_parameter("gc", Vector3(2.6, 2.4, 2.0) if k == 0 else Vector3(1.6, 0.10, 0.05)); g.material_override = m; g.position = tw * Vector3(h[k][0] * s, h[k][1], h[k][2]); nd.add_child(g); lit.append([g, m])
	for e in lit: if is_instance_valid(e[0]): e[1].set_shader_parameter("nt", beam)
	if beam <= 0.0: _dark(); return
	var b = nd.global_basis.orthonormalized() * tw; var p = nd.global_position + b * Vector3(0, h[0][1], h[0][2]); var f = b.z
	RenderingServer.global_shader_parameter_set("d_hl", Vector4(p.x, p.y, p.z, beam)); RenderingServer.global_shader_parameter_set("d_hf", Vector4(f.x, f.y, f.z, h[0][0]))
func _dark():
	for e in lit: if is_instance_valid(e[0]): e[0].queue_free()
	lit = []; beam = 0.0; RenderingServer.global_shader_parameter_set("d_hl", Vector4.ZERO)
func get_out(ask = false):   # ask: from a boat only where there is somewhere to step to; otherwise it goes back to where it lay
	if car.has("b"):
		if hm_.big: _berth(); return
		var l = hm_.land()
		if l == null and ask: hm_.said = 0.0; hm_.say("land"); return
		var c0 = car; var n0 = nd; tip = 0.0; roll = 0.0; y = hm_.afloat(car.id, nd.global_position)
		if l == null: hm_.back()
		else: nd.global_position.y = y; _pose(0.0)
		_dark(); hm_.stop(); on = false; v = 0.0; st = 0.0; S.goal = null; S.way = []; look_ = 0.0; var o1 = n0.global_position; var a1 = a
		if n0.has_meta("tb"): var e = n0.get_meta("tb"); e[0] = n0.global_transform.affine_inverse(); S.tbox.append(e)
		if c0.has("u"): S.yd.it[c0.u].erase("drv"); S.yd._world()
		if l != null: S.fy = l.y; S.gt = Vector3(l.x, l.y + 1.62, l.z); S.gy = atan2(l.x - o1.x, l.z - o1.z)
		car = {}; nd = self; R.clear(); S.tgt = S.gt; S.gp = 0.0; S.hulls(); _said(c0, o1, a1, 0.0); return
	_dark(); _whole(); on = false; v = 0.0; wh.rotation.z = 0.0; st = 0.0; S.goal = null; S.way = []; look_ = 0.0; var c = car; var s = Vector3(1.51, 1.9, 2.98) if c.is_empty() else M.assets[c.id].sp
	if not c.is_empty():
		roll = 0.0; _pose(0.0)
		for w in parts: w[1].rotation.y = 0.0
		if nd.has_meta("tb"): var e = nd.get_meta("tb"); e[0] = nd.global_transform.affine_inverse(); S.tbox.append(e)
		if c.has("u"): S.yd.it[c.u].erase("drv"); S.yd._world()
	var o = nd.global_position; var x = s.x * 0.5 + 0.6; var z = s.z * 0.5 + 0.7; car = {}; nd = self; R.clear()
	for q in [Vector3(x, 0, 0), Vector3(-x, 0, 0), Vector3(x, 0, -1.0), Vector3(-x, 0, -1.0), Vector3(x, 0, 1.0), Vector3(-x, 0, 1.0), Vector3(0, 0, -z), Vector3(0, 0, z)]:
		var p = o + q.rotated(Vector3.UP, a); var f = S._floor(p, y)
		if f < 90.0 and absf(f - y) < 0.5 and not S._blocked(p, f): S.fy = f; S.gt = Vector3(p.x, f + 1.62, p.z); break
	if not c.is_empty() and S.gt.distance_to(o) > z + 2.5: S.gt = o + Vector3(x, 0, 0).rotated(Vector3.UP, a); S.fy = y; S.gt.y = y + 1.62
	S.tgt = S.gt; S.gp = 0.0; _said(c, o, a, tip)
func _berth():   # a large boat goes home by itself, and you wait for it on the pier
	var s = hm_.ship_; var c = car; var h = c.hs; var g = S.GANG[h.kind]; var w = Transform3D(Basis(Vector3.UP, h.a), Vector3(h.x, 0, h.z)); var p = w * Vector3((g[0] + g[1]) * 0.5, 0, g[3] + 1.6); p.y = 0.9; var f = S._floor(p, 0.9); if f > 90.0: f = float(S.TOWN.pier[4])
	tip = 0.0; roll = 0.0; _dark(); hm_.stop(); on = false; v = 0.0; st = 0.0; S.goal = null; S.way = []; look_ = 0.0; s.home(nd); car = {}; nd = self; R.clear()
	S.fy = f; S.gt = Vector3(p.x, f + 1.62, p.z); S.gy = atan2(p.x - h.x, p.z - h.z); S.tgt = S.gt; S.gp = 0.0; _said({}, p, 0.0, 0.0)
func _said(c, o: Vector3, turn: float, tilt: float):   # tell the page where it stands now, so that it stays there
	var d = {"on": false, "at": [position.x, position.z], "y": position.y, "yaw": rotation.y}
	if c.has("u"): var h = S.yd.it[c.u].h; d.yard = h; d.i = S.yd.rows(h)
	elif c.has("key"): d.key = c.key; d.to = [o.x, o.y, o.z, turn, tilt]
	M.emit("cart", d); near = false; cand = null; a = rotation.y; y = position.y; tip = 0.0

# ---------- cars, trucks and motorcycles
func cars() -> Array:   # everything with wheels that stands about, and the boats that are in the water
	var o = []; var B = helm().W
	for n in S.things: if is_instance_valid(n) and n.has_meta("key") and WH.has(n.get_meta("id")): o.append({"n": n, "id": n.get_meta("id"), "key": n.get_meta("key")})
	for n in S.things: if is_instance_valid(n) and n.has_meta("key") and B.has(n.get_meta("id")) and _wet(n, n.get_meta("id")): o.append({"n": n, "id": n.get_meta("id"), "key": n.get_meta("key"), "b": true})
	for u in S.yd.it: var e = S.yd.it[u]; if B.has(e.id) and M.assets.has(e.id) and e.n.get_child_count() and _wet(e.n, e.id): o.append({"n": e.n, "id": e.id, "u": u, "b": true})
	for h in S.H: if hm_.DECK.has(h.get("kind", "")) and S.lotn.has(h.get("at", "")) and not (S.sail >= 0.0 and S.sailk == h.at): o.append({"n": S.pivot(h), "id": h.kind, "h": h.id, "hs": h, "b": true})
	for u in S.yd.it: var e = S.yd.it[u]; if WH.has(e.id) and M.assets.has(e.id) and e.n.get_child_count(): o.append({"n": e.n, "id": e.id, "u": u})
	return o
func _wet(n, id) -> bool: var p = S.loc(n.global_transform).origin; return absf(hm_.afloat(id, p) - p.y) < 0.3
func gap(c, p: Vector3) -> float:   # how far p is from its sides
	var l = c.n.global_transform.affine_inverse() * p
	if c.has("hs"): var w = hm_.W[c.id]; return Vector2(maxf(0.0, maxf(-w[5] - l.x, l.x + w[4])), maxf(0.0, absf(l.z) - w[3])).length() if l.y > -2.5 and l.y < 9.0 else 99.0
	var s = M.assets[c.id]
	return Vector2(maxf(0.0, absf(l.x - s.lo.x - s.sp.x * 0.5) - s.sp.x * 0.5), maxf(0.0, absf(l.z - s.lo.z - s.sp.z * 0.5) - s.sp.z * 0.5)).length() if absf(l.y - 1.6) < 1.6 else 99.0
func tapped(o: Vector3, d: Vector3):   # a vehicle under the finger, close enough to get into
	for c in cars():
		if c.has("hs"): continue
		var s = M.assets[c.id]; var i = c.n.global_transform.affine_inverse()
		if gap(c, S.gt) < 3.5 and AABB(s.lo, s.sp).intersects_ray(i * o, i.basis * d) != null: return c
	return null
func _wheels():   # take the wheels off the model, so that they can turn
	var id = car.id; var w = WH[id][1]; fast = WH[id][0]; ax = w[0][2]; base = maxf(0.8, w[-1][2] - ax); var mi = nd.get_child(0)
	if not mi is MeshInstance3D: mi = mi.get_child(0)
	if not cuts.has(id): cuts[id] = _cut(M.assets[id].mesh, w)
	var q = cuts[id]; if q == null: return
	car.mi = mi; car.old = mi.mesh; var mats = []
	for i in mi.mesh.get_surface_count(): mats.append(mi.get_surface_override_material(i))
	mi.mesh = q[0]
	for i in mats.size(): mi.set_surface_override_material(i, mats[i])
	for i in w.size():
		var p = Node3D.new(); mi.add_child(p); p.position = Vector3(w[i][0], w[i][1], w[i][2]); var m = MeshInstance3D.new(); m.mesh = q[1][i][0]; p.add_child(m); parts.append([m, p, w[i][3], w[i][2] > ax + base * 0.6])
		for j in q[1][i][1].size(): m.set_surface_override_material(j, mats[q[1][i][1][j]])
func _whole():   # and put them back
	if not car.has("mi") or not is_instance_valid(car.mi): return
	var mats = []; for i in car.mi.mesh.get_surface_count(): mats.append(car.mi.get_surface_override_material(i))
	car.mi.mesh = car.old
	for i in mats.size(): car.mi.set_surface_override_material(i, mats[i])
	for w in parts: w[1].queue_free()
	parts = []
func _cut(mesh, W):
	var body = ArrayMesh.new(); var o = []; for w in W: o.append([ArrayMesh.new(), []])
	for s in mesh.get_surface_count():
		var A = mesh.surface_get_arrays(s); var P = A[Mesh.ARRAY_VERTEX]; var I = A[Mesh.ARRAY_INDEX]; var at = PackedByteArray(); at.resize(P.size()); var any = false
		for k in W.size():
			var w = W[k]; var hw = w[4] * 0.5 + 0.025; var r2 = (w[3] + 0.012) * (w[3] + 0.012)
			for i in P.size():
				var p = P[i]
				if absf(p.x - w[0]) < hw:
					var dy = p.y - w[1]; var dz = p.z - w[2]
					if dy * dy + dz * dz < r2: at[i] = k + 1; any = true
		if not any: body.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, A); continue
		var L = []; for k in W.size() + 1: L.append(PackedInt32Array())
		for i in range(0, I.size(), 3):
			var k = at[I[i]]
			if at[I[i + 1]] != k or at[I[i + 2]] != k: k = 0
			L[k].append(I[i]); L[k].append(I[i + 1]); L[k].append(I[i + 2])
		if L[0].is_empty(): L[0] = PackedInt32Array([0, 0, 0])   # a part keeps its place in the list
		A[Mesh.ARRAY_INDEX] = L[0]; body.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, A)
		for k in W.size():
			if L[k + 1].is_empty(): continue
			var B = A.duplicate(); var c = Vector3(W[k][0], W[k][1], W[k][2]); var m = {}; var Q = PackedVector3Array(); var J = PackedInt32Array(); var from = PackedInt32Array()
			for i in L[k + 1]:
				if not m.has(i): m[i] = Q.size(); Q.append(P[i] - c); from.append(i)
				J.append(m[i])
			for t in B.size():
				if B[t] == null or t == Mesh.ARRAY_VERTEX or t == Mesh.ARRAY_INDEX: continue
				var n = B[t].size() / P.size(); var D = B[t].duplicate(); D.resize(from.size() * n)
				for i in from.size(): for j in n: D[i * n + j] = B[t][from[i] * n + j]
				B[t] = D
			B[Mesh.ARRAY_VERTEX] = Q; B[Mesh.ARRAY_INDEX] = J; o[k][0].add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, B); o[k][1].append(s)
	return [body, o]
func _pose(dt: float):   # the thing itself, and what lies on it
	if car.is_empty(): rotation = Vector3(tip, a, 0); return
	nd.global_basis = Basis.from_euler(Vector3(tip, a, roll))
	if car.has("u"):
		var e = S.yd.it[car.u]; var b = nd.basis; e.sl = Basis.IDENTITY; e.yaw = atan2(b.z.x, b.z.z); e.tip = Basis(Vector3.UP, -e.yaw) * b; e.p = 0; e.wl = -1
		if not grip.is_empty(): S.yd._carry(car.u, grip)
	spin += v * dt
	for w in parts: w[0].rotation.x = spin / w[2]; w[1].rotation.y = st * 0.9 if w[3] else 0.0
func track() -> Array: return [0.44, 0.15] if car.is_empty() else [0.0, 0.13] if parts.size() == 2 else [maxf(0.5, (R[0].x if R.size() else 0.9) * 0.84), 0.20]   # half the way between the wheels, and how wide they are
func drive(dt: float):
	if car.has("b"): hm_.drive(dt); return
	var wl = M.wheel(); var thr = wl.y; var turn = wl.x; dt = minf(dt, 0.1); tk += dt; var at = nd.global_position; var top = 1.0
	if wl.length() > 0.05:
		S.goal = null; S.way = []
		if S.help:
			if bk > 0.0: bk -= dt; thr = -0.7; turn = -side
			elif thr > 0.0 and stuck > 0.45: tries = tries + 1 if calm < 5.0 else 0; calm = 0.0; bk = 0.8 + 0.6 * mini(tries, 4); stuck = 0.0; aim = []; side = -_free(at) if tries < 2 else side   # up against something: back off a little and turn away from it
			elif thr > 0.0: calm += dt; lean = lerpf(lean, turn, 1.0 - exp(-dt * 2.5)); var q = _lane(at, turn, thr); turn = q[0]; thr = q[1]; top = q[2]
	elif S.goal != null:   # tapped somewhere: steer there
		var d = S.goal - at; d.y = 0; var l = d.length(); var e = angle_difference(a, atan2(d.x, d.z))
		if l < maxf(1.6, base * 0.8) or stuck > 0.6:
			S.goal = null; stuck = 0.0
			if S.way.size(): S.goal = S.way.pop_front()
		else: turn = clampf(e * 1.6, -1.0, 1.0); thr = clampf(l / 7.0, 0.22, 1.0) * clampf(1.25 - absf(e), 0.3, 1.0) if S.way.is_empty() else clampf(1.25 - absf(e), 0.25, 0.8)
	else: thr = 0.0
	zip = move_toward(zip, top, dt * (0.25 if top > zip else 3.0)); var to = thr * (fast * zip if thr > 0.0 else BACK); v = move_toward(v, to, dt * ((4.5 if fast < 13.0 else 6.0) if absf(to) > absf(v) else 9.0))
	st = move_toward(st, turn * lerpf(0.85, 0.20, sqrt(clampf((absf(v) - 1.8) / 7.7, 0.0, 1.0))), dt * 1.7); wh.rotation.z = -st * 3.2 if car.is_empty() else 0.0
	if absf(v) > 0.01:
		var B = S.tbox; var D = S.yd.boxes; S.tbox = _close(B, at, 0); S.yd.boxes = _close(D, at, 1)
		M.wake = 30; var n = maxi(1, ceili(absf(v) * dt / (0.12 if car.is_empty() else 0.2))); var ok = true; var p0 = at
		for i in n:
			var a2 = a + v * tan(st) / base * dt / n; var mid = p0 + ahead() * ax; var p = mid + Vector3(sin(a2), 0, cos(a2)) * (v * dt / n - ax); p.y = y   # it turns about the back axle
			if free_at(p, a2, y) or (not free_at(p0, a, y) and not S._blocked(p, S._floor(p, y))): a = wrapf(a2, -PI, PI); var f = S._floor(p, y); y = f if f < 90.0 else y; p0 = p
			else:   # brushing past something: it slips by with a little give to the side
				ok = false; var sd = Vector3(cos(a2), 0, -sin(a2))
				for e in [0.12, -0.12, 0.25, -0.25]:
					if free_at(p + sd * e, a2, y): p += sd * e; ok = true; break
				if not ok: break
				a = wrapf(a2, -PI, PI); var f = S._floor(p, y); y = f if f < 90.0 else y; p0 = p
		S.tbox = B; S.yd.boxes = D; at = Vector3(p0.x, at.y, p0.z)
		if ok: stuck = 0.0
		else: v = 0.0; stuck += dt
		if S.touches.is_empty(): S.gy = lerp_angle(S.gy, a + PI, 1.0 - exp(-dt * (5.0 if car.is_empty() else 2.6))); S.gp = lerpf(S.gp, 0.16 if car.is_empty() else 0.24, 1.0 - exp(-dt * 2.0))
	var h = maxf(1.0, base * 0.5); var c = at + ahead() * (ax + base * 0.5) if not car.is_empty() else at; var f = S._floor(c + ahead() * h, y - tan(tip) * h); var b = S._floor(c - ahead() * h, y + tan(tip) * h)
	if f < 90.0 and b < 90.0: tip = lerpf(tip, atan2(b - f, 2.0 * h), 1.0 - exp(-dt * 8.0))
	if parts.size() == 2: roll = lerpf(roll, 0.08 + clampf(st * v * v * 0.035, -0.45, 0.45) * -1.0, 1.0 - exp(-dt * 6.0))   # a motorcycle comes up off its stand and leans into the bend
	at.y = lerpf(at.y, y, 1.0 - exp(-dt * 12.0)); nd.global_position = at; _pose(dt); seat(); _beams(dt)
	var hm = snappedf(absf(v) / fast, 0.05)
	if hm != hum: hum = hm; M.emit("cartgo", {"v": hm})
var cl = [[], []]; var clt = [-1.0, -1.0]; var org = [{}, {}]
func _close(L: Array, p: Vector3, k: int) -> Array:   # only what stands near enough to matter
	if tk < clt[k]: return cl[k]
	clt[k] = tk + 0.35; var o = []
	for q in L: var i = q[0].affine_inverse().origin; if absf(i.x - p.x) < 16.0 and absf(i.z - p.z) < 16.0: o.append(q)
	cl[k] = o; return o
var bk = 0.0; var side = 1.0; var zip = 1.0; var segs = []; var segp = Vector3(1e9, 0, 0)
func _mid(p: Vector3) -> Vector3:   # the middle of the road nearest to p, from the stretches round about
	if Vector2(p.x - segp.x, p.z - segp.z).length() > 25.0:
		segp = p; segs = []
		for u in S.TOWN.units:
			if S.built.has(u.id):
				for L in u.L:
					for i in range(1, L.size()):
						var s = [Vector3(L[i - 1][0], 0, L[i - 1][2]), Vector3(L[i][0], 0, L[i][2])]; var c = Geometry3D.get_closest_point_to_segment(Vector3(p.x, 0, p.z), s[0], s[1])
						if Vector2(c.x - p.x, c.z - p.z).length() < 65.0: segs.append(s)
	var b = p; var m = 1e9
	for s in segs: var c = Geometry3D.get_closest_point_to_segment(Vector3(p.x, 0, p.z), s[0], s[1]); var l = Vector2(c.x - p.x, c.z - p.z).length(); if l < m: m = l; b = c; mdir = (s[1] - s[0]).normalized()
	return b
var mdir = Vector3(); var aim = []; var lean = 0.0; var tries = 0; var calm = 0.0
func _lane(at: Vector3, turn: float, thr: float) -> Array:   # help with steering: on a road the car follows the bends by itself, unless you turn; long straights go faster, hard turns slower. [turn, go, how much of its speed]
	thr *= 1.0 - 0.45 * turn * turn; var A = ahead()
	if absf(lean) > 0.4: aim = []; return [turn, thr, 1.0]   # you mean it
	while aim.size():   # round a corner, or back
		var g = aim[0] - at; g.y = 0; var l = g.length(); var t = angle_difference(a, atan2(g.x, g.z))
		if aim.size() > 1:
			if l > 2.5 and g.dot(A) > 0.0: return [clampf(t * 1.6, -1.0, 1.0), minf(thr, (3.6 + sqrt(l * 9.0)) / fast), 1.0]
		elif absf(t) > 0.2 and l > 4.0: return [clampf(t * 2.0, -1.0, 1.0), minf(thr, 3.6 / fast), 1.0]
		aim.pop_front()
	var w = at + A * (8.0 + absf(v) * 0.7)
	if w.x > 506.0 or w.z < -324.0 or w.z > 408.0: aim = [at + Vector3(220.0 - at.x, 0, 20.0 - at.z).normalized() * 40.0]; return [turn, minf(thr, 5.0 / fast), 1.0]   # the end of the world: it turns round
	var r = _mid(at); var along = mdir if mdir.dot(A) > 0.0 else -mdir
	if Vector2(r.x - at.x, r.z - at.z).length() > 5.5 or along.dot(A) < 0.6: return [turn, thr, 1.0]
	var E = at + A * (6.0 + absf(v) * 0.35 + v * v / 15.0); var c = _mid(E); c.y = 0
	if (E - c).dot(along) > 2.0 and Vector2(E.x - c.x, E.z - c.z).length() > 2.0 and absf(Vector3(E.x - c.x, 0, E.z - c.z).normalized().dot(along)) > 0.75:   # the road ends there: on along the one it meets, to the side you lean to, or back where it came from
		var sd = signf(lean) if absf(lean) > 0.08 else -1.0; var o = c - along * 20.0
		for q in [-sd, sd]: var z = c + Vector3(along.z, 0, -along.x) * q * 16.0; var n = _mid(z); if Vector2(n.x - z.x, n.z - z.z).length() < 7.0: o = n
		aim = [c - along * 3.0, o]; return [turn, minf(thr, 0.7), 1.0]
	var L = 5.0 + absf(v) * 0.55; var d = _mid(at + A * L) - at; d.y = 0; var e = angle_difference(a, atan2(d.x, d.z)); var k = clampf(1.0 - absf(lean) * 2.4, 0.0, 1.0)
	if d.length() < L * 0.4 or absf(e) > 1.0: return [turn, thr, 1.0]
	var f = _mid(at + A * (L + 22.0)) - at; var e2 = absf(angle_difference(a, atan2(f.x, f.z)))
	return [clampf(turn + clampf(e * 1.6, -1.0, 1.0) * k, -1.0, 1.0), thr * lerpf(1.0, clampf(1.3 - absf(e), 0.45, 1.0), k), 1.4 if absf(e) < 0.08 and e2 < 0.1 and f.length() > L + 14.0 and k > 0.8 else 1.0]
func race(d) -> Array:   # for the tests: a wobbling thumb drives every kind of vehicle round the roads. [id, meters, % of the time on the road, top speed, times it stood still, m/s]
	var o = []; var ids = d.get("ids", [car.id]); var p0 = nd.global_position; var a0 = a; var c0 = car; var ps = parts; parts = []
	for id in ids:
		car = {"n": nd, "id": id}; var w = WH[id][1]; fast = WH[id][0]; ax = w[0][2]; base = maxf(0.8, w[-1][2] - ax); a = d.at[2]; var g = Vector3(d.at[0], 0, d.at[1]); y = S.hill(g); g.y = y; nd.global_position = g; v = 0.0; st = 0.0; stuck = 0.0; bk = 0.0; zip = 1.0; aim = []; tries = 0; clt = [-1.0, -1.0]; tip = 0.0
		seed(int(d.get("seed", 1))); var wob = 0.0; var on_ = 0; var m = 0.0; var top = 0.0; var n = int(float(d.get("t", 60.0)) / 0.05); var halt = 0; var was = false; var tr = []
		for i in n:
			if i % 8 == 0: wob = randfn(0.0, float(d.get("wob", 0.25)))
			M.stick = Vector2(clampf(wob + float(d.get("x", 0.0)), -1, 1), -1.0).limit_length(1.0); M.gas = d.get("g"); var q = nd.global_position; tk += 0.05; drive(0.05); var r = nd.global_position; m += Vector2(r.x - q.x, r.z - q.z).length(); top = maxf(top, v)
			var e = _mid(r); if Vector2(e.x - r.x, e.z - r.z).length() < 3.6: on_ += 1
			var h = stuck > 0.0; if h and not was: halt += 1
			was = h
			if i % 40 == 0: tr.append([snappedf(r.x, 0.1), snappedf(r.z, 0.1)])
			if h and halt == int(d.get("why", -1)) and tr[-1].size() == 2:
				for w9 in R: var k9 = r + Vector3(w9.x, 0, w9.y + 0.3).rotated(Vector3.UP, a); var f9 = S._floor(k9, y); if f9 > 90.0 or S._blocked(k9, f9) or absf(f9 - y) > 0.3: tr[-1].append([snappedf(k9.x, 0.1), snappedf(k9.z, 0.1), snappedf(f9 - y, 0.01), S.solb.get(S.cell(k9), []).filter(func(q9): return Vector2(q9[1] - k9.x, q9[2] - k9.z).length() < 3.0).slice(0, 2), S.wet(k9)])
		o.append([id, roundi(m), roundi(100.0 * on_ / n), snappedf(top, 0.1), halt, snappedf(m / float(d.get("t", 60.0)), 0.1)] + ([tr] if d.has("tr") else []))
	M.stick = Vector2(); M.gas = null; nd.global_position = p0; a = a0; car = c0; parts = ps; v = 0.0; return o
func _free(at: Vector3) -> float:   # which side has more room: 1 left, -1 right
	var n = [0, 0]
	for j in 2:
		for i in range(1, 7): var e = a + (0.7 if j == 0 else -0.7); var p = at + Vector3(sin(e), 0, cos(e)) * i * 0.7; if S._blocked(p, S._floor(p, y)) or S._floor(p, y) > 90.0: n[j] += 1
	return 1.0 if n[0] < n[1] or n[0] == n[1] and angle_difference(a, atan2(_mid(at).x - at.x, _mid(at).z - at.z)) > 0.0 else -1.0
func step(dt: float):   # on foot: are you standing beside it?
	if on:
		if not is_instance_valid(nd):
			if car.has("b"): hm_.stop()
			nd = self; car = {}; parts = []; on = false; _dark(); M.emit("cart", {"on": false, "at": [position.x, position.z], "y": position.y, "yaw": rotation.y}); return
		drive(dt); return
	var r = S.walk and (S.in_show(S.gt) or absf(S.sl(S.gt).x) < 11.0 and absf(S.sl(S.gt).z - 3.0) < 3.5)   # in the showroom there is no driving
	if r != room: room = r; M.emit("cartroom", {"on": r})
	var d = Vector2(S.gt.x - position.x, S.gt.z - position.z).length(); var n = S.walk and d < (3.2 if near else 2.7)
	if n != near: near = n; M.emit("cartnear", {"on": n})
	nearby -= dt
	if nearby > 0.0: return
	nearby = 0.25; var bd = 1.9; var b = null
	if S.walk and not r and not n:
		for c in cars(): var g = gap(c, Vector3(S.gt.x, S.gt.y, S.gt.z)); if g < bd: bd = g; b = c
	var k0 = null if cand == null or not is_instance_valid(cand.n) else cand.n; var k1 = null if b == null else b.n; var lost = cand != null and b == null
	cand = b
	if k1 != k0 or lost: M.emit("carnear", {"id": b.id, "b": b.has("b"), "big": b.has("hs")} if b != null else {})
func leave(side = 0.0) -> Array:   # for the tests: can every parked car be driven straight out to the road? [id, x, z, meters driven, meters needed, what is in the way]
	var o = []
	for c in cars():
		if c.has("b"): continue
		get_in(c); var p0 = nd.global_position; var r = _rd(p0); var y0 = y; var tp = tip; var f = 1.0 if ahead().dot(r - p0) > 0.0 else -1.0; var need = 0.0; var q = p0
		while need < 60.0 and Vector2(_rd(q).x - q.x, _rd(q).z - q.z).length() > 2.6: need += 0.2; q += ahead() * f * 0.2
		var n = 0.0; var p = p0; var why = ""; tk += 1.0; var B = S.tbox; var D = S.yd.boxes
		while n < need:
			var g = p0 + ahead() * f * (n + 0.2) + Vector3(cos(a), 0, -sin(a)) * side * clampf((n - 1.0) / 3.0, 0.0, 1.0); g.y = y
			if not (free_at(g, a, y) or (not free_at(p, a, y) and not S._blocked(g, S._floor(g, y)))):
				for w in R:
					var k = g + Vector3(w.x, 0, w.y).rotated(Vector3.UP, a); var h = y - tan(tip) * w.y; var fl = S._floor(k, h)
					if fl > 90.0 or absf(fl - h) > 0.32 + (0.12 if fl > h else 0.3) * maxf(0.0, absf(w.y) - 1.2): why = "floor %.2f at %.2f,%.2f (car %.2f)" % [fl, k.x, k.z, h]
					elif S._blocked(k, fl):
						why = "thing at %.2f,%.2f" % [k.x, k.z]; S.tbox = []; S.yd.boxes = []; if S._blocked(k, fl): why += " lot"; why = "%s %s" % [S.solb.get(S.cell(k), []).filter(func(q9): return Vector2(q9[1] - k.x, q9[2] - k.z).length() < 9.0).slice(0, 5), why]
						S.tbox = B
						if why.ends_with("lot"): pass
						elif S._blocked(k, fl): why += " street thing"
						else:
							why += " yard:"
							for u2 in S.yd.it: var i2 = S.yd.it[u2]; if Vector2(i2.n.global_position.x - k.x, i2.n.global_position.z - k.z).length() < 3.2 and not i2.n.global_position.distance_to(p0) < 0.1: why += " %s(%.1f,%.1f)" % [i2.id, i2.n.global_position.x, i2.n.global_position.z]
						S.yd.boxes = D
				if why == "": why = "slope"
				break
			p = g; n += 0.2; var e = S._floor(p, y); if e < 90.0: y = e
			var H = maxf(1.0, base * 0.5); var m = p + ahead() * (ax + base * 0.5); var u = S._floor(m + ahead() * H, y - tan(tip) * H); var b = S._floor(m - ahead() * H, y + tan(tip) * H)
			if u < 90.0 and b < 90.0: tip = atan2(b - u, 2.0 * H)
		y = y0; tip = tp
		if why != "" and side == 0.0: var w9 = way_out(); why = ("" if w9[0] else "NO WAY ") + "steered: %s after %d, nearest %.1f; " % w9 + why
		o.append([c.id, snappedf(p0.x, 0.1), snappedf(p0.z, 0.1), snappedf(n, 0.1), snappedf(need, 0.1), why]); y = y0; tip = tp; get_out()
	return o
func _rd(p: Vector3) -> Vector3:   # the nearest spot in the middle of a road (not a trail) that is there
	var b = p; var m = 1e9
	for u in S.TOWN.units:
		if not S.built.has(u.id): continue
		for L in u.L:
			for i in range(1, L.size()): var c = Geometry3D.get_closest_point_to_segment(Vector3(p.x, 0, p.z), Vector3(L[i - 1][0], 0, L[i - 1][2]), Vector3(L[i][0], 0, L[i][2])); var l = Vector2(c.x - p.x, c.z - p.z).length(); if l < m: m = l; b = c
	return b
func way_out(lim = 2500) -> Array:   # for the tests: steering like a player, forward and back, does the car now in hand reach the road? [reached, moves tried, nearest it got]
	var p0 = nd.global_position; var o = _rd(p0); var G = func(p): var l = Vector2(o.x - p.x, o.z - p.z).length(); var q9 = _rd(p) if l < 12.0 else o; return Vector2(q9.x - p.x, q9.z - p.z).length()
	var H = [[G.call(p0), p0, a, y, tip, 0.0]]; var seen = {}; var best = 1e9; var n = 0; var keep = tip
	while H.size() and n < lim:
		var bi = 0
		for i in H.size(): if H[i][0] < H[bi][0]: bi = i
		var c = H[bi]; H[bi] = H[H.size() - 1]; H.pop_back(); n += 1; var dg = G.call(c[1])
		best = minf(best, dg)
		if dg < 2.8: tip = keep; return [true, n, best]
		for dr in [1.0, -1.0]:
			for sr in [0.0, 0.75, -0.75, 0.35, -0.35]:
				var p = c[1]; var t = c[2]; var h = c[3]; var good = true; tip = c[4]
				for k in 3:
					var t2 = t + dr * tan(sr) / base * 0.3; var f0 = Vector3(sin(t), 0, cos(t)); var q = p + f0 * ax + Vector3(sin(t2), 0, cos(t2)) * (dr * 0.3 - ax); q.y = h
					if not (free_at(q, t2, h) or (n == 1 and not S._blocked(q, S._floor(q, h)))): good = false; break
					var e = S._floor(q, h); h = e if e < 90.0 else h; p = q; t = t2
					var W = maxf(1.0, base * 0.5); var F = Vector3(sin(t), 0, cos(t)); var m = p + F * (ax + base * 0.5); var u = S._floor(m + F * W, h - tan(tip) * W); var b = S._floor(m - F * W, h + tan(tip) * W)
					if u < 90.0 and b < 90.0: tip = atan2(b - u, 2.0 * W)
				if not good: continue
				var key = Vector3i(roundi(p.x / 0.4), roundi(p.z / 0.4), roundi(wrapf(t, 0, TAU) / 0.15))
				if seen.has(key): continue
				seen[key] = 1; var g = c[5] + 0.9 * (1.0 if dr > 0.0 else 1.8) + absf(sr) * 0.3; H.append([g + G.call(p) * 1.3, p, t, h, tip, g])
	tip = keep; return [false, n, best]
