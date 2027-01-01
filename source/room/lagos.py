"""A town house in the Brazilian manner, Lagos, Nigeria, about 1895: one long passage from the street to the back with rooms on both sides, a cloth shop and its workroom on the ground floor, the family's rooms with a balcony above, and an airy attic room under the iron roof. Behind it two verandas and a small wing with the laundry and the room for water and power. Our own design in the manner of the time; the plaster leaves and the iron rails are our own drawing."""
import numpy as np,make as K,vic
from math import pi,sin,cos,sqrt,hypot,atan2
from ext import *
from arches import fill
G,U,V=0,3.95,7.60;H1,H2,HK=3.6,3.35,2.05;GY=-.45;TH=.30;SL=.50   # the walls are .44 thick, drawn so in this file (thick.py OWN); HK: height of the attic's side walls
OAK=(.50,.34,.22);TIL=(.62,.50,.42);STO=(.60,.56,.50);DEC=(.52,.44,.35)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,Z,P,Q=5.3,6.0,1.25,1.37;X0,X1,Z0,Z1=-A-.14-TH,A+.14+TH,-Z-.14-TH,Z+.14+TH;WX,WZ=2.0,-11.4;WO,WB=WX-.44,WZ-.44;VB=-8.4   # half the inside; the passage and where the side rooms begin; the outside; the wing
SX,S0,SA,SB=.30,-1.70,3.40,3.10
ROOMS=[R('hall','Passage',-P,P,-Z,Z,TIL,0),R('shop','Cloth shop',-A,-Q,1.6,Z,TIL,.5),R('parlor','Front parlor',Q,A,1.6,Z,OAK,-.5),R('work','Sewing workroom',-A,-Q,-2.2,1.48,TIL,.5),R('dining','Dining room',Q,A,-2.9,1.48,TIL,-.5),
 R('cloth','Cloth store',-A,-3.4,-Z,-2.32,TIL,.3),R('bathg','Bathroom',-3.28,-Q,-Z,-2.32,TIL,.3),R('kitchen','Kitchen',Q,A,-Z,-3.02,TIL,-.5),R('laun','Laundry',WX,A,-8.6,-6.12,TIL,-.5,G,3.0),R('pump','Water and power',WX,A,WZ,-8.72,TIL,-.5,G,3.0),
 R('hallu','Upper passage',-P,P,-Z,Z,OAK,0,U,H2),R('main','Main bedroom',-A,-Q,1.6,Z,OAK,.5,U,H2),R('lib','Library and music room',Q,A,1.6,Z,OAK,-.5,U,H2),R('bathm','Main bathroom',-A,-Q,-1.0,1.48,TIL,.5,U,H2),R('three','Back bedroom',-A,-Q,-Z,-1.12,OAK,.5,U,H2),
 R('two',"Children's room",Q,A,-3.4,1.48,OAK,-.5,U,H2),R('bathu','Family bathroom',Q,A,-Z,-3.52,TIL,-.5,U,H2),R('attic','Attic music room',-2.6,2.6,-Z,Z,OAK,0,V,3.35),
 R('porch','Front terrace',-5.5,5.5,6.16,8.0,STO,pi,G,3.3),R('balc','Front balcony',-1.85,1.85,6.16,7.75,DEC,pi,U,3.0),R('back','Back veranda',-5.5,1.84,VB,-6.16,STO,0,G,3.3),R('gal','Upper veranda',-5.5,1.84,VB,-6.16,DEC,0,U,2.6)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['porch'];D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi,n=1:(IX[r],w,c-b/2,c+b/2,lo,hi,n)
DOORS=[D_('hall','porch',-.62,.62,2.45),D_('shop','porch',-3.02,-1.78,2.45),D_('hall','shop',4.3,5.2,2.2),D_('hall','parlor',4.3,5.2,2.2),D_('shop','work',-3.8,-2.9,2.2),D_('hall','work',-.95,-.05,2.2),D_('hall','dining',-2.82,-1.95,2.2),D_('parlor','dining',2.55,4.15,2.55),D_('dining','kitchen',1.6,2.5,2.2),D_('hall','kitchen',-4.9,-4.0,2.2),
 D_('work','cloth',-4.85,-4.0,2.1),D_('hall','bathg',-4.6,-3.8,2.1),D_('kitchen','laun',2.3,3.15,2.1),D_('hall','back',-.5,.5,2.4),D_('back','laun',-7.9,-7.05,2.1),D_('laun','pump',2.3,3.15,2.1),
 D_('hallu','main',4.3,5.2,2.15),D_('hallu','lib',4.3,5.2,2.15),D_('hallu','balc',-.62,.62,2.4),D_('hallu','bathm',-.2,.65,2.1),D_('main','bathm',-4.6,-3.75,2.1),D_('hallu','three',-3.2,-2.3,2.15),D_('hallu','two',-2.95,-2.1,2.15),D_('hallu','bathu',-4.9,-4.1,2.1),D_('hallu','gal',-.5,.5,2.35),D_('three','gal',-3.5,-2.5,2.35)]
FR=[W_('hall',2,0,1.24,2.55,3.22),W_('shop',2,-2.4,1.24,2.55,3.22),W_('shop',2,-4.3,1.10,.72,3.05),W_('parlor',2,2.4,1.10,.72,3.05),W_('parlor',2,4.3,1.10,.72,3.05),
 W_('hallu',2,0,1.24,2.50,3.14),W_('main',2,-4.3,1.10,.62,2.90),W_('main',2,-2.4,1.10,.62,2.90),W_('lib',2,2.4,1.10,.62,2.90),W_('lib',2,4.3,1.10,.62,2.90)]
WIN=FR+[W_('shop',1,3.8,1.05,.80,2.75),W_('work',1,-.4,1.15,.80,2.75),W_('cloth',1,-4.2,.7,1.75,2.6),W_('bathg',0,-2.3,.7,1.60,2.5),W_('parlor',3,3.8,1.05,.80,2.75),W_('dining',3,-.7,1.15,.80,2.75),W_('kitchen',3,-4.5,1.15,1.12,2.65),W_('hall',0,0,1.0,2.50,3.10),
 W_('laun',3,-7.4,.9,1.15,2.35),W_('pump',3,-10.0,.9,1.35,2.35),W_('pump',0,3.65,1.1,1.55,2.35),
 W_('main',1,3.8,1.05,.72,2.65),W_('bathm',1,.25,.8,1.35,2.55),W_('three',1,-2.3,1.05,.72,2.65),W_('three',1,-4.7,1.05,.72,2.65),W_('lib',3,3.8,1.05,.72,2.65),W_('two',3,.1,1.05,.72,2.65),W_('two',3,-2.0,1.05,.72,2.65),W_('bathu',3,-4.8,.8,1.35,2.55),W_('bathu',0,3.3,.9,1.35,2.55),W_('hallu',0,0,1.0,2.45,3.02)]
AW=[W_('attic',w,c,.84,lo,hi) for w in(2,0) for c,lo,hi in((-1.25,.72,2.10),(0,.72,2.45),(1.25,.72,2.10))]+[W_('attic',w,c,1.0,1.42,1.82) for w in(1,3) for c in(-4.5,-1.5,1.5,4.5)];WIN+=AW
st=lambda a,b,z1,n,cap,we:dict(a=IX[a],b=IX[b],x0=SX,x1=P,z0=S0,z1=z1,ax=1,s=-1,n=n,well=[SX,P,S0,we],main=1,flip=1,cap=cap)
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='lakeside',style='lagos',midrail=False,ground=1,gy=GY,lot=[0,0,14,18],path=[0,0,13],foot=[0,-2.5,7,10.5],clip=99.,rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},bare=[],sky=[],way=[],
 vault={IX['attic']:dict(p=[(SL,0.,V+HK+SL*2.6),(-SL,0.,V+HK+SL*2.6)])},
 trans=[(IX['hall'],IX[k],2.72,2) for k in('shop','parlor','work','dining','kitchen')]+[(IX['hallu'],IX[k],2.62,2) for k in('main','lib','three')],stairs=[st('hall','hallu',SA,21,3.5,2.60),st('hallu','attic',SB,20,0,2.35)])
EV=U+H2+.18;O=.50;RS=.42;AX=2.6+.28   # the eaves, how far they reach, the slope of the side roofs, the attic's outside
AE=V+HK+.06;AR=AE+SL*AX   # the attic's eaves and ridge
WT=G+3.0+.30   # the flat roof of the wing
SK='skin';ST='limest#f6ead2';IR='gloss#22352f';SH='gloss#2f6a55';WH='white';SF='limest#cdb48e';WD='oak#6b4630'
sh=lambda L:[(w,a,b,lo,hi,(at+(TH if w>1 else -TH)) if abs(at)>2.9 or w in(0,2) else at) for w,a,b,lo,hi,at in L]
def crown(y):   # half the width of the shaped top of the front, from the attic's floor to its round head
    k=[(V+1.55,3.36),(V+1.85,3.34),(V+2.05,2.92),(V+2.30,2.52),(V+2.62,2.30),(V+2.95,2.20)];yc,r=V+2.97,1.55
    if y>=yc:return sqrt(max(r*r-(y-yc)**2*1.55,0)) if r*r>(y-yc)**2*1.55 else 0
    return float(np.interp(y,[q[0] for q in k],[q[1] for q in k]))
CT=V+2.97+1.55/sqrt(1.55)
def planes(PL,wins,doors):
    s=Shell(PL,sh(wins),sh(doors),EXT);W=s.wall
    W(2,3,X0,X1,GY,-.06,Z1);W(2,0,X0,X1,-.06,EV+.05,Z1)
    W(0,3,X0,WO,GY,-.06,Z0);W(0,1,X0,WO,-.06,WT-.1,Z0);W(0,1,X0,X1,WT-.1,EV+.05,Z0)
    for w,at in((1,X0),(3,X1)):W(w,3,Z0,Z1,GY,-.06,at);W(w,1,Z0,Z1,-.06,EV+.05,at)
    W(1,3,WB,Z0,GY,-.06,WO);W(1,1,WB,Z0,-.06,WT+.25,WO);W(3,3,WB,Z0,GY,-.06,X1);W(3,1,WB,Z0,-.06,WT+.25,X1);W(0,3,WO,X1,GY,-.06,WB);W(0,1,WO,X1,-.06,WT+.25,WB)
    W(3,1,WB+.2,Z0,WT,WT+.25,WO+.2);W(1,1,WB+.2,Z0,WT,WT+.25,X1-.2);W(2,1,WO+.2,X1-.2,WT,WT+.25,WB+.2);s.PL.append((EXT,22,(WO+.2,WT,WB+.2),(1,0,0),(0,0,1),X1-WO-.4,Z0-WB-.2,(0,1,0),(.6,.58,.54),[]))
    # the attic: its front and back with the round heads, its sides above the lower roofs
    yb,ym=EV+.05,V+2.50;xm=(AR-ym)/SL
    for w,at in((2,Z1),(0,Z0)):
        k=0 if w==2 else 1;W(w,k,-xm,xm,yb,ym,at);W(w,k,-xm,xm,ym,AR,at,[(0,AR-ym),(xm,0),(2*xm,AR-ym)]);l=AX-xm;h=ym-yb
        W(w,k,-AX,-xm,yb,ym,at,[(0,ym-AE),(l,0),(l,h),(0,h)]);W(w,k,xm,AX,yb,ym,at,[(0,0),(l,ym-AE),(l,h),(0,h)])
    for w,at in((1,-AX),(3,AX)):W(w,1,Z0,Z1,EV+.05,AE,at)
    d=hypot(AX+.34,(AX+.34)*SL)
    for q in(1,-1):s.slope((0,AR+.03,Z0-.30),(0,0,1),Z1-Z0+.20,(q*(AX+.34),-(AX+.34)*SL,0),d,(q*SL,1,0))
    # the lower roofs: each side falls three ways, like a hip roof with the attic standing in its middle
    XE,ZA,ZB=X1+O,Z0-O,Z1+O;b=XE-AX;yt=EV+b*RS;d=hypot(b,b*RS)
    for q in(1,-1):
        L=ZB-ZA;s.slope((q*AX,yt,ZA),(0,0,1),L,(q*b,-b*RS,0),d,(q*RS,1,0),[(0,d),(L,d),(L-b,0),(b,0)])
        x0=min(q*AX,q*XE);f=lambda u:d*(1-(u if q>0 else b-u)/b)   # front and back
        s.slope((x0,yt,ZB-b),(1,0,0),b,(0,-b*RS,b),d,(0,1,RS),[(0,0),(0,d),(b,d)] if q>0 else [(0,d),(b,d),(b,0)])
        if q<0:s.slope((x0,yt,ZA+b),(1,0,0),b,(0,-b*RS,-b),d,(0,1,-RS),[(0,d),(b,d),(b,0)])
        else:s.slope((x0,yt,ZA+b),(1,0,0),b,(0,-b*RS,-b),d,(0,1,-RS),[(0,0),(0,d),(b,d)])
    # the roof of the upper veranda
    s.slope((X0+.06,EV-.62,Z0+.02),(1,0,0),1.60-X0-.06,(0,-.44,VB-.45-Z0),hypot(.44,VB-.45-Z0),(0,1,-.44/(-VB+.45+Z0)))
def outside(g,wins,doors,glass):
    from vien import disc
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;wins,doors=sh(wins),sh(doors);G0=glass;glass=[];SM=g(EXT,ST)
    tube=lambda Pt,r=.012,mat=ST,n=5:K.tube(g(EXT,mat),mat,np.array(Pt,float),r,n)
    def vb(w,u,y,at,o,W,h,d_,mat,a=0):
        p=t.pt(w,u,y,at,o);B(W,h,d_,p,mat,rz=a) if w in(0,2) else B(d_,h,W,p,mat,rx=-a)
    def leaf(u,y,an,l,z,w=.30,mat=ST):   # one plaster leaf lying on the front, raised along its middle
        c_,s_=cos(an),sin(an);E=[(0,0,.0),(.25,w*.7,0),(.55,w,0),(.82,w*.5,0),(1,0,0),(.82,-w*.5,0),(.55,-w,0),(.25,-w*.7,0),(.5,0,.030)]
        N=np.array([(u+(c_*a-s_*b)*l,y+(s_*a+c_*b)*l,z+q) for a,b,q in E]);k=8;F=[[8,(i+1)%k,i] for i in range(k)];g(EXT,mat).add(mat,N,np.array(F),np.zeros((9,2)))
    def spray(u,y,s_,q=1.,z=Z1+.012,up=1):   # a curling stem with leaves and a round fruit
        C=[(u+s_*q*(.62*v),y+up*q*(.20*sin(v*3.3)),z+.012) for v in np.linspace(0,1,9)];e=C[-1];C+=[(e[0]+s_*q*(.10*sin(a)),e[1]-up*q*(.10-.10*cos(a)),z+.012) for a in np.linspace(.4,4.2,7)];tube(C,.013*q)
        for k,(v,an,l) in enumerate(((.18,1.2,.20),(.34,-.7,.18),(.52,.95,.19),(.70,-1.1,.17),(.86,.5,.15))):
            p=(u+s_*q*.62*v,y+up*q*.20*sin(v*3.3));a=an*up;leaf(p[0],p[1],a if s_>0 else pi-a,l*q,z)
        disc(SM,ST,e[0]+s_*q*.02,e[1]-up*q*.10,z+.014,.045*q,.02,10)
    def head(w,a,b,hi,at,ys,wide=.15,key=1):   # an arch of plaster round the head of an opening
        c=(a+b)/2;r=(b-a)/2;e=(hi-ys)/r;n=13
        for i in range(n):
            q0,q1=pi*i/n,pi*(i+1)/n;q=(q0+q1)/2;R_=r+wide/2;p0=(c+R_*cos(q0),ys+(e*r+wide/2)*sin(q0));p1=(c+R_*cos(q1),ys+(e*r+wide/2)*sin(q1))
            vb(w,(p0[0]+p1[0])/2,(p0[1]+p1[1])/2,at,.03,wide,hypot(p1[0]-p0[0],p1[1]-p0[1])+.012,.07,ST,atan2(p1[1]-p0[1],p1[0]-p0[0])-pi/2)
        if key:vb(w,c,hi+wide*.55,at,.05,.16,wide+.12,.11,ST)
    def fan(w,c,ys,r,e,at,o=-.075):   # bars like the rays of a sun
        for q in(pi/6,pi/3,pi/2,2*pi/3,5*pi/6):
            L=r*(1/np.sqrt(cos(q)**2+(sin(q)/e)**2));a0=.26*r;vb(w,c+(L+a0)/2*cos(q),ys+(L+a0)/2*sin(q),at,o,L-a0,.026,.03,WH,q)
        for i in range(7):q=pi*(i+.5)/7;vb(w,c+.26*r*cos(q),ys+.26*r*sin(q),at,o,.026,pi*.26*r/7+.012,.032,WH,q)
        vb(w,c,ys,at,o,2*r,.05,.035,WH)
    def shut(w,u,lo,hi,at,W):   # one louvered leaf standing open against the wall
        h=hi-lo;yc=(lo+hi)/2
        for q in(-1,1):bar(w,u+q*(W/2-.03),yc,at,.05,.06,h,.035,SH)
        for y in(lo+.05,lo+h*.42,hi-.05):bar(w,u,y,at,.05,W-.1,.09,.033,SH)
        bar(w,u,yc,at,.038,W-.1,h-.1,.012,SH)
        for y in np.arange(lo+.14,hi-.10,.085):
            if abs(y-lo-h*.42)>.07:bar(w,u,y,at,.050,W-.12,.05,.016,SH)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;H=hi-lo;r=W/2;t.sash(glass,w,a,b,lo,hi,at,1,cross=False);al=w in(0,2);ou=1 if w>1 else -1
        if lo>V and w in(1,3):   # the long slits of the attic: boards set at a slant
            for i in range(4):bar(w,c,lo+H*(i+.5)/4,at,-.05,W,.035,.05,SH)
            bar(w,c,hi+.05,at,.015,W+.16,.08,.04,ST);bar(w,c,lo-.04,at,.03,W+.16,.07,.08,ST);continue
        arch=al and(w==2 or lo>V or H<.8)
        if arch:
            e=.5*W if H>.8 else H-.06;ys=hi-e;q=e/r;f=lambda u:ys+q*sqrt(max(r*r-(u-c)**2,0));d=.26 if lo<V else .22
            fill(g(EXT,SK),SK,True,at+.004*ou,at-d*ou,a,b,hi,f,14);head(w,a,b,hi,at,ys,.15 if H>.8 or lo<V else .12);fan(w,c,ys,r,q,at)
            if H>.8:
                bar(w,c,(lo+ys)/2,at,-.075,.04,ys-lo,.032,WH)
                for y in np.linspace(lo+.02,ys,4)[:-1]:bar(w,c,y,at,-.075,W,.035,.03,WH)
                for u in(a-.075,b+.075):bar(w,u,(lo+ys)/2,at,.03,.15,ys-lo,.07,ST);bar(w,u,ys,at,.05,.22,.08,.11,ST)
                bar(w,c,lo-.06,at,.06,W+.42,.11,.20,ST)
                if lo<V:
                    for u in(c-.42,c+.42):bar(w,u,lo-.19,at,.04,.10,.16,.12,ST)
                    for s_ in(-1,1):shut(w,c+s_*(W/2+.15+.005+.0),lo,ys-.05,at,.01) if 0 else None
        else:
            for u in(a+.02,b-.02,c):bar(w,u,(lo+hi)/2,at,-.07,.045,H,.035,WH)
            for y in(lo+.02,lo+H*.66,hi-.02):bar(w,c,y,at,-.07,W,.045,.035,WH)
            bar(w,c,lo-.05,at,.045,W+.28,.09,.17,ST);bar(w,c,hi+.10,at,.02,W+.26,.18,.06,ST);bar(w,c,hi+.21,at,.05,W+.36,.05,.12,ST)
            if W>.95 and lo<V:
                for s_ in(-1,1):shut(w,c+s_*(W/2+.14+W/4),lo+.01,hi-.01,at,W/2-.02)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.021,at,-.16,b-a+.02,.05,.42,SF if lo<1 else ST)
        for u in(a-.075,b+.075):bar(w,u,(lo+hi+.05)/2,at,.03,.15,hi-lo+.05,.07,ST)
        if w==2 or hi-lo>2.2 and w==0 and abs(c)<.1:
            for u in(a-.075,b+.075):bar(w,u,hi+.09,at,.05,.22,.08,.11,ST)
        else:bar(w,c,hi+.10,at,.03,b-a+.30,.20,.07,ST);bar(w,c,hi+.22,at,.06,b-a+.42,.05,.13,ST)
    # the front: a base, pilasters between the bays, a band between the floors, a deep molding under the roof
    bar(2,0,-.10,Z1,.03,X1-X0+.06,.14,.10,ST)
    PX=(-5.58,-3.35,-1.14,1.14,3.35,5.58)
    for y0,y1 in((-.03,U-.34),(U+.06,EV-.34)):
        for x in PX:
            w_=.34 if abs(x)>5 else .28;B(w_,y1-y0,.07,(x,(y0+y1)/2,Z1+.03),ST);B(w_+.10,.26,.12,(x,y0+.13,Z1+.05),ST);B(w_+.07,.06,.10,(x,y1-.34,Z1+.05),ST);B(w_+.12,.09,.15,(x,y1-.045,Z1+.07),ST)
            for e in(-1,1):leaf(x+e*.02,y1-.29,pi/2-e*.45,.20,Z1+.066)
            leaf(x,y1-.29,pi/2,.22,Z1+.070)
    for y,h in((U-.14,1),(EV-.14,1.25)):
        B(X1-X0+.10,.20,.10,(0,y-.06,Z1+.045),ST);B(X1-X0+.20*h,.07,.24*h,(0,y+.085,Z1+.10*h),ST);B(X1-X0+.14,.05,.15*h,(0,y+.03,Z1+.065*h),ST)
        for x in np.arange(-5.6,5.61,.28):
            if y>U or abs(x)>1.95:B(.10,.07,.08,(x,y-.01,Z1+.12),ST)
    for x in(-4.3,-2.4,2.4,4.3):
        for s_ in(-1,1):spray(x+s_*.06,3.30 if x!=-2.4 else 3.42,s_,.62);
        disc(SM,ST,x,3.33 if x!=-2.4 else 3.45,Z1+.03,.06,.03,12)
    for x in(-4.3,-2.4,2.4,4.3):
        B(1.36,.30,.03,(x,.28,Z1+.012),ST) if x!=-2.4 else None;y=U+.24;B(1.36,.26,.03,(x,y,Z1+.012),ST)
        for s_ in(-1,1):leaf(x+s_*.05,y,0 if s_>0 else pi,.30,Z1+.028,.22);leaf(x+s_*.24,y,0 if s_>0 else pi,.26,Z1+.028,.20)
    # the other sides: corners, a band, a plain molding
    for w,at in((1,X0),(3,X1)):
        bar(w,0,-.10,at,.02,Z1-Z0+.04,.14,.08,ST);bar(w,0,U-.14,at,.02,Z1-Z0,.16,.05,ST);bar(w,0,EV-.14,at,.04,Z1-Z0+.1,.18,.10,ST)
        for z in(Z0+.17,Z1-.17):bar(w,z,(EV-.25)/2,at,.02,.34,EV-.25,.05,ST)
    for a,b,y in((X0,WO,-.10),(X0,X1,EV-.14)):bar(0,(a+b)/2,y,Z0,.02,b-a,.15,.07,ST)
    for x in(X0+.17,):bar(0,x,(EV-.25)/2,Z0,.02,.34,EV-.25,.05,ST)
    # the eaves: boards underneath, a board along the edge with a cut pattern
    XE,ZA,ZB=X1+O,Z0-O,Z1+O;SO='oak#b99a72';y=EV-.05
    for x0,x1,z0,z1 in((-XE,XE,Z1-.02,ZB-.02),(-XE,XE,ZA+.02,Z0+.02),(-XE+.02,X0+.02,Z0,Z1),(X1-.02,XE-.02,Z0,Z1)):
        n=max(1,round((x1-x0)/1.6));k=max(1,round((z1-z0)/1.6));[B((x1-x0)/n,.03,(z1-z0)/k,(x0+(x1-x0)*(i+.5)/n,y,z0+(z1-z0)*(j+.5)/k),SO) for i in range(n) for j in range(k)]
    for z in(ZA,ZB):B(2*XE,.14,.03,(0,EV-.045,z),WH);[B(.14,.10,.022,(x,EV-.145,z),WH,rz=pi/4) for x in np.arange(-XE+.12,XE-.05,.20)]
    for x in(-XE,XE):B(.03,.14,ZB-ZA,(x,EV-.045,0),WH);[B(.022,.10,.14,(x,EV-.145,z),WH,rx=pi/4) for z in np.arange(ZA+.12,ZB-.05,.20)]
    # hips, and where the lower roofs meet the attic
    b=XE-AX;yt=EV+b*RS
    for q in(-1,1):
        for s_ in(-1,1):
            p=np.array([q*XE,EV+.03,s_*ZB]);e=np.array([q*AX,yt+.03,s_*(ZB-b)]);K.tube(g(EXT,'#8d4a38'),'#8d4a38',np.array([p+(e-p)*v for v in(0,.5,1)]),.06,8)
        B(.05,.16,2*ZB-2*b,(q*(AX+.03),yt+.05,0),'#8d4a38')
        for s_ in(-1,1):
            L=hypot(b-O,(b-O)*RS);B(.05,.14,L,(q*(AX+.03),yt-(b-O)*RS/2+.06,s_*(ZB-b+(b-O)/2)),'#8d4a38',rx=s_*atan2(RS,1))
        B(.04,.12,Z1-Z0-.02,(q*(AX+.34),AR-(AX+.34)*SL-.02,-.15),WH)
        for s_ in(1,):pass
    K.tube(g(EXT,'#8d4a38'),'#8d4a38',np.array([(0,AR+.05,Z0-.30),(0,AR+.05,0),(0,AR+.05,Z1-.12)]),.07,8)
    an=atan2(SL,1);L=hypot(AX+.34,(AX+.34)*SL)
    for q in(-1,1):B(L,.16,.04,(q*(AX+.34)/2,AR-(AX+.34)*SL/2-.05,Z0-.30),WH,rz=-q*an);B(L,.03,.28,(q*(AX+.34)/2,AR-(AX+.34)*SL/2-.05,Z0-.15),SO,rz=-q*an)
    # the shaped top of the front, standing a little before the attic wall: thin courses follow its curve
    yc,yd=V+.50,V+2.62;TY=np.linspace(V+1.55,CT,400);CW=np.array([crown(v) for v in TY]);tip=lambda x:float(TY[np.where(CW>=min(abs(x),3.355))[0][-1]])
    def face(x0,x1,ya,yb,nx):   # a piece of the front and its back, in small squares, so that light and shade run on evenly
        xs=np.linspace(x0,x1,nx+1)
        for z,q in((Z1+.03,1),(Z1-.27,-1)):
            ny=max(1,round((max(tip(x) for x in xs) if yb is None else yb)-ya)*3) if yb is None else max(1,round((yb-ya)*3));P=[];F=[]
            for x in xs:
                t_=tip(x) if yb is None else yb;P+=[(x,ya+(t_-ya)*k/ny,z) for k in range(ny+1)]
            m_=ny+1
            for a in range(nx):
                for k in range(ny):u=a*m_+k;f=[(u,u+m_,u+m_+1),(u,u+m_+1,u+1)];F+=f if q>0 else [v[::-1] for v in f]
            P=np.array(P);g(EXT,SK).add(SK,P,np.array(F),P[:,:2],np.ones((len(P),3)),np.tile([0.,0,q],(len(P),1)))
    ya=EV+.16;XW=3.36;face(-XW,XW,ya,yc,16)
    for s_ in(-1,1):
        x0,x1=sorted((s_*1.92,s_*2.34));face(x0,x1,yc,yd,2);x0,x1=sorted((s_*2.34,s_*XW));face(x0,x1,yc,None,18)
    face(-2.34,2.34,yd,None,44);B(3.84,.05,.06,(0,yd+.02,Z1+.03),ST)
    for s_ in(-1,1):B(.02,V+1.66-ya,.30,(s_*XW,(V+1.66+ya)/2,Z1-.12),SK)
    C=[(crown(v),v) for v in np.linspace(V+1.70,CT-.002,40)]+[(0,CT)]
    for s_ in(-1,1):
        for (f0,y0),(f1,y1) in zip(C,C[1:]):
            l=hypot(f1-f0,y1-y0)
            if l>.004:B(l+.03,.07,.40,(s_*(f0+f1)/2,(y0+y1)/2+.01,Z1-.11),ST,rz=atan2(y1-y0,s_*(f1-f0)))
        B(.56,.08,.44,(s_*3.16,V+1.66,Z1-.11),ST);t.lathe([(0,0),(.16,0),(.16,.05),(.08,.09),(.07,.15),(.13,.24),(.19,.36),(.19,.46),(.13,.54),(.16,.58),(.10,.64),(.05,.74),(0,.80)],(s_*3.12,V+1.90,Z1-.11),14,ST)
        spray(s_*.30,V+2.86,s_,.95,Z1+.035);tube([(s_*(2.2+.16*cos(a)*(1-.1*a)),V+2.0+.16*sin(a)*(1-.1*a),Z1+.045) for a in np.linspace(0,7,20)],.02)
    disc(SM,ST,0,V+3.48,Z1+.045,.34,.03,28);disc(SM,ST,0,V+3.48,Z1+.065,.25,.02,24)
    for i in range(10):a=2*pi*i/10;leaf(.05*cos(a),V+3.48+.05*sin(a),a,.19,Z1+.085,.24)
    B(2*AX+.5,.08,.16,(0,V+.50,Z1+.06),ST)
    for x in(-1.9,1.9,-.625,.625):B(.20,1.75,.05,(x,V+1.42,Z1+.02),ST)
    # the balcony on its columns
    BZ_,bx0=Z1+1.33,1.90;B(2*bx0,.10,BZ_-Z1,(0,U-.052,(BZ_+Z1)/2),'limest#e6d6b8');B(2*bx0+.10,.09,.10,(0,U-.06,BZ_),ST);[B(.10,.09,BZ_-Z1,(s_*bx0,U-.06,(BZ_+Z1)/2),ST) for s_ in(-1,1)]
    for s_ in(-1,1):
        B(.24,.24,BZ_-Z1-.1,(s_*1.62,U-.22,(BZ_+Z1)/2),ST);x=s_*1.62;zc=BZ_-.22
        t.lathe([(0,0),(.20,0),(.20,.14),(.17,.18),(.19,.24),(.145,.30),(.15,1.3),(.125,3.02),(.16,3.06),(.15,3.11),(.20,3.20),(0,3.20)],(x,0,zc),20,ST);B(.44,.10,.44,(x,3.25,zc),ST);B(.24,.36,.24,(x,3.45,zc),ST) if 0 else None
    B(2*1.62,.22,.22,(0,U-.22,BZ_-.22),ST);[B(.24,.36,.24,(s_*1.62,3.47,BZ_-.22),ST) for s_ in(-1,1)]
    zr=BZ_-.07
    def rail(p,q,y,H=1.0,mat=IR):   # iron: a row of tall loops with a leaf between each pair
        p,q=np.array(p,float),np.array(q,float);L=hypot(*(q-p));al=abs(q[0]-p[0])>abs(q[1]-p[1]);n=max(1,round(L/.24));pt=lambda s_,h_:(*(p+(q-p)*s_/L)[:1],y+h_,(p+(q-p)*s_/L)[1]);c=(p+q)/2
        for h_,w_,d_ in((H,.055,.045),(H-.10,.02,.03),(.08,.03,.03)):B(*((L,d_,w_) if al else (w_,d_,L)),(c[0],y+h_,c[1]),mat)
        for i in range(n+1):B(.018,H,.018,(p[0]+(q[0]-p[0])*i/n,y+H/2,p[1]+(q[1]-p[1])*i/n),mat)
        for i in range(n):
            m_=L*(i+.5)/n;w_=L/n*.40;tube([pt(m_+w_*sin(v*2*pi),.10+.02+(H-.24)*(.5-.5*cos(v*2*pi))) for v in np.linspace(0,1,13)],.0075,mat,4)
            tube([pt(m_+.035*cos(v),H*.5+.035*sin(v)) for v in np.linspace(0,2*pi,8)],.008,mat,4);tube([pt(m_,.10),pt(m_,H*.5-.035)],.007,mat,4);tube([pt(m_,H*.5+.035),pt(m_,H-.11)],.007,mat,4)
    rail((-bx0+.07,zr),(bx0-.07,zr),U);[rail((s_*(bx0-.07),Z1+.02),(s_*(bx0-.07),zr),U) for s_ in(-1,1)]
    for s_ in(-1,1):B(.07,1.10,.07,(s_*(bx0-.07),U+.55,zr),IR);disc(g(EXT,IR),IR,s_*(bx0-.07),U+1.13,zr,.05,.05,10)
    # the terrace in front: a stone edge, tiles in the engine's floor, three broad steps
    zf=8.06;B(11.3,.34,zf-Z1,(0,-.28,(zf+Z1)/2),SF);B(11.4,.08,.34,(0,-.045,zf-.12),ST);[B(.30,.08,zf-Z1,(s_*5.55,-.045,(zf+Z1)/2),ST) for s_ in(-1,1)]
    for i in range(2):y=-.15*(i+1);B(4.6-.0*i,y-GY,.34,(-.6,(y+GY)/2,zf+.34*(i+.5)),SF);B(4.66,.05,.38,(-.6,y-.025,zf+.34*(i+.5)+.01),ST)
    for x,z in((-5.45,7.9),(5.45,7.9),(2.05,7.9),(-3.25,7.9)):pass
    # the back verandas: brick piers with arches of wood below, turned posts above
    zp=VB+.10;VX=(X0+.16,-3.15,-.75,1.32);B(1.60-X0,.36,Z0-VB+.16,((X0+1.60)/2,-.27,(Z0+VB-.16)/2),SF);B(1.60-X0+.06,.08,.30,((X0+1.60)/2,-.045,VB-.04),ST)
    for i,x in enumerate(VX):
        B(.30,3.10,.30,(x,1.55,zp),SK);B(.38,.10,.38,(x,3.08,zp),ST);B(.38,.18,.38,(x,.09,zp),ST)
        t.lathe([(0,0),(.075,0),(.075,.95),(.055,.98),(.085,1.05),(.06,1.12),(.07,1.3),(.05,2.0),(.075,2.08),(.055,2.14),(.075,2.20),(0,2.20)],(x,U,zp),12,SH);B(.17,.14,.17,(x,U+2.26,zp),SH)
    L=VX[-1]-VX[0];B(L+.34,.34,.24,((VX[0]+VX[-1])/2,U-.36,zp),SK);B(L+.50,.10,Z0-VB+.24,((VX[0]+VX[-1])/2,U-.052,(Z0+VB-.24)/2),'oak#8d7459');B(L+.54,.16,.05,((VX[0]+VX[-1])/2,U-.10,VB-.25),WH)
    for a,b in zip(VX,VX[1:]):
        f=lambda u,c=(a+b)/2,r=(b-a)/2-.15:2.72+.52*sqrt(max(1-((u-c)/r)**2,0));fill(g(EXT,SK),SK,True,zp+.10,zp-.10,a+.15,b-.15,U-.52,f,12)
        rail((a+.08,zp),(b-.08,zp),U,1.0)
        for s_,x in((1,a),(-1,b)):tube([(x+s_*(.06+.46*(1-cos(v*pi/2))),U+1.74+.44*sin(v*pi/2),zp) for v in np.linspace(0,1,7)],.018,SH);leaf(x+s_*.08,U+2.14,-.6 if s_>0 else pi+.6,.26,zp-.03,.26,SH)
    rail((VX[0],zp),(VX[0],Z0-.02),U);B(.10,1.0,.10,(1.50,U+.5,Z0-.06),SH);rail((1.50,zp),(1.50,Z0-.08),U)
    y0,y1=EV-.66,EV-1.10;zo=VB-.42;B(1.60-X0-.1,.12,.10,((X0+1.60)/2,U+2.36,zp),SH);an=atan2(y0-y1,Z0-zo);n=12
    for i in range(n):x=X0+.15+(1.60-X0-.3)*i/(n-1);B(.06,.09,hypot(Z0-zo,y0-y1),(x,(y0+y1)/2-.02,(Z0+zo)/2),'oak#8d7459',rx=-an)
    B(1.60-X0+.04,.13,.03,((X0+1.60)/2,y1+.0,zo-.02),WH)
    # steps down to the yard
    for i in range(2):y=-.15*(i+1);B(2.1,y-GY,.34,(-1.95,(y+GY)/2,VB-.16-.34*(i+.5)),SF);B(2.16,.05,.38,(-1.95,y-.025,VB-.16-.34*(i+.5)-.01),ST)
    # the wing: a cap on its low wall, a drain
    import gyre;from shapely.geometry import box as bx_;gyre.flat(g(EXT,'#b9b0a0'),'#b9b0a0',bx_(WO+.2,WB+.2,X1-.2,Z0),WT+.012)
    for a,b,z in((WO,X1,WB+.10),):B(b-a+.08,.07,.28,((a+b)/2,WT+.28,z),ST)
    for x in(WO+.10,X1-.10):B(.28,.07,Z0-WB,(x,WT+.28,(Z0+WB)/2),ST)
    for x,z,y0,y1 in((X0-.07,Z0+.5,GY,EV-.2),(X1+.07,Z0+.5,GY,EV-.2),(X0-.07,Z1-.5,GY,EV-.2),(X1+.07,Z1-.5,GY,EV-.2)):B(.09,y1-y0,.09,(x,(y0+y1)/2,z),WH)
    G0+=[(w,a,b,lo,hi,at-((TH if w>1 else -TH) if w in(0,2) or abs(at)>2.9 else 0)) for w,a,b,lo,hi,at in glass]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    Pm='white'
    def cove(n,rs,mat=Pm):
        r=IX[n];x0,x1,z0,z1=ROOMS[r][2:6];y=Y0[r]+HH[r];m=g((r,4),mat)
        for w,h,d,c in((x1-x0-.01,.10,.12,((x0+x1)/2,y-.05,z0+.06)),(x1-x0-.01,.10,.12,((x0+x1)/2,y-.05,z1-.06)),(.12,.10,z1-z0-.01,(x0+.06,y-.05,(z0+z1)/2)),(.12,.10,z1-z0-.01,(x1-.06,y-.05,(z0+z1)/2))):vic.bx(m,mat,w,h,d,c)
        if rs:
            cx,cz=(x0+x1)/2,(z0+z1)/2
            for rad,w in((rs,.028),(rs*.70,.020),(rs*.28,.028)):K.tube(m,mat,np.array([(cx+rad*cos(v),y-.008,cz+rad*sin(v)) for v in np.linspace(0,2*pi,25)]),w,6)
            for i in range(10):
                v=i*pi/5;K.tube(m,mat,np.array([(cx+rs*(.32+.34*k)*cos(v+.25*sin(k*pi)),y-.006,cz+rs*(.32+.34*k)*sin(v+.25*sin(k*pi))) for k in(0,.33,.66,1)]),.016,5)
    for q,rs in(('parlor',.44),('dining',.36),('main',.38),('lib',.40),('shop',0),('three',.26),('two',.26)):cove(q,rs)
    # ceilings of painted boards in the passages and the workroom
    for n,c in(('hall','gloss#d9e0cf'),('work','gloss#e2dcc6')):
        r=IX[n];x0,x1,z0,z1=ROOMS[r][2:6];y=Y0[r]+HH[r]
        for z in np.arange(z0+.35,z1-.1,.70):vic.bx(g((r,4),c),c,x1-x0-.01,.07,.09,((x0+x1)/2,y-.036,z)) if not(n=='hall' and S0-.05<z<2.65) else vic.bx(g((r,4),c),c,SX-x0-.03,.07,.09,((x0+SX)/2,y-.036,z))
    # an arch across the passage where the stairs begin, on two slim pilasters
    for n,z in(('hall',3.75),('hallu',3.45)):
        r=IX[n];y0=Y0[r];yt=y0+HH[r]-.002;a,b=-P+.14,P-.14;rr=(b-a)/2;ys=y0+2.42 if n=='hall' else y0+2.28;f=lambda u:ys+.66*sqrt(max(rr*rr-u*u,0));m=g((r,5),Pm)
        fill(m,Pm,True,z+.11,z-.11,a,b,yt,f,16)
        for s in(-1,1):
            x=s*(P-.07);vic.bx(m,Pm,.14,ys-y0,.22,(x,(ys+y0)/2,z));vic.bx(m,Pm,.14,yt-ys,.22,(x,(yt+ys)/2,z));vic.bx(m,Pm,.20,.08,.30,(s*(P-.10),ys,z));vic.bx(m,Pm,.17,.20,.27,(s*(P-.085),y0+.10,z))
        for i in range(14):q0,q1=pi*i/14,pi*(i+1)/14;p0,p1=(rr*cos(q0),ys+.66*rr*sin(q0)),(rr*cos(q1),ys+.66*rr*sin(q1));vic.bx(m,Pm,hypot(p1[0]-p0[0],p1[1]-p0[1])+.01,.05,.27,((p0[0]+p1[0])/2,(p0[1]+p1[1])/2+.02,z),0,0,atan2(p1[1]-p0[1],p1[0]-p0[0]))
        vic.bx(m,Pm,.14,.24,.28,(0,f(0)+.10,z))
    # the attic: rafters and ties of dark wood under white boards
    r=IX['attic'];m=g((r,4),WD)
    for z in np.linspace(-5.2,5.2,8):
        if S0-.2<z<3.3 and 0:continue
        for s in(-1,1):L=hypot(2.6,2.6*SL);vic.bx(m,WD,L,.11,.09,(s*1.3,V+HK+SL*1.3-.065,z),0,0,-s*atan2(SL,1))
        vic.bx(m,WD,2.0,.10,.07,(0,V+HK+SL*1.6-.06,z))
    vic.bx(m,WD,.10,.16,11.98,(0,V+HK+SL*2.6-.10,0))
REG=dict(n='Lagos town house',model='Town house, Lagos',style='Lagos 1890s',look=2,after='djen',heat='AC',tp="[('bt_wood',None)]",ent=['hall',0,5.2,0],
 note='The plaster fruit and leaves on the front and the iron rails are our own drawing.',
 hs=dict(sky='sky2',yr=1895,sz='Large',r0=0,d='A long passage runs from the street to the back yard with rooms on both sides. Downstairs are a cloth shop and its sewing workroom, a parlor and the kitchen; upstairs the family lives behind a balcony. Under the iron roof an airy attic has become a music room. At the back two verandas look over the yard.',f='ML'),
 lot="""n='Lagos town house',D=18.6,gy=.45,dx=8.9,px=0,front=(0,8.9),drive=(4.0,1.4),ground='lawn',yard='lagos',lab=14.2,letter='mblack',
  body=[(-5.74,5.74,-6.44,6.44),(1.56,5.74,-11.84,-6.44)],flat=[],step=[(-5.65,5.65,6.44,8.06,0,0),(-2.9,1.7,8.04,8.74,0,-.45),(-5.74,1.6,-8.56,-6.44,0,0),(-3.0,-.9,-9.24,-8.54,-.45,0)],low=[],
  path=[(0,8.7),(0,8.0)],back=[(-1.95,-10.4,0),(-1.95,-9.1,0)],wstep=[],edge=[(-5.74,5.74,-11.84,8.06)],
  lamps=[(.9,6.7,2.3,.7),(-1.3,-6.7,2.3,.6)],park=[('car_classic',8.9,1.0,'#3f6f7d',pi*0,.0)]""",
 yard="[]")
PV={'ext.0':(.86,.55,.42),'ext.1':(.86,.60,.46),'ext.2':(.60,.33,.26),'ext.3':(.66,.60,.52),'trenc':(.25,.48,.38)}
