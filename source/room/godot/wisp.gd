extends MeshInstance3D   # where a player's figure would be seen (in a mirror, on a motorcycle): wisps of cloud in the shape of a person
var stand = null; var sit = null; var mt = null; var t = 0.0
static func puffs() -> ImageTexture:   # four soft tufts side by side; r = how bright, a = how thick
	var im = Image.create(256, 64, false, Image.FORMAT_RGBA8); var rn = RandomNumberGenerator.new(); rn.seed = 5
	for k in 4:
		var B = []
		for i in 9: var a = rn.randf() * TAU; var r = rn.randf_range(0.0, 0.40); B.append(Vector3(cos(a) * r, sin(a) * r, rn.randf_range(0.26, 0.50)))
		for y in 64:
			for x in 64:
				var p = Vector2(x - 31.5, y - 31.5) / 31.5; var s = 0.0; var h = 0.0
				for b in B: var q = maxf(0.0, 1.0 - (p - Vector2(b.x, b.y)).length_squared() / (b.z * b.z)); s += q * q; h = maxf(h, q * (0.75 - 0.25 * (p.y - b.y) / b.z))
				var e = clampf(1.0 - p.length(), 0.0, 1.0); im.set_pixel(k * 64 + x, y, Color(clampf(0.35 + h * 0.8, 0.0, 1.0), 1, 1, (1.0 - exp(-s * 1.1)) * smoothstep(0.0, 0.35, e)))
	return ImageTexture.create_from_image(im)
static func body(L) -> ArrayMesh:   # L: [from, to, size at from, size at to, how many, thickness]
	var P = PackedVector3Array(); var U = PackedVector2Array(); var V = PackedVector2Array(); var C = PackedColorArray(); var I = PackedInt32Array(); var rn = RandomNumberGenerator.new(); rn.seed = 11
	for l in L:
		for i in l[4]:
			var f = (i + 0.5) / l[4]; var s = lerpf(l[2], l[3], f); var c = l[0].lerp(l[1], f) + Vector3(rn.randf_range(-1, 1), rn.randf_range(-1, 1), rn.randf_range(-1, 1)) * s * 0.22; var u = Vector2(s, rn.randf()); var n = P.size()
			for q in [Vector2(0, 0), Vector2(1, 0), Vector2(1, 1), Vector2(0, 1)]: P.append(c); U.append(q); V.append(u); C.append(Color(1, 1, 1, l[5]))
			for j in [0, 1, 2, 0, 2, 3]: I.append(n + j)
	var A = []; A.resize(Mesh.ARRAY_MAX); A[Mesh.ARRAY_VERTEX] = P; A[Mesh.ARRAY_TEX_UV] = U; A[Mesh.ARRAY_TEX_UV2] = V; A[Mesh.ARRAY_COLOR] = C; A[Mesh.ARRAY_INDEX] = I
	var m = ArrayMesh.new(); m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, A); m.custom_aabb = AABB(Vector3(-0.8, -0.3, -0.9), Vector3(1.6, 2.3, 1.8)); return m
func setup(M, lay: int):   # the figure stands on 0,0,0 and looks along -z
	var a = 0.34; stand = []; sit = []
	for s in [-1.0, 1.0]:
		var sh = Vector3(s * 0.19, 1.34, 0)
		stand += [[Vector3(s * 0.10, 0.90, 0), Vector3(s * 0.12, 0.10, 0.01), 0.125, 0.085, 9, a], [sh, Vector3(s * 0.27, 1.06, 0.02), 0.095, 0.075, 4, a], [Vector3(s * 0.27, 1.04, 0.01), Vector3(s * 0.27, 0.78, -0.05), 0.07, 0.06, 4, a], [Vector3(s * 0.13, 0.05, -0.06), Vector3(s * 0.16, 0.03, -0.12), 0.09, 0.08, 2, a * 0.7]]
		sit += [[Vector3(s * 0.10, 0.10, -0.02), Vector3(s * 0.13, 0.10, -0.44), 0.125, 0.10, 6, a], [Vector3(s * 0.13, 0.05, -0.47), Vector3(s * 0.13, -0.32, -0.44), 0.095, 0.08, 5, a], [Vector3(s * 0.19, 0.52, 0), Vector3(s * 0.27, 0.28, -0.06), 0.095, 0.075, 4, a], [Vector3(s * 0.27, 0.26, -0.08), Vector3(s * 0.21, 0.20, -0.32), 0.07, 0.06, 4, a]]
	stand += [[Vector3(0, 0.92, 0), Vector3(0, 1.32, 0), 0.17, 0.19, 8, a], [Vector3(-0.15, 1.36, 0), Vector3(0.15, 1.36, 0), 0.10, 0.10, 4, a], [Vector3(0, 1.42, 0), Vector3(0, 1.47, 0), 0.07, 0.07, 2, a], [Vector3(0, 1.55, 0), Vector3(0, 1.62, 0), 0.135, 0.125, 5, a]]
	sit += [[Vector3(0, 0.10, 0), Vector3(0, 0.50, 0), 0.17, 0.19, 8, a], [Vector3(-0.15, 0.54, 0), Vector3(0.15, 0.54, 0), 0.10, 0.10, 4, a], [Vector3(0, 0.60, 0), Vector3(0, 0.65, 0), 0.07, 0.07, 2, a], [Vector3(0, 0.73, 0), Vector3(0, 0.80, 0), 0.135, 0.125, 5, a]]
	stand = body(stand); sit = body(sit); layers = lay; cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; mt = ShaderMaterial.new(); mt.shader = load("res://wisp.gdshader"); mt.render_priority = 6; M._sp(mt); mt.set_shader_parameter("puff", puffs()); material_override = mt; return self
func show_at(p: Vector3, a: float, down: bool, tall: float, dt: float):   # p: feet, or the seat when sitting
	visible = true; t += dt; mesh = sit if down else stand; global_transform = Transform3D(Basis(Vector3.UP, a) * Basis.from_scale(Vector3(1, tall, 1)), p); mt.set_shader_parameter("tt", t)
func lie(p: Vector3, a: float):   # in bed, the head on the pillow
	var f = Vector3(-sin(a), 0, -cos(a)); visible = true; t += 0.016; mesh = stand; global_transform = Transform3D(Basis(f.cross(Vector3.UP), -f, Vector3.DOWN), p + f * 1.58 - Vector3(0, 0.16, 0)); mt.set_shader_parameter("tt", t)
