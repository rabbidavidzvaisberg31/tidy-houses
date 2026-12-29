extends RefCounted
# A round or many-sided room: its four sides as chains of short straight pieces. Each station: [place along the straight side, x, z, normal x, normal z, length along the wall]
var S = []; var P = PackedVector2Array(); var hole = null; var hn = 0; var post = null; var mid = Vector2(); var ri = 0.0   # ri: a circle round the middle that lies wholly inside; P: the whole outline; hole: (x, z, radius) of what stands in the middle; post: the same for an elevator, which hides nothing
func setup(q):
	S = q.sides; if q.has("hole"): hole = Vector3(q.hole[0], q.hole[1], q.hole[2]); hn = int(q.hole[3]) if q.hole.size() > 3 else 0   # hn 8: an eight-sided one
	for w in [[0, false], [3, false], [2, true], [1, true]]:
		var l = S[w[0]].duplicate(); if w[1]: l.reverse()
		for e in l:
			var v = Vector2(e[1], e[2]); if P.is_empty() or (P[-1].distance_to(v) > 0.001 and P[0].distance_to(v) > 0.001): P.append(v)
	for v in P: mid += v / P.size()
	ri = 1e9; for i in P.size(): ri = minf(ri, _in(i).dot(mid - P[i]))
func _in(i: int) -> Vector2:   # which way is in, from one piece of the outline
	var e = (P[(i + 1) % P.size()] - P[i]).normalized(); var m = Vector2(-e.y, e.x); return -m if m.dot(mid - P[i]) < 0.0 else m
func depth(v: Vector2) -> float:   # how far inside the walls a spot is (less than nothing: outside)
	var d = 1e9; var n = P.size()
	for i in n: d = minf(d, _in(i).dot(v - P[i]))
	if hole != null: d = minf(d, off(v))
	if post != null: d = minf(d, v.distance_to(Vector2(post.x, post.y)) - post.z)
	return d
func gone(v: Vector2) -> float:   # how far a spot lies beyond the round wall, more than a hand's breadth: 0 when inside
	if v.distance_to(mid) < ri: return 0.0
	var d = -depth(v); return d if d > 0.12 else 0.0
func off(v: Vector2) -> float:   # how far a spot is from what stands in the middle
	var r = v - Vector2(hole.x, hole.y); if hn != 8: return r.length() - hole.z
	var d = -1e9
	for k in 8: d = maxf(d, r.dot(Vector2.from_angle(k * PI / 4)))
	return d - hole.z
func hit(o: Vector3, d: Vector3, w: int):   # where a ray meets one side from within: [t, normal, place along the straight side, length along the wall]
	var l = S[w]; var a = Vector2(o.x, o.z); var b = Vector2(d.x, d.z); var best = null
	for i in l.size() - 1:
		var p = Vector2(l[i][1], l[i][2]); var e = Vector2(l[i + 1][1], l[i + 1][2]) - p
		if e.length_squared() < 1e-8: continue
		var c = b.cross(e); if absf(c) < 1e-9: continue
		var t = (p - a).cross(e) / c; var f = (p - a).cross(b) / c
		if t <= 0.0 or f < -0.001 or f > 1.001 or (best != null and t >= best[0]): continue
		var m = Vector2(l[i][3] + l[i + 1][3], l[i][4] + l[i + 1][4]).normalized()
		if m.dot(b) >= 0.0: continue
		best = [t, Vector3(m.x, 0, m.y), lerpf(l[i][0], l[i + 1][0], f), lerpf(l[i][5], l[i + 1][5], f)]
	return best
func at(w: int, c: float, col = 0):   # a place on one side: [spot, normal, place, length]
	var l = S[w]
	for i in l.size() - 1:
		if l[i + 1][col] - l[i][col] < 1e-6 or (c > l[i + 1][col] and i < l.size() - 2): continue
		var f = clampf((c - l[i][col]) / (l[i + 1][col] - l[i][col]), 0.0, 1.0); return [Vector2(l[i][1], l[i][2]).lerp(Vector2(l[i + 1][1], l[i + 1][2]), f), Vector2(l[i][3] + l[i + 1][3], l[i][4] + l[i + 1][4]).normalized(), lerpf(l[i][0], l[i + 1][0], f), lerpf(l[i][5], l[i + 1][5], f)]
	return [Vector2(l[-1][1], l[-1][2]), Vector2(l[-1][3], l[-1][4]), l[-1][0], l[-1][5]]
func near(v: Vector2):   # the nearest wall: [side, spot, normal, place]
	var best = 1e9; var r = null
	for w in 4:
		var l = S[w]
		for i in l.size() - 1:
			var a = Vector2(l[i][1], l[i][2]); var e = Vector2(l[i + 1][1], l[i + 1][2]) - a; if e.length_squared() < 1e-8: continue
			var f = clampf((v - a).dot(e) / e.length_squared(), 0.0, 1.0); var d = v.distance_squared_to(a + e * f)
			if d < best - 1e-7: best = d; r = [w, a + e * f, Vector2(l[i][3] + l[i + 1][3], l[i][4] + l[i + 1][4]).normalized(), lerpf(l[i][0], l[i + 1][0], f)]
	return r
func push(C: Array, gap: float) -> Vector2:   # how far a piece with these corners has to move to stand inside
	var g = Vector2(); var n = P.size()
	for k in 14:
		var worst = -0.0005; var by = Vector2()
		for i in n:
			var m = _in(i)
			for c in C: var d = m.dot(c + g - P[i]) - gap; if d < worst: worst = d; by = m * -d
		if by == Vector2(): break
		g += by
	for o in [hole, post]:
		if o == null: continue
		if o == hole and hn == 8:
			var bd = -1e9; var bv = Vector2()
			for k in 8:
				var u = Vector2.from_angle(k * PI / 4); var e = 1e9
				for c in C: e = minf(e, u.dot(c + g - Vector2(o.x, o.y)) - o.z)
				if e > bd: bd = e; bv = u
			if bd < gap: g += bv * (gap - bd)
			continue
		var h = Vector2(o.x, o.y); var d = 1e9; var b = Vector2()
		for i in C.size(): var q = Geometry2D.get_closest_point_to_segment(h, C[i] + g, C[(i + 1) % C.size()] + g); if q.distance_to(h) < d: d = q.distance_to(h); b = q
		if d < o.z + gap and d > 0.001: g += (b - h).normalized() * (o.z + gap - d)
	return g
func sec(v: Vector2) -> int:   # one of sixteen stretches of wall, four to a side: they step aside one by one when seen from behind
	var q = near(v); var l = S[q[0]]; return q[0] * 4 + clampi(int((q[3] - l[0][0]) / (l[-1][0] - l[0][0]) * 4.0), 0, 3)
func behind(c: Vector2) -> Array:
	var o = []
	for i in 16: var l = S[i / 4]; var k = at(i / 4, lerpf(l[0][0], l[-1][0], (i % 4 + 0.5) / 4.0)); o.append((c - k[0]).dot(k[1]) < 0.0)
	return o
