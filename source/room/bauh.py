"""A white house of flat-roofed boxes from 1926: big steel windows that turn the corner, a tall window over the stairs, a studio with north light, a roof terrace, a thin floating balcony. Our own design after the ideas of the Bauhaus school."""
import numpy as np,make as K,vic
from math import pi
from ext import *
LIN=(.36,.40,.42);WD=(.45,.32,.20);TIL=(.62,.61,.58);CEM=(.50,.50,.49);G=0;U=3.0;H1,H2=2.75,2.65;GY=-.45;EXT=15;WOOD='black'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
HL,HR=-1.3,1.5;A,B_=-6.0,6.0;ZB_,ZF_=-4.8,4.2
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='bauh',rail='black',midrail=False,ground=1,gy=GY,lot=[0,0,9.4,8.6],path=[-.4,0,8.2],foot=[0,-.6,7.4,6.6],rooms=[
 R('hall','Hall',HL,HR,-1.28,ZF_,LIN,0),R('living','Living room',1.62,B_,-1.6,ZF_,LIN,-.5),R('dining','Dining room',1.62,B_,ZB_,-1.72,LIN,-.5),R('kitchen','Fitted kitchen',HL,HR,ZB_,-1.4,LIN,0),R('studio','Studio',A,-1.42,-.2,ZF_,WD,.5),R('mech','Furnace and laundry room',A,-3.6,-3.0,-.32,CEM,.4),R('wc','Guest bathroom',-3.48,-1.42,-3.0,-.32,TIL,.4),
 R('landing','Upstairs hall',HL,HR,-2.4,ZF_,LIN,0,U,H2),R('main','Main bedroom',1.62,B_,.9,ZF_,LIN,-.5,U,H2),R('two','Weaver’s bedroom',1.62,B_,ZB_,-.72,LIN,-.5,U,H2),R('closet','Closet',1.62,3.7,-.6,.78,LIN,0,U,H2),R('nook','Dressing corner',3.82,B_,-.6,.78,LIN,-.4,U,H2),R('bath','Bathroom',HL,HR,ZB_,-2.52,TIL,0,U,H2),
 R('terrace','Roof terrace',A,-1.42,-.2,ZF_,CEM,.5,U,2.6),R('patio','Back terrace',-1.2,B_,-7.4,ZB_-.14,CEM,pi,G,2.6),R('stoop','Front step',-1.5,1.7,ZF_+.14,5.7,CEM,.1,G,2.6),R('balc','Balcony',B_+.14,7.35,1.3,3.7,CEM,-.6,U,2.4)],
 win=[(1,2,2.2,5.88,.70,2.45,1),(1,3,.6,4.08,.70,2.45,1),(2,3,-4.0,-2.6,.90,2.30,1),(3,0,.35,1.35,1.10,2.20,1),(4,2,-5.88,-2.0,.60,2.55,1),(4,1,.4,4.08,.60,2.55,1),(5,1,-2.4,-1.4,1.35,2.15,1),(6,0,-2.9,-2.1,1.35,2.15,1),
  (7,2,.45,1.35,-.55,2.35,1),(8,2,2.2,5.88,.80,2.20,1),(9,3,-4.68,-2.2,.80,2.20,1),(9,0,3.2,5.88,.80,2.20,1),(11,3,-.35,.55,.80,2.20,1),(12,0,-.55,.75,1.30,2.10,1),(7,1,-1.7,-.8,1.0,2.2,1)],
 doors=[(0,1,3.1,4.05,2.2),(0,3,-1.1,-.2,2.15),(0,4,1.5,2.4,2.2),(0,6,-1.18,-.42,2.1),(1,2,2.4,5.2,2.45),(2,3,-3.9,-3.0,2.15),(4,5,-5.5,-4.65,2.1),(0,15,-.95,.05,2.3),(2,14,2.4,3.8,2.35),(3,14,-1.05,-.2,2.15),
  (7,8,3.0,3.85,2.1),(7,9,-2.25,-1.4,2.1),(7,12,-.95,-.15,2.1),(8,10,2.2,3.0,2.1),(8,11,4.0,5.8,2.25),(7,13,1.4,2.3,2.15),(8,16,1.9,2.75,2.15)],
 out={13:(5,),14:(5,),15:(5,),16:(5,)},bare=[],sky=[],stairs=[dict(a=0,b=7,x0=.52,x1=HR,z0=-1.15,z1=2.85,ax=1,s=-1,n=15,well=[.52,HR,-1.15,2.35],iron=1,rail=1,mt='black',frame='black')])
# the basement
import base as Bs,spiral
Bs.cellar(PLAN,[('base','Wash cellar and workshop',-6.0,1.5,-3.0,2.6,Bs.CO,.4,'plain'),('mech','Boiler room',1.62,6.0,-3.0,1.2,Bs.CO,-.5,'plain')],[(0,1,-1.2,-.3,2.05)],spiral.plan(0,5,-4.75,-1.95,.80,60,s=1,sw=300.,n=14,frame='black',mt='black'),('mech','stor','Cellar stair'))
XL,XR=A-.14,B_+.14;ZB,ZF=ZB_-.14,ZF_+.14;XM=HL-.14;RT=U+H2+.52;RY=U+H2+.18;PT=U+.22;ZW=-3.14   # XM where the tall box begins, ZW the back of the low one
RISE=dict()
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;F=0.
    def box(w,a,b,at,top,m=0):W(w,3,a,b,GY,F,at);W(w,m,a,b,F,top,at)
    box(2,XM,XR,ZF,RT);box(0,XM,XR,ZB,RT);box(3,ZB,ZF,XR,RT);box(1,ZB,ZW,XM,RT);W(1,0,ZW,ZF,PT,RT,XM);W(1,0,ZW,-.34,U-.05,PT,XM)
    box(2,XL,XM,ZF,PT);box(1,ZW,ZF,XL,PT);box(0,XL,XM,ZW,PT)
    # the low roof behind the terrace, the terrace's own edge, the high roof
    W(3,0,-.34,ZF_,U-.02,PT,A);W(0,0,A,XM,U-.02,PT,ZF_);W(2,0,XL,XM,U-.02,PT,-.34) if 0 else None;W(1,0,-.2,ZF_,U-.02,PT,XM)
    I=.14
    def flat(x0,x1,z0,z1,y):s.PL.append((EXT,20,(x0,y,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0),COL[0],[]))
    flat(XL+I,XM,ZW+I,-.34,U+.02);W(2,0,XL+I,XM,U+.02,PT,ZW+I);W(3,0,ZW+I,-.34,U+.02,PT,XL+I)
    flat(XM+I,XR-I,ZB+I,ZF-I,RY);W(2,0,XM+I,XR-I,RY,RT,ZB+I);W(0,0,XM+I,XR-I,RY,RT,ZF-I);W(3,0,ZB+I,ZF-I,RY,RT,XM+I);W(1,0,ZB+I,ZF-I,RY,RT,XR-I)
    for w,a,b,at in((0,-1.2,XR,-7.4),(1,-7.4,ZB,-1.2),(3,-7.4,ZB,XR-.0)):W(w,3,a,b,GY,-.03,at)
    for w,a,b,at in((2,-1.5,1.7,5.7),(1,ZF,5.7,-1.5),(3,ZF,5.7,1.7)):W(w,3,a,b,GY,-.03,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    for w,a,b,lo,hi,at in wins:   # thin dark steel: panes about as wide as an arm is long, one or two that open
        W_=b-a;H_=hi-lo;c=(a+b)/2;m=(lo+hi)/2;glass.append((w,a,b,lo,hi,at-(.09 if w>1 else -.09)));o=-.075
        for q in(a+.018,b-.018):bar(w,q,m,at,o,.036,H_,.04,'black')
        for y in(lo+.018,hi-.018):bar(w,c,y,at,o,W_,.036,.04,'black')
        big=H_>1.6 and W_>1.5;n=max(1,round(W_/(.92 if big or W_>1.4 else .5)));k=(4 if H_>2.5 else 3) if big or H_>1.5 else 2 if H_>1 else 1
        for i in range(1,n):bar(w,a+W_*i/n,m,at,o,.024,H_-.04,.032,'black')
        for j in range(1,k):bar(w,c,lo+H_*j/k,at,o,W_-.04,.024,.032,'black')
        for i in range(0,n,3 if n>3 else 2):   # the panes that swing
            if k>1:x=a+W_*(i+.5)/n;y0,y1=lo+H_*(k-2)/k,lo+H_*(k-1)/k;[bar(w,x+e*(W_/n/2-.03),(y0+y1)/2,at,o+.012,.022,y1-y0-.02,.022,'black') for e in(-1,1)];[bar(w,x,y,at,o+.012,W_/n-.05,.022,.022,'black') for y in(y0+.025,y1-.025)]
        bar(w,c,lo-.025,at,.02,W_+.08,.03,.10,'alu')
    # where two windows meet: a thin steel post at the corner in place of the wall's edge
    for x,z,lo,hi in((XR,ZF,.70,2.45),(XL,ZF,.60,2.55)):B(.07,hi-lo,.07,(x-np.sign(x)*.02,(lo+hi)/2,z-.02),'black')
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.02,at,-.07,b-a+.02,.045,.17,'conc')
        for u in(a-.018,b+.018):bar(w,u,(lo+hi)/2,at,-.02,.036,hi-lo,.08,'black')
        bar(w,c,hi+.018,at,-.02,b-a+.07,.036,.08,'black')
    # the front door: a thin white slab over it on one red post, a strip of glass bricks at the side
    B(3.2,.14,1.62,(.10,2.62,ZF+.80),'white');B(3.26,.03,1.66,(.10,2.705,ZF+.80),'alu');t.lathe([(0,0),(.055,0),(.055,2.55),(0,2.55)],(1.52,0,5.50),16,'red' if 0 else 'black')
    t.steps(-1.1,.7,5.7,1,2,'conc');t.steps(1.8,4.6,-7.4,-1,2,'conc')
    for x,y,z,w in((-1.12,2.05,ZF,2),(1.02,1.0,0,9)):
        if w==2:B(.16,.16,.09,(x,y,z+.045),'black');t.lathe([(0,-.09),(.05,-.085),(.085,-.04),(.09,0),(.05,.075),(0,.09)],(x,y,z+.17),18,'glow' if 0 else 'white')
    # rails of thin steel tube: along the terrace, the balcony and the back
    def rail(p,q,y,h=.96,cap=True):
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);ry=0 if abs(p[1]-q[1])<.01 else pi/2;n=max(1,round(L/1.15));c=(p+q)/2
        for i in range(n+1):u=p+(q-p)*i/n;B(.034,h,.034,(u[0],y+h/2,u[1]),'black')
        for k,hh in enumerate((h,h*.80,h*.62,h*.44,h*.26,h*.10)):B(L+.03,.036 if k==0 else .018,.036 if k==0 else .018,(c[0],y+hh,c[1]),'black',ry=ry)
    rail((A-.05,ZF-.07),(XM-.06,ZF-.07),PT-.02,.80);rail((A-.07,ZF-.07),(A-.07,-.30),PT-.02,.80);rail((A-.07,-.27),(XM-.06,-.27),U,.98)
    x0,x1,z0,z1=XR,7.35,1.3,3.7;B(x1-x0,.16,z1-z0,((x0+x1)/2,U-.095,(z0+z1)/2),'white');rail((x0+.05,z0+.05),(x1-.05,z0+.05),U);rail((x1-.05,z0+.05),(x1-.05,z1-.05),U);rail((x0+.05,z1-.05),(x1-.05,z1-.05),U)
    # flat metal edge along every roof, a drain pipe, a small stack for the furnace
    for x0,x1,z0,z1,y in((XM,XR,ZB,ZF,RT),):
        for z in(z0+.07,z1-.07):B(x1-x0+.05,.035,.20,((x0+x1)/2,y+.012,z),'alu')
        for x in(x0+.07,x1-.07):B(.20,.035,z1-z0-.13,(x,y+.012,(z0+z1)/2),'alu')
    B(XM-XL+.02,.035,.20,((XL+XM)/2,PT+.012,ZF-.07),'alu');B(.20,.035,ZF-ZW,(XL+.07,PT+.012,(ZF+ZW)/2),'alu');B(XM-XL,.035,.20,((XL+XM)/2,PT+.012,ZW+.07),'alu')
    for x,z,h in((XM-.07,ZF-.12,PT),):pass
    t.lathe([(0,0),(.05,0),(.05,RT-GY-.1),(0,RT-GY-.1)],(XR+.07,GY,ZB+.16),10,'alu');[B(.05,.03,.12,(XR+.03,y,ZB+.16),'alu') for y in(.6,2.6,4.6)]
    B(.62,1.25,.52,(-4.9,U+.62,-1.9),'white');B(.70,.06,.60,(-4.9,U+1.27,-1.9),'alu');t.lathe([(0,0),(.11,0),(.11,.42),(.09,.42),(0,.40)],(-4.9,U+1.28,-1.9),14,'black')
    # one wall by the back door carries three plain panels of color
    for i,(y,h,m) in enumerate(((1.0,.0,'black'),)):pass
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.06,.014,(x+p)/2,.03,.007)
                x=k
REG=dict(n='Bauhaus house',model='Bauhaus house',style='Bauhaus',look=2,after='deco',heat='rad(WT)' if 0 else 'rad()',tp="[('bt_porc','#e8e8e4')]",ent=['hall',-.45,3.3,0],
 note='The Bauhaus was an art school in Germany from 1919 to 1933. Its teachers wanted plain, useful, well-made things that factories could turn out for everyone. Many homes, schools and chairs still follow its ideas.',
 hs=dict(sky='sky',yr=1926,sz='Large',d='White boxes, flat roofs and steel windows that turn the corner, after the ideas of the Bauhaus school in Germany. There is a studio full of north light, one of the first fitted kitchens, tube-steel furniture, a weaver’s bedroom and a roof terrace.'),
 lot="""n='Bauhaus house',D=18.0,gy=.45,dx=9.8,px=-.4,front=(-.4,6.4),drive=(-1.5,1.5),ground='lawn',yard='bauh',lab=9.2,letter='mdoor' if 0 else 'mblue',
  body=[(-6.14,-1.44,-3.14,4.34),(-1.44,6.14,-4.94,4.34)],flat=[(-1.5,1.7,4.3,5.7),(-1.2,6.14,-7.4,-4.9)],step=[(-1.1,.7,5.66,6.36,-.02,-.45),(1.8,4.6,-8.05,-7.35,-.45,-.02)],
  low=[],path=[(-.2,6.5),(-.2,5.2)],back=[(3.2,-8.8),(3.2,-7.4),(3.0,-5.6)],wstep=[(-1.25,.85,5.66,6.5),(1.65,4.75,-8.2,-7.3)],edge=[(-6.14,-1.44,-3.14,4.34),(-1.44,6.14,-4.94,4.34),(-1.6,1.8,4.3,5.8),(-1.3,6.2,-7.5,-4.9)],
  lamps=[(-1.12,4.55,2.05,.6)],park=[('car_classic',9.8,.6,'#2f3133',pi*0,.0)]""",
 yard="('binga',-6.75,-2.6,-P/2),('binre',-6.75,-1.8,-P/2),('binco',-6.75,-1.0,-P/2),('gmetr',-6.4,.6,-P/2),('acout',-4.6,-3.8,P)")
