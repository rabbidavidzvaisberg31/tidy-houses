"""A one-room cabin in the woods, 1845: shingled all over, a door in the gable end, a big window on each side, a brick chimney; behind it a low lean-to. Our own design, about the size a famous Concord writer built for himself."""
import numpy as np,make as K,vic
from math import pi
from ext import *
PIN=(.62,.47,.31);GRV=(.50,.45,.38);G=0;EXT=4;WOOD='pine';GY=-.30
R=lambda i,n,x0,x1,z0,z1,fc,yaw,h=2.44:(i,n,x0,x1,z0,z1,fc,yaw,G,h)
XW,ZB,ZF,ZL=1.70,-1.35,3.65,-3.75
PLAN=dict(H=2.44,tx=.06,u0=.73,hdri='je_gray_park',style='wald',rail='pine',ground=1,gy=GY,lot=[0,0,3.2,5.6],path=[0,0,6.0],foot=[0,0,2.4,4.4],rooms=[
 R('main','The one room',-XW,XW,ZB,ZF,PIN,.35),R('bath','Wash room',-XW,-.30,ZL,ZB-.12,PIN,.3,2.06),R('closet','Closet',-.18,XW,-2.42,ZB-.12,PIN,0,2.06),R('mech','Wood and water room',-.18,XW,ZL,-2.54,PIN,-.3,2.06),
 R('stoop','Front step',-.95,.95,ZF+.14,4.75,GRV,.1,2.4),R('back','Side step',XW+.14,2.75,ZL,-2.54,GRV,.1,2.0)],
 win=[(0,1,.75,1.75,.80,2.06,2),(0,3,.75,1.75,.80,2.06,2),(1,1,-3.1,-2.55,1.25,1.80,1),(3,0,.45,1.05,1.25,1.80,1)],
 doors=[(0,4,-.45,.45,2.05),(0,1,-1.62,-.88,1.96),(0,2,.88,1.62,1.96),(2,3,.20,.92,1.94),(3,5,-3.45,-2.72,1.94)],
 out={4:(5,),5:(5,)},bare=[],sky=[],stairs=[])
X=XW+.14;Z0,Z1,ZE=ZB-.14,ZF+.14,ZL-.14;EV=2.66;SL=.92;RY=EV+X*SL;LE=2.20;LT=2.66
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((1,Z0,Z1,-X),(3,Z0,Z1,X),(2,-X,X,Z1),(0,-X,X,Z0)):
        if w:W(w,3,a,b,GY,-.03,at)
        W(w,1,a,b,-.03 if w else LT-.5,EV,at)
    s.gable_z(-X,X,Z0,Z1,EV,SL,.20,.24)
    for w,a,b,at in((0,-X,X,ZE),(1,ZE,Z0,-X),(3,ZE,Z0,X)):W(w,3,a,b,GY,-.03,at);W(w,1,a,b,-.03,LE,at)
    for w,at in((1,-X),(3,X)):W(w,1,ZE,Z0,LE,LT,at,[(0,LT-LE),(Z0-ZE,LT-LE),(Z0-ZE,0)])
    d=(LT-LE)/(Z0-ZE);l=Z0-ZE+.22;s.slope((-X-.14,LT+.02,Z0),(1,0,0),2*X+.28,(0,-d,-1),l*np.hypot(1,d),(0,1,-d))
    zc=ZB+.10
    for w,a,b,at in((0,-.33,.33,zc-.25),(2,-.33,.33,zc+.25),(1,zc-.25,zc+.25,-.33),(3,zc-.25,zc+.25,.33)):W(w,0,a,b,LT-.1,RY+.78,at)
    for w,a,b,at in((2,-.95,.95,4.75),(1,Z1,4.75,-.95),(3,Z1,4.75,.95)):W(w,3,a,b,GY,-.03,at)
    for w,a,b,at in((3,ZL,-2.54,2.75),(0,X,2.75,ZL),(2,X,2.75,-2.54)):W(w,3,a,b,GY,-.03,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;H=hi-lo;t.sash(glass,w,a,b,lo,hi,at);nx=4 if W>.8 else 2
        for q in(a-.045,b+.045):bar(w,q,(lo+hi)/2,at,.015,.09,H+.02,.04,'pine')
        bar(w,c,hi+.055,at,.018,W+.22,.11,.05,'pine');bar(w,c,lo-.035,at,.035,W+.22,.05,.10,'pine')
        for i in range(1,nx):bar(w,a+W*i/nx,(lo+hi)/2,at,-.066,.020,H,.030,'pine')
        for v in((.25,.5,.75) if W>.8 else (.5,)):bar(w,c,lo+H*v,at,-.066,W,.045 if v==.5 else .020,.032,'pine')
    for w,a,b,lo,hi,at in doors:
        for q in(a-.05,b+.05):bar(w,q,(lo+hi)/2,at,.015,.10,hi-lo,.04,'pine')
        bar(w,(a+b)/2,hi+.06,at,.018,b-a+.24,.12,.05,'pine');bar(w,(a+b)/2,-.021,at,-.07,b-a+.02,.05,.17,'pine')
    for x in(-X,X):   # corner boards
        for z in(Z1,ZE):
            h=EV if z==Z1 else LE;sx=1 if x>0 else -1;sz=1 if z>0 else -1;B(.10,h+.04,.025,(x-sx*.045,h/2-.03,z+sz*.012),'pine');B(.025,h+.04,.10,(x+sx*.012,h/2-.03,z-sz*.045),'pine')
        B(.03,.12,Z1-Z0+.46,(x+(1 if x>0 else -1)*.19,EV-.20*SL-.05,(Z0+Z1)/2),'pine')
    for z,q in((Z1+.23,1),(Z0-.23,-1)):t.rake(0,X+.20,RY,SL,z,.13,.035)
    B(2*X+.28,.09,.03,(0,LE-.02,ZE-.21),'pine')
    # the chimney: bricks, one course wider near the top
    C_=(0,ZB+.10);B(.72,.05,.56,(0,RY+.80,C_[1]),'stonef');B(.40,.03,.26,(0,RY+.835,C_[1]),'black')
    # split stone steps at the door, one at the side
    t.steps(-.62,.62,4.75,1,1,'stonef')
    B(.04,.62,.02,(0,0,0),'pine') if 0 else None
    for y in np.arange(EV+.30,RY-.55,.42):pass
    # a small window high in the gable, boards behind it
    for z,q in((Z1,1),):
        B(.52,.50,.03,(0,EV+.62,z+q*.018),'pine');B(.40,.38,.02,(0,EV+.62,z+q*.032),'black');B(.022,.38,.012,(0,EV+.62,z+q*.046),'pine');B(.40,.022,.012,(0,EV+.62,z+q*.046),'pine')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.10,.018,(x+p)/2,.05,.009)
                x=k
    x0,x1,z0,z1=RMS[0][2:6];m=g((0,4),'pine')   # hewn beams across the room
    for i in range(5):vic.bx(m,'pine',x1-x0,.13,.12,(0,HH[0]-.065,z0+.95+(z1-z0-1.35)*i/4))
REG=dict(n='Cabin in the woods',model='Cabin in the woods',style='Cabin',look=2,after='tiny',heat="one(('wd_hrt',None))",tp="[('bt_wood',None)]",ent=['main',0,2.9,0],
 note='In 1845 the writer Henry David Thoreau built himself a cabin about this size, ten feet by fifteen, near Walden Pond in Massachusetts. He used boards from an old shanty, and he counted every cent: 28 dollars, 12 and a half cents.',
 hs=dict(sky='sky2',yr=1845,sz='Tiny',d='One room, one bed, one table, one desk, three chairs and a brick fireplace. Shingled walls, a pond, a bean field, tall pines. Behind the chimney, a wash room, a closet and dry firewood.'),
 lot="""n='Cabin in the woods',D=17.4,gy=.30,dx=8.2,px=0,front=(0,5.3),drive=(-1.6,1.4),ground='lawn',yard='wald',lab=6.6,letter='bark',
  body=[(-1.84,1.84,-3.89,3.79)],flat=[(-.95,.95,3.75,4.75),(1.8,2.75,-3.75,-2.54)],step=[(-.62,.62,4.72,5.05,-.02,-.30),(2.72,3.1,-3.6,-2.7,-.3,-.02)],low=[],
  path=[(0,5.6),(0,4.2)],back=[(3.9,-3.14),(2.4,-3.14),(1.2,-3.14)],wstep=[(-.8,.8,4.7,5.15),(2.6,3.2,-3.7,-2.6)],edge=[(-1.84,1.84,-3.89,3.79),(-.95,.95,3.75,4.77),(1.8,2.77,-3.77,-2.52)],
  lamps=[(.75,3.95,1.75,.5)],park=[('car_pickup',8.2,.6,'#5a6b52',pi*0,.0)]""",
 yard="('wd_bea',-6.6,4.2,0),('wd_bea',-6.6,2.8,0),('wd_bea',-6.6,1.4,0),('wd_bea',-6.6,.0,0),('firwd',-2.25,-1.6,-P/2),('firwd',-2.25,.2,-P/2),('lo_bnc',-1.6,4.35,0),('gr_lad',-4.2,-9.0,-2.7),('canoe',-6.2,-7.6,1.2),('barro',-4.6,5.4,.7),('shovl',-2.0,2.9,-P/2),('hammk',3.6,-8.8,.4)")
