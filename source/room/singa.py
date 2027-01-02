"""A two-story shophouse of about 1925 in Singapore: a narrow house in a row, with a covered walkway to the street under its upper floor, three tall shuttered windows, bands of flowered tiles and plaster garlands, an air-well in the middle that is open to the sky, a court at the back with the kitchen beside it, and a raised little roof on the ridge that lets the warm air out. Our own design in the manner of the time; it copies no house."""
import numpy as np,make as K,vic
from math import pi,sin,cos,sqrt,atan2,hypot
from ext import *
G,T=0,3.80;H1,H2,HK=3.45,3.45,3.30;GY=-.15;WOOD='oak#5a3a24';WINW='gloss#f4f1e6';WT_='gloss#f4f1e6';MB='limest#cfc9ba';PG='gloss#2f6b62';SK='skin';BLK='black';TC='terra#b5653f';PK='gloss#e7a9a2';LF='gloss#6fa07a'
TEK=(.52,.34,.20);TIL=(.72,.52,.40);STO=(.62,.60,.56);WHT=(.86,.84,.80)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-2.75,2.75;X=2.89;SX=-1.80;KX=.05   # the rooms lie between the two party walls; the stair; the kitchen beside the back court
ZF,ZG,ZR,ZM,ZB,ZE=10.20,8.04,-2.14,-5.00,-9.34,-14.64   # street front of the upper floor and of the ground floor; the air-well; back of the second house; back wall
ROOMS=[R('hall','Front hall',A,B_,4.10,7.90,TIL,pi),R('din','Dining hall',A,B_,-2.0,3.96,TIL,pi),R('work','Music and craft room',A,B_,-9.20,-5.14,TIL,0),R('kit','Kitchen',A,KX,-12.60,-9.34,TIL,pi/2,G,HK),R('bath','Bathroom',A,KX,-14.50,-12.74,WHT,pi/2,G,HK),
 R('main','Front bedroom',A,B_,4.10,10.06,TEK,pi,T,H2),R('land','Upstairs hall',A,B_,-2.0,3.96,TEK,pi,T,H2),R('two','Back bedroom',A,.90,-9.20,-5.14,TEK,0,T,H2),R('bathu','Upstairs bathroom',1.04,B_,-9.20,-5.14,WHT,0,T,H2),
 R('way','Covered walkway',A,B_,8.06,10.14,STO,pi,G,3.3),R('step','Front step',-1.3,1.3,10.28,10.74,STO,pi,G,3.3),R('gal','Passage by the air-well',A,-.74,-4.98,-2.16,TIL,0),R('well','Air-well',-.60,B_,-4.98,-2.16,STO,0,G,3.3),R('court','Back court',.21,B_,-14.50,-9.36,STO,0,G,3.3),R('bstep','Back step',.90,2.30,-15.30,-14.66,STO,0,G,3.0),
 R('ugal','Gallery over the air-well',A,-.74,-4.98,-2.16,TEK,0,T,2.60),R('terr','Roof terrace',A+.08,-.02,-14.40,-9.36,TIL,0,T,3.0)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['way'];D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi:(IX[r],w,c-b/2,c+b/2,lo,hi,1)
c_=lambda q:(q[0]-q[1]/2,q[0]+q[1]/2);FD=(0.,1.44);DW=(1.35,1.50)
DOORS=[D_('hall','way',*c_(FD),2.50),D_('hall','din',-.75,.75,2.60),D_('din','gal',-1.70,-.80,2.40),D_('din','well',*c_(DW),2.50),D_('work','gal',-1.70,-.80,2.40),D_('work','kit',-1.45,-.55,2.25),D_('work','court',1.05,2.05,2.40),D_('kit','court',-12.3,-11.4,2.25),D_('bath','court',-14.2,-13.37,2.15),
 D_('land','main',.40,1.30,2.30),D_('land','ugal',-1.70,-.80,2.25),D_('two','ugal',-1.70,-.80,2.25),D_('two','bathu',-6.9,-6.07,2.15),D_('two','terr',-1.35,-.45,2.20),D_('court','bstep',1.14,2.06,2.10)]
UP=(-1.78,0.,1.78);WIN=[W_('hall',2,s*1.84,.96,.85,2.35) for s in(-1,1)]+[W_('hall',2,s*1.84,.96,2.72,3.05) for s in(-1,1)]+[W_('hall',2,*FD,2.72,3.15)]+[W_('main',2,x,1.02,.12,2.45) for x in UP]+[W_('main',2,x,1.02,2.58,3.10) for x in UP]+[
 W_('work',2,1.30,1.50,.85,2.35),W_('kit',3,-10.45,1.10,1.10,2.35),W_('bath',0,-1.6,.60,1.75,2.45),W_('land',0,1.30,1.60,.80,2.30),W_('two',2,.10,1.00,.80,2.30),W_('bathu',2,1.90,.80,1.10,2.30),W_('bathu',0,1.90,.80,1.10,2.30)]
way=[D_('way','step',-1.2,1.2,3.0),D_('gal','well',-4.90,-3.72,3.1),D_('gal','well',-3.42,-2.24,3.1)]
Z0S,Z1S=-1.25,3.02
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='lakeside',style='singa',sky=[],rail='walnut',midrail=False,ground=1,gy=GY,lot=[0,0,6,16],path=[0,0,12.5],foot=[0,0,3.2,12.8],fix=(IX['court'],),rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},way=way,bare=[],
 stairs=[dict(a=IX['din'],b=IX['land'],x0=A,x1=SX,z0=Z0S,z1=Z1S,ax=1,s=1,n=18,well=[A,SX,Z0S+.55,Z1S],main=1)])
TE=T+H2+.20;TE2=T+H2+.20;SL=.50;ZC=(ZR+ZF)/2;RY=TE+(ZF-ZR)/2*SL;ZC2=(ZB+ZM)/2;RY2=TE2+(ZM-ZB)/2*SL;CP=.34;PT=T+1.05;PW=3.0;UG=T+2.70   # eaves, ridges, how far the party walls stand above the tiles; parapet of the terrace; wall of the back court
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;y=-.02;I=2.76
    W(2,0,-X,X,3.36,TE+.30,ZF);W(2,0,-X,X,GY,3.60,ZG);W(0,0,-X,X,3.36,3.56,ZF-.34)   # upper front over the walkway; the front behind it; back of the beam
    W(0,1,-X,X,y,TE,ZR);W(2,1,-X,X,y,TE2,ZM);W(0,1,.19,X,y,TE2,ZB);W(0,1,-X,.19,T-.02,TE2,ZB)
    for w,at,q in((1,-X,1),(3,X,-1)):   # the party walls: they follow the slope of the roofs, a little higher
        for z0,z1,y0,e,sl in((ZR,ZF,None,TE,SL),(ZB,ZM,None,TE2,SL)):
            c=(z0+z1)/2;ry=e+(z1-z0)/2*sl;top=ry+CP;b=e+CP
            if z1==ZF:W(w,0,z0,ZG,GY,b-.02,at);W(w,0,ZG,z1,3.36,b-.02,at)
            else:W(w,0,z0,z1,GY,b-.02,at)
            L=z1-z0;h=top-b+.02;s.wall(w,0,z0,z1,b-.02,top,at,[(0,h),(L,h),(L,h-.02),(L/2,0),(0,h-.02)])
            s.wall(4-w,1,z0,z1,e-.1,top,at+q*.22,[(0,top-e+.1),(L,top-e+.1),(L,h-.02),(L/2,0),(0,h-.02)])
        W(w,0,ZM,ZR,GY,TE-.30 if w==1 else T+1.9,at)
    W(1,1,ZM,ZR,y,T+1.9,I);W(3,1,ZM,ZR,y,TE-.30,-I)   # inside faces by the air-well
    W(1,0,ZE,ZB,GY,PT,-X);W(3,1,ZE+.14,ZB,y,PT,.19);W(3,0,ZE,ZB,GY,PW,X);W(1,1,ZE+.14,ZB,y,PW,I)
    W(0,0,-X,.19,GY,PT,ZE);a,b=1.14,2.06;ZO=ZE-.16;W(0,0,.19,a,GY,PW,ZO);W(0,0,b,X,GY,PW,ZO);W(0,0,a,b,2.10,PW,ZO);W(0,0,a,b,GY,-.02,ZO);W(3,0,ZO,ZE+.16,PW-.1,PT,.19);W(3,0,ZO,ZE+.02,GY,PW,X)
    W(2,1,.19,a,y,PW,ZE+.14);W(2,1,b,I,y,PW,ZE+.14);W(2,1,a,b,2.10,PW,ZE+.14)
    W(3,1,ZE+.20,ZB,T,PT,-X+.20);W(2,1,-X+.20,-.01,T,PT,ZE+.20);W(1,1,ZE+.20,ZB,T,PT,-.01)   # the terrace, inside its parapet
    for z0,z1,e in((ZR,ZF,TE),(ZB,ZM,TE2)):s.gable_x(-X+.22,X-.22,z0,z1,e,SL,.34 if z1!=ZF else .30,0,walls=())
    d=hypot(2.15,TE-.42-UG);s.slope((-X+.10,TE-.42,ZM),(0,0,1),ZR-ZM,(2.15,UG-TE+.42,0),d,(TE-.42-UG,2.15,0))   # the gallery's own roof sheds into the air-well
    for e in(-1,1):W(2,3,e*1.84-.65,e*1.84+.65,.07,.73,ZG+.012);W(2,3,e*2.70-.12,e*2.70+.12,.39,2.31,ZF-.010)   # flowered tiles under the windows and on the columns
    zj0,zj1=ZC-1.0,ZC+1.0;s.gable_x(-1.5,1.5,zj0,zj1,RY+.42,SL,.28,.18,walls=(1,3),mat=1)   # the raised roof on the ridge
    for w,at in((0,zj0),(2,zj1)):W(w,1,-1.5,1.5,RY-.55,RY+.42,at)
    for w,at in((1,-1.5),(3,1.5)):W(w,1,zj0,zj1,RY-.55,RY+.42,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    def arc(c,y,z,r0,r1,d,mat,n=12,q0=0.,q1=pi):   # a flat band bent over an opening, facing the street
        for i in range(n):a=q0+(q1-q0)*(i+.5)/n;r=(r0+r1)/2;B(r*(q1-q0)/n*1.06,r1-r0,d,(c+r*cos(a),y+r*sin(a),z),mat,rz=a+pi/2)
    def flower(x,y,z,r,c,k=6):
        for i in range(k):a=2*pi*i/k;t.lathe([(0,0),(r*.46,0),(r*.40,.014),(0,.022)],(x+r*.62*cos(a),y+r*.62*sin(a),z),7,c)
    # the street front: two square columns, a beam, flat pilasters, three arched windows with garlands between, a deep cornice under the eaves
    for e in(-1,1):
        x=e*(X-.19);B(.34,3.36-GY,.34,(x,(3.36+GY)/2,ZF-.19),SK);B(.42,.34,.40,(x,GY+.17,ZF-.19),MB);[B(.42-.03*i,.05,.42-.03*i,(x,3.30-.10*i,ZF-.19),WT_) for i in range(3)]
        for u in(-.13,.13):B(.03,1.96,.016,(x+u,1.35,ZF-.012),WT_)
        for y in(.38,2.32):B(.29,.03,.016,(x,y,ZF-.012),WT_)
        for z_ in(ZG+.55,):B(.34,.24,ZF-ZG-.3,(x,3.24,(ZF+ZG)/2),SK)   # the beam along the party wall
    for y,h,d in((3.44,.10,.10),(3.58,.16,.16),(3.72,.07,.24)):bar(2,0,y,ZF,d/2-.01,2*X+(.0 if d<.2 else 0),h,d,WT_)
    B(2*X-.1,.05,.40,(0,3.358,ZF-.02),'white')
    for i in range(6):B(2*X-.1,.05,.385,(0,3.345,ZG+.19+.385*i),'white');i<6 and B(.09,.10,ZF-ZG-.34,(-X+.5+i*(2*X-1.0)/5,3.28,(ZF+ZG)/2-.17),'white')   # boards and beams over the walkway
    PX=(-2.70,-.89,.89,2.70);yb,yt=T+.04,TE-.10
    for x in PX:
        W=.26;bar(2,x,(yb+yt)/2,ZF,.03,W,yt-yb,.06,WT_);bar(2,x,yb+.25,ZF,.05,W+.06,.50,.08,WT_);bar(2,x,yt-.20,ZF,.05,W+.08,.06,.10,WT_)
        for k in range(3):bar(2,x,yt-.34+.05*k,ZF,.05+.012*k,W*.7+.05*k,.045,.07+.02*k,LF)   # leaves of the capital
        bar(2,x,yb+1.75,ZF,.062,.11,1.9,.012,PK);[flower(x,yb+.95+.55*i,ZF+.068,.055,('gloss#e9c24a','gloss#f4f1e6')[i%2]) for i in range(4)]
    for y,h,d in((TE-.06,.12,.12),(TE+.06,.10,.22),(TE+.16,.10,.34),(TE+.25,.08,.46)):bar(2,0,y,ZF,d/2-.01,2*X,h,d,WT_)
    for i in range(22):B(.12,.12,.16,(-X+.16+i*(2*X-.32)/21,TE+.02,ZF+.10),WT_)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;H=hi-lo;st=w==2 and at>ZG-.1
        t.sash(glass,w,a,b,lo,hi,at,1)
        if at>ZF-.1 and w==2 and H>2:   # a tall window upstairs: louvred leaves folded back, a low rail of turned posts
            bar(w,c,(lo+hi)/2,at,-.07,.05,H,.045,PG)
            for y in(lo+.35,hi-.5):bar(w,c,y,at,-.07,W,.05,.04,PG)
            for e in(-1,1):
                x=c+e*(W/2+.17);bar(2,x,(lo+hi)/2,at,.045,.32,H,.03,PG);[bar(2,x,lo+.12+.085*i,at,.062,.24,.05,.02,PG) for i in range(int((H-.2)/.085)) if abs(lo+.12+.085*i-(lo+hi)/2)>.06]
            bar(2,c,lo-.07,at,.09,W+.20,.12,.22,MB);bar(2,c,lo+.84,at,.03,W,.05,.07,WT_)
            for i in range(6):t.lathe([(0,0),(.05,0),(.05,.04),(.028,.07),(.055,.22),(.045,.32),(.024,.50),(.045,.56),(.05,.60),(.05,.64),(0,.64)],(a+W*(i+.5)/6,lo+.17,ZF+.03),7,WT_)
            bar(2,c,lo+.06,at,.03,W,.14,.07,WT_)
            continue
        if at>ZF-.1 and w==2:   # its fanlight, with a bent hood, a keystone and a garland on either side
            for i in range(1,6):v=pi*i/6;L=min((W/2-.04)/max(1e-3,abs(cos(v))),(H-.05)/max(1e-3,sin(v)))-.10;B(L,.022,.03,(c+(.10+L/2)*cos(v),lo+.03+(.10+L/2)*sin(v),at-.07),PG,rz=v)
            bar(w,c,lo+.02,at,-.07,W,.05,.05,PG)
            for e in(-1,1):bar(2,c+e*(W/2+.055),(lo+hi)/2-.02,at,.03,.11,H+.06,.07,WT_)
            N=12
            for i in range(N):
                p,q=-1+2*i/N,-1+2*(i+1)/N;f=lambda u:hi+.06+.20*(1-u*u);L=hypot((q-p)*.66,f(q)-f(p));B(L+.02,.10,.16,(c+(p+q)/2*.66,(f(p)+f(q))/2,ZF+.07),WT_,rz=atan2(f(q)-f(p),(q-p)*.66))
            B(.16,.26,.20,(c,hi+.24,ZF+.09),WT_);flower(c,hi+.24,ZF+.195,.07,'gloss#e9c24a')
            for e in(-1,1):
                for i in range(5):flower(c+e*(.16+.10*i),hi+.055+.03*i*(4-i)/4,ZF+.03,.042,(PK,LF,'gloss#e9c24a')[i%3],5)
            continue
        if st and hi<2.6:   # a front window downstairs: shutters, upright bars, a sill, tiles beneath
            for q in(a+.03,b-.03,c):bar(w,q,(lo+hi)/2,at,-.07,.05,H,.045,PG)
            for i in range(7):bar(w,a+W*(i+.5)/7,(lo+hi)/2,at,-.015,.016,H,.016,BLK)
            bar(w,c,lo-.05,at,.05,W+.24,.09,.14,MB)
            for e in(-1,1):bar(w,c+e*(W/2+.07),(lo+hi)/2,at,.02,.13,H,.06,WT_)
            bar(w,c,hi+.07,at,.025,W+.30,.13,.08,WT_);continue
        if st:   # a vent high up, a little bat of plaster in it; over the door a comb of bars
            bar(w,c,hi+.04,at,.02,W+.16,.08,.06,WT_);bar(w,c,lo-.04,at,.02,W+.16,.08,.06,WT_)
            for i in range(9):bar(w,a+W*(i+.5)/9,(lo+hi)/2,at,-.03,.022,H,.022,PG)
            continue
        for q in(a+.03,b-.03)+((c,) if W>.7 else ()):bar(w,q,(lo+hi)/2,at,-.07,.05,H,.045,PG)
        bar(w,c,(lo+hi)/2+H*.18,at,-.07,W,.045,.04,PG)
        bar(w,c,lo-.04,at,.03,W+.18,.07,.11,MB);bar(w,c,hi+.06,at,.012,W+.22,.12,.04,WT_)
        if W>.7:
            for e in(-1,1):
                u=c+e*(W/2+.19);bar(w,u,(lo+hi)/2,at,.03,.32,H,.03,PG);[bar(w,u,lo+.10+.09*i,at,.047,.24,.05,.02,PG) for i in range(int((H-.15)/.09))]
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a;bar(w,c,lo-.021,at,-.07,W+.02,.05,.20,MB)
        for e in(-1,1):bar(w,c+e*(W/2+.06),(lo+hi)/2,at,.014,.12,hi-lo,.05,WT_)
        bar(w,c,hi+.07,at,.018,W+.26,.14,.06,WT_)
    # flowered tiles under the front windows, a frame round them
    for e in(-1,1):
        x=e*1.84
        for y_ in(.06,.74):bar(2,x,y_,ZG,.02,1.38,.05,.05,WT_)
        for u in(-.67,.67):bar(2,x+u,.40,ZG,.02,.05,.70,.05,WT_)
    # lanterns beside the door
    for e in(-1,1):
        x=e*1.05;B(.03,.03,.20,(x,2.52,ZG+.12),BLK);B(.16,.03,.16,(x,2.44,ZG+.22),BLK);B(.12,.22,.12,(x,2.31,ZG+.22),'clear');B(.05,.14,.05,(x,2.29,ZG+.22),'white#ffe2a0');[B(.012,.24,.012,(x+i*.065,2.31,ZG+.22+j*.065),BLK) for i in(-1,1) for j in(-1,1)];B(.16,.02,.16,(x,2.19,ZG+.22),BLK)
    B(2.6,.15,.46,(0,-.075-.002,10.51),MB);[B(2*X/5-.01,.15,.14,(-X+2*X*(i+.5)/5,-.077,ZF-.06),MB) for i in range(5)]
    # by the air-well: a post and a beam that carry the gallery, its floor, a rail of turned posts, posts to the roof
    gx=-.67
    for z_ in(ZM+.08,(ZM+ZR)/2,ZR-.08):B(.16,T-.30,.16,(gx,(T-.30)/2,z_),WT_);B(.22,.12,.22,(gx,.06,z_),MB);B(.22,.08,.22,(gx,T-.36,z_),WT_);B(.11,UG-T-.05,.11,(gx,(UG+T)/2,z_),PG)
    B(.14,.26,ZR-ZM,(gx,T-.16,(ZM+ZR)/2),WT_);B(.12,.12,ZR-ZM,(gx,UG-.02,(ZM+ZR)/2),PG)
    n=5;[B(-.74-A,.05,(ZR-ZM)/n-.01,((A-.74)/2,T-.065,ZM+(ZR-ZM)*(i+.5)/n),'white') for i in range(n)];[B(-.74-A,.14,.07,((A-.74)/2,T-.16,ZM+.25+(ZR-ZM-.5)*i/3),'white') for i in range(4)]
    for y,h,d in((T+.95,.06,.10),(T+.12,.05,.06)):B(d,h,ZR-ZM,(gx,y,(ZM+ZR)/2),PG)
    for i in range(20):t.lathe([(0,0),(.022,0),(.022,.10),(.014,.14),(.030,.30),(.014,.48),(.020,.54),(.014,.60),(.022,.68),(.022,.80),(0,.80)],(gx,T+.14,ZM+.14+(ZR-ZM-.28)*(i+.5)/20),7,PG)
    for i in range(6):   # boards under the gallery's roof
        z_=ZM+(ZR-ZM)*(i+.5)/6;a_=atan2(UG-TE+.42,2.15);B(hypot(2.15,TE-.42-UG),.03,(ZR-ZM)/6-.01,((-X+.10)+2.15/2,(TE-.42+UG)/2-.08,z_),'white',rz=a_)
    # ridges, copings of the party walls, gutters' boards, louvres of the raised roof
    for e,sl,z0,z1 in((TE,SL,ZR,ZF),(TE2,SL,ZB,ZM)):
        c=(z0+z1)/2;ry=e+(z1-z0)/2*sl;B(2*X-.5,.14,.22,(0,ry+.05,c),TC);a_=atan2(sl,1)
        for s_ in(-1,1):
            L=(z1-z0)/2*hypot(1,sl)+.02;[B(.30,.07,L/4+.01,(s_*(X-.11),e+CP+(ry-e)*(i+.5)/4+.03,(c+q*(z1-z0)/2*(1-(i+.5)/4))),WT_,rx=q*a_) for q in(-1,1) for i in range(4)]
    B(3.4,.12,.20,(0,RY+.42+1.0*SL+.05,ZC),TC)
    for zq,q in((ZC-1.0,-1),(ZC+1.0,1)):
        B(3.0,.06,.05,(0,RY+.40,zq+q*.02),WT_)
        for k in range(4):B(2.8,.07,.02,(0,RY+.08+.09*k,zq+q*.025),PG,rx=q*.5)
        for x in(-1.46,0,1.46):B(.08,.44,.06,(x,RY+.20,zq+q*.025),WT_)
    for y,z_,x0,x1 in((PT+.03,ZE+.02,-X,.21),):B(x1-x0,.07,.42,((x0+x1)/2,y,z_),WT_)
    for x in(-X+.10,.09):B(.24,.07,ZB-ZE-.1,(x,PT+.03,(ZB+ZE)/2),WT_)
    B(.18,.07,ZB-ZE-.1,(X-.07,PW+.03,(ZB+ZE)/2),WT_);B(.18,.07,ZR-ZM,(X-.07,T+1.93,(ZM+ZR)/2),WT_)
    B(.44,1.5,.44,(-X+.34,PT+.60,-10.9),SK);B(.54,.08,.54,(-X+.34,PT+1.38,-10.9),WT_)   # the kitchen's flue, up through the terrace's corner
    import drain;drain.grate(t,B,1.1,.005,-3.55,.14);drain.grate(t,B,1.5,.005,-11.8,.11)
    B(1.44,.15,.64,(1.60,-.077,-14.98),MB)
def late(t):   # the garden wall of the back court is as thick as the house: its coping, the lining and the threshold of its gate
    f=lambda m,w,h,d,c:vic.bx(t(EXT,m),m,w,h,d,c);zc=ZE-.01
    f(MB,.92,.02,.32,(1.60,-.008,zc));[f(PG,.04,2.12,.30,(x,1.06,zc)) for x in(1.125,2.075)];f(PG,.92,.04,.30,(1.60,2.118,zc));f(WT_,X-.19+.02,.07,.42,((X+.19)/2+.01,PW+.03,zc))
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    q=lambda n:RMS[IX[n]][2:6]
    for n in('hall','din','work'):   # the timbers of the floor above
        r=IX[n];x0,x1,z0,z1=q(n);y=Y0[r]+HH[r];m=g((r,4),'white');k=max(3,round((z1-z0)/.95))
        for i in range(k):
            z=z0+(z1-z0)*(i+.5)/k;xa=x0 if n!='din' or not Z0S+.45<z<Z1S+.1 else SX+.06
            vic.bx(m,'white',x1-xa,.16,.10,((x1+xa)/2,y-.08,z))
PV={'ext.0':(.55,.78,.74),'ext.1':(.92,.89,.80),'ext.2':(.68,.38,.26),'ext.3':(.9,.7,.66),'skin':(.55,.78,.74),'ext':(.94,.92,.86)}
REG=dict(n='Singapore shophouse',model='Shophouse, Singapore',style='Singapore shophouse',look=7,after='beij',heat='AC',tp="[('bt_wood',None)]",ent=['hall',0,7.2,0],
 note='The front upper room reaches out over the sidewalk. Anyone may walk underneath, dry in the rain and cool in the sun, from house to house to the end of the street.',
 hs=dict(sky='sky2',yr=1925,sz='Medium',d='A narrow two-story house in a row in Singapore. Its upper floor stands on columns over a covered walkway. Three tall shuttered windows look at the street, with flowered tiles and plaster garlands round them. Inside, an air-well that is open to the sky brings light and fresh air into the middle of the house, and behind it lie a craft room, a kitchen, a little court and a roof terrace.'),
 lot="""n='Singapore shophouse',D=18.6,gy=.15,dx=6.2,px=0,front=(0,11.2),drive=(1.0,1.4),ground='lawn',yard='singa',lab=11.5,letter='mgreen',
  body=[(-2.89,2.89,-14.64,8.04)],flat=[(-2.89,2.89,8.0,10.2),(-1.3,1.3,10.2,10.74),(.9,2.3,-15.3,-14.6)],step=[],low=[(-2.89,-2.55,9.84,10.2,0,3.3),(2.55,2.89,9.84,10.2,0,3.3)],
  patch=[(-2.8,2.8,-5.05,-2.1),(.15,2.8,-14.6,-9.3)],path=[(0,11.8),(0,10.9)],back=[(1.6,-15.9),(1.6,-15.3)],wstep=[],edge=[(-2.91,2.91,-14.66,10.22),(-1.3,1.3,10.1,10.76),(.9,2.3,-15.3,-14.6)],
  lamps=[(-1.05,8.26,2.25,.6),(1.05,8.26,2.25,.6)],park=[('car_classic',6.2,-1.0,'#3f6a5a',0,.0)]""",
 yard="('binga',-6.0,9.0,0),('binre',-6.8,9.0,0),('binco',-7.6,9.0,0)")
