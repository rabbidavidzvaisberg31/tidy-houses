"""A builder's house of 1986: the garage out in front, roofs that lean every way at once, a half-round window, glass block by the door, a two-story living room with a balcony looking down into it. Our own design, with its tongue in its cheek."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from arches import fill
MAU=(.62,.50,.52);TIL=(.66,.64,.60);CON=(.50,.50,.48);GRC=(.45,.43,.42);G=0;U=2.85;H1,H2=2.6,2.5;H0=U+H2;GY=-.30;EXT=18;WOOD='oak'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,XM,XC=-7.4,7.6,-1.26,2.14;ZB_=-4.8;ZF_,ZG=4.4,6.6;ZM=-.46
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='eigh',rail='oak',ground=1,gy=GY,lot=[0,0,10.4,9.6],path=[-.4,0,8.2],foot=[.1,.9,8.6,6.8],rooms=[
 R('entry','Entry',XM+.06,XC-.06,ZM+.06,ZF_,TIL,0),R('living','Great room',A,XM-.06,ZM+.06,ZF_,MAU,.5,G,H0),R('family','Family room',A,XM-.06,ZB_,ZM-.06,MAU,.5),R('kitchen','Kitchen',XM+.06,XC-.06,ZB_,ZM-.06,TIL,0),R('gym','Exercise room',XC+.06,B_,ZB_,-2.30,MAU,-.5),
 R('powder','Powder room',XC+.06,4.0,-2.18,.48,TIL,0),R('mech','Furnace and laundry room',4.12,B_,-2.18,.48,CON,-.4),R('garage','Garage',XC+.06,B_,.60,ZG,GRC,-.4),
 R('landing','Upstairs hall',XM+.06,XC-.06,-2.2,ZF_,MAU,0,U,H2),R('main','Main bedroom',XC+.06,B_,.60,ZG,MAU,-.5,U,H2),R('closet','Walk-in closet',XC+.06,4.5,-1.08,.48,MAU,0,U,H2),R('mbath','Main bathroom',4.62,B_,-1.08,.48,TIL,-.5,U,H2),R('pass','Upstairs passage',XC+.06,B_,-2.2,-1.2,MAU,pi/2,U,H2),
 R('teen','Teenager’s room',XM+.06,3.2,ZB_,-2.32,MAU,0,U,H2),R('bathu','Upstairs bathroom',3.32,5.2,ZB_,-2.32,TIL,0,U,H2),R('comp','Computer room',5.32,B_,ZB_,-2.32,MAU,-.5,U,H2),
 R('stoop','Front step',XM-.1,XC-.14,ZF_+.14,6.0,GRC,.1,G,2.5),R('deck','Back deck',-7.2,XC,-8.0,ZB_-.14,MAU,pi-.3,G,2.6),R('apron','Driveway',2.3,7.5,ZG+.14,8.0,GRC,.1,G,2.5)],
 win=[(1,2,-6.6,-2.1,.35,2.35,3),(1,2,-5.85,-2.85,2.75,4.85,1),(1,1,.25,1.05,.5,4.6,1),(1,1,3.05,3.85,.5,4.6,1),(2,1,-3.9,-1.4,.85,2.2,2),(3,0,-.75,.55,1.10,2.15,1),(4,3,-4.3,-2.9,1.1,2.1,1),(6,3,-1.3,-.5,1.35,2.1,1),(5,0,0,0,0,0,1),
  (9,2,3.5,6.3,.55,2.25,1),(8,2,-.95,.15,.75,2.1,1),(11,3,-.7,.1,1.2,2.1,1),(12,3,-2.05,-1.35,.9,2.1,1),(13,0,-.6,1.4,.8,2.05,2),(14,0,3.9,4.6,1.2,2.05,1),(15,0,5.8,7.1,.8,2.05,1),(7,3,3.0,4.2,1.2,2.05,1)],
 doors=[(0,1,.9,3.3,2.4),(1,2,-4.9,-2.2,2.3),(2,3,-3.6,-1.4,2.3),(0,3,-1.08,-.2,2.12),(3,4,-4.2,-3.3,2.12),(4,5,2.65,3.45,2.1),(4,6,5.4,6.25,2.1),(6,7,6.35,7.2,2.1),(0,7,3.2,4.05,2.12),
  (0,16,-.95,.0,2.15),(2,17,-6.3,-3.9,2.25),(7,18,2.55,7.25,2.2),(8,9,3.0,3.85,2.08),(8,12,-2.1,-1.3,2.08),(8,13,-1.0,-.15,2.08),(9,10,2.8,3.6,2.08),(9,11,5.2,6.0,2.08),(12,14,3.7,4.5,2.08),(12,15,5.9,6.7,2.08)],
 over=[(8,1,.0,3.4,U,H0-.25)],out={16:(5,),17:(5,),18:(5,)},bare=[],sky=[],stairs=[dict(a=0,b=8,x0=1.0,x1=XC-.06,z0=ZM+.11,z1=3.05,ax=1,s=-1,n=15,well=[1.0,XC-.06,ZM+.11,2.62],rail=1,mt='oak',frame='white')])
PLAN['win']=[w for w in PLAN['win'] if w[3]>w[2]]
# the basement
import base as Bs,spiral
Bs.cellar(PLAN,[('base','Basement movie room',-1.2,7.6,-4.8,.48,Bs.WD,-.5,'fin'),('mech','Furnace room',-7.4,-1.32,-4.8,-.52,Bs.CO,.6,'raw')],[(0,1,-2.4,-1.5,2.05)],spiral.plan(0,6,5.05,-.80,.80,-60,s=1,sw=300.,n=13,frame='white',mt='oak'),('mech','stor','Laundry room'))
XL,XR=A-.14,B_+.14;ZB,ZF,ZP=ZB_-.14,ZF_+.14,ZG+.14;EV=H0+.16;SF,SK,SG,SL_=.28,.20,.52,.27;YF=EV+SF*(ZF-ZM);YK=EV+SK*(ZM-ZB);FY=3.05;YL=FY+SL_*(ZM-ZB);OV=.34;HR=(1,2,-5.85,-2.85,2.75,4.85)
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;b=-.06
    for w,p,q,at in((2,XL,XC,ZF),(2,XC,XR,ZP),(1,ZF,ZP,XC),(1,ZB,ZF,XL),(0,XL,XR,ZB),(3,ZB,ZP,XR)):W(w,3,p,q,GY,b,at)
    W(2,0,XL,XC,b,EV,ZF);W(2,0,XC,XR,b,EV,ZP);W(1,0,ZF,ZP,b,EV,XC);W(3,0,ZB,ZP,b,EV,XR);W(1,0,ZM,ZF,b,EV,XL);W(1,0,ZB,ZM,b,FY,XL);W(0,0,XL,XM,b,FY,ZB);W(0,0,XM,XR,b,EV,ZB)
    # the tall back wall over the family room, the side of the hall block above it
    W(0,0,XL,XM,YL-.12,YF,ZM);W(1,0,ZB,ZM,FY-.02,EV,XM);h=YK-EV;l=ZM-ZB;W(1,0,ZB,ZM,EV,YK,XM,[(0,h),(l,h),(l,0)]);h=YL-FY;W(1,0,ZB,ZM,FY,YL,XL,[(0,h),(l,h),(l,0)])
    h=YF-EV;l=ZF-ZM;W(1,0,ZM,ZF,EV,YF,XL,[(0,0),(l,h),(0,h)]);W(3,0,ZM,ZF,EV,YF,XC,[(0,0),(l,h),(0,h)]);W(0,1,XM,XC,YK-.05,YF,ZM);h=YK-EV;l=ZM-ZB;W(3,0,ZB,ZM,EV,YK,XC,[(0,h),(l,h),(l,0)])
    n=np.hypot
    s.slope((XL-OV,YF+SF*.10,ZM-.10),(1,0,0),XC+.08-XL+OV,(0,-SF,1),(ZF+OV-ZM+.10)*n(1,SF),(0,1,SF))
    s.slope((XM-OV,YK,ZM),(1,0,0),XC+.02-XM+OV,(0,-SK,-1),(ZM-ZB+OV)*n(1,SK),(0,1,-SK));s.slope((XL-OV,YL,ZM),(1,0,0),XM-XL+OV,(0,-SL_,-1),(ZM-ZB+OV)*n(1,SL_),(0,1,-SL_))
    s.gable_z(XC,XR,ZB,ZP,EV,SG,OV,OV,mat=1,cut=((-1,ZB-OV,ZF+.0),))
    # step, deck, driveway
    for w,p,q,at in((2,XM-.1,XC-.0,6.0),(1,ZF,6.0,XM-.1)):W(w,3,p,q,GY,-.03,at)
    s.PL.append((EXT,26,(2.3,0,8.0),(1,0,0),unit((0,GY,1.6)),5.2,n(GY,1.6),unit((0,1.6,-GY)),COL[3],[]))
    for w,x in((1,2.3),(3,7.5)):h=-GY;W(w,3,ZP,8.0,GY,-.005,x);W(w,3,8.0,9.6,GY,-.005,x,[(0,h),(1.6,h),(0,0)])
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;arch=w==2 and lo>2.6 and lo<3 and abs(W-3)<.01;t.sash(glass,w,a,b,lo,hi,at);n=max(1,round(W/1.0))
        if arch:   # the half-round window: a fan of bars, the corners filled in
            f=lambda u:lo+.60+1.5*np.sqrt(max(0,1-((u-c)/1.5)**2));fill(g(EXT,'ext'),'ext',True,at+.012,at-.13,a,b,hi+.002,f,13)
            for q in(-1,0,1):B(.045,1.45 if q else 1.5,.04,(c+q*.52,lo+.60+.70,at-.066),rz=-q*.72)
            bar(w,c,lo+.60,at,-.066,W,.05,.05);[bar(w,c+q*.75,lo+.3,at,-.066,.045,.6,.04) for q in(-1,0,1)]
        else:
            for i in range(1,n):bar(w,a+W*i/n,(lo+hi)/2,at,-.066,.045,hi-lo,.036)
            if hi-lo>3:[bar(w,c,y,at,-.066,W,.045,.036) for y in(1.55,2.6,3.6)]
        for q in(a-.05,b+.05):bar(w,q,(lo+hi)/2,at,.022,.10,hi-lo+.20,.044)
        for q in(lo-.05,hi+.05):bar(w,c,q,at,.022,W+.20,.10,.044)
    for w,a,b,lo,hi,at in doors:
        o=.022
        for q in(a-.055,b+.055):bar(w,q,(lo+hi)/2,at,o,.11,hi-lo,.044)
        bar(w,(a+b)/2,hi+.055,at,o,b-a+.22,.11,.044);bar(w,(a+b)/2,-.021,at,-.07,b-a+.02,.05,.17)
    aF,aK,aL,aG=map(np.arctan,(SF,SK,SL_,SG));E=.24
    # edges of the slanting roofs
    def edge(x,z0,z1,y0,y1,w=.05,h=E):l=np.hypot(z1-z0,y1-y0);B(w,h,l+.03,(x,(y0+y1)/2-h/2+.02,(z0+z1)/2),rx=np.arctan2(y0-y1,z1-z0))
    yf=EV-SF*OV;edge(XL-OV+.02,ZM-.10,ZF+OV,YF+SF*.10,yf);edge(XC+.10,ZM-.10,ZF-.2,YF+SF*.10,EV+SF*.2);B(XC-XL+OV,E,.05,((XL-OV+XC)/2,yf-E/2+.02,ZF+OV-.01));B(XC+.18-XL+OV,.26,.06,((XL-OV+XC+.12)/2,YF-.08,ZM-.10))
    yl=FY-SL_*OV;edge(XL-OV+.02,ZB-OV,ZM,yl,YL);B(XM-XL+OV,.18,.05,((XL-OV+XM)/2,yl-.07,ZB-OV+.01));yk=EV-SK*OV;edge(XM-OV+.02,ZB-OV,ZM-.02,yk,YK);B(XC-XM+OV,.20,.05,((XM-OV+XC)/2,yk-.08,ZB-OV+.01))
    cx=(XC+XR)/2;hw=(XR-XC)/2;ry=EV+hw*SG;gr=hw+OV
    for z in(ZP+OV-.02,ZB-OV+.02):t.rake(cx,gr,ry+.04,SG,z,w=E,t=.05)
    B(.05,.20,ZP-ZB+2*OV,(XR+OV-.01,ry-gr*SG-.07,(ZB+ZP)/2));B(.05,.20,ZP+OV-ZF-.1,(XC-OV+.01,ry-gr*SG-.07,(ZF+.1+ZP+OV)/2))
    # boards set on the slant in the gable, a round vent
    for i in range(-6,7):
        u=i*.40;top=(hw-abs(u))*SG-.30
        if top>.12:B(.05,top,.022,(cx+u,EV+.10+top/2,ZP+.012))
    B(XR-XC,.16,.04,(cx,EV+.03,ZP+.016));t.lathe([(0,-.03),(.30,-.03),(.30,.03),(.24,.03),(.24,.0),(0,.0)],(0,0,0),6) if 0 else None
    for x,z,h in((XL,ZF,EV),(XR,ZP,EV),(XC,ZP,EV),(XL,ZB,FY),(XR,ZB,EV)):
        e,f=(1 if x>cx-3 and x!=XC else -1),(1 if z>0 else -1);B(.11,h+.05,.03,(x-e*.045,h/2-.03,z+f*.016));B(.03,h+.05,.11,(x+e*.016,h/2-.03,z-f*.03))
    # glass block beside the front door, bent round the corner
    for r_ in range(10):
        for k in range(3):y=.13+.205*r_;x=.36+.205*k;B(.195,.195,.05,(x,y,ZF+.022),'white',r=.018);B(.150,.150,.012,(x,y,ZF+.050),'glass' if 0 else 'alu',r=.03)
    B(.72,.05,.10,(.565,2.19,ZF+.035))
    # a roof on two fat round columns over the step
    B(XC-XM+.05,.42,1.78,((XM-.1+XC)/2,2.76,ZF+.85),'ext');B(XC-XM+.13,.06,1.86,((XM-.1+XC)/2,3.0,ZF+.85),'white')
    t.lathe([(0,0),(.17,0),(.17,.10),(.13,.12),(.13,2.43),(.17,2.45),(.17,2.55),(0,2.55)],(XM+.12,0,5.78),20,'white')
    t.steps(-1.1,.9,6.0,1,1,'conc')
    # garage: a frame, a light on each side; the deck: edge, posts, rail, steps
    for x in(2.40,7.42):p=(x,2.0,ZP+.09);B(.12,.30,.14,p,'black');B(.09,.20,.10,(x,2.0,ZP+.12),'white')
    B(9.36,.10,.05,((-7.2+XC)/2,-.05,-8.02));[B(.05,.10,8.0+ZB,(x,-.05,(-8.0+ZB)/2)) for x in(-7.22,XC+.02)];B(9.2,-GY-.10,.04,((-7.2+XC)/2,(GY-.10)/2,-7.92),'black');[B(.04,-GY-.10,3.0,(x,(GY-.10)/2,-6.45),'black') for x in(-7.12,XC-.08)]
    t.steps(-5.9,-4.1,-8.0,-1,1);t.steps(-1.4,.6,-8.0,-1,1)
    for a,b in((-7.16,-6.0),(-4.0,-1.5),(.7,XC)):
        L=b-a;n=max(1,round(L/1.2));[B(.09,.98,.09,(a+L*i/n,.49,-7.93)) for i in range(n+1)];B(L+.1,.05,.13,((a+b)/2,1.0,-7.93));[B(L,.09,.028,((a+b)/2,y,-7.93)) for y in(.25,.45,.65,.85)]
    for x in(-7.14,XC-.04):
        L=3.0;[B(.09,.98,.09,(x,.49,-7.93+L*i/3)) for i in(1,2)];B(.13,.05,2.9,(x,1.0,-6.45));[B(.028,.09,2.9,(x,y,-6.45)) for y in(.25,.45,.65,.85)]
    # chimney in a box of siding, as was the custom
    x0,x1,z0,z1=XL-.62,XL+.02,1.62,2.48;top=YF+.45;B(x1-x0,top-GY,z1-z0,((x0+x1)/2,(top+GY)/2,(z0+z1)/2),'ext');B(.74,.07,.98,((x0+x1)/2,top+.03,2.05),'black');t.lathe([(0,0),(.12,0),(.12,.5),(0,.5)],((x0+x1)/2,top+.06,2.05),14,'steel');t.lathe([(0,.54),(.20,.54),(.05,.66),(0,.66)],((x0+x1)/2,top+.06,2.05),14,'steel')
    t.lathe([(0,0),(.04,0),(.04,2.7),(0,2.7)],(XR+.055,GY,ZB+.2),8,'white')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='garage':continue
        x0,x1,z0,z1=q[2:6];h=HH[r]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.09,.014,(x+p)/2,.045,.007)
                x=k
        if q[0]=='living':   # oak beams that hold up nothing
            for z in(.75,2.0,3.25):vic.bx(g((r,4),'oak'),'oak',x1-x0,.20,.16,((x0+x1)/2,h-.10,z))
REG=dict(n='House of 1986',model='House of 1986',style='Eighties',look=2,after='pomo',heat="one(('regis',None))",tp="[('bt_hold',None)]",ent=['entry',-.45,3.3,0],
 note='In the 1980s builders put the garage in front, because a family needed room for two cars and narrow lots cost less. Some people called the result a snout house.',
 hs=dict(sky='sky',yr=1986,sz='Large',d='Two car garage in front, roofs leaning every which way, a half-round window, glass block by the door and a great room two stories high. Inside: carpet, mirrors, neon, a computer room and a place to do aerobics. Good taste optional.'),
 lot="""n='House of 1986',D=18.6,gy=.30,dx=4.9,px=-.4,front=(-.4,6.3),drive=(9.5,2.55),ground='lawn',yard='eigh',lab=9.6,letter='white',
  body=[(-7.54,2.14,-4.94,4.54),(2.14,7.74,-4.94,6.74)],flat=[(-1.36,2.14,4.5,6.0),(-7.2,2.14,-8.0,-4.9),(2.3,7.5,6.7,8.0)],step=[(-1.1,.9,5.96,6.36,-.02,-.30),(-5.9,-4.1,-8.4,-7.95,-.30,-.02),(-1.4,.6,-8.4,-7.95,-.30,-.02)],
  low=[(-7.2,-6.0,-8.0,-7.86,0,1.0),(-4.0,-1.5,-8.0,-7.86,0,1.0),(.7,2.14,-8.0,-7.86,0,1.0),(-7.21,-7.07,-7.9,-4.94,0,1.0),(2.03,2.17,-7.9,-4.94,0,1.0)],path=[(-.4,6.3),(-.4,5.2)],back=[(-5.0,-9.2),(-5.0,-7.6),(-5.0,-5.6)],wstep=[(-1.25,1.05,5.96,6.5),(-6.05,-3.95,-8.55,-7.9),(-1.55,.75,-8.55,-7.9)],edge=[(-7.56,2.14,-4.96,4.56),(2.1,7.76,-4.96,8.05),(-1.4,2.14,4.5,6.05),(-7.25,2.2,-8.05,-4.9)],
  lamps=[(2.40,6.83,2.0,.6),(7.42,6.83,2.0,.6)],park=[('car_wagon',4.9,11.6,'#8a7a5c',pi*0,.0)]""",
 yard="('binga',8.15,-.4,P/2),('binre',8.15,.4,P/2),('binco',8.15,1.2,P/2),('gmetr',7.75,-3.4,P/2),('acout',6.4,-5.6,P)")
