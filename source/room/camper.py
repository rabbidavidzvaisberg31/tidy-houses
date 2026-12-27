"""A big motorhome parked for the season: a long painted coach whose living room and bedroom slide out of its sides, a striped awning over a wooden deck. Our own design, no make."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from mobil import rail_,srail_
PLK=(.50,.38,.26);TIL=(.62,.60,.56);STL=(.48,.48,.48);DEK=(.50,.38,.27);G=0;GY=-.95;EXT=8;WOOD='white'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=2.2:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-6.3,7.0;Z0,Z1=-1.22,1.22
PLAN=dict(H=2.2,tx=.05,u0=.73,hdri='je_gray_park',style='camper',rail='oak',ground=1,gy=GY,lot=[0,.4,9.0,6.4],path=[-3.0,0,5.6],foot=[0,.4,7.8,3.6],rooms=[
 R('cab','Driver’s cab',A,-4.30,Z0,Z1,PLK,.5),R('living','Living room and kitchen',-4.18,.5,-2.05,Z1,PLK,.3),R('hall','Hall',.62,3.6,.22,Z1,PLK,pi/2),R('bath','Bathroom',.62,2.2,Z0,.10,TIL,.3),R('mech','Furnace and laundry closet',2.32,3.6,Z0,.10,STL,0),
 R('main','Bedroom',3.72,B_-1.32,-1.98,Z1,PLK,-.4),R('closet','Walk-in closet',B_-1.20,B_,Z0,Z1,PLK,-.4),
 R('porch','Deck under the awning',-5.6,.9,Z1+.14,4.4,DEK,0,G,2.3),R('patio','Fire pit patio',2.6,6.8,2.4,5.6,STL,0,GY+.05,2.4)],
 win=[(0,1,-.95,.95,.88,1.85,2),(0,0,-6.05,-4.9,.92,1.80,1),(0,2,-6.12,-5.62,.92,1.80,1),(1,0,-3.6,-1.2,.80,1.85,3),(1,2,-3.4,-1.0,.80,1.85,3),(3,0,1.1,1.7,1.40,1.85,1),(5,0,4.0,5.4,.85,1.80,2),(5,2,4.0,5.4,.85,1.80,2),(6,0,6.1,6.7,1.25,1.80,1)],
 doors=[(0,1,-.85,.95,2.08),(1,2,.34,1.10,2.05),(2,3,1.1,1.8,2.05),(2,4,2.5,3.3,2.05),(2,5,.34,1.10,2.05),(5,6,-.45,.45,2.05),(0,7,-5.42,-4.60,2.06)],
 out={7:(5,),8:(5,)},bare=[],sky=[],stairs=[])
EXT=8;XL,XR,ZB,ZF=A-.14,B_+.14,Z0-.14,Z1+.14;EV=2.52;BOT=-.42
S1=(-4.32,.64,-2.19);S2=(3.58,5.82,-2.12)   # the two rooms that slide out behind: from, to, their outer wall
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    def side(w,p,q,at):W(w,1,p,q,BOT,.30,at);W(w,0,p,q,.30,EV,at)
    # the coach: a dark band below, cream above; it stands on wheels, so nothing goes down to the ground
    side(2,XL,XR,ZF);side(1,ZB,ZF,XL);side(3,ZB,ZF,XR)
    for p,q in((XL,S1[0]),(S1[1],S2[0]),(S2[1],XR)):side(0,p,q,ZB)
    for p,q in(S1[:2],S2[:2]):W(0,1,p,q,BOT,-.06,ZB);W(0,0,p,q,2.36,EV,ZB)
    for a,b,z in(S1,S2):
        W(0,1,a,b,-.06,.30,z);W(0,0,a,b,.30,2.36,z)
        for w,x in((1,a),(3,b)):W(w,1,z,ZB,-.06,.30,x);W(w,0,z,ZB,.30,2.36,x)
        s.slope((a-.02,2.40,ZB+.02),(1,0,0),b-a+.04,(0,-.04,-1),ZB-z+.05,(0,1,-.04))
    s.PL.append((EXT,23,(XL,BOT,ZF),(1,0,0),(0,0,-1),XR-XL,ZF-ZB,(0,-1,0),COL[3],[]))
    # a low rounded roof
    P=[(ZF*u,EV+.16*(1-abs(u)**2.6)) for u in np.linspace(-1,1,9)]
    for (z0,y0),(z1,y1) in zip(P,P[1:]):
        if (z0+z1)/2<0:z0,y0,z1,y1=z1,y1,z0,y0
        L=np.hypot(z1-z0,y1-y0);q=np.sign(z1-z0);s.slope((XL,y0,z0),(1,0,0),XR-XL,(0,(y1-y0)/L,(z1-z0)/L),L,(0,abs(z1-z0),q*(y0-y1)+1e-6))
    top=EV+.16;poly=[(z-ZB,top-y) for z,y in P]+[(0,.16)]
    for w,at in((1,XL),(3,XR)):W(w,0,ZB,ZF,EV,top,at,poly[:-1])
def wheel(B,t,x,z,q,r=.42):   # tire and hub, as short round disks lying on their side
    n=24
    for rr,d,m,o in((r,.30,'black',0),(.25,.31,'alu',.010),(.10,.36,'steel',.026)):
        P,F,U=K.lathe([(0,0),(rr*.94,0),(rr,.04),(rr,d-.04),(rr*.94,d),(0,d)],n);P=np.array(P);P=np.stack([P[:,0],-P[:,2],P[:,1]],1)*(1,1,q)   # stand it up: its axis along z
        F=np.array(F);F=F if q>0 else F[:,::-1];t.g(t.r,m).add(m,P+np.array((x,GY+r,z+q*(o-d)),float),F,U)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at);n=max(1,round(W/.9))
        for q in(a-.035,b+.035):bar(w,q,(lo+hi)/2,at,.010,.07,hi-lo+.14,.028,'black')
        for q in(lo-.035,hi+.035):bar(w,c,q,at,.010,W+.14,.07,.028,'black')
        for i in range(1,n):bar(w,a+W*i/n,(lo+hi)/2,at,-.05,.04,hi-lo,.03,'black')
    for w,a,b,lo,hi,at in doors:
        for q in(a-.04,b+.04):bar(w,q,(lo+hi)/2,at,.012,.08,hi-lo,.03,'alu')
        bar(w,(a+b)/2,hi+.04,at,.012,b-a+.16,.08,.03,'alu');bar(w,(a+b)/2,-.021,at,-.07,b-a+.02,.05,.17,'alu')
    # swooping stripes along the sides, in two colors, and the seam between the colors
    skip=lambda w,p,q,at:any(ww==w and abs(a2-at)<.2 and a-.08<q and b+.08>p for ww,a,b,lo,hi,a2 in doors)
    for w,at,rs in((2,ZF,[(XL,XR)]),(0,ZB,[(XL,S1[0]),(S1[1],S2[0]),(S2[1],XR)]),(0,S1[2],[S1[:2]]),(0,S2[2],[S2[:2]])):
        for p,q in rs:
            U=np.linspace(p,q,max(2,round((q-p)/.30)+1))
            for a,b in zip(U,U[1:]):
                if skip(w,a,b,at):continue
                f=lambda x,k:.42+k*.12+.20*np.sin((x-XL)*.42+k*.25)
                for k,m in((0,'steel'),(1,'black')):y0,y1=f(a,k),f(b,k);bar(w,(a+b)/2,(y0+y1)/2,at,.004,np.hypot(b-a,y1-y0)+.01,(.10,.045)[k],.010,m,**(dict(rz=np.arctan2(y1-y0,b-a))))
    for w,p,q,at in((2,XL,XR,ZF),(1,ZB,ZF,XL),(3,ZB,ZF,XR)):bar(w,(p+q)/2,EV-.03,at,.015,q-p+.04,.06,.04,'alu');bar(w,(p+q)/2,BOT+.03,at,.012,q-p+.03,.06,.03,'alu')
    for p,q in((XL,S1[0]),(S1[0],S1[1]),(S1[1],S2[0]),(S2[0],S2[1]),(S2[1],XR)):bar(0,(p+q)/2,EV-.03,ZB,.015,q-p+.01,.06,.04,'alu')
    for a,b,z in(S1,S2):
        for x in(a,b):B(.05,2.44,.05,(x,1.15,z),'alu')
        B(b-a+.05,.05,.05,((a+b)/2,2.37,z),'alu');B(b-a+.05,.05,.05,((a+b)/2,-.05,z),'alu');B(b-a,.03,ZB-z,((a+b)/2,-.075,(z+ZB)/2),'black')
    for x in(XL,XR):
        for z in(ZB,ZF):sx=1 if x>0 else -1;sz=1 if z>0 else -1;B(.07,EV-BOT,.07,(x-sx*.018,(EV+BOT)/2,z-sz*.018),'white')
    # the front: a big pane, wipers, a dark mask, lamps, a bumper and two mirrors on arms
    for z in(-.62,.62):B(.05,.20,.34,(XL-.02,.18,z*1.38),'white');B(.03,.14,.26,(XL-.048,.18,z*1.38),'alu')
    B(.16,.26,ZF-ZB-.02,(XL-.06,-.28,0),'white');B(.03,.18,1.3,(XL-.02,.16,0),'black')
    for i in range(4):B(.03,.018,1.3,(XL-.036,.10+.04*i,0),'alu')
    for z in(ZB,ZF):q=1 if z>0 else -1;B(.30,.05,.05,(XL-.14,1.92,z+q*.04),'black');B(.14,.46,.22,(XL-.30,1.66,z+q*.12),'black')
    for z in(-.45,.45):B(.02,.02,.80,(XL-.03,.93,z),'black',rx=.10)
    # the back: lamps, a ladder to the roof, a spare wheel cover, a bumper
    for z in(-1.12,1.12):B(.04,.36,.12,(XR+.012,.52,z),'mred')
    B(.14,.20,ZF-ZB-.02,(XR+.05,-.30,0),'white')
    for z in(-.98,-.60):B(.035,2.72,.035,(XR+.12,1.20,z),'alu');[B(.12,.03,.03,(XR+.06,y,z),'alu') for y in(.0,2.4)]
    for i in range(8):B(.03,.03,.38,(XR+.12,.10+.32*i,-.79),'alu')
    # wheels, a dark underside, jacks
    B(XR-XL-.5,.34,1.7,((XL+XR)/2,BOT-.17,0),'black')
    for x in(-5.0,4.0,5.05):
        for z,q in((ZB-.03,-1),(ZF+.03,1)):wheel(B,t,x,z,q)
        for z,q in((ZB,-1),(ZF,1)):
            for i in range(9):a=pi*i/8;B(.20,.05,.05,(x+.48*np.cos(a),GY+.42+.455*np.sin(a),z+q*.014),'black',rz=a+pi/2) if GY+.42+.455*np.sin(a)>BOT else None
    for x in(-3.4,2.6):
        for z in(-1.0,1.0):B(.09,-GY+BOT,.09,(x,(GY+BOT)/2,z),'alu');B(.34,.04,.34,(x,GY+.02,z),'black')
    # under the floor at the back: fresh water, waste water, a propane cylinder
    from boatkit import belly;belly(t,B,[('gas',-2.35,.95),('water',-.85,1.55),('waste',.95,1.45),('waste',2.35,.95),('pipe',3.05,.40)],BOT,ZB+.03,-.86,-1,GY)
    # storage hatches along the belly
    for x in(-2.6,-1.3,0,1.3,2.6):bar(2,x,-.17,ZF,.004,1.16,.36,.012,'white');bar(2,x,-.10,ZF,.014,.14,.03,.012,'black')
    # things on the roof: two air conditioners, vents, a dish under a dome
    for x in(-2.0,4.9):B(.98,.26,.74,(x,EV+.29,0),'white');B(.80,.05,.60,(x,EV+.44,0),'white');B(.02,.14,.60,(x-.50,EV+.29,0),'black')
    for x in(1.4,2.9,-4.9):B(.40,.10,.40,(x,EV+.20,.2),'white')
    P,F,U=K.lathe([(0,0),(.30,0),(.32,.10),(.24,.27),(0,.34)],18);t.g(t.r,'white').add('white',np.array(P)+np.array((.2,EV+.13,0)),F,U)
    # the awning over the deck: a roller on the coach, two long arms, stripes with a scalloped edge
    x0,x1,z1=-5.6,.9,4.4;n=22;ya,yb=2.44,2.14;l=np.hypot(ya-yb,z1+.2-ZF);a=np.arctan2(ya-yb,z1+.2-ZF);w_=(x1-x0)/n
    B(x1-x0+.1,.11,.11,((x0+x1)/2,ya+.0,ZF+.07),'white')
    for i in range(n):B(w_-.002,.012,l,(x0+w_*(i+.5),(ya+yb)/2,(ZF+z1+.2)/2),('canvas','mgreen')[i%2],rx=a);B(w_-.002,.16,.010,(x0+w_*(i+.5),yb-.08,z1+.2),('canvas','mgreen')[i%2])
    # the deck: edge, lattice, rail, steps
    X0,X1=-5.6,.9
    B(X1-X0+.10,.14,.045,((X0+X1)/2,-.075,z1+.02),'oak');[B(.045,.14,z1-ZF,(x,-.075,(ZF+z1)/2),'oak') for x in(X0-.02,X1+.02)]
    t.skirt(X0,X1,True,z1,1,'oak');t.skirt(ZF,z1,False,X0,-1,'oak');t.skirt(ZF,z1,False,X1,1,'oak')
    rail_(B,X0+.05,-3.6,True,z1-.06,col='oak');rail_(B,-2.4,X1-.05,True,z1-.06,col='oak');rail_(B,ZF+.10,z1-.10,False,X0+.05,col='oak');rail_(B,ZF+.10,z1-.10,False,X1-.05,col='oak');t.steps(-3.52,-2.48,z1,1,5,'oak');[srail_(B,x,z1-.06,1,GY,1.44,col='oak') for x in(-3.58,-2.42)]
    for x in(X0+.05,X1-.05):B(.07,2.16,.07,(x,1.08,z1-.06),'alu')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];hi_=HH[r]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.08,.014,(x+p)/2,.04,.006)
                x=k
            put(r,w,hi-(x0 if al else z0),.05,.03,((x0+x1)/2 if al else (z0+z1)/2),hi_-.025,.015,.004)
REG=dict(n='Motorhome',model='Motorhome with slide-outs',style='Camping',look=1,after='tent',heat="one(('regis',None))",tp="[('bt_hold',None)]",ent=['porch',-3.0,3.9,0],
 note='The first motorhomes were built around 1910 on the frames of early automobiles, some with bunks and even a sink. The rooms that slide out of the sides became common in the 1990s. They close up for the road and double the living room when parked.',
 hs=dict(sky='sky2',yr=2020,sz='Medium',d='A house that could drive away tomorrow. The living room and the bedroom slide out of the back wall, a striped awning covers the deck, and there is a real kitchen, a bathroom with a shower, a washer and a walk-in closet. The driver’s seats turn around to join the party.'),
 lot="""n='Motorhome',D=15.8,gy=.95,dx=4.8,px=-3.0,front=(-3.0,5.9),drive=(5.8,2.3),ground='lawn',yard='camper',lab=7.4,letter='black',
  body=[(-6.44,7.14,-1.36,1.36),(-4.32,.64,-2.2,-1.3),(3.58,5.82,-2.13,-1.3)],flat=[(-5.6,.9,1.36,4.4)],step=[(-3.52,-2.48,4.4,5.9,-.02,-.95)],
  low=[(-5.6,-3.6,4.28,4.4,0,1.0),(-2.4,.9,4.28,4.4,0,1.0),(-5.6,-5.48,1.5,4.3,0,1.0),(.78,.9,1.5,4.3,0,1.0)],
  path=[(-3.0,6.6),(-3.0,4.4)],back=[(-1.0,-5.2),(-1.0,-4.6)],wstep=[(-3.65,-2.35,4.4,6.0)],edge=[(-6.46,7.16,-1.38,1.38),(-4.34,.66,-2.2,-1.3),(3.56,5.84,-2.15,-1.3),(-5.65,.95,1.3,4.45)],
  lamps=[(-4.0,1.9,1.6,.6)],park=[]""",
 yard="('cp_tri',4.6,3.9,0)")
