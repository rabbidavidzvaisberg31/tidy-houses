"""A mobile home of 1972: one long box that came on wheels, striped metal sides, a porch and a sunroom built on by its owners. Our own design."""
import numpy as np,make as K,vic
from math import pi
from ext import *
CAR=(.50,.42,.24);VIN=(.58,.52,.40);CON=(.52,.50,.46);DEK=(.47,.36,.26);G=0;GY=-.75;EXT=11;WOOD='oak'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=2.3:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-7.9,6.3;ZB_,ZF_=-2.1,2.1
PLAN=dict(H=2.3,tx=.05,u0=.73,hdri='je_gray_park',style='mobil',rail='oak',ground=1,gy=GY,lot=[-.6,-.9,9.4,6.8],path=[-3.0,0,5.6],foot=[-.8,-1.2,7.2,3.8],rooms=[
 R('living','Living room',A,-3.3,ZB_,ZF_,CAR,.5),R('kitchen','Kitchen',-3.18,.2,ZB_,ZF_,VIN,0),R('hall','Hall',.32,3.1,1.1,ZF_,CAR,pi/2),
 R('bath','Bathroom',.32,1.95,ZB_,.98,VIN,.3),R('mech','Furnace and laundry closet',2.07,3.1,ZB_,.98,VIN,.0),R('main','Bedroom',3.22,B_,-1.1,ZF_,CAR,-.5),R('closet','Closet',3.22,B_,ZB_,-1.22,CAR,0),
 R('sun','Sunroom',-3.0,1.6,-5.4,-2.22,CAR,.4,G,2.2),R('two','Small bedroom',1.72,4.6,-5.4,-2.22,CAR,-.4,G,2.2),
 R('porch','Front porch',-5.0,-1.0,2.24,4.4,DEK,.1,G,2.3),R('deck','Back deck',-6.6,-3.14,-5.2,-2.24,DEK,pi-.3,G,2.3),R('carport','Carport',6.6,9.7,-3.4,2.8,CON,.3,-.69,2.75)],
 win=[(0,2,-7.3,-5.5,.75,1.85,3),(0,1,-.9,.9,.75,1.85,3),(0,0,-7.4,-6.8,.95,1.75,1),(1,2,-1.35,-.65,1.12,1.85,1),(3,0,0,0,0,0,1),(2,2,1.0,1.8,1.05,1.85,1),(5,2,4.0,5.6,.95,1.85,2),(5,3,-.15,1.05,1.32,1.85,2),
  (7,0,-2.7,1.3,.75,1.85,4),(7,1,-3.3,-2.6,.75,1.85,1),(8,0,2.4,3.9,.85,1.85,2),(8,3,-4.4,-3.4,.95,1.85,1)],
 doors=[(0,1,-1.5,1.5,2.1),(1,2,1.18,2.0,2.05),(2,3,1.0,1.7,2.05),(2,4,2.24,2.94,2.05),(2,5,1.18,1.98,2.05),(5,6,4.4,5.2,2.05),(1,7,-1.6,-.8,2.05),(7,8,-4.0,-3.2,2.05),(0,9,-4.4,-3.5,2.08),(0,10,-4.9,-4.0,2.08)],
 out={9:(5,),10:(5,),11:(5,)},bare=[],sky=[],stairs=[])
PLAN['win']=[w for w in PLAN['win'] if w[3]>w[2]]
XL,XR,ZB,ZF=A-.14,B_+.14,ZB_-.14,ZF_+.14;EV=2.52;ZS=-5.54;XS0,XS1=-3.14,4.74;MT='alu'
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;b=-.06;BL=.98
    for w,p,q,at in((0,XL,XS0+.02,ZB),(0,XS1-.02,XR,ZB),(1,ZB,ZF,XL),(2,XL,XR,ZF),(3,ZB,ZF,XR)):W(w,3,p,q,GY,b,at);W(w,0,p,q,b,BL,at);W(w,1,p,q,BL,1.30,at);W(w,0,p,q,1.30,EV,at)
    W(0,0,XS0,XS1,2.36,EV,ZB)
    # a barely sloping metal roof
    cz=0;sl=.055;ry=EV+(ZF-0)*sl+.02
    for w,at in((1,XL),(3,XR)):W(w,0,ZB,ZF,EV,ry,at,[(0,ry-EV),(ZF-ZB,ry-EV),((ZF-ZB)/2,0)])
    for q in(1,-1):s.slope((XL-.10,ry,0),(1,0,0),XR-XL+.20,(0,-(ZF+.12)*sl,q*(ZF+.12)),(ZF+.12)*np.hypot(1,sl),(0,1,q*sl))
    # the addition behind: plywood and battens, a shed roof that starts under the eave
    for w,p,q,at in((0,XS0,XS1,ZS),(1,ZS,ZB,XS0),(3,ZS,ZB,XS1)):W(w,3,p,q,GY,b,at)
    e=2.28;W(0,0,XS0,XS1,b,e,ZS);h=.18;l=ZB-ZS
    for w,at in((1,XS0),(3,XS1)):W(w,0,ZS,ZB,b,e,at);W(w,0,ZS,ZB,e,e+h,at,[(0,h),(l,h),(l,0)])
    sh=h/l;s.slope((XS0-.2,e+h+.01,ZB+.0),(1,0,0),XS1-XS0+.4,(0,-sh,-1),(l+.3)*np.hypot(1,sh),(0,1,-sh))
def rail_(B,a,b,al,at,y0=0,col='white'):
    p=(lambda u,y:(u,y0+y,at)) if al else (lambda u,y:(at,y0+y,u));L=b-a;r=0 if al else pi/2;n=max(1,round(L/1.3))
    for i in range(n+1):B(.09,1.0,.09,p(a+L*i/n,.5),col)
    B(L+.09,.04,.13,p((a+b)/2,1.01),col,ry=r);B(L,.07,.035,p((a+b)/2,.12),col,ry=r)
    for u in np.arange(a+.10,b,.115):B(.032,.80,.032,p(u,.55),col)
def srail_(B,x,z0,q,y1,run,col='white'):   # the rail beside a short flight: from the edge at floor level down to the ground
    a=np.arctan(-y1/run);l=np.hypot(y1,run);B(.05,.06,l+.10,(x,.97+y1/2,z0+q*run/2),col,rx=q*a);B(.035,.05,l,(x,.16+y1/2,z0+q*run/2),col,rx=q*a)
    B(.09,1.06,.09,(x,y1+.50,z0+q*run),col)
    for i in range(1,int(run/.115)):u=i*.115;B(.03,.80,.03,(x,.56+y1*u/run,z0+q*u),col)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at);n=max(1,round(W/.8));low=at<-3 or (w in(1,3) and c<-2.3)
        for q in(a-.03,b+.03):bar(w,q,(lo+hi)/2,at,.012,.06,hi-lo+.12,.032,'alu')
        for q in(lo-.03,hi+.03):bar(w,c,q,at,.012,W+.12,.06,.032,'alu')
        for i in range(1,n):bar(w,a+W*i/n,(lo+hi)/2,at,-.066,.03,hi-lo,.03,'alu')
        if hi-lo>.9:bar(w,c,lo+(hi-lo)*.5,at,-.066,W,.022,.024,'alu')
    for w,a,b,lo,hi,at in doors:
        for q in(a-.05,b+.05):bar(w,q,(lo+hi)/2,at,.012,.10,hi-lo,.032)
        bar(w,(a+b)/2,hi+.05,at,.012,b-a+.20,.10,.032);bar(w,(a+b)/2,-.021,at,-.07,b-a+.02,.05,.17)
    # ribs pressed into the sides, the rolled edge of the roof, corner strips
    for w,p,q,at in((0,XL,XS0,ZB),(0,XS1,XR,ZB),(1,ZB,ZF,XL),(2,XL,XR,ZF),(3,ZB,ZF,XR)):
        for y in(.98,1.30):bar(w,(p+q)/2,y,at,.010,q-p+.03,.025,.020,'alu')
        if w in(1,2):bar(w,(p+q)/2,EV-.04,at,.03,q-p+.12,.10,.07,'alu')
    bar(0,(XL+XS0)/2,EV-.04,ZB,.03,XS0-XL+.06,.10,.07,'alu');bar(0,(XR+XS1)/2,EV-.04,ZB,.03,XR-XS1+.06,.10,.07,'alu');bar(3,0,EV-.04,XR,.03,ZF-ZB+.12,.10,.07,'alu')
    for x in(XL,XR):
        for z in(ZB,ZF):sx=1 if x>0 else -1;sz=1 if z>0 else -1;B(.05,EV,.05,(x-sx*.012,EV/2-.03,z-sz*.012),'alu')
    # battens on the addition, a fascia, stovepipe and vents
    for x in np.arange(XS0+.02,XS1+.05,.61):
        if all(not(a-.10<x<b+.10 and abs(at-ZS)<.1) for w,a,b,lo,hi,at in wins):B(.045,2.34,.02,(x,1.11,ZS-.010))
    for x in(XS0,XS1):
        for z in(ZS,):B(.09,2.36,.09,(x,1.12,z))
    B(XS1-XS0+.40,.14,.04,((XS0+XS1)/2,2.18,ZS-.29))
    for x in(XS0-.18,XS1+.18):l=ZB-ZS+.28;B(.04,.14,l,(x,2.31,(ZB+ZS-.28)/2),rx=-np.arctan(.18/3.3))
    t.lathe([(0,0),(.09,0),(.09,.42),(.16,.44),(.16,.47),(.03,.56),(0,.56)],(2.57,2.55,-1.7),14,'alu')
    for x in(-5.2,1.2):B(.36,.10,.36,(x,2.68,.5),'alu')
    # skirt: lattice-like panels under the box; a hitch still sticking out in front
    for q in(1,-1):B(1.2,.09,.09,(XL-.55,GY+.42,q*.38),'black',ry=q*.55)
    B(.20,.10,.14,(XL-1.12,GY+.42,0),'black');B(.07,.55,.07,(XL-.95,GY+.24,0),'black');B(.24,.03,.24,(XL-.95,GY+.02,0),'black')
    # the porch: deck, rail, two posts and a striped tin awning
    x0,x1,z1=-5.0,-1.0,4.4
    B(x1-x0+.10,.14,.045,((x0+x1)/2,-.075,z1+.02));[B(.045,.14,z1-ZF,(x,-.075,(ZF+z1)/2)) for x in(x0-.02,x1+.02)]
    t.skirt(x0,x1,True,z1,1);t.skirt(ZF,z1,False,x0,-1);t.skirt(ZF,z1,False,x1,1)
    rail_(B,x0+.05,-4.6,True,z1-.06);rail_(B,-3.4,x1-.05,True,z1-.06);rail_(B,ZF+.10,z1-.10,False,x0+.05);rail_(B,ZF+.10,z1-.10,False,x1-.05);t.steps(-4.52,-3.48,z1,1,4);[srail_(B,x,z1-.06,1,GY,1.18) for x in(-4.58,-3.42)]
    for x in(x0+.05,-3.4,x1-.05):B(.09,2.12,.09,(x,1.06,z1-.06))
    B(x1-x0+.1,.12,.08,((x0+x1)/2,2.16,z1-.06));n=16;w_=(x1-x0+.4)/n;a=np.arctan(.24/(z1+.2-ZF));L_=np.hypot(.24,z1+.2-ZF)
    for i in range(n):B(w_-.004,.022,L_,(x0-.2+w_*(i+.5),2.36,(ZF+z1+.2)/2),'white' if i%2 else 'trenc',rx=a);B(w_-.004,.13,.016,(x0-.2+w_*(i+.5),2.17,z1+.20),'white' if i%2 else 'trenc')
    # the deck behind
    x0,x1,z0=-6.6,XS0-.0,-5.2
    B(x1-x0+.05,.14,.045,((x0+x1)/2,-.075,z0-.02));B(.045,.14,ZB-z0,(x0-.02,-.075,(ZB+z0)/2));t.skirt(x0,x1,True,z0,-1);t.skirt(z0,ZB,False,x0,-1)
    rail_(B,x0+.05,-5.35,True,z0+.06);rail_(B,-4.15,x1-.05,True,z0+.06);rail_(B,z0+.10,ZB-.10,False,x0+.05);t.steps(-5.27,-4.23,z0,-1,4);[srail_(B,x,z0+.06,-1,GY,1.18) for x in(-5.33,-4.17)]
    # carport: four thin posts, a ribbed tin roof
    for x in(6.72,9.58):
        for z in(-3.25,-.3,2.65):B(.08,2.80,.08,(x,GY+1.40,z),'white')
        B(.08,.12,6.3,(x,2.10,-.30),'white')
    for i in range(11):B(.284,.020,6.6,(6.60+.284*(i+.5),2.185+.012*(i%2),-.30),'alu');B(.05,.045,6.6,(6.60+.284*i,2.20,-.30),'alu')
    for z in(-3.60,3.0):B(3.2,.16,.03,(8.15,2.15,z),'white')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];h=HH[r]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.06,.012,(x+p)/2,.03,.006)
                x=k
REG=dict(n='Mobile home',model='Mobile home of 1972',style='Mobile home',look=2,after='tiny',heat="one(('regis',None))",tp="[('bt_hold',None)]",ent=['living',-3.95,1.2,0],
 note='A mobile home is built in a factory and towed to its lot. Around 1970 about one in every three new single homes in the United States was one, and many families have added porches and rooms to theirs ever since.',
 hs=dict(sky='sky2',yr=1972,sz='Small',d='One long box that arrived on wheels and never left. Striped metal sides, a tin awning over the porch, a carport, and a sunroom and extra bedroom that somebody’s uncle built on behind. Inside: paneled walls, orange and gold, and a place for everything.'),
 lot="""n='Mobile home',D=15.4,gy=.75,dx=8.15,px=-4.0,front=(-4.0,5.6),drive=(2.9,1.5),ground='lawn',yard='mobil',lab=7.0,letter='white',
  body=[(-8.04,6.44,-2.24,2.24),(-3.14,4.74,-5.54,-2.2)],flat=[(-5.0,-1.0,2.2,4.4),(-6.6,-3.14,-5.2,-2.2)],step=[(-4.52,-3.48,4.4,5.6,-.02,-.75),(-5.27,-4.23,-6.4,-5.2,-.75,-.02)],
  low=[(-5.0,-4.6,4.28,4.4,0,1.0),(-3.4,-1.0,4.28,4.4,0,1.0),(-5.0,-4.88,2.3,4.3,0,1.0),(-1.12,-1.0,2.3,4.3,0,1.0),(-6.6,-5.35,-5.2,-5.08,0,1.0),(-4.15,-3.14,-5.2,-5.08,0,1.0),(-6.6,-6.48,-5.1,-2.3,0,1.0)]+[(x-.05,x+.05,z-.05,z+.05,-.75,2.1) for x in(6.72,9.58) for z in(-3.25,-.3,2.65)],
  path=[(-4.0,5.0),(-4.0,3.4)],back=[(-4.75,-7.4),(-4.75,-5.8),(-4.75,-3.8)],wstep=[(-4.65,-3.35,4.4,5.7),(-5.4,-4.1,-6.5,-5.2)],edge=[(-8.06,6.46,-2.26,2.26),(-3.16,4.76,-5.56,-2.2),(-5.05,-.95,2.2,4.45),(-6.65,-3.1,-5.25,-2.2)],
  lamps=[(-2.9,2.4,1.9,.6)],park=[('car_pickup',8.15,-.3,'#7a8a5c',pi*0,.0)]""",
 yard="('binga',5.6,-3.2,P),('binre',5.0,-6.3,P),('gmetr',6.44,-1.6,P/2),('acout',5.4,-2.75,P),('tr_fla',-6.6,5.6,.3),('tr_pin',-.2,5.2,0),('tr_dsh',2.6,-9.2,.5),('gnome',-2.2,5.0,.4),('picnic',-1.2,-9.0,.2),('sv_lwn',-7.4,-8.6,.6),('sv_lwn',-6.3,-9.0,-.2)")
