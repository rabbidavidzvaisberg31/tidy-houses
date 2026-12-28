"""A split-level of 1958: half a flight up to the bedrooms, half a flight down to the garage and the family room, and a front door in between. Our own design."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from mobil import rail_,srail_
OAK=(.58,.44,.28);TIL=(.62,.60,.54);CON=(.50,.50,.48);DRC=(.27,.265,.25);TER=(.55,.50,.45);G=0;L_=-1.06;U=1.40;H1,HL,HU=2.6,2.3,2.35;GY=-1.10;EXT=16;WOOD='oak'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-8.2,7.7;ZA,ZC=-4.2,4.0;ZD,ZE=-4.6,4.5;S0,S1=.06,1.96
PLAN=dict(H=H1,tx=.08,u0=.73,hdri='je_gray_park',style='splt',rail='black',ground=1,gy=GY,lot=[0,0,10.6,9.4],path=[-1.5,0,8.4],foot=[0,0,9.0,6.6],rooms=[
 R('living','Living room',A,-.06,-1.16,ZC,OAK,.5),R('kitchen','Kitchen',-4.0,-.06,ZA,-1.28,TIL,0),R('dining','Dining room',A,-4.12,ZA,-1.28,OAK,.3),
 R('stairs','Stairs',S0,S1,-1.1,1.1,OAK,-pi/2,L_,U+HU-L_),
 R('lower','Lower hall',S1+.12,3.88,-1.1,1.1,TIL,0,L_,HL),R('rec','Family room',S0,B_,ZD,-1.22,TIL,.4,L_,HL),R('mech','Laundry room',S0,3.88,1.22,ZE,CON,.3,L_,HL),R('garage','Garage',4.0,B_,-1.1,ZE,CON,pi,L_,HL),
 R('landing','Upstairs hall',S1+.12,5.0,-1.1,1.1,OAK,pi/2,U,HU),R('main','Main bedroom',S0,4.06,1.22,ZE,OAK,.4,U,HU),R('two','Second bedroom',4.18,B_,1.22,ZE,OAK,-.4,U,HU),R('three','Third bedroom',3.9,B_,ZD,-1.22,OAK,pi-.4,U,HU),R('bath','Pink bathroom',S0,3.78,ZD,-1.22,TIL,pi+.4,U,HU),R('closet','Walk-in closet',5.12,B_,-1.1,1.1,OAK,-pi/2,U,HU),
 R('stoop','Front step',-3.0,-.2,ZC+.14,5.5,CON,.1,G,2.4),R('patio','Patio',.4,7.4,-8.2,ZD-.14,DRC,pi-.3,L_,2.3),R('apron','Driveway',4.1,7.6,ZE+.14,6.1,DRC,.1,L_,2.3)],
 win=[(0,2,-7.5,-3.9,.45,2.25,3),(0,1,.6,2.6,.95,2.25,2),(1,0,-2.9,-1.3,1.12,2.1,2),(2,0,-7.2,-5.1,.85,2.2,2),(2,1,-3.4,-2.0,.95,2.2,1),
  (5,0,5.4,7.0,.85,1.95,2),(5,3,-3.6,-2.2,1.1,1.9,1),(6,2,1.0,2.6,1.25,1.95,2),(7,3,.6,1.5,1.3,1.9,1),
  (9,2,1.0,3.2,.85,2.0,2),(10,2,4.9,7.0,.85,2.0,2),(10,3,2.2,3.4,1.15,2.0,1),(11,0,4.9,6.7,.85,2.0,2),(11,3,-3.6,-2.4,1.15,2.0,1),(12,0,1.4,2.4,1.25,2.0,1),(13,3,-.4,.4,1.35,1.95,1)],
 doors=[(0,1,-1.35,-.45,2.1),(0,2,-7.3,-4.9,2.2),(1,2,-3.6,-2.7,2.1),(3,4,.05,1.0,2.05),(4,5,2.4,3.3,2.05),(4,6,2.9,3.72,2.05),(4,7,.05,.87,2.05),
  (8,9,3.0,3.8,2.05),(8,10,4.22,4.95,2.05),(8,11,4.1,4.9,2.05),(8,12,2.3,3.05,2.05),(8,13,-.4,.4,2.05),(0,14,-1.95,-1.0,2.12),(5,15,2.2,4.0,2.05),(7,16,4.35,7.35,2.1)],
 over=[(0,3,-1.04,1.04,G,2.28,1),(3,8,-1.04,-.05,U,U+2.05,1)],out={14:(5,),15:(5,),16:(5,)},bare=[],sky=[],
 stairs=[dict(a=3,b=8,x0=S0,x1=S1,z0=-1.09,z1=-.02,ax=0,s=1,n=7,ys=[G,U],frame='black',mt='oak'),dict(a=3,b=0,x0=S0,x1=1.32,z0=.02,z1=1.09,ax=0,s=-1,n=5,ys=[L_,G],frame='black',mt='oak')])
# an unfinished basement under the living room, the dining room and the kitchen: bare concrete, open joists
BY,BH=-2.78,2.50
PLAN['rooms'].append(R('base','Unfinished basement',A,-.06,ZA,ZC,CON,-.6,BY,BH))
PLAN['stairs'].append(dict(a=17,b=0,x0=-4.60,x1=-1.50,z0=-1.16,z1=-.20,ax=0,s=1,n=12,well=[-4.18,-1.50,-1.16,-.20],rail=1,frame='pine',tread='pine'))
XA,XB=A-.14,B_+.14;ZF1,ZB1=ZC+.14,ZA-.14;ZF2,ZB2=ZE+.14,ZD-.14;EV1,EV2=H1+.14,U+HU+.14;SG1,SG2=.20,.26;OV=.55;YM=U-.13
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;b=-.06
    # the low wing: boards on a brick base
    for w,p,q,at in((2,XA,.0,ZF1),(1,ZB1,ZF1,XA),(0,XA,.0,ZB1)):W(w,1,p,q,GY-.02,b,at);W(w,0,p,q,b,EV1,at)
    s.gable_x(XA,-OV,ZB1,ZF1,EV1,SG1,OV,OV,walls=(1,),mat=0)
    # the tall wing: brick below, boards above
    for w,p,q,at in((2,0,XB,ZF2),(1,ZB2,ZB1,.0),(1,ZF1,ZF2,.0),(0,0,XB,ZB2),(3,ZB2,ZF2,XB)):W(w,1,p,q,GY-.02,YM,at);W(w,0,p,q,YM,EV2,at)
    W(1,0,ZB1,ZF1,EV1-.02,EV2,.0)
    s.gable_z(0,XB,ZB2,ZF2,EV2,SG2,OV,OV,mat=0)
    # the front step
    for w,p,q,at in((2,-3.1,-.1,5.5),(1,ZF1,5.5,-3.1),(3,ZF1,5.5,-.1)):W(w,1,p,q,GY-.02,-.05,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at);pic=W>3
        for q in(a-.045,b+.045):bar(w,q,(lo+hi)/2,at,.018,.09,hi-lo+.18,.036)
        for q in(lo-.045,hi+.045):bar(w,c,q,at,.018,W+.18,.09,.036)
        if pic:   # the picture window: one great pane, a narrow one with bars at each side
            for q in(-1,1):
                bar(w,c+q*(W/2-.62),(lo+hi)/2,at,-.066,.07,hi-lo,.05);[bar(w,c+q*(W/2-.31),lo+(hi-lo)*k/4,at,-.066,.60,.03,.036) for k in(1,2,3)]
        else:
            n=max(1,round(W/1.0))
            for i in range(1,n):bar(w,a+W*i/n,(lo+hi)/2,at,-.066,.06,hi-lo,.04)
            for k in(1,2):
                if hi-lo>.8:bar(w,c,lo+(hi-lo)*k/3,at,-.066,W,.026,.034)
        if w==2 and lo>U+.5:   # shutters that do not close, and are the wrong width
            for q in(a-.27,b+.27):
                bar(w,q,(lo+hi)/2,at,.02,.34,hi-lo+.16,.035,'black');[bar(w,q,lo+(hi-lo)*(k+.5)/9,at,.040,.26,.05,.012,'black') for k in range(9)]
    for w,a,b,lo,hi,at in doors:
        gar=b-a>2.5
        for q in(a-.05,b+.05):bar(w,q,(lo+hi)/2,at,.02,.10,hi-lo,.04)
        bar(w,(a+b)/2,hi+.05,at,.02,b-a+.20,.10,.04);bar(w,(a+b)/2,lo-.021,at,-.07,b-a+.02,.05,.17,'conc')
    # floor boards' edge between brick and siding
    for w,p,q,at,y in((2,XA,-.0,ZF1,b0),(1,ZB1,ZF1,XA,b0),(0,XA,0,ZB1,b0),(2,0,XB,ZF2,YM),(1,ZB2,ZB1,0,YM),(1,ZF1,ZF2,0,YM),(0,0,XB,ZB2,YM),(3,ZB2,ZF2,XB,YM)):bar(w,(p+q)/2,y,at,.012,q-p,.10,.03)
    # eaves and gutters
    cz=(ZB1+ZF1)/2;hw=(ZF1-ZB1)/2;ry=EV1+hw*SG1;gr=hw+OV;t.rakex(cz,gr,ry+.03,SG1,XA-OV+.02,w=.20)
    for q in(1,-1):B(OV-XA,.18,.05,((XA-OV)/2,ry-gr*SG1-.07,cz+q*(gr-.01)))
    cx=XB/2;hx=XB/2;r2=EV2+hx*SG2;g2=hx+OV
    for z in(ZF2+OV-.02,ZB2-OV+.02):t.rake(cx,g2,r2+.03,SG2,z,w=.20)
    for q in(1,-1):B(.05,.18,ZF2-ZB2+2*OV,(cx+q*(g2-.01),r2-g2*SG2-.07,0-.05))
    B(1.3,.62,.05,(cx,r2-.72,ZF2+.02),'black');[B(1.22,.03,.05,(cx,r2-1.0+.095*i,ZF2+.04)) for i in range(7)]
    # a brick chimney, wide and low, where the two halves meet
    B(.62,2.8,1.5,(-.31,EV1+1.42,-2.6),'brickt');B(.74,.09,1.62,(-.31,EV1+2.84,-2.6),'conc');[t.lathe([(0,0),(.12,0),(.10,.28),(0,.28)],(-.31,EV1+2.88,z),12,'mterra') for z in(-2.95,-2.25)]
    # the front step: thin iron posts with a zigzag, a planter, steps with rails
    B(3.16,.14,1.85,(-1.60,2.52,ZF1+.92));B(3.2,.05,1.95,(-1.61,2.61,ZF1+.95),'black')
    for x in(-2.95,-.25):
        for d in(-.09,.09):B(.03,2.45,.03,(x+d,1.225,5.36),'black')
        for i in range(9):B(.02,.30,.02,(x,.18+.26*i,5.36),'black',rz=(.68 if i%2 else -.68))
    n=6;ri=-GY/(n+.0);x0,x1=-2.15,-.85;z=5.5
    for i in range(n-1):y=-ri*(i+1);B(x1-x0,.05,.32,((x0+x1)/2,y-.025,z+.15+.29*i),'conc');B(x1-x0-.02,y-GY,.29,((x0+x1)/2,(y+GY)/2-.03,z+.145+.29*i),'brickt')
    for x in(x0+.03,x1-.03):srail_(B,x,z,1,GY,.29*5+.1,'black')
    rail_(B,-2.95,x0+.03,1,5.44,0,'black');rail_(B,x1-.03,-.25,1,5.44,0,'black');rail_(B,ZF1+.06,5.40,0,-2.95,0,'black');rail_(B,ZF1+.06,5.40,0,-.25,0,'black')
    B(3.0,.42,.52,(-5.7,GY+.21,ZF1+.27),'brickt');B(2.8,.06,.36,(-5.7,GY+.42,ZF1+.27),'soil')
    # garage: a round-cornered hood of light, house number plate; back lamp
    for x in(4.18,7.52):B(.12,.26,.14,(x,L_+1.95,ZF2+.09),'black');B(.09,.17,.10,(x,L_+1.95,ZF2+.12),'white')
    B(.10,.22,.12,(-.72,1.75,ZF1+.07),'black');B(.08,.15,.09,(-.72,1.74,ZF1+.10),'white')
    t.lathe([(0,0),(.04,0),(.04,EV2-GY),(0,EV2-GY)],(XB+.055,GY,ZF2-.25),8,'white');t.lathe([(0,0),(.04,0),(.04,EV1-GY),(0,EV1-GY)],(XA-.055,GY,ZF1-.25),8,'white')
b0=-.06
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    m=g((17,4),'pine');wx0,wx1,wz0,wz1=PLAN['stairs'][-1]['well'];top=BY+BH   # the joists of the floor above, the beam they rest on and its posts
    for x in np.arange(A+.20,-.10,.406):
        for a,b in([(ZA,ZC)] if not wx0-.03<x<wx1+.03 else [(ZA,wz0-.05),(wz1+.05,ZC)]):vic.bx(m,'pine',.04,.20,b-a,(x,top-.10,(a+b)/2),r=.002,seg=.5)
    for x in(wx0-.04,wx1+.04):vic.bx(m,'pine',.08,.20,wz1-wz0+.18,(x,top-.10,(wz0+wz1)/2),r=.002,seg=.5)
    for z in(wz0-.03,wz1+.03):vic.bx(m,'pine',wx1-wx0,.20,.04,((wx0+wx1)/2,top-.10,z),r=.002,seg=.5)
    k=g((17,4),'steel');zb=1.35
    for y,w,h in((-.206,.12,.012),(-.394,.12,.012),(-.30,.010,.19)):vic.bx(k,'steel',-.06-A-.02,h,w,((A-.06)/2,top+y,zb),r=.002,seg=.5)
    for x in(-6.2,-4.1,-2.0):
        P,F,U_=K.lathe([(.045,.012),(.045,BH-.405)],20);k.add('steel',P+np.array([x,BY,zb]),F,U_)
        for y in(BY+.006,top-.404):vic.bx(k,'steel',.20,.012,.20,(x,y,zb),r=.002,seg=.5)
    for r,q in enumerate(RMS):
        if r in OUT or q[0] in('garage','stairs','mech','base'):continue
        x0,x1,z0,z1=q[2:6]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[])+[(-1.12,1.12)]*((r,w) in((0,3),))+[(-1.12,.03)]*((r,w)==(8,1)))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.085,.014,(x+p)/2,.0425,.006)
                x=max(x,k)
REG=dict(n='Split-level house',model='Split-level',style='Fifties',look=2,after='eigh',heat="one(('regis',None))",tp="[('bt_hold',None)]",ent=['living',-1.5,3.3,0],
 note='A split-level fits a big house on a small lot by stacking the bedrooms over the garage. The price is stairs: in this house you are always half a flight away from where you want to be.',
 hs=dict(sky='sky',yr=1958,sz='Large',d='The front door opens halfway: seven steps up to three bedrooms and a pink bathroom, six steps down to the family room, the furnace and the garage. Picture window in front, shutters that never close.'),
 lot="""n='Split-level house',D=18.0,gy=1.10,dx=5.85,px=-1.5,front=(-1.5,7.2),drive=(6.2,1.75),ground='lawn',yard='splt',lab=8.6,letter='white',
  body=[(-8.34,0,-4.34,4.14),(0,7.84,-4.74,4.64)],flat=[(-3.1,-.1,4.1,5.5)],step=[(.4,7.4,-8.2,-4.7,-1.06,-1.06),(4.1,7.6,4.6,6.1,-1.06,-1.06),(-2.15,-.85,5.48,7.0,-.02,-1.10)],
  low=[(-3.0,-2.12,5.38,5.5,0,1.0),(-.88,-.2,5.38,5.5,0,1.0),(-3.0,-2.9,4.14,5.5,0,1.0),(-.3,-.2,4.14,5.5,0,1.0),(-2.17,-2.07,5.5,7.0,-1.1,.9),(-.93,-.83,5.5,7.0,-1.1,.9)],path=[(-1.5,7.2),(-1.5,6.0)],back=[(3.1,-9.0),(3.1,-7.6),(3.1,-5.6)],wstep=[(-2.3,-.7,5.5,7.1)],edge=[(-8.36,.02,-4.36,4.16),(-.02,7.86,-4.76,4.66),(-3.15,-.05,4.1,5.55)],
  lamps=[(4.18,4.80,.95,.5),(7.52,4.80,.95,.5),(-.72,4.3,1.75,.5)],park=[]""",
 yard="")
