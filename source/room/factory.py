"""The factory lofts: a brick mill of 1896 with steel windows, a loading dock, a saw-tooth roof, a water tank and a tall chimney, made into three homes in 2009"""
import numpy as np,make as K,vic
from math import pi
from ext import *
FLO=(.44,.32,.21);TIL=(.50,.50,.49);CON=(.48,.47,.45);G=0;EXT=16;WOOD='black';U=4.25;H1=4.0;H2=3.65
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
L0,L1,Z_0,Z_1=-8.66,8.66,-5.76,5.76
FW=[(-8.1,-5.7),(-4.7,-2.3)];FR=[(2.3,4.7),(5.7,8.1)]   # the bays of the front
PLAN=dict(H=H1,tx=.10,u0=.73,hdri='je_gray_park',style='factory',rail='black',ground=1,gy=-.9,lot=[0,0,11.4,9.5],path=[0,0,9.9],foot=[0,0,9.4,7.0],rooms=[
 R('one','Loft one',L0,-1.67,-1.4,Z_1,FLO,.6),R('onebed','Loft one bedroom',L0,-4.9,Z_0,-1.52,FLO,.6),R('onebath','Loft one bathroom',-4.78,-1.67,-3.4,-1.52,TIL,.4),R('onecl','Loft one closet and laundry',-4.78,-1.67,Z_0,-3.52,CON,.4),
 R('lobby','Lobby',-1.55,1.55,Z_0,Z_1,CON,0),R('two','Loft two',1.67,L1,-1.4,Z_1,FLO,-.6),R('twobed','Loft two bedroom',5.42,L1,Z_0,-1.52,FLO,-.5),R('twocl','Loft two closet',4.12,5.30,Z_0,-1.52,FLO,0),R('twobath','Loft two bathroom',1.67,4.0,-3.6,-1.52,TIL,-.3),R('mech','Boiler room',1.67,4.0,Z_0,-3.72,CON,-.2),
 R('landing','Upstairs landing',-1.55,1.55,Z_0,Z_1,FLO,pi,U,H2),R('three','Loft three',L0,-1.67,Z_0,Z_1,FLO,.6,U,H2),R('threebed','Loft three bedroom',1.67,L1,1.0,Z_1,FLO,-.6,U,H2),R('threecl','Loft three closet',1.67,4.4,-1.6,.88,FLO,-.3,U,H2),R('threebath','Loft three bathroom',4.52,L1,-1.6,.88,TIL,-.4,U,H2),R('studio','Studio',1.67,L1,Z_0,-1.72,FLO,-.6,U,H2),
 R('porch','Loading dock',-5.2,5.2,5.9,7.9,(.50,.48,.45),.1,G,3.4),R('patio','Back landing',-1.55,1.55,-7.3,-5.9,(.50,.48,.45),pi,G,3.0)],
 win=[(0,2,a,b,.85,3.35,3) for a,b in FW]+[(5,2,a,b,.85,3.35,3) for a,b in FR]+[(0,1,-.6,1.8,.85,3.35,3),(0,1,2.6,5.0,.85,3.35,3),(5,3,-.6,1.8,.85,3.35,3),(5,3,2.6,5.0,.85,3.35,3),(1,1,-4.85,-2.45,.85,3.35,3),(1,0,-7.9,-5.7,.85,3.35,3),(3,0,-3.8,-2.6,1.6,3.35,2),(6,3,-4.85,-2.45,.85,3.35,3),(6,0,5.95,8.15,.85,3.35,3),(9,0,2.4,3.4,1.9,3.35,1),
  (4,2,-.95,.95,2.62,3.35,3),(10,2,-1.15,1.15,.7,3.1,3),(10,0,-1.1,.1,1.0,3.1,2)]+[(11,2,a,b,.7,3.1,3) for a,b in FW]+[(12,2,a,b,.7,3.1,3) for a,b in FR]+[(11,1,2.6,5.0,.7,3.1,3),(11,1,-.6,1.8,.7,3.1,3),(11,1,-4.85,-2.45,.7,3.1,3),(11,0,-7.9,-5.7,.7,3.1,3),(11,0,-4.6,-2.4,.7,3.1,3),(12,3,2.6,5.0,.7,3.1,3),(14,3,-.9,.3,1.3,3.1,2),(15,3,-4.85,-2.45,.7,3.1,3),(15,0,5.95,8.15,.7,3.1,3),(15,0,2.1,4.2,.7,3.1,3)],
 doors=[(0,4,2.7,4.1,2.4),(4,5,2.7,4.1,2.4),(0,1,-7.3,-6.2,2.3),(0,2,-3.7,-2.8,2.2),(1,3,-4.9,-4.0,2.2),(5,6,6.3,7.4,2.3),(5,8,2.2,3.1,2.2),(6,7,-3.9,-3.0,2.2),(4,9,-5.1,-4.2,2.2),
  (10,11,2.7,4.1,2.4),(10,12,2.7,3.6,2.2),(10,15,-5.05,-4.15,2.2),(12,13,2.3,3.2,2.2),(12,14,6.3,7.2,2.2),(4,16,-.75,.75,2.4),(4,17,-1.25,-.35,2.2)],
 out={16:(0,5),17:(2,5)},bare=[],sky=[],stairs=[dict(a=4,b=10,x0=.45,x1=1.55,z0=-3.7,z1=2.02,ax=1,s=-1,n=23,well=[.45,1.55,-3.7,1.6],rail=1,frame='black')])
# the basement
import base as Bs
Bs.cellar(PLAN,[('base','Building workshop',-1.55,8.66,-5.76,2.4,Bs.CO,-.4,'plain'),('mech','Old boiler room',-8.66,-1.67,-5.76,-.4,Bs.CO,.5,'plain')],[(0,1,-5.0,-4.1,2.05)],Bs.below(4,.45,1.55,-3.7,rail=1,under=1,frame='black'),('mech','stor','Parcel room'))
X0,X1,Z0,Z1=-8.8,8.8,-5.9,5.9;GY=-.9;EV=8.3;PP=.55;TW=(X0+.25,2.2);TN=3;TH=1.55
TB=[(Z1-.45-(i+1)*3.55,Z1-.45-i*3.55) for i in range(TN)]   # the teeth of the roof, from the front back: glass faces the street, slate runs down behind
WT=(5.7,-1.6);CH=(5.0,-7.05);BY=8.72
DK=(-5.2,5.2,7.9)   # the loading dock
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT)
    for w,a,b,at in((0,X0,X1,Z0),(1,Z0,Z1,X0),(2,X0,X1,Z1),(3,Z0,Z1,X1)):s.wall(w,3,a,b,GY,-.06,at);s.wall(w,0,a,b,-.06,EV+PP,at)
    for w,a,b,at in((2,X0+.22,X1-.22,Z0+.22),(3,Z0+.22,Z1-.22,X0+.22),(0,X0+.22,X1-.22,Z1-.22),(1,Z0+.22,Z1-.22,X1-.22)):s.wall(w,1,a,b,EV-.05,EV+PP,at)   # the inner side of the parapet
    s.slope((X0+.2,EV,Z0+.2),(1,0,0),X1-X0-.4,(0,0,1),Z1-Z0-.4,(0,1,0))
    a,b=TW
    for z0,z1 in TB:
        s.slope((a-.12,EV+TH,z1+.10),(1,0,0),b-a+.24,(0,-(TH-.12),-(z1-z0+.02)),np.hypot(TH-.12,z1-z0+.02),(0,z1-z0,-(TH-.12)))
        for w,x in((1,a),(3,b)):s.wall(w,1,z0,z1,EV,EV+TH,x,[(0,TH-.13),(0,TH),(z1-z0,TH),(z1-z0,.02)])
        s.wall(2,1,a,b,EV,EV+.30,z1)
    for w,a,b,at in((2,DK[0],DK[1],DK[2]),(1,Z1,DK[2],DK[0]),(3,Z1,DK[2],DK[1]),(0,-1.55,1.55,-7.3),(1,-7.3,Z0,-1.55),(3,-7.3,Z0,1.55)):s.wall(w,3,a,b,GY,-.02,at)
LET=dict(L=[(0,0,1,1),(0,0,1,0)],O=[(0,1,1,0),(0,0,1,0),(0,0,1,1),(1,0,1,1)],F=[(0,1,1,0),(0,.5,.8,0),(0,0,1,1)],T=[(0,1,1,0),(.5,0,1,1)],S=[(0,1,1,0),(0,.5,1,0),(0,0,1,0),(0,.5,.5,1),(1,0,.5,1)])
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;g(EXT,'black')
    def steel(w,a,b,lo,hi,at,nx=None,ny=None,o=-.075):   # a factory window: many small panes in thin steel bars, the middle ones tip open
        W=b-a;H=hi-lo;nx=nx or max(2,round(W/.40));ny=ny or max(2,round(H/.42));glass.append((w,a,b,lo,hi,at-(.09 if w>1 else -.09)));c=(a+b)/2;m=(lo+hi)/2
        for q in(a+.02,b-.02):bar(w,q,m,at,o,.045,H,.05,'black')
        for q in(lo+.02,hi-.02):bar(w,c,q,at,o,W,.045,.05,'black')
        for i in range(1,nx):bar(w,a+W*i/nx,m,at,o,.022,H,.032,'black')
        for i in range(1,ny):bar(w,c,lo+H*i/ny,at,o,W,.022,.030,'black')
        if W>1.8 and H>2:
            x0,x1,y0,y1=a+W/nx,b-W/nx,lo+H*2/ny,lo+H*4/ny
            for q in(x0,x1):bar(w,q,(y0+y1)/2,at,o+.02,.045,y1-y0,.05,'black')
            for q in(y0,y1):bar(w,c,q,at,o+.02,x1-x0,.045,.05,'black')
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;door=lo>2.5 and hi<3.5;steel(w,a,b,lo,hi,at)
        if not door:bar(w,c,lo-.07,at,.05,W+.24,.14,.16)
        # a low arch of brick on edge over each window, with a stone in the middle
        n=max(5,round(W/.115)|1);rise=.10*W/2.4
        for i in range(n):u=(i+.5)/n*2-1;bar(w,c+u*(W/2+.03),hi+.15+rise*(1-u*u),at,.012,(W+.06)/n-.014,.30,.05,'brickt')
        bar(w,c,hi+.17+rise,at,.030,.20,.40,.08)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,-.021,at,-.07,b-a+.02,.05,.17)
        for q in(a-.05,b+.05):bar(w,q,(lo+hi)/2,at,.02,.10,hi-lo,.06,'black')
        bar(w,c,hi+.05 if w!=2 else hi+.11,at,.02,b-a+.20,.10 if w!=2 else .20,.06,'black')
    # flat piers between the bays, belts of stone, brick teeth under the coping
    P=lambda w:[X0+.25,-5.2,-1.75,1.75,5.2,X1-.25] if w in(0,2) else [Z0+.25,-1.55,2.2,Z1-.25]
    for w,a,b,at in((0,X0,X1,Z0),(1,Z0,Z1,X0),(2,X0,X1,Z1),(3,Z0,Z1,X1)):
        for x in P(w):
            y0=.02
            bar(w,x,(y0+EV-.55)/2,at,.035,.46,EV-.55-y0,.075,'brickt',seg=1.2);bar(w,x,EV-.52,at,.05,.56,.10,.12);bar(w,x,.10,at,.045,.52,.20,.10)
        for y,h,o in((.0,.14,.03),(EV+PP+.05,.12,.06)):bar(w,(a+b)/2,y,at,o/2 if y<1 else -.07,b-a+(2*o if w in(0,2) else 0)+(.0),h,.06+o if y<1 else .36)
        for y in(EV-.42,EV-.12):bar(w,(a+b)/2,y,at,.03,b-a+(.12 if w in(0,2) else 0),.08,.07,'brickt',seg=1.5)
        n=round((b-a)/.29)
        for i in range(n):bar(w,a+(i+.5)*(b-a)/n,EV-.27,at,.03,.12,.20,.07,'brickt')
        bar(w,(a+b)/2,U-.14,at,.012,b-a+(.05 if w in(0,2) else 0),.10,.035)
    # iron stars where the rods hold the walls together
    for w,at in((2,Z1),(1,X0),(3,X1),(0,Z0)):
        for x in P(w)[1:-1]:
            for k in range(3):a=k*pi/3+pi/6;bar(w,x,U-.14,at,.085,.30,.035,.022,'black',**(dict(rz=a) if w in(0,2) else dict(rx=a)))
            bar(w,x,U-.14,at,.10,.07,.07,.03,'black')
    # the canopy over the dock, hung from the wall on rods
    B(6.4,.10,1.75,(0,3.62,Z1+.90),'black');B(6.5,.18,.05,(0,3.62,Z1+1.79),'black');[B(.05,.18,1.80,(q*3.225,3.62,Z1+.90),'black') for q in(-1,1)]
    for x in(-2.9,-1.05,1.05,2.9):
        l=np.hypot(1.55,.95);B(.022,l,.022,(x,3.67+.475,Z1+.02+.775),'black',rx=-np.arctan2(1.55,.95));B(.12,.12,.03,(x,4.62,Z1+.03),'black')
    for x in(-1.75,1.75):B(.05,.05,.22,(x,2.75,Z1+.11),'black');t.lathe([(0,.16),(.03,.16),(.04,.10),(.12,.03),(.135,.0),(.125,.0),(0,.09)],(x,2.62,Z1+.24),16,'black');t.lathe([(0,0),(.045,.02),(.05,.06),(0,.10)],(x,2.60,Z1+.24),10,'white')
    # the dock: a steel edge, rubber bumpers, a rail at the left, steps down at the right
    y=-.05;B(DK[1]-DK[0]+.04,.14,.05,(0,-.075,DK[2]+.015),'black');[B(.05,.14,DK[2]-Z1,(x,-.075,(Z1+DK[2])/2),'black') for x in(DK[0]-.015,)]
    for x in(-4.2,-2.6,2.6):B(.34,.40,.12,(x,-.42,DK[2]+.07),'black')
    def rail(a,b,al,at):
        L=b-a;n=max(1,round(L/1.2));p=(lambda u,y:(u,y,at)) if al else (lambda u,y:(at,y,u))
        for i in range(n+1):B(.045,1.0,.045,p(a+L*i/n,.50),'black')
        for y in(.36,.68,1.0):B(L if al else .035,.035,.035 if al else L,p((a+b)/2,y),'black')
    rail(DK[0]+.06,-1.35,1,DK[2]-.06);rail(1.35,DK[1]-.06,1,DK[2]-.06);rail(Z1+.10,DK[2]-.06,0,DK[0]+.06);rail(Z1+.10,DK[2]-.06,0,DK[1]-.06)
    t.steps(-1.2,1.2,DK[2],1,5);t.steps(-1.25,-.05,-7.3,-1,5);rail(.10,1.50,1,-7.24);[rail(-7.24,Z0-.08,0,x) for x in(-1.49,1.49)]
    for q in(-1,1):   # hand rails beside the steps
        l=np.hypot(1.55,.88);B(.035,.035,l,(q*1.24,.60,DK[2]+.72),'black',rx=np.arctan2(.88,1.55));[B(.035,.95,.035,(q*1.24,.10-.55*(z-.05),DK[2]+z),'black') for z in(.10,1.45)]
    # the glass fronts of the teeth, with their steel bars
    a,b=TW
    for z0,z1 in TB:steel(2,a+.10,b-.10,EV+.32,EV+TH-.16,z1,24,2);bar(2,(a+b)/2,EV+TH-.08,z1,.02,b-a+.2,.14,.10,'black');bar(2,(a+b)/2,EV+.31,z1,.03,b-a+.1,.05,.12,'black')
    # a tank of cedar staves on steel legs
    x,z=WT;yb=EV+2.5;r=1.25;hh=2.35
    for sx in(-1,1):
        for sz in(-1,1):B(.12,yb-EV,.12,(x+sx*.80,(yb+EV)/2,z+sz*.80),'black');B(.34,.06,.34,(x+sx*.80,EV+.05,z+sz*.80),'black')
    l=np.hypot(1.6,2.1)
    for s in(-1,1):
        for q in(-1,1):B(.035,l,.035,(x,EV+1.15,z+s*.80),'black',rz=q*np.arctan2(1.6,2.1));B(.035,l,.035,(x+s*.80,EV+1.15,z),'black',rx=q*np.arctan2(1.6,2.1))
    [B(2.7,.16,.14,(x,yb+.02,z+q),'black') for q in(-.8,-.27,.27,.8)];n=26
    for i in range(n):a=(i+.5)*2*pi/n;B(2*pi*r/n+.012,hh,.07,(x+r*np.sin(a),yb+.10+hh/2,z+r*np.cos(a)),'walnut',ry=a,seg=.8)
    for y in np.array([.12,.42,.78,1.20,1.68,2.20])*hh/2.35:
        for i in range(n):a=(i+.5)*2*pi/n;R_=r+.047;B(2*pi*R_/n+.012,.035,.014,(x+R_*np.sin(a),yb+.10+y,z+R_*np.cos(a)),'black',ry=a)
    t.lathe([(0,.86),(.05,.84),(r+.16,.02),(r+.16,-.03),(0,-.03)],(x,yb+.10+hh,z),n);t.lathe([(0,.14),(.07,.10),(.08,.0),(0,.0)],(x,yb+.94+hh,z),12,'black');B(.09,yb-EV,.09,(x,(yb+EV)/2,z),'black')
    # the tall round chimney behind, wider at the foot
    x,z=CH;T_=14.4;t.lathe([(0,T_),(.50,T_),(.58,T_-.02),(.60,T_-.22),(.52,T_-.30),(.52,T_-.62),(.57,T_-.68),(.57,T_-.80),(.50,T_-.86),(.70,1.6),(.86,1.45),(.88,GY-.1)],(x,0,z),28,'brickt')
    for y in(3.2,5.8,8.4,11.0):rr=.70-(y-1.6)*(.20/(T_-2.46));t.lathe([(rr,.05),(rr+.022,.05),(rr+.022,-.05),(rr,-.05)],(x,y,z),28,'black')
    B(1.10,.80,.86,(x-.45,GY+.60,-6.37),'brickt',seg=.5)
    # big steel letters on the roof, on their own frame
    yl=EV+PP+.52;zl=Z1-.30;h=1.15;W=.78;gap=.34;txt='LOFTS';L=len(txt)*W+(len(txt)-1)*gap;x=2.75;xc=x+L/2
    for ch in txt:
        for u,v,l,up in LET[ch]:B(.13 if up else W*l+.13,(l*h+.13) if up else .13,.12,(x+(u*W if up else (u+l/2)*W),yl+(v+(l/2 if up else 0))*h,zl),'white')
        x+=W+gap
    for y in(yl-.16,yl+h*.5):B(L+.5,.05,.05,(xc,y,zl-.11),'black')
    for i in range(6):u=xc-L/2-.1+(L+.2)*i/5;B(.05,h+1.0,.05,(u,yl+h*.5-.42,zl-.13),'black');l=np.hypot(.9,1.3);B(.035,l,.035,(u,EV+.62,zl-.58),'black',rx=np.arctan2(.9,1.3))
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6]
        for w in range(4):
            al=w in(0,2);lo,hi=(x0,x1) if al else (z0,z1);x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.14,.018,(x+p)/2,.07,.009)
                x=k
    # heavy timbers under each floor: girders across, joists on top of them, iron shoes on the walls
    def timbers(r,step=1.16):
        x0,x1,z0,z1=RMS[r][2:6];y=Y0[r]+HH[r];m=g((r,4),'walnut');k=g((r,4),'black');w=x1-x0;n=round(w/3.4) if w>5 else 0
        for i in range(1,n):x=x0+w*i/n;vic.bx(m,'walnut',.24,.30,z1-z0,(x,y-.31,(z0+z1)/2),r=.012,seg=1.2);[vic.bx(k,'black',.30,.34,.10,(x,y-.31,z),r=.006) for z in(z0+.05,z1-.05)]
        c=max(1,round((z1-z0)/step))
        for i in range(c):z=z0+(z1-z0)*(i+.5)/c;vic.bx(m,'walnut',w,.17,.10,((x0+x1)/2,y-.085,z),r=.006,seg=1.4)
    for r in(0,1,5,6,11,12,15):timbers(r)
    # the sprinkler pipes of the mill: iron pipe hung under the joists, a brass head every ten feet or less
    TB={0,1,5,6,11,12,15}
    for r,xs in{0:(-7.75,-4.45),1:(-5.6,),2:(-4.2,),3:(-4.1,),4:(-1.1,),5:(4.35,7.9),6:(5.9,),7:(5.05,),8:(3.5,),9:(3.5,),10:(-1.1,),11:(-7.9,-4.45),12:(4.85,7.4),13:(3.8,),14:(5.6,7.4),15:(5.55,7.6)}.items():
        if RMS[r][0]=='mech':continue
        z0,z1=RMS[r][4:6];y=Y0[r]+HH[r]-(.215 if r in TB else .12);k=g((r,4),'black');b=g((r,4),'brass');n=int(np.ceil((z1-z0)/3.0))
        for x in xs:
            vic.bx(k,'black',.050,.050,z1-z0,(x,y,(z0+z1)/2),r=.022,seg=2.4)
            for i in range(n):
                z=z0+(z1-z0)*(i+.5)/n;vic.bx(k,'black',.066,.066,.10,(x,y,z),r=.026);vic.bx(b,'brass',.022,.045,.022,(x,y-.05,z),r=.008);vic.bx(b,'brass',.030,.030,.006,(x,y-.085,z));vic.bx(b,'brass',.050,.005,.050,(x,y-.102,z),r=.002)
                vic.bx(k,'black',.012,HH[r]+Y0[r]-(.17 if r in TB else 0)-y,.030,(x,(y+HH[r]+Y0[r]-(.17 if r in TB else 0))/2,z+.45))
