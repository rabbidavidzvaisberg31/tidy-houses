"""A Prairie house of 1910: long lines of thin brick, wide roofs that hang far out, bands of patterned glass, rooms gathered round a broad chimney. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi
from ext import *
OAKF=(.50,.33,.18);TIL=(.62,.58,.50);STO=(.50,.44,.38);G=0;EXT=17;BLOCKS=True;WOOD='oak';U=3.10;H1,H2=2.75,2.45;GY=-.45
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-8.2,8.2
PLAN=dict(H=H1,tx=.095,u0=.73,hdri='je_gray_park',style='prair',rail='oak',midrail=False,ground=1,gy=GY,lot=[0,.4,10,9.5],path=[3.95,0,8.6],foot=[0,0,8.8,7],rooms=[
 R('living','Living room',A,-1.9,.6,5.0,OAKF,.6),R('dining','Dining room',-1.78,2.7,.6,5.0,OAKF,-.6),R('hall','Entry hall',2.82,5.2,-4.4,2.6,OAKF,0),R('study','Study',5.32,B_,-.4,2.6,OAKF,-.5),R('sun','Sunroom',5.32,B_,-4.4,-.52,TIL,.5),
 R('kitchen','Kitchen',A,-3.9,-4.4,.48,OAKF,.6),R('passage','Back passage',-3.78,2.7,-1.42,.48,OAKF,-pi/2),R('laundry','Laundry and pantry',-3.78,-1.9,-4.4,-1.54,TIL,.3),R('mech','Furnace room',-1.78,.9,-4.4,-1.54,STO,.3),R('powder','Powder room',1.02,2.7,-4.4,-1.54,TIL,.3),
 R('landing','Upstairs hall',2.82,5.2,-4.4,4.4,OAKF,pi,U,H2),R('main','Main bedroom',-2.2,2.7,.2,4.4,OAKF,.6,U,H2),R('dress','Dressing room',-4.9,-2.32,.2,4.4,OAKF,.5,U,H2),R('mbath','Main bathroom',-4.9,-2.32,-4.4,.08,TIL,.4,U,H2),
 R('two','Second bedroom',-2.2,2.7,-4.4,-1.6,OAKF,.6,U,H2),R('bathu','Shared bathroom',.4,2.7,-1.48,.08,TIL,-.6,U,H2),R('closet2','Second bedroom closet',-2.2,.28,-1.48,.08,OAKF,.4,U,H2),
 R('porch','Entry porch',2.84,8.34,2.74,5.14,STO,.1,G,2.55),R('terrace','Front terrace',-8.34,2.7,5.14,7.6,STO,.1,G,2.6),R('patio','Garden terrace',2.84,8.34,-7.0,-4.54,STO,pi,G,2.6)],
 win=[(0,2,-7.95,-6.35,.95,2.25,3),(0,2,-3.85,-2.25,.95,2.25,3),(0,1,1.35,4.25,.95,2.25,5),(1,2,-1.35,2.25,.95,2.25,6),(3,3,.15,2.05,.95,2.25,3),(3,2,5.75,7.75,.95,2.25,3),(4,3,-3.95,-1.05,.55,2.25,5),
  (5,1,-3.4,-1.6,1.12,2.25,3),(5,0,-7.4,-5.0,1.12,2.25,4),(2,0,3.0,3.9,.95,2.25,1),(9,0,1.55,2.15,1.3,2.25,1),(7,0,-3.3,-2.4,1.12,2.25,1),
  (11,2,-1.65,2.15,.75,2.1,6),(12,2,-4.4,-2.8,.75,2.1,3),(12,1,1.3,3.2,.95,2.1,3),(13,1,-3.3,-1.7,1.15,2.1,3),(13,0,-4.2,-3.0,1.15,2.1,2),(14,0,-1.65,2.15,.75,2.1,6),(10,2,3.25,4.75,.75,2.1,3),(10,0,3.25,4.75,.75,2.1,3),(10,3,-2.7,-.2,1.0,2.1,4)],
 doors=[(0,1,3.1,4.8,2.25),(1,2,.95,2.35,2.25),(2,3,1.35,2.2,2.1),(3,4,6.3,7.15,2.1),(0,5,-6.0,-5.1,2.1),(5,6,-1.2,-.3,2.1),(1,6,-1.2,-.3,2.1),(6,7,-3.3,-2.45,2.1),(6,8,-.9,-.05,2.1),(6,9,1.45,2.25,2.1),(2,6,-1.2,-.3,2.1),
  (10,11,1.0,1.9,2.1),(11,12,.55,1.4,2.1),(12,13,-4.6,-3.75,2.1),(10,14,-4.1,-3.2,2.1),(10,15,-1.2,-.4,2.1),(14,16,-1.9,-1.1,2.1),(0,18,-6.0,-4.2,2.25),(2,17,2.98,3.95,2.2),(4,19,5.85,7.65,2.25)],
 out={17:(5,),18:(5,),19:(5,)},bare=[],sky=[],stairs=[dict(a=2,b=10,x0=4.12,x1=5.2,z0=-3.35,z1=.75,ax=1,s=-1,n=17,well=[4.12,5.2,-3.35,.40],flip=1,sq=1)])
# the basement
import base as Bs
Bs.cellar(PLAN,[('base','Billiard room',-1.78,5.2,-4.4,2.6,Bs.WD,-.3,'fin'),('mech','Furnace room',5.32,8.2,-4.4,.6,Bs.CO,-.4,'raw')],[(0,1,-4.3,-3.45,2.05)],Bs.below(2,4.12,5.2,-3.35),('mech','stor','Pantry'))
X=8.34;ZB,ZF=-4.54,5.14;PZ=2.74;UX0,UX1,UZ=-5.04,5.34,4.54;ZT=7.6;ZG=-7.0;YS=.95
SL=.20;YE=2.80;EX=9.30;EF,EB=6.14,-5.54;VE=5.62;VX0,VX1,VZ=-6.20,6.50,5.70
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((2,-X,2.84,ZF),(1,ZB,ZF,-X),(0,-X,X,ZB),(3,ZB,PZ,X),(2,2.84,X,PZ),(3,PZ,ZF,2.84)):W(w,3,a,b,GY,-.02,at);W(w,1,a,b,-.02,YS,at);W(w,0,a,b,YS,3.0,at)
    for w,a,b,at in((2,UX0,UX1,UZ),(0,UX0,UX1,-UZ),(1,-UZ,UZ,UX0),(3,-UZ,UZ,UX1)):W(w,0,a,b,2.80,5.88,at)
    def face(ax,q,pts):   # a piece of a roof face: corners as (along the eave, distance in from the eave)
        e={('z',1):EF,('z',-1):EB,('x',1):EX,('x',-1):-EX}[ax,q];a0,a1=min(p[0] for p in pts),max(p[0] for p in pts);t=max(p[1] for p in pts);d0=min(p[1] for p in pts);h=np.hypot(1,SL);y=YE+t*SL;c=e-q*t
        o=(a0,y,c) if ax=='z' else (c,y,a0);u=(1,0,0) if ax=='z' else (0,0,1);dn=(0,-SL,q) if ax=='z' else (q,-SL,0);s.slope(o,u,a1-a0,dn,(t-d0)*h,(0,1,q*SL) if ax=='z' else (q*SL,1,0),[(a-a0,(t-d)*h) for a,d in pts])
    k=lambda e:abs(e)-UZ
    for q in(1,-1):
        d=k(EF if q>0 else EB);l,r=EX+UX0,EX-UX1;face('z',q,[(-EX,0),(EX,0),(EX-d,d),(-EX+d,d)]);face('z',q,[(-EX+d,d),(UX0,d),(UX0,l)]);face('z',q,[(EX-d,d),(UX1,d),(UX1,r)])
    for q,b in((-1,UX0),(1,UX1)):l=EX-abs(b);face('x',q,[(EB,0),(EF,0),(EF-l,l),(EB+l,l)])
    s.hip(VX0,VX1,-VZ,VZ,VE,SL)
    # low brick walls round the terraces, the pier at the corner of the porch
    for w,a,b,at in((2,-X,2.84,ZT),(1,ZF,ZT,-X),(3,ZF,ZT,2.84),(0,2.84,X,ZG),(1,ZG,ZB,2.84),(3,ZG,ZB,X)):
        y=.62 if not(w==0 or w==3 and at==2.84) else .62
        for lo,hi,m in((GY,-.02,3),(-.02,y,1)):
            if w==0:W(w,m,a,4.7,lo,hi,at);W(w,m,6.5,b,lo,hi,at);hi<0 and W(w,m,4.7,6.5,lo,hi,at)
            else:W(w,m,a,b,lo,hi,at)
    for w,a,b,at in((2,2.84,X,ZF),(3,PZ,ZF,X)):W(w,3,a,b,GY,-.02,at)
def outside(g,wins,doors,glass):
    from arches import fill
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;SK='skin';ST_=g(EXT,'stain')
    GRN=(.22,.42,.20);GLD=(.85,.58,.16);AMB=(.80,.32,.10);CRM=(.92,.86,.68)
    def pane(w,a,b,lo,hi,at,k):   # one tall casement: a wooden sash, lead lines like tall grass, small squares of colored glass
        W_=b-a;H=hi-lo;m=(lo+hi)/2;o=-.080
        for q in(a+.022,b-.022):bar(w,q,m,at,-.07,.044,H,.045)
        for q in(lo+.025,hi-.03):bar(w,(a+b)/2,q,at,-.07,W_,.05 if q<m else .06,.045)
        x0,x1,y0,y1=a+.045,b-.045,lo+.05,hi-.06;L=x1-x0;V=y1-y0;ld=lambda u,v,wd,h,**kk:bar(w,x0+L*u,y0+V*v,at,o,wd,h,.012,'black',**kk);s_=1 if k%2 else -1;f=lambda u:.5+s_*(u-.5)
        for u in(.16,.84):ld(u,.5,.009,V)
        for u,v in((.36,.30),(.50,.55),(.64,.40)):ld(f(u),1-v/2-.0,.008,V*v)
        ld(.5,.86,L,.008);ld(.5,.12,L,.008)
        sq=[(f(.36),.70,.055,GRN),(f(.36),.62,.040,GLD),(f(.50),.45,.060,AMB),(f(.50),.365,.045,GRN),(f(.64),.60,.055,GLD),(f(.64),.525,.040,GRN),(.08,.93,.070,GRN),(.92,.93,.070,GRN),(.08,.06,.060,GLD),(.92,.06,.060,GLD)]
        al=w in(0,2);Z=at+(o-.004)*(1 if w>1 else -1)
        for u,v,d,c in sq:
            x,y=x0+L*u,y0+V*v;h=d/2
            for sx in(-1,1):bar(w,x+sx*h,y,at,o,.007,d+.007,.014,'black');bar(w,x,y+sx*h,at,o,d+.007,.007,.014,'black')
            for e in(-1,1):   # colored on both faces
                P=np.array([(x+i*h,y+j*h,Z+e*.005) if al else (Z+e*.005,y+j*h,x+i*h) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))],float);n=(0,0,float(e)) if al else (float(e),0,0);F=np.array([[0,1,2],[0,2,3]]);nn=np.cross(P[1]-P[0],P[2]-P[0]);F=F if nn@np.array(n)>0 else F[:,::-1];ST_.add('stain',P,F,np.zeros((4,2)),np.tile((*c,1.)[:len(c)],(4,1)),np.tile(n,(4,1)))
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;n=max(1,round(W/.62));glass.append((w,a,b,lo,hi,at-(.095 if w>1 else -.095)))
        for i in range(n):pane(w,a+W*i/n,a+W*(i+1)/n,lo,hi,at,i)
        for i in range(n+1):bar(w,a+W*i/n+(.0 if 0<i<n else (-.05 if i==0 else .05)),m,at,.0 if 0<i<n else .012,.07 if 0<i<n else .10,hi-lo,.09 if 0<i<n else .05)
        bar(w,c,lo-.045,at,.05,W+.24,.09,.16,SK)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,-.021,at,-.07,b-a+.02,.05,.17)
        for u in(a-.0585,b+.0585):bar(w,u,(lo+hi)/2+.02,at,.014,.123,hi-lo+.04,.05)
    def run(y,h,o,d,mt='ext',up=False,gap=True):   # a band along every wall of one floor
        for w,a,b,at in (((2,UX0,UX1,UZ),(0,UX0,UX1,-UZ),(1,-UZ,UZ,UX0),(3,-UZ,UZ,UX1)) if up else ((2,-X,2.84,ZF),(1,ZB,ZF,-X),(0,-X,X,ZB),(3,ZB,PZ,X),(2,2.84,X,PZ))):
            cut=sorted((p,q) for ww,p,q,lo,hi,z in [*wins,*doors] if ww==w and abs(z-at)<.02 and lo-.10<y<hi+.02 and p<b and q>a) if gap else [];x=a-(.03 if a in(-X,ZB,UX0,-UZ) else 0)
            for p,q in cut+[(b+(.03 if b in(X,ZF,UX1,UZ) or b==2.84 else 0),)*2]:
                if p-x>.03:bar(w,(x+p)/2,y,at,o,p-x,h,d,mt)
                x=q
    run(YS-.045,.09,.05,.16,SK);run(2.33,.14,.016,.045);run(2.90,.16,.016,.045);run(-.03,.10,.03,.09,SK)
    run(U+.69,.07,.016,.045,up=True) if 0 else None;run(U+2.18,.14,.016,.045,up=True);run(5.74,.14,.016,.045,up=True)
    for x,z in((-X,ZF),(-X,ZB),(X,ZB),(X,PZ)):sx=1 if x>0 else -1;sz=1 if z>0 else -1;B(.12,1.42,.12,(x-sx*.045,1.62,z-sz*.045))
    for x in(UX0,UX1):
        for z in(-UZ,UZ):sx=1 if x>0 else -1;sz=1 if z>0 else -1;B(.12,2.3,.12,(x-sx*.045,4.72,z-sz*.045))
    # wide eaves: a flat boarded soffit, a deep plain edge
    def soffit(x0,x1,z0,z1,ax0,ax1,az0,az1,y):
        for a,b,c,d in((x0,x1,az1,z1),(x0,x1,z0,az0),(x0,ax0,az0,az1),(ax1,x1,az0,az1)):B(b-a,.03,d-c,((a+b)/2,y,(c+d)/2),SK)
        for z in(z0,z1):B(x1-x0+.05,.20,.05,((x0+x1)/2,y+.055,z))
        for x in(x0,x1):B(.05,.20,z1-z0,(x,y+.055,(z0+z1)/2))
        for z in(z0+.45,z1-.45):B(x1-x0-.9,.025,.07,((x0+x1)/2,y-.022,z))
        for x in(x0+.45,x1-.45):B(.07,.025,z1-z0-.9,(x,y-.022,(z0+z1)/2))
    soffit(-EX,EX,EB,EF,-X,X,ZB,ZF,YE-.045);B(X-2.84,.03,ZF-PZ,((X+2.84)/2,2.62,(ZF+PZ)/2),SK);[B(.05,.03,ZF-PZ,(x,2.60,(ZF+PZ)/2)) for x in np.linspace(3.6,7.6,5)];soffit(VX0,VX1,-VZ,VZ,UX0,UX1,-UZ,UZ,VE-.045)
    B(X-2.84,.28,.30,((X+2.84)/2,2.75,ZF-.16));B(.30,.28,ZF-PZ,(X-.16,2.75,(ZF+PZ)/2))
    # brick piers with stone caps: the porch corner, the terrace ends
    def pier(x,z,w,h,y0=GY,cap=True):B(w,h-y0,w,(x,(h+y0)/2,z),'trenc');cap and B(w+.12,.09,w+.12,(x,h+.045,z),SK)
    B(.62,2.62-GY,.62,(X-.31,(2.62+GY)/2,ZF-.31),'trenc');B(.70,.09,.70,(X-.31,YS-.045,ZF-.31),SK);B(.70,.10,.70,(X-.31,2.56,ZF-.31),SK)
    def low(a,b,al,at,sg):   # the inner face and the cap of a low wall; the outer face is one of the planes
        c=(a+b)/2;p=(lambda y,o:(c,y,at-sg*o)) if al else (lambda y,o:(at-sg*o,y,c));d=lambda l,k:(l,k) if al else (k,l)
        w,q=d(b-a,.26);B(w,.61,q,p(.305,.145),'trenc');w,q=d(b-a+.10,.42);B(w,.09,q,p(.655,.14),SK)
    low(-X,2.84,True,ZT,1);low(ZF+.02,ZT-.28,False,-X,-1);low(ZF+.02,ZT-.28,False,2.84,1)
    low(2.84,4.7,True,ZG,-1);low(6.5,X,True,ZG,-1);low(ZG+.28,ZB-.02,False,2.84,-1);low(ZG+.28,ZB-.02,False,X,1)
    URN=[(0,0),(.17,0),(.17,.05),(.10,.09),(.09,.14),(.30,.24),(.37,.32),(.38,.40),(.34,.41),(.33,.36),(0,.33)]
    for x,z in((-X+.30,ZT-.30),(2.84-.30,ZT-.30),(4.7-.28,ZG+.28),(6.5+.28,ZG+.28)):pier(x,z,.66,.82);t.lathe(URN,(x,.91,z),20,mat=SK);t.lathe([(0,.345),(.32,.345),(0,.36)],(x,.91,z),12,mat='black')
    # the chimney, broad and flat, with a stone band and a stone cap
    x,z=-1.85,1.95;B(.92,2.12,2.30,(x,6.70,z),'trenc');B(1.02,.09,2.40,(x,7.36,z),SK);B(1.08,.13,2.46,(x,7.78,z),SK);[B(.30,.16,.46,(x,7.90,z+q),'black') for q in(-.65,0,.65)]
    t.steps(3.10,4.80,ZF,1,2,mat=SK);t.steps(4.75,6.45,ZG,-1,2,mat=SK)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];good=n in('living','dining','hall','study','landing','main','two','sun','passage');wet=n in('mbath','bathu','powder','laundry','kitchen')
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),'oak');x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:
                    vic.bx(m,'oak',p-x,.15,.020,pt((x+p)/2,.075,.010),ry=ry)
                x=k
            if good:
                T=2.30 if h>2.6 else 2.17   # one long board at the height of the door heads, a narrow one under the ceiling
                vic.bx(m,'oak',hi-lo,.075,.022,pt((lo+hi)/2,T+.085,.011),ry=ry);vic.bx(m,'oak',hi-lo,.05,.018,pt((lo+hi)/2,h-.025,.009),ry=ry)
        if good and n not in('passage','landing','hall'):   # flat strips across the ceiling
            m=g((r,4),'oak');X=x1-x0;Z=z1-z0;yy=y+h-.011
            for q_ in(.55,X-.55):vic.bx(m,'oak',.075,.022,Z,(x0+q_,yy,(z0+z1)/2))
            for q_ in(.55,Z-.55):vic.bx(m,'oak',X,.022,.075,((x0+x1)/2,yy-.001,z0+q_))
            if n=='living':[vic.bx(m,'oak',.05,.02,Z-1.1,(x0+X*u,yy,(z0+z1)/2)) for u in(.36,.64)]
