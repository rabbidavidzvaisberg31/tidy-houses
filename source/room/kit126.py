"""For the apartment building in Tokyo: everyday things of a home there today, small, light and clever about space. Our own designs, no brands, no writing."""
from math import pi,sin,cos
_t=open(__file__.replace('kit2.py','kit121.py')).read();_u=_t;exec(_u[_u.index('_t=open'):_u.index('K121=')]);exec(_u[_u.index('def b_('):_u.index('def kim(')])
K126=len(KIT12);_k='japan japanese tokyo apartment contemporary '
O=(1.0,.90,.74);OL=(1.0,.95,.85);W=(.93,.93,.91);GR=(.60,.61,.61);DK=(.12,.125,.13);SS=(.88,.89,.90);SG=(.55,.64,.54);IN=(.16,.22,.36);TC=(.80,.46,.32);YL=(.93,.72,.28);PK=(.92,.68,.64);SK=(.52,.68,.78)
def rod(m,mat,a,b,r,C=(1,1,1),n=8):T(m,mat,[a,tuple((np.array(a,float)+b)/2),b],r,n,C)
def tray_(m,mat,w,h,d,x,y,z,C,t=.03,b=.04):   # an open box to hold water: floor, four walls
    b_(m,mat,w,b,d,x,y+b/2,z,C,.004)
    for s in(-1,1):b_(m,mat,t,h-b,d,x+s*(w-t)/2,y+b+(h-b)/2,z,C,.008);b_(m,mat,w-2*t,h-b,t,x,y+b+(h-b)/2,z+s*(d-t)/2,C,.008)
def tub():   # a short, deep tub to sit in up to the shoulders; half its cover is rolled up
    m=M();w,d,h=1.40,.74,.62;tray_(m,'gloss',w,h,d,0,0,0,W,.06,.12);b_(m,'gloss',w+.03,.03,d+.03,0,h-.012,0,W,.012) if 0 else None
    b_(m,'water',w-.12,.004,d-.12,0,h-.10,0,(.72,.90,.92),.001);b_(m,'gloss',.30,.20,d-.12,-w/2+.21,.22,0,W,.03)
    for i in range(11):b_(m,'plas',.052,.016,d-.02,w/2-.04-.057*i,h+.010,0,(.80,.86,.86),.006)
    for r in range(3):
        for i in range(10-2*r):
            a=2*pi*i/(10-2*r);R_=.085-.024*r;b_(m,'plas',.040,.014,d-.02,w/2-.04-.057*11-.03+R_*cos(a)*.95,h+.093+R_*sin(a)*.95,0,(.80,.86,.86),.005) if R_>.04 else None
    b_(m,'glow',.10,.05,.006,-w/2+.35,h+.40,-d/2-.02,(.6,.85,1),.002) if 0 else None
    return m
def wash():   # where you wash before the bath: a long mirror, a shelf, a tap and a hand shower on a bar
    m=M();b_(m,'mirror',.34,1.05,.012,-.13,1.27,.012,(1,1,1),.002);b_(m,'steel',.36,.012,.018,-.13,1.80,.012,SS,.003);b_(m,'steel',.36,.012,.018,-.13,.74,.012,SS,.003)
    b_(m,'gloss',.86,.035,.17,0,.60,.09,W,.010);b_(m,'gloss',.86,.12,.03,0,.53,.02,W,.008)
    b_(m,'steel',.27,.045,.045,-.13,.50,.06,SS,.018);[cy(m,'steel',.026,.045,(-.13+s*.155,.50,.06),SS,18,rz=pi/2) for s in(-1,1)];T(m,'steel',[(-.13,.50,.07),(-.13,.49,.14),(-.13,.45,.19)],.013,12,SS)
    rod(m,'steel',(.24,.70,.055),(.24,1.92,.055),.012,SS,12);[b_(m,'steel',.03,.03,.06,.24,y,.03,SS,.008) for y in(.74,1.88)]
    b_(m,'plas',.045,.06,.05,.24,1.58,.075,GR,.012);T(m,'steel',[(.24,1.50,.10),(.24,1.62,.12),(.24,1.70,.15)],.012,12,SS);o=M();cy(o,'steel',.055,.022,(0,0,0),SS,24);cy(o,'plas',.047,.004,(0,-.013,0),(.75,.77,.78),24);m.merge(o,(.24,1.70,.185),rx=-.9)
    T(m,'steel',[(.24,1.50,.10),(.27,1.10,.12),(.26,.72,.13),(.12,.40,.11),(-.02,.42,.08),(-.02,.48,.065)],.007,8,SS)
    for x,C,h in((-.34,TC,.17),(-.25,W,.15),(-.02,SK,.18),(.07,YL,.14)):b_(m,'plas',.06,h,.05,x,.617+h/2,.10,C,.012);cy(m,'plas',.010,.035,(x,.617+h+.018,.10),DK,12)
    return m
def stool():   # a bath stool and a bowl
    m=M()
    b_(m,'plas',.36,.03,.24,0,.285,0,W,.012);[b_(m,'plas',.03,.27,.22,s*.15,.135,0,W,.01) for s in(-1,1)];b_(m,'plas',.27,.05,.02,0,.22,-.09,W,.006)
    L(m,'plas',[(0,0),(.075,0),(.115,.095),(.122,.10),(.110,.10),(.070,.012),(0,.012)],(0,.302,0),SK,30,2);return m
def toi():   # water for the next flush runs from a small tap on top first, to rinse your hands
    m=M();o=M();cy(o,'ceramic',1,.40,(0,.20,0),W,40);[o.p['ceramic'].__setitem__(i,((P*np.array((.155+.03*0,1,.24)))*np.c_[.80+.22*np.clip(P[:,1]/.4,0,1)**.8,np.ones(len(P)),.86+.16*np.clip(P[:,1]/.4,0,1)],F,U,C,None)) for i,(P,F,U,C,N) in enumerate(o.p['ceramic'])];m.merge(o,(0,0,.06))
    b_(m,'ceramic',.36,.40,.24,0,.20,-.24,W,.03);cy_=lambda y,h,a,b,C,mat='ceramic':(lambda q:(cy(q,mat,1,h,(0,0,0),C,44),[q.p[mat].__setitem__(i,(P*np.array((a,1,b)),F,U,c,None)) for i,(P,F,U,c,N) in enumerate(q.p[mat])],m.merge(q,(0,y,.07))))(M())
    cy_(.405,.03,.195,.265,W);cy_(.432,.026,.198,.268,W,'plas');b_(m,'plas',.42,.085,.17,0,.448,-.20,W,.02);b_(m,'plas',.075,.04,.30,.235,.452,-.02,W,.012)
    [cy(m,'plas',.011,.006,(.235,.475,.08-.045*i),(SK,PK,YL,GR,TC)[i],14) for i in range(5)];b_(m,'steel',.03,.004,.03,.235,.474,-.135,SS,.001)
    b_(m,'ceramic',.42,.36,.19,0,.66,-.265,W,.022);tray_(m,'ceramic',.43,.045,.20,0,.835,-.265,W,.018,.012);T(m,'steel',[(0,.85,-.33),(0,.97,-.33),(0,1.0,-.315),(0,.99,-.285),(0,.955,-.275)],.011,12,SS);b_(m,'steel',.06,.012,.02,-.235,.74,-.24,SS,.004)
    return m
def van():   # a washstand: drawers, one wide basin, a cabinet behind three mirrors with a light over it
    m=M();w=.90;b_(m,'matte',w-.06,.07,.44,0,.035,-.01,DK,.003);b_(m,'oak',w,.66,.50,0,.40,0,O,.008)
    for y,h in((.23,.28),(.55,.32)):b_(m,'oak',w-.02,h,.02,0,y,.255,O,.006);b_(m,'steel',w*.55,.014,.018,0,y+h/2-.045,.270,SS,.004)
    tray_(m,'ceramic',w,.16,.54,0,.73,.01,W,.045,.03);b_(m,'ceramic',w,.10,.09,0,.90,-.215,W,.012);cy(m,'steel',.022,.006,(0,.764,.04),SS,20)
    T(m,'steel',[(0,.93,-.18),(0,1.06,-.18),(0,1.10,-.15),(0,1.10,-.06),(0,1.075,-.045)],.014,12,SS);b_(m,'steel',.03,.05,.03,.09,.96,-.19,SS,.008)
    b_(m,'gloss',w,.86,.14,0,1.52,-.20,W,.006)
    for x,q in((-.29,.29),(0,.27),(.29,.29)):b_(m,'mirror',q,.82,.010,x,1.52,-.124,(1,1,1),.001)
    b_(m,'gloss',w,.05,.17,0,1.98,-.185,W,.006);b_(m,'glow',w-.10,.012,.05,0,1.952,-.14,(1,.96,.88),.002);return m
def drum():   # a washing machine whose drum leans back, so that you need not bend so low; it dries too
    m=M();w,d=.60,.66;b_(m,'gloss',w,.94,d,0,.52,-.01,W,.035);b_(m,'plas',.66,.05,.70,0,.028,0,(.80,.81,.81),.010)
    o=M();cy(o,'gloss',.235,.05,(0,0,0),(.84,.85,.85),44,rx=pi/2);cy(o,'black',.195,.012,(0,0,.027),(.06,.065,.07),44,rx=pi/2);S(o,'clear',.17,(0,0,.018),(.35,.38,.40),sy=1,n=26) if 0 else ring(o,'steel',.200,.010,(0,0,.030),SS,44,rx=pi/2);b_(o,'plas',.03,.11,.03,.215,0,.04,GR,.010);m.merge(o,(0,.58,.318),rx=-.20)
    b_(m,'black',.34,.055,.006,.08,.93,.322,(.06,.065,.07),.002);b_(m,'plas',.14,.075,.010,-.20,.93,.320,(.86,.87,.87),.004);[b_(m,'glow',.012,.012,.003,-.03+.05*i,.93,.3262,(.6,.88,1),.0005) for i in range(4)]
    for s in(-1,1):T(m,'plas',[(s*.20,.99,-.27),(s*.20,1.18,-.30),(s*.14,1.32,-.345)],.014,8,(.75,.76,.77))
    return m
def kitch():   # a whole kitchen in one run: sink with a drying rack, a worktop, three burners over a small fish grill
    m=M();w,d,h=2.10,.62,.85;b_(m,'matte',w-.04,.08,d-.08,0,.04,-.02,DK,.003);b_(m,'gloss',w-.01,h-.12,d-.05,0,.08+(h-.12)/2,-.02,W,.004)
    xs=[(-.70,.68),(.0,.70),(.70,.68)]
    for x,q in xs[:2]:
        for y0,y1 in((.10,.36),(.375,.60),(.615,.80)):b_(m,'oak',q-.008,y1-y0,.020,x,(y0+y1)/2,d/2-.040,O,.005);b_(m,'steel',.24,.012,.016,x,y1-.035,d/2-.022,SS,.004)
    b_(m,'steel',.24,.012,.016,.70,.49,d/2-.022,SS,.004);b_(m,'oak',.672,.42,.020,.70,.315,d/2-.040,O,.005);b_(m,'steel',.62,.265,.016,.70,.667,d/2-.038,SS,.005);b_(m,'black',.27,.13,.010,.70,.66,d/2-.028,(.05,.05,.055),.004);b_(m,'steel',.27,.018,.03,.70,.745,d/2-.018,SS,.006);[cy(m,'steel',.020,.022,(.70+x,.66,d/2-.020),SS,20,rx=pi/2) for x in(-.25,-.19,.19,.25)]
    # the steel top with its sink let in
    y=h-.02;sx0,sx1,sz0,sz1=-.98,-.30,-.20,.20
    for a,b,c,e in((-w/2,sx0,-d/2,d/2),(sx1,w/2,-d/2,d/2),(sx0,sx1,-d/2,sz0),(sx0,sx1,sz1,d/2)):b_(m,'steel',b-a,.03,e-c,(a+b)/2,y,(c+e)/2,SS,.003)
    tray_(m,'steel',sx1-sx0+.02,.19,sz1-sz0+.02,(sx0+sx1)/2,h-.205,0,(.78,.79,.80),.010,.008);cy(m,'black',.05,.006,(-.64,h-.193,.02),(.30,.31,.32),24)
    T(m,'steel',[(-.64,h,-.26),(-.64,h+.24,-.26),(-.64,h+.30,-.22),(-.64,h+.30,-.08),(-.64,h+.25,-.04)],.014,12,SS);b_(m,'steel',.02,.02,.09,-.64,h+.05,-.22,SS,.006)
    [rod(m,'steel',(x,h+.004,sz0-.01),(x,h+.004,sz1+.01),.0035,SS,6) for x in np.linspace(-.955,-.80,8)]
    b_(m,'black',.60,.012,.48,.70,h+.002,0,(.05,.055,.06),.004)
    for x,z,r in((.54,.06,.062),(.86,.06,.062),(.70,-.14,.045)):
        cy(m,'steel',r*.55,.020,(x,h+.018,z),(.55,.56,.57),24);ring(m,'black',r*1.25,.004,(x,h+.030,z),(.10,.10,.11),28)
        for i in range(4):a=pi/4+i*pi/2;b_(m,'black',.006 if 0 else .05,.008,.007,x+r*1.05*cos(a),h+.030,z-r*1.05*sin(a),(.10,.10,.11),.001) if i%2 else None
    b_(m,'steel',w,.022,.018,0,h+.006,-d/2+.010,SS,.003);return m
def upk():   # wall cupboards that come down low enough to reach, a rail with tools, and a slim hood
    m=M();w=2.10
    for x,q in((-.70,.70),(.0,.70)):
        b_(m,'gloss',q-.004,.62,.34,x,.0,.17,W,.004)
        for s in(-1,1):b_(m,'oak',q/2-.008,.61,.018,x+s*q/4,.0,.347,O,.004);b_(m,'steel',.012,.10,.016,x+s*.030,-.22,.364,SS,.004)
    b_(m,'glow',1.30,.008,.025,-.35,-.316,.28,(1,.96,.88),.001);rod(m,'steel',(-1.0,-.45,.05),(.30,-.45,.05),.008,SS,10);[rod(m,'steel',(x,-.45,.0),(x,-.45,.05),.006,SS,8) for x in(-.95,.25)]
    for i,(x,C) in enumerate(((-.70,O),(-.58,SS),(-.46,O),(-.34,DK))):T(m,'steel',[(x,-.44,.05),(x,-.47,.066)],.0035,6,SS);b_(m,'oak' if C==O else 'steel',.022,.20,.010,x,-.57,.066,C,.004);b_(m,'oak' if C==O else 'steel',.055,.07,.008,x,-.69,.066,C,.003)
    b_(m,'gloss',.68,.30,.30,.70,.16,.16,W,.006);b_(m,'steel',.70,.045,.58,.70,-.02,.29,SS,.010);b_(m,'black',.50,.010,.36,.70,-.046,.30,(.20,.20,.21),.002);b_(m,'gloss',.68,.02,.02,.70,.318,.30,W,.003);return m
def fridge():   # tall and slim: two doors above, drawers below, one of them for vegetables
    m=M();w,d,h=.62,.66,1.82;b_(m,'gloss',w,h-.04,d-.06,0,.04+(h-.04)/2,-.03,(.86,.86,.84),.012);b_(m,'black',w-.05,.05,d-.12,0,.025,-.03,DK,.003)
    C=(.90,.90,.88)
    for s in(-1,1):b_(m,'gloss',w/2-.004,.86,.045,s*w/4,1.385,d/2-.040,C,.010)
    for y0,y1,q in((.055,.40,1),(.41,.68,1),(.69,.945,1)):b_(m,'gloss',w-.002,y1-y0,.045,0,(y0+y1)/2,d/2-.040,C,.010);b_(m,'steel',.30,.014,.018,0,y1-.035,d/2-.010,SS,.004)
    [b_(m,'steel',.014,.40,.018,s*.026,1.30,d/2-.010,SS,.004) for s in(-1,1)];b_(m,'glow',.05,.012,.003,-.12,1.52,d/2-.016,(.65,.88,1),.0005)
    for x,y,C in((.10,1.62,YL),(.19,1.57,SK),(.15,1.30,TC)):S(m,'gloss',.016,(x,y,d/2-.012),C,sy=1,n=12)
    b_(m,'paper',.10,.14,.002,.155,1.42,d/2-.015,(.98,.97,.93),.0005);S(m,'gloss',.012,(.155,1.485,d/2-.012),SG,n=10);return m
def bed():   # a low bed of pale oak with drawers for the season's bedding
    m=M();w,d=1.46,2.08;b_(m,'oak',w,.25,d-.02,0,.155,0,OL,.010);b_(m,'matte',w-.10,.04,d-.10,0,.02,0,DK,.003);b_(m,'oak',w,.62,.05,0,.33,-d/2+.02,OL,.010);b_(m,'oak',w,.03,.14,0,.655,-d/2+.06,OL,.008)
    for s in(-1,1):
        for z in(-.30,.55):b_(m,'oak',.018,.19,.80,s*(w/2+.004),.155,z,OL,.004);b_(m,'black',.012,.012,.30,s*(w/2+.010),.235,z,DK,.002)
    cush(m,w-.06,.18,1.96,(0,.36,.03),'cotton',puff=.012,C=(.97,.96,.93));cush(m,w+.02,.12,1.30,(0,.475,.36),'cotton',puff=.035,C=(1,1,1));cush(m,w,.07,.34,(0,.50,-.30),'cotton',puff=.02,C=SK)
    for s in(-1,1):cush(m,.60,.14,.38,(s*.35,.52,-.76),'cotton',puff=.045,C=(.98,.97,.94))
    return m
def loft():   # a bed up high; under it a desk, shelves and a place to hang things
    m=M();w,d,h=1.02,2.06,1.52
    for x in(-1,1):
        for z in(-1,1):b_(m,'gloss',.05,2.0 if 1 else 0,.05,x*(w/2-.025),1.0,z*(d/2-.025),W,.006)
    for x in(-1,1):
        b_(m,'gloss',.035,.09,d-.10,x*(w/2-.025),h-.02,0,W,.005);[b_(m,'gloss',.022,.022,d-.10 if x<0 or 1 else .5,x*(w/2-.025),y,0,W,.004) for y in((1.72,1.86,1.985) if x<0 else ())]
    for y in(1.72,1.86,1.985):b_(m,'gloss',.022,.022,d-.65,w/2-.025,y,-.27,W,.004)
    b_(m,'gloss',.03,.48,.03,w/2-.025,1.76,d/2-.60,W,.004)
    for z in(-1,1):b_(m,'gloss',w-.10,.09,.035,0,h-.02,z*(d/2-.025),W,.005);[b_(m,'gloss',w-.10,.022,.022,0,y,z*(d/2-.025),W,.004) for y in(1.72,1.86,1.985)];b_(m,'gloss',w-.10,.03,.03,0,.30,z*(d/2-.025),W,.004)
    [b_(m,'oak',w-.08,.015,.10,0,h,z,O,.003) for z in np.linspace(-.92,.92,12)]
    cush(m,w-.12,.13,1.92,(0,h+.075,0),'cotton',puff=.012,C=(.97,.96,.93));cush(m,w-.08,.10,1.25,(0,h+.175,.30),'cotton',puff=.03,C=(1,1,1));cush(m,.56,.12,.34,(0,h+.20,-.72),'cotton',puff=.04,C=(.98,.97,.94))
    # ladder at the open end of the long side
    for z in(d/2-.55,d/2-.10):beam(m,'gloss',(w/2+.17,0,z),(w/2+.005,h+.02,z),.03,.045,W)
    [b_(m,'oak',.09,.025,.42,w/2+.165-.165*y/h,y,d/2-.325,O,.004) for y in(.28,.56,.84,1.12,1.36)]
    b_(m,'oak',.50,.028,1.24,-w/2+.29,.72,-.30,O,.005);[b_(m,'gloss',.03,.70,.03,-w/2+.50,.35,z,W,.004) for z in(-.88,.28)]
    b_(m,'oak',.24,.022,1.24,-w/2+.16,1.12,-.30,O,.004)
    for i in range(13):b_(m,'cloth' if 0 else 'matte',.16,.17+.03*((i*7)%4)/3,.022+.008*(i%3),-w/2+.16,1.131+.085+.015*((i*7)%4)/3,-.85+.040*i,(TC,IN,YL,SG,W,SK,PK)[i%7],.002)
    b_(m,'black',.02,.24,.42,-w/2+.12,.88,-.22,(.05,.055,.06),.004);b_(m,'steel',.10,.02,.14,-w/2+.14,.745,-.22,SS,.003);b_(m,'plas',.12,.014,.32,-w/2+.32,.742,-.22,W,.004)
    rod(m,'steel',(-.40,1.30,.62),(.40,1.30,.62),.012,SS,10) if 0 else rod(m,'steel',(0,1.38,.46),(0,1.38,.96),.012,SS,10);[rod(m,'steel',(0,1.38,z),(0,h-.03,z),.008,SS,8) for z in(.50,.92)]
    for i,C in enumerate((IN,W,SG,TC)):z=.54+.11*i;b_(m,'cotton',.40,.56,.045,0,1.02,z,C,.018);T(m,'steel',[(0,1.40,z),(0,1.34,z),(-.16,1.30,z)],.003,5,SS);T(m,'steel',[(0,1.34,z),(.16,1.30,z)],.003,5,SS)
    return m
def pole():   # poles for the washing, hung from the balcony's ceiling, with a day's laundry on them
    m=M()
    for x in(-.85,.85):b_(m,'alu' if 0 else 'steel',.05,.03,.62,x,-.015,0,SS,.005);[rod(m,'steel',(x,-.03,z),(x,-.62,z),.010,SS,10) for z in(-.20,.20)];[ring(m,'steel',.028,.006,(x,-.645,z),SS,16,rx=0,q=6) if 0 else b_(m,'steel',.03,.05,.05,x,-.63,z,SS,.008) for z in(-.20,.20)]
    for z in(-.20,.20):rod(m,'steel',(-1.10,-.635,z),(1.10,-.635,z),.014,SS,12)
    for x,C,w_,h_ in((-.62,W,.44,.60),(-.12,SK,.42,.58),(.40,PK,.36,.50)):   # shirts on hangers
        b_(m,'cotton',w_,h_,.035,x,-.86-h_/2+.06,.20,C,.015);[(lambda o:(b_(o,'cotton',.15,.26,.030,0,-.10,0,C,.014),m.merge(o,(x+s*(w_/2+.015),-.86,.20),rz=s*.55)))(M()) for s in(-1,1)]
        T(m,'steel',[(x,-.61,.20),(x,-.68,.20),(x+.15,-.79,.20)],.003,5,SS);T(m,'steel',[(x,-.68,.20),(x-.15,-.79,.20)],.003,5,SS)
    cush(m,.70,.035,.05,(-.45,-.62,-.20),'title' if 0 else 'cotton',puff=.004,C=YL);b_(m,'cotton',.70,.62,.014,-.45,-.95,-.215,YL,.005);b_(m,'cotton',.70,.40,.014,-.45,-.84,-.185,YL,.005)
    b_(m,'plas',.44,.02,.24,.42,-.76,-.20,SG,.006);[rod(m,'cord',(.42+x,-.65,-.20),(.42+x*1.0,-.75,-.20+z),.002,W,4) for x in(-.18,.18) for z in(-.10,.10)]
    for i in range(6):x=.24+.072*i;b_(m,'plas',.012,.045,.010,x,-.785,-.20+.09*(-1)**i,W,.002);b_(m,'cotton',.055,.16,.012,x,-.88,-.20+.09*(-1)**i,(IN,IN,TC,TC,GR,GR)[i],.006);b_(m,'cotton',.055,.045,.055,x,-.965,-.18+.09*(-1)**i,(IN,IN,TC,TC,GR,GR)[i],.012)
    return m
def mbox():   # steel letter boxes for five homes, with a small knob lock on each
    m=M();w,h=.98,.62;b_(m,'steel',w,h,.26,0,0,.13,(.62,.64,.65),.005)
    for i in range(6):
        x=-w/3+(i%3)*w/3;y=.155-(i//3)*.31;b_(m,'steel',w/3-.014,.292,.012,x,y,.264,SS,.004);b_(m,'black',w/3-.09,.022,.006,x,y+.10,.271,DK,.001);cy(m,'steel',.016,.016,(x+.10,y-.03,.276),SS,18,rx=pi/2);b_(m,'gloss',.05,.05,.003,x-.10,y-.03,.2715,(TC,YL,SG,SK,PK,GR)[i],.001)
    b_(m,'paper',.18,.10,.004,-w/3,.155+.10,.29,W,.001) if 0 else None;return m
def brack():   # bicycles stand in two layers: the upper rail tips down to load
    m=M()
    for x in(-.62,.62):b_(m,'steel',.06,1.42,.06,x,.71,-.62,GR,.005);b_(m,'steel',.06,.05,1.55,x,.025,.10,GR,.005)
    b_(m,'steel',1.30,.06,.06,0,1.40,-.62,GR,.005);b_(m,'steel',1.30,.05,.05,0,.30,-.62,GR,.005)
    for x in(-.42,0,.42):
        for s in(-1,1):b_(m,'steel',.015,.05,1.70,x+s*.035,1.32,.12,SS,.003);b_(m,'steel',.015,.04,1.40,x+.0+s*.035,.055,.10,SS,.003)
        b_(m,'steel',.085,.008,1.70,x,1.30,.12,SS,.002);b_(m,'steel',.085,.006,1.40,x,.040,.10,SS,.002);b_(m,'rubber',.07,.07,.12,x,1.31,1.0,TC,.015);T(m,'steel',[(x-.05,1.34,-.40),(x-.05,1.62,-.44),(x+.05,1.62,-.44),(x+.05,1.34,-.40)],.008,8,SS)
    return m
def capm():   # turn the knob and a toy in a ball drops into the tray
    m=M()
    for k,(y,C) in enumerate(((.06,TC),(.80,SK))):
        b_(m,'plas',.42,.70,.42,0,y+.35,0,C,.02);b_(m,'black',.34,.34,.010,0,y+.50,.208,(.10,.10,.11),.004)
        g=rnd(3+k)
        for i in range(5):
            for j in range(3+0):
                x=-.128+.064*i+(j%2)*.016;yy=y+.375+.062*j;S(m,'gloss',.030,(x,yy,.215+.012*((i+j)%2)),((.95,.95,.92),YL,PK,SG,SK,TC)[int(g.integers(6)) if hasattr(g,'integers') else (i*5+j*3+k)%6],n=12)
        b_(m,'clear',.34,.34,.006,0,y+.50,.256,(1,1,1),.001);[b_(m,'plas',.35 if a else .012,.012 if a else .35,.05,0 if a else s*.172,y+.50+(s*.172 if a else 0),.235,W,.003) for a in(0,1) for s in(-1,1)]
        cy(m,'steel',.045,.03,(-.08,y+.17,.225),SS,26,rx=pi/2);b_(m,'steel',.075,.018,.02,-.08,y+.17,.248,SS,.005);b_(m,'black',.13,.12,.03,.10,y+.13,.205,DK,.006);b_(m,'plas',.14,.03,.06,.10,y+.065,.235,W,.006);S(m,'gloss',.028,(.10,y+.108,.236),YL,n=12)
    b_(m,'plas',.44,.05,.44,0,.025,0,DK,.006);b_(m,'plas',.44,.03,.44,0,1.515,0,W,.008);b_(m,'plas',.44,.04,.44,0,.78,0,DK,.004);return m
def ssys():   # a listening wall: wooden horn speakers, glass tubes glowing in an amplifier, a turntable and records
    m=M();b_(m,'oak',2.30,.05,.46,0,.40,0,(.62,.42,.26),.006);b_(m,'oak',2.30,.05,.46,0,.06,0,(.62,.42,.26),.006);[b_(m,'oak',.04,.34,.44,x,.23,0,(.62,.42,.26),.004) for x in(-1.13,-.38,.38,1.13)]
    g=0
    for x0 in(-1.09,-.34,.42):
        x=x0
        while x<x0+.66:
            t=.006+.004*((g*7)%3)/2;b_(m,'matte',t,.30+.004*((g*5)%3),.31,x+t/2,.24,.02,((.90,.88,.82),IN,TC,(.12,.12,.13),SG,YL,(.55,.20,.18),SK)[(g*5+g//3)%8],.0008);x+=t+.0035;g+=1
    for s in(-1,1):
        x=s*.86;b_(m,'oak',.50,.72,.42,x,.79,0,(.62,.42,.26),.010);b_(m,'black',.44,.66,.012,x,.79,.212,(.09,.09,.10),.004);cy(m,'black',.175,.02,(x,.70,.222),(.14,.14,.15),44,rx=pi/2);o=M();L(o,'paper',[(.045,-.05),(.155,0),(.160,.002),(.05,-.044)],(0,0,0),(.30,.29,.28),40);S(o,'paper',.045,(0,-.045,0),(.22,.21,.20),sy=.5,n=18);m.merge(o,(x,.70,.236),rx=pi/2)
        ring(m,'rubber',.165,.010,(x,.70,.234),(.10,.10,.11),40,rx=pi/2)
        o=M();n=9   # the horn on top flares out wide
        G=[[(sx*(.03+.20*(k/8)**2.0),sy*(.02+.075*(k/8)**1.7),-.16+.30*k/8) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))] for k in range(9)]
        surf(o,'oak',G,(.74,.52,.33));surf(o,'oak',(np.array(G)*np.array((.97,.94,1))).tolist(),(.50,.33,.20),True);m.merge(o,(x,1.27,.02));cy(m,'black',.055,.12,(x,1.27,-.18),(.12,.12,.13),24,rx=pi/2);b_(m,'oak',.10,.05,.16,x,1.175,-.06,(.62,.42,.26),.006)
    # amplifier with tubes
    b_(m,'steel',.40,.10,.28,-.30,.485,0,(.32,.33,.34),.006);[cy(m,'brass',.018,.016,(-.44+.09*i,.485,.147),(.92,.72,.35),20,rx=pi/2) for i in(0,1,3)]
    for i in range(4):x=-.45+.10*i;cy(m,'black',.022,.02,(x,.545,.05),DK,18);cy(m,'glow',.010,.045,(x,.585,.05),(1,.62,.25),12);L(m,'clear',[(.019,0),(.021,.05),(.015,.085),(0,.095)],(x,.555,.05),(1,.95,.88),18)
    [b_(m,'black',.09,.09,.09,x,.58,-.075,(.13,.13,.14),.008) for x in(-.42,-.30,-.18)]
    b_(m,'oak',.46,.07,.36,.24,.465,0,(.62,.42,.26),.008);cy(m,'steel',.155,.018,(.20,.510,0),SS,48);cy(m,'black',.148,.004,(.20,.5215,0),(.04,.04,.045),48);cy(m,'paper',.050,.002,(.20,.5245,0),TC,30);cy(m,'steel',.004,.015,(.20,.530,0),SS,8);cy(m,'steel',.022,.05,(.42,.525,-.11),SS,20);T(m,'steel',[(.42,.55,-.11),(.40,.552,.04),(.31,.538,.09)],.005,8,SS)
    return m
def shcat():   # shelves on the wall, set like stairs, for a cat to climb; one with a pillow, one with a hole
    m=M()
    for i,(x,y,w_) in enumerate(((-.80,-.52,.36),(-.36,-.22,.36),(.10,.10,.40),(.66,.42,.52))):
        b_(m,'oak',w_,.03,.28,x,y,.14,O,.008);b_(m,'wool' if 1 else 0,w_-.05,.010,.23,x,y+.019,.145,(SG,TC,SK,YL)[i],.004);b_(m,'oak',w_-.08,.08,.02,x,y-.05,.012,O,.004)
    b_(m,'oak',.02,.34,.28,.41,.60,.14,O,.006);b_(m,'oak',.02,.34,.28,.91,.60,.14,O,.006);b_(m,'oak',.52,.02,.28,.66,.78,.14,O,.006)
    cush(m,.42,.08,.22,(.66,.48,.145),'wool',puff=.03,C=(.95,.93,.88));T(m,'cord',[(.50,.77,.22),(.50,.68,.225),(.505,.62,.22)],.003,5,(.8,.7,.5));S(m,'wool',.025,(.505,.60,.22),TC,n=12);return m
def satch():   # a stiff school bag with a big flap, carried for six years
    m=M();b_(m,'leather',.24,.30,.17,0,.155,0,(.62,.26,.18),.020);b_(m,'leather',.252,.25,.014,0,.165,.095,(.70,.30,.21),.006);b_(m,'leather',.252,.014,.20,0,.309,0,(.70,.30,.21),.006);b_(m,'leather',.252,.06,.012,0,.05,.097,(.70,.30,.21),.005);b_(m,'steel',.04,.03,.010,0,.035,.106,SS,.003)
    for s in(-1,1):T(m,'leather',[(s*.06,.30,-.09),(s*.09,.27,-.14),(s*.10,.15,-.15),(s*.10,.04,-.09)],.010,8,(.62,.26,.18),k=1)
    T(m,'leather',[(-.03,.315,-.07),(-.02,.345,-.07),(.02,.345,-.07),(.03,.315,-.07)],.006,8,(.62,.26,.18));b_(m,'cotton',.05,.07,.03,.145,.16,.03,YL,.010);return m
def layo():   # a table with a model railway: an oval of track, a little town, two trains
    m=M();w,d=1.80,.95;legs(m,w,d,.72,.022,'oak',O,.08);b_(m,'oak',w,.06,d,0,.74,0,O,.008);b_(m,'moss' if 0 else 'matte',w-.05,.012,d-.05,0,.776,0,(.44,.56,.36),.004)
    P=[]
    for i in range(65):
        t=2*pi*i/64;c,s=cos(t),sin(t);P.append(((abs(c)**.75)*(1 if c>0 else -1)*.76,.786,(abs(s)**.75)*(1 if s>0 else -1)*.36))
    T(m,'matte',[(x,.782,z) for x,y,z in P],.016,6,(.48,.45,.41));
    for k in(.985,1.015):T(m,'steel',[(x*k,.800,z*k*(1.01 if k>1 else .99)) for x,y,z in P],.0022,5,SS)
    for i0,C in((4,SG),(36,TC)):
        for j in range(4):
            a,b=np.array(P[i0+j*3]),np.array(P[i0+j*3+2]);c=(a+b)/2;u=b-a;o=M();b_(o,'gloss',np.hypot(u[0],u[2])*.98,.052,.034,0,.034,0,C,.006);b_(o,'black',np.hypot(u[0],u[2])*.86,.016,.0355,0,.042,0,(.10,.12,.14),.001);b_(o,'gloss',np.hypot(u[0],u[2])*.98,.006,.036,0,.018,0,W,.001);m.merge(o,(c[0],.796,c[2]),ry=-np.arctan2(u[2],u[0]))
    g=np.random.default_rng(5)
    for x in np.arange(-.52,.55,.115):
        for z in(-.17,-.05,.09):
            h=float(g.uniform(.05,.20 if z<0 else .10));C=(W,(.80,.78,.74),TC,(.62,.64,.66),SK,YL)[int(g.integers(6))]
            if abs(x-.06)<.05:continue
            b_(m,'matte',.075,h,.075,x,.782+h/2,z,C,.002);[b_(m,'glow' if (i*3+int(x*50))%4==0 else 'black',.060,.008,.0765,x,.80+.022*i,z,(1,.85,.55) if (i*3+int(x*50))%4==0 else (.22,.26,.30),.0005) for i in range(int(h/.022)-1)]
    for i in range(18):x,z=float(g.uniform(-.85,.85)),float(g.choice([-.43,.43,.20]))*1.0;S(m,'matte',.020,(x,.812,z),(.30,.46+.08*(i%3)/2,.28),n=9);cy(m,'matte',.004,.03,(x,.792,z),(.35,.26,.18),6)
    b_(m,'black',.16,.04,.10,.78,.80,.40,DK,.008) if 0 else None;return m
def shed():   # a storage bench for the balcony or roof, with a trough of herbs on top
    m=M();b_(m,'cedar' if 0 else 'oak',1.20,.44,.40,0,.24,0,(.78,.60,.42),.006);[b_(m,'black',1.18,.006,.003,0,y,.2015,DK,.0005) for y in(.13,.24,.35)];tray_(m,'steel',1.20,.20,.40,0,.47,0,GR,.015,.01);b_(m,'soil',1.16,.10,.36,0,.57,0,(1,1,1),.004)
    g=np.random.default_rng(8)
    for i in range(46):
        x,z=float(g.uniform(-.54,.54)),float(g.uniform(-.14,.14));h=float(g.uniform(.10,.30));q=int((x+.6)/.31);C=((.30,.50,.22),(.42,.58,.28),(.52,.60,.40),(.34,.44,.24))[q%4]
        T(m,'leafc',[(x,.61,z),(x+.02,.61+h*.6,z),(x+float(g.uniform(-.05,.05)),.61+h,z+float(g.uniform(-.05,.05)))],.0035,5,C)
        for k in range(5):
            y=.61+h*(.35+.15*k);a=float(g.uniform(0,2*pi));S(m,'leafc',.022,(x+.025*cos(a),y,z+.025*sin(a)),C,sy=.45,n=7)
    return m
_n='Contemporary Japanese';_1=['#ffffff'];_O=['#ffffff','#e6cfae','#b98f62','#7d5b3e'];CT=['#ffffff','#e9dcc6','#cfd8d2','#d9c4b4','#bfc9d6','#6d7478']
add12(_n,'Bathroom',[('tk_tub','Deep soaking tub with a roll-up cover','bath bathtub '+_k,tub,_1),('tk_stl','Bath stool and bowl','wash '+_k,stool,CT),('tk_toi','Toilet with a hand tap on the tank','wc warm seat '+_k,toi,_1),('tk_van','Washstand with drawers and three mirrors','sink vanity basin medicine cabinet '+_k,van,_O),('tk_dru','Washing machine with a leaning drum','washer dryer laundry '+_k,drum,CT)])
add12(_n,'Bathroom',[('tk_wsh','Place to wash before the bath','shower mirror tap shelf '+_k,wash,_1)],'w')
add12(_n,'Kitchen',[('tk_kit','Small kitchen in one run','sink stove burners fish grill counter '+_k,kitch,_O),('tk_frg','Slim refrigerator with drawers','fridge freezer '+_k,fridge,CT)])
add12(_n,'Kitchen',[('tk_upk','Wall cupboards with a slim hood','cabinet upper rail exhaust '+_k,upk,_O)],'w')
add12(_n,'Beds',[('tk_bed','Low oak bed with drawers','platform queen double '+_k,bed,CT),('tk_lof','Loft bed over a desk','high bed ladder shelves small space '+_k,loft,CT)])
add12(_n,'Little things',[('tk_lay','Poles with a day of washing','laundry drying balcony clothesline '+_k,pole,_1)],'c')
add12(_n,'Storage',[('tk_mbx','Letter boxes for six homes','mail mailboxes entry '+_k,mbox,_1)],'w')
add12(_n,'Storage',[('tk_bik','Bicycle rack in two layers','bike stand '+_k,brack,CT),('tk_hrb','Storage bench with herbs on top','planter balcony roof '+_k,shed,_O)])
add12(_n,'Play',[('tk_cap','Two machines with toys in balls','capsule toy vending knob '+_k,capm,_1),('tk_trn','Table with a railway round a little city','model train layout '+_k,layo,_1)])
add12(_n,'Kids',[('tk_bag','Stiff school bag with a flap','backpack satchel '+_k,satch,['#ffffff','#7f8fb8','#6b8f7a','#3a3a3e','#d9a441'])])
add12(_n,'Music',[('tk_hif','Listening wall with horn speakers','record player tubes amplifier hi-fi stereo '+_k,ssys,_1)])
add12(_n,'Storage',[('tk_cat','Climbing shelves for a cat','wall steps pet '+_k,shcat,_O)],'w')
LAMP.update(tk_van=(1,.9),tk_upk=(1,.8))
KIT2+=KIT12[K126:]
