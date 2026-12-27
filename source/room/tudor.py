"""An English cottage in the American Tudor style of 1927: brick below, dark timbers and plaster above, steep slate roofs, a great front chimney, leaded windows and an arched oak door. Our own design."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from arches import fill
from glas import frus
OAK=(.40,.28,.18);TIL=(.60,.56,.50);STO=(.46,.44,.40);G=0;EXT=15;WOOD='darkw';U=3.0;H1,H2=2.75,2.5;GY=-.45
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-7.0,7.0,-4.0,3.4
PLAN=dict(H=H1,tx=.09,u0=.73,hdri='je_gray_park',style='tudor',rail='darkw',ground=1,gy=GY,lot=[0,-.7,10.4,10],path=[.02,0,8.6],foot=[0,-.9,8.6,7.6],rooms=[
 R('entry','Front entry',-1.30,1.34,3.52,4.90,STO,0,G,2.25),R('hall','Stair hall',-1.3,1.5,C,D,OAK,0),R('living','Living room',A,-1.42,C,D,OAK,2.6),R('dining','Dining room',1.62,B_,.90,5.26,OAK,-.5),R('kitchen','Kitchen',1.62,B_,C,.78,TIL,-.5),R('wash','Laundry and washroom',1.62,4.08,-6.6,-4.12,TIL,.4,G,2.6),R('mech','Furnace room',4.20,B_,-6.6,-4.12,STO,-.4,G,2.6),
 R('landing','Upstairs hall',-1.3,1.5,C,D,OAK,0,U,H2),R('main','Main bedroom',A,-1.42,-.6,D,OAK,.6,U,H2),R('mbath','Main bathroom',A,-4.1,C,-.72,TIL,.5,U,H2),R('dress','Dressing room',-3.98,-1.42,C,-.72,OAK,.4,U,H2),
 R('two','Bedroom under the front gable',1.62,B_,1.2,5.26,OAK,-.6,U,H2),R('closet2','Closet',1.62,3.0,-.78,1.08,OAK,-.3,U,H2),R('bathu','Shared bathroom',3.12,B_,-.78,1.08,TIL,-.4,U,H2),R('three','Back bedroom',1.62,B_,C,-.90,OAK,-.6,U,H2),
 R('porch','Front step',-1.30,1.34,5.04,6.3,STO,0,G,3.0),R('terrace','Garden terrace',A,1.34,-7.2,-4.14,STO,pi,G,3.0)],
 win=[(2,2,-6.5,-4.1,.62,2.2,4),(2,1,1.0,2.4,.62,2.2,2),(2,1,-3.3,-2.1,.62,2.2,2),(2,0,-3.3,-2.2,.75,2.2,2),(3,2,2.9,5.7,.62,2.2,5),(3,3,2.2,3.9,.62,2.2,3),(4,3,-2.9,-1.1,1.12,2.2,3),(5,0,2.4,3.3,1.25,2.15,2),(6,3,-5.9,-5.0,1.3,2.15,2),(0,1,4.0,4.5,.95,1.85,1),
  (7,0,-.75,.95,.85,2.1,3),(8,2,-6.0,-4.3,.80,2.1,3),(8,2,-1.95,-1.62,1.0,2.0,1) if 0 else (8,1,1.0,2.4,.80,2.1,2),(9,1,-2.9,-1.8,1.05,2.1,2),(9,0,-6.1,-5.1,1.05,2.1,2),(10,0,-3.2,-2.2,.95,2.1,2),(11,2,3.1,5.5,.75,2.1,4),(11,3,2.6,3.9,.80,2.1,2),(13,3,-.35,.65,1.05,2.1,2),(14,0,3.4,5.2,1.0,2.1,3),(14,3,-3.2,-1.9,.80,2.1,2)],
 doors=[(0,1,-.85,.35,2.12),(1,2,.1,1.7,2.25),(1,3,2.05,3.15,2.2),(1,4,-3.75,-2.85,2.1),(3,4,3.2,4.1,2.1),(4,5,2.2,3.05,2.1),(4,6,5.3,6.15,2.1),(2,16,-6.1,-4.4,2.2),(1,16,-1.05,-.15,2.1),(0,15,-.48,.52,2.12),
  (7,8,.9,1.75,2.1),(7,10,-3.4,-2.6,2.1),(8,10,-3.0,-2.2,2.1),(9,10,-2.8,-2.0,2.1),(7,11,2.2,3.05,2.1),(7,14,-3.7,-2.85,2.1),(11,12,1.9,2.7,2.1),(11,13,5.6,6.4,2.1),(13,14,5.6,6.4,2.1)],
 out={15:(5,),16:(5,)},bare=[],sky=[],stairs=[dict(a=1,b=7,x0=.45,x1=1.5,z0=-2.45,z1=1.75,ax=1,s=-1,n=17,well=[.45,1.5,-2.45,1.35],flip=1,sq=1,mt='darkw',wh='darkw')])
# a cellar and a games room below, their stair under the one going up
PLAN['rooms']+=[R('cellar','Cellar',-1.3,7.0,-4.0,2.4,(.45,.43,.40),-.5,-2.7,2.35),R('games','Games room',-7.0,-1.42,-4.0,3.4,(.40,.28,.18),.5,-2.7,2.35)]
PLAN['doors'].append((17,18,-.6,.4,2.05))
PLAN['stairs'].append(dict(a=17,b=1,x0=.45,x1=1.5,z0=-2.45,z1=1.2,ax=1,s=-1,n=13,well=[.45,1.5,-2.45,.65]))
XL,XR=-7.14,7.14;ZB,ZF=-4.14,3.54;X0,ZP=1.48,5.40;ZE,EX=5.04,-1.44;ZK=-6.74;EV=5.64;SL,SR=1.05,1.32;FL=2.80   # outer faces; the front wing; the entry; the lean-to behind; eaves; the two slopes; where plaster takes over from brick
CZ,HM=(ZB+ZF)/2,(ZF-ZB)/2;RY=EV+HM*SL;CX,HW=(X0+XR)/2,(XR-X0)/2;RW=EV+HW*SR;EC,EP,ES=.20,4.50,1.30
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((2,XL,EX,ZF),(1,ZB,ZF,XL),(0,XL,X0,ZB),(2,X0,XR,ZP),(1,ZE,ZP,X0),(3,ZK,ZP,XR),(2,EX,X0,ZE),(1,ZF,ZE,EX),(0,X0,XR,ZK),(1,ZK,ZB,X0)):
        W(w,3,a,b,GY,-.06,at);top=FL if at not in(ZE,EX,ZK) and not(w==1 and at==X0 and a==ZK) else 2.3 if at in(ZE,EX) else 2.72
        if w==3:W(w,0,ZB,ZP,-.06,FL,at);W(w,0,ZK,ZB,-.06,2.72,at)
        else:W(w,0,a,b,-.06,top,at)
    W(1,0,ZF,ZE,2.3,FL,X0);W(2,0,EX,X0,2.3,FL,ZF)
    for w,a,b,at in((2,XL,X0,ZF),(1,ZB,ZF,XL),(0,XL,XR,ZB),(2,X0,XR,ZP),(1,ZF,ZP,X0),(3,ZB,ZP,XR)):W(w,1,a,b,FL,EV,at)
    O=.32;k=np.hypot(1,SL)
    for q in(1,-1):s.slope((XL-.26,RY,CZ),(1,0,0),XR-XL+.52,(0,-SL,q),HM*k,(0,1,q*SL))
    s.slope((XL-.26,EV,ZB),(1,0,0),XR-XL+.52,(0,-SL,-1),O*k,(0,1,-SL));s.slope((XL-.26,EV,ZF),(1,0,0),X0-XL+.26,(0,-SL,1),O*k,(0,1,SL))
    for w,at in((1,XL),(3,XR)):s.wall(w,1,ZB,ZF,EV,RY,at,[(0,RY-EV),(2*HM,RY-EV),(HM,0)])
    k=np.hypot(1,SR);[s.slope((CX,RW,-.06),(0,0,1),ZP+.30+.06,(q,-SR,0),HW*k,(q*SR,1,0)) for q in(1,-1)];s.wall(2,1,X0,XR,EV,RW,ZP,[(0,RW-EV),(2*HW,RW-EV),(HW,0)])
    s.slope((X0,EV,ZF+.30),(0,0,1),ZP-ZF,(-1,-SR,0),O*k*.9,(-SR,1,0));s.slope((XR,EV,ZF+.05),(0,0,1),ZP-ZF+.25,(1,-SR,0),O*k*.9,(SR,1,0))
    # the entry gable: short on one side, a long sweep on the other
    k=np.hypot(1,ES);yl=EP-ES*(EC-EX);yr=EP-ES*(X0-EC);z0=ZF;L=ZE-ZF+.26
    s.slope((EC,EP,z0),(0,0,1),L,(1,-ES,0),(X0-EC)*k,(ES,1,0));s.slope((EC,EP,z0),(0,0,1),L,(-1,-ES,0),(EC-EX)*k,(-ES,1,0));s.slope((EX,yl,z0),(0,0,1),L,(-1,-.72,0),.42*np.hypot(1,.72),(-.72,1,0))
    s.wall(2,0,EX,X0,2.3,EP,ZE,[(0,EP-2.3),(X0-EX,EP-2.3),(X0-EX,EP-yr),(EC-EX,0),(0,EP-yl)])
    # the lean-to behind the kitchen
    m=(3.62-2.72)/(ZB-ZK);k=np.hypot(1,m);s.slope((X0-.16,3.62,ZB),(1,0,0),XR-X0+.42,(0,-m,-1),(ZB-ZK+.28)*k,(0,1,-m))
    for w,at in((1,X0),(3,XR)):s.wall(w,0,ZK,ZB,2.72,3.62,at,[(0,.9),(ZB-ZK,.9),(ZB-ZK,0)])
    for w,a,b,at in((2,EX,X0,6.3),(1,ZE,6.3,EX),(3,ZE,6.3,X0),(0,XL,X0,-7.2),(3,-7.2,ZK,X0),(1,-7.2,ZB,XL)):W(w,3,a,b,GY,-.02,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;H_=g(EXT,'skin');ST='stonef';rs=np.random.default_rng(27)
    def poly(m,mat,w,at,o0,o1,q):   # a flat timber of any shape against a wall, from depth o0 to o1
        s=1 if w>1 else -1;P=[];N=[];F=[];q=np.array(q,float);n=len(q);pt=lambda u,y,o:(u,y,at+s*o) if w in(0,2) else (at+s*o,y,u)
        def face(p,nn):
            k=len(P);P.extend(p);N.extend([nn]*len(p));e=np.cross(np.array(p[1])-p[0],np.array(p[2])-p[0])@np.array(nn);F.extend([[k,k+i,k+i+1] if e>0 else [k,k+i+1,k+i] for i in range(1,len(p)-1)])
        face([pt(u,y,o1) for u,y in q],(0,0,s) if w in(0,2) else (s,0,0));c=q.mean(0)
        for i in range(n):
            a,b=q[i],q[(i+1)%n];d=b-a;v=np.array([d[1],-d[0]]);v/=np.hypot(*v)+1e-9;v*=np.sign(v@((a+b)/2-c)) or 1;face([pt(*a,o0),pt(*b,o0),pt(*b,o1),pt(*a,o1)],(v[0],v[1],0) if w in(0,2) else (0,v[1],v[0]))
        m.add(mat,np.array(P,float),np.array(F),np.zeros((len(P),2)),N=np.array(N,float))
    def strut(w,at,a,b,W=.15,o=.045,bend=0.):
        a,b=np.array(a,float),np.array(b,float);k=1 if not bend else 5;T=np.linspace(0,1,k+1);d=b-a;n=np.array([-d[1],d[0]])/np.hypot(*d);p=[a+d*u+n*bend*4*u*(1-u) for u in T]
        for u,v in zip(p[:-1],p[1:]):e=v-u;e/=np.hypot(*e);f=np.array([-e[1],e[0]])*W/2;poly(t.m,'ext',w,at,-.004,o,[u-f,v-f,v+f,u+f])
    def timber(w,at,a,b,y0,y1,hs,run=.62,brace=True):   # sill, plate, a rail, posts between them and a brace in each corner; hs: windows (a,b,lo,hi)
        bar(w,(a+b)/2,y0+.11,at,.030,b-a+.02,.22,.10);bar(w,(a+b)/2,y1-.09,at,.024,b-a+.01,.18,.07);k=max(2,round((b-a-.18)/run));r=(b-a-.18)/k
        for i in range(k+1):
            c=a+.09+r*i;W=.18 if i in(0,k) else .13+rs.uniform(-.012,.016);cl=[h for h in hs if h[0]-.17<c<h[1]+.17]
            y=y0+.2
            for h in sorted(cl,key=lambda h:h[2])+[(0,0,y1-.16,9)]:
                if h[2]-.09-y>.12 or h[3]==9 and h[2]-y>.1:e=h[2]-(.09 if h[3]!=9 else 0);bar(w,c,(y+e)/2,at,.018,W,e-y+.02,.06)
                y=h[3]+.09
        for h in hs:[bar(w,q,(y0+y1)/2,at,.020,.15,y1-y0-.34,.064) for q in(h[0]-.10,h[1]+.10) if a+.1<q<b-.1]
        ym=y0+(y1-y0)*.52;x=a+.18
        for h in sorted(hs)+[(b-.18,0,0,0)]:
            if h[0]-.17-x>.25:bar(w,(x+h[0]-.12)/2,ym,at,.016,h[0]-.12-x,.13,.056)
            x=h[1]+.17
        if brace:
            for e,c in((1,a+.16),(-1,b-.16)):
                if not any(h[0]-.3<c+e*q<h[1]+.3 for h in hs for q in(.1,.8)):strut(w,at,(c,y0+.24),(c+e*.86,ym-.06),.13,.040,-e*.10);strut(w,at,(c,y1-.20),(c+e*.86,ym+.06),.13,.040,e*.10)
    def gable(w,at,c,hw,y0,ry,sl,run=.62):   # the same in the point of a gable, with a fine carved edge
        top=lambda u:ry-abs(u-c)*sl;bar(w,c,y0+.10,at,.030,2*hw-.30,.20,.10);y2=y0+(ry-y0)*.47;h2=(ry-y2)/sl;bar(w,c,y2,at,.022,2*h2-.2,.16,.07);n=int(hw/run)
        for i in range(-n,n+1):
            u=c+i*run;e=top(u)-.12
            if e-y0>.35:bar(w,u,(y0+.18+min(e,y2-.06))/2,at,.018,.13,min(e,y2-.06)-y0-.16,.06)
            if e>y2+.35:
                if i==0:bar(w,u,(y2+e)/2,at,.018,.15,e-y2-.1,.06)
        for e in(-1,1):strut(w,at,(c+e*.12,y2+.10),(c+e*h2*.52,y2+(ry-y2)*.40),.12,.040);strut(w,at,(c+e*(run*.5),y0+.22),(c+e*run*1.9,y2-.10),.13,.042,-e*.12)
        for e in(-1,1):
            a_=np.array([c+e*(hw+.30),ry-(hw+.30)*sl]);b_=np.array([c,ry]);strut(w,at,a_-(0,.16),b_-(0,.16),.26,.34);d=b_-a_;L=np.hypot(*d);k=int(L/.34);d/=L;nn=np.array([d[1],-d[0]])*e;nn*=-np.sign(nn[1]) or 1
            for i in range(1,k):q=a_-(0,.16)+d*L*(i+.0)/k+nn*.13;poly(t.m,'ext',w,at,.26,.33,[q-d*.13,q+nn*.075,q+d*.13])
        pw=.17;bar(w,c,ry-.10,at,.30,pw,.95,.10);bar(w,c,ry-.62,at,.30,.11,.16,.11)
    def lead(w,a,b,lo,hi,at,p=.088,q=.125,diamond=True):   # fine strips of lead across the glass
        s=1 if w>1 else -1;m=t.g(t.r,'black');P=[];F=[];N=[];nn=(0,0,1.) if w in(0,2) else (1.,0,0);v=at-s*.082;pt=lambda u,y:(u,y,v) if w in(0,2) else (v,y,u);ln=[]
        if diamond:
            for e in(1,-1):   # u/p + e*y/q = const
                f=lambda u,y:(u-a)/p+e*(y-lo)/q;cs=[f(u,y) for u in(a,b) for y in(lo,hi)];k0=int(np.ceil(min(cs)/2+1e-6))
                for k in range(k0,int(np.floor(max(cs)/2-1e-6))+1):
                    pts=[]
                    for u in(a,b):
                        y=lo+(2*k-(u-a)/p)*q*e
                        if lo-1e-6<=y<=hi+1e-6:pts.append((u,y))
                    for y in(lo,hi):
                        u=a+(2*k-e*(y-lo)/q)*p
                        if a+1e-6<u<b-1e-6:pts.append((u,y))
                    if len(pts)>=2:ln.append((pts[0],pts[1]))
        else:
            nx=max(2,round((b-a)/.17));ny=max(2,round((hi-lo)/.25));ln=[((a+(b-a)*i/nx,lo),(a+(b-a)*i/nx,hi)) for i in range(1,nx)]+[((a,lo+(hi-lo)*i/ny),(b,lo+(hi-lo)*i/ny)) for i in range(1,ny)]
        for u,y in ln:
            u,y=np.array(u),np.array(y);d=y-u;d=d/(np.hypot(*d)+1e-9);f=np.array([-d[1],d[0]])*.0055;c4=[pt(*(u-f)),pt(*(y-f)),pt(*(y+f)),pt(*(u+f))]
            for sg in(1,-1):
                k=len(P);P.extend(c4);n_=tuple(sg*z for z in nn);N.extend([n_]*4);e=np.cross(np.array(c4[1])-c4[0],np.array(c4[2])-c4[0])@np.array(n_);F.extend([[k,k+1,k+2],[k,k+2,k+3]] if e>0 else [[k,k+2,k+1],[k,k+3,k+2]])
        P and m.add('black',np.array(P,float),np.array(F),np.zeros((len(P),2)),N=np.array(N,float))
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;up=lo>FL;mt='ext' if up else ST;n=max(1,round(W/.56));front=w==2
        t.sash(glass,w,a,b,lo,hi,at)
        for i in range(n):
            x0,x1=a+W*i/n+.045,a+W*(i+1)/n-.045;lead(w,x0,x1,lo+.04,hi-.04,at,diamond=front or not up)
            for q in(x0-.010,x1+.010):bar(w,q,m,at,-.075,.028,hi-lo-.06,.036,'black')
        for i in range(1,n):bar(w,a+W*i/n,m,at,-.045,.075,hi-lo,.13,mt)
        if up:
            bar(w,c,lo-.05,at,.05,W+.22,.10,.16);bar(w,c,hi+.05,at,.03,W+.20,.10,.11);[bar(w,q,m,at,.02,.09,hi-lo,.10) for q in(a-.045,b+.045)]
        else:
            bar(w,c,lo-.06,at,.05,W+.30,.12,.18,ST);bar(w,c,hi+.08,at,.012,W+.30,.16,.09,ST);bar(w,c,hi+.185,at,.05,W+.36,.05,.10,ST)
            k=max(3,round((hi-lo)/.26));h=(hi-lo)/k   # stones of two lengths up the sides
            for i in range(k):[bar(w,q+e*(.07+.045*((i+(e>0))%2)),lo+h*(i+.5),at,.006,.14+.09*((i+(e>0))%2),h-.006,.07,ST) for e,q in((-1,a),(1,b))]
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,-.021,at,-.07,b-a+.02,.05,.17,ST);k=8;h=hi/k
        if abs(at-ZE)<.05:   # the arched stone doorway
            r=(b-a)/2;f=lambda u:hi-.34*(.40*abs(u-c)/r+.60*(abs(u-c)/r)**3);fill(g(EXT,ST),ST,True,at+.14,at-.10,a,b,hi+.30,f,12)
            for i in range(k):[B(.30+.13*(i%2),h-.006,.24,(q+e*(.153+.065*(i%2)),h*(i+.5),at+.02),ST) for e,q in((-1,a),(1,b))]
            B(b-a+.62,.30,.23,(c,hi+.15,at+.0),ST) if 0 else [B(.31,.30,.24,(q+e*.155,hi+.15,at+.02),ST) for e,q in((-1,a),(1,b))];B(b-a+.86,.075,.36,(c,hi+.34,at+.08),ST);[B(.09,.34,.32,(q+e*.38,hi+.19,at+.06),ST) for e,q in((-1,a),(1,b))];B(.26,.34,.05,(c,hi+.17,at+.155),ST);continue
        for i in range(k):[bar(w,q+e*(.07+.045*((i+(e>0))%2)),h*(i+.5),at,.006,.14+.09*((i+(e>0))%2),h-.006,.07,ST) for e,q in((-1,a),(1,b))]
        bar(w,c,hi+.10,at,.012,b-a+.40,.20,.09,ST);bar(w,c,hi+.225,at,.05,b-a+.46,.05,.10,ST)
    hs=lambda w,at,a,b:[(p,q,lo,hi) for ww,p,q,lo,hi,z in wins if ww==w and abs(z-at)<.2 and lo>FL and p>=a and q<=b]
    for w,at,a,b in((2,ZF,XL,X0),(1,XL,ZB,ZF),(0,ZB,XL,XR),(2,ZP,X0,XR),(3,XR,ZB,ZP),(1,X0,ZF,ZP)):timber(w,at,a,b,FL-.02,EV,hs(w,at,a,b),brace=b-a>2.5)
    gable(2,ZP,CX,HW,EV,RW,SR);gable(1,XL,CZ,HM,EV,RY,SL);gable(3,XR,CZ,HM,EV,RY,SL)
    # beam ends under the front gable, and brackets
    for x in np.linspace(X0+.35,XR-.35,8):B(.13,.15,.20,(x,FL-.10,ZP+.09))
    # corner stones on the brick
    for x,z,sx,sz in((XL,ZF,-1,1),(XL,ZB,-1,-1),(X0,ZP,-1,1),(XR,ZP,1,1),(XR,ZK,1,-1),(X0,ZK,-1,-1),(EX,ZE,-1,1)):
        y1=FL-.16 if z in(ZF,ZB,ZP) else 2.25;n=round(y1/.27);h=y1/n
        for i in range(n):a,b=(.40,.24) if i%2 else (.24,.40);B(a,h-.008,.10,(x-sx*(a/2-.022),h*(i+.5),z-sz*.028),ST);B(.10,h-.008,b-.10,(x-sx*.028,h*(i+.5),z-sz*(b/2+.028)),ST)
    # the entry gable: edge boards, a small lamp over the door
    k=np.hypot(1,ES)
    for a,b in(((EX-.40,EP-ES*(EC-EX)-.40*.72),(EX,EP-ES*(EC-EX))),((EX,EP-ES*(EC-EX)),(EC,EP)),((X0-.02,EP-ES*(X0-EC)),(EC,EP))):strut(2,ZE+.02,np.array(a)-(0,.12),np.array(b)-(0,.12),.20,.24)
    B(.05,.05,.24,(.02,2.92,ZE+.16),'black');t.lathe([(0,2.60),(.06,2.60),(.075,2.84),(.03,2.92),(0,2.92)],(.02,0,ZE+.26),6,'black');t.lathe([(0,2.63),(.055,2.63),(.062,2.80),(0,2.80)],(.02,0,ZE+.261),6,'brass')
    # the great chimney: brick with stones scattered through it, two sloping shoulders and clay pots
    a0,a1,z1=-3.60,-1.96,4.34;frus(H_,'skin',(a0,a1,ZF-.04,z1),(a0,a1,ZF-.04,z1),GY-.1,2.95,1);frus(H_,'skin',(a0,a1,ZF-.04,z1),(a0+.30,a1-.30,ZF-.04,z1-.16),2.95,3.75,3);frus(H_,'skin',(a0+.30,a1-.30,ZF-.04,z1-.16),(a0+.30,a1-.30,ZF-.04,z1-.16),3.75,10.35,3)
    for i in range(9):   # steps of stone on the shoulders
        pass
    for i in range(11):
        y=.20+.27*i*.92
        for e,q in((1,a0),(-1,a1)):w=.38 if (i+(e>0))%2 else .22;B(w,.235,w*.8,(q+e*(w/2-.022),y,z1-w*.4+.022),ST)
    for x,y,w,h in((-3.0,.9,.42,.26),(-2.45,1.55,.34,.22),(-2.9,2.35,.38,.24),(-2.6,3.4,.30,.22),(-2.95,4.3,.32,.24),(-2.55,5.1,.28,.20),(-2.9,7.6,.30,.22),(-2.6,8.7,.30,.22)):B(w,h,.06,(x,y,z1-.012 if y<2.95 else z1-.10*(y-2.95)/.5-.0 if y<3.7 else z1-.172),ST)
    cz=(ZF-.04+z1-.16)/2;dz=z1-.16-ZF+.04;cx=(a0+a1)/2;wx=a1-a0-.6
    for y,o,h in((9.55,.06,.07),(10.14,.05,.07),(10.24,.11,.07),(10.34,.17,.08)):B(wx+2*o,h,dz+2*o,(cx,y,cz),'skin' if y<10.3 else ST)
    for i,x in enumerate((cx-.34,cx,cx+.34)):t.lathe([(0,0),(.155,0),(.155,.10),(.115,.14),(.120,.62),(.155,.68),(.150,.78),(.10,.78),(.09,.55),(0,.55)] if i!=1 else [(0,0),(.155,0),(.155,.10),(.110,.14),(.150,.40),(.115,.72),(.160,.86),(.150,.94),(.10,.94),(.09,.6),(0,.6)],(x,10.37,cz),8 if i!=1 else 12,'brickt')
    frus(H_,'skin',(4.86,5.56,-2.75,-2.05),(4.86,5.56,-2.75,-2.05),EV+1.6,10.15,2);[B(.70+2*o,h,.70+2*o,(5.21,y,-2.4),'skin' if y<10.1 else ST) for y,o,h in((9.95,.05,.07),(10.05,.10,.07),(10.15,.15,.07))];t.lathe([(0,0),(.155,0),(.155,.10),(.115,.14),(.120,.62),(.155,.68),(.150,.78),(.10,.78),(.09,.55),(0,.55)],(5.21,10.18,-2.4),8,'brickt')
    # ridge tiles, gutters, downpipes
    for x0,x1,z in((XL-.26,XR+.26,CZ),):n=26;[B((x1-x0)/n-.012,.09,.24,(x0+(x1-x0)*(i+.5)/n,RY+.015,z),'black') for i in range(n)]
    n=12;[B(.24,.09,(ZP+.24)/n-.012,(CX,RW+.015,(ZP+.24)*(i+.5)/n),'black') for i in range(n)]
    for x0,x1,z in((XL-.2,a0+.28,ZF+.36),(a1-.28,X0-.3,ZF+.36),(XL-.2,XR+.2,ZB-.36)):B(x1-x0,.09,.10,((x0+x1)/2,EV-.36,z),'black')
    for x,z,y1,y0 in((XL+.45,ZF+.075,EV-.2,GY),(XR-.45,ZB-.075,EV-.2,3.6),(XL+.45,ZB-.075,EV-.2,GY)):B(.08,y1-y0,.08,(x,(y1+y0)/2,z+.05*np.sign(z)),'black');B(.22,.20,.17,(x,y1,z+.05*np.sign(z)),'black')
    # steps, a low wall round the terrace, and an oak frame for vines over half of it
    t.steps(EX+.22,X0-.10,6.3,1,2,mat=ST)
    def low(x0,x1,z0,z1,h=.50):W=max(x1-x0,.30);d=max(z1-z0,.30);B(W,h,d,((x0+x1)/2,h/2-.02,(z0+z1)/2),'skin');B(W+.08,.07,d+.08,((x0+x1)/2,h+.015,(z0+z1)/2),ST)
    low(XL+.15,-1.85,-7.05,-7.05);low(XL+.15,XL+.15,-7.2,ZB);low(-.05,X0-.15,-7.05,-7.05);low(X0-.15,X0-.15,-7.2,ZK);[low(x,x,-7.2,-6.9,.72) for x in(-1.75,-.15)];t.steps(-1.6,-.3,-7.2,-1,2,mat=ST)
    for x in(-6.75,-4.95,-3.15):
        B(.17,2.42,.17,(x,1.21,-6.72));B(.24,.10,.24,(x,.05,-6.72),ST);B(.13,.19,2.98,(x,2.50,-5.50));[strut(1 if e<0 else 3,x+(.0 if e<0 else 0),(-6.70,1.85),(-6.22,2.42),.10,.05,-.06) for e in(-1,1)]
    B(4.2,.18,.13,(-4.95,2.42,-6.72)) if 0 else None
    for z in np.linspace(-6.85,-4.45,9):B(4.35,.12,.07,(-4.95,2.655,z))
RAIL=[(0,.0),(.022,.0),(.034,.010),(.042,.024),(.036,.040),(0,.044)]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];oak=n not in('kitchen','wash','mbath','bathu');wn='darkw' if oak else 'white';ph={'hall':1.62,'dining':1.12,'entry':0,'living':0}.get(n,0)
        op=[(k,a-.06,b+.06,lo,hi) for q0,k,a,b,lo,hi,_ in PLAN['win'] if q0==r]
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),wn);x=lo;bb=lambda W,H,D_,c,yy,o:vic.bx(m,wn,W,H,D_,pt(c,yy,o),ry=ry)
            st=[] if n!='hall' or w!=3 else [(-2.45,1.75)]
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:
                    c=(x+p)/2;l=p-x;bh=.17 if oak else .13;bb(l,bh,.022,c,bh/2,.011);bb(l,.025,.032,c,bh+.010,.016)
                    if ph and l>.2:   # small square panels, as in an old English room
                        rows=round((ph-bh)/.44);rh=(ph-bh)/rows;nn=max(1,round(l/.44));hole=[(a_,b_,l_) for k_,a_,b_,l_,_ in op if k_==w and l_<ph]
                        segs=[(x,p,ph)] if not hole else []
                        u=x
                        for a_,b_,l_ in sorted(hole):segs+=[(u,a_-.06,ph),(a_-.06,b_+.06,l_-.10)];u=b_+.06
                        if hole:segs.append((u,p,ph))
                        for u0,u1,t_ in segs:
                            if u1-u0<.1:continue
                            c_=(u0+u1)/2;L_=u1-u0;bb(L_,.035,.045,c_,t_+.015,.022);nn=max(1,round(L_/.44))
                            for j in range(1,rows+1):
                                yy=bh+rh*j-.035
                                if yy<t_-.02 or j==rows and abs(t_-ph)<.01:bb(L_,.07,.020,c_,yy,.010)
                            for i in range(nn+1):bb(.07,t_-bh,.020,min(max(u0+L_*i/nn,u0+.035),u1-.035),(t_+bh)/2,.0102)
                x=k
            if not oak:bb(hi-lo,.055,.040,(lo+hi)/2,h-.028,.020)
            elif n!='living':bb(hi-lo,.10,.05,(lo+hi)/2,h-.05,.025)
        c4=g((r,4),'darkw');bm=lambda W,H,D_,x,yy,z:vic.bx(c4,'darkw',W,H,D_,(x,y+yy,z))
        if n=='living':   # two great beams and the joists that rest on them
            for z in(-1.55,.95):bm(x1-x0,.20,.24,(x0+x1)/2,h-.10,z)
            for x in np.arange(x0+.35,x1-.1,.70):[bm(.10,.10,b_-a_,x,h-.05,(a_+b_)/2) for a_,b_ in((z0,-1.67),(-1.43,.83),(1.07,z1))]
            [bm(x1-x0,.12,.07,(x0+x1)/2,h-.06,z) for z in(z0+.035,z1-.035)]
        if n=='dining':
            bm(.22,.18,z1-z0,(x0+x1)/2,h-.09,(z0+z1)/2);[bm((x1-x0)/2-.11,.10,.10,(x0+x1)/2+e*((x1-x0)/4+.055),h-.05,z) for z in np.arange(z0+.42,z1-.2,.72) for e in(-1,1)]
        if n=='main':bm(x1-x0,.16,.18,(x0+x1)/2,h-.08,(z0+z1)/2)
    # flat Tudor arches in the three open doorways of the hall
    for a_,b_,w_,(p,q_),hh in((0,1,2,(-.85,.35),2.12),(1,2,1,(.1,1.7),2.25),(1,3,3,(2.05,3.15),2.2)):
        al=w_==2;zc=3.46 if al else (-1.36 if w_==1 else 1.56);c=(p+q_)/2;r_=(q_-p)/2;f=lambda u:hh-.30*(.40*abs(u-c)/r_+.60*(abs(u-c)/r_)**3);fill(g((a_,w_),'darkw'),'darkw',al,zc+.085,zc-.085,p,q_,hh+.01,f,11)
