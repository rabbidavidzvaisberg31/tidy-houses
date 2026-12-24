"""Small procedural modelling kit. Units are metres, +Y up, +Z faces the player."""
import numpy as np
from math import pi, sin, cos
PLAIN,WOOD,WALL,UNLIT,FABRIC,METAL,GLASS,TILE,LEAF,STRIPE,GLITTER,MARBLE,CLOUD=range(13)

def hexc(h):
    h=h.lstrip('#'); return np.array([int(h[i:i+2],16)/255 for i in (0,2,4)])

class M:
    def __init__(s,P,N,F,c='#ffffff',rough=.5,pat=PLAIN,tint=0,uv=None):
        s.P=np.asarray(P,float).reshape(-1,3); s.N=np.asarray(N,float).reshape(-1,3); s.F=np.asarray(F,int).reshape(-1,3)
        n=len(s.P); s.C=np.tile(hexc(c) if isinstance(c,str) else c,(n,1)).astype(float)
        s.T=np.full(n,float(tint)); s.R=np.full(n,float(rough)); s.I=np.full(n,float(pat))
        s.U=np.zeros((n,2)) if uv is None else np.asarray(uv,float)
    def t(s,x=0,y=0,z=0): s.P=s.P+[x,y,z]; return s
    def s(s,x,y=None,z=None):
        y=x if y is None else y; z=x if z is None else z; k=np.array([x,y,z],float)
        s.P=s.P*k; N=s.N/k; s.N=N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
        if x*y*z<0: s.F=s.F[:,::-1]
        return s
    def r(s,ax,deg):
        a=np.radians(deg); c,n=np.cos(a),np.sin(a)
        R={'x':[[1,0,0],[0,c,-n],[0,n,c]],'y':[[c,0,n],[0,1,0],[-n,0,c]],'z':[[c,-n,0],[n,c,0],[0,0,1]]}[ax]
        R=np.array(R); s.P=s.P@R.T; s.N=s.N@R.T; return s
    def grad(s,a,b,axis=1):
        v=s.P[:,axis]; k=((v-v.min())/max(np.ptp(v),1e-9))[:,None]; s.C=hexc(a)*(1-k)+hexc(b)*k; return s
    def copy(s):
        import copy; return copy.deepcopy(s)
    def warp(s,f):
        """Deform by f(P)->P and rebuild smooth normals."""
        s.P=f(s.P.copy()); s.N=smooth(s.P,s.F); return s

def join(*ms):
    out=[]
    for m in ms:
        out.extend(m if isinstance(m,(list,tuple)) else [m])
    r=M([],[],[]); off=np.cumsum([0]+[len(m.P) for m in out])
    for a in 'PNCTRIU': setattr(r,a,np.concatenate([getattr(m,a) for m in out]))
    r.F=np.concatenate([m.F+o for m,o in zip(out,off)]); return r

def smooth(P,F):
    # weld by position so seams shade smoothly
    key=np.round(P*20000).astype(np.int64); _,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel()
    fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); A=np.zeros((inv.max()+1,3))
    for i in range(3): np.add.at(A,inv[F[:,i]],fn)
    N=A[inv]; return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)

def quads(nu,nv):
    i=np.arange((nu-1)*nv).reshape(nu-1,nv)[:,:-1].ravel()
    a,b,c,d=i,i+nv,i+nv+1,i+1
    return np.concatenate([np.stack([a,b,c],1),np.stack([a,c,d],1)])

def rbox(x,y,z,rad=.02,seg=0,k=2,bottom=True,grain=None,**kw):
    """Rounded box resting on y=0. seg = max edge length for light baking."""
    half=np.array([x,y,z])/2; rad=min(rad,half.min()*.98); inn=half-rad
    ang=np.tan(np.linspace(0,pi/4,k+1))
    def axis(i):
        n=max(1,int(np.ceil(2*inn[i]/seg))) if seg else 1
        mid=np.linspace(-inn[i],inn[i],n+1)
        pos=np.concatenate([np.full(k,-inn[i]),mid,np.full(k,inn[i])])
        d=np.concatenate([-ang[:0:-1],np.zeros(n+1),ang[1:]]); return pos,d
    ax=[axis(i) for i in range(3)]; Ps=[];Ns=[];Fs=[];Us=[];o=0
    g=int(np.argmax(half)) if grain is None else grain
    for w in range(3):
        u,v=(w+1)%3,(w+2)%3
        for sgn in (1,-1):
            pu,du=ax[u]; pv,dv=ax[v]
            PU,PV=np.meshgrid(pu,pv,indexing='ij'); DU,DV=np.meshgrid(du,dv,indexing='ij')
            D=np.zeros(PU.shape+(3,)); D[...,u]=DU; D[...,v]=DV; D[...,w]=sgn; D/=np.linalg.norm(D,axis=-1,keepdims=True)
            Q=np.zeros_like(D); Q[...,u]=PU; Q[...,v]=PV; Q[...,w]=sgn*inn[w]
            Q=Q+D*rad; f=quads(len(pu),len(pv)); f=f if sgn>0 else f[:,::-1]
            a=[i for i in range(3) if i!=g]; Q2=Q.reshape(-1,3)
            Us.append(np.stack([Q2[:,g],Q2[:,a[0]]+Q2[:,a[1]]],1))
            Ps.append(Q2);Ns.append(D.reshape(-1,3));Fs.append(f+o);o+=len(Q2)
    m=M(np.concatenate(Ps),np.concatenate(Ns),np.concatenate(Fs),uv=np.concatenate(Us),**kw)
    return m.t(0,half[1],0)

def lathe(prof,n=24,ang=360,**kw):
    p=np.array(prof,float); keep=[0]+[i for i in range(1,len(p)) if np.linalg.norm(p[i]-p[i-1])>1e-6]; p=p[keep]
    d=np.diff(p,axis=0); nn=np.stack([d[:,1],-d[:,0]],1); nn/=np.linalg.norm(nn,axis=1,keepdims=True)
    pts=[];nor=[];brk=[]
    for i in range(len(p)):
        if i==0: pts.append(p[0]);nor.append(nn[0]);brk.append(0);continue
        if i==len(p)-1: pts.append(p[i]);nor.append(nn[-1]);brk.append(1);continue
        if nn[i-1]@nn[i]>.6:
            a=nn[i-1]+nn[i]; pts.append(p[i]);nor.append(a/np.linalg.norm(a));brk.append(1)
        else: pts+= [p[i],p[i]];nor+=[nn[i-1],nn[i]];brk+=[1,0]
    pts=np.array(pts);nor=np.array(nor); th=np.linspace(0,np.radians(ang),n+1); m=len(pts)
    c,s=np.cos(th)[:,None],np.sin(th)[:,None]
    P=np.stack([pts[:,0]*s,np.broadcast_to(pts[:,1],(n+1,m)),pts[:,0]*c],-1); N=np.stack([nor[:,0]*s,np.broadcast_to(nor[:,1],(n+1,m)),nor[:,0]*c],-1)
    f=quads(n+1,m); bad=[j-1 for j in range(1,m) if brk[j]==0]
    col=f[:,0]%m if True else 0; nq=len(f)//2; base=f[:nq,0]%m; mask=~np.isin(base,bad); f=f[np.concatenate([mask,mask])]
    uv=np.stack([np.broadcast_to(pts[:,1],(n+1,m)),th[:,None]*pts[:,0].max()*np.ones((1,m))],-1)
    return M(P,N,f,uv=uv.reshape(-1,2),**kw)

def cyl(r,h,b=.01,n=24,r2=None,**kw):
    r2=r if r2 is None else r2; a=np.linspace(0,pi/2,4)
    pr=[(0,0)]+[(r-b+b*sin(t),b-b*cos(t)) for t in a]+[(r2-b+b*cos(t),h-b+b*sin(t)) for t in a]+[(0,h)]
    return lathe(pr,n,**kw)

def ball(rx,ry=None,rz=None,n=20,m=12,**kw):
    ry=rx if ry is None else ry; rz=rx if rz is None else rz
    t=np.linspace(-pi/2,pi/2,m+1); return lathe([(cos(a),sin(a)) for a in t],n,**kw).s(rx,ry,rz)

def surf(fn,nu,nv,wrap=False,flip=False,**kw):
    """Parametric surface; fn(u,v)->(x,y,z), u,v in 0..1"""
    U,V=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv),indexing='ij'); P=np.stack([np.broadcast_to(a,U.shape) for a in fn(U,V)],-1).reshape(-1,3)
    F=quads(nu,nv); F=F[:,::-1] if flip else F; ok=np.linalg.norm(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]),axis=1)>1e-12
    F=F[ok]; return M(P,smooth(P,F),F,uv=np.stack([U.ravel(),V.ravel()],1),**kw)

def tube(path,r,n=10,caps=True,**kw):
    p=np.asarray(path,float); r=np.broadcast_to(np.asarray(r,float),(len(p),)).copy()
    if caps:
        d0=p[0]-p[1];d0/=np.linalg.norm(d0);d1=p[-1]-p[-2];d1/=np.linalg.norm(d1)
        a=[(1,0),(.7,.7),(.38,.92)]
        p=np.concatenate([[p[0]+d0*r[0]*k for k,_ in a],p,[p[-1]+d1*r[-1]*k for k,_ in a[::-1]]]); r=np.concatenate([[r[0]*max(q,.02) for _,q in a],r,[r[-1]*max(q,.02) for _,q in a[::-1]]])
    T=np.gradient(p,axis=0);T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-9)
    up=np.array([0,1,0]) if abs(T[0][1])<.9 else np.array([1,0,0]); A=np.cross(T[0],up);A/=np.linalg.norm(A);As=[]
    for t in T:
        A=A-t*(A@t);A/=np.linalg.norm(A);As.append(A)
    As=np.array(As);B=np.cross(T,As);th=np.linspace(0,2*pi,n+1)
    P=p[:,None]+r[:,None,None]*(np.cos(th)[None,:,None]*As[:,None]+np.sin(th)[None,:,None]*B[:,None]); P=P.reshape(-1,3); F=quads(len(p),n+1)
    N=smooth(P,F); c=np.repeat(p,n+1,0)
    if np.mean(np.sum(N*(P-c),1))<0: F=F[:,::-1];N=-N
    L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))])
    return M(P,N,F,uv=np.stack([np.repeat(L,n+1),np.tile(th*r.mean(),len(p))],1),**kw)

def torus(R,r,n=24,m=10,ang=360,**kw):
    t=np.radians(np.linspace(0,ang,n+1)); P=np.stack([R*np.cos(t),R*np.sin(t),0*t],1)
    if ang<360: return tube(P,r,m,**kw)
    return surf(lambda u,v:((R+r*np.cos(2*pi*v))*np.cos(2*pi*u),(R+r*np.cos(2*pi*v))*np.sin(2*pi*u),r*np.sin(2*pi*v)),n+1,m+1,**kw)

def extrude(outline,depth,b=.01,**kw):
    """Star-shaped outline in XY (counter-clockwise), centred on z=0."""
    o=np.asarray(outline,float); n=len(o); c=o.mean(0); d=np.roll(o,-1,0)-np.roll(o,1,0); nr=np.stack([d[:,1],-d[:,0]],1);nr/=np.linalg.norm(nr,axis=1,keepdims=True)
    rings=[]; h=depth/2
    for t in np.linspace(0,pi/2,4): rings.append((o-nr*b*(1-np.sin(t)),-h+b*(1-np.cos(t))))
    rings=rings+[(q,-z) for q,z in rings[::-1]]
    rings=[(c+(rings[0][0]-c)*1e-3,-h)]+rings+[(c+(rings[-1][0]-c)*1e-3,h)]
    P=np.array([np.column_stack([np.vstack([q,q[:1]]),np.full(n+1,z)]) for q,z in rings]).reshape(-1,3)
    F=quads(len(rings),n+1)[:,::-1]; m=M(P,smooth(P,F),F,uv=P[:,:2],**kw); return m

def heart(s=1,n=40):
    t=np.linspace(0,2*pi,n,endpoint=False); return np.stack([16*np.sin(t)**3,13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t)],1)[::-1]/17*s
def star(s=1,k=5,inner=.5,sub=4):
    a=[]; v=[(s*(1 if i%2==0 else inner),pi/2+i*pi/k) for i in range(2*k)]; v=np.array([[r*cos(t),r*sin(t)] for r,t in v])
    for i in range(len(v)):
        for j in range(sub): a.append(v[i]*(1-j/sub)+v[(i+1)%len(v)]*j/sub)
    a=np.array(a)
    for _ in range(2): a=(np.roll(a,1,0)+2*a+np.roll(a,-1,0))/4
    return a
def panel(w,h,seg=.12,**kw):
    """Flat upright grid, centred in x, from y=0, facing +z."""
    nu=max(2,int(w/seg)+1);nv=max(2,int(h/seg)+1)
    m=surf(lambda u,v:((u-.5)*w,v*h,0*u),nu,nv,**kw); m.U=m.P[:,:2].copy(); m.N[:]=[0,0,1]; return m
