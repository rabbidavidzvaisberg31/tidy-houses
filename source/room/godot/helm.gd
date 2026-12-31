extends RefCounted
# the water: where there is some, how high it stands, and how a boat is steered on it. Getting in and out, and keeping where it was left, goes as with a car (cart.gd)
# each boat: meters a second, how deep it sits, what drives it (o oars, p paddle, f pedals, m motor, e electric motor, s sail), half its width at the water, from its stern to its bow, how high its sides are,
# its highest part [half width, from, to, height], where whoever is in it sits [to the side, up, along, 1 facing back or 2 standing], and for one without a floor above the water the room inside that stays dry [half width, forward, back, up to a flat stern]
const W = {
	"wb_row": [3.4, 0.135, "o", 0.60, -2.05, 1.98, 0.62, null, [0.0, 0.385, -0.33, 1], null],
	"wb_skf": [8.0, 0.12, "m", 0.76, -2.40, 2.35, 0.62, [0.1, -2.4, -2.1, 1.04], [0.22, 0.42, -1.72, 0], null],
	"wb_ped": [2.6, 0.18, "f", 0.82, -1.35, 1.35, 0.45, [0.66, -1.2, 0.3, 1.39], [-0.32, 0.55, -0.42, 0], null],
	"wb_can": [4.6, 0.165, "e", 0.92, -2.75, 2.75, 0.85, [0.86, -2.0, 1.6, 1.755], [-0.50, 0.56, 0.98, 0], null],
	"wb_dng": [5.0, 0.12, "s", 0.74, -2.05, 1.95, 0.60, [0.1, -1.3, 0.8, 5.22], [-0.38, 0.36, -1.05, 0], null],
	"wb_lau": [11.0, 0.24, "m", 0.94, -3.15, 3.10, 0.97, [0.7, 0.4, 1.1, 1.14], [-0.38, 0.50, -0.29, 0], null],
	"wb_jet": [13.0, 0.18, "m", 0.55, -1.45, 1.45, 0.70, [0.35, -0.3, 0.7, 1.12], [0.0, 0.83, -0.32, 0], null],
	"wb_gon": [3.0, 0.11, "p", 0.66, -3.70, 3.70, 0.55, [0.1, 4.6, 5.5, 1.62], [-0.10, 0.69, -3.15, 2], null],
	"wb_slo": [4.8, 0.175, "e", 1.05, -2.95, 2.95, 0.90, [0.1, -1.9, -0.4, 1.09], [0.40, 0.56, -1.85, 0], null],
	"canoe": [3.4, 0.11, "p", 0.42, -2.05, 2.05, 0.60, null, [0.0, 0.36, -1.05, 0], [0.35, 1.52, 1.52, 9.0]],
	"kayak": [4.2, 0.10, "p", 0.30, -1.45, 1.45, 0.45, null, [0.0, 0.14, -0.10, 0], [0.24, 1.05, 1.05, 9.0]],
	"supbd": [2.8, 0.13, "p", 0.36, -1.50, 1.50, 0.20, null, [0.0, 0.19, -0.10, 2], null],
	"pl_boa": [3.2, 0.13, "o", 0.60, -1.80, 1.80, 0.70, null, [0.0, 0.42, -0.10, 1], [0.49, 1.74, 1.70, 9.0]],
	"yach": [10.0, 1.6, "m", 3.85, -17.7, 23.9, 3.6, null, null, null],
	"sailb": [6.0, 1.8, "s", 2.85, -12.9, 10.8, 2.3, null, null, null],
	"hbot": [4.0, 0.6, "m", 3.1, -9.5, 10.4, 1.8, null, null, null],
	"bo_tnd": [7.5, 0.16, "m", 0.84, -1.55, 1.50, 0.60, [0.1, -1.5, -1.2, 0.91], [0.36, 0.50, -0.85, 0], [0.47, 0.92, 9.0, 1.42]],
	"mr_slp": [6.0, 0.27, "s", 1.02, -3.50, 3.10, 1.05, [0.1, -1.6, 2.6, 9.46], [-0.60, 0.68, -1.9, 0], null],
	"mr_cat": [8.0, 0.16, "s", 1.14, -2.35, 2.20, 0.60, [0.1, -1.0, 2.0, 7.55], [-0.78, 0.52, -0.6, 0], null],
	"mr_bow": [12.0, 0.24, "m", 1.02, -3.00, 2.70, 1.00, [0.92, -1.6, 0.6, 2.14], [-0.44, 0.55, -0.62, 0], null],
	"mr_cab": [9.0, 0.38, "m", 1.20, -3.90, 3.40, 1.25, [1.05, -1.3, 1.5, 3.44], [-0.45, 0.98, -0.3, 0], null],
}
const ACROSS = {"pl_boa": 1.0, "yach": -1.0, "sailb": -1.0, "hbot": -1.0}   # their bows point along x
const DECK = {"yach": 2.70, "sailb": 1.43, "hbot": 0.90}   # the large boats: how high their deck is over the water. They keep to the sea
const TALK = 5.0; const WEST = -300.0; const NORTH = -290.0; const SOUTH = 385.0   # as far out as anyone may go
const QUIET = 5.5   # and as fast on the river and in the harbor
var S; var M; var C; var id = ""; var off = 0.0; var pts = PackedVector3Array(); var vel = Vector3(); var yr = 0.0; var ph = 0.0; var said = 0.0; var stuck = 0.0; var t = 0.0; var ship = []; var from = Transform3D(); var gt0 = Vector3(); var fy0 = 0.0
var pool = PackedVector2Array(); var pr = Rect2(); var oars = []; var body = null; var wake = null; var trail = []; var wmt = null
func setup(s, m, c):
	S = s; M = m; C = c
	for q in S.TOWN.get("sail", {}).get("poly", []): pool.append(Vector2(q[0], q[1]))
	if pool.size(): pr = Rect2(pool[0], Vector2()); for q in pool: pr = pr.expand(q)
	return self

# ---------- the water
func inside(p: Vector3) -> bool: var v = Vector2(p.x, p.z); return pr.has_point(v) and Geometry2D.is_point_in_polygon(v, pool)
func level(p: Vector3) -> float:   # how high it stands there, or -99 where there is none
	if S.in_cove(p): return S.RIV - 0.019
	if pool.size() and inside(p):
		var b = 1e9; var y = S.RIV
		for r in S.TOWN.river: var d = (r[0] - p.x) * (r[0] - p.x) + (r[1] - p.z) * (r[1] - p.z); if d < b: b = d; y = r[2]
		return y - 0.02
	return -0.35 if p.x < -50.0 else -99.0
func afloat(k: String, p: Vector3) -> float:   # where a boat put down there comes to lie
	var y = level(p); return y - sunk(k) if W.has(k) and y > -90.0 else -99.0
func sunk(k: String) -> float: return -DECK[k] if DECK.has(k) else W[k][1]   # how far its own zero lies under the water
func _deep(p: Vector3, d: float) -> bool: return p.x < (-49.5 if absf(p.z - S.pz) < 26.0 else maxf(-49.5 - (absf(p.z - S.pz) - 26.0) * 1.2, -50.0 - d * 22.0)) if big else S.in_cove(p) or inside(p) or p.x < -40.0 - (d + 0.39) / 0.045   # the beach shelves gently
func over(p: Vector3) -> float:   # how high the arch of a bridge is there
	for a in S.TOWN.get("sail", {}).get("arch", []):
		if not S.built.has(a.id): continue
		var d = p - Vector3(a.x, 0, a.z); var u = d.x * sin(a.a) + d.z * cos(a.a); var v = d.x * cos(a.a) - d.z * sin(a.a)
		if absf(v) > 7.15 or absf(u) > a.l * 0.5: continue
		u = u / (a.l * 0.5) / 0.74; return -99.0 if absf(u) >= 1.0 else a.f + (a.c - a.f) * pow(1.0 - u * u, 0.375)
	return 99.0
func _plank(p: Vector3) -> float:   # the underside of a wooden footbridge
	for s in S.flrb.get(S.cell(p), []):
		if s.size() < 10 or not str(s[9]).begins_with("m") or minf(s[7], s[8]) < C.y + 0.6: continue
		var x = p.x - s[0]; var z = p.z - s[1]; var lx = x * cos(s[2]) - z * sin(s[2]); var lz = x * sin(s[2]) + z * cos(s[2])
		if lx > s[3] - 0.3 and lx < s[4] + 0.3 and lz > s[5] - 0.1 and lz < s[6] + 0.1: return minf(s[7], s[8]) - 0.32
	return 99.0
func _hits(p: Vector3, y: float, h: float) -> bool:   # a pile, a wall, a stone, a float, a landing stage or something that lies about, from y up to h above it
	for s in S.solb.get(S.cell(p), []):
		if big and absf(s[1] - ship_.h.x) < 0.01 and absf(s[2] - ship_.h.z) < 0.01: continue   # its own rail
		if s[0] == "c":
			if Vector2(p.x - s[1], p.z - s[2]).length() < s[3] + 0.05: return true
		elif s.size() < 10 or (y + h > s[8] and y < s[9]):
			var x = p.x - s[1]; var z = p.z - s[2]; var c = cos(s[3]); var q = sin(s[3]); var lx = x * c - z * q; var lz = x * q + z * c
			if lx > s[4] - 0.05 and lx < s[5] + 0.05 and lz > s[6] - 0.05 and lz < s[7] + 0.05: return true
	for s in S.flrb.get(S.cell(p), []):
		if s.size() > 9 or minf(s[7], s[8]) > y + 1.5 or big and absf(s[0] - ship_.h.x) < 0.01 and absf(s[1] - ship_.h.z) < 0.01: continue   # a bridge, or a deck high up on stilts
		var x = p.x - s[0]; var z = p.z - s[1]; var c = cos(s[2]); var q = sin(s[2]); var lx = x * c - z * q; var lz = x * q + z * c
		if lx > s[3] - 0.04 and lx < s[4] + 0.04 and lz > s[5] - 0.04 and lz < s[6] + 0.04: return true
	for q in bx:
		var l = q[0] * Vector3(p.x, 0, p.z); var bb = q[1]
		if bb is AABB and l.x > bb.position.x - 0.05 and l.x < bb.end.x + 0.05 and l.z > bb.position.z - 0.05 and l.z < bb.end.z + 0.05 and y + h > bb.position.y - l.y and y < bb.end.y - l.y: return true
	for q in ship: var l = q[0] * p; if l.x > q[1] and l.x < q[2] and l.z > q[3] and l.z < q[4]: return true
	return false
var why = ""; var rub = 0.0; var big = false; var ship_ = null; var bx = []; var net = null; var bk = 0.0; var tries = 0
func bad(p: Vector3, a: float, least = 99) -> int:   # how many points of the hull would be where they cannot be; why: what is in the way
	var n = 0; var w = W[id]; var y = C.y - (DECK[id] if big else 0.0); var s = sin(a); var c = cos(a)
	for q in pts:
		var g = Vector3(p.x + q.x * c + q.z * s, 0, p.z - q.x * s + q.z * c)
		if q.y > w[6]: if y + q.y > over(g) - 0.06: n += 1; why = "low"   # only its highest part
		elif g.x < WEST or g.z < NORTH or g.z > SOUTH: n += 1; why = "far"
		elif not _deep(g, w[1]): n += 1; why = "shal" if big else "up" if g.x > 63.0 and g.z < -94.0 else "land"
		elif y + q.y > over(g) - 0.05: n += 1; why = "low" if over(g) > -9.0 else "land"
		elif _hits(g, y, q.y): n += 1; why = "thing"
		if n > least: return n
	return n
func _hull():
	var w = W[id]; pts = PackedVector3Array(); var k = maxi(3, ceili((w[5] - w[4]) / (1.6 if big else 0.8))); var b0 = w[5] * 0.25
	for i in k + 1:
		var z = lerpf(w[4], w[5], float(i) / k); var x = w[3] * (1.0 if z < b0 else pow(maxf(0.0, 1.0 - pow((z - b0) / (w[5] - b0), 2.0)), 0.6))
		if x < 0.1: pts.append(Vector3(0, w[6], z))
		else: pts.append(Vector3(x, w[6], z)); pts.append(Vector3(-x, w[6], z))
	if w[7] != null: for x in [-w[7][0], 0.0, w[7][0]]: for z in [w[7][1], (w[7][1] + w[7][2]) * 0.5, w[7][2]]: pts.append(Vector3(x, w[7][3], z))

# ---------- steering
func ahead() -> Vector3: var a = C.a + off; return Vector3(sin(a), 0, cos(a))
func start(k: String):
	id = k; big = DECK.has(k); off = PI * 0.5 * ACROSS.get(k, 0.0); vel = Vector3(); yr = 0.0; ph = 0.0; t = 0.0; stuck = 0.0; trail = []; from = C.nd.global_transform; gt0 = S.gt; fy0 = S.fy; ship = []; C.y = afloat(k, C.nd.global_position); _hull()
	for h in S.H:
		var q = W.get(h.kind) if DECK.has(h.get("kind", "")) else null
		if q != null and h.id != C.car.get("h", ""): ship.append([Transform3D(Basis(Vector3.UP, h.a), Vector3(h.x, 0, h.z)).affine_inverse(), -q[5] - 0.3, -q[4] + 0.3, -q[3] - 0.3, q[3] + 0.3])
	if big: ship_ = load("res://ship.gd").new().start(S, C.car.hs, C.nd); bx = C.cars().filter(func(c): return c.has("b") and not c.has("h")).map(func(c): return [c.n.global_transform.affine_inverse(), AABB(M.assets[c.id].lo, M.assets[c.id].sp)])
	out = big; _eye(); _row()
	wake = MeshInstance3D.new(); wake.mesh = ImmediateMesh.new(); wmt = S.sm("wake"); wmt.render_priority = 4; wake.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; S.add_child(wake)
func stop():
	bx = []; ship_ = null; big = false
	_whole()
	if is_instance_valid(wake): wake.queue_free()
	wake = null; id = ""
func say(k: String):
	if t < said: return
	said = t + TALK; M.emit("boatsay", {"k": k})
func drive(dt: float):
	dt = minf(dt, 0.1); t += dt; if said > t + TALK: said = 0.0
	if big and not ship_.off(): _cast(dt); return
	var w = W[id]; var n = C.nd; var at = n.global_position; var a = C.a + off; var wl = M.wheel(); var thr = wl.y; var turn = wl.x; var len = w[5] - w[4]; var hand = w[2] in ["o", "p", "f"]
	if M.gas == null and absf(M.stick.y) < 0.35: thr *= 0.4   # pushed to the side it turns nearly on the spot
	if wl.length() > 0.05:
		S.goal = null; S.way = []
		if S.help and not big:
			if bk > 0.0: bk -= dt; thr = -0.8; turn = side
			elif thr > 0.0 and stuck > 0.6: bk = 1.4; stuck = 0.0; side = _open(at)   # against the bank: back off a little and turn to the open water
			elif thr > 0.0: turn = _stream(at, turn)
	elif S.goal != null:   # tapped somewhere: steer there
		var d = S.goal - at; d.y = 0; var l = d.length(); var e = angle_difference(a, atan2(d.x, d.z)); var on = S.way.size() > 0
		if stuck > 0.5 and bk <= 0.0: bk = 1.6; tries += 1; stuck = 0.0
		if l < ((4.0 if S.goal.x < 60.0 else 1.6) if on else 1.2 + len * 0.5): S.goal = S.way.pop_front() if on else null; tries = 0
		elif tries > 4: S.goal = null; S.way = []; tries = 0
		elif bk > 0.0: bk -= dt; turn = clampf(e * 1.5, -1.0, 1.0); thr = -0.8   # back off a little first
		else: turn = clampf(e * 1.5, -1.0, 1.0); thr = clampf(l / 9.0, 0.25 if not on else 0.6, 1.0) * clampf(1.25 - absf(e) * 0.8, 0.12, 1.0)
	else: thr = 0.0
	var near = at.x > -72.0 or big and at.x > -145.0 and absf(at.z - S.pz) < 60.0; var top = minf(w[0], QUIET) if near else w[0]; var to = thr * (top if thr > 0.0 else minf(top, 3.0) * 0.55)
	C.v = move_toward(C.v, to, dt * ((top * 0.42 if absf(to) > absf(C.v) else 0.5 + absf(C.v) * 0.55) if C.v * to >= 0.0 else top * 0.6))
	var fast = clampf(4.6 / len, 0.20 if big else 0.42, 1.15); yr = lerpf(yr, turn * lerpf(fast * (0.75 if hand else 0.45), fast, clampf(absf(C.v) / 2.5, 0.0, 1.0)), 1.0 - exp(-dt * 3.0))
	vel = vel.lerp(ahead() * C.v, 1.0 - exp(-dt * (2.6 if hand else 0.9 if big else 1.9)))   # it slides on a little before it follows its bow
	if vel.length() > 0.02 or absf(yr) > 0.01:
		C.tk += dt; if not big: bx = C._close(S.tbox, at, 0) + C._close(S.yd.boxes, at, 1)
		var k = maxi(1, ceili(maxf(vel.length(), absf(yr) * len * 0.5) * dt / 0.16)); var p0 = Vector3(at.x, 0, at.z); var n0 = bad(p0, a); var free = true
		for i in k:
			var a2 = a + yr * dt / k; var p = p0 + vel * dt / k; why = ""; var g = bad(p, a2, n0)
			if g == 0 or g <= n0 and (n0 == 0 or g < n0 or _off(p, p0)): p0 = p; a = a2; n0 = g; continue
			var ok = false; var side = Vector3(ahead().z, 0, -ahead().x); var y0 = why
			var o = p0 + ahead() * 0.04 * signf(thr if absf(thr) > 0.05 else C.v)
			for e in [[p, a, 0.98, 0.98], [p + side * 0.06, a2, 0.9, 0.97], [p - side * 0.06, a2, 0.9, 0.97], [p + side * 0.06, a, 0.9, 0.97], [p - side * 0.06, a, 0.9, 0.97], [p0, a2, 0.4, 0.6], [p0 + side * 0.05, a2, 0.5, 0.7], [p0 - side * 0.05, a2, 0.5, 0.7], [o + side * 0.05, a, 0.5, 0.9], [o - side * 0.05, a, 0.5, 0.9]]:   # brushing along something
				g = bad(e[0], e[1], n0)
				if g != 0 and g >= n0: continue
				if e[1] == a: yr *= 0.3
				p0 = e[0]; a = e[1]; n0 = g; ok = true; vel *= e[2]; C.v *= e[3]; break
			why = y0
			if not ok: vel *= -0.12; C.v *= 0.2
			if not ok: free = false; yr *= 0.3; break
		var gone = Vector2(p0.x - at.x, p0.z - at.z).length(); at.x = p0.x; at.z = p0.z; C.a = wrapf(a - off, -PI, PI)
		if gone < absf(C.v) * dt * 0.2 + 0.002 and absf(thr) > 0.05 and absf(yr) < 0.5 or not free: stuck += dt
		else: stuck = 0.0
		rub = rub + dt if why != "" else maxf(0.0, rub - dt)
		if not free or rub > 0.6: if why in ["low", "far", "up", "shal"] and absf(thr) > 0.1: say(why if why != "low" or w[7] == null or w[7][3] < 3.0 else "mast")
	if S.touches.is_empty() and absf(C.v) > 0.15: S.gy = lerp_angle(S.gy, a + PI, 1.0 - exp(-dt * (1.8 if out else 6.0))); S.gp = lerpf(S.gp, 0.24 if out else low(), 1.0 - exp(-dt * 1.5))
	M.wake = 30; var y = level(at); if y > -90.0: C.y = lerpf(C.y, y - sunk(id), 1.0 - exp(-dt * 6.0))
	_ride(dt, at, y, hand)
	_stroke(dt, thr, turn); _foam(dt, at, y); C._beams(dt)
	if W[id][9] != null: S.hulls()
	var hm = snappedf(clampf(absf(C.v) / w[0], 0.0, 1.0), 0.05)
	if hm != C.hum: C.hum = hm; M.emit("cartgo", {"v": hm, "k": w[2]})
var side = 1.0; var lean = 0.0
func _open(at: Vector3) -> float:   # the side with more water: 1 left, -1 right
	var n = [0, 0]; var w = W[id]
	for j in 2:
		for i in range(1, 9): var e = C.a + off + (1.0 if j == 0 else -1.0); var p = Vector3(at.x, 0, at.z) + Vector3(sin(e), 0, cos(e)) * i * 1.2; if not _deep(p, w[1]) or _hits(p, C.y, w[6]): n[j] += 1
	return 1.0 if n[0] <= n[1] else -1.0
func _stream(at: Vector3, turn: float) -> float:   # on the river the boat follows the water and lines up with the bridges by itself, unless you turn
	lean = lerpf(lean, turn, 0.12); var R = S.TOWN.river; var b = 1; var m = 1e9; var p = Vector3(at.x, 0, at.z)
	for i in range(1, R.size()):
		if R[i][2] > 0.05: continue
		var c = Geometry3D.get_closest_point_to_segment(p, Vector3(R[i - 1][0], 0, R[i - 1][1]), Vector3(R[i][0], 0, R[i][1])); var l = c.distance_squared_to(p); if l < m: m = l; b = i
	if m > 90.0 or absf(lean) > 0.4: return turn
	var d = Vector3(R[b][0] - R[b - 1][0], 0, R[b][1] - R[b - 1][1]); var s = 1 if d.dot(ahead()) > 0.0 else -1
	if absf(d.normalized().dot(ahead())) < 0.5: return turn
	var g = null; var i = b if s > 0 else b - 1; var need = 7.0 + absf(C.v) * 1.2
	while i >= 0 and i < R.size() and R[i][2] < 0.05:
		g = Vector3(R[i][0], 0, R[i][1]); if g.distance_to(p) > need: break
		i += s
	if g == null or g.distance_to(p) < need * 0.6: return turn
	return clampf(turn + clampf(angle_difference(C.a + off, atan2(g.x - p.x, g.z - p.z)) * 1.6, -1.0, 1.0) * clampf(1.0 - absf(lean) * 2.4, 0.0, 1.0), -1.0, 1.0)
func race(d) -> Array:   # for the tests: a wobbling thumb steers every small boat. [id, meters, times it lay still, seconds against something, longest, m/s]
	var o = []; var id0 = id; var T0 = C.nd.global_transform; var a0 = C.a; var y0 = C.y
	for k in d.get("ids", W.keys()):
		if DECK.has(k): continue
		id = k; off = PI * 0.5 * ACROSS.get(k, 0.0); _hull(); C.nd.global_position = Vector3(d.at[0], 0, d.at[1]); C.a = d.at[2] - off; C.y = afloat(k, C.nd.global_position); C.v = 0.0; vel = Vector3(); yr = 0.0; stuck = 0.0; bk = 0.0
		seed(int(d.get("seed", 1))); var wob = 0.0; var m = 0.0; var n = int(float(d.get("t", 60.0)) / 0.05); var hit = 0.0; var halt = 0; var was = false; var tr = []; var best = 0.0; var run = 0.0
		for i in n:
			if i % 8 == 0: wob = randfn(0.0, float(d.get("wob", 0.25)))
			M.stick = Vector2(clampf(wob, -1, 1), -1.0).limit_length(1.0); M.gas = d.get("g"); var q = C.nd.global_position; drive(0.05); var z = C.nd.global_position; m += Vector2(z.x - q.x, z.z - q.z).length()
			var h = stuck > 0.0 or bk > 0.0; hit += 0.05 if h else 0.0; run = run + 0.05 if h else 0.0; best = maxf(best, run); if h and not was: halt += 1
			was = h
			if i % 80 == 0: tr.append([snappedf(z.x, 0.1), snappedf(z.z, 0.1)])
		o.append([k, roundi(m), halt, snappedf(hit, 0.1), snappedf(best, 0.1), snappedf(m / float(d.get("t", 60.0)), 0.1)] + ([tr] if d.has("tr") else []))
	id = id0; off = PI * 0.5 * ACROSS.get(id, 0.0); _hull(); C.nd.global_transform = T0; C.a = a0; C.y = y0; C.v = 0.0; vel = Vector3(); M.stick = Vector2(); M.gas = null; return o
func _cast(dt: float):   # away from the pier first
	var at = C.nd.global_position + ship_.leaving(dt); S.goal = null; S.way = []; M.wake = 30; _ride(dt, at, level(at), false); C._beams(dt)
func _ride(dt: float, at: Vector3, _y: float, hand: bool):   # how it lies in the water, and everybody and everything on it
	var w = W[id]; var n = C.nd; var still = clampf(5.0 / (w[5] - w[4]), 0.15, 1.0)
	var sea = clampf((-55.0 - at.x) / 40.0, 0.0, 1.0); var up = 0.0 if hand else clampf(C.v / w[0], 0.0, 1.0)   # a fast boat lifts its bow
	C.tip = -0.045 * up * still + (0.004 + 0.007 * sea) * still * sin(t * 1.35) + (0.012 * sin(ph * 2.0) * minf(1.0, absf(C.v)) if hand else 0.0); C.roll = -0.10 * yr * clampf(C.v / 4.0, 0.0, 1.0) + (0.006 + 0.010 * sea) * lerpf(still, 1.0, 0.3) * sin(t * 1.0 + 0.8)
	if off != 0.0: var q = C.tip; C.tip = C.roll * signf(off); C.roll = -q * signf(off)
	at.y = C.y + (0.008 + 0.010 * sea) * sin(t * 1.6); n.global_position = at; C._pose(0.0); seat()
	if big: ship_.move(n)
func _off(p: Vector3, p0: Vector3) -> bool: var m = level(p0) < -90.0; return m and level(p) > -90.0 or not m and why == "thing"   # out of a tight spot
func to(g: Vector3):   # a tap on the water: straight there, or along the river and round the docks
	S.goal = g; S.way = []; tries = 0; bk = 0.0; var a = C.nd.global_position; a.y = 0; g.y = 0; if not big: bx = S.tbox + S.yd.boxes
	if clear(a, g): return
	if net == null:
		net = AStar2D.new(); var L = S.TOWN.river.filter(func(r): return r[2] < 0.05).map(func(r): return Vector2(r[0], r[1]))
		for i in L.size(): net.add_point(i, L[i]); if i > 0: net.connect_points(i - 1, i)
		var n = L.size(); var k = net.get_closest_point(Vector2(43, 68))
		for q in [[Vector2(50, 100), k], [Vector2(56, 119), n], [Vector2(61.6, 120.8), n + 1], [Vector2(66.3, 121.0), n + 2], [Vector2(55.5, 129), n + 1], [Vector2(-85, 110), n - 1], [Vector2(-95, 200), n + 5], [Vector2(-160, 212), n + 6], [Vector2(-160, 280), n + 7], [Vector2(-95, 290), n + 8], [Vector2(69.7, 126.6), n + 3], [Vector2(70.6, 134), n + 10]]: var i = net.get_point_count(); net.add_point(i, q[0]); net.connect_points(i, q[1])
	var i0 = _join(a); var i1 = _join(g)
	if i0 < 0 or i1 < 0: return
	for q in net.get_point_path(i0, i1): S.way.append(Vector3(q.x, 0, q.y))
	S.way.append(g); S.goal = S.way.pop_front()
func _join(p: Vector3) -> int:
	var v = Vector2(p.x, p.z); var I = Array(net.get_point_ids()); I.sort_custom(func(x, y): return net.get_point_position(x).distance_squared_to(v) < net.get_point_position(y).distance_squared_to(v))
	for i in I.slice(0, 6): var q = net.get_point_position(i); if clear(p, Vector3(q.x, 0, q.y)): return i
	return -1
func clear(a: Vector3, b: Vector3) -> bool:   # nothing but deep water between here and there
	var d = b - a; var l = d.length(); if l < 0.5: return true
	d /= l; var w = W[id]; var sd = Vector3(d.z, 0, -d.x) * (w[3] + 0.15)
	for s in 2:
		var x = 0.6
		while x < l:
			for k in [0, 1, -1]: var p = a + d * x + sd * k; if s == 0 and not _deep(p, w[1]) or s == 1 and _hits(p, C.y - (DECK[id] if big else 0.0), w[6]): return false
			x += 2.0 if s == 0 else 0.7
	return true
var out = false; var eye = Vector3(); var duck = 0.0   # out: the boat is seen from outside instead of from your place in it
const EYE = {"mr_slp": [-0.60, 1.88, -1.95], "mr_cab": [-0.45, 2.02, 1.25], "wb_row": [0.0, 1.14, -1.60], "wb_ped": [-0.32, 1.04, -0.42], "wb_gon": [0.0, 2.24, -3.55], "pl_boa": [0.0, 1.16, -1.15]}   # where you look from, if not from the seat
func _eye():
	if big: return
	var q = W[id][8]; duck = 0.0; eye = Vector3(EYE[id][0], EYE[id][1], EYE[id][2]) if EYE.has(id) else Vector3(q[0], q[1] + (1.55 if q[3] == 2 else 0.74), q[2])
func low() -> float: return 0.30 if W[id][8][3] == 2 and id != "wb_gon" else 0.10   # how far down you look
func view(v): out = v or big; C.look_ = 0.0; S.gp = 0.24 if out else low(); S.gy = C.a + off + PI; seat(); M.wake = 30
func seat():   # from your own place in it, the head down under a low bridge; or from behind and a little above, and low enough to look through under the bridge
	if not out:
		var n = C.nd.global_transform; var b = n.basis.orthonormalized() * Basis(Vector3.UP, off); var p = n.origin + b * eye; var f = ahead(); var lim = 99.0
		for u in [-1.2, -0.6, 0.0, 0.6, 1.4, 2.2, 3.0]: lim = minf(lim, minf(over(p + f * u) if over(p + f * u) > -9.0 else 99.0, _plank(p + f * u)))
		duck = lerpf(duck, clampf(p.y - lim + 0.32, 0.0, eye.y - W[id][8][1] - 0.45), 1.0 - exp(-6.0 * minf(M.get_process_delta_time(), 0.2))); S.fy = C.y; S.gt = p - Vector3(0, duck, 0); return
	var w = W[id]; var len = w[5] - w[4]; S.fy = C.y; var c = C.nd.global_position + Vector3(0, 1.05 + len * (0.12 if big else 0.06), 0); var d = Vector3(sin(S.gy) * cos(S.gp), sin(S.gp), cos(S.gy) * cos(S.gp)); var far = len * 0.72 + 3.2; var r = len * 0.5 + 0.4
	while r < far:
		var p = c + d * (r + 0.4)
		if p.y < S.hill(p) + 0.5 or _hits(p, p.y - 0.4, 0.8): break
		r += 0.4
	C.look_ = lerpf(C.look_, minf(r, far), 0.12) if C.look_ > 0.0 else minf(r, far); var g = c + d * C.look_; g.y = maxf(g.y, S.hill(g) + 0.6)
	for a in S.TOWN.get("sail", {}).get("arch", []):
		if not S.built.has(a.id): continue
		var q = g - Vector3(a.x, 0, a.z); var u = q.x * sin(a.a) + q.z * cos(a.a); var v = absf(q.x * cos(a.a) - q.z * sin(a.a)); var h = maxf(0.0, v - 7.0)
		if absf(u) > a.l * 0.5 + 3.0 or h > 9.0 or absf((c.x - a.x) * cos(a.a) - (c.z - a.z) * sin(a.a)) > 16.0: continue
		var lim = a.l * 0.5 * 0.42 + h * 0.8; if absf(u) > lim: var s = signf(u) * lim - u; g.x += sin(a.a) * s; g.z += cos(a.a) * s; u += s
		u = u / (a.l * 0.5) / 0.74; g.y = minf(g.y, a.f + (a.c - a.f) * pow(maxf(0.05, 1.0 - u * u), 0.375) - 0.34 + h * 0.55)
	S.gt = g
func land(force = false):   # the nearest spot to step ashore: a dock, a jetty, the bank or the edge of a quay
	var w = W[id]; var o = C.nd.global_position; var a = C.a + off; var y = level(o); var b = 1e9; var r = null
	for e in 7:
		for i in range(-1, 13):
			for s in [-1.0, 1.0]:
				var z = lerpf(w[4], w[5], clampf(i / 11.0, 0.0, 1.0)) + (-0.5 - e * 0.35 if i < 0 else 0.5 + e * 0.35 if i > 11 else 0.0); var p = o + Vector3(s * (w[3] + 0.35 + e * 0.35) * (1.0 if i >= 0 and i < 12 else 0.2), 0, z).rotated(Vector3.UP, a)
				var f = S._floor(p, y + 0.95)
				if f > 90.0 or f < y + 0.02 or f > y + 1.32 or S._blocked(p, f): continue
				var g = e * 0.35 + absf(f - y - 0.3) * 0.5; if g >= b: continue
				var d = o - p; d.y = 0; d = d.normalized() * 0.15; var ok = true   # no climbing over a railing
				for k in range(1, 17): if absf(S._floor(p + d * k, f) - f) < 0.05 and S._blocked(p + d * k, f): ok = false
				if ok: b = g; r = Vector3(p.x, f, p.z)
	return r
func back():   # nowhere to step ashore, but whoever steers is wanted elsewhere: everything is as it was before
	C.nd.global_transform = from; C.a = atan2(from.basis.z.x, from.basis.z.z); C.y = from.origin.y; C.tip = 0.0; C.roll = 0.0; C._pose(0.0); S.gt = gt0; S.fy = fy0
func lamp() -> Array: var w = W[id]; var y = w[6] + 0.10 - (DECK[id] if big else 0.0); return [[0.0, y, w[5] - 0.12], [0.0, y, w[4] + 0.06]]   # a light at the bow and one at the stern

# ---------- what can be seen of it: the oars, the wake
const TOOL = {   # the oar, paddle or pole that lies in the boat and is taken up: which parts, within which box, from the grip to the blade, which way the blade is flat
	"wb_row": [["pine"], null],
	"canoe": [["oak"], AABB(Vector3(-0.09, 0.3245, -0.63), Vector3(0.35, 0.04, 1.62)), Vector3(0.04, 0.34, -0.58), Vector3(0.12, 0.34, 0.95), Vector3.UP],
	"kayak": [["alu", "plas"], null, Vector3(0, 0.49, 0.45), Vector3(1.33, 0.49, 0.45), Vector3.BACK],
	"supbd": [["alu", "plas"], null, Vector3(0.18, 0.195, -0.92), Vector3(0.18, 0.20, 1.16), Vector3.UP],
	"wb_gon": [["pine"], null, Vector3(-0.40, 0.99, -4.45), Vector3(-0.575, 0.55, 0.90), Vector3.UP],
}
var rest = Basis(); var pose = null
static func _frame(d: Vector3, n: Vector3) -> Basis: d = d.normalized(); n = (n - d * n.dot(d)).normalized(); return Basis(d, n.cross(d), n)
func _row():   # take the oars out of the boat
	oars = []; body = null; pose = null; if not TOOL.has(id): return
	var mi = C.nd.get_child(0); if not mi is MeshInstance3D: mi = mi.get_child(0)
	var q = TOOL[id]; var ks = []; for g in q[0]: var k = M.assets[id].mats.find(g); if k >= 0 and k < mi.mesh.get_surface_count(): ks.append(k)
	if ks.is_empty(): return
	var m2 = ArrayMesh.new(); var ms = []; var tm = ArrayMesh.new(); var tk = []
	for i in mi.mesh.get_surface_count():
		ms.append(mi.get_surface_override_material(i)); var B = mi.mesh.surface_get_arrays(i)
		if i in ks:
			var P = B[Mesh.ARRAY_VERTEX]; var I = B[Mesh.ARRAY_INDEX]; var J = PackedInt32Array(); var K = PackedInt32Array()
			for t_ in range(0, I.size(), 3):
				var o = q[1] == null or q[1].has_point(P[I[t_]]) and q[1].has_point(P[I[t_ + 1]]) and q[1].has_point(P[I[t_ + 2]])
				for e in 3: if o: J.append(I[t_ + e])
				else: K.append(I[t_ + e])
			if K.is_empty(): K = PackedInt32Array([0, 0, 0])
			if J.size() and id != "wb_row": var T = B.duplicate(); T[Mesh.ARRAY_INDEX] = J; tm.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, T); tk.append(i)
			B[Mesh.ARRAY_INDEX] = K
		m2.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, B)
	body = [mi, mi.mesh]
	if id == "wb_row":
		var k = ks[0]; var A = mi.mesh.surface_get_arrays(k); var P = A[Mesh.ARRAY_VERTEX]; var I = A[Mesh.ARRAY_INDEX]
		for s in [1.0, -1.0]:
			var B = A.duplicate(); var Q = P.duplicate(); var J = PackedInt32Array(); var N = A[Mesh.ARRAY_NORMAL].duplicate()
			for i in Q.size(): Q[i] = Vector3((P[i].z + 0.12) * s, P[i].y - 0.40, -(P[i].x - 0.26 * s) * s); N[i] = Vector3(N[i].z * s, N[i].y, -N[i].x * s)   # it lies along x now, the blade outward, and turns about the rowlock
			for i in range(0, I.size(), 3): if P[I[i]].x * s > 0.0: J.append(I[i]); J.append(I[i + 1]); J.append(I[i + 2])
			B[Mesh.ARRAY_VERTEX] = Q; B[Mesh.ARRAY_NORMAL] = N; B[Mesh.ARRAY_INDEX] = J; var am = ArrayMesh.new(); am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, B); var o = MeshInstance3D.new(); o.mesh = am; o.set_surface_override_material(0, ms[k]); o.position = Vector3(0.655 * s, 0.575, -0.57); mi.add_child(o); oars.append([o, s])
	else:
		var o = MeshInstance3D.new(); o.mesh = tm; for i in tk.size(): o.set_surface_override_material(i, ms[tk[i]])
		mi.add_child(o); oars.append([o, 1.0]); rest = _frame(q[3] - q[2], q[4])
	mi.mesh = m2
	for i in ms.size(): mi.set_surface_override_material(i, ms[i])
func _whole():
	if body == null or not is_instance_valid(body[0]): return
	var ms = []; for i in body[0].mesh.get_surface_count(): ms.append(body[0].get_surface_override_material(i))
	for o in oars: o[0].queue_free()
	body[0].mesh = body[1]
	for i in ms.size(): body[0].set_surface_override_material(i, ms[i])
	oars = []; body = null
func _stroke(dt: float, thr: float, turn: float):   # the blades go forward through the air and back through the water; when it only turns, one pulls and the other pushes
	var k = W[id][2]; if not k in ["o", "p", "f"]: return
	var pull = clampf(absf(thr) + absf(turn) * 0.8, 0.0, 1.0); var q = ph; ph += dt * lerpf(0.0, 3.4, sqrt(pull)) if pull > 0.03 else 0.0
	if floori(q / TAU) != floori(ph / TAU): M.emit("stroke", {"v": pull})
	if k == "p": _paddle(dt, pull, -1.0 if thr < -0.12 else 1.0); return
	for o in oars:
		var w = signf(thr) if absf(thr) > 0.12 else signf(turn) * o[1]; var c = cos(ph * (w if w != 0.0 else 1.0)); var s = sin(ph * (w if w != 0.0 else 1.0)); var dip = lerpf(0.07, 0.31, smoothstep(-0.25, 0.35, s)) if pull > 0.03 else 0.10
		o[0].rotation = Vector3(0, o[1] * (0.10 - 0.52 * c) if pull > 0.03 else o[0].rotation.y, 0); o[0].rotation.z = lerpf(o[0].rotation.z, -o[1] * dip, 1.0 - exp(-dt * 14.0))
func _paddle(dt: float, pull: float, w: float):   # one paddle or pole in your hands. h: where it is held, d: from there towards the blade, n: across the flat of the blade
	if oars.is_empty(): return
	var c = cos(ph * w); var s = sin(ph * w); var up = 1.0 - smoothstep(-0.35, 0.25, s); var y = W[id][1]; var go = pull > 0.03; var h; var d; var n = Vector3.BACK
	match id:
		"kayak": h = Vector3(0, eye.y - 0.38, eye.z + 0.52); d = Vector3(1, 0.42 * s, -0.55 * c) if go else Vector3(1, 0.05, 0.0)
		"canoe": h = Vector3(-0.10, eye.y - 0.14, eye.z + 0.62 + 0.12 * c); d = Vector3(-0.60, y - 0.30 + 0.42 * up, eye.z + 0.62 + 0.55 * c) - h
		"supbd": h = Vector3(-0.10, eye.y - 0.20, eye.z + 0.62 + 0.12 * c); d = Vector3(-0.58, y - 0.30 + 0.42 * up, eye.z + 0.62 + 0.60 * c) - h
		_: d = Vector3(-0.60, lerpf(-0.33, -0.17, up), -0.62 + 0.34 * c); h = Vector3(-0.50, 1.12, -2.62) - d.normalized() * 1.45; n = Vector3.BACK   # it lies in the crooked rowlock, the blade behind you to the side
	if not go and id in ["canoe", "supbd"]: h = Vector3(0.62, eye.y - 0.62, eye.z + 0.70); d = Vector3(-1, -0.10, 0.12); n = Vector3.UP
	var b = _frame(d, n); var f = 1.0 - exp(-dt * (12.0 if go else 5.0)); if pose == null: pose = [h, b.get_rotation_quaternion()]; f = 1.0
	pose[0] = pose[0].lerp(h, f); pose[1] = pose[1].slerp(b.get_rotation_quaternion(), f); var r = Basis(pose[1]) * rest.transposed(); oars[0][0].transform = Transform3D(r, pose[0] - r * TOOL[id][2])
func _foam(dt: float, at: Vector3, y: float):   # two lines of foam that spread and fade behind it
	var w = W[id]; var sp = vel.length(); var f = ahead(); var st = at + f * w[4] * 0.92; st.y = y + 0.012
	if trail.is_empty() or Vector2(st.x - trail[0][0].x, st.z - trail[0][0].z).length() > (1.3 if big else 0.45): trail.push_front([st, Vector3(f.z, 0, -f.x), t, clampf(sp / 5.0, 0.0, 1.0)])
	while trail.size() > 46 or trail.size() and t - trail[trail.size() - 1][2] > 5.5: trail.pop_back()
	var im = wake.mesh; im.clear_surfaces(); if trail.size() < 2: return
	im.surface_begin(Mesh.PRIMITIVE_TRIANGLE_STRIP, wmt); var L = [[st, Vector3(f.z, 0, -f.x), t, clampf(sp / 5.0, 0.0, 1.0)]] + trail
	for q in L:
		var g = t - q[2]; var h = w[3] * 0.85 + g * (0.16 + 0.34 * q[3]); var al = q[3] * clampf(1.0 - g / 5.5, 0.0, 1.0)
		for s in [-1.0, 1.0]: im.surface_set_color(Color(1, 1, 1, al)); im.surface_set_uv(Vector2(s, g)); im.surface_add_vertex(q[0] + q[1] * h * s)
	im.surface_end(); wmt.set_shader_parameter("nt", S.nt)
func trial(L) -> Array:   # for the tests: go from place to place, and tell how it went
	var o = []
	for q in L:
		to(Vector3(q[0], 0, q[1])); stuck = 0.0; var n = 0; var w0 = 0; var u0 = Time.get_ticks_usec(); var top = 0.0; var low = 99.0; var reason = ""; said = 0.0
		while S.goal != null and n < 1500:
			drive(0.05); n += 1; top = maxf(top, C.v); var c = S.gt; low = minf(low, c.y - S.hill(c))
			if stuck > 0.0: w0 += 1; reason = why
		var p = C.nd.global_position; o.append([snappedf(p.x, 0.1), snappedf(p.z, 0.1), snappedf(n * 0.05, 0.1), w0, snappedf(top, 0.1), bad(Vector3(p.x, 0, p.z), C.a + off), reason, snappedf(p.y, 0.01), snappedf(low, 0.01), (Time.get_ticks_usec() - u0) / maxi(n, 1)])
	return o
