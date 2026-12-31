"""The Mediterranean villa: stucco and clay tile around a courtyard, a loggia with arches, a roof terrace and a wine cellar"""
import numpy as np,make as K,vic
from math import pi
from ext import *
TER=(.45,.26,.17);OAK=(.38,.27,.18);STN=(.60,.55,.47);TIL=(.70,.66,.60);G=0;U=3.45;C=-2.7;EXT=7;WOOD='white'
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=3.1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
PLAN=dict(H=3.1,tx=.1,u0=.73,hdri='je_gray_park',style='villa',ground=1,gy=-.45,lot=[0,0,7.5,6.5],path=[.6,.9,6.7],foot=[0,.6,6.8,6.2],rooms=[
 R('great','Great room',-6.5,-.9,-5,2.2,TER,.5),R('foyer','Entry hall',-.78,2.0,-5,2.2,TER,pi),R('kitchen','Kitchen',2.12,6.5,-5,-1.2,TER,-.5),R('dining','Dining room',2.12,6.5,-1.08,2.2,TER,-.6),R('study','Study',-6.5,-2.9,2.32,6.2,OAK,2.6),R('powder','Guest bathroom',4.1,6.5,2.32,5,TIL,-.5),
 R('laundry','Pantry and laundry',4.1,6.5,5.12,7.2,TIL,-2.6),R('court','Courtyard',-2.76,3.96,2.34,6.6,STN,.3,G,3.0),R('loggia','Loggia',-6.64,6.64,-8.7,-5.14,TER,pi-.35,G,3.0),
 R('gallery','Upstairs hall',-.78,2.0,-5,2.2,OAK,0.,U,2.8),R('suite','Main bedroom',-6.5,-.9,-2.6,2.2,OAK,.5,U,2.8),R('dress','Dressing room',-6.5,-3.9,-5,-2.72,OAK,.4,U,2.8),R('sbath','Main bathroom',-3.78,-.9,-5,-2.72,TIL,.4,U,2.8),
 R('two','Bedroom two',2.12,6.5,-1.08,2.2,OAK,-.6,U,2.8),R('ubath','Upstairs bathroom',2.12,4.4,-5,-1.2,TIL,-.4,U,2.8),R('closet','Closet',4.52,6.5,-5,-1.2,OAK,-.4,U,2.8),R('roof','Roof terrace',-6.64,-2.76,2.34,6.34,TER,2.7,U,2.8),
 R('cellar','Wine cellar',-.78,6.5,-4.2,2.2,STN,-.6,C,2.35),R('mech','Mechanical room',-4.6,-.9,-4.2,-.6,(.45,.44,.42),.6,C,2.35),
 R('balc','Balcony',-.55,1.85,2.34,3.44,TER,.2,U,2.8)],
 # 0 great 1 foyer 2 kitchen 3 dining 4 study 5 powder 6 laundry 7 court 8 loggia 9 gallery 10 suite 11 dress 12 sbath 13 two 14 ubath 15 closet 16 roof 17 cellar 18 mech
 win=[(0,1,-3.9,-2.7,.6,2.5,2),(0,1,-1.2,0,.6,2.5,2),(0,0,-5.9,-4.7,.6,2.5,2),(0,2,-2.6,-1.7,.6,2.5,1),(2,3,-3.8,-2.4,1.12,2.5,2),(2,0,3.6,5.2,1.12,2.5,2),(3,3,-.2,1.2,.6,2.5,2),(3,2,2.5,3.5,.6,2.5,1),(4,2,-5.3,-4.1,.6,2.5,2),(4,1,3.6,4.8,.6,2.5,2),(5,3,3.3,4.1,1.3,2.4,1),(6,3,5.7,6.6,1.2,2.4,1),
  (9,0,.1,1.1,.6,2.3,1),(10,1,-1.6,-.4,.5,2.3,2),(10,1,.6,1.8,.5,2.3,2),(11,1,-4.3,-3.4,1.1,2.3,1),(12,0,-2.9,-1.8,1.1,2.3,1),(13,3,-.4,.9,.5,2.3,2),(13,2,3.5,4.9,.5,2.3,2),(14,0,2.8,3.7,1.1,2.3,1),(15,0,5.0,5.9,1.1,2.3,1)],
 doors=[(0,1,.9,2.0,2.5),(1,3,-.3,1.4,2.5),(1,2,-4.75,-3.7,2.4),(2,3,3.9,5.0,2.4),(0,4,-5.4,-4.5,2.3),(3,5,4.9,5.75,2.2),(5,6,4.9,5.7,2.2),(1,7,.15,1.15,2.4),(4,7,3.2,4.1,2.3),
  (0,8,-3.6,-1.9,2.5),(1,8,.2,1.1,2.4),(9,10,1.2,2.1,2.2),(10,11,-5.5,-4.6,2.2),(10,12,-2.9,-2.0,2.2),(9,13,1.2,2.1,2.2),(9,14,-4.4,-3.5,2.2),(13,15,5.0,5.8,2.2),(10,16,-5.3,-4.2,2.3),(17,18,-4.15,-3.35,2.05),(9,19,.2,1.1,2.3)],
 out={7:(0,1,3,5),8:(2,4,5),16:(0,5),19:(5,)},bare=[(7,0,-2.9,-2.76),(7,3,5.14,5.0) if 0 else (7,0,3.96,4.0),(16,0,-2.78,-2.7)],sky=[],
 stairs=[dict(a=1,b=9,x0=-.78,x1=.12,z0=-3.3,z1=1.5,ax=1,s=-1,n=17,well=[-.78,.12,-3.3,.1],iron=1),dict(a=17,b=1,x0=-.78,x1=.12,z0=-3.3,z1=.5,ax=1,s=-1,n=13,well=[-.78,.12,-3.3,-.1])])
X0,X1,Z0,Z1=-6.64,6.64,-5.14,2.34;EV=6.42;GY=-.45
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT)
    for w,a,b,at in((0,X0,X1,Z0),(1,Z0,Z1,X0),(2,X0,X1,Z1),(3,Z0,Z1,X1)):
        if w==2:
            s.wall(2,0,-2.76,3.96,3.0,EV,Z1);s.wall(2,0,X0,-2.76,U+2.8,EV,Z1);s.wall(2,0,3.96,X1,2.9,EV,Z1);s.wall(2,0,-2.76,3.96,GY,0,Z1)
        elif w==0:s.wall(0,3,a,b,GY,-.10,at);s.wall(0,0,a,b,3.0,EV,at)
        else:s.wall(w,3,a,b,GY,.35,at);s.wall(w,0,a,b,.35,EV,at)
    # study wing under the terrace, bathroom wing with its own roof
    s.wall(1,3,Z1,6.34,GY,.35,X0);s.wall(1,0,Z1,6.34,.35,U,X0);s.wall(2,3,X0,-2.76,GY,.35,6.34);s.wall(2,0,X0,-2.76,.35,U,6.34);s.wall(3,0,Z1,6.34,3.0,U,-2.76);s.wall(3,0,6.6,6.61,GY,3.0,-2.76)
    s.wall(3,3,Z1,7.34,GY,.35,X1);s.wall(3,0,Z1,7.34,.35,3.25,X1);s.wall(2,3,3.96,X1,GY,.35,7.34);s.wall(2,0,3.96,X1,.35,3.25,7.34);s.wall(1,0,Z1,6.6,3.0,3.25,3.96);s.wall(1,0,6.6,7.34,GY,3.25,3.96)
    s.hip(X0-.55,X1+.55,Z0-.55,Z1+.55,EV-.04,.34);s.gable_z(3.96,X1,Z1+.45,7.34,3.25,.34,.45,.45,walls=(2,),mat=0)
    y0,y1,z=4.0,3.22,-9.15;d=np.hypot(Z0-z,y0-y1);s.slope((X0-.3,y0,Z0),(1,0,0),X1-X0+.6,(0,y1-y0,z-Z0),d,(0,Z0-z,-(y0-y1)))
def arcade(t,a,b,z,y0,y1,n,th=.34,pier=.36,q=1):   # a wall of round arches on columns, running along x
    P=[];F=[];N=[]
    def quad(p,n_):
        k=len(P);P.extend(p);N.extend([n_]*4);v=np.cross(np.array(p[1])-p[0],np.array(p[2])-p[0]);F.extend([[k,k+1,k+2],[k,k+2,k+3]] if v@np.array(n_)>0 else [[k,k+2,k+1],[k,k+3,k+2]])
    W=(b-a)/n;r=(W-pier)/2;sp=y1-r-.28;z0,z1=z-th/2,z+th/2
    for i in range(n):
        c=a+W*(i+.5);A=np.linspace(pi,0,15);xs=c+r*np.cos(A);ys=sp+r*np.sin(A)
        for zz,nn in((z0,(0,0,-1.)),(z1,(0,0,1.))):
            for j in range(14):quad([(xs[j],ys[j],zz),(xs[j+1],ys[j+1],zz),(xs[j+1],y1,zz),(xs[j],y1,zz)],nn)
            for e in(-1,1):quad([(c+e*r,sp,zz),(c+e*W/2,sp,zz),(c+e*W/2,y1,zz),(c+e*r,y1,zz)],nn)
        for j in range(14):m=(A[j]+A[j+1])/2;quad([(xs[j],ys[j],z0),(xs[j+1],ys[j+1],z0),(xs[j+1],ys[j+1],z1),(xs[j],ys[j],z1)],(-np.cos(m),-np.sin(m),0.))
    for i in range(n+1):
        x=a+W*i/n
        x=a+W*i
        if i in(0,n):quad([(x,sp,z0),(x,sp,z1),(x,y1,z1),(x,y1,z0)],(-1.,0,0) if i==0 else (1.,0,0))
        t.lathe([(0,0),(.20,0),(.20,.08),(.15,.12),(.16,.15),(.13,.20),(.125,sp-y0-.30),(.115,sp-y0-.24),(.14,sp-y0-.20),(.13,sp-y0-.16),(.19,sp-y0-.06),(.19,sp-y0-.05)],(x,y0,z),16);t.B(pier if 0<i<n else pier,.06,th+.04,(x,sp-.02,z))
    t.m.add('ext',np.array(P,float),np.array(F),np.zeros((len(P),2)),N=np.array(N,float))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    for w,a,b,lo,hi,at in wins:
        W=b-a;c=(a+b)/2;up=lo>3;t.sash(glass,w,a,b,lo,hi,at)
        for q in(a-.05,b+.05):bar(w,q,(lo+hi)/2,at,.012,.10,hi-lo+.10,.03)
        bar(w,c,hi+.05,at,.014,W+.2,.10,.034);bar(w,c,lo-.04,at,.05,W+.30,.07,.13)
        bar(w,c,(lo+hi)/2,at,-.07,.058,hi-lo,.04) if W>.95 else None
        for k in(1,2):bar(w,c,lo+(hi-lo)*k/3,at,-.07,W,.022,.025)
        if up and w in(1,3) or w==1 and not up:   # shutters
            for e in(-1,1):
                x=c+e*(W/2+.12+W/4);sw=W/2;bar(w,x,(lo+hi)/2,at,.02,sw,hi-lo+.04,.03,mat='walnut')
                for y in np.arange(lo+.08,hi-.04,.09):bar(w,x,y,at,.042,sw-.12,.055,.014,mat='walnut')
    # the balcony over the courtyard: a tiled slab on carved brackets, iron bars round it
    bx0,bx1,bz=-.55,1.85,3.50;yb=U-.012;B(bx1-bx0+.10,.12,bz-Z1+.02,((bx0+bx1)/2,yb-.06,(bz+Z1)/2));B(bx1-bx0+.18,.05,bz-Z1+.06,((bx0+bx1)/2,yb-.045,(bz+Z1)/2+.02))
    for x in(bx0+.12,(bx0+bx1)/2,bx1-.12):
        for k in range(4):B(.12,.085,.92-.20*k,(x,yb-.16-.08*k,Z1+(.92-.20*k)/2),'walnut')
    for y,h in((.93,.035),(.10,.022)):
        B(bx1-bx0,h,.035,((bx0+bx1)/2,U+y,bz-.05),'black');[B(.035,h,bz-Z1-.05,(x,U+y,(bz-.05+Z1)/2),'black') for x in(bx0,bx1)]
    n=22
    for i in range(n+1):x=bx0+(bx1-bx0)*i/n;B(.034 if i in(0,n) else .016,.93,.034 if i in(0,n) else .016,(x,U+.465,bz-.05),'black');i%2 and [B(.055,.055,.02,(x,U+.52,bz-.05),'black',rz=pi/4)]
    for x in(bx0,bx1):[B(.016,.93,.016,(x,U+.465,z),'black') for z in np.linspace(Z1+.06,bz-.16,9)]
    # eaves: a soffit, a cornice and rafter ends
    B(X1-X0+1.02,.04,Z1-Z0+1.02,(0,EV-.06,(Z0+Z1)/2))
    for w,a,b,at in((0,X0,X1,Z0),(1,Z0,Z1,X0),(2,X0,X1,Z1),(3,Z0,Z1,X1)):
        bar(w,(a+b)/2,EV-.17,at,.04,b-a+.1,.16,.09)
        for x in np.arange(a+.15,b,.5):bar(w,x,EV-.13,at,.28,.10,.12,.44,mat='walnut')
        if w!=2:bar(w,(a+b)/2,3.30,at,.02,b-a+.05,.10,.05) if w else None
    B(.05,.05,.05,(0,EV+1,0))
    cx=(3.96+X1)/2;hw=(X1-3.96)/2;t.rake(cx,hw+.45,3.25+hw*.34,.34,7.34+.42,.12);[B(.45,.05,5.2,(x,3.13,5.0)) for x in(X1+.22,3.74)]
    # terrace over the study: balustrade
    def balus(a,b,al,at,y0=U):
        p=(lambda u,y:(u,y,at)) if al else (lambda u,y:(at,y,u));r=0 if al else pi/2;c=(a+b)/2;L=b-a;B(L,.10,.22,p(c,y0+.92),ry=r);B(L,.10,.20,p(c,y0+.05),ry=r);n=int(L/.24)
        for i in range(n):t.lathe([(.05,0),(.05,.05),(.035,.09),(.075,.26),(.06,.40),(.032,.58),(.045,.68),(.05,.77)],p(a+(i+.5)*L/n,y0+.10),10)
        for u in(a,b):B(.26,1.02,.26,p(u,y0+.51));B(.32,.07,.32,p(u,y0+1.05))
    balus(X0+.13,-2.89,True,6.21);balus(Z1+.15,6.21,False,X0+.13);balus(Z1+.15,6.21,False,-2.89);B(3.96,.14,4.1,(-4.7,U-.09,4.34));B(4.06,.10,.08,(-4.7,3.22,6.36))
    # loggia: arches along the back, a beam at each end
    arcade(t,X0+.17,X1-.17,-8.53,0,3.0,5);t.steps(-1.2,1.2,-8.7,-1,2)
    for x in(X0+.17,X1-.17):B(.30,.40,3.3,(x,2.82,-6.85))
    B(X1-X0+.5,.12,.10,(0,3.10,-9.02));B(X1-X0+.1,.50,.05,(0,-.255,-8.72));[B(.05,.50,3.6,(x,-.255,-6.92)) for x in(X0-.02,X1+.02)]
    for x in np.arange(X0+.3,X1,.6):B(.10,.12,3.5,(x,2.93,-6.9),'walnut')
    P=np.array([(X0-.28,3.22,-9.12),(X0-.28,3.22,Z0),(X0-.28,3.98,Z0),(X1+.28,3.22,-9.12),(X1+.28,3.22,Z0),(X1+.28,3.98,Z0)]);t.m.add('ext',P,np.array([[0,1,2],[3,5,4]]),np.zeros((6,2)),N=np.array([[-1.,0,0]]*3+[[1.,0,0]]*3))
    # courtyard: a wall with an arched gate, and a tiled fountain
    for a,b in((-2.76,-.45),(1.65,3.96)):B(b-a,1.35,.24,((a+b)/2,.45,6.62));B(b-a+.04,.08,.34,((a+b)/2,1.16,6.62))
    for x in(-.55,1.75):B(.42,2.95,.42,(x,1.0,6.62));B(.5,.08,.5,(x,2.5,6.62));t.lathe([(0,0),(.06,0),(.07,.03),(.03,.07),(.10,.16),(.11,.24),(.07,.33),(.02,.40),(0,.42)],(x,2.54,6.62),14)
    A=np.linspace(pi,0,13)
    for q0,q1 in zip(A[:-1],A[1:]):m=(q0+q1)/2;B(.30,.05,.05,(.6+.94*np.cos(m),2.05+.75*np.sin(m),6.62),'black',rz=m+pi/2)
    t.lathe([(0,.05),(.95,.05),(.98,.0),(1.05,0),(1.05,.42),(1.10,.46),(1.10,.52),(.92,.52),(.92,.30),(0,.30)],(-1.55,0,4.5) if 0 else (2.75,0,5.2),28)
    t.lathe([(.18,.3),(.14,.42),(.09,.55),(.08,.95),(.14,1.02),(.42,1.12),(.50,1.20),(.48,1.22),(.10,1.12),(.05,1.2),(.045,1.45),(.10,1.50),(.22,1.55),(.23,1.58),(.05,1.55),(.03,1.72),(0,1.76)],(2.75,0,5.2),20)
    [t.lathe([(0,y_),(r_,y_)][::-1],(2.75,0,5.2),24,'gloss#5fa9b0') for y_,r_ in((.44,.92),(1.185,.43),(1.566,.215))]   # the water in its three bowls
    from drain import grate,slot
    slot(B,2.75,.485,4.285,0,.18);slot(B,2.75,.485,6.115,pi,.18);grate(t,B,2.75,0,3.80,.11)
    t.steps(-.34,1.54,6.7,1,2)
    # chimney with a little tiled cap
    B(.8,2.9,.8,(-4.2,7.85,-1.2));B(.95,.10,.95,(-4.2,9.3,-1.2));[B(.12,.34,.12,(-4.2+a*.36,9.5,-1.2+b*.36)) for a in(-1,1) for b in(-1,1)];B(1.0,.08,1.0,(-4.2,9.7,-1.2))
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0] in('cellar','mech'):continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r]
        for w in range(4):
            al=w in(0,2);lo,hi=(x0,x1) if al else (z0,z1);x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.12,.016,(x+p)/2,.06,.008)
                x=k
            if r in(5,6,12,14):put(r,w,hi-lo,.08,.05,(lo+hi)/2,h-.04,.025)
    for r,nx in((0,9),(3,7),(10,9)):   # dark beams, the long way short
        x0,x1,z0,z1=RMS[r][2:6];y=Y0[r]+HH[r];m=g((r,4),'walnut')
        for i in range(nx):vic.bx(m,'walnut',.14,.17,z1-z0,(x0+(x1-x0)*(i+.5)/nx,y-.085,(z0+z1)/2))
    m=g((0,4),'walnut');vic.bx(m,'walnut',5.6,.24,.24,(-3.7,2.86,-1.4))
