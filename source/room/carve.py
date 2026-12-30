"""An outside wall that runs on through one of the house's own rooms (a round tower set against the main block, a room built on later)
is cut away there. On foot near a porch the street's picture of the house is drawn too, and that wall would stand in the room."""
import json,struct,zlib,os
import numpy as np
from shapely.geometry import Polygon,LineString,box
from shapely.ops import triangulate
def rooms(h):
    f=f'/home/user/realroom/site/{h}.bin'
    if not os.path.exists(f):return []
    d=zlib.decompress(open(f,'rb').read());n=struct.unpack('<I',d[:4])[0];O=[]
    for q in json.loads(d[4:4+n])['rooms']:
        if q.get('out') is not None or q.get('hole'):continue
        lo,hi=q['lo'],q['hi'];p=box(lo[0],lo[2],hi[0],hi[2])
        if q.get('sides'):p=Polygon([t[1:3] for w,b in((0,0),(3,0),(2,1),(1,1)) for t in(q['sides'][w][::-1] if b else q['sides'][w])]).buffer(0)
        O.append((q['n'],p,lo[1],hi[1]))
    return O
def flat(T2,Q):   # triangles in the plane less the area Q: their corners in weights of the old ones
    out=[]
    for k,t in enumerate(T2):
        p=Polygon(t)
        if p.area<1e-9 or not p.intersects(Q):out.append((k,np.eye(3)));continue
        r=p.difference(Q)
        if r.area>p.area*(1-1e-6):out.append((k,np.eye(3)));continue
        M=np.linalg.inv(np.c_[t,np.ones(3)])
        for g in getattr(r,'geoms',[r]):
            if g.geom_type!='Polygon' or g.area<1e-7:continue
            for c in triangulate(g):
                if g.buffer(1e-6).contains(c.representative_point()) and g.contains(c.representative_point()):out.append((k,np.c_[np.array(c.exterior.coords)[:3],np.ones(3)]@M))
    return out
def less(P,F,pick,to2,Q):   # new corners and faces: the picked triangles lose Q
    T=P[F];I=np.where(pick)[0]
    if not len(I):return None
    out=flat([to2(T[i]) for i in I],Q)
    if len(out)==len(I) and all(np.allclose(w,np.eye(3)) for _,w in out):return None
    return I,[(I[k],w) for k,w in out]
def cut(h,PLN,VT,at):
    R,T0=at[1],at[2];RM=rooms(h);loc=lambda P:(np.asarray(P)-T0)@R;done=[]
    for q in PLN:
        if q['h']!=h or q.get('crv') or 'soft' in q:continue
        n=q['n']@R;ax=int(np.argmax(abs(n)))
        if ax==1 or abs(n[ax])<.9995:continue
        P=loc(q['P']);x=float(P[:,ax].mean());al=2-ax;to2=lambda t:t[:,[al,1]]
        for nm,p,y0,y1 in RM:
            b=p.bounds;c0,c1=(b[0],b[2]) if ax==0 else(b[1],b[3])
            if not c0+.012<x<c1-.012 or (c1-x if n[ax]>0 else x-c0)<.05:continue
            L=LineString([(x,b[1]-1),(x,b[3]+1)] if ax==0 else [(b[0]-1,x),(b[2]+1,x)]).intersection(p.buffer(-.012))
            if L.is_empty or L.length<.5:continue
            s=np.array([c for g in getattr(L,'geoms',[L]) for c in g.coords])[:,1 if ax==0 else 0];Q=box(s.min()-.03,y0-.02,s.max()+.03,y1+.02)
            A=sum(Polygon(to2(t)).intersection(Q).area for t in P[q['F']])
            if A<.9:continue
            r=less(P,q['F'],np.ones(len(q['F']),bool),to2,Q)
            if r is None:continue
            W=q['P'][q['F']];N=np.array([w@W[k] for k,w in r[1]]).reshape(-1,3) if r[1] else W[:1].reshape(-1,3)*0+W[0,0]
            F=np.arange(len(N)).reshape(-1,3);c=np.cross(N[F[:,1]]-N[F[:,0]],N[F[:,2]]-N[F[:,0]])@q['n'];q['F']=np.where((c<0)[:,None],F[:,::-1],F);q['P']=N;P=loc(N);done.append((nm,p,y0,y1,ax,x,al));print('carve',h,nm,'wall at','xyz'[ax],round(x,2),'less',round(A,1),'m2')
    for nm,p,y0,y1,ax,x,al in done:   # bands, corner stones and the like on that stretch of wall go too
        b=p.bounds;S=p.buffer(-.06).intersection(box(x-.45,b[1],x+.45,b[3]) if ax==0 else box(b[0],x-.45,b[2],x+.45));B=S.bounds
        if S.is_empty:continue
        for key,L in VT.items():
            if key[0]!=h:continue
            for j,(P0,N0,F0,t0) in enumerate(L):
                P=loc(P0);F0=np.asarray(F0)
                if not len(F0) or P[:,0].max()<B[0] or P[:,0].min()>B[2] or P[:,2].max()<B[1] or P[:,2].min()>B[3] or P[:,1].max()<y0 or P[:,1].min()>y1:continue
                T=P[F0];c=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);l=np.linalg.norm(c,axis=1)+1e-12;c=abs(c/l[:,None]);keep=[];parts=[];hit=False
                for i,t in enumerate(T):
                    if t[:,0].max()<B[0] or t[:,0].min()>B[2] or t[:,2].max()<B[1] or t[:,2].min()>B[3] or t[:,1].max()<y0 or t[:,1].min()>y1:keep.append(i);continue
                    a2=int(np.argmax(c[i]))
                    if a2==1 and c[i,1]>.99:
                        if not y0<t[:,1].mean()<y1:keep.append(i);continue
                        r=flat([t[:,[0,2]]],S)
                    elif c[i,a2]>.99:
                        m=t[:,a2].mean();o=2-a2;l2=LineString([(m,B[1]-1),(m,B[3]+1)] if a2==0 else [(B[0]-1,m),(B[2]+1,m)]).intersection(S)
                        if l2.is_empty or l2.length<.01:keep.append(i);continue
                        s=np.array([v for g in getattr(l2,'geoms',[l2]) for v in g.coords])[:,1 if a2==0 else 0];r=flat([t[:,[o,1]]],box(s.min(),y0-.02,s.max(),y1+.02))
                    else:
                        g=t.mean(0);r=[] if S.contains(LineString([(g[0],g[2]),(g[0]+1e-4,g[2])])) and y0<g[1]<y1 else [(0,np.eye(3))]
                    if len(r)==1 and np.allclose(r[0][1],np.eye(3)):keep.append(i);continue
                    hit=True;parts+=[(i,w) for _,w in r]
                if not hit:continue
                n0=len(P0);PP=[P0]+[w@P0[F0[i]] for i,w in parts];NN=[N0]+[w@N0[F0[i]] for i,w in parts];tt=[np.asarray(t0)]+[w@np.asarray(t0)[F0[i]] for i,w in parts];nf=[]
                for k,(i,w) in enumerate(parts):
                    q=PP[k+1];f=[n0+3*k,n0+3*k+1,n0+3*k+2];g=P0[F0[i]];nf.append(f if np.cross(q[1]-q[0],q[2]-q[0])@np.cross(g[1]-g[0],g[2]-g[0])>0 else f[::-1])
                F=np.concatenate([F0[keep].reshape(-1,3),np.array(nf,int).reshape(-1,3)]) if nf else F0[keep].reshape(-1,3)
                L[j]=(np.concatenate(PP),np.concatenate(NN),F.astype(int),np.concatenate(tt))
def house(h,dry=False):   # the same in the baked house itself, whose outside is drawn on its porches: python3 carve.py h…
    f=f'/home/user/realroom/site/{h}.bin';d=zlib.decompress(open(f,'rb').read());n=struct.unpack('<I',d[:4])[0];R=json.loads(d[4:4+n]);o=4+n;PR=[];PLN=[];VT={}
    for k,p in enumerate(R['parts']):
        a=np.frombuffer(d,'<f4',p['v']*6,o).reshape(2,-1,3).astype(float);F=np.frombuffer(d,'<u4',p['i'],o+p['v']*24).reshape(-1,3).astype(int);raw=d[o:o+p['v']*24+p['i']*4];o+=len(raw);PR.append(raw)
        if p['w']<20:continue
        if p['m']=='plane':
            if not p.get('crv'):PLN.append(dict(h=h,n=a[1][0],P=a[0],F=F[:,::-1],k=k,F0=F))
        elif p['m'] in('trim','pane') and p.get('mat')!='stain':
            b=min([q[1] for q in p['lf']]) if p.get('lf') else p['v'];st=(F<b).all(1);VT[h,k]=[(a[0][:b],a[1][:b],F[st],np.zeros(b))];PR[-1]=(raw,a,F,b,st,VT[h,k][0])
    was={q['k']:q['P'] for q in PLN};cut(h,PLN,VT,(h,np.eye(3),np.zeros(3)));out=[];ch=0
    enc=lambda P,N,F:P.astype('<f4').tobytes()+N.astype('<f4').tobytes()+F.astype('<u4').tobytes()
    for q in PLN:
        if q['P'] is not was[q['k']]:p=R['parts'][q['k']];p.update(v=len(q['P']),i=int(q['F'].size));PR[q['k']]=enc(q['P'],np.tile(q['n'],(len(q['P']),1)),q['F'][:,::-1]);ch+=1
    for (_,k),L in VT.items():
        raw,a,F,b,st,t0=PR[k];p=R['parts'][k]
        if L[0] is t0:PR[k]=raw;continue
        P,N,Fs,_t=L[0];s=len(P)-b;g=F[~st];PR[k]=enc(np.r_[P,a[0][b:]],np.r_[N,a[1][b:]],np.r_[Fs,np.where(g>=b,g+s,g)]);p.update(v=int(len(P)+p['v']-b),i=int(Fs.size+g.size));ch+=1
        if p.get('lf'):p['lf']=[[q[0],q[1]+s,q[2]+s,*q[3:]] for q in p['lf']]
    if not ch or dry:return ch
    j=json.dumps(R,separators=(',',':')).encode();j+=b' '*(-len(j)%4);open(f,'wb').write(zlib.compress(struct.pack('<I',len(j))+j+b''.join(PR)+d[o:],6));return ch
if __name__=='__main__':
    import sys
    A=sys.argv[1:]
    for h in A:
        if h[0]!='-':print(h,house(h,'--dry' in A),'parts changed',flush=True)
