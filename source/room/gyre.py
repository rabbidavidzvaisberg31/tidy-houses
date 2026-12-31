"""A turning apartment tower of today for Dubai: the rooms stand still, the garden terraces round them turn eight degrees with every level. Our own design.
Levels: 0 storage and plant, 1 lobby (two floors high), 2 gym, snow room and gallery, 3 to 9 homes with an open sky garden on 5, 10 the club for everybody, 11 the roof with a pool of glass that pushes out past the edge.
Cut into parts by level like the ring building (gyre: 0-2, gyrea: 3-5, gyreb: 6-8, gyrec: 9-11); each stands in the same place as the whole."""
import numpy as np,make as K,vic
from math import pi,sin,cos,hypot,sqrt,radians
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
from shapely import constrained_delaunay_triangles as cdt
from ext import *
from hoop import sweep
OAK=(.58,.47,.34);TIL=(.66,.65,.62);STO=(.72,.68,.61);CON=(.46,.46,.45);PAV=(.70,.65,.56);G=0;GY=-.45;D_=.30
XI,ZI=8.0,7.7;X1_,Z_=XI+D_,ZI+D_;CX_,CZ=4.5,3.32                               # half the inside, half the outside, half the core
FH=3.3;HC=2.95;TOP=33.0;Y=lambda n:(n-1)*FH                                  # the floor of each level
LX,LZ,LR=3.46,-2.03,.95;XE,ZN,ZS=4.62,-3.44,3.44                               # the elevator; where the rooms round the core begin
RA=11.9;TURN=radians(8.)                                                        # the terraces: half their width, the turn from level to level
def R(i,n,x0,x1,z0,z1,fc,yaw,y,h=HC):return (i,n,x0,x1,z0,z1,fc,yaw,y,h)
def edge(n,a=RA,k=128,off=0.):   # the rounded square of level n: k points, counter-clockwise from above
    o=[];w=TURN*(n-2)
    for i in range(k):
        u=2*pi*i/k;r=a/(abs(cos(u))**4+abs(sin(u))**4)**.25+off;o.append((r*cos(u+w),r*sin(u+w)))
    return np.array(o)
stair=lambda n:R(f'st{n}',f'West stairs, level {n}' if n else 'West stairs, basement',-CX_,2.30,-CZ,-1.12,TIL,0,Y(n))
stair2=lambda n:R(f's{n}',f'East stairs, level {n}' if n else 'East stairs, basement',-2.30,CX_,1.12,CZ,TIL,pi,Y(n))
def core(n):
    y=Y(n);o=[R(f'lh{n}',f'Level {n} landing' if n else 'Basement landing',-CX_,CX_,-1.0,1.0,STO,1.5,y),R(f'lc{n}','Elevator',LX-.97,LX+.97,LZ-.97,LZ+.91,OAK,0,y),stair(n),stair2(n),R(f'tc{n}','Trash room' if n==0 else f'Trash chute, level {n}',-CX_,-2.42,1.12,CZ,CON,2.5,y)]
    return o,[(f'lh{n}',f'lc{n}',LX-.46,LX+.46,2.12),(f'lh{n}',f'st{n}',-4.35,-3.40,2.10),(f'lh{n}',f's{n}',3.40,4.35,2.10),(f'lh{n}',f'tc{n}',-3.95,-3.05,2.10)],[]
LO,HI=.06,2.72
def full(n,**k):   # one home all round the core; its elevator hall is its own
    y=Y(n);N={**dict(fe='Entry',fl='Living room',fk='Kitchen',fu='Laundry hall',fs='Family room',fn='Second bedroom',fh='Bedroom hall',fb='Bathroom',fx='Main bathroom',fm='Main bedroom'),**k};r=lambda i,*a:R(f'{i}{n}',f'{N[i]}, level {n}',*a,y)
    o=[r('fe',-XI,-XE,-1.0,CZ,STO,1.6),r('fl',-XI,3.40,ZS,ZI,OAK,.3),r('fk',-XI,-1.60,-ZI,ZN,OAK,2.8),r('fu',-XI,-XE,-CZ,-1.12,TIL,2.0),r('fs',-1.48,2.78,-ZI,ZN,OAK,pi),r('fn',2.90,XI,-ZI,ZN,OAK,-2.7),r('fh',XE,5.75,-CZ,CZ,STO,0),r('fb',5.87,XI,-CZ,-.06,TIL,-1.6),r('fx',5.87,XI,.06,CZ,TIL,-1.4),r('fm',3.52,XI,ZS,ZI,OAK,-.4)]
    d=lambda a,b,p,q,h=2.10:(f'{a}{n}',f'{b}{n}',p,q,h);w=lambda r,s,a,b,lo=LO,hi=HI:(f'{r}{n}',s,a,b,lo,hi)
    return o,[d('lh','fe',-.48,.48,2.3),d('fe','fl',-7.6,-5.0,2.60),d('fe','fu',-5.75,-4.85),d('fu','fk',-5.75,-4.85),d('fk','fs',-6.6,-4.6,2.45),d('fs','fn',-5.2,-4.3),d('lh','fh',-.45,.45),d('fh','fn',4.75,5.60),d('fh','fm',4.75,5.60),d('fh','fb',-1.35,-.50),d('fx','fm',6.4,7.25)],\
     [w('fe',1,-.7,3.0),w('fl',1,3.9,7.3),w('fl',2,-7.6,-5.7),w('fl',2,-1.0,3.1),w('fk',1,-7.3,-5.6,1.10,2.6),w('fk',0,-5.6,-2.0),w('fk',0,-7.6,-5.8,1.10,2.6),w('fu',1,-2.6,-1.6,1.35,2.55),w('fs',0,-1.2,2.5),w('fn',0,3.3,7.6),w('fn',3,-7.3,-4.0),w('fb',3,-2.4,-1.2,1.35,2.55),w('fx',3,1.0,2.4,1.35,2.55),w('fm',3,3.9,5.7),w('fm',2,5.9,7.6)]
def pair(n,**k):   # two homes, west and east
    y=Y(n);N={**dict(wk='Kitchen',wl='Living room',wh='Hall',wb='Bathroom',wm='Bedroom',ws='Study',ek='Kitchen',el='Living room',eh='Hall',eb='Bathroom',em='Bedroom',es='Study'),**k};r=lambda i,*a:R(f'{i}{n}',f'{N[i]}, {n} '+('West' if i[0]=='w' else 'East'),*a,y)
    o=[];D=[];W=[];d=lambda a,b,p,q,h=2.10:D.append((f'{a}{n}',f'{b}{n}',p,q,h))
    for c,s in(('w',-1),('e',1)):
        X=lambda a,b:(a,b) if s>0 else (-b,-a);w=lambda i,side,a,b,lo=LO,hi=HI:W.append((c+i+str(n),side,*(X(a,b) if side in(0,2) else (a,b)),lo,hi));S=3 if s>0 else 1
        o+=[r(c+'k',*X(XE,XI),-1.0,CZ,OAK,-s*1.6),r(c+'l',*X(.06,XI),ZS,ZI,OAK,-s*.4),r(c+'h',*X(XE,5.75),-CZ,-1.12,OAK,0),r(c+'b',*X(5.87,XI),-CZ,-1.12,TIL,-s*1.6),r(c+'m',*X(3.90,XI),-ZI,ZN,OAK,-s*2.7),r(c+'s',*X(.06,3.78),-ZI,ZN,OAK,pi)]
        d('lh',c+'k',-.45,.45);d(c+'k',c+'l',*X(5.2,7.6),2.60);d(c+'k',c+'h',*X(4.75,5.60));d(c+'h',c+'b',-2.75,-1.95);d(c+'h',c+'m',*X(4.75,5.60));d(c+'m',c+'s',-5.3,-4.45)
        w('k',S,-.7,3.0);w('l',S,3.9,7.3);w('l',2,5.7,7.6);w('l',2,.4,2.2);w('b',S,-2.7,-1.7,1.35,2.55);w('m',S,-7.3,-4.0);w('m',0,4.3,7.6);w('s',0,.4,3.4)
    return o,D,W
def l0():
    y=Y(0);o,d,w=core(0)
    o+=[R('mech','Cooling and heating plant',-XI,XI,-ZI,ZN,CON,pi,y),R('hall0','Basement hall',-XI,-XE,-CZ,CZ,CON,.8,y),R('stor','Storage cages',-XI,3.0,ZS,ZI,CON,.3,y),R('tnk','Water tanks and pumps',XE,XI,-CZ,CZ,CON,-1.5,y),R('work','Workshop of the caretaker',3.12,XI,ZS,ZI,CON,-.4,y)]
    return o,d+[('lh0','hall0',-.5,.5,2.10),('lh0','tnk',-.5,.5,2.10),('hall0','mech',-6.6,-5.6,2.20),('hall0','stor',-6.9,-5.5,2.20),('tnk','mech',5.8,6.8,2.20),('tnk','work',5.8,6.8,2.10)],w
def l1():
    o,d,w=core(1);H=FH+HC
    o+=[R('lob','Lobby',-XI,XI,ZS,ZI,STO,.2,G,H),R('mail','Mail and parcel hall',-XI,-XE,-1.0,CZ,STO,1.6,G),R('wc1','Lobby bathroom',-XI,-5.87,-CZ,-1.12,TIL,1.6,G),R('pas','Café passage',-5.75,-XE,-CZ,-1.12,STO,0,G),R('cafe','Café',-XI,1.90,-ZI,ZN,OAK,2.8,G),R('kid','Playroom',2.02,XI,-ZI,ZN,OAK,-2.8,G),R('bik','Bicycles and scooters',XE,XI,-CZ,CZ,CON,-1.4,G)]
    d+=[('lh1','mail',-.48,.48,2.40),('mail','lob',-7.7,-4.95,2.70),('mail','pas',-5.65,-4.72,2.40),('pas','cafe',-5.65,-4.72,2.40),('pas','wc1',-2.75,-1.90,2.10),('cafe','kid',-6.4,-4.6,2.45),('lh1','bik',-.48,.48,2.10),('bik','lob',4.9,5.9,2.20),('bik','kid',4.8,5.8,2.10)]
    w+=[('lob',2,-7.7,-3.2,LO,2.72),('lob',2,3.2,7.7,LO,2.72),('lob',2,-7.7,-3.2,3.45,6.0),('lob',2,-2.9,2.9,3.45,6.0),('lob',2,3.2,7.7,3.45,6.0),('lob',1,3.8,7.4,LO,2.72),('lob',1,3.8,7.4,3.45,6.0),('lob',3,3.8,7.4,LO,2.72),('lob',3,3.8,7.4,3.45,6.0),('mail',1,-.6,2.9),('wc1',1,-2.7,-1.7,1.35,2.55),
        ('cafe',1,-7.3,-4.0),('cafe',0,-7.6,-4.4),('cafe',0,-1.9,1.5),('kid',0,2.4,7.6),('kid',3,-7.3,-4.0)]
    return o,d,w
def l2():
    y=Y(2);o,d,w=core(2)
    o+=[R('gal','Gallery',-XI,-XE,-CZ,CZ,STO,1.6,y),R('gym','Gym',-XI,-.06,-ZI,ZN,OAK,2.7,y),R('snow','Snow room',.06,3.90,-ZI,ZN,(.88,.92,.96),pi,y),R('sau','Sauna',4.02,XI,-ZI,ZN,OAK,-2.7,y),R('chg','Changing room',XE,XI,-CZ,1.0,TIL,-1.6,y),R('lib','Reading nook',XE,XI,1.12,CZ,OAK,-1.0,y)]
    d+=[('lh2','gal',-.48,.48,2.40),('gal','gym',-7.2,-5.4,2.45),('gym','snow',-5.6,-4.7,2.10),('snow','sau',-5.6,-4.7,2.10),('sau','chg',5.6,6.5,2.10),('lh2','chg',-.45,.45,2.10),('chg','lib',5.0,5.9,2.10)]
    w+=[('gal',1,-2.9,2.9),('gym',1,-7.3,-4.0),('gym',0,-7.6,-4.2),('gym',0,-3.9,-.4),('snow',0,.8,3.2,1.10,2.5),('sau',0,4.6,7.4,1.10,2.5),('chg',3,-2.7,-1.2,1.35,2.55),('lib',3,1.35,3.1)]
    return o,d,w
def l5():
    o,d,w=core(5);return o,d,w
def l10():
    y=Y(10);o,d,w=core(10)
    o+=[R('sky','Sky lounge',-XI,XI,ZS,ZI,OAK,.2,y),R('astr','Star watchers’ corner',-XI,-XE,-1.0,CZ,STO,1.6,y),R('pan','Party kitchen',-XI,-XE,-CZ,-1.12,TIL,1.6,y),R('din','Long table room',-XI,.90,-ZI,ZN,OAK,2.8,y),R('cin','Movie room',1.02,XI,-ZI,ZN,OAK,-2.8,y),R('wc10','Club bathroom',XE,XI,-CZ,-1.12,TIL,-1.6,y),R('mus','Music room',XE,XI,-1.0,CZ,OAK,-1.6,y)]
    d+=[('lh10','astr',-.48,.48,2.40),('astr','sky',-7.6,-5.0,2.60),('astr','pan',-5.75,-4.85,2.10),('pan','din',-5.75,-4.85,2.10),('din','cin',-6.2,-5.0,2.20),('lh10','mus',-.45,.45,2.10),('mus','sky',5.0,6.6,2.45),('mus','wc10',5.4,6.25,2.10)]
    w+=[('sky',1,3.9,7.3),('sky',3,3.9,7.3),('sky',2,-7.6,-2.0),('sky',2,2.0,7.6),('astr',1,-.7,3.0),('pan',1,-2.6,-1.6,1.35,2.55),('din',1,-7.3,-4.0),('din',0,-7.6,-3.6),('din',0,-3.3,.6),('wc10',3,-2.6,-1.6,1.35,2.55),('mus',3,-.7,3.0)]
    return o,d,w
def l11():
    return core(11)
WHAT={0:'Storage and plant',1:'Lobby, café and playroom',2:'Gym, sauna and snow room',3:'Perfume maker · Kite maker',4:'Family with a science corner',5:'Sky garden',6:'Three generations and one long table',7:'City model builder · A friend of gold',8:'The home with a car in it',9:'Musicians’ home',10:'Sky lounge and movie room',11:'Roof with the glass pool'}
LV={0:l0,1:l1,2:l2,3:lambda:pair(3,ws='Perfume studio',es='Kite workshop'),4:lambda:full(4,fs='Science corner',fn='Children’s bedroom'),5:l5,6:lambda:full(6,fl='Living and dining room',fs='Grandparents’ sitting room',fn='Grandparents’ bedroom'),
 7:lambda:pair(7,ws='Model building room',el='Golden living room',es='Dressing room'),8:lambda:full(8,fl='Living room with a car',fs='Little workshop',fn='Guest bedroom'),9:lambda:full(9,fl='Concert room',fs='Recording studio',fn='Second bedroom'),10:l10,11:l11}
NL=11;PARTS={'':(0,1,2),'a':(3,4,5),'b':(6,7,8),'c':(9,10,11)};NAMES=('','a','b','c');HOMES=(3,4,6,7,8,9)
BW_,BZ=5.5,10.2                                                                 # the balconies: half their width, how far out
def outs(p):   # what lies outdoors
    o=[]
    if p=='':o=[R('porch','Under the terraces',-3.4,3.4,ZI+.16,11.0,PAV,0,G,2.7),R('estep','East step',XI+.16,X1_+1.10,-1.4,1.2,PAV,-pi/2,G,2.5),R('btr','Café terrace',-7.4,1.4,-11.2,-ZI-.16,PAV,pi,G,2.7)]
    for n in PARTS[p]:
        y=Y(n)
        if n in(4,6,8,9):o.append(R(f'bs{n}',f'Terrace, level {n}',-BW_,BW_,ZI+.16,BZ,PAV,0,y,2.6))
        if n in(3,7):o+=[R(f'bw{n}',f'Terrace, {n} West',-BW_,-.06,ZI+.16,BZ,PAV,0,y,2.6),R(f'be{n}',f'Terrace, {n} East',.06,BW_,ZI+.16,BZ,PAV,0,y,2.6)]
        if n==10:o.append(R('bs10','Lounge terrace',-BW_,BW_,ZI+.16,BZ,PAV,0,y,2.6))
        if n==5:o+=[R('gs','Palm garden',-XI,XI,CZ+.16,8.3,PAV,.2,y,2.75),R('gw5','West garden walk',-XI,-CX_-.16,-CZ,CZ,PAV,1.5,y,2.75),R('gn','Waterfall garden',-XI,XI,-8.3,-CZ-.16,PAV,pi,y,2.75),R('ge','East garden walk',CX_+.16,XI,-CZ,CZ,PAV,-1.5,y,2.75)]
        if n==11:o+=[R('rs','Roof lounge',-XI,XI,CZ+.16,8.3,PAV,.2,y,2.6),R('rw','West roof walk',-XI,-CX_-.16,-CZ,CZ,PAV,1.5,y,2.6),R('rn','Pool deck',-XI,XI,-8.3,-CZ-.16,PAV,pi,y,2.6),R('re','East roof walk',CX_+.16,XI,-CZ,CZ,PAV,-1.5,y,2.6)]
    return o
ODOORS={'':[('lob','porch',-1.5,1.5,2.45),('bik','estep',-1.05,-.05,2.10),('cafe','btr',-4.1,-2.3,2.43)],
 'a':[('wl3','bw3',-4.6,-2.89,2.43),('el3','be3',2.89,4.6,2.43),('fl4','bs4',-5.0,-3.29,2.43),('fm4','bs4',3.9,4.85,2.35),('lh5','gw5',-.5,.5,2.10),('lh5','ge',-.5,.5,2.10)],
 'b':[('fl6','bs6',-5.0,-3.29,2.43),('fm6','bs6',3.9,4.85,2.35),('wl7','bw7',-4.6,-2.89,2.43),('el7','be7',2.89,4.6,2.43),('fl8','bs8',-5.0,-3.29,2.43),('fm8','bs8',3.9,4.85,2.35)],
 'c':[('fl9','bs9',-5.0,-3.29,2.43),('fm9','bs9',3.9,4.85,2.35),('sky','bs10',-1.6,1.6,2.45),('lh11','rw',-.5,.5,2.10),('lh11','re',-.5,.5,2.10)]}
SW=1.15
fl1=lambda a,b:dict(a=a,b=b,x0=-3.35,x1=1.33,z0=-CZ,z1=-CZ+SW,ax=0,s=1,n=18,well=[-2.45,1.33,-CZ,-CZ+SW],main=1,stack=1)
fl2=lambda a,b:dict(a=a,b=b,x0=-1.33,x1=3.35,z0=CZ-SW,z1=CZ,ax=0,s=-1,n=18,well=[-1.33,2.45,CZ-SW,CZ],main=1,stack=1,flip=1)
SPAN=[Y(n) for n in range(NL,-1,-1)]
class Part:pass
ALL={}
def level(n):
    if n not in ALL:o,d,w=LV[n]();(o,d,w)=tuple(a+b for a,b in zip(core(n),(o,d,w))) if n in HOMES else (o,d,w);ALL[n]=(o,d,[q if len(q)>4 else (*q,LO,HI) for q in w])
    return ALL[n]
FACE=(-Z_,-X1_,Z_,X1_)
def holes(ls):
    o=[]
    for n in ls:
        r_,_,w_=level(n);I={q[0]:q for q in r_};o+=[(w,a,b,I[r][8]+lo,I[r][8]+hi,FACE[w],n) for r,w,a,b,lo,hi in w_]
    return o
def odoors(p):   # doors to the open: side, from, to, bottom, top, outer face, id
    o=[];I={q[0]:q for n in PARTS[p] for q in level(n)[0]};J={q[0]:q for q in outs(p)}
    for a,b,p_,q_,h in ODOORS[p]:
        z,x=I[a],J[b];w=2 if abs(x[4]-z[5])<.5 else 0 if abs(z[4]-x[5])<.5 else 3 if abs(x[2]-z[3])<.5 else 1;o.append((w,p_,q_,z[8],z[8]+h,(z[4]-D_,z[2]-D_,z[5]+D_,z[3]+D_)[w],a))
    return o
def part(p):
    M=Part();L=PARTS[p];RO=[];DO=[];WI=[]
    for n in L:a,b,c=level(n);RO+=a;DO+=b;WI+=c
    lo,hi=L[0],L[-1];lows=[];tops=[]
    if lo:lows=[stair(lo-1),stair2(lo-1)]
    if hi<NL:tops=[stair(hi+1),stair2(hi+1)]
    RO+=lows+tops;EXT=len(RO);RO+=outs(p);I={q[0]:i for i,q in enumerate(RO)};assert len(I)==len(RO)<=56,(p,len(RO))
    DO=[(I[a],I[b],*q) for a,b,*q in DO+ODOORS[p]]
    ST=[f(I[f'{k}{n}'],I[f'{k}{n+1}']) for f,k in((fl1,'st'),(fl2,'s')) for n in range(max(lo-1,0),min(hi+1,NL)) if f'{k}{n}' in I and f'{k}{n+1}' in I]
    nm={q:'gyre'+q for q in NAMES};k=NAMES.index(p);CR=[]
    if lows:CR+=[dict(to=nm[NAMES[k-1]] if k>1 else '',room=I[q[0]],r=q[0]) for q in lows]
    if tops:CR+=[dict(to=nm[NAMES[k+1]],room=I[q[0]],r=q[0]) for q in tops]
    U={i:'plain' for i,q in enumerate(RO) if q[0].rstrip('0123456789') in('st','s','tc')};U.update({I[r]:'conc' for r in('mech','stor','hall0','tnk','work') if r in I})
    lv=L[::-1]
    M.PLAN=dict(H=HC,tx=.10,u0=.73,hdri='je_gray_park',style='gyre'+p,rail='steel',midrail=False,ground=1,gy=GY,lot=[0,0,30,30],path=[0,0,13],foot=[0,0,30.,30.],rooms=RO,win=[(I[r],*q,1) for r,*q in WI],doors=DO,
     out={i:(5,) for i in range(EXT,len(RO))},bare=[],sky=[],stairs=ST,cross=CR,under=U,clip=99.,cliptop=.02,
     lift=dict(cx=LX,cz=LZ,r=LR,a=pi/2,solid=1,look='',rooms=[I[f'lh{n}'] for n in lv],cells=[I[f'lc{n}'] for n in lv],names=[f'Level {n}: {WHAT[n]}' if n else 'Basement: storage and plant' for n in lv],tags=[('B',*'123456789','10','R')[n] for n in lv],span=SPAN))
    if p=='':M.PLAN['over']=[(I['gal'],I['lob'],a,b,Y(2),Y(2)+2.4) for a,b in((-7.7,-6.35),(-6.2,-4.85))]+[(I['lib'],I['lob'],a,b,Y(2),Y(2)+2.4) for a,b in((4.85,6.2),(6.35,7.7))];M.PLAN['gallery']=dict(lob='gyre')
    W5=lambda a,b,c,d:[(I[a],I[b],-7.9,-4.7,2.7),(I[a],I[d],4.7,7.9,2.7),(I[c],I[b],-7.9,-4.7,2.7),(I[c],I[d],4.7,7.9,2.7)]
    if p=='a':M.PLAN['way']=W5('gs','gw5','gn','ge')
    if p=='c':M.PLAN['way']=W5('rs','rw','rn','re')
    M.EXT=EXT;M.I=I;M.WOOD='white';M.L=L;M.p=p
    lvs=range(1,NL+1) if p=='' else [n for n in range(lo-1,hi+2) if 1<=n<=NL]
    ops=holes(lvs);drs=[q for k_ in (NAMES if p=='' else NAMES[max(k-1,0):k+2]) for q in odoors(k_) if q[3]>=Y(min(lvs))-.1 and q[3]<=Y(max(lvs))+.1]
    M.ops=ops;M.drs=drs
    def planes(PL,wins,doors):walls(Shell(PL,[q[:6] for q in ops],[q[:6] for q in drs],EXT),PL,EXT,p,lvs)
    def outside(g,wins,doors,glass):dress(Trim(g,EXT,GY),g,EXT,p,lvs,ops,drs,glass)
    def inside(put,g,RMS,OUT,Y0,HH,cuts):fit(g,RO,I,L,p)
    M.planes,M.outside,M.inside=planes,outside,inside
    if p:M.REG=dict(n='Turning garden tower',model='Turning garden tower',style='Gulf tower',look=0,after='persi',heat='AC',ent=[f'lh{lo}',0,0,-pi/2])
    return M
# ------------------------------------------------------------------ the outside
def walls(s,PL,EXT,p,lvs):
    W=s.wall
    for n in lvs:
        if n in(5,NL):
            y1=Y(n)+(FH if n==5 else 3.05)   # only the core stands here
            for w,a,b,at in((0,-CX_-D_,CX_+D_,-CZ-D_),(2,-CX_-D_,CX_+D_,CZ+D_),(1,-CZ-D_,CZ+D_,-CX_-D_),(3,-CZ-D_,CZ+D_,CX_+D_)):W(w,1,a,b,Y(n)-.02,y1,at)
        else:
            for w,a,b,at in((0,-X1_,X1_,-Z_),(2,-X1_,X1_,Z_),(1,-Z_,Z_,-X1_),(3,-Z_,Z_,X1_)):
                if n==1:W(w,3,a,b,GY,-.02,at)
                W(w,0,a,b,Y(n)-.02,Y(n)+FH-.02,at)
    if NL in lvs:PL.append((EXT,22,(-CX_-D_-.25,TOP+3.05,-CZ-D_-.25),(1,0,0),(0,0,1),2*(CX_+D_)+.5,2*(CZ+D_)+.5,(0,1,0),COL[2],[]))
def flat(m,mat,poly,y,up=1,C=(1,1,1)):   # a level face of any outline
    for q in(poly.geoms if hasattr(poly,'geoms') else [poly]):
        if q.geom_type!='Polygon' or q.area<1e-4:continue
        x0,z0,x1,z1=q.bounds;nx,nz=max(1,round((x1-x0)/1.6)),max(1,round((z1-z0)/1.6))   # squares of about 1.6 m, so that light and shade lie on it cleanly
        cells=[q.intersection(box(x0+(x1-x0)*i/nx,z0+(z1-z0)*j/nz,x0+(x1-x0)*(i+1)/nx,z0+(z1-z0)*(j+1)/nz)) for i in range(nx) for j in range(nz)]
        for t in [t for c in cells for r in(c.geoms if hasattr(c,'geoms') else [c]) if r.geom_type=='Polygon' and r.area>1e-5 for t in cdt(r).geoms]:
            c=np.array(t.exterior.coords)[:3];V=np.c_[c[:,0],np.full(3,y),c[:,1]];F=np.array([[0,1,2]]);n=np.cross(V[1]-V[0],V[2]-V[0])[1]
            m.add(mat,V,F if n*up>0 else F[:,::-1],V[:,[0,2]],C,np.tile((0,1.*up,0),(3,1)))
def loop(n,off=0.,k=96,a=RA):
    P=edge(n,a,k,off);P=np.r_[P,P[:1]];T=np.gradient(np.r_[P[-3:-1],P,P[1:3]],axis=0)[2:-2];T/=np.linalg.norm(T,axis=1)[:,None];N=np.c_[T[:,1],np.zeros(len(T)),-T[:,0]];N*=np.sign((N[:,[0,2]]*P).sum(1))[:,None];return np.c_[P[:,0],np.zeros(len(P)),P[:,1]],N
def walk(n):   # where one walks outdoors on this level
    if n in(5,NL):return box(-XI,-8.3,XI,8.3).difference(box(-CX_-.1,-CZ-.1,CX_+.1,CZ+.1))
    return box(-BW_,ZI,BW_,BZ) if n!=2 else box(0,0,.01,.01)
POOL=(-3.6,3.6,-13.6,-8.45)
def dress(t,g,EXT,p,lvs,ops,drs,glass):
    bar,B=t.bar,t.B;E=t.m
    for w,a,b,lo,hi,at,n in ops:   # panes from floor to ceiling, set back in dark frames
        W_=b-a;c=(a+b)/2;m=(lo+hi)/2;q=-.16;s_=1 if w>1 else -1;glass.append((w,a,b,lo,hi,at-.18*s_))
        for u in(a+.02,b-.02):bar(w,u,m,at,q,.04,hi-lo,.05,'black')
        for y in(lo+.02,hi-.02):bar(w,c,y,at,q,W_,.04,.05,'black')
        k=max(1,round(W_/1.4))
        for i in range(1,k):bar(w,a+W_*i/k,m,at,q,.035,hi-lo-.04,.045,'black')
        for u in(a+.005,b-.005):bar(w,u,m,at,-.08,.010,hi-lo,.16)
        for y in(lo+.005,hi-.005):bar(w,c,y,at,-.08,W_,.010,.16)
    for w,a,b,lo,hi,at,i in drs:
        c=(a+b)/2;bar(w,c,lo-.02,at,-.10,b-a+.02,.045,.22,'concr')
        for u in(a-.03,b+.03):bar(w,u,(lo+hi)/2,at,.0,.06,hi-lo+.06,.05,'black')
        bar(w,c,hi+.03,at,.0,b-a+.12,.06,.05,'black')
        for u in(a+.005,b-.005):bar(w,u,(lo+hi)/2,at,-.10,.010,hi-lo,.20)
        bar(w,c,hi-.005,at,-.10,b-a,.010,.20)
    GOLD='brass';pool=box(POOL[0]-.10,POOL[2]-.5,POOL[1]+.10,POOL[3]+.02)
    for n in [n for n in lvs if n>1]:   # the terraces, each turned a little further
        y=Y(n);P,N=loop(n);body=box(-X1_,-Z_,X1_,Z_) if n not in(5,NL) else box(-CX_-D_,-CZ-D_,CX_+D_,CZ+D_)
        under=box(-X1_,-Z_,X1_,Z_) if n-1 not in(5,NL) else box(-CX_-D_,-CZ-D_,CX_+D_,CZ+D_);all_=Polygon(edge(n,off=-.10));top=all_
        if n==NL:top=all_.difference(pool)
        # the white lip: thin at the outside, thicker toward the house
        pr=[(-.55,-.50),(-.10,-.34),(0,-.20),(0,.12),(-.12,.12),(-.12,-.02)]
        def lip(pr_,mat,m):
            for (o0,u0),(o1,u1) in zip(pr_,pr_[1:]):
                A=P+N*o0+[0,y+u0,0];C_=P+N*o1+[0,y+u1,0];k=len(P);d=np.array([o1-o0,u1-u0]);d/=hypot(*d);nn=N*d[1]+np.array([0,1.,0])*(-d[0]);V=np.r_[A,C_];F=np.array([f for i in range(k-1) for f in((i,i+1,k+i+1),(i,k+i+1,k+i))])
                keep=np.ones(len(F),bool)
                if n==NL:c=V[F].mean(1);keep=~((c[:,0]>POOL[0]-.1)&(c[:,0]<POOL[1]+.1)&(c[:,2]<POOL[3]))
                F=F[keep];cr=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);s=(cr*np.r_[nn,nn][F[:,0]]).sum(1);F=np.where((s<0)[:,None],F[:,::-1],F);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];m.add(mat,V,F,np.c_[np.r_[l,l],np.r_[np.zeros(k),np.full(k,hypot(o1-o0,u1-u0))]],(1,1,1),np.r_[nn,nn])
        lip(pr,'ext',E)
        und=Polygon(edge(n,off=-.54)).difference(under);und=und.difference(pool) if n==NL else und;flat(E,'ext',und,y-.50,-1)
        wk=walk(n).intersection(top);pav=wk.difference(body);bed=top.difference(body).difference(wk.buffer(.10,join_style=2));bed=bed.difference(pool.buffer(.35,join_style=2)) if n==NL else bed
        flat(g(EXT,'limest#beb096'),'limest#beb096',pav,y-.012)
        if n==NL:flat(g(EXT,'limest#beb096'),'limest#beb096',top.difference(body).intersection(pool.buffer(.35,join_style=2)).difference(wk),y-.012)
        flat(g(EXT,'limest#5f7446'),'limest#5f7446',bed,y+.035)
        for q in(wk.geoms if hasattr(wk,'geoms') else [wk]):   # a low curb between the walk and the plants
            if q.area<.5:continue
            c=np.array(q.exterior.coords)
            for a,b in zip(c,c[1:]):
                L=hypot(*(b-a))
                if L<.05 or body.buffer(.2).contains(Polygon([a,b,b+.001]).centroid):continue
                m=(a+b)/2;o=np.array([b[1]-a[1],a[0]-b[0]])/L;o=o if not q.contains(Polygon([m+o*.1,m+o*.11,m+o*.1+.001]).centroid) else -o
                if n==NL and pool.buffer(.4).contains(Polygon([m+o*.1,m+o*.11,m+o*.1+.001]).centroid):continue
                B(L+.10,.10,.10,(m[0]+o[0]*.05,y+.03,m[1]+o[1]*.05),'ext',ry=np.arctan2(-(b-a)[1],(b-a)[0]))
        # glass all round, 1.25 m above the floor
        cl=g(EXT,'clear');st=g(EXT,'steel');Q=P+N*-.20;k=len(P)
        for i in range(0,k-1,2):
            a,b=Q[i],Q[min(i+2,k-1)];m=(a+b)/2
            if n==NL and POOL[0]-.2<m[0]<POOL[1]+.2 and m[2]<0:continue
            L=np.linalg.norm(b-a);ry=np.arctan2(-(b-a)[2],(b-a)[0]);B(L-.03,1.10,.014,(m[0],y+.68,m[2]),'clear',ry=ry);B(L+.02,.04,.05,(m[0],y+1.25,m[2]),'steel',ry=ry)
            if i%8==0:B(.03,1.16,.04,(a[0],y+.68,a[2]),'steel',ry=ry)
    # eight ribs of gold climb round the tower, two at each corner of the terraces, and close above the roof
    lo_,hi_=min(lvs),max(lvs);full_=lo_==1 and hi_==NL;ks=[n for n in lvs if n>1]
    def at(u,n,y,off=.10):
        w=TURN*(n-2);r=RA/(abs(cos(u))**4+abs(sin(u))**4)**.25+off;return np.array((r*cos(u+w),y,r*sin(u+w)))
    for c in range(4):
        for e in(-1,1):
            u=pi/4+c*pi/2+e*.16;Q=[]
            if lo_==1:
                for s in(0,.5):Q.append(at(u,1+s,GY-.05+s*(FH-GY),.10))
            for n in ks:Q+=[at(u,n,Y(n)-.05)]+([at(u,n+.5,Y(n)+FH/2-.05)] if n<hi_ else [])
            if hi_==NL:
                for s in(.1,.2,.3,.4,.5,.6,.7,.8,.9,1.):r_=1-.62*s*s;q=at(u,NL+s*2.6,TOP+s*9.5);Q.append(np.array((q[0]*r_,q[1],q[2]*r_)))
            K.tube(g(EXT,GOLD),GOLD,np.array(Q),.085,8)
    if NL in lvs:   # the crown: three rings that go on turning and get smaller
        for s,rr in((.4,.075),(.72,.065),(1.,.085)):
            r_=1-.62*s*s;Q=edge(NL+s*2.6,off=.10)*r_;Q=np.r_[Q,Q[:1]];K.tube(g(EXT,GOLD),GOLD,np.c_[Q[:,0],np.full(len(Q),TOP+s*9.5),Q[:,1]],rr,8)
        B(2*(CX_+D_)+.5,.16,2*(CZ+D_)+.5,(0,TOP+2.96,0),'ext')
        x0,x1,z0,z1=POOL;cx,cz=(x0+x1)/2,(z0+z1)/2;Lx,Lz=x1-x0,z1-z0;PT,PB=TOP+.02,TOP-1.42;WT='gloss#6fc4cf'   # the pool: glass bottom, glass end, hung on two beams
        for x in(x0-.05,x1+.05):B(.12,.34,Lz+.4,(x,PB-.12,cz+.2),'ext')
        for z in(z0+.08,cz,z1-.05):B(Lx+.2,.20,.10,(cx,PB-.12,z),'ext')
        B(Lx,.06,Lz,(cx,PB,cz),'clear');B(Lx,PT-PB,.06,(cx,(PT+PB)/2,z0),'clear');B(Lx+.12,.03,.09,(cx,PT+.012,z0),'steel')
        for x in(x0,x1):B(.06,PT-PB,Lz,(x,(PT+PB)/2,cz),'clear');B(.09,.03,Lz+.06,(x,PT+.012,cz),'steel')
        B(Lx-.08,PT-.06-PB-.04,Lz-.08,(cx,(PT-.06+PB+.04)/2,cz),WT);B(Lx,PT-PB,.04,(cx,(PT+PB)/2,z1),WT)
        for x in(x1-.95,x1-.45):B(.04,.80,.04,(x,PT+.38,z1+.10),'steel');B(.04,.04,.50,(x,PT+.78,z1-.13),'steel');B(.04,1.40,.04,(x,PT+.10,z1-.36),'steel')   # the ladder's rails
    if 5 in lvs:   # round columns carry the floors above the open garden
        for x in(-7.55,7.55):
            for z in(-7.25,7.25):t.lathe([(.27,Y(5)-.02),(.27,Y(5)+.10),(.21,Y(5)+.18),(.19,Y(5)+1.6),(.22,Y(6)-.70),(.42,Y(6)-.50)],(x,0,z),20,'ext')
    if 1 in lvs:   # the ground floor: a gold frame round the front door, steps, a floor of stone under the terraces
        for a,b,c,d in((-3.4,3.4,Z_,11.0),(X1_,X1_+1.14,-1.44,1.24),(-7.4,1.4,-11.2,-Z_)):B(b-a,-GY-.03,d-c,((a+b)/2,(GY-.03)/2,(c+d)/2),'concr')
        t.steps(-3.3,3.3,11.0,1,2,'concr');t.steps(X1_+.04,X1_+1.12,1.24,1,2,'concr');t.steps(-7.3,-1.0,-11.2,-1,2,'concr')
        for u in(-1.72,1.72):bar(2,u,1.32,Z_,.03,.20,2.64,.16,GOLD)
        bar(2,0,2.66,Z_,.03,3.64,.20,.16,GOLD)
# ------------------------------------------------------------------ what belongs to the building inside
TONE={0:(.55,.42,.20),1:(.20,.42,.50),2:(.30,.52,.66),3:(.60,.34,.52),4:(.24,.50,.28),5:(.20,.52,.38),6:(.86,.42,.20),7:(.78,.58,.16),8:(.74,.20,.18),9:(.24,.36,.62),10:(.42,.30,.58),11:(.16,.54,.62)}
def fit(g,RO,I,L,p):
    import tower as TW
    for n in L:
        i=I[f'lc{n}'];y=Y(n);z0,z1=LZ+.80,LZ+.97;m=g(i,'brass')
        for e in(-1,1):vic.bx(m,'brass',.05,2.12,z1-z0,(LX+e*.485,y+1.06,(z0+z1)/2))
        vic.bx(m,'brass',1.02,.10,z1-z0,(LX,y+2.17,(z0+z1)/2));vic.bx(m,'brass',1.02,.012,.30,(LX,y+.004,LZ+.96))
    for q in RO:
        k=q[0]
        if k[:2]=='st' and k[2:].isdigit() and int(k[2:])>1:n=int(k[2:]);TW.number(g(I[k],'white'),n,(-1.2,q[8]+1.30,q[5]-.003),2,1.0,TONE[n]) if n<9 else None
_M=part('');PLAN,EXT,WOOD,planes,outside,inside,I=_M.PLAN,_M.EXT,_M.WOOD,_M.planes,_M.outside,_M.inside,_M.I
PV={'ext.0':(.86,.84,.80),'ext.1':(.78,.72,.62),'ext.3':(.6,.58,.54),'ext.4':(.95,.95,.94)}
REG=dict(n='Turning garden tower',model='Turning garden tower',style='Gulf tower',look=0,after='persi',heat='AC',tp="[('bt_porc','#e9e6df'),('bt_porc','#c9a24a'),('bt_porc',None)]",ent=['lob',0,5.6,0],
 note='Look up from the front walk: each terrace is turned eight degrees more than the one below it. The rooms, the stairs and the elevator behind them stand perfectly straight.',hs=dict(sky='sky2',yr=2024,sz='Extra large',r0=15,d='Dubai, United Arab Emirates · about 2024 · twelve levels: terraces full of plants that turn round the tower, eight homes, a garden in the open air halfway up, a snow room beside the sauna and a glass pool that sticks out over the edge'),
 lot="""n='Turning garden tower',D=25.4,gy=.45,dx=14.4,px=0,front=(0,11.2),drive=(-7.0,2.9),ground='desert',yard='gyre',deep=42.9,lab=46.0,letter='mblack',
  body=[(-8.3,8.3,-8.0,8.0)],flat=[(-3.4,3.4,8.0,11.0),(8.3,9.44,-1.44,1.24),(-7.4,1.4,-11.2,-8.0)],step=[(-3.3,3.3,11.0,11.6,-.02,-.45),(8.34,9.42,1.24,1.84,-.02,-.45),(-7.3,-1.0,-11.8,-11.2,-.45,-.02)],
  low=[],path=[(0,17.0),(0,14.0),(0,11.8)],back=[],wstep=[(-3.4,3.4,10.95,11.8)],edge=[(-8.3,8.3,-8.0,8.0),(-3.4,3.4,7.9,11.0),(8.2,9.44,-1.44,1.24),(-7.4,1.4,-11.2,-7.9)],
  lamps=[(-3.1,10.6,2.4,.8),(3.1,10.6,2.4,.8)],park=[('car_suv',13.0,-3.4,'#e9e6df',0,0),('car_sedan',15.9,-3.4,'#c9a24a',0,0)]""",yard="('evpos',14.45,-6.35,0),('on_bnc',-6.4,13.6,0),('on_bnc',6.4,13.6,0),('gy_rob',2.4,14.6,200),('binre',17.0,-6.4,0)")
