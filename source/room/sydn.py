"""A terrace house of about 1886 in an inner suburb of Sydney, Australia: one of a row, wall to wall with its neighbors, three floors high, with verandas of cast-iron lace on every floor between the side walls. Behind the two main rooms a narrower wing with the kitchen, bathroom and laundry leaves a side court for light; behind it a small garden reaches to the back lane. Our own design in the manner of the time; the lace shows gum leaves and blossoms of our own drawing."""
import numpy as np,make as K,vic
from math import pi,sin,cos
from ext import *
G,U,V=0,3.8,7.2;H1,H2,H3,HW,HL=3.5,3.1,2.9,2.7,2.6;GY=-.15;WOOD='walnut';BLOCKS=True
OAK=(.50,.34,.22);TIL=(.62,.56,.48);STO=(.60,.57,.52);DEC=(.52,.46,.38)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,L_,R_,B_=-2.60,.58,.70,2.60;X=2.74;ZF,ZB=6.14,-3.74;WX=-.92;WL=-1.06;ZW,ZL=-8.54,-12.34   # inner side walls and the wall beside the hall; planes of front and back; the wing: inner and outer face to the court, back of its two floors, back of the laundry
ROOMS=[R('hall','Hall',R_,B_,-3.6,6.0,TIL,0),R('parlor','Front parlor',A,L_,1.9,6.0,OAK,.5),R('dining','Dining room',A,L_,-3.6,1.78,OAK,.5),R('kitchen','Kitchen',WX,B_,-8.4,-3.74,TIL,.3),R('bathg','Bathroom',WX,B_,-10.2,-8.52,TIL,.4,G,HL),R('laun','Laundry and hot water',WX,B_,-12.2,-10.32,TIL,.4,G,HL),
 R('hallu','Stair hall, Level 2',R_,B_,-3.6,2.78,OAK,0,U,H2),R('main','Main bedroom',A,B_,2.9,6.0,OAK,pi,U,H2),R('dress','Dressing room',A,L_,.72,2.78,OAK,.4,U,H2),R('two','Back bedroom',A,L_,-3.6,.6,OAK,.4,U,H2),
 R('pass','Passage to the wing',1.66,B_,-5.9,-3.74,OAK,0,U,HW),R('bathm','Main bathroom',WX,1.54,-5.9,-3.74,TIL,.4,U,HW),R('study','Study',WX,B_,-8.4,-6.02,OAK,.4,U,HW),
 R('hallv','Stair hall, Level 3',R_,B_,-3.6,2.78,OAK,0,V,H3),R('kids','Front bedroom',A,B_,2.9,6.0,OAK,pi,V,H3),R('bathv','Top bathroom',A,L_,.72,2.78,TIL,.4,V,H3),R('three','Top back bedroom',A,L_,-3.6,.6,OAK,.4,V,H3),
 R('porch','Front veranda',-2.46,2.46,6.16,7.56,TIL,pi,G,3.2),R('balm','Iron-lace balcony',-2.46,2.46,6.16,7.56,DEC,pi,U,2.9),R('balk','Top balcony',-2.46,2.46,6.16,7.56,DEC,pi,V,2.4),R('court','Side court',-2.58,-1.08,-12.20,-3.76,STO,0,G,3.0),R('garden','Back garden',-2.58,2.58,-16.2,-12.40,STO,0,G,3.0)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['porch'];D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi,n=2:(IX[r],w,c-b/2,c+b/2,lo,hi,n)
DOORS=[D_('hall','porch',1.15,2.15,2.35),D_('hall','parlor',3.9,4.8,2.3),D_('hall','dining',-1.5,-.6,2.3),D_('parlor','dining',-2.0,-.05,2.65),D_('hall','kitchen',.82,1.62,2.2),D_('dining','court',-2.40,-1.24,2.5),D_('kitchen','court',-6.55,-5.65,2.2),D_('kitchen','bathg',-.1,.7,2.1),D_('laun','garden',.3,1.15,2.05),
 D_('hallu','main',.78,1.58,2.15),D_('hallu','two',-1.4,-.6,2.15),D_('main','dress',-1.9,-1.1,2.15),D_('hallu','pass',1.70,2.50,2.15),D_('pass','bathm',-5.2,-4.4,2.1),D_('pass','study',1.72,2.52,2.1),D_('main','balm',-2.0,-.80,2.5),D_('main','balm',.80,2.0,2.5),
 D_('hallv','kids',.78,1.58,2.1),D_('hallv','bathv',1.3,2.1,2.1),D_('hallv','three',-1.4,-.6,2.1),D_('kids','balk',-2.0,-.80,2.3),D_('kids','balk',.80,2.0,2.3)]
WIN=[W_('hall',2,1.65,1.0,2.52,3.05,3),W_('parlor',2,-1.05,1.9,.45,2.85,3),W_('kitchen',1,-4.65,.95,1.10,2.45),W_('kitchen',1,-7.5,.95,1.10,2.45),W_('bathg',1,-9.35,.75,1.25,2.1),W_('laun',1,-11.3,.85,1.15,2.1),
 W_('two',0,-1.83,1.05,.75,2.45),W_('bathm',1,-4.8,.8,1.15,2.15),W_('study',1,-7.2,1.0,.80,2.2),W_('study',0,.85,1.5,.80,2.2),W_('hallv',0,1.65,1.0,.80,2.25),W_('three',0,-1.0,1.5,.75,2.25)]
SX=1.66;SKY=[('bathv',-1.9,-.9,1.3,2.2),('hallv',.82,1.52,-.9,.5)]
st=lambda a,b,z0,z1,n,cap,we:dict(a=IX[a],b=IX[b],x0=SX,x1=B_,z0=z0,z1=z1,ax=1,s=-1,n=n,well=[SX,B_,z0,we],main=1,flip=1,cap=cap)
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='lakeside',style='sydn',midrail=False,ground=1,gy=GY,lot=[0,0,7,20],path=[1.65,0,13],foot=[0,-3,2.8,9.5],rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},bare=[],sky=[(IX[r],*q) for r,*q in SKY],way=[D_('court','garden',-2.40,-1.25,2.4)],
 trans=[(IX['hall'],IX['parlor'],2.85,3),(IX['hall'],IX['dining'],2.85,3),(IX['hallu'],IX['main'],2.65,3),(IX['hallu'],IX['two'],2.65,3)],stairs=[st('hall','hallu',-2.5,2.35,20,3.4,1.70),st('hallu','hallv',-2.5,1.75,18,3.0,.90)])
RF,Y0_,Y1_=11.35,10.95,10.38;CP=.30;ry_=lambda z:Y1_+(Y0_-Y1_)*(z-ZB)/(ZF-ZB)   # top of the front parapet; the iron roof behind it, high in front, low at the back; how far the side walls rise above it
wy=lambda x:6.72+.86*(x-WL)/(X-WL);ly=lambda x:2.82+.68*(x-WL)/(X-WL)   # the lean-to roofs of the wing, low to the court
IR='gloss#1f3f33';WH='white';ST='limest#e6d9bd'
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;L=ZF-ZB;Q=ZB-ZW
    W(2,3,-X,X,GY,-.04,ZF);W(2,0,-X,X,-.04,RF,ZF);W(0,0,-X+.24,X-.24,Y0_-.1,RF,ZF-.24)
    W(0,3,-X,WL,GY,-.04,ZB);W(0,1,-X,WL,-.04,Y1_,ZB);W(0,1,WL,X,U+2.6,Y1_,ZB)
    top=ry_(ZF)+CP;bot=ry_(ZB)+CP
    for w,at in((1,-X),(3,X)):W(w,3,ZB,ZF,GY,-.04,at);W(w,1,ZB,ZF,-.04,bot-.02,at);s.wall(w,1,ZB,ZF,bot-.02,top,at,[(0,top-bot),(L,0),(L,top-bot+.02),(0,top-bot+.02)])
    for w,at in((3,-X+.24),(1,X-.24)):s.wall(w,1,ZB,ZF-.2,bot-.55,top,at,[(0,top-bot),(L-.2,0),(L-.2,top-bot+.5),(0,top-bot+.5)])
    d=np.hypot(L+.14,Y0_-Y1_);s.slope((-X+.2,Y0_,ZF-.1),(1,0,0),2*X-.4,(0,Y1_-Y0_,-L),d,(0,L,Y1_-Y0_))
    for r,x0,x1,z0,z1 in SKY:k=d/(L+.14);PL[-1][9].append((x0-.06+X-.2,x1+.06+X-.2,(ZF-.1-z1-.06)*k,(ZF-.1-z0+.06)*k))
    # the wing: two floors, then the single floor of bathroom and laundry
    for z0,z1,f,y0 in((ZW,ZB,wy,-.04),(ZL,ZW,ly,-.04)):
        W(1,3,z0,z1,GY,-.04,WL);W(1,1,z0,z1,-.04,f(WL),WL);W(3,3,z0,z1,GY,-.04,X);W(3,1,z0,z1,-.04,f(X)+.28,X)
        W(1,1,z0,z1,f(X)-.3,f(X)+.28,X-.24)
        lo=-.04 if z0==ZL else ly(WL)-.05;b=X-WL
        if z0==ZL:W(0,3,WL,X,GY,-.04,z0)
        W(0,1,WL,X,lo,f(WL)-.02,z0);hh=f(X)-f(WL)+.04;s.wall(0,1,WL,X,f(WL)-.02,f(X)+.02,z0,[(0,hh-.02),(b,.02),(b,hh),(0,hh)])
        s.slope((X-.2,f(X-.2),z0-.12),(0,0,1),z1-z0+.12,(WL-.22-X+.2,f(WL-.22)-f(X-.2),0),np.hypot(X-.2-WL+.22,f(X-.2)-f(WL-.22)),(-(f(X)-f(WL)),X-WL,0))
def outside(g,wins,doors,glass):
    from vien import disc
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;SK='skin';SM=g(EXT,SK);im=g(EXT,IR);DG='gloss#25443a'
    tube=lambda P_,r=.008,n=4:K.tube(im,IR,np.array(P_),r,n)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;H=hi-lo;t.sash(glass,w,a,b,lo,hi,at)
        if w==2 and 2.4<lo<2.7:bar(w,c,hi+.05,at,.01,W+.1,.08,.05,WH);continue   # the light over the door
        bar(w,c,m,at,-.07,W,.05,.045,WH);bar(w,c,lo-.05,at,.04,W+.22,.09,.13,ST)
        if W>1.6:[bar(w,q,m,at,-.062,.10,H,.06,WH) for q in(a+W*.27,b-W*.27)]
        else:bar(w,c,m+H/4,at,-.07,.03,H/2,.03,WH)
        if w==2:
            for u in(a-.09,b+.09):bar(w,u,m,at,.02,.16,H,.06,SK)
            bar(w,c,hi+.11,at,.03,W+.40,.20,.08,SK);bar(w,c,hi+.24,at,.06,W+.52,.06,.15,SK);disc(SM,SK,c,hi+.12,at+.07,.085,.03,14)
            [B(.05,.13,.03,(c+e*(.13+.09*i),hi+.11,at+.075),SK,rz=-e*.5) for e in(-1,1) for i in range(5)]
        else:bar(w,c,hi+.10,at,.012,W+.26,.18,.04,ST)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a;bar(w,c,lo-.021,at,-.06,W+.02,.05,.16,'limest#efece4')
        for q in(a-.05,b+.05):bar(w,q,(lo+hi)/2,at,.012,.10,hi-lo,.05,WH if w!=2 else SK)
        bar(w,c,hi+.05,at,.015,W+.20,.10,.06,WH if w!=2 else SK)
        if w==2 and lo>1:bar(w,c,hi+.16,at,.05,W+.34,.06,.13,SK)
    # the front door stands in a deep frame under its light
    for u in(1.02,2.28):B(.20,3.12,.08,(u,1.56,ZF+.035),SK);B(.24,.16,.12,(u,.08,ZF+.05),SK);disc(SM,SK,u,2.42,ZF+.075,.07,.03,12)
    B(1.62,.20,.10,(1.65,3.22,ZF+.045),SK);B(1.74,.06,.17,(1.65,3.34,ZF+.08),SK)
    # the side walls reach forward between the verandas of the neighbors, stepped out on carved corbels at every floor
    F1=7.66
    for e in(-1,1):
        x=e*(X-.125)
        for y0,y1 in((GY,1.75),(1.75,U-.35),(U-.35,U+1.6),(U+1.6,V-.35),(V-.35,V+1.5),(V+1.5,10.18)):B(.25,y1-y0,F1-ZF,(x,(y0+y1)/2,(F1+ZF)/2),SK)
        B(.29,.07,F1-ZF+.03,(x,10.21,(F1+ZF)/2),ST)
        for y in(U-.1,V-.1):B(.29,.30,.09,(x,y-.05,F1+.045),SK);B(.31,.06,.14,(x,y+.13,F1+.07),ST);B(.20,.34,.06,(x,y-.36,F1+.03),SK);disc(SM,SK,x,y-.05,F1+.085,.075,.025,12)
        B(.29,.34,.06,(x,.10,F1+.02),SK)
    # floors of the verandas: boards on beams, an iron edge
    for y in(U,V):B(5.0,.05,1.46,(0,y-.026,ZF+.73),'oak#8d7459');B(5.0,.16,.07,(0,y-.13,ZF+1.44),IR);B(5.0,.03,1.40,(0,y-.20,ZF+.71),'white#e9efe6');[B(.06,.13,1.38,(x,y-.12,ZF+.70),WH) for x in(-1.65,0,1.65)]
    B(5.0,.04,1.46,(0,-.022,ZF+.73),'limest#cdbb97');B(5.0,.14,.10,(0,-.08,F1-.04),'limest#e9e2d2')
    zr=F1-.10
    def leaf(u,y,an,l,z):   # a gum leaf: long and a little bent
        c_,s_=cos(an),sin(an);N=np.array([(u+c_*l*a-s_*b*l,y+s_*l*a+c_*b*l,z) for a,b in((0,0),(.35,.13),(.7,.10),(1,-.06),(.66,-.06),(.32,-.04))]);k=len(N)
        for s in(1,-1):im.add(IR,N+np.array([0,0,.004*s]),np.array([[0,i,i+1] if s>0 else [0,i+1,i] for i in range(1,k-1)]),np.zeros((k,2)))
    def lace(x0,x1,y,h=1.05):   # the railing: gum leaves round a blossom, a ring of scrolls
        B(x1-x0,.05,.075,((x0+x1)/2,y+h,zr),IR);B(x1-x0,.022,.03,((x0+x1)/2,y+h-.14,zr),IR);B(x1-x0,.026,.03,((x0+x1)/2,y+.09,zr),IR)
        n=max(1,round((x1-x0)/.56));cw=(x1-x0)/n;b=y+.09;H=h-.23;m=b+H/2
        for i in range(n+1):B(.026,h,.026,(x0+i*cw,y+h/2,zr),IR)
        for i in range(n):
            u=x0+(i+.5)*cw;disc(im,IR,u,m,zr-.006,.055,.012,9)
            B(.014,H,.014,(u,m,zr),IR)
            for e in(-1,1):
                tube([(u+e*(cw*.44-.10*sin(v*pi)),b+H*v,zr) for v in np.linspace(0,1,7)])
                for q in(-1,1):
                    tube([(u+e*(.02+.13*sin(v*2.6)*(1-.25*v)),m+q*(H*.48-.20*v*1.5+.02*cos(v*6)),zr) for v in np.linspace(0,1,7)],.007)
                    for an,l in((.35,.17),(.95,.20)):leaf(u+e*.03,m+q*.03,(an if e>0 else pi-an)*(1 if q>0 else -1),l,zr)
            for j in range(3):tube([(u+cw*((j+.5)/3-.5)+.045*cos(v),y+h-.07+.045*sin(v),zr) for v in np.linspace(0,2*pi,9)],.006)
    def fringe(x0,x1,y):   # the hanging border under each floor
        B(x1-x0,.03,.035,((x0+x1)/2,y-.015,zr),IR);B(x1-x0,.02,.025,((x0+x1)/2,y-.13,zr),IR);n=round((x1-x0)/.28);cw=(x1-x0)/n
        for i in range(n):
            u=x0+(i+.5)*cw;tube([(u+.046*cos(v),y-.072+.046*sin(v),zr) for v in np.linspace(0,2*pi,9)],.006)
            tube([(u-cw/2+cw*v,y-.13-.13*sin(v*pi),zr) for v in np.linspace(0,1,7)],.007);leaf(u,y-.13,-pi/2-.3,.15,zr);leaf(u,y-.13,-pi/2+.3,.15,zr)
    def post(x,y0,y1):   # a flat open column of iron
        for e in(-1,1):B(.024,y1-y0,.03,(x+e*.085,(y0+y1)/2,zr),IR)
        n=round((y1-y0)/.34)
        for i in range(n):
            a=y0+(y1-y0)*i/n;c=(y1-y0)/n
            for e in(-1,1):tube([(x+e*.07*cos(v*pi),a+c*v,zr) for v in np.linspace(0,1,7)],.007)
        for y in(y0+.03,y1-.03,y0+1.05):B(.23,.05,.05,(x,y,zr),IR)
        for e in(-1,1):   # the bracket on each side of its head
            tube([(x+e*(.10+.42*v),y1-.16-.42*(1-v)**1.7,zr) for v in np.linspace(0,1,8)],.010);tube([(x+e*(.22+.07*cos(v)),y1-.27+.07*sin(v),zr) for v in np.linspace(0,2*pi,9)],.007);leaf(x+e*.12,y1-.52,pi/2-e*.5,.20,zr)
    for y,top in((G,U-.21),(U,V-.21),(V,9.62)):
        for x in(-.84,.84):post(x,y,top)
        for a,b in((-2.48,-.94),(-.74,.74),(.94,2.48)):
            fringe(a,b,top);y>0 and lace(a,b,y)
    # the veranda roof: curved ribbed iron, painted in stripes
    Z=np.linspace(0,1,7);pr=[(10.08-.56*v**2.1,ZF-.02+1.72*v) for v in Z];n=22
    for i in range(n):
        mt='gloss#e7dfc9' if (i//2)%2 else 'gloss#43705e';x0=-2.5+5.0*i/n;x1=x0+5.0/n;xs=[x0,(x0+x1)/2,x1];P=[];N=[];F=[]
        for y,z in pr:
            for k,x in enumerate(xs):P.append((x,y+(.018 if k==1 else 0),z))
        for a in range(6):
            for k in range(2):p=a*3+k;F+=[[p,p+3,p+4],[p,p+4,p+1]]
        P=np.array(P);F=np.array(F);m_=g(EXT,mt);m_.add(mt,P,F,np.zeros((len(P),2)));m_.add(mt,P-np.array([0,.012,0]),F[:,::-1],np.zeros((len(P),2)))
    B(5.0,.10,.05,(0,9.55,F1+.03),IR)
    # the front above it: molding with brackets, a parapet with a curved crown, a shell and two urns
    y=10.62;B(2*X,.10,.10,(0,y-.06,ZF+.045),SK);B(2*X+.06,.07,.30,(0,y+.16,ZF+.13),ST);B(2*X+.02,.06,.20,(0,y+.095,ZF+.09),SK)
    for x in np.linspace(-2.5,2.5,11):B(.11,.20,.17,(x,y-.02,ZF+.08),SK);B(.08,.08,.11,(x,y-.15,ZF+.05),SK)
    B(2*X+.04,.07,.34,(0,RF+.02,ZF-.10),ST)
    for x in(-1.75,1.75):B(1.15,.34,.03,(x,RF-.28,ZF+.012),SK)
    for i in range(9):f=(i+.5)/9;B(.05+2.10*np.sqrt(1-f*f),.062,.26,(0,RF+.05+.06*i,ZF-.10),SK)
    for v in np.linspace(.0,pi,9):B(.30,.05,.04,(.20*cos(v),RF+.10+.20*sin(v),ZF+.045),ST,rz=v)
    disc(SM,SK,0,RF+.10,ZF+.06,.07,.03,12)
    for x in(-X+.16,X-.16):
        B(.32,.50,.34,(x,RF+.02,ZF-.10),SK);B(.38,.06,.40,(x,RF+.28,ZF-.10),ST);t.lathe([(0,0),(.11,0),(.11,.04),(.045,.08),(.04,.14),(.10,.20),(.16,.32),(.17,.44),(.13,.50),(.16,.53),(.12,.57),(.05,.64),(.03,.72),(0,.76)],(x,RF+.31,ZF-.10),12,ST)
    for w,y in((2,U-.16),(2,V-.16)):pass
    # chimneys on the party wall, with molded heads and clay pots
    for x,z,y0,y1,pts in((-X+.30,4.3,10.4,12.95,3),(-X+.30,-1.2,10.2,12.75,3),(X-.30,-6.4,7.2,9.3,2)):
        L=.34*pts+.18
        for a,b in((y0,(y0+y1)/2),((y0+y1)/2,y1)):B(.50,b-a,L,(x,(a+b)/2,z),SK)
        for h_,o in((.10,.10),(.22,.04),(.02,.16)):B(.50+o,.08,L+o,(x,y1-h_,z),ST)
        for i in range(pts):t.lathe([(0,0),(.115,0),(.10,.05),(.085,.30),(.11,.34),(.11,.42),(.07,.42),(.07,.10),(0,.10)],(x,y1+.02,z+.34*(i-(pts-1)/2)),10,'terra#c9764e')
    # caps of the side walls, roofs, gutters to the court
    th=np.arctan2(Y0_-Y1_,ZF-ZB);L=np.hypot(ZF-ZB,Y0_-Y1_)
    for e in(-1,1):B(.28,.05,L-.2,(e*(X-.12),(ry_(ZB)+ry_(ZF))/2+CP+.02,(ZF+ZB)/2-.1),ST,rx=-th)
    for z0,z1,f in((ZW,ZB,wy),(ZL,ZW,ly)):B(.28,.05,z1-z0,(X-.12,f(X)+.30,(z0+z1)/2),ST);B(.11,.09,z1-z0+.1,(WL-.24,f(WL-.22)-.03,(z0+z1)/2-.05),IR)
    B(2*X-.3,.10,.11,(0,Y1_-.10,ZB-.13),IR)
    for x,z,y0,y1 in((-X+.14,ZB-.07,0,Y1_-.1),(WL-.06,ZW+.12,2.9,6.6),(WL-.06,ZL+.12,0,2.75)):B(.07,y1-y0,.07,(x,(y0+y1)/2,z),IR)
    for r,x0,x1,z0,z1 in SKY:   # roof lights: a curb and a pane that lies with the roof
        import gyre;from shapely.geometry import box as bx_;lo=V+H3+.02;gyre.flat(g(EXT,'#5b5446'),'#5b5446',bx_(x0,z0,x1,z1),lo+.02)
        ya,yb=ry_(z0)+.14,ry_(z1)+.14
        for x in(x0-.04,x1+.04):B(.07,yb-lo,z1-z0+.15,(x,(yb+lo)/2,(z0+z1)/2),WH)
        for z,yy in((z0-.04,yb),(z1+.04,yb)):B(x1-x0+.15,yy-lo,.07,((x0+x1)/2,(yy+lo)/2,z),WH)
        c=[(x0-.03,yb+.015,z1+.03),(x1+.03,yb+.015,z1+.03),(x1+.03,yb+.015,z0-.03),(x0-.03,yb+.015,z0-.03)];glass.append(('q',c))
        for x in((x0+x1)/2,):B(.04,.03,z1-z0+.12,(x,yb+.03,(z0+z1)/2),WH)
    # the court and the garden: walls of brick to the neighbors, a gate to the lane
    BR='limest#b9795c'
    for w_,d_,c_ in((.14,ZB-ZL,(-X+.07,(ZB+ZL)/2)),(.14,3.96,(-X+.07,-14.32)),(.14,3.96,(X-.07,-14.32)),(3.44,.16,(-.98,-16.30)),(.74,.16,(2.33,-16.30))):
        k=max(1,round(max(w_,d_)/1.6))
        for i in range(k):o=(i+.5)/k-.5;B(w_/k if w_>d_ else w_,1.95,d_/k if d_>w_ else d_,(c_[0]+(o*w_ if w_>d_ else 0),.825,c_[1]+(o*d_ if d_>w_ else 0)),BR)
        B(w_+.05,.06,d_+.05,(c_[0],1.83,c_[1]),ST)
    for i in range(8):B(.13,1.72,.03,(.81+.145*i*.97,.74,-16.30),DG)   # the gate
    for y_ in(.3,1.25):B(1.14,.10,.05,(1.31,y_,-16.265),DG)
    B(5.10,.05,3.9,(0,-.03,-14.3),'stonec');B(1.62,.05,8.5,(-1.90,-.03,-7.99),'stonec')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    # the arch in the hall, on two brackets; coves and roses on the ceilings
    import arches;r=IX['hall'];P='white';m=g((r,5),P);z=2.72;y1=H1-.001
    for x in(R_+.075,B_-.075):vic.bx(m,P,.15,2.45,.22,(x,1.225,z));vic.bx(m,P,.24,.09,.30,(x+(.03 if x<1.5 else -.03),2.49,z));vic.bx(m,P,.19,.14,.26,(x+(.015 if x<1.5 else -.015),2.38,z))
    a,b=R_+.15,B_-.15;rr=(b-a)/2;n=14;f_=lambda u:2.53+.72*np.sqrt(max(0,1-((u-(a+b)/2)/rr)**2))
    for i in range(n):
        u0,u1=a+(b-a)*i/n,a+(b-a)*(i+1)/n;u=(u0+u1)/2;lo=f_(u);vic.bx(m,P,u1-u0+.002,y1-lo,.20,(u,(y1+lo)/2,z))
        h0,h1=f_(u0),f_(u1);vic.bx(m,P,np.hypot(u1-u0,h1-h0)+.01,.05,.26,(u,(h0+h1)/2-.01,z),0,0,np.arctan2(h1-h0,u1-u0))
    for s in(-1,1):vic.bx(m,P,.15,y1-2.53,.20,((a-.075 if s<0 else b+.075),(y1+2.53)/2,z))
    vic.bx(m,P,.16,.26,.30,((a+b)/2,3.30,z))
    for q,rs in(('parlor',.42),('dining',.36),('main',.36),('two',.28),('kids',.26)):
        r=IX[q];x0,x1,z0,z1=ROOMS[r][2:6];y=Y0[r]+HH[r];m=g((r,4),P)
        for w,h,d,c in((x1-x0-.01,.09,.11,((x0+x1)/2,y-.045,z0+.055)),(x1-x0-.01,.09,.11,((x0+x1)/2,y-.045,z1-.055)),(.11,.09,z1-z0-.01,(x0+.055,y-.045,(z0+z1)/2)),(.11,.09,z1-z0-.01,(x1-.055,y-.045,(z0+z1)/2))):vic.bx(m,P,w,h,d,c)
        cx,cz=(x0+x1)/2,(z0+z1)/2
        for rad,w in((rs,.030),(rs*.72,.022),(rs*.30,.03)):K.tube(m,P,np.array([(cx+rad*cos(v),y-.008,cz+rad*sin(v)) for v in np.linspace(0,2*pi,25)]),w,6)
        for i in range(12):
            v=i*pi/6;K.tube(m,P,np.array([(cx+rs*(.34+.34*k)*cos(v+.18*sin(k*pi)),y-.006,cz+rs*(.34+.34*k)*sin(v+.18*sin(k*pi))) for k in(0,.33,.66,1)]),.016,5)
REG=dict(n='Sydney terrace house',model='Terrace house, Sydney',style='Sydney terrace',look=2,after='queen',heat='rad()',tp="[('bt_wood',None)]",ent=['hall',1.65,5.2,0],
 note='Cast-iron lace was made for terrace houses in great variety, and some of it shows Australian plants. This lace has gum leaves and blossoms of our own drawing.',
 hs=dict(sky='sky2',yr=1886,sz='Medium',d='One of a row, three floors high, with a veranda of iron lace on every floor. Behind the two front rooms a narrow wing holds the kitchen and bathrooms and leaves a side court for light. At the back, a small walled garden opens to the lane.',f='ML'),
 lot="""n='Sydney terrace house',D=16.4,gy=.15,dx=6.2,px=1.65,front=(1.65,8.6),drive=(-1.6,1.4),ground='lawn',yard='sydn',lab=12.4,letter='mblack',
  body=[(-2.74,2.74,-3.74,6.14),(-1.06,2.74,-12.34,-3.74)],flat=[(-2.5,2.5,6.0,7.68),(-2.6,-1.06,-12.5,-3.6),(-2.6,2.6,-16.3,-12.3)],step=[],low=[(-2.74,-2.48,6.1,7.68,0,10.0),(2.48,2.74,6.1,7.68,0,10.0),(-2.74,-2.60,-16.38,-3.7,0,1.9),(2.60,2.74,-16.38,-12.3,0,1.9),(-2.74,.74,-16.38,-16.22,0,1.9),(1.96,2.74,-16.38,-16.22,0,1.9)],
  path=[(1.65,8.4),(1.65,7.3)],back=[(1.35,-17.6,0),(1.35,-15.9,0)],wstep=[(.9,2.4,7.5,8.7)],edge=[(-2.74,2.74,-16.38,7.70)],
  lamps=[(.55,6.3,2.3,.6)],park=[('car_hatch',6.2,1.0,'#7fa3a6',pi*0,.0)]""",
 yard="[]")
PV={'ext.0':(.86,.78,.62),'ext.1':(.62,.38,.30),'ext.2':(.55,.58,.58),'ext.3':(.62,.58,.50),'trenc':(.25,.48,.38)}
