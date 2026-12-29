"""A Brooklyn brownstone of 1888: a high stoop with a heavy stone rail, tall parlor windows under carved hoods, a bracketed iron cornice, brick sides and a garden behind. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from vien import disc
OAK=(.40,.27,.16);TIL=(.62,.58,.52);STO=(.50,.47,.43);G=0;EXT=17;BLOCKS=True;WOOD='walnut';GL=-2.55;U=3.8;V=6.95;HG,HA,HB,HC=2.35,3.5,2.9,2.6;GY=-2.6;RY=9.72
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=HA:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,L_,R_,B_=-3.1,1.08,1.2,3.1;C,D=-6.5,6.5
FW=[(-2.6,-1.5),(-.6,.5)];TW=[*FW,(1.45,2.45)]
PLAN=dict(H=HA,tx=.09,u0=.73,hdri='lakeside',style='brown',midrail=False,ground=1,gy=GY,lot=[0,0,8,12],path=[1.95,0,13.6],foot=[0,0,3.6,6.8],rooms=[
 R('hallg','Garden hall',R_,B_,C,2.6,TIL,.2,GL,HG),R('den','Garden sitting room',A,L_,C,.5,OAK,pi,GL,HG),R('gbath','Garden bathroom',A,L_,.62,2.6,TIL,.4,GL,HG),R('mech','Furnace room and laundry',A,B_,2.72,D,STO,.3,GL,HG),
 R('hall','Stair hall',R_,B_,C,D,TIL,0),R('parlor','Front parlor',A,L_,1.9,D,OAK,.5),R('dining','Dining room',A,L_,-2.4,1.78,OAK,.5),R('kitchen','Kitchen',A,L_,C,-2.52,TIL,.4),
 R('hallu','Upstairs hall',R_,B_,C,D,OAK,0,U,HB),R('main','Main bedroom',A,L_,2.3,D,OAK,pi-.5,U,HB),R('dress','Dressing room',A,L_,.7,2.18,OAK,.3,U,HB),R('mbath','Main bathroom',A,L_,-1.6,.58,TIL,.4,U,HB),R('lib','Library',A,L_,C,-1.72,OAK,.4,U,HB),
 R('hallt','Top hall',R_,B_,C,2.6,OAK,0,V,HC),R('three','Front bedroom',A,B_,2.72,D,OAK,pi-.4,V,HC),R('tbath','Top bathroom',A,L_,.6,2.6,TIL,.4,V,HC),R('two','Back bedroom',A,L_,C,.48,OAK,.4,V,HC),
 R('porch','Stoop',1.05,2.85,6.64,7.84,STO,.1,G,3.0),R('deck','Kitchen deck',-3.24,-.12,-8.7,-6.64,OAK,pi,G,3.0),R('patio','Garden terrace',0,3.24,-9.7,-6.64,STO,pi,GL,2.4)],
 win=[(3,2,*q,.75,1.85,1) for q in FW]+[(1,0,-2.6,-1.3,.75,2.0,2),(1,1,-4.2,-3.0,.75,2.0,1),(1,1,-1.6,-.5,.75,2.0,1),(2,1,1.2,2.0,1.2,2.0,1),(0,0,1.7,2.7,.9,2.0,1)]
  +[(5,2,*q,.30,3.0,1) for q in FW]+[(4,2,1.3,2.6,2.60,3.22,2),(4,0,1.7,2.7,.9,2.7,1),(6,1,-1.9,-.9,.7,2.8,1),(6,1,.3,1.3,.7,2.8,1),(7,1,-5.6,-4.6,1.15,2.7,1),(7,0,-2.85,-1.95,1.15,2.7,1)]
  +[(9,2,*q,.45,2.4,1) for q in FW]+[(8,2,*TW[2],.45,2.4,1),(8,0,1.7,2.7,.7,2.4,1),(11,1,-.9,-.1,1.2,2.4,1),(12,0,-2.5,-1.4,.6,2.4,1),(12,0,-.6,.5,.6,2.4,1),(12,1,-4.6,-3.6,.6,2.4,1)]
  +[(14,2,*q,.45,2.05,1) for q in TW]+[(13,0,1.7,2.7,.7,2.05,1),(15,1,1.2,2.0,1.1,2.05,1),(16,0,-2.5,-1.4,.6,2.05,1),(16,0,-.6,.5,.6,2.05,1),(16,1,-3.4,-2.4,.6,2.05,1)],
 trans=[(4,6,2.92,3),(4,7,2.82,3),(8,9,2.62,3),(8,10,2.58,3),(8,11,2.58,3),(8,12,2.62,3),(13,14,2.4,3),(13,15,2.4,3),(13,16,2.4,3)],doors=[(0,1,-.7,.2,2.05),(0,2,1.0,1.85,2.05),(0,3,1.3,2.15,2.05),(1,19,.05,1.0,2.05),
  (4,5,3.2,4.3,2.5),(4,6,-1.35,-.35,2.4),(4,7,-5.9,-4.95,2.3),(5,6,-2.2,.2,2.6),(6,7,-1.5,-.55,2.3),(4,17,1.3,2.6,2.45),(7,18,-1.4,-.45,2.3),
  (8,9,4.95,5.85,2.2),(8,10,.95,1.8,2.15),(9,10,-.2,.7,2.15),(10,11,-.2,.7,2.15),(8,11,-.95,-.1,2.15),(8,12,-3.4,-2.45,2.2),(13,14,1.25,2.1,2.05),(13,15,1.45,2.3,2.05),(13,16,-1.0,-.1,2.05)],
 out={17:(5,),18:(5,),19:(5,)},bare=[],sky=[],stairs=[dict(a=0,b=4,x0=2.1,x1=3.1,z0=-4.6,z1=-1.2,ax=1,s=-1,n=13,well=[2.1,3.1,-4.6,-1.4],main=1,flip=1,cap=2.33),
  dict(a=4,b=8,x0=2.1,x1=3.1,z0=0,z1=4.9,ax=1,s=-1,n=20,well=[2.1,3.1,0,4.4],main=1,flip=1,cap=3.4),dict(a=8,b=13,x0=2.1,x1=3.1,z0=-5.3,z1=-1.1,ax=1,s=-1,n=17,well=[2.1,3.1,-5.3,-1.5],main=1,flip=1,cap=2.8)])
X=3.24;ZF=6.64;ZB=-6.64;SX=1.95;ZL=7.84;NS=13;TR=.30;RI=-GY/(NS+1);RF=10.12
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;L=ZF-ZB
    W(2,3,-X,X,GY,GY+.30,ZF);W(2,0,-X,X,GY+.30,RF,ZF);W(0,3,-X,X,GY,GY+.30,ZB);W(0,1,-X,X,GY+.30,RY,ZB)
    for w,at in((1,-X),(3,X)):W(w,3,ZB,ZF,GY,GY+.30,at);W(w,1,ZB,ZF,GY+.30,RY-.02,at);s.wall(w,1,ZB,ZF,RY-.02,RF,at,[(0,RF-RY),(L,0),(L,RF-RY+.02),(0,RF-RY+.02)])
    s.slope((-X-.05,RF,ZF-.02),(1,0,0),2*X+.10,(0,RY-RF,-L-.22),np.hypot(L+.22,RF-RY),(0,L,RY-RF))
    for w,a,b,at in((1,ZF,ZL,1.0),(3,ZF,ZL,2.9)):W(w,0,a,b,GY,-.02,at)
    for w,a,b,at in((1,-9.7,ZB,0),(3,-9.7,ZB,X),(0,0,X,-9.7)):W(w,3,a,b,GY,GL-.01,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;ST='skin';SM=g(EXT,ST)
    def console(x,y,z,h=.34,w=.12,d=.16,mat=ST,k=1):   # a scrolled bracket: a stepped S in side view
        for i in range(5):f=i/4;B(w,h/5+.004,d*(.28+.72*f**.8),(x,y-h+h*(i+.5)/5,z+d*(.28+.72*f**.8)/2),mat)
        k and B(w*.34,h*.72,.012,(x,y-h*.46,z+d*.80),mat)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;H=hi-lo
        if w==2 and 2.5<lo<2.7:   # the light over the door
            t.sash(glass,w,a,b,lo,hi,at);bar(w,c,m,at,-.074,.035,H,.03);bar(w,c,lo-.05,at,-.05,W,.10,.12);continue
        t.sash(glass,w,a,b,lo,hi,at);H>1. and bar(w,c,m,at,-.07,W,.05,.04)
        if w!=2:   # brick sides: stone sills and lintels
            bar(w,c,hi+.10,at,.012,W+.30,.20,.05,ST);bar(w,c,lo-.05,at,.03,W+.24,.10,.12,ST);continue
        z=at
        if hi<-.2:   # garden floor: plain, a bar grille
            B(W+.36,.22,.07,(c,hi+.11,z+.03),ST);B(W+.30,.10,.14,(c,lo-.05,z+.05),ST);[B(.018,H-.02,.018,(a+W*(i+.5)/9,m,z+.05),'black') for i in range(9)];[B(W+.06,.022,.03,(c,q,z+.05),'black') for q in(lo+.10,m,hi-.10)];continue
        par=lo<1;top=lo>V
        for u in(a-.10,b+.10):
            B(.20,H+.02,.07,(u,m,z+.03),ST);B(.06,H-.30,.02,(u,m,z+.072),ST)
            for y in(hi-.18,m,lo+.16):disc(SM,ST,u,y,z+.064,.052,.026,10)
        B(W+.44,.09,.16,(c,lo-.045,z+.075),ST);[B(.12,.13,.12,(u,lo-.155,z+.055),ST) for u in(a-.08,b+.08)]
        y=hi;hh=.30 if par else .24 if not top else .18;B(W+.44,hh,.09,(c,y+hh/2,z+.04),ST)
        for q in np.linspace(-.36,.36,5 if par else 3):B(.10,hh*.36,.02,(c+q*W,y+hh*.48,z+.092),ST)
        if not top:[console(u,y+hh+.05,z+.04,.30 if par else .22,.12,.17) for u in(a-.12,b+.12)]
        y+=hh;B(W+.62,.06,.24 if not top else .16,(c,y+.03,z+.10),ST);B(W+.54,.05,.20 if not top else .12,(c,y+.085,z+.085),ST)
        if par:   # a low pointed crown with a carved leaf
            for i in range(5):f=1-i/5;B((W+.50)*f,.055,.15,(c,y+.137+.052*i,z+.07),ST)
            disc(SM,ST,c,y+.25,z+.145,.085,.03,12);[B(.04,.11,.02,(c+.13*np.sin(k),y+.24+.05*np.cos(k),z+.150),ST,rz=-k) for k in(-1.3,1.3)]
    # the front door: a frame of stone, two great brackets, a hood with a crest
    z=ZF;a,b,hi=1.3,2.6,3.24;c=SX
    for u in(a-.13,b+.13):B(.26,hi+.02,.10,(u,hi/2,z+.045),ST);B(.12,hi-.9,.03,(u,hi/2+.12,z+.105),ST);B(.34,.30,.16,(u,.15,z+.07),ST);[disc(SM,ST,u,q,z+.095,.075,.03,12) for q in(.62,2.72)];console(u,hi+.30,z+.04,.52,.17,.34)
    B(b-a+.62,.30,.12,(c,hi+.15,z+.055),ST);[B(.085,.085,.03,(c+q,hi+.15,z+.12),ST) for q in np.linspace(-.42,.42,7)]
    B(b-a+.86,.08,.52,(c,hi+.34,z+.25),ST);B(b-a+.74,.06,.44,(c,hi+.41,z+.21),ST)
    for i in range(6):f=1-i/6;B((b-a+.62)*f,.062,.24,(c,hi+.47+.058*i,z+.11),ST)
    disc(SM,ST,c,hi+.58,z+.23,.12,.035,14)
    for w,a_,b_,lo,hi_,at in doors:
        c_=(a_+b_)/2;bar(w,c_,lo-.021,at,-.07,b_-a_+.02,.05,.17,ST if w==2 else 'ext')
        if w==0:bar(w,c_,hi_+.10,at,.012,b_-a_+.30,.20,.05,ST);[bar(w,u,(lo+hi_)/2,at,.012,.10,hi_-lo,.05) for u in(a_-.05,b_+.05)]
    # courses of cut blocks along the garden floor, bands at each floor
    ys=np.linspace(GY+.30,-.42,7);cut=[(p-.20,q+.20,lo-.12,hi+.24) for ww,p,q,lo,hi,zz in wins if ww==2 and hi<-.2]
    for i,(y0,y1) in enumerate(zip(ys,ys[1:])):
        e=[-X+.012];o=.52 if i%2 else 0;e+=[x for x in np.arange(-X+.70+o,.98,1.05)]+[.985]
        for p,q in zip(e,e[1:]):
            seg=[(p,q)]
            for a_,b_,lo,hi in cut:
                if lo<y1-.02 and hi>y0+.02:seg=[(u,v) for s0,s1 in seg for u,v in((s0,min(s1,a_)),(max(s0,b_),s1)) if v-u>.05]
            for u,v in seg:B(v-u-.022,y1-y0-.022,.05,((u+v)/2,(y0+y1)/2,z+.018),ST)
    B(2*X+.06,.16,.14,(0,-.30,z+.05),ST);B(2*X+.02,.09,.10,(0,-.16,z+.03),ST)
    for y in(U-.06,V-.06):
        B(2*X+.04,.10,.09,(0,y,z+.03),ST);B(2*X+.08,.035,.13,(0,y+.065,z+.05),ST)
    for s in(-1,1):   # corner blocks
        for i,y in enumerate(np.arange(.05,9.2,.42)):B(.34 if i%2 else .22,.36,.05,(s*(X-(.17 if i%2 else .11)+.012),y+.18,z+.018),ST)
    # cornice of pressed metal: panels, dentils, long brackets, a deep flat top
    B(2*X+.02,.50,.07,(0,9.62,z+.03));B(2*X+.06,.05,.12,(0,9.35,z+.05));P=[-X+.13,-2.17,-.97,.13,1.23,2.17,X-.13]
    P=np.linspace(-X+.14,X-.14,7)
    for x in P:console(x,10.02,z+.05,.74,.15,.56,'ext',0);disc(g(EXT,'ext'),'ext',x,9.66,z+.33,.055,.03,10);B(.19,.05,.66,(x,10.03,z+.34))
    for p,q in zip(P,P[1:]):
        c=(p+q)/2;w_=q-p-.30;B(w_,.26,.03,(c,9.61,z+.075));B(w_-.10,.16,.02,(c,9.61,z+.095));disc(g(EXT,'ext'),'ext',c,9.61,z+.10,.060,.03,12)
        for i in range(6):B(.07,.10,.10,(p+.13+(q-p-.26)*(i+.5)/6,9.94,z+.11))
    B(2*X+.36,.07,.84,(0,10.09,z+.40));B(2*X+.44,.08,.90,(0,10.165,z+.42));B(2*X+.52,.05,.95,(0,10.23,z+.44));B(2*X+.10,.06,.50,(0,10.28,z+.20))
    for i in range(7):f=1-i/7;B(1.5*f,.05,.20,(0,10.33+.048*i,z+.55))   # a small crest in the middle
    disc(g(EXT,'ext'),'ext',0,10.45,z+.65,.10,.03,14)
    for s in(-1,1):B(.16,.36,.16,(s*(X+.02),10.42,z+.55));t.lathe([(0,.0),(.09,.0),(.05,.05),(.10,.14),(.06,.24),(.0,.30)],(s*(X+.02),10.60,z+.55),10)
    # coping, chimneys
    for s in(-1,1):B(.16,.06,ZF-ZB,(s*X,(RY+RF)/2+.02,0),ST,rx=-np.arctan((RF-RY)/(ZF-ZB)))
    B(2*X+.16,.06,.16,(0,RY+.0,ZB),ST)
    for q in(4.2,-.3):B(.55,1.45,1.05,(-X+.28,RY+.72+.2,q),'trenc');B(.67,.10,1.17,(-X+.28,RY+1.60,q),ST);[B(.22,.24,.22,(-X+.28,RY+1.75,q+e),ST) for e in(-.27,.27)]
    B(.50,1.25,1.05,(1.08,10.15,-5.05),'trenc');B(.62,.10,1.17,(1.08,10.80,-5.05),ST);[B(.22,.24,.22,(1.08,10.95,-5.05+e),ST) for e in(-.27,.27)]
    # the roof scuttle, two feet by three inside: a wooden curb and a lid covered in tin
    yr=RY+(RF-RY)*(.75-ZB)/(ZF-ZB);B(.78,.30,1.10,(1.58,yr+.10,.75),'trenc');B(.88,.05,1.20,(1.58,yr+.265,.75),'black',rx=-np.arctan((RF-RY)/(ZF-ZB)))
    # the stoop: solid steps, stone balusters and a thick sloping rail between square posts
    x0,x1=1.0,2.9;t.steps(x0+.10,x1-.10,ZL,1,NS,mat=ST);LN=NS*TR;sl=np.arctan2(-GY,LN+TR*.0+.30)
    prof=[(0,0),(.062,0),(.062,.045),(.040,.075),(.066,.20),(.058,.29),(.034,.42),(.052,.47),(.062,.50),(.062,.55),(0,.55)]
    def post(x,z_,y0,h):
        B(.30,h,.30,(x,y0+h/2,z_),ST);B(.36,.10,.36,(x,y0+.05,z_),ST);B(.40,.09,.40,(x,y0+h+.02,z_),ST);B(.32,.07,.32,(x,y0+h+.10,z_),ST);B(.18,.05,.18,(x,y0+h+.155,z_),ST);[disc(SM,ST,x,y0+h-.26,z_+.145,.085,.03,12) for _ in(0,)];B(.18,h*.42,.02,(x,y0+h*.36,z_+.155),ST)
    for x in(x0+.02,x1-.02):
        for i in range(NS):
            y=-RI*(i+1);[t.lathe([(r*.92,v*(.60/.55)) for r,v in prof],(x,y+(-.5+e)*0,ZL+TR*(i+e)+.02),8,ST) for e in(.28,.78)]
        ya,yb=.06,GY+RI+.06;za,zb=ZL+.02,ZL+LN;y=(ya+yb)/2+.60-RI*.55;ln=np.hypot(zb-za,yb-ya);a=np.arctan2(ya-yb,zb-za);B(.24,.14,ln+.05,(x,y+.02,(za+zb)/2),ST,rx=a);B(.17,.05,ln+.05,(x,y+.115,(za+zb)/2),ST,rx=a)
        for q in np.arange(ZF+.22,ZL-.12,.17):t.lathe([(r*.92,v*(.72/.55)) for r,v in prof],(x,0,q),8,ST)
        B(.24,.12,ZL-ZF,(x,.78,(ZF+ZL)/2),ST);B(.17,.05,ZL-ZF,(x,.865,(ZF+ZL)/2),ST);post(x,ZL+.0,-.02,.92);post(x,ZL+LN+.12,GY,1.12);B(.14,.06,ZL-ZF,(x,.03,(ZF+ZL)/2),ST)
    # the gate under the stoop
    B(.05,1.75,.80,(.985,GY+.90,7.2),'black');[B(.02,1.62,.02,(.955,GY+.88,q),'brass' if 0 else 'black') for q in np.linspace(6.9,7.5,7)]
    # the iron deck behind the kitchen, and lines for the washing
    x0,x1,z0=-X,-.12,-8.7;[B(x1-x0,.16,.05,((x0+x1)/2,-.10,q),'black') for q in(z0+.03,ZB-.03)];[B(.05,.16,-z0+ZB,(q,-.10,(z0+ZB)/2),'black') for q in(x0+.03,x1-.03)]
    for x in(x0+.06,(x0+x1)/2,x1-.06):B(.09,2.45,.09,(x,GY+1.225,z0+.08),'black');B(.05,1.02,.05,(x,.51,z0+.05),'black')
    for x in(x0+.05,x1-.05):
        B(.05,1.02,.05,(x,.51,ZB-.05),'black');[B(.03,.035,ZB-z0-.06,(x,y,(z0+ZB)/2),'black') for y in(.10,.99)];[B(.014,.88,.014,(x,.55,q),'black') for q in np.arange(z0+.16,ZB-.06,.115)]
    [B(x1-x0-.06,.035,.03,((x0+x1)/2,y,z0+.05),'black') for y in(.10,.99)]
    for x in np.arange(x0+.16,x1-.08,.115):B(.014,.88,.014,(x,.55,z0+.05),'black')
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];good=n in('hall','parlor','dining','hallu','main','lib');wn='walnut' if n in('hall','parlor','dining','hallu','lib','main','den','hallg') else 'white'
        wh=n in('hall','dining')
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),wn);wt=g((r,w),'white');x=lo;bh=.24 if good else .17
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:
                    c=(x+p)/2;l=p-x;vic.bx(m,wn,l,bh,.022,pt(c,bh/2,.011),ry=ry);vic.bx(m,wn,l,.030,.034,pt(c,bh+.012,.017),ry=ry)
                    if wh and l>.25:   # paneled below the chair rail
                        vic.bx(m,wn,l,.09,.022,pt(c,.90,.011),ry=ry);vic.bx(m,wn,l,.030,.045,pt(c,.955,.022),ry=ry);nn=max(1,round(l/.55))
                        for i in range(nn+1):u=min(max(x+l*i/nn,x+.045),p-.045);vic.bx(m,wn,.09,.63,.022,pt(u,.555,.011),ry=ry)
                        for i in range(nn):
                            W=l/nn-.16
                            if W>.08:vic.bx(m,wn,W,.50,.014,pt(x+l*(i+.5)/nn,.555,.007),ry=ry)
                x=k
            if good:   # picture rail and a stepped plaster cornice
                T=h-.52;vic.bx(m,wn,hi-lo,.05,.030,pt((lo+hi)/2,T,.015),ry=ry)
                for j,(a,c_) in enumerate(((.05,.20),(.06,.14),(.07,.085),(.05,.04))):vic.bx(wt,'white',hi-lo,a,c_,pt((lo+hi)/2,h-.025-(0,.055,.12,.18)[j],c_/2),ry=ry)
                if n in('parlor','dining','hall'):[vic.bx(wt,'white',.05,.05,.03,pt(u,h-.265,.015),ry=ry) for u in np.arange(lo+.10,hi-.05,.15)]
            else:vic.bx(wt,'white',hi-lo,.06,.045,pt((lo+hi)/2,h-.03,.022),ry=ry)
        if n in('parlor','dining','main','lib'):vic.medallion(g((r,4),'white'),(x0+x1)/2,y+h,(z0+z1)/2,.62 if n=='parlor' else .50)
        if n=='hall':vic.medallion(g((r,4),'white'),1.65,y+h,5.6,.36)
        if n=='hallt':   # the way to the roof: a scuttle two feet by three, an iron ladder on the wall under it
            m=g((r,4),'white');k=g((r,1),'black');T=y+h;X0,X1,Za,Zb=1.27,1.89,.28,1.22
            for c,w_,l_ in(((X0+X1)/2,X1-X0+.14,0),):[vic.bx(m,'white',w_,.035,.07,(c,T-.0175,z),r=.006) for z in(Za-.035,Zb+.035)]
            [vic.bx(m,'white',.07,.035,Zb-Za,(x,T-.0175,(Za+Zb)/2),r=.006) for x in(X0-.035,X1+.035)]
            for i in range(4):vic.bx(m,'white',(X1-X0)/4-.004,.016,Zb-Za,(X0+(X1-X0)*(i+.5)/4,T-.008,(Za+Zb)/2),r=.003)
            [vic.bx(m,'white',X1-X0,.018,.08,((X0+X1)/2,T-.024,z),r=.004) for z in(Za+.14,Zb-.14)];kb=g((r,4),'black');vic.bx(kb,'black',.10,.012,.016,((X0+X1)/2,T-.045,Zb-.14),r=.004);[vic.bx(kb,'black',.012,.024,.012,((X0+X1)/2+e,T-.036,Zb-.14)) for e in(-.045,.045)]
            for z in(.54,.96):vic.bx(k,'black',.012,h-.05,.042,(1.2+.15,y+(h-.05)/2,z),r=.003,seg=2.);[vic.bx(k,'black',.15,.030,.012,(1.2+.075,y+q,z)) for q in(.45,1.45,2.35)]
            for i in range(8):vic.bx(k,'black',.020,.020,.42,(1.2+.15,y+.28+.29*i,.75),r=.008)
