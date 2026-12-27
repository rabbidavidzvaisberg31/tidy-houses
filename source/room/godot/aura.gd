extends Node3D   # the glow round the thing you have picked, seen even through what stands in front of it
var w := MeshInstance3D.new(); var r := MultiMeshInstance3D.new(); var mm := MultiMesh.new(); var on := false
func _init():
	var a = ShaderMaterial.new(); a.shader = load("res://auram.gdshader"); a.render_priority = 100; w.material_override = a
	var b = ShaderMaterial.new(); b.shader = load("res://aura.gdshader"); b.render_priority = 101; r.material_override = b
	mm.transform_format = MultiMesh.TRANSFORM_3D; r.multimesh = mm
	for n in [w, r]: n.cast_shadow = 0; n.visible = false; add_child(n)
func set_layer(l): w.layers = l; r.layers = l
func put(mesh, x: Transform3D, px: float):
	on = mesh != null; w.visible = on; r.visible = on
	if not on: w.mesh = null; mm.mesh = null; return
	if w.mesh != mesh:
		var t = 0
		for i in mesh.get_surface_count(): t += mesh.surface_get_array_index_len(i) / 3
		w.mesh = mesh; mm.instance_count = 0; mm.mesh = mesh; mm.instance_count = 8 if t > 25000 else 16 if t > 8000 else 24
		for i in mm.instance_count: mm.set_instance_transform(i, Transform3D.IDENTITY)
	w.global_transform = x; r.global_transform = x; r.material_override.set_shader_parameter("px", px)
