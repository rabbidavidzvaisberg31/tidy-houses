"""Which way does each room face when it opens? Finds rooms whose furniture is mostly behind the viewer.
views.json holds the ones changed after looking at pictures (ab.js); slimhouse.mjs puts them into the finished houses"""
import json,math,zlib,struct,sys,glob,os
C={e['id']:e for e in json.load(open('site/catalog.json'))}
V=json.load(open('views.json'))
only=[a for a in sys.argv[1:] if a[0]!='-'];n=bad=0
H=[h for h in 'beach vic craft villa ranch tiny lodge school factory barca deco greek glas pomo shot prair kyoto vien brown riad cargo tudor treeh seven castle paris lhouse singa baire auck sanaa haiti gonda haban beij hanok lagos telav scot thai sydn pueb djen hanoi nasr andal gyre oasis cairo levan jord stak tokyo marin queen persi tashk hoop havel himal colon cape onda recre libr svalb torf dacha pent cotta mill octa sheph cabo afram sanfr earth dome dutch cresc chato bavar bohem calco neco farmh neocl venez montr wald club sailb jer grdn prk splt van camper tent yach hbot bunkr sovi mobil eigh bauh swah palaf finca spanish chalet'.split() if not only or h in only]
for h in H:
    b=open(f'site/{h}.bin','rb').read();b=zlib.decompress(b) if b[0]==0x78 else b;hl=struct.unpack('<I',b[:4])[0];R=json.loads(b[4:4+hl]);rooms=R['rooms']
    for q in rooms:q['yaw']=V.get(h,{}).get(q['id'],q['yaw'])
    I=json.load(open(f'site/start{"_"+h if h!="room" else ""}.json'))['i'];S=[[] for _ in rooms]
    for r in I:
        c=C.get(r[1])
        if not c or r[6]:continue
        x,y,z=r[3];best=None
        for i,q in enumerate(rooms):
            d=sum(max(q['lo'][k]-r[3][k],r[3][k]-q['hi'][k],0)**2 for k in(0,1,2))
            if best is None or d<best[0]-1e-6:best=(d,i)
        s=c.get('s') or c.get('d') or [.5,.5,.5];q=rooms[best[1]]
        if c['k']=='c':continue
        m=(max(s[0],s[2])*s[1])**.8 if isinstance(s,list) else .3
        S[best[1]].append((m,x-(q['lo'][0]+q['hi'][0])/2,z-(q['lo'][2]+q['hi'][2])/2,(q['hi'][0]-q['lo'][0])/2,(q['hi'][2]-q['lo'][2])/2))
    for i,q in enumerate(rooms):
        if len(S[i])<2:continue
        n+=1
        # the camera looks along (-sin yaw, -cos yaw): furniture far along that line is seen best
        def sc(a):
            dx,dz=-math.sin(a),-math.cos(a);return sum(m*(x/w*abs(w)*dx+z/d*abs(d)*dz)/max(w,d) for m,x,z,w,d in S[i])/sum(m for m,*_ in S[i])
        cand=[k*math.pi/2+o for k in range(4) for o in(-.5,-.35,.35,.5)]
        now=sc(q['yaw']);a=max(cand,key=sc);t=sc(a)
        if now<-.12 and t>.12:
            bad+=1;print(f"{h:7}{i:3} {q['id'] if isinstance(q['id'],str) else ''} {q['yaw']:.2f} -> {a:.2f}  score {now:.2f} -> {t:.2f} pieces {len(S[i])} out={bool(q.get('out'))} dist={min(max(max(q['hi'][0]-q['lo'][0],q['hi'][2]-q['lo'][2])*.98+.4,3.6),6.4):.2f}")
print(n,'rooms',bad,'badly framed')
