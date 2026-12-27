"""A coffee farmhouse of about 1890 in the hills of Colombia: white earthen walls with a painted band at the foot, a deep wooden gallery on two floors with rails of crossed bars in bright colors, a wide roof of clay tile, a patio behind for drying coffee. Our own design in the manner of the region."""
import numpy as np,make as K,vic
from math import pi
from ext import *
WD=(.42,.28,.18);TER=(.45,.26,.17);TIL=(.60,.56,.50);CEM=(.52,.50,.46);G=0;U=2.98;H1,H2=2.75,2.6;GY=-.45;EXT=17;WOOD='pine'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-6.4,6.4,-4.2,3.0;HL,HR=-1.38,1.38
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='finca',rail='pine',ground=1,gy=GY,lot=[0,0,9.4,8.4],path=[0,0,8.2],foot=[0,-.6,7.6,6.8],rooms=[
 R('hall','Hall',HL,HR,C,D,WD,0),R('sala','Sitting room',A,-1.5,-.5,D,WD,.6),R('dining','Dining room',1.5,B_,-.2,D,WD,-.6),R('kitchen','Kitchen',1.5,B_,C,-.32,TER,-.5),R('coffee','Coffee room',A,-3.4,C,-.62,CEM,.5),R('bath','Bathroom',-3.28,-1.5,C,-2.4,TIL,.5),R('mech','Furnace and laundry room',-3.28,-1.5,-2.28,-.62,CEM,.5),
 R('landing','Upstairs hall',HL,HR,C,D,WD,0,U,H2),R('main','Main bedroom',A,-1.5,-.5,D,WD,.6,U,H2),R('two','Back bedroom',A,-3.4,C,-.62,WD,.6,U,H2),R('bathu','Upstairs bathroom',-3.28,-1.5,C,-2.4,TIL,.5,U,H2),R('closet','Closet',-3.28,-1.5,-2.28,-.62,WD,.5,U,H2),R('three','Corner bedroom',1.5,B_,-.2,D,WD,-.6,U,H2),R('music','Music and weaving room',1.5,B_,C,-.32,WD,-.5,U,H2),
 R('porch','Front gallery',A-.14,B_+.14,D+.14,4.92,WD,.2,G,2.62),R('patio','Coffee patio',A,1.0,-8.0,C-.14,CEM,pi-.3,G,2.6),R('balc','Upstairs gallery',A-.14,B_+.14,D+.14,4.92,WD,.2,U,H2),R('stoop','Kitchen step',2.4,4.4,-5.5,C-.14,TER,pi,G,2.6)],
 win=[(1,2,-6.0,-5.1,.75,2.05,2),(1,1,.7,1.7,.75,2.05,2),(2,2,5.0,5.9,.75,2.05,2),(2,3,.9,1.9,.75,2.05,2),(3,3,-3.3,-2.1,1.08,2.05,2),(3,0,5.0,6.0,1.08,2.05,2),(4,1,-3.0,-1.9,.95,2.05,2),(5,0,-2.8,-2.1,1.25,2.05,1),(4,0,-6.1,-5.5,1.2,2.05,1),
  (8,2,-6.0,-5.1,.72,2.05,2),(8,1,.7,1.7,.72,2.05,2),(12,2,5.0,5.9,.72,2.05,2),(12,3,.9,1.9,.72,2.05,2),(13,3,-3.0,-1.8,.72,2.05,2),(13,0,3.3,4.5,.72,2.05,2),(9,1,-3.0,-1.9,.72,2.05,2),(9,0,-5.4,-4.4,.72,2.05,2),(10,0,-2.8,-2.1,1.25,2.05,1),(7,0,-.7,.3,.72,2.05,2)],
 doors=[(0,1,.5,1.9,2.1),(0,2,1.65,2.75,2.1),(0,3,-3.95,-3.0,2.1),(0,6,-1.9,-1.1,2.05),(0,5,-3.75,-2.95,2.05),(1,4,-5.4,-4.5,2.1),(2,3,4.4,5.3,2.1),(0,14,-.5,.5,2.12),(1,14,-3.6,-2.5,2.12),(2,14,2.7,3.8,2.12),(0,15,-1.05,-.2,2.08),(4,15,-5.1,-4.2,2.08),(3,17,2.7,3.6,2.08),
  (7,8,.7,1.5,2.05),(7,11,-1.9,-1.1,2.05),(7,10,-3.75,-2.95,2.05),(8,9,-5.4,-4.6,2.05),(7,12,1.6,2.4,2.05),(7,13,-3.95,-3.15,2.05),(7,16,-.5,.5,2.1),(8,16,-3.6,-2.5,2.1),(12,16,2.7,3.8,2.1)],
 out={14:(5,),15:(5,),16:(5,),17:(5,)},bare=[],sky=[],stairs=[dict(a=0,b=7,x0=.42,x1=HR,z0=-2.75,z1=1.25,ax=1,s=-1,n=15,well=[.42,HR,-2.75,.75],rail=1)])
XL,XR=A-.14,B_+.14;ZB,ZF,ZG=C-.14,D+.14,4.92;EV=U+H2+.10;SL=.44;BN=.82
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((0,XL,XR,ZB),(1,ZB,ZF,XL),(2,XL,XR,ZF),(3,ZB,ZF,XR)):W(w,3,a,b,GY,BN,at);W(w,0,a,b,BN,EV,at)
    s.hip(XL-.62,XR+.62,ZB-.62,ZG+.40,EV-.10,SL)
    for w,a,b,at in((2,XL,XR,ZG),(1,ZF,ZG,XL),(3,ZF,ZG,XR),(0,XL+.14,1.0,-8.0),(1,-8.0,ZB,XL+.14),(3,-8.0,ZB,1.0),(0,2.4,4.4,-5.5),(1,-5.5,ZB,2.4),(3,-5.5,ZB,4.4)):W(w,3,a,b,GY,-.03,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar   # 'trenc' first color, 'ext' second color, 'white'
    def leafs(w,c,W,lo,hi,at,o=.045):   # a pair of shutters folded open, a sunk panel and a small star of slots in each
        for e in(-1,1):
            sw=W/2;x=c+e*(W/2+.13+sw/2);m=(lo+hi)/2;h=hi-lo;bar(w,x,m,at,.022,sw,h,.032,'trenc')
            for v,k in((-.27,.36),(.27,.36)):bar(w,x,m+v*h,at,.044,sw-.12,h*k,.014,'ext');bar(w,x,m+v*h,at,.054,sw-.22,h*k-.10,.010,'trenc')
            bar(w,x,m,at,.044,.11,.11,.014,'ext',**(dict(rz=pi/4) if w in(0,2) else {}))
    for w,a,b,lo,hi,at in wins:
        W=b-a;c=(a+b)/2;t.sash(glass,w,a,b,lo,hi,at);bar(w,c,(lo+hi)/2,at,-.066,.045,hi-lo,.036)
        for k in(1,2):bar(w,c,lo+(hi-lo)*k/3,at,-.068,W,.022,.025)
        for q in(a-.06,b+.06):bar(w,q,(lo+hi)/2,at,.02,.12,hi-lo+.02,.06,'ext')
        bar(w,c,hi+.075,at,.03,W+.36,.15,.075,'ext');bar(w,c,hi+.165,at,.05,W+.44,.035,.12,'trenc');bar(w,c,lo-.05,at,.05,W+.28,.07,.13,'ext')
        if W>.8:leafs(w,c,W,lo,hi,at)
        if w==2:   # little rails of turned bars low in the front windows
            for u in np.arange(a+.06,b,.115):bar(w,u,lo+.24,at,.05,.026,.44,.026,'trenc')
            bar(w,c,lo+.47,at,.05,W+.06,.035,.045,'ext')
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2
        for q in(a-.07,b+.07):bar(w,q,(lo+hi)/2,at,.02,.14,hi-lo,.07,'ext')
        bar(w,c,hi+.09,at,.03,b-a+.44,.18,.09,'ext');bar(w,c,hi+.195,at,.05,b-a+.52,.04,.13,'trenc');bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17,'pine')
        if w==2:   # a fan of sawn wood over the front doors
            for i in range(-3,4):bar(w,c+i*(b-a)/8,hi+.27+.05*(3-abs(i)),at,.035,.07,.12+.10*(3-abs(i)),.03,'trenc' if i%2 else 'ext')
    px=[XL+.07,-4.15,-1.95,1.95,4.15,XR-.07];zp=ZG-.09
    B(XR-XL+.02,.16,.12,(0,U-.13,ZG-.02),'trenc');B(XR-XL,.05,ZG-ZF,(0,U-.235,(ZF+ZG)/2),'pine')
    for x in np.arange(XL+.3,XR,.60):B(.09,.13,ZG-ZF+.10,(x,U-.14,(ZF+ZG)/2+.04),'pine')
    def post(x,y,h):   # a square post with a stepped foot, chamfered middle and a bracket on each side
        B(.15,.30,.15,(x,y+.15,zp),'trenc');B(.12,h-.30,.12,(x,y+(h+.30)/2-.01,zp),'trenc');B(.17,.04,.17,(x,y+.31,zp),'ext');B(.17,.05,.17,(x,y+h-.42,zp),'ext')
        for e in(-1,1):
            if XL<x+e*.3<XR:
                for k,(l,hh) in enumerate(((.46,.075),(.32,.075),(.18,.075))):B(l,hh,.07,(x+e*l/2,y+h-.05-.075*k,zp),('ext','trenc','ext')[k])
    for x in px:post(x,0,U-.24);post(x,U,EV-U-.16)
    B(XR-XL+.06,.15,.14,(0,EV-.10,zp),'ext')
    for x in(XL+.07,XR-.07):B(.12,.15,ZG-ZF,(x,EV-.10,(ZF+ZG)/2),'ext')
    def rail(p,q,y):   # crossed bars between two rails, each panel with a diamond in the second color
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);al=abs(p[1]-q[1])<.01;ry=0 if al else pi/2;P=lambda u:(p+(q-p)*u)
        for h,m,s_ in((.98,'ext',.085),(.80,'trenc',.045),(.12,'trenc',.055)):c=P(.5);B(L,.05,s_,(c[0],y+h,c[1]),m,ry=ry)
        n=max(1,round(L/.62));l=L/n
        for i in range(n+1):
            c=P(i/n);B(.05,.90,.05,(c[0],y+.50,c[1]),'trenc',ry=ry)
        for i in range(n):
            c=P((i+.5)/n);h=.63;d=np.hypot(l-.05,h);a=np.arctan2(h,l-.05);kw=lambda e:dict(rz=e*a) if al else dict(rx=e*a)
            for e in(-1,1):B(*((d,.036,.030) if al else (.030,.036,d)),(c[0],y+.46,c[1]),'ext',**(dict(rz=e*a) if al else dict(rx=e*a)))
            B(*((.15,.15,.042) if al else (.042,.15,.15)),(c[0],y+.46,c[1]),'trenc',**(dict(rz=pi/4) if al else dict(rx=pi/4)))
            for u in(-.25,.25):c2=P((i+.5+u)/n);B(.028,.66,.028,(c2[0],y+.46,c2[1]),'trenc',ry=ry)
            for u in(.17,.5,.83):c3=P((i+u)/n);B(*((.05,.05,.035)),(c3[0],y+.89,c3[1]),'ext',ry=ry)
    for a,b in zip(px,px[1:]):rail((a+.06,zp),(b-.06,zp),U);(b<0 or a>0) and rail((a+.06,zp),(b-.06,zp),0)
    for x in(XL+.07,XR-.07):[rail((x,ZF+.03),(x,zp-.06),y) for y in(0,U)]
    # flower baskets hang between the posts
    G_=g(EXT,'soil')
    for a,b in zip(px,px[1:]):
        for y in(U-.24,EV-.16):
            x=(a+b)/2;t.lathe([(0,0),(.09,.01),(.14,.07),(.155,.14),(.14,.14),(0,.12)],(x,y-.62,zp),12,'terra');[B(.008,.47,.008,(x+e*.07,y-.24,zp),'black',rz=e*.28) for e in(-1,1)]
    # eaves: rafters' tails and boards under them
    for x in np.arange(XL-.4,XR+.45,.55):B(.075,.11,.62,(x,EV-.10-.12,ZG+.16),'pine',rx=np.arctan(SL));B(.075,.11,.62,(x,EV-.10-.0,ZB-.34),'pine',rx=-np.arctan(SL))
    for z in np.arange(ZB-.3,ZG+.3,.55):
        for e in(-1,1):B(.62,.11,.075,(e*(XR+.34),EV-.10,z),'pine',rz=-e*np.arctan(SL))
    t.steps(-.9,.9,ZG,1,2,'stonef');t.steps(-3.3,-1.9,-8.0,-1,2,'stonef');t.steps(2.8,4.0,-5.5,-1,2,'stonef')
    # the drying patio: a low curb and a small roof on rails that rolls over the beans when it rains
    for x0,x1,z0,z1 in((XL+.14,-3.4,-7.98,-7.84),(-1.8,1.0,-7.98,-7.84)):B(x1-x0,.10,.12,((x0+x1)/2,.05,(z0+z1)/2),'white')
    for w,c,at,y in((2,-.78,ZF,1.75),(2,.78,ZF,1.75),(0,-.62,ZB,2.25) if 0 else (0,.10,ZB,1.75),(2,-.78,ZF,U+1.75)):p=t.pt(w,c,y,at,.12);B(.13,.20,.13,p,'black');B(.18,.03,.18,(p[0],y+.12,p[2]),'black');B(.03,.03,.12,t.pt(w,c,y+.16,at,.06),'black')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];fine=n not in('mech','bath','bathu','closet','coffee')
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.14,.022,(x+p)/2,.07,.011)
                x=k
        if fine or n=='coffee':
            m=g((r,4),'pine');Xr,Zr=x1-x0,z1-z0;al=Xr>=Zr;L=Xr if al else Zr;N=max(3,round(L/.62))
            for i in range(N):
                u=(x0 if al else z0)+L*(i+.5)/N;vic.bx(m,'pine',*((.10,.12,Zr) if al else (Xr,.12,.10)),((u,y+h-.06,(z0+z1)/2) if al else ((x0+x1)/2,y+h-.06,u)))
REG=dict(n='Coffee farmhouse',model='Colombian coffee farmhouse',style='Coffee farm',look=10,after='spanish',heat='AC',tp="[('bt_wood',None)]",ent=['hall',0,2.4,0],
 note='In the coffee hills of Colombia every village paints its doors, rails and shutters in its own bright mix of colors. The deep wooden galleries keep off both sun and rain, so people live half outdoors.',
 hs=dict(sky='sky2',yr=1890,sz='Large',d='A farmhouse from the coffee hills of Colombia, white with bright doors and a deep wooden gallery on both floors. There is a hammock outside every bedroom, a room for roasting coffee, a weaving loom upstairs, and a patio behind where the beans dry in the sun.'),
 lot="""n='Coffee farmhouse',D=18.4,gy=.45,dx=10.0,px=0,front=(0,5.85),drive=(-1.5,1.5),ground='lawn',yard='finca',lab=9.4,letter='mred',
  body=[(-6.54,6.54,-4.34,3.14)],flat=[(-6.54,6.54,3.1,4.92),(-6.4,1.0,-8.0,-4.3),(2.4,4.4,-5.5,-4.3)],step=[(-.9,.9,4.88,5.6,-.02,-.45),(-3.3,-1.9,-8.65,-7.95,-.45,-.02),(2.8,4.0,-6.15,-5.45,-.45,-.02)],
  low=[(-6.54,-2.0,4.74,4.92,0,1.),(2.0,6.54,4.74,4.92,0,1.),(-6.54,-6.38,3.1,4.92,0,1.),(6.38,6.54,3.1,4.92,0,1.)],
  path=[(0,5.7),(0,4.3)],back=[(-2.6,-9.4),(-2.6,-8.0),(-2.6,-6.2)],wstep=[(-1.05,1.05,4.88,5.75),(-3.45,-1.75,-8.8,-7.9),(2.65,4.15,-6.3,-5.4)],edge=[(-6.54,6.54,-4.34,4.92),(-6.5,1.1,-8.1,-4.3),(2.3,4.5,-5.6,-4.3)],
  lamps=[(-.78,3.4,1.75,.6),(.78,3.4,1.75,.6),(.10,-4.6,1.75,.5)],park=[('car_classic',10.0,.6,'#a8503f',pi*0,.0)]""",
 yard="('binga',7.35,-3.6,P/2),('binre',7.35,-2.8,P/2),('binco',7.35,-2.0,P/2),('gmetr',6.85,-.6,P/2),('acout',5.5,-5.1,P),('barro',4.9,-8.6,.5),('mlemt',-7.3,5.6,0),('moliv',7.4,5.5,0)")
