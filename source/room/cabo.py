"""A railway caboose that has been turned into a small home: a long wooden car on its own piece of track, with a lookout on the roof, open platforms at both ends and a deck along one side. Our own design, after the cars that rode at the end of freight trains in the early 1900s; no railroad's name or mark."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from mobil import rail_,srail_
PIN=(.56,.42,.27);TIL=(.62,.60,.56);STL=(.45,.45,.45);DEK=(.48,.36,.25);G=0;GY=-1.10;EXT=6;WOOD='pine';H=2.25;U=2.42;HC=1.74
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A=5.90;Z=1.28;C0,C1=-2.23,.35   # the car inside, and the lookout over its middle
PLAN=dict(H=H,tx=.05,u0=.73,hdri='je_gray_park',style='cabo',rail='pine',ground=1,gy=GY,lot=[0,.8,9.0,6.6],path=[-3.0,0,5.6],foot=[0,.4,6.9,3.6],clip=99.,rooms=[
 R('living','Living room and galley',-A,C1,-Z,Z,PIN,.25),R('hall','Passage',.47,2.95,.26,Z,PIN,pi/2),R('bath','Bathroom',.47,2.00,-Z,.14,TIL,.3),R('mech','Heater closet',2.12,2.95,-Z,.14,STL,0),R('main','Bedroom',3.07,A,-Z,Z,PIN,-.5),
 R('cup','The lookout',C0,C1,-Z,Z,PIN,pi/2,U,HC),
 R('porch','Side deck',-6.85,-1.0,Z+.14,4.2,DEK,0,G,2.4),R('sporch','End platform',-6.85,-A-.14,-Z,Z,DEK,pi/2,G,2.3),R('bporch','End platform behind the bedroom',A+.14,6.85,-Z,Z,DEK,-pi/2,G,2.3)],
 win=[(0,2,-5.60,-4.80,.95,1.85,1),(0,2,-1.95,-1.15,1.18,1.88,1),(0,1,.64,1.10,1.0,1.85,1),(2,0,.95,1.45,1.38,1.88,1),(1,2,1.30,2.10,.95,1.85,1),(4,0,4.45,5.35,1.0,1.85,1),(4,2,4.10,5.00,.95,1.85,1),(4,3,-1.0,-.40,1.0,1.85,1),
  (5,0,-2.02,-1.10,.74,1.44,1),(5,0,-.78,.14,.74,1.44,1),(5,2,-2.02,-1.10,.74,1.44,1),(5,2,-.78,.14,.74,1.44,1),(5,1,-1.06,-.16,.74,1.44,1),(5,1,.16,1.06,.74,1.44,1),(5,3,-1.06,-.16,.74,1.44,1),(5,3,.16,1.06,.74,1.44,1)],
 doors=[(0,6,-3.95,-3.10,2.05),(0,1,.36,1.18,2.02),(1,2,.72,1.46,2.0),(1,3,2.18,2.90,2.0),(1,4,.34,1.10,2.02),(0,7,-.38,.42,2.03),(4,8,.34,1.10,2.03)],way=[(6,7,-6.80,-6.10,2.2)],
 out={6:(0,),7:(3,),8:(1,)},bare=[],sky=[],
 stairs=[dict(a=0,b=5,x0=-2.62,x1=-.28,z0=-Z,z1=-.62,ax=0,s=1,n=11,well=[C0,-.28,-Z,-.62],rail=1,sides='rf',box=1)])
XR,ZW,EV=A+.14,Z+.14,2.50;X0,X1=C0-.14,C1+.14;YC=U+HC+.10;RE=6.96;BOT=-.22;AR,ARC=.24,.17
def arch(ev,r,w,n=9):return [(w*u,ev+r*(1-abs(u)**2.4)) for u in np.linspace(-1,1,n)]
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((2,-XR,XR,ZW),(0,-XR,XR,-ZW),(1,-ZW,ZW,-XR),(3,-ZW,ZW,XR)):W(w,3,a,b,BOT,-.04,at);W(w,0,a,b,-.04,EV,at)
    for w,a,b,at in((2,X0,X1,ZW),(0,X0,X1,-ZW),(1,-ZW,ZW,X0),(3,-ZW,ZW,X1)):W(w,0,a,b,EV,YC,at)
    def roof(x0,x1,ev,r,w):
        P=arch(ev,r,w)
        for (z0,y0),(z1,y1) in zip(P,P[1:]):
            if (z0+z1)/2<0:z0,y0,z1,y1=z1,y1,z0,y0
            L=np.hypot(z1-z0,y1-y0);q=np.sign(z1-z0);s.slope((x0,y0,z0),(1,0,0),x1-x0,(0,(y1-y0)/L,(z1-z0)/L),L,(0,abs(z1-z0),q*(y0-y1)+1e-6))
    roof(-RE,X0,EV,AR,ZW+.12);roof(X1,RE,EV,AR,ZW+.12);roof(X0-.14,X1+.14,YC,ARC,ZW+.12)
    s.PL.append((EXT,23,(-XR,BOT,ZW),(1,0,0),(0,0,-1),2*XR,2*ZW,(0,-1,0),COL[3],[]))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;BL='black';YE='bed' if 0 else 'ext'
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;up=lo>U;t.sash(glass,w,a,b,lo,hi,at)
        for q in(a-.035,b+.035):bar(w,q,(lo+hi)/2,at,.012,.07,hi-lo+.02,.034)
        bar(w,c,hi+.045,at,.016,W+.17,.09,.045);bar(w,c,lo-.03,at,.03,W+.18,.05,.085)
        if not up:bar(w,c,hi+.115,at,.05,W+.24,.03,.12,BL)   # a little tin hood that keeps the drip off
    for w,a,b,lo,hi,at in doors:
        for q in(a-.04,b+.04):bar(w,q,(lo+hi)/2,at,.012,.08,hi-lo,.034)
        bar(w,(a+b)/2,hi+.045,at,.014,b-a+.16,.09,.04);bar(w,(a+b)/2,-.020,at,-.07,b-a+.02,.05,.17,BL)
    # the car's frame: sills, corner posts, letterboards under the roof
    for w,a,b,at in((2,-XR,XR,ZW),(0,-XR,XR,-ZW)):bar(w,0,-.09,at,.02,2*XR+.05,.16,.06,BL);bar(w,0,EV-.075,at,.012,2*XR+.04,.15,.035)
    for w,at in((1,-XR),(3,XR)):bar(w,0,-.09,at,.02,2*ZW+.05,.16,.06,BL)
    for x in(-XR,XR):
        for z in(-ZW,ZW):sx=1 if x>0 else -1;sz=1 if z>0 else -1;B(.09,EV+.06,.09,(x-sx*.026,EV/2-.02,z-sz*.026))
    for x in(X0,X1):
        for z in(-ZW,ZW):sx=1 if x>0 else -1;sx=1 if x==X1 else -1;sz=1 if z>0 else -1;B(.075,YC-EV-.02,.075,(x-sx*.02,(YC+EV)/2,z-sz*.02))
    for w,at in((2,ZW),(0,-ZW)):bar(w,(X0+X1)/2,YC-.05,at,.012,X1-X0+.04,.10,.034)
    # the roof's edges, a walk of planks along the top, ribs where the sheets meet
    def edge(x0,x1,ev,r,w,h=.07):
        P=arch(ev,r,w)
        for x,q in((x0,-1),(x1,1)):
            if q==-1 and x==X1 or q==1 and x==X0:continue
            for (z0,y0),(z1,y1) in zip(P,P[1:]):B(.03,h,np.hypot(z1-z0,y1-y0)+.006,(x+q*.010,(y0+y1)/2-h/2+.012,(z0+z1)/2),BL,rx=-np.arctan2(y1-y0,z1-z0))
        for q in(-1,1):B(x1-x0,.05,.035,((x0+x1)/2,ev-.022,q*(w+.012)),BL)
        for x in np.arange(x0+.45,x1-.1,.62):
            for (z0,y0),(z1,y1) in zip(P,P[1:]):B(.030,.022,np.hypot(z1-z0,y1-y0)+.004,(x,(y0+y1)/2+.008,(z0+z1)/2),BL,rx=-np.arctan2(y1-y0,z1-z0))
    edge(-RE,X0,EV,AR,ZW+.12);edge(X1,RE,EV,AR,ZW+.12);edge(X0-.14,X1+.14,YC,ARC,ZW+.12)
    for a,b in((-RE+.02,X0-.03),(X1+.03,RE-.02)):
        for z in(-.17,0,.17):B(b-a,.028,.145,((a+b)/2,EV+AR+.075,z),'cedar')
        for x in np.arange(a+.25,b,.9):B(.05,.06,.50,(x,EV+AR+.032,0),BL)
    for w,x in((1,X0),(3,X1)):bar(w,0,EV+AR+.02,x,.02,2*ZW-.5,.05,.04,BL)
    # the platforms at the ends: planks, a rail with a gap for the steps, posts that carry the roof, a brake wheel, a ladder
    for q in(-1,1):
        xa,xb=sorted((q*XR,q*6.85));xo=q*6.85
        for i in range(6):w_=(xb-xa)/6;B(w_-.008,.034,2*Z+.28,(xa+w_*(i+.5),-.017,0),'cedar')
        B(xb-xa,.16,2*Z+.28,((xa+xb)/2,-.13,0),BL);B(.05,.20,2*Z+.30,(xo+q*.02,-.10,0),BL)
        xr=xo-q*.05
        for z in(-Z-.02,Z+.02):B(.05,EV+.06,.05,(xr,EV/2,z),BL)
        for y,h in((1.0,.045),(.55,.03),(.12,.03)):B(h,h,2*Z,(xr,y,0),'ext')
        for z in np.linspace(-Z+.2,Z-.2,9):B(.018,.90,.018,(xr,.56,z),BL)
        zb=-Z-.02
        for y,h in((1.0,.045),(.55,.03),(.12,.03)):B(xb-xa-.05,h,h,((xa+xb)/2,y,zb),'ext')
        for x in np.linspace(xa+.2,xb-.2,3):B(.018,.90,.018,(x,.56,zb),BL)
        P,F,U_=K.lathe([(.165,-.012),(.19,-.012),(.19,.012),(.165,.012)],20);t.g(t.r,BL).add(BL,np.array(P)+np.array((xr-q*.05,1.24,-.86)),F,U_);t.lathe([(0,0),(.016,0),(.016,1.24),(0,1.24)],(xr-q*.05,0,-.86),8,BL)
        for a_ in(0,pi/3,2*pi/3):B(.34,.014,.022,(xr-q*.05,1.24,-.86),BL,ry=a_)
        for z in(-1.12,-.76):B(.03,EV-.12,.03,(q*(XR+.10),EV/2+.03,z),'ext')   # the ladder up to the roof, against the wall
        for y in np.arange(.30,EV-.1,.31):B(.024,.024,.36,(q*(XR+.10),y,-.94),'ext')
        for y in(.2,EV-.22):[B(.10,.024,.024,(q*(XR+.05),y,z),'ext') for z in(-1.12,-.76)]
        for z in((-1,1) if q>0 else (-1,)):B(.028,.62,.028,(q*(XR+.02),1.0,z*(ZW-.16)+.0),'ext') if z>0 else None   # a grab iron beside the steps
        # a lamp with two colored glasses at each end, high up, and the coupler down below
        for z in(ZW+.02,):B(.12,.17,.12,(q*(XR+.02),1.98,z-.02 if 0 else ZW+.055),BL);B(.08,.10,.012,(q*(XR+.02),1.98,ZW+.120),'mred');B(.012,.10,.08,(q*(XR+.02)+q*.064,1.98,ZW+.055),'lampg');B(.05,.05,.10,(q*(XR+.02),1.98,ZW+.00),BL);t.lathe([(0,0),(.05,0),(.03,.06),(0,.07)],(q*(XR+.02),2.065,ZW+.055),10,BL)
        B(.52,.16,.20,(q*7.12,BOT-.02,0),BL);B(.22,.24,.30,(q*7.40,BOT-.02,.02),BL);B(.16,.20,.09,(q*7.52,BOT-.02,-.13),BL)
    t.steps(6.10,6.80,ZW,1,4,'cedar');[srail_(B,x,ZW+.03,1,GY,1.17,col='black') for x in(6.06,6.84)]
    # two trucks of four wheels each, on rails that lie in the yard
    B(2*XR-.4,.22,1.0,(0,BOT-.11,0),BL);yr=GY+.17;rw=.37
    for xc in(-4.1,4.1):
        for x in(xc-.80,xc+.80):
            for q in(-1,1):
                for rr,d,m,o in((rw,.12,BL,0),(rw*.80,.125,'steel',.004),(.11,.20,BL,.05)):
                    P,F,U_=K.lathe([(0,0),(rr*.96,0),(rr,.02),(rr,d-.02),(rr*.96,d),(0,d)],24);P=np.array(P);P=np.stack([P[:,0],-P[:,2],P[:,1]],1)*(1,1,q);F=np.array(F);F=F if q>0 else F[:,::-1];t.g(t.r,m).add(m,P+np.array((x,yr+rw,q*(.70+o)),float),F,U_)
            B(.10,.10,1.4,(x,yr+rw,0),BL)
        for q in(-1,1):
            z=q*.96;B(1.10,.13,.10,(xc,yr+rw+.10,z),BL);B(.58,.09,.11,(xc,yr+rw-.12,z),BL)
            for x in(xc-.80,xc+.80):B(.26,.26,.13,(x,yr+rw,z),BL)
            for x in(xc-.62,xc+.62):B(.50,.09,.10,(x,yr+rw+.055,z),BL)
            for x in(xc-.13,xc,xc+.13):t.lathe([(0,0),(.055,0),(.055,.05),(.040,.06),(.055,.075),(.055,.11),(0,.11)],(x,yr+rw-.075,z),8,BL)
    for q in(-1,1):B(5.0,.03,.03,(0,BOT-.36,q*.62),BL);[B(.05,.34,.05,(x,BOT-.19,q*.62),BL) for x in(-2.4,0,2.4)]
    from boatkit import belly;belly(t,B,[('gas',-1.55,.85),('water',-.10,1.30),('waste',1.45,1.20)],BOT,-ZW+.03,-.72,-1,GY)
    # the pipe of the iron stove, held by three wires
    t.lathe([(0,0),(.16,0),(.16,.05),(.075,.09),(.075,.62),(.10,.62),(.10,.66),(.17,.68),(.02,.80),(0,.80)],(-4.15,EV+.10,-.80),14,BL)
    # the deck: planks, a skirt, rails and wide steps
    x0,x1,z0,z1=-6.85,-1.0,ZW,4.2
    B(x1-x0+.10,.14,.045,((x0+x1)/2,-.075,z1+.02),'cedar');[B(.045,.14,z1-z0,(x,-.075,(z0+z1)/2),'cedar') for x in(x0-.02,x1+.02)]
    n=20;w_=(z1-z0)/n
    for i in range(n):B(x1-x0,.034,w_-.008,((x0+x1)/2,-.019,z0+w_*(i+.5)),'cedar')
    B(x1-x0,.02,z1-z0,((x0+x1)/2,-.048,(z0+z1)/2),'black')
    t.skirt(x0,x1,True,z1,1,'cedar');t.skirt(z0,z1,False,x0,-1,'cedar');t.skirt(z0,z1,False,x1,1,'cedar')
    c='cedar';rail_(B,x0+.05,-4.15,True,z1-.06,col=c);rail_(B,-2.85,x1-.05,True,z1-.06,col=c);rail_(B,z0+.05,z1-.10,False,x0+.05,col=c);rail_(B,z0+.10,z1-.10,False,x1-.05,col=c);t.steps(-4.10,-2.90,z1,1,5,c);[srail_(B,x,z1-.06,1,GY,1.46,col=c) for x in(-4.16,-2.84)]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    PN='oak#c89a62';I={q[0]:i for i,q in enumerate(RMS)}
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];hi_=HH[r]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.10,.016,(x+p)/2,.05,.007)
                x=k
            put(r,w,hi-(x0 if al else z0),.07,.022,((x0+x1)/2 if al else (z0+z1)/2),hi_-.035,.011,.004)
    B=lambda r,w,h,d,c:vic.bx(g((I[r],4),PN),PN,w,h,d,c,r=.006)
    for x in np.arange(-A+.5,C0-.1,.80):B('living',.055,.05,2*Z-.05,(x,H-.028,0))   # the car's own ribs across the ceiling
    for x in(3.7,4.45,5.2):B('main',.055,.05,2*Z-.05,(x,H-.028,0))
    for x in(-1.6,-.95,-.3):B('cup',.05,.045,2*Z-.05,(x,U+HC-.026,0))
REG=dict(n='Railway caboose',model='Railway caboose',style='Railway caboose',look=2,after='wald',heat="one(('regis',None))",tp="[('bt_hold',None)]",ent=['porch',-3.5,3.7,0],
 note='A caboose rode at the very end of a freight train. It was the conductor’s office and the crew’s home on the road, with bunks and a stove. From the lookout on the roof they could watch the whole train for smoke. Since the 1980s a small box with a light does the watching, and many cabooses found new work as cabins.',
 hs=dict(sky='sky2',yr=1910,sz='Small',r0=0,d='A red car from the end of a freight train, parked on its own piece of track. A galley and an iron stove below, a stair up to the lookout with windows on every side, a bedroom at the far end, and an open platform at both ends to wave from.'),
 lot="""n='Railway caboose',D=15.8,gy=1.10,dx=5.0,px=-3.5,front=(-3.5,6.0),drive=(6.4,2.0),ground='lawn',yard='cabo',lab=7.6,letter='black',
  body=[(-6.06,6.06,-1.44,1.44)],flat=[(-6.85,-1.0,1.42,4.2),(-6.85,-6.0,-1.42,1.42),(6.0,6.85,-1.42,1.42)],step=[(-4.10,-2.90,4.2,5.7,-.02,-1.10),(6.10,6.80,1.42,2.62,-.02,-1.10)],
  low=[(-6.85,-4.12,4.08,4.2,0,1.0),(-2.88,-1.0,4.08,4.2,0,1.0),(-6.86,-6.74,-1.42,4.1,0,1.0),(-1.12,-1.0,1.5,4.1,0,1.0),(-6.85,-6.1,-1.42,-1.26,0,1.0),(6.74,6.86,-1.42,1.42,0,1.0),(6.1,6.85,-1.42,-1.26,0,1.0),(-7.6,-6.86,-.35,.35,-1.1,0.),(6.86,7.6,-.35,.35,-1.1,0.)],
  path=[(-3.5,6.6),(-3.5,4.4)],back=[(6.45,3.4),(6.45,2.9)],wstep=[(-4.2,-2.8,4.2,5.8),(6.05,6.88,1.42,2.8)],edge=[(-6.9,6.9,-1.45,1.45),(-6.9,-.95,1.3,4.25)],
  lamps=[(-2.85,1.60,1.95,.6)],park=[('car_pickup',5.0,7.6,'#3f6b5c',0,.0)]""",
 yard="")
