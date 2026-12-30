"""A recreation center in Oregon as it might have been built in 2020: a timber hall under one long curved roof with a running track hung round it, a climbing hall, squash courts, studios, and a bowling alley below. Our own design in glued timber; it copies no building."""
import numpy as np,make as K,vic
from math import pi,sin,cos,tan,asin,sqrt
from ext import *
MAP=(.74,.60,.42);RUB=(.36,.38,.40);TIL=(.62,.65,.66);CON=(.52,.52,.50);OAK=(.66,.52,.36);BLU=(.30,.42,.52);G=0;BLOCKS=True;WOOD='oak';GY=-.08
H1,H2,H=3.80,3.30,3.80;U=4.20;LD=U/2;YB=-3.90;HB=3.45;LB=YB/2;TOPR=U+H2;HC=10.8;TIM='oak#ffefdc';TIN=TIM   # floors, half landings, the basement, the climbing hall; the color of glued timber
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
XL,XM=-31.5,1.52;CX0,CX1=-29.0,-1.0;CZ=9.4;ZF=12.02;ZB=-ZF;XR=36.5;XE=33.78
CC=(CX0+CX1)/2;OR=(17.5**2+4.2**2)/8.4;OY=12.25-OR;IR=OR-.55;HV=OY+IR   # the curved roof: its outer and inner circle, the crown inside
SX0,SX1,SMA,SMB=11.12,14.46,12.72,12.86;EX0,EX1,EMA,EMB=33.90,36.50,35.13,35.27;SZ0,SZ1,LZ0=-5.63,-2.27,-7.40;EL0=-7.10   # the main stair and the enclosed one: two flights beside each other, the half landing behind
LX,LZ=14.15,1.09;cell=lambda i,y,h:R(i,'Elevator',LX-.97,LX+.97,LZ-.97,LZ+.97,OAK,pi,y,h)
UH,FR=(-2.15,0.),(4.42,ZF)
ROOMS=[R('vest','Entrance',1.64,11.0,8.90,ZF,CON,0),R('court','Big gym',CX0,CX1,-CZ,CZ,MAP,pi/2,G,HV),R('sf','Gym front row',XL,XM,9.52,ZF,MAP,pi),R('sb','Bleachers',XL,XM,ZB,-9.52,MAP,0),R('sl','Ball and net store',XL,-29.12,-CZ,CZ,MAP,-pi/2),R('sr','Gym entrance',-.88,XM,-CZ,CZ,MAP,pi/2),
 R('lob','Lobby',1.64,8.76,-4.0,8.78,CON,0,G,TOPR),R('desk','Front desk',8.88,11.0,-4.0,8.78,CON,pi/2),R('climb','Climbing hall',1.64,11.0,ZB,-4.12,RUB,0,G,HC),R('gear','Climbing gear room',SX0,SX1,ZB,-7.52,CON,.4),
 R('st','Main stair',SX0,SX1,SZ0,SZ1,CON,pi,YB,TOPR-YB),R('sq1','Squash court one',14.58,20.98,ZB,SZ1,MAP,0,G,TOPR),R('sq2','Squash court two',21.10,27.50,ZB,SZ1,MAP,0,G,TOPR),R('gymn','Gymnastics room',27.62,XE,ZB,SZ1,BLU,0,G,TOPR),
 R('cor','Long hall',SX0,XE,*UH,CON,-pi/2),R('off','Office and first aid',SX0,13.06,.12,4.30,CON,.3),cell('c1',G,H1),R('cha','Changing room one',15.24,19.30,.12,4.30,TIL,.4),R('chb','Changing room two',19.42,23.48,.12,4.30,TIL,-.4),R('fam','Family changing room',23.60,27.50,.12,4.30,TIL,.3),
 R('cafe','Juice bar',SX0,20.0,*FR,CON,pi+.4),R('game','Games room',20.12,27.50,*FR,OAK,pi-.4),R('kids','Children’s play and craft room',27.62,XR,.12,ZF,OAK,pi-.4),R('es','Exit stair',EX0,EX1,SZ0,SZ1,CON,pi,YB,TOPR-YB),R('pl','Side exit',EX0,EX1,*UH,CON,-pi/2),
 R('sl0','Lower half landing',SX0,SX1,LZ0,-5.75,CON,pi,LB,3.6),R('sl1','Upper half landing',SX0,SX1,LZ0,-5.75,CON,pi,LD,TOPR-LD),R('hl0','Exit stair, lower landing',EX0,EX1,EL0,-5.75,CON,pi,LB,3.6),R('hl1','Exit stair, upper landing',EX0,EX1,EL0,-5.75,CON,pi,LD,TOPR-LD),
 R('trf','Running track, front',XL,XM,9.52,ZF,RUB,pi/2,U,H2),R('trb','Running track, back',XL,XM,ZB,-9.52,RUB,pi/2,U,H2),R('trl','Running track, far end',XL,-29.12,-CZ,CZ,RUB,pi,U,H2),R('trr','Running track, near end',-.88,XM,-CZ,CZ,RUB,0,U,H2),
 R('brid','Bridge over the entrance',1.64,11.0,8.90,ZF,CON,pi/2,U,H2),R('ugal','Lobby balcony',8.88,11.0,-4.0,8.78,CON,pi/2,U,H2),R('uh','Upper hall',SX0,XE,*UH,CON,-pi/2,U,H2),R('pasu','Water station',SX0,13.06,.12,4.30,CON,pi,U,H2),cell('c2',U,H2),
 R('bathu','Upstairs bathrooms',15.24,19.30,.12,4.30,TIL,.4,U,H2),R('spin','Cycling room',19.42,27.50,.12,4.30,RUB,.3,U,H2),R('fit','Weights and cardio room',SX0,27.50,*FR,RUB,pi-.4,U,H2),R('dance','Dance studio',27.62,XR,*FR,MAP,pi-.4,U,H2),R('yoga','Yoga and mat room',27.62,XR,.12,4.30,OAK,-pi/2,U,H2),R('pl2','Upper side hall',EX0,EX1,*UH,CON,-pi/2,U,H2),
 R('porch','Front terrace',1.40,20.2,ZF+.16,15.4,CON,.1,G,3.6),R('estep','Side exit step',XR+.16,38.1,-2.35,.20,CON,-pi/2,G,3.0),R('terr','Back terrace',-31.6,11.1,-15.6,ZB-.16,CON,pi,G,3.6)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['porch'];r_=IX.get
d=lambda a,b,p,q,h:(r_(a),r_(b),p,q,h)
BAY=[-26.0,-20.5,-15.0,-9.5,-4.0];BW=2.30;EB=[(-8.95,-5.20),(-4.50,-.45),(.45,4.50),(5.20,8.95)]   # the openings between the gym and what lies round it: five long ways, four at the ends
FB=[(11.45,15.15),(15.45,19.15),(19.45,23.15),(23.45,27.15)];GB=[(-3.75,-.40),(.10,3.60),(4.10,8.40)]
DOORS=[d('vest','porch',4.35,6.25,2.45),d('vest','lob',4.35,6.25,2.45),d('sr','lob',2.10,4.00,2.45),d('lob','climb',2.30,8.10,6.8),d('climb','gear',-10.6,-8.6,2.4),d('desk','off',1.70,2.65,2.15),
 d('cor','sq1',17.35,18.25,2.15),d('cor','sq2',23.85,24.75,2.15),d('cor','gymn',29.80,31.60,2.40),d('cor','c1',LX-.46,LX+.46,2.15),d('cor','cha',16.75,17.75,2.15),d('cor','chb',20.95,21.95,2.15),d('cor','fam',25.0,26.05,2.15),
 d('game','kids',9.40,10.40,2.15),d('cor','kids',29.0,30.8,2.40),d('cor','pl',-1.60,-.55,2.15),d('pl','estep',-1.60,-.55,2.15),d('cafe','porch',16.30,18.10,2.45),d('sb','terr',-10.45,-8.55,2.45),d('sb','terr',-21.45,-19.55,2.45),d('climb','terr',2.6,4.4,2.45),
 d('ugal','fit',5.20,7.00,2.45),d('uh','c2',LX-.46,LX+.46,2.15),d('uh','bathu',16.75,17.75,2.15),d('uh','spin',22.60,23.60,2.15),d('uh','yoga',29.0,30.8,2.40),d('yoga','dance',34.4,35.4,2.15),d('fit','dance',5.10,6.10,2.15),d('uh','pl2',-1.60,-.55,2.15)]
OPEN=[(r_(a),r_('court'),c-BW,c+BW,3.25) for a in('sf','sb') for c in BAY]+[(r_(a),r_('court'),p,q,3.25) for a in('sl','sr') for p,q in EB]+[(r_(a),r_(b),*k,3.25) for a in('sf','sb') for b,k in(('sl',(-31.30,-29.32)),('sr',(-.68,1.32)))]
OPEN+=[(r_(a),r_(b),*k,3.0) for a in('trf','trb') for b,k in(('trl',(-31.44,-29.18)),('trr',(-.82,1.46)))]+[(r_('lob'),r_('desk'),p,q,3.2) for p,q in GB]+[d('desk','cor',-2.05,-.10,2.9),d('desk','cafe',5.10,8.30,2.9),d('desk','climb',9.10,10.80,2.9),d('cafe','game',5.30,8.60,2.9),d('vest','desk',9.10,10.80,2.9),
 d('brid','trf',9.75,11.80,2.7),d('brid','ugal',9.05,10.85,2.7),d('ugal','uh',-2.05,-.10,2.7),d('uh','pasu',11.30,12.90,2.7),d('pasu','fit',11.30,12.90,2.7),d('brid','fit',9.50,11.40,2.7)]
DOORS+=OPEN
w_=lambda n,w,a,b,lo,hi,k=1:(r_(n),w,a,b,lo,hi,k)
WIN=[w_('sf',2,c-BW,c+BW,.05,3.50,3) for c in BAY]+[w_('trf',2,c-BW,c+BW,.55,3.05,3) for c in BAY]+[w_('trb',0,c-BW,c+BW,.90,3.05,3) for c in BAY]+[w_('trl',1,p,q,.90,3.05,2) for p,q in EB]+[w_('sl',1,p,q,2.05,3.45,2) for p,q in EB]
WIN+=[w_('vest',2,1.90,4.05,.05,3.50,1),w_('vest',2,6.55,10.75,.05,3.50,2),w_('vest',2,4.35,6.25,2.60,3.50,1),w_('brid',2,1.90,6.20,.05,3.15,3),w_('brid',2,6.45,10.75,.05,3.15,3)]
WIN+=[w_('fit',2,p,q,.05,3.10,2) for p,q in FB]+[w_('cafe',2,11.45,15.95,.05,3.45,3),w_('cafe',2,18.45,19.75,.05,3.45,1),w_('cafe',2,16.30,18.10,2.60,3.45,1),w_('game',2,20.45,23.60,.55,3.45,2),w_('game',2,23.95,27.10,.55,3.45,2)]
WIN+=[w_('kids',2,p,q,.45,3.30,2) for p,q in((28.05,30.60),(30.90,33.45),(33.75,36.15))]+[w_('kids',3,p,q,.45,3.30,2) for p,q in((1.10,4.10),(4.60,7.60),(8.30,11.70))]+[w_('dance',2,28.05,31.95,.05,3.10,3),w_('dance',2,32.25,36.15,.05,3.10,3),w_('dance',3,4.85,8.10,.05,3.10,2),w_('dance',3,8.40,11.65,.05,3.10,2),w_('yoga',3,.60,3.90,.05,3.10,2)]
WIN+=[w_('gymn',0,28.10,33.30,4.40,7.00,3),w_('gymn',3,-11.6,-7.7,1.40,3.40,3),w_('es',3,-5.15,-2.75,4.9,11.1,2),w_('gear',0,11.75,13.85,1.30,2.70,2),w_('climb',0,8.85,10.70,.05,10.2,1)]
WIN+=[w_('climb',2,p,q,8.75,10.35,2) for p,q in((1.95,4.70),(4.95,7.70),(7.95,10.70))]+[w_('climb',3,p,q,8.75,10.35,2) for p,q in((-11.6,-8.2),(-7.9,-4.5))]
OV=2.95
OVER=[(r_(n),r_('court'),c-BW,c+BW,U,U+OV) for n in('trf','trb') for c in BAY]+[(r_(n),r_('court'),p,q,U,U+OV) for n in('trl','trr') for p,q in EB]+[(r_('ugal'),r_('lob'),p,q,U,U+OV) for p,q in GB]+[(r_('ugal'),r_('climb'),9.10,10.80,U,U+OV)]
OVER+=[(r_('brid'),r_('lob'),2.0,8.40,U,U+OV),(r_('trr'),r_('lob'),-.60,3.40,U,U+OV),(r_('trr'),r_('lob'),4.20,8.20,U,U+OV),(r_('uh'),r_('sq1'),14.95,20.60,U,U+2.70),(r_('uh'),r_('sq2'),21.45,27.15,U,U+2.70),(r_('uh'),r_('gymn'),28.0,33.40,U,U+2.70)]
def two(tall,x0,xa,xb,x1,low,up,l0,l1):   # the openings of a stair with two flights side by side
    e=.02;return [(r_(low),r_(tall),x0+e,x1-e,G,2.9,1),(r_(up),r_(tall),x0+e,xa,U,U+2.70,1),(r_(up),r_(tall),xb,x1-e,U,U+2.70),(r_(l0),r_(tall),x0+e,x1-e,LB,LB+3.0,1),(r_(l1),r_(tall),x0+e,x1-e,LD,LD+3.0,1)]
OVER+=two('st',SX0,SMA,SMB,SX1,'cor','uh','sl0','sl1')+two('es',EX0,EMA,EMB,EX1,'pl','pl2','hl0','hl1')
def fl(a,b,x0,x1,s,y0,y1):return dict(a=r_(a),b=r_(b),x0=x0,x1=x1,z0=SZ0,z1=SZ1,ax=1,s=s,n=11 if y0<0 else 12,ys=[y0,y1],rw=1)
STAIRS=[fl('st','sl0',SMB,SX1,-1,YB,LB),fl('st','cor',SX0,SMA,1,LB,G),fl('st','sl1',SMB,SX1,-1,G,LD),fl('st','uh',SX0,SMA,1,LD,U),fl('es','hl0',EMB,EX1,-1,YB,LB),fl('es','pl',EX0,EMA,1,LB,G),fl('es','hl1',EMB,EX1,-1,G,LD),fl('es','pl2',EX0,EMA,1,LD,U)]
# the curved ceiling of the gym: eleven flat strips, the one in the middle of glass
NS=11;TV=asin(14.0/IR);ANG=[(k-NS//2)*2*TV/NS for k in range(NS)];VP=[(-tan(a),0.,tan(a)*CC+IR/cos(a)+OY) for a in ANG]
SKY=(3.9,6.5,-2.6,7.4)   # the skylight over the lobby
PLAN=dict(H=H,tx=.075,u0=.73,hdri='je_gray_park',style='recre',midrail=False,rail='black',gallery=dict(court='recrt',lob='recre',climb='recre',sq1='recre',sq2='recre',gymn='recrt',st='recre',es='fires'),waybar='oak',ground=1,gy=GY,lot=[2,0,48,22],path=[5.3,0,17],foot=[2.5,0,35.0,16.0],clip=99.,cliptop=.02,rooms=ROOMS,win=WIN,doors=DOORS,over=OVER,out={i:(5,) for i in range(EXT,EXT+3)},bare=[],sky=[(r_('lob'),*SKY)],stairs=STAIRS,
 vault={r_('court'):dict(p=VP,open=[NS//2])})
import base as Bs
Bs.cellar(PLAN,[('bcor','Lower hall',.32,XE,*UH,CON,-pi/2,'plain'),('bowl','Bowling alley',-28.4,.20,-4.10,4.10,MAP,pi/2,'fin'),('party','Party room',.32,11.0,.12,7.50,OAK,.3,'fin'),('mech','Boiler and pump room',.32,11.0,ZB,SZ1,CON,.5,'conc'),('seas','Season store',14.58,27.50,ZB,SZ1,CON,.5,'conc'),
 ('bathb','Lower bathrooms',15.24,19.30,.12,4.30,TIL,.4,'plain'),('work','Skate and bike workshop',19.42,27.50,.12,6.0,CON,-.4,'plain'),('c0','Elevator',LX-.97,LX+.97,LZ-.97,LZ+.97,OAK,pi,'plain'),('pb','Foot of the exit stair',EX0,EX1,*UH,CON,-pi/2,'plain')],
 [(1,0,-1.95,-.15,2.60),(1,2,.70,3.60,2.60),(0,2,3.2,6.6,2.60),(0,3,8.55,9.55,2.15),(0,4,16.6,18.4,2.40),(0,5,16.75,17.75,2.15),(0,6,22.5,24.3,2.40),(0,7,LX-.46,LX+.46,2.15),(0,8,-1.60,-.55,2.15)],dict(b=0),y=YB,h=HB)
PLAN['stairs'].pop();IX.update({q[0]:i for i,q in enumerate(PLAN['rooms'])})
PLAN['over']+=[(IX['bcor'],r_('st'),SX0+.02,SX1-.02,YB,YB+2.9,1),(IX['pb'],r_('es'),EX0+.02,EX1-.02,YB,YB+2.9,1)]
SPAN=[U,G,YB];PLAN['lift']=dict(cx=LX,cz=LZ,r=.95,a=-pi/2,solid=1,look='steel',rooms=[r_('uh'),r_('cor'),IX['bcor']],cells=[r_('c2'),r_('c1'),IX['c0']],names=['Track and studios','Gym and climbing','Bowling'],tags=['2','1','B'],span=SPAN)
# ---------- the outside
XA,XB,XC,XD=XL-.14,XM+.06,11.06,XR+.14;ZA,ZR=ZF+.14,ZB-.14;ZN=EL0-.14;XN=XE+.14;ZT=-3.98   # wall faces: far end, gym to lobby, lobby to wing, near end; front, back; the notch at the back corner; the climbing hall's front
RF=7.98;PT=8.46;RT=11.42;OH=1.7;W0_=17.9   # flat roofs, their edges, the roof of the climbing hall; how far the curved roof reaches out in front, half its width
arc=lambda x,r=OR:OY+sqrt(max(r*r-(x-CC)**2,0))
def planes(PL,wins,doors,tw=None):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((2,XA,XD,ZA),(0,XA,XN,ZR),(1,ZR,ZA,XA),(3,ZN,ZA,XD),(0,XN,XD,ZN),(3,ZR,ZN,XN)):W(w,3,a,b,GY,.12,at)
    e=.62;yl=arc(XA)-e
    for w,at in((2,ZA),(0,ZR)):   # the ends of the gym: dark below, timber under the curve
        W(w,1,XA,XB,.12,7.62,at);n=24;P=[(XA+(XB-XA)*i/n) for i in range(n+1)];top=max(arc(x) for x in P)-e;W(w,0,XA,XB,7.62,top,at,[(0,top-7.62),(XB-XA,top-7.62)]+[(x-XA,top-(arc(x)-e)) for x in P[::-1]])
    W(1,1,ZR,ZA,.12,7.62,XA);W(1,0,ZR,ZA,7.62,arc(XA)-.40,XA);W(3,0,ZR,ZA,RF,arc(XB)-.40,XB)
    for w,m,a,b,y0,y1,at in((2,1,XB,XC,.12,3.95,ZA),(2,0,XB,XC,3.95,PT,ZA),(2,1,XC,XD,.12,3.95,ZA),(2,0,XC,XD,3.95,PT,ZA),(3,1,ZN,ZA,.12,3.95,XD),(3,0,ZN,ZA,3.95,PT,XD),(0,1,XC,XN,.12,3.95,ZR),(0,0,XC,XN,3.95,PT,ZR),(3,1,ZR,ZN,.12,3.95,XN),(3,0,ZR,ZN,3.95,PT,XN),(0,1,XN,XD,.12,3.95,ZN),(0,0,XN,XD,3.95,PT,ZN)):W(w,m,a,b,y0,y1,at)
    for w,a,b,y0,at in((0,XB,XC,.12,ZR),(2,XB,XC,RF,ZT),(3,ZR,ZT,RF,XC),(1,ZR,ZT,RF,XB)):W(w,1,a,b,y0,RT,at)
    # inner sides of the low walls round the flat roofs
    I=.18
    for w,a,b,at in((0,XB,XD-I,ZA-I),(1,ZN+I,ZA-I,XD-I),(2,XC,XN-I,ZR+I),(1,ZR+I,ZN+I,XN-I),(2,XN-I,XD-I,ZN+I)):W(w,1,a,b,RF,PT,at)
    f=lambda x0,x1,z0,z1,y:s.slope((x0,y,z0),(1,0,0),x1-x0,(0,0,1),z1-z0,(0,1,0))
    f(XB,XC,ZT,ZA-I,RF);PL[-1][9].append((SKY[0]-.05-XB,SKY[1]+.05-XB,SKY[2]-.05-ZT,SKY[3]+.05-ZT));f(XC,XN-I,ZR+I,ZN+I,RF);f(XC,XD-I,ZN+I,ZA-I,RF);f(XB-.55,XC+.55,ZR-.55,ZT+.9,RT+.24)
    # the curved roof, strip by strip
    q=13;t0=asin(W0_/OR);z0,L=ZR-OH,ZA-ZR+2*OH
    for i in range(q):
        a,b=-t0+2*t0*i/q,-t0+2*t0*(i+1)/q;p=[(CC+OR*sin(v),OY+OR*cos(v)) for v in(a,b)];p=p if abs(a)<=abs(b)+1e-9 else p[::-1];(xa,ya),(xb,yb)=p;m=(a+b)/2
        s.slope((xa,ya,z0),(0,0,1),L,(xb-xa,yb-ya,0),np.hypot(xb-xa,yb-ya),(sin(m),cos(m),0))
        if i==q//2:l=np.hypot(xb-xa,yb-ya);PL[-1][9].append((-CZ+.25-z0,CZ-.25-z0,.55,l-.55))
    for w,a,b,at in((2,1.24,20.2,15.4),(1,ZA,15.4,1.24),(3,ZA,15.4,20.2),(0,-31.6,11.1,-15.6),(1,-15.6,ZR,-31.6),(3,-15.6,ZR,11.1),(3,-2.35,.20,38.1),(0,XD,38.1,-2.35),(2,XD,38.1,.20)):W(w,3,a,b,GY,-.015,at)
def bow(put,r,x0,x1,n,w,h,z,dy=0.):   # a bent beam: short straight pieces along the circle; put(L,h,w,(x,y,z),rz)
    a0,a1=asin((x0-CC)/r),asin((x1-CC)/r)
    for i in range(n):a=a0+(a1-a0)*(i+.5)/n;L=2*r*tan((a1-a0)/n/2);put(L+.004,h,w,(CC+(r-h/2)*sin(a),OY+(r-h/2)*cos(a)+dy,z),-a)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;FR_='black'
    for w,a,b,lo,hi,at in wins:   # large panes in thin dark frames
        W_=b-a;H_=hi-lo;c=(a+b)/2;m=(lo+hi)/2;glass.append((w,a,b,lo,hi,at-(.09 if w>1 else -.09)));o=-.075
        for q in(a+.025,b-.025):bar(w,q,m,at,o,.05,H_,.07,FR_)
        for y in(lo+.025,hi-.025):bar(w,c,y,at,o,W_,.05,.07,FR_)
        n=max(1,round(W_/1.5))
        for i in range(1,n):bar(w,a+W_*i/n,m,at,o,.045,H_-.05,.07,FR_)
        for j in range(1,max(1,round(H_/2.6))):bar(w,c,lo+H_*j/round(H_/2.6),at,o,W_-.05,.045,.07,FR_)
        bar(w,c,lo-.02,at,.0,W_+.02,.035,.07,FR_)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.02,at,-.07,b-a+.02,.045,.17,'conc')
        for u in(a-.02,b+.02):bar(w,u,(lo+hi)/2,at,-.02,.04,hi-lo,.09,FR_)
        bar(w,c,hi+.02,at,-.02,b-a+.08,.04,.09,FR_)
    # the gym: seven tall posts carry the front of the curved roof, and again at the back
    XP=[XA+.12]+[(a+b)/2 for a,b in zip(BAY,BAY[1:])]+[-1.25];XP=[XA+.12,-28.75]+XP[1:]
    for q,zz in((1,ZA),(-1,ZR)):
        z=zz+q*(OH-.45);pb=lambda L,h,w,c,rz:B(L,h,w,c,TIM,rz=rz)
        bow(pb,OR-.05,CC-W0_+.25,CC+W0_-.25,26,.26,.62,z)
        for x in XP:y=arc(x)-.60;B(.26,y-GY,.42,(x,(y+GY)/2,z),TIM);B(.30,.12,.46,(x,GY+.06,z),'black')
        for x in XP:bow(pb,OR-.12,0,0,0,0,0,0) if 0 else B(.20,.36,OH+.1,(x,arc(x)-.44,zz+q*(OH-.45)/2),TIM,rz=-asin((x-CC)/OR))
        n=round((XB-XA)/.42)   # upright boards on the timber field under the curve
        for i in range(n):
            x=XA+(XB-XA)*(i+.5)/n;y1=arc(x)-.66;B(.07,y1-7.72,.06,(x,(y1+7.72)/2,zz+q*.035),TIM)
        bar(2 if q>0 else 0,(XA+XB)/2,7.66,zz,.05,XB-XA+.02,.12,.14);bar(2 if q>0 else 0,(XA+XB)/2,3.88,zz,.03,XB-XA+.02,.30,.07)
        for c in BAY:
            for u in(c-BW-.14,c+BW+.14):bar(2 if q>0 else 0,u,3.86,zz,.02,.10,7.4,.05,TIM)
    for a,b in EB:[bar(1,u,3.86,XA,.02,.10,7.4,.05,TIM) for u in(a-.12,b+.12)]
    bar(1,0,3.88,XA,.03,ZA-ZR,.30,.07);bar(1,0,7.66,XA,.05,ZA-ZR,.12,.14)
    # a band at the floor between the levels, caps on the low walls
    for w,a,b,at in((2,XB,XD,ZA),(3,ZN,ZA,XD),(0,XC,XN,ZR),(3,ZR,ZN,XN),(0,XN,XD,ZN)):
        bar(w,(a+b)/2,3.95,at,.045,b-a+(.09 if w>1 else 0),.26,.09);bar(w,(a+b)/2,PT+.03,at,-.07,b-a+.06,.07,.28)
    for w,a,b,at in((0,XB,XC,ZR),(2,XB,XC,ZT),(3,ZR,ZT,XC),(1,ZR,ZT,XB)):bar(w,(a+b)/2,RT+.02,at,.02,b-a+.04,.20,.06)
    # sun blades of timber in front of the upper windows, wider apart where one looks out
    for x in np.arange(11.45,27.3,.523):B(.055,3.30,.34,(x,5.83,ZA+.30),TIM)
    for y in(4.17,7.50):B(16.0,.06,.36,(19.30,y,ZA+.30),'black')
    for a,b in((28.05,31.95),(32.25,36.15)):B(b-a+.3,.09,.95,((a+b)/2,7.42,ZA+.46))
    for a,b in((.60,3.90),(4.85,11.65)):B(.95,.09,b-a+.3,(XD+.46,7.42,(a+b)/2))
    # the roof over the entrance and the juice bar terrace: a slab of timber on slanting posts
    zc=(ZA+15.5)/2;Lz=15.5-ZA;B(19.4,.20,Lz,(10.72,3.76,zc),TIM);B(19.5,.06,Lz+.06,(10.72,3.89,zc+.03),'black')
    for x in(2.6,8.9,14.2,19.2):
        for q in(-1,1):l=np.hypot(3.62,.75);B(.16,l,.16,(x+q*.40,1.83,14.95),TIM,rz=-q*np.arctan(.75/3.62))
        B(.46,.12,.34,(x,.05,14.95),'black');B(.16,.22,Lz-.1,(x+.78,3.56,zc),TIM);B(.16,.22,Lz-.1,(x-.78,3.56,zc),TIM)
    B(18.9,.05,.70,(10.72,-.045,15.75),'conc',rx=.085)   # the paving slopes down to the walk
    # skylight over the lobby: a curb and a glass ridge
    x0,x1,z0,z1=SKY;yc=RF+.42;xm=(x0+x1)/2;hw=(x1-x0)/2+.10;rg=.55
    for q in(-1,1):B(.10,yc-7.76,z1-z0+.2,((x1 if q>0 else x0)+q*.06,(yc+7.76)/2,(z0+z1)/2),'white');B(x1-x0+.2,yc-7.76,.10,(xm,(yc+7.76)/2,(z1 if q>0 else z0)+q*.06),'white')
    n=8
    for q in(1,-1):
        for i in range(n):
            a,b=z0-.1+(z1-z0+.2)*i/n,z0-.1+(z1-z0+.2)*(i+1)/n;c=[(xm,yc+rg,a),(xm,yc+rg,b),(xm+q*hw,yc,b),(xm+q*hw,yc,a)];glass.append(('q',c if q<0 else c[::-1]))
        for i in range(n+1):B(np.hypot(hw,rg),.05,.05,(xm+q*hw/2,yc+rg/2+.02,z0-.1+(z1-z0+.2)*i/n),'black',rz=-q*np.arctan(rg/hw))
        B(.07,.09,z1-z0+.3,(xm+q*hw,yc,(z0+z1)/2),'black')
    B(.08,.08,z1-z0+.3,(xm,yc+rg+.02,(z0+z1)/2),'black')
    for z,q in((z0-.12,-1),(z1+.12,1)):
        for i in range(6):f=(i+.5)/6;h=rg*(1-abs(2*f-1));B(2*hw/6+.002,h,.04,(xm-hw+2*hw*f,yc+h/2,z),'black')
    # the glass strip along the top of the gym
    t0=asin(W0_/OR);da=t0/13;hw=OR*sin(da)-.55;ys=OY+OR*cos(da)+.10;n=12;L=2*CZ-.5
    for i in range(n):a,b=-L/2+L*i/n,-L/2+L*(i+1)/n;glass.append(('q',[(CC-hw,ys,a),(CC-hw,ys,b),(CC+hw,ys,b),(CC+hw,ys,a)]));B(2*hw,.06,.05,(CC,ys+.01,a),'black')
    B(2*hw,.06,.05,(CC,ys+.01,L/2),'black');yv=OY+IR+.02
    for q in(-1,1):B(.08,ys-yv+.08,L+.1,(CC+q*(hw+.03),(ys+yv)/2,0),'white');B(2*hw,ys-yv+.08,.08,(CC,(ys+yv)/2,q*(L/2+.03)),'white');B(.10,.12,L+.2,(CC+q*(hw+.05),ys+.02,0),'black')
    # on the flat roof: panels that make electricity, and the heat pumps behind a screen
    for i in range(4):
        for j in range(7):B(1.65,.04,1.02,(16.2+1.75*j,RF+.42,9.2-2.0*i),'black',rx=.20);B(1.60,.30,.05,(16.2+1.75*j,RF+.17,8.75-2.0*i),'steel') if j%2 else None
    for x in(14.0,17.2,20.4):B(2.4,1.25,1.3,(x,RF+.66,-6.4),'steel');[t.lathe([(0,0),(.46,0),(.46,.12),(0,.12)],(x+e*.58,RF+1.28,-6.4),20,'black') for e in(-1,1)]
    for i in range(34):x=12.3+i*.30;B(.06,1.75,.05,(x,RF+.90,-4.9),TIM);B(.06,1.75,.05,(x,RF+.90,-7.9),TIM)
    for y in(.35,1.55):[B(10.1,.06,.05,(17.25,RF+y,z),'black') for z in(-4.95,-7.85)]
    # small roofs over the back and side doors
    for x in(-20.5,-9.5):B(3.2,.12,1.3,(x,2.86,ZR-.65),TIM)
    B(2.8,.12,1.3,(3.5,2.86,ZR-.65),TIM);B(1.35,.12,2.0,(XD+.67,2.55,-1.08),TIM)
    B(.40,.05,2.4,(38.28,-.05,-1.08),'conc',rz=-.12)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):   # a low strip of dark rubber along the floor
        if r in OUT or q[0] in('st','es','c0','c1','c2','sl0','sl1','hl0','hl1'):continue
        x0,x1,z0,z1=q[2:6];wet=q[0].startswith('bath') or q[0] in('cha','chb','fam')
        for w in range(4):
            al=w in(0,2);lo,hi=(x0,x1) if al else (z0,z1);x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.10,.012,(x+p)/2,.05,.006,'black' if not wet else 'white')
                x=max(x,k)
    TI=lambda m,*a,**k:vic.bx(m,TIN,*a,r=.004,seg=.5,**k)
    r=r_('court');x0,x1,z0,z1=RMS[r][2:6];m=g((r,4),TIN)   # glued timber arches across the gym, on posts between the openings
    for z in(z0+.14,-4.85,0,4.85,z1-.14):
        bow(lambda L,h,w,c,rz:TI(m,L,h,w,c,rz=rz),IR/cos(TV/NS)-.0,x0+.30,x1-.30,22,.26,.62,z)
        for q,x in((1,x0),(-1,x1)):
            w=1 if q>0 else 3;yt=arc(x,IR)-.10;TI(g((r,w),TIN),.30,yt,.26,(x+q*.15,yt/2,z));TI(g((r,w),TIN),.62,.42,.24,(x+q*.42,yt-.30,z),rz=q*.62)
    for k in range(1,NS):   # thin beams that run the length of the hall
        a=(k-NS/2)*2*TV/NS;rr=IR/cos(TV/NS);L=z1-z0
        TI(m,.14,.24,L,(CC+(rr-.12)*sin(a),OY+(rr-.12)*cos(a),0),rz=-a)
    for w,al,Q in((0,1,None),(2,1,None),(1,0,EB),(3,0,EB)):   # boards round the openings, and the edge of the track floor
        mm=g((r,w),TIN);at=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;q_=Q or [(c-BW,c+BW) for c in BAY];P=lambda c,y,o:(c,y,at+s*o) if al else (at+s*o,y,c)
        lo,hi=(x0,x1) if al else (z0,z1)
        for y,h in((U-.21,.40),):TI(mm,*((hi-lo,h,.05) if al else (.05,h,hi-lo)),P((lo+hi)/2,y,.025))
        for a,b in q_:
            for y0,y1 in((0,3.25),(U,U+OV)):
                for u in(a-.05,b+.05):TI(mm,*((.10,y1-y0,.05) if al else (.05,y1-y0,.10)),P(u,(y0+y1)/2,.025))
                TI(mm,*((b-a+.20,.10,.05) if al else (.05,.10,b-a+.20)),P((a+b)/2,y1+.05,.025))
    r=r_('lob');x0,x1,z0,z1=RMS[r][2:6];m=g((r,4),TIN)   # beams over the lobby, broken by the skylight
    for z in np.linspace(z0+.13,z1-.13,8):
        if SKY[2]-.1<z<SKY[3]+.1:[TI(m,abs(b-a),.42,.20,((a+b)/2,TOPR-.21,z)) for a,b in((x0,SKY[0]-.02),(SKY[1]+.02,x1))]
        else:TI(m,x1-x0,.42,.20,((x0+x1)/2,TOPR-.21,z))
    for x in(SKY[0]-.10,SKY[1]+.10):TI(m,.18,.46,z1-z0,(x,TOPR-.23,(z0+z1)/2))
    for w,pq in((3,GB),(1,[(-.60,3.40),(4.20,8.20)])):
        mm=g((r,w),TIN);x=x0 if w==1 else x1;s=1 if w==1 else -1;TI(mm,.05,.40,z1-z0,(x+s*.025,U-.21,(z0+z1)/2))
        for a,b in pq:[TI(mm,.05,OV,.10,(x+s*.025,U+OV/2,u)) for u in(a-.05,b+.05)];TI(mm,.05,.10,b-a+.20,(x+s*.025,U+OV+.05,(a+b)/2))
    for u in(-3.88,-.15,3.85,8.58):TI(g((r,3),TIN),.16,TOPR-.4,.20,(x1-.08,(TOPR-.4)/2,u))
    r=r_('climb');x0,x1,z0,z1=RMS[r][2:6];m=g((r,4),TIN)
    for z in np.linspace(z0+.6,z1-.6,5):TI(m,x1-x0,.45,.22,((x0+x1)/2,HC-.225,z))
    for n_,k in(('fit',5),('dance',4),('cafe',4),('game',3),('kids',5),('yoga',3),('uh',0),('brid',4)):   # beams of the floor and roof above, left to be seen
        if not k:continue
        r=r_(n_);x0,x1,z0,z1=RMS[r][2:6];y=Y0[r]+HH[r];m=g((r,4),TIN);al=x1-x0>z1-z0
        for i in range(1,k):
            if al:TI(m,.18,.24,z1-z0,(x0+(x1-x0)*i/k,y-.12,(z0+z1)/2))
            else:TI(m,x1-x0,.24,.18,((x0+x1)/2,y-.12,z0+(z1-z0)*i/k))
REG=dict(n='Recreation center',model='Recreation center',style='Community goods',look=4,after='libr',heat="one(('regis',None))",tp="[('bt_hold','#c9ced2')]",ent=['porch',5.3,14.6,0],
 note='Everything here belongs to the whole town. Look for the running track: it hangs all the way round the big gym on the upper floor, so people can jog above a basketball game, whatever the weather does outside.',hs=dict(sky='sky2',yr=2020,sz='Extra large',d='A place for the whole town to play. A big gym stands under one long curved timber roof, with a running track hung round it. There are tall climbing walls, squash courts, a gymnastics room, studios for dance, yoga and cycling, a weights room, a children’s room, a juice bar and a games room, and below them four bowling lanes, a party room and a bike workshop. Outside: a street basketball court, a soccer field, beach volleyball and a skate park.'),lot="""n='Recreation center',big=1,D=38.0,gy=.08,dx=-22.0,px=5.3,front=(5.3,16.0),drive=(24.6,3.0),ground='lawn',yard='recre',lab=17.5,letter='mblack',
  body=[(-31.64,1.6,-12.16,12.16),(1.5,33.92,-12.16,12.16),(33.8,36.64,-7.24,12.16)],flat=[(1.24,20.2,12.1,15.4),(-31.6,11.1,-15.6,-12.1),(36.6,38.1,-2.35,.20)],step=[],
  low=[(x-.15,x+.15,q*13.41-.23,q*13.41+.23,0,8.) for q in(-1,1) for x in(-31.52,-28.75,-23.25,-17.75,-12.25,-6.75,-1.25)]+[(x+q*.40-.45,x+q*.40+.45,14.80,15.12,0,3.6) for x in(2.6,8.9,14.2,19.2) for q in(-1,1)],
  path=[(5.3,18.0),(5.3,16.0),(5.3,14.0)],back=[(3.5,-18.2),(3.5,-16.2),(3.5,-14.0)],wstep=[(1.4,20.1,15.2,16.2),(-31.6,11.1,-16.1,-15.4),(37.9,38.7,-2.3,.2)],
  edge=[(-31.7,1.6,-12.2,12.2),(1.4,33.95,-12.2,12.2),(33.8,36.7,-7.3,12.2),(1.2,20.25,12.1,15.45),(-31.62,11.12,-15.62,-12.1),(36.6,38.15,-2.4,.25)],
  lamps=[(5.3,14.0,3.2,.8),(12.0,14.0,3.0,.8),(18.0,14.0,3.0,.8),(-9.5,-14.0,2.6,.6),(-20.5,-14.0,2.6,.6),(3.5,-14.0,2.6,.6),(37.4,-1.0,2.4,.6)],
  park=[('car_esedan',-19.0,20.2,'#b9c4c9',0,.0),('car_minivan',-13.6,20.2,'#7d2f33',0,.0),('car_hatch',17.6,20.2,'#e2a53a',0,.0),('car_suv',25.7,20.2,'#33533f',0,.0)]""",yard="('potcl',2.4,13.2,0)")
