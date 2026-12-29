"""A painted row house in San Francisco, about 1892: slanted bays over three floors, a steep gable full of shaped shingles and a carved sunburst, a tall wooden stoop, everything in several colors. Our own design in the manner of the time; it copies no house."""
import numpy as np,make as K,vic
from math import pi,sin,cos,hypot,atan2
from ext import *
OAK=(.46,.32,.19);DAR=(.34,.22,.13);PIN=(.58,.43,.28);TIL=(.72,.71,.68);STO=(.50,.48,.45);WD=(.52,.46,.40);G=0;EXT=21;BLOCKS=True;WOOD='walnut'
H=3.35;U=3.75;HA=2.95;V=7.05;HB=2.75;GY=-1.90;A,B_=-3.56,3.56;C,D=-7.2,7.2;X=3.70;ZF,ZB=7.34,-7.34;S0=2.50;ZP=8.90
CUT=.62;BX0,BX1=-2.84,.46;BZ0,BZ1=7.36,8.36;BC=(BX0+BX1)/2;YB=V-.30   # the bays
EV=V+1.60;SL=1.20;RY=EV+X*SL;TK=.18
KN=('bay',CUT)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
bw=lambda r,lo,hi:[(r,2,BC-.82,BC-.10,lo,hi,1),(r,2,BC+.10,BC+.82,lo,hi,1),(r,1,7.59,8.17,lo,hi,1),(r,3,7.59,8.17,lo,hi,1)]
PLAN=dict(H=H,tx=.085,u0=.73,hdri='je_gray_park',style='sanfr',midrail=False,rail='walnut',ground=1,gy=GY,lot=[0,0,7,14],path=[2.43,0,14.5],foot=[0,0,3.8,7.4],clip=99.,rooms=[
 R('hall','Front hall',1.30,B_,-3.2,D,OAK,.1),R('parlor','Front parlor',A,1.18,2.40,D,OAK,.4),R('bay','Bay window',BX0,BX1,BZ0,BZ1,OAK,pi-.01),R('lib','Back parlor and library',A,1.18,-1.60,2.28,OAK,.4),R('dining','Dining room',A,-.06,C,-1.72,DAR,pi),R('kitchen','Kitchen',.06,B_,C,-3.32,TIL,pi),R('wc','Guest bathroom',.06,1.18,-3.2,-1.72,TIL,0),
 R('landu','Stair hall, Level 2',1.30,B_,-3.2,3.9,OAK,0,U,HA),R('main','Main bedroom',A,1.18,2.40,D,OAK,.4,U,HA),R('bayu','Bay window, Level 2',BX0,BX1,BZ0,BZ1,OAK,pi-.01,U,HA),R('dress','Dressing room',1.30,B_,4.02,D,OAK,pi,U,HA),R('mbath','Main bathroom',A,-1.30,-1.60,2.28,TIL,.4,U,HA),R('bath','Hall bathroom',-1.18,1.18,-1.60,2.28,TIL,.4,U,HA),R('pass','Back hall',.06,1.18,-3.2,-1.72,OAK,.4,U,HA),R('two','Garden bedroom',A,-.06,C,-1.72,OAK,pi,U,HA),R('three','Back bedroom',.06,B_,C,-3.32,OAK,pi,U,HA),
 R('landv','Stair hall under the roof',1.30,B_,-3.2,3.2,PIN,0,V,HB),R('studio','Artist’s studio',A,B_,3.32,D,PIN,.1,V,HB),R('attb','Bathroom under the roof',A,1.18,.40,3.2,TIL,.4,V,HB),R('play','Movie room',A,1.18,-3.2,.28,PIN,.4,V,HB),R('guest','Guest room under the roof',A,B_,C,-3.32,PIN,pi,V,HB),
 R('porch','Front porch',1.30,3.56,7.34,ZP,WD,.1,G,2.7),R('terr','Garden deck',-3.50,-.24,-9.10,-7.34,WD,pi,G,2.7)],
 win=bw(2,.55,2.85)+bw(9,.50,2.42)+[(0,2,1.93,2.93,2.44,3.06,3),(4,0,-.88,-.26,.80,2.60,1),(5,0,.95,1.75,1.14,2.60,1),(5,0,1.87,2.67,1.14,2.60,1),(10,2,1.88,2.98,.62,2.42,1),
  (14,0,-2.95,-2.10,.60,2.40,1),(14,0,-1.45,-.60,.60,2.40,1),(15,0,.80,1.60,.60,2.40,1),(15,0,2.05,2.85,.60,2.40,1),
  (17,2,-.48,.48,.50,2.30,1),(17,2,-1.42,-.70,.50,1.86,1),(17,2,.70,1.42,.50,1.86,1),(20,0,-.95,-.10,.60,2.20,1),(20,0,.10,.95,.60,2.20,1)],
 doors=[(0,21,1.93,2.93,2.34),(0,1,4.3,5.9,2.55),(1,2,BX0+.12,BX1-.12,2.95),(1,3,-2.75,.35,2.75),(0,3,-.35,.55,2.25),(3,4,-2.6,-1.2,2.5),(4,5,-4.9,-4.0,2.25),(0,5,1.45,2.35,2.25),(0,6,-2.85,-2.10,2.1),(4,22,-2.75,-1.25,2.35),
  (7,8,2.72,3.58,2.2),(8,9,BX0+.12,BX1-.12,2.60),(8,10,4.75,5.60,2.2),(8,11,-2.9,-2.1,2.15),(7,12,.15,.98,2.15),(7,13,-3.0,-2.0,2.3),(13,14,-2.95,-2.10,2.15),(7,15,1.45,2.30,2.2),
  (16,17,1.45,2.30,2.1),(16,18,1.2,2.0,2.05),(16,19,-1.25,-.4,2.05),(16,20,1.45,2.30,2.1)],
 trans=[(0,3,2.74,3),(0,5,2.74,3),(4,5,2.74,3),(0,6,2.60,2),(7,8,2.62,3),(7,12,2.58,3),(7,15,2.62,3),(13,14,2.58,3),(16,17,2.44,3),(16,18,2.44,3),(16,19,2.44,3),(16,20,2.44,3)],
 out={21:(5,),22:(5,)},bare=[],sky=[],
 stairs=[dict(a=0,b=7,x0=S0,x1=B_,z0=-2.3,z1=2.9,ax=1,s=-1,n=20,well=[S0,B_,-2.3,2.45],main=1,flip=1,cap=3.25),dict(a=7,b=16,x0=S0,x1=B_,z0=-2.3,z1=2.5,ax=1,s=-1,n=18,well=[S0,B_,-2.3,2.05],main=1,flip=1,cap=2.85)],
 round={2:dict(kind=KN),9:dict(kind=KN)},
 vault={r:dict(p=[(SL,0,EV-TK+X*SL),(-SL,0,EV-TK+X*SL),(0,0,V+HB)]) for r in range(16,21)})
import base as Bs
Bs.cellar(PLAN,[('game','Family room below the street',A,1.18,2.40,D,OAK,.4,'fin'),('bayb','Low bay window',BX0,BX1,BZ0,BZ1,OAK,pi-.01,'fin'),('cst','Cellar hall',1.30,B_,-3.2,3.9,TIL,0,'fin'),('laun','Laundry',.06,B_,C,-3.32,TIL,pi,'plain'),('mech','Furnace room',A,-.06,C,-1.72,Bs.CO,.4,'raw'),('wine','Pantry and wine room',A,1.18,-1.60,2.28,STO,.4,'plain'),('stor','Storeroom',1.30,B_,4.02,D,Bs.CO,.4,'raw')],
 [(0,1,BX0+.12,BX1-.12,2.10),(0,2,2.75,3.6,2.05),(2,3,1.45,2.3,2.05),(2,5,.4,1.25,2.05),(3,4,-5.6,-4.7,2.05),(2,6,1.5,2.35,2.05)],Bs.below(0,S0,B_,-2.3,main=1,flip=1))
KI=len(PLAN['rooms'])-7;PLAN['stairs'][-1]['a']=KI+2;PLAN['round'][KI+1]=dict(kind=KN)
PLAN['win']+=bw(KI+1,.98,1.98)+[(KI+3,0,.95,1.75,1.05,1.95,1),(KI+3,0,1.87,2.67,1.05,1.95,1),(KI+4,0,-2.4,-1.6,1.05,1.95,1)]
BAYS=(KI+1,2,9);WX0,WX1=BX0-.17,BX1+.17
def bayq(off,z=None):   # the four corners of the bay's outline, so far outside its inner face; the two at the house cut off at z
    V_=[np.array(v,float) for v in((BX0,BZ0),(BX1,BZ0),(BX1-CUT,BZ1),(BX0+CUT,BZ1))];n=[]
    for i in range(4):t=V_[(i+1)%4]-V_[i];t/=hypot(*t);n.append(np.array([t[1],-t[0]]))
    q=[V_[i]+(n[i-1]+n[i])/(1+n[i-1]@n[i])*off for i in range(4)]
    if z is not None:
        for a,b in((0,3),(1,2)):q[a]=q[b]+(q[a]-q[b])*((z-q[b][1])/(q[a][1]-q[b][1]))
    return q
def face(PL,P,w=22,col=(.3,.3,.3)):   # one flat piece of roof with any outline
    P=np.array(P,float);n=np.zeros(3)
    for a,b in zip(P,np.roll(P,-1,0)):n+=np.cross(a,b)
    n/=np.linalg.norm(n);n=n if n[1]>0 else -n;v=np.array([0,-1.,0]);v-=n*(v@n);v/=np.linalg.norm(v);u=np.cross(v,n);u=u if np.allclose(np.cross(u,v),-n,atol=1e-6) else -u
    a,b=P@u,P@v;o=P[0]+u*(a.min()-a[0])+v*(b.min()-b[0]);PL.append((EXT,w,tuple(o),tuple(u),tuple(v),float(np.ptp(a)),float(np.ptp(b)),tuple(n),col,[],[(float(p-a.min()),float(q-b.min())) for p,q in zip(a,b)]))
def planes(PL,wins,doors,tw):
    s=Shell(PL,wins,doors,EXT);W=s.wall
    for a,b in((-X,WX0),(WX1,X)):W(2,3,a,b,GY,-.10,ZF);W(2,0,a,b,-.10,YB,ZF)
    W(2,0,-X,X,YB,V-.02,ZF);W(2,1,-X,X,V-.02,EV,ZF);W(2,1,-X,X,EV,RY,ZF,[(0,RY-EV),(2*X,RY-EV),(X,0)])
    W(0,3,-X,X,GY,-.10,ZB);W(0,0,-X,X,-.10,EV,ZB);W(0,1,-X,X,EV,RY,ZB,[(0,RY-EV),(2*X,RY-EV),(X,0)])
    for w,at in((1,-X),(3,X)):W(w,3,ZB,ZF,GY,-.10,at);W(w,0,ZB,ZF,-.10,EV,at)
    tw.wall(KI+1,3,GY,-.10,sides=(1,2,3));tw.wall(2,0,-.10,U-.12,sides=(1,2,3));tw.wall(9,0,U-.12,YB,sides=(1,2,3))
    for q in(-1,1):s.slope((0,RY,ZB-.22),(0,0,1),ZF-ZB+.22+.58,(q*X,-X*SL,0),X*hypot(1,SL),(q*SL,1,0))
    a,b,c,d=bayq(.50,ZF);yo,yi=YB+.20,YB+.74;p=lambda q,y:(q[0],y,q[1]);T0,T1=(BX0+.62,yi,ZF),(BX1-.62,yi,ZF)   # the small roof over the bays
    face(PL,[p(d,yo),p(c,yo),T1,T0]);face(PL,[p(a,yo),p(d,yo),T0]);face(PL,[p(b,yo),T1,p(c,yo)])
    x0,x1,cx=1.22,3.66,2.44;py=3.02;pk=py+(x1-cx)*.72   # the roof of the porch
    for q in(-1,1):s.slope((cx,pk,ZF),(0,0,1),ZP-ZF+.16,(q*(x1-cx),-(x1-cx)*.72,0),(x1-cx)*hypot(1,.72),(q*.72,1,0))
    W(2,1,x0,x1,py,pk,ZP-.02,[(0,pk-py),(x1-x0,pk-py),((x1-x0)/2,0)])
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;AC='trenc';SM=g(EXT,'ext')
    def dress(t,w,a,b,lo,hi,at,gl,top=1):   # a tall window: fluted casings, a sill on brackets, a carved head
        bar=t.bar;c=(a+b)/2;W=b-a;m=(lo+hi)/2;h=hi-lo;t.sash(gl,w,a,b,lo,hi,at);h>.8 and bar(w,c,m,at,-.07,W,.05,.04)
        for u in(a-.055,b+.055):bar(w,u,m,at,.018,.11,h+.02,.045);bar(w,u,m,at,.043,.035,h-.24,.014,AC);[bar(w,u,y,at,.046,.075,.075,.022,AC) for y in(hi-.05,lo+.05)]
        bar(w,c,lo-.04,at,.05,W+.30,.055,.13);bar(w,c,lo-.13,at,.022,W+.20,.12,.045);[bar(w,u,lo-.12,at,.045,.06,.11,.07,AC) for u in(a-.02,b+.02)]
        bar(w,c,hi+.10,at,.026,W+.24,.19,.055)
        if top:
            bar(w,c,hi+.10,at,.056,W+.02,.10,.012,AC);n=max(3,round(W/.16));[bar(w,c+(i-(n-1)/2)*W/n,hi+.10,at,.064,.045,.045,.014,'brass') for i in range(n)]
            bar(w,c,hi+.215,at,.06,W+.34,.045,.13);[bar(w,c,hi+.255+.032*i,at,.045,(W+.26)*(1-i/4),.034,.085) for i in range(4)];bar(w,c,hi+.30,at,.095,.07,.07,.02,AC)
    for w,a,b,lo,hi,at in wins:
        if w==2 and 2.3<lo<2.6:t.sash(glass,w,a,b,lo,hi,at);[bar(w,a+(b-a)*k/3,(lo+hi)/2,at,-.07,.025,hi-lo,.03) for k in(1,2)];bar(w,(a+b)/2,lo-.05,at,-.05,b-a,.09,.12);continue
        dress(t,w,a,b,lo,hi,at,glass,w==2 and lo>0 and lo<V+1.2)
    AT=lambda w:(0,BX0-.14,BZ1+.14,BX1+.14)[w];k0,k1=1.0,.5
    def course(ts,y,h,d,mat='ext',off=0.):   # one board running all round the bay
        e=d+.14+off
        for w in(1,2,3):t_=ts[w];lo,hi=(BX0,BX1) if w==2 else (BZ0,BZ1);k=.577 if w!=2 else .577;a_=lo-(e*k if w==2 else 0);b_=hi+e*k;t_.bar(w,(a_+b_)/2,y,AT(w),off+d/2-.004,b_-a_,h,d,mat)
    for r in BAYS:
        ts={w:Trim(g,(EXT,100+10*r+w),GY) for w in(1,2,3)};y0=-2.70 if r==KI+1 else 0 if r==2 else U
        for q,w,a,b,lo,hi,n in PLAN['win']:
            if q!=r:continue
            gl=[];dress(ts[w],w,a,b,lo+y0,hi+y0,AT(w),gl,r!=KI+1);glass.append(('r',r,*gl[0]))
        for w in(1,2,3):   # posts at the turns, panels under the windows
            t_=ts[w];at=AT(w);lo,hi=(BX0+CUT,BX1-CUT) if w==2 else (BZ0+.02,BZ1);ya,yb=(GY,-.10) if r==KI+1 else (-.10,U-.12) if r==2 else (U-.12,YB)
            for u in((lo+.05,hi-.05) if w==2 else (hi-.04,)):t_.bar(w,u,(ya+yb)/2,at,.012,.10,yb-ya,.032)
            if r==KI+1:continue
            pn=[(BC-.82,BC-.10),(BC+.10,BC+.82)] if w==2 else [(7.59,8.17)]
            for a,b in pn:
                c=(a+b)/2;y=y0+.19;t_.bar(w,c,y,at,.014,b-a+.10,.32,.028);t_.bar(w,c,y,at,.030,b-a-.02,.22,.014,AC);[t_.bar(w,c+u,y,at,.040,.055,.055,.016,'brass') for u in(-.19,0,.19)]
        if r==2:course(ts,-.07,.20,.06);course(ts,.02,.05,.11);course(ts,U-.30,.14,.035);course(ts,U-.20,.07,.09);course(ts,U-.13,.05,.14);course(ts,U-.255,.035,.05,AC)
        if r==9:
            course(ts,YB-.22,.30,.035);course(ts,YB-.22,.16,.012,AC,.035);course(ts,YB-.02,.08,.16);course(ts,YB+.07,.11,.26);course(ts,YB+.155,.07,.33);course(ts,YB-.40,.05,.06)
            for w in(1,2,3):   # brackets under the eaves
                us=np.linspace(BX0+CUT+.06,BX1-CUT-.06,7) if w==2 else np.linspace(BZ0+.20,BZ1-.06,3)
                for u in us:[ts[w].bar(w,u,YB-.09-.075*i,AT(w),.035+(.20-.045*i)/2,.055,.075,.20-.045*i) for i in range(4)]
        if r==KI+1:course(ts,GY+.10,.20,.05,'ext')
    # the flat front beside the bays: corner boards, courses, a frieze with brackets under the gable
    for a,b in((-X+.004,WX0-.02),(WX1+.02,X-.004)):
        c=(a+b)/2;L=b-a;hol=[(1.80,3.06)] if a>0 else []
        for y,h,d,m in((-.07,.20,.06,'ext'),(U-.30,.14,.035,'ext'),(U-.20,.07,.09,'ext'),(U-.13,.05,.14,'ext')):
            if y>0 or a<0:B(L,h,d,(c,y,ZF+d/2),m)
            else:[B(q-p,h,d,((p+q)/2,y,ZF+d/2),m) for p,q in((a,1.30),)]
    for e in(-1,1):B(.13,V-.30-GY-.1,.035,(e*(X-.075),(V-.30+GY)/2,ZF+.016));B(.045,V-1.2-GY,.012,(e*(X-.075),(V-.4+GY)/2,ZF+.040),AC)
    B(2*X-.02,.30,.045,(0,V-.10,ZF+.022));B(2*X-.02,.13,.012,(0,V-.10,ZF+.050),AC);B(2*X-.02,.06,.13,(0,V+.08,ZF+.065));B(2*X-.02,.045,.19,(0,V+.13,ZF+.095))
    for x in np.linspace(-X+.16,X-.16,13):B(.075,.075,.02,(x,V-.10,ZF+.062),'brass')
    # the gable: boards along its edges with a row of drops, a collar with spindles and a sunburst over it, a finial
    zg=ZF+.55;a_=atan2(SL,1);t.rake(0,X-.02,RY-.02,SL,zg,.30,.06);t.rake(0,X-.02,RY+.05,SL,zg+.03,.09,.08)
    for e in(-1,1):
        for s_ in np.arange(.55,X*hypot(1,SL)-.35,.30):x=s_*cos(a_);B(.09,.09,.03,(e*x,RY-s_*sin(a_)-.335,zg),'ext',rz=e*.0+pi/4);B(.075,.075,.02,(e*x,RY-s_*sin(a_)-.165,zg+.036),'brass',rz=pi/4)
        for x in(X-.42,):   # long brackets that carry the overhang
            for i in range(6):B(.10,.12,.52-.075*i,(e*x,EV+.28-.115*i,ZF+(.52-.075*i)/2))
    yc=RY-1.55;hw=(RY-yc-.36)/SL;B(2*hw+.10,.12,.09,(0,yc,zg));B(2*hw,.05,.13,(0,yc+.075,zg))
    n=15;R1=hw-.10
    for i in range(n):   # the sunburst
        th=pi*(i+.5)/n;l=min(R1,(RY-.42-yc-.09)/max(sin(th)+SL*abs(cos(th)),1e-3));l0=.20;B(.052,l-l0,.030,(cos(th)*(l+l0)/2,yc+.09+sin(th)*(l+l0)/2,zg-.01),'ext' if i%2 else AC,rz=th-pi/2)
    P=[(0,0)]+[(.185*cos(q),.185*sin(q)) for q in np.linspace(0,pi,15)];V_=np.array([(x,yc+.10+y,zg+.022) for x,y in P]);m_=g(EXT,'brass');m_.add('brass',V_,np.array([[0,i,i+1] for i in range(1,15)]),V_[:,:2],N=np.tile((0,0,1.),(16,1)))
    for i in range(9):u=(i-4)*hw/5.2;B(.030,.30,.030,(u,yc-.20,zg))
    B(2*hw*.92,.05,.06,(0,yc-.37,zg));B(.09,1.15,.09,(0,RY-.52,zg+.05));t.lathe([(0,0),(.07,0),(.05,.06),(.025,.10),(.075,.20),(.085,.27),(.05,.36),(.02,.44),(.015,.70),(0,.72)],(0,RY+.06,zg+.05),12)
    [t.lathe([(0,0),(.05,.06),(.06,.12),(.03,.18),(0,.19)],(x,yc-.60,zg),8) for x in(0,)]
    B(.10,.10,ZF-ZB+.75,(0,RY+.03,.16),'slate')
    for e in(-1,1):B(.12,.09,ZF-ZB+.7,(e*(X-.03),EV+.04,.16),'concr')
    # the porch: turned posts, a frieze of spindles, brackets, its own small gable with a sunburst; the front door's casing
    x0,x1,cx=1.36,3.50,2.43;zp=ZP-.10
    def turned(x,z,y0,h,k=1.):
        B(.13*k,.62,.13*k,(x,y0+.31,z));t.lathe([(0,.60),(.050*k,.60),(.064*k,.64),(.042*k,.68),(.058*k,.76),(.066*k,.95),(.046*k,h-.72),(.036*k,h-.62),(.060*k,h-.57),(.040*k,h-.52),(.055*k,h-.45),(0,h-.45)],(x,y0,z),12);B(.13*k,.46,.13*k,(x,y0+h-.23,z));[B(.145*k,.03,.145*k,(x,y0+y,z),AC) for y in(.60,h-.44)]
    for x in(x0,x1):turned(x,zp,0,2.70);turned(x,ZF+.07,0,2.70,.8)
    B(x1-x0+.26,.16,.16,(cx,2.94,zp));B(x1-x0+.30,.05,.20,(cx,3.03,zp));B(x1-x0,.05,.06,(cx,2.60,zp));n=19
    for i in range(1,n):x=x0+(x1-x0)*i/n;t.lathe([(0,0),(.011,0),(.018,.06),(.010,.12),(.020,.16),(.010,.20),(.018,.24),(0,.24)],(x,2.625,zp),6,AC if i%2 else 'ext')
    for x in(x0,x1):
        B(.16,.16,ZP-ZF,(x,2.94,(ZF+ZP)/2-.05));B(.05,.05,ZP-ZF-.1,(x,2.60,(ZF+ZP)/2-.05))
        for z in np.arange(ZF+.18,zp-.06,.13):B(.022,.24,.022,(x,2.74,z))
        e=1 if x<cx else -1
        for i in range(6):q=.36-.055*i;B(q,.052,.045,(x+e*(q/2+.05),2.55-.052*i,zp))
    pk=3.02+1.22*.72;t.rake(2.44,1.22,pk-.01,.72,ZP+.10,.16,.05)
    for i in range(9):th=pi*(i+.5)/9;l=min(.80,(pk-.20-3.10)/(sin(th)+.72*abs(cos(th))));B(.045,l-.12,.022,(2.44+cos(th)*(l+.12)/2,3.10+sin(th)*(l+.12)/2,ZP+.0),AC if i%2 else 'ext',rz=th-pi/2)
    t.lathe([(0,0),(.045,0),(.03,.05),(.05,.12),(.02,.20),(.01,.36),(0,.37)],(2.44,pk+.02,ZP+.10),10);B(.08,.05,ZP-ZF+.1,(2.44,pk+.02,(ZF+ZP)/2+.05),'slate')
    for u in(1.86,3.0):B(.13,3.10,.05,(u,1.55,ZF+.024));B(.045,2.8,.012,(u,1.55,ZF+.055),AC)
    B(1.42,.13,.07,(2.43,3.14,ZF+.035))
    # the floor of the porch, a wooden stoop between paneled cheeks, square newels with balls
    B(3.62-1.24,.06,ZP-ZF+.04,(2.43,-.035,(ZF+ZP)/2+.02),'walnut');B(3.60-1.26,.22,.05,(2.43,-.18,ZP-.02));NS=10;x0,x1=1.62,3.24;t.steps(x0+.06,x1-.06,ZP,1,NS,'ext');RI=-GY/(NS+1);LN=.30*NS
    [bar(w,(ZF+ZP)/2,(GY-.07)/2,at,.0,ZP-ZF,-GY-.10,.05) for w,at in((1,1.30),(3,3.58))];[B(b_-a_,-GY-.10,.05,((a_+b_)/2,(GY-.07)/2,ZP-.03)) for a_,b_ in((1.28,x0+.05),(x1-.05,3.60))]
    def rail(p,q,y0,y1,n):   # turned balusters between two rails
        p,q=np.array(p,float),np.array(q,float);d=q-p;L=hypot(*d);dy=y1-y0;c=(p+q)/2;an=atan2(d[0],d[1]);tl=atan2(dy,L)
        for h,w_,t_,m_ in((.93,.10,.06,'ext'),(.965,.07,.03,AC),(.13,.06,.05,'ext')):
            o=K.M();vic.bx(o,m_,w_,t_,hypot(L,dy),(0,0,0),rx=-tl);g(EXT,m_).merge(o,(c[0],(y0+y1)/2+h,c[1]),ry=an)
        for i in range(n):f=(i+.5)/n;u=p+d*f;t.lathe([(0,.15),(.018,.15),(.027,.22),(.016,.30),(.028,.46),(.016,.68),(.024,.76),(.016,.80),(.018,.91),(0,.91)],(u[0],y0+dy*f,u[1]),6)
    def newel(x,z,y0,h=1.16):
        B(.17,h,.17,(x,y0+h/2,z));B(.10,h*.5,.012,(x,y0+h*.42,z+.088),AC);B(.23,.045,.23,(x,y0+h+.02,z));t.lathe([(0,0),(.05,0),(.035,.03),(.075,.09),(.082,.13),(.06,.19),(0,.215)],(x,y0+h+.04,z),12)
    for x,a_ in((x0,1.36),(x1,3.50)):
        newel(x,ZP+.02,-.02);newel(x,ZP+LN+.10,GY,1.20);rail((x,ZP+.10),(x,ZP+LN+.02),-RI*.45,GY+RI*.55,16);rail((min(x,a_)+.09,zp+.05),(max(x,a_)-.07,zp+.05),0,0,2)
        rail((a_,ZF+.14),(a_,zp-.07),0,0,8)
        for i in range(NS):y=-RI*(i+1);B(.055,y-GY+.03,.31,(x,(y+GY)/2,ZP+.17+.30*i))
        for i in range(0,NS-2):y=-RI*(i+1);e=-1 if x<cx else 1;B(.016,(y-GY)*.62,.20,(x+e*.034,GY+(y-GY)*.48,ZP+.17+.30*i),AC)
    B(1.9,.05,.05,(2.43,GY+.03,ZP+LN+.02)) if 0 else None
    # behind: the garden deck, its steps and rails, plain trim
    x0,x1,z0=-3.56,-.18,-9.10;B(x1-x0,.06,ZB-z0,((x0+x1)/2,-.035,(ZB+z0)/2),'walnut');[B(x1-x0,.20,.05,((x0+x1)/2,-.16,z)) for z in(z0+.03,)];[B(.05,.20,ZB-z0,(x,-.16,(ZB+z0)/2)) for x in(x0+.03,x1-.03)]
    for x in(x0+.08,-1.9,x1-.08):B(.13,-GY-.06,.13,(x,GY/2-.03,z0+.10))
    t.skirt(x0+.05,x1-.05,True,z0+.05,-1);t.skirt(z0+.05,ZB,False,x1-.05,1);t.skirt(z0+.05,ZB,False,x0+.05,-1)
    s0,s1=-1.55,-.30;t.steps(s0+.05,s1-.05,z0,-1,NS,'ext');zn=z0+.09
    newel(s0,zn-.02,-.02,1.10);newel(s1,zn-.02,-.02,1.10);newel(x0+.12,zn-.02,-.02,1.10);rail((x0+.22,zn),(s0-.10,zn),0,0,12);rail((x0+.12,zn+.10),(x0+.12,ZB-.04),0,0,11);rail((s1,zn+.10),(s1,ZB-.04),0,0,11)
    for x in(s0,s1):
        newel(x,z0-LN-.10,GY,1.16);rail((x,z0-.05),(x,z0-LN-.02),-RI*.45,GY+RI*.55,16)
        for i in range(NS):y=-RI*(i+1);B(.055,y-GY+.03,.31,(x,(y+GY)/2,z0-.17-.30*i))
    for e in(-1,1):B(.13,EV-GY-.1,.035,(e*(X-.075),(EV+GY)/2,ZB-.016))
    B(2*X-.02,.18,.05,(0,-.08,ZB-.025));B(2*X-.02,.12,.05,(0,U-.14,ZB-.025));B(2*X-.02,.12,.05,(0,V-.10,ZB-.025));t.rake(0,X-.02,RY-.02,SL,ZB-.20,.20,.05)
    for u in(-2.81,-1.19):B(.12,2.42,.04,(u,1.21,ZB-.02))
    B(1.80,.16,.05,(-2.0,2.45,ZB-.025));B(1.90,.05,.13,(-2.0,2.55,ZB-.06))
    # brick chimneys on the party wall, corbelled, with clay pots
    for x,z in((-X+.42,4.6),(-X+.42,.3),(-X+.42,-4.6)):
        y0=EV+.42*SL-.5;B(.52,3.3,.86,(x,y0+1.65,z),'brickt');[B(.52+.07*i,.09,.86+.07*i,(x,y0+3.0+.09*i,z),'brickt') for i in(1,2,3)];B(.76,.06,1.10,(x,y0+3.35,z),'concr');[t.lathe([(0,0),(.10,0),(.085,.10),(.08,.34),(.105,.38),(.105,.43),(0,.43)],(x,y0+3.38,z+o),10,'terra') for o in(-.22,.22)]
FR=('oak#8a5a34','oak#a87446')
def fret(g,r,w,p,q,y,at,s,h=.46):   # a screen of turned spindles and scrolls hung in the head of a wide opening
    m=g((r,w),FR[0]);m2=g((r,w),FR[1]);c=(p+q)/2;L=q-p-.02
    for yy,hh in((y-.03,.05),(y-h,.045)):vic.bx(m,FR[0],L,hh,.045,(c,yy,at),r=.004)
    n=round(L/.075)
    for i in range(1,n):P,F,U_=K.lathe([(0,0),(.009,0),(.016,.07),(.008,.13),(.018,.19),(.008,.25),(.016,.31),(.009,h-.08),(0,h-.08)],6);(m if i%2 else m2).add(FR[0] if i%2 else FR[1],P+np.array((p+(q-p)*i/n,y-h+.022,at)),F,U_)
    for e,u in((1,p+.01),(-1,q-.01)):
        for k in range(10):th=k/9*pi/2;x=.50*(1-sin(th));yy=.62*(1-cos(th));vic.bx(m,FR[0],.075,.045,.035,(u+e*(x+.03),y-h-.03-yy,at),rz=e*(th-pi/2)*-.6,r=.004)
        for k in range(5):l=.42-.075*k;vic.bx(m2,FR[1],.024,l,.02,(u+e*(.045+.075*k),y-h-.02-l/2,at),r=.002)
        [vic.bx(m,FR[0],.05,.05,.05,(u+e*.25,y-h-.02,at),rz=pi/4,r=.004) for _ in(0,)]
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    I={q[0]:i for i,q in enumerate(RMS)}
    fret(g,I['parlor'],2,BX0+.12,BX1-.12,2.95,7.27,1);fret(g,I['parlor'],0,-2.75,.35,2.75,2.34,-1)
    for n,x,z,r in(('parlor',-1.19,4.8,.52),('lib',-1.19,.34,.42),('dining',-1.81,-4.46,.46),('hall',1.95,5.2,.32),('main',-1.19,4.8,.42)):i=I[n];vic.medallion(g((i,4),'white'),x,Y0[i]+HH[i],z,r)
    WN='oak#8a5a34'
    for n in('hall','dining'):   # paneled as high as a chair back
        r=I[n];x0,x1,z0,z1=RMS[r][2:6];y=Y0[r]
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);pt=lambda c,yy,o:(c,y+yy,b+s*o) if al else (b+s*o,y+yy,c);ry=0 if al else pi/2;m=g((r,w),WN);x=lo
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                l=p-x;c=(x+p)/2
                if l>.06:
                    vic.bx(m,WN,l,.76,.012,pt(c,.56,.006),ry=ry);vic.bx(m,WN,l,.08,.024,pt(c,.90,.012),ry=ry);vic.bx(m,WN,l,.030,.050,pt(c,.955,.025),ry=ry);nn=max(1,round(l/.46))
                    for i in range(nn+1):u=min(max(x+l*i/nn,x+.04),p-.04);vic.bx(m,WN,.08,.64,.024,pt(u,.54,.012),ry=ry)
                    for i in range(nn):
                        W=l/nn-.15
                        if W>.06:vic.bx(m,WN,W,.50,.020,pt(x+l*(i+.5)/nn,.54,.010),ry=ry,r=.006)
                x=k
REG=dict(n='San Francisco painted house',model='San Francisco painted house',style='Painted row house',look=6,after='brown',heat='rad()',tp="[('bt_porc','#f4efe4')]",ent=['porch',2.43,8.5,0],
 note='Sawmills made this house possible. Steam-driven machines cut spindles, brackets and shingles by the thousand, and builders picked them from catalogs. The slanted bay catches light from three sides, a clever trick on a narrow lot in a foggy city.',
 hs=dict(sky='sky2',yr=1892,sz='Extra large',d='A tall wooden house in several colors: slanted bays, a sunburst in the gable, a stoop with turned posts. Two parlors joined by a carved screen, a dining room onto the garden deck, three bedrooms, a studio, a guest room and a movie room under the roof. Paint the outside any colors you like and line up a whole row.'),
 lot="""n='San Francisco painted house',D=21.6,gy=1.9,dx=7.2,px=2.43,front=(2.43,13.2),drive=(-1.19,1.6),ground='lawn',yard='row',lab=16.6,letter='mblack',
  body=[(-3.70,3.70,-7.34,7.34),(-2.75,.37,7.3,7.95),(-2.40,.02,7.9,8.50)],flat=[(1.24,3.62,7.3,8.92),(-3.56,-.18,-9.1,-7.3)],step=[(1.68,3.18,8.9,12.0,-.02,-1.9),(-1.50,-.35,-12.2,-9.1,-1.9,-.02)],
  low=[(1.28,1.44,7.3,8.9,0,1.05),(3.42,3.60,7.3,8.9,0,1.05),(1.28,1.70,8.74,8.94,0,1.05),(3.16,3.60,8.74,8.94,0,1.05),(1.54,1.70,8.9,12.1,-1.9,1.0),(3.16,3.32,8.9,12.1,-1.9,1.0),(-3.56,-3.36,-9.1,-7.3,0,1.05),(-.38,-.18,-9.1,-7.3,0,1.05),(-3.56,-1.47,-9.1,-8.92,0,1.05),(-1.63,-1.47,-12.3,-9.0,-1.9,1.0),(-.38,-.22,-12.3,-9.0,-1.9,1.0)],
  path=[(2.43,14.0),(2.43,13.0),(2.43,12.0)],back=[(-.92,-13.2),(-.92,-12.4),(-.92,-9.6)],wstep=[(1.70,3.16,8.8,14.6),(-1.47,-.38,-13.0,-9.0)],edge=[(-3.70,3.70,-9.1,7.34)],
  lamps=[(1.62,8.4,2.3,.6),(3.24,8.4,2.3,.6)],park=[('car_micro',7.2,.4,'#7a8a6a',0,.0)]""",
 yard="")
