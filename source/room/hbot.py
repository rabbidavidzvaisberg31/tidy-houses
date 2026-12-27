"""A houseboat of about 1975: a cedar house on a flat steel hull, a round roof over the upper floor, a sun deck on top, decks and railings all round. Our own design."""
import numpy as np,make as K,vic
from math import pi,sin,cos
from ext import *
from mobil import rail_
OAK=(.50,.34,.20);TIL=(.60,.60,.56);STL=(.45,.46,.47);DEK=(.52,.40,.28);G=0;U=2.62;H1,H2=2.36,2.25;GY=-.55;EXT=13;WOOD='oak'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-6.0,5.6;ZB_,ZF_=-2.75,1.55;XF,XA=-8.2,8.2;ZH0,ZH1=-3.0,3.0   # cabin, and the hull round it
PLAN=dict(H=H1,tx=.055,u0=.73,hdri='je_gray_park',style='hbot',rail='oak',ground=1,gy=GY,lot=[0,0,9,5],path=[3,0,5],foot=[0,0,8.2,3.0],rooms=[
 R('living','Living room',A,-1.6,ZB_,ZF_,OAK,.5),R('galley','Galley kitchen',-1.48,1.5,ZB_,ZF_,OAK,0),R('hall','Hall',1.62,3.5,ZB_,ZF_,OAK,0),R('bath','Bathroom',3.62,B_,-.60,ZF_,TIL,-.4),R('mech','Engine room',3.62,B_,ZB_,-.72,STL,-.4),
 R('landing','Upstairs hall',1.62,3.5,ZB_,ZF_,OAK,0,U,H2),R('main','Main bedroom',-2.4,1.5,ZB_,ZF_,OAK,.5,U,H2),R('two','Bunk room',3.62,B_,-1.0,ZF_,OAK,-.4,U,H2),R('closet','Closet',3.62,B_,ZB_,-1.12,OAK,-.4,U,H2),
 R('walk','Side deck',A-.14,B_+.14,ZF_+.14,ZH1,DEK,0,G,2.4),R('fore','Front deck',XF,A-.14,ZH0,ZH1,DEK,.6,G,2.4),R('aft','Back deck',B_+.14,XA,ZH0,ZH1,DEK,-.6,G,2.4),R('sun','Sun deck on the roof',A,-2.54,ZB_,ZF_,DEK,.5,U,2.4),R('plank','Gangplank',2.35,3.65,ZH1,3.9,DEK,0,-.02,2.4)],
 win=[(0,0,-5.4,-2.3,.80,1.95,3),(0,1,-1.9,-.5,.80,1.95,2),(0,2,-2.55,-1.85,.80,1.95,1),(1,2,-1.0,.4,1.08,1.95,2),(1,0,-.9,.9,1.12,1.95,2),(3,2,4.2,5.0,1.25,1.95,1),(4,0,4.2,5.0,1.25,1.95,1),(2,0,2.7,3.3,1.0,1.95,1),
  (6,2,-1.6,.6,.70,1.90,3),(6,0,-1.6,.6,.90,1.90,3),(7,3,-.45,1.0,.85,1.85,2),(5,2,2.1,3.0,.80,1.90,1),(5,0,2.7,3.3,.9,1.85,1)],
 doors=[(0,1,-1.2,.9,2.12),(1,2,.70,1.50,2.05),(2,3,.45,1.15,2.05),(2,4,-1.75,-1.05,2.05),(5,6,.55,1.35,2.05),(5,7,.25,1.0,2.05),(5,8,-2.25,-1.5,2.05),
  (0,9,-5.2,-3.0,2.12),(2,9,2.62,3.42,2.08),(0,10,.15,1.0,2.08),(4,11,-2.2,-1.45,2.05),(6,12,-.95,-.10,2.05)],
 out={9:(5,),10:(5,),11:(5,),12:(5,),13:(5,)},way=[(9,13,2.45,3.55,2.2),(9,10,ZF_+.2,ZH1-.05,2.2),(9,11,ZF_+.2,ZH1-.05,2.2)],bare=[],sky=[],stairs=[dict(a=2,b=5,x0=1.62,x1=2.50,z0=-1.95,z1=.80,ax=1,s=-1,n=12,well=[1.62,2.50,-1.95,.46],rail=1,flip=1,mt='oak',frame='oak')])
XL,XR=A-.14,B_+.14;ZB,ZF=ZB_-.14,ZF_+.14;XU=-2.54;EV=U+H2+.10;PT=U+.0
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;b=-.06
    # the cabin, lower and upper
    for w,p,q,at in((0,XL,XR,ZB),(2,XL,XR,ZF)):W(w,0,p,q,b,U-.05,at)
    W(1,0,ZB,ZF,b,U-.05,XL);W(3,0,ZB,ZF,b,U-.05,XR);W(3,1,ZB,ZF,U-.05,EV,XR)
    for w,at in((0,ZB),(2,ZF)):W(w,1,XU,XR,U-.05,EV,at)
    W(1,1,ZB,ZF,U-.05,EV,XU)
    # a round roof over the upper floor, in flat strips
    hw=(ZF-ZB)/2+.32;cz=(ZF+ZB)/2;h=.62;n=8;x0,x1=XU-.42,XR+.42;P=[(cz+hw*sin(t),EV-.10+h*(cos(t)-cos(1.1))/(1-cos(1.1))) for t in np.linspace(-1.1,1.1,n+1)];k=hw/sin(1.1);P=[(cz+(z-cz)*1.0*(1/ sin(1.1)),y) for z,y in P]
    for (z0,y0),(z1,y1) in zip(P,P[1:]):
        if (z0+z1)/2<cz:z0,y0,z1,y1=z1,y1,z0,y0
        L=np.hypot(z1-z0,y1-y0);q=np.sign(z1-z0);s.slope((x0,y0,z0),(1,0,0),x1-x0,(0,(y1-y0)/L,(z1-z0)/L),L,(0,abs(z1-z0),q*(y0-y1)+1e-6))
    pl=[(z,y) for z,y in P if ZB-.01<=z<=ZF+.01];top=max(y for _,y in P)
    yy=lambda z:np.interp(z,[p[0] for p in P],[p[1] for p in P]);zs=np.linspace(ZB,ZF,13);poly=[(z-ZB,top-yy(z)+.02) for z in zs]+[(ZF-ZB,top-EV),(0,top-EV)]
    for w,at in((1,XU),(3,XR)):W(w,1,ZB,ZF,EV,top,at,poly)
    # the hull: a flat steel box, its ends cut back under the water
    lo=-1.30;rk=.45
    for w,at in((0,ZH0),(2,ZH1)):W(w,3,XF,XA,lo,-.05,at,[(0,0),(XA-XF,0),(XA-XF-rk,-.05-lo),(rk,-.05-lo)])
    for q,x in((-1,XF),(1,XA)):s.PL.append((EXT,23,(x,-.05,ZH0),(0,0,1),unit((-q*rk,lo+.05,0)),ZH1-ZH0,float(np.hypot(rk,lo+.05)),unit((q,-.3,0)),COL[3],[]))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at);n=max(1,round(W/.75))
        for q in(a-.045,b+.045):bar(w,q,(lo+hi)/2,at,.014,.09,hi-lo+.18,.034)
        bar(w,c,hi+.05,at,.018,W+.24,.10,.045);bar(w,c,lo-.035,at,.03,W+.22,.05,.08)
        for i in range(1,n):bar(w,a+W*i/n,(lo+hi)/2,at,-.066,.035,hi-lo,.03)
    for w,a,b,lo,hi,at in doors:
        for q in(a-.05,b+.05):bar(w,q,(lo+hi)/2,at,.014,.10,hi-lo,.034)
        bar(w,(a+b)/2,hi+.05,at,.016,b-a+.20,.10,.038);bar(w,(a+b)/2,-.021 if lo<1 else lo-.021,at,-.07,b-a+.02,.05,.17)
    # corner boards and a belt between the floors
    for x,y0,y1 in((XL,-.05,U),(XR,-.05,EV),(XU,U,EV)):
        for z in(ZB,ZF):sx=1 if x>0 else -1;sz=1 if z>0 else -1;B(.11,y1-y0,.11,(x-sx*.035,(y0+y1)/2,z-sz*.035))
    for w,p,q,at in((0,XU,XR,ZB),(2,XU,XR,ZF),(3,ZB,ZF,XR)):bar(w,(p+q)/2,U-.06,at,.02,q-p+.06,.13,.05)
    # the edge of the round roof, its boarded ends
    hw=((ZF-ZB)/2+.32)/ sin(1.1);cz=(ZF+ZB)/2;P=[(cz+hw*sin(t)*1.0,EV-.10+.62*(cos(t)-cos(1.1))/(1-cos(1.1))) for t in np.linspace(-1.1,1.1,9)];x0,x1=XU-.42,XR+.42
    for x in(x0,x1):
        for (z0,y0),(z1,y1) in zip(P,P[1:]):L=np.hypot(z1-z0,y1-y0);B(.05,.13,L+.03,(x,(y0+y1)/2-.045,(z0+z1)/2),rx=-np.arctan2(y1-y0,z1-z0))
    for z,y in(P[0],P[-1]):B(x1-x0,.10,.05,((x0+x1)/2,y-.045,z))
    # the hull: a rubbing strip, a deck edge, tires along the pier side
    for z,q in((ZH0,-1),(ZH1,1)):B(XA-XF+.06,.11,.07,(0,-.09,z+q*.02));B(XA-XF-.5,.07,.05,(0,-.62,z+q*.02),'black')
    for x,q in((XF,-1),(XA,1)):B(.07,.11,ZH1-ZH0+.06,(x+q*.02,-.09,0))
    for x in(-6.6,-3.2,.2,5.6):
        T=[(.17*cos(a),.0+.0,0) for a in(0,)];n=14
        for i in range(n):a=2*pi*(i+.5)/n;B(.135,.13,.16,(x+cos(a)*.27,-.52+sin(a)*.27,ZH1+.11),'black',rz=a)
        B(.02,.34,.02,(x,-.14,ZH1+.05),'white')
    # rails: all round, open only at the gangplank
    r=lambda a,b,al,at,y=0:rail_(B,a,b,al,at,y0=y,col='ext')
    z0,z1=ZH0+.06,ZH1-.06;r(XF+.05,2.33,True,z1);r(3.67,XA-.05,True,z1);r(XF+.05,XL-.02,True,z0);r(XR+.02,XA-.05,True,z0);r(z0,z1,False,XF+.06);r(z0,z1,False,XA-.06)
    r(XL+.08,XU-.06,True,ZB+.08,U);r(XL+.08,XU-.06,True,ZF-.08,U);r(ZB+.08,ZF-.08,False,XL+.08,U)
    # the gangplank with a rail on each side
    B(1.30,.06,.98,(3.0,-.05,3.48),'cedarc' if 0 else 'ext')
    for x in(2.38,3.62):
        for z in(3.02,3.88):B(.06,1.0,.06,(x,.48,z))
        B(.05,.05,.98,(x,.98,3.45));B(.035,.04,.98,(x,.16,3.45))
        for z in np.arange(3.12,3.84,.115):B(.03,.80,.03,(x,.56,z))
    # cleats, stove pipe, a little mast with a lamp
    for x in(-7.7,7.7):
        for z,q in((ZH1,-1),(ZH0,1)):B(.30,.05,.06,(x,.09,z+q*.22),'black');B(.09,.09,.07,(x,.035,z+q*.22),'black')
    t.lathe([(0,0),(.075,0),(.075,1.45),(.14,1.47),(.14,1.50),(.02,1.60),(0,1.60)],(-4.6,U+.0,-2.45),14,'black')
    x=4.6;y=EV+.50;t.lathe([(0,0),(.05,0),(.035,1.6),(0,1.6)],(x,y-.12,cz),12);B(.9,.035,.035,(x,y+1.15,cz));t.lathe([(0,0),(.06,0),(.07,.05),(.07,.13),(.03,.17),(0,.17)],(x,y+1.48,cz),12,'lampg' if 0 else 'white')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];h=HH[r]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.09,.014,(x+p)/2,.045,.007)
                x=k
    # ceiling beams across the living room and the bedroom
    for r,xs in((0,(-5.1,-4.0,-2.9)),(6,(-1.6,-.45,.7))):
        q=RMS[r];m=g(r,'oak') if 0 else g((r,4),'oak')
        for x in xs:vic.bx(m,'oak',.09,.10,q[5]-q[4]-.004,(x,Y0[r]+HH[r]-.05,(q[4]+q[5])/2))
REG=dict(n='Houseboat',model='Houseboat of 1975',style='Houseboat',look=2,after='bunkr',heat='rad()',tp="[('lh_toi',None)]",ent=['hall',3.0,1.05,0],
 note='People have lived on boats for thousands of years, on the rivers of China, the canals of Amsterdam and the lakes of Kashmir. In the 1960s and 70s builders in California and Seattle put whole wooden houses on old barges.',
 hs=dict(sky='sky2',yr=1975,sz='Medium',dock='D1',d='A cedar house on a flat steel hull, tied up at the pier. A round roof, a galley kitchen, a bunk room, an engine room with a real marine diesel, decks all the way round and a sun deck on top.'),
 lot="""n='Houseboat',D=18.0,gy=.55,dx=0,px=3.0,front=(3.0,3.9),drive=(-1.5,1.5),ground='lawn',yard='hbot',ropes=[(7.7,2.78,-80.8),(-7.7,2.78,-62.2),(-7.7,2.78,-66.2)],lab=7.2,letter='white',dock=(-71.6,10.42,180),
  body=[(-6.14,5.74,-2.89,1.69)],flat=[(-8.2,8.2,-3.0,3.0),(2.35,3.65,2.9,3.9)],step=[(2.35,3.65,3.85,4.25,-.02,-.25)],
  low=[(-8.2,2.35,2.9,3.0,0,1.),(3.65,8.2,2.9,3.0,0,1.),(-8.2,-6.14,-3.0,-2.9,0,1.),(5.74,8.2,-3.0,-2.9,0,1.),(-8.2,-8.1,-3.,3.,0,1.),(8.1,8.2,-3.,3.,0,1.),(2.32,2.40,3.0,3.95,0,1.),(3.60,3.68,3.0,3.95,0,1.)],
  path=[(3.0,3.4),(3.0,2.2)],back=[],wstep=[],edge=[(-8.2,8.2,-3.,3.)],
  lamps=[(2.3,2.0,2.1,.6),(-4.1,2.0,2.1,.5)],park=[]""",
 yard="")
