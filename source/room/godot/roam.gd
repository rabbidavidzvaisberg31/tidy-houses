extends RefCounted
# walking out of the house onto the real street round it, and back in, without a stop: the street is already there, seen from the house
var M; var on = false; var lk = false; var asked = ""; var tell = 0.0
var cart = null; var cand = null; var look = 0.0   # a car, truck or motorcycle you stand beside
func setup(m): M = m; return self
func ready() -> bool: return M.hood != null and M.hood.up and M.vm == "walk"
var want = false
func begin():   # a walk that starts out on the front path instead of in a room; it waits for the street to be there
	want = not ready()
	if want: return
	for h in M.hood.H:
		if h.id != M.hood.own: continue
		var o = M.hood._spot(h); var i = M.hood.OX.affine_inverse(); var p = i * o[0]; var c = i * o[1]; if o[0].y > 90.0: return
		M.goal = null; M.gt = Vector3(p.x, p.y + 1.55, p.z); M.gy = atan2(p.x - c.x, p.z - c.z); M.yaw = M.gy; M.gp = 0.06; M.pitch = 0.06; M.gd = 0.02; M.dist = 0.02; M.tgt = M.gt; _turn(true); return
func off():
	want = false
	if on: _turn(false)
func _turn(v):
	if not v and cand != null: cand = null; M.emit("carnear", {})
	on = v; M.seen_key = null; M.sm_dirty = 2; M.wake = 30; asked = ""; if M.hood: M.hood.walk = v
	M.emit("outside", {"on": v}); if not v: M.emit("room", {"r": M.cur})
const PAINTED = ["chato", "cresc", "montr", "neocl", "kyoto", "venez", "castle", "bohem", "dacha"]   # their doors are painted like the trim
var ks = 0; var kd = []; var kw = []; var kg = []; var kat = Vector3.INF; var mn = 0
func cut(c):   # the doors and windows between a porch and the rooms are the house's own: the street's picture of them steps aside
	var k = 0 if not lk else 1
	if k and M.HB.grow(5.0).has_point(c): k = 2
	if kd.size() + kw.size() > 24 and kat.distance_to(c) > 1.0: ks = -1   # more openings than fit at once: those close by come first
	var z = M.hood.mine.size() if M.hood else 0
	if k == ks and mn == z: return
	ks = k; kat = c; mn = z; for e in M.SH: if k and e.x and e.mat == "stain": e.n.layers = 1 if k == 2 else 16   # colored glass is the house's own as well; pieces of the picture that arrive later are cut as well
	if kd.is_empty():
		for q in M.R.doors:
			var A = M.RM[int(q.a)]; var B_ = M.RM[int(q.b)]
			if (A.out != null) == (B_.out != null) and A.id != "garage" and B_.id != "garage": continue   # the street draws its own leaf between a garage and the house as well
			var y = A.lo.y; var o = A.out != null or (B_.out == null and A.id == "garage"); var w = int(q.wb if o else q.wa); var dp = _deep(int(q.b if o else q.a), w)
			kd.append(_box(w, q.p, q.q, y + 0.015, y + (q.h if A.out != null or B_.out != null else maxf(q.h, 2.14)), q.at, dp if A.out != null or B_.out != null else maxf(dp, 0.3)))
			if A.out == null and B_.out == null: var e = kd[-1]; var u = Vector3(0.05, 0.05, 0.02) if w in [0, 2] else Vector3(0.02, 0.05, 0.05); kg.append([e[0] - Vector3(u.x, 0, u.z), Vector3(e[1].x + u.x, maxf(e[1].y, y + 2.12) + 0.05, e[1].z + u.z)])   # and its frame
		for o in M.RM:
			if o.out == null: continue
			for q in o.wn:
				if M.RM[q[4]].out != null: continue
				var b = _box(q[0], q[1], q[2], q[7] if q.size() > 7 else o.lo.y, q[3], q[6] if q.size() > 6 else [o.lo.z, o.lo.x, o.hi.z, o.hi.x][q[0]], _deep(q[4], int(q[0])))
				var g = Vector2(0.05, 0.4) if int(q[0]) in [0, 2] else Vector2(0.4, 0.05)   # along the wall it must fit, through the wall the two are measured from different faces
				if kd.any(func(e): return e[0].x > b[0].x - g.x and e[1].x < b[1].x + g.x and e[0].z > b[0].z - g.y and e[1].z < b[1].z + g.y and e[0].y > b[0].y - 0.1 and e[1].y < b[1].y + 0.1): var u = Vector3(0.14, 0.14, 0.06) if int(q[0]) in [0, 2] else Vector3(0.06, 0.14, 0.14); kd.append([b[0] - Vector3(u.x, -0.015, u.z), b[1] + u])   # a glass wall with a door in it: its frame, all round, is the house's own too
				else: kw.append(b)
	var L = kd + kw
	if L.size() > 24: L.sort_custom(func(a, b): return (a[0] + a[1]).distance_squared_to(c * 2.0) < (b[0] + b[1]).distance_squared_to(c * 2.0))
	for q in M.hood.mine:
		if k and str(q[1].k).begins_with("ext.") and not (q[1].k == "ext.4" and M.hood.own.get_slice("~", 0) in PAINTED) and (kg.is_empty() or q[1].k != "ext.4"): continue   # arches and frames are part of the house and stay
		var B = [] if k == 0 else (L if k == 2 and q[1].m in ["pane", "clearp"] else kg if q[1].k == "ext.4" and not (M.hood.own.get_slice("~", 0) in PAINTED) else kd).slice(0, 24); var m = q[2]
		while m:   # a tall building draws its windows in several passes
			m.set_shader_parameter("kn_", B.size())
			if B.size(): m.set_shader_parameter("ka_", PackedVector3Array(B.map(func(b): return b[0]))); m.set_shader_parameter("kb_", PackedVector3Array(B.map(func(b): return b[1])))
			m = m.next_pass
func _deep(r: int, w: int) -> float:   # how far out the street's own glass and doors stand: behind thick walls that is a good way
	var t = M.R.rooms[r].get("wt"); return maxf(0.14, float(t[w])) + 0.2 if t != null else 0.2
func _box(w, p, q, y0, y1, at, d) -> Array:
	var a = at - (d if int(w) < 2 else 0.2); var b = at + (0.2 if int(w) < 2 else d)
	return [Vector3(p - 0.01, y0, a), Vector3(q + 0.01, y1, b)] if int(w) in [0, 2] else [Vector3(a, y0, p - 0.01), Vector3(b, y1, q + 0.01)]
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
func tap(sp, far = 60.0) -> bool:   # a tap on the ground outside: go there; far: how far off the wall of the room stands
	if not ready(): return false
	var o = M.cam.project_ray_origin(sp); var d = M.cam.project_ray_normal(sp); var y = M.gt.y - 1.55
	if d.y > -0.03: return on and M._toward(o, d, 60.0)
	var t = 0.0; var H = M.hood
	while t < 45.0:   # along the ray until it meets the ground
		t += 0.2; if not on and t > far: return false
		var q = o + d * t; var g = H._floor(H.OX * q, y + H.OX.origin.y + 0.3); g = y if g > 90.0 else g - H.OX.origin.y
		if q.y <= g + 0.02:
			if not on and _in(q): return false
			return M._walk_to(Vector3(q.x, g, q.z))
	return on and M._toward(o, d, 60.0)
func _in(q) -> bool: return M.RM.any(func(r): return q.x > r.lo.x and q.x < r.hi.x and q.z > r.lo.z and q.z < r.hi.z and absf(q.y - r.lo.y) < 0.5)
func tick(dt, v: Vector3, moved: bool):   # what is close: another house's door you walk up to, the showroom, the golf cart
	if not on: return
	var H = M.hood; var w = H.OX * M.gt; H.gt = Vector3(w.x, w.y + 0.07, w.z); H.tgt = H.gt; H.fy = w.y - 1.55; H.dist = 1.0; H._stream(dt); H.yd.walk_gates(M.gt)
	tell -= dt; look -= dt
	if look < 0.0: _car()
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
func _car():
	look = 0.25; var H = M.hood
	if cart == null: cart = load("res://cart.gd").new(); cart.S = H; cart.M = M
	var bd = 1.9; var b = null
	for c in cart.cars():
		var g = cart.gap(c, Vector3(M.gt.x, M.gt.y, M.gt.z))
		if g < bd: bd = g; b = c
	var a = cand.n if cand != null and is_instance_valid(cand.n) else null; var z = b.n if b != null else null; var lost = cand != null and b == null
	cand = b
	if a != z or lost: M.emit("carnear", {"id": b.id, "b": b.has("b"), "big": b.has("hs")} if b != null else {})
func drive():   # over to the street, in that very car
	if not on or cand == null or not is_instance_valid(cand.n): return
	var o = M.hood.OX * cand.n.global_position; M.emit("enter", {"h": "street", "p": [M.gt.x, M.gt.z], "yaw": M.yaw, "car": [o.x, o.y, o.z], "j": M.still()})
func survey(d = {}):   # for the tests: everywhere that can be reached on foot from here, indoors and out, and where the way leads outside
	if d.has("p"):   # what is there at these spots of the house, coming from height y
		var o2 = []
		for q in d.p:
			var p = Vector3(q[0], q[1] + 1.55, q[2]); var w = M.hood.OX * Vector3(q[0], 0, q[2]); var y0 = M.hood.OX.origin.y; var T0 = Time.get_ticks_usec()
			var f = M.hood._floor(w, q[1] + y0); var T1 = Time.get_ticks_usec(); var b = M.hood._blocked(w, f); var T2 = Time.get_ticks_usec(); var g = M._foot(p); var T3 = Time.get_ticks_usec(); var h = M._bump(p); var T4 = Time.get_ticks_usec()
			o2.append([q, w, f, b, g, h, [T1 - T0, T2 - T1, T3 - T2, T4 - T3]])
		M.emit("survey", {"p": o2, "y0": M.hood.OX.origin.y, "tb": M.hood.tbox.size(), "yb": M.hood.yd.boxes.size()}); return
	var C = 0.24; var a = M.gt; var at = {Vector3i.ZERO: [a, false]}; var open = [Vector3i.ZERO]; var n = 0; var rooms = {}; var outs = {}; var road = false; var H = M.hood; var back = {}
	while n < open.size() and n < 60000:
		var k = open[n]; n += 1; var e = at[k]; var p = e[0]; var w = H.OX * p
		if not e[1]: rooms[M.RM[M._near(p - Vector3(0, 1.0, 0))].id] = 1
		elif n % 5 == 0:
			var r = H._road(w)
			if Vector2(r.x - w.x, r.z - w.z).length() < 3.6: road = true; continue
		for m in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1)]:
			var o = Vector3(a.x + (k.x + m.x) * C, p.y, a.z + (k.y + m.y) * C); var f = null; var g = false
			var c0 = Vector3i(k.x + m.x, k.y + m.y, roundi((p.y - 1.55) / 1.2))
			if at.has(c0) and at[c0][1] == e[1] and absf(at[c0][0].y - p.y) < 0.3: continue   # been there
			for h in 2:   # in two half steps, as feet go
				var q = Vector3(lerpf(p.x, o.x, (h + 1) * 0.5), o.y, lerpf(p.z, o.z, (h + 1) * 0.5)); f = M._foot(q); g = false
				if f == null: f = _ground(q, o.y - 1.55); g = f != null
				if f == null or M._bump(Vector3(q.x, f + 1.55, q.z)) > 0: f = null; break
				o.y = f + 1.55
			if f == null: continue
			if g and not M.HB.grow(6.0).has_point(o) and (absf(o.x) > 5.0 or o.z < 0.0 or o.z > 34.0 or road): continue
			var c = Vector3i(k.x + m.x, k.y + m.y, roundi(f / 1.2))
			if g != e[1]: var id = M.RM[M._near((p if g else o) - Vector3(0, 1.0, 0))].id; var dd = outs if g else back; dd[id] = dd.get(id, 0) + 1
			if at.has(c): continue
			at[c] = [o, g]; open.append(c)
	M.emit("survey", {"n": n, "road": road, "rooms": rooms.keys(), "out": outs, "back": back, "all": M.RM.map(func(r): return [r.id, r.out != null, r.lo.y])})
