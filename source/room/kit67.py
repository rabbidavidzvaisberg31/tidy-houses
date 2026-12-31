"""For the split-level of 1958: a pink bathroom, steel kitchen cabinets, chrome and laminate, a television with ears, a basement bar, a train table (kit2's namespace, after kit66). Our own designs, no makes."""
K67=len(KIT12);CH7,DK7,WH7=(.80,.81,.83),(.055,.055,.06),(.90,.89,.86);PK7,TQ7,YL7,RD7=(.93,.62,.63),(.42,.72,.70),(.93,.78,.36),(.62,.09,.07);BL7=(1.12,1.02,.84);PN7=(1.0,.78,.52)
from basin import bowl,cut,ring_
def _basin7(m,mat,C,a,b,x,z,h,dp,e=3.0,rim=.05,n=36):   # an oval bowl sunk below h, with a rim
    t=np.linspace(0,2*pi,n+1);c_,s_=np.cos(t),np.sin(t);r=1/(np.abs(c_)**e+np.abs(s_)**e)**(1/e);V=[];lv=[(1+rim/a*1.0,h+.004),(1.0,h+.010),(.95,h-.004),(.90,h-dp*.35),(.84,h-dp*.75),(.70,h-dp*.95),(0,h-dp)]
    for k,y in lv:V.extend(np.c_[a*k*r*c_+x,np.full(n+1,y),b*(1+(k-1)*a/b if k>1 else k)*r*s_+z])
    V=np.array(V);q=n+1;F=[];[F.extend([[i*q+j,i*q+j+1,(i+1)*q+j+1],[i*q+j,(i+1)*q+j+1,(i+1)*q+j]]) for i in range(len(lv)-1) for j in range(n)];F=np.array(F);f=F[-20];F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])[1]>0 else F[:,::-1];m.add(mat,V,F,V[:,[0,2]],C,smooth(V,F));cY(m,'steel',.022,.004,x,h-dp+.001,z,CH7,n=16)
def _legs7(m,xs,zs,h,sp=.05,r=.012,mat='steel',C=CH7):
    for x in xs:
        for z in zs:T(m,mat,[(x+np.sign(x)*sp,0,z+np.sign(z)*sp),(x,h,z)],r,9,C);cY(m,'black',r*1.35,.014,x+np.sign(x)*sp,0,z+np.sign(z)*sp,DK7,n=12)
def sltub():   # a pink tub against the wall: a front with three wide ribs, a chrome spout, a towel over the edge
    m=M();w,d,h=1.62,.78,.42;b0(m,'enamel',w-.02,h-.05,.02,0,(h-.05)/2,-d/2+.012,PK7,r=.006);b0(m,'enamel',w,h-.05,.03,0,(h-.05)/2,d/2-.02,PK7,r=.012);[b0(m,'enamel',w-.24,.035,.02,0,.10+.085*i,d/2+.002,PK7,r=.009) for i in range(3)];[b0(m,'enamel',.03,h-.05,d-.03,s*(w/2-.015),(h-.05)/2,0,PK7,r=.01) for s in(-1,1)]
    a,b=.68,.29
    for z,e in((d/2-(d/2-b)/2+.0,d/2-b+.03),(-d/2+(d/2-b)/2,d/2-b+.03)):b0(m,'enamel',w,.05,e,0,h-.025,z,PK7,r=.016)
    for s in(-1,1):b0(m,'enamel',w/2-a+.03,.05,d-.02,s*(w/2-(w/2-a)/2),h-.025,0,PK7,r=.016)
    _basin7(m,'enamel',PK7,a,b,0,0,h,.33,e=3.6,rim=.03)
    b0(m,'steel',.10,.035,.035,-w/2+.17,h+.05,0,CH7,r=.012);cY(m,'steel',.016,.05,-w/2+.12,h-.005,0,CH7,n=14)
    for z in(-.10,.10):cY(m,'steel',.014,.035,-w/2+.12,h,z,CH7,n=12);b0(m,'clear',.05,.018,.05,-w/2+.12,h+.042,z,(.95,.97,1),r=.006)
    P=np.array([[(x,h+.012,.12),(x,h+.020,.26),(x,h+.016,d/2-.005),(x,h-.03,d/2+.018),(x,h-.16,d/2+.022+.006*np.sin(x*40)),(x,h-.27,d/2+.020)] for x in np.linspace(.28,.58,9)]);sheet7(m,'cotton',P,(.96,.95,.92),.012);return m
def slvan():   # two sinks side by side on chrome legs with towel rails
    m=M();w,d,h=1.36,.50,.80;_legs7(m,(-w/2+.05,w/2-.05),(d/2-.05,),h-.10,.02,.014)
    for z,e in((d/2-.045,.09),(-d/2+.055,.11)):b0(m,'enamel',w,.10,e,0,h-.05,z,PK7,r=.022)
    for x,e in((-w/2+.055,.11),(0,.18),(w/2-.055,.11)):b0(m,'enamel',e,.10,d-.02,x,h-.05,0,PK7,r=.02)
    b0(m,'enamel',w,.09,.03,0,h+.04,-d/2+.015,PK7,r=.012);b0(m,'enamel',w-.10,.10,d-.12,0,h-.17,0,PK7,r=.04)
    for s in(-1,1):
        x=s*.345;_basin7(m,'enamel',PK7,.215,.150,x,.01,h-.005,.14,rim=.03);b0(m,'steel',.03,.03,.10,x,h+.05,-.155,CH7,r=.01);cY(m,'steel',.013,.05,x,h,-.19,CH7,n=12)
        for q in(-.09,.09):cY(m,'steel',.012,.03,x+q,h,-.19,CH7,n=12);b0(m,'clear',.044,.018,.044,x+q,h+.038,-.19,(.95,.97,1),r=.006)
        T(m,'steel',[(s*(w/2-.01),h-.10,-.17),(s*(w/2+.06),h-.10,-.17),(s*(w/2+.06),h-.10,.17),(s*(w/2-.01),h-.10,.17)],.008,8,CH7,k=2)
        P=np.array([[(s*(w/2+.060+q),h-.40,z) if k==0 else (s*(w/2+.060+q),h-.10+.012,z) for k,q in((0,.016),(1,.010))]+[(s*(w/2+.060-.010),h-.10+.010,z),(s*(w/2+.060-.016),h-.34,z)] for z in np.linspace(-.11,.11,6)]);sheet7(m,'cotton',P,((.96,.95,.92),(.30,.30,.32))[s>0],.008)
    T(m,'steel',[(0,h-.20,-.05),(0,h-.36,-.05),(0,h-.38,-.12),(0,h-.30,-.23)],.018,9,CH7,k=3);return m
def sldin():   # a laminate table with a ribbed chrome edge on splayed chrome legs, small boomerangs on the top
    m=M();w,d,h=1.22,.76,.75;Q=[(x*(w/2-.10)+np.cos(a)*.10,z*(d/2-.10)+np.sin(a)*.10) for x,z,a0 in((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,3*pi/2)) for a in np.linspace(a0,a0+pi/2,6)];slab(m,'lamin',Q,h-.034,.034,(.86,.32,.28),.004)
    for y in(-.028,-.017,-.006):T(m,'steel',[(x*1.004,h+y,z*1.004) for x,z in Q+Q[:1]],.0055,6,CH7)
    g=rnd(11)
    for i in range(46):
        x,z,a=g.uniform(-w/2+.07,w/2-.07),g.uniform(-d/2+.07,d/2-.07),g.uniform(0,2*pi);C=((.95,.93,.88),(.12,.12,.13),(.97,.80,.38))[i%3];o=M();P=[(np.cos(t)*.022,.0,np.sin(t)*.022) for t in np.linspace(-.9,.9,6)];T(o,'gloss',P,.0045,5,C);m.merge(o,(x,h+.0015,z),a,rz=0)
    b0(m,'steel',w-.24,.05,.02,0,h-.065,d/2-.10,CH7);b0(m,'steel',w-.24,.05,.02,0,h-.065,-d/2+.10,CH7)
    for s in(-1,1):
        for q in(-1,1):T(m,'steel',[(s*.42,h-.04,q*.24),(s*.44,h-.12,q*.25),(s*.52,.012,q*.32)],.017,10,CH7,k=3);cY(m,'black',.022,.014,s*.52,0,q*.32,DK7,n=14)
    cY(m,'clear',.026,.075,-.10,h+.001,.03,(1,1,1),n=16);cY(m,'steel',.027,.022,-.10,h+.076,.03,CH7,n=16);cY(m,'clear',.026,.075,-.03,h+.001,.05,(1,1,1),n=16);cY(m,'steel',.027,.022,-.03,h+.076,.05,CH7,n=16);cY(m,'gloss',.021,.05,-.10,h+.004,.03,(.96,.96,.94),n=14);cY(m,'gloss',.021,.05,-.03,h+.004,.05,(.10,.09,.09),n=14)
    b0(m,'steel',.13,.085,.09,.10,h+.044,.03,CH7,r=.012);b0(m,'white',.10,.03,.05,.10,h+.095,.03,WH7,r=.004);return m
def slchr():   # bent chrome tube, a padded seat and back in vinyl with white piping
    m=M()
    for s in(-1,1):T(m,'steel',[(s*.21,.012,.20),(s*.195,.42,.19),(s*.19,.45,.14),(s*.19,.44,-.16),(s*.18,.62,-.21),(s*.17,.88,-.25)],.0125,9,CH7,k=5);T(m,'steel',[(s*.19,.43,-.10),(s*.20,.22,-.20),(s*.215,.012,-.25)],.0125,9,CH7,k=3);[cY(m,'black',.017,.013,s*x,0,z,DK7,n=12) for x,z in((.21,.20),(.215,-.25))]
    T(m,'steel',[(-.17,.88,-.25),(-.12,.92,-.255),(.12,.92,-.255),(.17,.88,-.25)],.0125,9,CH7,k=3);T(m,'steel',[(-.20,.22,-.20),(.20,.22,-.20)],.008,7,CH7)
    BW(m,'leather',.42,.075,.41,(0,.485,0),RD7,r=.034,puff=.016,seg=.10);T(m,'leather',[(np.sign(np.cos(t))*abs(np.cos(t))**.35*.212,.485,np.sign(np.sin(t))*abs(np.sin(t))**.35*.207) for t in np.linspace(0,2*pi,41)],.007,6,WH7)
    o=M();BW(o,'leather',.37,.25,.055,(0,0,0),RD7,r=.026,puff=.012,seg=.10);b0(o,'leather',.37,.05,.058,0,.02,0,WH7,r=.02);m.merge(o,(0,.76,-.215),rx=-.16);return m
STL7=(.90,.89,.84)
def _case7(m,w,h,d,y,C=STL7):b0(m,'enamel',w,h,d,0,y+h/2,0,C,r=.012)
def _pull7(m,x,y,z,v=0):
    p=(lambda a,o:(x,y+a,z+o)) if v else (lambda a,o:(x+a,y,z+o));T(m,'steel',[p(-.055,0),p(-.05,.022),p(.05,.022),p(.055,0)],.0065,7,CH7,k=2)
def _doors7(m,w,y,h,z,C,n=2):
    for i in range(n):x=(i-(n-1)/2)*w/n;b0(m,'enamel',w/n-.012,h,.022,x,y+h/2,z,C,r=.010);b0(m,'enamel',w/n-.10,h-.09,.006,x,y+h/2,z+.012,C,r=.003);_pull7(m,x+(w/n/2-.05)*(1 if n==1 or i%2==0 else -1),y+h-.13,z+.012,1)
def slbas(w=.60,top=1,sink=0):   # a steel cabinet in yellow enamel: rounded corners, chrome pulls, a laminate top with a metal edge
    m=M();d,h=.60,.91;b0(m,'black',w-.02,.10,d-.10,0,.05,-.04,DK7);b0(m,'enamel',w-.004,h-.14,d-.03,0,.10+(h-.14)/2,-.015,YL7,r=.010);n=1 if w<.7 else 2;_doors7(m,w,.115,.50,d/2-.022,YL7,n)
    if not sink:
        for i in range(n):x=(i-(n-1)/2)*w/n;b0(m,'enamel',w/n-.012,.17,.022,x,.725,d/2-.022,YL7,r=.010);_pull7(m,x,.725,d/2-.010)
        b0(m,'lamin',w,.036,d+.01,0,h-.018,0,(.88,.88,.84),r=.004);b0(m,'steel',w+.002,.030,.006,0,h-.018,d/2+.006,CH7,r=.002);b0(m,'lamin',w,.10,.016,0,h+.05,-d/2+.010,(.88,.88,.84),r=.003)
    return m
def slsnk(w=.96):   # one white enamel top with two bowls and ribs to drain on
    m=slbas(w,sink=1);d,h=.60,.91;C=(.95,.94,.92);[cut(m,ring_(.19,.185,5.,36,x,.01)[:-1],h-.215,h) for x in(-.225,.225)];b0(m,'enamel',w-.012,.15,.022,0,.72,d/2-.022,YL7,r=.010)
    for z,e in((d/2-.04,.10),(-d/2+.055,.12)):b0(m,'enamel',w,.04,e,0,h-.02,z,C,r=.012)
    for x,e in((-w/2+.045,.09),(0,.07),(w/2-.045,.09)):b0(m,'enamel',e,.04,d-.02,x,h-.02,0,C,r=.012)
    b0(m,'enamel',w,.14,.03,0,h+.06,-d/2+.015,C,r=.012);[_basin7(m,'enamel',C,.200,.195,x,.01,h-.003,.18,e=5,rim=.02) for x in(-.225,.225)]
    T(m,'steel',[(0,h+.07,-d/2+.03),(0,h+.075,-d/2+.10),(0,h+.12,-d/2+.13),(-.055,h+.12,-.085),(-.085,h+.085,-.045)],.011,9,CH7,k=4);[(cZ(m,'steel',.016,.05,x,h+.07,-d/2+.03,CH7,n=14),b0(m,'steel',.05,.012,.012,x,h+.07,-d/2+.085,CH7)) for x in(-.09,.09)];return m
def slupr(w=.80,h=.70):
    m=M();b0(m,'enamel',w-.004,h,.31,0,0,.155,YL7,r=.012);_doors7(m,w,-h/2+.006,h-.012,.322,YL7,2)

    return m
def slovn(w=.72):   # an oven set in the wall, at eye level: the newest thing
    m=M();d,H=.62,2.10;b0(m,'black',w-.02,.10,d-.10,0,.05,-.04,DK7);b0(m,'enamel',w,H-.10,d-.03,0,.10+(H-.10)/2,-.015,YL7,r=.012);_doors7(m,w,.115,.52,d/2-.022,YL7,2);_doors7(m,w,1.62,.46,d/2-.022,YL7,2)
    z=d/2-.02;b0(m,'steel',w-.08,.92,.02,0,1.13,z,(.80,.55,.42),r=.008);b0(m,'steel',w-.12,.52,.03,0,.97,z+.012,(.80,.55,.42),r=.012);b0(m,'gloss',w-.30,.24,.008,0,.96,z+.029,DK7,r=.02);T(m,'steel',[(-.24,1.19,z+.02),(-.24,1.19,z+.055),(.24,1.19,z+.055),(.24,1.19,z+.02)],.010,8,CH7,k=2)
    b0(m,'gloss',w-.12,.17,.01,0,1.41,z+.012,(.10,.10,.11),r=.006);cZ(m,'white',.055,.006,0,1.41,z+.017,WH7,n=28);b0(m,'black',.004,.04,.003,0,1.425,z+.025,DK7);b0(m,'black',.028,.004,.003,.012,1.41,z+.025,DK7)
    [(cZ(m,'steel',.026,.028,x,1.41,z+.017,CH7,n=20),b0(m,'black',.005,.03,.004,x,1.415,z+.047,DK7)) for x in(-.22,-.13,.13,.22)];return m
def slckt(w=.90):   # four coils let into the counter, a drawer for pots
    m=slbas(w);h=.91;b0(m,'steel',.74,.008,.50,0,h+.003,.01,(.80,.55,.42),r=.003)
    for x,z,r in((-.20,.12,.095),(.16,.12,.075),(-.20,-.13,.075),(.16,-.13,.095)):cY(m,'steel',r+.018,.006,x,h+.006,z+.01,CH7,n=28);T(m,'black',[(x+(.02+(r-.02)*t)*np.cos(t*20),h+.019,z+.01+(.02+(r-.02)*t)*np.sin(t*20)) for t in np.linspace(0,1,50)],.0065,5,(.10,.09,.09))
    [cY(m,'steel',.020,.026,.325,h+.006,-.14+.095*i,CH7,n=18) for i in range(4)];return m
def slhod(w=.92):   # a copper-colored hood with a scalloped edge
    m=M();o=M();upr(o,'steel',[(0,0),(.50,0),(.50,.10),(.26,.34),(0,.34)],-w/2,w,(.80,.55,.42),r=.006);m.merge(o,(0,-.17,0),ry=-pi/2)
    [cZ(m,'steel',.026,.010,-w/2+.045+i*(w-.09)/12,-.17,.497,(.80,.55,.42),n=14) for i in range(13)];b0(m,'glow',.30,.01,.12,0,-.172,.26,(1,.92,.75));[b0(m,'black',.03,.018,.008,x,-.10,.503,DK7) for x in(.26,.33)];return m
def sltv():   # a television on legs in blond wood, cloth over the speaker, two long ears
    m=M();b0(m,'oak',.84,.62,.46,0,.62,0,BL7,r=.03);b0(m,'black',.62,.44,.02,-.08,.66,.228,DK7,r=.05);m2=M();S(m2,'gloss',.5,(0,0,0),(.13,.16,.15),sy=.72,n=30)
    P=np.array([[(-.08+x*.285,.66+y*.195,.236+.035*(1-x*x)*(1-y*y)) for y in np.linspace(-1,1,9)] for x in np.linspace(-1,1,11)]);sheet7(m,'gloss',P,(.15,.18,.17),.004)
    T(m,'steel',[(-.08+np.sign(np.cos(t))*abs(np.cos(t))**.3*.30,.66+np.sign(np.sin(t))*abs(np.sin(t))**.3*.21,.240) for t in np.linspace(0,2*pi,49)],.007,6,(.85,.70,.38))
    b0(m,'jute',.70,.075,.012,0,.375,.230,(.86,.76,.56),r=.004)
    for y,r in((.80,.042),(.68,.042)):cZ(m,'gloss',r,.02,.325,y,.226,(.90,.84,.70),n=24);cZ(m,'gloss',.018,.026,.325,y,.24,DK7,n=16);b0(m,'brass',.005,.034,.004,.325,y+.016,.268,(.85,.70,.38))
    [cZ(m,'brass',.012,.018,.295+.06*i,.575,.226,(.85,.70,.38),n=12) for i in range(2)];_legs7(m,(-.36,.36),(-.17,.17),.31,.05,.016,'oak',(.66,.58,.46))
    cY(m,'gloss',.055,.035,.02,.93,-.04,DK7,n=22);[(T(m,'steel',[(.02,.955,-.04),(.02+s*.34,1.42,-.05)],.0035,6,CH7),S(m,'steel',.008,(.02+s*.34,1.42,-.05),CH7,n=8)) for s in(-1,1)];return m
def slsof():   # a low sofa kept perfect under clear plastic
    m=M();w,d=2.10,.84;C=(.80,.50,.42);_legs7(m,(-w/2+.14,w/2-.14),(-d/2+.12,d/2-.12),.15,.02,.017,'oak',(.5,.36,.24));b0(m,'linen',w,.14,d,0,.22,0,C,r=.03)
    for i in(-1,0,1):BW(m,'linen',.625,.15,.62,(i*.632,.365,.075),C,r=.05,puff=.02,seg=.12);BW(m,'clear',.645,.166,.645,(i*.632,.368,.077),(.97,.98,1),r=.055,puff=.022,seg=.16)
    o=M()
    for i in(-1,0,1):BW(o,'linen',.625,.44,.17,(i*.632,0,0),C,r=.06,puff=.02,seg=.12);BW(o,'clear',.645,.455,.188,(i*.632,.002,0),(.97,.98,1),r=.065,puff=.022,seg=.16);[S(o,'linen',.014,(i*.632+x,.05,.10),C,n=8) for x in(-.16,0,.16)]
    m.merge(o,(0,.60,-.29),rx=-.16)
    for s in(-1,1):BW(m,'linen',.12,.36,.78,(s*(w/2-.02),.43,-.01),C,r=.05,seg=.14);BW(m,'clear',.137,.377,.80,(s*(w/2-.02),.434,-.01),(.97,.98,1),r=.055,seg=.2)
    return m
def sltrs():   # four folding trays on their stand
    m=M();T(m,'brass',[(-.24,.02,.13),(-.24,.02,-.13)],.010,8,(.85,.70,.38));T(m,'brass',[(.24,.02,.13),(.24,.02,-.13)],.010,8,(.85,.70,.38));[T(m,'brass',[(s*.24,.02,0),(s*.24,.70,0)],.010,8,(.85,.70,.38)) for s in(-1,1)];T(m,'brass',[(-.24,.70,0),(-.10,.80,0),(.10,.80,0),(.24,.70,0)],.010,8,(.85,.70,.38),k=4);T(m,'brass',[(-.24,.22,0),(.24,.22,0)],.008,7,(.85,.70,.38))
    for i in range(4):
        z=-.10+.067*i;C=((.12,.13,.13),TQ7,(.12,.13,.13),YL7)[i];b0(m,'gloss',.56,.40,.012,0,.47,z,C,r=.006);T(m,'gloss',[(np.sign(np.cos(t))*abs(np.cos(t))**.35*.28,.47+np.sign(np.sin(t))*abs(np.sin(t))**.35*.20,z+.004) for t in np.linspace(0,2*pi,33)],.009,6,C)
    g=rnd(4);z=-.10+.067*3+.007
    for i in range(9):a=i*2*pi/9;[S(m,'gloss',.024,(.11*np.cos(a)+.018*np.cos(b),.47+.08*np.sin(a)+.018*np.sin(b),z),((.90,.38,.34),(.96,.94,.90),(.30,.58,.56))[i%3],n=8) for b in np.arange(4)*pi/2] if i%2==0 else S(m,'gloss',.018,(.11*np.cos(a),.47+.08*np.sin(a),z),(.22,.45,.25),n=8)
    return m
def slbar():   # a knotty pine bar with a padded front, a brass foot rail, two stools, glasses and a bowl of pretzels
    m=M();w=1.75;[b0(m,'oak',w/14-.004,.98,.03,-w/2+(i+.5)*w/14,.53,.20,PN7 if i%3 else (.92,.68,.44),r=.004) for i in range(14)]
    g=rnd(5);[cZ(m,'oak',g.uniform(.008,.016),.003,g.uniform(-w/2+.05,w/2-.05),g.uniform(.15,.95),.2145,(.42,.24,.12),n=10) for i in range(26)]
    [b0(m,'oak',.03,1.0,.50,s*(w/2-.015),.50,-.04,PN7,r=.004) for s in(-1,1)];[b0(m,'oak',w-.06,.025,.40,0,y,-.06,PN7,r=.003) for y in(.10,.42,.72)];b0(m,'lamin',w+.10,.045,.62,0,1.045,0,(.14,.14,.15),r=.012);BW(m,'leather',w+.10,.10,.09,(0,1.04,.335),RD7,r=.04,puff=.004,seg=.2);cX(m,'brass',.018,w-.10,0,.16,.36,(.85,.70,.38),n=14);[T(m,'brass',[(x,.16,.36),(x,.16,.21)],.011,8,(.85,.70,.38)) for x in(-.7,0,.7)]
    for x in(-.42,.42):cY(m,'steel',.19,.02,x,0,.76,CH7,n=26);cY(m,'steel',.024,.66,x,.02,.76,CH7,n=14);ring(m,'steel',.14,.009,(x,.24,.76),CH7,n=28,q=7);cY(m,'steel',.195,.05,x,.68,.76,CH7,n=30);L(m,'leather',[(0,.73),(.17,.73),(.195,.75),(.19,.785),(.12,.805),(0,.81)],(x,0,.76),RD7,n=30)
    for x,z in((-.62,-.05),(-.52,-.12),(-.55,.05)):L(m,'clear',[(0,.0),(.03,0),(.032,.10),(.029,.10),(.027,.008),(0,.008)],(x,1.068,z),(1,1,1),n=18)
    L(m,'oak',[(0,0),(.06,0),(.10,.05),(.105,.07),(.095,.07),(.055,.012),(0,.012)],(.05,1.068,.02),(.62,.40,.24),n=26);[ring(m,'oak',.017,.0045,(.05+.05*np.cos(i*2.4)*(.3+.07*i),1.115+.008*(i%3),.02+.05*np.sin(i*2.4)*(.3+.07*i)),(.62,.32,.12),n=12,q=5,rx=.5*i) for i in range(9)]
    cY(m,'steel',.055,.16,.52,1.068,-.05,CH7,n=22);L(m,'steel',[(.055,1.228),(.05,1.25),(.028,1.275),(.022,1.30),(0,1.305)],(.52,0,-.05),CH7,n=22)
    for i,(x,C) in enumerate(((-.5,(.86,.36,.16)),(-.36,(.95,.80,.30)),(-.22,(.30,.52,.24)))):L(m,'clear',[(0,0),(.034,0),(.036,.02),(.036,.14),(.014,.20),(.012,.25),(0,.25)],(x,.735,-.08),C,n=16)
    return m
def sltlm():   # a lamp to set on the television: a big china leaf with light behind it
    m=M();C=(.12,.30,.24);b0(m,'ceramic',.30,.03,.10,0,.015,0,C,r=.012);o=M()
    leaf(o,(0,0,0),0,1.45,.30,.20,(.20,.46,.36),.25,'oval',9,.18,mat='ceramic');leaf(o,(-.05,0,.012),-.9,1.05,.24,.13,(.86,.48,.40),.35,'oval',8,.18,mat='ceramic');leaf(o,(.05,0,.012),.9,1.05,.24,.13,(.20,.46,.36),.35,'oval',8,.18,mat='ceramic');m.merge(o,(0,.025,.02));S(m,'glow',.045,(0,.09,-.035),(1,.88,.62),sy=1.3,n=16);return m
def sldry():   # a hair dryer hood on a chrome stand
    m=M();[T(m,'steel',[(0,.10,0),(np.cos(a)*.24,.035,np.sin(a)*.24)],.012,8,CH7) or S(m,'black',.026,(np.cos(a)*.24,.026,np.sin(a)*.24),DK7,n=12) for a in np.arange(5)*2*pi/5+.3];cY(m,'steel',.016,1.22,0,.08,0,CH7,n=14);cY(m,'black',.026,.05,0,.95,0,DK7,n=16);T(m,'steel',[(0,1.28,0),(0,1.34,.02),(0,1.36,.10)],.016,10,CH7,k=3)
    n=28;V=[(.0,.17),(.07,.165),(.13,.135),(.17,.08),(.185,0),(.185,-.08),(.178,-.08),(.176,0),(.16,.072),(.12,.125),(.0,.158)];o=M();L(o,'gloss',[(r,y) for r,y in V[::-1]],(0,0,0),(.93,.70,.68),n=n);[ring(o,'steel',.187,.004,(0,y,0),CH7,n=36,q=6) for y in(-.075,-.03)];m.merge(o,(0,1.36,.24),rx=.22);b0(m,'gloss',.12,.10,.10,0,1.40,.045,(.93,.70,.68),r=.03);cX(m,'black',.018,.02,.068,1.40,.045,DK7,n=16);return m
def sltrn():   # a train running round a town on a green table
    m=M();w,d,h=1.75,1.10,.72;b0(m,'oak',w,.10,d,0,h-.05,0,PN7,r=.006);b0(m,'wool',w-.06,.012,d-.06,0,h+.004,0,(.24,.42,.18),r=.002);[b0(m,'oak',.07,h-.10,.07,sx*(w/2-.07),(h-.10)/2,sz*(d/2-.07),PN7) for sx in(-1,1) for sz in(-1,1)];y=h+.012
    R=[(np.sign(np.cos(t))*abs(np.cos(t))**.62*.72,np.sign(np.sin(t))*abs(np.sin(t))**.62*.40) for t in np.linspace(0,2*pi,73)]
    for k in(-.018,.018):T(m,'steel',[(x*(1+k/.72),y+.010,z*(1+k/.40)) for x,z in R],.0028,5,CH7)
    for i in range(0,72,1):(x,z),(x2,z2)=R[i],R[i+1];(lambda o:(pb9(o,'oak',.009,.005,.060,0,0,0,(.30,.20,.13)),m.merge(o,(x,y+.004,z),-np.arctan2(z2-z,x2-x))))(M())
    def car(i,C,l=.12,eng=0):
        (x,z),(x2,z2)=R[i],R[i+1];o=M();b0(o,'black',l,.012,.034,0,.018,0,DK7);[cZ(o,'black',.009,.006,q*l*.32,.010,s*.017-.003,DK7,n=10) for q in(-1,1) for s in(-1,1)]
        if eng:cX(o,'gloss',.017,l*.72,l*.10,.044,0,C,n=16);b0(o,'gloss',l*.30,.050,.040,-l*.33,.050,0,C,r=.003);b0(o,'gloss',l*.36,.005,.046,-l*.33,.077,0,DK7);cY(o,'black',.006,.026,l*.34,.056,0,DK7,n=10);S(o,'brass',.008,(l*.10,.063,0),(.85,.70,.38),n=8)
        else:b0(o,'gloss',l,.045,.040,0,.048,0,C,r=.004)
        m.merge(o,(x,y+.008,z),-np.arctan2(z2-z,x2-x))
    car(47,(.12,.13,.14),.14,1);car(44,(.55,.10,.08));car(41,(.90,.68,.20));car(38,(.16,.34,.42));car(35,(.55,.10,.08),.09)
    for x,z,W,H,D,C,rf in((-.28,-.08,.16,.09,.12,(.90,.86,.76),(.45,.16,.12)),(-.02,-.14,.13,.12,.11,(.55,.70,.72),(.20,.22,.24)),(.24,-.05,.18,.08,.12,(.86,.62,.50),(.30,.22,.18)),(-.10,.14,.12,.07,.10,(.92,.90,.86),(.20,.34,.26))):
        b0(m,'gloss',W,H,D,x,y+H/2,z,C,r=.002);o=M();upr(o,'gloss',[(-D/2-.012,0),(D/2+.012,0),(0,.055)],-W/2-.01,W+.02,rf,r=.001);m.merge(o,(x,y+H,z),ry=pi/2);[pb9(m,'gloss',.016,.020,.003,x+q*W*.28,y+H*.5,z+D/2+.001,(.12,.16,.20)) for q in(-1,1)];pb9(m,'gloss',.016,.034,.003,x,y+.017,z+D/2+.001,(.30,.14,.10))
    L(m,"wool",[(.20,0),(.17,.05),(.12,.12),(.05,.17),(0,.18)],(.44,y,.02),(.28,.44,.22),n=22);L(m,"white",[(.066,.158),(.045,.176),(0,.185)],(.44,y,.02),WH7,n=18)
    for x,z in((-.50,-.10),(-.44,.08),(-.56,.04),(.12,.18),(.18,.12),(-.36,-.20),(.08,-.22)):cY(m,'oak',.004,.03,x,y,z,(.35,.24,.16),n=6);cY(m,'leafm',.026,.07,x,y+.025,z,(.16,.34,.16),r2=.002,n=10)
    b0(m,'gloss',.14,.05,.09,-.76,h+.03,.46,(.10,.10,.11),r=.012);cY(m,'brass',.006,.02,-.76,h+.055,.46,(.85,.70,.38),n=8);T(m,'brass',[(-.76,h+.07,.46),(-.73,h+.075,.485)],.004,6,(.85,.70,.38));return m
def slpld():   # a planter with poles up to the ceiling, between the front door and the living room
    m=M();w,H=1.10,2.56;b0(m,'oak',w,.62,.30,0,.31,0,BL7,r=.008);b0(m,'soil',w-.06,.02,.24,0,.60,0,(.5,.4,.3));b0(m,'oak',w+.02,.03,.32,0,2.545,0,BL7,r=.004);[cY(m,'brass',.013,H-.62,-.46+.115*i,.61,0,(.85,.70,.38),n=12) for i in range(9)]
    for x,y,C in((-.28,1.35,TQ7),(.18,1.75,RD7),(.06,1.12,YL7)):b0(m,'gloss',.225,.02,.17,x,y,0,C,r=.004);b0(m,'gloss',.225,.05,.006,x,y+.03,.085,C,r=.002)
    g=rnd(9)
    for i in range(16):b=(-.46+.92*i/15,.60,g.uniform(-.05,.05));[leaf(m,b,g.uniform(0,2*pi),1.25,g.uniform(.20,.36),.05,(.24,.46,.22) if i%2 else (.40,.55,.26),.5,'lance',5,.25,ns=2) for _ in range(3)]
    cY(m,'ceramic',.05,.08,.18,1.76,0,WH7,n=18);[leaf(m,(.18,1.84,0),a,.6,.16,.05,(.24,.46,.22),1.3,'oval',5,.2,ns=2) for a in np.arange(7)*.9];return m
def slprj():   # a slide projector on a folding stand
    m=M()
    for s in(-1,1):T(m,'steel',[(s*.22,0,-.20),(s*.22,.88,.18)],.010,8,CH7);T(m,'steel',[(s*.20,0,.20),(s*.20,.88,-.18)],.010,8,CH7)
    T(m,'steel',[(-.22,.10,-.157),(.22,.10,-.157)],.007,7,CH7);b0(m,'oak',.50,.022,.44,0,.891,0,BL7,r=.004);b0(m,'gloss',.20,.13,.30,-.03,.99,-.02,(.34,.42,.40),r=.025);b0(m,'steel',.16,.012,.26,-.03,1.06,-.02,CH7);cZ(m,'steel',.040,.09,-.03,.99,.13,CH7,n=24);cZ(m,'clear',.034,.005,-.03,.99,.217,(.8,.86,1),n=22);[b0(m,'black',.004,.05,.12,.071,.99,-.08+.0*i,DK7) for i in range(1)];[b0(m,'black',.003,.012,.14,-.131,.96+.022*i,-.04,DK7) for i in range(4)]
    b0(m,'gloss',.05,.055,.34,.12,.935,0,(.62,.62,.60),r=.004);[b0(m,'white',.046,.046,.0035,.12,.952,-.15+.012*i,WH7) for i in range(25)];return m
def slscn():   # a screen that pulls up out of its tube
    m=M();[T(m,'steel',[(0,.42,-.03),(np.cos(a)*.42,.012,np.sin(a)*.42)],.010,8,CH7) or cY(m,'black',.014,.012,np.cos(a)*.42,0,np.sin(a)*.42,DK7,n=10) for a in(-pi/2,pi/6,5*pi/6)];cY(m,'steel',.013,1.72,0,.30,-.03,CH7,n=12);cX(m,'gloss',.035,1.36,0,.72,0,(.36,.44,.46),n=18);[cX(m,'black',.037,.03,s*.68,.72,0,DK7,n=18) for s in(-1,1)];b0(m,'black',1.27,1.27,.004,0,1.37,0,DK7);b0(m,'white',1.20,1.20,.004,0,1.38,.003,(1.0,1.0,1.0));cX(m,'steel',.012,1.30,0,2.01,0,CH7,n=10);return m
def slcrd():   # a card table with a game laid out, four folding chairs
    m=M();h=.70;b0(m,'leather',.84,.03,.84,0,h-.015,0,(.16,.30,.24),r=.010);[b0(m,'oak',.86,.032,.025,0,h-.016,s*.42,(.5,.36,.24)) for s in(-1,1)];[b0(m,'oak',.025,.032,.86,s*.42,h-.016,0,(.5,.36,.24)) for s in(-1,1)];[T(m,'oak',[(sx*.37,h-.03,sz*.37),(sx*.39,0,sz*.39)],.016,8,(.5,.36,.24)) for sx in(-1,1) for sz in(-1,1)]
    g=rnd(6)
    for a in range(4):
        o=M()
        for i in range(9):q=M();b0(q,'white',.056,.0012,.086,0,0,0,WH7,r=.003);pb9(q,'gloss',.044,.0004,.074,0,.0009,0,((.55,.10,.10),(.10,.20,.40))[a%2]);o.merge(q,((i-4)*.016,h+.002+.0006*i,.30-.0009*(i-4)**2),-(i-4)*.07)
        s=M();[T(s,'steel',[(x*.21,0,.92),(x*.20,.44,.70),(x*.19,.80,.98)],.011,8,(.30,.31,.33),k=2) for x in(-1,1)];[T(s,'steel',[(x*.21,0,.60),(x*.20,.44,.92)],.011,8,(.30,.31,.33)) for x in(-1,1)];BW(s,'leather',.40,.045,.38,(0,.455,.78),(.72,.66,.54),r=.02,puff=.012,seg=.12);t=M();BW(t,'leather',.38,.18,.03,(0,0,0),(.72,.66,.54),r=.012,puff=.008,seg=.12);s.merge(t,(0,.74,.945),rx=.22);o.merge(s);m.merge(o,(0,0,0),a*pi/2)
    for i in range(6):q=M();b0(q,'white',.056,.0014,.086,0,0,0,WH7,r=.003);m.merge(q,(.05,h+.002+.0012*i,0),g.uniform(-.1,.1))
    q=M();b0(q,'white',.056,.0014,.086,0,0,0,WH7,r=.003);[pb9(q,'gloss',.010,.0004,.012,x,.0010,z,(.70,.08,.08)) for x,z in((-.012,-.02),(.012,-.02),(-.012,.02),(.012,.02))];m.merge(q,(-.05,h+.002,.01),.2);return m
def slbwl():   # a bowling ball, two pins, a trophy, a pair of shoes
    m=M();S(m,'gloss',.108,(0,.114,0),(.12,.05,.20),n=30);ring(m,'black',.05,.010,(0,.010,0),DK7,n=24,q=6);[cy(m,'black',.012,.004,(.02*np.cos(a),.2185-.002,.02*np.sin(a)+.01),DK7,n=10) for a in(.2,2.0,4.2)]
    for x,z in((-.24,-.05),(-.15,-.15)):L(m,'gloss',[(0,0),(.028,0),(.034,.03),(.058,.115),(.055,.16),(.030,.235),(.023,.265),(.030,.315),(.026,.355),(.012,.378),(0,.381)],(x,0,z),(.96,.95,.91),n=24);[ring(m,'gloss',.0275,.0035,(x,y,z),RD7,n=22,q=6) for y in(.247,.262)]
    b0(m,'gloss',.12,.05,.12,.24,.025,-.08,DK7,r=.004);b0(m,'oak',.09,.06,.09,.24,.08,-.08,(.42,.26,.16),r=.004);L(m,'brass',[(0,.11),(.03,.11),(.012,.13),(.012,.17),(.045,.22),(.055,.29),(.050,.29),(.040,.225),(0,.19)],(.24,0,-.08),(.90,.74,.38),n=24);[T(m,'brass',[(.24+s*.052,.275,-.08),(.24+s*.095,.27,-.08),(.24+s*.085,.225,-.08),(.24+s*.044,.215,-.08)],.005,6,(.90,.74,.38),k=3) for s in(-1,1)]
    for x in(.12,.225):b0(m,'black',.075,.014,.25,x,.007,.14,(.35,.22,.14),r=.006);BW(m,'leather',.074,.05,.12,(x,.036,.20),RD7,r=.022,seg=.03);BW(m,'leather',.072,.075,.13,(x,.048,.085),(.86,.80,.66),r=.020,seg=.03);b0(m,'black',.045,.006,.07,x,.087,.075,DK7,r=.002);[b0(m,'white',.045,.004,.005,x,.080-.008*i,.135+.017*i,WH7) for i in range(3)]
    return m
def slrec():   # a small record player that closes like a suitcase
    m=M();C,D7=TQ7,WH7;b0(m,'leather',.36,.12,.34,0,.06,0,C,r=.014);b0(m,'leather',.345,.012,.325,0,.120,0,D7,r=.004);cY(m,'black',.115,.010,-.035,.126,.0,DK7,n=36);cY(m,'gloss',.088,.004,-.035,.136,.0,(.06,.06,.065),n=34);cY(m,'gloss',.042,.002,-.035,.140,0,(.86,.42,.20),n=24);cY(m,'gloss',.018,.012,-.035,.138,0,DK7,n=16)
    cY(m,'gloss',.018,.03,.135,.126,-.10,D7,n=16);T(m,'gloss',[(.135,.152,-.10),(.125,.152,.02),(.060,.148,.055)],.007,8,D7,k=2);[cY(m,'gloss',.014,.014,.14,.126,.06+.05*i,(.85,.70,.38),n=14) for i in range(2)]
    o=M();b0(o,'leather',.36,.34,.055,0,.17,0,C,r=.014);b0(o,'leather',.32,.30,.006,0,.17,.028,D7,r=.003);m.merge(o,(0,.115,-.20),rx=-.22);b0(m,'brass',.05,.03,.008,0,.075,.172,(.85,.70,.38),r=.003);return m
_x='1950s fifties split level retro atomic';_s='Fifties'
add12(_s,'Bathroom',[('sl_tub','Pink bathtub with a ribbed front','bath pastel '+_x,sltub),('sl_van','Two pink sinks on chrome legs','vanity double basin pastel '+_x,slvan),('sl_dry','Hair dryer hood on a stand','salon curlers '+_x,sldry)])
add12(_s,'Tables',[('sl_din','Chrome table with little boomerangs','dinette laminate kitchen '+_x,sldin),('sl_trs','Four TV trays on a stand','folding dinner television '+_x,sltrs),('sl_crd','Card table and four folding chairs','game bridge cards '+_x,slcrd)])
add12(_s,'Seating',[('sl_chr','Chrome chair with vinyl cushions','dinette kitchen diner '+_x,slchr),('sl_sof','Sofa under plastic covers','couch clear slipcover living '+_x,slsof),('sl_bar','Knotty pine bar with two stools','basement drinks '+_x,slbar)])
add12(_s,'Kitchen',[('sl_bas','Yellow steel cabinet','base counter drawer metal '+_x,slbas),('sl_bs2','Wide yellow steel cabinet','base counter drawers metal '+_x,lambda:slbas(.90)),('sl_snk','Steel cabinet with two sinks','kitchen sink enamel '+_x,slsnk),('sl_ckt','Cooktop set in a counter','stove burners coil copper '+_x,slckt),('sl_ovn','Oven set in the wall','built-in copper cabinet '+_x,slovn)])
add12(_s,'Kitchen',[('sl_upr','Yellow steel wall cabinet','upper cupboard metal '+_x,slupr),('sl_hod','Copper hood with a scalloped edge','range vent fan '+_x,slhod)],'w')
add12(_s,'Electronics',[('sl_tv','Television on legs with rabbit ears','console tv set blond wood '+_x,sltv),('sl_prj','Slide projector on a stand','photos vacation pictures '+_x,slprj),('sl_scn','Pull-up movie screen','slides film tripod '+_x,slscn)])
add12(_s,'Lamps',[('sl_tlm','Television lamp with china leaves','mood light ceramic '+_x,sltlm)])
add12(_s,'Kids',[('sl_trn','Train table with a little town','model railroad toy '+_x,sltrn)])
add12(_s,'Storage',[('sl_pld','Planter with poles to the ceiling','room divider shelves entry '+_x,slpld)])
add12(_s,'Outdoor sports',[('sl_bwl','Bowling ball, pins and a trophy','shoes league '+_x,slbwl)])
add12(_s,'Music',[('sl_rec','Record player in a case','portable phonograph singles '+_x,slrec)])
LAMP.update(sl_tlm=(.09,.35));KM67={};KIT2+=KIT12[K67:]
