extends Node3D
# Light switches by the doors, outlets along the walls. One draw for each kind; a tap on a switch puts the lamps of its room on or out.
const HI = Vector2(0.036, 0.058)
var rows = []; var mm = {}; var key = 0; var sl = []; var sm = {}   # sl: thresholds
func setup(M, d):
	rows = d.r; var mt = M._mat(d.m, null)
	for k in 7:
		if not rows.any(func(q): return int(q[0]) == k): continue
		var m = MultiMesh.new(); m.transform_format = MultiMesh.TRANSFORM_3D; m.mesh = _mesh(k); m.instance_count = rows.size(); m.visible_instance_count = 0
		var mi = MultiMeshInstance3D.new(); mi.multimesh = m; mi.material_override = mt; mi.custom_aabb = M.HB.grow(2.0); add_child(mi); mm[k] = m
	sills(M)
func sills(M):   # a threshold under every door to the outside, from the end of the floor to the first board or stone out there
	for q in M.R.doors:
		var a = int(q.a); var b = int(q.b); if int(q.get("way", 0)) or a < 0 or b < 0: continue
		var wo = int(q.wb); if M.RM[a].out != null: var t = a; a = b; b = t; wo = int(q.wa)
		if M.RM[a].out != null or M.RM[b].out == null: continue
		var al = wo in [0, 2]; var lo = M.RM[b].lo; var hi = M.RM[b].hi; var e = [lo.z, lo.x, hi.z, hi.x][wo]; var d = 1.0 if wo > 1 else -1.0   # e: where the ground outside begins; inward is d
		if (float(q.at) - e) * d < 0.03 or (float(q.at) - e) * d > 1.2 or absf(lo.y - M.RM[a].lo.y) > 0.2: continue
		var c = e + d * 0.045; var m = (float(q.p) + float(q.q)) * 0.5; var W = float(q.q) - float(q.p); var y = maxf(lo.y, M.RM[a].lo.y) - 0.016
		var bs = Basis.from_scale(Vector3(W, 0.044, 0.11) if al else Vector3(0.11, 0.044, W)); sl.append([a, b, Transform3D(bs, Vector3(m, y, c) if al else Vector3(c, y, m)), (float(q.at) - e) * d > 0.12])
	for k in 2:
		var n = sl.filter(func(v): return v[3] == (k == 1)).size(); if n == 0: continue
		var m = MultiMesh.new(); m.transform_format = MultiMesh.TRANSFORM_3D; m.mesh = BoxMesh.new(); m.instance_count = n; m.visible_instance_count = 0
		var mi = MultiMeshInstance3D.new(); mi.multimesh = m; mi.material_override = M._mat("cream", "#c9bfae" if k else "#94683f"); mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; mi.custom_aabb = M.HB.grow(2.0); add_child(mi); sm[k] = m
func xf(q) -> Transform3D: return Transform3D(Basis(Vector3.UP, float(q[6])), Vector3(q[3], q[4], q[5]))
func see(now, outs, ext: bool):   # only on walls that are drawn
	var h = hash([now, outs, ext]); if h == key: return
	key = h; var n = {}; for k in mm: n[k] = 0
	if not ext: for q in rows:
		var r = int(q[1]); var w = int(q[2]); if now[r] != 1 or (w >= 0 and outs[r][w]): continue
		var k = int(q[0]); mm[k].set_instance_transform(n[k], xf(q)); n[k] += 1
	for k in mm: mm[k].visible_instance_count = n[k]
	var z = [0, 0]
	if not ext: for v in sl: if now[v[0]] == 1 or now[v[1]] == 1: var k = int(v[3]); sm[k].set_instance_transform(z[k], v[2]); z[k] += 1
	for k in sm: sm[k].visible_instance_count = z[k]
func at(o: Vector3, d: Vector3, far: float, now) -> int:   # the room whose switch is under the finger, or -1
	var best = far + 0.05; var res = -1
	for q in rows:
		if int(q[0]) != 0 or now[int(q[1])] != 1: continue
		var t = xf(q); var nz = t.basis.z; var c = d.dot(nz); if c > -0.05: continue
		var s = (t.origin - o).dot(nz) / c; if s < 0.0 or s > best: continue
		var p = t.affine_inverse() * (o + d * s); var g = 0.02 + s * 0.012   # a finger is broad: farther away, a bigger mark
		if absf(p.x) < HI.x + g and absf(p.y) < HI.y + g: best = s; res = int(q[1])
	return res
func _mesh(k: int) -> ArrayMesh:
	var s = SurfaceTool.new(); s.begin(Mesh.PRIMITIVE_TRIANGLES); var W = Color(1, 1, 1, 1); var D = Color(0.05, 0.05, 0.05, 1); var L = Color(1.06, 1.06, 1.06, 1)
	var pw = 0.036 if k < 2 or k == 4 else 0.042; var ph = 0.058 if k < 2 or k == 4 else 0.042
	_slab(s, 0, 0, pw, ph, -0.02, 0.006, 0.0035, W)
	if k == 0:   # a rocker, pressed in at the bottom
		_face(s, [Vector3(-0.0165, 0, 0.0085), Vector3(0.0165, 0, 0.0085), Vector3(0.0165, 0.033, 0.012), Vector3(-0.0165, 0.033, 0.012)], L); _face(s, [Vector3(-0.0165, -0.033, 0.0068), Vector3(0.0165, -0.033, 0.0068), Vector3(0.0165, 0, 0.0085), Vector3(-0.0165, 0, 0.0085)], L)
		for x in [-1.0, 1.0]:
			var a = Vector3(x * 0.0165, -0.033, 0.0068); var b = Vector3(x * 0.0165, 0.033, 0.012); var c = Vector3(b.x, b.y, 0.006); var e = Vector3(a.x, a.y, 0.006); _face(s, [e, c, b, a] if x < 0 else [a, b, c, e], Color(0.7, 0.7, 0.7, 1))
		_face(s, [Vector3(-0.0165, 0.033, 0.012), Vector3(0.0165, 0.033, 0.012), Vector3(0.0165, 0.033, 0.006), Vector3(-0.0165, 0.033, 0.006)], Color(0.8, 0.8, 0.8, 1))
	elif k == 1:
		for y in [-0.0195, 0.0195]:
			_slab(s, 0, y, 0.0165, 0.014, 0.005, 0.0078, 0.001, L)
			_dot(s, -0.0062, y + 0.002, 0.0011, 0.0045, D); _dot(s, 0.0062, y + 0.002, 0.0011, 0.0038, D); _dot(s, 0, y - 0.0075, 0.0024, 0.0024, D)
	elif k == 2:
		_disc(s, 0.0205, 0.0066, Color(0.72, 0.72, 0.72, 1), 20); _disc(s, 0.0185, 0.007, Color(0.9, 0.9, 0.9, 1), 20)
		for x in [-0.0095, 0.0095]: _dot(s, x, 0, 0.0026, 0.0026, D)
	elif k == 4:   # Brazil since 2007: a long six-sided dip with three round holes
		_face(s, [Vector3(-0.0100, -0.0085, 0.0066), Vector3(0.0100, -0.0085, 0.0066), Vector3(0.0100, 0.0085, 0.0066), Vector3(-0.0100, 0.0085, 0.0066)], Color(0.86, 0.86, 0.86, 1))
		for x in [-1.0, 1.0]: _face(s, [Vector3(x * 0.0100, -0.0085 * x, 0.0066), Vector3(x * 0.0178, 0, 0.0066), Vector3(x * 0.0139, 0.00425 * x, 0.0066), Vector3(x * 0.0100, 0.0085 * x, 0.0066)], Color(0.86, 0.86, 0.86, 1))
		_dot(s, 0, -0.003, 0.0023, 0.0023, D); for x in [-0.0095, 0.0095]: _dot(s, x, 0.001, 0.0023, 0.0023, D)
	elif k == 5:   # India: three round holes, the one on top a little bigger
		_disc(s, 0.0225, 0.0066, Color(0.88, 0.88, 0.88, 1), 20)
		_dot(s, 0, 0.0105, 0.0032, 0.0032, D); for x in [-0.0095, 0.0095]: _dot(s, x, -0.0085, 0.0026, 0.0026, D)
	elif k == 6:   # Australia: two slots that lean in toward the top, one upright below
		for x in [-1.0, 1.0]: var u = Vector3(0.5 * x, 0.866, 0) * 0.0052; var v = Vector3(0.866, -0.5 * x, 0) * 0.0011; var o = Vector3(-x * 0.0076 if false else x * -0.0076, 0.0050, 0.0082); _face(s, [o - u - v, o - u + v, o + u + v, o + u - v], D)
		_dot(s, 0, -0.0100, 0.0011, 0.0050, D)
	else:
		_dot(s, 0, 0.012, 0.0022, 0.0045, D); for x in [-0.011, 0.011]: _dot(s, x, -0.009, 0.0036, 0.002, D)
	return s.commit()
func _face(s, P, c):   # front counter-clockwise as seen
	var n = (P[1] - P[0]).cross(P[2] - P[0]).normalized(); s.set_color(c); s.set_normal(n); s.set_uv(Vector2.ZERO)
	for i in [0, 2, 1, 0, 3, 2]: s.add_vertex(P[i])
func _slab(s, x, y, w, h, z0, z1, b, c):
	var f = [Vector3(x - w + b, y - h + b, z1), Vector3(x + w - b, y - h + b, z1), Vector3(x + w - b, y + h - b, z1), Vector3(x - w + b, y + h - b, z1)]; var m = [Vector3(x - w, y - h, z1 - b), Vector3(x + w, y - h, z1 - b), Vector3(x + w, y + h, z1 - b), Vector3(x - w, y + h, z1 - b)]
	_face(s, f, c)
	for i in 4: var j = (i + 1) % 4; _face(s, [m[i], m[j], f[j], f[i]], c); var a = Vector3(m[i].x, m[i].y, z0); var e = Vector3(m[j].x, m[j].y, z0); _face(s, [a, e, m[j], m[i]], c * Color(0.85, 0.85, 0.85, 1))
func _dot(s, x, y, w, h, c): _face(s, [Vector3(x - w, y - h, 0.0082), Vector3(x + w, y - h, 0.0082), Vector3(x + w, y + h, 0.0082), Vector3(x - w, y + h, 0.0082)], c)
func _disc(s, r, z, c, n):
	for i in n: var a = TAU * i / n; var b = TAU * (i + 1) / n; s.set_color(c); s.set_normal(Vector3.BACK); s.set_uv(Vector2.ZERO); s.add_vertex(Vector3(0, 0, z)); s.add_vertex(Vector3(cos(b) * r, sin(b) * r, z)); s.add_vertex(Vector3(cos(a) * r, sin(a) * r, z))
