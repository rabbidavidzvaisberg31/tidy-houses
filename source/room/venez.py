"""A Venetian canal house in the manner of the late Gothic palaces: a hall that runs straight through every floor, a row of pointed windows with a stone balcony in the middle of the front, chimneys like upturned bells, a quay, a narrow canal and its own small bridge. No cellar: the ground is wet. Our own design; it copies no palace."""
import numpy as np,make as K,vic
from math import pi,sin,cos
from ext import *
from arches import fill
from vien import disc
TER=(.66,.58,.50);OAK=(.42,.30,.18);STO=(.56,.54,.50);TIL=(.66,.64,.58);G=0;EXT=22;BLOCKS=True;WOOD='walnut';U=3.2;V=7.1;H=2.88;HA=3.6;HB=2.7;GY=-.45
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
A,B_,C,D=-4.6,4.6,-6.5,6.5;P0,P1=-1.5,1.5;L1,R0=-1.62,1.62;ZF,ZB=6.64,-6.64;X=4.74;S0,S1=-3.1,3.3
LT=[(-1.32,-.62),(.62,1.32)];MID=(-.48,.48);SW=[(-4.10,-3.28),(-2.80,-1.98)];DW=[(1.98,2.80),(3.28,4.10)]
PLAN=dict(H=HA,tx=.09,u0=.73,hdri='lakeside',style='venez',midrail=False,rail='black',ground=1,gy=GY,lot=[0,0,8,13],path=[0,0,14.5],foot=[0,0,4.8,6.7],rooms=[
 R('hall','Water hall',P0,P1,C,D,STO,.1),R('boat','Boat store and workshop',A,L1,.12,D,STO,.4),R('gbath','Garden bathroom',A,L1,-2.5,0,TIL,.3),R('mech','Boiler and pump room',A,L1,C,-2.62,STO,.3),R('studio','Bookbinding room',R0,B_,S1+.12,D,STO,-.5),R('stair','Stair hall',R0,B_,S0,S1,STO,0),R('laund','Laundry and pantry',R0,B_,C,S0-.12,TIL,-.4),
 R('port','Grand hall',P0,P1,C,D,TER,.1,U,HA),R('salon','Drawing room',A,L1,1.2,D,TER,.4,U,HA),R('lib','Library',A,L1,-2.5,1.08,OAK,.4,U,HA),R('kit','Kitchen',A,L1,C,-2.62,TER,.4,U,HA),R('dining','Dining room',R0,B_,S1+.12,D,TER,-.4,U,HA),R('stairn','Stair hall, main floor',R0,B_,S0,S1,TER,0,U,HA),R('nbath','Marble bathroom',R0,B_,C,S0-.12,TIL,-.4,U,HA),
 R('hallt','Upper hall',P0,P1,C,D,OAK,.1,V,HB),R('main','Main bedroom',A,L1,1.2,D,OAK,.4,V,HB),R('dress','Dressing room',A,L1,-.9,1.08,OAK,.3,V,HB),R('mbath','Main bathroom',A,L1,-3.1,-1.02,TIL,.3,V,HB),R('two','Garden bedroom',A,L1,C,-3.22,OAK,.4,V,HB),R('three','Canal bedroom',R0,B_,S1+.12,D,OAK,-.4,V,HB),R('stairt','Stair hall, top floor',R0,B_,S0,S1,OAK,0,V,HB),R('tbath','Top bathroom',R0,B_,C,S0-.12,TIL,-.4,V,HB),
 R('quay','Quay',-X,X,ZF,8.70,STO,.1,G,3.0),R('balc','Balcony',-1.62,1.62,ZF,7.55,STO,.1,U,3.0),R('court','Courtyard',-X,X,-9.6,ZB,STO,pi,G,3.0)],
 win=[(1,2,-3.7,-2.5,1.0,2.25,2),(4,2,2.5,3.7,1.0,2.25,2),(3,0,-3.6,-2.8,1.25,2.2,1),(6,0,2.7,3.6,1.15,2.2,1),(2,1,-1.7,-1.0,1.35,2.2,1),(5,3,2.45,3.15,1.0,2.2,1)]
  +[(8,2,*q,.42,3.05,1) for q in SW]+[(11,2,*q,.42,3.05,1) for q in DW]+[(7,2,*q,.42,3.05,1) for q in LT]+[(7,0,*q,.42,3.05,1) for q in(LT[0],MID,LT[1])]
  +[(10,0,-3.75,-2.45,1.15,2.85,2),(13,0,2.7,3.6,1.15,2.85,1),(9,1,-1.3,-.3,.75,2.85,1),(8,1,1.62,2.42,.75,2.85,1),(12,3,2.45,3.15,.75,2.85,1)]
  +[(15,2,*q,.62,2.12,1) for q in SW]+[(19,2,*q,.62,2.12,1) for q in DW]+[(14,2,*q,.62,2.12,1) for q in((-1.12,-.36),(.36,1.12))]
  +[(18,0,-3.75,-2.45,.72,2.12,2),(14,0,-.62,.62,.72,2.12,2),(21,0,2.7,3.6,1.15,2.12,1),(17,1,-2.4,-1.7,1.15,2.12,1),(16,1,-.3,.4,.8,2.12,1),(20,3,2.45,3.15,.7,2.12,1)],
 doors=[(0,22,-.72,.72,2.40),(0,24,-.62,.62,2.30),(0,1,4.2,5.2,2.15),(0,2,-1.9,-1.1,2.1),(0,3,-4.6,-3.7,2.1),(0,4,4.2,5.2,2.15),(0,5,1.0,2.2,2.25),(5,6,1.75,2.65,2.1),
  (7,23,*MID,2.45),(7,8,3.0,4.4,2.6),(7,9,-1.2,-.2,2.45),(7,10,-4.6,-3.6,2.4),(7,11,4.3,5.6,2.6),(7,12,1.0,2.2,2.6),(12,13,1.75,2.65,2.3),(8,9,-3.6,-2.6,2.45),
  (14,15,2.6,3.5,2.1),(15,16,-3.6,-2.75,2.1),(16,17,-2.75,-1.95,2.1),(14,17,-2.7,-1.9,2.1),(14,18,-4.6,-3.7,2.1),(14,19,4.2,5.1,2.1),(14,20,1.0,2.2,2.15),(20,21,1.75,2.6,2.1)],
 out={22:(5,),23:(5,),24:(5,)},bare=[],sky=[],stairs=[dict(a=5,b=12,x0=3.5,x1=B_,z0=-2.2,z1=2.3,ax=1,s=-1,n=17,well=[3.5,B_,-2.2,1.9],main=1,flip=1,iron=1,cap=2.72),dict(a=12,b=20,x0=3.5,x1=B_,z0=-2.2,z1=2.3,ax=1,s=-1,n=21,well=[3.5,B_,-2.2,1.9],main=1,flip=1,iron=1,cap=3.44)])
RF=V+HB+.34;OV=.42;YE=RF+.10;SL=.40
ogee=lambda a,b,ys,h:(lambda x:ys+h*(lambda t:.70*np.sqrt(max(1-t*t,0))+.30*(1-t)**2.2)(min(1,abs(x-(a+b)/2)/((b-a)/2))))
def planes(PL,wins,doors):
    s=Shell(PL,wins,doors,EXT);W=s.wall;y=.62
    W(2,3,-X,X,GY,y,ZF);W(2,0,-X,X,y,RF,ZF);W(0,3,-X,X,GY,y,ZB);W(0,1,-X,X,y,RF,ZB)
    for w,at in((1,-X),(3,X)):W(w,3,ZB,ZF,GY,y,at);W(w,1,ZB,ZF,y,RF,at)
    s.hip(-X-.02,X+.02,ZB-OV,ZF+OV,YE,SL)
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;IR=g(EXT,'black');ST='ext';SM=t.m
    def curve(w,f,a,b,at,o,r=.035,n=22,grow=0.):   # a roll moulding that follows an arch
        s=1 if w==2 else -1;xs=(a+b)/2-(b-a)/2*np.cos(np.linspace(0,pi,n));c=(a+b)/2;xs=np.sort(np.r_[xs,c]);K.tube(SM,ST,np.array([(c+(x-c)*(1+2*grow/(b-a)),f(x)+grow*(1-.15*abs(x-c)/(b-a)*2),at+s*o) for x in xs]),r,6)
    def pointed(w,a,b,lo,hi,at,k=.80,big=True):
        q=1 if w==2 else -1;h=(b-a)*k;ys=hi-h;f=ogee(a,b,ys,h);fill(SM,ST,True,at+q*.012,at-q*.12,a-.005,b+.005,hi+.005,f,n=10)
        curve(w,f,a,b,at,.02,.034);big and curve(w,f,a,b,at,.03,.030,grow=.13)
        for u in(a-.055,b+.055):
            t.lathe([(0,0),(.075,0),(.075,.05),(.050,.09),(.045,.12),(.042,ys-lo-.24),(.048,ys-lo-.22),(.060,ys-lo-.16),(.085,ys-lo-.06),(.09,ys-lo),(0,ys-lo)],(u,lo,at+q*.05),10)   # a slim column with a leafy top
            B(.21,.05,.20,(u,ys+.02,at+q*.03),ST)
        if big:B(.05,.14,.05,((a+b)/2,hi+.24,at+q*.035),ST);t.lathe([(0,0),(.05,.03),(.055,.07),(.02,.12),(0,.15)],((a+b)/2,hi+.29,at+q*.04),8)
    for w,a,b,lo,hi,at in wins:
        c=(a+b)/2;W=b-a;m=(lo+hi)/2;h=hi-lo;q=1 if w==2 else -1;t.sash(glass,w,a,b,lo,hi,at)
        up=lo>U+.1;top=lo>V+.1;arched=w==2 and up or w==0 and up and not top and abs(c)<1.4
        if h>1.6 or W>1.1:bar(w,c,m,at,-.07,.045,h,.04,'walnut')
        if arched:
            pointed(w,a,b,lo,hi,at,.80 if not top else .72,not top);bar(w,c,lo-.05,at,.05,W+.30,.10,.16,ST)
            for y in(np.arange(lo+.42,hi-(b-a)*.8,.42)):bar(w,c,y,at,-.068,W,.020,.022,'black')
        else:   # a plain frame of white stone
            for u in(a-.07,b+.07):bar(w,u,m,at,.02,.14,h+.02,.06,ST)
            bar(w,c,hi+.08,at,.025,W+.36,.16,.08,ST);bar(w,c,lo-.06,at,.04,W+.34,.11,.13,ST)
            if not up:   # iron bars down at the water
                for u in np.linspace(a+.09,b-.09,max(3,round(W/.17))):bar(w,u,m,at,.055,.018,h,.018,'black')
                for y in np.arange(lo+.16,hi,.27):bar(w,c,y,at,.055,W,.018,.012,'black')
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;q=1 if w==2 else -1;bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.17,ST)
        for u in(a-.09,b+.09):bar(w,u,(lo+hi)/2,at,.03,.18,hi-lo,.09,ST)
        bar(w,c,hi+.10,at,.035,b-a+.40,.20,.11,ST)
        if lo>1:   # over the balcony door the arch is carved into the wall
            a_,b_=a-.02,b+.02;hh=3.05+U;f=ogee(a_,b_,hh-.78,.78);B(b_-a_,.60,.02,(c,hh-.50,at-.0),'traver');fill(SM,ST,True,at+.03,at-.01,a_,b_,hh+.005,f,n=10);curve(w,f,a_,b_,at,.03,.034);curve(w,f,a_,b_,at,.03,.03,grow=.13);disc(SM,ST,c,hh-.46,at+.012,.15,.03,20,.10);t.lathe([(0,0),(.05,.03),(.055,.07),(.02,.12),(0,.15)],(c,hh+.29,at+.04),8)
        elif w==2:
            B(b-a+.62,.10,.26,(c,hi+.25,at+.10),ST);[B(.13,.26,.18,(u,hi+.08,at+.08),ST) for u in(a-.16,b+.16)]
            for u in(a-.42,b+.42):B(.15,.28,.15,(u,1.95,at+.14),'black');B(.20,.03,.20,(u,2.11,at+.14),'black');B(.03,.03,.12,(u,2.16,at+.06),'black')
    # belts of white stone, corner stones, the frame round the great window with its discs of colored marble
    for q,at in((1,ZF),(-1,ZB)):
        for y,h,d in((U-.10,.16,.10),(V-.06,.14,.08),(.62,.08,.05)):B(2*X+.01,h,d,(0,y,at+q*d/2),ST)
        for x in(-X+.13,X-.13):
            for i in range(int((RF-.70)/.44)):B(.26 if i%2 else .19,.40,.03,(x,.88+.44*i,at+q*.014),ST)
        y0,y1=U+.05,U+3.58
        for u in(-1.60,1.60):B(.07,y1-y0,.06,(u,(y0+y1)/2,at+q*.03),ST)
        B(3.27,.07,.06,(0,y1,at+q*.03),ST)
        for u in(-.55,.55):P,F,U_=K.lathe([(0,0),(.115,0),(.105,.03),(0,.035)],22);P=np.array(P);[g(EXT,'terra').add('terra',P[:,[0,2,1]]*[1,1,q]+np.array((u,U+3.32,at+q*.004)),F if q<0 else F[:,::-1],U_)];q>0 and disc(SM,ST,u,U+3.32,at+.004,.165,.035,22,.115)
        # a cornice on small stone brackets under the eaves
        B(2*X+.02,.12,.16,(0,RF-.10,at+q*.08),ST);B(2*X+.02,.06,.24,(0,RF+.0,at+q*.12),ST)
        for x in np.linspace(-X+.12,X-.12,24):B(.09,.16,.13,(x,RF-.23,at+q*.065),ST)
        B(2*X+.03,.05,OV+.02,(0,YE-.045,at+q*OV/2),'cedar');K.tube(g(EXT,'copper'),'copper',np.array([(-X+.02,YE-.02,at+q*(OV+.05)),(X-.02,YE-.02,at+q*(OV+.05))]),.06,8)
    for x in(-X+.32,):K.tube(g(EXT,'copper'),'copper',np.array([(x,YE-.04,ZF+OV+.03),(x,RF-.30,ZF+.12),(x,-.0,ZF+.12)]),.045,8)
    # chimneys like upturned bells: they catch sparks
    for x,z,h in((-4.10,3.2,2.35),(-4.10,-4.4,2.1),(3.7,-4.6,1.8)):
        yb=YE+min(X-abs(x),9)*SL-.3;B(.56,h,.56,(x,yb+h/2,z),'traver');B(.66,.08,.66,(x,yb+h-.10,z),ST)
        t.lathe([(0,0),(.24,0),(.26,.06),(.62,.78),(.66,.84),(.66,.92),(.56,.94),(.50,1.04),(.14,1.20),(0,1.22)],(x,yb+h,z),18,'terra')
    # the balcony: a slab on lion-paw brackets, turned balusters, two small finials
    zf=7.55;B(3.32,.12,zf-ZF+.04,(0,U-.085,(ZF+zf)/2),ST);B(3.40,.05,zf-ZF+.08,(0,U-.17,(ZF+zf)/2),ST)
    for x in(-1.36,-.46,.46,1.36):
        for i in range(5):f=i/4;B(.17,.095,.18+.55*f**.8,(x,U-.62+.09*i,ZF+(.18+.55*f**.8)/2),ST)
    BL=[(0,0),(.052,0),(.052,.05),(.030,.08),(.026,.14),(.050,.30),(.056,.36),(.040,.46),(.024,.58),(.026,.66),(.046,.70),(.052,.74),(.052,.80),(0,.80)]
    def balus(p,q):
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);ry=0 if abs(p[1]-q[1])<.01 else pi/2;c=(p+q)/2;B(L,.07,.15,(c[0],U+.045,c[1]),ST,ry=ry);B(L,.09,.17,(c[0],U+.955,c[1]),ST,ry=ry);n=max(2,round(L/.185))
        for i in range(n):u=p+(q-p)*(i+.5)/n;t.lathe([(r,y*1.04) for r,y in BL],(u[0],U+.08,u[1]),9)
    e=zf-.09;balus((-1.45,e),(1.45,e));[balus((s*1.53,ZF+.02),(s*1.53,e-.09)) for s in(-1,1)]
    for s in(-1,1):B(.17,1.04,.17,(s*1.53,U+.50,e),ST);t.lathe([(0,0),(.07,0),(.04,.05),(.075,.13),(.07,.20),(.02,.27),(0,.31)],(s*1.53,U+1.02,e),12)
    # the quay: big slabs, an edge of white stone, a low iron rail, open at the bridge
    ze=8.70;B(2*X+.01,.12,.34,(0,-.055,ze-.17),ST);B(2*X+.01,-GY+.55,.12,(0,(GY-.55)/2-.02,ze-.10),'traver')
    def rail(p,q,y=0.):
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);c=(p+q)/2;ry=0 if abs(p[1]-q[1])<.01 else pi/2
        for yy,h,w in((1.02,.03,.05),(.10,.02,.022)):B(L,h,w,(c[0],y+yy,c[1]),'black',ry=ry)
        n=max(2,round(L/.125))
        for i in range(n+1):
            u=p+(q-p)*i/n;e_=i in(0,n);B(.04 if e_ else .013,1.05 if e_ else .92,.04 if e_ else .013,(u[0],y+(.52 if e_ else .56),u[1]),'black')
    for s in(-1,1):rail((s*(X-.06),ze-.13),(s*1.02,ze-.13))
    # the courtyard behind: a stone edge, two steps to the garden, a wellhead
    B(2*X+.01,.10,.30,(0,-.045,-9.45),ST);B(2*X+.01,-GY,.06,(0,GY/2-.02,-9.57),'traver');t.steps(-1.1,1.1,-9.6,-1,1,ST)
    for s in(-1,1):rail((s*(X-.06),-9.50),(s*1.2,-9.50));rail((s*(X-.06),ZB-.06),(s*(X-.06),-9.50))
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    for r,q in enumerate(RMS):
        if r in OUT or q[0] in('mech','boat'):continue
        x0,x1,z0,z1=q[2:6]
        for w in range(4):
            al=w in(0,2);x,hi=(x0,x1) if al else (z0,z1)
            for p,k in sorted(cuts.get((r,w),[]))+[(hi,hi)]:
                if p-x>.02:put(r,w,p-x,.18,.02,(x+p)/2,.09,.01);put(r,w,p-x,.03,.03,(x+p)/2,.195,.015)
                x=k
    # beams under the ceilings of the ground floor and the grand hall, as painted timber was laid there
    for r in(0,1,4,7,8,11):
        q=RMS[r];x0,x1,z0,z1=q[2:6];yt=Y0[r]+HH[r];big=r>6;n=round((z1-z0)/(.62 if big else .74));m=g(r,'walnut')
        for i in range(n):z=z0+(z1-z0)*(i+.5)/n;vic.bx(m,'walnut',x1-x0-.01,.13 if big else .15,.10 if big else .13,((x0+x1)/2,yt-.065 if big else yt-.075,z))
REG=dict(n='Venetian canal house',model='Venetian canal house',style='Venetian',look=7,after='montr',heat='rad()',tp="[('bt_porc','#f4efe4')]",ent=['quay',0,8.0,0],
 note='In a Venetian house one long hall runs from the front to the back on every floor, with the rooms on both sides. Downstairs it was for boats and goods. The family lived one floor up, where it was dry, light and airy.',
 hs=dict(sky='sky2',yr=1460,sz='Extra large',d='A rose-colored front with pointed windows and a stone balcony, right on a small canal with its own bridge. Water hall and boat store below, a grand hall with glass chandeliers above, three bedrooms at the top and a courtyard behind.'),
 lot="""n='Venetian canal house',D=22.0,gy=.45,dx=7.1,px=0,front=(0,13.0),drive=(3.4,1.5),ground='lawn',yard='venez',lab=12.6,letter='mblack',
  body=[(-4.74,4.74,-6.64,6.64)],flat=[(-4.74,4.74,6.6,8.72),(-4.74,4.74,-9.6,-6.6)],step=[(-.80,.80,11.45,12.95,.50,-.45),(-.80,.80,9.95,11.46,.50,.501),(-.80,.80,8.68,9.96,0,.50),(-1.1,1.1,-10.2,-9.6,-.45,0)],
  low=[(-4.74,-1.0,8.52,8.72,0,1.05),(1.0,4.74,8.52,8.72,0,1.05),(-1.0,-.80,8.6,13.0,-.45,1.5),(.80,1.0,8.6,13.0,-.45,1.5),(-4.74,-1.2,-9.56,-9.44,0,1.05),(1.2,4.74,-9.56,-9.44,0,1.05),(-4.74,-4.62,-9.6,-6.6,0,1.05),(4.62,4.74,-9.6,-6.6,0,1.05)],
  path=[(0,10.6),(0,8.0),(0,6.0)],back=[(0,-11.2),(0,-8.8),(0,-6.0)],wstep=[(-1.1,1.1,8.6,13.1),(-1.2,1.2,-10.4,-9.5)],edge=[(-4.74,4.74,-9.6,8.72)],
  lamps=[(-1.14,6.9,1.9,.65),(1.14,6.9,1.9,.65)],park=[('car_hatch',7.1,.4,'#b8c4c0',0,.0)]""",
 yard="('bistro',-2.9,-8.2,0),('foch',-3.65,-8.2,-P/2),('foch',-2.15,-8.2,P/2),('potcl',4.0,-7.3,0),('potcl',-4.0,7.2,0),('potcl',4.0,7.2,0)")
