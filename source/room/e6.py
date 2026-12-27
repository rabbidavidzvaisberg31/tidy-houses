from e1h import sub
sub('godot/street.gdshader',[
("vec3 q=pow(texture(td,g/1.7).rgb,vec3(2.2)); float m=dot(q,vec3(0.3,0.6,0.1))/0.085; float w=ns(g*0.22)*0.6+ns(g*0.9)*0.4; a=mix(vec3(0.088,0.118,0.030),vec3(0.150,0.178,0.058),w)*mix(clamp(m,0.3,2.0),1.0,0.15+0.6*far); }",
 "vec3 q=pow(texture(td,g/1.35).rgb,vec3(2.2)); vec3 q2=pow(texture(td,vec2(g.y,-g.x)/3.1+0.37).rgb,vec3(2.2)); q=mix(q,q2,0.30+0.35*far); float w=ns(g*0.13)*0.5+ns(g*0.45)*0.3+ns(g*1.7)*0.2; float st=smoothstep(-0.25,0.25,sin(g.x*3.1416/0.95)); a=q*mix(vec3(1.02,0.93,0.95),vec3(1.62,1.30,1.45),w)*(0.94+0.10*st); a=mix(a,vec3(dot(a,vec3(0.33))),0.10); }"),
("	else l=vc.rgb;","	else { l=vc.rgb; if(kind==1&&tex){ vec3 b=abs(n); vec2 u=b.y>0.6?wp.xz:vec2(b.x>b.z?wp.z/b.x*max(b.x,0.7):wp.x/b.z*max(b.z,0.7),-wp.y); a*=pow(texture(td,u/rep).rgb,vec3(2.2)); } }"),
])
s=open('godot/street.gd').read()
s=s.replace('{"lawn": ["grass", 0, 1.0]','{"lawn": ["pic_lawn", 0, 1.0], "grav": ["pic_grav", 1, 1.4]',1)
a='				mt.set_shader_parameter("kind", 4 if g.h == "show" and g.k == "" else 1); mt.set_shader_parameter("col", c)\n'
assert a in s
s=s.replace(a,a+'				if g.m == "brickt": mt.set_shader_parameter("tex", true); mt.set_shader_parameter("td", M.tex["pic_brick"].d); mt.set_shader_parameter("rep", 1.05); mt.set_shader_parameter("col", Vector3(1.15, 1.05, 1.0))\n',1)
a='	b = PackedByteArray(); cam.far = 400;'
assert a in s
s=s.replace(a,'	if R.has("gmask"): _blades(gl, R.gmask)\n'+a,1)
s=s.replace('func _finish(mt, f):','''func _blades(gl, q):   # real blades of grass near the player
	var gm = ImageTexture.create_from_image(Image.create_from_data(int(q[0]), int(q[1]), false, Image.FORMAT_L8, b.slice(o0 + int(q[2]), o0 + int(q[2]) + int(q[0]) * int(q[1])))); var r = RandomNumberGenerator.new(); r.seed = 7
	var P = PackedVector3Array(); var U = PackedVector2Array()
	for i in 7:
		var a = r.randf() * TAU; var o = Vector3(r.randf_range(-0.07, 0.07), 0, r.randf_range(-0.07, 0.07)); var w = Vector3(cos(a), 0, sin(a)) * r.randf_range(0.0022, 0.0038); var h = r.randf_range(0.030, 0.062); var t = Vector3(r.randf_range(-0.03, 0.03), h, r.randf_range(-0.03, 0.03))
		P.append_array([o - w, o + w, o + t]); U.append_array([Vector2(0, 0), Vector2(1, 0), Vector2(0.5, 1)])
	var a = []; a.resize(Mesh.ARRAY_MAX); a[Mesh.ARRAY_VERTEX] = P; a[Mesh.ARRAY_TEX_UV] = U; var me = ArrayMesh.new(); me.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a); var mm = MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.mesh = me; mm.instance_count = 7000
	for i in mm.instance_count: mm.set_instance_transform(i, Transform3D(Basis(Vector3.UP, r.randf() * TAU).scaled(Vector3.ONE * r.randf_range(0.8, 1.3)), Vector3(r.randf() * 13.0, 0, r.randf() * 13.0)))
	var mt = ShaderMaterial.new(); mt.shader = load("res://blades.gdshader"); mt.set_shader_parameter("lm", gl); mt.set_shader_parameter("gm", gm); mt.set_shader_parameter("gr", Vector4(gr[0], gr[1], gr[2], gr[3]))
	blades = MultiMeshInstance3D.new(); blades.multimesh = mm; blades.material_override = mt; blades.custom_aabb = AABB(Vector3(-100, -2, -100), Vector3(200, 4, 220)); add_child(blades)
func _finish(mt, f):''',1)
s=s.replace('var many = false; var dome','var many = false; var dome; var blades',1)
s=s.replace('	dome.position = cam.position\n','	dome.position = cam.position\n	if blades: blades.visible = walk\n',1)
open('godot/street.gd','w').write(s)
s=open('web/index.html').read();a="'grass','pic_asph'";assert s.count(a)==1;s=s.replace(a,"'pic_lawn','pic_brick','pic_grav','pic_asph'");open('web/index.html','w').write(s)
sub('street.py',[
("blob=[];off=0;","blob=[];off=0;gm=np.zeros((gh,gw),'u1');gm[:]=255;px=lambda c:np.stack([(np.asarray(c)[:,0]-GR[0])/gs,(np.asarray(c)[:,1]-GR[1])/gs],1).round().astype('i4')\n    for q in NOG.geoms if hasattr(NOG,'geoms') else [NOG]:cv2.fillPoly(gm,[px(q.exterior.coords)],0);[cv2.fillPoly(gm,[px(k.coords)],255) for k in q.interiors]\n    "),
("hd['atlas']=[AW","hd['gmask']=[gw,gh,put(gm)];hd['atlas']=[AW"),
# where grass does not grow: paving, houses and their planting beds
("flat('lawn',box(GR[0],GR[1],GR[2],GR[3]),0);","""EDGE={}   # a gravel strip where each house meets the lawn
for h,rs_ in dict(beach=[(-8.14,9.14,-8.6,4.4),(-2.9,9.14,4.3,6.0),(-8.1,-2.9,4.3,8.8)],vic=[(-6.2,6.2,-5.2,7.45),(-6.65,6.65,-10.7,-5.1)],craft=[(-6.7,3.8,-5.2,7.7),(3.7,9.8,-1.2,5.2),(-3.5,3.85,-8.6,-5.1)],villa=[(-6.7,6.7,-8.75,6.7),(3.9,6.7,6.6,7.4)],show=[(-11.0,11.0,-8.0,2.2)]).items():
    x,z,a,_=H[h];R=rot(a);g=unary_union([Polygon([(R@[p,0,q])[[0,2]]+[x,z] for p,q in((x0,z0),(x1,z0),(x1,z1),(x0,z1))]) for x0,x1,z0,z1 in rs_]);EDGE[h]=(g,g.buffer(.42,join_style=2).difference(g.buffer(-.3)))
pv=unary_union([road.buffer(3.0),*pads,*drives]);edge=unary_union([e[1] for e in EDGE.values()]).difference(pv);NOG=unary_union([road.buffer(.25),walkp,*pads,*drives,edge,*[e[0] for e in EDGE.values()]])
flat('grav',edge,.035,.035);flat('lawn',box(GR[0],GR[1],GR[2],GR[3]),0);"""),
])
