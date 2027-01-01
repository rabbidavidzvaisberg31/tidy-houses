"""A town house in old Havana, Cuba, about 1860: one tall floor round a patio. Tall windows with turned grilles to the street, an entry passage, a row of rooms with half round fans of colored glass, galleries on slim columns on three sides of the patio, an old cistern in its middle, a small service yard behind, and above it all a flat roof to walk on with one room on top. Our own design in the manner of such houses."""
import numpy as np,make as K,vic
from math import pi,sin,cos,sqrt,atan2
from ext import *
from arches import fill,sheet
from tashk import pbox
from andal import rnd_,column,arcade,irail
G,T=0,4.95;H1,HM=4.6,2.85;GY=-.30;WOOD='oak#4a2c1b';MB='limest#efe9dc';TR='gloss#f4efe2';IR='black';GRN='gloss#2f5f63'
TER=(.60,.42,.32);STO=(.70,.67,.60);WHT=(.84,.82,.78);OAK_=(.38,.24,.15);CHK=(.45,.44,.42)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,ZB_,ZF_=-7.0,7.0,-14.4,8.4;CB,CF,CR=-6.30,-1.04,.70;SX=2.56;GB=-8.0;GF=.66   # the patio: its back, its front, its right side; the galleries' outer lines
ROOMS=[R('zag','Entry passage',A,-4.6,3.6,ZF_,STO,pi),R('sala','Salon',-4.48,2.5,3.6,ZF_,CHK,pi),R('study','Library and music room',2.62,B_,3.6,ZF_,OAK_,pi),R('sal2','Garden room',A,B_,.80,3.48,TER,0),
 R('main','Main bedroom',2.7,B_,-3.0,.66,CHK,-pi/2),R('two','Second bedroom',2.7,B_,-6.1,-3.12,TER,-pi/2),R('bath','Bathroom',2.7,B_,-8.0,-6.22,WHT,-pi/2),R('bathg','Guest bathroom',2.7,B_,-9.78,-8.12,WHT,-pi/2),
 R('din','Dining room',-5.74,SX,-11.5,-8.12,TER,0),R('kit','Kitchen',2.7,B_,ZB_,-9.90,TER,.4),R('laun','Laundry and water',-5.74,-3.1,ZB_,-11.62,STO,0),R('stair','Stair to the roof',A,-5.86,ZB_,-6.44,TER,0),
 R('mir','Room on the roof',A,-3.4,ZB_,-6.44,TER,0,T,HM),
 R('front','Doorstep',-6.9,-4.7,ZF_+.14,9.2,STO,0,G,3.0),R('court','Patio',A,CR,CB,CF,STO,0,G,3.3),R('gf','Gallery, front',A,SX,CF+.14,GF,TER,0),R('gr','Gallery, right',CR+.14,SX,CB,CF,TER,pi/2),R('gb','Gallery, back',-5.74,SX,GB,CB-.14,TER,pi),
 R('tras','Service yard',-2.96,SX,ZB_,-11.64,STO,0,G,3.3),
 R('azf','Roof terrace, front',-6.84,6.84,CF+.14,8.22,TER,0,T,3.0),R('azr','Roof terrace, right',.92,6.84,-11.42,CF,TER,pi,T,3.0),R('azb','Roof terrace, middle',-3.26,.78,-11.42,-6.52,TER,pi,T,3.0),R('azk','Roof terrace, back',2.78,6.84,-14.2,-11.56,TER,pi,T,3.0)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['front'];D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi:(IX[r],w,c-b/2,c+b/2,lo,hi,1)
bays=lambda a,b,n:[(a+(b-a)*i/n,a+(b-a)*(i+1)/n) for i in range(n)]
FD=(-5.8,1.44);G3=((-5.3,1.56),(-2.2,1.56),(.9,1.56));D3=((-4.2,1.5),(-1.55,1.5),(1.1,1.5));DH=2.75;FL0,FL1=2.90,3.74   # the front door, the garden room's three doors, the dining room's; the colored fans over them
c_=lambda q:(q[0]-q[1]/2,q[0]+q[1]/2)
DOORS=[D_('zag','front',*c_(FD),DH),D_('zag','sal2',-6.6,-5.0,2.9),D_('zag','sala',4.5,5.5,2.4),D_('sala','sal2',-1.9,-.1,2.9),D_('sala','study',5.5,6.4,2.4),D_('study','sal2',4.3,5.2,2.4)]
DOORS+=[D_('sal2','gf',*c_(q),DH) for q in G3]+[D_('sal2','main',5.7,6.55,2.3),D_('main','gr',-2.65,-1.75,2.4),D_('main','two',6.0,6.8,2.2),D_('two','gr',-5.15,-4.25,2.4),D_('two','bath',3.1,3.9,2.1),D_('bath','gb',-7.5,-6.66,2.1),D_('bathg','din',-9.55,-8.75,2.1)]
DOORS+=[D_('din','gb',*c_(q),DH) for q in D3]+[D_('din','kit',-11.2,-10.25,2.3),D_('din','tras',-.3,.7,2.4),D_('kit','tras',-13.25,-12.3,2.2),D_('laun','tras',-13.5,-12.6,2.1),D_('stair','gb',-7.34,-6.52,2.1),D_('mir','azb',-9.6,-8.7,2.15)]
FAN=[W_('zag',2,*FD,FL0,FL1)]+[W_('sal2',0,*q,FL0,FL1) for q in G3]+[W_('din',2,*q,FL0,FL1) for q in D3]
STR=[W_('sala',2,-2.75,1.40,.30,3.45),W_('sala',2,.55,1.40,.30,3.45),W_('study',2,4.75,1.40,.30,3.45)]
WIN=STR+FAN+[W_('main',1,-.10,.90,.85,2.95),W_('two',1,-3.62,.72,.95,2.75),W_('bath',1,-7.08,.72,2.60,3.30),W_('kit',1,-13.86,.72,1.10,2.55),W_('kit',0,5.0,1.1,1.20,2.60),W_('laun',0,-4.4,.8,1.55,2.55),W_('din',0,-1.75,1.1,.85,2.85),W_('din',0,1.65,1.1,.85,2.85),W_('stair',2,-6.42,.66,2.3,3.7),
 W_('mir',3,-12.7,1.1,.85,2.25),W_('mir',3,-7.35,1.0,.85,2.25),W_('mir',2,-5.1,1.3,.85,2.25),W_('mir',0,-4.6,1.2,.95,2.25)]
way=[D_('court','gf',*q,4.0) for q in bays(A,CR,3)]+[D_('court','gr',*q,4.0) for q in bays(CB,CF,2)]+[D_('court','gb',*q,4.0) for q in bays(-5.74,CR,3)]+[D_('gf','gr',CR+.16,SX-.02,4.2),D_('gb','gr',CR+.16,SX-.02,4.2),D_('azf','azr',.94,6.82,2.8),D_('azb','azr',-11.40,-6.54,2.8),D_('azk','azr',2.80,6.82,2.8)]
S0,S1=-13.59,-7.35
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='haban',rail='black',midrail=False,ground=1,gy=GY,lot=[0,-3,10,14],path=[-5.8,0,10],foot=[0,-3,7.2,12],rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},way=way,bare=[],sky=[],
 stairs=[dict(a=IX['stair'],b=IX['mir'],x0=A,x1=-5.90,z0=S0,z1=S1,ax=1,s=-1,n=27,well=[A,-5.90,S0,S1-.40],mt='limest',main=1,frame='white#f4ecdc')])
X=7.14;ZB,ZF=ZB_-.14,ZF_+.14;PT=T+1.08;TM=T+HM+.34;PC,PR,PB=-.97,.77,-6.37   # outer faces; the parapets; the lines of columns: front, right, back
BLU,GRE,RED,AMB,CRM=(.16,.34,.86),(.16,.62,.34),(.86,.14,.14),(1.,.72,.18),(.96,.95,.88)
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;y=-.02;u=T-.10;v=T-.02
    W(2,0,-X,X,GY,T+.30,ZF);W(0,0,-X,X,GY,PT,ZB);W(1,0,ZB,ZF,GY,PT,-X);W(3,0,ZB,ZF,GY,PT,X)
    W(0,1,-7.06,2.64,y,u,.72);W(1,1,-8.06,.72,y,u,2.64);W(2,1,-5.80,2.64,y,u,-8.06);W(3,1,-8.06,-6.38,y,u,-5.80);W(2,1,-7.06,-5.80,y,v,-6.38);W(3,1,-6.38,.72,y,v,-7.06)   # round the patio
    W(0,1,-3.04,2.64,y,v,-11.56);W(3,1,-14.46,-11.56,y,v,-3.04);W(1,1,-14.46,-11.56,y,v,2.64);W(2,1,-3.04,2.64,y,PT,-14.46)   # the service yard
    W(1,1,ZB,ZF,T,PT,X-.24);W(3,1,-6.30,ZF,T,PT,-X+.24);W(2,1,2.64,X,T,PT,ZB+.24)   # the parapets seen from the roof
    W(3,1,ZB,-6.30,T-.04,TM,-3.26);W(2,1,-X,-3.26,T-.04,TM,-6.30);W(0,0,-X,-3.26,PT,TM,ZB);W(1,0,ZB,-6.30,PT,TM,-X)   # the room on the roof
    I=.14;z0,z1=ZB+I,-6.30-I;x0,x1=-X+I,-3.26-I;yr=T+HM+.10;s.PL.append((EXT,22,(x0,yr,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0),(.62,.42,.34),[]));W(2,1,x0,x1,yr,TM,z0);W(0,1,x0,x1,yr,TM,z1);W(3,1,z0,z1,yr,TM,x0);W(1,1,z0,z1,yr,TM,x1)
def fan(t,g,w,a,b,lo,hi,at,skin,k=0):   # a half round of colored glass in a wooden frame: petals round a small sun, the corners filled with wall
    s=1 if w in(2,3) else -1;c=(a+b)/2;r=(b-a)/2-.03;yb=hi-.04-r;yb=max(yb,lo+.05);al=w in(0,2);q=at-s*.07
    f=lambda u:yb+sqrt(max(0,r*r-(u-c)**2));fill(g(EXT,skin),skin,al,at+s*.004,at-s*.135,a,b,hi,f,15);m=g(EXT,'stain');n=7
    P=lambda v,e:(c+e*cos(v),yb+e*sin(v));bar=t.bar
    def rod(p,q_,w_,d):
        L=sqrt((p[0]-q_[0])**2+(p[1]-q_[1])**2);v=atan2(q_[1]-p[1],q_[0]-p[0]);t.B(*((L,w_,d) if al else (d,w_,L)),(((p[0]+q_[0])/2,(p[1]+q_[1])/2,q) if al else (q,(p[1]+q_[1])/2,(p[0]+q_[0])/2)),GRN,**(dict(rz=v) if al else dict(rx=-v)))
    R1,R2=r*.34,r*.80
    for i in range(n):
        v0,v1=pi*i/n,pi*(i+1)/n;M_=(v0+v1)/2;e=.5*(v1-v0)
        sheet(m,al,q,[P(v0,.02),P(v0,R1),P(M_,R1),P(v1,R1)],AMB)
        sheet(m,al,q,[P(v0,R1),P(v0,R2*.86),P(M_,R2),P(v1,R2*.86),P(v1,R1),P(M_,R1)],(BLU,GRE,RED,BLU,RED,GRE,BLU)[i] if k==0 else (GRE,AMB,BLU,RED,BLU,AMB,GRE)[i])
        for z0,z1 in((v0,M_),(M_,v1)):sheet(m,al,q,[P(z0,R2*(.86 if z0==v0 else 1)),P(z0,r-.01),P(z1,r-.01),P(z1,R2*(.86 if z1==v1 else 1))],CRM if k==0 else (.93,.90,.62))
        if i:rod(P(v0,R1),P(v0,r),.028,.05)
        rod(P(v0,R2*.86),P(M_,R2),.022,.04);rod(P(M_,R2),P(v1,R2*.86),.022,.04)
        for z0,z1 in((v0,M_),(M_,v1)):rod(P(z0,R1),P(z1,R1),.026,.05);rod(P(z0,r-.005),P(z1,r-.005),.055,.07)
    bar(w,c,yb-.02,at,-.07,b-a,.05,.07,GRN)
    if yb-.045>lo+.01:bar(w,c,(lo+yb-.045)/2,at,-.07,b-a,yb-.045-lo,.10,GRN)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;SK,SP='skin','skin'
    ds=sorted((a,b) for w,a,b,lo,hi,at in doors if w==2 and at>ZF-.1)
    # the street front: a plinth, flat pilasters, a deep cornice and a balustrade with urns
    u=-X
    for p,q in ds+[(X,X)]:
        if p-.16-u>.1:bar(2,(u+p-.16*(p<X))/2,.12,ZF,.02,p-.16*(p<X)-u,.80,.05,TR)
        u=q+.16
    PL_=(-6.94,-4.34,-.95+.0,2.56+.1,6.94)
    for x in PL_:
        W=.36;bar(2,x if abs(x)<6.5 else x-.02*np.sign(x),(T-.42+.5)/2,ZF,.035,W,T-.42-.5,.07,TR);bar(2,x,.17,ZF,.05,W+.08,.92,.10,TR);bar(2,x,T-.44,ZF,.05,W+.10,.10,.11,TR);bar(2,x,T-.53,ZF,.045,W+.04,.05,.09,TR)
    for y,h,d in((T-.34,.10,.09),(T-.22,.14,.14),(T-.08,.13,.26),(T+.03,.10,.36),(T+.20,.24,.16)):bar(2,0,y,ZF,d/2-.01,2*X+(.02 if d>.2 else 0),h,d,TR)
    for i in range(36):bar(2,-X+.2+i*(2*X-.4)/35,T-.14,ZF,.11,.10,.09,.12,TR)
    zc=ZF-.13;yb,yt=T+.30,T+1.08;B(2*X,.08,.26,(0,yb+.04,zc),TR);B(2*X,.10,.28,(0,yt-.05,zc),TR);px=(-7.0,-4.34,-.95,2.66,7.0)
    for x in px:B(.34,yt-yb,.30,(x,(yt+yb)/2,zc),TR);B(.42,.07,.38,(x,yt+.035,zc),TR)
    for x in px[1:4]:t.lathe([(0,0),(.11,0),(.11,.03),(.05,.07),(.05,.11),(.15,.22),(.17,.34),(.15,.42),(.12,.45),(.16,.48),(.16,.51),(.08,.55),(.04,.64),(0,.68)],(x,yt+.07,zc),12,TR)
    for p,q in zip(px[:-1],px[1:]):
        p+=.20;q-=.20;n=round((q-p)/.20)
        for i in range(n):t.lathe([(0,0),(.055,0),(.055,.05),(.03,.08),(.060,.22),(.052,.30),(.026,.47),(.045,.53),(.055,.56),(.055,.62),(0,.62)],(p+(q-p)*(i+.5)/n,yb+.07,zc),7,TR)
    # the front door: pilasters, a small gable over the colored fan, two lanterns
    x,h=FD[0],FL1
    for e in(-1,1):bar(2,x+e*.90,h/2-.02,ZF,.05,.22,h+.04,.12,MB);bar(2,x+e*.90,.12,ZF,.07,.30,.30,.16,MB);bar(2,x+e*.90,h+.03,ZF,.07,.30,.10,.16,MB)
    bar(2,x,h+.16,ZF,.07,2.16,.16,.16,MB);bar(2,x,h+.27,ZF,.12,2.34,.07,.26,MB)
    for xl in(-6.94,-4.34):
        B(.03,.03,.24,(xl,2.62,ZF+.12),IR);B(.18,.03,.18,(xl,2.52,ZF+.24),IR);B(.14,.26,.14,(xl,2.37,ZF+.24),'clear');B(.05,.16,.05,(xl,2.34,ZF+.24),'white#ffe2a0');[B(.014,.28,.014,(xl+i*.075,2.37,ZF+.24+j*.075),IR) for i in(-1,1) for j in(-1,1)];B(.18,.02,.18,(xl,2.23,ZF+.24),IR);B(.10,.06,.10,(xl,2.56,ZF+.24),IR)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;st=w==2 and at>ZF-.1;t.sash(glass,w,a,b,lo,hi,at,1)
        if abs(lo-FL0)<.01 and W>1.3:fan(t,g,w,a,b,lo,hi,at,'skin' if st else 'trenc',int(abs(c*7))%2);continue
        for q in(a+.03,b-.03,c):bar(w,q,(lo+hi)/2,at,-.07,.06,hi-lo,.045,GRN)
        for y in(lo+.03,hi-.03)+((lo+(hi-lo)*.72,) if hi-lo>1.2 else ()):bar(w,c,y,at,-.07,W,.06,.045,GRN)
        bar(w,c,lo-.04,at,.03,W+.20,.07,.12,TR)
        for e in(-1,1):bar(w,c+e*(W/2+.08),(lo+hi)/2,at,.012,.16,hi-lo,.05,TR)
        bar(w,c,hi+.10,at,.02,W+.38,.20,.06,TR);bar(w,c,hi+.22,at,.05,W+.48,.05,.12,TR)
        if st:   # the tall grille: turned wooden spindles on a stone sill, a little roof over it
            d=.34;y0,y1=.06,hi+.06;bar(w,c,y0-.07,at,d/2,W+.34,.14,d+.10,MB);bar(w,c,y0-.20,at,d/2-.05,W+.18,.12,d-.06,MB);bar(w,c,y1+.05,at,d/2,W+.34,.10,d+.10,TR);bar(w,c,y1+.14,at,d/2-.03,W+.22,.08,d,TR)
            for y in(y0+.05,1.28,2.42,y1-.04):
                bar(w,c,y,at,d,W+.20,.06,.05,GRN);[bar(w,c+e*(W/2+.08),y,at,d/2,.05,.06,d,GRN) for e in(-1,1)]
            zz=at+d;pr=[(.012,0),(.017,.12),(.011,.16),(.019,.50),(.011,.84),(.017,.88),(.012,1)];n=10
            for i in range(n+1):
                x_=a-.08+(W+.16)*i/n;E=i in(0,n)
                for p,q in((y0+.08,1.25),(1.31,2.39),(2.45,y1-.07)):t.lathe([(r*(1.35 if E else 1),(q-p)*k) for r,k in pr],(x_,p,zz),6,GRN)
            for e in(-1,1):
                for z_ in(.33,.66):[t.lathe([(r,(q-p)*k) for r,k in pr],(c+e*(W/2+.08),p,at+d*z_),6,GRN) for p,q in((y0+.08,1.25),(1.31,2.39),(2.45,y1-.07))]
        elif lo>1.5 and not at>T:
            for i in range(5):bar(w,a+W*(i+.5)/5,(lo+hi)/2,at,-.01,.020,hi-lo,.020,IR)
    for w,a,b,lo,hi,at in doors:
        if w==2 and at>ZF-.1:bar(w,(a+b)/2,lo-.021,at,-.07,b-a+.02,.05,.20,MB);bar(w,(a+b)/2,hi+.075,at,-.05,b-a,.15,.12,GRN);continue
        c=(a+b)/2;W=b-a;bar(w,c,lo-.021,at,-.07,W+.02,.05,.20,MB);big=W>1.3;top=FL1 if big else hi
        for e in(-1,1):bar(w,c+e*(W/2+.08),(lo+top)/2,at,.012,.16,top-lo,.05,TR)
        bar(w,c,top+.09,at,.014,W+.34,.18,.055,TR)
        if big:bar(w,c,hi+.075,at,-.05,W,.15,.12,GRN)
    # the patio: slim columns and round arches on three sides; over them the edge of the roof with an iron rail
    for al,at,a,b,n,sp,s in((True,PC,-X+.08,PR,3,2.75,-1),(False,PR,PB,PC,2,2.72,-1),(True,PB,-5.74,PR,3,2.95,1)):
        r=(b-a)/n/2-.115*1.55;arcade(t,g,EXT,al,at,a,b,n,0,sp,sp+r,T-.24,'trenc',.24,not al,MB,.115,TR,s)
        pt=lambda u,y,d:(u,y,at+s*d) if al else (at+s*d,y,u);L=b-a+.12;c=(a+b)/2
        B(*((L,.24,.26) if al else (.26,.24,L)),pt(c,T-.12,0),'trenc');B(*((L,.09,.12) if al else (.12,.09,L-.3)),pt(c,T-.05,.17),TR);B(*((L,.05,.07) if al else (.07,.05,L-.3)),pt(c,T-.22,.14),TR)
        irail(B,al,at,a+.02,b-.02,T-.01,1.06,top_=IR)
    irail(B,True,-11.50,-3.24,2.62,T-.01,1.06,top_=IR);irail(B,False,2.70,-14.28,-11.52,T-.01,1.06,top_=IR)
    B(5.86,.12,.10,(-.30,T-.06,-11.53),TR);B(.10,.12,2.9,(2.67,T-.06,-13.0),TR)
    y=H1+.02;yy=T-.03   # the galleries' ceilings: boards on dark beams
    for x0,x1,z0,z1 in((-7.06,2.64,PC,.72),(-5.80,2.64,-8.06,PB),(PR,2.64,PB,PC)):
        B(x1-x0,yy-y-.10,z1-z0,((x0+x1)/2,(y+.10+yy)/2,(z0+z1)/2),'plast');al=(x1-x0)>(z1-z0);L=max(x1-x0,z1-z0);n=round(L/.62)
        for i in range(n+1):
            u=(x0 if al else z0)+L*i/n
            if al:B(.09,.14,z1-z0,(min(max(u,x0+.05),x1-.05),y+.05,(z0+z1)/2),WOOD)
            else:B(x1-x0,.14,.09,((x0+x1)/2,y+.05,min(max(u,z0+.05),z1-.05)),WOOD)
    for a,b,z in((-7.0,PR,PC),(-5.74,PR,PB)):B(b-a,.012,.138,((a+b)/2,-.006,z),MB)
    B(.138,.012,PC-PB,(PR,-.006,(PC+PB)/2),MB)
    for a,b,z in((.94,6.84,-.97),(2.80,6.84,-11.49)):B(b-a,.012,.138,((a+b)/2,T-.006,z),'limest#9c5236')
    B(.138,.012,4.9,(.85,T-.006,-8.97),'limest#9c5236')
    for a,b,c,d,m in((2.55,2.66,-8.09,.74,0),(-7.08,2.66,.65,.75,0),(-5.83,2.66,-8.09,-7.99,0),(-5.83,-5.73,-8.09,-6.42,0),(-7.08,-6.99,-.9,.74,0),(-7.08,-6.99,-6.38,-1.0,1),(-3.05,-2.95,-14.9,-11.55,1),(2.55,2.66,-14.9,-11.55,1),(-3.05,2.66,-11.65,-11.55,1),(-3.05,2.66,-14.9,-14.81,1)):B(b-a,.03,d-c,((a+b)/2,-.019,(c+d)/2),'limest#d8d0bd' if m else 'limest#8a4a30')   # floor right up to the walls
    # paving of the patio, and in its middle the mouth of the old cistern: an eight-sided stone ring with a wooden lid and an iron hoop
    cx,cz=CIS;B(CR-A-.06,.020,CF-CB-.06,((A+CR)/2,.008,(CB+CF)/2),'limest#d8d0bd')
    for i in(0,1):B(2.5,.010,2.5,(cx,.018+.006*i,cz),('limest#7f8f86','limest#b08a6a')[i],ry=i*pi/4)
    B(1.84,.012,1.84,(cx,.029,cz),'limest#efe6d2')
    t.lathe([(0,0),(.66,0),(.66,.10),(.56,.14),(.53,.62),(.62,.70),(.62,.78),(.44,.78),(.44,.66),(0,.66)],(cx,.012,cz),8,MB);t.lathe([(0,.72),(.43,.72),(.43,.755),(0,.755)],(cx,.012,cz),16,'oak#7a5a3c');B(.86,.03,.07,(cx,.79,cz-.16),'oak#5d432c');B(.86,.03,.07,(cx,.79,cz+.16),'oak#5d432c')
    for e in(-1,1):B(.035,1.20,.035,(cx+e*.53,1.38,cz),IR)
    N=14
    for i in range(N):
        v=pi*(i+.5)/N;L=pi*.53/N+.01;B(L,.035,.035,(cx+.53*cos(v),1.98+.53*sin(v),cz),IR,rz=v+pi/2)
    t.lathe([(0,0),(.075,0),(.085,.02),(.06,.04),(.085,.06),(.075,.08),(0,.08)],(cx,2.30,cz),12,IR);B(.02,.14,.02,(cx,2.45,cz),IR)
    from drain import grate
    grate(t,B,-4.2,.029,-2.2,.10);grate(t,B,-.2,.005,-13.0,.10)
    # copings, the top of the room on the roof, rain spouts
    B(.34,.07,ZF-.3+6.24,(-X+.12,PT+.02,(ZF-.3-6.24)/2),TR);B(.34,.07,ZF-.3-ZB,(X-.12,PT+.02,(ZF-.3+ZB)/2),TR);B(X+3.2,.07,.34,((X-3.2)/2,PT+.02,ZB+.12),TR)
    x0,x1,z0,z1=-X,-3.26,ZB,-6.30
    for w_,d_,c in((x1-x0+.14,.22,((x0+x1)/2,TM+.02,z0+.06)),(x1-x0+.14,.22,((x0+x1)/2,TM+.02,z1-.06)),(.22,z1-z0,(x0+.06,TM+.02,(z0+z1)/2)),(.22,z1-z0,(x1-.06,TM+.02,(z0+z1)/2))):B(w_,.07,d_,c,TR)
    bar(3,(z0+z1)/2,TM-.16,x1,.03,z1-z0,.07,.07,TR);bar(2,(x0+x1)/2,TM-.16,z1,.03,x1-x0,.07,.07,TR);bar(2,-5.2,T-.06,-6.38,.05,3.5,.12,.14,TR)
    B(2.2,.28,.72,(-5.8,-.16,ZF+.35),MB);B(2.1,.14,.32,(-5.8,GY+.07,9.36),MB)
CIS=(-3.15,-3.67)
def tiles(sm,al,at,s,a,b,cuts,y0=0,h=1.20,c=.24):   # glazed tiles on the lower wall: small blue and green stars on cream, a border above and below
    S_=sorted((p-.16,q+.16) for p,q in cuts);u=a;o=[]
    for p,q in S_+[(b,b)]:
        if min(p,b)-u>.12:o.append((u,min(p,b)))
        u=max(u,q)
    def P(w,hh,u,y,d,C,q=0):pbox(sm,*((w,hh,.005) if al else (.005,hh,w)),(u,y,at+s*d) if al else (at+s*d,y,u),C,**(dict(rz=q) if al else dict(rx=q)))
    K1,K2,K3=(.16,.34,.62),(.24,.52,.44),(.90,.66,.26)
    for p,q in o:
        L=q-p;m=(p+q)/2;P(L,h,m,y0+h/2,.004,(.95,.93,.85));P(L,.07,m,y0+h-.035,.009,K1);P(L,.02,m,y0+h-.10,.009,K3);P(L,.10,m,y0+.05,.009,K2);n=max(1,round(L/c));w=L/n;k=3;hh=(h-.24)/k
        for i in range(n):
            for j in range(k):
                x,y=p+w*(i+.5),y0+.115+hh*(j+.5);C=(K1,K2)[(i+j)%2];e=min(w,hh)*.56;P(e,e,x,y,.007,C,pi/4);P(e*.66,e*.66,x,y,.009,C);P(e*.34,e*.34,x,y,.012,K3,pi/4)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    q=lambda n:RMS[IX[n]][2:6]
    for n in('zag','sala','study','sal2','main','two','din','kit','mir'):   # dark beams under white boards
        r=IX[n];x0,x1,z0,z1=q(n);y=Y0[r]+HH[r];al=(x1-x0)>=(z1-z0);L=max(x1-x0,z1-z0);k=round(L/.70);m=g((r,4),WOOD)
        for i in range(k+1):
            u=min(max((x0 if al else z0)+L*i/k,(x0 if al else z0)+.05),(x1 if al else z1)-.05);vic.bx(m,WOOD,*((.12,.18,z1-z0) if al else (x1-x0,.18,.12)),(u,y-.09,(z0+z1)/2) if al else ((x0+x1)/2,y-.09,u))
        for w in range(4):a2=w in(0,2);vic.bx(m,WOOD,*((x1-x0,.16,.05) if a2 else (.05,.16,z1-z0)),((x0+x1)/2,y-.26,(z0+.025,0,z1-.025)[w]) if a2 else ((0,x0+.025,0,x1-.025)[w],y-.26,(z0+z1)/2)) if n!='mir' else None
    for n in('zag','din'):
        r=IX[n];x0,x1,z0,z1=q(n)
        for w in range(4):
            al=w in(0,2);at={0:z0,1:x0,2:z1,3:x1}[w];s=1 if w<2 else -1;a,b=(x0,x1) if al else (z0,z1)
            C=[(p-.02,q_+.02) for i,j,p,q_,h in DOORS if r in(i,j) and side(r,j if r==i else i)==w];lo=[lo for rr,ww,p,q_,lo,hi,_ in WIN if rr==r and ww==w and lo<2];tiles(g((r,w),'stain'),al,at,s,a,b,C,Y0[r],min([1.20]+[l-.10 for l in lo]))
    for n in('bath','bathg','laun','stair'):
        r=IX[n];x0,x1,z0,z1=q(n)
        for w in range(4):al=w in(0,2);put(r,w,(x1-x0) if al else (z1-z0),.06,.030,(x0+x1)/2 if al else (z0+z1)/2,HH[r]-.03,.015)
def side(i,j):   # on which wall of room i room j lies
    a,b=ROOMS[i][2:6],ROOMS[j][2:6];d=[abs(a[2]-b[3]),abs(a[0]-b[1]),abs(b[2]-a[3]),abs(b[0]-a[1])];return int(np.argmin(d))
PV={'ext.0':(.58,.74,.80),'ext.1':(.94,.85,.62),'ext.2':(.66,.42,.30),'skin':(.58,.74,.80),'ext':(.94,.85,.62)}
REG=dict(n='Havana town house',model='Town house, Havana',style='Old Havana',look=8,after='pueb',heat='AC',tp="[('bt_wood',None)]",ent=['zag',-5.8,7.4,0],
 note='The ceilings are as high as two rooms of today, so the warm air gathers far above your head. Tall barred windows let the breeze in from the street, and it leaves again through the patio.',
 hs=dict(sky='sky2',yr=1860,sz='Large',d='One tall floor round a patio, in the old city of Havana, Cuba. Behind barred windows that reach almost to the floor lie a salon and a library; half rounds of colored glass throw red, blue and green light into the garden room. Galleries on slim columns run round the patio with its old cistern. At the back are the kitchen and a small service yard, and a stair climbs to the flat roof and one quiet room on top.'),
 lot="""n='Havana town house',D=19.2,gy=.30,dx=9.9,px=-5.8,front=(-5.8,10.0),drive=(-1.5,1.4),ground='lawn',yard='haban',lab=11.8,letter='mblack',
  body=[(-7.14,7.14,-14.60,8.90)],flat=[(-6.9,-4.7,8.86,9.24)],step=[(-6.85,-4.75,9.20,9.52,-.16,-.30)],low=[],
  path=[(-5.8,11.2),(-5.8,9.5)],back=[],wstep=[(-6.85,-4.75,9.2,9.55)],edge=[(-7.16,7.16,-14.62,8.92),(-6.9,-4.7,8.86,9.52)],
  lamps=[(-6.94,8.8,2.3,.6),(-4.34,8.8,2.3,.6)],park=[('car_classic',9.9,0.9,'#c9574f',0,.0)]""",
 yard="('binga',7.6,-6.6,P/2),('binre',7.6,-5.8,P/2),('binco',7.6,-5.0,P/2)")
