"""Furniture and things for a long patio house in Buenos Aires, lived in today: dark walnut and marble, bentwood and cast iron, green enamel, flower pots, a grape arbor, games for the patio. Our own designs; nothing is copied from a maker."""
_x0=open(__file__.replace('kit2.py','kit150.py')).read();exec(_x0[_x0.index('from math'):_x0.index('# ---- helpers')]);exec(_x0[_x0.index('def PI_'):_x0.index('def coil')]);MH=(.27,.105,.040);_x1=open(__file__.replace('kit2.py','kit151.py')).read();exec(_x1[_x1.index('def fr('):_x1.index('# ---- seats')]);_x2=open(__file__.replace('kit2.py','kit153.py')).read();_x2=_x2.replace('K153=len(KIT12)','');exec(_x2[_x2.index('RW='):_x2.index('\n# ---- seats')]);exec(_x2[_x2.index('def but_'):_x2.index('def arm(')]);K154=len(KIT12)
WN=(.155,.070,.034);WD=(.085,.038,.020);WL=(.26,.125,.060);MA=(.84,.81,.75);MV=(.62,.60,.57);IG=(.045,.115,.085);TC=(.56,.20,.09);OC=(.80,.50,.14)
def lv(m,P,D,N,L_,W_,C,mat='leafm',b=.12):   # many leaves at once: each from P along D, its face toward N, a little folded
    P,D,N=(np.array(q,float) for q in(P,D,N));n=len(P);C=np.array(C,float);C=np.tile(C,(n,1)) if C.ndim==1 else C;L_=np.broadcast_to(np.array(L_,float),(n,))[:,None];W_=np.broadcast_to(np.array(W_,float),(n,))[:,None]
    D/=np.linalg.norm(D,axis=1)[:,None];N=N-D*(N*D).sum(1)[:,None];N/=np.maximum(1e-6,np.linalg.norm(N,axis=1))[:,None];S_=np.cross(N,D);V=np.stack([P,P+D*L_*.35+S_*W_*.5+N*L_*b,P+D*L_*.35-S_*W_*.5+N*L_*b,P+D*L_*.35,P+D*L_*.72+S_*W_*.36+N*L_*b*.6,P+D*L_*.72-S_*W_*.36+N*L_*b*.6,P+D*L_*.75,P+D*L_-N*L_*b],1)
    f=np.array([(0,3,1),(0,2,3),(1,3,4),(3,6,4),(3,2,6),(2,5,6),(4,6,7),(6,5,7)]);F=(f[None]+np.arange(n)[:,None,None]*8).reshape(-1,3);V=V.reshape(-1,3);Nn=np.repeat(N*.55+np.array((0,.6,0)),8,0);Nn/=np.linalg.norm(Nn,axis=1)[:,None];Cc=np.repeat(C,8,0)
    a=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);s=(a*np.repeat(N,8,0)).sum(1)>0;F=np.where(s[:,None],F,F[:,::-1]);m.add(mat,V,F,V[:,:2],Cc,Nn);m.add(mat,V,F[:,::-1],V[:,:2],Cc*.86,Nn)
def oval(m,mat,a,b,c,r,C,n=40,ax='z'):T(m,mat,[(c[0]+a*cos(t),c[1]+b*sin(t),c[2]) if ax=='z' else (c[0]+a*cos(t),c[1],c[2]+b*sin(t)) for t in np.linspace(0,2*pi*.997,n)],r,8,C)
def mar(m,W,D,y,t=.026,C=MA):   # a marble slab with a soft edge and a few grey veins
    b_(m,'ceramic',W,t,D,0,y-t/2,0,C,.007);r=np.random.default_rng(int(W*100))
    for i in range(max(2,int(W*4))):
        x,z=(r.random()-.5)*W*.8,(r.random()-.5)*D*.7;a=r.random()*pi;q=[(x+(j-1.5)*W*.07*cos(a)+.012*r.random(),y-.0016,z+(j-1.5)*D*.10*sin(a)+.012*r.random()) for j in range(4)];T(m,'ceramic',q,.0022,4,MV)
def cab_(m,x0,y,z,s,w,h,C=WN,mat='oak'):   # a bowed leg with a scroll foot, leaning out to s (x) and w (z)
    T(m,mat,cr([(x0,y+h,z),(x0+s*.030,y+h*.72,z+w*.030),(x0+s*.012,y+h*.34,z+w*.012),(x0+s*.004,y+h*.12,z+w*.004),(x0+s*.040,y+.018,z+w*.040)]),.020,10,C);S(m,mat,.021,(x0+s*.040,y+.020,z+w*.040),C,.95,12)
# ---- seats
def cha(arm_=0):   # a bent-wood chair: one long hoop for the back legs and back, a smaller hoop inside, a round woven seat
    m=M();H=.455;R=.20;C=WN;ring(m,'oak',R,.017,(0,H-.012,0),C,44,0,10);L(m,'rattan',[(0,0),(R-.012,0),(R-.012,.006),(0,.006)],(0,H-.012,0),(.70,.50,.26),40);ring(m,'oak',R-.045,.008,(0,.27,0),C,36,0,8)
    z=-R+.01;P=cr([(-.215,0,z-.045),(-.185,.27,z-.005),(-.175,H,z),(-.195,.68,z-.045),(-.150,.875,z-.085),(0,.930,z-.095),(.150,.875,z-.085),(.195,.68,z-.045),(.175,H,z),(.185,.27,z-.005),(.215,0,z-.045)],6);T(m,'oak',P,.0155,10,C)
    T(m,'oak',cr([(-.095,H+.005,z+.012),(-.120,.64,z-.030),(-.085,.80,z-.070),(0,.840,z-.078),(.085,.80,z-.070),(.120,.64,z-.030),(.095,H+.005,z+.012)],6),.0105,9,C)
    for s in(-1,1):T(m,'oak',cr([(s*.155,0,.190),(s*.140,.24,.158),(s*.128,H-.02,.140)]),.0155,10,C);T(m,'oak',cr([(s*.165,.30,-.10),(s*.172,.40,-.02),(s*.150,H-.03,.085)]),.007,7,C) if not arm_ else T(m,'oak',cr([(s*.196,.69,z-.045),(s*.262,.68,-.05),(s*.262,.665,.10),(s*.215,.60,.155),(s*.185,H-.01,.100)],6),.0145,10,C)
    return m
def arm(W=.70,set_=0):   # a parlor armchair with an oval back in a carved frame; set_: a settee with three ovals
    m=M();D,H=.70,.43;C=(1,1,1);DK=(.70,.70,.70);W=1.72 if set_ else W;n=3 if set_ else 1
    for s in(-1,1):
        cab_(m,s*(W/2-.07),0,D/2-.08,s,1,.30);T(m,'oak',cr([(s*(W/2-.09),.31,-D/2+.09),(s*(W/2-.085),.15,-D/2+.06),(s*(W/2-.08),0,-D/2+.01)]),.021,10,WN)
        T(m,'oak',cr([(s*(W/2-.10),.70,-D/2+.10),(s*(W/2-.035),.685,-.10),(s*(W/2-.03),.655,.10),(s*(W/2-.05),.58,.165),(s*(W/2-.03),.46,.14),(s*(W/2-.06),.34,.17)],6),.019,10,WN);PI_(m,'velvet',.075,.055,.22,(s*(W/2-.038),.705,-.02),C,.025,5,.008)
    if set_:[cab_(m,x,0,D/2-.07,0,1,.30) for x in(-.30,.30)]
    b_(m,'oak',W-.07,.085,.030,0,.315,D/2-.055,WN,.010);[b_(m,'oak',.030,.085,D-.16,s*(W/2-.055),.315,0,WN,.008) for s in(-1,1)];b_(m,'oak',W-.14,.085,.030,0,.315,-D/2+.09,WN,.008);crest(m,.34,-.055,0,.275,D/2-.050,WN,'oak',.016) if 0 else None
    for i in range(7):S(m,'oak',.017 if i==3 else .011,((i-3)*.036,.316+(.006 if i==3 else 0),D/2-.034),WL,1,9)
    PI_(m,'velvet',W-.10,.15,D-.13,(0,.415,.005),C,.055,6,.03)
    o=M();w=(W-.20)/n
    for i in range(n):
        x=-(W-.20)/2+w*(i+.5);a,b=(w*.43,.245) if set_ else (.215,.255);b+=.03*(i==1 and set_);S(o,'velvet',.060,(x,b+.035,0),C,b/.060*.96,22,a/.060*.96);oval(o,'oak',a+.008,b+.008,(x,b+.035,.006),.022,WN,44);oval(o,'oak',a-.012,b-.012,(x,b+.035,.026),.006,WL,40)
        for j in range(5):S(o,'oak',(.018,.015,.011)[abs(j-2)],(x+(j-2)*.032,2*b+.070-.012*abs(j-2),.010),WL,1,10)
        for s in(-1,1):T(o,'oak',cr([(x+s*.02,2*b+.055,.012),(x+s*.08,2*b+.065,.012),(x+s*.13,2*b+.030,.012),(x+s*.11,2*b+.008,.014)]),.009,8,WN)
        for s in(-1,1):rod(o,'oak',(x+s*a*.62,-.10,.0),(x+s*a*.80,b*.52,.0),.015,WN,8)
        if i==1 or not set_:but_(o,'velvet',.20,.24,.060,DK,3,3,b-.09) if 0 else None
    m.merge(o,(0,.47,-D/2+.11),0,1,-.15);return m
def pch():   # a patio chair of iron: a round seat of pierced sheet, a back like an open fan
    m=M();C=(1,1,1);H=.45;R=.205;ring(m,'gloss',R,.011,(0,H,0),C,40,0,8);L(m,'gloss',[(0,-.003),(R,-.003),(R,.004),(0,.004)],(0,H,0),C,40);[ring(m,'gloss',r,.0035,(0,H+.005,0),C,36,0,5) for r in(.06,.115,.165)]
    for k in range(4):a=pi/4+pi/2*k;c,s=cos(a),sin(a);T(m,'gloss',cr([(R*c,H-.01,R*s),(R*.80*c,.28,R*.80*s),(R*.92*c,.10,R*.92*s),(R*1.22*c,.012,R*1.22*s),(R*1.30*c,.030,R*1.30*s)]),.010,8,C)
    ring(m,'gloss',R*.80,.006,(0,.27,0),C,36,0,6);P=[(R*.98*cos(a),H+.40*sin((a-pi)*.999)*1. if 0 else 0,0) for a in(0,)] if 0 else None
    Q=lambda t,y:(.235*sin(t),y,-.06-.155*cos(t));T(m,'gloss',cr([(-.190,H,-.070),Q(-1.30,H+.24),Q(-.85,H+.40),Q(0,H+.47),Q(.85,H+.40),Q(1.30,H+.24),(.190,H,-.070)],6),.011,9,C)
    for t,h in((-.95,.375),(-.48,.435),(0,.458),(.48,.435),(.95,.375)):T(m,'gloss',cr([Q(t*.35,H+.02),Q(t*.55,H+h*.35),Q(t*.95,H+h*.72),Q(t*1.,H+h)]),.0055,7,C)
    for s in(-1,1):ring(m,'gloss',.030,.005,(s*.055,H+.14,-.207),C,18,pi/2,6)
    return m
def pbn():   # a patio bench: wooden slats between two curled iron ends
    m=M();W=1.45;C=(1,1,1);P=[(.25,.435),(.175,.445),(.10,.440),(.025,.432),(-.05,.428),(-.125,.445),(-.175,.53),(-.200,.62),(-.222,.71),(-.245,.80)]
    for i,(z,y) in enumerate(P):a=P[max(i-1,0)];b=P[min(i+1,len(P)-1)];o=M();b_(o,'oak',W,.022,.058,0,0,0,WL,.006);m.merge(o,(0,y,z),0,1,atan2(b[1]-a[1],-(b[0]-a[0])))
    for s in(-1,1):
        x=s*(W/2-.09);T(m,'gloss',[(x,y-.020,z-.006) for z,y in P],.014,8,C);T(m,'gloss',cr([(x,.425,.24),(x,.26,.17),(x,.12,.20),(x,.012,.27),(x,.035,.305)]),.015,8,C);T(m,'gloss',cr([(x,.43,-.14),(x,.26,-.13),(x,.12,-.20),(x,.012,-.31),(x,.035,-.345)]),.015,8,C)
        T(m,'gloss',cr([(x,.72,-.235),(x,.70,-.05),(x,.66,.16),(x,.60,.235),(x,.535,.215),(x,.545,.165),(x,.585,.175)],6),.014,8,C);T(m,'gloss',cr([(x,.25,.168),(x,.33,.09),(x,.27,.01),(x,.21,.05),(x,.25,.085)]),.009,7,C);T(m,'gloss',cr([(x,.25,-.13),(x,.33,-.06),(x,.27,.0),(x,.20,-.04),(x,.24,-.075)]),.009,7,C);ring(m,'gloss',.055,.009,(x,.545,.02),C,22,0,7) if 0 else T(m,'gloss',cr([(x,.445,.02),(x,.53,.07),(x,.61,.02),(x,.56,-.04),(x,.52,.005)]),.009,7,C)
    return m
def stl():   # a low wooden stool with a seat of laced hide
    m=M();H=.42;C=WL
    for a in range(4):t=pi/4+pi/2*a;leg_(m,.165*cos(t)*1.2,.165*sin(t)*1.2,0,H-.02,.021,C)
    for q in(0,1):
        for s in(-1,1):rod(m,'oak',(-.14,.20+.05*q,s*.14) if q==0 else (s*.14,.25,-.14),(.14,.20,s*.14) if q==0 else (s*.14,.25,.14),.010,C,8)
    ring(m,'oak',.19,.016,(0,H-.01,0),C,36,0,9);L(m,'leather',[(0,H-.010),(.10,H-.006),(.19,H+.008),(.205,H-.006),(.200,H-.045)][::-1],(0,0,0),(.42,.22,.10),40);[rod(m,'leather',(.200*cos(a),H-.040,.200*sin(a)),(.185*cos(a+.16),H-.085,.185*sin(a+.16)),.004,(.62,.42,.22),6) for a in np.linspace(0,2*pi,25)[:-1]];return m
# ---- tables and cupboards
def tab(W=2.1,D=1.0,H=.755):   # a dining table on two turned pairs joined by a long carved bar
    m=M();top(m,W,D,H,WN,.036);b_(m,'oak',W-.26,.085,.026,0,H-.078,D/2-.10,WN,.004);b_(m,'oak',W-.26,.085,.026,0,H-.078,-D/2+.10,WN,.004);[b_(m,'oak',.026,.085,D-.20,s*(W/2-.12),H-.078,0,WN,.004) for s in(-1,1)]
    for s in(-1,1):
        x=s*(W/2-.42)
        for z in(-1,1):leg_(m,x,z*.20,.11,H-.04,.050,WN);T(m,'oak',cr([(x,.14,z*.16),(x,.125,z*.28),(x,.045,z*.38),(x,.022,z*.42)]),.030,10,WN);S(m,'oak',.028,(x,.028,z*.43),WN,.9,12)
        b_(m,'oak',.085,.075,.62,x,.130,0,WN,.020);b_(m,'oak',.07,.05,.70,x,H-.060,0,WN,.008)
    b_(m,'oak',W-.84,.070,.060,0,.150,0,WN,.018);L(m,'oak',[(0,0),(.05,0),(.065,.03),(.03,.07),(.045,.11),(.02,.16),(0,.18)],(0,.18,0),WL,20);return m
def cen():   # a center table: an oval marble top on a carved foot with four scrolls
    m=M();H=.74;A_,B_=.50,.36
    for y,t,k,mat,C in((H-.024,.024,1,'ceramic',MA),(H-.075,.051,.94,'oak',WN)):o=M();L(o,mat,[(0,0),(1-.01,0),(1,.2*t),(1,.8*t),(1-.01,t),(0,t)] if 0 else [(0,0),(.49,0),(.5,.006),(.5,t-.006),(.49,t),(0,t)],(0,0,0),C,52);q=M();[q.add(mm,np.array(P)*[A_*2*k,1,B_*2*k],F,U,C_,N) for mm in o.p for P,F,U,C_,N in o.p[mm]];m.merge(q,(0,y,0))
    for i in range(3):T(m,'ceramic',[(-.3+.2*i,H+.0004,-.15+.05*i),(-.22+.2*i,H+.0004,-.02),(-.20+.2*i,H+.0004,.16-.05*i)],.0018,4,MV)
    L(m,'oak',[(0,0),(.055,0),(.085,.05),(.045,.14),(.060,.20),(.040,.32),(.075,.42),(.10,.47),(0,.47)],(0,.195,0),WN,28)
    for k in range(4):a=pi/4+pi/2*k;c,s=cos(a)*1.15,sin(a)*.9;T(m,'oak',cr([(.04*c,.34,.04*s),(.16*c,.35,.16*s),(.24*c,.20,.24*s),(.23*c,.08,.23*s),(.31*c,.030,.31*s),(.345*c,.055,.345*s)],6),.024,10,WN);T(m,'oak',cr([(.05*c,.56,.05*s),(.13*c,.52,.13*s),(.18*c,.60,.18*s),(.26*c,.655,.26*s)]),.014,8,WN)
    return m
def ptb():   # a round patio table: a marble top on one cast iron foot with three curled toes
    m=M();H=.73;L(m,'ceramic',[(0,0),(.325,0),(.33,.006),(.33,.020),(.325,.026),(0,.026)],(0,H-.026,0),MA,52);ring(m,'brass',.331,.006,(0,H-.013,0),BZ,52,0,6);C=(1,1,1)
    L(m,'gloss',[(0,0),(.050,0),(.055,.03),(.030,.07),(.024,.30),(.034,.33),(.022,.36),(.020,.50),(.045,.54),(.12,.565),(.12,.575),(0,.575)],(0,.128,0),C,22)
    for k in range(3):a=pi/2+2*pi*k/3;c,s=cos(a),sin(a);T(m,'gloss',cr([(.02*c,.17,.02*s),(.10*c,.185,.10*s),(.19*c,.10,.19*s),(.25*c,.020,.25*s),(.285*c,.035,.285*s)],6),.017,9,C);T(m,'gloss',cr([(.05*c,.155,.05*s),(.11*c,.10,.11*s),(.15*c,.12,.15*s),(.13*c,.145,.13*s)]),.008,7,C)
    return m
def dsk(o=0):   # a writing desk: a leather top, a drawer in the middle and two stacks beside it, a low rail of little balusters
    m=M();W,D,H=1.32,.66,.765;top(m,W,D,H,WN,.032);f_(m,'leather',W-.16,.003,D-.16,0,H+.0015,.01,(.10,.20,.14));zf=D/2-.030;w=.36
    for s in(-1,1):
        x=s*(W/2-.03-w/2);b_(m,'oak',w,H-.14,D-.06,x,.10+(H-.14)/2-.01,-.01,WN,.005);b_(m,'oak',w+.02,.030,D-.03,x,.10,0,WN,.006);[L(m,'oak',[(0,0),(.022,0),(.036,.03),(.020,.07),(.034,.09),(0,.09)],(x+e*(w/2-.03),0,z*(D/2-.07)),WN,16) for e in(-1,1) for z in(-1,1)]
        for j,(y,h) in enumerate(((.215,.17),(.400,.17),(.580,.155))):drw(m,w-.05,h,x,y,zf-.016,.24 if o and s>0 and j==2 else 0,WL,.40)
    drw(m,W-.06-2*w-.05,.105,0,H-.100,zf-.010,0,WL,.40);b_(m,'oak',W-.06-2*w,.13,.02,0,H-.098,-D/2+.05,WN,.003)
    zb=-D/2+.045;b_(m,'oak',W-.06,.016,.034,0,H+.095,zb,WN,.006);[L(m,'brass',[(0,0),(.010,0),(.006,.02),(.011,.045),(.005,.075),(.009,.088),(0,.088)],(x,H,zb),BZ,10) for x in np.linspace(-W/2+.05,W/2-.05,23)];return m
def nst(o=0):   # a bedside cupboard with a marble top: a drawer over a door with an oval panel
    m=M();W,D,H=.44,.38,.72;y0=.10;mar(m,W+.02,D+.02,H);zf=D/2-.024;b_(m,'oak',W,.022,D,0,H-.037,0,WN,.006)
    for s in(-1,1):b_(m,'oak',.030,H-.05-y0,D-.04,s*(W/2-.028),y0+(H-.05-y0)/2,0,WN,.004);[cab_(m,s*(W/2-.045),0,z*(D/2-.05),s*.6,z*.6,y0+.015) for z in(-1,1)]
    b_(m,'oak',W-.06,H-.05-y0,.012,0,y0+(H-.05-y0)/2,-D/2+.018,WD,0);b_(m,'oak',W-.06,.022,D-.05,0,y0+.010,0,WN,.003);b_(m,'oak',W-.07,.016,D-.05,0,H-.195,0,WN,.002);drw(m,W-.10,.115,0,H-.120,zf,.15 if o else 0,WL,.28)
    q=M();dor_(q,0,0,0,W-.092,H-.235-y0,1,0,WN);oval(q,'oak',.105,.145,((W-.092)/2,(H-.235-y0)/2,.014),.009,WL,36);m.merge(q,(-W/2+.046,y0+.024,zf),-1.75 if o else 0)
    if o:b_(m,'paper',.17,.030,.23,-.03,y0+.037,0,TC,.003);b_(m,'paper',.16,.026,.22,-.025,y0+.066,.005,BU,.003)
    return m
def arcb(m,w,h0,h1,y,z,C,t=.03,n=26,mat='oak',e=1.9):   # an upright board with a bowed top edge, and a round moulding along it
    f=lambda x:h0+(h1-h0)*max(0,cos(x/w*pi))**.8;[b_(m,mat,w/n+.0005,f(-w/2+w*(i+.5)/n),t,-w/2+w*(i+.5)/n,y+f(-w/2+w*(i+.5)/n)/2,z,C,0) for i in range(n)];T(m,mat,[(x,y+f(x),z) for x in np.linspace(-w/2,w/2,31)],t*.72,9,C);return f
def bed(W=1.55,L_=2.02):   # a walnut bed with a bowed, carved headboard and a low foot, a white crocheted cover
    m=M();H=.40;X=W/2+.05;Z=L_/2+.05
    for z,h0,h1,q in((-Z,.72,1.02,1),(Z,.34,.50,0)):
        for s in(-1,1):leg_(m,s*X,z,0,(1.10 if q else .72),.040,WN);S(m,'oak',.040,(s*X,(1.125 if q else .745),z),WL,1.1,14)
        f=arcb(m,2*X-.05,h0,h1,.22,z,WN,.032);s_=1 if q else -1
        if q:
            for s in(-1,1):S(m,'oak',.014,(s*W*.26,.22+h0*.62,z+.014),WL,h0*.24/.014,20,W*.16/.014);oval(m,'oak',W*.17,h0*.25,(s*W*.26,.22+h0*.62,z+.018),.010,WN,40)
            for j in range(9):S(m,'oak',(.030,.024,.019,.014,.010)[abs(j-4)],((j-4)*.046,.22+h1-.045-.008*abs(j-4)**1.3,z+.020),WL,1,10)
            for s in(-1,1):T(m,'oak',cr([(s*.05,.22+h1-.10,z+.018),(s*.17,.22+h1-.085,z+.018),(s*.27,.22+h1-.135,z+.018),(s*.23,.22+h1-.185,z+.018),(s*.18,.22+h1-.150,z+.018)],6),.011,8,WL)
        else:S(m,'oak',.014,(0,.22+h0*.62,z+.014),WL,h0*.22/.014,20,W*.30/.014);oval(m,'oak',W*.31,h0*.24,(0,.22+h0*.62,z+.018),.010,WL,44)
    for s in(-1,1):b_(m,'oak',.032,.14,2*Z-.04,s*X,H-.07,0,WN,.005)
    b_(m,'oak',2*X-.03,.02,L_,0,H-.05,0,WD,.002);PI_(m,'cotton',W,.20,L_-.02,(0,H+.060,0),WH,.06,6,.015);PI_(m,'velvet',W+.055,.065,L_*.66,(0,H+.155,L_*.16),(1,1,1),.026,6,.008)
    for i in range(round(W/.16)):
        for j in range(4):x=-W/2+W*(i+.5)/round(W/.16);ring(m,'cotton',.040,.004,(x,H+.191,L_*(-.06+.14*j)),WH,16,0,5)
    for s in((-1,1) if W>1.3 else (0,)):o=M();PI_(o,'cotton',.66 if W>1.3 else .60,.42,.15,(0,0,0),WH,.07,6,.04);m.merge(o,(s*.385,H+.255,-L_/2+.18),0,1,-1.02)
    return m
def war(o=0):   # a wardrobe: two doors with tall oval mirrors, a deep drawer below, a bowed cornice with a shell
    m=M();W,D,H=1.44,.60,2.10;y0=.42;zf=D/2-.022
    for s in(-1,1):b_(m,'oak',.030,H-.14,D-.04,s*(W/2-.032),.08+(H-.14)/2,-.01,WN,.004);[L(m,'oak',[(0,0),(.040,0),(.056,.035),(.03,.075),(.05,.095),(0,.095)],(s*(W/2-.07),0,z*(D/2-.07)),WN,18) for z in(-1,1)];b_(m,'oak',.060,H-.14,.050,s*(W/2-.032),.08+(H-.14)/2,zf-.014,WN,.016);T(m,'oak',[(s*(W/2-.032),.50,zf+.014),(s*(W/2-.032),H-.24,zf+.014)],.010,8,WL)
    b_(m,'oak',W-.06,H-.14,.014,0,.08+(H-.14)/2,-D/2+.022,WD,0);b_(m,'oak',W-.04,.035,D-.03,0,.100,0,WN,.004);b_(m,'oak',W-.06,.026,D-.05,0,y0-.018,-.005,WN,.004);drw(m,W-.135,.255,0,.255,zf,.26 if o else 0,WL,.44)
    b_(m,'oak',W+.05,.030,D+.05,0,H-.065,0,WN,.010);b_(m,'oak',W+.10,.040,D+.08,0,H-.030,0,WN,.016);arcb(m,W+.02,.045,.26,H-.012,D/2-.02,WN,.030);[S(m,'oak',(.050,.036,.027,.019)[abs(j)],(j*.066,H+.115-.010*abs(j),D/2+.004),WL,.85,12) for j in range(-3,4)]
    w=(W-.126)/2;h=H-.10-y0-.01
    for s in(-1,1):q=M();dor_(q,0,0,0,w-.002,h-.008,-s,0,WN);S(q,'mirror',.005,(-s*w/2,h*.55,.009),(.95,.95,.95),h*.36/.005,30,w*.31/.005) if 0 else L(q,'mirror',[(.0,0)],(0,0,0)) if 0 else None;e=M();L(e,'mirror',[(.5,0),(0,.002)],(0,0,0),(.95,.95,.95),44);g=M();[g.add(mm,np.array(P)*[w*.62,1,h*.70],F,U,C_,N) for mm in e.p for P,F,U,C_,N in e.p[mm]];q.merge(g,(-s*w/2,h*.55,.012),0,1,pi/2);oval(q,'oak',w*.315,h*.355,(-s*w/2,h*.55,.014),.013,WL,48);m.merge(q,(s*(W/2-.063),y0+.004,zf+.004),s*1.8 if o else 0)
    if o:
        b_(m,'oak',W-.09,.016,D-.08,0,1.76,-.02,IN,0);rod(m,'brass',(-W/2+.05,1.68,-.02),(W/2-.05,1.68,-.02),.011,BZ,10)
        for i,c in enumerate((WH,BU,TC,CM,(.20,.20,.22),WH,OC,IG,CM)):x=-.44+.11*i;PI_(m,'wool' if i%2 else 'cotton',.032,1.02 if i%2 else .78,.40,(x,1.62-(.51 if i%2 else .39),-.02),c,.014,3,.004);T(m,'black',[(x,1.62,-.02),(x,1.665,-.02),(x,1.70,-.02)],.003,6,FE)
        for x in(-.3,.3):[PI_(m,'wool',.44,.075,.36,(x,1.81+.072*i,-.02),c,.030,4,.010) for i,c in enumerate((WH,(CM,BU)[x>0]))]
    return m
def dre(o=0):   # a chest of three bowed drawers with a marble top and a round mirror in a carved ring
    m=M();W,D,H=1.14,.50,.84;y0=.09;zf=D/2-.024;mar(m,W+.03,D+.03,H,.028);b_(m,'oak',W,.022,D,0,H-.039,0,WN,.006)
    for s in(-1,1):b_(m,'oak',.034,H-.05-y0,D-.04,s*(W/2-.030),y0+(H-.05-y0)/2,0,WN,.004);b_(m,'oak',.050,H-.05-y0,.044,s*(W/2-.030),y0+(H-.05-y0)/2,zf-.012,WN,.016);[L(m,'oak',[(0,0),(.034,0),(.050,.03),(.028,.07),(.045,.09),(0,.095)],(s*(W/2-.06),0,z*(D/2-.06)),WN,18) for z in(-1,1)]
    b_(m,'oak',W-.06,H-.05-y0,.014,0,y0+(H-.05-y0)/2,-D/2+.020,WD,0);b_(m,'oak',W-.06,.024,D-.04,0,y0+.012,0,WN,.003)
    for j,y in enumerate((.220,.440,.660)):drw(m,W-.116,.195,0,y,zf,.24 if o and j==2 else 0,WL,.40);oval(m,'oak',.17,.065,(0,y,zf+.016),.007,WN,36) if not(o and j==2) else None
    if o:PI_(m,'cotton',.40,.05,.15,(-.14,.715,D/2+.09),WH,.02,4,.006);PI_(m,'wool',.28,.05,.15,(.27,.715,D/2+.09),TC,.02,4,.006)
    z=-D/2+.055;b_(m,'oak',.60,.045,.10,0,H+.022,z,WN,.014)
    for s in(-1,1):T(m,'oak',cr([(s*.25,H+.03,z),(s*.36,H+.12,z),(s*.40,H+.32,z),(s*.365,H+.40,z),(s*.335,H+.36,z)],6),.019,9,WN)
    q=M();ring(q,'oak',.335,.030,(0,0,0),WN,56,pi/2,10);ring(q,'oak',.300,.008,(0,0,.022),WL,52,pi/2,7);e=M();L(e,'mirror',[(.305,0),(0,.002)],(0,0,0),(.95,.95,.95),52);q.merge(e,(0,0,.004),0,1,pi/2);e=M();L(e,'oak',[(.315,0),(0,.004)][::-1] if 0 else [(.315,0),(0,.004)],(0,0,0),WD,44);q.merge(e,(0,0,-.008),0,1,-pi/2)
    for j in range(7):S(q,'oak',(.030,.024,.018,.013)[abs(j-3)],((j-3)*.046,.372-.010*abs(j-3)**1.5,.006),WL,1,10)
    m.merge(q,(0,H+.42,z),0,1,-.06);return m
def sid(o=0):   # a dining room sideboard: a marble top, two carved doors and two drawers; above it two glass doors with the good cups
    m=M();W,D,H=1.56,.54,.94;y0=.10;mar(m,W+.03,D+.03,H,.030);zf=D/2-.024;b_(m,'oak',W,.022,D,0,H-.041,0,WN,.006)
    for s in(-1,1):b_(m,'oak',.030,H-.05-y0,D-.04,s*(W/2-.030),y0+(H-.05-y0)/2,0,WN,.004);b_(m,'oak',.054,H-.05-y0,.046,s*(W/2-.030),y0+(H-.05-y0)/2,zf-.012,WN,.016);[L(m,'oak',[(0,0),(.040,0),(.056,.035),(.032,.078),(.050,.10),(0,.105)],(s*(W/2-.07),0,z*(D/2-.07)),WN,18) for z in(-1,1)]
    b_(m,'oak',W-.06,H-.05-y0,.014,0,y0+(H-.05-y0)/2,-D/2+.020,WD,0);b_(m,'oak',W-.05,.030,D-.04,0,y0+.015,0,WN,.004);b_(m,'oak',W-.10,.022,.034,0,H-.225,zf-.014,WN,.003);f_(m,'oak',W-.09,.012,D-.07,0,H-.232,0,IN);w=(W-.116)/2
    for s in(-1,1):drw(m,w-.030,.135,s*(w/2+.008),H-.133,zf,.22 if o and s<0 else 0,WL,.34);q=M();dor_(q,0,0,0,w-.004,H-.242-y0-.036,-s,0,WN);S(q,'oak',.016,(-s*w/2,(H-.278-y0)/2,.012),WL,.14/.016,20,w*.28/.016);oval(q,'oak',w*.30,.155,(-s*w/2,(H-.278-y0)/2,.016),.010,WN,40);m.merge(q,(s*(W/2-.058),y0+.034,zf),s*1.8 if o else 0)
    d=.30;zb=-D/2+d/2+.01;h=.98;W2=W-.10;y1=H+.10
    for s in(-1,1):b_(m,'oak',.028,h,d,s*(W2/2-.02),y1+h/2,zb,WN,.005);S(m,'oak',.05,(s*(W2/2-.07),H+.05,zb+.05),WN,1,14);S(m,'oak',.05,(s*(W2/2-.07),H+.05,zb-.09),WN,1,12)
    b_(m,'oak',W2-.04,h,.012,0,y1+h/2,zb-d/2+.01,WD,0);b_(m,'oak',W2+.02,.032,d+.03,0,y1+.005,zb,WN,.008);b_(m,'oak',W2+.08,.040,d+.06,0,y1+h+.01,zb+.01,WN,.014);arcb(m,W2+.02,.035,.17,y1+h+.025,zb+d/2-.02,WN,.028,24);[S(m,'oak',(.034,.026,.019,.013)[abs(j)],(j*.050,y1+h+.11-.008*abs(j),zb+d/2+.002),WL,.9,11) for j in range(-3,4)]
    for y in(y1+.33,y1+.64):b_(m,'oak',W2-.06,.016,d-.05,0,y,zb-.01,WN,.003)
    w=(W2-.052)/2
    for s in(-1,1):q=M();dor_(q,0,0,0,w-.002,h-.05,-s,0,WN,'oak','g');T(q,'oak',cr([(-s*.05,h*.62,.006),(-s*w*.30,h*.84,.006),(-s*w/2,h*.89,.006),(-s*w*.70,h*.84,.006),(-s*(w-.05),h*.62,.006)],6),.008,7,WL);m.merge(q,(s*(W2/2-.024),y1+.026,zb+d/2-.014),s*1.9 if o else 0)
    for i in range(5):x=-.56+.28*i;L(m,'ceramic',[(0,0),(.05,0),(.085,.010),(.083,.014),(0,.006)],(x,y1+.022,zb),WH,26);L(m,'ceramic',[(0,0),(.022,0),(.040,.030),(.046,.058),(.043,.058),(.018,.006),(0,.006)],(x,y1+.030,zb),(WH,BU,WH,TC,WH)[i],24)
    for i in range(7):x=-.57+.19*i;L(m,'clear',[(0,0),(.030,0),(.005,.008),(.005,.070),(.034,.105),(.036,.155),(.033,.155)],(x,y1+.34,zb+(i%2)*.04-.02),(.95,.97,.97),20)
    for i in range(4):o_=M();L(o_,'ceramic',[(0,0),(.07,0),(.125,.016),(.122,.022),(.065,.008),(0,.008)],(0,0,0),(WH,CM)[i%2],34);ring(o_,'ceramic',.110,.0022,(0,.014,0),(BU,TC)[i%2],34,0,5);m.merge(o_,(-.52+.345*i,y1+.775,zb-.07),0,1,1.38)
    return m
def coa():   # a coat and umbrella stand of cast iron with a small marble shelf and a mirror
    m=M();C=(1,1,1);W=.62;b_(m,'gloss',W,.03,.30,0,.045,.15-.15,C,.008);[S(m,'gloss',.024,(s*.27,.022,z),C,1,10) for s in(-1,1) for z in(-.11,.11)]
    for s in(-1,1):T(m,'gloss',cr([(s*.26,.05,-.10),(s*.24,.50,-.11),(s*.27,1.0,-.11),(s*.25,1.55,-.11),(s*.12,1.92,-.11),(s*.0,1.99,-.11)],6),.014,9,C);T(m,'gloss',cr([(s*.27,1.0,-.11),(s*.16,1.06,-.11),(s*.14,.96,-.11),(s*.20,.95,-.11)]),.009,7,C);T(m,'gloss',cr([(s*.25,.50,-.11),(s*.12,.60,-.11),(s*.03,.48,-.11),(s*.08,.42,-.11),(s*.12,.46,-.11)]),.010,7,C)
    b_(m,'ceramic',W-.06,.022,.22,0,.79,-.01,MA,.006);b_(m,'gloss',W-.08,.05,.012,0,.755,.090,C,.004);rod(m,'gloss',(-.25,.60,.10),(.25,.60,.10),.010,C,8);[rod(m,'gloss',(s*.25,.60,.10),(s*.245,.60,-.11),.010,C,8) for s in(-1,1)];[rod(m,'gloss',(s*.25,.06,.11),(s*.25,.78,.095),.010,C,8) for s in(-1,1)]
    q=M();oval(q,'gloss',.155,.225,(0,0,0),.014,C,44);e=M();L(e,'mirror',[(.5,0),(0,.002)],(0,0,0),(.95,.95,.95),44);g=M();[g.add(mm,np.array(P)*[.305,1,.445],F,U,C_,N) for mm in e.p for P,F,U,C_,N in e.p[mm]];q.merge(g,(0,0,.004),0,1,pi/2);b_(q,'gloss',.10,.40,.006,0,0,-.006,C,0);m.merge(q,(0,1.42,-.095));[rod(m,'gloss',(s*.155,1.42,-.10),(s*.255,1.42,-.11),.009,C,8) for s in(-1,1)]
    for x,y in((-.25,1.56),(.25,1.56),(-.17,1.82),(.17,1.82),(0,1.86)):T(m,'gloss',cr([(x,y,-.105),(x,y-.02,-.03),(x,y+.02,.02),(x,y+.06,.015)]),.008,7,C);S(m,'gloss',.014,(x,y+.065,.015),C,1,9)
    for x,c in((-.10,(.05,.05,.06)),(.06,(.30,.06,.06))):L(m,'cotton',[(0,0),(.010,0),(.030,.20),(.032,.55),(.012,.60),(0,.60)],(x,.065,.02),c,14);T(m,'oak',cr([(x,.66,.02),(x,.80,.03),(x,.86,.06),(x,.82,.09)]),.008,8,WL)
    return m
# ---- kitchen
def kitu(k,o=0):   # kitchen units: framed doors painted, a white marble top; k=1 a deep sink with two taps
    m=M();W,H,D=.90,.90,.60;PW=(1,1,1);zf=D/2-.030;w=(W-.106)/2
    for s in(-1,1):b_(m,'gloss',.050,H-.045,D-.02,s*(W/2-.025),(H-.045)/2,-.01,PW,.004)
    b_(m,'gloss',W-.09,.10,D-.06,0,.05,-.02,PW,0);b_(m,'gloss',W-.09,H-.05,.012,0,(H-.05)/2,-D/2+.008,PW,0);b_(m,'gloss',W-.09,.03,.03,0,H-.050,zf-.010,PW,.002)
    if k==0:mar(m,W,D+.02,H,.034);b_(m,'gloss',.03,.13,.03,0,H-.13,zf-.010,PW,.002);b_(m,'gloss',W-.09,.022,.03,0,H-.208,zf-.010,PW,.002);[drw(m,w-.018,.128,s*(w/2+.006),H-.133,zf,.20 if o and s<0 else 0,PW,.34,'gloss') for s in(-1,1)]
    else:
        a,b=.29,.19;zb=.03;_sb(m,'enamel',a,b,zb,H,.23,(.95,.95,.93));b_(m,'gloss',W-.09,.13,.016,0,H-.135,zf-.006,PW,.003)
        for x0,x1,z0,z1 in((-W/2,-a,-D/2,D/2+.01),(a,W/2,-D/2,D/2+.01),(-a,a,-D/2,zb-b),(-a,a,zb+b,D/2+.01)):b_(m,'ceramic',x1-x0,.034,z1-z0,(x0+x1)/2,H-.017,(z0+z1)/2,MA,0)
        z=-D/2+.055;[(b_(m,'ceramic',.145,.145,.010,-.375+.15*i,H+.075,-D/2+.006,(.90,.91,.88),.003),b_(m,'ceramic',.075,.075,.0115,-.375+.15*i,H+.075,-D/2+.0062,(.18,.34,.52),.002)) for i in range(6)]
        for s in(-1,1):cy(m,'brass',.018,.045,(s*.10,H-.002,z),BZ,n=16);[rod(m,'brass',(s*.10-.032*cos(q),H+.052,z-.032*sin(q)),(s*.10+.032*cos(q),H+.052,z+.032*sin(q)),.006,BZ,8) for q in(.3,.3+pi/2)];S(m,'ceramic',.011,(s*.10,H+.058,z),WH,.6,10)
        rod(m,'brass',(-.10,H+.012,z),(.10,H+.012,z),.010,BZ,10);T(m,'brass',cr([(0,H+.012,z),(0,H+.16,z),(0,H+.235,z+.05),(0,H+.225,z+.13),(0,H+.185,z+.155)],6),.0115,10,BZ)
    y0,hh=.108,H-.222-.104
    for s in(-1,1):dor_(m,s*(W/2-.053),y0,zf,w-.002,hh,-s,s*1.8 if o else 0,PW,'gloss')
    if o:
        if k==0:[L(m,'steel',[(0,0),(.11,0),(.115,.01),(.115,.11),(.110,.11),(.108,.008),(0,.008)],(x,y0-.003,-.02),(.8,.8,.8),32) for x in(-.20,.20)];[L(m,'ceramic',[(0,0),(.07,0),(.13,.022),(.126,.026),(.06,.008),(0,.008)],(0,y0-.003+.016*i,.10),(WH,BU)[i%2],30) for i in range(0)]
        else:T(m,'steel',[(0,H-.28,.03),(0,.45,.03),(0,.38,-.04),(0,.45,-.12),(0,.45,-D/2+.02)],.022,10,(.75,.75,.75));cy(m,'steel',.10,.24,(-.27,y0-.003,0),(.35,.45,.5),n=24)
    return m
def rng():   # a cast iron cooking range: a firebox behind a barred door, an oven, rings in the top, a brass rail, its pipe bending into the wall
    m=M();W,D,H=1.04,.64,.86;C=(1,1,1);zf=D/2-.03;f_(m,'enamel',W-.06,H-.16,D-.10,0,.13+(H-.16)/2-.02,-.01,C);b_(m,'black',W,.040,D,0,H-.020,0,FE,.008);b_(m,'black',W-.02,.030,D-.05,0,.115,0,FE,.006)
    for s in(-1,1):
        for z in(-1,1):cab_(m,s*(W/2-.08),0,z*(D/2-.09),s*.6,z*.6,.12,FE,'black')
    for x,z,r in((-.28,.06,.115),(.05,.06,.115),(.34,.06,.085)):[ring(m,'black',r*k,.0035,(x,H+.001,z),(.16,.16,.16),36,0,5) for k in(1,.66,.33)]
    rod(m,'brass',(-W/2+.03,H-.06,D/2+.035),(W/2-.03,H-.06,D/2+.035),.010,BZ,10);[(rod(m,'brass',(x,H-.06,D/2-.02),(x,H-.06,D/2+.035),.007,BZ,8),S(m,'brass',.016,(x,H-.06,D/2+.035),BZ,1,10)) for x in(-.44,0,.44)]
    b_(m,'black',.30,.30,.014,-.32,.60,zf+.002,FE,.006);f_(m,'glow',.22,.15,.006,-.32,.63,zf+.006,(1,.42,.10));[b_(m,'black',.012,.17,.014,-.32+(i-3)*.034,.63,zf+.014,FE,.002) for i in range(7)];b_(m,'black',.30,.16,.016,-.32,.34,zf+.002,FE,.006);S(m,'brass',.014,(-.32,.36,zf+.022),BZ,1,10);S(m,'brass',.012,(-.20,.515,zf+.016),BZ,1,9)
    b_(m,'black',.54,.46,.016,.16,.50,zf+.002,FE,.008);b_(m,'enamel',.46,.38,.014,.16,.50,zf+.010,C,.010);oval(m,'brass',.13,.09,(.16,.50,zf+.020),.005,BZ,36);b_(m,'brass',.11,.014,.014,.16,.695,zf+.030,BZ,.005);[S(m,'brass',.012,(-.085,y,zf+.014),BZ,1,8) for y in(.36,.64)]
    b_(m,'black',W,.10,.030,0,H+.05,-D/2+.02,FE,.006);z=-D/2+.16;cy(m,'black',.085,.03,(.34,H,z),FE,n=26);T(m,'black',[(.34,H+.02,z),(.34,H+.80,z),(.34,H+.90,z-.03),(.34,H+.95,z-.09),(.34,H+.95,-D/2+.012)],.062,18,FE);[ring(m,'brass',.064,.006,(.34,y,z),BZ,28,0,6) for y in(H+.06,H+.55)];o=M();L(o,'black',[(0,0),(.10,0),(.095,.012),(0,.014)],(0,0,0),FE,28);m.merge(o,(.34,H+.95,-D/2+.002),0,1,pi/2)
    return m
def gri():   # a brick grill for the patio: a slanted grate over the embers, meat and sausages on it, wood stored below
    m=M();W,D,H=1.30,.72,.92;r=np.random.default_rng(3);BK=(.44,.15,.08)
    def wall_(x0,x1,z0,z1,y0,y1):
        al=x1-x0>z1-z0;L_=max(x1-x0,z1-z0);n=round(L_/.235);f_(m,'matte',x1-x0-.012,y1-y0-.004,z1-z0-.012,(x0+x1)/2,(y0+y1)/2,(z0+z1)/2,(.62,.58,.52))
        for j in range(round((y1-y0)/.072)):
            for i in range(-1,n+1):
                a=max(0,(i+.5*(j%2))*L_/n+.005);b=min(L_,(i+1+.5*(j%2))*L_/n-.005)
                if b-a<.03:continue
                c=tuple(np.array(BK)*(.8+.45*r.random()));u=(a+b)/2;f_(m,'matte',*((b-a,.062,z1-z0) if al else (x1-x0,.062,b-a)),(x0+u) if al else (x0+x1)/2,y0+.036+.072*j,(z0+z1)/2 if al else z0+u,c)
    for s in(-1,1):wall_(*((-W/2,-W/2+.14) if s<0 else (W/2-.14,W/2)),-D/2+.14,D/2,0,1.15)
    wall_(-W/2,W/2,-D/2,-D/2+.14,0,1.60);b_(m,'matte',W-.26,.09,D-.12,0,.72,.04,(.52,.48,.42),.008);b_(m,'matte',W+.04,.05,.20,0,1.625,-D/2+.07,(.58,.54,.48),.010);[b_(m,'matte',.18,.05,D-.10,s*(W/2-.07),1.175,.06,(.58,.54,.48),.010) for s in(-1,1)]
    for i in range(46):x=(r.random()-.5)*(W-.42);z=-.10+.34*r.random();b_(m,'glow' if i%3==0 else 'matte',.05+.03*r.random(),.035,.05,x,.785+.012*r.random(),z,(1,.30,.05) if i%3==0 else (.10,.09,.085) if i%3==1 else (.45,.43,.41),.008)
    Y=lambda z:.945+(.26-z)*.20
    for s in(-1,1):rod(m,'steel',(s*(W/2-.17),Y(.30),.30),(s*(W/2-.17),Y(-.18),-.18),.010,(.4,.4,.4),8)
    for i in range(30):x=-(W/2-.19)+(W-.38)*i/29;rod(m,'steel',(x,Y(.30),.30),(x,Y(-.18),-.18),.005,(.42,.42,.42),6)
    for z in(.30,-.18):rod(m,'steel',(-(W/2-.17),Y(z),z),(W/2-.17,Y(z),z),.008,(.4,.4,.4),8)
    for x,z,w,d in((-.30,.05,.30,.20),(.02,.14,.24,.14)):o=M();PI_(o,'matte',w,.045,d,(0,.03,0),(.30,.115,.050),.02,5,.006);[b_(o,'matte',.008,.004,d*.8,-w/2+w*(j+.5)/6,.053,0,(.10,.04,.02),.001) for j in range(6)];m.merge(o,(x,Y(z),z),0,1,.197)
    for i in range(5):o=M();T(o,'matte',cr([(0,0,-.07),(.012,.006,-.035),(.014,.007,.035),(0,0,.07)]),.017,9,(.52,.17,.07));m.merge(o,(.24+.055*i,Y(.06)+.020,.06),.15*(i%2),1,.197)
    for i,c in enumerate(((.62,.06,.03),(.24,.38,.08),(.75,.45,.06))):o=M();S(o,'matte',.042,(0,0,0),c,.62,14);m.merge(o,(-.28+.11*i,Y(-.12)+.030,-.12),0,1,.2)
    for j in range(3):
        for i in range(8-j):o=M();L(o,'bark' if 0 else 'matte',[(0,0),(.055,0),(.055,.46),(0,.46)],(0,0,0),(.24,.15,.09),12);L(o,'matte',[(0,.4605),(.050,.4605),(0,.461)][1:0:-1] if 0 else [(.050,.4605),(0,.4612)],(0,0,0),(.66,.46,.26),12);m.merge(o,(-.39+.111*i+.055*j,.058+.097*j,-.13),0,1,pi/2)
    return m
# ---- food, drink
def emp():   # a board of eight baked filled pastries with a twisted edge
    m=M();L(m,'oak',[(0,0),(.205,0),(.21,.006),(.21,.016),(.205,.022),(0,.022)],(0,0,0),WL,44)
    for k in range(8):
        a=2*pi*k/7 if k<7 else 0;R=.135 if k<7 else 0;o=M();S(o,'matte',.050,(0,.004,-.004),(.80,.52,.20),.58,16,1.28);[S(o,'matte',.0125,(.066*cos(t),.008,.052*sin(t)-.004),(.88,.64,.30) if i%2 else (.70,.40,.13),.75,8) for i,t in enumerate(np.linspace(.05,pi-.05,11))];m.merge(o,(R*cos(a),.028+(.040 if k==7 else 0),R*sin(a)),-a+pi/2)
    L(m,'ceramic',[(0,0),(.030,0),(.040,.032),(.037,.033),(.028,.005),(0,.005)],(.0,0,.27),WH,24);L(m,'matte',[(0,.025),(.034,.025),(0,.0255)][::-1] if 0 else [(.034,.025),(0,.0258)],(.0,0,.27),(.16,.30,.05),20);return m
def alf():   # caramel sandwich cookies dusted with sugar and rolled in coconut, stacked on a footed plate
    m=M();L(m,'ceramic',[(0,0),(.060,0),(.050,.012),(.018,.03),(.016,.07),(.05,.085),(.150,.092),(.155,.104),(.150,.104),(.05,.096),(0,.096)],(0,0,0),WH,44)
    P=[(.098*cos(2*pi*k/6),0,.098*sin(2*pi*k/6)) for k in range(6)]+[(0,0,0)]+[(.055*cos(2*pi*k/3+.5),1,.055*sin(2*pi*k/3+.5)) for k in range(3)]+[(0,2,0)]
    for i,(x,j,z) in enumerate(P):y=.099+.033*j;D_=(.13,.050,.022) if i%3==2 else (.86,.72,.48);[L(m,'matte',[(0,0),(.040,0),(.043,.003),(.043,.009),(.040,.012),(0,.012)],(x,y+q,z),D_,26) for q in(0,.020)];L(m,'matte',[(.041,0),(.042,.004),(.041,.008)],(x,y+.012,z),(.42,.18,.05) if i%3==2 else (.90,.84,.74),26);L(m,'matte',[(.036,0),(0,.0012)],(x,y+.0322,z),(.95,.94,.91),20) if i%3!=2 else None
    return m
def med():   # a basket of small glazed crescents
    m=M();r=np.random.default_rng(2);L(m,'rattan',[(0,0),(.11,0),(.165,.055),(.160,.058),(.105,.008),(0,.008)],(0,0,0),(.60,.40,.20),36);ring(m,'rattan',.163,.009,(0,.057,0),(.66,.46,.24),44,0,7);L(m,'cotton',[(.150,.050),(.095,.014),(0,.012)],(0,0,0),WH,30)
    for k in range(9):
        a=2*pi*k/6;R=.085 if k<6 else .035;o=M()
        for i,t in enumerate(np.linspace(-1,1,9)):S(o,'matte',.026*(1-.62*abs(t)**1.6),(.055*sin(t*1.45),0,.055*cos(t*1.45)-.035),(.74,.38,.10) if i%2 else (.62,.27,.06),.86,10)
        m.merge(o,(R*cos(a),.040+(.040 if k>5 else 0),R*sin(a)),a*1.7+k,1,.15*(k%3-1),.1)
    return m
def mat_():   # a gourd cup with a metal straw, a tin of leaves and a small kettle on a tray
    m=M();b_(m,'oak',.42,.014,.26,0,.007,0,WL,.006);[b_(m,'oak',.42,.024,.012,0,.018,s*.126,WN,.004) for s in(-1,1)]
    L(m,'gloss',[(0,0),(.028,.002),(.050,.022),(.056,.050),(.046,.078),(.036,.092),(.033,.092),(.030,.080),(0,.078)],(-.12,.014,.04),(.20,.075,.030),30);ring(m,'steel',.0355,.004,(-.12,.106,.04),(.85,.85,.85),30,0,6);L(m,'matte',[(.031,.096),(0,.102)],(-.12,0,.04),(.24,.32,.08),20);T(m,'steel',cr([(-.125,.085,.045),(-.100,.15,.055),(-.075,.205,.070),(-.060,.222,.085)]),.0042,8,(.85,.85,.85));L(m,'brass',[(0,0),(.006,0),(.006,.016),(0,.016)],(-.088,.170,.061),BZ,10);ring(m,'steel',.052,.006,(-.12,.018,.04),(.5,.5,.5),30,0,6)
    K_=(.11,.014,-.02);L(m,'steel',[(0,0),(.070,0),(.078,.012),(.072,.075),(.045,.105),(.040,.112),(0,.118)],K_,(.82,.82,.82),36);S(m,'black',.011,(.11,.140,-.02),FE,1,10);T(m,'steel',cr([(.175,.055,-.02),(.215,.085,-.02),(.228,.125,-.02),(.245,.135,-.02)]),.009,9,(.82,.82,.82));T(m,'black',cr([(.050,.10,-.02),(.045,.175,-.02),(.11,.205,-.02),(.172,.175,-.02),(.168,.10,-.02)],6),.006,8,FE)
    cy(m,'enamel',.036,.085,(-.02,.014,-.07),(.12,.24,.16),n=28);cy(m,'enamel',.038,.016,(-.02,.099,-.07),(.12,.24,.16),n=28);S(m,'brass',.007,(-.02,.120,-.07),BZ,1,8);return m
def sif():   # a wooden crate with six soda bottles in pale blue and green glass, each with a metal spout
    m=M();W,D=.40,.28;C=(.52,.34,.18)
    for s in(-1,1):[b_(m,'oak',W,.050,.014,0,.045+.075*j,s*D/2,C,.003) for j in range(3)];[b_(m,'oak',.014,.050,D,s*W/2,.045+.075*j,0,C,.003) for j in range(3)];[b_(m,'oak',.024,.24,.024,s*(W/2-.02),.12,z*(D/2-.02),C,.002) for z in(-1,1)]
    b_(m,'oak',W,.012,D,0,.014,0,C,.002);b_(m,'oak',.010,.10,D-.02,-.066,.09,0,C,0);b_(m,'oak',.010,.10,D-.02,.066,.09,0,C,0);b_(m,'oak',W-.02,.10,.010,0,.09,0,C,0)
    for i in range(3):
        for j in range(2):x,z=-.132+.132*i,-.067+.134*j;c=((.55,.78,.82),(.62,.80,.66))[(i+j)%2];L(m,'clear',[(0,0),(.046,0),(.050,.010),(.050,.175),(.040,.215),(.019,.245),(.019,.268)],(x,.021,z),c,26);cy(m,'steel',.022,.046,(x,.285,z),(.80,.80,.78),n=18);T(m,'steel',cr([(x,.318,z),(x+.022,.326,z+.02),(x+.030,.300,z+.032)]),.0075,8,(.80,.80,.78));b_(m,'steel',.016,.010,.070,x-.005,.340,z-.028,(.80,.80,.78),.003);S(m,'steel',.017,(x,.331,z),(.80,.80,.78),.9,12)
    return m
# ---- games, music, learning
def tru():   # a hand of truco: four rows of cards in the Spanish suits, a pile of beans to count with. our own card pictures
    m=M();r=np.random.default_rng(5);CD=(.95,.93,.86)
    def card(x,y,z,a,k):
        o=M();b_(o,'paper',.061,.0011,.095,0,0,0,CD,.0005);
        if k is None:b_(o,'paper',.053,.0013,.087,0,.0001,0,(.10,.24,.34),.0005);[b_(o,'paper',.008,.0015,.008,-.018+.012*i,.0002,-.030+.012*j,(.80,.72,.50),0) for i in range(4) for j in range(6)]
        else:
            su,n=k;P={1:[(0,0)],2:[(0,-.022),(0,.022)],3:[(0,-.028),(0,0),(0,.028)],4:[(-.014,-.022),(.014,-.022),(-.014,.022),(.014,.022)],6:[(-.014,-.028),(.014,-.028),(-.014,0),(.014,0),(-.014,.028),(.014,.028)]}[n];k_=1.9 if n==1 else 1
            for q,w in P:
                if su==0:L(o,'paper',[(.0085*k_,0),(0,.0004)],(q,.0006,w),(.82,.55,.08),18);L(o,'paper',[(.0045*k_,0),(0,.0004)],(q,.0009,w),(.62,.10,.05),14)
                elif su==1:b_(o,'paper',.013*k_,.0016,.008*k_,q,.0001,w-.003*k_,(.68,.10,.05),.0003);b_(o,'paper',.004*k_,.0016,.008*k_,q,.0001,w+.003*k_,(.68,.10,.05),0);b_(o,'paper',.011*k_,.0016,.003*k_,q,.0001,w+.008*k_,(.68,.10,.05),0)
                elif su==2:b_(o,'paper',.007*k_,.0016,.018*k_,q,.0001,w,(.12,.36,.14),.0003);b_(o,'paper',.011*k_,.0016,.006*k_,q,.0001,w-.006*k_,(.12,.36,.14),.0003)
                else:b_(o,'paper',.003*k_,.0016,.018*k_,q,.0001,w-.001*k_,(.10,.24,.46),0);b_(o,'paper',.011*k_,.0016,.003*k_,q,.0001,w+.005*k_,(.72,.50,.10),0)
        m.merge(o,(x,y,z),a)
    for i in range(12):card(-.005+.002*r.random(),.0007+.0012*i,-.01+.002*r.random(),.05*(r.random()-.5),None)
    card(.075,.0007,.0,.08,(0,1));card(.11,.0019,.045,-.35,(2,3))
    for i,k in enumerate(((0,6),(1,4),(3,1))):card(-.07+.07*i,.0007+.0004*i,.20,-.05+.06*i,k)
    for i in range(3):card(-.07+.07*i,.0007+.0004*i,-.20,.06-.05*i,None)
    for i in range(22):a=6.28*r.random();q=.035*sqrt(r.random());S(m,'gloss',.0062,(-.17+q*cos(a),.005+.006*(i>14),.02+q*sin(a)),(.42,.13,.06) if i%3 else (.80,.70,.52),.72,8,1.35)
    return m
def sap():   # the toad game: a small cabinet on legs with holes in its top, a brass toad with an open mouth in the middle, and eight brass discs
    m=M();W,D,H=.56,.60,.72;C=WL;b_(m,'oak',W,.026,D,0,H-.013,0,C,.006)
    for s in(-1,1):b_(m,'oak',.022,.34,D-.02,s*(W/2-.016),H-.196,0,C,.004);[leg_(m,s*(W/2-.04),z*(D/2-.045),0,H-.35,.026,C) for z in(-1,1)]
    b_(m,'oak',W-.03,.34,.020,0,H-.196,-D/2+.016,C,.003);b_(m,'oak',W-.03,.016,D-.02,0,H-.36,0,C,.002);b_(m,'oak',W-.03,.06,.020,0,H-.056,D/2-.016,C,.003)
    for i in range(3):b_(m,'oak',.010,.10,.20,(i-1)*.13,H-.305,D/2-.11,C,.002)
    HO=[(-.17,-.16),(0,-.18),(.17,-.16),(-.19,.02),(.19,.02),(-.17,.19),(0,.20),(.17,.19)]
    for x,z in HO:L(m,'matte',[(.041,0),(0,.0006)],(x,H+.0006,z),(.02,.015,.01),26);ring(m,'brass',.043,.006,(x,H+.003,z),BZ,30,0,7)
    G_=(.50,.40,.16);S(m,'brass',.060,(0,H+.045,-.02),G_,.78,18,1.05);S(m,'brass',.046,(0,H+.078,.035),G_,.70,16,1.15);L(m,'matte',[(.030,0),(0,.002)],(0,H+.106,.040),(.03,.02,.01),22) if 0 else None;q=M();L(q,'matte',[(.5,0),(0,.02)],(0,0,0),(.03,.02,.012),22);g=M();[g.add(mm,np.array(P)*[.066,1,.046],F,U,C_,N) for mm in q.p for P,F,U,C_,N in q.p[mm]];m.merge(g,(0,H+.092,.072),0,1,1.0);q=M();oval(q,'brass',.036,.026,(0,0,0),.006,G_,26,'y');m.merge(q,(0,H+.093,.073),0,1,1.0)
    for s in(-1,1):S(m,'brass',.015,(s*.034,H+.118,.022),G_,1,10);S(m,'black',.006,(s*.038,H+.122,.033),FE,1,7);T(m,'brass',cr([(s*.045,H+.045,-.05),(s*.095,H+.050,-.045),(s*.085,H+.012,-.01),(s*.115,H+.008,.015)]),.014,8,G_);T(m,'brass',cr([(s*.040,H+.045,.03),(s*.068,H+.030,.055),(s*.066,H+.008,.080)]),.010,8,G_)
    for i,(x,z) in enumerate(((-.09,.10),(.10,.10),(-.03,.27),(.23,.27),(.235,.265))):cy(m,'brass',.022,.006,(x,H+(.0065 if i==4 else 0),z),BZ,n=22)
    return m
def boc():   # eight wooden bowls and one small white ball in an open crate
    m=M();W,D=.50,.30;C=(.44,.27,.14);b_(m,'oak',W,.014,D,0,.012,0,C,.003)
    for s in(-1,1):[b_(m,'oak',W,.055,.014,0,.045+.070*j,s*D/2,C,.003) for j in range(2)];[b_(m,'oak',.014,.055,D,s*W/2,.045+.070*j,0,C,.003) for j in range(2)];T(m,'matte',cr([(s*(W/2+.008),.115,-.06),(s*(W/2+.03),.085,0),(s*(W/2+.008),.115,.06)]),.008,8,(.70,.58,.38))
    for i in range(8):x,z=-.18+.12*(i%4),-.065+.13*(i//4);c=(TC,IG,OC,BU)[i%4] if 0 else ((.42,.07,.04) if i%2 else (.06,.20,.13));S(m,'gloss',.056,(x,.076,z),c,1,22);[ring(m,'gloss',.0563,.0016,(x,.076,z),(.80,.70,.50),30,q,5) for q in(.5,.5+pi/2)]
    S(m,'gloss',.024,(0,.150,0),WH,1,14);return m
def ban():   # a button squeeze box with square wooden ends and long folded bellows, on a cloth
    m=M();W,S_=.46,.235;C=WN;f_(m,'velvet',.30,.004,.36,0,.002,.0,(.30,.05,.05))
    for s in(-1,1):b_(m,'oak',.085,S_,S_,s*(W/2-.0425),S_/2+.004,0,C,.006);b_(m,'oak',.010,S_-.04,S_-.04,s*(W/2+.002),S_/2+.004,0,WL,.004);[b_(m,'brass',.090,.016,.016,s*(W/2-.0425),S_/2+.004+a*(S_/2-.006),b*(S_/2-.006),BZ,.002) for a in(-1,1) for b in(-1,1)];[S(m,'ceramic',.0065,(s*(W/2+.010),.060+.026*j+.006*(i%2),-.075+.030*i),WH if (i+j)%4 else (.05,.05,.05),1,8) for i in range(6) for j in range(5)];T(m,'leather',cr([(s*(W/2+.004),.04,.095),(s*(W/2+.040),S_/2,.100),(s*(W/2+.004),S_-.03,.095)]),.010,7,(.06,.04,.03))
    n=17;a=-(W/2-.085);b=W/2-.085
    for i in range(n):x=a+(b-a)*(i+.5)/n;k=S_-.020;b_(m,'leather',(b-a)/n*.72,k,k,x,S_/2+.004,0,(.05,.04,.04) if i%2 else (.34,.06,.05),.003)
    for i in(5,11):x=a+(b-a)*(i+.5)/n;b_(m,'oak',.012,S_,S_,x,S_/2+.004,0,C,.003)
    return m
def sw_(o,x,y,r,k,t0,t1,C,w=.008,z=.006,n=20):   # one painted curl: a spiral from radius r inward
    P=[(x+k*r*(1-.78*q)*cos(t0+(t1-t0)*q),z,-(y+r*(1-.78*q)*sin(t0+(t1-t0)*q))) for q in np.linspace(0,1,n)];T(o,'gloss',P,w,7,C);e=P[-1];S(o,'gloss',w*1.9,e,C,.55,9);T(o,'gloss',[(p[0],p[1]+w*.72,p[2]) for p in P[1:-2]],w*.30,5,(.95,.92,.82));return P
def orn(o,W,H,z=.006,k=1.):   # a painted ornament of curls, leaves and one big flower, the same on both sides; lies flat, turned up later
    TE,GR,YE,RD_,SK=(.05,.34,.38),(.10,.38,.14),(.90,.56,.08),(.66,.06,.05),(.35,.60,.80)
    for s in(-1,1):
        a=sw_(o,s*W*.21,-H*.02,H*.30*k,s,pi*.95,-pi*1.35,YE,.010*k,z);b=sw_(o,s*W*.36,H*.10,H*.20*k,s,pi*1.15,pi*3.3,TE,.008*k,z);c=sw_(o,s*W*.33,-H*.27,H*.13*k,s,pi*.6,-pi*1.5,RD_,.007*k,z);sw_(o,s*W*.10,H*.33,H*.10*k,s,0,pi*2.2,GR,.006*k,z)
        for P_,c_ in((a,GR),(b,YE)):
            Q=np.array(P_);d=np.gradient(Q,axis=0);n_=np.cross(d,(0,1,0));idx=range(1,11,2);lv(o,[Q[i]+(0,z*.4,0) for i in idx],[n_[i]/np.linalg.norm(n_[i])*s*1.0+d[i]/np.linalg.norm(d[i])*.9 for i in idx],[(0,1,0)]*5,[.050*k*(1-.05*i) for i in idx],.022*k,c_,'gloss',.05)
        for i in range(6):S(o,'gloss',.0055*k*(1-.08*i),(s*(W*.085+.017*k*i),z,H*.40-.003*i*i*k),(.92,.90,.84),.6,8)
    for r_,n_,c_,y_ in((.068,8,RD_,.002),(.050,8,(.86,.24,.16),.008),(.030,6,YE,.014)):
        for i in range(n_):a=2*pi*(i+.5*(r_<.06))/n_;S(o,'gloss',r_*.42*k,(r_*.72*k*cos(a),z+y_,r_*.72*k*sin(a)),c_,.34,12)
    S(o,'gloss',.015*k,(0,z+.020,0),(.95,.85,.45),.6,12)
def fil(W=1.10,H=.50):   # a sign board painted with curls and a flower, its corners cut round. origin: wall, middle
    m=M();o=M();C=(1,1,1);b_(o,'gloss',W,.018,H,0,.009,0,C,.008)
    for s in(-1,1):b_(o,'gloss',W-.06,.006,.010,0,.019,s*(H/2-.030),(.86,.60,.14),.002);b_(o,'gloss',.010,.006,H-.06,s*(W/2-.030),.019,0,(.86,.60,.14),.002)
    orn(o,W-.08,H-.06,.022,1.5);m.merge(o,(0,0,0),0,1,pi/2);return m
def crt():   # a toy milk cart with two big wheels, painted sides and four small churns, its shafts resting on a stand
    m=M();C=(1,1,1);W,D=.24,.36;y=.17;b_(m,'oak',W,.016,D,0,y,0,WL,.004)
    for s in(-1,1):
        o=M();b_(o,'gloss',D,.012,.13,0,0,0,C,.006);q=M();orn(q,D*.95,.115,.006,.34);o.merge(q,(0,0,0));m.merge(o,(s*(W/2+.002),y+.070,0),s*pi/2,1,0) if 0 else None;q2=M();q2.merge(o,(0,0,0),0,1,pi/2);m.merge(q2,(s*(W/2-.002),y+.072,0),s*pi/2)
        w=M();ring(w,'gloss',.125,.0085,(0,0,0),(.66,.06,.05),40,pi/2,8);ring(w,'black',.134,.004,(0,0,0),FE,40,pi/2,6);[rod(w,'gloss',(.02*cos(a),.02*sin(a),0),(.122*cos(a),.122*sin(a),0),.005,(.90,.56,.08),7) for a in np.linspace(0,2*pi,11)[:-1]];S(w,'brass',.022,(0,0,.006),BZ,.9,12);m.merge(w,(s*(W/2+.030),.138,-.02),s*pi/2)
        T(m,'gloss',cr([(s*.085,y-.005,D/2-.04),(s*.085,y+.010,D/2+.10),(s*.065,y+.030,D/2+.26)]),.008,8,(.66,.06,.05))
    rod(m,'steel',(-W/2-.03,.138,-.02),(W/2+.03,.138,-.02),.006,(.5,.5,.5),8);b_(m,'gloss',W,.11,.012,0,y+.060,-D/2+.006,C,.004);rod(m,'gloss',(0,y+.016,D/2+.08),(0,.004,D/2+.11),.007,(.66,.06,.05),8);rod(m,'gloss',(-.082,y+.012,D/2+.10),(.082,y+.012,D/2+.10),.007,(.66,.06,.05),8)
    for x in(-.055,.055):
        for z in(-.085,.035):L(m,'steel',[(0,0),(.042,0),(.044,.006),(.044,.080),(.026,.102),(.026,.112),(.032,.116),(.030,.124),(0,.128)],(x,y+.008,z),(.84,.84,.82),24)
    return m
# ---- patio and garden
def alj():   # the mouth of an old rain cistern: a marble ring on a step, an iron arch with curls, a pulley, a rope and a bucket, a wooden lid
    m=M();L(m,'matte',[(0,0),(.66,0),(.66,.10),(.63,.12),(0,.12)],(0,0,0),(.62,.58,.52),8);L(m,'ceramic',[(.36,.0),(.50,0),(.50,.06),(.44,.10),(.42,.54),(.48,.60),(.51,.64),(.51,.70),(.36,.70)],(0,.12,0),MA,44);L(m,'oak',[(0,0),(.385,0),(.385,.03),(0,.03)],(0,.815,0),WL,40);[b_(m,'oak',.70,.022,.06,0,.855,z,WN,.004) for z in(-.16,.16)];T(m,'black',cr([(-.07,.866,0),(-.06,.90,0),(.06,.90,0),(.07,.866,0)]),.008,8,FE)
    for k in range(8):a=pi/8+pi/4*k;o=M();oval(o,'ceramic',.075,.13,(0,0,0),.010,MA,28);S(o,'ceramic',.022,(0,0,0),MA,1,10);m.merge(o,(.425*sin(a),.44,.425*cos(a)),a)
    C=(1,1,1)
    for s in(-1,1):rod(m,'gloss',(s*.455,.80,0),(s*.455,1.72,0),.017,C,10);S(m,'gloss',.030,(s*.455,.84,0),C,1,12);T(m,'gloss',cr([(s*.455,1.45,0),(s*.34,1.50,0),(s*.28,1.62,0),(s*.34,1.68,0),(s*.375,1.62,0)],6),.010,8,C)
    T(m,'gloss',[(.455*cos(t),1.72+.34*sin(t),0) for t in np.linspace(0,pi,23)],.017,10,C);[T(m,'gloss',cr([(s*.06,2.06,0),(s*.17,2.18,0),(s*.28,2.10,0),(s*.23,2.03,0),(s*.19,2.08,0)],6),.010,8,C) for s in(-1,1)];L(m,'gloss',[(0,0),(.022,0),(.014,.04),(.026,.08),(.010,.13),(0,.17)],(0,2.06,0),C,14)
    w=M();ring(w,'black',.070,.012,(0,0,0),FE,30,pi/2,8);[rod(w,'black',(0,0,0),(.066*cos(a),.066*sin(a),0),.005,FE,6) for a in np.linspace(0,2*pi,6)[:-1]];m.merge(w,(0,1.90,0));rod(m,'black',(0,1.90,0),(0,2.05,0),.008,FE,8);R_=(.62,.50,.32);rod(m,'matte',(.072,1.90,0),(.072,1.30,0),.007,R_,7);rod(m,'matte',(-.072,1.90,0),(-.30,.90,.20),.007,R_,7);T(m,'matte',[(-.072+.144*(1-cos(t))/2,1.90+.078*sin(t),0) for t in np.linspace(.05,pi-.05,9)],.007,7,R_)
    L(m,'steel',[(0,0),(.085,0),(.115,.20),(.120,.205),(.110,.205),(.080,.008),(0,.008)],(.072,.985,0),(.66,.68,.68),30);T(m,'steel',cr([(-.040,1.185,0),(-.01,1.28,0),(.072,1.315,0),(.154,1.28,0),(.184,1.185,0)]),.005,7,(.5,.5,.5));return m
GL=((.10,.26,.07),(.14,.34,.09),(.08,.21,.06),(.19,.40,.11))
def bushl(m,c,R,n,L_,W_,r,cols=GL,up=.35):   # leaves over a rounded clump
    a=2*pi*r.random(n);u=r.random(n)*1.15-.15;s=np.sqrt(np.maximum(0,1-np.minimum(1,u)**2));d=np.stack([s*np.cos(a),np.clip(u,-.1,1),s*np.sin(a)],1);k=(.62+.38*r.random(n))[:,None];P=np.array(c)+d*np.array(R)*k;t=r.normal(size=(n,3))*.55;lv(m,P,d*.5+t,d+np.array((0,up,0)),L_*(.75+.5*r.random(n)),W_*(.8+.4*r.random(n)),[cols[i] for i in r.integers(0,len(cols),n)])
def geo_(m,x,y,z,k,r,c,C=TC):   # a pot with a flowering geranium
    L(m,'matte',[(0,0),(.055,0),(.082,.125),(.092,.125),(.094,.155),(.084,.157),(.076,.135),(0,.130)],(x,y,z),C,26) if k==1 else L(m,'matte',[(0,0),(.055*k,0),(.082*k,.125*k),(.092*k,.125*k),(.094*k,.155*k),(.084*k,.157*k),(.076*k,.135*k),(0,.130*k)],(x,y,z),C,26);bushl(m,(x,y+.20*k,z),(.135*k,.11*k,.135*k),58,.072*k,.070*k,r)
    for i in range(6):
        a=2*pi*i/6+r.random();R=.10*k*(.4+.7*r.random());h=(.33+.06*r.random())*k;p=(x+R*cos(a),y+h,z+R*sin(a));rod(m,'leafm',(x+R*.4*cos(a),y+.20*k,z+R*.4*sin(a)),p,.0028*k,GL[1],5);[S(m,'petal',.0135*k,(p[0]+.021*k*cos(q)*cos(e),p[1]+.019*k*sin(e),p[2]+.021*k*sin(q)*cos(e)),tuple(np.array(c)*(.85+.3*r.random())),.8,5) for q,e in((0,0),(1.25,.1),(2.5,0),(3.75,.1),(5,0),(.9,.9),(3.6,.9))]
def ger():   # an iron stand in three steps with six pots of geraniums
    m=M();r=np.random.default_rng(4);C=(1,1,1);W=.96
    for j,(y,z) in enumerate(((.16,.24),(.44,0),(.72,-.24))):
        for s in(-1,1):rod(m,'gloss',(-W/2,y,z+s*.10),(W/2,y,z+s*.10),.008,C,8);rod(m,'gloss',(s*W/2,y,z-.10),(s*W/2,y,z+.10),.008,C,8);rod(m,'gloss',(s*W/2,0,z+.10),(s*W/2,y,z+.10),.009,C,8)
        [rod(m,'gloss',(-W/2,y,z+q),(W/2,y,z+q),.0045,C,6) for q in(-.05,0,.05)];[ring(m,'gloss',.042,.005,(-W/2+W*(i+.5)/9,y-.052,z+.10),C,18,pi/2,6) for i in range(9)]
        for i in range(2 if j!=1 else 3):x=(-.24+.48*i) if j!=1 else -.33+.33*i;geo_(m,x,y+.006,z,.95,r,((.78,.05,.05),(.90,.32,.42),(.95,.90,.88),(.80,.08,.05),(.88,.24,.34),(.95,.45,.25),(.72,.04,.06))[(i+j*2+(j>1))%7])
    for s in(-1,1):rod(m,'gloss',(s*W/2,0,-.34),(s*W/2,.72,-.34),.009,C,8);T(m,'gloss',cr([(s*W/2,.72,-.34),(s*W/2,.84,-.36),(s*W/2,.86,-.30),(s*W/2,.81,-.29)]),.007,7,C)
    return m
def gep():geo2=M();geo_(geo2,0,0,0,1.5,np.random.default_rng(8),(.80,.06,.05));return geo2   # one big pot of red geraniums
def jaz():   # jasmine climbing a wall on wires. origin: wall, middle
    m=M();r=np.random.default_rng(6);W,H=1.5,2.3
    for i in range(5):rod(m,'steel',(-W/2+.05,-H/2+.35+.42*i,.03),(W/2-.05,-H/2+.35+.42*i,.03),.003,(.5,.5,.5),5)
    for k in range(5):x=-.10+.05*k;T(m,'oak',cr([(x,-H/2,.05),(x+(k-2)*.10,-H/2+.5,.045),(x+(k-2)*.20,-.1,.05),(x+(k-2)*.27,.45,.045),(x+(k-2)*.30,.95,.05)]),.010,7,(.20,.13,.08))
    n=820;u=r.random(n);v=r.random(n);w=(.50+.28*v**.6)*(.9+.14*np.sin(v*9));P=np.stack([(u*2-1)*w*W/1.5,-H/2+.30+(H-.38)*v,.04+.14*r.random(n)],1);D=np.stack([r.normal(size=n)*.9,r.normal(size=n)*.6-.25,.35+.4*r.random(n)],1);lv(m,P,D,np.tile((0,.35,1),(n,1)),.105*(.8+.5*r.random(n)),.055,[GL[i] for i in r.integers(0,4,n)])
    for i in range(70):
        q=P[int(r.integers(n))];x,y,z=q[0],q[1],.17+.05*r.random()
        a=r.random()*6.28;lv(m,[(x,y,z)]*5,[(cos(a+1.2566*j),sin(a+1.2566*j),.25) for j in range(5)],[(0,0,1)]*5,.034,.020,(.96,.95,.91),'petal',.05)
    return m
def tree_(m,r,h,C,a=5,sp=.9):   # a small trunk that forks into arms; gives back the arm ends
    T(m,'oak',cr([(0,0,0),(.02,h*.5,.015),(0,h,0)]),.055,10,C);L(m,'oak',[(0,0),(.095,0),(.060,.10),(0,.11)],(0,0,0),C,14);E=[]
    for k in range(a):t=2*pi*k/a+.4*r.random();q=sp*(.8+.35*r.random());p=(q*.5*cos(t),h+.35+.2*r.random(),q*.5*sin(t));e=(q*cos(t),h+.62+.35*r.random(),q*sin(t));T(m,'oak',cr([(0,h-.06,0),p,e]),.026,8,C);E+=[p,e]
    return E+[(0,h+.8,0)]
def fig():   # a fig tree with wide lobed leaves and purple figs
    m=M();r=np.random.default_rng(11);C=(.34,.31,.27);E=tree_(m,r,.95,C,6,.85);T(m,'oak',cr([(0,.9,0),(.03,1.3,.02),(0,1.75,0)]),.030,8,C);P=[];D=[];N=[]
    for e in E:
        for i in range(17):d=r.normal(size=3);d[1]=abs(d[1])*.7;d/=np.linalg.norm(d);p=np.array(e)+d*.34*(.4+.6*r.random());P.append(p);D.append(d*(1,.2,1)+(0,-.35,0));N.append((d[0]*.4,1,d[2]*.4))
    P,D,N=map(np.array,(P,D,N));n=len(P);c=np.array([GL[i] for i in r.integers(0,4,n)])
    for a,l,w in((0,.24,.085),(.62,.19,.070),(-.62,.19,.070),(1.25,.12,.055),(-1.25,.12,.055)):
        d=D/np.linalg.norm(D,axis=1)[:,None];nn=N/np.linalg.norm(N,axis=1)[:,None];s=np.cross(nn,d);lv(m,P,d*cos(a)+s*sin(a),nn,l,w,c,'leafm',.03)
    for i in range(26):p=P[int(r.integers(n))];L(m,'matte',[(0,-.055),(.018,-.050),(.025,-.034),(.018,-.014),(.006,0),(0,0)],(p[0],p[1]-.01,p[2]),(.16,.06,.15) if i%3 else (.24,.34,.10),12)
    return m
def nis():   # a loquat tree: long ribbed leaves in rosettes, bunches of small orange fruit
    m=M();r=np.random.default_rng(12);C=(.24,.17,.12);E=tree_(m,r,1.05,C,6,.80);T(m,'oak',cr([(0,1.0,0),(.02,1.4,.02),(0,1.85,0)]),.030,8,C)
    for e in E:
        for q in range(4):
            c=np.array(e)+r.normal(size=3)*.17;k=11;a=2*pi*np.arange(k)/k+r.random();lv(m,[c]*k,[(cos(t),.45-.55*r.random(),sin(t)) for t in a],[(0,1,0)]*k,.24*(.8+.35*r.random(k)),.070,[GL[i] for i in r.integers(0,3,k)],'leafm',.06)
            if q<3:[S(m,'gloss',.021,tuple(c+np.array((.045*cos(t),-.035-.030*(j%2),.045*sin(t)))),(.92,.50,.08),1.12,6) for j,t in enumerate(np.linspace(0,2*pi,7)[:-1])]
    return m
def par():   # a grape arbor: an iron frame, vines across the top, hanging bunches of grapes
    m=M();r=np.random.default_rng(13);C=(1,1,1);W,D,H=2.4,1.9,2.45
    for s in(-1,1):
        for z in(-1,1):rod(m,'gloss',(s*W/2,0,z*D/2),(s*W/2,H,z*D/2),.022,C,10);S(m,'gloss',.032,(s*W/2,.03,z*D/2),C,1,10);T(m,'gloss',cr([(s*W/2,H-.45,z*D/2),(s*(W/2-.10),H-.16,z*D/2),(s*(W/2-.42),H-.03,z*D/2)]),.011,8,C)
        rod(m,'gloss',(s*W/2,H,-D/2),(s*W/2,H,D/2),.018,C,8)
    for z in np.linspace(-D/2,D/2,5):rod(m,'gloss',(-W/2,H,z),(W/2,H,z),.013,C,8)
    for x in np.linspace(-W/2,W/2,9)[1:-1]:rod(m,'steel',(x,H+.012,-D/2),(x,H+.012,D/2),.004,(.5,.5,.5),5)
    B_=(.20,.13,.08)
    for s,z in((-1,-1),(1,1),(1,-1)):T(m,'oak',cr([(s*(W/2-.05),0,z*(D/2-.06)),(s*(W/2-.02),.8,z*(D/2-.03)),(s*(W/2-.06),1.7,z*(D/2-.05)),(s*(W/2-.10),H-.02,z*(D/2-.1)),(s*.35,H+.05,z*.45),(-s*.35,H+.05,z*.05)],6),.024,8,B_)
    n=430;P=np.stack([(r.random(n)-.5)*(W+.25),H+.02+.13*r.random(n),(r.random(n)-.5)*(D+.25)],1);D_=np.stack([r.normal(size=n),-.15-.35*r.random(n),r.normal(size=n)],1);c=np.array([GL[i] for i in r.integers(0,4,n)])*1.1;d=D_/np.linalg.norm(D_,axis=1)[:,None];N=np.tile((0.,1.,0.),(n,1));s=np.cross(N,d)
    for a,l,w in((0,.155,.085),(.85,.12,.075),(-.85,.12,.075)):lv(m,P,d*cos(a)+s*sin(a),N,l,w,c,'leafm',.05)
    for i in range(13):
        x,z=-W/2+.25+(W-.5)*((i*.618)%1),-D/2+.2+(D-.4)*((i*.382+.2)%1);c=(.17,.05,.17) if i%3 else (.45,.55,.16);rod(m,'leafm',(x,H,z),(x,H-.08,z),.003,GL[0],5)
        for j in range(6):R=.040*(1-abs(j-1.2)/6.0) if j<5 else .0;k=max(1,round(R/.0065));[S(m,'gloss',.0150,(x+R*cos(2*pi*q/k+j),H-.085-.024*j,z+R*sin(2*pi*q/k+j)),c,1,5) for q in range(k)]
    return m
# ---- lamps
def glb(m,x,y,z,R=.062):S(m,'glow',R,(x,y,z),LG,1,18);L(m,'brass',[(0,-.018),(.020,-.016),(.026,0),(.018,.006),(0,.006)],(x,y-R-.004,z),BZ,18)
def chd():   # a brass parlor lamp with six curved arms, opal globes and strings of glass drops
    m=M();L(m,'brass',[(0,-.04),(.03,-.04),(.07,-.010),(.07,0),(0,0)],(0,0,0),BZ,28);rod(m,'brass',(0,-.02,0),(0,-.40,0),.008,BZ,10);L(m,'brass',[(0,-.16),(.016,-.145),(.045,-.10),(.022,-.05),(.038,0),(.018,.05),(.030,.09),(.010,.14),(0,.14)],(0,-.52,0),BZ,26);ring(m,'brass',.055,.007,(0,-.40,0),BZ,26,0,7)
    for i in range(6):
        a=2*pi*i/6;c,s=cos(a),sin(a);T(m,'brass',cr([(.03*c,-.56,.03*s),(.14*c,-.66,.14*s),(.27*c,-.63,.27*s),(.33*c,-.55,.33*s),(.33*c,-.515,.33*s)],6),.0075,9,BZ);T(m,'brass',cr([(.08*c,-.615,.08*s),(.15*c,-.54,.15*s),(.21*c,-.57,.21*s),(.175*c,-.61,.175*s)]),.0048,7,BZ);glb(m,.33*c,-.435,.33*s,.056)
        b=a+pi/3
        for j in range(9):t=j/8;q=np.array((.33*c,-.53,.33*s))*(1-t)+np.array((.33*cos(b),-.53,.33*sin(b)))*t;S(m,'clear',.0075,(q[0],q[1]-.085*(1-(2*t-1)**2)-.012,q[2]),(1,1,1),1,6)
        for j in range(8):t=(j+.5)/8;S(m,'clear',.0065,((.05+.28*t)*c,-.40-.13*t-.05*sin(pi*t),(.05+.28*t)*s),(1,1,1),1,6)
        L(m,'clear',[(0,-.050),(.010,-.030),(.006,-.006),(0,0)],(.33*c,-.560,.33*s),(1,1,1),8)
    S(m,'clear',.022,(0,-.71,0),(1,1,1),1.2,10);return m
def lant(m,y,R,h,C):   # a six-sided lantern: iron edges, clear and colored panes
    K_=((.95,.96,.94),(.92,.66,.20),(.95,.96,.94),(.30,.55,.72),(.95,.96,.94),(.70,.16,.14))
    for k in range(6):
        a,b=pi/3*k,pi/3*(k+1);rod(m,'gloss',(R*.72*cos(a),y,R*.72*sin(a)),(R*cos(a),y+h,R*sin(a)),.005,C,6);[rod(m,'gloss',(q*cos(a),yy,q*sin(a)),(q*cos(b),yy,q*sin(b)),.005,C,6) for q,yy in((R*.72,y),(R,y+h),(R*.93,y+h*.76))]
        P=np.array([(R*.72*cos(a),y,R*.72*sin(a)),(R*.72*cos(b),y,R*.72*sin(b)),(R*cos(b),y+h,R*sin(b)),(R*cos(a),y+h,R*sin(a))])*(.985,1,.985);F=np.array([(0,2,1),(0,3,2)]);n_=np.cross(P[2]-P[0],P[1]-P[0]);F=F if np.dot(n_,(cos((a+b)/2),0,sin((a+b)/2)))>0 else F[:,::-1];m.add('clear',P,F,P[:,:2],K_[k])
    L(m,'gloss',[(0,-.045),(.012,-.03),(R*.72,0),(R*.72,.006),(0,.006)],(0,y,0),C,6);L(m,'gloss',[(0,0),(R*1.12,0),(R*.62,h*.24),(R*.30,h*.30),(R*.34,h*.36),(.008,h*.46),(0,h*.46)],(0,y+h,0),C,6);S(m,'glow',R*.34,(0,y+h*.46,0),LG,1.25,14)
def pen():   # a six-sided iron lantern on a chain with a few panes of colored glass
    m=M();C=(1,1,1);L(m,'gloss',[(0,-.03),(.045,-.03),(.055,-.006),(.055,0),(0,0)],(0,0,0),C,20);[ring(m,'gloss',.013,.0032,(0,-.045-.021*i,0),C,12,pi/2 if i%2 else 0,5) if 0 else S(m,'gloss',.008,(0,-.040-.021*i,0),C,1.3,6) for i in range(10)];lant(m,-.64,.135,.28,C);return m
def owl():   # the same lantern on a curled iron arm. origin: wall, middle
    m=M();C=(1,1,1);b_(m,'gloss',.070,.34,.012,0,0,.006,C,.006);T(m,'gloss',cr([(0,-.10,.012),(0,.06,.05),(0,.17,.11),(0,.185,.185),(0,.15,.21)],6),.010,9,C);T(m,'gloss',cr([(0,.02,.03),(0,.03,.10),(0,.09,.115),(0,.085,.075)]),.006,7,C);q=M();lant(q,0,.088,.18,C);m.merge(q,(0,-.125,.21));rod(m,'gloss',(0,.13,.21),(0,.16,.21),.006,C,7);return m
def cei():   # a flush lamp: an opal dish in a brass ring with a leaf border
    m=M();L(m,'brass',[(0,-.016),(.19,-.016),(.215,-.005),(.215,0),(0,0)],(0,0,0),BZ,44);ring(m,'brass',.170,.009,(0,-.024,0),BZ,44,0,7);[S(m,'brass',.018,(.194*cos(a),-.014,.194*sin(a)),BZ,.45,8) for a in np.linspace(0,2*pi,21)[:-1]];L(m,'glow',[(0,-.100),(.06,-.095),(.12,-.075),(.155,-.045),(.166,-.020)],(0,0,0),LG,40);S(m,'brass',.012,(0,-.104,0),BZ,1.1,9);return m
def sco():   # a wall lamp: two brass arms with opal globes. origin: wall, middle
    m=M();o=M();S(o,'brass',.055,(0,0,0),BZ,.25,18,.8);m.merge(o,(0,0,.006),0,1,pi/2);L(m,'brass',[(0,-.07),(.012,-.06),(.020,-.02),(.010,.03),(.018,.06),(0,.085)],(0,0,.030),BZ,14)
    for s in(-1,1):T(m,'brass',cr([(0,-.02,.035),(s*.06,-.065,.075),(s*.115,-.035,.095),(s*.115,-.005,.095)],6),.0065,8,BZ);glb(m,s*.115,.062,.095,.048)
    return m
def lmp():   # a table lamp: a turned marble and brass column, a pleated cloth shade
    m=M();L(m,'ceramic',[(0,0),(.075,0),(.078,.012),(.055,.024),(0,.024)],(0,0,0),MA,30);L(m,'brass',[(0,0),(.030,0),(.018,.02),(.012,.05),(.024,.10),(.032,.14),(.018,.19),(.010,.21),(0,.21)],(0,.024,0),BZ,22);cy(m,'brass',.006,.10,(0,.22,0),BZ,n=8);S(m,'glow',.030,(0,.36,0),LG,1.2,12);L(m,'shade',[(.146,0),(.150,0),(.085,.17),(.081,.17)],(0,.285,0),(.95,.90,.78),40);ring(m,'cotton',.150,.004,(0,.287,0),TC,40,0,5);ring(m,'cotton',.085,.0035,(0,.454,0),TC,34,0,5);return m
def flo():   # a floor lamp of turned walnut and brass with a wide cloth shade
    m=M();L(m,'oak',[(0,0),(.155,0),(.16,.016),(.12,.036),(.05,.055),(.036,.08),(0,.085)],(0,0,0),WN,36);leg_(m,0,0,.07,1.28,.030,WN);ring(m,'brass',.030,.006,(0,.72,0),BZ,22,0,6);cy(m,'brass',.008,.20,(0,1.26,0),BZ,n=10);S(m,'glow',.038,(0,1.47,0),LG,1.1,14);L(m,'shade',[(.224,0),(.23,0),(.125,.26),(.121,.26)],(0,1.34,0),(.95,.90,.78),44);ring(m,'cotton',.230,.005,(0,1.343,0),TC,44,0,5);[rod(m,'cotton',(.230*cos(a),1.340,.230*sin(a)),(.230*cos(a),1.300,.230*sin(a)),.0035,(.80,.66,.42),4) for a in np.linspace(0,2*pi,49)[:-1]];return m
S_='Buenos Aires patio house';_h='buenos aires argentina patio house 1900s';_w=['#ffffff','#e9c79a','#a8a29a'];_1=['#ffffff'];_v=['#3f6b5a','#8a3f3a','#3d5470','#c9973f','#e9e1d0'];_g=['#2f5a48','#2b2f30','#f0ece0','#7a2f2b'];_k=['#a9c4b4','#f2ead6','#8fb0bd','#d9a08c','#f4f2ec']
add12(S_,'Seating',[('ba_cha','Bentwood chair with a cane seat','dining cafe side '+_h,cha,_w),('ba_car','Bentwood chair with arms','desk cafe cane '+_h,lambda:cha(1),_w),('ba_arm','Parlor armchair with an oval back','velvet carved '+_h,arm,_v),('ba_set','Parlor settee with three oval backs','velvet sofa couch carved '+_h,lambda:arm(set_=1),_v),('ba_stl','Low stool with a laced hide seat','leather wood '+_h,stl,_w),('ba_pch','Iron patio chair with a fan back','garden outdoor '+_h,pch,_g),('ba_pbn','Patio bench with curled iron ends','garden slats outdoor '+_h,pbn,_g)])
add12(S_,'Tables',[('ba_tab','Dining table on two turned pairs','long walnut '+_h,tab,_w),('ba_cen','Oval center table with a marble top','parlor carved '+_h,cen,_w),('ba_ptb','Round marble table on an iron foot','patio cafe '+_h,ptb,_g),('ba_dsk','Writing desk with a green leather top','drawers study '+_h,dsk,_w),('ba_nst','Bedside cupboard with a marble top','nightstand drawer '+_h,nst,_w)])
add12(S_,'Beds',[('ba_bed','Wide walnut bed with a bowed headboard','double queen carved '+_h,bed,_v),('ba_sgl','Narrow walnut bed with a bowed headboard','single twin carved '+_h,lambda:bed(.92),_v)])
add12(S_,'Storage',[('ba_war','Wardrobe with two oval mirrors','closet armoire clothes '+_h,war,_w),('ba_dre','Marble-topped chest with a round mirror','dresser drawers vanity '+_h,dre,_w),('ba_sid','Sideboard with a marble top and glass doors','dining hutch cups '+_h,sid,_w),('ba_coa','Iron coat and umbrella stand','hall tree mirror '+_h,coa,_g)])
add12(S_,'Kitchen',[('ba_kit','Kitchen cupboard with a marble top','counter cabinet base drawers '+_h,lambda:kitu(0),_k),('ba_snk','Kitchen sink in marble with two brass taps','basin cabinet tiles '+_h,lambda:kitu(1),_k),('ba_rng','Cast iron cooking range with a brass rail','stove oven fire '+_h,rng,['#f2efe6','#8fb0a4','#3d5470'])])
add12(S_,'Outdoors',[('ba_gri','Brick patio grill','parrilla asado barbecue embers '+_h,gri,_1),('ba_alj','Old cistern with a marble ring','aljibe well pulley bucket '+_h,alj,_g),('ba_par','Grape arbor','pergola vine parra shade '+_h,par,_g)])
add12(S_,'Food',[('ba_emp','Board of empanadas','baked filled pastries '+_h,emp,_1),('ba_alf','Alfajores on a footed plate','caramel cookies dulce de leche '+_h,alf,_1),('ba_med','Basket of small crescents','medialunas croissants breakfast '+_h,med,_1)])
add12(S_,'Dishes',[('ba_mat','Mate cup, straw and kettle on a tray','yerba tea gourd bombilla '+_h,mat_,_1),('ba_sif','Crate of soda bottles','siphon sifon blue glass '+_h,sif,_1)])
add12(S_,'Play',[('ba_tru','Truco cards and beans','game spanish suits four players '+_h,tru,_1),('ba_sap','Toad game','sapo toss brass discs patio '+_h,sap,_w),('ba_crt','Toy milk cart with painted sides','horse cart wheels churns '+_h,crt,['#1f5a66','#7a2f2b','#2f4a7a'])])
add12(S_,'Outdoor sports',[('ba_boc','Crate of bocce balls','bochas bowls game '+_h,boc,_1)])
add12(S_,'Music',[('ba_ban','Bandoneon','concertina buttons bellows '+_h,ban,_1)])
add12(S_,'Plants',[('ba_ger','Stepped stand with geraniums','flower pots patio '+_h,ger,_g),('ba_gep','Big pot of red geraniums','flower patio '+_h,gep,_1),('ba_fig','Fig tree','fruit garden leaves '+_h,fig,_1),('ba_nis','Loquat tree','nispero fruit garden orange '+_h,nis,_1)])
add12(S_,'Plants',[('ba_jaz','Jasmine on a wall','climbing vine white flowers '+_h,jaz,_1)],'w')
add12(S_,'Wall art',[('ba_fil','Board with painted curls and a flower','fileteado filete sign scrolls '+_h,fil,['#1f5a66','#7a2f2b','#2b2f30','#2f4a7a'])],'w')
add12(S_,'Lamps',[('ba_chd','Brass lamp with six arms and glass drops','chandelier parlor dining '+_h,chd,_1),('ba_pen','Hanging lantern with colored panes','pendant patio entry '+_h,pen,_g),('ba_cei','Flush ceiling lamp in a brass ring','hallway bath '+_h,cei,_1)],'c')
add12(S_,'Lamps',[('ba_sco','Brass wall lamp with two globes','sconce '+_h,sco,_1),('ba_owl','Wall lantern with colored panes','outdoor patio '+_h,owl,_g)],'w')
add12(S_,'Lamps',[('ba_flo','Floor lamp with a wide cloth shade','standing reading '+_h,flo,_w),('ba_lmp','Table lamp on a marble foot','bedside desk '+_h,lmp,_1)])
LAMP.update(ba_chd=(-.44,1.6),ba_pen=(-.51,1.0),ba_cei=(-.10,1.2),ba_sco=(.55,.8),ba_owl=(.5,1.0),ba_flo=(.8,1.0),ba_lmp=(.6,.7))
KIT2+=KIT12[K154:]
import opener
for _i,_f in dict(ba_nst=nst,ba_war=war,ba_dre=dre,ba_dsk=dsk,ba_sid=sid,ba_kit=lambda o:kitu(0,o),ba_snk=lambda o:kitu(1,o)).items():opener.OWN[_i]=lambda _f=_f:_f(1)
