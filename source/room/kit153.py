"""Furniture and things for a New Zealand villa, lived in today: warm red-brown timber, iron and brass, painted kitchen cupboards, a coal range, a washhouse copper, and plants of the country's gardens. Our own designs; nothing is copied from a maker, and nothing uses Māori patterns or emblems."""
_x0=open(__file__.replace('kit2.py','kit150.py')).read();exec(_x0[_x0.index('from math'):_x0.index('# ---- helpers')]);exec(_x0[_x0.index('def PI_'):_x0.index('def coil')]);MH=(.27,.105,.040);_x1=open(__file__.replace('kit2.py','kit151.py')).read();exec(_x1[_x1.index('def fr('):_x1.index('# ---- seats')]);K153=len(KIT12)
RW=(.27,.105,.040);RD=(.15,.055,.024);RL=(.40,.19,.085);WH=(.90,.88,.82);FE=(.085,.085,.085);BZ=(.64,.46,.19);LG=(1,.88,.68);GN=(.10,.24,.14);BU=(.14,.24,.38);RE=(.48,.09,.08);CM=(.86,.78,.60);ZN=(.60,.62,.62)
def leg_(m,x,z,y0,y1,r,C=RW,mat='oak'):   # a turned leg with a ring, a reeded swell and a small foot
    h=y1-y0;L(m,mat,[(0,0),(r*.55,0),(r*.8,h*.04),(r*.5,h*.10),(r*.75,h*.16),(r*.95,h*.55),(r*.7,h*.78),(r*1.15,h*.83),(r*.7,h*.88),(r*.9,h),(0,h)],(x,y0,z),C,22)
def tgv(m,w,h,x,y,z,C,mat='gloss',n=None,t=.016):   # narrow upright boards side by side
    n=n or max(2,round(w/.075));[b_(m,mat,w/n-.004,h,t,x-w/2+w*(i+.5)/n,y,z,C,.003) for i in range(n)]
def fd(m,mat,r,x,y,z,C,n=14):o=M();L(o,mat,[(0,0),(r,0),(r*.8,r*.16),(0,r*.2)][0:0]+[(r,0),(r*.75,r*.14),(0,r*.18)],(0,0,0),C,n);m.merge(o,(x,y,z),0,1,pi/2)   # a low round boss facing forward
def cr(P,k=5):   # a smooth line through the points
    P=[np.array(p,float) for p in P];Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]];o=[]
    for a,b,c,d in zip(Q,Q[1:],Q[2:],Q[3:]):
        for i in range(k):t=i/k;o.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return o+[tuple(P[-1])]
def dor_(m,x,y,z,w,h,s,a,C=RW,mat='oak',kind='p',knob=BZ):   # a framed door hung at x, opening to s: panel, boards, mirror or glass
    d=M();u=s*w/2
    for q in(.026,w-.026):b_(d,mat,.052,h,.022,s*q,h/2,0,C,.003)
    for q in(.028,h-.028):b_(d,mat,w-.10,.056,.020,u,q,0,C,.003)
    if kind=='p':b_(d,mat,w-.10,h-.11,.010,u,h/2,-.002,C,.002);b_(d,mat,w-.17,h-.19,.016,u,h/2,.002,C,.005)
    elif kind=='b':tgv(d,w-.10,h-.11,u,h/2,-.001,C,mat,None,.012)
    elif kind=='m':f_(d,mat,w-.09,h-.10,.008,u,h/2,-.004,RD);f_(d,'mirror',w-.102,h-.112,.004,u,h/2,.003,(.95,.95,.95))
    elif kind=='g':f_(d,'clear',w-.10,h-.11,.003,u,h/2,0,(.93,.95,.93));b_(d,mat,.014,h-.11,.012,u,h/2,0,C,.001)
    elif kind=='z':f_(d,'steel',w-.10,h-.11,.003,u,h/2,0,ZN);[f_(d,'black',.007,.007,.0045,u-(w-.13)/2+(w-.13)*i/11,.075+(h-.15)*j/(round((h-.15)/.028)),0,(.02,.02,.02)) for i in range(12) for j in range(round((h-.15)/.028)+1)]
    S(d,'brass',.012,(s*(w-.026),h*.55,.022),knob,1,10);m.merge(d,(x,y,z),a)
# ---- seats
def cha():   # a kitchen chair: spindles under a pressed top rail, a round-cornered wooden seat
    m=M();W,D,H=.42,.41,.455;C=RW;b_(m,'oak',W,.032,D,0,H-.016,0,C,.015);b_(m,'oak',W-.07,.006,D-.08,0,H+.002,.005,RL,.003)
    for s in(-1,1):
        for z in(-1,1):o=M();leg_(o,0,0,0,H-.03,.021,C);m.merge(o,(s*(W/2-.035),0,z*(D/2-.035)),0,1,-z*.05,s*.05)
        rod(m,'oak',(s*(W/2-.025),.17,-D/2+.03),(s*(W/2-.025),.17,D/2-.03),.009,C,8)
    for y in(.13,.21):rod(m,'oak',(-W/2+.03,y,D/2-.025),(W/2-.03,y,D/2-.025),.010,C,8)
    o=M()
    for s in(-1,1):leg_(o,s*(W/2-.03),0,0,.50,.017,C);S(o,'oak',.021,(s*(W/2-.03),.515,0),C,1.2,12)
    for i in range(6):x=-.122+.0488*i;L(o,'oak',[(0,0),(.007,0),(.011,.12),(.007,.20),(.012,.235),(.007,.27),(0,.33)],(x,0,0),C,10)
    b_(o,'oak',W-.05,.028,.018,0,.335,0,C,.005);b_(o,'oak',W-.05,.110,.016,0,.430,0,C,.008);S(o,'oak',.030,(0,.43,.007),C,.25,14) if 0 else ring(o,'oak',.030,.005,(0,.43,.010),RL,20,pi/2,6)
    for s in(-1,1):ring(o,'oak',.019,.004,(s*.085,.43,.009),RL,16,pi/2,6);S(o,'oak',.006,(s*.135,.43,.009),RL,1,7)
    S(o,'oak',.010,(0,.43,.010),RL,1,10);m.merge(o,(0,H,-D/2+.035),0,1,-.14);return m
def but_(o,mat,W,H,z,C,nx,ny,y0=0,e=.006):   # covered buttons in a diamond pattern
    for j in range(ny):
        for i in range(nx-(j%2)):S(o,mat,.0095,(-W/2+W*(i+.5+(j%2)*.5)/nx,y0+H*(j+.5)/ny,z),C,1,8)
def arm(W=.74,set_=0):   # a buttoned armchair on turned legs; set_: a couch with one raised end
    m=M();D,H=.74,.42;C=(1,1,1);DK=(.72,.72,.72)
    if set_:W=1.78
    for s in(-1,1):leg_(m,s*(W/2-.07),D/2-.08,0,.20,.030,RW);cy(m,'brass',.014,.02,(s*(W/2-.07),0,D/2-.08),BZ,n=14);b_(m,'oak',.045,.20,.045,s*(W/2-.08),.10,-D/2+.08,RW,.006)
    b_(m,'oak',W-.06,.05,D-.08,0,.215,0,RW,.008);b_(m,'oak',W-.03,.030,.030,0,.215,D/2-.035,RW,.010)
    PI_(m,'velvet',W-.09,.20,D-.05,(0,.33,.015),C,.06,6,.03)
    if not set_:
        o=M();PI_(o,'velvet',W-.10,.62,.17,(0,.30,0),C,.07,6,.03);but_(o,'velvet',W-.20,.42,.096,DK,4,4,.12);m.merge(o,(0,.38,-D/2+.11),0,1,-.16)
        o=M();b_(o,'oak',W-.18,.045,.035,0,.635,.01,RW,.015);crest(o,.34,.10,0,.655,.02,RW,'oak',.018);m.merge(o,(0,.38,-D/2+.09),0,1,-.16)
        for s in(-1,1):
            PI_(m,'velvet',.13,.17,D-.16,(s*(W/2-.065),.49,.00),C,.05,6,.02);T(m,'oak',[(s*(W/2-.065),.60,-D/2+.16),(s*(W/2-.065),.60,D/2-.14),(s*(W/2-.065),.585,D/2-.09),(s*(W/2-.065),.54,D/2-.075),(s*(W/2-.065),.22,D/2-.075)],.019,10,RW)
    else:
        o=M();PI_(o,'velvet',.19,.52,D-.10,(0,.24,0),C,.08,6,.03);m.merge(o,(-W/2+.13,.38,0),0,1,0,.20);o=M();L(o,'velvet',[(0,0),(.08,0),(.095,.02),(.095,D-.15),(.08,D-.13),(0,D-.13)],(0,0,0),C,24);m.merge(o,(-W/2+.055,.885,-D/2+.065),0,1,pi/2)
        for s,x in((-1,-W/2+.055),):ring(m,'oak',.060,.010,(x,.885,D/2-.062),RW,26,pi/2,8);S(m,'oak',.022,(x,.885,D/2-.060),RW,.6,12)
        o=M();PI_(o,'velvet',W*.66,.40,.14,(0,.20,0),C,.06,6,.03);but_(o,'velvet',W*.60,.26,.082,DK,7,2,.08);b_(o,'oak',W*.68,.040,.045,0,.43,-.01,RW,.014);crest(o,.42,.12,0,.45,-.01,RW,'oak',.020);m.merge(o,(-W*.13,.40,-D/2+.10),0,1,-.12)
        for c,x,a in((BU,-.50,.3),(CM,-.24,-.1)):o=M();PI_(o,'cotton',.40,.38,.14,(0,0,0),c,.06,6,.03);m.merge(o,(x,.62,-.13),a,1,-.28)
    return m
def ver():   # a long verandah bench: slats that curve up into the back, iron-look painted ends
    m=M();W=1.60;C=(1,1,1);P=[(.27,.415),(.20,.435),(.10,.430),(0,.420),(-.10,.415),(-.17,.435),(-.205,.50),(-.225,.58),(-.245,.66),(-.265,.74),(-.285,.82),(-.31,.89)]
    for i,(z,y) in enumerate(P):
        a=P[max(i-1,0)];b=P[min(i+1,len(P)-1)];o=M();b_(o,'gloss',W,.020,.062,0,0,0,C,.006);m.merge(o,(0,y,z),0,1,atan2(b[1]-a[1],-(b[0]-a[0])) )
    for x in(-W/2+.10,0,W/2-.10):
        T(m,'gloss',[(x,0,.28),(x,.20,.245),(x,.395,.255)],.020,8,C);T(m,'gloss',[(x,.0,-.33),(x,.22,-.22),(x,.395,-.18)],.020,8,C);T(m,'gloss',[(x,y-.018,z-.006) for z,y in P],.016,8,C);T(m,'gloss',[(x,.16,.25),(x,.25,.02),(x,.17,-.24)],.012,8,C)
        if x:T(m,'gloss',[(x,.40,.255),(x,.56,.27),(x,.645,.22),(x,.655,.05),(x,.650,-.12),(x,.66,-.245)],.018,10,C);ring(m,'gloss',.055,.010,(x,.535,.13),C,20,0,6) if 0 else None
    return m
def stl():   # a small stool with a handle hole
    m=M();W,D,H=.38,.26,.28;b_(m,'oak',W,.028,D,0,H-.014,0,RL,.010);b_(m,'matte',.10,.002,.030,0,H+.0006,0,(.03,.02,.015),.0005)
    for s in(-1,1):b_(m,'oak',.024,H-.03,D-.05,s*(W/2-.055),(H-.03)/2,0,RL,.005)
    for z in(-1,1):b_(m,'oak',W-.10,.050,.018,0,H-.060,z*(D/2-.035),RL,.004)
    return m
# ---- tables and cupboards
def tab(W=2.0,D=1.02,H=.75):   # a dining table on four thick turned legs with brass casters
    m=M();top(m,W,D,H,RW,.036)
    for s in(-1,1):
        b_(m,'oak',W-.24,.10,.026,0,H-.086,s*(D/2-.085),RW,.004);b_(m,'oak',.026,.10,D-.24,s*(W/2-.085),H-.086,0,RW,.004)
        for z in(-1,1):b_(m,'oak',.098,.14,.098,s*(W/2-.10),H-.104,z*(D/2-.10),RW,.006);leg_(m,s*(W/2-.10),z*(D/2-.10),.05,H-.17,.052);cy(m,'brass',.024,.030,(s*(W/2-.10),.025,z*(D/2-.10)),BZ,n=16);o=M();cy(o,'brass',.022,.018,(0,-.009,0),BZ,n=16);m.merge(o,(s*(W/2-.10),.022,z*(D/2-.10)),0,1,0,pi/2)
    return m
def ktb():   # a scrubbed kitchen table: a pale thick top, a painted frame, one shallow drawer
    m=M();W,D,H=1.50,.84,.76;C=(1,1,1);P_=(.66,.48,.28);[b_(m,'oak',W,.034,D/5-.003,0,H-.017,D*(i-2)/5,P_,.005) for i in range(5)]
    for s in(-1,1):b_(m,'gloss',W-.20,.11,.024,0,H-.090,s*(D/2-.07),C,.003);b_(m,'gloss',.024,.11,D-.20,s*(W/2-.08),H-.090,0,C,.003);[(b_(m,'gloss',.076,.16,.076,s*(W/2-.08),H-.114,z*(D/2-.08),C,.005),leg_(m,s*(W/2-.08),z*(D/2-.08),0,H-.19,.038,C,'gloss')) for z in(-1,1)]
    drw(m,.46,.085,0,H-.090,D/2-.062,0,C,.3,'gloss');return m
def occ():   # an eight-sided side table with fretted corners and a low shelf
    m=M();R,H=.33,.70
    for y,r,t in((H-.026,R,.026),(.24,R*.60,.018)):L(m,'oak',[(0,0),(r-.006,0),(r,.006),(r,t-.006),(r-.006,t),(0,t)],(0,y,0),RW,8)
    for k in range(4):
        a=pi/4+pi/2*k;c,s=cos(a),sin(a);o=M();leg_(o,0,0,0,H-.03,.019);m.merge(o,(c*.235,0,s*.235),0,1,-s*.03,c*.03);a2=pi/2*k;o=M();fr(o,.27,.085,0,0,0,RW,'oak',.012,3);m.merge(o,(sin(a2)*.170,H-.078,cos(a2)*.170),a2)
    return m
def dsk(o=0):   # a writing desk: turned legs, three drawers, a raised back with pigeonholes
    m=M();W,D,H=1.24,.62,.76;top(m,W,D,H,RW,.030);zf=D/2-.040
    for s in(-1,1):
        for z in(-1,1):b_(m,'oak',.056,.16,.056,s*(W/2-.05),H-.11,z*(D/2-.05),RW,.005);leg_(m,s*(W/2-.05),z*(D/2-.05),0,H-.19,.030)
        b_(m,'oak',.022,.13,D-.15,s*(W/2-.05),H-.105,0,RW,.003)
    for i in(-1,0,1):drw(m,.345,.105,i*.362,H-.098,zf,.20 if o and i==1 else 0,RW,.34)
    b_(m,'oak',W-.14,.13,.020,0,H-.105,-D/2+.05,RW,.003);b_(m,'oak',W-.14,.018,.028,0,H-.166,zf,RW,.003);f_(m,'oak',W-.13,.010,D-.11,0,H-.174,0,RD)
    zb=-D/2+.10;b_(m,'oak',W-.08,.20,.012,0,H+.10,-D/2+.022,RD,.002);b_(m,'oak',W-.05,.018,.18,0,H+.205,zb,RW,.004);[b_(m,'oak',.014,.195,.155,-W/2+.055+(W-.11)*i/6,H+.098,zb,RW,.002) for i in range(7)];crest(m,.50,.12,0,H+.215,-D/2+.030,RW,'oak',.014)
    for i,c in((1,WH),(4,CM)):[b_(m,'paper',.11,.004,.13,-W/2+.055+(W-.11)*(i+.5)/6,H+.004+.006*j,zb+.01,c,.001) for j in range(4)]
    return m
def nst(o=0):   # a bedside cupboard: a drawer over a paneled door
    m=M();W,D,H=.44,.38,.68;y0=.10;top(m,W,D,H,RW,.026);zf=D/2-.026
    for s in(-1,1):b_(m,'oak',.030,H-.03-y0,D-.04,s*(W/2-.028),y0+(H-.03-y0)/2,0,RW,.004);[leg_(m,s*(W/2-.035),z*(D/2-.04),0,y0+.01,.024) for z in(-1,1)]
    b_(m,'oak',W-.06,H-.03-y0,.012,0,y0+(H-.03-y0)/2,-D/2+.018,RD,0);b_(m,'oak',W-.06,.020,D-.05,0,y0+.01,0,RW,.003);b_(m,'oak',W-.07,.016,D-.05,0,H-.175,0,RW,.002);drw(m,W-.10,.115,0,H-.098,zf,.15 if o else 0,RW,.28);dor_(m,-W/2+.046,y0+.024,zf,W-.092,H-.215-y0,1,-1.75 if o else 0)
    if o:b_(m,'paper',.17,.030,.23,-.03,y0+.037,0,BU,.003);b_(m,'paper',.16,.026,.22,-.025,y0+.066,.005,RE,.003);PI_(m,'wool',.28,.07,.20,(0,y0+.12,0),CM,.03,4,.01)
    return m
def war(o=0):   # a wardrobe: a mirror door between two paneled sides, a deep drawer below, a curved cornice
    m=M();W,D,H=1.36,.58,2.06;y0=.40;zf=D/2-.022
    for s in(-1,1):b_(m,'oak',.026,H-.14,D-.04,s*(W/2-.030),.08+(H-.14)/2,-.01,RW,.004);[leg_(m,s*(W/2-.07),z*(D/2-.07),0,.09,.040) for z in(-1,1)];b_(m,'oak',.055,H-.14,.050,s*(W/2-.030),.08+(H-.14)/2,zf-.014,RW,.006)
    b_(m,'oak',W-.06,H-.14,.014,0,.08+(H-.14)/2,-D/2+.022,RD,0);b_(m,'oak',W-.04,.035,D-.03,0,.095,0,RW,.004);b_(m,'oak',W-.06,.026,D-.05,0,y0-.018,-.005,RW,.004);drw(m,W-.125,.255,0,.243,zf,.26 if o else 0,RW,.44)
    b_(m,'oak',W+.05,.030,D+.05,0,H-.060,0,RW,.010);b_(m,'oak',W+.10,.034,D+.08,0,H-.028,0,RW,.014);crest(m,.78,.20,0,H-.010,D/2-.02,RW,'oak',.022);w=.54;h=H-.10-y0-.01;sw=(W-.118-w)/2
    for s in(-1,1):
        x=s*(w/2+sw/2);b_(m,'oak',sw,h,.016,x,y0+h/2,zf-.006,RW,.003)
        for y,hh in((y0+h*.30,h*.48),(y0+h*.77,h*.34)):b_(m,'oak',sw-.10,hh,.012,x,y,zf+.006,RL,.006);b_(m,'oak',sw-.16,hh-.06,.012,x,y,zf+.012,RW,.008)
        ring(m,'oak',.055,.008,(x,y0+h*.77,zf+.020),RL,24,pi/2,6);b_(m,'oak',.020,h,.020,s*(w/2+.006),y0+h/2,zf,RW,.005)
    dor_(m,-w/2,y0+.004,zf+.006,w,h-.008,1,-1.9 if o else 0,RW,'oak','m')
    if o:
        b_(m,'oak',W-.09,.016,D-.08,0,1.74,-.02,IN,0);rod(m,'brass',(-W/2+.05,1.66,-.02),(W/2-.05,1.66,-.02),.011,BZ,10)
        for i,c in enumerate((WH,BU,CM,RE,GN,WH,(.20,.20,.22))):x=-.24+.08*i;PI_(m,'wool' if i%2 else 'cotton',.030,1.02 if i%2 else .78,.40,(x,1.60-(.51 if i%2 else .39),-.02),c,.014,3,.004);T(m,'black',[(x,1.60,-.02),(x,1.65,-.02),(x,1.682,-.02)],.003,6,FE)
        for i,c in enumerate((WH,CM,BU)):PI_(m,'wool',.44,.075,.36,(.0,1.79+.072*i-.0,-.02),c,.030,4,.010)
    return m
def dch(o=0):   # a duchess: a dressing chest with a tilting mirror between two small drawers
    m=M();W,D,H=1.08,.50,.80;y0=.09;zf=D/2-.022;top(m,W,D,H,RW,.030)
    for s in(-1,1):b_(m,'oak',.032,H-.03-y0,D-.04,s*(W/2-.030),y0+(H-.03-y0)/2,0,RW,.004);[leg_(m,s*(W/2-.05),z*(D/2-.06),0,y0+.01,.034) for z in(-1,1)]
    b_(m,'oak',W-.06,H-.03-y0,.014,0,y0+(H-.03-y0)/2,-D/2+.020,RD,0);b_(m,'oak',W-.06,.024,D-.04,0,y0+.012,0,RW,.003)
    for y,h in((.20,.19),(.415,.19)):drw(m,W-.104,h,0,y,zf,.22 if o and y>.3 else 0,RW,.40);b_(m,'oak',W-.08,.016,.03,0,y+h/2+.011,zf-.016,RW,.002)
    [drw(m,(W-.124)/2,.17,s*(W-.104)/4,.625,zf,.16 if o and s<0 else 0,RW,.40) for s in(-1,1)]
    if o:PI_(m,'cotton',.38,.05,.14,(-.12,.47,D/2+.09),WH,.02,4,.006);PI_(m,'wool',.28,.05,.14,(.25,.47,D/2+.09),BU,.02,4,.006)
    for s in(-1,1):b_(m,'oak',.19,.105,.20,s*(W/2-.12),H+.0525,-D/2+.13,RW,.006);b_(m,'oak',.15,.070,.010,s*(W/2-.12),H+.0525,-D/2+.233,RL,.004);S(m,'brass',.008,(s*(W/2-.12),H+.0525,-D/2+.243),BZ,1,8);leg_(m,s*.355,-D/2+.06,H,H+.70,.020);S(m,'oak',.024,(s*.355,H+.715,-D/2+.06),RW,1.1,12);S(m,'brass',.012,(s*.340,H+.45,-D/2+.06),BZ,1,8)
    q=M();w,h=.62,.78
    for s in(-1,1):b_(q,'oak',.045,h,.026,s*(w/2-.022),0,0,RW,.008)
    for y in(-h/2+.022,h/2-.022):b_(q,'oak',w,.045,.026,0,y,0,RW,.008)
    f_(q,'oak',w-.06,h-.06,.008,0,0,-.010,RD);f_(q,'mirror',w-.088,h-.088,.004,0,0,.002,(.95,.95,.95));crest(q,.46,.14,0,h/2+.004,0,RW,'oak',.018);m.merge(q,(0,H+.47,-D/2+.06),0,1,-.08);return m
def sid(o=0):   # a dining room sideboard: two drawers, two carved doors, a back with a mirror and little shelves on posts
    m=M();W,D,H=1.50,.52,.94;y0=.10;top(m,W,D,H,RW,.034);zf=D/2-.022
    for s in(-1,1):b_(m,'oak',.026,H-.03-y0,D-.04,s*(W/2-.030),y0+(H-.03-y0)/2,0,RW,.004);b_(m,'oak',.050,H-.03-y0,.044,s*(W/2-.030),y0+(H-.03-y0)/2,zf-.012,RW,.005);[leg_(m,s*(W/2-.06),z*(D/2-.07),0,y0+.01,.040) for z in(-1,1)]
    b_(m,'oak',W-.06,H-.03-y0,.014,0,y0+(H-.03-y0)/2,-D/2+.020,RD,0);b_(m,'oak',W-.05,.030,D-.04,0,y0+.015,0,RW,.004);b_(m,'oak',W-.10,.022,.034,0,H-.205,zf-.014,RW,.003);f_(m,'oak',W-.09,.012,D-.07,0,H-.212,0,IN);w=(W-.112)/2
    for s in(-1,1):drw(m,w-.030,.135,s*(w/2+.008),H-.113,zf,.22 if o and s<0 else 0,RW,.34);dor_(m,s*(W/2-.056),y0+.034,zf,w-.004,H-.222-y0-.036,-s,s*1.8 if o else 0)
    zb=-D/2+.030;b_(m,'oak',W-.06,.92,.016,0,H+.46,zb-.008,RW,.003);f_(m,'mirror',.72,.56,.004,0,H+.40,zb+.006,(.95,.95,.95))
    for s in(-1,1):b_(m,'oak',.05,.66,.026,s*.385,H+.40,zb+.008,RW,.006);b_(m,'oak',.28,.018,.19,s*(W/2-.17),H+.36,zb+.09,RW,.004);leg_(m,s*(W/2-.055),zb+.165,H,H+.352,.018);leg_(m,s*(W/2-.285),zb+.165,H,H+.352,.018);fr(m,.27,.09,s*(W/2-.17),H+.62,zb+.006,RL,'oak',.010,3)
    b_(m,'oak',.82,.045,.026,0,H+.095,zb+.008,RW,.006);b_(m,'oak',W-.02,.022,.20,0,H+.76,zb+.095,RW,.005);b_(m,'oak',W-.06,.05,.05,0,H+.735,zb+.02,RW,.01);fr(m,W-.10,.10,0,H+.845,zb+.010,RW,'oak',.014);b_(m,'oak',W-.02,.030,.060,0,H+.925,zb+.02,RW,.010);crest(m,.86,.20,0,H+.94,zb+.015,RW,'oak',.022)
    if o:
        for i in range(5):L(m,'ceramic',[(0,0),(.07,0),(.13,.022),(.126,.026),(.06,.008),(0,.008)],(-.34,y0+.032+.014*i,-.02),(WH,BU)[i%2],30)
        for i in range(3):L(m,'ceramic',[(0,0),(.05,0),(.10,.06),(.095,.06),(.045,.008),(0,.008)],(.30,y0+.032+.024*i,-.02),WH,28)
    return m
def drs(o=0):   # a kitchen dresser: board doors and two drawers below, three open plate shelves above, all painted
    m=M();W,D,H=1.40,.50,.90;C=(1,1,1);zf=D/2-.024;w=(W-.106)/2
    for s in(-1,1):b_(m,'gloss',.050,H-.04,D-.02,s*(W/2-.025),(H-.04)/2,-.01,C,.004)
    b_(m,'gloss',W-.09,.08,D-.06,0,.04,-.02,C,0);tgv(m,W-.09,H-.05,0,(H-.05)/2,-D/2+.014,C,n=14);b_(m,'oak',W+.03,.036,D+.02,0,H-.018,0,RL,.008);b_(m,'gloss',.05,.155,.03,0,H-.12,zf-.012,C,.003);b_(m,'gloss',W-.09,.024,.03,0,H-.205,zf-.012,C,.002)
    for s in(-1,1):drw(m,w-.030,.140,s*(w/2+.010),H-.120,zf,.20 if o and s>0 else 0,C,.34,'gloss');dor_(m,s*(W/2-.053),.088,zf,w-.002,H-.222-.088,-s,s*1.8 if o else 0,C,'gloss','b')
    d=.24;zb=-D/2+d/2;T_=2.02
    for s in(-1,1):b_(m,'gloss',.028,T_-H,d,s*(W/2-.020),(T_+H)/2,zb,C,.004);S(m,'gloss',.05,(s*(W/2-.02),H+.12,zb+d/2-.01),C,.01,6) if 0 else None
    tgv(m,W-.06,T_-H,0,(T_+H)/2,-D/2+.010,C,n=16,t=.012);b_(m,'gloss',W+.06,.035,d+.04,0,T_,zb+.01,C,.010);fr(m,W-.06,.07,0,T_-.055,zb+d/2-.012,C,'gloss',.012,16)
    for y in(1.24,1.56):b_(m,'gloss',W-.06,.020,d-.02,0,y,zb,C,.003);rod(m,'gloss',(-W/2+.04,y+.055,zb+d/2-.02),(W/2-.04,y+.055,zb+d/2-.02),.005,C,7) if 0 else b_(m,'gloss',W-.06,.008,.008,0,y+.014,-D/2+.09,C,.001)
    for i in range(6):x=-.53+.212*i;[S(m,'brass',.006,(x,y-.015,zb+d/2-.03),BZ,1,7) for y in(1.24,1.56)];ring(m,'brass',.010,.002,(x,1.222-.010,zb+d/2-.03),BZ,12,pi/2,5)
    if o:
        for i in range(3):L(m,'steel',[(0,0),(.11+.01*i,0),(.14,.03),(.145,.13),(.14,.13),(.135,.03),(.10,.008),(0,.008)],(-.34+.34*i,.088,-.03),(.74,.75,.76),30)
        b_(m,'oak',W-.11,.016,D-.10,0,.42,-.02,IN,0);[L(m,'ceramic',[(0,0),(.05,0),(.11,.045),(.105,.047),(.048,.010),(0,.010)],(-.36+.24*(i//4),.430+.020*(i%4),-.03),(WH,CM,WH,BU)[i%4],26) for i in range(16)]
    return m
def saf(o=0):   # a meat safe: a painted box with pierced zinc sides to let the air through, on legs
    m=M();W,D,H=.62,.46,1.12;y0=.42;C=(1,1,1);zf=D/2-.022
    for s in(-1,1):
        for z in(-1,1):b_(m,'gloss',.042,H-.02,.042,s*(W/2-.025),(H-.02)/2,z*(D/2-.025),C,.004)
        f_(m,'steel',.003,H-.10-y0,D-.09,s*(W/2-.020),y0+.03+(H-.10-y0)/2,0,ZN);[f_(m,'black',.0045,.007,.007,s*(W/2-.020),y0+.07+.045*j,-.15+.3*i/7,(.02,.02,.02)) for i in range(8) for j in range(13)];[b_(m,'gloss',.022,.04,D-.08,s*(W/2-.022),y,0,C,.003) for y in(y0+.02,H-.045)]
    b_(m,'gloss',W+.03,.026,D+.03,0,H-.010,0,C,.006);b_(m,'gloss',W-.05,.022,D-.04,0,y0+.012,0,C,.003);f_(m,'gloss',W-.08,H-.06-y0,.010,0,y0+(H-.06-y0)/2,-D/2+.018,C);b_(m,'oak',W-.07,.014,D-.06,0,y0+.33,0,IN,0)
    dor_(m,-W/2+.048,y0+.026,zf,W-.096,H-.052-y0,1,-1.8 if o else 0,C,'gloss','z')
    for y,x,c in((y0+.025,-.10,WH),(y0+.338,.06,CM)):L(m,'ceramic',[(0,0),(.08,0),(.12,.012),(.118,.016),(.075,.006),(0,.006)],(x,y,0),c,28);b_(m,'matte',.10,.06,.07,x,y+.040,0,(.86,.70,.34),.008)
    rod(m,'gloss',(-W/2+.03,.16,D/2-.025),(W/2-.03,.16,D/2-.025),.011,C,8);rod(m,'gloss',(-W/2+.03,.16,-D/2+.025),(W/2-.03,.16,-D/2+.025),.011,C,8);return m
def hal():   # a hall stand: pegs, a mirror, a small drawer, rails for umbrellas
    m=M();W,D,H=.98,.34,2.06;zb=-D/2+.030
    for s in(-1,1):b_(m,'oak',.050,H-.16,.034,s*(W/2-.03),(H-.16)/2,zb,RW,.006);b_(m,'oak',.050,.04,D,s*(W/2-.03),.02,0,RW,.006);leg_(m,s*(W/2-.03),D/2-.035,.04,.70,.022);S(m,'oak',.032,(s*(W/2-.03),H-.135,zb),RW,1.2,14);b_(m,'oak',.030,.06,D-.04,s*(W/2-.03),.69,0,RW,.005)
    for y,h in((.10,.05),(.74,.06),(1.02,.05),(1.66,.05),(1.86,.05)):b_(m,'oak',W-.09,h,.024,0,y,zb,RW,.005)
    b_(m,'oak',.44,.024,D-.01,0,.765,0,RW,.006);b_(m,'oak',.42,.11,D-.06,0,.695,-.01,RW,.004);drw(m,.37,.08,0,.695,D/2-.034,0,RW,.2);f_(m,'oak',.50,.58,.010,0,1.34,zb,RD);f_(m,'mirror',.44,.55,.004,0,1.34,zb+.010,(.95,.95,.95));[b_(m,'oak',.045,.60,.030,s*.245,1.34,zb+.005,RW,.006) for s in(-1,1)];crest(m,.66,.20,0,1.89,zb,RW,'oak',.022);fr(m,W-.10,.10,0,1.76,zb,RW,'oak',.014)
    for s in(-1,1):
        for y in(1.06,1.40,1.69):o=M();L(o,'oak',[(0,0),(.016,0),(.009,.03),(.012,.07),(.022,.09),(.018,.105),(0,.11)],(0,0,0),RL,14);m.merge(o,(s*.37,y,zb+.012),0,1,pi/2-.35)
        rod(m,'brass',(s*.235,.50,D/2-.04),(s*(W/2-.03),.50,D/2-.04),.007,BZ,8);rod(m,'brass',(s*.235,.50,D/2-.04),(s*.235,.50,zb),.007,BZ,8);b_(m,'steel',.20,.016,D-.07,s*.35,.030,0,ZN,.006);b_(m,'oak',.03,.46,.02,s*.235,.28,zb,RW,.004)
    b_(m,'oak',W-.09,.022,.03,0,.03,D/2-.03,RW,.004);return m
def box():   # a blanket box with a folded checked blanket on the lid
    m=M();W,D,H=1.12,.50,.46;b_(m,'oak',W-.03,H-.10,D-.03,0,.06+(H-.10)/2,0,RW,.006);b_(m,'oak',W,.030,D,0,H-.015,0,RW,.010);b_(m,'oak',W,.07,D,0,.035,0,RW,.010)
    for x in(-.36,0,.36):b_(m,'oak',.30,.22,.012,x,.235,D/2-.012,RL,.006);b_(m,'oak',.24,.16,.012,x,.235,D/2-.006,RW,.008)
    for s in(-1,1):T(m,'black',[(s*W/2,.30,-.07),(s*(W/2+.03),.27,-.05),(s*(W/2+.03),.27,.05),(s*W/2,.30,.07)],.007,8,FE)
    b_(m,'brass',.05,.06,.006,0,H-.065,D/2+.001,BZ,.003);PI_(m,'wool',.50,.10,.36,(-.16,H+.045,0),CM,.03,6,.010)
    for z in(-.11,-.085,.085,.11):f_(m,'wool',.505,.004,.014,-.16,H+.0975,z,BU if abs(z)>.1 else RE)
    return m
def bed(W=1.55,L_=2.02):   # an iron and brass bed with a white cover and a checked wool blanket
    m=M();H=.36;X=W/2+.04;Z=L_/2+.045;C=(1,1,1)
    for z,h,q in((-Z,1.28,1),(Z,.90,0)):
        for s in(-1,1):rod(m,'gloss',(s*X,.05,z),(s*X,h,z),.021,C,14);cy(m,'black',.024,.035,(s*X,.005,z),FE,n=14);L(m,'brass',[(0,0),(.026,0),(.018,.012),(.034,.035),(.034,.05),(.016,.075),(0,.08)],(s*X,h-.005,z),BZ,20);cy(m,'brass',.026,.03,(s*X,H+.20,z),BZ,n=14)
        rod(m,'brass',(-X,h-.07,z),(X,h-.07,z),.013,BZ,12);rod(m,'gloss',(-X,H+.10,z),(X,H+.10,z),.011,C,10);yy=h-.20;rod(m,'gloss',(-X,yy,z),(X,yy,z),.009,C,10);n=7 if W>1.3 else 5
        for i in range(1,n):x=-X+2*X*i/n;rod(m,'gloss',(x,H+.10,z),(x,h-.07,z),.007,C,8);S(m,'brass',.017,(x,(H+.10+yy)/2,z),BZ,1.2,10);S(m,'brass',.011,(x,yy,z),BZ,1,8)
        for i in range(n):x=-X+2*X*(i+.5)/n;ring(m,'gloss',.046,.006,(x,h-.135,z),C,18,pi/2,6)
    for s in(-1,1):b_(m,'gloss',.022,.06,2*Z,s*X,H-.02,0,C,.003)
    b_(m,'gloss',2*X,.02,L_,0,H-.02,0,(.5,.5,.5),.002);PI_(m,'cotton',W,.20,L_-.02,(0,H+.085,0),WH,.06,6,.015);PI_(m,'cotton',W+.065,.060,L_*.72,(0,H+.180,L_*.13),WH,.026,6,.008);PI_(m,'wool',W+.078,.052,.70,(0,H+.198,L_*.25),CM,.022,6,.008)
    for z,c in((-.25,BU),(-.20,RE),(.20,RE),(.25,BU)):f_(m,'wool',W+.01,.003,.030,0,H+.2260,L_*.25+z,c)
    for u in((-.5,-.17,.17,.5) if W>1.3 else(-.25,.25)):f_(m,'wool',.030,.003,.60,u,H+.2292,L_*.25,BU)
    for s in((-1,1) if W>1.3 else(0,)):o=M();PI_(o,'cotton',.66,.42,.15,(0,0,0),WH,.06,6,.03);m.merge(o,(s*.38,H+.34,-L_/2+.15),0,1,-.32)
    return m
# ---- kitchen
def kitu(k,o=0):   # kitchen units: board doors painted, a thick wooden top; k=1 a white sink with two taps
    m=M();W,H,D=.90,.90,.60;PW=(1,1,1);zf=D/2-.030;w=(W-.106)/2
    for s in(-1,1):b_(m,'gloss',.050,H-.045,D-.02,s*(W/2-.025),(H-.045)/2,-.01,PW,.004)
    b_(m,'gloss',W-.09,.10,D-.06,0,.05,-.02,PW,0);b_(m,'gloss',W-.09,H-.05,.012,0,(H-.05)/2,-D/2+.008,PW,0);b_(m,'gloss',W-.09,.03,.03,0,H-.058,zf-.010,PW,.002)
    if k==0:b_(m,'oak',W,.040,D,0,H-.020,0,RL,.006);b_(m,'gloss',.03,.13,.03,0,H-.14,zf-.010,PW,.002);b_(m,'gloss',W-.09,.022,.03,0,H-.215,zf-.010,PW,.002);[drw(m,w-.018,.128,s*(w/2+.006),H-.140,zf,.20 if o and s<0 else 0,PW,.34,'gloss') for s in(-1,1)]
    else:
        a,b=.29,.19;zb=.03;_sb(m,'enamel',a,b,zb,H,.23,(.95,.95,.93));b_(m,'gloss',W-.09,.13,.016,0,H-.14,zf-.006,PW,.003)
        for x0,x1,z0,z1 in((-W/2,-a,-D/2,D/2),(a,W/2,-D/2,D/2),(-a,a,-D/2,zb-b),(-a,a,zb+b,D/2)):b_(m,'oak',x1-x0,.040,z1-z0,(x0+x1)/2,H-.020,(z0+z1)/2,RL,0)
        z=-D/2+.055;[b_(m,'ceramic',.145,.145,.010,-.375+.15*i,H+.075,-D/2+.006,(.90,.91,.88),.003) for i in range(6)]
        for s in(-1,1):cy(m,'brass',.018,.045,(s*.10,H-.002,z),BZ,n=16);[rod(m,'brass',(s*.10-.032*cos(q),H+.052,z-.032*sin(q)),(s*.10+.032*cos(q),H+.052,z+.032*sin(q)),.006,BZ,8) for q in(.3,.3+pi/2)];S(m,'ceramic',.011,(s*.10,H+.058,z),WH,.6,10)
        cy(m,'brass',.023,.03,(0,H-.002,z),BZ,n=18);T(m,'brass',[(0,H+.02,z),(0,H+.22,z),(0,H+.285,z+.05),(0,H+.275,z+.14),(0,H+.215,z+.160)],.0105,9,BZ)
    for s in(-1,1):dor_(m,s*(W/2-.052),.108,zf,w,H-.342,-s,s*1.8 if o else 0,PW,'gloss','b')
    if o:
        if k==0:b_(m,'oak',W-.11,.016,D-.10,0,.40,-.02,IN,0);L(m,'steel',[(0,0),(.11,0),(.14,.03),(.145,.17),(.14,.17),(.135,.03),(.10,.008),(0,.008)],(.20,.108,-.03),(.74,.75,.76),30);[L(m,'ceramic',[(0,0),(.05,0),(.11,.045),(.105,.047),(.048,.010),(0,.010)],(-.20,.110+.020*i,-.03),(WH,CM,WH,BU)[i],26) for i in range(4)];[cy(m,'enamel',.055,.15,(-.24+.16*i,.410,-.03),c,18) for i,c in enumerate((CM,GN,CM,RE))]
        else:T(m,'plas',[(0,.64,.03),(0,.48,.03),(.03,.40,-.02),(0,.38,-.14),(0,.38,-.27)],.020,8,(.86,.86,.84));cy(m,'enamel',.12,.24,(-.24,.108,-.05),(.84,.85,.83),n=26);b_(m,'plas',.16,.20,.15,.24,.210,0,GN,.02)
    return m
def rng():   # an iron coal range in a white tiled recess under a painted mantel, a fire behind its little door
    m=M();W,D=1.62,.72;zb=-D/2;C=(1,1,1);H=1.50;r=.66
    for s in(-1,1):b_(m,'gloss',.15,H-.10,.50,s*(W/2-.075),(H-.10)/2,zb+.25,C,.008);b_(m,'gloss',.09,.78,.012,s*(W/2-.075),.80,zb+.503,(.92,.92,.92),.004);[b_(m,'gloss',.17,h,.54,s*(W/2-.075),y,zb+.27,C,.008) for y,h in((.07,.14),(1.34,.05))];[b_(m,'gloss',.05,.06,.12-.04*i,s*(W/2-.075),H-.13-.05*i,zb+.55-.02*i,C,.008) for i in range(2)]
    b_(m,'gloss',W,.20,.50,0,H-.20,zb+.25,C,.008);b_(m,'gloss',W+.10,.045,.62,0,H-.060,zb+.31,C,.014);nx,ny=8,7;tw=(W-.30)/nx;th=1.20/ny
    for i in range(nx):
        for j in range(ny):b_(m,'ceramic',tw-.006,th-.006,.012,-W/2+.15+tw*(i+.5),th*(j+.5),zb+.010,(.90,.91,.88),.003)
    f_(m,'concr',W+.0,.03,D,0,.015,0,(.30,.28,.27));w,d,h=1.08,.56,.72;z0=zb+.03+d/2
    b_(m,'black',w,h-.16,d,0,.10+(h-.16)/2,z0,FE,.010);b_(m,'black',w+.05,.035,d+.05,0,h-.030,z0+.01,FE,.008);[T(m,'black',[(s*(w/2-.05),.12,z0+e*(d/2-.05)),(s*(w/2-.02),.07,z0+e*(d/2-.02)),(s*(w/2-.03),.03,z0+e*(d/2-.0))],.020,8,FE) for s in(-1,1) for e in(-1,1)]
    for x,q in((-.32,.10),(-.06,.085),(-.19,.05),(.28,.11)):
        if q<.06:continue
        L(m,'steel',[(0,0),(q,0),(q,.006),(q-.012,.008),(0,.008)],(x,h-.013,z0+.06),(.24,.24,.24),32);ring(m,'black',q*.62,.003,(x,h-.004,z0+.06),FE,28,0,5)
    zf=z0+d/2;b_(m,'black',.50,.40,.022,.22,.36,zf+.006,FE,.010);b_(m,'steel',.40,.055,.010,.22,.49,zf+.020,(.55,.56,.57),.006);ring(m,'black',.085,.008,(.22,.33,zf+.019),(.16,.16,.16),30,pi/2,6);S(m,'black',.03,(.22,.33,zf+.016),(.16,.16,.16),.4,14)
    for s in(-1,1):S(m,'steel',.016,(.22+s*.16,.56,zf+.030),(.66,.66,.66),1,10)
    f_(m,'black',.30,.24,.012,-.32,.44,zf-.018+.022,(.015,.012,.010));[b_(m,'black',.30,.016,.020,-.32,.335+.042*i,zf+.022,FE,.004) for i in range(6)];b_(m,'black',.36,.05,.03,-.32,.585,zf+.012,FE,.006);b_(m,'black',.36,.12,.022,-.32,.25,zf+.006,FE,.008);S(m,'brass',.013,(-.32,.25,zf+.024),BZ,1,10)
    f_(m,'glow',.27,.13,.006,-.32,.40,zf+.0125,(1,.42,.10));r_=np.random.default_rng(3);[S(m,'black',.022+.012*r_.random(),(-.43+.022*i,.345+.02*(i%3),zf+.013),(.05,.03,.02),.8,7) for i in range(11)]
    rod(m,'brass',(-w/2+.02,h-.045,zf+.075),(w/2-.02,h-.045,zf+.075),.010,BZ,10);[rod(m,'brass',(x,h-.045,zf+.075),(x,h-.045,zf+.010),.008,BZ,8) for x in(-w/2+.06,0,w/2-.06)]
    b_(m,'black',.34,.10,.20,0,h+.04,zb+.14,FE,.01);cy(m,'black',.075,1.20-h+.06,(0,h+.02,zb+.14),FE,n=24);T(m,'brass',[(.50,h+.06,zf-.03),(.50,h+.09,zf+.02)],.010,8,BZ) if 0 else None
    L(m,'black',[(0,0),(.095,0),(.125,.03),(.120,.10),(.075,.15),(.05,.158),(0,.160)],(.28,h-.004,z0+.06),(.10,.10,.11),34);T(m,'black',[(.39,h+.05,z0+.06),(.44,h+.09,z0+.06),(.465,h+.14,z0+.06)],.014,8,(.10,.10,.11));T(m,'black',[(.19,h+.13,z0+.06),(.21,h+.23,z0+.06),(.28,h+.265,z0+.06),(.35,h+.23,z0+.06),(.37,h+.13,z0+.06)],.007,8,(.10,.10,.11));S(m,'black',.014,(.28,h+.165,z0+.06),(.10,.10,.11),1,10);return m
def fir(W=1.46,big=1):   # a fireplace: patterned tiles either side of an arched iron grate, a carved surround; big: a tall over-mantel with a mirror and shelves
    m=M();D=.42;zb=-D/2;C=RW if big else (1,1,1);mt='oak' if big else 'gloss';H=1.22 if big else 1.12;iw=W-.36;zf=zb+.20
    for s in(-1,1):
        b_(m,mt,.18,H-.08,.20,s*(W/2-.09),(H-.08)/2,zb+.10,C,.006);b_(m,mt,.20,.14,.24,s*(W/2-.09),.07,zb+.12,C,.008);leg_(m,s*(W/2-.09),zf+.030,.14,H-.18,.034,C,mt);b_(m,mt,.13,.10,.10,s*(W/2-.09),H-.13,zf+.030,C,.008)
        tw=(iw-.62)/2
        for j in range(6):
            y=.085+.155*j;x=s*(.31+tw/2);b_(m,'ceramic',min(tw,.152)-.004,.150,.014,x,y,zf-.045,GN if big else CM,.003)
            if j%2==0:fd(m,'ceramic',.026,x,y,zf-.0385,CM if big else RE);[fd(m,'ceramic',.015,x+.040*cos(a),y+.040*sin(a),zf-.0385,CM if big else BU,8) for a in np.linspace(0,2*pi,7)[:-1]]
    b_(m,mt,iw+.02,H-.08-.955,.16,0,(H-.08+.955)/2,zb+.09,C,.004);fr(m,iw-.06,.12,0,H-.155,zf-.022,C if big else (.9,.9,.9),mt,.012);b_(m,mt,W+.10,.040,.36,0,H-.055,zb+.18,C,.012);b_(m,mt,W+.04,.030,.30,0,H-.090,zb+.15,C,.010)
    R=.235;n=16;y1=.56;P=[(-R,0),(-R,y1)]+[(R*cos(a),y1+.17*sin(a)) for a in np.linspace(pi,0,n)][1:-1]+[(R,y1),(R,0)];o_=[(-.31,0),(-.31,y1)]+[(.31*max(-1,min(1,1.2*cos(a))),y1+.40*min(1,1.3*sin(a))) for a in np.linspace(pi,0,n)][1:-1]+[(.31,y1),(.31,0)];z=zf-.040
    V=np.array([(a,b,z) for a,b in P]+[(a,b,z) for a,b in o_]+[(a*.72,b if b<y1 else y1+(b-y1)*.8,zb+.03) for a,b in P],float);k=len(P);F=[];F2=[]
    for i in range(k-1):F+=[(i,i+1,k+i+1),(i,k+i+1,k+i)];F2+=[(i+1,i,2*k+i),(i+1,2*k+i,2*k+i+1)]
    def nf(F,ref):F=np.array(F);q=V[F];nn=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]);f=np.einsum('ij,ij->i',nn,ref(q.mean(1)))<0;F[f]=F[f][:,::-1];return F
    m.add('black',V,nf(F,lambda c:np.tile((0,0,1.),(len(c),1))),V[:,:2],np.tile(FE,(len(V),1)));m.add('black',V,nf(F2,lambda c:np.array((0,.3,.0))-c*(1,1,0)+(0,0,.1)),V[:,:2],np.tile((.05,.045,.04),(len(V),1)));f_(m,'black',.42,.76,.008,0,.38,zb+.024,(.04,.035,.03))
    T(m,'black',[(a,b,z+.004) for a,b in P],.011,7,(.13,.13,.13));S(m,'black',.034,(0,y1+.285,z),(.15,.15,.15),.4,12);[S(m,'black',.018,(s*.06,y1+.275,z),(.15,.15,.15),.4,8) for s in(-1,1)]
    for i in range(7):b_(m,'black',.012,.15,.014,-.165+.055*i,.20,zf-.012-.0,FE,.003)
    for y in(.125,.275):b_(m,'black',.40,.014,.018,0,y,zf-.012,FE,.003)
    r=np.random.default_rng(5);[S(m,'black',.030+.014*r.random(),(-.14+.028*(i%11),.165+.035*(i//11),zb+.10+.03*(i%3)),(.05,.035,.03),.8,7) for i in range(22)];[S(m,'glow',.018,(-.11+.045*i,.205+.012*(i%2),zb+.125),(1,.38,.08),.8,7) for i in range(6)]
    b_(m,'ceramic' if big else 'concr',W+.02,.030,D,0,.015,0,GN if big else (.42,.41,.40),.004);b_(m,mt,W+.02,.05,.03,0,.045,D/2-.02,C,.008) if 0 else None
    if big:
        y=H-.035;h=.98;z=zb+.02;b_(m,'oak',W,h,.022,0,y+h/2,z,C,.004);f_(m,'mirror',.70,.62,.004,0,y+.40,z+.016,(.95,.95,.95))
        for s in(-1,1):b_(m,'oak',.05,.72,.030,s*.375,y+.40,z+.020,C,.006);b_(m,'oak',.26,.018,.17,s*(W/2-.145),y+.34,z+.09,C,.004);b_(m,'oak',.26,.018,.17,s*(W/2-.145),y+.66,z+.09,C,.004);[leg_(m,s*q,z+.155,y+a,y+b,.014,C) for q in(W/2-.03,W/2-.26) for a,b in((0,.332),(.35,.652))]
        b_(m,'oak',.80,.045,.03,0,y+.063,z+.020,C,.005);b_(m,'oak',W+.04,.030,.20,0,y+h-.17,z+.095,C,.008);fr(m,W-.06,.10,0,y+h-.095,z+.014,C,'oak',.012);b_(m,'oak',W+.04,.030,.07,0,y+h,z+.03,C,.010);crest(m,.80,.19,0,y+h+.012,z+.02,C,'oak',.020)
    return m
# ---- the washhouse
def cop():   # a washhouse copper: a round boiler set in brick with a fire under it, a wooden lid and a stick
    m=M();R=.40;H=.86
    for j in range(11):
        r=.5*(j%2)
        for i in range(17):
            a=2*pi*(i+r)/17
            if j<4 and abs(((a-pi/2+pi)%(2*pi))-pi)<.36:continue
            o=M();b_(o,'brick',.142,.070,.075,0,0,0,(.60,.25,.16) if (i*7+j)%5 else (.50,.20,.13),.004);m.merge(o,(R*cos(a),.040+.077*j,R*sin(a)),pi/2-a)
    L(m,'concr',[(R-.05,0),(R-.05,H-.02)],(0,0,0),(.45,.42,.40),40) if 0 else L(m,'concr',[(0,0),(R-.012,0),(R-.012,H-.03),(0,H-.03)],(0,0,0),(.50,.47,.44),36)
    L(m,'concr',[(.30,H-.03),(R+.045,H-.03),(R+.045,H),(.335,H+.012),(.30,H+.012)],(0,0,0),(.60,.58,.55),44);L(m,'brass',[(.345,H+.012),(.345,H+.030),(.300,H+.032),(.280,H-.05),(.20,H-.22),(0,H-.27)],(0,0,0),(.72,.34,.18),44);L(m,'matte',[(0,H-.06),(.277,H-.06),(0,H-.0598)],(0,0,0),(.55,.66,.70),32)
    f_(m,'black',.25,.27,.04,0,.165,R-.005,(.03,.025,.02));b_(m,'black',.30,.05,.06,0,.325,R+.01,FE,.008);b_(m,'black',.30,.030,.06,0,.045,R+.01,FE,.006);[b_(m,'black',.03,.28,.06,s*.14,.18,R+.01,FE,.006) for s in(-1,1)];r=np.random.default_rng(2)
    [rod(m,'bark' if 0 else 'oak',(-.09+.045*i,.085+.02*(i%2),R+.05),(-.07+.035*i,.09+.03*(i%2),R-.02),.016,(.34,.24,.16),8) for i in range(5)];[S(m,'glow',.024,(-.07+.05*i,.12+.02*(i%2),R+.020),(1,.40,.08),1.3,8) for i in range(4)]
    o=M();L(o,'oak',[(0,0),(.34,0),(.34,.022),(0,.022)],(0,0,0),RL,40);b_(o,'oak',.56,.022,.05,0,.033,0,RL,.004);b_(o,'oak',.13,.03,.03,0,.058,0,RL,.008);m.merge(o,(-.52,.345,-.02),pi/2-.1,1,0,1.45) ;T(m,'oak',[(.20,H-.10,.10),(.26,H+.10,.16),(.34,H+.34,.23)],.014,8,RL);cy(m,'steel',.065,.22,(0,H-.03,-R-.02),ZN,n=22);return m
def tub():   # two deep washing tubs with a wringer between them, a washboard and two taps
    m=M();W,D,H=1.24,.58,.86;C=(.62,.61,.58);a,b=.265,.225
    for s in(-1,1):
        _o=M();_sb(_o,'concr',a,b,.02,H,.36,(.66,.65,.62));m.merge(_o,(s*.31,0,0))
        for z,dz in((.02+b+.018,.036),(.02-b-.018,.036)):b_(m,'concr',.60,.40,dz,s*.31,H-.20,z,C,.010)
        b_(m,'concr',.040,.40,2*b+.07,s*(W/2-.022),H-.20,.02,C,.010);b_(m,'oak',.07,H-.40,.46,s*.42,(H-.40)/2,.01,RL,.006)
    b_(m,'concr',.088,.40,2*b+.07,0,H-.20,.02,C,.010);b_(m,'concr',W-.02,.04,2*b+.06,0,H-.41,.02,C,.006);b_(m,'oak',W-.10,.07,.04,0,.24,-.16,RL,.006)
    z=-D/2+.03;b_(m,'oak',W,.22,.022,0,H+.10,-D/2+.012,RL,.004)
    for s in(-1,1):T(m,'brass',[(s*.31,H+.13,-D/2+.02),(s*.31,H+.13,-D/2+.10),(s*.31,H+.12,-D/2+.13),(s*.31,H+.075,-D/2+.135)],.011,9,BZ);cy(m,'brass',.010,.04,(s*.31,H+.14,-D/2+.07),BZ,n=12);rod(m,'brass',(s*.31-.035,H+.185,-D/2+.07),(s*.31+.035,H+.185,-D/2+.07),.006,BZ,8)
    for s in(-1,1):b_(m,'black',.022,.38,.06,0,H+.18,.02+s*.20,FE,.005)   # the wringer: two rollers turned by a crank
    for y in(.16,.225):o=M();cy(o,'cotton',.031,.36,(0,-.18,0),(.86,.83,.74),n=20);m.merge(o,(0,H+y,.02),0,1,pi/2)
    b_(m,'oak',.07,.03,.44,0,H+.36,.02,RL,.008);T(m,'black',[(0,H+.16,.22),(0,H+.16,.27),(.10,H+.10,.275)],.009,8,FE);rod(m,'oak',(.10,H+.10,.275),(.10,H+.10,.35),.014,RL,10);cy(m,'black',.010,.06,(0,H+.37,.02),FE,n=10);b_(m,'black',.09,.012,.02,0,H+.43,.02,FE,.004)
    o=M();b_(o,'oak',.30,.56,.018,0,.28,0,RL,.005);[b_(o,'clear' if 0 else 'steel',.24,.012,.016,0,.16+.022*i,.010,(.72,.76,.76),.005) for i in range(13)];m.merge(o,(.31,H-.32,.075),0,1,.25);return m
# ---- food and small things
def tin():   # three cake tins stacked, the top one open on shortbread
    m=M()
    for y,r,h,c in((0,.135,.085,BU),(.087,.120,.075,CM),(.164,.105,.060,RE)):
        L(m,'enamel',[(0,0),(r,0),(r,h),(r-.004,h),(r-.004,.004),(0,.004)],(0,y,0),c,40)
        if c is not RE:L(m,'enamel',[(0,0),(r+.003,-.020),(r+.004,-.018),(r+.004,0),(r-.002,.003),(0,.003)][1:],(0,y+h,0),c,40);ring(m,'enamel',r*.80,.0025,(0,y+h+.003,0),WH,40,0,5)
        [ring(m,'enamel',r+.0003,.0022,(0,y+h*q,0),WH,40,0,5) for q in(.16,.24,.52)]
    for i in range(9):a=i*2.4;q=.028*sqrt(i);b_(m,'matte',.050,.014,.030,q*cos(a),.172+.013*(i//3),q*sin(a),(.86,.68,.36),.003)
    return m
def jar():   # six jars of bottled fruit on a board: peaches, plums, pears
    m=M();b_(m,'oak',.44,.018,.28,0,.009,0,RL,.006)
    for i in range(6):
        x,z=(-.14+.14*(i%3),-.065+.13*(i//3));c=[(.92,.50,.10),(.30,.05,.10),(.86,.76,.40)][(i+(i//3))%3];L(m,'clear',[(0,0),(.050,0),(.054,.006),(.054,.135),(.042,.155),(.042,.175),(.040,.175)],(x,.018,z),(.94,.96,.94),28);L(m,'matte',[(0,0),(.049,0),(.049,.142),(0,.142)],(x,.022,z),tuple(np.array(c)*.80),24)
        for k in range(14):a=k*2.4;S(m,'matte',.017,(x+.036*cos(a),.036+.0085*k,z+.036*sin(a)),c,.8,8)
        L(m,'steel',[(.044,0),(.045,.016),(.040,.020),(0,.020)],(x,.018+.160,z),(.80,.66,.30),26);b_(m,'paper',.050,.032,.002,x,.095,z+.0545,WH,0)
    return m
def cak():   # a sponge cake with cream, jam and strawberries on a glass stand, one slice out
    m=M();L(m,'ceramic',[(0,0),(.075,0),(.070,.012),(.020,.030),(.018,.085),(.05,.100),(.165,.104),(.168,.112),(0,.110)],(0,0,0),WH,48)
    def wd(r,y0,y1,c,a0=.95,a1=2*pi+.25):   # a cake with a wedge missing
        n=40;A=np.linspace(a0,a1,n);top_=[(0,y1,0)]+[(r*cos(a),y1,r*sin(a)) for a in A];V=np.array(top_);F=np.array([(0,i+1,i) for i in range(1,n)]);m.add('matte',V,F,V[:,[0,2]],np.tile(c,(len(V),1)));V=np.array([(r*cos(a),y,r*sin(a)) for a in A for y in(y0,y1)]);F=np.array([f for i in range(n-1) for f in((2*i,2*i+1,2*i+3),(2*i,2*i+3,2*i+2))]);m.add('matte',V,F,V[:,:2],np.tile(c,(len(V),1)))
        for a,s in((a0,1),(a1,-1)):V=np.array([(0,y0,0),(r*cos(a),y0,r*sin(a)),(r*cos(a),y1,r*sin(a)),(0,y1,0)]);F=np.array([(0,1,2),(0,2,3)]);m.add('matte',V,F if s>0 else F[:,::-1],V[:,:2],np.tile(c,(4,1)))
    wd(.125,.110,.150,(.90,.72,.36));wd(.121,.150,.158,(.62,.05,.07));wd(.123,.158,.172,(.95,.93,.86));wd(.125,.172,.212,(.90,.72,.36));wd(.118,.212,.222,(.95,.93,.86))
    for i in range(9):a=.95+(i+.6)/9*(2*pi-.72);x,z=.085*cos(a),.085*sin(a);S(m,'matte',.015,(x,.232,z),(.78,.06,.06),1.15,10);S(m,'leafm',.008,(x,.248,z),(.10,.32,.08),.4,6)
    return m
def sco():   # a plate of scones, a pot of jam and a dish of cream
    m=M();L(m,'ceramic',[(0,0),(.09,0),(.150,.016),(.148,.021),(.088,.007),(0,.007)],(0,0,0),WH,44);ring(m,'ceramic',.148,.0025,(0,.019,0),BU,44,0,5)
    for i,(x,z,y) in enumerate(((-.065,-.04,.008),(.02,-.07,.008),(.072,.0,.008),(.018,.055,.008),(-.055,.045,.008),(0,-.01,.052))):L(m,'matte',[(0,0),(.034,0),(.037,.008),(.035,.022),(.037,.030),(.033,.043),(0,.046)],(x,y,z),(.88,.70,.42),22);L(m,'matte',[(0,.0005),(.030,0),(0,.0008)][::-1],(x,y+.046,z),(.70,.42,.16),20) if i%2 else S(m,'matte',.026,(x,y+.046,z),(.95,.92,.84),.35,12) or S(m,'matte',.013,(x,y+.056,z),(.64,.05,.07),.5,10)
    L(m,'ceramic',[(0,0),(.035,0),(.042,.05),(.039,.05),(.033,.006),(0,.006)],(.21,0,-.04),CM,28);L(m,'matte',[(0,.042),(.040,.042),(0,.0424)],(.21,0,-.04),(.60,.05,.07),22);L(m,'ceramic',[(0,0),(.030,0),(.046,.034),(.043,.035),(.028,.006),(0,.006)],(.20,0,.075),WH,28);S(m,'matte',.034,(.20,.030,.075),(.95,.93,.86),.55,14);T(m,'steel',[(.20,.045,.075),(.24,.07,.095),(.285,.095,.115)],.003,6,(.8,.8,.8));return m
def tea():   # a teapot in a knitted striped cosy, two cups
    m=M()
    for i in range(11):t=i/10;r=.088*sqrt(max(.02,1-(t*1.0-.15)**2*1.25));ring(m,'knit',r*.90,.0125,(0,.016+.0155*i,0),(BU,CM,RE,CM)[i%4],34,0,7)
    L(m,'knit',[(0,0),(.078,0),(.084,.05),(.080,.10),(.055,.155),(.02,.178),(0,.180)],(0,.004,0),CM,30);[S(m,'knit',.016,(.018*cos(a),.198+.010*(k%2),.018*sin(a)),(BU,RE,CM)[k%3],1,8) for k,a in enumerate(np.linspace(0,2*pi,7)[:-1])]
    T(m,'ceramic',[(.080,.060,0),(.118,.075,0),(.135,.115,0),(.155,.140,0)],.0125,10,WH);T(m,'ceramic',[(-.078,.125,0),(-.125,.125,0),(-.138,.085,0),(-.118,.050,0),(-.080,.050,0)],.0085,8,WH)
    for x,z in((.06,.17),(-.10,.18)):L(m,'ceramic',[(0,0),(.04,0),(.070,.010),(.068,.013),(.038,.005),(0,.005)],(x,0,z),WH,30);L(m,'ceramic',[(0,0),(.022,0),(.040,.030),(.045,.055),(.042,.055),(.036,.030),(.018,.005),(0,.005)],(x,.006,z),WH,28);L(m,'matte',[(0,.046),(.040,.046),(0,.0463)],(x,.006,z),(.34,.15,.05),20);ring(m,'ceramic',.044,.0018,(x,.060,z),BU,28,0,5);T(m,'ceramic',[(x+.042,.050,z),(x+.064,.046,z),(x+.060,.026,z),(x+.036,.022,z)],.0038,7,WH)
    return m
def gum():   # a pair of rubber boots by the door, one leaning
    m=M()
    for x,a,t in((-.075,.10,0),(.085,-.12,.05)):
        o=M();C=(1,1,1);S(o,'gloss',.055,(0,.045,.085),C,.78,16,1.5);S(o,'gloss',.048,(0,.050,-.02),C,1.0,14,1.1);L(o,'gloss',[(.050,.03),(.050,.12),(.058,.24),(.064,.335),(.066,.34),(.060,.345),(.054,.335),(.046,.20),(0,.15)],(0,0,-.025),C,26);b_(o,'plas',.100,.024,.285,0,.012,.032,(.16,.14,.12),.011);ring(o,'gloss',.0645,.0055,(0,.325,-.025),(.75,.75,.72),26,0,6);m.merge(o,(x,0,0),a,1,0,t)
    return m
def fox():   # fox and geese: a cross of holes on a round board, thirteen geese and a fox
    m=M();L(m,'oak',[(0,0),(.155,0),(.165,.010),(.160,.022),(.135,.024),(.132,.018),(0,.018)],(0,0,0),RW,56);k=.032;pts=[(i,j) for i in range(-3,4) for j in range(-3,4) if abs(i)<2 or abs(j)<2]
    for i,j in pts:L(m,'matte',[(0,.0184),(.0055,.0184),(0,.0186)],(i*k,0,j*k),(.05,.025,.015),10)
    for i,j in pts:
        if j<=-2 or j==-1:
            if j==-1 and abs(i)>3:continue
            if (j<=-2) or (j==-1):L(m,'gloss',[(0,0),(.0095,0),(.0075,.008),(.0045,.018),(.0085,.026),(.006,.034),(0,.036)],(i*k,.018,j*k),WH,14)
    L(m,'gloss',[(0,0),(.011,0),(.008,.010),(.005,.024),(.010,.036),(.007,.046),(0,.049)],(0,.018,k),RE,16);return m
def cri():   # a cricket set for the back garden: three stumps in a wooden foot, a bat leaning, a red ball
    m=M();b_(m,'oak',.34,.05,.10,0,.025,0,RL,.010)
    for i in(-1,0,1):L(m,'oak',[(0,0),(.017,0),(.017,.66),(.013,.68),(0,.68)],(i*.095,.04,0),(.62,.44,.24),14)
    for s in(-1,1):L(m,'oak',[(0,0),(.006,0),(.009,.04),(.006,.088),(0,.088)],(s*.047,.728,0),(.62,.44,.24),8) if 0 else rod(m,'oak',(s*.095,.726,0),(s*.005,.726,0),.0065,(.66,.48,.26),8)
    o=M();b_(o,'oak',.108,.54,.040,0,.27,0,(.74,.58,.36),.016);b_(o,'oak',.050,.52,.030,0,.27,-.022,(.74,.58,.36),.014);b_(o,'oak',.06,.10,.035,0,.57,0,(.74,.58,.36),.014);cy(o,'cord' if 0 else 'cotton',.0165,.27,(0,.60,0),BU,n=16);[ring(o,'cotton',.0168,.0016,(0,.62+.03*i,0),(.06,.10,.18),16,0,5) for i in range(8)];m.merge(o,(.27,.0,.06),-.1,1,-.05,.26)
    S(m,'leather',.036,(-.30,.036,.10),(.46,.05,.045),1,20);ring(m,'cotton',.0362,.0016,(-.30,.036,.10),WH,28,.5,5);return m
def lin():   # a clothesline: two posts with crossarms, two lines held up by a forked prop, washing in the wind
    m=M();W=4.2;C=(.44,.38,.31);h=1.95
    for s in(-1,1):b_(m,'oak',.10,h+.15,.10,s*W/2,(h+.15)/2,0,C,.008);b_(m,'oak',.07,.08,1.0,s*W/2,h,0,C,.008);[rod(m,'oak',(s*W/2,h-.34,0),(s*W/2,h-.03,q*.36),.016,C,6) for q in(-1,1)]
    def sag(x,y=h):return y+.02-.16*(1-(2*x/W)**2)
    X=np.linspace(-W/2,W/2,13)
    for q in(-1,1):T(m,'cord',[(x,sag(x),q*.44) for x in X],.004,5,(.82,.80,.74))
    def cloth(x0,x1,q,d,c,ph,mat='cotton',cut=None):
        nx,ny=16,10;P=[]
        for j in range(ny+1):
            for i in range(nx+1):u,v=i/nx,j/ny;x=x0+(x1-x0)*u;P.append((x,sag(x)+.003-d*v,q*.44+.11*v*sin(u*7+ph)*.6+.20*v*v))
        P=np.array(P);F=[]
        for j in range(ny):
            for i in range(nx):a=j*(nx+1)+i;F+=[(a,a+nx+1,a+1),(a+1,a+nx+1,a+nx+2)]
        F=np.array(F);N=np.zeros_like(P);t_=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
        for k in range(3):np.add.at(N,F[:,k],t_)
        N/=np.linalg.norm(N,axis=1)[:,None];U=P[:,:2];c_=np.tile(c,(len(P),1));m.add(mat,P,F,U,c_,N);m.add(mat,P-N*.003,F[:,::-1],U,c_,-N)
        for x in(x0+.05,(x0+x1)/2,x1-.05):b_(m,'oak',.012,.075,.016,x,sag(x)-.005,q*.44,(.66,.50,.30),.003)
    cloth(-1.85,-.35,1,1.35,(.92,.91,.87),0);cloth(-.15,.55,1,.66,CM,1);cloth(.70,1.25,1,.60,(.32,.50,.62),2);cloth(1.35,1.85,1,.55,(.90,.90,.86),3);cloth(-1.7,-1.0,-1,.62,(.62,.16,.14),1);cloth(-.85,-.2,-1,.72,(.90,.90,.86),2);cloth(.0,1.5,-1,1.30,(.70,.80,.86),.5)
    o=M();rod(o,'oak',(0,0,0),(0,1.92,0),.017,(.60,.46,.30),8);[rod(o,'oak',(0,1.90,0),(s*.05,2.00,0),.010,(.60,.46,.30),6) for s in(-1,1)];m.merge(o,(.62,0,.78),0,1,-.17);L(m,'rattan',[(0,0),(.20,0),(.25,.20),(.255,.21),(.235,.20),(.19,.02),(0,.02)],(-.55,0,.95),(.60,.42,.20),30);PI_(m,'cotton',.34,.13,.30,(-.55,.17,.95),WH,.06,5,.03);return m
# ---- plants
def blade(m,p,a,e,l,w,c,n=7,dr=.8,mat='leafm',fold=.0):   # one long strap of a leaf, rising at e and bending over by dr
    P=[];x=np.array(p,float);u=np.array((cos(a),0,sin(a)));s=np.array((-sin(a),0,cos(a)));el=e
    for i in range(n+1):t=i/n;wd=w*(.55+.9*t if t<.5 else 1.0-(t-.5)*1.9)+.002;P+=[x-s*wd/2,x+s*wd/2];el=e-dr*t*t*1.6;x=x+(u*cos(el)+np.array((0,sin(el),0)))*l/n
    V=np.array(P);F=np.array([f for i in range(n) for f in((2*i,2*i+2,2*i+1),(2*i+1,2*i+2,2*i+3))]);C=np.array([np.array(c)*(.72+.4*(i//2)/n) for i in range(len(V))]);m.add(mat,V,F,V[:,[0,2]]*5,C);m.add(mat,V,F[:,::-1],V[:,[0,2]]*5,C)
def cab():   # a cabbage tree: a corky trunk that forks into four, each arm with a round head of long narrow leaves, a spray of cream flowers
    m=M();r=np.random.default_rng(4);C=(.34,.28,.21);T(m,'oak',[(0,0,0),(.03,.5,.01),(-.01,1.1,-.02),(.02,1.72,.0)],.095,12,C);S(m,'oak',.13,(0,.02,0),C,.5,12);[ring(m,'oak',.093+.006*(i%2),.008,(.02*sin(i),.14+.16*i,0),tuple(np.array(C)*.8),14,0,5) for i in range(10)]
    for a,l,h in((.4,.44,2.45),(2.1,.52,2.30),(3.9,.40,2.62),(5.3,.56,2.20)):
        q=(l*cos(a),h,l*sin(a));T(m,'oak',[(.02,1.62,0),(.55*q[0],1.62+(h-1.62)*.38,.55*q[2]),(.95*q[0],1.62+(h-1.62)*.75,.95*q[2]),q],.056,10,C)
        for k in range(54):b=k*2.4;e=1.45-2.15*((k+.5)/54)**.9;g=.75+.4*r.random();blade(m,(q[0],q[1]-.02,q[2]),b,e,.58+.10*r.random(),.040,(.085*g,.20*g,.055*g),6,.42)
        if h>2.4:
            for k in range(5):b=k*1.3+a;T(m,'petal',[q,(q[0]+.16*cos(b),h+.30,q[2]+.16*sin(b)),(q[0]+.34*cos(b),h+.34,q[2]+.34*sin(b))],.010,5,(.78,.72,.52));[S(m,'petal',.024,(q[0]+t*cos(b+.3*(-1)**j),h+.30+.03*sin(j),q[2]+t*sin(b+.3*(-1)**j)),(.86,.82,.64),1,6) for j,t in enumerate(np.linspace(.13,.36,7))]
    return m
def fer():   # a tree fern: a dark shaggy trunk, a wide crown of arching fronds, a few still curled
    m=M();r=np.random.default_rng(7);C=(.15,.105,.07);L(m,'matte',[(0,0),(.15,0),(.11,.12),(.085,.6),(.080,1.2),(.095,1.62),(0,1.68)],(0,0,0),C,16)
    for i in range(120):a=i*2.4;y=.06+1.55*i/120;b_(m,'matte',.022,.060,.022,(.090+.02*(y<.15))*cos(a),y,(.090+.02*(y<.15))*sin(a),tuple(np.array(C)*(.8+.5*r.random())),0)
    for k in range(17):
        a=2*pi*k/17+.1*r.random();l=1.30+.15*r.random();e=.95-.28*(k%3);u=np.array((cos(a),0,sin(a)));s=np.array((-sin(a),0,cos(a)));x=np.array((.05*cos(a),1.62,.05*sin(a)));P=[x];n=20
        for i in range(n):el=e-1.55*(i/n)**1.25;x=x+(u*cos(el)+np.array((0,sin(el),0)))*l/n;P.append(x)
        T(m,'oak',[tuple(p) for p in P[::4]],.008,5,(.22,.16,.07));V=[];F=[];Cc=[]
        for i in range(2,n+1):
            p=P[i];d=P[i]-P[i-1];d/=np.linalg.norm(d);t=i/n;w=.30*sin(pi*min(1,t*.86+.13))**.8+.02
            for q in(-1,1):
                g=.75+.4*r.random();c=(.075*g,.215*g,.06*g);o=p+s*q*w+d*w*.34-np.array((0,.10*w,0));j=len(V);h=l/n*.50;V+=[p-d*h*.8,p+d*h*.8,(p+o)/2+d*h*.95,o,(p+o)/2-d*h*.55];F+=[(j,j+1,j+2),(j,j+2,j+4),(j+4,j+2,j+3)];Cc+=[c]*5
        V=np.array(V);F=np.array(F);Nn=V*0;Nn[:,1]=.8;Nn+=(V-np.array((0,1.2,0)))*.35;Nn/=np.linalg.norm(Nn,axis=1)[:,None];[m.add('leafm',V,f,V[:,[0,2]]*5,np.array(Cc),Nn) for f in(F,F[:,::-1])]
    for k in range(4):a=1.57*k+.4;q=np.array((.05*cos(a),1.62,.05*sin(a)));T(m,'oak',[tuple(q),(q[0]*1.6,1.84,q[2]*1.6)]+[(q[0]*1.6+(.055-.0055*i)*cos(a)*sin(.9*i),1.90+(.055-.0055*i)*-cos(.9*i)+.03,q[2]*1.6+(.055-.0055*i)*sin(a)*sin(.9*i)) for i in range(1,8)],.012,7,(.20,.26,.08))
    return m
def flx():   # a flax bush: stiff sword leaves in a fan, tall dark stalks with red-brown flowers
    m=M();r=np.random.default_rng(9)
    for k in range(64):a=k*2.4;q=.13*sqrt(r.random());g=.7+.45*r.random();blade(m,(q*cos(a),0,q*sin(a)),a+.5*r.random(),1.50-.62*(k/64),1.02+.30*r.random(),.062,(.10*g,.215*g,.085*g),7,.30+.35*(k%4==0))
    for a,h in((.5,1.75),(2.7,1.95),(4.6,1.62)):
        T(m,'oak',[(0,.1,0),(.10*cos(a),h*.55,.10*sin(a)),(.20*cos(a),h,.20*sin(a))],.011,6,(.14,.06,.05))
        for j in range(8):y=h-.07*j;s=1 if j%2 else -1;x0,z0=.20*cos(a)*(y/h),.20*sin(a)*(y/h);b=a+s*1.4;T(m,'petal',[(x0,y,z0),(x0+.06*cos(b),y+.04,z0+.06*sin(b)),(x0+.085*cos(b),y+.085,z0+.085*sin(b))],.0085,6,(.46,.10,.05))
    return m
def fl4(m,p,d,r,c,k):   # one small four-petaled flower facing d
    d=d/np.linalg.norm(d);u=np.cross(d,(.3,1,.2));u/=np.linalg.norm(u);v=np.cross(d,u);V=[p+d*r*.25];F=[]
    for i in range(4):
        a=pi/2*i+k;e=u*cos(a)+v*sin(a);s=u*-sin(a)+v*cos(a);j=len(V);V+=[p+e*r*.75-s*r*.5,p+e*r*1.1,p+e*r*.75+s*r*.5];F+=[(0,j,j+1),(0,j+1,j+2)]
    V=np.array(V);F=np.array(F);n=np.cross(V[F[0][1]]-V[0],V[F[0][2]]-V[0]);F=F if n@d>0 else F[:,::-1];m.add('petal',V,F,V[:,:2],np.tile(c,(len(V),1)))
def hyd():   # a hydrangea bush with big round blue heads
    m=M();r=np.random.default_rng(6);H=[]
    for i in range(20):a=i*2.4;q=.50*sqrt((i+.5)/20);h=.86-.62*(q/.5)**2*.55+.05*(i%3);H.append((q*cos(a),h,q*sin(a)));i%2 or T(m,'oak',[(0,.02,0),(q*.55*cos(a),h*.55,q*.55*sin(a)),(q*cos(a),h-.03,q*sin(a))],.008,5,(.30,.22,.14))
    for i in range(300):
        a=i*2.39996;t=(i+.5)/300;y=.08+.72*t;q=.56*sqrt(max(0,1-(y/.95)**2))*(.72+.30*r.random());p=np.array((q*cos(a),y,q*sin(a)));d=np.array((cos(a),.35+.5*t,sin(a)));d/=np.linalg.norm(d);s=np.array((-sin(a),0,cos(a)));l=.15+.04*r.random();g=.7+.45*r.random();V=np.array([p,p+d*l*.42+s*l*.36,p+d*l,p+d*l*.42-s*l*.36]);F=np.array([(0,2,1),(0,3,2)]);Nn=np.tile(d*.6+np.array((0,.8,0)),(4,1));Nn/=np.linalg.norm(Nn[0]);[m.add('leafm',V,f,V[:,[0,2]]*5,np.tile((.09*g,.225*g,.04*g),(4,1)),Nn) for f in(F,F[:,::-1])]
    for j,(x,y,z) in enumerate(H):
        if j%5==4:continue
        R=.085+.02*(j%3)/2;n_=np.array((x,0,z));y+=.05;x*=1.10;z*=1.10;S(m,'petal',R*.84,(x,y,z),(.22,.34,.66),.80,12)
        for k in range(38):t=(k+.5)/38;e=1-1.55*t;q=sqrt(max(0,1-e*e));a=k*2.39996;d=np.array((q*cos(a),e*.80,q*sin(a)));fl4(m,np.array((x+R*d[0],y+R*d[1],z+R*d[2])),d,.019,[(.30,.44,.80),(.38,.50,.86),(.46,.46,.82),(.26,.38,.74)][k%4],k)
    return m
# ---- pictures, shelf. origin: wall, middle
def prt():   # a framed print of a small fan-tailed bird on a branch of yellow flowers. our own picture
    m=M();W,H=.46,.58
    for s in(-1,1):b_(m,'oak',W+.05,.035,.026,0,s*H/2,.013,RW,.006);b_(m,'oak',.035,H+.05,.026,s*W/2,0,.013,RW,.006)
    def pl(P,z,C):V=np.array([(a,b,z) for a,b in P]);F=np.array([(0,i,i+1) for i in range(1,len(P)-1)]);A=sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P)));m.add('matte',V,F if A>0 else F[:,::-1],V[:,:2],np.tile(C,(len(P),1)))
    el=lambda x,y,a,b,t=0,n=20:[(x+a*cos(q)*cos(t)-b*sin(q)*sin(t),y+a*cos(q)*sin(t)+b*sin(q)*cos(t)) for q in np.linspace(0,2*pi,n+1)[:-1]]
    X,Y=W/2-.015,H/2-.015;z=.010;pl([(-X,-Y),(X,-Y),(X,Y),(-X,Y)],z,(.90,.86,.74));pl([(-X+.03,-Y+.03),(X-.03,-Y+.03),(X-.03,Y-.03),(-X+.03,Y-.03)],z+.0005,(.72,.80,.74));B_=[(-.19,-.13),(-.06,-.085),(.07,-.10),(.18,-.03)];br=(.26,.17,.10)
    for a,b in zip(B_,B_[1:]):pl([(a[0],a[1]-.007),(b[0],b[1]-.006),(b[0],b[1]+.006),(a[0],a[1]+.007)],z+.001,br)
    for x,y,l in((-.13,-.115,.09),(.12,-.075,.11),(.02,-.098,.08)):
        pl([(x-.0015,y),(x+.0015,y),(x+.0015,y-l),(x-.0015,y-l)],z+.0012,(.30,.36,.14))
        for i in range(4):e=1 if i%2 else -1;pl(el(x+e*.014,y-l*(.35+.18*i),.018,.009,e*-1.0),z+.0018+.0002*i,(.90,.66,.08));pl(el(x+e*.020,y-l*(.35+.18*i)-.010,.007,.005),z+.0026,(.96,.82,.30))
    for i in range(9):t=.92+(i-4)*.19+.9;l=.15;c,s=cos(t),sin(t);o=(-.045,.005);pl([(o[0],o[1]),(o[0]+l*c-.011*s,o[1]+l*s+.011*c),(o[0]+(l+.008)*c,o[1]+(l+.008)*s),(o[0]+l*c+.011*s,o[1]+l*s-.011*c)],z+.0016+.0002*(i%2),(.94,.92,.84) if i not in(3,4,5) else (.14,.12,.11))
    pl(el(.0,-.022,.060,.038,.30),z+.0024,(.44,.35,.24));pl(el(.008,-.036,.046,.024,.30),z+.0028,(.84,.58,.28));pl(el(.050,.022,.028,.026),z+.0030,(.24,.22,.21));pl(el(.056,.006,.020,.007,.1),z+.0034,(.92,.90,.84));pl([(.076,.026),(.094,.018),(.076,.014)],z+.0034,(.10,.09,.08));pl(el(.060,.028,.0052,.0052),z+.0038,(.02,.02,.02));pl(el(.058,.039,.011,.003,.1),z+.0038,(.92,.90,.84));pl(el(-.02,-.012,.046,.018,.42),z+.0032,(.34,.27,.19))
    for x in(-.004,.014):pl([(x,-.055),(x+.003,-.055),(x+.003,-.092),(x,-.092)],z+.0022,(.12,.09,.07))
    f_(m,'clear',W-.02,H-.02,.0015,0,0,.0175,(.97,.97,.97)) if 0 else None;return m
def shl():   # a kitchen shelf on fretted brackets with a row of cup hooks
    m=M();W=1.10;C=(1,1,1);b_(m,'gloss',W,.024,.22,0,.10,.11,C,.006);b_(m,'gloss',W-.08,.09,.016,0,.035,.008,C,.004)
    for s in(-1,1):x=s*(W/2-.14);b_(m,'gloss',.022,.26,.020,x,-.035,.010,C,.004);b_(m,'gloss',.022,.020,.18,x,.080,.10,C,.004);T(m,'gloss',[(x,-.14,.02),(x,-.06,.06),(x,.02,.13),(x,.07,.18)],.010,8,C);ring(m,'gloss',.028,.006,(x,.035,.050),C,18,0,6) if 0 else None
    for i in range(7):x=-.36+.12*i;T(m,'brass',[(x,.035,.016),(x,.030,.035),(x,.010,.040),(x,.006,.026)],.0032,6,BZ)
    return m
# ---- lamps
def gsh(m,x,y,z,k=1.,up=1):   # a ruffled opal glass shade with a bulb in it
    P=[(.020,0),(.034,.008),(.052,.035),(.060,.070),(.078,.105)];n=36
    for q,(r0,r1) in enumerate(((0,0),(.003,.003))):
        V=[];F=[]
        for i,(r,h) in enumerate(P):
            for j in range(n):a=2*pi*j/n;rr=(r-r0+(.006*cos(a*9) if i==4 else .002*cos(a*9) if i==3 else 0))*k;V.append((x+rr*cos(a),y+up*h*k,z+rr*sin(a)))
        for i in range(4):
            for j in range(n):a=i*n+j;b=i*n+(j+1)%n;F+=[(a,a+n,b),(b,a+n,b+n)]
        F=np.array(F);V=np.array(V);F=F if (up>0)==(q==0) else F[:,::-1];m.add('glow',V,F,V[:,:2],np.tile(LG,(len(V),1)))
def chd():   # a hanging lamp with three curved brass arms and ruffled glass shades turned down
    m=M();L(m,'brass',[(0,-.035),(.03,-.035),(.065,-.008),(.065,0),(0,0)],(0,0,0),BZ,28);rod(m,'brass',(0,-.02,0),(0,-.52,0),.0075,BZ,10);L(m,'brass',[(0,-.10),(.012,-.09),(.034,-.05),(.022,-.01),(.036,.03),(.020,.07),(.010,.10),(0,.10)],(0,-.56,0),BZ,24)
    for i in range(3):a=2*pi*i/3+.5;c,s=cos(a),sin(a);T(m,'brass',cr([(.02*c,-.56,.02*s),(.10*c,-.62,.10*s),(.20*c,-.60,.20*s),(.27*c,-.53,.27*s),(.30*c,-.55,.30*s),(.305*c,-.59,.305*s)]),.0075,9,BZ);T(m,'brass',cr([(.06*c,-.595,.06*s),(.12*c,-.53,.12*s),(.165*c,-.55,.165*s),(.14*c,-.585,.14*s)]),.005,7,BZ);L(m,'brass',[(0,-.022),(.030,-.022),(.024,0),(0,.006)],(.305*c,-.585,.305*s),BZ,18);gsh(m,.305*c,-.603,.305*s,1.05,-1)
    return m
def pen():   # a hall lamp: a cut glass globe in a brass ring on three chains
    m=M();L(m,'brass',[(0,-.03),(.05,-.03),(.062,-.008),(.062,0),(0,0)],(0,0,0),BZ,26);R=.115;y=-.56
    for i in range(3):a=2*pi*i/3;T(m,'brass',cr([(.035*cos(a),-.025,.035*sin(a)),(.08*cos(a),y*.5,.08*sin(a)),(R*cos(a),y+.05,R*sin(a))]),.0035,6,BZ);S(m,'brass',.010,(R*cos(a),y+.05,R*sin(a)),BZ,1,8)
    ring(m,'brass',R,.009,(0,y+.045,0),BZ,40,0,8);ring(m,'brass',R-.02,.005,(0,y+.07,0),BZ,36,0,6);S(m,'glow',.045,(0,y-.02,0),LG,1.1,14);L(m,'clear',[(.010,-.15),(.06,-.135),(.105,-.07),(.118,0),(.105,.045)],(0,y,0),(.96,.96,.94),36);S(m,'brass',.016,(0,y-.158,0),BZ,1.2,10);[S(m,'clear',.010,(.119*cos(a),y-.01,.119*sin(a)),(1,1,1),1,6) for a in np.linspace(0,2*pi,19)[:-1]];return m
def cei():   # a flush ceiling lamp: an opal glass dish in a pressed metal rose
    m=M();L(m,'gloss',[(0,-.018),(.20,-.018),(.225,-.006),(.225,0),(0,0)],(0,0,0),(1,1,1),44);[S(m,'gloss',.022,(.205*cos(a),-.014,.205*sin(a)),(1,1,1),.55,9) for a in np.linspace(0,2*pi,17)[:-1]];ring(m,'brass',.172,.008,(0,-.026,0),BZ,44,0,7);L(m,'glow',[(0,-.108),(.06,-.103),(.12,-.082),(.158,-.048),(.170,-.022)],(0,0,0),LG,40);S(m,'brass',.011,(0,-.112,0),BZ,1,9);return m
def sco_():   # a wall lamp: one curled brass arm, a ruffled shade turned up. origin: wall, middle
    m=M();o=M();L(o,'brass',[(0,0),(.055,0),(.053,.008),(.026,.018),(0,.020)],(0,0,0),BZ,28);m.merge(o,(0,-.05,0),0,1,pi/2);T(m,'brass',cr([(0,-.05,.015),(0,-.100,.060),(0,-.085,.115),(0,-.030,.125)]),.0075,9,BZ);T(m,'brass',cr([(0,-.085,.045),(0,-.045,.055),(0,-.045,.085),(0,-.072,.080)]),.0045,7,BZ);L(m,'brass',[(0,0),(.016,0),(.028,.016),(.024,.022),(0,.022)],(0,-.036,.125),BZ,20);gsh(m,0,-.014,.125,1.05,1);return m
def owl():   # a verandah lantern: a six-sided painted box with clear glass. origin: wall, middle
    m=M();C=(1,1,1);b_(m,'gloss',.085,.30,.012,0,0,.006,C,.006);T(m,'gloss',[(0,.08,.012),(0,.155,.05),(0,.165,.12),(0,.135,.145)],.009,9,C);z=.145
    for k in range(6):a=pi/3*k;rod(m,'gloss',(.052*cos(a),-.115,z+.052*sin(a)),(.078*cos(a),.065,z+.078*sin(a)),.0055,C,7);b=a+pi/3;P=np.array([(.050*cos(a),-.11,z+.050*sin(a)),(.050*cos(b),-.11,z+.050*sin(b)),(.076*cos(b),.06,z+.076*sin(b)),(.076*cos(a),.06,z+.076*sin(a))]);F=np.array([(0,2,1),(0,3,2)]);m.add('clear',P,F,P[:,:2],np.tile((.95,.95,.92),(4,1)))
    L(m,'gloss',[(0,-.145),(.012,-.14),(.022,-.125),(.060,-.118),(.060,-.110),(0,-.110)],(0,0,z),C,6);L(m,'gloss',[(0,.062),(.094,.062),(.055,.105),(.030,.115),(.030,.130),(.012,.140),(0,.142)],(0,0,z),C,6);S(m,'glow',.032,(0,-.045,z),LG,1.3,14);return m
def shade(m,x,y,z,r0,r1,h,c):L(m,'shade',[(r0-.004,0),(r0,0),(r1+(r0-r1)*.28,h*.55),(r1,h),(r1-.004,h)],(x,y,z),(.95,.88,.72),40);ring(m,'cotton',r0,.005,(x,y+.004,z),c,40,0,5);ring(m,'cotton',r1,.004,(x,y+h-.004,z),c,40,0,5);[S(m,'cotton',.007,(x+r0*cos(a),y-.012,z+r0*sin(a)),c,1.5,6) for a in np.linspace(0,2*pi,int(r0*150))[:-1]]
def flo():   # a floor lamp on a turned post with a fringed shade
    m=M();leg_(m,0,0,.06,1.30,.032);L(m,'oak',[(0,0),(.15,0),(.155,.014),(.13,.034),(.06,.052),(.04,.075),(0,.08)],(0,0,0),RW,40);cy(m,'brass',.008,.16,(0,1.28,0),BZ,n=10);S(m,'glow',.038,(0,1.47,0),LG,1.1,14);shade(m,0,1.35,0,.23,.11,.28,GN);return m
def lmp():   # a table lamp: a brass foot and column, a ruffled glass shade turned down on a bent arm
    m=M();L(m,'brass',[(0,0),(.078,0),(.082,.010),(.060,.022),(.022,.034),(.014,.06),(.012,.20),(.020,.215),(.010,.23),(0,.23)],(0,0,0),BZ,32);T(m,'brass',cr([(0,.225,0),(0,.33,0),(0,.385,.035),(0,.385,.085),(0,.350,.110)]),.0065,9,BZ);L(m,'brass',[(0,-.024),(.028,-.024),(.022,0),(0,.006)],(0,.350,.110),BZ,18);gsh(m,0,.330,.110,1.12,-1);return m
S_='New Zealand villa';_h='new zealand villa kiwi bay verandah 1900s';_w=['#ffffff','#e9c79a','#a8a29a','#d8d2c8'];_1=['#ffffff'];_p=['#b7cfba','#f2ead6','#8fb0bd','#d9a08c','#f4f2ec'];_v=['#4f6b58','#7a3b3a','#3f5870','#b08a4a','#cfc6b4']
add12(S_,'Seating',[('nz_cha','Spindle-back kitchen chair','dining side wood '+_h,cha,_w),('nz_arm','Buttoned armchair on turned legs','velvet parlor reading '+_h,arm,_v),('nz_set','Parlor couch with one raised end','sofa chaise settee velvet '+_h,lambda:arm(1.78,1),_v),('nz_ver','Curved verandah bench','porch garden seat slats painted '+_h,ver,['#f4f2ec','#4f6b58','#8fb0bd','#7a3b3a']),('nz_stl','Small wooden step stool','child reach '+_h,stl,_w)])
add12(S_,'Tables',[('nz_tab','Dining table on turned legs','long brass casters '+_h,tab,_w),('nz_ktb','Scrubbed kitchen table with a drawer','painted legs pale top breakfast '+_h,ktb,_p),('nz_occ','Eight-sided side table','fretwork lamp plant '+_h,occ,_w),('nz_dsk','Writing desk with pigeonholes','drawers letters study '+_h,dsk,_w),('nz_nst','Bedside cupboard with a drawer','nightstand '+_h,nst,_w)])
add12(S_,'Beds',[('nz_bed','Wide iron and brass bed','double queen wool blanket '+_h,bed,['#f4f2ec','#2b2f30','#8fb0bd']),('nz_sgl','Narrow iron and brass bed','single twin child guest '+_h,lambda:bed(.92),['#f4f2ec','#2b2f30','#8fb0bd'])])
add12(S_,'Storage',[('nz_war','Wardrobe with a mirror door','closet armoire clothes '+_h,war,_w),('nz_dch','Duchess, a dressing chest with a mirror','dresser drawers vanity '+_h,dch,_w),('nz_sid','Sideboard with a mirror back','buffet dishes dining '+_h,sid,_w),('nz_hal','Hall stand with pegs and a mirror','coats hats umbrellas entry '+_h,hal,_w),('nz_box','Blanket box with a wool blanket','chest trunk linen '+_h,box,_w)])
add12(S_,'Kitchen',[('nz_drs','Painted kitchen dresser with plate shelves','hutch cupboard open shelves '+_h,drs,_p),('nz_kit','Painted kitchen cupboard with board doors','counter cabinet base drawers '+_h,lambda:kitu(0),_p),('nz_snk','Kitchen sink with board doors','basin cabinet brass taps '+_h,lambda:kitu(1),_p),('nz_rng','Iron coal range in a tiled recess','stove oven cook fire mantel '+_h,rng,_p),('nz_saf','Meat safe with pierced zinc sides','larder cool food cupboard '+_h,saf,_p)])
add12(S_,'Heating and cooling',[('nz_fir','Parlor fireplace with a mirror above','mantel tiles hearth grate '+_h,fir,_w),('nz_fi2','Bedroom fireplace with flowered tiles','mantel small hearth grate '+_h,lambda:fir(1.10,0),['#f4f2ec','#b7cfba','#3a3d3c'])])
add12(S_,'Workshop',[('nz_cop','Washhouse copper in a brick ring','boiler laundry fire hot water '+_h,cop,_1),('nz_tub','Twin washing tubs with a wringer','laundry mangle washboard sink '+_h,tub,_1)])
add12(S_,'Food',[('nz_jar','Six jars of bottled fruit','preserves peaches plums pears pantry '+_h,jar,_1),('nz_cak','Cream sponge cake on a stand','strawberries jam tea '+_h,cak,_1),('nz_scn','Plate of scones with jam and cream','baking morning tea '+_h,sco,_1)])
add12(S_,'Dishes',[('nz_tin','Stack of cake tins','biscuits shortbread baking storage '+_h,tin,_1),('nz_tea','Teapot in a knitted cosy with two cups','tea wool '+_h,tea,_1)])
add12(S_,'Little things',[('nz_gum','Pair of rubber boots','wellingtons gumboots rain garden mud '+_h,gum,['#3a3d3c','#4f6b58','#b8423a','#d9a62e'])])
add12(S_,'Play',[('nz_fox','Fox and geese board','game pegs two players strategy '+_h,fox,_w)])
add12(S_,'Outdoor sports',[('nz_cri','Backyard cricket set','bat ball wicket stumps game '+_h,cri,_1)])
add12(S_,'Outdoors',[('nz_lin','Clothesline with washing and a prop','laundry sheets dry yard '+_h,lin,_1)])
add12(S_,'Plants',[('nz_cab','Cabbage tree','ti kouka cordyline native garden tree '+_h,cab,_1),('nz_fer','Tree fern','ponga native garden fronds '+_h,fer,_1),('nz_flx','Flax bush in flower','harakeke native garden leaves '+_h,flx,_1),('nz_hyd','Blue hydrangea','bush flowers garden shade '+_h,hyd,_1)])
add12(S_,'Wall art',[('nz_prt','Framed print of a fantail','bird yellow flowers picture '+_h,prt,_w)],'w')
add12(S_,'Storage',[('nz_shl','Kitchen shelf with cup hooks','wall bracket display '+_h,shl,_p)],'w')
add12(S_,'Lamps',[('nz_chd','Brass hanging lamp with three ruffled shades','chandelier dining parlor '+_h,chd,_1),('nz_pen','Cut glass hall lamp on chains','pendant entry '+_h,pen,_1),('nz_cei','Flush ceiling lamp in a pressed rose','opal bowl '+_h,cei,['#f4f2ec','#b7cfba','#8fb0bd'])],'c')
add12(S_,'Lamps',[('nz_sco','Brass wall lamp with a ruffled shade','sconce '+_h,sco_,_1),('nz_owl','Verandah wall lantern','outdoor porch six-sided painted '+_h,owl,['#2b2f30','#f4f2ec','#4f6b58'])],'w')
add12(S_,'Lamps',[('nz_flo','Floor lamp with a fringed shade','standing reading '+_h,flo,_w),('nz_lmp','Brass table lamp with a ruffled shade','bedside desk '+_h,lmp,_1)])
LAMP.update(nz_chd=(-.66,1.5),nz_pen=(-.58,1.0),nz_cei=(-.10,1.2),nz_sco=(.5,.7),nz_owl=(.5,1.0),nz_flo=(.8,1.0),nz_lmp=(.6,.7))
KIT2+=KIT12[K153:]
import opener
for _i,_f in dict(nz_nst=nst,nz_war=war,nz_dch=dch,nz_dsk=dsk,nz_sid=sid,nz_drs=drs,nz_saf=saf,nz_kit=lambda o:kitu(0,o),nz_snk=lambda o:kitu(1,o)).items():opener.OWN[_i]=lambda _f=_f:_f(1)
