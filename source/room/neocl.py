"""A neoclassical mansion in pale stone: a portico with four tall scroll-topped columns, a balustrade round the roof, a low dome in the middle, and a library two stories high with galleries at both ends. Our own design; it copies no house."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from vien import disc
OAK=(.46,.32,.19);MAR=(.68,.66,.62);TIL=(.66,.64,.60);STO=(.54,.52,.48);G=0;EXT=20;BLOCKS=True;WOOD='walnut';U=3.75;H1,H2,HL=3.4,3.0,6.75;GY=-.62
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-8.7,8.7,-6.0,5.8;L_,R_=-2.72,2.72;P=2.6;XA=8.84;ZB,ZF=-6.14,5.94;ZP=8.6;XP=3.75
FW=[(4.2,5.2),(6.9,7.9)];neg=lambda q:[(-b,-a) for a,b in q[::-1]];HW=[(-2.05,-1.35),(1.35,2.05)];SL=[(-2.2,-1.3),(1.2,2.1)];LW=[(1.9,2.9),(4.0,5.0)]
import spiral
PLAN=dict(H=H1,tx=.095,u0=.73,hdri='je_gray_park',style='neocl',midrail=False,rail='oak',ground=1,gy=GY,lot=[0,0,11.4,11],path=[0,0,10.2],foot=[0,0,9.0,8.4],rooms=[
 R('hall','Entrance hall',-P,P,.4,D,MAR,0),R('stair','Stair hall',-P,P,C,.28,MAR,0),R('lib','Two-story library',R_,B_,-2.7,2.6,OAK,-.6,G,HL),R('alc','Reading room',R_,B_,C,-2.82,OAK,-.5),R('study','Study',R_,B_,2.72,D,OAK,-.5),
 R('dining','Dining room',A,L_,.9,D,OAK,.6),R('kitchen','Kitchen',A,L_,-3.2,.78,MAR,.5),R('backh','Back hall',-4.4,L_,C,-3.32,MAR,.3),R('powder','Guest bathroom',-6.2,-4.52,C,-3.32,TIL,.3),R('laund','Laundry and pantry',A,-6.32,C,-3.32,TIL,.4),
 R('land','Upstairs hall',-P,P,C,.28,OAK,pi,U,H2),R('blue','Blue bedroom',-P,P,.4,D,OAK,.3,U,H2),R('galb','Library gallery, garden side',R_,B_,C,-2.82,OAK,-.5,U,H2),R('galf','Library gallery, front',R_,B_,2.72,D,OAK,-.5,U,H2),
 R('main','Main bedroom',A,L_,1.32,D,OAK,.6,U,H2),R('dress','Dressing room',-5.4,L_,-1.1,1.2,OAK,.4,U,H2),R('mbath','Main bathroom',A,-5.52,-1.1,1.2,TIL,.4,U,H2),R('two','Garden bedroom',A,-4.9,C,-1.22,OAK,.5,U,H2),R('lobby','Back lobby',-4.78,L_,C,-3.9,OAK,.4,U,H2),R('bathu','Shared bathroom',-4.78,L_,-3.78,-1.22,TIL,.4,U,H2),
 R('porch','Portico',-XP,XP,ZF,ZP,STO,.1,G,6.6),R('terr','Garden terrace',-4.0,4.0,-8.6,ZB,STO,pi,G,3.0)],
 win=[(4,2,*q,.5,2.85,1) for q in FW]+[(5,2,*q,.5,2.85,1) for q in neg(FW)]+[(0,2,*q,.5,2.85,1) for q in HW]+[(5,1,*q,.5,2.85,1) for q in LW]+[(6,1,-2.7,-1.7,1.12,2.7,1),(6,1,-.9,.1,1.12,2.7,1),(9,1,-5.2,-4.3,1.12,2.7,1)]
  +[(2,3,*q,.5,2.7,1) for q in SL]+[(2,3,*q,3.95,6.2,1) for q in SL]+[(3,0,5.2,6.2,.5,2.85,1),(9,0,-8.0,-7.0,1.12,2.7,1),(8,0,-5.7,-5.0,1.4,2.7,1),(7,0,-4.0,-3.2,1.12,2.7,1),(1,0,-1.8,-1.2,.5,2.5,1),(1,0,1.2,1.8,.5,2.5,1)]
  +[(13,2,*q,.55,2.4,1) for q in FW]+[(14,2,*q,.55,2.4,1) for q in neg(FW)]+[(11,2,*q,.55,2.4,1) for q in(HW[0],(-.5,.5),HW[1])]+[(14,1,*q,.55,2.4,1) for q in LW]+[(16,1,-.5,.5,.95,2.4,1),(17,1,-5.2,-4.3,.55,2.4,1),(17,1,-2.7,-1.8,.55,2.4,1)]
  +[(12,0,5.2,6.2,.55,2.4,1),(17,0,-8.0,-7.0,.55,2.4,1),(17,0,-6.2,-5.2,.55,2.4,1),(18,0,-4.0,-3.2,.55,2.4,1),(10,0,-.6,.6,.55,2.4,1)],
 doors=[(0,1,-1.0,1.4,2.75),(0,20,-.66,.66,2.55),(0,4,3.0,4.0,2.4),(0,5,3.0,4.0,2.4),(1,2,-2.3,-.9,2.5),(1,21,-.6,.6,2.45),(2,3,3.2,8.2,2.72),(2,4,3.2,8.2,2.72),(5,6,-7.0,-5.6,2.4),(1,7,-5.92,-5.07,2.15),(6,7,-4.1,-3.2,2.2),(7,8,-5.3,-4.5,2.15),(6,9,-8.2,-7.3,2.2),
  (10,11,.6,1.5,2.3),(10,15,-.76,.14,2.25),(10,18,-5.92,-5.07,2.25),(10,12,-4.5,-3.6,2.3),(11,13,3.0,4.0,2.3),(14,15,-4.4,-3.5,2.25),(14,16,-7.6,-6.8,2.2),(17,18,-5.4,-4.5,2.25),(18,19,-4.0,-3.2,2.2)],
 over=[(12,2,3.2,8.2,U,6.4),(13,2,3.2,8.2,U,6.4)],
 out={20:(5,),21:(5,)},bare=[],sky=[],stairs=[dict(a=1,b=10,x0=-P,x1=-1.5,z0=-4.9,z1=-.52,ax=1,s=-1,n=20,well=[-P,-1.5,-4.9,-.9],main=1,cap=3.36),spiral.plan(4,13,7.72,4.86,.85,255,n=18,frame='black',mt='oak',hr='brass')])
import base as Bs
Bs.cellar(PLAN,[('base','Cellar',-P,P,-6.0,2.6,Bs.ST,.4,'raw'),('mech','Boiler room',A,L_,-4.4,.8,Bs.CO,.6,'raw'),('wine','Wine cellar',R_,B_,-5.6,-1.0,Bs.ST,-.5,'vault')],[(0,1,-.7,.2,2.05),(0,2,-3.6,-2.7,2.05)],Bs.below(1,-P,-1.5,-4.9,well=[-P,-1.5,-4.9,-1.58]))
RF=U+H2+.35;EV=RF+.52;TOP=EV+.98   # wall top, cornice top, rail of the balustrade
ZC=ZP-.52;CX=[-3.22,-1.12,1.12,3.22];PS=.36
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    W(2,3,-XA,XA,GY,-.02,ZF);W(2,0,-XA,XA,-.02,EV,ZF);W(0,3,-XA,XA,GY,-.02,ZB);W(0,1,-XA,XA,-.02,EV,ZB)
    for w,at in((1,-XA),(3,XA)):W(w,3,ZB,ZF,GY,-.02,at);W(w,1,ZB,ZF,-.02,EV,at)
    s.hip(-XA+.30,XA-.30,ZB+.30,ZF-.30,EV+.04,.12)
    for w,a,b,at in((2,-XP,XP,ZP),(1,ZF,ZP,-XP),(3,ZF,ZP,XP),(0,-4.0,4.0,-8.6),(1,-8.6,ZB,-4.0),(3,-8.6,ZB,4.0)):W(w,3,a,b,GY,-.02,at)
    # the temple roof over the portico, running back into the balustrade
    hw=XP+.12;g=hw+.18;ry=EV+hw*PS
    for q in(1,-1):s.slope((0,ry+.02,ZF-.5),(0,0,1),ZP-ZF+.72,(q*g,-g*PS,0),np.hypot(g,g*PS),(q*PS,1,0))
    s.wall(2,0,-hw,hw,EV,ry,ZP-.16,[(0,ry-EV),(2*hw,ry-EV),(hw,0)])
def outside(g,wins,doors,glass):
    from greek import column
    t=Trim(g,EXT,GY);B,bar,m=t.B,t.bar,t.m
    def pediment(w,c,y,at,W,h):   # a small gable over a window
        z=at+(.05 if w in(2,3) else -.05);a=np.arctan2(h,W/2);l=np.hypot(h,W/2);bar(w,c,y+.03,at,.07,W+.10,.06,.18)
        for q in(-1,1):
            if w in(0,2):B(l+.05,.07,.18,(c+q*W/4,y+h/2+.05,at+(.07 if w==2 else -.07)),rz=-q*a)
            else:B(.18,.07,l+.05,(at+(.07 if w==3 else -.07),y+h/2+.05,c+q*W/4),rx=q*a)
        V=np.array([(-W/2,0),(W/2,0),(0,h)]);bar(w,c,y+h*.33,at,.012,W*.56,h*.52,.024)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;H=hi-lo;q=(lo+hi)/2;t.sash(glass,w,a,b,lo,hi,at);bar(w,c,q,at,-.066,W,.045,.05);nx=2 if W<.85 else 3
        for i in range(1,nx):bar(w,a+W*i/nx,q,at,-.070,.018,H,.026)
        for v in(.25,.75):bar(w,c,lo+H*v,at,-.070,W,.018,.026)
        for u in(a-.08,b+.08):bar(w,u,q,at,.022,.16,H,.06)
        bar(w,c,hi+.08,at,.026,W+.32,.16,.07);bar(w,c,lo-.055,at,.06,W+.42,.09,.18);[bar(w,u,lo-.16,at,.045,.10,.13,.12) for u in(a-.02,b+.02)]
        main=w in(2,3,1) and lo<.6 and W>.85
        if main or lo>3.9 and lo<4 and w==3:pediment(w,c,hi+.20,at,W+.60,.24)
        elif lo<4.5 and W>.85:bar(w,c,hi+.20,at,.07,W+.46,.06,.18)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,-.021,at,-.07,b-a+.02,.05,.17)
        for u in(a-.13,b+.13):bar(w,u,(lo+hi)/2,at,.05,.24,hi-lo,.12);bar(w,u,.13,at,.07,.29,.26,.15);bar(w,u,hi-.03,at,.07,.29,.08,.16)
        bar(w,c,hi+.13,at,.06,b-a+.56,.26,.14);bar(w,c,hi+.29,at,.11,b-a+.72,.07,.26)
        if w==2:   # over the front door a half-round panel with rays
            y=hi+.36;P_=[(.66*np.cos(v),.60*np.sin(v)) for v in np.linspace(0,pi,19)]
            for (x,yy),(x2,y2) in zip(P_[:-1],P_[1:]):B(np.hypot(x2-x,y2-yy)+.03,.09,.08,((x+x2)/2,y+(yy+y2)/2,at+.04),rz=np.arctan2(y2-yy,x2-x))
            for v in np.linspace(0,pi,9)[1:-1]:B(.46,.022,.03,(.37*np.cos(v),y+.35*np.sin(v),at+.02),rz=v)
            disc(m,'ext',0,y+.06,at+.0,.15,.04,18)
    # courses: a plinth, a band between the floors, the big entablature with its row of small blocks, flat pilasters at the corners
    def band(y,h,e):
        for w,at,l in((2,ZF,XA),(0,ZB,XA)):bar(w,0,y,at,e/2,2*l+2*e,h,e)
        for w,at in((1,-XA),(3,XA)):bar(w,(ZB+ZF)/2,y,at,e/2,ZF-ZB,h,e)
    for y,h,e in((.10,.24,.06),(U-.18,.16,.07),(U-.06,.06,.11),(RF-.02,.20,.05),(RF+.10,.05,.09),(RF+.27,.28,.04),(RF+.46,.08,.20),(EV,.07,.32),(EV+.06,.06,.38)):band(y,h,e)
    for w,at,l0,l1 in((2,ZF,-XA,XA),(0,ZB,-XA,XA),(1,-XA,ZB,ZF),(3,XA,ZB,ZF)):
        n=round((l1-l0)/.36)
        for i in range(n):
            u=l0+(l1-l0)*(i+.5)/n
            if w==2 and abs(u)<XP+.1:continue
            bar(w,u,RF+.40,at,.10,.13,.10,.17)
    for x in(-XA,XA):
        for z in(ZB,ZF):
            sx,sz=np.sign(x),np.sign(z)
            for y,h,e in((RF/2,RF-.1,0),(.30,.30,.04),(RF-.22,.10,.05),(RF-.12,.08,.09)):B(.56+e,h,.06+e,(x-sx*.25,y,z+sz*.025));B(.06+e,h,.56+e,(x+sx*.025,y,z-sz*.25))
    # shallow blind panels where the bookcases stand inside
    for z in(-4.4,4.25):
        for y0,y1 in((.55,2.75),(U+.55,U+2.4)):
            for u in(z-.55,z+.55):bar(3,u,(y0+y1)/2,XA,.018,.09,y1-y0,.036)
            for y in(y0,y1):bar(3,z,y,XA,.018,1.19,.09,.036)
    # the balustrade round the roof, an urn on every corner
    BL=[(0,0),(.055,0),(.055,.05),(.032,.09),(.028,.15),(.060,.30),(.062,.36),(.040,.46),(.028,.54),(.050,.58),(.055,.62),(0,.62)]
    def balus(p,q,y=EV+.09):
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);ry=0 if abs(p[1]-q[1])<.01 else pi/2;c=(p+q)/2;B(L,.10,.20,(c[0],y+.05,c[1]),ry=ry);B(L,.10,.22,(c[0],y+.77,c[1]),ry=ry);n=max(2,round(L/.27))
        for i in range(n):u=p+(q-p)*(i+.5)/n;t.lathe(BL,(u[0],y+.10,u[1]),7)
    def post(x,z,urn=0,y=EV+.09):
        B(.38,.86,.38,(x,y+.43,z));B(.46,.08,.46,(x,y+.88,z))
        if urn:t.lathe([(0,0),(.11,0),(.10,.03),(.04,.08),(.04,.12),(.13,.20),(.19,.34),(.20,.42),(.23,.46),(.21,.49),(.12,.52),(.05,.60),(.045,.65),(0,.69)],(x,y+.92,z),14)
    xb=XA-.06;zb,zf=ZB+.06,ZF-.06;XS=[-xb,-6.05,-XP-.35];ZS=[zb,-2.1,1.9,zf]
    for q in(-1,1):
        for a,b in zip(XS[:-1],XS[1:]):balus((q*a,zf),(q*b,zf))
        for i,x in enumerate(XS):post(q*x,zf,i!=1)
        for a,b in zip(ZS[:-1],ZS[1:]):balus((q*xb,a),(q*xb,b))
        for z in ZS[1:-1]:post(q*xb,z)
    XR=[-xb,-4.6,0,4.6,xb]
    for a,b in zip(XR[:-1],XR[1:]):balus((a,zb),(b,zb))
    for i,x in enumerate(XR):post(x,zb,i in(0,4))
    # the low dome: a drum with round-headed panels, ribs, a small lantern
    y=EV+.35;cz=-.1;t.lathe([(0,0),(1.95,0),(1.95,.30),(1.80,.34),(1.80,1.25),(1.88,1.30),(1.98,1.36),(1.98,1.46),(0,1.46)],(0,y,cz),40);DM=[(0,1.05)]+[(1.80*np.cos(v),1.05*np.sin(v)) for v in np.linspace(pi/2-.12,0,12)]
    t.lathe([(0,0),*DM[::-1][:-1],(0,1.05)],(0,y+1.46,cz),40,'slate')
    for i in range(16):v=2*pi*i/16+pi/16;B(.10,.80,.16,(1.83*np.sin(v),y+.80,cz+1.83*np.cos(v)),ry=v)
    t.lathe([(0,0),(.30,0),(.30,.08),(.22,.12),(.22,.46),(.30,.50),(.30,.56),(.20,.66),(.06,.76),(.05,.86),(.08,.92),(.05,.99),(0,1.02)],(0,y+2.46,cz),16)
    # the portico: columns with scrolls at the top, beam, frieze, gable, coffered ceiling
    yb=RF-.12
    for x in CX:
        column(m,'ext',x,ZC,.27,yb-.02,r0=.36,r1=.30);t.lathe([(0,0),(.50,0),(.50,.10),(.46,.10),(.50,.15),(.47,.20),(.41,.215),(.41,.24),(.45,.27),(.42,.30),(.37,.31),(0,.31)],(x,.0,ZC),28)
        B(.94,.10,.94,(x,yb-.05,ZC));t.lathe([(0,0),(.31,0),(.34,.05),(.40,.11),(.36,.16),(0,.16)],(x,yb-.40,ZC),28);B(.78,.13,.62,(x,yb-.17,ZC))
        for sx in(-1,1):
            for sz in(-1,1):
                disc(m,'ext',x+sx*.36,yb-.27,ZC+sz*.33-.0,.17,.06,22) if sz>0 else None
                a=np.linspace(0,4*pi,40);r=.155*(1-a/(4.6*pi));K.tube(m,'ext',np.array([(x+sx*(.36+rr*np.sin(v)),yb-.27+rr*np.cos(v),ZC+sz*.375) for v,rr in zip(a,r)]),.016,5)
            Pq,F,U_=K.lathe([(0,0),(.165,0),(.12,.33),(.165,.66),(0,.66)],18);Pq=np.array(Pq);Pq=np.stack([Pq[:,0],Pq[:,2],Pq[:,1]],1);e=np.cross(Pq[F[:,1]]-Pq[F[:,0]],Pq[F[:,2]]-Pq[F[:,0]]);m.add('ext',Pq+np.array((x+sx*.36,yb-.27,ZC-.33)),F[:,::-1],U_)
    hw=XP+.12;z1=ZP-.16
    for yy,h,e in((RF+.02,.28,0),(RF+.18,.05,.05),(RF+.31,.22,.0),(RF+.46,.08,.14),(EV,.07,.26),(EV+.06,.06,.32)):
        B(2*hw+2*e,h,.70+2*e,(0,yy,ZC));[B(.62+2*e,h,z1-ZF,(q*(hw-.31),yy,(ZF+z1)/2)) for q in(-1,1)]
    for u in np.linspace(-hw+.1,hw-.1,22):B(.13,.10,.14,(u,RF+.40,ZC+.42))
    B(2*hw-1.1,.05,ZC-ZF-.2,(0,RF+.05,(ZC+ZF)/2))
    for x in(-1.12,1.12):B(.18,.12,ZC-ZF-.3,(x,RF-.02,(ZC+ZF)/2))
    B(2*hw-1.1,.12,.18,(0,RF-.02,(ZC+ZF)/2))
    ry=EV+hw*PS;t.rake(0,hw+.26,ry+.14,PS,ZP-.10,.16,.42);t.rake(0,hw+.08,ry-.02,PS,ZP-.12,.12,.22)
    disc(m,'ext',0,EV+.62,ZP-.158,.36,.06,30,.24);disc(m,'ext',0,EV+.62,ZP-.158,.15,.05,24)
    for q in(-1,1):   # a leafy branch on either side of the round
        T=np.linspace(0,1,14);K.tube(m,'ext',np.array([(q*(.50+1.5*v),EV+.42+.16*np.sin(v*pi)-.14*v,ZP-.15) for v in T]),.022,6)
        for v in T[1:-1]:
            for s in(-1,1):B(.20,.07,.03,(q*(.50+1.5*v+.05),EV+.42+.16*np.sin(v*pi)-.14*v+s*.07,ZP-.145),rz=q*s*.7)
    for x in CX:bar(2,x,RF/2,ZF,.03,.52,RF-.3,.06);bar(2,x,.18,ZF,.05,.60,.30,.10);bar(2,x,RF-.22,ZF,.05,.62,.10,.10)
    t.lathe([(0,0),(.012,0),(.012,1.5),(0,1.5)],(0,5.15,7.2),8,'black')
    for yy,e in((4.62,.36),(5.14,.32)):B(e,.035,e,(0,yy,7.2),'black')
    for a in(-1,1):
        for b in(-1,1):B(.02,.52,.02,(a*.14,4.88,7.2+b*.14),'black')
    t.lathe([(0,0),(.035,0),(.035,.16),(0,.20)],(0,4.65,7.2),10,'white')
    # the edges of the portico, broad steps between two blocks, the terrace behind with a low balustrade
    B(2*XP+.10,.08,.34,(0,-.045,ZP-.12));[B(.34,.08,ZP-ZF,(q*(XP-.12),-.045,(ZF+ZP)/2)) for q in(-1,1)]
    t.steps(-2.6,2.6,ZP,1,3)
    for q in(-1,1):B(.62,-GY+.10,1.20,(q*2.95,GY/2+.05,ZP+.60));B(.70,.09,1.28,(q*2.95,.10,ZP+.60));t.lathe([(0,0),(.17,0),(.15,.04),(.05,.12),(.06,.18),(.22,.34),(.27,.50),(.32,.56),(.29,.58),(0,.52)],(q*2.95,.145,ZP+.60),18)
    B(8.06,.08,.30,(0,-.045,-8.48));t.steps(-1.5,1.5,-8.6,-1,3)
    for q in(-1,1):   # iron rails beside the garden steps
        x=q*1.42;B(.045,.045,1.10,(x,.62,-9.12),'black',rx=-.50);[B(.024,.92,.024,(x,.16-.155*i,-8.62-(.06+.28*i)),'black') for i in range(4)];B(.05,.98,.05,(x,-.10,-9.62),'black')
    yt=.0
    for q in(-1,1):balus((q*3.60,ZF+.12),(q*3.60,ZP-.75),yt)
    for q in(-1,1):balus((q*1.75,-8.46),(q*3.86,-8.46),yt);balus((q*3.86,-8.46),(q*3.86,ZB-.05),yt);post(q*1.75,-8.46,0,yt);post(q*3.82,-8.42,1,yt)
    # chimneys
    for x,z in((-7.9,3.3),(7.9,-.05),(-7.9,-1.2),(4.6,-4.9),(-2.72,3.4)):yr=EV+.05;B(.62,2.1,1.0,(x,yr+1.05,z));B(.74,.12,1.12,(x,yr+1.9,z));B(.70,.08,1.08,(x,yr+2.13,z));[t.lathe([(0,0),(.12,0),(.10,.32),(0,.32)],(x,yr+2.17,z+e),12,'terra') for e in(-.24,.24)]
COVE=[(0,-.24),(.014,-.24),(.014,-.20),(.032,-.185),(.032,-.135),(.080,-.085),(.080,-.05),(.125,-.05),(.125,0)]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    from greek import column
    for r,q in enumerate(RMS):
        if r in OUT or Y0[r]<-1:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];wet=q[0] in('laund','powder','bathu','mbath','kitchen');plain=q[0] in('laund','backh','lobby','dress')
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=(lambda y_:(lambda c,v,o:(c,y_+v,b+s*o) if al else (b+s*o,y_+v,c)));x=lo
            if not plain and q[0]!='lib' or q[0]=='lib':vic.mold(g((r,w),'white'),'white',COVE,lo,hi,pt(y+h))
            hs=sorted((a-.12,b_+.12,lo_) for q0,k,a,b_,lo_,t_,n in PLAN['win'] if (q0,k)==(r,w) and lo_<1.)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:
                    H_=.24 if not plain and not wet else .15;put(r,w,p-x,H_,.022,(x+p)/2,H_/2,.011);put(r,w,p-x,.035,.032,(x+p)/2,H_+.012,.016)
                    if q[0] in('hall','stair','dining'):   # a panelled dado
                        u=x
                        for a,c,l_ in [v for v in hs if v[1]>x and v[0]<p]+[(p,p,0)]:
                            if a-u>.05:
                                put(r,w,a-u,.06,.032,(u+a)/2,.92,.016);n=max(1,round((a-u)/.8))
                                for i in range(n):
                                    d=(a-u)/n;m_=u+d*(i+.5)
                                    if d>.35:[put(r,w,d-.18,.022,.014,m_,yy,.007) for yy in(.36,.80)];[put(r,w,.022,.46,.014,m_+e*(d/2-.10),.58,.007) for e in(-1,1)]
                            u=max(u,c)
                x=k
        if q[0] in('hall','stair','dining','lib','main','blue','land'):
            m=g((r,4),'white');cx,cz=(x0+x1)/2,(z0+z1)/2;P_,F,U_=K.lathe([(.0,-.05),(.05,-.05),(.10,-.030),(.16,-.045),(.24,-.045),(.28,-.022),(.36,-.030),(.42,-.030),(.45,0)],40)
            if q[0] in('stair','land'):cx=.6
            m.add('white',P_+np.array((cx,y+h,cz)),F,U_)
    # the library: a ledge and a second row of shelves above the first, columns at the ends, beams
    x0,x1,z0,z1=RMS[2][2:6];zc=(z0+z1)/2
    for x,s,w in((x0,1,1),(x1,-1,3)):
        m=g((2,w),'oak')
        for y,h,d in((2.80,.12,.56),(2.88,.05,.62),(5.68,.10,.56),(5.76,.05,.64)):vic.bx(m,'oak',d,h,z1-z0-.01,(x+s*d/2,y,zc))
    for z,s in((z0,1),(z1,-1)):
        m=g((2,0 if s>0 else 2),'white')
        for y,h,d in((3.02,.30,.10),(3.20,.06,.16),(3.62,.10,.10),(6.50,.10,.12)):vic.bx(m,'white',x1-x0-1.30,h,d,((x0+x1)/2,y,z+s*d/2))
        for x in(x0+.50+.30,x1-.80):
            column(m,'white',x,z+s*.24,.12,2.72,r0=.135,r1=.115,n=16);vic.bx(m,'white',.36,.12,.36,(x,.06,z+s*.22));vic.bx(m,'white',.34,.07,.34,(x,2.76,z+s*.22));vic.bx(m,'white',.40,.10,.40,(x,2.84,z+s*.21))
REG=dict(n='Neoclassical mansion',model='Neoclassical mansion',style='Neoclassical',look=8,after='greek',heat='rad()',tp="[('bt_wood','#7a4e30')]",ent=['porch',0,7.6,0],
 note='Builders of the late 1700s went back to the temples of Greece and Rome for their rules: tall columns, a gable over the door, and one half of the front the mirror of the other. Books were a treasure, so the finest room of a great house was often its library.',
 hs=dict(sky='sky2',yr=1790,sz='Extra large',d='Pale stone, four tall columns, a low dome and a balustrade round the roof. Inside is a library two stories high, with galleries at both ends, a winding stair and rolling ladders. Three bedrooms, a stair hall in marble, a wine cellar.'),
 lot="""n='Neoclassical mansion',D=20.2,gy=.62,dx=10.7,px=0,front=(0,9.75),drive=(-1.5,1.4),ground='lawn',yard='neocl',lab=12.6,letter='mblack',
  body=[(-8.84,8.84,-6.14,5.94)],flat=[(-3.75,3.75,5.9,8.6),(-4.0,4.0,-8.6,-6.1)],step=[(-2.6,2.6,8.55,9.5,-.02,-.62),(-1.5,1.5,-9.5,-8.55,-.62,-.02)],
  low=[(-3.3,-2.6,8.6,9.8,-.62,1.),(2.6,3.3,8.6,9.8,-.62,1.),(-4.0,-1.55,-8.6,-8.32,0,1.),(1.55,4.0,-8.6,-8.32,0,1.),(-4.0,-3.7,-8.6,-6.1,0,1.),(3.7,4.0,-8.6,-6.1,0,1.)]+[(x-.40,x+.40,7.68,8.48,0,6.) for x in(-3.22,-1.12,1.12,3.22)],
  path=[(0,9.3),(0,7.2)],back=[(0,-10.1),(0,-8.2),(0,-6.4)],wstep=[(-2.7,2.7,8.5,9.65),(-1.6,1.6,-9.65,-8.5)],edge=[(-8.86,8.86,-6.16,5.96),(-3.8,3.8,5.9,8.65),(-4.05,4.05,-8.65,-6.1)],
  lamps=[(0,7.2,4.9,.9),(0,-6.4,2.6,.6)],park=[('car_sedan',10.7,.6,'#2f3a4a',pi*0,.0)],court=(-6.6,6.6,-14.9,-9.7)""",
 yard="('potcl',-3.2,6.4,0),('potcl',3.2,6.4,0),('bistro',-2.5,-7.2,0),('foch',-3.2,-7.2,-P/2),('foch',-1.8,-7.2,P/2)")
