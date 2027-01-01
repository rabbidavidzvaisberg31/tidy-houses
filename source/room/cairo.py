"""A merchant's house in old Cairo, about 1700: a plain striped wall to the street with bay windows of turned wood, a passage that bends twice, a court with a tree, an open summer room with a loggia above it, and a tall hall with a sunken middle under a lantern of windows. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi,sin,cos
from ext import *
from arches import fill,sheet
from tashk import pbox,ceil_,pointed
from dome import strut
G,U=0,3.75;H1,H2=3.3,2.9;GY=-.45;UP=.30;WOOD='oak#9a6f48';DK='oak#6e4a2e';LT='oak#a8794e';ST='limest#ead9b4';RS='limest#cf9a78';BLOCKS=True
FLR=(.58,.52,.42);TER=(.52,.38,.28);WHT=(.80,.76,.68)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,ZB_,ZF_=-7.0,7.0,-8.3,8.4;Q=2.28;ZQ=-2.72;CL,CR,CB,CF=-2.46,3.16,-2.56,3.56;TOP=7.0;HQ=8.4   # half the hall's middle, its wall to the court, the court, the flat roof, the lantern's ceiling
ROOMS=[R('entry','Entry',3.3,B_,3.7,ZF_,FLR,pi),R('pass','Bent passage',1.5,3.18,3.7,ZF_,FLR,0),R('mech','Pump and storage room',-1.88,1.38,3.7,ZF_,FLR,0),R('kitchen','Kitchen',A,-2.0,3.7,ZF_,FLR,.4),
 R('stair','Stair hall',3.3,5.3,-2.6,3.56,FLR,0),R('bathg','Bathroom and laundry',5.42,B_,-2.6,3.56,WHT,pi),
 R('iwan','Raised hall',A,-Q-.12,ZB_,ZQ,TER,-pi/2,UP,5.9),R('durq','Middle of the great hall',-Q,Q,ZB_,ZQ,WHT,0,G,HQ),R('iwanr','Low raised hall',Q+.12,B_,ZB_,ZQ,TER,pi/2,UP,2.95),
 R('hallu','Upstairs hall',3.3,5.3,-2.6,3.56,TER,pi,U,H2),R('corr','Latticed gallery',A,B_,3.7,4.9,TER,pi/2,U,H2),R('main','Main bedroom',A,-1.0,5.02,ZF_,TER,pi,U,H2),R('bathu','Upstairs bathroom',-.88,1.6,5.02,ZF_,WHT,pi,U,H2),R('two','Second bedroom',1.72,B_,5.02,ZF_,TER,pi,U,H2),
 R('lat','Room behind the screen',Q+.12,B_,ZB_,ZQ,TER,pi/2,U,H2),
 R('front','Doorstep',4.2,6.2,ZF_+.14,9.4,FLR,.1,G,3.0),R('court','Court',CL,CR,CB,CF,FLR,0,G,3.3),R('takht','Open summer room',A,CL-.14,CB,CF,FLR,-pi/2,G,H1),R('maqad','Loggia over the court',A,CL-.14,CB,CF,TER,-pi/2,U,H2),R('back','Garden steps',4.0,5.6,-9.5,ZB_-.14,FLR,pi,UP,3.0)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['front'];D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi:(IX[r],w,c-b/2,c+b/2,lo,hi,1)
AR=((-2.26,.34),(.66,3.26));AZ=.50   # the two arches of the summer room and of the loggia, the column between them
DOORS=[D_('entry','front',4.6,5.8,2.45),D_('entry','pass',3.95,4.85,2.2),D_('pass','court',1.82,2.82,2.4),D_('pass','mech',6.4,7.2,2.1),D_('kitchen','takht',-4.7,-3.7,2.25),D_('mech','kitchen',4.4,5.2,2.1),
 D_('stair','court',-.9,.05,2.25),D_('stair','bathg',-2.5,-1.70,2.1),D_('stair','iwanr',3.45,4.25,2.2),D_('durq','court',-.72,.72,2.75),D_('durq','iwan',ZB_+.35,ZQ-.35,4.95),D_('durq','iwanr',ZB_+.35,ZQ-.35,2.95),D_('iwanr','back',4.35,5.25,2.15),
 D_('hallu','corr',3.42,4.24,2.25),D_('hallu','lat',3.45,4.25,2.15),D_('corr','main',-4.6,-3.7,2.15),D_('corr','bathu',.1,.9,2.1),D_('corr','two',4.3,5.2,2.15),D_('corr','maqad',-5.3,-4.3,2.3)]
WIN=[W_('kitchen',2,-5.6,.8,1.9,2.75),W_('kitchen',2,-3.4,.8,1.9,2.75),W_('mech',2,-.25,.8,1.9,2.75),W_('pass',2,2.34,.6,1.9,2.6),W_('stair',1,2.0,.9,1.0,2.3),
 W_('iwan',0,-5.6,.9,.55,2.35),W_('iwan',0,-3.8,.9,.55,2.35),W_('iwan',0,-5.6,.9,3.4,5.0),W_('iwan',0,-3.8,.9,3.4,5.0),W_('iwanr',0,3.2,.9,.55,2.35),W_('iwanr',0,6.2,.8,.55,2.35),
 *[W_('durq',w,c,.72,7.18,8.02) for w in(0,2) for c in(-1.35,0,1.35)],*[W_('durq',w,c,.72,7.18,8.02) for w in(1,3) for c in(-7.0,-5.5,-4.0)],W_('durq',2,-1.45,.86,3.5,5.5),W_('durq',2,1.45,.86,3.5,5.5),W_('durq',0,0,.9,3.5,5.5),
 W_('hallu',1,-1.6,.8,.7,2.2),W_('hallu',1,.2,.8,.7,2.2),W_('hallu',1,2.0,.8,.7,2.2),*[W_('corr',0,c,.86,.6,2.25) for c in(-1.55,-.25,1.05,2.35)],
 W_('main',2,-4.0,2.2,.45,2.35),W_('bathu',2,.36,.7,1.25,2.2),W_('two',2,2.95,1.8,.45,2.35),W_('two',2,5.7,.8,1.15,2.3),W_('lat',0,3.7,.9,.6,2.25),W_('lat',0,5.7,.9,.6,2.25)]
SZ1,SZ0=2.95,-1.55
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='cairo',rail=WOOD,midrail=False,ground=1,gy=GY,lot=[0,0,10,12],path=[5.2,0,10],foot=[0,0,7.2,9],rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},
 way=[D_('takht','court',a,b,2.9) for a,b in AR],over=[(IX['lat'],IX['durq'],-7.3,-3.7,U+.42,U+2.35,1)],archd={(IX['durq'],IX['iwan']):ST,(IX['durq'],IX['iwanr']):ST},bare=[],sky=[],
 stairs=[dict(a=IX['stair'],b=IX['hallu'],x0=4.33,x1=5.3,z0=SZ0,z1=SZ1,ax=1,s=-1,n=20,well=[4.33,5.3,SZ0,SZ1-.35],mt=WOOD,rail=1,frame=WOOD,flip=1)])
X=7.14;ZB,ZF=ZB_-.14,ZF_+.14;PT=TOP+.55;XQ=Q+.14;ZQF=ZQ+.14;TB=HQ+.28
RED,GRN,GLD,BLU,CRM,OCH=(.50,.11,.07),(.08,.27,.20),(.80,.58,.18),(.07,.20,.38),(.84,.78,.64),(.60,.38,.16)
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;y=-.02
    W(2,0,-X,X,GY,PT,ZF);W(0,0,-X,X,GY,PT,ZB)
    for w,x in((1,-X),(3,X)):W(w,0,ZB,ZF,GY,PT,x)
    # round the court; the left side is made of arches (outside)
    W(2,1,CL,CR,y,TOP,CB);W(0,1,CL,CR,y,TOP,CF);W(1,1,CB,CF,y,TOP,CR)
    xl=CL-.14
    for a,b in((y,H1+.02),(U-.02,U+H2+.02)):W(3,1,CB,CF,a,b,A);W(2,1,A,xl,a,b,CB);W(0,1,A,xl,a,b,CF)
    # the box of windows over the middle of the hall
    W(0,0,-XQ,XQ,PT,TB,ZB);W(2,0,-XQ,XQ,TOP,TB,ZQF);W(1,0,ZB,ZQF,TOP,TB,-XQ);W(3,0,ZB,ZQF,TOP,TB,XQ)
    top=lambda x0,x1,z0,z1,h:s.PL.append((EXT,22,(x0,h,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0),COL[2],[]))
    top(-X,-XQ,ZB,ZQF,TOP);top(XQ,X,ZB,ZQF,TOP);top(-XQ,XQ,ZB,ZQF,TB);top(-X,CL,ZQF,CF,TOP);top(CR,X,ZQF,CF,TOP);top(-X,X,CF,ZF,TOP)
    # the parapets seen from the roof
    I=.20
    W(0,0,-X,X,TOP,PT,ZF-I);W(3,0,ZB,ZF,TOP,PT,-X+I);W(1,0,ZB,ZF,TOP,PT,X-I);W(2,0,-X,-XQ,TOP,PT,ZB+I);W(2,0,XQ,X,TOP,PT,ZB+I)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;sm=g(EXT,'stain')
    pb=lambda w,u,y,at,o,W,h,d,col,**k:pbox(sm,*((W,h,d) if w in(0,2) else (d,h,W)),t.pt(w,u,y,at,o),col,**k)
    def net(w,a,b,y0,y1,at,o,p=.10,bead=1,mat=LT):   # a screen of turned bars: thin rods both ways with a bead at each crossing
        n=max(3,round((b-a)/p));k=max(3,round((y1-y0)/p))
        for i in range(1,n):bar(w,a+(b-a)*i/n,(y0+y1)/2,at,o,.017,y1-y0,.017,mat)
        for j in range(1,k):bar(w,(a+b)/2,y0+(y1-y0)*j/k,at,o,b-a,.017,.017,mat)
        if bead:
            for i in range(1,n):
                for j in range(1,k):bar(w,a+(b-a)*i/n,y0+(y1-y0)*j/k,at,o,.044,.044,.026,mat,rz=0)
    def frame(w,a,b,y0,y1,at,o,W=.06,d=.06,mat=WOOD):
        c=(a+b)/2
        for y in(y0,y1):bar(w,c,y,at,o,b-a+W,W,d,mat)
        for u in(a,b):bar(w,u,(y0+y1)/2,at,o,W,y1-y0,d,mat)
    def cut(w,at,a,b,y):   # what is left of a course of stone at this height, between doors and windows
        S_=sorted((a1-.02,b1+.02) for ww,a1,b1,lo,hi,p in list(wins)+list(doors) if ww==w and abs(p-at)<.03 and lo-.02<y<hi+.02);u=a;o=[]
        for p,q in S_+[(b,b)]:
            if min(p,b)-u>.05:o.append((u,min(p,b)))
            u=max(u,q)
        return o
    def stripes(w,at,a,b,y0,y1,h=.30):   # courses of rose stone between the pale ones
        for j in range(int((y1-y0)/h)):
            if j%2:continue
            y=y0+h*(j+.5)
            for p,q in cut(w,at,a,b,y):bar(w,(p+q)/2,y,at,.004,q-p,h-.012,.012,RS)
    stripes(2,ZF,-X,X,.0,3.3);stripes(0,ZB,-X,X,.0,3.3);stripes(2,CB,CL,CR,.0,3.3);stripes(1,CR,CB,CF,.0,3.3);stripes(0,CF,CL,CR,.0,3.3)
    for w,a,b,at in((2,-X,X,ZF),(0,-X,X,ZB)):bar(w,(a+b)/2,3.46,at,.03,b-a,.10,.08,ST);bar(w,(a+b)/2,PT+.02,at,-.08,b-a+.06,.09,.30,ST);bar(w,(a+b)/2,TOP-.12,at,.02,b-a,.07,.06,ST)
    for x in(-X,X):B(.30,.09,ZF-ZB-.3,(x-.08*np.sign(x),PT+.02,(ZF+ZB)/2),ST)
    # windows
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;street=w==2 and at>ZF-.1;up=lo>U-.1;qa=lo>7 or (abs(lo-3.5)<.05 or abs(lo-UP-3.4)<.05) and at<0 and not(abs(at-CR)<.1)
        if qa:   # colored glass in cut plaster
            t.sash(glass,w,a,b,lo,hi,at,1);frame(w,a+.02,b-.02,lo+.02,hi-.02,at,-.06,.05,.05,'plast');cs=((.90,.38,.28),(.40,.74,.50),(.97,.82,.42),(.38,.58,.88));n=3;k=max(2,round((hi-lo)/.28))
            for i in range(n):
                for j in range(k):pb(w,a+W*(i+.5)/n,lo+(hi-lo)*(j+.5)/k,at,-.075,W/n-.05,(hi-lo)/k-.05,.006,cs[(i+2*j)%4])
            for i in range(1,n):bar(w,a+W*i/n,(lo+hi)/2,at,-.06,.035,hi-lo,.04,'plast')
            for j in range(1,k):bar(w,c,lo+(hi-lo)*j/k,at,-.06,W,.035,.04,'plast')
            bar(w,c,lo-.04,at,.03,W+.16,.07,.10,ST);fill(g(EXT,ST),ST,w in(0,2),at+(1 if w>1 else -1)*.012,at-(1 if w>1 else -1)*.05,a,b,hi,pointed(a,b,hi,.26,.0),9);continue
        t.sash(glass,w,a,b,lo,hi,at,1)
        for q in(a+.02,b-.02)+((c,) if W>.7 else ()):bar(w,q,(lo+hi)/2,at,-.07,.045,hi-lo,.035,WOOD)
        for y in(lo+.02,hi-.02):bar(w,c,y,at,-.07,W,.045,.035,WOOD)
        if W>1.5:continue   # the bays, below
        if lo-(U if up else G)>1.5 and not up:   # small high windows to the street: iron bars
            for i in range(5):bar(w,a+W*(i+.5)/5,(lo+hi)/2,at,-.01,.022,hi-lo,.022,'black')
            for y in(lo+.22,hi-.22):bar(w,c,y,at,-.01,W,.022,.022,'black')
            bar(w,c,lo-.04,at,.02,W+.14,.08,.09,ST);bar(w,c,hi+.09,at,.012,W+.30,.18,.05,ST);continue
        net(w,a+.02,b-.02,lo+.05,hi-.05,at,.055,.105,1);frame(w,a-.01,b+.01,lo+.02,hi-.02,at,.055);bar(w,c,lo-.05,at,.06,W+.16,.07,.16,WOOD);bar(w,c,hi+.05,at,.07,W+.16,.05,.18,DK)
    # bay windows of turned wood, on brackets, above the street
    for c,W in((-4.0,2.7),(2.95,2.2)):
        y0,y1,dp=U+.12,U+2.62,.72;zf=ZF+dp;a,b=c-W/2,c+W/2;B(W+.08,.10,dp+.04,(c,y0-.05,ZF+dp/2),WOOD);B(W+.24,.07,dp+.20,(c,y1+.05,ZF+dp/2+.03),DK)
        for i in range(4):u=a+.18+(W-.36)*i/3;B(.13,.20,.62,(u,y0-.20,ZF+.31),WOOD);B(.13,.20,.36,(u,y0-.40,ZF+.18),WOOD);B(.13,.16,.16,(u,y0-.58,ZF+.08),WOOD)
        for i in range(5):u=a+W*i/4;B(.07,y1-y0,.07,(min(max(u,a+.035),b-.035),(y0+y1)/2,zf-.035),WOOD)
        for y in(y0+.04,y0+.62,y1-.55,y1-.04):B(W,.07,.075,(c,y,zf-.035),WOOD);[B(.075,.07,dp,(x,y,ZF+dp/2),WOOD) for x in(a+.035,b-.035)]
        for i in range(4):   # panels below, the fine screen in the middle, an open one above
            p,q=a+W*i/4+.04,a+W*(i+1)/4-.04;m=(p+q)/2;B(q-p,.50,.022,(m,y0+.33,zf-.045),LT);[B(.20,.20,.014,(m,y0+.33,zf-.028),WOOD,rz=z) for z in(0,pi/4)]
            net(2,p,q,y0+.66,y1-.59,zf,-.035,.092,1);net(2,p,q,y1-.51,y1-.08,zf,-.035,.14,0)
        for s_,x in((1,a+.035),(3,b-.035)):
            net(s_,ZF+.03,zf-.06,y0+.66,y1-.59,x,0,.092,1);net(s_,ZF+.03,zf-.06,y1-.51,y1-.08,x,0,.14,0);B(.022,.50,dp-.1,(x,y0+.33,ZF+dp/2),LT)
    # doors
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a;bar(w,c,lo-.021,at,-.07,W+.02,.05,.18,ST)
        for e in(-1,1):bar(w,c+e*(W/2+.06),(lo+hi)/2,at,.014,.12,hi-lo,.05,WOOD)
        bar(w,c,hi+.07,at,.018,W+.30,.14,.06,WOOD)
    # the street door in its tall niche: rose and cream wedges, a star in the middle
    z=ZF;c=5.2
    for e in(-1,1):
        for j in range(11):bar(2,c+e*1.02,.14+.28*j,z,.05,.44,.268,.12,(ST,RS)[j%2])
    f=pointed(c-.80,c+.80,4.06,.92,.0);f2=pointed(c-1.24,c+1.24,4.40,1.0,.0)
    for i in range(13):   # the wedge stones of the arch
        q=pi*(i+.5)/13;R_=1.02;bar(2,c+R_*cos(q),3.08+R_*sin(q)*.98,z,.05,.44,.27,.12,(RS,ST)[i%2],rz=q)
    for z_ in(0,pi/8,pi/4,3*pi/8):bar(2,c,3.30,z,.035,.52,.52,.05,(WOOD,LT)[int(z_*8/pi)%2],rz=z_)
    bar(2,c,3.30,z,.07,.14,.14,.03,'brass',rz=pi/4)
    for x in(3.72,6.68):B(.03,.03,.24,(x,2.75,ZF+.12),'black');B(.15,.03,.15,(x,2.66,ZF+.22),'black');B(.12,.24,.12,(x,2.52,ZF+.22),'brass');B(.15,.03,.15,(x,2.39,ZF+.22),'black')
    # the arches of the summer room and the loggia over it, on one column each
    xa,xb=CL,CL-.14;xm=(xa+xb)/2;CR_='trenc'
    for y0,y1,yt in((0,2.95,H1),(U,U+2.62,TOP)):
        for a,b in((CB,AR[0][0]),(AR[1][1],CF)):B(.14,yt-y0,b-a,(xm,(y0+yt)/2,(a+b)/2),CR_)
        for a,b in AR:
            fill(g(EXT,CR_),CR_,False,xa,xb,a,b,yt,pointed(a,b,y1,.95,.0),15);r_=(b-a)/2;m_=(a+b)/2;ff=pointed(a,b,y1,.95,.0);N_=15
            for i in range(N_):   # cream and rose stones following the arch
                u0=a+(b-a)*i/N_;u1=a+(b-a)*(i+1)/N_;p0,p1=np.array((u0,ff(u0))),np.array((u1,ff(u1)));d_=p1-p0;L_=np.linalg.norm(d_)
                if L_>.02:q=np.arctan2(d_[1],d_[0]);n_=np.array((-d_[1],d_[0]))/L_;cc=(p0+p1)/2+n_*.13;B(.15+.02*(i%2)+.012,.26,L_+.004,(xm,cc[1],cc[0]),(ST,RS)[i%2],rx=-q)
        B(.14,yt-y0-2.0,AR[1][0]-AR[0][1],(xm,(yt+y0+2.0)/2,AZ),CR_)
        t.lathe([(0,0),(.20,0),(.20,.10),(.15,.14),(.17,.20),(.125,.27),(.115,1.55),(.135,1.60),(.12,1.64),(.19,1.86),(.21,1.90),(.21,2.02),(0,2.02)],(xm,y0,AZ),18,ST)
    B(.16,U-H1,CF-CB,(xm,(U+H1)/2,(CB+CF)/2),CR_);B(.22,.09,CF-CB,(CL,U-.12,(CB+CF)/2),ST)
    B(.24,.10,CF-CB,(CL+.02,TOP+.03,(CB+CF)/2),ST);B(CR-CL,.10,.24,((CL+CR)/2,TOP+.03,CF-.02),ST);B(.24,.10,CF-CB,(CR-.02,TOP+.03,(CB+CF)/2),ST);B(CR-CL,.10,.12,((CL+CR)/2,TOP-.06,CB+.05),ST)
    B(.20,.012,CF-CB,(xm,-.006,(CB+CF)/2),ST);B(.20,.012,CF-CB,(xm,U-.006,(CB+CF)/2),ST)
    for a,b in AR:   # the loggia's rail of turned bars
        B(.07,.07,b-a,(xm,U+1.02,(a+b)/2),WOOD);B(.05,.05,b-a,(xm,U+.12,(a+b)/2),WOOD);net(3,a+.02,b-.02,U+.14,U+.99,xm,0,.10,1)
    for y in(H1,U+H2):B(CL-.14-A,.05,CF-CB,((A+CL-.14)/2,y+.075,(CB+CF)/2),'plast')   # a board over the sticks, or one would look into nothing between them
    ceil_(sm,g(EXT,WOOD),A,CL-.14,CB,CF,H1+.02,.60,None,(BLU,GLD,CRM));ceil_(sm,g(EXT,WOOD),A,CL-.14,CB,CF,U+H2+.02,.60,None,(RED,GLD,GRN))
    # the court floor: a star of colored stone round a low basin
    cx,cz=.35,.5;B(2.5,.012,2.5,(cx,.004,cz),RS);[B(1.72,.014,1.72,(cx,.008+.002*i,cz),(ST,LT)[i],ry=i*pi/4) for i in(0,1)]
    # the box of windows: a cornice, corner posts, a small ribbed cap
    for w,a,b,at in((2,-XQ,XQ,ZQF),(0,-XQ,XQ,ZB),(1,ZB,ZQF,-XQ),(3,ZB,ZQF,XQ)):bar(w,(a+b)/2,TB-.05,at,.05,b-a+.20,.12,.12,ST);bar(w,(a+b)/2,TOP+.12 if w!=0 else TOP+.62,at,.02,b-a,.07,.05,ST)
    # the wind catcher on the roof: a tall hood with its open side to the north, slats to keep the birds out
    x0,x1,z0,z1=-6.1,-4.2,-7.4,-5.6;yb=TOP;hf=lambda u:yb+2.28-1.15*(u-z0)/(z1-z0);[fill(g(EXT,'skin'),'skin',False,x_+.07,x_-.07,z0,z1,yb,hf,3,up=False) for x_ in(x0,x1)];B(x1-x0-.1,1.15,.14,((x0+x1)/2,yb+.57,z1-.07),'skin');B(x1-x0-.1,.5,.14,((x0+x1)/2,yb+.25,z0+.07),'skin')
    L_=np.hypot(z1-z0+.2,1.15);B(x1-x0+.34,.09,L_+.12,((x0+x1)/2,yb+1.79,(z0+z1)/2),DK,rx=np.arctan2(1.15,z1-z0+.2));[B(x1-x0-.14,.03,.10,((x0+x1)/2,yb+.62+.20*i,z0+.08),WOOD,rx=-.6) for i in range(8)]
    # steps
    B(2.0,.43,.86,(5.2,-.02-.215,ZF+.43),ST);t.steps(4.45,5.95,ZF+.86,1,2,ST);B(1.6,.73,1.08,(4.8,UP-.02-.365,ZB-.54),ST)
    for i in range(3):B(1.3,.187*(3-i),.30,(4.8,GY+.187*(3-i)/2,ZB-1.08-.15-.30*i),ST)
    for x in(4.05,5.55):
        for zz in(ZB-.06,ZB-1.02):B(.05,.95,.05,(x,UP+.45,zz),'black')
        B(.05,.05,1.0,(x,UP+.93,ZB-.54),'black');[B(.018,.86,.018,(x,UP+.45,ZB-.06-.12*i),'black') for i in range(1,8)]
    for w,u,at in((2,-1.6,ZF),(2,1.9,ZF),(0,-6.2,ZB),(0,6.3,ZB)):bar(w,u,TOP+.02,at,.32,.13,.05,.64,DK);[bar(w,u+e*.055,TOP+.06,at,.32,.022,.07,.64,DK) for e in(-1,1)]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    q=lambda n:RMS[IX[n]][2:6]
    for n,cols in(('entry',(CRM,OCH)),('kitchen',(CRM,OCH)),('iwan',(BLU,GLD,RED,CRM)),('iwanr',(BLU,GLD,RED,CRM)),('corr',(GRN,CRM)),('main',(BLU,CRM,GLD)),('two',(GRN,CRM,OCH)),('lat',(RED,GLD,CRM)),('hallu',(CRM,OCH))):
        r=IX[n];ceil_(g((r,4),'stain'),g((r,4),WOOD),*q(n),Y0[r]+HH[r],.60,None,cols)
    # the great arches between the middle and its raised sides; the edge of each raised floor
    k_=IX['stair'];vic.bx(g((k_,5),ST),ST,.80,.298,.135,(3.85,.149,-2.655));vic.bx(g((k_,5),ST),ST,.98,.15,.30,(3.85,.075,-2.445))   # the step up from the stair hall
    d=IX['durq']
    for n,s,y1 in(('iwan',-1,4.95),('iwanr',1,2.95)):
        xo=s*(Q+.06);a,b=ZB_+.35,ZQ-.35;rise=1.5 if y1>4 else .8;f=pointed(a,b,y1,rise,.0);fill(g((d,1 if s<0 else 3),ST),ST,False,xo+.075,xo-.075,a,b,y1+.01,f,25);N_=27
        for i in range(N_):
            u0=a+(b-a)*i/N_;u1=a+(b-a)*(i+1)/N_;p0,p1=np.array((u0,f(u0))),np.array((u1,f(u1)));d_=p1-p0;L_=np.linalg.norm(d_)
            if L_>.02:n_=np.array((-d_[1],d_[0]))/L_;cc=(p0+p1)/2+n_*.13;m_=(ST,RS)[i%2];vic.bx(g((d,1 if s<0 else 3),m_),m_,.17+.012*(i%2),.26,L_+.004,(xo,min(cc[1],99),cc[0]),rx=-np.arctan2(d_[1],d_[0]))
        for e,z in((0,a),(1,b)):vic.bx(g((d,1 if s<0 else 3),ST),ST,.20,.12,.10,(xo,f(a+.001)-.06,z+(-.03 if e==0 else .03)))
        vic.bx(g((d,5),ST),ST,.16,UP-.01,b-a,(xo-s*.02,(UP-.01)/2,(a+b)/2));k=9
        for i in range(k):vic.bx(g((d,5),RS),RS,.012,.14,.30,(s*(Q-.045),UP/2,a+(b-a)*(i+.5)/k))
    # stripes round the walls of the middle, and a painted band above the arches
    m=g((d,0),'stain')
    for w,al,at,a,b in((0,1,ZB_,-Q,Q),(2,1,ZQ,-Q,Q),(1,0,-Q,ZB_,ZQ),(3,0,Q,ZB_,ZQ)):
        s=1 if w<2 else -1;gg=lambda mm:g((d,w),mm);L=b-a;c=(a+b)/2;pt=lambda u,y,o:(u,y,at+s*o) if al else (at+s*o,y,u);bx=lambda mm,W,h,dd,u,y,o:vic.bx(gg(mm),mm,*((W,h,dd) if al else (dd,h,W)),pt(u,y,o))
        for y,h in((6.55,.05),(7.02,.05)):bx(WOOD,L,h,.05,c,y,.025)
        nn=round(L/.32)
        for i in range(nn):u=a+L*(i+.5)/nn;pbox(g((d,w),'stain'),*((.21,.21,.008) if al else (.008,.21,.21)),pt(u,6.785,.004),(BLU,GLD,RED)[i%3],**(dict(rz=pi/4) if al else dict(rx=pi/4)));pbox(g((d,w),'stain'),*((.09,.09,.012) if al else (.012,.09,.09)),pt(u,6.785,.006),CRM,**(dict(rz=pi/4) if al else dict(rx=pi/4)))
    # the ceiling of the lantern: a wooden frame and an eight-pointed star
    r4=(d,4);y=HQ;[vic.bx(g(r4,WOOD),WOOD,2*Q,.10,.12,(0,y-.05,z)) for z in(ZB_+.06,ZQ-.06)];[vic.bx(g(r4,WOOD),WOOD,.12,.10,ZQ-ZB_,(x,y-.05,(ZB_+ZQ)/2)) for x in(-Q+.06,Q-.06)];zc=(ZB_+ZQ)/2
    pbox(g(r4,'stain'),2*Q-.24,.006,ZQ-ZB_-.24,(0,y-.012,zc),(.06,.16,.24))
    for i,(S_,C_) in enumerate(((2.6,GLD),(2.42,BLU),(1.7,GLD),(1.54,RED),(.86,GLD),(.72,CRM))):
        for a_ in(0,pi/4):pbox(g(r4,'stain'),S_,.006,S_,(0,y-.020-.009*i-.002*(a_>0),zc),C_,ry=a_)
    for x in(-1.72,1.72):
        for z in(ZB_+.55,ZQ-.55):[pbox(g(r4,'stain'),.44,.006,.44,(x,y-.022-.002*(a_>0),z),GLD,ry=a_) for a_ in(0,pi/4)];pbox(g(r4,'stain'),.26,.006,.26,(x,y-.030,z),RED,ry=pi/4)
    # the screen of the upstairs room, toward the hall
    a,b,y0,y1=-7.3,-3.7,U+.42,U+2.35;r=IX['lat'];x=Q+.06;M=lambda mm:g((r,1),mm);n=6
    for y in(y0,y1):vic.bx(M(WOOD),WOOD,.10,.09,b-a+.1,(x,y,(a+b)/2))
    for i in range(n+1):vic.bx(M(WOOD),WOOD,.08,y1-y0,.07,(x,(y0+y1)/2,a+(b-a)*i/n))
    for i in range(n):
        p,q_=a+(b-a)*i/n+.035,a+(b-a)*(i+1)/n-.035;k=6;w_=(q_-p)/k;j_=round((y1-y0-.09)/w_);h_=(y1-y0-.09)/j_
        for u in range(1,k):vic.bx(M(LT),LT,.016,y1-y0,.016,(x,(y0+y1)/2,p+w_*u))
        for v in range(1,j_):vic.bx(M(LT),LT,.016,.016,q_-p,(x,y0+.045+h_*v,(p+q_)/2))
        for u in range(1,k):
            for v in range(1,j_):vic.bx(M(LT),LT,.024,.042,.042,(x,y0+.045+h_*v,p+w_*u))
    # simple plaster cornices in the plain rooms
    for n in('pass','mech','stair','bathg','bathu'):
        r=IX[n];x0,x1,z0,z1=q(n)
        for w in range(4):al=w in(0,2);put(r,w,(x1-x0) if al else (z1-z0),.06,.030,(x0+x1)/2 if al else (z0+z1)/2,HH[r]-.03,.015)
PV={'ext.0':(.86,.76,.58),'ext.1':(.88,.80,.64),'ext.2':(.72,.62,.46)}
REG=dict(n='Old Cairo merchant\'s house',model='Old Cairo merchant\'s house',style='Old Cairo',look=10,after='swah',heat='AC',tp="[('bt_wood',None)]",ent=['entry',5.2,7.4,0],
 note='The street sees stripes of stone, bay windows of turned wood and one tall door. Behind it the passage bends twice, and then there is a court with a tree. The great hall has a low middle and two raised sides, and light falls into it from a box of colored windows high above.',
 hs=dict(sky='sky2',yr=1700,sz='Large',d='A merchant\'s house from the old streets of Cairo, Egypt. Bay windows of turned wood look over the lane, a bent passage leads to a quiet court with an open summer room and a loggia above it, and behind lies a great hall two stories high with a sunken middle, raised sides and a wind catcher on the roof.'),
 lot="""n='Old Cairo merchant\\'s house',D=19.2,gy=.45,dx=9.9,px=5.2,front=(5.2,10.2),drive=(-1.5,1.4),ground='sand',yard='cairo',lab=11.4,letter='mblack',
  body=[(-7.14,7.14,-8.80,8.90)],flat=[(4.2,6.2,8.86,9.78)],step=[(4.0,5.6,-9.90,-8.76,.28,.28),(4.45,5.95,9.74,10.36,-.02,-.45),(4.15,5.45,-10.80,-9.86,-.45,.28)],low=[],
  path=[(5.2,11.4),(5.2,10.2)],back=[],wstep=[(4.3,6.1,9.7,10.4)],edge=[(-7.16,7.16,-8.82,8.92),(4.15,6.25,8.86,9.82),(3.95,5.65,-10.86,-8.76)],
  lamps=[(3.72,9.16,2.5,.6),(6.68,9.16,2.5,.6)],park=[]""",
 yard="('binga',7.6,-6.6,P/2),('binre',7.6,-5.8,P/2),('binco',7.6,-5.0,P/2),('gmetr',7.3,-2.0,P/2),('acout',-5.6,-9.2,P)")
