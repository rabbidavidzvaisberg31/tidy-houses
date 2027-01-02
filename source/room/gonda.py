"""A stone castle home in the Ethiopian highlands, in the manner of the palaces built in Gondar in the 1600s: two tall floors of brown basalt with red stone round the arched openings, four round corner
towers under egg-shaped domes, a square stair tower behind, a battlement round a roof to walk on, and a timber balcony. Our own design; it copies no building. A home for living, nothing sacred in it."""
import numpy as np,make as K,vic
from math import pi
from ext import *
import spiral,arches
OAK=(.40,.27,.17);STO=(.52,.47,.42);FLG=(.55,.50,.44);TER=(.55,.40,.32);WOOD='oak#5b4130'
TU='limest#a25a43';BA='limest#9a8670';PL_='limest#cdbb9d';WO='oak#4f3826';DO='limest#c2ab8a'
G=0;H0=3.7;U1,H1=4.30,4.6;U2=9.40;U3=12.95;GY=-.45
X0,X1,Z0=-8.6,8.6,-10.8;E=.14;DT=.56
HS=2.35;CX,CZ=0.,Z0-.18-HS;R1=1.58;HT=1.7
TR=dict(t1=(X0-.18-HT,-1.0),t2=(X0-.18-HT,-9.8),t3=(X1+.18+HT,-9.8),t4=(X1+.18+HT,-1.0));IN_=dict(t1=3,t2=3,t3=1,t4=1);OU=dict(t1=(1,2),t2=(1,0),t3=(3,0),t4=(3,2))
RM=[];ID={}
def R(i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H0):ID[i]=len(RM);RM.append((i,n,x0,x1,z0,z1,fc,yaw,y,h))
def T(i,n,cx,cz,q,*a,**k):R(i,n,cx-q,cx+q,cz-q,cz+q,*a,**k)
r_=lambda q:ID[q]
R('hall','Entrance hall',-2.3,2.3,-5.0,0,FLG,0);R('coffee','Coffee room',X0,-2.44,-6.0,0,OAK,.8);R('dining','Dining hall',2.44,X1,-6.0,0,FLG,-.6);R('pass','Passage',-1.3,2.3,Z0,-5.14,FLG,pi)
R('kitchen','Kitchen',2.44,X1,Z0,-6.14,FLG,-2.5);R('weave','Weaving and painting room',X0,-4.44,Z0,-6.14,OAK,2.5);R('laun','Laundry and store',-4.3,-1.44,Z0,-8.50,FLG,1.5);R('bathg','Guest bathroom',-4.3,-1.44,-8.36,-6.14,FLG,1.5)
for i,n,c in(('t1','Music tower',OAK),('t2','Story tower',OAK),('t3','Pantry tower',FLG),('t4','Games tower',OAK)):T('g'+i,n,*TR[i],HT,c,0)
T('stg','Stair tower',CX,CZ,HS,STO,0)
R('salon','Great hall',-3.9,3.9,-6.0,0,OAK,0,U1,H1);R('main','Main bedroom',X0,-4.04,-6.0,0,OAK,.6,U1,H1);R('lib','Library',4.04,X1,-6.0,0,OAK,-.6,U1,H1);R('land','Upstairs gallery',-2.3,2.3,Z0,-6.14,OAK,pi,U1,H1)
R('three','Blue bedroom',X0,-2.44,Z0,-6.14,OAK,2.4,U1,H1);R('two','Garden bedroom',2.44,X1,Z0,-6.14,OAK,-2.4,U1,H1)
for i,n,c in(('t1','Main bathroom',FLG),('t2','Blue bathroom',FLG),('t3','Garden bathroom',FLG),('t4','Writing tower',OAK)):T('u'+i,n,*TR[i],HT,c,0,U1,3.4)
T('st1','Stair tower, level 2',CX,CZ,HS,STO,0,U1,H1)
T('cap','Stair tower, roof level',CX,CZ,HS,STO,0,U2,3.0)
for i,n in(('t1','Painting dome'),('t2','Star dome'),('t3','Bird-watching dome'),('t4','Tea dome')):T('r'+i,n,*TR[i],HT,OAK,0,U2,2.5)
T('watch','Lookout',CX,CZ,HS,OAK,pi,U3,2.85)
EXT=len(RM)
R('porch','Front terrace',-3.5,3.5,E,2.7,STO,0,G,3.0);R('court','Kitchen court',3.35,8.2,-14.2,Z0-E,STO,pi,G,3.0);R('gard','Garden terrace',-8.2,-3.35,-14.2,Z0-E,STO,pi,G,3.0);R('bal','Balcony',-2.2,2.2,E,1.55,OAK,0,U1,2.9);R('roof','Roof terrace',X0,X1,Z0,0,TER,0,U2,3.0)
W=[];D=[]
def win(i,w,c,hw,y0,y1,n=2):
    for q in c:W.append((r_(i),w,round(q-hw,4),round(q+hw,4),y0,y1,n))
def door(a,b,c,hw,h):D.append((r_(a),r_(b),round(c-hw,4),round(c+hw,4),h))
win('hall',2,(-1.68,1.68),.27,.95,2.45,1);win('coffee',2,(-7.05,-4.15),.52,.85,2.75);win('coffee',1,(-4.75,),.42,.95,2.65);win('dining',2,(4.15,7.05),.52,.85,2.75);win('dining',3,(-4.75,),.42,.95,2.65)
win('weave',0,(-7.25,),.50,.90,2.70);win('kitchen',0,(3.95,7.25),.46,1.15,2.70);win('laun',0,(-3.72,),.22,1.4,2.5,1)
win('salon',2,(-2.75,2.75),.52,.75,3.05);win('main',2,(-6.3,),.62,.75,3.05);win('main',1,(-4.75,),.42,.85,2.95);win('lib',2,(6.3,),.62,.75,3.05);win('lib',3,(-4.75,),.42,.85,2.95);win('three',0,(-6.9,-4.4),.48,.80,2.85);win('two',0,(6.9,4.4),.48,.80,2.85)
for i in TR:
    for w in OU[i]:
        c=TR[i][w%2==1]
        for p,y0,y1 in(('g',.95,2.45),('u',1.0,2.50),('r',.85,2.05)):win(p+i,w,(c,),.30,y0,y1,1)
win('stg',0,(0,),.26,1.7,2.9,1);win('st1',0,(0,),.26,1.5,3.0,1)
for w in(1,3):win('stg',w,(CZ-.2,),.24,1.9,3.0,1);win('st1',w,(CZ-.2,),.24,1.7,3.1,1);win('cap',w,(CZ,),.28,.95,2.15,1)
win('cap',0,(0,),.28,.95,2.15,1)
for w in range(4):win('watch',w,((CX,CZ)[w%2],),.62,.85,2.30)
door('hall','coffee',-2.5,.62,2.6);door('hall','dining',-2.5,.62,2.6);door('hall','pass',.5,.75,2.7);door('pass','kitchen',-8.2,.50,2.3);door('pass','laun',-9.6,.42,2.1);door('pass','bathg',-7.2,.42,2.1);door('dining','kitchen',5.5,.55,2.4);door('coffee','weave',-6.5,.55,2.4);door('pass','stg',0,.60,2.4)
door('salon','land',0,.70,2.8);door('salon','main',-3.5,.48,2.4);door('salon','lib',-3.5,.65,2.6);door('land','three',-8.3,.46,2.3);door('land','two',-8.3,.46,2.3);door('land','st1',0,.60,2.4)
DR=dict(g=dict(t1='coffee',t2='weave',t3='kitchen',t4='dining'),u=dict(t1='main',t2='three',t3='two',t4='lib'),r=dict(t1='roof',t2='roof',t3='roof',t4='roof'));DHT=dict(g=2.15,u=2.2,r=1.95)
for p in 'gur':
    for i in TR:door(DR[p][i],p+i,TR[i][1],.40,DHT[p])
door('hall','porch',0,.75,2.6);door('kitchen','court',5.6,.48,2.2);door('weave','gard',-5.6,.48,2.2);door('salon','bal',0,.70,2.8);door('cap','roof',0,.45,2.05)
def _w(a,b,n):return spiral.plan(r_(a),r_(b),CX,CZ,R1,120,s=1,n=n,r0=.12,frame=BA,mt='limest#b9aa94',hr=WO,bal=1)
PLAN=dict(clip=99.,H=H0,tx=.20,u0=.73,hdri='je_gray_park',style='gonda',midrail=False,rail='oak',ground=1,gy=GY,lot=[0,-5,26,26],path=[0,0,15.],foot=[0,-5.,26.,26.],rooms=RM,win=W,doors=D,
 out={i:(5,) for i in range(EXT,EXT+5)},bare=[],sky=[],stairs=[_w('stg','st1',22),_w('st1','cap',26),_w('cap','watch',18)],way=[(r_('hall'),r_('pass'),-.25,1.25,2.7)],
 round={r_(p+i):dict(flat=.56) for p in 'gur' for i in TR})
TW=U2+1.10;TC=U3+3.05;TT=U2+2.72;RT=HT+E
def still(lo,hi):
    if U2+.2<lo[1]<U3+2.6 and lo[0]>-HS-.75 and hi[0]<HS+.75 and hi[2]<Z0+.2 and hi[0]-lo[0]<2.5:return False   # window frames of the stair tower go out with the wall
    if abs((lo[1]+hi[1])/2-U1+.205)<.008 and hi[1]-lo[1]<.17:return True
    return lo[1]>U2-.45 and hi[1]-lo[1]<9
PLAN['still']=still;PLAN['foot']=BA
OPN=[(0,-.60,.60,0,2.4,Z0-E),(0,-.60,.60,U1,U1+2.4,Z0-E),(0,-.45,.45,U2,U2+2.05,Z0-E)]
for i in TR:
    w=4-IN_[i]
    for p,y in(('g',0),('u',U1),('r',U2)):OPN.append((w,TR[i][1]-.40,TR[i][1]+.40,y,y+DHT[p],X0-E if w==1 else X1+E))
def planes(PL,wins,doors,tw):
    s=Shell(PL,wins,list(doors)+OPN,EXT);W=s.wall;C=COL[0]
    for w,a,b,at in((0,X0-E,X1+E,Z0-E),(1,Z0-E,E,X0-E),(3,Z0-E,E,X1+E),(2,X0-E,X1+E,E)):W(w,3,a,b,GY,-.04,at);W(w,0,a,b,-.04,TW,at)
    a,b=CZ-HS-E,Z0-E
    for w,p,q,at in((0,-HS-E,HS+E,a),(1,a,b,-HS-E),(3,a,b,HS+E)):W(w,3,p,q,GY,-.04,at);W(w,0,p,q,-.04,TC+1.0,at)
    W(2,0,-HS-E,HS+E,U2-.02,TC+1.0,CZ+HS+E)
    for i in TR:
        q=(IN_[i],);o=tuple(k for k in range(4) if k not in q);f=lambda r,m,y0,y1:(tw.wall(r_(r),m,y0,y1,C,o,.14),tw.wall(r_(r),m,y0,y1,C,q,.08))
        f('g'+i,3,GY,-.04);f('g'+i,0,-.04,U1-.12);f('u'+i,0,U1-.12,U2-.12);f('r'+i,0,U2-.12,TT)
    for w,a,b,at in((2,-3.5,3.5,2.7),(1,E,2.7,-3.5),(3,E,2.7,3.5),(0,3.35,8.2,-14.2),(1,-14.2,Z0-E,3.35),(3,-14.2,Z0-E,8.2),(0,-8.2,-3.35,-14.2),(1,-14.2,Z0-E,-8.2),(3,-14.2,Z0-E,-3.35)):W(w,3,a,b,GY,-.02,at)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    def ring(tr,w,c,r,ys,at,o,mat,wd=.20,d=.07,n=9):   # wedge stones in a half circle
        for j in range(n):
            v=pi*(j+.5)/n;L=pi*(r+wd)/n-.012;u=c+(r+wd/2)*np.cos(v);y=ys+(r+wd/2)*np.sin(v);s=1 if w in(2,1) else -1
            tr.bar(w,u,y,at,o,L,wd,d,mat,rz=(v-pi/2)*(1 if w in(0,2) else -1))
    def frame(tr,gl,w,a,b,lo,hi,at,rd=False):   # a round-arched opening: red stone in the corners above, wedge stones round it, long and short stones down the sides
        c=(a+b)/2;V=b-a;r=V/2;ys=hi-r;gl.append((w,a,b,lo,hi,at-(.09 if w>1 else -.09)));al=w in(0,2);s=1 if w in(2,3) else -1
        arches.fill(tr.g(tr.r,TU),TU,al,at+s*.012,at-s*.05,a,b,hi+.03,lambda u:ys+np.sqrt(max(r*r-(u-c)**2,0)),n=7)
        ring(tr,w,c,r,ys,at,.014,TU,wd=.20 if V>.7 else .13 if rd else .16,n=11 if V>.7 else 9)
        for q in(a+.022,b-.022):tr.bar(w,q,(lo+ys)/2,at,-.075,.044,ys-lo,.03,WO)
        tr.bar(w,c,lo+.022,at,-.075,V,.044,.03,WO);ring(tr,w,c,r-.044,ys,at,-.075,WO,wd=.05,d=.03,n=12)
        if V>.7:tr.bar(w,c,ys,at,-.075,V,.04,.028,WO);tr.bar(w,c,(lo+hi)/2,at,-.075,.036,hi-lo,.026,WO)
        n=max(2,round((ys-lo)/.34))
        for u,k in((a-(.065 if rd else .09),-1),(b+(.065 if rd else .09),1)):
            for j in range(n):l=.125 if rd else (.30 if j%2 else .19) if V>.7 else (.21 if j%2 and not rd else .165);e=.06 if V>.7 else .12;tr.bar(w,u+(0 if rd else k*(l-.18)/2),lo+(ys-lo)*(j+.5)/n,at,.042-e/2,l,(ys-lo)/n-.014,e,TU)
        tr.bar(w,c,lo-.055,at,.04,V+(.25 if rd else .42),.11,.14,TU)
    for w,a,b,lo,hi,at in wins:frame(t,glass,w,a,b,lo,hi,at)
    CR={r_(p+i):(*TR[i],HT) for p in 'gur' for i in TR}
    for k,w,a,b,lo,hi,_ in W:
        if k in CR:x,z,h=CR[k];gl=[];y=RM[k][8];frame(Trim(g,(EXT,100+10*k+w),GY),gl,w,a,b,lo+y,hi+y,(z-h-.14,x-h-.14,z+h+.14,x+h+.14)[w],True);glass.append(('r',k,*gl[0]))
    for w,a,b,lo,hi,at in doors:
        if any(abs(a-o[1])<.01 and abs(lo-o[3])<.05 and abs(at-o[5])<.3 and w==o[0] for o in OPN):continue
        c=(a+b)/2;V=b-a;bar(w,c,lo-.021,at,-.07,V+.02,.05,.17,BA);r=V/2+.05;n=max(4,round((hi-lo)/.36))
        for u,k in((a-.11,-1),(b+.11,1)):
            for j in range(n):l=.34 if j%2 else .22;bar(w,u+k*(l-.22)/2,lo+(hi-lo)*(j+.5)/n,at,.016,l,(hi-lo)/n-.014,.08,TU)
        bar(w,c,hi+.07,at,.018,V+.5,.13,.085,TU)
        if hi-lo>2.1:
            ring(t,w,c,r,hi+.14,at,.018,TU,wd=.22,d=.085,n=11);ring(t,w,c,r+.28,hi+.14,at,.006,BA,wd=.10,d=.06,n=13)
    def arc(cx,cz,r0,r1,y0,y1,mat=TU,n=30):
        mm=t.g(EXT,mat)
        for i in range(n):spiral.wedge(mm,mat,cx,cz,r0,r1,2*pi*i/n,2*pi*(i+1)/n,y0,y1,1)
    # bands of red stone at every floor, a foot of darker stone
    sq=[(0,X0-E,-HS-E,Z0-E),(0,HS+E,X1+E,Z0-E),(1,-8.0,-2.8,X0-E),(3,-8.0,-2.8,X1+E),(2,X0-E,X1+E,E)];a,b=CZ-HS-E,Z0-E;tq=[(0,-HS-E,HS+E,a),(1,a,b,-HS-E),(3,a,b,HS+E)]
    for w,p,q,at in sq+tq:
        n=max(1,round((q-p)/2.2))
        for j in range(n):
            c=p+(q-p)*(j+.5)/n;l=(q-p)/n
            if not(w==2 and abs(c)<1.2):bar(w,c,-.20,at,.05,l,.46,.14,BA)
    za,zb,zf,xo,tx=CZ-HS-E-DT,Z0-E-DT,E+DT,X1+E+DT,HS+E+DT
    for w,p,q,at in((2,-8.70,8.70,zf),(0,-8.70,-tx,zb),(0,tx,8.70,zb),(1,-7.65,-3.15,-xo),(3,-7.65,-3.15,xo),(0,-tx,tx,za),(1,za,zb,-tx),(3,za,zb,tx)):
        n=max(1,round((q-p)/2.2))
        for j in range(n):c=p+(q-p)*(j+.5)/n;bar(w,c,U1-.205,at,.035,(q-p)/n,.15,.11,TU);bar(w,c,U2-.10,at,.05,(q-p)/n,.16,.14,TU)
    for s in(-1,1):B(DT-.012,TC+1.0-U2+.05,.30,(s*(HS+E+DT/2-.006),(TC+1.0+U2-.05)/2,CZ+HS+E-.15),'skin')
    for i,(x,z) in TR.items():
        arc(x,z,HT+.10,HT+.24,-.45,.03,BA);q=RT+.655;arc(x,z,q-.06,q+.06,U1-.28,U1-.13)
        for y,h,e in((U2-.10,.16,.07),(TT-.34,.10,.05),(TT-.12,.16,.13)):arc(x,z,q-.06,q+e,y-h/2,y+h/2,n=36)
        for j in range(18):v=(j+.5)*2*pi/18;B(.17,.16,.15,(x+(q+.06)*np.cos(v),TT-.25,z+(q+.06)*np.sin(v)),BA,ry=pi/2-v)
        H_=2.95;P=[(q+.05,TT-.04),(q+.05,TT+.06),(q-.06,TT+.10)]+[((q-.08)*np.cos(u)**.86,TT+.10+H_*np.sin(u)) for u in np.linspace(0.02,pi/2-.03,13)]+[(0,TT+.10+H_)]
        t.lathe(P,(x,0,z),36,DO)
        for j in range(3):u=(.55,.95,1.25)[j];t.lathe([((q-.08)*np.cos(u)**.86+.03,TT+.06+H_*np.sin(u)),((q-.08)*np.cos(u+.05)**.86+.035,TT+.10+H_*np.sin(u+.05)),((q-.08)*np.cos(u+.06)**.86,TT+.11+H_*np.sin(u+.06))],(x,0,z),32,TU) if j<1 else None
        t.lathe([(.24,0),(.24,.06),(.10,.10),(.08,.20),(.17,.30),(.17,.38),(.06,.48),(0,.50)],(x,TT+.06+H_,z),14,TU)
    # the battlement: a solid wall to chest height, and stones with little pointed caps on it
    def para(w,a,b,q,d,yb=U2,hh=1.10):   # q: the wall's outer face
        al=w in(0,2);s=-1 if w in(2,3) else 1;c=(a+b)/2;l=b-a;bx_=lambda L,h,dd,u,y,o,m:B(L if al else dd,h,dd if al else L,(u,y,q+s*o) if al else (q+s*o,y,u),m)
        n=max(1,round(l/1.9))
        for j in range(n):bx_(l/n,hh,d-.03,a+l*(j+.5)/n,yb+hh/2,.02+(d-.03)/2,PL_);bx_(l/n,.08,d+.06,a+l*(j+.5)/n,yb+hh+.02,d/2-.01,TU)
        k=max(1,int(l//1.05))
        for j in range(k):
            u=a+l*(j+.5)/k;bx_(.56,.46,.34,u,yb+hh+.28,.20,BA);bx_(.42,.14,.28,u,yb+hh+.58,.20,BA);bx_(.24,.13,.20,u,yb+hh+.71,.20,BA)
    xo,zf,zb=X1+E+DT,E+DT,Z0-E-DT;tx=HS+E+DT
    xp=8.86;para(2,-xp,xp,zf,.52);para(0,-xp,-tx,zb,.52);para(0,tx,xp,zb,.52);para(1,-7.35,-3.45,-xo,.52);para(3,-7.35,-3.45,xo,.52)
    for s in(-1,1):   # where a tower's door opens: stone on both sides of it
        for z,(p,q) in((-1.0,((-3.5,-1.46),(-.54,zf-.5))),(-9.8,((zb+.5,-10.26),(-9.34,-7.3)))):
            for a_,b_ in(p,q):B(.10,1.10,b_-a_,(s*(X1+.01),U2+.55,(a_+b_)/2),PL_);B(.16,.08,b_-a_,(s*(X1+.0),U2+1.12,(a_+b_)/2),TU)
    za=CZ-HS-E-DT;zt=CZ+HS+E;yb=TC
    for w,a_,b_,q in((2,-tx+.015,tx-.015,zt),(0,-tx+.015,tx-.015,za),(1,za+.41,zt-.41,-tx),(3,za+.41,zt-.41,tx)):para(w,a_,b_,q,.40,yb,1.0);bar(w,(a_+b_)/2,yb-.08,q,.06,b_-a_+.14,.18,.16,TU)
    B(2*tx-.3,.06,zt-za-.3,(0,TC+.02,(za+zt)/2),PL_)
    for w,a_,b_,q in((2,-tx,tx,zt),):bar(w,(a_+b_)/2,U3-.10,q,.03,b_-a_,.12,.10,TU)
    import gyre;from shapely.geometry import Polygon as Pg
    for i in range(12):
        for j in range(8):
            x0=-xo+.3+(2*xo-.6)*i/12;z0=zb+.3+(zf-zb-.6)*j/8;gyre.flat(t.g(EXT,'limest#a98f75'),'limest#a98f75',Pg([(x0,z0),(x0+(2*xo-.6)/12,z0),(x0+(2*xo-.6)/12,z0+(zf-zb-.6)/8),(x0,z0+(zf-zb-.6)/8)]),U2-.035,up=1)
    # the timber balcony on carved brackets
    zq=1.55
    for x in(-1.9,-.65,.65,1.9):
        B(.14,.20,zq-.05,(x,U1-.22,E+zq/2-.02),WO)
        for j in range(5):B(.12,.10,.62-.11*j,(x,U1-.36-.10*j,E+(.62-.11*j)/2),WO)
    for j in range(8):B(4.6,.045,.17,(0,U1-.07,E+.10+.187*j),WO)
    B(4.64,.18,.06,(0,U1-.14,zq+.04),WO)
    def rail(p,q,al,at):
        L=abs(q-p);c=(p+q)/2;f=lambda l,h,d,u,y:B(l if al else d,h,d if al else l,(u,y,at) if al else (at,y,u),WO)
        f(L+.08,.07,.10,c,U1+1.05);f(L,.05,.05,c,U1+.90);f(L,.06,.06,c,U1+.10);n=max(2,round(L/.125))
        for j in range(n):f(.045,.76,.035,p+(q-p)*(j+.5)/n,U1+.50)
        for u in(p,q):f(.11,1.16,.11,u,U1+.56)
    rail(-2.24,2.24,True,zq-.02);rail(E+.05,zq-.02,False,-2.24);rail(E+.05,zq-.02,False,2.24)
    for x in(-2.24,2.24):B(.10,2.5,.10,(x,U1+1.25,zq-.02),WO);B(.09,.09,zq-.1,(x,U1+2.55,E+zq/2-.05),WO)
    B(4.9,.12,.12,(0,U1+2.55,zq-.02),WO)
    for j in range(6):y=U1+2.95-.065*j;B(5.1,.035,.30,(0,y,E+.12+.27*j),WO,rx=.23)
    # steps and low walls of the terraces
    def low(x0,x1,z0,z1,h=.55):
        n=max(1,round(max(x1-x0,z1-z0)/1.8));al=x1-x0>z1-z0
        for j in range(n):
            p0,p1=((x0+(x1-x0)*j/n,x0+(x1-x0)*(j+1)/n) if al else (x0,x1)),((z0,z1) if al else (z0+(z1-z0)*j/n,z0+(z1-z0)*(j+1)/n));(u,v),(c,d)=p0,p1
            B(v-u,h-GY,d-c,((u+v)/2,(h+GY)/2,(c+d)/2),PL_);B(v-u+(.0 if al else .08),.08,d-c+(.08 if al else 0),((u+v)/2,h+.02,(c+d)/2),TU)
    low(-3.5,-1.45,2.4,2.7);low(1.45,3.5,2.4,2.7);low(-3.5,-3.2,E,2.4);low(3.2,3.5,E,2.4);t.steps(-1.35,1.35,2.7,1,2,mat=BA)
    for s in(-1,1):
        u,v=sorted((s*3.35,s*8.2));low(u,s*5.6-.85,-14.2,-13.9);low(s*5.6+.85,v,-14.2,-13.9);low(u,u+.3,-13.9,Z0-E) if s>0 else low(v-.3,v,-13.9,Z0-E);low(v-.3,v,-13.9,-11.6) if s>0 else low(u,u+.3,-13.9,-11.6);t.steps(s*5.6-.8,s*5.6+.8,-14.2,-1,2,mat=BA)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    plain={r_(i) for i in('bathg','laun','stg','st1','cap','watch')}
    for r,q in enumerate(RMS):
        if r in OUT or r in PLAN['round']:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];i=q[0]
        for w in range(4):
            lo,hi=(x0,x1) if w in(0,2) else (z0,z1);x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02 and i not in('stg','st1','cap','laun'):put(r,w,p-x,.14,.02,(x+p)/2,.07,.010)
                x=k
        if r in plain:continue
        # a ceiling of round juniper poles on two carved beams
        al=x1-x0>z1-z0;a0,a1,b0,b1=(x0,x1,z0,z1) if al else (z0,z1,x0,x1);m=g((r,4),WOOD);n=max(4,round((a1-a0)/.56));P2='oak#7a5b41';mp=g((r,4),P2)
        for k in range(n):
            c=a0+(a1-a0)*(k+.5)/n;rr=.075+.012*((k*7)%3);p=[(c,y+h-rr*.8,b0+.02),(c,y+h-rr*.8,(b0+b1)/2),(c,y+h-rr*.8,b1-.02)] if al else [(b0+.02,y+h-rr*.8,c),((b0+b1)/2,y+h-rr*.8,c),(b1-.02,y+h-rr*.8,c)];K.tube(mp,P2,np.array(p,float),rr,8)
        for w in range(4):   # a plate all round that carries them
            al_=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;L_=(x1-x0) if al_ else (z1-z0);c=((x0+x1)/2 if al_ else (z0+z1)/2);k=g((r,w),WOOD);vic.bx(k,WOOD,L_ if al_ else .10,.16,.10 if al_ else L_,(c,y+h-.20,b+s*.05) if al_ else (b+s*.05,y+h-.20,c),r=.01,seg=.9)
    # wall niches with an arched head would stand in the way of furniture; the great hall gets a band of plain diamonds instead
    k=r_('salon');x0,x1,z0,z1=RMS[k][2:6]
    for w in range(4):
        al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;a0,a1=(x0,x1) if al else (z0,z1);n=round((a1-a0)/.30)
        for j in range(n):
            mt=('gloss#a5402f','gloss#d3a23f','gloss#3f6b52')[j%3];m=g((k,w),mt);u=a0+(a1-a0)*(j+.5)/n;yy=U1+3.55;f4=[(u-.10,0),(u,-.13),(u+.10,0),(u,.13)];c_=b+s*.006;pt=[((q_,yy+v,c_) if al else (c_,yy+v,q_)) for q_,v in f4];quad(m,mt,pt,(0,0,s) if al else (s,0,0))
        mt='gloss#5b2f25';L_=a1-a0;c=(a0+a1)/2
        for yy in(U1+3.37,U1+3.73):vic.bx(g((k,w),mt),mt,L_ if al else .012,.03,.012 if al else L_,(c,yy,b+s*.006) if al else (b+s*.006,yy,c),r=.002,seg=.9)
def quad(m,mat,P,n):
    P=np.array(P,float);F=np.array([[0,1,2],[0,2,3]])
    if np.cross(P[1]-P[0],P[2]-P[0])@np.array(n)<0:F=F[:,::-1]
    m.add(mat,P,F,np.zeros((4,2)),N=np.tile(np.array(n,float),(4,1)))
REG=dict(n='Ethiopian highland castle',model='Ethiopian highland castle',style='Ethiopian highland castle',look=8,after='djen',heat='rad()',tp="[('bt_wood','#6b4a33')]",ent=['porch',0,2.0,0],
 note='In the 1630s the emperor Fasilides settled in the highland town of Gondar, and for two hundred years the town grew palaces. Masons laid brown basalt in lime mortar and set red stone around the doors and windows. This home is our own design in that manner: round corner towers under domes, a battlement, and a flat roof to walk on.',
 hs=dict(sky='sky2',r0=0,yr=1680,sz='Extra large',d='A stone castle home from the highlands of Ethiopia. Four round towers with domes hold small round rooms on every floor: for music, stories, games, writing, stars and birds. A great hall opens to a timber balcony, coffee has a room of its own, and a winding stair climbs to a roof terrace and a lookout above it. Outside: a long garden pool, flat-topped acacias, coffee bushes and beehives.'),
 lot="""n='Ethiopian highland castle',D=22.6,gy=.45,dx=13.2,px=0,front=(0,3.4),drive=(5.2,1.5),ground='lawn',yard='gonda',deep=42.9,lab=16.5,letter='mblack',
  body=[(-8.74,8.74,-10.94,.14),(-2.49,2.49,-15.9,-10.9),(-12.4,-8.7,-2.8,.8),(8.7,12.4,-2.8,.8),(-12.4,-8.7,-11.6,-8.0),(8.7,12.4,-11.6,-8.0)],flat=[(-3.5,3.5,.14,2.7),(3.35,8.2,-14.2,-10.9),(-8.2,-3.35,-14.2,-10.9)],step=[(-1.35,1.35,2.68,3.34,-.02,-.45),(4.8,6.4,-14.85,-14.18,-.45,-.02),(-6.4,-4.8,-14.85,-14.18,-.45,-.02)],
  low=[(-3.5,-1.45,2.4,2.7,-.45,.55),(1.45,3.5,2.4,2.7,-.45,.55),(-3.5,-3.2,.14,2.4,-.45,.55),(3.2,3.5,.14,2.4,-.45,.55),(3.35,4.75,-14.2,-13.9,-.45,.55),(6.45,8.2,-14.2,-13.9,-.45,.55),(-4.75,-3.35,-14.2,-13.9,-.45,.55),(-8.2,-6.45,-14.2,-13.9,-.45,.55),(3.35,3.65,-13.9,-10.9,-.45,.55),(-3.65,-3.35,-13.9,-10.9,-.45,.55),(7.9,8.2,-13.9,-11.6,-.45,.55),(-8.2,-7.9,-13.9,-11.6,-.45,.55)],
  path=[(0,11.0),(0,3.2)],back=[(-5.6,-16.4),(-5.6,-14.7)],wstep=[(-1.45,1.45,2.6,3.4),(4.7,6.5,-14.9,-14.1),(-6.5,-4.7,-14.9,-14.1)],edge=[(-9.04,9.04,-11.24,.44),(-2.79,2.79,-16.2,-10.9),(-12.7,-8.7,-3.1,1.1),(8.7,12.7,-3.1,1.1),(-12.7,-8.7,-11.9,-7.7),(8.7,12.7,-11.9,-7.7),(-3.55,3.55,.1,2.75),(3.3,8.25,-14.25,-10.9),(-8.25,-3.3,-14.25,-10.9)],
  lamps=[(-1.3,1.0,2.4,.7),(1.3,1.0,2.4,.7)],park=[('car_offroad',13.2,8.2,'#8a8266',0,0)]""",
 yard="('binga',9.0,-5.0,P/2)")
