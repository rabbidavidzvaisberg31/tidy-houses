"""An Andalusian house round a patio, from the old streets of Seville and Cordoba, about 1890: a white front with iron window cages and one balcony, a tiled entry passage with an iron gate, a patio with marble columns on all four sides and open galleries above, a stair with painted tiles, a lookout room and a roof terrace. Our own design in the manner of such houses."""
import numpy as np,make as K,vic
from math import pi,sin,cos,sqrt,atan2
from ext import *
from arches import fill
from tashk import pbox,ceil_
G,U,T=0,3.95,7.35;H1,H2,HM=3.6,3.05,2.9;GY=-.30;WOOD='oak#5e3d26';MB='limest#f6efe2';OCR='gloss#c98f3c';IR='black'
TER=(.56,.36,.26);STO=(.70,.66,.58);WHT=(.84,.82,.76);OAK_=(.40,.26,.17)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,ZB_,ZF_=-7.0,7.0,-8.3,8.4;GX,GB,GF=3.94,-4.14,3.94;CX,CB,CF=2.40,-2.60,2.40;SX=4.06   # the house inside, the galleries' outer line, the open patio, the rooms at the sides
gal=lambda k,n,y,h:[R('gf'+k,n+', front',-GX,GX,CF+.14,GF,TER,pi,y,h),R('gb'+k,n+', back',-GX,GX,GB,CB-.14,TER,0,y,h),R('gl'+k,n+', left',-GX,-CX-.14,CB,CF,TER,-pi/2,y,h),R('gr'+k,n+', right',CX+.14,GX,CB,CF,TER,pi/2,y,h)]
ROOMS=[R('zag','Entry passage',-1.1,1.1,GF+.12,ZF_,STO,pi),R('kit','Kitchen',A,-1.22,GF+.12,ZF_,TER,.4),R('study','Music and reading room',1.22,B_,GF+.12,ZF_,OAK_,-.4),
 R('stair','Stair hall',A,-SX,GB,GF,TER,0),R('laun','Laundry and pantry',SX,B_,GB,-1.42,TER,-.4),R('bathg','Bathroom',SX,B_,-1.30,1.20,WHT,-pi/2),R('mech','Pump and storage room',SX,B_,1.32,GF,TER,pi),
 R('salon','Cool living room',A,2.6,ZB_,GB-.12,TER,0),R('din','Dining room',2.72,B_,ZB_,GB-.12,TER,0),
 R('hall','Upstairs hall',A,-SX,GB,GF,TER,0,U,H2),R('main','Main bedroom',A,.60,GF+.12,ZF_,OAK_,pi,U,H2),R('two','Second bedroom',.72,B_,GF+.12,ZF_,OAK_,pi,U,H2),R('bathu','Upstairs bathroom',SX,B_,GB,-.70,WHT,-pi/2,U,H2),R('sew','Sewing room',SX,B_,-.58,GF,TER,-pi/2,U,H2),
 R('win','Winter living room',A,1.0,ZB_,GB-.12,OAK_,0,U,H2),R('three','Guest bedroom',1.12,B_,ZB_,GB-.12,OAK_,0,U,H2),R('mir','Lookout room',A,-SX,GB,GF,TER,0,T,HM),
 R('front','Doorstep',-1.1,1.1,ZF_+.14,9.2,STO,0,G,3.0),R('court','Patio',-CX,CX,CB,CF,STO,0,G,3.3),*gal('','Gallery',G,H1),R('back','Garden steps',-5.1,-3.5,-9.4,ZB_-.14,STO,pi,G,3.0),
 *gal('u','Upper gallery',U,H2),R('balc','Balcony',-3.7,-1.3,ZF_+.14,9.22,STO,0,U,H2),
 R('azb','Roof terrace, back',A,B_,ZB_,GB-.14,TER,pi,T,3.0),R('azg','Roof terrace by the patio',-GX,B_,GB,CB-.14,TER,0,T,3.0),R('azl','Roof terrace, left',-GX,-CX-.14,CB,CF,TER,0,T,3.0),R('azr','Roof terrace, right',CX+.14,B_,CB,CF,TER,0,T,3.0),R('azf','Roof terrace, front',-GX,B_,CF+.14,GF-.14,TER,0,T,3.0)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['front'];D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi:(IX[r],w,c-b/2,c+b/2,lo,hi,1)
NA=3;bays=lambda a,b:[(a+(b-a)*i/NA,a+(b-a)*(i+1)/NA) for i in range(NA)]
DOORS=[D_('zag','front',-.72,.72,2.75),D_('zag','gf',-.80,.80,2.75),D_('zag','kit',5.3,6.2,2.2),D_('zag','study',5.3,6.2,2.2),D_('kit','gf',-3.4,-2.4,2.3),D_('study','gf',2.3,3.3,2.3),D_('stair','gf',2.74,3.74,2.3),D_('stair','gb',-3.94,-2.94,2.3),
 D_('laun','gb',-3.94,-3.04,2.2),D_('bathg','gr',-.45,.45,2.1),D_('mech','gr',1.48,2.32,2.1),D_('salon','gb',-1.75,-.05,2.6),D_('salon','din',-7.0,-5.6,2.4),D_('din','gb',2.86,3.80,2.3),D_('salon','back',-4.85,-3.75,2.4),
 D_('hall','gfu',2.74,3.74,2.25),D_('hall','gbu',-3.94,-2.94,2.25),D_('main','gfu',-1.6,-.6,2.25),D_('two','gfu',1.2,2.1,2.25),D_('main','balc',-3.05,-1.95,2.35),D_('sew','gfu',2.74,3.64,2.15),D_('bathu','gbu',-3.94,-3.08,2.1),D_('win','gbu',-2.2,-1.0,2.3),D_('three','gbu',2.3,3.2,2.2),
 D_('mir','azb',-5.35,-4.35,2.2),D_('mir','azl',-.6,.6,2.3)]
WIN=[W_('kit',2,-5.4,1.1,.75,2.75),W_('kit',2,-3.0,1.1,.75,2.75),W_('study',2,3.0,1.1,.75,2.75),W_('study',2,5.4,1.1,.75,2.75),W_('salon',0,-1.9,1.1,.75,2.6),W_('salon',0,.9,1.1,.75,2.6),W_('din',0,4.9,1.3,.75,2.6),
 W_('laun',1,-2.2,.7,1.4,2.3),W_('bathg',1,.85,.5,1.6,2.3),W_('kit',0,-1.75,.7,1.0,2.3),W_('stair',3,-1.6,.9,1.0,2.3),W_('stair',3,1.0,.9,1.0,2.3),
 W_('main',2,-5.6,1.0,.55,2.35),W_('two',2,2.5,1.0,.55,2.35),W_('two',2,5.4,1.0,.55,2.35),W_('win',0,-5.5,1.1,.7,2.35),W_('win',0,-2.4,1.1,.7,2.35),W_('three',0,2.6,1.0,.7,2.35),W_('three',0,5.4,1.0,.7,2.35),
 W_('hall',3,-1.4,.9,.8,2.25),W_('hall',3,.9,.9,.8,2.25),W_('bathu',1,-1.5,.6,1.3,2.2),W_('sew',1,.4,.9,.8,2.25),W_('sew',1,1.75,.7,.8,2.25),
 W_('mir',3,-2.3,1.2,.85,2.35),W_('mir',3,1.7,1.2,.85,2.35),W_('mir',0,-6.2,.9,.85,2.35)]
ring=lambda c,k,h:[D_(c,'gf'+k,*q,h) for q in bays(-CX,CX)]+[D_(c,'gb'+k,*q,h) for q in bays(-CX,CX)]+[D_(c,'gl'+k,*q,h) for q in bays(CB,CF)]+[D_(c,'gr'+k,*q,h) for q in bays(CB,CF)]
turn=lambda k,h:[D_('gf'+k,'gl'+k,-GX,-CX-.16,h),D_('gf'+k,'gr'+k,CX+.16,GX,h),D_('gb'+k,'gl'+k,-GX,-CX-.16,h),D_('gb'+k,'gr'+k,CX+.16,GX,h)]
FT,FT2=2.55,2.45   # where the flights begin
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='andal',rail='black',midrail=False,ground=1,gy=GY,lot=[0,0,10,12],path=[0,0,10],foot=[0,0,7.2,9],rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},
 way=ring('court','',3.0)+turn('',3.3)+turn('u',2.9)+[D_('azb','azg',-GX+.02,B_-.02,2.8),D_('azg','azl',-GX,-CX-.16,2.8),D_('azg','azr',CX+.16,B_-.02,2.8),D_('azf','azl',-GX,-CX-.16,2.8),D_('azf','azr',CX+.16,B_-.02,2.8)],bare=[],sky=[],
 stairs=[dict(a=IX['stair'],b=IX['hall'],x0=A,x1=-5.88,z0=FT-5.50,z1=FT,ax=1,s=-1,n=22,well=[A,-5.88,FT-5.50,FT-.35],mt='terra',main=1,frame='white#f4ecdc'),
  dict(a=IX['hall'],b=IX['mir'],x0=A,x1=-5.88,z0=FT2-5.05,z1=FT2,ax=1,s=-1,n=19,well=[A,-5.88,FT2-5.05,FT2-.35],mt='terra',main=1,stack=1,frame='white#f4ecdc')])
X=7.14;ZB,ZF=ZB_-.14,ZF_+.14;PT=T+1.08;WX=GX+.06;YH=T+1.55;TM=T+HM+.22   # outer faces; the parapet; the walls round the galleries; the front roof's high edge; the lookout's top
BLU,YEL,GRN,CRM=(.24,.44,.86),(.96,.76,.34),(.34,.68,.48),(.97,.95,.89)
rnd_=lambda a,b,y1:(lambda u,c=(a+b)/2,r=(b-a)/2:y1-r+sqrt(max(0,r*r-(u-c)**2)))   # a half circle whose top is at y1
def dado(sm,W,L,al,at,s,a,b,cuts,y0,h=1.22,k=.0):   # painted tiles on the lower wall: framed panels, a star in each
    """al: the wall runs along x; at: its face; s: the way it faces; cuts: doorways (a,b)."""
    S_=sorted((p-.16,q+.16) for p,q in cuts);u=a;o=[]
    for p,q in S_+[(b,b)]:
        if min(p,b)-u>.12:o.append((u,min(p,b)))
        u=max(u,q)
    pt=lambda u,y,d:(u,y,at+s*d) if al else (at+s*d,y,u);P=lambda w,hh,u,y,d,c,q=0:pbox(sm,*((w,hh,.005) if al else (.005,hh,w)),pt(u,y,d),c,**(dict(rz=q) if al else dict(rx=q)))
    for p,q in o:
        L_=q-p;P(L_,h,(p+q)/2,y0+h/2,.004,CRM);P(L_,.10,(p+q)/2,y0+h-.05,.008,BLU);P(L_,.035,(p+q)/2,y0+h-.13,.008,YEL);P(L_,.12,(p+q)/2,y0+.06,.008,BLU)
        n=max(1,round(L_/.62));w=L_/n;hh=h-.32;m=min(w,hh)*.62
        for i in range(n):
            c=p+w*(i+.5);y=y0+.14+hh/2;c1,c2=(BLU,GRN) if i%2 else (GRN,BLU)
            for z in(0,pi/4):P(m,m,c,y,.008+.003*(z>0),c1,z)
            P(m*.70,m*.70,c,y,.014,YEL,pi/4);P(m*.44,m*.44,c,y,.018,CRM);P(m*.26,m*.26,c,y,.022,c2,pi/4)
            for e in(-1,1):
                for g_ in(-1,1):P(.12,.12,c+e*w/2*.86,y+g_*hh/2*.84,.008,YEL,pi/4)
            if i:P(.03,hh,p+w*i,y,.008,BLU)
def column(t,x,y,z,h,r=.115,mat=MB,n=16):   # a slender marble column with a plain ringed capital and a square block on it
    t.lathe([(0,0),(r*1.75,0),(r*1.75,.09),(r*1.30,.12),(r*1.50,.17),(r*1.12,.23),(r,.27),(r*.86,h-.40),(r*1.10,h-.38),(r*1.10,h-.35),(r*.90,h-.33),(r*.92,h-.27),(r*1.45,h-.16),(r*1.5,h-.13),(0,h-.13)],(x,y,z),n,mat);t.B(r*3.5,.13,r*3.5,(x,y+h-.065,z),mat);t.B(r*3.7,.05,r*3.7,(x,y+.025,z),mat)
def arcade(t,g,EXT,al,at,a,b,n,y0,sp,top,ytop,mat,th=.24,skip_ends=False,cm=MB,r=.115,trim=OCR,s=1,dy=0.):   # a row of round arches on columns; s: the way the open side lies
    pt=lambda u,y,d:(u,y,at+s*d) if al else (at+s*d,y,u);w=(b-a)/n
    for i in range(n):
        p,q=a+w*i,a+w*(i+1);e=r*1.55;f=rnd_(p+e,q-e,top);fill(g(EXT,mat),mat,al,at+th/2,at-th/2,p+e,q-e,ytop,f,13)
        N_=11;c=(p+q)/2;rr=(q-p)/2-e;yc=top-rr
        if trim:
            for j in range(N_):v=pi*(j+.5)/N_;R_=rr+.055;t.B(*((pi*R_/N_+.012,.10,.03) if al else (.03,.10,pi*R_/N_+.012)),pt(c+R_*cos(v),yc+R_*sin(v),th/2+.008),trim,**(dict(rz=v-pi/2) if al else dict(rx=-(v-pi/2))))
    for i in range(0 if not skip_ends else 1,n+1 if not skip_ends else n):
        u=a+w*i;column(t,*pt(u,y0,0),y0+sp-y0,r,cm);y1=y0+sp;ww=r*3.1;t.B(*((ww,ytop-y1,th) if al else (th,ytop-y1,ww)),pt(u,(y1+ytop)/2,0),mat)
def irail(B,al,at,a,b,y,h=1.05,step=.115,mat=IR,top_=WOOD):   # an iron rail with a ring in every third space
    pt=lambda u,yy:(u,yy,at) if al else (at,yy,u);L=b-a;S=lambda w,hh,d,c,m,**k:B(*((w,hh,d) if al else (d,hh,w)),c,m,**k)
    S(L,.045,.07,pt((a+b)/2,y+h-.022),top_);S(L,.022,.026,pt((a+b)/2,y+.10),mat);S(L,.018,.022,pt((a+b)/2,y+h-.17),mat);n=max(2,round(L/step))
    for i in range(1,n):S(.014,h-.12,.014,pt(a+L*i/n,y+.05+h/2-.02),mat)
    for i in range(n):
        if i%2==0:S(.058,.058,.012,pt(a+L*(i+.5)/n,y+h-.105),mat,**(dict(rz=pi/4) if al else dict(rx=pi/4)))
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;y=-.02
    W(2,0,-X,X,GY,T+.06,ZF);W(0,0,-X,X,GY,PT,ZB)
    for w,x in((1,-X),(3,X)):W(w,0,ZB,GF+.02,GY,PT,x);W(w,0,GF+.02,ZF,GY,T+.06,x);W(w,0,GF+.02,ZF,T+.06,YH,x,[(0,YH-T-.06),(ZF-GF-.02,YH-T-.06),(0,0)])
    for a,b in((y,U-.10),(U-.02,T-.10)):W(2,1,-WX,WX,a,b,GB-.06);W(0,1,-WX,WX,a,b,GF+.06);W(3,1,GB-.06,GF+.06,a,b,-WX);W(1,1,GB-.06,GF+.06,a,b,WX)
    # the lookout room on the roof; the wall behind the terrace where the front roof begins
    W(3,1,GB-.14,GF+.02,T-.12,TM,-SX+.12);W(0,1,-X,-SX+.12,T-.12,TM,GB-.14);W(1,0,GB-.14,GF+.02,PT,TM,-X);W(2,1,-X,-SX+.12,YH-.3,TM,GF+.02);W(0,1,-SX+.10,X,T-.12,YH,GF-.12)
    I=.20;W(2,1,-X,X,T,PT,ZB+I);W(1,1,ZB,GF,T,PT,X-I);W(3,1,ZB,GB-.1,T,PT,-X+I)
    d=hypot(ZF+.42-GF+.30,YH-T+.02);sl=(YH+.10-(T+.02))/(ZF+.42-(GF-.30));s.slope((-X-.02,YH+.10,GF-.30),(1,0,0),2*X+.04,(0,-(YH+.10-T-.02),ZF+.42-GF+.30),d,(0,1,sl))
    s.hip(-X-.12,-SX+.12+.38,GB-.14-.38,GF+.02+.38,TM-.02,.40)
def hypot(a,b):return sqrt(a*a+b*b)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;sm=g(EXT,'stain');CR_='skin'
    # the street and the garden front: ocher bands, a cornice, a plinth
    for w,at,ye in((2,ZF,T-.02),(0,ZB,PT)):
        [(bar(w,(p+q)/2,.20,at,.02,q-p,.90,.05,OCR),bar(w,(p+q)/2,.68,at,.035,q-p,.06,.07,OCR)) for p,q in (((-X,-1.16),(1.16,X)) if w==2 else ((-X,-4.99),(-3.61,X)))];bar(w,0,U-.16,at,.02,2*X,.16,.05,OCR);bar(w,0,U-.06,at,.035,2*X,.05,.08,OCR);bar(w,0,ye-.10,at,.05,2*X,.16,.12,OCR);bar(w,0,ye-.20,at,.03,2*X,.06,.07,OCR)
        for u in(-X+.16,X-.16):bar(w,u,(ye+.7)/2,at,.015,.32,ye-.7-.2,.04,OCR)
    B(2*X,.09,.34,(0,PT+.02,ZB+.10),OCR);B(.34,.09,GF-ZB-.2,(X-.10,PT+.02,(ZB+GF)/2),OCR);B(.34,.09,GB-ZB-.3,(-X+.10,PT+.02,(ZB+GB)/2-.1),OCR)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;st=(w==2 and at>ZF-.1);bk=w==0 and at<ZB+.1;t.sash(glass,w,a,b,lo,hi,at,1)
        for q in(a+.025,b-.025,c):bar(w,q,(lo+hi)/2,at,-.07,.05,hi-lo,.04,WOOD)
        for y in(lo+.025,hi-.025,lo+(hi-lo)*.68):bar(w,c,y,at,-.07,W,.05,.04,WOOD)
        bar(w,c,lo-.04,at,.03,W+.20,.07,.12,MB if not(st or bk) else OCR)
        if st or bk:
            for e in(-1,1):bar(w,c+e*(W/2+.07),(lo+hi)/2,at,.015,.14,hi-lo,.05,OCR)
            bar(w,c,hi+.09,at,.02,W+.36,.18,.06,OCR)
        if (st or bk) and lo<U:   # the iron cage in front of a ground floor window
            d=.24;y0,y1=lo-.10,hi+.06;n=9
            for y in(y0,y0+.52,y1-.42,y1):
                bar(w,c,y,at,d,W+.24,.030,.026,IR);[bar(w,c+e*(W/2+.12),y,at,d/2,.026,.030,d,IR) for e in(-1,1)]
            for i in range(n+1):bar(w,a-.12+(W+.24)*i/n,(y0+y1)/2,at,d,.018,y1-y0,.018,IR)
            for i in range(n):
                if i%2:bar(w,a-.12+(W+.24)*(i+.5)/n,y1-.21,at,d,.11,.11,.012,IR,rz=pi/4);bar(w,a-.12+(W+.24)*(i+.5)/n,y0+.26,at,d,.11,.11,.012,IR,rz=pi/4)
            bar(w,c,y1+.05,at,d/2,W+.34,.05,d+.10,OCR)
        elif st or bk:irail(lambda ww,h,dd,p,m,**k:B(ww,h,dd,p,m,**k),True,at+(1 if w>1 else -1)*.10,a-.04,b+.04,lo-.05,.95)
        elif at>0 and False:pass
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a;bar(w,c,lo-.021,at,-.07,W+.02,.05,.20,MB);tr=OCR if abs(at)>8 else WOOD
        for e in(-1,1):bar(w,c+e*(W/2+.07),(lo+hi)/2,at,.012,.14,hi-lo,.05,tr)
        bar(w,c,hi+.08,at,.014,W+.28,.16,.055,tr)
    # the front door's stone frame, a tile panel and two lanterns; the balcony over it on scrolled brackets
    for e in(-1,1):bar(2,e*1.02,1.45,ZF,.04,.28,2.9,.10,MB);bar(2,e*1.02,2.98,ZF,.06,.36,.14,.14,MB);bar(2,e*1.02,.10,ZF,.05,.34,.24,.13,MB)
    bar(2,0,3.14,ZF,.05,2.44,.20,.12,MB);bar(2,0,3.27,ZF,.08,2.64,.07,.20,MB);B(2.3,.28,.80,(0,-.02-.14,ZF+.40),MB)
    for x in(-1.55,1.55):B(.03,.03,.26,(x,2.55,ZF+.13),IR);B(.18,.03,.18,(x,2.44,ZF+.25),IR);B(.14,.26,.14,(x,2.29,ZF+.25),'clear');B(.05,.16,.05,(x,2.26,ZF+.25),'white#ffe2a0');[B(.014,.28,.014,(x+i*.075,2.29,ZF+.25+j*.075),IR) for i in(-1,1) for j in(-1,1)];B(.18,.02,.18,(x,2.15,ZF+.25),IR);B(.10,.06,.10,(x,2.48,ZF+.25),IR)
    x0,x1=-3.72,-1.28;zb=9.24;B(x1-x0,.12,zb-ZF,((x0+x1)/2,U-.075,(ZF+zb)/2),MB);[B(.10,.24,.52,(x,U-.25,ZF+.27),IR) for x in(x0+.25,(x0+x1)/2,x1-.25)]
    irail(B,True,zb-.05,x0+.03,x1-.03,U-.01,1.06);[irail(B,False,x,ZF+.02,zb-.05,U-.01,1.06) for x in(x0+.05,x1-.05)]
    # the patio: marble columns and round arches on all four sides, open galleries with iron rails above
    xm,zf,zb=CX+.07,CF+.07,CB-.07
    for y0,sp,top,yt in((0,2.30,2.98,U-.24),(U,1.92,2.52,T-.24)):
        sp_=sp
        for al,at,a,b,s in((True,zf,-xm,xm,-1),(True,zb,-xm,xm,1),(False,-xm,zb,zf,1),(False,xm,zb,zf,-1)):arcade(t,g,EXT,al,at,a,b,NA,y0,sp_,y0+top,yt,CR_,.24,not al,MB,.115 if y0==0 else .10,OCR,s)
        for al,at,a,b,s in((True,zf,-xm,xm,-1),(True,zb,-xm,xm,1),(False,-xm,zb,zf,1),(False,xm,zb,zf,-1)):
            pt=lambda u,y,d:(u,y,at+s*d) if al else (at+s*d,y,u);L=b-a+.30
            B(*((L,.34,.26) if al else (.26,.34,L)),pt((a+b)/2,yt+.09,0),CR_);B(*((L-.30,.09,.10) if al else (.10,.09,L-.30)),pt((a+b)/2,yt+.24,.15),OCR);B(*((L-.30,.05,.06) if al else (.06,.05,L-.30)),pt((a+b)/2,yt+.02,.13),OCR)
            if y0:
                w_=(b-a)/NA
                for i in range(NA):irail(B,al,at,a+w_*i+.13,a+w_*(i+1)-.13,U)
    for y,yy in((H1+.02,U-.03),(U+H2+.02,T-.03)):   # ceilings of the galleries: a board over dark beams
        for x0,x1,z0,z1 in((-WX,WX,CF,GF+.06),(-WX,WX,GB-.06,CB),(-WX,-CX,CB,CF),(CX,WX,CB,CF)):
            B(x1-x0,yy-y-.10,z1-z0,((x0+x1)/2,(y+.10+yy)/2,(z0+z1)/2),'plast');al=(x1-x0)>(z1-z0);n=round(max(x1-x0,z1-z0)/.62)
            for i in range(n+1):
                u=(x0 if al else z0)+max(x1-x0,z1-z0)*i/n
                if al:B(.09,.14,z1-z0,(min(max(u,x0+.05),x1-.05),y+.05,(z0+z1)/2),WOOD)
                else:B(x1-x0,.14,.09,((x0+x1)/2,y+.05,min(max(u,z0+.05),z1-.05)),WOOD)
    for y in(0,U,T):   # stone strips under the arches and where one floor ends and the next begins
        for at in(zf,zb):B(2*GX+.02,.012,.17,(0,y-.006,at),MB)
        for at in(-xm,xm):B(.17,.012,CF-CB,(at,y-.006,(CB+CF)/2),MB)
    B(2*X-.5,.012,.17,(0,T-.006,GB-.07),MB)
    # painted tiles round the galleries on the ground floor
    dr=lambda w,at:[(a-.02,b+.02) for ww,a,b,lo,hi,p in doors if ww==w and abs(p-at)<.1 and lo<1]
    for w,al,at,s,a,b in((2,True,GB-.06,1,-GX,GX),(0,True,GF+.06,-1,-GX,GX),(3,False,-WX,1,GB,GF),(1,False,WX,-1,GB,GF)):
        C=dr(w,at);y_=1.22;wl=[(p,q) for ww,p,q,lo,hi,pp in wins if ww==w and abs(pp-at)<.1 and lo<1.2];dado(sm,None,None,al,at,s,a,b,C,0,.92 if wl else y_)
    # the patio floor: a star of colored stone round the basin
    B(2*CX-.10,.008,CF-CB-.10,(0,.002,(CB+CF)/2),'limest#e6dcc6');[B(2.30,.010,2.30,(0,.006+.003*i,(CB+CF)/2),('limest#8a5a48','limest#5f7078')[i],ry=i*pi/4) for i in(0,1)];B(1.7,.012,1.7,(0,.013,(CB+CF)/2),'limest#efe6d2')
    cz=(CB+CF)/2;t.lathe([(0,.0),(.86,.0),(.86,.30),(.92,.34),(.92,.42),(.78,.42),(.74,.34),(.70,.16),(0,.16)],(0,.012,cz),8,'limest#efe2c8');t.lathe([(0,.30),(.74,.30),(.74,.33),(0,.33)],(0,.012,cz),8,'gloss#6fb9bd')
    t.lathe([(0,.16),(.16,.16),(.10,.26),(.075,.60),(.12,.72),(.40,.86),(.43,.92),(.38,.92),(.12,.80),(0,.80)],(0,.012,cz),16,MB);t.lathe([(0,.80),(.05,.80),(.035,1.02),(.06,1.06),(0,1.10)],(0,.012,cz),10,MB);t.lathe([(.385,.90),(0,.90)],(0,.012,cz),16,'gloss#6fb9bd')
    from drain import grate,slot
    slot(B,0,.385,cz-.688,0,.16);slot(B,0,.385,cz+.688,pi,.16);grate(t,B,0,.019,cz+1.02,.10)
    # roof: a parapet round the opening over the patio, copings, a chimney with a tiled cap
    for al,at,a,b,s in((True,zf,-xm,xm,-1),(True,zb,-xm,xm,1),(False,-xm,zb,zf,1),(False,xm,zb,zf,-1)):
        L=b-a;B(*((L+.14,1.02,.14) if al else (.14,1.02,L-.14)),((a+b)/2,T+.51,at) if al else (at,T+.51,(a+b)/2),CR_);B(*((L+.24,.07,.24) if al else (.24,.07,L-.24)),((a+b)/2,T+1.05,at) if al else (at,T+1.05,(a+b)/2),OCR)
    for x in(-3.2,):B(.62,1.9,.52,(x,T+1.3,6.6),CR_);B(.74,.08,.64,(x,T+2.28,6.6),OCR);[B(.10,.26,.10,(x+i*.22,T+2.44,6.6+j*.17),CR_) for i in(-1,1) for j in(-1,1)];B(.80,.06,.70,(x,T+2.60,6.6),'terra')
    # steps to the garden
    B(1.7,.28,1.0,(-4.3,-.02-.14,ZB-.50),MB);B(1.5,.14,.32,(-4.3,GY+.07,ZB-1.16),MB);B(1.7,.14,.30,(0,GY+.07,ZF+.95),MB)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    q=lambda n:RMS[IX[n]][2:6]
    for n in('zag','kit','study','salon','din','main','two','win','three','sew','mir'):   # dark beams under white boards
        r=IX[n];x0,x1,z0,z1=q(n);y=Y0[r]+HH[r];al=(x1-x0)>=(z1-z0);L=max(x1-x0,z1-z0);k=round(L/.66);m=g((r,4),WOOD)
        for i in range(k+1):
            u=min(max((x0 if al else z0)+L*i/k,(x0 if al else z0)+.05),(x1 if al else z1)-.05);vic.bx(m,WOOD,*((.11,.16,z1-z0) if al else (x1-x0,.16,.11)),(u,y-.08,(z0+z1)/2) if al else ((x0+x1)/2,y-.08,u))
    # painted tiles in the passage, the stair hall and the dining room
    for n,ws in(('zag',(0,1,2,3)),('stair',(0,2,3)),('din',(0,1,2,3))):
        r=IX[n];x0,x1,z0,z1=q(n)
        for w in ws:
            al=w in(0,2);at={0:z0,1:x0,2:z1,3:x1}[w];s=1 if w<2 else -1;a,b=(x0,x1) if al else (z0,z1)
            C=[(p-.12,q_+.12) for i,j,p,q_,h in DOORS if r in(i,j) and side(r,j if r==i else i)==w];lo=[lo for rr,ww,p,q_,lo,hi,_ in WIN if rr==r and ww==w];dado(g((r,w),'stain'),None,None,al,at,s,a,b,C,Y0[r],min([1.22]+[l-.10 for l in lo]))
    for n in('laun','bathg','mech','hall','bathu','stair'):
        r=IX[n];x0,x1,z0,z1=q(n)
        for w in range(4):al=w in(0,2);put(r,w,(x1-x0) if al else (z1-z0),.06,.030,(x0+x1)/2 if al else (z0+z1)/2,HH[r]-.03,.015)
def side(i,j):   # on which wall of room i room j lies
    a,b=ROOMS[i][2:6],ROOMS[j][2:6];d=[abs(a[2]-b[3]),abs(a[0]-b[1]),abs(b[2]-a[3]),abs(b[0]-a[1])];return int(np.argmin(d))
PV={'ext.0':(.93,.91,.86),'ext.1':(.93,.91,.86),'ext.2':(.66,.38,.26)}
REG=dict(n='Andalusian patio house',model='Andalusian patio house',style='Andalusian',look=8,after='villa',heat='AC',tp="[('bt_wood',None)]",ent=['zag',0,7.4,0],
 note='From the street there is little to see: a white wall, window cages of iron, a balcony. Walk through the tiled passage and past the gate, and the house opens round a patio with marble columns, a fountain and flowerpots. All the rooms get their light from here.',
 hs=dict(sky='sky2',yr=1890,sz='Large',d='A house from the old streets of Seville and Córdoba, Spain. A tiled entry passage leads to a patio with marble columns, a fountain and open galleries on all four sides. There is a cool living room downstairs and a warm one upstairs, a stair with painted tiles, a lookout room and a roof terrace that runs round the opening of the patio.'),
 lot="""n='Andalusian patio house',D=19.2,gy=.30,dx=9.9,px=0,front=(0,10.0),drive=(-1.5,1.4),ground='lawn',yard='andal',lab=11.8,letter='mblack',
  body=[(-7.14,7.14,-8.80,8.90)],flat=[(-1.15,1.15,8.86,9.34)],step=[(-.85,.85,9.34,9.80,-.02,-.30),(-5.05,-3.55,-9.75,-9.42,-.30,-.02)],low=[],
  path=[(0,11.2),(0,9.6)],back=[],wstep=[(-.9,.9,9.3,9.85)],edge=[(-7.16,7.16,-8.82,8.92),(-1.15,1.15,8.86,9.80),(-5.15,-3.45,-9.80,-8.76)],
  lamps=[(-1.55,8.95,2.3,.6),(1.55,8.95,2.3,.6)],park=[]""",
 yard="('binga',7.6,-6.6,P/2),('binre',7.6,-5.8,P/2),('binco',7.6,-5.0,P/2),('gmetr',7.3,-2.0,P/2),('acout',5.6,-9.2,P)")
