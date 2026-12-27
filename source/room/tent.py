"""A tent house: a big canvas tent with a ridge on a wooden platform, in the way of a safari lodge, with a bathroom tent behind, a second tent for guests or children and decks between them. Our own design."""
import numpy as np,make as K,vic
from math import pi
from ext import *
PLK=(.55,.42,.28);CAN=(.70,.64,.48);TIL=(.56,.55,.50);STL=(.50,.48,.44);G=0;GY=-.45;EXT=9;WOOD='oak';HH_=4.35
R=lambda i,n,x0,x1,z0,z1,fc,yaw,h=2.25:(i,n,x0,x1,z0,z1,fc,yaw,G,h)
A,B_=-3.5,3.5;ZM,ZF_,ZB_,ZK=-.66,4.3,-5.0,-7.4
PLAN=dict(H=2.25,tx=.07,u0=.73,hdri='je_gray_park',style='tent',rail='oak',ground=1,gy=GY,lot=[2.0,0,8.6,9.2],path=[0,0,8.4],foot=[2.0,-.2,7.0,7.4],rooms=[
 R('living','Living tent',A,B_,ZM+.06,ZF_,PLK,.4,HH_),R('main','Main bedroom',A,B_,ZB_,ZM-.06,PLK,-.4,HH_),R('bath','Bathroom',A,-.62,ZK,ZB_-.12,TIL,.4),R('closet','Closet',-.50,1.22,ZK,ZB_-.12,PLK,0),R('mech','Pump and supply room',1.34,B_,ZK,ZB_-.12,STL,-.4),
 R('two','Small tent',5.7,9.0,-1.6,1.9,PLK,.5,2.15),
 R('porch','Front deck',-3.7,3.7,ZF_+.14,7.2,PLK,0),R('side','Side deck',B_+.14,5.56,-1.6,ZF_+.0,PLK,.4),R('nook','Corner deck',3.7,8.2,ZF_+.0,7.2,PLK,.3)],
 win=[(0,1,.7,3.4,.75,1.70,3),(1,1,-4.3,-1.5,.75,1.70,3),(1,3,-4.3,-1.5,.95,1.70,3),(2,1,-6.7,-5.8,1.20,1.75,1),(4,3,-6.7,-5.8,1.20,1.75,1),(5,2,6.3,8.4,.75,1.70,2),(5,3,-.8,1.1,.75,1.70,2)],
 doors=[(0,1,-.75,.75,2.15),(1,2,-2.5,-1.7,2.05),(1,3,-.1,.7,2.05),(1,4,1.9,2.7,2.05),(0,6,-.95,.95,2.12),(0,7,1.0,1.9,2.02),(5,7,.1,1.0,2.02),(4,9,1.7,2.6,2.02)],
 out={6:(5,),7:(5,),8:(5,)},way=[(6,8,ZF_+.2,7.1,2.2),(7,8,B_+.2,5.5,2.2)],bare=[],sky=[],stairs=[],arch=(3.62,2.02,2.18,1))
PLAN['doors'][-1]=(4,9,1.7,2.6,2.02);PLAN['rooms'].append(R('back','Back step',1.3,3.0,ZK-1.3,ZK-.14,PLK,pi));PLAN['out'][9]=(5,);EXT=9
XW=3.64;ZR=7.45;YS=2.08;TOP=4.62;SL=(TOP-YS)/XW
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;b=-.10;f=ZF_+.14;k=ZB_-.06
    # the big tent
    for w,p,q,at in((1,k,f,-XW),(3,k,f,XW),(2,-XW,XW,f),(0,-XW,XW,k)):
        W(w,3,p,q,GY,b,at);w and W(w,0,p,q,b,YS,at)   # none at the back below the eaves: the bathroom tent joins there
    for w,at in((0,k),(2,f)):W(w,0,-XW,XW,YS,TOP,at,[(0,TOP-YS),(2*XW,TOP-YS),(XW,0)])
    for q in(1,-1):s.slope((0,TOP,k-.35),(0,0,1),ZR-k+.35,(q*(XW+.55),-(XW+.55)*SL,0),(XW+.55)*np.hypot(1,SL),(q*SL,1,0))
    # a second skin over the first, a hand's width above it: the fly
    # the bathroom tent behind, under a lean-to of canvas
    z0=ZK-.14;h0,h1=2.36,2.58
    for w,p,q,at in((1,z0,k,-XW),(3,z0,k,XW)):W(w,3,p,q,GY,b,at);W(w,1,p,q,b,h0,at);W(w,1,p,q,h0,h1,at,[(0,h1-h0),(q-p,h1-h0),(q-p,0)])
    W(0,3,-XW,XW,GY,b,z0);W(0,1,-XW,XW,b,h0,z0);sh=(h1-h0)/(k-z0);s.slope((-XW-.25,h1,k),(1,0,0),2*XW+.5,(0,-sh,-1),(k-z0+.30)*np.hypot(1,sh),(0,1,-sh))
    # the small tent: four sides that lean to one pole
    x0,x1,z0,z1=5.56,9.14,-1.74,2.04;s.box(x0,x1,z0,z1,GY,2.05,mat=1);cx,cz=(x0+x1)/2,(z0+z1)/2;o=.42;ye,yt=1.86,3.35
    for a,b_,n in(((x0-o,z0-o),(x1+o,z0-o),(0,-1)),((x1+o,z1+o),(x0-o,z1+o),(0,1)),((x0-o,z1+o),(x0-o,z0-o),(-1,0)),((x1+o,z0-o),(x1+o,z1+o),(1,0))):
        L=np.hypot(b_[0]-a[0],b_[1]-a[1]);u=((b_[0]-a[0])/L,0,(b_[1]-a[1])/L);m=((a[0]+b_[0])/2,(a[1]+b_[1])/2);D=np.array((m[0]-cx,ye-yt,m[1]-cz));d=float(np.linalg.norm(D));o_=(cx-u[0]*L/2,yt,cz-u[2]*L/2)
        s.slope(o_,u,L,D,d,(n[0]*(yt-ye),abs(m[0]-cx)+abs(m[1]-cz),n[1]*(yt-ye)),[(L/2,0),(L,d),(0,d)])
def post(B,x,z,y0,y1,r=.05,mat='bark'):B(2*r,y1-y0,2*r,(x,(y0+y1)/2,z),mat)
def rope(B,a,b,r=.012):
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=np.linalg.norm(d);ry=np.arctan2(-d[2],d[0]);rz=np.arcsin(d[1]/L);B(L,2*r,2*r,tuple((a+b)/2),'jute',ry=ry,rz=rz)
def rrail(B,a,b,al,at):   # a rail of poles with three ropes and slats close enough that nobody slips through
    p=(lambda u,y:(u,y,at)) if al else (lambda u,y:(at,y,u));L=b-a;r=0 if al else pi/2;n=max(1,round(L/1.5))
    for i in range(n+1):B(.085,1.06,.085,p(a+L*i/n,.53),'bark')
    B(L+.08,.055,.085,p((a+b)/2,1.03),'oak',ry=r);B(L,.045,.04,p((a+b)/2,.12),'oak',ry=r)
    for u in np.arange(a+.11,b-.02,.115):B(.026,.86,.026,p(u,.57),'oak')
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    for w,a,b,lo,hi,at in wins:   # a clear pane behind mosquito net, and the canvas flap rolled up over it
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at);n=max(1,round(W/.95))
        for q in(a-.03,b+.03):bar(w,q,(lo+hi)/2,at,.010,.06,hi-lo+.12,.03,'canvas')
        bar(w,c,lo-.03,at,.010,W+.12,.06,.03,'canvas');bar(w,c,hi+.07,at,.06,W+.14,.11,.11,'canvas')
        for i in range(1,n):bar(w,a+W*i/n,(lo+hi)/2,at,-.05,.035,hi-lo,.03,'canvas')
        for i in range(n+1):bar(w,a+W*i/n if 0<i<n else (a if i==0 else b),hi+.07,at,.062,.035,.13,.125,'bark')
    for w,a,b,lo,hi,at in doors:
        for q in(a-.05,b+.05):bar(w,q,(lo+hi)/2,at,.03,.09,hi-lo,.09,'bark')
        bar(w,(a+b)/2,hi+.04,at,.03,b-a+.28,.09,.09,'bark');bar(w,(a+b)/2,-.021,at,-.07,b-a+.02,.05,.17,'oak')
    f=ZF_+.14;k=ZB_-.06
    # the frame of poles: pairs along the sides, a ridge pole that runs out over the deck, rafters under the overhang
    for z in(f+.08,ZR-.30):
        for q in(1,-1):post(B,q*(XW+.02),z,GY if z>f+1 else 0,YS-.02,.055);l=np.hypot(XW,TOP-YS);B(l+.1,.09,.09,(q*XW/2,(TOP+YS)/2-.09,z),'bark',rz=-q*np.arctan(SL))
    post(B,0,ZR-.30,TOP-1.1,TOP-.1,.05);B(2*XW*.42,.08,.08,(0,TOP-1.1,ZR-.30),'bark');B(.10,.10,ZR-f+.2,(0,TOP-.10,(ZR+f)/2),'bark')
    for q in(1,-1):
        B(.05,.03,ZR-k+.35,(q*(XW+.55),TOP-(XW+.55)*SL-.0,(ZR+k-.35)/2),'canvas')
        n=int((ZR-k+.3)/.36)
        for i in range(n):B(.012,.15,.30,(q*(XW+.555),TOP-(XW+.55)*SL-.085,k-.2+.36*i),'canvas')   # a scalloped edge
        for z in(k+.2,-1.9,1.4,f+.1,ZR-.3):
            y=TOP-(XW+.55)*SL
            if q>0 and -2.6<z<5:continue
            rope(B,(q*(XW+.55),y,z),(q*(XW+1.9),GY+.05,z+(.3 if z>f else -.3 if z<k+1 else 0)));B(.05,.34,.05,(q*(XW+1.92),GY+.13,z+(.3 if z>f else -.3 if z<k+1 else 0)),'bark',rz=-q*.35)
    # canvas seams on the walls
    for w,p,q,at,y1 in((1,k,f,-XW,YS),(3,k,f,XW,YS),(0,-XW,XW,ZK-.14,2.34)):
        for u in np.arange(p+.6,q-.2,1.2):
            if all(ww!=w or abs(a2-at)>.2 or not(a-.14<u<b+.14) for ww,a,b,lo,hi,a2 in list(wins)+list(doors)):bar(w,u,y1/2,at,.006,.035,y1,.012,'canvas')
    # the small tent's pole top, edge and ropes
    x0,x1,z0,z1=5.56,9.14,-1.74,2.04;cx,cz=(x0+x1)/2,(z0+z1)/2;post(B,cx,cz,3.30,3.62,.035);o=.42
    for x in(x0,x1):
        for z in(z0,z1):post(B,x,z,GY,2.05,.04);sx=1 if x>cx else -1;sz=1 if z>cz else -1;(sx>0) and rope(B,(x+sx*o,1.86,z+sz*o),(x+sx*1.25,GY+.05,z+sz*1.25));L_=np.sqrt(((x1-x0)/2+o)**2*1+((z1-z0)/2+o)**2)
    for z,q in((z0-o,-1),(z1+o,1)):B(x1-x0+2*o,.13,.014,(cx,1.80,z),'canvas')
    for x,q in((x0-o,-1),(x1+o,1)):B(.014,.13,z1-z0+2*o,(x,1.80,cz),'canvas')
    # the decks: edges, lattice, rails, steps
    P0,P1=-3.7,8.2;z1=7.2
    B(P1-P0+.08,.14,.045,((P0+P1)/2,-.075,z1+.02),'oak');B(.045,.14,z1-f,(P0-.02,-.075,(f+z1)/2),'oak');B(.045,.14,z1-ZF_,(P1+.02,-.075,(ZF_+z1)/2),'oak');B(P1-5.56,.14,.045,((P1+5.56)/2,-.075,ZF_-.02),'oak');B(5.56-XW,.14,.045,((5.56+XW)/2,-.075,-1.62),'oak');B(.045,.14,ZF_-2.04,(5.58,-.075,(ZF_+2.04)/2),'oak')
    t.skirt(P0,P1,True,z1,1,'oak');t.skirt(f,z1,False,P0,-1,'oak');t.skirt(ZF_,z1,False,P1,1,'oak');t.skirt(5.56,P1,True,ZF_,-1,'oak');t.skirt(XW,5.56,True,-1.6,-1,'oak');t.skirt(2.04,ZF_,False,5.56,1,'oak')
    rrail(B,P0+.06,-.95,True,z1-.06);rrail(B,.95,P1-.06,True,z1-.06);rrail(B,f+.10,z1-.12,False,P0+.06);rrail(B,ZF_+.06,z1-.12,False,P1-.06);rrail(B,5.62,P1-.12,True,ZF_+.06);rrail(B,XW+.12,5.44,True,-1.54);rrail(B,2.14,ZF_+.0,False,5.50)
    t.steps(-.86,.86,z1,1,2,'oak')
    # back step
    z0=ZK-1.3;B(1.74,.14,.045,(2.15,-.075,z0-.02),'oak');t.skirt(1.3,3.0,True,z0,-1,'oak');[t.skirt(z0,ZK-.14,False,x,q,'oak') for x,q in((1.3,-1),(3.0,1))];[rrail(B,z0+.06,ZK-.24,False,x) for x in(1.36,2.94)];t.steps(1.42,2.88,z0,-1,2,'oak')
    t.lathe([(0,0),(.07,0),(.07,.70),(.13,.72),(.13,.75),(0,.84)],(2.9,2.5,-6.6),12,'black')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        x0,x1,z0,z1=q[2:6]
        if q[0] in('living','main'):   # canvas overhead, poles and rafters
            m=g(r,'canvas');J=lambda w,h,d,c,mat='pine',**k:vic.bx(g(r,mat),mat,w,h,d,c,**k);hw,ys,ri,_=PLAN['arch'];sl=ri/hw;L=np.hypot(hw,ri);a=np.arctan(sl)
            for e in(1,-1):vic.bx(m,'canvas',L+.02,.02,z1-z0+.02,(e*hw/2,ys+ri/2+.0,(z0+z1)/2),rz=-e*a)
            J(.10,.10,z1-z0,(0,ys+ri-.10,(z0+z1)/2))
            Z=[z0+.07,(z0+z1)/2,z1-.07]
            for z in Z:
                for e in(1,-1):J(L-.05,.075,.075,(e*hw/2,ys+ri/2-.055,z),rz=-e*a);J(.08,ys-.02,.08,(e*(x1-.045),(ys-.02)/2,z))
                J(2*hw*.40,.07,.07,(0,ys+ri*.60,z))
        elif r in OUT or q[0]=='mech':continue
        hi_=min(HH[r],2.0)
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.09,.014,(x+p)/2,.045,.007)
                x=k
REG=dict(n='Tent house',model='Tent house on a platform',style='Camping',look=2,after='bunkr',heat="None",tp="[('bt_hold',None)]",ent=['porch',0,6.6,0],
 note='People have lived in large tents for thousands of years, from the black goat-hair tents of the Middle East to the felt yurts of Central Asia. The tent with two layers of canvas over a wooden frame became the standard for travelers in East Africa about a century ago: the air between the layers keeps the inside cool.',
 hs=dict(sky='sky2',yr=1930,sz='Medium',d='Camping for people who like a real bed. Two layers of canvas on a frame of poles, a wooden floor, a bathroom tent with a composting toilet behind, a small tent for guests, and decks with rope and pole rails. Wood stoves give the heat, and the water is pumped by hand from a tank. Outside: a fire ring, hammocks and trees.'),
 lot="""n='Tent house',D=17.6,gy=.45,dx=10.9,px=0,front=(0,8.3),drive=(2.0,1.5),ground='lawn',yard='tent',lab=8.6,letter='bark',
  body=[(-3.64,3.64,-7.54,4.44),(5.56,9.14,-1.74,2.04)],flat=[(-3.7,8.2,4.3,7.2),(3.64,5.56,-1.6,4.3),(1.3,3.0,-8.7,-7.5)],step=[(-.86,.86,7.2,7.9,-.02,-.45),(1.42,2.88,-9.4,-8.7,-.45,-.02)],
  low=[(-3.7,-.95,7.06,7.2,0,1.05),(.95,8.2,7.06,7.2,0,1.05),(-3.7,-3.56,4.5,7.1,0,1.05),(8.06,8.2,4.3,7.1,0,1.05),(5.6,8.1,4.3,4.42,0,1.05),(3.7,5.5,-1.6,-1.48,0,1.05),(5.44,5.56,2.1,4.3,0,1.05),(1.3,1.42,-8.7,-7.6,0,1.05),(2.88,3.0,-8.7,-7.6,0,1.05)],
  path=[(0,9.0),(0,7.0)],back=[(2.15,-10.6),(2.15,-9.0),(2.15,-7.9)],wstep=[(-1.0,1.0,7.2,8.0),(1.3,3.0,-9.5,-8.7)],edge=[(-3.66,3.66,-7.56,4.46),(5.54,9.16,-1.76,2.06),(-3.75,8.25,4.3,7.25),(3.6,5.6,-1.65,4.3),(1.25,3.05,-8.75,-7.5)],
  lamps=[(-1.3,1.9,4.7,.6),(1.3,1.9,4.7,.6)],park=[('car_wagon',10.9,-.6,'#7d8a6a',0,.0)]""")
