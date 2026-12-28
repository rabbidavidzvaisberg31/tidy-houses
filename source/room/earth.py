"""A house built into a hillside: five vaulted rooms side by side look out through glass arches, a skylit gallery and a round library lie behind them under the ground, and grass runs over it all. Our own design; people have built with earth on the roof for thousands of years."""
import numpy as np,make as K,vic
from math import pi,sin,cos,hypot,sqrt,atan2
from ext import *
import vault,arches
OAK=(.58,.42,.28);STO=(.55,.52,.47);TIL=(.62,.46,.36);G=0;EXT=15;WOOD='oak';H=2.4;GY=-.30
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
# the five vaults: from, to, front, where the curve springs, its crown
BAY={0:(-13.2,-8.87,4.3,2.15,3.05),1:(-8.75,-2.25,6.0,2.2,3.9),2:(-2.13,1.13,4.6,2.3,3.0),3:(1.25,7.15,5.6,2.2,3.7),4:(7.27,11.3,4.1,2.15,3.0)}
ZB,ZG,ZR,ZK=-1.0,-2.9,-3.02,-5.9   # back of the vaults, back of the gallery, front and back of the rooms behind it
def arc(b):x0,x1,_,ys,yc=BAY[b];h=(x1-x0)/2;r=(h*h+(yc-ys)**2)/(2*(yc-ys));return (x0+x1)/2,h,r,yc-r
def aty(b,x,o=0.):c,h,r,y=arc(b);x=np.asarray(x,float);return y+np.sqrt(np.maximum((r+o)**2-(x-c)**2,0))
def barrel(b,n=9):   # its ceiling as a row of long flat boards that touch the curve
    c,h,r,y=arc(b);t=np.arcsin(h/r)*np.linspace(-1+1/n,1-1/n,n);s,k=np.sin(t),np.cos(t);return [(-u/v,0.,y+(r+u*c)/v) for u,v in zip(s,k)]
LX,LZ,LH=-4.1,-5.62,2.6;LR=hypot(LH,.75);LS,LC,OR=2.42,4.35,.86   # the round library: its dome, and the round eye of glass on top
def dome(out=0.,n=24):
    yc=(LC*LC-LS*LS-LR*LR)/(2*(LC-LS));r=LC-yc;t0=np.arcsin(OR/r);t1=np.arcsin(LR/r);k=5;V=[(0.,0.,yc+(r+out)*cos(t0))]
    for i in range(k):
        t=t0+(t1-t0)*(i+.5)/k
        for j in range(n):a=2*pi*(j+.5)/n;s,c=sin(t),cos(t);V.append((-s*cos(a)/c,-s*sin(a)/c,yc+(r+out)/c+s*(cos(a)*LX+sin(a)*LZ)/c))
    return V
r2=lambda c,o,w:(c+o-w/2,c+o+w/2)
C1,C0,C3,C4,CH=-5.5,-11.035,4.2,9.285,-.5
SKY=[(5,-9.25,-8.35,-2.75,-1.95),(5,-2.64,-1.74,-2.75,-1.95),(5,.74,1.64,-2.75,-1.95),(5,6.76,7.66,-2.75,-1.95),(7,-12.1,-11.2,-5.1,-4.2),(9,-8.75,-7.85,-5.1,-4.2),(12,4.2,5.1,-5.1,-4.2),(13,6.9,7.8,-5.1,-4.2)]
PLAN=dict(H=H,tx=.08,u0=.73,hdri='je_gray_park',style='earth',midrail=False,rail='oak',ground=1,gy=GY,lot=[-3.7,-3,34,28],path=[-.5,0,12],foot=[-1,-2,14,9],clip=99.,cliptop=.02,rooms=[
 R('main','Main bedroom',-13.2,-8.87,ZB,4.3,OAK,.25,G,3.05),R('living','Living room',-8.75,-2.25,ZB,6.0,OAK,.2,G,3.9),R('hall','Entrance hall',-2.13,1.13,ZB,4.6,STO,.1,G,3.0),R('kitchen','Kitchen and dining room',1.25,7.15,ZB,5.6,OAK,-.2,G,3.7),R('two','Guest bedroom',7.27,11.3,ZB,4.1,OAK,-.3,G,3.0),
 R('gal','Skylit gallery',-10.2,8.9,ZG,ZB-.12,STO,pi/2),R('dress','Dressing room',-13.2,-10.32,ZG,ZB-.12,OAK,pi/2),R('mbath','Main bathroom',-13.2,-9.9,ZK,ZR,TIL,.2),R('lib','Round library',LX-LH,LX+LH,LZ-LH,LZ+LH,OAK,0,G,4.35),R('study','Study',-9.78,-6.82,ZK,ZR,OAK,.2),
 R('root','Root cellar and pantry',-1.38,1.3,ZK,ZR,STO,0),R('mech','Mechanical room',1.42,3.3,ZK,ZR,(.6,.59,.57),0),R('craft','Pottery room',3.42,5.88,ZK,ZR,TIL,0),R('bath','Bathroom',6.0,8.9,ZK,ZR,TIL,.2),R('laun','Mudroom and laundry',9.02,11.3,ZK,ZB-.12,STO,pi/2),
 R('porch','Front court',-2.02,1.02,4.74,6.9,STO,.1,G,2.6),R('terr','Kitchen terrace',1.3,7.1,5.74,8.3,STO,.1,G,2.6),R('sporch','Side step',11.44,12.8,-3.0,-1.3,STO,-pi/2,G,2.6)],
 win=[(0,2,*r2(C0,0,2.8),.5,2.62,3),(1,2,*r2(C1,0,4.2),.35,3.25,4),(2,2,*r2(CH,-.86,.5),.1,2.1,1),(2,2,*r2(CH,.86,.5),.1,2.1,1),(2,2,*r2(CH,0,1.8),2.24,2.74,2),(3,2,2.1,5.2,.9,2.1,3),(3,2,2.1,6.3,2.2,2.98,3),(4,2,*r2(C4,0,2.6),.5,2.6,3),(4,3,.6,2.4,.8,2.0,2),(14,3,-5.2,-3.9,1.1,2.05,2)],
 doors=[(0,5,-9.95,-9.1,2.05),(0,6,-12.4,-11.55,2.05),(6,7,-12.4,-11.55,2.05),(1,5,-6.6,-4.2,2.1),(1,2,2.3,4.1,2.1),(2,5,-1.4,.4,2.1),(2,3,2.0,3.8,2.1),(3,5,3.2,5.2,2.1),(4,5,7.4,8.2,2.05),
  (5,8,LX-.6,LX+.6,2.12),(5,9,-9.2,-8.35,2.05),(5,10,-.45,.4,2.05),(5,11,2.1,2.95,2.05),(5,12,4.4,5.25,2.05),(5,13,7.2,8.05,2.05),(5,14,-2.45,-1.6,2.05),
  (2,15,CH-.5,CH+.5,2.1),(3,16,5.3,6.3,2.1),(14,17,-2.6,-1.7,2.05)],
 out={15:(5,),16:(5,),17:(5,)},bare=[],sky=SKY,stairs=[],round={8:dict(flat=.75)},
 vault={**{b:dict(p=barrel(b)) for b in BAY},8:dict(p=dome(),open=[0])})
# ---------- the hill: how high the grass lies over every spot (y, from the floor), and where there is any
X0,X1,Z0=-19.1,11.74,-17.3;OV=.30
FR=[(-9.01,4.44),(-1.99,6.14),(.99,4.74),(7.41,5.74),(99,4.24)]   # up to x: the face of the front wall there
sm=lambda t:.5-.5*np.cos(pi*np.clip(t,0,1))
def front(x):
    x=np.asarray(x,float);o=np.full(x.shape,FR[-1][1])
    for e,z in FR[-2::-1]:o=np.where(x<=e,z,o)
    return np.where(x<-13.64,4.44,o+OV)
def HM(x,z):
    x=np.asarray(x,float);z=np.asarray(z,float);k=.17;A=[np.full(np.broadcast(x,z).shape,2.56)]
    for b in BAY:c,h,r,y=arc(b);A.append(np.where(abs(x-c)<h+.35,aty(b,x,.42),1.))
    A=np.stack(np.broadcast_arrays(*A));F=k*np.log(np.exp(A/k).sum(0))
    B=3.02+.22*np.exp(-((x+1)/8)**2);d=np.hypot(x-LX,z-LZ);D=np.where(d<3.6,1,0)*0+4.60-.17*np.maximum(d-.9,0)**2;B=k*np.log(np.exp(B/k)+np.exp(np.maximum(D,-1)/k))
    t=sm((ZB+.20-z)/2.0);Y=F*(1-t)+B*t
    W=2.62*(1-sm((-6.3-z)/8.6)*1.0);W=np.where(z<-6.3,(W-GY)*1.0+GY-.0*z,W);e=np.maximum(X1-x,0);Y=np.minimum(Y,W+1.15*e)
    o=np.hypot(np.maximum(-13.5-x,0)/5.5,np.maximum(-9.4-z,0)/7.8);o=np.clip(o,0,1);f=1-(.5*o**1.7+.5*sm(o));return (Y-GY)*f+GY+.012
def inside_(x,z):x=np.asarray(x,float);z=np.asarray(z,float);return (x>X0)&(x<X1)&(z>Z0)&(z<front(x))
def turf():   # its mesh, with openings for the skylights and the eye of the library
    br=lambda lo,hi,st,cuts:np.array(sorted({round(float(v),4) for v in _fill(lo,hi,st,sorted(set(cuts)))}))
    cx=[X0,X1,-13.64]+[e for e,_ in FR[:-1]]+[v+q for _,a,b,_,_ in SKY for v,q in((a,-.10),(b,.10))]+[LX-1.2,LX+1.2]
    cz=[Z0]+sorted({z+OV for _,z in FR}|{4.44})+[v+q for _,_,_,a,b in SKY for v,q in((a,-.10),(b,.10))]+[LZ-1.2,LZ+1.2,ZB]
    xs=np.r_[br(X0,-13.64,.55,[X0,-13.64]),br(-13.64,X1,.31,[v for v in cx if v>=-13.64])[1:]];zs=np.r_[br(Z0,-7.0,.55,[Z0,-7.0]),br(-7.0,6.44,.42,[v for v in cz if v>-7.0]+[-7.0,6.44])[1:]]
    X,Z=np.meshgrid(xs,zs);P=np.stack([X,HM(X,Z),Z],-1);n=len(xs);e=.02;N=np.stack([-(HM(X+e,Z)-HM(X-e,Z))/(2*e),np.ones_like(X),-(HM(X,Z+e)-HM(X,Z-e))/(2*e)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True)
    F=[];mx,mz=(xs[1:]+xs[:-1])/2,(zs[1:]+zs[:-1])/2
    for j,z in enumerate(mz):
        for i,x in enumerate(mx):
            if not inside_(x,z) or any(a-.10<x<b+.10 and c-.10<z<d+.10 for _,a,b,c,d in SKY) or (abs(x-LX)<1.2 and abs(z-LZ)<1.2):continue
            a=j*n+i;F+=[[a,a+n,a+1],[a+1,a+n,a+n+1]] if abs(P[j,i,1]-P[j+1,i+1,1])>abs(P[j,i+1,1]-P[j+1,i,1]) else [[a,a+n,a+n+1],[a,a+n+1,a+1]]
    P,N=P.reshape(-1,3),N.reshape(-1,3);F=np.array(F);u,F=np.unique(F,return_inverse=True);return P[u],N[u],F.reshape(-1,3)
def _fill(lo,hi,st,cuts):
    c=[lo]+[v for v in cuts if lo<v<hi]+[hi];o=[lo]
    for a,b in zip(c,c[1:]):
        if b-a>1e-6:o+=list(np.linspace(a,b,max(1,int(np.ceil((b-a)/st)))+1)[1:])
    return o
def ribbon(m,mat,Q,out,w0,w1,h,C=(1,1,1)):   # a board that follows the points Q (x,y,z): out: the way it faces; from w0 to w1 in depth, h high under the line
    Q=np.array(Q,float);out=np.array(out,float);n=len(Q);t=np.gradient(Q,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);up=np.cross(np.tile(out,(n,1)),t);up*=np.sign(up[:,1:2]+1e-9);up/=np.linalg.norm(up,axis=1,keepdims=True);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]
    def sheet(A,B,nn,v):
        P=np.r_[A,B];F=[]
        for i in range(n-1):F+=[[i,i+1,n+i+1],[i,n+i+1,n+i]]
        F=np.array(F);c=np.cross(P[F[0][1]]-P[F[0][0]],P[F[0][2]]-P[F[0][0]]);nn=np.broadcast_to(nn,(n,3));F=F if c@nn[0]>0 else F[:,::-1];m.add(mat,P,F,np.c_[np.r_[L,L],np.r_[np.zeros(n),np.full(n,v)]],C,np.r_[nn,nn])
    a,b=Q+out*w1,Q+out*w1-up*h;c,d=Q+out*w0,Q+out*w0-up*h;sheet(a,b,out,h);sheet(b,d,-up,w1-w0);sheet(a,c,up,w1-w0)
    for i,s in((0,-1),(n-1,1)):
        P=np.array([a[i],b[i],d[i],c[i]]);F=np.array([[0,1,2],[0,2,3]]);nn=t[i]*s;F=F if np.cross(P[1]-P[0],P[2]-P[0])@nn>0 else F[:,::-1];m.add(mat,P,F,np.zeros((4,2)),C,np.tile(nn,(4,1)))
SPAN={0:(-13.34,-8.87),1:(-8.89,-2.11),2:(-2.13,1.13),3:(1.11,7.29),4:(7.27,11.44)};FZ={0:4.44,1:6.14,2:4.74,3:5.74,4:4.24}
CEN={0:(-12.6,-9.47,2.70),1:(-7.85,-3.15,3.28),2:(-1.75,.75,2.78),3:(1.95,6.45,3.0),4:(7.83,10.74,2.64)}   # the part of each front with the openings in it
def planes(PL,wins,doors,tw):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for b,(a,c) in SPAN.items():
        z=FZ[b];W(2,3,a,c,GY,-.05,z);p,q,h=CEN[b];W(2,0,p,q,-.05,h,z);f=lambda x:float(aty(b,np.clip(x,BAY[b][0],BAY[b][1]),.12))
        for u,v in((a,p),(q,c)):
            xs=np.linspace(u,v,6);W(2,0,u,v,-.05,3.0,z,[(0,3.05)]+[(x-u,3.0-min(f(x),2.99)) for x in xs]+[(v-u,3.05)])
        xs=np.linspace(p,q,17);t=float(max(f(x) for x in xs))+.01;W(2,0,p,q,h,t,z,[(0,t-h)]+[(x-p,t-max(f(x),h+.001)) for x in xs]+[(q-p,t-h)])
    for w,x,z0,z1 in((1,-8.89,4.42,6.14),(3,-2.11,4.72,6.14),(1,1.11,4.72,5.74),(3,7.29,4.22,5.74)):W(w,3,z0,z1,GY,-.05,x);W(w,0,z0,z1,-.05,2.34,x)
    W(3,3,-6.04,4.24,GY,-.05,11.44);W(3,0,-6.04,4.24,-.05,2.40,11.44)
    zs=np.linspace(-15.4,-6.04,14);t=2.41;W(3,0,-15.4,-6.04,GY-.05,t,11.44,[(0,t-GY+.05)]+[(z+15.4,t-max(float(HM(11.6,z))-.12,GY-.04)) for z in zs]+[(9.36,t-GY+.05)])
    xs=np.linspace(-18.6,-13.34,14);t=2.60;W(2,0,-18.6,-13.34,GY-.05,t,4.44,[(0,t-GY+.05)]+[(x+18.6,t-max(float(HM(x,4.40))+.04,GY-.04)) for x in xs]+[(5.26,t-GY+.05)])
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;ST='ext';CD='cedar';BL='black'
    P,N,F=turf();g(EXT,'turf').add('turf',P,F,P[:,[0,2]],(1,1,1),N)
    # the face of each vault: a curved beam, then the edge of the earth over it
    for b,(a,c) in SPAN.items():
        z=FZ[b];hw=BAY[b];xs=np.linspace(a if b else a-.0,c,25);Q=[(x,float(HM(x,z+OV-.01))-.035,z) for x in xs];ribbon(g(EXT,CD),CD,Q,(0,0,1),-.02,OV+.02,.30)
        ribbon(g(EXT,BL),BL,[(x,y+.075,q) for x,y,q in Q],(0,0,1),OV-.01,OV+.035,.11)
    for q,x,z0,z1 in((-1,-9.01+.12,4.74,6.14+OV+.02),(1,-1.99-.12,5.04,6.14+OV+.02),(-1,.99+.12,5.04,5.74+OV+.02),(1,7.41-.12,4.54,5.74+OV+.02)):
        zs=np.linspace(z0-.3,z1,6);Q=[(x,float(HM(x+q*.10,min(z,z1-.1)))-.035,z) for z in zs];ribbon(g(EXT,CD),CD,Q,(q,0,0),-.02,.14,.30);ribbon(g(EXT,BL),BL,[(x_,y+.075,z) for x_,y,z in Q],(q,0,0),.13,.155,.11)
    zs=np.linspace(-14.6,4.24+OV+.02,40);Q=[(11.44,float(HM(11.70,z))-.035,z) for z in zs];ribbon(g(EXT,CD),CD,[q for q in Q if q[2]>-6.3],(1,0,0),-.02,OV+.02,.30);ribbon(g(EXT,BL),BL,[(x,y+.075,z) for x,y,z in Q],(1,0,0),OV-.01,OV+.035,.11);ribbon(g(EXT,'stonec'),'stonec',[(x,y+.02,z) for x,y,z in Q if z<-6.0],(1,0,0),-.25,OV-.02,.10)
    xs=np.linspace(-18.6,-13.30,18);ribbon(g(EXT,'stonec'),'stonec',[(x,float(HM(x,4.40))+.10,4.44) for x in xs],(0,0,1),-.32,.05,.10)
    # skylights: a curb of steel up through the earth, a pane on top, plaster down to the ceiling
    for r,a,b,c,d in SKY:
        y=max(float(HM(x,z)) for x in(a-.1,b+.1) for z in(c-.1,d+.1))+.16;lo=min(float(HM(x,z)) for x in(a-.1,b+.1) for z in(c-.1,d+.1))-.15;m=g(EXT,'steel');w,l=b-a,d-c;cx,cz=(a+b)/2,(c+d)/2
        for x in(a-.06,b+.06):B(.09,y-lo,l+.21,(x,(y+lo)/2,cz),'steel')
        for z in(c-.06,d+.06):B(w+.21,y-lo,.09,(cx,(y+lo)/2,z),'steel')
        for x in(a-.045,b+.045):B(.13,.03,l+.23,(x,y+.015,cz),BL)
        for z in(c-.045,d+.045):B(w+.23,.03,.13,(cx,y+.015,z),BL)
        glass.append(('q',[(a-.01,y+.005,c-.01),(a-.01,y+.005,d+.01),(b+.01,y+.005,d+.01),(b+.01,y+.005,c-.01)]));q=g((r,4),'white')
        for V,nn in(([(a,H,c),(a,H,d),(a,y,d),(a,y,c)],(1,0,0)),([(b,H,c),(b,H,d),(b,y,d),(b,y,c)],(-1,0,0)),([(a,H,c),(b,H,c),(b,y,c),(a,y,c)],(0,0,1)),([(a,H,d),(b,H,d),(b,y,d),(a,y,d)],(0,0,-1))):
            V=np.array(V,float);f=np.array([[0,1,2],[0,2,3]]);f=f if np.cross(V[1]-V[0],V[2]-V[0])@np.array(nn)>0 else f[:,::-1];q.add('white',V,f,np.zeros((4,2)),N=np.tile(np.array(nn,float),(4,1)))
    # the eye of the library: a ring of stones round a low dome of glass
    ye=float(HM(LX,LZ))+.02;yt=dome()[0][2];t.lathe([(OR+.02,ye-.35),(1.78,ye-.35),(1.78,ye-.02),(1.62,ye+.10),(OR+.06,ye+.10),(OR+.02,ye+.06)],(LX,0,LZ),40,'stonec');t.lathe([(OR+.0,ye+.10),(OR+.10,ye+.10),(OR+.10,ye+.17),(OR,ye+.17)],(LX,0,LZ),40,BL)
    n=16;c=lambda r_,y,i:(LX+r_*cos(2*pi*i/n),y,LZ+r_*sin(2*pi*i/n));rg=[(OR+.02,ye+.16),(OR*.62,ye+.36),(.12,ye+.44)]
    for (ra,ya),(rb,yb) in zip(rg,rg[1:]):
        for i in range(n):glass.append(('q',[c(ra,ya,i+1),c(ra,ya,i),c(rb,yb,i),c(rb,yb,i+1)]))
    K_=g(EXT,BL)
    for i in range(0,n,2):
        for (ra,ya),(rb,yb) in zip(rg,rg[1:]):p,q=np.array(c(ra,ya+.01,i)),np.array(c(rb,yb+.01,i));d=q-p;K_.merge(_rod(p,q),(0,0,0))
    t.lathe([(0,ye+.43),(.15,ye+.43),(.13,ye+.48),(0,ye+.49)],(LX,0,LZ),16,BL)
    V=[];f=[];Nn=[];m=40;q=g((8,4),'white')   # plaster from the ceiling up to the glass
    for i in range(m+1):a=2*pi*i/m;V+=[(LX+OR*cos(a),yt-.02,LZ+OR*sin(a)),(LX+OR*cos(a),ye+.17,LZ+OR*sin(a))];Nn+=[(-cos(a),0,-sin(a))]*2
    for i in range(m):k=2*i;f+=[[k,k+1,k+3],[k,k+3,k+2]]
    V,f,Nn=np.array(V),np.array(f),np.array(Nn,float);f=f if np.cross(V[f[0][1]]-V[f[0][0]],V[f[0][2]]-V[f[0][0]])@Nn[0]>0 else f[:,::-1];q.add('white',V,f,np.zeros((len(V),2)),N=Nn)
    # windows: dark frames, their heads bent like the vault above
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;hh=hi-lo;m=(lo+hi)/2;t.sash(glass,w,a,b,lo,hi,at);[bar(w,q,m,at,.012,.07,hh,.05,BL) for q in(a-.03,b+.03)]
        low=lo<2.15 and not(w==2 and hi<2.2 and lo>.0 and abs(W-.5)<.01);bar(w,c,lo-.05,at,.05,W+.24,.07,.16,'stonec') if lo>.3 and lo<2.1 else bar(w,c,lo-.02,at,.012,W+.13,.05,.05,BL)
        r_=next((q for q in((C0,2.8,.36),(C1,4.2,.60),(CH,1.8,.30),(C3,4.2,.55),(C4,2.6,.34)) if w==2 and abs(q[0]-c)<.01 and abs(q[1]-W)<.01),None)
        if r_:
            rs=r_[2];R_=(W*W/4+rs*rs)/(2*rs);f=lambda x:hi-R_+sqrt(max(R_*R_-(x-c)**2,0));arches.fill(g(EXT,'stonec'),'stonec',1,at+.03,at-.14,a-.01,b+.01,hi+.02,f,9)
        else:bar(w,c,hi+.03,at,.012,W+.13,.07,.05,BL)
        n_=next((q[6] for q in PLAN['win'] if q[1]==w and abs(q[2]-a)<.02 and abs(q[4]-lo)<.05),1);[bar(w,a+W*i/n_,m,at,-.06,.045,hh,.05,BL) for i in range(1,n_)]
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;[bar(w,q,(lo+hi)/2,at,.012,.07,hi-lo,.05,BL) for q in(a-.03,b+.03)];bar(w,c,hi+.03,at,.012,b-a+.13,.07,.05,BL)
    # a slim rail along the edge of the roof, for whoever walks up there
    L_=[(-13.0,3.9),(-9.35,3.9),(-9.35,4.25),(-8.55,5.65),(-2.45,5.65),(-1.60,4.30),(.60,4.30),(1.45,5.25),(6.95,5.25),(7.85,3.75),(11.05,3.75),(11.05,-6.4)];L_=[L_[0]]+L_[1:2]+L_[3:]
    Y_=lambda x,z:float(HM(x,z));ends=[]
    for (xa,za),(xb,zb_) in zip(L_,L_[1:]):
        l=hypot(xb-xa,zb_-za);n=max(1,round(l/1.45));q=[(xa+(xb-xa)*i/n,za+(zb_-za)*i/n) for i in range(n+1)]
        for i,(x,z) in enumerate(q):
            y=Y_(x,z)
            if i<n or (xb,zb_)==L_[-1]:B(.035,1.10,.035,(x,y+.42,z),BL)
            if i:
                u,v=q[i-1];p=Y_(u,v)
                for h_,r in((.94,.013),(.62,.006),(.32,.006)):K_.merge(_rod(np.array([u,p+h_,v]),np.array([x,y+h_,z]),r),(0,0,0))
    # the stove's chimney, up through the grass
    x,z=-8.49,2.78;lo=float(HM(x,z))-.35;B(.60,5.05-lo,.56,(x,(5.05+lo)/2,z),'stonec');B(.72,.07,.68,(x,5.085,z),BL);B(.30,.26,.28,(x,5.22,z),BL);B(.46,.05,.44,(x,5.37,z),BL)
    # courts of flat stone, one low step down, and lamps
    for x0,x1,z0,z1,q in((-2.02,1.02,4.72,6.9,1),(1.3,7.1,5.72,8.3,1)):
        [B(.05,-GY-.02,z1-z0,(x,GY/2-.01,(z0+z1)/2),'sgra') for x in(x0-.02,x1+.02)];B(x1-x0+.09,-GY-.02,.05,((x0+x1)/2,GY/2-.01,z1+.02),'sgra')
    B(.05,-GY-.02,1.75,(12.82,GY/2-.01,-2.15),'sgra');[B(1.42,-GY-.02,.05,(12.12,GY/2-.01,z),'sgra') for z in(-3.02,-1.28)]
    t.steps(-1.6,.6,6.92,1,1,'sgra');t.steps(2.6,5.8,8.32,1,1,'sgra')
    B(.34,.05,1.3,(12.99,-.15,-2.15),'sgra');B(.30,.13,1.3,(12.99,-.235,-2.15),'sgra')
def _rod(p,q,r=.014):
    d=q-p;l=np.linalg.norm(d);d/=l;a=np.cross(d,(0,1,0));a=a/np.linalg.norm(a);b=np.cross(a,d);m=K.M();k=5;V=[];N=[];F=[]
    for e in(p,q):
        for i in range(k):n=a*cos(2*pi*i/k)+b*sin(2*pi*i/k);V.append(e+n*r);N.append(n)
    for i in range(k):j=(i+1)%k;F+=[[i,j,k+j],[i,k+j,k+i]]
    V,N,F=np.array(V),np.array(N),np.array(F);F=F if np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][2]]-V[F[0][0]])@N[F[0][0]]>0 else F[:,::-1];m.add('black',V,F,np.zeros((2*k,2)),N=N);return m
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    OC='oak#e6d8bf'
    for b,n in((0,3),(1,5),(2,3),(3,4),(4,3)):   # ribs of bent oak under the vaults, standing on a rail where the curve begins
        x0,x1,zf,ys,yc=BAY[b];m=g((b,4),OC);V=np.array(barrel(b));f=lambda x:float(vault.top(V,np.array([x]),np.array([0.]))[0]);xs=np.linspace(x0+.03,x1-.03,29)
        for i in range(n):
            z=ZB+.10+(zf-ZB-.20)*i/(n-1);ribbon(m,OC,[(x,f(x)+.005,z) for x in xs],(0,0,1),-.045,.045,.13);ribbon(m,OC,[(x,f(x)+.005,z) for x in xs],(0,0,-1),-.045,.045,.13)
        for x,w in((x0+.03,1),(x1-.03,3)):vic.bx(m,OC,.06,.10,zf-ZB-.02,(x,ys-.02,(zf+ZB)/2))
    a=np.linspace(0,2*pi,73)   # the library: a ring of oak where the dome begins and another round the eye
    V=np.array(dome());rr=lambda r,y,w,h:[vic.bx(g((8,4),OC),OC,2*pi*r/48+.012,h,w,(LX+r*cos(2*pi*i/48),y,LZ+r*sin(2*pi*i/48)),ry=pi/2-2*pi*i/48) for i in range(48)]
    rr(OR+.03,V[0][2]-.035,.07,.09)
    for w in range(4):   # wooden sills under the windows
        for r,k,a_,b_,lo,hi,_ in PLAN['win']:
            if k!=w or lo<.3 or lo>2.1:continue
            x0,x1,z0,z1=PLAN['rooms'][r][2:6];c=(a_+b_)/2;W=b_-a_+.16
            vic.bx(g((r,w),OC),OC,*((W,.04,.13,(c,lo-.02,z1-.045)) if w==2 else (.13,.04,W,(x1-.045,lo-.02,c))))
    vic.bx(g((3,2),OC),OC,4.36,.13,.06,(4.2,2.15,5.6-.03))   # one beam over the kitchen window and the door
    for r,cx,W,hi,rs in((0,C0,2.8,2.62,.36),(1,C1,4.2,3.25,.60),(2,CH,1.8,2.74,.30),(3,C3,4.2,2.98,.55),(4,C4,2.6,2.6,.34)):
        z=BAY[r][2];R_=(W*W/4+rs*rs)/(2*rs);f=lambda x:hi-R_+sqrt(max(R_*R_-(x-cx)**2,0));arches.fill(g((r,2),'white'),'white',1,z+.02,z-.012,cx-W/2-.01,cx+W/2+.01,hi+.01,f,9)
REG=dict(n='Hillside house',model='Grass-roofed hillside house',style='Earth house',look=0,after='dome',heat="one(('regis',None))",tp="[('bt_porc','#efe9dc')]",ent=['porch',-.5,6.4,0],
 note='The earth over and behind this house keeps nearly the same temperature all year, so the rooms stay cool in summer and mild in winter. The oldest houses built this way are thousands of years old.',
 hs=dict(sky='sky2',yr=1995,sz='Large',r0=2,d='Five rooms under curved ceilings look out through arches of glass, and the meadow runs right over the roof: walk up the hill and stand on it. Behind them a skylit gallery leads to a pottery room and a round library with an eye of glass.',f='L'),
 lot="""n='Hillside house',D=17.8,gy=.30,dx=9.87,px=-.5,front=(-.5,7.3),drive=(4.0,1.55),ground='meadow',yard='earth',lab=6.4,letter='mblack',mound=1,
  bend=[(9.87,11.2),(10.5,9.4),(12.9,6.6),(14.6,3.4),(14.8,-1.2)],body=[],flat=[(-2.02,1.02,4.6,6.9),(1.3,7.1,5.6,8.3),(11.3,12.8,-3.0,-1.3)],
  step=[(-1.6,.6,6.9,7.2,-.02,-.30),(2.6,5.8,8.3,8.6,-.02,-.30)],
  low=[],path=[(-.5,8.4),(-.5,7.4),(-.5,6.6)],back=[(13.4,-2.15),(12.4,-2.15)],wstep=[(-1.7,.7,6.8,8.4)],edge=[(-13.0,-8.89,-9,4.44),(-8.89,-2.11,-9,6.14),(-2.12,1.12,-9,6.9),(1.11,7.29,-9,8.3),(7.2,11.44,-9,4.24),(11.4,12.85,-3.05,-1.25)],
  lamps=[(-1.9,5.0,2.0,.5),(.9,5.0,2.0,.5)],park=[('car_wagon',14.8,.6,'#4f6b52',0,.0)]""",
 yard="[]")
