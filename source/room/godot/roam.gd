extends RefCounted
# walking out of the house onto the real street round it, and back in, without a stop: the street is already there, seen from the house
var M; var on = false; var lk = false; var asked = ""; var tell = 0.0
func setup(m): M = m; return self
func ready() -> bool: return M.hood != null and M.hood.up and M.R.get("ext", false) and M.vm == "walk"
func off():
	if on: _turn(false)
func _turn(v):
	on = v; M.seen_key = null; M.sm_dirty = 2; M.wake = 30; asked = ""; if M.hood: M.hood.walk = v
	M.emit("outside", {"on": v}); if not v: M.emit("room", {"r": M.cur})
var ks = 0; var kd = []; var kw = []
func cut(c):   # the doors and windows between a porch and the rooms are the house's own: the street's picture of them steps aside
	var k = 0 if not lk else 1
	if k and M.HB.grow(5.0).has_point(c): k = 2
	if k == ks: return
	ks = k
	if kd.is_empty():
		for q in M.R.doors:
			if (M.RM[int(q.a)].out != null) != (M.RM[int(q.b)].out != null): var y = M.RM[int(q.a)].lo.y; kd.append(_box(int(q.wa), q.p, q.q, y + 0.015, y + q.h, q.at))
		for o in M.RM:
			if o.out != null: for q in o.wn: if M.RM[q[4]].out == null: kw.append(_box(q[0], q[1], q[2], q[7] if q.size() > 7 else o.lo.y, q[3], q[6] if q.size() > 6 else [o.lo.z, o.lo.x, o.hi.z, o.hi.x][q[0]]))
	for q in M.hood.mine:
		var B = [] if k == 0 else (kd + kw if k == 2 and q[1].m in ["pane", "clearp"] else kd).slice(0, 24); q[2].set_shader_parameter("kn_", B.size())
		if B.size(): q[2].set_shader_parameter("ka_", PackedVector3Array(B.map(func(b): return b[0]))); q[2].set_shader_parameter("kb_", PackedVector3Array(B.map(func(b): return b[1])))
func _box(w, p, q, y0, y1, at) -> Array:
	return [Vector3(p - 0.01, y0, at - 0.2), Vector3(q + 0.01, y1, at + 0.2)] if int(w) in [0, 2] else [Vector3(at - 0.2, y0, p - 0.01), Vector3(at + 0.2, y1, q + 0.01)]
func _ground(q: Vector3, y: float) -> Variant:   # the height outside at a spot of the house, a step up or down from y at the most
	var w = M.hood.OX * Vector3(q.x, 0, q.z); var y0 = M.hood.OX.origin.y; var f = M.hood._floor(w, y + y0)
	if f > 90.0 or absf(y + y0 - f) > 0.42 or M.hood._blocked(w, f): return null
	return f - y0
func step(p: Vector3, v: Vector3) -> Vector3:
	var y = p.y - 1.55
	if not on:
		if ready() and (M._foot(p + v) == null) and (M.RM[M.cur].out != null or _sill(p)):
			var f = _ground(p + v, y)
			if f != null and (M.RM[M.cur].out != null or not _in(Vector3(p.x + v.x, f, p.z + v.z))):   # a doorway onto a porch leads to the porch first
				var o = p + v; o.y = f + 1.55
				if M._bump(o) == 0: _turn(true); return o
		return M._step(p, v)
	var n = maxi(1, ceili(v.length() / 0.1)); var o = p
	for i in n:
		var q = _go(o, v / n)
		if q == o: break
		o = q
		if not on: break
	return o
func _sill(p) -> bool:   # in a doorway that leads straight outside
	return M.R.doors.any(func(q): return int(q.get("way", 0)) and Vector2((p.x if int(q.wa) in [0, 2] else p.z) - (q.p + q.q) * 0.5, (p.z if int(q.wa) in [0, 2] else p.x) - q.at).length() < 0.9)
func _go(p, v) -> Vector3:
	var y = p.y - 1.55
	for a in [0.0, 0.6, -0.6, 1.1, -1.1]:
		var o = p + v.rotated(Vector3.UP, a) * cos(a * 0.8); var f = M._foot(o)
		if f != null:   # back on a porch, a deck or a doorstep
			o.y = f + 1.55
			if M._bump(o) == 0: M.cur = M._near(Vector3(o.x, f + 0.5, o.z)); _turn(false); return o
			continue
		f = _ground(o, y)
		if f == null: continue
		o.y = f + 1.55
		if M._bump(o) == 0: return o
	return p
func tap(sp) -> bool:   # a tap on the ground outside: go there
	if not ready(): return false
	var o = M.cam.project_ray_origin(sp); var d = M.cam.project_ray_normal(sp); var y = M.gt.y - 1.55
	if d.y > -0.03: return on
	var t = 0.0; var H = M.hood
	while t < 45.0:   # along the ray until it meets the ground
		t += 0.2; var q = o + d * t; var g = H._floor(H.OX * q, y + H.OX.origin.y + 0.3); g = y if g > 90.0 else g - H.OX.origin.y
		if q.y <= g + 0.02:
			if not on and _in(q): return false
			M.goal = [Vector3(q.x, g + 1.55, q.z)]; M.stuck = 0.0; M.emit("goal", {}); return true
	return on
func _in(q) -> bool: return M.RM.any(func(r): return q.x > r.lo.x and q.x < r.hi.x and q.z > r.lo.z and q.z < r.hi.z and absf(q.y - r.lo.y) < 0.5)
func tick(dt, v: Vector3, moved: bool):   # what is close: another house's door you walk up to, the showroom, the golf cart
	if not on: return
	var H = M.hood; var w = H.OX * M.gt; H.gt = Vector3(w.x, w.y + 0.07, w.z); H.tgt = H.gt; H.fy = w.y - 1.55; H.dist = 1.0; H._stream(dt); H.yd.walk_gates(M.gt)
	tell -= dt
	if v.length() < 0.0005 or tell > 0.0: return
	tell = 0.1; var hd = (H.OX.basis * v).normalized(); var got = ""; var dk = 0
	for h in H.H:
		if h.id == H.own: continue
		for i in h.doors.size():
			var p = h.doors[i].p; var l = Vector2(p[0] - w.x, p[2] - w.z)
			if l.length() < 1.1 and absf(H.fy - p[1]) < 0.5 and (not moved or l.length() < 0.45) and l.normalized().dot(Vector2(hd.x, hd.z)) > 0.35: got = h.id; dk = i
		if h.id == "show" and Vector2(w.x - h.door[0], w.z - h.door[1]).length() < 7.0: got = "show"
	if got != asked and got != "": M.emit("enter", {"h": got, "d": dk, "p": [M.gt.x, M.gt.z], "yaw": M.yaw, "j": M.still()})
	asked = got
func survey():   # for the tests: everywhere that can be reached on foot from here, indoors and out, and where the way leads outside
	var C = 0.24; var a = M.gt; var at = {Vector3i.ZERO: [a, false]}; var open = [Vector3i.ZERO]; var n = 0; var rooms = {}; var outs = {}; var road = false; var H = M.hood; var back = {}
	while n < open.size() and n < 60000:
		var k = open[n]; n += 1; var e = at[k]; var p = e[0]; var w = H.OX * p
		if not e[1]: rooms[M.RM[M._near(p - Vector3(0, 1.0, 0))].id] = 1
		elif absf(w.x) < 4.0: road = true; continue
		for m in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1)]:
			var o = Vector3(a.x + (k.x + m.x) * C, p.y, a.z + (k.y + m.y) * C); var f = null; var g = false
			for h in 2:   # in two half steps, as feet go
				var q = Vector3(lerpf(p.x, o.x, (h + 1) * 0.5), o.y, lerpf(p.z, o.z, (h + 1) * 0.5)); f = M._foot(q); g = false
				if f == null: f = _ground(q, o.y - 1.55); g = f != null
				if f == null or M._bump(Vector3(q.x, f + 1.55, q.z)) > 0: f = null; break
				o.y = f + 1.55
			if f == null: continue
			if g and not M.HB.grow(6.0).has_point(o) and (absf(o.x) > 5.0 or o.z < 0.0 or o.z > 34.0): continue
			var c = Vector3i(k.x + m.x, k.y + m.y, roundi(f / 1.2))
			if g != e[1]: var id = M.RM[M._near((p if g else o) - Vector3(0, 1.0, 0))].id; var dd = outs if g else back; dd[id] = dd.get(id, 0) + 1
			if at.has(c): continue
			at[c] = [o, g]; open.append(c)
	M.emit("survey", {"n": n, "road": road, "rooms": rooms.keys(), "out": outs, "back": back, "all": M.RM.map(func(r): return [r.id, r.out != null, r.lo.y])})
