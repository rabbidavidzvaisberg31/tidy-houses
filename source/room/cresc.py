"""A London crescent of about 1825: three houses behind one long curved front of cream stucco. In the middle a grand house with flat columns and a porch, on either side a narrow one. Our own design in the manner of the time; it copies no street."""
import numpy as np,make as K,vic,spiral
from math import pi,sin,cos
from ext import *
from vien import disc
OAK=(.44,.31,.19);MAR=(.68,.66,.62);TIL=(.66,.64,.60);STO=(.54,.52,.48);G=0;BLOCKS=True;WOOD='white';GY=-.62
H0,H1,H2,H3=3.4,3.5,2.8,2.35;U,V,Q_=3.62,7.34,10.36
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H0:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-5.6,5.6;L_,R_=-2.12,2.12;C,M_,D=-6.0,1.42,6.0;N0,N1,DS=5.72,10.2,6.28;SP=-1.9;ZA=5.4;XE=10.34;PW=5.66;RY=10.22
BY=[0,2.27,4.54];bay=lambda c,w=1.1:(c-w/2,c+w/2);SI,SO=6.84,9.16   # middles of the bays
EDG=[-XE,-8.0,-PW,-3.405,-1.135,1.135,3.405,PW,8.0,XE];zf=lambda x:6.14+.9*(x/XE)**2
def side(s):   # one of the narrow houses, s=1 on the right
    x=lambda a,b:(a,b) if s>0 else (-b,-a);t='' if s>0 else '2';w=', right-hand house' if s>0 else ', left-hand house';r=lambda i,n,a,b,z0,z1,fc,yaw,y,h:R(i+t,n+w,*x(a,b),z0,z1,fc,yaw*s if abs(yaw)<3 else yaw,y,h)
    return [r('skit','Kitchen',N0,N1,SP,DS,OAK,-.3,G,H0),r('sgar','Garden room',N0,N1,C,SP-.12,TIL,-.4,G,H0),r('slib','Sitting room',N0,N1,SP,DS,OAK,-.3,U,H1),r('sstu','Studio',N0,N1,C,SP-.12,OAK,-.4,U,H1),r('sbed','Bedroom',N0,N1,SP,DS,OAK,-.3,V,H2),r('sbath','Bathroom',N0,8.1,C,SP-.12,TIL,-.4,V,H2),r('sclo','Dressing closet',8.22,N1,C,SP-.12,OAK,-.2,V,H2)]
ROOMS=[R('hall','Entrance hall',-1.4,1.4,M_,D,MAR,0),R('stair','Stair hall',-2.,2.,-4.1,1.3,MAR,0),R('dining','Dining room',1.52,B_,M_,D,OAK,-.5),R('parlor','Morning room',A,-1.52,M_,D,OAK,.5),R('lib','Library',A,L_,C,1.3,OAK,.4),R('kitchen','Kitchen',R_,B_,C,1.3,TIL,-.4),R('lobby','Garden lobby',-2.,2.,C,-4.22,TIL,pi),
 R('landu','First-floor landing',-2.,2.,-4.1,1.3,OAK,0,U,H1),R('draw','Drawing room',A,B_,M_,D,OAK,.5,U,H1),R('music','Music room',A,L_,C,1.3,OAK,.4,U,H1),R('writ','Writing room',R_,B_,C,1.3,OAK,-.4,U,H1),R('wcu','Guest bathroom',-2.,2.,C,-4.22,TIL,-.8,U,H1),
 R('landv','Second-floor landing',-2.,2.,-4.1,1.3,OAK,0,V,H2),R('main','Main bedroom',A,.70,M_,D,OAK,.5,V,H2),R('two','Blue bedroom',.82,B_,M_,D,OAK,-.5,V,H2),R('dress','Dressing room',A,L_,-1.3,1.3,OAK,.3,V,H2),R('mbath','Main bathroom',A,L_,C,-1.42,TIL,.4,V,H2),R('three','Garden bedroom',R_,B_,C,1.3,OAK,-.4,V,H2),R('bathu','Garden bathroom',-2.,2.,C,-4.22,TIL,-.8,V,H2),
 R('landw','Top landing',-2.,2.,-4.1,1.3,OAK,0,Q_,H3),R('nurs','Playroom under the roof',A,B_,M_,ZA,OAK,.5,Q_,H3),R('guest','Guest bedroom',A,L_,-ZA,1.3,OAK,.4,Q_,H3),R('stud','Painting studio',R_,B_,-ZA,1.3,OAK,-.4,Q_,H3),*side(1),*side(-1)]
EXT=len(ROOMS);ZP=7.86;PX=1.95
ROOMS+=[R('porch','Porch',-PX,PX,6.14,ZP,STO,.1,G,3.0),R('sporch','Front step, right-hand house',6.14,7.54,6.42,7.62,STO,.1,G,3.0),R('sporch2','Front step, left-hand house',-7.54,-6.14,6.42,7.62,STO,.1,G,3.0),R('balc','Balcony',A,B_,6.14,7.12,STO,.1,U,3.2),R('sbalc','Balcony, right-hand house',N0,N1,6.42,7.42,STO,.1,U,3.2),R('sbalc2','Balcony, left-hand house',-N1,-N0,6.42,7.42,STO,.1,U,3.2),R('terr','Garden terrace',-10.2,10.2,-8.3,-6.14,STO,pi,G,3.0)]
r_=lambda n:next(i for i,q in enumerate(ROOMS) if q[0]==n)
mi=lambda a,b:(-b,-a);BW=[(-5.15,-4.15),(-3.55,-2.55)]
def _win():
    W=[(r_('dining'),2,*bay(c),.55,2.85,1) for c in BY[1:]]+[(r_('parlor'),2,*bay(-c),.55,2.85,1) for c in BY[1:]]+[(r_('hall'),2,-.80,.80,2.50,3.10,3)]
    W+=[(r_('draw'),2,*bay(c),.12,2.9,1) for c in(-4.54,-2.27,2.27,4.54)]+[(r_('main'),2,*bay(c),.55,2.35,1) for c in(-4.54,-2.27,0)]+[(r_('two'),2,*bay(c),.55,2.35,1) for c in BY[1:]]+[(r_('nurs'),2,*bay(c,1.),.72,1.92,1) for c in(-4.54,-2.27,0,2.27,4.54)]
    for q in BW:W+=[(r_('lib'),0,*q,.55,2.85,1),(r_('kitchen'),0,*mi(*q),1.12,2.75,1),(r_('music'),0,*q,.40,2.9,1),(r_('writ'),0,*mi(*q),.40,2.9,1),(r_('mbath'),0,*q,.95,2.35,1),(r_('three'),0,*mi(*q),.55,2.35,1)]
    W+=[(r_('guest'),0,-4.35,-3.35,.72,1.92,1),(r_('stud'),0,2.75,3.75,.72,1.92,1),(r_('stud'),0,4.15,5.15,.72,1.92,1),(r_('wcu'),0,-.4,.4,1.2,2.6,1),(r_('bathu'),0,-.4,.4,1.1,2.35,1),(r_('landw'),0,-.4,.4,.75,1.8,1) if 0 else (r_('lobby'),0,-1.7,-.95,1.0,2.4,1)]
    for t,m in(('',lambda a,b:(a,b)),('2',mi)):
        W+=[(r_('skit'+t),2,*m(*bay(SO)),.55,2.85,1),(r_('skit'+t),2,*m(6.38,7.30),2.50,3.05,2),(r_('slib'+t),2,*m(*bay(SO)),.12,2.9,1),(r_('sbed'+t),2,*m(*bay(SI)),.55,2.35,1),(r_('sbed'+t),2,*m(*bay(SO)),.55,2.35,1),
            (r_('sgar'+t),0,*m(6.25,7.55),.55,2.85,2),(r_('sstu'+t),0,*m(6.3,7.3),.40,2.9,1),(r_('sstu'+t),0,*m(8.5,9.5),.40,2.9,1),(r_('sbath'+t),0,*m(6.4,7.3),.95,2.35,1),(r_('sclo'+t),0,*m(8.8,9.5),.95,2.35,1)]
    return W
def _doors():
    d=lambda a,b,p,q,h:(r_(a),r_(b),p,q,h)
    X=[d('hall','stair',-1.0,1.0,2.7),d('hall','dining',3.0,4.0,2.4),d('hall','parlor',3.0,4.0,2.4),d('stair','lib',.15,1.1,2.4),d('stair','kitchen',.15,1.1,2.4),d('dining','kitchen',4.3,5.2,2.3),d('parlor','lib',-4.7,-3.0,2.6),d('kitchen','lobby',-5.6,-4.7,2.2),d('lib','lobby',-5.6,-4.7,2.2),d('hall','porch',-.66,.66,2.36),d('lobby','terr',-.5,.5,2.3),
     d('landu','draw',-.85,.85,2.6),d('landu','music',.15,1.1,2.4),d('landu','writ',.15,1.1,2.4),d('writ','wcu',-5.6,-4.75,2.2),d('draw','balc',*bay(0),2.9),d('draw','music',-4.7,-3.0,2.6),
     d('landv','main',-1.6,-.7,2.2),d('landv','two',.95,1.85,2.2),d('main','dress',-4.5,-3.6,2.2),d('dress','mbath',-4.5,-3.6,2.2),d('landv','three',.15,1.05,2.2),d('three','bathu',-5.6,-4.75,2.2),
     d('landw','nurs',-.5,.5,2.1),d('landw','guest',.15,1.05,2.05),d('landw','stud',.15,1.05,2.05)]
    for t,m in(('',lambda a,b:(a,b)),('2',mi)):X+=[d('skit'+t,'sporch'+t,*m(6.38,7.30),2.36),d('skit'+t,'sgar'+t,*m(8.7,9.6),2.3),d('sgar'+t,'terr',*m(8.55,9.5),2.3),d('slib'+t,'sbalc'+t,*m(*bay(SI)),2.9),d('slib'+t,'sstu'+t,*m(8.7,9.6),2.3),d('sbed'+t,'sclo'+t,*m(8.75,9.6),2.2),d('sbath'+t,'sclo'+t,-4.7,-3.85,2.2)]
    return X
ST_=dict(frame='black',mt='limest#dcd6c8',hr='oak#7a4a2c');CS=(0,-2.1,1.85,120)
def grand(a,b,n):return spiral.plan(a,b,*CS,s=1,n=n,r0=.72,eye=1,**ST_)
def slim(t,a,b,n):
    s=1 if not t else -1;return spiral.plan(r_(a+t),r_(b+t),s*6.80,-.80,.98,60 if s>0 else 120,s=s,n=n,frame='white',mt='oak',hr='oak')
PLAN=dict(H=H0,tx=.13,u0=.73,hdri='je_gray_park',style='cresc',midrail=False,rail='black',ground=1,gy=GY,lot=[0,0,12,12],path=[0,0,10.2],foot=[0,0,10.6,8.4],rooms=ROOMS,win=_win(),doors=_doors(),out={i:(5,) for i in range(EXT,EXT+7)},bare=[],sky=[(r_('landw'),-.85,.85,-2.95,-1.25)],clip=99.,
 stairs=[grand(r_('stair'),r_('landu'),20),grand(r_('landu'),r_('landv'),20),grand(r_('landv'),r_('landw'),16)]+[q for t in('','2') for q in(slim(t,'skit','slib',18),slim(t,'slib','sbed',18))])
import base as Bs
Bs.cellar(PLAN,[('cst','Foot of the stairs',-2.,2.,-4.1,1.3,Bs.ST,0,'plain'),('mech','Boiler room and laundry',R_,B_,C,1.3,Bs.CO,-.4,'raw'),('wine','Wine cellar',A,L_,C,1.3,Bs.ST,.4,'vault'),('base','Film room',A,B_,M_,D,Bs.WD,.5,'fin')],[(0,1,.15,1.05,2.05),(0,2,.15,1.05,2.05),(0,3,-.5,.5,2.05)],spiral.plan(0,r_('stair'),*CS,s=1,n=15,r0=.72,eye=1,**ST_))
SEG=list(zip(EDG[:-1],EDG[1:]))
def seg(x):   # the straight piece of front that x lies in: its start, its way along
    a,b=next(q for q in SEG if x<=q[1]+1e-6);L=np.hypot(b-a,zf(b)-zf(a));return a,b,(b-a)/L,(zf(b)-zf(a))/L,L
def at_(x,o=0.):a,b,c,s,L=seg(min(max(x,-XE),XE));return np.array((x-s*o,zf(a)+(x-a)*s/c+c*o)),-np.arctan2(s,c)   # a point of the front, o out from it, and its turn
SL=[((0,10.40,s*6.06),(0,12.84,s*5.56)) for s in(1,-1)]
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;hl=[q for q in s.h if q[0]==2 and q[5]>6. and q[3]<10.3]
    for a,b in SEG:
        _,_,c,sn,L=seg((a+b)/2)
        for mat,y0,y1 in((3,GY,-.02),(0,-.02,RY+.7)):
            o=np.array((a,y1,zf(a)))+(.009*np.array((-sn,0,c)) if mat==3 else 0);hs=[((p-a)/c,(q-a)/c,y1-t,y1-u) for w,p,q,u,t,z in hl if p>a-.01 and q<b+.01 and u<y1 and t>y0]
            PL.append((EXT,20+mat,tuple(o),(c,0,sn),(0,-1,0),L,y1-y0,(-sn,0,c),COL[mat],hs))
    W(0,3,-XE,XE,GY,-.02,-6.14);W(0,1,-XE,XE,-.02,RY+.25,-6.14)
    for w,at in((1,-XE),(3,XE)):W(w,3,-6.14,zf(XE),GY,-.02,at);W(w,1,-6.14,zf(XE),-.02,RY+.7,at);W(w,1,-6.14,6.14,RY+.6,13.05,at,[(.05,2.35),(.05,2.1),(.62,0),(11.66,0),(12.23,2.1),(12.23,2.35)])
    for w,at in((1,XE-.30),(3,-XE+.30)):W(w,1,-6.10,6.10,RY+.1,13.05,at,[(.05,2.85),(.05,2.6),(.6,0),(11.6,0),(12.15,2.6),(12.15,2.85)])
    for sg in(1,-1):   # the steep slate roof, cut open where a window looks out
        o=np.array((-XE+.05,12.84,sg*5.56));d=np.array((0,10.36-12.84,sg*.51));l=np.linalg.norm(d);k=l/2.48;hs=[(a-.06-o[0],b+.06-o[0],(12.84-hi-.08)*k,(12.84-lo+.10)*k) for w,a,b,lo,hi,z in s.h if lo>10.5 and (w==2)==(sg>0)]
        n=unit((0,.51,sg*2.48));PL.append((EXT,22,tuple(o),(1,0,0),unit(d),2*XE-.10,l,n,ROOF,hs))
    s.slope((-XE+.05,12.85,5.60),(1,0,0),2*XE-.10,(0,0,-1),11.2,(0,1,0));e=XE-.05;s.PL[-1][9].append((e-.85,e+.85,6.85,8.55))
    for w,a,b,at in((2,-PX,PX,ZP),(1,6.14,ZP,-PX),(3,6.14,ZP,PX),(0,-10.2,10.2,-8.3),(1,-8.3,-6.14,-10.2),(3,-8.3,-6.14,10.2)):W(w,3,a,b,GY,-.02,at)
    for q in(-1,1):
        for w,a,b,at in((2,6.14,7.54,7.62),(1 if q>0 else 3,6.4,7.62,6.14),(3 if q>0 else 1,6.4,7.62,7.54)):W(w,3,*((a,b) if w!=2 or q>0 else (-b,-a)),GY,-.02,q*at if w!=2 else at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar,m=t.B,t.bar,t.m;IR=g(EXT,'black')
    def arc(x0,x1,y,h,d,o=None,mat='ext',st=99.):   # a band along the curve: o its middle, out from the wall
        o=d/2 if o is None else o;cut=sorted({x0,x1,*[e for e in EDG if x0<e<x1]});
        for a,b in zip(cut,cut[1:]):p,ry=at_((a+b)/2,o);_,_,c,sn,_=seg((a+b)/2);B((b-a)/c+.02+abs(o)*.04,h,d,(p[0],y,p[1]),mat,ry=ry)
    def F(x,y,w,h,d,o=None,mat='ext',**k):p,ry=at_(x,d/2 if o is None else o);B(w,h,d,(p[0],y,p[1]),mat,ry=ry,**k)
    def sash(w,a,b,lo,hi,at,nx=2,ny=4):
        c=(a+b)/2;W=b-a;q=(lo+hi)/2;H=hi-lo;t.sash(glass,w,a,b,lo,hi,at)
        for i in range(1,nx+1):bar(w,a+W*i/(nx+1),q,at,-.070,.018,H,.026)
        for i in range(1,ny):bar(w,c,lo+H*i/ny,at,-.070,W,.045 if i==ny//2 else .018,.026)
    def reveal(a,b,lo,hi,at,sill=True):
        for x in(a,b):
            z=at_(x)[0][1];d=z-at
            if d>.012:B(.05,hi-lo+.02,d+.01,(x+(-.024 if x==a else .024),(lo+hi)/2,at+d/2-.004),'skin')
        d=at_((a+b)/2)[0][1]-at
        if d>.012:B(b-a+.02,.05,d+.03,((a+b)/2,hi+.024,at+d/2-.004),'skin');sill and B(b-a+.06,.05,d+.03,((a+b)/2,lo-.022,at+d/2-.004),'stonec')
    ox=[]   # openings of the front by height, for the cut stone round them
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;H=hi-lo
        if lo>10.5:   # dormers
            sg=1 if w==2 else -1;sash(w,a,b,lo,hi,at);z1=sg*5.98
            for x in(a-.07,b+.07):B(.12,H+.16,abs(z1-at)+.0,(x,(lo+hi)/2,(z1+at)/2));B(.15,H+.16,.05,(x,(lo+hi)/2,z1-sg*.02))
            B(W+.26,.06,abs(z1-at)+.10,(c,lo-.05,(z1+at)/2+sg*.05));B(W+.40,.09,abs(z1-at)+.18,(c,hi+.10,(z1+at)/2+sg*.05));B(W+.48,.05,abs(z1-at)+.26,(c,hi+.165,(z1+at)/2+sg*.05))
            for q in(-1,1):B((W+.46)/2/np.cos(.36)+.02,.05,abs(z1-at)+.20,(c+q*(W+.46)/4,hi+.19+(W+.46)/4*np.tan(.36),(z1+at)/2+sg*.05),'slate' if 0 else 'ext',rz=-q*.36)
            continue
        if w!=2:   # brick back: flat arches of brick and stone sills
            sash(w,a,b,lo,hi,at,2 if W<1.2 else 5);bar(w,c,hi+.13,at,.010,W+.22,.25,.035,'brickt');bar(w,c,lo-.05,at,.04,W+.18,.09,.13,'stonec');continue
        reveal(a,b,lo,hi,at);ox.append((a,b,lo,hi))
        if 2.4<lo<2.6:   # a fanlight: rays
            t.sash(glass,w,a,b,lo,hi,at)
            for v in np.linspace(0,pi,7)[1:-1]:B(min(W*.44,.62),.018,.022,(c+W*.20*cos(v),lo+.03+.20*sin(v),at-.068),rz=v,mat='white')
            continue
        first=U-.1<lo<U+1;sash(w,a,b,lo,hi,at,2,6 if first else 4)
        F(c,lo-.05,W+.30,.09,.16,mat='stonec')
        if first:   # a flat hood on two brackets
            F(c,hi+.20,W+.44,.20,.06);F(c,hi+.34,W+.66,.07,.26);F(c,hi+.40,W+.74,.05,.31)
            for q in(-1,1):F(c+q*(W/2+.17),hi+.19,.13,.28,.17);F(c+q*(W/2+.14),(lo+hi)/2,.14,H,.045)
        elif lo>V:
            F(c,hi+.09,W+.30,.16,.05);[F(c+q*(W/2+.075),(lo+hi)/2,.13,H,.045) for q in(-1,1)]
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a
        if w==0:bar(w,c,hi+.13,at,.010,W+.22,.25,.035,'brickt');bar(w,c,lo-.021,at,-.07,W+.02,.05,.17,'stonec');continue
        reveal(a,b,lo,hi,at,False);ox.append((a,b,lo,hi));B(W+.02,.05,at_(c)[0][1]-at+.18,(c,lo-.024,(at_(c)[0][1]+at)/2-.07),'stonec')
        if lo>1:
            H=hi-lo;F(c,hi+.20,W+.44,.20,.06);F(c,hi+.34,W+.66,.07,.26);F(c,hi+.40,W+.74,.05,.31)
            for q in(-1,1):F(c+q*(W/2+.17),hi+.19,.13,.28,.17);F(c+q*(W/2+.14),(lo+hi)/2,.14,H,.045)
        else:   # half columns beside the door
            for q in(-1,1):F(c+q*(W/2+.13),1.58,.20,3.12,.10);F(c+q*(W/2+.13),.12,.26,.24,.14);F(c+q*(W/2+.13),3.13,.26,.09,.15)
    # the ground floor in long cut blocks
    n=9;y0,y1=.0,U-.42;h=(y1-y0)/n
    for i in range(n):
        lo,hi=y0+h*i,y0+h*(i+1)
        for a,b in SEG:
            gap=sorted((p-.03 if t_-s_<1 or 1 else p,q+.03) for p,q,s_,t_ in ox if s_<hi-.02 and t_>lo+.02 and a-.01<p<b);x=a+.004
            for p,q in [*gap,(b-.004,None)]:
                if p-x>.10:
                    k=max(1,round((p-x)/1.25));st=[x+(p-x)*j/k for j in range(k+1)]
                    for u,v in zip(st,st[1:]):F((u+v)/2,(lo+hi)/2,v-u-.022,h-.030,.045,mat='skin')
                if q is not None:x=max(x,q)
    # bands and cornices, all along the curve
    arc(-XE,XE,.02,.12,.09,mat='stonec');arc(-XE,XE,U-.33,.10,.08);arc(-XE,XE,V-.16,.12,.07);arc(-XE,XE,V-.07,.05,.12)
    arc(-XE,XE,RY-.56,.10,.07);arc(-XE,XE,RY-.08,.10,.16);arc(-XE,XE,RY+.02,.10,.40);arc(-XE,XE,RY+.095,.05,.46)
    for x in np.arange(-XE+.12,XE-.05,.215):F(x,RY-.19,.10,.10,.13)
    # flat columns across the middle house, two stories high
    for x in(-PW+.16,-3.405,-1.135,1.135,3.405,PW-.16):
        y0,y1=U+.02,RY-.60;F(x,(y0+y1)/2,.40,y1-y0,.09);F(x,y0+.14,.50,.28,.13);F(x,y1-.30,.46,.05,.13)
        for q in(-.10,0,.10):F(x+q,(y0+y1)/2,.035,y1-y0-1.1,.02,.095)
        for q in(-1,1):p,ry=at_(x+q*.20,.09);disc(m,'ext',p[0],y1-.14,p[1],.10,.05,16)   # scrolls
        F(x,y1-.13,.30,.16,.12);F(x,y1-.02,.54,.05,.17)
    # over the cornice: posts and stone balusters; a plain raised panel in the middle
    PO=[-XE+.16,-8.0,-PW,-3.405,-1.135,1.135,3.405,PW,8.0,XE-.16];y=RY+.12
    arc(-XE,XE,y+.07,.12,.24,-.10,'ext');arc(-XE,XE,y+.63,.10,.27,-.10,'ext')
    for x in PO:F(x,y+.36,.30,.60,.27,-.10);F(x,y+.70,.38,.07,.34,-.10)
    F(0,y+.62,2.5,.98,.30,-.10);F(0,y+.62,2.0,.52,.05,.07);F(0,y+1.14,2.76,.09,.42,-.08);F(0,y+1.22,2.5,.08,.34,-.08)
    for a,b in SEG[::1]:
        if a<0<b:continue
        for x in np.linspace(a+.30,b-.30,10):p,_=at_(x,-.10);t.lathe([(0,0),(.055,0),(.035,.06),(.065,.18),(.030,.36),(.05,.42),(0,.42)],(p[0],y+.15,p[1]),7)
    for x in(-PW,PW,-XE+.2,XE-.2):p,_=at_(x,-.10);t.lathe([(0,0),(.10,0),(.05,.07),(.05,.12),(.16,.26),(.18,.36),(.13,.40),(.10,.46),(.03,.54),(0,.56)],(p[0],y+.74,p[1]),14)
    # the gutter behind it, lead gray; ridge rolls; copings on the walls between
    for a,b in SEG:z=max(zf(a),zf(b));B(b-a+.01,.05,z-5.86,((a+b)/2,10.42,(z+5.86)/2-.12),'concr')
    B(2*XE-.2,.05,.30,(0,10.42,-6.05),'concr');bar(0,0,RY+.18,-6.14,.03,2*XE,.14,.14,'stonec')
    for sg in(1,-1):B(2*XE-.62,.09,.12,(0,12.88,sg*5.56),'alu')
    for x in(-XE+.15,XE-.15):
        B(.36,.07,11.5,(x,13.08,0),'stonec')
    # a glass roof over the winding stair
    for a,b,w,d in((0,-2.99,1.86,.08),(0,-1.21,1.86,.08),(-.89,-2.1,.08,1.70),(.89,-2.1,.08,1.70)):B(w,.22,d,(a,12.95,b))
    T_=[(-.89,13.05,-2.99),(.89,13.05,-2.99),(.89,13.05,-1.21),(-.89,13.05,-1.21)];ap=[(x*.06,13.72,-2.1+(z+2.1)*.06) for x,_,z in T_]
    for i in range(4):
        j=(i+1)%4;q=[ap[i],ap[j],T_[j],T_[i]];glass.append(('q',q if 1 else q[::-1]))
        for k in(0,1/3,2/3):p=np.array(T_[i])*(1-k)+np.array(T_[j])*k;q_=np.array(ap[i])*(1-k)+np.array(ap[j])*k;K.tube(g(EXT,'ext'),'ext',np.array([p,q_]),.022 if k==0 else .014,5)
    t.lathe([(0,0),(.09,0),(.06,.08),(.03,.12),(0,.2)],(0,13.70,-2.1),10)
    # chimneys on every wall between houses, with their pots
    for x in(-XE+.42,-PW,PW,XE-.42):
        for z in(3.1,-3.1):
            B(.66,1.9,2.5,(x,13.05,z),'brickt');B(.76,.10,2.6,(x,13.92,z),'stonec');B(.70,.08,2.54,(x,13.60,z),'stonec')
            for i in range(5):t.lathe([(0,0),(.11,0),(.10,.10),(.085,.42),(.11,.46),(.11,.52),(0,.52)],(x,13.97,z-.92+.46*i),10,'terra')
    B(.60,1.35,1.25,(.68,13.35,3.75),'brickt');B(.70,.10,1.35,(.68,14.05,3.75),'stonec')   # the flue of the attic fireplace
    for i in(-1,1):t.lathe([(0,0),(.11,0),(.10,.10),(.085,.42),(.11,.46),(.11,.52),(0,.52)],(.68,14.10,3.75+.3*i),10,'terra')
    # rainwater pipes on the back
    for x in(-PW,PW):B(.09,RY+.1-GY,.09,(x,(RY+GY)/2,-6.20),'black')
    # the porch of the middle house: four round columns, a flat top that carries the balcony
    def col(x,z,y1,r=.17):
        B(.46*r/.17,.12,.46*r/.17,(x,.06,z),'stonec');t.lathe([(0,.12),(r*1.22,.12),(r*1.22,.17),(r*1.04,.22),(r,.28),(r*.97,1.2),(r*.84,y1-.22),(r*.95,y1-.20),(r*.95,y1-.17),(r*.85,y1-.15),(r*1.15,y1-.08),(0,y1-.08)],(x,0,z),20);B(.42*r/.17,.08,.42*r/.17,(x,y1-.04,z))
    ye=U-.46
    for x in(-PX+.24,-PX+.98,PX-.98,PX-.24):col(x,ZP-.24,ye)
    for x in(-PX+.24,PX-.24):F(x,ye/2,.34,ye,.10)
    def slab(x0,x1,z1,y,h,over,mat='ext'):B(x1-x0+2*over,h,z1+over-6.2,((x0+x1)/2,y,(z1+over+6.2)/2),mat)
    slab(-PX,PX,ZP,ye+.10,.20,-.06);slab(-PX,PX,ZP,ye+.24,.08,.02);slab(-PX,PX,ZP,ye+.33,.10,.14);slab(-PX,PX,ZP,ye+.40,.05,.18)
    for x in np.arange(-PX+.05,PX,.19):B(.09,.08,.10,(x,ye+.255,ZP-.0))
    # the balcony along all three houses: a stone shelf on brackets and an iron rail with circles and leaves
    BD=1.02
    for a,b in SEG:
        p,ry=at_((a+b)/2,BD/2);B((b-a)/seg((a+b)/2)[2]+.05,.10,BD+.06,(p[0],U-.075,p[1]),'stonec',ry=ry)
    for x in[*np.arange(-9.9,-1.9,1.135),*np.arange(2.05,10.1,1.135)]:
        for q,d in((.0,.80),(.11,.55),(.21,.32)):F(x,U-.18-q,.13,.12,d)
    def rail(P,y):   # P: points along it
        P=[np.array(p,float) for p in P]
        for a,b in zip(P,P[1:]):
            d=b-a;L=np.hypot(*d);c=(a+b)/2;ry=-np.arctan2(d[1],d[0]);k=max(1,round(L/.44))
            for yy,h,w in((.98,.035,.055),(.10,.025,.03),(.80,.016,.02)):B(L+.02,h,w,(c[0],y+yy,c[1]),'black',ry=ry)
            for i in range(k+1):u=a+d*i/k;B(.022,.98,.022,(u[0],y+.49,u[1]),'black',ry=ry)
            for i in range(k):   # an oval with a leaf in every panel
                u=a+d*(i+.5)/k;e=d/L;w=L/k*.5-.02;V=np.linspace(0,2*pi,13);K.tube(IR,'black',np.array([(u[0]+e[0]*w*cos(v),y+.45+.33*sin(v),u[1]+e[1]*w*cos(v)) for v in V]),.007,4)
                for sg in(-1,1):K.tube(IR,'black',np.array([(u[0]+e[0]*sg*w*.62*sin(v)*.9,y+.14+.60*v/pi,u[1]+e[1]*sg*w*.62*sin(v)*.9) for v in np.linspace(0,pi,7)]),.007,4)
                K.tube(IR,'black',np.array([(u[0]-e[0]*w,y+.89,u[1]-e[1]*w),(u[0],y+.83,u[1]),(u[0]+e[0]*w,y+.89,u[1]+e[1]*w)]),.006,4)
    X=[-XE+.10,*EDG[1:-1],XE-.10];rail([at_(x,BD-.05)[0] for x in X],U)
    for x in(-XE+.10,XE-.10,-PW,PW):rail([at_(x,.03)[0],at_(x,BD-.05)[0]],U)
    # steps: three houses, broad stone treads, spear-headed railings beside them and along the front
    t.steps(-1.45,1.45,ZP,1,3,'stonec');[t.steps(q*6.84-.62,q*6.84+.62,7.62,1,3,'stonec') for q in(-1,1)]
    def spear(p,q,y0,y1,h=1.05):   # from p to q, the ground going from y0 to y1
        p,q=np.array(p,float),np.array(q,float);d=q-p;L=np.hypot(*d);k=max(2,round(L/.125))
        K.tube(IR,'black',np.array([(p[0],y0+h-.12,p[1]),(q[0],y1+h-.12,q[1])]),.016,6);K.tube(IR,'black',np.array([(p[0],y0+.12,p[1]),(q[0],y1+.12,q[1])]),.012,5)
        for i in range(k+1):
            u=p+d*i/k;y=y0+(y1-y0)*i/k;e=i in(0,k);B(.04 if e else .016,h,.04 if e else .016,(u[0],y+h/2-.02,u[1]),'black')
            P,F_,U_=K.lathe([(0,0),(.020,0),(.026,.035),(0,.11)] if not e else [(0,0),(.03,0),(.045,.05),(.02,.11),(0,.15)],4 if not e else 8);IR.add('black',P+np.array((u[0],y+h-.03,u[1])),F_,U_)
    for x in(-1.55,1.55):spear((x,ZP+.05),(x,ZP+1.02),-.02,GY)
    for q in(-1,1):
        for x in(6.14,7.54):spear((q*x,6.62 if x<7 else 6.75),(q*x,7.60),0,0);spear((q*x,7.66),(q*x,8.60),-.02,GY)
        spear((q*1.88,6.34),(q*1.88,7.40),0,0)
    # the back terrace: a coping, three flights of steps
    for a,b in((-10.2,-9.65),(-8.4,-.85),(.85,8.4),(9.65,10.2)):B(b-a,.10,.30,((a+b)/2,.02,-8.18),'stonec')
    for c in(-9.02,0,9.02):t.steps(c-.62 if c else -.85,c+.62 if c else .85,-8.3,-1,3,'stonec')
    for a,b in((-10.13,-9.69),(-8.35,-.90),(.90,8.35),(9.69,10.13)):spear((a,-8.2),(b,-8.2),.03,.03,1.0)
    for x in(-10.13,10.13):spear((x,-8.2),(x,-6.2),.0,.0,1.03)
    for x in(-9.69,-8.35,-.90,.90,8.35,9.69):spear((x,-8.25),(x,-9.35),-.02,GY,1.03)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    grand_=('hall','stair','dining','parlor','lib','landu','draw','music','writ');dado=('hall','stair','dining','landu','landv','landw')
    for r,q in enumerate(RMS):
        if r in OUT or q[0] in('mech','wine'):continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];good=n in grand_;bh=.22 if good else .16
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                l=p-x;c=(x+p)/2
                if l>.02:
                    put(r,w,l,bh,.022,c,bh/2,.011);put(r,w,l,.03,.034,c,bh+.012,.017)
                    if n in dado:put(r,w,l,.07,.022,c,.90,.011);put(r,w,l,.028,.042,c,.945,.021)
                    if n in dado and l>.5:   # flat panels in frames under the rail
                        k_=max(1,round(l/.75))
                        for i in range(k_):
                            u=x+l*(i+.5)/k_;W=l/k_-.16
                            for yy in(.32,.80):put(r,w,W,.022,.014,u,yy,.007)
                            for e in(-1,1):put(r,w,.022,.50,.014,u+e*W/2,.56,.007)
                x=k
        if n in('dining','parlor','lib','draw','music','writ','main','hall'):vic.medallion(g((r,4),'white'),(x0+x1)/2,y+h,(z0+z1)/2,.70 if n=='draw' else .46)
REG=dict(n='London crescent',model='London crescent',style='Crescent',look=3,after='brown',heat='rad()',tp="[('bt_wood',None)]",ent=['hall',0,4.6,0],
 note='A crescent is a row of houses built along a curve and treated as one great building, so that every front door seems to belong to a palace. The first famous one, the Royal Crescent in Bath, was finished in 1774. Behind the matching fronts, each owner could build the rooms and the back however they liked.',
 hs=dict(sky='sky2',yr=1825,sz='Extra large',d='Three houses behind one curved front of cream stucco. The middle one is grand, with a round stair that rises through five floors, a drawing room across the whole front, a library and a music room. The two at the ends are narrow, each with a winding stair and a studio.'),
 lot="""n='London crescent',D=21.6,gy=.62,dx=14.6,px=0,front=(0,8.9),drive=(-1.6,1.5),ground='lawn',yard='cresc',lab=14.0,letter='mblack',
  body=[(-10.34,10.34,-6.14,6.3),(5.67,10.34,6.2,6.6),(-10.34,-5.67,6.2,6.6),(8.0,10.34,6.5,6.95),(-10.34,-8.0,6.5,6.95)],flat=[(-1.95,1.95,6.1,7.88),(6.14,7.54,6.4,7.64),(-7.54,-6.14,6.4,7.64),(-10.2,10.2,-8.32,-6.1)],
  step=[(-1.45,1.45,7.86,9.0,-.02,-.62),(6.22,7.46,7.62,8.76,-.02,-.62),(-7.46,-6.22,7.62,8.76,-.02,-.62),(-.85,.85,-9.44,-8.3,-.62,-.02),(8.4,9.64,-9.44,-8.3,-.62,-.02),(-9.64,-8.4,-9.44,-8.3,-.62,-.02)],
  low=[(x-.2,x+.2,7.42,7.82,0,3.) for x in(-1.71,-.97,.97,1.71)]+[(x-.05,x+.05,7.9,8.9,-.62,.9) for x in(-1.55,1.55)]+[(q*x-.05,q*x+.05,6.6,8.62,-.3,1.0) for x in(6.14,7.54) for q in(-1,1)],
  path=[(0,10.4),(0,8.9)],back=[(0,-10.6),(0,-9.2),(0,-7.2)],wstep=[(-1.6,1.6,7.8,9.1),(6.1,7.6,7.6,8.9),(-7.6,-6.1,7.6,8.9),(-1.0,1.0,-9.6,-8.2),(8.3,9.8,-9.6,-8.2),(-9.8,-8.3,-9.6,-8.2)],edge=[(-10.36,10.36,-6.16,7.05),(-2.0,2.0,6.1,7.9),(-10.25,10.25,-8.35,-6.1)],
  lamps=[(-.95,6.6,2.4,.7),(.95,6.6,2.4,.7),(6.0,6.8,2.3,.6),(-6.0,6.8,2.3,.6)],park=[('car_classic',14.6,.6,'#2f3a44',pi*0,.0)]""",
 yard="('bistro',-4.4,-7.2,0),('foch',-5.1,-7.2,-P/2),('foch',-3.7,-7.2,P/2),('ne_urn',-1.5,-7.9,0),('ne_urn',1.5,-7.9,0)")
