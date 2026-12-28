"""A Montreal duplex of about 1910: two flats, one above the other, a gray limestone front, a pressed-metal cornice, and the outside iron stair that climbs from the front garden and turns to the balcony of the flat upstairs. Our own design in the manner of the city."""
import numpy as np,make as K,vic
from math import pi,sin,cos
from ext import *
import spiral as Sp
OAK=(.42,.30,.18);TIL=(.62,.60,.55);STO=(.50,.48,.45);G=0;EXT=12;BLOCKS=True;WOOD='walnut';U=3.25;H=2.9;GY=-.95
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-3.3,3.3,-6.5,6.0;ZF,ZB=6.14,-6.64;X=3.44
FW=[(-.55,.45),(1.55,2.55)]
PLAN=dict(H=H,tx=.08,u0=.73,hdri='lakeside',style='montr',rail='black',ground=1,gy=GY,lot=[0,0,7,12],path=[-2.35,0,13.0],foot=[0,0,3.8,6.6],rooms=[
 R('hall','Hall, lower flat',A,-1.30,-2.8,D,OAK,.1),R('parlor','Front parlor, lower flat',-1.18,B_,2.3,D,OAK,.5),R('dining','Dining room, lower flat',-1.18,B_,-.9,2.18,OAK,.5),R('bath','Bathroom, lower flat',-1.18,1.30,-2.8,-1.02,TIL,.3),R('closet','Closet, lower flat',1.42,B_,-2.8,-1.02,OAK,0),R('kitchen','Kitchen, lower flat',A,.10,C,-2.92,TIL,.4),R('main','Bedroom, lower flat',.22,B_,C,-2.92,OAK,-.4),
 R('hallu','Hall, upper flat',A,-1.90,-2.8,D,OAK,.1,U),R('lib','Library parlor, upper flat',-1.78,B_,.70,D,OAK,.5,U),R('closetu','Closet, upper flat',1.42,B_,-2.8,-.0,OAK,0,U) if 0 else R('bathu','Bathroom, upper flat',-1.78,.90,-2.8,.58,TIL,.3,U),R('kitchu','Kitchen, upper flat',A,.10,C,-2.92,TIL,.4,U),R('mainu','Bedroom, upper flat',.22,B_,C,-2.92,OAK,-.4,U),
 R('porch','Front gallery',A-.1,-1.25,ZF,7.45,STO,.1,G,3.0),R('balc','Upstairs balcony',A-.1,-.15,ZF,7.45,STO,.1,U,3.0),R('deck','Back gallery',A-.1,-.2,-8.1,ZB,OAK,pi,G,3.0),R('decku','Upstairs back gallery',A-.1,-.2,-8.1,ZB,OAK,pi,U,2.8),
 R('closetu','Closet, upper flat',1.02,B_,-2.8,.58,OAK,0,U)],
 win=[(1,2,*q,.45,2.45,1) for q in FW]+[(8,2,*q,.45,2.45,1) for q in FW]+[(5,0,-1.05,-.25,1.12,2.30,1),(6,0,.75,1.65,.70,2.30,1),(6,0,2.0,2.9,.70,2.30,1),(10,0,-1.05,-.25,1.12,2.30,1),(11,0,.75,1.65,.70,2.30,1),(11,0,2.0,2.9,.70,2.30,1)],
 doors=[(0,12,-2.85,-1.90,2.35),(0,1,2.7,4.1,2.3),(1,2,-.1,2.2,2.4),(0,2,.30,1.2,2.15),(0,3,-2.2,-1.4,2.1),(0,5,-2.25,-1.40,2.15),(5,6,-4.9,-4.05,2.1),(6,4,1.7,2.5,2.1),(5,14,-2.75,-1.75,2.2),
  (7,13,-2.85,-1.98,2.35),(7,8,2.7,4.1,2.3),(7,9,-1.9,-1.1,2.1),(7,10,-3.0,-2.15,2.15),(10,11,-4.9,-4.05,2.1),(11,16,1.7,2.5,2.1),(10,15,-2.75,-1.75,2.2)],
 out={12:(5,),13:(5,),14:(5,),15:(5,)},bare=[],sky=[],stairs=[])
import base as Bs
Bs.cellar(PLAN,[('base','Family room',-1.18,3.3,-.9,6.0,Bs.WD,.5,'fin'),('stair','Basement hall',-3.3,-1.30,-2.8,6.0,Bs.CO,.2,'fin'),('mech','Furnace room and laundry',-3.3,3.3,-6.5,-2.92,Bs.CO,.5,'plain'),('stor','Storage room',-1.18,3.3,-2.8,-1.02,Bs.CO,.3,'plain')],[(1,0,1.0,1.9,2.05),(1,2,-2.2,-1.40,2.05),(1,3,-2.3,-1.5,2.05)],Bs.below(0,-3.3,-2.36,-1.98,rail=1))
PLAN['stairs'][-1]['a']+=1
PLAN['win']+=[(17,2,*q,1.62,2.18,2) for q in((-.45,.35),(1.65,2.45))]
# the twin next door: the same house in a mirror, wall to wall with the first, so that the two front galleries meet and the two stairs sweep apart
ZW=-2*X;mx=lambda x:ZW-x;N1=len(PLAN['rooms'])
def _twin():
    RM=PLAN['rooms'];side=lambda n,t:(n.replace(', lower flat',', lower '+t).replace(', upper flat',', upper '+t) if ' flat' in n else n+', '+t)
    beside=lambda a,b:min(abs(RM[a][3]-RM[b][2]),abs(RM[b][3]-RM[a][2]))<.4   # the two rooms lie side by side, so their door is measured from front to back
    ds=[(a+N1,b+N1,*((p,q) if beside(a,b) else (mx(q),mx(p))),*k) for a,b,p,q,*k in PLAN['doors']]
    PLAN['win']+=[(r+N1,{1:3,3:1}.get(w,w),*((a,b) if w in(1,3) else (mx(b),mx(a))),*k) for r,w,a,b,*k in PLAN['win']]
    PLAN['doors']+=ds;PLAN['out'].update({k+N1:v for k,v in list(PLAN['out'].items())});PLAN['under'].update({k+N1:v for k,v in list(PLAN['under'].items())})
    for q in list(PLAN['stairs']):
        q={**q,'a':q['a']+N1,'b':q['b']+N1,'x0':mx(q['x1']),'x1':mx(q['x0'])}
        if 'well' in q:w=q['well'];q['well']=[mx(w[1]),mx(w[0]),*w[2:]]
        PLAN['stairs'].append(q)
    PLAN['rooms']=[(q[0],side(q[1],'right'),*q[2:]) for q in RM]+[(q[0]+'2',side(q[1],'left'),mx(q[3]),mx(q[2]),*q[4:7],-q[7],*q[8:]) for q in RM]
_twin();PLAN.update(tx=.09,lot=[-X,0,14,12],foot=[-X,0,7.3,6.6])
EV=6.40;RF=6.62;CX,CZ,R0,R1=-.15,8.85,1.47,2.43;NS=22;RI=(U-GY)/(NS+1);TR=.255;ZS=CZ+10*TR   # the stair: ten steps straight, twelve round the bend
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    L=mx(X);W(2,3,L,X,GY,-.12,ZF);W(2,0,L,X,-.12,RF,ZF);W(0,3,L,X,GY,-.12,ZB);W(0,1,L,X,-.12,RF,ZB)
    for w,at in((1,L),(3,X)):W(w,3,ZB,ZF,GY,-.12,at);W(w,1,ZB,ZF,-.12,RF,at)
    # the steep little slate roof that hides the flat one
    a,b=(RF+.12,ZF+.02),(RF+1.16,ZF-.42);s.slope((L+.02,b[0],b[1]),(1,0,0),4*X-.04,(0,a[0]-b[0],a[1]-b[1]),np.hypot(1.04,.44),(0,.39,.92))
    for w,at in((1,L+.02),(3,X-.02)):W(w,1,ZF-.42-.3,ZF+.02,RF,RF+1.16,at,[(0,1.16),(.74,1.16),(.74,1.06),(.30,0),(0,0)])
    W(0,1,L,X,RF-.05,RF+1.16,ZF-.72)
def outside(g,wins,doors,glass):
    _openings(g,wins,doors,glass);_whole(g);D={};_half(lambda k,m:D.setdefault((k,m),K.M()))
    for (k,m),h in D.items():
        o=g(k,m)
        for n,L in h.p.items():
            for P,F,U_,C_,N_ in L:
                P,F=np.array(P,float),np.array(F);o.p.setdefault(n,[]).append((P,F,U_,C_,N_));Q=P.copy();Q[:,0]=ZW-Q[:,0];M_=None if N_ is None else np.array(N_)*[-1,1,1];o.p[n].append((Q,F[:,::-1],U_,C_,M_))
def _openings(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;IR=g(EXT,'black');ST='ext'
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;h=hi-lo;t.sash(glass,w,a,b,lo,hi,at)
        if hi<0:
            bar(w,c,hi+.09,at,.02,W+.24,.16,.05,'stonef');bar(w,c,lo-.05,at,.03,W+.2,.08,.10,'stonef');bar(w,c,m,at,-.07,.04,h,.035,'white');continue
        bar(w,c,m,at,-.07,W,.05,.04,'white')
        if w==2:
            for u in(a-.10,b+.10):bar(w,u,m,at,.02,.20,h+.02,.05,'traver')
            bar(w,c,hi+.13,at,.03,W+.52,.26,.07,'traver');bar(w,c,hi+.29,at,.06,W+.62,.06,.14,'traver');bar(w,c,hi+.13,at,.065,.20,.24,.05,'traver');bar(w,c,lo-.06,at,.05,W+.44,.11,.14,'traver')
            bar(w,c,hi-.42,at,-.066,W,.045,.035,'white')
        else:bar(w,c,hi+.09,at,.014,W+.26,.18,.05,'traver');bar(w,c,lo-.05,at,.03,W+.22,.09,.11,'traver')
    for w,a,b,lo,hi,at in doors:
        for q in(a-.07,b+.07):bar(w,q,(lo+hi)/2,at,.02,.14,hi-lo,.06,'white')
        bar(w,(a+b)/2,hi+.10,at,.03,b-a+.42,.20,.08,'white');bar(w,(a+b)/2,lo-.021,at,-.07,b-a+.02,.05,.17,'traver')
def _whole(g):   # what runs across both houses in one piece
    t=Trim(g,EXT,GY);B=t.B;y=RF-.32
    for q,h,d in((-.10,.12,.10),(U-.12,.20,.06)):B(4*X+.02,h,d,(-X,q,ZF+d/2),'traver')
    for h,d,yy in((.10,.12,y),(.26,.06,y+.18),(.07,.34,y+.345),(.09,.44,y+.42),(.05,.50,y+.485)):B(4*X+.06,h,d,(-X,yy,ZF+d/2),'ext')
    B(.16,.30,.30,(-X,y+.17,ZF+.15),'ext')
    B(.30,.80,.24,(-X,RF+.55,ZF+.08),'ext');t.lathe([(0,0),(.12,0),(.07,.07),(.06,.12),(.15,.24),(.16,.33),(.10,.43),(.04,.47),(.04,.54),(0,.58)],(-X,RF+.95,ZF+.08),12)
    B(4*X-.5,.03,.03,(-X,RF+1.46,ZF-.42),'black');[B(.018,.30 if i%3 else .42,.018,(x,RF+1.31+(.0 if i%3 else .06),ZF-.42),'black') for i,x in enumerate(np.linspace(mx(X)+.3,X-.3,97))]
    B(4*X-.02,.10,ZF-ZB-.72,(-X,RF-.06,(ZF+ZB-.70)/2),'concr');B(4*X,.24,.22,(-X,RF+.08,ZB+.10),'traver');B(.34,.42,ZF-ZB-.8,(-X,RF+.17,(ZF+ZB-.8)/2),'brick');B(.42,.06,ZF-ZB-.8,(-X,RF+.41,(ZF+ZB-.8)/2),'traver')
    for y0,y1 in((GY,-.2),(0,U-.2)):B(.16,y1-y0,.12,(-X,(y0+y1)/2,7.35),'white');[B(.23,.07,.19,(-X,q,7.35),'white') for q in(y0+.05,y1-.05)]
def _half(g):   # one house; the other is its mirror image
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;IR=g(EXT,'black');ST='ext'
    for i in range(14):
        y=.12+.46*i
        for x in(-X+.14,X-.14):B(.28 if i%2 else .20,.40,.035,(x,y+.18,ZF+.016),'traver')
    y=RF-.32;CO='ext'
    for x in np.linspace(-X+.16,X-.16,9)[1:]:
        for k,(dy,d,h) in enumerate(((.02,.14,.12),(.13,.22,.12),(.24,.30,.12))):B(.13,h,d,(x,y+dy,ZF+d/2),CO)
    for x in np.linspace(-X+.16,X-.16,9)[:-1]+.41:B(.46,.13,.02,(x,y+.17,ZF+.07),CO)
    # over the middle a small gable with a round window, urns at the ends, a crest of iron
    yb=RF+.17;B(1.50,.90,.10,(1.0,yb+.45,ZF+.12),CO)
    for q in(-1,1):B(.94,.10,.26,(1.0+q*.40,yb+1.07,ZF+.14),CO,rz=-q*.46);B(.14,.98,.16,(1.0+q*.70,yb+.46,ZF+.14),CO)
    for i in range(6):f=1-(i+.5)/6;B(1.36*f,.066,.09,(1.0,yb+.92+.062*i,ZF+.12),CO)
    ring=[(1.0+.27*cos(a),yb+.55+.27*sin(a),ZF+.185) for a in np.linspace(0,2*pi,25)];K.tube(t.m,'ext',np.array(ring),.035,6)
    P,F,U_=K.lathe([(0,0),(.25,0),(.25,.006),(0,.006)],24);P=np.array(P);t.g(EXT,'black').add('black',P[:,[0,2,1]]*[1,1,1]+np.array((1.0,yb+.55,ZF+.172)),F,U_)
    for x in(X-.14,):B(.24,.80,.24,(x,RF+.55,ZF+.08),CO);t.lathe([(0,0),(.10,0),(.06,.06),(.05,.10),(.12,.20),(.13,.28),(.08,.36),(.03,.40),(.03,.46),(0,.50)],(x,RF+.95,ZF+.08),12)
    # flat roof behind it, a brick chimney, a hatch
    for x in(X-.11,):B(.22,.24,ZF-ZB-.8,(x,RF+.08,(ZF+ZB-.8)/2),'traver')
    B(.62,1.25,.46,(2.6,RF+.6,-2.0),'brick');B(.72,.09,.56,(2.6,RF+1.26,-2.0),'traver');[t.lathe([(0,0),(.10,0),(.085,.30),(.10,.32),(0,.32)],(2.6+q*.15,RF+1.30,-2.0),10,'terra') for q in(-1,1)]
    # galleries, front and back: floors of boards on beams, posts, iron rails
    def rail(p,q,y,step=.115):
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);c=(p+q)/2;ry=0 if abs(p[1]-q[1])<.01 else pi/2
        for yy,h,w in((1.02,.035,.05),(.12,.022,.022),(.86,.018,.018)):B(L,h,w,(c[0],y+yy,c[1]),'black',ry=ry)
        n=max(2,round(L/step))
        for i in range(n+1):
            u=p+(q-p)*i/n;e=i in(0,n);B(.036 if e else .014,1.05 if e else .90,.036 if e else .014,(u[0],y+(.52 if e else .57),u[1]),'black')
            if i<n:v=p+(q-p)*(i+.5)/n;K.tube(IR,'black',np.array([(v[0]+.036*cos(a)*(ry==0),y+.94+.036*sin(a),v[1]+.036*cos(a)*(ry!=0)) for a in np.linspace(0,2*pi,9)]),.005,4)
    def gallery(x0,x1,z0,z1,y,post):
        B(x1-x0,.07,z1-z0,((x0+x1)/2,y-.055,(z0+z1)/2),'cedar');B(x1-x0+.05,.20,.06,((x0+x1)/2,y-.14,z1 if z1>0 else z0),'white')
        for x in(x0+.03,x1-.03):B(.06,.18,z1-z0-.02,(x,y-.15,(z0+z1)/2),'white')
        for x,yb_,yt in post:zz=(z1-.10) if z1>0 else (z0+.10);B(.12,yt-yb_,.12,(x,(yb_+yt)/2,zz),'white');[B(.19,.07,.19,(x,q,zz),'white') for q in(yb_+.05,yt-.05)]
    xa=A-.1;zf=7.45
    gallery(-X,-1.25,ZF,zf,0,[(-1.33,GY,-.2)]);gallery(-X,-.15,ZF,zf,U,[(-.24,GY,U-.2)])
    rail((xa+.05,zf-.05),(-3.02,zf-.05),0);rail((-1.60,zf-.05),(-1.30,zf-.05),0);rail((-1.30,ZF+.06),(-1.30,zf-.05),0);rail((xa+.05,ZF+.06),(xa+.05,zf-.05),0)
    rail((xa+.05,zf-.05),(-.20,zf-.05),U);rail((xa+.05,ZF+.06),(xa+.05,zf-.05),U);rail((-.20,ZF+.06),(-.20,6.40),U)
    n=4;ri=-GY/(n+1)
    for i in range(n):B(1.36,.045,.30,(-2.31,-ri*(i+1)-.02,zf+.15+.28*i),'cedar')
    for x in(-2.97,-1.65):
        B(.05,.20,1.42,(x,(GY+0)/2-.06,zf+.56),'black',rx=np.arctan2(-GY,1.40));K.tube(IR,'black',np.array([(x,.95,zf-.05),(x,.95-.0,zf+.02),(x,GY+.98,zf+1.32)]),.018,7)
        for i in range(7):f=(i+.5)/7;B(.014,.92,.014,(x,GY*f*.96+.48,zf+.02+1.28*f),'black')
        B(.045,1.02,.045,(x,GY+.51,zf+1.33),'black');Sp.vic_ball(IR,'black',(x,GY+1.05,zf+1.33),.04)
    gallery(xa,-.2,-8.1,ZB,0,[(xa+.08,GY,-.2),(-.28,GY,-.2)]);gallery(xa,-.2,-8.1,ZB,U,[(xa+.08,0,U-.2),(-.28,0,U-.2)])
    for y in(0,U):rail((xa+.05,ZB-.06),(xa+.05,-8.05),y);rail((-.25,ZB-.06),(-.25,-8.05),y)
    rail((xa+.05,-8.05),(-.25,-8.05),U);rail((xa+.05,-8.05),(-2.45,-8.05),0);rail((-1.15,-8.05),(-.25,-8.05),0);t.steps(-2.40,-1.20,-8.1,-1,4,'cedar')
    for x in(-2.42,-1.18):
        K.tube(IR,'black',np.array([(x,.95,-8.05),(x,.95,-8.12),(x,GY+.98,-9.42)]),.018,7);B(.045,1.02,.045,(x,GY+.51,-9.43),'black');Sp.vic_ball(IR,'black',(x,GY+1.05,-9.43),.04)
        for i in range(7):f=(i+.5)/7;B(.014,.92,.014,(x,GY*f*.96+.48,-8.12-1.28*f),'black')
    # the iron stair: strings, treads, a rail of twisted bars with scrolls
    ang=lambda k:-(pi/2)*k/12;pt=lambda r,k:(CX+r*cos(ang(k)),CZ+r*sin(ang(k)))   # k: treads round the bend
    for i in range(NS):
        y=GY+RI*(i+1)
        if i<10:z=ZS-TR*(i+.5);B(R1-R0,.035,TR+.03,((R0+R1)/2+CX,y-.018,z),'black');B(R1-R0-.06,.012,TR-.03,((R0+R1)/2+CX,y+.002,z),'cedar')
        else:k=i-10;Sp.wedge(IR,'black',CX,CZ,R0,R1,ang(k)+.012,ang(k+1),y-.036,y,2);Sp.wedge(g(EXT,'cedar'),'cedar',CX,CZ,R0+.03,R1-.03,ang(k)-.012,ang(k+1)+.012,y-.001,y+.008,2)
    def path(r,dy):   # a line along one side of the stair, dy above the noses
        P=[(CX+r,GY+RI*(.5+(ZS-z)/TR)+dy,z) for z in np.linspace(ZS+.0,CZ,8)];return P+[(pt(r,k)[0],GY+RI*(10.5+k)+dy,pt(r,k)[1]) for k in np.linspace(.6,12,18)]
    for r in(R0,R1):
        P=np.array(path(r,.0))
        for a,b in zip(P[:-1],P[1:]):   # the string: a flat band on edge
            d=b-a;L=np.hypot(d[0],d[2]);ry=np.arctan2(-d[2],d[0]);l=np.linalg.norm(d);B(l+.02,.20,.022,tuple((a+b)/2+(0,-.02,0)),'black',ry=ry,rz=np.arctan2(d[1],L))
        K.tube(IR,'black',np.array(path(r,1.00)),.021,8);K.tube(IR,'black',np.array(path(r,.84)),.009,5)
        for i in range(44):
            u=(i+.5)/2;
            if u<10:x,z=CX+r,ZS-TR*u
            else:x,z=pt(r,u-10)
            y=GY+RI*(u+.5);B(.014,.92,.014,(x,y+.52,z),'black')
            if i%2==0:q=np.arange(0,2*pi+.1,pi/4);a_=0 if u<10 else ang(u-10);K.tube(IR,'black',np.array([(x-.05*cos(v)*sin(-a_),y+.92+.05*sin(v),z+.05*cos(v)*cos(a_)) for v in q]),.0055,4)
        x,z=CX+r,ZS+.03;B(.055,1.14,.055,(x,GY+.57,z),'black');Sp.vic_ball(IR,'black',(x,GY+1.19,z),.055)
    for r,k in((R0+.02,5.),(R1-.02,5.)):x,z=pt(r,k);K.cyl(IR,'black',.035,RI*15+.2,(x,GY,z),n=10)
    # a lamp by each door
    for x,y in((-1.66,1.85),(-1.60,U+1.85)):B(.13,.24,.13,(x,y,ZF+.12),'black');B(.19,.03,.19,(x,y+.14,ZF+.12),'black')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0] in('mech','stor','mech2','stor2'):continue
        x0,x1,z0,z1=q[2:6]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.18,.02,(x+p)/2,.09,.01);put(r,w,p-x,.03,.03,(x+p)/2,.195,.015)
                x=k
REG=dict(n='Montreal duplex',model='Montreal duplex',style='Montreal',look=3,after='brown',heat='rad()',tp="[('bt_wood',None)]",ent=['hall',-2.35,5.0,0],
 note='In Montreal, stairs were moved outside to the front. That left more room inside for two or three families, one above the other, and the hallways did not have to be heated. Everyone also gets a front door of their own.',
 hs=dict(sky='sky2',yr=1910,sz='Large',d='A pair of houses in a mirror, four flats in all: two behind the front galleries, two up the winding iron stairs that sweep apart to left and right. Limestone front, a gray slate edge to the roof, dark wood, colored glass, books to the ceiling upstairs, and in the basements a family room and a music room.'),
 lot="""n='Montreal duplex',D=20.9,gy=.95,dx=9.6,px=1.8,front=(1.8,12.0),drive=(-1.6,1.4),ground='lawn',yard='montr',lab=9.4,letter='mblack',
  body=[(-3.5,3.5,-6.7,6.2)],flat=[(-3.4,-1.25,6.1,7.47),(-3.4,-.2,-8.1,-6.6)],step=[(-3.0,-1.62,7.45,8.80,-.02,-.95),(-2.4,-1.2,-9.55,-8.1,-.95,-.02),(1.32,2.28,8.85,11.42,.88,-.95),(-3.4,-.1,6.1,7.47,3.25,3.251),(-3.4,-.2,-8.1,-6.6,3.25,3.251)]
    +[(x-.16,x+.16,z-.16,z+.16,y,y+.001) for x,z,y in [(-.15+r*cos(a),8.85-r*sin(a),.876+2.19*a/(pi/2)+.06) for a in np.linspace(.05,pi/2+.06,20) for r in(1.6,1.83,2.06,2.3)]],
  low=[(-.15+r*cos(a)-.05,-.15+r*cos(a)+.05,8.85-r*sin(a)-.05,8.85-r*sin(a)+.05,.62+2.19*a/(pi/2),1.95+2.19*a/(pi/2)) for a in np.linspace(0,pi/2,27) for r in(1.44,2.47)]
    +[(-.15+r-.05,-.15+r+.05,8.85+.255*k,8.85+.255*(k+1),.6-.1826*k,1.85-.1826*k) for k in range(10) for r in(1.44,2.47)]
    +[(1.4,2.2,8.85+.255*k,9.1+.255*k,-.95,.45-.1826*k) for k in range(5)]+[(-3.45,-3.35,6.2,7.45,0,1),(-1.33,-1.23,6.2,7.45,0,1),(-1.62,-1.25,7.37,7.47,0,1),(-3.4,-3.0,7.37,7.47,0,1),(-3.45,-3.35,6.2,7.45,3.2,4.3),(-3.4,-.15,7.40,7.50,3.2,4.3),(-.25,-.12,6.1,6.42,3.2,4.3),(-3.45,-3.35,-8.1,-6.7,0,1),(-.25,-.15,-8.1,-6.7,0,1),(-3.4,-2.42,-8.1,-8.0,0,1),(-1.18,-.2,-8.1,-8.0,0,1),(-3.45,-3.35,-8.1,-6.7,3.2,4.3),(-.25,-.15,-8.1,-6.7,3.2,4.3),(-3.4,-.2,-8.15,-8.02,3.2,4.3),(-.30,-.18,7.29,7.41,-.95,3.1)],
  path=[(-2.3,9.4),(-2.3,7.6),(-2.35,6.8)],back=[(-1.8,-10.6),(-1.8,-8.6),(-1.8,-7.2)],wstep=[(-3.1,-1.5,7.4,8.9),(-2.5,-1.1,-9.7,-8.0),(1.2,2.4,8.8,11.6)],edge=[(-3.5,3.5,-6.7,6.2),(-3.45,-1.2,6.1,7.5),(-3.45,-.15,-8.15,-6.6)],
  lamps=[(-1.66,6.6,1.85,.6),(-1.60,6.6,5.1,.6)],park=[('car_hatch',9.6,.6,'#6f8799',pi*0,.0)]""",
 yard="('bistro',-2.3,-12.4,0),('foch',-3.0,-12.4,-P/2),('foch',-1.6,-12.4,P/2),('bikek',2.9,-7.4,P/2),('bs_lin',2.2,-12.0,0),('plntb',1.4,-15.0,0)")
