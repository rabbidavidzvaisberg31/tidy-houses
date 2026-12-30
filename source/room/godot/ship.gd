extends RefCounted
# a large boat under way: everything that belongs to it leaves the pier with it, moves as one, and is put back where it was when it comes home
var S; var h = {}; var lot = ""; var L = []; var inv = Transform3D(); var n = -1; var side = 1.0; var u = 1.0; var t = 0.0
func start(s, h_, nd: Node3D):
	S = s; h = h_; lot = h.at; inv = nd.global_transform.affine_inverse(); side = signf(nd.global_position.z - (S.global_transform * Vector3(0, 0, S.pz)).z); S.adrift = lot; _gather(); return self
func _gather():   # its hull and rooms, near and far version, what stands on its decks, and what was put there by the player
	var e = S.lotn[lot]; n = e.n.size() + e.hi.size(); var had = {}
	for q in L: had[q[0]] = true
	for q in e.n + e.hi + S.aboard(h): if is_instance_valid(q) and not had.has(q): L.append([q, q.global_transform])
	S._gangoff(); S.sailh = h.id; S.sails = e.n + e.hi
	for q in S.sails: if not q.has_meta("s0"): q.set_meta("s0", q.position)
	S._gangset(); if S.gwy.size(): S._gangway(minf(u, 0.999))
func leaving(dt: float) -> Vector3:   # the gangway comes in, then the boat eases away sideways: how far it goes in this moment
	t += dt
	if t < 1.8: u = 1.0 - smoothstep(0.1, 1.0, t / 1.8); if S.gwy.size(): S._gangway(minf(u, 0.999))
	if u > 0.0 and t >= 1.8: u = 0.0; if S.gwy.size(): S._gangway(0.0)
	var k = clampf((t - 1.8) / 5.5, 0.0, 1.0); var j = clampf((t - dt - 1.8) / 5.5, 0.0, 1.0); return Vector3(0, 0, side * 10.0 * (smoothstep(0.0, 1.0, k) - smoothstep(0.0, 1.0, j)))
func off() -> bool: return t >= 7.3
func move(nd: Node3D):
	var e = S.lotn[lot]; if e.n.size() + e.hi.size() != n: _gather()
	var x = nd.global_transform * inv
	for q in L: if is_instance_valid(q[0]): q[0].global_transform = x * q[1]
func home(nd: Node3D):
	nd.global_transform = inv.affine_inverse()
	for q in L: if is_instance_valid(q[0]): q[0].global_transform = q[1]
	S.adrift = ""; S._gangoff(); S.sailin(lot)
