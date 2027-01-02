extends Node3D
## Everything the player stands outside: yards, driveways, walls and roofs. Rows are kept in each house's own frame, like the rows indoors.
var S; var M; var root = {}; var hs = {}; var it = {}; var uid = 1; var h = ""; var sel = 0; var want = {}; var tri = {}; var gtri = []; var boxes = []; var ramps = []; var sinks = []; var smask = {}
var touches = {}; var mode = ""; var start = Vector2(); var moved = false; var hu = 0; var grab = Vector2(); var drag = 0; var pinch = 0.0; var mid = Vector2(); var rot = {}; var lastf = 0.0; var kidsT = {}; var gates = []; var lkey = Vector3(1e6, 0, 0); var atlas = {}; var ring; var fresh = false; var cc = {}
var LOT = {"beach": [-13.5, 14.0, -23.0, 20.0], "vic": [-13.5, 12.5, -20.5, 20.0], "craft": [-12.5, 13.0, -19.0, 20.0], "villa": [-13.0, 12.5, -16.0, 20.0]}
const HOLDG = ["Seating", "Tables", "Storage", "Beds", "Kitchen", "Bathroom", "Organizers", "Rugs"]
const HOLDI = ["pavst", "pavsl", "pavbr", "pavwd", "steps", "stepl", "mulch", "gazeb", "fston", "fbrik", "fstuc", "plybx", "pingp", "wagon", "barro", "puttg", "gchss", "urnpl", "sandb", "carpt", "playh", "firwd", "track7", "greeh"]
const WALLY = ["shedw", "shedb", "sheds", "greeh", "playh", "fpriv", "fhori", "fvinl", "fbrik", "fston", "fstuc", "chimb", "chims", "dormr", "dorms", "coop", "dogho"]
func setup(s):
	S = s; M = s.M
	for q in S.H:
		var n = Node3D.new(); n.transform = Transform3D(Basis(Vector3.UP, q.a), Vector3(q.x, q.y, q.z)); add_child(n); root[q.id] = n; hs[q.id] = q
		if q.has("lot"): LOT[q.id] = q.lot.yard; FY[q.id] = q.lot.fence
	ring = load("res://aura.gd").new(); add_child(ring)
func fl() -> float: return -hs[h].up   # the lawn, seen from the house
func land(p: Vector3) -> float: return S.top(root[h].global_transform * p) - hs[h].y   # and the ground at one spot, which may slope

# ---------- pieces
func _new(id, tint, hh, f = {}, on = null):
	var u = uid; uid += 1; var df = M.defs[id]
	if tint == null and df.has("t"): tint = df.t[0]
	var n = Node3D.new(); root[hh].add_child(n); var e = {"u": u, "id": id, "k": df.k, "t": tint, "n": n, "yaw": 0.0, "tip": Basis.IDENTITY, "sl": Basis.IDENTITY, "p": 0, "wl": -1, "on": M.LAMPS.has(id) if on == null else on, "f": f, "h": hh, "ms": []}; it[u] = e
	_need(id, u)
	if M.defs.has(id + "_o") and df.g == "Fences": _need(id + "_o", u)
	return e
func _need(id, u):
	if M.assets.has(id): _dress(it[u]); return
	if not want.has(id):
		want[id] = []
		if M.js_g: M.js_g.need(id)
	want[id].append(u)
func got(id):   # a model has arrived
	for u in want.get(id, []): if it.has(u): _dress(it[u])
	want.erase(id)
	if want.is_empty(): _world(); fresh = false
func _dress(e):
	if not M.assets.has(e.id): return
	for c in e.n.get_children(): c.free()
	var r = S._piece(e.n, e.id, e.t, e.f, e.on); e.ms = r; e.erase("eb"); e.gm = null
	if M.defs[e.id].g == "Fences" and M.assets.has(e.id + "_o"):   # a gate has its open self ready
		var o = Node3D.new(); e.n.add_child(o); e.ms = r + S._piece(o, e.id + "_o", e.t, e.f, false); o.visible = false; e.gm = [e.n.get_child(0), o]
	_shade(e); _place(e); if fresh and M.defs[e.id].get("yd", "") != "s" and M.defs[e.id].g != "Rugs": var g = S.loc(e.n.global_transform); _sol(e, g, _y0(e, g))   # a little at a time as they arrive, rather than all at the end
	if e.u == sel: _hi(e, 1.0); _ring()
	M.wake = 30
func clear_view(p):   # a tree right in front of the eye steps aside
	var i = root[h].global_transform.affine_inverse() * p
	for u in it:
		var e = it[u]
		if e.h != h or not M.assets.has(e.id): continue
		var a = M.assets[e.id]; e.n.visible = u == sel or a.sp.y < 1.0 or not AABB(a.lo, a.sp).grow(0.7).has_point(e.n.transform.affine_inverse() * i)
func _shade(e):   # the shadow it throws on the ground
	var a = M.assets[e.id]; e.sm = []; e.shn = null
	if a.sp.y + a.lo.y < 0.12: return
	var mi = MeshInstance3D.new(); mi.mesh = a.mesh; mi.extra_cull_margin = a.sp.y * 2.0; mi.visibility_range_end = clampf(a.sp.length() * 30.0, 14.0, 140.0); var pl = null
	for i in a.mats.size():
		var nm = a.mats[i]; var lf = nm.ends_with("!"); var m = pl
		if m == null or lf:
			m = ShaderMaterial.new(); m.shader = S.sh("cast"); m.render_priority = -5; m.set_shader_parameter("sun", S.sun); m.set_shader_parameter("nt", S.nt); e.sm.append(m)
			if lf: m.set_shader_parameter("leaf", true); m.set_shader_parameter("td", M.tex[nm.trim_prefix("@").trim_suffix("!")].d)
			else: pl = m
		if M.mats.has(nm) and (M.mats[nm].has("glass") or M.mats[nm].has("ink")): m = ShaderMaterial.new(); m.shader = S.sh("nil")
		mi.set_surface_override_material(i, m)
	e.n.add_child(mi); e.shn = mi
func _basis(e) -> Basis: return e.sl * Basis(Vector3.UP, e.yaw) * e.tip
func _place(e): e.n.basis = _basis(e)
func _sees():   # only what stands on the ground throws its shadow there
	for u in it: var e = it[u]; if e.get("shn"): e.shn.visible = e.n.global_position.y - hs[e.h].get("g", 0.0) < 0.3 and e.wl < 0
func ext(e) -> AABB: return M.ext(e)
func _erase(u):
	var e = it[u]; e.n.free(); it.erase(u)
	for k in it.keys(): if it.has(k) and it[k].p == u: _fall(k)
func kids(u) -> Array:
	var o = []
	for k in it: if it[k].p == u: o.append(k); o.append_array(kids(k))
	return o
func _fall(u):   # down to whatever is underneath, with all that stands on it
	var e = it[u]
	if e.wl >= 0: e.p = 0; return
	var ks = _grip(u); var x = ext(e); var d = _down(e.n.position + Vector3(0, x.position.y + 0.3, 0), [u] + ks.keys()); e.n.position.y = d.y - x.position.y; e.p = d.u; _carry(u, ks)
func _grip(u) -> Dictionary:
	var g = {}; var inv = it[u].n.transform.affine_inverse()
	for k in kids(u): g[k] = [inv * it[k].n.transform, it[k].yaw - it[u].yaw]
	return g
func _carry(u, g):
	for k in g:
		if not it.has(k): continue
		var e = it[k]; e.n.transform = it[u].n.transform * g[k][0]; e.yaw = it[u].yaw + g[k][1]; e.tip = Basis(Vector3.UP, e.yaw).inverse() * e.n.basis; e.sl = Basis.IDENTITY

# ---------- saving
func rows(hh) -> Array:
	var o = []
	for u in it:
		var e = it[u]
		if e.h != hh: continue
		var q = e.n.basis.get_rotation_quaternion(); var p = e.n.position
		o.append([u, e.id, e.t, [snappedf(p.x, 0.001), snappedf(p.y, 0.001), snappedf(p.z, 0.001)], snappedf(e.yaw, 0.0001), [snappedf(q.x, 0.0001), snappedf(q.y, 0.0001), snappedf(q.z, 0.0001), snappedf(q.w, 0.0001)], e.p, e.wl, 1 if e.on else 0, e.f if e.f.size() else null, 1 if e.get("lo", false) else 0, 1 if e.get("pk", false) else 0])
	return o
func _fit(hh, L) -> Dictionary:   # things that would stand outside a smaller lot than the one they were set up on: how far each has to come in
	var o = {}; if not hs[hh].has("lot") or not hs[hh].lot.has("bb"): return o
	var Y = LOT[hh]; var B = hs[hh].lot.bb; var low = 0.3 - hs[hh].up; var at = []; var out = []
	var inn = func(p, g): return p.x > B[0] - g and p.x < B[1] + g and p.z > B[2] - g and p.z < B[3] + g
	for r in L:
		if int(r[6]) or int(r[7]) >= 0 or r[3][1] > low or not M.defs.has(r[1]): continue
		var p = M._v(r[3])
		if _afloat(hh, p, r[1]) > -90.0: continue
		var d = _ashore(hh, p, r[1]) - p
		if d != Vector3(): o[int(r[0])] = d; at.append(p + d); continue
		if p.x < Y[0] or p.x > Y[1] or p.z < Y[2] or p.z > Y[3]: out.append(r)
		else: at.append(p)
	for r in out:
		var a = M._v(r[3]); var p = Vector3(clampf(a.x, Y[0] + 0.7, Y[1] - 0.7), a.y, clampf(a.z, Y[2] + 0.7, Y[3] - 0.7))
		if inn.call(p, 0.3): p.z = maxf(B[2] - 0.7, Y[2] + 0.6)   # no room beside the house: behind it
		var s = -0.95 if p.x > (Y[0] + Y[1]) * 0.5 else 0.95; var n = 0
		while n < 40 and (at.any(func(q): return Vector2(q.x - p.x, q.z - p.z).length() < 0.9) or inn.call(p, 0.2)):
			p.x += s; n += 1
			if p.x < Y[0] + 0.6 or p.x > Y[1] - 0.6: p.x = clampf(p.x, Y[0] + 0.7, Y[1] - 0.7); s = -s; p.z = maxf(p.z - 1.0, Y[2] + 0.6)
		at.append(p); o[int(r[0])] = p - a
	for k in 6:   # what stands on them comes along
		for r in L: if o.has(int(r[6])) and not o.has(int(r[0])): o[int(r[0])] = o[int(r[6])]
	return o
func load_rows(hh, L):
	for u in it.keys(): if it[u].h == hh: it[u].n.free(); it.erase(u)
	if sel and not it.has(sel): _select(0)
	var m = {}; var mine = []; fresh = true; var shf = _fit(hh, L)
	for r in L:
		if not M.defs.has(r[1]) or M.defs[r[1]].k == "d": continue
		var e = _new(r[1], r[2], hh, r[9] if r.size() > 9 and r[9] != null else {}, r.size() > 8 and int(r[8]) == 1); m[int(r[0])] = e.u; mine.append([e, int(r[6])]); var q = Basis(Quaternion(r[5][0], r[5][1], r[5][2], r[5][3]).normalized())
		e.yaw = float(r[4]); e.wl = int(r[7]); e.n.position = M._v(r[3]) + shf.get(int(r[0]), Vector3())
		if e.wl == 9: e.sl = q * Basis(Vector3.UP, -e.yaw)
		else: e.tip = Basis(Vector3.UP, -e.yaw) * q
		if r.size() > 10 and r[10]: e.lo = true
		if r.size() > 11 and r[11]: e.pk = true
		if e.wl < 0 and int(r[6]) == 0: var fy = _afloat(hh, e.n.position, e.id); if fy > -90.0: e.n.position.y = fy
		if M.assets.has(e.id): _dress(e)
		else: _place(e)
	for x in mine: x[0].p = m.get(x[1], 0)
	_world()
func _changed(): _world(); M.emit("ystate", {"h": h, "i": rows(h)})

# ---------- what the rest of the street needs to know: where the way is blocked, holes for water, lamps
func _cells(id) -> Dictionary:   # which bits of a pond or pool lie below the ground
	if smask.has(id): return smask[id]
	var a = M.assets[id]; var c = {}; const C = 0.08
	var x0 = floori(a.lo.x / C); var x1 = ceili((a.lo.x + a.sp.x) / C); var z0 = floori(a.lo.z / C); var z1 = ceili((a.lo.z + a.sp.z) / C); var st = 4 if (x1 - x0) * (z1 - z0) > 9000 else 1; var T = M.tri(a); var pr = {}
	var low = func(i, j):   # looked at once each
		var k = Vector2i(i, j)
		if not pr.has(k): var r = T.intersect_ray(Vector3((i + 0.5) * C, 9.0, (j + 0.5) * C), Vector3.DOWN); pr[k] = not r.is_empty() and r.position.y < -0.03
		return pr[k]
	for i in range(x0, x1, st):   # a big pool: block by block, and closely only along its edge
		for j in range(z0, z1, st):
			var all = low.call(i, j); var even = st > 1 and all == low.call(i + st, j) and all == low.call(i, j + st) and all == low.call(i + st, j + st)
			if even and not all: continue
			for u in st: for v in st: if even or low.call(i + u, j + v): c[Vector2i(i + u, j + v)] = true
	smask[id] = c; return c
var sk = ""; var rad = {}
func _sol(e, g, y0):   # where it is in the way, remembered by kind, height and tilt
	var o = g.origin; var gate = M.defs[e.id].g == "Fences" and M.defs.has(e.id + "_o") and M.assets.has(e.id + "_o")
	var tp = Basis(Vector3.UP, e.yaw).inverse() * e.n.basis; var ck = str([e.id, snappedf(o.y - y0, 0.04), tp.is_equal_approx(Basis.IDENTITY), Vector3i(tp.y * 30.0), Vector3i(tp.x * 30.0)])
	sk = ck
	if not cc.has(ck): cc[ck] = M._solid({"k": "f", "id": e.id + "_o" if gate else e.id, "n": _At.new(Vector3(0, o.y, 0), e.n.basis), "tip": tp}, y0)
	return cc[ck]
func _y0(e, g) -> float: return hs[e.h].y if e.n.position.y > -0.3 and _deck(e.h, e.n.position) else S.top(g.origin)
func _world():
	boxes = []; sinks = []; gates = []; ramps = []
	for u in it:
		var e = it[u]
		if not M.assets.has(e.id) or e.has("drv"): continue   # (it is being driven)
		var g = S.loc(e.n.global_transform); var r = hs[e.h]; var y0 = _y0(e, g); var c; var o = g.origin
		if M.defs[e.id].get("yd", "") == "s": sinks.append(u); c = _cells(e.id); sk = e.id
		elif M.defs[e.id].g == "Rugs": c = null
		else:
			if M.defs[e.id].g == "Fences" and M.defs.has(e.id + "_o") and M.assets.has(e.id + "_o"): gates.append(u)
			c = _sol(e, g, y0)
		if e.id == "ac_rmp" and e.n.basis.y.y > 0.99:   # a ramp is there to go up: only its rails are in the way
			c = c.duplicate()
			for k in c.keys(): if absf((k.x + 0.5) * M.CELL) < 0.5: c.erase(k)
			var a = M.assets[e.id]; var zz = a.lo.z; var q = r.a + e.yaw
			ramps.append([o.x, o.z, q, -0.5, 0.5, zz, zz + 1.5, o.y + 0.327, o.y + 0.327]); ramps.append([o.x, o.z, q, -0.5, 0.5, zz + 1.5, zz + 5.12, o.y + 0.327, o.y + 0.02])
		if c == null or c.is_empty(): continue
		if not rad.has(sk):
			var r2 = 0
			for k in c: r2 = maxi(r2, k.length_squared())
			rad[sk] = sqrt(r2)
		boxes.append([Transform3D(Basis(Vector3.UP, r.a + e.yaw), o).affine_inverse(), c, rad[sk] * M.CELL + 0.3, y0])
	_holes(); lamps(true); _sees(); S.hulls(); M.wake = 30
class _At:
	var position; var basis; var global_basis
	func _init(p, b): position = p; basis = b; global_basis = b
func _deck(hh, p) -> bool:
	for o in hs[hh].get("out", []): if p.x > o[0] - 0.12 and p.x < o[1] + 0.12 and p.z > o[2] - 0.12 and p.z < o[3] + 0.12: return true
	return false
const TL = 96
func _holes():   # cut the lawn open over every pond and pool
	var A = []; var B = []; var im = null; var ids = []
	for u in sinks: if not it[u].id in ids: ids.append(it[u].id)
	ids.sort()
	if ids.size() and atlas.get("ids") != ids:
		im = Image.create(TL * 3, TL * 3, false, Image.FORMAT_L8)
		for i in ids.size():
			var a = M.assets[ids[i]]; var c = _cells(ids[i])
			for x in TL:
				for y in TL:
					if x == 0 or y == 0 or x == TL - 1 or y == TL - 1: continue
					var k = Vector2i(floori((a.lo.x + a.sp.x * (x + 0.5) / TL) / 0.08), floori((a.lo.z + a.sp.z * (y + 0.5) / TL) / 0.08))
					if c.has(k) or c.has(k + Vector2i(1, 0)) or c.has(k - Vector2i(1, 0)) or c.has(k + Vector2i(0, 1)) or c.has(k - Vector2i(0, 1)): im.set_pixel(x + (i % 3) * TL, y + (i / 3) * TL, Color.WHITE)
		atlas = {"ids": ids, "t": ImageTexture.create_from_image(im)}
	for u in sinks.slice(0, 12):
		var e = it[u]; var a = M.assets[e.id]; var g = S.loc(e.n.global_transform); var w = hs[e.h].a + e.yaw; var i = ids.find(e.id); var c = g * Vector3(a.lo.x + a.sp.x / 2, 0, a.lo.z + a.sp.z / 2); A.append(Vector4(c.x, c.z, cos(w), sin(w))); B.append(Vector4(a.sp.x, a.sp.z, i % 3, i / 3))
	for m in S.gmats:
		m.set_shader_parameter("hn", A.size())
		if A.size(): m.set_shader_parameter("ha", A); m.set_shader_parameter("hb", B); m.set_shader_parameter("hm", atlas.t)
func lamps(force = false):   # the lit lamps nearest to where you are
	var c = S.tgt if S.own == "" else S.OX * M.gt; c.y = c.y if S.own != "" else 0.0   # in a house: where you stand, and on which floor
	if not force and lkey.y != INF and c.distance_to(lkey) < 3.0: return
	lkey = c; var L = []
	for u in it:
		var e = it[u]
		if e.on and M.LAMPS.has(e.id) and M.LAMPS[e.id][0] != null: var q = S.loc(e.n.global_transform) * M.LAMPS[e.id][0]; L.append(Vector4(q.x, q.y, q.z, 0.30 if M.defs[e.id].s[1] < 1.2 else 0.5))
	if S.own != "":   # the lanterns in the courts and on the terraces of the house you are in: its walls are drawn out here
		for it_ in M.items.values():
			if it_.on and M.LAMPS.has(it_.id) and it_.r < M.RM.size() and M.RM[it_.r].out != null and M.LAMPS[it_.id][0] != null: var p = S.OX * (it_.n.global_transform * M._bulb(it_)); L.append(Vector4(p.x, p.y, p.z, clampf(M.LAMPS[it_.id][2] * 1.1, 0.5, 1.5)))
	L.append_array(S.porch)
	var f = func(q): return Vector2(q.x - c.x, q.z - c.z).length_squared() + (pow((q.y - c.y) * 2.0, 2) if S.own != "" else 0.0)
	var A = L.map(func(q): return [f.call(q), q]) + S.lps.map(func(q): return [f.call(q) * 0.5, q]); A.sort_custom(func(a, b): return a[0] < b[0]); A = A.slice(0, 24).map(func(q): return Vector4(q[1].x, q[1].y, q[1].z, q[1].w * S.lampk)); S.lamp_all = A
	for m in all_mats() + S.tmat + S.grp.map(func(e): return e[1]) + ([S.blades.material_override] if S.blades else []): m.set_shader_parameter("lp", A); m.set_shader_parameter("ln", A.size())
func all_mats() -> Array:
	var o = []
	for u in it: o.append_array(it[u].ms)
	for q in M.wat.live: if q.own: o.append_array(q.ms)
	return o
func night(v):
	for m in all_mats(): m.set_shader_parameter("nt", v)
	for u in it: for m in it[u].get("sm", []): m.set_shader_parameter("nt", v)
func walk_gates(p):   # gates open as you come up to them
	for u in gates:
		var e = it.get(u)
		if e == null or e.gm == null: continue
		var g = e.n.global_transform; var l = g.affine_inverse() * p; var o = Vector2(l.x, l.z).length() < 2.1
		if o != e.gm[1].visible: e.gm[1].visible = o; e.gm[0].visible = not o; M.emit("opened", {"o": o})

# ---------- pointing
func edit(id):
	for u in it: it[u].n.visible = true
	_select(0); h = id; mode = ""; touches = {}
	if id == "": return
	if not tri.has(id): tri[id] = S.meshes.filter(func(q): return q[0] == id).map(func(q): return q[2].generate_triangle_mesh())
	if gtri.is_empty(): gtri = S.meshes.filter(func(q): return q[0] == "" and q[1] in ["lawn", "sand", "walk", "drive", "bed", "road", "desert", "meadow", "alpine", "gravel", "grav", "courtb", "courtg", "courtw"]).map(func(q): return q[2].generate_triangle_mesh())
func renew(k):   # the full house has taken the place of the light one
	tri.erase(k); _holes()
	if h == k: tri[k] = S.meshes.filter(func(q): return q[0] == k).map(func(q): return q[2].generate_triangle_mesh())
func _hit(o, d, skip = [], what = "ghi", f = null):   # nearest thing along a ray, in the house's own frame
	var best = 400.0; var res = null; var R = root[h].global_transform; var inv = R.affine_inverse()
	for part in [["g", gtri], ["h", tri[h]]]:
		if not part[0] in what: continue
		for t in part[1]:
			var r = t.intersect_ray(o, d)
			if r.is_empty(): continue
			var l = (r.position - o).dot(d)
			if l > 0.0 and l < best: best = l; var n = r.normal; res = {"p": inv * r.position, "n": inv.basis * (n if n.dot(d) < 0.0 else -n), "u": 0, "w": part[0], "t": l}
	if "i" in what:
		for u in it:
			var e = it[u]
			if e.h != h or u in skip or not M.assets.has(e.id) or (f != null and not f.call(e)): continue
			var a = M.assets[e.id]; var v = e.n.global_transform.affine_inverse(); var lo = v * o; var ld = v.basis * d; var bx = AABB(a.lo, a.sp).grow(0.02)
			if not bx.has_point(lo) and bx.intersects_ray(lo, ld) == null: continue
			var r = M.tri(a).intersect_ray(lo, ld)
			if r.is_empty(): continue
			var p = e.n.global_transform * r.position; var l = (p - o).dot(d)
			if l > 0.0 and l < best: best = l; var n = (e.n.global_basis * r.normal).normalized(); res = {"p": inv * p, "n": inv.basis * (n if n.dot(d) < 0.0 else -n), "u": u, "w": "i", "t": l}
	return res
func _holds(e) -> bool: return M.defs[e.id].g in HOLDG or e.id in HOLDI
func _down(p: Vector3, skip) -> Dictionary:   # what lies under a spot
	var R = root[h].global_transform; var r = _hit(R * p, Vector3.DOWN, skip, "ghi", _holds)
	return {"y": fl(), "u": 0} if r == null else {"y": r.p.y, "u": r.u}
func _keep(p: Vector3, id = "") -> Vector3:   # on the lot, and dry
	var L = LOT[h]; var w = Vector3(clampf(p.x, L[0], L[1]), p.y, clampf(p.z, L[2] - 5.0, L[3] + 5.0))
	if S.HELM.W.has(id) and w.z != clampf(w.z, L[2], L[3]) and S.hlm().afloat(id, S.loc(root[h].global_transform) * w) > -90.0: return w   # a boat may lie on the river behind the lot
	return _ashore(h, Vector3(w.x, p.y, clampf(p.z, L[2], L[3])), id)
func _afloat(hh, p: Vector3, id) -> float:   # how high a boat lies there, seen from the house, or -99 on land
	if not S.HELM.W.has(id): return -99.0
	var w = S.loc(root[hh].global_transform) * p; var y = S.hlm().afloat(id, w); return y - hs[hh].y if y > -90.0 and p.y < y - hs[hh].y + 1.6 else -99.0
func _wet(hh, p: Vector3) -> bool: var w = S.loc(root[hh].global_transform) * p; return S.in_cove(w) and S._floor(w, w.y) < w.y - 0.2 and w.y < S.RIV + 1.4 or w.x < -49.0 and S._floor(w, maxf(w.y, 0.1)) < -0.4   # a pond or canal of its own, or the open sea
func _ashore(hh, p: Vector3, id = "") -> Vector3:   # what would stand in the water of the garden comes to its bank
	if _afloat(hh, p, id) > -90.0 or not _wet(hh, p): return p
	var L = LOT[hh]; var B = hs[hh].get("lot", {}).get("bb", [0, 0, 0, 0]); var up = Vector3(0, -hs[hh].up - p.y, 0)
	for r in range(1, 40):
		for i in 24:
			var d = Vector3(cos(i * TAU / 24), 0, sin(i * TAU / 24)); var q = p + d * r * 0.4
			if q.x < L[0] or q.x > L[1] or q.z < L[2] or q.z > L[3] or q.x > B[0] - 0.3 and q.x < B[1] + 0.3 and q.z > B[2] - 0.3 and q.z < B[3] + 0.3: continue
			if not _wet(hh, q + up) and not _wet(hh, q + d * 0.7 + up): return q + d * 0.5 if q.x + d.x * 0.5 > L[0] and q.x + d.x * 0.5 < L[1] else q
	return p
func _solid(e, q) -> bool:   # a wall, and not a railing, a post or a branch: there is something to hang on behind most of the piece
	var R = root[h].global_transform; var n = Vector3(q.n.x, 0, q.n.z).normalized(); var s = Vector3(n.z, 0, -n.x); var z = M.defs[e.id].s; var a = clampf(z[0] * 0.5, 0.12, 0.5); var b = clampf(z[1] * 0.5, 0.12, 0.5); var k = 0
	for i in [[-1, -1], [1, -1], [-1, 1], [1, 1], [0, -1], [0, 1], [-1, 0], [1, 0]]:
		var w = _hit(R * (q.p + n * 0.2 + s * a * i[0] + Vector3(0, b * i[1], 0)), R.basis * -n, [], q.w)
		if w != null and w.t < 0.34: k += 1
	return k >= 6
func _behind(e, q, o, d, sk):   # what hangs on a wall passes over railings and posts to the wall behind them
	if e.k != "w" or q == null or q.w == "i": return q
	var r = q; var f = 0.0
	for i in 16:
		if absf(r.n.y) >= 0.35 or r.w == "i" or _solid(e, r): break
		f += r.t + 0.03; r = _hit(o + d * f, d, sk, "ghi", func(x): return _holds(x) or x.id in WALLY)
		if r == null: break
	if r != null: r.t += f
	return r if r != null and (absf(r.n.y) < 0.35 or e.wl >= 0) else q if e.wl < 0 else null
func _aim(e, sp: Vector2) -> bool:   # put a piece where the finger points
	var r = M.ray(sp); var o = r[0]; var d = r[1]; var sk = [e.u] + kids(e.u); var df = M.defs[e.id]; var yd = df.get("yd", ""); var q = _hit(o, d, sk, "g" if yd == "s" else "ghi", func(x): return _holds(x) or (e.k == "w" and x.id in WALLY))
	if e.k == "w" and q != null:
		q = _behind(e, q, o, d, sk)
		if q == null: return false
	if q == null:
		if d.y > -0.02: return false
		q = {"p": root[h].global_transform.affine_inverse() * (o + d * (-o.y / d.y)), "n": Vector3.UP, "u": 0, "w": "g"}
	return _put(e, q, sk)
func _put(e, q, sk) -> bool:
	var df = M.defs[e.id]; var yd = df.get("yd", ""); var p = q.p; var n = q.n; e.erase("lo")
	if e.k == "w":
		if absf(n.y) < 0.35:
			var y = atan2(n.x, n.z); e.yaw = y; e.sl = Basis.IDENTITY; _place(e); e.wl = [0, 1, 2, 3][posmod(roundi(y / (PI / 2)), 4)]; var x = ext(e); var c = x.get_center(); var nf = Vector3(sin(y), 0, cos(y)); var back = INF
			for v in M.assets[e.id].hull if M.assets.has(e.id) else [Vector3(0, 0, -df.s[2] / 2)]: back = minf(back, (e.n.basis * v).dot(nf))
			e.n.position = p - c + nf * (c.dot(nf) - back + 0.004); e.p = q.u; return true
		if e.wl >= 0 and drag == e.u and not e.get("new", false): return false   # keep to the last wall
	e.wl = -1; e.sl = Basis.IDENTITY; e.p = q.u
	if e.k == "c":
		var u = _hit(root[h].global_transform * (p + Vector3(0, 0.5, 0)), Vector3.UP, sk, "h"); _place(e); var x = ext(e); var y = u.p.y - x.end.y if u != null and u.n.y < -0.8 and u.p.y - p.y < 4.5 and u.p.y - x.size.y > p.y else p.y - x.position.y; e.n.position = Vector3(p.x, y, p.z); e.p = 0; return true
	if yd == "r" and n.y > 0.2:
		var z = Vector3(n.x, 0, n.z)
		if z.length() < 0.03: z = Vector3(0, 0, 1)
		z = (z - n * z.dot(n)).normalized(); e.sl = Basis(n.cross(z), n, z); e.wl = 9; _place(e); var x = ext(e); e.n.position = p; e.p = q.u; return true
	if yd == "u" and n.y > 0.2 and n.y < 0.97:
		var y = atan2(n.x, n.z)
		if not is_equal_approx(e.get("face", 99.0), y): e.yaw += y - e.get("face", 0.0); e.face = y
	if n.y <= 0.35 and yd == "":   # a wall is in the way: stand in front of it
		_place(e); var x = ext(e); var nf = Vector3(n.x, 0, n.z).normalized(); var c = x.get_center(); var half = absf(nf.x) * x.size.x / 2 + absf(nf.z) * x.size.z / 2; p = p + nf * (half + 0.03) - Vector3(c.x, 0, c.z); var g = _down(p + Vector3(0, 0.25, 0), sk); p.y = g.y; e.p = g.u
	if q.w == "g" or p.y < fl() + 0.2:
		var k = _keep(p, e.id)
		if k.distance_to(p) > 0.01: p = k; p.y = maxf(p.y, land(p)); var g = _down(p + Vector3(0, 0.6, 0), sk); p.y = g.y; e.p = g.u
	_place(e)
	if df.g == "Fences": p = _snap(e, p, sk)
	var bot = 0.0 if yd != "" or not M.assets.has(e.id) else ext(e).position.y
	if df.g in ["Fences", "Garden", "Water"]: bot = 0.0 if e.tip.is_equal_approx(Basis.IDENTITY) else bot
	e.n.position = Vector3(p.x, p.y - bot, p.z); var fy = _afloat(h, p, e.id)
	if fy > -90.0: e.n.position.y = fy; e.p = 0
	return true
func _ends(e) -> Array:
	var v = e.n.basis.x * float(M.defs[e.id].fn) / 2.0; return [v, -v]
func _snap(e, p, sk) -> Vector3:   # fence panels meet end to end
	var bd = 0.55; var r = p; var mine = _ends(e)
	for u in it:
		var o = it[u]
		if u in sk or o.h != h or not M.defs[o.id].has("fn"): continue
		for a in _ends(o):
			for b in mine:
				var q = o.n.position + a - b; var l = Vector2(q.x - p.x, q.z - p.z).length()
				if l < bd and Vector2(q.x - o.n.position.x, q.z - o.n.position.z).length() > 0.3: bd = l; r = Vector3(q.x, p.y, q.z)
	return r

# ---------- fingers
func input(ev):
	M.wake = 30
	if ev is InputEventMouseButton and ev.pressed and ev.button_index in [MOUSE_BUTTON_WHEEL_UP, MOUSE_BUTTON_WHEEL_DOWN]: _zoom(0.92 if ev.button_index == MOUSE_BUTTON_WHEEL_UP else 1.087)
	elif ev is InputEventScreenTouch:
		if ev.pressed:
			touches[ev.index] = ev.position
			if touches.size() == 1:
				start = ev.position; moved = false; mode = "tap"; var r = M.ray(ev.position); var q = _hit(r[0], r[1]); hu = q.u if q != null else 0
				if not hu: hu = _near(ev.position)
			elif touches.size() == 2:
				if mode == "move": _drop()
				mode = "pinch"; var v = touches.values(); pinch = v[0].distance_to(v[1]); mid = (v[0] + v[1]) / 2.0
		else:
			touches.erase(ev.index)
			if mode == "tap" and not moved and M.brush != null:
				var r = M.ray(ev.position); var k = S.coat_at(r[0], r[1], h, [M.brush.f, M.brush.get("c")]); M.emit("coated", {"h": h, "k": k, "v": [M.brush.f, M.brush.get("c")]})
			elif mode == "tap" and not moved: _select(hu if hu != sel else 0)
			elif mode == "move": _drop()
			mode = "" if touches.is_empty() else "done"
	elif ev is InputEventScreenDrag and touches.has(ev.index):
		var by = ev.position - touches[ev.index]; touches[ev.index] = ev.position   # (ev.relative mixes up two fingers in a browser)
		if mode == "pinch" and touches.size() == 2:
			var v = touches.values(); var l = v[0].distance_to(v[1]); var m = (v[0] + v[1]) * 0.5; _zoom(pinch / maxf(l, 1.0)); var s = S.gd * 0.9 / get_viewport().get_visible_rect().size.y; var f = M.cam.global_basis.z; f.y = 0; f = f.normalized(); S.gt += (-M.cam.global_basis.x * (m.x - mid.x) - f * (m.y - mid.y) * 1.3) * s; _pan(); pinch = l; mid = m
		elif mode in ["tap", "look", "move"]:
			if not moved and ev.position.distance_to(start) > 7.0 * M.px:
				moved = true
				if hu and it.has(hu) and not it[hu].get("pk", false) and (not M.tap1 or hu == sel): _lift(hu)
				else:
					mode = "look"
					if hu and it.has(hu): M.emit("fixed" if it[hu].get("pk", false) else "tapfirst", {})
			if mode == "look": var s = 0.0042 / M.px; S.gy -= by.x * s; S.gp = clampf(S.gp + by.y * s * 0.8, 0.03, 1.45)
			elif mode == "move": _drag(ev.position)
func _near(sp) -> int:   # thin things are hard to hit: take one whose middle is right by the finger
	var b = 16.0 * M.px; var r = 0
	for u in it:
		var e = it[u]
		if e.h != h: continue
		var x = ext(e); var c = e.n.position + x.get_center(); var w = root[h].global_transform * c
		if M.cam.is_position_behind(w): continue
		var a = M.cam.unproject_position(root[h].global_transform * (c - Vector3(0, x.size.y / 2, 0))); var t = M.cam.unproject_position(root[h].global_transform * (c + Vector3(0, x.size.y / 2, 0))); var l = Geometry2D.get_closest_point_to_segment(sp, a, t).distance_to(sp)
		if l < b:
			var o = M.cam.global_position; var q = _hit(o, (w - o).normalized(), [u], "h")
			if q == null or q.t > o.distance_to(w) - 0.6: b = l; r = u
	return r
func _zoom(k): S.gd = clampf(S.gd * k, 3.5, 55.0)
func _pan(): var l = root[h].global_transform.affine_inverse() * S.gt; var L = LOT[h]; l.x = clampf(l.x, L[0], L[1]); l.z = clampf(l.z, L[2], L[3]); S.gt = root[h].global_transform * l; S.gt.y = clampf(S.gt.y, hs[h].g + 0.5, hs[h].g + 9.0)
func _lift(u):
	mode = "move"; drag = u; kidsT = _grip(u); _select(u); var e = it[u]; e.erase("new"); M.emit("dragging", {"on": 1}); var c = e.n.position + (ext(e).get_center() if e.k == "w" and e.wl >= 0 else Vector3.ZERO); grab = M.cam.unproject_position(root[h].global_transform * c) - start
func _drag(sp):
	var e = it.get(drag)
	if e != null and _aim(e, sp + grab): _carry(drag, kidsT); _ring(); _sees(); if M.defs[e.id].get("yd", "") == "s": _holes()
func _drop(cancel = false):
	var e = it.get(drag); mode = "done" if touches.size() else ""; M.emit("dragging", {"on": 0})
	if e == null: return
	e.erase("new"); drag = 0
	if cancel: _erase(e.u); _select(0); _world(); return
	_wx(e); _note(e); M.emit("drop", {"n": 1}); _select(e.u); _changed()
func _wx(e):   # nothing falls on what stands under a roof
	var c = 1.0 if S.WXS.dry(e.h, e.n.position) else 0.0
	for m in e.ms: m.set_shader_parameter("cov", c)
func _note(e): if M.defs[e.id].has("fn"): lastf = e.yaw

# ---------- buttons
func cmd(n, d) -> bool:
	if h == "": return false
	if n == "coat": S.coat(h, d.s); return true
	if n in ["turn", "tip", "rot", "straight", "del", "size", "nudge"] and it.has(sel) and it[sel].get("pk", false): return true
	match n:
		"down": 
			var e = _new(d.id, d.get("t"), h); e.new = true
			if M.defs[e.id].has("fn"): e.yaw = lastf
			drag = e.u; kidsT = {}; grab = Vector2(0, -26.0 * M.px); mode = "move"; _place(e); _select(e.u); M.emit("dragging", {"on": 1}); _aim(e, Vector2(d.x, d.y) * M.px + grab); _ring()
		"drag": if drag: _drag(Vector2(d.x, d.y) * M.px)
		"up": if drag: _drop(d.get("cancel", false))
		"add": _add(d.id, d.get("t"))
		"turn": _turn(float(d.a))
		"rot": _rot(d)
		"tip": _rot({"ax": "tip", "a": PI / 2, "s": 1, "e": 1})
		"straight":
			var e = it.get(sel)
			if e: var g = _grip(sel); e.tip = Basis.IDENTITY; e.yaw = roundf(e.yaw / (PI / 2)) * PI / 2 if e.wl < 0 else e.yaw; _refoot(e, g); _changed()
		"tint": var e = it.get(sel); if e: e.t = d.c; e.f.erase(M._main(M.assets[e.id].mats, e.id)); _dress(e); _changed()
		"lamp" when d.has("all"):
			for u in it: if it[u].h == h and M.LAMPS.has(it[u].id): it[u].on = d.all; _dress(it[u])
			_emit(); _changed()
		"lamp":
			var e = it.get(sel)
			if e:
				e.on = not e.on; _dress(e); _emit(); _changed()
				if M.wat.W.has(e.id) and not M.LAMPS.has(e.id): M.emit("tapped", {"on": M.wat.runs(e.id, e.on), "k": int(M.wat.W[e.id].k)})
		"copy": _copy()
		"nudge": _nudge(Vector2(d.x, d.y))
		"del": if it.has(sel): var u = sel; _select(0); _erase(u); _changed()
		"desel": _select(0)
		"pin": var e = it.get(sel); if e: e.pk = d.on; _emit(); _where(); _changed()
		"size": var e = it.get(sel); if e: e.id = d.id; e.erase("eb"); _need(d.id, sel); _select(sel); _changed()
		"open": pass
		"tapfirst": return false
		"yload": load_rows(h, d.i)
		"fence": _fence(d.id)
		"spot": return false
		"sheet": return false
		"debug", "show", "tex", "asset", "st", "stick", "lift", "brush", "pen", "weather", "clock", "light", "glim", "quality", "perf", "cost", "defs": return false
		_: pass
	return true
func _select(u):
	if it.has(sel): _hi(it[sel], 0.0)
	sel = u
	if it.has(sel): _hi(it[sel], 1.0)
	_ring(); _emit(); _where()
func _hi(e, v): for m in e.ms: m.set_shader_parameter("hi", v * 0.6)
func _emit():
	var e = it.get(sel); M.emit("sel", {} if e == null else {"w": [], "u": e.u, "id": e.id, "t": e.t, "k": e.k, "lamp": M.LAMPS.has(e.id) or M.wat.W.has(e.id), "on": e.on, "wa": 0 if M.LAMPS.has(e.id) or not M.wat.W.has(e.id) else int(M.wat.W[e.id].k), "pk": e.get("pk", false), "open": 0, "fn": 1 if M.defs[e.id].has("fn") else 0})
func _where():
	var e = it.get(sel)
	if e == null: return
	var x = ext(e); var hi = -1e6; var lo = 1e6
	for i in 8:
		var p = root[h].global_transform * (e.n.position + x.get_endpoint(i))
		if not M.cam.is_position_behind(p): var y = M.cam.unproject_position(p).y; hi = maxf(hi, y); lo = minf(lo, y)
	M.emit("where", {"y": hi / M.px, "t": lo / M.px})
func _ring():
	var e = it.get(sel); var m = null
	if e != null and h != "" and e.n.is_inside_tree():
		for c in e.n.find_children("*", "MeshInstance3D", true, false): if c.is_visible_in_tree(): m = c; break
	if m == null: ring.put(null, Transform3D.IDENTITY, 1.0)
	else: ring.put(m.mesh, m.global_transform, M.px * M.scale3)
func _turn(a):
	var e = it.get(sel)
	if e == null: return
	var g = _grip(sel)
	if e.wl >= 0 and e.wl < 9: e.tip = Basis(Vector3(0, 0, 1), -a) * e.tip; _place(e); _carry(sel, g); _ring(); _changed(); return
	var piv = Vector3.INF
	if M.defs[e.id].has("fn"):   # a panel swings about the end that is joined on
		var js = []
		for v in _ends(e):
			for u in it:
				if u != sel and it[u].h == h and M.defs[it[u].id].has("fn"):
					for w in _ends(it[u]): if (it[u].n.position + w).distance_to(e.n.position + v) < 0.12 and not v in js: js.append(v)
		if js.size() == 1: piv = js[0]
	e.yaw += a; _place(e)
	if piv != Vector3.INF: e.n.position += piv - piv.rotated(Vector3.UP, a)
	_note(e); _refoot(e, g); _changed()
func _refoot(e, g):   # standing where it stood, after turning
	var x0 = ext(e).position.y; _place(e); e.erase("eb"); var x1 = ext(e).position.y
	if e.wl < 0 and not (M.defs[e.id].g in ["Fences", "Garden", "Water", "Roof"] and e.tip.is_equal_approx(Basis.IDENTITY)): e.n.position.y += e.get("foot", x0) - x1
	e.erase("foot"); _carry(e.u, g); _ring(); _where()
func _rot(d):
	var e = it.get(sel)
	if e == null: return
	if d.has("s") or rot.get("u") != sel: rot = {"u": sel, "tip": e.tip, "yaw": e.yaw, "g": _grip(sel), "foot": ext(e).position.y, "y": e.n.position.y}
	var a = float(d.a)
	if d.ax == "spin" and (e.wl < 0 or e.wl == 9):
		e.yaw = rot.yaw + a; var q = roundf(e.yaw / (PI / 2)) * PI / 2
		if absf(e.yaw - q) < 0.06: e.yaw = q
	else: e.tip = M._snap(Basis({"spin": Vector3(0, 0, -1), "tip": Vector3.RIGHT, "roll": Vector3(0, 0, -1)}[d.ax], a) * rot.tip)
	e.n.position.y = rot.y; e.foot = rot.foot; _refoot(e, rot.g)
	if d.has("e"): rot = {}; _note(e); _changed()
func _copy():
	var e = it.get(sel)
	if e == null: return
	var n = _new(e.id, e.t, h, e.f.duplicate(true), e.on); n.yaw = e.yaw; n.tip = e.tip; n.sl = e.sl; n.wl = e.wl; n.p = e.p; n.face = e.get("face", 99.0); _place(n); var x = ext(e); var s
	if M.defs[e.id].has("fn"):   # the next panel along, on whichever end is free
		s = e.n.basis.x * float(M.defs[e.id].fn)
		for u in it: if u != n.u and it[u].h == h and M.defs[it[u].id].has("fn") and it[u].n.position.distance_to(e.n.position + s) < 0.5: s = -s; break
	else:
		var c = root[h].global_basis.inverse() * M.cam.global_basis.x; c.y = 0; c = c.normalized()
		if e.wl >= 0: var ax = e.n.basis.x; ax = ax if e.wl == 9 or e.tip.is_equal_approx(Basis.IDENTITY) else Basis(Vector3.UP, e.yaw).x; s = ax * signf(ax.dot(c)) * ((M.assets[e.id].sp.x if M.assets.has(e.id) else x.size.x) + 0.04)
		else: s = c * (x.size.x * absf(c.x) + x.size.z * absf(c.z) + 0.06)
	n.n.position = e.n.position + s
	if n.wl < 0:
		var k = _keep(n.n.position, n.id); n.n.position = Vector3(k.x, n.n.position.y, k.z)
		if M.defs[e.id].get("yd", "") == "": var g = _down(n.n.position + Vector3(0, 0.5, 0), [n.u, sel]); n.n.position.y = g.y + (e.n.position.y - _down(e.n.position + Vector3(0, 0.5, 0), [n.u, sel]).y); n.p = g.u
	_select(n.u); M.emit("drop", {"n": 0}); _changed()
func _nudge(d):   # the arrow keys push the piece you have picked, as you see it
	var e = it.get(sel)
	if e == null or drag: return
	var g = _grip(sel); var b = root[h].global_basis.inverse() * M.cam.global_basis; var a = snappedf(atan2(b.z.x, b.z.z), PI / 2)
	if e.wl >= 0: var ax = e.n.basis.x if e.tip.is_equal_approx(Basis.IDENTITY) else Basis(Vector3.UP, e.yaw).x; e.n.position += ax * signf(ax.dot(b.x)) * d.x - Vector3(0, d.y, 0)
	else:
		var o = e.n.position; var up = Vector3(0, 0.5, 0); var y0 = _down(o + up, [sel] + kids(sel)).y; var k = _keep(o + Vector3(cos(a), 0, -sin(a)) * d.x + Vector3(sin(a), 0, cos(a)) * d.y, e.id); e.n.position = Vector3(k.x, o.y, k.z)
		if M.defs[e.id].get("yd", "") == "": var t = _down(e.n.position + up, [sel] + kids(sel)); e.n.position.y = t.y + o.y - y0; e.p = t.u
	_carry(sel, g); _ring(); _where(); _changed()
func _free(e) -> bool:   # nothing else is standing there
	var x = ext(e); var a = AABB(e.n.position + x.position - Vector3(0, 0.4, 0), x.size + Vector3(0, 0.5, 0)); a.position += Vector3(0.05, 0, 0.05); a.size -= Vector3(0.1, 0, 0.1)
	for u in it: if u != e.u and it[u].h == h and u != e.p and M.assets.has(it[u].id) and not (it[u].id in HOLDI and it[u].n.position.y < e.n.position.y + 0.01 and M.assets[it[u].id].sp.y < 0.2): var y = ext(it[u]); if a.intersects(AABB(it[u].n.position + y.position, y.size)): return false
	return true
func _add(id, t):   # a tap on the picture: somewhere sensible in view
	if not M.assets.has(id):   # wait until it is here, so it can be fitted in
		var k = 0
		if not want.has(id): want[id] = []; M.js_g.need(id)
		while not M.assets.has(id) and k < 200: k += 1; await get_tree().create_timer(0.05).timeout
		if h == "" or not M.assets.has(id): return
	var e = _new(id, t, h); e.new = true
	if M.defs[id].has("fn"): e.yaw = lastf
	_place(e); var vs = get_viewport().get_visible_rect().size; var c = Vector2(vs.x * 0.5, vs.y * (1.0 - M.low) * 0.56); var L = []; var yd = M.defs[id].get("yd", ""); var ok = false
	for i in range(-5, 6): for j in range(-5, 6): L.append(c + Vector2(i * vs.x * 0.085, j * vs.y * (1.0 - M.low) * 0.075))
	L.sort_custom(func(a, b): return a.distance_squared_to(c) < b.distance_squared_to(c))
	for pas in 2:
		for sp in L:
			var r = M.ray(sp); var q = _behind(e, _hit(r[0], r[1], [e.u], "ghi"), r[0], r[1], [e.u])
			if q == null or q.t > 90.0: continue
			var roof = q.w == "h" and q.p.y > 2.3 and q.n.y > 0.2
			if yd in ["r", "u"] and not roof: continue
			if e.k == "w" and (absf(q.n.y) > 0.3 or q.w != "h" or q.p.y > 2.6 or q.p.y < 0.6) and pas == 0: continue
			if yd == "" and e.k != "w" and (q.w == "h" and q.p.y > 0.4 or q.n.y < 0.9 or q.w == "i"): continue
			if yd == "s" and (q.w != "g" or not _lawn(e, q.p)): continue
			if e.k == "w" and pas == 1 and absf(q.n.y) > 0.3: continue
			if not _put(e, q, [e.u]): continue
			if pas == 0 and not _free(e): continue
			ok = true; break
		if ok: break
		if pas == 0 and e.k != "w" and yd in ["", "s"]:   # the view is full: look further round the yard
			var q0 = _hit(M.ray(c)[0], M.ray(c)[1], [], "g"); var m = q0.p if q0 != null else Vector3(0, fl(), 11.0)
			for i in range(1, 200):
				var p = m + Vector3(cos(i * 2.39996), 0, sin(i * 2.39996)) * sqrt(i) * 1.1; p.y = land(p)
				if _keep(p).distance_to(p) > 0.05 or _hit(root[h].global_transform * Vector3(p.x, 30, p.z), Vector3.DOWN, [], "h") != null or (yd == "s" and not _lawn(e, p)): continue
				p.y = _down(p + Vector3(0, 0.6, 0), [e.u]).y
				if _put(e, {"p": p, "n": Vector3.UP, "u": 0, "w": "g"}, [e.u]) and _free(e): ok = true; break
			if ok: _look(e); break
	if not ok:
		if yd != "" or e.k == "w": M.emit("nospot", {"y": yd if yd != "" else "w"}); _erase(e.u); _select(0); _world(); return
		if not _aim(e, c): e.n.position = _keep(Vector3(0, fl(), 12.0))
	e.erase("new"); _note(e); _select(e.u); M.emit("drop", {"n": 0}); _changed()
func _look(e):   # turn the view to where it went
	S.gt = root[h].global_transform * e.n.position; S.gt.y = clampf(S.gt.y + 1.0, hs[h].g + 0.5, hs[h].g + 9.0)
func _lawn(e, p) -> bool:   # room for the whole pool, clear of the house and the drive
	var a = M.assets[e.id]; var b = Basis(Vector3.UP, e.yaw)
	for x in [0.0, 0.5, 1.0]:
		for z in [0.0, 0.5, 1.0]:
			var q = p + b * Vector3(a.lo.x + a.sp.x * x, 0, a.lo.z + a.sp.z * z); var k = _keep(q)
			if k.distance_to(q) > 0.05: return false
			var w = root[h].global_transform * Vector3(q.x, 0, q.z); w.y = 30.0
			if _hit(w, Vector3.DOWN, [], "h") != null or w.x < -36.5: return false
			for s in S.sol: if s[0] == "c" and Vector2(w.x - s[1], w.z - s[2]).length() < s[3] + 0.4: return false
	return true
var FY = {"beach": [-13.0, 13.4, -19.5, 13.2, 5.6, -10.35], "vic": [-13.0, 11.8, -17.0, 11.6, 0.1, -8.75], "craft": [-9.5, 12.4, -15.5, 11.0, -1.4, 6.7], "villa": [-12.0, 10.5, -14.5, 9.6, 0.6, -8.85]}   # left, right, back, front, middle of the path, middle of the drive
func _fence(id):   # all the way round, with a gate on the path and the drive left open
	var gid = id if id.ends_with("g") and M.defs.has(id + "_o") else (id + "g" if M.defs.has(id + "g") else ""); var pid = id.trim_suffix("g") if gid == id else id; var F = FY[h]; var fn = float(M.defs[pid].fn); var t = it[sel].t if it.has(sel) else null; var L = []
	var run = func(a: Vector2, d: Vector2, l: float, yaw):   # whole panels only, so that every post is shared
		for n in floori(l / fn + 0.02): L.append([pid, a + d * fn * (n + 0.5), yaw])
	var g2 = (float(M.defs[gid].fn) if gid != "" else 1.4) / 2.0; var s = -signf(F[5] - F[4]); var X = Vector2(s, 0); var tn = F.size() > 7 and F[7] < 0; var Z = Vector2(0, 1 if tn else -1); var z = F[2] if tn else F[3]; var gap = 2.6 if h.begins_with("craft") else F[6] if F.size() > 6 else 1.8
	var c1 = F[4] + s * (g2 + floorf((absf((F[1] if s > 0 else F[0]) - F[4]) - g2) / fn) * fn); var wd = floorf(absf(c1 - (F[0] if s > 0 else F[1])) / fn) * fn; var c2 = c1 - s * wd; var dp = floorf((F[3] - F[2]) / fn) * fn
	run.call(Vector2(F[4] + s * g2, z), X, absf(c1 - F[4]) - g2, 0.0); run.call(Vector2(F[4] - s * g2, z), -X, absf(F[5] - F[4]) - gap - g2, 0.0); run.call(Vector2(c2, z), X, absf(F[5] - c2) - gap, 0.0); run.call(Vector2(c1, z), Z, dp, PI / 2); run.call(Vector2(c2, z), Z, dp, PI / 2)
	if not tn: run.call(Vector2(c2, z - dp), X, wd, 0.0)   # where the house looks onto the water, the house itself closes the garden
	if gid != "": L.append([gid, Vector2(F[4], z), 0.0])
	var one = sel; var cnt = 0
	_select(0)
	if it.has(one) and M.defs[it[one].id].has("fn"): _erase(one)
	for q in L:
		var p = Vector3(q[1].x, fl(), q[1].y); var w = root[h].global_transform * p; var bad = false
		if _keep(p).distance_to(p) > 0.05: continue
		for u in it: if it[u].h == h and M.defs[it[u].id].has("fn") and it[u].n.position.distance_to(p) < 0.6: bad = true
		if bad: continue
		var e = _new(q[0], t if q[0] == pid or M.defs[q[0]].has("t") else null, h); e.yaw = q[2]; _place(e); e.n.position = Vector3(p.x, _down(Vector3(p.x, S.top(w) - hs[h].y + 0.5, p.z), [e.u]).y, p.z); cnt += 1
	M.emit("fenced", {"n": cnt}); _changed()
