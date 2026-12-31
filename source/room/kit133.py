"""For the Andalusian patio house: painted chairs with rush seats, the round table with its long skirt, blue flowerpots for the wall, tiled bench and wall fountain, a wellhead, fans, everyday food. Our own designs."""
from math import pi,sin,cos
_t=open(__file__.replace('kit2.py','kit121.py')).read();_u=_t;exec(_u[_u.index('_t=open'):_u.index('K121=')]);exec(_u[_u.index('def b_('):_u.index('def kim(')])
K133=len(KIT12);_k='andalusian spain spanish seville cordoba patio '
WN=(.92,.92,.90);WD=(.30,.15,.08);WL=(.55,.32,.17);IR=(.07,.07,.08);CL=(.72,.40,.25);BL=(.07,.20,.55);YE=(.88,.60,.14);GN=(.10,.36,.20);CR=(.92,.88,.78);RD=(.62,.07,.06);RU=(.74,.58,.32)
def rod(m,mat,a,b,r,C=(1,1,1),n=8):T(m,mat,[a,tuple((np.array(a,float)+b)/2),b],r,n,C)
def leaf_(m,P,D,N_,L_,W_,C):   # flat leaves, seen from both sides
    P_=[];F=[];N=[];K=[]
    for p,d,nn,c in zip(P,D,N_,C):
        s=np.cross(d,nn);s/=np.linalg.norm(s)+1e-9;k=len(P_);P_+=[p,p+d*L_*.5+s*W_/2,p+d*L_,p+d*L_*.5-s*W_/2];N+=[nn]*4;K+=[c]*4;F+=[(k,k+1,k+2),(k,k+2,k+3)]
    P_=np.array(P_);F=np.array(F);N=np.array(N);c=np.cross(P_[F[:,1]]-P_[F[:,0]],P_[F[:,2]]-P_[F[:,0]]);F=np.where(((c*N[F[:,0]]).sum(1)<0)[:,None],F[:,::-1],F)
    m.add('leafm',P_,F,P_[:,:2],np.array(K),N);m.add('leafm',P_-N*.001,F[:,::-1],P_[:,:2],np.array(K)*.85,-N)
def ger(m,x,y,z,s=.14,C=RD,sd=0,n=26,hang=0.,st=5):   # a geranium: a mound of round leaves with balls of flowers
    r=np.random.RandomState(sd);P=[];D=[];N=[];K=[]
    for i in range(n):
        a=r.uniform(0,2*pi);e=r.uniform(.1,1.3);u=np.array([cos(a)*cos(e),sin(e)*.75,sin(a)*cos(e)]);p=np.array([x,y,z])+u*s*r.uniform(.55,.95);p[1]-=hang*s*cos(e);d=np.array([u[0],.2,u[2]])+r.normal(size=3)*.3;d/=np.linalg.norm(d);nn=u+np.array([0,.8,0]);nn-=d*(nn@d);nn/=np.linalg.norm(nn);P.append(p);D.append(d);N.append(nn);k=r.uniform(.7,1.2);K.append((.22*k,.42*k,.13*k))
    leaf_(m,P,D,N,s*.52,s*.46,K)
    for i in range(st):
        a=i*1.26+r.uniform(0,.6);q=(x+cos(a)*s*.62,y+s*r.uniform(.75,1.15)-hang*s*.6,z+sin(a)*s*.62);rod(m,'leafm',(x+cos(a)*s*.2,y,z+sin(a)*s*.2),q,.0022,(.20,.38,.12),4)
        for j in range(5):S(m,'petal',s*.115,(q[0]+cos(j*1.26)*s*.11,q[1]+s*.05*(j%2),q[2]+sin(j*1.26)*s*.11),C,.8,5)
def pot(m,x,y,z,r=.07,h=.12,mat='gloss',C=BL):L(m,mat,[(0,0),(r*.68,0),(r*.98,h*.80),(r*1.10,h*.82),(r*1.10,h),(r*.95,h),(r*.92,h*.88),(0,h*.88)],(x,y,z),C,16);L(m,'soil',[(0,h*.89),(r*.9,h*.89)],(x,y,z),(.30,.20,.14),12)
def rush(m,w,d,y,z=0):   # a woven seat: ropes round the frame, in four fields that meet in the middle
    n=11
    for k in range(4):
        al=k%2==0;W=(w if al else d);O=(d if al else w)
        for i in range(n):
            t=(i+.5)/n;l=W*(1-t);o=(O/2)*(1-t);s=1 if k<2 else -1;p=((-l/2,y,s*o+z),(l/2,y,s*o+z)) if al else ((s*o,y,-l/2+z),(s*o,y,l/2+z));k_=.85+.25*((i*7+k)%5)/5;rod(m,'rattan',*[(a,b+.004*sin(3*i),c) for a,b,c in p],.0105 if al else .0108,tuple(c*k_ for c in RU),6)
    BW(m,'rattan',w-.02,.012,d-.02,(0,y-.012,z),RU,r=.003)
def chair(arms=0,W=.43):
    m=M();D=.40;H=.44;C=WN;bk=lambda y:-D/2-.10*max(0,y-H)
    for x in(-W/2,W/2):
        T(m,'gloss',[(x,0,-D/2-.03),(x,H,-D/2),(x,.98,bk(.98))],.018,10,C,k=4);rod(m,'gloss',(x*1.02,0,D/2+.01),(x,H+(.22 if arms else .01),D/2),.018,C,10);S(m,'gloss',.024,(x,1.0,bk(1.0)),YE,1.2,10)
        for y in(.13,.27):rod(m,'gloss',(x,y,-D/2-.02),(x,y,D/2),.010,C)
    for y in(.16,.30):rod(m,'gloss',(-W/2,y,D/2),(W/2,y,D/2),.010,C)
    rod(m,'gloss',(-W/2,.21,-D/2-.015),(W/2,.21,-D/2-.015),.010,C)
    for y,h in((.62,.055),(.76,.055),(.90,.085)):
        BW(m,'gloss',W-.02,h,.014,(0,y,bk(y)),C,r=.005)
        for i,x in enumerate((-.11,0,.11)):   # painted flowers
            r=.020 if i==1 else .014
            for j in range(5):S(m,'gloss',r*.62,(x+cos(j*1.257)*r,y+sin(j*1.257)*r,bk(y)+.008),((RD,YE)[(i+int(y*10))%2]),1,6)
            S(m,'gloss',r*.45,(x,y,bk(y)+.012),CR,1,6)
            for e in(-1,1):BW(m,'gloss',.024,.008,.003,(x+e*.033,y-.008*e,bk(y)+.0085),GN,r=.001)
    if arms:
        for x in(-W/2,W/2):T(m,'gloss',[(x,H+.24,bk(H+.24)),(x,H+.25,0),(x,H+.22,D/2+.03)],.016,8,C,k=4)
    rush(m,W,D,H);return m
def settee():
    m=M();W=1.62;D=.44;H=.44;C=WN;bk=lambda y:-D/2-.12*max(0,y-H);X_=(-W/2,-W/6,W/6,W/2)
    for x in X_:
        T(m,'gloss',[(x,0,-D/2-.03),(x,H,-D/2),(x,.98,bk(.98))],.020,10,C,k=4);rod(m,'gloss',(x,0,D/2+.01),(x,H+(.22 if abs(x)>.7 else .01),D/2),.020,C,10);S(m,'gloss',.026,(x,1.0,bk(1.0)),YE,1.2,10);rod(m,'gloss',(x,.18,-D/2-.02),(x,.18,D/2),.011,C)
    for x in(-W/2,W/2):T(m,'gloss',[(x,H+.24,bk(H+.24)),(x,H+.25,0),(x,H+.22,D/2+.03)],.018,8,C,k=4)
    for a,b in zip(X_,X_[1:]):
        c=(a+b)/2;w=b-a;o=M();rush(o,w-.03,D,H);m.merge(o,(c,0,0))
        for z in(-D/2-.012,D/2):rod(m,'gloss',(a,.26,z),(b,.26,z),.011,C)
        for y,h in((.62,.05),(.74,.05),(.90,.10)):
            BW(m,'gloss',w-.03,h,.015,(c,y,bk(y)),C,r=.005)
        for j in range(8):S(m,'gloss',.013,(c+cos(j*pi/4)*.024,.90+sin(j*pi/4)*.024,bk(.90)+.009),RD if j%2 else YE,1,6)
        S(m,'gloss',.012,(c,.90,bk(.90)+.012),CR,1,6)
        for e in(-1,1):
            for j in range(3):BW(m,'gloss',.034,.010,.003,(c+e*(.055+.045*j),.90+.012*(j%2),bk(.90)+.009),GN,r=.001)
    return m
def camilla():   # the round table with a skirt to the floor
    m=M();n=96;k=10;P=[];F=[];r0=.56
    for j in range(k):
        t=j/(k-1);y=.735-(.735-.012)*t
        for i in range(n):a=2*pi*i/n;w=(.004+.036*t)*sin(12*a+.7*sin(3*a));r=r0+.02+.05*t+w;P.append((r*cos(a),y,r*sin(a)))
    for j in range(k-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[(a,b,b+n),(a,b+n,a+n)]
    V,F_,U_=K_smooth133(np.array(P),np.array(F));N_=np.zeros_like(V);c=np.cross(V[F_[:,1]]-V[F_[:,0]],V[F_[:,2]]-V[F_[:,0]])
    out=(c*np.c_[V[F_[:,0]][:,0],np.zeros(len(F_)),V[F_[:,0]][:,2]]).sum()>0;F_=F_ if out else F_[:,::-1];m.add('cotton',V,F_,U_,np.full((len(V),3),.95));m.add('cotton',V*[.985,1,.985],F_[:,::-1],U_,np.full((len(V),3),.6))
    L(m,'cotton',[(0,.752),(.55,.752),(.575,.745),(.582,.728)],(0,0,0),WN,48);L(m,'linen',[(0,.7545),(.40,.7545),(.402,.752)],(0,0,0),(.98,.97,.93),48);L(m,'clear',[(0,.757),(.555,.757),(.558,.760),(.555,.763),(0,.763)],(0,0,0),(1,1,1),48)
    for i in range(24):a=i*pi/12;S(m,'linen',.030,(.40*cos(a),.7535,.40*sin(a)),(.98,.97,.93),.05,8)
    ring(m,'cotton',.583,.006,(0,.733,0),(.9,.9,.88),48,0);return m
def K_smooth133(V,F):return V,F,V[:,:2]*3
def bed(w):   # wrought iron, scrolls and a small painted oval
    m=M();L_=2.02;C=IR
    for z,h in((-L_/2,1.32),(L_/2,.78)):
        for x in(-w/2,w/2):rod(m,'black',(x,0,z),(x,h,z),.017,C,10);S(m,'brass',.034,(x,h+.03,z),(.92,.70,.34),1,12);S(m,'black',.026,(x,.30,z),C,.7,10)
        rod(m,'black',(-w/2,.42,z),(w/2,.42,z),.011,C);T(m,'black',[(-w/2,h-.10,z),(-w/4,h-.02,z),(0,h+.12,z),(w/4,h-.02,z),(w/2,h-.10,z)],.013,8,C,k=6)
        n=max(4,round(w/.17))
        for i in range(1,n):x=-w/2+w*i/n;yt=h-.10+.22*max(0,1-abs(x)/(w/2))**1.2;rod(m,'black',(x,.42,z),(x,yt-.01,z),.007,C,6)
        for e in(-1,1):
            for j,cy_ in enumerate((.58,h-.32)):
                Q=[(e*(w*.25+.10*(1-t/9)*cos(t*.75)),cy_+.10*(1-t/9)*sin(t*.75),z+.010) for t in range(9)];T(m,'black',Q,.007,6,C,k=2)
        if h>1:o=M();S(o,'ceramic',.115,(0,0,0),CR,1,20);V=M();m.merge(_flat(o,.10),(0,h-.36,z+.012));ring(m,'brass',.118,.007,(0,h-.36,z+.014),(.92,.70,.34),28,pi/2);[S(m,'gloss',.020,(cos(j*1.257)*.030,h-.36+sin(j*1.257)*.030,z+.024),RD,.6,8) for j in range(5)];S(m,'gloss',.015,(0,h-.36,z+.028),YE,.7,8);[BW(m,'gloss',.05,.014,.003,(e*.062,h-.372,z+.022),GN,r=.002) for e in(-1,1)]
    for x in(-w/2,w/2):BW(m,'black',.03,.07,L_,(x,.34,0),C,r=.006)
    BW(m,'cotton',w-.05,.24,L_-.06,(0,.46,0),WN,r=.06,puff=.02);BW(m,'cotton',w+.02,.10,L_*.80,(0,.585,.17),(.97,.96,.93),r=.045,puff=.02)
    for e in(-1,1):BW(m,'cotton',.03,.30,L_*.78,(e*(w/2+.012),.45,.17),(.97,.96,.93),r=.012)
    BW(m,'cotton',w-.02,.05,.42,(0,.645,.70),(.72,.22,.16),r=.022,puff=.01)
    for i in range(round(w/.62)):n=round(w/.62);x=-w/2+w*(i+.5)/n;BW(m,'cotton',w/n-.10,.15,.40,(x,.68,-L_/2+.30),WN,r=.06,puff=.05)
    return m
def _flat(o,k):
    for mt,L_ in o.p.items():o.p[mt]=[(np.array(P)*[.82,1.18,k],F,U,C,N) for P,F,U,C,N in L_]
    return o
def wallpots():   # blue pots in iron rings, in staggered rows on a white wall
    m=M();r=np.random.RandomState(4);FC=(RD,(.80,.20,.34),(.88,.42,.50),RD,(.86,.84,.80),(.74,.10,.30))
    for j in range(4):
        n=4 if j%2==0 else 3
        for i in range(n):
            x=-.60+.40*i+(.20 if j%2 else 0);y=.12+.42*j;ring(m,'black',.075,.005,(x,y+.09,.10),IR,18,0);rod(m,'black',(x,y+.09,.0),(x,y+.09,.03),.005,IR);pot(m,x,y,.10,.068,.115);ger(m,x,y+.115,.10,.105,FC[(i+2*j)%6],10*j+i,17,.5,4)
    return m
def pots():   # a group on the ground, round a small stand
    m=M();FC=(RD,(.88,.42,.50),(.80,.20,.34))
    b_(m,'black',.80,.022,.24,0,.40,-.14,IR,.004);[rod(m,'black',(x,0,z),(x,.40,z),.009,IR) for x in(-.37,.37) for z in(-.24,-.05)]
    for i,(x,y,z,r,h,mt,c) in enumerate(((-.27,.412,-.14,.095,.16,'gloss',BL),(.0,.412,-.14,.085,.14,'terra',CL),(.27,.412,-.14,.095,.16,'gloss',GN),(-.34,0,.10,.13,.22,'terra',CL),(.0,0,.12,.115,.19,'gloss',YE),(.33,0,.08,.13,.22,'gloss',BL))):
        pot(m,x,y,z,r,h,mt,c)
        if i==4:
            P=[];D=[];N=[];K=[]
            for k in range(40):   # a fern-like tuft of long leaves
                a=k*2.4;e=.35+.9*(k%7)/7;d=np.array([cos(a)*cos(e),sin(e),sin(a)*cos(e)]);nn=np.array([-cos(a)*sin(e),cos(e),-sin(a)*sin(e)]);P.append(np.array([x,y+h,z]));D.append(d);N.append(nn);K.append((.20,.40+.1*(k%3),.16))
            leaf_(m,P,D,N,.26,.022,K)
        else:ger(m,x,y+h,z,r*1.5,FC[i%3],i,34)
    return m
def botijo():   # a round clay jug with a ring to hold it by, a wide mouth and a thin spout
    m=M();C=(.93,.86,.72);L(m,'terra',[(0,0),(.07,0),(.075,.012),(.118,.08),(.125,.13),(.105,.19),(.06,.23),(.03,.245),(0,.248)],(0,0,0),C,28);T(m,'terra',[(-.035,.235,0),(-.045,.295,0),(0,.335,0),(.045,.295,0),(.035,.235,0)],.012,10,C,k=5);L(m,'terra',[(0,0),(.016,0),(.018,.045),(.028,.06),(.020,.06),(0,.03)],(-.085,.195,0),C,14);rod(m,'terra',(.08,.19,0),(.125,.255,0),.009,C,10)
    L(m,'ceramic',[(0,0),(.15,0),(.165,.018),(.158,.02),(.14,.008),(0,.008)],(0,-.0,0),(.90,.90,.84),28)
    for i in range(12):a=i*pi/6;S(m,'terra',.006,(.1255*cos(a),.125,.1255*sin(a)),(.55,.28,.17),1,6)
    return m
def bowl():   # a wide green-glazed clay bowl full of oranges
    m=M();L(m,'gloss',[(0,.012),(.13,.012),(.135,0),(.15,0),(.255,.145),(.275,.15),(.272,.162),(.245,.158),(.135,.026),(0,.024)],(0,0,0),(.13,.42,.24),36);r=np.random.RandomState(3)
    for i in range(7):a=i*pi/3;d=.125 if i<6 else 0;S(m,'smooth',.050,(d*cos(a),.086+.004*(i%2) if i<6 else .070,d*sin(a)),(.92,.42,.06),.95,14)
    for i in range(3):a=.5+i*2.09;S(m,'smooth',.050,(.058*cos(a),.152,.058*sin(a)),(.94,.45,.07),.95,14)
    leaf_(m,[np.array((.05,.20,.02)),np.array((.05,.20,.02)),np.array((-.06,.19,0))],[np.array((.8,.4,.4)),np.array((.3,.5,-.8)),np.array((-.8,.4,.3))],[np.array((-.4,.9,0)),np.array((0,.85,.5)),np.array((.4,.9,0))],.07,.032,[(.12,.32,.10)]*3);return m
def tilep(m,w,h,x,y,z,k=0,ry=0.,rx=0.):   # a painted tile picture on a panel: border, star, corners
    o=M();P=lambda a,b,u,v,d,c,q=0:o.merge(_b(a,b,c),(u,v,d),0,1.,0,q);P(w,h,0,0,.001,CR);[P(w,.035,0,e*(h/2-.0175),.004,BL) for e in(-1,1)];[P(.035,h-.07,e*(w/2-.0175),0,.004,BL) for e in(-1,1)];s=min(w,h)*.40
    for q in(0,pi/4):P(s,s,0,0,.004+.003*(q>0),(GN,BL)[k%2],q)
    P(s*.70,s*.70,0,0,.010,YE,pi/4);P(s*.44,s*.44,0,0,.013,CR);P(s*.26,s*.26,0,0,.016,(BL,GN)[k%2],pi/4)
    for e in(-1,1):
        for f in(-1,1):P(.055,.055,e*(w/2-.075),f*(h/2-.075),.004,YE,pi/4)
    m.merge(o,(x,y,z),ry,1.,rx)
def _b(a,b,c):o=M();b_(o,'gloss',a,b,.004,0,0,0,c,0);return o
def tbench():
    m=M();W=1.76;b_(m,'smooth',W,.42,.46,0,.21,0,CR,.008);b_(m,'gloss',W+.04,.035,.50,0,.4375,.01,BL,.008);b_(m,'smooth',W,.50,.10,0,.70,-.18,CR,.008);b_(m,'gloss',W+.04,.04,.14,0,.965,-.18,BL,.008)
    for i in range(4):x=-W/2+W*(i+.5)/4;tilep(m,W/4-.02,.38,x,.21,.232,i);tilep(m,W/4-.02,.42,x,.70,-.128,i+1)
    for i in range(9):b_(m,'terra',W/9-.006,.012,.40,-W/2+W*(i+.5)/9,.459,.03,CL,.002)
    for e in(-1,1):b_(m,'smooth',.10,.66,.48,e*(W/2+.05),.33,0,CR,.02);b_(m,'gloss',.13,.035,.51,e*(W/2+.05),.675,0,BL,.008)
    return m
def wfount():
    m=M();b_(m,'smooth',.86,1.72,.10,0,.86,-.16,CR,.008);tilep(m,.70,.62,0,1.02,-.106,0);tilep(m,.70,.16,0,.66,-.106,1);o=M();L(o,'smooth',[(0,0),(.43,0),(.43,.10),(0,.10)],(0,0,0),CR,40)
    b_(m,'gloss',.94,.05,.16,0,1.745,-.15,BL,.01);T(m,'gloss',[(-.40,1.77,-.16),(-.22,1.86,-.16),(0,1.98,-.16),(.22,1.86,-.16),(.40,1.77,-.16)],.03,10,BL,k=6);S(m,'gloss',.05,(0,2.02,-.16),YE,1.2,14)
    n=8;R_=.36;L(m,'smooth',[(0,0),(R_,0),(R_,.40),(R_+.05,.44),(R_+.05,.50),(R_-.03,.50),(R_-.05,.44),(R_-.08,.16),(0,.16)],(0,0,.02),CR,8);L(m,'water',[(0,.43),(R_-.05,.43)],(0,0,.02),(.8,.95,1),8)
    for i in range(3):o=M();tilep(o,.24,.30,0,0,0,i);a=(-1+i)*pi/4;m.merge(o,(sin(a)*R_*.927,.21,.02+cos(a)*R_*.927),a)
    None;rod(m,'brass',(0,1.02,-.11),(0,1.02,.02),.013,(.92,.70,.34),10);rod(m,'brass',(0,1.02,.02),(0,.98,.035),.012,(.92,.70,.34),10);S(m,'brass',.035,(0,1.02,-.095),(.92,.70,.34),1,12);T(m,'water',[(0,.97,.036),(0,.75,.045),(0,.44,.05)],.007,8,(.9,.97,1),k=3);return m
def well():   # a marble ring with an iron arch, a wheel and a bucket
    m=M();L(m,'stone',[(.46,0),(.46,.08),(.40,.12),(.38,.62),(.43,.68),(.43,.78),(.31,.78),(.31,.10),(0,.10),(0,0)],(0,0,0),(.92,.90,.86),32);L(m,'water',[(0,.20),(.31,.20)],(0,0,0),(.5,.7,.75),24)
    for e in(-1,1):rod(m,'black',(e*.37,.74,0),(e*.37,1.70,0),.015,IR,10)
    T(m,'black',[(-.37,1.70,0),(-.26,1.96,0),(0,2.06,0),(.26,1.96,0),(.37,1.70,0)],.015,10,IR,k=6)
    for e in(-1,1):Q=[(e*(.20+.10*(1-t/9)*cos(t*.75)),1.74+.10*(1-t/9)*sin(t*.75),0) for t in range(9)];T(m,'black',Q,.007,6,IR,k=2)
    rod(m,'black',(0,2.06,0),(0,1.88,0),.008,IR);ring(m,'black',.095,.014,(0,1.80,0),IR,24,pi/2);cX(m,'black',.02,.05,-.025,1.80,0,IR);[rod(m,'black',(0,1.80,0),(.09*cos(a),1.80+.09*sin(a),0),.005,IR,6) for a in np.arange(0,2*pi,pi/3)]
    T(m,'jute',[(.108,1.80,0),(.112,1.4,0),(.11,1.12,0)],.008,8,RU,k=3);T(m,'jute',[(-.108,1.80,0),(-.13,1.35,.03),(-.33,.84,.10)],.008,8,RU,k=3)
    L(m,'steel',[(0,0),(.075,0),(.105,.20),(.112,.205),(.112,.215),(.100,.212),(.070,.012),(0,.012)],(.11,.80,0),(.72,.74,.76),24);T(m,'steel',[(.005,1.01,0),(.04,1.10,0),(.11,1.13,0),(.18,1.10,0),(.215,1.01,0)],.005,8,(.72,.74,.76),k=5);return m
def fan1(m,x,y,z,s,C,C2,q=0.):   # an open folding fan
    o=M();n=17;a0,a1=pi*.10,pi*.90;P=[];F=[]
    for i in range(n+1):a=a0+(a1-a0)*i/n;d=.006*(i%2);P+=[(cos(a)*s*.42,sin(a)*s*.42,d),(cos(a)*s,sin(a)*s,d*1.6)]
    for i in range(n):k=2*i;F+=[(k,k+2,k+3),(k,k+3,k+1)]
    V=np.repeat(np.array(P)[np.array(F)].reshape(-1,3),1,0);F2=np.arange(len(V)).reshape(-1,3);c=np.cross(V[F2[:,1]]-V[F2[:,0]],V[F2[:,2]]-V[F2[:,0]]);F2=np.where((c[:,2]<0)[:,None],F2[:,::-1],F2);N=np.repeat(np.where((c[:,2]<0)[:,None],-c,c)/np.linalg.norm(c,axis=1)[:,None],3,0);Q=np.tile(C,(len(V),1));o.add('cotton',V,F2,V[:,:2]*3,Q,N)
    for i in range(0,n+1,1):a=a0+(a1-a0)*i/n;rod(o,'oak',(0,0,.008),(cos(a)*s*.98,sin(a)*s*.98,.010+.006*(i%2)),.0035,WL,5)
    for i in range(7):   # painted flowers
        a=a0+(a1-a0)*(i+.5)/7;x_,y_=cos(a)*s*.74,sin(a)*s*.74;[S(o,'gloss',.013,(x_+cos(j*1.257)*.017,y_+sin(j*1.257)*.017,.020),C2,.7,6) for j in range(5)];S(o,'gloss',.009,(x_,y_,.026),YE,1,6)
    S(o,'brass',.014,(0,0,.014),(.92,.70,.34),1,10);m.merge(o,(x,y,z),0,1.,0,q)
def fans():m=M();fan1(m,-.02,.34,.0,.34,(.62,.07,.06),CR,.10);fan1(m,-.30,.02,.0,.30,(.92,.88,.78),RD,.25);fan1(m,.32,.0,.0,.30,(.07,.18,.36),(.90,.86,.76),-.25);return m
def castan():   # castanets on a small tray
    m=M();b_(m,'oak',.24,.014,.17,0,.007,0,WL,.006)
    for i,(x,z,a) in enumerate(((-.055,.02,.3),(.055,-.01,-.5))):
        for e in(0,1):o=M();S(o,'oak',.034,(0,0,0),(.16,.07,.04),.42,18);BW(o,'oak',.030,.018,.022,(0,0,-.034),(.16,.07,.04),r=.006);m.merge(o,(x,.030+.026*e,z),a,1.,-.20*e)
        T(m,'cotton',[(x-.01,.05,z-.03),(x-.02,.03,z-.06),(x+.01,.018,z-.075)],.0035,6,RD,k=4)
    return m
def star_lan():   # an iron lantern with a glass body of eight sides and a crown of points
    m=M();y=-.40;L(m,'black',[(0,0),(.045,0),(.045,-.02),(0,-.03)],(0,0,0),IR,16);rod(m,'black',(0,-.02,0),(0,y+.02,0),.006,IR)
    L(m,'black',[(0,y+.03),(.03,y+.02),(.06,y-.02),(.15,y-.09),(.165,y-.10),(.165,y-.115),(.14,y-.115)],(0,0,0),IR,8);n=8
    for i in range(n):
        a=pi/8+i*pi/4;p=(.145*cos(a),y-.11,.145*sin(a));q=(.105*cos(a),y-.46,.105*sin(a));rod(m,'black',p,q,.0055,IR,6);S(m,'black',.010,(.165*cos(a),y-.085,.165*sin(a)),IR,1.6,8)
    L(m,'clear',[(.103,y-.46),(.142,y-.11)],(0,0,0),(1,.96,.86),8)
    ring(m,'black',.106,.006,(0,y-.46,0),IR,8,0);L(m,'black',[(0,y-.52),(.02,y-.50),(.10,y-.465),(0,y-.46)],(0,0,0),IR,8);S(m,'brass',.014,(0,y-.53,0),(.92,.70,.34),1.3,10)
    cy(m,'white',.022,.09,(0,y-.40,0),(.96,.94,.88),14);S(m,'glow',.026,(0,y-.32,0),(1,.86,.60),1.3,12);return m
def blind():   # a roll blind of grass, half let down
    m=M();W=1.30;H=1.15;n=60;r=np.random.RandomState(1)
    for i in range(n):y=.62+H*(i+.5)/n;k=.8+.35*r.rand();rod(m,'rattan',(-W/2,y,.03+.004*sin(i*.7)),(W/2,y,.03+.004*sin(i*.7+1)),.0098,(.62*k,.50*k,.24*k),5)
    for x in(-.48,0,.48):rod(m,'jute',(x,.62,.044),(x,.62+H,.044),.004,(.45,.32,.16),5)
    cX(m,'rattan',.075,W,-W/2,.56,.075,(.60,.48,.23),n=18);[cX(m,'jute',.079,.012,x-.006,.56,.075,(.45,.32,.16),n=18) for x in(-.48,.48)]
    b_(m,'oak',W+.06,.045,.05,0,.62+H+.02,.03,WD,.004);T(m,'jute',[(.40,.62+H,.06),(.41,1.0,.10),(.42,.30,.08),(.41,.05,.07)],.004,6,(.45,.32,.16),k=3);return m
def soup():   # cold tomato soup with small dishes of cut vegetables, and a jug
    m=M();b_(m,'oak',.62,.018,.40,0,.009,0,WL,.01);D=lambda x,z,r,h,c,mt='ceramic':L(m,mt,[(0,.0),(r*.55,.0),(r*.98,h*.95),(r,h),(r*.94,h),(r*.52,.010),(0,.010)],(x,.018,z),c,28)
    D(-.17,.03,.105,.065,(.96,.94,.88));L(m,'gloss',[(0,.052),(.088,.052)],(-.17,.018,.03),(.95,.34,.12),28);r=np.random.RandomState(2)
    [b_(m,'smooth',.010,.007,.010,-.17+r.uniform(-.05,.05),.074,.03+r.uniform(-.05,.05),c,.002) for c in((.22,.50,.16),(.90,.88,.72),(.80,.60,.30))*5]
    for i,(x,z,c) in enumerate(((.02,-.10,(.22,.50,.16)),(.12,-.10,(.92,.90,.74)),(.22,-.10,(.76,.52,.26)),(.02,.12,(.80,.14,.08)))):D(x,z,.046,.032,BL if i%2 else (.13,.42,.24),'gloss');[b_(m,'smooth',.011,.011,.011,x+r.uniform(-.022,.022),.050+.006*(j%2),z+r.uniform(-.022,.022),c,.002) for j in range(12)]
    L(m,'ceramic',[(0,0),(.050,0),(.075,.05),(.078,.09),(.050,.15),(.048,.175),(.056,.20),(.050,.20),(.042,.175),(0,.16)],(.17,.018,.08),(.94,.92,.84),28);T(m,'ceramic',[(.225,.19,.08),(.275,.16,.08),(.27,.09,.08),(.24,.075,.08)],.009,8,(.94,.92,.84),k=5);[S(m,'gloss',.010,(.17+.078*cos(a),.105,.08+.078*sin(a)),BL,1,8) for a in np.arange(0,2*pi,pi/6)];return m
def omelet():   # potato omelet, one wedge cut out, bread and olives
    m=M();b_(m,'oak',.50,.022,.30,0,.011,0,WL,.02);r=.115;h=.042;n=30;a1=2*pi*7/8;P=[(0,0)]+[(r*cos(a1*i/n),r*sin(a1*i/n)) for i in range(n+1)];C=(.90,.66,.20);V=[];F=[]
    o=M();c0=len(P);V=[(x,0,z) for x,z in P]+[(x*.97,h,z*.97) for x,z in P]
    for i in range(1,n+1):F+=[(0,i,i+1),(c0,c0+i+1,c0+i),(i,c0+i,c0+i+1),(i,c0+i+1,i+1)]
    for i in(1,n+1):F+=[(0,c0+i,i),(0,c0,c0+i)] if i==1 else [(0,i,c0+i),(0,c0+i,c0)]
    V=np.array(V,float);F=np.array(F);W_=V[F].reshape(-1,3);F2=np.arange(len(W_)).reshape(-1,3);c=np.cross(W_[F2[:,1]]-W_[F2[:,0]],W_[F2[:,2]]-W_[F2[:,0]]);ce=W_[F2].mean(1)-np.array((-.03,h/2,.03));fl=(c*ce).sum(1)<0;F2=np.where(fl[:,None],F2[:,::-1],F2);N=np.where(fl[:,None],-c,c);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
    o.add('smooth',W_,F2,W_[:,[0,2]]*4,np.tile(C,(len(W_),1)),np.repeat(N,3,0));q=np.random.RandomState(5);[S(o,'smooth',.012,(rr*cos(a),h,rr*sin(a)),(.72,.42,.12),.10,8) for rr,a in zip(q.uniform(.02,.10,22),q.uniform(.1,a1-.2,22))]
    L(m,'gloss',[(0,.004),(.13,.004),(.145,.014),(.150,.014),(.135,0),(0,0)],(-.08,.022,0),(.96,.95,.90),32);m.merge(o,(-.08,.028,0),.4)
    for i in range(4):o=M();BW(o,'smooth',.105,.070,.016,(0,0,0),(.62,.36,.14),r=.03);BW(o,'smooth',.092,.058,.0175,(0,0,0),(.93,.84,.64),r=.026);m.merge(o,(.13,.050+.004*i,-.115+.026*i),.08*(i%3),1.,-.75)
    L(m,'gloss',[(0,.006),(.030,.006),(.046,.028),(.050,.028),(.034,0),(0,0)],(.15,.022,.085),BL,20);[S(m,'gloss',.011,(.15+.022*cos(i*1.05)*(i>0),.046+.006*(i==0),.085+.022*sin(i*1.05)*(i>0)),(.30,.34,.10),.9,8) for i in range(7)];return m
def cupb():   # a kitchen cupboard: two doors below, two with a lattice above
    m=M();W,H,D=1.18,2.02,.46;C=WN;ZF=D/2
    for x in(-W/2+.02,W/2-.02):b_(m,'gloss',.04,H,D,x,H/2,0,C,.004)
    b_(m,'gloss',W+.10,.06,D+.08,0,H+.02,.01,C,.01);b_(m,'gloss',W+.05,.05,D+.04,0,H-.04,.01,C,.008);b_(m,'gloss',W-.08,H-.10,.015,0,H/2,-D/2+.01,C,0);b_(m,'gloss',W-.08,.10,D-.02,0,.05,-.01,C,.004)
    for y in(.12,.52,.90,1.24,1.60):b_(m,'oak',W-.08,.022,D-.05,0,y,-.01,WL,.002)
    b_(m,'gloss',W-.08,.05,.03,0,.90,ZF-.02,C,.003)
    for lo,hi,lat in((.125,.870,0),(.930,1.925,1)):
        for e in(-1,1):
            w=W/2-.045;x=e*(w/2+.002);h=hi-lo;y=(lo+hi)/2;b_(m,'gloss',w-.004,h,.016,x,y,ZF-.018,C,.002)
            for q in(-1,1):b_(m,'gloss',.055,h,.014,x+q*(w/2-.031),y,ZF-.004,C,.003);b_(m,'gloss',w-.12,.055,.014,x,y+q*(h/2-.029),ZF-.004,C,.003)
            if lat:
                for k in range(-4,5):
                    for q in(-1,1):o=M();X_=k*.10;L_=.30;b_(o,'gloss',.012,L_,.005,0,0,0,(.80,.86,.82),0);[m.merge(o,(x+X_*.5,y+j*.21,ZF-.0065+.003*(q>0)),0,1.,0,q*.62) for j in(-1.5,-.5,.5,1.5)] if abs(X_*.5)<.10 else None
            else:
                for j in range(5):None
                b_(m,'gloss',w-.20,h-.22,.008,x,y,ZF-.006,C,.003)
            S(m,'brass',.013,(e*.045,y+(-.05 if lat else .18),ZF+.014),(.92,.70,.34),1,12)
    return m
_n='Andalusian';_1=['#ffffff'];_P=['#8fb8a8','#c0533c','#3f6f9c','#d9a13b','#f0ead8','#4a4038'];_T=['#a8413a','#3c5f86','#d9b25a','#5c7f5a','#e9dfc8']
add12(_n,'Seating',[('an_cha','Painted chair with a rush seat','dining kitchen flowers ladder back '+_k,chair,_P),('an_arm','Painted armchair with a rush seat','flowers ladder back '+_k,lambda:chair(1,.54),_P),('an_set','Painted settee with rush seats','bench sofa hall flowers '+_k,settee,_P),('an_bnc','Bench of painted tiles','garden seat azulejo '+_k,tbench,_1)])
add12(_n,'Tables',[('an_cam','Round table with a long skirt','dining winter warm cloth '+_k,camilla,_T)])
add12(_n,'Beds',[('an_bed','Iron bed with a painted oval','double wrought scroll '+_k,lambda:bed(1.55),_1),('an_be1','Narrow iron bed with a painted oval','single wrought scroll '+_k,lambda:bed(.98),_1)])
add12(_n,'Storage',[('an_cup','Painted kitchen cupboard with lattice','cabinet pantry dishes '+_k,cupb,_P)])
add12(_n,'Lamps',[('an_lan','Iron lantern with a crown of points','ceiling pendant light '+_k,star_lan,_1)],'c')
add12(_n,'Plants',[('an_pot','Wall of blue flowerpots','geranium flowers hanging '+_k,wallpots,_1)],'w')
add12(_n,'Plants',[('an_ger','Group of patio pots','geranium flowers fern stand '+_k,pots,_1)])
add12(_n,'Outdoors',[('an_wel','Wellhead with a wheel and a bucket','water marble iron '+_k,well,_1),('an_wfo','Wall fountain of painted tiles','water spout basin '+_k,wfount,_1)])
add12(_n,'Wall art',[('an_fan','Three folding fans','hand fan painted flowers '+_k,fans,_1),('an_bli','Roll blind of woven grass','shade window sun esparto '+_k,blind,_1)],'w')
add12(_n,'Music',[('an_cas','Castanets','rhythm dance music '+_k,castan,_1)])
add12(_n,'Dishes',[('an_bot','Clay jug that keeps water cool','botijo water '+_k,botijo,_1)])
add12(_n,'Food',[('an_ora','Green bowl of oranges','fruit '+_k,bowl,_1),('an_gaz','Cold tomato soup with its trimmings','gazpacho vegetables lunch '+_k,soup,_1),('an_tor','Potato omelet with bread and olives','tortilla eggs supper '+_k,omelet,_1)])
LAMP.update(an_lan=(.74,.9))
KIT2+=KIT12[K133:]
