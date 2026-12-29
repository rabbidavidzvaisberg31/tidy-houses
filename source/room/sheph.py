"""A shepherd's hut made into a small home: a round-topped wagon of corrugated iron on four cast iron wheels, with a stable door, an iron stove and a bunk from wall to wall. Our own design, after the farm huts of the 1800s."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from mobil import rail_,srail_
PIN=(.60,.47,.31);TIL=(.62,.64,.60);STL=(.45,.45,.45);DEK=(.48,.36,.25);G=0;GY=-.96;EXT=4;WOOD='pine';H=2.55
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A=3.50;Z=1.22;EV_=2.10
V=dict(p=[(0,0,2.55),(0,.34,2.669),(0,-.34,2.669),(0,.757,3.023),(0,-.757,3.023)])   # the rounded ceiling, in five flat strips
PLAN=dict(H=H,tx=.05,u0=.73,hdri='je_gray_park',style='sheph',rail='pine',ground=1,gy=GY,lot=[0,.6,5.6,5.4],path=[0,0,4.6],foot=[0,.4,3.7,2.4],clip=99.,keep=('turf','steel'),rooms=[
 R('living','Living room, kitchen and bunk',-A,1.55,-Z,Z,PIN,.9),R('bath','Washroom',1.67,A,-Z,.12,TIL,-pi/2),R('mech','Heater cupboard',1.67,2.50,.24,Z,STL,pi),R('closet','Boot and coat cupboard',2.62,A,.24,Z,PIN,pi),
 R('porch','Porch',-1.45,1.35,Z+.14,2.75,DEK,0,G,2.2)],
 win=[(0,1,-.34,.34,1.18,1.80,1),(0,0,-3.05,-2.45,1.22,1.80,1),(0,2,-3.05,-2.45,1.22,1.80,1),(0,0,-.02,.72,1.22,1.80,1),(0,2,-1.75,-.90,1.05,1.80,1),(1,0,1.82,2.32,1.36,1.80,1),(3,2,2.78,3.30,1.22,1.80,1)],
 doors=[(0,4,-.42,.44,1.99),(0,1,-.76,-.04,1.98),(0,2,.32,1.10,1.88),(1,3,2.70,3.42,1.98)],
 out={4:(0,)},bare=[],sky=[],stairs=[],vault={0:V,1:V,2:V,3:V})
XR,ZW=A+.14,Z+.14;BOT=-.20;EV=2.20;AR=.46;WR=ZW+.11;RE=XR+.16
def arch(ev=EV,r=AR,w=WR,n=11):return [(w*u,ev+r*(1-abs(u)**2.4)) for u in np.linspace(-1,1,n)]
hat=lambda z:EV+AR*(1-abs(z/WR)**2.4)
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;T=EV-.10
    for w,at in((2,ZW),(0,-ZW)):W(w,3,-XR,XR,BOT,-.04,at);W(w,0,-XR,XR,-.04,float(hat(ZW)),at)
    for w,at in((1,-XR),(3,XR)):
        W(w,3,-ZW,ZW,BOT,-.04,at);W(w,0,-ZW,ZW,-.04,T,at);t=float(hat(0));zs=np.linspace(-ZW,ZW,15);W(w,0,-ZW,ZW,T,t,at,[(0,t-T)]+[(z+ZW,t-float(hat(z))) for z in zs]+[(2*ZW,t-T)])
    P=arch()
    for (z0,y0),(z1,y1) in zip(P,P[1:]):
        if (z0+z1)/2<0:z0,y0,z1,y1=z1,y1,z0,y0
        L=np.hypot(z1-z0,y1-y0);q=np.sign(z1-z0);s.slope((-RE,y0,z0),(1,0,0),2*RE,(0,(y1-y0)/L,(z1-z0)/L),L,(0,abs(z1-z0),q*(y0-y1)+1e-6))
    s.PL.append((EXT,23,(-XR,BOT,ZW),(1,0,0),(0,0,-1),2*XR,2*ZW,(0,-1,0),COL[3],[]))
def wheel(t,x,z,q,r,y,sp=8):   # a cast iron wheel: a flat rim, spokes, a hub with a cap
    m=t.g(t.r,'black')
    def turn(P,n=28):
        P_,F,U=K.lathe(P,n);P_=np.array(P_);P_=np.stack([P_[:,0],-P_[:,2],P_[:,1]],1)*(1,1,q);F=np.array(F);F=F if q>0 else F[:,::-1];m.add('black',P_+np.array((x,y,z),float),F,U)
    turn([(r-.030,-.045),(r,-.045),(r,.045),(r-.030,.045),(r-.030,-.045)]);turn([(0,-.07),(.060,-.07),(.060,.055),(.042,.075),(0,.08)],14)
    for k in range(sp):
        a=2*pi*k/sp;t.B(r-.07,.040,.022,(x+np.cos(a)*(r+.02)/2,y+np.sin(a)*(r+.02)/2,z),'black',rz=a)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;BL='black'
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at)
        for q in(a-.03,b+.03):bar(w,q,(lo+hi)/2,at,.014,.06,hi-lo+.02,.036)
        bar(w,c,hi+.04,at,.018,W+.15,.08,.045);bar(w,c,lo-.025,at,.032,W+.16,.045,.085);bar(w,c,(lo+hi)/2,at,-.05,.022,hi-lo,.028)
    for w,a,b,lo,hi,at in doors:
        for q in(a-.04,b+.04):bar(w,q,(lo+hi)/2,at,.014,.08,hi-lo,.036)
        bar(w,(a+b)/2,hi+.045,at,.016,b-a+.18,.09,.045);bar(w,(a+b)/2,-.020,at,-.07,b-a+.02,.05,.17,'cedar')
    # frame: a sill all round, corner boards, a board under the roof
    for w,at in((2,ZW),(0,-ZW)):bar(w,0,-.09,at,.022,2*XR+.05,.17,.06);bar(w,0,EV-.055,at,.014,2*XR+.04,.10,.035)
    for w,at in((1,-XR),(3,XR)):bar(w,0,-.09,at,.022,2*ZW+.05,.17,.06)
    for x in(-XR,XR):
        for z in(-ZW,ZW):sx=1 if x>0 else -1;sz=1 if z>0 else -1;B(.085,EV+.04,.085,(x-sx*.024,EV/2-.03,z-sz*.024))
    P=arch()
    for x,q in((-RE,-1),(RE,1)):
        for (z0,y0),(z1,y1) in zip(P,P[1:]):B(.035,.10,np.hypot(z1-z0,y1-y0)+.010,(x+q*.012,(y0+y1)/2-.036,(z0+z1)/2),rx=-np.arctan2(y1-y0,z1-z0))
    for q in(-1,1):B(2*RE,.05,.035,(0,EV-.022,q*(WR+.010)))
    for x in np.arange(-RE+.09,RE,.152):   # the waves of the iron sheets
        for (z0,y0),(z1,y1) in zip(P,P[1:]):B(.050,.020,np.hypot(z1-z0,y1-y0)+.004,(x,(y0+y1)/2+.006,(z0+z1)/2),'steel',rx=-np.arctan2(y1-y0,z1-z0))
    # the stove pipe with a little hat
    y=float(hat(-.80));t.lathe([(0,-.08),(.13,-.08),(.13,.02),(.070,.06),(.070,.56),(.095,.56),(.095,.60),(.16,.62),(.02,.73),(0,.73)],(-1.30,y,-.80),14,BL)
    # axles, springs' blocks and wheels; the front pair stands on a turntable with a drawbar
    for x in(-1.2,1.2):B(2*XR-.5,.13,.10,(0,BOT-.065,x*.55),'cedar') if x>0 or True else None
    for x,r in((-2.55,.33),(2.55,.36)):
        yw=GY+r;B(.12,.12,2.18,(x,yw,0),BL);B(.16,BOT-.13-yw,.16,(x,(BOT-.13+yw)/2,-.66),'cedar');B(.16,BOT-.13-yw,.16,(x,(BOT-.13+yw)/2,.66),'cedar');B(.30,.06,1.6,(x,BOT-.16,0),BL)
        for q in(-1,1):wheel(t,x,q*1.10,q,r,yw)
    for q in(-1,1):   # the drawbar, in the shape of an A
        a,b=np.array((-2.55,q*.42)),np.array((-4.55,q*.05));d=b-a;L=np.hypot(*d);B(L,.08,.08,((a[0]+b[0])/2,GY+.36,(a[1]+b[1])/2),BL,ry=-np.arctan2(d[1],d[0]))
    B(.30,.05,.12,(-4.66,GY+.36,0),BL);t.lathe([(0,0),(.05,0),(.05,.34),(0,.34)],(-4.30,GY,0),8,'steel')
    from boatkit import belly;belly(t,B,[('gas',.60,.70),('water',1.45,.80)],BOT,-.98,-.42,-1,GY)
    # a lamp beside the door
    B(.11,.17,.10,(.66,1.72,ZW+.075),BL);B(.074,.10,.008,(.66,1.72,ZW+.128),'lampg');[B(.008,.10,.066,(.66+q*.058,1.72,ZW+.075),'lampg') for q in(-1,1)];t.lathe([(0,0),(.085,0),(.03,.06),(0,.07)],(.66,1.805,ZW+.075),4,BL)
    # the porch: planks, a skirt, rails and steps
    x0,x1,z0,z1=-1.45,1.35,ZW,2.75;c='cedar'
    B(x1-x0+.10,.14,.045,((x0+x1)/2,-.075,z1+.02),c);[B(.045,.14,z1-z0,(x,-.075,(z0+z1)/2),c) for x in(x0-.02,x1+.02)]
    n=10;w_=(z1-z0)/n
    for i in range(n):B(x1-x0,.034,w_-.008,((x0+x1)/2,-.019,z0+w_*(i+.5)),c)
    B(x1-x0,.02,z1-z0,((x0+x1)/2,-.048,(z0+z1)/2),BL)
    for x in(x0+.06,x1-.06):B(.10,-GY-.05,.10,(x,GY/2-.02,z1-.06),c)
    t.skirt(x0,x1,True,z1,1,c);t.skirt(z0,z1,False,x0,-1,c);t.skirt(z0,z1,False,x1,1,c)
    rail_(B,x0+.05,-.62,True,z1-.06,col=c);rail_(B,.64,x1-.05,True,z1-.06,col=c);rail_(B,z0+.06,z1-.10,False,x0+.05,col=c);rail_(B,z0+.06,z1-.10,False,x1-.05,col=c);t.steps(-.56,.58,z1,1,4,c);[srail_(B,x,z1-.06,1,GY,1.17,col=c) for x in(-.63,.65)]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    PN='oak#c49a68';I={q[0]:i for i,q in enumerate(RMS)}
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.09,.016,(x+p)/2,.045,.007)
                x=k
    # bent ribs across the ceiling, with a slim batten along each break
    y=lambda z:min(b*z+c for _,b,c in V['p']);Q=[-Z+.004,-.85,-.35,.35,.85,Z-.004]
    def rib(nm,x,a,b,w=.05):
        m=g((I[nm],4),PN);zs=[a]+[z for z in Q if a<z<b]+[b]
        for u,v in zip(zs,zs[1:]):
            L=np.hypot(v-u,y(v)-y(u))+.012;an=np.arctan2(y(v)-y(u),v-u);vic.bx(m,PN,w,.040,L,(x,(y(u)+y(v))/2-.021,(u+v)/2),rx=-an,r=.005)
    for x in(-2.75,-2.0,-1.0,-.25,.55,1.2):rib('living',x,-Z+.004,Z-.004)
    rib('bath',2.55,-Z+.004,.116)
    for nm,x0,x1,zz in(('living',-A,1.55,(-Z,Z)),('bath',1.67,A,(-Z,)),('closet',2.59,A,(Z,))):
        for z in zz:vic.bx(g((I[nm],4),PN),PN,x1-x0,.07,.020,((x0+x1)/2,2.06,z-np.sign(z)*.011),r=.004)
REG=dict(n='Shepherd’s hut',model='Shepherd’s hut on wheels',style='Shepherd’s hut',look=2,after='cabo',heat="one(None)",tp="[('bt_hold',None)]",ent=['porch',0,2.3,0],
 note='In lambing season a shepherd had to be near the flock day and night. So the farm had a hut on iron wheels, and horses pulled it from field to field. Inside were a small stove, a bunk and little else. A window on each side let the shepherd keep an eye on the sheep.',
 hs=dict(sky='sky2',yr=1890,sz='Small',r0=0,d='A little round-topped hut of corrugated iron on cast iron wheels, towed into a meadow. Behind the stable door: a bunk from wall to wall, an iron stove, a deep sink and a washroom. Outside, a cedar tub, a campfire and a dry stone wall.'),
 lot="""n='Shepherd’s hut',D=14.8,gy=.96,dx=5.0,px=.01,front=(.01,4.9),drive=(6.0,2.0),ground='lawn',yard='sheph',lab=6.6,letter='black',
  body=[(-3.64,3.64,-1.36,1.36)],flat=[(-1.45,1.35,1.34,2.75)],step=[(-.56,.58,2.75,3.95,-.02,-.96)],
  low=[(-1.46,-.60,2.63,2.75,0,1.0),(.62,1.36,2.63,2.75,0,1.0),(-1.46,-1.34,1.40,2.70,0,1.0),(1.24,1.36,1.40,2.70,0,1.0),(-4.8,-3.64,-.30,.30,-.96,-.3)],
  path=[(.01,5.6),(.01,3.4)],back=[],wstep=[(-.66,.68,2.75,4.05)],edge=[(-3.7,3.7,-1.4,1.4),(-1.5,1.4,1.3,2.8)],
  lamps=[(.66,1.62,1.75,.6)],park=[('car_pickup',5.0,6.8,'#7a8a6a',0,.0)]""",
 yard="")
