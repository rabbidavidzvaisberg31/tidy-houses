"""A cedar house of 1974 in the shed style: tall boxes under slanting roofs that lean different ways, boards set on the diagonal, slit windows, a deck behind. Our own design."""
import numpy as np,make as K,vic
from math import pi
from ext import *
FLO=(.46,.33,.20);TIL=(.56,.50,.38);CON=(.50,.48,.45);DEC=(.46,.29,.19);G=0;EXT=12;WOOD='pine';U=2.75;H0=5.1;GY=-.45
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=2.45:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
PLAN=dict(H=H0,tx=.085,u0=.73,hdri='je_gray_park',style='seven',rail='pine',ground=1,gy=GY,lot=[-.6,0,11,9.5],path=[-1,0,8.6],foot=[-1.35,0,8.6,6.6],rooms=[
 R('living','Living room',.30,6.90,-4.40,4.40,FLO,-.45,G,H0),R('den','Den',-6.90,-2.22,.32,4.40,FLO,.5),R('kitchen','Kitchen and dining room',-6.90,-2.22,-4.40,.20,TIL,.5),R('hall','Entry hall',-2.10,.18,-4.40,4.40,FLO,-.1),
 R('bath','Bathroom',-9.60,-7.02,.02,1.60,TIL,.3),R('laundry','Laundry',-9.60,-7.02,-2.08,-.10,TIL,.3),R('mech','Furnace room',-9.60,-7.02,-4.40,-2.20,CON,.35),
 R('landing','Upstairs hall',-2.10,.18,-4.40,4.40,FLO,-.1,U,H0-U),R('main','Main bedroom',-6.90,-2.22,.32,4.40,FLO,.5,U,H0-U),R('closet','Closet',-6.90,-5.02,-1.86,.20,FLO,.4,U,H0-U),
 R('bathu','Upstairs bathroom',-4.90,-2.22,-1.86,.20,TIL,.4,U,H0-U),R('two','Second bedroom',-6.90,-2.22,-4.40,-1.98,FLO,.5,U,H0-U),
 R('porch','Front step',-2.24,.32,4.58,6.20,DEC,.2,G,2.5),R('deck','Back deck',.30,6.90,-7.80,-4.58,DEC,pi-.3,G,2.5)],
 win=[(0,2,.95,2.55,.35,2.30,1),(0,2,.95,2.55,2.62,4.60,1),(0,2,3.5,6.2,1.72,2.30,3),(0,3,-3.8,-1.3,3.55,4.60,2),(0,3,1.3,3.8,3.55,4.60,2),(0,3,1.5,3.5,.80,2.20,2),(0,0,1.6,4.6,2.62,4.60,3),
  (1,2,-6.2,-3.4,.75,2.15,3),(2,0,-6.0,-3.6,1.12,2.15,3),(3,0,-1.65,-.75,.90,2.10,1),(4,1,.45,1.10,1.40,2.10,1),(5,1,-1.55,-.65,1.35,2.10,1),(6,0,-8.75,-7.90,1.40,2.10,1),
  (7,2,-1.45,-.45,.55,2.0,1),(7,0,-1.6,-.8,.75,1.95,1),(8,2,-6.3,-4.5,.40,2.0,2),(8,1,2.3,3.9,.85,2.0,2),(11,0,-6.0,-3.7,.80,2.0,3),(11,1,-3.6,-2.5,1.38,2.0,2)],
 doors=[(0,3,1.45,3.15,2.2),(1,3,1.5,3.0,2.2),(2,3,-3.55,-2.2,2.2),(1,2,-5.7,-4.0,2.2),(1,4,.55,1.38,2.08),(2,5,-1.75,-.92,2.08),(5,6,-8.9,-8.05,2.08),(7,8,1.6,2.45,2.05),(7,11,-3.8,-2.95,2.05),(7,10,-1.05,-.22,2.05),(8,9,-6.35,-5.55,2.05),
  (3,12,-1.62,-.66,2.15),(0,13,1.6,4.6,2.25)],
 over=[(7,0,1.5,3.9,U,H0-.25)],out={12:(0,5),13:(2,5)},bare=[],sky=[],stairs=[dict(a=3,b=7,x0=-.80,x1=.18,z0=-2.7,z1=.9,ax=1,s=-1,n=14,well=[-.80,.18,-2.7,.55],rail=1,flip=1)])
# the basement
import base as Bs
Bs.cellar(PLAN,[('base','Basement rec room',-6.9,.18,-4.4,4.4,Bs.WD,.5,'fin'),('mech','Furnace room',.3,5.4,-4.4,-.4,Bs.CO,-.5,'raw')],[(0,1,-3.6,-2.75,2.05)],Bs.below(3,-.8,.18,-2.7,rail=1,under=1),('mech','stor','Mud room'))
XL,X0,XM,XR=-9.74,-7.04,.24,7.04;Z0,Z1,ZC=-4.54,4.54,1.74;EV=5.35;SA,SB,SC=.36,.30,.40
YA=EV+SA*(Z1-Z0);YB=EV+SB*(XR-XM);ZX=Z0+(YB-EV)/SA;YC=2.68;YL=YC+SC*(X0-XL);OV=.30;PZ=6.20;DZ=-7.80
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    # the tall box on the left leans back; the living room's box leans to the right; a low one stands at the side
    for w,a,b,at in((2,X0,XR,Z1),(0,XL,XR,Z0),(1,ZC,Z1,X0),(3,Z0,Z1,XR),(1,Z0,ZC,XL),(2,XL,X0,ZC)):W(w,3,a,b,GY,-.06,at)
    W(2,0,X0,XM,-.06,YA,Z1);W(2,0,XM,XR,-.06,EV,Z1);W(0,0,X0,XR,-.06,EV,Z0);W(3,0,Z0,Z1,-.06,EV,XR);W(1,0,ZC,Z1,-.06,EV,X0);W(1,0,Z0,ZC,YL-.10,EV,X0)
    h=YB-EV;l=XR-XM;p=[(0,0),(l,h),(0,h)];W(2,0,XM,XR,EV,YB,Z1,p);W(0,0,XM,XR,EV,YB,Z0,p)
    h=YA-EV;l=Z1-Z0;W(1,0,Z0,Z1,EV,YA,X0,[(0,h),(l,h),(l,0)]);h=YA-YB;l=Z1-ZX;W(3,0,ZX,Z1,YB,YA,XM,[(0,h),(l,h),(l,0)]);h=YB-EV;l=ZX-Z0;W(1,0,Z0,ZX,EV,YB,XM,[(0,0),(l,0),(0,h)])
    W(1,1,Z0,ZC,-.06,YC,XL);h=YL-YC;l=X0-XL
    for w,at in((2,ZC),(0,Z0)):W(w,1,XL,X0,-.06,YC,at);W(w,1,XL,X0,YC,YL,at,[(0,h),(l,h),(l,0)])
    s.slope((X0-OV,YA+SA*OV,Z1+OV),(1,0,0),XM+.10-X0+OV,(0,-SA,-1),(Z1-Z0+2*OV)*np.hypot(1,SA),(0,1,-SA))
    s.slope((XM-.10,YB+SB*.10,Z0-OV),(0,0,1),Z1-Z0+2*OV,(1,-SB,0),(XR-XM+.10+OV)*np.hypot(1,SB),(SB,1,0))
    s.slope((X0,YL,Z0-OV),(0,0,1),ZC-Z0+2*OV,(-1,-SC,0),(X0-XL+OV)*np.hypot(1,SC),(-SC,1,0))
    s.slope((-2.45,3.02,Z1),(1,0,0),2.95,(0,-.40,PZ+.25-Z1),np.hypot(.40,PZ+.25-Z1),(0,PZ+.25-Z1,.40))
    # a screen wall beside the front door, the chimney, the edges of the step and the deck
    for w,a,b,at in((1,Z1,PZ-.10,.40),(3,Z1,PZ-.10,.54),(2,.40,.54,PZ-.10)):W(w,0,a,b,GY,2.62,at)
    a,b,x=-.55,.55,XR+.62;top=YB+.55
    W(3,1,a,b,GY,top,x);W(0,1,XR,x,GY,top,a);W(2,1,XR,x,GY,top,b);W(1,1,a,b,EV-.2,top,XR)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    for w,a,b,lo,hi,at in wins:   # flat boards round the glass, one opening bar
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at);n=max(1,round(W/1.05))
        for q in(a-.045,b+.045):bar(w,q,(lo+hi)/2,at,.022,.09,hi-lo+.18,.044)
        for q in(lo-.045,hi+.045):bar(w,c,q,at,.022,W+.18,.09,.044)
        for i in range(1,n):bar(w,a+W*i/n,(lo+hi)/2,at,-.066,.052,hi-lo,.036)
        if hi-lo>1.7:bar(w,c,lo+.42,at,-.066,W,.05,.036)
    for w,a,b,lo,hi,at in doors:
        for q in(a-.05,b+.05):bar(w,q,(lo+hi)/2,at,.022,.10,hi-lo,.044)
        bar(w,(a+b)/2,hi+.05,at,.022,b-a+.20,.10,.044);bar(w,(a+b)/2,-.021,at,-.07,b-a+.02,.05,.17)
    aA,aB,aC=np.arctan(SA),np.arctan(SB),np.arctan(SC);zc=(Z0+Z1)/2
    # deep edge boards on every roof, and copper flashing along the high edges
    lA=(Z1-Z0+2*OV);ym=EV+SA*(Z1-Z0)/2-.11
    for x in(X0-OV+.02,):B(.05,.26,lA*np.hypot(1,SA)+.04,(x,ym,zc),rx=-aA)
    z0=ZX+.05;l=Z1+OV-z0;B(.05,.26,l*np.hypot(1,SA),(XM+.09,EV+SA*((z0+Z1+OV)/2-Z0)-.11,(z0+Z1+OV)/2),rx=-aA)
    x0,x1=X0-OV,XM+.12;B(x1-x0,.28,.05,((x0+x1)/2,YA+SA*OV-.12,Z1+OV-.01));B(x1-x0,.05,.10,((x0+x1)/2,YA+SA*OV+.03,Z1+OV-.03),'black');B(x1-x0,.20,.05,((x0+x1)/2,EV-SA*OV-.08,Z0-OV+.01))
    lB=XR-XM+.10+OV;xm=(XM-.10+XR+OV)/2;yb=YB-SB*(xm-XM)-.11
    for z in(Z0-OV+.02,Z1+OV-.02):B(lB*np.hypot(1,SB)+.04,.26,.05,(xm,yb,z),rz=-aB)
    B(.05,.20,Z1-Z0+2*OV,(XR+OV-.01,EV-SB*OV-.08,zc));l=ZX-.05-(Z0-OV);B(.05,.28,l,(XM-.09,YB-.10,Z0-OV+l/2));B(.10,.05,l,(XM-.07,YB+.045,Z0-OV+l/2),'black')
    lC=X0-XL+OV
    for z in(Z0-OV+.02,ZC+OV-.02):B(lC*np.hypot(1,SC),.22,.05,((XL-OV+X0)/2,YC+SC*((X0-OV-XL)/2)-.09,z),rz=aC)
    B(.05,.18,ZC-Z0+2*OV,(XL-OV+.01,YC-SC*OV-.07,(Z0+ZC)/2));B(.04,.12,ZC-Z0+.1,(X0-.02,YL+.05,(Z0+ZC)/2),'black')
    # corner boards
    for x,z,h in((X0,Z1,YA-.1),(X0,Z0,EV-.1),(XR,Z1,EV-.1),(XR,Z0,EV-.1),(XL,ZC,YC-.05),(XL,Z0,YC-.05)):
        e,f=(1 if x>0 else -1),(1 if z>0 else -1);y0=YL if (x,z)==(X0,Z0) else -.10;B(.11,h-y0,.03,(x-e*.045,(h+y0)/2,z+f*.016));B(.03,h-y0,.11,(x+e*.016,(h+y0)/2,z-f*.03))
    B(.12,YA-.1+.1,.03,(XM,(YA-.2)/2,Z1+.018));B(.12,EV-.1,.03,(XM,EV/2,Z0-.018))
    # the front step: thick planks, two posts, the edge of its roof, an upright slot in the screen wall
    B(2.72,.09,.05,(-.93,-.045,PZ+.02));B(.05,.09,PZ-Z1,(-2.26,-.045,(PZ+Z1)/2));B(2.74,GY*-1-.10,.04,(-.93,(GY-.10)/2,PZ-.03),'black');B(.04,-GY-.10,PZ-Z1,(-2.22,(GY-.10)/2,(PZ+Z1)/2),'black')
    B(.14,2.62,.14,(-2.12,1.31,PZ-.12));B(2.95,.20,.06,(-.975,2.55,PZ+.25));B(2.8,.16,.10,(-.93,2.56,PZ-.12));a=np.arctan(.40/(PZ+.25-Z1));l=np.hypot(.40,PZ+.25-Z1)
    for x in(-2.43,.49):B(.05,.20,l,(x,2.74,(Z1+PZ+.25)/2),rx=a)
    B(.17,.06,PZ-.05-Z1,(.47,2.64,(Z1+PZ-.10)/2));t.steps(-1.95,-.30,PZ,1,2)
    # house light: a plain cylinder by the door, one by the sliding glass, one at the side
    for w,c,at in((2,-.42,Z1),(0,1.30,Z0),(0,4.90,Z0)):p=t.pt(w,c,1.90,at,.09);t.lathe([(0,1.72),(.058,1.72),(.058,2.06),(0,2.06)],(p[0],0,p[2]),14,'black');t.lathe([(0,1.708),(.046,1.708),(.046,1.722),(0,1.722)],(p[0],0,p[2]),14,'white');q=t.pt(w,c,1.90,at,.03);B(.05,.10,.06,q,'black')
    # the deck: edge, posts below, a shade of slats over the right half, a bench along the far side
    cx=3.6;B(6.72,.10,.05,(cx,-.05,DZ-.02));[B(.05,.10,DZ*-1+Z0,(x,-.05,(DZ+Z0)/2)) for x in(.27,6.93)];B(6.6,-GY-.10,.04,(cx,(GY-.10)/2,DZ+.10),'black');[B(.04,-GY-.10,3.1,(x,(GY-.10)/2,(DZ+Z0)/2),'black') for x in(.36,6.84)]
    t.steps(1.0,2.7,DZ,-1,2)
    for x in(3.7,6.80):B(.12,2.42,.12,(x,1.21,DZ+.12))
    B(3.6,.20,.07,(5.25,2.47,DZ+.12));B(3.6,.20,.05,(5.25,2.47,Z0-.03));[B(.05,.16,3.35,(x,2.62,(DZ+Z0)/2-.02)) for x in np.arange(3.55,7.0,.285)]
    for y in(.42,):B(3.0,.05,.40,(5.25,y,DZ+.42));[B(.10,.40,.36,(x,.20,DZ+.42)) for x in(3.95,5.25,6.55)]
    [B(3.0,.11,.035,(5.25,.66+.17*i,DZ+.20)) for i in range(2)]
    # chimney cap and pipe
    x=XR+.31;top=YB+.55;B(.74,.07,1.22,(x,top+.03,0),'black');t.lathe([(0,0),(.13,0),(.13,.62),(0,.62)],(x,top+.06,0),16,'steel');t.lathe([(0,.66),(.21,.66),(.05,.80),(0,.80)],(x,top+.06,0),16,'steel')
    B(.09,YB-EV+.6,.03,(x-.27,EV+.8,.565)) if 0 else None
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0]
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);m=g((r,w),'pine');x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:c=((x+p)/2,y+.045,b+s*.007) if al else (b+s*.007,y+.045,(x+p)/2);vic.bx(m,'pine',p-x,.09,.014,c,ry=0 if al else pi/2)
                x=k
        c4=g((r,4),'pine')
        if n=='living':   # beams across, on posts against the walls
            for z in(-2.93,-1.47,0,1.47,2.93):vic.bx(c4,'pine',x1-x0,.22,.11,((x0+x1)/2,y+h-.11,z))
        if n in('den','kitchen','main'):
            for x in np.linspace(x0,x1,5)[1:-1]:vic.bx(c4,'pine',.09,.12,z1-z0,(x,y+h-.06,(z0+z1)/2))
