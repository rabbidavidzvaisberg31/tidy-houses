"""A tube house (nha ong) in Hanoi, Vietnam, about 1995: one room wide, three rooms deep and four floors high, wall to wall with its neighbors. In the middle the stairs climb beside an open shaft under a skylight, which brings light and air to the rooms without windows. Balconies in front, a garden on the roof. Our own design in the manner of the time; it copies no house."""
import numpy as np,make as K,vic
from math import pi,sin,cos
from ext import *
G,U,V,Q=0,3.5,6.7,9.9;H1,H2,H4=3.2,2.9,2.6;GY=-.15;WOOD='walnut';BLOCKS=True
TIL=(.70,.62,.50);GRA=(.62,.58,.54);WOD=(.55,.36,.22);TER=(.66,.40,.28);CON=(.60,.59,.56)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_=-2.16,2.16;ZF,ZB=8.4,-8.4;X=2.30;S0,S1=-.78,-.90;M=3.10;F0,F1=3.22,8.26;ZM=.84   # inner side walls; planes of front and back; stair hall and the slot beside it
ROOMS=[R('hall','Front room',A,B_,F0,F1,TIL,pi),R('stair','Stairwell under the skylight',S0,B_,-M,M,GRA,0),R('bathg','Bathroom',A,S1,ZM+.12,M,TIL,.4),R('mech','Pump and storage room',A,S1,-M,ZM,CON,.4),R('kitchen','Kitchen and dining room',A,B_,-F1,-F0,TIL,0),
 R('hallu','Stairwell, Level 2',S0,B_,-M,M,GRA,0,U,H2),R('main','Main bedroom',A,B_,F0,F1,WOD,pi,U,H2),R('dress','Dressing room',A,S1,ZM+.12,M,WOD,.4,U,H2),R('bathm','Bathroom',A,S1,-M,ZM,TIL,.4,U,H2),R('gran','Grandparents’ room',A,B_,-F1,-F0,WOD,0,U,H2),
 R('hallv','Stairwell, Level 3',S0,B_,-M,M,GRA,0,V,H2),R('kids','Children’s room',A,B_,F0,F1,WOD,pi,V,H2),R('closet','Closet',A,S1,ZM+.12,M,WOD,.4,V,H2),R('bathv','Bathroom',A,S1,-M,ZM,TIL,.4,V,H2),R('study','Study and music room',A,B_,-F1,-F0,WOD,0,V,H2),
 R('hallw','Top of the stairs',S0,B_,-M,M,GRA,0,Q,H4),R('tools','Garden tools',A,S1,ZM+.12,M,CON,.4,Q,H4),R('laun','Laundry',A,S1,-M,ZM,TIL,.4,Q,H4),
 R('porch','Front step',A,B_,8.41,9.60,GRA,pi,G,2.9),R('balm','Balcony',A,B_,8.41,9.50,TER,pi,U,2.6),R('balk','Upper balcony',A,B_,8.41,9.50,TER,pi,V,2.6),R('garden','Roof garden',A,B_,3.25,8.24,TER,pi,Q,2.6),R('dry','Drying terrace',A,B_,-8.24,-3.25,TER,0,Q,2.6),R('yard','Back court',A,B_,-9.9,-8.41,GRA,0,G,2.6)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['porch'];D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi,n=2:(IX[r],w,c-b/2,c+b/2,lo,hi,n)
DOORS=[D_('hall','porch',-1.32,1.32,2.45),D_('hall','stair',-.55,1.05,2.5),D_('stair','bathg',1.7,2.5,2.1),D_('stair','mech',-1.3,-.5,2.1),D_('stair','kitchen',-.55,1.05,2.5),D_('kitchen','yard',-1.95,-1.05,2.15),
 D_('hallu','main',-.62,.26,2.1),D_('main','dress',-1.92,-1.12,2.1),D_('hallu','bathm',-.2,.6,2.1),D_('hallu','gran',-.62,.26,2.1),D_('main','balm',-.68,.68,2.3),
 D_('hallv','kids',-.62,.26,2.1),D_('kids','closet',-1.92,-1.12,2.1),D_('hallv','bathv',-.2,.6,2.1),D_('hallv','study',-.62,.26,2.1),D_('kids','balk',-.68,.68,2.3),
 D_('hallw','garden',-.62,.30,2.1),D_('hallw','dry',-.62,.30,2.1),D_('hallw','laun',-.2,.6,2.1),D_('tools','garden',-1.92,-1.12,2.05)]
WIN=[W_('kitchen',0,.75,1.7,1.10,2.35)]+[W_(r,2,s*1.50,.84,.80,2.30) for r in('main','kids') for s in(-1,1)]+[W_(r,0,s*1.02,1.25,.85,2.30) for r in('gran','study') for s in(-1,1)]+[W_('hallw',2,1.30,1.1,.75,2.10),W_('hallw',0,1.30,1.1,.75,2.10)]
SX=1.21;Z0,Z1=-2.0,2.0;WL=[.16,B_,Z0,Z1];SKY=(.20,2.12,-2.0,2.0)
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='hanoi',midrail=False,rail='walnut',ground=1,gy=GY,lot=[0,0,6,16],path=[0,0,13],foot=[0,0,2.4,8.5],rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},bare=[],sky=[(IX['hallw'],*SKY)],
 stairs=[dict(a=IX[a],b=IX[b],x0=SX,x1=B_,z0=Z0,z1=Z1,ax=1,s=-1,n=n,well=WL,rail=1,wide=1,flip=1,frame='black',mt='terra') for a,b,n in(('stair','hallu',17),('hallu','hallv',16),('hallv','hallw',16))])
R1=Q-.02;RT=Q+H4+.18;PP=Q+1.10;ZR=3.24;I=.16   # the terraces; the roof over the top of the stairs; the tops of the terrace walls
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,at in((2,ZF),(0,ZB)):
        W(w,3,-X,X,GY,-.04,at);W(w,0,-X,X,-.04,Q+.30 if w==2 else PP,at)
        W(w,0,-X,X,Q-.1,RT+.22,ZR if w==2 else -ZR)
    for w,at in((1,-X),(3,X)):
        W(w,3,ZB,ZF,GY,-.04,at);W(w,1,ZB,ZF,-.04,Q-.04,at);W(w,1,ZB,-ZR,Q-.04,PP,at);W(w,1,ZR,ZF,Q-.04,PP,at);W(w,1,-ZR,ZR,Q-.04,RT+.22,at)
    q=lambda x0,x1,z0,z1,y:s.slope((x0,y,z0),(1,0,0),x1-x0,(0,0,1),z1-z0,(0,1,0))
    q(-X+I,X-I,-ZR+I,ZR-I,RT);PL[-1][9].append((SKY[0]-.06+X-I,SKY[1]+.06+X-I,SKY[2]-.06+ZR-I,SKY[3]+.06+ZR-I))
    for a,b,y,at in((-ZR+I,ZR-I,RT+.22,None),):   # the low walls round the roof, seen from inside
        W(3,1,a,b,RT-.02,y,-X+I);W(1,1,a,b,RT-.02,y,X-I);W(2,1,-X+I,X-I,RT-.02,y,-ZR+I);W(0,1,-X+I,X-I,RT-.02,y,ZR-I)
    for a,b in((ZB+I,-ZR),(ZR,ZF-I)):W(3,1,a,b,R1,PP,-X+I);W(1,1,a,b,R1,PP,X-I)
    W(2,1,-X+I,X-I,R1,PP,ZB+I)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;P='white';SH='gloss#3f7a62';IR='black';RD='gloss#8c4a30';ST='limest#ded2bc'
    # windows: a wooden frame, shutters of slats folded back, a small ledge above that keeps the rain off
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;up=lo>Q;t.sash(glass,w,a,b,lo,hi,at)
        bar(w,c,m,at,-.066,.055,hi-lo,.045,SH)
        for q in(a+.02,b-.02):bar(w,q,m,at,-.066,.045,hi-lo,.045,SH)
        for y in(lo+.02,hi-.02,lo+(hi-lo)*.72):bar(w,c,y,at,-.066,W,.045,.045,SH)
        bar(w,c,lo-.04,at,.05,W+.20,.07,.16,ST);bar(w,c,hi+.10,at,.13,W+.24,.07,.30,P);bar(w,c,hi+.045,at,.02,W+.16,.07,.05,P)
        for i in range(max(3,round(W/.13))):bar(w,a+W*(i+.5)/max(3,round(W/.13)),m,at,.0,.014,hi-lo,.014,IR)   # upright iron bars
        for y in(lo+.10,m,hi-.10):bar(w,c,y,at,.004,W,.018,.018,IR)
        if up:continue
        for e in(-1,1):
            sw=min(W/2-.01,.40 if w==2 else .56);u=(b if e>0 else a)+e*(sw/2+.02)
            if abs(u)+sw/2>X-.01:sw=X-.02-abs((b if e>0 else a))-.02;u=(b if e>0 else a)+e*(sw/2+.02)
            if w==2 and abs(u)<1.0:sw=.34;u=(b if e>0 else a)+e*(sw/2+.02)
            if sw<.10:continue
            for q in(u-sw/2+.025,u+sw/2-.025):bar(w,q,m,at,.035,.05,hi-lo,.04,SH)
            for y in(lo+.03,m,hi-.03):bar(w,u,y,at,.035,sw,.06,.04,SH)
            n=round((hi-lo)/.075)
            for i in range(n):bar(w,u,lo+(hi-lo)*(i+.5)/n,at,.035,sw-.08,.012,.045,SH,rx=(.5 if w==2 else -.5))
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a
        if at not in(ZF,ZB):bar(w,c,lo-.021,at,-.06,W+.02,.05,.14,ST);bar(w,c,hi+.05,at,.02,W+.16,.08,.05,P);[bar(w,q,(lo+hi)/2,at,.014,.08,hi-lo,.04,P) for q in(a-.04,b+.04)];continue
        bar(w,c,lo-.021,at,-.06,W+.02,.05,.16,ST)
        for q in(a-.05,b+.05):bar(w,q,(lo+hi)/2,at,.016,.10,hi-lo,.05,P)
        bar(w,c,hi+.05,at,.02,W+.22,.10,.06,P)
        if lo<1 and w==2:   # over the wide front door: a row of pierced blocks that lets the air through
            y0,y1=2.62,3.06;n=9;cw=(2*1.62)/n
            B(2*1.62+.12,.05,.05,(0,y0-.02,at+.025),P);B(2*1.62+.12,.05,.05,(0,y1+.02,at+.025),P)
            for i in range(n):
                x=-1.62+cw*(i+.5);B(cw-.03,y1-y0-.03,.012,(x,(y0+y1)/2,at+.006),'black')
                for e in(-1,1):B(.045,y1-y0,.05,(x+e*(cw/2-.005),(y0+y1)/2,at+.025),P);B(np.hypot(cw,y1-y0)-.05,.035,.04,(x,(y0+y1)/2,at+.028),P,rz=e*np.arctan2(y1-y0,cw))
            for e in(-1,1):   # the folding steel gate, pushed aside
                for k in range(5):B(.03,2.44,.10,(e*(1.50+.052*k),1.23,at+.075),SH);k<4 and [B(.05,.02,.02,(e*(1.526+.052*k),y,at+.075+(.03 if k%2 else -.03)),IR) for y in(.5,1.3,2.1)]
                B(.34,.05,.14,(e*1.62,2.48,at+.08),IR)
    # belts at the floors, corner strips, a molded edge at the top of the front
    for y in(U,V,Q):
        for w,at in((2,ZF),(0,ZB)):bar(w,0,y-.14,at,.02,2*X-.01,.20,.05,P);bar(w,0,y-.03,at,.035,2*X-.01,.05,.08,P)
    for w,at in((2,ZF),(0,ZB)):
        for x in(-X+.09,X-.09):bar(w,x,(Q-.25)/2,at,.012,.17,Q-.25,.035,P)
    # balconies: a thick slab with a rounded edge, brackets, a railing of flat iron with circles and scrolls
    def rail(p,q,y,h=1.05,mt=IR):
        p,q=np.array(p,float),np.array(q,float);d=q-p;L=np.hypot(*d);al=abs(d[0])>abs(d[1]);at_=lambda u,yy:(p[0]+d[0]*u/L,y+yy,p[1]+d[1]*u/L)
        def b_(u,yy,w,hh,dd=.018,m=mt,**k):B(*((w,hh,dd) if al else (dd,hh,w)),at_(u,yy),m,**k)
        b_(L/2,h,L,.05,.075,RD);b_(L/2,h-.13,L,.022);b_(L/2,.10,L,.028)
        n=max(2,round(L/.52));cw=L/n
        for i in range(n+1):b_(i*cw,h/2,.030,h,.030)
        for i in range(n):
            u=(i+.5)*cw
            for e in(-1,1):b_(u+e*cw*.30,(h-.13+.10)/2,.014,h-.23,.014)
            for yc,r in((.30,.088),(h-.13-.088-.012,.088)):
                C=np.array([at_(u+r*cos(v),yc+r*sin(v)) for v in np.linspace(0,2*pi,13)]);K.tube(g(EXT,mt),mt,C,.008,5)
            for e in(-1,1):   # an S on each side of the middle
                P_=[(u+e*(.02+.055*sin(v*pi)),.40+(h-.13-.62)*v) for v in np.linspace(0,1,7)];K.tube(g(EXT,mt),mt,np.array([at_(a_,b2) for a_,b2 in P_]),.007,5)
        b_
    for y in(U,V):
        B(4.42,.20,1.14,(0,y-.135,ZF+.57),P);B(4.48,.06,1.19,(0,y-.24,ZF+.585),P);B(4.36,.03,1.10,(0,y-.022,ZF+.56),'terra')
        for x in(-1.9,-.95,.95,1.9):
            for k in range(4):B(.14,.075,.62-.15*k,(x,y-.305-.072*k,ZF+(.62-.15*k)/2),P)
        for p,q in(((-2.17,ZF+.03),(-2.17,9.50)),((-2.17,9.50),(2.17,9.50)),((2.17,9.50),(2.17,ZF+.03))):rail(p,q,y)
    # the terrace on the roof: turned posts of cast stone along the street, a trellis of pipes for the climbers
    y=Q+.27;B(2*X+.10,.10,.34,(0,y,ZF-.07),P);B(2*X+.14,.09,.36,(0,PP+.02,ZF-.07),P);B(2*X,.30,.02,(0,Q+.12,ZF-I-.01),P)
    for x in(-X+.13,-.78,.78,X-.13):B(.24,PP-y,.24,(x,(PP+y)/2,ZF-.08),P)
    for a,b in((-X+.25,-.90),(-.66,.66),(.90,X-.25)):
        n=round((b-a)/.19)
        for i in range(n):t.lathe([(0,0),(.055,0),(.055,.05),(.032,.09),(.060,.24),(.062,.32),(.030,.50),(.045,.56),(.055,.60),(.055,PP-y-.05-.02),(0,PP-y-.05-.02)],(a+(b-a)*(i+.5)/n,y+.05,ZF-.08),9,P)
    for x in(-1.95,0,1.95):
        for z in(4.0,7.9):B(.05,2.35,.05,(x,Q+1.175,z),SH)
        B(.05,.05,4.5,(x,Q+2.37,5.95),SH)
    for i in range(9):B(4.1,.03,.03,(0,Q+2.41,3.8+4.3*i/8),SH)
    for x in(-X+I/2,X-I/2):
        for z0,z1 in((ZB+.0,-ZR),(ZR,ZF-.24)):B(I+.06,.06,z1-z0,(x,PP+.02,(z0+z1)/2),P)
    B(2*X+.06,.06,I+.06,(0,PP+.02,ZB+I/2),P)
    for x in(-X+I/2,X-I/2):B(I+.05,.05,2*ZR+.05,(x,RT+.24,0),P)
    for z in(-ZR+I/2,ZR-I/2):B(2*X+.05,.05,I+.05,(0,RT+.24,z),P)
    # over the drying terrace: a light roof of ribbed steel on posts
    sl=.10;zc=(-ZR-8.3)/2;L_=8.3-ZR;B(4.5,.02,L_*1.01,(0,Q+2.36,zc),'#c3c9cb',rx=-sl)
    for i in range(9):B(.03,.05,L_*1.01,(-2.2+.55*i,Q+2.375,zc),'#c3c9cb',rx=-sl)
    for x in(-2.05,2.05):B(.06,2.12,.06,(x,Q+1.06,-8.1),SH);B(.05,.08,L_-.1,(x,Q+2.31,zc),SH,rx=-sl)
    for z in(-8.1,-5.8,-3.5):B(4.2,.06,.05,(0,Q+2.33+(z-zc)*sl,z),SH)
    # the skylight: a curb and a glass ridge
    x0,x1,z0,z1=SKY;yc=RT+.34;lo=Q+H4+.02;xm=(x0+x1)/2;hw=(x1-x0)/2+.10;rg=.36
    for q in(-1,1):B(.10,yc-lo,z1-z0+.2,((x1 if q>0 else x0)+q*.06,(yc+lo)/2,0),P);B(x1-x0+.2,yc-lo,.10,(xm,(yc+lo)/2,(z1 if q>0 else z0)+q*.06),P)
    import gyre;from shapely.geometry import box as bx_;gyre.flat(g(EXT,'#5b5446'),'#5b5446',bx_(x0,z0,x1,z1),lo+.02)   # seen from the sky only: the dim stairwell under the glass
    n=5
    for q in(1,-1):
        for i in range(n):
            a,b=z0-.1+(z1-z0+.2)*i/n,z0-.1+(z1-z0+.2)*(i+1)/n;c=[(xm,yc+rg,a),(xm,yc+rg,b),(xm+q*hw,yc,b),(xm+q*hw,yc,a)];glass.append(('q',c if q<0 else c[::-1]))
        for i in range(n+1):B(np.hypot(hw,rg),.045,.045,(xm+q*hw/2,yc+rg/2+.02,z0-.1+(z1-z0+.2)*i/n),SH,rz=-q*np.arctan(rg/hw))
        B(.06,.08,z1-z0+.3,(xm+q*hw,yc,0),SH)
    B(.07,.07,z1-z0+.3,(xm,yc+rg+.02,0),SH)
    for z,q in((z0-.10,-1),(z1+.10,1)):
        for i in range(6):f=(i+.5)/6;h=rg*(1-abs(2*f-1));B(2*hw/6+.002,h,.04,(xm-hw+2*hw*f,yc+h/2,z),SH)
    # the water tank of shining steel, lying on its frame, and the sun-heated tank beside it
    def tank(x,y,z,r,L,al=0,mt='steel'):
        P_,F,U_=K.lathe([(0,-L/2-.07),(r*.55,-L/2-.05),(r*.92,-L/2),(r,-L/2+.02),(r,L/2-.02),(r*.92,L/2),(r*.55,L/2+.05),(0,L/2+.07)],22);P_=np.array(P_);V_=np.stack([P_[:,1],P_[:,0],P_[:,2]],1) if not al else np.stack([P_[:,0],P_[:,2],P_[:,1]],1);g(EXT,mt).add(mt,V_+np.array([x,y,z]),F[:,::-1] if 1 else F,U_)
    tank(-1.12,RT+1.02,-1.45,.42,1.25)
    for x in(-1.55,-.69):
        for z in(-1.78,-1.12):B(.05,.62,.05,(x,RT+.31,z),SH)
        B(.05,.05,.71,(x,RT+.62,-1.45),SH)
    for z in(-1.78,-1.12):B(.91,.05,.05,(-1.12,RT+.62,z),SH)
    B(.045,.75,.045,(-.42,RT+.37,-1.45),P);B(.32,.045,.045,(-.56,RT+.74,-1.45),P)
    tank(-1.12,RT+.95,1.30,.17,1.35,mt='white');an=.62
    for i in range(9):   # glass pipes that catch the sun
        K.tube(g(EXT,'black'),'black',np.array([(-1.66+.135*i,RT+.86,1.42),(-1.66+.135*i,RT+.10,2.55)]),.024,7)
    for x in(-1.72,-.52):B(.04,np.hypot(.78,1.16),.04,(x,RT+.46,1.99),'alu',rx=-np.arctan2(1.16,.78));B(.04,.80,.04,(x,RT+.40,1.30),'alu')
    B(1.24,.04,.05,(-1.12,RT+.09,2.56),'alu')
    # the back court: walls round it, higher than a person, with a cap
    for w_,h_,d_,c_ in((.14,2.2,1.42,(-X+.07,1.1+GY/2,-9.14)),(.14,2.2,1.42,(X-.07,1.1+GY/2,-9.14)),(2*X,2.2,.14,(0,1.1+GY/2,-9.97))):B(w_,h_-GY,d_,c_,'limest#d9cdb4');B(w_+.06,.06,d_+.06,(c_[0],2.2+.02,c_[2]),P)
    B(4.32,.05,1.38,(0,-.03,-9.21),'stonec')
    # the front step: one wide stone, sloped at the side so that a motorbike rolls in
    B(4.44,.07,1.20,(0,-.036,9.0),'stonec');B(4.44,.10,.10,(0,-.10,9.62),'stonec');B(1.0,.03,.62,(-1.4,-.085,9.90),'concr',rx=.235)
    # rain pipes down the front and the back, each in its corner
    for at,q in((ZF,1),(ZB,-1)):B(.075,Q-.2,.075,(X-.24,(Q-.2)/2,at+q*.075),P);[B(.12,.03,.11,(X-.24,y_,at+q*.07),P) for y_ in(1.2,2.9,4.6,6.2,8.0)]
    for x,at,yy in((1.60 if 0 else -1.62,ZF,2.30),):pass
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    # the stairwell keeps its light: a ledge for plants at the foot of the shaft
    r=IX['stair'];m=g((r,5),'gloss#efe6d2');vic.bx(m,'gloss#efe6d2',.86,.14,.10,(.63,.07,1.05));vic.bx(m,'gloss#efe6d2',.86,.14,.10,(.63,.07,-1.65));vic.bx(m,'gloss#efe6d2',.10,.14,2.8,(.25,.07,-.30));vic.bx(m,'gloss#efe6d2',.10,.14,2.8,(1.01,.07,-.30));vic.bx(g((r,5),'pebble'),'pebble',.68,.09,2.62,(.63,.045,-.30))
    import flight
    for q in('hallu','hallv','hallw'):   # iron railings round the open shaft on every floor
        r=IX[q];y=Y0[r];g5=lambda r_,mt:g((r_[0] if isinstance(r_,tuple) else r_,5),mt)
        flight.gallery(g5,'hanoi',r,Z0-.03,Z1+.045,y,.13,0,-1,H=.90);flight.gallery(g5,'hanoi',r,.13,SX-(.045 if q=='hallw' else -.02),y,Z1+.045,1,1,H=.90);flight.gallery(g5,'hanoi',r,.13,SX+.045,y,Z0-.03,1,-1,H=.90)   # the stairs bring the piece at their own front
        vic.bx(g((r,5),'stonef#b9a58e'),'stonef#b9a58e',B_-SX-.01,.030,.07,((SX+B_)/2,y-.0125,Z0-.030))   # the edge of the floor at the top step
        for w,d,c in((.05,Z1-Z0+.05,(.16,y-.30,(Z0+Z1)/2)),(B_-.16,.05,((B_+.16)/2,y-.30,Z0)),(B_-.16,.05,((B_+.16)/2,y-.30,Z1))):vic.bx(g((r,5),'white'),'white',w,.05,d,c)   # a plaster bead under the edge of the shaft
    for q in('hall','main','kids','study','gran'):   # a plaster cove and a rose in the middle of the ceiling
        r=IX[q];x0,x1,z0,z1=ROOMS[r][2:6];y=Y0[r]+HH[r];m=g((r,4),'white')
        for w,h,d,c in((x1-x0-.01,.07,.09,((x0+x1)/2,y-.035,z0+.045)),(x1-x0-.01,.07,.09,((x0+x1)/2,y-.035,z1-.045)),(.09,.07,z1-z0-.01,(x0+.045,y-.035,(z0+z1)/2)),(.09,.07,z1-z0-.01,(x1-.045,y-.035,(z0+z1)/2))):vic.bx(m,'white',w,h,d,c)
REG=dict(n='Vietnamese tube house',model='Tube house, Hanoi',style='Hanoi tube house',look=2,after='tokyo',heat='AC',tp="[('bt_porc',None)]",ent=['hall',0,7.2,0],
 note='Tube houses are a single room wide and reach far back from the street. The stairwell under a skylight brings daylight to the middle.',
 hs=dict(sky='sky2',yr=1995,sz='Medium',d='One room wide, four floors high. Motorbikes and a sofa share the front room, the kitchen looks onto a small court, and the stairs climb beside an open shaft full of plants and daylight. Balconies face the street, and there is a garden on the roof.',f='SML'),
 lot="""n='Vietnamese tube house',D=20.2,gy=.15,dx=5.2,px=0,front=(0,10.2),drive=(-1.6,1.4),ground='lawn',yard='hanoi',lab=14.4,letter='mblack',
  body=[(-2.30,2.30,-8.4,8.4)],flat=[(-2.2,2.2,8.3,9.65),(-2.2,2.2,-9.94,-8.3)],step=[],low=[(-2.30,-2.12,-9.98,-8.3,0,2.2),(2.12,2.30,-9.98,-8.3,0,2.2),(-2.30,2.30,-10.04,-9.86,0,2.2)],
  path=[(0,10.1),(0,9.0)],back=[],wstep=[(-2.2,2.2,9.5,10.25)],edge=[(-2.30,2.30,-10.05,9.66)],
  lamps=[(-1.62,8.55,2.3,.6)],park=[('mot_scoot',5.2,1.2,'#3f7a86',pi*0,.0)]""",
 yard="[]")
PV={'ext.0':(.90,.78,.48),'ext.1':(.78,.75,.68),'ext.2':(.62,.60,.56),'ext.3':(.55,.52,.48),'trenc':(.25,.48,.38)}
