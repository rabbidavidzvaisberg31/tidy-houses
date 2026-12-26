"""The tiny house, 2010s: one tall room, a kitchen under a sleeping loft, a porch, all of it on a trailer"""
import numpy as np,make as K,vic
from math import pi
from ext import *
FLO=(.62,.50,.36);TIL=(.62,.64,.62);CON=(.52,.49,.45);G=0;EXT=5;WOOD='oak';U=2.4
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=2.2:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
PLAN=dict(H=3.7,tx=.05,u0=.73,hdri='je_gray_park',style='tiny',ground=1,gy=-.62,lot=[0,.8,2.4,6.6],path=[.8,0,7.0],foot=[0,.8,1.8,5.2],rooms=[
 R('living','Living room',-1.5,1.5,1.0,4.2,FLO,-.35,G,3.7),R('kitchen','Kitchen',-1.5,1.5,-1.9,.88,FLO,-.35),R('bath','Bathroom',-1.5,.35,-4.2,-2.02,TIL,.4),R('mech','Mechanical room',.47,1.5,-4.2,-2.02,CON,.1),
 R('loft','Sleeping loft',-1.5,1.5,-4.2,.88,FLO,.2,U,1.75),R('porch','Front porch',-1.64,1.64,4.34,6.1,(.47,.36,.26),.35,G,2.3)],
 win=[(0,2,-1.2,.05,.85,2.15,2),(0,2,-.75,.75,2.88,3.5,3),(0,1,1.7,3.5,.8,2.15,2),(0,3,1.5,3.7,.55,2.15,3),(1,3,-.75,.5,1.12,1.95,2),(2,1,-3.45,-2.75,1.3,1.95,1),(3,3,-3.5,-2.8,1.3,1.95,1),
  (4,0,-.7,.7,.55,1.35,2),(4,1,-3.7,-2.5,.55,1.3,2),(4,3,-3.7,-2.5,.55,1.3,2),(4,3,-1.0,.2,.55,1.3,2)],
 doors=[(0,1,-1.42,1.42,2.1),(1,2,-.62,.12,2.05),(1,3,.6,1.3,2.05),(0,5,.36,1.24,2.08)],
 over=[(4,0,-1.42,1.42,U,3.58)],
 out={5:(0,5)},bare=[],sky=[],stairs=[dict(a=1,b=4,x0=-1.5,x1=-.82,z0=-1.7,z1=.7,ax=1,s=-1,n=10,well=[-1.5,-.82,-1.7,.45],rail=1,sides='rf',box=1)])
X0,X1,Z0,Z1=-1.64,1.64,-4.34,4.34;ZP=6.1;EV=4.22;SL=.62;GY=-.62
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);ry=EV+X1*SL;gb=[(0,ry-EV),(2*X1,ry-EV),(X1,0)]
    for w,a,b,at in((0,X0,X1,Z0),(1,Z0,Z1,X0),(2,X0,X1,Z1),(3,Z0,Z1,X1)):s.wall(w,3,a,b,GY+.14,-.06,at);s.wall(w,0,a,b,-.06,2.42,at);s.wall(w,1,a,b,2.42,EV,at)
    for w,at in((0,Z0),(2,Z1)):s.wall(w,1,X0,X1,EV,ry,at,gb)
    for q in(1,-1):s.slope((0,ry,Z0-.28),(0,0,1),Z1-Z0+.56,(q*1.90,-1.90*SL,0),1.90*np.hypot(1,SL),(q*SL,1,0))
    s.slope((X0-.16,2.70,Z1+.02),(1,0,0),2*X1+.32,(0,-.40,ZP+.16-Z1),np.hypot(.40,ZP+.16-Z1),(0,ZP+.16-Z1,.40))   # the porch has its own little roof
    for w,at in((1,X0),(3,X1)):s.wall(w,3,Z1,ZP,GY+.14,-.06,at)
    s.wall(2,3,X0,X1,GY+.14,-.06,ZP)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;ry=EV+X1*SL
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at);n=max(1,round(W/.72))
        for q in(a-.045,b+.045):bar(w,q,(lo+hi)/2,at,.012,.09,hi-lo+.02,.032)
        bar(w,c,hi+.055,at,.014,W+.24,.11,.04);bar(w,c,lo-.035,at,.03,W+.24,.05,.09)
        for i in range(1,n):bar(w,a+W*i/n,(lo+hi)/2,at,-.066,.045,hi-lo,.036)
    for w,a,b,lo,hi,at in doors:
        if w!=2:continue
        for q in(a-.05,b+.05):bar(w,q,(lo+hi)/2,at,.012,.10,hi-lo,.032)
        bar(w,(a+b)/2,hi+.06,at,.014,b-a+.26,.12,.04)
    # corner boards, a belt between the boards and the shingles, boards along the roof
    for x in(X0,X1):
        for z in(Z0,Z1):s_=1 if x>0 else -1;q=1 if z>0 else -1;B(.10,EV+.06,.10,(x-s_*.03,EV/2-.03,z-q*.03))
    for w,a,b,at in((0,X0,X1,Z0),(1,Z0,Z1,X0),(2,X0,X1,Z1),(3,Z0,Z1,X1)):bar(w,(a+b)/2,2.44,at,.014,b-a+.04,.10,.035);bar(w,(a+b)/2,-.05,at,.014,b-a+.04,.10,.035)
    for z,q in((Z1+.27,1),(Z0-.27,-1)):t.rake(0,1.90,ry,SL,z,.18,.045)
    for q in(1,-1):B(.04,.14,Z1-Z0+.54,(q*1.875,ry-1.90*SL-.07,0));B(.03,.13,Z1-Z0+.5,(q*1.68,EV-.06,0))
    B(.14,.05,Z1-Z0+.58,(0,ry+.01,0),'black')   # ridge cap
    for z in np.arange(Z0-.1,Z1+.2,.42):   # standing seams on the metal roof
        for q in(1,-1):a=np.arctan(SL);l=1.90*np.hypot(1,SL);B(l,.028,.022,(q*.95,ry-.95*SL+.012,z),rz=-q*a)
    # porch: floor boards along the edge, two posts, a rail, its little roof
    B(2*X1+.08,.13,.04,(0,-.075,ZP+.015));[B(.04,.13,ZP-Z1,(x,-.075,(ZP+Z1)/2)) for x in(X0-.015,X1+.015)]
    for x in(X0+.10,X1-.10):B(.11,2.20,.11,(x,1.10,ZP-.10));B(.17,.04,.17,(x,2.14,ZP-.10))
    B(2*X1+.1,.14,.10,(0,2.22,ZP-.10))
    for x in(X0-.10,X1+.10):a=np.arctan(.40/(ZP+.16-Z1));B(.04,.13,np.hypot(.40,ZP+.16-Z1),(x,2.47,(Z1+ZP+.16)/2),rx=a)
    B(2*X1+.32,.13,.035,(0,2.25,ZP+.17))
    def rail(a,b,al,at):
        ry_=0 if al else pi/2;p=(lambda u,y:(u,y,at)) if al else (lambda u,y:(at,y,u));L=b-a
        for y,h in((.93,.05),(.12,.05)):B(L,h,.06,p((a+b)/2,y),ry=ry_)
        for u in np.arange(a+.06,b,.115):B(.028,.80,.028,p(u,.52),ry=ry_)
    for x in(X0+.10,X1-.10):rail(Z1+.02,ZP-.15,False,x)
    rail(X0+.15,.22,True,ZP-.10);B(.09,1.02,.09,(.24,.51,ZP-.10));rail(1.32,X1-.15,True,ZP-.10);B(.09,1.02,.09,(1.33,.51,ZP-.10))
    t.steps(.28,1.32,ZP+.03,1,3)
    # the trailer: a steel frame, two axles with fenders, a hitch and jacks at the back
    for x in(X0+.06,X1-.06):
        B(.08,.14,ZP-Z0-.1,(x,GY+.10,(ZP+Z0)/2),'black')
        s_=1 if x>0 else -1
        for z in(-.55,.35):
            a=(s_*1.70,GY+.33,z);tyre=[(.17,-.09),(.30,-.10),(.33,-.07),(.335,0),(.33,.07),(.30,.10),(.17,.09)];hub=[(0,-.05),(.12,-.05),(.17,-.075),(.175,.0),(.17,.075),(.12,.05),(0,.05)]
            for P_,mt in((tyre,'black'),(hub,'steel')):
                P,F,U_=K.lathe(P_,20);P=np.array(P)[:,[1,0,2]];(t.g(t.r,mt)).add(mt,P+np.array(a),F[:,::-1],U_)
        B(.24,.03,1.72,(s_*1.72,GY+.72,-.10),'black');[B(.24,.03,.34,(s_*1.72,GY+.61,z),'black',rx=q*.75) for z,q in((.86,1),(-1.06,-1))]
    B(.10,.10,1.3,(0,GY+.14,Z0-.6),'black');B(.12,.62,.12,(0,GY+.31,Z0-1.05),'black');B(.26,.03,.26,(0,GY+.02,Z0-1.05),'black')
    for q in(1,-1):B(.07,.08,1.15,(q*.42,GY+.14,Z0-.5),'black',ry=-q*.72)
    # stovepipe: out through the wall behind the stove, then up past the eave
    P,F,U_=K.lathe([(0,.0),(.08,.0),(.08,3.45),(.15,3.47),(.15,3.51),(.02,3.61),(0,3.61)],14);t.g(t.r,'black').add('black',P+np.array((X0-.13,1.50,3.9)),F,U_);B(.10,.12,.12,(X0-.04,1.61,3.9),'black')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r]
        for w in range(4):
            al=w in(0,2);lo,hi=(x0,x1) if al else (z0,z1);x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.08,.014,(x+p)/2,.04,.007)
                x=k
    for r,n in((0,4),(1,4),(4,6)):   # beams across the ceilings
        x0,x1,z0,z1=RMS[r][2:6];m=g((r,4),'oak')
        for i in range(n):vic.bx(m,'oak',x1-x0,.10,.08,((x0+x1)/2,Y0[r]+HH[r]-.05,z0+(z1-z0)*(i+.5)/n)) if not(r==1 and i<n) else None
    # the wall of drawers and doors under the steps
    m=g((1,5),'oak');k=g((1,5),'black')
    n=10;ri=U/(n+1);td=2.4/n
    for i in range(0,n,2):
        z=.7-td*(i+1);h=ri*(i+1)-.03
        if h<.12:continue
        vic.bx(m,'oak',.022,h-.02,td*2-.012,(-.835,h/2,z));vic.bx(k,'black',.014,.012 if h<.7 else .14,.10 if h<.7 else .012,(-.815,h-.10 if h<.7 else h*.55,z if h<.7 else z+.18))
