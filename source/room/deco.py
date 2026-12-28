"""A streamlined house of 1937: smooth white walls that sweep round the corners, ribbon windows, a tower of glass block over the door, and a sun deck railed like a ship. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from barca import Skin
PAR=(.36,.23,.14);TER=(.62,.60,.55);LIN=(.30,.36,.36);TIL=(.62,.64,.62);G=0;EXT=17;WOOD='white';U=3.4;HA,HC=3.0,2.8;GY=-.45
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=HA:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-8.66,8.66,-5.76,5.76;L_,R_=-1.87,1.87
PLAN=dict(H=HA,tx=.10,u0=.73,hdri='lakeside',style='deco',rail='white',ground=1,gy=GY,lot=[0,0,12,9.5],path=[0,0,9.6],foot=[0,0,9.6,7.0],rooms=[
 R('hall','Entrance hall',-1.75,1.75,C,D,TER,0),R('living','Living room',R_,B_,-1.0,D,PAR,-.6),R('lounge','Radio lounge and bar',R_,B_,C,-1.12,PAR,-.5),R('dining','Dining room',A,L_,1.3,D,PAR,.6),R('kitchen','Kitchen',A,L_,-2.4,1.18,LIN,.5),R('mech','Furnace room',A,-5.7,C,-2.52,TER,.4),R('laundry','Laundry',-5.58,-3.5,C,-2.52,LIN,0),R('powder','Powder room',-3.38,L_,C,-2.52,TIL,0),
 R('landing','Upstairs landing',-1.75,1.75,C,D,PAR,pi,U,HC),R('main','Main bedroom',A,L_,1.2,D,PAR,.6,U,HC),R('dress','Dressing room',-4.4,L_,-1.7,1.08,PAR,.3,U,HC),R('mbath','Main bathroom',A,-4.52,-1.7,1.08,TIL,.4,U,HC),R('two','Second bedroom',A,-4.2,C,-1.82,PAR,.6,U,HC),R('bath2','Second bathroom',-4.08,L_,C,-3.4,TIL,.2,U,HC),R('closet2','Second bedroom closet',-4.08,L_,-3.28,-1.82,PAR,.2,U,HC),
 R('deck','Sun deck',R_,B_,C,D,TER,-.6,U,2.8),R('terrace','Terrace',1.87,7.0,-8.6,-5.9,TER,pi,G,3.0),R('porch','Front step',-1.7,1.7,5.9,7.7,TER,.1,G,3.0)],
 win=[(1,2,2.6,4.7,.75,2.5,3),(1,2,5.5,7.7,.75,2.5,3),(1,3,2.6,4.85,.75,2.5,3),(1,3,-.5,1.7,.75,2.5,3),(2,3,-4.85,-2.2,.95,2.5,3),(2,0,6.2,7.7,.95,2.5,2),(3,2,-7.7,-5.4,.75,2.5,3),(3,2,-4.6,-2.5,.75,2.5,3),(3,1,2.4,4.85,.75,2.5,3),(4,1,-1.9,.7,1.12,2.5,3),(5,0,-7.6,-6.7,1.4,2.2,1),(6,0,-5.0,-4.1,1.4,2.2,1),(7,0,-3.05,-2.2,1.35,2.2,1),
  (8,2,-.75,.75,.35,2.6,1),(9,2,-7.7,-5.4,.75,2.4,3),(9,2,-4.6,-2.5,.75,2.4,3),(9,1,2.4,4.85,.75,2.4,3),(11,1,-1.0,.4,1.25,2.35,2),(12,1,-4.85,-2.5,.75,2.4,3),(12,0,-7.7,-5.2,.75,2.4,3),(13,0,-3.4,-2.55,1.4,2.25,1),(8,0,-.7,.7,.75,2.4,2)],
 doors=[(0,1,2.7,4.3,2.4),(0,3,2.8,4.2,2.4),(0,4,-1.6,-.7,2.15),(0,7,-4.6,-3.75,2.1),(1,2,3.6,6.4,2.5),(3,4,-4.0,-3.0,2.15),(4,6,-5.0,-4.1,2.1),(5,6,-4.6,-3.7,2.1),(8,9,2.9,3.8,2.15),(8,12,-1.0,-.1,2.15) if 0 else (8,10,-.9,0,2.1),(9,10,-3.6,-2.7,2.1),(10,11,-.6,.3,2.1),(8,14,-3.0,-2.1,2.1),(12,14,-3.0,-2.1,2.1),(12,13,-4.6,-3.75,2.1),(8,15,2.7,4.1,2.3),(2,16,3.2,5.2,2.3),(0,17,-.75,.75,2.35)],
 out={15:(5,),16:(5,),17:(5,)},bare=[],sky=[],stairs=[dict(a=0,b=8,x0=.65,x1=1.75,z0=-2.4,z1=2.4,ax=1,s=-1,n=19,well=[.65,1.75,-2.4,2.0],rail=1,frame='white')])
# the basement
import base as Bs
Bs.cellar(PLAN,[('base','Cocktail lounge',-1.75,7.4,-3.4,3.2,Bs.WD,-.5,'fin'),('mech','Boiler room',-7.4,-1.87,-3.4,.6,Bs.CO,.6,'plain')],[(0,1,-1.6,-.7,2.05)],Bs.below(0,.65,1.75,-2.4,rail=1,under=1,frame='white'),('mech','stor','Trunk room'))
XA,ZA=8.99,6.09;RC=.84;FX,FZ=XA-RC,ZA-RC;XU=1.90;EV=6.32;TOP=6.80;DT=U+.44   # outer faces, the round corners, the edge of the upper floor, roof, its parapet, the parapet of the deck
def arc(cx,cz,a0,a1,off=0,n=13):
    a=np.linspace(a0,a1,n);return np.stack([cx+(RC+off)*np.cos(a),cz+(RC+off)*np.sin(a),np.cos(a),np.sin(a)],1)
def path(parts,off=0):   # the way round the house, anticlockwise seen from above, with which way is out
    P=[]
    for p in parts:
        if p=='FR':q=arc(FX,FZ,pi/2,0,off)
        elif p=='BR':q=arc(FX,-FZ,0,-pi/2,off)
        elif p=='BL':q=arc(-FX,-FZ,-pi/2,-pi,off)
        elif p=='FL':q=arc(-FX,FZ,pi,pi/2,off)
        else:q=np.array([[p[0]+p[2]*off,p[1]+p[3]*off,p[2],p[3]]],float)
        P.append(q)
    return np.concatenate(P)
F=lambda x:(x,ZA,0,1);BK=lambda x:(x,-ZA,0,-1);LF=lambda z:(-XA,z,-1,0);RT=lambda z:(XA,z,1,0)
ALLW=['FR','BR','BL','FL'];WING=[F(XU),'FR','BR',BK(XU)];UPR=[BK(XU),'BL','FL',F(XU)]
def sweep(m,mat,P,y0,y1,o0,o1,loop=False,sides='obtu',long=1.2):   # a band with a square edge that follows the wall; o0..o1 is how far it stands out
    if loop:P=np.concatenate([P,P[:1]])
    Q=[P[0]]
    for a,b in zip(P,P[1:]):n=max(1,int(np.hypot(*(b-a)[:2])//long));Q+=[a+(b-a)*k/n for k in range(1,n+1)]
    P=np.array(Q);x,z,nx,nz=P.T;at=lambda o,y:np.stack([x+nx*o,np.full(len(x),y),z+nz*o],1);N3=np.stack([nx,0*nx,nz],1);up=np.tile((0,1.,0),(len(x),1))
    for s,(p,q,n) in dict(o=(at(o1,y0),at(o1,y1),N3),b=(at(o0,y0),at(o1,y0),-up),t=(at(o1,y1),at(o0,y1),up),u=(at(o0,y1),at(o0,y0),-N3)).items():
        if s not in sides:continue
        k=len(x);V=np.concatenate([p,q]);i=np.arange(k-1);T=np.concatenate([np.c_[i,i+1,i+k+1],np.c_[i,i+k+1,i+k]]);e=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);NN=np.concatenate([n,n]);T=np.where(((e*NN[T[:,0]]).sum(1)<0)[:,None],T[:,::-1],T);m.add(mat,V,T,np.zeros((len(V),2)),N=NN)
def pipe(m,mat,P,y,o,r,n=8,loop=False,long=9.):
    if loop:P=np.concatenate([P,P[:1]])
    x,z,nx,nz=P.T;a=np.arange(n+1)*2*pi/n;V=np.stack([(x+nx*o)[:,None]+nx[:,None]*r*np.cos(a),np.broadcast_to(y+r*np.sin(a),(len(x),n+1)),(z+nz*o)[:,None]+nz[:,None]*r*np.cos(a)],-1);N=np.stack([nx[:,None]*np.cos(a),np.broadcast_to(np.sin(a),(len(x),n+1)),nz[:,None]*np.cos(a)],-1);i=np.arange(V.shape[0]*(n+1)).reshape(-1,n+1);p,q,s,t=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();T=np.concatenate([np.c_[p,q,s],np.c_[p,s,t]]);V=V.reshape(-1,3);N=N.reshape(-1,3);e=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);T=np.where(((e*N[T[:,0]]).sum(1)<0)[:,None],T[:,::-1],T);m.add(mat,V,T,np.zeros((len(V),2)),N=N)
def plate(m,mat,Q,y0,y1):   # an outline (x,z) with thickness, lying flat
    Q=np.array(Q,float);n=len(Q);c=Q.mean(0);j=np.arange(n);j2=(j+1)%n
    for y,s in((y1,1),(y0,-1)):
        V=np.r_[np.c_[Q[:,0],np.full(n,y),Q[:,1]],[[c[0],y,c[1]]]];T=np.c_[j,j2,np.full(n,n)];e=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]])[:,1]*s;T=np.where((e<0)[:,None],T[:,::-1],T);m.add(mat,V,T,np.zeros((n+1,2)),N=np.tile((0,float(s),0),(n+1,1)))
    d=np.roll(Q,-1,0)-np.roll(Q,1,0);N=np.c_[d[:,1],0*d[:,0],-d[:,0]];N/=np.linalg.norm(N,axis=1,keepdims=True);N*=np.sign((N[:,[0,2]]*(Q-c)).sum(1)).mean();R_=max(1,round((y1-y0)/.5));V=np.concatenate([np.c_[Q[:,0],np.full(n,y),Q[:,1]] for y in np.linspace(y0,y1,R_+1)]);T=np.concatenate([np.r_[np.c_[j,j2,j2+n],np.c_[j,j2+n,j+n]]+n*q for q in range(R_)]);e=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);NN=np.tile(N,(R_+1,1));T=np.where(((e*NN[T[:,0]]).sum(1)<0)[:,None],T[:,::-1],T);m.add(mat,V,T,np.zeros((len(V),2)),N=NN)
def rnd_(x0,x1,z0,z1,r,sides=(1,1,1,1),n=8):   # a box seen from above with chosen corners rounded: front left, front right, back right, back left
    o=[]
    for (cx,cz,a0),s in zip(((x0,z1,pi),(x1,z1,pi/2),(x1,z0,0),(x0,z0,-pi/2)),sides):
        if not s:o.append((cx,cz));continue
        cx+=r if cx==x0 else -r;cz+=r if cz==z0 else -r;o+=[(cx+r*np.cos(a),cz+r*np.sin(a)) for a in np.linspace(a0,a0-pi/2,n)]
    return o
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);w=s.wall
    w(2,0,-FX,XU,GY,TOP,ZA);w(2,0,XU,FX,GY,DT,ZA);w(0,0,-FX,XU,GY,TOP,-ZA);w(0,0,XU,FX,GY,DT,-ZA);w(1,0,-FZ,FZ,GY,TOP,-XA);w(3,0,-FZ,FZ,GY,DT,XA);w(3,0,-ZA,ZA,U-.05,TOP,XU)
    w(1,0,-FZ,FZ,U-.05,DT,XA-.29);w(0,0,XU,FX,U-.05,DT,ZA-.29);w(2,0,XU,FX,U-.05,DT,-ZA+.29)   # inner sides of the low walls, on the deck and on the roof
    w(3,0,-FZ,FZ,EV-.05,TOP,-XA+.26);w(1,0,-ZA+.2,ZA-.2,EV-.05,TOP,XU-.24);w(0,0,-FX,XU,EV-.05,TOP,ZA-.26);w(2,0,-FX,XU,EV-.05,TOP,-ZA+.26)
    s.slope((-XA+.2,EV,-ZA+.2),(1,0,0),XU+XA-.4,(0,0,1),2*ZA-.4,(0,1,0))
    for k,a,b,at in((2,-1.7,1.7,7.7),(1,ZA,7.7,-1.7),(3,ZA,7.7,1.7),(0,1.87,7.0,-8.6),(1,-8.6,-ZA,1.87),(3,-8.6,-ZA,7.0)):w(k,3,a,b,GY,-.02,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;W_=g(EXT,'white');K_=g(EXT,'black');E_=g(EXT,'ext')
    # the round corners
    BD=[(GY-1,GY+.235),(.655,.735),(2.525,2.605),(2.985,3.05),(3.145,3.21),(3.305,3.37),(U+.655,U+.735),(U+2.425,U+2.505),(TOP-.355,TOP-.29),(TOP-.195,TOP-.13)]
    def strips(y0,y1,q):   # only what shows between the things that run across, each strip with corners of its own, so no hidden dark corner bleeds into it
        o=[];y=y0
        for a,b in [(.855,.935) if q=='BR' and k==1 else v for k,v in enumerate(BD)]:
            if b<=y0 or a>=y1:continue
            if a>y+.01:o.append((y,a))
            y=b
        return o+[(y,y1)] if y1>y+.01 else o
    def turn(P,y0,y1,off,flip=False):
        ys=np.linspace(y0,y1,max(1,round((y1-y0)/.6))+1);V=np.stack([np.broadcast_to(P[:,0]+P[:,2]*off,(len(ys),len(P))),np.broadcast_to(ys[:,None],(len(ys),len(P))),np.broadcast_to(P[:,1]+P[:,3]*off,(len(ys),len(P)))],-1);N=np.broadcast_to(np.stack([P[:,2],0*P[:,2],P[:,3]],1),V.shape).reshape(-1,3)*(-1 if flip else 1);k,n=V.shape[:2];V=V.reshape(-1,3);i=np.arange(k*n).reshape(k,n);a,b,c,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();T=np.r_[np.c_[a,b,c],np.c_[a,c,d]];e=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);T=np.where(((e*N[T[:,0]]).sum(1)<0)[:,None],T[:,::-1],T);g(EXT,'skin').add('skin',V,T,np.zeros((len(V),2)),N=N)
    for q,top,i_,y0 in(('FR',DT,.29,U-.05),('BR',DT,.29,U-.05),('BL',TOP,.26,EV-.05),('FL',TOP,.26,EV-.05)):P=path([q]);[turn(P,u,v,0) for u,v in strips(GY,top,q)];turn(P,y0,top,-i_,True)
    # copings, and three painted lines that run right round the house, with the low black base
    sweep(W_,'white',path(WING),DT-.02,DT+.06,-.33,.05);sweep(W_,'white',path(UPR),TOP-.02,TOP+.07,-.31,.05);B(.36,.09,2*ZA+.10,(XU-.10,TOP+.025,0),'white')
    for y in(2.98,3.14,3.30):sweep(E_,'ext',path(ALLW),y,y+.075,-.01,.04,loop=True,sides='obt')
    for y in(TOP-.36,TOP-.20):sweep(E_,'ext',path(UPR),y,y+.075,-.01,.04,sides='obt');B(.05,.075,2*ZA+.08,(XU+.015,y+.0375,0),'ext')
    P=path(ALLW);sweep(K_,'black',P,GY-.03,GY+.24,-.01,.03,loop=True,sides='ot')
    # ribbon windows: a shelf above and a sill below that sweep round the corner, black glass between
    for y0,parts in((0,[F(2.35),'FR',RT(-.75)]),(0,[LF(2.15),'FL',F(-2.25)]),(U,[LF(2.15),'FL',F(-2.25)]),(U,[BK(-4.95),'BL',LF(-2.25)]),(0,[RT(-1.95),'BR',BK(5.95)])):
        hi=2.5 if y0==0 else 2.4;lo=.95 if 'BR' in parts else .75;q=path(parts);sweep(W_,'white',q,y0+hi+.02,y0+hi+.11,-.02,.40);sweep(W_,'white',q,y0+lo-.10,y0+lo-.01,-.02,.10)
        c=path([next(k for k in parts if isinstance(k,str))]);e=c[[0,-1]];e=np.r_[[e[0]-[c[0,3]*.19 if 0 else 0,0,0,0]],c,[e[1]]]
        a=c[0]-(c[1]-c[0])*0;ext_=.19;d0=np.array([-c[0,3],c[0,2]]);d0*=np.sign((d0*(c[0,:2]-c[1,:2])).sum());d1=np.array([-c[-1,3],c[-1,2]]);d1*=np.sign((d1*(c[-1,:2]-c[-2,:2])).sum())
        l0=min(ext_,.19);cc=np.r_[[np.r_[c[0,:2]+d0*l0,c[0,2:]]],c,[np.r_[c[-1,:2]+d1*.14,c[-1,2:]]]];sweep(K_,'black',cc,y0+lo-.01,y0+hi+.02,-.01,.012,sides='ob' if 0 else 'o')
        for f in(1/3,2/3):sweep(W_,'white',cc,y0+lo+(hi-lo)*f-.0125,y0+lo+(hi-lo)*f+.0125,0,.035,sides='obt')
        for k in(1,7,13):p=cc[k];B(.03,hi-lo,.03,(p[0]+p[2]*.02,y0+(hi+lo)/2,p[1]+p[3]*.02),'white',ry=np.arctan2(p[2],p[3]))
    # steel windows, set back
    for w,a,b,lo,hi,at in wins:
        W=b-a;H=hi-lo;c=(a+b)/2;m=(lo+hi)/2;glass.append((w,a,b,lo,hi,at-(.09 if w>1 else -.09)));tall=w==2 and W<1.6 and H>2;o=-.075;hole=W<1.0 and H<.9
        for q in(a+.012,b-.012):bar(w,q,m,at,.05,.03,H,.30,'white')
        for q in(lo+.012,hi-.012):bar(w,c,q,at,.05,W,.03,.30,'white')
        if hole:   # a porthole: a plate with a round opening, and a rim
            n=32;th=np.arange(n+1)*2*pi/n;r=min(W,H)/2-.07;ro=np.minimum(W/2/np.maximum(np.abs(np.cos(th)),1e-6),H/2/np.maximum(np.abs(np.sin(th)),1e-6))
            for of,s in((.10,1),(-.06,-1)):
                f=lambda rr:np.stack([(c+rr*np.cos(th)),m+rr*np.sin(th)],1);I,O=f(r),f(ro);sg=(1 if w in(2,3) else -1);pt=lambda Q:np.array([t.pt(w,u,y,at,of) for u,y in Q]);V=np.r_[pt(I),pt(O)];nn=np.array((0,0,sg*s) if w in(0,2) else (sg*s,0,0),float);j=np.arange(n);T=np.r_[np.c_[j,j+1,j+n+2],np.c_[j,j+n+2,j+n+1]];e=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]])@nn;T=np.where((e<0)[:,None],T[:,::-1],T);W_.add('white',V,T,np.zeros((len(V),2)),N=np.tile(nn,(len(V),1)))
            rr=[(r-.03,-.08),(r+.05,-.08),(r+.05,.13),(r+.02,.16),(r-.03,.13)]
            o_=K.M();P_,F_,U_=K.lathe([*rr,rr[0]],n,False);o_.add('brass',P_,F_,U_);p=t.pt(w,c,m,at,0);W2=g(EXT,'brass');W2.merge(o_,p,rx=(pi/2 if w==2 else -pi/2) if w in(0,2) else 0,rz=(-pi/2 if w==3 else pi/2) if w in(1,3) else 0);bar(w,c,m,at,-.075,W-.1,.02,.02,'white');bar(w,c,m,at,-.075,.02,H-.1,.02,'white');continue
        if tall:   # glass block
            nx,ny=round(W/.19),round(H/.19)
            for i in range(1,nx):bar(w,a+W*i/nx,m,at,-.05,.022,H,.05,'white')
            for i in range(1,ny):bar(w,c,lo+H*i/ny,at,-.05,W,.022,.05,'white')
            continue
        for q in(a+.02,b-.02):bar(w,q,m,at,o,.045,H,.04,'white')
        for q in(lo+.02,hi-.02):bar(w,c,q,at,o,W,.045,.04,'white')
        for i in(1,2):bar(w,c,lo+H*i/3,at,o,W,.025,.030,'white')
        k=3 if W>1.7 else 2
        for i in range(1,k):bar(w,a+W*i/k,m,at,o,.045,H,.036,'white')
        if (w,round(lo,2)) in((1,1.12),(1,round(U+1.25,2)),(0,round(U+.75,2)),(1,round(U+.75,2)),(3,.75)):bar(w,c,lo-.055,at,.22,W+.16,.07,.16,'white')
    for w,a,b,lo,hi,at in doors:
        if w==3 or w==0:   # the wide doors to the deck and the terrace
            c=(a+b)/2
            for q in(a-.03,b+.03):bar(w,q,(lo+hi)/2,at,.0 if w==3 else .06,.06,hi-lo,.06 if w==3 else .27,'white')
            bar(w,c,hi+.035,at,.0 if w==3 else .06,b-a+.12,.07,.06 if w==3 else .27,'white')
            if w==3:Q=rnd_(XU-.02,XU+.95,a-.35,b+.35,.45,(0,1,1,0));plate(W_,'white',Q,hi+.14,hi+.24)
            else:Q=rnd_(a-.35,b+.35,-ZA-.95,-ZA+.02,.45,(0,0,1,1));plate(W_,'white',Q,hi+.12,hi+.22)
    # the tower over the door: fluted piers, glass block between them, a stepped crown
    z=ZA;hi=TOP+.55
    for s in(-1,1):
        for x,d,h in((1.02,.34,hi),(1.36,.22,hi-.35),(1.66,.12,hi-.70)):plate(E_ if x>1.6 else W_,'ext' if x>1.6 else 'white',rnd_(s*x-.17,s*x+.17,z-.12,z+d,.09,(1,1,0,0),5),GY,h)
    for x in(-.34,0,.34):plate(E_,'ext',rnd_(x-.075,x+.075,z-.02,z+.16+(.08 if x==0 else 0),.05,(1,1,0,0),4),U+2.72,hi+(.30 if x==0 else .08))
    plate(W_,'white',rnd_(-.86,.86,z-.12,z+.05,.03,(1,1,0,0),3),U+2.62,hi-.05);plate(W_,'white',rnd_(-.86,.86,z-.02,z+.16,.03,(1,1,0,0),3),U+.10,U+.34);plate(W_,'white',rnd_(-.86,.86,z-.02,z+.05,.03,(1,1,0,0),3),2.62,U+.12)
    for y,e in((2.44,0),(2.56,.10)):plate(W_ if e else E_,'white' if e else 'ext',rnd_(-1.62-e,1.62+e,z-.02,z+1.30+e,.75,(1,1,0,0),10),y,y+.11)
    for q in(-1,1):t.lathe([(0,GY),(.10,GY),(.10,GY+.06),(.055,GY+.10),(.055,2.36),(.09,2.44),(0,2.44)],(q*1.32,0,z+1.0),16,'white')   # two thin posts
    for q in(-.79,.79):bar(2,q,1.17,ZA-.19,.09,.08,2.36,.22,'white')
    for q in(-1,1):   # lamps: a stack of glass rings on each side of the door
        for i in range(4):t.lathe([(0,0),(.075,0),(.085,.03),(.085,.07),(.075,.10),(0,.10)],(q*1.02,1.75+.12*i,z+.40),14,'white' if i%2==0 else 'brass')
        t.lathe([(0,0),(.05,0),(.05,.46),(0,.46)],(q*1.02,1.76,z+.38),10,'brass')
    t.steps(-1.5,1.5,7.7,1,2,'white');t.steps(3.0,5.4,-8.6,-1,2,'white')
    # the rail of the deck, like a ship's
    P=path(WING)
    for y,r in((DT+.20,.016),(DT+.36,.016),(DT+.52,.026)):pipe(W_,'white',P,y,-.14,r)
    for q in([F(x) for x in np.arange(XU+.12,FX+.1,1.16)],[RT(z) for z in np.linspace(-FZ,FZ,9)],[BK(x) for x in np.arange(XU+.12,FX+.1,1.16)],[tuple(path(['FR'])[6])],[tuple(path(['BR'])[6])]):
        for x,z_,nx,nz in q:t.lathe([(0,DT+.05),(.045,DT+.05),(.045,DT+.07),(.017,DT+.08),(.017,DT+.52),(0,DT+.52)],(x-nx*.14,0,z_-nz*.14),8,'white')
    # a round lantern on the roof, and a flagpole
    for r,y0,y1,mt in((1.30,EV,EV+.75,'white'),(1.12,EV+.75,EV+1.05,'white'),(.92,EV+1.05,EV+1.30,'white')):t.lathe([(0,y0),(r,y0),(r,y1-.03),(r-.03,y1),(0,y1)],(.1,0,-1.0),40,mt)
    for r,y in((1.33,EV+.50),(1.33,EV+.62)):t.lathe([(r-.05,y),(r,y),(r,y+.06),(r-.05,y+.06)],(.1,0,-1.0),40,'ext')
    t.lathe([(0,EV+1.30),(.03,EV+1.30),(.016,EV+3.4),(0,EV+3.4)],(.1,0,-1.0),8,'white');t.lathe([(0,EV+3.38),(.05,EV+3.43),(.05,EV+3.47),(0,EV+3.52)],(.1,0,-1.0),12,'brass')
    # low walls with planting troughs at the terrace corners
    for x in(1.87+.0,7.0):B(.24,.52,1.7,(x+(.12 if x<3 else -.12),.24,-7.6),'white');B(.32,.07,1.78,(x+(.12 if x<3 else -.12),.52,-7.6),'ext')
COVE=[(0,-.15),(.018,-.15),(.018,-.105),(.045,-.105),(.045,-.062),(.085,-.062),(.085,-.026),(.14,-.026),(.14,0)]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];plain=q[0] in('mech','laundry')
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=(lambda y_:(lambda c,v,o:(c,y_+v,b+s*o) if al else (b+s*o,y_+v,c)));x=lo;bb=lambda mt,W,H,D,c,yy,o:vic.bx(g((r,w),mt),mt,W,H,D,(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c),ry=0 if al else pi/2)
            if not plain:vic.mold(g((r,w),'white'),'white',COVE,lo,hi,pt(y+h))
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:
                    bb('black' if not plain else 'white',p-x,.10,.020,(x+p)/2,.05,.010)
                    if not plain:bb('white',p-x,.035,.012,(x+p)/2,.1175,.006)
                x=k
        if q[0] in('living','dining','main','lounge','hall'):   # flat discs stepping down from the ceiling
            m=g((r,4),'white');R0=min(x1-x0,z1-z0)/2*(.62 if q[0]!='hall' else .72);cx=(x0+x1)/2-(0 if q[0]!='hall' else .0);cz=(z0+z1)/2+(0 if q[0]!='hall' else 3.75 if q[0]=='hall' else 0)
            for i,f in enumerate((1.,.74,.48)):plate(m,'white',[(cx+R0*f*np.cos(a),cz+R0*f*np.sin(a)) for a in np.linspace(0,2*pi,57)[:-1]],y+h-.035*(i+1),y+h-.035*i)
