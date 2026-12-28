extends MultiMeshInstance3D
## Footprints and wheel tracks in the snow (or sand that has blown in). A ring of a few hundred marks in one draw; the oldest give way to new ones.
var S; var n = 0; var N = 420; var last = null; var side = 1.0; var cp = null; var mt: ShaderMaterial
func setup(s):
	S = s; if S.M.lite: N = 260
	var pm = PlaneMesh.new(); pm.size = Vector2(1, 1); var mm = MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.use_custom_data = true; mm.mesh = pm; mm.instance_count = N; mm.visible_instance_count = 0; multimesh = mm
	mt = ShaderMaterial.new(); mt.shader = load("res://prints.gdshader"); mt.render_priority = 1; material_override = mt; extra_cull_margin = 9999.0;
func clear(): n = 0; multimesh.visible_instance_count = 0; last = null; cp = null
func deep() -> bool: return S.M.WX != null and S.M.WX.snow > 0.3
func mark(p: Vector3, dir: Vector2, w: float, l: float, kind: float):   # lying along the ground, whichever way it slopes
	var f = Vector3(dir.x, 0, dir.y); var r = Vector3(-dir.y, 0, dir.x); var h = S.hill(p); var a = S.hill(p + f * 0.2) - S.hill(p - f * 0.2); var b = S.hill(p + r * 0.2) - S.hill(p - r * 0.2)
	if absf(a) > 0.3 or absf(b) > 0.3: return
	f = Vector3(f.x, a / 0.4, f.z); r = Vector3(r.x, b / 0.4, r.z); var i = n % N; n += 1
	multimesh.set_instance_transform(i, Transform3D(Basis(r * w, r.cross(-f).normalized().abs(), -f * l), Vector3(p.x, h + 0.022, p.z))); multimesh.set_instance_custom_data(i, Color(kind, 1.0, 0, 0)); multimesh.visible_instance_count = mini(n, N)
func foot(p: Vector3, y: float):   # a step every so often, left and right in turn
	if not deep() or absf(y - S.hill(p)) > 0.06: last = null; return
	if last == null or last.distance_to(p) > 2.0: last = p; return
	for i in 4:
		var d = Vector2(p.x - last.x, p.z - last.z); if d.length() < 0.62: return
		d = d.normalized(); side = -side; last += Vector3(d.x, 0, d.y) * 0.62; mark(last + Vector3(-d.y, 0, d.x) * 0.095 * side, d, 0.115, 0.29, 0.0)
func roll(p: Vector3, a: float, half: float, wide: float, y: float):   # the back wheels
	if not deep() or absf(y - S.hill(p)) > 0.12: cp = null; return
	if cp == null or cp.distance_to(p) > 3.0: cp = p; return
	var d = Vector2(p.x - cp.x, p.z - cp.z); var l = d.length(); if l < 0.8: return
	var m = (p + cp) * 0.5; d = d / l; for s in ([-1.0, 1.0] if half > 0.0 else [0.0]): mark(m + Vector3(-d.y, 0, d.x) * half * s, d, wide, l * 1.02, 1.0)
	cp = p
