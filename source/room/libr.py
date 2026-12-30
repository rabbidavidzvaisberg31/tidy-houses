"""A public library in New York as it might have been built in 1912, under the city's building code of 1899: a palace of brick and limestone round a reading hall two stories high, with galleries of books on all four sides, rolling ladders and a glass ridge in the roof. Our own design; it copies no library."""
import numpy as np,make as K,vic,spiral,vault,arches
from math import pi,sin,cos,tan,asin,sqrt
from ext import *
OAK=(.46,.33,.20);CRK=(.52,.38,.25);MAR=(.68,.66,.62);TIL=(.66,.64,.60);STO=(.54,.52,.48);G=0;BLOCKS=True;WOOD='oak';GY=-.75
H1,H2=3.75,3.4;U=4.10;LD=U/2;YB=-3.65;HB=3.25;LB=YB/2;TOPR=U+H2;HV=9.5   # floors, the landing halfway, the basement, the crown of the reading hall
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
X=13.0;ZF,ZB=8.6,-9.6;HX=6.6;HZ0,HZ1=-4.0,4.48;ZC=(HZ0+HZ1)/2
MW,SW=1.215,2.435;SZ0,SZ1=ZB,-6.32          # the grand stair: half the middle flight, half the whole; its two ends
LX,LZ=-3.53,-7.29                          # the elevator
EX0,EX1=-11.70,-8.72;E0,E1,E2,E3=-6.62,-5.42,-5.30,-4.12   # the enclosed stair: the ends of its flights, its two halves
cell=lambda i,y,h:R(i,'Elevator',LX-.97,LX+.97,LZ-.97,LZ+.97,OAK,0,y,h)
B2=-6.6;WX=-13.0
ROOMS=[R('vest','Entrance hall',-2.6,2.6,4.6,ZF,MAR,0),R('hall','Great reading hall',-HX,HX,HZ0,HZ1,CRK,0,G,HV),R('news','Newspaper and magazine room',-X,-2.72,4.6,ZF,CRK,.5),R('child','Children’s library',2.72,X,4.6,ZF,CRK,-.5),
 R('story','Story circle',8.52,X,0,4.48,CRK,-.3),R('nook','Secret reading nook',6.72,8.40,0,4.48,OAK,pi),R('fict','Fiction room',-X,-6.72,HZ0,HZ1,CRK,.5),R('cat','Card catalog and reference',6.72,X,HZ0,-.12,CRK,-.5),R('maps','Map and travel room',6.72,X,-8.28,-4.12,CRK,-.5),
 R('exr','Side stair',6.72,X,ZB,-8.40,TIL,-pi/2),R('sf','Stair hall',-HX,HX,-6.20,-4.12,MAR,pi),R('stair','Grand stair',-SW-.005,SW+.005,SZ0,SZ1,MAR,pi,G,TOPR),R('ld','Window landing',-SW-.005,SW+.005,-11.40,-9.72,MAR,pi,LD,TOPR-LD),
 R('bath','Bathrooms',2.56,HX,ZB,SZ1,TIL,-.4),cell('c1',G,H1),R('jan','Janitor’s closet',-HX,-4.62,ZB,SZ1,TIL,.3),R('pl','Side hall',-8.60,-6.72,E0,E3,TIL,.4),R('sent','Staff entrance',-8.60,-6.72,ZB,-6.74,TIL,pi),R('work','Book workroom',WX,-8.72,ZB,-6.74,CRK,.5),
 R('es','Back stair',EX0,EX1,E0,E3,TIL,pi/2,YB,TOPR-YB),R('hl0','Lower half landing',WX,-11.82,E0,E3,TIL,pi/2,LB,3.50),R('hl1','Upper half landing',WX,-11.82,E0,E3,TIL,pi/2,LD,TOPR-LD),
 R('uh','Upper stair hall',-HX,HX,-6.20,-4.12,CRK,pi,U,H2),R('gaf','Art gallery',-HX,HX,4.6,ZF,CRK,0,U,H2),R('gal','History gallery',-8.60,-6.72,E0,ZF,CRK,.4,U,H2),R('gar','Science gallery',6.72,8.60,-6.20,ZF,CRK,-.4,U,H2),
 R('mus','Music room',-X,-8.72,HZ0,HZ1,CRK,.5,U,H2),R('stu','Quiet study',-X,-8.72,4.6,ZF,CRK,.5,U,H2),R('rare','Rare books room',8.72,X,4.6,ZF,OAK,-.5,U,H2),R('star','Star room',8.72,X,.02,HZ1,CRK,-.5,U,H2),R('loc','Local history room',8.72,X,-6.20,-.10,CRK,-.5,U,H2),
 R('off','Librarian’s office',-X,-6.72,ZB,-6.74,OAK,.5,U,H2),R('staff','Staff lounge',6.72,X,ZB,SZ1,CRK,-.5,U,H2),R('bathu','Upstairs bathrooms',2.56,HX,ZB,SZ1,TIL,-.4,U,H2),cell('c2',U,H2),R('sup','Supply closet',-HX,-4.62,ZB,SZ1,TIL,.3,U,H2),
 R('porch','Front steps',-2.3,2.3,ZF+.16,10.15,STO,.1,G,3.6),R('sporch','Children’s entrance',X+.16,14.55,4.70,6.40,STO,.1,G,3.0),R('bstep','Staff steps',-8.50,-6.80,-10.95,ZB-.16,STO,pi,G,2.8),R('rstep','Side steps',X+.16,14.40,-9.60,-8.40,STO,-pi/2,G,2.8)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['porch'];r_=IX.get
d=lambda a,b,p,q,h:(r_(a),r_(b),p,q,h)
c_=lambda c,w=1.25:(round(c-w/2,3),round(c+w/2,3))
AX=[5.46,7.66,9.86,12.06];A7=[-5.46,-3.64,-1.82,0,1.82,3.64,5.46];TH=[-2.60,.24,3.08]   # the middles of the windows
DOORS=[d('vest','porch',-.95,.95,2.55),d('vest','news',5.70,7.50,2.55),d('vest','child',5.70,7.50,2.55),d('news','fict',-10.65,-9.05,2.45),d('hall','nook',1.785,2.695,2.09),d('nook','story',1.80,2.68,2.05),d('cat','maps',11.60,12.55,2.15),d('maps','exr',12.0,12.9,2.10),d('maps','sf',-5.70,-4.70,2.30),
 d('sf','c1',LX-.46,LX+.46,2.12),d('sf','jan',-6.20,-5.40,2.10),d('sf','bath',4.10,5.0,2.10),d('sf','pl',-5.70,-4.75,2.15),d('pl','fict',-8.15,-7.20,2.15),d('pl','sent',-8.15,-7.20,2.15),d('sent','work',-8.75,-7.85,2.15),
 d('sent','bstep',-8.15,-7.20,2.20),d('exr','rstep',-9.47,-8.55,2.20),d('child','sporch',4.95,6.15,2.35),
 d('gal','mus',-.46,.94,2.30),d('gal','stu',6.10,7.0,2.15),d('gal','off',-8.15,-7.20,2.15),d('gar','rare',6.10,7.0,2.15),d('gar','star',1.75,2.75,2.20),d('gar','loc',-3.70,-2.70,2.20),d('gar','staff',7.20,8.10,2.15),d('uh','bathu',4.10,5.0,2.10),d('uh','c2',LX-.46,LX+.46,2.12),d('uh','sup',-6.20,-5.40,2.10)]
w_=lambda n,w,a,b,lo,hi,k=1:(r_(n),w,a,b,lo,hi,k)
WIN=[w_('news',2,*c_(-a),.95,3.35) for a in [3.64]+AX]+[w_('child',2,*c_(a),.95,3.35) for a in [3.64]+AX]+[w_('vest',2,-.95,.95,2.66,3.52)]
WIN+=[w_('news',1,*c_(a,.80),.95,3.35,1) for a in(5.25,7.95)]+[w_('fict',1,*c_(a),1.55,3.35) for a in TH]+[w_('work',1,*c_(-8.17,1.0),1.05,3.10),w_('work',0,*c_(-12.06,1.0),1.05,3.10),w_('work',0,*c_(-9.86,1.0),1.05,3.10),w_('hl1',1,*c_(-5.37,1.0),.70,3.0)]
WIN+=[w_('child',3,*c_(7.45),.95,3.35),w_('story',3,*c_(2.24,1.15),.75,2.35),w_('cat',3,*c_(-2.60),1.10,3.35),w_('maps',3,*c_(-5.44),1.10,3.35),w_('maps',3,*c_(-7.30),1.10,3.35),w_('exr',0,*c_(9.86,1.0),1.75,3.10)]
WIN+=[w_('bath',0,*c_(a,.62),2.0,3.0) for a in(3.64,5.46)]+[w_('jan',0,*c_(-5.46,.62),2.0,3.0),w_('ld',0,-1.35,1.35,.90,4.75,3)]
WIN+=[w_('gaf',2,*c_(a,1.02),.75,2.60) for a in A7]+[w_('gal',2,*c_(-7.66,1.02),.75,2.60),w_('gar',2,*c_(7.66,1.02),.75,2.60)]+[w_(n,2,*c_(q*a,1.02),.75,2.60) for n,q in(('stu',-1),('rare',1)) for a in AX[2:]]
WIN+=[w_(n,w,*c_(a,1.02),.75,2.60) for n,w,Q in(('stu',1,(5.60,7.60)),('mus',1,TH),('off',1,(-8.90,)),('rare',3,(5.60,7.60)),('star',3,(1.20,3.28)),('loc',3,(-2.00,-4.50)),('staff',3,(-7.96,))) for a in Q]
WIN+=[w_('off',0,*c_(a,1.02),.75,2.60) for a in(-12.06,-9.86,-7.66)]+[w_('staff',0,*c_(a,1.02),.75,2.60) for a in(7.66,9.86,12.06)]+[w_('bathu',0,*c_(a,.62),1.45,2.60) for a in(3.64,5.46)]+[w_('sup',0,*c_(-5.46,.62),1.45,2.60)]
ARH=2.95;GA=[(-6.10,-2.50),(-1.80,1.80),(2.50,6.10)];GS=[(-3.76,-1.36),(-.96,1.44),(1.84,4.24)]   # the arches of the galleries round the hall
OVER=[(r_(n),r_('hall'),p,q,U,U+ARH) for n in('gaf','uh') for p,q in GA]+[(r_(n),r_('hall'),p,q,U,U+ARH) for n in('gal','gar') for p,q in GS]
OVER+=[(r_('uh'),r_('stair'),-SW,-MW,U,U+2.9,1),(r_('uh'),r_('stair'),MW,SW,U,U+2.9,1),(r_('uh'),r_('stair'),-MW+.10,MW-.10,U,U+2.9),(r_('ld'),r_('stair'),-SW,SW,LD,LD+4.6,1),
 (r_('pl'),r_('es'),E0+.02,E3-.02,G,2.40,1),(r_('gal'),r_('es'),E2,E3-.02,U,U+2.40,1),(r_('gal'),r_('es'),E0+.02,E1,U,U+2.40),(r_('hl0'),r_('es'),E0+.02,E3-.02,LB,LB+2.9,1),(r_('hl1'),r_('es'),E0+.02,E3-.02,LD,LD+2.9,1)]
DOORS+=[(r_('vest'),r_('hall'),-1.6,1.6,3.0),(r_('hall'),r_('fict'),-.96,1.44,3.0),(r_('hall'),r_('cat'),-3.06,-1.06,3.0),(r_('hall'),r_('sf'),-1.6,1.6,3.0),(r_('sf'),r_('stair'),-MW+.02,MW-.02,3.0),(r_('child'),r_('story'),10.01,11.51,2.30)]+[(r_(a),r_(b),p,q,2.75) for a,b,p,q in(('gaf','gal',5.30,7.90),('gaf','gar',5.30,7.90),('uh','gal',-5.95,-4.37),('uh','gar',-5.95,-4.37))]
fl=lambda a,b,z0,z1,s,y0,y1:dict(a=r_(a),b=r_(b),x0=EX0,x1=EX1,z0=z0,z1=z1,ax=0,s=s,n=11,ys=[y0,y1],rw=1)
STAIRS=[dict(a=r_('stair'),b=r_('ld'),x0=-MW,x1=MW,z0=SZ0,z1=SZ1,ax=1,s=-1,n=11,ys=[G,LD],ra=('',-MW,MW,SZ0,SZ1)),dict(a=r_('stair'),b=r_('uh'),x0=-SW,x1=-MW,z0=SZ0,z1=SZ1,ax=1,s=1,n=11,ys=[LD,U]),dict(a=r_('stair'),b=r_('uh'),x0=MW,x1=SW,z0=SZ0,z1=SZ1,ax=1,s=1,n=11,ys=[LD,U]),
 fl('es','hl0',E0+.02,E1,-1,YB,LB),fl('es','pl',E2,E3-.02,1,LB,G),fl('es','hl1',E0+.02,E1,-1,G,LD),fl('es','gal',E2,E3-.02,1,LD,U)]
# the barrel ceiling of the hall: nine flat strips, the three in the middle of glass
_hw=HZ1-ZC;_r=HV-TOPR;RV=(_hw*_hw+_r*_r)/(2*_r);YC=HV-RV;TV=asin(_hw/RV);ANG=[(k-4)*2*TV/9 for k in range(9)]
VP=[(0.,-tan(a),tan(a)*ZC+RV/cos(a)+YC) for a in ANG]
SD=vault.Dome(10.76,2.24,2.24,2.62,3.68,3,.2)   # and the round ceiling of the story circle
PLAN=dict(H=H1,tx=.13,u0=.73,hdri='je_gray_park',style='libr',midrail=False,rail='black',gallery=dict(hall='libr',stair='libr'),waybar='limest#d8cdb6',ground=1,gy=GY,lot=[0,0,18,16],path=[0,0,12],foot=[0,0,14.6,13.0],clip=99.,cliptop=.02,rooms=ROOMS,win=WIN,doors=DOORS,over=OVER,out={i:(5,) for i in range(EXT,EXT+4)},bare=[],sky=[],stairs=STAIRS,
 round={r_('story'):dict(flat=.80)},vault={r_('hall'):dict(p=VP,open=[3,4,5]),r_('story'):dict(p=SD.planes().tolist(),open=[])})
import base as Bs
KI=len(ROOMS)
Bs.cellar(PLAN,[('sort','Sorting and storage room',6.72,X,ZB,-4.12,Bs.CO,-.5,'conc'),('bcor','Lower hall',-HX,HX,-6.20,-4.12,TIL,pi,'plain'),('lect','Lecture hall',-HX,HX,HZ0,HZ1,CRK,-pi/2,'fin'),('stk','Closed book stacks',-X,-6.72,HZ0,ZF,Bs.CO,.4,'conc'),
 ('boil','Boiler room',6.72,X,HZ0,ZF,Bs.CO,-.4,'conc'),('mend','Book repair room',-X,-6.72,ZB,-6.74,TIL,.5,'plain'),('exh','Club and craft room',-HX,HX,4.6,ZF,CRK,.2,'fin'),('bathb','Lower bathrooms',2.56,HX,ZB,SZ1,TIL,-.4,'plain'),
 ('pb','Foot of the back stair',-8.60,-6.72,E0,E3,TIL,.4,'plain'),('c0','Elevator',LX-.97,LX+.97,LZ-.97,LZ+.97,OAK,0,'plain'),('vlt','Coal vault under the lawn',X+.12,15.75,-3.80,-1.40,Bs.CO,-pi/2,'conc')],
 [(1,2,-5.60,-4.0,2.30),(1,7,4.10,5.0,2.10),(1,0,-5.70,-4.70,2.15),(1,8,-5.70,-4.75,2.15),(1,9,LX-.46,LX+.46,2.12),(2,6,-1.0,1.0,2.30),(2,3,2.0,2.95,2.15),(8,3,-8.15,-7.20,2.15),(8,5,-8.15,-7.20,2.15),(0,4,8.40,9.40,2.15),(6,4,6.0,6.95,2.15),(4,10,-2.42,-1.52,2.10)],
 dict(b=r_('exr'),x0=6.80,x1=11.88,z0=ZB,z1=ZB+1.18,ax=0,s=1,n=19,well=[6.80,11.55,ZB,ZB+1.18],main=1),y=YB,h=HB)
IX.update({q[0]:i for i,q in enumerate(PLAN['rooms'])});PLAN['rooms'][IX['vlt']]=(*PLAN['rooms'][IX['vlt']][:9],2.70)   # its ceiling stays below the grass
PLAN['over'].append((IX['pb'],r_('es'),E0+.02,E1,YB,YB+2.4,1))
SPAN=[U,G,YB];PLAN['lift']=dict(cx=LX,cz=LZ,r=.95,a=pi/2,solid=1,look='wood',rooms=[r_('uh'),r_('sf'),IX['bcor']],cells=[r_('c2'),r_('c1'),IX['c0']],names=['Galleries','Reading hall','Lecture hall'],tags=['2','1','B'],span=SPAN)
# ---------- the outside
XA=X+.14;ZA,ZR=ZF+.14,ZB-.14;BX,BZ=2.98,-11.54;YS=3.98;EV=TOPR+.86;OV=.46;SL=.24;IN_=6.80   # wall faces, the bay of the stair, the band between the floors, the eaves, how far in the glass lantern stands
RX,RZ0,RZ1=XA+OV,ZR-OV,ZA+OV;LQ=(-RX+IN_,RX-IN_,RZ0+IN_,RZ1-IN_);YL=EV+.06+IN_*SL;YE=YL+.52;LSL=.30
def planes(PL,wins,doors,tw=None):
    wins+=[(q[1],q[2],q[3],G+q[4],G+q[5],X+.14) for q in WIN if q[0]==r_('story')]   # its round wall stands inside the straight one
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for w,a,b,at in((2,-XA,XA,ZA),(0,-XA,-BX,ZR),(0,BX,XA,ZR),(1,ZR,ZA,-XA),(3,ZR,ZA,XA),(0,-BX,BX,BZ),(1,BZ,ZR,-BX),(3,BZ,ZR,BX)):
        W(w,3,a,b,GY,.10,at);W(w,1,a,b,.10,YS,at);W(w,0,a,b,YS,EV,at)
    y0=EV+.06;d=np.hypot(IN_,IN_*SL)   # four long slopes up to the lantern
    for q,z,ze in((1,RZ1,LQ[3]),(-1,RZ0,LQ[2])):s.slope((-RX,YL,ze),(1,0,0),2*RX,(0,-SL,q),d,(0,1,q*SL),[(0,d),(2*RX,d),(2*RX-IN_,0),(IN_,0)])
    for q in(1,-1):s.slope((q*(RX-IN_),YL,RZ0),(0,0,1),RZ1-RZ0,(q,-SL,0),d,(q*SL,1,0),[(0,d),(RZ1-RZ0,d),(RZ1-RZ0-IN_,0),(IN_,0)])
    s.hip(-BX-OV,BX+OV,BZ-OV,ZR+2.2,y0,SL)
    for w,a,b,at in((2,LQ[0],LQ[1],LQ[3]),(0,LQ[0],LQ[1],LQ[2]),(1,LQ[2],LQ[3],LQ[0]),(3,LQ[2],LQ[3],LQ[1])):W(w,2,a,b,YL-.10,YE,at)
    n=len(PL);s.gable_x(LQ[0],LQ[1],LQ[2],LQ[3],YE,LSL,.16,.16,mat=2)
    for p in PL[n:n+2]:p[9].append((.42,p[5]-.42,.14,p[6]-.45))   # nearly all of it is glass
    for w,a,b,at in((2,-2.3,2.3,10.15),(1,ZA,10.15,-2.3),(3,ZA,10.15,2.3),(3,4.70,6.40,14.55),(2,XA,14.55,6.40),(0,XA,14.55,4.70),(0,-8.50,-6.80,-10.95),(1,-10.95,ZR,-8.50),(3,-10.95,ZR,-6.80),(3,-9.60,-8.40,14.40),(2,XA,14.40,-8.40),(0,XA,14.40,-9.60)):W(w,3,a,b,GY,-.02,at)
def outside(g,wins,doors,glass):
    from greek import column
    t=Trim(g,EXT,GY);B,bar,m=t.B,t.bar,t.m;BR='walnut'
    sg=lambda w:1 if w>1 else -1
    def arch(w,c,r,ys,at,wd=.30,dp=.09,key=True,n=11):   # cut stones round a half circle
        for i in range(n):
            v=pi*(i+.5)/n;L=pi*(r+wd/2)/n*1.02;y,u=ys+(r+wd/2)*sin(v),c+(r+wd/2)*cos(v);big=key and i==n//2
            if w in(0,2):B(L if not big else L*1.05,wd*(1.35 if big else 1),dp*(1.7 if big else 1),(u,y+(.05 if big else 0),at+sg(w)*dp/2),rz=v-pi/2)
            else:B(dp*(1.7 if big else 1),wd*(1.35 if big else 1),L,(at+sg(w)*dp/2,y+(.05 if big else 0),u),rx=-(v-pi/2))
    def fan(w,a,b,hi,at):   # the wall over a round head
        r=(b-a)/2;c=(a+b)/2;f=lambda x:hi-r+sqrt(max(r*r-(x-c)**2,0));arches.fill(m,'ext',w in(0,2),at+sg(w)*.02,at-sg(w)*.14,a,b,hi+.02,f,9);return c,r
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;H=hi-lo;t.sash(glass,w,a,b,lo,hi,at);q=(lo+hi)/2;rnd=lo<U and hi>2.9 and W>.75 or W>2.5;up=lo>U and W<2.5
        nx=2 if W<.9 else 3 if W<2 else 6
        if w==2 and 2.6<lo<2.7 and W>1.8:   # the half-round light over the front door
            r=W/2;f=lambda x:lo+(hi-lo)*sqrt(max(1-((x-c)/r)**2,0));arches.fill(m,'ext',True,at+.02,at-.14,a,b,hi+.02,f,12)
            for v in np.linspace(0,pi,9)[1:-1]:B(.62,.026,.03,(c+.55*cos(v),lo+.50*sin(v),at-.075),BR,rz=v*.94+.09)
            continue
        for i in range(1,nx):bar(w,a+W*i/nx,q,at,-.070,.026,H,.03,BR)
        rows=round(H/.52)
        for i in range(1,rows):bar(w,c,lo+H*i/rows,at,-.070,W,.05 if i==rows-1 and rnd and W<2 else .024,.03,BR)
        if rnd:
            _,r=fan(w,a,b,hi,at);arch(w,c,r,hi-r,at)
            for u in(a-.15,b+.15):bar(w,u,(lo+hi-r)/2,at,.045,.30,hi-r-lo,.09);bar(w,u,hi-r-.05,at,.065,.36,.10,.13)
            bar(w,c,lo-.07,at,.07,W+.66,.13,.20)
            if lo<1.3 and w in(1,2,3) and W>1:bar(w,c,(.45+lo-.14)/2,at,.022,W+.30,lo-.14-.45,.045);bar(w,c,(.45+lo-.14)/2,at,.050,W-.04,lo-.14-.45-.18,.030)
        elif up:   # a stone frame, a shelf on brackets, every other one under a low gable
            for u in(a-.09,b+.09):bar(w,u,q,at,.035,.18,H,.07)
            bar(w,c,hi+.10,at,.035,W+.36,.20,.07);bar(w,c,lo-.06,at,.07,W+.50,.11,.20);[bar(w,u,lo-.19,at,.045,.12,.16,.13) for u in(a-.05,b+.05)]
            if W>.9:
                bar(w,c,hi+.24,at,.09,W+.56,.08,.24);k=round(abs(c)/1.82) if w==2 and abs(c)<6 else 1
                if w==2 and (k%2==0 or abs(c)>6.5 and round((abs(c)-7.66)/2.2)%2==1):
                    h=.24;an=np.arctan2(h,(W+.56)/2);l=np.hypot(h,(W+.56)/2)
                    for e in(-1,1):B(l+.04,.07,.24,(c+e*(W+.56)/4,hi+.30+h/2,at+.09),rz=-e*an)
                    bar(w,c,hi+.36,at,.02,W*.6,.10,.04)
        else:bar(w,c,hi+.10,at,.03,W+.30,.18,.06);bar(w,c,lo-.05,at,.05,W+.24,.10,.15);[bar(w,u,q,at,.03,.14,H,.06) for u in(a-.07,b+.07)]
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;W=b-a;bar(w,c,-.021,at,-.07,W+.02,.05,.17)
        if w==2:continue
        for u in(a-.13,b+.13):bar(w,u,(lo+hi)/2,at,.05,.26,hi-lo,.11);bar(w,u,.13,at,.07,.30,.26,.15)
        bar(w,c,hi+.13,at,.055,W+.56,.26,.12);bar(w,c,hi+.31,at,.16,W+.80,.09,.36);[bar(w,u,hi+.13,at,.11,.13,.25,.20) for u in(a-.20,b+.20)]
    # the walls: a granite foot, long cut blocks below, a carved band, brick with stone corners above, the great cornice
    SIDES=[(2,ZA,-XA,XA),(0,ZR,-XA,-BX),(0,ZR,BX,XA),(1,-XA,ZR,ZA),(3,XA,ZR,ZA),(0,BZ,-BX,BX),(1,-BX,BZ,ZR),(3,BX,BZ,ZR)]
    HL=[(w,a-.32,b+.32,lo-.12,hi+.20,at) for w,a,b,lo,hi,at in list(wins)+list(doors)]
    def band(y,h,e):
        for w,at,l0,l1 in SIDES:
            o=e if (w in(0,2) and abs(l0)>XA-.1 and abs(l1)>XA-.1 or at==BZ) else 0;p=e if w==0 and at==ZR and l0<0 else 0;q=e if w==0 and at==ZR and l1>XA-.1 else 0;u=l0-o-p
            for a,b in sorted((a,b) for ww,a,b,lo,hi,z in HL if ww==w and abs(z-at)<.1 and lo+.12<y<hi-.20)+[(l1+o+q,0)]:bar(w,(u+a)/2,y,at,e/2,a-u,h,e);u=b   # never across a window
    for y,h,e in((-.62,.26,.10),(.02,.16,.08),(YS+.10,.24,.05),(YS+.24,.07,.11),(U+.54,.08,.06),(TOPR+.10,.16,.05),(TOPR+.21,.06,.10),(TOPR+.36,.24,.035),(EV-.12,.10,.16),(EV-.02,.10,.36),(EV+.05,.05,.44)):band(y,h,e)
    y0,y1=.12,YS-.06;n=8;h=(y1-y0)/n
    for i in range(n):   # the courses of the ground floor, cut where a window or a door stands
        y=y0+h*(i+.5)
        for w,at,l0,l1 in SIDES:
            cu=sorted((a,b) for ww,a,b,lo,hi,z in HL if ww==w and abs(z-at)<.1 and lo<y<hi);u=l0
            if w==2:cu=sorted(cu+[(-2.45,2.45)])
            for a,b in cu+[(l1,l1)]:
                if a-u>.12:bar(w,(u+a)/2,y,at,.014,a-u-.02,h-.035,.032)
                u=max(u,b)
    for w,at,l0,l1 in SIDES:   # brackets under the cornice
        n_=max(2,round((l1-l0)/.52))
        for i in range(n_):bar(w,l0+(l1-l0)*(i+.5)/n_,EV-.20,at,.13,.13,.16,.26)
    for x,z in((-XA,ZA),(XA,ZA),(-XA,ZR),(XA,ZR),(-BX,BZ),(BX,BZ)):   # long and short stones at the corners
        sx,sz=np.sign(x),np.sign(z)
        for i in range(8):
            y=YS+.33+.375*(i+.5);l=.52 if i%2 else .34;k=.34 if i%2 else .52
            if y<TOPR:B(l,.34,.05,(x-sx*(l/2-.025),y,z+sz*.010));B(.05,.34,k,(x+sx*.010,y,z-sz*(k/2-.025)))
    # the entrance: two pairs of columns, a beam and a balcony of stone over the door
    zc=ZA+.62;yb=3.62
    for q in(-1,1):
        for x in(1.42,2.04):
            column(m,'ext',q*x,zc,.20,yb-.02,r0=.205,r1=.175,n=16);t.lathe([(0,0),(.31,0),(.31,.10),(.27,.10),(.30,.15),(.26,.19),(.22,.21),(0,.21)],(q*x,0,zc),24);B(.52,.10,.52,(q*x,yb-.05,zc))
            bar(2,q*x,yb/2,ZA,.03,.42,yb,.06)
        bar(2,q*1.10,1.30,ZA,.045,.26,2.60,.09);bar(2,q*1.10,2.62,ZA,.065,.32,.10,.13)
    arch(2,0,.95,2.66,ZA,.26,.10,True,13)
    for y,h,e in((yb+.12,.24,0),(yb+.27,.06,.05),(yb+.40,.20,0),(yb+.56,.12,.14)):B(4.70+2*e,h,1.10+e,(0,y,ZA+(1.10+e)/2-.02))
    for i in range(13):B(.12,.10,.12,(-2.16+.36*i,yb+.46,ZA+1.13))
    BL=[(0,0),(.055,0),(.055,.05),(.032,.09),(.028,.15),(.060,.30),(.062,.36),(.040,.46),(.028,.54),(.050,.58),(.055,.62),(0,.62)]
    def balus(p,q,y):
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);ry=0 if abs(p[1]-q[1])<.01 else pi/2;c=(p+q)/2;B(L,.10,.18,(c[0],y+.05,c[1]),ry=ry);B(L,.10,.20,(c[0],y+.77,c[1]),ry=ry);n=max(2,round(L/.25))
        for i in range(n):u=p+(q-p)*(i+.5)/n;t.lathe(BL,(u[0],y+.10,u[1]),7)
    def post(x,z,y,urn=0):
        B(.34,.86,.34,(x,y+.43,z));B(.42,.08,.42,(x,y+.88,z))
        if urn:t.lathe([(0,0),(.11,0),(.10,.03),(.04,.08),(.04,.12),(.13,.20),(.19,.34),(.20,.42),(.23,.46),(.21,.49),(.12,.52),(.05,.60),(.045,.65),(0,.69)],(x,y+.92,z),14)
    yy=yb+.62;zf=ZA+.98
    for a,b in((-2.1,-.72),(-.72,.72),(.72,2.1)):balus((a,zf),(b,zf),yy)
    for q in(-1,1):balus((q*2.18,ZA+.05),(q*2.18,zf),yy);post(q*2.18,zf,yy);post(q*.72,zf,yy)
    # steps between two stone blocks that carry bronze lamps
    B(4.70,.08,.34,(0,-.045,10.03));[B(.34,.08,1.3,(q*2.18,-.045,9.45)) for q in(-1,1)];t.steps(-1.95,1.95,10.15,1,3)
    for q in(-1,1):
        B(.72,-GY+.16,1.46,(q*2.33,GY/2+.08,10.55));B(.82,.10,1.56,(q*2.33,.20,10.55));t.lathe([(0,0),(.20,0),(.19,.05),(.12,.10),(.07,.20),(.055,.34),(.075,.40),(.05,.46),(.040,1.10),(.060,1.20),(.036,1.28),(.034,1.70),(.09,1.78),(.12,1.84),(0,1.84)],(q*2.33,.25,10.62),16,BR)
        K_=t.g(EXT,'bulb') if 0 else None
        B(.045,.045,1.42,(q*1.80,.62,10.72),BR,rx=.64);[B(.026,.94,.026,(q*1.80,.36-.19*i,10.27+.30*i),BR) for i in range(4)]
    # the side doors: a landing with iron rails, the long ramp to the children's entrance
    def rail(p,q,y0,y1,mt='black'):   # iron rail from p to q (x, z), with its foot at y0 and y1
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);n=max(1,round(L/.125));al=abs(q[0]-p[0])>abs(q[1]-p[1]);s_=np.arctan2(y1-y0,L);S=t.g(EXT,mt)
        for y,h in((.92,.045),(.10,.03)):
            c=(p+q)/2;Lr=np.hypot(L,y1-y0)
            if al:B(Lr,h,.045,(c[0],(y0+y1)/2+y,c[1]),mt,rz=s_*(1 if q[0]>p[0] else -1))
            else:B(.045,h,Lr,(c[0],(y0+y1)/2+y,c[1]),mt,rx=-s_*(1 if q[1]>p[1] else -1))
        for i in range(n+1):
            u=p+(q-p)*i/n;y=y0+(y1-y0)*i/n;e=i in(0,n);w_=.045 if e else .018;B(w_,.98 if e else .82,w_,(u[0],y+(.49 if e else .51),u[1]),mt)
    B(1.42,.08,.30,(13.85,-.045,6.28));B(.30,.08,1.72,(14.43,-.045,5.55))
    rail((14.48,4.76),(14.48,6.33),0,0);rail((13.24,6.33),(14.48,6.33),0,0)
    z0_,z1_=4.70,-4.30;L=z0_-z1_;xs=(13.24,14.55);xm=sum(xs)/2   # one in twelve
    P=[(xs[0],0,z0_),(xs[1],0,z0_),(xs[1],GY,z1_),(xs[0],GY,z1_)];k=t.g(EXT,'stonef');vv=np.array(P,float);nn=np.cross(vv[1]-vv[0],vv[3]-vv[0]);nn=nn/np.linalg.norm(nn);nn=nn if nn[1]>0 else -nn;ff=np.array([[0,1,2],[0,2,3]]);ff=ff if np.cross(vv[1]-vv[0],vv[2]-vv[0])@nn>0 else ff[:,::-1];k.add('stonef',vv-[0,.01,0],ff,vv[:,[0,2]],N=np.tile(nn,(4,1)))
    for x in(xs[1]-.02,):
        for i in range(18):
            a,b=z0_-L*i/18,z0_-L*(i+1)/18;yt=GY*(i+.5)/18;B(.16,yt-GY+.10,L/18+.01,(x,(yt+GY)/2+.02,(a+b)/2))
        rail((x,z0_),(x,z1_),.03,GY+.05)
    rail((13.30,z0_-.05),(13.30,z1_),0,GY)
    for x0,x1,za,zb in((-8.50,-6.80,-10.95,ZR),):
        B(1.78,.08,.30,(-7.65,-.045,-10.84));t.steps(-8.30,-7.0,-10.95,-1,3);[rail((x,-10.90),(x,-11.98),0,GY+.12) for x in(-8.34,-6.96)];[rail((x,ZR-.06),(x,-10.90),0,0) for x in(-8.44,-6.86)]
    B(.30,.08,1.28,(14.28,-.045,-9.0));vz=-9.0
    for i in range(3):y=GY/4*(i+1);B(.34,.05,1.04,(14.40+.17+.30*i,y,vz));B(.31,y-GY,1.0,(14.40+.165+.30*i,(y+GY)/2-.02,vz))
    for q in(-1,1):rail((XA+.06,vz+q*.54),(14.36,vz+q*.54),0,0);rail((14.36,vz+q*.54),(15.40,vz+q*.54),0,GY+.12)
    # the roof: tile rolls on the hips, the glass lantern, two chimneys, a hatch
    for q in(1,-1):
        for z,ze,e in((RZ1,LQ[3],1),(RZ0,LQ[2],-1)):
            K.tube(t.g(EXT,'pcop'),'pcop',np.array([(q*RX*.998,EV+.11,z),(q*(RX-IN_),YL+.05,ze)]),.075,7)
    zm=(LQ[2]+LQ[3])/2;hw=(LQ[3]-LQ[2])/2;ry=YE+hw*LSL;CG='pcop'
    for q in(1,-1):
        g_=hw+.16;nx=17;x0,x1=LQ[0]+.26,LQ[1]-.26;f=lambda d:(ry-d*LSL+.035,zm+q*d);cs=1/np.hypot(1,LSL);da,db=.14*cs,(np.hypot(g_,g_*LSL)-.45)*cs
        (ya,za),(yb_,zb)=f(da),f(db)
        for i in range(nx):
            a,b=x0+(x1-x0)*i/nx,x0+(x1-x0)*(i+1)/nx;c=[(a,ya,za),(b,ya,za),(b,yb_,zb),(a,yb_,zb)];glass.append(('q',c if q>0 else c[::-1]))
        for i in range(nx+1):B(.05,.05,np.hypot(zb-za,yb_-ya),(x0+(x1-x0)*i/nx,(ya+yb_)/2+.012,(za+zb)/2),CG,rx=q*np.arctan(LSL))
        for k_ in(.0,.5,1.):y,z=f(da+(db-da)*k_);B(x1-x0,.05,.05,(0,y+.012,z),CG,rx=q*np.arctan(LSL))
        B(LQ[1]-LQ[0]+.40,.12,.14,(0,YE-.02,zm+q*(hw+.17)),CG)
    B(LQ[1]-LQ[0]+.40,.10,.30,(0,ry+.05,zm),CG)
    for q in(1,-1):t.lathe([(0,0),(.10,0),(.08,.05),(.04,.10),(.09,.22),(.10,.30),(.05,.38),(.02,.52),(0,.56)],(q*(LQ[1]+.05),ry+.08,zm),12,CG)
    for z0,z1 in((-.02,0),):   # boards from the glass of the ceiling up to the glass of the roof
        zz=RV*sin(1.5*2*TV/9);yv=YC+RV*cos(1.5*2*TV/9)
        for q in(1,-1):z=ZC+q*(zz+.04);yt=ry-abs(z-zm)*LSL-.04;B(2*HX,yt-yv+.02,.04,(0,(yt+yv)/2,z),'white')
        for q in(1,-1):B(.04,1.7,2*zz,(q*(HX+.05),yv+.86,ZC),'white')
    for x,z,l in((-X+.45,6.6,1.0),(-X+.45,-7.75,.9),(8.66,4.40,1.3)):
        yr=EV+.06+(min(RX-abs(x),RZ1-z if z>0 else z-RZ0))*SL;B(.72,2.3,l,(x,yr+.75,z),'brickt');B(.86,.14,l+.14,(x,yr+1.72,z));B(.80,.10,l+.08,(x,yr+1.95,z));[t.lathe([(0,0),(.13,0),(.11,.34),(0,.34)],(x,yr+2.0,z+e*l/4),12,'terra') for e in(-1,1)]
    yh=EV+.06+(RZ1-6.6)*SL if 0 else EV+.06+3.2*SL;B(.92,.30,1.10,(-5.0,yh+.10,RZ0+3.2),CG,rx=-np.arctan(SL));B(1.0,.05,1.18,(-5.0,yh+.27,RZ0+3.16),CG,rx=-np.arctan(SL))
COVE=[(0,-.24),(.014,-.24),(.014,-.20),(.032,-.185),(.032,-.135),(.080,-.085),(.080,-.05),(.125,-.05),(.125,0)]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    ov={}
    for o in PLAN['over']:
        for k in o[:2]:ov.setdefault(k,[]).append(o)
    fancy={'vest','hall','news','child','fict','cat','maps','sf','stair','ld','uh','gaf','gal','gar','mus','stu','rare','star','loc','off'}
    for r,q in enumerate(RMS):
        if r in OUT or q[0] in('story','es','hl0','hl1') or q[0][0]=='c' and q[0][1:].isdigit():continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];cel=y<-1;wet=q[0].startswith('bath') or q[0]=='jan'
        if cel and q[0] not in('lect','exh'):continue
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=(lambda y_:(lambda c,v,o:(c,y_+v,b+s*o) if al else (b+s*o,y_+v,c)));x=lo
            if q[0] in fancy|{'lect','exh'} and q[0]!='hall':vic.mold(g((r,w),'white'),'white',COVE,lo,hi,pt(y+h))
            if q[0] in('stair','ld'):
                if q[0]=='stair':continue
            for p,k in sorted(cuts.get((r,w),[]))+([(-SW,SW)] if q[0]=='ld' and w==2 else [])+[(hi,hi)]:
                if p-x>.02:H_=.15 if wet else .24;mt='oak' if q[0] in fancy-{'vest','sf','ld'} else 'white';[put(r,w,p-x,a_,o_,(x+p)/2,y_,o_/2,mt) if 0 else put(r,w,p-x,a_,o_,(x+p)/2,y_,o_/2) for a_,o_,y_ in((H_,.022,H_/2),(.035,.032,H_+.012))]
                x=max(x,k)
    # the great hall: a beam at the gallery floor, flat columns between the arches, round heads in the arches, ribs under the barrel
    r=r_('hall');x0,x1,z0,z1=RMS[r][2:6]
    for w in range(4):
        al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);m=g((r,w),'white');P=lambda c,v,o:(c,v,b+s*o) if al else (b+s*o,v,c);bx=lambda W,H,D,c,v,o:vic.bx(m,'white',*((W,H,D) if al else (D,H,W)),P(c,v,o),r=.006,seg=.5)
        Q=GA if al else GS;L=hi-lo;c=(lo+hi)/2
        for y,h,o in((3.14,.10,.06),(3.36,.30,.035),(3.55,.06,.09),(3.82,.40,.05),(U-.05,.10,.16),(U+.02,.05,.20),(7.14,.10,.06),(7.24,.08,.11),(7.40,.16,.16),(7.50,.07,.22)):bx(L,h,o,c,y,o/2)
        n=round(L/.33)
        for i in range(n):bx(.13,.09,.13,lo+L*(i+.5)/n,7.30,.065)
        for p,q in zip([lo]+[k[1] for k in Q],[k[0] for k in Q]+[hi]):   # the piers
            c=(p+q)/2;W=min(q-p,.52);W=W if W>.25 else q-p;bx(W-.08,7.05-U,.07,c,(U+7.05)/2,.035);bx(W,.26,.11,c,U+.17,.055);bx(W,.12,.11,c,7.03,.055);bx(W-.24,2.2,.02,c,U+1.55,.075)
        for p,q in Q:   # half-round heads: on both faces of the wall
            R_=(q-p)/2;ri=min(R_,.95);f=lambda x,p=p,q=q,R_=R_,ri=ri:U+ARH-ri+ri*sqrt(max(1-((x-(p+q)/2)/R_)**2,0));arches.fill(m,'white',al,b+s*.035,b-s*.155,p,q,U+ARH+.01,f,14)
            a=np.linspace(0,pi,25);K.tube(m,'white',np.array([P((p+q)/2+(R_+.03)*cos(v),U+ARH-ri+(ri+.03)*sin(v),.045) for v in a]),.035,6);bx(.16,.30,.10,(p+q)/2,U+ARH+.06,.05)
            for u in(p,q):bx(.12,.10,.10,u+(.02 if u==p else -.02),U+ARH-ri-.02,.05)
    m=g((r,4),'white');n=5;xs=[x0+.07]+[x0+(x1-x0)*i/n for i in range(1,n)]+[x1-.07];pt=lambda v,o:(YC+(RV-o)*cos(v),ZC+(RV-o)*sin(v))
    ed=[(k-4.5)*2*TV/9 for k in range(10)];Rf=lambda k:RV/cos(TV/9)   # the edges between the strips
    fc=[(YC+Rf(0)*cos(a),ZC+Rf(0)*sin(a)) for a in ed];BZ_='brass#8a6a3a'
    for x in xs:
        for (ya,za),(yb,zb) in zip(fc,fc[1:]):
            L=np.hypot(yb-ya,zb-za);an=np.arctan2(yb-ya,zb-za);c=((ya+yb)/2-.045*cos(an),(za+zb)/2+.045*sin(an));vic.bx(m,'white',.24,.09,L+.03,(x,*c),rx=-an,r=.004,seg=.5);vic.bx(m,'white',.12,.05,L+.02,(x,c[0]-.06*cos(an),c[1]+.06*sin(an)),rx=-an,r=.004,seg=.5)
    for i,(ya,za) in enumerate(fc):
        if 0<i<9:vic.bx(m,'white',x1-x0,.09,.10 if i in(3,6) else .06,((x0+x1)/2,ya-.04,za),rx=-ed[i]*-1,r=.004,seg=.5)
    gl=g((r,4),'black')
    for k in(3,4,5):   # the ceiling light: large panes in a metal grid, and a fine net of wire right under them, as the code asked
        (ya,za),(yb,zb)=fc[k],fc[k+1];L=np.hypot(yb-ya,zb-za);an=np.arctan2(yb-ya,zb-za);un=np.array([yb-ya,zb-za])/L
        for i in range(1,20):vic.bx(gl,'black',.028,.035,L,(x0+(x1-x0)*i/20,(ya+yb)/2-.018*cos(an),(za+zb)/2+.018*sin(an)),rx=-an,r=.002,seg=.4)
        vic.bx(gl,'black',x1-x0,.035,.028,((x0+x1)/2,(ya+yb)/2-.018*cos(an),(za+zb)/2+.018*sin(an)),rx=-an,r=.002,seg=.4)
    # solid stone below the two upper flights of the grand stair
    r=r_('stair');m=g((r,5),'limest')
    for q in(-1,1):
        c=q*(MW+SW)/2;vic.bx(m,'limest',SW-MW,LD+.02,SZ1-SZ0,(c,(LD+.02)/2,(SZ0+SZ1)/2),r=.004,seg=.5)
        for i in range(4):   # panels on the side towards the steps, only where they show above them
            z=SZ1-.42-.80*i;yy=(SZ1-z)/(SZ1-SZ0)*LD
            if LD-yy>.7:vic.bx(m,'limest',.02,LD-yy-.55,.56,(q*(MW-.008),(LD+yy)/2+.16,z),r=.006,seg=.5)
        vic.bx(m,'limest',.05,.10,SZ1-SZ0,(q*(MW-.015),LD-.02,(SZ0+SZ1)/2),r=.006,seg=.5)
    vic.bx(m,'limest',2*SW,LD-.02,.03,(0,LD/2,SZ0+.012),r=.002,seg=.5)
    # iron columns that carry the floor of the great hall
    r=IX['lect'];m=g((r,5),'white')
    for x in(-2.9,.75,4.4):
        for z in(-1.35,1.83):P_,F,U_=K.lathe([(0,0),(.19,0),(.19,.06),(.15,.10),(.12,.16),(.105,.24),(.095,HB-.46),(.12,HB-.42),(.11,HB-.36),(.19,HB-.24),(.21,HB-.20),(.21,HB-.10),(0,HB-.10)],18);m.add('white',P_+np.array((x,YB,z)),F,U_)
    c4=g((r,4),'white');x0,x1,z0,z1=RMS[r][2:6]
    for z in(-1.35,1.83):vic.bx(c4,'white',x1-x0,.30,.26,((x0+x1)/2,YB+HB-.15,z),r=.008,seg=.5)
    for x in(-2.9,.75,4.4):vic.bx(c4,'white',.20,.22,z1-z0,(x,YB+HB-.11,(z0+z1)/2),r=.008,seg=.5)
REG=dict(n='Public library',model='Public library',style='Community goods',look=8,after='club',heat='rad(DK)',tp="[('bt_wood','#7a4e30')]",ent=['porch',0,9.6,0],
 note='The books of a town belong to everybody, and around 1900 towns built palaces for them. Lift off the roof in your mind: in the middle is one great hall, and the galleries of books run round it on all four sides, so a reader can see from every shelf to every other.',
 hs=dict(sky='sky2',yr=1912,sz='Extra large',d='A palace for books. The great reading hall is two stories high under a glass ridge, with galleries on all four sides, tall bookcases and rolling ladders. There is a double marble stair, a round story room for children, a reading nook behind a secret bookcase, rooms for music, maps and stars, and below them a lecture hall, book stacks and a workshop where old books are mended.'),
 lot="""n='Public library',D=21.6,gy=.75,dx=8.6,px=0,front=(0,11.2),drive=(12.6,1.5),bend=[(8.6,14.4),(9.4,12.9),(13.2,11.2),(16.4,9.0),(17.3,5.0),(17.3,-6.5)],ground='lawn',yard='libr',lab=15.0,letter='mblack',
  body=[(-13.14,13.14,-9.74,8.74),(-2.98,2.98,-11.54,-9.7)],flat=[(-2.3,2.3,8.7,10.15),(13.1,14.55,4.70,6.40),(-8.50,-6.80,-10.95,-9.7),(13.1,14.40,-9.60,-8.40)],
  step=[(-1.95,1.95,10.15,11.05,-.02,-.75),(-8.30,-7.0,-11.85,-10.95,-.75,-.02),(13.24,14.50,-4.30,4.72,-.75,-.02)],
  low=[(-2.75,-1.95,9.8,11.35,-.75,1.),(1.95,2.75,9.8,11.35,-.75,1.),(14.42,14.55,4.70,6.40,0,1.05),(13.2,14.55,6.27,6.40,0,1.05),(14.46,14.62,-4.30,4.70,-.75,1.05)]+[(q*x-.24,q*x+.24,9.10,9.62,0,3.6) for q in(-1,1) for x in(1.42,2.04)],
  path=[(0,12.4),(0,11.0),(0,9.6)],back=[(-7.65,-12.9),(-7.65,-11.4),(-7.65,-10.3)],wstep=[(-2.0,2.0,10.1,11.2),(-8.4,-6.9,-12.0,-10.9),(13.2,14.6,-4.4,4.8),(14.3,15.5,-9.6,-8.4)],edge=[(-13.2,13.2,-9.8,8.8),(-3.0,3.0,-11.6,-9.7),(-2.75,2.75,8.7,11.2),(13.1,14.65,-4.3,6.45),(-8.55,-6.75,-11.0,-9.7),(13.1,14.45,-9.65,-8.35)],
  lamps=[(0,9.6,3.2,.8),(13.8,5.5,2.8,.7),(-7.65,-10.3,2.6,.6)],park=[('car_woody',17.3,-2.0,'#2f4a3a',pi*0,.0)]""",
 yard="('potcl',-3.4,9.6,0),('potcl',3.4,9.6,0)")
