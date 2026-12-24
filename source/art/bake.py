"""Bakes soft bounced light into every vertex, then writes compact binaries for Godot."""
import sys,json,struct,os
from rooms import *; from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
OUT='../godot/raw/'; os.makedirs(OUT,exist_ok=True)
def lin(c): return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def scene(P,F):
    s=rs.EmbreeScene(); TriangleMesh(s,P[F].astype(np.float32)); return s
def basis(N):
    a=np.where(np.abs(N[:,[1]])<.9,[[0,1,0]],[[1,0,0]]); T=np.cross(a,N);T/=np.linalg.norm(T,axis=1,keepdims=True); return T,np.cross(N,T)
def dirs(N,T,Bt,u,v): r=np.sqrt(u)[:,None];ph=2*pi*v[:,None]; return T*r*np.cos(ph)+Bt*r*np.sin(ph)+N*np.sqrt(1-u)[:,None]
def save(name,m,L):
    n=len(m.P);F=m.F[:,::-1].astype(np.uint32)   # Godot front faces are clockwise
    C=np.clip(np.column_stack([m.C,m.T]),0,1)
    with open(OUT+name+'.bin','wb') as f:
        f.write(struct.pack('<II',n,F.size)); f.write(m.P.astype('<f4').tobytes());f.write(m.N.astype('<f4').tobytes());f.write(C.astype('<f4').tobytes())
        f.write(np.column_stack([m.R,m.I]).astype('<f4').tobytes());f.write(m.U.astype('<f4').tobytes());f.write((np.clip(np.column_stack([L/4,np.ones(n)]),0,1)*255).round().astype('u1').tobytes());f.write(F.tobytes())
def bake_item(name,m,rays=96):
    P=m.P;lo=P[:,1].min();e=.6
    q=np.array([[-e,lo-.004,-e],[e,lo-.004,-e],[e,lo-.004,e],[-e,lo-.004,e]]); hang=lo<-.1
    s=scene(np.concatenate([P,q]),np.concatenate([m.F,np.array([[0,2,1],[0,3,2]])+len(P)]) if not hang else m.F); T,Bt=basis(m.N); rng=np.random.RandomState(0); acc=np.zeros(len(P))
    for k in range(rays):
        D=dirs(m.N,T,Bt,np.full(len(P),(k+.5)/rays),(rng.rand(len(P))*.12+k*.618)%1); t=s.run((P+m.N*.003).astype(np.float32),D.astype(np.float32),query='DISTANCE'); acc+=np.clip(np.minimum(t,9)/.28,0,1)
    ao=acc/rays; save(name,m,np.repeat((.25+.75*ao)[:,None],3,1)*1.0)
def bake_room(fn,rays=112):
    R,L=fn(); m=join(*R.m); 
    if '--fast' in sys.argv: rays=24
    P,N,F=m.P,m.N,m.F; s=scene(P,F); n=len(P); T,Bt=basis(N); rng=np.random.RandomState(0)
    key=np.array(L['key'],float);key/=np.linalg.norm(key); kc=np.array(L['keyc'])*1.0; env=np.array(L['env']); alb=lin(m.C)*.92; un=(m.I==UNLIT)|(m.I==CLOUD); O=(P+N*.006).astype(np.float32)
    ndl=np.clip(N@key,0,1); 
    # the ceiling does not block the key light, as on a film set
    noc=~(P[F].min(1)[:,1]>4.4); sk=scene(P,F[noc]); vis=sk.run(O,np.tile(key.astype(np.float32),(n,1)),query='DISTANCE')>50
    E0=(ndl*vis)[:,None]*kc; rad=np.where(un[:,None],lin(m.C)*L['sky']*1.6,alb*E0); base=rad.copy(); E=None
    for bounce in range(2):
        acc=np.zeros((n,3))
        for k in range(rays if bounce else rays//2):
            K=rays if bounce else rays//2
            D=dirs(N,T,Bt,np.full(n,(k+.5)/K),(rng.rand(n)*.1+k*.618)%1).astype(np.float32); h=s.run(O,D,query='INTERSECT'); hit=h>=0
            e=env*(.62+.38*np.clip(D[:,[1]]+.35,0,1))*np.clip(.55+.6*D[:,[2]],.1,1)
            hh=F[h[hit]]; e[hit]=rad[hh].mean(1); acc+=e
        E=acc/K; rad=base+np.where(un[:,None],0,alb*E)
    E[un]=1; save('room_'+L['name'],m,E*1.12)
    if R.g: save('glass_'+L['name'],join(*R.g),np.ones((len(join(*R.g).P),3)))
    json.dump(dict(surfaces=R.S,light=L),open(OUT+L['name']+'.json','w')); print(L['name'],n,len(F),'E',E[~un].mean(0).round(2),flush=True)
if __name__=='__main__':
    w=sys.argv[1]
    if w=='items':
        for k,f in I.items(): bake_item('item_'+k,f())
        print('items ok')
    else: bake_room(ROOMS[w])
