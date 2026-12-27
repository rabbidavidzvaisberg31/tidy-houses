"""A luxury shelter under a lawn: a glass garden room on the street level, and below it a whole home with screens for windows, its own air, water, power and vegetables. Our own design."""
import numpy as np,make as K,vic
from math import pi
from ext import *
CON=(.52,.51,.49);OAK=(.46,.33,.21);TIL=(.60,.60,.58);G=0;V=-3.7;HH_=3.05;H0=2.8;GY=-.45;EXT=14;WOOD='black'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=V,h=HH_:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-9.4,9.4;X1,X2=-1.02,3.72;C,Z1,Z2,D=-8.4,-3.4,4.6,8.6
PLAN=dict(H=H0,tx=.085,u0=.73,hdri='je_gray_park',style='bunkr',rail='black',midrail=False,ground=1,gy=GY,lot=[0,0,9,8],path=[-1.6,0,8.6],foot=[0,.6,6,6],rooms=[
 R('garden','Garden room',-3.6,3.6,-3.0,4.4,CON,.3,G,H0),R('lobby','Stair lobby',-.90,3.60,Z1,Z2,OAK,.2),R('great','Great room',A,X1,Z1,Z2,OAK,.6),R('kitchen','Kitchen',A,-4.9,C,-3.52,TIL,.5),R('store','Food store',-4.78,-1.9,C,-3.52,CON,0),
 R('grow','Vegetable room',-1.78,2.0,C,-3.52,TIL,0),R('mech','Air, water and power room',2.12,5.7,C,-3.52,CON,0),R('bath','Bathroom',5.82,B_,C,-5.7,TIL,-.4),R('closet','Closet',5.82,B_,-5.58,-3.52,OAK,-.3),
 R('main','Main bedroom',X2,B_,Z1,1.4,OAK,-.6),R('spa','Water room',X2,B_,1.52,D,TIL,-.6),R('gym','Gym',-.90,3.60,4.72,D,CON,0),R('kids','Sleeping pods',-5.2,X1,4.72,D,OAK,.3),R('cinema','Movie room',A,-5.32,4.72,D,CON,.5),
 R('stoop','Front step',-2.8,-.4,4.54,6.2,CON,.1,G,2.6),R('patio','Back terrace',-3.0,1.6,-5.6,-3.14,CON,pi,G,2.6)],
 win=[(0,2,-.35,3.3,.25,2.45,1),(0,2,-3.4,-2.6,.25,2.45,1),(0,1,-.6,3.9,.25,2.45,1),(0,3,-2.4,3.6,.95,2.45,1),(0,0,1.0,3.2,.95,2.45,1)],
 doors=[(0,14,-2.15,-1.05,2.35),(0,15,-1.9,.1,2.35),(1,2,1.6,4.0,2.5),(2,3,-7.9,-6.4,2.4),(3,4,-6.2,-5.2,2.15),(4,5,-6.2,-5.3,2.15),(1,5,-.6,.35,2.15),(5,6,-6.2,-5.3,2.15),(6,8,-4.95,-4.1,2.1),(7,8,7.2,8.1,2.1),(8,9,7.2,8.1,2.15),(9,10,7.6,8.6,2.2),(10,11,5.4,6.3,2.15),(1,11,-.6,.35,2.15),(11,12,5.4,6.3,2.15),(12,13,5.4,6.3,2.15),(2,13,-7.9,-6.6,2.3)],
 out={14:(5,),15:(5,)},bare=[],sky=[],stairs=[dict(a=1,b=0,x0=2.45,x1=3.60,z0=-2.55,z1=2.75,ax=1,s=-1,n=20,well=[2.45,3.60,-2.55,2.45],rail=1,iron=1,mt='concr',frame='black')])
ZF,ZB,X=4.54,-3.14,3.74;RT=3.42;SP=5.6   # SP: how far the grassy banks spread to each side
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((2,-X,X,ZF),(0,-X,X,ZB),(1,ZB,ZF,-X),(3,ZB,ZF,X)):W(w,3,a,b,GY,-.02,at);W(w,0,a,b,-.02,RT-.42,at)
    # a deep roof slab that hangs out all round and carries a meadow
    a,b,c,d=-X-1.1,X+1.1,ZB-1.0,ZF+1.5
    for w,p,q,at in((2,a,b,d),(0,a,b,c),(1,c,d,a),(3,c,d,b)):W(w,1,p,q,RT-.42,RT,at)
    s.PL.append((EXT,21,(a,RT-.42,c),(1,0,0),(0,0,1),b-a,d-c,(0,-1,0),COL[1],[]))
    s.PL.append((EXT,22,(a+.22,RT-.10,c+.22),(1,0,0),(0,0,1),b-a-.44,d-c-.44,(0,1,0),(.20,.32,.10),[]))
    for w,p,q,at in((2,a+.22,b-.22,c+.22),(0,a+.22,b-.22,d-.22),(3,c+.22,d-.22,a+.22),(1,c+.22,d-.22,b-.22)):W(w,1,p,q,RT-.10,RT,at)
    for w,p,q,at in((2,-2.8,-.4,6.2),(1,ZF,6.2,-2.8),(3,ZF,6.2,-.4),(0,-3.0,1.6,-5.6),(1,-5.6,ZB,-3.0),(3,-5.6,ZB,1.6)):W(w,3,p,q,GY,-.03,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;a,b,c,d=-X-1.1,X+1.1,ZB-1.0,ZF+1.5
    for w,u0,u1,lo,hi,at in wins:
        W_=u1-u0;H_=hi-lo;q=(u0+u1)/2;m=(lo+hi)/2;glass.append((w,u0,u1,lo,hi,at-(.09 if w>1 else -.09)));n=max(1,round(W_/1.15))
        for u in np.linspace(u0+.02,u1-.02,n+1):bar(w,u,m,at,-.075,.036,H_,.06,'black')
        for y in(lo+.02,hi-.02):bar(w,q,y,at,-.075,W_,.04,.06,'black')
        bar(w,q,lo-.025,at,.02,W_+.08,.03,.10,'steel')
    for w,u0,u1,lo,hi,at in doors:
        q=(u0+u1)/2;bar(w,q,lo-.02,at,-.07,u1-u0+.02,.045,.17,'conc')
        for u in(u0-.018,u1+.018):bar(w,u,(lo+hi)/2,at,-.02,.036,hi-lo,.08,'black')
        bar(w,q,hi+.018,at,-.02,u1-u0+.07,.036,.08,'black')
    for x in(a+.35,b-.35):
        for z in(c+.35,d-.35):t.lathe([(0,0),(.075,0),(.075,RT-.42-GY),(0,RT-.42-GY)],(x,GY,z),14,'steel')
    for x,y in((a,0),(b,0)):B(.05,.05,d-c+.06,(x,RT+.02,(c+d)/2),'steel')
    for z in(c,d):B(b-a+.06,.05,.05,((a+b)/2,RT+.02,z),'steel')
    rnd=np.random.RandomState(8)
    for i in range(420):   # long grass and meadow flowers on the roof
        x,z=rnd.uniform(a+.35,b-.35),rnd.uniform(c+.35,d-.35);h=rnd.uniform(.10,.30);k=i%9;B(.012,h,.012,(x,RT-.10+h/2,z),'mgreen',ry=rnd.uniform(0,3));k in(0,4,7) and B(.05,.03,.05,(x,RT-.10+h,z),('mred','white','brass')[(k>0)+(k>4)],ry=rnd.uniform(0,1.5))
    t.steps(-2.3,-.9,6.2,1,2,'conc');t.steps(-1.6,.2,-5.6,-1,2,'conc')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.08,.016,(x+p)/2,.04,.008)
                x=k
REG=dict(n='Underground house',model='Underground luxury bunker',style='Underground',look=2,after='sovi',heat='rad()',tp="[('bt_hold',None)]",ent=['garden',-1.6,3.7,0],
 note='A few meters down, the earth keeps almost the same temperature all year, cool in summer and mild in winter. People have used that for thousands of years, in cave homes from Cappadocia to southern Tunisia.',
 hs=dict(sky='sky2',yr=2024,sz='Extra large',d='Only a glass garden room shows on the lawn. A stair leads down to a whole hidden home: a great room with glowing screens for windows, a vegetable room under pink light, a food store, a movie room, sleeping pods, a gym, a water room with a hot tub, and a room of machines that make air, water and power.'),
 lot="""n='Underground house',D=18.2,gy=.45,dx=9.2,px=-1.6,front=(-1.6,7.0),drive=(-.5,1.5),ground='lawn',yard='bunkr',lab=6.4,letter='mblue',
  body=[(-3.74,3.74,-3.14,4.54)],flat=[(-2.8,-.4,4.5,6.2),(-3.0,1.6,-5.6,-3.1)],step=[(-2.3,-.9,6.16,6.86,-.02,-.45),(-1.6,.2,-6.26,-5.56,-.45,-.02)],low=[],
  path=[(-1.6,7.1),(-1.6,5.4)],back=[(-.7,-7.0),(-.7,-5.6),(-.9,-4.2)],wstep=[(-2.45,-.75,6.1,7.0),(-1.75,.35,-6.4,-5.5)],edge=[(-3.74,3.74,-3.14,4.54),(-2.9,-.3,4.5,6.3),(-3.1,1.7,-5.7,-3.1)],
  lamps=[(-2.55,4.62,2.05,.6)],park=[('car_classic',9.2,-.1,'#4a5a50',pi*0,.0)]""",
 yard="('binga',4.6,-1.8,P/2),('binre',4.6,-1.0,P/2),('acout',4.7,.8,P/2)")
