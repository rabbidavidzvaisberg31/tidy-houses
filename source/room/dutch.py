"""A Dutch canal house of about 1625: tall, narrow and deep, dark brick with bands of pale stone, a stepped gable with a hoisting beam, windows of small panes with red shutters. In front a brick quay and a canal with its own small bridge. Our own design in the manner of the time; it copies no house."""
import numpy as np,make as K,vic
from math import pi,sin,cos
from ext import *
from vien import disc
import spiral
MAR=(.72,.72,.70);OAK=(.42,.29,.18);PIN=(.58,.44,.30);TIL=(.70,.70,.67);STO=(.50,.49,.47);G=0;EXT=17;BLOCKS=True;WOOD='walnut';U=3.7;V=7.0;Q_=9.9;H=3.4;HA=3.0;HB=2.6;HQ=2.35;GY=-.76
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-3.16,3.16,-7.2,7.2;ZF,ZB=7.34,-7.34;X=3.30;F0,F1=3.32,-3.32;M0,M1=-3.2,3.2;SX=.62;LX=.50;S0=2.10
AX=(-2.2,0.,2.2);WW=.56;win3=lambda r,lo,hi,ax=AX:[(r,2,c-WW,c+WW,lo,hi,2) for c in ax]
PLAN=dict(H=H,tx=.085,u0=.73,hdri='je_gray_park',style='dutch',midrail=False,rail='walnut',ground=1,gy=GY,lot=[0,0,7,14],path=[0,0,14.5],foot=[0,0,3.4,7.4],clip=99.,rooms=[
 R('hall','Marble hall',1.30,B_,F0,D,MAR,.1),R('parlor','Front salon',A,1.18,F0,D,OAK,.4),R('stair','Stair hall',SX,B_,M0,M1,MAR,0),R('lib','Library and collector’s room',A,LX,M0,M1,OAK,.4),R('dining','Garden dining room',A,B_,C,F1,OAK,pi),
 R('landu','Stair hall, Level 2',SX,B_,M0,M1,OAK,0,U,HA),R('main','Main bedroom',A,B_,F0,D,OAK,.2,U,HA),R('mbath','Main bathroom',A,LX,.06,M1,TIL,.4,U,HA),R('dress','Dressing room',A,LX,M0,-.06,OAK,.4,U,HA),R('two','Garden bedroom',A,B_,C,F1,OAK,pi,U,HA),
 R('landv','Stair hall, Level 3',SX,B_,M0,M1,PIN,0,V,HB),R('studio','Painter’s room',A,B_,F0,D,PIN,.2,V,HB),R('bathv','Bathroom',A,LX,.06,M1,TIL,.4,V,HB),R('linen','Linen room',A,LX,M0,-.06,PIN,.4,V,HB),R('three','Back bedroom',A,B_,C,F1,PIN,pi,V,HB),
 R('loft','Loft under the roof',-2.0,2.0,M0,D,PIN,.1,Q_,HQ),R('guest','Guest room under the roof',-2.0,2.0,C,F1,PIN,pi,Q_,HQ),
 R('porch','Front step',.80,B_,7.34,8.66,STO,.1,G,2.6),R('terr','Garden step',-1.3,1.3,-8.5,-7.34,STO,pi,G,2.6)],
 win=win3(1,.62,2.95,AX[:2])+[(0,2,1.74,2.70,2.42,3.10,3)]+win3(6,.52,2.62)+win3(11,.48,2.26)+[(15,2,-.48,.48,.20,1.78,2)]
  +[(4,0,-2.72,-1.72,.75,2.75,2),(4,0,1.72,2.72,.75,2.75,2)]+[(9,0,c-.5,c+.5,.60,2.50,2) for c in(-2.0,0,2.0)]+[(14,0,c-.5,c+.5,.55,2.20,2) for c in(-2.0,2.0)]+[(16,0,-.45,.45,.75,1.80,2)],
 doors=[(0,2,1.42,2.98,2.5),(0,17,1.72,2.72,2.25),(0,1,5.4,6.3,2.15),(1,3,-2.1,-.5,2.6),(2,3,-3.05,-2.2,2.2),(2,4,.95,1.9,2.2),(3,4,-2.4,-1.5,2.2),(4,18,-.72,.72,2.35),
  (5,6,.9,1.75,2.15),(6,7,-2.4,-1.55,2.1),(7,8,-3.0,-2.2,2.1),(5,8,-2.95,-2.1,2.1),(5,9,.9,1.75,2.15),(5,7,2.2,3.0,2.1),
  (10,11,.9,1.75,2.1),(10,12,2.2,3.0,2.05),(10,13,-1.4,-.55,2.05),(10,14,.9,1.75,2.1),(15,16,.55,1.4,2.0)],
 out={17:(5,),18:(5,)},bare=[],sky=[],stairs=[dict(a=a,b=b,x0=S0,x1=B_,z0=-2.3,z1=2.2,ax=1,s=-1,n=n,well=[S0,B_,-2.3,1.8],main=1,flip=1,cap=c) for a,b,n,c in((2,5,19,3.24),(5,10,17,2.84))]+[spiral.plan(13,15,-1.02,-1.68,.92,90.,1,300.,n=14,hr='oak#7a4a2c',mt='oak#8a5a38',frame='oak#6b432a')])
import base as Bs
Bs.cellar(PLAN,[('kitchen','Kitchen below the street',A,B_,F0,D,TIL,.1,'fin'),('cst','Cellar hall',SX,B_,M0,M1,STO,0,'plain'),('wine','Cold pantry and cellar',A,LX,M0,M1,STO,.4,'plain'),('mech','Boiler room',A,LX,C,F1,Bs.CO,.4,'raw'),('laun','Laundry',SX,B_,C,F1,TIL,-.4,'plain')],
 [(0,1,1.0,1.9,2.1),(1,2,-3.0,-2.15,2.05),(0,2,-2.4,-1.5,2.05),(1,4,.9,1.75,2.05),(3,4,-6.2,-5.35,2.05)],Bs.below(2,S0,B_,-2.3,main=1,flip=1))
KI=len(PLAN['rooms'])-5;PLAN['stairs'][-1]['a']=KI+1
PLAN['win']+=[(KI,2,c-.55,c+.55,1.62,2.30,3) for c in(-2.2,-.35)]+[(KI+3,0,-2.3,-1.5,1.70,2.28,2),(KI+4,0,1.7,2.5,1.70,2.28,2)]
EV=Q_+.88;SL=1.40;RY=EV+X*SL;NS=6;TH=.32
WI=lambda i:X-.5*i;YT=lambda i:EV+.7*(i+1)+.36
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,at in((2,ZF),(0,ZB)):
        W(w,3,-X,X,GY,-.06,at);W(w,0,-X,X,-.06,YT(0),at)
        for i in range(1,NS):W(w,0,-WI(i),WI(i),YT(i-1),YT(i),at)
        W(w,0,-.42,.42,YT(NS-1),YT(NS-1)+.62,at)
        q=1 if w==2 else -1;bk=at-q*TH   # the gable stands up above the roof: its back and its small sides
        for i in range(NS):   # only above the roof, never inside the loft below it
            wo,wn,yt=WI(i),WI(i+1) if i<NS-1 else .42,YT(i);lo=lambda x:RY-SL*x-.07
            for e in(-1,1):p=[(wo,lo(wo)),(wo,yt),(wn,yt),(wn,lo(wn))];x0,x1=sorted((e*wo,e*wn));y0=lo(wo);W(2-w,0,x0,x1,y0,yt,bk,[(e*x-x0,yt-y) for x,y in p][::e])
            [W(k,0,*sorted((bk,at)),EV-.2 if i==0 else YT(i-1),YT(i),(-1 if k==1 else 1)*WI(i)) for k in(1,3)]
        W(2-w,0,-.42,.42,lo(.42),YT(NS-1)+.62,bk);[W(k,0,*sorted((bk,at)),YT(NS-1),YT(NS-1)+.62,(-1 if k==1 else 1)*.42) for k in(1,3)]
    for w,at in((1,-X),(3,X)):W(w,3,ZB,ZF,GY,-.06,at);W(w,0,ZB,ZF,-.06,EV,at)
    for q in(-1,1):s.slope((0,RY,ZB+TH-.02),(0,0,1),ZF-ZB-2*TH+.04,(q*X,-X*SL,0),X*np.hypot(1,SL),(q*SL,1,0))
    for w,a,b,at in((2,.80,B_+.1,8.66),(1,ZF,8.66,.80),(3,ZF,8.66,B_+.1),(0,-1.3,1.3,-8.5),(1,-8.5,ZB,-1.3),(3,-8.5,ZB,1.3)):W(w,3,a,b,GY,-.02,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;SM=g(EXT,'skin');IR=g(EXT,'black');ST='stonec'
    op={2:[(a,b,lo,hi) for w,a,b,lo,hi,at in wins if w==2]+[(1.66,2.78,-1.,2.30)],0:[(a,b,lo,hi) for w,a,b,lo,hi,at in wins if w==0]+[(-.80,.80,-1.,2.40)]}
    def band(w,x0,x1,y,h,d,mat=ST,m=.06):   # a course of pale stone, broken where an opening is
        at,q=(ZF,1) if w==2 else (ZB,-1);x=x0
        for a,b in sorted((a-m,b+m) for a,b,lo,hi in op[w] if lo-.02<y<hi+.02 and b+m>x0 and a-m<x1)+[(x1,None)]:
            if a-x>.05:B(a-x,h,d,((x+a)/2,y,at+q*d/2),mat)
            if b is not None:x=max(x,b)
    for w,q,at in((2,1,ZF),(0,-1,ZB)):
        for i,y in enumerate((.42,1.02,1.62,2.22,2.82,U+.70,U+1.28,U+1.86,U+2.44,V+.62,V+1.18,V+1.74,V+2.28)):band(w,-X+.01,X-.01,y,.075,.018)
        for y,h,d in((-.04,.14,.07),(U-.10,.14,.10),(U-.01,.05,.16),(V-.10,.14,.10),(V-.01,.05,.16),(Q_-.14,.12,.08),(Q_-.06,.05,.13)):band(w,-X+.005,X-.005,y,h,d,m=.0)
        for i in range(NS+1):   # every step of the gable: a stone cap, a block at its corner, a small ball
            wi,wn,y=(WI(i),WI(i+1),YT(i)) if i<NS else (.42,0,YT(NS-1)+.62)
            if i==NS-1:wn=.42
            for e in(-1,1):
                if i<NS:
                    c=(wi+wn)/2;B(wi-wn+.08,.09,TH+.12,(e*(c+.02),y+.045,at-q*TH/2),ST);B(.16,.20,.02,(e*(wi-.10),y-.42,at+q*.010),ST);t.lathe([(0,0),(.075,0),(.05,.04),(.03,.07),(.075,.14),(.085,.19),(.06,.25),(0,.28)],(e*(wi-.12),y+.088,at-q*TH/2),10,ST)
            if i==NS:B(.94,.09,TH+.12,(0,y+.045,at-q*TH/2),ST);B(.60,.10,TH+.04,(0,y+.14,at-q*TH/2),ST);t.lathe([(0,0),(.13,0),(.08,.07),(.05,.12),(.13,.24),(.15,.33),(.10,.44),(.03,.52),(.02,.70),(0,.72)],(0,y+.18,at-q*TH/2),14,ST)
        for y,x1 in((Q_+2.05,2.2),(Q_+2.75,1.9),(Q_+3.45,1.4),(Q_+4.15,.95)):band(w,-x1,x1,y,.075,.018)
        disc(SM,ST,0,Q_+3.10,at+q*.012,.34,.06,26,.22) if w==2 else None
        for x in(-1.1,1.1):   # iron ties that hold the floor beams to the wall
            for y in(U-.36,V-.36,Q_-.40):B(.035,.50,.035,(x,y,at+q*.03),'black');B(.12,.03,.03,(x,y+.25,at+q*.03),'black');B(.12,.03,.03,(x,y-.25,at+q*.03),'black')
    # windows: a stone cross or a wooden one, small panes, shutters on the lower half, wedge stones over each
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W_=b-a;h=hi-lo;q=1 if w==2 else -1;t.sash(glass,w,a,b,lo,hi,at);low=hi<0;big=h>1.3 and W_>.9
        if low:
            [bar(w,a+W_*k/5,(lo+hi)/2,at,-.02,.018,h,.018,'black') for k in range(1,5)];bar(w,c,hi+.05,at,.02,W_+.24,.10,.06,ST);bar(w,c,lo-.03,at,.03,W_+.2,.06,.10,ST);continue
        ym=lo+h*.56 if big else None
        if W_>.9 or h>1.2:bar(w,c,(lo+hi)/2,at,-.045,.075,h,.085)
        if big:bar(w,c,ym,at,-.045,W_,.075,.085)
        nx,ny=(4,round(h/.27)) if W_>.7 else (3,round(h/.27))
        for i in range(1,nx):
            if not(W_>.9 and i*2==nx):bar(w,a+W_*i/nx,(lo+hi)/2,at,-.082,.014,h,.016,'black')
        for i in range(1,ny):bar(w,c,lo+h*i/ny,at,-.082,W_,.014,.016,'black')
        for e in(-1,1):bar(w,c+e*(W_/2+.015),(lo+hi)/2,at,-.02,.05,h+.06,.08)
        bar(w,c,hi+.015,at,-.02,W_+.08,.05,.08);bar(w,c,lo-.045,at,.05,W_+.26,.08,.15,ST)
        n=9;y=hi+.045   # a flat arch: brick with three pale stones
        for i in range(n):
            u=(i+.5)/n-.5;B((W_+.20)/n-.010,.25,.03,(c+u*(W_+.20),y+.13,at+q*.013),ST if i in(0,4,8) else 'brickt',rz=-u*.42*q if 0 else -u*.42)
        if big and w==2:   # red shutters, a pale diamond on each
            for e in(-1,1):
                sw=.27;x=c+e*(W_/2+.055+sw/2);y0,y1=lo+.01,ym-.01;B(sw,y1-y0,.035,(x,(y0+y1)/2,at+q*.045),'pred')
                for yy in(y0+.05,y1-.05):B(sw-.02,.05,.012,(x,yy,at+q*.066),'pred')
                yc=(y0+y1)/2;V_=np.array([(x-sw*.36,yc,at+q*.0645),(x,yc-.24,at+q*.0645),(x+sw*.36,yc,at+q*.0645),(x,yc+.24,at+q*.0645)]);SM.add(ST,V_,np.array([[0,1,2],[0,2,3]]),V_[:,:2],N=np.tile((0,0,float(q)),(4,1)))
                for yy in(y0+.12,y1-.12):B(.10,.022,.012,(x-e*.10,yy,at+q*.068),'black')
        if hi>Q_+1 and w==2:   # the loading door: two shutters folded back
            for e in(-1,1):B(.44,h,.04,(c+e*(W_/2+.27),(lo+hi)/2,at+.045),'pred');[B(.42,.04,.014,(c+e*(W_/2+.27),yy,at+.070),'black') for yy in(lo+.25,hi-.25)]
    # the beam with its wheel, rope and hook, to lift furniture in through the windows
    yb=Q_+2.62;B(.17,.22,1.55,(0,yb,ZF+.55),'walnut');B(.21,.05,1.62,(0,yb+.13,ZF+.56),'copper');z=ZF+1.12
    m=g(EXT,'black');P,F_,U_=K.lathe([(0,-.03),(.11,-.03),(.085,0),(.11,.03),(0,.03)],18);m.add('black',np.array(P)[:,[1,0,2]]*[1,-1,1]+np.array((0,yb-.22,z)),F_,U_)
    for e in(-1,1):B(.012,.20,.05,(e*.05,yb-.17,z),'black')
    K.tube(g(EXT,'cream'),'cream',np.array([(0,yb-.22,z+.10),(0,yb-1.0,z+.10)]),.012,6);K.tube(IR,'black',np.array([(0,yb-1.0+.0,z+.10),(0,yb-1.06,z+.10),(0,yb-1.14,z+.15),(0,yb-1.20,z+.10),(0,yb-1.16,z+.05),(0,yb-1.12,z+.05)]),.011,6)
    # the front door: stone posts, a round-topped carving, the light over it
    for x in(1.50,2.94):B(.24,2.36,.10,(x,1.18-.0,ZF+.05),ST);B(.30,.16,.15,(x,.08,ZF+.07),ST);B(.30,.08,.15,(x,2.30,ZF+.07),ST)
    B(1.84,.07,.16,(2.22,2.375,ZF+.08),ST);[B(.24,.76,.09,(x,2.77,ZF+.045),ST) for x in(1.50,2.94)];B(1.80,.13,.13,(2.22,3.20,ZF+.065),ST);B(1.96,.06,.24,(2.22,3.29,ZF+.12),ST)
    fan_=[(2.22+.62*cos(v),3.32+.26*sin(v),ZF+.10) for v in np.linspace(0,pi,13)];K.tube(SM,ST,np.array(fan_),.045,6)
    # the step in front: big slabs, iron rails, a stone bench on each side of nothing but the wall
    B(B_+.10-.80+.06,.07,8.66-ZF+.05,((.80+B_+.10)/2,-.028,(ZF+8.68)/2),'stonec');t.steps(1.50,2.94,8.66,1,3,'stonec')
    def rail(p,q,y0=0.,y1=0.):
        p,q=np.array(p,float),np.array(q,float);d=q-p;L=np.hypot(*d);n=max(2,round(L/.12))
        for h,r in((1.0,.018),(.12,.010)):K.tube(IR,'black',np.array([(p[0],y0+h,p[1]),(q[0],y1+h,q[1])]),r,6)
        for i in range(n+1):u=p+d*i/n;y=y0+(y1-y0)*i/n;e=i in(0,n);B(.036 if e else .014,1.0,.036 if e else .014,(u[0],y+.50,u[1]),'black');e and t.lathe([(0,0),(.022,0),(.040,.04),(.022,.085),(0,.095)],(u[0],y+1.0,u[1]),10,'brass')
    rail((.86,ZF+.05),(.86,8.60));rail((.86,8.60),(1.42,8.60));rail((3.20,ZF+.05),(3.20,8.60));rail((3.20,8.60),(3.02,8.60));[rail((x,8.68),(x,9.62),-.02,GY) for x in(1.42,3.02)]
    B(1.6,.08,.40,(-1.35,GY+.46,ZF+.22),'stonec');[B(.12,.44,.34,(x,GY+.21,ZF+.20),'stonec') for x in(-1.95,-.75)]   # a bench against the house
    # the garden step
    B(2.66,.07,1.20,(0,-.028,-7.93),'stonec');t.steps(-.80,.80,-8.5,-1,3,'stonec')
    for e in(-1,1):rail((e*1.22,ZB-.05),(e*1.22,-8.44));rail((e*1.22,-8.44),(e*.90,-8.44));rail((e*.90,-8.52),(e*.90,-9.44),-.02,GY)
    for x in(-.92,.92):B(.16,2.5,.07,(x,1.25,ZB-.035),ST)
    B(2.1,.13,.10,(0,2.56,ZB-.05),ST);B(2.2,.05,.16,(0,2.64,ZB-.08),ST)
    # chimneys on the walls between houses, tall and paneled; the ridge; lead gutters behind the eaves
    for x,z in((-X+.62,5.2),(-X+.62,-5.2),(X-.62,-5.2)):
        yb=EV+.62*SL-.35;B(.56,2.9,1.10,(x,yb+1.45,z),'brickt');B(.66,.10,1.20,(x,yb+2.55,z),ST);B(.64,.08,1.18,(x,yb+2.90,z),ST);[t.lathe([(0,0),(.12,0),(.10,.10),(.09,.36),(.12,.40),(.12,.46),(0,.46)],(x,yb+2.93,z+o),12,'terra') for o in(-.28,.28)]
    B(.20,.10,ZF-ZB-2*TH,(0,RY+.02,0),'terra')
    for e in(-1,1):B(.16,.10,ZF-ZB-2*TH,(e*(X-.02),EV+.03,0),'concr')
    for x in(-X+.08,):B(.08,EV-GY-.1,.08,(x,(EV+GY)/2,ZB-.05),'copper')
BM='oak#6b432a'
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0] in('mech','wine','cst','laun'):continue
        x0,x1,z0,z1=q[2:6];yt=Y0[r]+HH[r];w_=[s for s in PLAN['stairs'] if s['a']==r]
        if q[0] in('parlor','lib','dining','main','two','kitchen','studio','three'):   # heavy beams from wall to wall, small ones between
            big=q[0] in('parlor','dining','main','kitchen','two');m=g((r,4),BM);n=max(2,round((z1-z0)/1.35))
            for i in range(1,n):vic.bx(m,BM,x1-x0-.01,.20 if big else .15,.17,((x0+x1)/2,yt-(.10 if big else .075),z0+(z1-z0)*i/n),r=.006)
            for x in np.arange(x0+.30,x1-.15,.52):vic.bx(m,BM,.085,.075,z1-z0-.01,(x,yt-.038,(z0+z1)/2),r=.004)
        if q[0] in('loft','guest'):   # the timbers of the roof
            m=g((r,4),BM)
            for z in np.arange(z0+.9,z1-.4,1.45):
                if q[0]=='loft' and z<-.55:continue
                vic.bx(m,BM,x1-x0-.01,.13,.13,((x0+x1)/2,yt-.066,z),r=.006)
                for e in(-1,1):vic.bx(m,BM,.12,.95,.12,(e*(2.0-.36),yt-.42,z),rz=e*.78,r=.006)
REG=dict(n='Dutch canal house',model='Dutch canal house',style='Dutch canal house',look=6,after='venez',heat='rad()',tp="[('bt_porc','#f4efe4')]",ent=['porch',2.22,8.1,0],
 note='Canal houses are narrow because plots along the water were precious. They grew upward and backward instead. The stairs inside are steep, so furniture went up on a rope and came in through the windows. The beam for it still sticks out of the gable.',
 hs=dict(sky='sky2',yr=1625,sz='Extra large',d='A stepped gable in dark brick and pale stone, red shutters and a hoisting beam, right on its own canal with a small bridge. Kitchen below the street, marble hall, library, a painter’s room, four bedrooms and a loft under the roof.'),
 lot="""n='Dutch canal house',D=21.6,gy=.76,dx=7.2,px=2.22,front=(2.22,13.9),drive=(3.4,1.5),ground='lawn',yard='dutch',lab=14.6,letter='mblack',
  body=[(-3.30,3.30,-7.34,7.34)],flat=[(.80,3.26,7.3,8.68),(-1.3,1.3,-8.52,-7.3)],step=[(1.50,2.94,8.66,9.8,-.02,-.76),(-.80,.80,-9.64,-8.5,-.76,-.02)],
  low=[(.80,.92,7.3,8.68,0,1.05),(3.14,3.26,7.3,8.68,0,1.05),(.80,1.45,8.52,8.68,0,1.05),(2.98,3.26,8.52,8.68,0,1.05),(1.36,1.48,8.66,9.7,-.76,.9),(2.96,3.08,8.66,9.7,-.76,.9),(-1.3,-1.16,-8.52,-7.3,0,1.05),(1.16,1.3,-8.52,-7.3,0,1.05),(-1.3,-.86,-8.52,-8.38,0,1.05),(.86,1.3,-8.52,-8.38,0,1.05),(-.96,-.84,-9.6,-8.5,-.76,.9),(.84,.96,-9.6,-8.5,-.76,.9),(-2.15,-.55,7.3,7.78,-.76,-.24)],
  path=[(2.22,13.0),(2.22,10.4),(2.22,9.4)],back=[(0,-11.2),(0,-9.9),(0,-7.2)],wstep=[(1.36,3.08,8.6,13.95),(-1.0,1.0,-9.8,-8.4)],edge=[(-3.30,3.30,-8.52,8.68)],
  lamps=[(1.36,7.6,2.2,.6),(3.05,7.6,2.2,.6)],park=[('car_hatch',7.2,.4,'#c8b89a',0,.0)]""",
 yard="[]")
