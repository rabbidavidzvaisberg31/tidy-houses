extends RefCounted
# Clocks that go. A model with hands brings them as parts of their own (clocks.py): here each is hung up and turned by the hour of the
# day: the real one, or the one the player has set. Hands move once a second, pendulums swing by their true length, digits are written anew.
var M; var L = []; var off = 0.0; var known = false; var moon = 0.4; var last = -1; var busy = false
const SEG = ["abcdef", "bc", "abged", "abgcd", "fgbc", "afgcd", "afgedc", "abc", "abcdefg", "abcdfg"]
func set_now(d): known = true; off = float(d.s) - Time.get_ticks_msec() * 0.001; moon = float(d.get("m", moon)); last = -1; M.wake = maxi(M.wake, 3)   # s: seconds since midnight, m: how old the moon is, from 0 to 1
func secs() -> float:
	if not known: var t = Time.get_time_dict_from_system(); return t.hour * 3600.0 + t.minute * 60.0 + t.second
	return fposmod(Time.get_ticks_msec() * 0.001 + off, 86400.0)
func take(p, P, arr):   # a part of a model that moves: a mesh of its own round the point it turns on
	var c = Vector3(p.h[1], p.h[2], p.h[3]); var am = null
	if int(p.h[0]) != 6:
		for i in P.size(): P[i] -= c
		am = ArrayMesh.new(); am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arr.call(P))
	return {"h": p.h, "m": p.m, "c": c, "mesh": am}
func hang(a, mi, mat) -> Array:   # onto a piece that has just been dressed
	var o = []; var ln = 0.0; for g in a.go: ln = maxf(ln, g.h[5])
	for g in a.go:
		var n = MeshInstance3D.new(); n.position = g.c; n.layers = mi.layers; n.visibility_range_end = clampf(ln * 160.0, 5.0, 60.0)
		if g.mesh: n.mesh = g.mesh
		n.material_override = mat.call(g.m); mi.add_child(n); o.append(n); L.append([n, g.h, -1]); _pose(L[-1], 36530.0 if M.thumb else secs())
	last = -1; M.wake = maxi(M.wake, 3); return o
func tick() -> bool:   # true while a pendulum is swinging in view
	if L.is_empty(): return false
	var s = secs(); var si = int(s); var fresh = si != last; var e = M.cam.global_position; var sw = false; var gone = false; last = si
	for q in L:
		if not is_instance_valid(q[0]): gone = true; continue
		var n = q[0]; var k = int(q[1][0])
		if k != 3 and k != 7 and not fresh: continue
		if not n.is_visible_in_tree() or e.distance_squared_to(n.global_position) > (100.0 if k == 3 else 900.0): continue
		if k == 7:   # the shaft in a windmill goes round with its sails
			if M.turns.size(): n.rotation.z = M.sa; sw = true
			continue
		if k == 3: n.rotation.z = 0.065 * sin(Time.get_ticks_msec() * 0.001 * sqrt(9.81 / maxf(q[1][5], 0.05))); sw = sw or M.cam.is_position_in_frustum(n.global_position); continue
		_pose(q, s)
	if gone: L = L.filter(func(q): return is_instance_valid(q[0]))
	return sw
func _pose(q, s):   # what one hand shows at this second of the day
	var n = q[0]; var k = int(q[1][0]); var si = int(s)
	if k == 6:
		if q[2] != si / 60: q[2] = si / 60; n.mesh = _digits(q[1], si)
	elif k != 3 and k != 7:
		var a = [s / 43200.0, fmod(s, 3600.0) / 3600.0, floorf(fmod(s, 60.0)) / 60.0, 0.0, s / 86400.0 - 0.5, s / 86400.0 - 0.5 - moon][k] * TAU
		if int(q[1][4]) == 0: n.rotation.z = -a
		else: n.rotation.y = -a
func _digits(h, si) -> ArrayMesh:   # the hour and minute in seven strokes each, on a plate where the model has none
	var up = int(h[4]) == 1; var P = PackedVector3Array(); var N = PackedVector3Array(); var U = PackedVector2Array(); var C = PackedColorArray(); var I = PackedInt32Array()
	var put = func(x, y, w, t, c, z):
		var b = P.size()
		for q in [[-1, -1], [1, -1], [1, 1], [-1, 1]]:
			var u = x + q[0] * w * 0.5; var v = y + q[1] * t * 0.5; P.append(Vector3(u, z, -v) if up else Vector3(u, v, z)); N.append(Vector3.UP if up else Vector3.BACK); U.append(Vector2(u, v)); C.append(c)
		for i in [0, 2, 1, 0, 3, 2]: I.append(b + i)
	if h.size() > 10: put.call(0.0, 0.0, h[12], h[13], Color(h[9], h[10], h[11]), 0.0)
	var H = float(h[5]); var w = H * 0.5; var t = H * 0.13; var adv = w * 1.5; var x = -adv * 2.225; var c = Color(h[6], h[7], h[8])
	for g in "%02d:%02d" % [si / 3600, si / 60 % 60]:
		var a = adv * (0.45 if g == ":" else 1.0); var cx = x + a * 0.5; x += a
		if g == ":": for u in [-1, 1]: put.call(cx, u * H * 0.2, t, t, c, 0.0001 + H * 0.004)
		else:
			for k in SEG[int(g)]:
				var q = {"a": [0.0, 0.5, 0], "g": [0.0, 0.0, 0], "d": [0.0, -0.5, 0], "b": [0.5, 0.25, 1], "c": [0.5, -0.25, 1], "f": [-0.5, 0.25, 1], "e": [-0.5, -0.25, 1]}[k]
				put.call(cx + q[0] * w, q[1] * H, t if q[2] else w - t * 1.1, H * 0.5 - t * 1.1 if q[2] else t, c, 0.0001 + H * 0.004)
	var am = ArrayMesh.new(); am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, M._arr(P, N, I, U, C)); return am
