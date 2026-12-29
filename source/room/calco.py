"""An ultra-modern house of glass and concrete on the California coast: a concrete frame floating over a glass ground floor, a cedar screen, a long pool toward the sea. Our own design."""
import numpy as np,make as K,vic
from math import pi
from ext import *
import spiral
PIN=(.60,.50,.38);CON=(.60,.60,.58);TIL=(.66,.65,.62);G=0;EXT=14;WOOD='white';U=3.4;H1,H2=3.0,2.7;GY=-.30
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-8.0,8.0,-4.0,4.0;L_,R_=-1.62,1.62;S0=.44
PLAN=dict(H=H1,tx=.05,u0=.73,hdri='je_gray_park',style='calco',rail='black',midrail=False,ground=1,gy=GY,lot=[.2,-1.0,11,9],path=[0,0,8.6],foot=[0,0,8.6,6],rooms=[
 R('hall','Entry hall',-1.5,1.5,C,D,CON,0),R('living','Living room',A,L_,C,D,CON,.6),R('kitchen','Kitchen and dining room',R_,B_,C,.94,CON,-.6),R('wc','Guest bathroom',R_,2.9,1.06,D,TIL,.2),R('office','Office',3.02,5.6,1.06,D,PIN,-.4),R('mud','Laundry and mudroom',5.72,B_,1.06,D,TIL,-.3),
 R('landing','Upstairs hall',-1.5,1.5,C,D,PIN,0,U,H2),R('main','Main bedroom',A,L_,C,.4,PIN,.6,U,H2),R('closet1','Dressing room',A,-4.9,.52,D,PIN,.4,U,H2),R('mbath','Main bathroom',-4.78,L_,.52,D,TIL,.4,U,H2),
 R('two','Second bedroom',R_,B_,C,-.6,PIN,-.6,U,H2),R('closet2','Second bedroom closet',R_,3.3,-.48,.9,PIN,-.3,U,H2),R('closet3','Third bedroom closet',3.42,5.0,-.48,.9,PIN,-.3,U,H2),R('bathu','Shared bathroom',5.12,B_,-.48,.9,TIL,-.4,U,H2),
 R('porch','Front terrace',-1.8,5.6,4.14,6.2,CON,.1,G,2.9),R('terrace','Pool terrace',A,B_,-8.6,-4.14,CON,pi,G,2.9),R('balc','Sea balcony',A,B_,-5.9,-4.14,CON,pi,U,2.6),R('stoop','Side step',8.14,9.3,1.0,2.4,CON,-pi/2,G,2.6),R('three','Third bedroom',R_,B_,1.02,D,PIN,-.6,U,H2)],
 win=[(1,0,-7.9,-5.7,.04,2.9,1),(1,0,-3.4,-1.75,.04,2.9,1),(1,1,-3.88,-.7,.04,2.9,1),(1,2,-7.4,-2.4,2.1,2.75,1),(0,0,-1.4,1.4,.04,2.9,1),(2,0,1.75,3.5,.04,2.9,1),(2,0,5.9,7.9,.04,2.9,1),(0,2,.42,1.4,.04,2.9,1),(3,2,1.95,2.6,1.9,2.7,1),(4,2,3.15,5.45,.04,2.9,1),(5,2,5.95,6.6,1.9,2.7,1)]
  +[(7,0,-7.9,-5.4,.04,2.6,1),(7,0,-3.2,-1.75,.04,2.6,1),(7,1,-3.88,-1.8,.04,2.6,1),(6,0,-1.4,.35,.04,2.6,1),(6,2,-1.4,1.4,.04,2.6,1),(9,2,-4.5,-1.9,1.0,2.5,1),(10,0,1.75,3.4,.04,2.6,1),(10,0,5.6,7.9,.04,2.6,1),(10,3,-3.88,-2.2,.04,2.6,1),(18,2,1.75,7.9,.45,2.6,1),(18,3,2.4,3.88,.45,2.6,1),(13,3,-.2,.6,1.3,2.3,1)],
 doors=[(0,1,-3.6,-1.0,2.6),(0,1,2.3,3.6,2.6) if 0 else (0,2,-3.6,-2.3,2.6),(0,3,2.7,3.5,2.15),(2,4,3.6,4.5,2.15),(2,5,6.0,6.8,2.15),(1,15,-5.6,-3.5,2.7),(2,15,3.6,5.8,2.7),(0,14,-.95,.15,2.6),(5,17,1.35,2.2,2.2),
  (6,7,-3.6,-2.7,2.2),(7,8,-7.0,-6.1,2.2),(7,9,-3.6,-2.7,2.2),(6,10,-3.6,-2.7,2.2),(10,11,2.0,2.85,2.15),(10,13,6.0,6.85,2.15),(18,13,6.0,6.85,2.15),(18,12,3.75,4.6,2.15),(6,18,2.7,3.6,2.2),(7,16,-5.3,-3.3,2.5),(10,16,3.5,5.5,2.5),(6,16,.45,1.4,2.4)],
 out={14:(5,),15:(5,),16:(5,),17:(5,)},bare=[],sky=[],stairs=[dict(a=0,b=6,x0=S0,x1=1.5,z0=-2.2,z1=2.2,ax=1,s=-1,n=17,well=[S0,1.5,-2.2,1.75],iron=1,rail=1,mt='black',frame='black',glass=1)])
import base as Bs
Bs.cellar(PLAN,[('base','Movie room and wine cellar',1.62,8.0,-4.0,4.0,Bs.CO,-.5,'fin'),('mech','Machine room',-4.4,1.5,-3.0,1.2,Bs.CO,.5,'plain')],[(0,1,-1.2,-.3,2.05)],spiral.plan(0,5,7.02,3.08,.80,300,s=1,sw=300.,n=14,frame='black',mt='black'))
XA=8.14;ZB,ZF=-4.14,4.14;TOP=6.18;RF=6.60;S1=U-.38
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((0,-XA,XA,ZB),(1,ZB,ZF,-XA),(3,ZB,ZF,XA),(2,-XA,XA,ZF)):W(w,3,a,b,GY,-.02,at)
    for w,a,b,at,m in((0,-XA,XA,ZB,0),(1,ZB,ZF,-XA,0),(3,ZB,ZF,XA,0),(2,-XA,-1.62,ZF,0),(2,-1.62,1.62,ZF,1),(2,1.62,XA,ZF,0)):W(w,m,a,b,-.02,S1+.1,at)
    for w,a,b,at,m in((0,-XA,XA,ZB,1),(1,ZB,ZF,-XA,1),(3,ZB,ZF,XA,1),(2,-XA,XA,ZF,1)):W(w,m,a,b,S1+.1,TOP+.1,at)
    s.slope((-8.75,RF+.006,-6.35),(1,0,0),17.5,(0,0,1),12.45,(0,1,0))
    for w,a,b,at in((2,-1.8,5.6,6.2),(1,ZF,6.2,-1.8),(3,ZF,6.2,5.6),(0,-XA+.14,XA-.14,-8.6),(1,-8.6,ZB,-XA+.14),(3,-8.6,ZB,XA-.14),(2,8.14,9.3,2.4),(3,1.0,2.4,9.3),(0,8.14,9.3,1.0)):W(w,3,a,b,GY,-.03,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    for w,a,b,lo,hi,at in wins:   # wide sheets of glass in thin black frames
        W_=b-a;H_=hi-lo;c=(a+b)/2;m=(lo+hi)/2;glass.append((w,a,b,lo,hi,at-(.09 if w>1 else -.09)));o=-.075
        for q in(a+.02,b-.02):bar(w,q,m,at,o,.04,H_,.05,'black')
        for y in(lo+.02,hi-.02):bar(w,c,y,at,o,W_,.04,.05,'black')
        n=max(1,round(W_/1.5))
        for i in range(1,n):bar(w,a+W_*i/n,m,at,o,.030,H_-.04,.045,'black')
        bar(w,c,lo-.02,at,.0,W_+.02,.035,.07,'black')
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.02,at,-.07,b-a+.02,.045,.17,'conc')
        for u in(a-.018,b+.018):bar(w,u,(lo+hi)/2,at,-.02,.036,hi-lo,.08,'black')
        bar(w,c,hi+.018,at,-.02,b-a+.07,.036,.08,'black')
    # the floating frame: a floor slab, a roof slab, a fin at each end; the front of the rooms stands back inside it
    m_='ext';B(17.4,.40,1.75,(0,U-.20,ZF+.875),m_);B(17.4,.40,1.95,(0,U-.215,ZB-.975),m_);[B(.60-.14+.01,.40,ZF-ZB,(q*(XA+.235),U-.20,0),m_) for q in(-1,1)]
    B(17.5,.40,12.45,(0,RF-.20,-.125),m_)
    for q in(-1,1):B(.28,RF-.40-U,1.75,(q*8.56,(U+RF-.40)/2,ZF+.875),m_);B(.28,RF-.40-U,.30,(q*8.56,(U+RF-.40)/2,-5.95),m_)
    for y in(U-.40-.004,RF-.40-.004):B(17.2,.012,1.6,(0,y,ZF+.86),'cedar')   # cedar under the overhangs
    B(17.2,.012,1.8,(0,RF-.404,ZB-.95),'cedar');B(17.2,.012,1.8,(0,U-.42,ZB-.95),'cedar')
    for i in range(33):B(.045,RF-.42-U,.16,(-8.30+.205*i,(U+RF-.40)/2,5.72),'cedar')   # a screen of cedar slats in front of the dressing room and bath
    for y in(U+.04,RF-.45):B(6.75,.05,.05,(-5.02,y,5.62),'black')
    for x in(-7.0,7.0):B(.34,U-.40+.02,.34,(x,(U-.40)/2-.02,ZF+1.45),m_) if 0 else None
    # one long wall of concrete with the marks of its boards runs out toward the street and holds the frame up
    B(.30,U-.38-GY,2.2,(-1.98,(U-.40+GY)/2,ZF+1.12),m_);[B(.012,.012,2.2,(-1.98+q*.153,y,ZF+1.12),'steel') for q in(-1,1) for y in(.55,1.25,1.95,2.65)]
    for q in(-1,1):B(.10,U-.40,.10,(q*7.9,(U-.42)/2,-5.80),'black')
    # glass rails: on the balcony, and in front of the tall windows at the front
    def grail(x0,x1,z,w):
        n=max(1,round((x1-x0)/1.6));l=(x1-x0)/n
        for i in range(n):a,b=x0+l*i+.03,x0+l*(i+1)-.03;glass.append((w,a,b,U+.06,U+1.02,z))
        B(x1-x0,.035,.05,((x0+x1)/2,U+1.05,z),'black');B(x1-x0,.07,.07,((x0+x1)/2,U+.035,z),'black');[B(.03,1.0,.03,(x0+l*i,U+.52,z),'black') for i in range(n+1)]
    grail(-8.4,8.4,-5.98,0);grail(-1.5,8.4,5.62,2)
    for q in(-1,1):
        x=q*8.38;n=1;glass.append((3 if q>0 else 1,-5.85,ZB-.05,U+.06,U+1.02,x));B(.05,.035,1.8,(x,U+1.05,-5.05),'black');B(.07,.07,1.8,(x,U+.035,-5.05),'black');[B(.03,1.0,.03,(x,U+.52,z),'black') for z in(-5.0,-4.18)]
    t.steps(-1.0,1.6,6.2,1,1,'conc');t.steps(-4.0,4.0,-8.6,-1,1,'conc');t.steps(8.3,9.2,2.4,1,1,'conc')
    B(1.3,.10,1.5,(8.75,2.52,1.70),'black')
    [B(.05,.05,.05,(x,U-.44,5.2),'lampg') for x in(-5.5,-3.6,-.4,2.4,4.6,6.8)];[B(.07,.03,.07,(x,U-.44,-5.2),'lampg') for x in(-6,-3,0,3,6)]
    B(1.5,.75,1.1,(5.6,RF+.38,-1.2),'steel');[B(1.62,.04,.98,(x,RF+.32,z),'black',rx=.22) for x in(-6.2,-4.5,-2.8,-1.1) for z in(-2.6,-1.2,.2)]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):   # no moldings: a thin black line of shadow where the wall meets the floor
        if r in OUT or Y0[r]<-1:continue
        x0,x1,z0,z1=q[2:6]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1);hs=[(a,b_) for q0,k,a,b_,lo_,t_,n in PLAN['win'] if (q0,k)==(r,w) and lo_<.2]
            for p,k in sorted(cuts.get((r,w),[])+hs)+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.05,.010,(x+p)/2,.025,.005)
                x=max(x,k)
REG=dict(n='Glass and concrete house',model='Glass and concrete house',style='California modern',look=2,after='bauh',heat="one(('regis',None))",tp="[('bt_porc','#e8e8e4')]",ent=['porch',-.4,5.5,0],
 note='The upper floor sits inside one big frame of concrete that reaches out past the walls. It shades the glass below in summer and lets the lower winter sun come in. The cedar slats give the bath and dressing room privacy without closing them off.',
 hs=dict(sky='sky2',yr=2020,sz='Extra large',d='A concrete frame floats over a ground floor of glass. Living room and kitchen open to a long pool, a balcony with glass rails looks out to sea, and below are a movie room, a wine cellar and the machine room.'),
 lot="""n='Glass and concrete house',D=17.4,gy=.30,dx=11.3,px=.3,front=(.3,6.7),drive=(-1.5,1.4),ground='lawn',yard='calco',lab=9.2,letter='mblack',
  body=[(-8.14,8.14,-4.14,4.14),(-2.13,-1.83,4.1,6.36)],flat=[(-1.8,5.6,4.1,6.2),(-8.0,8.0,-8.6,-4.1),(8.14,9.3,1.0,2.4)],step=[(-1.0,1.6,6.17,6.56,-.02,-.30),(-4.0,4.0,-8.96,-8.57,-.30,-.02),(8.3,9.2,2.37,2.76,-.02,-.30)],
  low=[],path=[(.3,6.4),(-.4,5.0)],back=[(0,-9.4),(0,-8.4),(0,-6.0)],wstep=[(-1.1,1.7,6.1,6.6),(-4.1,4.1,-9.0,-8.5),(8.2,9.3,2.3,2.8)],edge=[(-8.16,8.16,-4.16,4.16),(-1.84,5.64,4.1,6.24),(-8.04,8.04,-8.64,-4.1),(8.1,9.34,.96,2.44)],
  lamps=[(-.4,5.2,2.8,.7),(0,-5.4,2.8,.7)],park=[('car_esedan',11.3,.6,'#e8e8e6',pi*0,.0)]""",
 yard="('pooll',-1.0,-12.6,0),('hottub',6.4,-12.2,0),('lounger',-5.0,-9.8,P) if 0 else ('gfirb',5.6,-7.2,0),('slounge',-7.2,-10.6,P/2) if 0 else ('gagav',-6.2,6.0,0),('gagav',-3.4,7.4,1.),('gbarr',-4.8,7.0,0),('gagav',7.2,6.2,2.),('gagav',9.6,-6.4,.7)")
