"""Which pieces are out of sight when a room opens, and from which side would more be seen? python3 nofront.py [house ...] (same rule as _blocks in godot/main.gd)"""
import json,zlib,struct,math,sys
C=__import__('catl').cat();V=json.load(open('views.json'))
H=sys.argv[1:] or 'beach vic craft villa ranch tiny lodge school factory barca deco greek glas pomo shot prair kyoto vien brown riad cargo tudor treeh seven castle paris lhouse singa baire auck sanaa haiti gonda haban beij hanok lagos telav scot thai sydn pueb djen hanoi nasr andal gyre oasis cairo levan jord stak tokyo marin queen persi tashk hoop havel himal colon cape onda recre libr svalb torf dacha pent cotta mill octa sheph cabo afram sanfr earth dome dutch cresc chato bavar bohem calco neco farmh neocl venez montr wald club sailb jer grdn prk splt van camper tent yach hbot bunkr sovi mobil eigh bauh swah palaf finca spanish chalet'.split()
def hid(q,r,yaw):
    c=C[r[1]];s=c['s']
    if s[1]<1.15 or s[0]*s[2]<.1 or r[7]>=0:return 0
    a=abs(math.sin(r[4]))>.7;w,d=(s[2],s[0]) if a else (s[0],s[2]);x,y,z=r[3];t=.3 if c.get('up') else .8
    hx=w>t and d<1.3;hz=d>t and w<1.3;cx,cz=math.sin(yaw),math.cos(yaw)
    return (cz<-.05 and hx and z-d/2-q['lo'][2]<.3) or (cx<-.05 and hz and x-w/2-q['lo'][0]<.3) or (cz>.05 and hx and q['hi'][2]-z-d/2<.3) or (cx>.05 and hz and q['hi'][0]-x-w/2<.3)
for h in H:
    b=zlib.decompress(open(f'site/{h}.bin','rb').read());R=json.loads(b[4:4+struct.unpack('<I',b[:4])[0]])['rooms'];I=json.load(open(f'site/start_{h}.json'))['i']
    for q in R:
        y=V.get(h,{}).get(q['id'],q['yaw'])
        T=[r for r in I if all(q['lo'][k]-.1<=r[3][k]<=q['hi'][k]+.1 for k in(0,1,2)) and C[r[1]]['k']=='f' and not r[6]]
        L=[r for r in T if hid(q,r,y)]
        if not L or q.get('out'):continue
        A=lambda r:C[r[1]]['s'][0]*C[r[1]]['s'][1];f=lambda a:sum(A(r) for r in T if hid(q,r,a));al=sum(map(A,T))
        best=min((round(f(a),1),abs(a-y),a) for a in[y]+[k*math.pi/2+t for k in range(4) for t in(-.35,.35)])
        print(f'{h:8s}{q["id"]:10s}{100*f(y)/al:3.0f}% of {al:4.1f} hidden; at {best[2]:.2f} {100*best[0]/al:3.0f}%',[r[1] for r in L],f'now {y:.2f}')
