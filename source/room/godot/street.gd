extends Node3D
const WXS = preload("res://weather.gd")
## The street that joins the houses: look from above and tap a house, or walk up to its front door.
var M; var cam: Camera3D; var H = []; var sol = []; var gr = [] ; var grp = []; var sun = Vector3.UP; var look = {}; var b: PackedByteArray; var o0 = 0
var walk = false; var yaw = 0.0; var pitch = 0.50; var dist = 74.0; var tgt = Vector3(0, 2, -10); var gy = 0.0; var gp = 0.50; var gd = 74.0; var gt = Vector3(0, 2, -10); var goal = null; var near = ""; var picked = ""; var lastk = null
var touches = {}; var pinch = 0.0; var mid = Vector2(); var moved = false; var start = Vector2(); var many = false; var dome; var blades; var flr = []; var fy = 0.0; var way = []; var nd = 0; var nt = 0.0; var nt2 = 0.0; var lps = []; var glow; var sea; var gb = INF; var gl = null; var gs = 0.0; var rnd = false; var things = []; var tmat = []; var tbox = []; var base = {}; var yd = null; var meshes = []; var gmats = []; var lampk = 1.0; var lamp_all = []
const SPIN = {"mill": Vector3(0.0, 14.75, 5.42)}   # houses with sails: where these turn
var spins = []; var sa = 0.0
func _spin(dt):
	sa = M.sa if M.turns.size() else wrapf(sa + dt * (0.30 + 0.55 * absf(M.WX.wind if M.WX else 0.0)), 0.0, TAU); spins = spins.filter(func(s): return is_instance_valid(s[0]))
	for s in spins: var b = Basis(s[2], sa); s[0].transform = Transform3D(b, s[1] - b * s[1])
const COL = {"sailw": [0.74, 0.72, 0.66], "saild": [0.10, 0.17, 0.12], "sailr": [0.44, 0.075, 0.045], "pcop": [0.150, 0.330, 0.255], "sgra": [0.200, 0.165, 0.130], "pblu": [0.200, 0.330, 0.450], "ppin": [0.660, 0.360, 0.290], "pflo": [0.62, 0.030, 0.026], "pgre": [0.074, 0.147, 0.070], "poch": [0.584, 0.347, 0.091], "pred": [0.296, 0.060, 0.028], "oak": [0.40, 0.255, 0.14], "alu": [0.52, 0.53, 0.55], "mirror": [0.62, 0.64, 0.67], "carglass": [0.016, 0.020, 0.023], "cream": [0.74, 0.70, 0.62], "pool": [0.030, 0.165, 0.190], "palmt": [0.30, 0.225, 0.155], "palmf": [0.115, 0.215, 0.050], "duneg": [0.36, 0.38, 0.17], "white": [0.80, 0.79, 0.76], "black": [0.030, 0.031, 0.034], "walnut": [0.20, 0.105, 0.055], "doorw": [0.23, 0.105, 0.050], "brickt": [0.36, 0.17, 0.12], "brass": [0.62, 0.45, 0.20], "bark": [0.16, 0.115, 0.080], "curbc": [0.50, 0.49, 0.46], "stonec": [0.52, 0.50, 0.46], "cedarc": [0.42, 0.22, 0.115], "cord": [0.50, 0.39, 0.25], "ropeb": [0.40, 0.28, 0.16], "footg": [0.30, 0.29, 0.27], "modgrass": [0.12, 0.24, 0.05], "mred": [0.50, 0.07, 0.05], "mblue": [0.10, 0.22, 0.36], "mstone": [0.68, 0.55, 0.36], "mgreen": [0.12, 0.24, 0.16], "mslate": [0.09, 0.10, 0.12], "mterra": [0.52, 0.19, 0.09], "lampg": [1.6, 1.35, 0.95], "copper": [0.5, 0.25, 0.14], "cactus": [0.150, 0.235, 0.105], "agave": [0.235, 0.330, 0.255], "pearc": [0.210, 0.320, 0.150], "ocot": [0.250, 0.215, 0.145], "packed": [0.30, 0.255, 0.195], "granr": [0.330, 0.325, 0.310], "cedar": [0.30, 0.165, 0.080], "pine": [0.30, 0.165, 0.080], "rock": [0.480, 0.345, 0.245], "verde": [0.300, 0.340, 0.130], "turf": [0.165, 0.225, 0.060], "mgrass": [0.205, 0.290, 0.075], "birch": [0.66, 0.64, 0.58], "steel": [0.42, 0.43, 0.45], "flowW": [0.82, 0.81, 0.74], "flowB": [0.20, 0.20, 0.66], "flowL": [0.42, 0.27, 0.56], "flowP": [0.62, 0.12, 0.33], "flowR": [0.70, 0.12, 0.09], "flowY": [0.84, 0.55, 0.06], "soil": [0.075, 0.050, 0.035], "slate": [0.095, 0.105, 0.125], "terra": [0.47, 0.17, 0.085], "iron": [0.035, 0.035, 0.038], "tide": [0.045, 0.085, 0.085], "rink": [0.045, 0.085, 0.085]}
const DEC = ["leafA", "leafY", "leafC", "leafP"]   # trees that turn in the fall
const LEAF = {"leafN": [[0.016, 0.050, 0.022], [0.070, 0.130, 0.050]], "leafA": [[0.050, 0.110, 0.018], [0.155, 0.235, 0.045]], "leafB": [[0.026, 0.075, 0.022], [0.080, 0.150, 0.040]], "leafG": [[0.070, 0.130, 0.055], [0.200, 0.270, 0.120]], "leafP": [[0.60, 0.30, 0.36], [0.86, 0.62, 0.66]], "leafY": [[0.200, 0.240, 0.050], [0.640, 0.540, 0.090]], "leafC": [[0.70, 0.10, 0.05], [0.95, 0.42, 0.10]], "leafF": [[0.10, 0.19, 0.04], [0.92, 0.42, 0.50]]}
const FIXED = {"white": ["paint", "#f1efe9"], "sfloor": ["polconc", null], "stoneb": ["concr", null], "roofw": ["concr", null], "cedars": ["cedar", null]}
func _arr(k, n, t): var s = b.slice(o0 + k, o0 + k + n); return s
func _img(q) -> ImageTexture:
	var w = int(q[0]); var h = int(q[1]); return ImageTexture.create_from_image(Image.create_from_data(w, h, false, Image.FORMAT_RGB8, b.slice(o0 + int(q[2]), o0 + int(q[2]) + w * h * 3)))
const CLIP = "vec3 hp_=(INV_VIEW_MATRIX*vec4(VERTEX,1.0)).xyz,ho_=CAMERA_POSITION_WORLD,hq_=hp_-ho_; float hl_=length(hq_); vec3 hs_=hq_/hl_; hs_=mix(vec3(-1.0),vec3(1.0),step(0.0,hs_))*max(abs(hs_),vec3(1e-5)); vec3 ha_=(d_blo+0.04-ho_)/hs_,hb_=(d_bhi-0.04-ho_)/hs_,hn_=min(ha_,hb_),hf_=max(ha_,hb_); float h0_=max(hn_.x,max(hn_.y,hn_.z)),h1_=min(hf_.x,min(hf_.y,hf_.z)); bool hc_=d_ins<0.5&&(h1_<max(h0_,0.0)||hl_<h1_); "
var own = ""; var up = false; var shc = {}; var mine = []; var OX = Transform3D(); var holes = []
func sh(n) -> Shader:   # round a house, the same surfaces are drawn in the house's own frame, and only where the windows let you see out
	if n.begins_with("m_"):   # the same for things set down many times
		if not shc.has(n): var q = sh(n.substr(2)); var f = Shader.new(); f.code = q.code.replace("void vertex(){ wp=VERTEX; wn=NORMAL;", "void vertex(){ mat4 mm_=" + ("MODEL_MATRIX" if own == "" else "d_w*MODEL_MATRIX") + "; wp=(mm_*vec4(VERTEX,1.0)).xyz; wn=normalize(mat3(mm_)*NORMAL);"); shc[n] = f
		return shc[n]
	if own == "":
		if n in ["river", "sea"] and not shc.has(n): shc[n] = _dry(load("res://" + ("street" if n == "river" else n) + ".gdshader").code)
		if shc.has(n): return shc[n]
		if not n in ["streetf", "yardf"]: return load("res://" + n + ".gdshader")
		if not shc.has(n): var f = Shader.new(); f.code = load("res://" + n.trim_suffix("f") + ".gdshader").code.replace("if(q.g<0.42) discard;", "").replace("if(hn>0&&hole(wp.xz)>0.5) discard;", "").replace("if(leaf&&d.a<0.45) discard;", ""); shc[n] = f   # solid things: the graphics chip can then skip whatever they cover
		return shc[n]
	if n in ["streetf", "yardf"]: n = n.trim_suffix("f")
	if shc.has(n): return shc[n]
	var n0 = n; if n == "river": n = "street"
	var c = load("res://" + n + ".gdshader").code; var i = c.find(";", c.find("shader_type spatial;") + 20) + 1
	c = c.substr(0, i) + "\nglobal uniform mat4 d_w; global uniform mat4 d_iw; global uniform vec3 d_blo; global uniform vec3 d_bhi; global uniform vec3 d_bg; global uniform float d_ins; " + ("uniform int fn_=0; uniform vec4 fr_[8]; " if n in ["street", "town"] else "uniform int dn_=0; uniform vec4 db_[16]; " if n == "sea" else "") + ("uniform int kn_=0; uniform vec3 ka_[24]; uniform vec3 kb_[24]; " if n in ["street", "pane", "clearp"] else "") + ("uniform vec3 ca_; uniform vec3 cb_; uniform float cg_=0.0; " if n == "street" else "") + c.substr(i)   # ka_, kb_: doorways of the house you are in, where its own doors hang
	c = c.replace("CAMERA_POSITION_WORLD", "((d_w*vec4(CAMERA_POSITION_WORLD,1.0)).xyz)")
	if n == "cast": c = c.replace("(MODEL_MATRIX*", "(d_w*MODEL_MATRIX*").replace("VIEW_MATRIX*vec4(w", "VIEW_MATRIX*d_iw*vec4(w").replace("void vertex(){", "varying vec3 cw_; void vertex(){").replace("POSITION=", "cw_=(d_iw*vec4(w,1.0)).xyz; POSITION=")
	elif n != "glow": c = c.replace("MODEL_MATRIX", "(d_w*MODEL_MATRIX)")
	var j = c.find("void fragment(){") + 16; var k = c.rfind("}"); var ex = ("" if n == "town" else "if(kind==3) ") + "for(int i=0;i<fn_;i++) if(hp_.x>fr_[i].x&&hp_.x<fr_[i].z&&hp_.z>fr_[i].y&&hp_.z<fr_[i].w) hc_=true; " if n in ["street", "town"] else "for(int i=0;i<dn_;i++) if(hp_.x>db_[i].x&&hp_.x<db_[i].z&&hp_.z>db_[i].y&&hp_.z<db_[i].w) hc_=true; " if n == "sea" else ""
	if n == "street": c = c.replace("l*=l; vec3 e=", "if(cg_>1.0){ vec3 q_=max(ca_-hp_,hp_-cb_); l.gb*=mix(1.0,cg_,clamp(1.2-max(q_.x,q_.z)*4.0,0.0,1.0)*clamp(1.0-q_.y*0.4,0.0,1.0)); } l*=l; vec3 e="); j = c.find("void fragment(){") + 16; k = c.rfind("}")   # a courtyard as the eye sees it, light under the open sky
	if n in ["street", "pane", "clearp"]: ex += "for(int i=0;i<kn_;i++) if(all(greaterThan(hp_,ka_[i]))&&all(lessThan(hp_,kb_[i]))) hc_=true; "
	c = c.substr(0, j) + (CLIP if n != "cast" else CLIP.replace("(INV_VIEW_MATRIX*vec4(VERTEX,1.0)).xyz", "cw_")) + (ex + "if(hc_) discard; " + c.substr(j) if n != "streetsky" else c.substr(j, k - j) + " if(hc_) ALBEDO=d_bg; }")
	if n0 in ["river", "sea"]: shc[n0] = _dry(c); return shc[n0]
	var s = Shader.new(); s.code = c; shc[n] = s; return s
func _dry(c: String) -> Shader:   # water that stays out of open boats
	var i = c.find(";", c.find("shader_type spatial;") + 20) + 1; c = c.substr(0, i) + "\nuniform int zn_=0; uniform vec4 za_[6]; uniform vec4 zb_[6]; " + c.substr(i); var j = c.find("void fragment(){") + 16; var s = Shader.new()
	s.code = c.substr(0, j) + " for(int i=0;i<zn_;i++){ vec2 d_=wp.xz-za_[i].xy; float u_=abs(d_.x*zb_[i].y-d_.y*zb_[i].x),w_=d_.x*zb_[i].x+d_.y*zb_[i].y; float q_=w_>0.0?w_/za_[i].z:-w_/za_[i].w; if(q_<1.0&&-w_<zb_[i].w&&u_<zb_[i].z*(1.0-q_*q_*q_)) discard; } " + c.substr(j); return s
var rivm = []; var dry_ = 0
func hulls():   # the open boats nearest to where you are
	if TOWN.is_empty() or sea == null: return
	var W = hlm().W; var L = []
	for c in hl.cars(): if c.has("b") and W[c.id][9] != null: var t = loc(c.n.global_transform); L.append([t.origin.distance_squared_to(tgt), t, W[c.id][9], c.id in hl.hm_.ACROSS])
	if L.is_empty() and dry_ == 0: return
	L.sort_custom(func(x, y): return x[0] < y[0]); L = L.slice(0, 6); dry_ = L.size(); var A = PackedVector4Array(); var B = PackedVector4Array()
	for e in L: var f = e[1].basis.x if e[3] else e[1].basis.z; f = Vector2(f.x, f.z).normalized(); A.append(Vector4(e[1].origin.x, e[1].origin.z, e[2][1], e[2][2])); B.append(Vector4(f.x, f.y, e[2][0], e[2][3]))
	A.resize(6); B.resize(6)
	for m in rivm + [sea]: m.set_shader_parameter("zn_", dry_); m.set_shader_parameter("za_", A); m.set_shader_parameter("zb_", B)
var hl = null
func hlm():   # the water, for everything here that has to know about it
	if hl == null: hl = preload("res://cart.gd").new(); hl.S = self; hl.M = M
	return hl.helm()
func shcut() -> Shader:   # for building: only what is done so far shows, with its bare frame or its rough walls where it is still unfinished, and bare earth where nothing grows yet
	if not shc.has("cut"):
		var c = load("res://street.gdshader").code.replace("cull_back", "cull_disabled").replace("void vertex(){", load("res://raise.gdshaderinc").code + """
void vertex(){ float k_=clamp((cz-VERTEX.z)/10.0,0.0,1.0); k_=min(k_*k_*(3.0-2.0*k_),up); gone_=0.0; if(VERTEX.y>y0+0.2) { gone_=k_<0.04?1.0:0.0; VERTEX.y=mix(y0+0.1,VERTEX.y,k_); } if(hg==1){ gone_=0.0; if(sq<1.0&&VERTEX.y>yr.x) VERTEX.y=mix(yr.x,VERTEX.y,sq); } """).replace("void fragment(){", """void fragment(){ if(wp.z>cz||gone_>0.5) discard; for(int i_=0;i_<3;i_++) if(pr_[i_].z>0.0&&distance(wp.xz,pr_[i_].xy)<pr_[i_].z) discard; float sh_=0.0; vec3 rk_=vec3(0.0); if(hg==1){ sh_=raw(rk_); if(sh_<-0.5) discard; } else if(wp.y>cy){ if(wp.y>cf) discard; vec3 n_=abs(normalize(wn)); if(fract((n_.x>n_.z?wp.z:wp.x)/0.6)>0.15&&fract(wp.y/1.30)>0.075) discard; sh_=1.0; rk_=vec3(0.56,0.38,0.21)*(0.85+0.3*ns(wp.xz*9.0+wp.y*7.0)); } """).replace("l*=l; vec3 e=", """if(sh_>0.5) a=rk_; if(kind==3){ float r_=max(er,cz<1e5?1.0-smoothstep(3.0,4.6,cz-wp.z+ns(wp.xz*0.8)):0.0); a=mix(a,vec3(0.185,0.120,0.075)*(0.75+0.5*ns(wp.xz*2.3)),r_); l=mix(l,vec3(0.839,0.992,0.12),0.72*r_); if(gk==1&&cz<1e5) a*=mix(0.45,1.0,smoothstep(4.0,24.0,cz-wp.z)); } l*=l; vec3 e=""").replace("if(shine>0.0){", "if(shine>0.0&&sh_<0.5){").replace("if(kind==2){ vec4 q=texture(td,UV);", "if(kind==2){ sh_=0.0; vec4 q=texture(td,UV);")
		var s = Shader.new(); s.code = c; shc["cut"] = s
	return shc["cut"]
func loc(t: Transform3D) -> Transform3D: return OX * t   # from the scene into the street's own frame
var deep = 37.0   # how far the showroom goes back
var sash = {}   # house -> its windows that open
func _leaves(R, g, me, a, far):
	if not sash.has(g.h):
		var H0 = R.houses.filter(func(q): return q.id == g.h); if H0.is_empty() or not H0[0].has("leaf"): return
		sash[g.h] = load("res://sash.gd").new(); sash[g.h].setup(H0[0].leaf)
	var s = sash[g.h]; s.add(me, a, g.lf, far); var L = look.get(g.h, {}).get("_w", [])
	if L.size() or s.all().size(): s.put([]); s.put(L); _opens(g.h)
func sashes(h, L):
	if not look.has(h): look[h] = {}
	look[h]["_w"] = L
	if sash.has(h): sash[h].put(L); _opens(h)
var omat = {}
func _opens(h):   # an open window has no glass to mirror the sky
	if not sash.has(h) or not omat.has(h): return
	var B = sash[h].holes().slice(0, 24)
	for m in omat[h]: m.set_shader_parameter("on", B.size()); m.set_shader_parameter("olo", B.map(func(b): return b.position)); m.set_shader_parameter("ohi", B.map(func(b): return b.end))
const NOCOAT = ["pane", "clearp", "clear", "carglass", "mirror", "lampg", "glow", "brass", "doorw", "pool", "tide", "rink", "sign", "shops", "soil", "mgrass", "cord", "ropeb"]
var coats = []   # every part of a house that takes a color outside: [house, name, material, part, node, how it was]
func ckey(g) -> String:   # the name its color is kept under
	if g.k != "": return g.k
	return "" if g.t != "corner" or g.m in NOCOAT or g.m.begins_with("#") or g.m.begins_with("flow") else "ext." + g.m
func _coat(q):   # its color as it is now chosen
	var g = q[3]; var mt = q[2]; var f = look.get(q[0], {}).get(q[1])
	if g.has("pal"):   # the light version from afar: all plain parts in one
		if g.t == "leaf": return
		var L = mt.get_shader_parameter("pal_")
		for i in g.pal.size(): var c1 = _plain({"m": g.pal[i][0], "k": g.pal[i][1], "h": g.h}); L[i] = Vector4(c1.x, c1.y, c1.z, L[i].w)
		mt.set_shader_parameter("pal_", L)
	elif g.t == "plane" or g.m in ["skin", "trenc"]: _finish(mt, f if f != null else FIXED.get(g.k, ["paint", "#f1efe9"]))
	elif g.k != "":
		if f != null and f[0] != "paint": _finish(mt, f)
		else: mt.set_shader_parameter("tex", false); mt.set_shader_parameter("col", _plain(g))
	elif f != null: _finish(mt, f)
	else: for k in q[5]: mt.set_shader_parameter(k, q[5][k])
func coat(h, l):   # all colors of one house at once, as when a step is taken back
	look[h] = l.duplicate(); coats = coats.filter(func(q): return is_instance_valid(q[4]))
	for q in coats: if q[0] == h: _coat(q)
	M.wake = 30
func coat_at(o, d, h, f) -> String:   # paint what the finger points at; "" where nothing takes paint
	var best = 1e9; var hit = ""
	coats = coats.filter(func(q): return is_instance_valid(q[4]))
	for g in find_children("*", "MeshInstance3D", false, false):
		if not g.visible or not g.has_meta("g") or g.get_meta("g").h != h: continue
		if not g.has_meta("tri"): g.set_meta("tri", g.mesh.generate_triangle_mesh())
		var r = g.get_meta("tri").intersect_ray(o, d)
		if not r.is_empty() and o.distance_to(r.position) < best: best = o.distance_to(r.position); hit = g.get_meta("g").get("c", "")
	if hit == "": return ""
	if not look.has(h): look[h] = {}
	look[h][hit] = f
	for q in coats: if q[0] == h and (q[1] == hit or q[1] == "*"): _coat(q)
	M.wake = 30; return hit
func relook(l):   # the house you are in has new colors outside
	for k in look[own].keys(): if k.begins_with("ext.") and not k.substr(4).is_valid_int() and not l.has(k): look[own].erase(k)
	look[own].merge(l, true)
	for q in coats: if q[0] == own and is_instance_valid(q[4]): _coat(q)
func front(asp: float) -> float:   # the side to stand on to have the house in front of you and the neighbors behind it
	var best = 0.42; var bs = -1.0
	for i in range(-13, 14):
		var y = i * 0.1; var e = OX * (Vector3(sin(y), 0.25, cos(y)) * 36.0); var f = (OX.origin - e); f.y = 0; f = f.normalized(); var s = 1.0 - absf(absf(y) - 0.5) * 0.9
		for h in H:
			var d = Vector3(h.x - e.x, 0, h.z - e.z); var a = absf(Vector2(f.x, f.z).angle_to(Vector2(d.x, d.z)))
			if h.id != own: s += clampf((0.62 * clampf(asp, 0.5, 1.4) - a) * 4.0, 0.0, 1.0) if d.length() > 26.0 else -2.0
		if s > bs: bs = s; best = y
	return best
func _court(mt):
	for q in M.RM: if q.id == "court": mt.set_shader_parameter("ca_", q.lo); mt.set_shader_parameter("cb_", q.hi); mt.set_shader_parameter("cg_", 1.6)
func thin():   # a plainer street for a slow device: only the nearest house in full, no blades of grass
	full = 1; if blades: blades.visible = false
func follow(vm):
	dome.position = OX * M.cam.global_position; var e = vm == "ext"
	if flora and visible: flora.follow(M.cam)
	if spins.size() and visible and not is_processing(): _spin(M.get_process_delta_time())
	if mine.size() and mine[0][0].visible != e: for q in mine: q[0].visible = e
var packs = []; var t_ms = 0; var lots = []; var hills = []; var mounds = []; var pits = []; var packs_at = {}
var solb = {}; var flrb = {}; var lotn = {}; var queue = []; var busy = false; var asked = {}; var full = 6; var gdat = {}; var grow = null
const LD = {"M": [13.4, 35.4], "S": [8.95, 27.0], "L": [20.9, 43.0], "R": [28.4, 38.0], "X": [48.0, 78.0], "K": [48.0, 78.0], "W": [12.3, 66.0]}   # half as long, how deep
var TOWN = {}; var hb: PackedByteArray; var wb: PackedByteArray; var hw = 0; var hh = 0; var built = {}; var tn = []; var tmt = null; var tmw = null; var LT = {}; var show_h = null; var pz = 0.0; var flora = null; var lamps0 = []
func _town(q):   # what the file of the town says about the land and its lots
	TOWN = q.R; var e = TOWN.bin.h; hw = int(e[0]); hh = int(e[1]); hb = q.b.slice(q.o + int(e[2]), q.o + int(e[2]) + hw * hh * 2); e = TOWN.bin.wet; wb = q.b.slice(q.o + int(e[2]), q.o + int(e[2]) + hw * hh); pz = float(TOWN.pier[2])
	for l in TOWN.lots: l.T = Transform3D(Basis(Vector3.UP, l.a), Vector3(l.x, l.y, l.z)); l.inv = l.T.affine_inverse(); l.hw = LD[l.t][0]; l.dp = float(l.get("dp", LD[l.t][1])); l.mid = l.T * Vector3(l.s * (l.dp + 6.83) * 0.5, 0, 0); LT[l.id] = l
	show_h = TOWN.houses[0]; RenderingServer.global_shader_parameter_set("d_ze", 414.0)
const RIV = -0.2   # how high the river stands along the lots
var coves = {}   # lots with a house whose own water joins the river: where its shore runs
func _cove(id: String, L: Array):
	coves.erase(id)
	if L.is_empty(): return
	var p = PackedVector2Array(); for q in L: p.append(Vector2(q[0], q[1]))
	var r = Rect2(p[0], Vector2()); for q in p: r = r.expand(q)
	coves[id] = [r, p]
func in_cove(p: Vector3) -> bool:   # in the inlet of a house
	for k in coves: var q = LT[k].inv * p; var v = Vector2(q.x, q.z); if coves[k][0].has_point(v) and Geometry2D.is_point_in_polygon(v, coves[k][1]): return true
	return false
var rows = {}   # row lots: which stretches along them are taken by houses standing wall to wall
func _row(l):   # a place on such a lot: like a lot of its own, as wide as the house
	if not l.has("on") or not LT.has(l.on): return
	var q = LT[l.on].duplicate(); q.id = l.id; q.t = "r"; q.hw = float(l.hw); q.T = LT[l.on].T * Transform3D(Basis(), Vector3(0, 0, float(l.off))); q.inv = q.T.affine_inverse(); q.mid = q.T * Vector3(q.s * (q.dp + 6.83) * 0.5, 0, 0); LT[l.id] = q
	rows[l.on] = rows.get(l.on, []) + [Vector2(float(l.off) - q.hw, float(l.off) + q.hw)]
func _rowmat(id, base):   # the lawn of a row lot, open where houses stand with ground of their own
	var l = LT[id]; var m = base.duplicate(); m.set_meta("sn", base.get_meta("sn")); m.set_shader_parameter("rw_", Vector4(l.x, l.z, cos(l.a), sin(l.a))); m.set_shader_parameter("ri_", PackedVector2Array(rows[id])); m.set_shader_parameter("rn_", rows[id].size()); grp.append(["", m]); gmats.append(m); return m
var rowm = {}
func _lots(): lots = TOWN.lots.filter(func(l): return built.has(l.u))
func at_of(id: String) -> Transform3D: return Transform3D(Basis(), Vector3(0, 0, pz - 5.4 + (float(TOWN.pier[3]) - 1.0) * (1.0 if id == "D1" else -1.0))) if not LT.has(id) else LT[id].T
func _on(w: String) -> bool:   # is this part of the town there now?
	if w == "" or w == "show" or w[0] == "t": return true
	if w.begins_with("lot"): return not packs_at.has(w.substr(3))
	if w.begins_with("bk"): return not coves.has(w.substr(2))   # the quay wall behind a lot, unless the water comes in there
	if w.begins_with("row"): return not rows.has(w.substr(3))   # the sign of a row lot
	if w.contains("|"): var q = w.split("|"); return built.has(q[2]) and not built.has(q[1] if q[2] == q[0] else q[0])
	if w[0] == "s": return built.has(w.substr(1))
	if w[0] == "m": return not built.has(w.substr(1))
	return true
func _who(w: String) -> bool:
	if w != "" and w[0] == "m": return _on(w)
	if w.begins_with("row"): return _on(w) and built.has(LT[w.substr(3)].u)
	return _on(w) and (not w.begins_with("lot") or built.has(LT[w.substr(3)].u) if w.begins_with("lot") else true) if w == "" or w.contains("|") or w.begins_with("lot") else built.has(w)
func refresh():   # after a house or a piece of road has come: which parts show, what can be walked into, which lamps there are
	_lots()
	for q in tn:
		q[0].visible = _on(q[1])
		if q[1].begins_with("lot") or q[1].begins_with("ring"): 
			var id = q[1].substr(3 if q[1][0] == "l" else 4); var bt = tmt if built.has(LT[id].u) else tmw
			if q[1][0] == "l" and rows.has(id):
				if rowm.get(id, [null, null])[0] != bt: rowm[id] = [bt, _rowmat(id, bt)]
				bt = rowm[id][1]
			q[0].material_override = bt
	wilds = TOWN.get("wild", {}).keys().filter(func(k): return not built.has(k)).map(func(k): return TOWN.wild[k])
	sol = sol0.filter(func(s): return not (s[-1] is String) or _who(s[-1])); _bin(); path = null
	lps = lamps0.filter(func(q): return q[3] > 0.0 and (q.size() < 6 or q[5] == "" or built.has(q[5]))).map(func(q): return Vector4(q[0], q[1], q[2], q[3])); _glows(lamps0.filter(func(q): return q.size() < 6 or q[5] == "" or built.has(q[5])))
	if flora: flora.who()
var sol0 = []; var path = null
func ht(x: float, z: float) -> float:   # how high the land is
	if x < -51.0: return 0.045 * (x + 40.0)
	var u = clampf(x + 52.0, 0.0, hw - 1.01); var v = clampf(z + 330.0, 0.0, hh - 1.01); var i = int(u); var j = int(v); u -= i; v -= j; var k = (j * hw + i) * 2; var w = hw * 2
	var y = lerpf(lerpf(hb.decode_s16(k), hb.decode_s16(k + 2), u), lerpf(hb.decode_s16(k + w), hb.decode_s16(k + w + 2), u), v) * 0.01
	for q in wilds:   # the banks as they are as long as the bridge there is not built
		var a = x - q[0]; var b = z - q[1]
		if a < 0.0 or b < 0.0 or a >= q[2] - 1 or b >= q[3] - 1: continue
		i = int(a); j = int(b); a -= i; b -= j; w = int(q[2]); k = j * w + i; y += lerpf(lerpf(q[4][k], q[4][k + 1], a), lerpf(q[4][k + w], q[4][k + w + 1], a), b) * 0.01
	return y
var wilds = []
func wet(p: Vector3) -> bool: return in_cove(p) or p.x < -46.0 or wb[clampi(roundi(p.z + 330.0), 0, hh - 1) * hw + clampi(roundi(p.x + 52.0), 0, hw - 1)] != 0
func sl(p: Vector3) -> Vector3: return (p - Vector3(show_h.x, show_h.y, show_h.z)).rotated(Vector3.UP, -show_h.a)   # as seen from the showroom: its door looks along +z
func in_show(p: Vector3) -> bool: var l = sl(p); return absf(l.x) < 19.8 and l.z < 1.0 and l.z > -deep
func _bins(L, ext, xi, zi) -> Dictionary:   # what is where, so only what is close has to be looked at
	var r = {}
	for s in L:
		var e = ext.call(s) + 0.4
		for k in range(floori((s[zi] - e) / 12.0), floori((s[zi] + e) / 12.0) + 1):
			for j in range(floori((s[xi] - e) / 12.0), floori((s[xi] + e) / 12.0) + 1):
				var c = Vector2i(j, k)
				if not r.has(c): r[c] = []
				r[c].append(s)
	return r
func cell(p: Vector3) -> Vector2i: return Vector2i(floori(p.x / 12.0), floori(p.z / 12.0))
func _bin():
	solb = _bins(sol, func(s): return s[3] if s[0] == "c" else Vector2(maxf(absf(s[4]), absf(s[5])), maxf(absf(s[6]), absf(s[7]))).length(), 1, 2); flrb = _bins(flr, func(s): return Vector2(maxf(absf(s[3]), absf(s[4])), maxf(absf(s[5]), absf(s[6]))).length(), 0, 1)
func _read(bytes, id = "", as_ = "") -> Dictionary:   # one baked piece; a house comes as its own piece and is turned and moved to its lot
	var hl = bytes.decode_u32(0); var R = JSON.parse_string(bytes.slice(4, 4 + hl).get_string_from_utf8()); var q = {"R": R, "b": bytes, "o": 4 + hl, "id": id, "mv": false, "k": "", "as": as_}
	if id == "": return q
	var T = at_of(id); var a = T.basis.get_euler().y; q.T = T; q.mv = true; q.k = R.houses[0].id; q.G = R.ground.duplicate(); var g0 = T.origin.y if LT.has(id) else 0.0
	var pt = func(p): var v = T * M._v(p); p[0] = v.x; p[1] = v.y; p[2] = v.z
	var dr = func(p): var v = T.basis * M._v(p); p[0] = v.x; p[1] = v.y; p[2] = v.z
	for h in R.houses:
		h.kind = h.id; h.at = id; h.id = as_ if as_ != "" else h.id; h.up = h.y; h.g = g0; var v = T * Vector3(h.x, h.y, h.z); h.x = v.x; h.y = v.y; h.z = v.z; h.a = wrapf(h.a + a, -PI, PI); v = T * Vector3(h.door[0], 0, h.door[1]); h.door = [v.x, v.z]; pt.call(h.lab)
		for p in h.path + h.back: pt.call(p)
		for p in h.doors: pt.call(p.p)
		for l in h.get("leaf", []):
			if l.has("p"): pt.call(l.p)
			for k in ["a", "d", "s"]: if l.has(k): dr.call(l[k])
	for s in R.sol:
		var v = T * Vector3(s[1], 0, s[2]); s[1] = v.x; s[2] = v.z
		if s[0] != "c":
			s[3] += a
			if s.size() >= 10: s[8] += T.origin.y; s[9] += T.origin.y
	for f in R.floor: var v = T * Vector3(f[0], 0, f[1]); f[0] = v.x; f[1] = v.z; f[2] += a; f[7] += T.origin.y; f[8] += T.origin.y
	for l in R.lamps: pt.call(l)
	for k in ["park", "models"]: for p in R.get(k, []): pt.call(p[1]); p[2] += a
	return q
func _arrays(q, g) -> Array:
	var n = int(g.n); var a = []; a.resize(Mesh.ARRAY_MAX); var f = func(k, w): return b.slice(o0 + int(g[k]), o0 + int(g[k]) + n * w)
	var P: PackedVector3Array = f.call("P", 12).to_vector3_array(); var N: PackedVector3Array = f.call("N", 12).to_vector3_array()
	if q.mv: P = q.T * P; N = Transform3D(q.T.basis) * N
	a[Mesh.ARRAY_VERTEX] = P; a[Mesh.ARRAY_NORMAL] = N; a[Mesh.ARRAY_INDEX] = b.slice(o0 + int(g.I), o0 + int(g.I) + int(g.i) * 4).to_int32_array()
	if g.has("X"): a[Mesh.ARRAY_TEX_UV] = f.call("X", 8).to_vector2_array(); a[Mesh.ARRAY_TEX_UV2] = f.call("Y", 8).to_vector2_array()
	if g.has("C"): a[Mesh.ARRAY_COLOR] = f.call("C", 16).to_color_array()
	return a
func _groups(q, at, gl, sk, u0, S, taken, into = null):
	var R = q.R
	for g in R.groups:
		if own != "" and g.h == own and g.k.begins_with("garage."): continue   # indoors the garage has its own walls; two in one place would flicker
		if taken.has(g.h): continue
		if (own != "" or into != null) and Time.get_ticks_msec() - t_ms > (clampf(get_process_delta_time() * 500.0, 7.0, 60.0) if own != "" else 5.0): await get_tree().process_frame; t_ms = Time.get_ticks_msec()   # a little at a time, so the house stays lively
		if q.k != "" and g.h == q.k: g.h = q.R.houses[0].id
		var a = _arrays(q, g)
		var far = {}
		for l in g.get("l", []): far[float(l[0])] = b.slice(o0 + int(l[1]), o0 + int(l[1]) + int(l[2]) * 4).to_int32_array()   # lighter versions for when it is far away
		var me = ArrayMesh.new(); me.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a, [], far); if g.has("lf"): _leaves(R, g, me, a, far)
		var mi = MeshInstance3D.new(); mi.mesh = me; var mt
		if g.m == "town":
			mi.material_override = tmt; add_child(mi)
			if q.id != "":
				if into != null: into.append(mi); mi.visible = false
				continue
			tn.append([mi, g.h]); meshes.append(["", "town", me]); continue
		if g.m == "river":
			mt = sm("river"); rivm.append(mt); mt.set_shader_parameter("kind", 1); mt.set_shader_parameter("col", Vector3(0.020, 0.075, 0.070)); mt.set_shader_parameter("pond", 1.7); mt.set_shader_parameter("flow", 1.0); mt.set_shader_parameter("t", sk); mt.set_shader_parameter("u0", u0); mt.set_shader_parameter("sun", sun); mi.material_override = mt; mi.set_meta("g", {"h": g.h if q.mv else "", "t": "corner", "m": "river"}); add_child(mi); grp.append([g.h if q.mv else "", mt])
			if q.mv: mi.position.y = RIV - 0.019 - q.T.origin.y - float(g.lo[1])   # the inlet of a house: as high as the river, wherever the lot lies
			if into != null: into.append(mi); mi.visible = false
			continue
		if g.m in ["pane", "clearp"]:
			mt = sm("pane" if g.m == "pane" else "clearp"); mt.set_shader_parameter("t", sk); mt.set_shader_parameter("u0", u0)
			if g.m == "pane": pmat[g.h] = pmat.get(g.h, []) + [mt]; _peep(g.h)
			if g.m == "pane": omat[g.h] = omat.get(g.h, []) + [mt]; _opens(g.h)
		else:
			mt = sm("street" if g.t in ["leaf", "ground"] else "streetf"); mt.set_shader_parameter("t", sk); mt.set_shader_parameter("u0", u0); mt.set_shader_parameter("sun", sun); mt.set_shader_parameter("lm", gl if g.t == "ground" else at); mt.set_shader_parameter("gr", Vector4(gr[0], gr[1], gr[2], gr[3]) if not q.mv else Vector4(q.G[0], q.G[1], q.G[2], q.G[3])); if q.mv: mt.set_shader_parameter("lf", Vector4(q.T.origin.x, q.T.origin.z, q.T.basis.x.x, -q.T.basis.x.z))
			if g.has("pal"):   # a far house: all its plain parts, or all its leaves, in one go
				var L = PackedVector4Array(); L.resize(32); mt.set_shader_parameter("pn_", g.pal.size()); mt.set_shader_parameter("kind", 2 if g.t == "leaf" else 1)
				for i in g.pal.size():
					var e = {"m": g.pal[i][0], "k": g.pal[i][1], "h": g.h}
					if g.t == "leaf": var c1 = LEAF[e.m][0]; var c2 = LEAF[e.m][1]; L[i] = Vector4(c1[0], c1[1], c1[2], 1.0 if e.m in DEC else 0.0); L[i + 16] = Vector4(c2[0], c2[1], c2[2], 0)
					else: var c1 = _plain(e); L[i] = Vector4(c1.x, c1.y, c1.z, 1.0 if e.m == "lampg" else 0.0)
				mt.set_shader_parameter("pal_", L)
				if g.t == "leaf": mt.set_shader_parameter("td", M.tex["pic_leaf"].d)
			elif g.t == "leaf": mt.set_shader_parameter("kind", 2); mt.set_shader_parameter("dec", 1.0 if g.m in DEC else 0.0); mt.set_shader_parameter("col", M._v(LEAF[g.m][0])); mt.set_shader_parameter("col2", M._v(LEAF[g.m][1])); mt.set_shader_parameter("td", M.tex["pic_fir" if g.m == "leafN" and M.tex.has("pic_fir") else "pic_leaf"].d)
			elif g.m in ["sign", "shops"]: mt.set_shader_parameter("kind", 5); mt.set_shader_parameter("td", M.tex["pic_sign" if g.m == "sign" else "pic_shop"].d); mt.set_shader_parameter("room", 0.7 if g.m == "shops" else 0.0); mt.set_shader_parameter("ex", 1.8 if g.m == "shops" else 1.0)
			elif g.t == "ground":
				mt.set_shader_parameter("kind", 3); mt.set_shader_parameter("shov", 0.0 if g.m in ["lawn", "sand", "bed", "desert", "meadow", "alpine"] else 1.0); var k = {"lawn": ["pic_lawn", 0, 1.0], "sand": ["pic_sand", 3, 1.0], "grav": ["pic_grav", 1, 1.4], "road": ["pic_asph", 1, 4.0], "walk": ["concr", 2, 2.2], "drive": ["concr", 2, 2.2], "curb": ["concr", 1, 2.2], "bed": ["pic_asph", 1, 1.3], "desert": ["pic_grav", 1, 1.9], "meadow": ["pic_lawn", 0, 1.0], "alpine": ["pic_lawn", 4, 1.0], "gravel": ["pic_grav", 1, 1.4], "courtb": ["pic_asph", 1, 2.6], "courtg": ["pic_asph", 1, 2.6], "courtw": ["pic_conc", 1, 2.2]}[g.m]; mt.set_shader_parameter("tex", true); mt.set_shader_parameter("td", M.tex[k[0]].d); mt.set_shader_parameter("gk", k[1]); mt.set_shader_parameter("rep", k[2]); mt.set_shader_parameter("col", {"courtw": Vector3(1.55, 1.55, 1.55), "courtb": Vector3(0.22, 0.66, 1.55), "courtg": Vector3(0.30, 0.92, 0.58), "road": Vector3(0.62, 0.63, 0.66), "gravel": Vector3(1.0, 0.88, 0.72), "walk": Vector3(1.05, 1.03, 0.98), "drive": Vector3(0.92, 0.90, 0.86), "curb": Vector3(1.0, 0.98, 0.94), "bed": Vector3(0.62, 0.40, 0.26), "desert": Vector3(1.16, 0.93, 0.70), "meadow": Vector3(1.32, 1.08, 0.74)}.get(g.m, Vector3.ONE))
			elif g.t == "plane": mt.set_shader_parameter("kind", 0); mt.set_shader_parameter("shov", 1.0 if g.k.ends_with(".5") or g.k == "ext.3" else 0.0); _finish(mt, look.get(g.h, {}).get(g.k, FIXED.get(g.k, ["paint", "#f1efe9"])))
			else:
				var c = _plain(g)
				mt.set_shader_parameter("kind", 4 if g.h == "show" and g.k == "" else 6 if g.m == "granr" else 1); mt.set_shader_parameter("col", c)
				if g.m in ["skin", "trenc"]: _finish(mt, look.get(g.h, {}).get(g.k, ["paint", "#f1efe9"]))
				if g.m == "lampg": mt.set_shader_parameter("em", 1.0)
				if g.k == "" and g.m in ["mirror", "carglass"]: mt.set_shader_parameter("shine", 0.8 if g.m == "mirror" else 0.4)
				if g.m in ["tide", "rink"]: mt.set_shader_parameter("pond", 1.6)
				if g.m == "rink":   # in frost the pond is a curling rink with a target at each end
					var T2 = q.T if q.mv else Transform3D(); var bx = AABB(T2.affine_inverse() * a[0][0], Vector3.ZERO); for p_ in a[0]: bx = bx.expand(T2.affine_inverse() * p_)
					var hf = bx.size * 0.5; var wd = minf(hf.x, hf.z); var ax = (Vector3.RIGHT if hf.x > hf.z else Vector3.BACK) * (maxf(hf.x, hf.z) - wd - 0.3); var e0 = T2 * (bx.position + hf - ax); var e1 = T2 * (bx.position + hf + ax)
					mt.set_shader_parameter("rk", Vector4(e0.x, e0.z, e1.x, e1.z))
				if g.m == "pool": mt.set_shader_parameter("pond", 1.1); mt.set_shader_parameter("room", 0.7)
				if g.m == "turf": mt.set_shader_parameter("tex", true); mt.set_shader_parameter("td", M.tex["pic_lawn"].d); mt.set_shader_parameter("rep", 1.35); mt.set_shader_parameter("col", Vector3(1.46, 1.22, 1.75))
				if g.m == "brickt": mt.set_shader_parameter("tex", true); mt.set_shader_parameter("td", M.tex["pic_brick"].d); mt.set_shader_parameter("rep", 1.05); mt.set_shader_parameter("col", Vector3(1.15, 1.05, 1.0))
			if g.k.begins_with("garage."): mt.set_shader_parameter("ex", 0.9)
			if g.h == "show" and g.k in ["white", "sfloor"]: mt.set_shader_parameter("ex", 1.55 if g.k == "white" else 1.2); mt.set_shader_parameter("room", 0.7)
			elif g.k == "cedars": mt.set_shader_parameter("ex", 0.95); mt.set_shader_parameter("room", 0.8)
		if q.id == "" and (g.h.begins_with("p_") or g.h.begins_with("q1_") or g.h.begins_with("q2_")):
			var sn = "m_" + mt.get_meta("sn"); mt.shader = sh(sn); mt.set_meta("sn", sn); mt.set_meta("leaf", g.t == "leaf"); flora.take(g.h, me, mt); grp.append(["", mt]); continue
		mi.material_override = mt; mi.layers = 1; mi.set_meta("g", {"h": g.h, "t": g.t, "m": g.m, "c": ckey(g) if g.h != "" and not g.has("pal") else ""}); add_child(mi)
		if g.h != "" and g.h != "show" and not g.h.begins_with("mod_") and not g.m in ["pane", "clearp"]:
			var ck = "*" if g.has("pal") else ckey(g)
			if ck != "":
				var q0 = [g.h, ck, mt, g, mi, {}]; for k in ["tex", "td", "tn", "rep", "col"]: q0[5][k] = mt.get_shader_parameter(k)
				coats.append(q0)
				if g.k == "" and not g.has("pal") and look.get(g.h, {}).has(ck): _coat(q0)
		grp.append([g.h, mt]); if own != "" and g.h == own: mine.append([mi, g, mt]); mi.visible = false; _court(mt); M.seen_key = null
		if q.id == "" and g.h != "" and g.h != "show": tn.append([mi, g.h])
		if g.m in ["sailw", "saild", "sailr"]:
			for h in q.R.houses: if h.id == g.h: spins.append([mi, Vector3(h.x, h.y, h.z) + SPIN[str(h.get("kind", h.id)).get_slice("~", 0)].rotated(Vector3.UP, h.a), Vector3(0, 0, 1).rotated(Vector3.UP, h.a)])
		if into != null: into.append(mi); mi.visible = false
		if holes.size() and g.t == "ground": mt.set_shader_parameter("fn_", holes.size()); mt.set_shader_parameter("fr_", holes)
		meshes.append([g.h, g.m, me])
		if g.t == "ground" and g.m in ["lawn", "bed", "drive", "walk", "desert", "meadow", "alpine", "gravel", "grav", "courtb", "courtg", "courtw"]: gmats.append(mt)
func _plain(g) -> Vector3:   # the color of a plain part
	var c = M._v(COL.get(g.m, [0.7, 0.69, 0.66]))
	if "#" in g.m: var hc = Color("#" + g.m.get_slice("#", 1)).srgb_to_linear(); c = Vector3(hc.r, hc.g, hc.b) * M._v(COL.get(g.m.get_slice("#", 0), [0.92, 0.92, 0.92]))   # a color, or a material with a tint
	var lk_ = look.get(g.h, {})
	if g.k != "" or lk_.has("ext." + g.m): var f = lk_.get(g.k if g.k != "" else "ext." + g.m, ["paint", "#f1efe9"]); var tc = Color(f[1] if f[1] != null else "#b08a6a").srgb_to_linear(); c = Vector3(tc.r, tc.g, tc.b) * 0.92
	return c
func sm(n: String) -> ShaderMaterial:   # a material that can change over when you walk into a house or out of it
	var m = ShaderMaterial.new(); m.shader = sh(n); m.set_meta("sn", n); return m
func build(m, bytes, lk, pos = null, hood = "", more = [], blt = []):   # more: [{b, id, h, far}] the houses on their lots; far: only the version seen from afar; blt: the pieces of road that are there
	t_ms = Time.get_ticks_msec(); own = hood; M = m; look = lk; cam = M.cam; packs = [_read(bytes)]; _town(packs[0]); var R = packs[0].R; deep = float(R.get("deep", SPD)); H = R.houses; H[0].g = float(H[0].y) - 0.12; H[0].up = 0.12; H[0].kind = "show"; var taken = {}; for k in ["models"]: if not R.has(k): R[k] = []
	for u in blt: built[u] = true
	for l in more: _row(l)
	for l in more:
		if l.id.length() != 2 and not LT.has(l.id): continue
		var q = _read(l.b, l.id, l.get("h", "")); q.far = l.get("far", false); packs.append(q); H.append_array(q.R.houses); packs_at[l.id] = q.R.houses[0].id; _cove(l.id, q.R.houses[0].get("lot", {}).get("cove", []))
		for k in ["sol", "floor", "lamps", "park"]: R[k].append_array(q.R[k])
		if q.R.has("models"): R.models.append_array(q.R.models)
		if q.R.has("hill"): hills.append([q.R.hill, q.T.affine_inverse(), q.T.origin.y])
		if q.R.has("mound"): mounds.append([q.R.mound, q.T.affine_inverse(), q.T.origin.y])
		if q.R.has("pit"): pits.append([q.R.pit, q.T.affine_inverse(), q.T.origin.y])
	b = packs[0].b; o0 = packs[0].o
	if own != "":
		visible = false; set_process(false)
		for h in H: if h.id == own: OX = Transform3D(Basis(Vector3.UP, h.a), Vector3(h.x, h.y, h.z))
		transform = OX.affine_inverse(); RenderingServer.global_shader_parameter_set("d_w", Projection(OX)); RenderingServer.global_shader_parameter_set("d_iw", Projection(transform))
		var gy = float(M.R.get("gy", -9.0)) + 0.03   # rooms that lie wholly below the lawn leave it as it is
		for q in M.RM: if q.lo.y < -0.6 and q.hi.y > gy and holes.size() < 8: holes.append(Vector4(q.lo.x, q.lo.z, q.hi.x, q.hi.z))
	for k in R.get("gate", {}): if not packs_at.has(k): R.sol.append_array(R.gate[k])   # an empty berth keeps its gate shut
	flr = R.get("floor", []); sun = M._v(R.sun); gr = R.ground
	var u0 = 0.604 - atan2(sun.x, -sun.z) / TAU; var sk = (M.tex["sky2"] if M.tex.has("sky2") else M.tex["sky"]).d; var S = sh("street")
	var dm = MeshInstance3D.new(); var sp = SphereMesh.new(); sp.radius = 900; sp.height = 1800; dm.mesh = sp; var skm = sm("streetsky"); skm.set_shader_parameter("t", sk); skm.set_shader_parameter("u0", u0); skm.render_priority = -20; dm.material_override = skm; dm.extra_cull_margin = 9999; add_child(dm); dome = dm
	var gl0 = _whole("glight", 3); base = {"lm": gl0, "t": sk, "u0": u0, "gr": Vector4(gr[0], gr[1], gr[2], gr[3]), "sun": sun}
	for w in 2:
		var tm = sm("town"); for k in [["t_lawn", "pic_lawn"], ["t_asph", "pic_asph"], ["t_conc", "concr"], ["t_grav", "pic_grav"], ["t_sand", "pic_sand"]]: tm.set_shader_parameter(k[0], M.tex[k[1]].d)
		for k in base: tm.set_shader_parameter(k, base[k])
		tm.set_shader_parameter("wild", w == 1); grp.append(["", tm]); gmats.append(tm)
		if holes.size(): tm.set_shader_parameter("fn_", holes.size()); tm.set_shader_parameter("fr_", holes)
		if w == 0: tmt = tm
		else: tmw = tm
	flora = Node3D.new(); flora.set_script(load("res://flora.gd")); add_child(flora); flora.setup(self, TOWN.place); sol0 = R.sol
	for q in packs:
		b = q.b; o0 = q.o; var c0 = get_child_count()
		await _groups(q, _img(q.R.atlas), gl0 if q.id == "" else _img(q.R.glight), sk, u0, S, taken)
		if q.id != "": lotn[q.id] = {"n": get_children().slice(c0), "far": q.far, "hi": []}
	flora.who()
	var se = MeshInstance3D.new(); var pm = PlaneMesh.new(); pm.size = Vector2(1300, 2600); pm.subdivide_width = 12; pm.subdivide_depth = 24; se.mesh = ArrayMesh.new(); var sa = pm.get_mesh_arrays(); var sv = sa[Mesh.ARRAY_VERTEX]
	for i in sv.size(): sv[i] = Vector3(sv[i].x - 673.5, -0.35, sv[i].z + 42.0)
	sa[Mesh.ARRAY_VERTEX] = sv; se.mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, sa); sea = sm("sea"); sea.render_priority = 2; sea.set_shader_parameter("t", sk); sea.set_shader_parameter("u0", u0); sea.set_shader_parameter("sun", sun); se.material_override = sea; add_child(se); grp.append(["", sea])
	if own != "":   # inside a boat the cabins below the waterline are dry
		var wl = -0.35 - OX.origin.y; var wb2 = M.RM.filter(func(r): return r.out == null and r.lo.y < wl and r.hi.y > wl - 0.3).slice(0, 16).map(func(r): return Vector4(r.lo.x - 0.13, r.lo.z - 0.13, r.hi.x + 0.13, r.hi.z + 0.13))
		if wb2.size() > 0 and OX.origin.x < -50.0: sea.set_shader_parameter("dn_", wb2.size()); wb2.resize(16); sea.set_shader_parameter("db_", PackedVector4Array(wb2.map(func(v): return v if v != null else Vector4())))
	lamps0 = R.get("lamps", []); refresh(); _near_lamps()
	gdat = {"sk": sk, "u0": u0, "S": S}
	if own == "": _blades(gl0); gmats.append(blades.material_override)
	yd = Node3D.new(); yd.set_script(load("res://yard.gd")); add_child(yd); yd.setup(self)
	for h in H: if LT.has(h.get("at", "")): M.wat.wells(self, h.id, self, h.id == own, Transform3D(Basis(Vector3.UP, h.a), Vector3(h.x, h.y, h.z)), LT[h.at].t == "r")
	if own != "":
		b = PackedByteArray(); packs = []; yd.set_process(false); _lit()
		visible = true; up = true; M.hood_up(); M.emit("hoodready", {"h": H, "park": R.get("park", [])}); return
	b = PackedByteArray(); packs = []; cam.far = 1000; cam.near = 0.2; cam.cull_mask = 1; cam.projection = Camera3D.PROJECTION_PERSPECTIVE; get_viewport().disable_3d = false
	_lit()
	if pos != null: start_at(pos)
	else: _home(); tgt = gt; dist = gd; yaw = gy; pitch = gp
	mods = R.get("models", []); _cam(); M.emit("streetready", {"h": H, "park": R.get("park", []), "models": mods, "built": built.keys()})
const SPD = 48.0
func _near_lamps(): var o3 = OX.origin if own != "" else gt; lps.sort_custom(func(a, c): return Vector2(a.x - o3.x, a.z - o3.z).length() < Vector2(c.x - o3.x, c.z - o3.z).length()); lamp_all = lps.slice(0, 24)
func _lit():
	for e in grp + ([[null, blades.material_override]] if blades else []): e[1].set_shader_parameter("lp", lamp_all); e[1].set_shader_parameter("ln", lamp_all.size())
func _smat(nm: String, tint):   # a piece's own material, in the daylight of the street
	var leaf = nm.ends_with("!"); var own = nm.begins_with("@"); var m = ShaderMaterial.new(); var rec = str(tint).begins_with("="); var tc = Color(str(tint).trim_prefix("=")).srgb_to_linear() if tint != null else Color.WHITE; var tv = Vector3(tc.r, tc.g, tc.b); var e = {}
	if own: var t = M.tex[nm.trim_prefix("@").trim_suffix("!")]; e = {"td": t.d, "tn": t.n, "tex": true, "own": true, "leaf": leaf, "rec": rec, "col": tv * (1.0 if tint == null or rec else 1.15)}
	else:
		var d = M.mats[nm]; e = {"rec": rec, "col": tv * 0.95 if rec else Vector3(d.c[0], d.c[1], d.c[2]) * tv, "rough": d.r, "metal": d.m, "fab": d.fab, "rep": maxf(d.rep, 0.01), "glow": d.get("glow", 0.0)}
		if d.has("glass"): m.render_priority = 5
		elif d.has("t"):
			var t = M.tex[d.t]; e.td = t.d; e.tex = true; e.pic = d.has("pic")
			if t.has("n"): e.tn = t.n
		if d.has("rg"): M._rug(e, d, tint, tc)
	m.shader = sh("nil" if not own and M.mats[nm].has("ink") else "yardg" if not own and M.mats[nm].has("glass") else "yard" if leaf else "yardf")
	if nm == "water": m.set_shader_parameter("wat", true)
	for k in e: m.set_shader_parameter(k, e[k])
	for k in base: m.set_shader_parameter(k, base[k])
	m.set_shader_parameter("lp", lamp_all); m.set_shader_parameter("ln", lamp_all.size()); m.set_shader_parameter("nt", nt); return m
func _piece(n, id, tint, f, on) -> Array:   # a thing standing outdoors, put together under n; gives back its materials
	on = on or M.inner.has(id)
	var a = M.assets[id]; var ms = []; var mi = MeshInstance3D.new(); mi.mesh = a.mesh; n.add_child(mi); mi.visibility_range_end = clampf(a.sp.length() * 40.0, 16.0, 160.0) if a.sp.length() < 4.0 else 0.0; var mn = M._main(a.mats, id)
	for i in a.mats.size():
		var nm = a.mats[i]; var own = nm.begins_with("@"); var m = _smat(f[nm][0] if f.has(nm) and not own else nm, f[nm][1] if f.has(nm) else tint if nm == mn or (own and not nm.ends_with("!") and mn.begins_with("@")) else null)
		if M.GLOW.has(nm): m.set_shader_parameter("glow", M.GLOW[nm] * 0.6 if on else 0.0)
		mi.set_surface_override_material(i, m); ms.append(m)
	if a.has("go"): M.clk.hang(a, mi, func(q): return _smat(q, null))
	if M.fires.has(id): var bf = M._burn(n, id, on, mi, true); if bf: bf.visibility_range_end = 90.0
	if M.wat.W.has(id): ms.append_array(M.wat.pour(n, id, on, mi, self).ms)
	if a.shw != null:
		var s = MeshInstance3D.new(); var pm = PlaneMesh.new(); pm.size = Vector2(a.shw[2], a.shw[3]); s.mesh = pm; var m = ShaderMaterial.new(); m.shader = sh("contact"); m.set_shader_parameter("t", a.sh); m.set_shader_parameter("g", 2.0); m.set_shader_parameter("ms_", 1.0); m.render_priority = 1; s.material_override = m; s.position = Vector3(a.shw[0] + a.shw[2] / 2, a.lo.y + 0.02, a.shw[1] + a.shw[3] / 2); n.add_child(s); s.visibility_range_end = mi.visibility_range_end if mi.visibility_range_end > 0.0 else 90.0
	return ms
var face = null   # after walking up to a model: turn to it and look down a little
var cart = null   # the golf cart
var mask = false   # asked for the models yet?
var modl = []
var mods = []   # the scale models in the showroom, rows as in _things
var gds = []; var gask = false   # garage doors: [node, shut, open, materials, how far up, going up, opened by itself]
func _gdoors(dt):
	for g in gds:
		if walk:
			var l = g[0].global_transform.affine_inverse() * gt; var e = absf(l.z) + maxf(0.0, absf(l.x) - 2.2) + absf(l.y - 1.6)
			if e < 15.0 and not gask: gask = true; M.emit("gnear", {})
			if e < 4.0 and not g[5]: g[5] = true; g[6] = true; M.emit("opened", {"o": true, "g": 1})
			elif e > 5.5 and g[5] and g[6]: g[5] = false; g[6] = false; M.emit("opened", {"o": false, "g": 1})
		var to = M.ROLL if g[5] else 0.0
		if g[4] == to: continue
		g[4] = move_toward(g[4], to, dt * 1.5); M.wake = 20; g[1].visible = g[4] < M.ROLL; g[2].visible = not g[1].visible
		for m in g[3]: m.set_shader_parameter("roll", g[4])
const GDS = {"splt": Vector2(3.05, 2.125), "onda": Vector2(2.65, 2.225), "colon": Vector2(2.65, 2.225), "hoop": Vector2(5.05, 2.375)}   # one-car garage doors: how wide and high on the street
func _garage(w, hm):
	var n = Node3D.new(); var id = str(w.e[1]).trim_suffix("_o"); var t = w.e[5]; add_child(n); things.append(n)
	if not M.assets.has(id) or not M.assets.has(id + "_o"): return
	n.transform = Transform3D(Basis(Vector3.UP, hm.a), Vector3(hm.x, hm.y, hm.z)) * Transform3D(Basis(Quaternion(t[0], t[1], t[2], t[3]).normalized()), M._v(w.e[3])) * Transform3D(Basis.from_scale(Vector3(GDS.get(hm.get("kind", hm.id), Vector2(4.75, 2.225)).x / (3.02 if id.begins_with("drgas") else 4.68), GDS.get(hm.get("kind", hm.id), Vector2(4.75, 2.225)).y / 2.2, 1)), Vector3.ZERO)   # as wide as its opening, and a little over
	var a = Node3D.new(); var b2 = Node3D.new(); n.add_child(a); n.add_child(b2); var f = w.e[9] if w.e.size() > 9 and w.e[9] != null else {}; var ms = _piece(a, id, w.e[2], f, false); var up = str(w.e[1]).ends_with("_o"); tmat.append_array(ms + _piece(b2, id + "_o", w.e[2], f, false)); a.visible = not up; b2.visible = up
	var rm = []; for i in ms.size(): if not M.assets[id].mats[i] in ["steel", "alu"]: rm.append(ms[i])
	gds.append([n, a, b2, rm, M.ROLL if up else 0.0, up, false])
var seats = []
func if_seat(n, id): if M.pose.kind(id): seats.append([n, id, -1 - seats.size()])
func _seats() -> Array: return seats + yd.it.keys().filter(func(u): return M.pose.kind(yd.it[u].id) and M.assets.has(yd.it[u].id)).map(func(u): return [yd.it[u].n, yd.it[u].id, u])
func sit(d):
	if not walk or (cart and cart.on): return
	for q in _seats(): if q[2] == int(d.get("u", 0)): goal = null; way = []; gy = M.pose.sit(q[0], q[1], Vector3(gt.x, fy, gt.z), gy); gp = 0.05 if M.pose.seat == null or M.pose.seat.k != 2 else -0.12; return
const HELM = preload("res://helm.gd")
func _afloat(q, n) -> float:   # a boat lies in the water where it was left, or where it belongs if there is no water any more
	var y = hlm().afloat(q[0], n.position)
	if y < -90.0 and q.size() > 7: n.position = M._v(q[7]); n.rotation = Vector3(0, q[7][3], 0); y = hl.hm_.afloat(q[0], n.position)
	if y > -90.0: n.position.y = y
	return y if y > -90.0 else 99.0
func _things(L, more_ = false):   # [id, [x, y, z], turn, color] in the street, or {h: house, e: a saved row of that house}: whatever stands outside
	if not more_:
		if cart and cart.on and cart.nd != cart: cart.get_out()   # it is about to be laid out anew
		for q in things: q.queue_free()
		things = []; seats = []; tmat = []; tbox = []; gds = []
		if cart: cart.keep()
	var more = []
	for w in L:
		var q = w; var f = {}; var on = false; var hm = null
		if w is Dictionary:
			var e = w.e; q = [e[1], e[3], 0.0, e[2]]; f = e[9] if e.size() > 9 and e[9] != null else {}; on = e.size() > 8 and int(e[8]) == 1
			for h in H: if h.id == w.h: hm = h
			if hm == null: continue
			if str(q[0]).begins_with("drga"): _garage(w, hm); continue
		if not M.assets.has(q[0]): continue
		var a = M.assets[q[0]]; var n = Node3D.new(); n.position = M._v(q[1]); n.rotation.y = q[2]; var tilt = hm == null and q.size() > 4
		if tilt: n.rotation.x = q[4]   # parked on a slope
		if hm == null and q.size() > 6 and not tilt and not HELM.W.has(q[0]): var fl = _floor(n.position, n.position.y); if fl < 90.0 and fl > n.position.y: n.position.y = fl   # a car never stands lower than the floor under it
		var boat = 99.0
		if hm == null and q.size() > 6 and HELM.W.has(q[0]): boat = _afloat(q, n)
		if hm == null and q.size() > 6: n.set_meta("key", q[6]); n.set_meta("id", q[0])   # a car: this is how it is known when it has been driven elsewhere
		var big = float(q[5]) if hm == null and q.size() > 5 else 1.0; n.scale = Vector3.ONE * big; if_seat(n, q[0])
		if hm != null: var t = w.e[5]; n.transform = Transform3D(Basis(Vector3.UP, hm.a), Vector3(hm.x, hm.y, hm.z)) * Transform3D(Basis(Quaternion(t[0], t[1], t[2], t[3]).normalized()), n.position)
		var flat = n.basis.y.y > 0.99
		if on and M.LAMPS.has(q[0]) and M.LAMPS[q[0]][0] != null: var lq = n.transform * M.LAMPS[q[0]][0]; more.append(Vector4(lq.x, lq.y, lq.z, 0.5))
		var mi = MeshInstance3D.new(); mi.mesh = a.mesh; n.add_child(mi); mi.visibility_range_end = clampf(a.sp.length() * big * (44.0 if n.has_meta("key") else 24.0), 14.0, 210.0) if a.sp.length() < 6.0 else 0.0; add_child(n); things.append(n); var mn = M._main(a.mats, q[0])
		for i in a.mats.size():
			var nm = a.mats[i]; var own = nm.begins_with("@"); var m = _smat(f[nm][0] if f.has(nm) and not own else nm, f[nm][1] if f.has(nm) else q[3] if nm == mn or (own and not nm.ends_with("!") and mn.begins_with("@")) else null)
			if M.GLOW.has(nm): m.set_shader_parameter("glow", M.GLOW[nm] * 0.6 if on else 0.0)
			mi.set_surface_override_material(i, m); tmat.append(m)
			if hm != null and WXS.dry(w.h, M._v(w.e[3])): m.set_shader_parameter("cov", 1.0)
			if hm == null and q.size() == 6: m.set_shader_parameter("cov", 1.0); m.set_shader_parameter("room", 1.0)
			if hm == null and q.size() > 6: m.set_shader_parameter("veh", 1.0)
		if M.fires.has(q[0]): var bf = M._burn(n, q[0], on, mi, true); if bf: bf.visibility_range_end = 90.0
		if M.wat.W.has(q[0]): tmat.append_array(M.wat.pour(n, q[0], on, mi, self).ms)
		if boat < 90.0 and hm == null: pass
		elif a.shw != null and (hm == null and q[1][1] < hill(n.position) + 0.15 and flat or hm != null and q[1][1] < 0.1 and flat or tilt):
			var s = MeshInstance3D.new(); var pm = PlaneMesh.new(); pm.size = Vector2(a.shw[2], a.shw[3]); s.mesh = pm; var m = ShaderMaterial.new(); m.shader = sh("contact"); m.set_shader_parameter("t", a.sh); m.set_shader_parameter("g", 2.0); m.set_shader_parameter("ms_", 1.0); m.render_priority = 1; s.material_override = m; s.visibility_range_end = mi.visibility_range_end; s.position = Vector3(a.shw[0] + a.shw[2] / 2, a.lo.y + 0.02, a.shw[1] + a.shw[3] / 2); n.add_child(s)
		if hm != null:   # the same rules as indoors: under a parasol is fine, through a table is not
			if q[1][1] < 0.5:
				var tw = hm.a + float(w.e[4]); var cl = M._solid({"k": "f", "id": q[0], "n": n, "tip": Basis(Vector3.UP, tw).inverse() * n.basis}, hm.y)
				if cl != null and not cl.is_empty():
					var r2 = 0.0
					for k in cl: r2 = maxf(r2, Vector2(k).length())
					tbox.append([Transform3D(Basis(Vector3.UP, tw), n.position).affine_inverse(), cl, r2 * M.CELL + 0.3, hm.y])
		elif (flat or tilt) and a.sp.y > 0.32: tbox.append([n.global_transform.affine_inverse(), AABB(a.lo, a.sp)]); n.set_meta("tb", tbox[-1])
	porch = more if not more_ else porch + more; yd.lamps(true); hulls()
var porch = []   # lit lamps on the porches and terraces of the houses, in the street's own frame
var lamp_now = []
func relight():
	var al = lamp_now if lamp_now else lamp_all
	for m in tmat + grp.map(func(e): return e[1]) + ([blades.material_override] if blades else []): m.set_shader_parameter("lp", al); m.set_shader_parameter("ln", al.size())
func _glows(L):
	if glow: glow.queue_free()   # soft light round every lamp at night
	var q = QuadMesh.new(); q.size = Vector2.ONE * 2.6; var mm = MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.mesh = q; L = L.filter(func(e): return e[4] > 0); mm.instance_count = L.size()
	for i in L.size(): mm.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3.ONE * minf(float(L[i][4]), 1.0)), Vector3(L[i][0], L[i][1], L[i][2])))
	var mt; mt = sm("glow"); mt.set_shader_parameter("nt", nt); glow = MultiMeshInstance3D.new(); glow.multimesh = mm; glow.material_override = mt; glow.visible = nt > 0.02; add_child(glow)
var day2 = {"t": 0.3, "b": 0.0, "w": 0.0, "k": 1.0}
const HOURS = [[0.0, Vector3(0.80, 0.58, 0.38), Vector3(0.72, 0.70, 0.74), Vector3(0.92, 0.80, 0.74), Vector3(0.40, 0.22, 0.10)], [0.3, Vector3.ONE, Vector3.ONE, Vector3.ONE, Vector3.ZERO], [0.62, Vector3(0.85, 0.42, 0.18), Vector3(0.62, 0.52, 0.50), Vector3(0.80, 0.55, 0.42), Vector3(0.80, 0.30, 0.08)], [0.8, Vector3(0.10, 0.05, 0.05), Vector3(0.28, 0.28, 0.36), Vector3(0.22, 0.22, 0.34), Vector3(0.25, 0.10, 0.10)], [1.0, Vector3.ZERO, Vector3.ONE * 0.15, Vector3.ONE * 0.1, Vector3.ZERO]]   # when, sun, open sky, what the sky shows, glow along the horizon
func _light(d):   # the same sliders as indoors: time of day, brightness, warmth, lamps
	var t = clampf(d.t, 0.0, 1.0); var i = 0
	while i < HOURS.size() - 2 and t > HOURS[i + 1][0]: i += 1
	var a = HOURS[i]; var c = HOURS[i + 1]; var f = clampf((t - a[0]) / (c[0] - a[0]), 0.0, 1.0); var nm = ["", "d_sun", "d_amb", "d_sky", "d_hz"]; var w = float(d.w)
	for k in range(1, 5): RenderingServer.global_shader_parameter_set(nm[k], a[k].lerp(c[k], f))
	if M.WX: for q in [["d_sun", 1, Vector3.ONE * M.WX.sun()], ["d_amb", 2, M.WX.open_sky()], ["d_hz", 4, Vector3.ONE * (1.0 - M.WX.cl)]]: RenderingServer.global_shader_parameter_set(q[0], a[q[1]].lerp(c[q[1]], f) * q[2])
	var ox = Vector3(1.0 + 0.16 * w, 1.0 + 0.01 * w, 1.0 - 0.26 * w) * pow(2.0, float(d.b) * 1.3); RenderingServer.global_shader_parameter_set("d_out", ox)
	if M.WX: M.WX.ex = ox
	day2 = d; lampk = 0.0 if d.get("off") else float(d.k); RenderingServer.global_shader_parameter_set("d_lit", minf(lampk, 1.3)); nt2 = smoothstep(0.62, 0.94, t); nt = nt2; _night(nt); yd.lamps(true)
func _night(v):
	nt = v; var m = [dome.material_override, glow.material_override] + ([blades.material_override] if blades else []) + grp.map(func(e): return e[1]) + tmat
	for e in m: e.set_shader_parameter("nt", v)
	yd.night(v); glow.visible = v > 0.02; M.wake = 20
var swt = 0.0
func _stream(dt):   # the houses near you in full, the others as seen from down the street
	swt += dt
	if swt < 0.35 or (own != "" and not walk): return
	swt = 0.0; var L = lotn.keys().filter(func(k): return lotn[k].far and k != adrift)
	if L.is_empty() or (grow and grow.on): return
	var z = {}
	for k in L: var o = LT[k].mid if LT.has(k) else Vector3(-80, 0, pz); z[k] = (Vector2(tgt.x - o.x, tgt.z - o.z).length() + Vector2(cam.position.x - o.x, cam.position.z - o.z).length()) * 0.5 - (7.0 if lotn[k].hi.size() else 0.0)
	L.sort_custom(func(p, q): return z[p] < z[q]); var most = full if dist < 90.0 or walk else 0
	for i in L.size():
		var e = lotn[L[i]]; var w = i < most and z[L[i]] < 80.0
		if w and e.hi.is_empty() and not asked.has(L[i]): asked[L[i]] = 1; M.emit("lotwant", {"id": L[i]})
		elif not w and e.hi.size() and i >= most: _swap(L[i], false)
	if queue.size() and not busy and queue[0].id != adrift: _hi(queue.pop_front())
func _hi(l):
	busy = true; var e = lotn[l.id]; var q = _read(l.b, l.id, packs_at[l.id]); b = q.b; o0 = q.o; t_ms = Time.get_ticks_msec(); var g0 = grp.size(); var m0 = meshes.size(); var k0 = gmats.size(); var N = []
	await _groups(q, _img(q.R.atlas), _img(q.R.glight), gdat.sk, gdat.u0, gdat.S, {}, N)
	b = PackedByteArray(); e.hi = N; e.g = grp.slice(g0); e.m = meshes.slice(m0); e.k = gmats.slice(k0); busy = false
	for g in e.g: g[1].set_shader_parameter("nt", nt); g[1].set_shader_parameter("lp", lamp_all); g[1].set_shader_parameter("ln", lamp_all.size())
	for n in e.n: n.visible = false
	for n in N: n.visible = true
	var h = packs_at[l.id]; meshes = meshes.filter(func(k): return k[0] != h or k in e.m); yd.renew(h); M.wake = 20
var reel = -1.0
func _film(x):   # the next picture of a film, x seconds in
	if reel < 0.0:
		Engine.time_scale = 0.08; if grow and grow.boat and grow.road <= 0.0: grow.film(grow.end + 0.01)
		if grow == null and sailk != "": sailin(sailk)
		M.emit("reel", {"end": grow.end if grow else 11.4, "road": grow.road if grow else 0.0})
	var d = x - maxf(reel, 0.0); reel = x; M.wake = 30
	if grow: grow.film(x)
	elif sail >= 0.0: _sail(d)
var sailk = ""; var sail = -1.0; var sails = []; var sailh = ""
const GANG = {"yach": [-5.2, -3.6, 3.735, 6.3, -2.05, 2.40], "sailb": [4.8, 6.0, 2.80, 4.2, -0.78, 1.20], "hbot": [2.3, 3.7, 3.075, 4.1, 0.0, 0.98]}   # the gangway of each boat: from x to x, from the hull outward to z, how far it goes down and how long it is
var gwy = []; var gwt = 0.0; var adrift = ""; var pivs = {}; var ropes = []
func _gangway(u):   # it slides out of the side of the boat, along its own slope
	var g = GANG[gwy[0][3]]; var h = gwy[0][2]; var d = (1.0 - u) * (g[5] + 0.12); var v = Vector3(0, -g[4] / g[5] * d, -d).rotated(Vector3.UP, h.a); var mv = gwy[0][4].position - gwy[0][4].get_meta("s0")
	for w in gwy:
		w[0].visible = u > 0.0; w[0].position = w[4].position + v; w[1].set_shader_parameter("ba_", PackedVector3Array([Vector3(g[0], -4.0, g[2] + 0.004 + d)])); w[1].set_shader_parameter("bb_", PackedVector3Array([Vector3(g[1], 3.0, g[3] + 0.3)]))
	if u >= 1.0:
		_gangoff()
func _gangoff():   # one whole boat again
	for w in gwy:
		if is_instance_valid(w[0]): w[0].queue_free()
		w[5].set_shader_parameter("bn_", 0); w[5].shader = w[6]
	gwy = []
func _gangset():   # the boat without its gangway, and the gangway by itself
	for n in sails: if n.has_meta("g") and n.get_meta("g").h == "" and n.visible: n.visible = false; ropes.append(n)   # the lines are made fast once it lies at the pier
	var h = null; for q in H: if q.id == sailh: h = q
	var k = sailh.split("~")[0]; if h == null or not GANG.has(k): return
	var g = GANG[k]; var hv = Vector4(h.x, h.y, h.z, h.a)
	for n in sails:
		if not n is MeshInstance3D or not n.has_meta("g") or n.get_meta("g").h == "" or not n.material_override is ShaderMaterial: continue
		var m0 = n.material_override; var s0 = m0.shader; var c = MeshInstance3D.new(); c.mesh = n.mesh; var m = m0.duplicate(); m.shader = grow_roll.boxed(s0, shc); c.material_override = m; n.get_parent().add_child(c); c.visible = false; m0.shader = m.shader
		for x in [[m, 1.0], [m0, -1.0]]: x[0].set_shader_parameter("ba_", PackedVector3Array([Vector3(g[0], -4.0, g[2] + 0.004)])); x[0].set_shader_parameter("bb_", PackedVector3Array([Vector3(g[1], 3.0, g[3] + 0.3)])); x[0].set_shader_parameter("bn_", 1); x[0].set_shader_parameter("bm_", x[1]); x[0].set_shader_parameter("bh_", hv)
		gwy.append([c, m, h, k, n, m0, s0])
const grow_roll = preload("res://roll.gd")
func _moor():
	for n in ropes: if is_instance_valid(n): n.visible = true
	ropes = []
func pivot(h) -> Node3D:   # a large boat can be taken hold of there
	if not pivs.has(h.id) or not is_instance_valid(pivs[h.id]): var n = Node3D.new(); add_child(n); n.transform = Transform3D(Basis(Vector3.UP, h.a), Vector3(h.x, h.y, h.z)); pivs[h.id] = n
	return pivs[h.id]
func aboard(h) -> Array:   # what stands on its decks
	var o = []; var r = h.lot.bb
	for n in things:
		var l = (n.position - Vector3(h.x, h.y, h.z)).rotated(Vector3.UP, -h.a)
		if l.x > float(r[0]) - 0.7 and l.x < float(r[1]) + 0.7 and l.z > float(r[2]) - 0.7 and l.z < float(r[3]) + 0.7: o.append(n)
	if yd.root.has(h.id): o.append(yd.root[h.id])
	return o
func _sail(dt):   # a new boat comes in from the sea to its berth, and only then puts out its gangway
	if sail >= 1.0:
		gwt += dt / 2.2; M.wake = 20
		if gwt > 0.1: _moor()
		if gwy.size() and is_instance_valid(gwy[0][4]): _gangway(smoothstep(0.12, 1.0, minf(gwt, 1.0)) if gwt < 1.0 else 1.0)
		if gwt >= 1.0 or gwy.is_empty(): _gangoff(); sail = -1.0; M.emit("sailed", {})
		return
	sail = minf(sail + dt / 9.0, 1.0); var k = 1.0 - sail; k = k * k * k
	var bx = null
	for q in H: if q.id == sailh: bx = q
	if bx != null:   # what stands on its decks comes along; what belongs to the other boat stays where it is
		for n in things:
			if n.has_meta("s1"): continue
			var l = (n.position - Vector3(bx.x, bx.y, bx.z)).rotated(Vector3.UP, -bx.a); n.set_meta("s1", true); var r = bx.lot.bb
			if l.x > float(r[0]) - 0.7 and l.x < float(r[1]) + 0.7 and l.z > float(r[2]) - 0.7 and l.z < float(r[3]) + 0.7: sails.append(n)
		if yd.root.has(sailh) and not yd.root[sailh] in sails: sails.append(yd.root[sailh])
	var side = 0.0 if bx == null else (10.0 if bx.z > pz else -10.0)   # it keeps clear of the boats already there and comes alongside last
	for n in sails:
		if not is_instance_valid(n): continue
		if not n.has_meta("s0"): n.set_meta("s0", n.position)
		n.position = n.get_meta("s0") + Vector3(-70.0 * k, 0.03 * sin(sail * 40.0) * k, side * smoothstep(0.0, 0.034, k))
	M.wake = 20
func sailin(k):
	sailk = k; sail = 0.0; sailh = packs_at.get(k, ""); var e = lotn.get(k, {"n": [], "hi": []}); sails = e.n + e.hi
	for n in things: if n.has_meta("s1"): n.remove_meta("s1")
	_gangoff(); _moor(); gwt = 0.0; _gangset(); _sail(0.0)
func _swap(id, _on):   # far enough away again: the light version comes back and the memory with it
	var e = lotn[id]
	for n in e.hi: n.queue_free()
	for n in e.n: n.visible = true
	grp = grp.filter(func(g): return not g in e.g); gmats = gmats.filter(func(g): return not g in e.k); e.hi = []; asked.erase(id); M.wake = 20
func _whole(key, ch) -> ImageTexture:   # the light, or the lawn, of the whole town in one picture, with that of every lot turned to where it lies
	var d = TOWN[key]; var w = int(d[0]); var h = int(d[1]); var o: PackedByteArray = packs[0].b.slice(packs[0].o + int(d[2]), packs[0].o + int(d[2]) + w * h * ch); var sx = (gr[2] - gr[0]) / w; var sz = (gr[3] - gr[1]) / h
	for q in packs:
		if q.id == "" or not LT.has(q.id) or not q.R.has(key): continue
		var e = q.R[key]; var W = int(e[0]); var Hh = int(e[1]); var B: PackedByteArray = q.b; var so = q.o + int(e[2]); var G = q.G; var l = LT[q.id]; var x0 = 6.9; var x1 = minf(l.dp, maxf(absf(G[0]), absf(G[2])) - 0.6); var hz = minf(l.hw, G[3] - 0.4); var c = l.T.basis.x.x; var s = -l.T.basis.x.z; var ox = l.x; var oz = l.z
		var P = [l.T * Vector3(l.s * x0, 0, -hz), l.T * Vector3(l.s * x0, 0, hz), l.T * Vector3(l.s * x1, 0, -hz), l.T * Vector3(l.s * x1, 0, hz)]; var a = P[0]; var z = P[0]
		for p in P: a = a.min(p); z = z.max(p)
		var kx = W / (G[2] - G[0]); var kz = Hh / (G[3] - G[1])
		for j in range(maxi(0, int((a.z - gr[1]) / sz)), mini(h, int((z.z - gr[1]) / sz) + 1)):
			var pz_ = gr[1] + (j + 0.5) * sz - oz
			for i in range(maxi(0, int((a.x - gr[0]) / sx)), mini(w, int((z.x - gr[0]) / sx) + 1)):
				var px = gr[0] + (i + 0.5) * sx - ox; var lx = px * c - pz_ * s; var lz = px * s + pz_ * c; var ax = lx * l.s
				if ax < x0 or ax > x1 or lz < -hz or lz > hz: continue
				var k = so + (clampi(int((lz - G[1]) * kz), 0, Hh - 1) * W + clampi(int((lx - G[0]) * kx), 0, W - 1)) * ch; var t = (j * w + i) * ch
				if ch == 1: o[t] = B[k]
				else: o[t] = B[k]; o[t + 1] = B[k + 1]; o[t + 2] = B[k + 2]
	if ch == 1:   # nothing grows on the water of an inlet
		for k in coves:
			var r = coves[k][0].grow(1.2); var a = LT[k].T * Vector3(r.position.x, 0, r.position.y); var z = a
			for e in [Vector2(r.end.x, r.position.y), r.end, Vector2(r.position.x, r.end.y)]: var p = LT[k].T * Vector3(e.x, 0, e.y); a = a.min(p); z = z.max(p)
			for j in range(maxi(0, int((a.z - gr[1]) / sz)), mini(h, int((z.z - gr[1]) / sz) + 1)):
				for i in range(maxi(0, int((a.x - gr[0]) / sx)), mini(w, int((z.x - gr[0]) / sx) + 1)):
					if o[j * w + i] == 0: continue
					var q = LT[k].inv * Vector3(gr[0] + (i + 0.5) * sx, 0, gr[1] + (j + 0.5) * sz)
					for m in [0.0, 0.5, 1.0]: if Geometry2D.is_point_in_polygon(Vector2(q.x - m * signf(q.x), q.z), coves[k][1]): o[j * w + i] = 0; break   # and where the quay wall was
	return ImageTexture.create_from_image(Image.create_from_data(w, h, false, Image.FORMAT_RGB8 if ch == 3 else Image.FORMAT_L8, o))
func _blades(gl):   # real blades of grass near the player
	var gi = _whole("gmask", 1)
	var gm = gi; var r = RandomNumberGenerator.new(); r.seed = 7
	var P = PackedVector3Array(); var U = PackedVector2Array()
	for i in 7:
		var a = r.randf() * TAU; var o = Vector3(r.randf_range(-0.07, 0.07), 0, r.randf_range(-0.07, 0.07)); var w = Vector3(cos(a), 0, sin(a)) * r.randf_range(0.0022, 0.0038); var h = r.randf_range(0.030, 0.062); var t = Vector3(r.randf_range(-0.03, 0.03), h, r.randf_range(-0.03, 0.03))
		P.append_array([o - w, o + w, o + t]); U.append_array([Vector2(0, 0), Vector2(1, 0), Vector2(0.5, 1)])
	var a = []; a.resize(Mesh.ARRAY_MAX); a[Mesh.ARRAY_VERTEX] = P; a[Mesh.ARRAY_TEX_UV] = U; var me = ArrayMesh.new(); me.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a); var mm = MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.mesh = me; mm.instance_count = 7000
	for i in mm.instance_count: mm.set_instance_transform(i, Transform3D(Basis(Vector3.UP, r.randf() * TAU).scaled(Vector3.ONE * r.randf_range(0.8, 1.3)), Vector3(r.randf() * 13.0, 0, r.randf() * 13.0)))
	var mt = sm("blades"); mt.set_shader_parameter("hg", ImageTexture.create_from_image(Image.create_from_data(hw, hh, false, Image.FORMAT_RG8, hb))); mt.set_shader_parameter("lm", gl); mt.set_shader_parameter("gm", gm); mt.set_shader_parameter("gr", Vector4(gr[0], gr[1], gr[2], gr[3]))
	blades = MultiMeshInstance3D.new(); blades.multimesh = mm; blades.material_override = mt; blades.custom_aabb = AABB(Vector3(-100, -5, -400), Vector3(600, 80, 900)); add_child(blades)
func _finish(mt, f):
	if not M.mats.has(f[0]) or not M.tex.has(M.mats[f[0]].get("t", "")): f = ["paint", f[1]]
	var d = M.mats[f[0]]; var c = Color(f[1]).srgb_to_linear() if f[1] != null else Color.WHITE; mt.set_shader_parameter("tex", true); mt.set_shader_parameter("td", M.tex[d.t].d); mt.set_shader_parameter("tn", M.tex[d.t].n); mt.set_shader_parameter("rep", d.rep); mt.set_shader_parameter("col", Vector3(c.r * d.c[0], c.g * d.c[1], c.b * d.c[2]))
func _wd(h, p: Vector3) -> Vector3: return Vector3(h.x, h.y, h.z) + p.rotated(Vector3.UP, h.a)
func way_out(h) -> float: return h.a + (PI if h.has("lot") and h.lot.has("turn") else 0.0)   # which way you go from the house to the road: some homes look onto the water behind them
func start_at(f):   # where you came out of the house, or by the front path looking back at the street
	var id = f.h if f is Dictionary else f
	for h in H:
		if h.id == id:
			var d = Vector3(sin(way_out(h)), 0, cos(way_out(h))); gt = Vector3(h.door[0], 1.62, h.door[1]) + d * 1.6; gy = way_out(h) + PI; fy = _floor(gt, hill(gt) + 0.2); fy = hill(gt) if fy > 90.0 else fy; gt.y = fy + 1.62
			if f is Dictionary and f.has("p"):
				var p = _wd(h, Vector3(f.p[0], 0, f.p[1])); var y = _floor(p, h.y + 0.05)
				if not _blocked(p, y): gt = Vector3(p.x, y + 1.62, p.z); fy = y; gy = h.a + f.yaw
			tgt = gt; yaw = gy; walk = true; M.pose.reset(); gp = 0.0; pitch = 0.0; return
func mound(p: Vector3) -> float:   # how high the earth lies over a house that is built into a hill; far down where there is none
	for e in mounds:
		var q = e[0]; var l = e[1] * Vector3(p.x, 0, p.z); var x = (l.x - q[0]) / q[2]; var z = (l.z - q[1]) / q[2]
		if x < 0.0 or z < 0.0 or x >= q[3] - 1 or z >= q[4] - 1: continue
		var w = int(q[3]); var n = q[5][roundi(z) * w + roundi(x)]
		if n < -900: continue
		var i = int(x); var j = int(z); var k = j * w + i; x -= i; z -= j; var v = [q[5][k], q[5][k + 1], q[5][k + w], q[5][k + w + 1]].map(func(u): return n if u < -900 else u)
		return e[2] + lerpf(lerpf(v[0], v[1], x), lerpf(v[2], v[3], x), z) * 0.01
	return -99.0
func top(p: Vector3) -> float: return maxf(hill(p), mound(p))   # the ground, or the grass on such a house
func pit(p: Vector3) -> bool:   # below the land, on a ramp or in the garage under a house
	for e in pits:
		var l = e[1] * Vector3(p.x, 0, p.z)
		for q in e[0]: if l.x >= q[0] and l.x <= q[1] and l.z >= q[2] and l.z <= q[3] and minf(q[4], q[5]) < -1.0 and p.y < e[2] - 1.0: return true
	return false
func hill(p: Vector3) -> float:   # how high the ground is, on the hilly lots too
	if in_cove(p): return RIV
	for e in pits:   # a ramp cut into the land, and the garage it leads to
		var l = e[1] * Vector3(p.x, 0, p.z)
		for q in e[0]:
			if l.x >= q[0] and l.x <= q[1] and l.z >= q[2] and l.z <= q[3]: return e[2] + lerpf(q[4], q[5], (l.x - q[0]) / (q[1] - q[0]))
	var h0 = ht(p.x, p.z)
	for e in hills:
		var q = e[0]; var l = e[1] * Vector3(p.x, 0, p.z); var x = (l.x - q[0]) / q[2]; var z = (l.z - q[1]) / q[2]
		if x < 0.0 or z < 0.0 or x >= q[3] - 1 or z >= q[4] - 1: continue
		var i = int(x); var j = int(z); var w = int(q[3]); var k = j * w + i; x -= i; z -= j; return maxf(h0, e[2] + lerpf(lerpf(q[5][k], q[5][k + 1], x), lerpf(q[5][k + w], q[5][k + w + 1], x), z) * 0.01 + 0.03)
	return h0
func _floor(p: Vector3, y: float) -> float:   # what is underfoot, no more than a step up from height y
	var best = hill(p); var dk = -99.0
	if mounds.size():
		var mo = mound(p)
		if mo > best:
			if mo > y + 0.36: return 99.0
			best = mo
	for s in (flrb.get(cell(p), []) + yd.ramps if yd.ramps.size() else flrb.get(cell(p), [])):
		if s.size() > 9 and not _on(s[9] if s[9][0] == "m" else "s" + s[9]): continue   # a bridge that is not there yet, or a footbridge that has made room for one
		var x = p.x - s[0]; var z = p.z - s[1]; var c = cos(s[2]); var q = sin(s[2]); var lx = x * c - z * q; var lz = x * q + z * c
		if lx > s[3] and lx < s[4] and lz > s[5] and lz < s[6]:
			var h = lerpf(s[7], s[8], (lz - s[5]) / (s[6] - s[5]))
			if h <= y + 0.36: dk = maxf(dk, h)
			elif h < y + 1.7: return 99.0   # the side of a porch: no way through
	return dk if dk > best or (dk > best - 0.8 and wet(p)) else best   # steps that go down into the water are lower than the bank they cut through
func _deck(p: Vector3, y: float) -> bool:   # standing on something built: steps, a landing, a dock
	for s in (flrb.get(cell(p), []) + yd.ramps if yd.ramps.size() else flrb.get(cell(p), [])):
		if s.size() > 9 and not _on(s[9] if s[9][0] == "m" else "s" + s[9]): continue
		var x = p.x - s[0]; var z = p.z - s[1]; var c = cos(s[2]); var q = sin(s[2]); var lx = x * c - z * q; var lz = x * q + z * c
		if lx > s[3] and lx < s[4] and lz > s[5] and lz < s[6] and absf(lerpf(s[7], s[8], (lz - s[5]) / (s[6] - s[5])) - y) < 0.1: return true
	return false
var push = 0.0; var prn = null   # footprints and tracks in the snow
var pmat = {}; var peeps = {}
func _peep(id):   # the rooms of one house, put behind its windows
	if not pmat.has(id): return
	for k in floors.get(id, {}): for m in pmat[id]: if is_instance_valid(m): _floors(id, k, m)
	if not peeps.has(id): return
	var q = peeps[id]
	for h in H:
		if h.id != id: continue
		for m in pmat[id]:
			if not is_instance_valid(m): continue
			m.set_shader_parameter("see", q.t); m.set_shader_parameter("rlo", q.lo); m.set_shader_parameter("rhi", q.hi); m.set_shader_parameter("at", Vector4(h.x, h.y, h.z, h.a)); m.set_shader_parameter("rn", q.lo.size())
var floors = {}   # a tall building: house -> part of it -> [its rooms, from height, to height]. The windows of those floors are drawn by a pass of their own
func _floors(id, k, m):
	var h = H.filter(func(x): return x.id == id); if h.is_empty(): return
	h = h[0]; var q = floors[id][k]; var n = m; var one = null
	while n.next_pass: n = n.next_pass; if n.get_meta("fl", "") == k: one = n
	if one == null: one = m.duplicate(); one.next_pass = null; one.set_meta("fl", k); n.next_pass = one; grp.append([id, one])
	var at = Vector4(h.x, h.y, h.z, h.a); one.set_shader_parameter("see", q[0].t); one.set_shader_parameter("rlo", q[0].lo); one.set_shader_parameter("rhi", q[0].hi); one.set_shader_parameter("rn", q[0].lo.size()); one.set_shader_parameter("at", at); one.set_shader_parameter("yb", Vector3(q[1], q[2], 1)); m.set_shader_parameter("at", at)
	var a = 1e9; var b = -1e9
	for e in floors[id].values(): a = minf(a, e[1]); b = maxf(b, e[2])
	m.set_shader_parameter("yb", Vector3(a, b, 2))
func _peek(d):
	var im = Image.create_from_data(int(d.w), int(d.t), false, Image.FORMAT_RGBA8, M.buf(d.b)); im.convert(Image.FORMAT_RGB8)
	im.generate_mipmaps(); var lo = PackedVector3Array(); var hi = PackedVector3Array()
	for r in d.r: lo.append(M._v(r[0])); hi.append(M._v(r[1]))
	var e = {"t": ImageTexture.create_from_image(im), "lo": lo, "hi": hi}
	if d.get("y") != null: floors[d.h] = floors.get(d.h, {}); floors[d.h]["%.1f" % float(d.y[0])] = [e, float(d.y[0]), float(d.y[1])]
	else: peeps[d.h] = e
	_peep(d.h)
func cmd(d):
	M.wake = 30
	if M.pose.seat != null and (d.has("at") or d.has("go")): M.pose.act({"up": 1})
	if d.has("peek"): _peek(d.peek)
	if d.has("things"):
		_things(d.things)
		if modl.size(): _things(modl, true)   # the scale models that are here already stay
	if d.has("gar"):
		_things(d.gar, true)
		modl.append_array(d.gar.filter(func(w): return w is Array))
	if d.has("yards"): for h in d.yards: yd.load_rows(h, d.yards[h])
	if d.has("grow"): grow = Node3D.new(); grow.set_script(load("res://grow.gd")); add_child(grow); grow.start(self, d.grow)
	if d.has("skip") and grow: grow.t = grow.end
	if d.has("bld") and grow and is_instance_valid(grow): grow.cmd(d.bld)
	if d.has("truck"):   # the moving truck waits at the curb in front of this house
		var it_ = things.filter(func(n): return is_instance_valid(n) and n.has_meta("key") and n.get_meta("key") == "trk_box@move")
		if it_.size(): var g_ = loc(it_[0].global_transform); M.emit("truck", {"p": [g_.origin.x, g_.origin.y, g_.origin.z], "a": it_[0].rotation.y})
		elif not M.assets.has("trk_box"): pass
		elif d.truck.get("at") != null: var w = d.truck.at; _things([["trk_box", [w[0], w[1], w[2]], w[3], d.truck.get("c"), 0.0, 1, "trk_box@move"]], true); M.emit("truck", {"p": [w[0], w[1], w[2]], "a": w[3]})
		else: for h in H:
			if h.id != d.truck.h: continue
			var l = at_of(h.at) if LT.has(h.get("at", "")) else null; var p = l.origin if l != null else Vector3(h.x, 0, h.z); var r = _road(p); var v = _along(r); var o = p - r; o.y = 0; if v.cross(Vector3.UP).dot(o) < 0.0: v = -v
			var n_ = _next(r, d.truck.to) if d.truck.get("to") != null else []
			if n_.size() and v.x * (n_[0] - r.x) + v.z * (n_[1] - r.z) < 0.0: v = -v   # nose the way it has to go
			var q = r + v.cross(Vector3.UP) * 2.4 + v * 3.0; q.y = _floor(q, hill(q) + 0.4); if q.y > 90.0: q.y = hill(q)
			_things([["trk_box", [q.x, q.y, q.z], atan2(v.x, v.z), d.truck.get("c"), 0.0, 1, "trk_box@move"]], true); M.emit("truck", {"p": [q.x, q.y, q.z], "a": atan2(v.x, v.z)})
			break
	if d.has("gt") and grow: grow.t = maxf(grow.t, float(d.gt))
	if d.has("gz") and grow: grow.jump(float(d.gz))
	if d.has("gf"): _film(float(d.gf))
	if d.has("lot"): d.lot.b = M.buf(d.lot.b); queue.append(d.lot)
	if d.has("full"): full = int(d.full)
	if d.has("edit"): _edit(d.edit)
	if d.has("yview"):   # for the tests
		if yd.h == "": gy = d.yview.yaw; gp = d.yview.pitch; gd = d.yview.dist; gt = M._v(d.yview.t)
		for h in H: if h.id == yd.h: gy = h.a + d.yview.yaw; gp = d.yview.pitch; gd = d.yview.dist; if d.yview.has("t"): gt = _wd(h, M._v(d.yview.t))
	if d.has("light"): _light(d.light)
	if d.has("night"): nt2 = 1.0 if d.night else 0.0
	if d.has("night") and d.has("now"): _night(nt2)
	if d.has("cart"):
		if cart: cart.put(Vector3(d.cart.at[0], 0, d.cart.at[1]), d.cart.yaw)
		else: cart = Node3D.new(); cart.set_script(load("res://cart.gd")); add_child(cart); cart.start(self, d.cart)
	if d.has("behind") and cart and cart.on and cart.car.has("b"): cart.hm_.view(d.behind); return
	if d.has("help"): help = d.help; return
	if d.has("drive") and cart:
		if d.drive and walk and not cart.on: M.pose.reset(); cart.get_in(cart.cand if cart.cand != null and is_instance_valid(cart.cand.n) else null)
		elif not d.drive and cart.on: cart.get_out(true)
	if d.has("take") and cart and walk and not cart.on:   # the car somebody was standing beside, once it is here
		var p = M._v(d.take)
		for c in cart.cars():
			if c.n.global_position.distance_to(p) < 1.0: M.pose.reset(); cart.get_in(c); break
	if d.has("walk") and cart and cart.on: cart.get_out()
	if d.has("walk"):
		if yd.h != "": yd.edit("")
		walk = d.walk; M.pose.reset(); goal = null; near = ""
		if walk: gt = _stand(); fy = gt.y - 1.62; tgt = gt; yaw = gy; gp = 0.0; pitch = 0.0
		else: _above(tgt)
	if d.has("pick"): pick(d.pick)
	if d.has("over"): _over(d.over)
	if d.has("go"): _to(d.go)
	if d.has("step"): _step(int(d.step))
	if d.has("labels"): lastk = null
	if d.has("front"): _front(d.front, bool(d.get("back", false)))
	if d.has("at"):
		goal = null; gt = M._v(d.at); fy = _floor(gt, gt.y - 1.55)
		if walk and fy < 90.0: gt.y = fy + 1.62
		tgt = gt; way = []; gy = d.get("yaw", gy); yaw = gy; gp = -d.get("pitch", 0.0); pitch = gp
	if d.has("me"):
		var o = {"x": snappedf(gt.x, 0.1), "z": snappedf(gt.z, 0.1), "yaw": snappedf(cart.a + PI if cart and cart.on and d.has("to") else gy, 0.01), "walk": walk}
		if d.has("to"): o.n = _next(gt, d.to)
		M.emit("me", o)   # where the player is, for the map
	if d.has("goto"): _goto(Vector3(d.goto[0], 0, d.goto[1]))
	if d.has("trail"):   # for the tests: can this line be walked and driven all along?
		var bad = []; var L = d.trail; var y = d.get("y", hill(Vector3(L[0][0], 0, L[0][1])))
		for i in range(1, L.size()):
			var p = Vector3(L[i][0], 0, L[i][1]); var t = atan2(p.x - L[i - 1][0], p.z - L[i - 1][1]); var q = Vector3(L[i - 1][0], 0, L[i - 1][1])
			for k in 8:
				var o = q.lerp(p, (k + 1) / 8.0); var f = _floor(o, y); if f > 90.0 or absf(f - y) > 0.34: bad.append(["floor", o.x, o.z, f, y]); break
				y = f; if _blocked(o, f): bad.append(["walk", o.x, o.z]); break
				if cart and not cart.free_at(o, t, f): bad.append(["cart", o.x, o.z, f]); break
		M.emit("trail", {"bad": bad, "n": L.size()})
	if d.has("race") and cart and cart.on: M.emit("race", {"r": cart.hm_.race(d.race) if cart.car.has("b") else cart.race(d.race)})
	if d.has("leave") and cart: M.emit("leave", {"c": cart.leave()})
	if d.has("put") and cart.on: cart.nd.global_position = Vector3(d.put[0], cart.nd.global_position.y, d.put[1]); cart.a = d.put[2]; gy = cart.a + PI   # for tests
	if d.has("sail") and cart.on and cart.car.has("b"): M.emit("sailed", {"r": cart.hm_.trial(d.sail)})
	if d.has("boat"): var o = cart.nd.global_position; M.emit("boat", {"on": cart.on, "id": cart.car.get("id", ""), "p": [snappedf(o.x, 0.01), snappedf(o.y, 0.001), snappedf(o.z, 0.01)], "a": snappedf(cart.a, 0.01), "v": snappedf(cart.v, 0.01), "bad": cart.helm().bad(Vector3(o.x, 0, o.z), cart.a + cart.hm_.off) if cart.on and cart.car.has("b") else 0, "why": cart.helm().why, "me": [gt.x, gt.y, gt.z]})   # for the tests
	if d.has("info"): M.emit("streetinfo", {"cars": cart.cars().map(func(c): var o = c.n.global_position; return [c.id, snappedf(o.x, 0.01), snappedf(o.y, 0.01), snappedf(o.z, 0.01), snappedf(c.n.global_rotation.y, 0.01)]) if cart else [], "things": things.size(), "yard": yd.it.size(), "sel": yd.sel, "edit": yd.h, "want": yd.want.size(), "dist": dist, "rows": yd.rows(yd.h) if yd.h != "" else [], "at": [tgt.x, tgt.y, tgt.z], "yaw": yaw, "pitch": pitch, "walk": walk, "near": near, "cart": [cart.position.x, cart.position.z, cart.a, cart.on, cart.v, cart.near] if cart else null, "full": lotn.keys().filter(func(k): return (not lotn[k].far or lotn[k].hi.size())), "built": built.keys(), "door": nd, "fy": fy, "pick": picked, "fps": Engine.get_frames_per_second(), "draws": RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME)})
func _edit(id):   # come close to one house and change what stands round it
	for g in grp: g[1].set_shader_parameter("hi", 0.0)
	yd.edit(id)
	if id == "": gd = 34.0; return
	walk = false; M.pose.reset(); goal = null
	for h in H: if h.id == id: gt = Vector3(h.x, h.g + 1.2 + (h.up if h.up > 1.0 else 0.0), h.z) + Vector3(sin(way_out(h)), 0, cos(way_out(h))) * 7.0; gd = 24.0; gp = 0.42; gy = way_out(h) + 0.35
func _step(n):   # on to the next house along the street, or back to the one before; from the air or on foot
	var od = {}; for l in TOWN.lots: od[l.id] = od.size()
	var L = H.duplicate(); L.sort_custom(func(a, b): return od.get(str(a.get("at", "")).get_slice(".", 0), 999 if a.id == "show" else 900) < od.get(str(b.get("at", "")).get_slice(".", 0), 999 if b.id == "show" else 900))
	var i = -1
	if picked != "":
		for k in L.size(): if L[k].id == picked: i = k
	if walk and (i < 0 or Vector2(gt.x - L[i].x, gt.z - L[i].z).length() > 34.0):   # walked away since: count from the house you are at now
		var bd = 1e9; i = 0
		for k in L.size():
			var l = Vector2(gt.x - L[k].x, gt.z - L[k].z).length()
			if l < bd: bd = l; i = k
		if bd > 30.0: i += -1 if n > 0 else 0
	elif i < 0: i = -1 if n > 0 else 0
	i = posmod(i + n, L.size())
	if walk: _front(L[i].id)
	pick(L[i].id); M.emit("stepped", {"i": i, "n": L.size()})
func _spot(h, back = false) -> Array:   # where to stand before a house, and where its door is
	var p = M._v(h.path[0]) if h.path.size() else Vector3(h.door[0], 0, h.door[1]); var c = Vector3(h.door[0], 0, h.door[1]); var f = Vector3(sin(way_out(h)), 0, cos(way_out(h))); var o = p - c; o.y = 0
	if o.length() < 11.0: p = c + f * 11.0
	if h.id == "show" and back: p = c + f * 5.0
	var y = _floor(p, hill(p) + 0.2)
	for k in 24:
		if not _blocked(p, y): break
		p += (c - p).normalized() * 0.4 if k < 10 else f * 0.7; y = _floor(p, hill(p) + 0.2)
	p.y = y; return [p, c]
func _front(id, back = false):   # on the front walk, looking at the house (or with your back to it)
	if cart and cart.on: cart.get_out()
	for h in H:
		if h.id == id:
			var o = _spot(h, back); var p = o[0]; var c = o[1]; var y = p.y
			goal = null; way = []; face = null; near = ""; nd = 0; fy = y; gt = Vector3(p.x, y + 1.62, p.z); tgt = gt; var g = p - c if back else c - p; gy = atan2(-g.x, -g.z); yaw = gy; gp = -0.10 if not back else 0.0; pitch = gp; lastk = null
func pick(id):
	picked = id
	for g in grp: g[1].set_shader_parameter("hi", 0.0)
	for h in H:
		if h.id == id and not walk: gt = Vector3(h.x, h.g + 2.5 + (h.up * 0.8 if h.up > 1.0 else 0.0), h.z); gd = 52.0 if id == "show" else 38.0; gp = 0.30; gy = h.a + 0.38; gt += Vector3(sin(h.a), 0, cos(h.a)) * 3.0
		if h.id == id and not walk and h.has("lot") and h.lot.has("dock"): var big = float(h.lot.bb[1]) - float(h.lot.bb[0]); gt = Vector3(h.x, 2.0, h.z); gd = 16.0 + big * 1.2; gp = 0.26; gy = 0.95 if cos(h.a) > 0.0 else 2.1
	if id.begins_with("lot") and not walk and LT.has(id.substr(3)): var l = LT[id.substr(3)]; gt = l.T * Vector3(l.s * 14.0, 1.5, 0); gd = 20.0 + l.hw; gp = 0.36; gy = l.a - 0.95 * l.s
	if id == "" and not walk: _home()
	M.emit("picked", {"h": id})
func _over(id):   # straight to the view above one house, without flying there
	for h in H:
		if h.id != id: continue
		walk = false; pick(id); M.emit("picked", {"h": ""})
		if not (h.has("lot") and h.lot.has("dock")):
			var bb = h.lot.bb if h.has("lot") else [-9, 9, -9, 9, 9]; gd = 52.0 if id == "show" else clampf(1.55 * maxf(float(bb[1]) - float(bb[0]), float(bb[3]) - float(bb[2])) + float(bb[4]), 34.0, 110.0); gp = 0.62; gy = h.a + 0.30
		tgt = gt; dist = gd; yaw = gy; pitch = gp; lastk = null
func _goto(p: Vector3):   # a spot tapped on the map: there on foot, or the view from above over it
	if yd.h != "": yd.edit("")
	if picked != "": picked = ""; M.emit("picked", {"h": ""})
	goal = null; way = []; face = null
	if not walk: gt = Vector3(p.x, hill(p) + 2.0, p.z); gd = clampf(gd, 40.0, 75.0); gp = clampf(gp, 0.4, 0.8); return
	if cart and cart.on: cart.get_out()
	var q = _free(p)
	if q == null: q = _free(_road(p))
	if q == null: return
	fy = q.y; gt = q + Vector3(0, 1.62, 0); tgt = gt; gp = 0.0; pitch = 0.0; near = ""; lastk = null
func _free(p: Vector3):   # the nearest place to stand
	for i in 9:
		for j in (1 if i == 0 else 8 + i * 2):
			var o = p + Vector3(i * 0.9, 0, 0).rotated(Vector3.UP, j * TAU / (8.0 + i * 2)); o.y = 0.0; var y = _floor(o, maxf(hill(o), p.y) + 0.3)
			if y < 90.0 and not _blocked(o, y) and (not wet(o) or _deck(o, y)): return Vector3(o.x, y, o.z)
	return null
var help = true   # the road helps with steering
var jog = 0.0   # how long the stick has been pushed right up: a long way goes faster
func _above(p: Vector3):   # up from a walk: over the spot where you stood
	if Vector2(p.x - show_h.x, p.z - show_h.z).length() < 30.0: _over("show"); return
	gt = Vector3(p.x, hill(p) + 1.5, p.z); gd = 36.0; gp = 0.55; gy = yaw; tgt = gt; dist = gd; pitch = gp; lastk = null
func _home():   # everything there is so far in one view, from over the water toward the hills
	var P = H.filter(func(h): return h.id != "show" or H.size() < 5).map(func(h): return Vector3(h.x, h.g, h.z))
	if P.size() > 5:   # with only a few houses: just those and the showroom, from closer by
		for u in TOWN.units: if built.has(u.id) and u.k != "gap": for l in u.L: var p = l[l.size() / 2]; P.append(Vector3(p[0], p[1], p[2]))
	if P.is_empty(): P = [Vector3(show_h.x, show_h.y, show_h.z)]
	var a = P[0]; var z = P[0]; for p in P: a = a.min(p); z = z.max(p)
	var v = get_viewport().get_visible_rect().size; var asp = v.x / maxf(v.y, 1.0); gy = -1.02 if asp > 0.8 else -0.42; gp = 0.40 if asp > 0.8 else 0.52; gt = (a + z) * 0.5; gd = 60.0
	var nr = clampf((1.1 - asp) / 0.6, 0.0, 1.0); var t = tan(deg_to_rad(lerpf(42.0, 62.0, nr)) * 0.5); var tl = 1.0 + 0.32 * nr; var dir = Vector3(sin(gy) * cos(gp), sin(gp), cos(gy) * cos(gp)); var rt = Vector3(cos(gy), 0, -sin(gy)); var upv = dir.cross(rt)
	for k in 60:   # step back until all of it fits
		var o = gt + dir * gd * tl; var ok = true
		for p in P:
			var e = p - o; var dp = -e.dot(dir); if dp < 4.0 or absf(e.dot(rt)) + 13.0 > dp * t * asp or absf(e.dot(upv)) + 9.0 > dp * t: ok = false
		if ok: break
		gd *= 1.06
	gd = minf(gd, FARV)
const FARV = 430.0
func _stand() -> Vector3:   # where a walk begins: on the road nearest to what was looked at
	var bd = 1e9; var r = Vector3(show_h.x, 0, show_h.z); var a = 0.0
	for u in TOWN.units:
		if not built.has(u.id): continue
		for l in u.L:
			for i in l.size():
				var p = Vector3(l[i][0], l[i][1], l[i][2]); var d = Vector2(p.x - gt.x, p.z - gt.z).length()
				if d < bd: bd = d; r = p; var n = l[mini(i + 1, l.size() - 1)]; var o = l[maxi(i - 1, 0)]; a = atan2(-(n[0] - o[0]), -(n[2] - o[2]))
	if bd > 30.0:   # far from any road: on foot where you looked
		var q = _free(Vector3(gt.x, 0, gt.z))
		if q != null: return q + Vector3(0, 1.62, 0)
	gy = a if absf(angle_difference(a, gy)) < PI / 2 else a + PI; return Vector3(r.x, _floor(r, r.y + 0.2) + 1.62, r.z)
func _tapcart(o, d, h) -> bool:   # a tap on the cart gets in; from the seat a tap is a place to drive to
	if cart == null: return false
	if not cart.on:
		if walk and cart.position.distance_to(gt) < 14.0 and cart.hit(o, d): cart.get_in(); return true
		var c = cart.tapped(o, d) if walk and not in_show(gt) else null
		if c != null: M.pose.reset(); cart.get_in(c); return true
		return false
	way = []; cart.stuck = 0.0
	if cart.car.has("b"):   # over the water
		if d.y < -0.01: var w = o + d * ((cart.y - cart.hm_.DECK.get(cart.car.id, 0.0) - o.y) / d.y); if Vector2(w.x - gt.x, w.z - gt.z).length() < 140.0: cart.hm_.to(w)
		return true
	var p = _ray(o, d)
	if h != "":
		for q in H: if q.id == h: p = _road(M._v(q.path[0]) if q.path.size() else Vector3(q.door[0], 0, q.door[1]))
	if p != null and Vector2(p.x - gt.x, p.z - gt.z).length() < 90.0: goal = Vector3(p.x, gt.y, p.z)
	return true
func _model(o, d) -> bool:   # a model under the finger: walk up to it
	var b2 = 1e9; var g = null; face = null   # how near the finger has to be, and how far to stand off, goes with the size of the model
	for q in mods:
		var p = M._v(q[1]) + Vector3(0, 0.12 * q[5], 0); var k = (p - o).dot(d); var l = (o + d * k).distance_to(p) / (0.42 * q[5]) + k * 0.02
		if k > 0.0 and l < 1.0 + k * 0.02 and l < b2 and str(q[0]).begins_with("mod_"): b2 = l; g = p + Vector3(sin(q[2]), 0, cos(q[2])) * (float(q[6]) if q.size() > 6 else 0.31 * q[5] + 1.0); face = [q[2], 0.30]
	if g != null: goal = Vector3(g.x, gt.y, g.z); way = _round(gt, goal); goal = way.pop_front() if way.size() else goal; rnd = false; gl = null
	return g != null
func h_up(q) -> bool: return q.up > 1.0
func _road(p: Vector3) -> Vector3:   # the nearest spot on a road that is there
	_ways(); var i = path.get_closest_point(p); return path.get_point_position(i) if i >= 0 else p
func _along(p: Vector3) -> Vector3:   # which way the road goes there
	_ways(); var i = path.get_closest_point(p); if i < 0: return Vector3.FORWARD
	var L = path.get_point_connections(i); if L.is_empty(): return Vector3.FORWARD
	var d = path.get_point_position(L[0]) - path.get_point_position(i); d.y = 0; return d.normalized()
func _ways():   # roads, trails and the pier as one net of lines to walk along
	if path != null: return
	path = AStar3D.new(); var n = 0; var ends = {}
	for u in TOWN.units:
		var no = not built.has(u.id)   # a footpath leads there instead of the road
		if no and not TOWN.get("foot", {}).has(u.id): continue
		ends[u.id] = []; var c0 = -1
		for l in (TOWN.foot[u.id] if no else u.L):
			var pr = -1
			for p in l:
				if pr < 0 and u.k == "node" and c0 >= 0: pr = c0; continue
				path.add_point(n, Vector3(p[0], p[1], p[2])); ends[u.id].append(n)
				if pr >= 0: path.connect_points(pr, n)
				elif c0 < 0: c0 = n
				pr = n; n += 1
	for e in TOWN.edges:
		if ends.has(e[0]) and ends.has(e[1]):
			var r = []
			for k in 2:
				var bd = 1e9; var j = -1
				for i in ends[e[k]]: var q = path.get_point_position(i); var d = Vector2(q.x - e[2], q.z - e[3]).length(); if d < bd: bd = d; j = i
				r.append(j)
			path.connect_points(r[0], r[1])
	var T = TOWN.trails.duplicate(); var pr0 = TOWN.pier; T["_"] = [[pr0[1], pr0[4], pr0[2]], [-55, pr0[4], pr0[2]], [-74, pr0[4], pr0[2]], [-90, pr0[4], pr0[2]], [-105, pr0[4], pr0[2]], [-127, pr0[4], pr0[2]]]
	var tr = []
	for k in T:
		var pr = -1; var l = T[k]
		for i in l.size():
			var v = Vector3(l[i][0], l[i][1], l[i][2]); path.add_point(n, v)
			if pr >= 0: path.connect_points(pr, n)
			if i == 0 or i == l.size() - 1: tr.append(n)
			pr = n; n += 1
	for i in tr:   # where a path begins it meets the road
		var v = path.get_point_position(i); path.set_point_disabled(i, true); var nb_ = path.get_point_connections(i); for q in nb_: path.set_point_disabled(q, true)
		var j = path.get_closest_point(v); path.set_point_disabled(i, false); for q in nb_: path.set_point_disabled(q, false)
		if j >= 0 and path.get_point_position(j).distance_to(v) < 14.0: path.connect_points(i, j)
func _next(a: Vector3, to) -> Array:   # on the way from a to there: the spot to head for now, and how far it still is
	var z = Vector3(to[0], a.y, to[1]); var P = _way(a, z); var q = null; var m = 0.0; var l = a; P.append(z)
	for p in P:
		m += Vector2(p.x - l.x, p.z - l.z).length(); l = p
		if q == null and Vector2(p.x - a.x, p.z - a.z).length() > 14.0: q = p
	if q == null: q = z
	return [snappedf(q.x, 0.1), snappedf(q.z, 0.1), snappedf(m, 0.1)]
func _way(a: Vector3, z: Vector3) -> Array:   # from a to z along the roads and paths, or straight when it is close by
	var l = Vector2(a.x - z.x, a.z - z.z).length(); if l < 26.0: return []
	_ways(); var i = path.get_closest_point(a); var j = path.get_closest_point(z); if i < 0 or j < 0: return []
	var P = Array(path.get_point_path(i, j)); if P.is_empty(): return []
	while P.size() > 1 and Vector2(P[1].x - a.x, P[1].z - a.z).length() < Vector2(P[0].x - P[1].x, P[0].z - P[1].z).length(): P.pop_front()
	return P
func _to(id):   # along the road, up the path, up the steps, to the front door
	for q in H:
		if q.id == id:
			var lz = (gt - Vector3(q.x, 0, q.z)).rotated(Vector3.UP, -way_out(q)).z
			way = (q.back if lz < -4.0 and q.back.size() and Vector2(gt.x - q.x, gt.z - q.z).length() < 26.0 else q.path).map(func(p): return M._v(p))
			var k = 0   # from where you stand, skip what is already behind you
			if h_up(q): for i in way.size(): if Vector2(gt.x - way[i].x, gt.z - way[i].z).length() < Vector2(gt.x - way[k].x, gt.z - way[k].z).length(): k = i
			if fy > hill(gt) + 0.2 and Vector2(gt.x - way[-1].x, gt.z - way[-1].z).length() < 5.0: k = way.size() - 1
			var from = []
			for o in H:   # off a boat first
				if o.has("lot") and o.lot.has("dock") and o.id != id and gt.x < -45.0 and absf(gt.z - pz) > float(TOWN.pier[3]) + 0.2 and Vector2(o.x - gt.x, o.z - gt.z).length() < 24.0 and signf(o.z - pz) == signf(gt.z - pz): from = o.path.map(func(p): return M._v(p)); from.reverse()
			way = way.slice(k); way = from + _way(from[-1] if from.size() else gt, way[0]) + way; goal = way.pop_front(); rnd = false; gl = null
func _round(a: Vector3, g: Vector3) -> Array:   # a way round whatever is standing between a and g, or as near as it gets
	const C = 0.15; var lo = Vector2(minf(a.x, g.x), minf(a.z, g.z)) - Vector2.ONE * 5.5; var hi2 = Vector2(maxf(a.x, g.x), maxf(a.z, g.z)) + Vector2.ONE * 5.5; var w = ceili((hi2.x - lo.x) / C); var h = ceili((hi2.y - lo.y) / C)
	if w * h > 24000: return []
	var keep = [sol, tbox, yd.boxes]; var c = Vector3((lo.x + hi2.x) / 2, 0, (lo.y + hi2.y) / 2); var rr = (hi2 - lo).length() / 2
	tbox = tbox.filter(func(q): var o = q[0].affine_inverse().origin; return Vector2(o.x - c.x, o.z - c.z).length() < rr + 3.0)
	yd.boxes = yd.boxes.filter(func(q): var o = q[0].affine_inverse().origin; return Vector2(o.x - c.x, o.z - c.z).length() < rr + q[2])
	sol = sol.filter(func(s): return Vector2(s[1] - c.x, s[2] - c.z).length() < rr + 16.0)
	var s0 = int((a.z - lo.y) / C) * w + int((a.x - lo.x) / C); var from = {s0: -1}; var ht = {s0: fy}; var Q = [s0]; var i = 0; var best = s0; var bd = INF
	while i < Q.size():
		var n = Q[i]; i += 1; var x = n % w; var z = n / w; var p = Vector3(lo.x + (x + 0.5) * C, 0, lo.y + (z + 0.5) * C); var l = Vector2(p.x - g.x, p.z - g.z).length()
		if l < bd: bd = l; best = n
		if l < C: break
		for o in [[1, 0], [-1, 0], [0, 1], [0, -1]]:
			var x2 = x + o[0]; var z2 = z + o[1]; var m = z2 * w + x2
			if x2 < 0 or z2 < 0 or x2 >= w or z2 >= h or from.has(m): continue
			var q = Vector3(lo.x + (x2 + 0.5) * C, 0, lo.y + (z2 + 0.5) * C); var y = _floor(q, ht[n])
			if y > 90.0 or ht[n] - y > 0.34 or _blocked(q, y): continue
			from[m] = n; ht[m] = y; Q.append(m)
	sol = keep[0]; tbox = keep[1]; yd.boxes = keep[2]; var out = []; var n = best
	while n >= 0 and n != s0: out.push_front(Vector3(lo.x + (n % w + 0.5) * C, 0, lo.y + (n / w + 0.5) * C)); n = from[n]
	return out
func _blocked(p: Vector3, y: float) -> bool:
	if cart and not cart.on and cart.inside(p): return true
	if p.x > 508.0 or p.x < TOWN.pier[0] + 0.4 or p.z < -326.0 or p.z > 410.0 or (wet(p) and y < hill(p) + 0.25 and not _deck(p, y)): return true
	for s in solb.get(cell(p), []):
		if s[0] == "c":
			if Vector2(p.x - s[1], p.z - s[2]).length() < s[3] + 0.3: return true
		elif s.size() < 10 or (y + 1.7 > s[8] and y + 0.36 < s[9]):
			var x = p.x - s[1]; var z = p.z - s[2]; var c = cos(s[3]); var q = sin(s[3]); var lx = x * c - z * q; var lz = x * q + z * c; var m = 0.3 if s.size() < 10 else 0.24
			if lx > s[4] - m and lx < s[5] + m and lz > s[6] - m and lz < s[7] + m: return true
	for q in tbox + yd.boxes:
		var l = q[0] * Vector3(p.x, 0, p.z); var bb = q[1]
		if bb is Dictionary:
			if absf(y - q[3]) > 0.6 or l.x * l.x + l.z * l.z > q[2] * q[2]: continue
			var ix = floori(l.x / M.CELL); var iz = floori(l.z / M.CELL)
			for i in range(-3, 4):
				for j in range(-3, 4):
					if bb.has(Vector2i(ix + i, iz + j)) and Vector2((ix + i + 0.5) * M.CELL - l.x, (iz + j + 0.5) * M.CELL - l.z).length_squared() < 0.0324: return true
			continue
		if l.x > bb.position.x - 0.25 and l.x < bb.end.x + 0.25 and l.z > bb.position.z - 0.25 and l.z < bb.end.z + 0.25 and y + 1.7 > l.y * -1.0 + bb.position.y and y + 0.36 < bb.end.y - l.y: return true
	return false
func _go(d: Vector3):   # in short steps, so a slow phone still climbs stairs
	var n = maxi(1, ceili(d.length() / 0.12)); var r = false
	for i in n: r = _go1(d / n) or r
	return r
func _go1(d: Vector3):   # one step, sliding along whatever is in the way, up and down steps but not off a drop
	for a in ([0.0, 0.6, -0.6, 1.1, -1.1, 1.45, -1.45, 1.6, -1.6, 1.8] if goal != null else [0.0, 0.6, -0.6, 1.1, -1.1]):
		var q = gt + d.rotated(Vector3.UP, a) * cos(a * 0.8); var y = _floor(q, fy)
		if y < 90.0 and fy - y < 0.34 and not _blocked(q, y): fy = y; gt = Vector3(q.x, y + 1.62, q.z); return true
	if _blocked(gt, fy):   # something arrived right where you stand: step to the nearest free spot
		for i in range(1, 21):
			for j in 16:
				var q = gt + Vector3(i * 0.15, 0, 0).rotated(Vector3.UP, j * TAU / 16.0); var y = _floor(q, fy)
				if y < 90.0 and absf(fy - y) < 0.34 and not _blocked(q, y): fy = y; gt = Vector3(q.x, y + 1.62, q.z); gl = null; return true
	return false
func _process(dt):
	if nt != nt2: _night(move_toward(nt, nt2, dt * 0.7))
	if not mask and mods.size() and absf(gt.x - show_h.x) < 46.0 and gt.z > show_h.z - 46.0 and gt.z < show_h.z + 110.0: mask = true; M.emit("mnear", {})   # they are fetched when someone comes near
	var k = 1.0 - exp(-dt * (14.0 if walk or not touches.is_empty() else 5.0))
	if cart: cart.step(dt)
	if spins.size(): _spin(dt)
	if walk and M.WX and M.WX.snow > 0.3:
		if not prn: prn = MultiMeshInstance3D.new(); prn.set_script(load("res://prints.gd")); add_child(prn); prn.setup(self)
		if not (cart and cart.on): prn.foot(gt, fy)
		elif absf(cart.v) > 0.1 and not cart.car.has("b"): var wide = cart.track(); prn.roll(cart.nd.global_position + cart.ahead() * cart.ax, cart.a, wide[0], wide[1], cart.y)
	elif prn and prn.n and M.WX and M.WX.snow <= 0.05: prn.clear()
	if walk:
		var v = Vector3()
		if M.pose.step(dt): M.wake = 30
		if not (cart and cart.on): M.pose.look(_seats, gt, yaw, fy, dt)
		M_look(dt)
		if cart and cart.on: pass
		elif M.pose.seat != null: goal = null; way = []
		elif M.stick.length() > 0.05 or M.keys.z:
			gy -= M.stick.x * dt * 1.5; jog = jog + dt if M.stick.y < -0.85 and near == "" and not in_show(gt) else 0.0; goal = null; way = []
			v = (Vector3(-sin(gy), 0, -cos(gy)) * -M.stick.y + Vector3(cos(gy), 0, -sin(gy)) * M.keys.z).limit_length(1.0) * dt * lerpf(3.6, 8.5, 1.0 if M.run and near == "" else smoothstep(1.2, 3.2, jog))
		elif goal != null:
			var d = goal - gt; d.y = 0
			if d.length() < gb - 0.08 or gl != goal: gb = d.length() if gl == goal else INF; gl = goal; gs = 0.0
			else: gs += dt
			if gs > 0.45:
				gs = -0.6; gl = null
				if rnd: rnd = false; goal = null; way = []; d = Vector3()
				else: rnd = true; way = _round(gt, goal) + way; goal = way.pop_front() if way.size() else null; d = Vector3()
			if goal == null: pass
			elif d.length() < 0.15: goal = way.pop_front() if way.size() else null
			else: v = d.normalized() * minf(d.length(), dt * 4.0); gy = lerp_angle(gy, atan2(-d.x, -d.z), 1.0 - exp(-dt * 3.0))
		if M.stick.y > -0.85: jog = 0.0
		if face != null and (M.stick.length() > 0.05 or M.keys != Vector3() or not touches.is_empty()): face = null
		if face != null and goal == null: gy = lerp_angle(gy, face[0], 1.0 - exp(-dt * 4.0)); gp = lerpf(gp, face[1], 1.0 - exp(-dt * 4.0)); M.wake = 20; if absf(angle_difference(gy, face[0])) < 0.01: face = null
		if v.length() > 0.0001: M.wake = 30; if not _go(v) and goal != null: gs += dt * 2.0
		var nh = ""; var dk = 0; var bd = 1.9
		for h in H:
			for i in h.doors.size():
				var p = h.doors[i].p; var l = Vector2(gt.x - p[0], gt.z - p[2]).length()
				if l < bd and absf(fy - p[1]) < 0.4: bd = l; nh = h.id; dk = i
			if nh == "" and Vector2(gt.x - h.door[0], gt.z - h.door[1]).length() < 3.4: nh = h.id; dk = 0
		var ns = 9.0
		for q in mods:   # in the showroom: the model you are standing at
			var l = Vector2(gt.x - q[1][0], gt.z - q[1][2]); if l.length() < ns and l.length() < (float(q[6]) + 1.1 if q.size() > 6 else 0.31 * q[5] + 1.6) and str(q[0]).begins_with("mod_") and l.dot(Vector2(sin(gy), cos(gy))) > 0.0: ns = l.length(); nh = q[0]; dk = 0
		if cart and cart.on and absf(cart.v) > 0.4: nh = ""; dk = 0
		if nh != "" and nh != "show" and not nh.begins_with("mod_") and not (cart and cart.on) and M.stick.y < -0.25:   # walking into a door goes through it
			for h in H:
				if h.id == nh and dk < h.doors.size():
					var dp = h.doors[dk].p; var l = Vector2(dp[0] - gt.x, dp[2] - gt.z)
					if l.length() < 1.1 and absf(fy - dp[1]) < 0.4 and l.normalized().dot(Vector2(-sin(gy), -cos(gy))) > 0.6: push += dt
					else: push = 0.0
			if push > 0.18: push = -1e9; M.emit("enter", {"h": nh, "d": dk, "j": M.still()})
		else: push = 0.0
		if nh != near or dk != nd: near = nh; nd = dk; M.emit("near", {"h": nh, "d": dk})
	if not walk and M.keys.x: gy -= M.keys.x * dt * 1.2; M.wake = 30
	if not walk and M.stick.length() > 0.05 and yd.h == "":   # from above the stick glides over the land
		var u = Vector3(sin(gy), 0, cos(gy)); gt += (u * M.stick.y + u.rotated(Vector3.UP, PI / 2) * M.stick.x) * gd * dt * 0.75; gt = Vector3(clampf(gt.x, -130, 490), 0, clampf(gt.z, -310, 320)); gt.y = hill(gt) + 2.0; M.wake = 30
	yaw = lerp_angle(yaw, gy, k); pitch = lerpf(pitch, gp, k); dist = lerpf(dist, gd, k); tgt = tgt.lerp(gt, k); _cam()
	yd.lamps(); flora.follow(cam); if sail >= 0.0 and reel < 0.0: _sail(minf(dt, 0.05))
	else: _stream(dt)
	if walk: yd.walk_gates(gt)
	_gdoors(dt)
	if absf(angle_difference(yaw, gy)) + absf(pitch - gp) + absf(dist - gd) * 0.05 + tgt.distance_to(gt) > 0.002: M.wake = 20
	M.clk.tick(); M.wake -= 1; var wf = M.WX and M.WX.follow(M.cam.global_position, true); var wt = M.wat.tick(dt, M.cam.global_position); Engine.max_fps = 0 if M.wake > 0 else 30 if wf or wt or sin(yaw) > -0.3 or (M.WX and M.WX.lights()) else 12   # the sea keeps moving when it is in view
	if M.wake > 0: M.tune(dt)
	else: M.fpsn = 0; M.fpst = 0.0
	var key = [cam.global_transform, get_viewport().get_visible_rect().size]
	if key != lastk:
		lastk = key; var L = []
		for h in H:
			var p = M._v(h.lab); var f = not cam.is_position_behind(p); var sh = h.id == "show"; var q = cam.unproject_position(p) / M.px if f else Vector2(signf((cam.global_transform.affine_inverse() * p).x) * 9999.0, 300.0); L.append([h.id, roundf(q.x), roundf(q.y), int(f and not (grow and grow.on) and cam.position.distance_to(p) < (9999.0 if sh else 900.0 if not walk else 200.0))])
		M.emit("labels", {"l": L})
		if yd.sel: yd._where()
		if yd.h != "": yd.clear_view(cam.position)
func _cam():
	var vs = get_viewport().get_visible_rect().size; var asp = vs.x / maxf(vs.y, 1.0); var tall = 1.0 + 0.32 * clampf((1.1 - asp) / 0.6, 0.0, 1.0) * smoothstep(40.0, 70.0, dist); cam.fov = 60.0 if walk else lerpf(42.0, 62.0, clampf((1.1 - asp) / 0.6, 0.0, 1.0)); var dir = Vector3(sin(yaw) * cos(pitch), sin(pitch), cos(yaw) * cos(pitch))
	cam.set_perspective(cam.fov, 0.2 if walk else 0.5, 1000.0)
	if walk: cam.position = M.pose.at(tgt); cam.look_at(cam.position - dir)
	else:
		cam.position = tgt + dir * dist * tall; cam.position.y = maxf(cam.position.y, top(cam.position) + 1.3); cam.look_at(tgt)
		if yd and yd.h != "":   # keep clear of the menu, and above the ground
			cam.position -= cam.global_basis.y * (M.low * dist * tall * tan(deg_to_rad(cam.fov / 2.0)) * 0.9); cam.position.y = maxf(cam.position.y, top(cam.position) + 0.35)
	dome.position = cam.position
	if blades: blades.visible = walk and full > 1
func _ground(p: Vector2): return _ray(cam.project_ray_origin(p), cam.project_ray_normal(p))
func _ray(o: Vector3, d: Vector3):   # where a line of sight meets the land
	var t = 0.0
	while t < 700.0:
		var q = o + d * t; var h = q.y - maxf(hill(q), -0.35)
		if h < 0.02: return q
		if d.y > 0.0 and q.y > 60.0: return null
		t += clampf(h * 0.55, 0.2, 14.0)
	return null
func _house(p: Vector2) -> String:   # which house is under the finger
	var o = OX * cam.project_ray_origin(p); var d = OX.basis * cam.project_ray_normal(p); var best = 1e9; var r = ""
	for h in H:
		var c = Vector3(h.x, h.g, h.z); var q = (o - c).rotated(Vector3.UP, -h.a); var e = d.rotated(Vector3.UP, -h.a); var bx = AABB(Vector3(-9, 0, -9.5), Vector3(18, 9.5, 18)); if h.id == "show": var dp = deep + 1.0; bx = AABB(Vector3(-20.7, 0, -dp), Vector3(41.4, 7, dp + 4.2))
		elif h.has("lot"): var q4 = h.lot.bb; bx = AABB(Vector3(q4[0], 0, q4[2]), Vector3(q4[1] - q4[0], q4[4], q4[3] - q4[2]))
		var t = bx.intersects_ray(q, e); if t != null and t.distance_to(q) < best: best = t.distance_to(q); r = h.id
	if r == "" and not walk:
		for l in lots:   # an empty lot: the whole piece of lawn, sign and all
			if packs_at.has(l.id): continue
			var q = l.inv * o; var t = AABB(Vector3(6.9 if l.s > 0 else -l.dp, 0, -l.hw + 0.4), Vector3(l.dp - 6.9, 0.4, l.hw * 2.0 - 0.8)).intersects_ray(q, l.inv.basis * d); if t != null and t.distance_to(q) < best: best = t.distance_to(q); r = "lot" + l.id
	return r
func M_look(dt): if M.keys.x or M.keys.y: gy -= M.keys.x * dt * 1.6; gp = clampf(gp - M.keys.y * dt, -1.0, 1.0); M.wake = 30
func gaze(by):   # a mouse, or two fingers on a trackpad
	face = null; gy -= by.x * (-1.0 if walk else 1.0); var r = [0.03, 1.45] if yd.h != "" else [-1.0, 1.0] if walk else [0.12, 1.35]; gp = clampf(gp + by.y * (-0.8 if walk else 0.8), r[0], r[1])
func zoom(k):
	if yd.h != "": yd._zoom(k)
	elif not walk: gd = clampf(gd * k, 14.0, FARV)
func input(ev):
	M.wake = 30
	if grow and grow.on and grow.tap(ev): return
	if yd.h != "": yd.input(ev); return
	if ev is InputEventMouseButton and ev.pressed and ev.button_index in [MOUSE_BUTTON_WHEEL_UP, MOUSE_BUTTON_WHEEL_DOWN] and not walk: gd = clampf(gd * (0.92 if ev.button_index == MOUSE_BUTTON_WHEEL_UP else 1.087), 14.0, FARV)
	elif ev is InputEventScreenTouch:
		if ev.pressed:
			touches[ev.index] = ev.position
			if touches.size() == 1: start = ev.position; moved = false; many = false
			elif touches.size() == 2: many = true; var v = touches.values(); pinch = v[0].distance_to(v[1]); mid = (v[0] + v[1]) * 0.5
		else:
			touches.erase(ev.index)
			if not moved and not many:
				var h = _house(ev.position); var g = _ground(ev.position)
				var o = cam.project_ray_origin(ev.position); var d = cam.project_ray_normal(ev.position); var p = o + d * ((fy - o.y) / d.y) if d.y < -0.05 else null
				if _tapcart(o, d, h): pass
				elif walk and fy > hill(gt) + 0.1 and p != null and p.distance_to(gt) < 9.0 and absf(_floor(p, fy) - fy) < 0.05 and not _blocked(p, fy): goal = Vector3(p.x, gt.y, p.z); way = []
				elif walk and g != null and Vector2(g.x - gt.x, g.z - gt.z).length() < 90.0 and h == "": way = _way(gt, g) if absf(g.y - fy) > 1.5 or Vector2(g.x - gt.x, g.z - gt.z).length() > 45.0 else []; way.append(Vector3(g.x, gt.y, g.z)); goal = way.pop_front()
				elif walk and h == "show" and in_show(gt) and (_model(o, d) or true): pass
				elif walk and h != "":
					face = null; _to(h)
				elif not walk and h == "" and g != null and Vector2(g.x - gt.x, g.z - gt.z).length() < 420.0: _goto(g)   # fly there
				elif not walk: pick(h)
	elif ev is InputEventScreenDrag and touches.has(ev.index):
		var by = ev.position - touches[ev.index]; touches[ev.index] = ev.position   # (ev.relative mixes up two fingers in a browser)
		if touches.size() == 2:
			var v = touches.values(); var l = v[0].distance_to(v[1]); var m = (v[0] + v[1]) * 0.5
			if not walk:
				gd = clampf(gd * pinch / maxf(l, 1.0), 14.0, FARV); var s = gd * 0.9 / get_viewport().get_visible_rect().size.y; var f = cam.global_basis.z; f.y = 0; f = f.normalized(); gt += (-cam.global_basis.x * (m.x - mid.x) - f * (m.y - mid.y) * 1.3) * s; gt = Vector3(clampf(gt.x, -130, 490), 0, clampf(gt.z, -310, 330)); gt.y = hill(gt) + 2.0
			pinch = l; mid = m
		elif touches.size() == 1:
			if ev.position.distance_to(start) > 7.0 * M.px: moved = true
			if moved: var s = 0.0042 / M.px; gy -= by.x * s * (-1.0 if walk else 1.0); gp = clampf(gp + by.y * s * (-0.8 if walk else 0.8), -1.0 if walk else 0.12, 1.0 if walk else 1.35)

func groups_info():
	var r = []
	for g in get_children(): if g is MeshInstance3D and g.mesh is ArrayMesh: r.append([g.mesh.surface_get_array_index_len(0) / 3 if g.mesh.surface_get_array_index_len(0) else g.mesh.surface_get_array_len(0) / 3, int(g.visible)])
	return {"groups": r, "yard": yd.it.size() if yd else 0, "kids": get_child_count()}
