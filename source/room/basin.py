"""Real bowls for sinks: cuts a hole through whatever stands there and sets a deep bowl into it"""
import numpy as np
from make import smooth,cyl
def ring_(a,b,e,n,x,z):   # half width, half depth; e=2 an oval, 6 a rectangle with soft corners; the last point repeats the first
    t=np.linspace(0,2*np.pi,n+1);c,s=np.cos(t),np.sin(t);r=(np.abs(c)**e+np.abs(s)**e)**(-1/e);return np.c_[x+max(a,0)*r*c,z+max(b,0)*r*s]
def _split(T,D):   # a flat piece along a line: the part where D<=0, the part where D>=0
    i,o=[],[]
    for j in range(len(T)):
        q=(j+1)%len(T);a,b=D[j],D[q]
        if a<=0:i.append(T[j])
        if a>=0:o.append(T[j])
        if a*b<0:v=T[j]+(T[q]-T[j])*(a/(a-b));i.append(v);o.append(v)
    return (i if len(i)>2 and min(D)<-1e-7 else []),(o if len(o)>2 and max(D)>1e-7 else [])
def cut(m,Q,y0,y1):   # take away everything inside the outline between two heights
    lo,hi=Q.min(0),Q.max(0);k=len(Q);E=[(Q[j],np.array([Q[(j+1)%k,1]-Q[j,1],Q[j,0]-Q[(j+1)%k,0]])) for j in range(k)]
    for mt,L in list(m.p.items()):
        for w,(P,F,U,C,N) in enumerate(L):
            F=np.asarray(F);t=P[F];a_,b_=t.min(1),t.max(1);b=(b_[:,1]>y0)&(a_[:,1]<y1)&(b_[:,0]>lo[0])&(a_[:,0]<hi[0])&(b_[:,2]>lo[1])&(a_[:,2]<hi[1])
            if not b.any():continue
            A=np.c_[P,U,C,smooth(P,F) if N is None else N];nu=U.shape[1];V=[];G=[];n0=len(A)
            for f in F[b]:
                T=[A[i] for i in f];O=[]
                for s,h in((-1,y0),(1,y1)):   # what is below and above stays
                    if T:T,o=_split(T,[s*(v[1]-h) for v in T]);o and O.append(o)
                for p,n in E:
                    if T:T,o=_split(T,[(v[[0,2]]-p)@n for v in T]);o and O.append(o)
                for o in O if T else [[A[i] for i in f]]:c=n0+len(V);V.extend(o);G.extend([c,c+i,c+i+1] for i in range(1,len(o)-1))
            A=np.r_[A,np.array(V)] if V else A;F2=np.r_[F[~b],np.array(G,int).reshape(-1,3)];u,i=np.unique(F2,return_inverse=True);A=A[u];c=3+nu;n=A[:,c+3:c+6];L[w]=(A[:,:3],i.reshape(-1,3),A[:,3:c],A[:,c:c+3],n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12))
        m.p[mt]=[r for r in L if len(r[1])]
        if not m.p[mt]:del m.p[mt]
def bowl(m,mat,a,b,y,dp,x=0.,z=0.,e=2.,C=(1,1,1),rim=.022,lip=.010,n=40,drain='steel',DC=(.75,.75,.76),shell=0,dark=.60,above=.03,under=.03,turn=.35):
    """a, b: half width and depth of the opening; y: height of the worktop; dp: how deep; lip: how far the rim stands up; turn: how round the bottom is; shell: also the outside, for bowls seen from below"""
    cut(m,ring_(a+rim*.4,b+rim*.4,e,n,x,z)[:-1],y-dp-under,y+above);h=min(a,b)
    lv=[(rim,-.002,1.),(rim*.96,lip*.7,1.),(rim*.62,lip,1.),(rim*.25,lip*.9,.99),(0,lip*.2,.97)] if rim else [(.002,0,1.),(0,-.003,.98)];k=len(lv)-1
    for t in np.linspace(0,1,8)[1:]:g=t*np.pi/2;lv.append((-h*((.10+turn)*(1-np.cos(g))+.05*t),-dp*.94*np.sin(g)**.72,1-(1-dark)*np.sin(g)))   # walls fall steeply, then turn into the bottom
    lv+=[(-h*.80,-dp*.985,dark),(-h,-dp,dark*.97)];R=[np.insert(ring_(a+o,b+o,e if o>-h*.6 else 2+(e-2)*.35,n,x,z),1,y+q,1) for o,q,_ in lv];V=np.concatenate(R);K=np.repeat([c for *_,c in lv],n+1)[:,None]*np.asarray(C,float);w=n+1;j=np.arange(n)
    F=np.concatenate([np.r_[np.c_[i*w+j,(i+1)*w+j,(i+1)*w+j+1],np.c_[i*w+j,(i+1)*w+j+1,i*w+j+1]] for i in range(len(lv)-1)]);f=F[2*n*(len(lv)-3)+5];F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])[1]>0 else F[:,::-1];uv=V[:,[0,2]]+V[:,[1,1]]*.5;m.add(mat,V,F,uv,K,smooth(V,F))
    if shell:W=V.copy();W[:,1]-=.012;W[:,[0,2]]=(W[:,[0,2]]-[x,z])*(1+.012/h)+[x,z];G=F[(F>=w*k).all(1)][:,::-1];m.add(mat,W,G,uv,np.broadcast_to(np.asarray(C,float)*.92,W.shape),smooth(W,G))
    if drain:cyl(m,drain,.021,.004,(x,y-dp+.0005,z),None,18,DC);cyl(m,'black',.011,.002,(x,y-dp+.0040,z),None,12,(.12,.12,.12))
