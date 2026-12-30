"""An apartment tower of 1930 with a two-floor penthouse on top: buff brick ribs, a limestone foot, terraces where the tower steps back, a garden on the roof and a wooden water tank. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi,sin,cos,hypot
from ext import *
import spiral
OAK=(.44,.31,.20);TIL=(.60,.58,.54);STO=(.60,.57,.52);PAV=(.52,.48,.43);G=0;GY=-.30
D_=.36                                  # how thick the outside walls are
X_,Z_=6.90,8.00                         # the tower, outside
HL=3.6;F1=4.15;FH=3.10;NF=7;V=F1+NF*FH+.05;HP=3.10;U=V+3.42;HU=2.85;T=U+3.15;HT=2.75;TT=T+HT+.30   # the lobby; the floors of the neighbours; the penthouse, its upper floor, the roof
XE=5.20;ZP=5.90;ZU=3.90                 # where the penthouse steps back: the east side, the front below, the front above
LX,LZ,LR=-1.75,-5.09,.95                # the elevator
HX,HZ=-.85,-1.70                        # the middle of the halls, where the stair winds
xi,zi=X_-D_,Z_-D_                       # inner faces: 6.54, 7.64
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=HL:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
lift=lambda i,y,h:R(i,'Elevator',LX-.97,LX+.97,LZ-.97,LZ+.97,OAK,0,y,h)
hall=(-3.15,1.45,-4.0,.60);E=XE-D_
ROOMS=[R('lobby','Lobby',-3.15,3.15,-4.0,zi,STO,.05),lift('l0',G,HL),R('back','Service hall',-.66,xi,-zi,-4.12,TIL,1.2,G,3.0),R('bike','Bicycle room',-xi,-3.27,-zi,-1.10,TIL,.4,G,3.0),R('mail','Mail and parcel room',-xi,-3.27,-.98,3.0,TIL,.6),
 R('office','Building office',-xi,-3.27,3.12,zi,OAK,.6),R('lounge','Residents’ lounge',3.27,xi,-.20,zi,OAK,-.6),R('gwc','Lobby bathroom',3.27,xi,-2.60,-.32,TIL,-.6),R('jan','Cleaning closet',3.27,xi,-4.0,-2.72,TIL,-.6,G,3.0),
 R('hall','Gallery hall',*hall,STO,.1,V,HP),lift('l1',V,HP),R('living','Living room',-3.15,E,.72,ZP-D_,OAK,.35,V,HP),R('dining','Dining room',-xi,-3.27,.72,ZP-D_,OAK,.5,V,HP),R('kitchen','Kitchen',-xi,-3.27,-4.0,.60,TIL,.7,V,HP),R('serv','Pantry and laundry',-xi,-2.84,-zi,-4.12,TIL,2.6,V,HP),
 R('lib','Library',1.57,E,-4.60,.60,OAK,-.6,V,HP),R('pass','Back hall',-.66,.70,-zi,-4.12,STO,pi,V,HP),R('powder','Guest bathroom',.82,2.50,-6.38,-4.72,TIL,pi,V,HP),R('closet','Coat closet',LX-.97,LX+.97,-zi,-6.18,OAK,-1.5,V,HP),R('snug','Radio and record closet',2.62,E,-6.38,-4.72,OAK,2.6,V,HP),
 R('landu','Stair hall, Level 2',*hall,OAK,.1,U,HU),lift('l2',U,HU),R('sit','Upstairs sitting room',-3.15,1.45,.72,ZU-D_,OAK,.2,U,HU),R('main','Main bedroom',1.57,E,-1.90,ZU-D_,OAK,-.4,U,HU),R('dress','Dressing room',1.57,E,-4.60,-2.02,OAK,-.8,U,HU),R('mbath','Main bathroom',1.30,E,-zi,-4.72,TIL,2.6,U,HU),
 R('two','Green bedroom',-xi,-3.27,-1.20,ZU-D_,OAK,.5,U,HU),R('three','Blue bedroom',-xi,-3.27,-6.06,-1.32,OAK,.8,U,HU),R('passu','Linen hall',-.66,1.18,-zi,-4.12,OAK,pi,U,HU),R('bath','Bathroom',-4.40,-.78,-zi,-6.18,TIL,2.9,U,HU),R('clos','Closet',-xi,-4.52,-zi,-6.18,OAK,1.2,U,HU),
 R('sol','Sun room',*hall,STO,.1,T,HT),lift('l3',T,HT),
 R('porch','Front steps',-1.70,1.70,zi+.16,9.90,STO,0,G,2.6),R('terr','Front terrace',-6.60,6.60,ZP-D_+.16,7.72,PAV,.1,V,2.8),R('terre','East terrace',E+.16,6.60,-7.72,ZP-D_+.04,PAV,-.4,V,2.8),R('terru','Upper terrace',-6.60,4.92,ZU-D_+.16,5.62,PAV,.1,U,2.6),
 R('roof','Roof garden',-3.24,4.92,.76,3.62,PAV,.2,T,2.6),R('roofw','West roof garden',-6.60,-3.31,-7.72,3.62,PAV,.4,T,2.6),R('roofe','East roof garden',1.61,4.92,-7.72,.64,PAV,-.4,T,2.6)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['porch'];r_=IX.get
d=lambda a,b,p,q,h:(r_(a),r_(b),p,q,h)
DOORS=[d('lobby','porch',-.85,.85,2.50),d('lobby','l0',LX-.46,LX+.46,2.12),d('lobby','back',.55,1.45,2.15),d('lobby','bike',-2.70,-1.75,2.15),d('lobby','mail',.55,1.45,2.15),d('lobby','office',4.60,5.45,2.15),d('lobby','lounge',2.40,4.40,2.60),d('lobby','gwc',-1.85,-1.05,2.10),d('lobby','jan',-3.75,-3.0,2.10),
 d('hall','living',-1.55,-.15,2.45),d('hall','l1',LX-.46,LX+.46,2.12),d('hall','kitchen',-2.15,-1.30,2.20),d('hall','lib',-2.15,-1.30,2.20),d('hall','pass',-.35,.45,2.15),d('living','dining',3.75,5.15,2.45),d('living','lib',2.90,3.75,2.20),d('dining','kitchen',-5.35,-4.50,2.20),d('kitchen','serv',-4.45,-3.65,2.15),
 d('pass','powder',-6.10,-5.30,2.10),d('pass','closet',-7.35,-6.60,2.10),d('lib','snug',3.10,3.90,2.15),d('living','terr',.45,2.05,2.45),d('living','terre',1.60,2.55,2.45),d('lib','terre',-1.55,-.65,2.40),
 d('landu','sit',-1.55,-.15,2.30),d('landu','l2',LX-.46,LX+.46,2.12),d('landu','main',-1.60,-.75,2.15),d('landu','two',-.90,-.05,2.15),d('landu','three',-2.45,-1.60,2.15),d('landu','passu',-.35,.45,2.15),d('main','dress',2.20,3.05,2.15),d('dress','mbath',2.20,3.05,2.15),d('passu','bath',-7.35,-6.60,2.10),d('three','clos',-5.95,-5.15,2.10),d('sit','terru',-1.60,-.10,2.35),
 d('sol','roof',-1.55,-.15,2.35),d('sol','l3',LX-.46,LX+.46,2.12),d('sol','roofe',-2.15,-1.25,2.35),d('sol','roofw',-2.15,-1.25,2.35)]
w_=lambda n,w,a,b,lo,hi,k=1:(r_(n),w,a,b,lo,hi,k)
WIN=[w_('lobby',2,-1.62,-1.02,.35,2.50),w_('lobby',2,1.02,1.62,.35,2.50),w_('office',2,-5.65,-4.15,.75,2.65,2),w_('office',1,5.50,6.90,.75,2.65,2),w_('mail',1,.30,1.70,.95,2.65,2),w_('bike',1,-6.90,-5.50,1.45,2.65,2),w_('bike',1,-3.80,-2.40,1.45,2.65,2),w_('lounge',2,4.15,5.65,.75,2.65,2),w_('lounge',3,2.40,3.80,.75,2.65,2),w_('lounge',3,5.50,6.90,.75,2.65,2),w_('gwc',3,-1.75,-1.15,1.45,2.65),
 w_('living',2,-2.45,-.95,.45,2.45,2),w_('living',2,2.95,4.45,.45,2.45,2),w_('living',3,3.45,4.95,.45,2.45,2),w_('dining',2,-5.65,-4.15,.45,2.45,2),w_('dining',1,2.40,3.80,.45,2.45,2),w_('kitchen',1,-2.70,-1.10,1.10,2.45,2),w_('serv',1,-6.90,-5.50,1.10,2.45,2),w_('lib',3,-3.80,-2.30,.45,2.45,2),w_('pass',0,-.35,.35,1.0,2.35),w_('snug',3,-6.15,-4.95,.75,2.45,2),
 w_('sit',2,-2.75,-2.05,.35,2.35),w_('sit',2,.35,1.05,.35,2.35),w_('main',2,2.45,3.95,.40,2.35,2),w_('main',3,1.10,2.50,.40,2.35,2),w_('main',3,-1.45,-.35,.40,2.35,2),w_('dress',3,-3.80,-2.80,1.0,2.35,2),w_('mbath',3,-6.90,-5.60,1.10,2.35,2),w_('mbath',0,2.60,3.80,1.20,2.35,2),w_('two',2,-5.65,-4.15,.45,2.35,2),w_('two',1,.20,1.60,.45,2.35,2),w_('three',1,-4.20,-2.70,.45,2.35,2),w_('passu',0,-.10,.60,1.0,2.35),w_('bath',0,-3.55,-2.55,1.35,2.35,2),w_('clos',0,-5.90,-5.20,1.35,2.35),
 w_('sol',2,-2.90,-1.90,.45,2.35,2),w_('sol',2,.10,1.10,.45,2.35,2),w_('sol',3,-.75,.25,.45,2.35,2),w_('sol',3,-3.65,-2.65,.45,2.35,2),w_('sol',1,-.75,.25,.45,2.35,2),w_('sol',1,-3.65,-2.65,.45,2.35,2)]
_s=lambda a,b,n:spiral.plan(r_(a),r_(b),HX,HZ,1.22,-60,s=1,n=n,frame='black',mt='marble#d8d2c4',hr='brass',r0=.30,eye=1)
PLAN=dict(H=HL,tx=.11,u0=.73,hdri='je_gray_park',style='pent',rail='black',midrail=False,ground=1,gy=GY,lot=[0,0,14,16],path=[0,0,10],foot=[0,0,14.4,16.6],rooms=ROOMS,win=WIN,doors=DOORS,
 out={i:(5,) for i in range(EXT,EXT+7)},bare=[],sky=[],
 stairs=[_s('hall','landu',18),_s('landu','sol',16)],
 way=[(r_('terr'),r_('terre'),5.40,6.45,2.6),(r_('roof'),r_('roofw'),2.35,3.50,2.4),(r_('roof'),r_('roofe'),1.90,4.80,2.4)])
import base as Bs
KI=len(ROOMS)
SW=1.14   # the stairs: 3 ft 8 in clear where a house has only one; treads of 9 1/2 in or more, risers of 7 3/4 in or less, tread times riser between 70 and 75
YC,HC_=-3.20,2.85   # the cellar: deep enough for boilers and their pipes
Bs.cellar(PLAN,[('cst','Cellar stair',1.54,xi,-zi,-4.12,TIL,1.2,'conc'),('chall','Cellar hall',-3.15,3.15,-4.0,-.20,TIL,.1,'plain'),('mech','Boiler room',-xi,-3.27,-zi,-.20,Bs.CO,.6,'conc'),('laun','Laundry room',3.27,xi,-4.0,-.20,TIL,-.6,'plain'),('gym','Gym',-xi,-.20,3.60,zi,OAK,.4,'fin'),('stor','Storage cages',-.08,xi,-.08,zi,Bs.CO,-.4,'conc'),('l9','Elevator',LX-.97,LX+.97,LZ-.97,LZ+.97,OAK,0,'plain')],
 [(0,1,1.95,2.85,2.05),(1,2,-2.55,-1.60,2.05),(1,3,-2.55,-1.60,2.05),(1,5,.80,1.75,2.05),(1,6,LX-.46,LX+.46,2.05)],dict(b=r_('back'),x0=1.60,x1=5.55,z0=-zi,z1=-zi+SW,ax=0,s=-1,n=16,well=[1.60+.30,5.55,-zi,-zi+SW],main=1),y=YC,h=HC_)
for q in PLAN['stairs']:
    if q.get('ax')==0:q['stack']=1   # the flight above stands on the cellar's opening
S1=len(PLAN['rooms']);PLAN['rooms'].append(R('st1','Service stair',-.66,xi,-zi,-5.34,TIL,1.2,F1,2.80));PLAN['under'][S1]='plain'
PLAN['stairs'].append(dict(a=r_('back'),b=S1,x0=.35,x1=5.63,z0=-zi,z1=-zi+SW,ax=0,s=-1,n=21,well=[.35,4.15,-zi,-zi+SW],main=1,stack=1))
for _q,_k in((('trash','Trash and recycling room',-.66,1.42,-zi,-4.12,Bs.CO,1.2),'conc'),(('emach','Elevator machine room',-3.15,-.78,-zi,-6.18,Bs.CO,-1.5),'conc'),(('plant','Pump and meter room',-xi,-1.52,-.08,3.48,Bs.CO,.5),'conc'),(('gpass','Way to the gym',-1.40,-.20,-.08,3.48,TIL,pi),'plain')):   # these came later: they stand after the stair, so that the numbers of the others stay
    PLAN['under'][len(PLAN['rooms'])]=_k;PLAN['rooms'].append((*_q,YC,HC_))
_i={q[0]:i for i,q in enumerate(PLAN['rooms'])};PLAN['doors']+=[(_i[p],_i[q],*r) for p,q,*r in(('chall','trash',.40,1.30,2.05),('emach','mech',-7.30,-6.50,2.05),('chall','plant',-2.60,-1.65,2.05),('plant','mech',-5.45,-4.50,2.05),('chall','gpass',-1.25,-.35,2.05),('gpass','gym',-1.25,-.35,2.05))]
PLAN['win']+=[(S1,0,4.18,5.62,.75,2.47,2),(S1,3,-6.92,-5.48,.75,2.47,2)]
SPAN=[T,U,V]+[round(F1+k*FH,2) for k in range(NF-1,-1,-1)]+[0.,YC]   # every floor the elevator stops at
PLAN['cross']=[dict(to='penta',room=S1,r='sw2'),dict(to='pentd',r='sst',box=[.30,.70,-7.50,-6.65,V],at=[1.26,-7.07,-pi/2,V])]   # where the way goes on in another part of the tower
PLAN['lift']=dict(cx=LX,cz=LZ,r=LR,a=pi/2,solid=1,rooms=[r_('sol'),r_('landu'),r_('hall'),r_('lobby'),KI+1],cells=[r_('l3'),r_('l2'),r_('l1'),r_('l0'),KI+6],names=['Roof garden','Upstairs bedrooms','Penthouse','Lobby','Cellar'],tags=['R','P2','P','L','C'])
PLAN['lift']['span']=SPAN
BAY=dict(f=(-4.90,-1.65,1.65,4.90),s=(-6.20,-3.10,0.,3.10,6.20))   # the middles of the windows of the tower, front and sides
BALC={1:((-2.65,-.65),(.65,2.65)),3:((-2.65,-.65),(.65,2.65)),5:((-2.65,-.65),(.65,2.65)),6:((-2.65,2.65),)}   # balconies of the tower: floor (counted from the one above the lobby), from, to
def kind(k,w,c):   # what is in this bay: a real window of the home behind it, a door to a balcony, or (where the service stair runs past) a dark one
    if w==0 and c==1.65:return 'b'
    return 'd' if w==2 and k in BALC and abs(c)<2 else 'w'
def homes(want='wd',floors=range(NF)):   # the openings of the homes in the tower: side, from, to, bottom, top, face, kind, floor
    o=[]
    for k in floors:
        y=F1+k*FH
        for w in range(4):
            at=(-Z_,-X_,Z_,X_)[w]
            for c in BAY['f' if w in(0,2) else 's']:
                q=kind(k,w,c)
                if q in want:o.append((w,c-.72,c+.72,y+(.75 if q!='d' else 0.),y+(2.47 if q!='d' else 2.35),at,q,k))
    return o
SST=((0,1.30,2.0,V+1.35,V+2.35,-Z_),(0,3.0,4.40,V+.75,V+2.45,-Z_))   # where the service stair comes up behind the penthouse
def blind():return [q[:6] for q in homes('b')]
def opens(PL=None):   # every opening of the rooms, on the outer face of the thick wall
    o=[]
    for r,w,a,b,lo,hi,n in WIN:
        if r>=len(ROOMS) or r>=KI:continue
        z=ROOMS[r];at=(z[4]-D_,z[2]-D_,z[5]+D_,z[3]+D_)[w];o.append((w,a,b,lo+z[8],hi+z[8],at,r))
    return o
def dopens():
    o=[]
    for a,b,p,q,h in DOORS:
        if (a>=EXT)==(b>=EXT):continue
        i,x=(a,b) if b>=EXT else (b,a);z,y=ROOMS[i],ROOMS[x]
        w=2 if abs(y[4]-z[5])<.25 else 0 if abs(z[4]-y[5])<.25 else 3 if abs(y[2]-z[3])<.25 else 1;o.append((w,p,q,z[8],z[8]+h,(z[4]-D_,z[2]-D_,z[5]+D_,z[3]+D_)[w],i))
    return o
PX0,PX1,PZ0,PZ1=hall[0]-D_,hall[1]+D_,LZ-.97-D_,hall[3]+D_   # the pavilion on the roof, with the elevator's head behind it
RB=.62   # the solid foot of the parapets; an iron rail stands on it
YR0,YR1=F1+.30,V-.10
def ribs():   # brick ribs between the windows of the tower: side, middle, width
    o=[]
    for w in range(4):
        e=X_ if w in(0,2) else Z_;C=BAY['f' if w in(0,2) else 's']
        for c in[(p+q)/2 for p,q in zip(C,C[1:])]+[-e+.55,e-.55]:o.append((w,c,.42 if abs(c)<e-.7 else .70))
    return o
CHX,CHZ=-3.30,1.55   # the chimney of the two fireplaces
def planes(PL,wins,doors):
    s=Shell(PL,[q[:6] for q in opens()]+[q[:6] for q in homes('wb')]+list(SST),[q[:6] for q in dopens()]+[q[:6] for q in homes('d')],EXT);W=s.wall
    def ring(x0,x1,z0,z1,y0,y1,m,skip=()):
        for w,a,b,at in((0,x0,x1,z0),(1,z0,z1,x0),(2,x0,x1,z1),(3,z0,z1,x1)):
            if w not in skip:W(w,m,a,b,y0,y1,at)
    ring(-X_,X_,-Z_,Z_,GY,-.02,3);ring(-X_,X_,-Z_,Z_,-.02,F1+.02,1)
    for k in range(NF):ring(-X_,X_,-Z_,Z_,F1+.02 if k==0 else F1+k*FH,F1+(k+1)*FH if k<NF-1 else V-.03,0)
    ring(-X_,XE,-Z_,ZP,V-.03,U-.03,0);ring(-X_,XE,-Z_,ZU,U-.03,T-.03,0);ring(PX0,PX1,PZ0,PZ1,T-.03,TT,0)
    fl=lambda x0,x1,z0,z1,y:s.PL.append((EXT,22,(x0,y,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0),COL[2],[]))
    def block(x0,x1,z0,z1,y0,y1,skip=()):
        for w,a,b,at in((0,x0,x1,z0),(1,z0,z1,x0),(2,x0,x1,z1),(3,z0,z1,x1)):
            if w not in skip:s.PL.append((EXT,20,(a,y1,at) if w in(0,2) else (at,y1,a),(1,0,0) if w in(0,2) else (0,0,1),(0,-1,0),b-a,y1-y0,NW[w],COL[0],[]))
    for w,c,l in ribs():
        q=.10;at=(-Z_,-X_,Z_,X_)[w];lo,hi=(at,at+q) if w>1 else (at-q,at)
        if w in(0,2):block(c-l/2,c+l/2,lo,hi,YR0,YR1,(2-w,))
        else:block(lo,hi,c-l/2,c+l/2,YR0,YR1,(4-w,))
    pt=.24   # parapets: the wall goes on up, and has an inner face
    for y,x0,x1,z0,z1,sk in((V,-X_,X_,-Z_,Z_,()),(U,-X_,XE,-Z_,ZP,()),(T,-X_,XE,-Z_,ZU,())):
        zz={V:ZP,U:ZU,T:-Z_}[y]
        runs=[(2,x0,x1,z1)]+[(1,zz,z1,x0)]+[(3,(-Z_ if y in(V,T) else zz),z1,x1)]+([(0,XE,x1,z0)] if y==V else [(0,x0,x1,z0)] if y==T else [])
        for w,a,b,at in runs:
            W(w,0,a,b,y-.03,y+RB,at);k=(0,3,0,1)[0] if 0 else {0:2,1:3,2:0,3:1}[w];W(k,0,a+.02,b-.02,y-.03,y+RB,at-pt if w>1 else at+pt)
    block(CHX-.31,CHX+.31,CHZ-.575,CHZ+.575,T-.03,T+2.95)
    for w,a,b,at in((0,PX0,PX1,PZ0),(1,PZ0,PZ1,PX0),(2,PX0,PX1,PZ1),(3,PZ0,PZ1,PX1)):W(w,0,a,b,TT,TT+.28,at);W({0:2,1:3,2:0,3:1}[w],0,a+.02,b-.02,TT-.14,TT+.28,at-pt if w>1 else at+pt)
    e=.02;fl(-X_+e,X_-e,ZP-e,Z_-e,V-.05);fl(XE-e,X_-e,-Z_+e,ZP,V-.05);fl(-X_+e,XE-e,ZU-e,ZP-e,U-.05);fl(-X_+e,XE-e,-Z_+e,ZU-e,T-.05);fl(PX0+e,PX1-e,PZ0+e,PZ1-e,TT-.12)
    for x,y,z0,z1 in((-1.70,G,Z_,9.90),(1.70,G,Z_,9.90)):W(1 if x<0 else 3,1,z0,z1,GY,-.03,x)
def strut(m,mat,a,b,r=.02,n=6):K.tube(m,mat,np.array([a,b],float),r,n)
def casement(t,glass):
    bar=t.bar;SP='mgreen'
    out=lambda w:1 if w>1 else -1
    def frame(w,a,b,lo,hi,at,real,n=2,head=True,seed=0,sill=True):   # a steel casement deep in the wall, a stone sill
        c=(a+b)/2;m=(lo+hi)/2;W_=b-a;H_=hi-lo;q=-.075
        if real:glass.append((w,a,b,lo,hi,at-.09*out(w)))
        for u in(a+.018,b-.018):bar(w,u,m,at,q,.036,H_,.04,'black')
        for y in(lo+.018,hi-.018):bar(w,c,y,at,q,W_,.036,.04,'black')
        k=max(1,round(W_/.72))
        for i in range(1,k):bar(w,a+W_*i/k,m,at,q,.045,H_,.045,'black')
        r=max(2,round(H_/.52))
        for i in range(1,r):bar(w,c,lo+H_*i/r,at,q,W_,.018,.025,'black')
        for i in range(k):bar(w,a+W_*(i+.5)/k,m,at,q,.016,H_,.025,'black')
        if sill:bar(w,c,lo-.045,at,.045,W_+.16,.09,.16)
        if head:bar(w,c,hi+.09,at,.012,W_+.16,.18,.03)
        if not real:   # a dark room behind, with a shade drawn some way down; here and there a lamp is on
            z=(seed*7919)%97/97;bar(w,c,m,at,-.17,W_,H_,.02,'black');d=(.18,.32,.45,.62,.95)[seed*5%5 if 0 else int(z*5)]*H_
            bar(w,c,hi-d/2,at,-.145,W_-.05,d,.012,'lampg' if int(z*97)%4==0 else 'canvas')
            for u in(a+.006,b-.006):bar(w,u,m,at,-.07,.012,H_,.16)
            for y in(lo+.006,hi-.006):bar(w,c,y,at,-.07,W_,.012,.16)
    return frame
def balcony(t,x0,x1,y):   # a stone slab on two stepped brackets, an iron rail with a fan in every panel
    B=t.B;z0,z1=Z_,Z_+1.05;c=(x0+x1)/2;W_=x1-x0;B(W_+.12,.13,z1-z0+.10,(c,y-.085,(z0+z1)/2+.01));B(W_,.07,z1-z0-.06,(c,y-.185,(z0+z1)/2-.03))
    for u in((x0+.22,x1-.22) if W_<3 else (x0+.22,c,x1-.22)):
        for i,(d,h) in enumerate(((.80,.12),(.56,.14),(.30,.18))):B(.20,h,d,(u,y-.22-(0,.12,.26)[i]-h/2,z0+d/2))
    for a,b,al,at in((x0+.03,x1-.03,1,z1-.03),(z0,z1-.03,0,x0+.03),(z0,z1-.03,0,x1-.03)):
        p=(lambda u,h:(u,y+h,at)) if al else (lambda u,h:(at,y+h,u));r=0 if al else pi/2;L=b-a
        B(L+.04,.045,.055,p((a+b)/2,1.05),'black',ry=r);B(L,.028,.028,p((a+b)/2,.10),'black',ry=r);B(L,.022,.022,p((a+b)/2,.90),'black',ry=r);n=max(2,round(L/.118))
        for i in range(1,n):B(.016,.80,.016,p(a+L*i/n,.50),'black')
        for u in(a,b) if al else (b,):B(.045,1.12,.045,p(u,.56),'black');B(.075,.075,.075,p(u,1.14),'black')
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;L_='ext';SP='mgreen'
    frame=casement(t,glass)
    for i,(w,a,b,lo,hi,at) in enumerate(blind()):frame(w,a,b,lo,hi,at,False,head=False,seed=i+1)
    for w,a,b,lo,hi,at,q,k in homes()+[(*q,'w',NF) for q in SST]:   # the homes of the tower: their own rooms are behind this glass
        frame(w,a,b,lo,hi,at,True,head=q=='d' or k==NF,sill=q=='w')
        for u in(a+.006,b-.006):bar(w,u,(lo+hi)/2,at,-.07,.012,hi-lo,.14)
        for y in(lo+.006,hi-.006):bar(w,(a+b)/2,y,at,-.07,b-a,.012,.14)
    for k,l in BALC.items():
        for x0,x1 in l:balcony(t,x0,x1,F1+k*FH)
    for w,a,b,lo,hi,at,r in opens():
        frame(w,a,b,lo,hi,at,True)
        for u in(a+.006,b-.006):bar(w,u,(lo+hi)/2,at,-.07,.012,hi-lo,.14)
        for y in(lo+.006,hi-.006):bar(w,(a+b)/2,y,at,-.07,b-a,.012,.14)
    for w,a,b,lo,hi,at,r in dopens():   # stone round every door
        if r==0:continue
        c=(a+b)/2
        for u in(a-.06,b+.06):bar(w,u,(lo+hi)/2,at,.015,.12,hi-lo,.04)
        bar(w,c,hi+.08,at,.02,b-a+.24,.16,.05);bar(w,c,lo-.02,at,-.02,b-a+.10,.045,.22)
    # the tower: ribs of brick between the windows run up to stone tops; cast panels with a fan between floor and floor
    for w,c,l in ribs():
        at=(-Z_,-X_,Z_,X_)[w];flush=(w==1) or (w==0 and c<XE)   # where the wall goes straight on up, the stone tops stand on it
        for i in range(3):bar(w,c,YR1+.06+.20*i,at,.05,l-.10*i,.22,.13-.02*i)
    for w in range(4):
        at=(-Z_,-X_,Z_,X_)[w];F='f' if w in(0,2) else 's';C=BAY[F];e=X_ if F=='f' else Z_
        for c in C:
            for k in range(NF):
                y=F1+k*FH+.75;h=FH-1.72;yb=y-h+.10 if k else F1+.32;yt=y-.12
                if w==2 and k in BALC and abs(c)<2:yt=F1+k*FH-.24
                bar(w,c,(yb+yt)/2,at,.012,1.44,yt-yb,.03,SP)
                if k:
                    for j in range(5):   # the fan
                        f=(j-2)*.42;l=.40;bar(w,c+sin(f)*l*.62,yb+.16+cos(f)*l*.62,at,.034,.035,l,.02,SP,rz=-f if w in(0,2) else f)
                    bar(w,c,yb+.12,at,.034,.34,.06,.022,SP)
        # the stone foot: joints, a stepped course, a belt under the brick
        bar(w,0,-.02,at,.05,2*e+.10,.26,.10)
        for i in range(1,7):bar(w,0,.16+i*.55,at,.002,2*e+.004,.022,.008,'black') if 0 else None
        for y,h,q in((F1+.16,.26,.10),(F1+.03,.10,.15),(F1-.10,.14,.05)):bar(w,0,y,at,q/2,2*e+2*q,h,q)
        for c in np.arange(-e+.35,e-.2,.62):bar(w,c,F1-.32,at,.03,.30,.20,.06);bar(w,c,F1-.32,at,.05,.14,.12,.06)
    # terraces: a low stone wall with an iron rail between stout posts; the pavers
    def parapet(al,at,a,b,y,o,lamp=()):   # al: runs along x; o: which way is out; from a to b
        L=b-a;c=(a+b)/2;p=(lambda u,yy,q=0.:(u,yy,at+q)) if al else (lambda u,yy,q=0.:(at+q,yy,u));bl=lambda u,yy,W_,H_,d,mat='ext',q=0.:B(*((W_,H_,d) if al else (d,H_,W_)),p(u,yy,q),mat)
        bl(c,y+RB+.035,L+.04,.07,.32);n=max(1,round(L/2.4))
        for i in range(n+1):
            u=a+.17+(L-.34)*i/n;bl(u,y+.52,.34,1.24,.34);bl(u,y+1.17,.42,.08,.42);bl(u,y+1.235,.26,.06,.26);bl(u,y+.62,.14,.62,.37)
        for i in range(n):
            u0,u1=a+.17+(L-.34)*i/n+.17,a+.17+(L-.34)*(i+1)/n-.17
            bl((u0+u1)/2,y+1.07,u1-u0,.045,.05,'black');bl((u0+u1)/2,y+RB+.13,u1-u0,.025,.03,'black');k=max(2,round((u1-u0)/.125))
            for j in range(1,k):bl(u0+(u1-u0)*j/k,y+.90,.016,.33,.016,'black')
            bl((u0+u1)/2,y+.90,.13,.13,.012,'black') if 0 else None
    parapet(True,Z_-.17,-X_,X_,V,1);parapet(False,X_-.17,-Z_,Z_-.34,V,1);parapet(True,-Z_+.17,XE,X_-.34,V,-1);parapet(False,-X_+.17,ZP,Z_-.34,V,-1)
    parapet(True,ZP-.17,-X_,XE,U,1);parapet(False,-X_+.17,ZU,ZP-.34,U,-1);parapet(False,XE-.17,ZU,ZP-.34,U,1)
    parapet(True,ZU-.17,-X_,XE,T,1);parapet(False,-X_+.17,-Z_,ZU-.34,T,-1);parapet(False,XE-.17,-Z_,ZU-.34,T,1);parapet(True,-Z_+.17,-X_+.34,XE-.34,T,-1)
    def pave(x0,x1,z0,z1,y):
        m=t.g(EXT,'stonec');s=.60;nx,nz=max(1,round((x1-x0)/s)),max(1,round((z1-z0)/s));P=[];F=[];N=[];C=[]
        for i in range(nx):
            for j in range(nz):
                a,b=x0+(x1-x0)*i/nx+.006,x0+(x1-x0)*(i+1)/nx-.006;c,d=z0+(z1-z0)*j/nz+.006,z0+(z1-z0)*(j+1)/nz-.006;k=len(P);v=.84+.16*((i*7+j*3)%5)/4;P+=[(a,y,c),(a,y,d),(b,y,d),(b,y,c)];F+=[(k,k+1,k+2),(k,k+2,k+3)];C+=[(v,v,v)]*4
        P=np.array(P);m.add('stonec',P,np.array(F),P[:,[0,2]],np.array(C),np.tile((0,1.,0),(len(P),1)))
    pave(-X_+.3,X_-.3,ZP,Z_-.3,V-.026);pave(XE,X_-.3,-Z_+.3,ZP,V-.026);pave(-X_+.3,XE-.3,ZU,ZP-.3,U-.026);pave(-X_+.3,PX0,-Z_+.3,ZU-.3,T-.026);pave(PX0,XE-.3,PZ1,ZU-.3,T-.026);pave(PX1,XE-.3,-Z_+.3,PZ1,T-.026);pave(-1.70,1.70,Z_,9.90,-.026)
    # the penthouse walls: stone corners, a stepped band under each terrace
    for x0,x1,z0,z1,y in((-X_,XE,-Z_,ZP,U),(-X_,XE,-Z_,ZU,T),(PX0,PX1,PZ0,PZ1,TT)):
        for w,a,b,at in((0,x0,x1,z0),(1,z0,z1,x0),(2,x0,x1,z1),(3,z0,z1,x1)):
            for h,yy,q in((.20,y-.16,.05),(.08,y-.30,.09)):bar(w,(a+b)/2,yy,at,q/2,b-a+2*q,h,q)
            n=max(2,round((b-a)/.8))
            for i in range(n):bar(w,a+(b-a)*(i+.5)/n,y-.47,at,.02,.16,.24,.04);bar(w,a+(b-a)*(i+.5)/n,y-.63,at,.012,.08,.10,.03)
    for w,a,b,at in((0,PX0,PX1,PZ0),(1,PZ0,PZ1,PX0),(2,PX0,PX1,PZ1),(3,PZ0,PZ1,PX1)):bar(w,(a+b)/2,TT+.30,at,-.10,b-a+.10,.07,.32)
    # the front door: a stepped stone frame, lanterns, bronze above; a long canopy to the street
    zf=Z_
    for i,(x,W_,h,d) in enumerate(((1.86,.34,3.25,.10),(1.99+.12,.20,2.95,.07))):
        for e in(-1,1):B(W_,h,d,(e*x,h/2-.02,zf+d/2))
    B(4.0,.34,.12,(0,3.08,zf+.06));B(3.2,.24,.10,(0,3.36,zf+.05));B(2.2,.20,.08,(0,3.57,zf+.04));B(1.1,.16,.06,(0,3.74,zf+.03));B(3.34,.40,.05,(0,2.72,zf+.0),'brass')
    for j in range(-9,10):B(.030,.34,.02,(j*.165,2.72,zf+.032),'brass')
    for x in(-.935,.935):B(.13,2.55,.10,(x,1.275,zf-.02),'brass')
    y0=2.86;za,zb=zf+.10,zf+3.60;m=t.g(EXT,'canvas');w2=1.30;n=9;A=np.linspace(0,pi,n);prof=[(-w2,y0-.32)]+[(-w2*cos(a),y0+.38*sin(a)) for a in A]+[(w2,y0-.32)]   # the canopy: cloth over hoops, a scalloped edge
    P=np.array([(x,y,z) for z in np.linspace(za,zb,8) for x,y in prof]);k=len(prof);F=[]
    for i in range(7):
        for j in range(k-1):a_=i*k+j;F+=[(a_,a_+k,a_+1),(a_+1,a_+k,a_+k+1)]
    F=np.array(F);c_=P[F].mean(1)-np.array([0,y0-.2,0]);c_[:,2]=0;nn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F[(nn*c_).sum(1)<0]=F[(nn*c_).sum(1)<0][:,::-1]
    Nv=np.array([(-cos(a)*.7,.3+sin(a),0) for a in np.r_[0,A,pi]]);Nv/=np.linalg.norm(Nv,axis=1)[:,None];Nv=np.tile(Nv,(8,1));C=(.13,.32,.22);m.add('canvas',P,F,P[:,[0,2]],C,Nv);m.add('canvas',P-Nv*.006,F[:,::-1],P[:,[0,2]],tuple(q*.8 for q in C),-Nv)
    Q=np.array([(x,y,zb) for x,y in prof]+[(x,max(y-.0,y0-.32) if 0 else y0-.32,zb) for x,y in prof]);f=np.array([q for j in range(k-1) for q in((j,j+k,j+1),(j+1,j+k,j+k+1))]);f0=np.where((np.cross(Q[f[:,1]]-Q[f[:,0]],Q[f[:,2]]-Q[f[:,0]])[:,2]<0)[:,None],f[:,::-1],f);m.add('canvas',Q,f0,Q[:,[0,1]],C,np.tile((0,0,1.),(len(Q),1)));m.add('canvas',Q-(0,0,.006),f0[:,::-1],Q[:,[0,1]],C,np.tile((0,0,-1.),(len(Q),1)))
    bm=t.g(EXT,'brass')
    for z in(zf+1.95,zb-.08):
        for e in(-1,1):t.lathe([(0,0),(.06,0),(.06,.03),(.026,.05),(.026,y0-.30-GY),(0,y0-.30-GY)],(e*(w2-.03),GY if z>9.9 else 0 if 0 else (GY if z>9.90 else -.01),z),10,'brass')
        K.tube(bm,'brass',np.array([(-(w2-.03)*cos(a),y0-.02+.37*sin(a),z) for a in np.linspace(0,pi,13)]),.016,6)
    t.steps(-1.70,1.70,9.90,1,1,'stonec')
    for e in(-1,1):B(.12,.34,.12,(e*2.14,2.10,zf+.17),'black');B(.09,.26,.09,(e*2.14,2.10,zf+.17),'lampg') if 0 else [B(.012,.30,.012,(e*2.14+u,2.10,zf+.17+v),'brass') for u in(-.07,.07) for v in(-.07,.07)];B(.17,.03,.17,(e*2.14,2.27,zf+.17),'brass');B(.17,.03,.17,(e*2.14,1.93,zf+.17),'brass');B(.05,.05,.16,(e*2.14,2.02,zf+.07),'brass')
    # chimneys, vents, and the tank that every tall building of that town carries
    cx,cz=CHX,CHZ;B(.78,.10,1.31,(cx,T+2.98,cz));B(.70,.08,1.23,(cx,T+3.07,cz));[t.lathe([(0,0),(.11,0),(.095,.12),(.09,.42),(.12,.46),(.12,.52),(0,.52)],(cx,T+3.10,cz+o),10,'terra') for o in(-.28,.28)]
    qx,qz,qr,ql=.98,-6.05,1.16,3.05   # the tank
    for sx in(-1,1):
        for sz in(-1,1):
            x,z=qx+sx*.80,qz+sz*.80;B(.13,ql,.13,(x,T+ql/2-.03,z),'steel');B(.32,.05,.32,(x,T+.02,z),'steel')
        for y in(1.0,2.05):B(.05,.05,1.6,(qx+sx*.80,T+y,qz),'steel');B(1.6,.05,.05,(qx,T+y,qz+sx*.80),'steel')
        strut(t.g(EXT,'steel'),'steel',(qx+sx*.80,T+.10,qz-.80),(qx+sx*.80,T+1.0,qz+.80),.014);strut(t.g(EXT,'steel'),'steel',(qx-.80,T+.10,qz+sx*.80),(qx+.80,T+1.0,qz+sx*.80),.014);strut(t.g(EXT,'steel'),'steel',(qx+sx*.80,T+1.05,qz+.80),(qx+sx*.80,T+2.0,qz-.80),.014);strut(t.g(EXT,'steel'),'steel',(qx+.80,T+1.05,qz+sx*.80),(qx-.80,T+2.0,qz+sx*.80),.014)
    for o in np.linspace(-.8,.8,5):B(2.1,.14,.10,(qx,T+ql+.02,qz+o),'cedar')
    yb=T+ql+.09;n=30;hh=2.35;[B(2*pi*qr/n-.008,hh,.05,(qx+qr*cos(a),yb+hh/2,qz+qr*sin(a)),'cedar',ry=pi/2-a) for a in np.arange(n)*2*pi/n];t.lathe([(0,0),(qr-.02,0),(qr-.02,.06),(0,.06)],(qx,yb,qz),28,'cedar')
    for y in(.15,.45,.80,1.20,1.65,2.15):t.lathe([(qr+.022,0),(qr+.040,0),(qr+.040,.035),(qr+.022,.035)],(qx,yb+y,qz),28,'steel')
    t.lathe([(0,.0),(qr+.16,0),(qr+.16,.03),(.06,.86),(.05,.98),(0,1.0)],(qx,yb+hh,qz),28,'cedar');K.tube(t.g(EXT,'steel'),'steel',np.array([(qx+.2,yb,qz),(qx+.2,T,qz)]),.05,8)
    lx=qx-qr-.12   # its ladder stands on the roof of the pavilion
    for x in(-.2,.2):K.tube(t.g(EXT,'steel'),'steel',np.array([(lx,TT-.02,qz+x),(lx,yb+hh,qz+x)]),.014,5)
    for y in np.arange(TT+.28,yb+hh,.32):K.tube(t.g(EXT,'steel'),'steel',np.array([(lx,y,qz-.2),(lx,y,qz+.2)]),.011,5)
    chute_top(t,-.37,-4.905);siamese(t,3.02)
    for x,z in((-5.6,-7.2),(4.2,-7.2)):t.lathe([(0,0),(.075,0),(.075,1.5),(.15,1.55),(.15,1.62),(0,1.75)],(x,T-.03,z),10,'steel')
def chute_top(t,x,z):   # the trash chute goes on straight up and ends more than 4 ft above the roof, under a metal cap with glass
    B=t.B;h=1.30;y=TT-.10;B(.70,h+.10,.70,(x,y+(h+.10)/2,z),'brick');y=TT+h;B(.82,.07,.82,(x,y+.035,z),'stonec');y+=.07
    for a in(-1,1):
        for b in(-1,1):B(.045,.26,.045,(x+a*.29,y+.13,z+b*.29),'steel')
    for k in range(3):[B(.60,.012,.07,(x,y+.05+.08*k,z+e*.30),'steel') for e in(-1,1)];[B(.07,.012,.60,(x+e*.30,y+.05+.08*k,z),'steel') for e in(-1,1)]
    B(.50,.25,.50,(x,y+.125,z),'black');y+=.26;m=t.g(EXT,'steel');r=.42;a=np.array((x,y+.24,z));C=[np.array((x+u*r,y,z+v*r)) for u,v in((-1,-1),(-1,1),(1,1),(1,-1))]
    for i in range(4):
        p,q=C[i],C[(i+1)%4];n=np.cross(q-p,a-p);n=n/np.linalg.norm(n);f=[[0,1,2]]
        if n[1]<0:n=-n;f=[[0,2,1]]
        m.add('steel',np.array([p,q,a]),np.array(f),np.array([(0,0),(1,0),(.5,1.)]),None or np.ones((3,3)),np.tile(n,(3,1)));K.tube(m,'steel',np.array([p,a]),.016,5)
    B(2*r+.03,.03,2*r+.03,(x,y,z),'steel')
def siamese(t,x):   # the red twin inlet on the street, where the fire engine feeds the standpipe
    B=t.B;z=Z_+.02;y=.62;B(.46,.24,.03,(x,y,z),'pred');m=t.g(EXT,'pred');K.tube(m,'pred',np.array([(x,y,z),(x,y,z+.09)]),.075,12)
    for e in(-1,1):
        a=np.array((x+e*.02,y,z+.07));d=np.array((e*.55,-.12,.83));d/=np.linalg.norm(d);K.tube(m,'pred',np.array([a,a+d*.13]),.050,12);K.tube(t.g(EXT,'brass'),'brass',np.array([a+d*.125,a+d*.165]),.058,12);K.tube(t.g(EXT,'brass'),'brass',np.array([a+d*.165,a+d*.185]),.018,6)
def stairbars(g,room,w,a,b,y,lo=.75):   # a window beside a stair gets bars up to 3 ft 6 in
    m=g(room,'black');at=(-zi,-xi,zi,xi)[w];o=(-1,-1,1,1)[w]*.03
    for h in np.arange(1.07,lo+.03,-.107):
        for_=[(a,y+h,at+o),(b,y+h,at+o)] if w in(0,2) else [(at+o,y+h,a),(at+o,y+h,b)];K.tube(m,'black',np.array(for_),.011,8)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    I={q[0]:i for i,q in enumerate(RMS)}
    stairbars(g,S1,0,4.18,5.62,F1);stairbars(g,S1,3,-6.92,-5.48,F1)
    for n,x,z,r in(('living',.85,3.1,.62),('dining',-4.9,3.1,.44),('lobby',0,2.0,.60)):   # stepped plaster rings on the ceiling
        i=I[n];m=g((i,4),'white');y=Y0[i]+HH[i]
        for k in range(4):P,F,U_=K.lathe([(0,-.022*(4-k)),(r*(1.6-.35*k),-.022*(4-k)),(r*(1.6-.35*k),0),(0,0)][::-1] if 0 else [(0,-.018*(k+1)),(r*(1.6-.35*k),-.018*(k+1)),(r*(1.6-.35*k),0)],40);m.add('white',P+np.array([x,y,z]),F,U_)
    for h,l in(('lobby','l0'),('hall','l1'),('landu','l2'),('sol','l3'),('chall','l9')):   # the elevator's place: jambs and lintel close to its round doors
        i=I[l];y=Y0[i];z0,z1=LZ+.80,LZ+.97;m=g(i,'brass')
        for e in(-1,1):vic.bx(m,'brass',.05,2.12,z1-z0,(LX+e*.485,y+1.06,(z0+z1)/2))
        vic.bx(m,'brass',1.02,.10,z1-z0,(LX,y+2.17,(z0+z1)/2));vic.bx(m,'brass',1.02,.012,.30,(LX,y+.004,LZ+.98))
    firedoor(g,I['pass'],.70,-7.50,-6.65,V,-1)
def firedoor(g,room,x,z0,z1,y,s,label=True):   # a painted steel door in a steel frame, closed: its face looks to s (+1 or -1 along x)
    c=(z0+z1)/2;h=2.10;m=g(room,'white');b=lambda mt,w,hh,d,yy,z,q,C=None:vic.bx(m if 0 else g(room,mt),mt,d,hh,w,(x+s*q,y+yy,z))
    for z in(z0-.045,z1+.045):b('steel',.09,h+.09,.05,(h+.09)/2,z,.025)
    b('steel',z1-z0+.18,.09,.05,h+.045,c,.025);b('white#47614f',z1-z0-.01,h-.01,.035,h/2,c,.0175);b('steel',z1-z0-.10,.20,.004,.12,c,.037)
    b('black',.24,.62,.012,1.52,c+.0,.040);b('white#39454a',.19,.57,.004,1.52,c,.047)   # a narrow pane
    for i in range(4):b('steel',.004,.57,.003,1.52,c-.07+.047*i,.050)
    b('steel',z1-z0-.16,.035,.03,.98,c,.075);[b('steel',.05,.07,.06,.98,z,.05) for z in(z0+.12,z1-.12)]   # the bar you push
REG=dict(n='Apartment tower',model='Apartment tower',style='Apartment tower',look=0,after='factory',heat='rad()',tp="[('bt_porc','#9fb39b'),('bt_porc','#2f3336'),('bt_porc',None)]",ent=['lobby',0,6.4,0],
 note='After 1916 New York City made tall buildings step back as they rose, so that daylight could reach the street. The steps became terraces, and rooms on the roof that had been for staff turned into the most wanted apartments in town.',
 hs=dict(sky='sky2',yr=1930,sz='Large',r0=9,d='An apartment tower with its best home on top: a two-floor penthouse with terraces on three levels, a library, a curving stair, a sun room and a garden on the roof under a wooden water tank. The elevator takes you up from the lobby.'),
 lot="""n='Apartment tower',D=17.6,gy=.30,dx=9.9,px=0,front=(0,10.6),drive=(2.0,1.4),ground='lawn',yard='pent',lab=43.0,letter='mblack',
  body=[(-6.90,6.90,-8.0,8.0)],flat=[(-1.70,1.70,8.0,9.90)],step=[(-1.70,1.70,9.90,10.20,-.02,-.30)],
  low=[],path=[(0,12.4),(0,11.4),(0,10.4)],back=[(3.0,-11.0),(3.0,-10.0),(3.0,-9.0)],wstep=[(-1.70,1.70,9.70,10.6)],edge=[(-1.70,1.70,8.0,9.90)],
  lamps=[(-2.14,8.17,2.1,.7),(2.14,8.17,2.1,.7)],park=[('car_classic',9.9,1.2,'#2f3b46',0,.0)]""",
 yard="")
