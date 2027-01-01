"""A Scottish tower house in the manner of the 1500s and 1600s: an L of thick harled stone with a winding stair in the angle, crow-stepped gables, round turrets carried on corbels at the corners,
a roof walk, and rooms stacked one over the other, the kitchen and cellars vaulted at the bottom. Our own design; it copies no building and carries nobody's arms."""
import numpy as np,make as K,vic
from math import pi
from ext import *
import spiral
OAK=(.44,.33,.22);STO=(.55,.52,.48);FLG=(.50,.48,.45);WOOD='oak#68594c';SW='limest#b9b0a4'
G=0;H0=3.4;U1,H1=3.90,5.0;U2,H2=9.30,3.2;U3,H3=12.90,3.0;U4,H4=16.35,2.7;GY=-.45
X0,X1,Z0=-8.0,7.0,-7.0;WX,WZ=.6,9.0;HS=2.35;CX,CZ=WX-.18-HS,.18+HS;R1=1.58   # the long part, the wing in front of its right end, the stair in the angle
HT=1.15;TR=dict(t1=(X0-.18-HT,-.85),t2=(X0-.18-HT,-6.05),t3=(1.70,WZ+.18+HT),t4=(5.90,WZ+.18+HT),t5=(X1+.18+HT,-6.05))   # the corner turrets
RM=[];ID={}
def R(i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H0):ID[i]=len(RM);RM.append((i,n,x0,x1,z0,z1,fc,yaw,y,h))
def T(i,n,cx,cz,q,*a,**k):R(i,n,cx-q,cx+q,cz-q,cz+q,*a,**k)
r_=lambda q:ID[q]
R('lobby','Entrance hall',WX,3.9,.14,WZ,FLG,.3);R('cloak','Guest bathroom',4.04,X1,.14,3.4,FLG,0);R('boot','Boot and curling room',4.04,X1,3.54,WZ,FLG,2.6)
R('kitchen','Vaulted kitchen',-3.0,3.8,Z0,0,FLG,.4);R('larder','Larder',X0,-3.14,Z0,-3.6,FLG,0);R('laun','Laundry',X0,-3.14,-3.46,0,FLG,.4);R('mech','Boiler room',3.94,X1,Z0,0,FLG,0)
T('stg','Winding stair',CX,CZ,HS,STO,-.4)
R('hall','Great hall',X0,3.4,Z0,0,OAK,.8,U1,H1);R('draw','Withdrawing room',3.54,X1,Z0,0,OAK,.3,U1,H1);R('lib','Library',WX,X1,.14,WZ,OAK,2.8,U1,H1);T('st1','Winding stair, level 2',CX,CZ,HS,STO,-.4,U1,H1)
R('main','Main bedroom',X0,-2.9,Z0,0,OAK,.5,U2,H2);R('mbath','Main bathroom',-2.76,1.2,Z0,-4.5,FLG,0,U2,H2);R('dress','Dressing room',-2.76,1.2,-4.36,-2.34,OAK,1.5,U2,H2);R('land','Landing',-2.76,1.2,-2.2,0,OAK,0,U2,H2);R('two','Tapestry bedroom',1.34,X1,Z0,0,OAK,-.5,U2,H2)
R('pass','Passage',WX,2.2,.14,3.3,OAK,3.1,U2,H2);R('bathb','Bathroom',2.34,X1,.14,3.3,FLG,-.4,U2,H2);R('three','Front bedroom',WX,X1,3.44,WZ,OAK,2.8,U2,H2);T('st2','Winding stair, level 3',CX,CZ,HS,STO,-.4,U2,H2)
R('gal','Long gallery',X0,X1,Z0,0,OAK,1.5,U3,H3);R('stud','Painting and music room',WX,X1,.14,WZ,OAK,2.8,U3,H3);T('st3','Winding stair, level 4',CX,CZ,HS,STO,-.4,U3,H3)
for i,n in(('t1','Reading turret'),('t2','Star-gazing turret'),('t3','Writing turret'),('t4','Sewing turret'),('t5','Map turret')):T(i,n,*TR[i],HT,OAK,0,U3,2.5)
T('cap','Top of the winding stair',CX,CZ,HS,STO,-.4,U4,H4)
EXT=len(RM);PZ=5.95
R('porch','Front court',-3.4,WX-.14,PZ,WZ-.1,STO,-1.2,G,3.0);R('back','Kitchen court',-4.6,2.6,-10.6,Z0-.14,STO,pi,G,3.0);R('roof','Roof walk',WX,X1,1.15,8.4,STO,2.8,U4,3.0)
W=[];D=[]
def win(i,w,c,hw,y0,y1,n=2):
    for q in c:W.append((r_(i),w,round(q-hw,4),round(q+hw,4),y0,y1,n))
def door(a,b,c,hw,h):D.append((r_(a),r_(b),round(c-hw,4),round(c+hw,4),h))
win('kitchen',0,(.15,),.46,1.35,2.50,1);win('larder',1,(-5.3,),.26,1.5,2.3,1);win('laun',1,(-1.75,),.32,1.35,2.4,1);win('mech',3,(-1.8,),.26,1.5,2.3,1);win('boot',3,(6.2,),.34,1.35,2.45,1);win('boot',2,(5.5,),.34,1.35,2.45,1);win('lobby',2,(2.25,),.34,1.35,2.45,1);win('cloak',3,(1.8,),.28,1.45,2.4,1)
win('hall',0,(-5.9,-2.3,1.3),.68,.95,3.75);win('hall',2,(-6.35,),.55,.95,3.75);win('draw',0,(5.25,),.62,.95,3.55);win('lib',2,(3.8,),.80,.95,3.75);win('lib',3,(4.6,),.62,.95,3.55)
win('main',0,(-5.4,),.58,.80,2.35);win('main',2,(-6.3,),.52,.80,2.35);win('mbath',0,(-.8,),.40,1.1,2.35);win('two',0,(4.2,),.58,.80,2.35);win('two',3,(-2.0,),.45,.80,2.35);win('bathb',3,(1.7,),.38,1.1,2.35);win('three',2,(3.8,),.62,.80,2.35);win('three',3,(6.3,),.48,.80,2.35)
win('gal',0,(-6.2,-3.2,-.2,2.8,5.6),.46,.80,2.20);win('gal',2,(-5.9,),.44,.80,2.20);win('stud',3,(2.4,6.2),.46,.80,2.20);win('stud',2,(3.8,),.46,.80,2.20)
for i,w,v in(('t1',1,2),('t2',1,0),('t3',2,1),('t4',2,3),('t5',3,0)):win(i,w,(TR[i][w%2==1],),.25,.90,1.95,1);win(i,v,(TR[i][v%2==1],),.25,.90,1.95,1)
for i,y0,y1 in(('stg',1.7,2.7),('st1',1.5,2.8),('st2',1.2,2.3),('st3',1.1,2.2),('cap',1.0,2.0)):win(i,1,(CZ,),.24,y0,y1,1);i in('st1','st2','st3','cap') and win(i,2,(CX,),.24,y0,y1,1)
door('lobby','stg',CZ,.44,2.1);door('lobby','kitchen',2.3,.52,2.3);door('lobby','cloak',1.6,.42,2.05);door('lobby','boot',6.2,.45,2.1);door('kitchen','stg',CX,.44,2.1);door('kitchen','larder',-5.3,.45,2.1);door('kitchen','laun',-1.7,.45,2.1);door('kitchen','mech',-1.0,.45,2.1)
door('hall','st1',CX,.48,2.2);door('hall','draw',-1.3,.52,2.4);door('hall','lib',2.1,.60,2.5);door('draw','lib',5.5,.50,2.4);door('lib','st1',CZ,.44,2.2)
door('land','st2',CX+.35,.44,2.1);door('pass','st2',CZ,.42,2.1);door('land','main',-1.1,.45,2.1);door('land','two',-1.1,.45,2.1);door('main','mbath',-5.7,.42,2.05);door('main','dress',-3.35,.42,2.05);door('pass','three',1.4,.45,2.1);door('pass','bathb',1.7,.42,2.05)
door('gal','st3',CX,.45,2.1);door('stud','st3',CZ,.42,2.1);door('gal','stud',3.8,.62,2.2)
for i,w in(('t1','z'),('t2','z'),('t5','z')):door('gal',i,TR[i][1],.38,1.95)
for i in('t3','t4'):door('stud',i,TR[i][0],.38,1.95)
door('lobby','porch',7.45,.55,2.35);door('kitchen','back',-1.9,.48,2.1);door('cap','roof',CZ,.42,2.0)
def _w(a,b,n):return spiral.plan(r_(a),r_(b),CX,CZ,R1,345,s=1,n=n,r0=.12,frame=SW,mt='limest#c4bcb0',hr=SW,bal=1)
PLAN=dict(clip=99.,H=H0,tx=.20,u0=.73,hdri='je_gray_park',style='scot',midrail=False,rail='oak',ground=1,gy=GY,lot=[0,1,21,20],path=[0,0,13.],foot=[0,1.,20.,20.],rooms=RM,win=W,doors=D,
 out={i:(5,) for i in range(EXT,EXT+3)},bare=[],sky=[],stairs=[_w('stg','st1',20),_w('st1','st2',28),_w('st2','st3',19),_w('st3','cap',18)],under={r_(i):'vault' for i in('kitchen','larder','laun','boot')},
 round={**{r_(i):dict(flat=.70) for i in('stg','st1','st2','st3','cap')},**{r_(i):dict(flat=.50) for i in TR}})
DT=.56
def still(lo,hi):   # gable steps, chimneys and corbels are drawn where the thick wall ends up
    c_=(lo+hi)/2
    if lo[1]>U4+2.25 and hi[1]<TC+.05 and 2.7<np.hypot(c_[0]-CX,c_[2]-CZ)<3.8:return True
    if lo[1]>U4-.06 and lo[2]>.3 and (hi[0]-lo[0]>6 or lo[0]>1.2 or lo[2]>CZ-.9) and lo[0]>-.3 and hi[1]<U4+3.3 and not (hi[0]<1.0 and abs((lo+hi)[2]/2-CZ)<1.0):return True
    return lo[1]>U3+H3-.1 and hi[2]<.95 and (hi[0]<X0+.5 or lo[0]>X1-.5 or hi[1]>21.4) and hi[1]-lo[1]<9 and not any(np.hypot(*(np.array(c)-((lo+hi)/2)[[0,2]]))<2.2 and hi[1]<TT+.3 for c in TR.values()) or hi[1]<U3+.02 and lo[1]>U3-2.7 and hi[0]-lo[0]>1.5 and any(np.hypot(*(np.array(c)-((lo+hi)/2)[[0,2]]))<.05 for c in TR.values())
PLAN['still']=still;PLAN['foot']='limest#b5aa98'
EV=U3+H3+.34;SL=1.28;TW=U4+1.10;TC=U4+H4+.30;TT=U3+2.70;E=.14
SEG=[(0,X0-E,X1+E,Z0-E,GY,EV),(1,Z0-E,E,X0-E,GY,EV),(3,Z0-E,E,X1+E,GY,EV),(2,X0-E,WX-E,E,GY,EV),(1,E,WZ+E,WX-E,GY,TW),(3,E,WZ+E,X1+E,GY,TW),(2,WX-E,X1+E,WZ+E,GY,TW)]
_o=lambda y,h:(y,y+h)
OPN=[(2,CX-.48+d,CX+.48+d,y,y+h,E) for y,h,d in((0,2.1,0),(U1,2.2,0),(U2,2.1,.35),(U3,2.1,0))]+[(1,CZ-.44,CZ+.44,y,y+h,WX-E) for y,h in((0,2.1),(U1,2.2),(U2,2.1),(U3,2.1),(U4,2.0))]
OPN+=[((1 if i!='t5' else 3),TR[i][1]-.38,TR[i][1]+.38,U3,U3+1.95,(X0-E if i!='t5' else X1+E)) for i in('t1','t2','t5')]+[(2,TR[i][0]-.38,TR[i][0]+.38,U3,U3+1.95,WZ+E) for i in('t3','t4')]
def planes(PL,wins,doors,tw):
    s=Shell(PL,wins,list(doors)+OPN,EXT);W=s.wall;C=COL[0]
    for w,a,b,at,y0,y1 in SEG:W(w,3,a,b,GY,-.04,at);W(w,0,a,b,-.04,y1,at)
    s.gable_x(X0-E,X1+E,Z0-E,E,EV,SL,.0,-.30,mat=0)
    f=lambda i,m,a,b,w:(tw.wall(r_(i),m,a,b,C,tuple(k for k in range(4) if k not in w),.14),tw.wall(r_(i),m,a,b,C,w,.08))
    q=(0,3);f('stg',3,GY,-.04,q);f('stg',0,-.04,U1-.12,q);f('st1',0,U1-.12,U2-.12,q);f('st2',0,U2-.12,U3-.12,q);f('st3',0,U3-.12,U4-.12,q);f('cap',0,U4-.12,TC,());tw.cone(CX,CZ,HS+.14+.30,TC+.02,1.55,32)
    for i,(x,z) in TR.items():f(i,0,U3-.12,TT,((3,) if i in('t1','t2') else (1,) if i=='t5' else (0,)));tw.cone(x,z,HT+.14+.22,TT+.02,2.1,24,cut=(1,0,X0-.5,U3+H3+.1) if i in('t1','t2') else (-1,0,-X1-.5,U3+H3+.1) if i=='t5' else (0,-1,-WZ-.5,U3+H3+.1))
    for w,a,b,at in((2,-3.4,WX-E,WZ-.1),(1,PZ,WZ-.1,-3.4),(0,-4.6,2.6,-10.6),(1,-10.6,Z0-E,-4.6),(3,-10.6,Z0-E,2.6)):W(w,3,a,b,GY,-.02,at)
CRB=[(0,-2.0),(.16,-1.96),(.30,-1.72),(.34,-1.62),(.52,-1.40),(.56,-1.28),(.78,-1.05),(.82,-.92),(1.04,-.68),(1.08,-.55),(1.26,-.34),(1.33,-.20),(1.33,-.05),(0,-.05)];CRB=[(p*1.42,h*1.25-.0) for p,h in CRB]   # rings of corbels, each a little wider
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;r=(CX,CZ)
    def frame(tr,gl,w,a,b,lo,hi,at):   # dressed stone round a window, a stone bar down the middle of the wide ones
        bar=tr.bar;c=(a+b)/2;W=b-a;H=hi-lo;q=(lo+hi)/2;tr.sash(gl,w,a,b,lo,hi,at)
        if W>.85:bar(w,c,q,at,-.045,.085,H,.10);bar(w,c,lo+H*.60,at,-.045,W,.075,.10)
        for u,k in((a-.09,1),(b+.09,-1)):
            bar(w,u,q,at,.012,.18,H+.02,.05)
            n=max(1,round(H/.62))
            for j in range(n):bar(w,u-k*.05,lo+H*(j+.5)/n,at,.011,.27,H/n*.48,.048)   # long and short stones in turn
        bar(w,c,hi+.10,at,.014,W+.44,.20,.054);bar(w,c,lo-.06,at,.03,W+.36,.12,.11)
    for w,a,b,lo,hi,at in wins:frame(t,glass,w,a,b,lo,hi,at)
    CR={**{r_(i):(CX,CZ,HS) for i in('stg','st1','st2','st3','cap')},**{r_(i):(*c,HT) for i,c in TR.items()}}
    for k,w,a,b,lo,hi,_ in W:
        if k in CR:x,z,h=CR[k];gl=[];y=RM[k][8];frame(Trim(g,(EXT,100+10*k+w),GY),gl,w,a,b,lo+y,hi+y,(z-h-.14,x-h-.14,z+h+.14,x+h+.14)[w]);glass.append(('r',k,*gl[0]))
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17)
        for u,k in((a-.12,1),(b+.12,-1)):
            bar(w,u,(lo+hi)/2,at,.02,.24,hi-lo,.08);n=4
            for j in range(n):bar(w,u-k*.05,lo+(hi-lo)*(j+.5)/n,at,.018,.34,(hi-lo)/n*.48,.074)
        bar(w,c,hi+.13,at,.022,b-a+.60,.26,.084)
        if hi<3 and w==1:bar(w,c,hi+.42,at,.05,b-a+.86,.10,.16);bar(w,c,hi+.30,at,.03,b-a+.62,.14,.10)
    def arc(cx,cz,r0,r1,y0,y1,mat='ext',n=32):
        mm=t.m if mat=='ext' else t.g(EXT,mat)
        for i in range(n):spiral.wedge(mm,mat,cx,cz,r0,r1,2*pi*i/n,2*pi*(i+1)/n,y0,y1,1)
    # bands of corbels under the eaves, all the way round
    def course(w,l0,l1,at,y,blocks=1):
        c,l=(l0+l1)/2,l1-l0;bar(w,c,y,at,.10,l+.0,.14,.22);bar(w,c,y-.13,at,.05,l,.10,.12);n=max(1,round(l/.62))
        for i in range(n if blocks else 0):bar(w,l0+l*(i+.5)/n,y-.28,at,.06,.24,.22,.14);bar(w,l0+l*(i+.5)/n,y-.43,at,.03,.18,.12,.08)
    course(0,X0-E,X1+E,Z0-E,EV-.14);course(2,X0-E,CX-HS-.1,E,EV-.14)
    for w,a,b,at in((1,CZ+HS,WZ+E,WX-E),(3,E,WZ+E,X1+E),(2,WX-E,X1+E,WZ+E)):course(w,a,b,at,U4-.06)
    for w,a,b,at in SEG and [(0,X0-E,X1+E,Z0-E),(1,Z0-E,E,X0-E),(3,Z0-E,WZ+E,X1+E),(2,X0-E,CX-HS,E),(2,WX-E,X1+E,WZ+E),(1,CZ+HS,WZ+E,WX-E)]:bar(w,(a+b)/2,.02,at,.03,b-a,.16,.10);bar(w,(a+b)/2,U1-.22,at,.02,b-a,.12,.06)
    for y,h,e in((.02,.16,.08),(U1-.22,.12,.05),(U2-.20,.12,.05),(U3-.20,.12,.05),(U4-.10,.14,.08),(TC-.34,.12,.07+DT),(TC-.12,.14,.18+DT)):arc(CX,CZ,HS+.10+(DT if y>TC-1 else 0),HS+.14+e,y-h/2,y+h/2,n=40)
    for i in range(22):a=(i+.5)*2*pi/22;ro=HS+.20+DT;B(.20,.20,.16,(CX+ro*np.cos(a),TC-.26,CZ+ro*np.sin(a)),ry=pi/2-a)
    FIN=[(0,-.30),(.15,-.28),(.08,0),(.17,.14),(.18,.24),(.08,.38),(.03,.50),(.018,1.3),(0,1.32)]
    def vane(x,y,z,k=1.):t.lathe([(p*k,h*k) for p,h in FIN],(x,y,z),12,'copper');[B((.46-.1*i)*k,.075*k,.012,(x+.02+(.46-.1*i)*k/2,y+(1.18-.08*i)*k,z),'copper') for i in range(4)]
    vane(CX,TC+.02+(HS+.44)*1.55,CZ,1.2)
    for i,(x,z) in TR.items():
        t.lathe([(p,U3+h) for p,h in CRB],(x,0,z),28);vane(x,TT+.02+(HT+.36)*2.1,z,.8)
        for y,h,e in((U3-.02,.16,.07),(U3+.72,.09,.05),(TT-.30,.10,.06),(TT-.10,.12,.15)):arc(x,z,HT+.10,HT+.14+e,y-h/2,y+h/2,n=28)
    # crow steps up both gables, and chimneys on top of them
    hw=(Z1_-(Z0-E))/2;zc=(Z1_+Z0-E)/2;ry=EV+hw*SL;n=9;hw+=DT;E0=ry-hw*SL
    for s_,xg in((-1,X0-E),(1,X1+E)):
        x=xg+s_*(DT-.34)
        for e in(-1,1):
            for k in range(n):
                z1=hw-hw*k/n;z2=hw-hw*(k+1)/n;yt=E0+(hw-z2)*SL+.16;zm=zc+e*(z1+z2)/2;yb=max(E0+(hw-z1)*SL-.30,EV-.42)
                B(.72,yt-yb,z1-z2+.01,(x,(yt+yb)/2,zm));B(.84,.07,z1-z2+.07,(x,yt+.02,zm))
        B(.80,2.5,1.9,(x,ry+.55,zc));B(.94,.14,2.04,(x,ry+1.62,zc));B(1.02,.12,2.12,(x,ry+1.82,zc));[t.lathe([(0,0),(.13,0),(.11,.10),(.10,.50),(.13,.56),(.13,.62),(0,.62)],(x,ry+1.88,zc+q),10,'terra') for q in(-.60,0,.60)]
    x=3.47;B(1.7,3.0,.80,(x,ry+.2,zc));B(1.84,.14,.94,(x,ry+1.52,zc));B(1.92,.12,1.02,(x,ry+1.72,zc));[t.lathe([(0,0),(.13,0),(.11,.10),(.10,.50),(.13,.56),(.13,.62),(0,.62)],(x+q,ry+1.78,zc),10,'terra') for q in(-.5,0,.5)]
    B(X1-X0-.9,.10,.24,((X0+X1)/2,ry+.02,zc),'slate')
    # small stone dormers with pointed heads, over the long gallery's front
    # the parapet of the roof walk: solid to chest height, and higher blocks with gaps to look through
    xo,xi,zo=X1+E+DT,WX-E-DT,WZ+E+DT
    def para(w,a,b,q,d):   # q: the wall's outer face, d: how thick
        al=w==2;s=-1 if w!=1 else 1;c=(a+b)/2;l=b-a;bx_=lambda L,hh,dd,u,y,o,m='ext':B(L if al else dd,hh,dd if al else L,(u,y,q+s*o) if al else (q+s*o,y,u),m)
        bx_(l,1.10,d-.012,c,U4+.55,.012+(d-.012)/2);bx_(l+.04,.07,d+.06,c,TW+.03,d/2-.01)
        k=max(1,int(l//1.5))
        for j in range(k):u=a+l*(j+.5)/k;bx_(.78,.52,.36,u,TW+.32,.20);bx_(.86,.08,.46,u,TW+.61,.20)
    para(1,CZ+2.75,zo-.03,xi,.68);para(3,1.1,zo-.03,xo,.68);para(2,xi+.03,xo-.03,zo,.68);B(X1-WX,.46,.62,((WX+X1)/2,U4+.23,8.72));B(X1-WX,.06,.68,((WX+X1)/2,U4+.49,8.72))   # a stone seat runs along the front
    B(xo-.03-WX+.1,1.35,.50,((WX-.1+xo-.03)/2,U4+.66,.86));B(xo+.03-WX+.1,.08,.62,((WX-.1+xo+.03)/2,U4+1.37,.86));B(xo-xi-.5,.04,zo-.9,((xi+xo)/2,U4-.03,(zo+.4)/2),'#666c6e')
    zq=7.3;B(.64,2.5,1.30,(xo-.33,U4+1.2,zq));B(.78,.12,1.44,(xo-.33,U4+2.36,zq));B(.86,.10,1.52,(xo-.33,U4+2.50,zq));[t.lathe([(0,0),(.13,0),(.11,.10),(.10,.50),(.13,.56),(.13,.62),(0,.62)],(xo-.33,U4+2.55,zq+q),10,'terra') for q in(-.34,.34)]
    # steps, and low walls of the two courts
    def low(x0,x1,z0,z1,h=.92):B(x1-x0,h-GY,z1-z0,((x0+x1)/2,(h+GY)/2,(z0+z1)/2));B(x1-x0+.10,.09,z1-z0+.10,((x0+x1)/2,h+.03,(z0+z1)/2))
    B(WX-E+3.4,.08,WZ-.1-PZ,((WX-E-3.4)/2,-.045,(PZ+WZ-.1)/2),'stonef');t.steps(-2.6,-.6,WZ-.1,1,2);low(-3.4,-2.75,WZ-.4,WZ-.1);low(-.45,WX-E,WZ-.4,WZ-.1);low(-3.4,-3.1,PZ,WZ-.1)
    B(7.2,.08,3.46,(-1.0,-.045,-8.87),'stonef');t.steps(-1.6,.4,-10.6,-1,2);low(-4.6,-1.75,-10.6,-10.3);low(.55,2.6,-10.6,-10.3);low(-4.6,-4.3,-10.6,Z0-E);low(2.3,2.6,-10.6,Z0-E)
Z1_=E
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    beam={r_(i) for i in('hall','draw','lib','main','two','three','gal','stud','land','pass','dress')};low_={r_(i) for i in('lobby','cloak','boot','kitchen','larder','laun','mech')}
    for r,q in enumerate(RMS):
        if r in OUT or r in PLAN['round']:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];i=q[0]
        for w in range(4):
            lo,hi=(x0,x1) if w in(0,2) else (z0,z1);x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02 and r not in low_:put(r,w,p-x,.16,.022,(x+p)/2,.08,.011)
                x=k
        if r in beam:   # oak beams across, painted underneath, and boards over them
            m=g((r,4),WOOD);al=x1-x0>z1-z0;a0,a1,b0,b1=(x0,x1,z0,z1) if al else (z0,z1,x0,x1);big=i in('hall','lib');sp=1.35 if big else .92;n=max(2,round((a1-a0)/sp));wd,ht=(.24,.30) if big else (.15,.19)
            for k in range(1,n):
                c=a0+(a1-a0)*k/n;K.B(m,WOOD,wd if al else b1-b0,ht,b1-b0 if al else wd,(c,y+h-ht/2,(b0+b1)/2) if al else ((b0+b1)/2,y+h-ht/2,c),r=.008,seg=.9)
                if i in('gal','hall','lib','draw','main') :   # a painted band on each side of a beam: small lozenges in turn
                    P=('gloss#b5482f','gloss#3f6f63','gloss#d9a441','gloss#35506e');nn=round((b1-b0)/.34)
                    for j in range(nn):
                        mt=P[(j+k)%4];u=b0+(b1-b0)*(j+.5)/nn;mm=g((r,4),mt)
                        for s in(-1,1):c_=c+s*(wd/2+.003);yy=y+h-ht*.55;f4=[(u-.11,0),(u,-ht*.30),(u+.11,0),(u,ht*.30)];pt=[((c_,yy+v,a) if al else (a,yy+v,c_)) for a,v in f4];quad(mm,mt,pt,(s,0,0) if al else (0,0,s))
            for w in range(4):
                al_=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;L_=(x1-x0) if al_ else (z1-z0);c=((x0+x1)/2 if al_ else (z0+z1)/2);k=g((r,w),WOOD);vic.bx(k,WOOD,L_ if al_ else .07,.14,.07 if al_ else L_,(c,y+h-.07,b+s*.035) if al_ else (b+s*.035,y+h-.07,c),r=.01,seg=.9)
    # a ledge between the two rows of shelves in the library
    x0,x1,z0,z1=RMS[r_('lib')][2:6]
    for w,x,s,(a,b) in((1,x0,1,LEDGE),):
        k=g((r_('lib'),w),WOOD)
        for yy,h,d in((2.42,.10,.46),(2.49,.05,.52)):vic.bx(k,WOOD,d,h,b-a,(x+s*d/2,U1+yy,(a+b)/2))
LEDGE=(3.3,8.95)
def quad(m,mat,P,n):
    P=np.array(P,float);F=np.array([[0,1,2],[0,2,3]])
    if np.cross(P[1]-P[0],P[2]-P[0])@np.array(n)<0:F=F[:,::-1]
    m.add(mat,P,F,np.zeros((4,2)),N=np.tile(np.array(n,float),(4,1)))
REG=dict(n='Scottish tower house',model='Scottish tower house',style='Scottish tower house',look=8,after='bohem',heat='rad()',tp="[('bt_wood','#6b4a33')]",ent=['porch',-1.6,8.2,-1.2],
 note='In the 1500s and 1600s, families with land in Scotland built their homes upward. The kitchen and the cellars are at the bottom under stone vaults, the great hall is above them, then come the bedrooms, and a long gallery at the top. One winding stair in the corner of the L joins all the floors. The round turrets do not reach the ground: they rest on rings of stones, each sticking out a little more than the one below.',
 hs=dict(sky='sky2',r0=0,yr=1590,sz='Extra large',d='A tall castle home of rough-plastered stone, five levels high, with five hanging turrets and crow-stepped gables. A great hall, a library with a rolling ladder, a long gallery with painted beams, a vaulted kitchen and a roof walk with a view over everything. Outside: a walled garden and a curling pond that freezes in winter.'),
 lot="""n='Scottish tower house',D=22.6,gy=.45,dx=12.2,px=-1.6,front=(-1.6,9.7),drive=(3.0,1.5),ground='lawn',yard='scot',deep=42.9,lab=15.6,letter='mblack',
  body=[(-8.14,7.14,-7.14,.14),(.46,7.14,.14,9.14),(-4.0,.5,.1,4.6)],flat=[(-3.4,.46,5.95,8.9),(-4.6,2.6,-10.6,-7.1)],step=[(-2.6,-.6,8.85,9.50,-.02,-.45),(-1.6,.4,-11.2,-10.55,-.45,-.02)],
  low=[(-3.4,-2.75,8.5,8.9,-.45,.92),(-.45,.46,8.5,8.9,-.45,.92),(-3.4,-3.1,5.95,8.9,-.45,.92),(-4.6,-1.75,-10.6,-10.3,-.45,.92),(.55,2.6,-10.6,-10.3,-.45,.92),(-4.6,-4.3,-10.6,-7.1,-.45,.92),(2.3,2.6,-10.6,-7.1,-.45,.92)],
  path=[(-1.6,11.0),(-1.6,9.3)],back=[(-.6,-12.0),(-.6,-10.9)],wstep=[(-2.7,-.5,8.8,9.6),(-1.7,.5,-11.3,-10.5)],edge=[(-8.44,7.44,-7.44,.44),(.16,7.44,.1,9.44),(-4.3,.5,.1,4.9),(-3.45,.46,5.9,9.0),(-4.65,2.65,-10.65,-7.1)],
  lamps=[(-.2,6.7,2.6,.7)],park=[('car_offroad',12.2,7.0,'#3c4a3e',0,0)]""",
 yard="('binga',8.6,-3.0,P/2)")
