"""The spa and the pickleball courts of the club: warm and cold tubs, sauna benches and stove, steam bench, massage table, ice bowl; net, paddles and balls with holes."""
K91=len(KIT12);_k='spa wellness club relax bath'
_CD=(1.02,.80,.58);_CL=(1.16,1.00,.80);_CK=(.80,.56,.36);_CE=(1.0,.76,.54);_TW=(.95,.95,.92);_TG=(.80,.92,.90);_TD=(.30,.46,.47);_SG=(.30,.30,.31);_SL=(.72,.72,.69);_W=(.95,.95,.93)
def q4(m,mat,a,b,c,d,C):   # any four corners, counter-clockwise from the front; the skin runs on along the slope
    P=np.array([a,b,c,d],float);w=np.linalg.norm(P[1]-P[0]);h=np.linalg.norm(P[2]-P[1]);m.add(mat,P,np.array([[0,1,2],[0,2,3]]),np.array([[0,h],[w,h],[w,0],[0,0]]),C)
def _ns(n,R,r2=None):a=(np.arange(n)+.5)*2*pi/n;return [((r2 or R)*np.cos(t),R*np.sin(t)) for t in a]
def _wall(m,mat,n,R,t,y0,y1,C,cap=None,capmat='stone'):   # a many-sided tub: flat sides, a stone rim
    P=np.array(_ns(n,R));
    for i in range(n):
        a,b=P[i],P[(i+1)%n];c=(a+b)/2;l=float(np.hypot(*(b-a)));ry=np.arctan2(c[0],c[1]);o=M();X(o,mat,l+t*.42,y1-y0,t,(0,(y0+y1)/2,-t/2),C,r=.002);m.merge(o,(c[0],0,c[1]),ry=ry)
        if cap:o=M();X(o,capmat,l+.10,.05,cap,(0,y1+.025,-cap/2+.04),_SL,r=.012);m.merge(o,(c[0],0,c[1]),ry=ry)
def sptub(R=1.36,h=.62):   # eight sides of small tiles, a stone rim to sit on, two steps, water that bubbles
    m=M();n=8;_wall(m,'mosaic',n,R,.16,0,h,_TG,cap=.30);cy(m,'mosaic',R-.05,.03,(0,.02,0),_TD,n=n*4);cy(m,'water',R-.20,.012,(0,h-.13,0),n=40)
    L(m,'mosaic',[(R-.56,.03),(R-.56,.30),(R-.14,.30)],C=_TG,n=32);g=rnd(5)
    for i in range(46):a,r=g.uniform(0,2*pi),(R-.32)*np.sqrt(g.rand());S(m,'gloss',g.uniform(.014,.036),(r*np.cos(a),h-.113,r*np.sin(a)),(.97,.98,.99),sy=.35,n=8)
    z=R*np.cos(pi/8);[X(m,'stone',1.0,.20*(i+1),.32,(0,.10*(i+1),z+.62-.32*i-.12),_SL,r=.014) for i in range(2)]
    for s in(-1,1):T(m,'steel',[(s*.42,.0,z+.60),(s*.42,.80,z+.60),(s*.42,1.10,z+.42),(s*.42,1.16,z+.10),(s*.42,1.05,z-.22),(s*.42,.52,z-.26)],.019,12,k=8)
    return m
def spcold(W=1.30,D=1.95,h=.95):   # deep and narrow, dark tile outside, stone steps
    m=M();t=.12
    for a in((W,h,t,0,h/2,D/2-t/2),(W,h,t,0,h/2,-D/2+t/2),(t,h,D-2*t,W/2-t/2,h/2,0),(t,h,D-2*t,-W/2+t/2,h/2,0)):X(m,'mosaic',*a[:3],a[3:],_TD,r=.003)
    X(m,'mosaic',W-2*t,.03,D-2*t,(0,.03,0),(.52,.68,.72));[X(m,'stone',W+.08,.045,.22,(0,h+.022,s*(D/2-.07)),_SL,r=.012) for s in(-1,1)];[X(m,'stone',.22,.045,D-.36,(s*(W/2-.07),h+.022,0),_SL,r=.012) for s in(-1,1)]
    X(m,'water',W-2*t,.012,D-2*t,(0,h-.12,0));g=rnd(3)
    for i in range(26):o=M();X(o,'clear',g.uniform(.05,.10),.045,g.uniform(.05,.09),(0,0,0),(.93,.97,1.),r=.012);m.merge(o,(g.uniform(-W/2+.2,W/2-.2),h-.105,g.uniform(-D/2+.2,D/2-.2)),ry=g.uniform(0,3),rz=g.uniform(-.2,.2))
    for i in range(3):X(m,'stone',.86,.235*(i+1),.30,(0,.1175*(i+1),D/2+.75-.30*i),_SL,r=.012)
    for s in(-1,1):T(m,'steel',[(s*.37,.0,D/2+.86),(s*.37,.92,D/2+.86),(s*.37,1.50,D/2+.24),(s*.37,1.58,D/2-.10),(s*.37,1.40,D/2-.27),(s*.37,.86,D/2-.28)],.019,12,k=8)
    return m
def spbarl(R=.62,h=1.02):   # a wooden plunge tub with hoops and a little ladder
    m=M();n=26;C=(_CD,_CL,_CK)
    for i in range(n):o=M();X(o,'pine',2*pi*R/n+.004,h,.05,(0,h/2,R-.025),((1,.76,.54),(.90,.67,.47),(1.08,.84,.61))[(i*5)%3],r=.004);m.merge(o,(0,0,0),ry=i*2*pi/n)
    cy(m,'pine',R-.03,.04,(0,.05,0),_W,n=30);[ring(m,'steel',R+.006,.009,(0,y,0),(.5,.51,.53),n=46,q=6) for y in(.12,.50,.90)];cy(m,'water',R-.05,.01,(0,h-.13,0),n=36)
    for s in(-1,1):beam(m,'pine',(s*.20,.0,R+.44),(s*.20,h+.10,R+.06),.035,.07,_CE)
    for i in range(4):y=.24*(i+1);X(m,'pine',.40,.035,.12,(0,y,R+.44-.38*y/(h+.10)),_CE,r=.004)
    return m
def spsben(W=2.10):   # two high benches of pale wood with a rest for the back
    m=M();c=_CL
    for y,z0,z1 in((.45,.02,.56),(.92,-.58,-.04)):
        k=6;d=(z1-z0)/k;[X(m,'pine',W,.028,d-.012,(0,y-.014,z0+d*(i+.5)),(c,_CD)[i%3==1],r=.006) for i in range(k)];X(m,'pine',W-.02,.09,.03,(0,y-.075,z1-.03),c,r=.004)
        for x in(-W/2+.06,0,W/2-.06):X(m,'pine',.05,.06,z1-z0-.06,(x,y-.060,(z0+z1)/2-.01),c,r=.003);X(m,'pine',.055,y-.03,.055,(x,(y-.03)/2,z1-.06),c,r=.004);X(m,'pine',.055,y-.03,.055,(x,(y-.03)/2,z0+.06),c,r=.004)
    for y in(1.12,1.24,1.36):X(m,'pine',W,.085,.022,(0,y,-.575),c,r=.006)
    for x in(-.75,.75):X(m,'pine',.05,.50,.03,(x,1.17,-.60),_CD,r=.003)
    o=M();P=[(-.15,.012),(-.10,.045),(-.045,.085),(.01,.112),(.065,.120),(.12,.105)]   # a rest for the head: slats along a gentle curve, on two curved cheeks standing on the bench
    for a,b in zip(P,P[1:]):q=np.arctan2(b[1]-a[1],b[0]-a[0]);t=M();X(t,'pine',.36,.016,np.hypot(b[0]-a[0],b[1]-a[1])-.010,(0,0,0),c,r=.005);[o.add(k,np.c_[p[:,0],p[:,1]*np.cos(q)+p[:,2]*np.sin(q)+(a[1]+b[1])/2+.012,-p[:,1]*np.sin(q)+p[:,2]*np.cos(q)+(a[0]+b[0])/2],f,u,l,None if n is None else np.c_[n[:,0],n[:,1]*np.cos(q)+n[:,2]*np.sin(q),-n[:,1]*np.sin(q)+n[:,2]*np.cos(q)]) for k,v in t.p.items() for p,f,u,l,n in v]
    for x in(-.14,.14):[X(o,'pine',.022,y,.050,(x,y/2,z),_CD,r=.002) for z,y in[(-.125,.030),(-.075,.064),(-.025,.096),(.025,.112),(.075,.114),(.115,.106)]]
    m.merge(o,(-.86,.92,-.30),ry=-pi/2)
    X(m,'terry',.52,.022,.46,(.52,.931,-.30),_TW,r=.010);return m
def spsto():   # stove heaped with stones, a wooden rail round it
    m=M();W,D=.44,.40;[X(m,'steel',.035,.10,.035,(x*.18,.05,z*.16),(.3,.3,.31)) for x in(-1,1) for z in(-1,1)];X(m,'black',W,.60,D,(0,.40,0),(.55,.55,.56),r=.014)
    [X(m,'steel',W+.006,.012,.004,(0,.24+.055*i,D/2+.002),(.40,.40,.42)) for i in range(6)];X(m,'steel',W+.03,.03,D+.03,(0,.70,0),(.55,.55,.57),r=.006);g=rnd(8)
    for i in range(44):a=i*2.4;r=.175*np.sqrt((i+.5)/44);S(m,'stone',g.uniform(.036,.056),(r*np.cos(a)*1.02,.735+.10*(1-(r/.19)**2)+g.uniform(-.012,.012),r*np.sin(a)*.94),tuple(np.array(_SG)*g.uniform(1.0,1.7)),n=8,sy=.82)
    w,d=.72,.66
    for y in(.52,.78):[X(m,'pine',w,.055,.028,(0,y,s*d/2),_CL,r=.005) for s in(-1,1)];[X(m,'pine',.028,.055,d-.02,(s*w/2,y,0),_CL,r=.005) for s in(-1,1)]
    [X(m,'pine',.045,.83,.045,(x*w/2,.415,z*d/2),_CD,r=.004) for x in(-1,1) for z in(-1,1)];return m
def spbuck():   # a wooden pail and a long spoon
    m=M();L(m,'pine',[(0,0),(.115,0),(.140,.22),(.128,.22),(.106,.012),(0,.012)],C=_CL,n=26);[ring(m,'steel',r,.0045,(0,y,0),(.62,.52,.32),n=30,q=5) for r,y in((.121,.045),(.137,.17))];cy(m,'water',.122,.006,(0,.165,0),n=24);T(m,'cordc' if 0 else 'cord',[(-.138,.20,0),(-.10,.34,0),(0,.385,0),(.10,.34,0),(.138,.20,0)],.007,12,(.86,.78,.62),k=8)
    o=M();L(o,'pine',[(0,0),(.035,.0),(.048,.055),(.041,.055),(.030,.010),(0,.010)],C=_CD,n=18);T(o,'pine',[(.04,.04,0),(.18,.10,0),(.40,.17,0)],.0095,8,_CD,k=6);m.merge(o,(.02,.165,.05),ry=-.7,rz=.12);return m
def spsand():   # wall: a timer with sand in it and a thermometer, on a cedar board
    m=M();X(m,'pine',.24,.46,.022,(0,0,.011),_CE,r=.006)
    for y in(-.10,.10):L(m,'brass',[(0,0),(.034,0),(.034,.012),(0,.012)],(-.055,y-.006+(-.006 if y<0 else .006),.055),n=18)
    L(m,'clear',[(.026,-.09),(.026,-.05),(.004,-.004),(.004,.004),(.026,.05),(.026,.09)],(-.055,0,.055),(.93,.97,.97),n=18,sm=2);L(m,'matte',[(0,-.088),(.023,-.088),(.021,-.062),(0,-.040)],(-.055,0,.055),(.80,.42,.24),n=14);[X(m,'brass',.05,.010,.05,(-.055,y,.035)) for y in(-.112,.112)]
    cZ(m,'steel',.056,.014,.055,.05,.029,(.75,.75,.76),n=30);cZ(m,'paper',.050,.003,.055,.05,.0375,_W,n=28);[X(m,'matte',.003,.010,.002,(.055+.042*np.sin(a),.05+.042*np.cos(a),.0395),(.15,.15,.15)) for a in np.linspace(-2.2,2.2,9)];bar7(m,'gloss',(.055,.05,.041),(.081,.080,.041),.0022,(.75,.12,.08));T(m,'cord',[(-.06,.225,.012),(0,.285,.012),(.06,.225,.012)],.005,8,(.86,.78,.62));return m
def spstm(W=2.0):   # a warm bench of small tiles, curved to the back
    m=M();P=[(-.33,0),(.27,0),(.27,.12),(.33,.40),(.31,.46),(.22,.475),(.02,.445),(-.12,.46),(-.20,.58),(-.26,.86),(-.29,1.02),(-.33,1.03)];n=len(P)
    for (a,b),(c,d) in zip(P,P[1:]+P[:1]):q4(m,'mosaic',(-W/2,b,a),(W/2,b,a),(W/2,d,c),(-W/2,d,c),_TG)
    A=[(z,y) for z,y in P]
    for s in(-1,1):   # the two ends
        c=(0.,.2);[q4(m,'mosaic',*((( s*W/2,.2,0.),(s*W/2,b,a),(s*W/2,d,c_),(s*W/2,.2,0.)) if s<0 else ((s*W/2,.2,0.),(s*W/2,d,c_),(s*W/2,b,a),(s*W/2,.2,0.))),_TG) for (a,b),(c_,d) in zip(A,A[1:]+A[:1])]
    return m
def spice():   # a bowl of crushed ice on a stone foot
    m=M();L(m,'stone',[(0,0),(.20,0),(.20,.05),(.12,.10),(.085,.30),(.085,.55),(.13,.66),(.30,.76),(.345,.88),(.345,.92),(.315,.92),(.27,.80),(0,.76)],C=(.40,.42,.43),n=36);L(m,'gloss',[(.31,.86),(.27,.90),(.16,.965),(.0,.99)],C=(.90,.95,.98),n=30);g=rnd(4)
    for i in range(80):a,r=g.uniform(0,2*pi),.29*np.sqrt(g.rand());o=M();X(o,'clear' if i%3 else 'gloss',g.uniform(.022,.042),g.uniform(.018,.03),g.uniform(.022,.040),(0,0,0),(.94,.98,1.),r=.006);m.merge(o,(r*np.cos(a),.985-.11*(r/.29)**2+.006,r*np.sin(a)),ry=g.uniform(0,3),rx=g.uniform(-.5,.5))
    T(m,'steel',[(-.03,.86,-.33),(-.03,1.34,-.34),(-.03,1.46,-.26),(-.03,1.44,-.12),(-.03,1.38,-.08)],.022,12,k=8);T(m,'steel',[(-.03,.0,-.33),(-.03,.90,-.33)],.022,8);o=M();L(o,'steel',[(0,0),(.045,.01),(.050,.05),(.046,.05),(.040,.014),(0,.006)],n=16);T(o,'pine',[(.045,.04,0),(.12,.07,0),(.20,.09,0)],.010,8,_CD);m.merge(o,(.10,.965,.10),ry=-.6);return m
def spfoot():   # warm foot bath in a tiled bench
    m=M();X(m,'mosaic',1.30,.46,.50,(0,.23,-.32),_TG,r=.003);X(m,'pine',1.32,.04,.52,(0,.48,-.32),_CL,r=.010);X(m,'mosaic',1.30,.66,.10,(0,.83,-.52),_TG,r=.003);X(m,'stone',1.34,.04,.14,(0,1.18,-.52),_SL,r=.008)
    for x in(-.33,.33):
        L(m,'brass',[(0,.03),(.17,.03),(.215,.10),(.24,.30),(.26,.33),(.235,.34),(.215,.30),(.19,.11),(0,.06)],(x,0,.20),(.95,.44,.29),n=34);cy(m,'water',.222,.008,(x,.25,.20),n=28);T(m,'brass',[(x,.66,-.47),(x,.66,-.30),(x,.62,-.22),(x,.58,-.21)],.013,8,k=6) if 0 else None;[S(m,'stone',.022,(x+.10*np.cos(a),.075,.20+.10*np.sin(a)),(.5,.5,.48),sy=.6,n=8) for a in range(7)]
        X(m,'terry',.30,.06,.20,(x,.53,-.38),_TW,r=.022)
    return m
def splng():   # a warm stone couch, shaped to a lying body
    m=M();W=.72;U=[(1.02,.40),(.80,.455),(.55,.52),(.30,.52),(.05,.44),(-.15,.42),(-.32,.47),(-.55,.66),(-.78,.88),(-.95,.98)];Z=[(-.98,.94),(-.98,.0),(1.02,0)]
    Q=U+Z;A=np.array(Q)
    for (a,b),(c,d) in zip(Q,Q[1:]+Q[:1]):
        if b==0 and d==0:continue
        q4(m,'mosaic',(-W/2,b,a),(W/2,b,a),(W/2,d,c),(-W/2,d,c),_TD if (a,b) in Z[:2] or (c,d)==(1.02,0) or (a,b)==(1.02,0) else _TG)
    for s in(-1,1):
        for i in range(len(U)-1):
            a,b=U[i],U[i+1];P=[(s*W/2,0,a[0]),(s*W/2,0,b[0]),(s*W/2,b[1],b[0]),(s*W/2,a[1],a[0])];q4(m,'mosaic',*(P[::-1] if s<0 else P),_TD)
    X(m,'terry',.46,.07,.24,(0,1.0,-.80),_TW,r=.03) if 0 else m.merge((lambda o:(X(o,'terry',.44,.07,.22,(0,0,0),_TW,r=.03),o)[1])(M()),(0,.82,-.66),rx=.80);return m
def spmass():   # a massage table made up with a sheet and a rolled towel, drawers below
    m=M();X(m,'oak',.62,.42,1.50,(0,.27,0),(.74,.56,.38),r=.010);X(m,'oak',.54,.06,1.42,(0,.03,0),(.36,.27,.19),r=.004)
    for i in range(3):X(m,'oak',.018,.34,.44,(.318,.28,-.48+.48*i),(.80,.62,.43),r=.006);S(m,'brass',.012,(.335,.40,-.48+.48*i),n=9)
    X(m,'leather',.74,.10,1.90,(0,.56,0),(.86,.82,.74),r=.035);X(m,'cotton',.755,.10,1.30,(0,.568,.20),(1,1,1),r=.036);X(m,'cotton',.77,.028,.24,(0,.612,-.38),(1,1,1),r=.012);X(m,'terry',.765,.115,.30,(0,.570,.66),(1,1,1),r=.036)
    o=M();ring(o,'leather',.105,.042,(0,0,0),(.86,.82,.74),n=36,q=12);m.merge(o,(0,.585,-1.08));[bar7(m,'steel',(s*.10,.54,-.90),(s*.10,.54,-1.06),.010) for s in(-1,1)];cX(m,'terry',.075,.44,0,.690,.42,_TW,n=20);return m
def spcart():   # oils, warm stones, towels
    m=M();[X(m,'oak',.56,.03,.38,(0,y,0),(.78,.60,.42),r=.006) for y in(.16,.48,.80)];[X(m,'oak',.03,.70,.03,(x*.26,.45,z*.17),(.70,.53,.36),r=.004) for x in(-1,1) for z in(-1,1)];[S(m,'black',.035,(x*.25,.05,z*.16),(.3,.3,.3),n=12) for x in(-1,1) for z in(-1,1)];[X(m,'steel',.012,.07,.012,(x*.25,.11,z*.16)) for x in(-1,1) for z in(-1,1)];T(m,'brass',[(-.28,.76,-.14),(-.34,.86,-.14),(-.34,.86,.14),(-.28,.76,.14)],.009,10,k=6)
    for i,(c,h) in enumerate((((.42,.24,.10),.15),((.75,.52,.18),.13),((.30,.42,.28),.11))):L(m,'clear' if 0 else 'gloss',[(0,0),(.026,0),(.028,h*.6),(.012,h*.78),(.012,h),(0,h)],(-.20+.075*i,.816,-.10),c,n=16);cy(m,'pine',.014,.022,(-.20+.075*i,.816+h,-.10),_CD,n=12)
    X(m,'slate',.30,.022,.16,(.08,.826,.06),r=.004);g=rnd(6);[S(m,'stone',r,(x,.838+r*.42,z),(.20,.20,.21),sy=.46,sx=1.25,n=12) for r,x,z in((.034,-.02,.04),(.030,.06,.09),(.036,.10,.03),(.027,.16,.08),(.026,.19,.03))]
    for i in range(3):cX(m,'terry',.055,.30,-.02,.55+(.10 if i==2 else 0),(-.08,.04,-.02)[i],(_TW,_TG,_TW)[i],n=16)
    [X(m,'terry',.42,.05,.28,(0,.20+.052*i,0),(_TW,_TG)[i%2],r=.018) for i in range(3)];L(m,'ceramic',[(0,0),(.035,0),(.045,.05),(.041,.05),(.032,.008),(0,.008)],(.22,.815,-.10),_W,n=18);cy(m,'glow',.028,.010,(.22,.850,-.10),(1,.72,.40),n=14);return m
def sprain():   # a wide shower head on a wooden back, a teak grate below
    m=M();X(m,'pine',.36,2.20,.03,(0,1.12,-.44),_CE,r=.006);[X(m,'pine',.88,.03,.075,(0,.045,-.40+.095*i),_CE,r=.005) for i in range(10)];[X(m,'pine',.05,.03,.94,(x,.015,.03),(.78,.58,.41),r=.003) for x in(-.36,0,.36)]
    T(m,'steel',[(0,1.05,-.41),(0,2.10,-.41),(0,2.20,-.36),(0,2.22,-.20),(0,2.20,.0),(0,2.16,.02)],.013,14,k=8);cy(m,'steel',.17,.014,(0,2.135,.02),n=40);cy(m,'black',.155,.003,(0,2.131,.02),(.4,.4,.42),n=30);X(m,'steel',.12,.20,.02,(0,1.12,-.418),r=.008);cZ(m,'steel',.03,.05,0,1.15,-.385,n=20);cZ(m,'steel',.018,.04,0,1.06,-.39,n=16);return m
def spfall():   # a pail on a rope: pull and it tips cold water
    m=M();X(m,'pine',.10,2.30,.05,(0,1.15,-.42),_CE,r=.006);beam(m,'pine',(0,2.24,-.42),(0,2.24,.16),.07,.07,_CE);beam(m,'pine',(0,1.85,-.40),(0,2.20,-.06),.05,.05,_CE);o=M();L(o,'pine',[(0,0),(.13,0),(.165,.27),(.150,.27),(.118,.014),(0,.014)],C=_CL,n=24);[ring(o,'steel',r,.005,(0,y,0),(.62,.52,.32),n=28,q=5) for r,y in((.137,.05),(.158,.21))];cy(o,'water',.140,.006,(0,.215,0),n=20);m.merge(o,(0,1.80,.06))
    [T(m,'steel',[(s*.17,1.98,.06),(s*.17,2.24,.06),(s*.04,2.24,.06)],.008,6) for s in(-1,1)];T(m,'cord',[(.0,1.82,.21),(.05,1.60,.23),(.05,1.18,.23)],.007,8,(.86,.78,.62),k=5);S(m,'pine',.028,(.05,1.16,.23),_CD,n=12);[X(m,'pine',.80,.03,.075,(0,.045,-.36+.095*i),_CE,r=.005) for i in range(9)];[X(m,'pine',.05,.03,.84,(x,.015,.02),(.78,.58,.41),r=.003) for x in(-.33,.33)];return m
def spbsau(R=1.02,Ln=2.30):   # a sauna like a barrel lying down, benches along both sides
    m=M();n=26;yc=R+.16;t=.045
    for i in range(n):
        a=i*2*pi/n;o=M();X(o,'pine',2*pi*R/n+.004,t,Ln,(0,R-t/2,0),((1,.76,.54),(.88,.65,.46),(1.08,.84,.61))[(i*7)%3],r=.005);m.merge(o,(0,yc,0),rz=a)
    for z in(-Ln/2+.22,0,Ln/2-.22):cZ_=[(np.cos(a)*(R+.004),yc+np.sin(a)*(R+.004),z) for a in np.linspace(0,2*pi,41)];T(m,'steel',cZ_,  .012,30,(.52,.53,.55))
    for z in(-Ln*.32,Ln*.32):
        X(m,'pine',1.70,.16,.16,(0,.08,z),(.70,.50,.34),r=.006);[X(m,'pine',.34,.22,.14,(s*.62,.25,z),(.70,.50,.34),r=.006) for s in(-1,1)]
    def end(z,door):
        f=yc-R*.97;x0=.36
        k=int(2*R/.115)
        for i in range(k):
            x=-R+(i+.5)*2*R/k;hh=np.sqrt(max(0,(R-.05)**2-max(abs(x)-.0575,0)**2) if 1 else 0);hh=np.sqrt(max(.001,(R-.05)**2-(abs(x)+.05)**2)) if abs(x)+.05<R-.05 else 0
            if hh<.08:continue
            a,b=yc-hh,yc+hh;C=((1,.76,.54),(.92,.69,.49))[i%2];w=2*R/k-.004
            if door and abs(x)<x0:
                X(m,'pine',w,max(.02,.36-a),.04,(x,(a+.36)/2,z),C,r=.003);X(m,'pine',w,b-1.94,.04,(x,(1.94+b)/2,z),C,r=.003) if b>1.96 else None
            else:X(m,'pine',w,b-a,.04,(x,yc,z),C,r=.003)
    end(Ln/2-.10,True);end(-Ln/2+.10,False);z=Ln/2-.10
    X(m,'clear',.70,1.54,.012,(0,1.15,z),(.80,.84,.84));[X(m,'pine',.05,1.60,.06,(s*.37,1.15,z),_CE,r=.004) for s in(-1,1)];X(m,'pine',.79,.05,.06,(0,1.95,z),_CE,r=.004);cY(m,'pine',.014,.34,.27,1.0,z+.05,_CK,n=10);[cZ(m,'steel',.007,.05,.27,y,z+.025,n=8) for y in(1.04,1.30)]
    [X(m,'pine',.46,.03,Ln-.34,(s*.66,.66,-.02),_CL,r=.006) for s in(-1,1)];X(m,'black',.34,.46,.34,(0,.56,-.72),(.5,.5,.5),r=.01);g=rnd(2);[S(m,'stone',.05,(g.uniform(-.12,.12),.82,-.72+g.uniform(-.12,.12)),(.4,.4,.41),n=8) for _ in range(10)]
    cY(m,'steel',.055,.62,.0,yc+R-.12,-.72,(.45,.45,.47),n=16);L(m,'steel',[(0,.62),(.12,.62),(.03,.72),(0,.73)],(0,yc+R-.12,-.72),(.45,.45,.47),n=16);[X(m,'pine',.90,.05,.30,(0,.10+.17*i,Ln/2+.42-.28*i),(.9,.68,.48),r=.008) for i in range(2)];[X(m,'pine',.07,.20,.52,(s*.36,.10,Ln/2+.28),(.72,.53,.37),r=.004) for s in(-1,1)];return m
def spmach():   # makes the steam and heats the tubs
    m=M();X(m,'steel',.92,.86,.42,(-.10,.58,0),(.82,.83,.84),r=.014);[X(m,'steel',.05,.15,.36,(x,.075,0),(.4,.4,.42)) for x in(-.48,.28)];X(m,'enamel',.46,.40,.012,(-.28,.70,.214),(.16,.22,.26),r=.006);X(m,'led',.18,.08,.004,(-.34,.80,.222),(.35,.80,.95));[cZ(m,'plas',.020,.014,-.20+.065*i,.80,.226,((.2,.7,.3),(.85,.2,.15),_W)[i],n=14) for i in range(3)];[cZ(m,'steel',.045,.02,.12+.13*i,.80,.220,n=20) for i in range(2)];[cZ(m,'paper',.038,.003,.12+.13*i,.80,.232,_W,n=18) for i in range(2)];[X(m,'black',.16,.008,.003,(.18,.36+.03*i,.212)) for i in range(5)]
    cY(m,'enamel',.17,.92,.56,.10,-.02,(.92,.93,.93),n=24);L(m,'enamel',[(.17,1.02),(.14,1.09),(0,1.12)],(.56,0,-.02),(.92,.93,.93),n=24);[T(m,'brass',[(x,1.0 if x<.4 else 1.10,z),(x,1.55,z),(x,1.95,z)],.015,6,(.95,.44,.29)) for x,z in((-.38,-.10),(-.14,-.10),(.56,-.02))];[S(m,'brass',.028,(x,1.38,z+.0),n=10) for x,z in((-.38,-.10),(-.14,-.10),(.56,-.02))];[X(m,'gloss',.07,.014,.016,(x+.02,1.38,z+.03),(.75,.12,.08)) for x,z in((-.38,-.10),(-.14,-.10),(.56,-.02))];return m
def pbnet():   # pickleball net: 22 feet wide, lower in the middle
    m=M();w=6.70;C=(.12,.13,.15);f=lambda x:.914-.050*(1-(2*x/w)**2)
    for s in(-1,1):cy(m,'enamel',.036,.94,(s*w/2,0,0),C,n=14);X(m,'enamel',.07,.05,.80,(s*w/2,.03,0),C,r=.012);[cZ(m,'black',.035,.03,s*w/2+s*.05 if 0 else s*w/2,.035,z,n=12) if 0 else None for z in(-.38,.38)];cy(m,'enamel',.042,.012,(s*w/2,.94,0),C,n=14)
    X(m,'enamel',w,.045,.045,(0,.05,0),C,r=.008);X(m,'enamel',.035,.80,.035,(0,.44,0),C,r=.004);n=96
    [bar7(m,'black',(x,f(x)-.05,0),(x,.10,0),.0020,DGR,3) for x in np.linspace(-w/2+.05,w/2-.05,n)]
    for j in range(1,12):T(m,'black',[(x,.10+(f(x)-.15)*(j/12),0) for x in np.linspace(-w/2,w/2,9)],.0020,3,DGR)
    P=np.array([(x,f(x)-.025,0) for x in np.linspace(-w/2,w/2,19)]);[beam(m,'canvas',tuple(a),tuple(b),.016,.055,WHT) for a,b in zip(P[:-1],P[1:])];return m
def pbpad(C=(.16,.42,.52),g=(.95,.95,.92)):   # one paddle, lying down
    m=M();Q=[];w,h=.100,.130
    for sx,sy in((1,1),(-1,1),(-1,-1),(1,-1)):
        k=[pi/2*i/5 for i in range(6)];c=(sx*(w-.045),sy*(h-.045));a0={(1,1):0,(-1,1):pi/2,(-1,-1):pi,(1,-1):3*pi/2}[sx,sy];Q+=[(c[0]+.045*np.cos(a0+t),c[1]+.045*np.sin(a0+t)) for t in k]
    slab(m,'gloss',[(x,-y) for x,y in Q],.004,.013,C,r=.003);slab(m,'gloss',[(x*.70,-y*.70) for x,y in Q],.0172,.0012,g,r=.0004);X(m,'gloss',.05,.012,.05,(0,.011,.145),C,r=.004);cZ(m,'leather',.0155,.125,0,.0155,.20,(.12,.12,.13),n=14);cZ(m,'gloss',.018,.012,0,.018,.268,C,n=14);return m
def pball(m,x,y,z,C=(.80,.88,.12),r=.037,lo=False):S(m,'plas',r,(x,y,z),C,n=9 if lo else 14);[cY(m,'matte',.0062,.0012,x,y+r-.0008,z,(.20,.24,.04),n=5 if lo else 8)];[m.merge((lambda o:(cY(o,'matte',.0060,.0012,0,r-.0009,0,(.20,.24,.04),n=5 if lo else 7),o)[1])(M()),(x,y,z),rx=rx,ry=ry) for rx,k in(((.95,4),) if lo else ((.95,5),(1.75,6))) for ry in np.arange(k)*2*pi/k]
def pbset():m=pbpad();o=pbpad((.86,.36,.22));m.merge(o,(.16,.012,.02),ry=.5,rz=.06);pball(m,-.15,.037,.10);pball(m,-.13,.037,-.05);return m
def pbrack():   # wall: six paddles on two rails and a basket of balls
    m=M();[X(m,'oak',1.30,.07,.022,(0,y,.011),(.80,.60,.40),r=.005) for y in(.24,-.02)];C=((.16,.42,.52),(.86,.36,.22),(.92,.72,.18),(.24,.50,.34),(.95,.95,.93),(.18,.20,.32))
    for i in range(6):x=-.54+.216*i;o=pbpad(C[i],(.95,.95,.92) if i!=4 else (.16,.42,.52));m.merge(o,(x,.17,.034),rx=pi/2);[cZ(m,'brass',.006,.05,x+s*.032,.24-.255 if 0 else .015,.045,n=8) for s in(-1,1)]
    X(m,'oak',1.30,.02,.16,(0,-.26,.08),(.80,.60,.40),r=.004);X(m,'oak',1.30,.07,.016,(0,-.215,.155),(.80,.60,.40),r=.004);[pball(m,-.56+.077*i,-.213,.075,lo=True) for i in range(15)];return m
def pbbuck():   # a wire basket on legs, full of balls
    m=M();[bar7(m,'enamel',(x*.15,.0,z*.15),(x*.15,.74,z*.15),.007,(.16,.42,.52),6) for x in(-1,1) for z in(-1,1)]
    for y in(.42,.50,.58,.66,.74):[bar7(m,'enamel',a,b,.0045,(.16,.42,.52),5) for a,b in(((-.15,y,-.15),(.15,y,-.15)),((-.15,y,.15),(.15,y,.15)),((-.15,y,-.15),(-.15,y,.15)),((.15,y,-.15),(.15,y,.15)))]
    [bar7(m,'enamel',(-.15,.42,z),(.15,.42,z),.0045,(.16,.42,.52),5) for z in np.linspace(-.12,.12,6)];T(m,'enamel',[(-.15,.74,0),(-.15,.98,0),(.15,.98,0),(.15,.74,0)],.007,10,(.16,.42,.52),k=5);cX(m,'leather',.013,.12,0,.955,0,(.12,.12,.13),n=10);g=rnd(7)
    for y in(.47,.70):[pball(m,-.105+.07*i+g.uniform(-.004,.004),y+g.uniform(-.01,.01),-.105+.07*j,((.80,.88,.12),(.95,.52,.14))[(i*3+j)%5==0],lo=True) for i in range(4) for j in range(4)]
    return m
def pbscr():   # numbers to flip on a stand
    m=M();[bar7(m,'enamel',(s*.30,.0,.22*q),(s*.26,1.32,0),.013,(.16,.18,.20),7) for s in(-1,1) for q in(-1,1)];X(m,'enamel',.70,.36,.03,(0,1.40,0),(.14,.34,.42),r=.008)
    from PIL import ImageFont
    for x,n in((-.20,'11'),(.20,'9')):X(m,'card',.24,.26,.008,(x,1.39,.020),_W,r=.004);[ring(m,'steel',.012,.002,(x+s*.07,1.525,.022),n=12,rx=0,q=4) for s in(-1,1)]
    def seg(ch,cx,cy_,h=.17,w=.075,t=.020):
        on={'1':'bc','9':'abcdfg'}[ch];P=dict(a=(0,h/2,w,t),g=(0,0,w,t),d=(0,-h/2,w,t),b=(w/2,h/4,t,h/2),c=(w/2,-h/4,t,h/2),f=(-w/2,h/4,t,h/2),e=(-w/2,-h/4,t,h/2))
        for k in on:a=P[k];X(m,'matte',a[2]+(t if k in 'agd' else 0),a[3]+(t if k not in 'agd' else 0),.003,(cx+a[0],cy_+a[1],.0258+(.0006 if k in 'agd' else 0)),(.12,.13,.14),r=.0)
    seg('1',-.265,1.385);seg('1',-.185,1.385);seg('9',.20,1.385);return m
add12('Spa','Water',[('wl_tub','Eight-sided warm tub with bubbles',_k+' hot tub whirlpool soak tile yard',sptub),('wl_cld','Cold plunge with stone steps',_k+' ice cold pool tile yard',spcold),('wl_brl','Wooden plunge tub with a ladder',_k+' cold barrel cedar yard deck',spbarl)])
add12('Spa','Bathroom',[('wl_ben','Sauna benches, two high',_k+' sauna wood seat hot',spsben),('wl_sto','Sauna stove with hot stones',_k+' sauna heater rocks',spsto),('wl_stm','Warm tiled bench',_k+' steam room seat mosaic',spstm),('wl_ice','Bowl of crushed ice',_k+' ice fountain cool',spice),('wl_fot','Bench with two foot baths',_k+' copper feet soak',spfoot),('wl_rai','Rain shower on a cedar back',_k+' shower big head',sprain),('wl_pul','Pull-the-rope bucket shower',_k+' cold bucket sauna shower yard',spfall)])
add12('Spa','Seating',[('wl_lng','Warm stone couch',_k+' heated tiled lounger chaise rest',splng,['#ffffff','=#d8c9a8','=#8fa79a','=#6f7f92','=#c9a18c','=#e9e6de'])])
add12('Spa','Beds',[('wl_mas','Massage table with drawers',_k+' massage bed treatment',spmass,['#ffffff','#e9dcc6','#cfe0dc','#d9cfe0','#f0cfc4','#b9c7b0'])])
add12('Spa','Storage',[('wl_crt','Cart with oils and warm stones',_k+' massage towels trolley',spcart,['#ffffff','#8a5a38','#4a3226'])])
add12('Spa','Garden',[('wl_bar','Barrel sauna',_k+' cedar outdoor yard hot',spbsau)])
add12('Spa','Heating and cooling',[('wl_mch','Steam maker and tub heater',_k+' mechanical plant room pump boiler',spmach)])
add12('Spa','Little things',[('wl_buc','Sauna pail and ladle',_k+' sauna bucket spoon water',spbuck)],'f')
add12('Spa','Wall art',[('wl_tim','Sand timer and thermometer',_k+' sauna clock hourglass',spsand)],'w')
add12('Club','Outdoor sports',[('pb_net','Pickleball net','club court game yard',pbnet),('pb_bsk','Basket of pickleballs','club court game yard practice balls holes',pbbuck),('pb_scr','Flip scoreboard','club court game pickleball tennis yard numbers',pbscr)])
add12('Club','Outdoor sports',[('pb_set','Two pickleball paddles and balls','club game sports',OO(pbset),None)],'f')
add12('Club','Outdoor sports',[('pb_rck','Rack of pickleball paddles','club game wall shelf balls',pbrack)],'w')
LAMP.update(wl_crt=(1,.15)) if 0 else None
KIT2+=KIT12[K91:]
