"""For the palace round a long pool: the pool itself and its myrtle hedges, a marble bowl with a jet, inlaid wood, pierced lanterns, tall jars with wings, a marble bath. Geometry only; our own designs."""
from math import pi,sin,cos
_v=open(__file__.replace('kit2.py','kit133.py')).read();exec(_v[_v.index('from math'):_v.index('K133=')]);exec(_v[_v.index('def rod('):_v.index('def ger(')])
K134=len(KIT12);_k='palace granada moorish andalusian spain court '
MB_=(.86,.82,.73);WD=(.17,.075,.035);WL=(.42,.22,.10);IV=(.74,.66,.50);BL=(.035,.10,.34);GO=(.80,.55,.18);GN=(.06,.26,.17);CR=(.90,.84,.68);TE=(.05,.30,.32);RD=(.45,.07,.05);WA=(.45,.72,.74)
def star(m,mat,al,x,y,z,r,C,t=.003):   # two squares turned over each other: al 'f' on a front, 't' on a top
    for i,a in enumerate((0,pi/4)):
        o=M();s=r*1.42;b_(o,mat,s,s if al=='f' else t,t if al=='f' else s,0,0,0,C,0);o2=M();m.merge(o,(x,y+(0 if al=='f' else i*.0006),z+(i*.0006 if al=='f' else 0)),0 if al=='f' else a,1.,0,a if al=='f' else 0)
def inlay(m,al,x,y,z,w,h,p=.12):   # a field of stars in bone and wood with fine lines between
    nx=max(1,round(w/p));ny=max(1,round(h/p));px,py=w/nx,h/ny;L_=(lambda u,v,a,b,C,d:b_(m,'gloss',a,b,.002,x+u,y+v,z+d,C,0)) if al=='f' else (lambda u,v,a,b,C,d:b_(m,'gloss',a,.002,b,x+u,y+d,z+v,C,0))
    for i in range(nx+1):L_(-w/2+px*i,0,.004,h,IV,.0012)
    for j in range(ny+1):L_(0,-h/2+py*j,w,.004,IV,.0014)
    for i in range(nx):
        for j in range(ny):
            u,v=-w/2+px*(i+.5),-h/2+py*(j+.5);r=min(px,py)*.40;C=(IV,GO)[(i+j)%2];q=(x+u,y+v,z+.003) if al=='f' else (x+u,y+.003,z+v);star(m,'gloss',al,*q,r,C);q=(q[0],q[1],q[2]+.0022) if al=='f' else (q[0],q[1]+.0022,q[2]);star(m,'gloss',al,*q,r*.52,(BL,GN)[(i+j)%2])
def pool():
    m=M();W,D=2.70,7.00;r=.30
    for s in(-1,1):b_(m,'stone',r,.10,D,s*(W/2-r/2),.05,0,MB_,.012);b_(m,'stone',W-2*r+.01,.10,r,0,.05,s*(D/2-r/2),MB_,.012)
    n=round((D-2*r)/.20);w=(D-2*r)/n
    for s in(-1,1):   # a line of small tiles just above the water
        for i in range(n):b_(m,'gloss',.012,.05,w-.008,s*(W/2-r-.004),.055,-D/2+r+w*(i+.5),(BL,TE,GO,TE)[i%4],0)
        k=round((W-2*r)/.20);w2=(W-2*r)/k
        for i in range(k):b_(m,'gloss',w2-.008,.05,.012,-W/2+r+w2*(i+.5),.055,s*(D/2-r-.004),(BL,TE,GO,TE)[i%4],0)
    b_(m,'gloss',W-2*r+.02,.012,D-2*r+.02,0,.008,0,(.03,.16,.18),0);b_(m,'water',W-2*r,.004,D-2*r,0,.055,0,(.16,.40,.40),0)
    for s in(-1,1):   # at each end a round marble dish set level with the floor, its water running into the pool
        L(m,'stone',[(0,.10),(.13,.102),(.145,.108),(.15,.125),(.17,.125),(.17,.10)],(0,0,s*(D/2-r/2)),(.92,.90,.84),24);L(m,'water',[(0,.114),(.145,.114)],(0,0,s*(D/2-r/2)),(.6,.8,.8),20);L(m,'clear',[(.010,.10),(.012,.20),(.022,.26),(.035,.255),(.050,.20),(.060,.12)],(0,0,s*(D/2-r/2)),(.92,.97,1),12);b_(m,'gloss',.05,.006,.10,0,.100,s*(D/2-r+.02),TE,0)
    return m
def hedge(L_=2.30,sd=0):   # clipped myrtle in a marble edging
    m=M();W=.62;H=.56;rr=np.random.RandomState(sd)
    for s in(-1,1):b_(m,'stone',L_,.13,.06,0,.065,s*(W/2-.03),MB_,.01);b_(m,'stone',.06,.13,W-.12,s*(L_/2-.03),.065,0,MB_,.01)
    b_(m,'soil',L_-.12,.02,W-.12,0,.09,0,(.22,.14,.09),0);b_(m,'leafm',L_-.20,H-.16,W-.20,0,.10+(H-.16)/2,0,(.030,.085,.030),.05)
    P=[];D=[];N=[];C=[];a,b,h=L_/2-.09,W/2-.09,H-.03
    for _ in range(760):
        t=rr.uniform();ar=np.array([2*a*2*b,2*2*a*(h-.13),2*2*b*(h-.13)]);k=rr.choice(3,p=ar/ar.sum());u=rr.uniform(-1,1);v=rr.uniform();s=1 if rr.uniform()<.5 else -1
        p,n=(((u*a,h,(2*v-1)*b),(0,1,0)),((u*a,.13+v*(h-.13),s*b),(0,.2,s)),((s*a,.13+v*(h-.13),u*b),(s,.2,0)))[k];n=np.array(n,float)+rr.normal(size=3)*.35;n/=np.linalg.norm(n);d=rr.normal(size=3);d-=n*(d@n);d/=np.linalg.norm(d);d=d*.8+n*.25;nn=n-d*(n@d);nn/=np.linalg.norm(nn);P.append(np.array(p)-d*.03);D.append(d);N.append(nn);g=rr.uniform(.7,1.25);C.append((.055*g,.19*g,.055*g))
    leaf_(m,P,D,N,.075,.036,C)
    for _ in range(26):p=(rr.uniform(-a,a),h+.012,rr.uniform(-b,b));[S(m,'petal',.009,(p[0]+.011*cos(j*1.257),p[1],p[2]+.011*sin(j*1.257)),(.92,.92,.88),.6,5) for j in range(5)]
    return m
def bowl_():   # a shallow scalloped bowl of marble in the floor
    m=M();n=16;L(m,'stone',[(0,0),(.66,0),(.66,.05),(.60,.07),(0,.07)],(0,0,0),MB_,8);L(m,'stone',[(0,.07),(.20,.07),(.16,.12),(.20,.18),(.46,.27),(.50,.31),(.485,.325),(.44,.29),(.18,.225),(0,.215)],(0,0,0),(.92,.90,.84),40)
    for i in range(n):a=2*pi*i/n;S(m,'stone',.052,(.475*cos(a),.305,.475*sin(a)),(.92,.90,.84),.6,8)
    L(m,'water',[(0,.285),(.43,.285)],(0,0,0),(.6,.8,.8),32);L(m,'stone',[(0,.21),(.05,.21),(.035,.32),(.045,.35),(0,.36)],(0,0,0),(.92,.90,.84),14);L(m,'clear',[(.010,.35),(.013,.52),(.028,.60),(.050,.595),(.075,.52),(.095,.38),(.105,.29)],(0,0,0),(.92,.97,1),16);return m
def divan():   # a low bench with cushions for the lookout room and the hall
    m=M();W,D=2.05,.84;b_(m,'oak',W,.24,D,0,.12,0,WD,.006);inlay(m,'f',0,.125,D/2+.001,W-.10,.15,.15);BW(m,'velvet',W-.02,.16,D-.02,(0,.32,0),(.95,.95,.95),r=.05,puff=.02)
    for i in range(4):x=-W/2+W/4*(i+.5);o=M();BW(o,'velvet',W/4-.03,.40,.15,(0,.20,0),((.95,)*3,(.62,)*3)[i%2],r=.06,puff=.03);m.merge(o,(x,.40,-D/2+.11),0,1.,-.18,0)
    for s in(-1,1):cZ(m,'velvet',.088,D-.24,s*(W/2-.10),.485,.08,(.62,)*3,None,16)
    for i in range(41):rod(m,'cotton',(-W/2+.02+(W-.04)*i/40,.25,D/2+.004),(-W/2+.02+(W-.04)*i/40,.19,D/2+.010),.005,GO,5)
    return m
def hip():   # a folding armchair: curved legs that cross, leather seat and back, stars of bone
    m=M();W=.60;h=.46
    for z in(-.22,.22):
        for s in(-1,1):
            T(m,'oak',[(s*W*.46,.02,z),(s*W*.36,.16,z),(s*.02,.30,z),(-s*W*.36,.43,z),(-s*W*.485,.60,z),(-s*W*.46,.76,z)],.024,10,WD,k=6);S(m,'oak',.034,(s*W*.46,.76,z),WL,1,10)
        cZ(m,'gloss',.036,.056,0,.305,z,IV,None,16);cZ(m,'gloss',.020,.062,0,.305,z,GO,None,12)
    for s in(-1,1):b_(m,'oak',.055,.04,.56,s*W*.46,.02,0,WD,.01);b_(m,'oak',.062,.034,.60,s*W*.46,.785,.0,WD,.012);[b_(m,'gloss',.018,.003,.018,s*W*.46,.8035,-.24+.06*i,(IV,GO)[i%2],0) for i in range(9)]
    P=[(-W*.40,.455),(-W*.2,.425),(0,.415),(W*.2,.425),(W*.40,.455)]
    for (a,b),(c,d) in zip(P,P[1:]):o=M();l=((c-a)**2+(d-b)**2)**.5;b_(o,'leather',l+.006,.014,.46,0,0,0,(.42,.13,.07),.002);m.merge(o,((a+c)/2,(b+d)/2,0),0,1.,0,atan_(d-b,c-a))
    o=M();b_(o,'leather',W*.94,.27,.014,0,0,0,(.42,.13,.07),.004);[b_(o,'brass',.014,.014,.018,x*W*.45,y*.115,0,(.9,.7,.34),.004) for x in(-1,-.6,-.2,.2,.6,1) for y in(-1,1)];m.merge(o,(0,.93,-.285),0,1.,-.12,0)
    for s in(-1,1):rod(m,'oak',(s*W*.46,.77,-.25),(s*W*.46,1.09,-.31),.020,WD,10);S(m,'gloss',.026,(s*W*.46,1.10,-.312),IV,1.1,10)
    star(m,'gloss','f',0,.925,-.268,.05,GO);return m
def atan_(a,b):
    from math import atan2;return atan2(a,b)
def cupb():   # a tall cupboard for clothes or dishes: two doors with stars in bone
    m=M();W,D,H=1.20,.52,2.05;ZF=D/2
    for s in(-1,1):b_(m,'oak',.045,H-.16,D-.03,s*(W/2-.022),.08+(H-.16)/2,-.015,WD,.003)
    b_(m,'oak',W,.09,D,0,.045,0,WD,.006);b_(m,'oak',W+.07,.05,D+.05,0,H-.055,0,WD,.008);b_(m,'oak',W+.12,.035,D+.08,0,H-.018,0,WD,.008);b_(m,'oak',W-.08,H-.16,.015,0,.08+(H-.16)/2,-D/2+.01,WL,0)
    for y in(.10,.55,.98,1.40,1.80):b_(m,'oak',W-.09,.022,D-.06,0,y,-.015,WL,.002)
    n=13
    for i in range(n):x=-W/2+W*(i+.5)/n;b_(m,'gloss',.03,.03,.02,x,H-.10,ZF+.006,(IV,GO)[i%2],.002)
    for e in(-1,1):
        w=W/2-.048;x=e*(w/2+.002);y=.985;h=1.76;b_(m,'oak',w-.004,h,.020,x,y,ZF-.016,WD,.002)
        for yy,hh in((.56,.72),(1.43,.72)):
            for q in(-1,1):b_(m,'oak',.018,hh+.03,.010,x+q*(w/2-.065),yy,ZF-.002,WL,.002);b_(m,'oak',w-.13,.018,.010,x,yy+q*(hh/2+.005),ZF-.002,WL,.002)
            inlay(m,'f',x,yy,ZF-.0055,w-.17,hh-.05,.115)
        S(m,'brass',.016,(e*.040,1.0,ZF+.014),(.9,.68,.32),1,12);ring(m,'brass',.022,.004,(e*.040,.975,ZF+.018),(.9,.68,.32),16,pi/2)
    return m
def chest():
    m=M();W,D,H=1.18,.56,.62;b_(m,'oak',W+.05,.08,D+.04,0,.04,0,WD,.008)
    for s in(-1,1):b_(m,'oak',W,.40,.022,0,.28,s*(D/2-.011),WD,.003);b_(m,'oak',.022,.40,D-.04,s*(W/2-.011),.28,0,WD,.003)
    b_(m,'oak',W-.03,.02,D-.03,0,.09,0,WL,.002);b_(m,'oak',W+.05,.06,D+.05,0,.515,0,WD,.010);b_(m,'oak',W-.04,.04,D-.04,0,.56,0,WD,.012)
    inlay(m,'f',0,.28,D/2+.0005,W-.12,.30,.15);inlay(m,'t',0,.5805,0,W-.16,D-.16,.15);b_(m,'brass',.10,.10,.010,0,.44,D/2+.028,(.9,.68,.32),.003);star(m,'brass','f',0,.44,D/2+.034,.03,(.9,.68,.32));return m
def lant(k=1.):   # a tall lantern of pierced brass: three tiers with panes of colored glass
    m=M();rod(m,'brass',(0,1.30*k,0),(0,1.62*k,0),.007,(.85,.62,.28));L(m,'brass',[(0,1.60*k),(.05,1.60*k),(.05,1.62*k),(0,1.62*k)],(0,0,0),(.85,.62,.28),16);BR=(.82,.58,.25)
    for r0,r1,y0,y1,n in((.10,.17,.0,.13,8),(.17,.27,.13,.36,8),(.27,.27,.36,.72,8),(.27,.13,.72,.95,8),(.13,.13,.95,1.12,8),(.13,.02,1.12,1.32,8)):
        r0,r1,y0,y1=r0*k,r1*k,y0*k,y1*k
        for i in range(n):
            a,b=2*pi*i/n,2*pi*(i+1)/n;A=(r0*cos(a),y0,r0*sin(a));B=(r0*cos(b),y0,r0*sin(b));C_=(r1*cos(b),y1,r1*sin(b));D_=(r1*cos(a),y1,r1*sin(a));rod(m,'brass',A,D_,.007*k,BR,6);rod(m,'brass',A,B,.007*k,BR,6);rod(m,'brass',D_,C_,.007*k,BR,6)
            q=lambda u,v,z_=1.:tuple(((1-v)*((1-u)*np.array(A)+u*np.array(B))+v*((1-u)*np.array(D_)+u*np.array(C_)))*np.array((z_,1,z_)));rod(m,'brass',q(0,0),q(1,1),.004*k,BR,5);rod(m,'brass',q(1,0),q(0,1),.004*k,BR,5)
            P=np.array([q(.02,.02,.97),q(.98,.02,.97),q(.98,.98,.97),q(.02,.98,.97)]);nn=np.cross(P[2]-P[0],P[1]-P[0]);nn=nn/(np.linalg.norm(nn)+1e-9);nn=nn if nn@np.array((cos((a+b)/2),0,sin((a+b)/2)))>0 else -nn;F=np.array([[0,2,1],[0,3,2]]);F=F if np.cross(P[2]-P[0],P[1]-P[0])@nn>0 else F[:,::-1];c=((.95,.55,.12),(.20,.45,.80),(.25,.62,.35),(.80,.20,.12))[(i+n)%4];m.add('shade' if i%2 else 'clear',P,F,np.zeros((4,2)),np.tile(c,(4,1)),np.tile(nn,(4,1)))
    S(m,'glow',.055*k,(0,.54*k,0),(1,.80,.50),1.2,12);S(m,'brass',.022*k,(0,-.02*k,0),BR,1.2,10);return m
def jar(h=1.30):   # a tall jar with two flat wings: cream ground, gold and blue bands
    m=M();k=h/1.30;P=[(0,0),(.085,0),(.085,.02),(.075,.05),(.11,.16),(.20,.42),(.255,.66),(.262,.78),(.235,.88),(.16,.95),(.105,.99),(.095,1.04),(.105,1.22),(.145,1.28),(.150,1.30),(.135,1.30),(.095,1.22),(.085,1.05),(0,1.05)];L(m,'gloss',[(r*k,y*k) for r,y in P],(0,0,0),CR,32)
    prof=lambda y:float(np.interp(y,[p[1] for p in P[1:14]],[p[0] for p in P[1:14]]))
    for y,hh,C in((.22,.03,GO),(.36,.014,BL),(.60,.012,BL),(.71,.012,BL),(.90,.02,GO),(1.02,.016,BL),(1.24,.02,GO)):L(m,'gloss',[(prof(y-hh/2)*k+.001,(y-hh/2)*k),(prof(y-hh/2)*k+.003,(y-hh/2)*k),(prof(y+hh/2)*k+.003,(y+hh/2)*k),(prof(y+hh/2)*k+.001,(y+hh/2)*k)],(0,0,0),C,32)
    def dot(a,y,r,C,d=.003):R=prof(y)+d;o=M();s=r*1.42;[(b_(o,'gloss',s,s,.004,0,0,0,C,0)) for _ in(0,)];[m.merge(o,(R*cos(a)*k,y*k,R*sin(a)*k),pi/2-a,k,0,t) for t in(0,pi/4)]
    for i in range(14):a=2*pi*i/14;dot(a,.655,.030,GO if i%2 else BL);dot(a+pi/14,.48,.034,BL if i%2 else GO);dot(a+pi/14,.82,.028,GO if i%2 else BL);dot(a,.29,.018,BL)
    for i in range(8):a=2*pi*i/8;dot(a,1.13,.020,(GO,BL)[i%2])
    for s in(-1,1):   # the wings
        Q=[(.10,1.17),(.17,1.20),(.25,1.14),(.29,1.02),(.285,.90),(.245,.82),(.20,.90),(.135,.975),(.10,1.02)];n=len(Q)
        for z,sg in((.012,1),(-.012,-1)):
            V=np.array([(s*.19*k,1.03*k,z*k)]+[(s*x*k,y*k,z*k) for x,y in Q]);F=np.array([[0,1+i,1+(i+1)%n] for i in range(n)]);v=np.cross(V[F[0][1]]-V[0],V[F[0][2]]-V[0]);F=F if v[2]*sg>0 else F[:,::-1];m.add('gloss',V,F,np.zeros((len(V),2)),np.tile(CR,(len(V),1)),np.tile((0,0,float(sg)),(len(V),1)))
        T(m,'gloss',[(s*x*k,y*k,0) for x,y in Q],.013*k,8,GO,k=2)
        for z in(-.014,.014):star(m,'gloss','f',s*.205*k,1.05*k,z*k,.036*k,BL)
    return m
def dishes():   # three wide dishes with a golden shine, for a wall
    m=M()
    for j,(x,y,r) in enumerate(((-.30,.0,.24),(.22,.14,.19),(.20,-.22,.16))):
        o=M();L(o,'gloss',[(0,.012),(r*.55,.014),(r*.70,.034),(r,.045),(r,.052),(r*.68,.042),(r*.52,.022),(0,.020)],(0,0,0),CR,36);C1,C2=(GO,BL) if j%2==0 else (BL,GO);yy=.0235
        for i in range(12):a=2*pi*i/12;b=M();b_(b,'gloss',r*.12,.003,r*.12,0,0,0,C1 if i%2 else C2,0);o.merge(b,(r*.84*cos(a),.049,r*.84*sin(a)),-a+pi/4,1.,0,0)
        ring(o,'gloss',r*.985,.005,(0,.052,0),C1,36,0);ring(o,'gloss',r*.56,.004,(0,.027,0),C2,30,0);star(o,'gloss','t',0,yy,0,r*.36,C1);star(o,'gloss','t',0,yy+.004,0,r*.22,CR);star(o,'gloss','t',0,yy+.008,0,r*.13,C2);m.merge(o,(x,y,0),0,1.,pi/2,0)
    return m
def bath_():   # a marble bath with a wide rim, a step to climb in, tiles along its foot
    m=M();W,D,H=2.10,1.30,.56;t=.17
    for s in(-1,1):b_(m,'stone',W,H,t,0,H/2,s*(D/2-t/2),MB_,.02);b_(m,'stone',t,H-.004,D-2*t+.02,s*(W/2-t/2),H/2-.002,0,MB_,.018)
    b_(m,'stone',W-.2,.05,D-.2,0,.05,0,MB_,.004);b_(m,'water',W-2*t,.004,D-2*t,0,.42,0,(.55,.78,.78),0);b_(m,'stone',.95,.24,.32,0,.12,D/2+.16,MB_,.015)
    n=14;w=(W-.12)/n
    for i in range(n):
        x=-W/2+.06+w*(i+.5)
        if abs(x)>.50:b_(m,'gloss',w-.01,w-.01,.006,x,.14,D/2+.002,(BL,CR)[i%2],0);star(m,'gloss','f',x,.14,D/2+.0065,w*.30,(GO,TE)[i%2])
    cZ(m,'brass',.022,.20,-W/2+.40,.68,-D/2+.18,(.85,.62,.28),None,14);rod(m,'brass',(-W/2+.40,.56,-D/2+.09),(-W/2+.40,.70,-D/2+.09),.018,(.85,.62,.28),10);[S(m,'brass',.026,(-W/2+.40+s*.10,.62,-D/2+.09),(.85,.62,.28),1,10) for s in(-1,1)];return m
def bed():   # a wide low bed under a light canopy
    m=M();W,D,H=1.86,2.16,2.18;b_(m,'oak',W,.28,D,0,.20,0,WD,.008);inlay(m,'f',0,.20,D/2+.001,W-.14,.17,.17)
    for x in(-1,1):
        for z in(-1,1):X_,Z_=x*(W/2-.05),z*(D/2-.05);L(m,'oak',[(0,0),(.05,0),(.05,.36),(.035,.42),(.045,.50),(.028,.60),(.026,1.0),(.036,1.03),(.026,1.06),(.024,H-.12),(.04,H-.08),(.04,H-.03),(0,H-.03)],(X_,0,Z_),WD,14);S(m,'brass',.034,(X_,H+.01,Z_),(.85,.62,.28),1.2,12)
    for s in(-1,1):b_(m,'oak',W-.10,.045,.045,0,H-.06,s*(D/2-.05),WD,.006);b_(m,'oak',.045,.045,D-.10,s*(W/2-.05),H-.06,0,WD,.006)
    b_(m,'oak',W-.10,.62,.035,0,.66,-D/2+.05,WD,.008);inlay(m,'f',0,.70,-D/2+.069,W-.34,.42,.21);BW(m,'cotton',W-.12,.22,D-.14,(0,.44,.01),(.95,)*3,r=.07,puff=.02);BW(m,'velvet',W-.07,.07,D*.60,(0,.535,D*.17),(.98,)*3,r=.03,puff=.02);BW(m,'velvet',W-.06,.26,.03,(0,.42,D/2+.005),(.98,)*3,r=.012)
    for s in(-1,1):BW(m,'velvet',.03,.24,D*.60,(s*(W/2-.03),.44,D*.17),(.98,)*3,r=.012);BW(m,'linen',.74,.17,.44,(s*.42,.63,-D/2+.34),(.95,.93,.88),r=.07,puff=.05)
    n=9
    for i in range(n):   # cloth laid over the frame in soft waves
        z0=-D/2+.05+(D-.10)*i/n;z1=-D/2+.05+(D-.10)*(i+1)/n;T_=5
        for j in range(T_):
            f=lambda t:H-.035-.05*sin(pi*t);a,b=j/T_,(j+1)/T_;P=np.array([(-W/2+.05+(W-.1)*q,f(z_t),z_) for z_t,z_ in((a,z0+(z1-z0)*a),(b,z0+(z1-z0)*b)) for q in(0,1)]);nn=np.array((0,1.,0));F=np.array([[0,2,1],[1,2,3]]);m.add('linen',P,F,P[:,[0,2]],np.tile((.90,.86,.76),(4,1)),np.tile(nn,(4,1)));m.add('linen',P-nn*.002,F[:,::-1],P[:,[0,2]],np.tile((.80,.76,.66),(4,1)),np.tile(-nn,(4,1)))
    for x in(-1,1):
        for z in(-1,1):   # tied curtains at the posts
            for i in range(5):a=2*pi*i/5;c=(x*(W/2-.05),z*(D/2-.05));T(m,'linen',[(c[0]+.055*cos(a),H-.07,c[1]+.055*sin(a)),(c[0]+.05*cos(a),1.5,c[1]+.05*sin(a)),(c[0]+.032*cos(a),1.02,c[1]+.032*sin(a)),(c[0]+.055*cos(a),.75,c[1]+.055*sin(a)),(c[0]+.065*cos(a),.38,c[1]+.065*sin(a))],.036,6,(.90,.86,.76),k=4)
            ring(m,'cotton',.052,.012,(x*(W/2-.05),1.02,z*(D/2-.05)),GO,18,0)
    return m
_n='Granada palace';_1=['#ffffff'];_V=['#7a2f2a','#2f5a86','#3f6f5a','#b8863a','#5a3f6a','#e4d6b8']
add12(_n,'Outdoors',[('na_pol','Long marble pool for a court','water basin reflecting '+_k,pool,_1),('na_hdg','Clipped myrtle hedge in a marble edge','plant green garden '+_k,hedge,_1),('na_bwl','Low marble bowl with a small jet','fountain water '+_k,bowl_,_1)])
add12(_n,'Seating',[('na_div','Low divan with cushions','bench sofa daybed inlaid '+_k,divan,_V),('na_hip','Folding armchair with curved legs','leather inlaid chair '+_k,hip,_1)])
add12(_n,'Storage',[('na_cup','Tall cupboard inlaid with stars','cabinet wardrobe armoire bone '+_k,cupb,_1),('na_che','Chest inlaid with stars','trunk blanket bone '+_k,chest,_1)])
add12(_n,'Beds',[('na_bed','Canopy bed inlaid with stars','double curtains '+_k,bed,_V)])
add12(_n,'Lamps',[('na_lan','Tall brass lantern with colored panes','ceiling pendant light '+_k,lant,_1),('na_ln2','Small brass lantern with colored panes','ceiling pendant light '+_k,lambda:lant(.60),_1)],'c')
add12(_n,'Little things',[('na_jar','Tall jar with wings','vase ceramic gold blue luster '+_k,jar,_1),('na_jr2','Small jar with wings','vase ceramic gold blue luster '+_k,lambda:jar(.52),_1)])
add12(_n,'Wall art',[('na_dsh','Three dishes with a golden shine','plates ceramic luster '+_k,dishes,_1)],'w')
add12(_n,'Bathroom',[('na_bth','Marble bath with a wide rim','tub water '+_k,bath_,_1)])
LAMP.update(na_lan=(1.06,1.25),na_ln2=(.62,.7))
KIT2+=KIT12[K134:]
