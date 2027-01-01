"""A city hanok of the 1930s in Seoul: a low timber house folded round one small court, paper doors on wooden lattice, warm floors, a tall hall with its beams left bare, and a roof of grey tiles that lifts at the corners. Glass doors close the gallery along the court, as many such houses were given later. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from dome import strut
G,HH_=0,2.45;GY=-.45;L0=-.38;WOOD='oak#94765a';TW='oak#7d5f46';RF='oak#9a7c60';TIL='limest#4d5359';TIL2='limest#5d636a';MOR='limest#c9c5ba';GRA='limest#b9b2a5';PAP='paint#efe8d8';BLOCKS=True
OIL=(.72,.56,.30);MAR=(.50,.35,.21);STO=(.60,.57,.52);WHT=(.80,.79,.75);SND=(.66,.58,.46)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=HH_:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-7.2,7.2;RI=4.1;CI=3.98;CO=2.98;ZB_,ZH=-8.0,-3.78;ZC=-3.66;ZE=2.3;ZS=2.42;ZF_=7.4   # outer walls, rooms behind the galleries, the galleries, the hall's back and front, the ends of the galleries, the front rooms
VS=.52;PA=2.5+VS*(ZH-ZB_)/2
ROOMS=[R('gate','Gateway',-1.06,1.06,4.3,6.6,STO,0,L0,2.35),R('hall','Great wooden hall',-CI,CI,ZB_,ZH,MAR,pi,G,PA),
 R('main','Main bedroom',A,-RI,ZB_,ZH,OIL,.5),R('kitchen','Kitchen',A,-RI,ZC,.5,MAR,.4),R('bathb','Guest bathroom',A,-RI,.62,ZE,WHT,pi/2),R('study','Study and music room',A,-CO,ZS,ZF_,OIL,.5),
 R('two','Second bedroom',RI,B_,ZB_,ZH,OIL,-.5),R('bath','Bathroom',RI,B_,ZC,-1.2,WHT,-pi/2),R('laun','Laundry',RI,B_,-1.08,1.0,WHT,-pi/2),R('boil','Boiler closet for the warm floors',RI,B_,1.12,ZE,STO,-pi/2),R('three','Third bedroom',CO,B_,ZS,ZF_,OIL,-.5),
 R('verl','Gallery by the kitchen',-CI,-CO,ZC,ZE,MAR,pi),R('verr','Gallery by the bath',CO,CI,ZC,ZE,MAR,pi),
 R('shed','Bicycle store',-2.82,-1.18,4.3,6.6,STO,0,L0,2.35),R('shedr','Garden store',1.18,2.82,4.3,6.6,STO,0,L0,2.35),
 R('stoop','Step at the gate',-2.66,2.66,6.76,8.0,STO,.1,-.40,2.3),R('court','Court',-2.82,2.82,-3.62,4.14,SND,pi,L0,2.7),R('back','Back terrace',-2.3,2.3,-9.7,-8.16,STO,pi,L0,2.7)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['stoop'];D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi:(IX[r],w,c-b/2,c+b/2,lo,hi,1)
DOORS=[D_('gate','stoop',-.78,.78,2.05),D_('gate','court',-.86,.86,2.10),D_('gate','shed',5.05,5.85,2.0),D_('gate','shedr',5.05,5.85,2.0),
 D_('hall','court',-1.30,1.30,2.15),D_('hall','back',-.78,.78,2.10),D_('hall','verl',-3.90,-3.06,2.12),D_('hall','verr',3.06,3.90,2.12),D_('hall','main',-5.85,-4.35,2.08),D_('hall','two',-5.85,-4.35,2.08),
 D_('kitchen','verl',-2.55,-1.05,2.08),D_('bathb','verl',1.02,1.84,2.05),D_('verl','study',-3.90,-3.06,2.08),
 D_('bath','verr',-2.85,-2.03,2.05),D_('laun','verr',-.45,.37,2.05),D_('boil','verr',1.32,2.12,2.05),D_('verr','three',3.06,3.90,2.08),
 D_('verl','court',-1.45,.05,2.10),D_('verr','court',-1.45,.05,2.10)]
WIN=[W_('hall',2,-2.10,1.20,.42,2.10),W_('hall',2,2.10,1.20,.42,2.10),W_('hall',0,-2.35,1.30,.62,2.10),W_('hall',0,2.35,1.30,.62,2.10),
 W_('main',0,-5.65,1.50,.62,2.05),W_('two',0,5.65,1.50,.62,2.05),W_('main',1,-5.9,.90,1.0,2.05),W_('two',3,-5.9,.90,1.0,2.05),
 W_('kitchen',1,-1.58,1.70,1.10,2.05),W_('bathb',1,1.46,.60,1.50,2.05),W_('bath',3,-2.43,.60,1.50,2.05),W_('laun',3,-.04,.60,1.50,2.05),W_('boil',3,1.71,.36,1.55,2.05),
 W_('study',1,4.9,1.20,1.0,2.05),W_('study',2,-5.09,1.70,1.0,2.05),W_('study',3,3.30,1.10,.50,2.05),W_('three',3,4.9,1.20,1.0,2.05),W_('three',2,5.09,1.70,1.0,2.05),W_('three',1,3.30,1.10,.50,2.05),
 *[W_(r,w,c,1.70,.42,2.10) for r,w in(('verl',3),('verr',1)) for c in(-2.58,1.20)]]
PLAN=dict(H=HH_,tx=.085,u0=.73,hdri='je_gray_park',style='hanok',rail=WOOD,midrail=False,ground=1,gy=GY,lot=[0,0,10,13],path=[0,0,10],foot=[0,-.3,7.4,9],clip=99.,noclip=(IX['hall'],),rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},bare=[],sky=[],stairs=[],
 vault={IX['hall']:dict(p=[(0.,VS,2.5-VS*ZB_),(0.,-VS,2.5+VS*ZH)])})
X,CX,ZB,ZF,ZI=7.34,2.84,-8.14,7.54,-3.64;GZ0,GZ1=4.16,6.74   # faces of the walls: outer, court, back, gable ends, hall front; the gate wing
# ---- the roof: one hollow slope all round, out from the ridge to the eaves, rising towards the corners
OV,OG=.85,.62;XE,ZE_=X+OV,ZB-OV;CE,CZ=CX-OV,ZI+OV;HW=(XE-CE)/2;ZG=ZF+OG;E0=2.55;GW=(GZ1-GZ0)/2+.75;GE=1.85
prof=lambda d:.38*d+.06*d*d
def lift(x,z):
    x=np.abs(np.asarray(x,float));z=np.asarray(z,float);a=np.clip(1-np.maximum(XE-x,z-ZE_)/3.8,0,1);b=np.clip(1-(ZG-z)/3.2,0,1);return .42*a*a+.17*b*b
SF=dict(OB=lambda u,d:(u,ZE_+d),OL=lambda u,d:(-(XE-d),u),OR=lambda u,d:(XE-d,u),IB=lambda u,d:(u,CZ-d),IL=lambda u,d:(-(CE+d),u),IR=lambda u,d:(CE+d,u),GF=lambda u,d:(u,GZ1+.75-d),GB=lambda u,d:(u,GZ0-.75+d))
OUTW=dict(OB=(0,0,-1),OL=(-1,0,0),OR=(1,0,0),IB=(0,0,1),IL=(1,0,0),IR=(-1,0,0),GF=(0,0,1),GB=(0,0,-1))
def at_(k,u,d,o=0.):
    u,d=np.broadcast_arrays(np.asarray(u,float),np.asarray(d,float));x,z=SF[k](u,d);x,z=np.broadcast_arrays(x,z);return np.stack([x,(GE+prof(d) if k[0]=='G' else E0+prof(d)+lift(x,z))+o,z],-1)
def span(k,d):   # from where to where a slope runs at the distance d from its eave
    return {'OB':(-(XE-d),XE-d),'OL':(ZE_+d,ZG),'OR':(ZE_+d,ZG),'IB':(-(CE+d),CE+d),'IL':(CZ-d,ZG),'IR':(CZ-d,ZG),'GF':(-CX-.02,CX+.02),'GB':(-CX-.02,CX+.02)}[k]
def rise(x):return E0+float(prof(min(XE-abs(x),abs(x)-CE)))   # top of the roof over a wing at x
def sheet(m,mat,Q,to=(0,1,0)):   # a smooth skin over a grid of places, facing `to`
    Q=np.asarray(Q,float);a,b=Q.shape[:2];P=Q.reshape(-1,3);i=np.arange(a*b).reshape(a,b);p,q,r,t=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();F=np.concatenate([np.c_[p,q,r],np.c_[p,r,t]])
    n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=F[np.linalg.norm(n,axis=1)>1e-9];n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
    if (n@np.array(to,float)).sum()<0:F=F[:,::-1];n=-n
    N=np.zeros_like(P);[np.add.at(N,F[:,j],n) for j in range(3)];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12;U=np.c_[P[:,0]+P[:,1]*.3,P[:,2]+P[:,1]*.3];m.add(mat,P,F,U,N=N)
def crest(m,P,lay,caps=(1,1)):   # courses of tiles stacked along a line: (width, from, to, material)
    P=np.asarray(P,float);t=np.gradient(P,axis=0);t[:,1]=0;t/=np.linalg.norm(t,axis=1,keepdims=True);s=np.stack([-t[:,2],0*t[:,0],t[:,0]],1);up=np.array([0,1.,0])
    for w,a,b,mat in lay:
        q=lambda e,y:P+s*e*w/2+up*y
        for e in(1,-1):sheet(m(EXT,mat),mat,np.stack([q(e,a),q(e,b)]),tuple(s[len(s)//2]*e))
        sheet(m(EXT,mat),mat,np.stack([q(1,b),q(0,b+.025 if w>.2 else b),q(-1,b)]))
        for j,e in((0,-1),(-1,1)):
            if caps[0 if j==0 else 1]:sheet(m(EXT,mat),mat,np.stack([[q(1,a)[j],q(1,b)[j]],[q(-1,a)[j],q(-1,b)[j]]]),tuple(t[j]*e))
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;T=2.80
    for w,a,b,at in((1,ZB,ZF,-X),(3,ZB,ZF,X),(0,-X,X,ZB),(2,-X,-CX,ZF),(2,CX,X,ZF)):W(w,3,a,b,GY,.40,at);W(w,1,a,b,.40,.92,at);W(w,0,a,b,.92,T if w!=2 else 2.56,at)
    for w,a,b,at in((3,ZI,ZF,-CX),(1,ZI,ZF,CX),(2,-CX,CX,ZI)):W(w,3,a,b,GY,-.02,at);W(w,0,a,b,-.02,T,at)
    for w,at in((2,GZ1),(0,GZ0)):W(w,3,-CX,CX,GY,.02,at);W(w,0,-CX,CX,.02,2.08,at)
    for q in(-1,1):   # the two gables towards the street
        a,b=(-X,-CX) if q<0 else (CX,X);u=np.linspace(a,b,19);h=np.array([rise(x)+float(lift(x,ZF))-.13 for x in u]);y1=float(h.max())+.01
        W(2,1,a,b,2.56,y1,ZF,[(0,y1-2.56),(b-a,y1-2.56)]+[(float(p-a),float(y1-v)) for p,v in zip(u[::-1],h[::-1])])
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    # ---- tiles
    V=[];NN=[];FF=[];n0=0;CV=[];CF=[];rr=.056;pr=[(-rr,.004),(-rr*.62,rr*.72),(rr*.62,rr*.72),(rr,.004)];pn=[(-.95,.3),(-.45,.9),(.45,.9),(.95,.3)]
    for k in SF:
        w=GW if k[0]=='G' else HW;D=np.linspace(0,w,9);al=k in('OB','IB','GF','GB');nn=34 if k!='IB' and k[0]!='G' else 14
        lo,hi=span(k,0) if k in('OB','OL','OR') else span(k,w) if k[0]=='I' else span(k,0);N_=max(2,round((hi-lo)/.285));st=(hi-lo)/N_
        us=lo+st*np.arange(N_+1);sheet(g(EXT,TIL),TIL,np.stack([at_(k,np.clip(us,*sorted(span(k,d))),d) for d in D]))   # its corners lie between the round tiles, never under one: no dark blotches
        for i in range(N_):
            u=lo+st*(i+.5)
            if k=='OB':d0,d1=0,min(w,XE-abs(u))
            elif k in('OL','OR'):d0,d1=0,min(w,u-ZE_)
            elif k=='IB':d0,d1=max(0,abs(u)-CE),w
            elif k in('IL','IR'):d0,d1=max(0,CZ-u),w
            else:d0,d1=0,w
            if d1-d0<.10:continue
            d=np.r_[d0,D[(D>d0+.06)&(D<d1-.06)],d1];m_=len(d);c=at_(k,u,d);al_=np.array((1.,0,0) if al else (0,0,1.))
            P=np.stack([c+al_*o+np.array((0,h,0)) for o,h in pr],1);NV=np.broadcast_to(np.stack([al_*a+np.array((0,b,0)) for a,b in pn]),P.shape)
            j=np.arange(m_*4).reshape(m_,4)+n0;p,q,r,s=j[:-1,:-1].ravel(),j[:-1,1:].ravel(),j[1:,1:].ravel(),j[1:,:-1].ravel();f=np.concatenate([np.c_[p,q,r],np.c_[p,r,s]]);e=P.reshape(-1,3);z=f[0]-n0
            if np.cross(e[z[1]]-e[z[0]],e[z[2]]-e[z[0]])@NV.reshape(-1,3)[z[0]]<0:f=f[:,::-1]
            V.append(e);NN.append(NV.reshape(-1,3));FF.append(f);n0+=len(e)
            if d0==0:   # the round end tile at the eave
                o=np.array(OUTW[k],float);a=np.arange(8)*pi/4+pi/8;cc=c[0]+o*.012+np.array((0,.004,0));q=cc+np.cos(a)[:,None]*.064*al_+np.sin(a)[:,None]*np.array((0,.064,0));f=np.array([(0,i,i+1) for i in range(1,7)])
                if np.cross(q[1]-q[0],q[2]-q[0])@o<0:f=f[:,::-1]
                g(EXT,TIL2).add(TIL2,q,f,np.zeros((8,2)),N=np.tile(o,(8,1)))
    V=np.concatenate(V);NN=np.concatenate(NN);NN=NN/np.linalg.norm(NN,axis=1,keepdims=True);g(EXT,TIL2).add(TIL2,V,np.concatenate(FF),np.c_[V[:,0],V[:,2]],N=NN)
    # ---- under the eaves: round rafters, pale plaster between them, a board along the edge
    for k in SF:
        G_=k[0]=='G';lo,hi=span(k,0);lo2,hi2=span(k,.95);z=np.linspace(0,1,24);e=.16
        sheet(g(EXT,PAP),PAP,np.stack([at_(k,lo+(hi-lo)*z,.03,-e),at_(k,(lo+lo2)/2+((hi+hi2)/2-(lo+lo2)/2)*z,.48,-e),at_(k,lo2+(hi2-lo2)*z,.95,-e),at_(k,span(k,1.7)[0]+(span(k,1.7)[1]-span(k,1.7)[0])*z,1.7,-e)]),(0,-1,0))
        sheet(g(EXT,TW),TW,np.stack([at_(k,lo+(hi-lo)*z,0,.0),at_(k,lo+(hi-lo)*z,.0,-e)]),OUTW[k]);sheet(g(EXT,TW),TW,np.stack([at_(k,lo+(hi-lo)*z,0,-e),at_(k,lo+(hi-lo)*z,.035,-e)]),(0,-1,0))
        N_=round((hi-lo)/.36)
        for i in range(N_):
            u=lo+(hi-lo)*(i+.5)/N_;d1=.92
            if k=='OB':d1=min(d1,XE-abs(u))
            elif k in('OL','OR'):d1=min(d1,u-ZE_)
            if d1<.25:continue
            P=at_(k,u,[.07,d1],-e-.036);strut(g(EXT,RF),RF,P[0],P[1],np.array((0,1.,0)),.07,.075)
    for q in(-1,1):   # the big corner rafters, and the boards under the gable ends
        P=np.array([(q*(XE-.10),E0+.42-.24,ZE_+.10),(q*(X-.05),E0+prof(OV)+float(lift(X,ZB))-.25,ZB+.05)]);strut(g(EXT,TW),TW,P[0],P[1],np.array((0,1.,0)),.13,.17)
        x=q*np.linspace(CE,XE,25);y=np.array([rise(v) for v in x])+lift(x,ZG-.02);f=lambda o,z:np.stack([x,y+o,np.full(25,z)],1)
        sheet(g(EXT,PAP),PAP,np.stack([f(-.15,ZF-.05),f(-.15,ZG-.03)]),(0,-1,0));sheet(g(EXT,TW),TW,np.stack([f(.0,ZG+.02),f(-.34,ZG+.02)]),(0,0,1));sheet(g(EXT,TW),TW,np.stack([f(-.34,ZG+.02),f(-.34,ZG-.05)]),(0,-1,0));sheet(g(EXT,TW),TW,np.stack([f(-.0,ZG-.05),f(-.34,ZG-.05)]),(0,0,-1));sheet(g(EXT,TIL),TIL,np.stack([f(.02,ZG+.045),f(-.05,ZG+.045)]),(0,0,1));sheet(g(EXT,TIL),TIL,np.stack([f(.02,ZG+.045),f(.02,ZG-.04)]))
        # ---- ridges: along the wing, over the hall's corner, down the gable and out to the corner
        xr=(XE+CE)/2;zr=ZE_+HW;LAY=[(.25,-.06,.09,TIL2),(.19,.09,.125,MOR),(.23,.125,.20,TIL),(.19,.20,.225,MOR),(.25,.225,.29,TIL2)];z=np.linspace(ZG+.02,zr,18);crest(g,np.stack([np.full(18,q*xr),E0+prof(HW)+lift(xr,z)+.16*np.clip(1-(ZG-z)/2.4,0,1)**2,z],1),LAY)
        s=np.linspace(0,1,10);h=np.stack([q*(xr+(XE-.05-xr)*s),0*s,zr+(ZE_+.05-zr)*s],1);h[:,1]=E0+prof(HW*(1-s))+lift(h[:,0],h[:,2])+.10*np.clip(s-.55,0,1)**2*5;crest(g,h,LAY[:3],(0,1))
        for a in(1,-1):d=np.linspace(HW-.14,.9,8);xx=q*((CE+d) if a>0 else (XE-d));crest(g,np.stack([xx,E0+prof(d)+lift(xx,ZG-.30)+.05*np.linspace(0,1,8)**3,np.full(8,ZG-.30)],1),LAY[:3],(0,1))
        # the gutter of tiles in the inner corner
        s=np.linspace(0,1,8);c=np.stack([q*(CE+HW*s),CZ-HW*s],1);o=np.array((q*1,1))/np.sqrt(2)*.16;Q=[]
        for e in(-1,0,1):xz=c+o*e;Q.append(np.stack([xz[:,0],E0+prof(np.clip(np.maximum(np.abs(xz[:,0])-CE,CZ-xz[:,1]),0,HW))+lift(xz[:,0],xz[:,1])+(.075 if e else .03),xz[:,1]],1))
        sheet(g(EXT,TIL),TIL,np.stack(Q))
    x=np.linspace(-(XE+CE)/2,(XE+CE)/2,16);zr=ZE_+HW;crest(g,np.stack([x,E0+prof(HW)+lift(x,zr),np.full(16,zr)],1),LAY,(0,0))
    x=np.linspace(-2.62,2.62,15);crest(g,np.stack([x,GE+prof(GW)+.05*(x/2.6)**4,np.full(15,(GZ0+GZ1)/2)],1),LAY)
    # ---- posts and beams
    P=.15
    def post(w,u,at,y0=-.02,y1=2.72,p=P):bar(w,u,(y0+y1)/2,at,.010,p,y1-y0,.07,WOOD);bar(w,u,(y0+GY)/2+.0,at,.022,p+.10,y0-GY,.10,GRA) if y0>GY+.05 and y0<.1 else None
    def beam(w,a,b,at,y,h=.16,o=.012):bar(w,(a+b)/2,y,at,o,b-a,h,.072,WOOD)
    for w,at,L in((1,-X,(ZB+.07,-5.0,-3.72,.56,2.36,ZF-.07)),(3,X,(ZB+.07,-5.0,-3.72,-1.14,1.06,2.36,ZF-.07))):
        for u in L:post(w,u,at,.94)
        beam(w,ZB,ZF,at,2.62);beam(w,ZB,ZF,at,.945,.07);beam(w,ZB,ZF,at,2.20,.09)
    for u in(-X+.07,-4.04,-1.30,1.30,4.04,X-.07):post(0,u,ZB,.94 if abs(u)>1.5 else -.02)
    beam(0,-X,X,ZB,2.62);beam(0,-X,X,ZB,2.20,.09);beam(0,-X,-3.1,ZB,.945,.07);beam(0,3.1,X,ZB,.945,.07)
    for q in(-1,1):
        for u in(CX+.07,(X+CX)/2-1.05,(X+CX)/2+1.05,X-.07):post(2,q*u,ZF,.94,2.56)
        a,b=sorted((q*CX,q*X));beam(2,a,b,ZF,2.56,.18,.016);beam(2,a,b,ZF,.945,.07);beam(2,a,b,ZF,2.19,.08);c=(a+b)/2;bar(2,c,2.95,ZF,.012,.15,.62,.06,WOOD)
        for e in(-1,1):bar(2,c+e*.98,2.86,ZF,.012,.11,.42,.05,WOOD)
        w,at=(3,-CX) if q<0 else (1,CX)
        for u in(ZI+.02,-1.58,.19,2.36,4.10,ZF-.07):post(w,u,at)
        beam(w,ZI,ZF,at,2.62);beam(w,ZI,2.36,at,2.24,.10);beam(w,ZI,-1.45,at,.02,.10);beam(w,.05,GZ0,at,.02,.10)
    for u in(-CX+.07,-1.42,1.42,CX-.07):post(2,u,ZI)
    beam(2,-CX,CX,ZI,2.62);beam(2,-CX,CX,ZI,2.26,.10);beam(2,-CX,-1.3,ZI,.02,.10);beam(2,1.3,CX,ZI,.02,.10)
    for w,at in((2,GZ1),(0,GZ0)):
        for u in(-CX+.07,-.94 if w==2 else -.95,.94 if w==2 else .95,CX-.07):post(w,u,at,L0+.02,2.0,.16)
        beam(w,-CX,CX,at,1.97,.16);beam(w,-CX,-1.0,at,.86,.08);beam(w,1.0,CX,at,.86,.08)
    # ---- windows: wooden lattice before the glass, close upright bars tied by three groups of cross bars
    for w,a,b,lo,hi,at in wins:
        n=2 if b-a>.7 else 1;s=1 if w>1 else -1;glass.append((w,a,b,lo,hi,at-s*.10));crt=(w in(1,3) and abs(at)<3 and at*(-1 if w==3 else 1)>0 and a<2.1) or (w==2 and abs(at-ZI)<.05);c=(a+b)/2
        for u in(a-.04,b+.04):bar(w,u,(lo+hi)/2,at,.012,.08,hi-lo+.16,.075,WOOD)
        bar(w,c,hi+.04,at,.014,b-a+.16,.08,.08,WOOD);bar(w,c,lo-.04,at,.022,b-a+.20,.08,.10,WOOD)
        for i in range(n):
            p=a+(b-a)*i/n;q=a+(b-a)*(i+1)/n;W=q-p;o=-.052;m=(p+q)/2
            for u in(p+.022,q-.022):bar(w,u,(lo+hi)/2,at,o,.044,hi-lo,.032,TW)
            for y in(lo+.024,hi-.024):bar(w,m,y,at,o,W,.048,.032,TW)
            H=hi-lo
            if crt:
                k=2
                for j in range(1,k+1):bar(w,p+W*j/(k+1),(lo+hi)/2,at,o,.016,H,.018,TW)
                for y in(.16,.46,.5+.28):bar(w,m,lo+H*y,at,o,W,.016,.018,TW)
            else:
                k=max(3,round(W/.085))
                for j in range(1,k):bar(w,p+W*j/k,(lo+hi)/2,at,o,.012,H,.016,TW)
                for y0,c_ in((.14,3),(.5,5 if H>.7 else 3),(.86,3)):
                    for j in range(c_):bar(w,m,lo+H*y0+(j-(c_-1)/2)*.055,at,o,W,.012,.018,TW)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;gt=lo<-.1;big=w==2 and at>GZ1-.05
        for u in(a-.05,b+.05):bar(w,u,(lo+hi)/2+.03,at,.012,.10,hi-lo+.06,.08,WOOD)
        bar(w,c,hi+.055,at,.014,b-a+.20,.11,.085,WOOD);bar(w,c,lo-.014,at,-.06,b-a+.02,.03,.17,GRA if gt else WOOD)
    # a long stepping stone before every door of the court, flags across it, a stone at the back door
    st=lambda w_,d_,x,z,h=.19,y=L0:B(w_,h,d_,(x,y+h/2-.004,z),GRA)
    st(2.5,.44,0,ZI+.27);[st(.44,1.6,q*(CX-.27),-.70) for q in(-1,1)];st(1.7,.44,0,ZB-.27)
    rs=np.random.RandomState(7)
    for z in np.arange(-2.75,3.9,.66):
        for x in(-.36,.36):w_,d_=.64+rs.rand()*.06,.56+rs.rand()*.06;B(w_,.03,d_,(x,L0+.006,z),GRA if rs.rand()<.6 else 'limest#a9a296')
    for q in(-1,1):
        for x in(1.10,1.72):B(.54,.03,.62,(q*x,L0+.006,-.77),GRA)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];fine=n in('main','two','three','study','verl','verr','kitchen','hall');hw=2.5 if n=='hall' else h
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),WOOD);x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:vic.bx(m,WOOD,p-x,.09 if fine else .07,.016,pt((x+p)/2,.045 if fine else .035,.008),ry=ry)
                x=k
            if n in('bath','bathb','laun','boil'):continue
            vic.bx(m,WOOD,hi-lo,.15,.050,pt((lo+hi)/2,hw-.075,.025),ry=ry)   # the plate the roof rests on
            if fine:vic.bx(m,WOOD,hi-lo,.06,.030,pt((lo+hi)/2,2.20,.015),ry=ry)
            for u in(lo+.065,hi-.065):vic.bx(m,WOOD,.13,hw-.15,.034,pt(u,(hw-.15)/2,.017),ry=ry)
        if n in('verl','verr'):   # bare rafters across the gallery
            m=g((r,4),RF)
            for u in np.arange(z0+.25,z1-.1,.36):vic.bx(m,RF,x1-x0,.07,.075,((x0+x1)/2,y+h-.035,u))
        if n in('kitchen',):
            m=g((r,4),WOOD)
            for u in(z0+(z1-z0)/3,z0+2*(z1-z0)/3):vic.bx(m,WOOD,x1-x0,.16,.15,((x0+x1)/2,y+h-.08,u))
        if n=='hall':   # the open roof: two great beams, a short post and a second beam on each, purlins, round rafters
            m=g((r,4),WOOD);m2=g((r,4),RF);zc=(z0+z1)/2;top=lambda z:2.5+VS*min(z-z0,z1-z)
            for xb in(-1.42,1.42):
                z=np.linspace(z0-.0,z1+.0,13);K.tube(m,WOOD,np.stack([np.full(13,xb),2.44+.13*np.sin(np.linspace(0,pi,13)),z],1),.135,14);yb=2.44+.13
                for e in(-1.05,1.05):vic.bx(m,WOOD,.17,top(zc+e)-.16-yb-.06,.17,(xb,(yb+.08+top(zc+e)-.16)/2,zc+e))
                y2=top(zc+1.05)-.20;K.tube(m,WOOD,np.array([(xb,y2,zc-1.25),(xb,y2,zc),(xb,y2,zc+1.25)]),.10,12);vic.bx(m,WOOD,.15,PA-.18-y2,.30,(xb,(y2+PA-.18)/2,zc));vic.bx(m,WOOD,.16,.10,.52,(xb,y2+.13,zc))
            for z,dy in((zc,.22),(zc-1.05,.17),(zc+1.05,.17)):K.tube(m,WOOD,np.array([(x0,top(z)-dy,z),(0,top(z)-dy,z),(x1,top(z)-dy,z)]),.085,12)
            a=np.arctan(VS);L=(zc-z0)
            for x in np.arange(x0+.18,x1-.05,.36):
                for e in(1,-1):K.tube(m2,RF,np.array([(x,2.5-.035+.0,(z0 if e>0 else z1)),(x,(2.5+PA)/2-.035,(z0 if e>0 else z1)+e*L/2),(x,PA-.035,zc)]),.045,8)
REG=dict(n='Seoul courtyard hanok',model='Seoul courtyard hanok',style='Seoul hanok',look=2,after='tokyo',heat='AC',tp="[('bt_wood',None)]",ent=['gate',0,5.9,0],
 note='The house folds round its court, and every room looks inward. Paper doors slide on wooden tracks, floors are warmed from below, and the wooden hall stays open to the roof.',
 hs=dict(sky='sky2',yr=1935,sz='Large',d='A city house in Seoul, South Korea, of the kind builders put up in whole lanes in the 1930s: one story of timber, clay and grey roof tiles round a single small court. The tall hall has a wooden floor and bare beams. The other rooms have warm floors, made for sitting and sleeping close to the ground, and doors of paper on wooden lattice.'),
 lot="""n='Seoul courtyard hanok',D=17.6,gy=.45,dx=9.9,px=0,front=(0,9.0),drive=(-1.5,1.4),ground='lawn',yard='hanok',lab=9.4,letter='black',
  body=[(-7.36,7.36,-8.16,7.56)],flat=[(-2.84,2.84,7.5,8.0),(-2.3,2.3,-9.7,-8.16)],step=[],low=[],
  path=[(0,8.6),(0,8.0)],back=[],wstep=[],edge=[(-7.38,7.38,-8.18,7.58),(-2.35,2.35,-9.74,-8.16)],
  lamps=[(-1.5,7.1,1.5,.5),(1.5,7.1,1.5,.5)],park=[('car_hatch',9.9,0.6,'#8fa3a8',0,.0)]""",
 yard="('binga',7.9,-6.6,P/2),('binre',7.9,-5.8,P/2),('binco',7.9,-5.0,P/2),('gmetr',7.5,-2.6,P/2),('acout',5.6,-8.7,P)")
