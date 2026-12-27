"""A camper van fitted out like a small apartment: a tall two-tone van with a kitchen, a shower room, a bed over the garage and a deck under a striped awning. Our own design, no make."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from mobil import rail_,srail_
import camper
PLK=(.56,.43,.29);TIL=(.62,.60,.56);STL=(.40,.40,.41);DEK=(.50,.38,.27);G=0;GY=-.80;EXT=6;WOOD='pine'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=2.02:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-3.3,5.1;Z0,Z1=-1.04,1.04
PLAN=dict(H=2.02,tx=.045,u0=.73,hdri='je_gray_park',style='van',rail='oak',ground=1,gy=GY,lot=[.4,1.0,6.4,5.2],path=[-1.2,0,5.6],foot=[.4,1.0,5.8,3.4],rooms=[
 R('cab','Living room and kitchen',A,.42,Z0,Z1,PLK,.5),R('hall','Hall',.54,1.96,.10,Z1,PLK,pi/2),R('bath','Shower room',.54,1.96,Z0,-.02,TIL,.2),R('main','Bedroom',2.08,4.18,Z0,Z1,PLK,-.4),R('mech','Gear and heater closet',4.30,B_,Z0,Z1,STL,-pi/2),
 R('porch','Deck under the awning',-2.7,1.9,Z1+.14,3.9,DEK,0,G,2.2),R('ramp','Back ramp',B_+.14,6.5,-1.0,1.0,DEK,-pi/2,G-.02,2.2)],
 win=[(0,1,-.86,.86,.95,1.75,2),(0,0,-2.95,-2.2,.95,1.70,1),(0,0,-1.2,.0,1.12,1.70,2),(0,2,-3.0,-2.35,.95,1.70,1),(3,0,2.6,3.6,.95,1.65,1),(3,2,2.6,3.6,.95,1.65,1)],
 doors=[(0,1,.22,.92,1.96),(1,2,.86,1.60,1.94),(1,3,.22,.92,1.96),(0,5,-1.9,-.5,1.96),(4,6,-.55,.55,1.94)],
 out={5:(5,),6:(5,)},bare=[],sky=[],stairs=[])
EXT=6;XL,XR,ZB,ZF=A-.14,B_+.14,Z0-.14,Z1+.14;EV=2.16;BOT=-.42;XN=XL-1.05   # XN: the tip of the hood
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,p,q,at in((2,XL,XR,ZF),(0,XL,XR,ZB),(1,ZB,ZF,XL),(3,ZB,ZF,XR)):W(w,1,p,q,BOT,.86,at);W(w,0,p,q,.86,EV,at)
    s.PL.append((EXT,23,(XN,BOT,ZF),(1,0,0),(0,0,-1),XR-XN,ZF-ZB,(0,-1,0),COL[3],[]))
    P=[((ZF)*u,EV+.20*(1-abs(u)**2.8)) for u in np.linspace(-1,1,9)]
    for (z0,y0),(z1,y1) in zip(P,P[1:]):
        if (z0+z1)/2<0:z0,y0,z1,y1=z1,y1,z0,y0
        L=np.hypot(z1-z0,y1-y0);q=np.sign(z1-z0);s.slope((XL,y0,z0),(1,0,0),XR-XL,(0,(y1-y0)/L,(z1-z0)/L),L,(0,abs(z1-z0),q*(y0-y1)+1e-6))
    top=EV+.20;poly=[(z-ZB,top-y) for z,y in P]
    for w,at in((1,XL),(3,XR)):W(w,0,ZB,ZF,EV,top,at,poly)
    # the short sloping hood in front of the glass
    h0,h1=.80,.44;L=XL-XN
    W(1,1,ZB,ZF,BOT,h1,XN)
    for w,at in((0,ZB),(2,ZF)):W(w,1,XN,XL,BOT,h0,at,[(0,h0-h1),(L,0),(L,h0-BOT),(0,h0-BOT)])
    s.PL.append((EXT,21,(XL,h0,ZB),(0,0,1),unit((-L,h1-h0,0)),ZF-ZB,float(np.hypot(L,h0-h1)),unit((h1-h0,L,0)),COL[1],[]))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;camper.GY,keep=GY,camper.GY
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at);n=max(1,round(W/.95))
        for q in(a-.035,b+.035):bar(w,q,(lo+hi)/2,at,.008,.07,hi-lo+.14,.024,'black')
        for q in(lo-.035,hi+.035):bar(w,c,q,at,.008,W+.14,.07,.024,'black')
        for i in range(1,n):bar(w,a+W*i/n,(lo+hi)/2,at,-.05,.04,hi-lo,.03,'black')
    for w,a,b,lo,hi,at in doors:
        for q in(a-.03,b+.03):bar(w,q,(lo+hi)/2,at,.010,.06,hi-lo,.026,'black')
        bar(w,(a+b)/2,hi+.03,at,.010,b-a+.12,.06,.026,'black');bar(w,(a+b)/2,-.021,at,-.07,b-a+.02,.05,.17,'alu')
    # a line between the two colors, the rail of the sliding door, corners, gutters
    cut=lambda w,at:[(a-.06,b+.06) for ww,a,b,lo,hi,a2 in doors if ww==w and abs(a2-at)<.2]
    for w,p,q,at in((2,XL,XR,ZF),(0,XL,XR,ZB),(3,ZB,ZF,XR)):
        x=p
        for a,b in cut(w,at)+[(q,q)]:
            if a-x>.05:bar(w,(x+a)/2,.86,at,.006,a-x,.045,.014,'white');bar(w,(x+a)/2,BOT+.05,at,.008,a-x,.10,.020,'black')
            x=b
        bar(w,(p+q)/2,EV-.01,at,.012,q-p+.02,.05,.03,'black')
    bar(2,.55,1.02,ZF,.012,2.0,.03,.02,'black')
    for x in(XL,XR):
        for z in(ZB,ZF):sx=1 if x>0 else -1;sz=1 if z>0 else -1;B(.06,EV-.86,.06,(x-sx*.018,(EV+.86)/2,z-sz*.018),'white')
    # the nose: round lamps, a barred grille, a bumper with a rack, wipers, mirrors
    for z in(-.84,.84):
        for rr,d,m in((.15,.05,'alu'),(.115,.07,'white')):
            P,F,U=K.lathe([(0,0),(rr,0),(rr,d*.7),(rr*.7,d),(0,d)],20);P=np.array(P);P=np.stack([-P[:,1],P[:,0],P[:,2]],1);g(EXT,m).add(m,P+np.array((XN,.17,z),float),F,U)
    B(.03,.30,1.24,(XN-.01,.16,0),'black');[B(.02,.018,1.22,(XN-.03,.05+.055*i,0),'alu') for i in range(5)];B(.16,.17,ZF-ZB+.04,(XN-.05,-.19,0),'alu')
    [B(.02,.02,.72,(XL-.03,.90,z),'black',rx=.12) for z in(-.42,.42)]
    for z in(ZB,ZF):q=1 if z>0 else -1;B(.05,.05,.20,(XL+.12,1.20,z+q*.12),'black');B(.10,.30,.18,(XL+.10,1.30,z+q*.26),'black')
    # the back: lamps, a ladder, a wheel under a cover
    for z in(-1.05,1.05):B(.035,.34,.12,(XR+.010,.62,z),'mred')
    pass
    for z in(.72,1.0):B(.03,2.2,.03,(XR+.09,1.18,z),'alu');[B(.09,.03,.03,(XR+.045,y,z),'alu') for y in(.2,2.1)]
    for i in range(7):B(.026,.026,.30,(XR+.09,.24+.30*i,.86),'alu')
    B(XR-XN-.5,.20,1.6,((XN+XR)/2,BOT-.10,0),'black')
    for x in(-3.75,3.7):
        for z,q in((ZB-.03,-1),(ZF+.03,1)):camper.wheel(B,t,x,z,q,.37)
        for z,q in((ZB,-1),(ZF,1)):
            for i in range(9):a=pi*i/8;y=GY+.37+.40*np.sin(a);y>BOT and B(.19,.05,.05,(x+.42*np.cos(a),y,z+q*.012),'black',rz=a+pi/2)
    # under the floor at the back: water, waste water, a propane cylinder
    from boatkit import belly;belly(t,B,[('gas',-2.25,.80),('water',-.75,1.35),('waste',1.15,1.45),('pipe',2.25,.36)],BOT,ZB+.02,-.81,-1,GY)
    # on the roof: a rack with a deck, sun panels, a fan, a board
    for z in(-.92,.92):B(7.0,.045,.045,(1.0,EV+.30,z),'black');[B(.045,.18,.045,(x,EV+.20,z),'black') for x in(-2.4,-.1,2.2,4.4)]
    for x in np.arange(-2.4,4.5,.75):B(.05,.03,1.84,(x,EV+.29,0),'black')
    for x in(1.35,2.75):B(1.30,.035,1.60,(x,EV+.335,0),'alu');[B(.30,.012,.48,(x-.47+.31*i,EV+.357,-.52+.52*j),'black') for i in range(4) for j in range(3)]
    B(.42,.12,.42,(-1.35,EV+.28,.0),'white')
    # the awning and the deck
    x0,x1,z1=-2.7,1.9,3.9;n=16;ya,yb=2.22,1.98;zz=ZF+.02;l=np.hypot(ya-yb,z1+.15-zz);a=np.arctan2(ya-yb,z1+.15-zz);w_=(x1-x0)/n
    B(x1-x0+.08,.12,.10,((x0+x1)/2,ya+.01,ZF+.06),'black')
    for i in range(n):B(w_-.002,.012,l,(x0+w_*(i+.5),(ya+yb)/2,(zz+z1+.15)/2),('canvas','mterra')[i%2],rx=a);B(w_-.002,.14,.010,(x0+w_*(i+.5),yb-.07,z1+.15),('canvas','mterra')[i%2])
    B(x1-x0+.10,.14,.045,((x0+x1)/2,-.075,z1+.02),'oak');[B(.045,.14,z1-ZF,(x,-.075,(ZF+z1)/2),'oak') for x in(x0-.02,x1+.02)]
    t.skirt(x0,x1,True,z1,1,'oak');t.skirt(ZF,z1,False,x0,-1,'oak');t.skirt(ZF,z1,False,x1,1,'oak')
    rail_(B,x0+.05,-1.75,True,z1-.06,col='oak');rail_(B,-.65,x1-.05,True,z1-.06,col='oak');rail_(B,ZF+.10,z1-.10,False,x0+.05,col='oak');rail_(B,ZF+.10,z1-.10,False,x1-.05,col='oak');t.steps(-1.67,-.73,z1,1,4,'oak');[srail_(B,x,z1-.06,1,GY,1.16,col='oak') for x in(-1.73,-.67)]
    for x in(x0+.05,x1-.05):B(.055,1.98,.055,(x,.99,z1-.06),'alu')
    # a landing behind, with a step down to the side
    xa,xb=XR,6.5;B(.045,.14,2.0,(xb+.02,-.095,0),'oak');[B(xb-xa,.14,.045,((xa+xb)/2,-.095,z),'oak') for z in(-1.02,1.02)];t.skirt(-1.0,1.0,False,xb,1,'oak');t.skirt(xa,xb,True,-1.0,-1,'oak');t.skirt(xa,xb,True,1.0,1,'oak')
    rail_(B,-.95,.95,False,xb-.05,col='oak');rail_(B,xa+.12,xb-.05,True,.95,col='oak');t.steps(xa+.10,xb-.10,-1.0,-1,4,'oak');[srail_(B,x,-.94,-1,GY,1.16,col='oak') for x in(xa+.06,xb-.05)]
    camper.GY=keep
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.06,.012,(x+p)/2,.03,.005)
                x=k
REG=dict(n='Camper van',model='Camper van with a deck',style='Camping',look=1,after='camper',heat="one(('regis',None))",tp="[('bt_hold',None)]",ent=['porch',-1.2,3.4,0],
 note='In 1951 a German company began fitting vans with a bed, a table and cupboards, and people have been living on the road in them ever since. No hollow is wasted: the bed sits on drawers, the driver’s seats turn into armchairs, and the sun on the roof runs the lights.',
 hs=dict(sky='sky2',yr=2020,sz='Small',d='A whole apartment in a van: a kitchen with two burners, a bench that becomes a bed, a real shower, and a bedroom at the back with drawers beneath. Sun panels on the roof make the electricity. The deck and its striped awning double the space.'),
 lot="""n='Camper van',D=14.8,gy=.80,dx=6.4,px=-1.2,front=(-1.2,5.15),drive=(2.6,1.5),ground='lawn',yard='van',lab=6.4,letter='black',
  body=[(-4.5,5.24,-1.18,1.18)],flat=[(-2.7,1.9,1.18,3.9),(5.24,6.5,-1.0,1.0)],step=[(-1.67,-.73,3.9,5.1,-.02,-.80),(5.34,6.40,-2.2,-1.0,-.80,-.02)],
  low=[(-2.7,-1.75,3.78,3.9,0,1.0),(-.65,1.9,3.78,3.9,0,1.0),(-2.7,-2.58,1.3,3.8,0,1.0),(1.78,1.9,1.3,3.8,0,1.0),(6.38,6.5,-1.0,1.0,0,1.0),(5.3,6.4,.89,1.0,0,1.0)],
  path=[(-1.2,5.6),(-1.2,4.0)],back=[(5.87,-3.6),(5.87,-2.4),(5.87,-1.4)],wstep=[(-1.8,-.6,3.9,5.2),(5.24,6.5,-2.3,-1.0)],edge=[(-4.52,5.26,-1.2,1.2),(-2.75,1.95,1.15,3.95),(5.2,6.55,-1.05,1.05)],
  lamps=[(-2.2,1.7,1.4,.5)],park=[]""",
 yard="('cp_hmk',-6.6,-3.4,.5)")
