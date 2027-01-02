"""Furniture and things for a 1920s shophouse in Singapore, lived in today: teak and blackwood, marble, rattan and cane, flowered tiles, enamel, orchids, games for the covered walkway. Our own designs; nothing is copied from a maker."""
_y=open(__file__.replace('kit2.py','kit154.py')).read().replace('K154=len(KIT12)','');exec(_y[_y.index('_x0='):_y.index('\n# ---- seats')]);exec(_y[_y.index('def arcb('):_y.index('def bed(')]);exec(_y[_y.index('GL='):_y.index('def bushl(')]);_w3=open(__file__.replace('kit2.py','kit153.py')).read();exec(_w3[_w3.index('def blade('):_w3.index('def cab(')]);exec(_w3[_w3.index('def gsh('):_w3.index('def ',_w3.index('def gsh(')+9)]);K155=len(KIT12)
TK=(.300,.150,.072);TL=(.44,.25,.13);TD=(.15,.07,.035);BK=(.085,.045,.032);BL=(.15,.085,.055);RT=(.66,.45,.22);RTD=(.46,.28,.12);CE=(.16,.42,.38);PI=(.82,.42,.44);YL=(.86,.62,.16);LGR=(.30,.55,.28);NV=(.06,.11,.30);ENB=(.10,.22,.48)
# ---- helpers
def tile_(m,s,x,y,z,k=0,t=.010):   # a flowered tile facing forward: a pale ground, a big flower, leaves in the corners
    P=((PI,YL,LGR,(.88,.86,.76)),(YL,PI,LGR,(.62,.80,.76)),((.20,.36,.62),YL,CE,(.90,.88,.80)),(CE,PI,YL,(.90,.82,.66)))[k%4];b_(m,'gloss',s-.003,s-.003,t,x,y,z+t/2,P[3],.0025);zz=z+t
    for i in range(8):a=2*pi*i/8+pi/8;r=s*.19;S(m,'gloss',s*.075,(x+r*cos(a),y+r*sin(a),zz),P[0],.9,8)
    for i in range(6):a=2*pi*i/6;S(m,'gloss',s*.045,(x+s*.085*cos(a),y+s*.085*sin(a),zz+.0015),tuple(min(1,c*1.15) for c in P[0]),.9,7)
    S(m,'gloss',s*.05,(x,y,zz+.002),P[1],1,9)
    for i in range(4):
        a=pi/4+pi/2*i
        for q in(-.34,0,.34):S(m,'gloss',s*.045,(x+s*(.43-.03*abs(q))*cos(a+q),y+s*(.43-.03*abs(q))*sin(a+q),zz),P[2],.9,7)
    for i in range(4):a=pi/2*i;S(m,'gloss',s*.030,(x+s*.42*cos(a),y+s*.42*sin(a),zz),P[1],.8,7)
def cane(m,w,h,x,y,z,rx=0.,C=RT,g=.021):   # a woven cane panel, seen from both sides
    o=M();n=max(3,round(w/g));k=max(3,round(h/g))
    for i in range(n+1):b_(o,'rattan',.0045,h,.0022,-w/2+w*i/n,0,0,C,0)
    for j in range(k+1):b_(o,'rattan',w,.0045,.0022,0,-h/2+h*j/k,.001,C,0)
    for i in range(n+k):   # slanting strands
        u0=-w/2+(i-k)*w/n;a=max(0,-(u0+w/2)/(w/n));b=min(k,(w/2-u0)/(w/n))
        if b-a>.3:
            for s in(1,-1):rod(o,'rattan',(s*(u0+a*w/n),-h/2+h*a/k,0),(s*(u0+b*w/n),-h/2+h*b/k,0),.0014,C,4)
    m.merge(o,(x,y,z),0,1,rx)
def fret(m,w,h,x,y,z,C,mat='oak',t=.012):   # an open panel of straight bars, each square set inside the next
    o=M()
    for q in(1,.62):
        a,b=w*q,h*q
        for s in(-1,1):b_(o,mat,a,.012,t,0,s*(b/2-.006),0,C,.002);b_(o,mat,.012,b,t,s*(a/2-.006),0,0,C,.002)
    for s in(-1,1):b_(o,mat,w*.19,.012,t,s*w*.405,0,0,C,.002);b_(o,mat,.012,h*.19,t,0,s*h*.405,0,C,.002)
    m.merge(o,(x,y,z))
def msh(m,w,h,x,y,z,C=(.50,.54,.50)):
    for i in range(round(w/.024)+1):b_(m,'steel',.0016,h,.0016,x-w/2+w*i/round(w/.024),y,z,C,0)
    for j in range(round(h/.024)+1):b_(m,'steel',w,.0016,.0016,x,y-h/2+h*j/round(h/.024),z+.001,C,0)
def bwl(m,x,y,z,r,h,C,mat='ceramic',n=28,t=.004):L(m,mat,[(0,0),(r*.45,0),(r*.48,h*.10),(r*.80,h*.42),(r,h),(r-t,h),(r*.80-t,h*.44),(r*.40,h*.16),(0,h*.14)],(x,y,z),C,n)
def plt(m,x,y,z,r,C=WH,mat='ceramic'):L(m,mat,[(0,0),(r*.6,0),(r*.97,r*.16),(r,r*.17),(r*.97,r*.185),(r*.6,.006),(0,.006)],(x,y,z),C,34)
# ---- seats
def cha():   # a dark wooden coffee-room chair: a round seat with a marble-smooth dip, a hoop back with three flat slats
    m=M();C=BK;H=.45;L(m,'oak',[(0,H-.028),(.185,H-.028),(.205,H-.016),(.205,H),(.185,H+.004),(.15,H-.006),(0,H-.008)],(0,0,0),C,44)
    for s in(-1,1):T(m,'oak',cr([(s*.145,H-.02,.125),(s*.155,.24,.145),(s*.172,0,.168)],6),.0145,9,C);T(m,'oak',cr([(s*.172,0,-.215),(s*.155,.24,-.180),(s*.165,H,-.165),(s*.178,.66,-.195),(s*.150,.83,-.225),(s*.070,.905,-.238),(0,.918,-.240)],6),.0145,9,C)
    ring(m,'oak',.168,.009,(0,.235,0),C,40,0,7)
    for x in(-.075,0,.075):T(m,'oak',cr([(x*.8,H,-.172),(x,.62,-.196),(x*1.05,.80,-.222),(x*.95,.905-.5*abs(x)*abs(x)*6,-.238)],5),.011,6,BL)
    T(m,'oak',cr([(-.168,.655,-.192),(0,.665,-.215),(.168,.655,-.192)],8),.011,8,C);return m
def arm(W=.70,seats=1):   # a rattan easy chair or settee: bent poles wound with cane, a cushion, arms wide enough for a cup
    m=M();D=.74;w=W if seats==1 else 1.34;C=RT;r=.016
    for s in(-1,1):
        x=s*(w/2-.03);T(m,'rattan',cr([(x,0,.30),(x,.34,.315),(x,.56,.29),(x,.615,.16),(x,.625,-.05),(x,.66,-.24)],6),r,10,C);T(m,'rattan',cr([(x,0,-.28),(x,.38,-.25),(x,.72,-.315),(x*.94,.93,-.375)],6),r,10,C)
        b_(m,'rattan',.085,.014,.40,x,.632,.06,RTD,.006);rod(m,'rattan',(x,.13,.302),(x,.13,-.272),.011,C,8);rod(m,'rattan',(x,.30,.312),(x,.30,-.258),.013,C,8)
        for y in(.02,.285,.60):ring(m,'rattan',.0175,.0045,(x,y,.30 if y<.5 else .20),RTD,16,0,5)
        for i in range(4):z=.20-.12*i;T(m,'rattan',cr([(x,.30,z),(x,.46,z-.028),(x,.622,z)],5),.008,6,RTD)
    for y,z in((.30,.312),(.13,.302),(.30,-.258),(.66,-.300),(.93,-.375)):rod(m,'rattan',(-w/2+.03,y,z),(w/2-.03,y,z),.013,C,8)
    n=round(w/.075)
    for i in range(1,n):x=-w/2+.03+(w-.06)*i/n;T(m,'rattan',cr([(x,.31,-.25),(x,.62,-.285),(x*.97,.925,-.372)],5),.0075,6,C if i%2 else RTD)
    for i in range(round(w/.11)):x=-w/2+.09+(w-.18)*i/max(1,round(w/.11)-1);T(m,'rattan',cr([(x-.045,.13,.302),(x,.225,.308),(x+.045,.13,.302)],5),.006,5,RTD)
    for i in range(7):rod(m,'rattan',(-w/2+.04,.302,.26-.085*i),(w/2-.04,.302,.26-.085*i),.008,C,6)
    sw=(w-.14)/seats
    for i in range(seats):
        x=-(w-.14)/2+sw*(i+.5);PI_(m,'linen',sw-.01,.10,.53,(x,.365,.030),(1,1,1),.035,4,.016);o=M();PI_(o,'linen',sw-.02,.42,.09,(0,0,0),(1,1,1),.035,4,.022);m.merge(o,(x,.625,-.235),0,1,-.16)
    return m
def stl():   # a drum-shaped blackwood stool with a round of marble in its seat
    m=M();H=.46;L(m,'oak',[(.150,H-.012),(.165,H),(.178,H-.004),(.180,H-.030),(.160,H-.040),(0,H-.040)][::-1],(0,0,0),BK,44);L(m,'ceramic',[(0,H-.040),(.152,H-.040),(.152,H-.007),(0,H-.007)],(0,0,0),MA,44)
    for k in range(5):a=2*pi*k/5+.3;c,s=cos(a),sin(a);T(m,'oak',cr([(.155*c,H-.03,.155*s),(.195*c,.33,.195*s),(.195*c,.17,.195*s),(.150*c,.045,.150*s),(.172*c,.018,.172*s)],6),.018,8,BK)
    ring(m,'oak',.160,.016,(0,.030,0),BK,44,0,8);ring(m,'oak',.172,.009,(0,H-.060,0),BL,44,0,7);return m
def bnc():   # a long hall bench of blackwood: an open back with three marble rounds, curled arms
    m=M();W,D,H=1.60,.54,.46;C=BK;b_(m,'oak',W,.032,D,0,H-.016,0,C,.008);b_(m,'oak',W-.08,.050,.022,0,H-.058,D/2-.045,C,.004);b_(m,'oak',W-.08,.050,.022,0,H-.058,-D/2+.045,C,.004)
    for s in(-1,1):
        for z in(-1,1):b_(m,'oak',.050,H-.03,.050,s*(W/2-.05),(H-.03)/2,z*(D/2-.045),C,.010);b_(m,'oak',.065,.030,.065,s*(W/2-.05),.015,z*(D/2-.045),BL,.008)
        b_(m,'oak',.045,.52,.040,s*(W/2-.03),H+.26,-D/2+.030,C,.008);T(m,'oak',cr([(s*(W/2-.03),H+.25,-D/2+.03),(s*(W/2-.03),H+.265,.02),(s*(W/2-.03),H+.235,D/2-.09),(s*(W/2-.03),H+.155,D/2-.05),(s*(W/2-.03),H+.11,D/2-.10),(s*(W/2-.03),H,D/2-.07)],6),.019,9,C);b_(m,'oak',.030,.030,D-.10,s*(W/2-.05),.11,0,C,.004)
    z=-D/2+.030;b_(m,'oak',W-.06,.045,.034,0,H+.505,z,C,.010);b_(m,'oak',W-.06,.030,.030,0,H+.07,z,C,.006);b_(m,'oak',.62,.040,.034,0,H+.545,z,C,.014);b_(m,'oak',.30,.030,.032,0,H+.575,z,C,.012)
    for i in(-1,0,1):
        x=i*.50;r=.165;ring(m,'oak',r,.014,(x,H+.285,z),C,44,pi/2,8)
        for q,f in((1,0),(-1,pi)):o=M();L(o,'ceramic',[(r-.006,0),(0,.004)],(0,0,0),MA,40);m.merge(o,(x,H+.285,z+q*.004),f,1,pi/2)
        for sx in(-1,1):b_(m,'oak',.020,.40,.022,x+sx*.215,H+.285,z,C,.003);[fret(m,.050,.050,x+sx*.175,H+.285+sy*.165,z,BL,'oak',.012) for sy in(-1,1)]
        for a in(pi/2,-pi/2):b_(m,'oak',.020,.040,.018,x,H+.285+sin(a)*(r+.025),z,C,.002)
    return m
# ---- tables
def tab(W=1.90,D=.95,H=.755):   # a long teak table on six square legs, joined by rails near the floor
    m=M();b_(m,'oak',W,.032,D,0,H-.016,0,TK,.006);b_(m,'oak',W-.10,.07,D-.10,0,H-.068,0,TD,.004)
    [b_(m,'oak',(W-.02)/6-.003,.004,D-.16,-W/2+.01+(W-.02)*(i+.5)/6,H+.0005,0,TL,.001) for i in range(6)];[b_(m,'oak',W-.01,.004,.075,0,H+.0006,s*(D/2-.042),TK,.001) for s in(-1,1)]
    for x in(-1,0,1):
        for z in(-1,1):b_(m,'oak',.062,H-.10,.062,x*(W/2-.10),(H-.10)/2,z*(D/2-.10),TK,.008);b_(m,'oak',.076,.030,.076,x*(W/2-.10),.10,z*(D/2-.10),TD,.008)
        b_(m,'oak',.034,.034,D-.20,x*(W/2-.10),.165,0,TD,.004)
    b_(m,'oak',W-.20,.034,.034,0,.165,0,TD,.004);[fret(m,.20,.075,x*(W/4-.05)+sx*.0,H-.145,z*(D/2-.10),TD) for x in(-1,1) for z in(-1,1) for sx in(0,)];return m
def rnd(R_=.45,H=.755):   # a round marble table on a dark wooden foot with four curled feet
    m=M();L(m,'ceramic',[(0,H-.026),(R_-.012,H-.026),(R_,H-.014),(R_-.004,H),(0,H)],(0,0,0),MA,64);L(m,'oak',[(0,H-.060),(R_-.06,H-.060),(R_-.03,H-.045),(R_-.03,H-.026),(0,H-.026)],(0,0,0),BK,56)
    for p in((.1,.2,.25,-.1),(-.3,.05,-.08,-.3),(.28,-.22,.05,-.33)):T(m,'ceramic',cr([(p[0]*R_*2*.9,H-.0012,p[1]*R_*2*.9),((p[0]+p[2])*R_*.9,H-.0012,(p[1]+p[3])*R_*.9+.03),(p[2]*R_*2*.9,H-.0012,p[3]*R_*2*.9)],6),.0022,5,MV)
    L(m,'oak',[(0,.13),(.055,.13),(.075,.17),(.045,.22),(.040,.30),(.060,.38),(.065,.46),(.040,.54),(.045,.60),(.11,.66),(.16,H-.058),(0,H-.058)],(0,0,0),BK,30)
    for k in range(4):a=pi/4+k*pi/2;c,s=cos(a),sin(a);T(m,'oak',cr([(.03*c,.20,.03*s),(.12*c,.19,.12*s),(.22*c,.10,.22*s),(.29*c,.030,.29*s),(.335*c,.030,.335*s),(.325*c,.060,.325*s)],6),.023,9,BK)
    return m
def low():   # a low rattan table with a round glass top over woven cane
    m=M();R_=.40;H=.42
    for y in(H-.030,.12):ring(m,'rattan',R_-.03,.015,(0,y,0),RT,52,0,9)
    for k in range(4):a=pi/4+k*pi/2;c,s=cos(a),sin(a);T(m,'rattan',cr([((R_-.03)*c,H-.02,(R_-.03)*s),((R_-.085)*c,.27,(R_-.085)*s),((R_-.03)*c,.12,(R_-.03)*s),((R_-.01)*c,0,(R_-.01)*s)],6),.015,9,RT);[ring(m,'rattan',.018,.0045,((R_-.03)*c,y,(R_-.03)*s),RTD,14,0,5) for y in(H-.05,.10)]
    for i in range(-6,7):u=i*.055;l=sqrt(max(0,(R_-.035)**2-u*u));rod(m,'rattan',(u,H-.028,-l),(u,H-.028,l),.006,RTD,5);rod(m,'rattan',(-l,H-.022,u),(l,H-.022,u),.006,RT,5);rod(m,'rattan',(u,.12,-l),(u,.12,l),.007,RTD,5)
    L(m,'clear',[(0,H-.008),(R_-.004,H-.008),(R_,H-.004),(R_-.004,H),(0,H)],(0,0,0),(.80,.90,.88),60);return m
def dsk(o=0):   # a teak desk with a drawer stack on each side and a low letter rack at the back
    m=M();W,D,H=1.30,.62,.76;zf=D/2-.020;b_(m,'oak',W,.030,D,0,H-.015,0,TK,.006);b_(m,'leather',W-.22,.003,D-.20,0,H+.0006,.04,(.06,.16,.12),.001)
    for s in(-1,1):
        x=s*(W/2-.195);b_(m,'oak',.345,H-.16,.012,x,.13+(H-.16)/2,-D/2+.02,TD,0)
        for q in(-1,1):b_(m,'oak',.022,H-.14,D-.03,x+q*.172,.11+(H-.14)/2,0,TK,.003);[b_(m,'oak',.040,.12,.040,x+q*.158,.06,z*(D/2-.045),TD,.006) for z in(-1,1)]
        b_(m,'oak',.345,.018,D-.04,x,.125,0,TK,.002)
        for j,(y,h) in enumerate(((.235,.190),(.435,.180),(.625,.170))):drw(m,.314,h,x,y,zf,.24 if o and j==2 and s>0 else 0,TL,.30)
    b_(m,'oak',W-.76,.022,D-.06,0,H-.140,0,TK,.002);drw(m,W-.78,.090,0,H-.080,zf,.20 if o else 0,TL,.40);z=-D/2+.075
    b_(m,'oak',W-.10,.016,.13,0,H+.150,z,TK,.004)
    for i in range(7):b_(m,'oak',.014,.145,.12,-W/2+.06+(W-.12)*i/6,H+.072,z,TD,.002)
    for i,c in enumerate((CM,BU,WH,TC)):b_(m,'paper',.012,.10,.085,-.44+.035*i,H+.052,z,c,.001)
    return m
def nst(o=0):   # a bedside cupboard: a plain top, a drawer and a slatted door
    m=M();W,D,H=.46,.38,.60;zf=D/2-.020;b_(m,'oak',W,.028,D,0,H-.014,0,TK,.005)
    for s in(-1,1):b_(m,'oak',.028,H-.03,D-.03,s*(W/2-.022),(H-.03)/2,0,TK,.004)
    b_(m,'oak',W-.06,H-.12,.012,0,.09+(H-.12)/2,-D/2+.022,TD,0);b_(m,'oak',W-.06,.018,D-.04,0,.095,0,TK,.002);b_(m,'oak',W-.06,.014,D-.04,0,H-.170,0,TK,.002);drw(m,W-.082,.122,0,H-.096,zf,.16 if o else 0,TL,.32)
    q=M();w=W-.078;h=H-.290;[b_(q,'oak',.040,h,.018,u,h/2,0,TK,.003) for u in(.020,w-.020)];[b_(q,'oak',w-.08,.040,.018,w/2,y,0,TK,.003) for y in(.020,h-.020)];n=9
    for i in range(n):e=M();b_(e,'oak',w-.078,.030,.006,0,0,0,TL,.001);q.merge(e,(w/2,.045+(h-.09)*(i+.5)/n,0),0,1,.5)
    S(q,'brass',.010,(w-.022,h*.55,.016),BZ,1,10);m.merge(q,(-W/2+.039,.106,zf),-1.75 if o else 0)
    if o:b_(m,'paper',.17,.030,.23,-.02,.121,0,CE,.003);b_(m,'paper',.16,.026,.22,-.015,.150,.005,CM,.003)
    return m
# ---- beds
def bed(W=1.60,L_=2.02,H=2.12):   # a teak bed with four slim posts, a frame above and a white net tied back at the corners
    m=M();X=W/2+.045;Z=L_/2+.045;h=.42
    for s in(-1,1):
        for z in(-1,1):b_(m,'oak',.060,.62,.060,s*X,.31,z*Z,TK,.006);L(m,'oak',[(0,0),(.030,0),(.022,.04),(.026,.30),(.020,.80),(.022,H-.70),(.030,H-.66),(0,H-.62)],(s*X,.62,z*Z),TK,16)
        b_(m,'oak',.030,.14,2*Z-.05,s*X,h-.05,0,TK,.005);b_(m,'oak',.030,.036,2*Z,s*X,H-.012,0,TK,.004)
    for z in(-1,1):b_(m,'oak',2*X,.036,.030,0,H-.012,z*Z,TK,.004);b_(m,'oak',2*X-.05,.14,.030,0,h-.05,z*Z,TK,.005)
    b_(m,'oak',2*X-.06,.045,.032,0,1.16,-Z,TK,.012);b_(m,'oak',2*X-.06,.032,.028,0,.80,-Z,TK,.006);n=round((2*X-.10)/.32)
    for i in range(n):x=-X+.05+(2*X-.10)*(i+.5)/n;fret(m,(2*X-.10)/n-.02,.32,x,.98,-Z,TL,'oak',.018)
    b_(m,'oak',2*X-.03,.02,L_,0,h-.03,0,TD,.002);PI_(m,'cotton',W,.19,L_-.02,(0,h+.075,0),WH,.06,6,.014);PI_(m,'cotton',W+.05,.060,L_*.60,(0,h+.165,L_*.19),(1,1,1),.024,6,.008);PI_(m,'cotton',W+.03,.050,.26,(0,h+.190,-.10),WH,.020,5,.006)
    k=2 if W>1.3 else 1
    for i in range(k):o=M();PI_(o,'cotton',.62,.15,.38,(0,0,0),WH,.06,6,.024);m.merge(o,((i-(k-1)/2)*.74,h+.245,-L_/2+.24),0,1,.16)
    for s in(-1,1):   # the net: gathered at the posts
        for z in(-1,1):
            c=(s*(X-.005),z*(Z-.005))
            for j in range(7):
                a=2*pi*j/7;T(m,'cotton',cr([(c[0]-s*.075+.055*cos(a),H-.03,c[1]-z*.075+.055*sin(a)),(c[0]-s*.045+.045*cos(a),1.55,c[1]-z*.045+.045*sin(a)),(c[0]-s*.030+.030*cos(a),1.10,c[1]-z*.030+.030*sin(a)),(c[0]-s*.045+.044*cos(a),.66,c[1]-z*.045+.044*sin(a))],5),.019,7,(.93,.92,.88))
            ring(m,'cotton',.048,.010,(c[0]-s*.030,1.10,c[1]-z*.030),CE,20,0,6)
    for s in(-1,1):   # a short valance along the top
        for (L0,ax) in((2*Z,1),(2*X,0)):
            k=round(L0/.055)
            for i in range(k):
                u=-L0/2+L0*(i+.5)/k;b_(m,'cotton',.030 if not ax else .010,.16,.010 if not ax else .030,(s*(X+.008*(i%2)) if ax else u),H-.11,(u if ax else s*(Z+.008*(i%2))),(.93,.92,.88),.004);b_(m,'cotton',.027 if not ax else .010,.16,.010 if not ax else .027,(s*X if ax else u+L0/k/2),H-.11,(u+L0/k/2 if ax else s*Z),(.93,.92,.88),.004) if i<k-1 else None
    return m
# ---- storage
def war(o=0):   # a teak wardrobe: a long mirror on one door, cane on the other, a drawer beneath
    m=M();W,D,H=1.20,.58,2.02;zf=D/2-.020;y0=.40
    for s in(-1,1):b_(m,'oak',.030,H-.08,D-.03,s*(W/2-.025),.06+(H-.08)/2,0,TK,.004);[b_(m,'oak',.060,.11,.060,s*(W/2-.045),.055,z*(D/2-.05),TD,.010) for z in(-1,1)]
    b_(m,'oak',W-.06,H-.10,.012,0,.07+(H-.10)/2,-D/2+.020,TD,0);b_(m,'oak',W-.05,.026,D-.04,0,.110,0,TK,.003);b_(m,'oak',W-.06,.022,D-.05,0,y0-.016,0,TK,.003);b_(m,'oak',W+.04,.034,D+.03,0,H-.010,0,TK,.010);b_(m,'oak',W+.01,.026,D,0,H-.040,0,TD,.006)
    arcb(m,W-.08,.030,.16,H+.004,D/2-.03,TK,.026);[S(m,'oak',(.036,.028,.020)[abs(j)],(j*.058,H+.078-.006*abs(j),D/2-.014),TL,.8,12) for j in(-2,-1,0,1,2)]
    drw(m,W-.082,.236,0,.246,zf,.26 if o else 0,TL,.44);w=(W-.078)/2;h=H-.060-y0
    for s in(-1,1):
        q=M();[b_(q,'oak',.055,h-.006,.022,-s*u,h/2,0,TK,.004) for u in(.029,w-.029)];[b_(q,'oak',w-.10,.070,.020,-s*w/2,y,0,TK,.004) for y in(.036,h-.036)]
        if s<0:f_(q,'oak',w-.10,h-.13,.008,-s*w/2,h/2,-.006,TD);f_(q,'mirror',w-.112,h-.142,.004,-s*w/2,h/2,.001,(.95,.95,.95))
        else:b_(q,'oak',w-.10,.050,.018,-s*w/2,h*.48,0,TK,.003);f_(q,'oak',w-.10,h-.13,.004,-s*w/2,h/2,-.008,RTD);cane(q,w-.11,h*.48-.10,-s*w/2,.070+(h*.48-.095)/2,.0,0,RT,.030);cane(q,w-.11,h*.52-.10,-s*w/2,h*.48+.025+(h*.52-.095)/2,.0,0,RT,.030)
        S(q,'brass',.013,(-s*(w-.030),h*.47,.020),BZ,1,12);m.merge(q,(s*(W/2-.039),y0,zf),s*1.9 if o else 0)
    if o:
        b_(m,'oak',W-.08,.016,D-.08,0,1.66,-.02,TD,0);rod(m,'brass',(-W/2+.04,1.58,-.02),(W/2-.04,1.58,-.02),.011,BZ,10)
        for i,c in enumerate((WH,CE,PI,CM,NV,WH,YL,LGR)):x=-.42+.12*i;PI_(m,'cotton',.032,.94 if i%2 else .74,.38,(x,1.52-(.47 if i%2 else .37),-.02),c,.014,3,.004);T(m,'black',[(x,1.52,-.02),(x,1.565,-.02),(x,1.60,-.02)],.003,6,FE)
        for x in(-.26,.26):[PI_(m,'cotton',.38,.060,.34,(x,1.70+.058*i,-.02),c,.024,4,.008) for i,c in enumerate((WH,(CM,CE)[x>0]))]
    return m
def dre(o=0):   # a chest of four drawers with a tilting mirror between two posts
    m=M();W,D,H=1.05,.48,.86;zf=D/2-.018;b_(m,'oak',W,.028,D,0,H-.014,0,TK,.006)
    for s in(-1,1):b_(m,'oak',.030,H-.03,D-.03,s*(W/2-.022),(H-.03)/2,0,TK,.004)
    b_(m,'oak',W-.06,H-.12,.012,0,.09+(H-.12)/2,-D/2+.020,TD,0);b_(m,'oak',W-.06,.060,.020,0,.060,zf-.03,TD,.004);b_(m,'oak',W-.06,.018,D-.04,0,.095,0,TK,.002)
    for j,y in enumerate((.192,.370,.548,.734)):drw(m,W-.082,(.168,.168,.168,.176)[j],0,y,zf,.24 if o and j==3 else 0,TL,.44)
    if o:PI_(m,'cotton',.36,.05,.15,(-.16,.775,D/2+.09),WH,.02,4,.006);PI_(m,'cotton',.30,.05,.15,(.24,.775,D/2+.09),CE,.02,4,.006)
    z=-D/2+.07
    for s in(-1,1):L(m,'oak',[(0,0),(.030,0),(.030,.05),(.016,.09),(.021,.30),(.014,.56),(.020,.60),(.012,.63),(0,.64)],(s*.345,H,z),TK,16)
    b_(m,'oak',.72,.024,.060,0,H+.012,z,TK,.006);q=M();[b_(q,'oak',.040,.66,.026,s*.290,0,0,TK,.008) for s in(-1,1)];[b_(q,'oak',.58,.040,.026,0,s*.330,0,TK,.008) for s in(-1,1)];f_(q,'oak',.55,.63,.006,0,0,-.008,TD);f_(q,'mirror',.545,.625,.004,0,0,.002,(.95,.95,.95));[S(q,'brass',.014,(s*.318,0,0),BZ,1,10) for s in(-1,1)];m.merge(q,(0,H+.42,z),0,1,-.10);return m
def sid(o=0):   # a food cupboard with wire mesh in the doors, a tiled band, its feet in small bowls
    m=M();W,D,H=1.00,.46,1.62;zf=D/2-.018;y0=.16
    for s in(-1,1):
        b_(m,'oak',.040,H-.05,.040,s*(W/2-.022),.03+(H-.05)/2,zf-.006,TK,.005);b_(m,'oak',.040,H-.05,.040,s*(W/2-.022),.03+(H-.05)/2,-D/2+.022,TK,.005);b_(m,'oak',.014,.48,D-.08,s*(W/2-.022),y0+.24,0,TK,.002)
        [bwl(m,s*(W/2-.022),0,z,.055,.040,(.90,.90,.86)) for z in(zf-.006,-D/2+.022)]
        for i in range(16):b_(m,'steel',.0016,.68,.0016,s*(W/2-.020),1.18,-D/2+.045+(D-.09)*i/15,(.50,.54,.50),0)
        for i in range(28):b_(m,'steel',.0016,.0016,D-.08,s*(W/2-.021),.845+.0245*i,0,(.50,.54,.50),0)
        b_(m,'oak',.026,.040,D-.07,s*(W/2-.022),.820,0,TK,.003)
    b_(m,'oak',W+.03,.030,D+.03,0,H-.012,0,TK,.008);b_(m,'oak',W-.05,H-.20,.010,0,y0+(H-.20)/2,-D/2+.016,TD,0)
    for y in(y0+.008,.66,.84,1.12,1.36):b_(m,'oak',W-.06,.016,D-.05,0,y,0,TK,.002)
    for i in range(7):tile_(m,.130,-.390+.130*i,.750,zf-.010,i%2,.008)
    b_(m,'oak',W-.08,.018,.030,0,.828,zf-.006,TK,.003);b_(m,'oak',W-.08,.018,.030,0,.674,zf-.006,TK,.003);w=(W-.090)/2
    for s in(-1,1):
        q=M();h=.470;[b_(q,'oak',.045,h,.020,-s*u,h/2,0,TK,.003) for u in(.024,w-.024)];[b_(q,'oak',w-.08,.045,.018,-s*w/2,y,0,TK,.003) for y in(.024,h-.024)];b_(q,'oak',w-.085,h-.085,.010,-s*w/2,h/2,-.002,TL,.002);S(q,'brass',.011,(-s*(w-.026),h*.6,.018),BZ,1,10);m.merge(q,(s*(W/2-.045),y0+.020,zf),s*1.8 if o else 0)
        q=M();h=.720;[b_(q,'oak',.040,h,.020,-s*u,h/2,0,TK,.003) for u in(.021,w-.021)];[b_(q,'oak',w-.07,.040,.018,-s*w/2,y,0,TK,.003) for y in(.021,h-.021)];msh(q,w-.075,h-.075,-s*w/2,h/2,0);S(q,'brass',.011,(-s*(w-.024),h*.45,.018),BZ,1,10);m.merge(q,(s*(W/2-.045),.858,zf),s*1.8 if o else 0)
    for i in range(5):x=-.36+.18*i;plt(m,x,.849,0,.075,(WH,CE,WH,PI,WH)[i]);bwl(m,x,1.129,0,.062,.055,(WH,BU,WH,YL,WH)[i]);bwl(m,x,1.369,0,.055,.05,(PI,WH,CE,WH,BU)[i])
    if o:[bwl(m,-.28+.28*i,y0+.018,-.02,.11,.09,(ENB,WH,CE)[i],'enamel') for i in range(3)]
    return m
def cup(o=0):   # a tall glazed cabinet for the good cups: two glass doors over two drawers
    m=M();W,D,H=.96,.40,1.96;zf=D/2-.018;C=BK
    for s in(-1,1):b_(m,'oak',.030,H-.06,D-.03,s*(W/2-.022),.03+(H-.06)/2,0,C,.005);b_(m,'oak',.050,.10,.050,s*(W/2-.03),.05,zf-.01,BL,.010)
    b_(m,'oak',W-.05,H-.13,.012,0,.09+(H-.13)/2,-D/2+.020,(.30,.20,.13),0);b_(m,'oak',W+.05,.040,D+.04,0,H-.018,0,C,.012);b_(m,'oak',W-.05,.022,D-.04,0,.110,0,C,.003)
    for s in(-1,1):drw(m,(W-.09)/2-.006,.190,s*(W-.09)/4,.225,zf,.20 if o and s>0 else 0,BL,.36)
    for y in(.335,.72,1.06,1.40,1.72):b_(m,'oak',W-.06,.016,D-.05,0,y,-.005,C,.002)
    w=(W-.078)/2;h=H-.060-.350
    for s in(-1,1):q=M();dor_(q,0,0,0,w-.002,h-.004,-s,0,C,'oak','g');m.merge(q,(s*(W/2-.039),.348,zf),s*1.9 if o else 0);[fret(m,w-.08,.10,s*w/2,H-.120,zf+.011,BL) for _ in(0,)] if not o else None
    for i in range(4):
        x=-.33+.22*i;o_=M();plt(o_,0,0,0,.095,(WH,PI,WH,CE)[i]);m.merge(o_,(x,.820,-.105),0,1,pi/2-.15);o_=M();plt(o_,0,0,0,.090,(CE,WH,YL,WH)[i]);m.merge(o_,(x,1.155,-.105),0,1,pi/2-.15)
        bwl(m,x,.728,.03,.052,.048,(CE,WH,PI,WH)[i]);bwl(m,x,1.068,.03,.050,.046,(WH,YL,WH,BU)[i]);bwl(m,x,.343,.0,.080,.070,(WH,CE,WH,PI)[i])
    L(m,'ceramic',[(0,0),(.045,0),(.075,.035),(.078,.075),(.050,.110),(.028,.115),(0,.135)],(-.22,1.408,0),CE,28);T(m,'ceramic',cr([(-.15,1.45,0),(-.10,1.475,0),(-.085,1.525,0)],5),.010,8,CE);T(m,'ceramic',cr([(-.29,1.49,0),(-.335,1.48,0),(-.33,1.43,0),(-.285,1.425,0)],5),.006,7,CE);S(m,'ceramic',.010,(-.22,1.548,0),YL,1,9)
    L(m,'ceramic',[(0,0),(.05,0),(.085,.07),(.080,.13),(.040,.175),(.042,.21),(0,.20)],(.20,1.408,0),PI,28);[bwl(m,.0+.08*i,1.408,.06,.034,.032,WH) for i in(-1,0,1)];return m
# ---- kitchen
def kitu(k,o=0):   # kitchen counters: teak doors with slats, a pale stone top, flowered tiles at the back. k=1 a deep stone sink
    m=M();W,H,D=.90,.90,.60;zf=D/2-.028;w=(W-.100)/2
    for s in(-1,1):b_(m,'oak',.046,H-.045,D-.02,s*(W/2-.023),(H-.045)/2,-.01,TK,.004)
    b_(m,'oak',W-.09,.10,D-.06,0,.05,-.02,TD,0);b_(m,'oak',W-.09,H-.05,.012,0,(H-.05)/2,-D/2+.008,TD,0);b_(m,'oak',W-.09,.03,.03,0,H-.050,zf-.010,TK,.002)
    for i in range(6):tile_(m,.150,-.375+.150*i,H+.076,-D/2+.001,i%2,.010)
    if k==0:mar(m,W,D+.02,H,.034);b_(m,'oak',.03,.13,.03,0,H-.13,zf-.010,TK,.002);b_(m,'oak',W-.09,.022,.03,0,H-.208,zf-.010,TK,.002);[drw(m,w-.018,.128,s*(w/2+.006),H-.133,zf,.20 if o and s<0 else 0,TL,.34) for s in(-1,1)]
    else:
        a,b=.30,.19;zb=.03;_sb(m,'ceramic',a,b,zb,H,.22,(.80,.79,.74));b_(m,'oak',W-.09,.13,.016,0,H-.135,zf-.006,TL,.003)
        for x0,x1,z0,z1 in((-W/2,-a,-D/2,D/2+.01),(a,W/2,-D/2,D/2+.01),(-a,a,-D/2,zb-b),(-a,a,zb+b,D/2+.01)):b_(m,'ceramic',x1-x0,.034,z1-z0,(x0+x1)/2,H-.017,(z0+z1)/2,MA,0)
        z=-D/2+.065;cy(m,'brass',.020,.05,(0,H-.002,z),BZ,n=18);T(m,'brass',cr([(0,H+.03,z),(0,H+.17,z),(0,H+.235,z+.045),(0,H+.225,z+.12),(0,H+.180,z+.145)],6),.0115,10,BZ)
        for s in(-1,1):cy(m,'brass',.017,.040,(s*.11,H-.002,z),BZ,n=14);rod(m,'brass',(s*.11-.030,H+.046,z),(s*.11+.030,H+.046,z),.006,BZ,8);rod(m,'brass',(s*.11,H+.046,z-.030),(s*.11,H+.046,z+.030),.006,BZ,8)
    y0,h=.106,H-.222-.104
    for s in(-1,1):
        q=M();W_=w-.002;[b_(q,'oak',.050,h,.022,-s*u,h/2,0,TK,.004) for u in(.026,W_-.026)];[b_(q,'oak',W_-.09,.050,.020,-s*W_/2,y,0,TK,.004) for y in(.026,h-.026)]
        for i in range(12):e=M();b_(e,'oak',W_-.095,.042,.007,0,0,0,TL,.001);q.merge(e,(-s*W_/2,.055+(h-.11)*(i+.5)/12,-.002),0,1,.45)
        S(q,'brass',.012,(-s*(W_-.028),h*.62,.020),BZ,1,10);m.merge(q,(s*(W/2-.050),y0,zf),s*1.8 if o else 0)
    if o:
        if k==0:L(m,'black',[(0,0),(.06,.004),(.13,.04),(.17,.09),(.166,.09),(.126,.044),(.06,.010),(0,.006)],(-.18,y0-.002,-.02),(.06,.06,.065),34);[L(m,'enamel',[(0,0),(.10,0),(.105,.01),(.105,.12),(.100,.12),(.098,.008),(0,.008)],(.20,y0-.003,-.02),ENB,32)]
        else:T(m,'steel',[(0,H-.27,.03),(0,.46,.03),(0,.38,-.04),(0,.45,-.12),(0,.45,-D/2+.02)],.022,10,(.75,.75,.75));cy(m,'steel',.10,.24,(-.27,y0-.003,0),(.35,.45,.5),n=24)
    return m
def stv():   # a tiled stove: two gas rings set in stone, a wok on one and a clay pot on the other, an arched opening with firewood below from the old days
    m=M();W,D,H=1.10,.66,.82;C=(.86,.84,.78)
    b_(m,'ceramic',W,.05,D,0,H-.025,0,MA,.008);b_(m,'matte',W-.03,.03,D-.04,0,.015,-.01,(.30,.27,.25),0)
    for s in(-1,1):f_(m,'ceramic',.06,H-.08,D-.05,s*(W/2-.045),.03+(H-.08)/2,-.01,C)
    f_(m,'ceramic',.10,H-.08,D-.05,0,.03+(H-.08)/2,-.01,C);f_(m,'ceramic',W-.05,H-.08,.03,0,.03+(H-.08)/2,-D/2+.03,(.30,.26,.24));f_(m,'ceramic',W-.06,.30,D-.05,0,H-.20,-.01,C)
    for i in range(7):tile_(m,.146,-.438+.146*i,H-.155,D/2-.036,i%2,.008)
    for s in(-1,1):
        for i in range(7):rod(m,'oak',(s*.27-.15+.05*i,.065+.045*(i%2),-.22),(s*.27-.15+.05*i,.065+.045*(i%2),D/2-.09-.03*(i%3)),.022,(.34,.21,.12),8)
        ring(m,'black',.120,.010,(s*.26,H+.008,.02),FE,36,0,7);[rod(m,'black',(s*.26+.13*cos(a),H+.030,.02+.13*sin(a)),(s*.26+.055*cos(a),H+.030,.02+.055*sin(a)),.0065,FE,7) for a in np.linspace(0,2*pi,6)[:-1]];[rod(m,'black',(s*.26+.13*cos(a),H+.030,.02+.13*sin(a)),(s*.26+.13*cos(a),H,.02+.13*sin(a)),.006,FE,6) for a in np.linspace(0,2*pi,6)[:-1]]
        ring(m,'glow',.060,.0045,(s*.26,H+.016,.02),(.35,.60,1.),28,0,5);cy(m,'steel',.020,.026,(s*.26,H-.095,D/2-.022),(.75,.75,.76),n=16,rx=pi/2);b_(m,'black',.008,.034,.012,s*.26,H-.095,D/2+.008,FE,.002)
    L(m,'black',[(0,.032),(.05,.034),(.13,.070),(.185,.130),(.180,.131),(.126,.075),(.05,.040),(0,.038)],(-.26,H,.02),(.055,.055,.06),44);T(m,'oak',[(-.26,H+.125,.20),(-.26,H+.150,.28),(-.26,H+.165,.36)],.013,9,TL)
    for i,c in enumerate((LGR,YL,(.75,.16,.08),LGR,YL,LGR,(.75,.16,.08),LGR,YL)):a=i*2.4;S(m,'gloss',.017,(-.26+.016*i**.5*3*cos(a),H+.052+.004*i*.5,.02+.016*i**.5*3*sin(a)),c,.6,8)
    L(m,'matte',[(0,.036),(.085,.036),(.125,.07),(.130,.12),(.122,.150),(.116,.150),(.05,.160),(.022,.185),(.026,.20),(0,.205)],(.26,H,.02),(.60,.34,.18),36);T(m,'matte',cr([(.385,H+.10,.02),(.430,H+.115,.02),(.470,H+.120,.02)],4),.014,8,(.60,.34,.18));return m
def mor():   # a granite mortar with a pestle and a few chilies beside it
    m=M();G_=(.40,.40,.39);L(m,'stone',[(0,0),(.085,0),(.095,.012),(.082,.035),(.105,.070),(.115,.125),(.108,.132),(.092,.130),(.070,.070),(0,.052)],(0,0,0),G_,40);o=M();L(o,'stone',[(0,0),(.022,.004),(.028,.02),(.022,.09),(.016,.16),(.018,.175),(0,.18)],(0,0,0),(.44,.44,.43),20);m.merge(o,(.010,.062,0),0,1,0,-.52)
    for i in range(5):a=.5+i*.35;P=cr([(.15+.02*i,.009,.03*i-.05),(.18+.02*i,.010,.03*i-.045+.01*(i%2)),(.215+.02*i,.007,.03*i-.055)],5);T(m,'gloss',P,.0065,7,(.72,.06,.03));S(m,'leafm',.006,P[0],LGR,1,7)
    return m
# ---- food and little things
def kue():   # a tray of layered steamed rice cakes in pink, green and white, on a piece of banana leaf
    m=M();b_(m,'enamel',.40,.010,.28,0,.005,0,WH,.004);[b_(m,'enamel',.40 if q else .012,.022,.012 if q else .28,0 if q else s*.194,.014,s*.134 if q else 0,WH,.003) for s in(-1,1) for q in(0,1)];b_(m,'leafm',.35,.002,.23,0,.0115,0,(.13,.36,.09),0);[b_(m,'leafm',.35,.0025,.002,0,.0125,-.1+.025*i,(.20,.46,.14),0) for i in range(9)]
    for i in range(5):
        for j in range(3):
            x=-.136+.068*i;z=-.070+.070*j;k=(i+2*j)%3
            if k==0:[b_(m,'gloss',.050,.0052,.050,x,.0165+.0052*q,z,(PI,(.94,.90,.86))[q%2] if q<8 else (.76,.16,.20),.0008) for q in range(9)]
            elif k==1:b_(m,'gloss',.050,.022,.050,x,.025,z,(.93,.90,.84),.003);b_(m,'gloss',.050,.020,.050,x,.046,z,(.20,.52,.16),.003)
            else:cy(m,'gloss',.026,.016,(x,.0135,z),(.90,.66,.16),n=22);S(m,'paper',.021,(x,.030,z),(.95,.93,.88),.35,12)
    return m
def kop():   # breakfast: toast with a thick filling, two soft eggs in a saucer, coffee in a flowered cup
    m=M();plt(m,-.13,0,.02,.105);[(b_(m,'wool',.055,.012,.095,-.170+.040*i,.030+.013*i*.3,.02,(.62,.36,.15),.003),b_(m,'gloss',.050,.008,.090,-.170+.040*i,.040+.013*i*.3,.02,(.46,.48,.16),.002),b_(m,'wool',.055,.012,.095,-.170+.040*i,.050+.013*i*.3,.02,(.66,.40,.17),.003)) for i in range(3)]
    bwl(m,.06,0,-.07,.066,.034,CE);S(m,'gloss',.046,(.06,.022,-.07),(.95,.94,.90),.22,18);[S(m,'gloss',.017,(.046+.030*i,.030,-.072+.012*i),(.95,.52,.06),.45,14) for i in(0,1)]
    plt(m,.10,0,.07,.072,WH);L(m,'ceramic',[(0,.008),(.024,.008),(.036,.030),(.041,.068),(.038,.068),(.033,.030),(.020,.014),(0,.013)],(.10,0,.07),WH,30);cy(m,'gloss',.0365,.0015,(.10,.058,.07),(.13,.055,.025),n=26);T(m,'ceramic',cr([(.139,.060,.07),(.165,.056,.07),(.163,.032,.07),(.134,.028,.07)],5),.0045,7,WH)
    for i in range(7):a=2*pi*i/7;S(m,'gloss',.0055,(.10+.0385*cos(a),.045,.07+.0385*sin(a)),(CE,PI)[i%2],1,7)
    rod(m,'steel',(.055,.010,.10),(.135,.016,.135),.0028,(.8,.8,.8),6);S(m,'steel',.010,(.050,.011,.098),(.8,.8,.8),.35,10);return m
def fru():   # a rattan tray of fruit: purple mangosteens, hairy red rambutans and a spiky durian
    m=M();r=np.random.default_rng(3);L(m,'rattan',[(0,0),(.19,0),(.235,.045),(.228,.048),(.185,.008),(0,.008)],(0,0,0),RT,44);ring(m,'rattan',.232,.007,(0,.047,0),RTD,44,0,6)
    S(m,'matte',.088,(-.085,.088,-.045),(.36,.34,.10),.92,20)   # durian
    for i in range(150):
        y=1-2*(i+.5)/150;q=sqrt(1-y*y);a=i*2.399963;n=np.array((q*cos(a),y*.92,q*sin(a)));p=np.array((-.085,.088,-.045))+n*.084;u=np.cross(n,(.3,1,.2));u/=np.linalg.norm(u);v=np.cross(n,u);V=[p+(u*cos(t)+v*sin(t))*.0095 for t in(0,pi/2,pi,3*pi/2)]+[p+n*.019];V=np.array(V);F=np.array([(k,(k+1)%4,4) for k in range(4)])
        if np.cross(V[1]-V[0],V[4]-V[0])@n<0:F=F[:,::-1]
        m.add('matte',V,F,V[:,:2],np.array([(.33,.33,.09)]*4+[(.52,.46,.18)]))
    T(m,'oak',[(-.085,.165,-.045),(-.083,.190,-.043),(-.075,.210,-.040)],.009,8,(.36,.28,.14))
    for i,(x,z) in enumerate(((.075,-.10),(.135,-.05),(.085,-.03),(.11,-.075))):y=.038+(.050 if i==3 else 0);S(m,'gloss',.032,(x,y,z),(.17,.045,.085),.92,18);[S(m,'leafm',.011,(x+.012*cos(a),y+.030,z+.012*sin(a)),LGR,.4,8) for a in(0,1.57,3.14,4.71)];cy(m,'oak',.0035,.014,(x,y+.030,z),(.30,.24,.12),n=7)
    for i in range(8):
        a=i*.9;x,z=.045+.075*cos(a)*(.5+.5*(i%2)),.100+.055*sin(a);y=.032+(.030 if i>5 else 0);S(m,'gloss',.022,(x,y,z),(.74,.10,.06),1.1,12)
        for j in range(26):e=r.normal(size=3);e/=np.linalg.norm(e);rod(m,'gloss',tuple(np.array((x,y,z))+e*.021),tuple(np.array((x,y,z))+e*.031+(0,-.002,0)),.0011,(.80,.26,.08) if j%2 else (.55,.55,.14),4)
    return m
def ndl():   # a bowl of noodles in coconut broth with prawns and an egg, chopsticks and a spoon
    m=M();bwl(m,0,0,0,.105,.080,WH);cy(m,'gloss',.092,.003,(0,.064,0),(.80,.38,.10),n=36);r=np.random.default_rng(2)
    for i in range(16):a=r.random()*6.28;R=.055*r.random();P=[(R*cos(a+t)+.030*cos(t*2+i),.068+.004*sin(t*3+i),R*sin(a+t)+.030*sin(t*2+i)) for t in np.linspace(0,2.6,9)];T(m,'gloss',P,.0026,5,(.94,.86,.66))
    for i in range(3):a=.4+i*.9;c=(.050*cos(a),.074,.050*sin(a));T(m,'gloss',cr([(c[0]+.018*cos(t),c[1]+.004,c[2]+.018*sin(t)) for t in(0,1.2,2.4,3.5)],5),.0070,8,(.92,.42,.20))
    for s in(0,1):S(m,'gloss',.021,(-.045+.030*s,.072,-.035+.018*s),(.95,.94,.90),.5,14);S(m,'gloss',.011,(-.045+.030*s,.081,-.035+.018*s),(.95,.62,.12),.45,10)
    for i in range(14):a=r.random()*6.28;R=.07*r.random();b_(m,'leafm',.010,.002,.004,R*cos(a),.078,R*sin(a),LGR,0)
    for s in(0,1):rod(m,'oak',(.135+.012*s,.006,-.12),(.130+.012*s,.006,.12),.0035,BK,6)
    return m
def tif():   # an enamel lunch carrier: four round boxes stacked in a frame, painted with flowers
    m=M();R_=.080;h=.066;C=(1,1,1);r=np.random.default_rng(1)
    for i in range(4):
        y=.012+i*h;L(m,'enamel',[(0,0),(R_-.008,0),(R_,.008),(R_,h-.010),(R_+.004,h-.006),(R_+.003,h-.001),(0,h-.001)],(0,y,0),C,44);ring(m,'enamel',R_+.003,.0025,(0,y+h-.004,0),(.95,.93,.88),44,0,5)
        for k in range(6):
            a=2*pi*(k+.5*(i%2))/6+.25;c=np.array((R_*cos(a),y+h*.48,R_*sin(a)));d=np.array((cos(a),0,sin(a)));u=np.array((-sin(a),0,cos(a)));[S(m,'gloss',.0062,tuple(c+u*.010*cos(t)+np.array((0,.010*sin(t),0))),(PI,YL,(.95,.92,.88))[k%3],1,6) for t in np.linspace(0,2*pi,6)[:-1]];S(m,'gloss',.0055,tuple(c+d*.002),YL if k%3!=1 else PI,1,6);[S(m,'gloss',.005,tuple(c+u*s*.021-np.array((0,.008,0))),LGR,.7,6) for s in(-1,1)]
    y=.012+4*h;L(m,'enamel',[(R_+.004,0),(R_,.012),(.045,.026),(.012,.030),(0,.031)],(0,y,0),C,44)
    for s in(-1,1):b_(m,'brass',.004,4*h+.06,.018,s*(R_+.009),.030+(4*h+.03)/2,0,BZ,.001)
    b_(m,'brass',2*R_+.022,.004,.018,0,.004,0,BZ,.001);T(m,'brass',cr([(-R_-.009,y+.050,0),(-.055,y+.095,0),(0,y+.105,0),(.055,y+.095,0),(R_+.009,y+.050,0)],6),.005,8,BZ);rod(m,'oak',(-.035,y+.105,0),(.035,y+.105,0),.010,TL,10);return m
def sli():   # a pair of slippers covered in tiny glass beads
    m=M();r=np.random.default_rng(7)
    for s in(-1,1):
        o=M();k=18;P=[];f=lambda t:.036+.010*sin(pi*t)**1.0-.012*(t<.5)*sin(2*pi*t)
        for i in range(12):t=(i+.5)/12;b_(o,'leather',2*f(t)*(1 if .06<t<.94 else .72),.012,.245/12+.0005,0,.010+.016*(1-t)**2,-.1225+.245*t,(.62,.44,.26),.001)
        b_(o,'leather',.050,.022,.045,0,.011,-.092,BK,.004)
        for i in range(9):   # the beaded vamp, arched over the toes
            t=.52+.42*i/8;w=f(t)*(.98 if t<.9 else .80);z=-.1225+.245*t;hh=.050-.020*(i/8)**2
            for j in range(13):a=pi*j/12;c=(CE,PI,YL,WH,PI,CE)[(abs(j-6)+i)%6];S(o,'gloss',.0062,(w*cos(a)*1.02,.014+hh*sin(a),z),c,1,6)
        for i in range(9):
            t=.52+.42*i/8;w=f(t)*(.98 if t<.9 else .80);z=-.1225+.245*t;hh=.050-.020*(i/8)**2
            [b_(o,'velvet',.014,.004,.028,w*cos(a)*.96,.012+hh*.94*sin(a),z,NV,0) for a in np.linspace(.1,pi-.1,9)]
        m.merge(o,(s*.055,0,.012*s),s*.10)
    return m
def bat():   # a cloth on a wooden frame, half painted with wax and dye: flowers and a butterfly; brushes and dye pots below
    m=M();W,H=.96,.72;y0=.72
    for s in(-1,1):rod(m,'oak',(s*.50,0,.22),(s*.46,1.50,-.08),.017,TL,9);rod(m,'oak',(s*.46,0,-.34),(s*.46,1.44,-.08),.015,TL,9)
    rod(m,'oak',(-.49,.30,.16),(.49,.30,.16),.013,TL,8);b_(m,'oak',1.02,.018,.20,0,.315,.085,TK,.003);o=M()
    for s in(-1,1):b_(o,'oak',W+.07,.035,.025,0,s*(H/2+.015),0,TK,.004);b_(o,'oak',.035,H,.025,s*(W/2+.017),0,0,TK,.004)
    f_(o,'cotton',W,H,.004,0,0,0,(.90,.87,.78));cs=((.10,.30,.36),PI,YL,(.52,.14,.12),(.16,.38,.20));g=np.random.default_rng(9)
    for k,(x,y,R_) in enumerate(((-.28,.14,.11),(-.06,-.10,.13),(-.34,-.18,.085),(.02,.20,.075))):
        for i in range(8):a=2*pi*i/8;L_d(o,x+R_*.62*cos(a),y+R_*.62*sin(a),.0032,R_*.27,cs[(k+1)%4])
        L_d(o,x,y,.0042,R_*.34,cs[(k+2)%4]);L_d(o,x,y,.0050,R_*.16,YL)
        for s in(-1,1):[L_d(o,x+s*R_*(1.05+.18*i),y-R_*(.45+.12*i),.0028,R_*(.17-.03*i),cs[4]) for i in range(3)]
    for x,y,R_ in((.28,.13,.10),(.30,-.16,.12)):   # still only drawn in wax
        for i in range(8):a=2*pi*i/8;[S(o,'paper',.0035,(x+R_*.62*cos(a)+R_*.27*cos(b),y+R_*.62*sin(a)+R_*.27*sin(b),.003),(.62,.40,.14),.8,5) for b in np.linspace(a-1.5,a+1.5,7)]
        [S(o,'paper',.0035,(x+R_*.30*cos(b),y+R_*.30*sin(b),.003),(.62,.40,.14),.8,5) for b in np.linspace(0,2*pi,11)]
    m.merge(o,(0,1.06,.055),0,1,-.19)
    for i,c in enumerate((cs[0],PI,YL,cs[4],cs[3])):L(m,'ceramic',[(0,0),(.030,0),(.038,.045),(.035,.045),(.030,.038),(0,.036)],(-.34+.11*i,.324,.085),WH,20);cy(m,'gloss',.032,.002,(-.34+.11*i,.3605,.085),c,n=18)
    for i in range(3):rod(m,'oak',(.24+.03*i,.332,.03),(.28+.03*i,.332,.15),.004,TL,6)
    return m
def L_d(m,x,y,z,r,C,n=14):V=np.array([(x+r*cos(2*pi*i/n),y+r*sin(2*pi*i/n),z) for i in range(n)]);m.add('cotton',V,np.array([(0,i,i+1) for i in range(1,n-1)]),V[:,:2]*4,np.tile(C,(n,1)))
def til():   # a framed panel of six flowered tiles. origin: wall, middle
    m=M();s=.150
    for s_ in(-1,1):b_(m,'oak',.030,2*s+.06,.022,s_*(1.5*s+.015),0,.011,TK,.004);b_(m,'oak',3*s,.030,.022,0,s_*(s+.015),.011,TK,.004)
    [tile_(m,s,-s+s*i,-s/2+s*j,.002,(i+j)%2,.010) for i in range(3) for j in range(2)];return m
def bld():   # a rolled bamboo blind, half let down, with two cords. origin: wall, middle
    m=M();W,H=1.30,1.20;b_(m,'oak',W+.06,.035,.05,0,H/2,.025,TK,.004);n=52
    for i in range(n):rod(m,'rattan',(-W/2,H/2-.03-i*.0195,.030),(W/2,H/2-.03-i*.0195,.030),.0082,(tuple(np.array(RT)*(.82+.25*((i*7)%5)/5))),5)
    rod(m,'rattan',(-W/2,H/2-.03-n*.0195-.03,.050),(W/2,H/2-.03-n*.0195-.03,.050),.045,RT,18)
    for s in(-1,1):rod(m,'cord',(s*.40,H/2-.02,.041),(s*.40,H/2-.03-n*.0195,.041),.0035,(.86,.80,.66),5)
    return m
def mat():   # a woven mat of leaf strips in cream, green and pink checks; lies flat
    m=M();W,D=2.00,1.40;n,k=40,28
    for i in range(n):
        for j in range(k):
            x=-W/2+W*(i+.5)/n;z=-D/2+D*(j+.5)/k;e=min(i,n-1-i,j,k-1-j);a=(i//2+j//2)%2;c=(.28,.46,.24) if e in(1,2) else (.74,.36,.38) if e in(4,) else (.80,.68,.42) if a else (.70,.57,.32)
            b_(m,'rattan',W/n+.0004,.005+.0015*((i+j)%2),D/k+.0004,x,.003,z,c,0)
    return m
# ---- games
def con():   # a long wooden board in the shape of a boat with two rows of seven hollows and a big one at each end, cowrie shells in them
    m=M();H=.075;r=np.random.default_rng(5);W=.74;n=36
    f=lambda u:.088*(1-abs(u)**3.2)**.5+.008;X=np.linspace(-.985,.985,n+1);Y=lambda u:H+.040*max(0,(abs(u)-.90)/.1)**1.5
    for a,b in zip(X,X[1:]):u=(a+b)/2;b_(m,'oak',W/2*(b-a)+.0008,Y(u)-.018,2*f(u),W/2*u,.018+(Y(u)-.018)/2,0,TK,.001)
    for s in(-1,1):b_(m,'oak',.10,.022,.11,s*.19,.011,0,TD,.006);S(m,'oak',.022,(s*(W/2-.004),H+.050,0),TL,1.3,12)
    def hole(x,z,q,k):
        y=H+.0012;L(m,'oak',[(q,0),(q*.72,.0006),(0,.0010)],(x,y,z),TD,24);ring(m,'oak',q,.0034,(x,y,z),TL,26,0,5)
        for i in range(k):a=i*2.4;R_=q*.62*sqrt((i+.5)/k);S(m,'gloss',.0066,(x+R_*cos(a),y+.005,z+R_*sin(a)),(.93,.88,.78),.72,8,1.35)
    for i in range(7):[hole(-.216+.072*i,s*.040,.029,6) for s in(-1,1)]
    for s in(-1,1):hole(s*.292,0,.036,9)
    return m
def fiv():   # five small cloth triangles filled with seeds
    m=M()
    for i,c in enumerate((PI,CE,YL,(.52,.14,.12),NV)):
        a=i*1.257;o=M();s=.026;V=np.array([(s,0,0),(-s*.5,0,s*.87),(-s*.5,0,-s*.87),(0,s*1.35,0)])
        for f in((0,1,3),(1,2,3),(2,0,3),(0,2,1)):
            P=V[list(f)];nn=np.cross(P[1]-P[0],P[2]-P[0]);ce=V.mean(0);P=P if nn@(P.mean(0)-ce)>0 else P[::-1];nn=np.cross(P[1]-P[0],P[2]-P[0]);nn/=np.linalg.norm(nn);K_=5;g=[]
            for u in range(K_+1):
                for v in range(K_+1-u):w_=K_-u-v;q=(P[0]*w_+P[1]*u+P[2]*v)/K_;g.append(q+nn*(0 if f==(0,2,1) else .0065)*min(1,27*u*v*w_/K_**3+.35*min(1,(u>0)+(v>0)+(w_>0)-1)))
            ix=lambda u,v:sum(K_+1-t for t in range(u))+v;F=[]
            for u in range(K_):
                for v in range(K_-u):F.append((ix(u,v),ix(u+1,v),ix(u,v+1)));v<K_-u-1 and F.append((ix(u+1,v),ix(u+1,v+1),ix(u,v+1)))
            o.add('cotton',np.array(g),np.array(F),np.array(g)[:,[0,2]]*8,np.tile(c,(len(g),1)))
        S(o,'cotton',.003,(0,s*1.50,0),WH,1,6);m.merge(o,(.065*cos(a),.003,.065*sin(a)),a*1.7)
    return m
def cap():   # a shuttle for kicking: four long feathers standing in a stack of rubber rounds
    m=M();[cy(m,'rubber',.020,.0034,(0,.0004+.0042*i,0),((.60,.10,.08),(.10,.10,.10))[i%2],n=24) for i in range(4)];cy(m,'plast',.006,.040,(0,.016,0),(.90,.86,.74),n=10)
    for i,c in enumerate((PI,CE,YL,(.30,.24,.62))):
        a=pi/2*i+.4;d=np.array((cos(a),0,sin(a)));u=np.array((-sin(a),0,cos(a)));P=cr([tuple(np.array((0,.045,0))+d*.004),tuple(np.array((0,.10,0))+d*.016),tuple(np.array((0,.16,0))+d*.045)],6);T(m,'paper',P,.0011,4,(.92,.88,.78));V=[];n=len(P)
        for j,p in enumerate(P):t=j/(n-1);w=.016*sin(pi*min(1,t*.86+.12))**.6;V+=[np.array(p)-u*w,np.array(p)+u*w]
        V=np.array(V);F=np.array([f for j in range(n-1) for f in((2*j,2*j+1,2*j+2),(2*j+1,2*j+3,2*j+2))]);C=np.tile(c,(len(V),1));m.add('petal',V,F,V[:,:2],C);m.add('petal',V,F[:,::-1],V[:,:2],C)
    return m
def top():   # three turned spinning tops and a cord
    m=M()
    for x,z,k,c in((-.06,0,1.,TL),(.05,.03,.85,(.52,.14,.12)),(.0,-.075,.7,CE)):L(m,'gloss',[(0,0),(.004*k,.004),(.010*k,.018*k),(.048*k,.034*k),(.054*k,.044*k),(.048*k,.054*k),(.016*k,.062*k),(.010*k,.080*k),(0,.082*k)],(x,0,z),c,30);ring(m,'gloss',.050*k,.0022*k,(x,.0510*k,z),WH,30,0,5);ring(m,'gloss',.034*k,.0018*k,(x,.0575*k,z),YL,26,0,5)
    T(m,'cord',[(.11+.022*cos(t)*(1+.05*t),.004+.0012*t,-.02+.022*sin(t)*(1+.05*t)) for t in np.linspace(0,13,60)],.0028,5,(.88,.82,.66));return m
def kte():   # a small square kite with a tail and a reel. origin: wall, middle
    m=M();R_=.27;V=np.array([(0,R_,.012),(-R_*.9,0,.006),(0,-R_,.012),(R_*.9,0,.006)]);N=None
    for f,c in(((0,1,2),(.16,.42,.52)),((0,2,3),(.92,.86,.72))):P=V[list(f)];m.add('paper',P,np.array([(0,1,2)]),P[:,:2],np.tile(c,(3,1)));m.add('paper',P,np.array([(0,2,1)]),P[:,:2],np.tile(c,(3,1)))
    q=R_*.42;P=np.array([(0,q,.0145),(-q*.9,0,.013),(0,-q,.0145),(q*.9,0,.013)]);[m.add('paper',P[list(f)],np.array([(0,1,2)]),P[list(f)][:,:2],np.tile(PI,(3,1))) for f in((0,1,2),(0,2,3))]
    rod(m,'rattan',(0,R_,.016),(0,-R_,.016),.003,RT,6);T(m,'rattan',cr([(-R_*.9,0,.008),(0,R_*.35,.018),(R_*.9,0,.008)],8),.0028,6,RT)
    for i in range(9):x=.035*sin(i*.9);b_(m,'paper',.030,.040,.002,x,-R_-.025-.038*i,.010,(PI,YL,CE)[i%3],.0005)
    return m
# ---- plants
def orc(k=0):   # an orchid: a spray of purple flowers in a pot; k=1 three hanging in wooden baskets
    m=M();r=np.random.default_rng(3+k)
    def one(x,y,z,g):
        for i in range(7):a=2*pi*i/7+r.random()*.4;blade(m,(x,y,z),a,.9+.25*r.random(),.27*g,.034*g,LGR if i%2 else (.18,.40,.13),7,.75)
        for s in range(3):
            a=2.1*s+r.random();P=cr([(x,y,z),(x+.05*g*cos(a),y+.24*g,z+.05*g*sin(a)),(x+.15*g*cos(a),y+.42*g,z+.15*g*sin(a)),(x+.29*g*cos(a),y+.45*g,z+.29*g*sin(a))],6);T(m,'leafm',P,.0035*g,5,(.20,.34,.12))
            for j in range(7):
                p=np.array(P[-1-j*2 if 2*j+1<len(P) else 0]);c=((.56,.10,.42),(.70,.28,.62),(.82,.60,.78))[s%3];d=np.array((cos(a+1.3*(-1)**j),.25,sin(a+1.3*(-1)**j)));d/=np.linalg.norm(d);u=np.cross(d,(0,1,0));u/=np.linalg.norm(u);v=np.cross(u,d);p=p+d*.014*g
                for q in range(5):t=2*pi*q/5+pi/2;lv(m,[p],[u*cos(t)+v*sin(t)+d*.15],[d],.026*g,.019*g,[c],'petal',.06)
                S(m,'petal',.0065*g,tuple(p+d*.005),(.90,.70,.20),1,6)
    if k==0:L(m,'ceramic',[(0,0),(.06,0),(.085,.07),(.088,.12),(.092,.130),(.082,.130),(.078,.110),(0,.108)],(0,0,0),CE,32);ring(m,'ceramic',.0865,.003,(0,.095,0),YL,32,0,5);one(0,.110,0,1.);return m
    for x,y,z in((-.30,1.15,0),(.02,.90,.03),(.32,1.28,-.02)):
        for j in range(4):[rod(m,'oak',(x-.085+.17*(i if j%2 else .5) if j%2 else x-.095,y+.022*j,z-.095 if j%2 else z-.075+.15*i),(x-.085+.17*i if j%2 else x+.095,y+.022*j,z+.095 if j%2 else z-.075+.15*i),.008,TL,6) for i in(0,1)]
        S(m,'matte',.060,(x,y+.045,z),(.22,.15,.09),.6,12);one(x,y+.07,z,.85);[rod(m,'steel',(x+sx*.085,y+.08,z+sz*.085),(x,1.74,z),.0018,(.5,.5,.5),4) for sx in(-1,1) for sz in(-1,1)]
        for j in range(5):a=j*1.3;T(m,'leafm',cr([(x+.05*cos(a),y+.02,z+.05*sin(a)),(x+.07*cos(a),y-.10,z+.07*sin(a)),(x+.05*cos(a+.5),y-.20-.03*j,z+.05*sin(a+.5))],5),.0026,4,(.66,.70,.58))
    rod(m,'rattan',(-.46,1.75,0),(.46,1.75,0),.020,RT,10)
    for s in(-1,1):rod(m,'rattan',(s*.44,0,.26),(s*.42,1.78,0),.017,RT,9);rod(m,'rattan',(s*.44,0,-.26),(s*.42,1.78,0),.017,RT,9);rod(m,'rattan',(s*.436,.35,-.21),(s*.436,.35,.21),.011,RT,7)
    return m
def pan():   # a glazed green pot of pandan: long folded leaves in a spiral
    m=M();L(m,'ceramic',[(0,0),(.11,0),(.15,.09),(.16,.20),(.170,.215),(.155,.220),(.145,.20),(0,.19)],(0,0,0),CE,36)
    for i in range(34):a=i*2.3;blade(m,(.02*cos(a),.20+.004*i,.02*sin(a)),a,.55+.022*i,.50-.006*i,.032,((.13,.36,.09),(.18,.44,.12),(.10,.30,.08))[i%3],8,.62)
    return m
def fan():   # a fan palm in a blue pot: round pleated leaves with cut tips
    m=M();r=np.random.default_rng(6);L(m,'ceramic',[(0,0),(.14,0),(.19,.12),(.205,.27),(.22,.29),(.20,.30),(.185,.27),(0,.26)],(0,0,0),(.10,.24,.42),40)
    for i in range(13):
        a=i*2.4;e=1.30-.055*i;l=.95-.035*i;q=np.array((cos(a)*cos(e),sin(e),sin(a)*cos(e)));p0=np.array((.05*cos(a),.27,.05*sin(a)));p=p0+q*l;T(m,'leafm',[tuple(p0),tuple(p0+q*l*.5+(0,.02,0)),tuple(p)],.0065,5,(.22,.40,.14));h=np.array((cos(a),0,sin(a)));n=np.array((cos(a)*.25,1,sin(a)*.25));n/=np.linalg.norm(n);f=h-n*(h@n);f/=np.linalg.norm(f);s=np.cross(n,f);K_=17;R_=.30+.06*r.random()
        V=[p];C=[(.10,.28,.07)]
        for j in range(2*K_+1):t=-2.5+5.0*j/(2*K_);rr=R_*(1 if j%2 else .80);V.append(p+(f*cos(t)+s*sin(t))*rr+n*(.012 if j%2 else -.006)-np.array((0,1,0))*rr*.22);C.append((.16,.40,.10) if j%2 else (.12,.32,.08))
        V=np.array(V);F=np.array([(0,j,j+1) for j in range(1,2*K_+1)]);nn=np.cross(V[F[:,1]]-V[0],V[F[:,2]]-V[0]).sum(0);F=F if nn[1]>0 else F[:,::-1];NN=np.tile((h*.2+(0,1,0))/np.linalg.norm(h*.2+(0,1,0)),(len(V),1));C=np.array(C);m.add('leafm',V,F,V[:,[0,2]]*3,C,NN);m.add('leafm',V,F[:,::-1],V[:,[0,2]]*3,C*.8,NN)
    return m
def frg():   # a frangipani: thick bare arms, leaves only at their ends, white flowers with yellow hearts
    m=M();r=np.random.default_rng(8);C=(.44,.40,.35);E=[];T(m,'oak',[(0,0,0),(.03,.35,.01),(.01,.72,0)],.065,12,C)
    for i in range(5):
        a=2*pi*i/5+.3;p=np.array((.28*cos(a),1.12+.10*(i%2),.28*sin(a)));T(m,'oak',cr([(.01,.66,0),(.16*cos(a),.86,.16*sin(a)),tuple(p)],6),.040,9,C)
        for s in(-1,1):b=a+s*.55;q=p+np.array((.30*cos(b),.42+.12*r.random(),.30*sin(b)));T(m,'oak',cr([tuple(p),tuple((p+q)/2+(0,-.03,0)),tuple(q)],5),.028,8,C);E.append(q)
    for e in E:
        k=11;a=2*pi*np.arange(k)/k+r.random();lv(m,[e]*k,[(cos(t),.28+.35*(i%2),sin(t)) for i,t in enumerate(a)],[(0,1,0)]*k,.30,.095,[GL[i] for i in r.integers(0,4,k)],'leafm',.08)
        for j in range(7):
            b=j*2.4;c=e+np.array((.075*cos(b)*sqrt(j/6+.1),.12+.02*(j%3),.075*sin(b)*sqrt(j/6+.1)));[lv(m,[c],[(cos(t),.35,sin(t))],[(0,1,0)],.050,.034,[(.95,.94,.88)],'petal',.05) for t in np.linspace(0,2*pi,6)[:-1]];S(m,'petal',.010,tuple(c+(0,.010,0)),(.94,.72,.16),.6,7)
    return m
def jar():   # a wide glazed jar with water, lily pads, two pink flowers and orange fish
    m=M();R_=.30;L(m,'ceramic',[(0,0),(.18,0),(.27,.10),(.315,.26),(.305,.38),(.330,.400),(.322,.415),(.290,.405),(.285,.36),(0,.34)],(0,0,0),(.20,.13,.08),48)
    for i in range(16):a=2*pi*i/16;S(m,'ceramic',.022,(.309*cos(a),.25,.309*sin(a)),(.62,.44,.18),.7,8)
    cy(m,'water',.286,.004,(0,.362,0),(.30,.48,.44),n=40)
    for x,z,q,t in((-.13,.05,.085,0),(.10,-.12,.095,1),(.06,.14,.070,2.5),(-.06,-.17,.060,4)):
        V=[(x,.3705,z)]+[(x+q*cos(t+.25+5.78*j/20),.3705+.002*(j%2),z+q*sin(t+.25+5.78*j/20)) for j in range(21)];V=np.array(V);F=np.array([(0,j+1,j) for j in range(1,21)]);m.add('leafm',V,F,V[:,[0,2]]*4,np.tile((.16,.40,.13),(len(V),1)))
    for x,z in((.0,-.02),(-.15,-.08)):
        for l,n,h in((.055,8,.25),(.045,7,.8),(.030,5,1.6)):a=2*pi*np.arange(n)/n;lv(m,[(x,.376,z)]*n,[(cos(t),h,sin(t)) for t in a],[(0,1,0)]*n,l,.020,[(.90,.46,.58)]*n,'petal',.06)
        S(m,'petal',.009,(x,.392,z),(.94,.74,.20),.8,8)
    for x,z,a in((.13,.03,.5),(-.03,.10,2.4)):o=M();S(o,'gloss',.010,(0,0,0),(.92,.36,.06),.7,10,2.2);V=np.array([(-.020,0,0),(-.042,0,.012),(-.036,0,0),(-.042,0,-.012)]);o.add('gloss',V,np.array([(0,2,1),(0,3,2)]),V[:,[0,2]],np.tile((.95,.48,.10),(4,1)));m.merge(o,(x,.3655,z),a)
    return m
# ---- lamps
def pen():   # an opal globe in a brass collar on a rod, with a ruffled glass plate above it
    m=M();cy(m,'brass',.045,.022,(0,-.022,0),BZ,n=26);rod(m,'brass',(0,-.02,0),(0,-.26,0),.006,BZ,10);L(m,'ceramic',[(.022,0),(.075,-.008),(.125,-.030),(.122,-.033),(.072,-.013),(.022,-.006)][::-1],(0,-.235,0),(.95,.93,.88),40);L(m,'brass',[(0,-.045),(.052,-.045),(.056,-.030),(.040,-.008),(.020,0),(0,0)],(0,-.250,0),BZ,30);S(m,'glow',.110,(0,-.375,0),LG,.96,28);S(m,'brass',.011,(0,-.488,0),BZ,1,9);return m
def cei():   # a flush lamp: a square of milk glass in a teak fret frame
    m=M();W=.34;f_(m,'oak',W,.014,W,0,-.007,0,TK);[b_(m,'oak',W if q else .020,.075,.020 if q else W-.04,0 if q else s*(W/2-.010),-.050,s*(W/2-.010) if q else 0,TK,.003) for s in(-1,1) for q in(0,1)];b_(m,'glow',W-.045,.055,W-.045,0,-.045,0,LG,.006);[b_(m,'oak',W-.03 if q else .010,.010,.010 if q else W-.03,0 if q else s*.070,-.080,s*.070 if q else 0,TK,.001) for s in(-1,1) for q in(0,1)];return m
def sco():   # a wall lamp: a brass leaf plate, one arm with an opal shade. origin: wall, middle
    m=M();L_=M();S(L_,'brass',.045,(0,0,0),BZ,.25,18,1.0);m.merge(L_,(0,0,.006),0,1,pi/2);T(m,'brass',cr([(0,-.02,.012),(0,-.055,.055),(0,-.02,.105),(0,.025,.110)],6),.0065,8,BZ);gsh(m,0,.030,.110,1.05,1);S(m,'glow',.026,(0,.088,.110),LG,1.2,12);return m
def owl():   # a wall lantern for the covered walkway: a square black lantern under a small tiled-shaped cap. origin: wall, middle
    m=M();C=(1,1,1);b_(m,'gloss',.060,.22,.012,0,.02,.006,C,.004);T(m,'gloss',cr([(0,.08,.012),(0,.135,.05),(0,.145,.115),(0,.120,.135)],6),.008,8,C);z=.135
    for sx in(-1,1):[b_(m,'gloss',.010,.19,.010,sx*.060,-.005,z+sz*.060,C,.001) for sz in(-1,1)]
    for y in(-.100,.090):b_(m,'gloss',.145,.010,.145,0,y,z,C,.002)
    [b_(m,'gloss',.175-.040*i,.010,.175-.040*i,0,.098+.010*i,z,C,.002) for i in range(4)]
    for s in(-1,1):f_(m,'clear',.110,.18,.002,0,-.005,z+s*.060,(.95,.95,.90));f_(m,'clear',.002,.18,.110,s*.060,-.005,z,(.95,.95,.90));b_(m,'gloss',.006,.18,.006,0,-.005,z+s*.061,C,0);b_(m,'gloss',.006,.18,.006,s*.061,-.005,z,C,0)
    S(m,'glow',.028,(0,-.02,z),LG,1.35,14);return m
def flo():   # a floor lamp: a rattan post on a round foot, a wide cone of woven cane
    m=M();L(m,'oak',[(0,0),(.15,0),(.155,.012),(.13,.028),(.03,.040),(0,.042)],(0,0,0),TK,40);[rod(m,'rattan',(.016*cos(a),.03,.016*sin(a)),(.016*cos(a),1.40,.016*sin(a)),.011,RT,8) for a in(0,2.09,4.19)];[ring(m,'rattan',.030,.0055,(0,y,0),RTD,20,0,6) for y in(.06,.10,.50,.54,.96,1.00,1.36)];S(m,'glow',.040,(0,1.50,0),LG,1.1,14);L(m,'shade',[(.236,0),(.240,0),(.10,.27),(.096,.27)],(0,1.36,0),(.94,.84,.60),44)
    for y,q in((1.362,.240),(1.45,.196),(1.54,.149),(1.63,.102)):ring(m,'rattan',q,.005,(0,y,0),RTD,44,0,5)
    [rod(m,'rattan',(.241*cos(a),1.362,.241*sin(a)),(.102*cos(a),1.63,.102*sin(a)),.0030,RTD,5) for a in np.linspace(0,2*pi,25)[:-1]];return m
def lmp():   # a table lamp on a flowered jar
    m=M();L(m,'ceramic',[(0,0),(.055,0),(.060,.012),(.090,.070),(.092,.125),(.060,.185),(.032,.205),(.036,.220),(0,.222)],(0,0,0),PI,40);r=np.random.default_rng(4)
    for k in range(5):a=2*pi*k/5;c=np.array((.090*cos(a),.100,.090*sin(a)));u=np.array((-sin(a),0,cos(a)));[S(m,'gloss',.011,tuple(c+u*.019*cos(t)+np.array((0,.019*sin(t),0))),(.95,.92,.86),.9,7) for t in np.linspace(0,2*pi,7)[:-1]];S(m,'gloss',.010,tuple(c),YL,1,7);[S(m,'gloss',.009,tuple(c+u*s*.040-np.array((0,.022,0))),LGR,.7,6) for s in(-1,1)]
    cy(m,'brass',.007,.08,(0,.215,0),BZ,n=10);S(m,'glow',.034,(0,.330,0),LG,1.1,14);L(m,'shade',[(.156,0),(.160,0),(.105,.19),(.101,.19)],(0,.270,0),(.95,.91,.80),44);ring(m,'cotton',.160,.004,(0,.272,0),CE,44,0,5);ring(m,'cotton',.105,.004,(0,.459,0),CE,40,0,5);return m
S_='Singapore shophouse';_h='singapore shophouse straits tropical 1920s';_1=['#ffffff'];_w=['#ffffff','#e9c79a','#a8a29a'];_c=['#4f8d83','#d9a8a0','#efe6cf','#c9a24a','#39506e'];_e=['#e9efe6','#7fb5ad','#e3a7a2','#f0d98a','#6f8fb5'];_g=['#2c2c2c','#2f6b62','#7a3a2c'];_q=['#e6efe9','#c9ded8','#f0d9d2','#f3e6bd']
add12(S_,'Seating',[('ng_cha','Coffee-room chair with a hoop back','dining bentwood dark '+_h,cha,_w),('ng_arm','Rattan easy chair with cushions','armchair veranda reading '+_h,arm,_c),('ng_set','Rattan settee for two','sofa couch veranda '+_h,lambda:arm(1.34,2),_c),('ng_stl','Drum stool with a marble seat','blackwood round '+_h,stl,_w),('ng_bnc','Hall bench with three marble rounds','blackwood carved long '+_h,bnc,_w)])
add12(S_,'Tables',[('ng_tab','Long teak dining table','six legs family '+_h,tab,_w),('ng_rnd','Round marble coffee-room table','dark wood foot dining '+_h,rnd,_w),('ng_low','Low rattan table with a glass top','coffee table round '+_h,low,_1),('ng_dsk','Teak desk with a letter rack','drawers study '+_h,dsk,_w),('ng_nst','Bedside cupboard with a slatted door','nightstand drawer '+_h,nst,_w)])
add12(S_,'Beds',[('ng_bed','Four-post bed with a white net','double teak canopy '+_h,bed,_q),('ng_sgl','Single four-post bed with a white net','teak canopy '+_h,lambda:bed(1.02,2.0),_q)])
add12(S_,'Storage',[('ng_war','Teak wardrobe with a mirror and cane','closet clothes drawer '+_h,war,_w),('ng_dre','Teak chest of drawers with a tilting mirror','dresser bedroom '+_h,dre,_w),('ng_cup','Glass cabinet for the good cups','china display blackwood '+_h,cup,_w)])
add12(S_,'Kitchen',[('ng_sid','Food cupboard with mesh doors','pantry tiles teak '+_h,sid,_w),('ng_kit','Teak kitchen counter with flowered tiles','cabinet base drawers '+_h,lambda:kitu(0),_w),('ng_snk','Kitchen sink in teak with flowered tiles','basin cabinet tap '+_h,lambda:kitu(1),_w),('ng_stv','Tiled stove with a wok and a clay pot','range gas cooker '+_h,stv,_1),('ng_mor','Granite mortar and pestle with chilies','spice paste grind '+_h,mor,_1)])
add12(S_,'Food',[('ng_kue','Tray of layered rice cakes','kueh sweets dessert '+_h,kue,_1),('ng_kop','Toast, soft eggs and coffee','kaya breakfast kopi '+_h,kop,_1),('ng_fru','Tray of tropical fruit','durian mangosteen rambutan '+_h,fru,_1),('ng_ndl','Bowl of noodles in coconut broth','laksa prawns lunch '+_h,ndl,_1)])
add12(S_,'Little things',[('ng_tif','Flowered lunch carrier','tiffin enamel boxes stack '+_h,tif,_e),('ng_sli','Beaded slippers','shoes glass beads '+_h,sli,_1)])
add12(S_,'Workshop',[('ng_bat','Cloth on a frame with wax and dyes','batik painting craft flowers '+_h,bat,_1)])
add12(S_,'Rugs',[('ng_mat','Woven leaf mat','pandan floor checks '+_h,mat,_1)])
add12(S_,'Play',[('ng_con','Long board with hollows and shells','congkak mancala counting game '+_h,con,_w),('ng_fiv','Five cloth stones','five stones jacks catching game '+_h,fiv,_1),('ng_cap','Feather shuttle for kicking','capteh foot game '+_h,cap,_1),('ng_top','Three spinning tops and a cord','gasing wooden '+_h,top,_1)])
add12(S_,'Wall art',[('ng_til','Six flowered tiles in a frame','ceramic panel '+_h,til,_1),('ng_kte','Small kite with a paper tail','play fly '+_h,kte,_1),('ng_bld','Bamboo blind','shade window sun '+_h,bld,_1)],'w')
add12(S_,'Plants',[('ng_orc','Purple orchid in a pot','flower '+_h,orc,_1),('ng_orh','Orchids in hanging baskets','stand flowers '+_h,lambda:orc(1),_1),('ng_pan','Pandan in a green pot','herb cooking leaves '+_h,pan,_1),('ng_fan','Fan palm in a blue pot','tropical leaves '+_h,fan,_1),('ng_frg','Frangipani tree','white flowers garden '+_h,frg,_1),('ng_jar','Water lily jar with goldfish','pond courtyard fish '+_h,jar,_1)])
add12(S_,'Lamps',[('ng_pen','Opal globe under a glass plate','pendant hall dining '+_h,pen,_1),('ng_cei','Square ceiling lamp in teak','flush bath passage '+_h,cei,_1)],'c')
add12(S_,'Lamps',[('ng_sco','Brass wall lamp with a ruffled shade','sconce '+_h,sco,_1),('ng_owl','Square walkway lantern','outdoor wall porch '+_h,owl,_g)],'w')
add12(S_,'Lamps',[('ng_flo','Rattan floor lamp','standing reading cane '+_h,flo,_1),('ng_lmp','Table lamp on a flowered jar','bedside desk '+_h,lmp,_1)])
LAMP.update(ng_pen=(-.375,1.5),ng_cei=(-.10,1.2),ng_sco=(.55,.8),ng_owl=(.5,1.0),ng_flo=(.8,1.0),ng_lmp=(.6,.7))
KIT2+=KIT12[K155:]
import opener
for _i,_f in dict(ng_dsk=dsk,ng_nst=nst,ng_war=war,ng_dre=dre,ng_sid=sid,ng_cup=cup,ng_kit=lambda o:kitu(0,o),ng_snk=lambda o:kitu(1,o)).items():opener.OWN[_i]=lambda _f=_f:_f(1)
