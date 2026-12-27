"""The mountain lodge, 1936: round logs on a stone base, a tall window under the front gable, a big stone chimney, a deck that looks down over the winding road"""
import numpy as np,make as K,vic
from math import pi
from ext import *
FLO=(.46,.33,.22);TIL=(.56,.55,.52);CON=(.50,.48,.45);DEC=(.40,.29,.20);G=0;EXT=11;WOOD='pine';U=2.75;H0=5.1
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=2.45:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
TW_=[(-5.55,-4.25),(-3.83,-2.53),(-2.11,-.81)]   # the three tall windows
PLAN=dict(H=H0,tx=.085,u0=.73,hdri='je_gray_park',style='lodge',rail='pine',ground=1,gy=-.5,lot=[0,0,9,9.5],path=[1.7,0,8.6],foot=[0,0,7.2,7.6],rooms=[
 R('great','Great room',-6.36,.2,-4.16,4.16,FLO,.35,G,H0),R('kitchen','Kitchen',2.72,6.36,.4,4.16,FLO,.6),R('hall','Hall',.32,2.6,-4.16,4.16,FLO,.1),R('mud','Mud room',2.72,6.36,-1.5,.28,(.42,.41,.39),.4),
 R('bath','Bathroom',2.72,4.6,-4.16,-1.62,TIL,.3),R('mech','Furnace room',4.72,6.36,-4.16,-1.62,CON,.2),R('landing','Upstairs landing',.32,2.6,-4.16,4.16,FLO,.1,U,H0-U),R('bed','Main bedroom',2.72,6.36,.4,4.16,FLO,.6,U,H0-U),
 R('bunk','Bunk room',2.72,6.36,-4.16,-1.3,FLO,.5,U,H0-U),R('bathu','Upstairs bathroom',2.72,4.98,-1.18,.28,TIL,.4,U,H0-U),R('closet','Closet',5.1,6.36,-1.18,.28,FLO,.4,U,H0-U),
 R('porch','Front deck',-6.5,6.5,4.34,6.7,DEC,.2,G,2.5),R('stoop','Side steps',6.5,7.95,-1.5,.1,(.50,.48,.44),-.6,G,2.5),R('patio','Back terrace',-6.2,.2,-7.2,-4.34,(.50,.48,.44),pi-.3,G,2.5)],
 win=[(0,2,a,b,lo,hi,1) for a,b in TW_ for lo,hi in((.30,2.35),(2.62,4.55))]+[(0,1,-3.35,-2.25,.9,2.2,2),(0,1,2.25,3.35,.9,2.2,2),(1,2,3.7,5.4,1.08,2.1,2),(1,3,1.5,2.9,1.08,2.1,2),(4,0,3.3,4.0,1.35,2.1,1),(5,3,-3.4,-2.7,1.35,2.1,1),
  (6,2,.95,1.95,.75,1.95,1),(6,0,1.0,1.9,.75,1.95,1),(7,2,3.6,5.5,.7,1.95,2),(7,3,1.5,3.0,.7,1.95,2),(8,0,3.7,5.4,.8,1.95,2),(8,3,-3.4,-2.1,.8,1.95,1),(10,3,-.75,-.15,1.2,1.95,1)],
 doors=[(0,2,1.45,3.15,2.2),(1,2,1.5,3.0,2.2),(2,3,-1.35,-.5,2.08),(2,4,-3.6,-2.75,2.08),(3,5,4.95,5.8,2.08),(6,7,1.6,2.45,2.05),(6,8,-3.75,-2.9,2.05),(6,9,-1.0,-.2,2.05),(7,10,5.3,6.1,2.05),(2,11,1.2,2.2,2.15),(3,12,-1.2,-.3,2.08),(0,13,-4.1,-2.1,2.2)],
 over=[(6,0,1.5,3.9,U,H0-.25)],
 out={11:(0,5),12:(1,5),13:(2,5)},bare=[],sky=[],stairs=[dict(a=2,b=6,x0=.32,x1=1.30,z0=-2.7,z1=.9,ax=1,s=-1,n=14,well=[.32,1.30,-2.7,.55],rail=1)])
# a den dug into the hill, its stair under the one going up
PLAN['rooms'].append(R('cellar','Downstairs den',.32,6.36,-4.16,4.16,(.44,.36,.28),-.5,-2.7,2.35))
PLAN['stairs'].append(dict(a=14,b=2,x0=.32,x1=1.30,z0=-2.7,z1=.6,ax=1,s=-1,n=13,well=[.32,1.30,-2.7,.2],rail=1,under=1))
X0,X1,Z0,Z1=-6.5,6.5,-4.3,4.3;ZD=6.7;EV=5.3;SL=.55;GY=-.5;GF=GY-1.3;OV=.65;CX=-3.18;HW=3.32
RY=EV+Z1*SL;RC=EV+HW*SL;ZA=(RY-RC)/SL;GG=HW+OV;CZ=6.70 if 0 else Z1+.95;CHZ=(-1.05,1.05)
hy=np.hypot(1,SL)
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT)
    for w,a,b,at in((0,X0,X1,Z0),(1,Z0,Z1,X0),(2,X0,X1,Z1),(3,Z0,Z1,X1)):s.wall(w,3,a,b,GF,-.06,at);s.wall(w,0,a,b,-.06,EV,at)
    d=(Z1+OV);xl,xr=X0-.6,X1+.6;L=xr-xl;D=d*hy;xa=CX-xl;s.slope((xl,RY,0),(1,0,0),L,(0,-d*SL,-d),D,(0,1,-SL))
    for p in([(0,0),(xa,0),(xa,ZA*hy),(0,D)],[(xa,0),(L,0),(L,D),(xa+GG,D),(xa,ZA*hy)]):s.slope((xl,RY,0),(1,0,0),L,(0,-d*SL,d),D,(0,1,SL),p)
    l=CZ-ZA;Dg=GG*hy
    for q in(1,-1):s.slope((CX,RC,ZA),(0,0,1),l,(q*GG,-GG*SL,0),Dg,(q*SL,1,0),[(0,0),(l,0),(l,Dg),(GG,Dg)])
    for w,x in((1,X0),(3,X1)):s.wall(w,1,Z0,Z1,EV,RY,x,[(0,RY-EV),(Z1-Z0,RY-EV),((Z1-Z0)/2,0)])
    s.wall(2,1,CX-HW,CX+HW,EV,RC,Z1,[(0,RC-EV),(2*HW,RC-EV),(HW,0)])
    # the roof over the front door, the stone under the deck, the side steps and the terrace
    s.slope((.30,2.98,Z1+.01),(1,0,0),X1+.3-.30,(0,-.36,2.72),np.hypot(.36,2.72),(0,2.72,.36))
    s.wall(2,3,X0,X1,GF,-.10,ZD);s.wall(1,3,Z1,ZD,GF,-.10,X0);s.wall(3,3,Z1,ZD,GF,-.10,X1)
    s.wall(3,3,-1.5,.1,GF,-.05,7.95);s.wall(0,3,X1,7.95,GF,-.05,-1.5);s.wall(2,3,X1,7.95,GF,-.05,.1)
    s.wall(0,3,-6.2,.2,GF,-.05,-7.2);s.wall(1,3,-7.2,Z0,GF,-.05,-6.2);s.wall(3,3,-7.2,Z0,GF,-.05,.2)
    # the chimney, stone from the ground to well over the ridge
    a,b=CHZ;x=X0-.62;top=3.3
    s.wall(1,3,a,b,GF,top,x);s.wall(0,3,x,X0,GF,top,a);s.wall(2,3,x,X0,GF,top,b);a,b=-.62,.62;s.wall(1,3,a,b,top,RY+1.05,x);s.wall(3,3,a,b,RY-.2,RY+1.05,X0+.12);s.wall(0,3,x,X0+.12,top,RY+1.05,a);s.wall(2,3,x,X0+.12,top,RY+1.05,b)
def log(m,mat,a,b,r,n=9,r2=None,cap=True):   # a round log from a to b
    a,b=np.array(a,float),np.array(b,float);r2=r2 or r;d=b-a;d/=np.linalg.norm(d);u=np.cross(d,(0,1,0) if abs(d[1])<.9 else (1,0,0));u/=np.linalg.norm(u);v=np.cross(d,u);t=np.arange(n+1)*2*pi/n
    c=np.cos(t)[:,None]*u+np.sin(t)[:,None]*v;l=np.linalg.norm(b-a);P=np.r_[a+c*r,b+c*r2];N=np.r_[c,c];UV=np.r_[np.c_[t*r,np.zeros(n+1)],np.c_[t*r,np.full(n+1,l)]];F=[]
    for i in range(n):F+=[[i,i+1,i+n+2],[i,i+n+2,i+n+1]]
    P,N,F=list(P),list(N),F
    if cap:
        for q,rr,s in((a,r,-1),(b,r2,1)):k=len(P);P+=[q+w*rr for w in c[:-1]];N+=[d*s]*n;UV=np.r_[UV,np.c_[np.cos(t[:-1]),np.sin(t[:-1])]*rr];F+=[[k,k+i,k+i+1] if s<0 else [k,k+i+1,k+i] for i in range(1,n-1)]
    P,N,F=np.array(P),np.array(N),np.array(F);x=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=np.where(((x*N[F].mean(1)).sum(1)<0)[:,None],F[:,::-1],F);m.add(mat,P,F,UV,N=N)
def rail(m,p,q,y=0,h=.98):   # posts, two rails and thin poles between them, all round wood
    p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);n=max(1,round(L/1.75));at=lambda t,yy:(*(p+(q-p)*t)[:1],y+yy,(p+(q-p)*t)[1])
    for i in range(n+1):log(m,'pine',at(i/n,0),at(i/n,h+.10),.062,8)
    log(m,'pine',at(0,h-.03),at(1,h-.03),.048,8);log(m,'pine',at(0,.14),at(1,.14),.036,7);k=round(L/.145)
    for i in range(1,k):
        if min(abs(i/k-j/n) for j in range(n+1))*L>.07:log(m,'pine',at(i/k,.14),at(i/k,h-.04),.016,5,cap=False)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;C=g(EXT,'pine')
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at);n=2 if W>1.2 else 1
        for q in(a-.05,b+.05):bar(w,q,(lo+hi)/2,at,.03,.11,hi-lo+.04,.06)
        bar(w,c,hi+.07,at,.04,W+.34,.14,.08);bar(w,c,lo-.05,at,.055,W+.30,.07,.13)
        for i in range(1,n):bar(w,a+W*i/n,(lo+hi)/2,at,-.066,.045,hi-lo,.036)
        if hi-lo>1.5:bar(w,c,lo+(hi-lo)*.62,at,-.066,W,.04,.036)
        else:bar(w,c,(lo+hi)/2,at,-.066,W,.03,.036)
    for w,a,b,lo,hi,at in doors:
        for q in(a-.06,b+.06):bar(w,q,(lo+hi)/2,at,.03,.12,hi-lo,.06)
        bar(w,(a+b)/2,hi+.08,at,.04,b-a+.36,.16,.08);bar(w,(a+b)/2,-.021,at,-.07,b-a+.02,.05,.17)
    # logs that cross at the corners: every other end sticks out past the wall
    n=int((EV+.06)/.24)
    for x,e in((X0,-1),(X1,1)):
        for z,f in((Z0,-1),(Z1,1)):
            for i in range(n):
                y=.06+.24*i;l=.34+.05*((i*7+int(x+z))%3)
                if i%2:log(C,'pine',(x-e*.10,y,z-f*.075),(x+e*l,y,z-f*.075),.112,9)
                else:log(C,'pine',(x-e*.075,y,z-f*.10),(x-e*.075,y,z+f*l),.112,9)
    # rafters' ends, boards along the gables, timbers in the gables
    for x in(X0-.57,X1+.57):t.rakex(0,Z1+OV,RY,SL,x,.24,.07)
    t.rake(CX,GG,RC,SL,CZ-.03,.24,.07)
    for x in np.arange(X0+.15,X1,.92):log(C,'pine',(x,EV-.01+.0*SL,Z0+.1),(x,EV-(OV-.06)*SL-.10,Z0-OV+.06),.07,7)
    for x in np.arange(1.35,X1,.92):log(C,'pine',(x,EV-.01,Z1-.1),(x,EV-(OV-.06)*SL-.10,Z1+OV-.06),.07,7)
    for x,z,f in((X0-.42,0,1),(X1+.42,0,-1)):
        for q in(-1,1):log(C,'pine',(x,RY-.30,0),(x,EV-.12,q*(Z1+.25)),.085,8)
        log(C,'pine',(x,EV+.25,-3.2),(x,EV+.25,3.2),.09,8);log(C,'pine',(x,EV+.25,0),(x,RY-.3,0),.075,8)
        for z_ in(-3.2,0,3.2):log(C,'pine',(x-(.42 if x>0 else -.42),EV+.25 if z_ else RY-.36,z_),(x+(.14 if x>0 else -.14),EV+.25 if z_ else RY-.36,z_),.08,8)
    z=CZ-.22
    for q in(-1,1):log(C,'pine',(CX,RC-.28,z),(CX+q*(HW+.22),EV-.18,z),.10,9);log(C,'pine',(CX+q*(HW-.0),EV-.02,Z1-.05),(CX+q*(HW-.0),EV-.02,z+.16),.10,9);log(C,'pine',(CX+q*(HW),0,z-.06),(CX+q*(HW),EV-.10,z-.06),.135,11,.115);log(C,'pine',(CX+q*1.45,EV+.18,z),(CX+q*.10,RC-.62,z),.065,8)
    log(C,'pine',(CX-HW-.2,EV+.10,z),(CX+HW+.2,EV+.10,z),.115,10);log(C,'pine',(CX,EV+.1,z),(CX,RC-.25,z),.085,8);log(C,'pine',(CX,RC-.30,Z1-.05),(CX,RC-.30,CZ+.06),.10,9)
    B(X1-X0+1.1,.12,.30,(0,RY+.0,0));B(.26,.10,CZ-ZA,(CX,RC+.0,(CZ+ZA)/2))   # caps along the ridges
    # the deck: boards' edge, log posts under the entry roof, railings
    for y,h,d in((-.045,.09,.05),):B(X1-X0+.08,h,d,(0,y,ZD+.02));[B(d,h,ZD-Z1+.05,(x,y,(Z1+ZD)/2)) for x in(X0-.02,X1+.02)]
    for x in(.62,3.45,6.36):log(C,'pine',(x,0,ZD-.16),(x,2.52,ZD-.16),.115,11,.105)
    log(C,'pine',(.36,2.52,ZD-.16),(X1+.24,2.52,ZD-.16),.10,9)
    for x in np.arange(.55,X1+.2,.72):log(C,'pine',(x,2.86,Z1),(x,2.52,ZD+.02),.055,7)
    B(6.5,.14,.05,(3.55,2.55,ZD+.31),'ext')
    e=ZD-.10;rail(C,(X0+.10,e),(.62,e));rail(C,(2.72,e),(X1-.12,e));rail(C,(X0+.10,Z1+.12),(X0+.10,e));rail(C,(X1-.12,Z1+.12),(X1-.12,e))
    for x in(.78,2.58):rail(C,(x,e),(x,e)) if 0 else None
    log(C,'pine',(2.72,0,e),(2.72,1.08,e),.062,8);t.steps(.92,2.52,ZD,1,2)
    # side steps with a rail, the terrace's edge
    B(1.32,.05,1.62,(7.30,-.025,-.70),'ext') if 0 else None;t.steps(6.75,7.85,.1,1,2);rail(C,(7.86,-1.42),(7.86,.04));rail(C,(6.62,-1.42),(7.86,-1.42))
    log(C,'pine',(7.86,0,-1.42),(7.86,2.35,-1.42),.07,8);log(C,'pine',(7.86,0,.02),(7.86,2.35,.02),.07,8);log(C,'pine',(7.86,2.35,-1.6),(7.86,2.35,.2),.07,8)
    for q in range(3):log(C,'pine',(X1-.02,2.72,-1.5+.76*q),(8.0,2.34,-1.5+.76*q),.05,7)
    a=np.arctan(.36/1.5);B(1.72,.05,1.98,(7.30,2.62,-.70),'black',rz=-a)
    t.steps(-1.6,.0,-7.2,-1,2)
    # stone cap and two clay pots on the chimney; a lantern by each door
    x=(X0-.62+X0+.12)/2;B(.92,.12,1.44,(x,RY+1.10,0),'ext');[t.lathe([(.0,0),(.13,0),(.11,.30),(.13,.32),(.09,.34),(.0,.34)],(x,RY+1.15,q*.32),12,'brickt') for q in(-1,1)]
    for q in(-1,1):B(.74,.10,.46,(X0-.31,3.33,q*.84),'ext')
    for w,c,at in((2,2.62,Z1),(2,.78,Z1),(3,.02,X1),(0,-1.8,Z0)):p=t.pt(w,c,1.86,at,.10);B(.12,.20,.12,p,'black');B(.17,.03,.17,(p[0],1.98,p[2]),'black');p=t.pt(w,c,2.02,at,.05);B(.03 if w!=3 else .10,.03,.10 if w!=3 else .03,p,'black')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r]
        for w in range(4):
            al=w in(0,2);lo,hi=(x0,x1) if al else (z0,z1);x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.12,.02,(x+p)/2,.06,.01)
                x=k
    m=g((0,4),'pine');sl=lambda m,x0,x1,z0,z1,ya,xb,s:vic.bx(m,'pine',np.hypot(abs(xb-x0),H0-ya)+.06,.03,z1-z0,((x0+xb)/2,(ya+H0)/2+.015,(z0+z1)/2),rz=s*np.arctan2(H0-ya,abs(xb-x0)),r=.002,seg=.7)
    # great room: the ceiling slants down on both sides, log trusses across, log posts between the windows
    c=(-6.36+.2)/2
    for z in(-3.0,-.6,1.8):
        log(m,'pine',(-6.36,3.62,z),(.2,3.62,z),.135,12);log(m,'pine',(c,3.62,z),(c,H0,z),.10,10)
        for q in(-1,1):log(m,'pine',(c+q*3.2,3.70,z),(c+q*.75,H0-.06,z),.115,11);log(m,'pine',(c+q*.08,3.95,z),(c+q*1.25,4.62,z),.07,9);[log(g((0,4),'black'),'black',(c+q*3.02,3.62,z+f*.139),(c+q*3.02,3.62,z+f*.150),.05,8) for f in(-1,1)]
    log(m,'pine',(c,H0-.02,-4.16),(c,H0-.02,4.16),.13,12)
    for x in(-6.27,-4.04,-2.32,.11):log(m,'pine',(x,0,4.09),(x,H0-.02,4.09),.10,10)
    log(m,'pine',(-6.36,2.485,4.10),(.2,2.485,4.10),.105,10)
    for x in(-6.27,.11):log(m,'pine',(x,0,-4.07),(x,H0-.02,-4.07),.09,10)
    for r,xs in((1,(3.4,4.54,5.68)),(3,(3.4,4.54,5.68))):   # round beams under the rooms upstairs
        for x in xs:log(g((r,4),'pine'),'pine',(x,2.39,RMS[r][4]),(x,2.39,RMS[r][5]),.085,9)
    for z in(1.6,2.9,-3.4):log(g((2,4),'pine'),'pine',(.32,2.39,z),(2.6,2.39,z),.08,9)
    for r,xs in((7,(3.7,5.4)),(8,(3.7,5.4))):
        for x in xs:log(g((r,4),'pine'),'pine',(x,H0-.06,RMS[r][4]),(x,H0-.06,RMS[r][5]),.085,9)
