# where the head and tail lights of every vehicle are, measured on the models -> godot/beams.gd
import json,numpy as np,itemview as I
C=json.load(open('site/catalog.json'));C=C if isinstance(C,list) else list(C.values());o=[]
for c in C:
    if not(c['g'] in('Cars','Trucks and buses','Motorcycles') or c['id']=='gc_body'):continue
    m=I.mesh(c['id']).p
    if 'carlamp' not in m:continue
    P,N,F,U,Co=(list(m['carlamp'][0])+[None]*5)[:5]
    P=np.concatenate([q[0] for q in m['carlamp']]);K=[q for q in m['carlamp'][0] if hasattr(q,'shape') and q.ndim==2 and q.shape[0]==len(P) and q.shape[1]==3];Cc=K[-1]
    red=(Cc[:,0]>2.2*np.maximum(Cc[:,1],.02));zf=P[~red][:,2].max() if (~red).any() else P[:,2].max();f=P[(~red)&(P[:,2]>zf-.45)];x=np.abs(f[:,0]).max();lone=x<.16
    out=np.abs(f[:,0])>.55*x;g=f if lone else f[out];mid=lambda v:round(float(v.min()+v.max())/2,3);h=[0 if lone else mid(np.abs(g[:,0])),round(mid(g[:,1])+.2*float(np.ptp(g[:,1])),3),round(float(np.quantile(g[:,2],.85))+.015,3)]
    A=np.concatenate([q[0] for v in m.values() for q in v]);y0,y1=(.45,1.05) if not c['id'].startswith('mot') else (.45,.95);x_=h[0]*.98
    q=A[(A[:,1]>y0)&(A[:,1]<y1)&(np.abs(np.abs(A[:,0])-x_)<.14)];zb=q[:,2].min();q=q[q[:,2]<zb+.03];t=[h[0],round(float(np.clip(np.median(q[:,1]),.55,.95)),3),round(float(zb)-.01,3)]
    o.append(f'"{c["id"]}": [{h}, {t if t else "null"}]');print(c['id'],h,t)
open('godot/beams.gd','w').write('extends Object\n# written by beams.py: for each vehicle its head lights and its tail lights: half the distance between them (0: a single one), height, how far along\nconst B = {'+', '.join(o)+'}\n')
