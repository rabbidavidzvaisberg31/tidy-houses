"""A Mexican courtyard house, in the spirit of the old town houses of Puebla, about 1780: a front of thin red bricks set with small painted tiles and dressed in white plaster, an entry passage wide enough for a carriage, a patio with a fountain at its wall, an upper corridor carried on stone brackets on three sides, a stone stair with a different painted tile on every riser, a tiled kitchen upstairs and a terrace on the flat roof. Our own design in the manner of such houses."""
import numpy as np,make as K,vic
from math import pi,sin,cos,sqrt
from ext import *
from arches import fill
from tashk import pbox
from andal import irail,rnd_
G,U,T=0,3.95,7.35;H1,H2,HM=3.6,3.05,2.8;GY=-.30;WOOD='oak#5a3a24'
WHT='plast#f3ecdd';QST='limest#8f8a84';QS2='limest#a39d95';IR='black';BL,YE,CR,GN='gloss#2b55a4','gloss#e2ac34','gloss#f4efe2','gloss#3d7a52'
TER=(.55,.33,.24);STO=(.52,.50,.47);OAK_=(.42,.27,.17);TLE=(.62,.42,.32)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,ZB_,ZF_=-7.0,7.0,-8.5,8.4;CL,CR_,CB,CF=-2.20,4.00,-3.90,3.60;RB,RF=CB-.14,CF+.14   # the patio; where the rooms behind and in front of it begin
SX,RX=CL-.14,CR_+.14;OL,OB,OF=-1.0,-2.70,2.40   # the walls left and right of the patio; the edge of the upper corridor
ROOMS=[R('zag','Entry passage',-1.3,1.3,RF,ZF_,STO,pi),R('taller','Tile painting workshop',A,-1.44,RF,ZF_,TER,.4),R('study','Library',1.44,B_,RF,ZF_,OAK_,-.4),
 R('stair','Stair hall',A,SX,CB,CF,STO,-pi/2),R('bathg','Bathroom',RX,B_,CB,-.62,TLE,-pi/2),R('mech','Pump and storage room',RX,B_,-.50,CF,TER,pi/2),
 R('laun','Laundry',A,-3.30,ZB_,RB,TER,0),R('jard','Garden room',-3.18,2.60,ZB_,RB,TER,0),R('guest','Guest bedroom',2.72,B_,ZB_,RB,OAK_,0),
 R('hall','Upstairs hall',A,SX,CB,CF,TER,-pi/2,U,H2),R('sala','Living room over the street',A,1.20,RF,ZF_,OAK_,pi,U,H2),R('main','Main bedroom',1.32,B_,RF,ZF_,OAK_,pi,U,H2),
 R('bathm','Bathroom of the main bedroom',RX,B_,.20,CF,TLE,-pi/2,U,H2),R('bathu','Upstairs bathroom',RX,B_,CB,.08,TLE,-pi/2,U,H2),
 R('coc','Tiled kitchen',A,-2.40,ZB_,RB,TER,0,U,H2),R('com','Dining room',-2.28,2.00,ZB_,RB,TER,0,U,H2),R('kids',"Children's bedroom",2.12,B_,ZB_,RB,OAK_,0,U,H2),R('hut','Roof studio',A,SX,CB,CF,TER,-pi/2,T,HM),
 R('front','Doorstep',-1.3,1.3,ZF_+.14,9.2,STO,0,G,3.0),R('court','Patio',CL,CR_,CB,CF,STO,0,G,3.3),R('back','Garden steps',-.6,1.4,-9.6,ZB_-.14,STO,pi,G,3.0),
 R('corf','Corridor, front',CL,CR_,OF+.02,CF,TER,pi,U,H2),R('corl','Corridor, left',CL,OL,OB+.14,OF-.12,TER,-pi/2,U,H2),R('corb','Corridor, back',CL,CR_,CB,OB-.02,TER,0,U,H2),
 R('bala','Balcony, left',-6.35,-4.45,ZF_+.14,9.26,STO,0,U,H2),R('balb','Middle balcony',-1.15,1.15,ZF_+.14,9.26,STO,0,U,H2),R('balc','Balcony, right',4.45,6.35,ZF_+.14,9.26,STO,0,U,H2),
 R('azo','Roof terrace',A,B_,ZB_,RB,TER,0,T,3.0)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['front'];D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi:(IX[r],w,c-b/2,c+b/2,lo,hi,1)
DOORS=[D_('zag','front',-.95,.95,3.0),D_('zag','court',-1.05,1.05,3.05),D_('zag','taller',5.4,6.3,2.3),D_('zag','study',5.4,6.3,2.3),D_('stair','court',-.95,.95,2.9),D_('stair','laun',-4.9,-4.0,2.2),
 D_('bathg','court',-2.3,-1.45,2.2),D_('mech','court',1.9,2.75,2.2),D_('jard','court',-1.1,.5,2.6),D_('jard','guest',-8.1,-7.2,2.2),D_('jard','back',-.10,.90,2.4),
 D_('hall','corl',-.60,.60,2.45),D_('hall','sala',-3.9,-2.9,2.3),D_('hall','coc',-3.8,-2.9,2.3),D_('sala','corf',-1.3,-.3,2.3),D_('main','corf',2.1,3.0,2.3),D_('main','bathm',5.9,6.75,2.2),
 D_('bathu','corb',-3.72,-2.87,2.2),D_('coc','com',-6.9,-5.9,2.3),D_('com','corb',-.7,.7,2.45),D_('kids','corb',2.5,3.4,2.3),
 D_('sala','bala',-5.95,-4.85,2.5),D_('sala','balb',-.60,.60,2.55),D_('main','balc',4.85,5.95,2.5),D_('hut','azo',-5.0,-4.0,2.2)]
WIN=[W_('taller',2,-5.4,1.15,.85,2.95),W_('taller',2,-3.0,1.15,.85,2.95),W_('study',2,3.0,1.15,.85,2.95),W_('study',2,5.4,1.15,.85,2.95),
 W_('sala',2,-2.9,1.1,.60,2.50),W_('main',2,2.9,1.1,.60,2.50),W_('laun',0,-5.2,1.0,1.1,2.5),W_('jard',0,-2.0,1.1,.8,2.6),W_('guest',0,4.9,1.1,.8,2.6),
 W_('coc',0,-5.9,1.0,1.05,2.40),W_('coc',0,-3.7,1.0,1.05,2.40),W_('com',0,-.1,1.1,.75,2.40),W_('kids',0,3.4,1.1,.75,2.40),W_('kids',0,5.7,1.1,.75,2.40),
 W_('stair',3,-2.4,.9,1.0,2.6),W_('stair',3,2.35,.9,1.0,2.6),W_('jard',2,1.85,.95,.8,2.6),W_('bathg',1,-3.05,.5,1.5,2.4),W_('mech',1,1.28,.62,1.3,2.4),
 W_('hall',3,-1.75,.9,.8,2.3),W_('hall',3,1.55,.9,.8,2.3),W_('com',2,1.35,.8,.8,2.3),W_('coc',2,-7.9+4.9-.01,.01,1,1.01),W_('bathm',1,1.45,.6,1.3,2.25),W_('bathu',1,-1.6,.6,1.3,2.25),
 W_('hut',3,-2.2,1.3,.85,2.3),W_('hut',3,1.7,1.3,.85,2.3),W_('hut',0,-6.1,.9,.85,2.3)]
WIN=[q for q in WIN if q[3]-q[2]>.1]
FT,FT2=2.50,2.45   # where the flights begin
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='pueb',rail='black',midrail=False,ground=1,gy=GY,lot=[0,0,10,12],path=[0,0,10],foot=[0,0,7.2,9],rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},
 way=[D_('corf','corl',CL+.02,OL-.02,2.8),D_('corb','corl',CL+.02,OL-.02,2.8)],bare=[],sky=[],
 stairs=[dict(a=IX['stair'],b=IX['hall'],x0=A,x1=-5.50,z0=FT-5.50,z1=FT,ax=1,s=-1,n=22,well=[A,-5.50,FT-5.50,FT-.35],mt='limest#8f8a84',main=1,frame='plast#e9dcc4'),
  dict(a=IX['hall'],b=IX['hut'],x0=A,x1=-5.50,z0=FT2-5.05,z1=FT2,ax=1,s=-1,n=19,well=[A,-5.50,FT2-5.05,FT2-.35],mt='limest#8f8a84',main=1,stack=1,frame='plast#e9dcc4')])
X=7.14;ZB,ZF=ZB_-.14,ZF_+.14;PT=T+1.05;PF=T+.95;TM=T+HM+.20   # outer faces; the parapets behind and in front; the top of the studio on the roof
WL,WR,WB,WF=CL-.06,CR_+.06,CB-.06,CF+.06   # the walls round the patio
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;y=-.02
    W(2,0,-X,X,GY,PF,ZF);W(0,1,-X,X,GY,PT,ZB)
    W(3,1,ZB,ZF,GY,PF,X);W(1,1,ZB,ZF,GY,PF,-X);W(3,1,ZB,RB,PF,PT,X);W(1,1,ZB,RB,PF,PT,-X)
    # round the patio: the walls of the ground floor and of the corridor above; the right side goes up in one piece
    for a,b in((y,U-.10),(U-.02,T+.02)):W(2,1,WL,WR,a,b,WB);W(0,1,WL,WR,a,b,WF);W(3,1,WB,WF,a,b,WL)
    W(1,1,WB,WF,y,T+.02,WR)
    # the studio on the roof
    W(3,1,CB-.14,CF+.14,T-.02,TM,SX+.14);W(0,1,-X,SX+.14,T-.12,TM,CB-.14);W(1,1,CB-.14,CF+.14,PF,TM,-X);W(2,1,-X,SX+.14,T-.02,TM,CF+.14)
    # the flat roofs: brick laid on beams
    I=.24;ry=T+.02
    for x0,x1,z0,z1 in((-X+I,X-I,CF+.14,ZF-I),(WR,X-I,RB+.02,CF+.14),(SX+.14,WR,OF+.02,CF+.14),(SX+.14,OL-.02,OB-.02,OF+.02),(SX+.14,WR,RB+.02,OB-.02)):s.PL.append((EXT,22,(x0,ry,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0),COL[2],[]))
    s.PL.append((EXT,22,(-X+.2,TM-.13,CB+.06),(1,0,0),(0,0,1),SX+X-.26,CF-CB-.12,(0,1,0),COL[2],[]))
    W(0,1,-X,X,T,PF,ZF-I);W(1,1,CF,ZF,T,PF,X-I);W(1,1,RB,CF,T,PF,X-I);W(3,1,CF,ZF,T,PF,-X+I)   # the parapets' inner faces
    W(2,1,-X,X,T,PT,ZB+I);W(1,1,ZB,RB,T,PT,X-I);W(3,1,ZB,RB,T,PT,-X+I)
    for w,a,b,at in((2,-X,SX+.14,CB+.06),(0,-X,SX+.14,CF-.06),(3,CB,CF,-X+.2),(1,CB,CF,SX-.06)):W(w,1,a,b,TM-.13,TM,at)
def tile(t,w,c,y,at,o,s,k=0,turn=0):   # a small painted tile on a wall: white, blue, a yellow heart
    b=lambda q,d,m,rz:t.bar(w,c,y,at,o+d,q,q,.010,m,rz=rz)
    f=pi/4*turn;b(s,0,CR,f);b(s*.62,.004,(BL,GN)[k%2],f+pi/4);b(s*.40,.008,CR if k%3 else YE,f);b(s*.20,.012,YE if k%3 else BL,f+pi/4)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    # the front: a plinth of gray stone, red brick, white plaster at every edge
    for p,q in((-X,-1.36),(1.36,X)):bar(2,(p+q)/2,.22,ZF,.03,q-p,1.04,.07,QST);bar(2,(p+q)/2,.77,ZF,.045,q-p,.06,.11,QS2)
    for e in(-1,1):
        bar(2,e*(X-.19),(.80+T)/2+.05,ZF,.02,.38,T-.75,.05,WHT)
        for i in range(13):bar(2,e*(X-.19),1.05+i*.50,ZF,.05,.38 if i%2 else .30,.24,.04,WHT)
    for y0,hh,o in((U-.34,.10,.05),(U-.22,.16,.09),(U-.08,.10,.14),(T-.06,.10,.06),(T+.05,.14,.11),(T+.17,.10,.19),(T+.255,.07,.27)):bar(2,0,y0,ZF,o/2,2*X+.02,hh,o+.02,WHT)
    bar(2,0,PF+.03,ZF,-.10,2*X+.04,.09,.36,WHT)
    n=8
    for i in range(n+1):   # the parapet: white posts, each with a turned knob on top, and a tile between
        x=-X+.22+(2*X-.44)*i/n;bar(2,x,(T+.29+PF)/2,ZF,.03,.34,PF-T-.29,.08,WHT);bar(2,x,PF+.10,ZF,-.10,.30,.07,.30,WHT)
        t.lathe([(0,0),(.10,0),(.055,.05),(.05,.08),(.13,.17),(.145,.25),(.11,.33),(.045,.39),(.07,.43),(.04,.50),(0,.52)],(x,PF+.13,ZF-.10),10,WHT)
        if i<n:tile(t,2,x+(2*X-.44)/n/2,(T+.29+PF)/2,ZF,.006,.34,i,1)
    BXX=[(a-.34,b+.34,lo-.42,hi+.56) for w,a,b,lo,hi,at in list(wins)+list(doors) if w==2 and at>ZF-.1]
    for j in range(13):   # small tiles among the bricks, set on their corners
        y=1.16+j*.47
        if U-.58<y<U+.20 or y>T-.25:continue
        for i in range(28):
            x=-6.36+i*.471+(.2355 if j%2 else 0)
            if x>6.42 or any(a<x<b and lo<y<hi for a,b,lo,hi in BXX):continue
            bar(2,x,y,ZF,.004,.135,.135,.012,CR,rz=pi/4);bar(2,x,y,ZF,.008,.090,.090,.012,(BL,GN)[(i+j)%5==0],rz=pi/4);bar(2,x,y,ZF,.012,.040,.040,.012,YE,rz=pi/4)
    def scroll(c,y,s,k):   # white plaster curl beside a window's crown
        for i in range(8):v=pi*(.1+.17*i);r=.105*s*(1-.07*i);bar(2,c+k*(r*cos(v)),y+r*sin(v),ZF,.05,.060*s,.060*s,.07,WHT,rz=v)
    def crown(c,y,W):
        bar(2,c,y+.06,ZF,.07,W+.44,.09,.14,WHT);bar(2,c,y+.13,ZF,.09,W+.54,.06,.20,WHT)
        for k in(-1,1):scroll(c+k*(W/2+.02),y+.26,1.15,-k)
        bar(2,c,y+.27,ZF,.05,.34,.24,.09,WHT);tile(t,2,c,y+.28,ZF,.095,.19,1);bar(2,c,y+.44,ZF,.055,.20,.10,.08,WHT);t.lathe([(0,0),(.06,.0),(.085,.06),(.04,.13),(0,.17)],(c,y+.48,ZF+.06),8,WHT)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;st=w==2 and at>ZF-.1;bk=w==0 and at<ZB+.1;t.sash(glass,w,a,b,lo,hi,at,1)
        for q in(a+.025,b-.025,c):bar(w,q,(lo+hi)/2,at,-.07,.05,hi-lo,.04,WOOD)
        for y in(lo+.025,hi-.025,lo+(hi-lo)*.70):bar(w,c,y,at,-.07,W,.05,.04,WOOD)
        m=WHT if st else QST
        bar(w,c,lo-.05,at,.04,W+.34,.10,.15,m)
        for e in(-1,1):bar(w,c+e*(W/2+.09),(lo+hi)/2,at,.018,.18,hi-lo,.06,m)
        bar(w,c,hi+.10,at,.022,W+.36,.20,.07,m)
        if st:crown(c,hi+.20,W)
        if (st or bk) and lo<U:   # the iron cage of a ground floor window
            d=.20;y0,y1=lo-.06,hi+.04;n=8
            for y in(y0,y0+.50,y1-.50,y1):bar(w,c,y,at,d,W+.16,.030,.026,IR);[bar(w,c+e*(W/2+.08),y,at,d/2,.026,.030,d,IR) for e in(-1,1)]
            for i in range(n+1):bar(w,a-.08+(W+.16)*i/n,(y0+y1)/2,at,d,.020,y1-y0,.020,IR)
            for e in(-1,1):t.lathe([(0,0),(.03,0),(.045,.04),(.02,.08),(0,.11)],t.pt(w,c+e*(W/2+.08),y1+.01,at,d),8,'brass')
        elif st or bk:irail(lambda ww,h,dd,p,mm,**k:B(ww,h,dd,p,mm,**k),True,at+(1 if w>1 else -1)*.10,a-.02,b+.02,lo-.03,.85)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a;bar(w,c,lo-.021,at,-.07,W+.02,.05,.20,QS2)
        if w==2 and abs(at-ZF)<.1 and lo<1:continue
        st=w==2 and at>ZF-.1;m=WHT if st else QST
        for e in(-1,1):bar(w,c+e*(W/2+.09),(lo+hi)/2,at,.018,.18,hi-lo,.06,m)
        bar(w,c,hi+.10,at,.022,W+.36,.20,.07,m)
        if st:crown(c,hi+.20,W)
    # the carriage door: a frame of gray stone with pilasters, a white crest with a large tile picture of flowers
    for e in(-1,1):
        bar(2,e*1.13,1.50,ZF,.05,.36,3.0,.12,QST);bar(2,e*1.13,.15,ZF,.07,.44,.30,.17,QS2);bar(2,e*1.13,2.90,ZF,.07,.44,.16,.17,QS2)
        for i in range(4):bar(2,e*1.13,.62+i*.60,ZF,.115,.20,.44,.02,QS2)
    bar(2,0,3.14,ZF,.06,2.66,.28,.14,QST);bar(2,0,3.32,ZF,.10,2.90,.09,.24,QS2)
    for e in(-1,1):   # lanterns beside it
        x=e*1.66;B(.03,.03,.30,(x,2.62,ZF+.15),IR);B(.20,.03,.20,(x,2.52,ZF+.29),IR);B(.15,.28,.15,(x,2.36,ZF+.29),'clear');B(.05,.17,.05,(x,2.33,ZF+.29),'white#ffe2a0');[B(.014,.30,.014,(x+i*.08,2.36,ZF+.29+j*.08),IR) for i in(-1,1) for j in(-1,1)];B(.20,.02,.20,(x,2.21,ZF+.29),IR);B(.11,.07,.11,(x,2.57,ZF+.29),IR)
    # the balconies: a stone slab on carved brackets, black iron rails with brass knobs
    for x0,x1 in((-6.35,-4.45),(-1.15,1.15),(4.45,6.35)):
        zb=9.28;B(x1-x0+.06,.12,zb-ZF,((x0+x1)/2,U-.075,(ZF+zb)/2),QS2);B(x1-x0-.10,.07,zb-ZF-.10,((x0+x1)/2,U-.17,(ZF+zb)/2-.05),QST)
        for x in(x0+.28,x1-.28):
            for i,(d,h) in enumerate(((.60,.10),(.48,.10),(.33,.11),(.18,.12))):B(.17,h,d,(x,U-.255-i*.105,ZF+d/2),QST)
        irail(B,True,zb-.05,x0+.03,x1-.03,U-.01,1.06);[irail(B,False,x,ZF+.02,zb-.05,U-.01,1.06) for x in(x0+.05,x1-.05)]
        for x in(x0+.05,x1-.05):t.lathe([(0,0),(.035,0),(.055,.05),(.055,.07),(.025,.115),(0,.13)],(x,U+1.05,zb-.05),10,'brass')
    # the garden front: yellow plaster between gray stone
    bar(0,0,U-.14,ZB,.03,2*X,.20,.07,QST);bar(0,0,.10,ZB,.03,2*X,.80,.07,QST) if 0 else [bar(0,(p+q)/2,.16,ZB,.03,q-p,.92,.07,QST) for p,q in((-X,-.30),(1.10,X))]
    bar(0,0,T-.02,ZB,.05,2*X,.16,.12,QST);B(2*X+.02,.09,.36,(0,PT+.02,ZB+.12),QS2)
    for e in(-1,1):B(.36,.09,RB-ZB-.2,(e*(X-.12),PT+.02,(ZB+RB)/2+.1),QS2);B(.36,.09,ZF-CF-.3 if e<0 else ZF-RB-.3,(e*(X-.12),PF+.02,(ZF+CF)/2 if e<0 else (ZF+RB)/2),QS2);B(.04,PT-PF,.30,(e*(X-.02),(PT+PF)/2,RB+.15),QS2) if 0 else None
    for al,at,a,b in((True,CB-.02,-X,SX+.2),(True,CF+.02,-X,SX+.2),(False,-X+.10,CB-.1,CF+.1),(False,SX+.02,CB-.1,CF+.1)):L=b-a;B(*((L+.06,.09,.34) if al else (.34,.09,L+.06)),((a+b)/2,TM+.03,at) if al else (at,TM+.03,(a+b)/2),QS2)
    B(WR-SX+.1,1.0,.14,((WR+SX)/2+.10,T+.50,RB+.02),WHT) if 0 else None
    irail(B,True,RB+.06,SX+.30,X-.26,T+.02,1.06)   # towards the lower roof in front of the terrace
    B(X-.26-SX-.16,.20,.18,((X-.10+SX)/2,T+.06,RB+.06),QS2)
    # the patio: the corridor above on stone brackets, its edge of gray stone, thin stone columns and a beam under the eaves
    E=[(True,OF,OL,CR_+.06,-1),(True,OB,OL,CR_+.06,1),(False,OL,OB,OF,1)]
    pts=set()
    for al,at,a,b,s in E:
        pt=lambda u,y,d:(u,y,at+s*d) if al else (at+s*d,y,u);L=b-a;S=lambda w,h,d,c,m:B(*((w,h,d) if al else (d,h,w)),c,m)
        S(L+.16,.24,.14,pt((a+b)/2-(.08 if al else 0),U-.13,.01),QS2);S(L+.20,.06,.20,pt((a+b)/2-(.08 if al else 0),U-.24,.03),QST)
        S(L+.16,.26,.20,pt((a+b)/2-(.08 if al else 0),T-.14,0),WOOD);S(L+.30,.16,.34,pt((a+b)/2-(.10 if al else 0),T+.07,.02),WHT);S(L+.36,.07,.44,pt((a+b)/2-(.10 if al else 0),T+.18,.04),'terra')
        n=4 if al else 3
        for i in range(n+1):pts.add((round(pt(a+L*i/n,0,0)[0],3),round(pt(a+L*i/n,0,0)[2],3)))
        u0=a+.11
        for i in range(n):p,q=a+L*i/n,a+L*(i+1)/n;irail(B,al,at,p+.08,q-.08,U,1.02)
    for x,z in pts:
        if x>CR_-.02:x=CR_-.05
        t.lathe([(0,0),(.12,0),(.12,.09),(.085,.13),(.10,.18),(.072,.24),(.062,H2-.62),(.085,H2-.60),(.085,H2-.57),(.065,H2-.54),(.12,H2-.42),(.12,H2-.38),(0,H2-.38)],(x,U,z),12,QST);B(.52,.10,.13,(x,T-.31,z),WOOD) if abs(z-OF)<.01 or abs(z-OB)<.01 else B(.13,.10,.52,(x,T-.31,z),WOOD)
    def brak(al,at,u,s,L):   # a bracket of three rounded steps, out of the wall
        for i,(d,h) in enumerate(((L,.15),(L*.70,.15),(L*.42,.16))):
            c=(u,U-.345-i*.15,at+s*d/2) if al else (at+s*d/2,U-.345-i*.15,u);B(*((.20,h,d) if al else (d,h,.20)),c,QST)
            e=(u,U-.345-i*.15-.02,at+s*d) if al else (at+s*d,U-.345-i*.15-.02,u);B(*((.20,.10,.10) if al else (.10,.10,.20)),e,QST,**(dict(rx=pi/4) if al else dict(rz=pi/4)))
    for u in(-1.55,1.35,2.72,3.80):brak(True,CF+.06,u,-1,CF-OF+.04)
    for u in(-1.55,.95,2.50,3.80):brak(True,CB-.06,u,1,OB-CB+.04)
    for u in(-3.15,-1.35,1.35,3.05):brak(False,CL-.06,u,1,OL-CL+.04)
    for y,x0,x1,z0,z1 in((U-.03,WL,WR,OF,WF),(U-.03,WL,WR,WB,OB),(U-.03,WL,OL,OB,OF),(T-.03,WL,WR,OF,WF),(T-.03,WL,WR,WB,OB),(T-.03,WL,OL,OB,OF)):   # under the corridors: brick on dark beams
        B(x1-x0,.05,z1-z0,((x0+x1)/2,y-.05,(z0+z1)/2),'terra');al=(x1-x0)>(z1-z0);L=max(x1-x0,z1-z0);n=round(L/.55)
        for i in range(n+1):
            u=(x0 if al else z0)+L*i/n
            B(*((.10,.14,z1-z0) if al else (x1-x0,.14,.10)),(min(max(u,x0+.05),x1-.05),y-.14,(z0+z1)/2) if al else ((x0+x1)/2,y-.14,min(max(u,z0+.05),z1-.05)),WOOD)
    dr=lambda w,at,y:[(a-.20,b+.20) for ww,a,b,lo,hi,p in doors if ww==w and abs(p-at)<.1 and abs(lo-y)<.5]
    for w,al,at,a,b in((2,True,WB,CL,CR_),(0,True,WF,CL,CR_),(3,False,WL,CB,CF),(1,False,WR,CB,CF)):   # a skirting of painted tiles round the corridor, a band of stone round the patio
        for y0,h in((0,.0),(U,.48)):
            if y0 and w==1:continue
            C=sorted(dr(w,at,y0));u=a
            for p,q in C+[(b,b)]:
                if min(p,b)-u>.15:
                    L=min(p,b)-u;c=(u+min(p,b))/2
                    if y0==0:bar(w,c,.35,at,.02,L,.72,.05,QST);bar(w,c,.73,at,.03,L,.05,.08,QS2)
                    else:
                        bar(w,c,U+.24,at,.008,L,.48,.016,CR);bar(w,c,U+.46,at,.014,L,.05,.02,BL);bar(w,c,U+.03,at,.014,L,.05,.02,BL);k=max(1,round(L/.40))
                        for i in range(k):tile(t,w,u+L*(i+.5)/k,U+.245,at,.018,.27,i+w,1)
                u=max(u,q)
    # the patio floor: gray slabs with lines of round stones, a drain in the middle
    zc=(OB+OF)/2;xc=(OL+CR_)/2
    for i in range(6):B(.10,.008,CF-CB-.1,(CL+.55+i*1.02,.003,(CB+CF)/2),'limest#6d6862')
    for i in range(7):B(CR_-CL-.1,.008,.10,((CL+CR_)/2,.0045,CB+.72+i*1.02),'limest#6d6862')
    from drain import grate,slot
    grate(t,B,.60,.010,-.15,.13)
    # the fountain at the right wall: a shell shaped tile niche, a basin of stone
    fz=-.15;fx=WR
    B(.10,1.90,1.50,(fx-.05,.95,fz),QS2);B(.14,.10,1.66,(fx-.07,1.95,fz),QST)
    for i in range(5):
        for j in range(5):tile(t,1,fz-.48+.24*i,.72+.24*j,fx,.104,.225,i*2+j,(i+j)%2)
    B(.16,.16,.16,(fx-.18,1.22,fz),QST,rx=pi/4);B(.14,.03,.03,(fx-.30,1.20,fz),'brass')
    for e in(-1,1):B(.86,.52,.13,(fx-.53,.26,fz+e*.685),QST);B(.92,.06,.19,(fx-.50,.55,fz+e*.685),QS2)
    B(.13,.52,1.50,(fx-.96,.26,fz),QST);B(.19,.06,1.56,(fx-.96,.55,fz),QS2);B(.80,.02,1.26,(fx-.50,.06,fz),BL);B(.80,.012,1.24,(fx-.50,.40,fz),'gloss#6fc4cf')
    for i in range(5):tile(t,1,fz-.56+.28*i,.27,fx-1.02,.010,.20,i,1)
    slot(B,fx-.895,.44,fz,pi/2,.18)
    # an eave drip and stone steps
    B(2.1,.28,1.0,(.40,-.02-.14,ZB-.50),QS2);B(1.8,.14,.32,(.40,GY+.07,ZB-1.16),QS2);B(2.3,.28,.80,(0,-.02-.14,ZF+.40),QS2);B(2.0,.14,.30,(0,GY+.07,ZF+.95),QS2)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    q=lambda n:RMS[IX[n]][2:6]
    for n in('taller','study','jard','guest','sala','main','com','kids','hut','zag','stair','coc','hall'):   # dark beams that carry a ceiling of brick
        r=IX[n];x0,x1,z0,z1=q(n);y=Y0[r]+HH[r];al=(x1-x0)>=(z1-z0) if n not in('stair','hall') else False;L=(x1-x0) if al else (z1-z0);k=round(L/.58);m=g((r,4),WOOD)
        if n in('stair','hall'):x0=-5.50 if n=='stair' else -5.50
        for i in range(k+1):
            u=min(max((x0 if al else z0)+L*i/k,(x0 if al else z0)+.05),(x1 if al else z1)-.05);vic.bx(m,WOOD,*((.12,.17,z1-z0) if al else (x1-x0,.17,.12)),(u,y-.085,(z0+z1)/2) if al else ((x0+x1)/2,y-.085,u))
    def tl(r,w,al,at,s,u,y,sz,k,turn):   # the painted tile again, for inside walls
        c=lambda d:(u,y,at+s*d) if al else (at+s*d,y,u);f=pi/4*turn
        for z,m,ss,rr in((.004,CR,sz,f),(.008,(BL,GN)[k%2],sz*.62,f+pi/4),(.012,CR if k%3 else YE,sz*.40,f),(.016,YE if k%3 else BL,sz*.20,f+pi/4)):vic.bx(g((r,w),m),m,*((ss,ss,.008) if al else (.008,ss,ss)),c(z),**(dict(rz=rr) if al else dict(rx=rr)))
    # every riser of the stair has its own row of tiles
    for nm,f0,run,n,y0,hh,x0,x1 in(('stair',FT,5.5,22,G,U-G,A+.06,-5.50-.10),('hall',FT2,5.05,19,U,T-U,A+.06,-5.50-.10)):
        r=IX[nm];rs=hh/n;k=7 if nm=='stair' else 5
        for i in range(n):
            z=f0-run*i/(n-1 if 0 else n)
            for j in range(k):tl(r,5,True,z+.001,1,x0+(x1-x0)*(j+.5)/k,y0+rs*(i+.5)-.012,min(rs*.80,(x1-x0)/k*.94),i,(i//1)%2)
    # bands of tile at shoulder height in the kitchen, the passage and the stair hall
    def band(n,ws,h,top):
        r=IX[n];x0,x1,z0,z1=q(n)
        for w in ws:
            al=w in(0,2);at={0:z0,1:x0,2:z1,3:x1}[w];s=1 if w<2 else -1;a,b=(x0,x1) if al else (z0,z1)
            C=sorted([(p-.16,q_+.16) for i,j,p,q_,h_ in DOORS if r in(i,j) and side(r,j if r==i else i)==w]+[(p-.14,q_+.14) for rr,ww,p,q_,lo,hi,_ in WIN if rr==r and ww==w and lo<h+.1]);u=a
            for p,q_ in C+[(b,b)]:
                if min(p,b)-u>.25:
                    L=min(p,b)-u;k=max(1,round(L/.20));d=L/k
                    for i in range(k):
                        for j in range(top):tl(r,w,al,at,s,u+d*(i+.5),Y0[r]+h-.10-.20*j,min(d,.20)*.97,i+j,(i+j)%2)
                u=max(u,q_)
    band('coc',(0,1,2,3),1.62,4);band('zag',(1,3),1.20,2);band('stair',(0,2,3),1.20,1)
    for n in('laun','bathg','mech','bathm','bathu'):
        r=IX[n];x0,x1,z0,z1=q(n)
        for w in range(4):al=w in(0,2);put(r,w,(x1-x0) if al else (z1-z0),.06,.030,(x0+x1)/2 if al else (z0+z1)/2,HH[r]-.03,.015)
def side(i,j):   # on which wall of room i room j lies
    a,b=ROOMS[i][2:6],ROOMS[j][2:6];d=[abs(a[2]-b[3]),abs(a[0]-b[1]),abs(b[2]-a[3]),abs(b[0]-a[1])];return int(np.argmin(d))
PV={'ext.0':(.62,.30,.22),'ext.1':(.90,.72,.40),'ext.2':(.62,.36,.26)}
REG=dict(n='Mexican courtyard house',model='Mexican courtyard house',style='Puebla',look=8,after='villa',heat='AC',tp="[('bt_wood',None)]",ent=['zag',0,7.4,0],
 note='A front of thin red bricks and painted tiles, with white plaster like sugar icing round the windows. Behind the wide door lies a patio with a fountain. Up the tiled stair, a corridor on stone brackets leads round to the living room, the bedrooms and the kitchen.',
 hs=dict(sky='sky2',yr=1780,sz='Large',d='A courtyard house like the old town houses of Puebla, Mexico. The front is red brick set with painted tiles. A wide entry passage leads to a patio with a wall fountain; a stair with painted tiles on every step climbs to a corridor on stone brackets, a living room with balconies over the street, a tiled kitchen and bedrooms. On top there is a studio and a roof terrace.'),
 lot="""n='Mexican courtyard house',D=19.2,gy=.30,dx=9.9,px=0,front=(0,10.0),drive=(-1.5,1.4),ground='lawn',yard='pueb',lab=11.8,letter='mblack',
  body=[(-7.14,7.14,-9.20,9.10)],flat=[(-1.35,1.35,9.06,9.50)],step=[(-1.0,1.0,9.50,9.96,-.02,-.30),(-.5,1.3,-10.30,-9.96,-.30,-.02)],low=[],
  path=[(0,11.2),(0,9.6)],back=[],wstep=[(-1.05,1.05,9.45,10.0)],edge=[(-7.16,7.16,-9.22,9.12),(-1.35,1.35,9.06,9.96),(-.70,1.50,-10.34,-9.16)],
  lamps=[(-1.66,9.4,2.36,.6),(1.66,9.4,2.36,.6)],park=[]""",
 yard="('binga',7.6,-6.6,P/2),('binre',7.6,-5.8,P/2),('binco',7.6,-5.0,P/2),('gmetr',7.3,-2.0,P/2),('acout',5.6,-9.6,P)")
