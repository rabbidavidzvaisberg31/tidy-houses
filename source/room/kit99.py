"""For the railway caboose: a conductor's desk with pigeonholes, a long locker to sit on, lookout seats, signal lamps, rolled flags, a baggage cart. All our own drawing; no railroad's name or mark."""
from math import sin,cos,pi,hypot,atan2
K99=len(KIT12);_k='caboose railway railroad train conductor 1910s '
P_=(.92,.78,.56);PD=(.66,.48,.32);IR=(.10,.10,.11);BR_=(.84,.62,.26);WH=(.95,.93,.88);RE=(.66,.16,.12);GN=(.16,.40,.26);BL_=(.16,.28,.46)
_T0=T;_S0=S
def S(m,mat,r,c,C=(1,1,1),n=12):return _S0(m,mat,r,c,C,n=n)
def T(m,mat,p,r,C=(1,1,1),n=6):return _T0(m,mat,p,r,n,C)
def ob(m,w,h,d,x,y,z,C=P_,mat='oak',r=.004):bx6(m,mat,w,h,d,x,y,z,C,r=r)   # foot at y
def disc(m,mat,r,d,c,C,n=24,ax='z'):   # a flat round thing standing on its edge, its middle at c
    u=M();L(u,mat,[(0,-d/2),(r*.97,-d/2),(r,-d/2+.004),(r,d/2-.004),(r*.97,d/2),(0,d/2)],(0,0,0),C,n=n);m.merge(u,c,rx=pi/2) if ax=='z' else m.merge(u,c,rz=pi/2)
def flat_(m,mat,P,z,C):   # a flat shape facing the front
    p=np.array(P,float);n=len(p);A_=.5*(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]).sum();p=p if A_>0 else p[::-1];m.add(mat,np.c_[p,np.full(n,z)],np.array([[0,i,i+1] for i in range(1,n-1)]),p,C,np.tile((0,0,1.),(n,1)))
def rrdsk():   # a desk with a sloping lid and a rack of pigeonholes above it
    m=M();W,D=1.04,.56;t=.026;zb=-D/2
    for s in(-1,1):
        for z in(zb+.03,D/2-.03):ob(m,.05,.70,.05,s*(W/2-.03),0,z,PD)
        u=M();upr(u,'oak',np.array([(-(D/2),.68),(D/2,.68),(D/2,.93),(.06,.93),(-D/2,.78)]),0,t,P_,r=.0);m.merge(u,(s*(W/2-t/2),0,0),ry=pi/2)
    ob(m,W-.05,.022,D-.03,0,.68,0,PD);ob(m,W-.05,.10,.02,0,.68,D/2-.014);u=M();bx6(u,'oak',W+.01,.024,.40,0,0,0,P_,r=.004);m.merge(u,(0,.853,.115),rx=atan2(.15,.34))
    ob(m,W,.026,.23,0,.925,zb+.115,P_);u=M();bx6(u,'oak',W-.06,.018,.016,0,0,0,PD);m.merge(u,(0,.80,D/2-.012))
    y0,H,d=.951,.46,.20;ob(m,W,.022,d,0,y0+H,zb+d/2,P_);ob(m,W-.02,H,.012,0,y0,zb+.008,PD)
    n=6
    for i in range(n+1):ob(m,.014,H,d-.01,-W/2+.007+(W-.014)*i/n,y0,zb+d/2,P_,r=.002)
    for y in(.155,.31):ob(m,W-.02,.012,d-.012,0,y0+y,zb+d/2,P_,r=.002)
    g=rnd(4)
    for i in range(n):
        for j in range(3):
            if g.rand()<.22:continue
            x=-W/2+(W/n)*(i+.5);y=y0+.155*j+(.014 if j else .002);w=W/n-.035
            for k in range(g.randint(1,4)):pbx(m,'paper',w,.007,.15,(x+g.uniform(-.004,.004),y+.006+.010*k,zb+.10),[(.96,.93,.84),(.90,.84,.66),(.80,.86,.88),(.93,.80,.72)][g.randint(4)])
    for s in(-1,1):S(m,'brass',.012,(s*.26,.73,D/2+.002),BR_,10)
    return m
def rrben():   # a long locker: a lid to sit on, a leaning cushion for the back
    m=M();W,D=1.38,.64;ob(m,W-.04,.06,D-.08,0,0,-.01,PD);ob(m,W,.30,D-.02,0,.06,-.01,P_);n=12
    for i in range(1,n):ob(m,.006,.27,.004,-W/2+W*i/n,.075,D/2-.020,PD,r=.001)
    ob(m,W+.02,.028,D,0,.36,0,PD);[ob(m,.05,.05,.012,x,.325,D/2-.014,BR_,'brass',.003) for x in(-.40,.40)]
    BW(m,'leather',W-.02,.10,D-.05,(0,.438,.015),(1,1,1),r=.035,seg=.14,puff=.010,wr=.003)
    for s in(-1,1):u=M();BW(u,'leather',W/2-.02,.40,.11,(0,0,0),(1,1,1),r=.04,seg=.12,puff=.014,wr=.003);m.merge(u,(s*(W/4-.004),.675,-D/2+.115),rx=-.22)
    ob(m,W,.05,.03,0,.86,-D/2+.02,PD);[ob(m,.04,.52,.03,s*(W/2-.02),.36,-D/2+.02,PD) for s in(-1,1)];return m
def rrbed():   # a berth: a boarded box with drawers, a rail at the open side, a wool blanket
    m=M();W,Lb=1.38,2.02;H=.40;ob(m,W-.06,.07,Lb-.06,0,0,0,PD);ob(m,W,H-.07,Lb,0,.07,0,P_)
    for s in(-1,1):
        for z in(-.62,0,.62):ob(m,.012,.23,.58,s*(W/2+.004),.115,z,(.98,.86,.64),r=.003);[S(m,'brass',.014,(s*(W/2+.018),.23,z+q),BR_,10) for q in(-.14,.14)]
    ob(m,W+.03,.62,.035,0,H,-Lb/2+.018,P_);ob(m,W+.07,.035,.07,0,H+.62,-Lb/2+.03,PD);[ob(m,.012,.52,.006,x,H+.05,-Lb/2+.037,PD,r=.001) for x in np.linspace(-W/2+.115,W/2-.115,11)];ob(m,W+.03,.17,.03,0,H,Lb/2-.015,P_)
    q=lambda mt,w_,h_,d_,c_,C:BW(m,mt,w_,h_,d_,c_,C,r=min(.05,h_*.42),seg=.16,puff=.012,wr=.004)
    q('linen',W-.04,.17,Lb-.09,(0,H+.075,0),WH);q('knit',W+.015,.07,1.36,(0,H+.155,.28),(1,1,1));q('linen',W-.01,.028,.24,(0,H+.182,-.40),WH);[q('linen',W+.023,.078,.06,(0,H+.156,z),(.96,.90,.78)) for z in(.62,.74)]
    for s in(-1,1):o=M();BW(o,'cotton',.58,.15,.42,(0,0,0),WH,r=.06,seg=.09,puff=.05,wr=.004);m.merge(o,(s*.32,H+.27,-.72),rx=.40)
    return m
def _hand(m,C,x=0,y=0,z=0,k=1.):   # a trainman's hand lamp: wire cage, tin top, a globe of colored glass
    u=M();L(u,'black',[(0,0),(.070,0),(.074,.012),(.066,.030),(.060,.055),(.050,.066),(0,.066)],(0,0,0),IR,n=24);L(u,'shade',[(.040,.066),(.056,.085),(.060,.115),(.052,.15),(.042,.165)],(0,0,0),C,n=22);S(u,'glow',.016,(0,.105,0),(1,.86,.6),10)
    L(u,'black',[(.048,.163),(.056,.168),(.052,.185),(.036,.198),(.040,.206),(.028,.232),(.012,.238),(0,.238)],(0,0,0),IR,n=24)
    for a in np.linspace(0,2*pi,5)[:-1]+pi/4:T(u,'black',[(.070*cos(a),.020,.070*sin(a)),(.076*cos(a),.10,.076*sin(a)),(.056*cos(a),.170,.056*sin(a))],.0026,IR,6)
    for y,r in((.085,.0745),(.135,.0675)):T(u,'black',[(r*cos(a),y,r*sin(a)) for a in np.linspace(0,2*pi,25)],.0024,IR,6)
    T(u,'black',[(-.052,.175,0),(-.095,.26,0),(-.070,.345,0),(0,.372,0),(.070,.345,0),(.095,.26,0),(.052,.175,0)],.0036,IR,8);m.merge(u,(x,y,z),k=k)
def rrlan():m=M();_hand(m,(1,1,1));return m
def rrwal():   # a brass lamp on the wall, with a little bell above the chimney that catches the soot
    m=M();disc(m,'brass',.062,.012,(0,.17,.008),BR_);T(m,'brass',[(0,.17,.012),(0,.15,.07),(0,.10,.12),(0,.06,.135)],.008,BR_,8)
    L(m,'brass',[(0,0),(.034,0),(.058,.018),(.060,.045),(.040,.068),(.022,.076),(.022,.095),(0,.095)],(0,.03,.135),BR_,n=26);L(m,'shade',[(.021,.0),(.040,.045),(.042,.075),(.024,.125),(.021,.205),(.019,.205),(.022,.125),(.039,.075),(.037,.045),(.018,.0)],(0,.122,.135),(1,.97,.90),n=22);S(m,'glow',.014,(0,.175,.135),(1,.84,.56),10)
    L(m,'brass',[(0,.052),(.012,.050),(.030,.034),(.050,.0),(.047,.0),(.028,.030),(0,.046)],(0,.375,.135),BR_,n=24);T(m,'brass',[(0,.425,.135),(0,.455,.10),(0,.44,.04),(0,.36,.012)],.0045,BR_,8);ob(m,.026,.06,.008,0,.33,.006,BR_,'brass');return m
def rrsea():   # a lookout seat: a boarded box with a padded back that leans away
    m=M();W,D=.62,.60;ob(m,W-.04,.05,D-.06,0,0,0,PD);ob(m,W,.33,D,0,.05,0,P_);[ob(m,.006,.29,.004,-W/2+W*i/5,.07,D/2+.001,PD,r=.001) for i in range(1,5)];ob(m,W+.02,.024,D+.02,0,.38,0,PD)
    BW(m,'leather',W-.02,.10,D-.06,(0,.450,.02),(1,1,1),r=.035,seg=.13,puff=.012,wr=.003);u=M();bx6(u,'oak',W,.64,.03,0,0,0,P_,r=.004);BW(u,'leather',W-.05,.54,.085,(0,.34,.055),(1,1,1),r=.035,seg=.13,puff=.012,wr=.003);bx6(u,'oak',W+.03,.035,.055,0,.635,.006,PD,r=.008);m.merge(u,(0,.40,-D/2+.055),rx=-.20)
    for s in(-1,1):T(m,'brass',[(s*(W/2+.006),.41,.20),(s*(W/2+.006),.60,.20),(s*(W/2+.006),.63,.15),(s*(W/2+.006),.63,-.10),(s*(W/2+.006),.60,-.30)],.010,BR_,8)
    return m
def rrflg():   # rolled signal flags in a wooden rack on the wall
    m=M();ob(m,.50,.10,.018,0,.02,.009,PD);ob(m,.50,.10,.018,0,.44,.009,PD)
    for x,c in((-.17,RE),(0,GN),(.17,(.92,.88,.78))):
        for y in(.05,.47):T(m,'brass',[(x-.032,y,.018),(x-.030,y,.048),(x,y,.062),(x+.030,y,.048),(x+.032,y,.018)],.004,BR_,6)
        cy(m,'oak',.009,.80,(x,-.12,.035),P_,n=10);S(m,'oak',.013,(x,.69,.035),P_,10);L(m,'cotton',[(0,.10),(.016,.10),(.022,.16),(.024,.40),(.026,.62),(.018,.66),(0,.66)],(x,0,.035),c,n=16);T(m,'cotton',[(x+.017,.12,.052),(x-.010,.30,.060),(x+.012,.48,.060),(x-.006,.63,.053)],.005,tuple(k*.8 for k in c),6)
    return m
def rrmap():   # a map of a railway line that exists nowhere: rivers, hills, black lines and white stations
    m=M();W,H=1.16,.70;[ob(m,W,.035,.024,0,y,0,PD) for y in(0,H-.035)];[ob(m,.035,H,.024,s*(W/2-.0175),0,0,PD) for s in(-1,1)];w,h=W/2-.035,H-.07;y0=.035
    q=lambda P,k,C:flat_(m,'paper',P,-.004+.0010*k,C);q([(-w,y0),(w,y0),(w,y0+h),(-w,y0+h)],0,(.90,.84,.68));q([(-w,y0),(-.30,y0),(-.36,y0+.10),(-.45,y0+.20),(-w,y0+.26)],1,(.64,.76,.76))
    def ln(P,e,k,C,n=36):
        t=np.linspace(0,len(P)-1,n);x=np.interp(t,range(len(P)),[p[0] for p in P]);y=np.interp(t,range(len(P)),[p[1] for p in P]);f=lambda a:np.convolve(np.pad(a,3,'edge'),np.ones(7)/7,'valid');z=np.c_[f(x),f(y)+y0]
        for a,b in zip(z,z[1:]):d=b-a;o=np.array((-d[1],d[0]))/(hypot(*d)+1e-9)*e;q([a-o,b-o,b+o,a+o],k,C)
        return z
    ln([(-.42,.16),(-.22,.24),(-.10,.18),(.06,.34),(.20,.36),(.34,.52),(w-.01,.56)],.006,1.2,(.56,.70,.74));g=rnd(9)
    for i in range(26):x,y=g.uniform(-.05,.48),g.uniform(.05,.55);s=g.uniform(.012,.022);q([(x-s,y0+y),(x+s,y0+y),(x,y0+y+s*1.3)],1.6,(.70,.62,.44))
    for P in([(-.50,.36),(-.30,.42),(-.12,.38),(.02,.22),(.22,.20),(.40,.28),(.51,.24)],[(-.12,.38),(.04,.46),(.16,.52),(.30,.44),(.40,.28)],[(.02,.22),(-.06,.12),(.06,.06),(.28,.07)]):
        z=ln(P,.0070,2.4,(.16,.14,.12))
        for c in z[2::6]:q([c+.0180*np.array((cos(a),sin(a))) for a in np.linspace(0,2*pi,11)[:-1]],3.2,(.16,.14,.12));q([c+.0115*np.array((cos(a),sin(a))) for a in np.linspace(0,2*pi,11)[:-1]],3.9,(.97,.94,.86))
    c=np.array((-.46,y0+.50));[q([c+.052*np.array((cos(a),sin(a))),c+.012*np.array((cos(a+pi/2),sin(a+pi/2))),c-.012*np.array((cos(a+pi/2),sin(a+pi/2)))],2.2,(.60,.22,.16) if i==1 else (.30,.26,.22)) for i,a in enumerate((0,pi/2,pi,3*pi/2))];return m
def rrpot():   # a speckled enamel coffee pot, two cups and a folded cloth on a tin tray
    m=M();ob(m,.40,.012,.27,0,0,0,(.70,.72,.74),'alu',.005);L(m,'enamel',[(0,0),(.082,0),(.086,.010),(.058,.17),(.060,.178),(.054,.178),(0,.176)],(-.07,.012,-.01),BL_,n=30);L(m,'enamel',[(.056,0),(.030,.022),(.008,.030),(.014,.042),(.010,.054),(0,.056)],(-.07,.188,-.01),BL_,n=24)
    T(m,'enamel',[(-.140,.075,-.01),(-.182,.130,-.01),(-.205,.185,-.01)],.012,BL_,10);T(m,'enamel',[(-.012,.170,-.01),(.044,.165,-.01),(.050,.105,-.01),(.008,.055,-.01)],.0075,BL_,8);g=rnd(2)
    for i in range(34):a,y=g.uniform(0,2*pi),g.uniform(.02,.165);r=.0862-(y-.01)*.175;S(m,'enamel',.0032,(-.07+r*cos(a),.012+y,-.01+r*sin(a)),WH,5)
    for x,z in((.085,-.055),(.115,.065)):L(m,'enamel',[(0,0),(.036,0),(.043,.062),(.044,.066),(.040,.064),(.034,.008),(0,.008)],(x,.012,z),WH,n=24);T(m,'enamel',[(x+.042,.070,z),(x+.068,.066,z),(x+.064,.036,z),(x+.039,.030,z)],.0050,BL_,7);cy(m,'gloss',.037,.003,(x,.056,z),(.20,.11,.06),n=22)
    return m
def rrcrk():   # a stoneware water cooler with a tap, on a turned stand
    m=M();L(m,'oak',[(0,0),(.15,0),(.15,.02),(.13,.03),(.13,.40),(.17,.42),(.17,.445),(0,.445)],(0,0,0),PD,n=28);L(m,'ceramic',[(0,0),(.140,0),(.150,.015),(.152,.30),(.140,.335),(.142,.35),(0,.35)],(0,.445,0),(.90,.86,.76),n=34);L(m,'oak',[(0,0),(.150,0),(.150,.020),(.03,.026),(.022,.05),(.026,.064),(0,.068)],(0,.795,0),P_,n=30)
    [L(m,'ceramic',[(.1515,y),(.1535,y+.002),(.1535,y+.012),(.1515,y+.014)],(0,.445,0),BL_,n=34) for y in(.045,.245)];T(m,'brass',[(0,.505,.150),(0,.505,.200),(0,.480,.206)],.010,BR_,10);ob(m,.045,.008,.012,0,.522,.186,BR_,'brass');cy(m,'brass',.005,.02,(0,.508,.186),BR_,n=8);return m
def rrsig():   # a switch lamp on an iron post: red to two sides, green to the others
    m=M();L(m,'black',[(0,0),(.15,0),(.15,.02),(.05,.05),(.026,.09),(.022,.92),(.034,.95),(.034,.97),(0,.97)],(0,0,0),IR,n=24);ob(m,.21,.22,.21,0,.97,0,IR,'black',.012);L(m,'black',[(0,0),(.12,0),(.10,.030),(.05,.05),(.05,.085),(.064,.09),(.05,.115),(0,.12)],(0,1.19,0),IR,n=26)
    for i in range(4):
        u=M();C=(.90,.12,.08) if i%2==0 else (.10,.62,.36);o=M();L(o,'black',[(.060,0),(.078,0),(.078,.018),(.060,.018)],(0,0,0),IR,n=26);L(o,'shade',[(.062,.004),(.05,.016),(.028,.025),(0,.028)],(0,0,0),C,n=22);u.merge(o,(0,1.085,.104),rx=pi/2);m.merge(u,(0,0,0),ry=i*pi/2)
    S(m,'glow',.03,(0,1.08,0),(1,.8,.55),10);T(m,'black',[(-.07,1.30,0),(-.075,1.36,0),(0,1.385,0),(.075,1.36,0),(.07,1.30,0)],.006,IR,8);return m
def rrcrt():   # a station's baggage cart: a plank bed on spoked iron wheels
    m=M();W,D=1.24,.66;y=.38
    for i in range(6):ob(m,W,.032,D/6-.006,0,y,-D/2+D/6*(i+.5),P_ if i%2 else (.86,.70,.48))
    for s in(-1,1):ob(m,W,.07,.045,0,y-.07,s*(D/2-.07),RE);ob(m,.05,.06,D-.02,s*(W/2-.05),y-.06,0,RE)
    for x,r in((-.36,.185),(.36,.185)):
        T(m,'black',[(x,r,-D/2+.02),(x,r,D/2-.02)],.012,IR,8);[ob(m,.05,y-.07-r,.04,x,r,s*(D/2-.09),RE) for s in(-1,1)]
        for s in(-1,1):
            z=s*(D/2-.035);u=M();L(u,'black',[(r-.022,-.018),(r,-.018),(r,.018),(r-.022,.018)],(0,0,0),IR,n=30);L(u,'black',[(0,-.028),(.032,-.028),(.032,.028),(0,.028)],(0,0,0),IR,n=14);m.merge(u,(x,r,z),rx=pi/2)
            for a in np.linspace(0,2*pi,9)[:-1]:T(m,'steel' if 0 else 'black',[(x+.028*cos(a),r+.028*sin(a),z),(x+(r-.014)*cos(a),r+(r-.014)*sin(a),z)],.0065,RE,6)
    T(m,'black',[(W/2-.03,y-.03,-.10),(W/2+.10,y+.02,-.06),(W/2+.17,y+.10,0),(W/2+.10,y+.02,.06),(W/2-.03,y-.03,.10)],.010,IR,8);return m
def rrtbl():   # a leaf that folds up from the wall, with two seats' worth of room
    m=M();W,D=.60,.66;zb=-D/2;ob(m,W,.026,D,0,.700,0,P_,r=.012);ob(m,W-.05,.07,.024,0,.628,zb+.014,PD);[ob(m,.012,.012,.05,x,.690,zb+.03,BR_,'brass',.002) for x in(-.2,.2)]
    u=M();bx6(u,'oak',.045,.80,.03,0,0,0,PD);m.merge(u,(0,.012,zb+.03),rx=atan2(.42,.67));return m
_LE=['#7a3b2a','#4a3527','#2f4a3e','#2c3e55','#a5803f','#d8c8a8','#ffffff'];_WO=['#a5372a','#2f4a3e','#2c3e55','#c8a24a','#6b6f73','#e6dcc6','#ffffff'];_GL=['#e8402c','#ffffff','#3fae6a','#f0b43c','#4f86d8']
add12('Railway caboose','Tables',[('rr_dsk','Conductor’s desk with pigeonholes','writing slant lid paper rack '+_k,rrdsk)])
add12('Railway caboose','Seating',[('rr_ben','Long locker to sit on','bench sofa couch storage chest cushion '+_k,rrben,_LE),('rr_sea','Lookout seat','chair high back leather window '+_k,rrsea,_LE)])
add12('Railway caboose','Beds',[('rr_bed','Berth with drawers and a striped blanket','double bed storage wool '+_k,rrbed,_WO)])
add12('Railway caboose','Tables',[('rr_tbl','Fold-down table on a leg','small dining breakfast wall drop leaf '+_k,rrtbl),('rr_crt','Baggage cart with iron wheels','coffee table low plant stand station '+_k,rrcrt)])
add12('Railway caboose','Lamps',[('rr_lan','Hand lamp with a colored globe','lantern signal light red green '+_k,rrlan,_GL),('rr_sig','Switch lamp on an iron post','signal light floor lamp red green '+_k,rrsig)])
add12('Railway caboose','Lamps',[('rr_wal','Brass wall lamp with a soot bell','sconce oil light '+_k,rrwal)],'w')
add12('Railway caboose','Little things',[('rr_flg','Rolled signal flags on a rack','red green white '+_k,rrflg)],'w')
add12('Railway caboose','Wall art',[('rr_map','Map of a railway line','picture framed stations '+_k,rrmap)],'w')
add12('Railway caboose','Little things',[('rr_pot','Speckled coffee pot and cups','enamel tray kitchen '+_k,rrpot),('rr_crk','Stoneware water cooler on a stand','drink tap crock kitchen '+_k,rrcrk)])
LAMP.update(rr_lan=(2,1.1),rr_sig=(2,1.2),rr_wal=(2,1.4))
KIT2+=KIT12[K99:]
