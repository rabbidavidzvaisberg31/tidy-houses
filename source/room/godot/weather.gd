extends Node3D
## Weather: how cloudy it is, what lies on the ground and what is falling. Every outdoor surface reads the same few numbers.
const COV = preload("res://cover.gd")
var M; var cl = 0.0; var fall = 0; var amt = 0.0; var wet = 0.0; var snow = 0.0; var ice = 0.0; var mist = 0.0; var dark = 0.0; var wind = 0.0
var pave = 1.0; var veh = 1.0; var aut = 0.0; var bare = 0.0; var tint = Vector3.ONE; var sand = 0.0; var bolt = 0.0; var aur = 0.0; var ft = 0.0; var wait = 8.0; var drops = null; var mt: ShaderMaterial; var near = null
func setup(m): M = m
func set_to(d):
	cl = float(d.get("cl", 0)); fall = int(d.get("fall", 0)); amt = float(d.get("amt", 0)); wet = float(d.get("wet", 0)); snow = float(d.get("snow", 0)); ice = float(d.get("ice", 0)); mist = float(d.get("mist", 0)); dark = float(d.get("dark", 0)); wind = float(d.get("wind", 0.2))
	pave = float(d.get("pave", 1)); veh = float(d.get("veh", 1)); aut = float(d.get("aut", 0)); bare = float(d.get("bare", 0)); sand = float(d.get("sand", 0)); bolt = float(d.get("bolt", 0)); aur = float(d.get("aur", 0)) * (1.0 - smoothstep(0.35, 0.8, cl)); RenderingServer.global_shader_parameter_set("d_au", aur); var q = d.get("tint", [1, 1, 1]); tint = Vector3(q[0], q[1], q[2]); wait = 5.0
	RenderingServer.global_shader_parameter_set("d_ws", Vector4(pave, veh, aut, bare)); RenderingServer.global_shader_parameter_set("d_wt", Vector4(tint.x, tint.y, tint.z, sand))
	hall = false; RenderingServer.global_shader_parameter_set("d_wx", Vector4(snow, wet, ice, mist)); RenderingServer.global_shader_parameter_set("d_cl", cl)
	if fall and not drops: _make()
	if drops: mt.set_shader_parameter("md", fall); mt.set_shader_parameter("snow", fall >= 2); mt.set_shader_parameter("amt", amt); mt.set_shader_parameter("wind", Vector3(wind, 0, wind * 0.6) * (0.5 if fall >= 2 else 1.6)); drops.visible = fall > 0
func lights() -> bool: return aur > 0.0 and M.strt != null and M.strt.nt > 0.3 or aur > 0.0 and M.hood != null and M.hood.nt > 0.3   # northern lights drift slowly
func sun() -> float: return 1.0 - 0.98 * smoothstep(0.25, 1.0, cl)
func shade() -> Vector3: return tint * Vector3.ONE.lerp(Vector3(0.70, 0.76, 0.86) * (1.0 - 0.45 * dark) * (1.0 + 0.18 * snow), cl)   # daylight that finds its way indoors
func open_sky() -> Vector3: return tint * Vector3.ONE.lerp(Vector3(1.85, 1.52, 1.22) * (1.0 - 0.45 * dark), cl)
func _make():
	var n = 600 if M.lite else 1700; var P = PackedVector3Array(); var U = PackedVector2Array(); var V = PackedVector2Array(); var I = PackedInt32Array(); var r = RandomNumberGenerator.new(); r.seed = 3
	for i in n:
		var p = Vector3(r.randf(), r.randf(), r.randf()); var k = Vector2(float(i) / n, r.randf())
		for c in [Vector2(0, 0), Vector2(1, 0), Vector2(1, 1), Vector2(0, 1)]: P.append(p); U.append(c); V.append(k)
		var b = i * 4; I.append_array([b, b + 1, b + 2, b, b + 2, b + 3])
	var a = []; a.resize(Mesh.ARRAY_MAX); a[Mesh.ARRAY_VERTEX] = P; a[Mesh.ARRAY_TEX_UV] = U; a[Mesh.ARRAY_TEX_UV2] = V; a[Mesh.ARRAY_INDEX] = I
	var me = ArrayMesh.new(); me.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a); mt = ShaderMaterial.new(); mt.shader = load("res://fall.gdshader"); mt.render_priority = 9
	drops = MeshInstance3D.new(); drops.mesh = me; drops.material_override = mt; drops.extra_cull_margin = 9999; drops.layers = 1; add_child(drops); near = null
var hall = false
func _boxes(id):
	var A = PackedVector4Array(); var B = PackedVector2Array()
	var L = COV.C.get(str(id).get_slice("~", 0), []).filter(func(q): return q[5] > 0.3); L.sort_custom(func(p, q): return p[5] > q[5])
	for q in L:   # highest first; a room that lies under one already in the list is dry anyway
		var in_ = false
		for k in A.size(): if A[k].x - 0.15 <= q[0] and A[k].y - 0.15 <= q[1] and A[k].z + 0.15 >= q[2] and A[k].w + 0.15 >= q[3]: in_ = true; break
		if not in_ and A.size() < 48: A.append(Vector4(q[0], q[1], q[2], q[3])); B.append(Vector2(q[4], q[5]))
	if str(id) == "show" and M.strt: A.append(Vector4(-20.7, -M.strt.deep - 1.0, 20.7, 3.0)); B.append(Vector2(-0.1, 6.5))
	mt.set_shader_parameter("bn", A.size()); A.resize(48); B.resize(48); mt.set_shader_parameter("bx", A); mt.set_shader_parameter("by", B)
func follow(p: Vector3, seen: bool) -> bool:   # once a frame; says whether something is falling in sight
	if M.strt:   # inside the showroom it is dry, and the air is clear
		var o = M.strt.sl(p); var h_ = absf(o.x) < 20.7 and o.z < 0.3 and o.z > -M.strt.deep - 1.0 and o.y < 6.5
		if h_ != hall: hall = h_; RenderingServer.global_shader_parameter_set("d_wx", Vector4(snow, wet, ice, 0.0 if hall else mist))
	if not drops: return false
	drops.visible = fall > 0 and seen
	if not drops.visible: return false
	var inn = not M.strt and M.vm != "ext" and M.RM.size() and M.RM[M.cur].out == null; mt.set_shader_parameter("fw", 10.0 if inn else 4.5); mt.set_shader_parameter("rg", 1.9 if inn else 1.0)
	if M.strt:   # the house you stand closest to keeps you dry on its porch
		var h = null; var bd = 26.0
		if hall: h = M.strt.show_h
		else: for q in M.strt.H: var d = Vector2(q.x - p.x, q.z - p.z).length() - (maxf(0.0, float(q.lot.bb[1]) - 12.0) if q.has("lot") else 0.0); if d < bd: bd = d; h = q
		var k = h.id if h else ""
		if k != near: near = k; _boxes(k); if h: mt.set_shader_parameter("hw", Projection(Transform3D(Basis(Vector3.UP, h.a), Vector3(h.x, h.y, h.z)).affine_inverse())); mt.set_shader_parameter("gy", 0.0)
	elif near == null: near = M.HN; _boxes(near); mt.set_shader_parameter("gy", float(M.R.get("gy", -0.45)))
	return true
static func dry(id, p: Vector3) -> bool:   # is this spot, in the house's own frame, under a roof
	for q in COV.C.get(str(id).get_slice("~", 0), []): if p.x > q[0] and p.x < q[2] and p.z > q[1] and p.z < q[3] and p.y > q[4] - 0.2 and p.y < q[5]: return true
	return false
func covers(m):   # for the house's own porches and decks
	var A = PackedVector4Array(); var B = PackedFloat32Array()
	for q in COV.C.get(M.HN, []): if q[6] == 1 and A.size() < 12: A.append(Vector4(q[0], q[1], q[2], q[3])); B.append(q[5])
	m.wcn = A.size(); A.resize(12); B.resize(12); m.wcb = A; m.wch = B; var b = 1 << M.RM.size()
	for i in M.RM.size(): if M.RM[i].out != null: b |= 1 << i
	m.wom = M.bits(b); return m

var ex = Vector3.ONE   # how bright the picture is now
func _process(dt): flash(dt)
func flash(dt: float) -> bool:   # far lightning: one soft glow now and then, never a flicker; the thunder follows
	if bolt <= 0.0 and ft <= 0.0: return false
	if ft > 0.0:
		ft -= dt; var k = clampf(ft / 1.1, 0.0, 1.0); k = smoothstep(0.0, 0.75, k) * (1.0 - smoothstep(0.82, 1.0, k)); RenderingServer.global_shader_parameter_set("d_out", ex * (1.0 + 0.55 * k)); return true
	wait -= dt
	if wait < 0.0: wait = randf_range(14.0, 34.0); ft = 1.1; M.emit("bolt", {"t": randf_range(0.9, 4.0)})
	return false
