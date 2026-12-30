"""A brick colonial of 1926, in the Colonial Revival manner: five bays with shutters, a small portico, a slate roof between two end chimneys, a hall with a staircase that rises past a great window, a sunroom on one side and a garage on the other. Our own design in the manner of the time."""
import numpy as np,make as K,vic,flight
from math import pi,sin,cos,sqrt,atan2,hypot
from ext import *
from dorm import Roof
import arches
OAK=(.52,.36,.22);TIL=(.62,.61,.58);BRK=(.50,.30,.24);CON=(.50,.50,.48);BLU=(.45,.47,.50);G=0;WOOD='white';GY=-.45
H1,HU,HA,HC=2.75,2.55,2.35,2.35;U=3.05;AT=5.90;YC=-2.70;TOP=U+HU;LD=U/2     # ceilings, floors, the landing halfway
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-6.2,6.2;D=4.7;L_,R_=-1.62,1.62;XA,ZA=6.34,4.84;SL=.90;EV=5.95;RY=EV+ZA*SL
SZ0,SZ1=-D,-1.91;LZ=-5.90;BX,BZ=1.64,-6.04;MW=.45                         # the stair room, the landing in its bay behind the house, half the open space between the flights
XN=2.38;NZ0,NZ1=2.50,3.90;NW_=.62;DX=(-3.7,0.,3.7)                          # attic rooms end here; the nooks in the dormers beyond
SX0,SX1,SZ=-9.24,-6.38,2.9;WX0,WX1=6.38,13.0;WZ0,WZM,WZ1=-4.5,-2.0,3.6     # sunroom; garage wing
F5=(-4.85,-2.55,2.55,4.85);W2=.47;GD=((7.05,9.70),(10.15,12.80))
CP=lambda:dict(p=[(0.,-SL,RY-.28),(0.,SL,RY-.28),(0.,0.,AT+HA)],open=[])
ROOMS=[R('hall','Center hall',-1.5,1.5,-1.79,D,OAK,.02),R('living','Living room',A,L_,-D,D,OAK,.5),R('sun','Sunroom',SX0,SX1,-SZ,SZ,BLU,pi/2,G,2.55),R('dining','Dining room',R_,B_,1.0,D,OAK,-.5),
 R('pant','Butler’s pantry',3.2,B_,-.68,.88,OAK,-pi/2),R('powd','Guest bathroom',R_,3.08,-.68,.88,TIL,-pi/2),R('kitchen','Kitchen',R_,B_,-D,-.80,TIL,-2.6),
 R('mud','Mudroom',WX0,8.9,WZ0,-2.12,BRK,pi,G,2.55),R('laun','Laundry',9.02,WX1,WZ0,-2.12,TIL,pi,G,2.55),R('garage','Garage',WX0,WX1,WZM,WZ1,CON,pi,G,2.62),
 R('stair','Staircase',-1.5,1.5,SZ0,SZ1,OAK,pi,G,TOP),R('ld','Window landing',-1.5,1.5,LZ,-ZA+.02,OAK,pi,LD,TOP-LD),
 R('landu','Upstairs hall',-1.5,1.5,-1.79,D,OAK,0,U,HU),R('main','Main bedroom',A,L_,-1.2,D,OAK,.5,U,HU),R('mbath','Main bathroom',A,-3.90,-D,-1.32,TIL,2.7,U,HU),R('dress','Dressing room',-3.78,L_,-D,-1.32,OAK,2.8,U,HU),
 R('two','Front bedroom',R_,B_,.90,D,OAK,-.5,U,HU),R('sewr','Linen and sewing room',R_,B_,-.90,.78,OAK,-pi/2,U,HU),R('bathu','Bathroom',R_,3.50,-D,-1.02,TIL,2.6,U,HU),R('three','Back bedroom',3.62,B_,-D,-1.02,OAK,-2.6,U,HU),
 R('atth','Attic hall',-1.5,1.5,-3.3,XN,OAK,.1,AT,HA),R('play','Attic playroom',A,L_,-3.3,XN,OAK,.5,AT,HA),R('train','Model railroad room',R_,B_,-3.3,XN,OAK,-.5,AT,HA),
 R('nookl','Dormer nook, playroom',DX[0]-NW_,DX[0]+NW_,NZ0,NZ1,OAK,0,AT,1.98),R('nookm','Dormer nook, attic hall',-NW_,NW_,NZ0,NZ1,OAK,0,AT,1.98),R('nookr','Dormer nook, railroad room',DX[2]-NW_,DX[2]+NW_,NZ0,NZ1,OAK,0,AT,1.98),
 R('cst','Basement hall',-1.5,1.5,-5.85,4.6,CON,.05,YC,HC),R('game','Game room',-6.0,L_,-1.0,4.6,OAK,.5,YC,HC),R('cold','Root cellar',-6.0,L_,-4.6,-1.12,BRK,2.6,YC,HC),R('mech','Boiler room',R_,6.0,-4.6,-.60,CON,-2.6,YC,HC),R('shop','Workshop',R_,6.0,-.48,4.6,CON,-.5,YC,HC),
 R('porch','Front portico',-1.40,1.40,ZA,6.30,BLU,0,G,2.7),R('terr','Garden terrace',-6.2,-2.0,-8.2,-ZA,BLU,pi,G,2.6),R('bstep','Mudroom step',6.9,8.6,-5.6,WZ0-.14,BLU,pi,G,2.4),R('apron','Driveway',6.7,13.14,WZ1+.14,5.0,CON,0,G,2.4),R('deck','Deck over the sunroom',SX0+.10,-XA,-2.8,2.8,BLU,pi/2,U,2.4)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['porch'];r_=IX.get
HI=TOP-.12
WIN=[(r_(n),2,c-W2,c+W2,.62,2.24,1) for n,c in zip(('living','living','dining','dining'),F5)]+[(r_(n),2,c-W2,c+W2,.68,2.13,1) for n,c in zip(('main','main','two','two'),F5)]+[(r_('landu'),2,-W2,W2,.68,2.13,1)]
WIN+=[(0,2,-.96,-.68,.62,2.08,1),(0,2,.68,.96,.62,2.08,1),(0,2,-.96,.96,2.22,2.64,1)]                                    # beside and over the front door
WIN+=[(1,1,-4.32,-3.58,.62,2.24,1),(1,1,3.58,4.32,.62,2.24,1),(2,2,-8.80,-6.90,.55,2.25,3),(2,0,-8.80,-6.90,.55,2.25,3),(2,1,-2.55,-.98,.55,2.25,3),(2,1,-.785,.785,.55,2.25,3),(2,1,.98,2.55,.55,2.25,3)]
WIN+=[(6,0,c-W2,c+W2,1.10,2.24,1) for c in(2.55,4.85)]+[(7,0,8.32,8.76,1.10,2.05,1),(8,0,9.75,10.65,1.10,2.05,1),(8,0,11.40,12.30,1.10,2.05,1),(8,3,-3.75,-2.95,1.10,2.05,1),(9,3,-1.1,-.3,1.10,2.05,1),(9,3,1.6,2.4,1.10,2.05,1)]
WIN+=[(11,0,-.52,.52,.85,3.10,1),(11,0,-1.16,-.74,.85,2.50,1),(11,0,.74,1.16,.85,2.50,1)]                               # the great window over the landing
WIN+=[(13,1,3.20,4.0,.68,2.13,1),(14,0,-5.32,-4.38,.98,2.13,1),(14,1,-3.45,-2.75,.98,2.13,1),(15,0,-3.02,-2.08,.68,2.13,1),(16,3,3.45,4.25,.68,2.13,1),(18,0,2.08,3.02,.98,2.13,1),(19,0,4.38,5.32,.68,2.13,1),(19,3,-4.25,-3.45,.68,2.13,1)]
WIN+=[(r,w,a,b,.45,1.55,1) for r,w in((21,1),(22,3)) for a,b in((-1.80,-1.12),(1.12,1.80))]+[(i,2,c-.42,c+.42,.98,1.84,1) for i,c in zip((23,24,25),DX)]
DOORS=[(0,1,1.45,2.85,2.20),(0,3,1.45,2.85,2.20),(0,5,-.12,.62,2.05),(0,6,-1.71,-.90,2.05),(0,10,-.38,1.5,2.42),(0,10,-1.38,-.58,2.05),(1,2,-2.35,-1.25,2.15),(1,2,1.25,2.35,2.15),(3,4,3.32,4.12,2.05),(4,6,3.32,4.12,2.05),(6,7,-3.65,-2.75,2.05),(7,9,7.35,8.20,2.05),(7,8,-3.75,-2.90,2.05),
 (12,13,2.60,3.45,2.05),(12,16,1.55,2.40,2.05),(12,17,-.45,.40,2.05),(13,14,-5.05,-4.20,2.05),(13,15,-2.95,-2.10,2.05),(17,18,2.05,2.80,2.05),(17,19,4.45,5.28,2.05),
 (20,21,-2.15,-1.35,2.0),(20,22,-.45,.40,2.0),(21,23,DX[0]-.56,DX[0]+.56,1.90),(20,24,-.50,.56,1.90),(22,25,DX[2]-.56,DX[2]+.56,1.90),
 (26,27,3.0,3.85,2.05),(27,28,-4.45,-3.55,2.05),(26,29,-3.35,-2.45,2.05),(26,30,1.6,2.45,2.05),
 (0,31,-.50,.50,2.10),(1,32,-4.45,-2.95,2.15),(7,33,7.05,7.90,2.05),(9,34,*GD[0],2.225),(9,34,*GD[1],2.225),(13,35,1.40,2.25,2.05)]
OVER=[(12,10,-1.5,-MW,U,HI,1,'b'),(12,10,-MW,1.5,U,HI,0,'a'),(11,10,-1.5,-MW,LD,HI,1,'b'),(11,10,-MW,MW,LD,HI,0,'ab'),(11,10,MW,1.5,LD,HI,1,'a')]
STAIRS=[dict(a=10,b=11,x0=MW,x1=1.5,z0=SZ0,z1=SZ1,ax=1,s=-1,n=9,ys=[G,LD]),dict(a=10,b=12,x0=-1.5,x1=-MW,z0=SZ0,z1=SZ1,ax=1,s=1,n=9,ys=[LD,U]),
 dict(a=12,b=20,x0=-1.5,x1=-.60,z0=-.84,z1=2.45,ax=1,s=-1,n=14,well=[-1.5,-.60,-.84,1.80],main=1,cap=HU-.05),dict(a=26,b=10,x0=-1.5,x1=-MW,z0=-5.15,z1=SZ1,ax=1,s=1,n=13,well=[-1.5,-MW,SZ0+.02,SZ1])]
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='colon',midrail=False,rail='oak',gallery=dict(stair='colon'),ground=1,gy=GY,lot=[1.9,-1,15,11],path=[0,0,9],foot=[1.9,-.6,12,8],clip=99.,cutpoly=1,rooms=ROOMS,win=WIN,doors=DOORS,over=OVER,
 out={i:(5,) for i in range(EXT,len(ROOMS))},bare=[],sky=[],stairs=STAIRS,vault={i:CP() for i in(20,21,22)},under={26:'plain',27:'fin',28:'vault',29:'raw',30:'raw'})
import base as Bs
FR,BK_=Roof(RY,0.,SL,ZA+.34,1),Roof(RY,0.,SL,ZA+.34,-1)
YE=AT+1.98+.17;DM=[(c,NW_+.14,NZ1+.14,YE,.13,.16) for c in DX]
OX=.16;WE,WS=2.86,.62;WZC,WH=(WZ0+WZ1)/2,(WZ1-WZ0)/2+.14;WR=WE+WH*WS;XW=WX1+.14   # the garage wing: eaves, slope, middle, ridge
PE,PS=2.96,.42;PW=1.36;PZ=6.12                                            # the portico: top of its beam, slope, half its width, the line of its columns
def tri(m,mat,z,P,q=1):   # a flat gable facing front or back
    m.add(mat,np.array([(x,y,z) for x,y in P],float),np.array([(0,1,2) if q>0 else (0,2,1)]),np.zeros((3,2)),(1,1,1),np.tile((0,0,float(q)),(3,1)))
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;b=-.05
    for a,c in((-XA,XA),):W(2,3,a,c,GY,b,ZA);W(2,0,a,c,b,EV,ZA)
    for a,c in((-XA,-BX),(BX,XA)):W(0,3,a,c,GY,b,-ZA);W(0,0,a,c,b,EV,-ZA)
    sz,w0,w1=SZ+.14,WZ0-.14,WZ1+.14                       # the ends, left open where a wing stands before them
    for w,at,p,q,y in((1,-XA,-sz,sz,2.62),(3,XA,w0,w1,2.70)):
        for u,v in((-ZA,p),(q,ZA)):W(w,3,u,v,GY,b,at);W(w,0,u,v,b,y,at)
        W(w,0,-ZA,ZA,y,EV,at);W(w,0,-ZA,ZA,EV,RY,at,[(0,RY-EV),(2*ZA,RY-EV),(ZA,0)])
    X=XA+OX;FR.draw(s,-X,X,DM);[FR.dormer(s,d,1) for d in DM]
    BK_.patch(s,[(-X,0),(X,0),(X,ZA),(-X,ZA)]);[BK_.patch(s,[(min(q*BX,q*X),ZA),(max(q*BX,q*X),ZA),(max(q*BX,q*X),BK_.e),(min(q*BX,q*X),BK_.e)]) for q in(-1,1)]
    for w,p,q,at in((0,-BX,BX,BZ),(1,BZ,-ZA,-BX),(3,BZ,-ZA,BX)):W(w,3,p,q,GY,b,at);W(w,0,p,q,b,EV,at)   # the bay of the stairs, its gable running back into the roof
    g=BX+.20;yp=EV+BX*SL;W(0,0,-BX,BX,EV,yp,BZ,[(0,yp-EV),(2*BX,yp-EV),(BX,0)]);v0,vg=BK_.far(yp),BK_.far(yp-g*SL);fe=-BZ+.24;k=np.hypot(1,SL)
    for q in(-1,1):s.slope((0,yp,-fe),(0,0,1),fe-v0,(q,-SL,0),g*k,(q*SL,1,0),[(0,0),(fe-v0,0),(fe-vg,g*k),(0,g*k)])
    x0=SX0-.14                                               # the sunroom
    for w,p,q,at in((0,x0,-XA,-sz),(2,x0,-XA,sz),(1,-sz,sz,x0)):W(w,3,p,q,GY,b,at);W(w,0,p,q,b,2.90,at)
    s.PL.append((EXT,22,(x0-.02,2.985,-sz-.02),(1,0,0),(0,0,1),-XA-x0+.02,2*sz+.04,(0,1,0),ROOF,[]))
    for w,p,q,at in((0,XA,XW,w0),(2,XA,XW,w1),(3,w0,w1,XW)):W(w,3,p,q,GY,b,at);W(w,0,p,q,b,WE,at)      # the garage wing
    s.gable_x(XA,XW,w0,w1,WE,WS,.26,0.,walls=(3,),mat=0);[s.slope((XW,WR,WZC),(1,0,0),.20,(0,-WS*(WH+.26),q*(WH+.26)),(WH+.26)*np.hypot(1,WS),(0,1,q*WS)) for q in(1,-1)]
    for q in(1,-1):s.slope((0,PE+.10+PW*PS+.18*PS,ZA),(0,0,1),PZ+.42-ZA,(q,-PS,0),(PW+.18)*np.hypot(1,PS),(q*PS,1,0))   # the portico's own little roof
    zf,r=5.0,3.6;h=-GY;s.PL.append((EXT,26,(6.7,0,zf-.04),(1,0,0),unit((0,GY+.01,r)),6.44,float(np.hypot(GY,r))+.08,unit((0,r,-GY)),COL[3],[]))
    for w,x in((1,6.7),(3,13.14)):W(w,3,w1,zf,GY,-.004,x);W(w,3,zf,zf+r,GY,-.004,x,[(0,h),(r,h),(0,0)])
def shut(t,w,u,lo,hi,at,W=.42):   # a shutter beside a window: louvers above, a raised panel below
    H=hi-lo;bar=t.bar;m=lo+H*.36
    for e in(-1,1):bar(w,u+e*(W/2-.03),(lo+hi)/2,at,.030,.06,H,.036,'trenc')
    for y,h in((lo+.05,.10),(m,.08),(hi-.04,.08)):bar(w,u,y,at,.030,W-.08,h,.036,'trenc')
    bar(w,u,(lo+hi)/2,at,.014,W-.06,H-.04,.012,'trenc');bar(w,u,(lo+.10+m-.04)/2,at,.026,W-.18,m-lo-.20,.020,'trenc');a,b=m+.05,hi-.09;n=max(6,round((b-a)/.066))
    for i in range(n):bar(w,u,a+(b-a)*(i+.5)/n,at,.030,W-.115,.032,.016,'trenc')
def panes(t,glass,w,a,b,lo,hi,at,nx,n1,n2,arch=True,cas=.075):   # a sash window set in brick: so many rows of panes above and below, a stone sill, a flat arch of brick with a keystone
    bar=t.bar;c=(a+b)/2;W=b-a;H=hi-lo;m=(lo+hi)/2;t.sash(glass,w,a,b,lo,hi,at);mid=lo+H*n2/(n1+n2);bar(w,c,mid,at,-.064,W,.042,.045)
    for y0,y1,n in((lo+.02,mid,n2),(mid,hi-.02,n1)):
        for i in range(1,n):bar(w,c,y0+(y1-y0)*i/n,at,-.072,W-.05,.018,.026)
    for i in range(1,nx):bar(w,a+.03+(W-.06)*i/nx,m,at,-.072,.018,H-.05,.026)
    for q in(a+cas/2,b-cas/2):bar(w,q,m,at,-.030,cas,H,.05)
    bar(w,c,hi-cas/2,at,-.030,W,cas,.05);bar(w,c,lo-.05,at,.030,W+.20,.09,.14,'limest')
    if arch:lintel(t,w,c,W,hi,at)
def lintel(t,w,c,W,hi,at,h=.24):   # bricks standing on end, fanned a little, and a keystone
    n=round(W/.085)
    for i in range(n):
        u=(i+.5)/n-.5
        if abs(u*W)>.075:t.bar(w,c+u*(W+.10),hi+h/2,at,.007,(W+.10)/n-.010,h,.016,'brickt#e9b49c',**({'rz':-u*.36} if w in(0,2) else {}))
    t.bar(w,c,hi+h/2+.015,at,.022,.15,h+.05,.05,'limest')
def dentils(t,w,a,b,y,at,o=.10,p=.155):
    n=round((b-a)/p);[t.bar(w,a+(b-a)*(i+.5)/n,y,at,o,.072,.085,.07) for i in range(n)]
def outside(g,wins,doors,glass):
    from greek import column
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;gm=lambda mt:t.g(EXT,mt);m=t.m
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;H=hi-lo;q=(lo+hi)/2;s=1 if w>1 else -1
        if w==2 and abs(c)<1.2 and lo<3 and abs(at-ZA)<.1:            # round the front door: side lights in three panes, a fan above
            t.sash(glass,w,a,b,lo,hi,at)
            if W<1:[bar(w,c,lo+H*i/3,at,-.07,W,.02,.03) for i in(1,2)];continue
            f=lambda x:lo+.02+(H-.03)*sqrt(max(1-(x/(W/2))**2,0));arches.fill(m,'ext',True,at-.045,at-.10,a,b,hi+.02,f,16)
            for i in range(1,8):
                v=pi*i/8;p=np.array((.16*cos(v),lo+.09*sin(v)));e=np.array((W/2*cos(v),lo+.02+(H-.03)*sin(v)));l=np.linalg.norm(e-p);r=(p+e)/2;B(l,.016,.024,(r[0],r[1],at-.075),rz=atan2(e[1]-p[1],e[0]-p[0]))
            Q=[(.50*cos(v),lo+.23*sin(v)) for v in np.linspace(0,pi,13)]
            for (x,y),(x2,y2) in zip(Q[:-1],Q[1:]):B(np.hypot(x2-x,y2-y)+.01,.014,.024,((x+x2)/2,(y+y2)/2,at-.075),rz=atan2(y2-y,x2-x))
            continue
        if abs(at-BZ)<.1:                                             # the great window: a round head between two square ones
            t.sash(glass,w,a,b,lo,hi,at)
            if abs(c)<.1:
                r=W/2;f=lambda x:hi-r+sqrt(max(r*r-x*x,0));arches.fill(m,'ext',True,at+.10,at-.02,a,b,hi+.02,f,12)
                for i in range(1,6):bar(w,c,lo+(H-r)*i/6 if i<6 else hi-r,at,-.072,W,.018,.026)
                bar(w,c,hi-r,at,-.066,W,.045,.05);[bar(w,x,(lo+hi-r)/2,at,-.072,.018,H-r,.026) for x in(-W/6,W/6)]
                for v in(pi/4,pi/2,pi*3/4):B(r-.10,.016,.024,((r+.10)/2*cos(v),hi-r+(r+.10)/2*sin(v),at+.075),rz=v)
                Q=[((r+.07)*cos(v),hi-r+(r+.07)*sin(v)) for v in np.linspace(0,pi,17)]
                for (x,y),(x2,y2) in zip(Q[:-1],Q[1:]):B(np.hypot(x2-x,y2-y)+.02,.13,.06,((x+x2)/2,(y+y2)/2,at-.03),rz=atan2(y2-y,x2-x))
                B(.15,.22,.10,(0,hi+.09,at-.05),'limest')
            else:[bar(w,c,lo+H*i/6,at,-.072,W,.018,.026) for i in range(1,6)];bar(w,c,hi+.07,at,.035,W+.24,.14,.09);bar(w,c,hi+.155,at,.06,W+.32,.035,.15)
            for x in(a-.055,b+.055):bar(w,x,q if abs(c)>.1 else (lo+hi-W/2)/2,at,.022,.11,H if abs(c)>.1 else H-W/2,.055)
            bar(w,c,lo-.05,at,.045,W+.30,.09,.16,'limest');continue
        if abs(at)>6.4 and w<3 and a<-6.3 or (w==1 and abs(at)>9):     # the sunroom: tall casements with a row of small panes above
            t.sash(glass,w,a,b,lo,hi,at);bar(w,c,hi-.42,at,-.066,W,.05,.05);n=3
            for i in range(1,n):bar(w,a+W*i/n,q,at,-.066,.055,H,.05)
            for k in range(n):
                u,v=a+W*k/n,a+W*(k+1)/n;bar(w,(u+v)/2,q-.0,at,-.072,.018,H,.024);[bar(w,(u+v)/2,lo+(H-.42)*i/3,at,-.072,v-u,.018,.024) for i in(1,2)]
            for x in(a-.05,b+.05):bar(w,x,q,at,.016,.10,H,.04)
            bar(w,c,hi+.07,at,.020,W+.24,.14,.05);bar(w,c,hi+.15,at,.04,W+.30,.03,.10);bar(w,c,lo-.05,at,.03,W+.24,.09,.14,'limest');bar(w,c,(lo+.02)/2-.06,at,.012,W+.0,lo-.16,.024);[bar(w,a+W*(k+.5)/n,(lo+.02)/2-.06,at,.026,W/n-.16,lo-.30,.014) for k in range(n)];continue
        if w==2 and lo>AT:                                              # dormer: a window with a round head drawn above it
            t.sash(glass,w,a,b,lo,hi,at);bar(w,c,q,at,-.066,W,.04,.045);[bar(w,c+e*W/6,q,at,-.072,.016,H,.024) for e in(-1,1)];[bar(w,c,lo+H*i/4,at,-.072,W,.016,.024) for i in(1,3)]
            [bar(w,c+e*(W/2+.045),q,at,.016,.09,H,.04) for e in(-1,1)];bar(w,c,lo-.04,at,.035,W+.26,.06,.10);bar(w,c,hi+.045,at,.018,W+.20,.09,.05)
            r=W/2+.03;P=[(c+r*cos(v),hi+.09+r*.62*sin(v)) for v in np.linspace(0,pi,13)];V=np.array([(c,hi+.09,at+.022)]+[(x,y,at+.022) for x,y in P]);m.add('ext',V,np.array([(0,i,i+1) for i in range(1,13)]),np.zeros((14,2)),(1,1,1),np.tile((0,0,1.),(14,1)))
            for (x,y),(x2,y2) in zip(P[:-1],P[1:]):B(np.hypot(x2-x,y2-y)+.012,.05,.04,((x+x2)/2,(y+y2)/2,at+.03),rz=atan2(y2-y,x2-x))
            for v in(pi/6,pi/3,pi/2,2*pi/3,5*pi/6):B(r*.62,.014,.012,(c+r*.55*cos(v),hi+.09+r*.40*sin(v),at+.030),rz=atan2(.62*sin(v),cos(v)))
            continue
        small=H<1.2;panes(t,glass,w,a,b,lo,hi,at,3 if W>.75 else 2,2 if small else 3,2 if small else 3 if lo<2 and H>1.5 else 2)
        if w==2 and abs(at-ZA)<.1 or (w==0 and abs(at+ZA)<.1 and lo>3):[shut(t,w,c+e*(W/2+.235),lo-.02,hi+.01,at) for e in(-1,1)]
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a
        if W>2.4:                                                       # a garage door under a flat arch of brick
            [bar(w,x,(lo+hi)/2,at,-.03,.08,hi-lo,.06) for x in(a+.02,b-.02)];bar(w,c,hi-.02,at,-.03,W,.07,.06);lintel(t,w,c,W,hi+.02,at,.30);continue
        if w==2 and abs(c)<.1:                                          # the front door between flat pillars
            for u,v,y0,y1 in((.50,.68,0,2.22),(-.68,-.50,0,2.22),(.96,1.12,0,2.74),(-1.12,-.96,0,2.74),(.68,.96,0,.62),(-.96,-.68,0,.62),(-.96,.96,2.06,2.22),(-.96,.96,2.64,2.74)):B(v-u,y1-y0,.10,((u+v)/2,(y0+y1)/2,at-.042+(.002 if abs(u+v)<.1 else 0)))   # all of it is wood, no brick shows in between
            for q in(-1,1):
                B(.13,hi+.02,.09,(q*(W/2+.09),hi/2,at-.03));B(.15,2.76,.08,(q*1.07,1.38,at+.03));B(.19,.18,.11,(q*1.07,.09,at+.04));B(.20,.08,.12,(q*1.07,2.70,at+.04));B(.38,.60,.05,(q*.82,.32,at-.03));B(.26,.40,.03,(q*.82,.33,at-.005))
            B(2.06,.10,.10,(0,hi+.06,at-.03));bar(w,0,-.021,at,-.05,W+.02,.05,.17);continue
        for x in(a-.05,b+.05):bar(w,x,(lo+hi)/2,at,.014,.10,hi-lo,.045)
        bar(w,c,hi+.07,at,.020,W+.24,.14,.055);bar(w,c,hi+.16,at,.045,W+.32,.035,.11);bar(w,c,lo-.021,at,-.07,W+.02,.05,.17)
        if abs(at+XA)>.1:lintel(t,w,c,W+.10,hi+.19,at,.20) if W<1.2 else None
    # courses of stone and wood: a water table, a band between the floors, a cornice with a row of small blocks
    for w,at,p,q in((2,ZA,-XA,XA),(0,-ZA,-XA,-BX),(0,-ZA,BX,XA),(1,-XA,-ZA,-SZ-.14),(1,-XA,SZ+.14,ZA),(3,XA,-ZA,WZ0-.14),(3,XA,WZ1+.14,ZA),(0,BZ,-BX,BX),(1,-BX,BZ,-ZA),(3,BX,BZ,-ZA)):
        bar(w,(p+q)/2,-.02,at,.018,q-p+.05,.07,.045,'limest');[bar(w,(u+v)/2,U-.14,at,.012,v-u+.03,.22,.028,'brickt') for u,v in (((p,-1.32),(1.32,q)) if at==BZ else ((p,q),))]
    for w,at,p,q in((2,ZA,-XA,XA),(0,-ZA,-XA,-BX-.0),(0,-ZA,BX,XA)):
        l=q-p;c=(p+q)/2;x0,x1=(p-OX if p<-6 else p),(q+OX if q>6 else q);k=x1-x0;cc=(x0+x1)/2
        bar(w,c,EV-.30,at,.016,l+.03,.30,.035);dentils(t,w,p,q,EV-.115,at,.075);bar(w,c,EV-.17,at,.045,l+.04,.05,.09);bar(w,cc,EV-.045,at,.17,k,.06,.34);bar(w,cc,EV-.34*SL+.115,at,.335,k,.17,.045)
    for x in(-XA,XA):
        s=np.sign(x);t.rakex(0,ZA+.34,RY,SL,x+s*(OX-.02),.17,.05);t.rakex(0,ZA+.06,RY-.13,SL,x+s*.02,.16,.045)
        for z in(-1,1):B(OX+.05,.40,.46,(x+s*OX/2,EV-.12,z*(ZA+.11)))                                  # the cornice turns the corner
    for q in(-1,1):   # the bay behind
        l=-ZA-BZ;c=(BZ-ZA)/2;w=1 if q<0 else 3;bar(w,c,EV-.20,q*BX,.016,l+.02,.22,.035);bar(w,c,EV-.20*SL+.05,q*BX,.195,l+.24,.14,.04);bar(w,c,EV-.06,q*BX,.10,l+.10,.05,.20)
    bar(0,0,EV-.20,BZ,.016,2*BX+.04,.22,.035);t.rake(0,BX+.20,EV+BX*SL,SL,BZ-.22,.15,.045);t.rake(0,BX+.02,EV+BX*SL-.10,SL,BZ-.02,.14,.04)
    bar(0,0,EV-.05,BZ,.10,2*BX+.44,.05,.22)
    y0=EV+.52;r=.24                                                        # a round light in its gable
    P=[(r*cos(v),y0+r*sin(v)) for v in np.linspace(0,2*pi,17)]
    for (x,y),(x2,y2) in zip(P[:-1],P[1:]):B(np.hypot(x2-x,y2-y)+.015,.07,.05,((x+x2)/2,(y+y2)/2,BZ-.02),rz=atan2(y2-y,x2-x))
    V=np.array([(0,y0,BZ-.012)]+[(x,y,BZ-.012) for x,y in P]);gm('trenc').add('trenc',V,np.array([(0,i+1,i) for i in range(1,17)]),np.zeros((18,2)),(1,1,1),np.tile((0,0,-1.),(18,1)))
    for d in DM:FR.trim(t,d,(0,0,0,0,AT+.98,AT+1.84));FR.flash(t,d)
    # an end chimney at each gable, its shoulders and its cap
    for s in(-1,1):
        x=s*(XA-.33);y=RY-1.25;B(.72,2.55,1.55,(x,y+1.275,0),'brickt')
        for yy,o in((y+2.30,.04),(y+2.37,.08),(y+2.44,.12),(y+2.51,.08)):B(.72+2*o,.066,1.55+2*o,(x,yy,0),'brickt')
        B(.80,.06,1.63,(x,y+2.575,0),'limest')
        for z in(-.48,0,.48):t.lathe([(0,0),(.115,0),(.10,.30),(.118,.33),(.118,.37),(.082,.37),(.082,.10),(0,.10)],(x,y+2.60,z),14,'terra')
    # the portico: two slender columns, flat ones behind them, a beam, a gable
    B(2.80,.10,6.30-ZA+.02,(0,-.055,(6.30+ZA)/2),'stonec');B(2.70,-GY-.10,6.26-ZA,(0,(GY-.10)/2,(6.26+ZA)/2),'brickt');[B(2.5,.15,.34,(0,GY+.225-.15*i,6.46+.32*i),'stonec') for i in(0,1)];B(2.5,.15,.66,(0,GY+.075,6.62),'stonec')
    yb=2.62
    for q in(-1,1):
        x=q*1.13;column(m,'ext',x,PZ,.09,yb+.25,r0=.128,r1=.105,n=14);t.lathe([(0,0),(.19,0),(.19,.05),(.17,.05),(.185,.075),(.165,.10),(.14,.11),(0,.11)],(x,0,PZ),20);t.lathe([(0,0),(.11,0),(.13,.03),(.125,.05),(.165,.09),(.165,.11),(0,.11)],(x,yb-.10,PZ),20);B(.36,.05,.36,(x,yb+.03,PZ));B(.40,.03,.40,(x,.012,PZ))
        B(.26,yb,.07,(q*1.13,yb/2,ZA+.03));B(.30,.14,.09,(q*1.13,.07,ZA+.04))
        B(.24,.22,PZ-ZA+.10,(q*(PW-.23),yb+.165,(PZ+ZA)/2-.05));B(.30,.05,PZ-ZA+.42,(q*(PW+.02),PE+.055,(PZ+ZA)/2+.18))
        for i in range(8):B(.07,.05,.05,(q*(PW-.07),yb+.30,ZA+.16+i*.165))
    B(2*PW,.22,.24,(0,yb+.165,PZ));B(2*PW+.34,.05,.60,(0,PE+.055,PZ+.10));B(2*PW-.3,.04,PZ-ZA,(0,yb+.255,(PZ+ZA)/2));dentils(t,2,-PW+.02,PW-.02,yb+.30,PZ+.12,.03,.12)
    ry=PE+.10+PW*PS;tri(m,'ext',PZ+.14,[(-PW-.1,PE+.06),(PW+.1,PE+.06),(0,ry+.04)]);t.rake(0,PW+.18,ry+.18*PS,PS,PZ+.39,.13,.05);t.rake(0,PW+.04,ry-.04,PS,PZ+.17,.10,.05)
    a=np.linspace(0,2*pi,17)
    for i in range(16):B(.052,.03,.02,(.15*cos(a[i]),PE+.27+.10*sin(a[i]),PZ+.15),rz=a[i]+pi/2)
    t.lathe([(0,0),(.008,0),(.008,.34),(0,.34)],(0,yb-.10,5.45),8,'brass');t.lathe([(0,0),(.09,.02),(.11,.24),(.05,.33),(0,.36)],(0,yb-.46,5.45),12,'lampg');t.lathe([(0,0),(.115,0),(.115,.02),(0,.02)],(0,yb-.24,5.45),12,'brass')
    # sunroom: cornice, a balustrade round the deck on its roof
    x0=SX0-.14;sz=SZ+.14
    for w,at,p,q in((2,sz,x0,-XA),(0,-sz,x0,-XA),(1,x0,-sz,sz)):
        c=(p+q)/2;l=q-p;bar(w,c,2.62,at,.016,l+.03,.22,.035);dentils(t,w,p,q,2.775,at,.065,.145);bar(w,c,2.86,at,.10,l+.22,.06,.24);bar(w,c,2.94,at,.13,l+.28,.09,.30)
        n=max(2,round(l/1.0));y=2.98
        for h,d,hh in((.95,.09,.055),(.12,.07,.05)):bar(w,c,y+h,at,-.05,l,hh,d)
        for i in range(n+1):bar(w,p+l*i/n if 0<i<n else (p+.05 if i==0 else q-.05),y+.52,at,-.05,.11,1.04,.11);bar(w,p+l*i/n if 0<i<n else (p+.05 if i==0 else q-.05),y+1.06,at,-.05,.15,.035,.15)
        for i in range(n):
            u,v=p+l*i/n+.06,p+l*(i+1)/n-.06;k=max(3,round((v-u)/.105));[bar(w,u+(v-u)*(j+.5)/k,y+.53,at,-.05,.026,.78,.026) for j in range(k)]
    # the garage wing: cornice, a round light in the gable, a lantern by each door
    w0,w1=WZ0-.14,WZ1+.14
    for w,at in((0,w0),(2,w1)):c=(XA+XW)/2;l=XW-XA;bar(w,c,WE-.19,at,.016,l+.02,.22,.035);dentils(t,w,XA+.02,XW,WE-.035,at,.065,.145);bar(w,c+.10,WE-.26*WS+.10,at,.255,l+.20,.14,.04);bar(w,c+.10,WE+.02,at,.13,l+.20,.05,.26)
    t.rakex(WZC,WH+.26,WR,WS,XW+.18,.15,.045);t.rakex(WZC,WH+.03,WR-.10,WS,XW+.02,.14,.04)
    P=[(WZC+.32*cos(v),WE+1.15+.32*sin(v)) for v in np.linspace(0,2*pi,17)]
    for (z,y),(z2,y2) in zip(P[:-1],P[1:]):B(.05,.08,np.hypot(z2-z,y2-y)+.015,(XW+.02,(y+y2)/2,(z+z2)/2),rx=-atan2(y2-y,z2-z))
    V=np.array([(XW+.012,WE+1.15,WZC)]+[(XW+.012,y,z) for z,y in P]);gm('trenc').add('trenc',V,np.array([(0,i+1,i) for i in range(1,17)]),np.zeros((18,2)),(1,1,1),np.tile((1.,0,0),(18,1)))
    for x,z,y in((6.80,w1,1.90),(9.925,w1,1.90),(12.98,w1,1.90),(6.72,w0,1.85),(-5.2,-ZA,1.9),(-2.5,-ZA,1.9)):
        q=1 if z>0 else -1;B(.10,.16,.03,(x,y+.04,z+q*.015),'black');B(.025,.025,.13,(x,y+.09,z+q*.08),'black');t.lathe([(0,0),(.055,.0),(.072,.17),(0,.17)],(x,y-.11,z+q*.14),6,'lampg');t.lathe([(0,.0),(.088,.0),(.030,.09),(.012,.13),(0,.13)],(x,y+.06,z+q*.14),6,'black')
    # the terrace of brick with a stone edge, steps to the garden; the step at the mudroom
    x0,x1,z0=-6.2,-2.0,-8.2;c=(x0+x1)/2;B(x1-x0,.08,-ZA-z0,(c,-.045,(z0-ZA)/2),'brickt');B(x1-x0-.06,-GY-.08,-ZA-z0-.04,(c,(GY-.08)/2,(z0-ZA)/2),'brickt');B(x1-x0+.06,.09,.32,(c,-.029,z0+.14),'stonec');[B(.32,.09,-ZA-z0,(x,-.0285,(z0-ZA)/2),'stonec') for x in(x0+.14,x1-.14)]
    [B(2.4,.15*(2-i),.34,(c,GY+.075*(2-i),z0-.17-.32*i),'stonec') for i in(0,1)]
    B(1.70,.10,1.0,(7.75,-.055,-5.12),'stonec');B(1.60,-GY-.10,.94,(7.75,(GY-.10)/2,-5.10),'brickt');[B(1.5,.15*(2-i),.34,(7.75,GY+.075*(2-i),-5.79-.32*i),'stonec') for i in(0,1)]
def pan(m,x0,x1,z0,z1,b0,b1,t0,t1,x,s,mt='white'):   # a wainscot that climbs with the stairs: its face at x looking towards s, panels between upright boards, cut to the slope
    k=max(1,round(abs(z1-z0)/.62));f=lambda a,b,z:a+(b-a)*(z-z0)/(z1-z0);T=max(t0-b0,t1-b1)
    for (a,b,h,d) in((b0+.06,b1+.06,.10,.016),(t0-.05,t1-.05,.08,.016),(t0+.012,t1+.012,.035,.045)):flight.sweep(m,mt,[(x+s*d/2,a,z0),(x+s*d/2,b,z1)],h,d,(s,0,0))
    for i in range(k+1):z=z0+(z1-z0)*i/k;z=z+(.04 if i==0 else -.04 if i==k else 0)*np.sign(z1-z0);a,b=f(b0,b1,z),f(t0,t1,z);b-a>.1 and flight.box(m,mt,min(x,x+s*.0155),max(x,x+s*.0155),a+.02,b-.01,z-.04,z+.04)
    for i in range(k):   # the raised field
        u,v=z0+(z1-z0)*(i+.5)/k,abs(z1-z0)/k/2-.10
        if v>.05:P=[(u-v,f(b0,b1,u-v)+.17),(u+v,f(b0,b1,u+v)+.17),(u+v,f(t0,t1,u+v)-.15),(u-v,f(t0,t1,u-v)-.15)];min(P[3][1]-P[0][1],P[2][1]-P[1][1])>.06 and [flight.sweep(m,mt,[(x+s*.006,*P[j][::-1]),(x+s*.006,*P[(j+1)%4][::-1])],.022,.012,(s,0,0)) for j in range(4)]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    # raised panels to chair height, crown moldings; the stair room paneled along its flights
    for r,h in((0,.92),(1,.80),(3,.86),(12,.86),(13,0),(16,0)):
        x0,x1,z0,z1=RMS[r][2:6];y,H=Y0[r],HH[r];m=g((r,4),'white')
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=(lambda y_:(lambda c,v,o:(c,y_+v,b+s*o) if al else (b+s*o,y_+v,c)))
            for a,b_ in ((lo,-.84),(1.80,hi)) if (r,w)==(12,1) else ((lo,hi),)*((r,w)!=(12,0)):vic.mold(m,'white',CROWN,a,b_,pt(y+H))   # none across the head of the attic stairs, none along the open side of the staircase
            if r in(0,1,3) and not(r==0 and w==0):n=round((hi-lo)/.075);[vic.bx(m,'white',*((.036,.034,.030) if al else (.030,.034,.036)),pt(y+H)(lo+(hi-lo)*(i+.5)/n,-.105,.028),r=.001,seg=.4) for i in range(n)]
            if not h or (r,w)==(12,0):continue   # the back of the upstairs hall is open to the staircase
            x=lo;hs=sorted((a-.12,b_+.12) for q0,k,a,b_,lo_,t_,n in WIN if (q0,k)==(r,w) and lo_<h+.06)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                u=x
                for a,c in [v for v in hs if v[1]>x and v[0]<p]+[(p,p)]:
                    a=min(a,p)
                    if a-u>.08:
                        put(r,w,a-u,.045,.040,(u+a)/2,h,.020);put(r,w,a-u,.028,.022,(u+a)/2,h-.036,.011);n=max(1,round((a-u)/(.70 if r!=0 else .60)));d=(a-u)/n
                        if r!=1:
                            for i in range(n):
                                cc=u+d*(i+.5);W=d-.13
                                if W>.10:[put(r,w,W,.020,.013,cc,yy,.0065) for yy in(.25,h-.13)];[put(r,w,.020,h-.38,.013,cc+e*(W/2-.010),(h+.12)/2,.0065) for e in(-1,1)]
                    u=max(u,c)
                for a,c in [v for v in hs if v[0]<p and v[1]>x]:   # under a window the boards run on, lower
                    a,c=max(a,x),min(c,p);r==0 or (put(r,w,c-a-.02,.020,.013,(a+c)/2,.25,.0065),put(r,w,c-a-.02,.020,.013,(a+c)/2,.50,.0065))
                x=k
    # the hall's wide doorways: a small cornice and a keystone on each side
    for w,c in((1,2.15),(3,2.15)):put(0,w,1.78,.10,.045,c,2.36,.022);put(0,w,1.90,.035,.085,c,2.425,.042);put(0,w,.12,.17,.06,c,2.285,.030)
    m=g((10,3),'white');S0,S1=SZ0,SZ1;ri=LD/10;td=(S1-S0)/9
    pan(m,0,0,S1,S0,.30,LD+.18,.98,LD+.98-.0,1.5,-1);pan(m,0,0,S0,S1,LD+.30,U+.18,LD+.98,U+.98,-1.5,1)
    # what stands under the flights: paneled sides down to the floor of the hall; behind the left one the stairs go on down to the basement
    W0='white';u0=lambda z:ri+(S1-z)*ri/td-.26;u1=lambda z:LD+ri+(z-S0)*ri/td-.26
    for x,s,f,za,zb in((MW+.012,-1,u0,S1-.62,S0),(-MW-.012,1,u1,S0,S1)):
        P=[(x,0,za),(x,0,zb),(x,f(zb),zb),(x,max(f(za),0),za)];flight.quad(m,W0,*P,(s,0,0));flight.quad(m,W0,*[(x-s*.024,b,c) for _,b,c in P],(-s,0,0))
        a,b=(za,zb) if f is u1 else (za-.45,zb);pan(m,0,0,a,b,0,0,f(a)-.03,f(b)-.03,x,s)
    M_=g((10,2),W0);x0,x1=-1.5,-MW;[vic.bx(M_,W0,x1-x0,.10,.02,((x0+x1)/2,2.22+.12*0,S1-.012))]
    # the landing: panels below its window sill
    for w,p,q in((0,-1.5,1.5),(1,LZ,-ZA+.02),(3,LZ,-ZA+.02)):
        n=max(1,round((q-p)/.75));put(11,w,q-p,.04,.040,(p+q)/2,.74,.020)
        for i in range(n):cc=p+(q-p)*(i+.5)/n;W=(q-p)/n-.14;[put(11,w,W,.020,.013,cc,yy,.0065) for yy in(.22,.62)];[put(11,w,.020,.42,.013,cc+e*(W/2-.01),.42,.0065) for e in(-1,1)]
    m=g((11,4),'white')
    for r,w,lo,hi in((11,0,-1.5,1.5),(11,1,LZ,-ZA),(11,3,LZ,-ZA),(10,1,S0,S1),(10,3,S0,S1)):
        al=w in(0,2);b=(LZ if r==11 else S0) if w==0 else (-1.5 if w==1 else 1.5);s=1 if w<2 else -1;vic.mold(g((r,4),'white'),'white',CROWN,lo,hi,(lambda c,v,o:(c,TOP+v,b+s*o)) if al else (lambda c,v,o:(b+s*o,TOP+v,c)))
CROWN=[(0,-.15),(.012,-.15),(.012,-.125),(.022,-.118),(.022,-.085),(.050,-.055),(.075,-.045),(.075,-.028),(.095,-.022),(.095,0)]
REG=dict(n='Brick colonial',model='Brick colonial',style='Colonial Revival',look=5,after='cape',heat='rad()',tp="[('bt_porc','#f4f2ea')]",ent=['porch',0,5.6,0],
 note='Around 1900 many Americans looked back at the brick houses of the 1700s and built new ones in their spirit: the door in the middle, the same windows left and right, a wide hall inside. This one adds what a family of 1926 wanted: a sunroom, a garage and three bathrooms.',
 hs=dict(sky='sky2',yr=1926,sz='Extra large',r0=0,d='Red brick, black shutters, a portico with two slender columns and a slate roof between tall end chimneys. A staircase with three different balusters on every step climbs past a great arched window. There is a sunroom with a deck on top, a model railroad in the attic and a garage with two doors.'),
 lot="""n='Brick colonial',D=17.2,gy=.45,dx=9.92,px=0,front=(0,7.3),drive=(8.56,3.2),ground='lawn',yard='brk',lab=11.6,letter='mblack',
  body=[(-6.34,6.34,-4.84,4.84),(-9.38,-6.34,-3.04,3.04),(-1.64,1.64,-6.04,-4.84),(6.34,13.14,-4.64,3.74)],flat=[(-1.40,1.40,4.8,6.30),(-6.2,-2.0,-8.2,-4.8),(6.9,8.6,-5.62,-4.6),(6.7,13.14,3.7,5.0)],
  step=[(-1.25,1.25,6.29,6.93,-.02,-.45),(-5.3,-2.9,-8.86,-8.2,-.45,-.02),(7.0,8.5,-6.28,-5.62,-.45,-.02),(6.7,13.14,5.0,8.6,-.02,-.43)],
  low=[],path=[(0,8.4),(0,7.4),(0,6.4)],back=[(-4.1,-10.2),(-4.1,-9.4),(-4.1,-8.6)],wstep=[(-1.3,1.3,6.2,7.05),(-5.4,-2.8,-9.0,-8.1),(6.9,8.6,-6.4,-5.5)],
  edge=[(-6.36,6.36,-4.86,4.86),(-9.40,-6.3,-3.06,3.06),(-1.66,1.66,-6.06,-4.8),(6.3,13.16,-4.66,3.76),(-1.45,1.45,4.8,6.34),(-6.25,-1.95,-8.25,-4.8),(6.85,8.65,-5.66,-4.6),(6.7,13.14,3.7,5.0)],
  lamps=[(0,5.45,2.3,.8),(6.80,3.9,1.85,.4),(9.92,3.9,1.85,.4),(12.98,3.9,1.85,.4),(-5.2,-5.0,1.85,.4)],park=[('car_wagon',8.38,7.4,'#5a2f2a',0,.0)]""",
 yard="[]")   # its things stand in yards.py
