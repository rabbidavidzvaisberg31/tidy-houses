"""A houseboat of about 1975: a cedar house on a steel hull with a raked, pointed bow, a wedge of a roof over the upper floor, a sun deck on top, decks and railings all round. Our own design."""
import numpy as np,make as K,vic
from math import pi,sin,cos
from ext import *
from boatkit import *
OAK=(.50,.34,.20);TIL=(.60,.60,.56);STL=(.45,.46,.47);DEK=(.52,.40,.28);G=0;U=2.62;H1,H2=2.36,2.25;GY=-.55;EXT=13;WOOD='oak'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-6.0,6.8;ZB_,ZF_=-2.75,1.55;XF,XA=-8.2,9.6;ZH0,ZH1=-3.0,3.0   # cabin, and the hull round it
PLAN=dict(H=H1,tx=.055,u0=.73,hdri='je_gray_park',style='hbot',rail='steel',ground=1,gy=GY,lot=[-.7,0,11.0,5],path=[3,0,5],foot=[-.7,0,10.5,3.0],rooms=[
 R('living','Living room',A,-1.6,ZB_,ZF_,OAK,.5),R('galley','Galley kitchen',-1.48,1.5,ZB_,ZF_,OAK,0),R('hall','Hall',1.62,3.5,ZB_,ZF_,OAK,0),R('bath','Bathroom',3.62,B_,-.23,ZF_,TIL,-.4),R('mech','Engine room',3.62,B_,ZB_,-.35,STL,-.4),
 R('landing','Upstairs hall',1.62,3.5,ZB_,ZF_,OAK,0,U,H2),R('main','Main bedroom',-2.4,1.5,ZB_,ZF_,OAK,.5,U,H2),R('two','Bunk room',3.62,B_,-1.0,ZF_,OAK,-.4,U,H2),R('closet','Closet',3.62,B_,ZB_,-1.12,OAK,-.4,U,H2),
 R('walk','Side deck',A-.14,B_+.14,ZF_+.14,ZH1,DEK,0,G,2.4),R('fore','Front deck',XF,A-.14,ZH0,ZH1,DEK,.6,G,2.4),R('aft','Back deck',B_+.14,XA,ZH0,ZH1,DEK,-.6,G,2.4),R('sun','Sun deck on the roof',A,-2.54,ZB_,ZF_,DEK,.5,U,2.4),R('plank','Gangplank',2.35,3.65,ZH1,3.9,DEK,0,-.02,2.4)],
 win=[(0,0,-5.4,-2.3,.80,1.95,3),(0,1,-1.9,-.5,.80,1.95,2),(0,2,-2.55,-1.85,.80,1.95,1),(1,2,-1.0,.4,1.08,1.95,2),(1,0,-.9,.9,1.12,1.95,2),(3,2,4.9,5.8,1.25,1.95,1),(4,0,4.9,5.8,1.25,1.95,1),(2,0,2.7,3.3,1.0,1.95,1),
  (6,2,-1.6,.6,.70,1.90,3),(6,0,-1.6,.6,.90,1.90,3),(7,3,-.45,1.0,.85,1.85,2),(5,2,2.1,3.0,.80,1.90,1),(5,0,2.7,3.3,.9,1.85,1)],
 doors=[(0,1,-1.2,.9,2.12),(1,2,.70,1.50,2.05),(2,3,.45,1.15,2.05),(2,4,-1.82,-1.12,2.05),(5,6,.55,1.35,2.05),(5,7,.25,1.0,2.05),(5,8,-2.25,-1.5,2.05),
  (0,9,-5.2,-3.0,2.12),(2,9,2.62,3.42,2.08),(0,10,.15,1.0,2.08),(4,11,-1.84,-1.10,2.05),(6,12,-.95,-.10,2.05)],
 out={9:(5,),10:(5,),11:(5,),12:(5,),13:(5,)},way=[(9,13,2.45,3.55,2.2),(9,10,ZF_+.2,ZH1-.05,2.2),(9,11,ZF_+.2,ZH1-.05,2.2)],bare=[],sky=[],stairs=[dict(a=2,b=5,x0=1.62,x1=2.50,z0=-1.95,z1=.80,ax=1,s=-1,n=12,well=[1.62,2.50,-1.95,.46],rail=1,flip=1,mt='oak',frame='steel')])
XL,XR=A-.14,B_+.14;ZB,ZF=ZB_-.14,ZF_+.14;XU=-2.54;EV=U+H2+.10
BOT=-1.30;WL=-.82;rk=.60;RX=(XU-1.15,XR+.45);RY=(EV+.78,EV+.06);yr=lambda x:RY[0]+(RY[1]-RY[0])*(x-RX[0])/(RX[1]-RX[0])
bow=Bow(EXT,XF,ZH1,((.52,3.5,1.55),(0.,3.2,1.5),(-.40,2.85,1.3),(WL+.10,2.4,1.15),(BOT,1.5,1.0)),2.6)
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;b=-.06
    # the cabin, lower and upper
    for w,p,q,at in((0,XL,XR,ZB),(2,XL,XR,ZF)):W(w,0,p,q,b,U-.05,at)
    W(1,0,ZB,ZF,b,U-.05,XL);W(3,0,ZB,ZF,b,U-.05,XR);W(3,1,ZB,ZF,U-.05,EV,XR)
    for w,at in((0,ZB),(2,ZF)):W(w,1,XU,XR,U-.05,EV,at)
    W(1,1,ZB,ZF,U-.05,EV,XU)
    # a roof like a wedge: high and sharp toward the bow, low toward the stern
    x0,x1=RX;sl=(RY[0]-RY[1])/(x1-x0);L=float(np.hypot(x1-x0,RY[1]-RY[0]));s.slope((x0,RY[0],ZB-.30),(0,0,1),ZF-ZB+.60,(x1-x0,RY[1]-RY[0],0),L,(sl,1,0))
    top=yr(XU)
    for w,at in((0,ZB),(2,ZF)):W(w,1,XU,XR,EV,top,at,[(0,0),(XR-XU,top-yr(XR)),(XR-XU,top-EV),(0,top-EV)])
    W(1,1,ZB,ZF,EV,top,XU,[(0,0),(ZF-ZB,0),(ZF-ZB,top-EV),(0,top-EV)]);W(3,1,ZB,ZF,EV,yr(XR),XR,[(0,0),(ZF-ZB,0),(ZF-ZB,yr(XR)-EV),(0,yr(XR)-EV)])
    # the hull: straight sides with a hard edge below, a stern that leans under, a bow like an arrowhead
    k=lambda y:XA-rk*(-.05-y)/(-.05-BOT)
    for w,at in((0,ZH0),(2,ZH1)):
        W(w,1,XF,XA,WL+.10,.0,at,[(0,0),(XA-XF,0),(XA-XF,.05),(k(WL+.10)-XF,-WL-.10),(0,-WL-.10)]);W(w,3,XF,XA,BOT,WL+.10,at,[(0,0),(k(WL+.10)-XF,0),(XA-rk-XF,WL+.10-BOT),(0,WL+.10-BOT)])
    d=unit((-rk,BOT+.05,0));F=float(np.hypot(rk,BOT+.05));u=(-.05-WL-.10)/(-.05-BOT)
    for m,a,b in((21,0,u),(23,u,1)):s.PL.append((EXT,m,(XA-rk*a,-.05+(BOT+.05)*a,ZH0),(0,0,1),d,ZH1-ZH0,F*(b-a),unit((1,-rk/(-.05-BOT),0)),COL[m-20],[]))
    bow.planes(s.PL,(21,21,21,23))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;M_=lambda mat:t.m if mat=='ext' else g(EXT,mat);side=lambda mat,P,z0,z1,th:[solid(M_(mat),mat,P,sorted((a,a+q*th)),2) for a,q in((z1,1),(z0,-1))]
    for q in wins:pan(glass,t,*q,step=1.0)
    for w,a,b,lo,hi,at in doors:
        for q in(a-.04,b+.04):bar(w,q,(lo+hi)/2,at,.014,.08,hi-lo,.032)
        bar(w,(a+b)/2,hi+.04,at,.016,b-a+.16,.08,.036);bar(w,(a+b)/2,-.021 if lo<1 else lo-.021,at,-.07,b-a+.02,.05,.17,'steel')
    # dark glass along the sides, its ends cut on a slant like the bow
    H_=[(0,*q) for q in wins]+[(1,*q) for q in doors];band=lambda *a:dband(t,g,EXT,H_,*a)
    band(2,-5.4,5.9,.72,2.02,ZF,.55,.75);band(0,-5.4,5.9,.72,2.02,ZB,.55,.75);band(1,-1.95,.95,.72,2.02,XL)
    for w,z in((2,ZF),(0,ZB)):band(w,-1.7,5.7,U+.62,U+1.98,z,.60,.85)
    band(3,-.6,1.2,U+.70,U+1.98,XR)
    # corner boards and a belt between the floors
    for x,y0,y1 in((XL,-.05,U),(XR,-.05,EV),(XU,U,EV)):
        for z in(ZB,ZF):sx=1 if x>0 else -1;sz=1 if z>0 else -1;B(.11,y1-y0,.11,(x-sx*.035,(y0+y1)/2,z-sz*.035))
    for w,p,q,at in((0,XU,XR,ZB),(2,XU,XR,ZF),(3,ZB,ZF,XR)):bar(w,(p+q)/2,U-.06,at,.02,q-p+.06,.13,.05)
    # raked fins: from the sun deck down to the bow, and from the high edge of the roof down to the sun deck
    side('ext',[(XL-.02,U+.02),(XL-.10,U+.02),(XL-1.05,-.02),(XL-.78,-.02),(XL-.02,1.90)],ZB,ZF,-.07)
    x0,x1=RX;side('ext',[(XU+.02,U+.02),(XU-.34,U+.02),(x0+.05,yr(x0)-.12),(XU+.02,yr(XU)-.12)],ZB-.02,ZF+.02,-.06)
    side('steel',[(XL-.10,U+.02),(XL-.13,U+.02),(XL-1.09,-.02),(XL-1.05,-.02)],ZB,ZF,-.07);side('steel',[(XU-.34,U+.02),(XU-.38,U+.02),(x0+.02,yr(x0)-.12),(x0+.06,yr(x0)-.12)],ZB-.02,ZF+.02,-.06)
    B(.30,.12,ZF-ZB+.04,(XL-.13,U-.06,(ZF+ZB)/2))
    # the edge of the roof
    side('ext',[(x0-.03,yr(x0)-.15),(x0-.03,yr(x0)+.03),(x1+.03,yr(x1)+.03),(x1+.03,yr(x1)-.10)],ZB-.30,ZF+.30,.045);B(.05,.18,ZF-ZB+.66,(x0-.02,yr(x0)-.06,(ZF+ZB)/2));B(.05,.13,ZF-ZB+.66,(x1+.02,yr(x1)-.035,(ZF+ZB)/2))
    # the hull: a rubbing strip, a line of steel that climbs to the bow, vents of the engine room, fenders along the pier side
    for z,q in((ZH0,-1),(ZH1,1)):
        B(XA-XF+.04,.09,.07,((XA+XF)/2,-.07,z+q*.02));solid(M_('steel'),'steel',[(XF,-.30),(XA-.12,-.42),(XA-.12,-.385),(XF,-.25)],sorted((z+q*.002,z+q*.014)),2);solid(M_('black'),'black',[(XF,WL+.10),(XA-.40,WL+.10),(XA-.36,WL+.17),(XF,WL+.15)],sorted((z+q*.004,z+q*.010)),2)
        for i in range(5):B(.62,.022,.03,(5.3,-.18-.045*i,z+q*.012),'black')
    B(.07,.09,ZH1-ZH0+.04,(XA+.02,-.07,0))
    for x in(-6.8,-3.2,.4,5.6,8.6):t.lathe([(0,0),(.08,.02),(.13,.09),(.14,.20),(.14,.42),(.13,.53),(.06,.62),(0,.64)],(x,-.80,ZH1+.17),12,'black');B(.02,.24,.02,(x,-.07,ZH1+.10),'white')
    # steel guards all round, open only at the gangplank
    r=lambda a,b,y=0:mrail(B,a,b,y);z0,z1=ZH0+.06,ZH1-.06
    r((XF,z1),(2.33,z1));r((3.67,z1),(XA-.05,z1));r((XF,z0),(XL-.02,z0));r((XR+.02,z0),(XA-.05,z0));r((XA-.06,z0),(XA-.06,z1));bow.trim(t.m,M_('steel'),r,'steel',.022)
    zb,zf=ZB+.06,ZF-.06;r((XL+.06,zb),(XU-.36,zb),U);r((XL+.06,zf),(XU-.36,zf),U);r((XL+.06,zb),(XL+.06,zf),U)
    # the gangplank with a rail on each side
    B(1.30,.06,.98,(3.0,-.05,3.48),'alu');[mrail(B,(x,3.02),(x,3.90),-.02) for x in(2.38,3.62)]
    # cleats, stove pipe, a little mast with a lamp, a roof hatch
    for x in(-7.7,9.0):
        for z,q in((ZH1,-1),(ZH0,1)):B(.30,.05,.06,(x,.09,z+q*.22),'black');B(.09,.09,.07,(x,.035,z+q*.22),'black')
    B(.30,.05,.06,(-10.4,.09,0),'black');B(.09,.09,.07,(-10.4,.035,0),'black')
    t.lathe([(0,0),(.075,0),(.075,1.45),(.14,1.47),(.14,1.50),(.02,1.60),(0,1.60)],(-4.6,U+.0,-2.45),14,'black')
    cz=(ZF+ZB)/2;x=4.6;y=yr(x)-.02;solid(t.m,'ext',[(x-.55,y+.03),(x+.10,y),(x+.62,y+1.25),(x+.38,y+1.25)],(cz-.05,cz+.05),2);B(.05,.035,1.5,(x+.5,y+1.05,cz),'steel');t.lathe([(0,0),(.06,0),(.07,.05),(.07,.13),(.03,.17),(0,.17)],(x+.5,y+1.25,cz),12,'white')
    for i in range(3):B(1.05,.03,1.5,(.0+1.2*i,yr(1.2*i)+.05,cz),'carglass',rz=np.arctan2(RY[1]-RY[0],RX[1]-RX[0]))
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
 hs=dict(sky='sky2',yr=1975,sz='Medium',dock='D1',d='A cedar house on a steel hull with a sharp, raked bow. A roof like a wedge, dark glass along the sides, a galley kitchen, a bunk room, an engine room with a marine diesel and its tanks, decks all the way round and a sun deck on top.'),
 lot="""n='Houseboat',D=18.0,gy=.55,dx=0,px=3.0,front=(3.0,3.9),drive=(-1.5,1.5),ground='lawn',yard='hbot',ropes=[(-7.7,2.78,-9.6),(-7.7,2.78,-3.4),(9.0,2.78,10.6)],lab=7.2,letter='white',dock=(-71.6,10.42,180),
  body=[(-6.14,6.94,-2.89,1.69)],flat=[(-8.2,9.6,-3.0,3.0),(2.35,3.65,2.9,3.9)],step=[(2.35,3.65,3.85,4.25,-.02,-.25)],
  low=[(-8.2,2.35,2.9,3.0,0,1.),(3.65,9.6,2.9,3.0,0,1.),(-8.2,-6.14,-3.0,-2.9,0,1.),(6.94,9.6,-3.0,-2.9,0,1.),(-8.2,-8.1,-3.,3.,0,1.),(9.5,9.6,-3.,3.,0,1.),(2.32,2.40,3.0,3.95,0,1.),(3.60,3.68,3.0,3.95,0,1.)],
  path=[(3.0,3.4),(3.0,2.2)],back=[],wstep=[],edge=[(-8.2,9.6,-3.,3.)],
  lamps=[(2.3,2.0,2.1,.6),(-4.1,2.0,2.1,.5)],park=[]""",
 yard="")
