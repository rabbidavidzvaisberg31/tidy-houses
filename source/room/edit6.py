import re
f='godot/main.gd';s=open(f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
# --- rooms at any height, stairs between them
r('''"wn": [], "out": q.get("out")});''','''"wn": [], "wells": [], "out": q.get("out")});''')
r('''[int(q.wa), q.p, q.q, q.h, int(q.b), int(q.get("way", 0))]''','''[int(q.wa), q.p, q.q, q.h + RM[int(q.a)].lo.y, int(q.b), int(q.get("way", 0))]''')
r('''[int(q.wb), q.p, q.q, q.h, int(q.a), int(q.get("way", 0))]''','''[int(q.wb), q.p, q.q, q.h + RM[int(q.a)].lo.y, int(q.a), int(q.get("way", 0))]''')
r('''	for q in R.get("win", []):   # windows that look''','''	stairs = R.get("stairs", [])   # a below, b above; ax 0 along x, 1 along z; s the way up
	for q in stairs:
		q.a = int(q.a); q.b = int(q.b); q.y0 = RM[q.a].lo.y; q.y1 = RM[q.b].lo.y; q.n = int(q.n); var w = q.well; RM[q.a].wells.append([w[0], w[1], w[2], w[3], RM[q.a].hi.y, q.b]); RM[q.b].wells.append([w[0], w[1], w[2], w[3], RM[q.b].lo.y, q.a])
	for q in R.get("win", []):   # windows that look''')
r('''RM[a].wn.append([w, q[2], q[3], q[5], i, 0, at, q[4]]); RM[i].wn.append([w, q[2], q[3], q[5], a, 0, at, q[4]])''','''var fy = RM[a].lo.y; RM[a].wn.append([w, q[2], q[3], q[5] + fy, i, 0, at, q[4] + fy]); RM[i].wn.append([w, q[2], q[3], q[5] + fy, a, 0, at, q[4] + fy])''')
r('''if RM[i].out == null or (at -''','''if RM[i].out == null or absf(RM[i].lo.y - RM[a].lo.y) > 0.6 or (at -''')
r("a.resize(12)","a.resize(18)");r("amb.resize(12)","amb.resize(18)")
r('''"gdim": Vector3(g[0], g[1], g[2])}''','''"gdim": Vector3(g[0], g[1], g[2]), "acol": int(R.atlas[0]) / 512}''')
r('''"m": p.m, "n": mi}; SH.append(e)''','''"m": p.m, "n": mi, "top": p.get("top", HB.end.y)}; SH.append(e)''')
r('''km.set_shader_parameter("u0", R.u0)''','''km.set_shader_parameter("u0", R.u0); km.set_shader_parameter("gk", int(R.get("ground", 0))); var gr = R.get("lot", [0.5, 3.0, 9.6, 8.0]); km.set_shader_parameter("lot", Vector4(gr[0], gr[1], gr[2], gr[3])); km.set_shader_parameter("gy", R.get("gy", -0.45))''')
r('''emit("roomready", {"rooms": R.rooms, "doors": R.doors})''','''emit("roomready", {"rooms": R.rooms, "doors": R.doors, "stairs": stairs})''')
r('''func _down(p: Vector3, skip):
	var h = _hit(p, Vector3.DOWN, skip, p.y + 0.01, false); return h if h != null else {"u": 0, "p": Vector3(p.x, 0, p.z), "n": Vector3.UP}
''','''func _tread(q, p) -> Variant:   # how high the stairs are here, or nothing
	if p.x < q.x0 or p.x > q.x1 or p.z < q.z0 or p.z > q.z1: return null
	var t = (p.x - q.x0) / (q.x1 - q.x0) if int(q.ax) == 0 else (p.z - q.z0) / (q.z1 - q.z0); return t if q.s > 0 else 1.0 - t
func _step_y(q, k) -> float: return q.y0 + (q.y1 - q.y0) * (k + 1.0) / (q.n + 1.0)
func _ground(p: Vector3) -> float:   # the floor or stair under a spot
	var y = -1e6
	for q in RM: if q.lo.y <= p.y + 0.06 and q.lo.y > y and p.x > q.lo.x - 0.2 and p.x < q.hi.x + 0.2 and p.z > q.lo.z - 0.2 and p.z < q.hi.z + 0.2: y = q.lo.y
	for q in stairs:
		var t = _tread(q, p)
		if t != null: var ty = _step_y(q, mini(int(t * q.n), q.n - 1)); if ty <= p.y + 0.06 and ty > y: y = ty
	return y if y > -1e5 else RM[cur].lo.y
func _base(i, p) -> float:   # the same, within one room
	var y = RM[i].lo.y
	for q in stairs:
		if q.a != i: continue
		var t = _tread(q, p); if t != null: y = maxf(y, _step_y(q, mini(int(t * q.n), q.n - 1)))
	return y
func _down(p: Vector3, skip):
	var g = _ground(p); var h = _hit(p, Vector3.DOWN, skip, p.y - g + 0.01, false); return h if h != null else {"u": 0, "p": Vector3(p.x, g, p.z), "n": Vector3.UP}
''')
r('''		var q = Vector2(maxf(maxf(RM[i].lo.x - p.x, p.x - RM[i].hi.x), 0.0), maxf(maxf(RM[i].lo.z - p.z, p.z - RM[i].hi.z), 0.0)).length()''','''		var q = Vector3(maxf(maxf(RM[i].lo.x - p.x, p.x - RM[i].hi.x), 0.0), maxf(maxf(RM[i].lo.y - 0.1 - p.y, p.y - RM[i].hi.y - 0.1), 0.0) if tall else 0.0, maxf(maxf(RM[i].lo.z - p.z, p.z - RM[i].hi.z), 0.0)).length()''')
r('''	if w == 4: for q in R.sky:''','''	if w > 3: for q in RM[i].wells: if absf(p.y - q[4]) < 0.1 and p.x > q[0] and p.x < q[1] and p.z > q[2] and p.z < q[3]: return true
	if w == 4: for q in R.sky:''')
r('''"p": Vector3(RM[cur].lo.x + RM[cur].hi.x, 0, RM[cur].lo.z + RM[cur].hi.z) * 0.5,''','''"p": Vector3((RM[cur].lo.x + RM[cur].hi.x) * 0.5, RM[cur].lo.y, (RM[cur].lo.z + RM[cur].hi.z) * 0.5),''')
r('''[5, Vector3(0, 1, 0), 0.0]]:''','''[5, Vector3(0, 1, 0), l.y]]:''')
r('''p.y > -0.01 and p.y < h.y + 0.01 and (pin >= 0 or not (R.doors.size() and _hole(i, w[0], p)))''','''p.y > l.y - 0.01 and p.y < h.y + 0.01 and ((pin >= 0 and w[0] < 5) or not (R.doors.size() and _hole(i, w[0], p)))''')
r('''	if res.has("miss") and (RM[cur].out''','''	for q in stairs:
		if (st[q.a] != 1 and q.a != pin) or (pin >= 0 and q.a != pin) or d.y > -0.001: continue
		for k in q.n:
			var y = _step_y(q, k); var t = (y - o.y) / d.y; var p = o + d * t; var f = _tread(q, p) if t > 0.0 and t < best else null
			if f != null and int(f * q.n) == k: best = t; res = {"w": 5, "p": p, "t": t, "n": Vector3.UP, "r": q.a}
	if res.has("miss") and (RM[cur].out''')
r('''		var t = minf(-o.y / d.y, 14.0) if d.y < -0.02 else 14.0; var p = o + d * t; var l = RM[cur].lo; var h = RM[cur].hi; res.p = Vector3(clampf(p.x, l.x, h.x), 0, clampf(p.z, l.z, h.z))''','''		var l = RM[cur].lo; var h = RM[cur].hi; var t = clampf((l.y - o.y) / d.y, 0.0, 14.0) if d.y < -0.02 else 14.0; var p = o + d * t; res.p = Vector3(clampf(p.x, l.x, h.x), l.y, clampf(p.z, l.z, h.z))''')
r('''	p.y = clampf(p.y, 0.0, maxf(0.0, h.y - e.end.y)); return p
''','''	if it.k == "f": for q in RM[it.r].wells:   # not over the stairwell
		if q[4] > l.y + 0.1 or p.x + e.position.x > q[1] or p.x + e.end.x < q[0] or p.z + e.position.z > q[3] or p.z + e.end.z < q[2]: continue
		var c = [[q[0] - e.end.x - 0.05, 0], [q[1] - e.position.x + 0.05, 0], [q[2] - e.end.z - 0.05, 2], [q[3] - e.position.z + 0.05, 2]].filter(func(v): return v[0] + e.position[v[1]] >= l[v[1]] and v[0] + e.end[v[1]] <= h[v[1]])
		if c.size(): c.sort_custom(func(a, b): return absf(a[0] - p[a[1]]) < absf(b[0] - p[b[1]])); p[c[0][1]] = c[0][0]
	p.y = clampf(p.y, l.y, maxf(l.y, h.y - e.end.y)); return p
''')
r('''	if it.k == "c" and RM[it.r].out != null:''','''	if it.k == "c" and not _side(it.r, 4):''')
r('''_hit(Vector3(p.x, 1.9, p.z), Vector3.UP, skip, 1.2, false)''','''_hit(Vector3(p.x, rl.y + 1.9, p.z), Vector3.UP, skip, 1.2, false)''')
r('''		else: p.y = -ext(it).position.y
		it.n.position = p; return''','''		else: p.y = rl.y - ext(it).position.y
		it.n.position = p; return''')
r('''0.4 if w.w == 5 else 2.3''','''rl.y + (0.4 if w.w == 5 else 2.3)''')
r('''a.p.y > 0.2 and _holds''','''a.p.y > rl.y + 0.2 and _holds''')
r('''			else: p.y = 0.0
''','''			else: p.y = _base(it.r, p)
''')
r('''if y < 1.6 and a.u''','''if y < rl.y + 1.6 and a.u''')
r('''	if on == 0: p.y = 0.0
''','''	if on == 0: p.y = _base(it.r, p)
''')
r('''_down(Vector3(p.x, 0.06, p.z), skip)''','''_down(Vector3(p.x, p.y + 0.06, p.z), skip)''')
r('''p.y = clampf(p.y, -e.position.y, maxf(-e.position.y, h.y - e.end.y))''','''p.y = clampf(p.y, l.y - e.position.y, maxf(l.y - e.position.y, h.y - e.end.y))''')
r('''elif it.k == "c" and RM[it.r].out == null: p =''','''elif it.k == "c" and _side(it.r, 4): p =''')
r('''minf(lo.x, hi.x), maxf(lo.x, hi.x)), 0, clampf''','''minf(lo.x, hi.x), maxf(lo.x, hi.x)), RM[rr].lo.y, clampf''')
r('''Vector3(c.x + cos(a) * r, 0.0, c.z + sin(a) * r)''','''Vector3(c.x + cos(a) * r, c.y, c.z + sin(a) * r)''')
r('''it.p = top if ys[2] > 0.01 else 0;''','''it.p = top if ys[2] > c.y + 0.01 else 0;''')
r('''clampf(gt.y, 0.3, 2.0)''','''clampf(gt.y, RM[cur].lo.y + 0.3, RM[cur].lo.y + 2.0)''')
r('''it.n.position = Vector3(m, 0, q.at + s) if al else Vector3(q.at + s, 0, m)''','''it.n.position = Vector3(m, RM[it.r].lo.y, q.at + s) if al else Vector3(q.at + s, RM[it.r].lo.y, m)''')
r('''(p.z if al else p.x) - q.at).length() < 0.1: return q''','''(p.z if al else p.x) - q.at).length() < 0.1 and absf(p.y - RM[int(q.a)].lo.y) < 0.6: return q''')
r('''var c = Vector3(m, q.h * 0.5, q.at) if al else Vector3(q.at, q.h * 0.5, m)''','''var qy = RM[int(q.a)].lo.y + q.h * 0.5; var c = Vector3(m, qy, q.at) if al else Vector3(q.at, qy, m)
			if st[int(q.a)] != 1 and st[int(q.b)] != 1: continue''')
r('''Vector2(p.x - gt.x, p.z - gt.z).length()
		if d''','''Vector2(p.x - gt.x, p.z - gt.z).length() + absf(p.y + 1.55 - gt.y)
		if d''')
r('''goal = Vector3(w.p.x, 0, w.p.z)''','''goal = w.p''')
r('''gt.y = 0.95; gd''','''gt.y = q.lo.y + 0.95; gd''')
r('''gt.y = 1.55; gy = RM[i].yaw''','''gt.y = RM[i].lo.y + 1.55; gy = RM[i].yaw''')
r('''clampf(gt.x, RM[i].lo.x + 0.3, RM[i].hi.x - 0.3), 1.55,''','''clampf(gt.x, RM[i].lo.x + 0.3, RM[i].hi.x - 0.3), RM[i].lo.y + 1.55,''')
r('''c.lo.x + 0.4, c.hi.x - 0.4), 1.55,''','''c.lo.x + 0.4, c.hi.x - 0.4), c.lo.y + 1.55,''')
r('''gt = HB.get_center(); gt.y = 0.5;''','''var HB = _story(); gt = HB.get_center(); gt.y = HB.position.y + 0.5;''')
r('''func _over(on):''','''func _story() -> AABB:   # the floor you are on
	var b = AABB(RM[cur].lo, RM[cur].hi - RM[cur].lo)
	for q in RM: if absf(q.lo.y - RM[cur].lo.y) < 0.6: b = b.merge(AABB(q.lo, q.hi - q.lo))
	return b
func _over(on):''')
i=s.index("func _free(p) -> bool:");j=s.index("func _stroll(dt):")
s=s[:i]+'''func _foot(p) -> Variant:   # the floor to stand on here, no more than a step up or down: rooms, the doorways between them, and stairs
	var y = p.y - 1.55; var c = []; var on = []
	for q in stairs:
		var g = 0.2 if int(q.ax) == 0 else 0.0; var f = 0.2 - g; var t = _tread(q, p)
		if t == null: continue
		on.append(q.a)
		if p.z > q.z0 + g and p.z < q.z1 - g and p.x > q.x0 + f and p.x < q.x1 - f: c.append(lerpf(q.y0, q.y1, t))
	for i in RM.size():
		var q = RM[i]
		if i in on or p.x < q.lo.x + 0.25 or p.x > q.hi.x - 0.25 or p.z < q.lo.z + 0.25 or p.z > q.hi.z - 0.25: continue
		if q.wells.any(func(w): return w[4] < q.lo.y + 0.1 and p.x > w[0] - 0.15 and p.x < w[1] + 0.15 and p.z > w[2] - 0.05 and p.z < w[3] + 0.05): continue
		c.append(q.lo.y)
	for q in R.doors:
		var al = p.x if int(q.wa) in [0, 2] else p.z; var ac = p.z if int(q.wa) in [0, 2] else p.x
		if al > q.p + 0.2 and al < q.q - 0.2 and absf(ac - q.at) < 0.4: c.append(RM[int(q.a)].lo.y)
	var b = null
	for v in c: if absf(v - y) < 0.42 and (b == null or absf(v - y) < absf(b - y)): b = v
	return b
func _step(p, v):
	for a in [v, Vector3(v.x, 0, 0), Vector3(0, 0, v.z)]:
		if a.length() < 0.0001: continue
		var f = _foot(p + a); if f != null: var o = p + a; o.y = f + 1.55; return o
	return p
'''+s[j:]
r('''return {"r": cur, "x"''','''return {"r": cur, "y": tgt.y, "x"''')
r('''clampf(cam.position.y, 0.12, 6.5 if RM.size() == 1 else 32.0)''','''clampf(cam.position.y, RM[cur].lo.y + 0.12, 6.5 if RM.size() == 1 else RM[cur].lo.y + 32.0)''')
r('''if tgt.x > RM[i].lo.x and tgt.x < RM[i].hi.x and''','''if (not tall or (tgt.y > RM[i].lo.y - 0.1 and tgt.y < RM[i].hi.y + 0.1)) and tgt.x > RM[i].lo.x and tgt.x < RM[i].hi.x and''')
r('''sky.position = Vector3(cam.position.x, 0, cam.position.z) * 0.85''','''sky.position = Vector3(cam.position.x, 0, cam.position.z) * 0.85''')
r('''for c in [[q[1], 0.0], [q[2], 0.0],''','''for c in [[q[1], RM[i].lo.y], [q[2], RM[i].lo.y],''')
r('''		if z.size.x > 0.004 and z.size.y > 0.004 and path.size() < 6: _thru(q[4], z, path + [q[4]], out)
''','''		if z.size.x > 0.004 and z.size.y > 0.004 and path.size() < 6: _thru(q[4], z, path + [q[4]], out)
	for q in RM[i].wells:   # up or down the stairs
		if q[5] in path or path.size() > 5: continue
		var lo = Vector2(9, 9); var hi = -lo; var behind = 0
		for c in [[q[0], q[2]], [q[1], q[2]], [q[0], q[3]], [q[1], q[3]]]:
			var v = T * Vector4(c[0], q[4], c[1], 1)
			if v.w < 0.02: behind += 1; continue
			var p = Vector2(v.x, v.y) / v.w; lo = lo.min(p); hi = hi.max(p)
		if behind == 4: continue
		if behind: lo = rect.position; hi = rect.end
		var z = Rect2(lo, hi - lo).intersection(rect)
		if z.size.x > 0.004 and z.size.y > 0.004: _thru(q[5], z, path + [q[5]], out)
''')
r('''c.z < q0.hi.z and c.y < q0.hi.y;''','''c.z < q0.hi.z and c.y < q0.hi.y and c.y > q0.lo.y;''')
r('''	if n > 1 and vm != "over":''','''	if tall and vm == "over": for i in n: now[i] = int(absf(RM[i].lo.y - q0.lo.y) < 0.6)
	if n > 1 and vm != "over":''')
r('''				if RM[i].out != null and not (RM''','''				if absf(RM[i].lo.y - q0.lo.y) > 0.6: now[i] = int(q0.wells.any(func(q): return q[5] == i) and (c.y < q0.hi.y if RM[i].lo.y > q0.lo.y else true)); continue   # other floors, unless the stairs lead there
				if RM[i].out != null and not (RM''')
r('''e.n.visible = c.y > HB.end.y; continue''','''e.n.visible = c.y > e.top and absf(RM[e.r].lo.y - q0.lo.y) < 0.6; continue''')
r('''c.y = 1.2; var one = RM.size() == 1; var far = 20.0 if one else 32.0''','''if not tall: c.y = 1.2
	var one = RM.size() == 1; var far = 20.0 if one else 44.0 if tall else 32.0''')
r('''		for q in RM[it.r].dr: amb[q[4]] += c * 0.16
''','''		for q in RM[it.r].dr: amb[q[4]] += c * 0.16
		for q in RM[it.r].wells: amb[q[5]] += c * 0.3
''')
r('''var R = {}; var RM = [];''','''var stairs = []; var tall = false; var R = {}; var RM = [];''')
r('''	stairs = R.get("stairs", [])   # a below''','''	tall = HB.position.y < -0.6 or RM.any(func(q): return q.lo.y > 0.6)
	stairs = R.get("stairs", [])   # a below''')
r('''"p": 0, "wl": -1, "on"''','''"p": 0, "wl": -1, "on"''')
open(f,'w').write(s)
f='godot/common.gdshaderinc';s=open(f).read()
for k in('rlo','rsz','rc0','rla'):r(f'{k}[12]',f'{k}[18]')
r('vec3 q=max(max(rlo[i]-p,p-rlo[i]-rsz[i]),vec3(0.0)); float e=dot(q.xz,q.xz);','vec3 q=max(max(rlo[i]-p,p-rlo[i]-rsz[i])-vec3(0.0,0.1,0.0),vec3(0.0)); float e=dot(q,q);')
r('uniform int rfix=-1;','uniform int rfix=-1; uniform int acol=1;')
r('+vec2(0.0,320.0*float(rm)))/vec2(512.0,320.0*float(rn))','+vec2(512.0*float(rm%acol),320.0*float(rm/acol)))/vec2(512.0*float(acol),320.0*float((rn+acol-1)/acol))')
open(f,'w').write(s)
f='godot/sky.gdshader';s=open(f).read()
r('uniform bool ins=false;','uniform bool ins=false; uniform int gk=0; uniform vec4 lot=vec4(0.5,3.0,9.6,8.0); uniform float gy=-0.45;')
r('((-0.45-o.y)/e.y); vec2 r=max(abs(q-vec2(0.5,3.0))-vec2(9.6,8.0),vec2(0.0));','((gy-o.y)/e.y); vec2 r=max(abs(q-lot.xy)-lot.zw,vec2(0.0));')
r('c=mix(c,sa,1.0-smoothstep(3.0,3.7,dd)); }','if(gk==0) c=mix(c,sa,1.0-smoothstep(3.0,3.7,dd)); else if(o.y>gy){ float bl=mix(ns(q*vec2(46.0,52.0)),0.5,far2); vec3 gs=mix(vec3(0.115,0.185,0.045),vec3(0.21,0.29,0.08),g*0.75+bl*0.35)*(0.72+0.45*bl); gs=mix(gs,vec3(0.17,0.24,0.10),far2*0.6); c=mix(c,gs*1.5,1.0-smoothstep(14.0,26.0,length(q-lot.xy)-6.0)); } }')
open(f,'w').write(s)
