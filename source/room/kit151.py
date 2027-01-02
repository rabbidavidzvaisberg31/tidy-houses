"""Furniture and things for a gingerbread house in the hills of Port-au-Prince, lived in today: dark mahogany and bright paint, straw seats, lacework cut from wood, pictures cut from flattened metal drums. Our own designs; nothing is copied from a maker or an artist, nothing is ceremonial."""
_w0=open(__file__.replace('kit2.py','kit150.py')).read();exec(_w0[_w0.index('from math'):_w0.index('# ---- helpers')]);exec(_w0[_w0.index('def PI_'):_w0.index('def coil')]);K151=len(KIT12)
MH=(.185,.070,.034);MD=(.11,.042,.022);ML=(.30,.13,.065);ST=(.82,.64,.34);SD=(.62,.44,.20);TQ=(.10,.46,.46);CR=(.70,.17,.10);YE=(.88,.60,.12);WH=(.90,.88,.82);GN=(.08,.30,.13);PK=(.80,.22,.34);BLU=(.07,.20,.46);LG=(1,.88,.68);FE=(.10,.095,.09);BZ=(.62,.44,.18)
def rsh(m,w,d,x,y,z,n=9,C=ST,ax=0):   # a seat of twisted straw, wound over the four rails so that it meets in an X
    o=M()
    for k in range(n):
        a,b=w/2*(1-k/n),d/2*(1-k/n);e=w/2/n;g=d/2/n;c=tuple(np.array(C)*(1 if k%2 else .84))
        for s in(-1,1):f_(o,'rattan',2*a-e*.2,.016-.0007*k,g*.96,0,-.0004*k,s*(b-g/2),c);f_(o,'rattan',e*.96,.016-.0007*k,2*(b-g),s*(a-e/2),-.0004*k-.0005,0,c)
    m.merge(o,(x,y,z),0,1,pi/2 if ax else 0)
def fr(m,w,h,x,y,z,C=MH,mat='oak',t=.016,n=None):   # a pierced band: rings between two rails, a small drop in each
    n=n or max(2,round(w/(h*.86)));p=w/n;r=min(p,h)*.40;o=M()
    for s in(-1,1):b_(o,mat,w,h*.10,t,0,s*h*.45,0,C,.002)
    for i in range(n):
        u=-w/2+p*(i+.5);ring(o,mat,r,h*.050,(u,0,0),C,18,pi/2,5);S(o,mat,h*.085,(u,0,0),C,1,8);[rod(o,mat,(u+r*.95*cos(a),r*.95*sin(a),0),(u+r*.28*cos(a),r*.28*sin(a),0),h*.026,C,5) for a in(pi/4,3*pi/4,5*pi/4,7*pi/4)]
        i and S(o,mat,h*.075,(u-p/2,0,0),C,1,8)
    m.merge(o,(x,y,z))
def crest(m,w,h,x,y,z,C=MH,mat='oak',t=.018):   # the top of a back or a cupboard: a fan of petals with curls at either side
    o=M()
    for i in range(7):a=pi*(i+.5)/7;e=M();S(e,mat,h*.30,(0,0,0),C,.13,10,.40);q=M();q.merge(e,(0,0,0),0,1,pi/2);o.merge(q,(h*.52*cos(a),h*.50*sin(a),0),0,1,0,a) 
    S(o,mat,h*.16,(0,h*.10,t*.2),C,.8,12);b_(o,mat,w,h*.14,t,0,0,0,C,.003)
    for s in(-1,1):
        T(o,mat,[(s*w*.49,h*.05,0),(s*w*.44,h*.28,0),(s*w*.36,h*.42,0),(s*w*.29,h*.34,0),(s*w*.30,h*.20,0),(s*w*.345,h*.21,0)],h*.055,8,C);T(o,mat,[(s*w*.34,h*.06,0),(s*w*.26,h*.12,0),(s*w*.21,h*.26,0),(s*w*.165,h*.24,0)],h*.045,8,C)
    m.merge(o,(x,y,z))
# ---- seats
def cha(C=MH,arm=0,rk=0,mat='oak'):   # a turned ladder-back chair with a straw seat; arms; rockers
    m=M();W,D=(.58 if arm else .46),(.50 if arm else .42);H=.41 if rk else .45;h=1.06 if arm or rk else .98;dy=.065 if rk else 0;o=M();t=-.13
    for s in(-1,1):
        turn(m,s*(W/2-.02),D/2-.02,dy,H+(.24 if arm or rk else .02),.019,C,mat=mat);turn(m,s*(W/2-.02),-D/2+.02,dy,H,.019,C,mat=mat);turn(o,s*(W/2-.02),0,0,h-H,.018,C,mat=mat);S(o,mat,.026,(s*(W/2-.02),h-H+.012,0),C,1.2,12)
        for y in(.14,.27):cX(m,mat,.0095,W-.05,(0,y+dy,D/2-.02),C,8) if 0 else rod(m,mat,(-W/2+.03,y+dy,D/2-.02),(W/2-.03,y+dy,D/2-.02),.0095,C,8);rod(m,mat,(s*(W/2-.02),y-.03+dy,-D/2+.02),(s*(W/2-.02),y-.03+dy,D/2-.02),.0095,C,8)
    rod(m,mat,(-W/2+.03,.20+dy,-D/2+.02),(W/2-.03,.20+dy,-D/2+.02),.0095,C,8)
    k=h-H
    for i,y in enumerate((.13,.29)):b_(o,mat,W-.05,.055,.013,0,y,0,C,.004)
    fr(o,W-.055,.10,0,k-.085,0,C,mat,.013);m.merge(o,(0,H,-D/2+.02),0,1,t);rsh(m,W,D,0,H+.004,0)
    if arm or rk:
        for s in(-1,1):b_(m,mat,.058,.022,D+.02,s*(W/2-.012),H+.245,.005,C,.009);S(m,mat,.027,(s*(W/2-.012),H+.245,D/2+.012),C,.5,12)
    if rk:
        for s in(-1,1):T(m,mat,[(s*(W/2-.02),.105,-.44),(s*(W/2-.02),.048,-.26),(s*(W/2-.02),.026,-.05),(s*(W/2-.02),.026,.10),(s*(W/2-.02),.052,.28),(s*(W/2-.02),.085,.38)],.0175,10,C)
    return m
def sett():   # a parlor settee: a fretwork back with a crest, a straw seat, two cushions
    m=M();W,D,H=1.64,.56,.43;h=1.0;C=MH;o=M()
    for x in(-W/2+.025,0,W/2-.025):turn(m,x,D/2-.025,0,H+(.23 if x else -.01),.022,C);turn(m,x,-D/2+.025,0,H,.022,C);turn(o,x,0,0,h-H-.02,.021,C);S(o,'oak',.030,(x,h-H+.002,0),C,1.1,12) if x else None
    for s in(-1,1):b_(o,'oak',W/2-.05,.030,.020,s*W/4,.11,0,C,.004);fr(o,W/2-.05,.17,s*W/4,.26,0,C,'oak',.014,4);b_(o,'oak',W/2-.05,.045,.024,s*W/4,h-H-.085,0,C,.005)
    crest(o,.86,.17,0,h-H-.055,0,C);m.merge(o,(0,H,-D/2+.025),0,1,-.14)
    for z in(-D/2+.025,D/2-.025):b_(m,'oak',W-.05,.055,.026,0,H-.035,z,C,.005);rod(m,'oak',(-W/2+.03,.15,z),(W/2-.03,.15,z),.010,C,8)
    for s in(-1,1):rsh(m,W/2-.015,D,s*W/4,H+.004,0,11);b_(m,'oak',.062,.024,D+.03,s*(W/2-.014),H+.235,.005,C,.010);S(m,'oak',.030,(s*(W/2-.014),H+.235,D/2+.016),C,.5,12);b_(m,'oak',.024,.055,D-.06,s*(W/2-.025),H-.035,0,C,.004)
    for s,c,e in((-1,CR,YE),(1,TQ,WH)):o=M();PI_(o,'cotton',.40,.36,.13,(0,0,0),c,.06,6,.03);[f_(o,'cotton',.30,.014,.004,0,y,.092,e) for y in(-.10,-.06,.06,.10)];m.merge(o,(s*.58,H+.20,-D/2+.15),-s*.10,1,-.24)
    return m
def bnc():   # a gallery bench: painted slats, a fretwork back that leans
    m=M();W,D,H=1.50,.50,.44;C=(1,1,1);o=M()
    for x in(-W/2+.04,W/2-.04):b_(m,'gloss',.055,H+.22,.055,x,(H+.22)/2,D/2-.03,C,.006);b_(m,'gloss',.055,H,.055,x,H/2,-D/2+.03,C,.006);b_(o,'gloss',.050,.50,.045,x,.25,0,C,.006);b_(m,'gloss',.085,.028,D+.06,x,H+.235,.01,C,.010);b_(m,'gloss',.030,.06,D-.05,x,H-.05,0,C,.004)
    for i in range(5):b_(m,'gloss',W-.02,.022,.082,0,H-.002,-D/2+.06+i*.096,C,.006)
    for z in(-D/2+.03,D/2-.03):b_(m,'gloss',W-.10,.06,.026,0,H-.05,z,C,.004)
    b_(o,'gloss',W-.10,.040,.026,0,.10,0,C,.005);fr(o,W-.13,.26,0,.26,0,C,'gloss',.020);b_(o,'gloss',W-.04,.055,.035,0,.43,0,C,.008);crest(o,.62,.15,0,.465,0,C,'gloss',.022);m.merge(o,(0,H,-D/2+.035),0,1,-.20);return m
# ---- tables
def par(R=.44,H=.74):   # a round parlor table: one turned column, three curled feet, a fretted rim
    m=M();L(m,'oak',[(0,H-.028),(R-.02,H-.028),(R,H-.018),(R,H-.006),(R-.006,H),(0,H)],(0,0,0),MH,56);n=26
    for i in range(n):a=2*pi*i/n;ring(m,'oak',.020,.0045,((R-.05)*cos(a),H-.053,(R-.05)*sin(a)),MH,12,pi/2,5,) if 0 else S(m,'oak',.017,((R-.05)*cos(a),H-.052,(R-.05)*sin(a)),MH,1.3,8)
    ring(m,'oak',R-.05,.008,(0,H-.034,0),MH,48,0,6);L(m,'oak',[(0,.15),(.050,.15),(.070,.18),(.045,.24),(.058,.32),(.075,.40),(.050,.50),(.036,.58),(.055,.63),(.12,H-.05),(.14,H-.028),(0,H-.028)],(0,0,0),MH,30)
    for k in range(3):a=pi/2+2*pi*k/3;c,s=cos(a),sin(a);T(m,'oak',[(.03*c,.24,.03*s),(.12*c,.22,.12*s),(.22*c,.11,.22*s),(.30*c,.035,.30*s),(.345*c,.030,.345*s),(.36*c,.055,.36*s)],.024,10,MH)
    return m
def tab(W=2.1,D=1.0,H=.75):   # a dining table on turned legs
    m=M();top(m,W,D,H,MH,.034)
    for s in(-1,1):
        b_(m,'oak',W-.24,.095,.026,0,H-.082,s*(D/2-.085),MH,.004);b_(m,'oak',.026,.095,D-.24,s*(W/2-.085),H-.082,0,MH,.004);[S(m,'oak',.024,(x,H-.135,s*(D/2-.085)),MH,1.2,8) for x in np.linspace(-W/2+.20,W/2-.20,15)]
        for z in(-1,1):b_(m,'oak',.088,.13,.088,s*(W/2-.10),H-.097,z*(D/2-.10),MH,.006);L(m,'oak',[(0,0),(.030,0),(.040,.03),(.030,.07),(.026,.11),(.050,.22),(.055,.34),(.036,.50),(.046,.55),(.038,.59),(0,.59)],(s*(W/2-.10),0,z*(D/2-.10)),MH,24)
    return m
def dsk(o=0):   # a writing table with a fretted gallery and two drawers
    m=M();W,D,H=1.26,.64,.76;top(m,W,D,H,MH,.030);zf=D/2-.040
    for s in(-1,1):
        for z in(-1,1):b_(m,'oak',.056,.16,.056,s*(W/2-.05),H-.11,z*(D/2-.05),MH,.005);turn(m,s*(W/2-.05),z*(D/2-.05),0,H-.19,.025,MH)
        b_(m,'oak',.022,.13,D-.15,s*(W/2-.05),H-.105,0,MH,.003);drw(m,.53,.105,s*.285,H-.098,zf,.20 if o and s>0 else 0,MH,.34)
    b_(m,'oak',W-.14,.13,.020,0,H-.105,-D/2+.05,MH,.003);b_(m,'oak',W-.14,.018,.028,0,H-.166,zf,MH,.003);b_(m,'oak',.030,.13,.028,0,H-.105,zf,MH,.003);f_(m,'oak',W-.13,.010,D-.11,0,H-.174,0,MD)
    fr(m,W-.06,.13,0,H+.072,-D/2+.025,MH,'oak',.014);b_(m,'oak',W-.03,.016,.030,0,H+.142,-D/2+.025,MH,.004)
    if o:b_(m,'paper',.20,.012,.28,.20,H-.116,D/2+.02,(.92,.90,.84),.001)
    return m
def nst(o=0):   # a bedside cupboard with a louvered door
    m=M();W,D,H=.46,.38,.64;y0=.12;top(m,W,D,H,MH,.026)
    for s in(-1,1):
        b_(m,'oak',.018,H-.03-y0,D-.04,s*(W/2-.024),y0+(H-.03-y0)/2,0,MH,.003);[turn(m,s*(W/2-.028),z*(D/2-.030),0,y0+.02,.019,MH) for z in(-1,1)]
    b_(m,'oak',W-.05,H-.03-y0,.012,0,y0+(H-.03-y0)/2,-D/2+.018,MD,0);b_(m,'oak',W-.05,.020,D-.05,0,y0+.01,0,MH,.003);lvr(m,-W/2+.036,y0+.026,D/2-.028,W-.072,H-.085-y0,1,-1.75 if o else 0)
    if o:b_(m,'oak',W-.06,.012,D-.08,0,.36,-.01,IN,0);b_(m,'paper',.17,.030,.23,-.05,.382,0,(.14,.30,.40),.003);b_(m,'paper',.16,.026,.22,-.045,.411,.005,(.66,.20,.12),.003);PI_(m,'cotton',.28,.08,.20,(0,y0+.065,0),WH,.03,4,.01)
    return m
def lvr(m,x,y,z,w,h,s,a,C=MH,mat='oak'):   # a louvered leaf hung at x, opening to s
    d=M()
    for q in(.022,w-.022):b_(d,mat,.044,h,.022,q,h/2,0,C,.003)
    for q in(.024,h-.024)+((h/2,) if h>.9 else ()):b_(d,mat,w-.086,.048,.020,w/2,q,0,C,.003)
    k=round((h-.10)/.034)
    for i in range(k):
        yy=.055+(h-.11)*(i+.5)/k
        if h>.9 and abs(yy-h/2)<.035:continue
        e=M();b_(e,mat,w-.084,.005,.030,0,0,0,C,.001);d.merge(e,(w/2,yy,0),0,1,.75)
    S(d,'brass',.011,(w-.022,h/2+.07,.020),BZ,1,10);m.merge(d,(x,y,z),a) if s>0 else None
    if s<0:e=M();[e.add(q,np.array(P)*(-1,1,1),np.array(F)[:,::-1],U,C_) for q,g in d.p.items() for P,F,U,C_,*_ in g];m.merge(e,(x,y,z),a)
# ---- beds and cupboards
def bed(W=1.60,L_=2.04):   # a bed with a tall fretwork head, white cotton, one bright blanket
    m=M();H=.34;X=W/2+.045;Z=L_/2+.045;C=MH
    for s in(-1,1):
        for z,h in((-Z,1.22),(Z,.66)):b_(m,'oak',.078,H+.06,.078,s*X,(H+.06)/2,z,C,.008);turn(m,s*X,z,H+.06,h,.031,C);S(m,'oak',.042,(s*X,h+.028,z),C,1.15,16)
        b_(m,'oak',.036,.14,L_,s*X,H-.06,0,C,.006)
    b_(m,'oak',W+.02,.14,.036,0,H-.06,Z,C,.006);b_(m,'oak',W+.02,.14,.036,0,H-.06,-Z,C,.006);b_(m,'oak',W+.02,.055,.034,0,.62,-Z,C,.006);fr(m,W,.30,0,.80,-Z,C,'oak',.020);b_(m,'oak',W+.02,.055,.034,0,.98,-Z,C,.006);crest(m,W*.80,.27,0,1.02,-Z,C,'oak',.024)
    b_(m,'oak',W+.02,.045,.030,0,.60,Z,C,.006);fr(m,W,.15,0,.505,Z,C,'oak',.018);PI_(m,'cotton',W,.20,L_-.02,(0,H+.075,0),WH,.06,6,.015);PI_(m,'cotton',W+.075,.060,L_*.70,(0,H+.170,L_*.14),WH,.026,6,.008);PI_(m,'cotton',W+.085,.050,.52,(0,H+.187,L_*.30),CR,.022,6,.008)
    for z,c in((-.19,YE),(-.14,TQ),(.14,TQ),(.19,YE)):f_(m,'cotton',W+.02,.003,.026,0,H+.2145,L_*.30+z,c)
    for s in((-1,1) if W>1.3 else(0,)):
        o=M();PI_(o,'cotton',.66,.42,.15,(0,0,0),WH,.06,6,.03);m.merge(o,(s*.39,H+.33,-L_/2+.15),0,1,-.32);o=M();PI_(o,'cotton',.42,.28,.12,(0,0,0),TQ if s>=0 else YE,.05,6,.03);m.merge(o,(s*.34,H+.30,-L_/2+.36),0,1,-.45)
    return m
def war(o=0):   # a mahogany wardrobe: two louvered doors, a fretted crest
    m=M();W,D,H=1.30,.60,2.02;y0=.12
    for s in(-1,1):b_(m,'oak',.026,H-y0-.06,D-.04,s*(W/2-.030),y0+(H-y0-.06)/2,-.01,MH,.004);b_(m,'oak',.055,H-y0-.05,.050,s*(W/2-.030),y0+(H-y0-.05)/2,D/2-.03,MH,.006);[L(m,'oak',[(0,0),(.030,0),(.046,.035),(.040,.075),(.028,.10),(.046,.13),(0,.13)],(s*(W/2-.06),0,z*(D/2-.065)),MH,20) for z in(-1,1)]
    b_(m,'oak',W-.06,H-y0-.06,.014,0,y0+(H-y0-.06)/2,-D/2+.022,MD,0);b_(m,'oak',W-.04,.040,D-.03,0,y0+.02,0,MH,.004);b_(m,'oak',W+.04,.040,D+.04,0,H-.040,0,MH,.012);b_(m,'oak',W+.08,.018,D+.07,0,H-.010,0,MH,.006);b_(m,'oak',W-.10,.13,.016,0,H-.125,D/2-.030,MD,.002);fr(m,W-.12,.12,0,H-.125,D/2-.014,MH,'oak',.012);crest(m,.84,.20,0,H+.014,D/2-.03,MH,'oak',.022)
    w=(W-.118)/2;h=H-.195-y0-.046
    for s in(-1,1):lvr(m,s*(W/2-.058),y0+.043,D/2-.018,w,h,-s,s*1.85 if o else 0)
    if o:
        b_(m,'oak',W-.09,.016,D-.08,0,1.60,-.02,IN,0);rod(m,'brass',(-W/2+.05,1.50,-.02),(W/2-.05,1.50,-.02),.011,BZ,10)
        for i,c in enumerate((WH,TQ,YE,WH,CR,BLU,WH)):x=-.46+.13*i;PI_(m,'cotton',.030,.88 if i%2 else .74,.42,(x,1.44-(.44 if i%2 else .37),-.02),c,.014,3,.004);T(m,'black',[(x,1.44,-.02),(x,1.49,-.02),(x,1.522,-.02)],.003,6,FE)
        for i,c in enumerate((WH,(.80,.74,.62),WH)):PI_(m,'cotton',.44,.085,.36,(.34,1.655+.083*i,-.02),c,.030,4,.010)
        L(m,'rattan',[(0,0),(.17,0),(.18,.01),(.10,.018),(.088,.10),(.06,.125),(0,.13)],(-.32,1.610,-.02),ST,30)
    return m
def sid(o=0):   # a sideboard: two louvered doors, two drawers, a fretted back with a small shelf
    m=M();W,D,H=1.46,.50,.94;y0=.14;top(m,W,D,H,MH,.030);zf=D/2-.022
    for s in(-1,1):b_(m,'oak',.024,H-.03-y0,D-.04,s*(W/2-.030),y0+(H-.03-y0)/2,0,MH,.004);b_(m,'oak',.050,H-.03-y0,.044,s*(W/2-.030),y0+(H-.03-y0)/2,zf-.012,MH,.005);[turn(m,s*(W/2-.05),z*(D/2-.05),0,y0+.02,.024,MH) for z in(-1,1)]
    b_(m,'oak',W-.06,H-.03-y0,.014,0,y0+(H-.03-y0)/2,-D/2+.020,MD,0);b_(m,'oak',W-.05,.030,D-.04,0,y0+.015,0,MH,.004);b_(m,'oak',W-.10,.026,.034,0,H-.205,zf-.014,MH,.003);b_(m,'oak',.040,.16,.034,0,H-.115,zf-.014,MH,.003);f_(m,'oak',W-.09,.012,D-.07,0,H-.212,0,IN)
    w=(W-.112)/2
    for s in(-1,1):drw(m,w-.030,.135,s*(w/2+.008),H-.113,zf,.22 if o and s<0 else 0,MH,.34);lvr(m,s*(W/2-.056),y0+.034,zf-.002,w-.002,H-.222-y0-.036,-s,s*1.8 if o else 0)
    for s in(-1,1):b_(m,'oak',.030,.46,.030,s*(W/2-.06),H+.23,-D/2+.035,MH,.004);b_(m,'oak',.020,.16,.15,s*(W/2-.06),H+.29,-D/2+.105,MH,.004)
    b_(m,'oak',W-.06,.020,.18,0,H+.38,-D/2+.105,MH,.004);fr(m,W-.15,.16,0,H+.28,-D/2+.030,MH,'oak',.014);b_(m,'oak',W-.06,.045,.030,0,H+.455,-D/2+.035,MH,.005);crest(m,.80,.19,0,H+.485,-D/2+.035,MH,'oak',.020)
    if o:
        for i in range(5):L(m,'ceramic',[(0,0),(.07,0),(.13,.022),(.126,.026),(.06,.008),(0,.008)],(-.34,y0+.032+.014*i,-.02),(WH,TQ)[i%2],30)
        for i in range(3):L(m,'ceramic',[(0,0),(.05,0),(.10,.06),(.095,.06),(.045,.008),(0,.008)],(.30,y0+.032+.024*i,-.02),(YE,WH,CR)[i],28)
        [b_(m,'steel',.018,.006,.17,-w/2-.10+.05*i,H-.145,D/2+.06,(.8,.8,.8),.002) for i in range(4)]
    return m
def scr():   # a folding screen of three louvered leaves with fretted tops
    m=M();w=.54;h=1.74
    for i,a in((0,.42),(1,-.42),(2,.42)):
        o=M();C=(1,1,1)
        for s in(-1,1):b_(o,'gloss',.050,h-.04,.026,s*(w/2-.025),.04+(h-.04)/2,0,C,.005);S(o,'gloss',.028,(s*(w/2-.025),h+.018,0),C,1.1,12)
        for y in(.08,.78,1.40,h-.03):b_(o,'gloss',w-.09,.060,.024,0,y,0,C,.004)
        for y0,y1 in((.12,.74),(.82,1.36)):
            k=round((y1-y0)/.040)
            for j in range(k):e=M();b_(e,'gloss',w-.088,.006,.036,0,0,0,C,.001);o.merge(e,(0,y0+(y1-y0)*(j+.5)/k,0),0,1,.75)
        fr(o,w-.10,.24,0,1.555,0,C,'gloss',.018,2);m.merge(o,((i-1)*w*cos(.42),0,(.11 if i==1 else .11)*0),a)
    return m
def shf():   # a small open wall shelf with a fretted edge. origin: wall, middle
    m=M();W=.72
    for y in(-.20,.06):b_(m,'gloss',W,.020,.18,0,y,.09,(1,1,1),.004);fr(m,W,.055,0,y-.040,.172,(1,1,1),'gloss',.010,9)
    for s in(-1,1):b_(m,'gloss',.022,.50,.15,s*(W/2-.03),0,.078,(1,1,1),.005)
    b_(m,'gloss',W-.06,.50,.010,0,0,.006,(1,1,1),.002);crest(m,.50,.14,0,.265,.016,(1,1,1),'gloss',.014);return m
def kitu(k,o=0):   # kitchen units: painted wood, louvered doors, a wooden or stone top
    m=M();W,H,D=.90,.90,.60;PW=(1,1,1);zf=D/2-.030
    for s in(-1,1):b_(m,'gloss',.050,H-.045,D-.02,s*(W/2-.025),(H-.045)/2,-.01,PW,.004)
    b_(m,'gloss',W-.09,.10,D-.06,0,.05,-.02,PW,0);b_(m,'gloss',W-.09,H-.05,.012,0,(H-.05)/2,-D/2+.008,PW,0);w=(W-.106)/2;fr(m,W-.10,.085,0,H-.092,zf-.006,PW,'gloss',.012);b_(m,'gloss',W-.09,.10,.010,0,H-.095,zf-.022,(.72,.72,.72),0)
    if k==0:b_(m,'oak',W,.040,D,0,H-.020,0,ML,.006)
    else:
        a,b=.27,.18;zb=.04;_sb(m,'enamel',a,b,zb,H,.22,(.93,.93,.90))
        for x0,x1,z0,z1 in((-W/2,-a,-D/2,D/2),(a,W/2,-D/2,D/2),(-a,a,-D/2,zb-b),(-a,a,zb+b,D/2)):b_(m,'oak',x1-x0,.040,z1-z0,(x0+x1)/2,H-.020,(z0+z1)/2,ML,0)
        z=-D/2+.065
        for s in(-1,1):cy(m,'brass',.018,.045,(s*.085,H-.002,z),BZ,n=16);rod(m,'brass',(s*.085-.034,H+.050,z),(s*.085+.034,H+.050,z),.007,BZ,8);S(m,'brass',.010,(s*.085+s*.034,H+.050,z),BZ,1,10)
        cy(m,'brass',.023,.03,(0,H-.002,z),BZ,n=18);T(m,'brass',[(0,H+.02,z),(0,H+.20,z),(0,H+.265,z+.05),(0,H+.255,z+.15),(0,H+.205,z+.170)],.0105,9,BZ)
    for s in(-1,1):lvr(m,s*(W/2-.052),.108,zf+.004,w,H-.262,-s,s*1.8 if o else 0,PW,'gloss')
    if o:
        if k==0:b_(m,'oak',W-.11,.016,D-.10,0,.42,-.02,IN,0);L(m,'steel',[(0,0),(.11,0),(.14,.03),(.145,.17),(.14,.17),(.135,.03),(.10,.008),(0,.008)],(.20,.108,-.03),(.74,.75,.76),30);[L(m,'ceramic',[(0,0),(.05,0),(.11,.045),(.105,.047),(.048,.010),(0,.010)],(-.20,.110+.020*i,-.03),(WH,CR,WH,TQ)[i],26) for i in range(4)];[cy(m,'clear',.050,.13,(-.26+.13*i,.430,-.03),(.84,.92,.90),18) for i in range(5)];[cy(m,'matte',.045,.09,(-.26+.13*i,.433,-.03),[(.14,.06,.03),(.80,.76,.62),(.34,.10,.07),(.86,.84,.78),(.60,.36,.10)][i],18) for i in range(5)];[cy(m,'steel',.051,.014,(-.26+.13*i,.560,-.03),(.7,.7,.7),18) for i in range(5)]
        else:T(m,'plas',[(0,.66,.04),(0,.48,.04),(.03,.40,-.02),(0,.38,-.14),(0,.38,-.27)],.020,8,(.86,.86,.84));cy(m,'enamel',.12,.24,(-.24,.108,-.05),(.84,.85,.83),n=26);b_(m,'plas',.16,.20,.15,.24,.210,0,CR,.02)
    return m
# ---- dishes, food, little things
def cof():   # an enamel coffee pot with two cups on a painted tray
    m=M();b_(m,'gloss',.46,.014,.30,0,.007,0,TQ,.010);[b_(m,'gloss',.46,.026,.010,0,.022,s*.147,TQ,.004) for s in(-1,1)];[b_(m,'gloss',.010,.026,.30,s*.226,.022,0,TQ,.004) for s in(-1,1)]
    L(m,'enamel',[(0,0),(.066,0),(.070,.01),(.050,.17),(.052,.18),(0,.18)],(-.09,.014,-.02),CR,32);L(m,'enamel',[(0,0),(.052,0),(.050,.012),(.014,.034),(.012,.048),(.014,.058),(0,.064)],(-.09,.194,-.02),CR,28);T(m,'enamel',[(-.148,.075,-.02),(-.180,.115,-.02),(-.192,.175,-.02)],.011,8,CR);T(m,'enamel',[(-.038,.165,-.02),(.005,.160,-.02),(.008,.095,-.02),(-.026,.060,-.02)],.006,8,(.05,.05,.06))
    for x,z in((.09,-.05),(.14,.07)):L(m,'enamel',[(0,0),(.034,0),(.038,.01),(.040,.062),(.037,.062),(.034,.012),(0,.010)],(x,.014,z),WH,26);L(m,'matte',[(0,.050),(.036,.050),(0,.0505)],(x,.014,z),(.07,.03,.015),20);ring(m,'enamel',.039,.0022,(x,.075,z),BLU,24,0,5);T(m,'enamel',[(x+.039,.064,z),(x+.064,.060,z),(x+.062,.032,z),(x+.039,.028,z)],.0045,7,WH)
    return m
def sou():   # a pot of pumpkin soup with a ladle, two full bowls and a slice of bread
    m=M();L(m,'enamel',[(0,0),(.12,0),(.14,.02),(.145,.15),(.152,.155),(.146,.160),(.139,.155),(.134,.03),(.11,.010),(0,.010)],(-.13,0,0),BLU,40);L(m,'matte',[(0,.122),(.137,.122),(0,.1225)],(-.13,0,0),(.86,.42,.06),32);[T(m,'enamel',[(-.13+s*.144,.11,-.03),(-.13+s*.178,.118,-.02),(-.13+s*.178,.118,.02),(-.13+s*.144,.11,.03)],.006,8,BLU) for s in(-1,1)]
    T(m,'steel',[(-.10,.125,.03),(-.05,.22,.03),(.02,.30,.02),(.04,.30,.02)],.0045,7,(.8,.8,.8));R=np.random.default_rng(4)
    def bits(x,z,y,r,n):
        for i in range(n):a,q=R.uniform(0,6.28),r*sqrt(R.uniform(0,1));c=[(.88,.36,.05),(.10,.32,.07),(.90,.80,.48),(.92,.50,.10)][i%4];S(m,'matte',.011+.005*(i%3),(x+q*cos(a),y,z+q*sin(a)),c,.5,8)
    bits(-.13,0,.124,.115,26)
    for x,z in((.14,-.11),(.15,.11)):L(m,'ceramic',[(0,0),(.045,0),(.088,.050),(.085,.053),(.042,.010),(0,.010)],(x,0,z),WH,32);L(m,'matte',[(0,.040),(.076,.040),(0,.0405)],(x,0,z),(.86,.42,.06),28);bits(x,z,.042,.060,11)
    for i in range(2):b_(m,'matte',.085,.050,.017,.03+.0*i,.026,.17+.022*i,(.72,.42,.16),.014)
    return m
def man():   # three mangoes and one cut open like a flower, on an enamel plate
    m=M();L(m,'enamel',[(0,0),(.10,0),(.165,.020),(.162,.025),(.095,.007),(0,.007)],(0,0,0),WH,42);ring(m,'enamel',.164,.003,(0,.023,0),TQ,42,0,5)
    for x,z,a,c in((-.06,-.05,.4,(.86,.34,.05)),(.05,-.07,2.0,(.80,.18,.05)),(-.01,-.06,1.2,(.66,.46,.06))):o=M();S(o,'matte',.046,(0,0,0),c,.86,16,1.32) ;S(o,'matte',.030,(.012,.014,.020),(.78,.16,.07),.7,12,1.2);cy(o,'oak',.003,.012,(0,.036,-.02),MD,6);m.merge(o,(x,.047+(.055 if x==-.01 else 0),z),a)
    o=M();L(o,'matte',[(0,0),(.030,.006),(.048,.026),(.050,.032),(0,.034)],(0,0,0),(.84,.44,.06),26)
    for i in range(-2,3):
        for j in range(-2,3):
            if hypot(i,j)<2.5:b_(o,'matte',.0145,.022,.0145,i*.018*(1+.10*abs(i)),.040-.0022*(i*i+j*j),j*.018*(1+.10*abs(j)),(.95,.52,.06),.003)
    m.merge(o,(.035,.010,.07),.3);return m
def pil():   # a tall wooden mortar with its pestle
    m=M();L(m,'oak',[(0,0),(.13,0),(.14,.02),(.135,.05),(.075,.14),(.070,.20),(.135,.32),(.150,.50),(.145,.53),(.125,.53),(.115,.46),(.07,.34),(0,.31)],(0,0,0),ML,40);[ring(m,'oak',r,.005,(0,y,0),MH,40,0,6) for y,r in((.17,.073),(.44,.147),(.49,.151))]
    o=M();L(o,'oak',[(0,0),(.030,.012),(.042,.05),(.036,.12),(.019,.19),(.017,.52),(.030,.60),(.034,.68),(.024,.73),(0,.745)],(0,0,0),(.42,.24,.12),22);m.merge(o,(.035,.325,0),0,1,0,-.13);return m
def bas():   # a wide straw market basket with two handles and a stripe
    m=M();n=14;P=[(.16,.01),(.19,.06),(.215,.14),(.232,.22),(.238,.27)]
    for i in range(18):
        t=i/17;y=.012+.262*t;r=np.interp(y,[p[1] for p in P],[p[0] for p in P]);ring(m,'rattan',r,.0092,(0,y,0),CR if i in(6,7) else TQ if i in(10,11) else ST if i%2 else SD,48,0,6)
    L(m,'rattan',[(0,.004),(.165,.004),(.165,.016),(0,.016)],(0,0,0),SD,36);L(m,'rattan',[(.158,.014),(.212,.14),(.230,.27)][::-1],(0,0,0),SD,40)
    for s in(-1,1):T(m,'rattan',[(-.075,.255,s*.228),(-.065,.36,s*.215),(0,.405,s*.205),(.065,.36,s*.215),(.075,.255,s*.228)],.011,9,SD)
    return m
def bwl():   # a big wooden bowl for bread and fruit, two carved handles
    m=M();L(m,'oak',[(0,0),(.09,0),(.10,.012),(.17,.06),(.20,.115),(.192,.118),(.16,.070),(.09,.020),(0,.014)],(0,0,0),MH,44);[b_(m,'oak',.07,.020,.10,s*.215,.108,0,MH,.008) for s in(-1,1)]
    for i in range(20):a=2*pi*i/20;S(m,'oak',.007,(.178*cos(a),.078,.178*sin(a)),ML,.8,7)
    return m
def hou():   # a painted model of a gingerbread house, as tall as a loaf of bread
    m=M();A,B_=(1,1,1),WH;b_(m,'gloss',.34,.025,.30,0,.0125,0,(.62,.58,.50),.003);b_(m,'gloss',.22,.24,.18,-.01,.145,-.02,A,.002)
    for s in(-1,1):
        o=M();b_(o,'gloss',.190,.008,.25,.095,0,0,CR,.001);m.merge(o,(-.01,.392,-.02),0 if s>0 else pi,1,0,-.80) if 0 else None
    V=lambda y,x:(-.01+x,y)
    m.add('gloss',np.array([(-.12,.265,.0701),(.10,.265,.0701),(-.01,.385,.0701)]),np.array([(0,1,2)]),np.zeros((3,2)),np.ones((3,3)));m.add('gloss',np.array([(-.12,.265,-.1101),(.10,.265,-.1101),(-.01,.385,-.1101)]),np.array([(1,0,2)]),np.zeros((3,2)),np.ones((3,3)))
    for s in(-1,1):   # roof planes with a little thickness
        a=np.array((-.01,.398));b=np.array((-.01+s*.150,.398-.150*1.09));P=[(a[0],a[1]),(b[0],b[1]),(b[0],b[1]-.010),(a[0],a[1]-.010)]
        for q in range(4):
            p,r=P[q],P[(q+1)%4];Q=np.array([(p[0],p[1],-.135),(p[0],p[1],.105),(r[0],r[1],.105),(r[0],r[1],-.135)],float);F=np.array([(0,1,2),(0,2,3)]);m.add('gloss',Q,F if s>0 else F[:,::-1],Q[:,[0,2]],np.tile(CR,(4,1)))
        for z,f in((.105,1),(-.135,-1)):Q=np.array([(p[0],p[1],z) for p in P],float);F=np.array([(0,2,1),(0,3,2)]);m.add('gloss',Q,F if s*f>0 else F[:,::-1],Q[:,:2],np.tile(B_,(4,1)))
        for i in range(6):t=(i+.5)/6;b_(m,'gloss',.013,.022,.004,-.01+s*.15*t,.380-.150*1.09*t,.104,B_,0)
    for y in(.030,.150):
        b_(m,'gloss',.30,.008,.075,-.01,y,.105,B_,.001)
        for i in range(5):b_(m,'gloss',.008,.112,.008,-.15+.07*i,y+.060,.138,B_,0)
        b_(m,'gloss',.29,.005,.005,-.01,y+.040,.138,B_,0);[b_(m,'gloss',.003,.036,.003,-.145+.0135*i,y+.020,.138,B_,0) for i in range(21)];b_(m,'gloss',.29,.012,.004,-.01,y+.108,.138,B_,0);[S(m,'gloss',.005,(-.145+.0135*i,y+.099,.138),B_,1,5) for i in range(21)]
    o=M();b_(o,'gloss',.31,.006,.095,0,0,0,CR,.001);m.merge(o,(-.01,.276,.100),0,1,.25)
    for x in(-.085,-.01,.065):
        for y,h in((.082,.086),(.200,.078)):b_(m,'gloss',.032,h,.004,x,y,.0712,(.10,.13,.15),0);[b_(m,'gloss',.016,h,.005,x+s*.026,y,.072,TQ,0) for s in(-1,1)]
    b_(m,'gloss',.036,.05,.004,-.01,.315,.0712,(.10,.13,.15),0);o=M();L(o,'gloss',[(0,0),(.058,0),(.058,.335),(0,.335)],(0,0,0),A,8);L(o,'gloss',[(.056,.328),(.078,.328),(.050,.365),(0,.49)],(0,0,0),CR,8);S(o,'gloss',.008,(0,.492,0),B_,1.5,8);[ring(o,'gloss',.059,.004,(0,y,0),B_,8,0,4) for y in(.015,.14,.255,.325)];m.merge(o,(.125,.022,.045),pi/8);return m
def osl():   # five smooth little bones and a dish to keep them in, for a throwing game
    m=M();L(m,'oak',[(0,0),(.05,0),(.085,.022),(.082,.026),(.045,.008),(0,.008)],(0,0,0),MH,32);R=np.random.default_rng(2)
    def b(x,y,z,a,c):o=M();[S(o,'ceramic',.0085,(s*.011,0,t*.005),c,.8,10) for s in(-1,1) for t in(-1,1)];b_(o,'ceramic',.022,.011,.013,0,0,0,c,.004);m.merge(o,(x,y,z),a,1,.2)
    for x,y,z,a,c in((-.02,.018,.01,.4,(.90,.86,.74)),(.025,.019,-.02,1.6,(.90,.86,.74)),(.01,.032,.005,2.5,CR),(.12,.008,.05,.9,(.90,.86,.74)),(.10,.008,-.06,2.0,(.90,.86,.74))):b(x,y,z,a,c)
    return m
def mar():   # glass marbles in a ring of chalk line and a cloth bag
    m=M();PI_(m,'cotton',.10,.075,.09,(-.14,.040,-.02),BLU,.035,5,.02);T(m,'cotton',[(-.14,.078,-.02),(-.14,.105,-.015),(-.125,.125,-.01)],.016,9,BLU);ring(m,'cotton',.019,.004,(-.14,.084,-.02),YE,18,0,6);R=np.random.default_rng(6)
    for i in range(13):a=i*2.4;q=.020+.0085*i;c=[(.10,.36,.60),(.70,.14,.10),(.12,.46,.22),(.86,.60,.10),(.40,.16,.48)][i%5];S(m,'clear' if 0 else 'gloss',.0095 if i else .014,(.05+q*cos(a),.0095 if i else .014,q*sin(a)),c,1,12);S(m,'ceramic',.006,(.05+q*cos(a),.0137 if i else .021,q*sin(a)),WH,.5,8)
    return m
def kay():   # a count-and-capture board: two rows of six round hollows, seeds in most of them
    m=M();W,D=.60,.20;b_(m,'oak',W,.040,D,0,.020,0,MH,.012);R=np.random.default_rng(8)
    for j in(-1,1):
        for i in range(6):
            x,z=(i-2.5)*.088,j*.046;L(m,'oak',[(.036,.0405),(.034,.041),(.0,.0412)],(x,0,z),MD,24);ring(m,'oak',.036,.0035,(x,.041,z),ML,24,0,6)
            for k in range([4,4,0,5,4,3,4,1,5,4,4,4][i+(6 if j>0 else 0)]):a=k*1.9+i;S(m,'matte',.0075,(x+.016*cos(a),.047,z+.016*sin(a)),(.62,.56,.46) if k%2 else (.44,.40,.36),.75,8)
    return m
# ---- metal and pictures for the wall. origin: wall, middle
def leaf1(m,x,y,z,a,l,w,C=FE,mat='black'):   # one cut and hammered leaf with a raised rib
    c,s=cos(a),sin(a);P=[(0,0,0),(l*.35,w/2,-.002),(l*.7,w*.34,0),(l,0,.006),(l*.7,-w*.34,0),(l*.35,-w/2,-.002),(l*.45,0,.010)];V=np.array([(x+p*c-q*s,y+p*s+q*c,z+r) for p,q,r in P]);F=np.array([(6,(i+1)%6,i) for i in range(6)]);m.add(mat,V,F,V[:,:2],np.tile(C,(7,1)))
def bird1(m,x,y,z,k,s=1,C=FE,mat='black'):
    P=[(-.12,.02),(-.07,.00),(-.03,-.035),(.03,-.035),(.065,.0),(.085,.045),(.118,.052),(.088,.066),(.072,.082),(.046,.078),(.030,.045),(-.02,.03)];V=np.array([(x+s*p*k,y+q*k,z) for p,q in P]+[(x+s*.02*k,y+.005*k,z+.014)]);n=len(P);F=[(n,i,(i+1)%n) for i in range(n)];F=np.array(F if s>0 else [f[::-1] for f in F]);m.add(mat,V,F,V[:,:2],np.tile(C,(n+1,1)));leaf1(m,x-s*.01*k,y+.015*k,z+.012,2.2 if s>0 else .95,.10*k,.05*k,C,mat)
    L_=[(.072,.066)];S(m,'brass',.0045*k,(x+s*.072*k,y+.066*k,z+.009),BZ,.6,6)
def met():   # a round picture cut from the lid of a steel drum: a tree full of birds
    m=M();R=.30;ring(m,'black',R,.010,(0,0,.012),FE,56,pi/2,6);ring(m,'black',R-.022,.004,(0,0,.012),FE,56,pi/2,5);r=np.random.default_rng(5)
    T(m,'black',[(0,-R+.01,.012),(.012,-.17,.016),(-.006,-.06,.018),(0,.03,.016)],.014,8,FE)
    for s in(-1,1):
        for P in([(0,-.10),(.07,-.055),(.15,-.060),(.21,-.025)],[(0,-.03),(.07,.04),(.15,.065),(.20,.12)],[(0,.03),(.035,.11),(.085,.17),(.10,.225)],[(0,-R+.02),(.06,-.235),(.13,-.235)]):
            Q=[(s*a,b,.014) for a,b in P];T(m,'black',Q,.0065,7,FE)
            for i,(a,b,_) in enumerate(Q[1:]):[leaf1(m,a,b,.014,(1.2 if s>0 else 1.9)+d,.062,.028) for d in(-1.15,-.1,.95)]
    leaf1(m,0,.03,.016,pi/2,.11,.04);[leaf1(m,0,.08,.016,pi/2+d,.09,.034) for d in(-.6,.6)]
    bird1(m,-.10,.005,.026,.80);bird1(m,.105,.005,.026,.80,-1);bird1(m,0,.175,.026,.72);bird1(m,.055,-.165,.026,.62,-1);return m
def fis():   # two fish and some waves cut from flattened metal, brushed bright
    m=M();C=(.46,.47,.46)
    for x,y,s,k in((-.13,.07,1,1.),(.13,-.06,-1,1.)):
        P=[(.17,0),(.13,.035),(.05,.058),(-.05,.045),(-.11,.014),(-.17,.055),(-.15,0),(-.17,-.055),(-.11,-.014),(-.05,-.045),(.05,-.058),(.13,-.035)];V=np.array([(x+s*a,y+b,.010) for a,b in P]+[(x+s*.02,y,.032)]);n=len(P);F=[(n,i,(i+1)%n) for i in range(n)];F=np.array([f[::-1] for f in F] if s<0 else F);F=F if np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][2]]-V[F[0][0]])[2]>0 else F[:,::-1];m.add('steel',V,F,V[:,:2],np.tile(C,(n+1,1)))
        for i in range(3):a=x+s*(.055-.045*i);T(m,'black',[(a,y+.036,.019),(a+s*.014,y,.030),(a,y-.036,.019)],.0025,5,FE)
        ring(m,'black',.010,.003,(x+s*.115,y+.012,.020),FE,14,pi/2,5)
    for y in(-.155,.165):T(m,'steel',[(-.30+.05*i,y+(.014 if i%2 else -.014),.012) for i in range(13)],.0055,7,C)
    return m
def pnt():   # a bright painted picture: houses up a hillside, palms, the sea. our own picture
    m=M();W,H=.90,.62
    for s in(-1,1):b_(m,'gloss',W+.05,.045,.030,0,s*H/2,.015,(1,1,1),.006);b_(m,'gloss',.045,H+.05,.030,s*W/2,0,.015,(1,1,1),.006)
    def pl(P,z,C):
        V=np.array([(a,b,z) for a,b in P]);F=[(0,i,i+1) for i in range(1,len(P)-1)];F=np.array(F);F=F if np.cross(V[F[0][1]]-V[0],V[F[0][2]]-V[0])[2]>0 else F[:,::-1];m.add('matte',V,F,V[:,:2],np.tile(C,(len(P),1)))
    X,Y=W/2-.02,H/2-.02;z=.014;pl([(-X,-Y),(X,-Y),(X,Y),(-X,Y)],z,(.34,.64,.80));pl([(.22+.05*cos(a),.20+.05*sin(a)) for a in np.linspace(0,6.28,24)[:-1]],z+.0006,(.96,.80,.30));pl([(-X,-.06),(X,-.06),(X,.05),(-X,.05)],z+.0006,(.05,.34,.50));[pl([(a,b),(a+.10,b+.002),(a+.10,b+.006),(a,b+.006)],z+.0009,(.50,.76,.82)) for a,b in((-.30,.02),(-.10,.0),(.10,.03),(.25,-.005))]
    hl=lambda c,y0,am,k,q:[pl([(-X+2*X*i/30,-Y),(-X+2*X*(i+1)/30,-Y),(-X+2*X*(i+1)/30,y0+am*sin(k*(i+1)/30+q)),(-X+2*X*i/30,y0+am*sin(k*i/30+q))],c[1],c[0]) for i in range(30)]
    hl(((.12,.36,.20),z+.0012),.03,.085,4.2,2.4);hl(((.20,.50,.16),z+.0030),-.10,.055,5.,.6);hl(((.60,.56,.18),z+.0048),-.215,.03,6.,2.)
    r=np.random.default_rng(11);cs=[(.90,.34,.30),(.96,.76,.24),(.20,.62,.66),(.94,.92,.86),(.84,.44,.58),(.34,.50,.78)]
    def hs(x,y,k,c,d,zz):
        pl([(x-k,y),(x+k,y),(x+k,y+1.5*k),(x-k,y+1.5*k)],zz,c);pl([(x-1.25*k,y+1.45*k),(x+1.25*k,y+1.45*k),(x,y+2.7*k)],zz+.0003,d);pl([(x-.26*k,y),(x+.26*k,y),(x+.26*k,y+.9*k),(x-.26*k,y+.9*k)],zz+.0003,(.18,.14,.14));[pl([(x+s*.66*k-.16*k,y+.6*k),(x+s*.66*k+.16*k,y+.6*k),(x+s*.66*k+.16*k,y+1.05*k),(x+s*.66*k-.16*k,y+1.05*k)],zz+.0003,(.96,.96,.92)) for s in(-1,1)]
    for i in range(7):hs(-.37+.118*i,.008+.032*sin(4.2*(.08+.13*i)+2.4)-.02*(i%2),.021,cs[i%6],(.56,.16,.12),z+.0015)
    for i in range(6):hs(-.36+.142*i,-.155+.022*(i%2),.033,cs[(i+2)%6],(.50,.18,.14) if i%2 else (.24,.30,.34),z+.0033)
    for x,y,k in((-.29,-.235,1.),(.05,-.25,1.1),(.33,-.23,.95)):
        pl([(x-.005,y),(x+.005,y),(x+.012,y+.13*k),(x+.005,y+.13*k)],z+.0054,(.34,.22,.12))
        for a in np.linspace(-.5,3.6,8):c,s=cos(a),sin(a);b=.062*k;pl([(x+.008,y+.13*k),(x+.008+b*.5*c-.009*s,y+.13*k+b*.5*s+.009*c),(x+.008+b*c,y+.13*k+b*s-.016),(x+.008+b*.5*c+.009*s,y+.13*k+b*.5*s-.009*c)],z+.0057,(.06,.28,.12))
    return m
# ---- music
def bnz():   # a banza: a long-necked string instrument with a gourd body, lying back on a little stand
    m=M();o=M();L(o,'oak',[(0,-.10),(.06,-.088),(.105,-.05),(.118,0),(.112,.004)],(0,0,0),(.60,.36,.14),36);L(o,'matte',[(.113,.002),(.110,.006),(0,.006)],(0,0,0),(.88,.80,.64),36);[S(o,'brass',.004,(.116*cos(a),-.004,.116*sin(a)),BZ,1,6) for a in np.linspace(0,2*pi,21)[:-1]]
    b_(o,'oak',.040,.018,.50,0,.006,-.33,MH,.005);b_(o,'oak',.052,.016,.12,0,.000,-.61,MH,.006);b_(o,'oak',.05,.010,.008,0,.012,.045,ML,.002)
    for i in range(4):x=-.0135+.009*i;rod(o,'steel' if 0 else 'cotton',(x,.018,.045),(x*.9,.0185,-.56),.0009,(.92,.88,.76),4)
    for s in(-1,1):
        for z in(-.585,-.635):rod(o,'oak',(s*.022,.0,z),(s*.055,.0,z),.005,ML,7);S(o,'oak',.010,(s*.060,0,z),ML,.8,8)
    m.merge(o,(0,.165,.02),0,1,pi/2-.22)
    for s in(-1,1):rod(m,'black',(s*.09,.008,.13),(s*.09,.06,.10),.006,FE,7);rod(m,'black',(s*.09,.008,.13),(s*.10,.008,-.16),.006,FE,7);rod(m,'black',(s*.10,.008,-.16),(s*.05,.42,-.115),.006,FE,7);T(m,'black',[(s*.09,.045,.10),(s*.085,.045,.02),(s*.095,.008,-.06)],.006,7,FE)
    rod(m,'black',(-.05,.42,-.115),(.05,.42,-.115),.006,FE,7);rod(m,'black',(-.10,.008,-.16),(.10,.008,-.16),.006,FE,7);return m
def mnb():   # a bass box: sit on it and pluck the steel tongues over the round hole
    m=M();W,D,H=.50,.30,.42;b_(m,'oak',W,H,D,0,H/2+.012,0,ML,.010);[b_(m,'oak',.05,.014,.05,s*.20,.007,z*.11,MD,.004) for s in(-1,1) for z in(-1,1)];zf=D/2+.0005;L(m,'matte',[(0,0),(.078,0),(.078,.0015),(0,.0015)],(0,0,0),(.02,.015,.012),36) if 0 else None;o=M();L(o,'matte',[(0,.0012),(.080,.0012),(.080,0),(0,0)][::-1],(0,0,0),(.02,.014,.010),36);ring(o,'oak',.082,.005,(0,.001,0),MD,36,0,6);m.merge(o,(0,.25,zf),0,1,pi/2)
    for y,h in((.315,.022),(.345,.016)):b_(m,'oak',.27,h,.022,0,y,zf+.010,MD,.003)
    for i in range(6):x=-.10+.04*i;h=.16-.013*abs(i-2);b_(m,'steel',.021,h,.003,x,.352-h/2+.01,zf+.024,(.74,.75,.76),.001)
    for s in(-1,1):b_(m,'gloss',.05,H-.05,.002,s*(W/2-.05),H/2+.012,zf,TQ,0);b_(m,'gloss',.012,H-.05,.0025,s*(W/2-.088),H/2+.012,zf,YE,0)
    return m
# ---- lamps
def globe_(m,x,y,z,r,C=LG):S(m,'glow',r,(x,y,z),C,1.06,18)
def chd():   # a brass chandelier: a turned stem, six curved arms, opal tulips
    m=M();y=-.66;L(m,'brass',[(0,-.03),(.03,-.03),(.060,-.008),(.060,0),(0,0)],(0,0,0),BZ,26);rod(m,'brass',(0,-.02,0),(0,-.34,0),.006,BZ,8);L(m,'brass',[(0,-.20),(.016,-.18),(.045,-.12),(.030,-.07),(.016,0),(.034,.05),(.050,.10),(.024,.17),(.012,.26),(.020,.30),(0,.34)],(0,y-.02,0),BZ,26)
    for i in range(6):
        a=2*pi*i/6+.26;c,s=cos(a),sin(a);T(m,'brass',[(.03*c,y-.02,.03*s),(.14*c,y-.10,.14*s),(.26*c,y-.07,.26*s),(.315*c,y+.01,.315*s),(.32*c,y+.045,.32*s)],.0075,9,BZ);T(m,'brass',[(.10*c,y-.083,.10*s),(.15*c,y-.02,.15*s),(.20*c,y-.02,.20*s),(.205*c,y-.055,.205*s)],.005,7,BZ);L(m,'brass',[(0,0),(.012,0),(.034,.012),(.030,.018),(0,.018)],(.32*c,y+.045,.32*s),BZ,20)
        L(m,'glow',[(0,.0),(.020,.0),(.040,.028),(.044,.060),(.058,.095),(.054,.095),(.036,.060),(0,.020)],(.32*c,y+.063,.32*s),LG,22)
    return m
def pen():   # a hanging hall lantern: fretted frame, four glass sides
    m=M();W,H=.24,.34;y=-.60;L(m,'black',[(0,-.02),(.045,-.02),(.05,0),(0,0)],(0,0,0),FE,22);rod(m,'black',(0,-.02,0),(0,y+H+.02-.0,0),.005,FE,7);[T(m,'black',[(0,y+H+.04,0),(a*W*.3,y+H+.03,b*W*.3),(a*W*.47,y+H-.01,b*W*.47)],.005,7,FE) for a in(-1,1) for b in(-1,1)]
    for a in(-1,1):
        for b in(-1,1):b_(m,'black',.014,H,.014,a*W/2,y+H/2,b*W/2,FE,.002);S(m,'black',.011,(a*W/2,y-.008,b*W/2),FE,1.3,8)
    for q in range(4):
        o=M();[b_(o,'black',W,.014,.014,0,yy,0,FE,.002) for yy in(.0,H)];fr(o,W-.01,.060,0,H-.036,0,FE,'black',.006,4);f_(o,'clear',W-.012,H-.07,.003,0,(H-.07)/2,0,(.95,.95,.92));m.merge(o,(W/2*sin(q*pi/2),y,W/2*cos(q*pi/2)),q*pi/2)
    cy(m,'brass',.022,.03,(0,y+.02,0),BZ,16);b_(m,'black',W,.008,.018,0,y+.012,0,FE,.001);S(m,'glow',.045,(0,y+.10,0),LG,1.25,16);return m
def cei():   # a flush ceiling lamp: an opal bowl in a fretted ring
    m=M();L(m,'gloss',[(0,-.020),(.205,-.020),(.215,-.010),(.215,0),(0,0)],(0,0,0),(1,1,1),44);ring(m,'gloss',.19,.012,(0,-.026,0),(1,1,1),44,0,8);[S(m,'gloss',.013,(.212*cos(a),-.022,.212*sin(a)),(1,1,1),1,8) for a in np.linspace(0,2*pi,25)[:-1]];L(m,'glow',[(0,-.118),(.06,-.112),(.12,-.090),(.165,-.050),(.178,-.022)],(0,0,0),LG,40);S(m,'brass',.012,(0,-.122,0),BZ,1,10);return m
def sco():   # a wall lamp: a brass arm and an opal tulip turned up. origin: wall, middle
    m=M();o=M();L(o,'brass',[(0,0),(.052,0),(.050,.008),(.030,.016),(0,.018)],(0,0,0),BZ,28);m.merge(o,(0,-.05,0),0,1,pi/2);T(m,'brass',[(0,-.05,.015),(0,-.085,.07),(0,-.070,.115),(0,-.020,.125)],.007,9,BZ);T(m,'brass',[(0,-.066,.040),(0,-.030,.060),(0,-.036,.085),(0,-.058,.080)],.0045,7,BZ);L(m,'brass',[(0,0),(.014,0),(.038,.012),(.034,.020),(0,.020)],(0,-.022,.125),BZ,22);L(m,'glow',[(0,0),(.024,0),(.046,.032),(.050,.070),(.068,.110),(.064,.110),(.042,.070),(0,.020)],(0,-.002,.125),LG,26);return m
def lan():   # a gallery lantern: a painted iron box with a fretted crown. origin: wall, middle
    m=M();C=(1,1,1);b_(m,'gloss',.075,.34,.012,0,0,.006,C,.004);T(m,'gloss',[(0,.13,.012),(0,.175,.06),(0,.170,.125),(0,.135,.14)],.009,9,C);z=.14;W=.145;H=.20
    for a in(-1,1):
        for b in(-1,1):b_(m,'gloss',.010,H,.010,a*W/2,-.02,z+b*W/2,C,.002)
    for y in(-.12,.08):b_(m,'gloss',W+.022,.012,W+.022,0,y,z,C,.003)
    for q in range(4):o=M();f_(o,'clear',W-.01,H-.01,.002,0,-.02,0,(.95,.95,.92));[S(o,'gloss',.010,(x,.096,.006),C,1.2,7) for x in(-.06,-.03,0,.03,.06)];m.merge(o,(W/2*sin(q*pi/2),0,z+W/2*cos(q*pi/2)),q*pi/2)
    L(m,'gloss',[(.105,.084),(.070,.115),(.030,.130),(.012,.145),(0,.155)],(0,0,z),C,4) if 0 else L(m,'gloss',[(0,.084),(.090,.084),(.060,.115),(.026,.130),(.010,.146),(0,.152)],(0,0,z),C,24);S(m,'glow',.038,(0,-.03,z),LG,1.3,14);cy(m,'brass',.016,.03,(0,-.113,z),BZ,14);return m
def shade(m,x,y,z,r0,r1,h):
    L(m,'shade',[(r0-.004,0),(r0,0),(r1,h),(r1-.004,h)],(x,y,z),(.96,.90,.76),40);ring(m,'cotton',r0,.004,(x,y+.004,z),CR,40,0,5);ring(m,'cotton',r1,.004,(x,y+h-.004,z),CR,40,0,5)
def flo():   # a floor lamp on a turned mahogany post
    m=M();turn(m,0,0,.05,1.30,.028,MH);L(m,'oak',[(0,0),(.15,0),(.155,.014),(.13,.034),(.06,.052),(.04,.075),(0,.08)],(0,0,0),MH,40);cy(m,'brass',.008,.16,(0,1.28,0),BZ,10);S(m,'glow',.038,(0,1.47,0),LG,1.1,14);shade(m,0,1.34,0,.22,.155,.27);return m
def lmp():   # a table lamp on a painted jug
    m=M();L(m,'ceramic',[(0,0),(.052,0),(.080,.045),(.086,.090),(.060,.145),(.030,.172),(.034,.190),(0,.190)],(0,0,0),(1,1,1),34);[ring(m,'ceramic',r,.004,(0,y,0),c,32,0,5) for y,r,c in((.120,.074,YE),(.132,.068,CR),(.030,.070,YE))];cy(m,'brass',.006,.09,(0,.185,0),BZ,10);S(m,'glow',.028,(0,.290,0),LG,1.1,12);shade(m,0,.230,0,.145,.095,.18);return m
def hib():   # a hibiscus bush in flower in a tub
    m=M();L(m,'matte',[(0,0),(.15,0),(.19,.26),(.20,.28),(.19,.30),(.17,.30),(.165,.26),(0,.25)],(0,0,0),(.60,.28,.16),36);L(m,'soil',[(0,.262),(.17,.262),(0,.2625)],(0,0,0),(.10,.06,.04),24);r=np.random.default_rng(3);tips=[]
    for i in range(11):a=i*2.4;q=.10+.20*(i%4)/3;h=.62+.34*((i*5)%7)/7;P=[(.02*cos(a),.25,.02*sin(a)),(q*.5*cos(a),.25+(h-.25)*.5,q*.5*sin(a)),(q*cos(a),h,q*sin(a))];T(m,'oak',P,.007,6,(.28,.20,.12));tips.append((P[2],a));tips.append((P[1],a+1.3))
    for (P,a) in tips:
        for k in range(13):
            b=a+k*2.4;l=.085+.02*(k%3);e=-.25+.5*((k*3)%7)/7;d=np.array((cos(b)*cos(e),sin(e)+.15,sin(b)*cos(e)));s=np.array((-sin(b),0,cos(b)))*l*.34;p=np.array(P)+d*.035+np.array((0,(k%5-2)*.035,0));g=.8+.4*r.random();V=np.array([p,p+d*l*.45+s,p+d*l+(0,-.01,0),p+d*l*.45-s]);F=np.array([(0,2,1),(0,3,2),(0,1,2),(0,2,3)]);m.add('leafm',V,F,V[:,[0,2]]*6,np.tile((.045*g,.17*g,.045*g),(4,1)))
    for j in range(8):
        P,a=tips[j*2];d=np.array((cos(a),.45,sin(a)));d/=np.linalg.norm(d);u=np.cross(d,(0,1,0));u/=np.linalg.norm(u);v=np.cross(u,d);c0=np.array(P)+d*.085;col=CR if j%3 else PK
        for k in range(5):b=2*pi*k/5;e=u*cos(b)+v*sin(b);s=np.cross(d,e);V=np.array([c0,c0+e*.034+s*.026+d*.016,c0+e*.062+s*.020+d*.012,c0+e*.062-s*.020+d*.012,c0+e*.034-s*.026+d*.016]);F=np.array([(0,1,2),(0,2,3),(0,3,4)]);F=np.r_[F,F[:,::-1]];m.add('petal',V,F,V[:,:2],np.tile(col,(5,1)))
        T(m,'petal',[tuple(c0),tuple(c0+d*.05)],.0032,5,YE);S(m,'petal',.007,tuple(c0+d*.054),YE,1,6)
    return m
S_='Haitian gingerbread house';_h='haiti caribbean island port-au-prince gingerbread';_w=['#ffffff','#e9c79a','#8fa6a2','#d8d2c8'];_1=['#ffffff'];_p=['#4fb3a9','#e8a33d','#d9654f','#f4efe2','#5b86b8','#7fa35a']
add12(S_,'Seating',[('hg_cha','Ladder-back chair with a straw seat','dining side '+_h,cha,_w),('hg_chp','Painted chair with a straw seat','dining kitchen bright color '+_h,lambda:cha((1,1,1),mat='gloss'),_p),('hg_arm','Armchair with a straw seat','reading desk '+_h,lambda:cha(MH,1),_w),('hg_rok','Rocking chair with a straw seat','rocker gallery porch '+_h,lambda:cha((1,1,1),0,1,'gloss'),_p),('hg_set','Settee with a fretwork back','couch sofa bench parlor '+_h,sett,_w),('hg_bnc','Gallery bench with a fretwork back','porch garden seat '+_h,bnc,['#f4efe2','#4fb3a9','#d9654f','#e8a33d'])])
add12(S_,'Tables',[('hg_par','Round parlor table on a turned column','side center '+_h,par,_w),('hg_tab','Dining table with turned legs','long '+_h,tab,_w),('hg_dsk','Writing table with a fretwork rail','desk drawers study '+_h,dsk,_w),('hg_nst','Bedside cupboard with a louvered door','nightstand '+_h,nst,_w)])
add12(S_,'Beds',[('hg_bed','Wide bed with a fretwork head','double queen mahogany '+_h,bed,_w),('hg_sgl','Narrow bed with a fretwork head','single twin child guest '+_h,lambda:bed(.96),_w)])
add12(S_,'Storage',[('hg_war','Wardrobe with louvered doors','closet armoire clothes '+_h,war,_w),('hg_sid','Sideboard with a fretwork back','buffet dresser dishes '+_h,sid,_w),('hg_scr','Louvered folding screen','room divider '+_h,scr,['#f4efe2','#4fb3a9','#d9654f','#e8a33d']),('hg_bas','Striped straw market basket','tote handles color '+_h,bas,_1)])
add12(S_,'Storage',[('hg_shf','Little wall shelf with a fretwork edge','display bracket '+_h,shf,['#f4efe2','#4fb3a9','#d9654f','#e8a33d'])],'w')
add12(S_,'Kitchen',[('hg_kit','Painted kitchen cupboard with louvered doors','counter cabinet base '+_h,lambda:kitu(0),_p),('hg_snk','Kitchen sink with louvered doors','basin cabinet brass taps '+_h,lambda:kitu(1),_p),('hg_pil','Tall wooden mortar and pestle','pound grind spices '+_h,pil,_w)])
add12(S_,'Dishes',[('hg_cof','Enamel coffee pot and two cups','tray breakfast '+_h,cof,_1),('hg_bwl','Carved wooden bowl with handles','fruit bread mahogany '+_h,bwl,_w)])
add12(S_,'Food',[('hg_sou','Pot of pumpkin soup and two bowls','joumou squash new year dinner '+_h,sou,_1),('hg_man','Plate of mangoes','fruit cut ripe '+_h,man,_1)])
add12(S_,'Little things',[('hg_hou','Painted model of a gingerbread house','miniature tower toy '+_h,hou,_p)])
add12(S_,'Wall art',[('hg_met','Tree of birds cut from a metal drum','iron steel sculpture round '+_h,met,_1),('hg_fis','Two fish cut from metal','iron steel sculpture sea '+_h,fis,_1),('hg_pnt','Painting of houses on a hillside','bright color landscape sea palms '+_h,pnt,_p)],'w')
add12(S_,'Music',[('hg_bnz','Banza, a gourd banjo','string instrument pluck '+_h,bnz,_1),('hg_mnb','Bass box with steel tongues','thumb piano plucked seat rhythm '+_h,mnb,_1)])
add12(S_,'Play',[('hg_kay','Board for the counting game kay','mancala seeds two players '+_h,kay,_w),('hg_osl','Oslè, a throwing game with five little bones','jacks knucklebones catch '+_h,osl,_1),('hg_mar','Bag of marbles','glass shoot game '+_h,mar,_1)])
add12(S_,'Plants',[('hg_hib','Hibiscus in flower','bush red pink tub garden '+_h,hib,_1)])
add12(S_,'Lamps',[('hg_chd','Brass chandelier with six tulip lights','dining parlor '+_h,chd,_1),('hg_pen','Hanging hall lantern with fretwork','gallery porch glass iron '+_h,pen,_1),('hg_cei','Flush ceiling lamp with a beaded ring','bowl opal '+_h,cei,['#f4efe2','#4fb3a9','#d9654f'])],'c')
add12(S_,'Lamps',[('hg_sco','Brass wall lamp with a tulip shade','sconce '+_h,sco,_1),('hg_lan','Gallery wall lantern','outdoor porch iron painted '+_h,lan,['#2b2f30','#f4efe2','#4fb3a9','#d9654f'])],'w')
add12(S_,'Lamps',[('hg_flo','Floor lamp on a turned post','standing reading '+_h,flo,_w),('hg_lmp','Table lamp on a painted jug','bedside desk '+_h,lmp,_p)])
LAMP.update(hg_chd=(-.57,1.5),hg_pen=(-.50,1.0),hg_cei=(-.10,1.2),hg_sco=(.5,.7),hg_lan=(.5,1.0),hg_flo=(.8,1.0),hg_lmp=(.6,.7))
KIT2+=KIT12[K151:]
import opener
for _i,_f in dict(hg_nst=nst,hg_war=war,hg_dsk=dsk,hg_sid=sid,hg_kit=lambda o:kitu(0,o),hg_snk=lambda o:kitu(1,o)).items():opener.OWN[_i]=lambda _f=_f:_f(1)
