extends RefCounted
## Homes on wheels are not built where they stand: they come down the road, on their own or behind a truck, and are parked. Only then is anything built around them.
# all in the house's own frame. box: what is the vehicle (low corner, high corner); f, r: its front and rear axle (or the hitch) along the way it goes; by: who pulls it
const KIND = {
	"van": {"d": Vector3(-1, 0, 0), "f": 3.75, "r": -3.7, "box": [[-5.0, -0.45, -1.42, 5.40, 9.0, 1.185], [-5.0, -2.0, -1.42, 5.40, -0.45, 1.1], [-4.25, -2.0, 1.1, -3.25, -0.16, 1.46], [3.2, -2.0, 1.1, 4.2, -0.16, 1.46]]},
	"camper": {"d": Vector3(-1, 0, 0), "f": 5.0, "r": -4.5, "box": [[-6.9, -0.45, -1.375, 7.5, 9.0, 1.365], [-6.9, -2.0, -1.62, 7.5, -0.45, 1.28], [-5.55, -2.0, 1.28, -4.45, -0.16, 1.62], [3.45, -2.0, 1.28, 5.6, -0.16, 1.62]], "out": [[-4.6, -0.44, -2.7, 0.8, 9.0, -1.375], [3.4, -0.44, -2.7, 6.0, 9.0, -1.375]], "by": 0.83},
	"tiny": {"d": Vector3(0, 0, -1), "f": 5.44, "r": 0.1, "box": [[-2.2, -2.0, -5.8, 2.2, 9.0, 6.17]], "car": "car_pickup", "tint": "#b8482e"},
	"mobil": {"d": Vector3(-1, 0, 0), "f": 9.1, "r": -2.2, "box": [[-8.5, -0.085, -2.262, 6.62, 9.0, 2.262], [-9.6, -2.0, -1.2, -8.02, 0.3, 1.2]], "car": "trk_crew", "tint": "#e6e2d6", "gear": {"beam": [14.2, -0.8, -0.16, 0.75], "ax": [1.5, 2.4, 3.3], "y": -0.41, "r": 0.34, "z": 1.75, "sheet": true}},
	"sheph": {"d": Vector3(-1, 0, 0), "f": 4.66, "r": -2.55, "box": [[-5.0, -2.0, -1.62, 4.2, -0.32, 1.33], [-5.0, -0.33, -1.62, 4.2, 9.0, 1.366], [-5.0, 1.04, 1.36, 4.2, 9.0, 1.75], [-5.0, -0.33, 1.36, -1.56, 9.0, 1.60], [1.46, -0.33, 1.36, 4.2, 9.0, 1.60]], "car": "car_pickup", "tint": "#7a8a6a"},
	"cabo": {"d": Vector3(-1, 0, 0), "f": 8.6, "r": -3.6, "box": [[-7.2, -0.20, -1.70, 7.2, 9.0, 1.425], [-7.2, 1.90, 1.425, 7.2, 9.0, 1.75], [-7.2, 0.0, 1.425, 7.2, 9.0, 1.462]], "car": "trk_crew", "tint": "#2f5d4a", "gear": {"beam": [15.2, -1.0, -0.30, 0.80], "ax": [2.7, 3.6, 4.5], "y": -0.70, "r": 0.40, "z": 1.12}}}
const TIME = 9.0
static func kind(h: String) -> String: var k = h.split("~")[0]; return k if KIND.has(k) else ""
var S; var hs; var q = {}; var P = PackedVector3Array(); var D = PackedFloat32Array(); var dE = 0.0; var R0 = 50.0; var F: Transform3D; var mov = []; var sld = []; var mm = []; var car = null; var wh = []; var nd; var fr: Transform3D; var at = Vector3(); var gone = 0.0; var gear = null; var shd = null
static func boxed(sh: Shader, shc: Dictionary) -> Shader:   # the same surface, but only what lies in the boxes (bm_ 1) or only the rest (bm_ -1); a thing that moves reflects as if it were already in place
	if not shc.has(sh):
		var c = sh.code; var i = c.find("void vertex("); c = c.insert(i, "uniform vec3 ba_[6]; uniform vec3 bb_[6]; uniform int bn_=0; uniform float bm_=1.0; uniform vec4 bh_;\nbool out_(vec3 p){ p-=bh_.xyz; float c_=cos(bh_.w),s_=sin(bh_.w); p=vec3(p.x*c_-p.z*s_,p.y,p.x*s_+p.z*c_); bool in_=false; for(int i=0;i<bn_;i++) if(all(greaterThanEqual(p,ba_[i]))&&all(lessThan(p,bb_[i]))) in_=true; return in_==(bm_<0.0); }\n")
		c = c.replace("void fragment(){", "void fragment(){ if(bn_>0&&out_(wp)) discard; ").replace("CAMERA_POSITION_WORLD", "(inverse(MODEL_MATRIX)*vec4(CAMERA_POSITION_WORLD,1.0)).xyz")
		var s = Shader.new(); s.code = c; shc[sh] = s
	return shc[sh]
func _box(m, L, way):
	var a = PackedVector3Array(); var b = PackedVector3Array()
	for x in L: a.append(Vector3(x[0], x[1], x[2])); b.append(Vector3(x[3], x[4], x[5]))
	m.set_shader_parameter("ba_", a); m.set_shader_parameter("bb_", b); m.set_shader_parameter("bn_", L.size()); m.set_shader_parameter("bm_", way); m.set_shader_parameter("bh_", Vector4(hs.x, hs.y, hs.z, hs.a))
func setup(s, h, k, nodes, parent):
	S = s; hs = h; q = KIND[k]; nd = Node3D.new(); parent.add_child(nd); var sl = Node3D.new(); nd.add_child(sl); var all = q.box + q.get("out", [])
	for n in nodes:   # each piece twice: the part that rolls in, and the part that is built once it has
		var m0 = n.material_override; var s0 = boxed(m0.shader, S.shc)
		for w in [[q.box, nd]] + ([[q.out, sl]] if q.has("out") else []):
			var c = MeshInstance3D.new(); c.mesh = n.mesh; var m = m0.duplicate(); m.shader = s0; _box(m, w[0], 1.0); c.material_override = m; w[1].add_child(c)
		m0.shader = s0; _box(m0, all, -1.0); mm.append(m0)
	sld = [sl]; _way()
	F = _pose(dE, q.f - q.r)
	if q.has("car") and S.M.assets.has(q.car):
		car = Node3D.new(); parent.add_child(car); S._piece(car, q.car, q.tint, {}, false); _wheels(car, q.car)
	if q.has("gear"): _gear()
	var a = S.M.assets.get("rd_dig"); if a != null and a.shw != null:   # its shadow on the way
		var x = q.box[0]; var w = x[3] - x[0]; var l = minf(x[5], 1.6) - maxf(x[2], -2.3) if not k == "tiny" else 11.0; shd = MeshInstance3D.new(); var pm = PlaneMesh.new(); pm.size = Vector2(w * 1.35, l * 1.35); shd.mesh = pm; var m = ShaderMaterial.new(); m.shader = S.sh("contact"); m.set_shader_parameter("t", a.sh); m.set_shader_parameter("g", 2.0); m.render_priority = 1; shd.material_override = m
		shd.position = S._wd(hs, Vector3((x[0] + x[3]) * 0.5, 0, (x[2] + x[5]) * 0.5)); shd.position.y = _p(dE - 3.0).y + 0.05; shd.rotation.y = hs.a; nd.add_child(shd)
	show(0.0)
func _gear():   # under the long box: beams and two axles, gone behind the skirt later; the side where rooms are added is closed with a sheet for the trip
	gear = Node3D.new(); nd.add_child(gear); var add = func(mesh, p, mat, tint, r = Vector3()): var n = MeshInstance3D.new(); mesh.material = S._smat(mat, tint); n.mesh = mesh; n.position = S._wd(hs, p); n.rotation = Vector3(0, hs.a, 0); n.basis = n.basis * Basis.from_euler(r); gear.add_child(n); return n
	var G = q.gear; var bm = G.beam
	for z in [-bm[3], bm[3]]: var b = BoxMesh.new(); b.size = Vector3(bm[0], 0.16, 0.10); add.call(b, Vector3(bm[1], bm[2], z), "black", "#26282a")
	for x in G.ax:
		for z in [-G.z, G.z]:
			var t = CylinderMesh.new(); t.top_radius = G.r; t.bottom_radius = G.r; t.height = 0.24; t.radial_segments = 20; t.rings = 1; wh.append([add.call(t, Vector3(x, G.y, z), "black", "#1c1d1f", Vector3(PI / 2, 0, 0)), G.r])
			var u = CylinderMesh.new(); u.top_radius = G.r * 0.5; u.bottom_radius = G.r * 0.5; u.height = 0.26; u.radial_segments = 14; u.rings = 1; add.call(u, Vector3(x, G.y, z), "white", "#d8dadb", Vector3(PI / 2, 0, 0))
		var a = BoxMesh.new(); a.size = Vector3(0.09, 0.09, G.z * 2.0 - 0.2); add.call(a, Vector3(x, G.y, 0), "black", "#26282a")
	if not G.has("sheet"): return
	var c = BoxMesh.new(); c.size = Vector3(7.9, 2.42, 0.03); add.call(c, Vector3(0.8, 1.15, -2.22), "white", "#dfe6ea")
	for i in 9: var l = BoxMesh.new(); l.size = Vector3(0.05, 2.42, 0.02); add.call(l, Vector3(-3.1 + i * 0.975, 1.15, -2.245), "white", "#b9c2c8")
func _wheels(n, id):
	var W = S.cart.WH if S.cart else null; if W == null or not W.has(id): return
	var w = W[id][1]; if not S.cart.cuts.has(id): S.cart.cuts[id] = S.cart._cut(S.M.assets[id].mesh, w)
	var c = S.cart.cuts[id]; var mi = n.get_child(0); if c == null: return
	var ms = []; for i in mi.mesh.get_surface_count(): ms.append(mi.get_surface_override_material(i))
	mi.mesh = c[0]
	for i in ms.size(): mi.set_surface_override_material(i, ms[i])
	for i in w.size():
		var m = MeshInstance3D.new(); m.mesh = c[1][i][0]; m.position = Vector3(w[i][0], w[i][1], w[i][2]); mi.add_child(m); wh.append([m, w[i][3]])
		for j in c[1][i][1].size(): m.set_surface_override_material(j, ms[c[1][i][1][j]])
func _line() -> Array:   # the middle of the road past the lot, as far as it goes to both sides; and where on it the lot lies
	var by = {}; for u in S.TOWN.units: by[u.id] = u
	var u0 = S.LT[S.grow.id].u; var L = by[u0].L[0].map(func(p): return M_v(p)); var used = {u0: true}
	for side in 2:   # first beyond its end, then beyond its start
		var last = u0
		for n in 8:
			var e = null; var ln = 0.0; for i in range(1, L.size()): ln += L[i].distance_to(L[i - 1])
			if ln > 260.0: break
			for x in S.TOWN.edges: if (x[0] == last or x[1] == last) and Vector2(x[2] - L[-1].x, x[3] - L[-1].z).length() < 3.0: e = x
			if e == null: break
			var o = e[1] if e[0] == last else e[0]; if used.has(o) or not S.built.has(o): break
			used[o] = true; var a = Vector3(e[2], 0, e[3])
			if by[o].k == "node":   # straight on over the crossing, as nearly as it goes
				var c = M_v(by[o].L[0][0]); var v = L[-1] - L[-2]; v.y = 0; v = v.normalized(); var best = null; var bd = 0.2
				for x in S.TOWN.edges:
					if x == e or (x[0] != o and x[1] != o): continue
					var r = x[1] if x[0] == o else x[0]; if not S.built.has(r): continue
					var w = Vector3(x[2], c.y, x[3]) - c; if w.length() > 0.1 and w.normalized().dot(v) > bd: bd = w.normalized().dot(v); best = [r, w + c]
				L.append(c); if best == null: break
				L.append(best[1]); last = o; continue
			var l = by[o].L[0].map(func(p): return M_v(p)); if Vector2(l[-1].x - a.x, l[-1].z - a.z).length() < Vector2(l[0].x - a.x, l[0].z - a.z).length(): l.reverse()
			L += l.slice(1); last = o
		L.reverse()
	return L
func M_v(p) -> Vector3: return Vector3(p[0], p[1], p[2])
static func _even(L: Array, st: float) -> Array:   # the same line in even steps
	var o = [L[0]]; var left = st
	for i in range(1, L.size()):
		var a = L[i - 1]; var b = L[i]; var d = a.distance_to(b); var x = left
		while x <= d: o.append(a.lerp(b, x / d)); x += st
		left = x - d
	return o
static func bez(a, ta, b, tb, k1, k2) -> Array: return range(25).map(func(i): return a.bezier_interpolate(a + ta * k1, b - tb * k2, b, i / 24.0))
func _way():
	var L = _even(_line(), 0.5); var dw = q.d.rotated(Vector3.UP, hs.a); var O = Vector3(hs.x, 0, hs.z); var pt = func(c, s_ = 0.0): var p = O + dw * c + dw.cross(Vector3.UP) * s_; p.y = S.hill(p); return p
	var near = func(p): return _near(L, p)
	var tn = func(i): var v = L[mini(i + 1, L.size() - 1)] - L[maxi(i - 1, 0)]; v.y = 0; return v.normalized()
	var i0 = near.call(O); var side = absf(tn.call(i0).dot(dw)) > 0.6
	if (side and tn.call(i0).dot(dw) < 0.0) or (not side and i0 < L.size() / 2): L.reverse(); i0 = near.call(O)
	var lane = func(i): var v = tn.call(i); return L[i] + v.cross(Vector3.UP) * 1.6
	var lat = Vector2(L[i0].x - O.x, L[i0].z - O.z).length(); var A = pt.call(q.r - 0.4 if side else -4.0); var ia = near.call(A); var back = lat * 1.0 if side else 8.0; var i1 = maxi(ia - int(back * 2.0), 1); var Q = []
	var st = lane.call(0); var v0 = tn.call(0)   # where the road starts too close by, it is taken to come from further off
	if i1 * 0.5 < 45.0: for i in range(int(45.0 - i1 * 0.5), 0, -1): Q.append(st - v0 * i)
	for i in i1 + 1: Q.append(lane.call(i))
	var a = lane.call(i1); var d1 = Vector2(a.x - A.x, a.z - A.z).length()
	Q += bez(a, tn.call(i1), A, dw, d1 * 0.5 if side else 6.0, d1 * 0.5 if side else 7.5).slice(1)
	var E = pt.call(q.f); Q.append(E); var ie = Q.size() - 1
	if q.has("car"):   # and the truck goes on, back to the road
		var x = E; var tx = dw
		if not side:   # round the house, out by the driveway
			var sx = -dw.cross(Vector3.UP); var r = 3.45; var w1 = E + dw * r + sx * r; Q += bez(E, dw, w1, sx, r * 0.55, r * 0.55).slice(1); var w2 = E + sx * r * 2.0; Q += bez(w1, sx, w2, -dw, r * 0.55, r * 0.55).slice(1); x = w2 - dw * (q.f + 7.0); tx = -dw; Q.append(x)
		var ix = near.call(x); var l2 = Vector2(L[ix].x - x.x, L[ix].z - x.z).length(); var i2 = mini(ix + int((l2 if side else 8.0) * 2.0), L.size() - 2); var z = lane.call(i2); var d2 = Vector2(z.x - x.x, z.z - x.z).length()
		Q += bez(x, tx, z, tn.call(i2), d2 * 0.5, d2 * 0.5).slice(1); for i in range(i2 + 1, L.size()): Q.append(lane.call(i))
	else: Q.append(E + dw * 1.0)
	P = PackedVector3Array(); D = PackedFloat32Array(); var n = 0
	for p in Q:
		if P.size() and Vector2(p.x - P[-1].x, p.z - P[-1].z).length() < 0.02: n += 1; continue
		p.y = S.hill(p); var ir = _near(L, p); if L[ir].y > p.y + 0.12 and Vector2(L[ir].x - p.x, L[ir].z - p.z).length() < 5.5: p.y = L[ir].y
		D.append(0.0 if P.is_empty() else D[-1] + Vector2(p.x - P[-1].x, p.z - P[-1].z).length()); P.append(p)
		if n == ie: dE = D[-1]
		n += 1
	for k in 2:   # no jolt at the curb
		var y = []; for i in P.size(): y.append((P[maxi(i - 2, 0)].y + P[maxi(i - 1, 0)].y + P[i].y + P[mini(i + 1, P.size() - 1)].y + P[mini(i + 2, P.size() - 1)].y) / 5.0)
		for i in P.size(): P[i].y = y[i]
	R0 = minf(dE - (q.f - q.r) - 1.0, 52.0)
static func _near(L, p) -> int:
	var b = 0; for i in L.size(): if Vector2(L[i].x - p.x, L[i].z - p.z).length() < Vector2(L[b].x - p.x, L[b].z - p.z).length(): b = i
	return b
func _p(s) -> Vector3:
	s = clampf(s, 0.0, D[-1]); var i = clampi(D.bsearch(s), 1, D.size() - 1); return P[i - 1].lerp(P[i], clampf((s - D[i - 1]) / maxf(D[i] - D[i - 1], 0.001), 0.0, 1.0))
func _pose(s, wb) -> Transform3D:   # standing with the front axle at s and the rear one wb behind it: looks along +z
	var a = _p(s); var x = wb; for k in 4: x += wb - a.distance_to(_p(s - x))
	var z = (a - _p(s - x)).normalized(); var r = Vector3.UP.cross(z).normalized(); return Transform3D(Basis(r, z.cross(r), z), a)
func show(t):   # t: since it turned up down the road
	var u = clampf(t / TIME, 0.0, 1.0); var r = R0 * pow(1.0 - u, 1.7); var s = dE - r
	nd.transform = _pose(s, q.f - q.r) * F.affine_inverse() if r > 0.0005 else Transform3D(); at = nd.transform * Vector3(hs.x, hs.y, hs.z)
	if q.has("out"): sld[0].position = Vector3(0, 0, 1).rotated(Vector3.UP, hs.a) * q.by * (1.0 - smoothstep(TIME + 0.3, TIME + 2.6, t))
	if car: var w = S.cart.WH[q.car][1] if S.cart else [[0, 0, -1.8], [0, 0, 1.9]]; var c = t - TIME - 0.9; gone = 0.0 if c < 0.0 else 1.1 * c * c if c < 3.6 else 14.26 + 7.92 * (c - 3.6); var a = S.M.assets[q.car]; var h = w[0][2] - a.lo.z + 0.12; var b = w[-1][2] - w[0][2]; var x = s + gone + h + b; car.visible = x < D[-1] and gone < 70.0; var T = _pose(x, b); car.transform = Transform3D(T.basis, T.origin - T.basis.z * w[-1][2])
	for m in wh: if m[0].get_parent() != gear: m[0].rotation.x = fposmod((s + gone) / m[1], TAU)   # the wheels turn
	if shd: shd.visible = t < TIME
	if gear: gear.visible = t < TIME + 4.6
