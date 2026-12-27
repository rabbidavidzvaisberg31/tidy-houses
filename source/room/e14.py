from e1h import sub
p='godot/project.godot';s=open(p).read()
if 'd_lit' not in s:open(p,'a').write('d_lit={\n"type": "float",\n"value": 1.0\n}\n')
for f,o in(('street',[('c+=em*','c+=d_lit*em*'),('if(kind==4) k+=','if(kind==4) k+=d_lit*')]),('pane',[('float on=step(0.42,ti);','float on=step(0.42,ti)*d_lit;')]),('glow',[('*0.55*nt;','*0.55*nt*d_lit;')])):
    p=f'godot/{f}.gdshader';s=open(p).read();k=s.index('\n')+1;open(p,'w').write(s[:k]+'global uniform float d_lit;\n'+s[k:]);sub(p,o)
sub('godot/street.gd',[('lampk = float(d.k);','lampk = 0.0 if d.get("off") else float(d.k); RenderingServer.global_shader_parameter_set("d_lit", minf(lampk, 1.3));')])
sub('web/index.html',[('r.slice(1,6)))','[...r.slice(1,6),r[8]?1:0]))'),
("const{t,b,w,k}=v;store.set('house.outlight',{t,b,w,k});send('st',{light:{t,b,w,k}})","const{t,b,w,k}=v,off=outl().off;store.set('house.outlight',{t,b,w,k,off});send('st',{light:{t,b,w,k,off}})"),
("allLamps=on=>{if(!SX||YD)return send('lamp',{all:on});","allLamps=on=>{if(!SX||YD)return send('lamp',{all:on});store.set('house.outlight',{...outl(),off:!on});setL(outl());"),
("on=L.some(x=>x[8]);$('lall').hidden=!L.length;","st=SX&&!YD,on=st?!l.off:L.some(x=>x[8]);$('lall').hidden=!st&&!L.length;")])
