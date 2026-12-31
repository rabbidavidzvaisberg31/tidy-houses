"""A small marina with a beach club: boards the color of driftwood under one white roof that rises toward the sea like a wave, a terrace along the water side, sails for shade on the roof deck. Our own design; it copies no building."""
import numpy as np,make as K,vic
from math import pi,sin,cos,sqrt
from ext import *
OAK=(.72,.62,.48);TIL=(.70,.74,.75);CON=(.60,.60,.58);DEK=(.60,.54,.46);G=0;WOOD='white';U=3.70;H1,H2=3.20,3.00;GY=-.30;TOPR=U+H2
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-9.5,3.5,-12.,12.;XS0,XS1=-4.9,-3.7;ZS0,ZS1=5.70,10.90   # the stair: 18.5 up, 26 along, with a landing as deep as it is wide at both ends
LX,LZ=-3.93,3.47
cell=lambda i,y,h:R(i,'Elevator',LX-.97,LX+.97,LZ-.97,LZ+.97,OAK,0,y,h)
ROOMS=[R('hall','Entrance hall',XS0,B_,4.6,D,CON,0),R('office','Harbor office',A,-5.02,4.6,D,OAK,-.5),R('cafe','Beach café',-2.84,B_,-4.0,4.48,CON,-pi/2),R('kitchen','Café kitchen',A,-2.96,-4.0,-.60,TIL,.4),R('store','Towel and laundry room',A,-5.02,-.48,4.48,TIL,.3),
 R('bath','Accessible bathroom',XS0,-2.96,-.48,2.38,TIL,0),cell('c1',G,H1),R('back','Back hall',-2.84,-1.20,C,-4.12,CON,0),R('gear','Surf and paddle room',-1.08,B_,C,-4.12,CON,-pi/2),R('cha','Changing room one',A,-2.96,-6.82,-4.12,TIL,-pi/2),R('chb','Changing room two',A,-2.96,-9.64,-6.94,TIL,-pi/2),R('mech','Machine room',A,-2.96,C,-9.76,CON,-pi/2),
 R('uhall','Upstairs hall',XS0,-.60,4.6,D,OAK,0,U,H2),R('chart','Lookout and chart room',-.48,B_,4.6,D,OAK,-.8,U,H2),R('class','Sailing classroom',A,-5.02,4.6,D,OAK,-.4,U,H2),cell('c2',U,H2),R('lounge','Upstairs lounge',-2.84,B_,-4.0,4.48,OAK,-pi/2,U,H2),R('party','Party room',A,-5.02,-4.0,4.48,OAK,.4,U,H2),
 R('pasu','Passage',XS0,-2.96,-4.0,-.60,OAK,pi/2,U,H2),R('bathu','Upstairs bathroom',XS0,-2.96,-.48,2.38,TIL,0,U,H2),
 R('porch','Front porch',-3.0,3.5,12.16,14.6,DEK,.1,G,3.0),R('terr','Sea terrace',3.66,13.0,C,14.6,DEK,-pi/2,G,3.0),R('byard','Boat yard',A,13.0,-31.0,-12.16,DEK,pi,GY,3.0),R('balc','Balcony',3.66,6.4,C,D,DEK,-pi/2,U,2.9),R('roof','Roof deck',A,B_,C,-4.16,DEK,pi,U,2.9)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['porch'];r_=IX.get;d=lambda a,b,p,q,h:(r_(a),r_(b),p,q,h)
SEA=[(-3.7,-1.1),(1.5,4.1)]   # the wide doors of the café
DOORS=[d('hall','porch',-.75,1.05,2.4),d('hall','office',5.05,5.70,2.1) if 0 else d('hall','office',4.70,5.62,2.10),d('hall','c1',LX-.46,LX+.46,2.10),d('hall','cafe',-1.4,2.6,2.7),d('hall','terr',6.4,8.2,2.4),d('cafe','bath',.35,1.27,2.10),d('cafe','kitchen',-3.75,-2.85,2.10),d('cafe','back',-2.55,-1.55,2.10),
 d('kitchen','store',-8.6,-7.68,2.10),d('store','office',-6.4,-5.48,2.10),d('back','gear',-10.9,-9.9,2.10),d('back','cha',-5.3,-4.38,2.10),d('back','chb',-8.1,-7.18,2.10),d('back','mech',-11.6,-10.68,2.10),d('back','byard',-2.50,-1.54,2.10),d('gear','terr',-9.4,-6.8,2.5),
 *[d('cafe','terr',p,q,2.5) for p,q in SEA],
 d('uhall','chart',9.4,10.32,2.10),d('uhall','class',4.70,5.62,2.10),d('uhall','c2',LX-.46,LX+.46,2.10),d('uhall','lounge',-2.6,-.9,2.4),d('lounge','pasu',-3.4,-1.2,2.4),d('pasu','party',-3.4,-1.2,2.4),d('pasu','bathu',-4.4,-3.48,2.10),
 d('lounge','balc',-2.0,.8,2.4),d('chart','balc',6.0,7.0,2.3),d('lounge','roof',1.0,2.8,2.4),d('party','roof',-8.2,-6.4,2.4)]
w_=lambda n,w,a,b,lo,hi,k=1:(r_(n),w,a,b,lo,hi,k)
WIN=[w_('hall',3,8.7,11.5,.05,2.75,2),w_('hall',2,1.35,3.2,.05,2.75,1),w_('hall',2,-2.9,-1.05,.05,2.75,1),w_('office',2,-9.0,-5.5,.85,2.55,3),w_('office',1,6.4,10.2,.85,2.55,3),w_('cafe',3,-.8,1.2,.05,2.5,1),w_('kitchen',1,-3.2,-1.4,1.15,2.15,2),w_('store',1,1.0,3.0,1.35,2.15,2),
 w_('cha',1,-6.1,-4.8,1.75,2.45,1),w_('chb',1,-8.9,-7.6,1.75,2.45,1),w_('mech',1,-11.4,-10.4,1.45,2.15,1),w_('gear',0,.2,2.6,1.2,2.4,2),w_('gear',3,-6.4,-4.7,.05,2.5,1),
 w_('uhall',2,-3.3,-.95,.05,2.6,2),w_('chart',2,-.1,3.1,.45,2.6,3),w_('chart',3,7.4,11.6,.45,2.6,4),w_('class',2,-9.0,-5.5,.75,2.6,3),w_('class',1,6.0,10.6,.75,2.6,4),w_('party',1,-3.0,3.4,.75,2.6,5),w_('lounge',3,1.2,4.1,.05,2.6,2),w_('lounge',3,-3.7,-2.3,.05,2.6,1)]
PLAN=dict(H=H1,tx=.06,u0=.73,hdri='je_gray_park',style='marin',rail='steel',midrail=False,ground=1,gy=GY,lot=[2,0,14,20],path=[.15,0,18],foot=[2,1,14,16],rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},bare=[],sky=[],cutpoly=1,way=[d('porch','terr',12.4,14.4,2.6),d('terr','byard',9.0,12.6,2.6),d('roof','balc',-11.6,-5.0,2.6)],
 stairs=[dict(a=r_('hall'),b=r_('uhall'),x0=XS0,x1=XS1,z0=ZS0,z1=ZS1,ax=1,s=-1,n=20,well=[XS0,XS1,ZS0,ZS1-.35],mt='oak',rail=1,frame='steel')],
 lift=dict(cx=LX,cz=LZ,r=.95,a=pi/2,solid=1,look='steel',rooms=[r_('uhall'),r_('hall')],cells=[r_('c2'),r_('c1')],names=['Lounge and roof deck','Café and docks'],tags=['2','1'],span=[U,G,G]))
# ---------- the outside
XA,XB,ZB,ZF=A-.14,B_+.14,C-.14,D+.14;ZM=-4.0-.14;XE,XO=XA-.95,7.35;ZE,ZO=ZM-.55,ZF+1.15;TK=.17   # walls; where the high part ends; how far the roof reaches; how thick it is
Y=lambda x:7.02+.98*(.5-.5*cos(pi*min(1,max(0,(x-XE)/(XO-XE)))))**1.15   # the roof's upper side: flat over the land, rising toward the sea
NR=14;XR=np.linspace(XE,XO,NR+1)
SX0,SX1,SN=1.90,3.20,24;SR=(U-GY)/SN;ST=.270   # the outside stair from the roof deck down to the boat yard
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((0,XA,XB,ZB),(1,ZB,ZF,XA),(3,ZB,ZF,XB),(2,XA,XB,ZF)):W(w,3,a,b,GY,-.02,at)
    for w,a,b,at in((0,XA,XB,ZB),(1,ZB,ZF,XA),(3,ZB,ZF,XB),(2,XA,XB,ZF)):W(w,0,a,b,-.02,U-.02,at)
    for w,a,b,at in((1,ZM,ZF,XA),(3,ZM,ZF,XB)):W(w,1,a,b,U-.02,Y(at)-TK+.05,at)
    for w,at in((2,ZF),(0,ZM)):
        n=12;P=[XA+(XB-XA)*i/n for i in range(n+1)];t=max(Y(x) for x in P)-TK+.03;W(w,1,XA,XB,U-.02,t,at,[(0,t-U+.02),(XB-XA,t-U+.02)]+[(x-XA,t-(Y(x)-TK+.03)) for x in P[::-1]])
    for i in range(NR):
        a,b=XR[i],XR[i+1];ya,yb=Y(a),Y(b);s.slope((b,yb,ZE),(0,0,1),ZO-ZE,(a-b,ya-yb,0),np.hypot(b-a,yb-ya),(-(yb-ya),b-a,0))
    for w,a,b,at in((2,-3.0,3.6,14.6),(1,ZF,14.6,-3.0),(3,C,14.6,13.0),(2,3.6,13.0,14.6),(0,XB,13.0,C)):W(w,3,a,b,GY-(.75 if a!=-3.0 and b!=14.6 or at==13.0 else 0),-.03,at)
def cable(B,p,q,y,n=None,mt='steel',posts=True):   # a rail of steel posts and thin cables, with a flat wooden cap to lean on
    p,q=np.array(p,float),np.array(q,float);L=np.hypot(*(q-p));al=abs(q[0]-p[0])>abs(q[1]-p[1]);m=(p+q)/2;s=lambda l,h,t:(l,h,t) if al else (t,h,l)
    B(*s(L+.06,.045,.09),(m[0],y+1.10,m[1]),'cedarc' if 0 else 'cedar')
    for k in range(9):B(*s(L,.007,.007),(m[0],y+.085+.108*k,m[1]),mt)
    n=n or max(1,round(L/1.5))
    for i in range(n+1):c=p+(q-p)*i/n;B(.035,1.09,.035,(c[0],y+.545,c[1]),mt)
def sail(g,P,sag=.20,n=9,mat='white'):   # a sheet of cloth stretched between four corners at different heights, its edges cut in curves
    P=np.array(P,float);u=np.linspace(0,1,n);G_=[]
    for a in u:
        for b in u:
            e=lambda t:.30*4*t*(1-t);p=(P[0]*(1-a)+P[1]*a)*(1-b)+(P[3]*(1-a)+P[2]*a)*b;c=P.mean(0);k=max(e(a)*(1-2*min(b,1-b))**3,e(b)*(1-2*min(a,1-a))**3);G_.append(p+(c-p)*np.array([k*.55,k*.2,k*.55])*.6)
    G_=np.array(G_);F=[]
    for i in range(n-1):
        for j in range(n-1):k=i*n+j;F+=[[k,k+1,k+n+1],[k,k+n+1,k+n]]
    F=np.array(F);nr=np.cross(G_[F[:,1]]-G_[F[:,0]],G_[F[:,2]]-G_[F[:,0]]);N=np.zeros_like(G_);[np.add.at(N,F[:,k],nr) for k in range(3)];N/=np.linalg.norm(N,axis=1,keepdims=True)
    if N[:,1].mean()<0:F=F[:,::-1];N=-N
    return G_,F,N
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;FR='black'
    for w,a,b,lo,hi,at in wins:
        W_=b-a;H_=hi-lo;c=(a+b)/2;m=(lo+hi)/2;glass.append((w,a,b,lo,hi,at-(.09 if w>1 else -.09)));o=-.075
        for q in(a+.022,b-.022):bar(w,q,m,at,o,.045,H_,.06,FR)
        for y in(lo+.022,hi-.022):bar(w,c,y,at,o,W_,.045,.06,FR)
        n=max(1,round(W_/1.25))
        for i in range(1,n):bar(w,a+W_*i/n,m,at,o,.036,H_-.05,.055,FR)
        bar(w,c,lo-.02,at,.0,W_+.02,.035,.07,FR)
        for q in(a-.05,b+.05):bar(w,q,m,at,.016,.10,H_+.20,.034,'white')
        bar(w,c,hi+.05,at,.018,W_+.20,.10,.04,'white')
        if lo-(U if lo>U else 0)>.2:bar(w,c,lo-.065,at,.045,W_+.26,.05,.11,'white')
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.02,at,-.07,b-a+.02,.045,.17,'cedar')
        for u in(a-.05,b+.05):bar(w,u,(lo+hi)/2+.05,at,.016,.10,hi-lo+.10,.034,'white')
        bar(w,c,hi+.05,at,.018,b-a+.20,.10,.04,'white')
    for x,z in((XA,ZB),(XB,ZB),(XA,ZF),(XB,ZF)):   # corner boards
        q,e=np.sign(x-(XA+XB)/2),np.sign(z);y1=U+.02 if z<0 else Y(x)-TK;B(.13,y1-0,.13,(x-q*.045,y1/2,z-e*.045),'white')
    for q,x in((-1,XA),(1,XB)):y1=Y(x)-TK;B(.13,y1-U,.13,(x-q*.045,(y1+U)/2,ZM+.045),'white')
    for w,a,b,at in((2,XA,XB,ZF),(1,ZB,ZF,XA)):bar(w,(a+b)/2,U-.04,at,.03,b-a+.06,.24,.06,'white')
    # the roof: a thin white shell, warm boards beneath
    for i in range(NR):
        a,b=XR[i],XR[i+1];ya,yb=Y(a),Y(b);l=np.hypot(b-a,yb-ya);an=np.arctan2(yb-ya,b-a);xm,ym=(a+b)/2,(ya+yb)/2;B(l+.006,TK-.01,ZO-ZE,(xm+sin(an)*(TK/2),ym-cos(an)*(TK/2+.002),(ZE+ZO)/2),'white',rz=an)
        k=TK+.008;B(l+.006,.014,ZO-ZE-.10,(xm+sin(an)*k,ym-cos(an)*k,(ZE+ZO)/2),'cedar',rz=an)
    # balcony, on slim posts that lean outward and go on up to the roof
    B(6.52-XB,.20,D-C+.28,((6.52+XB)/2,U-.125,0),'white');B(6.40-XB,.014,D-C+.10,((6.40+XB)/2,U-.236,0),'cedar')
    n=20;[B(.129,.024,D-C+.24,(XB+.02+(6.48-XB)*(i+.5)/n,U-.012,0),'cedar') for i in range(n)]
    for z in(-11.7,-7.9,-3.95,0,3.95,7.9,11.9):
        top=Y(6.75)-TK if z>ZM else U+2.55;h=top+.02;x0,x1=5.55,6.55+(.22 if z>ZM else 0);l=np.hypot(h,x1-x0);B(.13,l,.13,((x0+x1)/2,h/2,z),'white',rz=-np.arctan2(x1-x0,h));B(.30,.03,.30,(x0+.01,.012,z),'steel')
    cable(B,(6.46,C-.08),(6.46,D+.08),U,16);cable(B,(XB+.04,D+.08),(6.46,D+.08),U,2);cable(B,(XB+.02,C-.08),(6.46,C-.08),U,2)
    # the roof deck over the changing rooms: boards, a white edge, rails, two sails for shade
    n=66;[B((B_+.06-A-.02)/n-.012,.024,ZM-ZB+.02,(XA+.02+(XB-XA-.04)*(i+.5)/n,U-.012,(ZM+ZB)/2),'cedar') for i in range(n)]
    bar(0,(XA+XB)/2,U-.04,ZB,.03,XB-XA+.06,.24,.06,'white');cable(B,(XA+.05,ZB+.05),(SX0-.04,ZB+.05),U,8);cable(B,(SX1+.04,ZB+.05),(XB,ZB+.05),U,1);cable(B,(XA+.05,ZB+.05),(XA+.05,ZM+.02),U,5)
    M=[(XA+.35,-11.6,3.35),(-3.0,-11.7,2.45),(1.45,-11.7,3.45)]
    for x,z,h in M:B(.10,h,.10,(x,U+h/2,z),'white');t.lathe([(0,0),(.075,0),(.04,.10),(0,.12)],(x,U+h,z),10,'steel')
    yb=lambda x:Y(x)-TK-.35
    for P in([(XA+.35,U+3.30,-11.6),(-3.05,U+2.40,-11.7),(-3.4,U+3.05,ZM-.04),(XA+.35,U+2.35,ZM-.04)],[(-2.95,U+2.40,-11.7),(1.45,U+3.40,-11.7),(3.2,U+2.45,ZM-.04),(-3.2,U+3.05,ZM-.04)]):
        V,F,N=sail(g,P);m=g(EXT,'white');T_=np.zeros((len(V),2));m.add('white',V+N*.006,F,T_,None,N);m.add('white',V-N*.006,F[:,::-1],T_,None,-N)
        for p in P:B(.05,.05,.05,p,'steel')
    # the outside stair: thick treads between two steel beams
    h=U-GY;L=SN*ST;z0=ZB-.02;an=np.arctan2(SR,ST);lg=np.hypot(h,L)
    for i in range(1,SN):B(SX1-SX0-.10,.045,ST+.035,((SX0+SX1)/2,U-SR*i-.022,z0-ST*(i-.5)),'cedar');B(SX1-SX0-.12,SR-.05,.016,((SX0+SX1)/2,U-SR*i+.07,z0-ST*(i-1)-.012),'white')
    for x in(SX0,SX1):
        B(.055,.27,lg-.05,(x,U-h/2-.10,z0-L/2+.03),'white',rx=-an)
        B(.075,.045,lg,(x,U-h/2+.98,z0-L/2+.10),'cedar',rx=-an)
        for i in range(0,SN,3):B(.032,.98,.032,(x,U-SR*(i+.5)+.47,z0-ST*(i+.25)),'steel')
        for k in range(8):B(.007,.007,lg-.10,(x,U-h/2+.10+.105*k,z0-L/2+.10),'steel',rx=-an)
    B(SX1-SX0+.3,.08,.9,((SX0+SX1)/2,GY+.05,z0-L-.25),'conc')
    # decks on the ground: porch and sea terrace
    n=70;[B(.128,.024,D+14.6-.02 if 3.66<x<13 else 0,(x,-.012,1.3),'cedar') for x in np.arange(3.72,12.98,.140)]
    [B(.128,.024,14.6-ZF,(x,-.012,(14.6+ZF)/2),'cedar') for x in np.arange(-2.93,3.66,.140)]
    # steps: at the front, toward the sea, and back to the boat yard
    t.steps(-1.4,3.1,14.6,1,1,'cedar');t.steps(9.0,12.6,C,-1,1,'cedar');B(.34,.05,20.,(13.17,GY/2,-.6),'cedar');B(.30,-GY/2-.03,19.96,(13.17,GY*.75-.02,-.6),'cedar')
    # over the door: a short white canopy; a ring buoy sign; lamps in the soffit
    B(3.6,.12,1.7,(.15,2.86,ZF+.85),'white');B(3.5,.014,1.62,(.15,2.79,ZF+.84),'cedar');[B(.05,.62,.05,(x,3.2,ZF+.30),'steel',rx=.9) for x in(-1.2,1.5)]
    th=np.linspace(0,2*pi,41)
    for k in range(8):
        v=np.linspace(k*pi/4,(k+1)*pi/4,7);m=g(EXT,'plast#c8452f' if k%2 else 'white')
        P,F,U_=ring_(-7.25,3.30,ZF+.12,.40,.085,v);m.add('plast#c8452f' if k%2 else 'white',P,F,U_)
    [B(.07,.02,.07,(5.0,U-.246,z),'lampg') for z in(-9.8,-5.9,-2,2,5.9,9.8)];[B(.07,.02,.07,(x,2.778,ZF+.85),'lampg') for x in(-.9,1.2)]
    # on the flat end of the roof: panels that make electricity
    for i in range(3):
        for j in range(5):x=-8.9+1.12*i;q=np.arctan2(Y(x+.5)-Y(x-.5),1);B(1.05,.035,1.70,(x,Y(x)+.09,-2.9+2.95*j*.62),'black',rz=q)
    # heat pumps and gas bottles? none: the machines stand behind a screen of slats at the side
    for z in(-11.2,-10.2):B(.36,.85,.92,(XA-.34,GY+.52,z),'white');t.lathe([(0,0),(.33,0),(.33,.03),(0,.03)],(XA-.53,GY+.55,z),20,'black') if 0 else B(.02,.62,.62,(XA-.53,GY+.55,z),'black')
    for i in range(20):B(.045,1.25,.03,(XA-.74,GY+.66,-11.85+.118*i),'cedar')
    for y in(.25,1.10):B(.03,.05,2.35,(XA-.70,GY+y,-10.73),'cedar')
def ring_(x,y,z,Rr,r,v):
    P=[];F=[];n=10
    for q in v:
        for j in range(n):a=2*pi*j/n;P.append((x+(Rr+r*cos(a))*cos(q),y+(Rr+r*cos(a))*sin(q),z+r*.75*sin(a)))
    for i in range(len(v)-1):
        for j in range(n):a,b=i*n+j,i*n+(j+1)%n;F+=[[a,a+n,b+n],[a,b+n,b]]
    return np.array(P),np.array(F),np.zeros((len(P),2))
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    pass
PV={"ext.0":(.93,.93,.90),"ext.1":(.66,.58,.46),"ext.2":(.92,.93,.93),"ext.3":(.62,.60,.56)}
REG=dict(n='Marina and beach club',model='Marina and beach club',style='Coastal modern',look=2,after='recre',heat='AC',tp="[('bt_porc','#e8e8e4')]",ent=['porch',.15,13.9,0],
 note='The docks float. When the water comes up the docks come up with it, so the step from dock to boat is always the same. Only the gangway changes: it lies steeper when the water is low.',
 hs=dict(sky='sky2',yr=2025,sz='Extra large',d='A beach club under a white roof that rises like a wave, and floating docks full of boats to take out. Café, surf and paddle room, changing rooms, a harbor office, a sailing classroom, a lounge, and a roof deck under sails.'),
 lot="""n='Marina and beach club',shore=1,D=32.0,gy=.30,dx=-1.5,px=2.0,front=(2.0,15.2),drive=(17.6,1.5),bend=[0,(-7.0,18.4),(-8.0,18.2)],ground='lawn',yard='marin',lab=9.6,letter='mblack',
  body=[(-9.64,3.64,-12.14,12.14)],flat=[(-3.0,13.0,12.1,14.6),(3.6,13.0,-12.0,12.2)],step=[(-1.4,3.1,14.57,14.95,-.02,-.30),(9.0,12.6,-12.36,-11.97,-.30,-.02),(12.97,13.35,-10.6,9.4,-.02,-.30),(1.9,3.2,-18.64,-12.1,-.30,3.70)],
  low=[],path=[(1.6,14.3),(.4,12.8)],back=[(-2.0,-13.6),(-2.0,-12.6),(-2.0,-10.0)],wstep=[(-1.5,3.2,14.5,15.0),(9.0,12.6,-12.4,-11.9)],edge=[(-9.68,3.7,-12.2,12.2),(-3.04,13.04,12.1,14.64),(3.6,13.04,-12.04,12.2)],
  lamps=[(.15,13.4,2.7,.7),(5.0,0,3.3,.8)],park=[('car_suv',-10.6,18.2,'#d8c9a4',0,.0),('mr_slp',34.8,-13.7,None,3.1416,-.8),('mr_cab',39.2,-13.5,None,3.1416,-.8),('mr_slp',47.7,-13.7,'#8e2a2e',3.1416,-.8),('mr_bow',51.8,-14.3,None,3.1416,-.8),('mr_slp',60.3,-13.7,'#2f6148',3.1416,-.8),('wb_dng',34.9,-23.2,None,0,-.8),('mr_bow',39.2,-24.3,'#2f7f86',0,-.8),('bo_tnd',43.5,-22.7,None,0,-.8),('mr_cab',47.7,-25.1,'#ffffff',0,-.8),('wb_lau',56.2,-24.3,None,0,-.8),('mr_cat',60.3,-23.5,None,0,-.8),('kayak',31.2,-22.6,None,0,-.8),('supbd',32.4,-22.6,None,0,-.8)]""",
 yard="")
