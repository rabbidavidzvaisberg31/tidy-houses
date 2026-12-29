"""A very large château in the Loire manner: a tall square keep between four round towers, a double winding stair of stone in the middle of it that comes out on a roof terrace under a lantern,
two long wings round a forecourt, eight-sided pavilions at their ends and stair turrets in the corners. Our own design; it copies no building."""
import numpy as np,make as K,vic
from math import pi
from ext import *
import spiral
OAK=(.46,.34,.22);STO=(.70,.66,.58);TIL=(.66,.50,.40);WOOD='white'
G=0;U,U2,U3=5.20,10.30,15.30;H1,H2,HW,H3,HL=4.90,4.75,3.70,4.60,9.90;GY=-.90
KP,MH=11.0,5.50;ZS=-1.0;LX0,LX1,LZ0,LZ1=11.18,22.94,-5.2,3.4;AX0,AX1,AZ1=23.06,31.0,22.0   # the keep, the hall's half width; the side wings; the arms
HT,HP,HS=3.4,3.1,2.2;CX,CT=11.18+HT,9.5;PX,PZ=27.03,22.18+HP;SX,SZ=20.60,3.58+HS;RT=float(np.hypot(HT,.75))+.14;RS=float(np.hypot(HS,.75))+.14
RM=[];ID={}
def R(i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1):ID[i]=len(RM);RM.append((i,n,x0,x1,z0,z1,fc,yaw,y,h))
def M(i,n,s,x0,x1,z0,z1,*a,**k):R(i,n,*((x0,x1) if s>0 else (-x1,-x0)),z0,z1,*a,**k)   # the same, on the right (1) or on the left (-1)
def T(i,n,cx,cz,h,*a,**k):R(i,n,cx-h,cx+h,cz-h,cz+h,*a,**k)
R('hall','Great stair hall',-MH,MH,-KP,KP,STO,0);M('lib','Two-story library',-1,MH+.12,KP,-KP,ZS-.12,OAK,.4,h=HL);M('wond','Room of wonders',-1,MH+.12,KP,ZS,KP,OAK,.4);M('dining','State dining room',1,MH+.12,KP,ZS,KP,OAK,-.4);M('kitchen','Kitchen',1,MH+.12,KP,-KP,ZS-.12,TIL,-.4)
T('tnw','Round study',-CX,-CT,HT,OAK,.5);T('tsw','Map and globe room',-CX,CT,HT,OAK,.5);T('tse','Round breakfast room',CX,CT,HT,OAK,-.5);T('pantry','Round pantry',CX,-CT,HT,TIL,-.5)
M('mus','Music room',-1,LX0,LX1,LZ0,LZ1,OAK,.4);M('salon','Garden drawing room',1,LX0,LX1,LZ0,LZ1,OAK,-.4);M('ball','Ballroom',-1,AX0,AX1,LZ0,AZ1,OAK,0);M('oran','Orangery',1,AX0,AX1,LZ0,AZ1,STO,0)
T('card','Game pavilion',-PX,PZ,HP,OAK,.3);T('tea','Tea pavilion',PX,PZ,HP,TIL,-.3);T('stg','Winding stair',SX,SZ,HS,STO,-.4);T('wash','Guest bathroom',-SX,SZ,HS,TIL,.4)
R('land','Upper stair hall',-MH,MH,-KP,KP,OAK,0,U,H2);M('libg','Library gallery',-1,MH+.12,KP,ZS,3.4,OAK,.4,U,H2);M('bed1','Tower bedroom',-1,MH+.12,KP,3.52,KP,OAK,.4,U,H2);T('tw1','Round dressing room',-CX,CT,HT,OAK,.5,U,H2)
M('morn','Linen and sewing room',1,MH+.12,KP,ZS,3.4,OAK,-.4,U,H2);M('bed2','Blue bedroom',1,MH+.12,KP,3.52,KP,OAK,-.4,U,H2);T('tw2','Round bathroom',CX,CT,HT,TIL,-.5,U,H2);M('mbath','Bath hall',1,MH+.12,KP,-KP,ZS-.12,TIL,-.4,U,H2)
M('port','Portrait gallery',-1,LX0,LX1,LZ0,LZ1,OAK,.4,U,HW);M('ante','Antechamber',-1,AX0,AX1,LZ0,LZ1,OAK,.4,U,HW);M('state','State bedroom',-1,AX0,AX1,LZ1+.12,15.4,OAK,0,U,HW);M('sbath','Marble bathroom',-1,AX0,AX1,15.52,AZ1,TIL,0,U,HW);T('sdres','Dressing pavilion',-PX,PZ,HP,OAK,.3,U,HW)
M('bill','Billiard room',1,LX0,LX1,LZ0,LZ1,OAK,-.4,U,HW);M('studio','Painting studio',1,AX0,AX1,LZ0,AZ1,OAK,0,U,HW);T('view','Lookout pavilion',PX,PZ,HP,OAK,-.3,U,HW);T('stu','Top of the winding stair',SX,SZ,HS,STO,-.4,U,HW)
R('top','Gallery under the lantern',-MH,MH,-KP,KP,OAK,0,U2,H3)
EXT=len(RM);ZF=KP+.14;XK=KP+.14;PF=14.4;TB=-15.4;OX,OZ0,OZ1=35.4,5.0,16.0;RF=9.0
R('porch','Front steps',-3.6,3.6,ZF,PF,STO,.1,G,3.0);R('terr','Garden terrace',-9.6,9.6,TB,-ZF,STO,pi,G,3.0);R('oter','Orangery terrace',AX1+.14,OX,OZ0,OZ1,STO,-pi/2,G,3.0);R('balc','Balcony',-2.6,2.6,ZF,12.70,STO,.1,U,2.8);R('roof','Roof terrace',-RF,RF,-RF,RF,STO,0,U3,3.4)
W=[];D=[];r_=lambda q:ID[q]
def win(i,w,c,hw,y0,y1,n=2):
    for q in c:W.append((r_(i),w,round(q-hw,4),round(q+hw,4),y0,y1,n))
def door(a,b,c,hw,h):D.append((r_(a),r_(b),round(c-hw,4),round(c+hw,4),h))
A1,B1=.55,4.10;A2,B2=.55,3.65;A3,B3=.55,3.15
for i,y0,y1 in(('hall',A1,B1),('land',A2,B2),('top',.55,3.60)):
    for w in(0,2):win(i,w,(-3.7,3.7),.70,y0,y1)
win('top',0,(0,),.70,.55,3.60);win('top',2,(0,),.70,.55,3.60);win('land',0,(0,),.70,A2,B2)
KW=(6.95,9.65);NK=tuple(-q for q in KW[::-1])
win('lib',0,NK,.62,A1,B1);win('lib',0,NK,.62,U+A2,U+B2);win('wond',2,NK,.62,A1,B1);win('dining',2,KW,.62,A1,B1);win('kitchen',0,KW,.62,1.20,B1);win('bed1',2,NK,.62,A2,B2);win('bed2',2,KW,.62,A2,B2);win('mbath',0,KW,.62,A2,B2)
def tow(i,s,t,y0,y1,c=.55,o=2.12):   # a round room on the keep's corner: windows away from the house. s: 1 right, t: 1 front
    w=2 if t>0 else 0;v=3 if s>0 else 1;z=CT*t;win(i,w,(s*CX,s*(CX+o)),c,y0,y1,1);win(i,v,(z,z+t*o),c,y0,y1,1)
for i,s,t in(('tnw',-1,-1),('tsw',-1,1),('tse',1,1),('pantry',1,-1)):tow(i,s,t,.70,3.70)
for i,s in(('tw1',-1),('tw2',1)):tow(i,s,1,.60,3.40)
for i,s in(('card',-1),('tea',1)):win(i,2,(s*PX,),.75,.45,4.0);[win(i,w,(PZ,),.75,.45,4.0) for w in(1,3)]
for i,s in(('sdres',-1),('view',1)):win(i,2,(s*PX,),.75,A3,B3);[win(i,w,(PZ,),.75,A3,B3) for w in(1,3)]
win('stg',2,(SX,),.36,1.9,3.6,1);win('wash',2,(-SX,),.36,1.3,3.3,1);win('stu',2,(SX,),.36,1.2,3.0,1)
LB=(19.0,21.4);LF=(12.9,15.6);OW=(-3.1,.4,3.9,7.4,10.9,14.4,17.9);IW=(9.4,12.9,16.4,19.9)
for i,s,y0,y1 in(('mus',-1,A1,B1),('salon',1,A1,B1),('port',-1,A3,B3),('bill',1,A3,B3)):win(i,0,[s*q for q in LB],.65,y0,y1);win(i,2,[s*q for q in LF],.65,y0,y1)
win('ball',1,OW,.70,A1,B1);win('ball',3,IW,.70,A1,B1);win('oran',3,[q for q in OW if q not in(10.9,)],1.05,.35,4.15);win('oran',1,IW,1.05,.35,4.15)
win('ball',0,(-29.0,-25.1),.70,A1,B1);win('oran',0,(25.1,29.0),.95,.35,4.15)
win('ante',1,OW[:2],.70,A3,B3);win('ante',0,(-29.0,-25.1),.70,A3,B3);win('state',1,OW[3:6],.70,A3,B3);win('state',3,IW[:2],.70,A3,B3);win('sbath',1,(17.9,),.70,A3,B3);win('sbath',3,IW[3:],.70,A3,B3)
win('studio',3,OW,.70,A3,B3);win('studio',1,IW,.70,A3,B3);win('studio',0,(25.1,29.0),.70,A3,B3)
door('hall','lib',-5.5,.65,2.7);door('hall','wond',5.2,.65,2.7);door('hall','dining',5.2,.80,2.8);door('hall','kitchen',-5.5,.50,2.5);door('lib','wond',-8.3,.50,2.5);door('dining','kitchen',8.3,.50,2.5)
door('lib','tnw',-CT,.50,2.5);door('wond','tsw',CT,.50,2.5);door('dining','tse',CT,.50,2.5);door('kitchen','pantry',-CT,.50,2.5);door('wond','mus',1.7,.65,2.7);door('dining','salon',1.7,.65,2.7)
door('mus','ball',-1.2,.80,2.9);door('salon','oran',-1.2,.80,2.9);door('ball','card',-PX,.60,2.7);door('oran','tea',PX,.60,2.7);door('salon','stg',SX,.45,2.4);door('mus','wash',-SX,.45,2.4)
door('land','libg',.9,.65,2.5);door('land','bed1',5.6,.50,2.5);door('land','morn',.9,.65,2.5);door('land','bed2',5.6,.50,2.5);door('land','mbath',-4.6,.50,2.5);door('bed1','tw1',CT,.50,2.4);door('bed2','tw2',CT,.50,2.4)
door('libg','port',1.7,.65,2.5);door('morn','bill',1.7,.65,2.5);door('port','ante',-1.2,.65,2.6);door('ante','state',-PX,.60,2.5);door('state','sbath',-PX,.50,2.4);door('sbath','sdres',-PX,.50,2.4);door('bill','studio',-1.2,.65,2.6);door('studio','view',PX,.60,2.5);door('bill','stu',SX,.45,2.3)
door('hall','porch',0,1.05,3.1);door('hall','terr',0,.95,3.0);door('land','balc',0,.75,2.8);door('oran','oter',10.9,1.0,3.0)
def _s(a,b,a0,**k):return spiral.plan(r_(a),r_(b),0.,0.,2.60,a0,s=1,n=26,r0=.66,frame='stone#cfc8b8',mt='limest#dcd6c8',hr='stone#cfc8b8',bal=1,**k)
ST=[q for a,b in(('hall','land'),('land','top'),('top','roof')) for q in(_s(a,b,100,dbl=1),_s(a,b,280,dbl=2))]
def _w(a,b,n):return spiral.plan(a,b,SX,SZ,1.72,300,s=1,n=n,r0=.13,frame='stone#cfc8b8',mt='limest#dcd6c8',hr='stone#cfc8b8',bal=1)
PLAN=dict(clip=10.,H=H1,tx=.20,u0=.73,hdri='je_gray_park',style='chato',midrail=False,rail='oak',ground=1,gy=GY,lot=[0,6,38,32],path=[0,0,18.],foot=[0,6.,35.,24.],rooms=RM,win=W,doors=D,over=[(r_('libg'),r_('lib'),-10.7,-5.95,U,U+3.7)],
 out={i:(5,) for i in range(EXT,EXT+5)},bare=[],sky=[],stairs=ST+[_w(r_('stg'),r_('stu'),27)],
 round={**{r_(i):dict(flat=.75) for i in('tnw','tsw','tse','pantry','tw1','tw2','stg','wash','stu')},**{r_(i):dict(flat=.75,kind='oct') for i in('card','tea','sdres','view')}})
import base as Bs
CS='#'
Bs.cellar(PLAN,[('cst','Foot of the winding stair',SX-HS,LX1,LZ1+.18,SZ+HS,Bs.ST,-.4,'plain'),('mech','Boiler room',LX0,LX1,LZ0,LZ1,Bs.CO,-.4,'raw'),('wine','Vaulted wine cellar',-MH,KP,-KP,ZS-.12,Bs.ST,-.4,'vault'),('base','Cellar',-MH,KP,ZS,KP,Bs.ST,-.4,'raw')],[(0,1,SX-.45,SX+.45,2.05),(1,2,-3.6,-2.6,2.05),(1,3,1.2,2.2,2.05),(2,3,0.,1.0,2.05)],_w(0,r_('stg'),14))
XW,ZW0,ZW1,XI,ZA=AX1+.14,LZ0-.14,LZ1+.14,AX0-.14,AZ1+.14;EV=U+HW+.36;EK=U2+.45;ET=U3-.16;TT=EK+.95;TP=EV+.75;TQ=EV+3.1;OV=.30;IK,SK=2.30,1.90;IW_,SW=2.05,1.62;YK=EK+IK*SK;YW=EV+IW_*SW;TS=2.05
OPN=[(3 if s>0 else 1,t*CT-.50,t*CT+.50,0,2.5,s*XK) for s in(-1,1) for t in(-1,1)]+[(3 if s>0 else 1,CT-.50,CT+.50,U,U+2.4,s*XK) for s in(-1,1)]+[(2,s*SX-.45,s*SX+.45,0,2.4,ZW1) for s in(-1,1)]+[(2,SX-.45,SX+.45,U,U+2.3,ZW1)]+[(2,s*PX-.60,s*PX+.60,y,y+h,ZA) for s,y,h in((-1,0,2.7),(1,0,2.7),(1,U,2.5))]+[(2,-PX-.50,-PX+.50,U,U+2.4,ZA)]
# every stretch of outside wall: side, from, to, where, foot, top
SEG=[(2,-XK,-MH-.14,ZF,GY,EK),(2,-MH-.14,MH+.14,ZF,GY,ET),(2,MH+.14,XK,ZF,GY,EK),(0,-XK,-MH-.14,-ZF,GY,EK),(0,-MH-.14,MH+.14,-ZF,GY,ET),(0,MH+.14,XK,-ZF,GY,EK)]
for s,w in((1,3),(-1,1)):
    v=4-w;m=lambda a,b:(a,b) if s>0 else (-b,-a);SEG+=[(w,ZW1,ZF,s*XK,GY,EK),(w,-ZF,ZW0,s*XK,GY,EK),(w,ZW0,ZW1,s*XK,EV-.5,EK),(0,*m(XK,XW),ZW0,GY,EV),(2,*m(XK,XI),ZW1,GY,EV),(w,ZW0,ZA,s*XW,GY,EV),(v,ZW1,ZA,s*XI,GY,EV),(2,*m(XI,XW),ZA,GY,EV)]
OCT=lambda cx,cz,r:[(cx+r*np.cos(pi/8+k*pi/4),cz+r*np.sin(pi/8+k*pi/4)) for k in range(8)]
def planes(PL,wins,doors,tw):
    s=Shell(PL,wins,list(doors)+OPN,EXT);W=s.wall
    for w,a,b,at,y0,y1 in SEG:
        if y0<0:W(w,3,a,b,GY,-.04,at)
        W(w,0,a,b,max(y0,-.04),y1-.08,at)
    for q in(-1,1):
        w=3 if q>0 else 1
        for a,b in((6.5,ZF),(-ZF,-6.5)):W(w,0,a,b,EK-.4,ET-.08,q*(MH+.14))   # the middle part stands up between the roofs
    r=r_;C=COL[0];f=lambda i,m,a,b,w:(tw.wall(r(i),m,a,b,C,tuple(k for k in range(4) if k!=w),.14),tw.wall(r(i),m,a,b,C,(w,),.08))
    for i,j,q,t in(('tnw',None,-1,-1),('tsw','tw1',-1,1),('tse','tw2',1,1),('pantry',None,1,-1)):
        w=1 if q>0 else 3;f(i,3,GY,-.04,w);f(i,0,-.04,U-.12 if j else TT,w);j and f(j,0,U-.12,TT,w);tw.cone(q*CX,t*CT,RT+.32,TT+.02,TS,32)
    for i,j,q in(('wash',None,-1),('stg','stu',1)):f(i,3,GY,-.04,0);f(i,0,-.04,U-.12 if j else TQ,0);j and f(j,0,U-.12,TQ,0);tw.cone(q*SX,SZ,RS+.26,TQ+.02,2.6,24)
    for i,j,q in(('card','sdres',-1),('tea','view',1)):
        f(i,3,GY,-.04,0);f(i,0,-.04,U-.12,0);f(j,0,U-.12,TP,0);Q=OCT(q*PX,PZ,(HP+.14)/np.cos(pi/8)+.36);y=TP+.02;t=np.array([q*PX,y+5.3,PZ])
        for k in range(8):
            A,B=(np.array([a[0],y,a[1]]) for a in(Q[k],Q[(k+1)%8]));u=B-A;L=np.linalg.norm(u);u/=L;dn=(A+B)/2-t;d=np.linalg.norm(dn);n=np.cross(u,dn/d);n=n if n[1]>0 else -n;s.slope(t-u*L/2,tuple(u),L,tuple(dn/d),d,n,[(0,d),(L,d),(L/2,0)])
    # steep roofs up to a flat top; ends: which of the short ends slope too (else they run into something)
    def mans(x0,x1,z0,z1,ye,ic,sl,W0=1,W1=1,F=1,Bk=1):
        d=ic*np.hypot(1,sl);y=ye+ic*sl;X,Z=x1-x0,z1-z0;a,b=ic*bool(W0),ic*bool(W1);e,g=ic*bool(Bk),ic*bool(F)
        if F:s.slope((x0,y,z1-ic),(1,0,0),X,(0,-ic*sl,ic),d,(0,1,sl),[(0,d),(X,d),(X-b,0),(a,0)])
        if Bk:s.slope((x1,y,z0+ic),(-1,0,0),X,(0,-ic*sl,-ic),d,(0,1,-sl),[(0,d),(X,d),(X-a,0),(b,0)])
        if W0:s.slope((x0+ic,y,z0),(0,0,1),Z,(-ic,-ic*sl,0),d,(-sl,1,0),[(0,d),(Z,d),(Z-g,0),(e,0)])
        if W1:s.slope((x1-ic,y,z1),(0,0,-1),Z,(ic,-ic*sl,0),d,(sl,1,0),[(0,d),(Z,d),(Z-e,0),(g,0)])
    k=ZF+OV
    mans(MH+.14,XK+OV,-k,k,EK,IK,SK,W0=0);mans(-XK-OV,-MH-.14,-k,k,EK,IK,SK,W1=0)
    for q in(-1,1):
        m=lambda a,b:(a,b) if q>0 else (-b,-a);mans(*m(9.9,XI+IW_),ZW0-OV,ZW1+OV,EV-.012,IW_,SW,W0=0,W1=0);mans(*m(XI-OV,XW+OV),ZW0-OV,ZA+OV,EV,IW_,SW)
    for w,a,b,at in((2,-3.6,3.6,PF),(1,ZF,PF,-3.6),(3,ZF,PF,3.6),(0,-9.6,9.6,TB),(1,TB,-ZF,-9.6),(3,TB,-ZF,9.6),(3,OZ0,OZ1,OX),(0,XW,OX,OZ0),(2,XW,OX,OZ1)):W(w,3,a,b,GY,-.02,at)
FIN=[(0,0),(.07,0),(.04,.06),(.10,.16),(.11,.24),(.05,.34),(.02,.44),(0,.72)]   # a small stone pinnacle, or a lead one
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar,m=t.B,t.bar,t.m
    def rb(tr,w,W,h,d,p,rz,mat='ext'):tr.B(W,h,d,p,mat,rz=rz) if w in(0,2) else tr.B(d,h,W,p,mat,rx=-rz)
    def cross(tr,gl,w,a,b,lo,hi,at):   # a tall window with a stone cross in it, in a molded frame
        bar=tr.bar;c=(a+b)/2;W=b-a;H=hi-lo;q=(lo+hi)/2;gl is None or tr.sash(gl,w,a,b,lo,hi,at);yt=lo+H*.62
        if W>.95:bar(w,c,q,at,-.035,.10,H,.11)
        bar(w,c,yt,at,-.035,W,.09,.11)
        for u in(a-.075,b+.075):bar(w,u,q,at,.02,.15,H+.04,.07)
        for u in(a-.155,b+.155):bar(w,u,q+.04,at,.035,.05,H+.12,.10)
        bar(w,c,hi+.085,at,.025,W+.36,.17,.08);bar(w,c,hi+.19,at,.06,W+.44,.05,.15);bar(w,c,lo-.05,at,.06,W+.44,.10,.17)
    for w,a,b,lo,hi,at in wins:cross(t,glass,w,a,b,lo,hi,at)
    CR={**{r_(i):(q*CX,p*CT,HT) for i,q,p in(('tnw',-1,-1),('tsw',-1,1),('tw1',-1,1),('tse',1,1),('tw2',1,1),('pantry',1,-1))},**{r_(i):(q*PX,PZ,HP) for i,q in(('card',-1),('sdres',-1),('tea',1),('view',1))},**{r_(i):(q*SX,SZ,HS) for i,q in(('stg',1),('stu',1),('wash',-1))}}
    for r,w,a,b,lo,hi,_ in PLAN['win']:   # those in the towers bend with the wall
        if r in CR:x,z,h=CR[r];gl=[];y=RM[r][8];cross(Trim(g,(EXT,100+10*r+w),GY),gl,w,a,b,lo+y,hi+y,(z-h-.14,x-h-.14,z+h+.14,x+h+.14)[w]);glass.append(('r',r,*gl[0]))
    for i,q in(('tnw',-1),('pantry',1)):   # the back towers are taller than the rooms in them: windows that are only painted dark
        r=r_(i)
        for w,c in((0,q*CX),(0,q*(CX+2.12)),(3 if q>0 else 1,-CT),(3 if q>0 else 1,-CT-2.12)):
            k=Trim(g,(EXT,100+10*r+w),GY);at=(-CT-HT-.14,q*CX-HT-.14,0,q*CX+HT+.14)[w];cross(k,None,w,c-.55,c+.55,U+.60,U+3.40,at);k.bar(w,c,U+2.0,at,-.005,1.08,2.78,.03,'black')
    def gable(w,c,y,at,W,hh,o=.0,rose=1):   # a stone dormer top: a steep gable between two pinnacles, a small rose in it
        n=6;hs=W/2
        for i in range(n):f=1-(i+.5)/n;bar(w,c,y+hh*(i+.5)/n,at,o-.13,2*hs*f+.02,hh/n+.004,.30)
        l=np.hypot(hs+.06,hh+.06);an=np.arctan2(hh+.06,hs+.06)
        for e in(-1,1):
            p=t.pt(w,c+e*(hs+.02)/2,y+hh/2+.03,at,o-.11);rb(t,w,l,.09,.40,p,-e*an);k=t.pt(w,c+e*(hs+.13),y-.02,at,o-.08);B(.20,.44,.20,(k[0],k[1]-.02,k[2]));B(.25,.06,.25,(k[0],k[1]+.21,k[2]));t.lathe(FIN,(k[0],k[1]+.23,k[2]),6)
        k=t.pt(w,c,y+hh+.02,at,o-.10);t.lathe(FIN,k,8);bar(w,c,y+.0,at,o-.06,W+.30,.08,.42)
        k=t.pt(w,c,y+hh*.33,at,o+.02);rr=min(.26,hs*.38)
        for i in range(8 if rose else 0):a=i*pi/4+pi/8;q=t.pt(w,c+rr*np.sin(a)*(1 if w==2 else -1),y+hh*.33+rr*np.cos(a),at,o+.03);rb(t,w,rr*.80,.05,.05,q,-a if w==2 else a)
        bar(w,c,y+hh*.33,at,o+.012,rr*1.3,rr*1.3,.02,'black')
    for c in(-3.7,0,3.7):
        for w,at in((2,ZF),(0,-ZF)):gable(w,c,ET+.04,at,1.86 if c else 2.3,1.9 if c else 2.7,.10)
    def dorm(w,c,at,y,k=1.):   # a whole stone dormer standing on the edge of a roof
        y+=.02;bar(w,c,y+.72*k,at,-.60,1.24*k,1.50*k,1.44);bar(w,c,y+.70*k,at,.13,.72*k,1.12*k,.02,'black');bar(w,c,y+.70*k,at,.15,.07,1.12*k,.05);bar(w,c,y+.90*k,at,.15,.72*k,.07,.05)
        for e in(-1,1):bar(w,c+e*.43*k,y+.72*k,at,.14,.14,1.34*k,.09)
        gable(w,c,y+1.47*k,at,1.30*k,1.25*k,.14,0)
        for e in(-1,1):p=t.pt(w,c+e*.34*k,y+1.96*k,at,-1.12);an=np.arctan2(1.25,.68);L_=1.42*k;B(L_,.05,1.9,p,'slate',rz=-e*an) if w in(0,2) else B(1.9,.05,L_,p,'slate',rx=e*an)
    for q in(-1,1):
        w,v=(3,1) if q>0 else (1,3);dorm(2,q*8.3,ZF,EK,1.15);dorm(0,q*8.3,-ZF,EK,1.15)
        for c in LB:dorm(0,q*c,ZW0,EV)
        for c in LF:dorm(2,q*c,ZW1,EV)
        for c in OW[::2]:dorm(w,c,q*XW,EV)
        for c in IW:dorm(v,c,q*XI,EV)
        for c in(25.1,29.0):dorm(0,q*c,ZW0,EV)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17)
        for u in(a-.16,b+.16):bar(w,u,(lo+hi)/2,at,.06,.30,hi-lo,.14)
        bar(w,c,hi+.16,at,.07,b-a+.70,.32,.16);bar(w,c,hi+.36,at,.13,b-a+.90,.08,.30)
    for e in(-1,1):   # the front door stands between two columns, under a gable of its own
        x=e*1.62;t.lathe([(0,0),(.24,0),(.24,.12),(.17,.20),(.16,.30),(.155,2.0),(.135,2.95),(.20,3.06),(.24,3.20),(0,3.20)],(x,0,ZF+.32),14);B(.50,.16,.58,(x,3.28,ZF+.26))
    B(3.90,.26,.62,(0,3.49,ZF+.28));B(4.10,.08,.72,(0,3.66,ZF+.32));gable(2,0,3.72,ZF,2.6,.98,.30,1)
    # string courses, and the deep cornice on little blocks
    for w,l0,l1,at,y0,E in SEG:
        c,l=(l0+l1)/2,l1-l0;x=l+(.16 if w in(0,2) else 0);L=[(.10,.24,.07),(U-.27,.09,.05),(U-.14,.18,.08)] if y0<0 else []
        if y0<0 and E>U2:L+=[(U2-.20,.16,.07)]
        for y,h,e in L+[(E-.47,.08,.05),(E-.18,.13,.17),(E-.05,.09,.27)]:bar(w,c,y,at,e/2,l+(2*e if w in(0,2) else e*.0),h,e)
        n=max(1,round(l/.55))
        for i in range(n):bar(w,l0+l*(i+.5)/n,E-.34,at,.07,.18,.20,.15)
    for w,at in((2,ZF),(0,-ZF)):   # flat pilasters on the keep
        for x in(-MH-.02,-2.1,2.1,MH+.02):
            for y0,y1 in((.22,U-.36),(U,U2-.30),(U2-.10,ET-.55)):bar(w,x,(y0+y1)/2,at,.03,.34,y1-y0,.07);bar(w,x,y0+.10,at,.05,.44,.20,.11);bar(w,x,y1-.10,at,.05,.46,.20,.12);bar(w,x,(y0+y1)/2,at,.07,.17,.17,.03)
    # the towers: foot, bands, a crown on stone brackets
    def arc(cx,cz,r0,r1,y0,y1,mat='ext',n=36):
        mm=t.m if mat=='ext' else t.g(EXT,mat)
        for i in range(n):spiral.wedge(mm,mat,cx,cz,r0,r1,2*pi*i/n,2*pi*(i+1)/n,y0,y1,1)
    VANE=[(0,-.30),(.17,-.28),(.09,0),(.19,.16),(.21,.28),(.09,.44),(.03,.56),(.018,1.7),(0,1.72)]
    def vane(x,y,z,k=1.):t.lathe([(r*k,h*k) for r,h in VANE],(x,y,z),12,'copper');[B((.62-.12*i)*k,.09*k,.012,(x+.02+(.62-.12*i)*k/2,y+(1.55-.095*i)*k,z),'copper') for i in range(4)]
    for cx,cz,ro,tt,cv,sl,bands,lk in[(q*CX,p*CT,RT,TT,.32,TS,1,1) for q in(-1,1) for p in(-1,1)]+[(q*SX,SZ,RS,TQ,.26,2.6,1,0) for q in(-1,1)]:
        arc(cx,cz,ro-.05,ro+.10,GY,-.02);arc(cx,cz,ro-.05,ro+.07,-.02,.22)
        for y,h,e in((U-.27,.09,.05),(U-.14,.18,.08),(tt-.66,.10,.07),(tt-.20,.12,.24),(tt-.08,.10,.32)):arc(cx,cz,ro-.05,ro+e,y-h/2,y+h/2)
        n=round(ro*10)
        for i in range(n):
            a=(i+.5)*2*pi/n
            for k in range(2):r=ro+.05+.05*k;B(.17,.16,.12+.10*k,(cx+r*np.cos(a),tt-.50+.15*k,cz+r*np.sin(a)),ry=pi/2-a)
        vane(cx,tt+.02+(ro+cv)*sl,cz,1.25 if lk else 1.)
        for k in range(4 if lk else 0):   # slate-roofed windows round the cone
            a=pi/4+k*pi/2;ry=pi/2-a;r=ro-.30;y=tt+.75;cs,sn=np.cos(a),np.sin(a);P=lambda o,v:(cx+(r+o)*cs,v,cz+(r+o)*sn);B(.86,1.30,1.2,P(-.50,y+.05),ry=ry);B(.50,.82,.03,P(.105,y+.12),'black',ry=ry);B(.06,.82,.05,P(.12,y+.12),ry=ry);B(.50,.06,.05,P(.12,y+.22),ry=ry);B(1.08,.08,.36,P(.0,y+.74),ry=ry)
            for i in range(5):f=1-(i+.5)/5;B(1.0*f,.185,.26,P(.02,y+.86+.18*i),ry=ry)
            t.lathe(FIN,P(.02,y+1.72),6)
        if not lk:   # narrow windows that climb with the stair
            for k,a in enumerate((.35,1.15,1.95)):
                y=U+HW+.55+.42*k;a=(a if cx>0 else pi-a);r=ro+.012;B(.34,.95,.03,(cx+r*np.cos(a),y,cz+r*np.sin(a)),'black',ry=pi/2-a)
                for e in(-1,1):b=a+e*.105;B(.11,1.15,.09,(cx+(r+.02)*np.cos(b),y,cz+(r+.02)*np.sin(b)),ry=pi/2-b)
    for q in(-1,1):   # the eight-sided pavilions: a pilaster at each corner, bands, a small lantern on the roof
        r=(HP+.14);O=lambda e:OCT(q*PX,PZ,(r+e)/np.cos(pi/8))
        for y,h,e in((-.46,.86,.10),(.10,.24,.07),(U-.27,.09,.05),(U-.14,.18,.08),(TP-.52,.08,.06),(TP-.20,.13,.20),(TP-.07,.10,.32)):
            P=O(e/2)
            for k in range(8):a,b=P[k],P[(k+1)%8];l=np.hypot(b[0]-a[0],b[1]-a[1]);B(l+e*.40,h,e+.04,((a[0]+b[0])/2,y,(a[1]+b[1])/2),ry=pi/2-(k+1)*pi/4)
        for k,(x,z) in enumerate(O(-.02)):
            for y0,y1 in((.22,U-.36),(U,TP-.58)):B(.30,y1-y0,.30,(x,(y0+y1)/2,z),ry=-(pi/8+k*pi/4));B(.38,.20,.38,(x,y1-.10,z),ry=-(pi/8+k*pi/4));B(.38,.20,.38,(x,y0+.10,z),ry=-(pi/8+k*pi/4))
        y=TP+5.3-.95;L=lambda P,n=8,mat='ext':t.lathe(P,(q*PX,y,PZ),n,mat);L([(0,0),(.86,0),(.86,.24),(.78,.30),(0,.30)],mat='copper')
        for k in range(8):a=(k+.5)*pi/4;t.lathe([(0,0),(.09,0),(.06,.08),(.055,1.05),(.09,1.14),(0,1.14)],(q*PX+.66*np.sin(a),y+.30,PZ+.66*np.cos(a)),6)
        L([(0,1.42),(.82,1.42),(.90,1.52),(0,1.56)]);L([(0,1.56),(.84,1.56),(.70,1.84),(.40,2.10),(.14,2.36),(.05,2.6),(0,2.6)],14,'slate');vane(q*PX,y+2.85,PZ)
    # little turrets that grow out of the arms' back corners, high up
    for q in(-1,1):
        x,z=q*(XW-.05),ZW0+.05;y=U-.5;t.lathe([(0,y-1.5),(.12,y-1.45),(.30,y-1.1),(.36,y-1.0),(.62,y-.55),(.70,y-.45),(1.0,y),(1.02,y+.12),(.95,y+.16),(.95,EV+.5),(1.06,EV+.60),(1.10,EV+.76),(0,EV+.76)],(x,0,z),18)
        t.lathe([(0,EV+.74),(1.22,EV+.74),(.55,EV+2.5),(0,EV+3.9)],(x,0,z),18,'slate');vane(x,EV+4.1,z,.9)
        for a in((-pi/4,) if q>0 else (-3*pi/4,)):
            for e in(-.8,.0,.8):b=a+e;B(.30,1.0,.05,(x+.95*np.cos(b),U+1.9,z+.95*np.sin(b)),'black',ry=pi/2-b);B(.44,.09,.12,(x+.96*np.cos(b),U+2.45,z+.96*np.sin(b)),ry=pi/2-b);B(.44,.09,.12,(x+.96*np.cos(b),U+1.36,z+.96*np.sin(b)),ry=pi/2-b)
    # chimneys as tall as little houses, with panels of slate
    def chim(x,z,y0,y1,w=1.50,d=.95,ry=0):
        if ry:w,d=d,w
        B(w,y1-y0,d,(x,(y0+y1)/2,z));[B(w+e,.12+.02*k,d+e,(x,y1-.02+.12*k,z)) for k,e in((0,.22),(1,.34))];B(w+.14,.10,d+.14,(x,y1-1.75,z));B(w+.14,.10,d+.14,(x,y1-.42,z))
        for s in(-1,1):
            for o in(-1,1):B(w*.30,.80,.02,(x+o*w*.24,y1-1.08,z+s*(d/2+.005)),'slate');B(.02,.80,d*.30,(x+s*(w/2+.005),y1-1.08,z+o*d*.24),'slate')
        for s in(-1,1):t.lathe([(0,0),(.17,0),(.13,.12),(.13,.42),(.17,.47),(0,.47)],(x+(0 if ry else s*w*.25),y1+.14,z+(s*d*.25 if ry else 0)),8,'terra')
    for q in(-1,1):
        for z in(-5.6,5.6):chim(q*10.0,z,YK-2.6,YK+4.6,ry=1)
        for x in(7.2,):chim(q*x,10.0,YK-2.4,YK+4.0);chim(q*x,-10.0,YK-2.4,YK+4.0)
        for z in(1.6,12.5):chim(q*27.0,z,YW-.4,YW+2.9)
        chim(q*16.4,-.9,YW-.4,YW+2.6)
    chim(-22.95,1.75,12.2,16.2,ry=1)
    # the flat tops: lead edges and an iron cresting; pinnacles on the corners
    def crest(p,q,yt,k=1.):
        p,q=np.array(p,float),np.array(q,float);l=np.linalg.norm(q-p);ry=0 if abs(p[1]-q[1])<.01 else pi/2;c=(p+q)/2;B(l,.03,.03,(c[0],yt+.30*k,c[1]),'black',ry=ry);n=round(l/.42)
        for i in range(1,n):u=p+(q-p)*i/n;h=(.46 if i%2 else .28)*k;B(.026,h,.026,(u[0],yt+.08+h/2,u[1]),'black');i%2 and B(.10,.10,.016,(u[0],yt+.08+h+.02,u[1]),'black',ry=ry,rz=pi/4)
    def top(x0,x1,z0,z1,y,E=(1,1,1,1)):   # E: edges back, left, front, right
        B(x1-x0+.14,.14,z1-z0+.14,((x0+x1)/2,y,(z0+z1)/2),'slate')
        for e,p,q in((0,(x0,z0),(x1,z0)),(2,(x0,z1),(x1,z1)),(1,(x0,z0),(x0,z1)),(3,(x1,z0),(x1,z1))):
            if E[e]:l=np.hypot(q[0]-p[0],q[1]-p[1]);B(l+.26 if e%2==0 else .14,.10,.14 if e%2==0 else l+.26,((p[0]+q[0])/2,y+.05,(p[1]+q[1])/2),'copper');crest(p,q,y)
        for x in(x0,x1):
            for z in(z0,z1):t.lathe([(0,0),(.12,0),(.06,.12),(.14,.28),(.15,.38),(.06,.52),(.02,.64),(.015,1.3),(0,1.32)],(x,y+.08,z),10,'copper')
    for q in(-1,1):
        m=lambda a,b:(a,b) if q>0 else (-b,-a);x0,x1=XI-OV+IW_,XW+OV-IW_;top(*m(x0,x1),ZW0-OV+IW_,ZA+OV-IW_,YW);z0,z1=ZW0-OV+IW_,ZW1+OV-IW_
        B(x0-10.2,.14,z1-z0+.14,(q*(x0+10.2)/2,YW-.02,(z0+z1)/2),'slate');crest(m(10.9,x0)[:1]+(z1,),m(10.9,x0)[1:]+(z1,),YW-.02)
    # the roof terrace: its parapet, the lead round it, and the lantern over the stair
    xo=XK+OV-IK;zo=ZF+OV-IK
    for q in(-1,1):
        B(xo-RF+.10,.16,2*zo+.1,(q*(xo+RF)/2,YK-.0,0),'slate');B(2*MH+.28,.10,ZF-RF-.02,(0,ET-.03,q*(ZF+RF)/2),'slate');B(xo-MH-.1,.14,zo-RF+.06,(q*(xo+MH)/2,YK,(zo+RF)/2),'slate');B(xo-MH-.1,.14,zo-RF+.06,(q*(xo+MH)/2,YK,-(zo+RF)/2),'slate')
    for q in(-1,1):B(2*RF+.44,.34,.22,(0,U3-.16,q*(RF+.11)));B(.22,.34,2*RF+.44,(q*(RF+.11),U3-.16,0))
    B(2*RF+.1,.16,2*RF+.1,(0,U3-.125,0),'slate') if 0 else None
    BL=[(.056,0),(.034,.11),(.064,.32),(.040,.48),(.054,.60)]
    def balus(p,q,y,sp=.30):
        p,q=np.array(p,float),np.array(q,float);l=np.linalg.norm(q-p);ry=0 if abs(p[1]-q[1])<.01 else pi/2;c=(p+q)/2;B(l,.12,.18,(c[0],y+.06,c[1]),ry=ry);B(l,.10,.20,(c[0],y+.87,c[1]),ry=ry);B(l,.04,.26,(c[0],y+.94,c[1]),ry=ry);n=max(2,round(l/sp))
        for i in range(n):u=p+(q-p)*(i+.5)/n;t.lathe([(r*1.1,v*1.18) for r,v in BL],(u[0],y+.115,u[1]),6)
    def post(x,z,y,ball=1):
        B(.32,.98,.32,(x,y+.49,z));B(.40,.07,.40,(x,y+1.0,z))
        if ball:t.lathe([(0,0),(.08,0),(.05,.05),(.14,.16),(.16,.25),(.12,.36),(0,.41)],(x,y+1.03,z),12)
    def fence(P,y,gap=2.9,ball=1):   # balustrade along a line of corners, with a post at least every few meters
        for p,q in zip(P[:-1],P[1:]):
            p,q=np.array(p,float),np.array(q,float);l=np.linalg.norm(q-p);n=max(1,round(l/gap));d=(q-p)/l
            for i in range(n):balus(p+(q-p)*i/n+d*.16,p+(q-p)*(i+1)/n-d*.16,y)
            for i in range(1,n):u=p+(q-p)*i/n;post(*u,y,0)
        for p in P:post(*p,y,ball)
    e=RF+.10;fence([(-e,-e),(e,-e),(e,e),(-e,e),(-e,-e)],U3,3.05)
    y=U3;O=lambda P,h,n=8,mat='ext':t.lathe(P,(0,y+h,0),n,mat)
    for k in range(8):   # eight stone columns, arches between them
        a=(k+.5)*pi/4;x,z=3.02*np.sin(a),3.02*np.cos(a);t.lathe([(0,0),(.27,0),(.27,.20),(.19,.30),(.17,.40),(.165,2.4),(.145,3.55),(.22,3.70),(.27,3.86),(0,3.86)],(x,y,z),12);B(.50,.22,.50,(x,y+3.97,z),ry=a)
        b=k*pi/4;R0=3.02*np.cos(pi/8);w=2*3.02*np.sin(pi/8)
        for i in range(9):   # the arch
            c=pi*(i+.5)/9;hw=w/2-.20;px,py=-hw*np.cos(c),3.20+hw*.86*np.sin(c)-.05;L_=hw*pi/9*1.08;q=np.array([R0*np.sin(b)+px*np.cos(b),R0*np.cos(b)-px*np.sin(b)]);B(.17,L_,.26,(q[0],y+py,q[1]),ry=b,rz=-(c-pi/2)+pi/2) if 0 else B(L_*abs(np.sin(c))+.10,.16+.10*abs(np.cos(c)),.26,(q[0],y+py,q[1]),ry=b)
        B(w+.30,.34,.42,(R0*np.sin(b),y+4.26,R0*np.cos(b)),ry=b);B(w+.46,.10,.58,(R0*np.sin(b),y+4.46,R0*np.cos(b)),ry=b)
        t.lathe(FIN,(3.16*np.sin(a),y+4.50,3.16*np.cos(a)),8);t.lathe([(r*1.3,h*1.3) for r,h in FIN],(3.16*np.sin(a),y+4.55,3.16*np.cos(a)),6)
        for i in range(6):   # ribs that lean against the upper lantern like flying arches
            f=i/5;r=2.95-1.55*f**.7;h=4.6+2.3*np.sin(f*pi/2);B(.20,.62,.42,(r*np.sin(a),y+h,r*np.cos(a)),ry=a)
    O([(0,4.40),(3.10,4.40),(3.10,4.52),(2.4,5.1),(1.55,5.5),(1.35,5.6),(0,5.6)],0,24,'slate');O([(0,5.5),(1.30,5.5),(1.30,5.8),(1.20,5.86),(0,5.86)],0)
    for k in range(8):
        a=(k+.5)*pi/4;t.lathe([(0,0),(.15,0),(.15,.12),(.10,.20),(.09,1.95),(.15,2.08),(.15,2.2),(0,2.2)],(1.06*np.sin(a),y+5.86,1.06*np.cos(a)),8);b=k*pi/4;B(.72,.18,.12,(.98*np.sin(b),y+7.98,.98*np.cos(b)),ry=b);B(.70,.08,.08,(.98*np.sin(b),y+6.4,.98*np.cos(b)),ry=b)
    O([(0,0),(1.24,0),(1.36,.12),(1.36,.22),(0,.22)],8.08);O([(0,0),(1.28,0),(1.18,.40),(.88,.78),(.50,1.02),(.40,1.14),(0,1.14)],8.28,16,'slate');O([(0,0),(.42,0),(.34,.10),(.30,1.0),(.42,1.12),(.42,1.2),(0,1.2)],9.40);O([(0,0),(.46,0),(.30,.40),(.11,.68),(.06,1.1),(.12,1.24),(.06,1.4),(.02,1.55),(.014,2.4),(0,2.42)],10.58,12,'copper')
    # the front steps, the balcony on brackets, the garden terrace, the orangery's
    bz=12.70;B(5.5,.22,bz-ZF+.05,(0,U-.14,(ZF+bz)/2+.02));B(5.64,.08,bz-ZF+.12,(0,U-.06,(ZF+bz)/2+.03));zb=bz-.14;fence([(-2.44,ZF+.2),(-2.44,zb),(2.44,zb),(2.44,ZF+.2)],U,2.6)
    for x in(-2.44,-.82,.82,2.44):
        for k in range(4):B(.34,.20,1.30-.30*k,(x,U-.35-.20*k,ZF+(1.30-.30*k)/2))
    B(7.1,.08,.30,(0,-.045,PF-.12));t.steps(-2.4,2.4,PF,1,5)
    URN=[(0,0),(.20,0),(.16,.05),(.06,.15),(.08,.22),(.28,.42),(.34,.62),(.40,.70),(.36,.72),(0,.65)]
    def flank(x,z,s,n=5):B(.50,-GY+.12,.34*n+.10,(x,GY/2+.06,z+s*(.17*n+.05)));t.lathe(URN,(x,.12,z+s*(.34*n-.18)),16)
    def hand(x,z,s,n=5):
        L=.30*n;ri=-GY/(n+1);B(.045,.045,np.hypot(L,ri*n)+.1,(x,.90-ri*.5-ri*n/2,z+s*(L/2+.05)),'black',rx=s*np.arctan2(ri*n,L))
        for i in range(n+1):B(.026,.90,.026,(x,.45-ri*(i+.5)+.02,z+s*(.06+.30*i)),'black')
    for q in(-1,1):flank(q*2.70,PF,1);fence([(q*2.70,PF-.18),(q*3.42,PF-.18),(q*3.42,ZF+.2)],0,2.6);hand(q*2.30,PF,1);hand(0 if q>0 else 99,PF,1) if 0 else None
    for q in(-1,1):flank(q*2.26,TB,-1);fence([(q*2.26,TB+.18),(q*9.42,TB+.18),(q*9.42,-ZF-.2)],0);hand(q*1.86,TB,-1)
    B(19.1,.08,.30,(0,-.045,TB+.12));t.steps(-2.0,2.0,TB,-1,5)
    B(OX-XW,.08,.30,((OX+XW)/2,-.045,OZ1-.12));t.steps(32.0,34.6,OZ1,1,5);fence([(XW+.2,OZ0+.18),(OX-.18,OZ0+.18),(OX-.18,OZ1-.18),(34.86,OZ1-.18)],0);post(31.70,OZ1-.18,0);hand(32.1,OZ1,1);hand(34.5,OZ1,1)
    for x,y,z,s in((-2.7,3.0,ZF,1),(2.7,3.0,ZF,1),(-2.4,3.0,-ZF,-1),(2.4,3.0,-ZF,-1)):   # iron lanterns
        zz=z+s*.30;B(.035,.035,.32,(x,y+.02,z+s*.15),'black');t.lathe([(0,.30),(.02,.30),(.15,.15),(.15,.12),(0,.12)],(x,y-.30,zz),6,'black');t.lathe([(0,.12),(.11,.12),(.08,-.18),(0,-.18)],(x,y-.30,zz),6,'white');t.lathe([(0,-.18),(.10,-.18),(.04,-.26),(0,-.28)],(x,y-.30,zz),6,'black')
COVE=[(0,-.30),(.018,-.30),(.018,-.25),(.040,-.23),(.040,-.17),(.10,-.105),(.10,-.06),(.155,-.06),(.155,0)]
def core(put_g,y0,y1,i):   # the open middle of the double stair: eight posts and rings, so that whoever climbs one side sees whoever comes down the other
    m=put_g((i,5),'stone#cfc8b8')
    for k in range(8):a=2*pi*k/8;spiral.wedge(m,'stone#cfc8b8',0,0,.50,.655,a-.15,a+.15,y0,y1,2)
    n=max(1,round((y1-y0)/1.28))
    for k in range(n+1):y=y0+(y1-y0)*k/n;spiral.wedge(m,'stone#cfc8b8',0,0,.49,.665,0,2*pi,max(y0,y-.17),min(y1,y+.17),32)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    beam={r_(i) for i in('hall','lib','wond','dining','land','libg','bed1','morn','bed2','top','mus','salon','port','ante','state','bill','studio','oran')};plain={r_(i) for i in('kitchen','pantry','mbath','sbath','oran','studio')}
    for r,q in enumerate(RMS):
        if r in OUT or Y0[r]<-1 or r in PLAN['round']:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];i=q[0]
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=(lambda y_:(lambda c,v,o:(c,y_+v,b+s*o) if al else (b+s*o,y_+v,c)));x=lo
            if r not in beam:vic.mold(g((r,w),'white'),'white',COVE,lo,hi,pt(y+h))
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:H_=.14 if r in plain else .28;put(r,w,p-x,H_,.022,(x+p)/2,H_/2,.011);r in plain or put(r,w,p-x,.035,.032,(x+p)/2,H_+.012,.016)
                x=k
        if r in beam:   # an oak ceiling: big beams across, thin joists between them
            bm='oak' if i in('hall','lib','wond','dining','kitchen','land','libg','port','bill','studio','top','morn') else 'white';m=g((r,4),bm);wells=[(k['cx'],k['cz'],k['r1']+.12) for k in PLAN['stairs'] if k['a']==r and 'cx' in k];al=x1-x0>z1-z0;a0,a1,b0,b1=(x0,x1,z0,z1) if al else (z0,z1,x0,x1);n=max(2,round((a1-a0)/2.6))
            def run(c,wd,ht,l0,l1,yy,cross):   # one piece, left out where the stair comes through
                S=[(l0,l1)]
                for cx,cz,R_ in wells:
                    u=(cx,cz) if al else (cz,cx);v=u if not cross else u[::-1];d=abs(c-v[0])
                    if d<R_+wd/2:k=np.sqrt(max(0,(R_+wd/2)**2-d*d));S=[(p,q_) for p0,q0 in S for p,q_ in((p0,min(q0,v[1]-k)),(max(p0,v[1]+k),q0)) if q_-p>.05]
                for p,q_ in S:L_=q_-p;e=(p+q_)/2;ax=al!=cross;K.B(m,bm,wd if ax else L_,ht,L_ if ax else wd,(c,yy,e) if ax else (e,yy,c),r=.008,seg=.9)
            for k in range(1,n):run(a0+(a1-a0)*k/n,.26,.28,b0,b1,y+h-.24,False)
            nj=round((b1-b0)/.62)
            for k in range(nj):run(b0+(b1-b0)*(k+.5)/nj,.11,.10,a0,a1,y+h-.05,True)
            for w in range(4):
                al_=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;L_=(x1-x0) if al_ else (z1-z0);c=((x0+x1)/2 if al_ else (z0+z1)/2);k=g((r,w),bm);vic.bx(k,bm,L_ if al_ else .08,.20,.08 if al_ else L_,(c,y+h-.20,b+s*.04) if al_ else (b+s*.04,y+h-.20,c),r=.01,seg=.9)
    for a,y0,y1 in(('hall',0,U),('land',U,U2),('top',U2,U3)):core(g,y0,y1,r_(a))
    core(g,U3,U3+1.05,r_('roof'))
    # ledges between the rows of shelves in the library
    x0,x1,z0,z1=RMS[r_('lib')][2:6]
    for w,x,s in((3,x1,-1),(1,x0,1)):
        k=g((r_('lib'),w),'white');a,b=LEDGE[w]
        for y in(2.80,5.71):
            for yy,h,d in((y,.12,.56),(y+.08,.05,.62)):vic.bx(k,'white',d,h,b-a,(x+s*d/2,yy,(a+b)/2))
    # the ballroom: flat pillars with gilded caps along the walls, round ceiling frames
    r=r_('ball');x0,x1,z0,z1=RMS[r][2:6]
    for w,x,s in((1,x0,1),(3,x1,-1)):
        k=g((r,w),'white')
        for z in(np.array(OW[:-1])+1.75 if w==1 else np.array([4.6,7.6,11.15,14.65,18.15])):
            for a,h,c,d in((.34,4.30,2.45,.07),(.44,.30,.15,.11),(.46,.12,4.44,.12),(.40,.10,4.30,.10)):vic.bx(k,'white',d,h,a,(x+s*d/2,c,z),r=.006,seg=.9)
    m=g((r,4),'white')
    for z in(-1.3,5.2,11.7,18.2):spiral.wedge(m,'white',(x0+x1)/2,z,2.15,2.38,0,2*pi,H1-.09,H1-.002,48);spiral.wedge(m,'white',(x0+x1)/2,z,.70,.86,0,2*pi,H1-.07,H1-.002,32)
LEDGE={3:(-4.55,-1.20),1:(-7.95,-1.20)}
REG=dict(n='French château',model='French château',style='French château',look=6,after='bohem',heat='rad()',tp="[('bt_wood','#6b4630')]",ent=['porch',0,13.4,0],
 note='In the 1500s, kings and nobles along the Loire river in France no longer needed castles for defense, but they still liked the look of towers. So they built country houses with round towers, tall roofs and very large windows. A winding stair in the middle of the house was something to show off to guests. Here two stairs wind around each other: two people can go up and down at the same time and see each other through the middle, but never meet.',
 hs=dict(sky='sky2',r0=0,yr=1540,sz='Extra large',d='Enormous: a tall keep with four round towers, two long wings around a courtyard, and about forty rooms. A double stair of stone winds up to a roof terrace under a lantern. There is a ballroom, an orangery, a two-story library with tall rolling ladders, a painting studio and a round room in every tower.'),
 lot="""n='French château',big=1,D=38.6,gy=.90,dx=0.,px=0,front=(0,16.2),drive=(19.,2.6),ground='lawn',yard='chato',lab=27.5,letter='mblack',
  body=[(-11.2,11.2,-11.2,11.2),(-31.2,-11.1,-5.4,3.6),(11.1,31.2,-5.4,3.6),(-31.2,-22.9,3.5,22.2),(22.9,31.2,3.5,22.2)]+[(q*14.58-2.9,q*14.58+2.9,p*9.5-2.9,p*9.5+2.9) for q in(-1,1) for p in(-1,1)]+[(q*27.03-2.9,q*27.03+2.9,22.1,28.4) for q in(-1,1)]+[(q*20.6-2.0,q*20.6+2.0,3.5,7.9) for q in(-1,1)],
  flat=[(-3.6,3.6,11.1,14.4),(-9.6,9.6,-15.4,-11.1),(31.1,35.4,5.0,16.0)],step=[(-2.4,2.4,14.35,16.1,-.02,-.90),(-2.0,2.0,-17.1,-15.35,-.90,-.02),(32.0,34.6,15.95,17.7,-.02,-.90)],
  low=[(-2.95,-2.45,14.4,16.2,-.90,1.),(2.45,2.95,14.4,16.2,-.90,1.),(-3.6,-2.5,14.0,14.4,0,1.),(2.5,3.6,14.0,14.4,0,1.),(-3.6,-3.2,11.1,14.4,0,1.),(3.2,3.6,11.1,14.4,0,1.),(-9.6,-2.05,-15.4,-15.0,0,1.),(2.05,9.6,-15.4,-15.0,0,1.),(-9.6,-9.2,-15.4,-11.1,0,1.),(9.2,9.6,-15.4,-11.1,0,1.),(-2.5,-2.0,-17.2,-15.4,-.90,1.),(2.0,2.5,-17.2,-15.4,-.90,1.),(35.0,35.4,5.0,16.0,0,1.),(31.1,35.4,5.0,5.4,0,1.),(34.65,35.4,15.6,16.0,0,1.),(31.1,31.9,15.6,16.0,0,1.)],
  path=[(0,16.),(0,12.6)],back=[(0,-17.6),(0,-15.),(0,-11.6)],wstep=[(-2.5,2.5,14.3,16.4),(-2.1,2.1,-17.3,-15.3),(31.9,34.7,15.9,17.9)],edge=[(-11.2,11.2,-11.2,11.2),(-31.2,31.2,-5.4,3.6),(-31.2,-22.9,3.5,22.2),(22.9,31.2,3.5,22.2),(-18.3,-11.1,5.9,13.2),(11.1,18.3,5.9,13.2),(-18.3,-11.1,-13.2,-5.9),(11.1,18.3,-13.2,-5.9),(-30.3,-23.7,22.1,28.6),(23.7,30.3,22.1,28.6),(-23.0,-18.2,3.5,8.2),(18.2,23.0,3.5,8.2),(-3.65,3.65,11.1,14.45),(-9.65,9.65,-15.45,-11.1),(31.1,35.45,4.95,16.05)],
  lamps=[(-2.7,11.6,2.8,.9),(2.7,11.6,2.8,.9),(0,-12.0,2.8,.8)],park=[('car_classic',-14.0,15.5,'#3d4a63',pi*.5,.0)],court=(-20.5,20.5,14.6,31.)""",
 yard="('ca_org',-8.6,-12.2,0),('ca_org',8.6,-12.2,0),('bistro',-6.0,-13.2,0),('foch',-6.7,-13.2,-P/2),('foch',-5.3,-13.2,P/2)")
