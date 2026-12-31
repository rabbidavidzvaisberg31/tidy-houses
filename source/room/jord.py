"""A one-room farmhouse of rough stone from the highlands of Jordan, early 1900s: two broad arches carry a flat roof of poles, reeds and earth; the family lives on a raised floor, the work is done on the lower one by the door. A kitchen, a bathroom and a storeroom were added later. Our own design in the manner of the time."""
import numpy as np,make as K,vic
from math import pi,sqrt,atan2,hypot
from ext import *
from arches import fill
EAR=(.60,.50,.38);STO=(.56,.50,.41);G=0;GY=-.15;UP=.38;RY=3.52;H1=3.18;TH=.46   # the walls grow outward by TH here, in this file (thick.py OWN)
R=lambda i,n,x0,x1,z0,z1,fc,yaw,y=G,h=H1:(i,n,x0,x1,z0,z1,fc,yaw,y,h)
XA,XM,XL,XB,XC=-4.3,.62,3.3,3.46,6.3;ZA=-6.0;ZT=.62
ROOMS=[R('low','Lower floor by the door',XM,XL,ZA,0,STO,pi),R('high','Raised living floor',XA,XM-.16,ZA,0,EAR,pi/2,UP,H1-UP),R('kit','Kitchen',XB,XC,ZA,-2.9,STO,-.6,G,2.6),R('bath','Bathroom',XB,XC,-2.74,-.90,STO,-.3,G,2.6),R('store','Storeroom',XB,XC,-.74,3.0,STO,pi,G,2.6),
 R('court','Walled yard',XA,XL,.16,6.6,STO,pi,G,3.0),R('roof','Roof',XA+.02,XL-.02,ZA+.02,ZT,EAR,.2,RY,2.4)]
IX={q[0]:i for i,q in enumerate(ROOMS)};EXT=IX['court'];d=lambda a,b,p,q,h:(IX[a],IX[b],p,q,h);w_=lambda r,w,a,b,lo,hi:(IX[r],w,a,b,lo,hi,1)
SX0,SX1,SZ1,NT=XA+.02,XA+.98,5.4,17;AR=[-1.98]   # the second arch stands inside the raised room
PLAN=dict(H=H1,tx=.085,u0=.73,hdri='je_gray_park',style='jord',rail='black',midrail=False,ground=1,gy=GY,lot=[1,0,11,11],path=[0,0,10],foot=[1,-.3,6.6,7.2],rooms=ROOMS,
 win=[w_('high',2,-2.75,-2.1,.55,1.55),w_('high',2,-1.15,-.5,.55,1.55),w_('high',0,-3.0,-2.45,.75,1.55),w_('high',0,-1.0,-.4,.75,1.55),w_('low',0,1.65,2.25,1.90,2.50),w_('kit',3,-5.1,-4.2,1.02,1.95),w_('bath',3,-2.0,-1.5,1.35,1.95),w_('store',3,.9,1.5,1.35,1.95)],
 doors=[d('low','high',-5.55,-.45,2.92),d('low','court',1.0,1.95,2.05),d('low','kit',-4.4,-3.5,2.05),d('low','bath',-2.2,-1.35,2.05),d('store','court',1.5,2.4,2.0)],
 way=[],out={EXT:(5,),EXT+1:(5,)},bare=[],sky=[],stairs=[dict(a=EXT,b=EXT+1,x0=SX0,x1=SX1,z0=ZT,z1=SZ1,ax=1,s=-1,n=NT,well=[SX0,SX1,ZT,SZ1],own=1,lo=2,mt='black')])
X0,X1,XW,X2=XA-.14-TH,XB-.02,XB-.14-TH,XC+.14+TH;ZB,ZF,ZS=ZA-.14-TH,.14+TH,3.14+TH;RT=RY+.50;RK=2.92;KT=RK+.26;I=.30
sh=lambda L:[(w,a,b,lo,hi,at+(TH if w>1 else -TH)) for w,a,b,lo,hi,at in L]
def planes(PL,wins,doors):
    s=Shell(PL,sh(wins),sh(doors),EXT);W=s.wall;fl=lambda x0,x1,z0,z1,y:s.PL.append((EXT,22,(x0,y,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(0,1,0),COL[2],[]))
    W(2,0,X0,X1,GY,RT,ZF);W(0,0,X0,X1,GY,RT,ZB);W(1,0,ZB,ZF,GY,RT,X0);W(3,0,ZB,ZF,RK-.05,RT,X1)
    W(0,1,X1,X2,GY,KT,ZB);W(3,1,ZB,ZS,GY,KT,X2);W(2,1,XW,X2,GY,KT,ZS);W(1,1,ZF,ZS,GY,KT,XW)
    fl(X0+I,X1-I,ZB+I,ZF-I,RY-.01);fl(X1,X2-I,ZB+I,ZF,RK);fl(XW+I,X2-I,ZF,ZS-I,RK);fl(SX0-.05,SX1+.05,ZF-I-.01,ZT,RY-.004)
    W(2,0,X0+I,X1-I,RY-.02,RT,ZB+I);W(3,0,ZB+I,ZF-I,RY-.02,RT,X0+I);W(1,0,ZB+I,ZF-I,RY-.02,RT,X1-I);W(0,0,SX1+.18,X1-I,RY-.02,RT,ZF-I)
    W(2,1,X1,X2-I,RK-.02,KT,ZB+I);W(1,1,ZB+I,ZS-I,RK-.02,KT,X2-I);W(0,1,XW+I,X2-I,RK-.02,KT,ZS-I);W(3,1,ZF,ZS-I,RK-.02,KT,XW+I);W(2,0,XW,X1,RK-.02,RT,ZF)
def quoins(B,x,z,y0,y1,sx,sz,mat='limest#e9d6b0'):   # long and short corner stones
    y=y0;i=0
    while y<y1-.08:
        h=min(.30,y1-y);a,b=(.46,.24) if i%2 else (.24,.46);B(a,h-.012,.035,(x-sx*a/2+sx*.012,y+h/2,z+sz*.008),mat);B(.035,h-.012,b,(x+sx*.008,y+h/2,z-sz*b/2+sz*.012),mat);y+=h;i+=1
def outside(g,wins,doors,glass):
    t=Trim(g,EXT,GY);B,bar=t.B,t.bar;ST='limest#e9d6b0';SF='limest#cfb88c';WD='oak#8a6a4a';BL='gloss#6f9da5'
    wins,doors=sh(wins),sh(doors);G0=glass;glass=[]
    for w,a,b,lo,hi,at in wins:   # small openings: a stone sill, one long stone on top, shutters painted blue, flat iron bars
        c=(a+b)/2;t.sash(glass,w,a,b,lo,hi,at,1)
        for u in(a+.02,b-.02,c):bar(w,u,(lo+hi)/2,at,-.07,.04,hi-lo,.035,BL)
        for y in(lo+.02,hi-.02):bar(w,c,y,at,-.07,b-a,.04,.035,BL)
        bar(w,c,hi+.11,at,.012,b-a+.44,.22,.05,ST);bar(w,c,lo-.04,at,.03,b-a+.16,.08,.12,ST)
        for u in np.linspace(a+.08,b-.08,4):bar(w,u,(lo+hi)/2,at,.0,.014,hi-lo,.014,'black')
        if w in(2,0) and lo<1.1:
            for e in(-1,1):   # open shutters
                u=(a if e<0 else b)+e*((b-a)/4+.03);bar(w,u,(lo+hi)/2,at,.03,(b-a)/2-.01,hi-lo,.03,BL);[bar(w,u,y,at,.05,(b-a)/2-.03,.06,.02,BL) for y in(lo+.14,hi-.14)]
    for w,a,b,lo,hi,at in doors:
        c=(a+b)/2;bar(w,c,lo-.021,at,-.07,b-a+.02,.05,.18,SF);bar(w,c,hi+.15,at,.015,b-a+.60,.30,.06,ST)
        for u in(a-.10,b+.10):
            for k in range(6):h=(hi-lo)/6;bar(w,u+(.04 if k%2 else 0)*(1 if u>c else -1),lo+h*(k+.5),at,.012,.20+.08*(k%2),h-.012,.05,ST)
        if hi>2.02:   # a small round-headed stone over the house door, plain
            for i in range(9):q=pi*(i+.5)/9;bar(w,c+.56*np.cos(q),hi+.30+.56*np.sin(q)*.62,at,.012,.15,.20,.045,ST,rz=q-pi/2)
    for x,z,y1,sx,sz in((X0,ZF,RT,-1,1),(X0,ZB,RT,-1,-1),(X2,ZB,KT,1,-1),(X2,ZS,KT,1,1),(XW,ZS,KT,-1,1)):quoins(B,x,z,GY,y1,sx,sz)
    k=I/2;cap=lambda al,a,b,at,y,w=I+.10:B(*((b-a,.06,w) if al else (w,.06,b-a)),((a+b)/2,y+.025,at) if al else (at,y+.025,(a+b)/2),ST)
    for al,a,b,at,y in((1,X0-.03,X1+.03,ZB+k,RT),(1,SX1+.18,X1+.03,ZF-k,RT),(0,ZB,ZF,X0+k,RT),(0,ZB,ZF,X1-k,RT),(1,X1,X2+.03,ZB+k,KT),(0,ZB,ZS,X2-k,KT),(1,XW-.03,X2+.03,ZS-k,KT),(0,ZF,ZS,XW+k,KT)):cap(al,a,b,at,y)
    # the ends of the roof poles show in a row under the roof edge
    for z,s_ in((ZF,1),(ZB,-1)):
        for i in range(2 if s_>0 else 0,16):
            x=X0+.45+(X1-X0-.9)*i/15;P,F,U_=K.lathe([(0,0),(.052,0),(.052,.20),(0,.20)],8);g(EXT,WD).add(WD,np.stack([x+P[:,0],3.34+P[:,2]*-1,z+s_*(P[:,1]-.02)],1),F if s_<0 else F[:,::-1],U_)
    for al,a,b,at in((1,X0+k,X1-k,ZB+k),(1,SX1+.30,X1-k,ZF-k),(0,ZB+k,ZF-k,X0+k),(0,ZB+k,ZF-k,X1-k)):   # an iron rail on top of the low roof wall
        for y in(RT+.30,RT+.56):B(*((b-a,.035,.035) if al else (.035,.035,b-a)),((a+b)/2,y,at) if al else (at,y,(a+b)/2),'black')
        m_=max(2,round((b-a)/1.5))
        for i in range(m_+1):u=a+(b-a)*i/m_;B(.035,.56,.035,(u,RT+.30,at) if al else (at,RT+.30,u),'black')
    # stone spouts keep the rain off the wall
    for u,at,y,s_ in((1.2,ZF,RY+.02,1),(-2.0,ZB,RY+.02,-1),(2.4,ZB,RY+.02,-1),(4.9,ZB,RK+.03,-1),(4.9,ZS,RK+.03,1)):B(.16,.05,.44,(u,y,at+s_*.22),ST);[B(.04,.09,.44,(u+e*.07,y+.045,at+s_*.22),ST) for e in(-1,1)]
    # the stair: solid stone against the yard wall, and a wall as rail on the open side, stepping with it
    n=NT+1;ri=RY/n;td=(SZ1-ZT)/NT;w=SX1-SX0
    for i in range(NT):
        y=ri*(i+1);zc=SZ1-td*(i+.5);B(w,y-.05,td+.002,(SX0+w/2,(y-.05)/2,zc),ST);B(w+.04,.05,td+.03,(SX0+w/2,y-.025,zc+.015),SF)
    z=SZ1-.02
    for i in range(0,NT,3):   # rail wall in steps of three treads
        a=SZ1-td*i;b=max(ZT,a-td*3);y=ri*(min(i+3,NT))+.90;B(.16,y,a-b-.004,(SX1+.10,y/2,(a+b)/2),ST);B(.22,.05,a-b+.04,(SX1+.10,y+.02,(a+b)/2),SF);y>1.8 and (B(.26,y-1.7,a-b-.004,(XA-.16,(y+1.7)/2,(a+b)/2),ST),B(.34,.05,a-b+.04,(XA-.16,y+.02,(a+b)/2),SF))
    # the wall round the yard: rough courses, a gate of old boards
    Y1=1.75;zo=6.6+.12;gx=(1.05,2.25)
    def fence(al,a,b,at):
        L=b-a;n=max(1,round(L/.55));P_=lambda u,y:(u,y,at) if al else (at,y,u);r=np.random.RandomState(int(abs(a*17+at*5)*10)%9999)
        B(*((L,Y1-GY,.26) if al else (.26,Y1-GY,L)),P_((a+b)/2,(Y1+GY)/2),SF)
        ys=np.linspace(GY,Y1,8)
        for j in range(7):
            e=np.sort(np.r_[a,b,np.clip(np.linspace(a,b,n+1)[1:-1]+r.uniform(-.12,.12,n-1)+(.2 if j%2 else 0),a+.1,b-.1)]) if n>1 else np.array([a,b])
            for u,v in zip(e[:-1],e[1:]):
                if v-u<.06:continue
                dd=.30+r.uniform(0,.05);B(*((v-u-.02,ys[1]-ys[0]-.02,dd) if al else (dd,ys[1]-ys[0]-.02,v-u-.02)),P_((u+v)/2,(ys[j]+ys[j+1])/2),(ST,SF,'limest#dcc59a')[int(r.randint(3))])
        B(*((L+.04,.07,.42) if al else (.42,.07,L+.04)),P_((a+b)/2,Y1+.03),ST)
    fence(1,XA-.30,gx[0],zo+.02);fence(1,gx[1],XL+.30,zo+.02);fence(0,ZF+.02,6.58,XA-.16);fence(0,ZS+.02,6.58,XL+.16)
    for x in gx:B(.34,2.15,.44,(x+(-.17 if x==gx[0] else .17),1.0,zo+.02),ST);B(.42,.08,.52,(x+(-.17 if x==gx[0] else .17),2.11,zo+.02),SF)
    for i in range(5):B(.035,1.70,.215,(gx[0]+.03,.90,zo-.16-.115-.225*i),BL)   # the gate stands open, folded back into the yard
    for y in(.35,1.45):B(.03,.10,1.12,(gx[0]+.062,y,zo-.16-.56),BL)
    B(1.22,.16,.80,(1.65,-.075,6.98),SF)   # the worn stone under the gate
    # the arbor: four crooked poles, thinner ones across
    for x in(-2.2,XL-.35):
        for z in(3.3,5.9):K_=K.lathe([(0,0),(.065,0),(.055,2.42),(0,2.42)],9);g(EXT,WD).add(WD,K_[0]+np.array([x,0,z]),K_[1],K_[2])
    for x in(-2.2,XL-.35):B(.10,.09,3.2,(x,2.46,4.6),WD)
    for i in range(8):B(XL-.35+2.2+.7,.055,.06,((XL-.35-2.2)/2,2.53,3.15+.415*i),WD)
    # a small dome of clay for the bread oven, in the corner by the wall
    t.lathe([(0,0),(.52,0),(.52,.10),(.50,.34),(.40,.56),(.24,.68),(.10,.71),(0,.71)],(2.62,0,5.75),16,'terra');B(.30,.30,.16,(2.18,.20,5.62),'black')
    G0+=[(w,a,b,lo,hi,at-(TH if w>1 else -TH)) for w,a,b,lo,hi,at in glass]   # house.py brings the panes forward itself
def inside(put,g,RMS,OUT,Y0,HH,cuts):
    WD='oak#7a5a3c';LT='limest';SF='limest#d8c49c'
    def arch(x,r0,r1,w):   # a wide, low arch of cut stone across the room, its feet standing out from the walls
        a,b=ZA,0.;ft=.50;hi=H1-.13;ys=1.12;c=(a+b)/2;R_=(b-a)/2-ft;rise=hi-.24-ys;f=lambda u:ys+rise*np.sqrt(max(1-((u-c)/R_)**2,0))**.86
        m=g(r0,LT)
        for z0,z1 in((a,a+ft),(b-ft,b)):
            y0=0.;n=5
            for k in range(n):h=(ys+.0-y0)/n;vic.bx(m,LT,w+(.05 if k==n-1 else 0),h-.008,z1-z0,(x,y0+h*(k+.5),(z0+z1)/2))
            vic.bx(g(r0,'plast'),'plast',w-.02,hi-ys+.02,z1-z0-.002,(x,(hi+ys)/2,(z0+z1)/2))
        fill(g(r0,'plast'),'plast',False,x+w/2-.02,x-w/2+.02,a+ft-.004,b-ft+.004,hi,lambda u:f(u)+.02,26)
        n=17;q=np.linspace(0,pi,n+1)   # the wedge stones
        for i in range(n):
            z_=[c-R_*np.cos(v) for v in q[i:i+2]];y_=[f(v) for v in z_];cz,cy=sum(z_)/2,sum(y_)/2;an=atan2(y_[1]-y_[0],z_[1]-z_[0]);L=hypot(z_[1]-z_[0],y_[1]-y_[0]);vic.bx(m,LT,w,.25,L-.004,(x,cy+.115*np.cos(an),cz-.115*np.sin(an)),rx=-an)
        vic.bx(m,LT,w+.02,.14,b-a,(x,hi+.055,c))
    arch(XM-.08,IX['low'],0,.42);arch(AR[0],IX['high'],0,.42)
    # the ceiling: poles from arch to arch, reeds over them, dark with age
    for r,x0,x1 in((IX['low'],XM,XL),(IX['high'],AR[0],XM-.16),(IX['high'],XA,AR[0])):
        m=g((r,4),WD)
        for i in range(12):
            z=ZA+.25+(5.5)*i/11;rr=.052+.012*((i*7)%3);P,F,U_=K.lathe([(0,0),(rr,0),(rr*.86,x1-x0),(0,x1-x0)],8);m.add(WD,np.stack([x0+P[:,1],H1-.055+P[:,0],z+P[:,2]],1),F[:,::-1],U_)
    # the edge of the raised floor: one long worn step
    vic.bx(g(IX['low'],LT),LT,.22,UP+.012,5.1,(XM-.055,(UP+.012)/2,-3.0));vic.bx(g(IX['low'],SF),SF,.36,.19,1.3,(XM+.22,.095,-1.6))
PV={'ext.0':(.80,.70,.54),'ext.1':(.82,.72,.58),'ext.2':(.66,.55,.41)}
REG=dict(n='One-room stone farmhouse',model='Stone farmhouse, Jordan',style='Jordan highlands',look=1,after='persi',heat="one(('je_htr',None))",tp="[('bt_hold',None)]",ent=['court',1.6,5.7,0],
 note='Highlands of Jordan, early 1900s: one room, two stone arches and a roof of earth.',
 hs=dict(sky='sky2',yr=1910,sz='Small',r0=0,d='One room of rough stone under two broad arches. The family lived on the raised floor and worked on the lower one, by the door. A small kitchen, a bathroom and a storeroom came later, and stone steps lead up to the flat roof.',f='SML'),
 lot="""n='One-room stone farmhouse',D=15.2,gy=.15,dx=6.6,px=1.65,front=(1.65,6.8),drive=(4.3,1.4),ground='desert',yard='jord',lab=9.6,letter='mblue',
  body=[(3.44,6.9,-6.6,3.6),(2.86,3.5,.6,3.6)],flat=[(-4.3,3.3,.16,6.9)],step=[(-4.28,-3.22,.6,5.45,3.52,.0),(-4.4,2.95,-6.1,.62,3.52,3.52)],low=[(-4.9,3.44,-6.6,.6,0,3.48),(-4.9,-4.6,-6.6,.6,3.5,4.6),(3.14,3.44,-6.6,.6,3.5,4.6),(-4.9,3.44,-6.6,-6.3,3.5,4.6),(-3.14,3.44,.3,.6,3.5,4.6),(-4.9,-4.32,.3,.6,3.5,4.6),(-3.3,-3.12,.6,2.1,0,4.4),(-3.3,-3.12,2.1,3.8,0,3.2),(-3.3,-3.12,3.8,5.4,0,1.9),(-4.6,-4.34,.6,2.1,0,4.4),(-4.6,-4.34,2.1,3.8,0,3.2),(-4.7,.90,6.6,6.95,0,1.8),(2.40,3.75,6.6,6.95,0,1.8),(-4.7,-4.33,.6,6.9,0,1.8),(3.3,3.75,3.6,6.9,0,1.8),(2.1,3.1,5.25,6.3,0,.75)],wstep=[],path=[(1.65,6.9)],back=[(1.65,7.6),(-6.6,7.4),(-6.6,-8.6),(0,-9.6)],edge=[(-4.95,3.7,-6.66,6.95),(3.4,6.95,-6.66,3.66)],
  lamps=[(1.5,2.5,.7,.8),(3.0,2.3,1.9,.6)],park=[]""",
 yard="")
