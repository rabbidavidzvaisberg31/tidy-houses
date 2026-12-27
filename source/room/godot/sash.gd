extends RefCounted
# Windows that open: the leaves of every window swing, slide or lift. Only the pieces that move are worked out anew.
var leaf = []; var amt = {}; var goal = {}; var sets = []; var off = Vector3.ZERO; var of_w = {}
func setup(l, o = Vector3.ZERO):
	leaf = l; off = o
	for j in leaf.size(): var w = int(leaf[j].w); of_w[w] = of_w.get(w, []) + [j]
func add(mesh: ArrayMesh, a: Array, lf: Array, far = {}): sets.append({"m": mesh, "a": a, "lf": lf, "far": far, "w": lf.map(func(q): return int(leaf[int(q[0])].w))})
func has(w) -> bool: return of_w.has(int(w))
func on(w) -> bool: return goal.get(int(w), 0.0) > 0.5
func all() -> Array: return goal.keys().filter(func(w): return goal[w] > 0.5)
func put(L, slow = false):   # these stand open and no others
	var want = {}; for w in L: want[int(w)] = 1.0
	var ch = {}
	for w in of_w:
		var g = want.get(w, 0.0)
		if goal.get(w, 0.0) != g or amt.get(w, 0.0) != g: ch[w] = true
		goal[w] = g; if not slow: amt[w] = g
	if ch.size() and not slow: _draw(ch)
func holes() -> Array:   # the closed places of all leaves that stand open, as boxes
	var r = []
	for j in leaf.size():
		if not on(leaf[j].w): continue
		var b = null
		for s in sets:
			for q in s.lf:
				if int(q[0]) == j:
					for i in range(int(q[1]), int(q[2])): b = AABB(s.a[Mesh.ARRAY_VERTEX][i], Vector3.ZERO) if b == null else b.expand(s.a[Mesh.ARRAY_VERTEX][i])
		if b != null: r.append(b.grow(0.06))
	return r
func flip(w) -> bool: w = int(w); goal[w] = 0.0 if on(w) else 1.0; return on(w)
func tick(dt) -> bool:
	var ch = {}
	for w in goal:
		if amt.get(w, 0.0) == goal[w]: continue
		amt[w] = move_toward(amt.get(w, 0.0), goal[w], dt / 0.6); ch[w] = true
	if ch.size(): _draw(ch)
	return ch.size() > 0
func xf(j) -> Transform3D:
	var q = leaf[j]; var t = amt.get(int(q.w), 0.0); t = t * t * (3.0 - 2.0 * t)
	if q.has("g"):
		var b = Basis(Vector3(q.a[0], q.a[1], q.a[2]).normalized(), float(q.g) * t); var p = Vector3(q.p[0], q.p[1], q.p[2]) + off; return Transform3D(b, p - b * p)
	return Transform3D(Basis.IDENTITY, Vector3(q.s[0], q.s[1], q.s[2]) * minf(t * 6.0, 1.0) + Vector3(q.d[0], q.d[1], q.d[2]) * clampf((t - 0.12) / 0.88, 0.0, 1.0))
func _draw(ch):
	for s in sets:
		if not s.w.any(func(w): return ch.has(w)): continue
		var a = s.a.duplicate(); var P: PackedVector3Array = s.a[Mesh.ARRAY_VERTEX].duplicate(); var N: PackedVector3Array = s.a[Mesh.ARRAY_NORMAL].duplicate()
		for q in s.lf:
			var j = int(q[0]); if amt.get(int(leaf[j].w), 0.0) == 0.0: continue
			var x = xf(j); var i0 = int(q[1]); var i1 = int(q[2])
			for i in range(i0, i1): P[i] = x * P[i]
			if leaf[j].has("g"): for i in range(i0, i1): N[i] = x.basis * N[i]
		a[Mesh.ARRAY_VERTEX] = P; a[Mesh.ARRAY_NORMAL] = N; s.m.clear_surfaces(); s.m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a, [], s.far)
