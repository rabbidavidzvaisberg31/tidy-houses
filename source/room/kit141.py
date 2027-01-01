"""Things the testers missed: for moving about on wheels or with a stick, for pets, and a few everyday things for children. Plain designs of our own."""
from math import pi,sin,cos,hypot,atan2,sqrt
import numpy as np
_v=open(__file__.replace('kit2.py','kit133.py')).read();exec(_v[_v.index('from math'):_v.index('K133=')]);exec(_v[_v.index('def rod('):_v.index('def ger(')])
_v=open(__file__.replace('kit2.py','kit136.py')).read();exec(_v[_v.index('_1=['):_v.index('# ---- games on a table')])
from math import sqrt
K141=len(KIT12);W1=(.93,.93,.93);DK=(.05,.05,.055);GY=(.42,.43,.45);RB=(.028,.028,.03);ST=(.78,.79,.80);WH=(.90,.90,.88)
_fr=['#3d6fa8','#a83232','#2b2c2e','#3f7f5c','#7a4a8c','#e0a52e'];_cl=['#8f9aa3','#b98b7a','#6f8f86','#c9b48f','#54606e','#a85f5a']
def wheel(R,t,n=16,rim=0,C=RB):   # a wheel that faces z
    o=M();ring(o,'matte',R-t,t,(0,0,0),C,44,pi/2,10);ring(o,'steel',R-2.3*t,t*.45,(0,0,0),ST,40,pi/2,6);cZ(o,'steel',R*.10,t*3.4,0,0,0,ST,n=16)
    for k in range(n):a=2*pi*k/n;rod(o,'steel',(R*.07*cos(a+.5),R*.07*sin(a+.5),(-1)**k*t*1.1),((R-2.4*t)*cos(a),(R-2.4*t)*sin(a),0),max(.0014,t*.10),ST,5)
    if rim:ring(o,'steel',R*.88,.009,(0,0,rim),ST,40,pi/2,8)
    return o
def side(m,o,x,y,z,s=1):m.merge(o,(x,y,z),pi/2*s);return m   # the same wheel turned to roll forward
def caster(m,x,z,r=.06,w=.014,C=RB,top=.16,mat='steel'):
    o=M();cZ(o,'matte',r,w*2,0,0,0,C,n=24);cZ(o,'steel',r*.55,w*2.1,0,0,0,ST,n=20);side(m,o,x,r,z)
    for s in(-1,1):rod(m,mat,(x+s*(w+.006),r,z),(x+s*(w+.006),r*2+.012,z+.02),.005,ST,6)
    b_(m,mat,w*2+.02,.008,.03,x,r*2+.014,z+.02,ST,.002);rod(m,mat,(x,r*2+.01,z+.02),(x,top,z+.02),.010,ST,8)
def whl():   # a light everyday wheelchair: two big wheels with hand rims, two small ones in front
    m=M();W=.42;sy=.49;F='paint'
    for s in(-1,1):
        x=s*W/2;side(m,wheel(.305,.012,20,.040*1),s*.285,.305,-.14,s)
        T(m,F,[(x,.93,-.30),(x,.80,-.245),(x,sy,-.215),(x,.25,-.20)],.012,10,W1,k=1);T(m,F,[(x,.93,-.30),(x,.945,-.36),(x,.945,-.43)],.012,10,W1,k=1);T(m,'matte',[(x,.945,-.36),(x,.945,-.455)],.017,10,RB)
        T(m,F,[(x,sy,-.215),(x,sy,.16),(x*.99,sy-.03,.235),(x*.92,.28,.285),(x*.88,.13,.31)],.012,10,W1,k=1);T(m,F,[(x,.25,-.20),(x,.25,.10),(x,sy,.13)],.011,8,W1,k=1)
        caster(m,s*.20,.16,.062,.014,top=.26);rod(m,F,(x,.305,-.14),(s*.285,.305,-.14),.014,ST,8)
        b_(m,'plas',.016,.22,.34,s*(W/2+.026),sy+.10,-.03,DK,.008);b_(m,'matte',.050,.028,.27,s*(W/2+.026),sy+.222,.0,RB,.012)
    for u in(1,-1):rod(m,F,(-W/2*u,.44,-.16),(W/2*u,.27,-.16+.0),.009,W1,8)
    rod(m,F,(-W/2,.25,-.12),(W/2,.25,-.12),.010,W1,8);rod(m,F,(-W*.44,.13,.31),(W*.44,.13,.31),.010,W1,8);b_(m,'plas',W*.84,.014,.15,0,.135,.345,DK,.006)
    BW(m,'cotton',W-.01,.055,.41,(0,sy+.032,-.005),(.11,.115,.13),r=.022,seg=5,puff=.012)
    b=M();BW(b,'cotton',W-.015,.40,.030,(0,.20,0),(.11,.115,.13),r=.014,seg=5,puff=.010);m.merge(b,(0,sy+.05,-.225),0,1,-.14)
    return m
def pwr():   # a power chair: a tilting seat on a base with six wheels, steered with a small stick
    m=M();BW(m,'paint',.36,.20,.56,(0,.24,-.02),W1,r=.06,seg=5);BW(m,'plas',.30,.05,.44,(0,.355,-.02),DK,r=.02)
    for s in(-1,1):
        o=M();cZ(o,'matte',.178,.075,0,0,0,RB,n=40);ring(o,'matte',.165,.018,(0,0,.028),RB,40,pi/2,8);cZ(o,'gloss',.105,.084,0,0,0,(.55,.56,.58),n=30)
        for k in range(5):a=k*2*pi/5;cZ(o,'matte',.021,.0855,.066*cos(a),.066*sin(a),0,DK,n=12)
        side(m,o,s*.255,.178,-.02,s);caster(m,s*.20,.29,.072,.020,top=.24);caster(m,s*.20,-.36,.072,.020,top=.24);BW(m,'paint',.10,.055,.42,(s*.24,.385,-.02),W1,r=.022)
    cY(m,'steel',.045,.10,0,.37,-.03,ST,.045,20);b_(m,'matte',.40,.022,.42,0,.478,0,DK,.008);BW(m,'leather',.47,.085,.48,(0,.53,.01),(.10,.10,.115),r=.035,seg=6,puff=.016)
    b=M();BW(b,'leather',.45,.56,.075,(0,.28,0),(.10,.10,.115),r=.035,seg=6,puff=.018);BW(b,'leather',.25,.14,.07,(0,.69,.012),(.10,.10,.115),r=.030,seg=5,puff=.012);rod(b,'steel',(0,.54,-.03),(0,.66,-.01),.010,ST,8);b_(b,'plas',.40,.48,.02,0,.27,-.045,DK,.008);m.merge(b,(0,.56,-.235),0,1,-.16)
    for s in(-1,1):
        rod(m,'steel',(s*.25,.50,-.20),(s*.27,.74,-.215),.011,ST,8);BW(m,'leather',.075,.040,.33,(s*.275,.755,-.05),(.07,.07,.08),r=.018,seg=4)
        rod(m,'steel',(s*.11,.47,.21),(s*.11,.17,.36),.011,ST,8);b_(m,'plas',.17,.014,.25,s*.095,.155,.43,DK,.006)
    BW(m,'plas',.062,.045,.10,(.275,.79,.155),DK,r=.016);cY(m,'matte',.016,.012,.275,.812,.165,DK,.010,16);rod(m,'matte',(.275,.82,.165),(.275,.862,.168),.0045,RB,8);S(m,'matte',.012,(.275,.868,.168),RB,1,12);b_(m,'glow',.030,.002,.012,.275,.8135,.128,(.35,.95,.55),0)
    return m
def rmp():   # a ramp with a flat landing at the top, curbs and rails on both sides; rises 30 cm over 3.6 m
    m=M();L_=3.6;H=.30;W=1.06;z0=L_/2+.75-.0;P=1.5;zt=-z0+P;n=24
    a=atan2(H,L_);hy=hypot(H,L_);o=M()
    for i in range(n):b_(o,'oak',W,.028,hy/n-.008,0,-.014,hy/2-hy*(i+.5)/n,(.50,.37,.24),.004)
    for k in range(9):b_(o,'matte',W-.10,.003,.030,0,.0015,hy/2-hy*(k+.5)/9,(.16,.16,.16),0)
    for s in(-1,1):b_(o,'oak',.045,.12,hy,s*(W/2+.0),.04,0,(.44,.31,.19),.006);b_(o,'oak',.045,.14,hy*.55,s*(W/2-.03),-.10,-hy*.215,(.40,.28,.17),.006) if 0 else None
    m.merge(o,(0,H/2+.0,zt+L_/2),0,1,a)
    for i in range(10):b_(m,'oak',W,.028,P/10-.008,0,H-.014,-z0+P*(i+.5)/10,(.50,.37,.24),.004)
    for s in(-1,1):
        b_(m,'oak',.045,.12,P,s*W/2,H+.04,-z0+P/2,(.44,.31,.19),.006);x=s*(W/2+.045);Z=[-z0+.06,-z0+P-.04]+[zt+L_*k/3-(.05 if k==3 else 0) for k in(1,2,3)]
        g=lambda z:H if z<=zt else H*(1-(z-zt)/L_)
        for z in Z:b_(m,'oak',.07,.98+g(z),.07,x,(.98+g(z))/2,z,(.44,.31,.19),.008)
        for h,r in((.88,.019),(.60,.016)):T(m,'steel',[(x-s*.055,g(z)+h,z) for z in(-z0+.02,zt,zt+L_*.5,zt+L_-.02)]+([(x-s*.055,h-.10,zt+L_+.12)] if h>.8 else []),r,10,ST)
        for z in Z:
            for h in(.88,.60):rod(m,'steel',(x-s*.02,g(z)+h-.03,z),(x-s*.055,g(z)+h-.016,z),.007,ST,6)
    for z in(-z0+P-.03,-z0+P/2):b_(m,'oak',W,.10,.05,0,H-.078,z,(.40,.28,.17),.005)
    return m
def bar_(m,P,r=.017,C=ST):
    T(m,'steel',P,r,12,C,k=0)
def gbr(l=.80):   # a straight grab bar with a grip that is not slippery
    m=M()
    for s in(-1,1):x=s*l/2;cZ(m,'steel',.042,.010,x,0,.005,ST,n=28);T(m,'steel',[(x,0,.008),(x,0,.045),(x-s*.018,0,.066),(x-s*.05,0,.070)],.016,12,ST,k=1)
    rod(m,'steel',(-l/2+.045,0,.070),(l/2-.045,0,.070),.016,ST,14)
    for k in range(13):ring(m,'steel',.0162,.0012,(-l*.24+l*.48*k/12,0,.070),(.66,.67,.68),16,0,5) if 0 else None
    o=M();cY(o,'matte',.0172,l*.46,0,-l*.23,0,(.30,.31,.33),.0172,16);m.merge(o,(0,0,.070),0,1,0,pi/2);return m
def gbf():   # a fold-down rail for beside the toilet, shown down
    m=M();b_(m,'steel',.10,.24,.012,0,.02,.006,ST,.004)
    T(m,'steel',[(0,.08,.012),(0,.08,.10),(0,.08,.62),(0,.06,.70),(0,0,.72),(0,-.06,.70),(0,-.08,.62),(0,-.08,.10),(0,-.08,.012)],.016,12,ST,k=0);rod(m,'matte',(0,.08,.36),(0,.08,.60),.0185,(.30,.31,.33),14);cX(m,'steel',.022,.05,0,.08,.03,ST,n=16);cX(m,'steel',.022,.05,0,-.08,.03,ST,n=16)
    return m
def shb():   # a shower bench with a back and arms
    m=M();BW(m,'plas',.50,.035,.33,(0,.445,0),WH,r=.016,seg=5)
    for i in range(7):b_(m,'plas',.30,.003,.010,0,.4635,-.11+.037*i,(.72,.74,.75),.001)
    for s in(-1,1):
        for z in(-1,1):rod(m,'alu',(s*.20,.43,z*.13),(s*.245,.02,z*.175),.0125,ST,12);cY(m,'matte',.022,.035,s*.246,0,z*.176,(.30,.31,.33),.016,16)
        T(m,'alu',[(s*.245,.44,-.10),(s*.262,.62,-.10),(s*.262,.655,-.06),(s*.262,.655,.08),(s*.262,.62,.12),(s*.245,.44,.12)],.011,10,ST,k=0);rod(m,'matte',(s*.262,.656,-.07),(s*.262,.656,.09),.0165,(.55,.60,.64),12)
    for s in(-1,1):rod(m,'alu',(s*.15,.43,-.15),(s*.15,.80,-.20),.011,ST,10)
    b=M();BW(b,'plas',.40,.17,.022,(0,0,0),WH,r=.010,seg=5);m.merge(b,(0,.755,-.185),0,1,-.13);return m
def tsr():   # a frame with arms and a raised seat that stands over a toilet
    m=M();rx,rz=.205,.235;y=.50
    T(m,'plas',[(.84*rx*cos(a),y,.84*rz*sin(a)) for a in np.linspace(pi/2+.30,pi/2+2*pi-.30,45)],.036,14,WH)
    for e in(-1,1):a=pi/2+.30*e;S(m,'plas',.036,(.84*rx*cos(a),y,.84*rz*sin(a)),WH,1,16)
    for s in(-1,1):
        for z in(-.20,.20):rod(m,'alu',(s*.27,.70,z),(s*.285,.02,z*1.1),.0125,ST,12);cY(m,'matte',.022,.035,s*.285,0,z*1.1,(.30,.31,.33),.016,16)
        T(m,'alu',[(s*.27,.68,-.20),(s*.27,.715,-.17),(s*.27,.72,.17),(s*.27,.68,.20)],.0125,10,ST,k=0);BW(m,'matte',.045,.030,.28,(s*.27,.735,0),(.30,.31,.33),r=.013,seg=4);rod(m,'alu',(s*.277,.42,-.20),(s*.277,.42,.20),.010,ST,8);rod(m,'alu',(s*.275,.46,-.06),(s*.175,.485,-.06),.010,ST,8);rod(m,'alu',(s*.275,.46,.06),(s*.175,.485,.06),.010,ST,8)
    rod(m,'alu',(-.28,.42,-.205),(.28,.42,-.205),.0115,ST,10);return m
def rol():   # a rollator: four wheels, hand brakes, a seat to rest on and a bag
    m=M()
    for s in(-1,1):
        x=s*.27;T(m,'paint',[(x,.10,.27),(x,.34,.20),(x,.62,.02),(x,.72,-.08)],.014,10,W1,k=1);T(m,'paint',[(x,.10,-.30),(x,.36,-.22),(x,.60,.04)],.014,10,W1,k=1);rod(m,'alu',(x,.70,-.06),(x,.88,-.155),.011,ST,10);T(m,'matte',[(x,.88,-.15),(x,.90,-.20),(x,.895,-.31)],.017,12,RB,k=1);T(m,'matte',[(x,.865,-.17),(x,.845,-.22),(x,.835,-.30)],.006,8,DK,k=1)
        for z in(.27,-.30):
            o=M();cZ(o,'matte',.10,.032,0,0,0,RB,n=36);cZ(o,'steel',.062,.034,0,0,0,(.60,.61,.63),n=24);side(m,o,x-s*.0,.10,z)
            for q in(-1,1):rod(m,'paint',(x+q*.022,.10,z),(x+q*.016,.215,z-(.03 if z>0 else -.03)),.007,W1,8)
        T(m,'matte',[(x,.84,-.22),(x+s*.03,.55,-.05),(x+s*.02,.22,-.27)],.003,5,DK,k=1)
    rod(m,'paint',(-.27,.50,.085),(.27,.50,.085),.011,W1,8);rod(m,'paint',(-.27,.44,-.13),(.27,.44,-.13),.011,W1,8)
    BW(m,'matte',.44,.030,.24,(0,.545,-.02),DK,r=.014,seg=4);BW(m,'cotton',.36,.19,.13,(0,.38,.135),(.13,.14,.16),r=.03,seg=5,puff=.012);T(m,'matte',[(-.27,.74,.0),(-.15,.79,.10),(0,.80,.13),(.15,.79,.10),(.27,.74,.0)],.016,10,RB,k=1)
    return m
def cru():   # a stand with two forearm crutches, a wooden cane and a folding white cane
    m=M();L(m,'matte',[(0,0),(.17,0),(.17,.015),(.05,.03),(0,.03)],C=DK,n=32);ring(m,'steel',.13,.008,(0,.42,0),ST,36);ring(m,'steel',.13,.008,(0,.10,0),ST,36)
    for k in range(4):a=k*pi/2+pi/4;rod(m,'steel',(.13*cos(a),.02,.13*sin(a)),(.13*cos(a),.42,.13*sin(a)),.005,ST,8)
    for s in(-1,1):
        o=M();cY(o,'matte',.017,.04,0,0,0,(.25,.25,.27),.013,14);rod(o,'paint',(0,.03,0),(0,.80,0),.0115,W1,12);b=M();rod(b,'paint',(0,0,0),(0,.24,0),.0105,W1,10);ring(b,'plas',.046,.008,(0,.235,.01),DK,26);ring(b,'plas',.046,.008,(0,.205,.01),DK,26);o.merge(b,(0,.79,0),0,1,-.30);T(o,'matte',[(0,.79,-.01),(0,.795,.05),(0,.79,.12)],.0155,12,RB);m.merge(o,(s*.075,.032,.02),s*.5,1,0,s*.035)
    o=M();cY(o,'matte',.014,.03,0,0,0,RB,.011,12);rod(o,'walnut',(0,.02,0),(0,.80,0),.0105,(.62,.40,.24),12);T(o,'walnut',[(0,.80,0),(0,.86,.01),(0,.885,.05),(0,.87,.10),(0,.83,.115)],.0115,12,(.62,.40,.24),k=1);m.merge(o,(0,.032,-.075),0,1,-.03)
    o=M();cY(o,'gloss',.013,.05,0,0,0,(.90,.90,.90),.010,12);rod(o,'gloss',(0,.05,0),(0,.22,0),.0075,(.62,.05,.04),10);rod(o,'gloss',(0,.22,0),(0,.98,0),.0075,(.92,.92,.92),10)
    for y in(.45,.70):cY(o,'gloss',.0095,.03,0,y,0,(.75,.75,.76),.0095,12)
    cY(o,'matte',.012,.20,0,.98,0,DK,.0135,14);T(o,'matte',[(0,1.18,0),(.03,1.17,.01),(.035,1.09,.02),(.008,1.12,.012)],.0025,5,DK,k=1);m.merge(o,(-.02,.032,.09),0,1,.02);return m
def snk():   # a washbasin with open space underneath, so a seat on wheels rolls in
    m=M();W=.68;D=.52;y=.80;n=40
    rx,rz=.235,.165;cz=.045
    def se(t,a,b,p=5):c,s=cos(t),sin(t);return(np.sign(c)*abs(c)**(2/p)*a,np.sign(s)*abs(s)**(2/p)*b)
    A=np.linspace(0,2*pi,n,endpoint=False);rr=[]
    for(a,b,h,p,z0) in((rx*.16,rz*.16,y-.118,2,cz),(rx*.62,rz*.60,y-.112,2.4,cz),(rx*.90,rz*.88,y-.070,2.8,cz),(rx,rz,y-.006,3,cz),(rx+.010,rz+.010,y,3,cz),(W/2-.012,D/2-.012,y,7,0),(W/2,D/2,y-.012,7,0),(W/2,D/2,y-.075,7,0),(W/2-.03,D/2-.03,y-.10,6,0),(rx*.95,rz*1.0,y-.145,3,cz),(rx*.30,rz*.30,y-.150,2,cz)):rr.append([(q[0],h,q[1]+z0) for q in(se(t,a,b,p) for t in A)])
    V=np.array(rr).reshape(-1,3);F=[]
    for i in range(len(rr)-1):
        for j in range(n):
            a,b=i*n+j,i*n+(j+1)%n;F+=[(a,a+n,b),(b,a+n,b+n)]
    k0=len(V);V=np.vstack([V,[(0,y-.120,cz),(0,y-.152,cz)]]);F+=[(k0,j,(j+1)%n) for j in range(n)]+[(k0+1,(len(rr)-1)*n+(j+1)%n,(len(rr)-1)*n+j) for j in range(n)];F=np.array(F)
    q=V[F];nn=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]);top=[i for i in range(len(F)) if 4*n*2<=i<5*n*2]
    if nn[top,1].mean()<0:F=F[:,::-1];nn=-nn
    N=np.zeros_like(V)
    for i in range(3):np.add.at(N,F[:,i],nn)
    N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;m.add('ceramic',V,F,np.zeros((len(V),2)),np.tile(WH,(len(V),1)),N)
    b_(m,'ceramic',W,.10,.022,0,y+.045,-D/2+.011,WH,.008);cY(m,'steel',.022,.004,0,y-.1165,cz,ST,.022,20)
    zt=-D/2+.075;cY(m,'steel',.027,.05,0,y,zt,ST,.024,24);T(m,'steel',[(0,y+.045,zt),(0,y+.12,zt+.005),(0,y+.145,zt+.06),(0,y+.125,zt+.125)],.012,12,ST,k=1);T(m,'steel',[(0,y+.14,zt-.0),(0,y+.155,zt+.02),(0,y+.165,zt+.15)],.007,8,ST,k=1)
    T(m,'steel',[(0,y-.15,cz),(0,y-.20,cz),(0,y-.215,cz-.05),(0,y-.215,-D/2+.0)],.018,12,ST,k=0)
    for s in(-1,1):b_(m,'steel',.03,.12,.20,s*.25,y-.15,-D/2+.10,ST,.004);cY(m,'steel',.016,y-.15,s*.25,0,-D/2+.035,ST,.016,16);cY(m,'steel',.032,.010,s*.25,0,-D/2+.035,ST,.030,20)   # slim legs against the wall: it stands by itself
    b_(m,'steel',.50,.022,.022,0,.16,-D/2+.035,ST,.004)
    return m
def bel():   # a doorbell that flashes as well as rings
    m=M();BW(m,'plas',.13,.19,.030,(0,0,.017),WH,r=.012,seg=5);o=M();S(o,'glow',.040,(0,0,0),(1,.97,.90),.35,22);m.merge(o,(0,.040,.033),0,1,pi/2);o=M();ring(o,'plas',.043,.005,(0,0,0),(.70,.72,.74),30,pi/2);m.merge(o,(0,.040,.033))
    for i in range(5):b_(m,'matte',.060,.004,.002,0,-.030-.010*i,.0326,(.35,.36,.38),0)
    cZ(m,'gloss',.007,.004,.045,-.078,.033,(.15,.55,.30),n=12);return m
# ---- pets
def dbd(W=.82,D=.62):   # a round-cornered bed for a dog
    m=M();BW(m,'teddy',W*.74,.07,D*.70,(0,.050,.0),(.74,.70,.62),r=.03,seg=7,puff=.008);P=[]
    for t in np.linspace(0,2*pi,33)[:-1]:
        c,s=cos(t),sin(t);e=max(0,1-abs(t-pi/2)/.55);P.append((np.sign(c)*abs(c)**.62*(W/2-.075),.105-.045*e,np.sign(s)*abs(s)**.62*(D/2-.075)))
    P.append(P[0]);T(m,'cord',P,.075,14,W1);return m
def cbd():   # a round cat bed like a soft nest
    m=M();L(m,'knit',[(0,0),(.17,0),(.225,.04),(.245,.10),(.225,.155),(.19,.165),(.165,.14),(.16,.08),(.13,.055),(0,.05)],C=W1,n=40,sm=3);S(m,'teddy',.155,(0,.060,0),(.92,.89,.83),.22,26);return m
def crt():   # a folding wire crate for a dog, its door open, with a mat inside
    m=M();W,D,H=.60,.90,.66;C=(.07,.07,.075);r=.0022;g=lambda o,a,b:rod(o,'steel',a,b,r,C,5)
    def pan(o,w,h,sx=.045,sy=.15):
        for s in(0,1):rod(o,'steel',(w*s,0,0),(w*s,h,0),.0035,C,6);rod(o,'steel',(0,h*s,0),(w,h*s,0),.0035,C,6)
        for i in range(1,int(w/sx)):g(o,(w*i/int(w/sx),0,0),(w*i/int(w/sx),h,0))
        for i in range(1,int(h/sy)):g(o,(0,h*i/int(h/sy),.004),(w,h*i/int(h/sy),.004))
    o=M();pan(o,D,H);m.merge(o,(-W/2,.02,D/2),pi/2);m.merge(o,(W/2,.02,D/2),pi/2);o=M();pan(o,W,H);m.merge(o,(-W/2,.02,-D/2),0);o=M();pan(o,W,D);m.merge(o,(-W/2,H+.02,D/2),0,1,-pi/2)
    for x in(-W/2,W/2):rod(m,'steel',(x,.02,D/2),(x,H+.02,D/2),.0035,C,6)
    for y in(.06,H-.03):rod(m,'steel',(-W/2,y,D/2),(W/2,y,D/2),.0035,C,6)
    d=M();pan(d,W*.80,H-.11);T(d,'steel',[(W*.74,.26,.005),(W*.74,.26,.035),(W*.74,.32,.035),(W*.74,.32,.005)],.004,6,C);m.merge(d,(-W/2+.02,.065,D/2+.006),-1.9)
    b_(m,'plas',W-.02,.018,D-.02,0,.022,0,DK,.006);BW(m,'teddy',W-.05,.06,D-.07,(0,.062,0),(.80,.77,.70),r=.028,seg=6,puff=.004);return m
def lit():   # a covered litter box with its scoop
    m=M();BW(m,'plas',.42,.16,.54,(0,.08,0),(.60,.63,.66),r=.03,seg=5);W,D=.42,.54;H=.42
    BW(m,'plas',W-.012,.25,D-.14,(0,.275,-.064),W1,r=.05,seg=6);cY(m,'plas',.028,.012,0,.400,-.06,(.60,.63,.66),.028,20);T(m,'plas',[(-.07,.398,-.06),(-.05,.425,-.06),(.05,.425,-.06),(.07,.398,-.06)],.008,8,(.60,.63,.66),k=0)
    b_(m,'matte',.25,.20,.004,0,.28,D/2-.132,(.03,.03,.035),.03);o=M();T(o,'plas',[(.13*np.sign(cos(t))*abs(cos(t))**.5,.105*np.sign(sin(t))*abs(sin(t))**.5,0) for t in np.linspace(0,2*pi,41)],.010,8,(.60,.63,.66));m.merge(o,(0,.28,D/2-.130))
    BW(m,'grain',W-.06,.03,.115,(0,.150,D/2-.075),(.74,.71,.65),r=.012,seg=5)
    o=M();b_(o,'plas',.085,.006,.11,0,.003,0,(.30,.45,.58),.002)
    for s in(-1,1):b_(o,'plas',.006,.030,.11,s*.0425,.015,0,(.30,.45,.58),.002)
    b_(o,'plas',.085,.035,.006,0,.017,-.055,(.30,.45,.58),.002);rod(o,'plas',(0,.03,-.055),(0,.055,-.19),.009,(.30,.45,.58),10);m.merge(o,(W/2+.065,0,.10),.3);return m
def ham():   # a roomy hamster home: a clear tank with deep bedding, a wheel, a little house and a bottle
    m=M();W,D,H=.90,.46,.54
    for s in(-1,1):b_(m,'clear',.006,H,D,s*(W/2-.003),H/2,0,(.80,.88,.90),0);b_(m,'clear',W,H,.006,0,H/2,s*(D/2-.003),(.80,.88,.90),0)
    for y in(.008,H+.006):
        for s in(-1,1):b_(m,'oak',W+.02,.022,.018,0,y+.003,s*D/2,(.60,.45,.30),.004);b_(m,'oak',.018,.022,D+.02,s*W/2,y+.003,0,(.60,.45,.30),.004)
    b_(m,'oak',W,.008,D,0,.004,0,(.60,.45,.30),0);BW(m,'grain',W-.016,.25,D-.016,(0,.135,0),(.80,.66,.46),r=.03,seg=7,puff=.014)
    t_=m;m=M()
    ring(m,'plas',.135,.010,(-.24,.315,-.045),(.86,.78,.60),44,pi/2);o=M();L(o,'plas',[(.130,-.045),(.136,-.045),(.136,.045),(.130,.045)],C=(.86,.78,.60),n=44);m.merge(o,(-.24,.315,-.045),0,1,pi/2);cZ(m,'plas',.134,.006,-.24,.315,-.090,(.86,.78,.60),n=44);rod(m,'oak',(-.24,.315,-.09),(-.24,.315,-.15),.012,(.60,.45,.30),10);b_(m,'oak',.05,.20,.022,-.24,.24,-.150,(.60,.45,.30),.006)
    x,z=.18,-.08
    for s in(-1,1):b_(m,'oak',.014,.11,.16,x+s*.10,.205,z,(.66,.50,.33),.003);o=M();b_(o,'oak',.155,.012,.19,0,0,0,(.50,.30,.18),.003);m.merge(o,(x+s*.060,.302,z),0,1,0,-s*.62)
    b_(m,'oak',.20,.11,.012,x,.205,z-.075,(.66,.50,.33),.003);b_(m,'oak',.065,.11,.012,x-.068,.205,z+.075,(.66,.50,.33),.003);b_(m,'oak',.065,.11,.012,x+.068,.205,z+.075,(.66,.50,.33),.003);b_(m,'oak',.07,.03,.012,x,.245,z+.075,(.66,.50,.33),.003)
    bowl(m,'ceramic',.040,.030,.02,.155,.13,(.55,.68,.72));S(m,'grain',.030,(.02,.178,.13),(.66,.50,.28),.45,14)
    o=M();cY(o,'clear',.026,.12,0,0,0,(.75,.86,.92),.026,20);cY(o,'plas',.028,.02,0,-.02,0,(.20,.42,.62),.028,20);T(o,'steel',[(0,-.02,0),(-.01,-.05,0),(-.05,-.075,0)],.005,8,ST,k=1);m.merge(o,(W/2+.035,.28,.05));o=None
    T(m,'cork',[(.34,.16,.13),(.40,.175,.05),(.41,.17,-.06)],.032,12,(.52,.36,.22),k=1);b=M();S(b,'teddy',.030,(0,0,0),(.78,.55,.32),.85,20,1.0);S(b,'teddy',.020,(0,.008,.030),(.84,.64,.42),.95,16);
    for s in(-1,1):S(b,'teddy',.0065,(s*.013,.025,.026),(.70,.45,.34),1,10);S(b,'gloss',.0026,(s*.010,.014,.0475),(.02,.02,.02),1,8)
    S(b,'gloss',.0022,(0,.007,.050),(.55,.25,.22),1,8);m.merge(b,(-.02,.190,.03),.5);t_.merge(m,(0,.10,0));return t_
def pbl():   # a food bowl and a water bowl on a low wooden stand
    m=M()
    b_(m,'oak',.48,.018,.24,0,.109,0,(.62,.44,.27),.005)
    for s in(-1,1):b_(m,'oak',.018,.10,.22,s*.215,.05,0,(.62,.44,.27),.004);L(m,'steel',[(.070,0),(.084,.004),(.098,.040),(.104,.043),(.106,.039)][::1],(s*.115,.095,0),ST,36);L(m,'steel',[(0,.012),(.066,.012),(.080,.022),(.095,.040),(.104,.043)],(s*.115,.095,0),ST,36)
    cY(m,'water',.088,.002,.115,.122,0,(.75,.88,.92),.088,30)
    import random;R=random.Random(4)
    for i in range(70):a=R.random()*6.28;r=.080*sqrt(R.random());S(m,'matte',.0085,(-.115+r*cos(a),.116+.018*(1-r/.085)+R.random()*.006,r*sin(a)),(.36+.1*R.random(),.19,.09),.55,8)
    return m
def hut():   # a rabbit hutch on legs: a sleeping room with a door and a wire run
    m=M();W,D=1.30,.58;y0=.42;H=.52;CW=(.60,.42,.26);w=(.66,.48,.31)
    for x in(-1,1):
        for z in(-1,1):b_(m,'oak',.05,y0+H,.05,x*(W/2-.025),(y0+H)/2,z*(D/2-.025),CW,.005)
    b_(m,'oak',W,.02,D,0,y0,0,w,.003)
    for i in range(5):b_(m,'oak',W-.08,H/5-.004,.014,0,y0+.01+H*(i+.5)/5,-D/2+.03,w,.003)
    for s in(-1,1):
        for i in range(5):b_(m,'oak',.014,H/5-.004,D-.08,s*(W/2-.03),y0+.01+H*(i+.5)/5,0,w,.003)
    b_(m,'oak',.045,H,.045,-.17,y0+H/2,D/2-.025,CW,.004)
    for y in(y0+.03,y0+H-.02):b_(m,'oak',W-.06,.045,.03,0,y,D/2-.022,CW,.004)
    for i in range(4):b_(m,'oak',.102,H-.11,.016,-.17-.075-.106*i,y0+H/2+.005,D/2-.016,w,.003)
    for y in(y0+.12,y0+H-.12):b_(m,'oak',.42,.035,.014,-.405,y,D/2-.002,CW,.003)
    cZ(m,'steel',.014,.02,-.215,y0+H/2,D/2+.006,ST,n=14)
    for k in range(28):x=-.13+.73*k/27;rod(m,'steel',(x,y0+.05,D/2-.02),(x,y0+H-.04,D/2-.02),.0013,(.55,.56,.57),4)
    for k in range(16):y=y0+.05+(H-.09)*k/15;rod(m,'steel',(-.145,y,D/2-.018),(W/2-.05,y,D/2-.018),.0013,(.55,.56,.57),4)
    o=M();b_(o,'slate',W+.14,.022,D+.20,0,0,0,(.30,.33,.33),.004);m.merge(o,(0,y0+H+.055,0),0,1,.12)
    BW(m,'grain',W-.10,.05,D-.10,(0,y0+.035,0),(.80,.68,.38),r=.02,seg=6,puff=.012);b=M();S(b,'teddy',.095,(0,0,0),(.62,.52,.42),.80,22,1.0);S(b,'teddy',.060,(0,.055,.095),(.66,.56,.46),.95,20)
    for s in(-1,1):S(b,'teddy',.022,(s*.022,.120,.070),(.60,.48,.40),2.6,12,.75);S(b,'gloss',.0065,(s*.043,.070,.130),(.03,.02,.02),1,10)
    S(b,'gloss',.005,(0,.052,.152),(.60,.32,.30),.7,8);S(b,'teddy',.030,(0,.01,-.10),(.90,.88,.84),1,12);m.merge(b,(.22,y0+.130,.02),.55);return m
# ---- children
def cry():   # a box of wax crayons and a drawing just begun
    m=M();C8=[(.72,.03,.03),(.90,.30,.02),(.92,.70,.03),(.05,.42,.10),(.02,.20,.60),(.24,.06,.45),(.60,.08,.30),(.25,.11,.04)]
    b_(m,'card',.21,.0012,.148,-.05,.0006,.02,(.93,.92,.88),0)
    T(m,'matte',[(-.11,.0022,.055),(-.11,.0022,.02),(-.075,.0022,-.01),(-.04,.0022,.02),(-.04,.0022,.055),(-.11,.0022,.055)],.0012,5,C8[4]);ring(m,'matte',.013,.0012,(.018,.0022,-.018),C8[2],18,0,5)
    for k in range(7):a=k*.9;T(m,'matte',[(.018+.018*cos(a),.0022,-.018+.018*sin(a)),(.018+.027*cos(a),.0022,-.018+.027*sin(a))],.0010,5,C8[2])
    T(m,'matte',[(-.145+.02*i,.0022,.062+.004*(-1)**i) for i in range(9)],.0013,5,C8[3])
    o=M();b_(o,'card',.088,.070,.002,0,.035,.013,(.92,.66,.05),0);b_(o,'card',.088,.100,.002,0,.050,-.013,(.92,.66,.05),0)
    for s in(-1,1):b_(o,'card',.002,.084,.026,s*.043,.042,0,(.92,.66,.05),0)
    b_(o,'card',.060,.024,.0008,0,.034,.0145,(.10,.35,.60),0)
    for r in range(2):
        for i in range(8):x=-.036+.0103*i;z=-.006+.012*r;cY(o,'matte',.0042,.084,x,.002,z,C8[(i+3*r)%8],.0042,10);cY(o,'matte',.0040,.010,x,.086,z,C8[(i+3*r)%8],.0016,10)
    m.merge(o,(.105,0,-.03),-.35)
    for i,(x,z,a) in enumerate(((.085,.055,.4),(-.02,.085,1.3),(.125,.07,-.5))):
        o=M();cY(o,'matte',.0042,.060,0,0,0,C8[(i*3)%8],.0042,10);cY(o,'matte',.0040,.010,0,.060,0,C8[(i*3)%8],.0016,10);m.merge(o,(x,.0045+(.0012 if i==1 else 0),z),a,1,pi/2)
    return m
def jig():   # a jigsaw puzzle half done: a sailing boat at sunset, loose pieces round it
    m=M();import random;R=random.Random(7);nx,nz=9,6;s=.045;X0,Z0=-nx*s/2,-nz*s/2
    def col(u,v):
        if abs(u-.55)<.035+.0*v and .18<v<.62 or (u>.56 and v<.60 and u-.56<(v-.18)*.55 and v>.18):return(.92,.90,.84)
        if .62<=v<.72 and .36<u<.78:return(.30,.09,.05)
        if v>.66:return(.03+.05*u,.20+.10*(1-v),.36)
        if hypot((u-.22)*1.5,v-.50)<.16:return(.95,.62,.10)
        return(.88-.35*(1-v)*.7,.36+.10*v,.20+.35*(1-v))
    def piece(o,i,j):
        u,v=(i+.5)/nx,(j+.5)/nz
        for a in range(3):
            for b in range(3):b_(o,'card',s/3+.0001,.003,s/3+.0001,(a-1)*s/3,.0015,(b-1)*s/3,col(u+(a-1)/3/nx,v+(b-1)/3/nz),0)
        for d,(x,z) in enumerate(((1,0),(0,1))):
            if(i,j)[d]<(nx,nz)[d]-1:cY(o,'card',s*.16,.0034,x*s*.58,0,z*s*.58,col(u+x*.5/nx,v+z*.5/nz),s*.16,12)
    L_=[]
    for i in range(nx):
        for j in range(nz):
            e=i in(0,nx-1) or j in(0,nz-1)
            if e or i<5 and(i+j)<7:o=M();piece(o,i,j);m.merge(o,(X0+s*(i+.5),0,Z0+s*(j+.5)))
            else:L_.append((i,j))
    for k,(i,j) in enumerate(L_):o=M();piece(o,i,j);a=k*2*pi/len(L_)+.2;m.merge(o,(.275*cos(a)+R.uniform(-.02,.02),0,.205*sin(a)+R.uniform(-.015,.015)),R.random()*6.3)
    return m
def tor():   # a flashlight
    m=M();o=M();L(o,'gloss',[(0,0),(.015,0),(.017,.004),(.017,.115),(.019,.122),(.027,.140),(.028,.168),(.026,.170)],C=W1,n=32);cY(o,'mirror',.025,.001,0,.160,0,ST,.025,28);cY(o,'clear',.0262,.003,0,.166,0,(.85,.92,.95),.0262,28);S(o,'glow',.005,(0,.162,0),(1,.95,.80),1,10);ring(o,'gloss',.0265,.0025,(0,.170,0),W1,32)
    for k in range(9):ring(o,'matte',.0172,.0008,(0,.018+.0065*k,0),DK,24,0,5)
    BW(o,'matte',.011,.020,.005,(0,.100,.0175),(.65,.08,.05),r=.002);T(o,'matte',[(0,.0,0),(.01,-.03,.006),(.0,-.055,.01),(-.01,-.03,.006),(0,0,0)],.0015,5,DK,k=1);m.merge(o,(0,.028,-.085),0,1,pi/2);return m
def stro():   # a stroller with a hood
    m=M();D=(.07,.07,.08)
    for s in(-1,1):
        x=s*.24
        for z,r in((.36,.090),(-.26,.125)):
            o=M();cZ(o,'matte',r,.040,0,0,0,RB,n=36);cZ(o,'steel',r*.62,.042,0,0,0,(.62,.63,.65),n=24);side(m,o,x,r,z)
        T(m,'alu',[(x,.090,.36),(x*.96,.34,.20),(x*.94,.66,-.18),(x*.94,.96,-.42),(x*.94,1.02,-.48)],.013,10,ST,k=1);T(m,'alu',[(x,.125,-.26),(x*.96,.40,-.10),(x*.96,.56,-.06)],.012,10,ST,k=1)
    T(m,'matte',[(-.226,1.02,-.48),(-.20,1.045,-.51),(.20,1.045,-.51),(.226,1.02,-.48)],.018,12,RB,k=0);rod(m,'alu',(-.24,.125,-.26),(.24,.125,-.26),.011,ST,8)
    BW(m,'linen',.36,.07,.26,(0,.47,.06),W1,r=.028,seg=6,puff=.014);o=M();BW(o,'linen',.36,.48,.05,(0,.24,0),W1,r=.022,seg=6,puff=.012);m.merge(o,(0,.49,-.08),0,1,-.42)
    for s in(-1,1):b_(m,'linen',.012,.16,.30,s*.19,.55,.02,W1,.005);T(m,'matte',[(s*.07,.80,-.17),(s*.075,.66,-.06),(s*.05,.53,.04)],.009,6,D,k=1)
    BW(m,'linen',.34,.030,.20,(0,.32,.22),W1,r=.012,seg=4);rod(m,'alu',(-.17,.45,.185),(-.17,.33,.30),.008,ST,8);rod(m,'alu',(.17,.45,.185),(.17,.33,.30),.008,ST,8);T(m,'matte',[(-.20,.60,.08),(-.17,.635,.22),(0,.645,.26),(.17,.635,.22),(.20,.60,.08)],.014,10,RB,k=1)
    c=(0,.80,-.20);n=9;Wd=.20;R_=.27;V=[];F=[];N=[];U=[]
    for q in(1,-1):
        b=len(V)
        for i in range(n+1):
            a=pi*.02+(pi*.64)*i/n+.35
            for j in range(13):t=pi*j/12;r=R_-.0035*(q<0);yy=r*(.25+.75*sin(t));V.append((-(Wd+.0)*cos(t),c[1]+yy*sin(a)*1.0,c[2]+yy*cos(a)));N.append((-q*cos(t)*.6,q*sin(a),q*cos(a)));U.append((i/n,j/12))
        for i in range(n):
            for j in range(12):
                k=b+i*13+j;f=[(k,k+13,k+1),(k+1,k+13,k+14)];V0=np.array(V)
                for t3 in f:
                    p=V0[list(t3)];nn=np.cross(p[1]-p[0],p[2]-p[0]);F.append(t3 if nn@np.array(N[t3[0]])>0 else t3[::-1])
    N=np.array(N);N/=np.linalg.norm(N,axis=1)[:,None];m.add('linen',np.array(V),np.array(F),np.array(U),np.tile(W1,(len(V),1)),N)
    BW(m,'cotton',.38,.12,.34,(0,.20,-.03),D,r=.03,seg=5);return m
def din():   # six toy dinosaurs marching across the floor
    m=M()
    def neck(o,P,r0,r1,C):
        P=np.array(P,float);n=9;from_=np.linspace(0,1,n);Q=[P[0]*(1-t)**3+3*P[1]*t*(1-t)**2+3*P[2]*t*t*(1-t)+P[3]*t**3 for t in from_]
        for q,t in zip(Q,from_):S(o,'plas',r0+(r1-r0)*t,tuple(q),C,1,9)
    def quad(C,long_=0,pl=0,hr=0):
        o=M();S(o,'plas',.026,(0,.042,0),C,.86,14,1.0);S(o,'plas',.024,(0,.044,.018),C,.86,12);S(o,'plas',.024,(0,.044,-.018),C,.86,12)
        for s in(-1,1):
            for z in(.022,-.022):cY(o,'plas',.0075,.036,s*.015,0,z,C,.0095,10)
        neck(o,[(0,.045,-.03),(0,.045,-.06),(0,.02,-.08),(0,.018,-.115)],.016,.003,C)
        if long_:neck(o,[(0,.05,.03),(0,.06,.06),(0,.11,.06),(0,.125,.075)],.015,.008,C);S(o,'plas',.011,(0,.127,.084),C,.8,14)
        else:neck(o,[(0,.045,.03),(0,.045,.04),(0,.045,.05),(0,.044,.058)],.018,.014,C);S(o,'plas',.014,(0,.040,.068),C,.85,14)
        if pl:
            for i in range(7):z=.034-.014*i;h=.020*(1-abs(i-3)/5);q=M();cY(q,'plas',.010,h*1.6,0,0,0,(.80,.45,.10),.001,4);o.merge(q,(0,.062+.002*(3-abs(i-3)),z),pi/4)
        if hr:
            q=M();cZ(q,'plas',.027,.005,0,0,0,tuple(c*.75 for c in C),n=20);o.merge(q,(0,.058,.046),0,1,-.5)
            for s in(-1,1):q=M();cY(q,'plas',.0035,.026,0,0,0,(.88,.84,.74),.0006,8);o.merge(q,(s*.009,.050,.064),0,1,1.0)
            q=M();cY(q,'plas',.003,.010,0,0,0,(.88,.84,.74),.0006,8);o.merge(q,(0,.046,.080),0,1,.8)
        hz=.090 if long_ else .076;hy=.130 if long_ else .045
        for s in(-1,1):S(o,'gloss',.0022,(s*.0095,hy,hz),(.02,.02,.02),1,8)
        return o
    def bip(C):
        o=M();S(o,'plas',.024,(0,.062,-.004),C,1.1,14);neck(o,[(0,.062,-.02),(0,.058,-.05),(0,.05,-.07),(0,.052,-.105)],.017,.003,C);neck(o,[(0,.072,.008),(0,.085,.02),(0,.095,.024),(0,.104,.03)],.017,.014,C);S(o,'plas',.0155,(0,.108,.040),C,.85,16);S(o,'plas',.012,(0,.103,.056),C,.7,14)
        for s in(-1,1):neck(o,[(s*.016,.05,0),(s*.018,.03,.014),(s*.018,.02,-.004),(s*.018,.006,.002)],.012,.006,C);b_(o,'plas',.014,.006,.026,s*.018,.003,.010,C,.002);rod(o,'plas',(s*.014,.074,.016),(s*.012,.064,.032),.0035,C,8);S(o,'gloss',.0024,(s*.012,.114,.048),(.02,.02,.02),1,8)
        return o
    for o,x,z,a in((quad((.16,.42,.20),1),-.16,.02,1.5),(bip((.62,.16,.08)),-.02,.05,1.7),(quad((.20,.34,.55),0,1),.11,.0,1.45),(quad((.55,.42,.12),0,0,1),.05,.13,1.6),(bip((.30,.48,.10)),-.10,.14,1.4),(quad((.45,.26,.48),1),.19,.10,1.55)):m.merge(o,(x,0,z),a)
    return m
def sli():   # a pot of green slime, its lid beside it
    m=M();L(m,'clear',[(0,0),(.034,0),(.037,.004),(.037,.050),(.036,.052),(.0345,.050),(.0345,.005),(0,.004)],C=(.90,.94,.95),n=36);L(m,'gloss',[(0,.005),(.033,.005),(.034,.040),(.031,.046),(.020,.051),(.008,.055),(0,.056)],C=W1,n=36,sm=2)
    T(m,'gloss',[(.024,.049,.012),(.034,.055,.016),(.040,.045,.018),(.043,.025,.019),(.049,.010,.021)],.0060,10,W1,k=1);S(m,'gloss',.017,(.056,.004,.024),W1,.34,18);S(m,'gloss',.009,(.074,.0025,.034),W1,.34,14);o=M();L(o,'plas',[(0,0),(.038,0),(.040,.002),(.040,.011),(.038,.013),(0,.013)],C=(.45,.16,.50),n=36);m.merge(o,(-.068,0,.030));return m
S_='Modern'
add12(S_,'Seating',[('ac_whl','Wheelchair','mobility disability accessible wheels chair everyday',whl,_fr),('ac_pwr','Power chair','electric wheelchair mobility disability accessible wheels joystick',pwr,_fr),('ac_rol','Walker with wheels and a seat','rollator walking frame mobility accessible brakes',rol,_fr)])
add12(S_,'Outdoors',[('ac_rmp','Wooden ramp with handrails','wheelchair access accessible entrance step-free slope',rmp,_1),('pt_hut','Rabbit hutch on legs','bunny pet guinea pig cage garden',hut,_1)])
add12(S_,'Bathroom',[('ac_gbr','Grab bar','handrail safety rail accessible shower toilet',gbr,_1),('ac_gbf','Fold-down rail','grab bar handrail safety accessible toilet',gbf,_1)],'w')
add12(S_,'Bathroom',[('ac_shb','Shower chair','shower bench seat stool accessible bath safety',shb,_1),('ac_tsr','Raised toilet seat with arms','toilet frame commode accessible safety',tsr,_1),('ac_snk','Roll-under sink','wheelchair accessible washbasin basin bathroom sink vanity open below',snk,_1)])
add12(S_,'Little things',[('ac_cru','Stand with crutches and canes','walking stick white cane crutch mobility accessible',cru,_fr),('pt_cbd','Round cat bed','pet bed kitten nest',cbd,_cl),('pt_dbd','Dog bed','pet bed puppy cushion',dbd,_cl),('pt_crt','Dog crate with a mat','pet kennel cage puppy wire',crt,_1),('pt_lit','Covered litter box','cat litter tray kitty pet scoop',lit,['#e9e7e1','#9fb4bf','#c9a79a','#8fa08c','#55585c']),('pt_ham','Hamster home with a wheel','pet hamster cage gerbil mouse tank',ham,_1),('pt_bwl','Pet bowls on a stand','dog cat food water dish feeder',pbl,_1)])
add12(S_,'Electronics',[('ac_bel','Doorbell that flashes','deaf hard of hearing alert light signal accessible chime',bel,_1)],'w')
add12(S_,'Play',[('ki_cry','Crayons and a drawing','wax crayon coloring colouring art child kid draw',cry,_1),('ki_jig','Jigsaw puzzle, half done','jigsaw pieces game table family',jig,_1),('ki_din','Six toy dinosaurs','dinosaur dino figures child kid',din,_1),('ki_sli','Pot of slime','goo putty toy kid',sli,['#6fc04a','#d05fa8','#4fa8d0','#e8c23a','#8a62c8'])])
add12(S_,'Little things',[('ki_str','Stroller','pram buggy pushchair baby child',stro,_cl),('ki_tor','Flashlight','torch light battery power cut camping',tor,['#c8a02a','#2b2c2e','#a83232','#3d6fa8','#3f7f5c'])])
KIT2+=KIT12[K141:]
