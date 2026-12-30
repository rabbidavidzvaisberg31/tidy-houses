"""A Cape Cod house of 1938: low walls of white cedar shingles under a steep roof, a great chimney in the middle with a hearth on each side, three small dormers with window seats, a long one behind, and a breezeway to a two-car garage. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi,sin,cos
from ext import *
from dorm import Roof
PIN=(.60,.44,.28);TIL=(.60,.60,.58);BRK=(.50,.30,.24);CON=(.50,.50,.48);BLU=(.45,.47,.50);G=0;EXT=26;WOOD='white';U=2.72;H1,HU=2.42,2.30;GY=-.38
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-5.66,5.66;D=4.4;L_,R_=-1.42,1.42;XA,ZA=5.80,4.54;SL=.88;EV=3.12;RY=EV+ZA*SL
XN=2.44;NZ0,NZ1=2.56,3.86;NW_=.62;DX=(-3.54,0.,3.54)          # the front bedrooms end here; the window seats beyond, in the dormers
SB=5.0;SH=.22;YB=5.30                                         # the long dormer behind: half its inside width, its slope, its height at the back wall
WX0,WX1,WZ0,WZ1=5.78,8.50,-3.10,1.70;GX0,GX1,GZ0,GZ1=8.62,14.50,-3.60,2.50   # breezeway, garage
CP=lambda q=0:dict(p=[(0.,-SL,RY-.28),(0.,0.,U+HU)],open=[])
F4=[(-4.95,-4.03),(-3.07,-2.15),(2.15,3.07),(4.03,4.95)];GD=(9.16,13.96)
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='cape',midrail=False,rail='oak',ground=1,gy=GY,lot=[4.3,-1,14,10],path=[0,0,8],foot=[4.4,-.4,11,7],clip=99.,cutpoly=1,rooms=[
 R('hall','Front hall',-1.3,1.3,-1.25,D,PIN,.02),R('living','Living room by the hearth',A,L_,-D,D,PIN,.5),R('dining','Dining room',R_,B_,1.0,D,PIN,-.5),R('kitchen','Keeping-room kitchen',R_,B_,-D,.88,PIN,-2.6),
 R('butt','Buttery',-1.3,1.3,-D,-2.27,PIN,pi),R('mud','Breezeway and mudroom',WX0,WX1,-.70,WZ1,BRK,.2),R('wash','Guest bathroom',WX0,6.92,WZ0,-.82,TIL,2.6),R('laun','Laundry',7.04,WX1,WZ0,-.82,BRK,pi),R('garage','Garage',GX0,GX1,GZ0,GZ1,CON,pi,G,2.62),
 R('landu','Upstairs hall',-1.3,1.3,-1.25,XN,PIN,pi,U,HU),R('main','Main bedroom',A,L_,-1.5,XN,PIN,.5,U,HU),R('two','Second bedroom',R_,B_,-1.25,XN,PIN,-.5,U,HU),
 R('pasu','Back passage',.45,1.3,-3.30,-1.37,PIN,pi,U,HU),R('bathu','Bathroom',-1.3,.33,-D,-2.27,TIL,2.6,U,HU),R('linen','Linen closet',.45,1.3,-D,-3.42,PIN,pi,U,HU),
 R('mbath','Main bathroom',-SB,-3.17,-D,-1.62,TIL,2.7,U,HU),R('dress','Dressing room',-3.05,L_,-D,-1.62,PIN,2.8,U,HU),R('three','Cousins’ bunk room',R_,SB,-D,-1.37,PIN,-2.6,U,HU),
 R('nookl','Window seat, main bedroom',DX[0]-NW_,DX[0]+NW_,NZ0,NZ1,PIN,0,U,1.98),R('nookm','Window seat, upstairs hall',-NW_,NW_,NZ0,NZ1,PIN,0,U,1.98),R('nookr','Window seat, second bedroom',DX[2]-NW_,DX[2]+NW_,NZ0,NZ1,PIN,0,U,1.98),
 R('cst','Cellar stair hall',-1.3,1.3,-1.25,4.3,CON,.05,-2.70,2.35),R('rump','Rumpus room',-5.5,L_,-1.0,4.3,PIN,.5,-2.70,2.35),R('ship','Model shipyard',-5.5,L_,-4.3,-1.12,CON,2.6,-2.70,2.35),R('mech','Furnace room',R_,5.5,-4.3,-.20,CON,-2.6,-2.70,2.35),R('jam','Preserves and potting room',R_,5.5,-.08,4.3,CON,-.5,-2.70,2.35),
 R('stoop','Front step',-1.0,1.0,ZA,5.34,BLU,0,G,2.4),R('terr','Back terrace',-5.6,2.4,-7.6,-ZA,BLU,pi,G,2.4),R('bstep','Breezeway step',6.1,8.2,WZ1+.14,2.60,BLU,0,G,2.3),R('kstep','Laundry step',6.85,8.20,-4.0,WZ0-.14,BLU,pi,G,2.3),R('apron','Driveway',9.0,14.1,GZ1+.14,4.2,CON,0,G,2.4)],
 win=[(1,2,*F4[0],.72,2.08,1),(1,2,*F4[1],.72,2.08,1),(2,2,*F4[2],.72,2.08,1),(2,2,*F4[3],.72,2.08,1),(1,1,2.3,3.2,.72,2.08,1),(1,1,-.35,.55,.72,2.08,1),(1,1,-3.0,-2.1,.72,2.08,1),(2,3,2.35,3.25,.72,2.08,1),(3,0,3.1,4.6,1.12,2.08,2),(3,3,-3.9,-3.15,1.12,2.08,1),(4,0,-.35,.35,1.12,2.08,1),
  (5,2,6.05,6.62,.95,2.08,1),(6,0,6.0,6.6,1.20,2.08,1),(8,3,-2.6,-1.8,1.15,2.05,1),(8,3,.7,1.5,1.15,2.05,1),(8,0,10.2,11.1,1.15,2.05,1),(8,0,12.0,12.9,1.15,2.05,1),
  (10,1,-.55,.35,.72,1.92,1),(11,3,-.55,.35,.72,1.92,1),(13,0,-.75,.0,.98,1.92,1),(15,0,-4.45,-3.75,.98,1.92,1),(16,0,-2.6,-1.9,.98,1.92,1),(17,0,2.1,2.95,.78,1.92,1),(17,0,3.6,4.45,.78,1.92,1)]+[(i,2,c-.44,c+.44,.98,1.82,1) for i,c in zip((18,19,20),DX)],
 doors=[(0,1,1.1,2.6,2.12),(0,2,3.15,4.02,2.05),(0,3,-1.12,-.36,2.05),(2,3,2.5,3.4,2.05),(1,4,-3.75,-2.95,2.05),(3,4,-3.75,-2.95,2.05),(3,5,-.12,.72,2.05),(5,6,5.95,6.64,2.0),(5,7,7.12,7.92,2.05),(5,8,.35,1.20,2.05),
  (9,10,.15,.95,2.0),(9,11,-1.14,-.40,2.0),(9,12,.47,1.28,2.05),(12,13,-3.15,-2.42,2.0),(12,14,.55,1.2,2.0),(12,17,-3.15,-2.38,2.0),(10,15,-4.55,-3.80,2.0),(10,16,-2.65,-1.90,2.0),(10,18,DX[0]-.56,DX[0]+.56,1.90),(9,19,-.56,.34,1.90),(11,20,DX[2]-.56,DX[2]+.56,1.90),
  (21,22,3.35,4.15,2.05),(21,24,-1.13,-.35,2.05),(21,25,3.35,4.15,2.05),(22,23,-4.4,-3.6,2.05),
  (0,26,-.46,.46,2.05),(1,27,-4.2,-2.6,2.10),(5,28,6.95,7.85,2.05),(7,29,7.13,7.93,2.05),(8,30,*GD,2.25)],
 out={i:(5,) for i in range(26,31)},bare=[],sky=[],stairs=[dict(a=0,b=9,x0=.35,x1=1.3,z0=-.30,z1=2.90,ax=1,s=-1,n=13,well=[.35,1.3,-.30,XN],flip=1,cap=2.38,main=1)],
 vault={i:CP() for i in(9,10,11)},under={21:'plain',23:'plain',24:'raw',25:'plain',22:'fin'})
import base as Bs
PLAN['stairs'].append(Bs.below(0,.35,1.3,-.30,main=1,flip=1,a=21))
FR,BK_=Roof(RY,0.,SL,ZA+.24,1),Roof(RY,0.,SL,ZA+.24,-1)
YE=U+1.98+.17;DM=[(c,NW_+.14,NZ1+.14,YE,.13,.16) for c in DX]
YT=(YB+SH*ZA-SH/SL*RY)/(1-SH/SL);FT=(RY-YT)/SL           # where the long dormer's roof leaves the big one
OX=.26;WE,WS=2.68,.62;WZC,WH=(WZ0+WZ1)/2,(WZ1-WZ0)/2+.14;GE,GS=2.86,.74;GZC,GH=(GZ0+GZ1)/2,(GZ1-GZ0)/2+.14;WR,GR=WE+WH*WS,GE+GH*GS
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;b=-.05
    for w,p,q,at in((2,-XA,XA,ZA),(0,-XA,XA,-ZA),(1,-ZA,ZA,-XA),(3,-ZA,ZA,XA)):
        W(w,3,p,q,GY,b,at);W(w,0,p,q,b,EV,at)
        if w%2:W(w,0,p,q,EV,RY,at,[(0,RY-EV),(2*ZA,RY-EV),(ZA,0)])
    X=XA+OX;FR.draw(s,-X,X,DM);[FR.dormer(s,d) for d in DM]
    k=SB+.14;W(0,0,-k,k,EV-.02,YB,-ZA)                    # the long dormer
    for q in(-1,1):p,r=sorted((q*k,q*X));BK_.patch(s,[(p,0),(r,0),(r,BK_.e),(p,BK_.e)]);h=YT-EV;W(1 if q<0 else 3,0,-ZA,-FT,EV,YT,q*k,[(0,h),(0,YT-YB),(ZA-FT,0)])
    BK_.patch(s,[(-k,0),(k,0),(k,FT),(-k,FT)]);o=.20;s.slope((-k-.12,YT,-FT),(1,0,0),2*k+.24,(0,-SH,-1),(ZA-FT+o)*np.hypot(1,SH),(0,1,-SH))
    x0,x1=XA,GX0-.14;z0,z1=WZ0-.14,WZ1+.14                # the breezeway
    for w,at in((0,z0),(2,z1)):W(w,3,x0,x1,GY,b,at);W(w,0,x0,x1,b,WE,at)
    s.gable_x(x0,x1,z0,z1,WE,WS,.22,0.,walls=())
    x0,x1=GX0-.14,GX1+.14;z0,z1=GZ0-.14,GZ1+.14            # the garage
    for w,p,q,at in((0,x0,x1,z0),(2,x0,x1,z1),(1,z0,z1,x0),(3,z0,z1,x1)):W(w,3,p,q,GY,b,at);W(w,0,p,q,b,GE,at)
    s.gable_x(x0,x1,z0,z1,GE,GS,.24,.24,walls=(1,3),mat=0)
    # before the garage: a level stretch, then down to the street
    zf,r=GZ1+.14,3.2;h=-GY;s.PL.append((EXT,26,(9.0,0,4.16),(1,0,0),unit((0,GY+.01,r)),5.1,float(np.hypot(GY,r))+.08,unit((0,r,-GY)),COL[3],[]))
    for w,x in((1,9.0),(3,14.1)):W(w,3,zf,4.2,GY,-.004,x);W(w,3,4.2,4.2+r,GY,-.004,x,[(0,h),(r,h),(0,0)])
def shut(t,w,u,lo,hi,at,W=.40):   # a louvered shutter beside a window, held by an iron S
    H=hi-lo;m=(lo+hi)/2;bar=t.bar
    for e in(-1,1):bar(w,u+e*(W/2-.03),m,at,.030,.06,H,.034,'trenc')
    for y in(lo+.04,m-.02,hi-.035):bar(w,u,y,at,.030,W-.08,.08,.034,'trenc')
    bar(w,u,m,at,.014,W-.06,H-.04,.012,'trenc');n=max(6,round(H/.072))
    for i in range(n):bar(w,u,lo+.09+(H-.17)*(i+.5)/n,at,.030,W-.115,.034,.016,'trenc')
def panes(t,glass,w,a,b,lo,hi,at,nx,ny1,ny2,cas=.105,head=.13,sill=True):   # a sash window: so many panes above and below, a plain frame, a small cornice
    B,bar=t.B,t.bar;c=(a+b)/2;W=b-a;H=hi-lo;m=(lo+hi)/2;t.sash(glass,w,a,b,lo,hi,at);mid=lo+H*ny2/(ny1+ny2);bar(w,c,mid,at,-.064,W,.042,.045)
    for y0,y1,n in((lo+.02,mid,ny2),(mid,hi-.02,ny1)):
        for i in range(1,n):bar(w,c,y0+(y1-y0)*i/n,at,-.072,W-.05,.018,.026)
    for i in range(1,nx):bar(w,a+.03+(W-.06)*i/nx,m,at,-.072,.018,H-.05,.026)
    for q in(a-cas/2,b+cas/2):bar(w,q,m,at,.016,cas,H+.02,.042)
    bar(w,c,hi+head/2,at,.020,W+2*cas+.02,head,.05);bar(w,c,hi+head+.012,at,.036,W+2*cas+.08,.028,.085)
    if sill:bar(w,c,lo-.03,at,.044,W+2*cas+.05,.055,.13)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;gm=lambda mt:t.g(EXT,mt)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a
        if w==2 and lo>3:panes(t,glass,w,a,b,lo,hi,at,3,2,2,.075,.09);continue
        wide=W>1.2
        if wide:
            t.sash(glass,w,a,b,lo,hi,at);bar(w,c,(lo+hi)/2,at,-.05,.07,hi-lo,.075)
            for u,v in((a,c-.035),(c+.035,b)):[bar(w,u+(v-u)*i/3,(lo+hi)/2,at,-.072,.018,hi-lo-.05,.026) for i in(1,2)];[bar(w,(u+v)/2,lo+(hi-lo)*i/3,at,-.072,v-u-.03,.018,.026) for i in(1,2)]
            for q in(a-.052,b+.052):bar(w,q,(lo+hi)/2,at,.016,.105,hi-lo+.02,.042)
            bar(w,c,hi+.065,at,.020,W+.23,.13,.05);bar(w,c,lo-.03,at,.044,W+.26,.055,.13);continue
        big=hi-lo>1.1;panes(t,glass,w,a,b,lo,hi,at,3 if W>.7 else 2,3 if big else 2,2)
        if w==2 and lo<3 and abs(c)<5.5:[shut(t,w,c+e*(W/2+.105+.215),lo-.02,hi+.02,at) for e in(-1,1)]   # shutters in front, boxes for flowers below
        if w==2 and lo<3 and abs(c)<5.5:
            z=at+.15;B(W+.16,.19,.20,(c,lo-.17,z));B(W+.20,.03,.24,(c,lo-.085,z));[B(.05,.14,.14,(c+e*W*.36,lo-.33,at+.08)) for e in(-1,1)];_flowers(gm,c,W+.10,lo-.07,z)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a
        if W>3:   # the garage door
            for q in(a-.08,b+.08):bar(w,q,(lo+hi)/2,at,.018,.16,hi-lo+.02,.05)
            bar(w,c,hi+.10,at,.022,W+.36,.20,.055);bar(w,c,hi+.215,at,.045,W+.44,.03,.11);continue
        if w==2 and abs(c)<.1:   # the front door: flat pillars, a light of five panes, a band and a small cornice
            for q in(-1,1):
                x=q*(W/2+.135);B(.20,hi+.34,.06,(x,(hi+.34)/2,at+.030));B(.25,.16,.08,(x,.08,at+.040));B(.24,.06,.08,(x,hi+.30,at+.040));[B(.024,hi-.12,.014,(x+e*.05,hi/2+.13,at+.064),'trenc') for e in(-.9,0,.9)]
            B(W+.04,.045,.09,(0,hi+.022,at-.01));B(W,.20,.02,(0,hi+.145,at-.03),'lampg');[B(.022,.20,.03,(-W/2+W*i/5,hi+.145,at-.016)) for i in range(1,5)];B(W+.10,.05,.05,(0,hi+.265,at+.01))
            B(W+.56,.20,.07,(0,hi+.41,at+.035));B(W+.68,.045,.15,(0,hi+.53,at+.075));B(W+.60,.035,.10,(0,hi+.495,at+.05));[B(.034,.034,.03,(-W/2-.22+(W+.44)*i/15,hi+.468,at+.085)) for i in range(16)];bar(w,0,-.021,at,-.05,W+.02,.05,.17);continue
        for q in(a-.055,b+.055):bar(w,q,(lo+hi)/2,at,.018,.11,hi-lo,.045)
        bar(w,c,hi+.075,at,.022,W+.24,.15,.05);bar(w,c,hi+.165,at,.045,W+.32,.03,.10);bar(w,c,-.021,at,-.07,W+.02,.05,.17)
    # corner boards, a plain board under the eaves, boards along the gables
    for x in(-XA,XA):
        for z in(-ZA,ZA):sx,sz=np.sign(x),np.sign(z);B(.13,EV+.02,.03,(x-sx*.055,EV/2-.03,z+sz*.013));B(.03,EV+.02,.13,(x+sx*.013,EV/2-.03,z-sz*.055))
    B(2*XA+.04,.20,.034,(0,EV-.17,ZA+.016));B(2*(XA+OX),.035,.20,(0,EV-.135,ZA+.12));B(2*(XA+OX),.11,.03,(0,EV-.24*SL-.03,ZA+.235))
    k=SB+.14
    for q in(-1,1):B(XA+OX-k,.11,.03,(q*(XA+OX+k)/2,EV-.24*SL-.03,-ZA-.235));B(.12,YB-EV+.02,.034,(q*(k-.05),(YB+EV)/2-.02,-ZA-.014))
    [t.rakex(0,ZA+.24,RY,SL,x,.17,.04) for x in(-XA-OX+.02,XA+OX-.02)];[t.rakex(0,ZA+.02,RY-.10,SL,q*(XA+.018),.15,.034) for q in(-1,1)]
    B(2*k+.24,.10,.03,(0,YB-.20*SH-.05,-ZA-.195));B(2*k,.16,.034,(0,YB-.15,-ZA-.016));l=(ZA-FT+.2)*np.hypot(1,SH)
    for q in(-1,1):B(.03,.11,l,(q*(k+.115),(YT+YB-.2*SH)/2-.055,-(FT+ZA+.2)/2),rx=-np.arctan(SH))
    for d in DM:FR.trim(t,d,(0,0,0,0,U+.98,U+1.82));FR.flash(t,d)
    for q in(-1,1):   # a half-moon light high in each gable
        x=q*(XA+.012);y0=6.05;r=.30;n=12;p=[(cos(i*pi/n),sin(i*pi/n)) for i in range(n+1)]
        for (a,b_),(c,d) in zip(p,p[1:]):B(.045,.055,np.hypot(c-a,d-b_)*r+.02,(x+q*.01,y0+(b_+d)*r/2,(a+c)*r/2),rx=-np.arctan2(d-b_,c-a))
        for i in range(6):v=r*(i+.5)/6;B(.02,r/6+.004,2*np.sqrt(r*r-v*v),(x,y0+v,0),'trenc')
        B(.06,.06,.76,(x+q*.014,y0-.02,0))
    # the chimney, broad and square, in the middle of the ridge
    B(1.30,1.95,.96,(0,RY+.30,-.10),'brickt')
    for y,o in((RY+1.02,.05),(RY+1.09,.10),(RY+1.16,.10),(RY+1.23,.05)):B(1.30+o*2,.066,.96+o*2,(0,y,-.10),'brickt')
    B(1.22,.05,.88,(0,RY+1.285,-.10),'stonec')
    for x in(-.38,0,.38):t.lathe([(0,0),(.115,0),(.10,.30),(.118,.33),(.118,.36),(.082,.36),(.082,.10),(0,.10)],(x,RY+1.30,-.10),14,'terra')
    None
    # breezeway and garage: boards at the corners and eaves
    x0,x1=XA,GX0-.14
    for z,q in((WZ0-.14,-1),(WZ1+.14,1)):B(x1-x0,.15,.034,((x0+x1)/2,WE-.13,z+q*.016));B(x1-x0,.10,.03,((x0+x1)/2,WE-.22*WS-.03,z+q*.215))
    x0,x1=GX0-.14,GX1+.14
    for z,q in((GZ0-.14,-1),(GZ1+.14,1)):
        B(x1-x0+.04,.17,.034,((x0+x1)/2,GE-.15,z+q*.016));B(x1-x0+.48,.11,.03,((x0+x1)/2,GE-.24*GS-.03,z+q*.235));B(x1-x0+.48,.03,.20,((x0+x1)/2,GE-.13,z+q*.12))
        for x in(x0,x1):sx=1 if x==x1 else -1;B(.13,GE+.02,.03,(x-sx*.055,GE/2-.03,z+q*.013));B(.03,GE+.02,.13,(x+sx*.013,GE/2-.03,z-q*.055))
    [t.rakex(GZC,GH+.24,GR,GS,x,.16,.04) for x in(x0-.22,x1+.22)]
    # the cupola on the garage: louvers, a copper cap, a whale to show the wind
    cx,cz=(GX0+GX1)/2,GZC;y0=GR-.42;B(.92,.62,.92,(cx,y0+.25,cz));B(1.04,.05,1.04,(cx,y0+.58,cz))
    for a in(-1,1):
        for b_ in(-1,1):B(.10,.66,.10,(cx+a*.36,y0+.92,cz+b_*.36))
    B(.62,.62,.62,(cx,y0+.92,cz),'trenc')
    for w in range(4):
        for i in range(7):q=.375*(1 if w>1 else -1);B(*((.66,.045,.03) if w%2==0 else (.03,.045,.66)),(cx+(0 if w%2==0 else q),y0+.66+.085*i,cz+(q if w%2==0 else 0)),rx=.5*np.sign(q) if w%2==0 else 0,rz=-.5*np.sign(q) if w%2 else 0)
    B(1.02,.07,1.02,(cx,y0+1.27,cz));t.lathe([(.60,0),(.46,.08),(.28,.26),(.12,.46),(.04,.58),(0,.60)],(cx,y0+1.30,cz),20,'copper')
    yv=y0+2.52;B(.018,.74,.018,(cx,y0+2.20,cz),'black');t.lathe([(0,0),(.05,.05),(0,.10)],(cx,y0+1.98,cz),10,'brass');B(.60,.018,.018,(cx,y0+2.24,cz),'black');B(.018,.018,.60,(cx,y0+2.24,cz),'black');_whale(gm('brass'),cx,yv,cz)
    # lanterns: by the front door, at the breezeway, either side of the garage door
    for x,z,y in((-.98,ZA,1.86),(7.98,WZ1+.14,1.82),(GD[0]-.32,GZ1+.14,1.95),(GD[1]+.32,GZ1+.14,1.95),(-5.05,-ZA,1.9)):
        q=1 if z>0 else -1;B(.10,.16,.03,(x,y+.04,z+q*.015),'black');B(.025,.025,.13,(x,y+.09,z+q*.08),'black');t.lathe([(0,0),(.055,.0),(.072,.17),(0,.17)],(x,y-.11,z+q*.14),6,'lampg');t.lathe([(0,.0),(.088,.0),(.030,.09),(.012,.13),(0,.13)],(x,y+.06,z+q*.14),6,'black')
    # steps of bluestone on brick, a low railing where the terrace drops away
    B(2.0,.10,5.34-ZA,(0,-.055,(5.34+ZA)/2),'stonec');B(1.90,-GY-.10,5.30-ZA,(0,(GY-.10)/2,(5.30+ZA)/2),'brickt');B(2.3,.16,.36,(0,GY+.08,5.50),'stonec')
    B(2.1,.10,2.60-WZ1-.14,(7.15,-.055,(2.60+WZ1+.14)/2),'stonec');B(2.0,-GY-.10,2.56-WZ1-.14,(7.15,(GY-.10)/2,(2.56+WZ1+.14)/2),'brickt');B(1.7,.16,.36,(7.15,GY+.08,2.76),'stonec')
    B(1.35,.10,.76,(7.525,-.055,-3.62),'stonec');B(1.25,-GY-.10,.72,(7.525,(GY-.10)/2,-3.60),'brickt');B(1.2,.16,.36,(7.525,GY+.08,-4.16),'stonec')
    B(8.0,.10,7.6-ZA,(-1.6,-.055,-(7.6+ZA)/2),'stonec');B(7.9,-GY-.10,7.55-ZA,(-1.6,(GY-.10)/2,-(7.55+ZA)/2),'brickt');B(3.2,.16,.36,(-1.6,GY+.08,-7.76),'stonec')
    None
def _whale(m,x,y,z,L=.92):   # a flat whale cut from sheet metal
    P=np.array([(-.50,.02),(-.47,.10),(-.36,.155),(-.20,.165),(-.02,.135),(.14,.075),(.27,.035),(.34,.055),(.40,.13),(.50,.175),(.475,.09),(.485,.0),(.42,.0),(.35,-.035),(.20,-.055),(.02,-.085),(-.10,-.13),(-.14,-.09),(-.30,-.095),(-.44,-.06)])*L
    from shapely.geometry import Polygon
    from shapely.ops import triangulate
    T=[t for t in triangulate(Polygon(P)) if Polygon(P).contains(t.representative_point())];V,F=[],[]
    for t in T:
        q=list(t.exterior.coords)[:3];a=(q[1][0]-q[0][0])*(q[2][1]-q[0][1])-(q[2][0]-q[0][0])*(q[1][1]-q[0][1]);q=q if a>0 else q[::-1]
        for s in(1,-1):b=len(V);V+=[(x+p[0],y+p[1],z+s*.007) for p in q];F.append((b,b+1,b+2) if s>0 else (b,b+2,b+1))
    V=np.array(V);N=np.array([(0,0,1)]*3+[(0,0,-1)]*3)[np.arange(len(V))%6];m.add('brass',V,np.array(F),V[:,[0,1]],(1,1,1),N.astype(float))
def _flowers(gm,c,W,y,z):   # a window box in bloom
    rg=np.random.default_rng(round(abs(c)*100));gr,fl=gm('pgre'),gm('pflo')
    for k in range(round(W*105)):
        p=np.array((c+rg.uniform(-.5,.5)*W,y+rg.uniform(-.05,.14),z+rg.uniform(-.10,.14)));v=rg.normal(size=3);v[1]=abs(v[1]);v/=np.linalg.norm(v);u=np.cross(v,(.3,.2,1.));u/=np.linalg.norm(u);w=np.cross(u,v);l=.045*rg.uniform(.8,1.4);P=np.array([p-u*l*.5,p+w*l,p+u*l*.5,p-w*l]);n=np.tile(v*.6+np.array((0,.6,.3)),(8,1));gr.add('pgre',np.r_[P,P],np.array([(0,1,2),(0,2,3),(4,6,5),(4,7,6)]),np.zeros((8,2)),(1,1,1),n/np.linalg.norm(n,axis=1,keepdims=True))
        if k%3==0:
            r=.030*rg.uniform(.8,1.3);q=p+np.array((0,.045,.02));v=np.array((rg.uniform(-.4,.4),.6,.8));v/=np.linalg.norm(v);u=np.cross(v,(1,0,0));u/=np.linalg.norm(u);w=np.cross(v,u);P=np.array([q+v*.012]+[q+r*(cos(j*pi/3)*u+sin(j*pi/3)*w) for j in range(6)]);F=np.array([(0,1+j,1+(j+1)%6) for j in range(6)]);F=F if np.cross(P[2]-P[0],P[1]-P[0])@v<0 else F[:,::-1];fl.add('pflo',P,F,np.zeros((7,2)),(1,1,1),np.tile(v,(7,1)))
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    # beams in the keeping room and the buttery, a paneled wall round the living room hearth, boards halfway up in hall, kitchen and dining room
    WD='oak#8a6a4c'
    q=PLAN['rooms'][3];m=g((3,4),WD);n=6
    for i in range(n):x=q[2]+(q[3]-q[2])*(i+.5)/n;vic.bx(m,WD,.13,.13,q[5]-q[4]-.01,(x,H1-.065,(q[4]+q[5])/2))
    vic.bx(m,WD,q[3]-q[2]-.01,.20,.20,((q[2]+q[3])/2,H1-.10,-1.76))
    for r,h in((0,.92),(2,.86),(3,.92),(4,.92),(5,1.05),(9,.86)):
        x0,x1,z0,z1=RMS[r][2:6];Y=RMS[r]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1);hs=sorted((a-.12,b_+.12) for q0,k,a,b_,lo_,t_,n in PLAN['win'] if (q0,k)==(r,w) and lo_<h+.06)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                u=x
                for a,c in [v for v in hs if v[1]>x and v[0]<p]+[(p,p)]:
                    a=min(a,p)
                    if a-u>.08:
                        put(r,w,a-u,.045,.034,(u+a)/2,h,.017);put(r,w,a-u,.028,.020,(u+a)/2,h-.036,.010);n=max(1,round((a-u)/(.16 if r!=2 else .62)))
                        if r!=2:[put(r,w,.010,h-.17,.007,u+(a-u)*i/n,(h+.10)/2,.0035) for i in range(1,n)]
                        else:   # the dining room: raised panels
                            d=(a-u)/n
                            for i in range(n):
                                cc=u+d*(i+.5);W=d-.12
                                if W>.10:[put(r,w,W,.018,.012,cc,y,.006) for y in(.24,h-.13)];[put(r,w,.018,h-.37,.012,cc+e*(W/2-.009),(h+.11)/2,.006) for e in(-1,1)]
                    u=max(u,c)
                x=k
    for i in range(12):   # boards from floor to ceiling on the living room's hearth wall
        a=-3.0+.21*i
        if not(-2.55<a+.1<-.98):put(1,3,.012,H1-.20,.009,a,H1/2+.06,.0045)
REG=dict(n='Cape Cod house',model='Cape Cod house',style='Cape Cod',look=5,after='neco',heat='rad()',tp="[('bt_porc','#f4f2ea')]",ent=['stoop',0,5.0,0],
 note='The first houses of this kind were built low and close to the ground, with one great chimney in the middle, so that several rooms could share its warmth. Look for the three little dormers: each one holds a window seat.',
 hs=dict(sky='sky2',yr=1938,sz='Large',r0=0,d='Shingled walls, blue shutters and flower boxes under a steep roof with three small dormers. One big chimney warms the living room and the kitchen. Upstairs are window seats and a bunk room for cousins, in the cellar a model shipyard and a rumpus room, and a breezeway leads to a garage for two cars.'),
 lot="""n='Cape Cod house',D=16.6,gy=.38,dx=11.56,px=0,front=(0,6.4),drive=(7.36,2.55),ground='lawn',yard='cod',lab=8.4,letter='mblack',
  body=[(-5.80,5.80,-4.54,4.54),(5.80,8.48,-3.24,1.84),(8.48,14.64,-3.74,2.64)],flat=[(-1.0,1.0,4.5,5.34),(-5.6,2.4,-7.6,-4.5),(6.1,8.2,1.8,2.6),(6.85,8.20,-4.0,-3.2),(9.0,14.1,2.6,4.2)],
  step=[(-1.15,1.15,5.34,5.68,-.02,-.38),(-3.2,0.0,-7.94,-7.6,-.38,-.02),(6.3,8.0,2.6,2.94,-.02,-.38),(6.93,8.13,-4.34,-4.0,-.38,-.02),(9.0,14.1,4.2,7.4,-.02,-.36)],
  low=[],path=[(0,7.4),(0,6.6),(0,5.6)],back=[(-1.6,-9.4),(-1.6,-8.6),(-1.6,-7.8)],wstep=[(-1.2,1.2,5.2,5.8),(-3.3,.1,-8.1,-7.5),(6.2,8.1,2.5,3.1),(6.85,8.20,-4.5,-3.9)],
  edge=[(-5.82,5.82,-4.56,4.56),(5.78,8.50,-3.26,1.86),(8.46,14.66,-3.76,2.66),(-1.05,1.05,4.5,5.38),(-5.65,2.45,-7.65,-4.5),(6.05,8.25,1.8,2.65),(6.80,8.25,-4.05,-3.2),(9.0,14.1,2.6,4.2)],
  lamps=[(-.98,4.75,1.8,.5),(7.98,2.0,1.75,.4),(8.84,2.8,1.9,.5),(14.28,2.8,1.9,.5)],park=[('car_wagon',10.35,6.9,'#4f6a5c',0,.0)]""",
 yard="[]")   # its things stand in yards.py
