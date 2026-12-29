"""A Paris apartment house of 1868: a cut-stone front, a long iron balcony on the main floor, a steep slate roof with round-topped dormers and rows of clay chimney pots, a paved court behind. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from vien import disc
OAK=(.46,.33,.20);TIL=(.62,.60,.56);STO=(.55,.53,.49);G=0;EXT=17;BLOCKS=True;WOOD='white';U=3.7;V=7.2;H0,H1,H2=3.3,3.1,2.55;GY=-.45
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H0:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,L_,M0,M1,R_,B_=-5.4,-1.82,-1.7,1.7,1.82,5.4;C,D,Zs=-6.2,5.4,.12
W1,W2=(-4.9,-3.9),(-3.1,-2.1);W3,W4=(2.1,3.1),(3.9,4.9);DR=[(-4.85,-3.95),(-3.05,-2.15),(-.45,.45),(2.15,3.05),(3.95,4.85)]
PLAN=dict(H=H0,tx=.09,u0=.73,hdri='lakeside',style='paris',midrail=False,ground=1,gy=GY,lot=[0,-.3,11.2,11.8],path=[0,0,9.6],foot=[0,-.35,5.7,6.1],rooms=[
 R('hall','Entrance hall',M0,M1,Zs,D,TIL,.3),R('stair','Stair hall',M0,M1,C,0,TIL,-.4),R('lodge','Caretaker’s apartment',A,L_,-2.4,D,OAK,.5),R('mech','Boiler room',A,L_,C,-2.52,STO,.3),
 R('fleur','Flower workroom',R_,B_,-1.0,D,TIL,-.5),R('wash','Laundry and bathroom',R_,B_,C,-1.12,TIL,-.4),
 R('land','Landing',M0,M1,C,0,OAK,-.4,U,H1),R('salon','Grand salon',A,M1,Zs,D,OAK,.5,U,H1),R('dining','Dining room',R_,B_,Zs,D,OAK,-.5,U,H1),R('kitchen','Kitchen',R_,B_,C,0,TIL,-.5,U,H1),
 R('main','Main bedroom',A,L_,-4.0,0,OAK,.5,U,H1),R('bathu','Main bathroom',A,L_,C,-4.12,TIL,.4,U,H1),
 R('hallt','Attic landing',M0,M1,C,0,OAK,-.4,V,H2),R('studio','Attic studio',A,M1,Zs,D,OAK,.5,V,H2),R('two','Attic bedroom',R_,B_,Zs,D,OAK,-.5,V,H2),R('box','Box room and closets',A,L_,C,0,OAK,.4,V,H2),R('tbath','Attic bathroom',R_,B_,C+2.6,0,TIL,-.4,V,H2),
 R('porch','Front steps',-1.15,1.15,5.54,6.30,STO,.2,G,3.0),R('balc','Balcony',A,B_,5.54,6.28,STO,.3,V,3.0),R('court','Back court',-5.0,1.4,-9.2,-6.34,STO,pi-.3,G,2.8)],
 win=[(2,2,*W1,.75,2.75,1),(2,2,*W2,.75,2.75,1),(2,1,-1.2,-.1,.9,2.6,1),(3,1,-4.8,-3.9,1.6,2.6,1),(4,2,*W3,.75,2.75,1),(4,2,*W4,.75,2.75,1),(4,3,.4,1.5,.9,2.6,1),(5,3,-4.4,-3.4,1.2,2.6,1),(5,0,3.2,4.1,1.4,2.6,1),
  (7,2,*W1,.14,2.60,1),(7,2,*W2,.14,2.60,1),(8,2,*W3,.14,2.60,1),(8,2,*W4,.14,2.60,1),(7,2,-.55,.55,.14,2.60,1),(7,1,2.2,3.3,.70,2.60,1),(8,3,2.2,3.3,.70,2.60,1),(6,0,-1.2,-.1,.70,2.60,1),(9,0,2.4,3.4,1.15,2.5,1),(9,0,4.0,5.0,1.15,2.5,1),(9,3,-2.4,-1.4,1.15,2.5,1),(10,1,-2.6,-1.5,.70,2.60,1),(11,0,-4.2,-3.2,1.2,2.5,1),
  (13,2,*DR[0],.45,2.00,1),(13,2,*DR[1],.45,2.00,1),(14,2,*DR[3],.45,2.00,1),(14,2,*DR[4],.45,2.00,1),(12,0,-1.05,-.15,.45,2.00,1),(15,0,-4.05,-3.15,.45,2.00,1),(13,1,2.3,3.2,.6,2.0,1),(14,3,2.3,3.2,.6,2.0,1),(16,3,-2.2,-1.4,1.1,2.0,1)],
 doors=[(0,1,-1.2,.40,2.55),(0,2,2.2,3.1,2.1),(0,4,2.2,3.1,2.1),(1,3,-4.3,-3.45,2.1),(4,5,3.2,4.1,2.1),(1,19,-1.45,-.55,2.3),(0,17,-.80,.80,2.75),
  (6,7,-1.3,-.2,2.35),(6,10,-1.5,-.6,2.15),(7,8,1.9,3.5,2.45),(8,9,3.2,4.1,2.15),(10,11,-3.0,-2.15,2.1),(12,13,-1.35,-.45,2.05),(12,15,-3.0,-2.15,2.05),(13,14,1.2,2.05,2.05),(13,18,*DR[2],2.05),(14,16,3.2,4.05,2.05)],
 out={17:(5,),18:(5,),19:(5,)},bare=[],sky=[],stairs=[dict(a=1,b=6,x0=.70,x1=1.70,z0=-5.2,z1=-.9,ax=1,s=-1,n=20,well=[.70,1.70,-5.2,-1.3],main=1,flip=1,iron=1,cap=3.26),dict(a=6,b=12,x0=.70,x1=1.70,z0=-5.2,z1=-.9,ax=1,s=-1,n=19,well=[.70,1.70,-5.2,-1.3],main=1,flip=1,iron=1,cap=3.06)])
# the basement
import base as Bs
Bs.cellar(PLAN,[('base','Wine cellar',-1.7,5.4,-6.2,1.2,Bs.ST,-.4,'plain'),('mech','Boiler room',-5.4,-1.82,-6.2,-1.4,Bs.CO,.6,'plain')],[(0,1,-3.0,-2.1,2.05)],Bs.below(1,.7,1.7,-5.2,frame='black'),('mech','stor','Bicycle room'))
X=5.54;ZF=5.54;ZB=-6.34;EV=7.16;BR=9.98;RG=11.0;OV=.50;TP=.16;OF=.10;TF=-.10;ZR=(ZF+ZB)/2;NS=2
def dorm(wins):return {w:[(a-.20,b+.20,hi+.20) for ww,a,b,lo,hi,at in wins if ww==w and lo>V-.05] for w in(0,2)}
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((2,-X,X,ZF),(0,-X,X,ZB),(1,ZB,ZF,-X),(3,ZB,ZF,X)):W(w,3,a,b,GY,-.02,at);W(w,0,a,b,-.02,EV,at)
    # the party walls stand a little above the roof they close off
    zs=[ZB-OV,ZB-TP,ZR,ZF+TF,ZF+OF];ys=[EV,BR,RG,BR,EV];T=RG+.14
    for w,at in((1,-X),(3,X)):W(w,0,zs[0],zs[-1],EV,T,at,[(z-zs[0],T-y-(.14 if 0<i<4 else 0)) for i,(z,y) in enumerate(zip(zs,ys))])
    DM=dorm(s.h)
    for w,q,zz,Ov,Tp in((2,1,ZF,OF,TF),(0,-1,ZB,OV,TP)):   # steep slate front and back, open where the dormers stand; the front one stands back behind the balcony
        top=(BR,zz+q*Tp);bot=(EV+.06,zz+q*Ov);dn=(0,bot[0]-top[0],bot[1]-top[1]);d=np.hypot(dn[1],dn[2]);n=(0,Ov-Tp,q*(BR-EV-.06));x=-X
        for a,b,h in sorted(DM[w])+[(X,X,0)]:
            if a-x>.01:s.slope((x,*top),(1,0,0),a-x,dn,d,n)
            if b>a:s.slope((a,*top),(1,0,0),b-a,dn,d*(BR-h)/(BR-EV-.06),n)
            x=b
        s.slope((-X,RG,ZR),(1,0,0),2*X,(0,BR-RG,zz+q*Tp-ZR),np.hypot(RG-BR,zz+q*Tp-ZR),(0,abs(zz+q*Tp-ZR),q*(RG-BR)))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;ST='skin';SM=g(EXT,ST);BK=g(EXT,'black')
    def console(x,y,z,h=.34,w=.12,d=.16):
        for i in range(5):f=i/4;B(w,h/5+.004,d*(.28+.72*f**.8),(x,y-h+h*(i+.5)/5,z+d*(.28+.72*f**.8)/2),ST)
        B(w*.34,h*.72,.012,(x,y-h*.46,z+d*.80),ST)
    def arch(c,W,y,z,h=.17,n=9,k=1):   # wedge stones over an opening, with a carved keystone
        for i in range(n):u=(i+.5)/n-.5;B(W/n-.012,h,.05,(c+u*W,y+h/2+.012,z+.02),ST)
        k and [B(.17,h+.10,.10,(c,y+h/2+.03,z+.05),ST),disc(SM,ST,c,y+h/2+.05,z+.10,.055,.03,10)]
    def grille(c,W,y,h,z,n=None):   # a cast-iron window guard: rail, foot, bars and rings
        for q in(y+.03,y+h):B(W,.028,.03,(c,q,z),'black')
        n=n or round(W/.20)
        for i in range(n+1):B(.016,h,.016,(c-W/2+W*i/n,y+h/2,z),'black')
        for i in range(n):disc(BK,'black',c-W/2+W*(i+.5)/n,y+h*.52,z-.006,min(.085,W/n*.44),.014,10,min(.085,W/n*.44)-.018);B(.012,h*.24,.012,(c-W/2+W*(i+.5)/n,y+h*.14,z),'black')
    def dormer(w,a,b,lo,hi,at,door=0):   # cheeks, a curved hood, scrolls
        c=(a+b)/2;W=b-a;q=1 if w==2 else -1;OV_=OF-.10 if w==2 else OV
        z0,z1=at-q*.02,at+q*(OV_+.12);d=abs(z1-z0);zc=(z0+z1)/2
        for u in(a-.11,b+.11):B(.18,hi+.10-EV-.10,d,(u,(hi+.10+EV+.10)/2,zc),ST);B(.24,.10,.05,(u,hi-.02,z1+q*.02),ST);B(.24,.16,.05,(u,EV+.22,z1+q*.02),ST)
        B(W+.44,.12,d,(c,hi+.14,zc),ST);door or (B(W+.40,lo-EV-.06,d,(c,(lo+EV+.06)/2,zc),ST),B(W+.46,.06,d+.08,(c,lo-.02,zc),ST));B(W+.60,.07,d+.12,(c,hi+.235,zc),ST)
        r=(W+.56)/2;n=9;an=[pi*(i/n) for i in range(n+1)]
        for p,k in zip(an,an[1:]):   # the curved top, in short steps
            x0,x1,y0,y1=r*np.cos(p),r*np.cos(k),.30*np.sin(p),.30*np.sin(k);B(np.hypot(x1-x0,y1-y0)+.02,.055,d+.12,(c+(x0+x1)/2,hi+.27+(y0+y1)/2,zc),'black',rz=np.arctan2(y1-y0,x1-x0));B(abs(x1-x0)+.004,max(.02,(y0+y1)/2),d-.02,(c+(x0+x1)/2,hi+.27+(y0+y1)/4,zc),ST)
        w==2 and disc(SM,ST,c,hi+.38,z1+.0,.085,.035,12);w==2 and not door and grille(c,W-.02,lo+.02,.42,z1-.10,4)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;H=hi-lo;t.sash(glass,w,a,b,lo,hi,at)
        if H>1.2:bar(w,c,m,at,-.07,.055,H,.04);bar(w,c,hi-H*.24,at,-.07,W,.05,.04);[bar(w,c+s*W*.25,lo+H*.38,at,-.07,W*.46,.028,.03) for s in(-1,1)]   # two tall leaves under a light
        q=1 if w==2 else -1
        if w in(0,2) and lo>V+.1:dormer(w,a,b,lo,hi,at);continue
        if w!=2:
            bar(w,c,hi+.09,at,.012,W+.28,.18,.05,ST);bar(w,c,lo-.05,at,.03,W+.22,.10,.12,ST);w==0 and lo<3 and [B(.02,H,.02,(a+W*(i+.5)/7,m,at-.05),'black') for i in range(7)];continue
        z=at
        if hi<3:arch(c,W+.40,hi,z,.30,7);B(W+.24,.10,.18,(c,lo-.05,z+.07),ST);[B(.13,.16,.14,(u,lo-.18,z+.05),ST) for u in(a+.06,b-.06)];grille(c,W-.02,lo+.02,.46,z+.05);continue
        for u in(a-.11,b+.11):B(.20,H+.06,.07,(u,m,z+.03),ST);B(.10,H-.30,.02,(u,m,z+.072),ST)   # main floor: framed, a cornice on brackets, a carved panel
        B(W+.42,.22,.08,(c,hi+.11,z+.035),ST);[disc(SM,ST,c+s*.20,hi+.11,z+.075,.05,.022,10) for s in(-1,0,1)];[console(u,hi+.26,z+.05,.34,.12,.20) for u in(a-.11,b+.11)];B(W+.62,.06,.30,(c,hi+.29,z+.13),ST);B(W+.52,.05,.24,(c,hi+.24,z+.10),ST)
        B(W+.42,.09,.20,(c,lo-.045,z+.09),ST);grille(c,W+.10,lo,.86,z+.13)   # a rail across the tall window, no deeper than a hand
    z=ZF
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17,ST)
        if w==0:bar(w,c,hi+.10,at,.012,b-a+.30,.20,.05,ST);[bar(w,u,(lo+hi)/2,at,.012,.10,hi-lo,.05) for u in(a-.05,b+.05)]
        elif lo<1:   # the great front door: a deep frame, a carved head under the balcony
            for u in(a-.16,b+.16):B(.28,hi+.02,.14,(u,hi/2,z+.06),ST);B(.14,hi-.8,.03,(u,hi/2+.16,z+.14),ST);B(.36,.34,.20,(u,.17,z+.08),ST);disc(SM,ST,u,hi-.14,z+.14,.075,.03,12)
            B(b-a+.64,.24,.16,(c,hi+.13,z+.07),ST);disc(SM,ST,c,hi+.16,z+.15,.13,.05,16);[B(.17,.07,.03,(c+s*(.24+.17*k),hi+.17-.035*k,z+.16),ST,rz=-s*(.25+.2*k)) for s in(-1,1) for k in range(3)]
        else:dormer(w,a,b,lo,hi,at,1)
    # ground floor of deep-cut courses
    ys=np.linspace(.0,3.16,9);cut=[(p-.02,q+.02,lo-.10,hi+.02) for ww,p,q,lo,hi,zz in[*wins,*doors] if ww==2 and hi<3];cut=[(a-.28,b+.28,lo,hi+.10) if lo<.2 else (a,b,lo,hi) for a,b,lo,hi in cut]
    for i,(y0,y1) in enumerate(zip(ys,ys[1:])):
        o=.55 if i%2 else 0;e=[-X-.01,*[x for x in np.arange(-X+1.1+o,X-.3,1.1)],X+.01]
        for p,q in zip(e,e[1:]):
            seg=[(p,q)]
            for a_,b_,lo,hi in cut:
                if lo<y1-.02 and hi>y0+.02:seg=[(u,v) for s0,s1 in seg for u,v in((s0,min(s1,a_)),(max(s0,b_),s1)) if v-u>.05]
            for u,v in seg:B(v-u-.028,y1-y0-.030,.055,((u+v)/2,(y0+y1)/2,z+.020),ST)
    B(2*X+.08,.30,.10,(0,-.30,z+.035),ST) if 0 else None
    for y,h,d in((3.27,.12,.12),(3.36,.06,.18)):B(2*X+.06,h,d,(0,y,z+d/2-.01),ST)
    # the long balcony, up on the cornice: thirty inches deep and well over twenty feet above the street; cast-iron panels of rings and spears
    BZ=.755;y=V-.09;B(2*X-.06,.13,BZ,(0,y,z+BZ/2),ST);B(2*X-.02,.05,BZ+.05,(0,y+.02,z+BZ/2+.02),ST);r=z+BZ-.05
    for x in(-5.3,-3.5,-1.75,-.75,.75,1.75,3.5,5.3):console(x,y-.05,z+.02,.40,.17,.56)
    P=np.linspace(-X+.08,X-.08,14);[B(2*X-.12,.030 if k<1.0 else .045,.030 if k<1.0 else .055,(0,V+k,r),'black') for k in(.07,.84,1.02)]
    for x in P:B(.036,1.0,.036,(x,V+.52,r),'black');t.lathe([(0,0),(.028,.01),(.036,.04),(.02,.07),(0,.075)],(x,V+1.04,r),8,'black')
    for a,b in zip(P,P[1:]):
        c=(a+b)/2;l=b-a;disc(BK,'black',c,V+.46,r-.008,.21,.016,16,.180);disc(BK,'black',c,V+.46,r-.010,.09,.020,12,.060)
        for s in(-1,1):B(.014,.74,.014,(c+s*l*.36,V+.46,r),'black');disc(BK,'black',c+s*l*.19,V+.74,r-.008,.055,.016,10,.035);disc(BK,'black',c+s*l*.19,V+.18,r-.008,.055,.016,10,.035);B(.085,.014,.014,(c+s*.15,V+.46,r),'black')
        for s in(-1,1):B(.014,.13,.014,(c,V+.46+s*.145,r),'black')
        for k in range(4):disc(BK,'black',a+l*(k+.5)/4,V+.93,r-.007,.058,.014,8,.040)
    for s in(-1,1):
        for k in(.07,.84,1.02):B(.030,.030,BZ-.05,(s*(X-.08),V+k,z+BZ/2),'black')
        for q in np.linspace(.12,.60,5):B(.014,.95,.014,(s*(X-.08),V+.54,z+q),'black')
    # corner blocks, the main cornice with brackets and toothed course, a gutter
    for s in(-1,1):
        for i,yy in enumerate(np.arange(3.46,6.7,.44)):B(.36 if i%2 else .24,.40,.05,(s*(X-(.18 if i%2 else .12)+.012),yy+.20,z+.018),ST)
    for q,zz in((1,ZF),(-1,ZB)):
        B(2*X+.06,.16,.10,(0,EV-.42,zz+q*.04),ST);B(2*X+.10,.10,.42,(0,EV-.06,zz+q*.20),ST);q<0 and [B(2*X+.14,.07,.60,(0,EV+.02,zz+q*.29),ST),B(2*X+.10,.05,.66,(0,EV+.075,zz+q*.31),'black')]
        if q>0:
            for x in np.linspace(-X+.16,X-.16,19):console(x,EV-.10,zz+.03,.26,.13,.30)
            for x in np.arange(-X+.05,X,.115):B(.06,.055,.05,(x,EV-.34 if 0 else EV-.315,zz+.09),ST)
        B(2*X+.02,.09,.10,(0,BR+.0,zz+q*((TF if q>0 else TP)+.01)),'black')
    B(2*X-.02,.06,.14,(0,RG+.02,ZR),'black')
    # copings of the party walls, and stacks with their rows of clay pots
    zs=[ZB-OV,ZB-TP,ZR,ZF+TF,ZF+OF];ys=[EV,BR+.14,RG+.14,BR+.14,EV]
    for s in(-1,1):
        for i in range(4):a=np.array((zs[i],ys[i]));b=np.array((zs[i+1],ys[i+1]));d=b-a;B(.26,.07,np.hypot(*d)+.06,(s*X,(a[1]+b[1])/2+.02,(a[0]+b[0])/2),ST,rx=-np.arctan2(d[1],d[0]))
        for c,l in((2.4,2.0),(-3.4,2.2)):
            yy=RG+.14-(abs(c-ZR)/(ZF+(TF if c>ZR else TP)-ZR))*(RG-BR)-.25;B(.46,1.55,l,(s*(X-.18),yy+.775,c),ST);B(.58,.09,l+.12,(s*(X-.18),yy+1.53,c),ST);B(.52,.07,l+.06,(s*(X-.18),yy+1.61,c),ST)
            for i in range(6):t.lathe([(0,0),(.095,0),(.085,.30),(.105,.32),(.105,.37),(.07,.37),(.065,.30),(0,.30)],(s*(X-.18),yy+1.64,c-l/2+l*(i+.5)/6),10,'mterra')
    # two stone steps at the door, a lantern on each side
    B(2.30,.06,.80,(0,-.03,z+.38),ST);t.steps(-1.15,1.15,6.30,1,NS,mat=ST);[B(.06,.42,.76,(s*1.12,-.24,z+.38),ST) for s in(-1,1)];B(2.24,.42,.05,(0,-.24,6.27),ST)
    for s in(-1,1):
        x=s*1.42;B(.05,.05,.24,(x,2.42,z+.12),'black');t.lathe([(0,0),(.06,.02),(.10,.34),(.125,.35),(.06,.47),(.02,.50),(.0,.56)],(x,1.92,z+.24),6,'black');t.lathe([(0,.05),(.062,.05),(.088,.33),(0,.33)],(x,1.922,z+.24),6,'lampg')
    # rain pipes at the back, a low step to the court
    for s in(-1,1):t.lathe([(0,GY),(.05,GY),(.05,EV-.1),(0,EV-.1)],(s*(X-.25),0,ZB-.08),8,'black')
    B(.12,.46,2.88,(-4.98,-.24,-7.77),ST);B(.12,.46,2.88,(1.38,-.24,-7.77),ST);B(6.48,.46,.12,(-1.8,-.24,-9.18),ST);[B(.20,.05,2.98,(x,-.035,-7.77),ST) for x in(-5.0,1.4)];[B(q-p,.05,.20,((p+q)/2,-.035,-9.20),ST) for p,q in((-5.1,-2.6),(-.6,1.5))];t.steps(-2.6,-.6,-9.2,-1,NS,mat=ST)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0] in('mech',):continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];good=n in('hall','salon','dining','main');wn='white'
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),wn);x=lo;bh=.20 if good else .14;cc=sorted(cuts.get((r,w),[]))
            for p,k in cc+[(hi,hi)]:
                if p-x>.02:
                    c=(x+p)/2;l=p-x;vic.bx(m,wn,l,bh,.022,pt(c,bh/2,.011),ry=ry);vic.bx(m,wn,l,.030,.034,pt(c,bh+.012,.017),ry=ry)
                    if good and l>.30:   # chair rail, panels of thin moulding below and above it
                        vic.bx(m,wn,l,.045,.034,pt(c,.90,.017),ry=ry);nn=max(1,round(l/1.25))
                        for i in range(nn):
                            W=l/nn-.20;u=x+l*(i+.5)/nn
                            if W<.12:continue
                            for ya,yb in((.32,.80),(1.02,h-.42)):
                                [vic.bx(m,wn,W,.026,.018,pt(u,yy,.009),ry=ry) for yy in(ya,yb)];[vic.bx(m,wn,.026,yb-ya,.018,pt(u+e*(W/2-.013),(ya+yb)/2,.009),ry=ry) for e in(-1,1)]
                x=k
            if good:   # a deep plaster cornice with a toothed course
                for j,(a,c_) in enumerate(((.05,.20),(.06,.14),(.07,.085),(.05,.04))):vic.bx(m,wn,hi-lo,a,c_,pt((lo+hi)/2,h-.025-(0,.055,.12,.18)[j],c_/2),ry=ry)
                [vic.bx(m,wn,.045,.045,.03,pt(u,h-.255,.015),ry=ry) for u in np.arange(lo+.10,hi-.05,.14)]
            else:vic.bx(m,wn,hi-lo,.06,.045,pt((lo+hi)/2,h-.03,.022),ry=ry)
        if good:vic.medallion(g((r,4),'white'),(x0+x1)/2,y+h,(z0+z1)/2,.70 if n=='salon' else .50)
