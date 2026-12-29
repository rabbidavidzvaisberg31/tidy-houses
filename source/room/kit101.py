"""For the eight-sided house: things with eight sides, and the clever helps of the 1850s: a speaking tube, a small lift for dishes, a filter for water, a copper tub in a case. All our own drawing."""
from math import sin,cos,pi,hypot,atan2,tan
K101=len(KIT12);_k='octagon eight-sided 1850s parlor '
O_=(1.0,.90,.72);OD=(.62,.44,.28);IR=(.10,.10,.11);BR=(.86,.68,.36);WH=(.95,.93,.88);CR=(.93,.89,.80);T8=tan(pi/8)
_T0=T;_S0=S
def S(m,mat,r,c,C=(1,1,1),n=12,sy=1):return _S0(m,mat,r,c,C,sy,n=n)
def T(m,mat,p,r,C=(1,1,1),n=6):return _T0(m,mat,p,r,n,C)
def ob(m,w,h,d,x,y,z,C=O_,mat='oak',r=.004):bx6(m,mat,w,h,d,x,y,z,C,r=r)   # foot at y
def turn(m,x,z,h,r=.030,y=0,C=O_,mat='oak'):L(m,mat,[(0,0),(r*.55,0),(r*.60,.03*h),(r*.95,.07*h),(r*.62,.12*h),(r*.70,.16*h),(r*1.0,.60*h),(r*.70,.66*h),(r*1.15,.72*h),(r*.80,.78*h),(r*1.1,.82*h),(r*1.1,h),(0,h)],(x,y,z),C,n=10)
def oct8(m,mat,P,C=(1,1,1),c=(0,0,0),turn_=pi/8):   # a body with eight flat sides, from pairs (distance to a side, height)
    V=[];F=[];N=[];U=[];k0=0
    for (r0,y0),(r1,y1) in zip(P[:-1],P[1:]):
        for i in range(8):
            a,b=turn_+i*pi/4,turn_+(i+1)*pi/4;R0,R1=r0/cos(pi/8),r1/cos(pi/8);q=np.array([(R0*cos(a),y0,R0*sin(a)),(R0*cos(b),y0,R0*sin(b)),(R1*cos(b),y1,R1*sin(b)),(R1*cos(a),y1,R1*sin(a))]);mid=(a+b)/2;n=np.array([cos(mid)*(y1-y0),-(r1-r0),sin(mid)*(y1-y0)]);l=np.linalg.norm(n)
            if l<1e-9:continue
            n/=l;d=np.cross(q[2]-q[0],q[3]-q[1])@n
            f=[[0,1,2],[0,2,3]] if d>0 else [[0,2,1],[0,3,2]];k=len(V);V+=list(q);F+=[[k+j for j in t] for t in f];N+=[n]*4;U+=[(2*r0*T8*(j in(1,2)),hypot(r1-r0,y1-y0)*(j>1)+y0) for j in range(4)]
    m.add(mat,np.array(V)+np.array(c),np.array(F),np.array(U,float),C,np.array(N))
def ogtab():   # a center table with eight sides on one heavy turned foot
    m=M();oct8(m,'oak',[(.0,.700),(.52,.700),(.55,.715),(.56,.735),(.55,.750),(0,.750)],O_);oct8(m,'oak',[(0,.62),(.45,.62),(.45,.700)],OD)
    for i in range(8):a=i*pi/4;m.merge(_drop(),(.452*cos(a),.61,.452*sin(a)),ry=pi/2-a)
    L(m,'oak',[(0,.10),(.13,.10),(.15,.13),(.10,.17),(.065,.22),(.09,.30),(.115,.38),(.085,.46),(.055,.50),(.10,.56),(.16,.60),(.16,.625),(0,.625)],(0,0,0),O_,n=24)
    for i in range(4):
        a=pi/4+i*pi/2;u=M()
        T(u,'oak',[(.08,.165,0),(.15,.170,0),(.22,.145,0),(.29,.095,0),(.36,.050,0),(.42,.040,0)],.030,O_,10);T(u,'oak',[(.08,.125,0),(.15,.128,0),(.22,.108,0),(.29,.070,0),(.36,.034,0)],.024,OD,8)
        S(u,'oak',.034,(.43,.036,0),OD,12);m.merge(u,ry=-a)
    return m
def _drop():
    u=M();S(u,'oak',.022,(0,-.012,0),O_,8);ob(u,.16,.020,.014,0,.02,0,O_);return u
def ogclo():   # a wall clock: an eight-sided frame round the dial, a short case below with a swinging pendulum
    m=M();u=M();oct8(u,'oak',[(.195,-.035),(.205,.0),(.200,.030),(.150,.045),(.142,.036)],O_);m.merge(u,(0,.50,.045),rx=pi/2)
    w=M();cy(w,'enamel',.146,.012,(0,0,0),WH,n=40);m.merge(w,(0,.50,.060),rx=pi/2);T(m,'brass',[(.146*cos(a),.50+.146*sin(a),.076) for a in np.linspace(0,2*pi,41)],.005,BR,8)
    for i in range(12):
        a=i*pi/6;l=.026 if i%3 else .036;m.merge(X_('black',.007 if i%3 else .010,l,.003,IR),(.118*sin(a),.50+.118*cos(a),.0745),rz=-a)
    for a,l,w_ in((-pi/3+.12,.068,.011),(pi/3+.10,.104,.007)):m.merge(X_('black',w_,l,.003,IR),(sin(a)*l*.42,.50+cos(a)*l*.42,.079),rz=-a)
    cy7=M();cy(cy7,'brass',.010,.010,(0,0,0),BR,n=12);m.merge(cy7,(0,.50,.074),rx=pi/2)
    # the short case, coming to a point
    for s in(-1,1):
        ob(m,.022,.22,.09,s*.115,.13,.045,O_);m.merge(X_('oak',.022,.150,.09,O_),(s*.060,.083,.045),rz=-s*.91)
    ob(m,.21,.20,.010,0,.13,.006,OD);pbx(m,'oak',.15,.05,.010,(0,.105,.006),OD);T(m,'steel',[(0,.36,.05),(.012,.175,.05)],.0025,(.8,.8,.8));w=M();cy(w,'brass',.034,.008,(0,0,0),BR,n=24);m.merge(w,(.013,.165,.046),rx=pi/2)
    for s in(-1,1):ob(m,.035,.05,.05,s*.150,.30,.04,O_)
    S(m,'oak',.018,(0,.035,.045),O_,10);return m
def X_(mat,w,h,d,C):u=M();pbx(u,mat,w,h,d,(0,0,0),C);return u
def ogtel():   # a brass telescope on a tall stand, tilted up
    m=M()
    for i in range(3):
        a=pi/2+i*2*pi/3;q=lambda r,y:(r*cos(a),y,r*sin(a));T(m,'oak',[q(.045,.98),q(.185,.50),q(.33,.03)],.018,O_,10);T(m,'brass',[q(.314,.085),q(.335,.012)],.0215,BR,10);T(m,'brass',[q(.180,.53),q(.190,.49)],.0215,BR,10);T(m,'brass',[q(0,.46),q(.19,.50)],.005,BR)
    L(m,'oak',[(0,.92),(.035,.92),(.060,.945),(.070,.985),(.055,1.02),(0,1.02)],(0,0,0),O_,n=20);cy(m,'brass',.03,.10,(0,1.02,0),BR,n=16);S(m,'brass',.036,(0,1.14,0),BR,14)
    u=M();L(u,'brass',[(0,-.52),(.020,-.52),(.024,-.50),(.022,-.44),(.026,-.43),(.026,-.24),(.030,-.23),(.030,-.21),(.036,-.20),(.036,.10),(.042,.11),(.042,.13),(.048,.14),(.048,.46),(.056,.47),(.056,.52),(.048,.52),(.046,.49),(0,.485)],(0,0,0),BR,n=24);L(u,'leather',[(.037,-.16),(.0385,-.15),(.0385,.05),(.037,.06)],(0,0,0),(.42,.22,.14),n=24);cy(u,'clear',.045,.004,(0,.492,0),(.7,.8,.9),n=24)
    m.merge(u,(0,1.185,0),rx=pi/2-.42);return m
def ogfil():   # a tall stoneware jar with a tap that cleans water through charcoal
    m=M();G_=(.80,.72,.58);L(m,'ceramic',[(0,0),(.125,0),(.135,.02),(.14,.10),(.145,.30),(.135,.40),(.12,.43),(.125,.45),(.11,.455),(0,.455)],(0,0,0),G_,n=28);L(m,'ceramic',[(0,.455),(.118,.455),(.122,.47),(.10,.49),(.05,.505),(.022,.51),(.022,.525),(.032,.54),(.020,.555),(0,.558)],(0,0,0),(.42,.30,.20),n=28)
    for y in(.05,.37):T(m,'ceramic',[((.1465 if y>.2 else .139)*cos(a),y,(.1465 if y>.2 else .139)*sin(a)) for a in np.linspace(0,2*pi,33)],.006,(.24,.34,.52),8)
    for i in range(14):   # a ring of blue leaves
        a=i*2*pi/14;u=M();S(u,'ceramic',.021,(0,0,0),(.24,.34,.52),8);m.merge(u,(.137*cos(a),.21+.022*(i%2),.137*sin(a)))
    T(m,'brass',[(0,.085,.13),(0,.085,.185),(0,.075,.20),(0,.050,.20)],.011,BR,8);ob(m,.010,.035,.010,0,.095,.17,BR,'brass',.002);ob(m,.044,.010,.012,0,.128,.17,BR,'brass',.003)
    for s in(-1,1):T(m,'ceramic',[(s*.135,.30,0),(s*.180,.29,0),(s*.175,.34,0),(s*.13,.35,0)],.012,G_,8)
    return m
def ogdum():   # a small lift for dishes, let into the wall: a cased opening, a shelf on ropes, a crank
    m=M();W,H,D=.74,1.36,.22;y0=0
    for s in(-1,1):ob(m,.085,H,.05,s*(W/2-.0425),0,D/2-.025,O_)
    ob(m,W+.06,.10,.06,0,H-.02,D/2-.025,O_);ob(m,W+.10,.030,.09,0,H+.08,D/2-.020,O_);ob(m,W+.06,.045,.10,0,.44,D/2-.010,O_);ob(m,W-.17,.44,.020,0,0,D/2-.035,OD);ob(m,W-.29,.32,.014,0,.06,D/2-.024,O_,r=.006)
    ob(m,W-.10,H,.012,0,0,-D/2+.006,(.30,.22,.16));[ob(m,.012,H,D-.05,s*(W/2-.075),0,-.02,(.34,.25,.18)) for s in(-1,1)];ob(m,W-.10,.012,D-.05,0,H-.03,-.02,(.34,.25,.18))
    for y in(.50,.80,1.10):ob(m,W-.20,.018,D-.08,0,y,-.02,O_)
    for s in(-1,1):ob(m,.018,.62,D-.08,s*(W/2-.105),.50,-.02,O_);T(m,'jute',[(s*.05,1.118,-.02),(s*.05,1.33,-.02)],.008,(.86,.72,.50))
    for i in range(5):cy(m,'ceramic',.085,.007,(-.12,.519+.009*i,-.015),WH,n=22,r2=.088)
    cy(m,'ceramic',.045,.10,(.13,.519,-.01),(.62,.72,.80),n=18,r2=.055);cy(m,'ceramic',.060,.085,(-.14,.819,-.01),(.72,.45,.30),n=18,r2=.075);[cy(m,'clear',.026,.09,(.06+.07*i,.819,-.015),(.9,.95,.95),n=12) for i in range(3)]
    w=M();cy(w,'black',.052,.020,(0,0,0),IR,n=24);T(w,'black',[(0,.02,0),(.085,.029,0)],.008,IR);cy(w,'oak',.013,.07,(.085,.028,0),O_,n=12);m.merge(w,(W/2-.0425,.88,D/2),rx=pi/2);return m
def oglad():   # tall shelves with a ladder on a brass rail
    m=M();W,H,D=1.86,2.52,.34;g=rnd(11);PAL=[(.42,.16,.13),(.20,.29,.24),(.22,.26,.40),(.56,.40,.22),(.70,.62,.48),(.32,.20,.15),(.48,.30,.34)]
    ob(m,W,.10,D,0,0,0,OD);[ob(m,.036,H-.10,D-.02,x,.10,-.01,O_) for x in(-W/2+.018,-W/6,W/6,W/2-.018)];ob(m,W-.02,H-.10,.012,0,.10,-D/2+.008,OD)
    for z,w,h,y in((0,W+.06,.05,H-.02),(0,W+.12,.03,H+.03),(0,W+.02,.09,H-.11)):ob(m,w,h,D+(w-W)*.6-(.02 if h>.08 else 0),0,y,z,O_)
    Y_=[.10,.52,.90,1.24,1.56,1.86,2.14]
    for y in Y_:ob(m,W-.04,.024,D-.03,0,y,-.008,O_)
    for b in range(3):
        x0=-W/2+.04+b*(W/3)+(.0 if b==0 else -.005);x1=x0+W/3-.055
        for yi,y in enumerate(Y_):
            top=(Y_+[H-.09])[yi+1]-y-.03;x=x0;sk=(b*3+yi)%5==2
            while x<x1-.03:
                w=g.uniform(.026,.052);h=min(top-.02,g.uniform(.62,.93)*top)
                if sk and .40<(x-x0)/(x1-x0)<.62:x+=.17;continue
                if x+w>x1:break
                C_=PAL[int(g.randint(7))];pbx(m,'leather',w-.002,h,g.uniform(.17,.21),(x+w/2,y+.024+h/2,-.05),tuple(np.array(C_)*g.uniform(.85,1.15)));x+=w
    yr=2.02;T(m,'brass',[(-W/2+.02,yr,D/2+.055),(W/2-.02,yr,D/2+.055)],.012,BR,10)
    for x in(-W/2+.018,-W/6,W/6,W/2-.018):T(m,'brass',[(x,yr,D/2-.02),(x,yr,D/2+.055)],.008,BR);S(m,'brass',.018,(x,yr,D/2+.055),BR,8)
    x=.38;zt,zb=D/2+.070,D/2+.44;a=atan2(zb-zt,yr);l=hypot(zb-zt,yr)+.10
    for s in(-1,1):
        m.merge(X_('oak',.030,l,.062,O_),(x+s*.20,.045+l*cos(a)/2,zb-l*sin(a)/2),rx=-a)
        w=M();cy(w,'black',.042,.022,(0,-.011,0),IR,n=18);m.merge(w,(x+s*.20,.042,zb+.005),rz=pi/2)
        T(m,'brass',[(x+s*.20,yr-.02,zt+.03),(x+s*.20,yr+.045,zt+.03),(x+s*.20,yr+.035,zt-.03),(x+s*.20,yr-.02,zt-.032)],.007,BR)
    for i in range(7):y=.27+.265*i;ob(m,.38,.024,.095,x,y,zb-(y-.045)*tan(a),O_)
    return m
def ogset():   # a settee with a round cushion framed in its back, like a locket
    m=M();W=1.62;D=.66;C_=(1,1,1)
    for x in(-W/2+.09,W/2-.09):turn(m,x,D/2-.07,.30,.030,0,OD);T(m,'oak',[(x,.32,-D/2+.09),(x*1.02,.14,-D/2+.05),(x*1.04,.0,-D/2+.02)],.024,OD,8)
    P=[(-W/2+.02,-.18),(-W/2+.06,.10),(-W/2+.18,.27),(-.40,.34),(0,.31),(.40,.34),(W/2-.18,.27),(W/2-.06,.10),(W/2-.02,-.18)]
    ob(m,W-.16,.09,D-.12,0,.28,-.01,OD);T(m,'oak',[(x,.325,z) for x,z in P],.036,OD,10);BW(m,'velvet',W-.18,.14,D-.12,(0,.425,.01),C_,r=.055,seg=.09,puff=.03)
    zb=-D/2+.05;tl=.17;y0=.50
    def el(cx,cy_,rx_,ry_,r,k=34):T(m,'oak',[(cx+rx_*cos(a),cy_+ry_*sin(a),zb-(cy_+ry_*sin(a)-y0)*tl) for a in np.linspace(0,2*pi,k+1)],r,OD,8)
    def pad(cx,cy_,rx_,ry_,t=.10):
        u=M();S(u,'velvet',1.,(0,0,0),C_,24);m.merge(sc(u,rx_,ry_,t),(cx,cy_,zb-(cy_-y0)*tl+.012),rx=-tl)
    pad(0,.80,.235,.285,.075);el(0,.80,.245,.295,.026)
    for s in(-1,1):   # the two side backs roll down into the arms
        Q=[(s*.24,.86),(s*.40,.98),(s*.58,.98),(s*.74,.84),(s*.80,.66),(s*.78,.55)];T(m,'oak',[(x,y,zb-(y-y0)*tl+max(0,abs(x)-.62)*.55) for x,y in Q],.026,OD,8);BW(m,'velvet',.46,.38,.10,(s*.49,.72,zb+.005),C_,r=.045,seg=.09,puff=.02)
        A_=[(s*.77,.64,zb+.06),(s*.80,.66,zb+.22),(s*.79,.64,zb+.40),(s*.755,.56,zb+.47),(s*.74,.44,zb+.45),(s*.735,.34,zb+.44)];T(m,'oak',A_,.026,OD,8);BW(m,'velvet',.07,.05,.24,(s*.80,.685,zb+.22),C_,r=.022,seg=.06)
    for k in range(-3,4):S(m,'oak',.022-.003*abs(k),(k*.045,1.115-.010*k*k*.6,zb-.615*tl),O_,8)
    for k in range(5):a=k*2*pi/5;S(m,'oak',.018,(.026*cos(a),1.145+.026*sin(a),zb-.64*tl),O_,8)
    return m
def sc(u,x,y,z):
    o=M()
    for k,l in u.p.items():
        for q in l:P=np.asarray(q[0],float)*(x,y,z);N=np.asarray(q[-1] if len(q)<=5 else q[4],float);o.add(k,P,q[1],q[2],q[3],np.asarray(u_n(q),float)/(x,y,z)/np.linalg.norm(np.asarray(u_n(q),float)/(x,y,z),axis=1)[:,None])
    return o
def u_n(q):return next(v for v in q[2:] if np.ndim(v)==2 and np.shape(v)[1]==3 and len(v)==len(q[0]))
def ogrug():   # a rug of eight sides, braided in rings
    m=M();n=9;R=1.05
    for i in range(n):
        r1=R*(n-i)/n;r0=R*(n-i-1)/n;C_=[(1,1,1),(.95,.90,.78),(.62,.60,.58),(.95,.90,.78)][i%4]
        oct8(m,'wool',[(r1-.004,.0),(r1,.008),(r1-.012,.016),(r0+.010,.016),(max(r0,.0),.010)] if r0>0 else [(r1,.008),(r1-.012,.016),(0,.016)],C_)
    return m
def ogrng():   # a low black cookstove with a high back shelf, nickel-bright edges, its own pipe
    m=M();W,D,H=1.02,.64,.74;NK=(.82,.82,.80)
    for x in(-1,1):
        for z in(-1,1):T(m,'black',[(x*(W/2-.10),.20,z*(D/2-.09)),(x*(W/2-.05),.10,z*(D/2-.05)),(x*(W/2-.02),0,z*(D/2-.02))],.022,IR,8)
    ob(m,W,H-.22,D,0,.19,0,IR,'black',.012);ob(m,W+.10,.035,D+.08,0,H-.03,.01,IR,'black',.012);T(m,'steel',[(-W/2-.05,H-.012,D/2+.055),(W/2+.05,H-.012,D/2+.055)],.010,NK,8)
    for x,w,y,h in((-.28,.36,.30,.34),(.22,.50,.25,.39)):
        ob(m,w,h,.022,x,y,D/2+.006,(.13,.13,.14),'black',.008);ob(m,w-.09,h-.09,.012,x,y+.045,D/2+.020,(.17,.17,.18),'black',.006)
        for a in range(8):u=M();S(u,'steel',.012,(0,0,0),NK,6);m.merge(u,(x+(.055)*cos(a*pi/4),y+h/2+.055*sin(a*pi/4),D/2+.030))
        T(m,'steel',[(x+w/2-.03,y+h*.42,D/2+.03),(x+w/2-.03,y+h*.42,D/2+.065),(x+w/2-.03,y+h*.62,D/2+.065),(x+w/2-.03,y+h*.62,D/2+.03)],.006,NK)
    for x in(-.30,.06):
        for z in(-.12,.16):cy(m,'black',.105,.008,(x,H+.003,z),(.16,.16,.17),n=26);cy(m,'black',.070,.004,(x,H+.010,z),(.08,.08,.09),n=22)
    ob(m,W-.02,.62,.030,0,H,-D/2+.02,IR,'black',.006);ob(m,W+.02,.026,.24,0,H+.60,-D/2+.115,IR,'black',.008);T(m,'steel',[(-W/2,H+.625,-D/2+.235),(W/2,H+.625,-D/2+.235)],.008,NK,8)
    for s in(-1,1):T(m,'black',[(s*(W/2-.05),H+.60,-D/2+.20),(s*(W/2-.05),H+.48,-D/2+.15),(s*(W/2-.05),H+.40,-D/2+.04)],.010,IR)
    ob(m,.18,.30,.40,W/2-.10,H,-.06,IR,'black',.010) if 0 else None
    cy(m,'black',.075,.62,(.32,H,-D/2+.12),(.13,.13,.14),n=22);cy(m,'black',.075,1.0-.02,(.32,H+.64,-D/2+.12),(.13,.13,.14),n=22);[cy(m,'steel',.080,.02,(.32,y,-D/2+.12),NK,n=22) for y in(H+.02,H+.66,H+1.20)]
    L(m,'brass',[(0,0),(.085,0),(.115,.05),(.10,.11),(.05,.14),(.05,.15),(0,.16)],(-.30,H+.012,-.12),(.90,.46,.28),n=22);T(m,'brass',[(-.30+.10,H+.07,-.12),(-.30+.17,H+.12,-.12),(-.30+.19,H+.14,-.12)],.013,(.90,.46,.28),8);T(m,'black',[(-.30-.08,H+.12,-.12),(-.30-.05,H+.22,-.12),(-.30+.05,H+.22,-.12),(-.30+.08,H+.12,-.12)],.006,IR);return m
def oglam():   # a hanging oil lamp: a painted dome, prisms round its edge, a chain to pull it down
    m=M();H=1.02;cy(m,'brass',.055,.016,(0,H-.016,0),BR,n=22);T(m,'brass',[(0,H,0),(0,.60,0)],.005,BR)
    L(m,'shade',[(.045,.50),(.08,.49),(.15,.44),(.195,.36),(.205,.305),(.201,.305),(.190,.358),(.147,.434),(.079,.484),(.045,.494)],(0,0,0),(1.,.93,.82),n=30);T(m,'brass',[(.205*cos(a),.303,.205*sin(a)) for a in np.linspace(0,2*pi,37)],.006,BR,8)
    for i in range(24):a=i*pi/12;x,z=.205*cos(a),.205*sin(a);L(m,'clear',[(0,-.075),(.007,-.055),(.009,-.03),(.004,-.004),(0,0)],(x,.296,z),(.95,.97,1.),n=4)
    L(m,'brass',[(0,.04),(.02,.045),(.03,.07),(.09,.10),(.10,.15),(.07,.185),(.035,.20),(.035,.235),(0,.235)],(0,0,0),BR,n=24);L(m,'clear',[(.030,.235),(.036,.28),(.028,.36),(.022,.46)],(0,0,0),(1,1,1),n=16);S(m,'glow',.018,(0,.275,0),(1,.82,.5),10,1.7)
    for i in range(3):a=i*2*pi/3+.4;T(m,'brass',[(.10*cos(a),.13,.10*sin(a)),(.17*cos(a),.16,.17*sin(a)),(.205*cos(a),.30,.205*sin(a)),(.16*cos(a),.48,.16*sin(a)),(.03*cos(a),.62,.03*sin(a)),(0,.66,0)],.0055,BR)
    S(m,'brass',.014,(0,.028,0),BR,8);return m
def ogsta():   # a fern stand: eight-sided shelves, one above the other, on thin turned legs
    m=M()
    for y,r in((.14,.17),(.46,.19),(.78,.17)):oct8(m,'oak',[(0,y),(r,y),(r+.008,y+.010),(r,y+.022),(0,y+.022)],O_)
    for i in range(4):
        a=pi/4+i*pi/2;x,z=.165*cos(a),.165*sin(a);turn(m,x,z,.14,.018);turn(m,x,z,.298,.016,.162);turn(m,x,z,.298,.016,.482)
    return m
def ogman():   # a white marble mantel with a round arch, a scallop on its keystone, a coal grate
    m=M();W=1.46;Dd=.34;ST_=(.94,.93,.91);G1=(.72,.71,.70)
    Q=[(-.35,0),(.35,0)]+[(.35*cos(t),.44+.35*sin(t)) for t in np.linspace(0,pi,17)]
    u=M();_plate(u,W-.10,1.06,Q,Dd/2-.07,Dd/2-.01,ST_);m.merge(u)
    for s in(-1,1):
        ob(m,.05,1.06,Dd-.08,s*(W/2-.075),0,-.03,ST_,'stone');ob(m,.20,.10,.05,s*(W/2-.15),0,Dd/2,ST_,'stone');ob(m,.17,.72,.030,s*(W/2-.15),.12,Dd/2-.002,ST_,'stone',.010);ob(m,.11,.62,.014,s*(W/2-.15),.17,Dd/2+.016,G1,'stone',.006);ob(m,.20,.05,.05,s*(W/2-.15),.86,Dd/2,ST_,'stone')
        k=M();S(k,'stone',.055,(0,0,0),G1,16);m.merge(sc(k,1,1,.35),(s*.44,.93,Dd/2-.008))
    T(m,'stone',[(x*1.10,.44+(y-.44)*1.10 if y>.44 else y,Dd/2-.006) for x,y in [(-.35,0),(-.35,.22)]+[(-.35*cos(t),.44+.35*sin(t)) for t in np.linspace(0,pi,19)]+[(.35,.22),(.35,0)]],.018,ST_,8)
    for i in range(7):a=pi*(i+.5)/7;T(m,'stone',[(.012*cos(a),.80,Dd/2+.014),(.075*cos(a),.80+.10*sin(a),Dd/2+.022)],.013,ST_,6)
    S(m,'stone',.022,(0,.80,Dd/2+.02),ST_,10)
    P=[(-W/2-.03,-Dd/2),(W/2+.03,-Dd/2),(W/2+.03,.10),(W/2-.10,.19),(.28,.175),(0,.225),(-.28,.175),(-W/2+.10,.19),(-W/2-.03,.10)];_slab(m,'stone',P,1.06,1.10,ST_);_slab(m,'stone',[(x*.975,z*.93 if z>0 else z) for x,z in P],1.035,1.06,ST_)
    ob(m,W+.10,.02,.36,0,0,Dd/2+.17,G1,'stone')
    ob(m,.80,.86,.02,0,0,-Dd/2+.03,(.09,.09,.10),'black');[ob(m,.02,.86,.22,s*.39,0,-.03,(.09,.09,.10),'black') for s in(-1,1)];ob(m,.80,.02,.22,0,.84,-.03,(.09,.09,.10),'black')
    _grate(m,-.02,.50);return m
def _plate(m,w,h,Q,z0,z1,C):   # an upright slab with one opening
    from shapely.geometry import Polygon
    from shapely import constrained_delaunay_triangles as cdt
    g=Polygon([(-w/2,0),(w/2,0),(w/2,h),(-w/2,h)]).difference(Polygon(Q));P=[];F=[]
    for t in cdt(g).geoms:k=len(P);P+=list(np.array(t.exterior.coords)[:3]);F.append([k,k+1,k+2])
    P=np.array(P);F=np.array(F);V=np.c_[P,np.full(len(P),z1)];v=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])[:,2];F=np.where((v<0)[:,None],F[:,::-1],F);m.add('stone',V,F,P,C,np.tile((0,0,1.),(len(P),1)))
    for a,b in zip(Q[1:],Q[2:]+Q[:1]):
        a,b=np.array(a),np.array(b);t=b-a;l=hypot(*t)
        if l<1e-6 or abs(a[1])+abs(b[1])<1e-6:continue
        n=np.array((0-(a[0]+b[0])/2,.40-(a[1]+b[1])/2));n/=hypot(*n);V=np.array([(a[0],a[1],z0),(b[0],b[1],z0),(b[0],b[1],z1),(a[0],a[1],z1)]);F=np.array([[0,1,2],[0,2,3]]);F=F if np.cross(V[1]-V[0],V[2]-V[0])@(n[0],n[1],0)>0 else F[:,::-1];m.add('stone',V,F,np.array([(0,z0),(l,z0),(l,z1),(0,z1)]),C,np.tile((n[0],n[1],0.),(4,1)))
def _slab(m,mat,Q,y0,y1,C):   # a flat outline (x,z) with a thickness
    from shapely.geometry import Polygon
    from shapely import constrained_delaunay_triangles as cdt
    Q=np.array(Q,float);n=len(Q);A=.5*(Q[:,0]*np.roll(Q[:,1],-1)-np.roll(Q[:,0],-1)*Q[:,1]).sum()
    if A>0:Q=Q[::-1]
    for i in range(n):
        a,b=Q[i],Q[(i+1)%n];t=(b-a)/hypot(*(b-a));o=(-t[1],t[0]);P=np.array([(a[0],y0,a[1]),(b[0],y0,b[1]),(b[0],y1,b[1]),(a[0],y1,a[1])]);F=np.array([[0,1,2],[0,2,3]]);N=(o[0],0,o[1]);v=np.cross(P[1]-P[0],P[2]-P[0])@np.array(N);F=F if v>0 else F[:,::-1];m.add(mat,P,F,np.c_[P[:,0]+P[:,2],P[:,1]],C,np.tile(N,(4,1)))
    for y,s in((y1,1),(y0,-1)):
        P=[];G=[]
        for g in cdt(Polygon(Q)).geoms:k=len(P);P+=list(np.array(g.exterior.coords)[:3]);G.append([k,k+1,k+2])
        P=np.array(P);G=np.array(G);V=np.c_[P[:,0],np.full(len(P),y),P[:,1]];v=np.cross(V[G[:,1]]-V[G[:,0]],V[G[:,2]]-V[G[:,0]])[:,1]*s;G=np.where((v<0)[:,None],G[:,::-1],G);m.add(mat,V,G,P,C,np.tile((0.,s,0),(len(P),1)))
def _grate(m,z,w):   # coals that burn behind bars
    ob(m,w,.02,.20,0,.12,z,(.08,.08,.085),'black');[T(m,'black',[(-w/2+.02,.15+.042*j,z+.09),(-w/2+.08,.15+.042*j,z+.13),(w/2-.08,.15+.042*j,z+.13),(w/2-.02,.15+.042*j,z+.09)],.007,(.08,.08,.085)) for j in range(4)];g=rnd(11);[ob(m,.025,.14,.025,s*(w/2-.05),0,z,(.08,.08,.085),'black') for s in(-1,1)]
    for i in range(40):x,q=g.uniform(-w*.38,w*.38),g.uniform(-.07,.08);y=.165+.15*g.rand()*(1-abs(x)*2.4);hot=g.rand()<.45;S(m,'glow' if hot else 'matte',.030+.014*g.rand(),(x,y,z+q),(1,.45+.3*g.rand(),.15) if hot else (.05,.045,.045),n=6)
_c=['#33513f','#7a2f35','#2f3d5a','#a9803e','#6a4a5e','#5f7f8a']
add12('Octagon house','Tables',[('og_tab','Eight-sided center table','round parlor pedestal '+_k,ogtab),('og_sta','Three-tier stand with eight sides','plant stand shelf '+_k,ogsta)])
add12('Octagon house','Seating',[('og_set','Settee with a locket back','sofa couch carved velvet '+_k,ogset,_c)])
add12('Octagon house','Storage',[('og_lad','Tall bookcase with a rolling ladder','library books shelves brass rail '+_k,oglad)])
add12('Octagon house','Little things',[('og_clo','Eight-sided wall clock','time pendulum schoolroom '+_k,ogclo)],'w')
add12('Octagon house','Little things',[('og_tel','Brass telescope on a wooden stand','stars spyglass lookout '+_k,ogtel)])
add12('Octagon house','Kitchen',[('og_rng','Black cookstove with a warming shelf','stove range iron cooking pipe '+_k,ogrng),('og_fil','Stoneware water filter with a tap','crock drinking water charcoal '+_k,ogfil),('og_dum','Dish lift with a crank','dumbwaiter shelves elevator '+_k,ogdum)])
add12('Octagon house','Rugs',[('og_rug','Eight-sided braided rug','round rings wool '+_k,ogrug,['#7d3a35','#3f5a4a','#3c4c6c','#b08a4a','#6b5a4c'])])
add12('Octagon house','Lamps',[('og_lam','Hanging oil lamp with prisms','pendant ceiling glass brass '+_k,oglam)],'c')
LAMP.update(og_lam=(2,1.6))
add12('Octagon house','Heating and cooling',[('og_man','White marble mantel with a round arch','fireplace coal grate '+_k,ogman)])
KIT2+=KIT12[K101:]
