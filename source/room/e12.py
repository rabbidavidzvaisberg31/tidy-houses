from e1h import sub
sub('web/index.html',[("$('scg').hidden=$('scy').hidden=s;","$('scg').hidden=s;$('scy').hidden=s||mode==='walk';"),
("!['Food','Plants','Wall art'].includes(x.g)","!['Food','Plants','Wall art','Garden','Water','Roof'].includes(x.g)"),
("async function street(){try{","async function street(){try{YDEF=await(await get('yards.json')).json();")])
sub('godot/yard.gd',[('func _shade(e):','''func clear_view(p):   # a tree right in front of the eye steps aside
	var i = root[h].global_transform.affine_inverse() * p
	for u in it:
		var e = it[u]
		if e.h != h or not M.assets.has(e.id): continue
		var a = M.assets[e.id]; e.n.visible = u == sel or a.sp.y < 1.0 or not AABB(a.lo, a.sp).grow(0.7).has_point(e.n.transform.affine_inverse() * i)
func _shade(e):'''),
('func edit(id):\n','func edit(id):\n	for u in it: it[u].n.visible = true\n')])
sub('godot/street.gd',[('		if yd.sel: yd._where()\n','		if yd.sel: yd._where()\n		if yd.h != "": yd.clear_view(cam.position)\n')])
