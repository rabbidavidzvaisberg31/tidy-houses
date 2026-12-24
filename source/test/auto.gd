extends SceneTree
# Plays a version start to finish with synthetic touches: godot --headless --path godot -s ../test/auto.gd -- game=beach rule=relaxed [size=390x844]
class Bridge: 
	var log = {}; var hud = {}; var dbg = {}
	func on(n, s): log[n] = log.get(n, 0) + 1; var d = JSON.parse_string(s); if n == "hud": hud = d
	func sfx(_n, _p): log["sfx"] = log.get("sfx", 0) + 1
var m; var br = Bridge.new(); var a = {}
func _initialize():
	for s in OS.get_cmdline_user_args(): var q = s.split("="); a[q[0]] = q[1]
	var z = a.get("size", "1180x820").split("x"); root.size = Vector2i(int(z[0]), int(z[1])); Engine.time_scale = 6.0; Engine.max_fps = 0
	m = load("res://main.tscn").instantiate(); root.add_child(m); m.js_g = br; run()
func touch(p, down): var e = InputEventScreenTouch.new(); e.index = 0; e.position = p; e.pressed = down; m._input(e)
func move(p, r): var e = InputEventScreenDrag.new(); e.index = 0; e.position = p; e.relative = r; m._input(e)
func wait(t): await create_timer(t).timeout
func run():
	await process_frame; await wait(3.0); m.intro = 0.0; await wait(1.5)
	var t0 = Time.get_ticks_msec(); var moves = 0; var miss = {}; var wrong = 0; var stuck = 0; var last = -1; var solved_early = false
	while Time.get_ticks_msec() - t0 < 50000 and stuck < 40 and not m.finished:
		var d = m._debug(); if d.done == last: stuck += 1
		else: stuck = 0; last = d.done
		var it = d.items.filter(func(i): return i.st == "tray" and int(i.a) == int(d.area) and i.to.size() > 0)
		var src = d.src.filter(func(s): return int(s.a) == int(d.area) and s.n > 0); var ex = []
		for i in m.extras.size(): if not m.extras[i].done and m.extras[i].area == d.area: ex.append([m.extras[i], d.ex[i]])
		if it.size() and not (ex.size() and stuck > 4):
			it.sort_custom(func(x, y): return x.y > y.y); var i = it[stuck % it.size()]; var p = Vector2(i.x, i.y); var q = Vector2(i.to[0], i.to[1] + 34.0)
			if m.rule == "free": # aim at any random spot of any shelf that could hold it
				var o = m.items[i.i]; var ok = m.surfs.filter(func(s): return s.area == m.area and m.can(o, s)); var s = ok[randi() % ok.size()]; q = m.proj(Vector3(s.x + randf_range(-0.5, 0.5) * s.w, s.y + (o.h * 0.5 if not o.hang else -o.h * 0.4), s.z)) + Vector2(0, 34)
			touch(p, true); await process_frame; move(p + Vector2(20, -20), Vector2(20, -20)); await wait(0.1); move(q, q - p); await wait(0.25); touch(q, false); moves += 1; await wait(0.45)
			if m.items[i.i].state != "placed": miss[i.k] = miss.get(i.k, 0) + 1
			elif m.rule == "puzzle" and m.items[i.i].surf.id != m.items[i.i].want: wrong += 1
		elif src.size(): var p = Vector2(src[0].x, src[0].y); touch(p, true); await process_frame; touch(p, false); await wait(1.3)
		elif ex.size():
			var x = ex[0][0]; var p = Vector2(ex[0][1].x, ex[0][1].y); touch(p, true); await process_frame
			if x.t == "dirt": for k in 40: move(p + Vector2(12 if k % 2 else -12, 0), Vector2(24, 0))
			elif x.t == "jar": await wait(3.2)
			touch(p, false); await wait(0.3)
		elif m.items.any(func(i): return i.state != "placed" and i.area != m.area) or m.extras.any(func(x): return not x.done and x.area != m.area): m.set_area(1 - m.area); await wait(1.2)
		elif m.rule == "free": m.finish()
		elif m.rule == "puzzle":  # drag items into the written solution to test swapping
			var did = false; var P = m.Puzzles[m.game]
			for ar in 2: for id in P[ar].set:
				var cur = m._in(id); var l = P[ar].set[id]
				for k in l.size():
					if did or m._is(cur[k], l[k]): continue
					for j in range(k + 1, l.size()): if m._is(cur[j], l[k]) and not did:
						did = true
						if m.area != ar: m.set_area(ar); await wait(1.2)
						var s = m.surf(id); var c = m.item_rect(cur[j]).get_center(); var tg = m.proj(m.rest_pos(cur[j], s, k) + Vector3(0, minf(cur[j].h, 0.5) * 0.5 if not cur[j].hang else -minf(cur[j].h, 0.6) * 0.5, 0)) + Vector2(0, 34)
						touch(c, true); await process_frame; move(c + Vector2(15, 0), Vector2(15, 0)); await wait(0.1); move(tg, tg - c); await wait(0.25); touch(tg, false); moves += 1; await wait(0.6)
			if not did: await wait(0.5)
		else: await wait(0.3)
	await wait(5.5); var ov = 0
	for x in m.items: for y in m.items: if x != y and x.state == "placed" and y.state == "placed" and x.surf.id == y.surf.id and x.surf.id != "hamper" and absf(x.home.z - y.home.z) < 0.05 and absf(x.home.x - y.home.x) < (x.w * x.hscale + y.w * y.hscale) * (0.44 if not x.hang else 0.1): ov += 1
	print(JSON.stringify({"g": m.game, "r": m.rule, "sz": a.get("size", "ipad"), "done": m.done_n, "total": m.total, "moves": moves, "miss": miss, "wrongshelf": wrong, "fin": int(m.outro), "overlap": ov, "rules": m.rules.map(func(r): return int(r.ok)), "ex": m.extras.filter(func(x): return not x.done).map(func(x): return "%s a%d %s v%.2f pick:%s" % [x.t, x.area, x.node.position, x.get("v", 0), str(m.pick(m.proj(x.node.position)) != null)]), "area": m.area, "stuck": stuck, "tray": m.items.filter(func(i): return i.state == "tray" and i.area == m.area).map(func(i): return "%s h%.2f %s" % [i.kind, i.h, i.node.position]), "sec": (Time.get_ticks_msec() - t0) / 1000, "left": m.items.filter(func(i): return i.state != "placed").size()}))
	quit()
