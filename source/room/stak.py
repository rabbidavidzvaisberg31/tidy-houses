"""The balancing house, 2022: a glass and concrete foot, a long white box laid across it, a timber box laid across that, and a pool of clear glass hanging off the end. Our own design. It stands because of the oldest trick there is: whatever hangs out on one side is outweighed by what sits on the other, and a deep cellar full of concrete holds the foot down."""
import numpy as np,make as K,vic
from math import pi,sin,cos,atan2,hypot
from ext import *
OAK=(.40,.29,.19);CON=(.55,.55,.53);TIL=(.58,.57,.54);DEK=(.46,.40,.33);G=0;WOOD='white';GY=-.15
F=3.3;Y=[-F,0.,F,2*F,3*F];HT=[2.70,2.75,2.75,2.85,2.45]
R=lambda i,n,x0,x1,z0,z1,fc,yaw,k=1,h=None:(i,n,x0,x1,z0,z1,fc,yaw,Y[k],h or HT[k])
XL,CX,E0,E1,XR=-5.0,-2.20,-2.05,-.15,3.0;X3=2.6;ZB,ZF=-5.0,2.20;W0,W9=-13.5,9.5;BK,FR=-8.2,12.0;LX,LZ=(E0+E1)/2,-4.05
cell=lambda k:R(f'c{k}','Elevator',E0,E1,ZB,-3.10,OAK,pi/2,k);hal=lambda i,n,k:R(i,n,XL,CX,ZB,ZF,OAK if k else CON,0,k)
ROOMS=[hal('hall','Entrance hall',1),cell(1),R('wc','Small bathroom',E0,E1,-2.98,-1.55,TIL,-pi/2),R('laun','Laundry and way in from the car',-.03,XR,ZB,-1.55,TIL,.4),R('studio','Music and drawing room',E0,XR,-1.43,ZF,OAK,-.4),
 hal('h2','Landing, level 2',2),cell(2),R('dress','Dressing room',-8.0,-5.12,-1.48,ZF,OAK,pi/2,2),R('mbath','Main bathroom',-8.0,-5.12,ZB,-1.60,TIL,.3,2),R('main','Bedroom in mid-air',W0,-8.12,ZB,ZF,OAK,pi/2,2),R('bath2','Second bathroom',E0,E1,-2.98,.83,TIL,0,2),R('gal2','Reading passage',E0,4.70,.95,ZF,OAK,-pi/2,2),R('two','Bedroom two',-.03,4.70,ZB,.83,OAK,-.4,2),R('three','Bedroom three',4.82,W9,ZB,ZF,OAK,-pi/2,2),
 hal('h3','Landing, level 3',3),cell(3),R('kit','Kitchen',E0,X3,-2.98,ZF,OAK,-.5,3),R('wc3','Bathroom by the library',-.03,X3,ZB,-3.10,TIL,-pi/2,3),R('lib','Library over the garden',XL,X3,BK,-5.12,OAK,0,3),R('live','Living and dining room',XL,X3,2.32,8.40,OAK,pi,3),R('nose','Lookout with a glass floor',XL,X3,8.52,FR,OAK,pi,3),
 hal('head','Stair to the roof',4),cell(4),
 hal('bh','Cellar hall',0),cell(0),R('mech','Machine room',E0,XR,-2.98,-.30,CON,-.5,0),R('store','Storage',-.03,XR,ZB,-3.10,CON,-.5,0),R('film','Film room',E0,XR,-.18,5.20,CON,pi,0),
 R('porch','Porch under the timber box',XL,XR,2.34,4.70,CON,0),R('port','Place for the car',3.16,9.4,ZB,ZF,CON,0),R('terw','Outdoor room under the bedroom',-12.2,-5.16,ZB,ZF,CON,pi/2),R('roof','Roof deck by the pool',XL,X3,2.34,FR,DEK,pi,4,3.0),R('rooft','Roof garden',CX+.16,X3,-2.94,ZF,DEK,-.6,4,3.0)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['porch'];r_=IX.get;d=lambda a,b,p,q,h:(r_(a),r_(b),p,q,h)
FL=['bh','hall','h2','h3','head'];DOORS=[d(FL[k],f'c{k}',LZ-.44,LZ+.44,2.05) for k in range(5)]
DOORS+=[d('hall','porch',-3.65,-2.45,2.40),d('hall','wc',-2.75,-1.95,2.05),d('hall','studio',-.35,1.85,2.45),d('laun','studio',1.05,1.90,2.05),d('laun','port',-3.25,-2.35,2.10),d('hall','terw',1.05,1.95,2.20),
 d('h2','dress',1.05,1.90,2.05),d('dress','main',1.05,1.90,2.05),d('dress','mbath',-7.0,-6.15,2.05),d('mbath','main',-4.35,-3.55,2.05) ,d('h2','gal2',1.10,2.05,2.40),d('gal2','bath2',-1.55,-.75,2.05),d('gal2','two',3.45,4.30,2.05),d('gal2','three',1.15,2.0,2.05),
 d('h3','kit',.15,1.95,2.45),d('h3','live',-4.70,-2.50,2.45),d('h3','lib',-3.65,-2.70,2.20),d('lib','wc3',.55,1.35,2.05),d('kit','live',-1.70,2.25,2.45),d('live','nose',-4.70,2.30,2.60),
 d('head','roof',-3.75,-2.50,2.10),d('head','rooft',.60,1.55,2.10),d('bh','mech',-2.60,-1.75,2.05),d('mech','store',1.35,2.25,2.05),d('bh','film',.55,1.50,2.05)]
WIN=[];w_=lambda n,w,a,b,lo,hi,k=1:WIN.append((r_(n),w,a,b,lo,hi,1))
w_('hall',2,-4.85,-3.85,.05,2.45);w_('hall',0,-3.55,-2.45,.05,2.45);w_('studio',2,-1.85,2.85,.05,2.55,4);w_('studio',3,-1.25,2.05,.05,2.55,3);w_('laun',0,.5,2.2,1.45,2.25,2)
w_('main',2,-13.2,-8.6,.55,2.30,4);w_('main',1,-3.9,1.1,.05,2.50,4);w_('mbath',0,-7.4,-5.7,1.45,2.25,2);w_('dress',2,-7.3,-5.8,.55,2.30);w_('h2',0,-3.55,-2.45,.55,2.40);w_('gal2',2,-1.75,4.40,.55,2.30,5);w_('two',0,.5,4.1,.75,2.30,3);w_('three',3,-3.9,1.1,.05,2.50,4);w_('three',2,5.4,9.0,.55,2.30,3);w_('h2',2,-4.7,-2.5,.55,2.30,2)
for w in(1,3):w_('live',w,2.95,8.05,.08,2.52,2);w_('nose',w,9.0,11.55,.08,2.52,1);w_('lib',w,-7.4,-5.9,.55,2.35)
w_('nose',2,-4.60,2.20,.08,2.10,4);w_('lib',0,-3.4,1.0,.95,2.35,3);w_('kit',3,-1.9,1.5,1.10,2.15,3);w_('wc3',3,-4.4,-3.6,1.45,2.25);w_('head',0,-3.55,-2.45,.55,2.10);w_('head',1,1.0,1.9,.55,2.10)
GF=(-3.95,1.55,9.15,11.45)   # the glass floor
ZT,ZS=-3.90,.70;TOPN=Y[4]
PLAN=dict(H=2.75,tx=.05,u0=.73,hdri='je_gray_park',style='stak',rail='steel',midrail=False,ground=1,gy=GY,lot=[2,0,14,20],path=[-3.05,0,18],foot=[2,1,14,16],rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},bare=[],sky=[],cutpoly=1,way=[d('roof','rooft',-1.9,2.45,2.4)],
 gfloor=[(r_('nose'),*GF)],under={r_('mech'):'conc',r_('store'):'conc'},
 stairs=[dict(a=r_(a),b=r_(b),x0=XL,x1=-3.88,z0=ZT,z1=ZS,ax=1,s=-1,n=18,well=[XL,-3.88,ZT,ZS-.62],rail=1,stack=1) for a,b in zip(FL,FL[1:])],
 lift=dict(cx=LX,cz=LZ,r=.93,a=pi,solid=1,look='steel',rooms=[r_(q) for q in FL[::-1]],cells=[r_(f'c{k}') for k in(4,3,2,1,0)],names=['Roof: pool and garden','Level 3: kitchen, living room, library','Level 2: bedrooms','Entrance, music and drawing','Cellar: films, storage, machines'],tags=['R','3','2','1','C'],span=Y[::-1]))
# ---------- the outside: 0 white box, 1 timber box, 2 roofs, 3 concrete foot
t_=.14;XA,XB,ZA,ZW=XL-t_,XR+t_,ZB-t_,ZF+t_;WA,WB=W0-t_,W9+t_;TB=X3+t_;TA,TW=BK-t_,FR+t_
LO2,HI2=2.90,6.36;LO3,HI3=6.24,TOPN+.10;PZ0,PZ1=TW,TW+4.3;PX0,PX1=-4.55,2.15;PB,PT=8.80,TOPN+.06
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;up,dn=(0,1,0),(0,-1,0)
    def lie(n,x0,x1,z0,z1,y,nn,holes=()):PL.append((EXT,20+n,(x0,y,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,nn,COL[n],[(a-x0,b-x0,c-z0,e-z0) for a,b,c,e in holes]))
    for w,a,b,at in((0,XA,XB,ZA),(2,XA,XB,ZW),(1,ZA,ZW,XA),(3,ZA,ZW,XB)):W(w,3,a,b,GY,LO2+.02,at)
    for w,a,b,at in((0,WA,WB,ZA),(2,WA,WB,ZW),(1,ZA,ZW,WA),(3,ZA,ZW,WB)):W(w,0,a,b,LO2,HI2,at)
    lie(0,WA,XA,ZA,ZW,LO2,dn);lie(0,XB,WB,ZA,ZW,LO2,dn);lie(2,WA,XA,ZA,ZW,HI2-.10,up);lie(2,TB,WB,ZA,ZW,HI2-.10,up)
    for w,a,b,at in((0,XA,TB,TA),(2,XA,TB,TW),(1,TA,TW,XA),(3,TA,TW,TB)):W(w,1,a,b,LO3,HI3,at)
    lie(1,XA,TB,ZW,TW,LO3,dn,[GF]);lie(1,XA,TB,TA,ZA,LO3,dn);lie(2,XA,TB,TA,ZA,TOPN-.02,up);lie(2,E1+.14,TB,ZA,-3.06,TOPN-.02,up)
    hd=TOPN+HT[4]+.22   # the little house over stair and lift
    for w,a,b,at in((0,XA,E1+.14,ZA),(2,XA,CX+.0,ZW),(1,ZA,ZW,XA),(3,ZA,-3.0,E1+.14),(3,-3.0,ZW,CX+.0)):W(w,3,a,b,TOPN-.04,hd,at)
    W(2,3,CX,E1+.14,TOPN-.04,hd,-3.0);lie(2,XA-.02,E1+.18,ZA-.02,-2.96,hd,up);lie(2,XA-.02,CX+.04,-2.98,ZW+.02,hd,up)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;FRM='black'
    for w,a,b,lo,hi,at in wins:
        W_=b-a;H_=hi-lo;c=(a+b)/2;m=(lo+hi)/2;glass.append((w,a,b,lo,hi,at-(.09 if w>1 else -.09)));o=-.09
        for q in(a+.02,b-.02):bar(w,q,m,at,o,.04,H_,.05,FRM)
        for y in(lo+.02,hi-.02):bar(w,c,y,at,o,W_,.04,.05,FRM)
        n=max(1,round(W_/1.35))
        for i in range(1,n):bar(w,a+W_*i/n,m,at,o,.035,H_-.05,.045,FRM)
        bar(w,c,lo-.02,at,.012,W_+.06,.03,.07,FRM)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.02,at,-.07,b-a+.02,.04,.17,'steel')
        for u in(a-.03,b+.03):bar(w,u,(lo+hi)/2,at,.008,.06,hi-lo,.03,FRM)
        bar(w,c,hi+.03,at,.008,b-a+.12,.06,.03,FRM)
    # the steel that does the work: diagonals in the long windows of the timber box, white behind the glass line
    for w,at in((1,XA),(3,TB)):
        y0,y1=Y[3]+.06,Y[3]+2.54
        for a,b,q in((2.95,5.50,1),(5.50,8.05,-1),(9.0,11.55,1)):
            L=hypot(b-a,y1-y0);bar(w,(a+b)/2,(y0+y1)/2,at,-.045,L-.10,.13,.07,'white',rz=(q if w==1 else -q)*-1*atan2(y1-y0,b-a))
    # rims: each box is drawn round with a crisp edge
    for w,a,b,at in((0,WA,WB,ZA),(2,WA,WB,ZW),(1,ZA,ZW,WA),(3,ZA,ZW,WB)):
        for y,h in((LO2+.05,.14),(HI2-.04,.12)):bar(w,(a+b)/2,y,at,.03,b-a+(.18 if w in(0,2) else .06),h,.09,'white')
    for w,a,b,at in((0,XA,TB,TA),(2,XA,TB,TW),(1,TA,TW,XA),(3,TA,TW,TB)):
        for y,h in((LO3+.04,.12),(HI3-.03,.10)):bar(w,(a+b)/2,y,at,.03,b-a+(.18 if w in(0,2) else .06),h,.09,'black')
    # the glass floor of the lookout seen from below, and the grid it lies on
    x0,x1,z0,z1=GF;yf=Y[3]
    for c,s in(((x0-.0,yf-.19,(z0+z1)/2),(.03,.36,z1-z0+.06)),((x1,yf-.19,(z0+z1)/2),(.03,.36,z1-z0+.06)),(((x0+x1)/2,yf-.19,z0),(x1-x0+.06,.36,.03)),(((x0+x1)/2,yf-.19,z1),(x1-x0+.06,.36,.03))):B(*s,c,'black')
    for i in(1,2,3):B(.045,.20,z1-z0,(x0+(x1-x0)*i/4,yf-.17,(z0+z1)/2),'black')
    B(x1-x0,.20,.045,((x0+x1)/2,yf-.17,(z0+z1)/2),'black');B(x1-x0-.02,.05,z1-z0-.02,((x0+x1)/2,yf-.03,(z0+z1)/2),'clear')
    # the pool: a box of clear glass on two beams, its far edge the edge of the world
    cx,cz=(PX0+PX1)/2,(PZ0+PZ1)/2;Lx,Lz=PX1-PX0,PZ1-PZ0
    for x in(PX0-.05,PX1+.05):B(.12,.30,Lz+.20,(x,PB-.12,cz+.06),'black')
    for z in(PZ0+.10,cz,PZ1+.02):B(Lx+.2,.16,.09,(cx,PB-.10,z),'black')
    B(Lx,.06,Lz,(cx,PB+.0,cz),'clear')
    for x in(PX0,PX1):B(.06,PT-PB,Lz,(x,(PT+PB)/2,cz),'clear');B(.09,.03,Lz+.06,(x,PT+.012,cz),'steel')
    B(Lx,PT-PB,.06,(cx,(PT+PB)/2,PZ1),'clear');B(Lx+.12,.03,.09,(cx,PT+.012,PZ1),'steel')
    B(Lx,PT-PB-.04,.03,(cx,(PT+PB)/2-.02,PZ0+.02),'gloss#6fc4cf');B(Lx-.08,TOPN-.02-PB-.04,Lz-.08,(cx,(TOPN-.02+PB+.04)/2,cz),'gloss#6fc4cf')
    # glass round the roof, 1.10 m high
    def rail(w,a,b,at):
        L=b-a;n=max(1,round(L/1.5));p=-.09
        for i in range(n):bar(w,a+L*(i+.5)/n,TOPN+.62,at,p,L/n-.03,.98,.016,'clear')
        for i in range(n+1):bar(w,min(max(a+L*i/n,a+.03),b-.03),TOPN+.58,at,p,.035,1.10,.035,'steel')
        bar(w,(a+b)/2,TOPN+1.14,at,p,L,.035,.05,'steel');bar(w,(a+b)/2,TOPN+.05,at,p,L,.10,.07,'steel')
    rail(1,ZW,TW,XA);rail(3,-3.0,TW,TB);rail(0,E1+.16,TB,-3.06);rail(2,XA,PX0-.1,TW);rail(2,PX1+.1,TB,TW)
    # decks, one step above the grass, and the seams between slabs
    for x0,x1,z0,z1 in((XL,XR,2.34,4.70),(3.14,9.4,ZB,2.32),(-12.2,-5.14,ZB,2.32)):B(x1-x0+.04,.13,z1-z0+.04,((x0+x1)/2,-.066,(z0+z1)/2),'concr')
    B(E1+.0-CX+4.8-2.0,.012,.17,((CX+.16+X3)/2,TOPN+.003,2.27),'steel')
    # board marks in the concrete of the foot
    hole=lambda w,u:any(ww==w and p-.10<u<q+.10 for ww,p,q,l,h,_ in [*wins,*doors] if l<1.5)
    for w,a,b,at in((0,XA,XB,ZA),(1,ZA,ZW,XA),(3,ZA,ZW,XB)):
        for y in(.72,1.44,2.16):
            n=int((b-a)/.4);[bar(w,a+(b-a)*(i+.5)/n,y,at+(.009 if w>1 else -.009),.001,(b-a)/n,.010,.004,'concr#6b6b69') for i in range(n) if not hole(w,a+(b-a)*(i+.5)/n)]
    hd=TOPN+HT[4]+.22;[B(1.65,.03,1.0,(-3.7,hd+.16,z),'black',rx=.10) for z in(-4.2,-3.1,-2.0,-.9,.2)];[B(.03,.20,.03,(x,hd+.08,z),'steel') for x in(-4.4,-3.0) for z in(-4.2,-3.1,-2.0,-.9,.2)]
    B(.10,.02,.10,(-3.05,LO3-.012,3.4),'lampg');B(.10,.02,.10,(.5,LO3-.012,3.4),'lampg');[B(.12,.02,.12,(x,LO2-.012,z),'lampg') for x,z in((6.3,-3.),(6.3,.6),(-7.4,-1.4),(-10.4,-1.4))]
    # rainwater: one pipe down the back of the foot
    t.lathe([(.05,0),(.05,LO2-GY),(0,LO2-GY),(0,0)],(XB-.30,GY,ZA-.09),12,'steel');[B(.14,.03,.11,(XB-.30,y,ZA-.05),'steel') for y in(.6,2.3)]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    I={q[0]:i for i,q in enumerate(RMS)};n=I['nose'];y=Y[3];x0,x1,z0,z1=GF   # a steel strip round the glass floor
    for w,d_,c in((.05,z1-z0+.10,(x0-.02,0,(z0+z1)/2)),(.05,z1-z0+.10,(x1+.02,0,(z0+z1)/2)),(x1-x0,.05,((x0+x1)/2,0,z0-.02)),(x1-x0,.05,((x0+x1)/2,0,z1+.02))):vic.bx(g((n,0),'steel'),'steel',w,.008,d_,(c[0],y+.004,c[2]))
PV={"ext.0":(.86,.85,.82),"ext.1":(.52,.34,.20),"ext.2":(.45,.46,.47),"ext.3":(.56,.55,.53)}
REG=dict(n='Balancing house',model='Balancing house',style='Gravity-defying',look=1,after='onda',heat='AC',tp="[('bt_porc','#f4f2ec')]",ent=['porch',-3.05,4.0,0],
 note='A ruler held down at one end of a table reaches far over the edge. This house does the same twice, once sideways and once forward.',
 hs=dict(sky='sky2',yr=2022,sz='Extra large',r0=0,d='Two long boxes stacked crosswise on a small foot, with nothing under their ends. A bedroom in mid-air, a lookout with a glass floor nine meters in front of the front door, and a pool of clear glass that hangs off the roof.',f='L'),
 lot="""n='Balancing house',D=27.0,deep=41.5,gy=.15,dx=6.3,px=-3.05,front=(-3.05,4.8),drive=(2.3,1.7),ground='lawn',yard='stak',lab=18.5,letter='mblack',
  body=[(-5.14,3.14,-5.14,2.34)],flat=[(-5.0,3.0,2.3,4.7),(3.1,9.4,-5.0,2.2),(-12.2,-5.1,-5.0,2.2)],step=[],low=[],wstep=[],path=[(-3.05,4.7)],back=[(3.0,-6.0),(-6.0,-6.4),(-13.0,-6.0)],edge=[(-5.2,3.2,-5.2,4.76),(3.1,9.46,-5.06,2.3),(-12.26,-5.1,-5.06,2.3)],
  lamps=[(-3.05,3.4,5.9,.9),(6.3,-1.2,2.7,.8),(-8.8,-1.4,2.7,.7)],park=[('car_micro',6.3,-1.6,'#d9a441',0,.0)]""",
 yard="")
