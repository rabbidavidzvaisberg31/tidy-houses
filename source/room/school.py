"""The old school, 1908, a home since 2004: red brick with stone trim, banks of tall windows, a slate roof and a bell cupola"""
import numpy as np,make as K,vic
from math import pi
from ext import *
FLO=(.50,.37,.24);TIL=(.62,.62,.60);CON=(.50,.48,.45);STO=(.55,.53,.49);G=0;EXT=16;WOOD='oak';U=3.85;H1=3.6;H2=3.1
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
PLAN=dict(H=H1,tx=.095,u0=.73,hdri='je_gray_park',style='school',ground=1,gy=-.9,lot=[0,.3,9.2,10.5],path=[0,0,9.4],foot=[0,.4,7.2,6.6],rooms=[
 R('great','Living room (Room 1)',-6.5,-1.5,-1.4,5.0,FLO,.6),R('kitchen','Kitchen (Room 1)',-6.5,-1.5,-5.0,-1.52,FLO,.6),R('hall','Main hall',-1.38,1.38,-5.0,5.9,FLO,.0),R('studio','Studio (Room 2)',1.5,6.5,-.6,5.0,FLO,-.6),
 R('cloak','Cloakroom',1.5,4.1,-2.48,-.72,FLO,.3),R('bath','Bathroom',1.5,4.1,-5.0,-2.6,TIL,-.4),R('mech','Boiler room',4.22,6.5,-5.0,-.72,CON,-.2),
 R('landing','Upstairs hall',-1.38,1.38,-5.0,5.9,FLO,pi,U,2.88),R('bed','Main bedroom (Room 3)',-6.5,-1.5,-.2,5.0,FLO,.6,U,H2),R('closet','Closet',-6.5,-3.9,-2.4,-.32,FLO,.4,U,H2),R('laundry','Laundry (old supply room)',-3.78,-1.5,-2.4,-.32,TIL,.4,U,H2),
 R('bathu','Upstairs bathroom',-6.5,-1.5,-5.0,-2.52,TIL,.6,U,H2),R('two','Bedroom two (Room 4)',1.5,6.5,.5,5.0,FLO,-.6,U,H2),R('closet2','Closet two',1.5,3.94,-.88,.38,FLO,-.3,U,H2),R('three','Bedroom three (Room 5)',1.5,6.5,-5.0,-1.0,FLO,-.6,U,H2),R('closet3','Closet three',4.06,6.5,-.88,.38,FLO,-.3,U,H2),
 R('porch','Front steps',-1.55,1.55,6.04,7.6,STO,.1,G,2.8),R('terrace','Back terrace',-2.2,3.2,-7.7,-5.14,STO,pi-.2,G,2.8)],
 win=[(0,2,-6.0,-2.0,.95,3.2,4),(0,1,.0,4.0,.95,3.2,4),(1,1,-4.5,-2.5,1.15,3.2,2),(1,0,-5.7,-2.7,1.15,3.2,3),(3,2,2.0,6.0,.95,3.2,4),(3,3,.0,4.0,.95,3.2,4),(5,0,2.4,3.4,1.5,2.9,1),(6,3,-3.8,-2.8,1.5,2.9,1),(2,2,-.75,.75,2.58,3.28,3),
  (7,2,-.95,.95,.6,2.65,2),(7,0,-.8,.8,.75,2.65,2),(8,2,-6.0,-2.0,.75,2.65,4),(8,1,.6,3.6,.75,2.65,3),(9,1,-1.8,-1.0,1.2,2.4,1),(11,1,-4.3,-3.3,1.2,2.65,1),(11,0,-4.7,-3.2,1.2,2.65,2),(12,2,2.0,6.0,.75,2.65,4),(12,3,1.2,4.2,.75,2.65,3),(14,0,2.4,5.6,.75,2.65,3),(14,3,-4.2,-2.0,.75,2.65,2)],
 doors=[(0,1,-5.4,-2.6,2.7),(0,2,2.6,4.2,2.5),(1,2,-4.6,-3.7,2.2),(2,3,2.6,4.2,2.5),(3,4,1.9,2.8,2.15),(4,6,-2.2,-1.35,2.15),(2,5,-4.75,-3.9,2.15),
  (7,8,2.6,3.5,2.15),(8,9,-5.65,-4.75,2.15),(7,10,-1.85,-.95,2.15),(7,11,-4.6,-3.7,2.15),(7,12,2.6,3.5,2.15),(12,13,2.3,3.15,2.15),(7,14,-4.75,-3.9,2.15),(14,15,4.85,5.7,2.15),(2,16,-.75,.75,2.4),(2,17,-.55,.4,2.2)],
 out={16:(0,5),17:(2,5)},bare=[],sky=[],stairs=[dict(a=2,b=7,x0=.28,x1=1.38,z0=-3.5,z1=1.75,ax=1,s=-1,n=21,well=[.28,1.38,-3.5,1.35],rail=1)])
# the old furnace cellar, now for rainy recess
PLAN['rooms'].append(R('cellar','Rainy-day gym',-1.38,6.5,-5.0,2.4,(.45,.44,.42),-.5,-2.7,2.35))
PLAN['stairs'].append(dict(a=18,b=2,x0=.28,x1=1.38,z0=-3.5,z1=-.1,ax=1,s=-1,n=13,well=[.28,1.38,-3.5,-.45],rail=1))
X0,X1,Z0,Z1=-6.64,6.64,-5.14,5.14;PW=1.52;ZP=6.04;EV=7.15;SL=.62;GY=-.9;OV=.5;YE=EV-OV*SL+.02;RY=YE+(Z1+OV)*SL;CB=.92;CX,CZ=-5.35,-1.45   # chimney
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT)
    for w,a,b,at in((0,X0,X1,Z0),(1,Z0,Z1,X0),(3,Z0,Z1,X1),(2,X0,-PW,Z1),(2,PW,X1,Z1),(1,Z1,ZP,-PW),(3,Z1,ZP,PW),(2,-PW,PW,ZP)):s.wall(w,3,a,b,GY,-.06,at);s.wall(w,0,a,b,-.06,EV,at)
    s.hip(X0-OV,X1+OV,Z0-OV,Z1+OV,YE,SL)
    s.gable_z(-PW,PW,2.2,ZP,EV,1.05,.26,.20,walls=(2,),mat=0,cut=((1,2,Z1),(-1,2,Z1)))
    # the cupola: a square base on the ridge, open above, a steep little roof
    b0,b1=RY-.75,RY+.75
    for w,at in((0,-CB),(1,-CB),(2,CB),(3,CB)):s.wall(w,1,-CB,CB,b0,b1,at)
    s.hip(-CB-.30,CB+.30,-CB-.30,CB+.30,RY+2.35,1.9)
    a,b=.38,.38   # the boiler's chimney
    for w,at,p,q in((0,CZ-b,CX-a,CX+a),(2,CZ+b,CX-a,CX+a),(1,CX-a,CZ-b,CZ+b),(3,CX+a,CZ-b,CZ+b)):s.wall(w,0,p,q,EV-.2,RY+.35,at)
    for w,p,q,at in((1,ZP,7.6,-1.55),(3,ZP,7.6,1.55),(2,-1.55,1.55,7.6),(1,-7.7,Z0,-2.2),(3,-7.7,Z0,3.2),(0,-2.2,3.2,-7.7)):s.wall(w,3,p,q,GY,-.02,at)
LET=dict(S=[(0,1,1,0),(0,.5,1,0),(0,0,1,0),(0,.5,.5,1),(1,0,.5,1)],C=[(0,1,1,0),(0,0,1,0),(0,0,1,1)],H=[(0,0,1,1),(1,0,1,1),(0,.5,1,0)],O=[(0,1,1,0),(0,0,1,0),(0,0,1,1),(1,0,1,1)],L=[(0,0,1,1),(0,0,1,0)])
LET.update({'1':[(.5,0,1,1)],'9':[(0,1,1,0),(0,.5,1,0),(0,.5,.5,1),(1,0,1,1),(0,0,1,0)],'0':LET['O'],'8':[(0,1,1,0),(0,.5,1,0),(0,0,1,0),(0,0,1,1),(1,0,1,1)]})
def word(bar,w,c,y,at,o,txt,h=.24,gap=.12,mat='black',t=.040):   # raised letters of straight bars: (x, y, length, upright?) in a box one wide, one tall
    W=h*.58;L=len(txt)*W+(len(txt)-1)*gap;x=c-L/2
    for ch in txt:
        for u,v,l,up in LET[ch]:
            if up:bar(w,x+u*W,y+(v+l/2)*h,at,o,t,l*h+t,.03,mat)
            else:bar(w,x+W/2,y+v*h,at,o,W+t,t,.03,mat)
        x+=W+gap
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;TC=g(EXT,'white')
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;t.sash(glass,w,a,b,lo,hi,at);n=max(1,round(W/1.0))
        bar(w,c,lo-.06,at,.05,W+.30,.12,.15);bar(w,c,hi+.13,at,.018,W+.36,.26,.05)
        if hi-lo>1.2:bar(w,c,hi+.15,at,.045,.22,.34,.07)
        for i in range(1,n):bar(w,a+W*i/n,(lo+hi)/2,at,-.055,.09,hi-lo,.07)
        if hi-lo>1:
            y=lo+(hi-lo)*.68;bar(w,c,y,at,-.060,W,.06,.055);bar(w,c,lo+(hi-lo)*.36,at,-.064,W,.035,.04)
            for i in range(n):bar(w,a+W*(i+.5)/n,(y+hi)/2,at,-.066,.026,hi-y,.03)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,-.021,at,-.07,b-a+.02,.05,.17)
        if w==2:
            for q in(a-.21,b+.21):bar(w,q,1.72,at,.07,.34,3.44,.16);bar(w,q,.12,at,.09,.42,.24,.22);bar(w,q,3.36,at,.09,.42,.16,.22)
            bar(w,c,3.66,at,.09,b-a+1.0,.46,.20);bar(w,c,3.93,at,.14,b-a+1.24,.10,.32);word(bar,w,c,3.54,at,.200,'SCHOOL')
        else:
            for q in(a-.07,b+.07):bar(w,q,(lo+hi)/2,at,.03,.14,hi-lo,.06)
            bar(w,c,hi+.12,at,.03,b-a+.40,.24,.07)
    # courses of stone all around: above the base, under the upper windows, below the eaves; stone at the corners
    for y,h,o in((.0,.16,.03),(U+.42,.13,.025),(EV-.13,.24,.05),(EV+.02,.09,.12)):
        d=.06+o
        for w,a,b,at in((0,X0,X1,Z0),(1,Z0,Z1,X0),(3,Z0,Z1,X1),(2,X0,-PW,Z1),(2,PW,X1,Z1),(1,Z1,ZP,-PW),(3,Z1,ZP,PW),(2,-PW,PW,ZP)):
            if y<.1:
                for p,q in(([(a,-2.2),(3.2,b)] if w==0 else [(a,-.8),(.8,b)] if at==ZP else [(a,b)])):bar(w,(p+q)/2,y,at,o/2,q-p+.02,h,d)
            else:bar(w,(a+b)/2,y,at,o/2,b-a+(2*o if w in(0,2) else 0),h,d)
    for x,z in((X0,Z0),(X1,Z0),(X0,Z1),(X1,Z1),(-PW,ZP),(PW,ZP)):
        sx,sz=np.sign(x),np.sign(z);yt=U+.36;y=.10
        for i in range(24):
            h=.27
            if y+h>EV-.26:break
            if not(U+.30<y+h/2<U+.54):
                l1,l2=((.42,.22),(.22,.42))[i%2]
                if abs(x)<2:l1,l2=min(l1,.34),min(l2,.30)
                B(l1,h-.02,.05,(x-sx*(l1/2-.022),y+h/2,z+sz*.0));B(.05,h-.02,l2,(x+sx*.0,y+h/2,z-sz*(l2/2-.022)))
            y+=h+.0
    # the gable over the door: a stone coping, the year on a round stone
    g_=PW+.26;ry=EV+PW*1.05;t.rake(0,g_,ry+.06,1.05,ZP+.10,.24,.24);B(.34,.26,.30,(0,ry+.13,ZP+.10))
    P,F,U_=K.lathe([(0,.0),(.46,.0),(.46,.06),(.39,.06),(.39,.035),(0,.035)],32);P=np.array(P)[:,[0,2,1]];t.m.add('ext',P+np.array((0,EV+.55,ZP+.006)),F[:,::-1],U_);word(bar,2,0,EV+.47,ZP,.050,'1908',.16,.055,t=.024)
    # gutters' board and the caps along the ridges
    for q in(-1,1):B(X1*2+2*OV+.04,.13,.05,(0,YE-.05,q*(Z1+OV)));B(.05,.13,Z1*2+2*OV+.04,(q*(X1+OV),YE-.05,0))
    r=X1-Z1;B(2*r+.2,.07,.22,(0,RY+.02,0))
    h=Z1+OV;ln=np.hypot(h*2**.5,h*SL)
    for sx in(-1,1):
        for sz in(-1,1):
            a=np.array((sx*r,RY,0.));b=np.array((sx*(X1+OV),YE,sz*(Z1+OV)));n=14
            for i in range(n):p=a+(b-a)*(i+.5)/n;B(.17,.05,ln/n+.03,tuple(p+[0,.035,0]),ry=np.arctan2(sx,sz),rx=np.arctan2(SL,2**.5),mat='ext')
    # cupola: corner posts, arches between them, a low rail, the bell
    y0,y1=RY+.75,RY+2.33;c=CB-.09
    B(2*CB+.24,.10,2*CB+.24,(0,y0+.02,0),'white');B(2*CB+.34,.12,2*CB+.34,(0,y1,0),'white')
    for a in(-1,1):
        for b in(-1,1):B(.17,y1-y0,.17,(a*c,(y0+y1)/2,b*c),'white')
    for w in range(4):
        al=w in(0,2);s=-1 if w<2 else 1;q=lambda u,y:(u,y,s*c) if al else (s*c,y,u);D=lambda l,h,u,y,rz=0:B(l if al else .08,h,.08 if al else l,q(u,y),'white',**(dict(rz=rz) if al else dict(rx=-rz)))
        R_=c-.085;yc=y1-.06-R_*.75;pts=[(R_*np.cos(v),yc+.70*R_*np.sin(v)) for v in np.linspace(0,pi,13)]
        for (u,y),(u2,y2) in zip(pts[:-1],pts[1:]):D(np.hypot(u2-u,y2-y)+.03,.09,(u+u2)/2,(y+y2)/2,np.arctan2(y2-y,u2-u))
        for (u,y),(u2,y2) in zip(pts[:-1],pts[1:]):
            m=(y+y2)/2;D(abs(u2-u)+.012,max(y1-m,.02),(u+u2)/2,(y1+m)/2)
        D(2*R_,.06,0,y0+.42);[D(.045,.40,u,y0+.21) for u in np.linspace(-R_+.12,R_-.12,6)]
    t.lathe([(0,.62),(.10,.62),(.17,.56),(.20,.40),(.245,.20),(.33,.06),(.35,.0),(.30,.0),(.0,.10)],(0,y0+.55,0),18,'brass');B(2*c,.09,.09,(0,y0+1.24,0),'black')
    yt=RY+2.35+(CB+.30)*1.9;B(.05,.80,.05,(0,yt+.30,0),'black');t.lathe([(0,0),(.08,.03),(.11,.10),(.08,.17),(0,.20)],(0,yt+.10,0),12,'brass');B(.70,.03,.03,(0,yt+.62,0),'black');[B(.03,.03,.40,(0,yt+.50,0),'black')];B(.20,.13,.02,(-.26,yt+.62,0),'black');[B(.14,.03,.02,(.30,yt+.62+q*.04,0),'black',rz=-q*.7) for q in(-1,1)]
    B(.90,.12,.90,(CX,RY+.40,CZ));B(.98,.08,.98,(CX,RY+.16,CZ));t.lathe([(0,0),(.17,0),(.14,.34),(.0,.34)],(CX,RY+.46,CZ),12,'brickt')
    # front steps between brick-thick stone cheeks with lamps, the terrace's low wall
    n=5;t.steps(-1.08,1.08,7.6,1,n)
    for q in(-1,1):B(.44,.95,1.7,(q*1.32,GY+.475+.0,8.42));B(.52,.10,1.78,(q*1.32,.09,8.42));B(.36,.62,1.30,(q*1.36,.31,6.94));B(.44,.09,1.36,(q*1.36,.66,6.94));B(.34,.10,.34,(q*1.32,.19,9.0),'black');B(.06,.95,.06,(q*1.32,.68,9.0),'black');B(.22,.30,.22,(q*1.32,1.30,9.0),'white');B(.30,.05,.30,(q*1.32,1.48,9.0),'black')
    t.steps(-.9,1.1,-7.7,-1,n)
    def low(x0,x1,z0,z1):B(x1-x0,.62,z1-z0,((x0+x1)/2,.31,(z0+z1)/2));B(x1-x0+.07,.08,z1-z0+.07,((x0+x1)/2,.66,(z0+z1)/2))
    low(-2.2,-1.96,-7.7,Z0-.02);low(2.96,3.2,-7.7,Z0-.02);low(-1.96,-1.0,-7.7,-7.46);low(1.2,2.96,-7.7,-7.46)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0]=='mech':continue
        x0,x1,z0,z1=q[2:6];wc=q[0] in('hall','landing','cloak')
        for w in range(4):
            al=w in(0,2);lo,hi=(x0,x1) if al else (z0,z1);x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:
                    put(r,w,p-x,.17,.02,(x+p)/2,.085,.010)
                    if wc and not(q[0]=='landing' and w in(0,2)):   # boards halfway up the wall, a rail on top
                        put(r,w,p-x,.92,.010,(x+p)/2,.50,.005);put(r,w,p-x,.055,.034,(x+p)/2,.975,.017)
                        for u in np.arange(x+.12,p-.02,.115):put(r,w,.012,.76,.013,u,.56,.0085)
                x=k
    # a wooden strip high on the walls, where maps and drawings were hung
    for r,y in((0,3.0),(3,3.0),(2,2.72),(7,2.78),(8,2.78),(12,2.78),(14,2.78)):
        x0,x1,z0,z1=RMS[r][2:6]
        for w in range(4):
            al=w in(0,2);lo,hi=(x0,x1) if al else (z0,z1);hs=sorted((a-.11,b+.11) for q,k,a,b,s,t,n in PLAN['win'] if (q,k)==(r,w) and t+.12>y-.05);x=lo
            for p,k in hs+[(hi,hi)]:
                if p-x>.05:put(r,w,p-x,.06,.022,(x+p)/2,y,.011)
                x=max(x,k)
