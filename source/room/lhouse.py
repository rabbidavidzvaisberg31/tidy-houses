"""A lighthouse keeper's house of 1874: a white clapboard house with a long porch, joined to a square brick light tower: a watch room, an iron gallery and a glass lantern room on top. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from vien import disc
OAK=(.50,.38,.25);TIL=(.62,.62,.60);STO=(.52,.51,.48);G=0;EXT=17;WOOD='white';GY=-.60
U,T2,T3,T4=2.9,5.75,8.6,11.4
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=2.75:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C_,D_=-6.2,3.12,-4.4,3.9;TX0,TX1,TZ0,TZ1=3.30,7.40,-.30,4.50;LX0,LX1,LZ0,LZ1=3.95,6.75,.50,3.70
_st=lambda a,b,n=16:dict(a=a,b=b,x0=6.40,x1=7.40,z0=.55,z1=3.90,ax=1,s=-1,n=n,well=[6.40,7.40,.55,3.55],rail=1,flip=1,frame='black',mt='oak')
PLAN=dict(H=2.75,tx=.09,u0=.73,hdri='lakeside',style='lhouse',ground=1,gy=GY,lot=[.6,-.3,14.6,11.6],path=[-2.26,0,9.6],foot=[.6,-.2,14.0,9.4],rooms=[
 R('foot','Foot of the tower',TX0,TX1,TZ0,TZ1,STO,-.5),R('entry','Entry',-3.0,-1.52,-.30,D_,OAK,.2),R('parlor','Parlor',-1.40,B_,-.30,D_,OAK,.5),R('office','Keeper’s office',A,-3.12,-.30,D_,OAK,.4),
 R('kitchen','Kitchen',-1.40,B_,C_,-.42,OAK,-.4),R('bath','Washroom and laundry',-3.90,-1.52,C_,-.42,TIL,.3),R('mech','Boiler room',A,-4.02,C_,-.42,STO,.3),
 R('land','Tower landing',TX0,TX1,TZ0,TZ1,OAK,-.5,U,2.7),R('hallu','Upstairs hall',A,B_,-.50,.78,OAK,pi/2-.2,U,2.6),R('main','Main bedroom',-1.40,B_,C_,-.62,OAK,-.45,U,2.6),R('closet','Closet',-3.0,-1.52,C_,-.62,OAK,.2,U,2.6),R('bathu','Upstairs bathroom',A,-3.12,C_,-.62,TIL,.4,U,2.6),
 R('bunk','Bunk room',-1.40,B_,.90,D_,OAK,-.5,U,2.6),R('work','Model boat workroom',A,-1.52,.90,D_,OAK,.5,U,2.6),
 R('study','Chart room',TX0,TX1,TZ0,TZ1,OAK,.5,T2,2.7),R('watch','Watch room',TX0,TX1,TZ0,TZ1,OAK,.5,T3,2.65),R('lamp','Lantern room',LX0,LX1,LZ0,LZ1,STO,-.5,T4,2.5),
 R('porch','Front porch',A,3.02,4.04,5.75,OAK,.3,G,2.6),R('gallery','Gallery',3.10,7.60,3.84,5.05,STO,.3,T4,2.6),R('stoop','Back deck',-1.0,2.6,-6.4,-4.54,OAK,pi-.3,G,2.6)],
 win=[(0,2,4.85,5.65,.95,2.35,1),(0,0,4.35,5.15,.95,2.35,1),(2,2,-.55,.35,.70,2.25,1),(2,2,1.35,2.25,.70,2.25,1),(3,2,-5.15,-4.25,.70,2.25,1),(3,1,1.35,2.25,.70,2.25,1),(4,0,-.85,.35,1.12,2.2,2),(4,3,-3.3,-2.4,1.12,2.2,1),(5,0,-3.1,-2.35,1.3,2.2,1),(6,1,-2.9,-2.15,1.4,2.2,1),
  (7,2,4.85,5.65,.95,2.35,1),(7,0,4.35,5.15,.95,2.35,1),(8,1,-.25,.55,.70,2.15,1),(9,0,-.75,.15,.70,2.15,1),(9,0,1.45,2.35,.70,2.15,1),(9,3,-3.3,-2.4,.70,2.15,1),(11,0,-5.1,-4.3,1.05,2.15,1),(11,1,-3.0,-2.2,1.05,2.15,1),(12,2,-.55,.35,.70,2.15,1),(12,2,1.35,2.25,.70,2.15,1),(13,2,-5.15,-4.25,.70,2.15,1),(13,2,-2.71,-1.81,.70,2.15,1),(13,1,1.95,2.85,.70,2.15,1),
  (14,2,4.85,5.65,.95,2.35,1),(14,0,4.35,5.15,.95,2.35,1),(14,1,2.65,3.45,1.10,2.35,1),(15,2,4.10,4.90,.95,2.25,1),(15,2,5.60,6.40,.95,2.25,1),(15,0,4.35,5.15,.95,2.25,1),(15,1,1.70,2.50,.95,2.25,1),(15,3,1.70,2.50,.95,2.25,1),
  (16,0,4.12,6.58,.72,2.20,4),(16,1,.67,3.53,.72,2.20,4),(16,3,.67,3.53,.72,2.20,4),(16,2,4.12,5.35,.72,2.20,2)],
 doors=[(0,2,1.10,2.00,2.1),(1,2,1.50,2.90,2.2),(1,3,.55,1.45,2.1),(1,5,-2.70,-1.85,2.08),(2,4,.15,1.65,2.2),(3,6,-5.55,-4.70,2.08),(1,17,-2.72,-1.80,2.2),(4,19,1.15,2.05,2.15),
  (7,8,-.16,.66,2.05),(8,9,.30,1.15,2.05),(8,10,-2.70,-1.85,2.05),(8,11,-4.65,-3.80,2.05),(8,12,.30,1.15,2.05),(8,13,-4.10,-3.25,2.05),(9,10,-2.70,-1.85,2.05),(16,18,5.55,6.45,2.12)],
 out={17:(5,),18:(5,),19:(5,)},bare=[],sky=[],stairs=[_st(0,7),_st(7,14),_st(14,15),dict(a=15,b=16,x0=3.95,x1=4.80,z0=1.05,z1=3.45,ax=1,s=-1,n=14,well=[3.95,4.80,1.05,3.20],rail=1,frame='black',mt='oak')])
X0,X1,ZB,ZF=-6.34,3.26,-4.54,4.04;XT0,XT1,ZT0,ZT1=3.16,7.54,-.44,4.64;QX0,QX1,QZ0,QZ1=3.81,6.89,.36,3.84;EV=5.62;SL=.62;OV=.40;TT=11.28;LT=13.98;CZ=(ZB+ZF)/2;RY=EV+(ZF-ZB)/2*SL
PZ=5.98;PY0,PY1=3.30,2.74   # the porch roof: outer edge, height at the house, height at the edge
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((2,X0,X1,ZF),(0,X0,X1,ZB),(1,ZB,ZF,X0),(3,ZB,ZT0,X1)):W(w,3,a,b,GY,-.10,at);W(w,0,a,b,-.10,EV,at)
    hw=(ZF-ZB)/2;W(1,0,ZB,ZF,EV,RY,X0,[(0,RY-EV),(2*hw,RY-EV),(hw,0)]);h=hw+ZT0-CZ
    e=ZT0-ZB;W(3,0,ZB,ZT0,EV,RY,X1,[(0,RY-EV),(e,RY-EV),(e,max(0,(hw-e)*SL)),(e,max(0,(hw-e)*SL))][:3] if e<hw else [(0,RY-EV),(e,RY-EV),(e,(e-hw)*SL),(hw,0)])
    n=np.hypot(1,SL);g=hw+OV
    for q in(1,-1):s.slope((X0-OV,RY,CZ),(1,0,0),XT0+.03-X0+OV,(0,-g*SL,q*g),g*n,(0,1,q*SL))
    c=max(0,CZ-ZT0);s.slope((XT0+.03,RY-c*SL,CZ-c),(1,0,0),X1+OV-.10-XT0-.03,(0,-(g-c)*SL,-(g-c)),(g-c)*n,(0,1,-SL))
    # the tower, then the lantern standing on its deck
    for w,a,b,at in((2,X1,XT1,ZT1),(3,ZT0,ZT1,XT1),(0,X1,XT1,ZT0),(1,ZF,ZT1,XT0)):W(w,3,a,b,GY,.42,at)
    W(2,1,XT0,XT1,.42 if 0 else .42,TT,ZT1);W(3,1,ZT0,ZT1,.42,TT,XT1);W(0,1,X1,XT1,.42,EV+.4,ZT0);W(0,1,XT0,XT1,EV+.4,TT,ZT0);W(1,1,ZF,ZT1,.42,EV-.2,XT0);W(1,1,ZT0,ZT1,EV-.2,TT,XT0);W(2,3,XT0,X1,GY,.42,ZT1)
    s.slope((XT0-.40,TT+.07,ZT0-.40),(1,0,0),XT1-XT0+.80,(0,0,1),ZT1-ZT0+.80,(0,1,0))
    for w,a,b,at in((2,QX0,QX1,QZ1),(0,QX0,QX1,QZ0),(1,QZ0,QZ1,QX0),(3,QZ0,QZ1,QX1)):W(w,1,a,b,TT,LT,at)
    s.hip(QX0-.28,QX1+.28,QZ0-.28,QZ1+.28,LT+.02,.72)
    s.slope((X0-.18,PY0,ZF),(1,0,0),XT0-X0+.18,(0,PY1-PY0,PZ-ZF),np.hypot(PY1-PY0,PZ-ZF),(0,PZ-ZF,PY0-PY1))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;ST='ext';BL='black'
    def bolt(cx,cz,x0,x1,z0,z1,y,h,step=.30,r='rail'):pass
    def irail(x0,x1,z0,z1,y,sides=(0,1,2,3),h=1.02):   # an iron railing: posts with a small ball, three rails
        for w,a,b,at in((0,x0,x1,z0),(1,z0,z1,x0),(2,x0,x1,z1),(3,z0,z1,x1)):
            if w not in sides:continue
            for k,th in((.10,.022),(.55,.022),(h,.040)):bar(w,(a+b)/2,y+k,at,0,b-a+.03,th,th,BL)
            n=max(2,round((b-a)/.95))
            for i in range(n+1):p=t.pt(w,a+(b-a)*i/n,y,at,0);B(.036,h,.036,(p[0],y+h/2,p[2]),BL);t.lathe([(0,0),(.034,.02),(.040,.045),(.025,.075),(0,.085)],(p[0],y+h+.01,p[2]),8,BL)
            m=max(2,round((b-a)/.135))
            for i in range(1,m):p=t.pt(w,a+(b-a)*i/m,y,at,0);B(.013,h-.10,.013,(p[0],y+.10+(h-.10)/2,p[2]),BL)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;H=hi-lo;t.sash(glass,w,a,b,lo,hi,at);tow=(at in(ZT0,ZT1,XT1,XT0) and (c>X1 or w in(1,3))) and lo<TT
        if lo>TT:   # the lantern: iron bars in a net of tall panes
            n=round(W/.62)
            for i in range(1,n):bar(w,a+W*i/n,m,at,-.06,.035,H,.05,BL)
            bar(w,c,m+.02,at,-.06,W,.030,.05,BL);[bar(w,c,q,at,.012,W+.10,.07,.05,BL) for q in(lo-.035,hi+.035)];[bar(w,q,m,at,.012,.07,H+.14,.05,BL) for q in(a-.035,b+.035)];continue
        if tow:   # deep openings in the brick: a stone sill and a round-headed hood
            bar(w,c,lo-.06,at,.05,W+.26,.12,.16,ST);bar(w,c,m,at,-.07,W,.045,.05);bar(w,c,(m+hi)/2,at,-.07,.028,H/2,.04);n=9;r=W/2+.10
            for i in range(n):
                f=(i+.5)/n*pi;x,y=-r*np.cos(f),.26*np.sin(f);d=np.arctan2(.26*np.cos(f),r*np.sin(f));bar(w,c+x,hi+.03+y,at,.03,r*pi/n*(.55+.62*np.sin(f)),.13,.07,ST) if w in(1,3) else B(r*pi/n*(.55+.62*np.sin(f)),.13,.07,(c+x,hi+.03+y,at+(.03 if w==2 else -.03)),ST,rz=d)
            for q in(a-.055,b+.055):bar(w,q,m,at,.018,.11,H,.045,ST)
            continue
        for q in(a-.06,b+.06):bar(w,q,m,at,.018,.12,H+.06,.045)
        bar(w,c,hi+.09,at,.022,W+.32,.16,.055);bar(w,c,hi+.185,at,.06,W+.42,.035,.13);bar(w,c,lo-.045,at,.045,W+.30,.06,.13)
        bar(w,c,m,at,-.065,W,.045,.05);W<1 and bar(w,c,m,at,-.068,.024,H,.035)
        if W<1 and H>1.2:   # louvered shutters
            for e in(-1,1):
                q=c+e*(W/2+.12+.20);bar(w,q,m,at,.020,.38,H+.02,.030,BL);[bar(w,q,lo+.10+k,at,.038,.28,.020,.012,BL) for k in np.arange(0,H-.16,.075)];[bar(w,q+u*.165,m,at,.040,.045,H+.02,.014,BL) for u in(-1,1)];[bar(w,q,y,at,.040,.36,.055,.014,BL) for y in(lo+.025,m,hi-.025)]
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2
        if lo>TT:[bar(w,q,(lo+hi)/2,at,.012,.08,hi-lo+.06,.05,BL) for q in(a-.04,b+.04)];bar(w,c,hi+.045,at,.012,b-a+.16,.09,.05,BL);bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17,BL);continue
        for x in(a-.07,b+.07):bar(w,x,(lo+hi)/2,at,.022,.14,hi-lo+.03,.055)
        bar(w,c,hi+.11,at,.026,b-a+.40,.20,.065);bar(w,c,hi+.225,at,.07,b-a+.52,.04,.16);bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17)
    # house: corner boards, a wide board under the eaves, sloping boards on the gables, a round window with a star of bars high on the left
    for x,z,sx,sz in((X0,ZB,-1,-1),(X0,ZF,-1,1),(X1,ZB,1,-1)):B(.16,EV+.08,.03,(x-sx*.07,(EV-.08)/2,z+sz*.016));B(.03,EV+.08,.16,(x+sx*.016,(EV-.08)/2,z-sz*.07))
    for w,a,b,at in((2,X0,X1,ZF),(0,X0,X1,ZB)):bar(w,(a+b)/2,EV-.10,at,.02,b-a,.24,.04);bar(w,(a+b)/2,EV-.235,at,.04,b-a+.04,.04,.09)
    for w,a,b,at in((2,X0,X1,ZF),(0,X0,X1,ZB),(1,ZB,ZF,X0),(3,ZB,ZT0,X1)):bar(w,(a+b)/2,-.055,at,.03,b-a+.05,.12,.06)
    t.rakex(CZ,(ZF-ZB)/2+OV,RY-.03,SL,X0-OV+.03);hw=(ZF-ZB)/2
    q_=(ZT0+ZB)/2;a=np.arctan(SL);L_=np.hypot(1,SL)*(ZT0-ZB+OV) ;zc=(ZT0+ZB-OV)/2;B(.05,.22,L_ if ZT0<CZ else L_,(X1+OV-.14,RY-.03-abs(zc-CZ)*SL-.09,zc),rx=-a if zc<CZ else a)
    y=RY-1.25
    for k in range(20):
        f=k*pi/10;B(.05,.11,.17,(X0-.02,y+.38*np.cos(f),CZ+.38*np.sin(f)),rx=f)
    B(.012,.70,.70,(X0-.006,y,CZ),'black',rx=pi/4) if 0 else None
    P,F,U_=K.lathe([(0,0),(.36,0),(.36,.012),(0,.012)],24);t.g(EXT,BL).add(BL,np.stack([X0-.004-P[:,1],y+P[:,0],CZ+P[:,2]],1),F,U_);[B(.03,.70,.026,(X0-.025,y,CZ),rx=k*pi/4) for k in range(4)]
    B(XT0-X0+OV-.02,.05,.20,((XT0+X0-OV)/2,RY+.03,CZ),BL)
    for x,z in((-2.0,CZ+.0),(2.35,CZ-.9)):   # chimneys of red brick with a corbeled top
        y0=RY-abs(z-CZ)*SL-.35;h=1.55;B(.62,h,.50,(x,y0+h/2,z),'brickt');[B(.62+.08*k,.085,.50+.08*k,(x,y0+h-.24+.085*k,z),'brickt') for k in(1,2)];B(.56,.05,.44,(x,y0+h+.02,z),ST);t.lathe([(0,0),(.10,0),(.085,.26),(.105,.28),(.10,.32),(0,.32)],(x,y0+h+.03,z),10,'mterra')
    # porch: square posts with brackets, a rail of square balusters, steps
    zp=5.62;xs=[-6.10,-4.45,-2.96,-1.56,.10,1.55,2.94];B(3.02-X0+.10,.14,1.76,((X0+3.06)/2-.02,-.075,4.94));B(3.02-X0+.16,.16,.05,((X0+3.06)/2-.02,-.10,5.82));t.skirt(X0-.02,-2.96,True,5.80,1);t.skirt(-1.56,3.06,True,5.80,1);t.skirt(4.06,5.80,False,X0-.04,-1);t.skirt(4.66,5.80,False,3.08,1)
    B(XT0-X0+.02,.20,.12,((XT0+X0)/2,2.62,zp));B(.12,.20,1.62,(-6.10,2.62,4.86));B(XT0-X0+.24,.13,.05,((XT0+X0)/2-.06,2.72,PZ-.03));B(XT0-X0+.10,.03,1.90,((XT0+X0)/2,2.735,4.95))
    for x in xs:
        B(.12,2.55,.12,(x,1.27,zp));B(.18,.20,.18,(x,.10,zp));B(.17,.05,.17,(x,2.42,zp));B(.16,.04,.16,(x,.96,zp))
        for s in(-1,1):
            if (x,s) in((xs[0],-1),(xs[-1],1)):continue
            for k in range(4):f=(k+.5)/4;B(.105,.035,.045,(x+s*(.06+.30*(1-np.cos(f*pi/2))),2.24+.27*np.sin(f*pi/2),zp),rz=s*(pi/2-f*pi/2*1.0))
    for a_,b_ in zip(xs,xs[1:]):
        if a_==-2.96:continue
        L=b_-a_-.12;c=(a_+b_)/2;[B(L,h,d,(c,y,zp)) for y,h,d in((.86,.05,.09),(.80,.04,.05),(.12,.045,.06))];n=round(L/.115);[B(.032,.66,.032,(a_+.06+L*(i+.5)/n,.46,zp)) for i in range(n)]
    c=4.86;L=1.40;[B(d,h,L,(-6.10,y,c)) for y,h,d in((.86,.05,.09),(.80,.04,.05),(.12,.045,.06))];n=round(L/.115);[B(.032,.66,.032,(-6.10,.46,c-L/2+L*(i+.5)/n)) for i in range(n)]
    t.steps(-2.90,-1.62,5.84,1,3)
    for x in(-2.94,-1.58):B(.10,1.0,.10,(x,GY+.48,6.70));B(.14,.05,.14,(x,GY+1.0,6.70));L=np.hypot(1.04,.46);B(.06,.05,L,(x,.63,6.18),rx=np.arctan2(.46,1.04))
    # tower: stone courses, stepped corners, a heavy cornice of brackets that carries the gallery
    for y,h,o in((.42,.12,.05),(U-.10,.14,.035),(T2-.12,.14,.035),(T3-.12,.14,.035),(TT-.86,.12,.05)):
        for w,a,b,at in((2,XT0,XT1,ZT1),(3,ZT0,ZT1,XT1),(0,XT0 if y>EV+.4 else X1,XT1,ZT0),(1,ZT0 if y>EV+1.9 else ZF,ZT1,XT0)):bar(w,(a+b)/2,y,at,o/2-.01,b-a+2*o,h,o+.02,ST)
    for x,z,sx,sz in((XT1,ZT1,1,1),(XT1,ZT0,1,-1),(XT0,ZT1,-1,1),(XT0,ZT0,-1,-1)):
        for i,y in enumerate(np.arange(.50,TT-1.0,.40)):
            if sx<0 and (sz<0 and y<RY-.3):continue
            u,v=(.46,.30) if i%2 else (.30,.46);B(u,.37,.035,(x-sx*(u/2-.012),y+.19,z+sz*.010),ST);B(.035,.37,v,(x+sx*.010,y+.19,z-sz*(v/2-.012)),ST)
    dx0,dx1,dz0,dz1=XT0-.42,XT1+.42,ZT0-.42,ZT1+.42
    for w,a,b,at in((2,XT0,XT1,ZT1),(3,ZT0,ZT1,XT1),(0,XT0,XT1,ZT0),(1,ZT0,ZT1,XT0)):
        for x in np.linspace(a+.16,b-.16,8):
            for k in range(5):f=(k+.5)/5;bar(w,x,TT-.74+.13*k,at,.02+.17*f**1.5,.13,.132,.06+.34*f**1.5,ST)
        bar(w,(a+b)/2,TT-.13,at,.12,b-a+.30,.10,.30,ST)
    B(dx1-dx0,.06,dz1-dz0,((dx0+dx1)/2,TT+.02,(dz0+dz1)/2),BL);[bar(w,(a+b)/2,TT-.03,at,.0,b-a+.06,.10,.05,BL) for w,a,b,at in((2,dx0,dx1,dz1),(3,dz0,dz1,dx1),(0,dx0,dx1,dz0),(1,dz0,dz1,dx0))]
    for a_,b_,c_,d_ in((dx0,dx1,dz0,QZ0),(dx0,QX0,QZ0,QZ1),(QX1,dx1,QZ0,QZ1),(dx0,dx1,QZ1,3.86)):B(b_-a_,.075,d_-c_,((a_+b_)/2,TT+.045,(c_+d_)/2),BL)
    B(.38,.075,dz1-3.84,(dx0+.19,TT+.045,(3.84+dz1)/2),BL);B(dx1-7.60,.075,dz1-3.84,((dx1+7.60)/2,TT+.045,(3.84+dz1)/2),BL)
    irail(dx0+.06,dx1-.06,dz0+.06,dz1-.06,T4)
    # lantern: iron corner posts, a gutter, a ball on the roof and a lightning rod
    for x in(QX0,QX1):
        for z in(QZ0,QZ1):B(.13,LT-TT,.13,(x,(LT+TT)/2,z),BL)
    for w,a,b,at in((2,QX0,QX1,QZ1),(3,QZ0,QZ1,QX1),(0,QX0,QX1,QZ0),(1,QZ0,QZ1,QX0)):bar(w,(a+b)/2,LT-.09,at,.03,b-a+.10,.20,.10,BL);bar(w,(a+b)/2,LT+.03,at,.24,b-a+.62,.07,.12,BL);[bar(w,x,T4+.34,at,.010,.03,.60,.03,BL) for x in np.linspace(a+.3,b-.3,7) if not(w==2 and 5.45<x<6.55)]
    cx,cz=(QX0+QX1)/2,(QZ0+QZ1)/2;yt=LT+.02+(QX1-QX0+.56)/2*.72
    t.lathe([(0,-.30),(.34,-.30),(.30,-.10),(.16,.02),(.14,.10),(.24,.20),(.30,.36),(.24,.52),(.10,.60),(.05,.68),(.02,.74),(.016,1.9),(0,1.92)],(cx,yt,cz),18,BL)
    # back deck, rail and steps; lanterns beside the doors
    B(3.72,.14,1.80,(.80,-.075,-5.54));t.skirt(-1.06,.55 if 0 else 2.66,True,-6.40,-1);t.skirt(-6.40,-4.56,False,-1.04,-1);t.skirt(-6.40,-4.56,False,2.64,1);t.steps(1.0,2.2,-6.44,-1,3)
    for x in(-.98,.92,2.28,2.58):B(.10,1.0,.10,(x,.46,-6.34));B(.14,.04,.14,(x,.98,-6.34))
    for a_,b_ in((-.98,.92),):
        L=b_-a_-.10;c=(a_+b_)/2;[B(L,h,d,(c,y,-6.34)) for y,h,d in((.88,.05,.09),(.12,.045,.06))];n=round(L/.115);[B(.032,.72,.032,(a_+.05+L*(i+.5)/n,.50,-6.34)) for i in range(n)]
    for x in(-.98,2.58):[B(d,h,1.66,(x,y,-5.46)) for y,h,d in((.88,.05,.09),(.12,.045,.06))];[B(.032,.72,.032,(x,.50,-6.24+1.6*(i+.5)/14)) for i in range(14)]
    for x,y,z,q in((-2.98,2.05,ZF,1),(-1.54,2.05,ZF,1),(.92,2.05,ZB,-1)):
        if q>0:x+=(-.10 if x<-2 else .10)
        B(.05,.05,.20,(x,y+.42,z+q*.10),BL);t.lathe([(0,0),(.06,.0),(.075,.03),(.075,.05),(.055,.06)],(x,y,z+q*.19),8,BL);t.lathe([(0,.06),(.052,.06),(.052,.27),(0,.27)],(x,y,z+q*.19),8,'lampg');t.lathe([(0,.27),(.075,.27),(.04,.35),(.02,.42),(0,.44)],(x,y,z+q*.19),8,BL);[B(.008,.22,.008,(x+.058*np.cos(k*pi/2),y+.165,z+q*.19+.058*np.sin(k*pi/2)),BL) for k in range(4)]
def inside(put,g,RMS,OUT,Y0,HH,cuts):   # painted boards to waist height, a plain cap; iron bars round the lantern
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];boards=n in('entry','parlor','foot','land','hallu','bunk','study','watch','bath','bathu','kitchen','office');wn='white'
        if n=='lamp':continue
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),wn);x=lo;cc=sorted(cuts.get((r,w),[]))
            low=[(a_,b_) for r_,w_,a_,b_,l_,h_,_ in PLAN['win'] if (r_,w_)==(r,w) and l_<1.05]
            for p,k in cc+[(hi,hi)]:
                if p-x>.02:
                    c=(x+p)/2;l=p-x;vic.bx(m,wn,l,.15,.020,pt(c,.075,.010),ry=ry);vic.bx(m,wn,l,.022,.028,pt(c,.158,.014),ry=ry)
                    if boards:
                        seg=[(x,p)]
                        for a_,b_ in low:seg=[(u,v) for s0,s1 in seg for u,v in((s0,min(s1,a_-.13)),(max(s0,b_+.13),s1)) if v-u>.03]
                        for u,v in seg:
                            vic.bx(m,wn,v-u,.045,.045,pt((u+v)/2,1.02,.022),ry=ry);vic.bx(m,wn,v-u,.06,.022,pt((u+v)/2,.965,.011),ry=ry);k_=max(1,round((v-u)/.13))
                            for i in range(1,k_):vic.bx(m,wn,.012,.78,.010,pt(u+(v-u)*i/k_,.555,.005),ry=ry)
                x=k
            vic.bx(m,wn,hi-lo,.07,.035,pt((lo+hi)/2,h-.035,.017),ry=ry)
