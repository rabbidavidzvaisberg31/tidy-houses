"""For the dacha: a samovar, a round table under a lace cloth, a carved buffet, a wicker rocker, a fringed lamp, an iron bed with a tower of pillows, a tiled stove, jars of preserves, felt boots, and what a small bathhouse needs. All our own drawing."""
from math import sin,cos,pi,hypot,atan2,sqrt
K105=len(KIT12);_k='dacha summer house country '
W1=(1,1,1);O_=(1.0,.90,.72);OD=(.62,.44,.28);IR=(.10,.10,.11);BR=(.90,.70,.36);WH=(.95,.94,.90);CR=(.96,.92,.82);CU=(.82,.44,.27);BL=(.17,.30,.58);RD=(.66,.14,.13);PN=(1.05,.90,.66)
_T0=T;_S0=S
def S(m,mat,r,c,C=W1,n=12,sy=1):return _S0(m,mat,r,c,C,sy,n=n)
def T(m,mat,p,r,C=W1,n=6):return _T0(m,mat,p,r,n,C)
def ob(m,w,h,d,x,y,z,C=O_,mat='oak',r=.004):bx6(m,mat,w,h,d,x,y,z,C,r=r)
def ring_(r,y,n=24,a0=0,a1=2*pi):return [(r*cos(a),y,r*sin(a)) for a in np.linspace(a0,a1,n+1)]
def saw(m,mat,Q,z,t,C=W1,c=(0,0,0)):upr(m,mat,np.array(Q,float),z,t,C,.003,c=c)
def dasam():   # a brass samovar on a round tray, a teapot keeping warm on top
    m=M();L(m,'brass',[(0,.0),(.235,.0),(.245,.012),(.235,.014),(0,.012)],C=BR,n=40)
    X(m,'brass',.17,.022,.17,(0,.030,0),BR,r=.004);[S(m,'brass',.014,(a*.07,.020,b*.07),BR,10) for a in(-1,1) for b in(-1,1)]
    L(m,'brass',[(.060,.041),(.062,.055),(.040,.075),(.040,.095),(.070,.115),(.082,.128),(.108,.20),(.122,.29),(.124,.345),(.118,.36),(.126,.366),(.126,.376),(.100,.392),(.055,.402),(.052,.42),(.066,.425),(.066,.435),(0,.435)],C=BR,n=36,sm=0)
    for y,r in((.150,.0905),(.335,.1245)):T(m,'brass',ring_(r,y,30),.0032,(1.0,.80,.44))
    for i in range(18):a=i*pi/9;T(m,'brass',[((.092+.0)*cos(a),.165,.092*sin(a)),(.110*cos(a),.24,.110*sin(a)),(.1215*cos(a),.32,.1215*sin(a))],.0042,(1.0,.80,.44),n=5)
    T(m,'brass',[(0,.165,.095),(0,.168,.135),(0,.160,.158),(0,.138,.162)],.0095,BR,8);T(m,'brass',[(0,.170,.128),(0,.198,.128)],.004,BR);T(m,'brass',[(-.022,.200,.128),(0,.206,.128),(.022,.200,.128)],.005,BR)
    for s in(-1,1):T(m,'brass',[(s*.118,.350,0),(s*.160,.362,0),(s*.176,.325,0),(s*.160,.288,0),(s*.120,.292,0)],.0055,BR);T(m,'black',[(s*.172,.345,0),(s*.177,.325,0),(s*.172,.305,0)],.0095,(.22,.12,.08),8)
    for s in(-1,1):S(m,'black',.011,(s*.060,.418,0),(.2,.11,.08),10)
    u=M();L(u,'ceramic',[(0,0),(.034,0),(.050,.014),(.062,.040),(.056,.068),(.034,.082),(.034,.086),(.028,.094),(.008,.100),(.008,.108),(0,.114)],C=WH,n=28);T(u,'ceramic',[(.052,.030,0),(.082,.048,0),(.092,.074,0)],.0085,WH,8);T(u,'ceramic',[(-.050,.066,0),(-.082,.066,0),(-.086,.036,0),(-.056,.026,0)],.0055,WH,7)
    for i in range(6):a=i*pi/3+.3;S(u,'ceramic',.012,(.058*cos(a),.044,.058*sin(a)),RD if i%2 else BL,8,.9)
    m.merge(u,(0,.436,0),ry=.6)
    for k,(a,r) in enumerate(((.9,.195),(2.35,.195))):   # glasses in metal holders, a dish of sugar
        x,z=r*cos(a),r*sin(a);L(m,'clear',[(0,.0),(.026,.0),(.029,.082),(.027,.082),(.024,.004)],(x,.016,z),n=20);L(m,'gloss',[(0,0),(.0245,0),(.0262,.058),(0,.058)],(x,.020,z),(.50,.20,.06),n=16);L(m,'silverd',[(0,0),(.028,0),(.031,.004),(.0285,.008),(.0305,.045),(.029,.046)],(x,.014,z),(.86,.87,.88),n=20);T(m,'silverd',[(x+.030*cos(a),.054,z+.030*sin(a)),(x+.052*cos(a),.050,z+.052*sin(a)),(x+.050*cos(a),.026,z+.050*sin(a)),(x+.030*cos(a),.024,z+.030*sin(a))],.003,(.86,.87,.88))
    return m
def datab(laid=False):   # a round table on a turned foot, linen to the seat, a lace edge
    m=M();R,H=.62,.75;L(m,'oak',[(0,.10),(.05,.10),(.062,.16),(.045,.24),(.075,.34),(.055,.46),(.062,.60),(.10,.70),(0,.70)],C=OD,n=20)
    for i in range(4):a=pi/4+i*pi/2;T(m,'oak',[(.04*cos(a),.15,.04*sin(a)),(.18*cos(a),.17,.18*sin(a)),(.32*cos(a),.07,.32*sin(a)),(.40*cos(a),.028,.40*sin(a))],.026,OD,8)
    cy(m,'oak',R-.012,.028,(0,.712,0),OD,n=40)
    n=72;P=[];N=[];U=[];F=[];hs=((0.,H,0,0),(R-.01,H,0,0),(R+.004,H-.012,0,.35),(R+.014,H-.10,.012,1),(R+.024,H-.225,.026,1))
    for k,(r,y,w,_) in enumerate(hs):
        for i in range(n+1):
            a=2*pi*i/n;q=r+w*cos(a*12);P.append((q*cos(a),y,q*sin(a)));N.append((0,1,0) if k<2 else (cos(a),.25 if k>2 else .8,sin(a)));U.append((q*cos(a),q*sin(a)) if k<2 else (a*R,y))
    for k in range(len(hs)-1):
        for i in range(n):a=k*(n+1)+i;b=a+n+1;F+=[(a,a+1,b+1),(a,b+1,b)] if k else [(a,b+1,b)]
    P,N,F=np.array(P),np.array(N,float),np.array(F);N/=np.linalg.norm(N,axis=1)[:,None];fl=(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])*N[F].mean(1)).sum(1)<0;F[fl]=F[fl][:,::-1];m.add('linen',P,F,np.array(U),(.97,.95,.90),N)
    k=len(P)-(n+1);e=P[k:]
    for i in range(0,n,2):   # the lace: small loops hanging from the hem
        a,b=e[i],e[(i+2)];c=(a+b)/2;o=np.array((c[0],0,c[2]));o/=np.linalg.norm(o);T(m,'linen',[a,a*.7+b*.3-(0,.030,0)+o*.004,c-(0,.045,0)+o*.004,a*.3+b*.7-(0,.030,0)+o*.004,b],.0032,(1,1,.98),4);S(m,'linen',.0065,tuple(c-(0,.022,0)+o*.002),(1,1,.98),6)
    for r in(.30,.46):T(m,'linen',ring_(r,H+.0005,40),.0022,(1.0,.99,.96),4)
    return m
def dabuf():   # a carved buffet: drawers and doors below, glass doors above, a crown like the ones over the windows
    m=M();W,D,H=1.24,.50,2.06;C=OD;ob(m,W,.09,D-.04,0,0,0,(.42,.28,.17));ob(m,W,.74,D-.02,0,.09,-.01,C,r=.006);ob(m,W+.06,.035,D+.04,0,.83,0,(.70,.50,.32),r=.010);zf=D/2-.02
    for s in(-1,1):
        ob(m,.56,.15,.022,s*.298,.655,zf,(.68,.48,.30),r=.006);T(m,'brass',[(s*.298-.05,.74,zf+.022),(s*.298-.03,.722,zf+.036),(s*.298+.03,.722,zf+.036),(s*.298+.05,.74,zf+.022)],.0045,BR)
        ob(m,.56,.50,.022,s*.298,.125,zf,(.68,.48,.30),r=.006);x=s*.298
        for a,b,p,q in((.56,.06,0,.125),(.56,.06,0,.565),(.06,.50,-.25,.125),(.06,.50,.25,.125)):ob(m,a,b,.014,x+p,q,zf+.016,C,r=.003)
        saw(m,'oak',[(-.10,0),(0,-.15),(.10,0),(0,.15)],0,.014,C,(x,.375,zf+.011));S(m,'oak',.022,(x,.375,zf+.026),(.70,.50,.32),12,1);S(m,'brass',.012,(s*.045,.40,zf+.034),BR,10)
        L(m,'oak',[(.0,.0),(.030,.0),(.030,.03),(.018,.05),(.030,.10),(.034,.15),(.020,.22),(.030,.26),(.030,.30),(0,.30)],(s*(W/2-.06),.866,D/2-.06),(.70,.50,.32),n=14)
    y0=1.166;ob(m,W,.032,.34,0,y0,-.08,C);ob(m,W,.80,.020,0,.866,-D/2+.02,(.50,.34,.21));[ob(m,.03,.62,.32,s*(W/2-.015),y0+.03,-.08,C) for s in(-1,1)];ob(m,W-.06,.018,.29,0,y0+.32,-.085,C);ob(m,W+.04,.05,.38,0,y0+.65,-.07,(.70,.50,.32),r=.008);z=.075
    for s in(-1,1):
        x=s*.295
        for a,b,p,q in((.56,.05,0,y0+.035),(.56,.05,0,y0+.60),(.05,.61,-.255,y0+.035),(.05,.61,.255,y0+.035)):ob(m,a,b,.024,x+p,q,z,C,r=.004)
        pbx(m,'clear',.47,.52,.004,(x,y0+.34,z),W1);S(m,'brass',.010,(s*.045,y0+.33,z+.022),BR,10);[pbx(m,'oak',.47,.012,.016,(x,y0+q,z+.004),C) for q in(.24,.44)];pbx(m,'oak',.012,.52,.016,(x,y0+.34,z+.004),C)
    saw(m,'oak',[(-.62,0),(.62,0),(.62,.03),(.52,.05),(.44,.12),(.30,.11),(.20,.17),(.08,.18),(0,.24),(-.08,.18),(-.20,.17),(-.30,.11),(-.44,.12),(-.52,.05),(-.62,.03)],0,.028,C,(0,y0+.70,.06))
    for i in range(7):f=pi*(i+.5)/7;pbx(m,'oak',.014,.085,.010,(.0,0,0),(.78,.58,.38)) if 0 else T(m,'oak',[(.03*cos(f),y0+.715+.03*sin(f),.092),(.115*cos(f),y0+.715+.115*sin(f),.092)],.007,(.78,.58,.38),5)
    for i in range(5):   # plates on edge, cups, a jug
        x=-.46+.23*i;u=M();L(u,'ceramic',[(0,.004),(.055,.004),(.092,.014),(.094,.018),(.056,.010),(0,.010)],C=WH,n=26);T(u,'ceramic',ring_(.084,.0175,26),.0035,BL if i%2 else RD,4);m.merge(u,(x,y0+.125,-.16),rx=pi/2-.18)
    for i in range(6):x=-.47+.19*i;L(m,'ceramic',[(0,0),(.022,0),(.036,.045),(.038,.060),(.034,.060),(.020,.006)],(x,y0+.338,-.02),WH,n=16);T(m,'ceramic',[(x+.034,y0+.388,-.02),(x+.056,y0+.384,-.02),(x+.050,y0+.358,-.02),(x+.030,y0+.356,-.02)],.004,WH,5);T(m,'ceramic',[(x+.0375*cos(a),y0+.392,-.02+.0375*sin(a)) for a in np.linspace(0,2*pi,17)],.0028,BL,4)
    return m
def darok():   # a rocker of peeled willow with a linen cushion
    m=M();C=(1.0,.84,.60);K=(.80,.62,.40);t_=lambda P,r=.014,c=C,n=7:T(m,'rattan',P,r,c,n)
    for s in(-1,1):
        x=s*.27;t_([(x,.13,-.46),(x,.045,-.30),(x,.014,-.04),(x,.030,.22),(x,.10,.44)],.017);t_([(x,.022,.16),(x*1.01,.40,.23),(x*1.05,.62,.21)],.016);t_([(x,.040,-.26),(x,.38,-.20),(x*1.0,.74,-.30),(x*.96,1.10,-.42)],.016)
        t_([(x*1.05,.62,.21),(x*1.10,.655,.12),(x*1.10,.645,-.08),(x*1.02,.62,-.255)],.020);t_([(x,.20,-.23),(x,.20,.20)],.010)
        for i in range(7):z=.15-.052*i;t_([(x,.40,z),(x*1.08,.64,z-.01)],.0055,K,5)
    BW(m,'basketw',.54,.045,.50,(0,.395,.0),(1.0,.86,.62),r=.018,seg=.1);t_([(-.27,.40,.235),(0,.405,.262),(.27,.40,.235)],.016);[t_([(-.27,.20,z),(.27,.20,z)],.010) for z in(-.23,.18)]
    n=9;P=[]
    for k,(y,z,w) in enumerate(((.42,-.215,.262),(.60,-.255,.268),(.80,-.318,.268),(.98,-.376,.258),(1.10,-.415,.235),(1.19,-.445,.17),(1.225,-.457,.0))):P.append((y,z,w))
    for i in range(n):
        q=-1+2*(i+.5)/n;top=1.225-.10*q*q*1.2;t_([(q*.255,.42,-.214),(q*.262,.62,-.262),(q*.258,.84,-.330),(q*.24,top,-.36-(top-.90)*.33)],.0058,K,5)
    for y,z in((.55,-.236),(.76,-.302),(.97,-.372)):[t_([(-.262,y+d,z+.004),(0,y+d,z+.004-.012),(.262,y+d,z+.004)],.0052,C,5) for d in(0,.018,.036)]
    t_([(-.262,.98,-.378)]+[(-.262*cos(a),1.03+.20*sin(a),-.392-.066*sin(a)) for a in np.linspace(.1,pi-.1,13)]+[(.262,.98,-.378)],.017)
    BW(m,'linen',.47,.075,.45,(0,.452,.01),W1,r=.035,puff=.018,seg=.08);u=M();BW(u,'linen',.40,.09,.40,(0,0,0),(.96,.93,.88),r=.04,puff=.02,seg=.08);m.merge(u,(0,.70,-.225),rx=pi/2-.30);return m
def dalam():   # over the table: a wide cloth shade with a long fringe, on a cord
    m=M();y0=-.86;L(m,'white',[(0,0),(.055,0),(.050,-.03),(0,-.034)],C=WH,n=20);T(m,'cord',[(0,-.03,0),(0,y0+.36,0)],.0045,(.75,.62,.42));R=.36;n=48;P=[];N=[];U=[]
    hs=((.045,.36),(.075,.35),(.14,.285),(.235,.175),(.325,.07),(R,.0))
    for r,y in hs:
        for i in range(n+1):a=2*pi*i/n;q=r*(1-.045*(1-abs(cos(a*4)))*(r/R));P.append((q*cos(a),y0+y,q*sin(a)));N.append((cos(a)*.75,.62,sin(a)*.75));U.append((a*.3,y))
    F=[(k*(n+1)+i,k*(n+1)+i+1,(k+1)*(n+1)+i+1) for k in range(len(hs)-1) for i in range(n)]+[(k*(n+1)+i,(k+1)*(n+1)+i+1,(k+1)*(n+1)+i) for k in range(len(hs)-1) for i in range(n)];P,N,F=np.array(P),np.array(N),np.array(F);fl=(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])*N[F].mean(1)).sum(1)<0;F[fl]=F[fl][:,::-1]
    m.add('shade',P,F,np.array(U),W1,N);m.add('shade',P,F[:,::-1],np.array(U),W1,-N);k=len(P)-(n+1)
    for i in range(8):a=i*pi/4+pi/8;q=lambda r:r*(1-.045*(r/R));T(m,'cord',[(q(r)*cos(a),y0+y+.003,q(r)*sin(a)) for r,y in hs],.004,(1.0,.80,.48),4)
    T(m,'cord',[tuple(p) for p in P[k::2]]+[tuple(P[k])],.006,(1.0,.80,.48),5)
    for i in range(96):a=2*pi*i/96;q=R*(1-.045*(1-abs(cos(a*4))));pbx(m,'cord',.007,.105,.004,(q*cos(a),y0-.055,q*sin(a)),(1.0,.82,.52) if i%2 else (.92,.70,.40))
    S(m,'glow',.045,(0,y0+.16,0),(1.0,.86,.60),14);return m
def dabed(W=1.42):   # an iron bed with nickel balls, a white cover with a lace hem, pillows piled by size
    m=M();l=2.0;NI=(.88,.88,.86)
    for z,h0,h1 in((-l/2,.42,1.16),(l/2,.36,.86)):
        for s in(-1,1):cy(m,'white',.019,h1,(s*(W/2-.02),0,z),W1,n=12);S(m,'steel',.032,(s*(W/2-.02),h1+.026,z),NI,16);cy(m,'steel',.026,.02,(s*(W/2-.02),h1-.012,z),NI,n=12)
        T(m,'white',[(-W/2+.02,h0,z),(W/2-.02,h0,z)],.012);T(m,'white',[(-W/2+.02,h1-.06,z),(-W*.25,h1-.05,z),(0,h1+.06,z),(W*.25,h1-.05,z),(W/2-.02,h1-.06,z)] if 0 else [(-W/2+.02+(W-.04)*i/16,h1-.08+.13*sin(pi*i/16)**2,z) for i in range(17)],.013)
        k=round(W/.16)
        for i in range(1,k):x=-W/2+W*i/k;T(m,'white',[(x,h0,z),(x,h1-.08+.13*sin(pi*(x+W/2)/W)**2,z)],.0075);S(m,'steel',.013,(x,(h0+h1)/2,z),NI,8)
    BW(m,'linen',W-.08,.22,l-.08,(0,.43,0),(.92,.90,.86),r=.05,seg=.2);BW(m,'knit',W+.02,.32,l-.30,(0,.445,.13),W1,r=.05,puff=.008,seg=.1)
    for s in(-1,1):
        n=16
        for i in range(n):z=-.70+(l-.32)*(i+.5)/n+.02;u=M();T(u,'linen',[(-.05,0,0),(-.030,-.045,0),(0,-.062,0),(.030,-.045,0),(.05,0,0)],.0045,(1,1,.98),4);S(u,'linen',.010,(0,-.026,0),(1,1,.98),6);m.merge(u,(s*(W/2+.012),.300,z),ry=pi/2)
    for i,(w,h,y,z) in enumerate(((.66,.17,.665,-.70),(.54,.15,.800,-.71),(.42,.13,.920,-.72))):
        for s in((-1,1) if W>1.2 else (0,)):u=M();BW(u,'linen',w,h,w*.86,(0,0,0),(.97,.96,.92),r=h*.44,puff=h*.30,seg=.08);m.merge(u,(s*W*.245,y,z),ry=.0);T(m,'linen',[(s*W*.245-w*.40,y,z+w*.44),(s*W*.245+w*.40,y,z+w*.44)],.005,RD if i==1 else BL if i==2 else (1,1,1),4)
    return m
def dawsh():   # a little tank with a push valve over a basin in a painted stand, a mirror, a towel, a pail below
    m=M();W,D=.62,.44;C=W1
    for s in(-1,1):
        for z in(-1,1):ob(m,.045,.78,.045,s*(W/2-.03),0,z*(D/2-.03),C,'white')
    ob(m,W,.05,D,0,.76,0,C,'white',.008);ob(m,W-.05,.02,D-.05,0,.14,0,C,'white');[ob(m,W-.09,.07,.02,0,.69,z*(D/2-.02),C,'white') for z in(-1,1)];ob(m,W,.98,.025,0,.80,-D/2+.013,C,'white')
    saw(m,'white',[(-.31,0),(.31,0),(.31,.02),(.22,.05),(.12,.12),(0,.16),(-.12,.12),(-.22,.05),(-.31,.02)],0,.025,C,(0,1.78,-D/2+.013))
    L(m,'enamel',[(0,.012),(.10,.012),(.165,.075),(.175,.085),(.185,.085),(.185,.079),(.17,.066),(.105,-.0),(0,-.0)],(0,.812,.02),WH,n=32);T(m,'enamel',[(.185*cos(a),.897,.02+.185*sin(a)) for a in np.linspace(0,2*pi,33)],.005,BL,5)
    L(m,'enamel',[(0,0),(.02,.0),(.075,.025),(.085,.04),(.085,.225),(.080,.235),(0,.235)],(0,1.185,-.075),WH,n=28);L(m,'enamel',[(0,.05),(.012,.05),(.012,.03),(.05,.022),(.090,.004),(.090,0),(0,0)],(0,1.42,-.075),BL,n=28);T(m,'steel',[(0,1.19,-.075),(0,1.10,-.075)],.0055,(.8,.8,.8));S(m,'steel',.010,(0,1.098,-.075),(.8,.8,.8),8)
    ob(m,.36,.24,.012,0,1.50,-D/2+.03,OD,r=.004);pbx(m,'mirror',.30,.18,.004,(0,1.62,-D/2+.045),W1);ob(m,.16,.012,.09,.21,1.10,-D/2+.07,C,'white');X(m,'gloss',.065,.025,.045,(.21,1.125,-D/2+.07),(.86,.72,.44),r=.010)
    T(m,'steel',[(-W/2-.005,.66,-.12),(-W/2-.05,.66,-.12),(-W/2-.05,.66,.14),(-W/2-.005,.66,.14)],.006,(.8,.8,.8));BW(m,'linen',.022,.42,.20,(-W/2-.05,.46,.01),(.97,.96,.92),r=.008,seg=.1);[pbx(m,'linen',.024,.012,.202,(-W/2-.05,y,.01),RD) for y in(.285,.31,.335)]
    L(m,'enamel',[(0,.008),(.095,.008),(.130,.235),(.137,.240),(.137,.246),(.126,.246),(.100,.0),(0,0)],(0,.162,.02),WH,n=28);T(m,'enamel',[(.134*cos(a),.408,.02+.134*sin(a)) for a in np.linspace(0,2*pi,29)],.0045,BL,5);return m
def dabas():   # a wide copper pan with a long wooden handle, full of cherry jam, a spoon and a dish of foam
    m=M();L(m,'brass',[(0,.0),(.150,.0),(.172,.010),(.190,.075),(.200,.080),(.200,.084),(.186,.084),(.170,.014),(0,.006)],C=CU,n=36);L(m,'gloss',[(0,.056),(.10,.056),(.180,.054)],C=(.42,.03,.05),n=28);g=rnd(4)
    for i in range(34):a,r=g.uniform(0,2*pi),.165*sqrt(g.uniform());S(m,'gloss',.0095,(r*cos(a),.056,r*sin(a)),(.50,.04,.06),8,.7)
    T(m,'black',[(.19,.066,0),(.25,.086,0)],.007,IR);T(m,'oak',[(.245,.084,0),(.33,.112,0),(.43,.138,0)],.013,O_,9);T(m,'oak',[(-.02,.060,.04),(-.12,.092,.10),(-.235,.128,.165)],.0065,O_,7);S(m,'oak',.021,(-.005,.058,.032),O_,10,.4);return m
JR=[((.42,.05,.08),'gloss'),((.80,.36,.08),'gloss'),((.44,.52,.16),'gloss'),((.74,.12,.08),'gloss'),((.26,.06,.20),'gloss'),((.86,.66,.22),'gloss'),((.36,.46,.14),'gloss'),((.62,.16,.12),'gloss')]
def _jar(m,x,y,z,h,r,k,big=False):
    C,mt=JR[k%8]
    if z<-.05:L(m,mt,[(r*.96,0),(r*.96,h*.80),(r*.70,h*.88)],(x,y,z),C,n=10);L(m,'brass',[(r*.78,h*.88),(r*.78,h+.010),(0,h+.010)],(x,y,z),(.86,.80,.62),n=10);return   # the row behind
    L(m,'clear',[(r,0),(r,h*.80),(r*.74,h*.90),(r*.74,h)],(x,y,z),n=14)
    if k%8 in(2,3,6,7):   # cucumbers standing, tomatoes lying
        None
        for i in range(6):
            a=i*pi/3
            if k%4==2:T(m,mt,[(x+r*.62*cos(a),y+.02,z+r*.62*sin(a)),(x+r*.66*cos(a),y+h*.4,z+r*.66*sin(a)),(x+r*.60*cos(a),y+h*.74,z+r*.60*sin(a))],r*.27,C,5)
            else:[S(m,mt,r*.31,(x+r*.62*cos(a+j*.5),y+r*.32+j*r*.60,z+r*.62*sin(a+j*.5)),C,6) for j in range(max(1,int(h*.72/(r*.62))))]
    else:L(m,mt,[(r*.90,.006),(r*.90,h*.76),(0,h*.78)],(x,y,z),C,n=12)
    if k%3==0:L(m,'gingm',[(0,h+.012),(r*.80,h+.010),(r*.92,h-.004),(r*1.15,h-.028)],(x,y,z),(.95,.72,.72) if k%2 else (.62,.74,.92),n=12)
    else:L(m,'brass',[(0,h+.010),(r*.78,h+.010),(r*.80,h-.010)],(x,y,z),(.86,.80,.62),n=12)
def daprs():   # shelves of jars put up for the winter: cucumbers, tomatoes, jam; crates of apples and potatoes at the foot
    m=M();W,D,H=1.30,.36,1.92;C=(.96,.80,.56)
    for s in(-1,1):[X(m,'pine',.05,H,.05,(s*(W/2-.025),H/2,z*(D/2-.025)),C) for z in(-1,1)]
    ys=(.46,.86,1.22,1.56);[X(m,'pine',W,.028,D,(0,y+.014,0),C) for y in ys+(H-.03,)];k=0
    for j,(y,n,h,r) in enumerate(((.488,6,.27,.080),(.888,8,.22,.060),(1.248,8,.20,.058),(1.588,10,.15,.046))):
        for i in range(n):
            for zz in((-.07,.07) if j>1 else (.02,)):_jar(m,-W/2+.09+(W-.18)*(i+.5)/n,y,zz,h,r,k);k+=1 if zz>0 or j<2 else 0
        k+=3
    for q,(c,r) in enumerate((((.74,.16,.10),.036),((.72,.56,.36),.036))):
        x=-.31+.62*q;[pbx(m,'pine',.56,.07,.014,(x,y+.035,z),C) for y in(.03,.115,.20) for z in(-.16,.16)];[pbx(m,'pine',.014,.24,.306,(x+s*.273,.15,0),C) for s in(-1,1)];pbx(m,'pine',.55,.014,.31,(x,.027,0),C);pbx(m,'oak',.53,.16,.29,(x,.12,0),(.34,.22,.14));g=rnd(q+2)
        for a in range(7):
            for b in range(4):S(m,'gloss' if q==0 else 'smooth',r,(x-.225+.075*a,.215+.010*g.uniform(-1,1),-.108+.072*b),tuple(v*g.uniform(.80,1.1) for v in c),6)
    return m
def dastv(h=2.76):   # a tall stove of white tiles with blue flowers, a warm bench, an iron door with the fire behind it
    m=M();W,D=.96,.62;ob(m,W+.06,.10,D+.05,0,0,0,(.86,.86,.82),'white');b=[]
    def wall_(x0,x1,z,y0,y1,ax=0,s=1,n=4,k=6):
        L_=[((x0+(x1-x0)*i/n,(y0+y1)/2),(.005,y1-y0)) for i in range(1,n)]+[(((x0+x1)/2,y0+(y1-y0)*j/k),(x1-x0,.005)) for j in range(1,k)]
        for (c,y),(a_,b_) in L_:pbx(m,'white',*((a_,b_,.006) if ax==0 else (.006,b_,a_)),((c,y,z+s*.0090) if ax==0 else (z+s*.0090,y,c)),(.66,.67,.66))
        for i in range(n):
            for j in range(k):
                w=(x1-x0)/n;hh=(y1-y0)/k;c=x0+w*(i+.5);y=y0+hh*(j+.5);p=(c,y,z) if ax==0 else (z,y,c)
                if (i+j)%2==0:
                    o=s*.0095
                    for q in range(6):f=q*pi/3;a_,b_=.030*cos(f),.030*sin(f);pbx(m,'gloss',*((.022,.022,.002) if ax==0 else (.002,.022,.022)),((c+a_,y+b_,z+o) if ax==0 else (z+o,y+b_,c+a_)),BL)
                    pbx(m,'gloss',*((.018,.018,.003) if ax==0 else (.003,.018,.018)),((c,y,z+o) if ax==0 else (z+o,y,c)),(.86,.62,.18))
    y1=1.16;y2=h-.16;W2,D2=.80,.50;pbx(m,'gloss',W+.018,y1-.10,D+.018,(0,(y1+.10)/2,0),(.94,.95,.94));pbx(m,'gloss',W2+.018,y2-y1,D2+.018,(0,(y1+y2)/2,-(D-D2)/2),(.94,.95,.94));zf=D/2
    wall_(-W/2,W/2,zf,.10,y1,0,1,5,5);[wall_(-D/2,D/2,s*W/2,.10,y1,1,s,3,5) for s in(-1,1)];z2=zf-(D-D2);wall_(-W2/2,W2/2,z2,y1+.05,y2,0,1,4,7);[wall_(-D/2,-D/2+D2,s*W2/2,y1+.05,y2,1,s,2,7) for s in(-1,1)]
    ob(m,W+.05,.05,D+.03,0,y1,.01,(.30,.44,.74),'gloss',.012);ob(m,W2+.08,.05,D2+.04,0,y2,-(D-D2)/2+.01,(.30,.44,.74),'gloss',.012);ob(m,W2+.04,h-y2-.05,D2+.02,0,y2+.05,-(D-D2)/2,(.94,.95,.94),'white',.008)
    ob(m,.30,.30,.030,0,.34,zf+.004,IR,'black',.006);ob(m,.22,.19,.012,0,.40,zf+.030,(.16,.15,.15),'black');[pbx(m,'fire' if 0 else 'glow',.026,.13,.004,(x,.495,zf+.044),(1.0,.46,.12)) for x in(-.066,-.022,.022,.066)];ob(m,.30,.10,.026,0,.20,zf+.006,IR,'black',.004);S(m,'brass',.014,(.12,.49,zf+.050),BR,10);S(m,'brass',.011,(0,.25,zf+.040),BR,10)
    ob(m,.20,.18,.022,0,1.62,z2+.006,IR,'black',.004);S(m,'brass',.010,(.07,1.71,z2+.034),BR,8);ob(m,W+.10,.03,.34,0,.0,zf+.14,(.30,.30,.32),'steel',.004);return m
def davlk():   # felt boots by size on a low rack, one with an embroidered cuff
    m=M();W=.86;[ob(m,W,.022,.055,0,.10,z,O_,'pine',.004) for z in(-.10,-.02,.06,.14)];[ob(m,.03,.34,.34,s*(W/2-.015),0,.02,O_,'pine',.006) for s in(-1,1)];[ob(m,W,.022,.05,0,.30,z,O_,'pine') for z in(-.08,)]
    def boot(x,z,C,k=1.,cuff=None):
        for q in(-1,1):
            u=M();L(u,'wool',[(0,.0),(.044,.0),(.050,.02),(.048,.09),(.050,.20),(.060,.32),(.060,.335),(.052,.337),(.046,.24),(0,.235)],C=C,n=18);P=[(0,.040,.0),(0,.040,.05),(0,.037,.10),(0,.034,.145)];T(u,'wool',P,.040,C,10);S(u,'wool',.041,(0,.034,.148),C,12,.88);X(u,'rubber',.088,.012,.232,(0,.0,.065),(.12,.11,.11),r=.005)
            if cuff:[S(u,'wool',.010,(.057*cos(a),.29,.057*sin(a)),cuff,8) for a in np.linspace(.2,2*pi-.2,8)]
            for v in u.p if hasattr(u,'p') and 0 else ():pass
            m.merge(u,(x+q*.055*k,.124,z),ry=q*-.05,s=k) if k!=1. and 0 else m.merge(u,(x+q*.055,.124,z),ry=q*-.05)
    boot(-.29,-.03,(.36,.34,.33));boot(-.03,-.03,(.80,.76,.68),1.,RD);boot(.23,-.03,(.60,.20,.18),1.,(.96,.90,.74));return m
def damsh():   # a splint basket of mushrooms from the woods, with fern
    m=M();L(m,'basketw',[(0,.0),(.135,.0),(.160,.05),(.172,.145),(.176,.152),(.164,.152),(.150,.05),(.126,.012),(0,.012)],C=(1.0,.84,.60),n=30);T(m,'oak',[(-.168,.13,0),(-.160,.26,0),(-.09,.365,0),(0,.395,0),(.09,.365,0),(.160,.26,0),(.168,.13,0)],.009,O_,7);T(m,'oak',ring_(.171,.148,30),.009,O_,6);L(m,'oak',[(0,.118),(.150,.118)],C=(.24,.18,.12),n=18);g=rnd(6)
    for i in range(16):
        a=i*2.4;r=.030*sqrt(i);x,z=r*cos(a),r*sin(a);k=g.uniform(.8,1.25);C=((.44,.22,.10),(.80,.48,.14),(.60,.30,.13),(.72,.24,.12))[i%4];u=M();L(u,'smooth',[(0,.0),(.012*k,.0),(.015*k,.02),(.010*k,.046*k),(0,.046*k)],C=(.93,.89,.80),n=10);L(u,'smooth',[(0,.040*k),(.030*k,.036*k),(.033*k,.042*k),(.026*k,.060*k),(.012*k,.069*k),(0,.071*k)],C=C,n=14);m.merge(u,(x,.118+.012*(16-i)/16,z),rx=g.uniform(-.5,.5),rz=g.uniform(-.5,.5))
    for j in range(5):
        a=j*1.3+.4;p=np.array((.10*cos(a),.135,.10*sin(a)));d=np.array((cos(a),.30,sin(a)));s_=np.array((-sin(a),0,cos(a)))
        for q in range(6):
            c=p+d*.022*q;w=.030*(1-q/7)
            for e in(-1,1):V=np.array([c,c+s_*e*w+d*.012,c+s_*e*w*.6+d*.022]);n_=np.array((0,1.,0));F=np.array([(0,1,2),(0,2,1)]);m.add('smooth',V,F,V[:,[0,2]],(.20,.40,.12),np.tile(n_,(3,1)))
    return m
def dawhk():   # wall: a peg board with birch whisks, a felt hat and a wooden scoop for the bathhouse
    m=M();X(m,'pine',.92,.10,.022,(0,.0,.011),PN,r=.004);[T(m,'oak',[(x,.0,.02),(x,.012,.085)],.009,O_,7) for x in(-.36,-.12,.12,.36)];g=rnd(8)
    for x in(-.36,-.12):
        T(m,'bark',[(x,-.01,.06),(x,-.18,.06)],.017,(.92,.90,.86),8);T(m,'cord',[(x+.018*cos(a),-.17,.06+.018*sin(a)) for a in np.linspace(0,2*pi,11)],.006,(.80,.64,.40),5)
        for i in range(90):
            t=g.uniform(0,1)**.8;a=g.uniform(0,2*pi);r=(.022+.085*sin(pi*min(1,t*.85+.10)))*g.uniform(.4,1);c=np.array((x+r*cos(a),-.17-.36*t,.062+r*sin(a)*.62));l=.040;q=g.uniform(-.5,.5);d=np.array((sin(q)*l,-cos(q)*l,g.uniform(-.3,.3)*l));s_=np.array((cos(q),sin(q),0))*l*.42;V=np.array([c,c+d*.45+s_,c+d,c+d*.45-s_]);n_=np.array((cos(a)*.6,.2,abs(sin(a))*.6+.5));n_/=np.linalg.norm(n_);m.add('leafc',V,np.array([(0,1,2),(0,2,3),(0,2,1),(0,3,2)]),V[:,:2],tuple(np.array((.30,.44,.16))*g.uniform(.75,1.25)),np.tile(n_,(4,1)))
    L(m,'wool',[(.128,-.17),(.105,-.15),(.100,-.10),(.085,-.03),(.045,.02),(0,.03)][::1],(.12,-.02,.12),(.82,.78,.70),n=22);L(m,'wool',[(0,.024),(.043,.014),(.082,-.034),(.096,-.10),(.101,-.15),(.128,-.17)],(.12,-.02,.12),(.70,.66,.58),n=22)
    T(m,'oak',[(.36,.0,.06),(.36,-.30,.06)],.011,O_,8);L(m,'oak',[(0,-.085),(.050,-.085),(.056,.0),(.050,.0),(.044,-.075),(0,-.075)],(.36,-.31,.075),PN,n=20);return m
def datub():   # a coopered tub, a pail and a ladle for the washing room
    m=M()
    def tub(x,z,r,h,r2,C=PN,ears=True):
        n=22
        for i in range(n):
            a=2*pi*(i+.5)/n;w=2*pi*r2/n+.001;u=M();X(u,'pine',w,h+(.045 if ears and i in(0,11) else 0),.018,(0,(h+(.045 if ears and i in(0,11) else 0))/2,0),tuple(v*(1+.07*((i*5)%3-1)) for v in C),r=.002);k=atan2(r2-r,h);m.merge(u,(x+r*sin(a),0,z+r*cos(a)),rx=k,ry=0) if 0 else m.merge(u,(x+(r+r2)/2*sin(a),0,z+(r+r2)/2*cos(a)),ry=a)
        R=(r+r2)/2;cy(m,'pine',R-.006,.02,(x,.02,z),PN,n=22);[L(m,'steel',[(R+.0095,y),(R+.013,y+.001),(R+.013,y+.024),(R+.0095,y+.025)],(x,0,z),(.55,.55,.56),n=30) for y in(h*.16,h*.72)];cy(m,'gloss',R-.008,.004,(x,h*.62,z),(.42,.55,.58),n=22)
    tub(-.14,0,.25,.30,.25);tub(.30,.06,.135,.26,.135,PN,False);T(m,'cord',[(.165,.25,.06),(.18,.33,.06),(.30,.37,.06),(.42,.33,.06),(.435,.25,.06)],.007,(.80,.64,.40),6)
    T(m,'oak',[(-.10,.30,.10),(.0,.40,.16),(.10,.52,.22)],.010,O_,8);L(m,'oak',[(0,0),(.042,0),(.050,.055),(.045,.055),(.038,.008),(0,.008)],(-.14,.215,.07),O_,n=18);return m
def dapol(W=2.30):   # three wooden tiers to sit and lie on in the heat, a headrest, slats for the feet
    m=M();C=PN;D=1.14
    for j,(y,z0,z1) in enumerate(((.36,.20,.57),(.76,-.18,.24),(1.10,-.57,-.14))):
        n=4
        for i in range(n):w=(z1-z0)/n;X(m,'pine',W,.030,w-.014,(0,y+.015,z0+w*(i+.5)),tuple(v*(1+.05*((i+j)%2)) for v in C),r=.005)
        X(m,'pine',W-.04,.07,.03,(0,y-.035,z1-.03),C);[X(m,'pine',.05,y,.05,(x,y/2,z),C) for x in(-W/2+.05,0,W/2-.05) for z in(z1-.06,)]
        [X(m,'pine',.04,.06,z1-z0-.06,(x,y-.03,(z0+z1)/2),C) for x in(-W/2+.05,0,W/2-.05)]
        if j:[X(m,'pine',W-.10,.055,.018,(0,y-.1025-.12*q,z1-.075),C) for q in range(1)]
    [ob(m,.05,1.10,.05,x,0,-D/2+.03,C,'pine') for x in(-W/2+.05,W/2-.05)]
    for i in range(5):u=M();X(u,'pine',.030,.018,.36,(0,0,0),C,r=.003);m.merge(u,(-W/2+.10+.055*i,1.15+.032*i,-.355),rz=.52)
    return m
def dakam(h=2.24):   # a bathhouse stove: an iron body in a brick coat, a basket of stones on top, a water tank round the pipe
    m=M();W,D=.86,.80;ob(m,W+.30,.02,D+.30,0,0,.05,(.42,.42,.43),'steel',.003)
    for j in range(13):
        y=.02+j*.066
        for i in range(4):
            o=(i+.5*(j%2))*.215-.43+.1075;w=.205
            if j%2 and i==3:w=.0975;o=W/2-.0525
            if y<.40 and y>.10 and abs(o)<.16:continue
            pbx(m,'white',w,.058,.10,(o,y+.033,D/2-.05),W1)
            if j%2 and i==0:pbx(m,'white',.0975,.058,.10,(-W/2+.0525,y+.033,D/2-.05),W1)
    pbx(m,'white',W-.01,.86,D-.11,(0,.45,-.055),(.94,.90,.88));pbx(m,'white',W-.02,.85,.09,(0,.45,D/2-.056),(.52,.49,.47))
    ob(m,.34,.32,.03,0,.10,D/2+.004,IR,'black',.006);ob(m,.26,.21,.014,0,.16,D/2+.03,(.17,.16,.16),'black');[pbx(m,'glow',.028,.15,.004,(x,.265,D/2+.046),(1.0,.44,.10)) for x in(-.08,-.027,.027,.08)];T(m,'steel',[(.115,.20,D/2+.034),(.115,.22,D/2+.060),(.115,.30,D/2+.060),(.115,.32,D/2+.034)],.006,(.75,.75,.75))
    ob(m,W+.02,.03,D+.02,0,.88,0,(.22,.22,.23),'black',.006);z=.10;[T(m,'black',[(-.33,y,z-.24),(-.33,y,z+.24),(.33,y,z+.24),(.33,y,z-.24),(-.33,y,z-.24)],.008,IR) for y in(.97,1.05)];[T(m,'black',[(x,.91,zz),(x,1.06,zz)],.007,IR) for x in(-.33,-.11,.11,.33) for zz in(z-.24,z+.24)];g=rnd(12)
    for j in range(3):
        for i in range(6-j):
            for k in range(4-j):r=.062*g.uniform(.85,1.15);u=M();S(u,'stone',r,(0,0,0),tuple(np.array((.46,.46,.45))*g.uniform(.75,1.2)),9,.78);m.merge(u,(-.27+.108*i+.054*j,.955+.075*j,z-.17+.112*k+.05*j),ry=g.uniform(0,3))
    cy(m,'black',.062,h-.90,(0,.90,-.24),IR,n=20);L(m,'steel',[(.075,1.40),(.175,1.40),(.180,1.41),(.180,1.88),(.175,1.89),(.075,1.89)],(0,0,-.24),(.78,.79,.80),n=28);T(m,'brass',[(.14,1.44,-.12),(.15,1.44,-.06),(.15,1.41,-.05)],.009,BR,8);L(m,'black',[(.062,h-.03),(.11,h-.02),(.115,h),(.062,h)],(0,0,-.24),IR,n=20);return m
def dasof():   # a settee with a sawn back, striped linen on the seat, two embroidered cushions
    m=M();W,D=1.72,.72;C=W1
    for s in(-1,1):
        x=s*(W/2-.03);ob(m,.055,.60,.055,x,0,D/2-.05,C,'white');u=M();X(u,'white',.055,1.02,.055,(0,.51,0),C);m.merge(u,(x,0,-D/2+.085),rx=-.10);ob(m,.075,.032,D-.06,x,.60,-.01,C,'white',.010);[ob(m,.022,.24,.05,x,.36,z,C,'white') for z in(-.14,0,.14)]
    ob(m,W-.02,.085,.03,0,.27,D/2-.05,C,'white');ob(m,W-.02,.085,.03,0,.27,-D/2+.08,C,'white');[ob(m,.03,.085,D-.12,s*(W/2-.03),.27,0,C,'white') for s in(-1,1)];ob(m,W-.06,.02,D-.10,0,.345,0,O_,'pine')
    bz=lambda y:-D/2+.085-.10*y
    for y,h in((.50,.05),):u=M();X(u,'white',W-.10,h,.03,(0,0,0),C);m.merge(u,(0,y,bz(y)),rx=-.10)
    u=M();saw(u,'white',[(-W/2+.0,0),(W/2-.0,0),(W/2-.0,.07),(W/2-.18,.09),(W/2-.36,.15),(.24,.15),(.12,.21),(0,.24),(-.12,.21),(-.24,.15),(-W/2+.36,.15),(-W/2+.18,.09),(-W/2+.0,.07)],0,.03,C);m.merge(u,(0,.94,bz(.94)),rx=-.10);n=11
    for i in range(n):
        x=-W/2+.14+(W-.28)*i/(n-1);Q=[(.045,0),(.02,.06),(.045,.12),(.055,.20),(.02,.27),(.045,.34),(.045,.44)];u=M();saw(u,'white',[(-a,b) for a,b in Q]+[(a,b) for a,b in Q[::-1]],0,.018,C);m.merge(u,(x,.51,bz(.51)),rx=-.10)
    BW(m,'awnst',W-.12,.11,D-.14,(0,.42,.01),W1,r=.04,puff=.015,seg=.1)
    for s,c in((-1,RD),(1,BL)):
        u=M();BW(u,'linen',.40,.12,.40,(0,0,0),(.96,.94,.88),r=.05,puff=.05,seg=.08);[pbx(u,'linen',.026,.004,.026,(.052*(i-2),.112,.052*(j-2)),c) for i in range(5) for j in range(5) if (i+j)%2==0];m.merge(u,(s*.55,.68,-.13),rx=pi/2-.35,rz=0)
    return m
def dadry():   # wall: strings of apple rings and mushrooms drying on nails
    m=M();g=rnd(21);X(m,'pine',.86,.05,.020,(0,0,.010),PN,r=.003)
    for j,(x0,x1,dy) in enumerate(((-.38,-.02,.30),(.0,.38,.26),(-.30,.28,.42))):
        P=[(x0+(x1-x0)*t,-dy*4*t*(1-t),.035+.01*j) for t in np.linspace(0,1,17)];T(m,'cord',P,.0022,(.85,.74,.52),4)
        for i in range(1,16):
            p=P[i];
            if j!=1:u=M();T(u,'smooth',[(.024*cos(a),.024*sin(a),0) for a in np.linspace(0,2*pi,13)],.0085,(.93,.80,.52) if i%3 else (.86,.66,.38),6);m.merge(u,p,ry=g.uniform(.9,1.5),rx=g.uniform(-.2,.2))
            else:u=M();L(u,'smooth',[(0,.0),(.024,-.004),(.026,.002),(.016,.014),(0,.018)],C=(.46,.28,.15),n=10);T(u,'smooth',[(0,0,0),(0,-.026,0)],.007,(.90,.84,.72),6);m.merge(u,p,rz=g.uniform(-.6,.6),rx=.5)
    [T(m,'steel',[(x,.0,.018),(x,.0,.05)],.004,(.7,.7,.7),5) for x in(-.38,-.30,-.02,.0,.28,.38)];return m
def dacsk():   # an oak cask of cucumbers in brine, a wooden lid with a stone on it, dill hung over the edge
    m=M();R,H=.24,.62;n=20
    for i in range(n):a=2*pi*(i+.5)/n;L(m,'oak',[(0,0)],n=3) if 0 else None
    L(m,'oak',[(0,.02),(R-.03,.02),(R-.030,0),(R-.012,0),(R+.012,.16),(R+.022,.31),(R+.012,.46),(R-.012,H),(R-.034,H),(R-.022,H-.10),(0,H-.10)],C=O_,n=28);[L(m,'steel',[(r-.002,y),(r+.004,y),(r+.004,y+.032),(r-.002,y+.032)],C=(.42,.42,.43),n=30) for r,y in((R+.002,.07),(R+.016,.18),(R+.016,.40),(R+.002,.51))]
    for i in range(9):a=i*.7;r=.05+.10*((i*3)%4)/4;T(m,'gloss',[(r*cos(a)-.045*cos(a+1),H-.088,r*sin(a)-.045*sin(a+1)),(r*cos(a),H-.080,r*sin(a)),(r*cos(a)+.045*cos(a+1),H-.088,r*sin(a)+.045*sin(a+1))],.017,(.30,.40,.12),8)
    u=M();slab(u,'pine',np.array([(.195*cos(a),.195*sin(a)) for a in np.linspace(0,2*pi,25)[:-1]][:13]),0,.018,PN,.003);m.merge(u,(0,H-.055,-.02));S(m,'stone',.075,(-.02,H+.005,.07),(.50,.50,.48),12,.62)
    T(m,'smooth',[(.12,H-.07,.10),(.19,H+.02,.16),(.235,H-.03,.20),(.245,H-.14,.215)],.004,(.36,.50,.18),5);[T(m,'smooth',[(.12,H-.07,.10),(.12+.05*cos(a),H-.045,.10+.05*sin(a))],.0022,(.44,.54,.16),4) for a in np.linspace(0,2*pi,9)[:-1]];return m
PT=['#ffffff','#8fb0a4','#d9b45a','#7f97b5','#c8644e'];FB=['#ffffff','#c95f4f','#6f8fb0','#d9b45a','#6f9a7a'];_n='Dacha'
add12(_n,'Heating and cooling',[('da_stv','Tall stove of white and blue tiles','tiled heater masonry fire warm '+_k,dastv),('da_kam','Bathhouse stove with stones and a water tank','sauna steam brick fire '+_k,dakam)])
add12(_n,'Seating',[('da_sof','Settee with a sawn wooden back','sofa bench couch stripes cushions '+_k,dasof,PT),('da_rok','Willow rocking chair','rocker wicker armchair '+_k,darok,FB),('da_pol','Three-tier bench for a steam room','sauna bathhouse wood '+_k,dapol)])
add12(_n,'Beds',[('da_bed','Iron bed with a tower of pillows','queen double white lace '+_k,dabed,FB),('da_be2','Iron bed for one with a tower of pillows','single twin white lace '+_k,O(dabed,W=.92),FB)])
add12(_n,'Tables',[('da_tab','Round table under a cloth with a lace edge','dining veranda tea linen '+_k,datab)])
add12(_n,'Storage',[('da_buf','Carved buffet with glass doors','sideboard china cabinet dishes hutch '+_k,dabuf),('da_prs','Shelves of pickles and jam','preserves canning jars cellar pantry apples potatoes '+_k,daprs),('da_vlk','Felt boots on a rack','shoes winter wool hall '+_k,davlk)])
add12(_n,'Bathroom',[('da_wsh','Washstand with a push-valve tank','sink basin enamel mirror towel pail '+_k,dawsh,PT),('da_tub','Wooden tub, pail and ladle','bathhouse sauna wash '+_k,datub)])
add12(_n,'Dishes',[('da_sam','Samovar with a teapot on top','tea brass urn hot water glasses '+_k,dasam),('da_bas','Copper pan of cherry jam','preserves pot cooking kitchen '+_k,dabas)])
add12(_n,'Food',[('da_msh','Basket of mushrooms','forest woods fern harvest '+_k,damsh),('da_csk','Cask of cucumbers in brine','pickles barrel cellar dill '+_k,dacsk)])
add12(_n,'Lamps',[('da_lam','Wide cloth lampshade with a fringe','ceiling pendant light table '+_k,dalam,['#f0a860','#e8c890','#c95f4f','#8fb08a'])],'c')
add12(_n,'Little things',[('da_whk','Birch whisks on a peg board','bathhouse sauna steam felt hat scoop '+_k,dawhk),('da_dry','Apple rings and mushrooms drying','kitchen strings harvest '+_k,dadry)],'w')
LAMP.update(da_lam=(2,2.0))
KIT2+=KIT12[K105:]
