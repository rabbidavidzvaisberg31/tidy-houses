extends RefCounted   # while walking: sit on a seat, lie on a bed, crouch, jump.  The place where the feet stand does not change, only the eyes move
var M; var eye = 0.0; var low = false; var hop = -1.0; var seat = null; var am = 0.0; var last = Vector3.ZERO; var near = null; var wait = 0.0; var tms = {}
func setup(m): M = m; return self
func kind(id) -> int: return int(M.defs[id].get("q", 0)) if M.defs.has(id) else 0
func reset():
	low = false; hop = -1.0; eye = 0.0; seat = null; am = 0.0; near = null; M.emit("pose", {"seat": 0, "low": false}); M.emit("seat", {})
func act(d):   # what the buttons send
	if d.has("low"): low = bool(d.low) and seat == null
	if d.has("jump") and hop < 0.0 and seat == null: low = false; hop = 0.0
	if d.has("up"): seat = null
	M.wake = 60; M.emit("pose", {"seat": seat.k if seat != null else 0, "low": low})
func sit(n: Node3D, id: String, gt: Vector3, yaw: float) -> float:   # returns the way to look
	var q = _spot(n, id, gt, yaw)
	if q == null: M.emit("pose", {"seat": 0, "low": low, "no": 1}); return yaw
	seat = q; low = false; hop = -1.0; last = q.p; M.wake = 120; M.emit("pose", {"seat": q.k, "low": false}); return q.yaw
func step(dt):   # true while something moves
	var w = -0.72 if low else 0.0; var e0 = eye; var a0 = am
	eye = lerpf(eye, w, 1.0 - exp(-dt * 9.0)); am = move_toward(am, 1.0 if seat != null else 0.0, dt * 1.9)
	if hop >= 0.0: hop += dt; if hop > 0.66: hop = -1.0
	return absf(eye - e0) > 0.0005 or am != a0 or hop >= 0.0
func at(p: Vector3) -> Vector3:   # where the eyes are when the head would be at p
	var h = p + Vector3(0, eye + (maxf(0.0, 3.2 * hop - 4.9 * hop * hop) if hop >= 0.0 else 0.0), 0)
	return h if am <= 0.0 else h.lerp(last, smoothstep(0.0, 1.0, am))
func look(F: Callable, gt: Vector3, yaw: float, fy: float, dt: float):   # the nearest seat within reach: L gives a list of [node, id, key]
	wait -= dt
	if wait > 0.0: return
	wait = 0.25; var bd = 0.85; var b = null
	if seat == null:
		for q in F.call():
			var k = kind(q[1])
			if k == 0 or not is_instance_valid(q[0]) or absf(q[0].global_position.y - fy) > 0.9: continue
			var n = q[0]; var o = n.global_position
			if Vector2(o.x - gt.x, o.z - gt.z).length() > 3.4: continue
			var a = M.assets[q[1]]; var l = n.global_transform.affine_inverse() * Vector3(gt.x, o.y, gt.z); var c = Vector3(clampf(l.x, a.lo.x, a.lo.x + a.sp.x), l.y, clampf(l.z, a.lo.z, a.lo.z + a.sp.z)); var d = Vector2(l.x - c.x, l.z - c.z).length(); var g = n.global_transform * c - gt
			if d > 0.12 and Vector2(g.x, g.z).normalized().dot(Vector2(-sin(yaw), -cos(yaw))) < 0.1: d += 0.5   # behind your back
			if d < bd: bd = d; b = q
	var key = b[2] if b != null else null
	if key != near or (b == null) != (near == null): near = key; M.emit("seat", {"u": key, "id": b[1], "k": kind(b[1])} if b != null else {})
func _spot(n: Node3D, id: String, gt: Vector3, yaw: float) -> Variant:   # a level place to sit, found on the model itself
	var a = M.assets[id]; var k = kind(id); var T = n.global_transform; var l = T.affine_inverse() * gt
	if not tms.has(id): tms[id] = a.mesh.generate_triangle_mesh()
	var tm = tms[id]; var lo = a.lo; var hi = a.lo + a.sp; var cx = (lo.x + hi.x) * 0.5; var cz = (lo.z + hi.z) * 0.5
	var top = func(x, z, y): var h = tm.intersect_ray(Vector3(x, y, z), Vector3.DOWN); return h.position.y if not h.is_empty() else -9.0
	var lw = PI + n.global_rotation.y
	if k == 2:   # head on the pillow, looking at the foot of the bed
		var x = cx if a.sp.x < 1.35 else clampf(l.x, cx - a.sp.x * 0.24, cx + a.sp.x * 0.24); var y = -9.0
		for z in [cz, cz + 0.3, cz - 0.3]: y = maxf(y, top.call(x, z, 1.0))
		if y < 0.02: return null
		return {"p": T * Vector3(x, y + 0.34, lo.z + minf(0.62, a.sp.z * 0.3)), "yaw": lw, "k": 2, "n": n}
	var xs = [cx]; var zs = []
	if k == 5:   # in the bath: along its length
		var al = a.sp.x > a.sp.z; var s = 1.0 if (l.x > cx if al else l.z > cz) else -1.0; var y = top.call(cx, cz, 0.75)
		if y < 0.02: return null
		var ey = maxf(y + 0.72, lo.y + minf(a.sp.y, 0.95) + 0.14); var o = Vector3(cx + s * a.sp.x * 0.24, ey, cz) if al else Vector3(cx, ey, cz + s * a.sp.z * 0.24); return {"p": T * o, "yaw": lw + (s * PI / 2 if al else PI if s < 0.0 else 0.0) + (PI if al else PI), "k": 5, "n": n}
	if a.sp.x > 1.05 or k == 3:
		xs = []; var i = lo.x + (0.3 if k != 3 else 0.18)
		while i <= hi.x - (0.3 if k != 3 else 0.18) + 0.001: xs.append(i); i += 0.12
		xs.sort_custom(func(p, q): return absf(p - l.x) < absf(q - l.x))
	var z = hi.z - 0.12
	while z > lo.z + (0.1 if k != 1 else a.sp.z * 0.25): zs.append(z); z -= 0.06
	if k == 3 and l.z < cz: zs.reverse()
	for x in xs:
		for z0 in zs:
			var y = top.call(x, z0, 1.02)
			if y < 0.1 or y > 0.86 or (k == 3 and y > 0.62): continue
			var s = -1.0 if k != 3 or l.z >= cz else 1.0; var y2 = top.call(x, z0 + s * 0.16, 1.02)
			if absf(y2 - y) > 0.09 and a.sp.z > 0.36: continue
			var w = lw if k == 1 else yaw if k == 4 else lw + (PI if l.z >= cz else 0.0)
			return {"p": T * Vector3(x, maxf(y, y2) + 0.74, z0 + s * (0.14 if k != 4 else 0.05)), "yaw": w, "k": k, "n": n}
	return null
