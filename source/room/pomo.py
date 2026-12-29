"""A postmodern house of 1986: a classical front played like building blocks. Fat columns, a split triangle with a ball in it, a round window, square windows with a cross. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from arches import fill
OAK=(.72,.66,.58);TIL=(.66,.70,.70);CON=(.52,.50,.48);PNK=(.80,.62,.60);G=0;EXT=17;WOOD='white';U=3.2;H1,H2=2.9,2.7;GY=-.45
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-7.2,7.2;L_,R_=-2.02,2.02;C,D=-4.6,3.6;CR=-7.0
PLAN=dict(H=H1,tx=.095,u0=.73,hdri='je_gray_park',style='pomo',rail='black',ground=1,gy=GY,lot=[0,-.5,9.8,9.6],path=[0,0,8.4],foot=[0,-1,8.6,7.6],rooms=[
 R('hall','Entrance hall',-1.9,1.9,C,D,TIL,0),R('living','Living room',A,L_,-1.0,D,OAK,.6),R('den','Game room',A,L_,C,-1.12,PNK,.6),R('kitchen','Kitchen',R_,B_,C,-.32,TIL,-.5),R('dining','Dining room',R_,B_,-.2,D,OAK,-.6),
 R('powder','Guest bathroom',R_,3.7,CR,-4.72,TIL,-.3),R('laundry','Laundry room',3.82,5.5,CR,-4.72,TIL,-.3),R('mech','Furnace room',5.62,B_,CR,-4.72,CON,-.4),
 R('landing','Upstairs hall',-1.9,1.9,C,D,OAK,pi,U,H2),R('main','Main bedroom',A,L_,-1.0,D,PNK,.6,U,H2),R('mbath','Main bathroom',A,-4.6,C,-1.12,TIL,.5,U,H2),R('dress','Dressing room',-4.48,L_,C,-1.12,PNK,.4,U,H2),
 R('two','Second bedroom',R_,B_,.5,D,OAK,-.6,U,H2),R('closet2','Second bedroom closet',R_,4.2,-1.2,.38,OAK,-.3,U,H2),R('bathu','Shared bathroom',4.32,B_,-1.2,.38,TIL,-.4,U,H2),R('three','Third bedroom',R_,5.5,C,-1.32,PNK,-.6,U,H2),R('closet3','Third bedroom closet',5.62,B_,C,-1.32,PNK,-.3,U,H2),
 R('porch','Front porch',-2.3,2.3,3.74,5.7,TIL,.1,G,3.0),R('terrace','Garden terrace',A,1.7,-7.3,-4.74,TIL,pi,G,3.0),R('deck','Roof deck',1.9,7.34,-7.14,-4.74,CON,pi,U,2.8)],
 win=[(1,2,-6.7,-5.1,.85,2.45,2),(1,2,-4.4,-2.8,.85,2.45,2),(1,1,.4,2.0,.85,2.45,2),(2,1,-3.7,-2.1,.85,2.45,2),(2,0,-6.5,-4.9,.85,2.45,2),(3,3,-3.3,-1.9,1.1,2.5,2),(4,2,3.7,5.3,.85,2.45,2),(4,3,.9,2.5,.85,2.45,2),
  (5,0,2.5,3.1,1.5,2.1,1),(6,0,4.3,4.9,1.5,2.1,1),(7,0,6.0,6.6,1.5,2.1,1),(0,2,-1.65,-1.05,1.5,2.1,1),(0,2,1.05,1.65,1.5,2.1,1),(0,0,.55,1.55,1.1,2.1,2),
  (8,2,-.8,.8,.75,2.35,2),(8,0,-.7,.7,.85,2.25,2),(9,2,-6.7,-5.1,.75,2.35,2),(9,2,-4.4,-2.8,.75,2.35,2),(9,1,.4,2.0,.75,2.35,2),(10,1,-3.4,-2.2,1.05,2.25,2),(10,0,-6.4,-5.2,1.05,2.25,2),(11,0,-3.9,-2.6,.9,2.2,2),
  (12,2,3.7,5.3,.75,2.35,2),(12,3,1.2,2.8,.75,2.35,2),(14,3,-.9,.1,1.15,2.15,2),(15,0,4.0,5.2,.95,2.15,2),(16,3,-3.3,-2.7,1.4,2.0,1)],
 doors=[(0,1,1.2,3.0,2.25),(0,2,-3.6,-2.6,2.25),(0,3,-4.0,-3.1,2.1),(1,2,-6.4,-4.4,2.25),(3,4,2.7,4.3,2.25),(0,4,2.3,3.2,2.1),(3,5,2.4,3.15,2.1),(3,6,4.2,5.0,2.1),(6,7,-6.4,-5.6,2.1),
  (8,9,1.9,2.8,2.1),(8,11,-3.6,-2.7,2.1),(9,11,-3.7,-2.8,2.1),(10,11,-3.4,-2.5,2.1),(8,12,2.35,3.25,2.1),(12,13,2.6,3.5,2.1),(12,14,5.4,6.2,2.1),(8,15,-4.35,-3.45,2.1),(15,16,-2.6,-1.7,2.1),(14,15,4.5,5.3,2.1),(0,17,-.5,.5,2.25),(0,18,-1.4,-.5,2.15),(15,19,2.6,3.5,2.1)],
 out={17:(5,),18:(5,),19:(5,)},bare=[],sky=[],stairs=[dict(a=0,b=8,x0=.8,x1=1.9,z0=-2.4,z1=2.0,ax=1,s=-1,n=19,well=[.8,1.9,-2.4,1.6],flip=1,cap=2.86,sq=1,mt='black')])
# the basement
import base as Bs
Bs.cellar(PLAN,[('base','Basement hangout',-1.9,7.2,-4.6,3.6,Bs.WD,-.5,'fin'),('mech','Furnace room',-7.2,-2.02,-.4,3.6,Bs.CO,.6,'raw'),('store','Storage cellar',-7.2,-2.02,-4.6,-.52,Bs.CO,.6,'raw')],[(0,1,1.2,2.1,2.05),(0,2,-3.6,-2.7,2.05)],Bs.below(0,.8,1.9,-2.4),('mech','stor','Storage room'))
XA=7.34;ZF,ZB,ZW=3.74,-4.74,-7.14;XW=1.90;EV=6.02;TOP=6.58;RND=(-.8,.8,U+.75,U+2.35)
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((2,-XA,XA,ZF),(1,ZB,ZF,-XA),(0,-XA,XW,ZB),(3,ZB,ZF,XA)):W(w,0,a,b,-.06,TOP,at)
    W(0,0,XW,XA,U-.02,TOP,ZB)   # above the roof of the low wing only
    for w,a,b,at in((2,-XA,XA,ZF),(1,ZB,ZF,-XA),(3,ZW,ZF,XA),(0,-XA,XW,ZB),(1,ZW,ZB,XW),(0,XW,XA,ZW)):W(w,3,a,b,GY,-.06,at)
    for w,a,b,at in((1,ZW,ZB,XW),(0,XW,XA,ZW),(3,ZW,ZB,XA)):W(w,0,a,b,-.06,U-.02,at)
    k=.24;W(0,0,-XA,XA,EV-.05,TOP,ZF-k);W(2,0,-XA,XA,EV-.05,TOP,ZB+k);W(3,0,ZB,ZF,EV-.05,TOP,-XA+k);W(1,0,ZB,ZF,EV-.05,TOP,XA-k)
    s.slope((-XA+.2,EV,ZB+.2),(1,0,0),2*XA-.4,(0,0,1),ZF-ZB-.4,(0,1,0))
    for w,a,b,at in((2,-2.3,2.3,5.7),(1,ZF,5.7,-2.3),(3,ZF,5.7,2.3),(0,-XA,1.7,-7.3),(1,-7.3,ZB,-XA)):W(w,3,a,b,GY,-.02,at)
def ball(g,mt,r,c,n=18):a=np.linspace(-pi/2,pi/2,n//2+1);P,F,U_=K.lathe([(max(r*np.cos(q),0),r*np.sin(q)) for q in a],n);g(EXT,mt).add(mt,P+np.array(c,float),F,U_)
def rnd(g,mt,P,at,n=22):   # a turned piece in any material
    if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(P,[*P[1:],P[0]]))<0:P=P[::-1]
    P,F,U_=K.lathe(P,n);g(EXT,mt).add(mt,P+np.array(at,float),F,U_)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;E_=t.m
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;H=hi-lo;m=(lo+hi)/2;t.sash(glass,w,a,b,lo,hi,at)
        if (a,b)==RND[:2] and w==2 and lo>3:   # the round one: a square plate with a hole in it
            q=W/2-.03;[fill(E_,'ext',True,at+.05,at-.07,a-.12,b+.12,yy,lambda x,e=e:m+e*np.sqrt(max(q*q-(x-c)**2,0)),21,e>0) for e,yy in((1,hi+.12),(-1,lo-.12))];bar(w,c,m,at,-.06,.07,H,.05);bar(w,c,m,at,-.06,W,.07,.05)
            for u in(a-.12,b+.12):bar(w,u,m,at,.0,.02,H+.24,.12)
            for yy in(lo-.12,hi+.12):bar(w,c,yy,at,.0,W+.26,.02,.12)
            continue
        for u in(a-.05,b+.05):bar(w,u,m,at,.012,.12,H+.22,.05)
        for v in(lo-.05,hi+.05):bar(w,c,v,at,.012,W,.12,.05)
        if W>.7:bar(w,c,m,at,-.055,.075,H,.05);bar(w,c,m,at,-.055,W,.075,.05)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17)
        for u in(a-.07,b+.07):bar(w,u,(lo+hi)/2+.04,at,.02,.14,hi-lo+.08,.07)
        bar(w,c,hi+.09,at,.02,b-a+.28,.14,.07)
    # two stripes low on the walls, a belt between the floors, a wide coping on top
    ds=[(w,a-.16,b+.16,at) for w,a,b,lo,hi,at in doors if lo<1]
    def run(y,h,o,mt,L):
        for w,a,b,at in L:
            x=a
            for p,q in sorted([(p,q) for ww,p,q,at_ in ds if ww==w and abs(at_-at)<.3 and y<2.2])+[(b,b)]:
                if p-x>.03:bar(w,(x+p)/2,y,at,o/2,p-x+(.0 if x>a or p<b else 2*o*(w in(0,2))),h,o+.02,mat=mt)
                x=max(x,q)
    LOW=((2,-XA,XA,ZF),(1,ZB,ZF,-XA),(3,ZW,ZF,XA),(0,-XA,XW,ZB),(1,ZW,ZB,XW),(0,XW,XA,ZW));UP=((2,-XA,XA,ZF),(1,ZB,ZF,-XA),(3,ZB,ZF,XA),(0,-XA,XA,ZB))
    for y in(.24,.50):run(y,.12,.025,'trenc',LOW)
    run(U-.09,.16,.045,'ext',((2,-XA,XA,ZF),(1,ZB,ZF,-XA),(3,ZB,ZF,XA),(0,-XA,XW,ZB)))
    k=.12
    for al,a,b,at in((1,-XA,XA,ZF-k),(1,-XA,XA,ZB+k),(0,ZB,ZF,-XA+k),(0,ZB,ZF,XA-k)):n=8;[B((b-a)/n+.004 if al else .36,.09,.36 if al else (b-a)/n+.004,((a+(b-a)*(i+.5)/n),TOP+.045,at) if al else (at,TOP+.045,a+(b-a)*(i+.5)/n)) for i in range(n)]
    # the split triangle over the door, a ball between its halves; cones on the corners
    y0=TOP+.09;f=lambda x:y0+1.55*(3.1-abs(x))/(3.1-.66)
    for e in(-1,1):
        a,b=sorted((e*.66,e*3.1));fill(g(EXT,'skin'),'skin',True,ZF+.02,ZF-.30,a,b,y0-.02,f,3,False);B(.06,1.58,.34,(e*.64,y0+.78,ZF-.14));L=np.hypot(2.44,1.55);B(L+.10,.09,.42,(e*(.66+3.1)/2,y0+.80,ZF-.14),rz=-e*np.arctan2(1.55,2.44))
    rnd(g,'trenc',[(0,0),(.34,0),(.34,.12),(.20,.16),(.14,.46),(.20,.52),(0,.52)],(0,y0,ZF-.14));ball(g,'ext',.40,(0,y0+.88,ZF-.14),26)
    for x in(-XA+k,XA-k):
        for z in(ZF-k,ZB+k):B(.44,.16,.44,(x,TOP+.17,z),'trenc');rnd(g,'ext',[(0,0),(.17,0),(0,.62)],(x,TOP+.25,z),18)
    # porch: two fat columns that swell in the middle, a thick curved top
    for x in(-1.78,1.78):
        z=5.28;rnd(g,'trenc',[(0,0),(.40,0),(.40,.16),(0,.16)],(x,0,z),26);rnd(g,'ext',[(0,.16),(.25,.16),(.29,.60),(.305,1.15),(.29,1.75),(.245,2.30),(0,2.30)],(x,0,z),26);rnd(g,'white',[(0,2.30),(.30,2.30),(.34,2.36),(.30,2.42),(0,2.42)],(x,0,z),26);B(.74,.20,.74,(x,2.52,z),'trenc')
    for i in range(6):B(4.6/6+.003,.34,.84,(-2.3+4.6*(i+.5)/6,2.79,5.28),'skin')
    B(4.4,.10,1.20,(0,2.90,4.30),'white');fill(g(EXT,'skin'),'skin',True,5.70,4.86,-2.3,2.3,2.94,lambda x:2.96+.62*np.sqrt(max(1-(x/2.3)**2,0)),14,False)
    xs=np.linspace(-pi/2,pi/2,17);P=[(2.3*np.sin(q),2.96+.62*np.cos(q)) for q in xs]
    for (x0,y0_),(x1,y1_) in zip(P,P[1:]):L=np.hypot(x1-x0,y1_-y0_);B(L+.02,.07,.96,((x0+x1)/2,(y0_+y1_)/2+.02,5.28),rz=np.arctan2(y1_-y0_,x1-x0))
    B(4.4,.06,1.2,(0,2.98,4.30));t.steps(-1.2,1.2,5.7,1,2)
    # round the roof deck: colored posts, six thin rails no more than 6 in apart, a ball on every post
    ps=[(XW+.10,z) for z in np.linspace(ZB-.10,ZW+.10,3)]+[(x,ZW+.10) for x in np.linspace(XW+.10,XA-.10,6)[1:]]+[(XA-.10,z) for z in np.linspace(ZW+.10,ZB-.10,3)[1:]]
    for i,(x,z) in enumerate(ps):B(.09,1.02,.09,(x,U+.50,z),'trenc' if i%2 else 'ext');ball(g,'ext' if i%2 else 'trenc',.075,(x,U+1.07,z),12)
    for (x0,z0),(x1,z1) in zip(ps,ps[1:]):
        for y in(.12,.284,.448,.612,.776,.94):B(max(abs(x1-x0),.030),.030,max(abs(z1-z0),.030),((x0+x1)/2,U+y,(z0+z1)/2),'white')
    for al,a,b,at in((1,XW-.04,XA+.04,ZW),(0,ZW,ZB,XW),(0,ZW,ZB,XA)):B(b-a if al else .12,.18,.12 if al else b-a,((a+b)/2,U-.10,at) if al else (at,U-.10,(a+b)/2))
    B(1.10,1.55,.62,(-3.2,EV+.70,-.95),'skin');B(1.34,.14,.86,(-3.2,EV+1.50,-.95));B(.96,.30,.50,(-3.2,EV+1.72,-.95),'trenc');ball(g,'trenc',.20,(-3.2,EV+2.05,-.95),18)   # the chimney of the block-tower fireplace, one more tower of blocks
    # back terrace: low blocks at its corners, steps to the garden, the flue of the furnace
    for x in(-XA+.18,-2.0,1.5):B(.36,.50,.36,(x,.24,-7.12),'skin');B(.44,.07,.44,(x,.525,-7.12));ball(g,'trenc',.17,(x,.72,-7.12),18)
    B(-2.2+XA-.36,.30,.16,((-XA+.36-2.2)/2,.13,-7.18),'skin');B(-2.2+XA-.36,.05,.24,((-XA+.36-2.2)/2,.305,-7.18));t.steps(-1.8,1.3,-7.3,-1,2);rnd(g,'white',[(0,0),(.10,0),(.10,1.25),(.17,1.27),(.17,1.33),(0,1.45)],(6.9,U,-6.85),14)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];plain=n in('mech','laundry','closet2','closet3','powder','bathu','mbath','dress')
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);x=lo;pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),'white')
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:vic.bx(m,'white',p-x,.11,.018,pt((x+p)/2,.055,.009),ry=ry)
                x=k
            if not plain:   # three square steps where the wall meets the ceiling
                for i,(d,v) in enumerate(((.10,.03),(.065,.075),(.03,.12))):
                    if n in('hall','landing') and w==3:continue
                    vic.bx(m,'white',hi-lo,.046,d,pt((lo+hi)/2,h-v+.007,d/2),ry=ry)
    a,b,lo,hi=RND;r=8;c,m=(a+b)/2,(lo+hi)/2;q=(b-a)/2-.03;at=3.6;[fill(g((r,2),'white'),'white',True,at+.085,at-.015,a-.02,b+.02,yy,lambda x,e=e:m+e*np.sqrt(max(q*q-(x-c)**2,0)),21,e>0) for e,yy in((1,hi+.02),(-1,lo-.02))]
