extends Node3D
## Everything that stands in the town many times over: trees, bushes, rocks, grass, lamps, signs and barriers. Each kind is drawn in one go, nearby ones in full and far ones with fewer, larger leaves; what lies behind you is left out.
var S; var K = {}; var key = null; var wait = {}
const FAR = {"fl": 75.0, "dn": 110.0, "rk1": 260.0, "rk2": 200.0, "sign": 260.0, "barr": 300.0, "lamp": 380.0, "bs1": 260.0, "bs2": 260.0}
func setup(s, place):
	S = s
	for k in place:
		var R = place[k]; var B = PackedFloat32Array(); var P = PackedVector3Array(); var W = []; var c = S.TOWN.pro.get(k, 0.0)
		for r in R:
			var q = Basis(Vector3.UP, r[3]).scaled(Vector3.ONE * r[4]); B.append_array([q.x.x, q.y.x, q.z.x, r[0], q.x.y, q.y.y, q.z.y, r[1], q.x.z, q.y.z, q.z.z, r[2]]); P.append(Vector3(r[0], r[1], r[2])); W.append(r[5])
			if c > 0.0 and k != "lamp": S.TOWN.sol.append(["c", r[0], r[2], c * r[4], r[5]])
		K[k] = {"b": B, "p": P, "w": W, "on": [], "parts": [], "far": FAR.get(k, 2000.0), "lv": false}
func take(h: String, me: Mesh, mt: Material):   # one part of a kind; p_: for nearby, q1_ and q2_: lighter leaves
	var lv = 0 if h[0] == "p" else int(h[1]); var k = h.substr(2 if lv == 0 else 3); var mm = MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.mesh = me; mm.instance_count = K[k].w.size(); mm.visible_instance_count = 0
	var mi = MultiMeshInstance3D.new(); mi.multimesh = mm; mi.material_override = mt; mi.custom_aabb = AABB(Vector3(-200, -20, -500), Vector3(800, 160, 1100)); add_child(mi); K[k].parts.append({"m": mm, "n": mi, "lv": lv, "leaf": mt.get_meta("leaf", false)})
	if lv > 0: K[k].lv = true
func who():   # which of them are there now
	for k in K: var W = K[k].w; var P = K[k].p; K[k].on = range(W.size()).filter(func(i): return (W[i] == "" or S._who(W[i]) and not wait.has(W[i])) and not S.in_cove(P[i]))
	key = null
func follow(cam: Camera3D):
	var T = S.OX * cam.global_transform if S.own != "" else cam.global_transform; var o = T.origin; var f = -T.basis.z; var k_ = Vector3i(roundi(o.x / 6.0), roundi(o.y / 6.0), roundi(o.z / 6.0)); var y_ = roundi(atan2(f.x, f.z) / 0.3)
	if key == [k_, y_]: return
	key = [k_, y_]; var fl = Vector2(f.x, f.z); var down = fl.length() < 0.35; fl = fl.normalized(); var hc = cos(minf(deg_to_rad(cam.fov) * 0.9 + 0.45, 1.5)) if cam.keep_aspect == Camera3D.KEEP_WIDTH else 0.05
	hc = minf(hc, 0.05)
	for k in K:
		var q = K[k]; var L = [PackedInt32Array(), PackedInt32Array(), PackedInt32Array()]; var P = q.p; var far = q.far
		for i in q.on:
			var d = P[i] - o; var l = d.length()
			if l > far: continue
			if l > 16.0 and not down and (d.x * fl.x + d.z * fl.y) < Vector2(d.x, d.z).length() * hc - 9.0: continue
			L[0 if l < 34.0 else 1 if l < 95.0 else 2].append(i)
		var A = L[0] + L[1] + L[2]
		for p in q.parts: _fill(p, q.b, A if not q.lv or not p.leaf else L[p.lv])
func _fill(p, b, L):
	var o = PackedFloat32Array(); for i in L: o.append_array(b.slice(i * 12, i * 12 + 12))
	p.n.visible = L.size() > 0; if L.is_empty(): return
	o.resize(p.m.instance_count * 12); p.m.buffer = o; p.m.visible_instance_count = L.size()
