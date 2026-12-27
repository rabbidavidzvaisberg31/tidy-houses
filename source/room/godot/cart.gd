extends Node3D
# the golf cart: stands where it was left; get in and it drives like walking, only faster
var S; var M; var on = false; var v = 0.0; var st = 0.0; var a = 0.0; var y = 0.0; var tip = 0.0; var wh: Node3D; var near = false; var stuck = 0.0; var hum = -1.0
const EYE = Vector3(0.27, 1.53, -0.24); const DZ = 0.0855; const FAST = 9.5; const BACK = 3.0; const BASE = 1.78
func start(s, d):
	S = s; M = s.M; var b = Node3D.new(); add_child(b); ms.append_array(S._piece(b, "gc_body", d.get("c"), {}, true))
	wh = Node3D.new(); var h = Node3D.new(); h.position = Vector3(0.27, 0.97, 0.32 + DZ); h.rotation.x = 0.62; add_child(h); h.add_child(wh)
	var w = Node3D.new(); w.position = Vector3(0, -0.179, 0.102); wh.add_child(w); ms.append_array(S._piece(w, "gc_whl", null, {}, false)); if w.get_child_count() > 1: w.get_child(1).queue_free()   # no shadow of its own
	keep(); put(Vector3(d.at[0], 0, d.at[1]), d.yaw)
	on = true; var stay = may_stay(); on = false   # (standing, it would count as in its own way)
	if not stay: put(Vector3(2.3, 0, 19.0), PI)   # something was built there since
	S.relight()
var ms = []; var room = false
func keep(): S.tmat.append_array(ms)   # the street's things were laid out anew: stay among those that are lit
func put(p: Vector3, turn: float):
	a = turn; y = S._floor(p, 0.4); if y > 90.0: y = 0.0
	position = Vector3(p.x, y, p.z); rotation = Vector3(0, a, 0)
func ahead() -> Vector3: return Vector3(sin(a), 0, cos(a))
func inside(p: Vector3) -> bool: var l = (p - position).rotated(Vector3.UP, -a); return absf(l.x) < 0.95 and l.z < 1.75 and l.z > -1.75
func hit(o: Vector3, d: Vector3) -> bool: var i = global_transform.affine_inverse(); return AABB(Vector3(-0.7, 0, -1.5), Vector3(1.4, 2.0, 3.0)).intersects_ray(i * o, i.basis * d) != null
func free_at(p: Vector3, turn: float, from: float) -> bool:   # every corner on level ground, and nothing in the way
	var lo = 99.0; var hi = -99.0
	for q in [Vector2(0, 0), Vector2(0.42, 1.2), Vector2(-0.42, 1.2), Vector2(0.42, -1.2), Vector2(-0.42, -1.2), Vector2(0.45, 0), Vector2(-0.45, 0)]:
		var w = p + Vector3(q.x, 0, q.y).rotated(Vector3.UP, turn); var f = S._floor(w, from)
		if f > 90.0 or absf(f - from) > 0.32 or S._blocked(w, f): return false
		lo = minf(lo, f); hi = maxf(hi, f)
	return hi - lo < 0.55
func may_stay() -> bool:   # where it was driven to is good enough, tight or not, unless it now stands inside something
	var n = 0
	for q in [Vector3(0, 0, 0), Vector3(0, 0, 0.8), Vector3(0, 0, -0.8), Vector3(0.4, 0, 0), Vector3(-0.4, 0, 0)]:
		var w = position + q.rotated(Vector3.UP, a); var f = S._floor(w, y + 0.2)
		if f > 90.0 or S._blocked(w, f): n += 1
	return n < 3
func come():   # called from afar: it draws up beside you
	for r in 60:
		for j in 12:
			var p = Vector3(S.gt.x, 0, S.gt.z) + Vector3(0, 0, 0.3 * r).rotated(Vector3.UP, j * TAU / 12.0)
			for t in [S.gy + PI, S.gy + PI * 0.5, S.gy]:
				if free_at(p, t, S.fy): y = S.fy; put(p, t); return
			if r == 0: break
func get_in():
	if Vector2(S.gt.x - position.x, S.gt.z - position.z).length() > 14.0: on = true; come(); on = false
	on = true; v = 0.0; st = 0.0; S.goal = null; S.way = []; S.face = null; S.gy = a + PI; S.gp = 0.16; seat(); M.emit("cart", {"on": true, "at": [position.x, position.z], "yaw": a})
func seat(): S.fy = y; S.gt = global_transform * EYE
func get_out():
	on = false; v = 0.0; wh.rotation.z = 0.0; st = 0.0; S.goal = null; S.way = []
	for q in [Vector3(1.35, 0, 0), Vector3(-1.35, 0, 0), Vector3(1.3, 0, -1.0), Vector3(-1.3, 0, -1.0), Vector3(0, 0, -2.2), Vector3(0, 0, 2.2)]:
		var p = position + q.rotated(Vector3.UP, a); var f = S._floor(p, y)
		if f < 90.0 and absf(f - y) < 0.4 and not S._blocked(p, f): S.fy = f; S.gt = Vector3(p.x, f + 1.62, p.z); break
	S.gp = 0.0; M.emit("cart", {"on": false, "at": [position.x, position.z], "yaw": a}); near = false
func drive(dt: float):
	var thr = -M.stick.y; var turn = -M.stick.x; dt = minf(dt, 0.1)
	if M.stick.length() > 0.05: S.goal = null; S.way = []
	elif S.goal != null:   # tapped somewhere: steer there
		var d = S.goal - position; d.y = 0; var l = d.length(); var e = angle_difference(a, atan2(d.x, d.z))
		if l < 1.6 or stuck > 0.6: S.goal = null; stuck = 0.0
		else: turn = clampf(e * 1.6, -1.0, 1.0); thr = clampf(l / 7.0, 0.22, 1.0) * clampf(1.25 - absf(e), 0.3, 1.0)
	else: thr = 0.0
	var to = thr * (FAST if thr > 0.0 else BACK); v = move_toward(v, to, dt * (4.5 if absf(to) > absf(v) else 9.0))
	st = move_toward(st, turn * lerpf(0.62, 0.20, clampf(absf(v) / FAST, 0.0, 1.0)), dt * 1.7); wh.rotation.z = -st * 3.2
	if absf(v) > 0.01:
		M.wake = 30; var n = maxi(1, ceili(absf(v) * dt / 0.12)); var ok = true
		for i in n:
			var a2 = a + v * tan(st) / BASE * dt / n; var mid = position - ahead() * 0.86; var p = mid + Vector3(sin(a2), 0, cos(a2)) * (v * dt / n + 0.86); p.y = 0.0   # it turns about the back axle
			if free_at(p, a2, y) or (not free_at(position, a, y) and not S._blocked(p, S._floor(p, y))): a = wrapf(a2, -PI, PI); y = S._floor(p, y); position = Vector3(p.x, position.y, p.z)
			else: ok = false; break
		if ok: stuck = 0.0
		else: v = 0.0; stuck += dt
		if S.touches.is_empty(): S.gy = lerp_angle(S.gy, a + PI, 1.0 - exp(-dt * 5.0)); S.gp = lerpf(S.gp, 0.16, 1.0 - exp(-dt * 2.0))
	var f = S._floor(position + ahead() * 1.0, y); var b = S._floor(position - ahead() * 1.0, y)
	if f < 90.0 and b < 90.0: tip = lerpf(tip, atan2(b - f, 2.0), 1.0 - exp(-dt * 8.0))
	position.y = lerpf(position.y, y, 1.0 - exp(-dt * 12.0)); rotation = Vector3(tip, a, 0); seat()
	var h = snappedf(absf(v) / FAST, 0.05)
	if h != hum: hum = h; M.emit("cartgo", {"v": h})
func step(dt: float):   # on foot: are you standing beside it?
	if on: drive(dt); return
	var r = S.walk and (S.gt.z > S.zt + 15.0 and absf(S.gt.x) < 11.0 or S.gt.z > S.zt + 21.2 and absf(S.gt.x) < 19.8)   # in the showroom there is no driving
	if r != room: room = r; M.emit("cartroom", {"on": r})
	var d = Vector2(S.gt.x - position.x, S.gt.z - position.z).length(); var n = S.walk and d < (3.2 if near else 2.7)
	if n != near: near = n; M.emit("cartnear", {"on": n})
