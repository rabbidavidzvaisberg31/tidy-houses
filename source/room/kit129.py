"""For the triple-arch house on the eastern Mediterranean coast: a carved hall set, marble and brass, soap, oranges, small plates to share. Our own designs."""
from math import pi,sin,cos
_t=open(__file__.replace('kit2.py','kit121.py')).read();_u=_t;exec(_u[_u.index('_t=open'):_u.index('K121=')]);exec(_u[_u.index('def b_('):_u.index('def kim(')])
K129=len(KIT12);_k='levant lebanon syria mediterranean coast triple arch '
W=(.95,.95,.93);WD=(.46,.25,.13);WL=(.60,.35,.19);BR=(.94,.76,.42);MB=(.95,.95,.94);CL=(.76,.42,.27);DK=(.10,.10,.105);GN=(.20,.42,.30);STR=(.86,.68,.38)
def rod(m,mat,a,b,r,C=(1,1,1),n=10):T(m,mat,[a,tuple((np.array(a,float)+b)/2),b],r,n,C)
def cab(m,x,z,h,sx,sz,C=WD):   # a curved leg
    T(m,'oak',[(x,h,z),(x+.022*sx,h*.72,z+.022*sz),(x-.004*sx,h*.32,z-.004*sz),(x+.020*sx,.02,z+.020*sz)],.024,14,C);S(m,'oak',.030,(x+.020*sx,.026,z+.020*sz),C,sy=.8,n=12)
def crest(m,w,y,z,C=WD,h=.10):   # a curved top rail with a fan of petals in the middle
    P=[(-w/2,y-.05,z),(-w*.36,y+.012,z),(-w*.18,y+.02,z),(0,y+h*.55,z),(w*.18,y+.02,z),(w*.36,y+.012,z),(w/2,y-.05,z)];T(m,'oak',P,.026,40,C)
    for i in range(7):a=pi*(i+.5)/7;rod(m,'oak',(0,y+.004,z+.02),(.085*cos(a),y+.004+.085*sin(a),z+.022),.012,C)
    S(m,'oak',.026,(0,y+.004,z+.026),C,sy=1,n=14)
def seat(w,n):   # a settee or armchair: carved frame, tight upholstery, small arm pads
    m=M();d=.62;h=.36;b_(m,'oak',w,.075,d,0,h-.02,0,WD,.02);[cab(m,s*(w/2-.05),q*(d/2-.05),h-.04,s,q) for s in(-1,1) for q in(-1,1)]
    if n>1:[cab(m,0,q*(d/2-.05),h-.04,0,q) for q in(-1,1)]
    BW(m,'velvet',w-.10,.14,d-.07,(0,h+.075,.01),W,r=.05,seg=12,puff=.03);zb=-d/2+.03;p=(w-.10)/n
    for s in(-1,1):
        rod(m,'oak',(s*(w/2-.035),h-.02,zb),(s*(w/2-.045),.90,zb-.05),.026,WD);T(m,'oak',[(s*(w/2-.035),.66,zb-.02),(s*(w/2-.025),.67,-.05),(s*(w/2-.03),.645,.13),(s*(w/2-.03),.56,.20),(s*(w/2-.035),h,.21)],.023,22,WD);BW(m,'velvet',.055,.04,.22,(s*(w/2-.028),.695,-.06),W,r=.018,seg=6,puff=.012)
    for i in range(n):
        x=-w/2+.05+p*(i+.5);o=M();BW(o,'velvet',p-.10,.34,.07,(0,0,0),W,r=.035,seg=10,puff=.03);m.merge(o,(x,.685,zb-.015),0,1.,-.10)
        for q in(-1,1):rod(m,'oak',(x+q*(p/2-.025),h+.02,zb),(x+q*(p/2-.025),.88,zb-.045),.017,WD)
        b_(m,'oak',p-.05,.035,.035,x,.505,zb-.005,WD,.01)
    crest(m,w-.06,.905,zb-.048,h=.13);return m
def console():   # a marble-topped hall table with a tall mirror in a carved frame
    m=M();b_(m,'stone',1.12,.035,.40,0,.875,0,MB,.012);b_(m,'oak',1.04,.12,.35,0,.795,0,WD,.012);[cab(m,s*.47,q*.13,.75,s,q) for s in(-1,1) for q in(-1,1)];b_(m,'oak',.92,.03,.26,0,.17,0,WD,.01)
    for i in range(5):S(m,'oak',.022,(-.36+.18*i,.795,.176),WL,sy=1,n=12)
    y0,y1=.90,2.32;z=-.16;[b_(m,'oak',.085,y1-y0,.06,s*.43,(y0+y1)/2,z,WD,.016) for s in(-1,1)];b_(m,'oak',.94,.09,.065,0,y0+.045,z,WD,.016);b_(m,'oak',.94,.10,.065,0,y1-.05,z,WD,.016);b_(m,'mirror',.78,y1-y0-.17,.008,0,(y0+y1)/2-.004,z+.004,W,.001);b_(m,'oak',.90,y1-y0-.05,.012,0,(y0+y1)/2,z-.022,WD,.002)
    o=M();crest(o,.94,0,0);m.merge(o,(0,y1+.05,z+.005),0,1.);[S(m,'oak',.034,(s*.43,y1+.035,z+.01),WL,sy=1.3,n=14) for s in(-1,1)];return m
def hallt():   # a round marble table on a turned foot for the middle of the hall
    m=M();L(m,'stone',[(0,.735),(.50,.735),(.52,.745),(.52,.765),(.50,.775),(0,.775)],(0,0,0),MB,56);L(m,'oak',[(.0,.665),(.44,.665),(.455,.70),(.44,.735),(0,.735)],(0,0,0),WD,48);L(m,'oak',[(0,.20),(.085,.20),(.10,.25),(.055,.30),(.048,.40),(.085,.50),(.09,.56),(.05,.62),(.10,.67),(0,.67)],(0,0,0),WD,28)
    for i in range(3):a=i*2*pi/3+pi/2;T(m,'oak',[(.05*cos(a),.27,.05*sin(a)),(.20*cos(a),.23,.20*sin(a)),(.32*cos(a),.09,.32*sin(a)),(.40*cos(a),.025,.40*sin(a))],.034,18,WD);S(m,'oak',.036,(.40*cos(a),.030,.40*sin(a)),WD,sy=.75,n=12)
    return m
def buffet():   # a sideboard: two carved doors and two drawers below, a marble top, open shelves for the good plates
    m=M();w,d=1.42,.46;b_(m,'oak',w,.08,d-.04,0,.06,0,WD,.01);b_(m,'oak',w,.76,d,0,.48,0,WD,.014);b_(m,'stone',w+.05,.03,d+.03,0,.875,0,MB,.01)
    for s in(-1,1):
        b_(m,'oak',w/2-.07,.15,.022,s*w/4,.755,d/2+.008,WL,.006);[S(m,'brass',.016,(s*w/4+q*.14,.755,d/2+.032),BR,n=10) for q in(-1,1)];b_(m,'oak',w/2-.07,.52,.022,s*w/4,.40,d/2+.008,WL,.006);b_(m,'oak',w/2-.21,.38,.014,s*w/4,.40,d/2+.018,WD,.004)
        for i in range(8):a=i*pi/4;rod(m,'oak',(s*w/4+.02*cos(a),.40+.02*sin(a),d/2+.030),(s*w/4+.09*cos(a),.40+.09*sin(a),d/2+.028),.010,WL)
        S(m,'brass',.016,(s*.075,.42,d/2+.034),BR,n=10)
    zb=-d/2+.12;[b_(m,'oak',.045,.98,.24,s*(w/2-.03),1.38,zb,WD,.01) for s in(-1,1)];b_(m,'oak',w-.05,.98,.016,0,1.38,-d/2+.012,WL,.003);[b_(m,'oak',w-.06,.024,.23,0,y,zb,WD,.006) for y in(1.24,1.56)];b_(m,'oak',w+.06,.05,.30,0,1.895,zb+.01,WD,.014);crest(m,w-.10,1.96,zb+.09)
    for y,cs in((1.252,((.20,.36,.52),)),(1.572,((.62,.28,.18),))):
        for i in range(4):
            o=M();L(o,'ceramic',[(0,.0),(.07,.0),(.115,.014),(.118,.018),(.07,.008),(0,.006)],(0,0,0),W,34);ring(o,'gloss',.098,.004,(0,.012,0),cs[0],34)
            for k in range(6):a=k*pi/3;S(o,'gloss',.012,(.045*cos(a),.008,.045*sin(a)),cs[0],sy=.2,n=8)
            m.merge(o,(-.51+.34*i,y+.115,-d/2+.055),0,1.,pi/2-.16)
    return m
def bed(w):   # a bed of brass tubes with a scroll of iron, linen turned down
    m=M();L_=2.02;y=.46
    def end(z,h,s):
        for q in(-1,1):rod(m,'brass',(q*w/2,.02,z),(q*w/2,h,z),.022,BR,16);S(m,'brass',.040,(q*w/2,h+.028,z),BR,n=18);cy(m,'black',.026,.04,(q*w/2,.02,z),DK,14)
        rod(m,'brass',(-w/2,h-.06,z),(w/2,h-.06,z),.017,BR,14);rod(m,'brass',(-w/2,.36,z),(w/2,.36,z),.017,BR,14);T(m,'brass',[(-w/2,h-.06,z),(-w*.28,h+.05,z),(0,h+.13,z),(w*.28,h+.05,z),(w/2,h-.06,z)],.016,34,BR);n=round(w/.17)
        for i in range(1,n):x=-w/2+w*i/n;rod(m,'brass',(x,.36,z),(x,h-.06,z),.008,BR,8);S(m,'brass',.016,(x,(h+.30)/2,z),BR,n=10)
        ring(m,'brass',.075,.008,(0,h+.02,z),BR,26,rx=pi/2)
    end(-L_/2,1.28,-1);end(L_/2,.84,1);[b_(m,'black',.03,.06,L_,q*(w/2-.02),.34,0,DK,.006) for q in(-1,1)]
    BW(m,'cotton',w-.05,.22,L_-.06,(0,y,0),W,r=.06,seg=14,puff=.02);BW(m,'linen',w+.02,.07,L_*.66,(0,y+.115,L_*.15),(.80,.86,.84),r=.03,seg=14,puff=.02);BW(m,'cotton',w+.03,.05,.34,(0,y+.155,-L_*.17),W,r=.02,seg=12,puff=.012);n=2 if w>1.3 else 1
    for i in range(n):x=(i-(n-1)/2)*w*.47;BW(m,'cotton',w*.44 if n>1 else w*.72,.15,.42,(x,y+.185,-L_/2+.30),W,r=.06,seg=10,puff=.07)
    return m
def soap():   # bars of olive oil soap piled up in a round tower, air between them
    m=M();r=rnd(2);y=0
    for k in range(9):
        R=.155-.0125*k;n=max(3,round(2*pi*R/.088))
        for i in range(n):a=2*pi*(i+.5*(k%2))/n;o=M();b_(o,'matte',.062,.040,.062,0,0,0,tuple(v*r.uniform(.94,1.04) for v in(.74,.72,.44)),.006);b_(o,'matte',.030,.002,.030,0,.0205,0,(.52,.52,.26),.0008);m.merge(o,(R*cos(a),y+.020,R*sin(a)),-a+r.uniform(-.06,.06),1.)
        y+=.0405
    b_(m,'matte',.062,.040,.062,0,y+.02,0,(.76,.74,.46),.006);return m
def oranges():   # a slatted crate of oranges with a few leaves still on
    m=M();w,h,d=.52,.27,.34;[b_(m,'oak',.03,h,.03,s*(w/2-.03),h/2,q*(d/2-.03),WL,.003) for s in(-1,1) for q in(-1,1)];[b_(m,'oak',w,.07,.010,0,.05+.09*i,q*(d/2-.008),(.80,.60,.38),.002) for i in range(3) for q in(-1,1)];[b_(m,'oak',.010,.07,d-.03,s*(w/2-.010),.05+.09*i,0,(.80,.60,.38),.002) for i in range(3) for s in(-1,1)];b_(m,'oak',w-.03,.012,d-.03,0,.018,0,(.74,.55,.34),.002);r=rnd(6)
    for l in range(3):
        for i in range(6-(l==2)):
            for j in range(4-(l==2)):
                if l==0 and 0<i<5 and 0<j<3:continue
                S(m,'matte',.038,(-.20+.08*i+.03*(l%2)*(1 if i<5 else -.6)+r.uniform(-.004,.004),.065+.068*l,-.115+.077*j+r.uniform(-.004,.004)),(.93+r.uniform(-.03,.03),.47+r.uniform(-.05,.04),.06),n=12)
    for i in range(7):
        a=r.uniform(0,6);x,z=r.uniform(-.18,.18),r.uniform(-.10,.10);o=M();P=np.array([(0,0,-.045),(.018,.006,0),(0,.0,.05),(-.018,.006,0)]);o.add('leafm',P,np.array([(0,2,1),(0,3,2),(0,1,2),(0,2,3)]),P[:,[0,2]]*8,GN);m.merge(o,(x,.258,z),a,1.)
    return m
def mezze():   # small plates for everyone on a cloth: dips, olives, salad, bread, stuffed leaves
    m=M();r=rnd(3)
    def pl(x,z,R_,mat,C,rim=(.18,.34,.52)):L(m,'ceramic',[(0,.0),(R_*.55,.0),(R_*.92,.020),(R_,.030),(R_*.95,.032),(R_*.80,.018),(0,.012)],(x,0,z),W,32);ring(m,'gloss',R_*.965,.0025,(x,.031,z),rim,32);C and L(m,mat,[(0,.013),(R_*.80,.019),(R_*.70,.027),(R_*.35,.021),(R_*.12,.027),(0,.028)],(x,0,z),C,28)
    pl(-.24,-.12,.10,'matte',(.84,.70,.46));pl(.0,-.17,.10,'matte',(.93,.90,.84));pl(.25,-.12,.10,'matte',(.60,.42,.28));pl(-.30,.12,.085,None,None);pl(.31,.11,.10,None,None);pl(.02,.08,.125,None,None);pl(-.10,.27,.08,None,None);pl(.19,.28,.085,None,None)
    ring(m,'gloss',.045,.004,(-.24,.0235,-.12),(.66,.56,.08),24);[S(m,'gloss',.007,(-.24+.02*cos(i*2.1),.029,-.12+.02*sin(i*2.1)),(.70,.20,.08),sy=.5,n=8) for i in range(3)];ring(m,'gloss',.045,.004,(0,.0235,-.17),(.66,.56,.08),24)
    for i in range(12):a=i*2.4;q=.045*(i/12)**.5;S(m,'gloss',.012,(-.30+q*cos(a),.026,.12+q*sin(a)),(.16,.09,.12) if i%2 else (.34,.38,.12),n=8)
    for i in range(60):a=i*2.4;q=.085*(i/60)**.5;S(m,'matte',.011,(.02+q*cos(a),.024+.022*(1-(q/.085)**2),.08+q*sin(a)),((.18,.40,.12),(.24,.46,.16),(.78,.12,.08),(.92,.86,.70))[(i*7)%9%4],sy=.6,n=6)
    for i in range(7):o=M();cy(o,'matte',.012,.07,(0,0,0),(.24,.30,.12),12,rz=pi/2);m.merge(o,(.31,.027+.022*(i>4),.065+.026*(i%5)+(.013 if i>4 else 0)),.06*(i%3),1.)
    for i in range(5):a=i*1.26;S(m,'matte',.021,(-.10+.036*cos(a),.036,.27+.036*sin(a)),(.52,.32,.14),n=10)
    for i in range(6):a=i*1.05;b_(m,'matte',.030,.014,.030,.19+.040*cos(a),.026,.28+.040*sin(a),(.95,.93,.88),.004)
    for i in range(4):L(m,'card',[(0,.0),(.088,.0),(.092,.006),(.080,.014),(0,.016)],(-.33+.012*i,.004+.015*i,.34-.008*i),(.88,.70,.46),26)
    return m
def lantern():   # a hanging lantern of brass and colored glass
    m=M();rod(m,'brass',(0,0,0),(0,-.55,0),.006,BR,8);L(m,'brass',[(0,0),(.055,0),(.045,-.03),(0,-.035)][::-1],(0,0,0),BR,24);y0,y1=-1.02,-.66;n=6;R1,R0=.135,.105
    L(m,'brass',[(0,-.55),(.030,-.55),(.045,-.60),(.15,-.655),(.15,-.67),(0,-.67)][::-1],(0,0,0),BR,n);L(m,'brass',[(0,y0-.05),(.05,y0-.04),(R0+.012,y0),(R0+.012,y0+.014),(0,y0+.014)],(0,0,0),BR,n);S(m,'brass',.020,(0,y0-.065,0),BR,n=12);cols=((.80,.22,.14),(.16,.42,.62),(.86,.60,.14),(.20,.52,.32),(.80,.22,.14),(.16,.42,.62))
    for i in range(n):
        a,b=2*pi*i/n,2*pi*(i+1)/n;p=lambda t,y,a=a,b=b:((lambda R:(R*((1-t)*cos(a)+t*cos(b)),y,R*((1-t)*sin(a)+t*sin(b))))(R0+(R1-R0)*(y-y0)/(y1-y0)));rod(m,'brass',p(0,y0),p(0,y1),.007,BR,8);yy=[y0+.01,y0+.09,y1-.10,y1]
        for k in range(3):
            P=np.array([p(.03,yy[k]+.004),p(.97,yy[k]+.004),p(.97,yy[k+1]-.004),p(.03,yy[k+1]-.004)]);m.add('glow' if 0 else 'clear',P,np.array([(0,2,1),(0,3,2),(0,1,2),(0,2,3)]),np.zeros((4,2)),cols[i] if k!=1 else (1.,.92,.74))
            k and rod(m,'brass',p(0,yy[k]),p(1,yy[k]),.004,BR,6)
    S(m,'glow',.036,(0,-.84,0),(1,.90,.70),n=16);return m
def basin():   # a bathroom sink of white marble on turned legs, a deep bowl, brass taps, a mirror over it
    m=M();w,d,y=.84,.54,.82
    for s in(-1,1):
        for q in(-1,1):L(m,'oak',[(0,0),(.022,0),(.030,.05),(.022,.09),(.028,.40),(.036,.62),(.024,.68),(.036,.74),(0,.74)],(s*(w/2-.06),0,q*(d/2-.06)),WD,18)
    b_(m,'oak',w-.06,.08,.03,0,y-.06,d/2-.045,WD,.006);[b_(m,'oak',.03,.08,d-.10,s*(w/2-.045),y-.06,0,WD,.006) for s in(-1,1)];b_(m,'oak',w-.10,.025,d-.12,0,.17,0,WD,.006)
    n=40;a=np.arange(n)*2*pi/n;ro,ri=[],[]
    for q in a:c,s=cos(q),sin(q);k=min((w/2)/abs(c) if abs(c)>1e-6 else 9,(d/2)/abs(s) if abs(s)>1e-6 else 9);ro.append((k*c,k*s));ri.append((.23*c,.165*s+.03))
    P=[(x,y,z) for x,z in ro]+[(x,y,z) for x,z in ri]+[(x*.95,y-.015,(z-.03)*.95+.03) for x,z in ri]+[(x*.72,y-.12,(z-.03)*.72+.03) for x,z in ri]+[(x*.12,y-.145,(z-.03)*.12+.03) for x,z in ri]+[(x,y-.03,z) for x,z in ro];F=[]
    for lv,(A,B_) in enumerate(((0,1),(1,2),(2,3),(3,4),(5,0))):
        for i in range(n):j=(i+1)%n;F+=[(A*n+i,B_*n+j,A*n+j),(A*n+i,B_*n+i,B_*n+j)]
    P=np.array(P,float);F=np.array(F)
    for A in range(5):   # flat faces, each ring with its own corners
        f=F[A*2*n:(A+1)*2*n];V=P[f].reshape(-1,3);T_=np.arange(len(V)).reshape(-1,3);N=np.cross(V[1::3]-V[0::3],V[2::3]-V[0::3]);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;c_=V.reshape(-1,3,3).mean(1);want=np.tile((0.,1.,0.),(len(N),1)) if A!=4 else np.c_[c_[:,0],0*c_[:,0],c_[:,2]];
        if A in(1,2):want=np.c_[-c_[:,0],0*c_[:,0]+.05,-(c_[:,2]-.03)]
        fl=(N*want).sum(1)<0;T_[fl]=T_[fl][:,::-1];N[fl]*=-1;m.add('stone' if A in(0,4) else 'ceramic',V,T_,V[:,[0,2]],MB,np.repeat(N,3,0))
    L(m,'brass',[(0,y-.143),(.022,y-.143),(.022,y-.139),(0,y-.138)],(0,0,.03),BR,14);b_(m,'stone',w,.14,.022,0,y+.07,-d/2+.012,MB,.006)
    for s in(-1,1):cy(m,'brass',.016,.05,(s*.11,y+.025,-d/2+.075),BR,14);[rod(m,'brass',(s*.11-.028*cos(q),y+.055,-d/2+.075-.028*sin(q)),(s*.11+.028*cos(q),y+.055,-d/2+.075+.028*sin(q)),.006,BR,8) for q in(0,pi/2)]
    T(m,'brass',[(0,y,-d/2+.07),(0,y+.12,-d/2+.075),(0,y+.17,-d/2+.13),(0,y+.12,-d/2+.185)],.011,20,BR);cy(m,'steel',.018,.30,(0,y-.29,.03),(.8,.8,.82),14);return m
def nets():   # a fishing basket with a folded net, cork floats and a coil of rope
    m=M();L(m,'rattan',[(0,0),(.20,0),(.235,.10),(.25,.22),(.262,.225),(.262,.24),(.238,.24),(.222,.12),(.19,.02),(0,.02)],(0,0,0),STR,36);r=rnd(8)
    for i in range(4):ring(m,'rattan',.212+.012*i,.008,(0,.03+.05*i,0),(.70,.52,.28),40)
    for i in range(15):
        a=r.uniform(0,6.3);P=[(.17*cos(a+k*.9)*r.uniform(.4,1),.215+r.uniform(0,.055),.17*sin(a+k*.9)*r.uniform(.4,1)) for k in range(5)];T(m,'jute',P,.012,26,(.36,.52,.50) if i%3 else (.52,.62,.56))
    for i in range(8):a=i*.8;cy(m,'cork' if 0 else 'matte',.030,.035,(.17*cos(a)*(1+.1*(i%2)),.265+.012*(i%3),.17*sin(a)),(.76,.56,.36),14,rx=pi/2,rz=a)
    for i in range(4):ring(m,'jute',.085+.004*(i%2),.013,(.38,.014+.024*i,.10),(.82,.70,.50),30)
    return m
_n='Levant coast';_1=['#ffffff'];add12(_n,'Seating',[('lv_set','Carved hall settee','settee sofa couch hall carved wood velvet '+_k,lambda:seat(1.72,3),['#6f8f86','#a8584a','#c9a45c','#56708f','#e6dcc8']),('lv_arm','Carved hall armchair','armchair chair hall carved wood velvet '+_k,lambda:seat(.70,1),['#6f8f86','#a8584a','#c9a45c','#56708f','#e6dcc8'])])
add12(_n,'Tables',[('lv_con','Hall table with a tall mirror','console mirror marble hall '+_k,console,_1),('lv_tab','Round marble hall table','table round marble pedestal '+_k,hallt,_1)])
add12(_n,'Storage',[('lv_buf','Sideboard for the good plates','sideboard buffet china cabinet plates marble '+_k,buffet,_1)])
add12(_n,'Beds',[('lv_bed','Brass bed','bed double brass iron '+_k,lambda:bed(1.60),_1),('lv_be1','Narrow brass bed','bed single twin brass iron '+_k,lambda:bed(.98),_1)])
add12(_n,'Bathroom',[('lv_wsh','Marble bathroom sink','sink basin washstand marble bathroom '+_k,basin,_1)])
add12(_n,'Little things',[('lv_sop','Tower of olive oil soap','soap olive oil bars stack '+_k,soap,_1),('lv_net','Fishing basket with a net','fishing net basket cork rope sea '+_k,nets,_1)])
add12(_n,'Food',[('lv_orn','Crate of oranges','oranges fruit crate citrus '+_k,oranges,_1),('lv_mez','Small plates to share','mezze food plates dips salad bread olives '+_k,mezze,_1)])
add12(_n,'Lamps',[('lv_lan','Lantern of colored glass','lantern hanging lamp colored glass brass '+_k,lantern,_1)],'c')

LAMP.update(lv_lan=(-.86,1.5))
KIT2+=KIT12[K129:]
