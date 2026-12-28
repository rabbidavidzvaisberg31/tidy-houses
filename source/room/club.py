"""The club house of a pool and tennis club: gray cedar shingles and white trim, a big room open to a deep veranda on the pool side, changing rooms, a racket shop, a kitchen and a pump room; a glass walk leads to the spa, which ends in a round tower. Our own design in the shingle manner of the American seaside clubs of the 1880s."""
import numpy as np,make as K,vic
from math import pi
from ext import *
OAK=(.62,.46,.30);TIL=(.66,.70,.70);CON=(.55,.54,.51);DEK=(.52,.46,.38);G=0;GY=-.15;EXT=9;WOOD='white';H1=2.9
R=lambda i,n,x0,x1,z0,z1,fc,yaw,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,G,h)
A,B_,ZB_,ZF_=-12.86,12.86,-5.36,5.36;ZL,ZH=.58,.70
# the spa: a second building of the same section, with a round room at its far end
XA,XE=16.6,34.2;S0,S1=XA+.14,XE-.14;HT=2.6;CX=XE+.055+HT;TH=3.4;PC=19.2;PW=2.2
PLAN=dict(H=H1,tx=.075,u0=.73,hdri='je_gray_park',style='club',rail='white',ground=1,gy=GY,lot=[6,-4,42,30],path=[0,0,9.5],foot=[0,-1.2,14.0,8.2],rooms=[
 R('foyer','Lobby',-3.6,3.6,ZH,ZF_,OAK,0),R('lounge','Club room',-6.0,6.0,ZB_,ZL,OAK,.2),R('kitchen','Club kitchen',A,-6.12,ZB_,ZL,TIL,.4),R('shop','Racket shop',-8.2,-3.72,ZH,ZF_,OAK,.35),R('office','Office',A,-8.32,ZH,ZF_,OAK,.35),
 R('chang','Changing room',3.72,8.2,ZH,ZF_,TIL,-.3),R('show','Showers',8.32,B_,ZH,ZF_,TIL,-.3),R('bath','Washroom',6.12,9.2,ZB_,ZL,TIL,-.2),R('mech','Pump room',9.32,B_,ZB_,ZL,CON,-.3),
 R('porch','Front porch',-3.7,3.7,ZF_+.14,8.0,DEK,0,2.9),R('deck','Veranda',-13.0,13.0,-9.4,ZB_-.14,DEK,pi,2.75),
 R('link','Glass walk',13.04,XA-.04,1.9,3.5,TIL,-pi/2,2.5),R('srec','Spa reception',S0,21.6,-.62,ZF_,OAK,-.4),R('smas','Massage room',21.72,25.7,ZH,ZF_,OAK,.2),R('sfac','Treatment room',25.82,29.7,ZH,ZF_,OAK,.2),R('sfoot','Foot bath room',29.82,S1,ZH,ZF_,TIL,.2),
 R('shal','Spa hall',21.72,S1,-.62,ZL,OAK,-pi/2),R('schang','Spa changing room',S0,21.6,-3.2,-.74,TIL,.3),R('swc','Spa washroom',S0,18.9,ZB_,-3.32,TIL,-.3),R('smech','Steam and heat room',19.02,21.6,ZB_,-3.32,CON,.3),
 R('water','Water hall',21.72,29.2,ZB_,-.74,TIL,-.3),R('sauna','Sauna',29.32,32.0,-2.95,-.74,(.80,.62,.42),-.4,2.35),R('steam','Steam room',29.32,32.0,ZB_,-3.07,TIL,-.4,2.5),R('srain','Rain showers',32.12,S1,ZB_,-.74,TIL,.2),
 R('relax','Round quiet room',CX-HT,CX+HT,-HT,HT,OAK,-pi/2,TH),R('sporch','Spa porch',PC-PW,PC+PW,ZF_+.14,7.6,DEK,0,2.9),R('sterr','Spa terrace',18.9,34.1,-12.2,ZB_-.14,DEK,pi,3.0)],
 win=[(0,2,-2.95,-1.65,.75,2.45,3),(0,2,1.65,2.95,.75,2.45,3),(1,0,-.75,.75,.75,2.50,4),(1,0,-5.55,-4.75,.75,2.50,2),(1,0,4.75,5.55,.75,2.50,2),
  (2,1,-4.4,-2.9,1.10,2.45,3),(2,1,-1.6,-.4,1.10,2.45,2),(2,0,-9.2,-7.2,1.10,2.45,4),(4,1,1.9,4.1,.80,2.45,4),(4,2,-11.6,-9.6,.80,2.45,4),(3,2,-6.9,-5.1,.80,2.45,4),
  (5,2,5.2,6.8,1.70,2.45,3),(6,2,9.6,11.6,1.70,2.45,4),(6,3,4.05,5.05,1.70,2.45,2),(8,3,-3.6,-2.6,1.55,2.45,2)]
  +[(11,w,a,b,.30,2.30,2) for w in(0,2) for a,b in((13.25,14.70),(14.90,16.35))]+[(12,2,17.1,17.9,.80,2.45,2),(12,2,20.5,21.3,.80,2.45,2),(13,2,22.8,24.6,1.0,2.45,3),(14,2,26.85,28.65,1.0,2.45,3),(15,2,30.9,33.0,.80,2.45,4),(15,3,3.55,4.85,.80,2.45,3),
  (17,1,-2.6,-1.4,1.70,2.45,2),(18,1,-4.8,-4.0,1.55,2.45,2),(20,0,22.0,22.95,1.70,2.50,2),(20,0,24.9,25.9,.75,2.50,2),(23,0,32.5,33.7,1.70,2.45,2)]
  +[(24,w,c-.5,c+.5,.45,2.75,2) for w in(0,2) for c in(CX,CX+1.68)]+[(24,3,c-.5,c+.5,.45,2.75,2) for c in(-1.68,0,1.68)],
 doors=[(0,9,-1.0,1.0,2.35),(0,1,-1.1,1.1,2.35),(1,10,-3.65,-1.75,2.35),(1,10,1.75,3.65,2.35),(1,2,-3.0,-2.1,2.1),(2,10,-11.8,-10.9,2.1),(0,3,2.2,3.1,2.1),(3,4,2.2,3.1,2.1),(0,5,4.2,5.1,2.1),(5,6,2.2,3.1,2.1),(1,7,-2.2,-1.3,2.1),(7,10,7.2,8.1,2.1),(8,10,10.4,11.9,2.1),
  (6,11,2.25,3.15,2.1),(11,12,2.25,3.15,2.1),(12,25,PC-.85,PC+.85,2.25),(12,16,-.46,.42,2.1),(12,17,20.1,21.0,2.1),(17,18,17.4,18.25,2.1),(17,20,-2.4,-1.5,2.1),(16,13,23.2,24.1,2.1),(16,14,27.3,28.2,2.1),(16,15,31.4,32.3,2.1),(16,20,24.6,26.2,2.3),
  (20,21,-2.4,-1.55,2.0),(20,22,-4.7,-3.85,2.0),(22,23,-4.7,-3.85,2.0),(16,23,32.6,33.45,2.1),(16,24,-.47,.43,2.1),(20,26,26.8,28.5,2.35),(19,26,19.7,20.6,2.1)],
 out={9:(5,),10:(5,),25:(5,),26:(5,)},bare=[],sky=[],stairs=[],round={24:dict(flat=.75)})
X=13.0;ZB,ZF=-5.5,5.5;ZP=8.0;ZV=-9.4;EV=3.05;SL=.62;RY=EV+ZF*SL;OV=.6;PX=3.7;GS=.78;PE=3.02;PR=PE+PX*GS;VS=.17;DX=(-8.4,8.4);DW=.92;DZ=4.3
TY,TS=3.62,1.12   # the tower: its eaves and the slope of its roof
def planes(PL,wins,doors,tw):
    s=Shell(PL,wins,list(doors)+[(3,2.25,3.15,0,2.1,X),(1,2.25,3.15,0,2.1,XA),(3,-.47,.43,0,2.1,XE)],EXT);W=s.wall
    # the spa
    for w,a,b,at in((0,XA,XE,ZB),(2,XA,XE,ZF),(1,ZB,ZF,XA),(3,ZB,ZF,XE)):W(w,3,a,b,GY,-.03,at);W(w,0,a,b,-.03,EV,at)
    for w,at in((1,XA),(3,XE)):W(w,1,ZB,ZF,EV,RY,at,[(0,RY-EV),(2*ZF,RY-EV),(ZF,0)])
    c=np.hypot(1,SL);g=ZF+OV;e=.45
    for x0,x1,r in((XA-e,PC-PW-.02,g),(PC-PW-.02,PC+PW+.02,ZF),(PC+PW+.02,XE+e,g)):s.slope((x0,RY,0),(1,0,0),x1-x0,(0,-r*SL,r),r*c,(0,1,SL))
    s.slope((XA-e,RY,0),(1,0,0),XE-XA+2*e,(0,-g*SL,-g),g*c,(0,1,-SL));s.gable_z(PC-PW,PC+PW,1.0,7.6,PE,GS,.40,.40,walls=(2,))
    [tw.wall(24,m_,a_,b_,(.8,.8,.8),k_,o_) for m_,a_,b_ in((3,GY,-.03),(0,-.03,TY)) for k_,o_ in(((0,2,3),.14),((1,),.09))];tw.cone(CX,0,float(np.hypot(HT,.75))+.14+.34,TY+.02,TS,28)
    for w,a,b,at in((2,PC-PW,PC+PW,7.6),(1,ZF,7.6,PC-PW),(3,ZF,7.6,PC+PW),(0,18.9,34.1,-12.2),(1,-12.2,ZB,18.9),(3,-12.2,ZB,34.1)):W(w,3,a,b,GY,-.03,at)
    # the glass walk between the two
    for w,at in((0,1.76),(2,3.64)):W(w,3,X,XA,GY,-.03,at);W(w,0,X,XA,-.03,2.62,at)
    for q in(-1,1):s.slope((X,2.62+1.28*.62,2.7),(1,0,0),XA-X,(0,-1.28*.62,q*1.28),1.28*np.hypot(1,.62),(0,1,q*.62))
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
    # the spa: corner boards, gable boards, its porch, the tower's band and finial, an arbor on the terrace
    for x,q0 in((XA,-1),(XE,1)):
        for z in(ZB,ZF):B(.16,EV-.05,.16,(x,EV/2,z),W_)
        B(.05,.22,2*ZF,(x+q0*.02,EV-.12,0),W_) if q0<0 else [B(.05,.22,ZF-2.8,(x+.02,EV-.12,q*(ZF+2.8)/2),W_) for q in(-1,1)]
        for q in(1,-1):l=(ZF+OV)*np.hypot(1,SL);B(.05,.22,l,(x+q0*.46,RY-(ZF+OV)*SL/2-.07,q*(ZF+OV)/2),W_,rx=q*np.arctan(SL))
        B(.10,.10,.60,(x+q0*.12,RY-.55,0),W_)
    B(XE-XA+.9,.13,.12,((XA+XE)/2,EV-OV*SL-.05,-ZF-OV-.03),W_)
    for a,b in((XA-.45,PC-PW-.42),(PC+PW+.42,XE+.45)):B(b-a,.13,.12,((a+b)/2,EV-OV*SL-.05,ZF+OV+.03),W_)
    for x in(PC-PW+.2,PC+PW-.2):t.lathe(col,(x,0,7.38),16,W_);B(.22,.50,7.6-ZF,(x,2.67,(7.6+ZF)/2),W_)
    B(2*PW,.50,.22,(PC,2.67,7.44),W_);B(2*PW+.1,.06,.34,(PC,2.95,7.50),W_);B(2*PW-.2,.03,7.6-ZF,(PC,2.925,(7.6+ZF)/2),W_);t.rake(PC,PW+.40,PE+PW*GS,GS,8.0,.24,.06)
    RT=float(np.hypot(HT,.75))+.14
    for y0,h_,r_ in((2.98,.14,.03),(TY-.16,.17,.05),(TY-.02,.05,.32)):t.lathe([(RT-.02,y0),(RT+r_,y0),(RT+r_,y0+h_),(RT-.02,y0+h_)],(CX,0,0),40,W_)
    yt=TY+.02+(RT+.34)*TS;t.lathe([(0,-.10),(.14,-.10),(.10,.02),(.05,.08),(.09,.18),(.05,.27),(.015,.36),(.012,.95),(0,.95)],(CX,yt,0),14,'black');t.lathe([(.07*np.sin(q),.07-.07*np.cos(q)) for q in np.linspace(0,pi,9)],(CX,yt+.93,0),12,'brass')
    for x in(X+.02,XA-.02):[B(.08,2.6,.12,(x,1.3,z),W_) for z in(1.74,3.66)]
    for q in(-1,1):B(XA-X,.10,.09,((X+XA)/2,2.62-.38*.62+.02,2.7+q*1.30),W_)
    for x in np.linspace(22.0,31.2,5):   # the arbor
        B(.14,2.45,.14,(x,1.225,-8.5),W_);B(.07,.16,3.5,(x,2.70,-7.0),W_)
    B(9.7,.18,.09,(26.6,2.53,-8.5),W_)
    for z in np.arange(-8.5,-5.6,.42):B(9.9,.05,.06,(26.6,2.80,z),W_)
    for w,x0,x1,z in((2,-PX,PX,ZP),(0,-X,X,ZV),(2,PC-PW,PC+PW,7.6),(0,18.9,34.1,-12.2)):B(x1-x0+.06,.075,.03,((x0+x1)/2,-.042,z+(w-1)*.015),W_)   # the boards round the open floors
    for q0,z0,z1,x in((-1,ZF,ZP,-PX),(1,ZF,ZP,PX),(-1,ZV,ZB,-X),(1,ZV,ZB,X),(-1,ZF,7.6,PC-PW),(1,ZF,7.6,PC+PW),(-1,-12.2,ZB,18.9),(1,-12.2,ZB,34.1)):B(.03,.075,z1-z0,(x+q0*.015,-.042,(z0+z1)/2),W_)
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
 hs=dict(sky='sky2',yr=1920,sz='Extra large',d='Three tennis courts, two pickleball courts, a big pool with six lanes, a splash pool for small children and a shingled club house with a deep veranda. Its spa has a sauna, a steam room, a cold plunge, a warm tub, massage rooms and a round quiet room.'),
 lot="""n='Pool and tennis club',big=1,D=28.0,gy=.15,dx=-6.0,px=0,front=(0,8.6),drive=(19.0,3.2),ground='lawn',yard='club',lab=9.8,letter='mgreen',
  body=[(-13.0,13.0,-5.5,5.5),(12.9,16.7,1.76,3.64),(16.6,34.2,-5.5,5.5),(34.2,39.6,-1.9,1.9),(35.0,38.7,-2.8,2.8)],flat=[(-3.7,3.7,5.4,8.0),(-13.0,13.0,-9.4,-5.4),(17.0,21.4,5.4,7.6),(18.9,34.1,-12.2,-5.4)],step=[],
  low=[(x-.13,x+.13,7.65,7.91,0,2.4) for x in(-3.45,-1.75,1.75,3.45)]+[(-12.75+3.1875*i-.13,-12.75+3.1875*i+.13,-9.31,-9.05,0,2.4) for i in range(9)]+[(x-.13,x+.13,7.25,7.51,0,2.4) for x in(17.2,21.2)]+[(x-.07,x+.07,-8.57,-8.43,0,2.4) for x in(22.0,24.3,26.6,28.9,31.2)],
  path=[(0,8.6),(0,6.8)],back=[(-2.7,-10.6),(-2.7,-8.6),(-2.7,-6.6)],wstep=[(-3.7,3.7,7.95,8.35),(-13.0,13.0,-9.8,-9.35),(17.0,21.4,7.55,7.95),(18.9,34.1,-12.6,-12.15)],edge=[(-13.0,13.0,-5.5,5.5),(-3.72,3.72,5.4,8.02),(-13.02,13.02,-9.42,-5.4),(12.9,16.7,1.76,3.64),(16.6,34.2,-5.5,5.5),(16.98,21.42,5.4,7.62),(18.88,34.12,-12.22,-5.4),(34.1,39.7,-1.6,1.6),(35.2,38.5,-2.85,2.85)],
  lamps=[(0,6.8,2.5,.8),(-8,-7.2,2.4,.7),(0,-7.2,2.4,.7),(8,-7.2,2.4,.7),(19.2,6.6,2.5,.7),(26.6,-7.2,2.4,.7)],park=[('car_suv',-9.1,12.2,'#33533f',0,.0),('car_hatch',6.5,12.2,'#c9483c',0,.0),('car_sedan',11.7,12.2,'#e9e6de',0,.0),('car_esedan',26.5,12.2,'#b9c4c9',0,.0)]""",
 yard="""('tc_p25',.3,-18.6,0),('tc_kid',7.4,-29.4,0),('tc_sli',.6,-29.6,P/2),*[('tc_net',-33.2,-33.4+15.667*(i+.5),P/2) for i in range(3)],*[('tc_ump',-33.2,-33.4+15.667*(i+.5)+7.25,P) for i in range(3)],*[('tc_ben',-29.4,-33.4+15.667*(i+.5)+7.1,P) for i in range(3)],('tc_crt',-20.2,8.4,.3),('tc_mch',-46.6,-9.8,P/2),('tc_lfg',.4,-10.4,P),('tc_lfg',2.6,-26.4,P),
  *[('slounge',x,-27.2,P) for x in(-14.6,-13.5,-11.6,-10.5)] ,*[('tc_cab',x,-31.2,0) for x in(-10.4,-6.6)],('tc_umb',-12.55,-28.4,0) if 0 else ('umbp',-12.55,-27.0,0),('tc_sho',14.1,-11.2,-P/2),('tc_tow',12.6,-10.35,0),('tc_flo',-15.4,-17.8,P/2),('tc_flo',-15.4,-2.0,P/2),('gmetr',13.35,-1.0,P/2),('acout',13.5,-2.6,P/2),('acout',13.5,-4.2,P/2),('binga',-13.45,-3.4,-P/2),('binre',-13.45,-2.6,-P/2),('binco',-13.45,-1.8,-P/2),('pk_ben',-14.9,3.2,P/2),('bikek',-14.4,7.4,0),('lantp',-2.3,9.0,0),('lantp',2.3,9.0,0),('pk_ben',3.9,-32.4,0),('pb_net',-40.9,-42.9,P/2),('pb_net',-21.9,-42.9,P/2),('pb_bsk',-32.6,-47.4,.3),('pb_scr',-31.4,-38.3,P),('tc_ben',-36.4,-38.3,P),('tc_ben',-26.6,-38.3,P),('tc_flo',-31.4,-48.95,0),('pk_ben',28.2,-17.7,0) if 0 else ('pk_ben',38.0,-26.4,-P/2),('pk_ben',18.4,-26.4,P/2),('pk_ben',4.6,-39.2,P),('binga',34.55,1.0,P/2) if 0 else ('acout',16.0,-4.4,-P/2),('lantp',18.0,8.7,0),('lantp',20.4,8.7,0)""")
