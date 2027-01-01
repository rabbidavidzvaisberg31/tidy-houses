"""An earthen town house from the inland delta of the Niger, about 1900: a front of rounded earth pillars, a vestibule where the owner of the house works and greets people, a court with every ground-floor room round it, and upstairs a long room to the street and a terrace over the back rooms. Our own design in the manner of the river towns."""
import numpy as np,make as K,vic
from math import pi,sin,cos
from ext import *
from oasis import beams,rod_
GY=-.15;Y1=3.15;H0,H1=2.85,2.8;RT=Y1+H1+.24;PT=RT+.52;TP=Y1+1.06;RC_=RT+.20;WOOD='oak#7d5a3a';DK='oak#5c4029';PLM='oak#8f7048';ER='skin'
FLR=(.56,.44,.32);TER=(.56,.42,.30);WHT=(.78,.72,.60)
A,B_,ZB_,ZF_=-5.4,5.4,-6.9,6.6;CL,CR,CB,CF=-1.9,2.5,-3.3,3.06;WL,WR=CL-.14,CR+.14;FZ=3.2;BZ=CB-.14
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=0,h=H0:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
ROOMS=[R('entry','Vestibule',-1.5,1.5,FZ,ZF_,FLR,pi),R('shop','Tailor\'s workshop',A,-1.62,FZ,ZF_,FLR,pi/2),R('store','Storeroom and pump room',1.62,B_,FZ,ZF_,FLR,-pi/2),
 R('sit','Sitting room',A,WL,-1.1,CF,FLR,-pi/2),R('bath','Bathroom and laundry',A,WL,CB,-1.22,WHT,-pi/2),R('stair','Stairs',WR,B_,CB,CF,FLR,0),
 R('kitchen','Kitchen',A,-.3,ZB_,BZ,FLR,pi/2),R('kids','Children\'s room',-.18,B_,ZB_,BZ,FLR,-pi/2),
 R('salon','Long room over the street',A,1.5,FZ,ZF_,TER,pi/2,Y1,H1),R('study','Study',1.62,B_,FZ,ZF_,TER,-pi/2,Y1,H1),R('main','Main bedroom',A,WL,-1.1,CF,TER,-pi/2,Y1,H1),R('bathu','Upstairs bathroom',A,WL,CB,-1.22,WHT,-pi/2,Y1,H1),R('stairu','Top of the stairs',WR,B_,CB,CF,TER,pi,Y1,H1),
 R('front','Doorstep',-1.5,1.5,ZF_+.14,7.9,FLR,.1,0,3.0),R('court','Court',CL,CR,CB,CF,FLR,0,0,3.0),R('terr','Roof terrace',A,B_,ZB_,BZ-.02,TER,0,Y1,3.0),R('back','Garden steps',-3.9,-2.3,ZB_-1.04,ZB_-.14,FLR,pi,0,3.0)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['front'];D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi:(IX[r],w,c-b/2,c+b/2,lo,hi,1)
DOORS=[D_('entry','front',-.62,.62,2.25),D_('entry','shop',4.35,5.25,2.05),D_('entry','store',4.35,5.25,2.05),D_('entry','court',.25,1.25,2.2),D_('sit','court',.15,1.15,2.1),D_('bath','court',-2.75,-1.95,2.05),D_('stair','court',-.75,.25,2.15),D_('kitchen','court',-1.65,-.75,2.1),D_('kids','court',1.35,2.25,2.1),D_('kitchen','back',-3.55,-2.65,2.1),
 D_('salon','study',4.45,5.35,2.1),D_('salon','main',-4.9,-4.0,2.1),D_('main','bathu',-4.95,-4.15,2.05),D_('bathu','terr',-3.2,-2.4,2.05),D_('stairu','study',2.85,3.75,2.1),D_('stairu','terr',2.95,3.85,2.1)]
FW=(-4.3,-2.5,2.5,4.3)
WIN=[W_('shop',2,-4.3,.62,1.15,2.05),W_('shop',2,-2.5,.62,1.15,2.05),W_('store',2,4.3,.62,1.45,2.05),W_('store',2,2.5,.62,1.45,2.05),W_('sit',3,2.25,.8,.85,2.05),W_('kids',2,.45,.8,.95,2.05),W_('kids',0,1.3,.8,.95,2.05),W_('kids',0,3.9,.8,.95,2.05),W_('kitchen',0,-1.4,.8,1.15,2.05),W_('kitchen',0,-4.6,.8,1.15,2.05),
 *[W_('salon' if x<0 else 'study',2,x,.66,.85,2.05) for x in FW],W_('salon',2,0,.80,.85,2.10),W_('salon',0,-.55,.8,.85,2.05),W_('main',3,.45,.8,.85,2.05),W_('main',3,2.0,.8,.85,2.05),W_('bathu',3,-2.3,.6,1.25,2.05),*[W_('stairu',1,z,.7,.95,2.05) for z in(-2.2,-.3,1.6)]]
SF,ST=2.0,-2.25   # the flight: its foot and its head
PLAN=dict(H=H0,tx=.085,u0=.73,hdri='je_gray_park',style='djen',rail=WOOD,midrail=False,ground=1,gy=GY,lot=[0,0,10,12],path=[0,0,10],foot=[0,0,5.6,7],rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},
 way=[],over=[],archd={},bare=[],sky=[],stairs=[dict(a=IX['stair'],b=IX['stairu'],x0=4.40,x1=B_,z0=ST,z1=SF,ax=1,s=-1,n=17,well=[4.40,B_,ST,SF-.5],rail=1,mt=ER,frame=WOOD,flip=1)])
X=5.54;ZB,ZF=ZB_-.14,ZF_+.14;E=.36   # E: how far the finished walls stand in front of the drawn ones
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;I=.20
    W(2,0,-X,X,GY,PT,ZF);W(0,0,-X,X,GY,TP,ZB)
    for w,x in((1,-X),(3,X)):W(w,0,ZB,BZ,GY,TP,x);W(w,0,BZ,ZF,GY,PT,x)
    # the court
    W(2,1,CL,CR,-.02,TP,CB);W(0,1,CL,CR,-.02,RC_,CF);W(3,1,CB,CF,-.02,RC_,CL);W(1,1,CB,CF,-.02,RC_,CR)
    # over the back rooms: the walls of the two wings, the parapet to the court
    W(0,1,-X,CL,Y1-.02,PT,BZ);W(0,1,CR,X,Y1-.02,PT,BZ);W(0,1,CL,CR,Y1-.02,TP,BZ);W(3,1,BZ,CB,TP,RC_,CL);W(1,1,BZ,CB,TP,RC_,CR)
    W(2,1,-X,X,Y1-.02,TP,ZB+I);W(3,1,ZB,BZ,Y1-.02,TP,-X+I);W(1,1,ZB,BZ,Y1-.02,TP,X-I)
    top=lambda x0,x1,z0,z1,h:s.PL.append((EXT,22,(x0,h,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0),COL[2],[]))
    e=.06;top(-X+e,X-e,CF,ZF-e,RT);top(-X+e,CL-e,BZ+e,CF,RT);top(CR+e,X-e,BZ+e,CF,RT)
    # the roof edges seen from the roof
    W(0,1,-X,X,RT,PT,ZF-I);W(3,1,BZ,ZF,RT,PT,-X+I);W(1,1,BZ,ZF,RT,PT,X-I);W(2,1,-X,CL,RT,PT,BZ+I);W(2,1,CR,X,RT,PT,BZ+I);W(1,1,BZ,CF,RT,RC_,CL-.18);W(3,1,BZ,CF,RT,RC_,CR+.18);W(2,1,CL-.18,CR+.18,RT,RC_,CF+.18)
def lattice(bar,w,a,b,lo,hi,at,o,s=.105,mat=DK):   # a wooden screen: laths crossing on the slant inside a frame
    c,m,W,H=(a+b)/2,(lo+hi)/2,b-a,hi-lo
    for q in(a+.02,b-.02):bar(w,q,m,at,o,.04,H,.04,mat)
    for y in(lo+.02,hi-.02):bar(w,c,y,at,o,W,.04,.04,mat)
    n=max(3,round(W/s));k=max(4,round(H/s))
    for i in range(1,n):bar(w,a+W*i/n,m,at,o,.018,H,.018,mat)
    for i in range(1,k):bar(w,c,lo+H*i/k,at,o+.012,W,.018,.018,mat)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;cy=lambda mat,ab,r:rod_(g(EXT,mat),mat,*ab,r);gm=lambda mat,wh,c:B(*wh,c,mat)
    pole=lambda a,b,r,mat=PLM:K.tube(g(EXT,mat),mat,np.array([a,b],float),r,8)
    for w,a,b,lo,hi,at in wins:   # small windows behind wooden screens, a pair of shutters folded back, a sill of earth
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at,1)
        lattice(bar,w,a,b,lo,lo+(hi-lo)*.55,at,-.03)
        for q in(a-.035,b+.035):bar(w,q,(lo+hi)/2,at,.015,.07,hi-lo+.14,.06,WOOD)
        bar(w,c,hi+.035,at,.015,W+.14,.07,.06,WOOD);bar(w,c,lo-.05,at,.04,W+.26,.09,.14,ER);bar(w,c,lo+(hi-lo)*.55,at,-.03,W,.05,.05,WOOD)
        front=w==2 and at>ZF-.1
        if front or w==0 and at<ZB+.1:
            for e in(-1,1):   # shutters
                s_=c+e*(W/2+.07+W/4);bar(w,s_,(lo+hi)/2,at,.03,W/2,hi-lo,.03,WOOD)
                for y in(lo+.12,hi-.12):bar(w,s_,y,at,.052,W/2-.02,.07,.02,DK)
            bar(w,c,hi+.16,at,.05,W+.30,.10,.16,ER)   # a ledge that throws the rain clear
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a;bar(w,c,lo-.021,at,-.07,W+.02,.05,.18,'limest#b89470')
        for e in(-1,1):bar(w,c+e*(W/2+.05),(lo+hi)/2,at,.018,.10,hi-lo,.06,WOOD)
        bar(w,c,hi+.06,at,.018,W+.30,.12,.07,WOOD)
    # the court: a roof of poles and palm mats gives shade in front of the back rooms
    ys=2.62;z1=CB+1.55
    for x in(CL+.16,.32,CR-.16):
        cy(PLM,((x,-.02,z1-.10),(x,ys-.10,z1-.10)),.070);B(.26,.05,.26,(x,.005,z1-.10),'limest#b89470')
    pole((CL+.02,ys-.05,z1-.10),(CR-.02,ys-.05,z1-.10),.065)
    n=9
    for i in range(n):x=CL+.14+(CR-CL-.28)*i/(n-1);pole((x,ys+.09,CB+.01),(x,ys+.03,z1+.14),.036)
    for k in range(12):zz=CB+.06+(1.60)*k/11;pole((CL+.03,ys+.145-.06*k/11,zz),(CR-.03,ys+.145-.06*k/11,zz),.022,DK)
    B(CR-CL-.03,.035,1.70,((CL+CR)/2,ys+.155,CB+.86),'#b39a62',rx=.035)
    import drain;drain.grate(t,B,.3,-.012,.55,.13,'black')
    # steps, a bench of earth on each side of the door
    B(3.1,.13,1.34,(0,-.085,7.33),'limest#b89470')
    B(1.6,.13,.94,(-3.1,-.085,ZB-.50),'limest#b89470')
def cone(t,x,z,r,y0,yt,h=.62,n=14):   # a pillar of earth, wider at the foot, that ends in a rounded point above the roof; a short one swells out of the wall
    L=yt-y0;foot=[(0,0),(r*1.32,0),(r*1.22,.35),(r*1.08,1.2),(r,2.6)] if L>3 else [(0,-.16),(r*.35,-.12),(r*.80,.0),(r,.20)]
    t.lathe([*foot,(r*.90,L),(r*.78,L+h*.35),(r*.52,L+h*.72),(r*.22,L+h*.94),(0,L+h)],(x,y0,z),n,ER)
def late(g):   # on the finished walls
    t=Trim(g,EXT,GY);B=t.B;zf,zb,xs=ZF+E,ZB-E,X
    pole=lambda a,b,r,mat=PLM,n=8:K.tube(g(EXT,mat),mat,np.array([a,b],float),r,n)
    def roll(p,q,y,w,h=.13):   # the soft top of an earth wall, from p to q
        (x0,z0),(x1,z1)=p,q;al=abs(x1-x0)>abs(z1-z0);L=abs(x1-x0) if al else abs(z1-z0);k=5;P=[(-w/2,-.05),*[(-w/2*cos(pi*i/k),h*sin(pi*i/k)) for i in range(k+1)],(w/2,-.05)];m=g(EXT,ER);V=[];F=[];U=[]
        for e in(0,1):
            for u,v in P:V.append((x0+(x1-x0)*e if al else x0+u,y+v,z0+u if al else z0+(z1-z0)*e));U.append((L*e,u))
        n=len(P)
        for i in range(n-1):F+=[(i,i+1,n+i+1),(i,n+i+1,n+i)]
        V,F=np.array(V),np.array(F);a,b,c=V[F[2]];nn=np.cross(b-a,c-a)
        if nn[1]<0:F=F[:,::-1]
        m.add(ER,V,F,np.array(U))
    def sticks(x,y,z,s=1,L=.42):   # a bundle of split palm that sticks out of the wall: the masons stand on it when the front gets its new coat
        for dx,dy in((-.07,0),(0,.035),(.07,0),(-.035,-.055),(.035,-.055)):pole((x+dx,y+dy,z-s*.12),(x+dx,y+dy,z+s*(L+.05*sin(31*dx+17*x+9*y))),.030,DK,6)
    # the street front
    zc=(zf+ZF-.20)/2;wd=zf-ZF+.24
    roll((-xs,zc),(xs,zc),PT,wd)
    for x in(-X+.16,-3.4,3.4,X-.16):cone(t,x,zf+.02,.24,GY,PT)
    for x in(-1.42,1.42):cone(t,x,zf+.06,.36,GY,PT+.10,.80)
    for x in(-4.75,-4.05,-2.80,-2.10,2.10,2.80,4.05,4.75):cone(t,x,zf-.06,.13,RT-.32,PT+.02,.34,10)
    for x in(-.66,-.22,.22,.66):cone(t,x,zf-.01,.15,Y1+2.42,PT+.10,.44,10)
    for x in(-5.38,-3.4,3.4,5.38):sticks(x,Y1+.38,zf+.22);sticks(x,RT-.30,zf+.18)
    for x in(-4.4,-2.45,2.45,4.4):sticks(x,RT-.52,zf)
    for x in(-1.42,1.42):sticks(x,Y1+.38,zf+.36);sticks(x,RT-.22,zf+.30)
    sticks(-.44,RT-.30,zf+.02);sticks(.44,RT-.30,zf+.02)
    # the hood over the door, on bundles of palm wood; a frieze of small deep squares
    B(2.2,.16,.52,(0,2.66,zf+.24),ER);B(2.3,.07,.58,(0,2.775,zf+.24),ER)
    for x in(-.75,-.25,.25,.75):pole((x,2.545,zf-.1),(x,2.545,zf+.58),.045)
    for x in(-.70,-.35,0,.35,.70):
        B(.05,.24,.05,(x-.10,3.02,zf+.02),ER);B(.05,.24,.05,(x+.10,3.02,zf+.02),ER);B(.25,.05,.05,(x,3.15,zf+.02),ER);B(.25,.05,.05,(x,2.89,zf+.02),ER);B(.15,.21,.012,(x,3.02,zf+.005),'#5a4330')
    for e in(-1,1):   # benches
        B(1.55,.44,.46,(e*2.45,.07,zf+.23),ER);B(1.65,.06,.52,(e*2.45,.30,zf+.25),ER)
    # rain spouts of fired clay
    def spout(x,y,z,s):pole((x,y,z-s*.10),(x,y-.07,z+s*.62),.075,'terra',12);pole((x,y+.001,z+s*.55),(x,y-.071,z+s*.63),.052,'#3a2a20',10)
    for x in(-2.98,2.98):spout(x,RT+.02,zf,1)
    for x in(-4.9,0,4.9):spout(x,Y1+.04,zb,-1)
    # the back and the sides
    zc=(zb+ZB+.20)/2;roll((-xs,zc),(xs,zc),TP,ZB+.24-zb,.11)
    for x in(-X+.16,-1.9,2.6,X-.16):cone(t,x,zb-.02,.20,GY,TP,.30,12)
    for e in(-1,1):
        x=e*(X-.10);roll((x,zb+.05),(x,BZ),TP,.26,.09);roll((x,BZ),(x,zf-.05),PT,.26,.11)
        for a,b,y0,y1 in((e*(X-.035),BZ+.035,TP-.05,PT),(e*(X-.20),BZ+.20,RT-.02,PT),(e*(X-.20),ZF-.20,RT-.02,PT),(e*(X-.20),ZB+.20,Y1-.02,TP),(e*(X-.20),BZ,Y1-.02,TP)):t.lathe([(0,0),(.045,0),(.045,y1-y0),(0,y1-y0)],(a,y0,b),8,ER)
    for a,b in((-X,CL),(CR,X)):roll((a,BZ+.10),(b,BZ+.10),PT,.28,.11)
    roll((CL,(CB+BZ)/2),(CR,(CB+BZ)/2),TP,.20,.07)
    for x in(CL-.09,CR+.09):roll((x,BZ+.2),(x,CF+.09),RC_,.24,.07)
    roll((CL-.18,CF+.09),(CR+.18,CF+.09),RC_,.24,.07)
    for x,s in((CL,1),(CR,-1)):   # the two wings send their water into the court
        pole((x-s*.12,RT+.02,-2.9),(x+s*.50,RT-.05,-2.9),.065,'terra',12)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for n in('entry','shop','store','sit','stair','kitchen','kids','salon','study','main','stairu'):
        r=IX[n];x0,x1,z0,z1=RMS[r][2:6];y=Y0[r]+HH[r];gm=lambda mat,wh,c,r=r:vic.bx(g((r,4),mat),mat,*wh,c);cy=lambda mat,ab,rr,r=r:rod_(g((r,4),mat),mat,*ab,rr)
        if n=='stair':beams(gm,cy,x0,4.36,z0,z1,y);beams(gm,cy,4.36,x1,z0,ST-.04,y);beams(gm,cy,4.36,x1,SF-.44,z1,y)
        else:beams(gm,cy,x0,x1,z0,z1,y)
PV={'ext.0':(.68,.52,.38),'ext.1':(.72,.57,.42),'ext.2':(.62,.48,.35),'skin':(.68,.52,.38)}
REG=dict(n='West African earthen town house',model='Earthen town house, Niger delta',style='Niger river towns',look=20,after='oasis',heat='AC',tp="[('bt_wood',None)]",ent=['entry',0,5.6,0],
 note='People step from the street into a vestibule, and from there into a court. The palm sticks in the front stay there for good: the masons stand on them when the walls get a new coat of earth.',
 hs=dict(sky='sky2',yr=1900,sz='Medium',d='A town house of sun-dried earth from the river towns of Mali. Rounded pillars and bundles of palm sticks give the front its shadows. Behind it are a workshop, a court with shade, a long room over the street and a terrace on the roof.'),
 lot="""n='West African earthen town house',D=16.2,gy=.15,dx=8.6,px=0,front=(0,7.9),drive=(-1.5,1.4),ground='sand',yard='djen',lab=11.6,letter='mterra',
  body=[(-5.54,5.54,-7.42,7.12)],flat=[(-1.55,1.55,7.1,8.0),(-3.9,-2.3,-8.05,-7.36)],step=[],low=[],
  path=[(0,9.0),(0,7.9)],back=[],wstep=[],edge=[(-5.56,5.56,-7.42,7.14),(-1.58,1.58,7.1,8.02),(-3.92,-2.28,-8.06,-7.4)],
  lamps=[(-1.0,7.35,2.2,.6)],park=[]""",
 yard="[]")
