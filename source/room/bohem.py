"""A palace on a castle hill in Bohemia: a pale baroque front with white bands and a stone gateway, steep red tile roofs, a dark stone gate tower with a tall slate spire and four small ones, and a library under a vault of looping ribs. Our own design; it copies no building."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from vien import disc
import spiral
OAK=(.44,.31,.19);STO=(.56,.51,.44);TIL=(.64,.60,.54);G=0;EXT=23;WOOD='walnut';U=3.65;H1,H2,HL=3.3,2.9,6.65;GY=-.60
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-8.7,8.7,-6.0,5.0;P=2.2;Q=2.32;TX,TZ,TF=-5.1,3.0,6.6;SX,SZ=-7.80,5.70
HW=[(-1.85,-1.2),(1.2,1.85)];FW=[(3.35,4.35),(6.6,7.6)];LW=[(-2.45,-1.45),(.25,1.25)]
_s=lambda a,b,k=1:spiral.plan(a,b,SX,SZ,.80,30,s=1,n=18 if k else 18,frame='black',mt='oak',hr='brass')
PLAN=dict(H=H1,tx=.10,u0=.73,hdri='je_gray_park',style='bohem',midrail=False,rail='oak',ground=1,gy=GY,lot=[0,0,11.2,10.4],path=[0,0,9.2],foot=[0,.2,9.0,7.4],rooms=[
 R('hall','Entrance hall',-P,P,.4,D,STO,0),R('stair','Stair hall',-P,P,C,.28,STO,0),R('lib','Vaulted library',Q,B_,-3.28,2.0,OAK,-.6,G,HL),R('alc','Reading room',Q,B_,C,-3.4,OAK,-.5),R('dining','Dining room',Q,B_,2.12,D,OAK,-.5),
 R('salon','Drawing room',A,-Q,-1.9,2.88,OAK,.6),R('curio','Cabinet of curiosities',A,TX,TZ,TF,STO,.5),R('powder','Washroom',-4.98,-Q,TZ,D,TIL,.3),R('kitchen','Kitchen',A,-4.6,C,-2.02,TIL,.5),R('laund','Laundry and pantry',-4.48,-Q,C,-2.02,TIL,.3),
 R('land','Upstairs hall',-P,P,C,.28,OAK,pi,U,H2),R('music','Music room',-P,P,.4,D,OAK,.3,U,H2),R('gal','Library gallery',Q,B_,C,-3.4,OAK,-.5,U,H2),R('guest','Garden bedroom',Q,B_,2.12,D,OAK,-.5,U,H2),R('vest','Small hall',-4.08,-Q,-1.9,.28,OAK,.4,U,H2),
 R('main','Main bedroom',A,-4.2,-1.9,2.88,OAK,.6,U,H2),R('dress','Dressing room',-4.08,-Q,.4,2.88,OAK,.4,U,H2),R('mbath','Main bathroom',-4.98,-Q,TZ,D,TIL,.3,U,H2),R('two','Corner bedroom',A,-4.6,C,-2.02,OAK,.5,U,H2),R('lobby','Back lobby',-4.48,-Q,C,-4.4,OAK,.4,U,H2),R('bathu','Shared bathroom',-4.48,-Q,-4.28,-2.02,TIL,.4,U,H2),
 R('tstudy','Tower study',A,TX,TZ,TF,OAK,.5,U,H2+.6),R('top','Stargazer’s room',A,TX,TZ,TF,OAK,.5,2*U,2.7),
 R('porch','Front steps',-P,P,D+.14,6.9,STO,.1,G,3.0),R('terr','Garden terrace',-4.0,4.0,-8.4,C-.14,STO,pi,G,3.0),R('balc','Balcony',-1.7,1.7,D+.14,6.30,STO,.1,U,2.8)],
 win=[(0,2,*q,.5,2.6,1) for q in HW]+[(4,2,*q,.5,2.7,1) for q in FW]+[(4,3,3.05,4.05,.5,2.7,1),(2,3,*LW[0],.5,2.6,1),(2,3,*LW[1],.5,2.6,1),(2,3,-2.45,-1.45,3.98,5.1,1),(2,3,.25,1.25,3.98,5.1,1),(3,3,-5.2,-4.2,.5,2.7,1),(3,0,3.9,4.9,.5,2.7,1),(3,0,6.2,7.2,.5,2.7,1),
  (5,1,-1.3,-.3,.5,2.7,1),(5,1,1.1,2.1,.5,2.7,1),(6,2,-7.35,-6.35,.7,2.6,1),(6,1,3.4,4.3,.7,2.6,1),(6,3,5.35,6.25,.7,2.6,1),(7,2,-4.0,-3.3,1.3,2.5,1),(8,0,-8.1,-7.2,1.12,2.6,1),(8,1,-4.6,-3.6,1.12,2.6,1),(9,0,-3.8,-3.0,1.3,2.6,1),(1,0,1.15,1.8,.5,2.5,1),
  (11,2,*HW[0],.5,2.35,1),(11,2,*HW[1],.5,2.35,1),(13,2,*FW[0],.5,2.35,1),(13,2,*FW[1],.5,2.35,1),(13,3,3.05,4.05,.5,2.35,1),(12,3,-5.2,-4.2,.5,2.35,1),(12,0,3.9,4.9,.5,2.35,1),(12,0,6.2,7.2,.5,2.35,1),(15,1,-1.3,-.3,.5,2.35,1),(15,1,1.1,2.1,.5,2.35,1),(17,2,-4.1,-3.2,.95,2.35,1),
  (18,0,-8.1,-7.2,.5,2.35,1),(18,0,-6.2,-5.3,.5,2.35,1),(18,1,-4.6,-3.6,.5,2.35,1),(19,0,-3.8,-3.0,.5,2.35,1),(10,0,-.6,.6,.5,2.35,1),(21,2,-7.35,-6.35,.6,2.6,1),(21,1,3.4,4.3,.6,2.6,1),(21,3,5.35,6.25,.6,2.6,1),(22,2,-7.35,-6.35,.55,2.3,1),(22,1,3.4,4.3,.55,2.3,1),(22,3,5.35,6.25,.55,2.3,1)],
 doors=[(0,1,-1.0,1.4,2.7),(0,23,-.70,.70,2.55),(0,5,1.0,2.4,2.5),(0,7,3.6,4.4,2.15),(0,4,3.0,4.2,2.45),(1,2,-2.4,-1.0,2.5),(1,24,-.6,.6,2.45),(1,9,-5.92,-5.07,2.15),(2,3,3.2,7.8,2.72),(2,4,4.8,6.4,2.5),(5,6,-6.6,-5.5,2.3),(5,8,-6.6,-5.5,2.3),(8,9,-3.4,-2.5,2.15),
  (10,11,.6,1.5,2.3),(10,14,-.76,.14,2.2),(10,19,-5.92,-5.07,2.2),(10,12,-4.7,-3.8,2.3),(11,13,3.0,3.9,2.3),(11,25,-.6,.6,2.4),(14,15,-1.5,-.6,2.2),(15,16,1.3,2.1,2.15),(16,17,-3.6,-2.8,2.15),(18,19,-5.7,-4.8,2.2),(19,20,-3.9,-3.1,2.15),(15,21,-6.6,-5.75,2.15)],
 over=[(12,2,3.4,7.6,U,6.2)],
 out={23:(5,),24:(5,),25:(5,)},bare=[],sky=[],stairs=[dict(a=1,b=10,x0=-P,x1=-1.05,z0=-4.9,z1=-.52,ax=1,s=-1,n=20,well=[-P,-1.05,-4.9,-.9],main=1,cap=3.26),_s(6,21),_s(21,22)])
import base as Bs
Bs.cellar(PLAN,[('base','Cellar',-P,P,-6.0,2.6,Bs.ST,.4,'raw'),('mech','Boiler room',A,-Q,-4.4,.8,Bs.CO,.6,'raw'),('wine','Vaulted wine cellar',Q,B_,-5.6,-1.0,Bs.ST,-.5,'vault')],[(0,1,-.7,.2,2.05),(0,2,-3.6,-2.7,2.05)],Bs.below(1,-P,-1.05,-4.9))
XA=8.84;ZB,ZF=-6.14,5.14;TL,TR,TB,TQ=-8.84,-4.96,2.86,6.74;EV=U+H2+.40;SL=.82;RE=EV-.02;TT=13.0;BZ=6.30
VS,VR=5.62,.90   # where the library's vault springs, and how high it rises
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at,m in((2,TR,XA,ZF,0),(0,-XA,XA,ZB,0),(1,ZB,TB,-XA,0),(3,ZB,ZF,XA,0),(2,TL,TR,TQ,1),(1,TB,TQ,TL,1),(3,ZF,TQ,TR,1)):
        W(w,3,a,b,GY,-.02,at);W(w,m,a,b,-.02,EV if m==0 else TT,at)
    W(3,1,TB,ZF,EV-.3,TT,TR);W(0,1,TL,TR,EV-.3,TT,TB)
    s.hip(-XA-.34,XA+.34,ZB-.34,ZF+.34,RE,SL)
    # the front and the west side again, cut out where the tower stands
    del PL[-1];del PL[-3];x0,z0=-XA-.34,ZB-.34;X,Z=2*XA+.68,ZF-ZB+.68;h=Z/2;d=h*np.hypot(1,SL);ry=RE+h*SL;zc=(ZB+ZF)/2;k=(TB-zc)/h;ut,xt=TB-z0,TR-x0
    s.slope((x0+h,ry,z0),(0,0,1),Z,(-h,-h*SL,0),d,(-SL,1,0),[(0,d),(ut,d),(ut,k*d),(h,0)])
    s.slope((x0,ry,zc),(1,0,0),X,(0,-h*SL,h),k*d,(0,1,SL),[(h*(1-k),k*d),(X-h*(1-k),k*d),(X-h,0),(h,0)])
    s.slope((x0,ry-k*h*SL,TB),(1,0,0),X,(0,-h*SL,h),(1-k)*d,(0,1,SL),[(xt,(1-k)*d),(X,(1-k)*d),(X-h*(1-k),0),(xt,0)])
    for w,a,b,at in((2,-P,P,6.9),(1,ZF,6.9,-P),(3,ZF,6.9,P),(0,-4.0,4.0,-8.4),(1,-8.4,ZB,-4.0),(3,-8.4,ZB,4.0)):W(w,3,a,b,GY,-.02,at)
def pyr(m,mat,cx,cz,r,y0,h,n=8,a0=None,flare=0.):   # a spire with flat sides, a little wider at its foot
    a0=pi/n if a0 is None else a0;ring=[(r,y0),(r*(.80 if flare else .80),y0+h*(.13 if flare else .20)),(0.012,y0+h)]
    for (r0,ya),(r1,yb) in zip(ring[:-1],ring[1:]):
        for k in range(n):
            a,b=a0+2*pi*k/n,a0+2*pi*(k+1)/n;V=np.array([(cx+r0*np.sin(a),ya,cz+r0*np.cos(a)),(cx+r0*np.sin(b),ya,cz+r0*np.cos(b)),(cx+r1*np.sin(b),yb,cz+r1*np.cos(b)),(cx+r1*np.sin(a),yb,cz+r1*np.cos(a))]);w=2*r0*np.sin(pi/n);w1=2*r1*np.sin(pi/n);L=np.hypot(yb-ya,r0-r1)
            m.add(mat,V,np.array([(0,1,2),(0,2,3)]),np.array([(-w/2,ya),(w/2,ya),(w1/2,ya+L),(-w1/2,ya+L)]))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar,m=t.B,t.bar,t.m;sl=t.g(EXT,'slate');St=lambda *a,**k:B(*a,'stonec',**k)
    tower=lambda w,a,at:(w==2 and at>6.5) or (w==1 and a>2.9) or (w==3 and at<0)
    def scroll(w,c,y,at,W,kind):   # above a baroque window: a gable, a bow or a flat shelf
        bar(w,c,y+.03,at,.08,W+.10,.07,.19)
        if kind==0:return
        n=9 if kind==2 else 2;h=.26;X=np.linspace(-W/2,W/2,n+1);Y=(h*(1-(2*X/W)**2)) if kind==2 else h*(1-abs(2*X/W))
        for i in range(n):
            x,y0,x2,y2=X[i],Y[i],X[i+1],Y[i+1];l=np.hypot(x2-x,y2-y0)+.03;a=np.arctan2(y2-y0,x2-x);q=t.pt(w,c+(x+x2)/2,y+.06+(y0+y2)/2,at,.08);B(l,.07,.19,q,rz=a) if w in(0,2) else B(.19,.07,l,q,rx=-a)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;H=hi-lo;q=(lo+hi)/2;t.sash(glass,w,a,b,lo,hi,at);bar(w,c,q,at,-.066,.05,H,.05);bar(w,c,lo+H*.68,at,-.066,W,.05,.05)
        for v in(.23,.46):bar(w,c,lo+H*v,at,-.070,W,.018,.026)
        if tower(w,a,at):   # the tower: plain stone frames, a pointed hood
            for u in(a-.09,b+.09):
                p=t.pt(w,u,q,at,.02);B(.18 if w==2 else .07,H+.2,.07 if w==2 else .18,p,'stonec')
            for y,h_ in((lo-.06,.12),(hi+.08,.16)):p=t.pt(w,c,y,at,.04);B(W+.46 if w==2 else .12,h_,.12 if w==2 else W+.46,p,'stonec')
            for e in(-1,1):
                p=t.pt(w,c+e*(W/4+.07),hi+.40,at,.05);l=np.hypot(W/2+.16,.44);an=np.arctan2(.44,W/2+.16)
                B(l,.09,.12,p,'stonec',rz=-e*an) if w==2 else B(.12,.09,l,p,'stonec',rx=e*an)
            continue
        for u in(a-.09,b+.09):bar(w,u,q,at,.022,.18,H,.06)
        bar(w,c,hi+.09,at,.026,W+.36,.18,.07);bar(w,c,hi+.10,at,.06,.16,.24,.08);bar(w,c,lo-.055,at,.06,W+.42,.09,.18)
        if W>.85 and lo<U+1. and H>1.5:
            for u in(a-.09,b+.09):bar(w,u,lo-.18,at,.03,.16,.16,.08)
            scroll(w,c,hi+.24,at,W+.62,(1 if (round(abs(c))%2) else 2) if lo<1 else 0)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17)
        for u in(a-.13,b+.13):bar(w,u,(lo+hi)/2,at,.05,.24,hi-lo,.12)
        bar(w,c,hi+.13,at,.06,b-a+.56,.26,.14);bar(w,c,hi+.29,at,.11,b-a+.72,.07,.26)
    # bands between the floors, a deep cornice, flat white pilasters over both upper floors, squared stone at the corners below
    SD=((2,ZF,TR,XA),(0,ZB,-XA,XA),(1,-XA,ZB,TB),(3,XA,ZB,ZF))
    for y,h,e in((.12,.28,.07),(U-.34,.10,.05),(U-.18,.22,.08),(EV-.46,.08,.05),(EV-.28,.26,.03),(EV-.10,.09,.18),(EV-.02,.08,.30)):
        for w,at,l0,l1 in SD:bar(w,(l0+l1)/2,y,at,e/2,l1-l0+(2*e if w in(0,) else e),h,e)
    PX={2:[2.25,2.75,5.475,8.55,-2.3,-4.7],0:[-8.55,-4.55,-2.25,2.25,5.55,8.55],1:[-5.85,-3.0,.4,2.55],3:[-5.85,-3.4,-.6,2.0,4.85]}
    for w,at,l0,l1 in SD:
        for u in PX[w]:
            if w==2 and u==2.25:continue
            bar(w,u,(U+EV)/2-.12,at,.03,.42,EV-U-.55,.06);bar(w,u,U+.12,at,.05,.52,.28,.10);bar(w,u,EV-.62,at,.05,.52,.22,.10)
            for i in range(8):bar(w,u,.42+.36*i,at,.03,.62 if i%2 else .48,.31,.06)
    # little dormers in the red roof, with their own roofs of tile
    def dorm(x,z,w,y):
        s=1 if w in(2,3) else -1;f=g(EXT,'ext');q=(lambda u,v,o:(x+u,y+v,z+s*o)) if w in(0,2) else (lambda u,v,o:(z+s*o,y+v,x+u))
        def bx(W_,H_,D_,u,v,o,mat='ext',**k):B(W_ if w in(0,2) else D_,H_,D_ if w in(0,2) else W_,q(u,v,o),mat,**k)
        bx(.94,.92,1.7,0,.40,-.85);bx(.52,.56,.03,0,.44,.008,'black');bx(.04,.56,.04,0,.44,.02);bx(.52,.04,.04,0,.44,.02);[bx(.09,.74,.05,e*.33,.46,.02) for e in(-1,1)];bx(.90,.08,.08,0,.86,.03)
        for e in(-1,1):
            a=.62;c=q(e*.29,1.02,-.80);D_=1.95
            B(.76,.06,D_,c,'terra',rz=-e*a) if w in(0,2) else B(D_,.06,.76,c,'terra',rx=e*a)
        V=np.array([q(-.50,.86,.02),q(.50,.86,.02),q(0,1.20,.02)]);F=np.array([(0,1,2)]) if (w in(2,1)) else np.array([(0,2,1)]);m.add('ext',V,F,np.array([(-.5,0),(.5,0),(0,.34)]))
    yr=lambda d:RE+SL*(d+.34)
    for x in(-2.3,1.0,4.3):dorm(x,ZF-1.5,2,yr(1.5)-.02)
    for x in(-5.4,-1.8,1.8,5.4):dorm(x,ZB+1.5,0,yr(1.5)-.02)
    for z in(-.5,):dorm(z,XA-1.5,3,yr(1.5)-.02);dorm(z-1.0,-XA+1.5,1,yr(1.5)-.02)
    h_=(ZF-ZB)/2+.34;ry=RE+h_*SL;xr=XA+.34-h_;B(2*xr+.1,.13,.20,(0,ry+.03,(ZB+ZF)/2),'terra')
    for q in(-1,1):t.lathe([(0,0),(.07,0),(.05,.10),(.13,.22),(.13,.30),(.05,.42),(.02,.52),(.015,1.05),(0,1.06)],(q*xr,ry+.08,(ZB+ZF)/2),12,'copper')
    for x,z,y1 in((-6.3,-2.9,11.7),(5.6,-3.3,12.0),(3.3,1.6,12.0),(-3.4,.6,12.1)):
        y0=yr(min(z-ZB,ZF-z))-.3;B(.70,y1-y0,.95,(x,(y0+y1)/2,z));B(.84,.12,1.09,(x,y1,z));B(.80,.07,1.05,(x,y1-.32,z));[B(.10,.24,.80,(x+e*.30,y1+.16,z)) for e in(-1,1)];B(.86,.06,1.10,(x,y1+.30,z),'terra')
    # the gate tower: big corner stones, string courses, a clock on three sides, a gallery of small arches, the spire and its four small ones
    cx,cz=(TL+TR)/2,(TB+TQ)/2;hw=(TR-TL)/2
    for x in(TL,TR):
        for z in(TB,TQ):
            i=0;y=-.02
            while y<TT-.9:
                if z>5 or y>EV:
                    l=(.62,.38) if i%2 else (.38,.62);sx,sz=np.sign(x-cx),np.sign(z-cz);B(l[0],.40,.09,(x-sx*(l[0]/2-.035),y+.21,z-sz*.010),'stonec');B(.09,.40,l[1]-.09,(x-sx*.010,y+.21,z-sz*(l[1]/2+.010)),'stonec')
                y+=.43;i+=1
    def band(y,h,e,lo=False):
        B(2*hw+2*e,h,2*e if lo else 2*hw+2*e,(cx,y,TQ if lo else cz),'stonec')
        if lo:B(2*e,h,TQ-TB,(TL,y,cz),'stonec');B(2*e,h,TQ-ZF,(TR,y,(TQ+ZF)/2),'stonec')
    band(.05,.34,.07,1);band(U-.10,.16,.07,1);band(2*U-.12,.16,.08,1);band(10.35,.18,.09)
    for w,at in((2,TQ),(3,TR),(1,TL)):   # the clock: gold rays, twelve gold marks, two hands
        u=cx if w==2 else cz;y=11.45;s=1 if w>1 else -1;O=[];q=lambda a,r,o:t.pt(w,u+r*np.sin(a)*(1 if w==2 else -s),y+r*np.cos(a),at,o)
        def rod(a,r0,r1,wd,o,mat):
            c=q(a,(r0+r1)/2,o);B(wd,r1-r0,.03,c,mat,rz=-a) if w==2 else B(.03,r1-r0,wd,c,mat,rx=-a*s)
        for rr,o,mt,th in((.86,.05,'stonec',.10),(.74,.085,'black',.06),(.40,.11,'copper',.03)):
            for k in range(12):
                a=k*pi/12;W2=2*rr*np.tan(pi/24)+.01;c=t.pt(w,u,y,at,o);B(W2,2*rr,th,c,mt,rz=a) if w==2 else B(th,2*rr,W2,c,mt,rx=a)
        for k in range(12):rod(k*pi/6,.55,.70 if k%3 else .72,.035 if k%3 else .07,.13,'brass')
        for k in range(16):rod(k*pi/8,.10,.36,.03,.14,'brass')
        rod(pi/3*5+.18,0,.42,.055,.165,'brass');rod(pi/6*.0+2*pi*10/60,0,.64,.04,.18,'brass')
    for w in range(4):
        at=(TB,TL,TQ,TR)[w];u0=cx if w in(0,2) else cz
        for i in range(9):
            u=u0+(i-4)*.46;p=t.pt(w,u,TT-.50,at,.10);B(.20,.52,.22,p,'stonec') if w in(0,2) else B(.22,.52,.20,p,'stonec')
    band(TT-.18,.14,.20);band(TT+.30,.86,.16);band(TT+.76,.10,.24)
    for w in range(4):   # a row of dark arches in the gallery
        at=(TB-.16,TL-.16,TQ+.16,TR+.16)[w];u0=cx if w in(0,2) else cz
        for i in range(7):p=t.pt(w,u0+(i-3)*.56,TT+.30,at,.0);B(.30,.50,.03,p,'black') if w in(0,2) else B(.03,.50,.30,p,'black')
    ys=TT+.81;pyr(sl,'slate',cx,cz,hw*1.36,ys,6.6,4,pi/4,1.);B(.12,.9,.12,(cx,ys+6.7,cz),'copper');t.lathe([(0,0),(.05,.0),(.16,.12),(.20,.24),(.16,.36),(.04,.46),(.02,.60),(.015,1.5),(0,1.52)],(cx,ys+6.75,cz),14,'brass')
    for i in range(5):B(.60-.10*i,.07,.012,(cx+.02+(.60-.10*i)/2,ys+8.1-.075*i,cz),'brass')
    for ex in(-1,1):
        for ez in(-1,1):
            x,z=cx+ex*(hw-.02),cz+ez*(hw-.02);t.lathe([(0,-1.35),(.10,-1.30),(.42,-.55),(.50,-.42),(.50,1.02),(.58,1.08),(.58,1.16),(0,1.16)],(x,TT,z),8,'stonec');pyr(sl,'slate',x,z,.64,TT+1.15,2.7,8);t.lathe([(0,0),(.04,0),(.09,.08),(.04,.18),(.012,.26),(.01,.62),(0,.63)],(x,TT+3.8,z),10,'brass')
            for a in range(8):
                v=a*pi/4;B(.13,.62,.03,(x+.475*np.sin(v),TT+.42,z+.475*np.cos(v)),'black',ry=v)
    for ez,w in((1,2),(-1,0)):   # small gabled lights low on the spire
        z=cz+ez*(hw*.80);B(.62,.80,.9,(cx,ys+1.02,z-ez*.30),'stonec');B(.30,.46,.03,(cx,ys+1.05,z+ez*.155),'black')
        for e in(-1,1):B(.52,.06,1.1,(cx+e*.19,ys+1.58,z-ez*.30),'slate',rz=-e*.85)
    # the gateway: rough-cut stone piers, a round arch, a broken gable, the balcony on top
    for q in(-1,1):
        for i in range(6):St(.62 if i%2 else .54,.40,.50,(q*1.22,.20+.43*i,ZF+.20))
        St(.74,.14,.62,(q*1.22,2.66,ZF+.22));St(.44,.66,1.02,(q*1.36,3.10,ZF+.50));St(.36,.30,.62,(q*1.36,2.70+.02,ZF+.62))
    for k in range(9):
        a=pi*(k+.5)/9;St(.30,.34 if k!=4 else .46,.44 if k!=4 else .54,(1.00*np.cos(a)*.86,2.62+.30*np.sin(a)+.02,ZF+.18),rz=a-pi/2)
    B(3.5,.20,BZ-ZF+.05,(0,U-.13,(ZF+BZ)/2+.02));B(3.62,.08,BZ-ZF+.12,(0,U-.06,(ZF+BZ)/2+.03))
    BL=[(0,0),(.055,0),(.055,.05),(.032,.09),(.028,.15),(.060,.30),(.062,.36),(.040,.46),(.028,.54),(.050,.58),(.055,.62),(0,.62)]
    def balus(p,q,y):
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);ry=0 if abs(p[1]-q[1])<.01 else pi/2;c=(p+q)/2;B(L,.12,.18,(c[0],y+.06,c[1]),ry=ry);B(L,.10,.20,(c[0],y+.87,c[1]),ry=ry);B(L,.04,.26,(c[0],y+.94,c[1]),ry=ry);n=max(2,round(L/.21))
        for i in range(n):u=p+(q-p)*(i+.5)/n;t.lathe([(r,v*1.14) for r,v in BL],(u[0],y+.115,u[1]),8)
    def post(x,z,y,ball=1):
        B(.28,.98,.28,(x,y+.49,z));B(.36,.07,.36,(x,y+1.0,z))
        if ball:t.lathe([(0,0),(.08,0),(.05,.05),(.14,.16),(.16,.25),(.12,.36),(0,.41)],(x,y+1.03,z),14)
    zb=BZ-.10;post(-1.58,zb,U);post(1.58,zb,U);balus((-1.44,zb),(1.44,zb),U)
    for q in(-1,1):balus((q*1.58,ZF+.02),(q*1.58,zb-.14),U)
    B(2*P+.10,.08,.34,(0,-.045,6.80));t.steps(-1.7,1.7,6.9,1,3)
    for q in(-1,1):post(q*2.04,6.74,0);balus((q*2.04,ZF+.05),(q*2.04,6.60),0);B(.50,-GY+.10,1.16,(q*1.98,GY/2+.05,7.48));t.lathe([(0,0),(.16,0),(.13,.04),(.05,.12),(.06,.18),(.22,.34),(.27,.50),(.32,.56),(.29,.58),(0,.52)],(q*1.98,.10,7.62),18)
    def hand(x,z,s):   # an iron rail down three steps, ending in a curl
        B(.045,.045,1.10,(x,.62,z+s*.50),'black',rx=s*.50);[B(.024,.92,.024,(x,.16-.155*i,z+s*(.06+.28*i)),'black') for i in range(4)];B(.05,.98,.05,(x,-.10,z+s*1.00),'black');t.lathe([(0,0),(.045,.01),(.055,.055),(.045,.10),(0,.11)],(x,.38,z+s*1.0),12,'black')
    for q in(-1,1):hand(q*1.58,6.92,1);hand(q*1.42,-8.42,-1)
    B(8.06,.08,.30,(0,-.045,-8.28));t.steps(-1.5,1.5,-8.4,-1,3)
    for q in(-1,1):balus((q*1.86,-8.26),(q*3.72,-8.26),0);balus((q*3.86,-8.12),(q*3.86,ZB-.05),0);post(q*1.72,-8.26,0);post(q*3.86,-8.26,0)
    for x,z,w in((-1.62,ZF,2),(1.62,ZF,2),(.95,ZB,0)):   # iron lanterns
        s=1 if w==2 else -1;zz=z+s*.22;B(.03,.03,.24,(x,2.62-.0,z+s*.12),'black');t.lathe([(0,.24),(.02,.24),(.12,.12),(.12,.10),(0,.10)],(x,2.36,zz),6,'black');t.lathe([(0,.10),(.09,.10),(.065,-.14),(0,-.14)],(x,2.36,zz),6,'white');t.lathe([(0,-.14),(.08,-.14),(.03,-.20),(0,-.22)],(x,2.36,zz),6,'black')
COVE=[(0,-.24),(.014,-.24),(.014,-.20),(.032,-.185),(.032,-.135),(.080,-.085),(.080,-.05),(.125,-.05),(.125,0)]
def vault(x,z=0.):
    x0,x1=Q,B_;c,h=(x0+x1)/2,(x1-x0)/2;return VS+VR*np.sqrt(np.maximum(0,1-((x-c)/h)**2))
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or Y0[r]<-1:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];i=q[0];stone=i in('curio','top');plain=i in('laund','lobby','dress','vest','kitchen','powder','bathu','mbath') or stone
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=(lambda y_:(lambda c,v,o:(c,y_+v,b+s*o) if al else (b+s*o,y_+v,c)));x=lo
            if i=='lib':
                if not al:vic.mold(g((r,w),'white'),'white',COVE,lo,hi,pt(VS+.02))
            elif not stone and i!='tstudy':vic.mold(g((r,w),'white'),'white',COVE,lo,hi,pt(y+h))
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:H_=.14 if plain else .24;put(r,w,p-x,H_,.022,(x+p)/2,H_/2,.011);not plain and put(r,w,p-x,.035,.032,(x+p)/2,H_+.012,.016)
                x=k
        if i in('hall','stair','dining','salon','main','music','land'):   # a plaster frame with rounded ends on the ceiling, a rose in its middle
            m=g((r,4),'white');cx,cz=(x0+x1)/2,(z0+z1)/2
            if i in('stair','land'):cx=.6
            P_,F,U_=K.lathe([(.0,-.05),(.05,-.05),(.10,-.030),(.16,-.045),(.24,-.045),(.28,-.022),(.36,-.030),(.42,-.030),(.45,0)],40);m.add('white',P_+np.array((cx,y+h,cz)),F,U_)
            a_,b_=((x1-x0)/2-.55,(z1-z0)/2-.55) if i not in('stair','land') else (1.05,(z1-z0)/2-.7);n=48;k=.42
            pts=[]
            for v in np.linspace(0,2*pi,n+1):cs,sn=np.cos(v),np.sin(v);pts.append((cx+a_*np.sign(cs)*abs(cs)**k,y+h-.012,cz+b_*np.sign(sn)*abs(sn)**k))
            K.tube(m,'white',np.array(pts),.030,6)
        if stone or i=='tstudy':   # dark beams in the tower
            for n in range(1,4):vic.bx(g((r,4),'walnut'),'walnut',.16,.18,z1-z0,(x0+(x1-x0)*n/4,y+h-.09,(z0+z1)/2),r=.01,seg=.7) if n!=1 or i=='top' else None
    # the library's vault: a shallow shell of plaster, and ribs that swing across it in loops from pier to pier
    x0,x1,z0,z1=RMS[2][2:6];m=g((2,4),'white');nx,nz=28,8;X=(x0+x1)/2-(x1-x0)/2*np.cos(np.linspace(0,pi,nx+1));Z=np.linspace(z0,z1,nz+1)
    V=np.array([(x,vault(x),z) for x in X for z in Z]);UV=np.array([(x,z) for x in X for z in Z]);F=[]
    for a in range(nx):
        for b in range(nz):p=a*(nz+1)+b;F+=[(p,p+nz+1,p+1),(p+1,p+nz+1,p+nz+2)]
    m.add('white',V,np.array(F),UV)
    for z,w in((z0,0),(z1,2)):   # its two ends against the walls
        s=1 if w==0 else -1
        if w==0:continue
    c,hw=(x0+x1)/2,(x1-x0)/2;bz=(z1-z0)/2;m=g((2,4),'stone');u=np.linspace(0,pi,61)
    for i in range(-2,5):
        zi=z0+bz*i
        for amp in(bz,-bz,bz*.5,-bz*.5):
            pts=[(c-hw*np.cos(v)*.996,zi+amp*np.sin(v)**(1. if abs(amp)>bz*.6 else 1.5)) for v in u];run=[]
            for x,z in pts+[(0,1e9)]:
                if z0+.02<=z<=z1-.02:run.append((x,float(vault(x))-.035,z))
                else:
                    if len(run)>2:K.tube(m,'stone',np.array(run),.048,6)
                    run=[]
    for x in(x0,x1):   # corbels where they spring
        for z in(z0+.14,(z0+z1)/2,z1-.14):P_,F,U_=K.lathe([(0,-.42),(.05,-.38),(.09,-.22),(.17,-.08),(.19,-.05),(.19,.05),(0,.05)],14);m.add('stone',P_+np.array((x+(.03 if x==x0 else -.03),VS+.02,z)),F,U_)
    for x,s,w in((x0,1,1),(x1,-1,3)):   # the ledge the upper shelves stand on
        k=g((2,w),'walnut')
        for y,h,d in((2.80,.12,.56),(2.88,.05,.62)):vic.bx(k,'walnut',d,h,z1-z0-.01,(x+s*d/2,y,(z0+z1)/2))
REG=dict(n='Bohemian castle',model='Bohemian castle',style='Bohemian castle',look=8,after='castle',heat='rad()',tp="[('bt_wood','#6b4630')]",ent=['porch',0,6.3,0],
 note='Castles on the hills of Bohemia grew for many hundreds of years. A dark tower with a pointed spire might stand beside a sunny palace that is four hundred years younger. Rulers there also kept a cabinet of curiosities: a room full of shells, clocks, globes and strange stones, an early kind of museum.',
 hs=dict(sky='sky2',yr=1740,sz='Extra large',d='A sunny palace with red tile roofs beside a dark stone tower. Inside are a library under a vault of looping ribs, with shelves up to it and a gallery, a cabinet of curiosities, and a winding stair to a room for looking at the stars.'),
 lot="""n='Bohemian castle',D=18.9,gy=.60,dx=10.7,px=0,front=(0,8.0),drive=(-1.5,1.4),ground='lawn',yard='bohem',lab=16.4,letter='mblack',
  body=[(-8.84,8.84,-6.14,5.14),(-8.84,-4.96,5.1,6.74)],flat=[(-2.2,2.2,5.1,6.9),(-4.0,4.0,-8.4,-6.1)],step=[(-1.7,1.7,6.85,7.8,-.02,-.60),(-1.5,1.5,-9.3,-8.35,-.60,-.02)],
  low=[(-2.24,-1.72,6.9,8.06,-.60,1.),(1.72,2.24,6.9,8.06,-.60,1.),(-2.2,-1.88,5.1,6.9,0,1.),(1.88,2.2,5.1,6.9,0,1.),(-4.0,-1.55,-8.42,-8.1,0,1.),(1.55,4.0,-8.42,-8.1,0,1.),(-4.0,-3.7,-8.4,-6.1,0,1.),(3.7,4.0,-8.4,-6.1,0,1.),(-1.55,-.93,5.1,5.62,0,2.7),(.93,1.55,5.1,5.62,0,2.7)],
  path=[(0,7.6),(0,6.2)],back=[(0,-9.9),(0,-8.0),(0,-6.4)],wstep=[(-1.8,1.8,6.8,7.95),(-1.6,1.6,-9.45,-8.3)],edge=[(-8.86,8.86,-6.16,5.16),(-8.86,-4.94,5.1,6.76),(-2.25,2.25,5.1,6.95),(-4.05,4.05,-8.45,-6.1)],
  lamps=[(0,6.0,2.9,.9),(0,-6.6,2.6,.6)],park=[('car_classic',10.7,.6,'#6b1f2a',pi*0,.0)],court=(-6.4,6.4,-14.6,-9.6)""",
 yard="('potcl',-3.3,-7.0,0),('potcl',3.3,-7.0,0),('bistro',2.5,-7.2,0),('foch',1.8,-7.2,P/2),('foch',3.2,-7.2,-P/2)")
