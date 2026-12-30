"""A courtyard house of golden sandstone as built by trading families in the desert towns of Rajasthan in the 1800s: a raised front with stone benches, three carved balconies over the street, rooms and galleries round an open court, and terraces on the roof. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi,sin,cos
from ext import *
from arches import fill
from dome import strut
G,U,U2=0,3.65,7.10;H1,H2,H3=3.3,3.1,2.7;GY=-.75;EXT=22;WOOD='oak#8c6238';ST='limest#ffe3ac';SD='limest#f0cd94';BLOCKS=True
SLB=(.72,.58,.38);TIL=(.70,.60,.44);STO=(.66,.52,.34);WHT=(.78,.72,.62)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,ZB_,ZF_=-6.3,6.3,-8.4,7.4;CL,CR,CB,CF=-3.0,3.0,-3.0,3.6;GW=1.05;IL,IR,IB,IF=CL+GW,CR-GW,CB+GW,CF-GW   # the court, and the edge of the gallery round it
SX0,SX1,SZ0,SZ1=5.2,6.3,-2.0,2.75
JH=((-3.9,2.0,.95),(0,2.3,1.05),(3.9,2.0,.95))   # the three balconies: middle, width, depth
ROOMS=[R('entry','Entry passage',-1.2,1.2,3.74,ZF_,SLB,pi),R('guest','Reception room',A,-1.34,3.74,ZF_,TIL,.5),R('office','Office for the family business',1.34,B_,3.74,ZF_,TIL,-.5),R('kitchen','Kitchen',A,-3.14,-.6,CF,STO,.5),R('store','Grain and spice store',A,-3.14,CB,-.74,STO,.3),
 R('stair','Stair hall',3.14,B_,CB,CF,SLB,0),R('long','Long hall on the court',A,B_,-5.4,-3.14,SLB,pi/2),R('dining','Dining room',A,-1.6,ZB_,-5.54,TIL,.5),R('mech','Laundry and utility room',-1.46,.70,ZB_,-5.54,STO,0),R('bath','Downstairs bathroom',.84,3.0,ZB_,-5.54,WHT,0),R('small','Downstairs bedroom',3.14,B_,ZB_,-5.54,TIL,-.4),
 R('hallu','Upstairs hall',3.14,B_,CB,CF,SLB,0,U,H2),R('salon','Painted salon',A,1.34,3.74,ZF_,TIL,.6,U,H2),R('lib','Library',1.48,B_,3.74,ZF_,TIL,-.5,U,H2),R('swing','Hall with the swing',A,-3.14,CB,CF,TIL,.3,U,H2),R('main','Main bedroom',A,-1.6,ZB_,-3.14,TIL,.5,U,H2),
 R('hallb','Back hall',-1.46,B_,-4.5,-3.14,SLB,-pi/2,U,H2),R('dress','Dressing room',-1.46,.70,ZB_,-4.64,TIL,0,U,H2),R('bathu','Upstairs bathroom',.84,3.0,ZB_,-4.64,WHT,0,U,H2),R('two','Second bedroom',3.14,B_,ZB_,-4.64,TIL,-.4,U,H2),
 R('roofr','Block printing studio',3.14,B_,CB,CF,TIL,0,U2,H3),R('summer','Summer bedroom',3.14,B_,ZB_,-3.14,TIL,-.4,U2,H3),
 R('front','Front step with stone benches',-2.2,2.2,7.54,8.90,SLB,.1,G,3.0),R('court','Court',CL,CR,CB,CF,SLB,pi,G,3.3),
 R('galf','Gallery, street side',CL,CR,IF,CF,SLB,pi/2,U,2.6),R('gall','Gallery, west side',CL,IL,IB,IF,SLB,0,U,2.6),R('galr','Gallery, east side',IR,CR,IB,IF,SLB,0,U,2.6),R('galb','Gallery, back',CL,CR,CB,IB,SLB,pi/2,U,2.6),
 *[R(f'jh{i}',n,c-w/2,c+w/2,7.54,7.54+d,SLB,.1,U,2.4) for i,(n,(c,w,d)) in enumerate(zip(('Carved balcony, west','Carved balcony over the door','Carved balcony, east'),JH))],
 R('terrf','Front roof terrace',A,B_,3.74,ZF_,SLB,.4,U2,2.6),R('terrw','West roof terrace',A,-3.14,CB,CF,SLB,0,U2,2.6),R('terrb','Back roof terrace',A,2.86,ZB_,-3.14,SLB,.4,U2,2.6)]
IX={q[0]:i for i,q in enumerate(ROOMS)};D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi:(IX[r],w,c-b/2,c+b/2,lo,hi,1)
DOORS=[D_('entry','guest',5.15,6.05,2.2),D_('entry','office',5.15,6.05,2.2),D_('entry','court',-.75,.75,2.7),D_('entry','front',-.70,.70,2.5),D_('guest','kitchen',-5.5,-4.6,2.15),D_('kitchen','court',.85,1.80,2.45),D_('kitchen','store',-5.0,-4.15,2.1),D_('store','long',-5.6,-4.7,2.15),
 D_('stair','court',.35,1.45,2.55),D_('office','stair',3.45,4.35,2.15),D_('stair','long',3.5,4.5,2.3),*[D_('long','court',c-.62,c+.62,2.7) for c in(-2.05,0,2.05)],D_('long','dining',-4.6,-3.4,2.3),D_('long','mech',-.80,.05,2.1),D_('long','bath',1.5,2.35,2.1),D_('long','small',4.3,5.2,2.15),
 D_('hallu','lib',3.45,4.35,2.15),D_('hallu','hallb',3.45,4.4,2.2),D_('hallu','galr',.30,1.30,2.35),D_('salon','lib',5.1,6.1,2.2),D_('salon','galf',-.62,.62,2.5),D_('salon','swing',-5.2,-4.2,2.2),D_('swing','gall',-.30,.90,2.5),D_('swing','main',-5.4,-4.5,2.15),
 D_('main','hallb',-4.30,-3.45,2.15),D_('main','dress',-6.7,-5.85,2.1),D_('main','galb',-2.70,-1.80,2.35),D_('hallb','galb',-.10,.90,2.35),D_('hallb','dress',-.95,-.15,2.1),D_('hallb','bathu',1.45,2.3,2.1),D_('hallb','two',4.3,5.2,2.15),
 *[D_('salon' if i<2 else 'lib',f'jh{i}',c-.42,c+.42,2.2) for i,(c,w,d) in enumerate(JH)],D_('roofr','summer',3.45,4.35,2.1),D_('terrf','roofr',3.45,4.4,2.15) if 0 else D_('roofr','terrf',3.45,4.4,2.15),D_('summer','terrb',-5.1,-4.2,2.15)]
WIN=[W_('guest',2,-5.1,.85,.95,2.3),W_('guest',2,-3.0,.85,.95,2.3),W_('office',2,3.0,.85,.95,2.3),W_('office',2,5.1,.85,.95,2.3),W_('kitchen',3,2.75,.80,1.05,2.3),W_('store',3,-1.85,.70,1.45,2.3),W_('stair',1,-1.55,.80,.95,2.3),W_('stair',1,2.65,.80,.95,2.3),
 W_('dining',0,-5.05,.95,.90,2.3),W_('dining',0,-2.85,.95,.90,2.3),W_('mech',0,-.38,.70,1.45,2.3),W_('bath',0,1.92,.70,1.45,2.3),W_('small',0,4.72,.95,.90,2.3),
 W_('salon',2,-5.65,.62,.70,2.2),W_('salon',2,-2.02,.72,.70,2.2),W_('lib',2,2.02,.72,.70,2.2),W_('lib',2,5.65,.62,.70,2.2),W_('salon',0,-1.75,.80,.75,2.2),W_('lib',0,2.25,.80,.75,2.2),W_('hallu',1,-1.35,.80,.75,2.2),W_('hallu',1,2.15,.70,.75,2.2),W_('swing',3,-1.35,.80,.75,2.2),W_('swing',3,2.0,.80,.75,2.2),
 W_('main',0,-5.05,.95,.75,2.2),W_('main',0,-2.85,.95,.75,2.2),W_('dress',0,-.38,.70,1.35,2.2),W_('bathu',0,1.92,.70,1.35,2.2),W_('two',0,4.72,.95,.75,2.2),W_('hallb',2,2.25,.80,.75,2.2),
 W_('roofr',1,-1.35,.90,.85,2.1),W_('roofr',1,2.0,.90,.85,2.1),W_('summer',0,4.72,.95,.75,2.1),W_('summer',1,-7.1,.90,.75,2.1)]
fl=lambda a,b,n:dict(a=IX[a],b=IX[b],x0=SX0,x1=SX1,z0=SZ0,z1=SZ1,ax=1,s=-1,n=n,well=[SX0,SX1,SZ0,SZ1-.45],mt=ST,rail=1,frame=WOOD)
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='havel',rail=WOOD,midrail=False,ground=1,gy=GY,lot=[0,0,9,12],path=[0,0,10.6],foot=[0,-.5,7,9],rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},
 way=[D_('galf','gall',CL+.05,IL-.05,2.2),D_('galf','galr',IR+.05,CR-.05,2.2),D_('galb','gall',CL+.05,IL-.05,2.2),D_('galb','galr',IR+.05,CR-.05,2.2),D_('terrf','terrw',A+.15,-3.3,2.2),D_('terrb','terrw',A+.15,-3.3,2.2)],
 bare=[],sky=[],stairs=[fl('stair','hallu',19),fl('hallu','roofr',18)])
X=6.44;ZB,ZF=-8.54,7.54;RX=3.0;RF=3.74;PT=U2+1.20;RY=U2+H3+.24;RT=RY+.36;I=.14;ZS=8.90
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    W(2,3,-X,X,GY,-.06,ZF);W(2,0,-X,X,-.06,PT,ZF);W(0,3,-X,X,GY,-.06,ZB);W(0,0,-X,RX,-.06,PT,ZB);W(0,0,RX,X,-.06,RT,ZB);W(1,0,ZB,ZF,GY,PT,-X);W(3,0,ZB,RF,GY,RT,X);W(3,0,RF,ZF,GY,PT,X)
    # round the court
    W(2,1,CL,CR,-.02,PT,CB);W(3,1,CB,CF,-.02,PT,CL);W(0,1,CL,CR,-.02,PT,CF);W(1,1,CB,CF,-.02,RT,CR)
    # the low walls of the terraces from inside
    W(0,1,A,B_,U2-.02,PT,ZF_);W(3,1,ZB_,ZF_,U2-.02,PT,A);W(1,1,RF,ZF_,U2-.02,PT,B_);W(2,1,A,RX,U2-.02,PT,ZB_)
    W(2,1,CL-I,RX,U2-.02,PT,CF+I);W(1,1,CB-I,CF+I,U2-.02,PT,CL-I);W(0,1,CL-I,RX,U2-.02,PT,CB-I)
    # the rooms on the roof
    W(2,1,RX,X,U2-.02,RT,RF);W(1,1,ZB,CB-I,U2-.02,RT,RX);W(1,1,CB-I,CB,PT-.02,RT,RX);W(1,1,CF,RF,PT-.02,RT,RX)
    s.PL.append((EXT,20,(RX+I,RY,ZB+I),(1,0,0),(0,0,1),X-RX-2*I,RF-ZB-2*I,(0,1,0),COL[2],[]))
    W(2,1,RX+I,X-I,RY,RT,ZB+I);W(0,1,RX+I,X-I,RY,RT,RF-I);W(3,1,ZB+I,RF-I,RY,RT,RX+I);W(1,1,ZB+I,RF-I,RY,RT,X-I)
    # the raised step before the door
    W(2,3,-2.2,2.2,GY,-.03,ZS);W(1,3,ZF,ZS,GY,-.03,-2.2);W(3,3,ZF,ZS,GY,-.03,2.2)
def lob(a,b,y1,rise=.42,n=7,m=.05):   # an arch of n small curves: the top of its opening over a..b
    c=(a+b)/2;r=(b-a)/2;q=min(r*2.05/n,rise*.62);t=pi*(np.arange(n)+.5)/n;cx=c+(r-q*.92)*np.cos(t);cy=y1-m-rise+(rise-q)*np.sin(t)
    def f(u):
        d=q*q-(u-cx)**2;v=np.where(d>0,cy+np.sqrt(np.maximum(d,0)),-9.);return max(y1-m-rise,float(v.max()))
    return f
PIL=[(0,0),(.105,0),(.105,.09),(.070,.13),(.095,.21),(.095,.27),(.060,.36),(.055,.80),(.066,.83),(.066,.87),(.055,.90),(.050,1.52),(.075,1.60),(.060,1.66),(.105,1.80),(.115,1.86),(.115,1.92),(0,1.92)]   # a slim column with a vase for a foot
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;m=g(EXT,ST)
    col=lambda x,y,z,h,r=1.,n=10,mat=ST:t.lathe([(a*r,b*h/1.92) for a,b in PIL],(x,y,z),n,mat)
    turn=lambda w,a:dict(rz=a) if w in(0,2) else dict(rx=a)
    def rose(w,u,y,at,o,s,m1=ST,m2=SD):   # a carved flower: two squares turned over each other and a boss
        for a in(0,pi/4):bar(w,u,y,at,o,s,s,.016,m2,**turn(w,a))
        bar(w,u,y,at,o+.012,s*.40,s*.40,.016,m1,**turn(w,pi/4))
    def band(w,a,b,y,at,o=.0,h=.20,step=.24):   # a carved band between two mouldings
        bar(w,(a+b)/2,y,at,o+.012,b-a,h,.024,SD);n=max(1,round((b-a)/step))
        for e in(-1,1):bar(w,(a+b)/2,y+e*(h/2+.03),at,o+.035,b-a+.02,.06,.07,ST)
        for i in range(n):rose(w,a+(b-a)*(i+.5)/n,y,at,o+.030,h*.70)
    def eave(w,a,b,y,at,dp,th=.045,dr=.36,br=.55):   # a thin sloping slab of stone that shades what is below it, on small brackets
        s=1 if w>1 else -1;L=b-a;c=(a+b)/2;an=np.arctan(dr);bar(w,c,y-dr*dp/2,at,dp/2,L,th,dp/cos(an),ST,**(dict(rx=s*an) if w in(0,2) else dict(rz=-s*an)));bar(w,c,y+.03,at,.05,L,.07,.10,ST)
        k=max(2,round(L/br)+1)
        for i in range(k):
            u=a+.10+(L-.20)*i/(k-1)
            bar(w,u,y-.10,at,dp*.22,.075,.11,dp*.44,SD);bar(w,u,y-.20,at,dp*.12,.065,.10,dp*.24,ST)
    def jali(w,a,b,y0,y1,at,o,p=.125,b_=.017,mat=ST):   # a pierced stone screen: slanting bars both ways, a small flower where every other pair meets
        s=1 if w>1 else -1;W=b-a;H=y1-y0;n=max(2,round(W/p));q=W/n;k=max(2,round(H/q));r=H/k;P=lambda u,y:t.pt(w,u,y,at,o);N=np.array(((0,0,-1),(-1,0,0),(0,0,1),(1,0,0))[w],float);M=g(EXT,mat)
        for i in range(-k+1,n):
            j0,j1=max(0,-i),min(k,n-i)
            if j1>j0:
                strut(M,mat,np.array(P(a+q*(i+j0),y0+r*j0)),np.array(P(a+q*(i+j1),y0+r*j1)),N,b_,.030);strut(M,mat,np.array(P(b-q*(i+j0),y0+r*j0)),np.array(P(b-q*(i+j1),y0+r*j1)),N,b_,.030)
        for y in(y0,y1):bar(w,(a+b)/2,y,at,o,W+.03,.035,.045,mat)
    def scal(w,a,b,hi,at,rise=.40,n=7,dp=.13,mat=ST,k=15,face=True):   # a door head filled in to an arch of small curves, with a raised edge
        s=1 if w>1 else -1;f=lob(a,b,hi,rise,n);fill(g(EXT,mat),mat,w in(0,2),at+s*.004,at-s*dp,a,b,hi,f,k);W=b-a
        if not face:return
        for e in(-1,1):
            x=(a if e<0 else b)+e*.10;bar(w,x,(hi+.02)/2+f0,at,.022,.20,hi+.02,.05,ST);p=t.pt(w,x,f0,at,.075);col(*p,hi-.06,.62,8)
        bar(w,(a+b)/2,hi+.09,at,.026,W+.46,.18,.06,ST);bar(w,(a+b)/2,hi+.205,at,.05,W+.56,.05,.11,ST)
        for e in(-1,1):rose(w,(a+b)/2+e*(W*.36),hi-.03-rise*.18,at,.012,min(.15,rise*.36))
        n_=max(3,round((W+.4)/.22))
        for i in range(n_):rose(w,a-.2+(W+.4)*(i+.5)/n_,hi+.09,at,.062,.12)
    f0=0
    crt=lambda w,a,b,at:(w==2 and abs(at-CB)<.05 or w==0 and abs(at-CF)<.05) and abs((a+b)/2)<CR or w==3 and abs(at-CL)<.05 or w==1 and abs(at-CR)<.05 and (a+b)/2>CB
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at,1);street=w==2 and at>ZF-.1;up=lo>U and lo<U2
        for q in(a+.02,b-.02,c):bar(w,q,(lo+hi)/2,at,-.07,.045,hi-lo,.035,WOOD)
        for y in(lo+.02,(lo+hi)/2,hi-.02):bar(w,c,y,at,-.07,W,.045,.035,WOOD)
        bar(w,c,lo-.04,at,.035,W+.30,.07,.13,ST)
        for e in(-1,1):bar(w,c+e*(W/2+.065),(lo+hi)/2,at,.018,.13,hi-lo+.02,.05,ST)
        s=1 if w>1 else -1;fill(m,ST,w in(0,2),at+s*.004,at-s*.05,a,b,hi,lob(a,b,hi,.22,5,.02),9)
        bar(w,c,hi+.07,at,.022,W+.30,.14,.06,ST)
        for i in range(5):rose(w,c+(W+.14)*(i-2)/5,hi+.07,at,.055,.10)
        if street or w==0 and at<ZB+.1:
            eave(w,a-.24,b+.24,hi+.26,at,.36,br=.42);bar(w,c,lo-.19,at,.012,W+.22,.18,.03,SD);[rose(w,c+e*W*.32,lo-.19,at,.028,.13) for e in(-1,0,1)]
        if street:
            jali(w,a+.01,b-.01,lo+.02,lo+(hi-lo)*(.44 if up else .40),at,-.02)
            if not up:
                for u in np.linspace(a+.09,b-.09,5):bar(w,u,(lo+hi)/2+.1,at,-.02,.016,hi-lo-.35,.016,'black')
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a;bar(w,c,lo-.021,at,-.07,W+.02,.05,.18,ST);f0=lo
        if w==2 and at>ZF-.1 and lo<U-1:continue
        if crt(w,a,b,at) or w==2 and at>ZF-.1:
            f=lob(a,b,hi,.44 if W>1.1 else .30,7 if W>.9 else 5);s=1 if w>1 else -1;fill(m,ST,w in(0,2),at+s*.004,at-s*.13,a,b,hi,f,15)
            for e in(-1,1):
                x=(a if e<0 else b)+e*.085;bar(w,x,(lo+hi)/2,at,.018,.17,hi-lo,.04,ST);p=t.pt(w,x,lo,at,.06);col(*p,hi-lo-.04,.60,8)
            bar(w,c,hi+.08,at,.022,W+.42,.16,.05,ST);bar(w,c,hi+.185,at,.045,W+.50,.05,.10,ST);n=max(3,round((W+.36)/.20))
            for i in range(n):rose(w,c+(W+.36)*((i+.5)/n-.5),hi+.08,at,.050,.12)
            for e in(-1,1):rose(w,c+e*W*.40,hi-.10,at,.012,.12)
        else:
            for e in(-1,1):bar(w,c+e*(W/2+.07),(lo+hi)/2,at,.018,.14,hi-lo,.05,ST)
            bar(w,c,hi+.07,at,.022,W+.30,.14,.06,ST);eave(w,a-.25,b+.25,hi+.26,at,.45,br=.5)
    # the street door: three frames set one in the other, a blind arch above
    z=ZF;hi=2.5
    for i,(e_,o) in enumerate(((.70,.05),(.88,.10),(1.08,.06))):
        for e in(-1,1):bar(2,e*(e_+.09),hi/2+.02*i,z,o/2,.18,hi+.04*i,o,(ST,SD,ST)[i])
        bar(2,0,hi+.10+.17*i,z,o/2,2*e_+.36,.17,o,(ST,SD,ST)[i])
    for i in range(15):rose(2,-.98+.14*i,hi+.27,z,.105,.115)
    for e in(-1,1):
        for i in range(17):rose(2,e*.97,.10+.142*i,z,.105,.115)
        col(e*1.17,0,z+.13,2.55,.95,12);bar(2,e*1.17,2.70,z,.13,.30,.30,.26,ST)
    bar(2,0,2.98,z,.09,2.9,.08,.18,ST)
    # the raised step: a stone bench on each side of the door, steps down to the street
    for e in(-1,1):
        B(.90,.38,1.24,(e*1.73,.19,8.26),SD);B(.98,.07,1.32,(e*1.72,.415,8.25),ST);[rose(2,e*1.73+(k-1)*.28,.20,8.88,.012,.17) for k in range(3)];[rose(1 if e>0 else 3,8.26+(k-1)*.36,.20,e*1.28,.012,.17) for k in range(3)]
    t.steps(-1.15,1.15,ZS,1,3,ST)
    # carved bands along the front, and a deep eave under the wall of the terrace
    J=[(c-w/2-.12,c+w/2+.12) for c,w,d in JH]
    band(2,-X,X,3.28,ZF,0,.17,.27);bar(2,0,.0,ZF,.03,2*X,.12,.06,ST) if 0 else [bar(2,e*4.32,-.03,ZF,.035,4.24,.10,.07,ST) for e in(-1,1)];bar(0,0,-.03,ZB,.035,2*X,.10,.07,ST)
    for e in(-1,1):   # slim shafts at the corners of the front
        for y0,y1 in((0,3.14),(3.46,6.55)):bar(2,e*(X-.13),(y0+y1)/2,ZF,.03,.26,y1-y0,.06,ST);col(e*(X-.13),y0,ZF+.09,y1-y0,.95,8)
    band(0,-X,X,3.28,ZB,0,.14,.40);eave(2,-X,X,6.86,ZF,.62,.055,.30,.62);eave(0,-X,X,6.86,ZB,.42,.05,.30,.95)
    n=13   # blind arches on the front of the terrace wall, a row of small leaves along its top
    for i in range(n):
        a=-X+2*X*i/n+.07;b=-X+2*X*(i+1)/n-.07;c=(a+b)/2;fill(g(EXT,SD),SD,True,ZF+.045,ZF,a+.05,b-.05,PT-.12,lob(a+.05,b-.05,PT-.12,.24,5,.05),7)
        for e in(a,b):bar(2,e,(7.16+PT-.12)/2,ZF,.03,.13,PT-.12-7.16,.06,ST)
        rose(2,c,7.52,ZF,.012,.24)
    cap=lambda al,a,b,at,y=PT,w=.24:B(*((b-a,.07,w) if al else (w,.07,b-a)),((a+b)/2,y+.03,at) if al else (at,y+.03,(a+b)/2),ST);k=.07
    for al,a,b,at,y in((1,-X-.03,X+.03,ZF-k,PT),(1,-X-.03,RX,ZB+k,PT),(0,ZB+.19,ZF-.19,-X+k,PT),(0,RF,ZF-.19,X-k,PT),(1,CL-I-.05,RX,CF+k,PT),(1,CL-I-.05,RX,CB-k,PT),(0,CB+.05,CF-.05,CL-k,PT),(1,RX-.04,X+.03,ZB+k,RT),(1,RX-.04,X+.03,RF-k,RT),(0,ZB+.19,RF-.19,RX+k,RT),(0,ZB+.19,RF-.19,X-k,RT)):cap(al,a,b,at,y)
    M=g(EXT,ST)
    for i in range(32):   # pointed leaves
        x=-X+2*X*(i+.5)/32;w=.155;Q=[(-w,0),(-w*.96,.10),(-w*.62,.19),(0,.32),(w*.62,.19),(w*.96,.10),(w,0)];P=[];F=[];N=[]
        for zz,s in((ZF-.02,1),(ZF-.12,-1)):
            k0=len(P);P+=[(x+u,PT+.06+v,zz) for u,v in Q];N+=[(0,0,s)]*7;F+=[[k0,k0+j,k0+j+1] if s<0 else [k0,k0+j+1,k0+j] for j in range(1,6)]
        for j in range(6):
            (u0,v0),(u1,v1)=Q[j],Q[j+1];nn=np.array((-(v1-v0)*-1,(u1-u0),0.));nn=np.array((-(v1-v0),(u1-u0),0.));nn/=np.linalg.norm(nn);k0=len(P);P+=[(x+u0,PT+.06+v0,ZF-.02),(x+u1,PT+.06+v1,ZF-.02),(x+u1,PT+.06+v1,ZF-.12),(x+u0,PT+.06+v0,ZF-.12)];N+=[tuple(nn)]*4;F+=[[k0,k0+1,k0+2],[k0,k0+2,k0+3]]
        P=np.array(P,float);F=np.array(F);N=np.array(N,float);v=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);bad=(v*N[F[:,0]]).sum(1)<0;F[bad]=F[bad][:,::-1];M.add(ST,P,F,np.zeros((len(P),2)),(1,1,1),N)
    eave(2,RX-.05,X,RY-.12,RF,.45,br=.6);eave(1,ZB,RF,RY-.12,RX,.45,br=.8);eave(0,RX-.05,X,RY-.12,ZB,.36,br=.8)
    # the three carved balconies
    for ji,(c,w,d) in enumerate(JH):
        z0,z1=ZF,ZF+d;y0=U;x0,x1=c-w/2,c+w/2;zc=(z0+z1)/2;bigj=ji==1
        B(w+.14,.16,d+.07,(c,y0-.10,zc+.035),ST);B(w+.22,.05,d+.11,(c,y0-.045,zc+.055),SD);[rose(2,x0+w*(i+.5)/8,y0-.12,z1+.07,.006,.13) for i in range(8)]
        for i,(q,h) in enumerate(((.80,.15),(.58,.14),(.36,.13),(.18,.12))):B(w-.10-.22*i,h,d*q,(c,y0-.18-.075-.14*i,z0+d*q/2),(SD,ST)[i%2])
        for x in(x0+.16,c,x1-.16):   # brackets under it with a hanging bud
            for i,q in enumerate((.92,.70,.46,.24)):B(.13,.14,d*q,(x,y0-.26-.14*i,z0+d*q/2),ST)
            t.lathe([(0,-.26),(.030,-.22),(.055,-.15),(.030,-.08),(.065,-.04),(.065,0),(0,0)],(x,y0-.18,z1-.09),8,SD)
        # its low wall
        for w_,a,b,at,o in((2,x0,x1,z1,-.05),(1,z0,z1,x0,-.05),(3,z0,z1,x1,-.05)):
            L=b-a;bar(w_,(a+b)/2,y0+.06,at,o,L,.12,.10,ST);bar(w_,(a+b)/2,y0+1.06,at,o,L+.06,.08,.15,ST);n=max(1,round(L/.62))
            for i in range(n+1):bar(w_,a+.05+(L-.10)*i/n,y0+.57,at,o,.10,.92,.10,ST)
            for i in range(n):
                u0,u1=a+.10+(L-.10)*i/n,a+.0+(L-.10)*(i+1)/n
                if i%2==(n//2)%2 and w_==2 or w_!=2:jali(w_,u0,u1,y0+.13,y0+1.01,at,o,.115)
                else:bar(w_,(u0+u1)/2,y0+.57,at,o-.01,u1-u0,.90,.05,SD);rose(w_,(u0+u1)/2,y0+.57,at,o+.02,.30);[rose(w_,(u0+u1)/2,y0+.57+e*.30,at,o+.02,.14) for e in(-1,1)]
        # columns, scalloped arches, a beam
        hc=.98;yc=y0+1.10;ya=yc+hc;cx=[x0+.07,c-w*.18,c+w*.18,x1-.07] if bigj else [x0+.07,c,x1-.07]
        for x in cx:col(x,yc,z1-.07,hc,.80,10)
        for x in(x0+.07,x1-.07):col(x,yc,z0+.07,hc,.80,8)
        for a,b in zip(cx,cx[1:]):fill(m,ST,True,z1-.02,z1-.12,a,b,ya+.26,lob(a+.04,b-.04,ya+.26,.30,5,.03),13)
        for x,q in((x0,1),(x1,-1)):fill(m,ST,False,max(x+q*.02,x+q*.12),min(x+q*.02,x+q*.12),z0,z1-.07,ya+.26,lob(z0+.06,z1-.12,ya+.26,.30,5,.03),13)
        B(w+.06,.13,d+.03,(c,ya+.32,zc+.015),SD);[rose(2,x0+w*(i+.5)/9,ya+.32,z1+.03,.006,.11) for i in range(9)]
        yb=ya+.385;o=.30;dr=.12;A_=[(x0-.03,z0),(x0-.03,z1+.03),(x1+.03,z1+.03),(x1+.03,z0)];O_=[(x0-o,z0),(x0-o,z1+o),(x1+o,z1+o),(x1+o,z0)];P=[];F=[]   # the eave all round
        for j in range(3):
            for th,fl_ in((.045,1),(0,-1)):
                k0=len(P);P+=[(A_[j][0],yb+th,A_[j][1]),(A_[j+1][0],yb+th,A_[j+1][1]),(O_[j+1][0],yb-dr+th,O_[j+1][1]),(O_[j][0],yb-dr+th,O_[j][1])];F+=[[k0,k0+1,k0+2],[k0,k0+2,k0+3]]
            k0=len(P);P+=[(O_[j][0],yb-dr,O_[j][1]),(O_[j+1][0],yb-dr,O_[j+1][1]),(O_[j+1][0],yb-dr+.045,O_[j+1][1]),(O_[j][0],yb-dr+.045,O_[j][1])];F+=[[k0,k0+1,k0+2],[k0,k0+2,k0+3]]
        P=np.array(P,float);F=np.array(F);T=P[F];N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);N/=np.linalg.norm(N,axis=1,keepdims=True);w0=np.zeros(len(F))
        for j in range(3):
            q=6*j;w0[q:q+2]=1;w0[q+2:q+4]=-1
        out=np.array([(-1,0,0),(0,0,1),(1,0,0)],float)
        for i in range(len(F)):
            j,h=divmod(i,6);want=np.array((0,1.,0)) if h<2 else np.array((0,-1.,0)) if h<4 else out[j]
            if N[i]@want<0:F[i]=F[i][::-1];N[i]*=-1
        V=P[F].reshape(-1,3);m.add(ST,V,np.arange(len(V)).reshape(-1,3),np.zeros((len(V),2)),(1,1,1),np.repeat(N,3,0))
        # a roof bent like a bow, higher in the middle than at its corners
        hr=.62 if bigj else .50;nu,nv=14,7;us=np.linspace(-1,1,nu+1);vs=np.sin(np.linspace(0,pi/2,nv+1));H_=lambda u,v:yb+.03+hr*((1-abs(u)**2.2)*(1-v**4)*.86+.14*(1-u*u)*(1-v**6));P=np.array([[(c+u*(w/2+.10),H_(u,v)+.10*(1-u*u),z0+v*(d+.10)) for v in vs] for u in us]);e=1e-3
        N=np.array([[np.cross((0,H_(u,min(v+e,1))-H_(u,max(v-e,0)),(min(v+e,1)-max(v-e,0))*(d+.10)),((min(u+e,1)-max(u-e,-1))*(w/2+.10),H_(min(u+e,1),v)-H_(max(u-e,-1),v)+.10*(max(u-e,-1)**2-min(u+e,1)**2),0)) for v in vs] for u in us]);N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-12;F=[]
        for i in range(nu):
            for j in range(nv):k0=i*(nv+1)+j;F+=[[k0,k0+1,k0+nv+2],[k0,k0+nv+2,k0+nv+1]]
        P=P.reshape(-1,3);N=N.reshape(-1,3);F=np.array(F);v=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);bad=v[:,1]+v[:,2]<0;F[bad]=F[bad][:,::-1];m.add(ST,P,F,np.zeros((len(P),2)),(1,1,1),N)
        yr=yb+.03+hr+.10
        fill(m,ST,True,z1+.10,z1+.02,x0-.10,x1+.10,yb+.02,lambda u,c=c,w=w:yb+.03+.10*(1-min(1,abs(u-c)/(w/2+.10))**2),9,False)
        for u in(-.32,0,.32):yy=H_(u*2*w/2/(w/2+.10),.30)+.10*(1-u*u*4);t.lathe([(0,0),(.055,0),(.055,.03),(.022,.06),(.050,.11),(.050,.14),(.016,.20),(.028,.235),(0,.31)],(c+u*w,yy-.03,z0+.30*(d+.1)),8,SD)
    # the gallery round the court: a slab on brackets, a pierced railing, columns with scalloped arches, a roof with a deep eave
    y0=U
    for al,a,b,p,q in((1,CL,CR,IF,CF),(1,CL,CR,CB,IB),(0,IB,IF,CL,IL),(0,IB,IF,IR,CR)):
        L=b-a;B(*((L,.24,q-p) if al else (q-p,.24,L)),((a+b)/2,y0-.145,(p+q)/2) if al else ((p+q)/2,y0-.145,(a+b)/2),SD)
        B(*((L,.13,q-p) if al else (q-p,.13,L)),((a+b)/2,y0+2.66,(p+q)/2) if al else ((p+q)/2,y0+2.66,(a+b)/2),SD)
    for w,a,b,at,wl in((0,IL,IR,IF,CF),(2,IL,IR,IB,CB),(3,IB,IF,IL,CL),(1,IB,IF,IR,CR)):   # each side as seen from the middle of the court
        L=b-a;s=1 if w>1 else -1;nb=max(2,round((L+2*GW-.5)/1.15))
        bar(w,(a+b)/2,y0-.15,at,.02,L+.04,.13,.05,ST);bar(w,(a+b)/2,y0-.045,at,.03,L+.06,.05,.08,ST);k=round(L/.24)
        for i in range(k):rose(w,a+L*(i+.5)/k,y0-.15,at,.047,.115)
        a2,b2=a-GW,b+GW
        for i in range(nb+1):   # brackets
            u=a2+.22+(b2-a2-.44)*i/nb
            if any(ww==w and abs(p-wl)<.05 and l2<.5 and a1-.24<u<b1+.24 and h2>2.6 for ww,a1,b1,l2,h2,p in doors):pass
            for j,(q,h) in enumerate(((.80,.13),(.56,.13),(.34,.13),(.18,.12))):bar(w,u,y0-.265-.065-.13*j,wl,GW*q/2,.12,h,GW*q,(ST,SD)[j%2])
        bar(w,(a+b)/2,y0+.06,at,-.05,L,.10,.10,ST);bar(w,(a+b)/2,y0+1.08,at,-.05,L,.08,.15,ST);jali(w,a,b,y0+.11,y0+1.04,at,-.05,.15)
        n=2
        for i in range(n+1):
            u=a+L*i/n
            if 0<i<n:p=t.pt(w,u,y0,at,-.05);B(.15,1.16,.15,(p[0],y0+.58,p[2]),ST);col(p[0],y0+1.12,p[2],1.20,.86,10)
        for i in range(n):p,q=a+L*i/n,a+L*(i+1)/n;fill(m,ST,w in(0,2),max(at,at-s*.10),min(at,at-s*.10),p,q,y0+2.60,lob(p+.06,q-.06,y0+2.60,.34,7,.04),17)
        o=.42;yb=y0+2.72;P=np.array([t.pt(w,a,yb,at,0),t.pt(w,b,yb,at,0),t.pt(w,b-o,yb-.15,at,o),t.pt(w,a+o,yb-.15,at,o)],float)   # its eave, mitred at the corners
        nn=np.cross(P[1]-P[0],P[2]-P[0]);nn/=np.linalg.norm(nn);nn=nn if nn[1]>0 else -nn
        for q_,sg in((.045,1),(0,-1)):
            Q=P+[0,q_,0];F=np.array([[0,1,2],[0,2,3]]);v=np.cross(Q[1]-Q[0],Q[2]-Q[0]);F=F if v@(nn*sg)>0 else F[:,::-1];m.add(ST,Q,F,np.zeros((4,2)),(1,1,1),np.tile(nn*sg,(4,1)))
        bar(w,(a+b)/2,yb-.1275,at,o,L-2*o+.01,.05,.012,ST);bar(w,(a+b)/2,yb+.03,at,.03,L+.06,.08,.08,ST)
    for x in(IL,IR):
        for z in(IB,IF):B(.17,1.16,.17,(x+(-.05 if x<0 else .05),y0+.58,z+(-.05 if z<0 else .05)),ST);col(x+(-.05 if x<0 else .05),y0+1.12,z+(-.05 if z<0 else .05),1.20,.86,10)
    # a shady stone pavilion in the corner of the front terrace
    a,b,c,d=A,-3.95,5.05,ZF_;y0=U2;hc=2.05
    for x,z in((b-.10,c+.10),(b-.10,d-.10),(a+.10,c+.10),(a+.10,d-.10)):B(.22,.30,.22,(x,y0+.15,z),ST);col(x,y0+.30,z,hc-.30,.95,10)
    for al,p,q,at in((1,a,b,c),(1,a,b,d-.12),(0,c,d,a),(0,c,d,b-.12)):fill(m,ST,bool(al),at+.12,at,p,q,y0+hc+.30,lob(p+.12,q-.12,y0+hc+.30,.46,9,.05),19)
    B(b-a+.08,.12,d-c+.08,((a+b)/2,y0+hc+.36,(c+d)/2),SD);o=.38
    for w,p,q,at in((0,a,b,c),(2,a,b,d),(1,c,d,a),(3,c,d,b)):
        yb=y0+hc+.42;P=np.array([t.pt(w,p-.02,yb,at,0),t.pt(w,q+.02,yb,at,0),t.pt(w,q+o,yb-.14,at,o),t.pt(w,p-o,yb-.14,at,o)],float);nn=np.cross(P[1]-P[0],P[2]-P[0]);nn/=np.linalg.norm(nn);nn=nn if nn[1]>0 else -nn
        for q_,sg in((.045,1),(0,-1)):Q=P+[0,q_,0];F=np.array([[0,1,2],[0,2,3]]);v=np.cross(Q[1]-Q[0],Q[2]-Q[0]);F=F if v@(nn*sg)>0 else F[:,::-1];m.add(ST,Q,F,np.zeros((4,2)),(1,1,1),np.tile(nn*sg,(4,1)))
        bar(w,(p+q)/2,yb-.1175,at,o,q-p+2*o,.05,.012,ST)
    nx=12;hh=.72;V=[];F=[];xc,zc,rx,rz=(a+b)/2,(c+d)/2,(b-a)/2+.02,(d-c)/2+.02;f=lambda u,v:y0+hc+.44+hh*(max(0,1-max(abs(u),abs(v))**2.0))**.62;g_=np.sin(np.linspace(-pi/2,pi/2,nx+1))
    V=np.array([(xc+u*rx,f(u,v),zc+v*rz) for u in g_ for v in g_])
    for i in range(nx):
        for j in range(nx):k0=i*(nx+1)+j;F+=[[k0,k0+1,k0+nx+2],[k0,k0+nx+2,k0+nx+1]] if (i<nx/2)==(j<nx/2) else [[k0,k0+1,k0+nx+1],[k0+1,k0+nx+2,k0+nx+1]]
    F=np.array(F);T=V[F].reshape(-1,3);N=np.cross(T[1::3]-T[0::3],T[2::3]-T[0::3]);bad=N[:,1]<0;Ix=np.arange(len(T)).reshape(-1,3);Ix[bad]=Ix[bad][:,::-1];N[bad]*=-1;N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;m.add(ST,T,Ix,np.zeros((len(T),2)),(1,1,1),smooth(T,np.repeat(N,3,0)))
    t.lathe([(0,0),(.09,0),(.09,.05),(.035,.10),(.08,.18),(.08,.23),(.025,.33),(.045,.39),(0,.52)],(xc,y0+hc+.44+hh-.04,zc),10,SD)
    # stone spouts, lamps at the door
    for w,u,at,y in((0,-5.9,ZB,U2-.08),(0,-1.6,ZB,U2-.08),(0,2.6,ZB,U2-.08),(2,-1.6,ZF,U2-.02),(2,1.6,ZF,U2-.02),(0,5.8,ZB,RY-.06)):s=1 if w==2 else -1;B(.17,.05,.50,(u,y,at+s*.25),ST);[B(.04,.10,.50,(u+e*.07,y+.05,at+s*.25),ST) for e in(-1,1)]
    for x in(-1.42,1.42):B(.03,.03,.26,(x,2.36,ZF+.13),'black');B(.17,.03,.17,(x,2.27,ZF+.24),'brass');B(.13,.26,.13,(x,2.12,ZF+.24),'brass');B(.17,.03,.17,(x,1.98,ZF+.24),'brass')
def smooth(T,N,lim=.70):   # one normal for the corners that share a spot, unless the faces turn sharply
    from collections import defaultdict
    D=defaultdict(list);[D[tuple(np.round(p,3))].append(i) for i,p in enumerate(T)];O=N.copy()
    for J in D.values():
        for i in J:v=sum(N[j] for j in J if N[j]@N[i]>lim);O[i]=v/np.linalg.norm(v)
    return O
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];wet=n in('mech','bath','bathu','dress')
        if wet:continue
        for w in range(4):   # a narrow stone shelf high on the walls, under the beams
            al=w in(0,2);L=(x1-x0) if al else (z1-z0);c=(x0+x1)/2 if al else (z0+z1)/2
            put(r,w,L,.07,.055,c,h-.235,.027);put(r,w,L,.05,.035,c,h-.295,.017)
        m=g((r,4),WOOD);Xr,Zr=x1-x0,z1-z0;al=Xr>=Zr;L=Xr if al else Zr;N=max(3,round(L/.62));up=[s['well'] for s in PLAN['stairs'] if s['a']==r]
        for i in range(N):   # square beams across the short way
            u=(x0 if al else z0)+L*(i+.5)/N;a_,b_=(z0,z1) if al else (x0,x1)
            if up and not al and up[0][2]-.08<u<up[0][3]+.08:b_=up[0][0]-.05
            if b_-a_>.2:vic.bx(m,WOOD,*((.13,.17,b_-a_) if al else (b_-a_,.17,.13)),(u,y+h-.085,(a_+b_)/2) if al else ((a_+b_)/2,y+h-.085,u))
REG=dict(n='Sandstone courtyard house',model='Rajasthan courtyard house',style='Rajasthan sandstone',look=10,after='riad',heat='AC',tp="[('bt_wood',None)]",ent=['entry',0,6.6,0],
 note='A courtyard house like this is called a haveli. The street side shows its best carving, three hanging balconies with stone screens. The rooms get their light and air from the open court in the middle, and the family used the roof as well.',
 hs=dict(sky='sky2',yr=1850,sz='Large',d='A family house of golden sandstone from the desert towns of Rajasthan, India, built round an open court. Three carved balconies hang over the street, a gallery with scalloped arches runs round the court, one hall has a big wooden swing, and there is a studio for block printing on the roof.'),
 lot="""n='Sandstone courtyard house',D=20.4,gy=.75,dx=9.4,px=0,front=(0,10.6),drive=(-1.5,1.4),ground='desert',yard='havel',lab=11.6,letter='mterra',
  body=[(-6.44,6.44,-9.0,8.0)],flat=[(-2.2,2.2,7.98,9.36)],step=[(-1.15,1.15,9.34,10.30,-.02,-.75)],low=[(-2.24,-1.23,8.0,9.36,0,.45),(1.23,2.24,8.0,9.36,0,.45)],
  path=[(0,11.4),(0,9.9)],back=[],wstep=[(-1.35,1.35,9.3,10.45)],edge=[(-6.46,6.46,-9.02,8.02),(-2.25,2.25,7.98,9.4)],
  lamps=[(-1.42,8.3,2.1,.6),(1.42,8.3,2.1,.6)],park=[]""",
 yard="('binga',6.9,-6.4,P/2),('binre',6.9,-5.6,P/2),('binco',6.9,-4.8,P/2),('gmetr',6.6,-1.0,P/2),('acout',5.0,-9.8,P)")
