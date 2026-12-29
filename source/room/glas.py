"""A Glasgow house of 1904: grey rough-cast walls, blue slate, stepped gables, a round tower in the corner by the door and windows of many small panes. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi
from ext import *
OAK=(.46,.34,.22);LIN=(.42,.42,.40);TIL=(.62,.62,.60);STO=(.50,.49,.47);G=0;EXT=17;WOOD='white';U=3.2;H1,H2=2.9,2.7;GY=-.45
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-8.0,8.0;L_,R_=-2.02,2.02;C,D=-4.6,3.6;CR,DR=-7.4,5.5
PLAN=dict(H=H1,tx=.095,u0=.73,hdri='je_gray_park',style='glas',rail='walnut',ground=1,gy=GY,lot=[0,-.5,10.6,10],path=[-1.0,0,8.4],foot=[0,-1,9.4,8.2],rooms=[
 R('hall','Entrance hall',-1.9,1.9,C,D,OAK,0),R('drawing','Drawing room',A,L_,-.9,D,OAK,.6),R('dining','Dining room',R_,B_,.6,DR,OAK,-.6),R('kitchen','Kitchen',R_,B_,-3.9,.48,LIN,-.5),R('pantry','Laundry and pantry',R_,4.9,CR,-4.02,LIN,-.3),R('mech','Furnace room',5.02,B_,CR,-4.02,STO,-.4),
 R('library','Library',A,-4.2,C,-1.02,OAK,.6),R('cloak','Guest bathroom',-4.08,L_,C,-1.02,TIL,.3),
 R('landing','Upstairs hall',-1.9,1.9,C,D,OAK,pi,U,H2),R('main','Main bedroom',A,L_,-.9,D,OAK,.6,U,H2),R('mbath','Main bathroom',A,-5.2,C,-1.02,TIL,.5,U,H2),R('dress','Dressing room',-5.08,L_,C,-1.02,OAK,.4,U,H2),
 R('two','Second bedroom',R_,B_,1.0,DR,OAK,-.6,U,H2),R('closet2','Second bedroom closet',R_,4.88,-.9,.88,OAK,-.3,U,H2),R('bathu','Shared bathroom',5.0,B_,-2.78,.88,TIL,-.4,U,H2),R('three','Third bedroom',R_,B_,CR,-2.9,OAK,-.6,U,H2),R('closet3','Third bedroom closet',R_,4.88,-2.78,-1.02,OAK,-.3,U,H2),
 R('porch','Front terrace',A,.25,3.74,5.9,STO,.1,G,3.0),R('terrace','Garden terrace',A,1.7,-7.6,-4.74,STO,pi,G,3.0)],
 win=[(1,2,-7.3,-5.5,.55,2.45,1),(1,2,-4.9,-3.1,.55,2.45,1),(1,1,1.5,2.8,.75,2.3,1),(6,1,-3.6,-2.2,.75,2.3,1),(6,0,-6.9,-5.5,.75,2.3,1),(7,0,-3.5,-2.8,1.25,2.2,1),(0,2,.78,1.62,1.0,2.4,1),(0,0,.55,1.55,.9,2.3,1),
  (2,2,3.6,6.4,.65,2.4,1),(2,3,1.4,2.6,.75,2.3,1),(2,3,3.4,4.6,.75,2.3,1),(3,3,-3.3,-2.1,1.1,2.3,1),(3,3,-1.3,-.1,1.1,2.3,1),(4,1,-6.6,-5.6,1.1,2.2,1),(5,0,6.0,7.0,1.2,2.2,1),
  (9,2,-7.1,-5.7,.85,2.3,1),(9,2,-4.6,-3.2,.85,2.3,1),(9,1,1.5,2.6,.85,2.3,1),(10,1,-3.4,-2.4,1.0,2.2,1),(10,0,-7.1,-6.1,1.0,2.2,1),(11,0,-4.2,-3.0,.85,2.2,1),(8,2,-1.3,-.3,.85,2.2,1),(8,2,.78,1.62,.7,2.2,1),(8,0,-.6,.6,.85,2.2,1),
  (12,2,3.6,6.4,.75,2.3,1),(12,3,2.4,3.8,.85,2.2,1),(14,3,-1.5,-.4,1.0,2.2,1),(15,0,3.4,5.0,.85,2.2,1),(15,3,-6.2,-4.8,.85,2.2,1),(15,1,-6.6,-5.6,.85,2.2,1)],
 doors=[(0,1,.8,2.1,2.25),(0,2,2.35,3.25,2.15),(0,3,-3.7,-2.8,2.1),(0,7,-4.3,-3.5,2.1),(1,6,-7.1,-6.1,2.15),(2,3,3.2,4.1,2.1),(3,4,2.8,3.7,2.1),(3,5,6.0,6.9,2.1),
  (8,9,.9,1.8,2.1),(8,11,-3.9,-3.0,2.1),(9,11,-3.6,-2.8,2.1),(10,11,-3.0,-2.1,2.1),(8,12,2.35,3.25,2.1),(8,15,-4.3,-3.4,2.1),(12,13,2.8,3.6,2.1),(12,14,5.7,6.5,2.1),(15,16,2.8,3.6,2.1),(14,15,5.7,6.5,2.1),(0,17,-1.45,-.45,2.25),(0,18,-1.4,-.5,2.15)],
 out={17:(5,),18:(5,)},bare=[],sky=[],stairs=[dict(a=0,b=8,x0=.8,x1=1.9,z0=-2.4,z1=2.0,ax=1,s=-1,n=19,well=[.8,1.9,-2.4,1.6],flip=1,cap=2.86,sq=1)])
# the basement
import base as Bs
Bs.cellar(PLAN,[('base','Wine cellar',-1.9,8.0,-3.9,3.6,Bs.ST,-.5,'plain'),('mech','Boiler room',-8.0,-2.02,-.9,3.6,Bs.CO,.6,'plain')],[(0,1,1.2,2.1,2.05)],Bs.below(0,.8,1.9,-2.4),('mech','stor','Flower room'))
XL,XM,XR=-8.12,1.90,8.12;ZB,ZF=-4.72,3.72;ZK,ZP=-7.52,5.62;EV=6.02;SL,SR=.68,.95;TX_,TZ,TR,TH=1.25,4.35,1.15,6.55   # outer faces: left, middle, right; back and front of each part; eaves; the two roofs; the round tower
def cone():
    r=TR+.24;y0=TH-.02;y1=TH+2.75;n=14;o=[]
    for i in range(n):
        a,b=2*pi*i/n,2*pi*(i+1)/n;m=(a+b)/2;P0=np.array((TX_+r*np.cos(a),y0,TZ+r*np.sin(a)));P1=np.array((TX_+r*np.cos(b),y0,TZ+r*np.sin(b)));Ap=np.array((TX_,y1,TZ));M_=(P0+P1)/2
        if np.sin(m)<-.35 and np.cos(m)>-.5:continue   # inside the other roofs
        o.append((P0,P1,Ap,M_,(np.cos(m)*(y1-y0),np.hypot(*(M_-Ap)[[0,2]]),np.sin(m)*(y1-y0))))
    return o
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((2,XL,XM,ZF),(0,XL,XM,ZB),(1,ZB,ZF,XL),(1,ZF,ZP,XM),(1,ZK,ZB,XM),(2,XM,XR,ZP),(0,XM,XR,ZK),(3,ZK,ZP,XR)):W(w,3,a,b,GY,-.06,at);W(w,0,a,b,-.06,EV,at)
    # each roof stops at the wall plates, and only outside, where nothing stands under them, do the eaves reach further (otherwise slates poke through the ceilings upstairs)
    O=.30;cz,hw=(ZB+ZF)/2,(ZF-ZB)/2;ry=EV+hw*SL;k=np.hypot(1,SL);[(s.slope((XL,ry,cz),(1,0,0),4.92-XL,(0,-SL,q),hw*k,(0,1,q*SL)),s.slope((XL,EV,cz+q*hw),(1,0,0),XM-XL,(0,-SL,q),O*k,(0,1,q*SL))) for q in(1,-1)];s.wall(1,0,ZB,ZF,EV,ry,XL,[(0,ry-EV),(2*hw,ry-EV),(hw,0)])
    cx,hw=(XM+XR)/2,(XR-XM)/2;ry=EV+hw*SR;k=np.hypot(1,SR);[s.slope((cx,ry,ZK),(0,0,1),ZP-ZK,(q,-SR,0),hw*k,(q*SR,1,0)) for q in(1,-1)];s.slope((XR,EV,ZK),(0,0,1),ZP-ZK,(1,-SR,0),O*k,(SR,1,0));[s.slope((XM,EV,a),(0,0,1),b-a,(-1,-SR,0),O*k,(-SR,1,0)) for a,b in((ZK,ZB-O),(ZF+O,ZP))]
    for w,at in((0,ZK),(2,ZP)):s.wall(w,0,XM,XR,EV,ry,at,[(0,ry-EV),(2*hw,ry-EV),(hw,0)])
    for P0,P1,Ap,M_,n in cone():
        u=P1-P0;Lg=np.linalg.norm(u);u/=Lg;d=M_-Ap;s.slope(Ap-u*Lg/2,tuple(u),Lg,tuple(d),np.linalg.norm(d),n,[(0,np.linalg.norm(d)),(Lg,np.linalg.norm(d)),(Lg/2,0)])
    for w,a,b,at in((2,A,.25,5.9),(1,ZF,5.9,A),(3,ZF,5.9,.25),(0,A,1.7,-7.6),(1,-7.6,ZB,A),(3,-7.6,ZB,1.7)):W(w,3,a,b,GY,-.02,at)
def drum(m,mat,r0,r1,y0,y1,a0,a1,n=22,k=8):   # a piece of a round wall
    a=np.linspace(a0,a1,n+1);y=np.linspace(y0,y1,k+1);r=np.linspace(r0,r1,k+1);P=np.stack([TX_+np.outer(r,np.cos(a)),np.repeat(y[:,None],n+1,1),TZ+np.outer(r,np.sin(a))],-1).reshape(-1,3);N=np.tile(np.stack([np.cos(a),0*a,np.sin(a)],1),(k+1,1));i=np.arange((k+1)*(n+1)).reshape(k+1,-1);p,b,c,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();F=np.r_[np.c_[p,b,c],np.c_[p,c,d]];e=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=np.where(((e*N[F[:,0]]).sum(1)<0)[:,None],F[:,::-1],F);m.add(mat,P,F,np.zeros((len(P),2)),N=N)
def frus(m,mat,b0,b1,y0,y1,k=5):   # a chimney that narrows as it climbs; b0, b1 = (x0,x1,z0,z1) at the foot and at the top
    for q in range(k):
        t0,t1=q/k,(q+1)/k;f=lambda t:[u+(v-u)*t for u,v in zip(b0,b1)];p,s=f(t0),f(t1);ya,yb=y0+(y1-y0)*t0,y0+(y1-y0)*t1
        lo=[(p[0],ya,p[2]),(p[1],ya,p[2]),(p[1],ya,p[3]),(p[0],ya,p[3])];hi=[(s[0],yb,s[2]),(s[1],yb,s[2]),(s[1],yb,s[3]),(s[0],yb,s[3])]
        for i,n in enumerate(((0,0,-1),(1,0,0),(0,0,1),(-1,0,0))):
            j=(i+1)%4;V=np.array([lo[i],lo[j],hi[j],hi[i]],float);F=np.array([[0,1,2],[0,2,3]]);e=np.cross(V[1]-V[0],V[2]-V[0])@np.array(n,float);m.add(mat,V,F if e>0 else F[:,::-1],np.zeros((4,2)),N=np.tile(np.array(n,float),(4,1)))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;H_=g(EXT,'skin')
    def panes(put,W,H,big=False):   # many small panes between slender bars, with stout posts in a wide window
        m=max(1,round(W/.95));nx=max(2,round(W/m/.31));ny=max(3,round(H/.31))
        for i in range(1,m):put(-W/2+W*i/m,0,.07,H,.055)
        for j in range(m):[put(-W/2+W*(j+i/nx)/m,0,.018,H,.024) for i in range(1,nx)]
        for i in range(1,ny):put(0,-H/2+H*i/ny,W,.018 if abs(i/ny-.5)>.12 or ny<5 else .018,.024)
        put(0,H*.16,W,.045,.045) if H>1.2 else None
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;H=hi-lo;m=(lo+hi)/2;hid=w==2 and abs(at-ZF)<.2 and a>.5
        if hid:glass.append((w,a,b,lo,hi,at-.09));continue
        t.sash(glass,w,a,b,lo,hi,at);panes(lambda u,v,x,y,d:bar(w,c+u,m+v,at,-.070,x,y,d),W,H);bar(w,c,lo-.05,at,.04,W+.16,.09,.15)
        for q in(a+.006,b-.006):bar(w,q,m,at,-.045,.02,H,.09,'white')
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,-.021,at,-.07,b-a+.02,.05,.17)
        for q in(a-.09,b+.09):bar(w,q,(lo+hi)/2+.04,at,.03,.16,hi-lo+.08,.10)
        bar(w,c,hi+.12,at,.03,b-a+.34,.22,.10)
        if w==2:   # a square of little squares on each side of the front door
            for e in(-1,1):
                x=c+e*((b-a)/2+.44);bar(w,x,1.55,at,.012,.42,1.10,.03,'trenc')
                for i in range(3):
                    for j in range(8):bar(w,x-.125+.125*i,1.10+.129*j,at,.030,.075,.075,.02,'white')
    # the round tower, with three narrow lights that climb with the stair
    a0,a1=np.radians(52),np.radians(218);drum(H_,'skin',TR+.05,TR,GY-.1,TH-.10,a0,a1,24,12);drum(t.m,'ext',TR+.07,TR+.07,TH-.24,TH-.02,a0,a1);drum(t.m,'ext',TR+.10,TR+.07,GY-.1,GY+.24,a0,a1,22,1)
    for an,y,h in((90,.95,1.45),(135,2.55,1.35),(180,4.05,1.35),(90,4.05,1.35)):
        q=np.radians(an);nx,nz=np.cos(q),np.sin(q);ry=np.arctan2(nx,nz);rr=TR+.01;ux,uz=np.cos(ry),-np.sin(ry);put=lambda u,v,x,yy,d,mt='ext',o=0.:B(x,yy,d,(TX_+nx*(rr+o)+ux*u,y+h/2+v,TZ+nz*(rr+o)+uz*u),mt,ry=ry)
        put(0,0,.42,h,.03,'black',.0);[put(s*.235,0,.07,h+.10,.12,o=.01) for s in(-1,1)];put(0,-h/2-.04,.56,.08,.16,o=.02);put(0,h/2+.04,.56,.08,.13,o=.01)
        [put(-.21+.42*i/3,0,.018,h,.05,o=.0) for i in(1,2)];[put(0,-h/2+h*i/6,.42,.018,.05,o=.0) for i in range(1,6)]
    t.lathe([(0,0),(.05,0),(.07,.05),(.03,.12),(.02,.42),(.05,.50),(.02,.58),(0,.72)],(TX_,TH+2.66,TZ),12,'black')
    # stepped gables
    def steps_(n,c,hw,sl,at,ax,d=.36):
        dx=hw/n
        for e in(-1,1):
            for i in range(n):
                u=c+e*(hw-dx*(i+.5));y=EV+dx*(i+1)*sl+.16;hh=dx*sl+(.42 if i else .19);W=dx+.004   # the lowest one stays above the ceilings
                if ax=='z':B(W,hh,d,(u,y-hh/2,at),'skin');B(W+.05,.06,d+.10,(u,y+.03,at))
                else:B(d,hh,W,(at,y-hh/2,u),'skin');B(d+.10,.06,W+.05,(at,y+.03,u))
    hr=(XR-XM)/2;hl=(ZF-ZB)/2;steps_(8,(XM+XR)/2,hr+.10,SR,ZP-.16,'z');steps_(8,(XM+XR)/2,hr+.10,SR,ZK+.16,'z');steps_(10,(ZF+ZB)/2,hl+.10,SL,XL+.16,'x')
    # a stone in the front gable with three roses cut in squares
    for i in(-1,0,1):B(.30,.30,.05,((XM+XR)/2+i*.36,EV+.95,ZP+.02));B(.17,.17,.05,((XM+XR)/2+i*.36,EV+.95,ZP+.035),'trenc',rz=pi/4 if i==0 else 0)
    # gutters under the eaves
    for x0,x1,z in((XL+.36,TX_-1.2,ZF+.30),(XL+.36,XM-.2,ZB-.30)):B(x1-x0,.09,.10,((x0+x1)/2,EV-.25,z),'black')
    for z0,z1,x in((ZK+.36,ZP-.36,XR+.30),(ZF+1.4,ZP-.36,XM-.30),(ZK+.36,ZB-.3,XM-.30)):
        if z1-z0>.3:B(.10,.09,z1-z0,(x,EV-.33,(z0+z1)/2),'black')
    for x,z in((XL+.5,ZF+.06),(XR+.06,-4.0),(XM-.45,ZB-.06)):
        for y0,y1 in((GY,EV-.3),):[B(.08,(y1-y0)/6+.004,.08,(x,y0+(y1-y0)*(i+.5)/6,z),'black') for i in range(6)];B(.20,.16,.16,(x,EV-.42,z),'black')
    # chimneys: a great leaning stack on the end wall, two through the ridge
    frus(H_,'skin',(XL-.62,XL+.02,-.62,1.02),(XL-.40,XL+.02,-.40,.80),GY-.1,EV+1.0);frus(H_,'skin',(XL-.40,XL+.30,-.40,.80),(XL-.30,XL+.30,-.30,.70),EV+1.0,EV+4.35);B(.74,.10,1.14,(XL,EV+4.38,.20));B(.60,.10,1.0,(XL,EV+4.47,.20),'skin')
    for x,z,w,d in((5.01,-.65,.62,1.5),(5.01,-6.6,.62,1.1)):frus(H_,'skin',(x-w/2-.05,x+w/2+.05,z-d/2-.08,z+d/2+.08),(x-w/2,x+w/2,z-d/2,z+d/2),EV+2.0,EV+4.55,3);B(w+.14,.10,d+.14,(x,EV+4.58,z))
    for x,y,z in((XL,EV+4.5,-.10),(XL,EV+4.5,.50),(5.01,EV+4.6,-1.15),(5.01,EV+4.6,-.65),(5.01,EV+4.6,-.15),(5.01,EV+4.6,-6.85),(5.01,EV+4.6,-6.35)):t.lathe([(0,0),(.15,0),(.15,.06),(.115,.10),(.105,.42),(.135,.46),(.135,.52),(.09,.52),(.09,.40),(0,.40)],(x,y,z),12,'brickt')
    # a flat hood over the front door on two slender posts pierced with squares
    cx=-.95;B(2.7,.09,1.75,(cx,2.72,ZF+.86));B(2.78,.05,1.83,(cx,2.79,ZF+.86),'black')
    for x in(cx-1.2,cx+1.05):
        B(.17,2.68,.17,(x,1.34,5.30),'white');B(.26,.07,.26,(x,2.64,5.30),'white');B(.24,.12,.24,(x,.06,5.30),'white')
        for j in range(4):B(.075,.075,.182,(x,2.42-.15*j,5.30),'trenc');B(.182,.075,.075,(x,2.42-.15*j,5.30),'trenc')
    # low walls round the terraces, steps down
    def low(x0,x1,z0,z1,h=.52):W=max(x1-x0,.26);d=max(z1-z0,.26);B(W,h,d,((x0+x1)/2,h/2-.02,(z0+z1)/2),'skin');B(W+.09,.07,d+.09,((x0+x1)/2,h+.015,(z0+z1)/2))
    low(A+.13,-2.15,5.77,5.77);low(A+.13,A+.13,ZF,5.9);low(-2.15,-2.15,5.62,5.92,.72);low(.12,.12,5.62,5.92,.72)
    t.steps(-1.95,-.05,5.9,1,2);low(A+.13,-1.95,-7.47,-7.47);low(A+.13,A+.13,-7.6,ZB);low(-.1,1.57,-7.47,-7.47);low(1.57,1.57,-7.6,ZB);t.steps(-1.75,-.30,-7.6,-1,2)
RAIL=[(0,.0),(.020,.0),(.026,.012),(.040,.018),(.040,.034),(0,.034)]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];dark=n in('hall','landing','dining','library');plain=n in('mech','pantry','closet2','closet3','cloak','bathu','mbath');yr=2.22 if h>2.8 else 2.18
        op=[(k,a-.10,b+.10,lo,hi) for q0,k,a,b,lo,hi,_ in PLAN['win'] if q0==r]
        mt='walnut' if dark else 'white'
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);x=lo;pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),mt);bb=lambda W,H,D_,c,yy,o:vic.bx(m,mt,W,H,D_,pt(c,yy,o),ry=ry)
            ct=sorted(cuts.get((r,w),[]))
            for p,k in ct+[(hi,hi)]:
                if p-x>.02:bb(p-x,.16 if not plain else .11,.020,(x+p)/2,.08 if not plain else .055,.010)
                x=k
            if plain:continue
            hole=[(a,b_,l_,h_) for k,a,b_,l_,h_ in op if k==w]+[(a-.02,b_+.02,0,2.24) for a,b_ in ct]
            st=[(.75,1.95,0,9)] if n=='hall' and w==0 and 0 else []
            # a flat rail at the height of the door heads, right round the room
            x=lo
            for a,b_,l_,h_ in sorted(v for v in hole if v[2]<yr+.06 and v[3]>yr-.02)+[(hi,hi,0,0)]:
                if a-x>.03:bb(a-x,.085,.030,(x+a)/2,yr+.04,.015);bb(a-x,.020,.055,(x+a)/2,yr+.092,.027)
                x=max(x,b_)
            if dark or n in('main','drawing'):   # tall upright straps under it
                k=max(2,round((hi-lo)/(.66 if dark else 1.32)));run=(hi-lo)/k
                for i in range(k+1):
                    c=min(max(lo+run*i,lo+.04),hi-.04);cl=[v for v in hole if v[0]-.05<c<v[1]+.05]
                    y0_=.16;y1_=yr
                    for a,b_,l_,h_ in sorted(cl,key=lambda v:v[2]):
                        if l_>.4:
                            if min(l_-.10,y1_)>y0_+.1:bb(.075,l_-.10-y0_,.016,c,(l_-.10+y0_)/2,.008)
                        y0_=max(y0_,h_+.06)
                    if y1_-y0_>.12:bb(.075,y1_-y0_,.016,c,(y0_+y1_)/2,.008)
                    if not cl and n in('hall','library'):[vic.bx(g((r,w),'black'),'black',.034,.034,.006,pt(c,yr-.12-.075*j,.018),ry=ry) for j in range(3)]
