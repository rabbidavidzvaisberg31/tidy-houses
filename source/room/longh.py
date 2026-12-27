"""A longhouse in the way of the Haudenosaunee, the People of the Longhouse: bent poles, elm bark, two hearths down the middle and sleeping benches along the sides. Built today, with a bathroom, a small kitchen and a furnace tucked into the back end. Our own design after the common form of the building; no emblems or ceremonial things."""
import numpy as np,make as K,vic
from math import pi
from ext import *
EAR=(.42,.33,.24);PLK=(.46,.36,.25);G=0;GY=-.30;EXT=11;WOOD='pine'
A,B_=-3.2,3.2;ZB_,ZF_=-8.0,8.6;HH_=5.1
R=lambda i,n,x0,x1,z0,z1,fc,yaw,h=2.4:(i,n,x0,x1,z0,z1,fc,yaw,G,h)
PLAN=dict(H=2.4,tx=.085,u0=.73,hdri='je_gray_park',style='longh',rail='pine',ground=1,gy=GY,lot=[0,0,5.6,10.6],path=[0,0,9.6],foot=[0,.3,3.6,8.8],rooms=[
 R('entry','Front storeroom',A,B_,6.9,ZF_,PLK,0),R('first','First hearth',A,B_,1.6,6.78,PLK,0,HH_),R('second','Second hearth',A,B_,-3.7,1.48,PLK,0,HH_),
 R('back','Back passage',-.62,.62,ZB_,-3.82,PLK,0),R('bath','Bathroom',A,-.74,-6.2,-3.82,PLK,.5),R('closet','Closet',A,-.74,ZB_,-6.32,PLK,.5),R('kitchen','Kitchen',.74,B_,-6.2,-3.82,PLK,-.5),R('mech','Furnace and laundry room',.74,B_,ZB_,-6.32,PLK,-.5)],
 win=[(1,1,3.7,4.5,1.20,1.85,1),(1,3,3.7,4.5,1.20,1.85,1),(2,1,-1.6,-.8,1.20,1.85,1),(2,3,-1.6,-.8,1.20,1.85,1),(4,1,-5.4,-4.7,1.20,1.85,1),(6,3,-5.5,-4.6,1.20,1.85,1)],
 doors=[(0,1,-.6,.6,2.1),(1,2,-1.5,1.5,2.3),(2,3,-.5,.5,2.1),(3,4,-5.4,-4.55,2.05),(3,6,-5.4,-4.55,2.05),(3,5,-7.5,-6.7,2.05),(3,7,-7.5,-6.7,2.05),(0,8,-.55,.55,2.12),(3,9,-.45,.45,2.1)],
 out={8:(5,),9:(5,),10:(5,)},bare=[],sky=[],stairs=[],arch=(3.27,2.13,3.16))
PLAN['rooms']+=[R('porch','Front door yard',-1.5,1.5,ZF_+.14,ZF_+1.5,PLK,0),R('stoop','Back doorstep',-1.2,1.2,ZB_-1.3,ZB_-.14,PLK,pi),R('garden','Garden bench',-1,1,-10,-9.3,PLK,pi)];PLAN['rooms'].pop();PLAN['out']={8:(5,),9:(5,)};EXT=9
XW=3.34;ZB,ZF=ZB_-.14,ZF_+.14;YS=2.15;TOP=5.55
N_=12;CUR=[(XW*np.cos(t),YS+(TOP-YS)*np.sin(t)) for t in np.linspace(0,pi,N_+1)]   # the outside of the arch, right to left
INN=[(3.17*np.cos(t),2.10+(5.02-2.10)*np.sin(t)) for t in np.linspace(0,pi,N_+1)]
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT)
    s.box(-XW,XW,ZB,ZF,GY,YS)
    for (x0,y0),(x1,y1) in zip(CUR,CUR[1:]):   # the bark goes over in one long curve: strips, each a little steeper than the last
        d=np.hypot(x1-x0,y1-y0);n=((y0-y1)*-1,0,0);up=(abs(y1-y0),abs(x1-x0));sx=1 if (x0+x1)>0 else -1
        hi,lo=((x1,y1),(x0,y0)) if y1>y0 else ((x0,y0),(x1,y1));ex=.10/d if abs(lo[1]-YS)<.01 else 0;dx,dy=lo[0]-hi[0],lo[1]-hi[1]
        s.slope((hi[0],hi[1],ZB-.22),(0,0,1),ZF-ZB+.44,(dx,dy,0),d*(1+ex)+.01,(sx*up[0],up[1],0))
    P=[(x+XW,TOP-y) for x,y in CUR[::-1]]
    for w,at in((0,ZB),(2,ZF)):s.wall(w,0,-XW,XW,YS,TOP,at,[(0,TOP-YS),*[(min(max(a,0),2*XW),b) for a,b in P[1:-1]],(2*XW,TOP-YS)])
def pole(B,P,q,mat='bark',r=.05,**k):   # a bent pole: short round-looking pieces end to end, P in x,y at depth q
    for (x0,y0),(x1,y1) in zip(P,P[1:]):B(np.hypot(x1-x0,y1-y0)+.02,2*r,2*r,((x0+x1)/2,(y0+y1)/2,q),mat,rz=np.arctan2(y1-y0,x1-x0))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    out=lambda e:[((XW+e)*np.cos(a),YS+(TOP-YS+e)*np.sin(a)) for a in np.linspace(0,pi,N_+1)]
    for w,a,b,lo,hi,at in wins:   # small windows of today, framed with split poles, a bark flap propped open over each
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at)
        for q in(a-.04,b+.04):bar(w,q,(lo+hi)/2,at,.03,.08,hi-lo+.16,.07,'pine')
        for q in(lo-.04,hi+.04):bar(w,c,q,at,.03,W+.24,.08,.07,'pine')
        sx=1 if w==3 else -1;B(.03,.50,W+.2,(at+sx*.24,hi+.19,c),'barks',rz=sx*1.12);[B(.03,.42,.03,(at+sx*.22,hi-.12,q),'bark',rz=-sx*.9) for q in(a+.03,b-.03)]
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2
        for q in(a-.06,b+.06):bar(w,q,(lo+hi)/2,at,.05,.12,hi-lo+.02,.12,'bark')
        bar(w,c,hi+.07,at,.05,b-a+.34,.13,.13,'bark');bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17,'pine')
        e=1 if w==2 else -1;B(b-a+.9,.035,.95,(c,hi+.42,at+e*.42),'barks',rx=e*.30);[B(.05,.05,.95,(c+q*(b-a+.7)/2,hi+.33,at+e*.36),'bark',rx=e*(.30)) for q in(-1,1)]   # a bark hood over the door
    # outer poles that clamp the bark: arches, and long ones tied across them
    Z=np.linspace(ZB+.10,ZF-.10,12)
    for z in Z:
        P=[(XW+.05,GY)]+[(x,y) for x,y in out(.05)]+[(-XW-.05,GY)]
        if any(w in(1,3) and a-.12<z<b+.12 for w,a,b,lo,hi,at in wins):P=out(.05)
        pole(B,P,z,r=.032)
    for k in(1,2,3,5,7,9,10,11):x,y=out(.10)[k];B(.05,.05,ZF-ZB+.36,(x,y,(ZF+ZB)/2),'bark')
    for x in(-XW-.09,XW+.09):
        for y in(.42,YS-.10):B(.05,.05,ZF-ZB+.24,(x,y,(ZF+ZB)/2),'bark')
    for w,at in((0,ZB),(2,ZF)):   # the ends: upright poles and two ties
        for x in(-2.9,-2.15,-1.4,1.4,2.15,2.9,-.62,.62):y=YS+(TOP-YS)*np.sqrt(1-(x/XW)**2)-.04;lo=2.66 if abs(x)<1 else GY;bar(w,x,(lo+y)/2,at,.035,.06,y-lo,.06,'bark')
        for y in(2.78,3.9):hw=XW*np.sqrt(1-((y-YS)/(TOP-YS))**2);bar(w,0,y,at,.085,2*hw,.05,.05,'bark')
        P=out(.02);[bar(w,(p[0]+q[0])/2,(p[1]+q[1])/2,at,.10,np.hypot(q[0]-p[0],q[1]-p[1])+.03,.10,.08,'bark',rz=np.arctan2(q[1]-p[1],q[0]-p[0])) for p,q in zip(P,P[1:])]
    # smoke holes over the hearths, each with a bark lid held up on sticks
    for z in(4.2,-1.1):
        B(.95,.10,.95,(0,TOP+.05,z),'bark');B(.62,.03,.62,(0,TOP+.105,z),'black');B(1.25,.035,1.15,(.10,TOP+.42,z),'barks',rz=.22)
        for x in(-.42,.42):
            for q in(-.42,.42):B(.04,.40+x*.25,.04,(x,TOP+.24+x*.10,z+q),'bark')
    t.lathe([(0,0),(.08,0),(.08,.50),(.14,.52),(.14,.55),(0,.62)],(2.0,4.62,-7.2),12,'black')
    # low steps of split logs
    for z0,q in((ZF_+1.5,1),(ZB_-1.3,-1)):
        W=3.0 if q>0 else 2.4;t.steps(-.8,.8,z0,q,1,'pine')
        for i in range(int(W/.24)+1):pass
    for x0,x1,z0,z1 in((-1.5,1.5,ZF,ZF_+1.5),(-1.2,1.2,ZB_-1.3,ZB)):
        B(x1-x0+.04,-GY-.05,.05,((x0+x1)/2,(GY-.05)/2,z1 if z1>0 else z0),'pine');[B(.05,-GY-.05,z1-z0,(x,(GY-.05)/2,(z0+z1)/2),'pine') for x in(x0,x1)]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    m=g((1,4),'bark');m2=g((2,4),'bark')
    for r,z0,z1 in((1,1.54,6.84),(2,-3.76,1.54)):   # the underside of the bark, and the poles that carry it
        q=g((r,4),'barks');k=g((r,4),'bark')
        for (x0,y0),(x1,y1) in zip(INN,INN[1:]):vic.bx(q,'barks',np.hypot(x1-x0,y1-y0)+.03,.02,z1-z0,((x0+x1)/2,(y0+y1)/2+.01,(z0+z1)/2),rz=np.arctan2(y1-y0,x1-x0))
        J=lambda w,h,d,c,mat,**kw:vic.bx(k,'bark',w,h,d,c,**kw)
        for z in np.linspace(z0+.16,z1-.16,5):
            P=[(x*.985,y-.05) for x,y in INN];pole(J,[(3.13,0)]+P+[(-3.13,0)],z,r=.045)
            hw=3.1*np.sqrt(max(0,1-((3.35-2.10)/2.92)**2));J(2*hw,.085,.085,(0,3.35,z+.09),'bark')   # a tie across, where things hang to dry
        for i in(1,2,4,6,8,10,11):x,y=INN[i];J(.055,.055,z1-z0,(x*.955,y-.12,(z0+z1)/2),'bark')
        for s in(-1,1):J(.06,.06,z1-z0,(s*3.09,2.02,(z0+z1)/2),'bark')
    for w,r,z in((0,1,1.60),(2,2,1.48)):pass
REG=dict(n='Longhouse',model='Haudenosaunee longhouse',style='Longhouse',look=1,after='tiny',heat='rad()',tp="[('bt_wood',None)]",ent=['entry',0,8.0,0],
 note='The Haudenosaunee, a confederacy of nations around the lower Great Lakes, take their name from this building: it is often translated as People of the Longhouse. Related families, joined through their mothers, lived along the two sides and shared the fires down the middle.',
 hs=dict(sky='sky2',yr=1600,sz='Standard',d='A home of bent poles covered with elm bark, built today in the old Haudenosaunee way. Two families face each other across every fire, on wide benches with storage above, and corn hangs from the roof poles. This one is short; some were longer than 60 meters. A bathroom, small kitchen and furnace of today are tucked into the back.'),
 lot="""n='Longhouse',D=18.3,gy=.30,dx=6.4,px=0.0,front=(0.0,10.5),drive=(4.6,1.4),ground='longh',yard='longh',lab=9.6,letter='white',
  body=[(-3.4,3.4,-8.2,8.8)],flat=[(-1.5,1.5,8.7,10.1),(-1.2,1.2,-9.3,-8.1)],step=[(-.8,.8,10.1,10.7,-.02,-.30),(-.8,.8,-9.9,-9.3,-.30,-.02)],low=[],
  path=[(0.0,9.6),(0.0,7.9)],back=[(0,-11),(0,-9.6),(0,-7.6)],wstep=[(-.95,.95,10.05,10.8),(-.95,.95,-10.0,-9.25)],edge=[(-3.42,3.42,-8.22,8.82),(-1.55,1.55,8.7,10.15),(-1.25,1.25,-9.35,-8.1)],
  lamps=[],park=[('canoe',6.4,3.6,None,0,.0)]""",
 yard="('gmetr',3.45,-7.2,P/2),('binga',4.2,-8.6,P),('binre',5.0,-8.6,P),('lg_grd',-6.2,-3.5,.2),('lg_grd',-6.6,.5,-.3),('lg_grd',-6.0,4.2,.6),('lg_mor',-2.4,9.6,0),('lg_rck',4.6,.8,-1.2),('firwd',4.3,-4.5,P/2)")
