"""A very large castle in the Bohemian manner, as if eight centuries had built on it: a long front, half sunny baroque and half Renaissance with drawn-on stones and scrolled gables, a gateway under a clock turret,
two inner courtyards with an arcade between them, an old palace with one great hall under a vault of looping ribs, a dark square tower with a slate spire, four round and many-sided towers, and a lane of tiny colored houses along the back wall.
Our own design; it copies no building."""
import numpy as np,make as K,vic
from math import pi
from ext import *
import spiral
OAK=(.44,.31,.19);STO=(.62,.57,.49);TIL=(.64,.60,.54);WOOD='walnut'
G=0;U,V=5.00,9.90;H1,H2,HG,HL=4.60,4.30,9.20,9.30;GY=-.90;HH_=2.35
Z0,Z1=8.0,16.0;XW0,XW1=-34.0,-26.12;PW,PG=2.36,2.52;ZF,ZI=Z1+.14,Z0-.14;XL,XLi,XR,XRi=XW0-.14,XW1+.14,34.14,25.98
ZP0,ZP1=-30.0,-19.0;ZG0,ZG1=ZP0-.14,ZP1+.14;XO=4.0;XOl=XO-.14   # the old palace
TX0,TX1,TZ0,TZ1=-1.90,3.88,-29.0,-23.2;TT=18.6                    # the dark tower
LZ0,LZ1=-27.2,-23.2;LF,LE,CB=LZ1+.14,-18.90,-18.70;LX=(-25.86,-20.96,-16.66,-11.66,-7.06,-2.04)   # the tiny houses, the lane in front of them, the court's back wall
GX0,GX1=4.0,9.80;BAY=(ZI-ZG1)/7                                   # the arcade with the long gallery over it
SCX,SCZ,SH_=6.64,12.0,4.0;AX,AZ,AH=XL-.04-3.2,11.0,3.2;OX_,OZ_,OH=-30.06,-18.18-3.6,3.6;KX_,KZ_,KH=XR+.04+3.4,11.0,3.4;QX,QZ,QH=XR+.04+3.6,-24.5,3.6
RO=lambda h:float(np.hypot(h,.75))+.14
RM=[];ID={}
def R(i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1):ID[i]=len(RM);RM.append((i,n,x0,x1,z0,z1,fc,yaw,y,h))
def T(i,n,cx,cz,q,*a,**k):R(i,n,cx-q,cx+q,cz-q,cz+q,*a,**k)
R('hall','Entrance hall',-14.0,-2.64,Z0,Z1,STO,.4);T('stair','Round stair hall',SCX,SCZ,SH_,STO,-.4);R('salon','Yellow drawing room',-26.0,-14.12,Z0,Z1,OAK,.3);R('curio','Cabinet of curiosities',XW0,XW1,6.0,Z1,STO,.4);T('pav','Eight-sided garden room',AX,AZ,AH,TIL,.5,h=HL)
R('lib','Two-story library',XW0,XW1,-18.0,5.88,OAK,0,h=HL);T('globe','Globe room',OX_,OZ_,OH,STO,.5);R('dining','State dining room',10.76,26.0,Z0,Z1,OAK,-.4);R('kitchen','Castle kitchen',26.12,34.0,4.0,Z1,TIL,-.4);T('pantry','Round pantry',KX_,KZ_,KH,TIL,-.5)
R('brk','Breakfast room',26.12,34.0,-4.94,3.88,TIL,-.4);R('orch','Orchestra room',26.12,34.0,-18.88,-5.06,OAK,-.3);R('great','Great vaulted hall',10.0,34.0,ZP0,ZP1,OAK,-pi/2,h=HG);R('screen','Old hall',XO,9.88,-26.98,ZP1,STO,-.4);R('wash','Guest bathroom',XO,9.88,ZP0,-27.10,TIL,-.4)
R('treas','Tower treasury',TX0,TX1,TZ0,TZ1,STO,.5);T('alch','Round workshop of potions',QX,QZ,QH,STO,.5)
for k,(i,n) in enumerate((('h1','Potter’s house'),('h2','Bookbinder’s house'),('h3','Toymaker’s house'),('h4','Herb seller’s house'),('h5','Clockmaker’s house'))):R(i,n,round(LX[k]+(.06 if k else 0),3),round(LX[k+1]-(.06 if k<4 else 0),3),LZ0,LZ1,OAK if k%2 else STO,0,h=HH_)
R('ball','Mirror ballroom',-26.0,-2.64,Z0,Z1,OAK,.3,U,H2);R('gate','Room over the gate',-PG,PG,Z0,Z1,OAK,0,U,H2);T('land','Upstairs stair hall',SCX,SCZ,SH_,OAK,-.4,U,H2);R('libg','Library gallery',XW0,XW1,6.0,Z1,OAK,.4,U,H2);T('obs','Observatory',OX_,OZ_,OH,OAK,.5,U,H2)
R('gal','Long gallery',GX0,GX1,ZP1+.12,Z0-.12,OAK,0,U,3.6);R('mins','Musicians’ loft',XO,9.88,ZP0,ZP1,OAK,-pi/2,U,H2);R('tst','Tower study',TX0,TX1,TZ0,TZ1,OAK,.5,U,4.4);R('star','Stargazer’s room',TX0,TX1,TZ0,TZ1,OAK,.5,V,4.2)
R('draw','Blue drawing room',10.76,26.0,Z0,Z1,OAK,-.4,U,H2);R('epas','East passage',26.12,28.30,-18.88,Z1,OAK,0,U,H2);R('state','Royal bedroom',28.42,34.0,6.0,Z1,OAK,-.4,U,H2);T('dress','Round dressing room',KX_,KZ_,KH,OAK,-.5,U,H2);R('sbath','Marble bathroom',28.42,34.0,1.02,5.88,TIL,-.4,U,H2)
R('bed2','Green bedroom',28.42,34.0,-8.0,.90,OAK,-.4,U,H2);R('bath2','Shared bathroom',28.42,34.0,-11.20,-8.12,TIL,-.4,U,H2);R('bed3','Garden bedroom',28.42,34.0,-18.88,-11.32,OAK,-.4,U,H2)
EXT=len(RM);PF,BF,TE=17.70,17.60,-34.40
R('porch','Gateway',-2.5,2.5,ZI,PF,STO,pi,G,4.4);R('court','Great court',XLi,XOl,CB,ZI,STO,pi,G,3.0);R('log','Arcade',XOl,GX1+.14,ZG1,ZI,STO,0,G,4.4);R('pcourt','Fountain court',GX1+.14,XRi,ZG1,ZI,STO,.4,G,3.0);R('lane','Lane of little houses',XLi,XOl,LF,LE,STO,pi/2,G,3.0)
R('terr','Garden terrace',14.0,30.0,TE,ZG0,STO,pi,G,3.0);R('balc','Balcony',-2.10,2.10,ZF,BF,STO,.1,U,2.8)
W=[];D=[];WAY=[];r_=lambda q:ID[q]
def win(i,w,c,hw,y0,y1,n=2):
    for q in c:W.append((r_(i),w,round(q-hw,4),round(q+hw,4),y0,y1,n))
def door(a,b,c,hw,h,to=None):(D if to is None else to).append((r_(a),r_(b),round(c-hw,4),round(c+hw,4),h))
A1,B1,A2,B2=.55,3.85,.55,3.50
FL=(-23.6,-20.1,-16.5,-11.6,-8.3,-5.0);PR=(13.5,18.4,23.3);GR=(-16.5,-13.2,-9.9,-6.6,-3.3);GB=(12.4,17.2,22.0,26.8,31.6)
pair=lambda C:[c+s*.62 for c in C for s in(-1,1)]
win('salon',2,FL[:3],.68,A1,B1);win('salon',0,FL[:3],.68,A1,B1);win('hall',2,FL[3:],.68,A1,B1);win('hall',0,(FL[3],FL[5]),.68,A1,B1);win('ball',2,FL,.68,A2,B2);win('ball',0,FL,.68,A2,B2)
win('curio',2,(-32.1,-28.0),.68,A1,B1);win('libg',2,(-32.1,-28.0),.68,A2,B2);win('curio',1,(7.7,14.5),.55,A1,B1);win('libg',1,(7.7,14.5),.55,A2,B2)
LW=(-14.6,-9.4,-4.2,1.0);win('lib',1,LW,.68,A1,B1);win('lib',1,LW,.68,U+.75,U+3.55);win('lib',3,(-15.4,-11.1,-2.5,1.8),.68,U+1.0,U+3.55)
win('pav',2,(AX,),.75,.45,3.9);win('pav',0,(AX,),.75,.45,3.9);win('pav',1,(AZ,),.75,.45,3.9);[win('pav',w,(c,),.55,U+.55,U+3.0) for w,c in((2,AX),(0,AX),(1,AZ))]
win('globe',0,(OX_,),.60,.70,3.5,1);win('globe',1,(OZ_,OZ_-2.0),.55,.70,3.5,1);win('obs',0,(OX_-2.0,OX_),.55,.6,3.3,1);win('obs',1,(OZ_-2.0,OZ_,OZ_+2.0),.55,.6,3.3,1)
win('stair',2,(SCX,),.62,A1,B1,1);win('land',2,(SCX,),.62,A2,B2,1)
win('dining',2,pair(PR),.48,A1,B1,1);win('dining',0,pair((PR[0],PR[2])),.48,A1,B1,1);win('draw',2,pair(PR),.48,A2,B2,1);win('draw',0,pair(PR),.48,A2,B2,1)
win('kitchen',2,(27.2,),.48,1.25,B1,1);win('kitchen',2,pair((31.2,)),.48,1.25,B1,1);win('epas',2,(27.2,),.48,A2,B2,1);win('state',2,pair((31.2,)),.48,A2,B2,1);win('kitchen',3,(5.6,14.6),.48,1.25,B1,1);win('state',3,(7.5,14.6),.48,A2,B2,1)
win('pantry',3,(KZ_,KZ_-2.0),.55,1.2,3.4,1);win('pantry',2,(KX_,),.55,1.2,3.4,1);win('dress',3,(KZ_,KZ_-2.0),.55,.6,3.3,1);win('dress',2,(KX_,),.55,.6,3.3,1)
win('brk',3,(-3.3,-.2,2.9),.68,A1,B1);win('brk',1,(-3.3,2.9),.68,A1,B1);win('orch',3,GR[:4],.68,A1,B1);win('orch',1,GR[:4],.68,A1,B1)
win('sbath',3,(3.3,),.55,1.0,B2);win('bed2',3,GR[3:]+(-.2,),.55,A2,B2);win('bath2',3,(-9.7,),.48,1.1,B2,1);win('bed3',3,GR[:2],.55,A2,B2);win('epas',1,GR+(-.2,2.9),.55,A2,B2)
win('great',2,(GB[0],GB[2]),1.10,.9,7.2,3);win('great',2,(GB[1],),1.10,4.2,7.2,3);win('great',0,(GB[0],GB[1],GB[3],GB[4]),1.10,.9,7.2,3);win('great',0,(GB[2],),1.10,4.2,7.2,3)
win('wash',0,(6.9,),.48,1.4,3.4,1);win('mins',0,(6.9,),.80,.6,3.5);win('treas',2,(1.0,),.45,1.0,3.2,1);win('treas',0,(1.6,),.45,1.0,3.2,1);[win('tst',w,(c,),.50,.7,3.2,1) for w,c in((2,1.0),(0,1.6),(1,-25.2))];[win('star',w,(c,),.50,.7,3.1,1) for w,c in((2,1.0),(0,1.6),(1,-25.2))]
win('alch',0,(QX,QX+2.0),.55,.70,3.4,1);win('alch',3,(QZ-2.0,QZ,QZ+2.0),.55,.70,3.4,1);win('alch',2,(QX,),.55,.70,3.4,1)
HD=[LX[k]+1.02 if k%2==0 else LX[k+1]-1.02 for k in range(5)];HWN=[LX[k+1]-1.45 if k%2==0 else LX[k]+1.45 for k in range(5)]
for k in range(5):win(f'h{k+1}',2,(HWN[k],),.52,.90,1.90,2)
win('gate',2,(-1.62,1.62),.42,A2,B2,1);win('gate',0,(-1.62,0,1.62),.42,A2,B2,1);win('gal',1,[ZI-BAY*(k+.5) for k in range(7)],.55,A2,3.0);win('gal',3,[ZI-BAY*(k+.5) for k in range(7)],.55,A2,3.0)
door('hall','porch',12.0,.80,2.9);door('stair','porch',12.0,.62,2.9);door('hall','salon',12.0,.75,2.8);door('salon','curio',12.0,.65,2.7);door('curio','pav',11.0,.60,2.7);door('curio','lib',-30.06,.70,2.7);door('lib','globe',OX_,.55,2.5);door('stair','dining',12.0,.62,2.8);door('dining','kitchen',12.0,.55,2.5);door('kitchen','pantry',11.0,.50,2.5)
door('kitchen','brk',30.0,.60,2.5);door('brk','orch',30.0,.65,2.7);door('orch','great',30.36,.75,2.8);door('great','screen',-22.0,.90,2.9);door('great','alch',QZ,.55,2.5);door('screen','wash',5.4,.45,2.3);door('screen','treas',-25.2,.50,2.4)
door('ball','gate',12.0,.75,2.7);door('gate','land',12.0,.62,2.6);door('ball','libg',12.0,.65,2.6);door('land','draw',12.0,.62,2.6);door('land','gal',SCX,.62,2.6);door('draw','epas',12.0,.60,2.6);door('epas','state',12.0,.55,2.5);door('state','dress',11.0,.50,2.4);door('state','sbath',31.6,.45,2.4);door('epas','sbath',3.5,.45,2.4);door('epas','bed2',-3.0,.50,2.5);door('epas','bath2',-9.7,.45,2.4);door('epas','bed3',-13.4,.50,2.5);door('gal','mins',6.9,.60,2.5);door('mins','tst',-25.2,.50,2.4)
door('hall','court',FL[4],.80,2.9);door('lib','court',-6.8,.75,2.9);door('stair','log',SCX,.62,2.8);door('dining','pcourt',PR[1],.85,2.9);door('brk','pcourt',-.2,.75,2.8);door('great','pcourt',GB[1],1.0,3.0);door('great','terr',GB[2],1.0,3.0);door('screen','log',6.9,.75,2.8);door('screen','lane',-21.0,.60,2.5);door('gate','balc',0,.62,2.7)
for k in range(5):door(f'h{k+1}','lane',HD[k],.43,1.98)
door('porch','court',0,PW,4.0,WAY);door('court','lane',-11.0,1.0,2.4,WAY)
for k in range(7):c=ZI-BAY*(k+.5);door('court','log',max(c,-16.9),1.38,3.9,WAY);door('log','pcourt',c,1.38,3.9,WAY)
IR=dict(frame='black',mt='oak',hr='black')
def _w(a,b,cx,cz,r1,a0,n,**k):return spiral.plan(a,b,cx,cz,r1,a0,s=1,n=n,**{**IR,**k})
CEL=dict(cx=8.45,cz=-25.45);TW=dict(cx=TX0+1.32,cz=TZ0+1.32)
ST=[spiral.plan(r_('stair'),r_('land'),SCX,SCZ,2.62,212,s=1,n=26,r0=1.02,frame='stone#cfc8b8',mt='limest#dcd6c8',hr='stone#cfc8b8',bal=1,eye=1),_w(r_('globe'),r_('obs'),OX_,OZ_,1.10,-30,25),_w(r_('treas'),r_('tst'),TW['cx'],TW['cz'],1.12,75,25),_w(r_('tst'),r_('star'),TW['cx'],TW['cz'],1.12,75,25)]
PLAN=dict(clip=99.,H=H1,tx=.20,u0=.73,hdri='je_gray_park',style='bohem',midrail=False,rail='oak',ground=1,gy=GY,lot=[0,-7,46,32],path=[0,0,19.5],foot=[0,-8.,41.,26.],rooms=RM,win=W,doors=D,way=WAY,over=[(r_('libg'),r_('lib'),-33.3,-26.8,U,U+3.6),(r_('mins'),r_('great'),-29.2,-19.8,U,U+3.6)],
 out={i:(5,) for i in range(EXT,EXT+7)},bare=[],sky=[],stairs=ST,
 round={**{r_(i):dict(flat=.75) for i in('stair','land','globe','obs','pantry','dress','alch')},r_('pav'):dict(flat=.75,kind='oct')})
import base as Bs
Bs.cellar(PLAN,[('wine','Vaulted wine cellar',XO,21.9,ZP0,ZP1,Bs.ST,-pi/2,'vault'),('mech','Boiler room',22.02,34.0,ZP0,ZP1,Bs.CO,-.4,'raw')],[(0,1,-23.2,-22.1,2.05)],_w(0,r_('screen'),CEL['cx'],CEL['cz'],1.10,120,14))
EV=U+H2+.45;EG=HG+.65;ET=EV+2.75;EA=U+3.6+.35;TG,TA,TK,TQ_=EV+1.3,EV+.55,EV+1.2,8.6
LEV=(2.75,3.05,2.62,2.95,2.70)   # eaves of the tiny houses
# every stretch of outside wall: side, from, to, where, foot, top, what (0 plaster, 1 stone), manner
SEG=[(2,XL,-2.5,ZF,GY,EV,0,'bar'),(2,2.5,XR,ZF,GY,EV,0,'ren'),(2,-2.5,2.5,ZF,U-.55,ET,1,'gate'),(0,-2.5,2.5,ZI,U-.55,ET,1,'gate'),(3,ZI,ZF,-2.5,GY,U-.10,1,'pass'),(1,ZI,ZF,2.5,GY,U-.10,1,'pass'),(3,ZI,ZF,2.5,EV-.6,ET,1,'up'),(1,ZI,ZF,-2.5,EV-.6,ET,1,'up'),
 (0,XLi,-2.5,ZI,GY,EV,0,'bar'),(0,2.5,GX0-.14,ZI,GY,EV,0,'ren'),(0,GX0-.14,GX1+.14,ZI,GY,U-.35,0,'low'),(0,GX0-.14,GX1+.14,ZI,EA-.4,EV,0,'top'),(0,GX1+.14,XRi,ZI,GY,EV,0,'ren'),
 (1,-18.14,ZF,XL,GY,EV,0,'bar'),(3,-18.14,ZI,XLi,GY,EV,0,'bar'),(0,XL,XLi,-18.14,GY,EV,0,'bar'),
 (3,ZG1,ZF,XR,GY,EV,0,'ren'),(1,ZG1,ZI,XRi,GY,EV,0,'ren'),
 (1,ZG1,ZI,XOl,U-.35,EA,0,'gal'),(3,ZG1,ZI,GX1+.14,U-.35,EA,0,'gal'),
 (2,XOl,GX1+.14,ZG1,GY,U-.35,1,'low'),(2,XOl,GX1+.14,ZG1,EA-.4,EG,1,'top'),(2,GX1+.14,XRi,ZG1,GY,EG,1,'old'),(2,XRi,XR,ZG1,EV-.5,EG,1,'top'),(0,XOl,XR,ZG0,GY,EG,1,'old'),(3,ZG0,ZG1,XR,GY,EG,1,'side'),(1,ZG0,TZ0-.14,XOl,GY,EG,1,'side'),(1,LF,ZG1,XOl,GY,EG,1,'side'),
 (2,TX0-.14,TX1+.14,LF,GY,TT,1,'twr'),(0,TX0-.14,TX1+.14,TZ0-.14,GY,TT,1,'twr'),(1,TZ0-.14,LF,TX0-.14,GY,TT,1,'twr'),(3,TZ0-.14,LF,TX1+.14,EG-.6,TT,1,'twr'),
 (2,XLi,XOl,CB,-.04,3.0,1,'wall'),(0,XLi,XOl,LE,-.04,3.0,1,'wall'),(3,LF,-18.14,XLi,-.04,3.0,1,'wall'),(1,LF,-18.14,XLi-.22,GY,3.0,1,'wall')]
SEG+=[(2,LX[k] if k else LX[0]-.14,LX[k+1],LF,GY,LEV[k],0,'tiny') for k in range(5)]+[(0,LX[0]-.14,TX0-.14,LZ0-.14,GY,2.62,1,'wall'),(1,LZ0-.14,LF,LX[0]-.14,GY,LEV[0],0,'tiny')]
SX2=[(2,SCX-.62,SCX+.62,y+a,y+b,ZF) for y,a,b in((0,A1,B1),(U,A2,B2))]   # the round stair hall's windows stand in a straight wall
OPN=[(1,AZ-.60,AZ+.60,0,2.7,XL),(0,OX_-.55,OX_+.55,0,2.5,-18.14),(3,KZ_-.50,KZ_+.50,0,2.5,XR),(3,KZ_-.50,KZ_+.50,U,U+2.4,XR),(3,QZ-.55,QZ+.55,0,2.5,XR),(1,-11.0-1.,-11.0+1.,0,0,0)][:5]+SX2+[(w,-12.0,-10.0,0,2.4,at) for w,at in((2,CB),(0,LE))]
OCT=lambda cx,cz,r:[(cx+r*np.cos(pi/8+k*pi/4),cz+r*np.sin(pi/8+k*pi/4)) for k in range(8)]
OV,SL,SG=.36,.95,1.32
def planes(PL,wins,doors,tw):
    s=Shell(PL,wins,list(doors)+OPN,EXT);Wl=s.wall
    for w,a,b,at,y0,y1,m,k in SEG:
        if y0<-.5:Wl(w,3,a,b,GY,-.04,at)
        Wl(w,m,a,b,max(y0,-.04),y1-(.0 if k=='wall' else .08),at)
    f=lambda i,m,a,b,w:(tw.wall(r_(i),m,a,b,COL[0],tuple(k for k in range(4) if k!=w),.14),tw.wall(r_(i),m,a,b,COL[0],(w,),.08))
    f('pav',3,GY,-.04,3);f('pav',0,-.04,TA,3);f('globe',3,GY,-.04,2);f('globe',1,-.04,U-.12,2);f('obs',1,U-.12,TG,2);f('pantry',3,GY,-.04,1);f('pantry',0,-.04,U-.12,1);f('dress',0,U-.12,TK,1);f('alch',3,GY,-.04,1);f('alch',1,-.04,TQ_,1)
    tw.cone(KX_,KZ_,RO(KH)+.34,TK+.02,1.75,32);tw.cone(QX,QZ,RO(QH)+.46,TQ_+.02,1.35,32)
    s.hip(XL-OV,XLi+OV,-18.14-OV,ZF+OV,EV,SL);s.hip(XL-OV+.02,-2.46,ZI-OV,ZF+OV-.004,EV-.014,SL);s.hip(2.46,XR+OV-.02,ZI-OV,ZF+OV-.004,EV-.014,SL);s.hip(XRi-OV,XR+OV,ZG1+.05,ZF+OV,EV,SL)
    s.hip(-2.5-.34,2.5+.34,ZI-.34,ZF+.34,ET,1.75);s.hip(XOl-.40,XR+.40,ZG0-.40,ZG1+.40,EG,SG);s.gable_z(XOl,GX1+.14,ZG1+.1,ZI-.1,EA,.62,.34,0,walls=())
    for k in range(5):
        x0,x1=(LX[k] if k else LX[0]-.14),LX[k+1];z0,z1=LZ0-.14,LF;e=LEV[k];s.gable_x(x0,x1,z0,z1,e,.92,.24,.10 if k%2 else .02,mat=0)
    for w,a,b,at in((2,-2.5,2.5,PF),(1,ZF,PF,-2.5),(3,ZF,PF,2.5),(0,14.0,30.0,TE),(1,TE,ZG0,14.0),(3,TE,ZG0,30.0)):Wl(w,3,a,b,GY,-.02,at)
def pyr(m,mat,cx,cz,r,y0,h,n=8,a0=None,flare=0.):   # a spire with flat sides, a little wider at its foot
    a0=pi/n if a0 is None else a0;ring=[(r,y0),(r*(.80 if flare else .80),y0+h*(.13 if flare else .20)),(0.012,y0+h)]
    for (r0,ya),(r1,yb) in zip(ring[:-1],ring[1:]):
        for k in range(n):
            a,b=a0+2*pi*k/n,a0+2*pi*(k+1)/n;V=np.array([(cx+r0*np.sin(a),ya,cz+r0*np.cos(a)),(cx+r0*np.sin(b),ya,cz+r0*np.cos(b)),(cx+r1*np.sin(b),yb,cz+r1*np.cos(b)),(cx+r1*np.sin(a),yb,cz+r1*np.cos(a))]);w=2*r0*np.sin(pi/n);w1=2*r1*np.sin(pi/n);L=np.hypot(yb-ya,r0-r1)
            m.add(mat,V,np.array([(0,1,2),(0,2,3)]),np.array([(-w/2,ya),(w/2,ya),(w1/2,ya+L),(-w1/2,ya+L)]))
FIN=[(0,0),(.07,0),(.04,.06),(.10,.16),(.11,.24),(.05,.34),(.02,.44),(0,.72)]
OBE=[(0,0),(.15,0),(.15,.10),(.09,.16),(.03,.95),(.06,1.00),(.07,1.06),(.05,1.13),(0,1.15)]
BUL=lambda r,h:[(0,0),(r*1.02,0),(r*.98,.04*h),(r*1.06,.12*h),(r*1.02,.22*h),(r*.78,.33*h),(r*.46,.42*h),(r*.28,.49*h),(r*.25,.56*h),(r*.33,.61*h),(r*.31,.67*h),(r*.14,.76*h),(r*.05,.88*h),(0,h)]   # a bulb-shaped roof
TINY=('poch','ppin','pgre','pblu','cream')
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar,m=t.B,t.bar,t.m;St=lambda *a,**k:B(*a,'stonec',**k);al=lambda w:w in(0,2)
    ns=lambda w:(w,)
    def rb(w,W,h,d,p,rz,mat='ext',tr=t):tr.B(W,h,d,p,mat,rz=rz) if al(w) else tr.B(d,h,W,p,mat,rx=-rz)   # a bar that leans in the plane of the wall; rz counted along +x or +z
    def kind(w,c,y,at):
        for q,a,b,h,y0,y1,_,k in SEG:
            if q==w and a-.1<=c<=b+.1 and abs(at-h)<.05 and y0-.1<=y<=y1+.1:return k
        return 'bar'
    def frame(w,c,lo,hi,at,W,e,d,mat='ext',o=.02,tr=t):
        for u in(-1,1):tr.bar(w,c+u*(W/2+e/2),(lo+hi)/2,at,o,e,hi-lo,d,mat)
    def baro(w,a,b,lo,hi,at,n):   # an eared white frame, and above it a bow, a gable or a flat shelf in turn
        c=(a+b)/2;W=b-a;frame(w,c,lo,hi,at,W,.17,.07);bar(w,c,hi+.085,at,.025,W+.34,.17,.08);bar(w,c,lo-.05,at,.06,W+.46,.10,.18);bar(w,c,hi+.10,at,.06,.17,.24,.10)
        for u in(-1,1):bar(w,c+u*(W/2+.20),hi+.03,at,.03,.12,.30,.07);bar(w,c+u*(W/2+.02),lo-.18,at,.04,.15,.17,.10)
        y=hi+.27
        if n==0:bar(w,c,y+.02,at,.09,W+.62,.08,.22);return
        bar(w,c,y,at,.08,W+.62,.07,.20);k=9 if n==2 else 2;h=.30 if n==2 else .36;X=np.linspace(-W/2-.31,W/2+.31,k+1);hw=W/2+.31;Y=h*(1-(X/hw)**2) if n==2 else h*(1-abs(X/hw))
        for i in range(k):l=np.hypot(X[i+1]-X[i],Y[i+1]-Y[i])+.03;rb(w,l,.07,.20,t.pt(w,c+(X[i]+X[i+1])/2,y+.03+(Y[i]+Y[i+1])/2,at,.08),np.arctan2(Y[i+1]-Y[i],X[i+1]-X[i]))
    def ren(w,a,b,lo,hi,at,n):
        c=(a+b)/2;W=b-a;frame(w,c,lo,hi,at,W,.13,.08);bar(w,c,hi+.07,at,.03,W+.26,.14,.09);bar(w,c,hi+.19,at,.08,W+.40,.07,.20);bar(w,c,lo-.05,at,.07,W+.36,.10,.19)
    def old(w,a,b,lo,hi,at,n):   # tall, with a stone cross and a hood that turns down at the ends
        c=(a+b)/2;W=b-a;H=hi-lo;q=(lo+hi)/2
        for u in(a-.11,b+.11):bar(w,u,q,at,.03,.22,H,.10,'stonec');bar(w,u+(-.17 if u<c else .17),q+.10,at,.05,.07,H+.2,.14,'stonec')
        if W>1.5:
            for u in(-W/6,W/6):bar(w,c+u,q,at,-.03,.10,H,.13,'stonec')
            for f in((.36,.70) if H>4 else (.55,)):bar(w,c,lo+H*f,at,-.03,W,.10,.13,'stonec')
            for i in range(3):   # each light ends in a small round arch
                for e in(-1,1):rb(w,.24,.10,.10,t.pt(w,c+(i-1)*W/3+e*W*.115,hi-.10,at,-.03),-e*.75,'stonec')
        else:bar(w,c,q,at,-.03,.08,H,.12,'stonec') if W>.95 else None;bar(w,c,lo+H*.62,at,-.03,W,.08,.12,'stonec')
        bar(w,c,hi+.10,at,.03,W+.44,.20,.11,'stonec');bar(w,c,hi+.24,at,.09,W+.62,.08,.22,'stonec');[bar(w,c+u*(W/2+.29),hi+.05,at,.08,.09,.36,.16,'stonec') for u in(-1,1)];bar(w,c,lo-.06,at,.07,W+.50,.12,.22,'stonec')
    def tiny(w,a,b,lo,hi,at,n):
        c=(a+b)/2;W=b-a;frame(w,c,lo,hi,at,W,.08,.05,o=.055);bar(w,c,hi+.04,at,.055,W+.16,.08,.05);bar(w,c,lo-.03,at,.09,W+.24,.06,.16)
        for u in(-1,1):
            x=c+u*(W/2+.27);bar(w,x,(lo+hi)/2,at,.085,.34,hi-lo+.06,.035,SHU);[bar(w,x,lo+(hi-lo)*f,at,.108,.24,.05,.02,SHU) for f in(.15,.5,.85)]
        bar(w,c,lo-.16,at,.17,W+.10,.17,.20,'cedar');[bar(w,c+(i-3)*W/7,lo-.04,at,.17+.03*(i%2),.13,.12,.13,'pflo' if i%2 else 'pgre') for i in range(7)]
    i=0
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;H=hi-lo;k=kind(w,c,lo,at);t.sash(glass,w,a,b,lo,hi,at)
        if k!='old' and k!='side' and k!='tiny':bar(w,c,lo+H*.68,at,-.066,b-a,.05,.05);b-a>1. and bar(w,c,(lo+hi)/2,at,-.066,.06,H,.05)
        if k=='tiny':SHU=('walnut','pgre','cream','pred','pblu')[int(np.searchsorted(LX,c))-1];tiny(w,a,b,lo,hi,at,0);bar(w,c,(lo+hi)/2,at,-.066,.04,H,.05);bar(w,c,(lo+hi)/2,at,-.066,b-a,.04,.05);continue
        i=int(round(abs(c)*1.0));{'bar':lambda:baro(w,a,b,lo,hi,at,(1+(i%2)) if lo<U-1 else 0),'gate':lambda:ren(w,a,b,lo,hi,at,0),'ren':lambda:ren(w,a,b,lo,hi,at,0),'gal':lambda:ren(w,a,b,lo,hi,at,0)}.get(k,lambda:old(w,a,b,lo,hi,at,0))()
    for w,a,b,lo,hi,at in SX2:t.sash(glass,w,a,b,lo,hi,at);ren(w,a,b,lo,hi,at,0);bar(w,(a+b)/2,lo+(hi-lo)*.68,at,-.066,b-a,.05,.05);bar(w,(a+b)/2,(lo+hi)/2,at,-.066,.06,hi-lo,.05)
    CR={**{r_(i):(AX,AZ,AH,0) for i in('pav',)},**{r_(i):(OX_,OZ_,OH,1) for i in('globe','obs')},**{r_(i):(KX_,KZ_,KH,0) for i in('pantry','dress')},r_('alch'):(QX,QZ,QH,1)}
    for r,w,a,b,lo,hi,_ in PLAN['win']:   # those in the towers bend with the wall
        if r not in CR:continue
        x,z,h,o=CR[r];gl=[];y=RM[r][8];tr=Trim(g,(EXT,100+10*r+w),GY);at=(z-h-.14,x-h-.14,z+h+.14,x+h+.14)[w];c=(a+b)/2;W=b-a;lo+=y;hi+=y;tr.sash(gl,w,a,b,lo,hi,at);glass.append(('r',r,*gl[0]));M_='stonec' if o else 'ext'
        frame(w,c,lo,hi,at,W,.15,.08,M_,tr=tr);tr.bar(w,c,hi+.08,at,.03,W+.30,.16,.09,M_);tr.bar(w,c,hi+.20,at,.08,W+.42,.08,.18,M_);tr.bar(w,c,lo-.05,at,.06,W+.40,.10,.17,M_);tr.bar(w,c,lo+(hi-lo)*.66,at,-.06,W,.06,.06);tr.bar(w,c,(lo+hi)/2,at,-.06,.06,hi-lo,.06)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;k=kind(w,c,lo+1,at);W=b-a;bar(w,c,lo-.021,at,-.07,W+.02,.05,.17)
        if k=='tiny':
            for u in(a-.05,b+.05):bar(w,u,(lo+hi)/2,at,.055,.10,hi-lo,.06)
            bar(w,c,hi+.05,at,.055,W+.20,.10,.06);[rb(w,.62,.05,.42,t.pt(w,c+e*.26,hi+.28,at,.22),-e*.55,'cedar') for e in(-1,1)];continue
        M_='stonec' if k in('old','side','low','pass') and at!=ZI else 'ext'
        for u in(a-.15,b+.15):bar(w,u,(lo+hi)/2,at,.06,.28,hi-lo,.14,M_);bar(w,u,lo+.14,at,.09,.34,.28,.20,M_)
        bar(w,c,hi+.15,at,.07,W+.66,.30,.16,M_);bar(w,c,hi+.34,at,.13,W+.86,.08,.30,M_)
        if k not in('pass','low'):[rb(w,W*.5+.40,.08,.26,t.pt(w,c+e*(W*.25+.17),hi+.53,at,.11),-e*.38,M_) for e in(-1,1)];bar(w,c,hi+.50,at,.08,.24,.30,.18,M_)
    # ---- the plaster fronts: foot, bands, the deep cornice; white pilasters on the older part, drawn-on stones on the younger
    HOL=[(w,a,b,lo,hi,at) for w,a,b,lo,hi,at in list(wins)+list(doors)+SX2]
    def drawn(w,l0,l1,at,y0,y1,q=.62):   # squares, each split into a light and a dark half, as if cut stones stood out of the wall
        nx=max(1,round((l1-l0)/q));ny=max(1,round((y1-y0)/q));dx,dy=(l1-l0)/nx,(y1-y0)/ny;s=1 if w>1 else -1;V=[];O=[(a-.36,b+.36,lo-.22,hi+.34) for k,a,b,lo,hi,h in HOL if k==w and abs(h-at)<.05]
        for i in range(nx):
            for j in range(ny):
                a,b,c,d=l0+dx*i,l0+dx*(i+1),y0+dy*j,y0+dy*(j+1)
                if any(a<Q[1] and b>Q[0] and c<Q[3] and d>Q[2] for Q in O):continue
                k=.035;P=lambda u,v:t.pt(w,u,v,at,.010);V+=[P(a+k,c+k),P(b-k,c+k),P((a+b)/2,(c+d)/2),P(b-k,c+k),P(b-k,d-k),P((a+b)/2,(c+d)/2)]
        if V:
            V=np.array(V,float);F=np.arange(len(V)).reshape(-1,3);n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);o=n[:,2 if al(w) else 0]*s<0;F[o]=F[o][:,::-1];g(EXT,'sgra').add('sgra',V,F,np.zeros((len(V),2)))
    for w,l0,l1,at,y0,E,mt,k in SEG:
        c,l=(l0+l1)/2,l1-l0;x=.14 if al(w) and k in('bar','ren') else 0
        if k in('bar','ren'):
            L=[(.10,.24,.08),(U-.34,.09,.05),(U-.18,.20,.09)] if y0<0 else []
            if k=='low':L=L[:1]
            for y,h,e in L+[(E-.62,.08,.05),(E-.20,.16,.20),(E-.05,.10,.32)]:bar(w,c,y,at,e/2,l+(2*e if al(w) and not(l1 in(-2.5,2.5) or l0 in(-2.5,2.5)) else 0),h,e)
            n=max(1,round(l/.60))
            for i in range(n):bar(w,l0+l*(i+.5)/n,E-.38,at,.09,.16,.24,.18)
        if k=='ren':
            for a,b in((.30,U-.46),(U-.02,E-.72)):l>1.5 and drawn(w,l0+.16,l1-.16,at,a,b)
        if k=='top':bar(w,c,E-.05,at,.11,l,.10,.22,'stonec' if mt else 'ext')
        if k=='low' and mt==0:bar(w,c,.10,at,.04,l,.24,.08)
        if k in('old','side'):
            for y,h,e in((.12,.30,.10),(E-.42,.12,.08),(E-.10,.18,.24)):bar(w,c,y,at,e/2,l+(2*e if al(w) and l>20 else 0),h,e,'stonec')
    PIL={(2,ZF):(-33.8,-30.05,-26.0,-21.85,-18.3,-14.05,-9.95,-6.65,-3.1),(0,ZI):(-21.85,-18.3,-14.05,-9.95,-6.65,-3.1),(1,XL):(-17.8,-12.0,-6.8,-1.6,4.3,15.8),(3,XLi):(-17.8,-13.2,-4.6,-.4,5.6),(0,-18.14):(-33.8,-26.4)}
    for (w,at),C in PIL.items():
        for c in C:
            if (w,at)==(1,XL) and c==4.3:pass
            bar(w,c,(U+EV)/2-.20,at,.03,.46,EV-U-.70,.07);bar(w,c,U+.12,at,.05,.58,.28,.11);bar(w,c,EV-.72,at,.06,.58,.18,.13);bar(w,c,EV-.86,at,.05,.50,.10,.10)
            for i in range(10):bar(w,c,.44+.42*i,at,.03,.66 if i%2 else .50,.37,.07)
    # ---- the gate block: rough-cut piers and a round arch, coats of plain stone, a clock, a gable, and a turret on a steep roof
    for w,at,s in((2,ZF,1),(0,ZI,-1)):
        for q in(-1,1):
            for i in range(9):bar(w,q*(PW+.14+(.20 if i%2 else .14)),.24+.46*i,at,.18,.76 if i%2 else .64,.42,.46,'stonec')
            bar(w,q*(PW+.32),4.34,at,.22,.94,.16,.62,'stonec')
        r=PW;n=13
        for k in range(n):   # the arch: wedge stones that stand out in turn
            a=pi*(k+.5)/n;h=.40 if k%2 else .56;rb(w,.54,h,.40 if k!=n//2 else .56,t.pt(w,(r*.98+h/2-.12)*np.cos(a)*.93,3.05+1.42*np.sin(a)+h/2*np.sin(a)-.05,at,.14),a-pi/2,'stonec')
        # what stands between the arch and the wall above
        for k in range(16):a=-PW+2*PW*(k+.5)/16;yt=3.05+1.40*np.sqrt(max(0,1-(a/PW)**2));bar(w,a,(yt+U-.50)/2,at,-.10,2*PW/16+.01,U-.50-yt+.02,.20,'stonec')
        bar(w,0,U-.24,at,.20,6.2,.20,.50,'stonec');bar(w,0,U-.10,at,.26,6.5,.10,.64,'stonec')
        for q in(-1,1):
            bar(w,q*2.22,(U+EV)/2,at,.05,.42,EV-U-.2,.12,'stonec');bar(w,q*2.22,(EV+ET)/2,at,.05,.42,ET-EV-.2,.12,'stonec')
        for y,h,e in((EV-.10,.18,.20),(EV+.02,.08,.30),(ET-.46,.08,.06),(ET-.16,.16,.22),(ET-.04,.10,.34)):bar(w,0,y,at,e/2,5.0+2*e,h,e,'stonec')
    for w,at in((3,2.5),(1,-2.5)):
        for y,h,e in((ET-.46,.08,.06),(ET-.16,.16,.22),(ET-.04,.10,.34)):bar(w,SCZ,y,at,e/2,ZF-ZI,h,e,'stonec')
    def clock(w,u,y,at,R_,back='stonec'):   # gold rays, twelve gold marks, two hands
        s=1 if w>1 else -1;q=lambda a,r,o:t.pt(w,u+r*np.sin(a)*(1 if w==2 else -s),y+r*np.cos(a),at,o)
        def rod(a,r0,r1,wd,o,mat):c=q(a,(r0+r1)/2*R_,o);B(wd*R_,(r1-r0)*R_,.03,c,mat,rz=-a) if al(w) else B(.03,(r1-r0)*R_,wd*R_,c,mat,rx=-a*s)
        for rr,o,mt,th in((1.,.05,back,.10),(.86,.085,'mblue',.06),(.46,.11,'copper',.03)):
            for k in range(12):a=k*pi/12;W2=2*rr*R_*np.tan(pi/24)+.01;c=t.pt(w,u,y,at,o);B(W2,2*rr*R_,th,c,mt,rz=a) if al(w) else B(th,2*rr*R_,W2,c,mt,rx=a)
        for k in range(12):rod(k*pi/6,.64,.82,.04 if k%3 else .08,.13,'brass')
        for k in range(16):rod(k*pi/8,.12,.42,.035,.14,'brass')
        rod(pi/3*5+.18,0,.49,.065,.165,'brass');rod(2*pi*10/60,0,.74,.045,.18,'brass')
    clock(2,0,EV+1.30,ZF,.98);clock(0,0,EV+1.30,ZI,.98)
    B(4.72,.10,ZF-ZI,(0,4.50,SCZ))   # the ceiling of the gateway, and its ribs
    for z in(9.2,12.0,14.8):
        for k in range(9):a=pi*(k+.5)/9;B(.50,.20,.34,((PW-.06)*np.cos(a),3.05+1.36*np.sin(a),z),'stonec',rz=a-pi/2)
    ry=ET+2.84*1.75;y=ry-1.15;L=lambda P,n=8,mat='ext',yy=0.:t.lathe(P,(0,y+yy,SCZ),n,mat)
    L([(0,0),(1.10,0),(1.10,.9),(1.20,.96),(1.20,1.08),(0,1.08)],8,'stonec')
    for k in range(8):a=(k+.5)*pi/4;t.lathe([(0,0),(.12,0),(.09,.10),(.085,1.50),(.12,1.60),(0,1.60)],(.95*np.sin(a),y+1.06,SCZ+.95*np.cos(a)),6,'stonec');b=k*pi/4;B(.76,.16,.12,(.90*np.sin(b),y+2.60,SCZ+.90*np.cos(b)),'stonec',ry=b);B(.72,.07,.08,(.90*np.sin(b),y+1.62,SCZ+.90*np.cos(b)),'stonec',ry=b)
    t.lathe([(0,0),(.05,0),(.09,.05),(.28,.10),(.30,.14),(.24,.34),(.12,.46),(0,.48)],(0,y+1.95,SCZ),14,'brass');L([(0,2.62),(1.20,2.62),(1.28,2.72),(0,2.76)],8,'stonec');L(BUL(1.12,3.3),16,'pcop',2.74)
    def vane(x,y,z,k=1.):
        t.lathe([(r*k,h*k) for r,h in[(0,-.10),(.05,-.08),(.15,.06),(.19,.20),(.14,.34),(.04,.44),(.018,1.5),(0,1.52)]],(x,y,z),10,'brass');[B((.60-.12*i)*k,.08*k,.012,(x+.02+(.60-.12*i)*k/2,y+(1.36-.085*i)*k,z),'brass') for i in range(4)]
    vane(0,y+5.95,SCZ)
    # the balcony over the gate on stone brackets
    BL=[(.056,0),(.034,.11),(.064,.32),(.040,.48),(.054,.60)]
    def balus(p,q,y,sp=.30):
        p,q=np.array(p,float),np.array(q,float);l=np.linalg.norm(q-p);ry=0 if abs(p[1]-q[1])<.01 else pi/2;c=(p+q)/2;B(l,.12,.18,(c[0],y+.06,c[1]),ry=ry);B(l,.10,.20,(c[0],y+.87,c[1]),ry=ry);B(l,.04,.26,(c[0],y+.94,c[1]),ry=ry);n=max(2,round(l/sp))
        for i in range(n):u=p+(q-p)*(i+.5)/n;t.lathe([(r*1.1,v*1.18) for r,v in BL],(u[0],y+.115,u[1]),6)
    def post(x,z,y,ball=1):
        B(.32,.98,.32,(x,y+.49,z));B(.40,.07,.40,(x,y+1.0,z))
        if ball:t.lathe([(0,0),(.08,0),(.05,.05),(.14,.16),(.16,.25),(.12,.36),(0,.41)],(x,y+1.03,z),12)
    def fence(P,y,gap=2.9,ball=1):
        for p,q in zip(P[:-1],P[1:]):
            p,q=np.array(p,float),np.array(q,float);l=np.linalg.norm(q-p);n=max(1,round(l/gap));d=(q-p)/l
            for i in range(n):balus(p+(q-p)*i/n+d*.16,p+(q-p)*(i+1)/n-d*.16,y)
            for i in range(1,n):u=p+(q-p)*i/n;post(*u,y,0)
        for p in P:post(*p,y,ball)
    B(4.40,.20,BF-ZF+.05,(0,U-.13,(ZF+BF)/2+.02));B(4.54,.08,BF-ZF+.12,(0,U-.06,(ZF+BF)/2+.03));zb=BF-.15;fence([(-1.94,ZF+.2),(-1.94,zb),(1.94,zb),(1.94,ZF+.2)],U,2.2)
    for x in(-2.62,2.62):
        for k in range(4):B(.40,.22,1.36-.30*k,(x*.80,U-.34-.20*k,ZF+(1.36-.30*k)/2),'stonec') if k<2 else None
    for q in(-1,1):   # the front steps between two low walls
        B(.34,.92,PF-ZF-.40,(q*2.33,.46,(PF+ZF)/2+.12));B(.44,.08,PF-ZF-.30,(q*2.33,.95,(PF+ZF)/2+.12));t.lathe([(0,0),(.20,0),(.16,.05),(.06,.15),(.08,.22),(.28,.42),(.34,.62),(.40,.70),(.36,.72),(0,.65)],(q*2.33,.98,PF-.32),16)
        B(.40,-GY+.10,1.75,(q*2.30,GY/2+.05,PF+.86));L_=1.5;ri=-GY/6;B(.045,.045,np.hypot(L_,ri*5)+.1,(q*1.98,.90-ri*.5-ri*2.5,PF+L_/2+.05),'black',rx=np.arctan2(ri*5,L_))
        for i in range(6):B(.026,.90,.026,(q*1.98,.45-ri*(i+.5)+.02,PF+.06+.30*i),'black')
    for q in(-1,1):B(.80,.07,PF-ZF,(q*2.12,-.036,(PF+ZF)/2),'stonec')   # the landing is wider than the gateway behind it
    B(4.66,.08,.30,(0,-.045,PF-.12));t.steps(-2.10,2.10,PF,1,5)
    # ---- scrolled gables on the younger half, each with a small roof running back into the big one
    def scroll(w,c,y,at,dp=1,k=1.):
        n=10
        for tw_,th,hw,hh in((0,1.05,2.05,1.15),(1.15,.95,1.42,.95),(2.10,.62,.80,.62)):
            hw,hh,y_=hw*k,hh*k,y+tw_*k;bar(w,c,y_+hh/2,at,-.16,2*hw,hh+.02,.36);bar(w,c,y_+hh+.02,at,-.10,2*hw+.26,.09,.56)
        for tw_,hw,hh in((1.15,1.42,.80),(2.10,.80,.52)):   # the curled sides
            for e in(-1,1):
                for i in range(6):
                    f0,f1=i/6,(i+1)/6;p=lambda f:(c+e*(hw+.62*(1-f)**1.7*(1.0 if tw_<2 else .85))*k,y+(tw_+hh*f)*k);a,b=p(f0),p(f1);l=np.hypot(b[0]-a[0],b[1]-a[1]);rb(w,l+.05,.15*k,.34,t.pt(w,(a[0]+b[0])/2,(a[1]+b[1])/2,at,-.14),np.arctan2(b[1]-a[1],b[0]-a[0]))
                    x0=min(a[0],b[0]) if e>0 else max(a[0],b[0]);wi=abs((a[0]+b[0])/2-(c+e*hw*k));bar(w,c+e*(hw*k+wi/2-.02),(a[1]+b[1])/2,at,-.18,wi+.04,abs(b[1]-a[1])+.02,.24)
                t.lathe([(0,0),(.16*k,0),(0,.02)],t.pt(w,c+e*(hw+.62)*k,y+tw_*k+.10,at,.03),8) if 0 else None
        hp=.62*k;[rb(w,1.02*k,.10,.50,t.pt(w,c+e*.43*k,y+(2.72+.34)*k,at,-.10),-e*.60) for e in(-1,1)];bar(w,c,y+2.92*k,at,-.16,.95*k,.34*k,.30);bar(w,c,y+3.10*k,at,-.16,.48*k,.30*k,.28)
        for e,hh in((-1.86,1.20),(1.86,1.20),(-1.22,2.15),(1.22,2.15)):t.lathe([(r*k*.8,v*k*.8) for r,v in OBE],t.pt(w,c+e*k,y+hh*k,at,-.12),4)
        t.lathe([(r*k,v*k) for r,v in OBE],t.pt(w,c,y+3.36*k,at,-.12),4)
        bar(w,c,y+.62*k,at,.025,.62*k,.80*k,.03,'black');frame(w,c,y+.22*k,y+1.02*k,at,.62*k,.10,.10,o=.05);bar(w,c,y+1.08*k,at,.06,.92*k,.08,.16);bar(w,c,y+.18*k,at,.06,.92*k,.08,.16);bar(w,c,y+.62*k,at,.04,.05,.80*k,.04);bar(w,c,y+.62*k,at,.04,.62*k,.05,.04)
        bar(w,c,y+1.62*k,at,.025,.34*k,.40*k,.03,'black');frame(w,c,y+1.42*k,y+1.82*k,at,.34*k,.07,.08,o=.05)
        for e in(-1,1):   # the little roof behind it
            a=.92;L_=2.9*k;D=4.4;cx_=c+e*.98*k*1.0;p=t.pt(w,cx_,y+1.60*k,at,-.30-D/2);l=2.35*k;rb(w,l,.07,D,p,-e*np.arctan(1.02),'terra')
    for c in PR:scroll(2,c,EV-.02,ZF);scroll(0,c,EV-.02,ZI,k=.9)
    scroll(2,30.06,EV-.02,ZF,k=1.22);scroll(3,1.2,EV-.02,XR);scroll(3,-9.9,EV-.02,XR)
    # ---- small dormers with oval windows in the baroque roofs
    def dorm(w,c,at,y):
        for q,W_,H_,D_,u,v,o,mt in((0,.98,1.0,1.7,0,.44,-.85,'ext'),(0,.50,.60,.03,0,.50,.008,'black'),(0,.04,.60,.04,0,.50,.02,'ext'),(0,.50,.04,.04,0,.50,.02,'ext')):bar(w,c+u,y+v,at,o,W_,H_,D_,mt)
        for e in(-1,1):bar(w,c+e*.33,y+.50,at,.02,.10,.80,.06)
        n=7
        for i in range(n):a=pi*(i+.5)/n;rb(w,.30,.07,1.85,t.pt(w,c+.52*np.cos(a),y+.92+.34*np.sin(a),at,-.80),a-pi/2,'terra');rb(w,.26,.09,.12,t.pt(w,c+.44*np.cos(a),y+.90+.28*np.sin(a),at,.05),a-pi/2)
        bar(w,c,y+1.0,at,-.02,.80,.30,.05)
    yr=lambda d:EV+SL*(d+OV)-.03
    for c in FL[::1]:dorm(2,c,ZF-1.35,yr(1.35)-.05);dorm(0,c,ZI+1.35,yr(1.35)-.05)
    for c in(-14.6,-9.4,-4.2,1.0):dorm(1,c,XL+1.35,yr(1.35)-.05);dorm(3,c,XLi-1.35,yr(1.35)-.05)
    for c in(-3.3,-16.0):dorm(3,c,XR-1.35,yr(1.35)-.05)
    for c in(-14.5,-8.,-1.5):dorm(1,c,XRi+1.35,yr(1.35)-.05)
    dorm(2,-32.1,ZF-1.35,yr(1.35)-.05);dorm(2,-28.0,ZF-1.35,yr(1.35)-.05)
    def chim(x,z,y0,y1,w=1.1,d=.75,ry=0):
        if ry:w,d=d,w
        B(w,y1-y0,d,(x,(y0+y1)/2,z));[B(w+e,.10,d+e,(x,y1-.02+.10*k,z)) for k,e in((0,.16),(1,.26))];B(w+.10,.08,d+.10,(x,y1-.55,z));[t.lathe([(0,0),(.14,0),(.11,.10),(.11,.40),(.15,.45),(0,.45)],(x+(0 if ry else s*w*.25),y1+.12,z+(s*d*.25 if ry else 0)),8,'terra') for s in(-1,1)]
    for x,z in((-20.,12.6),(-10.,11.4),(12.0,12.6),(20.9,11.4)):chim(x,z,EV+2.2,EV+5.4)
    for x,z in((-30.6,-7.0),(-29.5,3.4),(30.5,-13.),(29.6,-6.6),(30.6,3.6)):chim(x,z,EV+2.2,EV+5.4,ry=1)
    # ---- the arcade: round arches on columns, both sides; its ceiling
    for w,at in((1,XOl),(3,GX1+.14)):
        s=1 if w==3 else -1
        for k in range(8):
            z=ZI-BAY*k;z=min(ZI-.16,max(ZG1+.16,z));bar(w,z,1.75,at,-.17,.30,2.9,.30,'stonec') if k in(0,7) else (t.lathe([(0,0),(.32,0),(.32,.14),(.25,.22),(.24,.32),(.225,1.5),(.20,2.62),(.27,2.72),(.32,2.86),(0,2.86)],t.pt(w,z,0,at,-.20),14,'stonec'),B(.62,.12,.62,t.pt(w,z,2.92,at,-.20),'stonec'))
        for k in range(7):
            c=ZI-BAY*(k+.5);r=BAY/2-.28;n=14
            for i in range(n):
                u=-BAY/2+BAY*(i+.5)/n;yt=2.98+(1.34*np.sqrt(max(0,1-(u/r)**2)) if abs(u)<r else 0);bar(w,c+u,(yt+U-.35)/2,at,-.20,BAY/n+.004,U-.35-yt,.40)
            for i in range(11):a=pi*(i+.5)/11;rb(w,.44,.13,.10,t.pt(w,c+(r-.0)*np.cos(a)*1.0,2.98+1.34*np.sin(a)+.02,at,.02),a-pi/2,'stonec')
        c=(ZG1+ZI)/2;l=ZI-ZG1
        for y,h,e in((U-.42,.10,.07),(U-.16,.18,.12),(EA-.40,.07,.05),(EA-.10,.12,.20)):bar(w,c,y,at,e/2,l,h,e)
        drawn(w,ZG1+.1,ZI-.1,at,U+.02,EA-.48,.52)
    B(GX1-GX0+.02,.10,ZI-ZG1,((GX0+GX1)/2,4.50,(ZI+ZG1)/2))
    for k in range(8):
        z=ZI-BAY*k
        if 0<k<7:B(GX1-GX0,.20,.36,((GX0+GX1)/2,4.40,z),'stonec')
    # ---- the old palace: buttresses with pinnacles, small dormers in rows on the great roof, two thin turrets
    BU=[(0,ZG0,x) for x in(10.0,14.8,19.6,24.4,29.2,33.9)]+[(2,ZG1,x) for x in(10.35,14.8,19.6,24.4)]
    for w,at,x in BU:
        if w==0 and 14.<x<30 and 0:continue
        for y0,y1,d in((GY,3.0,.95),(3.0,6.2,.72),(6.2,8.7,.48)):bar(w,x,(y0+y1)/2,at,d/2,.62,y1-y0,d,'stonec');bar(w,x,y1+.03,at,d/2+.03,.70,.12,d+.08,'stonec')
        t.lathe([(0,0),(.20,0),(.20,.10),(.14,.16),(.03,.95),(.07,1.0),(.03,1.08),(0,1.16)],t.pt(w,x,8.75,at,.26),4,'stonec')
    hg=(ZG1-ZG0)/2+.40;zr=(ZG0+ZG1)/2;ry=EG+hg*SG;sl=t.g(EXT,'slate');B(XR-XOl+.8-2*hg+.1,.16,.24,((XOl+XR)/2,ry+.02,zr),'pcop')
    def pdorm(x,s,dd,k=1.):
        z=(ZG1+.40 if s>0 else ZG0-.40)-s*dd;y=EG+dd*SG;w=2 if s>0 else 0;bar(w,x,y+.30*k,z,-.45,.62*k,.80*k,.95);bar(w,x,y+.32*k,z,.03,.34*k,.44*k,.02,'black')
        for e in(-1,1):rb(w,.62*k,.05,1.25,t.pt(w,x+e*.20*k,y+.92*k,z,-.42),-e*.95,'terra')
        bar(w,x,y+.82*k,z,-.20,.40*k,.34*k,.36)
    for s in(-1,1):
        for x in np.arange(9.4,30.,3.4):pdorm(x,s,1.5)
        for x in np.arange(11.1,29.,3.4):pdorm(x,s,3.5,.8)
    for x in((XOl+XR)/2-7.2,(XOl+XR)/2+7.2):
        t.lathe([(0,0),(.55,0),(.55,1.1),(.66,1.16),(.66,1.26),(0,1.26)],(x,ry-.55,zr),8,'pcop');[t.lathe([(0,0),(.05,0),(.045,1.0),(0,1.0)],(x+.44*np.sin(a),ry+.70,zr+.44*np.cos(a)),5,'pcop') for a in(np.arange(8)+.5)*pi/4];t.lathe([(0,0),(.62,0),(.62,.10),(.40,.55),(.22,1.2),(.07,2.6),(0,3.4)],(x,ry+1.68,zr),8,'pcop');vane(x,ry+4.95,zr,.75)
    # ---- the dark tower: corner stones, string courses, a gallery of small arches, a tall slate spire with four small ones and four lights
    TL,TR,TB,TQ=TX0-.14,TX1+.14,TZ0-.14,LF;cx,cz=(TL+TR)/2,(TB+TQ)/2;hw=(TR-TL)/2
    for x in(TL,TR):
        for z in(TB,TQ):
            i=0;y=-.02
            while y<TT-.9:
                if x<0 or y>EG+1.2 and (z>-25 or y>EG+3) or (z>-25 and 0):
                    l=(.66,.40) if i%2 else (.40,.66);sx,sz=np.sign(x-cx),np.sign(z-cz);St(l[0],.42,.09,(x-sx*(l[0]/2-.035),y+.22,z-sz*.010));St(.09,.42,l[1]-.09,(x-sx*.010,y+.22,z-sz*(l[1]/2+.010)))
                y+=.45;i+=1
    def band(y,h,e):St(2*hw+2*e,h,2*hw+2*e,(cx,y,cz))
    for y,h,e in((U-.10,.18,.08),(V-.12,.18,.08),(14.55,.18,.09)):
        if y>EG:band(y,h,e)
        else:
            for w,at in((2,TQ),(0,TB),(1,TL)):bar(w,cx if al(w) else cz,y,at,e/2,2*hw+(2*e if al(w) else 0),h,e,'stonec')
    for w in range(4):   # windows painted dark high up, the clock, the gallery on brackets
        at=(TB,TL,TQ,TR)[w];u0=cx if al(w) else cz
        if w!=3 or 1:clock(w,u0,16.4,at,.95) if w in(1,2) else None
        for i in range(9):bar(w,u0+(i-4)*.62,TT-.50,at,.12,.24,.56,.26,'stonec')
        for i in range(8):bar(w,u0+(i-3.5)*.66,TT+.34,at+(.20 if w>1 else -.20),.0,.36,.56,.03,'black')
        if w in(0,3):bar(w,u0,16.2,at,.01,.9,1.7,.03,'black');frame(w,u0,15.35,17.05,at,.9,.16,.10,'stonec');bar(w,u0,17.14,at,.05,1.3,.18,.14,'stonec');bar(w,u0,15.28,at,.05,1.3,.14,.16,'stonec')
    band(TT-.18,.16,.24);band(TT+.34,.94,.20);band(TT+.84,.12,.30);ys=TT+.90;pyr(sl,'slate',cx,cz,(hw+.24)*1.36,ys,8.4,4,pi/4,1.);B(.14,1.0,.14,(cx,ys+8.5,cz),'copper');vane(cx,ys+8.9,cz,1.25)
    for ex in(-1,1):
        for ez in(-1,1):
            x,z=cx+ex*(hw+.02),cz+ez*(hw+.02);t.lathe([(0,-1.5),(.12,-1.45),(.50,-.60),(.60,-.46),(.60,1.12),(.70,1.18),(.70,1.28),(0,1.28)],(x,TT,z),8,'stonec');pyr(sl,'slate',x,z,.78,TT+1.27,3.3,8);t.lathe([(0,0),(.05,0),(.11,.10),(.05,.22),(.014,.32),(.012,.74),(0,.75)],(x,TT+4.5,z),10,'brass')
            for a in range(8):v=a*pi/4;B(.15,.68,.03,(x+.565*np.sin(v),TT+.46,z+.565*np.cos(v)),'black',ry=v)
    for w in range(4):
        d=(0,-1) if w==0 else (-1,0) if w==1 else (0,1) if w==2 else (1,0);x,z=cx+d[0]*hw*.86,cz+d[1]*hw*.86;at=z if al(w) else x;u=x if al(w) else z;bar(w,u,ys+1.25,at,-.30,.76,1.0,1.0,'stonec');bar(w,u,ys+1.28,at,.21,.36,.56,.03,'black');[rb(w,.66,.07,1.25,t.pt(w,u+e*.23,ys+1.95,at,-.28),-e*.85,'slate') for e in(-1,1)]
    # ---- the round and many-sided towers
    BX=[(q[2],q[3],q[4],q[5],q[8],q[9]) for k,q in enumerate(RM) if k<EXT and k not in PLAN['round']]
    inr=lambda x,y,z:any(a-.10<x<b+.10 and c-.10<z<d+.10 and f-.1<y<f+g+.05 for a,b,c,d,f,g in BX)
    def arc(cx,cz,r0,r1,y0,y1,mat='ext',n=36):
        mm=t.m if mat=='ext' else t.g(EXT,mat)
        n=max(n,72)
        for i in range(n):
            if any(inr(cx+r1*np.cos(q),max((y0+y1)/2,y1-.05),cz+r1*np.sin(q)) for q in(2*pi*i/n,2*pi*(i+1)/n)):continue
            spiral.wedge(mm,mat,cx,cz,r0,r1,2*pi*i/n,2*pi*(i+1)/n,y0,y1,1)
    B0=B
    def B(w,h,d,p,mat='ext',**k):   # nothing of a tower's dress may come through into a room
        if not inr(*p):B0(w,h,d,p,mat,**k)
    ro=RO(OH);cx,cz=OX_,OZ_   # the observatory under a copper dome with a slit
    for y0,y1,e in((GY,.22,.10),(U-.24,U-.02,.09),(TG-.78,TG-.68,.07),(TG-.26,TG-.12,.18),(TG-.12,TG+.02,.30)):arc(cx,cz,ro-.05,ro+e,y0,y1,'stonec')
    for i in range(30):a=(i+.5)*2*pi/30;B(.20,.30,.24,(cx+(ro+.10)*np.cos(a),TG-.44,cz+(ro+.10)*np.sin(a)),'stonec',ry=pi/2-a)
    r=ro-.05;t.lathe([(0,0),(r,0),(r,.55)]+[(r*np.cos(a),.55+r*.98*np.sin(a)) for a in np.linspace(.12,pi/2-.04,10)]+[(0,.55+r*.98)],(cx,TG,cz),32,'pcop')
    for i in range(16):
        a=i*2*pi/16
        for k in range(5):b0,b1=k*pi/10,(k+1)*pi/10;p0,p1=np.array([r*np.cos(b0),.55+r*.98*np.sin(b0)]),np.array([r*np.cos(b1),.55+r*.98*np.sin(b1)]);q=(p0+p1)/2;l=np.hypot(*(p1-p0));an=np.arctan2(p1[1]-p0[1],p1[0]-p0[0]);i%4 or 1;B(l,.05,.07,(cx+(q[0]+.02)*np.cos(a),TG+q[1]+.02,cz+(q[0]+.02)*np.sin(a)),'pcop',ry=-a,rz=an) if k<4 else None
    for k in range(6):b=.10+k*.22;q=(r+.05)*np.cos(b),.55+(r+.05)*.98*np.sin(b);a=-pi*.75;B(.10,.92,.80,(cx+q[0]*np.cos(a),TG+q[1],cz+q[0]*np.sin(a)),'black',ry=-a,rz=b)
    vane(cx,TG+.55+r*.98,cz,.9)
    ro=RO(KH);cx,cz=KX_,KZ_   # the round tower by the kitchen
    for y0,y1,e in((GY,.22,.10),(U-.36,U-.28,.06),(U-.24,U-.02,.10),(TK-.72,TK-.64,.06),(TK-.28,TK-.10,.20),(TK-.10,TK+.02,.32)):arc(cx,cz,ro-.05,ro+e,y0,y1)
    vane(cx,TK+.0+(ro+.34)*1.75,cz)
    for k in range(4):a=pi/4+k*pi/2;ry_=pi/2-a;q=ro-.35;y=TK+.75;P=lambda o,v:(cx+(q+o)*np.cos(a),v,cz+(q+o)*np.sin(a));B(.80,1.0,1.1,P(-.45,y),ry=ry_);B(.44,.60,.03,P(.105,y+.05),'black',ry=ry_);[B(.62,.06,1.35,(P(-.45,0)[0]-e*.22*np.sin(a),y+.74,P(-.45,0)[2]+e*.22*np.cos(a)),'terra',ry=ry_,rz=e*.80) for e in(-1,1)]
    ro=RO(QH);cx,cz=QX,QZ   # the squat stone one with a wooden walk under its roof
    for y0,y1,e in((GY,.30,.12),(4.35,4.55,.10)):arc(cx,cz,ro-.05,ro+e,y0,y1,'stonec')
    for i in range(20):a=(i+.5)*2*pi/20;c_,s_=np.cos(a),np.sin(a);[B(.24,.22,.30+.22*k,(cx+(ro+.10+.09*k)*c_,TQ_-2.55+.22*k,cz+(ro+.10+.09*k)*s_),'stonec',ry=pi/2-a) for k in range(3)]
    arc(cx,cz,ro-.05,ro+.38,TQ_-1.98,TQ_-.02,'cedar',40)
    for i in range(20):a=i*2*pi/20;c_,s_=np.cos(a),np.sin(a);B(.12,1.96,.10,(cx+(ro+.40)*c_,TQ_-1.0,cz+(ro+.40)*s_),'walnut',ry=pi/2-a);i%2 and B(.46,.44,.04,(cx+(ro+.385)*np.cos(a+.157),TQ_-.82,cz+(ro+.385)*np.sin(a+.157)),'black',ry=pi/2-a-.157)
    for i in range(3):
        for w_,y in((0,5.6),):a=-pi*.5+i*pi*.42;B(.14,1.0,.05,(cx+(ro+.01)*np.cos(a),y,cz+(ro+.01)*np.sin(a)),'black',ry=pi/2-a)
    vane(cx,TQ_+(ro+.46)*1.35,cz)
    O=lambda e:OCT(AX,AZ,(AH+.14+e)/np.cos(pi/8))   # the eight-sided garden room under a bulb of green copper
    for y,h,e in((-.40,.98,.10),(.10,.24,.08),(U-.34,.09,.05),(U-.16,.20,.09),(TA-.62,.08,.06),(TA-.20,.16,.22),(TA-.04,.10,.34)):
        P=O(e/2)
        for k in range(8):a,b=P[k],P[(k+1)%8];l=np.hypot(b[0]-a[0],b[1]-a[1]);inr((a[0]+b[0])/2,y,(a[1]+b[1])/2) or B(l+e*.40,h,e+.04,((a[0]+b[0])/2,y,(a[1]+b[1])/2),ry=pi/2-(k+1)*pi/4)
    for k,(x,z) in enumerate(O(-.02)):
        for y0,y1 in((.22,U-.40),(U,TA-.66)):B(.34,y1-y0,.34,(x,(y0+y1)/2,z),ry=-(pi/8+k*pi/4));B(.44,.20,.44,(x,y1-.10,z),ry=-(pi/8+k*pi/4));B(.44,.22,.44,(x,y0+.11,z),ry=-(pi/8+k*pi/4))
        t.lathe([(r*1.2,h*1.2) for r,h in FIN],(x,TA+.02,z),8)
    r=AH+.40;t.lathe([(0,0),(r,0),(r*1.0,.10),(r*.90,.55),(r*.72,.95),(r*.52,1.20),(r*.44,1.32),(0,1.32)],(AX,TA+.01,AZ),24,'pcop');y=TA+1.32;t.lathe([(0,0),(1.40,0),(1.40,1.25),(1.56,1.34),(1.56,1.46),(0,1.46)],(AX,y,AZ),8)
    for k in range(8):a=k*pi/4;q=1.40*np.cos(pi/8);B(.46,.82,.03,(AX+q*np.sin(a),y+.66,AZ+q*np.cos(a)),'black',ry=a)
    t.lathe(BUL(1.46,4.2),(AX,y+1.44,AZ),20,'pcop');vane(AX,y+5.5,AZ,1.1)
    # ---- the lane: five tiny houses, no two the same color or height
    for k in range(5):
        x0,x1=(LX[k] if k else LX[0]-.14),LX[k+1];E=LEV[k];mt=TINY[k];dc,wc=HD[k],HWN[k];o=.022;O=sorted([(dc-.43,dc+.43,-.04,1.98),(wc-.52,wc+.52,.90,1.90)]);X=x0+.01
        for a,b,lo,hi in O+[(x1-.01,)*2+(0,0)]:
            if a-X>.02:bar(2,(X+a)/2,(E-.08)/2,LF,o,a-X,E-.06,.045,mt)
            if b>a:bar(2,(a+b)/2,(hi+E-.05)/2,LF,o,b-a,E-.05-hi,.045,mt);lo>.1 and bar(2,(a+b)/2,(lo-.03)/2,LF,o,b-a,lo+.04,.045,mt)
            X=b
        bar(2,(x0+x1)/2,.12,LF,.05,x1-x0-.02,.30,.10,'stonec');bar(2,(x0+x1)/2,E-.03,LF,.07,x1-x0-.02,.10,.14,'cedar');bar(2,x0+.05,E/2,LF,.05,.10,E,.06) if k%2 else None
        c=x0+.62 if k%2 else x1-.62;zc=(LZ0-.14+LF)/2;yt=E+2.07*.92;B(.52,1.5,.52,(c,yt+.05,zc-.5));B(.66,.10,.66,(c,yt+.80,zc-.5));t.lathe([(0,0),(.13,0),(.10,.08),(.10,.34),(.14,.38),(0,.38)],(c,yt+.84,zc-.5),8,'terra')
        if k in(1,3):   # a little gabled window in the roof
            c=(x0+x1)/2;yy=E+.70;bar(2,c,yy+.32,LF-.62,-.45,.84,.90,.95);bar(2,c,yy+.36,LF-.62,.03,.50,.50,.02,'black');bar(2,c,yy+.36,LF-.62,.045,.04,.50,.03);[rb(2,.74,.06,1.3,t.pt(2,c+e*.26,yy+1.0,LF-.62,-.42),-e*.75,'terra') for e in(-1,1)];bar(2,c,yy+.86,LF-.62,-.20,.5,.34,.42)
        B(.05,.05,.60,(x1-.55 if k%2 else x0+.55,E-.42,LF+.32),'black');q=x1-.55 if k%2 else x0+.55;B(.46,.32,.04,(q,E-.66,LF+.40),'walnut');B(.38,.24,.05,(q,E-.66,LF+.40),mt)   # a sign without words
    # the wall between the lane and the court: coping, a round-headed gate, a row of lanterns
    zc=(CB+LE)/2;B(XOl-XLi,.12,.44,((XOl+XLi)/2,3.05,zc),'stonec');B(XOl-XLi,.14,.30,((XOl+XLi)/2,3.17,zc),'terra')
    for w,at in((2,CB),(0,LE)):
        for u in(-12.17,-9.83):bar(w,u,1.35,at,.05,.34,2.78,.14,'stonec')
        for i in range(9):a=pi*(i+.5)/9;rb(w,.44,.34,.14,t.pt(w,-11.0+1.14*np.cos(a),2.42+.42*np.sin(a),at,.05),a-pi/2,'stonec')
    B(.44,.12,LF+18.14+.0 if 0 else abs(LF+18.14),(XLi-.11,3.05,(LF-18.14)/2),'stonec');B(.30,.14,abs(LF+18.14),(XLi-.11,3.17,(LF-18.14)/2),'terra')
    bar(0,(LX[0]+TX0)/2-.1,.12,LZ0-.14,.05,TX0-LX[0],.30,.10,'stonec')
    # the garden terrace and its steps
    B(16.1,.08,.30,(22.0,-.045,TE+.12));t.steps(20.2,23.8,TE,-1,5);fence([(20.0,TE+.18),(14.18,TE+.18),(14.18,ZG0-1.0)],0);fence([(24.0,TE+.18),(29.82,TE+.18),(29.82,ZG0-1.0)],0)
    for q in(-1,1):x=22+q*2.06;B(.44,-GY+.12,1.8,(x,GY/2+.06,TE-.90));t.lathe([(0,0),(.20,0),(.16,.05),(.06,.15),(.08,.22),(.28,.42),(.34,.62),(.40,.70),(.36,.72),(0,.65)],(x,.12,TE-1.5),16)
    for x,y,z,w in((-6.95,2.75,ZI,0),(-9.65,2.75,ZI,0),(-2.62,3.1,ZF,2),(2.62,3.1,ZF,2),(20.6,2.9,ZG0,0),(23.4,2.9,ZG0,0),(-12.9,2.3,CB,2),(-9.1,2.3,CB,2),(-15.6,2.2,LE,0),(-6.0,2.2,LE,0),(-22.,2.2,LE,0)):   # iron lanterns
        s=1 if w==2 else -1;zz=z+s*.34;B(.035,.035,.36,(x,y+.02,z+s*.17),'black');t.lathe([(0,.30),(.02,.30),(.15,.15),(.15,.12),(0,.12)],(x,y-.30,zz),6,'black');t.lathe([(0,.12),(.11,.12),(.08,-.18),(0,-.18)],(x,y-.30,zz),6,'white');t.lathe([(0,-.18),(.10,-.18),(.04,-.26),(0,-.28)],(x,y-.30,zz),6,'black')

COVE=[(0,-.26),(.016,-.26),(.016,-.22),(.036,-.20),(.036,-.145),(.090,-.09),(.090,-.052),(.138,-.052),(.138,0)]
VS,VR=5.30,3.55;NB=5
def vault(x,z):   # the great hall: five bays, in each the vault rises over the windows as well as across the room
    x0,x1,z0,z1=RM[r_('great')][2:6];b=(x1-x0)/NB;f=lambda v:np.sqrt(np.maximum(0,1-np.asarray(v,float)**2));u=((np.asarray(x,float)-x0)/b)%1*2-1;v=(np.asarray(z,float)-(z0+z1)/2)/((z1-z0)/2);return VS+VR*np.maximum(f(u),f(v))
CHN=[('great',10+4.8*(k+.5),-24.5,5.58,VS+VR-.15) for k in range(5)]+[('lib',-30.06,z,6.58,HL) for z in(-13.4,-6.8,-.2)]+[('pav',AX,AZ,4.98,HL)]
LEDGE=((1,2.80,((-18.0,-15.5),(-13.7,-10.3),(-8.5,-5.1),(-3.3,.1),(1.9,5.88))),(1,5.71,((-18.0,-15.5),(-13.7,-10.3),(-8.5,-5.1),(-3.3,.1),(1.9,5.88))),(3,2.80,((-18.0,-7.75),(-5.85,5.88))))
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    beam={r_(i) for i in('hall','curio','kitchen','screen','treas','tst','star','bed2','bed3','brk')};plain={r_(i) for i in('kitchen','wash','sbath','bath2','screen','treas','brk','epas','h1','h2','h3','h4','h5','star','tst')};tiny={r_(f'h{k}') for k in range(1,6)}
    for r,q in enumerate(RMS):
        if r in OUT or Y0[r]<-1 or r in PLAN['round']:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];i=q[0]
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=(lambda y_:(lambda c,v,o:(c,y_+v,b+s*o) if al else (b+s*o,y_+v,c)));x=lo
            if r not in beam|tiny and i!='great':vic.mold(g((r,w),'white'),'white',COVE,lo,hi,pt(y+h))
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:H_=.14 if r in plain|tiny else .26;put(r,w,p-x,H_,.022,(x+p)/2,H_/2,.011);r in plain|tiny or put(r,w,p-x,.035,.032,(x+p)/2,H_+.012,.016)
                x=k
        if r in beam|tiny:   # dark beams
            m=g((r,4),'walnut');al=x1-x0>z1-z0;a0,a1,b0,b1=(x0,x1,z0,z1) if al else (z0,z1,x0,x1);wells=[(k['cx'],k['cz'],k['r1']+.12) for k in PLAN['stairs'] if k['a']==r and 'cx' in k];wd,ht=(.12,.12) if r in tiny else (.20,.22);n=max(2,round((a1-a0)/(1.0 if r in tiny else 1.5)))
            for k in range(1,n):
                c=a0+(a1-a0)*k/n;S_=[(b0,b1)]
                for cx,cz,R_ in wells:
                    v=(cx,cz) if al else (cz,cx);d=abs(c-v[0])
                    if d<R_+wd/2:e=np.sqrt(max(0,(R_+wd/2)**2-d*d));S_=[(p,q_) for p0,q0 in S_ for p,q_ in((p0,min(q0,v[1]-e)),(max(p0,v[1]+e),q0)) if q_-p>.05]
                for p,q_ in S_:L_=q_-p;e=(p+q_)/2;K.B(m,'walnut',wd if al else L_,ht,L_ if al else wd,(c,y+h-ht/2-.002,e) if al else (e,y+h-ht/2-.002,c),r=.008,seg=.9)
        if i in('salon','dining','ball','draw','state','lib','gal','mins','orch','gate','libg'):   # plaster frames with rounded ends on the ceiling, a rose in the middle of each
            m=g((r,4),'white');al=x1-x0>z1-z0;L_=max(x1-x0,z1-z0);n=max(1,round(L_/8.2));sw=min(x1-x0,z1-z0)
            for k in range(n):
                c=(x0 if al else z0)+L_*(k+.5)/n;cx,cz=(c,(z0+z1)/2) if al else ((x0+x1)/2,c);P_,F,U_=K.lathe([(.0,-.05),(.05,-.05),(.10,-.030),(.16,-.045),(.24,-.045),(.28,-.022),(.36,-.030),(.42,-.030),(.45,0)],32);m.add('white',P_+np.array((cx,y+h,cz)),F,U_)
                a_,b_=(L_/n/2-.45,sw/2-.60);a_,b_=(a_,b_) if al else (b_,a_);pts=[]
                for v in np.linspace(0,2*pi,49):cs,sn=np.cos(v),np.sin(v);pts.append((cx+a_*np.sign(cs)*abs(cs)**.42,y+h-.012,cz+b_*np.sign(sn)*abs(sn)**.42))
                K.tube(m,'white',np.array(pts),.032,6)
    # the vault of the great hall and its looping ribs
    r=r_('great');x0,x1,z0,z1=RMS[r][2:6];m=g((r,4),'white');b=(x1-x0)/NB;hw=(z1-z0)/2;c=(z0+z1)/2;th=np.linspace(0,pi,17)
    X=np.concatenate([x0+b*k+b/2*(1-np.cos(th[(1 if k else 0):])) for k in range(NB)]);Z=c-hw*np.cos(np.linspace(0,pi,33));V=np.array([(x,vault(min(max(x,x0+1e-6),x1-1e-6),z),z) for x in X for z in Z]);F=[];nz=len(Z)
    for a in range(len(X)-1):
        for k in range(nz-1):p=a*nz+k;F+=[(p,p+nz,p+1),(p+1,p+nz,p+nz+1)]
    m.add('white',V,np.array(F),V[:,[0,2]])
    m=g((r,4),'stone');u=np.linspace(0,1,49)
    def rib(P,rad=.060):
        run=[]
        for x,z in list(P)+[(1e9,0)]:
            if x0+.02<=x<=x1-.02 and z0+.02<=z<=z1-.02:run.append((x,float(vault(x,z))-.045,z))
            else:
                if len(run)>2:K.tube(m,'stone',np.array(run),rad,6)
                run=[]
    for k in range(NB+1):
        xk=x0+b*k
        for s in(-1,1):
            for amp in(1.,.5):   # from each pier a rib swings out over the neighboring bay and comes back to the pier on the other side
                rib([(xk+s*b*amp*np.sin(pi*v)**(1. if amp==1 else 1.3),c-hw*np.cos(pi*v)) for v in u],.060 if amp==1 else .048)
    for k in range(NB):   # rosettes of six petals where they meet
        xc=x0+b*(k+.5)
        for j in range(6):a=j*pi/3;rib([(xc+1.02*np.cos(a)+1.02*np.cos(v),c+1.02*np.sin(a)+1.02*np.sin(v)) for v in np.linspace(a+pi*2/3,a+pi*4/3,13)],.045)
        y=float(vault(xc,c));P_,F_,U_=K.lathe([(0,-.16),(.10,-.14),(.20,-.08),(.24,0),(0,0)],14);m.add('stone',P_+np.array((xc,y,c)),F_,U_)
    for k in range(NB+1):   # half columns along the walls that carry them
        for w,z,s in((0,z0,1),(2,z1,-1)):
            xk=min(max(x0+b*k,x0+.16),x1-.16);mm=g((r,w),'stone');P_,F_,U_=K.lathe([(0,0),(.24,0),(.24,.30),(.17,.42),(.15,.5),(.15,4.75),(.20,4.85),(.26,5.10),(.28,5.32),(0,5.32)],14);mm.add('stone',P_+np.array((xk,0,z+s*.10)),F_,U_)
    for i,x,z,y,yt in CHN:   # chains for the lamps in the tall rooms
        m=g((r_(i),4),'black');K.B(m,'black',.022,yt-y,.022,(x,(y+yt)/2,z));K.B(m,'black',.16,.05,.16,(x,yt-.03,z),r=.01)
    # the vault of the gateway side of the entrance hall stays flat; ledges between the rows of shelves in the library
    x0,x1=RMS[r_('lib')][2:4]
    for w,y,S_ in LEDGE:
        x,s=(x0,1) if w==1 else (x1,-1);k=g((r_('lib'),w),'walnut')
        for a,b in S_:
            for yy,h,d in((y,.12,.56),(y+.08,.05,.62)):vic.bx(k,'walnut',d,h,b-a-.01,(x+s*d/2,yy,(a+b)/2))
    # the ballroom: white pilasters between mirrors and windows
    r=r_('ball');x0,x1,z0,z1=RMS[r][2:6]
    for w,z,s in((0,z0,1),(2,z1,-1)):
        k=g((r,w),'white')
        for x in(-25.2,-21.85,-15.2,-12.9,-6.65,-3.4):
            for a,h,c,d in((.34,3.60,2.05,.07),(.44,.30,.15,.11),(.46,.12,3.90,.12),(.40,.10,3.76,.10)):vic.bx(k,'white',a,h,d,(x,U+c,z+s*d/2),r=.006,seg=.9)
REG=dict(n='Bohemian castle',model='Bohemian castle',style='Bohemian castle',look=8,after='castle',heat='rad()',tp="[('bt_wood','#6b4630')]",ent=['porch',0,16.8,0],
 note='Castles on the hills of Bohemia grew for many hundreds of years, and nobody pulled the old parts down. So one castle can show you every style in turn: a hall with a stone vault from about 1500, a wing with stones only painted on its walls and scrolls on its gables, and a long sunny front that is two hundred years younger. The people who worked there often lived in tiny houses built right against the castle wall.',
 hs=dict(sky='sky2',r0=39,yr=1740,sz='Extra large',d='A whole castle on a hill: a gateway under a clock turret, two inner courtyards with an arcade between them, about forty rooms and a lane of five tiny colored houses. There is a great hall under a stone vault of looping ribs, a round stair hall, a two-story library, a mirror ballroom, a room for a whole orchestra, an observatory under a copper dome and a dark tower with a room for watching the stars.'),
 lot="""n='Bohemian castle',big=1,D=34.0,gy=.90,dx=0.,px=0,front=(0,19.4),drive=(21.5,2.6),ground='lawn',yard='bohem',lab=29.0,letter='mblack',
  body=[(-34.14,-2.5,7.86,16.14),(2.5,34.14,7.86,16.14),(-34.14,-25.98,-18.14,8.0),(25.98,34.14,-18.86,8.0),(3.86,34.14,-30.14,-18.86),(-2.04,4.02,-29.14,-23.06),(-26.0,-2.04,-27.34,-23.06),(-26.2,-25.9,-23.2,-18.0),(-33.7,-26.4,-25.4,-18.2),(-40.8,-34.1,7.7,14.3),(34.1,41.0,7.5,14.5),(34.1,41.4,-28.1,-20.9)],
  flat=[(-2.5,2.5,7.8,17.7),(-25.98,25.98,-23.1,7.86),(14.0,30.0,-34.4,-30.1)],step=[(-2.1,2.1,17.65,19.4,-.02,-.90),(20.2,23.8,-36.1,-34.35,-.90,-.02)],
  low=[(-2.55,-2.08,16.1,19.5,-.90,1.),(2.08,2.55,16.1,19.5,-.90,1.),(14.0,20.1,-34.4,-34.0,0,1.),(23.9,30.0,-34.4,-34.0,0,1.),(14.0,14.4,-34.4,-31.0,0,1.),(29.6,30.0,-34.4,-31.0,0,1.),(19.7,20.2,-36.2,-34.4,-.90,1.),(23.8,24.3,-36.2,-34.4,-.90,1.),(-25.98,-12.0,-18.95,-18.65,0,3.),(-10.0,3.86,-18.95,-18.65,0,3.)]+[(x-.26,x+.26,z-.26,z+.26,0,3.) for x in(4.06,9.74) for z in(4.07,.27,-3.52,-7.32,-11.11,-14.91)],
  path=[(0,19.2),(0,16.6)],back=[(22,-36.4),(22,-34.),(22,-30.8)],wstep=[(-2.2,2.2,17.6,19.6),(20.1,23.9,-36.3,-34.3)],edge=[(-34.2,34.2,7.8,16.2),(-34.2,34.2,-18.9,8.0),(-26.3,-1.9,-27.4,-18.),(-2.1,4.1,-29.2,-18.),(3.8,34.2,-30.2,-18.),(-34.0,-26.0,-25.7,-18.),(-41.0,-34.1,7.6,14.4),(34.1,41.2,7.3,14.7),(34.1,41.7,-28.4,-20.6),(-2.55,2.55,16.1,17.8),(13.95,30.05,-34.45,-30.1)],
  lamps=[(-2.62,16.9,2.8,.9),(2.62,16.9,2.8,.9),(22,-31.0,2.8,.8)],park=[('car_classic',-15.0,20.5,'#6b1f2a',pi*.5,.0)],court=(-20.5,20.5,17.8,26.8)""",
 yard="('ca_org',-3.6,18.6,0),('ca_org',3.6,18.6,0)")
