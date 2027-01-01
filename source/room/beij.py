"""An old courtyard house of Beijing: single-story ranges round two courts, a gate at the southeast corner, a brick screen facing whoever comes in, a small gate with hanging carved posts, and the main hall at the north end looking south over the inner court. Grey brick, grey tiles, lattice windows, deep green posts. Our own design."""
import numpy as np,make as K,vic
from math import pi
from ext import *
from dome import strut
from hanok import sheet
G,HH_=0,2.6;GY=-.45;LC=-.38;LG=-.20;LW=-.10;WOOD='oak#5b3a2c';GRN='gloss#2f4f41';RED='gloss#7c2a24';RF='oak#6e5140';TIL='limest#565b60';TIL2='limest#666b70';MOR='limest#b9b6ad';GRA='limest#b3aca0';PAP='paint#ece5d6';BLU='gloss#35586f';GLD='gloss#b98a45';BRK='limest#8d908d';BLOCKS=True
TIM=(.45,.30,.20);STO=(.60,.58,.54);WHT=(.80,.79,.75);BRI=(.50,.49,.46)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=HH_:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
ZN,ZR,ZV=-12.0,-7.2,-5.76;WO,WI=7.2,3.9;S0,S1=6.6,11.0;VS=.5;ZM=(ZN+ZR)/2;PA=2.9+VS*(ZR-ZN)/2
ROOMS=[R('gate','Gate',4.42,WO,S0,S1,STO,0,LG,2.95),R('hall','Main hall',-2.3,2.3,ZN,ZR,STO,pi,G,PA),R('main','Main bedroom',-5.35,-2.42,ZN,ZR,TIM,.4,G,2.75),R('bathm','Bathroom by the main bedroom',-WO,-5.47,ZN,ZR,WHT,.3,G,2.4),R('study','Study',2.42,5.35,ZN,ZR,TIM,-.4,G,2.75),R('books','Reading nook',5.47,WO,ZN,ZR,TIM,-.3,G,2.4),
 R('two','Bedroom with the warm platform',-WO,-WI,-5.6,-1.2,STO,-.8,LW,2.5),R('play','Playroom and small bedroom',-WO,-WI,-1.08,2.96,TIM,-.8,LW,2.5),R('dining','Dining room',WI,WO,-5.6,-1.2,STO,.8,LW,2.5),R('kitchen','Kitchen',WI,WO,-1.08,2.96,STO,.8,LW,2.5),
 R('bathg','Guest bathroom',-WO,-5.3,S0,S1,WHT,pi,LW,2.5),R('laun','Laundry and water heater',-5.18,-3.2,S0,S1,WHT,pi,LW,2.5),R('guest','Guest bedroom',-3.08,-.1,S0,S1,TIM,2.7,LW,2.55),R('music','Music and games room',.02,4.3,S0,S1,TIM,-2.7,LW,2.55),
 R('stoop','Step at the gate',4.2,7.3,11.16,12.3,STO,0,-.40,2.6),R('ver','Veranda',-WO,WO,-7.055,ZV,STO,pi,-.02,2.4),R('court','Inner court',-3.74,3.74,-5.6,2.98,BRI,pi,LC,2.7),R('outer','Outer court',-WO,WO,3.12,6.45,BRI,pi,LC,2.7)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['stoop'];D_=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);W_=lambda r,w,c,b,lo,hi:(IX[r],w,c-b/2,c+b/2,lo,hi,1)
DOORS=[D_('gate','stoop',5.06,6.56,2.35),D_('gate','outer',4.86,6.76,2.45),D_('hall','ver',-1.26,1.26,2.32),D_('hall','main',-10.35,-8.85,2.2),D_('hall','study',-10.55,-8.65,2.25),D_('main','bathm',-9.0,-8.16,2.05),D_('study','books',-10.3,-8.9,2.1),
 D_('two','court',-2.35,-1.45,2.12),D_('play','court',-.82,.08,2.12),D_('dining','court',-2.35,-1.45,2.12),D_('kitchen','court',-.82,.08,2.12),D_('dining','kitchen',4.25,5.15,2.1),
 D_('bathg','outer',-6.35,-5.53,2.05),D_('laun','outer',-4.62,-3.78,2.05),D_('guest','outer',-2.86,-1.96,2.12),D_('music','outer',.36,1.86,2.15)]
WIN=[W_('hall',2,-1.80,.72,.72,2.30),W_('hall',2,1.80,.72,.72,2.30),W_('main',2,-3.88,2.30,.72,2.30),W_('study',2,3.88,2.30,.72,2.30),W_('books',2,6.33,1.10,.78,2.10),W_('bathm',2,-6.33,.80,1.40,2.05),
 W_('two',3,-4.05,2.50,.72,2.12),W_('play',3,1.50,2.30,.72,2.12),W_('dining',1,-4.05,2.50,.72,2.12),W_('kitchen',1,1.50,2.30,1.06,2.12),
 W_('guest',0,-.98,1.40,.74,2.12),W_('music',0,3.06,1.90,.74,2.12),W_('bathg',2,-6.25,.50,1.60,2.05),W_('laun',2,-4.19,.50,1.60,2.05),W_('guest',2,-1.59,.90,1.45,2.05),W_('music',2,1.10,.90,1.45,2.05),W_('music',2,3.22,.90,1.45,2.05)]
PLAN=dict(H=HH_,tx=.085,u0=.73,hdri='je_gray_park',style='beij',rail=WOOD,midrail=False,ground=1,gy=GY,lot=[0,0,10,15],path=[0,0,10],foot=[0,-.5,7.4,12],clip=99.,noclip=(IX['hall'],),rooms=ROOMS,win=WIN,doors=DOORS,out={i:(5,) for i in range(EXT,len(ROOMS))},bare=[],sky=[],stairs=[],
 way=[(IX['ver'],IX['court'],-3.6,3.6,2.4),(IX['court'],IX['outer'],-.80,.80,2.2)],vault={IX['hall']:dict(p=[(0.,VS,2.9-VS*ZN),(0.,-VS,2.9+VS*ZR)])})
X,XW,XM,ZB,ZF,ZC=7.34,3.76,5.41,-12.14,11.14,6.46;ZI,ZP=-7.06,-5.84   # faces: outer, wings to the court, ends of the tall main roof, back, street, south range to the court; front of the main hall, posts of its veranda
# ---- every range has its own straight roof: (axis of the ridge, from, to, place of the ridge, [(side, width of the slope, height of the eave)], height of the ridge)
f_=lambda t:.74*t+.26*t*t
ROOF=dict(main=(0,-XM-.05,XM+.05,-9.6,((-1,3.06,3.14),(1,4.30,2.74)),4.78),earl=(0,-X-.05,-XM+.02,-9.6,((-1,2.98,2.78),(1,4.16,2.56)),3.98),earr=(0,XM-.02,X+.05,-9.6,((-1,2.98,2.78),(1,4.16,2.56)),3.98),
 west=(1,-5.62,3.14,-5.55,((-1,2.24,2.78),(1,2.50,2.60)),4.02),east=(1,-5.62,3.14,5.55,((1,2.24,2.78),(-1,2.50,2.60)),4.02),south=(0,-X-.05,4.38,8.8,((-1,2.95,2.60),(1,2.86,2.90)),4.28),gate=(0,4.34,X+.05,8.8,((-1,2.95,3.16),(1,3.02,3.22)),4.86),inner=(0,-1.72,1.72,3.09,((-1,.92,2.84),(1,.92,2.84)),3.52))
def hgt(k,q):   # the top of roof k at the place q across it
    ax,a,b,c,sl,yr=ROOF[k];s=1 if q>=c else -1;hw,ye=next((w,y) for e,w,y in sl if e==s);return ye+(yr-ye)*f_(max(0.,min(1.,(hw-abs(q-c))/hw)))
def crest(m,P,lay,caps=(1,1)):
    P=np.asarray(P,float);t=np.gradient(P,axis=0);t[:,1]=0;t/=np.linalg.norm(t,axis=1,keepdims=True);s=np.stack([-t[:,2],0*t[:,0],t[:,0]],1);up=np.array([0,1.,0])
    for w,a,b,mat in lay:
        q=lambda e,y:P+s*e*w/2+up*y
        for e in(1,-1):sheet(m(EXT,mat),mat,np.stack([q(e,a),q(e,b)]),tuple(s[len(s)//2]*e))
        sheet(m(EXT,mat),mat,np.stack([q(1,b),q(0,b+.02),q(-1,b)]))
        for j,e in((0,-1),(-1,1)):
            if caps[0 if j==0 else 1]:sheet(m(EXT,mat),mat,np.stack([[q(1,a)[j],q(1,b)[j]],[q(-1,a)[j],q(-1,b)[j]]]),tuple(t[j]*e))
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    def gab(w,k,at,y0):   # the end wall up into the roof
        ax,a,b,c,sl,yr=ROOF[k];lo,hi={'main':(ZB,ZP+.1),'earl':(ZB,ZP+.1),'earr':(ZB,ZP+.1),'west':(-X,-XW),'east':(XW,X),'south':(ZC,ZF),'gate':(ZC,ZF)}[k];u=np.linspace(lo,hi,21);h=np.array([hgt(k,x)-.06 for x in u]);y1=float(h.max())+.01
        W(w,0,lo,hi,y0,y1,at,[(0,y1-y0),(hi-lo,y1-y0)]+[(float(p-lo),float(y1-v)) for p,v in zip(u[::-1],h[::-1])])
    for w,at in((1,-X),(3,X)):
        for a,b,y in((ZB,ZI,2.5),(-5.74,3.10,2.5),(3.10,ZC,1.95),(ZC,ZF,2.5)):W(w,3,a,b,GY,.0,at);W(w,0,a,b,.0,y,at)
        W(w,3,ZI,-5.74,GY,.0,at);W(w,0,ZI,-5.74,.0,2.3,at)
    gab(1,'earl',-X,2.5);gab(3,'earr',X,2.5);gab(1,'south',-X,2.5);gab(3,'gate',X,2.5);gab(1,'main',-XM,2.5);gab(3,'main',XM,2.5);gab(1,'gate',4.36,2.5)
    for w,at in((3,-7.2),(1,7.2)):   # the inner faces where a court or the veranda ends at the boundary wall
        W(w,3,3.10,ZC,GY,.0,at);W(w,0,3.10,ZC,.0,1.95,at);W(w,0,ZI,-5.74,-.06,2.5,at)
    W(0,0,-X,-XW,GY,2.4,-5.74);W(0,0,XW,X,GY,2.4,-5.74)
    gab(2,'west',3.10,2.5);gab(2,'east',3.10,2.5);gab(0,'west',-5.58,2.4);gab(0,'east',-5.58,2.4)
    W(0,3,-X,X,GY,.0,ZB);W(0,0,-XM,XM,.0,3.2,ZB);yb=float(hgt('earl',ZB))-.06;W(0,0,-X,-XM,.0,yb,ZB);W(0,0,XM,X,.0,yb,ZB);W(2,1,-XM,XM,-.02,3.0,ZI);W(2,0,-X,-XM,-.02,2.6,ZI);W(2,0,XM,X,-.02,2.6,ZI)
    W(3,3,-5.74,3.10,GY,-.06,-XW);W(3,1,-5.74,3.10,-.06,2.72,-XW);W(1,3,-5.74,3.10,GY,-.06,XW);W(1,1,-5.74,3.10,-.06,2.72,XW)
    W(2,3,-X,-XW,GY,.0,3.10);W(2,0,-X,-XW,.0,2.5,3.10);W(2,3,XW,X,GY,.0,3.10);W(2,0,XW,X,.0,2.5,3.10)
    W(0,3,-X,X,GY,-.06,ZC);W(0,1,-X,4.36,-.06,2.8,ZC);W(0,0,4.36,X,-.06,3.3,ZC);W(2,3,-X,X,GY,.0,ZF);W(2,0,-X,4.36,.0,2.96,ZF);W(2,0,4.36,X,.0,3.34,ZF)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar
    # ---- roofs: flat tiles below, rows of round tiles, end discs at the eaves, a stacked ridge, a border of tiles along the gables
    V=[];NN=[];FF=[];n0=0;rr=.052;pr=[(-rr,.004),(-rr*.62,rr*.72),(rr*.62,rr*.72),(rr,.004)];pn=[(-.95,.3),(-.45,.9),(.45,.9),(.95,.3)]
    for k,(ax,a,b,c,sl,yr) in ROOF.items():
        al=np.array((1.,0,0) if ax==0 else (0,0,1.));cr=np.array((0,0,1.) if ax==0 else (1.,0,0))
        for sg,hw,ye in sl:
            at_=lambda u,d,o=0.:np.multiply.outer(np.asarray(u,float),al)+np.multiply.outer(c+sg*(hw-np.asarray(d,float)),cr)+np.multiply.outer(ye+(yr-ye)*f_(np.asarray(d,float)/hw)+o,np.array((0,1.,0)))
            full=lambda U,d,o=0.:at_(U,np.full(len(U),d),o);D=np.linspace(0,hw,8 if hw>1.5 else 5);N_=max(2,round((b-a)/.25));st=(b-a)/N_;us=a+st*np.arange(N_+1)
            sheet(g(EXT,TIL),TIL,np.stack([full(us,d) for d in D]))
            for i in range(N_):
                u=a+st*(i+.5);q0=at_(np.full(len(D),u),D);P=np.stack([q0+al*o+np.array((0,h,0)) for o,h in pr],1);NV=np.broadcast_to(np.stack([al*x+np.array((0,y,0)) for x,y in pn]),P.shape);m_=len(D)
                j=np.arange(m_*4).reshape(m_,4)+n0;p,q,r,s=j[:-1,:-1].ravel(),j[:-1,1:].ravel(),j[1:,1:].ravel(),j[1:,:-1].ravel();f=np.concatenate([np.c_[p,q,r],np.c_[p,r,s]]);e=P.reshape(-1,3);z=f[0]-n0
                if np.cross(e[z[1]]-e[z[0]],e[z[2]]-e[z[0]])@NV.reshape(-1,3)[z[0]]<0:f=f[:,::-1]
                V.append(e);NN.append(NV.reshape(-1,3));FF.append(f);n0+=len(e);o=cr*sg;th=np.arange(8)*pi/4+pi/8;cc=q0[0]+o*.012+np.array((0,.004,0));q=cc+np.cos(th)[:,None]*.058*al+np.sin(th)[:,None]*np.array((0,.058,0));f=np.array([(0,i_,i_+1) for i_ in range(1,7)])
                if np.cross(q[1]-q[0],q[2]-q[0])@o<0:f=f[:,::-1]
                g(EXT,TIL2).add(TIL2,q,f,np.zeros((8,2)),N=np.tile(o,(8,1)))
            # under the eave: rafters in two rows, pale boards between, a painted edge
            e=.13;dp=.8 if k=='inner' else 1.80 if k=='main' and sg>0 else 1.66 if k[:3]=='ear' and sg>0 else .95;U=np.linspace(a+.02,b-.02,max(3,int((b-a)/.8)));OW=tuple(cr*sg)
            sheet(g(EXT,PAP),PAP,np.stack([full(U,.03,-e),full(U,dp*.5,-e),full(U,dp,-e)]),(0,-1,0));sheet(g(EXT,GRN),GRN,np.stack([full(U,0,0),full(U,0,-e)]),OW);sheet(g(EXT,GRN),GRN,np.stack([full(U,0,-e),full(U,.035,-e)]),(0,-1,0))
            M_=round((b-a)/.30)
            for i in range(M_):u=a+(b-a)*(i+.5)/M_;Q=at_(np.array([u,u]),np.array([.06,dp]),-e-.03);strut(g(EXT,RF),RF,Q[0],Q[1],np.array((0,1.,0)),.06,.06)
            for u,s_ in((a,-1),(b,1)):   # the border along the gable, and the brick edge below it
                Q=at_(np.full(len(D),u),D);w_=.17
                sheet(g(EXT,TIL2),TIL2,np.stack([Q+np.array((0,.055,0))-al*s_*w_,Q+np.array((0,.085,0))-al*s_*w_/2,Q+np.array((0,.055,0))]));sheet(g(EXT,TIL),TIL,np.stack([Q+np.array((0,.055,0)),Q+np.array((0,-.16,0))]),tuple(al*s_));sheet(g(EXT,TIL),TIL,np.stack([Q+np.array((0,-.16,0)),Q+np.array((0,-.16,0))-al*s_*.10]),(0,-1,0))
        L=np.linspace(a,b,9);P=np.multiply.outer(L,al)+np.multiply.outer(np.full(9,c),cr)+np.array((0,yr,0));big=k in('main','gate','south');LAY=[(.24,-.05,.08,TIL2),(.17,.08,.11,MOR),(.21,.11,.18 if big else .15,TIL)]+([(.17,.18,.205,MOR),(.24,.205,.27,TIL2)] if big else []);crest(g,P,LAY)
        if big or k=='inner':   # each end of the ridge turns up a little
            for e in(-1,1):
                u=a if e<0 else b;s=np.linspace(0,1,5);P=np.multiply.outer(u-e*(.42-.5*s),al)+np.multiply.outer(np.full(5,c),cr)+np.multiply.outer(yr+(.20 if big else .10)+.24*s**2,np.array((0,1.,0)));crest(g,P,[(.15,-.06,.05,TIL2)])
    V=np.concatenate(V);NN=np.concatenate(NN);NN=NN/np.linalg.norm(NN,axis=1,keepdims=True);g(EXT,TIL2).add(TIL2,V,np.concatenate(FF),np.c_[V[:,0],V[:,2]],N=NN)
    # ---- timber fronts: round-looking posts on stone feet, painted beams
    def post(w,u,at,y0,y1=2.66,p=.17):bar(w,u,(y0+y1)/2,at,.012,p,y1-y0,.08,GRN);bar(w,u,y0+.05,at,.030,p+.10,.10,.10,GRA)
    def beam(w,a,b,at,y,h=.16,o=.014,mt=GRN):bar(w,(a+b)/2,y,at,o,b-a,h,.075,mt)
    col=lambda x,z,y0,y1,r=.095:(K.tube(g(EXT,GRN),GRN,np.array([(x,y0+.10,z),(x,(y0+y1)/2,z),(x,y1,z)]),r,12),B(.34,.10,.34,(x,y0+.05,z),GRA))
    for x in(-5.30,-2.36,2.36,5.30):post(2,x,ZI,-.02,2.95);col(x,ZP,-.02,2.62)
    for a,b in((-5.30,-2.36),(-2.36,2.36),(2.36,5.30)):
        c=(a+b)/2;B(b-a,.20,.10,(c,2.60,ZP),BLU);B(b-a,.05,.115,(c,2.485,ZP),GRN);B(b-a,.05,.115,(c,2.715,ZP),GRN);B(min(1.2,(b-a)*.4),.13,.112,(c,2.60,ZP),GLD);B(min(1.1,(b-a)*.37),.10,.118,(c,2.60,ZP),RED)
        for e,u in((1,a+.10),(-1,b-.10)):   # a pierced bracket in each corner below the beam
            for w_,h_ in((.44,.05),(.31,.05),(.18,.05)):y=2.44-(.44-w_)/.13*.055;B(w_,h_,.045,(u+e*w_/2,y,ZP),GRN)
    for q in(-1,1):   # the lower roofs over the ends of the veranda
        x0,x1=sorted((q*XM,q*X));col(q*(X-.12),ZP,-.02,2.44,.085);B(x1-x0,.16,.10,((x0+x1)/2,2.42,ZP),GRN)
    beam(2,-5.38,5.38,ZI,2.86,.18);beam(2,-5.38,5.38,ZI,2.42,.08)
    for w,at in((3,-XW),(1,XW)):
        for u in(-5.66,-2.74,.14 if 0 else .42,3.02):post(w,u,at,LW,2.62)
        beam(w,-5.74,3.10,at,2.60,.18);beam(w,-5.74,3.10,at,2.26,.07)
    for u in(-X+.09,-5.24,-3.14,-.04,4.28):post(0,u,ZC,LW,2.66)
    beam(0,-X,4.36,ZC,2.66,.18);beam(0,-X,4.36,ZC,2.26,.07)
    # ---- the gate to the lane: brick piers, a deep painted frame, four short pegs over the leaves, two drum stones and two steps
    for x in(4.58,7.12):bar(2,x,1.55,ZF,.05,.42,3.1,.20,BRK);bar(2,x,2.98,ZF,.085,.50,.10,.20,BRK);bar(2,x,3.09,ZF,.115,.56,.09,.20,BRK)
    bar(2,5.81,2.62,ZF,.02,2.1,.46,.10,GRN);bar(2,5.81,2.62,ZF,.035,1.5,.30,.10,RED)
    for u in(5.20,5.60,6.02,6.42):bar(2,u,2.62,ZF,.15,.13,.13,.14,GLD);bar(2,u,2.62,ZF,.16,.085,.085,.14,GRN)
    for x in(4.90,6.72):
        B(.24,.30,.52,(x,LG+.10,ZF+.20),GRA);K.tube(g(EXT,GRA),GRA,np.array([(x-.10,LG+.45,ZF+.24),(x,LG+.45,ZF+.24),(x+.10,LG+.45,ZF+.24)]),.215,20)
    for w_,h,z in((2.6,.24,ZF+.27),):B(w_,h,.56,(5.81,GY+h/2-.01,z),GRA)
    # ---- the brick screen on the end wall of the east wing, straight across from the gate
    cx=5.81;z=3.10;BB=lambda w_,h,d_,x,y,mt,o=0.:B(w_,h,d_,(x,y,z+d_/2+o),mt)
    BB(2.34,.34,.20,cx,LC+.17,BRK);BB(2.44,.07,.25,cx,LC+.375,GRA)
    for q in(-1,1):BB(.26,1.52,.15,cx+q*1.02,LC+1.17,BRK)
    BB(1.80,.12,.13,cx,LC+.47,BRK);BB(1.80,.12,.13,cx,LC+1.87,BRK);BB(1.78,1.28,.05,cx,LC+1.17,'limest#a8a59c')
    for i in range(-3,4):   # square tiles laid on their corners
        for j in range(-2,3):
            for e in(0,1):
                x,y=i*.26+e*.13,j*.26+e*.13
                if abs(x)<.79 and abs(y)<.53:vic.bx(g(EXT,'limest#8f8d86'),'limest#8f8d86',.166,.166,.03,(cx+x,LC+1.17+y,z+.060),0,0,pi/4)
    K.tube(g(EXT,'limest#9c998f'),'limest#9c998f',np.array([(cx,LC+1.17,z+.05),(cx,LC+1.17,z+.085),(cx,LC+1.17,z+.11)]),.27,24)
    for i in range(8):th=i*pi/4;K.tube(g(EXT,GRA),GRA,np.array([(cx+.15*np.cos(th),LC+1.17+.15*np.sin(th),z+.10),(cx+.15*np.cos(th),LC+1.17+.15*np.sin(th),z+.135)]),.062,10)
    K.tube(g(EXT,GRA),GRA,np.array([(cx,LC+1.17,z+.10),(cx,LC+1.17,z+.145)]),.07,12)
    for w_,d_,y in((2.42,.22,1.98),(2.52,.28,2.05),(2.66,.36,2.13)):BB(w_,.075,d_,cx,LC+y,BRK if y<2.1 else TIL)
    strut(g(EXT,TIL),TIL,np.array((cx,LC+2.155,z+.37)),np.array((cx,LC+2.365,z+.01)),np.array((0,1.,0)),2.56,.05)
    for i in range(11):x=cx-1.2+i*.24;strut(g(EXT,TIL2),TIL2,np.array((x,LC+2.19,z+.37)),np.array((x,LC+2.40,z+.03)),np.array((0,1.,0)),.10,.07)
    BB(2.62,.05,.10,cx,LC+2.42,TIL2)
    # ---- the wall between the courts, and the inner gate under its own small roof, with two carved posts that hang free
    for q in(-1,1):
        a,b=sorted((q*1.16,q*(XW-.02)));c=(a+b)/2;B(b-a,2.12,.17,(c,GY+1.06+.04,3.09),BRK);B(b-a,.42,.23,(c,GY+.21,3.09),GRA);B(b-a,.09,.34,(c,1.755,3.09),TIL);B(b-a,.07,.22,(c,1.835,3.09),TIL2);B(b-a,.06,.12,(c,1.90,3.09),TIL)
        y=1.0
        for h_,w_ in((.62,.62),):   # a small window with a tile pattern, only a relief
            for s_ in(-1,1):
                B(w_,h_,.03,(c,y,3.09+s_*.095),'limest#e0dacb')
                for v in(-1,1):B(w_+.08,.05,.05,(c,y+v*h_/2,3.09+s_*.105),GRN);B(.05,h_+.08,.05,(c+v*w_/2,y,3.09+s_*.105),GRN)
                for v in(-.15,0,.15):B(w_,.02,.03,(c,y+v,3.09+s_*.115),GRN);B(.02,h_,.03,(c+v,y,3.09+s_*.115),GRN)
        col(q*1.02,3.09,LC,2.62,.085);B(.14,.16,1.64,(q*1.02,2.66,3.09),GRN)
        for s_ in(-1,1):   # the hanging posts
            x,zz=q*1.02,3.09+s_*.66;K.tube(g(EXT,GRN),GRN,np.array([(x,2.66,zz),(x,2.45,zz),(x,2.27,zz)]),.055,10)
            for r,y0,y1,mt in((.085,2.27,2.20,GLD),(.105,2.20,2.10,RED),(.075,2.10,2.03,RED),(.035,2.03,1.985,GLD)):K.tube(g(EXT,mt),mt,np.array([(x,y0,zz),(x,y1,zz)]),r,12)
            for j in range(3):B(.045,.05,.34-.10*j,(x,2.56-.055*j,zz-s_*(.17-.05*j+.05)),GRN)
    for s_ in(-1,1):zz=3.09+s_*.66;B(2.18,.17,.09,(0,2.62,zz),BLU);B(2.18,.04,.10,(0,2.52,zz),GRN);B(.9,.11,.10,(0,2.62,zz),GLD);B(.82,.08,.106,(0,2.62,zz),RED);B(1.94,.05,.05,(0,2.40,zz),GRN);[B(.03,.10,.03,(x,2.455,zz),GRN) for x in np.linspace(-.9,.9,10)]
    B(1.9,.12,.15,(0,2.30,3.09),GRN);[B(.13,2.6,.13,(q*.875,LC+1.32,3.09),RED) for q in(-1,1)]
    for q in(-1,1):   # tiles along the top of the boundary wall beside the outer court
        for w_,h_,y,mt in((.34,.09,1.985,TIL),(.22,.07,2.065,TIL2),(.12,.06,2.13,TIL)):B(w_,h_,ZC-3.10,(q*7.27,y,(ZC+3.10)/2),mt)
    for w_,d_,zz in((1.9,.36,2.66),(1.9,.36,3.52)):B(w_,.16,d_,(0,LC+.065,zz),GRA)
    # ---- windows: a wooden lattice that steps inwards round a clear pane
    for w,a,b,lo,hi,at in wins:
        s=1 if w>1 else -1;glass.append((w,a,b,lo,hi,at-s*.10));st=w==2 and at>10;n=max(1,round((b-a)/.80));c=(a+b)/2;MT=RED if not st else WOOD
        for u in(a-.045,b+.045):bar(w,u,(lo+hi)/2,at,.014,.09,hi-lo+.18,.08,GRN if not st else GRA)
        bar(w,c,hi+.045,at,.016,b-a+.18,.09,.085,GRN if not st else GRA);bar(w,c,lo-.045,at,.030,b-a+.24,.09,.11,GRA)
        for i in range(n):
            p=a+(b-a)*i/n;q=a+(b-a)*(i+1)/n;W=q-p;o=-.052;m=(p+q)/2;H=hi-lo
            for u in(p+.024,q-.024):bar(w,u,(lo+hi)/2,at,o,.048,H,.034,MT)
            for y in(lo+.026,hi-.026):bar(w,m,y,at,o,W,.052,.034,MT)
            if st:[bar(w,p+W*j/5,(lo+hi)/2,at,o,.018,H,.02,MT) for j in(1,2,3,4)];continue
            ix,iy=W*.24,H*.20
            for u in(p+ix,q-ix):bar(w,u,(lo+hi)/2,at,o,.018,H-2*iy,.02,MT)
            for y in(lo+iy,hi-iy):bar(w,m,y,at,o,W-2*ix,.018,.02,MT)
            for u in(p+W/3,q-W/3):
                for y in(lo+iy/2,hi-iy/2):bar(w,u,y,at,o,.016,iy,.018,MT)
            for v in(.33,.67):
                for u in(p+ix/2,q-ix/2):bar(w,u,lo+H*v,at,o,ix,.016,.018,MT)
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;gt=w==2 and at>10
        if w==0 and a>4:continue
        for u in(a-.05,b+.05):bar(w,u,(lo+hi)/2+.03,at,.014,.10,hi-lo+.06,.085,RED if gt else GRN)
        bar(w,c,hi+.055,at,.016,b-a+.20,.11,.09,RED if gt else GRN);bar(w,c,lo-.014,at,-.06,b-a+.02,.03,.17,GRA)
    # ---- stones: the edge of the veranda, steps, a cross of slabs in the inner court
    st=lambda w_,d_,x,z,h,y=LC:B(w_,h,d_,(x,y+h/2-.004,z),GRA)
    B(2*XW-.02,.40,.18,(0,-.03-.20,ZV+.07),GRA);st(2.9,.34,0,ZV+.33,.19);[st(.34,1.1,q*(XW-.19),z,.14) for q in(-1,1) for z in(-1.90,-.37)]
    for x,w_ in((-5.94,1.1),(-4.2,1.1),(-2.41,1.2),(1.11,1.8)):st(w_,.34,x,ZC-.20,.14)
    for z in np.arange(-4.75,2.3,.74):B(1.22,.03,.70,(0,LC+.006,z),GRA)
    for q in(-1,1):
        for x in(1.02,1.74,2.46,3.16):B(.68,.03,1.10,(q*x,LC+.006,-1.13),GRA)
    for x in np.arange(.2,5.9,.74):B(.70,.03,1.0,(x,LC+.006,4.82),GRA)
    for z in(5.72,):B(1.5,.03,.70,(5.81,LC+.006,z),GRA)
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT:continue
        x0,x1,z0,z1=q[2:6];y,h=Y0[r],HH[r];n=q[0];wet=n in('bathm','bathg','laun');hw=2.9 if n=='hall' else h
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),WOOD);x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:vic.bx(m,WOOD,p-x,.10,.016,pt((x+p)/2,.05,.008),ry=ry)
                x=k
            if wet:continue
            vic.bx(m,WOOD,hi-lo,.14,.050,pt((lo+hi)/2,hw-.07,.025),ry=ry)
            for u in(lo+.07,hi-.07):vic.bx(m,WOOD,.14,hw-.14,.036,pt(u,(hw-.14)/2,.018),ry=ry)
        if n=='gate':
            m=g((r,4),GRN)
            for u in(z0+.7,(z0+z1)/2,z1-.7):vic.bx(m,GRN,x1-x0,.16,.13,((x0+x1)/2,y+h-.08,u))
        if n in('two','play','dining','kitchen','guest','music'):   # one beam across, as at every second post
            m=g((r,4),WOOD)
            if n in('guest','music'):vic.bx(m,WOOD,.15,.17,z1-z0,((x0+x1)/2,y+h-.085,(z0+z1)/2))
            else:vic.bx(m,WOOD,x1-x0,.17,.15,((x0+x1)/2,y+h-.085,(z0+z1)/2))
        if n=='hall':   # the open roof: two frames with a long and a short beam, purlins, rafters
            m=g((r,4),WOOD);m2=g((r,4),RF);zc=(z0+z1)/2;top=lambda z:2.9+VS*min(z-z0,z1-z)
            for xb in(x0+.16,x1-.16):
                z=np.linspace(z0,z1,13);K.tube(m,WOOD,np.stack([np.full(13,xb),np.full(13,2.84),z],1),.14,14)
                for e in(-1.2,1.2):vic.bx(m,WOOD,.16,top(zc+e)-.16-2.98,.16,(xb,(2.96+top(zc+e)-.16)/2,zc+e))
                y2=top(zc+1.2)-.14;K.tube(m,WOOD,np.array([(xb,y2,zc-1.35),(xb,y2,zc),(xb,y2,zc+1.35)]),.11,12);vic.bx(m,WOOD,.15,PA-.18-y2,.20,(xb,(y2+PA-.18)/2,zc))
            for z,dy in((zc,.20),(zc-1.2,.16),(zc+1.2,.16)):K.tube(m,WOOD,np.array([(x0,top(z)-dy,z),(0,top(z)-dy,z),(x1,top(z)-dy,z)]),.085,12)
            for x in np.arange(x0+.17,x1-.05,.32):
                for e in(1,-1):K.tube(m2,RF,np.array([(x,2.865,z0 if e>0 else z1),(x,(2.9+PA)/2-.035,(z0 if e>0 else z1)+e*(zc-z0)/2),(x,PA-.035,zc)]),.042,8)
    # the wide opening to the study wears a pierced wooden screen round its top
    for r,w,s,xx in((IX['hall'],3,-1,2.3),(IX['study'],1,1,2.42)):
        m=g((r,w),WOOD);a,b=-10.55,-8.65;h=2.25
        for u in(a-.05,b+.05):vic.bx(m,WOOD,.05,h+.10,.10,(xx+s*.025,h/2+.05,u))
        vic.bx(m,WOOD,.05,.10,b-a+.20,(xx+s*.025,h+.05,(a+b)/2))
    m=g((IX['hall'],3),WOOD);a,b=-10.55,-8.65;h=2.25;xx=2.36
    vic.bx(m,WOOD,.035,.03,b-a,(xx,h-.02,(a+b)/2));vic.bx(m,WOOD,.035,.025,b-a,(xx,h-.24,(a+b)/2))
    for u in np.linspace(a+.02,b-.02,13):vic.bx(m,WOOD,.03,.20,.02,(xx,h-.13,u))
    vic.bx(m,WOOD,.03,.02,b-a,(xx,h-.13,(a+b)/2))
    for e,u in((1,a),(-1,b)):
        for j,l in enumerate((.34,.24,.14)):vic.bx(m,WOOD,.03,.025,l,(xx,h-.30-j*.075,u+e*l/2));vic.bx(m,WOOD,.03,.27-j*.075,.022,(xx,h-.26-(.27-j*.075)/2,u+e*(l if 0 else (.10+.10*j)))) if 0 else vic.bx(m,WOOD,.03,.075,.022,(xx,h-.265-j*.075,u+e*l))
REG=dict(n='Beijing courtyard house',model='Beijing courtyard house',style='Beijing courtyard',look=2,after='hanok',heat='AC',tp="[('bt_wood',None)]",ent=['gate',5.81,9.6,0],
 note='From the lane you see only grey brick and one gate. Turn past the brick screen and the small carved gate, and the house opens to the sky: every room looks into the court.',
 hs=dict(sky='sky2',yr=1890,sz='Large',d='A courtyard house in an old lane of Beijing, China. Low buildings stand on all four sides of the court, and the main hall at the north end faces south to the sun. The gate sits at the southeast corner, a brick screen keeps the view private, and a small gate with carved hanging posts leads from the outer court to the inner one.'),
 lot="""n='Beijing courtyard house',D=20.6,gy=.45,dx=9.9,px=5.81,front=(5.81,13.0),drive=(-1.5,1.4),ground='lawn',yard='beij',lab=13.4,letter='black',
  body=[(-7.36,7.36,-12.16,11.16)],flat=[(4.2,7.36,11.1,12.3)],step=[],low=[],
  path=[(5.81,12.9),(5.81,12.3)],back=[],wstep=[],edge=[(-7.38,7.38,-12.18,11.18)],
  lamps=[(4.56,11.3,1.7,.5),(7.1,11.3,1.7,.5)],park=[('car_esedan',9.9,0.6,'#7d8a90',0,.0)]""",
 yard="('binga',7.9,-9.6,P/2),('binre',7.9,-8.8,P/2),('binco',7.9,-8.0,P/2),('acout',-5.6,-12.7,P),('acout',3.9,-12.7,P)")
