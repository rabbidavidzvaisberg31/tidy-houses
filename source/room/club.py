"""The club house of a pool and tennis club: gray cedar shingles and white trim, a big room open to a deep veranda on the pool side, changing rooms, a racket shop, a kitchen and a pump room. Our own design in the shingle manner of the American seaside clubs of the 1880s."""
import numpy as np,make as K,vic
from math import pi
from ext import *
OAK=(.62,.46,.30);TIL=(.66,.70,.70);CON=(.55,.54,.51);DEK=(.52,.46,.38);G=0;GY=-.15;EXT=9;WOOD='white';H1=2.9
R=lambda i,n,x0,x1,z0,z1,fc,yaw,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,G,h)
A,B_,ZB_,ZF_=-12.86,12.86,-5.36,5.36;ZL,ZH=.58,.70
PLAN=dict(H=H1,tx=.075,u0=.73,hdri='je_gray_park',style='club',rail='white',ground=1,gy=GY,lot=[-4,-6,30,30],path=[0,0,9.5],foot=[0,-1.2,14.0,8.2],rooms=[
 R('foyer','Lobby',-3.6,3.6,ZH,ZF_,OAK,0),R('lounge','Club room',-6.0,6.0,ZB_,ZL,OAK,.2),R('kitchen','Club kitchen',A,-6.12,ZB_,ZL,TIL,.4),R('shop','Racket shop',-8.2,-3.72,ZH,ZF_,OAK,.35),R('office','Office',A,-8.32,ZH,ZF_,OAK,.35),
 R('chang','Changing room',3.72,8.2,ZH,ZF_,TIL,-.3),R('show','Showers',8.32,B_,ZH,ZF_,TIL,-.3),R('bath','Washroom',6.12,9.2,ZB_,ZL,TIL,-.2),R('mech','Pump room',9.32,B_,ZB_,ZL,CON,-.3),
 R('porch','Front porch',-3.7,3.7,ZF_+.14,8.0,DEK,0,2.9),R('deck','Veranda',-13.0,13.0,-9.4,ZB_-.14,DEK,pi,2.75)],
 win=[(0,2,-2.95,-1.65,.75,2.45,3),(0,2,1.65,2.95,.75,2.45,3),(1,0,-.75,.75,.75,2.50,4),(1,0,-5.55,-4.75,.75,2.50,2),(1,0,4.75,5.55,.75,2.50,2),
  (2,1,-4.4,-2.9,1.10,2.45,3),(2,1,-1.6,-.4,1.10,2.45,2),(2,0,-9.2,-7.2,1.10,2.45,4),(4,1,1.9,4.1,.80,2.45,4),(4,2,-11.6,-9.6,.80,2.45,4),(3,2,-6.9,-5.1,.80,2.45,4),
  (5,2,5.2,6.8,1.70,2.45,3),(6,2,9.6,11.6,1.70,2.45,4),(6,3,2.2,3.8,1.70,2.45,3),(8,3,-3.6,-2.6,1.55,2.45,2)],
 doors=[(0,9,-1.0,1.0,2.35),(0,1,-1.1,1.1,2.35),(1,10,-3.65,-1.75,2.35),(1,10,1.75,3.65,2.35),(1,2,-3.0,-2.1,2.1),(2,10,-11.8,-10.9,2.1),(0,3,2.2,3.1,2.1),(3,4,2.2,3.1,2.1),(0,5,4.2,5.1,2.1),(5,6,2.2,3.1,2.1),(1,7,-2.2,-1.3,2.1),(7,10,7.2,8.1,2.1),(8,10,10.4,11.9,2.1)],
 out={9:(5,),10:(5,)},bare=[],sky=[],stairs=[])
X=13.0;ZB,ZF=-5.5,5.5;ZP=8.0;ZV=-9.4;EV=3.05;SL=.62;RY=EV+ZF*SL;OV=.6;PX=3.7;GS=.78;PE=3.02;PR=PE+PX*GS;VS=.17;DX=(-8.4,8.4);DW=.92;DZ=4.3
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((0,-X,X,ZB),(2,-X,X,ZF),(1,ZB,ZF,-X),(3,ZB,ZF,X)):W(w,3,a,b,GY,-.03,at);W(w,0,a,b,-.03,EV,at)
    for w,at in((1,-X),(3,X)):W(w,1,ZB,ZF,EV,RY,at,[(0,RY-EV),(2*ZF,RY-EV),(ZF,0)])
    c=np.hypot(1,SL);g=ZF+OV;e=.45
    for x0,x1,r in((-X-e,-PX-.02,g),(-PX-.02,PX+.02,ZF),(PX+.02,X+e,g)):s.slope((x0,RY,0),(1,0,0),x1-x0,(0,-r*SL,r),r*c,(0,1,SL))
    s.slope((-X-e,RY,0),(1,0,0),2*X+2*e,(0,-ZF*SL,-ZF),ZF*c,(0,1,-SL));l=ZB-ZV+.35;s.slope((-X-e,EV,ZB),(1,0,0),2*X+2*e,(0,-l*VS,-l),l*np.hypot(1,VS),(0,1,-VS))
    s.gable_z(-PX,PX,1.0,ZP,PE,GS,.40,.40,walls=(2,))
    for x in DX:   # dormers
        y0=RY-DZ*SL;s.wall(2,1,x-DW,x+DW,y0-.02,y0+1.05,DZ);ry=y0+1.05+DW*.8;s.wall(2,1,x-DW,x+DW,y0+1.05,ry,DZ,[(0,ry-y0-1.05),(2*DW,ry-y0-1.05),(DW,0)]);z1=(RY-(y0+1.05))/SL;zr=(RY-ry)/SL
        for q in(-1,1):
            s.wall(3 if q>0 else 1,1,z1,DZ,y0-.02,y0+1.05,x+q*DW,[(0,0),(DZ-z1,0),(DZ-z1,1.07)])
            s.slope((x,ry,zr-.5),(0,0,1),DZ+.28-zr+.5,(q*(DW+.22),-(DW+.22)*.8,0),(DW+.22)*np.hypot(1,.8),(q*.8,1,0))
    cz=RY-.45
    for w,at in((0,-.72),(2,.72)):s.wall(w,1,-.72,.72,cz,RY+.45,at)
    for w,at in((1,-.72),(3,.72)):s.wall(w,1,-.72,.72,cz,RY+.45,at)
    h=.98
    for q in(1,-1):
        s.slope((-h,RY+2.35,0),(1,0,0),2*h,(0,-.95,q*h),np.hypot(h,.95),(0,h,q*.95),[(0,np.hypot(h,.95)),(2*h,np.hypot(h,.95)),(h,0)]);s.slope((0,RY+2.35,-h),(0,0,1),2*h,(q*h,-.95,0),np.hypot(h,.95),(q*.95,h,0),[(0,np.hypot(h,.95)),(2*h,np.hypot(h,.95)),(h,0)])
    for w,a,b,at in((2,-PX,PX,ZP),(1,ZF,ZP,-PX),(3,ZF,ZP,PX),(0,-X,X,ZV),(1,ZV,ZB,-X),(3,ZV,ZB,X)):W(w,3,a,b,GY,-.03,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;W_='white';col=[(0,0),(.15,0),(.15,.10),(.115,.13),(.120,.9),(.10,2.26),(.13,2.29),(.13,2.34),(.15,2.36),(.15,2.42),(0,2.42)]
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;L=b-a;t.sash(glass,w,a,b,lo,hi,at);n=max(1,round(L/.72));m=lo+(hi-lo)*.60 if hi-lo>1.1 else None
        for i in range(1,n):bar(w,a+L*i/n,(lo+hi)/2,at,-.06,.06,hi-lo,.05,W_)
        if m:
            bar(w,c,m,at,-.062,L,.045,.05,W_);k=n*2
            for i in range(k):bar(w,a+L*(i+.5)/k,(m+hi)/2,at,-.066,.022,hi-m,.03,W_)
            bar(w,c,(m+hi)/2,at,-.066,L,.022,.03,W_)
        for q in(a-.055,b+.055):bar(w,q,(lo+hi)/2,at,.018,.11,hi-lo+.04,.05,W_)
        bar(w,c,hi+.09,at,.024,L+.30,.16,.06,W_);bar(w,c,hi+.18,at,.045,L+.38,.03,.10,W_);bar(w,c,lo-.045,at,.035,L+.30,.07,.10,W_)
    for w,a,b,lo,hi,at in doors:
        for q in(a-.06,b+.06):bar(w,q,(lo+hi)/2,at,.018,.12,hi-lo,.05,W_)
        bar(w,(a+b)/2,hi+.10,at,.024,b-a+.34,.18,.06,W_);bar(w,(a+b)/2,hi+.20,at,.045,b-a+.42,.03,.10,W_);bar(w,(a+b)/2,-.021,at,-.07,b-a+.02,.05,.17,'stonef')
    # corner boards, a frieze under the eaves, gutters
    for x in(-X,X):
        for z,q in((ZF,1),(ZB,-1)):B(.16,EV-.05,.16,(x,EV/2,z),W_)
        B(.05,.22,2*ZF,(x+np.sign(x)*.02,EV-.12,0),W_);t.rakex(0,ZF+OV,RY,SL,x+np.sign(x)*.45,.24,.05) if 0 else None
        for q in(1,-1):   # boards along the gable
            r=ZF+OV if q>0 else ZF;l=r*np.hypot(1,SL);B(.05,.22,l,(x+np.sign(x)*.46,RY-r*SL/2-.07,q*r/2),W_,rx=q*np.arctan(SL))
        l=(ZB-ZV+.35);B(.05,.20,l*np.hypot(1,VS),(x+np.sign(x)*.46,EV-l*VS/2-.07,ZB-l/2),W_,rx=-np.arctan(VS));B(.10,.10,.60,(x+np.sign(x)*.12,RY-.55,0),W_)
        # a lunette high in the gable
        for i in range(9):
            a=pi*i/8;s_=np.sign(x);B(.05,.10,.30,(x+s_*.03,EV+1.15+.62*np.sin(a),.62*np.cos(a)*1.0),W_,rx=a-pi/2 if 0 else -a+pi/2)
        B(.06,.09,1.5,(x+np.sign(x)*.035,EV+1.10,0),W_)
        for i in range(8):
            a,b=pi*i/8,pi*(i+1)/8;P=[(x+np.sign(x)*.02,EV+1.14,0),(x+np.sign(x)*.02,EV+1.14+.58*np.sin(a),.58*np.cos(a)),(x+np.sign(x)*.02,EV+1.14+.58*np.sin(b),.58*np.cos(b)),(x+np.sign(x)*.02,EV+1.14,0)];glass.append(('q',P if x<0 else P[::-1]))
        for a in(pi/4,pi/2,3*pi/4):B(.035,.60,.025,(x+np.sign(x)*.035,EV+1.14+.30*np.sin(a),.30*np.cos(a)),W_,rx=pi/2-a)
    for a,b in((-X-.45,-PX-.42),(PX+.42,X+.45)):B(b-a,.13,.12,((a+b)/2,EV-OV*SL-.05,ZF+OV+.03),W_);B(b-a-.4,.02,OV,((a+b)/2,EV-OV*SL-.10,ZF+OV/2),W_)
    # the entrance porch: four columns, a paneled gable
    for x in(-3.45,-1.75,1.75,3.45):t.lathe(col,(x,0,ZP-.22),16,W_)
    for x in(-3.45,3.45):B(.20,2.42,.12,(x,1.21,ZF+.06),W_);B(.22,.50,ZP-ZF,(x,2.67,(ZP+ZF)/2),W_);B(.10,.14,ZP-1.4,(x+np.sign(x)*.62,PE-.40*GS-.06,ZP-(ZP-1.4)/2+.4) if 0 else (x+np.sign(x)*.70,PE-.42*GS-.02,(ZP+ZF)/2+.2),W_) if 0 else None
    B(2*PX,.50,.22,(0,2.67,ZP-.16),W_);B(2*PX+.1,.06,.34,(0,2.95,ZP-.10),W_);B(2*PX-.2,.03,ZP-ZF,(0,2.925,(ZP+ZF)/2),W_);t.rake(0,PX+.40,PR,GS,ZP+.40,.26,.06)
    for i in range(13):
        a=pi*i/12;B(.17,.09,.06,(.62*np.cos(a),PE+1.10+.62*np.sin(a),ZP+.03),W_,rz=a-pi/2)
    P=[(.58*np.cos(a),PE+1.10+.58*np.sin(a),ZP+.015) for a in np.linspace(0,2*pi,17)]
    for a,b in zip(P[:-1],P[1:]):glass.append(('q',[(0,PE+1.10,ZP+.015),a,b,(0,PE+1.10,ZP+.015)]))
    for i in range(13,24):a=pi*i/12;B(.17,.09,.06,(.62*np.cos(a),PE+1.10+.62*np.sin(a),ZP+.03),W_,rz=a-pi/2)
    B(1.14,.03,.03,(0,PE+1.10,ZP+.03),W_);B(.03,1.14,.03,(0,PE+1.10,ZP+.03),W_)
    # the veranda: a row of columns joined by low arches
    xs=np.linspace(-12.75,12.75,9);yb=EV-(ZB-ZV-.22)*VS
    for x in xs:t.lathe([(r,y*(yb-.36)/2.42) for r,y in col],(x,0,ZV+.22),16,W_)
    B(2*X,.30,.20,(0,yb-.21,ZV+.22),W_)
    for a,b in zip(xs[:-1],xs[1:]):
        for e in(-1,1):
            c=a+.14 if e<0 else b-.14
            for i in range(4):B(.36,.05,.05,(c-e*(.10+.21*i),yb-.62+.30*np.sin((i+.5)/4*pi/2)**1.0,ZV+.22),W_,rz=-e*(1.05-.27*i))
    for x in xs:B(.09,.14,ZB-ZV-.3,(x,(EV+yb)/2-.16,(ZB+ZV)/2+.10),W_,rx=-np.arctan(VS))
    for x in(xs[0],xs[-1]):B(.20,yb-.1,.10,(x,yb/2,ZB-.05),W_)
    n=44
    for i in range(n):x=-X+2*X*(i+.5)/n;B(2*X/n-.012,.02,(ZB-ZV+.10)*np.hypot(1,VS),(x,(EV+yb)/2-.075,(ZB+ZV)/2+.10),W_,rx=-np.arctan(VS))
    B(2*X+.9,.12,.11,(0,EV-(ZB-ZV+.35)*VS-.03,ZV-.37),W_)
    # dormer windows, the lantern on the ridge with its weather vane
    for x in DX:
        y0=RY-DZ*SL;P=[(x-.52,y0+.22,DZ+.012),(x+.52,y0+.22,DZ+.012),(x+.52,y0+1.02,DZ+.012),(x-.52,y0+1.02,DZ+.012)];glass.append(('q',P))
        for u in(-.57,.57):B(.10,.92,.05,(x+u,y0+.62,DZ+.03),W_)
        for y in(.17,1.07):B(1.30,.10,.06,(x,y0+y,DZ+.03),W_)
        for u in(-.17,.17):B(.025,.80,.03,(x+u,y0+.62,DZ+.03),W_)
        B(1.04,.035,.035,(x,y0+.62,DZ+.03),W_);t.rake(x,DW+.22,y0+1.05+DW*.8,.8,DZ+.28,.16,.045)
    B(1.62,.08,1.62,(0,RY+.47,0),W_);B(1.70,.10,1.70,(0,RY+1.40,0),W_)
    for x in(-.66,.66):
        for z in(-.66,.66):B(.14,.90,.14,(x,RY+.94,z),W_)
    for i in range(9):y=RY+.56+.095*i;[B(1.2,.075,.014,(0,y,q*.64),W_,rx=q*.6) for q in(-1,1)];[B(.014,.075,1.2,(q*.64,y,0),W_,rz=-q*.6) for q in(-1,1)]
    B(1.1,.86,1.1,(0,RY+.92,0),'black');t.lathe([(0,0),(.05,0),(.03,.06),(.06,.12),(.03,.20),(.010,.26),(.010,1.0),(0,1.0)],(0,RY+2.30,0),10,'black');B(.86,.016,.016,(0,RY+3.02,0),'black');B(.016,.016,.86,(0,RY+2.86,0),'black')
    t.lathe([(.075*np.sin(q),.075-.075*np.cos(q)) for q in np.linspace(0,pi,9)],(0,RY+3.30,0),12,'brass');B(.20,.12,.012,(-.40,RY+3.02,0),'black');B(.12,.10,.012,(.44,RY+3.02,0),'black')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        x0,x1,z0,z1=q[2:6]
        if r in OUT or q[0] in('mech','show'):continue
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.14,.018,(x+p)/2,.07,.009)
                x=k
REG=dict(n='Pool and tennis club',model='Pool and tennis club with a club house',style='Club',look=1,after='grdn',heat="one(('regis',None))",tp="[('bt_hold',None)]",ent=['porch',0,7.0,0],
 note='In 1880 a club opened in Newport, Rhode Island, with grass courts, shady porches and walls of plain cedar shingles. A year later the first United States tennis championship was played on its lawn. Clubs all over the country borrowed the look.',
 hs=dict(sky='sky2',yr=1920,sz='Extra large',d='Three tennis courts, a big pool with six lanes, a splash pool for small children and a shingled club house with a deep veranda. Changing rooms, lockers, a racket shop and a kitchen are all yours to set up.'),
 lot="""n='Pool and tennis club',big=1,D=28.0,gy=.15,dx=-18.0,px=0,front=(0,8.6),drive=(19.0,3.2),ground='lawn',yard='club',lab=9.6,letter='mgreen',
  body=[(-13.0,13.0,-5.5,5.5)],flat=[(-3.7,3.7,5.4,8.0),(-13.0,13.0,-9.4,-5.4)],step=[],
  low=[(x-.13,x+.13,7.65,7.91,0,2.4) for x in(-3.45,-1.75,1.75,3.45)]+[(-12.75+3.1875*i-.13,-12.75+3.1875*i+.13,-9.31,-9.05,0,2.4) for i in range(9)],
  path=[(0,8.6),(0,6.8)],back=[(-2.7,-10.6),(-2.7,-8.6),(-2.7,-6.6)],wstep=[(-3.7,3.7,7.95,8.35),(-13.0,13.0,-9.8,-9.35)],edge=[(-13.0,13.0,-5.5,5.5),(-3.72,3.72,5.4,8.02),(-13.02,13.02,-9.42,-5.4)],
  lamps=[(0,6.8,2.5,.8),(-8,-7.2,2.4,.7),(0,-7.2,2.4,.7),(8,-7.2,2.4,.7)],park=[('car_suv',-9.1,12.2,'#33533f',0,.0),('car_hatch',6.5,12.2,'#c9483c',0,.0),('car_sedan',11.7,12.2,'#e9e6de',0,.0)]""",
 yard="""('tc_p25',.3,-18.6,0),('tc_kid',7.4,-29.4,0),('tc_sli',.6,-29.6,P/2),*[('tc_net',-33.2,-33.4+15.667*(i+.5),P/2) for i in range(3)],*[('tc_ump',-33.2,-33.4+15.667*(i+.5)+7.25,P) for i in range(3)],*[('tc_ben',-29.4,-33.4+15.667*(i+.5)+7.1,P) for i in range(3)],('tc_crt',-20.2,8.4,.3),('tc_mch',-46.6,-9.8,P/2),('tc_lfg',.4,-10.4,P),('tc_lfg',2.6,-26.4,P),
  *[('slounge',x,-27.2,P) for x in(-14.6,-13.5,-11.6,-10.5)] ,*[('tc_cab',x,-31.2,0) for x in(-10.4,-6.6)],('tc_umb',-12.55,-28.4,0) if 0 else ('umbp',-12.55,-27.0,0),('tc_sho',14.1,-11.2,-P/2),('tc_tow',12.6,-10.35,0),('tc_flo',-15.4,-17.8,P/2),('tc_flo',-15.4,-2.0,P/2),('gmetr',13.35,-1.0,P/2),('acout',13.5,1.4,P/2),('acout',13.5,3.0,P/2),('binga',-13.45,-3.4,-P/2),('binre',-13.45,-2.6,-P/2),('binco',-13.45,-1.8,-P/2),('pk_ben',-14.9,3.2,P/2),('bikek',-14.4,7.4,0),('lantp',-2.3,9.0,0),('lantp',2.3,9.0,0),('pk_ben',3.9,-26.5 if 0 else -32.4,0)""")
