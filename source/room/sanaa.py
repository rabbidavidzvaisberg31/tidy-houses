"""A tower house in the old city of Sana'a, Yemen: dark stone below, baked brick above, six floors round one winding stair, every band and window drawn in white gypsum, half rounds of colored glass over the
windows, and at the top a small sitting room beside the roof terrace. Our own design in the manner of such houses; it copies no building. A home for living, nothing sacred in it."""
import numpy as np,make as K,vic
from math import pi,sin,cos,sqrt,atan2
from ext import *
import spiral
from arches import fill,sheet
WOOD='oak#6a4a33';WINW='paint#f0e8d8';GP='limest#ece5d5';ST='limest#8a8378';SD='limest#6f695f';LAT='oak#6b4b33'
STO=(.50,.48,.44);GYP=(.84,.80,.72);TER=(.60,.46,.34);PLA=(.74,.68,.58);OAK=(.42,.30,.20)
E=.14;GY=-.30;X0,X1,Z0=-5.2,5.2,-10.6
Y=[0,3.7,7.6,10.9,14.2,17.5];HH_=[3.4,3.6,3.0,3.0,3.0,3.3];TM=Y[5]+3.3+.72;PT=Y[5]+1.24;BS=Y[1]-.12
HS=1.85;CX,CZ=X0+HS,Z0+HS;R1=1.72;SR,SF=X0+2*HS,Z0+2*HS   # the stair: its right side and its front
HF=SF+.12;HB=-4.20;FB=-4.08;HR=1.0   # the landing in front of it; the front rooms; the landing's right side
RM=[];ID={}
def R(i,n,x0,x1,z0,z1,fc,yaw,f):ID[i]=len(RM);RM.append((i,n,x0,x1,z0,z1,fc,yaw,Y[f],HH_[f]))
r_=lambda q:ID[q]
def st(f,n):R(f's{f}',n,X0,SR,Z0,SF,STO,0,f)
R('hall','Entrance hall',X0,-.60,HF,0,STO,pi,0);R('stab','Bicycle and tool room',-.48,X1,HF,0,STO,-.6,0);R('store','Grain and honey store',SR+.12,2.0,Z0,SF,STO,0,0);R('laun','Laundry',2.12,X1,Z0,SF,STO,0,0);st(0,'Winding stair')
R('h1','Landing, level 2',X0,HR,HF,HB,GYP,.6,1);R('diwan','Long reception room',X0,X1,FB,0,GYP,pi/2,1);R('music','Music and silver room',HR+.12,X1,Z0,HB,GYP,0,1);R('bath1','Guest bathroom',SR+.12,HR,Z0,SF,STO,0,1);st(1,'Winding stair, level 2')
R('h2','Landing, level 3',X0,HR,HF,HB,GYP,.6,2);R('two','Blue bedroom',X0,-.06,FB,0,GYP,pi,2);R('three','Green bedroom',.06,X1,FB,0,GYP,pi,2);R('play','Play and learning room',HR+.12,X1,Z0,HB,GYP,0,2);R('bath2','Bathroom, level 3',SR+.12,HR,Z0,SF,STO,0,2);st(2,'Winding stair, level 3')
R('h3','Landing, level 4',X0,HR,HF,HB,GYP,.6,3);R('main','Main bedroom',X0,-.06,FB,0,GYP,pi,3);R('dress','Dressing room',.06,X1,FB,0,GYP,pi,3);R('lib','Library',HR+.12,X1,Z0,HB,GYP,0,3);R('bath3','Main bathroom',SR+.12,HR,Z0,SF,STO,0,3);st(3,'Winding stair, level 4')
R('h4','Landing, level 5',X0,HR,HF,HB,GYP,.6,4);R('din','Dining room',X0,-.06,FB,0,GYP,pi,4);R('sit','Family sitting room',.06,X1,FB,0,GYP,pi,4);R('kit','Kitchen',HR+.12,X1,Z0,HB,STO,0,4);R('pan','Pantry',SR+.12,HR,Z0,SF,STO,0,4);st(4,'Winding stair, level 5')
R('h5','Landing, roof level',X0,0,HF,HB,GYP,.6,5);R('maf','Room with a view',X0,0,FB,0,GYP,pi,5);st(5,'Top of the stair')
EXT=len(RM)
R('porch','Doorstep',-4.3,-1.5,E,1.5,STO,0,0);R('back','Garden terrace',-1.3,X1,-13.2,Z0-E,STO,pi,0);R('roof','Roof terrace',E,X1,Z0,0,TER,0,5);R('roofb','Roof terrace, back',SR+.14,0,Z0,SF,TER,0,5)
W=[];D=[];FAN=set()
def win(i,w,c,hw,y0,y1,n=1):
    for q in c:W.append((r_(i),w,round(q-hw,4),round(q+hw,4),y0,y1,n))
def q2(i,w,c,hw,lo,hi,f0):   # a low window to look out of, and over it a half round of colored glass
    win(i,w,c,hw,lo,hi);win(i,w,c,hw,f0,round(f0+hw+.07,4))
    for q in c:FAN.add((r_(i),w,round(q-hw,4),f0))
def door(a,b,c,hw,h):D.append((r_(a),r_(b),round(c-hw,4),round(c+hw,4),h))
F4=(-4.0,-1.4,1.4,4.0);SD_=(-6.0,-8.8)
win('hall',2,(-4.55,-1.25),.20,2.1,3.0);win('hall',1,(-5.3,-2.0),.20,2.1,3.0);win('stab',2,(1.4,4.0),.24,2.1,3.0);win('stab',3,(-2.04,-5.2),.24,2.1,3.0);win('laun',3,(-8.8,),.24,2.1,3.0);win('laun',0,(4.0,),.24,2.1,3.0)
q2('diwan',2,F4,.60,.50,1.85,2.10);q2('diwan',1,(-2.04,),.60,.50,1.85,2.10);q2('diwan',3,(-2.04,),.60,.50,1.85,2.10);q2('music',3,SD_,.52,.55,1.80,2.05);q2('music',0,(3.16,),.52,.55,1.80,2.05)
for f,(a,b,c) in enumerate((('two','three','play'),('main','dress','lib'),('din','sit','kit'))):
    for i,x,s in((a,F4[:2],1),(b,F4[2:],3)):q2(i,2,x,.52,.48,1.66,1.88);q2(i,s,(-2.04,),.52,.48,1.66,1.88)
    k=c=='kit';q2(c,3,SD_,.50,1.08 if k else .55,1.70,1.92);q2(c,0,(3.16,),.50,1.08 if k else .55,1.70,1.92)
for f in(1,2,3,4,5):i=f'h{f}';q2(i,1,(-5.5,),.42,.60,1.62,1.86)
q2('maf',2,(-4.25,-2.60,-.95),.58,.40,1.70,1.94);q2('maf',1,(-1.2,-2.88),.58,.40,1.70,1.94);q2('maf',3,(-2.04,),.58,.55,1.70,1.94)
for i in('bath1','bath2','bath3','pan'):win(i,0,(-.19,),.30,1.55,2.25)
for f in range(6):win(f's{f}',1,(CZ,),.17,1.5,2.7);win(f's{f}',0,(CX,),.17,1.5,2.7)
door('hall','porch',-2.9,.62,2.35);door('hall','s0',CX,.45,2.10);door('hall','stab',-4.6,.55,2.2);door('hall','store',-1.0,.36,2.05);door('stab','laun',4.1,.45,2.1);door('store','laun',-7.9,.45,2.1);door('store','back',.35,.45,2.1)
for f,(a,b,c) in enumerate((('diwan',None,'music'),('two','three','play'),('main','dress','lib'),('din','sit','kit')),1):
    h=f'h{f}';door(h,f's{f}',CX,.45,2.10);door(h,a,-2.7,.50 if f>1 else .62,2.15 if f>1 else 2.3);door(h,c,-5.5,.46,2.12);door(h,'pan' if f==4 else f'bath{f}',-.55,.40,2.05)
door('h2','three',.56,.40,2.1);door('main','dress',-2.9,.42,2.1);door('dress','lib',3.9,.44,2.1);door('din','sit',-2.9,.60,2.15);door('sit','kit',3.9,.46,2.1);door('pan','kit',-9.3,.42,2.05);door('diwan','music',3.9,.50,2.2)
door('h5','s5',CX,.45,2.10);door('h5','maf',-2.7,.55,2.15);door('h5','roof',-5.5,.46,2.10)
def _w(f):return spiral.plan(r_(f's{f}'),r_(f's{f+1}'),CX,CZ,R1,120,s=1,n=(21,22,19,19,19)[f],r0=.30,frame=ST,mt='limest#a39b8c',hr=WOOD,bal=1)
PLAN=dict(clip=99.,H=3.4,tx=.085,u0=.73,hdri='je_gray_park',style='sanaa',midrail=False,rail='oak',ground=1,gy=GY,lot=[0,-5,16,20],path=[-2.9,0,12.],foot=[0,-5.3,12.,13.],rooms=RM,win=W,doors=D,
 out={i:(5,) for i in range(EXT,EXT+4)},bare=[],sky=[],stairs=[_w(f) for f in range(5)],way=[(r_('roof'),r_('roofb'),Z0+.04,SF-.04,2.8)])
ZF,ZB,X=E,Z0-E,X1+E;XM=E;DT=.46   # XM: the right side of the block on the roof
def still(lo,hi):return (lo[1]>TM+.075 or lo[0]>2.5 and PT+.075<lo[1]<PT+.7) and hi[1]-lo[1]<.21 and max(hi[0]-lo[0],hi[2]-lo[2])<.5 or abs(hi[1]-lo[1]-.09)<.004 and min(abs(lo[1]-TM+.01),abs(lo[1]-PT+.01))<.012   # points, diamonds and copings are drawn where the thick wall ends up
PLAN['still']=still
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);P=s.wall;y5=Y[5]-.04
    for w,a,b,at in((0,-X,X,ZB),(1,ZB,ZF,-X),(3,ZB,ZF,X),(2,-X,X,ZF)):P(w,3,a,b,GY,BS,at);P(w,0,a,b,BS,PT,at)
    P(2,0,-X,XM,PT,TM,ZF);P(1,0,ZB,ZF,PT,TM,-X);P(0,0,-X,SR+E,PT,TM,ZB)
    P(3,0,SF+E,ZF,y5,TM,XM);P(3,0,ZB,SF+E,y5,TM,SR+E);P(0,0,SR+E,XM,y5,TM,SF+E)   # the block on the roof, seen from the terrace
    P(1,1,ZB,ZF,Y[5],PT,X-.13);P(0,1,XM,X,Y[5],PT,ZF-.13);P(2,1,SR+E,X,Y[5],PT,ZB+.13)   # the parapet's inner faces
    yr=Y[5]+3.42
    for x0,x1,z0,z1 in((-X+.13,XM-.13,SF+E-.02,ZF-.13),(-X+.13,SR+E-.13,ZB+.13,SF+E+.02)):s.PL.append((EXT,22,(x0,yr,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0),(.62,.50,.38),[]))
    P(2,1,-X+.13,SR+E-.13,yr,TM,ZB+.13);P(3,1,ZB+.13,ZF-.13,yr,TM,-X+.13);P(0,1,-X+.13,XM-.13,yr,TM,ZF-.13);P(1,1,SF+E+.13,ZF-.13,yr,TM,XM-.13);P(1,1,ZB+.13,SF+E+.13,yr,TM,SR+E-.13);P(2,1,SR+E-.13,XM-.13,yr,TM,SF+E+.13)
    for w,a,b,at in((2,-4.3,-1.5,1.5),(1,E,1.5,-4.3),(3,E,1.5,-1.5),(0,-1.3,X1,-13.2),(1,-13.2,ZB,-1.3),(3,-13.2,ZB,X1)):P(w,3,a,b,GY,-.02,at)
BLU,GRE,RED,AMB,CRM,VIO,TUR=(.12,.28,.86),(.14,.58,.30),(.84,.12,.12),(1.,.70,.16),(.97,.95,.86),(.46,.20,.66),(.16,.66,.72)
def qam(t,g,w,a,b,lo,hi,at,skin,k=0):   # a half round of white gypsum tracery set with colored glass
    s=1 if w in(2,3) else -1;c=(a+b)/2;r=(b-a)/2-.02;yb=lo+.03;al=w in(0,2);q=at-s*.07
    f=lambda u:yb+sqrt(max(0,r*r-(u-c)**2));fill(g(EXT,skin),skin,al,at+s*.004,at-s*.06,a,b,hi,f,13);fill(g(EXT,GP),GP,al,at-s*.062,at-s*.137,a,b,hi,f,13);m=g(EXT,'stain')
    P=lambda v,e:(c+e*cos(v),yb+e*sin(v))
    def rod(p,z,w_,d=.05):
        L=sqrt((p[0]-z[0])**2+(p[1]-z[1])**2);v=atan2(z[1]-p[1],z[0]-p[0]);t.B(*((L,w_,d) if al else (d,w_,L)),(((p[0]+z[0])/2,(p[1]+z[1])/2,q) if al else (q,(p[1]+z[1])/2,(p[0]+z[0])/2)),GP,**(dict(rz=v) if al else dict(rx=-v)))
    n=(7,6,8)[k%3];A=((BLU,AMB,RED),(TUR,RED,AMB),(GRE,BLU,AMB))[k%3];R0,Ra,Rb,Rc=r*.20,r*.56,r*.70,r*.97
    for i in range(8):v0,v1=pi*i/8,pi*(i+1)/8;sheet(m,al,q,[P(0,0),P(v0,R0),P(v1,R0)],A[1]);rod(P(v0,R0),P(v1,R0),.020)
    for i in range(n):   # petals like drops round the middle, small panes between their tips, a ring of panes outside
        v0,v1=pi*i/n,pi*(i+1)/n;v=(v0+v1)/2;h=(v1-v0)/2;pe=[P(v,R0+.015),P(v-h*.55,Ra*.70),P(v-h*.50,Ra*.92),P(v,Rb),P(v+h*.50,Ra*.92),P(v+h*.55,Ra*.70)]
        sheet(m,al,q,pe,A[0] if i%2==0 else A[2])
        for j in range(6):rod(pe[j],pe[(j+1)%6],.016)
        L_=P(v0,R0+.01);sheet(m,al,q,[L_,P(v0,Rb),P(v,Rb),pe[2],pe[1]],CRM);sheet(m,al,q,[P(v1,R0+.01),pe[5],pe[4],P(v,Rb),P(v1,Rb)],CRM)
        if i:rod(P(v0,R0),P(v0,Rb),.018)
        for z0,z1,C in((v0,v,A[1]),(v,v1,A[0] if k%2 else A[2])):sheet(m,al,q,[P(z0,Rb),P(z0,Rc),P((z0+z1)/2,Rc),P(z1,Rc),P(z1,Rb)],C);rod(P(z0,Rb),P(z1,Rb),.022);rod(P(z1,Rb),P(z1,Rc),.018) if z1<pi-.01 else None
    N=14
    for i in range(N):rod(P(pi*i/N,r-.004),P(pi*(i+1)/N,r-.004),.045,.07)
    t.bar(w,c,yb-.005,at,-.07,b-a,.05,.07,GP)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    def ring(w,c,r,ys,at,o,mat,wd=.15,d=.05,n=11):
        for j in range(n):v=pi*(j+.5)/n;L=pi*(r+wd)/n+.004;bar(w,c+(r+wd/2)*cos(v),ys+(r+wd/2)*sin(v),at,o,L,wd,d,mat,rz=(v-pi/2)*(1 if w in(0,2) else -1))
    def zig(w,a,b,y,at,hh=.30,pit=.36,mat=GP,o=.02,th=.055,d=.045):   # a zigzag laid in the wall
        n=max(1,round((b-a)/pit));p=(b-a)/n;L=sqrt((p/2)**2+hh*hh)+th*.5;v=atan2(hh,p/2);k=1 if w in(0,2) else -1
        for i in range(n):
            x=a+p*i
            for e in(0,1):bar(w,x+p*(.25+.5*e),y,at,o,L,th,d,mat,rz=(v if e==0 else -v)*k)
    def band(w,a,b,y,at,hh=.30,pit=.36):   # a white band at a floor: two lines and a zigzag, as wide as the wall
        for q,h,dd in((y-hh/2-.06,.07,.07),(y+hh/2+.06,.07,.09)):bar(w,(a+b)/2,q,at,dd/2-.01,b-a,h,dd,GP)
        zig(w,a+.16,b-.16,y,at,hh,pit)
    WALLS=((0,-X,X,ZB),(1,ZB,ZF,-X),(3,ZB,ZF,X),(2,-X,X,ZF))
    for f in range(1,5):
        for w,a,b,at in WALLS:band(w,a,b,Y[f]-.02 if f>1 else Y[1]+.10,at,.28 if f>1 else .34)
    for w,a,b,at in WALLS:bar(w,(a+b)/2,BS-.05,at,.03,b-a,.12,.08,ST)
    for w,a,b,at in WALLS:
        band(w,a,b,Y[5]-.02,at,.30);a={2:XM+.1,0:SR+E+.1}.get(w,a)
        if w==1:continue
        n=max(3,round((b-a)/.62)) # the parapet: a row of white diamonds under the coping
        for i in range(n):bar(w,a+(b-a)*(i+.5)/n,Y[5]+.66,at,.015,.24,.24,.05,GP,rz=pi/4)
    TB=((2,-X,XM,ZF),(1,ZB,ZF,-X),(3,SF+E,ZF,XM),(0,-X,SR+E,ZB))
    for w,a,b,at in TB:
        bar(w,(a+b)/2,TM-.62,at,.03,b-a,.07,.08,GP);zig(w,a+.16,b-.16,TM-.34,at,.34,.40);bar(w,(a+b)/2,TM-.06,at,.03,b-a,.07,.08,GP)
    # copings, and little stepped points at the corners and between them
    def cope(al,a,b,at,yt,d=.72):B(*((b-a,.09,d) if al else (d,.09,b-a)),(((a+b)/2,yt+.035,at) if al else (at,yt+.035,(a+b)/2)),GP)
    q=.30
    cope(True,XM+DT,X+DT+.06,ZF+.17,PT);cope(True,SR+E+DT,X+DT+.06,ZB-.17,PT);cope(False,ZB,ZF,X+.17,PT)
    cope(True,-X-DT-.06,XM+DT+.06,ZF+.17,TM);cope(True,-X-DT-.06,SR+E+DT+.06,ZB-.17,TM);cope(False,ZB,ZF,-X-.17,TM);cope(False,SF+E,ZF,XM+.17,TM);cope(False,ZB,SF+E,SR+E+.17,TM);cope(True,SR+E-.19,XM+DT+.06,SF+E-.17,TM)
    def point(x,z,y):
        for w_,h_ in((.46,.20),(.32,.18),(.18,.18)):B(w_,h_,w_,(x,y+.08+h_/2,z),GP);y+=h_
    XQ,ZQ=X+DT-.28,ZF+DT-.28;ZR=ZB-DT+.28
    for x,z,y in((-XQ,ZQ,TM),(XM+DT-.28,ZQ,TM),(-XQ,ZR,TM),(SR+E+DT-.28,ZR,TM),(XQ,ZQ,PT),(XQ,ZR,PT),(-2.6,ZQ,TM),(XQ,-5.3,PT),(-XQ,-5.3,TM),(2.9,ZQ,PT)):point(x,z,y)
    for f in range(1,5):   # a string of four diamonds between the windows of the front
        for x in(-2.7,0,2.7):
            for k in range(4):bar(2,x,Y[f]+(1.95 if f==1 else 1.75)+(k-1.5)*.27,ZF,.012,(.10,.15,.15,.10)[k],(.10,.15,.15,.10)[k],.04,GP,rz=pi/4)
    i_=0
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;V=b-a;fan=abs(hi-lo-V/2-.07)<.012 and V>.7
        if fan:
            glass.append((w,a,b,lo,hi,at-(.105 if w>1 else -.105)));i_+=1;qam(t,g,w,a,b,lo,hi,at,'skin',int(abs(c*3)+lo))
            ring(w,c,V/2+.02,lo+.03,at,.02,GP,wd=.13 if V<1.1 else .15);ring(w,c,V/2+.24,lo+.03,at,.012,GP,wd=.045,d=.03,n=13)
            for e in(-1,1):bar(w,c+e*(V/2+.085),lo-.10,at,.02,.13,.30,.05,GP)
            bar(w,c,lo-.11,at,.03,V+.34,.10,.07,GP);continue
        big=V>.7;t.sash(glass,w,a,b,lo,hi,at,1)
        if big:
            for q in(a+.03,b-.03,c):bar(w,q,(lo+hi)/2,at,-.07,.06,hi-lo,.045,WOOD)
            for y in(lo+.03,hi-.03):bar(w,c,y,at,-.07,V,.06,.045,WOOD)
            for e in(-1,1):bar(w,c+e*(V/2+.07),(lo+hi)/2,at,.02,.13,hi-lo+.06,.05,GP)
            bar(w,c,lo-.06,at,.05,V+.30,.10,.14,GP);bar(w,c,lo-.20,at,.012,V+.02,.16,.03,GP)
        else:
            sl=hi-lo>.8 and V<.5
            for j in range(5 if sl else 3):
                n=5 if sl else 3;bar(w,c,lo+(hi-lo)*(j+.5)/n,at,-.04,V,.035,.03,WOOD)
            m_=ST if hi<BS else GP
            for e in(-1,1):bar(w,c+e*(V/2+.07),(lo+hi)/2,at,.015,.13,hi-lo+.26,.045,m_)
            bar(w,c,hi+.07,at,.015,V,.13,.045,m_);bar(w,c,lo-.07,at,.03,V+.06,.12,.08,m_)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;V=b-a;bar(w,c,lo-.021,at,-.07,V+.02,.05,.17,ST);front=w==2 and lo<1
        if front:
            r=V/2+.02;n=8
            for e in(-1,1):
                for j in range(n):l=.34 if j%2 else .24;bar(w,c+e*(V/2+.01+l/2),lo+(hi-lo)*(j+.5)/n,at,.03,l,(hi-lo)/n-.014,.10,ST)
            bar(w,c,hi+.09,at,.04,V+.66,.18,.12,ST);ring(w,c,r,hi+.20,at,.03,ST,wd=.24,d=.10,n=11);ring(w,c,r+.30,hi+.20,at,.02,GP,wd=.08,d=.05,n=15)
            for i in range(9):v=pi*(i+.5)/9;bar(w,c+r*.62*cos(v),hi+.20+r*.62*sin(v),at,.012,.10,.10,.03,GP,rz=pi/4)
            bar(w,c,hi+.20+r*.18,at,.012,.20,.20,.03,GP,rz=pi/4)
        else:
            m_=ST if hi<BS else GP
            for e in(-1,1):bar(w,c+e*(V/2+.08),(lo+hi)/2,at,.015,.16,hi-lo,.05,m_)
            bar(w,c,hi+.09,at,.018,V+.34,.18,.055,m_)
    # two boxes of wooden lattice built out over a window: shade, a breeze, and a cool place for the water jar
    def box(w,c,V,lo,hi,at,dp=.52):
        s=1 if w in(2,3) else -1;al=w in(0,2);L=V+.56;y0,y1=lo-.30,hi+.16;o=dp/2+DT;zz=lambda d:at+s*(DT+d)
        pt=lambda u,y,d:(u,y,zz(d)) if al else (zz(d),y,u);bb=lambda l,h,d_,u,y,d,m=LAT:B(*((l,h,d_) if al else (d_,h,l)),pt(u,y,d),m)
        bb(L,.07,dp,c,y0,dp/2);bb(L+.08,.07,dp+.06,c,y1,dp/2);bb(L-.1,.10,dp-.16,c,y0-.08,dp/2-.05)
        for e in(-1,1):bb(.08,.30,dp*.7,c+e*(L/2-.16),y0-.20,dp*.33);bb(.07,y1-y0,.07,c+e*(L/2-.035),(y0+y1)/2,dp-.035);bb(.06,y1-y0,.06,c+e*(L/2-.03),(y0+y1)/2,.03)
        bb(L,.06,.05,c,y0+.42,dp-.03);[bb(.05,.06,dp,c+e*(L/2-.03),y0+.42,dp/2) for e in(-1,1)]
        bb(L-.08,.36,.03,c,y0+.21,dp-.03,'oak#845f42');[bb(.03,.36,dp-.1,c+e*(L/2-.03),y0+.21,dp/2,'oak#845f42') for e in(-1,1)]
        n=round(L/.095)
        for i in range(1,n):bb(.022,y1-y0-.46,.022,c-L/2+L*i/n,(y0+.44+y1)/2,dp-.03)
        m=round((y1-y0-.46)/.095)
        for j in range(1,m):
            y=y0+.45+(y1-y0-.46)*j/m;bb(L-.06,.022,.018,c,y,dp-.022)
            for e in(-1,1):bb(.018,.022,dp-.08,c+e*(L/2-.03),y,dp/2)
        for e in(-1,1):
            for k in range(1,5):bb(.022,y1-y0-.46,.022,c+e*(L/2-.03),(y0+.44+y1)/2,dp*k/5)
        for j in range(3):bb(L+.16-.10*j,.05,dp+.12-.16*j,c,y1+.06+.05*j,(dp+.12-.16*j)/2)
    for i,w,c in(('sit',2,1.4),('kit',3,-6.0),('h2',1,-5.5)):
        f=RM[r_(i)];q=[z for z in W if z[0]==r_(i) and z[1]==w and abs((z[2]+z[3])/2-c)<.01 and z[4]<1.5][0];box(w,c,q[3]-q[2],f[8]+max(q[4],.5),f[8]+q[5],{2:ZF,3:X,1:-X}[w])
    # steps, the terrace's low wall, the oven's chimney, rain spouts
    t.steps(-4.1,-1.7,1.5,1,1,mat=ST)
    for a,b,c,d in((-1.3,.9,-13.2,-12.9),(2.7,X1,-13.2,-12.9),(4.9,X1,-12.9,ZB),(-1.3,-1.0,-12.9,ZB)):
        al=b-a>d-c;n=max(1,round(max(b-a,d-c)/1.4))
        for j in range(n):
            u,v=((a+(b-a)*j/n,a+(b-a)*(j+1)/n) if al else (a,b));p,q=((c,d) if al else (c+(d-c)*j/n,c+(d-c)*(j+1)/n));B(v-u,.50-GY,q-p,((u+v)/2,(.50+GY)/2,(p+q)/2),ST);B(v-u+(0 if al else .06),.07,q-p+(.06 if al else 0),((u+v)/2,.52,(p+q)/2),GP)
    t.steps(1.0,2.6,-13.2,-1,1,mat=ST)
    cx,cz=4.72,-10.14
    for y,h,w_,m_ in((Y[5]+1.0,2.1,.56,'brickw#b98a5c'),(Y[5]+2.10,.10,.66,GP),(Y[5]+2.24,.18,.50,'brickw#b98a5c'),(Y[5]+2.36,.08,.62,GP)):B(w_,h,w_,(cx,y,cz),m_)
    for x,z in((X+.35,-3.2),(X+.35,-8.0)):B(.9,.10,.16,(x+.35,Y[5]+.10,z),WOOD)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    import gyre
    FANCY={'diwan','maf'}
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];i=q[0]
        for w in range(4):
            lo,hi=(x0,x1) if w in(0,2) else (z0,z1);x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02 and i[0]!='s' or i in('stab','store','sit') and p-x>.02:put(r,w,p-x,.12,.02,(x+p)/2,.06,.010)
                x=k
        al=x1-x0>z1-z0
        if i in('diwan','maf') or i.startswith('bath') or i=='laun':pass
        elif not(i[0]=='s' and i[1:].isdigit()):   # round poles on a beam all round, the gypsum between them
            a0,a1,b0,b1=(x0,x1,z0,z1) if al else (z0,z1,x0,x1);n=max(4,round((a1-a0)/.58));P2='oak#80624a';mp=g((r,4),P2);m=g((r,4),WOOD)
            for k in range(n):
                c=a0+(a1-a0)*(k+.5)/n;rr=.070+.010*((k*7)%3);p=[(c,y+h-rr*.8,b) if al else (b,y+h-rr*.8,c) for b in(b0+.02,(b0+b1)/2,b1-.02)];K.tube(mp,P2,np.array(p,float),rr,8)
            for w in range(4):al_=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;L_=(x1-x0) if al_ else (z1-z0);c=((x0+x1)/2 if al_ else (z0+z1)/2);k=g((r,w),WOOD);vic.bx(k,WOOD,L_ if al_ else .08,.10,.08 if al_ else L_,(c,y+h-.20,b+s*.04) if al_ else (b+s*.04,y+h-.20,c),r=.01,seg=.9)
        if i in FANCY:   # a carved gypsum frieze under the ceiling
            top=y+h-(.02 if i in('diwan','maf') else .27)
            for w in range(4):
                al_=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;a0,a1=(x0,x1) if al_ else (z0,z1);L=a1-a0;c=(a0+a1)/2;k=g((r,w),GP);bb=lambda l,hh,d,u,yy,o,**kw:vic.bx(k,GP,*((l,hh,d) if al_ else (d,hh,l)),(u,yy,b+s*o) if al_ else (b+s*o,yy,u),r=.004,seg=.8,**kw)
                bb(L,.05,.06,c,top-.03,.03);bb(L,.035,.035,c,top-.36,.018);n=round(L/.30);p=L/n;v=atan2(.22,p/2);l=sqrt((p/2)**2+.22**2)
                for j in range(n):
                    for e in(0,1):bb(l,.026,.022,a0+p*(j+.25+.5*e),top-.20,.012,**(dict(rz=v if e==0 else -v) if al_ else dict(rx=-v if e==0 else v)))
REG=dict(n="Sana'a tower house",model="Tower house, Sana'a",style="Old Sana'a",look=8,after='jord',heat='AC',tp="[('bt_wood','#6b4a33')]",ent=['porch',-2.9,1.0,0],
 note="The houses of old Sana'a climb five, six, even nine floors. Stone carries the lowest ones, baked brick the rest, and white gypsum draws a line around every window.",
 hs=dict(sky='sky2',yr=1850,sz='Large',d="A tower house in the manner of the old city of Sana'a, in the highlands of Yemen. Dark stone below, baked brick above, and bands of white gypsum like lace. One winding stone stair links six floors: a store for grain and honey, a long reception room, bedrooms, a library, a kitchen, and at the very top a small room with cushions all around, colored glass over the windows and a view over the roofs."),
 lot='''n="Sana'a tower house",D=18.0,gy=.30,dx=8.9,px=-2.9,front=(-2.9,1.64),drive=(3.0,1.5),ground='lawn',yard='sanaa',lab=11.4,letter='mblack',
  body=[(-5.34,5.34,-10.74,.14)],flat=[(-4.3,-1.5,.14,1.5),(-1.3,5.2,-13.2,-10.74)],step=[(-4.1,-1.7,1.48,1.82,-.02,-.30),(1.0,2.6,-13.54,-13.18,-.30,-.02)],low=[(-1.3,.9,-13.2,-12.9,-.30,.55),(2.7,5.2,-13.2,-12.9,-.30,.55),(4.9,5.2,-12.9,-10.74,-.30,.55),(-1.3,-1.0,-12.9,-10.74,-.30,.55)],
  path=[(-2.9,11.2),(-2.9,2.2)],back=[(1.8,-15.0),(1.8,-13.9)],wstep=[(-4.2,-1.6,1.44,1.86),(.9,2.7,-13.59,-13.14)],edge=[(-5.36,5.36,-10.76,.16),(-4.32,-1.48,.14,1.86),(-1.32,5.22,-13.22,-10.74)],
  lamps=[(-4.0,.9,2.3,.7),(-1.8,.9,2.3,.7)],park=[('car_offroad',8.9,2.2,'#b9b09a',0,0)]''',
 yard="('binga',6.9,-6.0,P/2),('binre',6.9,-5.2,P/2),('binco',6.9,-4.4,P/2)")
def late(t):   # the roof terrace: a low plastered curb where the floor stops short of the parapets, and a flat stone strip where its two parts meet
    def b(M,x0,x1,z0,z1,y0,y1):
        n=max(1,round((x1-x0)/.7));k=max(1,round((z1-z0)/.7))
        for i in range(n):
            for j in range(k):vic.bx(t(EXT,M),M,(x1-x0)/n,y1-y0,(z1-z0)/k,(x0+(x1-x0)*(i+.5)/n,(y0+y1)/2,z0+(z1-z0)*(j+.5)/k))
    y=Y[5];b('limest#ddd2bd',.47,5.66,-.03,.47,y-.03,y+.09);b('limest#ddd2bd',.47,5.66,-11.06,-10.57,y-.03,y+.09);b('limest#cfc4ae',.34,.58,-11.06,-7.22,y-.03,y+.018)
