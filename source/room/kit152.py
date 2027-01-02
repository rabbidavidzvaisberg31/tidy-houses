"""Furniture and things for a tower house in old Sana'a, lived in today: seats on the floor along the walls with striped covers, white gypsum shelves with arched niches, carved wood with brass studs, colored glass, clay jars, honey and a copper tray that makes music. Our own designs; nothing is copied from a maker or a collection, nothing is ceremonial."""
_w0=open(__file__.replace('kit2.py','kit150.py')).read();exec(_w0[_w0.index('from math'):_w0.index('# ---- helpers')]);exec(_w0[_w0.index('def PI_'):_w0.index('def zig')]);exec(_w0[_w0.index('def cup'):_w0.index('def cof')].replace('R_','(.55,.16,.10)'));K152=len(KIT12)
WD=(.20,.105,.055);WM=(.30,.17,.09);WL=(.46,.29,.16);IV=(.86,.80,.66);MA=(.46,.085,.060);SF=(.78,.48,.10);BK=(.045,.040,.040);OL=(.24,.30,.12);IN_=(.085,.13,.26);GY_=(.86,.82,.74);CU=(.62,.27,.13);BZ=(.62,.44,.18);CY=(.52,.30,.18);LG=(1,.86,.62);FE=(.09,.085,.08)
SB,SR_,SG,SA,SC=(.10,.22,.80),(.80,.09,.09),(.12,.52,.26),(1.,.66,.14),(.93,.90,.78)
def strp(m,w,d,x,y,z,pal,mat='wool',n=None,up=1,t=.003):   # woven stripes over a cushion's top (up) or its front
    P=[1.6,.5,.5,1.0,.35,.35,1.0,.5,.5];n=n or max(1,round(w/.50));tot=sum(P)*n;u=-w/2
    for k in range(len(P)*n):
        l=P[k%len(P)]/tot*w;c=pal[(0,1,2,3,1,3,2,1,0)[k%9]%len(pal)]
        if k%9 not in(0,8):f_(m,mat,l*.98,t if up else d,d if up else t,x+u+l/2,y,z,c)
        u+=l
exec(_w0[_w0.index('def rosett'):_w0.index('def band')].replace('WL','(.46,.29,.16)').replace('WD','(.20,.105,.055)'));PALS=dict(a=(MA,IV,BK,SF),b=(OL,IV,MA,SF),c=(IN_,IV,SF,IV))
def cushn(m,w,h,d,x,y,z,pal,tilt=0,front=1,ry=0):   # a firm stuffed cushion in a striped cover
    o=M();PI_(o,'wool',w,h,d,(0,0,0),pal[0],min(.05,min(h,d)*.35),6,.006);strp(o,w-.05,h-.07 if front else d-.08,0,0 if front else h/2+.0035,d/2+.0035 if front else 0,pal,up=0 if front else 1);m.merge(o,(x,y,z),ry,1,tilt)
PALS['d']=((.20,.30,.36),IV,MA,SF)
def mat_(W,pal=PALS['a'],L_=0):   # a thick mattress on the floor with a row of cushions against the wall
    m=M();D=.78;H=.24;PI_(m,'wool',W,H,D,(0,H/2,0),pal[0],.05,6,.008);strp(m,W-.06,.13,0,H/2,D/2+.004,pal,up=0);n=max(1,round(W/.85));w=W/n
    strp(m,W-.08,D-.30,0,H+.0085,.11,pal,t=.002)
    for i in range(n):cushn(m,w-.02,.46,.17,-W/2+w*(i+.5),H+.235,-D/2+.11,pal,-.16)
    if W>1.5:cushn(m,.30,.20,.52,0,H+.108,.06,(pal[2],IV,pal[3],pal[0]),0,0)
    return m
def arm_(pal=PALS['b']):   # a firm block to lean an elbow on
    m=M();cushn(m,.28,.27,.56,0,.135,0,pal,0,0);return m
# ---- carved wood
def carv(m,w,h,x,y,z,C=WM,D=WD,stud=1):   # a carved panel facing z: a sunk field with a star of petals in a diamond, brass studs at the corners
    o=M();f_(o,'oak',w,h,.006,0,0,.003,D);e=min(w,h)
    for k in range(4):q=M();b_(q,'oak',e*.66,.012,.007,0,e*.33,.008,C,.002);o.merge(q,(0,0,0),0,1,0,pi/4+k*pi/2)
    for i in range(8):a=2*pi*i/8;q=M();S(q,'oak',e*.085,(0,0,0),C,.25,8,.45);p=M();p.merge(q,(0,0,0),0,1,pi/2);o.merge(p,(e*.15*cos(a),e*.15*sin(a),.008),0,1,0,a)
    S(o,'brass',e*.045,(0,0,.008),BZ,.6,10)
    if stud:[S(o,'brass',.009,(sx*(w/2-.022),sy*(h/2-.022),.006),BZ,.6,8) for sx in(-1,1) for sy in(-1,1)]
    m.merge(o,(x,y,z))
def leafc(m,x,y,z,w,h,s,a,C=WM):   # a carved leaf hung at x, opening to s
    d=M();o=M();b_(o,'oak',w,h,.022,w/2,h/2,0,C,.004);n=max(1,round(h/w*.85));p=(h-.07)/n
    for i in range(n):carv(o,w-.07,p-.03,w/2,.035+p*(i+.5),.0115)
    ring(o,'brass',.018,.0035,(w-.030,h/2+.0,.022),BZ,16,pi/2,5)
    if s>0:m.merge(o,(x,y,z),a)
    else:o=M();[None];q=M();b_(q,'oak',w,h,.022,-w/2,h/2,0,C,.004);[carv(q,w-.07,p-.03,-w/2,.035+p*(i+.5),.0115) for i in range(n)];ring(q,'brass',.018,.0035,(-w+.030,h/2,.022),BZ,16,pi/2,5);m.merge(q,(x,y,z),a)
def foot(m,W,D,h,C=WD):   # four plain square feet joined by a cut apron
    for sx in(-1,1):
        for sz in(-1,1):b_(m,'oak',.06,h,.06,sx*(W/2-.035),h/2,sz*(D/2-.035),C,.006)
def box_(m,W,H,D,y0,C=WM):   # a case: sides, back, floor; front and top left open
    for s in(-1,1):b_(m,'oak',.026,H-y0,D,s*(W/2-.013),y0+(H-y0)/2,0,C,.003)
    b_(m,'oak',W-.05,H-y0,.014,0,y0+(H-y0)/2,-D/2+.008,WD,0);b_(m,'oak',W-.05,.024,D-.01,0,y0+.012,0,C,.002)
def low(R=.42,H=.34):   # a low round table: a copper tray on a folding wooden stand
    m=M();L(m,'copper' if 0 else 'brass',[(0,H-.012),(R-.03,H-.012),(R,H+.008),(R-.004,H+.012),(R-.035,H-.006),(0,H-.006)],(0,0,0),CU,60)
    for r in(.10,.22,.33):ring(m,'brass',r,.0022,(0,H-.006,0),(.42,.17,.08),48,0,4)
    for i in range(24):a=2*pi*i/24;S(m,'brass',.007,(.275*cos(a),H-.006,.275*sin(a)),(.74,.40,.22),.4,6)
    for i in range(6):a=2*pi*i/6;c,s=cos(a),sin(a);e=a+2*pi/6*2;rod(m,'oak',(.27*c,0,.27*s),(.27*cos(e),H-.014,.27*sin(e)),.013,WM,8);S(m,'oak',.017,(.27*c,.012,.27*s),WD,.8,8)
    return m
def tab(W=2.0,D=.95,H=.75):   # a dining table with a carved apron
    m=M();b_(m,'oak',W,.036,D,0,H-.018,0,WM,.008);b_(m,'oak',W-.05,.012,D-.05,0,H-.042,0,WD,.004)
    for s in(-1,1):
        b_(m,'oak',W-.20,.115,.026,0,H-.105,s*(D/2-.07),WM,.003);b_(m,'oak',.026,.115,D-.20,s*(W/2-.07),H-.105,0,WM,.003);n=11
        for i in range(n):
            x=(W-.28)*((i+.5)/n-.5);q=M();b_(q,'oak',.062,.062,.008,0,0,0,WL if i%2 else WD,.002);m.merge(q,(x,H-.105,s*(D/2-.056)),0,1,0,pi/4)
        for z in(-1,1):b_(m,'oak',.085,H-.05,.085,s*(W/2-.075),(H-.05)/2,z*(D/2-.075),WM,.008);b_(m,'oak',.10,.05,.10,s*(W/2-.075),.055,z*(D/2-.075),WD,.008);b_(m,'oak',.10,.03,.10,s*(W/2-.075),H-.185,z*(D/2-.075),WD,.006)
    return m
def cha(arm=0):   # a square chair: carved back panel, striped cushion
    m=M();W,D,H,h=(.58,.52,.43,.98) if arm else (.48,.47,.43,.96);o=M();t=-.13
    for s in(-1,1):b_(m,'oak',.046,H+(.22 if arm else -.02),.046,s*(W/2-.025),(H+(.22 if arm else -.02))/2,D/2-.03,WM,.005);b_(m,'oak',.046,H,.046,s*(W/2-.025),H/2,-D/2+.03,WM,.005);b_(o,'oak',.044,h-H,.036,s*(W/2-.025),(h-H)/2,0,WM,.006);S(o,'brass',.014,(s*(W/2-.025),h-H+.008,0),BZ,1.1,10);b_(m,'oak',.022,.05,D-.08,s*(W/2-.025),H-.045,0,WM,.003);b_(m,'oak',.018,.03,D-.08,s*(W/2-.025),.16,0,WM,.003)
    for z in(-D/2+.03,D/2-.03):b_(m,'oak',W-.08,.05,.022,0,H-.045,z,WM,.003)
    b_(m,'oak',W-.02,.018,D-.02,0,H-.010,0,WD,.004);cushn(m,W-.06,.06,D-.07,0,H+.030,.01,PALS['a'],0,0)
    for y in(.10,h-H-.045):b_(o,'oak',W-.07,.05,.026,0,y,0,WM,.005)
    carv(o,W-.13,h-H-.20,0,(.10+h-H-.045)/2,-.005);[b_(o,'oak',.012,h-H-.18,.016,s*(W/2-.062),(.10+h-H-.045)/2,0,WL,.002) for s in(-1,1)]
    if arm:[b_(m,'oak',.060,.024,D+.01,s*(W/2-.020),H+.232,.0,WM,.008) for s in(-1,1)]
    m.merge(o,(0,H,-D/2+.03),0,1,t);return m
def dsk(o=0):   # a writing table with two drawers and a shelf of small arches
    m=M();W,D,H=1.25,.62,.76;b_(m,'oak',W,.032,D,0,H-.016,0,WM,.007);zf=D/2-.035
    for s in(-1,1):
        for z in(-1,1):b_(m,'oak',.062,H-.03,.062,s*(W/2-.045),(H-.03)/2,z*(D/2-.045),WM,.006);b_(m,'oak',.076,.04,.076,s*(W/2-.045),.05,z*(D/2-.045),WD,.006)
        b_(m,'oak',.020,.13,D-.14,s*(W/2-.045),H-.10,0,WM,.002);e=.20 if o and s>0 else 0;q=M();b_(q,'oak',.535,.105,.020,0,0,0,WM,.003);[carv(q,.10,.085,u,0,.010,WL,WD,0) for u in(-.20,.20)];ring(q,'brass',.018,.0035,(0,-.006,.020),BZ,16,pi/2,5);f_(q,'oak',.50,.010,.34,0,-.045,-.18,WD);[f_(q,'oak',.010,.075,.34,u,-.012,-.18,WD) for u in(-.25,.25)] if e else None;m.merge(q,(s*.285,H-.098,zf+e))
    b_(m,'oak',W-.13,.13,.018,0,H-.10,-D/2+.05,WM,.002);b_(m,'oak',W-.13,.016,.026,0,H-.166,zf,WM,.002);b_(m,'oak',.028,.13,.026,0,H-.10,zf,WM,.002)
    for s in(-1,1):b_(m,'oak',.018,.20,.17,s*(W/2-.03),H+.10,-D/2+.10,WM,.004)
    b_(m,'oak',W-.04,.016,.18,0,H+.205,-D/2+.10,WM,.004);b_(m,'oak',W-.07,.19,.010,0,H+.10,-D/2+.025,WD,0);[b_(m,'oak',.012,.19,.16,x,H+.10,-D/2+.10,WM,.002) for x in(-.30,0,.30)]
    if o:b_(m,'paper',.20,.012,.28,.28,H-.120,D/2+.03,(.92,.90,.84),.001)
    return m
def nst(o=0):
    m=M();W,D,H=.46,.38,.58;box_(m,W,H-.02,D,.10);foot(m,W,D,.10);b_(m,'oak',W+.03,.024,D+.03,0,H-.012,0,WM,.007);leafc(m,-W/2+.032,.128,D/2-.014,W-.064,H-.16,1,-1.8 if o else 0)
    if o:b_(m,'oak',W-.06,.012,D-.06,0,.36,-.01,WD,0);b_(m,'paper',.17,.030,.23,-.04,.382,0,MA,.003);b_(m,'paper',.16,.026,.22,-.035,.411,.005,(.86,.62,.20),.003);PI_(m,'cotton',.28,.09,.22,(0,.175,0),IV,.03,4,.01)
    return m
def bed(W=1.60,L_=2.04,BL=MA):   # a low bed with a carved head of three arches
    m=M();H=.30;X=W/2+.045;Z=L_/2+.045;n=3 if W>1.3 else 2;w=(W+.02)/n
    for s in(-1,1):
        b_(m,'oak',.085,1.10,.085,s*X,.55,-Z,WM,.008);b_(m,'oak',.085,.56,.085,s*X,.28,Z,WM,.008);S(m,'brass',.034,(s*X,1.13,-Z),BZ,1.1,14);S(m,'brass',.030,(s*X,.585,Z),BZ,1.1,14);b_(m,'oak',.036,.15,L_,s*X,H-.045,0,WM,.005)
        for z in np.linspace(-L_/2+.2,L_/2-.2,6):q=M();b_(q,'oak',.058,.058,.008,0,0,0,WL,.002);p=M();p.merge(q,(0,0,0),0,1,0,pi/4);m.merge(p,(s*(X+.018),H-.045,z),s*pi/2)
    b_(m,'oak',W+.02,.15,.036,0,H-.045,Z,WM,.005);b_(m,'oak',W+.02,.16,.030,0,.43,Z,WM,.005);[carv(m,.24,.13,u,.43,Z+.014,WL,WD,0) for u in np.linspace(-W/2+.25,W/2-.25,n)]
    b_(m,'oak',W+.02,.62,.022,0,.66,-Z,WD,0);b_(m,'oak',W+.02,.09,.045,0,1.02,-Z,WM,.006);b_(m,'oak',W+.02,.06,.040,0,.40,-Z,WM,.005)
    for i in range(n):
        u=-W/2-.01+w*(i+.5);r=w*.40;[b_(m,'oak',.040,.30,.034,u+e*(w/2-.02),.57,-Z+.006,WM,.004) for e in(-1,1)]
        for k in range(10):a=pi*(k+.5)/10;q=M();b_(q,'oak',pi*(r+.02)/10+.004,.036,.030,0,0,0,WL,.002);m.merge(q,(u+(r+.012)*cos(a),.70+min(1,.25/r)*(r+.012)*sin(a)*.98,-Z+.014),0,1,0,a-pi/2)
        rosett(m,min(.10,w*.22),u,.72,-Z+.012,WL,WM,12)
    PI_(m,'cotton',W,.20,L_-.02,(0,H+.075,0),IV,.06,6,.015);PI_(m,'cotton',W+.075,.055,L_*.72,(0,H+.170,L_*.13),(.90,.87,.80),.024,6,.008);PI_(m,'wool',W+.085,.048,.66,(0,H+.187,L_*.27),BL,.021,6,.008)
    for k,(z,c) in enumerate(((-.27,IV),(-.235,BK),(-.20,SF),(-.03,IV),(0,BK),(.03,IV),(.20,SF),(.235,BK),(.27,IV))):f_(m,'wool',W+.02,.003,.026,0,H+.2135,L_*.27+z,c)
    for s in((-1,1) if W>1.3 else(0,)):q=M();PI_(q,'cotton',.66,.42,.15,(0,0,0),(.90,.87,.80),.06,6,.03);m.merge(q,(s*.39,H+.33,-L_/2+.16),0,1,-.32);cushn(m,.44,.28,.12,s*.34,H+.31,-L_/2+.37,PALS['b' if s>0 else 'c'],-.45)
    return m
def war(o=0):
    m=M();W,D,H=1.34,.60,2.04;box_(m,W,H-.10,D-.04,.12);foot(m,W,D-.04,.12);b_(m,'oak',W+.05,.05,D+.03,0,H-.085,.01,WM,.010);b_(m,'oak',W+.01,.045,D,0,H-.038,0,WD,.006);b_(m,'oak',W+.06,.016,D+.05,0,H-.008,.01,WM,.005);zf=D/2-.030
    for i in range(12):q=M();b_(q,'oak',.062,.062,.008,0,0,0,WL,.002);m.merge(q,((W-.10)*((i+.5)/12-.5),H-.165,zf+.006),0,1,0,pi/4)
    b_(m,'oak',W-.05,.11,.020,0,H-.165,zf-.008,WM,.002);w=(W-.062)/2;h=H-.235-.147
    for s in(-1,1):leafc(m,s*(W/2-.030),.147,zf,w-.002,h,-s,s*1.85 if o else 0)
    if o:
        b_(m,'oak',W-.06,.016,D-.10,0,1.58,-.02,WD,0);rod(m,'brass',(-W/2+.03,1.48,-.02),(W/2-.03,1.48,-.02),.011,BZ,10)
        for i,c in enumerate((IV,MA,OL,(.9,.88,.82),IN_,SF,IV)):x=-.48+.13*i;PI_(m,'cotton',.030,1.02 if i%2 else .80,.42,(x,1.42-(.51 if i%2 else .40),-.02),c,.014,3,.004);T(m,'black',[(x,1.42,-.02),(x,1.47,-.02),(x,1.502,-.02)],.003,6,FE)
        for i,c in enumerate((MA,IV,OL,IV)):PI_(m,'wool',.46,.070,.38,(.33,1.625+.068*i,-.02),c,.026,4,.008)
        coil(m,[(.01,0),(.15,0),(.17,.05),(.155,.13)],(-.32,1.590,-.02),lambda t,s:SF if int(t*12)%2 else MA)
    return m
def chs(o=0):   # a long chest with rows of brass studs; the lid lifts
    m=M();W,D,H=1.14,.52,.58;y0=.10;box_(m,W,H-.05,D,y0,WD);foot(m,W,D,y0,WD);b_(m,'oak',W-.01,H-.05-y0,.012,0,y0+(H-.05-y0)/2,D/2-.018,WD,.0);[f_(m,'oak',(W-.01)/12+.0004,(H-.05-y0)/5+.0004,.012,-(W-.01)/2+(W-.01)*(i+.5)/12,y0+(H-.05-y0)*(j+.5)/5,D/2-.006,WD) for i in range(12) for j in range(5)];z=D/2+.001
    for y in(y0+.035,H-.085):[S(m,'brass',.010,(x,y,z),BZ,.6,7) for x in np.linspace(-W/2+.04,W/2-.04,25)]
    for s in(-1,1):[S(m,'brass',.010,(s*(W/2-.04),y,z),BZ,.6,7) for y in np.linspace(y0+.08,H-.13,7)]
    for u in(-.33,0,.33):
        for r,n in((.095,14),(.050,8)):[S(m,'brass',.0085,(u+r*cos(2*pi*i/n),y0+.215+r*sin(2*pi*i/n),z),BZ,.6,7) for i in range(n)]
        S(m,'brass',.016,(u,y0+.215,z),BZ,.5,10)
    l=M();b_(l,'oak',W+.03,.045,D+.03,0,.0225,D/2,WD,.008);[S(l,'brass',.009,(x,.022,D+.016),BZ,.6,7) for x in np.linspace(-W/2+.05,W/2-.05,17)];[b_(l,'brass',.045,.006,D-.04,x,.047,D/2,BZ,.001) for x in(-.40,.40)];m.merge(l,(0,H-.05,-D/2),0,1,-1.25 if o else 0);b_(m,'brass',.07,.09,.006,0,H-.085,z+.002,BZ,.003);ring(m,'brass',.022,.004,(0,H-.12,z+.010),BZ,16,pi/2,5)
    if o:
        for i,(x,c) in enumerate(((-.36,MA),(0,IV),(.36,OL))):PI_(m,'wool',.33,.10,.40,(x,y0+.075,0),c,.04,4,.012);PI_(m,'wool',.32,.09,.39,(x,y0+.17,0),(IV,SF,IV)[i],.036,4,.012);PI_(m,'cotton',.31,.08,.38,(x,y0+.255,0),(IN_,IV,MA)[i],.034,4,.010)
    return m
# ---- white gypsum on the wall. origin: wall, middle
def arch_(m,w,h,x,y,z,d=.02,C=GY_,mat='plast'):   # an arched opening's rim
    r=w/2;ys=y+h-r
    for s in(-1,1):b_(m,mat,.022,h-r,d,x+s*(r+.011),y+(h-r)/2,z,C,.003)
    for k in range(12):a=pi*(k+.5)/12;q=M();b_(q,mat,pi*(r+.022)/12+.003,.022,d,0,0,0,C,.002);m.merge(q,(x+(r+.011)*cos(a),ys+(r+.011)*sin(a),z),0,1,0,a-pi/2)
def nic(n=3,W=1.44,H=.86):   # a set of arched niches with shelves, built out from the wall in gypsum
    m=M();D=.19;w=W/n;P='paint'
    b_(m,P,W,H,.012,0,0,.006,(.78,.73,.64),0)
    for y in(-H/2+.016,0,H/2-.016):b_(m,P,W+.02,.032,D,0,y,D/2,GY_,.006)
    for i in range(n+1):b_(m,P,.040,H-.03,D-.02,-W/2+.01+(W-.02)*i/n,0,D/2-.01,GY_,.005)
    for j in(0,1):
        for i in range(n):
            x=-W/2+.01+(W-.02)*(i+.5)/n;y0=-H/2+.032+j*(H/2-.008);h=H/2-.046;v=(W-.02)/n-.040;r=v/2;ys=y0+h-min(r,h*.55);f=min(r,h*.55)
            V=[];F=[];z=D-.022;N=14   # the corners above the arch
            for k in range(N+1):u=-r+2*r*k/N;V+=[(x+u,ys+f*sqrt(max(0,1-(u/r)**2)),z),(x+u,y0+h+.004,z)]
            for k in range(N):a=2*k;F+=[(a,a+2,a+3),(a,a+3,a+1)]
            V=np.array(V);F=np.array(F);m.add(P,V,np.r_[F,F[:,::-1]],V[:,:2],np.tile(GY_,(len(V),1)))
    k=round(W/.085)
    for i in range(k):q=M();b_(q,P,.042,.042,.006,0,0,0,(.70,.63,.52),.001);m.merge(q,(-W/2+W*(i+.5)/k,0,D+.0005),0,1,0,pi/4)
    for i in range(round(W/.16)):
        x=-W/2+W*(i+.5)/round(W/.16);q=M();b_(q,P,.060,.060,.05,0,0,0,GY_,.003);m.merge(q,(x,H/2+.008,.030),0,1,0,pi/4)
    return m
def shl():   # one long gypsum shelf on small curved brackets, with a zigzag edge
    m=M();W,D=1.50,.20;P='paint';b_(m,P,W,.034,D,0,.0,D/2,GY_,.006);b_(m,P,W,.085,.014,0,-.055,.007,GY_,.003)
    for i in range(30):q=M();b_(q,P,.040,.010,.005,0,0,0,(.68,.60,.49),.001);m.merge(q,(-W/2+W*(i+.5)/30,0,D+.0015),0,1,0,.7 if i%2 else -.7)
    for x in(-.62,-.21,.21,.62):
        for k in range(5):b_(m,P,.045,.022,.145-.026*k,x,-.028-.020*k,(.145-.026*k)/2,GY_,.004)
    return m
def pq(al,m,P,C,z):   # a pane of colored glass, both sides
    V=np.array([(x,y,z) for x,y in P]);F=np.array([(0,i,i+1) for i in range(1,len(P)-1)]);ar=sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P)));m.add('clear' if al else 'glow',V,F if ar>0 else F[:,::-1],V[:,:2],np.tile(C,(len(P),1)))
def qam(r=.42):   # a half round of white tracery with colored panes, lit softly from behind, for a wall. origin: wall, middle
    m=M();P='paint';y0=-r/2;z=.030;p=lambda a,e:(e*cos(a),y0+e*sin(a));n=8
    def rd(a,b,w=.014,d=.030):
        L_=hypot(b[0]-a[0],b[1]-a[1]);q=M();b_(q,P,L_+w*.6,w,d,0,0,0,GY_,.002);m.merge(q,((a[0]+b[0])/2,(a[1]+b[1])/2,z),0,1,0,atan2(b[1]-a[1],b[0]-a[0]))
    L_=[p(pi*k/28,r) for k in range(29)];V=np.array([(x,y,.008) for x,y in L_+[(0,y0)]]);F=np.array([(29-1+1,k,k+1) for k in range(28)]);m.add(P,V,np.r_[F,F[:,::-1]],V[:,:2],np.tile((.80,.75,.66),(30,1)))
    R0,Ra,Rb=r*.20,r*.58,r*.72
    for i in range(n):
        a,b=pi*i/n,pi*(i+1)/n;c=(a+b)/2;h=(b-a)/2;E_=(SB,SA,SR_,SG)[i%4] if i<4 else (SB,SA,SR_,SG)[(7-i)%4];pe=[p(c,R0+.01),p(c-h*.6,Ra*.72),p(c-h*.5,Ra*.95),p(c,Rb),p(c+h*.5,Ra*.95),p(c+h*.6,Ra*.72)]
        pq(0,m,pe,E_,z-.006);[rd(pe[k],pe[(k+1)%6],.010,.020) for k in range(6)];pq(0,m,[p(a,Rb),p(a,r*.95),p(c,r*.95),p(c,Rb)],(SR_,SA)[i%2],z-.006);pq(0,m,[p(c,Rb),p(c,r*.95),p(b,r*.95),p(b,Rb)],(SB,SG)[i%2],z-.006);pq(0,m,[(0,y0),p(a,R0),p(b,R0)],SA,z-.006)
        rd(p(a,R0),p(a,r)) if i else None;rd(p(c,Rb),p(c,r),.010,.020);rd(p(a,R0),p(b,R0));rd(p(a,Rb),p(c,Rb),.012,.024);rd(p(c,Rb),p(b,Rb),.012,.024)
    for k in range(20):rd(p(pi*k/20,r*.985),p(pi*(k+1)/20,r*.985),.034,.050)
    b_(m,P,2*r+.10,.045,.065,0,y0-.018,.032,GY_,.006);return m
# ---- kitchen
def kitu(k,o=0):   # a bench of white gypsum with a stone top and plank doors
    m=M();W,H,D=.90,.90,.60;PW=(.82,.77,.68);SG_=(.42,.40,.37);zf=D/2-.030
    for s in(-1,1):b_(m,'paint',.055,H-.045,D-.02,s*(W/2-.0275),(H-.045)/2,-.01,PW,.006)
    b_(m,'paint',W-.10,.10,D-.06,0,.05,-.02,PW,0);b_(m,'paint',W-.10,H-.05,.012,0,(H-.05)/2,-D/2+.008,PW,0);b_(m,'paint',W-.10,.10,.040,0,H-.095,zf,PW,.004);w=(W-.118)/2
    for i in range(9):q=M();b_(q,'paint',.045,.045,.006,0,0,0,(.58,.24,.16),.001);m.merge(q,((W-.16)*((i+.5)/9-.5),H-.095,zf+.021),0,1,0,pi/4)
    if k==0:b_(m,'limest',W,.045,D,0,H-.0225,0,SG_,.006)
    else:
        a,b=.27,.18;zb=.04;_sb(m,'limest',a,b,zb,H,.20,(.62,.59,.53))
        for x0,x1,z0,z1 in((-W/2,-a,-D/2,D/2),(a,W/2,-D/2,D/2),(-a,a,-D/2,zb-b),(-a,a,zb+b,D/2)):b_(m,'limest',x1-x0,.045,z1-z0,(x0+x1)/2,H-.0225,(z0+z1)/2,SG_,0)
        z=-D/2+.065
        for s in(-1,1):cy(m,'brass',.018,.045,(s*.085,H-.002,z),BZ,n=16);rod(m,'brass',(s*.085-.034,H+.050,z),(s*.085+.034,H+.050,z),.007,BZ,8)
        cy(m,'brass',.023,.03,(0,H-.002,z),BZ,n=18);T(m,'brass',[(0,H+.02,z),(0,H+.17,z),(0,H+.22,z+.05),(0,H+.215,z+.14),(0,H+.180,z+.165)],.0110,9,BZ)
    for s in(-1,1):leafc(m,s*(W/2-.057),.108,zf+.006,w,H-.262,-s,s*1.8 if o else 0)
    if o:
        if k==0:b_(m,'oak',W-.12,.016,D-.10,0,.42,-.02,WL,0);[jar1(m,-.26+.18*i,.428,-.03,.10+.02*(i%2),c) for i,c in enumerate((CY,(.72,.60,.42),CY,(.36,.20,.13)))];[L(m,'ceramic',[(0,0),(.05,0),(.11,.045),(.105,.047),(.048,.010),(0,.010)],(-.20,.110+.020*i,-.03),(IV,(.20,.42,.40),IV,SF)[i],26) for i in range(4)];L(m,'limest',[(0,0),(.08,0),(.13,.04),(.14,.12),(.125,.12),(.115,.05),(0,.03)],(.19,.108,-.03),(.13,.12,.12),30)
        else:T(m,'plas',[(0,.68,.04),(0,.48,.04),(.03,.40,-.02),(0,.38,-.14),(0,.38,-.27)],.020,8,(.86,.86,.84));cy(m,'limest',.12,.22,(-.24,.108,-.05),CY,n=26)
    return m
def jar1(m,x,y,z,h,C):L(m,'matte',[(0,0),(.28*h,0),(.42*h,.28*h),(.44*h,.50*h),(.30*h,.78*h),(.24*h,.84*h),(.28*h,.96*h),(.25*h,h),(.20*h,.94*h),(0,.90*h)],(x,y,z),C,24)
def tan():   # a clay bread oven set in a white gypsum bench, with an opening for the fire below
    m=M();W,D,H=1.10,.86,.86;P='paint';PW=(.82,.77,.68);R=.29;r=.235;z0=.02
    for s in(-1,1):b_(m,P,(W-.34)/2,H-.04,D,s*(.17+(W-.34)/4),(H-.04)/2,0,PW,.012)
    b_(m,P,.36,H-.04-.40,D,0,.40+(H-.44)/2,0,PW,0);b_(m,P,.36,.40,D-.45,0,.20,-.225,(.16,.13,.11),0);b_(m,P,.36,.03,.46,0,.015,D/2-.23,(.30,.27,.24),0)
    for x0,x1,a,b in((-W/2,-R,-D/2,D/2),(R,W/2,-D/2,D/2),(-R,R,-D/2,z0-R),(-R,R,z0+R,D/2)):b_(m,P,x1-x0,.04,b-a,(x0+x1)/2,H-.02,(a+b)/2,PW,0)
    for k in range(24):   # the corners between the round mouth and the square
        a,b=2*pi*k/24,2*pi*(k+1)/24;q=lambda t:R/max(abs(cos(t)),abs(sin(t)));V=np.array([(r*cos(a),H-.002,z0+r*sin(a)),(q(a)*cos(a),H-.002,z0+q(a)*sin(a)),(q(b)*cos(b),H-.002,z0+q(b)*sin(b)),(r*cos(b),H-.002,z0+r*sin(b))]);F=np.array([(0,2,1),(0,3,2)]);F=F if np.cross(V[F[0][1]]-V[0],V[F[0][2]]-V[0])[1]>0 else F[:,::-1];m.add(P,V,F,V[:,[0,2]],np.tile(PW,(4,1)))
    L(m,'matte',[(r+.035,-.004),(r+.030,.040),(r+.004,.052),(r-.012,.040),(r+.012,-.12),(r+.022,-.28),(r-.03,-.44),(.05,-.46),(0,-.46)],(0,H,z0),(.55,.33,.20),44);L(m,'glow',[(r-.05,-.415),(.02,-.40),(0,-.40)],(0,H,z0),(1,.36,.08),24)
    for i in range(7):a=i*2.1;S(m,'matte',.045,(.11*cos(a),H-.40,z0+.11*sin(a)),(.05,.04,.04),.7,8)
    arch_(m,.30,.38,0,.02,D/2+.006,.018,(.58,.24,.16),P);[rod(m,'oak',(-.10+.05*i,.05+.03*(i%2),.16),(-.08+.045*i,.06+.03*(i%2),.40),.018,WL,7) for i in range(4)]
    L(m,'rattan',[(0,0),(.13,0),(.15,.02),(.14,.05),(.06,.065),(0,.065)],(.40,H,.10),(.80,.66,.40),30);[L(m,'matte',[(0,0),(.125,0),(.13,.006),(.10,.014),(0,.012)],(-.40,H+.012*i,.16),((.86,.68,.42),(.80,.58,.32))[i%2],30) for i in range(4)];return m
def jar(k=0):   # a tall clay jar for cool water on a wooden stand, or a fat one for grain
    m=M()
    if k:L(m,'matte',[(0,0),(.17,0),(.27,.16),(.31,.38),(.27,.60),(.19,.72),(.20,.78),(.175,.78),(.165,.72),(0,.70)],(0,0,0),CY,44);[ring(m,'matte',r,.008,(0,y,0),(.66,.42,.26),44,0,6) for y,r in((.50,.296),(.56,.283))];[T(m,'matte',[(.30*c,.46,.30*s),(.345*c,.50,.345*s),(.335*c,.58,.335*s),(.27*c,.60,.27*s)],.014,8,CY) for c,s in((1,0),(-1,0))];L(m,'oak',[(0,0),(.195,0),(.20,.012),(.19,.022),(0,.022)],(0,.78,0),WM,30);S(m,'oak',.025,(0,.812,0),WD,1,10)
    else:
        for i in range(3):a=2*pi*i/3+.5;rod(m,'oak',(.23*cos(a),0,.23*sin(a)),(.17*cos(a),.46,.17*sin(a)),.018,WM,8)
        ring(m,'oak',.175,.016,(0,.44,0),WM,36,0,7);ring(m,'oak',.205,.012,(0,.18,0),WM,36,0,7);L(m,'matte',[(0,0),(.05,.005),(.16,.14),(.205,.30),(.18,.44),(.085,.56),(.065,.64),(.085,.70),(.072,.70),(.052,.64),(0,.60)],(0,.22,0),(.62,.40,.25),40);[ring(m,'matte',r,.006,(0,y,0),(.40,.20,.12),40,0,5) for y,r in((.62,.192),(.65,.180))];L(m,'ceramic',[(0,0),(.03,0),(.04,.05),(.037,.05),(.028,.006),(0,.006)],(0,.92,0),IV,20)
    return m
def hon():   # honey: three glass jars and a piece of comb on a plate
    m=M()
    for x,z,h,c in((-.11,-.03,.17,(.82,.40,.04)),(.02,-.06,.14,(.62,.22,.03)),(.13,-.01,.11,(.93,.60,.12))):cy(m,'clear',.045,h,(x,0,z),c,24);cy(m,'matte',.041,h-.03,(x,.006,z),c,20);cy(m,'cotton',.047,.014,(x,h,z),(IV,MA,OL)[round(h*33)%3],20)
    L(m,'ceramic',[(0,0),(.05,0),(.09,.012),(.087,.016),(.048,.006),(0,.006)],(0,0,.10),IV,30);b_(m,'matte',.075,.030,.050,0,.022,.10,(.88,.56,.12),.004);[S(m,'matte',.0075,(-.030+.012*i+.006*(j%2),.038,.082+.011*j),(.66,.34,.05),.3,6) for i in range(6) for j in range(4)];return m
def sal():   # a hot stone bowl of stew with flat bread beside it
    m=M();L(m,'limest',[(0,0),(.09,0),(.115,.02),(.135,.085),(.127,.088),(.108,.03),(0,.02)],(-.12,0,0),(.12,.115,.11),40);L(m,'matte',[(0,.070),(.118,.070),(0,.0705)],(-.12,0,0),(.42,.17,.06),30);r=np.random.default_rng(6)
    for i in range(26):a,e=r.random()*6.3,.10*sqrt(r.random());S(m,'matte',.010+.006*r.random(),(-.12+e*cos(a),.072,e*sin(a)),[(.60,.10,.05),(.30,.42,.12),(.80,.62,.34),(.34,.16,.08)][i%4],.6,7)
    for i in range(9):a=i*2.4;S(m,'matte',.022*(1-.04*i)+.006,(-.12+.022*cos(a)*i**.5,.083+.002*i,.022*sin(a)*i**.5),(.66,.74,.42),.5,8)
    for i in range(3):L(m,'matte',[(0,0),(.145,0),(.15,.005),(.13,.012),(.05,.010),(0,.012)],(.20,.012*i,.01*i),((.90,.74,.48),(.84,.64,.36),(.92,.78,.54))[i],36)
    [S(m,'matte',.012,(.20+.10*r.random()*cos(i),.0375,.02+.10*r.random()*sin(i)),(.58,.32,.12),.25,7) for i in range(12)];return m
def bin_():   # a round honey cake of thin layers, with one piece lifted
    m=M();L(m,'ceramic',[(0,0),(.12,0),(.205,.016),(.20,.021),(.118,.007),(0,.007)],(0,0,0),(.20,.42,.40),44);A=np.linspace(.35,2*pi-.35,40);n=9
    for k in range(n):
        y=.008+.0062*k;R=.150-.0016*((k*5)%4);c=((.90,.66,.30),(.78,.48,.16))[k%2];V=[(0,y,0),(0,y+.0056,0)]
        for a in A:V+=[(R*cos(a),y,R*sin(a)),(R*cos(a),y+.0056,R*sin(a))]
        F=[];N=len(A)
        for i in range(N-1):a=2+2*i;F+=[(1,a+3,a+1),(a,a+1,a+3),(a,a+3,a+2)]
        for a,s in((2,1),(2+2*(N-1),0)):F+=[(0,1,a+1),(0,a+1,a)] if s else [(0,a+1,1),(0,a,a+1)]
        V=np.array(V,float);m.add('matte',V,np.array(F),V[:,[0,2]]*3,np.tile(c,(len(V),1)))
    r=np.random.default_rng(2);[S(m,'matte',.0045,(e*cos(a),.0655,e*sin(a)),(.06,.05,.05),.6,6) for a,e in zip(r.random(40)*5.5+.4,.13*np.sqrt(r.random(40)))];return m
def cof():   # a brass coffee pot and small cups on a round tray
    m=M();L(m,'brass',[(0,0),(.17,0),(.19,.014),(.186,.018),(.168,.006),(0,.006)],(0,0,0),CU,48);L(m,'brass',[(0,0),(.052,0),(.066,.035),(.060,.075),(.032,.115),(.026,.150),(.034,.172),(.030,.172),(0,.168)],(-.05,.006,-.03),BZ,32);L(m,'brass',[(.034,0),(.030,.012),(.010,.030),(.010,.040),(0,.046)],(-.05,.178,-.03),BZ,24);T(m,'brass',[(-.105,.060,-.03),(-.135,.095,-.03),(-.150,.145,-.03)],.008,8,BZ);T(m,'brass',[(-.022,.155,-.03),(.030,.155,-.03),(.040,.105,-.03),(.006,.065,-.03)],.006,8,BZ)
    for x,z in((.09,-.04),(.06,.07),(-.05,.09),(.13,.04)):cup(m,x,.006,z)
    return m
# ---- music
def qan():   # a qanbus: a small lute cut from one piece of wood, its belly covered with skin, resting on a stand
    m=M();o=M();N=22;V=[];F=[];C=[]
    prof=[(-.27,.0),(-.25,.055),(-.20,.092),(-.13,.105),(-.05,.088),(.03,.058),(.11,.036),(.20,.026),(.30,.023),(.36,.022)]
    for s_ in range(len(prof)):
        z,w=prof[s_];d=max(w*.92,.016)
        for k in range(N+1):a=pi*k/N;V.append((w*cos(a),-d*sin(a),-z))
    for i in range(len(prof)-1):
        for k in range(N):a=i*(N+1)+k;F+=[(a,a+1,a+N+2),(a,a+N+2,a+N+1)]
    V=np.array(V);F=np.array(F);p=V[F];nn=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]);ce=p.mean(1);F[(nn[:,1]*(ce[:,1]+.0)+nn[:,0]*ce[:,0])<0]=F[(nn[:,1]*ce[:,1]+nn[:,0]*ce[:,0])<0][:,::-1];o.add('oak',V,F,V[:,[0,2]]*4,np.tile((.40,.19,.07),(len(V),1)))
    T2=[(w,z) for z,w in prof];W_=[(w,.001,-z) for w,z in T2]+[(-w,.001,-z) for w,z in T2[::-1]]
    def flat_(P,y,c,mt):V=np.array([(a,y,b) for a,b in P]);c0=V.mean(0);V=np.r_[[c0],V];n=len(P);G=np.array([(0,1+i,1+(i+1)%n) for i in range(n)]);o.add(mt,V,np.r_[G,G[:,::-1]],V[:,[0,2]]*4,np.tile(c,(len(V),1)))
    sk=[(w*.97,-z) for w,z in T2[:6]]+[(-w*.97,-z) for w,z in T2[:6][::-1]];flat_(sk,.002,(.84,.74,.54),'matte');nk=[(w,-z) for w,z in T2[5:]]+[(-w,-z) for w,z in T2[5:][::-1]];flat_(nk,.0015,(.30,.14,.05),'oak')
    b_(o,'oak',.060,.010,.010,0,.006,.19,WD,.002);h=M();b_(h,'oak',.040,.016,.13,0,0,-.065,(.34,.16,.06),.004);[rod(h,'oak',(s*.018,0,-.03-.028*i),(s*.050,0,-.03-.028*i),.0045,WL,7) for i in range(4) for s in((-1,) if i%2 else (1,))];o.merge(h,(0,-.004,-.36),0,1,.9) 
    for i in range(7):x=-.016+.0053*i;rod(o,'cotton',(x,.011,.19),(x*.75,.006,-.355),.0007,(.94,.90,.78),4)
    for s in(-1,1):S(o,'matte',.010,(s*.045,.003,.075),(.18,.10,.05),.15,10)
    m.merge(o,(0,.34,-.005),0,1,pi/2-.20);b_(m,'oak',.24,.018,.20,0,.009,.0,WD,.006)
    for s in(-1,1):b_(m,'oak',.022,.10,.024,s*.055,.060,.075,WM,.004);rod(m,'oak',(s*.07,.015,-.07),(s*.022,.48,-.085),.009,WM,8)
    rod(m,'oak',(-.03,.47,-.085),(.03,.47,-.085),.009,WM,8);return m
def sahn():   # the singing tray: a thin copper plate on a cushion
    m=M();cushn(m,.40,.11,.40,0,.055,0,PALS['a'],0,0);o=M();L(o,'brass',[(0,0),(.15,0),(.175,.010),(.19,.026),(.187,.029),(.172,.014),(.148,.004),(0,.004)],(0,0,0),CU,56);[ring(o,'brass',r,.0018,(0,.005,0),(.42,.17,.08),44,0,4) for r in(.05,.10,.14)];[S(o,'brass',.0045,(.12*cos(a),.005,.12*sin(a)),(.76,.42,.24),.4,6) for a in np.linspace(0,2*pi,21)[:-1]];m.merge(o,(0,.135,0),0,1,.10);return m
def sil():   # strings of silver beads and amber on a small carved stand
    m=M();b_(m,'oak',.34,.022,.16,0,.011,0,WD,.006);AG=(.70,.70,.69)
    for s in(-1,1):b_(m,'oak',.022,.34,.022,s*.145,.18,-.02,WM,.005)
    b_(m,'oak',.36,.026,.030,0,.355,-.02,WM,.006);[S(m,'brass',.012,(s*.185,.355,-.02),BZ,1,10) for s in(-1,1)]
    for j,(x,w,h,mt) in enumerate(((-.075,.050,.20,0),(.045,.075,.25,1),(.105,.030,.14,2))):
        for k in range(23):
            a=pi*k/22;q=(x-w*cos(a),.345-h*sin(a)**.8,.000);big=k in(11,7,15);S(m,'silver' if 0 else 'steel',.0062*(1.7 if big else 1),q,(.80,.36,.06) if (mt==1 and k%4==1) else (.40,.05,.04) if (mt==2 and k%3==1) else AG,1,8)
        o=M();L(o,'steel',[(0,0),(.020,0),(.022,.003),(.010,.006),(0,.007)],(0,0,0),AG,20);[S(o,'steel',.0035,(.016*cos(a),.004,.016*sin(a)),AG,1,6) for a in np.linspace(0,2*pi,11)[:-1]];m.merge(o,(x,.345-h-.026,-.002),0,1,pi/2) if j<2 else None
    return m
def bsk():   # a coiled bread basket with a pointed lid in strong colors
    m=M();pal=(MA,SF,OL,BK,IV)
    coil(m,[(.01,0),(.14,0),(.19,.05),(.205,.12),(.20,.135)],(0,0,0),lambda t,s:IV if s<.3 else pal[int(t*16)%2*1+(0 if s<.65 else 2)]);coil(m,[(.212,0),(.20,.03),(.12,.11),(.035,.165),(.012,.175)],(0,.130,0),lambda t,s:pal[(int(t*12+s*5))%4]);S(m,'rattan',.020,(0,.312,0),MA,1.2,10);return m
def rug(w=1.5,l=2.3):   # a flat woven rug in broad undyed and brown stripes
    m=M();pal=((.78,.70,.55),(.20,.12,.075),(.52,.33,.18),(.78,.70,.55),(.40,.10,.06),(.78,.70,.55),(.20,.12,.075),(.62,.40,.14));B=[.16,.05,.10,.03,.07,.03,.05,.02];z=-l/2;k=0;tot=l
    while z<l/2-.001:
        d=min(B[k%8]*1.5,l/2-z);f_(m,'wool',w,.010,d,0,.005,z+d/2,pal[k%8])
        if k%8==2:
            n=round(w/.10)
            for i in range(n):V=np.array([(-w/2+w*(i+.5)/n-.032,.0106,z+d/2),(-w/2+w*(i+.5)/n,.0106,z+d*.15),(-w/2+w*(i+.5)/n+.032,.0106,z+d/2),(-w/2+w*(i+.5)/n,.0106,z+d*.85)]);m.add('wool',V,np.array([(0,2,1),(0,3,2)]),V[:,[0,2]],np.tile((.78,.70,.55),(4,1)))
        z+=d;k+=1
    for s in(-1,1):[f_(m,'wool',.006,.003,.05,-w/2+w*(i+.5)/40,.003,s*(l/2+.025),(.74,.66,.50)) for i in range(40)]
    return m
def gam():   # marbles and the two-stick game: a bag of glass balls, two sticks, two stones
    m=M();L(m,'cotton',[(0,0),(.05,0),(.072,.03),(.065,.075),(.030,.098),(.040,.118),(.036,.118),(.024,.098),(0,.095)],(-.10,0,-.04),MA,30);ring(m,'cotton',.030,.005,(-.10,.098,-.04),SF,20,0,5);r=np.random.default_rng(9)
    for i in range(14):S(m,'ceramic',.0085 if i else .013,(-.02+.15*r.random(),.0085 if i else .013,-.07+.15*r.random()),[(.10,.34,.70),(.10,.50,.26),(.80,.56,.10),(.70,.12,.10),(.88,.88,.84)][i%5],1,10)
    rod(m,'oak',(-.15,.010,.10),(.15,.010,.13),.010,WL,8);rod(m,'oak',(-.13,.010,.15),(.16,.010,.16),.010,WM,8);S(m,'limest',.022,(.15,.014,-.10),(.44,.41,.37),.65,10);S(m,'limest',.019,(.19,.012,-.06),(.52,.48,.42),.7,10);return m
def scr():   # a folding screen of wooden lattice
    m=M();w=.52;h=1.72
    for i,a in((0,.42),(1,-.42),(2,.42)):
        o=M()
        for s in(-1,1):b_(o,'oak',.045,h-.03,.026,s*(w/2-.0225),.03+(h-.03)/2,0,WM,.004)
        for y in(.09,.56,h-.03):b_(o,'oak',w-.08,.055,.024,0,y,0,WM,.004)
        carv(o,w-.10,.40,0,.325,.004);b_(o,'oak',w-.09,.40,.008,0,.325,-.004,WD,0)
        for k in range(8):b_(o,'oak',.009,h-.66,.009,-w/2+.045+(w-.09)*(k+.5)/8,.575+(h-.64)/2,0,WL,.001)
        for k in range(18):b_(o,'oak',w-.09,.009,.008,0,.60+(h-.67)*(k+.5)/18,.004,WL,.001)
        for k in range(8):
            for j in range(18):S(o,'oak',.0105,(-w/2+.045+(w-.09)*(k+.5)/8,.60+(h-.67)*(j+.5)/18,.002),WL,1,5) if (k+j)%2 else None
        m.merge(o,((i-1)*w*cos(.42),0,0),a)
    return m
# ---- lamps
def gls(m,w,h,x,y,z,ry,mir=0):   # a side of a lantern: small colored panes in brass strips
    o=M();c=(SR_,SA,SB,SG,SA,SR_,SB,SA,SG)
    for i in range(3):
        for j in range(3):
            P=[((i-1.5)*w/3+.004,(j)*h/3+.004),((i-.5)*w/3-.004,j*h/3+.004),((i-.5)*w/3-.004,(j+1)*h/3-.004),((i-1.5)*w/3+.004,(j+1)*h/3-.004)];pq(0,o,P,c[(i*3+j*2)%9] if (i,j)!=(1,1) else LG,0)
    for k in range(4):b_(o,'brass',w+.006,.006,.006,0,k*h/3,0,BZ,0);b_(o,'brass',.006,h,.006,(k-1.5)*w/3,h/2,0,BZ,0)
    m.merge(o,(x,y,z),ry)
def lant(m,y,W,H,x=0,z=0):
    for q in range(4):gls(m,W,H,x+W/2*sin(q*pi/2),y,z+W/2*cos(q*pi/2),q*pi/2)
    for a in(-1,1):
        for b in(-1,1):b_(m,'brass',.014,H+.02,.014,x+a*W/2,y+H/2,z+b*W/2,BZ,.002)
    b_(m,'brass',W+.03,.012,W+.03,x,y-.006,z,BZ,.002);b_(m,'brass',W+.04,.012,W+.04,x,y+H+.006,z,BZ,.002);L(m,'brass',[(W*.60,0),(W*.44,.045),(W*.20,.085),(W*.10,.10),(W*.13,.118),(0,.14)],(x,y+H+.010,z),BZ,24);S(m,'brass',.018,(x,y-.024,z),BZ,1.1,10);S(m,'glow',.04,(x,y+H*.45,z),LG,1.2,12)
def lan():
    m=M();L(m,'brass',[(0,-.02),(.045,-.02),(.05,0),(0,0)],(0,0,0),BZ,22);rod(m,'brass',(0,-.02,0),(0,-.28,0),.005,BZ,7);lant(m,-.68,.24,.30);return m
def chd():   # a wide hoop of brass with eight small colored lanterns
    m=M();L(m,'brass',[(0,-.02),(.055,-.02),(.06,0),(0,0)],(0,0,0),BZ,22);R=.34;y=-.52;ring(m,'brass',R,.010,(0,y,0),BZ,60,0,7);ring(m,'brass',R-.05,.005,(0,y,0),BZ,56,0,6)
    for i in range(4):a=pi*i/2+.4;rod(m,'brass',(.02*cos(a),-.02,.02*sin(a)),(R*cos(a),y,R*sin(a)),.0035,BZ,6)
    for i in range(8):
        a=2*pi*i/8;x,z=R*cos(a),R*sin(a);rod(m,'brass',(x,y,z),(x,y-.045,z),.003,BZ,6);L(m,'brass',[(0,0),(.018,-.004),(.036,-.022),(.034,-.026),(0,-.018)][::-1],(x,y-.045,z),BZ,16);L(m,'glow',[(.030,0),(.040,-.045),(.028,-.090),(0,-.098)][::-1],(x,y-.065,z),LG,16);ring(m,'brass',.040,.0028,(x,y-.110,z),BZ,18,0,5);S(m,'ceramic',.009,(x,y-.172,z),(SR_,SB,SA,SG)[i%4],1.3,8)
    return m
def cei():   # a flush lamp: a thin stone bowl in a brass ring
    m=M();L(m,'brass',[(0,-.018),(.205,-.018),(.215,-.010),(.215,0),(0,0)],(0,0,0),BZ,44);L(m,'glow',[(0,-.115),(.06,-.109),(.12,-.088),(.165,-.050),(.180,-.018)],(0,0,0),(1,.84,.60),40);[S(m,'brass',.010,(.205*cos(a),-.022,.205*sin(a)),BZ,1,7) for a in np.linspace(0,2*pi,17)[:-1]];S(m,'brass',.014,(0,-.120,0),BZ,1,10);return m
def sco():   # a wall lamp: a disc of thin pale stone in a white gypsum rim. origin: wall, middle
    m=M();o=M();L(o,'paint',[(0,0),(.155,0),(.160,.020),(.145,.036),(.118,.036),(.112,.026),(0,.026)],(0,0,0),GY_,44);L(o,'glow',[(0,.052),(.06,.049),(.112,.032),(.112,.026),(0,.026)][::-1],(0,0,0),(1,.84,.60),40);[S(o,'paint',.010,(.132*cos(a),.036,.132*sin(a)),(.72,.64,.52),.6,7) for a in np.linspace(0,2*pi,17)[:-1]];m.merge(o,(0,0,0),0,1,pi/2);return m
def owl():   # an outdoor wall lantern on an iron arm. origin: wall, middle
    m=M();b_(m,'black',.060,.30,.012,0,0,.006,FE,.004);T(m,'black',[(0,.12,.012),(0,.185,.05),(0,.190,.11),(0,.165,.14)],.009,8,FE);T(m,'black',[(0,.05,.012),(0,.10,.045),(0,.165,.055)],.006,7,FE);lant(m,-.13,.13,.16,0,.14);return m
def shade(m,x,y,z,r0,r1,h):L(m,'shade',[(r0-.004,0),(r0,0),(r1,h),(r1-.004,h)],(x,y,z),(.96,.88,.72),40);ring(m,'cotton',r0,.004,(x,y+.004,z),MA,40,0,5);ring(m,'cotton',r1,.004,(x,y+h-.004,z),MA,40,0,5)
def flo():
    m=M();b_(m,'oak',.045,1.24,.045,0,.66,0,WM,.006);[b_(m,'oak',.062,.05,.062,0,y,0,WD,.006) for y in(.30,.78,1.20)];b_(m,'oak',.28,.030,.28,0,.015,0,WD,.008);b_(m,'oak',.19,.030,.19,0,.045,0,WM,.008);cy(m,'brass',.008,.16,(0,1.28,0),BZ,10);S(m,'glow',.038,(0,1.46,0),LG,1.1,14);shade(m,0,1.33,0,.22,.155,.27);return m
def lmp():
    m=M();L(m,'matte',[(0,0),(.055,0),(.082,.050),(.086,.095),(.058,.150),(.030,.176),(.036,.192),(0,.192)],(0,0,0),(1,1,1),34);[ring(m,'matte',r,.004,(0,y,0),c,32,0,5) for y,r,c in((.118,.078,(.90,.84,.72)),(.130,.072,(.30,.14,.08)))];cy(m,'brass',.006,.09,(0,.187,0),BZ,10);S(m,'glow',.028,(0,.292,0),LG,1.1,12);shade(m,0,.232,0,.145,.095,.18);return m
# ---- garden
def wel():   # a garden well: a round stone wall, two posts, a wheel, a rope and a leather bucket
    m=M();R=.55;r=np.random.default_rng(5)
    for j in range(4):
        n=16
        for i in range(n):a=2*pi*(i+.5*(j%2))/n;g=.34+.12*r.random();q=M();b_(q,'limest',2*pi*R/n-.012,.145,.17,0,0,0,(g*1.06,g,g*.90),.020);m.merge(q,(R*sin(a),.075+.150*j,R*cos(a)),a)
    L(m,'limest',[(.44,0),(.66,0),(.67,.02),(.66,.055),(.44,.055),(.44,0)],(0,.60,0),(.50,.47,.42),48);L(m,'matte',[(.45,0),(.45,-.50),(0,-.50)],(0,.60,0),(.16,.14,.12),36);L(m,'matte',[(0,.14),(.45,.14),(0,.1405)],(0,0,0),(.03,.06,.08),30)
    for s in(-1,1):b_(m,'oak',.09,1.50,.09,s*.66,1.40-.0,0,WM,.010);b_(m,'oak',.12,.10,.12,s*.66,.70,0,WD,.010)
    rod(m,'oak',(-.78,2.10,0),(.78,2.10,0),.045,WM,10);o=M();ring(o,'oak',.16,.018,(0,0,0),WD,36,0,7);[rod(o,'oak',(0,0,0),(.16*cos(a),0,.16*sin(a)),.010,WL,6) for a in np.linspace(0,2*pi,7)[:-1]];m.merge(o,(0,1.86,0),0,1,pi/2);rod(m,'black',(0,2.08,0),(0,1.86,0),.008,FE,6)
    T(m,'rattan',[(-.165,1.86,0),(-.168,1.50,0),(-.165,1.06,0)],.009,7,(.66,.52,.32));T(m,'rattan',[(.165,1.86,0),(.18,1.30,.02),(.30,.80,.10),(.50,.67,.16)],.009,7,(.66,.52,.32));T(m,'rattan',[(.165*cos(a),1.86+.165*sin(a),0) for a in np.linspace(pi,0,9)],.009,7,(.66,.52,.32))
    L(m,'leather',[(0,0),(.09,0),(.13,.06),(.14,.22),(.13,.22),(.12,.06),(0,.02)],(-.165,.80,0),(.30,.17,.09),26);T(m,'black',[(-.30,1.01,0),(-.165,1.08,0),(-.03,1.01,0)],.006,6,FE);return m
def vin():   # a grape vine on a wooden frame, with bunches hanging under the leaves
    m=M();W,D,H=2.2,1.5,2.15;r=np.random.default_rng(8)
    for sx in(-1,1):
        for sz in(-1,1):b_(m,'oak',.08,H,.08,sx*(W/2-.06),H/2,sz*(D/2-.06),WL,.010)
        b_(m,'oak',.07,.09,D+.16,sx*(W/2-.06),H+.02,0,WL,.008)
    for i in range(6):b_(m,'oak',W+.20,.05,.05,0,H+.085,-D/2+.06+(D-.12)*i/5,WL,.006)
    T(m,'oak',[(-W/2+.02,0,-D/2+.16),(-W/2+.10,.60,-D/2+.10),(-W/2+.0,1.30,-D/2+.15),(-W/2+.10,2.0,-D/2+.14),(-W/2+.50,2.28,-D/2+.35),(0,2.30,0),(.60,2.28,.25),(W/2-.1,2.29,.45)],.032,9,(.28,.19,.12));T(m,'oak',[(W/2-.02,0,-D/2+.16),(W/2-.10,.70,-D/2+.11),(W/2-.0,1.40,-D/2+.15),(W/2-.12,2.1,-D/2+.14),(W/2-.55,2.29,-.05),(.0,2.31,.40),(-.7,2.28,.55)],.028,9,(.28,.19,.12))
    P,D_,N_,L_,W_,C_=[],[],[],[],[],[]
    for i in range(230):
        x,z=(r.random()-.5)*(W+.25),(r.random()-.5)*(D+.25);a=r.random()*6.3;y=H+.15+.10*r.random();s=.14+.05*r.random();d=np.array((cos(a),-.25-.3*r.random(),sin(a)));d/=np.linalg.norm(d);n=np.array((.35*(r.random()-.5),1,.35*(r.random()-.5)));v=np.cross(d,n);v/=np.linalg.norm(v);p=np.array((x,y,z));g=.75+.5*r.random();V=np.array([p-d*s*.45,p-d*s*.15+v*s*.52,p+d*s*.10+v*s*.40,p+d*s*.55,p+d*s*.10-v*s*.40,p-d*s*.15-v*s*.52]);F=np.array([(0,2,1),(0,3,2),(0,4,3),(0,5,4)]);F=np.r_[F,F[:,::-1]];n=np.cross(v,d);n=n if n[1]>0 else -n;m.add('leafm',V,F,V[:,[0,2]]*4,np.tile((.10*g,.20*g,.045*g),(6,1)),np.tile(n,(6,1)))
    for i in range(14):
        x,z=(r.random()-.5)*(W-.4),(r.random()-.5)*(D-.3);c=(.20,.05,.12) if i%2 else (.42,.52,.16);rod(m,'oak',(x,H+.08,z),(x,H-.02,z),.003,(.28,.24,.10),5)
        for k in range(17):t=k/17;e=.045*(1-t)**.6;a=k*2.4;S(m,'matte',.0145,(x+e*cos(a),H-.03-.17*t,z+e*sin(a)),tuple(np.array(c)*(.8+.4*r.random())),1,6)
    return m
S_="Old Sana'a";_h="yemen sanaa arab tower house";_w=['#ffffff','#e9c79a','#8fa6a2','#d8d2c8'];_1=['#ffffff'];_f=['#ffffff','#d9c9a8','#b9c6b0','#c8b4a8']
add12(S_,'Seating',[('sn_mat','Long floor seat with striped cushions','mattress sofa couch low guests '+_h,lambda:mat_(2.0),_f),('sn_ma2','Long floor seat in green stripes','mattress sofa couch low guests '+_h,lambda:mat_(2.0,PALS['b']),_f),('sn_ma3','Long floor seat in blue stripes','mattress sofa couch low guests '+_h,lambda:mat_(2.0,PALS['d']),_f),('sn_mas','Short floor seat with a striped cushion','mattress low corner '+_h,lambda:mat_(.95),_f),('sn_ms2','Short floor seat in green stripes','mattress low corner '+_h,lambda:mat_(.95,PALS['b']),_f),('sn_ms3','Short floor seat in blue stripes','mattress low corner '+_h,lambda:mat_(.95,PALS['d']),_f),('sn_arm','Armrest cushion','bolster elbow block floor '+_h,arm_,_f),('sn_cha','Chair with a carved star','dining side '+_h,cha,_w),('sn_ach','Armchair with a carved star','desk reading '+_h,lambda:cha(1),_w)])
add12(S_,'Tables',[('sn_low','Low copper tray table on a folding stand','coffee tea round '+_h,low,_w),('sn_tab','Dining table with a carved edge','long '+_h,tab,_w),('sn_dsk','Writing table with a small shelf','desk drawers study '+_h,dsk,_w),('sn_nst','Bedside cupboard with a carved door','nightstand '+_h,nst,_w)])
add12(S_,'Beds',[('sn_bed','Wide bed with three carved arches','double queen '+_h,bed,_w),('sn_sgl','Narrow bed with two carved arches','single twin child guest '+_h,lambda:bed(.96),_w),('sn_bd3','Wide bed with a blue striped blanket','double queen carved arches '+_h,lambda:bed(BL=(.20,.30,.36)),_w),('sn_sg2','Narrow bed with a green striped blanket','single twin child guest carved arches '+_h,lambda:bed(.96,BL=OL),_w)])
add12(S_,'Storage',[('sn_war','Wardrobe with carved doors','closet armoire clothes '+_h,war,_w),('sn_chs','Long chest with brass studs','trunk blankets lid '+_h,chs,_w),('sn_scr','Folding screen of wooden lattice','room divider '+_h,scr,_w),('sn_bsk','Bread basket with a pointed lid','coiled woven color '+_h,bsk,_1)])
add12(S_,'Storage',[('sn_nic','White gypsum niches','shelves arches display plaster '+_h,nic,_1),('sn_shl','Long white gypsum shelf','display plaster '+_h,shl,_1)],'w')
add12(S_,'Kitchen',[('sn_kit','White kitchen bench with plank doors','counter cabinet base gypsum '+_h,lambda:kitu(0),_1),('sn_snk','Stone kitchen sink in a white bench','basin cabinet brass taps '+_h,lambda:kitu(1),_1),('sn_tan','Clay bread oven in a white bench','tannur flatbread fire '+_h,tan,_1),('sn_jar','Clay water jar on a stand','cool drinking pot '+_h,jar,_1),('sn_gra','Big clay jar for grain','storage pot lid '+_h,lambda:jar(1),_1)])
add12(S_,'Food',[('sn_hon','Three jars of honey and a piece of comb','sweet bees '+_h,hon,_1),('sn_sal','Hot stone bowl of saltah with flat bread','stew lunch '+_h,sal,_1),('sn_bin','Honey cake in thin layers','bint al-sahn sweet bread '+_h,bin_,_1)])
add12(S_,'Dishes',[('sn_cof','Brass coffee pot and four cups','tray qishr hot drink '+_h,cof,_1)])
add12(S_,'Music',[('sn_qan','Qanbus, a small lute','string instrument pluck '+_h,qan,_1),('sn_try','Singing copper tray','sahn percussion plate '+_h,sahn,_1)])
add12(S_,'Little things',[('sn_sil','Silver and amber beads on a stand','necklace jewelry '+_h,sil,_1)])
add12(S_,'Rugs',[('sn_rug','Striped wool rug','flat woven carpet brown cream '+_h,rug,_f),('sn_run','Striped wool runner','flat woven carpet hall '+_h,lambda:rug(.85,2.9),_f)])
add12(S_,'Wall art',[('sn_qam','Half round of colored glass in white tracery','qamariya window light panel '+_h,qam,_1)],'w')
add12(S_,'Play',[('sn_gam','Marbles and the stick game','zaragaf glass balls shoot '+_h,gam,_1)])
add12(S_,'Lamps',[('sn_chd','Brass hoop with eight small lights','chandelier reception dining '+_h,chd,_1),('sn_lan','Brass lantern with colored glass','hanging hall '+_h,lan,_1),('sn_cei','Flush lamp like a pale stone bowl','ceiling alabaster '+_h,cei,_1)],'c')
add12(S_,'Lamps',[('sn_sco','Round lamp of pale stone in white gypsum','wall sconce alabaster moon '+_h,sco,_1),('sn_owl','Wall lantern with colored glass','outdoor porch iron '+_h,owl,_1)],'w')
add12(S_,'Lamps',[('sn_flo','Floor lamp on a square wooden post','standing reading '+_h,flo,_w),('sn_lmp','Table lamp on a clay jug','bedside desk '+_h,lmp,['#a8683f','#e9dcc2','#6f8a86','#5f3a28'])])
add12(S_,'Outdoors',[('sn_wel','Garden well with a wheel and a bucket','water rope stone '+_h,wel,_1),('sn_vin','Grape vine on a wooden frame','arbor pergola shade fruit '+_h,vin,_1)])
LAMP.update(sn_chd=(-.62,1.5),sn_lan=(-.54,1.0),sn_cei=(-.10,1.2),sn_sco=(.5,.7),sn_owl=(.5,1.0),sn_flo=(.8,1.0),sn_lmp=(.6,.7))
KIT2+=KIT12[K152:]
import opener
for _i,_f2 in dict(sn_nst=nst,sn_war=war,sn_dsk=dsk,sn_chs=chs,sn_kit=lambda o:kitu(0,o),sn_snk=lambda o:kitu(1,o)).items():opener.OWN[_i]=lambda _f2=_f2:_f2(1)
