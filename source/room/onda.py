"""The wave house, Brazil, 2016: five thin concrete shells side by side, like surf that rolls up a beach. Each is a parabola from side to side, climbs towards the front and curls up at its lip; where two meet, the rain runs down a white leg into a basin. Our own design; parabolas and thin shells are free for anyone to use."""
import numpy as np,make as K,vic
from math import pi,sin,cos,hypot,sqrt
from ext import *
import vault,spiral
from dome import strut
from afram import plate
IPE=(.33,.235,.17);CON=(.62,.61,.58);TIL=(.66,.65,.61);STO=(.50,.49,.46);G=0;WOOD='white';GY=-.30;H=2.62;U=3.05;FT=9.8
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
class Sh:   # one shell: crown height at z=0, its slope to the front, where the crown lies, how fast it falls to the left and to the right; the strips its ceiling is cast in; how far the lip reaches out at the left, the crown and the right, how high it curls
    def __init__(s,x0,x1,z0,z1,k,b,xv,cl,cr,n,lip,curl):
        s.x0,s.x1,s.z0,s.z1,s.k,s.b,s.xv,s.cl,s.cr,s.lip,s.curl=x0,x1,z0,z1,k,b,xv,cl,cr,lip,curl;s.e=np.linspace(x0,x1,n+1);t=(s.e[1:]+s.e[:-1])/2   # each strip touches the curve in its middle
        s.P=[(float(s.d(q)),b,float(k+s.f(q)-s.d(q)*q)) for q in t]
    def c(s,x):return np.where(np.asarray(x,float)<s.xv,s.cl,s.cr)
    def f(s,x):return -s.c(x)*(np.asarray(x,float)-s.xv)**2
    def d(s,x):return -2*s.c(x)*(np.asarray(x,float)-s.xv)
    def y(s,x,z):return s.k+s.f(x)+s.b*z   # the curve itself; the ceiling lies a hair above it
E_=Sh(-14.80,-10.32,-.30,4.40,3.34,.08,-11.80,.33,.34,9,(.35,1.5,.9),.30)
D=Sh(-10.20,-4.62,-6.80,5.40,4.28,.10,-7.30,.205,.225,11,(1.1,2.3,1.1),.42)
C=Sh(-4.50,4.50,-6.20,7.00,6.75,.12,0.,.2025,.2025,15,(1.2,3.2,1.2),.75)
B=Sh(4.62,10.40,-5.00,5.80,3.98,.10,7.40,.195,.175,11,(1.1,2.3,1.1),.42)
A=Sh(10.52,15.00,-1.60,4.60,3.34,.08,12.0,.34,.33,9,(.9,1.5,.35),.30)
SHS=dict(E=E_,D=D,C=C,B=B,A=A);fl=lambda S,h=H,y=G:[*S.P,(0,0,y+h)]
XL=3.0;MW=.55   # half the width of the library up in the great shell; half of the front door
CX,CZ,RS=.19,-3.30,1.22
def ROW():
    o=[('great','Great room under the wave',C.x0,C.x1,-.90,C.z1,IPE,.0,G,9.0,C.P),('hall','Stair hall',-1.98,1.50,C.z0,-1.02,IPE,pi,G,H,None),('study','Studio',1.62,C.x1,C.z0,-1.02,IPE,-.4,G,H,fl(C)),('lobby','Passage to the bedrooms',C.x0,-2.10,-3.18,-1.02,IPE,-pi/2,G,H,fl(C)),('bath','Bathroom',C.x0,-2.10,C.z0,-3.30,TIL,-.3,G,H,fl(C)),
     ('kitchen','Kitchen and dining room',B.x0,B.x1,-2.20,B.z1,CON,-.3,G,9.0,B.P),('pantry','Pantry',7.62,B.x1,B.z0,-2.32,CON,-.3,G,H,fl(B)),('laun','Laundry and back entrance',B.x0,7.50,B.z0,-2.32,TIL,pi,G,H,fl(B)),('garage','Garage',A.x0,A.x1,A.z0,A.z1,CON,pi,G,9.0,A.P),
     ('gal','Bedroom passage',-5.86,D.x1,D.z0,.78,IPE,pi,G,H,fl(D)),('two','Second bedroom',D.x0,-5.98,D.z0,-3.02,IPE,pi-.4,G,9.0,D.P),('three','Third bedroom',D.x0,-5.98,-2.90,.78,IPE,pi/2,G,9.0,D.P),('main','Main bedroom',D.x0,D.x1,.90,D.z1,IPE,.2,G,9.0,D.P),
     ('dress','Dressing room',E_.x0,E_.x1,E_.z0,1.56,IPE,-.2,G,9.0,E_.P),('mbath','Main bathroom',E_.x0,E_.x1,1.68,E_.z1,TIL,.2,G,9.0,E_.P),
     ('loft','Library in the crest of the wave',-XL,XL,C.z0,-1.02,IPE,pi,U,9.0,C.P),
     ('porch','Terrace under the wave',-4.58,4.58,C.z1+.14,FT,STO,.0,G,3.2,None),('dterr','Dining terrace',4.62,10.4,B.z1+.14,FT,STO,-.1,G,3.2,None),('bterr','Bedroom terrace',-10.2,-4.62,D.z1+.14,FT,STO,.1,G,3.2,None),('terr','Garden terrace',-4.5,1.5,-9.4,C.z0-.14,STO,pi,G,3.0,None),('kstep','Kitchen step',4.62,7.50,-6.5,B.z0-.14,STO,pi,G,3.0,None),('apron','Driveway',10.9,14.6,A.z1+.14,6.3,CON,.0,G,3.0,None)]
    top=lambda q:float(max(q[10][i][0]*x+q[10][i][1]*z+q[10][i][2] for x,z,i in [(x,q[5],int(np.argmin([p[0]*x+p[1]*q[5]+p[2] for p in q[10]]))) for x in np.linspace(q[2],q[3],60)]))
    return [(*q[:9],round(top(q)-q[8]+.02,3) if q[9]>8 else q[9]) for q in o],{i:dict(p=q[10]) for i,q in enumerate(o) if q[10]}
ROOMS,VLT=ROW();IX={q[0]:i for i,q in enumerate(ROOMS)};r_=IX.get;EXT=r_('porch')
d=lambda a,b,p,q,h:(r_(a),r_(b),p,q,h)
g_=lambda S:round(float(S.y(S.xv,S.z1))+.05,3);gb=lambda S:round(float(S.y(S.xv,S.z0))+.05,3)
DX=2.70   # the front door, and the glass doors of the bedroom and of the dining room
FD=dict(C=(DX-MW,DX+MW),B=(6.80,8.60),D=(-8.20,-6.40))   # openings for doors in the glass fronts
GD=(11.25,13.85)   # the garage door
LB=.45   # how high the glass begins at the back of the library and of the second bedroom
def front(n,S):   # window rows that fill the glass front round its door
    a,b=FD[n];i=r_(dict(C='great',B='kitchen',D='main')[n]);return [(i,2,S.x0,a,.03,g_(S),0),(i,2,b,S.x1,.03,g_(S),0),(i,2,a,b,2.52,g_(S),0)]
WIN=front('C',C)+front('B',B)+front('D',D)+[(r_('mbath'),2,E_.x0,E_.x1,.03,g_(E_),0),(r_('loft'),0,-XL,XL,LB,round(gb(C)-U,3),0),(r_('two'),0,D.x0,-5.98,LB,gb(D),0),(r_('study'),0,1.9,3.9,.75,1.95,2),(r_('bath'),0,-3.35,-2.35,1.30,2.10,1),(r_('pantry'),0,8.0,9.0,1.40,2.15,1),
 (r_('three'),1,-2.55,-.75,.75,1.95,2),(r_('dress'),0,-12.3,-10.9,1.35,2.10,1),(r_('hall'),0,-.10,.60,.95,2.10,1),(r_('garage'),0,11.5,12.9,1.45,2.30,2),(r_('gal'),0,-5.60,-4.90,.95,2.10,1)]
DOORS=[d('great','porch',*FD['C'],2.40),d('kitchen','dterr',*FD['B'],2.40),d('main','bterr',*FD['D'],2.40),d('hall','terr',-1.72,-.62,2.20),d('laun','kstep',5.70,6.62,2.15),d('garage','apron',*GD,2.20),
 d('great','kitchen',1.30,4.30,2.40),d('great','hall',-1.80,1.32,2.42),d('great','study',3.0,3.9,2.15),d('hall','lobby',-2.9,-1.3,2.30),d('lobby','bath',-3.20,-2.35,2.10),d('lobby','gal',-2.60,-1.40,2.20),d('kitchen','garage',-1.45,-.60,2.10),d('kitchen','pantry',8.1,9.0,2.10),d('kitchen','laun',6.0,6.9,2.10),
 d('gal','two',-4.10,-3.25,2.10),d('gal','three',-2.70,-1.85,2.10),d('gal','main',-5.72,-4.72,2.20),d('main','mbath',2.10,3.0,2.10),d('dress','mbath',-11.5,-10.6,2.15)]
OVER=[(r_('loft'),r_('great'),-XL+.012,XL-.012,U,9.0)]
_s=lambda a,b,n:spiral.plan(a,b,CX,CZ,RS,80,s=-1,n=n,frame='white',mt='oak#6b432a',hr='oak#6b432a',r0=.13,rib=1)
PLAN=dict(H=H,tx=.085,u0=.73,hdri='je_gray_park',style='onda',midrail=False,rail='black',ground=1,gy=GY,lot=[0,0,17,13],path=[DX,0,13.0],foot=[0,0,16.6,11.4],clip=99.,cliptop=.02,freeover=True,gallery=dict(great='onda'),rooms=ROOMS,win=WIN,doors=DOORS,over=OVER,
 out={i:(5,) for i in range(EXT,len(ROOMS))},bare=[],sky=[],stairs=[_s(r_('hall'),r_('loft'),17)],vault=VLT,noclip=tuple(VLT),cutpoly=1)
import base as Bs
Bs.cellar(PLAN,[('cst','Foot of the stairs',-1.98,1.50,-6.20,-1.02,Bs.ST,0,'fin'),('film','Film room',-1.40,4.50,-.90,4.90,IPE,0,'fin'),('gym','Exercise room',-4.50,-1.52,-.90,4.90,Bs.ST,0,'fin'),('wine','Wine room',1.62,4.50,-6.20,-3.30,Bs.ST,-.4,'plain'),('mech','Mechanical room',1.62,4.50,-3.18,-1.02,Bs.CO,-.4,'raw'),('store','Surfboards and storage',-4.50,-2.10,-6.20,-1.02,Bs.CO,.4,'plain')],
 [(0,1,-1.0,1.0,2.10),(1,2,.4,1.3,2.05),(0,3,-5.75,-4.85,2.05),(0,4,-1.95,-1.12,2.05),(0,5,-3.0,-2.1,2.05)],_s(0,r_('hall'),14))
TH=.18   # how thick the concrete is over the rooms; it thins to 6 cm at the lip
def line(S,z,a,b,n=24):x=np.linspace(a,b,n);return [(float(q),float(S.y(q,z))+.05) for q in x]
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;o=.14
    def arch(w,S,z,a,b,y0,m=0):   # a wall under the curve, from a height up
        x=np.linspace(a,b,400);k=x[S.y(x,z)+.05>y0+.004]
        if not len(k):return
        a,b=float(k[0]),float(k[-1]);L=line(S,z,a,b);yt=max(y for _,y in L);W(w,m,a,b,y0,yt,z,[(q-a,yt-y) for q,y in L]+[(b-a,yt-y0),(0,yt-y0)])
    def side(w,S,x,a,b):   # a side wall where a shell runs on beside its neighbour; its top follows the slope
        ya,yb=(float(S.y(x,z))+.03 for z in(a,b));W(w,0,a,b,-.06,yb,x,[(0,yb-ya),(b-a,0),(b-a,yb+.06),(0,yb+.06)]);W(w,3,a,b,GY,-.06,x)
    for S,a,b in((A,A.x0-.06,A.x1),(B,B.x0-.06,B.x1+o),(C,C.x0-.06,C.x1+o),(D,D.x0-o,D.x1+o),(E_,E_.x0,E_.x1+.06)):
        z=S.z0-o;W(0,3,a,b,GY,-.06,z)
        if S is C:arch(0,S,z,a,-XL,U+LB);arch(0,S,z,XL,b,U+LB);W(0,0,a,b,-.06,U+LB,z,[(q-a,max(0,U+LB-y)) for q,y in line(S,z,a,b,60)]+[(b-a,U+LB+.06),(0,U+LB+.06)])
        elif S is D:W(0,0,a,-5.98,-.06,LB,z);arch(0,S,z,-5.98,b,-.06);arch(0,S,z,a,D.x0,LB)
        else:arch(0,S,z,a,b,-.06)
        W(2,3,a,b,GY,-.03,S.z1+o)
    for S,a,b in((C,C.x0-o,C.x0),(C,C.x1,C.x1+o),(B,B.x1,B.x1+o),(D,D.x0-o,D.x0)):arch(2,S,S.z1+o,a,b,-.06)   # the ends of the side walls next to the glass
    arch(2,A,A.z1+o,A.x0-.06,A.x1,-.06)
    side(1,C,C.x0-o,D.z1+o,C.z1+o);side(3,C,C.x1+o,B.z1+o,C.z1+o);side(3,D,D.x1+o,D.z0-o,C.z0-o);side(3,B,B.x1+o,A.z1+o,B.z1+o);side(3,B,B.x1+o,B.z0-o,A.z0-o);side(1,D,D.x0-o,E_.z1+o,D.z1+o);side(1,D,D.x0-o,D.z0-o,E_.z0-o);side(3,C,C.x1+o,C.z0-o,B.z0-o)
    for w,a,b,at in((2,-4.58,4.58,FT),(2,4.58,10.4,FT),(2,-10.2,-4.58,FT),(1,D.z1+o,FT,-10.2),(3,B.z1+o,FT,10.4),(0,-4.5,1.5,-9.4),(1,-9.4,C.z0-o,-4.5),(3,-9.4,C.z0-o,1.5),(0,4.62,7.5,-6.5),(1,-6.5,B.z0-o,4.62),(3,-6.5,B.z0-o,7.5)):W(w,3,a,b,GY,-.03,at)
def sheet(m,mat,V,up,flip=False):   # a smooth skin through a grid of points (rows, columns, 3); up: roughly the way it faces
    V=np.asarray(V,float);a,b=np.gradient(V,axis=0),np.gradient(V,axis=1);N=np.cross(a,b);N/=np.maximum(np.linalg.norm(N,axis=2,keepdims=True),1e-9);k=1 if (N@np.asarray(up,float)).mean()>0 else -1;N=N*k;r,c=V.shape[:2];F=[]
    for i in range(r-1):
        for j in range(c-1):p,q,u,v=i*c+j,(i+1)*c+j,(i+1)*c+j+1,i*c+j+1;F+=[[p,q,u],[p,u,v]] if k>0 else [[p,u,q],[p,v,u]]
    m.add(mat,V.reshape(-1,3),np.array(F),np.zeros((r*c,2)),N=N.reshape(-1,3))
sm_=lambda t:(lambda q:q*q*(3-2*q))(np.clip(t,0,1))
def shape(n):   # where a shell ends: for each s from left (0) to right (1) its back and front edge, and how far its sides reach at a given z
    S=SHS[n];K_=list(SHS);i=K_.index(n);l,r=(SHS[K_[i-1]] if i else None),(SHS[K_[i+1]] if i<4 else None);gx=lambda q:sqrt((S.k-GY)/(S.cl if q<0 else S.cr))
    xl=S.x0-.06 if l else S.xv-gx(-1);xr=S.x1+.06 if r else S.xv+gx(1)
    def wing(z,N,q):   # beyond the neighbour's lip the side reaches out over its own wall
        if N is None:return 0*z
        f=N.z1+N.lip[2 if q<0 else 0];b=N.z0-.45;return (.44*sm_((z-f+.10)/.75) if S.z1+.3>f-.5 else 0*z)+(.30*sm_((b+.25-z)/.40) if S.z0<N.z0 else 0*z)
    def at(s,t,part):   # part 'b' body and back edge, 'f' the lip; t 0..1
        x=xl+(xr-xl)*s;e=(x-S.xv)/np.where(x<S.xv,S.xv-xl,xr-S.xv);L=np.where(e<0,S.lip[0],S.lip[2]);L=L+(S.lip[1]-L)*(1-np.abs(e)**2.2);q=0*x+0*t
        if part=='f':z=S.z1+L*t;q=t+0*x
        elif part=='k':z=S.z0-.14-.36*t
        else:z=S.z0-.14+(S.z1-S.z0+.14)*t
        z=z+0*x;x=x-wing(z,l,-1)*np.clip(-e,0,1)**6+wing(z,r,1)*np.clip(e,0,1)**6
        cu=S.curl*(1-.75*np.abs(e)**2)*q**2.2
        return x,S.y(x,z)+cu,z,q
    return S,at,l,r
def skin(g):
    m=g(EXT,'skin')
    for n in SHS:
        S,at,l,r=shape(n);w=S.x1-S.x0;nx=max(14,round(w/.36));s=np.linspace(0,1,nx+1)
        def grid(part,t,off):t=np.asarray(t,float)[:,None];x,y,z,q=at(s[None],t,part);return np.stack([x,y+off(q),z],-1)
        top=lambda q:TH-.12*q;low=lambda q:0*q+.004
        nb=max(4,round((S.z1-S.z0)/.9));nf=9;tb=np.linspace(0,1,nb+1);zt=lambda z:(z-S.z0+.14)/(S.z1-S.z0+.14);tb=np.array(sorted({*tb.round(4),*[round(float(zt(q)),4) for N in(l,r) if N is not None for q in(N.z0-.20,N.z0-.40,N.z0-.60) if .001<zt(q)<.999]}));tf=np.linspace(0,1,nf+1)
        T=np.concatenate([grid('k',[1,.5],lambda q:0*q+.10),grid('b',tb,top),grid('f',tf[1:],top)]);sheet(m,'skin',T,(0,1,0))   # the skin that takes the rain
        Uf=grid('f',tf,low);Uk=grid('k',[0,.5,1],low);sheet(m,'skin',Uf,(0,-1,0));sheet(m,'skin',Uk,(0,-1,0))   # the lip and the small eaves from below, one with the ceiling inside
        e=lambda a,b,up:sheet(m,'skin',np.stack([a,b]),up);e(T[-1],Uf[-1],(0,0,1));e(T[0],Uk[-1],(0,0,-1))   # the thin edge
        B_=np.concatenate([grid('k',[1,.5],lambda q:0*q-.02),grid('b',tb,lambda q:0*q-.22),grid('f',tf[1:],low)])
        for j,q,nb_ in((0,-1,l),(-1,1,r)):
            if nb_ is not None:e(T[:,j],B_[:,j],(q,0,0))
def legs(g):
    m=g(EXT,'skin');o=[]
    for x,z0,y0,zf,yf in((4.60,5.6,3.02,9.12,G),(-4.60,5.2,3.05,9.12,G),(10.60,4.4,2.86,7.35,GY),(-10.52,4.2,2.86,7.35,GY)):   # a slender leg from every valley, wide where it leaves the shell, narrow at its foot; the rain runs down the groove in its back
        P=np.array([(z0,y0),(z0+(zf-z0)*.40,y0+.05),(zf-.42,y0*.80),(zf-.05,y0*.36),(zf,yf-.02)]);t=np.linspace(0,1,19);b=lambda p,k:p[0] if len(p)==1 else b(p[:-1],k)*(1-k)+b(p[1:],k)*k;Z=np.array([b(P,k) for k in t]);T=np.gradient(Z,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);Nn=np.stack([-T[:,1],T[:,0]],1);Nn*=np.sign(Nn[0,1]) or 1   # away from the house and up
        w=.10+.20*np.sin(pi*np.clip(t*.95+.10,0,1))**1.2;th=.055+.03*np.sin(pi*t)
        pr=[(-1,0),(-.92,.75),(-.60,1.),(-.30,.35),(0,.15),(.30,.35),(.60,1.),(.92,.75),(1,0),(.80,-.8),(.4,-1.05),(0,-1.1),(-.4,-1.05),(-.80,-.8),(-1,0)]
        V=np.array([[(x+a*w[i],Z[i,1]+Nn[i,1]*c*th[i],Z[i,0]+Nn[i,0]*c*th[i]) for a,c in pr] for i in range(len(t))]);r_,c_=V.shape[:2]
        for u,v,k in((0,9,1),(8,15,-1)):
            q=V[:,u:v];mid=q[len(q)//2];sheet(m,'skin',q,(0,k*Nn[9,1],k*Nn[9,0]))
        o.append((x,zf,yf))
    return o
def bars(g,glass,S,z,q,xs,ys,a,b,y0,mat='black',door=None):   # posts, rails and glass that fill the arch between a and b from y0 up; q: which way it looks
    m=g(EXT,mat);t=.10;Y=lambda x:float(S.y(x,z));w=.055;dz=lambda k:z+q*k
    L=np.linspace(a,b,max(8,round((b-a)/.4))+1);[strut(m,mat,(u,Y(u)-.02,z),(v,Y(v)-.02,z),(0,0,1),.07,t) for u,v in zip(L,L[1:])]
    X=[a]+list(xs)+[b]
    for x in X:x_=min(max(x,a+w/2),b-w/2);vic.bx(m,mat,w,Y(x_)-y0-.02,t-.01,(x_,(Y(x_)+y0)/2-.01,z))
    yy=[y0,*[y for y,_ in ys],99.]
    for y,h in ys:
        k=[x for x in np.linspace(a,b,200) if Y(x)>y+.05]
        if k:vic.bx(m,mat,k[-1]-k[0],h,t-.012,((k[0]+k[-1])/2,y,z))
    for u,v in zip(X,X[1:]):
        if not(door and u>=door[0]-.01 and v<=door[1]+.01):vic.bx(m,mat,v-u,.05,t-.012,((u+v)/2,y0+.025,z))
        for lo,hi in zip(yy,yy[1:]):
            if door and u>=door[0]-.01 and v<=door[1]+.01 and lo<2.3:continue
            P=np.array([(u,lo),(v,lo),(v,hi),(u,hi)],float)
            for p in S.P:
                if len(P)>2:P=vault.cut(P,p[0]*P[:,0]+p[1]*z+p[2]+.01-P[:,1])
            if len(P)<3:continue
            P=np.array([p for i,p in enumerate(P) if np.linalg.norm(p-P[i-1])>.01]);P=P if q>0 else P[::-1];P=[(x,y,z-q*.01) for x,y in P];n=len(P)
            for i in range(1,n-1,2):glass.append(('q',[P[0],P[i],P[i+1],P[i+2] if i+2<n else P[i+1]]))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B_,bar=t.B,t.bar;BL='black';o=.075
    skin(g)
    for x,z,y in legs(g):t.lathe([(0,0),(.46,0),(.50,.06),(.50,.17),(.45,.19),(.41,.15),(.30,.09),(0,.075)],(x,y,z+.02),28,'stonef');B_(.62,.006,.62,(x,y+.105,z+.02),'pebbl') if 0 else None
    lin=lambda a,b,n:[a+(b-a)*i/n for i in range(1,n)]
    for n,S in(('C',C),('B',B),('D',D)):a,b=FD[n];L=lin(S.x0,a,max(1,round((a-S.x0)/1.5)));R_=lin(b,S.x1,max(1,round((S.x1-b)/1.5)));m_=[] if n=='C' else [(a+b)/2];bars(g,glass,S,S.z1+o,1,[*L,a,*m_,b,*R_],[(2.46,.12),(4.62,.07)],S.x0,S.x1,.0,door=(a,b))
    bars(g,glass,E_,E_.z1+o,1,lin(E_.x0,E_.x1,4),[(2.46,.07)],E_.x0,E_.x1,.0);bars(g,glass,C,C.z0-o,-1,lin(-XL,XL,4),[(U+2.05,.06)],-XL,XL,U+LB-.02);bars(g,glass,D,D.z0-o,-1,lin(D.x0,-5.98,3),[(2.46,.06)],D.x0,-5.98,LB-.02)
    for a,b,z,y in((-XL-.1,XL+.1,C.z0-.14,U+LB-.045),(D.x0-.05,-5.93,D.z0-.14,LB-.045)):B_(b-a,.05,.16,((a+b)/2,y,z-.03))   # sills
    for w,a,b,lo,hi,at in wins:   # plain windows: deep reveals, a sill
        if hi-lo>1.9 or w==2 or lo>2.5:continue
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at);[bar(w,q,(lo+hi)/2,at,-.02,.03,hi-lo+.02,.10,BL) for q in(a+.0,b-.0)];bar(w,c,hi,at,-.02,W,.03,.10,BL);bar(w,c,lo-.02,at,.03,W+.10,.035,.12);W>1.2 and bar(w,c,(lo+hi)/2,at,-.06,.045,hi-lo,.05,BL)
    for w,a,b,lo,hi,at in doors:
        if w==2 and at>4.8:continue
        c=(a+b)/2;[bar(w,q,(lo+hi)/2,at,.004,.05,hi-lo,.06,BL) for q in(a-.02,b+.02)];bar(w,c,hi+.02,at,.004,b-a+.09,.05,.06,BL)
    # terraces: big slabs with a thin shadow under their edge, broad steps
    for x0,x1,z,q in((-4.58,4.58,FT,1),(4.58,10.4,FT,1),(-10.2,-4.58,FT,1),(-4.5,1.5,-9.4,-1),(4.62,7.5,-6.5,-1)):B_(x1-x0+.06,.055,.10,((x0+x1)/2,-.030,z+q*.02),'stonef')
    for x,a,b in((-10.2,D.z1+.14,FT),(10.4,B.z1+.14,FT),(-4.5,-9.4,C.z0-.14),(1.5,-9.4,C.z0-.14),(4.62,-6.5,B.z0-.14),(7.5,-6.5,B.z0-.14)):B_(.10,.055,b-a,(x+(.02 if x in(10.4,1.5,7.5) else -.02),-.030,(a+b)/2),'stonef')
    t.steps(1.2,4.2,FT,1,1,'stonef');t.steps(-2.6,-.2,-9.4,-1,1,'stonef');t.steps(5.5,6.8,-6.5,-1,1,'stonef')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    I={q[0]:i for i,q in enumerate(RMS)};m=g((I['great'],1),'white');z=-.90
    vic.bx(m,'white',2*XL+.30,U-2.55,.10,(0,(U+2.55)/2-.004,z+.05),r=.02);vic.bx(g((I['great'],1),'oak#6b432a'),'oak#6b432a',2*XL+.30,.03,.14,(0,U+.012,z+.045),r=.004)   # the edge of the library floor
    top=lambda x,z:min(a*x+b*z+c for a,b,c in C.P)-.003;e=XL-.014;Z=(-1.035,-.885);X_=sorted({-e,e,*[float(q) for q in C.e if -e<q<e]})   # the curve between the two rooms, all along the opening
    for a,b in zip(X_[:-1],X_[1:]):sheet(m,'white',[[(x,top((a+b)/2,z)+C.P[int(np.searchsorted(C.e,(a+b)/2))-1][0]*(x-(a+b)/2),z) for z in Z] for x in(a-.002,b+.002)],(0,-1,0))
    for s in(-1,1):sheet(m,'white',[[(s*e,y,z) for z in Z] for y in(U,float(top(s*e,-.95)))],(-s,0,0))
REG=dict(n='Wave house',model='Wave house',style='Wave house',look=1,after='onda',heat="one(('minis',None))",tp="[('bt_porc','#f4f2ec')]",ent=['porch',DX,9.0,0],
 note='The roof is the whole house here. Each wave is a thin shell of concrete, bent like a sheet of paper that has been curved so that it stands up. The curve carries the weight, so there is not a single post inside.',
 hs=dict(sky='sky2',yr=2016,sz='Extra large',r0=0,d='Five white waves of thin concrete roll over the rooms, the largest nearly eight meters high, with glass from wall to wall in front. A library in the crest of the big wave, a ribbon stair, a film room below, and a garage of its own.',f='L'),
 lot="""n='Wave house',D=21.2,gy=.30,dx=8.4,px=2.7,front=(2.7,10.2),drive=(9.4,1.7),bend=[(8.4,14.2),(9.6,12.4),(11.6,10.9),(12.55,9.3),(12.55,6.2)],ground='lawn',yard='onda',lab=9.2,letter='mblack',
  body=[(-15.2,-10.2,-.44,4.54),(-10.34,-4.5,-6.94,5.54),(-4.64,4.64,-6.34,7.14),(4.5,10.54,-5.14,5.94),(10.4,15.2,-1.74,4.74)],flat=[(-4.58,4.58,7.1,9.8),(4.58,10.4,5.9,9.8),(-10.2,-4.58,5.5,9.8),(-4.5,1.5,-9.4,-6.3),(4.62,7.5,-6.5,-5.1),(10.9,14.6,4.7,6.3)],
  step=[(1.2,4.2,9.8,10.14,-.02,-.30),(-2.6,-.2,-9.74,-9.4,-.30,-.02),(5.5,6.8,-6.84,-6.5,-.30,-.02),(10.9,14.6,6.3,9.4,-.02,-.28)],
  low=[(x-.34,x+.34,z-.75,z+.5,GY_,1.9) for x,z,GY_ in((4.6,9.12,0),(-4.6,9.12,0),(10.6,7.35,-.3),(-10.52,7.35,-.3))]+[(14.6,15.5,4.6,5.2,-.3,1.2),(-15.3,-14.4,4.4,5.0,-.3,1.2)],
  path=[(2.7,11.2),(2.7,10.4),(2.7,9.4)],back=[(-1.4,-11.0),(-1.4,-10.0),(-1.4,-8.6)],wstep=[(1.1,4.3,9.7,10.3),(-2.7,-.1,-9.9,-9.3),(5.4,6.9,-7.0,-6.4)],
  edge=[(-15.34,-10.2,-.44,4.54),(-10.34,-4.48,-6.94,5.54),(-4.64,4.64,-6.34,7.14),(4.5,10.54,-5.14,5.94),(10.4,15.34,-1.74,4.74),(-4.6,4.6,7.1,9.86),(4.58,10.46,5.9,9.86),(-10.26,-4.58,5.5,9.86),(-4.56,1.56,-9.46,-6.3),(4.56,7.56,-6.56,-5.1),(10.9,14.6,4.7,6.3)],
  lamps=[(3.6,7.3,2.3,.7),(8.9,6.1,2.3,.5),(-9.6,5.7,2.3,.5),(-1.9,-6.5,2.2,.6),(12.55,4.9,2.45,.5)],park=[('car_esedan',12.55,7.7,'#d8d4c8',0,.0)]""",
 yard="[]")
