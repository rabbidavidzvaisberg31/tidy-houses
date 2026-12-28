"""An A-frame cabin, about 1962: two steep roofs that lean on each other and are the walls as well, a front all of glass up to the peak, a deck under the overhang, a loft that looks down into the big room. Our own design, in the manner of the cabins sold as plans and kits at the time."""
import numpy as np,make as K,vic
from math import pi,sin,cos,hypot,atan2
from ext import *
import vault
from dome import strut
PIN=(.60,.45,.29);DEC=(.42,.31,.22);TIL=(.60,.58,.53);STO=(.50,.48,.45);G=0;U=2.75;H=2.45;EXT=10;WOOD='pine';GY=-1.05
X=4.10;KN=.42;SL=1.75;RC=KN+SL*X;HY=hypot(1,SL);TH=.28;RY=RC+TH*HY;ZF,ZB=6.60,-7.50;XE=4.90;Z1,Z2=.70,.82   # inside width, knee wall, slope, inner ridge; the roof's thickness, its ridge, the ends, the eaves
XU=2.45;yc=lambda x,o=0.:RC+o-SL*abs(x)
S2=[(SL,0,RC),(-SL,0,RC)];S3=S2+[(0,0,H)]
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
PLAN=dict(H=H,tx=.085,u0=.73,hdri='je_gray_park',style='afram',midrail=False,rail='pine',ground=1,gy=GY,lot=[0,0,9,13],path=[0,0,12.6],foot=[0,0,4.9,7.4],clip=99.,cliptop=.02,freeover=True,rooms=[
 R('great','Living room under the peak',-X,X,Z2,ZF,PIN,.0,G,RC),R('kitchen','Kitchen',-X,-1.22,-3.30,Z1,PIN,.4),R('pantry','Pantry',-X,-1.22,-4.60,-3.42,PIN,pi/2),R('hall','Stair hall',-1.10,1.10,-4.60,Z1,PIN,0),R('bath','Bathroom',1.22,X,-4.60,-2.02,TIL,.3),R('nook','Book nook',1.22,X,-1.90,Z1,PIN,-.4),R('main','Main bedroom',-X,1.90,ZB,-4.72,PIN,pi),R('dress','Dressing room',2.02,X,ZB,-4.72,PIN,pi),
 R('loft','Loft',-XU,XU,-4.60,Z1,PIN,pi,U,RC-U),R('two','Bedroom under the peak',-XU,XU,ZB,-4.72,PIN,pi,U,RC-U),
 R('porch','Front deck',-X,X,ZF+.14,9.30,DEC,.0,G,2.6),R('terr','Back deck',-2.70,2.70,-9.80,ZB-.14,DEC,pi,G,2.6)],
 win=[(0,2,-X,-.62,.03,RC,0),(0,2,.62,X,.03,RC,0),(0,2,-.62,.62,2.34,RC,0),(9,0,-XU,XU,.80,RC-U,0),(6,0,-2.30,-1.25,.55,2.15,1),(6,0,-1.10,-.05,.55,2.15,1)],
 doors=[(0,10,-.50,.50,2.16),(0,1,-2.95,-1.45,2.28),(0,3,-1.04,1.04,2.32),(0,5,1.45,2.95,2.28),(1,2,-2.75,-1.90,2.05),(3,4,-4.48,-3.66,2.05),(3,6,-1.0,-.15,2.05),(6,7,-6.55,-5.75,2.05),(6,11,.62,1.54,2.12),(8,9,-.98,-.13,2.05)],
 over=[(8,0,-XU+.012,XU-.012,U,RC)],out={10:(5,),11:(5,)},bare=[],sky=[],
 stairs=[dict(a=3,b=8,x0=.12,x1=1.10,z0=-3.55,z1=.05,ax=1,s=-1,n=14,well=[.12,1.10,-3.55,-.30],main=1,flip=1)],
 vault={0:dict(p=S2),1:dict(p=S3),2:dict(p=S3),4:dict(p=S3),5:dict(p=S3),6:dict(p=S3),7:dict(p=S3),8:dict(p=S2),9:dict(p=S2)})
import base as Bs
Bs.cellar(PLAN,[('cst','Cellar hall',-1.10,1.10,-4.60,Z1,TIL,0,'fin'),('game','Game room',-X,1.90,Z2,ZF,PIN,.4,'fin'),('bunk','Bunk room',-X,-1.22,-4.60,Z1,PIN,.4,'fin'),('bathc','Shower room',1.22,X,-4.60,-2.60,TIL,.3,'fin'),('sauna','Sauna',1.22,X,-2.48,Z1,PIN,-.3,'plain'),('mech','Furnace room',2.02,X,Z2,3.40,Bs.CO,-.4,'raw'),('laun','Laundry',2.02,X,3.52,ZF,TIL,-.3,'plain'),('ski','Ski and boot room',-X,X,ZB,-4.72,STO,pi,'plain')],
 [(0,1,-1.02,-.10,2.05),(0,2,-2.2,-1.35,2.05),(0,3,-4.45,-3.65,2.05),(3,4,1.6,2.4,2.0),(1,5,1.0,1.85,2.05),(1,6,4.2,5.05,2.05),(0,7,-.95,-.10,2.05)],Bs.below(3,.12,1.10,-3.55,main=1,flip=1))
KI=len(PLAN['rooms'])-8
PLAN['win']+=[(KI+1,1,1.2,2.2,1.74,2.18,1),(KI+1,1,4.6,5.6,1.74,2.18,1),(KI+2,1,-3.6,-2.6,1.74,2.18,1),(KI+2,1,-1.6,-.6,1.74,2.18,1),(KI+3,3,-3.6,-2.9,1.74,2.18,1),(KI+6,3,4.6,5.4,1.74,2.18,1),(KI+7,0,-3.6,-2.9,1.74,2.18,1)]
ZR,ZE,ZRB,ZEB=ZF+2.55,ZF+1.05,ZB-1.55,ZB-.75   # how far the roof runs out: at the ridge and at the eaves, in front and behind
ye=RY-SL*XE;FX,FZ=-2.55,2.75
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;o=X+.14;D=XE*HY
    for w,a,b,at in((0,-o,o,ZB-.14),(2,-o,o,ZF+.14),(1,ZB-.14,ZF+.14,-o),(3,ZB-.14,ZF+.14,o)):W(w,3,a,b,GY,-.05,at)
    for w,at in((1,-o),(3,o)):W(w,0,ZB-.14,ZF+.14,-.05,KN+.12,at)
    yt=U+.80;xt=(RC+.3-yt)/SL;W(0,0,-xt,xt,-.05,yt,ZB-.14);yk=RC+.3-SL*o
    for a,b,p in((-o,-xt,[(0,yt+.05),(0,yt-yk),(o-xt,0),(o-xt,yt+.05)]),(xt,o,[(0,yt+.05),(0,0),(o-xt,yt-yk),(o-xt,yt+.05)])):W(0,0,a,b,-.05,yt,ZB-.14,p)
    for q in(-1,1):
        L=ZR-ZRB;s.slope((0,RY,ZRB),(0,0,1),L,(q*XE,-SL*XE,0),D,(q*SL,1,0),[(0,0),(L,0),(ZE-ZRB,D),(ZEB-ZRB,D)])
def plate(m,mat,P,n,C=(1,1,1),u=(0,0,1)):   # a flat piece of boarding with any (bulging) outline, seen from the side n
    P=np.array(P,float);n=np.array(n,float)/np.linalg.norm(n);u=np.array(u,float);v=np.cross(n,u);F=np.array([[0,i,i+1] for i in range(1,len(P)-1)]);F=F if vault.newell(P)@n>0 else F[:,::-1];m.add(mat,P,F,np.c_[P@v,P@u],C,np.tile(n,(len(P),1)))
def panes(glass,z,cells,top,q=1):   # glass between the bars: cells (x0,x1,y0,y1), cut off under the line top(x)
    for a,b,lo,hi in cells:
        P=np.array([(a,lo),(b,lo),(b,hi),(a,hi)],float)
        for s in(-1,1):
            if len(P)>2:P=vault.cut(P,top(0)-SL*s*P[:,0]-P[:,1])
        if len(P)<3:continue
        P=P if q>0 else P[::-1];P=[(x,y,z) for x,y in P];n=len(P)
        for i in range(1,n-1,2):glass.append(('q',[P[0],P[i],P[i+1],P[i+2] if i+2<n else P[i+1]]))
def gable(g,k,glass,z,q,xs,ys,y0,xm,mat,skip=()):   # posts at xs, rails at ys, boards along the slopes
    m=g(k,mat);t=.15;w=.11;tp=lambda x:RC-.05-SL*abs(x);pm=(RC-.05-y0)/SL
    for s in(-1,1):strut(m,mat,(0,RC+.06,z),(s*(pm+.10),y0+.06-.10*SL+.05,z),(0,0,1),.30,t)
    for x in xs:
        if tp(x)-y0>.2:vic.bx(m,mat,.09,tp(x)-y0,t-.02,(x,(tp(x)+y0)/2,z))
    for y,h in ys:
        xx=min(xm,(RC-.05-y)/SL)
        for a,b in skip if y<2.2 else ():pass
        vic.bx(m,mat,2*xx,h,t-.01,(0,y,z))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;CD='cedar';BL='black';k=EXT;o=X+.14
    # the glass front: posts, rails, and panes that fill the A right up to its peak
    z=ZF+.075;xs=[-2.95,-1.78,-.60,.60,1.78,2.95];m=g(k,CD);t_=.15;tp=lambda x:RC-.05-SL*abs(x)
    for s in(-1,1):strut(m,CD,(0,RC+.02,z),(s*(X+.12),KN-.12*SL+.02,z),(0,0,1),.34,t_);strut(m,CD,(0,RC+.32,z),(s*(X+.12),KN-.12*SL+.32,z),(0,0,1),.30,t_-.02)
    for x in xs:vic.bx(m,CD,.09,tp(x),t_-.02,(x,tp(x)/2,z))
    for y,h in((2.42,.16),(4.75,.12)):vic.bx(m,CD,2*(RC-.05-y)/SL,h,t_-.01,(0,y,z))
    for a,b in((-X-.05,-.60),(.60,X+.05)):vic.bx(m,CD,b-a,.10,t_-.01,((a+b)/2,.03,z))
    vic.bx(m,CD,.07,RC-4.75-.1,t_-.02,(0,(RC+4.75)/2-.05,z))
    v=[-X]+xs+[X];cell=[(a,b,.07,2.35) for a,b in zip(v,v[1:]) if not(a==-.60)]+[(a,b,2.49,4.70) for a,b in zip(v,v[1:])]+[(-1.78,0,4.80,RC),(0,1.78,4.80,RC)];panes(glass,z-.01,cell,lambda x:RC-.12)
    # behind: a smaller A of glass over the boards
    z=ZB-.075;yt=U+.80;xt=(RC-.05-yt)/SL
    for s in(-1,1):strut(m,CD,(0,RC+.02,z),(s*(xt+.22),yt-.22*SL+.07,z),(0,0,1),.34,t_);strut(m,CD,(0,RC+.32,z),(s*(o+.02),RC+.32-SL*(o+.02),z),(0,0,1),.30,t_-.02)
    for x in(-1.25,0,1.25):vic.bx(m,CD,.09,tp(x)-yt,t_-.02,(x,(tp(x)+yt)/2,z))
    vic.bx(m,CD,2*xt+.1,.12,t_+.03,(0,yt-.02,z));y=U+2.42;vic.bx(m,CD,2*(RC-.05-y)/SL,.09,t_-.01,(0,y,z))
    v=[-xt-.1,-1.25,0,1.25,xt+.1];panes(glass,z,[(a,b,yt,y-.03) for a,b in zip(v,v[1:])]+[(-1.6,0,y+.04,RC),(0,1.6,y+.04,RC)],lambda x:RC-.12,-1)
    # plain windows and doors
    for w,a,b,lo,hi,at in wins:
        if abs(hi-lo)>1.9 or w==2 or (w==0 and lo>U):continue
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at);[bar(w,q,(lo+hi)/2,at,.014,.085,hi-lo+.02,.045,CD) for q in(a-.04,b+.04)];bar(w,c,hi+.05,at,.016,W+.17,.10,.05,CD);bar(w,c,lo-.035,at,.03,W+.20,.05,.10,CD)
    for w,a,b,lo,hi,at in doors:
        if w==2:continue
        c=(a+b)/2;[bar(w,q,(lo+hi)/2,at,.014,.09,hi-lo,.045,CD) for q in(a-.045,b+.045)];bar(w,c,hi+.05,at,.016,b-a+.18,.10,.05,CD)
    for x in(-.60,.60):vic.bx(m,CD,.12,2.34,.155,(x,1.17,ZF+.077))
    # the roof from below: boards, rafters, and the edges that lean out at the peak
    n=TH-.02
    for q in(-1,1):
        nx=np.array((q*SL,1,0))/HY;P=lambda x,z,d:tuple(np.array((q*x,RY-SL*x,z))-nx*d)
        for a,b,c_,d_ in((ZF+.14,ZR,ZF+.14,ZE),(ZRB,ZB-.14,ZEB,ZB-.14)):plate(m,CD,[P(0,a,.07),P(0,b,.07),P(XE,d_,.07),P(XE,c_,.07)],-nx)
        plate(m,CD,[P(o-.3,ZB-.14,.07),P(o-.3,ZF+.14,.07),P(XE,ZF+.14,.07),P(XE,ZB-.14,.07)],-nx)
        for e,f,out in((ZR,ZE,1),(ZRB,ZEB,-1)):   # the slanting edge
            a,b=np.array(P(0,e-.03*out,.13)),np.array(P(XE,f-.03*out,.13));strut(m,CD,a,b,nx,.07,.29);strut(g(k,BL),BL,a+nx*.155+(0,0,.02*out),b+nx*.155+(0,0,.02*out),nx,.13,.025)
        for z in(ZF+.72,ZF+1.50,ZF+2.14,ZB-.62,ZB-1.10):   # rafters in the open, as long as the edge allows
            f=lambda x:(ZR+(ZE-ZR)*x/XE) if z>0 else (ZRB+(ZEB-ZRB)*x/XE);l=XE if abs(z-(ZF if z>0 else ZB))<abs(f(XE)-(ZF if z>0 else ZB)) else XE*abs((f(0)-z)/(f(0)-f(XE)));strut(m,CD,P(0,z,.15),P(l-.05,z,.15),nx,.09,.17)
        strut(m,CD,P(XE-.02,ZEB+.03,.15),P(XE-.02,ZE-.03,.15),nx,.05,.24)
    strut(m,CD,(0,RC+.10,ZF+.10),(0,RC+.10,ZR-.10),(0,1,0),.14,.32);strut(m,CD,(0,RC+.10,ZRB+.10),(0,RC+.10,ZB-.10),(0,1,0),.14,.32)
    for q in(-1,1):nx=np.array((q*SL,1,0))/HY;d=np.array((q,-SL,0))/HY;a=np.array((0,RY,ZRB-.03))+d*.11+nx*.014;b=np.array((0,RY,ZR+.03))+d*.11+nx*.014;strut(g(k,BL),BL,a,b,nx,.24,.02)
    # the stovepipe
    y=RY+SL*FX;t.lathe([(0,0),(.17,0),(.17,.06),(.125,.10),(.125,2.7),(.10,2.7),(.10,2.78),(.21,2.80),(.21,2.86),(.02,2.98),(0,2.98)],(FX,y-.25,FZ),16,'steel');t.lathe([(0,0),(.30,0),(.17,.20),(0,.20)],(FX,y-.02,FZ),16,BL)
    # the front deck: long boards, broad steps in the middle, rails of wood and thin cable
    DW='cedar';x0,x1,z0,z1=-X,X,ZF+.14,9.30
    def deck(x0,x1,z0,z1,e):   # e: the outer edge
        n=round((x1-x0)/.143);w=(x1-x0)/n;[B(w-.008,.036,z1-z0,(x0+w*(i+.5),-.018,(z0+z1)/2),DW) for i in range(n)];B(x1-x0,.02,z1-z0,((x0+x1)/2,-.050,(z0+z1)/2),BL)
        B(x1-x0+.04,.20,.045,((x0+x1)/2,-.13,e));[B(.045,.20,z1-z0,(x,-.13,(z0+z1)/2)) for x in(x0-.002,x1+.002)]
        for x in np.linspace(x0+.10,x1-.10,max(2,round((x1-x0)/2.1)+1)):B(.14,-GY-.10,.14,(x,(GY-.10)/2,e-(.12 if e>0 else -.12)),DW);t.lathe([(0,0),(.17,0),(.14,.14),(0,.14)],(x,GY,e-(.12 if e>0 else -.12)),12,'stonef')
    def rail(p,q):   # posts, a flat cap, five cables
        p,q=np.array(p,float),np.array(q,float);L=hypot(*(q-p));n=max(1,round(L/1.5));al=abs(q[0]-p[0])>abs(q[1]-p[1]);c=(p+q)/2
        for i in range(n+1):u=p+(q-p)*i/n;B(.075,1.0,.075,(u[0],.50,u[1]),DW)
        B(L+.10 if al else .13,.035,.13 if al else L+.10,(c[0],1.015,c[1]),DW);[B(L if al else .010,.010,.010 if al else L,(c[0],y,c[1]),'steel') for y in(.14,.31,.48,.65,.82)]
    deck(x0,x1,z0,z1,z1);w=1.25;ze=z1-.07;t.steps(-w,w,z1,1,NS,DW)
    for s in(-1,1):rail((s*(X-.07),z0+.10),(s*(X-.07),ze));rail((s*(X-.07),ze),(s*(w+.08),ze));srail(B,g,k,s*(w+.08),z1,1,DW)
    x0,x1,z0,z1=-2.70,2.70,-9.80,ZB-.14;deck(x0,x1,z0,z1,z0);ze=z0+.07;a,b=1.0,2.3;t.steps(a,b,z0,-1,NS,DW)
    for s in(-1,1):rail((s*2.63,z1-.10),(s*2.63,ze))
    rail((-2.63,ze),(a-.08,ze));rail((b+.08,ze),(2.63,ze)) if 0 else None;srail(B,g,k,a-.08,z0,-1,DW);srail(B,g,k,b+.08,z0,-1,DW)
    B(8.44,.12,.04,(0,-.10,ZB-.155),CD)
NS=5
def srail(B,g,k,x,z,e,mat):   # beside the steps down
    ri=-GY/(NS+1);L=.30*NS;a,b=np.array((x,.93-ri*.3,z+e*.05)),np.array((x,GY+ri*.7+.93,z+e*(L-.03)));m=g(k,mat);strut(m,mat,a,b,(0,1,0),.12,.035)
    for f in(.02,.98):p=a+(b-a)*f;lo=GY if f>.5 else -.30;B(.075,p[1]-lo,.075,(x,(p[1]+lo)/2,p[2]),mat)
    for d in(.19,.38,.57,.76):strut(g(k,'steel'),'steel',a-(0,d,0),b-(0,d,0),(0,1,0),.010,.010)
    c0,c1=np.array((x,-.16,z)),np.array((x,GY+.06,z+e*L));strut(m,mat,c0,c1,(0,1,0),.05,.26)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    PN='oak#b98a55';I={q[0]:i for i,q in enumerate(RMS)}
    nr=[np.array((q*SL,1,0))/HY for q in(-1,1)]
    def pair(r,z,ylo,w=.10,h=.20,tie=None):   # two rafters that meet under the ridge, and a beam between them
        m=g((I[r],4),PN)
        for q,n in zip((-1,1),nr):xb=(RC-ylo)/SL;a=np.array((q*.02,RC-.02*SL,z))-n*(h/2-.004);b=np.array((q*xb,ylo,z))-n*(h/2-.004);strut(m,PN,a,b,n,w,h)
        if tie:x=(RC-tie)/SL-.02;[vic.bx(m,PN,2*x,.17,.05,(0,tie,z+s*.075),r=.004) for s in(-1,1)]
    for i,z in enumerate((1.55,2.72,3.89,5.06,6.23)):pair('great',z,.10,tie=5.55 if i%2==0 else None)
    for z in(-3.4,-2.2,-1.0):pair('loft',z,U+.12,.09,.16,tie=U+3.15)
    for z in(-6.6,-5.6):pair('two',z,U+.12,.09,.16,tie=U+3.15)
    for r in('great','loft','two'):
        z0,z1=RMS[I[r]][4:6];vic.bx(g((I[r],4),PN),PN,.13,.24,z1-z0-.01,(0,RC-.13,(z0+z1)/2),r=.004)
    m=g((0,0),PN);vic.bx(m,PN,2*(RC-U)/SL-.1,.34,.05,(0,U-.15,Z2+.025),r=.005);vic.bx(m,PN,2*(RC-U)/SL-.1,.04,.20,(0,U+.015,Z1+.06),r=.004)   # the edge of the loft
    xt=(RC-U-.80)/SL-.01;vic.bx(g((9,0),PN),PN,2*xt,.045,.30,(0,U+.80,ZB-.05),r=.006)
    m=g((9,0),PN)
    for q in(-1,1):strut(m,PN,(q*.02,RC-.05,ZB-.04),(q*xt,U+.83,ZB-.04),(0,0,1),.05,.20)
REG=dict(n='A-frame cabin',model='A-frame cabin',style='A-frame cabin',look=2,after='dome',heat="one(('regis',None))",tp="[('bt_porc','#f4efe4')]",ent=['porch',0,8.4,0],
 note='An A-frame is nearly all roof. Two steep slopes lean on each other, and they are the walls as well. Snow slides right off, and there is little to build. That made it the favorite vacation cabin of the 1950s and 1960s, sold as plans and as ready-cut kits.',
 hs=dict(sky='sky2',yr=1962,sz='Medium',r0=0,d='Two steep roofs that lean on each other, and a front of glass up to the peak. A living room as high as the house around a cone fireplace, a loft that looks down into it, a book nook, and downstairs a ski room, bunks and a sauna.'),
 lot="""n='A-frame cabin',D=18.2,gy=1.05,dx=9.0,px=0,front=(0,10.9),drive=(3.2,1.55),ground='meadow',yard='afram',lab=11.0,letter='mblack',
  body=[(-4.30,4.30,-7.66,6.76)],flat=[(-4.1,4.1,6.7,9.3),(-2.7,2.7,-9.8,-7.6)],step=[(-1.25,1.25,9.3,10.8,-.02,-1.05),(1.0,2.3,-11.3,-9.8,-1.05,-.02)],
  low=[(-4.12,-3.94,6.7,9.3,0,1.0),(3.94,4.12,6.7,9.3,0,1.0),(-4.12,-1.24,9.14,9.32,0,1.0),(1.24,4.12,9.14,9.32,0,1.0),(-1.40,-1.24,9.2,10.9,-1.05,.95),(1.24,1.40,9.2,10.9,-1.05,.95),(-2.72,-2.54,-9.8,-7.6,0,1.0),(2.54,2.72,-9.8,-7.6,0,1.0),(-2.72,.92,-9.82,-9.64,0,1.0),(.84,.99,-11.4,-9.7,-1.05,.95),(2.31,2.46,-11.4,-9.7,-1.05,.95),(-4.95,-4.30,-8.3,7.6,-1.05,.7),(4.30,4.95,-8.3,7.6,-1.05,.7)],
  path=[(0,12.4),(0,11.6),(0,10.8)],back=[(1.65,-12.6),(1.65,-11.9),(1.65,-11.2)],wstep=[(-1.22,1.22,9.2,12.6),(1.0,2.3,-12.4,-9.6)],edge=[(-4.95,4.95,-8.2,7.7),(-4.1,4.1,7.6,9.3),(-2.7,2.7,-9.8,-7.6)],
  lamps=[(-.95,6.85,2.1,.6)],park=[('car_wagon',9.0,2.4,'#6a7f8c',0,.0)]""",
 yard="")
