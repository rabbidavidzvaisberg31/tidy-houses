"""An English cottage of about 1650: whitewashed earth walls under a deep thatch that lifts like an eyelid over the bedroom windows, brick chimneys at both ends, a rose porch, a low lean-to behind under clay tiles. Our own design in the manner of the south-west of England."""
import numpy as np,make as K,vic
from math import pi,sin,cos,hypot,sqrt
from ext import *
from dome import strut
OAK=(.42,.29,.18);FLG=(.56,.53,.47);TIL=(.62,.60,.55);G=0;U=2.72;H1,HU,HL=2.42,2.45,2.20;KN=1.75;GY=-.30;EXT=14
A,B_=-6.3,6.3;D=3.3;L_,R_=-1.47,1.47;ZL=-5.9   # inside: left, right, front and back of the main part; the hall's walls; the back of the lean-to
XW,ZW,ZO=6.44,3.44,-6.04
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
FC,FT=-4.05,4.0   # the middles of the bedroom windows in front
VT=[(0.,-1.,U+KN+D),(0.,1.,U+KN+D),(0.,0.,U+HU)]
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='lakeside',style='cotta',midrail=False,rail='oak',ground=1,gy=GY,lot=[0,-1,9.5,10],path=[0,0,8],foot=[0,-1,7.6,7.8],clip=99.,keep=('turf','trenc'),rooms=[
 R('living','Sitting room by the great hearth',A,L_,-D,D,FLG,.5),R('hall','Front hall',-1.35,1.35,-D,D,FLG,.05),R('kitchen','Cottage kitchen',R_,B_,-D,D,FLG,-.5),
 R('lib','Book room',A,L_,ZL,-3.42,OAK,2.6,G,HL),R('mud','Garden hall and boot room',-1.35,1.35,ZL,-3.42,FLG,pi,G,HL),R('wc','Guest bathroom',R_,3.2,ZL,-3.42,TIL,2.8,G,HL),R('pantry','Larder',3.32,B_,ZL,-3.42,FLG,-2.6,G,HL),
 R('landu','Upstairs hall',-1.35,1.35,-D,D,OAK,pi,U,HU),R('main','Rose bedroom',A,L_,-.9,D,OAK,.5,U,HU),R('dress','Dressing room',A,-3.9,-D,-1.02,OAK,2.4,U,HU),R('bath','Bathroom',-3.78,L_,-D,-1.02,TIL,2.8,U,HU),
 R('two','Bluebell bedroom',R_,B_,-.5,D,OAK,-.5,U,HU),R('three','Little back bedroom',R_,4.9,-D,-.62,OAK,-2.6,U,HU),R('clos','Closet',5.02,B_,-D,-.62,OAK,-2.4,U,HU),
 R('porch','Rose porch',-1.10,1.10,ZW,5.0,FLG,.05,G,2.12),R('stoop','Back step',-.75,.75,-7.0,ZO,FLG,pi,G,2.1)],
 win=[(0,2,FC-.72,FC+.72,.72,2.02,2),(0,1,1.62,2.48,.80,2.02,1),(2,2,FT-.72,FT+.72,.95,2.02,2),(2,3,1.62,2.48,.95,2.02,1),(2,3,-2.48,-1.62,.95,2.02,1),
  (3,0,-4.6,-3.3,.70,1.92,2),(3,1,-5.1,-4.2,.70,1.92,1),(5,0,2.05,2.60,1.15,1.92,1),(6,0,4.45,5.25,1.10,1.92,1),
  (8,2,FC-.68,FC+.68,.55,1.62,2),(8,1,1.40,2.25,.65,1.95,1),(7,2,-.42,.42,.86,1.62,1),(11,2,FT-.68,FT+.68,.55,1.62,2),(11,3,1.40,2.25,.65,1.95,1),(9,1,-2.45,-1.70,.90,1.95,1),(10,0,-3.05,-2.25,.95,1.62,1),(12,0,2.55,3.75,.88,1.62,2),(13,3,-2.35,-1.75,1.0,1.95,1)],
 doors=[(0,1,1.45,2.35,2.05),(1,2,1.80,2.65,2.05),(0,3,-3.10,-2.25,2.0),(1,4,-.98,-.12,2.02),(4,5,-5.35,-4.58,1.98),(2,6,4.35,5.15,2.0),(1,14,-.48,.48,2.05),(4,15,-.46,.46,2.0),
  (7,8,1.35,2.17,2.0),(7,10,-2.30,-1.52,1.98),(7,11,1.45,2.25,2.0),(7,12,-3.10,-2.40,1.86),(8,9,-5.5,-4.68,2.0),(11,13,5.25,6.03,2.0)],
 out={14:(5,),15:(5,)},bare=[],sky=[],stairs=[dict(a=1,b=7,x0=.42,x1=1.35,z0=-2.35,z1=1.20,ax=1,s=-1,n=15,well=[.42,1.35,-2.35,.80],main=1,flip=1,cap=2.38)],
 vault={i:dict(p=VT,open=[]) for i in range(7,14)})
import base as Bs
Bs.cellar(PLAN,[('cst','Cellar stair hall',-1.35,1.35,-3.1,3.1,Bs.ST,.05,'plain'),('game','Vaulted games cellar',-6.2,L_,-3.1,3.1,Bs.ST,.5,'vault'),('mech','Furnace room',R_,6.2,-3.1,-.30,Bs.CO,-2.6,'raw'),('laun','Laundry',R_,6.2,-.18,3.1,TIL,-.5,'plain')],
 [(0,1,1.45,2.35,2.05),(0,3,1.80,2.65,2.05),(2,3,3.3,4.15,2.05)],Bs.below(1,.42,1.35,-2.35,main=1,flip=1))
# the thatch: one height for every spot, the slopes run into each other softly
XE,ZE=6.90,3.98;YE,SL=4.36,1.12;YH,SH=6.45,1.32;EB=(FC,0.,FT);EK=(-2.65,3.15)
smin=lambda k,*h:-k*np.log(sum(np.exp(-np.asarray(q)/k) for q in h))
def roof(x,z):
    x,z=np.asarray(x,float),np.asarray(z,float);d=ZE-np.abs(z);b=YE+d*SL;e=4.93+d*.26;w=np.zeros(np.broadcast(x,z).shape)
    for c,hf in((FC,.66),(0.,.30),(FT,.66)):w=np.maximum(w,np.where(z>0,np.cos(np.clip((np.abs(x-c)-hf)/1.0,0,1)*pi/2)**2,0))
    for c,hf in((-2.65,.32),(3.15,.55)):w=np.maximum(w,np.where(z<0,np.cos(np.clip((np.abs(x-c)-hf)/1.0,0,1)*pi/2)**2,0))
    b=b+w*.10*np.log1p(np.exp((e-b)/.10));m=YE+ZE*SL
    return smin(.10,b,YE+(ZE+np.abs(z))*SL,YH+(XE-np.abs(x))*SH)
PX,PZ=1.60,5.42;PY,PS=2.56,.62
proof=lambda x,z:smin(.07,PY+(PX+np.asarray(x,float))*PS,PY+(PX-np.asarray(x,float))*PS,PY+.12+(PZ-np.asarray(z,float))*.95)
KT,KB=3.36,2.40;ZK=-6.36;KS=(KT-KB)/(-ZW-ZK)   # the tiles behind
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;T_=4.86
    W(2,3,-XW,XW,GY,-.02,ZW);W(2,0,-XW,XW,-.02,T_,ZW);W(0,0,-XW,XW,KT-.12,T_,-ZW)
    zs=np.linspace(-ZW,ZW,41)
    for w,x in((1,-XW),(3,XW)):
        W(w,3,ZO,ZW,GY,-.02,x);yt=6.40;P=[(0.,yt+.02),(0.,yt-(KT-.05)+KS*(-ZW-ZO))]+[(-ZW-ZO,yt-(KT-.05))]+[(z-ZO,yt-min(yt,float(roof(6.55,z))-.12)) for z in zs]+[(ZW-ZO,yt+.02)]
        W(w,0,ZO,ZW,-.02,yt,x,P)
    W(0,3,-XW,XW,GY,-.02,ZO);W(0,0,-XW,XW,-.02,KT-KS*(-ZW-ZO)-.02,ZO)
    s.slope((-XW-.22,KT,-ZW),(1,0,0),2*XW+.44,(0,-(KT-KB),ZK+ZW),hypot(KT-KB,ZK+ZW),(0,1,-KS))
def skin(m,mt,h,x0,x1,z0,z1,nx,nz,sides,th=.34,inn=.46,C=(1,1,1)):   # a thick soft roof over a rectangle: its upper face, a rounded lip along the sides named, the under side as far as the wall
    X=np.linspace(x0,x1,nx+1);Z=np.linspace(z0,z1,nz+1);x,z=np.meshgrid(X,Z,indexing='ij');Y=h(x,z);e=.01;N=np.stack([-(h(x+e,z)-h(x-e,z))/(2*e),np.ones_like(x),-(h(x,z+e)-h(x,z-e))/(2*e)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True)
    M_=nz+1;F=[]
    for i in range(nx):
        for j in range(nz):
            a,b,c,d=i*M_+j,i*M_+j+1,(i+1)*M_+j+1,(i+1)*M_+j;q=[(a,b,c),(a,c,d)] if abs(Y[i,j]-Y[i+1,j+1])<abs(Y[i,j+1]-Y[i+1,j]) else [(a,b,d),(b,c,d)];F+=q
    V=np.stack([x,Y,z],-1).reshape(-1,3);m.add(mt,V,np.array(F),V[:,[0,2]],C,N.reshape(-1,3))
    pr=np.array([(0,0),(.045,-.05),(.055,-.14),(.03,-th+.07),(-.05,-th),(-inn,-th+.02)]);dp=np.gradient(pr,axis=0);k=len(pr)
    for s in sides:
        al=s in(0,2);u=X if al else Z;q={0:z0,2:z1,1:x0,3:x1}[s];o=1 if s>1 else -1;y=h(u,np.full_like(u,q)) if al else h(np.full_like(u,q),u);V=[];N=[]
        for a,b in zip(u,y):
            for (p,r),d in zip(pr,dp):
                n=np.array((-d[1],d[0]));n/=np.linalg.norm(n);V.append((a,b+r,q+o*p) if al else (q+o*p,b+r,a));N.append((0,n[1],o*n[0]) if al else (o*n[0],n[1],0))
        V,N=np.array(V),np.array(N);F=np.array([t for i in range(len(u)-1) for j in range(k-1) for t in((i*k+j,i*k+j+1,(i+1)*k+j+1),(i*k+j,(i+1)*k+j+1,(i+1)*k+j))])
        if (N[2][2 if al else 0])*o<0:N=-N
        fl=(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*N[F].mean(1)).sum(1)<0;F[fl]=F[fl][:,::-1];m.add(mt,V,F,V[:,[0,1]] if al else V[:,[2,1]],tuple(np.array(C)*.94),N)
def ridge(m,mt,h,x0,x1,ax=0,w=.50,dy=.05,n=None,C=(.80,.76,.70),rods=None):   # the block along the ridge: scalloped edges, held down with hazel rods
    n=n or round((x1-x0)/.40);P=lambda a,b,o=0.:np.array([a,float(h(a,b))+dy+o,b] if ax==0 else [b,float(h(b,a))+dy+o,a])
    def poly(Q,e):
        Q=np.array(Q);v=np.cross(Q[1]-Q[0],Q[2]-Q[0]);v/=np.linalg.norm(v);F=np.array([(0,i,i+1) for i in range(1,len(Q)-1)])
        if v[1]<0:v=-v;F=F[:,::-1]
        m.add(mt,Q,F,Q[:,[0,2]],C,np.tile(v,(len(Q),1)))
    for a,b in zip(*(lambda q:(q,q[1:]))(np.linspace(x0,x1,n+1))):
        c=(a+b)/2
        for e in(-1,1):
            poly([P(a,0),P(a,e*.16),P(b,e*.16),P(b,0)],e);poly([P(a,e*.16),P(a,e*w),P(b,e*w),P(b,e*.16)],e);poly([P(a,e*w),P(a+(b-a)*.12,e*(w+.09)),P(c,e*(w+.14)),P(b-(b-a)*.12,e*(w+.09)),P(b,e*w)],e)
            if rods is not None:
                for p,q in((P(a,e*.17,.012),P(b,e*(w-.04),.012)),(P(a,e*(w-.04),.012),P(b,e*.17,.012)),(P(a,e*.17,.016),P(b,e*.17,.016)),(P(a,e*(w-.04),.016),P(b,e*(w-.04),.016))):strut(rods,'pine',p,q,(0,1,0),.020,.016)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;gm=lambda mt:t.g(EXT,mt)
    skin(gm('trenc'),'trenc',roof,-XE,XE,-ZE,ZE,66,36,(0,1,2,3));ridge(gm('trenc'),'trenc',roof,-5.15,5.15,rods=gm('pine'))
    skin(gm('trenc'),'trenc',proof,-PX,PX,ZW-.02,PZ,16,12,(1,2,3),.26,.36);ridge(gm('trenc'),'trenc',lambda x,z:proof(x,z),ZW,4.72,1,.24,.035)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W_=b-a;h=hi-lo;m=(lo+hi)/2;t.sash(glass,w,a,b,lo,hi,at);n=2 if W_>1.0 else 1;l=W_/n
        for i in range(n):
            x0=a+l*i;x1=x0+l
            for q in(x0+.05,x1-.05):bar(w,q,m,at,-.062,.045,h-.06,.045)
            for q in(lo+.055,hi-.055):bar(w,(x0+x1)/2,q,at,-.062,l-.06,.05,.045)
            bar(w,(x0+x1)/2,m,at,-.068,.020,h-.10,.028);k=3 if h>1 else 2
            for j in range(1,k):bar(w,(x0+x1)/2,lo+h*j/k,at,-.068,l-.10,.020,.028)
        for q in(a+.008,b-.008):bar(w,q,m,at,-.055,.016,h,.13)
        if n>1:bar(w,c,m,at,-.048,.055,h,.075)
        y=hi+.05
        if not(hi>4.2 and w in(0,2)):bar(w,c,hi+.055,at,.012,W_+.36,.11,.06,'oak')
        bar(w,c,lo-.03,at,.045,W_+.22,.06,.15,'stonec')
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2
        for q in(a-.055,b+.055):bar(w,q,(lo+hi)/2,at,.018,.11,hi-lo,.06,'oak')
        bar(w,c,hi+.07,at,.022,b-a+.40,.14,.08,'oak');bar(w,c,-.021,at,-.07,b-a+.02,.05,.17,'stonec')
    # the chimneys: a broad one for the great hearth, a slim one behind the kitchen; the bread oven bulges beside the first
    def stack(x,q,w0,w1,d,y1,top,z=0.):
        s=np.sign(x);X=x+s*d/2;B(d,y1-GY,w0,(X,(y1+GY)/2,z),'brickt');k=5
        for i in range(k):f=i/k;v=w0+(w1-w0)*(i+1)/k;y=y1+.85*f;B(d-.02*i,.85/k+.01,v,(x+s*(d-.02*i)/2,y+.85/k/2,z),'brickt');B(d-.02*i+.02,.035,v+.09,(x+s*(d-.02*i)/2,y+.015,z),'brickt')
        B(d-.12,top-y1-.8,w1,(x+s*(d-.12)/2,(top+y1+.8)/2,z),'brickt');c=x+s*(d-.12)/2
        B(d+.0,.07,w1+.12,(c,top-.30,z),'brickt');B(d+.08,.09,w1+.20,(c,top-.04,z),'brickt');B(d-.02,.05,w1+.10,(c,top+.03,z),'stonec')
        for u in q:t.lathe([(.0,0),(.13,0),(.115,.05),(.10,.34),(.125,.37),(.125,.41),(.085,.41),(.085,.10),(0,.10)],(c,top+.05,z+u),14,'terra')
    stack(-XW,(-.24,.24),2.05,1.05,.74,2.55,9.75);stack(XW,(0.,),1.25,.72,.62,2.65,9.45,-.45)
    t.lathe([(0,GY),(.86,GY),(.86,1.05),(.80,1.22),(0,1.22)],(-XW,0,-1.72),20,'skin');n_=14;pr=[(.0,1.92),(.12,1.90),(.45,1.62),(.98,1.18),(1.02,1.10),(.96,1.02),(.78,1.05)];V=[];N=[];dp=np.gradient(np.array(pr),axis=0)   # the oven's own little thatch, half a cone against the wall
    for i in range(n_+1):
        f=pi/2+pi*i/n_
        for (r,y),(dr,dy) in zip(pr,dp):q=np.array((-dy,dr));q=-q/np.linalg.norm(q);V.append((-XW+r*cos(f),y,-1.72+r*sin(f)));N.append((q[0]*cos(f),q[1],q[0]*sin(f)))
    V,N=np.array(V),np.array(N);k=len(pr);F=np.array([t_ for i in range(n_) for j in range(k-1) for t_ in((i*k+j,i*k+j+1,(i+1)*k+j+1),(i*k+j,(i+1)*k+j+1,(i+1)*k+j))]);N=N if N[1][1]>0 else -N;ar=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1);F=F[ar>1e-7];fl_=(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*N[F].mean(1)).sum(1)<0;F[fl_]=F[fl_][:,::-1];gm('trenc').add('trenc',V,F,V[:,[2,1]],(1,1,1),N)
    # the porch: four oak posts on stones, curved braces, a low wall with a seat either side, roses up and over
    O='oak'
    for x in(-1.28,1.28):
        for z in(3.56,5.10):B(.20,-GY+.10,.20,(x,(GY+.10)/2,z),'stonec');B(.13,2.36,.13,(x,1.28,z),O)
        B(.14,.14,1.72,(x,2.46,4.32),O);B(.22,-GY+.42,1.44,(x,(.42+GY)/2,4.33),'skin');B(.28,.05,1.46,(x,.445,4.33),O)
        for z,e in((3.56,1),(5.10,-1)):strut(gm(O),O,(x,1.95,z),(x,2.42,z+e*.42),(1,0,0),.07,.09)
    B(2.70,.15,.14,(0,2.47,5.10),O);[strut(gm(O),O,(s*1.28,1.95,5.10),(s*.82,2.42,5.10),(0,0,1),.07,.09) for s in(-1,1)]
    rg=np.random.default_rng(1650);gr,fl=gm('pgre'),gm('pflo')
    g2=gm('mgrass')
    def tuft(x,y,z,k,f,n=15):   # rose leaves every way, blossoms of two rings of petals in front
        a=.15*k*rg.uniform(.85,1.2);c=np.array((x,y,z))
        for i in range(n):
            v=rg.normal(size=3);v/=np.linalg.norm(v);v[2]=abs(v[2])*.8;v/=np.linalg.norm(v);u=np.cross(v,rg.normal(size=3));u/=np.linalg.norm(u);w=np.cross(u,v);l=.085*rg.uniform(.8,1.3);b=c+v*a*rg.uniform(.35,.95);P=np.array([b-u*l*.6,b+w*l*.42+v*.01,b+u*l*.75+v*.02,b-w*l*.42+v*.01]);nn=np.tile(v*.7+np.array((0,.5,.3)),(4,1));nn/=np.linalg.norm(nn,axis=1,keepdims=True);(g2 if i%3 else gr).add('mgrass' if i%3 else 'pgre',np.r_[P,P],np.array([(0,1,2),(0,2,3),(4,6,5),(4,7,6)]),np.zeros((8,2)),(1,1,1),np.r_[nn,nn])
        for _ in range(f):
            v=rg.normal(size=3);v[2]=abs(v[2])+.5;v/=np.linalg.norm(v);q=.050*rg.uniform(.8,1.2);b=c+v*a*1.02;u=np.cross(v,(.1,1,.2));u/=np.linalg.norm(u);w=np.cross(v,u)
            for r,h,o in((q,.0,0),(q*.55,.022,.5)):
                k_=6;P=np.array([b+v*(h-.012)]+[b+v*(h+.010)+r*(cos((j+o)*pi/3)*u+sin((j+o)*pi/3)*w) for j in range(k_)]);F=np.array([(0,1+j,1+(j+1)%k_) for j in range(k_)]);m_=np.cross(P[2]-P[0],P[1]-P[0])@v
                F=F if m_<0 else F[:,::-1];fl.add('pflo',np.r_[P,P],np.r_[F,F[:,::-1]+7],np.zeros((14,2)),(1,1,1),np.tile(v,(14,1)))
    for s in(-1,1):
        for y in np.arange(GY+.15,2.45,.15):tuft(s*1.36+rg.uniform(-.05,.05),y,5.17+rg.uniform(-.03,.05),1.+.3*(y>1.5),2 if y>.4 else 0)
        for i in range(8):f=(i+.5)/8;x=s*(1.62-1.5*f);tuft(x,float(proof(x*.97,5.36))+.02,5.40,1.0,2)
        for i in range(9):   # and one on the wall between porch and window
            y=GY+.2+i*.36;tuft(s*(1.95+.16*sin(i*1.3)),y,ZW+.06,1.05,2 if i>1 else 0)
            if i>5:tuft(s*(2.35+.35*(i-6)),y-.1,ZW+.06,.95,2)
    # floors of stone, one step down
    B(2.56,.10,5.22-ZW,(0,-.055,(5.22+ZW)/2),'stonec');B(2.44,-GY-.10,5.16-ZW,(0,(GY-.10)/2,(5.16+ZW)/2),'brickt');B(1.7,.15,.36,(0,GY+.075,5.39),'stonec')
    B(1.62,.10,ZO+7.06,(0,-.055,(ZO-7.06)/2),'stonec');B(1.52,-GY-.10,ZO+7.0,(0,(GY-.10)/2,(ZO-7.0)/2),'brickt');B(1.3,.15,.36,(0,GY+.075,-7.23),'stonec')
    # behind: the edge boards of the tiles, a gutter, a down pipe into a butt; ridge tiles against the wall
    B(2*XW+.44,.12,.03,(0,KB-.06,ZK+.02));B(2*XW+.46,.075,.10,(0,KB-.03,ZK-.045),'black');B(2*XW+.44,.07,.16,(0,KT+.02,-ZW-.06),'mterra')
    for s in(-1,1):B(.035,.13,hypot(KT-KB,ZK+ZW),(s*(XW+.215),(KT+KB)/2-.05,(ZK-ZW)/2),rx=-np.arctan(KS))
    B(.07,KB-GY-.9,.07,(XW+.10,(KB+GY+.9)/2-.06,ZK-.02),'black');t.lathe([(0,GY),(.27,GY),(.32,GY+.4),(.27,GY+.86),(.24,GY+.86),(.24,GY+.80),(0,GY+.80)],(XW+.10,0,ZK-.12),18,'cedar');[t.lathe([(.29,GY+y),(.318,GY+y),(.318,GY+y+.05),(.29,GY+y+.05)],(XW+.10,0,ZK-.12),18,'black') for y in(.13,.66)]
    c=(.72,2.25,ZW+.12)
    for s,z in((1,ZW),(-1,ZO)):   # lanterns by the doors
        x=.80 if s>0 else .74;q=(x,1.98,z+s*.13);B(.03,.03,.14,(x,2.10,z+s*.07),'black');t.lathe([(0,.0),(.055,.0),(.075,.18),(.02,.25),(0,.25)],(x,1.84,z+s*.13),8,'lampg');t.lathe([(0,.17),(.09,.17),(.03,.26),(0,.27)],(x,1.84,z+s*.13),8,'black')
def inside(put,g,RMS,OUT,Y0,HH,cuts):   # oak overhead: one great beam and its joists downstairs, rafters and purlins under the thatch
    WD='oak#7d6650'
    for r in(0,2):
        x0,x1=PLAN['rooms'][r][2:4];m=g((r,4),WD);y=H1;vic.bx(m,WD,x1-x0-.01,.20,.22,((x0+x1)/2,y-.10,0))
        n=round((x1-x0)/.52)
        for i in range(n):x=x0+(x1-x0)*(i+.5)/n;[vic.bx(m,WD,.085,.10,D-.12,(x,y-.05,s*(D/2+.05))) for s in(-1,1)]
    m=g((1,4),WD)
    for z in(1.45,2.45):vic.bx(m,WD,2.69,.10,.10,(0,H1-.05,z))
    for r in(3,4):
        x0,x1=PLAN['rooms'][r][2:4];m=g((r,4),WD);n=round((x1-x0)/.62)
        for i in range(n):vic.bx(m,WD,.08,.09,2.47,(x0+(x1-x0)*(i+.5)/n,HL-.045,(ZL-3.42)/2))
    zc=D-(HU-KN);yt=U+HU
    for r in(7,8,9,10,11,12):
        q=PLAN['rooms'][r];x0,x1,z0,z1=q[2:6];m=g((r,4),WD);n=max(1,round((x1-x0)/1.5))
        for s in(-1,1):
            if not z0-.01<=s*D<=z1+.01:continue
            vic.bx(m,WD,x1-x0-.01,.12,.13,((x0+x1)/2,yt-.06,s*(zc-.05)))
            for i in range(n):x=x0+(x1-x0)*(i+.5)/n;strut(m,WD,(x,yt-(HU-KN)+.02,s*(D-.05)),(x,yt-.02,s*(zc-.06)),(1,0,0),.10,.10)
        for i in range(n):
            x=x0+(x1-x0)*(i+.5)/n;a=max(z0,-zc);b=min(z1,zc)
            if r!=7 or 1:vic.bx(m,WD,.10,.10,b-a-.01,(x,yt-.05,(a+b)/2))
REG=dict(n='Thatched cottage',model='Thatched cottage',style='English cottage',look=0,after='mill',heat='rad()',tp="[('bt_porc','#f6f1e6')]",ent=['porch',0,4.6,0],
 note='Look at the roof from the street: the thatch lifts over each bedroom window like an eyelid. The ridge on top is a separate block of straw with a scalloped edge, pinned down with split hazel rods.',
 hs=dict(sky='sky2',yr=1650,sz='Large',r0=0,d='Thick whitewashed walls under a deep roof of straw, roses over the porch and a garden full of flowers. A sitting room with a hearth big enough to sit inside, a stone-floored kitchen with a larder, a book room, three bedrooms under the rafters and a vaulted cellar.'),
 lot="""n='Thatched cottage',D=16.4,gy=.30,dx=9.9,px=0,front=(0,5.6),drive=(1.0,1.4),ground='lawn',yard='cotta',edger=0,lab=18.2,letter='mblack',
  body=[(-6.44,6.44,-6.04,3.44),(-7.2,-6.44,-1.05,1.05),(-7.3,-6.44,-2.5,-.95),(6.44,7.06,-1.1,.2)],flat=[(-1.28,1.28,3.44,5.22),(-.81,.81,-7.06,-6.04)],
  step=[(-.85,.85,5.22,5.57,-.02,-.30),(-.65,.65,-7.41,-7.06,-.30,-.02)],
  low=[(-1.42,-1.14,3.5,5.2,0,.47),(1.14,1.42,3.5,5.2,0,.47)],path=[(0,9.0),(0,7.4),(0,5.5)],back=[(0,-9.6),(0,-8.4),(0,-7.3)],wstep=[(-.85,.85,5.1,7.0),(-.65,.65,-9.0,-6.9)],edge=[(-6.44,6.44,-6.04,3.44),(-1.42,1.42,3.44,5.22),(-.81,.81,-7.06,-6.04)],
  lamps=[(.80,1.95,3.57,.5)],park=[('car_classic',9.9,1.2,'#5f7a66',0,.0)]""",
 yard="")
if __name__=='__main__':
    x=np.linspace(-XE,XE,9);print(np.round(roof(x,np.zeros(9)),2),np.round(roof(np.array([FC,-2.,0.,FT]),np.full(4,ZE)),2),len(PLAN['rooms']))
