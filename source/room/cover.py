# which spots of the porches, decks and terraces have a roof over them, so rain and snow stay out: python3 cover.py -> godot/cover.gd
import struct,json,zlib,numpy as np,os
from embreex import rtcore_scene as rs;from embreex.mesh_construction import TriangleMesh
def load(p):
    b=open(p,'rb').read();b=zlib.decompress(b) if b[:1]==b'x' else b;n=struct.unpack('<I',b[:4])[0];return json.loads(b[4:4+n]),b,4+n
out={}
R0,b0,o0=load('site/h_street.bin')
for h in 'beach vic craft villa ranch tiny lodge school factory barca deco greek glas pomo shot prair kyoto vien brown riad cargo tudor treeh seven castle paris lhouse singa baire auck sanaa haiti gonda haban beij hanok lagos telav scot thai sydn pueb djen hanoi nasr andal gyre gyrea gyreb gyrec oasis cairo levan jord stak tokyo marin queen persi tashk hoop hoopa hoopb hoopc havel himal colon cape onda recre libr svalb torf dacha pent penta pentb pentc pentd cotta mill octa sheph cabo afram sanfr earth dome dutch cresc chato bavar bohem calco neco farmh neocl venez montr wald club sailb jer grdn prk splt van camper tent yach hbot bunkr sovi mobil eigh bauh swah palaf finca spanish chalet'.split():
    R,b,o=load(f'site/h_{h}.bin');hb='pent' if h[:4]=='pent' else 'hoop' if h[:4]=='hoop' else 'gyre' if h[:4]=='gyre' else h;lot=f'site/h_lot_{hb}_L.bin';lot=next((q for q in [lot]+[f'site/h_lot_{hb}_{k}.bin' for k in('R','Lr','D')] if os.path.exists(q)),lot);S,sb,so=load(lot) if os.path.exists(lot) else (R0,b0,o0)
    H=[q for q in S['houses'] if q['id']==hb][0];T=[]
    for g in S['groups']:
        if g['h']!=hb or g['t'] in('ground','leaf'):continue
        P=np.frombuffer(sb,'<u2',g['n']*3,so+g['P']).reshape(-1,3)*np.array(g['sp'])/65535+np.array(g['lo']);I=np.frombuffer(sb,'<i4',g['i'],so+g['I']).reshape(-1,3);T.append(P[I])
    T=np.concatenate(T);c,s=np.cos(H['a']),np.sin(H['a']);d=T-np.array([H['x'],H['y'],H['z']]);T=np.stack([d[...,0]*c-d[...,2]*s,d[...,1],d[...,0]*s+d[...,2]*c],-1)
    sc=rs.EmbreeScene();m=TriangleMesh(sc,T.astype('f4'));L=[]
    ins=[q for q in R['rooms'] if q.get('out') is None];lo=np.min([q['lo'] for q in ins],0);hi=np.max([q['hi'] for q in ins],0)
    for q in R['rooms']:
        if q.get('out') is None:L.append([*[round(v,2) for v in (q['lo'][0]-.12,q['lo'][2]-.12,q['hi'][0]+.12,q['hi'][2]+.12,q['lo'][1]-.1,q['hi'][1]+.25)],0]);continue
        a,z=q['lo'],q['hi'];xs=np.arange(a[0]-.6,z[0]+.6,.2)+.1;zs=np.arange(a[2]-.6,z[2]+.6,.2)+.1;X,Z=np.meshgrid(xs,zs);O=np.stack([X.ravel(),np.full(X.size,a[1]+1.2),Z.ravel()],1).astype('f4');D=np.tile(np.array([0,1,0],'f4'),(len(O),1))
        t=sc.run(O,D,query='DISTANCE').reshape(X.shape);C=t<9;y=a[1]+1.2+float(np.median(t[C])) if C.any() else 0;tot=C.sum()
        for _ in range(4):   # the largest covered rectangle, again and again
            best=(0,);n,mm=C.shape;hh=np.zeros(mm,int)
            for i in range(n):
                hh=np.where(C[i],hh+1,0)
                for j in range(mm):
                    k=99
                    for e in range(j,mm):
                        k=min(k,hh[e]);
                        if k==0:break
                        A=k*(e-j+1)
                        if A>best[0]:best=(A,i-k+1,i,j,e)
            if best[0]<25:break
            _,i0,i1,j0,j1=best;C[i0:i1+1,j0:j1+1]=0;L.append([round(float(v),2) for v in(xs[j0]-.1,zs[i0]-.1,xs[j1]+.1,zs[i1]+.1,a[1]-.1,y)]+[1])
        print(h,q['id'],'covered',round(100*tot/C.size),'%')
    out[h]=L
open('godot/cover.gd','w').write('extends RefCounted\n## made by cover.py: what is under a roof, [x0, z0, x1, z1, from, to]; rooms come first, then the sheltered parts of porches\nconst C = '+json.dumps({h:[v for v in L if v[6]==0]+[v for v in L if v[6]] for h,L in out.items()},separators=(',',':'))+'\n');print({h:len(v) for h,v in out.items()})
