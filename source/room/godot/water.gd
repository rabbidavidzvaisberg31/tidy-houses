extends RefCounted
# running water: taps, showers, tubs that fill and drain, fountains. Kinds: 1 a tap, 2 a tub, 3 a fountain (runs until it is turned off), 4 a shower. The numbers come from water.py
var M; var W = {}; var live = []; var meshes = {}; var loud = 0.0; var said = 0.0
const FILL = 12.0; const DRAIN = 8.0
func runs(id: String, on: bool) -> bool: return W.has(id) and on != (int(W[id].k) == 3)
func _add(st: Dictionary, k: int, P: Array, N: Array, U: Array, I: Array):
	if not st.has(k): st[k] = [PackedVector3Array(), PackedVector3Array(), PackedVector2Array(), PackedInt32Array()]
	var q = st[k]; var b = q[0].size()
	for p in P: q[0].append(p)
	for p in N: q[1].append(p)
	for p in U: q[2].append(p)
	for i in I: q[3].append(b + i)
func _sheet(st, k, R: Array, n: int, wrap: float):   # rings of n points, one below the other: [middle, radius, meters from the start, the way it runs]
	var P = []; var N = []; var U = []; var I = []
	for r in R:
		var x = r[3].cross(Vector3(0, 0, 1) if absf(r[3].z) < 0.8 else Vector3(1, 0, 0)).normalized(); var z = x.cross(r[3]).normalized()
		for j in n + 1: var a = TAU * j / n; var o = x * cos(a) + z * sin(a); P.append(r[0] + o * r[1]); N.append(o); U.append(Vector2(wrap * j / n, r[2]))
	for i in R.size() - 1: for j in n: var a = i * (n + 1) + j; I.append_array([a, a + 1, a + n + 1, a + 1, a + n + 2, a + n + 1])
	_add(st, k, P, N, U, I)
func _spot(st, p: Vector3, r: float): _add(st, 1, [p + Vector3(-r, 0, -r), p + Vector3(r, 0, -r), p + Vector3(r, 0, r), p + Vector3(-r, 0, r)], [Vector3.UP, Vector3.UP, Vector3.UP, Vector3.UP], [Vector2(-1, -1), Vector2(1, -1), Vector2(1, 1), Vector2(-1, 1)], [0, 1, 2, 0, 2, 3])
func _mesh(st: Dictionary):
	var m = ArrayMesh.new(); var ks = st.keys(); ks.sort()
	for k in ks: var A = []; A.resize(Mesh.ARRAY_MAX); A[Mesh.ARRAY_VERTEX] = st[k][0]; A[Mesh.ARRAY_NORMAL] = st[k][1]; A[Mesh.ARRAY_TEX_UV] = st[k][2]; A[Mesh.ARRAY_INDEX] = st[k][3]; m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, A)
	return [m, ks]
func shape(id: String):   # the streams and splashes of one kind of thing, made once
	if meshes.has(id): return meshes[id]
	var w = W[id]; var st = {}
	for t in w.get("t", []):
		var P = []; for i in range(1, t.size(), 3): P.append(Vector3(t[i], t[i + 1], t[i + 2]))
		var R = []; var l = 0.0
		for i in P.size(): l += P[i].distance_to(P[maxi(i - 1, 0)]); R.append([P[i], t[0] * lerpf(1.0, 0.72, float(i) / (P.size() - 1)), l, (P[mini(i + 1, P.size() - 1)] - P[maxi(i - 1, 0)]).normalized()])
		_sheet(st, 0, R, 7, 1.0)
	for s in w.get("s", []): _spot(st, Vector3(s[0], s[1], s[2]), s[3])
	for h in w.get("h", []):
		var a = Vector3(h[0], h[1], h[2]); var l = h[1] - h[4]
		for k in [[0.92, 1.5, 20], [0.55, 0.95, 13], [0.2, 0.4, 6]]: _sheet(st, 2, [[a, h[3] * k[0], 0.0, Vector3.DOWN], [a - Vector3(0, l, 0), h[3] * k[1], l, Vector3.DOWN]], 12, k[2])
		_spot(st, Vector3(h[0], h[4] + 0.006, h[2]), h[3] * 2.0)
	meshes[id] = _mesh(st) if st.size() else null; return meshes[id]
func basin(id: String):   # the water in a tub: each corner knows where it is when the tub is almost empty
	var k = id + "|q"
	if meshes.has(k): return meshes[k]
	var q = W[id].q; var P = [Vector3(q[0], 0, q[1])]; var U = [Vector2(q[0], q[1])]; var N = [Vector3.UP]; var I = []; var n = q[5].size()
	for f in [0.5, 1.0]: for j in n: var a = TAU * j / n; var d = Vector2(sin(a), cos(a)) * f * 0.01; P.append(Vector3(q[0] + d.x * q[5][j], 0, q[1] + d.y * q[5][j])); U.append(Vector2(q[0] + d.x * q[4][j], q[1] + d.y * q[4][j])); N.append(Vector3.UP)
	for j in n: var b = (j + 1) % n; I.append_array([0, 1 + b, 1 + j, 1 + j, 1 + b, 1 + n + j, 1 + b, 1 + n + b, 1 + n + j])
	var st = {}; _add(st, 3, P, N, U, I); var m = _mesh(st)[0]; m.custom_aabb = AABB(Vector3(q[0] - 1.2, q[2] - 0.05, q[1] - 1.2), Vector3(2.4, q[3] - q[2] + 0.1, 2.4)); meshes[k] = m; return m
func mat(mode: int, S, alone: bool):   # S: the street, for what stands outdoors
	var k = "flow%d" % mode
	if S != null:
		var m = S.sm("yflow"); for i in S.base: m.set_shader_parameter(i, S.base[i])
		m.set_shader_parameter("lp", S.lamp_all); m.set_shader_parameter("ln", S.lamp_all.size()); m.set_shader_parameter("nt", S.nt); m.set_shader_parameter("mode", mode); m.render_priority = 6; return m
	if not alone and M.mcache.has(k): return M.mcache[k]
	var m = ShaderMaterial.new(); m.shader = load("res://flow.gdshader"); m.render_priority = 6; M._sp(m, {"mode": mode})
	if not alone: M.mcache[k] = m
	return m
func none():
	if not M.mcache.has("nil"): M.mcache["nil"] = ShaderMaterial.new(); M.mcache["nil"].shader = load("res://nil.gdshader")
	return M.mcache["nil"]
# the fountains built into the houses and their gardens
const WL = preload("res://wells.gd"); var made = []; var off = {}   # off: the ones the player has turned off
func wells(root: Node3D, h: String, S, own: bool, t = Transform3D(), row = false):   # S: the street, or null in the house itself
	var kind = h.get_slice("~", 0); var L = []
	if S == null or not own:
		for i in WL.IN.get(kind, []).size(): L.append([WL.IN[kind][i], "~%s%d" % [kind, i]])
	if S != null and not row:
		for i in WL.OUT.get(kind, []).size(): L.append([WL.OUT[kind][i], "~%so%d" % [kind, i]])
	for q in L:
		var w = q[0]; W[q[1]] = w[3]; var n = Node3D.new(); root.add_child(n); n.transform = t * Transform3D(Basis(), Vector3(w[0], w[1], w[2]))
		var e = {"n": n, "id": q[1], "h": h, "S": S, "r": _in(n.position + Vector3(0, 0.6, 0)) if S == null else -1, "up": true}; made.append(e); _run(e)
func _in(p: Vector3) -> int:
	for i in M.RM.size(): if AABB(M.RM[i].lo, M.RM[i].hi - M.RM[i].lo).has_point(p): return i
	return -1
func _run(e):
	for c in e.n.get_children(): c.free()
	live = live.filter(func(q): return is_instance_valid(q.n) and q.n != e.n); e.q = pour(e.n, e.id, off.has(e.h + e.id), null, e.S)
func seen(h: String, v: bool):   # a house going up has no water yet
	for e in made: if is_instance_valid(e.n) and e.h == h and e.S != null: e.up = v; e.n.visible = v
func tap(o: Vector3, d: Vector3, far = 5.0) -> bool:   # a finger on a fountain that is part of the house
	made = made.filter(func(e): return is_instance_valid(e.n)); var hit = null; var hd = far
	for e in made:
		if not e.n.is_visible_in_tree(): continue
		var g = e.n.global_transform; var b = W[e.id].b; var a = g * Vector3(0, b[1], 0); var c = g * Vector3(0, b[2], 0); var P = Geometry3D.get_closest_points_between_segments(o, o + d * far, a, c); var k = P[0].distance_to(o)
		if P[0].distance_to(P[1]) < b[0] * 0.8 and k < hd: hd = k; hit = e
	if hit == null: return false
	var id = hit.h + hit.id; var on = off.has(id)
	if on: off.erase(id)
	else: off[id] = 1
	for e in made: if e.h + e.id == id: _run(e)
	M.emit("tapped", {"on": on, "k": 3}); return true
func pour(n: Node3D, id: String, on: bool, mi: MeshInstance3D, own, lv = null):   # own: the street, if it stands outdoors. lv: how full a tub is now. Gives back what runs, or null
	if not W.has(id): return null
	var w = W[id]; var k = int(w.k); var r = runs(id, on); var L = M.assets[id].mats if mi != null else []; var q = {"n": n, "id": id, "k": k, "on": r, "lv": (1.0 if r else 0.0) if lv == null else lv, "ms": [], "own": own != null, "to": 1.0 if r else 0.0}
	for i in L.size():
		if L[i] == "flow" or k == 2 and L[i] == "water":
			if r and L[i] == "flow": var m = mat(0, own, false); q.ms.append(m); mi.set_surface_override_material(i, m)
			else: mi.set_surface_override_material(i, none())
	if r and shape(id) != null and (k != 2 or q.lv < 1.0):
		var s = shape(id); var o = MeshInstance3D.new(); o.mesh = s[0]; o.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; o.visibility_range_end = 30.0; n.add_child(o); q.jet = o
		for i in s[1].size(): var m = mat(s[1][i], own, false); q.ms.append(m); o.set_surface_override_material(i, m)
	if k == 2 and w.has("q") and (r or q.lv > 0.0):
		var o = MeshInstance3D.new(); o.mesh = basin(id); o.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; n.add_child(o); q.tub = o; q.tm = mat(3, own, true); q.ms.append(q.tm); o.material_override = q.tm
		q.tm.set_shader_parameter("yy", Vector2(w.q[2], w.q[3])); q.tm.set_shader_parameter("lv", q.lv); q.st = []
	live = live.filter(func(e): return is_instance_valid(e.n) and e.n != n)
	if r or q.lv > 0.0: live.append(q)
	return q
func tick(dt: float, at: Vector3) -> bool:   # true while something runs or fills where you can see it
	if live.is_empty(): 
		if said > 0.0: said = 0.0; M.emit("water", {"v": 0.0})
		return false
	var mv = false; var v = 0.0; var bad = false
	for e in made: if is_instance_valid(e.n) and e.r >= 0 and e.r < M.st.size(): e.n.visible = M.st[e.r] > 0
	for q in live:
		if not is_instance_valid(q.n): bad = true; continue
		var see = q.n.is_visible_in_tree(); var d = q.n.global_position.distance_to(at)
		if q.k == 2 and q.lv != q.to:
			q.lv = move_toward(q.lv, q.to, dt / (FILL if q.to > 0.0 else DRAIN)); mv = mv or see and d < 14.0
			if q.has("it"): q.it.lv = q.lv
			if q.has("tm"): q.tm.set_shader_parameter("lv", q.lv)
			if q.lv == 1.0 and q.has("jet") and is_instance_valid(q.jet): q.jet.visible = false
			if q.lv == 0.0 and q.has("tub") and is_instance_valid(q.tub): q.tub.visible = false
		var r = q.on and (q.k != 2 or q.lv < 1.0)
		if see and d < 30.0 and (r or q.k == 2 and d < 8.0): mv = true
		if see and r and d < 11.0: v = maxf(v, pow(1.0 - d / 11.0, 1.6) * [0.0, 0.55, 0.8, 0.6, 0.9][q.k])
	if bad: live = live.filter(func(e): return is_instance_valid(e.n))
	if absf(v - said) > 0.06 or v == 0.0 and said > 0.0: said = v; M.emit("water", {"v": snappedf(v, 0.01)})
	return mv
func near(it, o: Vector3, d: Vector3) -> bool:   # the finger is on the tap itself
	var w = W.get(it.id); if w == null: return false
	var P = []
	for t in w.get("t", []): P.append(Vector3(t[1], t[2], t[3]))
	for h in w.get("h", []): P.append(Vector3(h[0], h[1], h[2]))
	if P.is_empty(): return int(w.k) == 3
	if P.any(func(p): var g = it.n.global_transform * p; return (g - o).cross(d).length() < 0.17): return true
	return int(w.k) == 1 and d.y < -0.1 and w.get("s", []).any(func(s):   # or in the basin: where the finger comes past the rim
		var g = it.n.global_transform * Vector3(s[0], s[1] + 0.17, s[2]); var q = o + d * ((g.y - o.y) / d.y); return g.y < o.y and (q - g).length() < 0.25)
