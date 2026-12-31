"""A slim apartment building on a small Tokyo plot: five floors of bare concrete, one home to a floor (two on the third), balconies toward the street behind thin white louvers, a roof everybody shares. Our own design; it copies no building."""
import numpy as np,make as K,vic
from math import pi,sin,cos
from ext import *
OAK=(.74,.63,.48);TIL=(.72,.74,.74);CON=(.62,.62,.61);TAT=(.70,.70,.50);DEK=(.58,.56,.53);G=0;WOOD='white';GY=-.15
Y=[0,3.10,6.10,9.10,12.10,15.30]   # the floors, and the roof everybody shares
H0,HN,H5=2.70,2.58,2.78;HT=[H0,HN,HN,HN,H5]
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H0:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
XL,XR,ZB,ZM,ZF,ZO=-4.0,4.0,-6.5,-.10,4.95,6.30;CX=-1.5;E0,E1=-1.35,.55;K0=.70   # the core along the left side; the lift and the way in; the rooms at the right
LX,LZ=(E0+E1)/2,ZB+.95;cell=lambda n:R(f'c{n}','Elevator',E0,E1,ZB,ZB+1.90,OAK,pi/2,Y[n-1],HT[n-1])
def home(n,who,bed,live,lx0=XL,lx1=XR):
    y,h=Y[n-1],HT[n-1];q=lambda i,nm,*a:R(f'{i}{n}',nm,*a,y,h)
    return [q('h','Landing, level '+str(n),XL,CX,ZB,ZM,CON,0),cell(n),q('g','Way in',E0,E1,-3.30,ZM,OAK,pi),q('t','Toilet',E0,E1,-4.46,-3.42,OAK,-pi/2),q('w','Washstand room',K0,2.25,-2.20,ZM,TIL,.6),q('b','Bathing room',2.37,XR,-2.20,ZM,TIL,-pi/2),q('s',bed,K0,XR,ZB,-2.32,OAK,.3),q('l',live,lx0,lx1,ZM+.12,ZF,OAK,-.6)]
ROOMS=[R('lobby','Entrance hall',XL,CX,ZB,3.20,CON,0),cell(1),R('pass','Back passage',E0,E1,-4.46,-2.42,CON,-pi/2),R('trash','Sorting room for waste',K0,2.28,ZB,-2.42,CON,0),R('mech','Machine room',2.40,XR,ZB,-2.42,CON,0),R('bikes','Bicycle room',E0,XR,-2.30,1.90,CON,-pi/2),
 *home(2,'','Children’s room','Family room',XL,1.06),R('wa2','Straw-mat room',1.18,XR,ZM+.12,ZF,TAT,-.4,Y[1],HN),
 *home(3,'','Bedroom','Listening room',-.60,XR),R('sa3','One-room home',XL,-.74,2.32,ZF,OAK,.4,Y[2],HN),R('sk3','Its kitchen and way in',XL,-2.30,ZM+.12,2.20,OAK,pi,Y[2],HN),R('ub3','Three-in-one bathroom',-2.18,-.74,ZM+.12,2.20,TIL,0,Y[2],HN),
 *home(4,'','Bedroom with the comic shelf','Room of trains and cats'),*home(5,'','Bedroom at the top','Garden lover’s living room'),R('head','Stair to the roof',XL,CX,ZB,ZM,CON,0,Y[5],2.35),
 R('porch','Porch',XL,CX,3.36,ZO,DEK,0),R('park','Parking space',E0,XR,2.06,ZO,CON,0),*[R(f'k{n}','Balcony',XL if n!=3 else -.60,XR,5.10,ZO,DEK,0,Y[n-1],HN) for n in(2,3,4,5)],R('ka3','Balcony of the one-room home',XL,-.74,5.10,ZO,DEK,0,Y[2],HN),
 R('roof','Shared roof garden',XL,XR,.05,ZO,DEK,0,Y[5],3.0),R('roofb','Roof, back part',E0,XR,ZB,-.07,DEK,pi,Y[5],3.0)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['porch'];r_=IX.get;d=lambda a,b,p,q,h:(r_(a),r_(b),p,q,h)
DOORS=[d('lobby','porch',-3.55,-1.95,2.25),d('lobby','c1',LZ-.44,LZ+.44,2.05),d('lobby','pass',-3.9,-3.0,2.05),d('pass','trash',-3.5,-2.65,2.05),d('trash','mech',-3.9,-3.05,2.05),d('lobby','bikes',-.75,.25,2.05),d('bikes','park',2.2,3.6,2.05)]
WIN=[]
w_=lambda n,w,a,b,lo,hi,k=1:WIN.append((r_(n),w,a,b,lo,hi,k))
for n in(2,3,4,5):
    DOORS+=[d(f'h{n}',f'c{n}',LZ-.44,LZ+.44,2.05),d(f'h{n}',f'g{n}',-1.20,-.35,2.05),d(f'g{n}',f't{n}',-1.25,-.55,2.00),d(f'g{n}',f'w{n}',-1.62,-.90,2.00),d(f'w{n}',f'b{n}',-1.60,-.88,2.00),d(f'g{n}',f's{n}',-3.22,-2.45,2.00),d(f'g{n}',f'l{n}',-.52 if n==3 else -.95,.36 if n==3 else -.05,2.05)]
    w_(f'h{n}',0,-3.5,-2.0,.95,2.15,2);w_(f'h{n}',1,-4.55,-4.15,.75,2.35);w_(f'b{n}',3,-1.55,-.75,1.35,1.95);w_(f's{n}',0,1.35,3.35,.85,2.10,2);w_(f's{n}',3,-4.8,-4.0,.85,2.10)
w_('lobby',2,-1.85,-1.60,.05,2.25);w_('bikes',3,-1.2,.8,1.75,2.25,2);w_('trash',0,1.15,1.85,1.75,2.25);w_('mech',0,2.85,3.55,1.75,2.25)
DOORS+=[d('l2','wa2',1.55,3.35,2.05),d('l2','k2',-3.35,-1.55,2.15),d('wa2','k2',1.70,3.50,2.15),d('h3','sk3',-3.15,-2.35,2.05),d('sk3','ub3',.88,1.60,1.95),d('sk3','sa3',-3.18,-2.42,2.15),d('sa3','ka3',-3.65,-2.15,2.15),d('l3','k3',.55,2.35,2.15),d('l4','k4',-2.9,-1.1,2.15),d('l5','k5',-1.6,1.6,2.35),
 d('head','roof',-2.75,-1.85,2.05)]
w_('l2',2,-.95,.65,.80,2.15,1);w_('l3',2,2.75,3.70,.05,2.15);w_('l4',2,.3,3.3,.05,2.15,3);w_('l5',2,-3.6,-2.0,.05,2.35);w_('l5',2,2.0,3.6,.05,2.35);w_('l4',1,3.0,4.4,.85,2.15,2);w_('l5',1,3.0,4.4,.85,2.15,2);w_('l5',3,1.2,3.8,.75,2.15,2);w_('l3',3,3.0,4.4,.85,2.15,2);w_('wa2',3,1.9,3.1,.45,1.35,1);w_('sa3',1,3.2,4.4,.85,2.10,1);w_('l2',1,3.0,4.4,.85,2.15,2)
FL=['lobby','h2','h3','h4','h5','head'];ZT,ZS=-5.30,-1.30
PLAN=dict(H=HN,tx=.05,u0=.73,hdri='je_gray_park',style='tokyo',rail='steel',midrail=False,ground=1,gy=GY,lot=[2,0,14,20],path=[-2.75,0,18],foot=[2,1,14,16],rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},bare=[],sky=[],cutpoly=1,way=[d('porch','park',4.0,6.2,2.6),d('roof','roofb',-1.2,3.9,2.8)],
 stairs=[dict(a=r_(a),b=r_(b),x0=XL,x1=-2.88,z0=ZT,z1=ZS,ax=1,s=-1,n=17,well=[XL,-2.88,ZT,ZS-.62],main=1,stack=1) for a,b in zip(FL,FL[1:])],
 lift=dict(cx=LX,cz=LZ,r=.93,a=pi,solid=1,look='steel',rooms=[r_(q) for q in('h5','h4','h3','h2','lobby')],cells=[r_(f'c{n}') for n in(5,4,3,2,1)],names=['Level 5: garden lover · stairs to the roof','Level 4: trains, cats and comics','Level 3: listening room · one-room home','Level 2: family with a straw-mat room','Entrance, bicycles and waste'],tags=['5','4','3','2','1'],span=Y[4::-1]))
# ---------- the outside
XA,XB,ZA,ZW=XL-.14,XR+.14,ZB-.14,ZF+.14;TOP=Y[5];FIN=.16;PH=.42   # walls; the parapet
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;hd=TOP+2.35+.22
    for w,a,b,at in((0,XA,XB,ZA),(1,ZA,ZW,XA),(3,ZA,ZW,XB)):W(w,3,a,b,GY,-.02,at)
    W(0,0,XA,XB,-.02,TOP+PH,ZA);W(1,0,ZA,ZW,3.0,TOP+PH,XA);W(3,0,ZA,ZW,3.0,TOP+PH,XB)
    W(1,0,ZA,3.34,-.02,3.0,XA);W(3,0,ZA,2.04,-.02,3.0,XB);W(2,1,XA,CX+.0,-.02,3.0,3.34);W(2,1,CX,XB,-.02,3.0,2.04);W(3,1,2.04,3.34,-.02,3.0,CX+.0)
    W(2,1,XA,XB,3.0,TOP-.10,ZW)
    # the little house at the head of the stair, and the box over the lift
    W(1,0,ZA,.02,TOP+PH,hd,XA);W(0,0,XA,CX+.0,TOP+PH,hd,ZA);W(3,0,ZA,.02,TOP-.02,hd,CX+.0);W(2,0,XA,CX+.0,TOP-.02,hd,.02)
    PL.append((EXT,22,(XA-.10,hd+.01,ZA-.10),(1,0,0),(0,0,1),CX-XA+.20,.02-ZA+.55,(0,1,0),COL[2],[]))
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;FR='steel'
    for w,a,b,lo,hi,at in wins:
        W_=b-a;H_=hi-lo;c=(a+b)/2;m=(lo+hi)/2;glass.append((w,a,b,lo,hi,at-(.09 if w>1 else -.09)));o=-.07
        for q in(a+.02,b-.02):bar(w,q,m,at,o,.04,H_,.06,FR)
        for y in(lo+.02,hi-.02):bar(w,c,y,at,o,W_,.04,.06,FR)
        n=max(1,round(W_/1.0))
        for i in range(1,n):bar(w,a+W_*i/n,m,at,o,.035,H_-.05,.055,FR)
        if w!=2:bar(w,c,lo-.02,at,.02,W_+.10,.035,.10,FR);bar(w,c,hi+.05,at,.05,W_+.24,.05,.16,'concr')
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.02,at,-.07,b-a+.02,.04,.17,FR)
        for u in(a-.03,b+.03):bar(w,u,(lo+hi)/2,at,.008,.06,hi-lo,.03,FR)
        bar(w,c,hi+.03,at,.008,b-a+.12,.06,.03,FR)
    # joints of the formwork in the bare concrete, and the round marks the ties left
    bk='black'
    for w,at,a,b,z0 in((1,XA,ZA,ZW,3.3),(3,XB,ZA,ZW,2.0),(0,ZA,XA,XB,9)):
        N=max(1,round((b-a)/1.80));U_=[a+(b-a)*i/N for i in range(N+1)];hole=lambda u,y:any(ww==w and p-.12<u<q+.12 and l-.12<y<h+.16 for ww,p,q,l,h,_ in wins)
        for y0 in Y[1:]:bar(w,(a+b)/2,y0-.12,at,.004,b-a,.012,.012,'concr#5f5f5d')
        for k in range(5):
            ya,yb=Y[k]+.02,Y[k+1]-.16
            for i in range(1,N):
                u=U_[i]
                if k==0 and u>z0 or hole(u,(ya+yb)/2):continue
                bar(w,u,(ya+yb)/2,at,.003,.010,yb-ya,.010,'concr#5f5f5d')
            for i in range(N):
                for f in(.25,.75):
                    for y in(ya+.45,ya+1.35,ya+2.25):
                        u=U_[i]+(U_[i+1]-U_[i])*f
                        if not hole(u,y) and not(k==0 and u>z0):bar(w,u,y,at,.004,.034,.034,.008,'concr#6b6b69')
    # frame round the balconies: two fins and a slab for each floor
    ZE=ZO+.16
    for x in(XL-.06,XR+.06):B(FIN,TOP+PH-2.86+.0,ZE-ZW+.02,(x,(TOP+PH+2.86)/2,(ZE+ZW)/2),'concr')
    for k in(1,2,3,4):B(XR-XL-.04,.20,ZE-ZW+.04,(0,Y[k]-.125,(ZE+ZW)/2),'concr');B(XR-XL-.06,.02,ZO-ZW+.02,(0,Y[k]-.014,(ZO+ZW)/2),'slate' if 0 else 'concr#8d8c88')
    B(XR-XL-.04,.26,ZE-ZW+.04,(0,TOP-.15,(ZE+ZW)/2),'concr')
    for x,z in((XR+.02,ZE-.20),(CX+.0,ZE-.20)):B(.30 if x>0 else .16,3.0-GY-.12,.30,(x if x<0 else x-.05,(2.88+GY)/2,z),'concr')
    B(.16,2.9,ZE-3.36,(XL-.06,1.44,(ZE+3.36)/2),'concr')
    # ceiling of warm boards over porch and parking
    n=58;[B(.135,.02,ZE-2.10 if x>CX else ZE-3.38,(x,2.862,(ZE+(2.10 if x>CX else 3.38))/2),'cedar') for x in np.arange(XL+.08,XR,.142)]
    # balcony fronts: louvers and glass change sides from floor to floor
    for k in(1,2,3,4):
        y=Y[k];lv=(XL+.04,-.05) if k%2 else (.05,XR-.04);gl=(.05,XR-.04) if k%2 else (XL+.04,-.05)
        n=int((lv[1]-lv[0])/.115)
        for i in range(n+1):B(.026,Y[k+1]-y-.24,.085,(lv[0]+(lv[1]-lv[0])*i/n,(y+Y[k+1]-.24)/2,ZE-.07),'white',ry=.45)
        c=(gl[0]+gl[1])/2;L=gl[1]-gl[0]
        B(L,.045,.055,(c,y+1.155,ZE-.08),'steel');B(L,.03,.03,(c,y+.07,ZE-.08),'steel')
        for i in range(5):B(.035,1.10,.035,(gl[0]+.02+(L-.04)*i/4,y+.58,ZE-.08),'steel')
        n=int(L/.105)
        for i in range(1,n):B(.012,1.06,.012,(gl[0]+L*i/n,y+.60,ZE-.08),'steel')
        lx=(lv[0]+lv[1])/2;B(lv[1]-lv[0],.045,.05,(lx,y+1.155,ZE-.14),'steel')
        B(.60,.012,.60,((3.3 if k%2 else -3.3),y+.004,ZO-.42),'steel')   # the lid of the escape ladder
    B(.03,1.90,ZO-ZW-.06,(-.67,Y[2]+1.0,(ZO+ZW)/2),'white');[B(.045,2.0,.04,(-.67,Y[2]+1.0,z),'steel') for z in(ZW+.03,ZO-.04)]   # a thin board between neighbors
    # roof: parapet, its cap, a rail to 1.10 and a bit
    for w,a,b,at in((0,CX,XB,ZA),(1,.02,ZE,XL-.0),(3,ZA,ZE,XB),(2,XA,XB,ZE)):
        al=w in(0,2);L=b-a;c=(a+b)/2;q=-1 if w in(0,1) else 1;p=at-q*.09
        s=lambda l,h,t_:(l,h,t_) if al else (t_,h,l)
        P=lambda u,y:(u,y,p) if al else (p,y,u)
        B(*s(L-.01,PH+.03,.17),P(c,TOP+PH/2-.02),'concr');B(*s(L+.02,.035,.22),P(c,TOP+PH+.015),'steel')
        B(*s(L-.05,.045,.05),P(c,TOP+1.18),'steel');B(*s(L-.05,.03,.03),P(c,TOP+PH+.10),'steel');k=int(L/.11);[B(.012,1.18-PH-.10,.012,P(a+.03+(L-.06)*i/k,TOP+(1.18+PH+.10)/2),'steel') for i in range(k+1)]
        m=max(2,round(L/1.3));[B(.04,1.18-PH,.04,P(a+.06+(L-.12)*i/m,TOP+(1.18+PH)/2),'steel') for i in range(m+1)]
    hd=TOP+2.57;[B(*s,c,'concr') for s,c in(((CX-XA+.24,.12,.02-ZA+.70),((XA+CX)/2,hd-.045,(ZA+.02)/2+.24)),)]
    B(E1-E0+.24,1.05,2.06,(LX+.02,TOP+.50,LZ-.02),'concr');B(E1-E0+.30,.05,2.12,(LX+.02,TOP+1.04,LZ-.02),'steel')
    B(XB-XA-.02,.03,ZE-1.95,(0,-.030,(ZE+1.95)/2),'concr')   # one slab under porch and parking place
    B(XB-CX-.04,.03,.06-ZA,((CX+XB)/2+.01,TOP-.030,(ZA+.04)/2),'concr')   # the slab under the boards of the back half
    B(XB-E0-.04,.012,.17,((E0+XB)/2-.02,TOP+.002,-.01),'steel')   # a drain between the two halves of the roof
    # panels that make electricity, on the roof of the stair house
    for i in range(3):B(2.1,.03,1.05,((XA+CX)/2,hd+.16,ZA+.85+1.12*i),'black',rx=.10);[B(.03,.16,.03,(x,hd+.08,ZA+.85+1.12*i),'steel') for x in(XA+.5,CX-.4)]
    # a light over the door, a canopy lip, pipes at the back
    [B(.10,.012,.10,(x,2.846,z),'lampg') for x,z in((-2.75,4.6),(.2,4.3),(2.6,4.3))]
    for x in(CX+.35,XR-.25):t.lathe([(.055,0),(.055,TOP-.2),(0,TOP-.2),(0,0)],(x,0,ZA-.09),12,'steel');[B(.15,.03,.12,(x,y,ZA-.05),'steel') for y in(1.2,4.2,7.2,10.2,13.2)]
    for k in(1,2,3,4):
        for z in(-1.95,3.9):bar(3,z,Y[k]+2.30,XB,.05,.17,.17,.10,'steel')   # hoods over the air ducts
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    I={q[0]:i for i,q in enumerate(RMS)}   # where shoes stay behind: a strip of tile inside every front door, with an oak edge to step over
    for n in(2,3,4,5):
        i=I[f'g{n}'];y=Y0[i];vic.bx(g(i,'concr#77736c'),'concr#77736c',1.0,.012,1.17,(E0+.5,y+.006,ZM-.585));vic.bx(g(i,'oak'),'oak',.05,.026,1.17,(E0+1.0,y+.013,ZM-.585));vic.bx(g(i,'oak'),'oak',1.05,.026,.05,(E0+.525,y+.013,ZM-1.19))
    i=I['sk3'];y=Y0[i];vic.bx(g(i,'concr#77736c'),'concr#77736c',1.05,.012,.62,(-2.79,y+.006,ZM+.43));vic.bx(g(i,'oak'),'oak',1.05,.026,.05,(-2.79,y+.013,ZM+.76))
PV={"ext.0":(.72,.71,.69),"ext.1":(.24,.25,.26),"ext.2":(.45,.46,.47),"ext.3":(.60,.59,.57)}
REG=dict(n='Tokyo apartment building',model='Tokyo apartment building',style='Contemporary Japanese',look=0,after='kyoto',heat='AC',tp="[('bt_porc','#e8e8e4')]",ent=['porch',-2.75,5.4,0],
 note='A strip of tile lies inside every front door. That is where shoes come off, before the wooden floor begins.',
 hs=dict(sky='sky2',yr=2024,sz='Large',d='Five floors on a plot hardly wider than a truck is long: one home to a floor, a tiny one-room home, a room of straw mats, a bicycle room, deep bathtubs, and a roof garden for everybody.'),
 lot="""n='Tokyo apartment building',D=15.6,gy=.15,dx=1.35,px=-2.75,front=(-2.75,6.5),drive=(6.5,1.55),ground='lawn',yard='tokyo',lab=17.6,letter='mblack',
  body=[(-4.14,-1.36,-6.64,3.34),(-1.5,4.14,-6.64,2.04)],flat=[(-4.0,-1.5,3.2,6.3),(-1.5,4.0,2.0,6.3)],step=[],low=[],wstep=[],path=[(1.5,6.4)],back=[(-5.4,5.2),(-5.4,-7.4),(2.0,-7.4)],edge=[(-4.2,-1.4,-6.7,6.5),(-1.5,4.2,-6.7,6.5)],
  lamps=[(-2.75,4.6,2.7,.7),(1.4,4.3,2.7,.6)],park=[('car_micro',1.35,4.25,'#7fa6a0',0,.0)]""",
 yard="")
