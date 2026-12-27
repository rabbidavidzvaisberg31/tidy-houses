"""Picks the way each room of a new house faces when it opens: most of its furniture in view, none of it hidden with the wall at the viewer's back. python3 autoview.py house ... -> views.json (rooms already chosen by eye stay)"""
import json,math,struct,sys,zlib
src=open('nofront.py').read().split('for h in H:')[0];exec(src)
for h in H:
    b=zlib.decompress(open(f'site/{h}.bin','rb').read());R=json.loads(b[4:4+struct.unpack('<I',b[:4])[0]])['rooms'];I=json.load(open(f'site/start_{h}.json'))['i'];o=V.setdefault(h,{})
    for q in R:
        if q["id"] in o or q.get("out"):continue
        T=[r for r in I if r[1] in C and all(q['lo'][k]-.1<=r[3][k]<=q['hi'][k]+.1 for k in(0,1,2)) and C[r[1]]['k'] in('f','w') and not r[6] and not r[1].startswith('dr')];F_=[r for r in T if C[r[1]]['k']=='f'];w,d=(q['hi'][0]-q['lo'][0])/2,(q['hi'][2]-q['lo'][2])/2;x0,z0=(q['hi'][0]+q['lo'][0])/2,(q['hi'][2]+q['lo'][2])/2
        if len(T)<2:continue
        A=lambda r:(max(C[r[1]]['s'][0],C[r[1]]['s'][2])*C[r[1]]['s'][1])**.8;al=sum(map(A,T))
        def sc(a):dx,dz=-math.sin(a),-math.cos(a);return sum(A(r)*((r[3][0]-x0)*dx+(r[3][2]-z0)*dz)/max(w,d) for r in T)/al-1.4*sum(A(r) for r in F_ if hid(q,r,a))/al
        n=sc(q['yaw']);a=max([k*math.pi/2+t for k in range(4) for t in(-.5,-.35,.35,.5)],key=sc)
        if sc(a)>n+.12:o[q['id']]=round((a+math.pi)%(2*math.pi)-math.pi,2);print(h,q['id'],round(q['yaw'],2),'->',o[q['id']],round(n,2),round(sc(a),2))
json.dump(V,open('views.json','w'))
