"""What the boats share: a hull that ends in a bow, solid outlines, dark glass bands, guards of glass or steel, a gangway"""
import numpy as np,make as K
from ext import *
class Bow:   # row: height, how far the bow reaches ahead of xb, how full it is; the first row is the top of the bulwark
    US=(0,.20,.40,.60,.80,1.)
    def __init__(s,ext,xb,hw,row,climb,d=1):s.ext,s.xb,s.hw,s.row,s.climb,s.d=ext,xb,hw,row,climb,d   # d=-1: the same shape at the other end, a pointed stern
    def edge(s,u,r=1):y,L,p=s.row[r];return s.xb-s.d*L*u,s.hw*(1-u**p)
    def bulw(s,x):return s.row[0][0]*min(1,max(0,s.d*(s.xb-x)/s.climb))   # the bulwark climbs out of the deck toward the bow
    def planes(s,PL,mats,deck=-.045):
        tri=tri_(PL,s.ext);n=len(s.row);P=[[(s.edge(u,r)[0],s.row[r][0] if r else s.bulw(s.edge(u,0)[0]),s.edge(u,r)[1]) for r in range(n)] for u in s.US]
        for A,B in zip(P,P[1:]):
            for q in(1,-1):
                g=lambda p:(p[0],p[1],q*p[2])
                for i,m in enumerate(mats):a,b,c,d=g(A[i]),g(B[i]),g(B[i+1]),g(A[i+1]);o=(-.6*s.d,.0,q);tri(a,b,c,o,m);tri(a,c,d,o,m)
        pts=[s.edge(u) for u in np.linspace(0,1,11)];X=min(s.xb,s.xb-s.d*s.row[1][1]);H=s.hw;poly=[(x-X,z+H) for x,z in pts]+[(x-X,H-z) for x,z in pts[::-1][1:]]
        PL.append((s.ext,22,(X,deck,-H),(1,0,0),(0,0,1),s.row[1][1],2*H,(0,1,0),ROOF,[],poly))
    def trim(s,m,rail,guard,mat='mirror',r=.026):   # the inner side of the bulwark, a rail on it, a guard along the edge of the deck
        for q in(1,-1):
            for a,b in zip(s.US,s.US[1:]):
                p,k=s.edge(a,0),s.edge(b,0);s.inner(m,s.edge(a),s.edge(b),p,k,q);rod(rail,mat,(p[0],s.bulw(p[0]),q*p[1]),(k[0],s.bulw(k[0]),q*k[1]),r)
            E=[(x+.10*s.d,max(0,z-.05)) for x,z in(s.edge(u) for u in s.US)]
            for a,b in zip(E,E[1:]):guard((a[0],q*a[1]),(b[0],q*b[1]))
    def inner(s,m,a,b,c,d,q):
        e=.05;f=e*s.d;P=np.array([(a[0]+f,-.05,q*max(0,a[1]-e)),(b[0]+f,-.05,q*max(0,b[1]-e)),(d[0]+f,s.bulw(d[0]),q*max(0,d[1]-e)),(c[0]+f,s.bulw(c[0]),q*max(0,c[1]-e))]);n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n)+1e-9;F=np.array([[0,1,2],[0,2,3]]);k=n[0]*s.d-n[2]*q>0;m.add('ext',P,F if k else F[:,::-1],np.zeros((4,2)),N=np.tile(n if k else -n,(4,1)))
def solid(m,mat,P,h,ax=1):   # an outline given thickness: ax 1 lies flat (x,z) from h[0] to h[1], ax 2 stands (x,y) between two z
    import shapely.geometry as sg,shapely.ops as so
    P=[tuple(map(float,q)) for q in P];g=sg.Polygon(P);P=P if g.exterior.is_ccw else P[::-1];f=(lambda a,b,c:(a,c,b)) if ax==1 else (lambda a,b,c:(a,b,c));V=[];F=[];N=[]
    def add(q,nn):
        q=np.array(q,float);k=len(V);V.extend(q);N.extend([nn]*len(q));c=np.cross(q[1]-q[0],q[2]-q[0])@np.array(nn);F.extend([[k,k+i,k+i+1] if c>0 else [k,k+i+1,k+i] for i in range(1,len(q)-1)])
    for x in so.triangulate(g):
        if g.buffer(1e-6).contains(x.centroid):
            c=list(x.exterior.coords)[:3]
            for hh,q in((h[0],-1),(h[1],1)):add([f(a,b,hh) for a,b in c],f(0,0,q))
    for (a,b),(c,d) in zip(P,P[1:]+P[:1]):
        l=np.hypot(c-a,d-b)
        if l>1e-6:add([f(a,b,h[0]),f(c,d,h[0]),f(c,d,h[1]),f(a,b,h[1])],f((d-b)/l,-(c-a)/l,0))
    V=np.array(V);m.add(mat,V,np.array(F),np.zeros((len(V),2)),N=np.array(N,float))
def rod(m,mat,a,b,r,n=8):T=K.M();K.tube(T,mat,[tuple(a),tuple(b)],r,n);[m.add(mat,P,F,U,N=N) for P,F,U,_,N in T.p[mat]]
def taper(m,mat,a,b,r0,r1,n=12):   # a round bar that grows thinner
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=np.linalg.norm(d);d/=L;x=np.cross(d,(0,0,1.) if abs(d[2])<.9 else (1.,0,0));x/=np.linalg.norm(x);y=np.cross(d,x);t=np.linspace(0,2*np.pi,n+1);c=np.cos(t)[:,None]*x+np.sin(t)[:,None]*y
    P=np.concatenate([a+c*r0,b+c*r1]);k=n+1;F=np.array([q for i in range(n) for q in((i,i+1,k+i+1),(i,k+i+1,k+i))]);v=P[F[0]];f=np.dot(np.cross(v[1]-v[0],v[2]-v[0]),c[0])>0;m.add(mat,P,F if f else F[:,::-1],np.stack([np.r_[t,t]*.2,np.r_[t*0,t*0+L]],1),N=np.concatenate([c,c]))
def tri_(PL,EXT):   # a three-cornered piece of the hull that can be painted
    def tri(a,b,c,out,m):
        a,b,c=(np.array(p,float) for p in(a,b,c));u=b-a;L=np.linalg.norm(u)
        if L<.02 or np.linalg.norm(np.cross(b-a,c-a))<.004:return
        u/=L;n=np.cross(u,c-a);n/=np.linalg.norm(n);n=n if n@np.array(out,float)>0 else -n;v=c-a-((c-a)@u)*u;h=np.linalg.norm(v);v/=h;k=float((c-a)@u);x0=min(0,k)
        PL.append((EXT,m,tuple(a+u*x0),tuple(u),tuple(v),float(max(L,k)-x0),float(h),tuple(n),COL[m-20],[],[(-x0,0.),(L-x0,0.),(k-x0,float(h))]))
    return tri
def gline(B,a,b,y=0.,m='mirror',y0=.05,L0=1.7):   # a guard of clear glass: a steel shoe, panels, a thin polished rail; a, b: (x,z)
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=float(np.hypot(*d))
    if L<.04:return
    ry=-np.arctan2(d[1],d[0]);c=(a+b)/2;n=max(1,round(L/L0));B(L+.02,.05,.035,(c[0],y+.035,c[1]),'steel',ry=ry);B(L+.045,.042,.050,(c[0],y+1.055,c[1]),m,ry=ry)
    for i in range(n):p=a+d*(i+.5)/n;B(L/n-.016,.99-y0,.012,(p[0],y+(1.04+y0)/2,p[1]),'clear',ry=ry)
def pan(glass,t,w,a,b,lo,hi,at,step=1.3,fr='black'):   # a big pane set flush in the dark band, thin bars only
    c=(a+b)/2;W=b-a;bar=t.bar;glass.append((w,a,b,lo,hi,at-(.03 if w>1 else -.03)));n=max(1,round(W/step))
    for q in(a+.012,b-.012):bar(w,q,(lo+hi)/2,at,-.06,.024,hi-lo,.13,fr)
    for q in(lo+.012,hi-.012):bar(w,c,q,at,-.06,W,.024,.13,fr)
    for i in range(1,n):bar(w,a+W*i/n,(lo+hi)/2,at,-.05,.022,hi-lo,.03,fr)
def dband(t,g,EXT,holes,w,p,q,lo,hi,at,e0=0,e1=0,mat='carglass'):   # dark glass that runs round a deck without a break; its ends are cut on a slant
    H=sorted((a-(.06 if d else 0),b+(.06 if d else 0),l,h+(.05 if d else 0)) for d,ww,a,b,l,h,a2 in holes if ww==w and abs(a2-at)<.2 and l<hi and h>lo and a<q and b>p);x=p;bar=t.bar
    for a,b,l,h in H+[(q,q,lo,hi)]:
        if a-x>.02:bar(w,(x+a)/2,(lo+hi)/2,at,.004,a-x,hi-lo,.014,mat)
        if b-a>.02 and l-lo>.01:bar(w,(a+b)/2,(lo+l)/2,at,.004,b-a,l-lo,.014,mat)
        if b-a>.02 and hi-h>.01:bar(w,(a+b)/2,(h+hi)/2,at,.004,b-a,hi-h,.014,mat)
        x=max(x,b)
    if w in(0,2):
        s_=1 if w==2 else -1;z=sorted((at-.003*s_,at+.011*s_))
        if e0:solid(g(EXT,mat),mat,[(p-e0,lo),(p,lo),(p,hi)],z,2)
        if e1:solid(g(EXT,mat),mat,[(q,lo),(q+e1,hi),(q,hi)],z,2)
def gang(B,m,x0,x1,z0,z1,y1,n,trd='alu'):   # a slim stair down to the pier between two sheets of glass
    run=(z1-z0)/n;a=np.arctan2(-y1,z1-z0);l=np.hypot(y1,z1-z0);M=(z0+z1)/2
    for i in range(n):y=y1*(i+1)/n;B(x1-x0,.035,run+.03,((x0+x1)/2,y-.018,z0+run*(i+.5)),trd);B(x1-x0-.1,.008,.012,((x0+x1)/2,y-.040,z0+run*(i+1)),'lampg')
    for x in(x0-.02,x1+.02):
        B(.04,.20,l,(x,y1/2-.11,M),'mirror',rx=a);B(.05,.042,l+.10,(x,y1/2+1.0,M),'mirror',rx=a);V=[(z0,.03),(z1,y1+.03),(z1,y1+.99),(z0,.99)]
        q=np.array([(x+d,y,z) for d in(-.006,.006) for z,y in V]);m.add('clear',q,np.array([[0,1,2],[0,2,3],[4,6,5],[4,7,6]]),np.zeros((8,2)),N=np.array([[-1,0,0]]*4+[[1,0,0]]*4,float))
        for z,y in((z0+.0,.0),(z1,y1)):B(.05,1.04,.03,(x,y+.52,z),'mirror')
def mrail(B,a,b,y=0.,mat='alu',h=1.02):   # a guard of thin steel: posts, a top rail, pickets close together; a, b: (x,z)
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=float(np.hypot(*d))
    if L<.05:return
    ry=-np.arctan2(d[1],d[0]);c=(a+b)/2;n=max(1,round(L/1.5));m=max(1,int(np.ceil(L/.088)))
    B(L+.04,.04,.05,(c[0],y+h,c[1]),mat,ry=ry);B(L,.025,.022,(c[0],y+.09,c[1]),mat,ry=ry)
    for i in range(n+1):p=a+d*i/n;B(.036,h,.036,(p[0],y+h/2,p[1]),mat,ry=ry)
    for i in range(1,m):p=a+d*i/m;B(.016,h-.10,.016,(p[0],y+h/2+.04,p[1]),mat,ry=ry)
def belly(t,B,parts,y,z0,z1,q,ly):   # what a home on wheels carries under its floor, hung in steel straps: (kind, middle, width)...; y: the underside, q: the side it is seen from, ly: the ground
    zc=(z0+z1)/2;d=abs(z1-z0);ze=max(z0,z1) if q>0 else min(z0,z1)
    for k,x,w in parts:
        if k=='gas':   # a propane cylinder lying down, its valve under a small hood
            r=min(.135,d/2-.01);P,F,U=K.lathe([(0,0),(r*.6,.012),(r*.93,.06),(r,.12),(r,w-.12),(r*.93,w-.06),(r*.6,w-.012),(0,w)],20);P=np.array(P);P=np.stack([P[:,1]+x-w/2,-P[:,0]+y-r-.03,P[:,2]+zc],1);t.g(t.r,'white').add('white',P,F,U)
            B(.10,.09,.12,(x+w/2+.05,y-r-.03,zc),'steel');B(.05,.05,.03,(x+w/2+.05,y-r-.03,zc+q*.08),'mred')
            for e in(-.28,.28):B(.035,.02,r*2+.05,(x+e*w,y-2*r-.045,zc),'steel');[B(.035,2*r+.05,.012,(x+e*w,y-r-.02,zc+s_*(r+.018)),'steel') for s_ in(-1,1)]
        elif k=='pipe':   # the waste outlet with its cap and two pull handles
            P,F,U=K.lathe([(0,0),(.05,0),(.05,w),(0,w)],16);P=np.array(P);P=np.stack([P[:,0]+x,P[:,2]+y-.17,-q*P[:,1]+ze+q*.05],1);t.g(t.r,'black').add('black',P,F if q<0 else np.asarray(F)[:,::-1],U)
            B(.13,.13,.03,(x,y-.17,ze+q*.06),'mred');[B(.02,.02,.16,(x+e,y-.06,ze-q*.02),'steel') for e in(-.10,.10)]
        else:
            m,h={'water':('cream',.24),'waste':('black',.27)}[k];B(w,h,d-.02,(x,y-h/2,zc),m)
            for e in(-.32,.32):B(.045,h+.02,d+.004,(x+e*w,y-h/2-.004,zc),'steel')
            B(.09,.09,.02,(x+w*.40,y-h*.45,ze+q*.004),'white' if k=='waste' else 'black')
