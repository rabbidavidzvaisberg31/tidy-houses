"""A farmhouse of timber and turf as built in Iceland into the early 1900s: five wooden gables side by side, walls of cut turf a meter thick between them, a long house across the back with sleeping rooms under its roof, and grass over it all. Our own design."""
import numpy as np,make as K,vic
from math import pi,sin,cos,hypot,sqrt
from ext import *
from earth import ribbon
OAK=(.58,.45,.30);PIN=(.68,.54,.36);TIL=(.60,.60,.57);STO=(.42,.41,.38);EAR=(.40,.33,.25);G=0;H=2.3;U=2.50;GY=-.17;EXT=24;W_=.14
ST=[(-10.3,-7.0,2.0),(-6.0,-2.6,2.0),(-1.6,.8,2.35),(1.8,5.2,2.0),(6.2,9.5,2.0)]   # the five gabled houses: from, to, height of the side walls
SL=1.25;RT=.46;ZF=3.0;ZT=ZF+W_;OV=.28;VY=2.38   # slope, thickness of the turf roof, the wooden front, how far the roof stands out, height of the turf walls
XA,XB=-10.3,9.5;ZB0,ZB1=-10.2,-5.6;ZC=-7.9;KN=.90;SB=1.20;R2=.48;YB=U+KN+R2   # the long house at the back
DX,DH,DK=-1.5,1.1,2.05;DR=.42;DS=1.2   # the gable that looks out at the back
NX0,NX1=-3.9,1.5   # the wooden part of the back wall, a niche in the turf
OL,OR,OB=1.05,1.05,1.20   # thickness of the outer walls at the top: left, right, back
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
def gz(a,b,k,cap=.3):h=(b-a)/2;c=(a+b)/2;t=k+SL*h;return [(-SL,0.,t+SL*c),(SL,0.,t-SL*c),(0.,0.,t-cap)]
hz=lambda i:ST[i][2]+SL*(ST[i][1]-ST[i][0])/2-.3
LOFT=[(0.,-SB,U+KN+SB*(2.3+ZC)),(0.,SB,U+KN+SB*(2.3-ZC)),(0.,0.,U+2.75)]
PLAN=dict(H=H,tx=.085,u0=.73,hdri='je_gray_park',style='torf',midrail=False,rail='white',ground=1,gy=GY,lot=[-.4,-4,34,28],path=[-.4,0,8],foot=[-.4,-4.1,11.3,7.5],clip=99.,cliptop=.02,rooms=[
 R('hall','Entrance hall',-1.6,.8,-.4,ZF,OAK,.05,G,hz(2)),R('parl','Front parlor',-6.0,-2.6,-2.38,ZF,OAK,.3,G,hz(1)),R('guest','Guest bedroom',-10.3,-7.0,-1.4,ZF,OAK,.3,G,hz(0)),R('gbath','Guest bathroom',-10.3,-7.0,-3.6,-1.52,TIL,.3,G,2.25),
 R('dining','Dining room',1.8,5.2,-1.6,ZF,OAK,-.3,G,hz(3)),R('larder','Larder',1.8,5.2,-5.48,-1.72,STO,pi,G,2.25),R('corr','Long passage',-1.15,.35,-5.48,-.52,STO,.05,G,2.15),R('wc','Small bathroom',.47,1.68,-3.5,-1.6,TIL,-pi/2,G,2.15),
 R('living','Living hall',-4.38,2.68,ZB0,ZB1,OAK,.6),R('kitchen','Kitchen',2.8,XB,ZB0,ZB1,OAK,-.6),R('main','Main bedroom',XA,-4.5,ZB0,ZB1,OAK,.6),R('dress','Dressing room',-10.3,-7.0,-5.48,-3.72,OAK,pi/2,G,2.25),R('mbath','Main bathroom',-6.0,-2.6,-5.48,-2.5,TIL,.4,G,2.25),
 R('craft','Forge and craft room',6.2,9.5,-1.2,ZF,STO,-.3,G,hz(4)),R('mech','Mechanical room',6.2,9.5,-3.48,-1.32,STO,.4,G,2.25),R('laun','Laundry',6.2,9.5,-5.48,-3.6,STO,pi/2,G,2.25),
 R('land','Loft hall',-.28,3.78,ZB0,ZB1,PIN,.6,U,2.75),R('read','Reading corner',DX-DH,DX+DH,ZB0,-7.32,PIN,0,U,2.70),R('two','Long sleeping loft',XA,-2.72,ZB0,ZB1,PIN,pi/2,U,2.75),R('three','East bedroom',3.9,XB,ZB0,ZB1,PIN,-pi/2,U,2.75),R('ubath','Loft bathroom',DX-DH,DX+DH,-7.2,ZB1,TIL,pi,U,2.40),
 R('pa','Turf wall passage, hall to parlor',-2.5,-1.7,.95,2.05,STO,pi/2,G,2.05),R('pb','Turf wall passage, parlor to guest room',-6.9,-6.1,.95,2.05,STO,pi/2,G,2.05),R('pc','Turf wall passage, hall to dining room',.9,1.7,.95,2.05,STO,-pi/2,G,2.05),
 R('porch','Stone pavement',XA,XB,3.16,5.1,STO,.05,G,2.4),R('terr','Sheltered back step',NX0+.02,NX1-.02,-12.5,ZB0-W_-.02,STO,pi,G,2.4)],
 win=[(2,2,-9.40,-7.90,.82,1.97,3),(2,2,-8.95,-8.35,2.50,3.12,1),(1,2,-5.05,-3.55,.82,1.97,3),(1,2,-4.60,-4.00,2.55,3.17,1),(4,2,2.75,4.25,.82,1.97,3),(4,2,3.20,3.80,2.55,3.17,1),(0,2,-.70,-.10,2.52,3.08,1),(13,2,7.95,9.05,.90,1.97,2),(13,2,7.55,8.15,2.50,3.12,1),
  (10,1,-8.95,-6.85,.80,2.0,4),(18,1,-8.55,-7.25,.70,1.95,2),(9,3,-8.95,-6.85,1.02,2.02,4),(19,3,-8.55,-7.25,.70,1.95,2),
  (8,0,-3.65,-1.25,.62,2.05,4),(8,0,.72,1.30,.62,2.05,1),(17,0,-2.10,-.90,.72,2.02,2)],
 doors=[(0,6,-.90,.10,2.05),(6,8,-.90,.10,2.05),(6,7,-2.95,-2.15,2.0),(4,5,3.05,3.95,2.05),(5,9,3.55,4.45,2.05),(2,3,-9.25,-8.40,2.05),(11,10,-8.95,-8.05,2.05),(12,10,-5.75,-4.90,2.05),(13,14,8.15,9.05,2.05),(14,15,8.15,9.05,2.05),(15,9,7.75,8.65,2.05),
  (8,10,-9.70,-8.80,2.05),(2,22,1.05,1.95,2.0),(17,18,-9.10,-8.25,2.0),(17,20,-1.95,-1.15,2.0),(16,19,-9.12,-8.26,1.95),
  (0,24,-.95,.15,2.10),(13,24,6.55,7.45,2.05),(8,25,-.60,.40,2.10)],
 way=[(0,21,1.0,2.0,2.0),(21,1,1.0,2.0,2.0),(1,22,1.0,2.0,2.0),(0,23,1.0,2.0,2.0),(23,4,1.0,2.0,2.0),(8,9,-10.05,-9.10,2.05),(16,17,-9.10,-8.05,2.0)],
 out={24:(5,),25:(5,)},bare=[],sky=[],stairs=[dict(a=8,b=16,x0=1.80,x1=2.68,z0=-8.985,z1=-6.40,ax=1,s=-1,n=12,well=[1.80,2.68,-8.985,-6.60],main=1,flip=1)],
 vault={0:dict(p=gz(*ST[2]),open=[]),1:dict(p=gz(*ST[1]),open=[]),2:dict(p=gz(*ST[0]),open=[]),4:dict(p=gz(*ST[3]),open=[]),13:dict(p=gz(*ST[4]),open=[]),16:dict(p=LOFT,open=[]),18:dict(p=LOFT,open=[]),19:dict(p=LOFT,open=[]),
  17:dict(p=[(DS,0.,U+DK+DS*(DH-DX)),(-DS,0.,U+DK+DS*(DH+DX)),(0.,0.,U+2.70)],open=[]),20:dict(p=[(0.,-SB,U+KN+SB*(2.3+ZC)),(0.,0.,U+2.40)],open=[])},
 thin={(0,2),(1,2),(2,2),(4,2),(13,2),(10,1),(18,1),(9,3),(19,3),(8,0),(17,0),(17,1),(17,3)})
# ---------- the grass: how high it lies (y) over each part
sab=lambda t,r=.16:np.sqrt(np.asarray(t,float)**2+r*r)-r*.35
def strip(i,x):a,b,k=ST[i];h=(b-a)/2;return k+RT+SL*(h-sab(x-(a+b)/2))
SE=[(k+RT-VY+.11)/SL for _,_,k in ST]   # how far each roof runs on over the walls beside it, until it dips into their tops
def back(z):return YB+SB*(2.3-sab(np.asarray(z,float)-ZC,.22))
def dorm(x):return U+DK+DR+DS*(DH-sab(np.asarray(x,float)-DX,.14))
def rnd(d,r):d=np.clip(1-np.asarray(d,float)/r,0,1);return r*(1-np.sqrt(np.maximum(1-d*d,0)))   # how far a rounded edge has dropped, d inside the edge
bump=lambda x,z:.022*np.sin(x*2.3+1.1*np.sin(z*1.7))+.016*np.sin(z*3.1+x*.9)
MEET=lambda y,lo:np.clip(2.3-(np.asarray(y,float)-YB)/SB,0,lo)   # how far from the ridge of the long roof a surface at height y runs into it
def patch(f,xs,zs,skip=None,end=None):   # a mesh over a grid; end(X): where each row of it really ends, so that nothing stands into the loft
    X,Z=np.meshgrid(np.asarray(xs,float),np.asarray(zs,float))
    if end:E_,z0,z1=end(X),zs[0],zs[-1];Z=(z1-(z1-Z)*(z1-E_)/(z1-z0)) if end.__name__=='back_' else (z0+(Z-z0)*(E_-z0)/(z1-z0))
    Y=f(X,Z);n=len(xs);e=.012;P=np.stack([X,Y,Z],-1).reshape(-1,3);N=np.stack([-(f(X+e,Z)-f(X-e,Z))/(2*e),np.ones_like(X),-(f(X,Z+e)-f(X,Z-e))/(2*e)],-1).reshape(-1,3);N=np.nan_to_num(N,nan=0.);N/=np.linalg.norm(N,axis=1,keepdims=True);F=[]
    for j in range(len(zs)-1):
        for i in range(n-1):
            if skip and skip(xs[i],xs[i+1],zs[j],zs[j+1]):continue
            a=j*n+i;F+=[[a,a+n,a+1],[a+1,a+n,a+n+1]]
    F=np.array(F);u,F=np.unique(F,return_inverse=True);return P[u],N[u],F.reshape(-1,3)
def grid(*v,st=.42):   # from corner to corner in even steps
    o=[v[0]]
    for a,b in zip(v,v[1:]):o+=list(np.linspace(a,b,max(1,int(np.ceil((b-a)/st-1e-6)))+1)[1:])
    return np.array(o)
edge=lambda a,b,r,lo=1,hi=1:sorted({*(a+r*np.array([0,.02,.09,.22,.45,.75,1.]) if lo else [a]),*(b-r*np.array([0,.02,.09,.22,.45,.75,1.]) if hi else [b])})
ER=.36
WALLS=[(XA-OL,XA+.06,1,0)]+[(ST[i][1]-.06,ST[i+1][0]+.06,0,0) for i in range(4)]+[(XB-.06,XB+OR,0,1)]   # tops of the turf walls: from, to, a rounded edge on the left, on the right
ZW=ZT+.17   # their front ends
def back_(g):
    def back_(X):return g(X)
    return back_
def turfs():
    L=[]
    for i,(a,b,k) in enumerate(ST):   # the five roofs
        c=(a+b)/2;q=SE[i];x=np.unique(np.r_[np.linspace(a-q,c-.30,5),np.linspace(c-.30,c+.30,7),np.linspace(c+.30,b+q,5)]);L.append(patch(lambda X,Z,i=i:strip(i,X)+bump(X,Z)*np.clip((3.1-Z)/.6,0,1),x,grid(-6.3,ZT+OV),end=back_(lambda X,i=i:ZC+np.where(strip(i,X)<3.62,2.335,MEET(strip(i,X),2.36)-.14))))
    for a,b,l,r in WALLS:   # the tops of the walls between and beside them
        z0=-5.0 if not(l or r) else -5.52;f=lambda X,Z,a=a,b=b,l=l,r=r,z0=z0:VY-.05*np.sin(np.clip((X-a)/(b-a),0,1)*pi)-rnd(ZW-Z,ER)-(rnd(X-a,ER) if l else 0)-(rnd(b-X,ER) if r else 0)-(rnd(Z-z0,ER) if l or r else 0)
        x=np.unique(np.r_[edge(a,b,ER,l,r),np.linspace(a,b,5)]);z=np.unique(np.r_[edge(z0,ZW,ER,1 if l or r else 0,1),grid(z0+ER,ZW-ER)]);L.append(patch(f,x,z))
    zb=ZB0-OB;zs_=[zb+ER*t for t in(0,.02,.09,.22,.45,.75,1.)]
    fb=lambda X,Z:back(np.maximum(Z,zb+.0))-rnd(Z-zb,ER)*1.4+bump(X,Z)*np.clip((Z-zb-.4)/.6,0,1)
    x0,x1=XA-W_-OV,XB+W_+OV;ridge=np.linspace(ZC-.36,ZC+.36,7);zf=-4.30
    for a,b in((x0,NX0+.05),(NX1-.05,x1)):L.append(patch(fb,grid(a,b),np.unique(np.r_[zs_,grid(zb+ER,ZC-.36),ridge,grid(ZC+.36,zf)])))
    d0,d1=DX-DH-.12,DX+DH+.12;e0,e1=DX-DH-.025,DX+DH+.025;hide=lambda a,b,c,d:d<-8.05 and a>e0-.01 and b<e1+.01 and float(back(d))<float(min(dorm(a),dorm(b)))-.02
    L.append(patch(fb,np.unique(np.r_[grid(NX0,d0),d0,np.linspace(e0,e1,11),d1,grid(d1,NX1)]),np.unique(np.r_[grid(ZB0-.45,ZC-.36,st=.16),ridge,grid(ZC+.36,zf)]),lambda a,b,c,d:hide(a,b,c,d) or (a>d0-.01 and b<d1+.01 and d<ZB0-.10)))
    g=DH+W_+.27;L.append(patch(lambda X,Z:dorm(X)+bump(X,Z)*np.clip((Z+10.3)/.6,0,1),np.unique(np.r_[np.linspace(DX-g,DX-.3,6),np.linspace(DX-.3,DX+.3,7),np.linspace(DX+.3,DX+g,6)]),grid(ZB0-W_-OV,ZC+.1),end=lambda X:ZC-MEET(dorm(X),2.40)+.14))
    for a,b,l in((XA-OL+.25,XA-.30,1),(XB+.30,XB+OR-.25,0)):   # the ends of the back wall stand out past the wooden gables
        f=lambda X,Z,a=a,b=b,l=l:fb(X,Z)-.05-(rnd(X-a,ER) if l else rnd(b-X,ER));L.append(patch(f,np.unique(np.r_[edge(a,b,ER,l,1-l)]),np.unique(np.r_[zs_,grid(zb+ER,ZB0+.12)])))
    return L
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;B0=GY-.12
    def sod(P,n):   # a flat face of turf wall, any convex outline
        P=[np.array(p,float) for p in P];n=np.array(n,float);n/=np.linalg.norm(n);u=np.array([1.,0,0]) if abs(n[0])<.7 else np.array([0,0,1.]);u-=n*(u@n);u/=np.linalg.norm(u);d=np.cross(u,n);d=d if d[1]<0 else -d
        if np.dot(np.cross(u,d),n)>0:u=-u
        c=np.array([[p@u,p@d] for p in P]);o0,o1=c.min(0);w,h=np.ptp(c,axis=0);o=u*o0+d*o1+n*(P[0]@n);s.PL.append((EXT,23,tuple(o),tuple(u),tuple(d),w,h,tuple(n),FND,[],[(a-o0,b-o1) for a,b in c]))
    def gab(w,mat,at,a,b,c,r,f,E,m):   # a wall under a gable: a square piece with the windows in the middle, a slanting one either side, the point on top
        T=f(c-r);W(w,mat,c-r,c+r,E,m,at);W(w,mat,a,c-r+.004,E,T,at,[(0,T-E),(0,T-f(a)),(c-r+.004-a,0),(c-r+.004-a,T-E)]);W(w,mat,c+r-.004,b,E,T,at,[(0,T-E),(0,0),(b-c-r+.004,T-f(b)),(b-c-r+.004,T-E)])
        T=f(c);W(w,mat,c-r,c+r,m-.004,T,at,[(0,T-m+.004),(0,T-f(c-r)),(r,0),(2*r,T-f(c+r)),(2*r,T-m+.004)])
    for i,(a,b,k) in enumerate(ST):   # the wooden fronts
        c=(a+b)/2;a-=max(SE[i]-.18,0);b+=max(SE[i]-.18,0);f=lambda x,i=i:float(strip(i,x))-.20;m=3.30;r=.86 if i!=2 else .56;W(2,3,a-.10,b+.10,B0,-.02,ZT);W(2,1 if i in(0,4) else 0,a-.10,b+.10,-.02,2.2,ZT);gab(2,1 if i in(0,4) else 0,ZT,a-.10,b+.10,c,r,f,2.2,m if i!=2 else 3.28)
    for w,x in((1,XA-W_),(3,XB+W_)):
        z0,z1=ZB0-W_,ZB1+W_;W(w,3,z0,z1,B0,-.02,x);W(w,0,z0,z1,-.02,2.70,x);gab(w,0,x,z0,z1,ZC,1.30,lambda z:float(back(z))-.20,2.70,4.62)
    W(0,3,NX0-.05,NX1+.05,B0,-.02,ZB0-W_);W(0,0,NX0-.05,NX1+.05,-.02,3.42,ZB0-W_);e=DH+W_;gab(0,0,ZB0-W_,DX-e,DX+e,DX,.80,lambda x:float(dorm(x))-.18,3.42,4.70)
    for w,x in((1,DX-e),(3,DX+e)):z=lambda y:(y-YB)/SB+ZB0;t=float(dorm(x))-.16;W(w,0,ZB0-W_,z(t),3.3,t,x,[(0,t-3.42),(0,0),(z(t)-ZB0+W_,0),(z(t)-ZB0+W_-.05,.05)])
    # the turf walls: every face leans in a little toward the top
    top=VY-ER+.01;q=.24;zt,zb=ZW,ZW+.13
    for a,b,l,r in WALLS:
        a0,b0=(a,b) if not(l or r) else (a,b);la,rb=(q if l else 0),(q if r else 0);sod([(a0-la,B0,zb),(b0+rb,B0,zb),(b0,top,zt),(a0,top,zt)],(0,.13/(top-B0),1))
        for x,n in(((a0,-1),) if not l else ())+(((b0,1),) if not r else ()):sod([(x,B0,ZT-.03),(x,B0,zb),(x,top,zt),(x,top,ZT-.03)],(n,0,0))
        for x,n in(((a,-1),) if l else ())+(((b,1),) if r else ()):sod([(x+n*q,B0,-5.52-.10),(x+n*q,B0,zb),(x,top,zt),(x,top,-5.52)],(n,q/(top-B0),0));xi=XA-.10 if l else XB+.10;sod([(x+n*q,B0,-5.62),(xi,B0,-5.62),(xi,top,-5.52),(x,top,-5.52)],(0,.10/(top-B0),-1))
    zb_=ZB0-OB;yt=float(back(zb_))-ER*1.4+.01;q2=.24;prof=lambda z:float(back(z)-rnd(z-zb_,ER)*1.4)-.03
    for a,b,l,r in((XA-OL+.25,NX0,1,0),(NX1,XB+OR-.25,0,1)):
        sod([(a-(q if l else 0),B0,zb_-q2),(b+(q if r else 0),B0,zb_-q2),(b,yt,zb_),(a,yt,zb_)],(0,q2/(yt-B0),-1))
        for x,n,ou in((a,-1,l),(b,1,r)):
            k=q if ou else 0;z1=ZB0+.12 if ou else ZB0-W_+.03;y1=prof(z1)-(ER*.98+.05 if ou else 0);zz=[zb_+.10,zb_+.30,zb_+.6] if not ou else [zb_+.30]
            if ou:yy=yt-ER*.6;y2=prof(z1)-ER-.04;sod([(x+n*k,B0,zb_-q2),(x+n*k,B0,z1),(x+n*k*(1-(y2-B0)/(yt-B0)),y2,z1),(x,yt-.02,zb_+.02)],(n,k/(yt-B0),0))
            else:sod([(x,B0,zb_-q2),(x,B0,z1),(x,prof(z1),z1)]+[(x,prof(z),z) for z in zz[::-1]]+[(x,yt,zb_)],(n,0,0))
        x,n=(a,-1) if l else (b,1);xi=XA-.12 if l else XB+.12;z1=ZB0+.12;y2=prof(z1)-ER-.04;sod([(x+n*q,B0,z1),(xi,B0,z1),(xi,prof(z1)-.06,z1),(x+n*(-.12),prof(z1)-.12,z1),(x+n*q*(1-(y2-B0)/(yt-B0)),y2,z1)],(0,0,1))
def rockm(m,c,r,seed,mat='stonec',sq=.72):   # a field stone
    g=np.random.RandomState(seed);P=[];n1,n2=8,5
    for j in range(n2+1):
        t=pi*j/n2
        for i in range(n1):a=2*pi*i/n1;P.append((sin(t)*cos(a),cos(t),sin(t)*sin(a)))
    P=np.array(P);k=g.randn(3,3)*1.3;ph=g.rand(3)*6;d=1+.13*np.sin(P@k[0]*2+ph[0])+.10*np.sin(P@k[1]*3+ph[1]);d[:n1]=d[:n1].mean();d[-n1:]=d[-n1:].mean();e=(1.+.35*g.rand(),sq*(.85+.3*g.rand()),.85+.25*g.rand());P=np.sign(P)*np.abs(P)**.72*d[:,None]*np.array(e)*r;a=g.rand()*pi*.4-.6*0;c_,s_=cos(a),sin(a);P=np.c_[P[:,0]*c_-P[:,2]*s_,P[:,1],P[:,0]*s_+P[:,2]*c_];F=[]
    for j in range(n2):
        for i in range(n1):
            u,v=j*n1+i,j*n1+(i+1)%n1;w,x=u+n1,v+n1
            if j:F.append([u,v,w])
            if j<n2-1:F.append([v,x,w])
    F=np.array(F);A,B,C=P[F[:,0]],P[F[:,1]],P[F[:,2]];q=np.cross(B-A,C-A);F=F if (q*(A+B+C)).sum()>0 else F[:,::-1];l=.80+.35*g.rand();m.add(mat,P+np.array(c,float),F,P[:,:2],(l,l,l*.98))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;TU=g(EXT,'turf');PN='pine';BK='black';ri=lambda w:0 if w in(0,2) else pi/2
    for P,N,F in turfs():TU.add('turf',P,F,P[:,[0,2]],(1,1,1),N)
    # edges of the roofs: turf hanging over, a white board under it, boards on the underside
    def verge(Q,out,o0=0.,ov=OV,bw=.24,s0=-.03):
        Q=np.array(Q,float);ribbon(TU,'turf',Q,out,o0,ov,.24,(.92,.92,.92));q=Q-np.array([0,.20,0]);ribbon(t.m,'ext',q,out,ov-.075,ov-.030,bw);ribbon(g(EXT,PN),PN,q-np.array([0,.15,0]),out,s0,ov-.07,.025)
    for i,(a,b,k) in enumerate(ST):
        c=(a+b)/2;q=SE[i]-.05;x=np.r_[np.linspace(a-q,c-.26,4),np.linspace(c-.26,c+.26,9)[1:-1],np.linspace(c+.26,b+q,4)];verge([(u,float(strip(i,u)),ZT) for u in x],(0,0,1))
    z=np.r_[np.linspace(ZB0-.22,ZC-.34,8),np.linspace(ZC-.34,ZC+.34,9)[1:-1],np.linspace(ZC+.34,-4.42,9)]
    verge([(XA-W_,float(back(v)),v) for v in z],(-1,0,0));verge([(XB+W_,float(back(v)),v) for v in z],(1,0,0))
    e=DH+W_+.27;x=np.r_[np.linspace(DX-e,DX-.26,4),np.linspace(DX-.26,DX+.26,9)[1:-1],np.linspace(DX+.26,DX+e,4)];verge([(u,float(dorm(u)),ZB0-W_) for u in x],(0,0,-1))
    ze=ZB0-.45
    for a,b in((NX0,DX-DH-.12),(DX+DH+.12,NX1)):   # the eaves over the niche
        y=float(back(ze));xs=np.linspace(a,b,5);Q=[(u,y+.004,ZB0-W_-.002) for u in xs];ribbon(TU,'turf',Q,(0,0,-1),.0,.31,.26,(.92,.92,.92));B(b-a,.16,.04,((a+b)/2,y-.30,ze+.05));B(b-a,.025,.30,((a+b)/2,y-.37,ze+.19),PN)
        n=max(2,round((b-a)/.75));[B(.09,.09,.27,(a+(b-a)*(j+.5)/n,y-.42,ze+.20),PN) for j in range(n)]
    for x,q in((DX-DH-.12,1),(DX+DH+.12,-1)):   # the open ends of those eaves beside the small gable
        zz=np.linspace(ze,ZB0-W_+.01,5);y0=float(back(ze))-.02;P=np.array([(x,y0,v) for v in zz]+[(x,float(back(v)+bump(x,v)*np.clip((v-ZB0+OB-.4)/.6,0,1))+.004,v) for v in zz]);F=[]
        for i in range(4):F+=[(i,i+1,i+6),(i,i+6,i+5)] if q<0 else [(i,i+6,i+1),(i,i+5,i+6)]
        TU.add('turf',P,np.array(F),P[:,[2,1]],(.92,.92,.92),np.tile((float(q),0.,0.),(10,1)))
    for q in(-1,1):   # and those of the small gable
        x=DX+q*(DH+W_+.27);y=float(dorm(x));Q=[(x-q*.0,y,v) for v in np.linspace(ZB0-W_-OV,-9.55,4)];ribbon(TU,'turf',Q,(q,0,0),-.10,.0,.22,(.92,.92,.92));B(.04,.13,.86,(x-q*.05,y-.26,-10.10))
    # windows: white frames with small panes, a board over them that throws off the rain
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;m=(lo+hi)/2;h=hi-lo;W=b-a;t.sash(glass,w,a,b,lo,hi,at);sm=W<.7;wd=.075 if sm else .10
        for q in(a-wd/2,b+wd/2):bar(w,q,m,at,.016,wd,h+.02,.036)
        bar(w,c,lo-.035,at,.040,W+2*wd+.06,.055,.10);bar(w,c,hi+wd/2+.005,at,.018,W+2*wd+.02,wd,.042);bar(w,c,hi+wd+.018,at,.045,W+2*wd+.12,.03,.11)
        n=next((v[6] for v in PLAN['win'] if v[1]==w and abs(v[2]-a)<.02 and abs(v[4]+(U if v[0] in(16,17,18,19,20) else 0)-lo)<.05),1);l=W/n;k=2 if not sm else 1
        for i in range(n):
            x0=a+l*i;x1=x0+l;[bar(w,q,m,at,-.058,.045,h-.03,.04) for q in(x0+.028,x1-.028)];[bar(w,(x0+x1)/2,q,at,-.058,l-.05,.05,.04) for q in(lo+.045,hi-.04)]
            for j in range(1,k+1):bar(w,(x0+x1)/2,lo+h*j/(k+1),at,-.062,l-.07,.024,.028)
            if sm:bar(w,(x0+x1)/2,m,at,-.062,.022,h-.08,.028);bar(w,(x0+x1)/2,m,at,-.0621,l-.07,.022,.027)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a
        for q in(a-.06,b+.06):bar(w,q,(lo+hi)/2,at,.020,.12,hi-lo,.046)
        bar(w,c,hi+.065,at,.022,W+.28,.13,.05);bar(w,c,hi+.145,at,.055,W+.38,.032,.14);bar(w,c,lo-.022,at,-.05,W+.02,.05,.20,'sgra')
        if w==2 and W>1:   # a low point of boards over the front door
            for q in(-1,1):B(.72,.035,.15,(c+q*.33,hi+.27,at+.06),rz=-q*.36)
    # boards at the corners of the wooden walls and along their feet
    for i,(a,b,k) in enumerate(ST):B(b-a+.02,.10,.035,((a+b)/2,.04,ZT+.012))
    for x,s in((XA-W_,-1),(XB+W_,1)):
        B(.035,.10,ZB1-ZB0+2*W_,(x+s*.012,.04,ZC));B(.04,.12,ZB1-ZB0+2*W_,(x+s*.016,2.62,ZC))
        for z in(ZB0-W_+.07,ZB1+W_-.07):B(.035,float(back(ZB0-W_+.07))-.30,.14,(x+s*.012,(float(back(ZB0-W_+.07))-.30)/2,z))
    B(NX1-NX0,.10,.035,((NX0+NX1)/2,.04,ZB0-W_-.012));[B(.12,3.2,.035,(x,1.6,ZB0-W_-.012)) for x in(NX0+.05,NX1-.05)]
    # field stones under the turf walls, large ones at the corners, and flat ones beside the pavement
    S=g(EXT,'stonec');S2=g(EXT,'sgra');sd=[0]
    def row(p,q,r=.17,y=GY+.06,big=1.28,two=0):
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);n=max(1,round(L/(r*1.86)));rs=np.random.RandomState(int(abs(p[0]*31+p[1]*17+q[0]*7))+5)
        for i in range(n+1):
            c=p+(q-p)*i/n;sd[0]+=1;k=big if i in(0,n) else .84+.3*rs.rand();rockm(S if sd[0]%3 else S2,(c[0],y+r*k*.30,c[1]),r*k,sd[0],'stonec' if sd[0]%3 else 'sgra')
            if two and i<n:c=p+(q-p)*(i+.5)/n;sd[0]+=1;rockm(S if sd[0]%4 else S2,(c[0],y+r*1.32,c[1]),r*(.70+.2*rs.rand()),sd[0],'stonec' if sd[0]%4 else 'sgra')
    zf=ZW+.10
    for a,b,l,r in WALLS:row((a+.13-(.24 if l else 0),zf),(b-.13+(.24 if r else 0),zf),two=1)
    for x,s in((XA-OL-.20,-1),(XB+OR+.20,1)):row((x,zf-.40),(x,-5.45),.19)
    for a,b in((XA-OL+.10,NX0-.14),(NX1+.14,XB+OR-.10)):row((a,ZB0-OB-.20),(b,ZB0-OB-.20),.19)
    for x,s in((NX0,-1),(NX1,1)):row((x+s*.02,ZB0-OB+.18),(x+s*.02,ZB0-W_-.14),.15)
    # smoke and steam: two small wooden stacks, an iron pipe over the forge, vents
    def stack(x,z,y,h=.85,w=.36):
        B(w,h+.6,w,(x,y+h/2-.3,z),'brickt');B(w+.10,.06,w+.10,(x,y+h+.03,z),'sgra');K_=g(EXT,BK);t.lathe([(0,0),(.085,0),(.085,.24),(.065,.24),(.065,.02),(0,.02)],(x,y+h+.06,z),12,BK)
    stack(-4.75,ZC,float(back(ZC)));stack(3.34,ZC,float(back(ZC)))
    x,z=6.83,-.94;y=float(strip(4,x));t.lathe([(0,-.5),(.075,-.5),(.075,1.35),(0,1.35)],(x,y,z),12,BK);t.lathe([(0,1.42),(.17,1.42),(.02,1.55),(0,1.55)],(x,y,z),12,BK);[B(.012,.10,.012,(x+dx,y+1.38,z+dz),BK) for dx,dz in((.06,0),(-.06,0),(0,.06),(0,-.06))]
    # the pavement's edge and the back step
    B(XB-XA+.10,-GY-.02,.06,((XA+XB)/2,GY/2-.01,5.12),'sgra');[B(.06,-GY-.02,1.6,(x,GY/2-.01,4.32),'sgra') for x in(XA-.02,XB+.02)]
    a,b=NX0+.02,NX1-.02;B(b-a+.10,-GY-.02,.06,((a+b)/2,GY/2-.01,-12.52),'sgra');[B(.06,-GY-.02,.9,(x,GY/2-.01,-12.05),'sgra') for x in(a-.02,b+.02)]
    t.steps(-1.5,.7,5.12,1,1,'sgra');t.steps(6.2,7.8,5.12,1,1,'sgra');t.steps(-1.3,1.1,-12.52,-1,1,'sgra')
def inside(put,g,RMS,OUT,Y0,HH,cuts):   # rafters under the roofs, posts and beams in the passage and the living hall
    OC='oak#8a6a48';PC='oak#c9a878'
    for i,ri in((0,2),(1,1),(2,0),(3,4),(4,13)):
        a,b,k=ST[i];r=PLAN['rooms'][ri];m=g((ri,4),PC);n=max(2,round((r[5]-r[4])/.95));c=(a+b)/2;ty=r[9];L=(ty-k)/SL
        for j in range(n):
            z=r[4]+(r[5]-r[4])*(j+.5)/n;an=np.arctan(SL);l=hypot(L,ty-k)
            for q in(-1,1):vic.bx(m,PC,l,.10,.09,((a+L/2 if q<0 else b-L/2)+q*.0+(-q)*.035*sin(an),(k+ty)/2-.035*cos(an)-.012,z),rz=-q*an)
            vic.bx(m,PC,b-a-2*L+.10,.10,.09,(c,ty-.055,z))
        for x in(a+.045,b-.045):vic.bx(m,PC,.09,.09,r[5]-r[4]-.01,(x,k-.045,(r[4]+r[5])/2))
    for ri in(16,18,19):
        r=PLAN['rooms'][ri];m=g((ri,4),PC);n=max(2,round((r[3]-r[2])/1.15));ty=U+2.75;L=(2.75-KN)/SB;an=np.arctan(SB);l=hypot(L,2.75-KN)
        for j in range(n):
            x=r[2]+(r[3]-r[2])*(j+.5)/n
            for q,z in((-1,ZB0+L/2),(1,ZB1-L/2)):vic.bx(m,PC,.09,.10,l,(x,U+(KN+2.75)/2-.035*cos(an)-.012,z-q*.035*sin(an)),rx=q*an)
            vic.bx(m,PC,.09,.10,4.6-2*L+.10,(x,ty-.055,ZC))
    for ri in(8,9,10):   # the beams that carry the loft
        r=PLAN['rooms'][ri];m=g((ri,4),OC);n=max(2,round((r[3]-r[2])/1.25));[vic.bx(m,OC,.13,.12,4.59 if not(ri==8 and x>1.7) else .9,(x,H-.055,ZC if not(ri==8 and x>1.7) else -9.65)) for x in(r[2]+(r[3]-r[2])*(j+.5)/n for j in range(n))]
    r=PLAN['rooms'][6];m=g((6,4),OC)
    for z in np.linspace(-5.0,-1.0,5):
        vic.bx(m,OC,1.49,.12,.13,(-.4,2.09,z))
        if not -3.05<z<-2.05:vic.bx(m,OC,.09,2.04,.11,(.35-.05,1.02,z))
        vic.bx(m,OC,.09,2.04,.11,(-1.15+.05,1.02,z))
REG=dict(n='Turf farmhouse',model='Icelandic turf farmhouse',style='Turf farm',look=0,after='lhouse',heat='rad()',tp="[('bt_wood','#c9a878')]",ent=['porch',-.4,4.8,0],
 note='Under the grass stands a house of timber: the walls of cut turf, a meter thick, only keep the wind and the cold out. Look at how the blocks lie, slanting one way and then the other, with a flat strip between the rows.',
 hs=dict(sky='sky2',yr=1890,sz='Large',r0=8,d='Five wooden gables side by side under one roof of grass, with walls of turf a meter thick between them. Low passages lead through the turf to a parlor, a dining room, a forge and a wide living hall at the back, with sleeping lofts under the rafters and a hot pool behind the house.',f='L'),
 lot="""n='Turf farmhouse',D=17.6,gy=.17,dx=9.87,px=-.4,front=(-.4,5.6),drive=(6.4,1.5),ground='meadow',yard='torf',edger=0,lab=7.2,letter='mblack',
  body=[(-11.55,-10.3,-5.6,3.4),(9.5,10.75,-5.6,3.4),(-11.2,-3.9,-11.6,-10.2),(1.5,10.4,-11.6,-10.2),(-10.5,9.7,-10.34,3.14)],flat=[(-10.3,9.5,3.14,5.15),(-3.9,1.5,-12.55,-10.34)],
  step=[(-1.5,.7,5.12,5.42,-.02,-.17),(6.2,7.8,5.12,5.42,-.02,-.17),(-1.3,1.1,-12.82,-12.52,-.02,-.17)],
  low=[],path=[(-.4,7.0),(-.4,6.2),(-.4,5.4)],back=[],wstep=[(-1.6,.8,5.1,7.0)],edge=[(-11.6,10.8,-5.7,3.45),(-11.3,10.45,-11.7,-5.7),(-10.3,9.5,3.4,5.15),(-3.9,1.5,-12.6,-11.6)],
  lamps=[(-1.35,1.9,3.17,.5)],park=[('car_wagon',14.6,.4,'#5d6f7a',0,.0)]""",
 yard="")
if __name__=='__main__':
    L=turfs();print(len(PLAN['rooms']),'triangles',sum(len(f) for _,_,f in L));print('ridges',[round(float(strip(i,(a+b)/2)),2) for i,(a,b,_) in enumerate(ST)],round(float(back(ZC)),2),round(float(dorm(DX)),2),'height',[round(r[9],2) for r in PLAN['rooms']])
