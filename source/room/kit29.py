"""Made for the Greek Revival house of 1838 (runs in kit2's namespace, after kit28): dark mahogany, turned columns with gilded ends, sabre legs, scroll arms, lyres and paw feet, and the plain painted things of the kitchen. All our own drawing."""
MAH=(.40,.165,.10);GLT=(.86,.66,.34);PNT=(.93,.92,.88);IRO=(.055,.05,.05);WMR=(.95,.94,.92);SLV=(.86,.87,.88)
FB9=['#7d2f3a','#2f5d4a','#c9a24a','#26344a','#d9c9a8','#5a3a5a','#8fa3b0'];WD9=['#ffffff','#e0bd92','#5f4034','#2f2a27'];PT9=['#7f9a86','#8f3b30','#3f5a6a','#d9c9a0','#efe9da','#3a3a36'];CR9=['#ffffff','#a9bccb','#c9a48f','#8fa08a']
def col9(m,x,z,y0,y1,r=.035,mat='oak',C=MAH,g=True,n=20):   # a smooth column with gilded rings at foot and head
    L(m,mat,[(0,y0),(r*1.02,y0),(r,y0+(y1-y0)*.35),(r*.84,y1),(0,y1)],(x,0,z),C,n)
    if g:[L(m,'brass',[(0,y),(r*1.25,y),(r*1.32,y+.012),(r*1.12,y+.022),(r*1.18,y+.034),(0,y+.034)],(x,0,z),GLT,n) for y in(y0,y1-.034)]
def paw9(m,x,z,h=.09,w=.07,C=MAH,mat='oak',q=1):   # a carved animal's foot
    L(m,mat,[(0,.02),(w*.42,.02),(w*.38,h*.6),(w*.52,h),(0,h)],(x,0,z),C,14);[S(m,mat,w*.20,(x+i*w*.27,w*.17,z+q*w*.36),C,sy=.85,n=10) for i in(-1,0,1)];S(m,mat,w*.42,(x,w*.24,z),C,sy=.55,n=12)
def knob9(m,x,y,z,r=.015,mat='brass',C=GLT):L(m,mat,[(0,0),(r*.5,0),(r*.45,r*.7),(r,r*1.2),(r*.8,r*1.75),(0,r*1.9)],(x,y,z),C,14,rx=pi/2)
def lion9(m,x,y,z,r=.022):   # round plate with a ring hanging from it
    cy(m,'brass',r,.006,(0,0,0),GLT,n=20) if False else None;o=M();cy(o,'brass',r,.007,(0,0,0),GLT,n=20);m.merge(o,(x,y,z),rx=pi/2);S(m,'brass',r*.35,(x,y+r*.3,z+.009),GLT,n=10);ring(m,'brass',r*.72,.0028,(x,y-r*.75,z+.012),GLT,n=20,rx=pi/2,q=6)
def sab9(m,x,z,h,q,C=MAH,mat='oak',w=.042):limb(m,mat,[(x,h,z),(x,h*.62,z+q*.030),(x,h*.28,z+q*.085),(x,.004,z+q*.165)],[w*1.15,w,w*.85,w*.8],[w*1.2,w,w*.8,w*.7],C,up=(1,0,0),k=6)
def lyre9(m,x,y,z,w,h,C=GLT,mat='brass',t=.022):   # a lyre: two curved arms, strings, a bar
    for s in(-1,1):limb(m,mat,[(x+s*.02,y,z),(x+s*w*.48,y+h*.22,z),(x+s*w*.30,y+h*.58,z),(x+s*w*.34,y+h*.82,z),(x+s*w*.50,y+h*.98,z),(x+s*w*.40,y+h*1.03,z)],[t*1.4,t*1.5,t,t*.9,t,t*.5],t*.9,C,k=7);S(m,mat,t*.8,(x+s*w*.43,y+h*.97,z),C,n=12)
    BW(m,mat,w*.80,t*.8,t*.8,(x,y+h*.84,z),C,r=.003);[T(m,'brass',[(x+i*w*.075,y+h*.10,z),(x+i*w*.075,y+h*.84,z)],.0016,5,GLT) for i in range(-2,3)]
def gl9(m,x,y,z,w,h,C=(.80,.88,.90)):BW(m,'clear',w,h,.004,(x,y,z),C,r=.001)
def flame9(m,x,y,z,s=1):S(m,'glow',.010*s,(x,y+.014*s,z),(1,.86,.55),sy=1.7,n=10)
def candle9(m,x,y,z,h=.12,r=.010):cy(m,'ceramic',r,h,(x,y,z),(1,.97,.88),n=12);flame9(m,x,y+h,z)
# ---------- seats
def grsof(w=2.10):   # sofa with rolled arms, a scrolled back rail and paw feet
    m=M();D=.70;h=.34;X=w/2
    BW(m,'oak',w-.18,.085,D-.04,(0,h-.03,0),MAH,r=.008,uvrot=True);BW(m,'brass',w-.22,.008,.004,(0,h-.03,D/2-.018),GLT,r=.001);cush(m,w-.30,.13,D-.10,(0,h+.065,.02),'velvet',puff=.022)
    for s in(-1,1):
        P=[(s*(X-.10),h-.02),(s*(X-.09),h+.18),(s*(X-.03),h+.36),(s*(X+.06),h+.42),(s*(X+.10),h+.35),(s*(X+.045),h+.31)]
        for z in(D/2-.03,-D/2+.04):limb(m,'oak',[(a,b,z) for a,b in P],[.10,.085,.075,.075,.065,.035],.06,MAH,k=7);disk8(m,'brass',.026,.010,(s*(X+.058),h+.365,z+(.032 if z>0 else -.042)),GLT,n=22,rx=pi/2)
        o=M();limb(o,'velvet',[(a-s*.012,b+.012,0) for a,b in P[:-1]],[.085,.08,.085,.10,.06],D-.13,k=6,sq=6,n=16);m.merge(o,(0,0,.005))
        for z,q in((D/2-.07,1),(-D/2+.09,-1)):paw9(m,s*(X-.20),z,h-.07,.095,q=q)
        limb(m,'oak',[(s*(X-.15),h-.08,D/2-.05),(s*(X-.27),h-.10,D/2-.05),(s*(X-.36),h-.07,D/2-.05)],[.10,.05,.012],.03,MAH,k=5)
    cush(m,w-.28,.44,.11,(0,h+.30,-D/2+.085),'velvet',puff=.02);q=[(-X+.04,h+.42),(-X+.18,h+.55),(-X*.45,h+.555),(0,h+.60),(X*.45,h+.555),(X-.18,h+.55),(X-.04,h+.42)];limb(m,'oak',[(a,b,-D/2+.05) for a,b in q],[.05,.085,.075,.10,.075,.085,.05],.055,MAH,k=8)
    BW(m,'oak',w-.22,.50,.02,(0,h+.24,-D/2+.02),MAH,r=.003);return m
def grcha(arm=0):   # side chair: legs like sabres, back posts that sweep up into a broad curved rail
    m=M();h=.45;w=.47;d=.43
    for s in(-1,1):
        sab9(m,s*(w/2-.03),d/2-.03,h-.03,1);limb(m,'oak',[(s*(w/2-.045),.004,-d/2-.12),(s*(w/2-.04),h*.45,-d/2-.02),(s*(w/2-.035),h-.02,-d/2+.03),(s*(w/2-.03),h+.22,-d/2-.02),(s*(w/2-.03),h+.40,-d/2-.10)],[.036,.040,.045,.040,.034],[.030,.036,.05,.034,.024],MAH,up=(1,0,0),k=7)
        BW(m,'oak',.03,.06,d-.05,(s*(w/2-.028),h-.035,0),MAH,r=.005)
        if arm:limb(m,'oak',[(s*(w/2-.03),h+.24,-d/2-.02),(s*(w/2+.02),h+.235,.0),(s*(w/2+.02),h+.20,d/2-.09),(s*(w/2+.005),h+.10,d/2-.05),(s*(w/2-.02),h-.03,d/2-.07)],[.034,.036,.036,.034,.034],None,MAH,up=(1,0,0),k=7);S(m,'oak',.028,(s*(w/2+.02),h+.205,d/2-.09),MAH,n=12)
    BW(m,'oak',w-.05,.06,.03,(0,h-.035,d/2-.025),MAH,r=.005);cush(m,w-.05,.06,d-.05,(0,h+.02,0),'velvet',puff=.018)
    a=np.linspace(-.62,.62,13);R=.46;Q=[(R*np.sin(t),0,-d/2-.10+R*(1-np.cos(t))*-1+.05) for t in a];o=M();limb(o,'oak',Q,[.10]*5+[.135]*3+[.10]*5,.022,MAH,up=(0,0,1),k=0,sq=5);m.merge(o,(0,h+.385,.0))
    limb(m,'oak',[(-w/2+.04,h+.20,-d/2-.01),(0,h+.185,-d/2-.055),(w/2-.04,h+.20,-d/2-.01)],[.05,.075,.05],.018,MAH,k=6);S(m,'brass',.017,(0,h+.19,-d/2-.040),GLT,sy=1,n=12);return m
def grarm():return grcha(1)
def grrec():   # Grecian couch: one high scrolled end, half a back
    m=M();w,D,h=1.95,.66,.34;X=w/2;BW(m,'oak',w-.22,.085,D-.04,(0,h-.03,0),MAH,r=.008,uvrot=True);cush(m,w-.30,.13,D-.09,(0,h+.07,0),'velvet',puff=.02)
    for s,k in((-1,1.35),(1,.55)):
        P=[(s*(X-.12),h-.02),(s*(X-.10),h+.18*k),(s*(X-.03),h+.38*k),(s*(X+.07),h+.44*k),(s*(X+.11),h+.38*k),(s*(X+.05),h+.33*k)]
        for z in(D/2-.03,-D/2+.03):limb(m,'oak',[(a,b,z) for a,b in P],[.095,.08,.07,.07,.06,.03],.055,MAH,k=7)
        o=M();limb(o,'velvet',[(a-s*.012,b+.012,0) for a,b in P[:-1]],[.08,.08,.09,.10,.06],D-.11,k=6,sq=6,n=16);m.merge(o)
        for z,q in((D/2-.03,1),(-D/2+.03,-1)):limb(m,'oak',[(s*(X-.16),h-.04,z),(s*(X-.20),h*.52,z),(s*(X-.08),h*.22,z),(s*(X+.02),.03,z)],[.09,.075,.05,.045],.05,MAH,k=7);S(m,'brass',.024,(s*(X+.025),.026,z),GLT,n=12)
    q=[(-X+.03,h+.60),(-X*.62,h+.50),(-X*.25,h+.44),(X*.12,h+.28),(X*.30,h+.10)];limb(m,'oak',[(a,b,-D/2+.03) for a,b in q],[.06,.07,.06,.05,.04],.05,MAH,k=8);upr(m,'velvet',np.array([(-X+.10,h+.05),(X*.26,h+.05),(X*.10,h+.25),(-X*.27,h+.41),(-X*.62,h+.47),(-X+.08,h+.55)]),-D/2+.02,.06,(1,1,1),.02);o=M();cy(o,'velvet',.085,D-.16,(0,-(D-.16)/2,0),n=26);m.merge(o,(-X+.24,h+.20,0),rx=pi/2);return m
def grwin(w=.46,n=9):   # Windsor chair: a bent hoop full of thin spindles, a saddle seat, splayed turned legs
    m=M();h=.45;S0=wavy(w/2,.21,(),44,2.5);slab(m,'enamel',S0,h-.035,.035,(1,1,1),.012)
    P=[(-1.6,.0),(1,.10),(1.25,.20),(.85,.30),(1.5,.36),(.7,.42),(1.35,.62),(1.1,.80),(.8,1)];P[0]=(.6,0)
    for sx in(-1,1):
        for sz in(-1,1):
            o=M();L(o,'enamel',[(0,0)]+[(a*.013,b*.44) for a,b in P]+[(0,.44)],n=12);m.merge(o,(sx*(w/2-.03),0,sz*.19),rx=sz*-.20 if 0 else -sz*.17,rz=sx*.17)
    for s in(-1,1):T(m,'enamel',[(s*(w/2-.075),.17,-.155),(s*(w/2-.07),.17,0),(s*(w/2-.075),.17,.155)],.011,8)
    T(m,'enamel',[(-w/2+.07,.17,0),(w/2-.07,.17,0)],.011,8);a=np.linspace(0,pi,25);H=[(np.cos(t)*(w/2-.045),h+.02+.50*np.sin(t)**.62,-.12-.16*np.sin(t)**.62) for t in a];T(m,'enamel',H,.0115,8)
    for i in range(n):
        u=(i-(n-1)/2)/((n-1)/2)*.80;t=np.arccos(np.clip(u,-1,1));top=(u*(w/2-.045),h+.02+.50*np.sin(t)**.62,-.12-.16*np.sin(t)**.62);b=(u*(w/2-.12),h-.005,-.145-.02*(1-u*u));mid=tuple((np.array(top)*.35+np.array(b)*.65));T(m,'enamel',[b,mid,top],.0062,6)
    return m
def grwis():   # Windsor bench for the porch or hall
    m=M();w=1.45;h=.44;slab(m,'enamel',rr8(w,.42,.10),h-.035,.035,(1,1,1),.010,True)
    for x in(-w/2+.12,0,w/2-.12):
        for sz in(-1,1):o=M();L(o,'enamel',[(0,0),(.011,0),(.017,.09),(.012,.16),(.020,.20),(.014,.42),(0,.42)],n=12);m.merge(o,(x*1.06,0,sz*.19),rx=-sz*.16,rz=np.sign(x)*.10)
        T(m,'enamel',[(x*1.04,.17,-.16),(x*1.04,.17,.16)],.010,8)
    T(m,'enamel',[(-w/2+.10,.17,0),(w/2-.10,.17,0)],.010,8);BW(m,'enamel',w-.02,.075,.022,(0,h+.40,-.25),r=.008,seg=.1)
    for x in np.linspace(-w/2+.08,w/2-.08,17):T(m,'enamel',[(x,h-.01,-.16),(x,h+.38,-.245)],.0075,6)
    for s in(-1,1):T(m,'enamel',[(s*(w/2-.03),h-.01,-.16),(s*(w/2-.02),h+.40,-.25)],.013,8);limb(m,'enamel',[(s*(w/2-.02),h+.22,-.21),(s*(w/2+.01),h+.225,0),(s*(w/2+.02),h+.215,.17)],[.03,.04,.055],.018,(1,1,1),up=(0,1,0) if 0 else (1,0,0),k=5);[T(m,'enamel',[(s*(w/2-.05),h-.01,z),(s*(w/2+.005),h+.21,z+.01)],.0085,6) for z in(-.04,.12)]
    return m
def grroc():   # Boston rocker: a rolled seat, a tall spindle back with a painted crest
    m=M();h=.42;w=.52
    side8(m,[(-.24,h-.02),(-.20,h-.03),(.14,h-.035),(.24,h-.075),(.275,h-.055),(.25,h-.012),(.14,h+.004),(-.16,h+.004),(-.22,h+.035),(-.25,h+.03)],w,(1,1,1),'enamel')
    for s in(-1,1):
        limb(m,'enamel',[(s*.21,.06,-.52),(s*.21,.022,-.25),(s*.21,.016,.02),(s*.21,.035,.27),(s*.21,.085,.44)],[.028]*5,.034,up=(1,0,0),k=7)
        for z,z2 in((.17,.21),(-.17,-.24)):T(m,'enamel',[(s*.20,h-.03,z),(s*.21,.035,z2)],.017,10)
        T(m,'enamel',[(s*(w/2-.02),h,-.21),(s*(w/2-.02),h+.36,-.27),(s*(w/2-.03),h+.68,-.40)],.014,9,k=5);limb(m,'enamel',[(s*(w/2-.02),h+.24,-.245),(s*(w/2+.02),h+.255,-.06),(s*(w/2+.02),h+.215,.12),(s*(w/2+.02),h+.17,.20)],[.03,.045,.05,.05],.022,MAH,up=(1,0,0),k=6);T(m,'enamel',[(s*(w/2-.03),h-.02,.13),(s*(w/2+.02),h+.21,.13)],.013,8)
    T(m,'enamel',[(-.21,.17,.19),(.21,.17,.19)],.011,8);T(m,'enamel',[(-.21,.17,-.205),(.21,.17,-.205)],.011,8)
    for x in np.linspace(-.18,.18,7):T(m,'enamel',[(x,h,-.215),(x,h+.34,-.265),(x*1.02,h+.64,-.385)],.0065,6,k=4)
    q=[(-.27,.62),(-.24,.70),(-.13,.725),(0,.755),(.13,.725),(.24,.70),(.27,.62),(.20,.60),(0,.615),(-.20,.60)];o=M();upr(o,'enamel',np.array(q),0,.022,(1,1,1),.006)
    for x,y,r,c in((0,.685,.022,(.82,.62,.28)),(-.05,.68,.014,(.62,.20,.14)),(.05,.68,.014,(.62,.20,.14)),(-.10,.67,.010,(.82,.62,.28)),(.10,.67,.010,(.82,.62,.28))):S(o,'enamel',r,(x,y,.021),c,n=12) if 0 else disk8(o,'enamel',r,.002,(x,y,.022),c,n=18,rx=pi/2)
    m.merge(o,(0,h+.01,-.128),rx=-.36);return m
def grlad():   # ladder-back chair with a rush seat
    m=M();h=.44;w=.45
    for s in(-1,1):turn(m,'enamel',s*(w/2-.02),-.17,0,h+.60,.017,(1,1,1),[(.9,0),(1,.02),(1,.30),(1,.46),(.9,.97),(.5,.975),(1.15,.985),(.6,1)],12);turn(m,'enamel',s*(w/2-.02),.17,0,h+.03,.019,(1,1,1),[(.6,0),(1,.04),(1,.9),(.6,.92),(1.1,.96),(.5,1)],12)
    for y in(.12,.26):
        for s in(-1,1):T(m,'enamel',[(s*(w/2-.02),y,-.17),(s*(w/2-.02),y,.17)],.010,8)
        T(m,'enamel',[(-w/2+.02,y+.03,.17),(w/2-.02,y+.03,.17)],.010,8);T(m,'enamel',[(-w/2+.02,y,-.17),(w/2-.02,y,-.17)],.010,8)
    for i,y in enumerate((.17,.33,.49)):limb(m,'enamel',[(-w/2+.02,h+y,-.17),(0,h+y+.018,-.205),(w/2-.02,h+y,-.17)],[.05,.075,.05],.012,k=6)
    q=.195;c=np.array([0,h+.012,0]);K_=[(-w/2+.005,-q),(w/2-.005,-q),(w/2-.005,q),(-w/2+.005,q)]
    for i in range(4):   # rush: four fields of cords that meet in the middle
        a,b=np.array(K_[i]),np.array(K_[(i+1)%4])
        for j in range(9):t=(j+.5)/9;p,r=a*(1-t),b*(1-t);g=.92+.10*np.sin(j*2.1+i);T(m,'jute',[(p[0],h+.004+.012*t,p[1]),((p[0]+r[0])/2,h+.008+.012*t,(p[1]+r[1])/2),(r[0],h+.004+.012*t,r[1])],.0135,7,(1.0*g,.86*g,.60*g))
    return m
def grsto():   # stool on two crossed curves
    m=M();w=.52
    for z in(-.15,.15):
        for s in(-1,1):limb(m,'oak',[(-s*.25,.012,z),(-s*.17,.055,z),(0,.21,z),(s*.17,.36,z),(s*.25,.41,z)],[.04,.05,.055,.05,.045],.032,MAH,k=7)
        disk8(m,'brass',.030,.012,(0,.21,z+(.018 if z>0 else -.030)),GLT,n=24,rx=pi/2);[S(m,'brass',.020,(s*.255,.018,z),GLT,n=12) for s in(-1,1)]
    T(m,'oak',[(0,.21,-.15),(0,.21,.15)],.016,10,MAH);cush(m,w,.085,.40,(0,.435,0),'velvet',puff=.025);[BW(m,'oak',.035,.03,.36,(s*.235,.40,0),MAH,r=.006) for s in(-1,1)];return m
# ---------- tables
def grped(w=2.15,d=1.05,h=.745,k=2):   # dining table on turned pedestals with sweeping legs
    m=M();slab(m,'oak',rr8(w,d,.10 if k==2 else d/2-.01),h-.026,.026,MAH,.010,True);slab(m,'oak',rr8(w-.12,d-.12,.08 if k==2 else d/2-.07),h-.075,.05,MAH,.004)
    for x in((-w*.27,w*.27) if k==2 else (0,)):
        L(m,'oak',[(0,.19),(.055,.19),(.062,.22),(.045,.25),(.075,.33),(.082,.40),(.055,.46),(.042,.50),(.050,.60),(.075,h-.075),(0,h-.075)],(x,0,0),MAH,28);L(m,'brass',[(0,.238),(.050,.238),(.050,.250),(0,.250)],(x,0,0),GLT,24)
        for i in range(4 if k==2 else 3):
            a=pi/4+i*pi/2 if k==2 else pi/2+i*2.0944;c,s=np.cos(a),np.sin(a);R=.44 if k==2 else .42;limb(m,'oak',[(x+.03*c,.29,.03*s),(x+.17*c,.27,.17*s),(x+.31*c,.13,.31*s),(x+R*c,.045,R*s)],[.055,.045,.040,.036],[.07,.065,.045,.034],MAH,up=(-s,0,c),k=7);o=M();cy(o,'brass',.019,.04,(0,0,0),GLT,n=14);m.merge(o,(x+(R-.01)*c,.03,(R-.01)*s));o=M();cy(o,'brass',.022,.016,(0,-.008,0),GLT,n=16);m.merge(o,(x+(R+.02)*c,.022,(R+.02)*s),rx=pi/2,ry=-a+pi/2) if 0 else S(m,'brass',.021,(x+(R+.02)*c,.021,(R+.02)*s),GLT,n=12)
    return m
def grrnd():return grped(1.05,1.05,.745,1)
def grcen():   # center table: white marble on three scrolls and a three-sided foot
    m=M();h=.74;R=.46;L(m,'marbt',[(0,h-.026),(R-.01,h-.026),(R,h-.018),(R,h-.006),(R-.008,h),(0,h)],n=64);L(m,'oak',[(0,h-.095),(R-.06,h-.095),(R-.05,h-.028),(0,h-.028)],C=MAH,n=56);ring(m,'brass',R-.052,.005,(0,h-.088,0),GLT,n=56)
    for i in range(3):
        a=pi/2+i*2.0944;c,s=np.cos(a),np.sin(a);f=lambda r,y:(r*c,y,r*s);limb(m,'oak',[f(.30,.11),f(.24,.15),f(.16,.26),f(.17,.42),f(.29,.56),f(.35,.62),f(.31,.66),f(.27,.63)],[.06,.075,.075,.075,.075,.065,.05,.03],[.06,.085,.075,.07,.075,.065,.045,.03],MAH,up=(-s,0,c),k=7);paw9(m,.33*c,.33*s,.075,.085)
    q=[(.36*np.cos(t)*(1-.24*np.cos(3*(t-pi/2)+pi)*1.0)*.88,.36*np.sin(t)*(1-.24*np.cos(3*(t-pi/2)+pi))*.88) for t in np.linspace(0,2*pi,61)[:-1]];slab(m,'oak',np.array(q),.062,.045,MAH,.008);L(m,'oak',[(0,.105),(.075,.105),(.055,.14),(.03,.18),(.045,.21),(0,.24)],C=MAH,n=24);return m
def grpem():   # drop-leaf table, one leaf hanging
    m=M();h=.72;w=.84;BW(m,'oak',w,.020,.50,(0,h-.01,0),MAH,r=.005,uvrot=True);q=lambda W,D:np.array([(-W/2,0),(W/2,0),*[(W/2-.10+.10*np.cos(a),D-.10+.10*np.sin(a)) for a in np.linspace(0,pi/2,6)],*[(-W/2+.10+.10*np.cos(a),D-.10+.10*np.sin(a)) for a in np.linspace(pi/2,pi,6)]])
    slab(m,'oak',q(w,.26)+[0,.252],h-.020,.020,MAH,.004,True);o=M();slab(o,'oak',q(w,.26),0,.018,MAH,.004,True);m.merge(o,(0,h-.012,-.258),rx=pi/2,ry=0) if 0 else upr(m,'oak',np.array([(x,h-.016-y) for x,y in q(w,.26)]),-.270,.018,MAH,.004)
    BW(m,'oak',w-.12,.12,.44,(0,h-.08,0),MAH,r=.004);BW(m,'black',.012,.10,.36,(w/2-.0615,h-.08,0),r=.001) if 0 else None;[knob9(m,0,h-.08,0) for _ in()];o=M();knob9(o,0,0,0,.013);m.merge(o,(w/2-.06,h-.08,0),ry=pi/2)
    for sx in(-1,1):
        for sz in(-1,1):turn(m,'oak',sx*(w/2-.085),sz*.195,0,h-.13,.024,MAH,[(.5,0),(.6,.04),(.95,.10),(.55,.14),(.6,.18),(.95,.80),(.65,.84),(1.05,.89),(1.05,1)],16)
    return m
def grpie(w=1.05,h=.90,d=.46):   # pier table: marble top, white columns in front, looking glass behind to show the carpet
    m=M();BW(m,'marbt',w,.024,d,(0,h-.012,0),r=.006);BW(m,'oak',w-.05,.10,d-.03,(0,h-.075,-.0),MAH,r=.004,uvrot=True);BW(m,'brass',w-.18,.030,.004,(0,h-.075,d/2-.013),GLT,r=.001);BW(m,'oak',w-.04,.055,d-.03,(0,.085,0),MAH,r=.006,uvrot=True)
    for s in(-1,1):col9(m,s*(w/2-.085),d/2-.075,.112,h-.125,.036,'marbt',(1,1,1));BW(m,'oak',.08,h-.24,.03,(s*(w/2-.07),h/2,-d/2+.03),MAH,r=.003);paw9(m,s*(w/2-.09),d/2-.075,.062,.085);paw9(m,s*(w/2-.09),-d/2+.07,.062,.07)
    BW(m,'mirror',w-.22,h-.25,.006,(0,h/2-.005,-d/2+.030),r=.001);BW(m,'oak',w-.16,h-.24,.010,(0,h/2,-d/2+.018),MAH,r=.001);return m
def grsew():   # work table: two small drawers over a lyre
    m=M();h=.74;BW(m,'oak',.54,.022,.40,(0,h-.011,0),MAH,r=.006,uvrot=True);BW(m,'oak',.48,.22,.35,(0,h-.132,0),MAH,r=.004,uvrot=True);[(BW(m,'gloss',.44,.003,.004,(0,y,.176),IRO,r=.0005),) for y in(h-.135,)];[knob9(m,s*.13,y,.174,.012,'ceramic',(.96,.94,.88)) for s in(-1,1) for y in(h-.08,h-.19)]
    lyre9(m,0,.18,0,.30,.30,MAH,'oak',.030);BW(m,'oak',.34,.03,.26,(0,h-.255,0),MAH,r=.005) if 0 else BW(m,'oak',.30,.045,.10,(0,.485,0),MAH,r=.008);BW(m,'oak',.30,.035,.22,(0,.165,0),MAH,r=.010)
    for sx in(-1,1):
        for sz in(-1,1):limb(m,'oak',[(sx*.10,.165,sz*.07),(sx*.18,.14,sz*.13),(sx*.25,.03,sz*.18)],[.045,.038,.032],[.045,.036,.028],MAH,up=(sz,0,-sx),k=6);S(m,'brass',.019,(sx*.262,.020,sz*.188),GLT,n=10)
    return m
def grcdl():   # candle stand
    m=M();h=.70;slab(m,'oak',np.array([(-.17,-.23),(.17,-.23),(.23,-.17),(.23,.17),(.17,.23),(-.17,.23),(-.23,.17),(-.23,-.17)]),h-.018,.018,MAH,.005,True);L(m,'oak',[(0,.14),(.030,.14),(.036,.18),(.020,.22),(.040,.30),(.024,.38),(.018,.55),(.030,h-.04),(.05,h-.02),(0,h-.02)],C=MAH,n=20)
    for i in range(3):a=pi/2+i*2.0944;c,s=np.cos(a),np.sin(a);limb(m,'oak',[(.02*c,.20,.02*s),(.11*c,.19,.11*s),(.19*c,.08,.19*s),(.26*c,.012,.26*s)],[.03,.028,.026,.030],[.05,.04,.03,.022],MAH,up=(-s,0,c),k=7)
    return m
def grlib():   # library table: leather top between two lyres
    m=M();w,d,h=1.40,.70,.745;slab(m,'oak',rr8(w,d,.05),h-.030,.030,MAH,.008,True);slab(m,'leather',rr8(w-.18,d-.18,.02),h-.0015,.003,(.10,.24,.18),.001);BW(m,'oak',w-.10,.095,d-.10,(0,h-.075,0),MAH,r=.005,uvrot=True)
    for z in(-1,1):[knob9(m,x,h-.075,(d/2-.05),.014) for x in(-.42,-.18,.18,.42)] if z>0 else None;[BW(m,'gloss',.004,.08,.003,(x,h-.075,z*(d/2-.0495)),IRO,r=.0005) for x in(-.30,0,.30)]
    for s in(-1,1):lyre9(m,s*(w/2-.20),.13,0,.42,.50,MAH,'oak',.040) if 0 else None;o=M();lyre9(o,0,.12,0,.44,.48,MAH,'oak',.042);BW(o,'oak',.40,.05,.07,(0,h-.140,0),MAH,r=.006);BW(o,'oak',.56,.055,.09,(0,.105,0),MAH,r=.012);[paw9(o,q*.25,0,.080,.09) for q in(-1,1)];m.merge(o,(s*(w/2-.22),0,0),ry=pi/2)
    T(m,'oak',[(-w/2+.22,.105,0),(w/2-.22,.105,0)],.022,12,MAH);return m
# ---------- cupboards
def grchs(w=1.12,h=1.14,d=.52,n=3):   # chest of drawers: a deep top drawer that juts out over two columns
    m=M();y0=.10;BW(m,'oak',w-.10,h-.34-y0,d-.06,(0,y0+(h-.34-y0)/2,-.02),MAH,r=.004,uvrot=True);BW(m,'oak',w,.215,d,(0,h-.135,0),MAH,r=.006,uvrot=True);BW(m,'oak',w+.03,.028,d+.02,(0,h-.014,0),MAH,r=.006,uvrot=True);BW(m,'oak',w,.05,d,(0,y0+.02,0),MAH,r=.005,uvrot=True)
    k=(h-.30-y0-.05)/n
    for i in range(n):y=y0+.05+k*(i+.5);BW(m,'oak',w-.25,k-.012,.014,(0,y,d/2-.048),MAH,r=.004,uvrot=True);[lion9(m,s*(w*.24),y+.015,d/2-.040) for s in(-1,1)]
    BW(m,'oak',w-.05,.17,.012,(0,h-.135,d/2),MAH,r=.004,uvrot=True);[lion9(m,s*(w*.26),h-.12,d/2+.007) for s in(-1,1)];BW(m,'brass',.05,.030,.003,(0,h-.11,d/2+.006),GLT,r=.001)
    for s in(-1,1):col9(m,s*(w/2-.06),d/2-.055,y0+.045,h-.243,.037);paw9(m,s*(w/2-.07),d/2-.06,.10,.10);paw9(m,s*(w/2-.07),-d/2+.07,.10,.08,q=-1)
    return m
def grdrs():   # dressing chest with a swinging looking glass between two scrolls
    m=grchs(1.10,.90,.50,2);y=.90
    for s in(-1,1):limb(m,'oak',[(s*.40,y,-.12),(s*.36,y+.10,-.12),(s*.33,y+.25,-.12),(s*.36,y+.38,-.12),(s*.33,y+.44,-.12)],[.09,.05,.038,.034,.022],.03,MAH,k=7);S(m,'brass',.014,(s*.325,y+.30,-.12),GLT,n=10)
    BW(m,'oak',.60,.46,.03,(0,y+.34,-.12),MAH,r=.008);BW(m,'mirror',.50,.36,.004,(0,y+.34,-.102),r=.001);[BW(m,'brass',.51 if i<2 else .008,.008 if i<2 else .37,.006,((0,0,-.252,.252)[i],y+.34+(.182,-.182,0,0)[i],-.1035),GLT,r=.001) for i in range(4)];[(BW(m,'oak',.24,.09,.20,(s*.39,y+.045,.02),MAH,r=.004,uvrot=True),knob9(m,s*.39,y+.045,.12,.010)) for s in(-1,1)] if 0 else None;return m
def grsec():   # secretary: a fold-down desk under glazed doors with pointed bars
    m=M();w,d,h=1.05,.48,2.18;y1=.86;BW(m,'oak',w,y1-.10,d,(0,.10+(y1-.10)/2,0),MAH,r=.005,uvrot=True);[paw9(m,s*(w/2-.07),z,.10,.09,q=1 if z>0 else -1) for s in(-1,1) for z in(d/2-.06,-d/2+.07)];BW(m,'oak',w+.03,.03,d+.02,(0,y1,0),MAH,r=.006,uvrot=True)
    for i,(y,k) in enumerate(((.73,.17),(.51,.20),(.27,.20))):BW(m,'oak',w-.18,k,.012,(0,y,d/2),MAH,r=.004,uvrot=True);[lion9(m,s*.28,y+.01,d/2+.008) for s in(-1,1)]
    for s in(-1,1):col9(m,s*(w/2-.045),d/2+.012,.14,y1-.03,.028)
    D=.32;z0=-d/2+D/2;H=h-y1-.10;yb=y1+.015;c=yb+H/2;[BW(m,'oak',.028,H,D,(s*(w/2-.034),c,z0),MAH,r=.003) for s in(-1,1)];BW(m,'oak',w-.05,H,.010,(0,c,-d/2+.008),tuple(np.array(MAH)*.8),r=.001);[BW(m,'oak',w-.08,.018,D-.03,(0,yb+q,z0),MAH,r=.002,uvrot=True) for q in(.01,.32,.63,.94)];zf=z0+D/2
    for s in(-1,1):
        x=s*(w/4-.012);W=w/2-.034;[BW(m,'oak',W,.05,.022,(x,y,zf),MAH,r=.003,uvrot=True) for y in(yb+.03,yb+H-.03)];[BW(m,'oak',.045,H-.02,.022,(x+q*(W/2-.022),c,zf),MAH,r=.003) for q in(-1,1)];gl9(m,x,c,zf-.004,W-.07,H-.10);ww=W-.09
        for q in(-1,1):   # crossing pointed arches
            for a0 in(-1,0):
                p=[(x+q*(a0*ww/2+ww/2*0)+q*ww/2*np.sin(t)*1.0,yb+H*.62+ww*.62*(1-np.cos(t)) if 0 else yb+H*.62+.27*np.sin(t*1.0+.0)*1.0) for t in np.linspace(0,pi/2,9)]
            limb(m,'oak',[(x-q*ww/2,yb+H*.60,zf+.002),(x-q*ww*.44,yb+H*.74,zf+.002),(x-q*ww*.22,yb+H*.86,zf+.002),(x,yb+H-.055,zf+.002)],.010,.010,MAH,k=5);limb(m,'oak',[(x,yb+H*.60,zf+.002),(x-q*ww*.05,yb+H*.70,zf+.002),(x-q*ww*.22,yb+H*.80,zf+.002),(x-q*ww*.48,yb+H*.90,zf+.002)],.008,.010,MAH,k=5)
        BW(m,'oak',.011,H*.56,.010,(x,yb+H*.32,zf+.002),MAH,r=.002);BW(m,'oak',ww,.010,.010,(x,yb+H*.60,zf+.002),MAH,r=.002);BW(m,'oak',ww,.010,.010,(x,yb+H*.31,zf+.002),MAH,r=.002);knob9(m,s*.035,yb+H*.42,zf+.010,.010)
    BW(m,'oak',w,.05,D+.04,(0,h-.075,z0+.01),MAH,r=.008,uvrot=True);upr(m,'oak',np.array([(-w/2,h-.05),(w/2,h-.05),(w/2,h-.02),(.10,h+.10),(-.10,h+.10),(-w/2,h-.02)]),zf-.03,.035,MAH,.006);return m
def grsid():   # sideboard: cupboards between four columns, a splash board with scrolls
    m=M();w,d,h=1.75,.56,.98;BW(m,'oak',w-.06,h-.36,d-.06,(0,.10+(h-.36)/2,-.02),MAH,r=.004,uvrot=True);BW(m,'oak',w,.17,d,(0,h-.115,0),MAH,r=.005,uvrot=True);BW(m,'marbt',w+.03,.024,d+.02,(0,h-.012,0),r=.006);BW(m,'oak',w,.05,d,(0,.12,0),MAH,r=.005,uvrot=True)
    X=[-w/2+.06,-w*.17,w*.17,w/2-.06]
    for x in X:col9(m,x,d/2-.055,.145,h-.20,.036);paw9(m,x,d/2-.06,.10,.09)
    [paw9(m,s*(w/2-.07),-d/2+.07,.10,.08,q=-1) for s in(-1,1)]
    for a,b in zip(X,X[1:]):
        c=(a+b)/2;W=b-a-.10;yc=.145+(h-.345)/2;BW(m,'oak',W,h-.39,.014,(c,yc,d/2-.048),MAH,r=.004);q=np.array([(-W*.36,-.22),(W*.36,-.22),*[(W*.36*np.cos(t),.12+.10*np.sin(t)) for t in np.linspace(0,pi,13)]])+[c,yc];upr(m,'oak',q,d/2-.042,.008,tuple(np.array(MAH)*1.25),.003);knob9(m,b-.09 if c<=0 else a+.09,yc,d/2-.040,.011);BW(m,'oak',W+.02,.12,.010,(c,h-.115,d/2),MAH,r=.004,uvrot=True);[lion9(m,c+e*W*.30,h-.10,d/2+.006,.018) for e in(-1,1)]
    q=[(-w/2+.02,h),(w/2-.02,h),(w/2-.02,h+.07),(w*.30,h+.10),(w*.18,h+.22),(-w*.18,h+.22),(-w*.30,h+.10),(-w/2+.02,h+.07)];upr(m,'oak',np.array(q),-d/2+.01,.024,MAH,.006);return m
def grwar():   # wardrobe with columns at the corners and a heavy cornice
    m=M();w,d,h=1.40,.60,2.10;BW(m,'oak',w-.08,h-.36,d-.06,(0,.18+(h-.36)/2,-.02),MAH,r=.004);BW(m,'oak',w,.08,d,(0,.14,0),MAH,r=.006,uvrot=True)
    for y,e,k in((h-.15,0,.10),(h-.075,.03,.05),(h-.025,.07,.05)):BW(m,'oak',w+e,k,d+e/2,(0,y,e/4),MAH,r=.010,uvrot=True)
    for s in(-1,1):
        col9(m,s*(w/2-.06),d/2-.055,.18,h-.20,.042);[paw9(m,s*(w/2-.08),z,.10,.11,q=1 if z>0 else -1) for z in(d/2-.07,-d/2+.08)];x=s*.275;BW(m,'oak',.53,h-.44,.016,(x,.20+(h-.42)/2,d/2-.048),MAH,r=.004)
        for y,k in((.62,.72),(1.40,.72)):BW(m,'oak',.40,k-.04,.010,(x,y,d/2-.040),tuple(np.array(MAH)*1.2),r=.010)
        knob9(m,s*.045,1.02,d/2-.040,.013)
    return m
def grblk():   # painted blanket chest
    m=M();w,d,h=1.15,.48,.58;BW(m,'enamel',w,h-.13,d,(0,.10+(h-.13)/2,0),r=.004,uvrot=True);BW(m,'enamel',w+.04,.028,d+.03,(0,h-.014,0),r=.007,uvrot=True);BW(m,'enamel',w+.02,.02,d+.015,(0,.115,0),(.8,.8,.8),r=.005)
    for z,q in((d/2-.012,1),(-d/2+.012,-1)):upr(m,'enamel',np.array([(-w/2,.11),(-w/2,0),(-w/2+.12,0),(-w/2+.17,.06),(-w/2+.24,.075),(w/2-.24,.075),(w/2-.17,.06),(w/2-.12,0),(w/2,0),(w/2,.11)]),z-.010,.020,r=.003) if 0 else [BW(m,'enamel',.13,.105,.02,(s*(w/2-.065),.052,z),r=.006) for s in(-1,1)]
    for x in(-.30,.30):   # a tulip in a pot, twice, brushed on
        f=lambda P,c:upr(m,'enamel',np.array(P)+[x,.34],d/2+.0002,.0022,c,.0004);f([(-.05,-.17),(.05,-.17),(.07,-.09),(-.07,-.09)],(.60,.20,.14))
        for a,k in((-.62,.17),(0,.23),(.62,.17)):
            c,s=np.sin(a),np.cos(a);p=np.array([(c*k,-.09+s*k)])[0];n_=np.array([s,-c]);f([(-.004+0,-.09),(.004,-.09),tuple(p+n_*.004),tuple(p-n_*.004)],(.20,.34,.22));t=np.array([c,s]);f([tuple(p+n_*u+t*v-[0,0]) for u,v in((-.012,-.02),(.012,-.02),(.034,.03),(.028,.055),(.012,.030),(0,.060),(-.012,.030),(-.028,.055),(-.034,.03))],(.76,.42,.16) if a else (.60,.20,.14))
        for q in(-1,1):f([(q*.01,-.05),(q*.09,-.01),(q*.12,-.05),(q*.07,-.075)][::q],(.20,.34,.22))
    ring(m,'black',.016,.003,(0,.47,d/2+.008),IRO,n=16,rx=pi/2);BW(m,'black',.05,.07,.004,(0,.485,d/2+.002),IRO,r=.002);return m
def grcup():   # corner cupboard with a pointed-arch glass door, made to stand in a corner
    m=M();h=2.10;W=.52;q=np.array([(-W,-W*.62),(W,-W*.62),(W,-W*.36),(W*.38,W*.30),(-W*.38,W*.30),(-W,-W*.36)]);b=np.array([(0,-W*.98),(W,-W*.10),(W*.92,.02),(W*.40,W*.42),(-W*.40,W*.42),(-W*.92,.02),(-W,-W*.10)]);zf=W*.42
    slab(m,'enamel',b,.0,.09,(.92,.92,.92),.004);slab(m,'enamel',b*1.05,h-.07,.07,(1,1,1),.012);[slab(m,'enamel',b*.97,y,.018,(1,1,1),.002) for y in(.09,.84,1.12,1.42,1.72)]
    for (x0,z0),(x1,z1) in((b[0],b[1]),(b[6],b[0]),(b[1],b[2]),(b[2],b[3]),(b[4],b[5]),(b[5],b[6])):l=np.hypot(x1-x0,z1-z0);BW(m,'enamel',l+.01,h-.10,.018,((x0+x1)/2*.985,.05+(h-.10)/2,(z0+z1)/2*.985),r=.003,ry=-np.arctan2(z1-z0,x1-x0))
    X=W*.40;BW(m,'enamel',2*X,.74,.018,(0,.47,zf-.009),r=.003);[BW(m,'enamel',X-.09,.58,.010,(s*X/2,.47,zf+.002),(.94,.94,.94),r=.008) for s in(-1,1)];[knob9(m,s*.03,.50,zf+.002,.010) for s in(-1,1)];[BW(m,'enamel',.05,h-.92-.07,.022,(s*(X-.025),.86+(h-.99)/2,zf-.011),r=.003) for s in(-1,1)];BW(m,'enamel',2*X,.05,.022,(0,.885,zf-.011),r=.003);BW(m,'enamel',2*X,.10,.022,(0,h-.12,zf-.011),r=.003)
    gl9(m,0,.91+.55,zf-.012,2*X-.09,1.10);w=X-.05
    for s in(-1,1):limb(m,'enamel',[(s*w,1.55,zf-.008),(s*w*.86,1.75,zf-.008),(s*w*.45,1.90,zf-.008),(0,1.97,zf-.008)],.014,.012,k=5);BW(m,'enamel',.010,.95,.010,(s*w/3,1.38,zf-.008),r=.002)
    [BW(m,'enamel',2*w,.010,.010,(0,y,zf-.008),r=.002) for y in(1.21,1.51)];return m
def grpie_():   # pie safe: tin doors with patterns of punched holes
    m=M();w,d,h=1.02,.42,1.42;[BW(m,'enamel',.055,h,.055,(s*(w/2-.028),h/2,z),r=.004) for s in(-1,1) for z in(d/2-.028,-d/2+.028)];BW(m,'enamel',w+.03,.028,d+.02,(0,h,0),r=.006,uvrot=True);BW(m,'enamel',w-.06,h-.32,.010,(0,.28+(h-.32)/2,-d/2+.02),(.85,.85,.85),r=.001);[BW(m,'enamel',w-.06,.016,d-.05,(0,y,0),(.85,.85,.85),r=.002) for y in(.29,.66,1.02)]
    [BW(m,'enamel',.020,h-.30,d-.08,(s*(w/2-.028),.28+(h-.30)/2,0),r=.002) for s in(-1,1)];BW(m,'enamel',w-.08,.045,.024,(0,.28,d/2-.018),r=.003);BW(m,'enamel',w-.08,.04,.024,(0,h-.034,d/2-.018),r=.003);TIN=(.80,.82,.84)
    for s in(-1,1):
        x=s*(w/4-.014);W=w/2-.045;y0,y1=.31,h-.06;[BW(m,'enamel',.042,y1-y0,.022,(x+q*(W/2-.022),(y0+y1)/2,d/2-.012),r=.003) for q in(-1,1)];H=(y1-y0)/3;[BW(m,'enamel',W-.04,.040,.022,(x,y0+H*i+(0,.0,.0,0)[i]+(.02 if i==0 else -.02 if i==3 else 0),d/2-.012),r=.003) for i in range(4)];BW(m,'enamel',.028,.05,.018,(s*.012,.86,d/2+.006),r=.004) if s>0 else None
        for i in range(3):
            c=(x,y0+H*(i+.5));BW(m,'steel',W-.08,H-.036,.004,(c[0],c[1],d/2-.014),TIN,r=.0008);z=d/2-.0118
            for R,n in((.030,8),(.062,14),(.094,20)):[disk8(m,'black',.0042,.0008,(c[0]+R*np.cos(a),c[1]+R*np.sin(a),z),(.02,.02,.02),n=6,rx=pi/2) for a in np.arange(n)*2*pi/n]
            [disk8(m,'black',.0042,.0008,(c[0]+a*(W/2-.075),c[1]+b*(H/2-.042),z),(.02,.02,.02),n=6,rx=pi/2) for a in(-1,1) for b in(-1,1)]
    return m
def grbkc():   # open bookcase with flat side posts
    m=M();w,d,h=1.10,.34,2.05;[BW(m,'oak',.05,h-.16,d,(s*(w/2-.025),.10+(h-.16)/2,0),MAH,r=.004) for s in(-1,1)];BW(m,'oak',w-.04,h-.16,.012,(0,.10+(h-.16)/2,-d/2+.008),tuple(np.array(MAH)*.8),r=.001);BW(m,'oak',w+.02,.11,d+.015,(0,.055,0),MAH,r=.006,uvrot=True);[BW(m,'oak',w-.10,.022,d-.03,(0,y,.004),MAH,r=.002,uvrot=True) for y in np.linspace(.12,h-.42,5)]
    for y,e,k in((h-.10,0,.07),(h-.045,.05,.04),(h-.012,.09,.03)):BW(m,'oak',w+e,k,d+e/2,(0,y,e/4),MAH,r=.007,uvrot=True)
    [L(m,'brass',[(0,0),(.026,0),(.026,.004),(.014,.010),(0,.014)],(s*(w/2-.025),h-.10,d/2+.001),GLT,20,rx=pi/2) for s in(-1,1)];return m
def grbox():   # three oval boxes in a stack, the ends of each band cut in fingers
    m=M();y=0
    for W,h,c in((.16,.105,(.50,.60,.52)),(.125,.085,(.72,.52,.24)),(.095,.066,(.62,.26,.18))):
        q=lambda k:np.array([(W*k*np.cos(a),W*.70*k*np.sin(a)) for a in np.linspace(0,2*pi,49)[:-1]]);slab(m,'enamel',q(1),y,h-.020,c,.001);slab(m,'enamel',q(1.022),y+h-.030,.030,c,.003)
        for i in range(3):x=-.02+.0;yy=y+.018+(h-.06)/2.4*i;a=pi/2-.25;BW(m,'enamel',.075,.012,.003,(.02,yy,W*.70+.0005),tuple(np.array(c)*.82),r=.004);S(m,'brass',.0022,(-.012,yy,W*.70+.002),GLT,n=6)
        y+=h
    return m
# ---------- beds
def grsle():   # sleigh bed
    m=M();W,D=1.58,2.12;rl=lambda s,k:[(s*(D/2-.10),.10),(s*(D/2-.07),.40*k),(s*(D/2-.02),.70*k),(s*(D/2+.09),.92*k),(s*(D/2+.17),.94*k),(s*(D/2+.19),.86*k),(s*(D/2+.12),.83*k)]
    for s,k in((-1,1.12),(1,.86)):
        o=M();p=[(a,b,0) for a,b in rl(s,k)];limb(o,'oak',p,[.07,.06,.055,.055,.055,.05,.03],W,MAH,k=7,sq=8,n=16);m.merge(o,(0,0,0),ry=-pi/2);f=lambda x:[(x,b,a) for a,b in rl(s,k)]
        for q in(-1,1):limb(m,'oak',f(q*(W/2+.012)),[.10,.085,.075,.075,.065,.055,.03],.04,MAH,up=(1,0,0),k=7);disk8(m,'brass',.024,.006,(q*(W/2+.035)-.003,.885*k,s*(D/2+.145)),GLT,n=18,rx=0,rz=pi/2) if 0 else S(m,'brass',.020,(q*(W/2+.03),.885*k,s*(D/2+.145)),GLT,n=12,sx=.5);paw9(m,q*(W/2-.03),s*(D/2-.10),.12,.11,q=s)
    for q in(-1,1):BW(m,'oak',.04,.24,D-.16,(q*(W/2-.0),.26,0),MAH,r=.012,seg=.2,uvrot=True);BW(m,'brass',.004,.010,D-.40,(q*(W/2+.0205),.30,0),GLT,r=.001)
    cush(m,W-.06,.22,D-.22,(0,.44,0),'cotton',puff=.02);BW(m,'velvet',W+.0,.09,D-.80,(0,.535,.22),r=.045,seg=.08,puff=.014);BW(m,'cotton',W-.01,.095,.16,(0,.542,-.30),(1,.99,.95),r=.045,seg=.08,puff=.01)
    for s in(-1,1):B(m,'cotton',.64,.15,.42,(s*.38,.635,-.68),(1,.99,.96),r=.07,seg=.05,puff=.05,rx=.24)
    return m
def grfou():   # tall post bed, the posts topped with pineapples, a light net-like roof of cloth
    m=M();W,D=1.62,2.08;pr=[(.75,0),(.8,.03),(.55,.05),(.95,.10),(.95,.24),(.55,.26),(.85,.29),(.60,.34),(.95,.44),(.80,.58),(.50,.86),(.75,.88),(.45,.90)]
    for sx in(-1,1):
        for sz in(-1,1):x,z=sx*W/2,sz*D/2;turn(m,'oak',x,z,0,2.02,.052,MAH,pr,22);S(m,'oak',.042,(x,2.05,z),MAH,sy=1.35,n=16);[limb(m,'oak',[(x,2.08,z),(x+.018*np.cos(a),2.13,z+.018*np.sin(a)),(x+.035*np.cos(a),2.15,z+.035*np.sin(a))],[.014,.012,.004],.005,MAH,up=(0,1,0),k=4) for a in np.arange(5)*1.2566]
    for s in(-1,1):BW(m,'oak',.045,.16,D-.06,(s*W/2,.38,0),MAH,r=.008,uvrot=True);BW(m,'oak',W-.06,.16,.045,(0,.38,s*D/2),MAH,r=.008,uvrot=True)
    q=[(-W/2+.04,.44),(W/2-.04,.44),(W/2-.04,.88),(W*.30,.92),(W*.20,1.10),(0,1.16),(-W*.20,1.10),(-W*.30,.92),(-W/2+.04,.88)];upr(m,'oak',np.array(q),-D/2-.014,.030,MAH,.010)
    a=np.linspace(-1,1,17);nz=8;P=[];F=[]   # the canopy: an arch of cotton with a scalloped edge
    X=W/2*a;Y=2.0+.30*np.sqrt(np.clip(1-(a*.98)**2,0,1))**1.3
    for dy in(0,.004):
        o=[];z=np.linspace(-D/2,D/2,nz+1);V=np.array([(x,y+dy,zz) for x,y in zip(X,Y) for zz in z]);i=np.arange(17*(nz+1)).reshape(17,nz+1);p,b,c,e=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();T_=np.r_[np.c_[p,b,c],np.c_[p,c,e]];nn=np.cross(V[T_[0,1]]-V[T_[0,0]],V[T_[0,2]]-V[T_[0,0]])[1];T_=T_ if (nn>0)==(dy>0) else T_[:,::-1];m.add('cotton',V,T_,V[:,[0,2]],(1,.99,.95),smooth(V,T_))
    for s in(-1,1):
        for zz in np.linspace(-D/2+.065,D/2-.065,16):BW(m,'cotton',.006,.10,.128,(s*W/2,1.965,zz),(1,.99,.95),r=.002);
        for x,y in zip((X[1:]+X[:-1])/2,(Y[1:]+Y[:-1])/2):BW(m,'cotton',W/16*1.02,.09,.006,(x,y-.035,s*D/2),(1,.99,.95),r=.002)
    cush(m,W-.10,.22,D-.10,(0,.55,0),'cotton',puff=.02);BW(m,'velvet',W-.04,.10,D-.62,(0,.645,.24),r=.045,seg=.08,puff=.014);BW(m,'cotton',W-.05,.105,.16,(0,.65,-.55),(1,.99,.95),r=.045,seg=.08) if 0 else None
    for s in(-1,1):B(m,'cotton',.64,.15,.42,(s*.37,.735,-.74),(1,.99,.96),r=.07,seg=.05,puff=.05,rx=.18)
    return m
def grcra():   # hooded cradle
    m=M();w,d,h=.42,.90,.30
    for s in(-1,1):upr(m,'oak',np.array([(-d/2,.10),(d/2,.10),(d/2+.02,.10+h*.82),(d*.05,.10+h),(-d*.18,.10+h*1.10),(-d/2+.0,.10+h*2.05),(-d/2-.02,.10+h*2.05)])*[1,1],0,.016,MAH,.004) if 0 else None;o=M();upr(o,'oak',np.array([(-d/2,.10),(d/2,.10),(d/2+.02,.34),(.02,.38),(-.14,.42),(-.17,.62),(-d/2-.02,.62)]),-.008,.016,MAH,.004);m.merge(o,(s*w/2,0,0),ry=-pi/2) if 0 else m.merge(o,(s*w/2,0,0),ry=pi/2)
    BW(m,'oak',w,.52,.016,(0,.36,d/2),MAH,r=.003) if 0 else None;BW(m,'oak',w-.01,.24,.016,(0,.22,-d/2-.004),MAH,r=.003);BW(m,'oak',w-.01,.54,.016,(0,.36,d/2+.005),MAH,r=.003);BW(m,'oak',w-.01,.016,d,(0,.108,0),MAH,r=.002);BW(m,'oak',w+.03,.014,.32,(0,.628,d/2-.13),MAH,r=.004)
    for z in(-.30,.30):limb(m,'oak',[(-.33,.075,z),(-.18,.025,z),(0,.013,z),(.18,.025,z),(.33,.075,z)],[.035,.045,.05,.045,.035],.026,MAH,k=6);BW(m,'oak',w-.06,.06,.024,(0,.075,z),MAH,r=.004)
    cush(m,w-.05,.08,d-.05,(0,.155,0),'cotton',puff=.02);BW(m,'wool',w-.04,.05,.52,(0,.215,-.14),(.78,.60,.42),r=.022,seg=.06,puff=.012);B(m,'cotton',.28,.07,.18,(0,.22,.31),(1,.99,.95),r=.03,seg=.04,puff=.03);return M().merge(m,ry=-pi/2)
# ---------- fireplaces
def grman(w=1.72,h=1.28,mat='white',C=(1,1,1)):   # mantelpiece: two columns, a plain frieze with a sunburst oval, brick hearth and a wood fire
    m=M();W=.92;H=.90;d=.22;ZB=-d/2
    for s in(-1,1):BW(m,mat,(w-W)/2-.02,h-.12,.07,(s*(W/2+(w-W)/4+.004),(h-.12)/2,ZB+.055),C,r=.004);x=s*(W/2+.165);BW(m,mat,.20,.09,.17,(x,.045,ZB+.12),C,r=.006);L(m,mat,[(0,.09),(.072,.09),(.076,.105),(.066,.125),(.062,.14),(.060,h*.45),(.052,h-.33),(.062,h-.315),(.062,h-.30),(0,h-.30)],(x,0,ZB+.125),C,28);BW(m,mat,.19,.04,.17,(x,h-.28,ZB+.12),C,r=.006);BW(m,mat,.20,.17,.15,(x,h-.175,ZB+.105),C,r=.005)
    BW(m,mat,W+.14,.24,.09,(0,h-.21,ZB+.065),C,r=.005)
    for e,k,y in((.0,.03,h-.085),(.06,.03,h-.058),(.14,.045,h-.0225)):BW(m,mat,w-.02+e,k,.21+e*.6,(0,y,ZB+.105+e*.3),C,r=.006)
    for i in range(24):a=i*pi/12;c,s=np.cos(a),np.sin(a);limb(m,mat,[(.030*c,h-.205+.016*s,ZB+.112),(.150*c,h-.205+.068*s,ZB+.112)],[.007,.017],.008,C,k=0,n=6)
    S(m,mat,.022,(0,h-.205,ZB+.112),C,sy=.6,n=14)
    BW(m,'brick',W-.02,H+.02,.065,(0,H/2,ZB+.035),(.42,.36,.34),r=.001,seg=.2);[BW(m,'brick',.05,H,.16,(s*(W/2-.024),H/2,ZB+.10),(.60,.52,.48),r=.002) for s in(-1,1)];BW(m,'brick',W,.07,.16,(0,H-.0,ZB+.10),(.60,.52,.48),r=.002);BW(m,'black',W-.08,.012,.18,(0,.022,ZB+.11),(.10,.09,.09),r=.002);BW(m,'slate',w+.08,.016,.42,(0,.008,ZB+.21),r=.004)
    for s in(-1,1):   # andirons with brass urns
        BW(m,'black',.018,.018,.15,(s*.20,.075,ZB+.09),IRO,r=.003);limb(m,'brass',[(s*.20-.05,.02,ZB+.175),(s*.20,.075,ZB+.175),(s*.20+.05,.02,ZB+.175)],.014,.014,GLT,k=5);L(m,'brass',[(0,.07),(.012,.07),(.010,.12),(.018,.15),(.011,.18),(.011,.25),(.026,.285),(.024,.31),(.010,.325),(.012,.345),(0,.36)],(s*.20,0,ZB+.175),GLT,18)
    for x,y,z,r in((0,.115,.075,0),(.02,.115,.125,.04),(-.02,.185,.10,-.06)):m.merge(cyl(M(),'matte',.042,.50,(0,-.25,0),C=(.16,.10,.06)),(x,y,ZB+z),rz=pi/2+r)
    for x,y,s,c in((-.12,.20,1.0,(1,.52,.16)),(.0,.22,1.35,(1,.60,.20)),(.11,.20,.95,(1,.50,.15)),(-.05,.19,.7,(1,.78,.36)),(.06,.20,.75,(1,.76,.34))):
        o=M();limb(o,'glow',[(0,0,0),(.015,.06*s,0),(-.008,.13*s,0),(.010,.21*s,0)],[.035*s,.07*s,.045*s,.004],[.03,.04,.03,.004],c,k=6);m.merge(o,(x,y,ZB+.105))
    return m
def grkhe():   # kitchen hearth: a wide brick opening, crane with a kettle and a pot, bake oven at one side
    m=M();w,h,d=2.10,1.62,.42;ZB=-d/2;W=1.12;x0=-.28;B1=(.80,.72,.66);D1=(.34,.29,.27)
    BW(m,'brick',W+.02,1.12,.03,(x0,.56,ZB+.02),D1,r=.001);a,b=-w/2,x0-W/2;BW(m,'brick',b-a,1.18,d,((a+b)/2,.59,0),B1,r=.004,uvrot=False);a,b=x0+W/2,w/2;c=(a+b)/2;ww=b-a;BW(m,'brick',ww,.62,d,(c,.31,0),B1,r=.004);[BW(m,'brick',(ww-.40)/2,.56,d,(c+s*(.20+(ww-.40)/4),.90,0),B1,r=.004) for s in(-1,1)]
    A=[(-.20,.62),(-.20,.88),*[(.20*np.cos(t),.88+.16*np.sin(t)) for t in np.linspace(pi,0,13)][1:-1],(.20,.88),(.20,.62)];top=[(q[0],1.18) for q in A[1:-1]]
    for p,q in zip(A[1:-1],A[2:-1]):o=M();X=np.array([p,(p[0],1.18),(q[0],1.18),q]);upr(o,'brick',X,0,d-.02,B1,.0005) if q[0]-p[0]>1e-4 else None;m.merge(o,(c,0,ZB+.0))
    BW(m,'brick',.42,.44,.02,(c,.84,ZB+.10),(.10,.08,.07),r=.001);q=np.array(A);o=M();upr(o,'black',(q-[0,.83])*[.93,.93]+[0,.83],0,.018,(.10,.10,.105),.004);m.merge(o,(c,0,d/2-.045));BW(m,'black',.12,.016,.018,(c,.88,d/2-.014),(.2,.2,.2),r=.004);[T(m,'black',[(c+s*.045,.88,d/2-.03),(c+s*.045,.88,d/2-.012)],.005,6,IRO) for s in(-1,1)]
    BW(m,'brick',w,.24,d,(0,1.30,0),B1,r=.004);BW(m,'oak',w+.02,.17,.05,(0,1.34,d/2+.005),(.44,.28,.17),r=.010,uvrot=True) if 0 else None;BW(m,'white',w+.16,.05,d+.14,(0,1.60,.03),r=.008);BW(m,'white',w+.06,.18,d+.03,(0,1.49,.015),r=.006);BW(m,'white',w+.10,.03,d+.08,(0,1.565,.03),r=.006);BW(m,'black',W+.12,.05,.05,(x0,1.165,d/2-.028),IRO,r=.003)
    BW(m,'slate',w+.06,.02,d+.42,(0,.01,.21),r=.004)
    z=.04;T(m,'black',[(x0-W/2+.07,.10,z),(x0-W/2+.07,1.05,z)],.014,8,IRO);T(m,'black',[(x0-W/2+.07,1.0,z),(x0+.30,1.0,z)],.012,8,IRO);T(m,'black',[(x0-W/2+.07,.62,z),(x0+.06,1.0,z)],.010,8,IRO,k=0)
    for x,y in((x0-.16,.60),(x0+.20,.54)):T(m,'black',[(x,1.01,z),(x,y+.22,z)],.006,6,IRO)
    L(m,'black',[(0,.40),(.10,.40),(.135,.44),(.14,.52),(.125,.57),(.14,.585),(.132,.59),(0,.565)],(x0+.20,-.02,z),IRO,26);T(m,'black',[(x0+.20-.125,.55,z),(x0+.20-.09,.70,z),(x0+.20,.76,z),(x0+.20+.09,.70,z),(x0+.20+.125,.55,z)],.006,6,IRO,k=5)
    L(m,'brass',[(0,.50),(.085,.50),(.105,.54),(.095,.60),(.05,.635),(.045,.645),(0,.655)],(x0-.16,.02,z),(.72,.38,.20),26);T(m,'brass',[(x0-.16-.08,.62,z),(x0-.16-.07,.74,z),(x0-.16,.79,z),(x0-.16+.07,.74,z),(x0-.16+.08,.62,z)],.007,7,(.72,.38,.20),k=5);T(m,'brass',[(x0-.07,.565,z),(x0-.0,.60,z),(x0+.02,.66,z)],.012,8,(.72,.38,.20),k=4)
    for x,y,zz,r in((0,.10,-.06,0),(.03,.10,.03,.05),(-.02,.17,-.01,-.05)):m.merge(cyl(M(),'matte',.045,.62,(0,-.31,0),C=(.16,.10,.06)),(x0+x,y,zz),rz=pi/2+r)
    for x,s,cc in((-.18,.9,(1,.52,.16)),(-.04,1.2,(1,.60,.20)),(.10,1.0,(1,.55,.16)),(.02,.7,(1,.80,.36)),(.20,.7,(1,.50,.15))):o=M();limb(o,'glow',[(0,0,0),(.015,.06*s,0),(-.008,.12*s,0),(.010,.18*s,0)],[.04*s,.075*s,.05*s,.004],[.035,.04,.03,.004],cc,k=6);m.merge(o,(x0+x,.19,0))
    [BW(m,'black',.02,.02,.30,(x0+s*.22,.05,.0),IRO,r=.003) for s in(-1,1)];return m
def grfen():   # brass fender for the front of a hearth
    m=M();w,d,h=1.30,.30,.20
    P=[(-w/2,-d/2),(-w/2,d/2-.08),(-w/2+.08,d/2),(w/2-.08,d/2),(w/2,d/2-.08),(w/2,-d/2)]
    for y,r in((h,.011),(.045,.008)):T(m,'brass',[(x,y,z) for x,z in P],r,8,GLT)
    l=0
    for a,b in zip(P,P[1:]):
        n=max(1,int(np.hypot(b[0]-a[0],b[1]-a[1])/.028))
        for i in range(n):t=i/n;x,z=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t;T(m,'brass',[(x,.045,z),(x,h,z)],.0026,5,GLT)
    [S(m,'brass',.022,(x,h+.018,z),GLT,n=14) for x,z in(P[0],P[2],P[3],P[5])];[S(m,'brass',.018,(x,.018,z),GLT,n=12) for x,z in(P[0],P[2],P[3],P[5])];return m
# ---------- lamps
def grcha3(n=8):   # chandelier: gilded ring hung on chains, candles with frosted shades
    m=M();L(m,'brass',[(0,-.03),(.07,-.03),(.06,-.012),(.03,0),(0,0)],C=GLT,n=28);y=-.78;R=.36;ring(m,'brass',R,.016,(0,y,0),GLT,n=56);ring(m,'brass',R,.007,(0,y+.026,0),GLT,n=56);L(m,'brass',[(0,-.20),(.03,-.20),(.045,-.17),(.02,-.15),(0,-.15)],C=GLT,n=24)
    T(m,'brass',[(0,-.03,0),(0,-.16,0)],.006,8,GLT)
    for i in range(4):
        a=i*pi/2+pi/8;c,s=np.cos(a),np.sin(a);p0,p1=np.array([.03*c,-.19,.03*s]),np.array([R*c,y+.03,R*s]);k=15
        for j in range(k):q=p0+(p1-p0)*(j+.5)/k;o=M();ring(o,'brass',.017,.0032,(0,0,0),GLT,n=10,q=5);m.merge(o,tuple(q),rz=pi/2 if j%2 else 0,rx=0 if j%2 else pi/2)
    L(m,'brass',[(0,y-.10),(.012,y-.10),(.03,y-.075),(.12,y-.05),(.13,y-.04),(0,y-.03)],C=GLT,n=36);[T(m,'brass',[(.10*np.cos(a),y-.045,.10*np.sin(a)),(R*np.cos(a),y,R*np.sin(a))],.006,6,GLT) for a in np.arange(4)*pi/2+pi/8]
    for i in range(n):a=i*2*pi/n;c,s=np.cos(a),np.sin(a);x,z=(R+.045)*c,(R+.045)*s;T(m,'brass',[(R*c,y,R*s),(x,y+.0,z),(x,y+.03,z)],.007,7,GLT,k=3);L(m,'brass',[(0,y+.025),(.030,y+.025),(.034,y+.034),(.012,y+.04),(.012,y+.06),(0,y+.06)],(x,0,z),GLT,16);L(m,'glow',[(.0,y+.045),(.024,y+.045),(.040,y+.085),(.034,y+.125),(.046,y+.150)],(x,0,z),(.95,.90,.80),18,sm=3)
    return m
def grhal():   # hall lantern: a glass bell under a smoke cover
    m=M();cy(m,'brass',.055,.02,(0,-.02,0),GLT,n=28);T(m,'brass',[(0,-.02,0),(0,-.24,0)],.005,7,GLT);L(m,'clear',[(.03,-.27),(.06,-.268),(.075,-.275)],C=(.95,.97,.97),n=30) if 0 else None;L(m,'brass',[(0,-.262),(.07,-.268),(.085,-.258),(.03,-.240),(0,-.24)],C=GLT,n=32)
    for i in range(3):a=i*2.0944;T(m,'brass',[(.06*np.cos(a),-.262,.06*np.sin(a)),(.128*np.cos(a),-.40,.128*np.sin(a))],.0035,6,GLT)
    L(m,'clear',[(.020,-.73),(.07,-.70),(.10,-.62),(.115,-.52),(.125,-.42),(.135,-.395)],C=(.92,.96,.97),n=40,sm=4);ring(m,'brass',.130,.007,(0,-.40,0),GLT,n=44);L(m,'brass',[(0,-.775),(.012,-.765),(.010,-.745),(.028,-.725),(.022,-.71),(0,-.71)],C=GLT,n=20);cy(m,'brass',.045,.008,(0,-.655,0),GLT,n=24)
    for i in range(3):a=i*2.0944+.5;candle9(m,.024*np.cos(a),-.647,.024*np.sin(a),.075,.0085)
    return m
def grsco():   # wall light: a mirror-backed gilt plate, two branches with glass shades
    m=M();q=[(0,-.19),(.05,-.15),(.045,-.05),(.075,.06),(.05,.17),(0,.23),(-.05,.17),(-.075,.06),(-.045,-.05),(-.05,-.15)];c=curve([(x,y,0) for x,y in q+q[:1]],5)[:-1,:2];upr(m,'brass',c,.0,.014,GLT,.004);flatg(m,np.array([(.038*np.cos(a),.07+.075*np.sin(a)) for a in np.linspace(0,2*pi,29)[:-1]]),.0155)
    for s in(-1,1):limb(m,'brass',[(0,-.07,.012),(s*.04,-.11,.07),(s*.10,-.09,.10),(s*.115,-.03,.10)],.012,.012,GLT,k=6);x=s*.115;L(m,'brass',[(0,-.03),(.032,-.03),(.036,-.02),(.012,-.012),(.012,.012),(0,.012)],(x,0,.10),GLT,18);candle9(m,x,.012,.10,.07,.009);L(m,'clear',[(.022,-.012),(.044,.02),(.046,.07),(.034,.12),(.032,.17),(.036,.185)],(x,0,.10),(.95,.97,.97),22,sm=3)
    return m
def grlam(h=.50):   # whale-oil parlor lamp: marble step, brass stem, a frosted globe cut with leaves
    m=M();BW(m,'marbt',.12,.03,.12,(0,.015,0),r=.004);BW(m,'marbt',.095,.022,.095,(0,.041,0),r=.004);L(m,'brass',[(0,.052),(.032,.052),(.028,.065),(.013,.08),(.011,.17),(.018,.185),(.012,.20),(.02,.22),(.045,.25),(.050,.27),(.040,.29),(.018,.30),(.018,.315),(.052,.32),(.052,.328),(0,.328)],C=GLT,n=26)
    L(m,'glow',[(.045,.328),(.080,.36),(.090,.40),(.075,.445),(.045,.47),(.050,.50)],C=(.96,.91,.82),n=34,sm=4);L(m,'clear',[(.018,.33),(.018,.56),(.0165,.56),(.0165,.33)],C=(.95,.97,.97),n=16);return m
def grast():   # reading lamp with a round tank and a green-lined tin shade
    m=M();L(m,'brass',[(0,0),(.085,0),(.088,.012),(.06,.022),(.02,.04),(.012,.06),(.010,.42),(0,.42)],C=GLT,n=28);L(m,'brass',[(0,.24),(.03,.24),(.045,.27),(.045,.33),(.030,.36),(0,.365)],C=GLT,n=24);S(m,'brass',.017,(0,.435,0),GLT,n=14);ring(m,'brass',.018,.0035,(0,.465,0),GLT,n=16,rx=pi/2)
    for s in(-1,1):T(m,'brass',[(0,.28,0),(s*.09,.275,0),(s*.12,.29,0)],.007,8,GLT,k=4);L(m,'brass',[(0,.275),(.016,.275),(.018,.30),(.012,.315),(0,.315)],(s*.12,0,0),GLT,16);L(m,'glow',[(0,.315),(.012,.32),(.014,.36),(.009,.40),(0,.405)],(s*.12,0,0),(1,.90,.66),14);L(m,'enamel',[(.085,.335),(.040,.405),(.037,.405),(.082,.333)],(s*.12,0,0),(.12,.28,.19),30)
    return m
def grcst(h=.21):   # pair of brass candlesticks
    m=M()
    for x in(-.08,.08):L(m,'brass',[(0,0),(.048,0),(.050,.010),(.030,.020),(.012,.035),(.018,.055),(.010,.075),(.009,.12),(.018,.145),(.011,.165),(.014,.20),(.021,.205),(.021,.211),(0,.211)],(x,0,0),GLT,24);candle9(m,x,.205,0,.17,.0095)
    return m
def grlan():   # pierced tin lantern
    m=M();C=(.30,.31,.32);cy(m,'steel',.075,.012,(0,0,0),C,n=32);L(m,'steel',[(.070,.012),(.070,.205),(.0685,.205),(.0685,.012)],C=C,n=32);L(m,'steel',[(.076,.200),(.074,.212),(.022,.285),(.018,.300),(0,.300)],C=C,n=32);ring(m,'steel',.032,.0035,(0,.33,0),C,n=22,rx=pi/2)
    for i in range(12):
        for j in range(6):
            a=i*pi/6+(j%2)*pi/12;y=.04+j*.028;S(m,'glow',.0042,(.0705*np.cos(a),y,.0705*np.sin(a)),(1,.84,.52),n=6)
    return m
# ---------- walls
def grmir():   # round bulging looking glass in a gilt frame set with little balls
    m=M();R=.30;r=np.linspace(0,.215,9);n=48;a=np.linspace(0,2*pi,n+1)[:-1];V=[(0,0,.045)]+[(q*np.cos(t),q*np.sin(t),.020+.025*np.sqrt(1-(q/.216)**2)) for q in r[1:] for t in a];F=[(0,1+j,1+(j+1)%n) for j in range(n)]+[f for i in range(7) for j in range(n) for f in((1+i*n+j,1+(i+1)*n+j,1+(i+1)*n+(j+1)%n),(1+i*n+j,1+(i+1)*n+(j+1)%n,1+i*n+(j+1)%n))];V=np.array(V);F=np.array(F);m.add('steel',V,F,V[:,:2],(.90,.94,.97),smooth(V,F))
    o=M();L(o,'black',[(.216,0),(.216,.028),(.226,.030),(.230,0)][::1],C=IRO,n=56,fl=False) if 0 else ring(o,'black',.221,.009,(0,.024,0),(.04,.04,.045),n=56);L(o,'brass',[(.226,.0),(.310,.0),(.322,.018),(.300,.040),(.270,.030),(.246,.040),(.228,.026)][::-1],C=GLT,n=60) if 0 else [ring(o,'brass',q,k,(0,y,0),GLT,n=60) for q,k,y in((.243,.014,.020),(.305,.018,.020),(.274,.020,.010))]
    for i in range(24):t=i*pi/12;S(o,'brass',.0135,(.274*np.cos(t),.034,.274*np.sin(t)),GLT,n=10)
    m.merge(o,rx=pi/2)
    for s in(-1,1):   # leaves at the top and bottom
        for t,l in((-1.0,.16),(-.45,.13),(.45,.13),(1.0,.16)) :limb(m,'brass',[(np.sin(t)*.05,s*(.315),.02),(np.sin(t)*.10,s*(.335+l*.18*np.cos(t)),.035),(np.sin(t)*l*1.0,s*(.33+l*.42*np.cos(t)),.022)],[.018,.034,.004],.008,GLT,k=5)
        S(m,'brass',.030,(0,s*.335,.026),GLT,n=14)
    return m
def grpgl(w=.62,h=1.10):   # tall looking glass: half columns at the sides, a painted picture of a farm in the top pane
    m=M();BW(m,'brass',w,h,.02,(0,0,.010),GLT,r=.003);yc=h*.29
    for s in(-1,1):o=M();col9(o,0,0,-h/2+.05,h/2-.05,.024,'brass',GLT,True,18);m.merge(o,(s*(w/2-.03),0,.026));[BW(m,'brass',.075,.065,.05,(s*(w/2-.034),q*(h/2-.032),.028),GLT,r=.005) for q in(-1,1)]
    for y in(h/2-.035,yc-.155,-h/2+.035):BW(m,'brass',w-.10,.045,.035,(0,y,.022),GLT,r=.010)
    BW(m,'brass',w+.05,.035,.075,(0,h/2+.012,.036),GLT,r=.008);[S(m,'brass',.013,((i-5.5)*(w-.08)/11.0,h/2-.018,.052),GLT,n=10) for i in range(12)]
    X=w/2-.06;y0,y1=-h/2+.055,yc-.175;BW(m,'mirror',2*X,y1-y0,.004,(0,(y0+y1)/2,.022),r=.0008);y0,y1=yc-.135,h/2-.058;Z=.022;f=lambda P,c,z=0:upr(m,'enamel',np.array(P),Z+z,.0012,c,.0003)
    f([(-X,y0),(X,y0),(X,y1),(-X,y1)],(.60,.74,.82));f([(-X,y0),(X,y0),(X,y0+.09),(X*.3,y0+.125),(-X*.3,y0+.10),(-X,y0+.12)],(.40,.55,.36),.0012);f([(-X,y0),(X,y0),(X,y0+.045),(0,y0+.06),(-X,y0+.05)],(.55,.62,.32),.0024)
    b=y0+.055;f([(-.12,b),(.02,b),(.02,b+.075),(-.05,b+.11),(-.12,b+.075)],(.95,.93,.88),.0036);f([(-.135,b+.07),(-.05,b+.118),(.035,b+.07),(.025,b+.062),(-.05,b+.105),(-.125,b+.062)][::-1],(.36,.22,.18),.0048);[f([(x,y),(x+.016,y),(x+.016,y+.022),(x,y+.022)],(.20,.26,.32),.0048) for x in(-.105,-.058,-.012) for y in(b+.012,b+.045)]
    for x,k in((.12,1.0),(.17,.8),(-.19,1.1)):f([(x-.005,b),(x+.005,b),(x+.005,b+.04*k),(x-.005,b+.04*k)],(.32,.20,.12),.0036);f([(x+.034*k*np.cos(a),b+.075*k+.045*k*np.sin(a)) for a in np.linspace(0,2*pi,17)[:-1]],(.22,.38,.22),.0048)
    return m
def grsam():   # sampler: letters, a house and a border in cross-stitch
    m=M();w,h=.40,.50;BW(m,'oak',w+.05,h+.05,.018,(0,0,.009),MAH,r=.004);BW(m,'linen',w,h,.004,(0,0,.018),(.93,.88,.76),r=.0005);u=.0066;g=rnd(9);z=.0205;R,G,N_,Y=(.62,.20,.16),(.26,.42,.28),(.20,.27,.42),(.78,.58,.24)
    def px(rows,x,y,c):
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                if ch!='.':cc=c if ch=='#' else {'r':R,'g':G,'b':N_,'y':Y}[ch];BW(m,'wool',u*.92,u*.92,.0022,(x+i*u,y-j*u,z),cc,r=.0004)
    F_={'A':'.#.,#.#,###,#.#,#.#','B':'##.,#.#,##.,#.#,##.','C':'.##,#..,#..,#..,.##','D':'##.,#.#,#.#,#.#,##.','E':'###,#..,##.,#..,###','F':'###,#..,##.,#..,#..','G':'.##,#..,#.#,#.#,.##','H':'#.#,#.#,###,#.#,#.#','I':'###,.#.,.#.,.#.,###','K':'#.#,#.#,##.,#.#,#.#','L':'#..,#..,#..,#..,###','M':'#.#,###,###,#.#,#.#','N':'##.,#.#,#.#,#.#,#.#','O':'.#.,#.#,#.#,#.#,.#.','P':'##.,#.#,##.,#..,#..','R':'##.,#.#,##.,#.#,#.#','S':'.##,#..,.#.,..#,##.','T':'###,.#.,.#.,.#.,.#.'}
    D_={'1':'.#.,##.,.#.,.#.,###','8':'###,#.#,###,#.#,###','3':'###,..#,.##,..#,###'};s='ABCDEFGHIKLMNOPRST'
    for i,ch in enumerate(s):px(F_[ch].split(','),-w/2+.045+(i%9)*u*5.4,h/2-.055-(i//9)*u*8,(R,G,N_,Y)[i%4])
    H=['......rrrrrrrrr......','.....rrrrrrrrrrr.....','....rrrrrrrrrrrrr....','...rrrrrrrrrrrrrrr...','....bbbbbbbbbbbbb....','....byybbyybbyybb....','....byybbyybbyybb....','....bbbbbbbbbbbbb....','....byybbrrbbyybb....','....byybbrrbbyybb....','....bbbbbrrbbbbbb....','gggggggggggggggggggg'];px(H,-u*10,-.075,N_);T_=['...g...','..ggg..','..ggg..','.ggggg.','.ggggg.','ggggggg','...y...','...y...','..yyy..'];[px(T_,x,-.090,G) for x in(-.165,.12)];[px(['..b....','.bbb..b','bbbbbbb','..bbbb.','...y...','...y...'] if x<0 else ['....b..','b..bbb.','bbbbbbb','.bbbb..','...y...','...y...'],x,-.020,N_) for x in(-.155,.11)];[px(['r....r....','.r..r.r..r','..rr...rr.'],-.165+i*10*u,.075,R) for i in range(5)];[px(F_[c].split(',') if c in F_ else D_[c].split(','),-.035+i*u*4,.028,G) for i,c in enumerate('1838')]
    for i in range(int((w-.03)/u/4)):
        for y in(h/2-.018,-h/2+.018):px(['r.','g.'] if i%2 else ['.g','r.'],-w/2+.02+i*4*u,y,R)
    for i in range(int((h-.06)/u/4)):
        for x in(-w/2+.016,w/2-.022):px(['r.','.g'] if i%2 else ['g.','.r'],x,h/2-.04-i*4*u,G)
    return m
def grbel():   # row of bells on springs, one for every room
    m=M();BW(m,'oak',1.05,.085,.018,(0,0,.009),(.42,.25,.16),r=.004)
    for i in range(5):x=(i-2)*.20;o=M();L(o,'brass',[(.034,0),(.030,.010),(.020,.030),(.012,.045),(0,.048)],C=GLT,n=20);S(o,'brass',.007,(0,-.002,0),GLT,n=8);limb(m,'steel',[(x-.03,.0,.022),(x+.01,.035,.035),(x+.045,.01,.045),(x+.03,-.03,.05),(x,-.045,.05)],.010,.0025,(.5,.5,.52),k=6);m.merge(o,(x,-.095,.05));cy_=M();cy(cy_,'brass',.009,.004,(0,0,0),GLT,n=12);m.merge(cy_,(x-.03,0,.018),rx=pi/2)
    return m
# ---------- little things
def grtcl():   # tall case clock
    m=M();BW(m,'oak',.50,.10,.27,(0,.05,0),MAH,r=.006,uvrot=True);BW(m,'oak',.45,.42,.24,(0,.31,0),MAH,r=.005);BW(m,'oak',.50,.03,.27,(0,.53,0),MAH,r=.008,uvrot=True);BW(m,'oak',.32,.86,.19,(0,.97,0),MAH,r=.004);BW(m,'oak',.24,.74,.010,(0,.97,.098),tuple(np.array(MAH)*1.25),r=.006);knob9(m,.09,1.0,.103,.007);[col9(m,s*.150,.080,.56,1.39,.016) for s in(-1,1)];BW(m,'oak',.47,.03,.25,(0,1.41,0),MAH,r=.008,uvrot=True)
    BW(m,'oak',.42,.46,.21,(0,1.655,-.005),MAH,r=.004);face8(m,.150,(0,1.63,.102));[col9(m,s*.195,.095,1.43,1.85,.014) for s in(-1,1)];BW(m,'enamel',.30,.07,.004,(0,1.83,.101),(.62,.72,.80),r=.0005);disk8(m,'brass',.028,.004,(.05,1.835,.104),GLT,n=24,rx=pi/2);BW(m,'oak',.48,.03,.26,(0,1.90,0),MAH,r=.008,uvrot=True)
    for s in(-1,1):limb(m,'oak',[(s*.215,1.92,.09),(s*.14,1.955,.09),(s*.08,2.02,.09),(s*.035,2.045,.09),(s*.030,2.015,.09)],[.05,.055,.05,.04,.02],.03,MAH,k=6)
    for x,y in((0,1.955),(-.21,1.915),(.21,1.915)):L(m,'brass',[(0,0),(.012,0),(.010,.015),(.022,.035),(.020,.05),(.008,.065),(.004,.095),(0,.10)],(x,y,.08),GLT,14)
    return m
def grshc():   # shelf clock: columns, a painted glass below the face
    m=M();w,h=.38,.70;BW(m,'oak',w,h-.10,.11,(0,.05+(h-.10)/2,-.01),MAH,r=.004);BW(m,'oak',w+.05,.05,.15,(0,.025,0),MAH,r=.006,uvrot=True);BW(m,'oak',w+.05,.045,.15,(0,h-.03,0),MAH,r=.008,uvrot=True);[col9(m,s*(w/2-.03),.055,.05,h-.05,.019) for s in(-1,1)];face8(m,.115,(0,h-.20,.046));z=.0462;f=lambda P,c,k=0:upr(m,'enamel',np.array(P),z+k,.0012,c,.0003)
    f([(-.12,.09),(.12,.09),(.12,.33),(-.12,.33)],(.16,.22,.32));q=[(.085*np.cos(a),.21+.095*np.sin(a)) for a in np.linspace(0,2*pi,33)[:-1]];f(q,(.72,.82,.86),.0012);f([(.080*np.cos(a),.21+.090*np.sin(a)) for a in np.linspace(pi*1.05,pi*1.95,15)],(.38,.52,.34),.0024);f([(-.045,.175),(.045,.175),(.045,.225),(0,.255),(-.045,.225)],(.95,.92,.86),.0036);[f([(x-.004,.175),(x+.004,.175),(x+.004,.222),(x-.004,.222)],(.80,.78,.72),.0048) for x in(-.035,-.012,.012,.035)];ring(m,'brass',.09,.004,(0,.21,.049),GLT,n=36,rx=pi/2) if 0 else None;return m
def grjug():   # stoneware: a jug and a crock with a blue brushed flower
    m=M();G_=(.74,.72,.66);BL=(.16,.24,.45);L(m,'ceramic',[(0,0),(.095,0),(.10,.01),(.108,.12),(.10,.19),(.06,.25),(.028,.28),(.028,.30),(.034,.305),(.034,.315),(.020,.315),(0,.31)],(-.13,0,0),G_,32,sm=3);T(m,'ceramic',[(-.13-.030,.295,0),(-.13-.085,.285,0),(-.13-.088,.225,0)],.011,8,G_,k=6)
    L(m,'ceramic',[(0,0),(.12,0),(.125,.01),(.128,.20),(.135,.205),(.135,.225),(.122,.225),(.116,.20),(.112,.03),(0,.02)],(.14,0,.02),G_,36)
    for cx,cz,r,y in((-.13,0,.108,.12),(.14,.02,.127,.115)):
        for a0,l,w_ in((0,.075,.022),(.75,.06,.02),(-.75,.06,.02),(1.45,.05,.017),(-1.45,.05,.017)):
            P=[];
            for t in np.linspace(0,1,7):u=np.sin(a0)*l*t;v=np.cos(a0)*l*t;P.append((cx+r*np.sin(u/r),y-.02+v,cz+r*np.cos(u/r)+.0008))
            limb(m,'ceramic',P,[w_*.3,w_*.8,w_,w_*.9,w_*.3],.003,BL,k=0,up=(0,0,1),n=8)
    return m
def grurn():   # knife urns: a pair of turned wooden urns for the sideboard
    m=M()
    for x in(-.16,.16):BW(m,'oak',.13,.025,.13,(x,.0125,0),MAH,r=.004);L(m,'oak',[(0,.025),(.04,.025),(.018,.05),(.018,.08),(.05,.11),(.080,.17),(.086,.24),(.088,.25),(.075,.26),(.082,.27),(.060,.31),(.022,.36),(.012,.38),(.018,.40),(.008,.43),(0,.44)],(x,0,0),MAH,28,sm=2);ring(m,'brass',.088,.003,(x,.25,0),GLT,n=36)
    return m
def grtea():   # silver tea set on a tray
    m=M();slab(m,'steel',wavy(.27,.18,(),44,2.4),.006,.006,SLV,.002);T(m,'steel',[(.27*np.cos(a),.016,.18*np.sin(a)) for a in np.linspace(0,2*pi,49)],.006,7,SLV)
    def pot(x,z,k,lid=1):
        L(m,'steel',[(0,.012),(.030*k,.012),(.028*k,.022),(.016*k,.03),(.045*k,.05*k+.01),(.060*k,.09*k+.01),(.052*k,.125*k+.01),(.034*k,.145*k+.01),(.036*k,.152*k+.01),(0,.15*k+.01)],(x,0,z),SLV,28,sm=2)
        if lid:L(m,'steel',[(0,.150*k+.01),(.034*k,.150*k+.01),(.026*k,.168*k+.01),(.007*k,.178*k+.01),(.010*k,.190*k+.01),(0,.198*k+.01)],(x,0,z),SLV,20)
        T(m,'steel',[(x+.050*k,.13*k+.01,z),(x+.092*k,.135*k+.01,z),(x+.095*k,.085*k+.01,z),(x+.056*k,.065*k+.01,z)],.0055,8,SLV if lid else SLV,k=6)
    pot(-.06,-.02,1.25);limb(m,'steel',[(-.12,.08,-.02),(-.165,.11,-.02),(-.175,.16,-.02),(-.195,.18,-.02)],[.03,.018,.014,.016],None,SLV,k=6);pot(.12,-.05,.80);pot(.10,.075,.66,0);return m
def grmgs():   # pewter mugs and a charger
    m=M();P_=(.52,.53,.55);o=M();L(o,'steel',[(0,.0),(.09,.0),(.125,.012),(.165,.018),(.168,.022),(.125,.018),(.09,.007),(0,.006)],C=P_,n=44);m.merge(o,(0,.165,-.045),rx=pi/2-.16)
    for x,z in((-.13,.05),(.13,.06),(.0,.09)):L(m,'steel',[(0,0),(.043,0),(.044,.008),(.038,.02),(.036,.095),(.038,.10),(.034,.10),(.033,.02),(0,.015)],(x,0,z),P_,26);T(m,'steel',[(x+.036,.082,z),(x+.066,.080,z),(x+.066,.035,z),(x+.038,.025,z)],.005,7,P_,k=6)
    return m
def grink():   # inkstand with two quills
    m=M();BW(m,'steel',.24,.012,.13,(0,.010,0),SLV,r=.004);[S(m,'steel',.009,(sx*.10,.006,sz*.05),SLV,n=8) for sx in(-1,1) for sz in(-1,1)]
    for x in(-.06,.06):cy(m,'clear',.026,.045,(x,.016,0),(.55,.65,.75),n=20);L(m,'steel',[(0,.061),(.027,.061),(.024,.072),(.010,.076),(.010,.082),(0,.082)],(x,0,0),SLV,18)
    for x,a in((-.012,.5),(.014,-.35)):p=[(x,.02,0),(x+a*.05,.11,-.02),(x+a*.16,.21,-.05),(x+a*.33,.29,-.09)];T(m,'ceramic',p,.0018,6,(.95,.93,.88),k=5);limb(m,'paper',p[1:],[.004,.034,.040,.004],.0016,(1,.99,.95),k=6,up=(0,.4,1))
    return m
def grspi():   # wooden bowl of apples
    m=M();L(m,'oak',[(0,0),(.075,0),(.13,.035),(.158,.085),(.150,.085),(.120,.042),(.07,.014),(0,.012)],C=(.78,.52,.32),n=36);g=rnd(5)
    for x,z,y in((-.06,.02,.06),(.055,-.035,.06),(.03,.065,.062),(-.02,-.075,.062),(0,0,.118)):c=(.70+.1*g.rand(),.14+.2*g.rand(),.10);L(m,'gloss',[(0,-.026),(.012,-.032),(.030,-.018),(.037,.004),(.030,.026),(.012,.032),(0,.024)],(x,y,z),c,20,sm=3);T(m,'matte',[(x,y+.024,z),(x+.004,y+.042,z)],.0016,5,(.22,.15,.09))
    return m
def grbst():   # splint basket with a swing handle
    m=M();C1,C2=(.80,.60,.38),(.70,.50,.30)
    for j in range(7):y=.012+j*.024;k=1+.10*j/6;P=[((.15*k+.0025*(-1)**(i+j))*np.cos(a),y,(.115*k+.0025*(-1)**(i+j))*np.sin(a)) for i,a in enumerate(np.linspace(0,2*pi,33)[:-1])];limb(m,'matte',P,.004,.021,C1 if j%2 else C2,up=(0,1,0),k=0,n=6,loop=True,sq=6)
    slab(m,'matte',wavy(.150,.115,(),40,2.),.0,.008,C2,.002);q=[(.170*np.cos(a),.182,.130*np.sin(a)) for a in np.linspace(0,2*pi,41)[:-1]];limb(m,'matte',q,.012,.018,(.62,.42,.25),up=(0,1,0),k=0,loop=True,sq=5);limb(m,'matte',[(-.172,.175,0),(-.165,.27,0),(-.09,.365,0),(0,.385,0),(.09,.365,0),(.165,.27,0),(.172,.175,0)],.022,.009,(.62,.42,.25),up=(0,0,1) if 0 else (0,0,1),k=6,sq=5);return m
def grchn():   # butter churn
    m=M();C=(.72,.50,.32)
    for i in range(14):a=i*2*pi/14;o=M();BW(o,'oak',.066,.56,.016,(0,.28,.135),tuple(np.array(C)*(1+.08*np.sin(i*2.3))),r=.003);m.merge(o,ry=a)
    cy(m,'oak',.128,.02,(0,.01,0),C,n=28);[ring(m,'black',.147,.0055,(0,y,0),IRO,n=36) for y in(.08,.30,.50)];L(m,'oak',[(0,.55),(.150,.55),(.152,.575),(.05,.58),(.035,.62),(0,.62)],C=C,n=28);cy(m,'oak',.013,.62,(0,.56,0),(.80,.60,.40),n=12);S(m,'oak',.020,(0,1.18,0),C,n=12);return m
# ---------- cooking and washing
def grdre():   # kitchen dresser: open plate racks over cupboards
    m=M();w,d,h=1.45,.46,2.05;BW(m,'enamel',w,.80,d,(0,.44,0),r=.004);BW(m,'enamel',w-.04,.05,d-.05,(0,.025,-.01),(.7,.7,.7),r=.003);BW(m,'butcher',w+.04,.032,d+.03,(0,.856,.008),r=.006)
    for i in(-1,0,1):x=i*(w/3-.005);BW(m,'enamel',w/3-.03,.15,.014,(x,.745,d/2+.004),(.96,.96,.96),r=.005);knob9(m,x,.745,d/2+.010,.013,'ceramic',(.96,.94,.90));BW(m,'enamel',w/3-.03,.56,.014,(x,.365,d/2+.004),(.96,.96,.96),r=.005);BW(m,'enamel',w/3-.13,.46,.006,(x,.365,d/2+.011),(.90,.90,.90),r=.008);knob9(m,x+w/6-.045,.40,d/2+.010,.012,'ceramic',(.96,.94,.90))
    D=.24;z0=-d/2+D/2;[BW(m,'enamel',.024,h-.90,D,(s*(w/2-.03),.872+(h-.90)/2,z0),r=.003) for s in(-1,1)];BW(m,'enamel',w-.06,h-.90,.010,(0,.872+(h-.90)/2,-d/2+.007),(.88,.88,.88),r=.001);BW(m,'enamel',w+.04,.05,D+.06,(0,h-.015,z0+.02),r=.010);BW(m,'enamel',w-.02,.06,.016,(0,h-.075,z0+D/2-.01),r=.003)
    for y in(1.24,1.60):
        BW(m,'enamel',w-.07,.020,D-.02,(0,y,z0),r=.003);T(m,'enamel',[(-w/2+.04,y+.075,z0+D/2-.03),(w/2-.04,y+.075,z0+D/2-.03)],.006,7)
        for i in range(5):o=M();L(o,'ceramic',[(0,0),(.07,0),(.128,.014),(.130,.018),(.07,.006),(0,.005)],C=(.94,.95,.96),n=34);ring(o,'ceramic',.112,.0022,(0,.0125,0),(.20,.32,.56),n=34,q=6);disk8(o,'ceramic',.040,.0012,(0,.0050,0),(.30,.42,.64),n=22);m.merge(o,((i-2)*.265,y+.140,z0-.055),rx=pi/2-.14)
    return m
def grran():   # cast-iron cookstove of the 1830s: a step up to the oven, its own pipe
    m=M();w,d=.92,.66;BL=(.075,.075,.08);BW(m,'black',w,.30,d,(0,.43,0),BL,r=.010);BW(m,'black',w+.06,.025,d+.05,(0,.592,0),BL,r=.006);BW(m,'black',w*.62,.24,d*.50,(0,.725,-d*.22),BL,r=.010);BW(m,'black',w*.68,.022,d*.56,(0,.855,-d*.22),BL,r=.006);BW(m,'black',w+.10,.03,d+.18,(0,.272,.04),BL,r=.008)
    for sx in(-1,1):
        for sz in(-1,1):limb(m,'black',[(sx*(w/2-.08),.27,sz*(d/2-.06)),(sx*(w/2-.02),.17,sz*(d/2-.02)),(sx*(w/2-.07),.06,sz*(d/2-.05)),(sx*(w/2-.01),.008,sz*(d/2+.01))],[.07,.055,.032,.045],None,BL,k=6)
    for x in(-.22,.22):cy(m,'black',.115,.010,(x,.604,.17),(.11,.11,.115),n=32);ring(m,'black',.115,.004,(x,.612,.17),(.16,.16,.165),n=32);BW(m,'black',.05,.006,.014,(x,.618,.17),(.18,.18,.185),r=.002)
    for x in(-.19,.19):BW(m,'black',.34,.20,.016,(x,.43,d/2+.006),(.095,.095,.10),r=.008);a=np.linspace(0,2*pi,13)[:-1];[limb(m,'black',[(x+.012*np.cos(t),.43+.010*np.sin(t),d/2+.015),(x+.12*np.cos(t),.43+.072*np.sin(t),d/2+.015)],[.004,.016],.008,(.12,.12,.125),k=0,n=6) for t in a];S(m,'brass',.012,(x-np.sign(x)*.145,.43,d/2+.024),GLT,n=10)
    BW(m,'black',w*.44,.15,.012,(0,.725,d*.03+.012),(.095,.095,.10),r=.008);S(m,'brass',.011,(.15,.725,d*.03+.026),GLT,n=10);T(m,'black',[(0,.866,-d*.22),(0,1.86,-d*.22),(0,1.93,-d*.22-.02),(0,1.95,-d*.22-.06),(0,1.95,-d/2-.02)],.075,20,BL);[ring(m,'black',.077,.006,(0,y,-d*.22),BL,n=26) for y in(.90,1.35,1.80)];o=M();cy(o,'black',.12,.014,(0,-.007,0),BL,n=30);m.merge(o,(0,1.95,-d/2-.008),rx=pi/2);return m
def grdry(w=1.25):   # sink cupboard: a zinc-lined trough with a pump
    m=M();d,h=.55,.86;BW(m,'enamel',w,h-.16,d,(0,.08+(h-.16)/2,0),r=.004);BW(m,'enamel',w-.04,.08,d-.05,(0,.04,-.01),(.7,.7,.7),r=.003);ZN=(.62,.65,.67);BW(m,'steel',w-.05,.008,d-.05,(0,h-.075,0),ZN,r=.001)
    for z in(-1,1):BW(m,'enamel',w+.02,.15,.024,(0,h-.03,z*(d/2-.012)),r=.005);BW(m,'steel',w-.05,.11,.002,(0,h-.025,z*(d/2-.0255)),ZN,r=.0005)
    for s in(-1,1):BW(m,'enamel',.024,.15,d,(s*(w/2-.002),h-.03,0),r=.005);BW(m,'steel',.002,.11,d-.05,(s*(w/2-.0155),h-.025,0),ZN,r=.0005);x=s*w/4;BW(m,'enamel',w/2-.05,h-.26,.014,(x,.45,d/2+.004),(.96,.96,.96),r=.005);BW(m,'enamel',w/2-.16,h-.38,.006,(x,.45,d/2+.011),(.9,.9,.9),r=.008);knob9(m,s*.055,.50,d/2+.010,.012,'ceramic',(.96,.94,.90))
    BK_=(.09,.12,.10);x=-w/2+.22;L(m,'black',[(0,h-.07),(.075,h-.07),(.078,h-.055),(.040,h-.04),(.036,h+.05),(.05,h+.06),(.05,h+.28),(.058,h+.285),(.058,h+.30),(.02,h+.31),(0,h+.31)],(x,0,-.12),BK_,24);limb(m,'black',[(x,h+.20,-.08),(x,h+.21,-.01),(x,h+.17,.045),(x,h+.13,.05)],[.05,.042,.036,.036],None,BK_,k=6);T(m,'black',[(x,h+.29,-.12),(x,h+.42,-.12)],.008,8,(.4,.4,.42));limb(m,'black',[(x+.0,h+.42,-.12),(x+.10,h+.44,-.12),(x+.20,h+.38,-.12),(x+.24,h+.22,-.12),(x+.25,h+.12,-.12)],[.03,.026,.022,.022,.028],.016,BK_,k=6);T(m,'black',[(x+.05,h+.27,-.12),(x+.09,h+.43,-.12)],.008,7,BK_)
    return m
def grpot():   # iron pots and a long-handled skillet with feet
    m=M();L(m,'black',[(0,.05),(.07,.05),(.115,.08),(.125,.14),(.108,.19),(.122,.205),(.114,.208),(.10,.19),(.112,.14),(0,.07)],(-.12,0,0),IRO,28);[T(m,'black',[(-.12+.08*np.cos(a),.07,.08*np.sin(a)),(-.12+.095*np.cos(a),0.004,.095*np.sin(a))],.009,7,IRO) for a in(.6,2.7,4.8)];T(m,'black',[(-.12-.115,.19,0),(-.12-.10,.29,0),(-.12,.335,0),(-.12+.10,.29,0),(-.12+.115,.19,0)],.005,7,IRO,k=6)
    L(m,'black',[(0,.055),(.10,.055),(.125,.095),(.119,.096),(.095,.063),(0,.063)],(.17,0,.02),IRO,28);[T(m,'black',[(.17+.08*np.cos(a),.058,.02+.08*np.sin(a)),(.17+.09*np.cos(a),.004,.02+.09*np.sin(a))],.007,7,IRO) for a in(.6,2.7,4.8)];limb(m,'black',[(.28,.085,.04),(.42,.12,.07),(.56,.13,.10)],[.022,.016,.026],.008,IRO,up=(0,1,0) if 0 else (0,0,1),k=5);return m
def grwst():   # wash stand: a hole for the bowl, a shelf for the pitcher, scrolled back
    m=M();w,d,h=.62,.44,.80;ch=(.95,.96,.97);BB=(.24,.36,.60)
    for sx in(-1,1):
        for sz in(-1,1):turn(m,'oak',sx*(w/2-.03),sz*(d/2-.03),0,h-.02,.021,MAH,[(.6,0),(1,.03),(.6,.06),(.9,.20),(1,.27),(1.05,.32),(1.05,.40),(.7,.42),(.95,.60),(.7,.86),(1.05,.90),(1.05,1)],14)
    BW(m,'oak',w,.022,d,(0,h-.011,0),MAH,r=.005,uvrot=True);BW(m,'oak',w-.05,.09,d-.05,(0,h-.066,0),MAH,r=.004,uvrot=True);BW(m,'oak',w-.05,.10,d-.05,(0,.31,0),MAH,r=.004,uvrot=True);knob9(m,0,.31,d/2-.025,.011);q=[(-w/2+.01,h),(w/2-.01,h),(w/2-.01,h+.04),(w*.28,h+.09),(w*.15,h+.15),(-w*.15,h+.15),(-w*.28,h+.09),(-w/2+.01,h+.04)];upr(m,'oak',np.array(q),-d/2,.014,MAH,.004)
    L(m,'ceramic',[(0,h+.005),(.07,h+.005),(.09,h+.03),(.155,h+.095),(.165,h+.10),(.160,h+.106),(.145,h+.10),(.085,h+.045),(0,h+.03)],(0,0,.02),ch,38);ring(m,'ceramic',.156,.003,(0,h+.103,.02),BB,n=38)
    L(m,'ceramic',[(0,.36),(.055,.36),(.06,.37),(.085,.44),(.078,.51),(.045,.57),(.042,.60),(.055,.63),(.050,.63),(.036,.60),(0,.55)],(0,0,0),ch,30,sm=3);T(m,'ceramic',[(.045,.60,0),(.10,.60,0),(.105,.52,0),(.080,.47,0)],.008,8,ch,k=6);ring(m,'ceramic',.0855,.0028,(0,.45,0),BB,n=32);return m
def grtub():   # tin hat tub: a wide brim and a high back
    m=M();n=52;C=(.86,.88,.90);a=np.linspace(0,2*pi,n+1);bk=np.clip(-np.sin(a),0,1)**1.5   # back is towards -z
    pr=[(0,.05,0),(.30,.05,0),(.335,.075,0),(.375,.34,.0),(.40,.42,.30),(.47,.43,.42),(.485,.425,.42),(.470,.418,.42)];P=[];
    for s in(0,1):
        V=[];q=pr if s==0 else pr[:-1]
        V=np.array([((r-(.010 if s else 0))*np.cos(t)*1.0,y+(.010 if s else 0)+h_*b,(r-(.010 if s else 0)+.05*h_*b)*np.sin(t)*1.0) for r,y,h_ in q for t,b in zip(a,bk)]);k=len(q);i=np.arange(k*(n+1)).reshape(k,n+1);A,B_,Q,D=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();F=np.r_[np.c_[A,B_,Q],np.c_[A,Q,D]];nn=smooth(V,F);want=-1 if s==0 else 1;mid=nn[(n+1)*3+n//4];F=F if (mid[2]*want<0) else F[:,::-1];m.add('enamel',V,F,V[:,[0,2]],(1,1,1) if s==0 else (1.0,.99,.96),smooth(V,F))
    for sx in(-1,1):limb(m,'brass',[(sx*.27,.06,.20),(sx*.33,.04,.25),(sx*.31,.004,.24)],.04,.03,GLT,k=4);limb(m,'brass',[(sx*.27,.06,-.20),(sx*.33,.04,-.25),(sx*.31,.004,-.24)],.04,.03,GLT,k=4)
    T(m,'brass',[(-.20,1.06,-.40),(-.18,1.30,-.42),(-.10,1.36,-.40)],.010,8,GLT,k=0) if 0 else None;return m
def grtoi():   # water closet hidden in a panelled mahogany bench, tank on the wall above
    m=M();w,d,h=1.15,.56,.44;BW(m,'oak',w,h-.03,d,(0,(h-.03)/2,0),MAH,r=.004,uvrot=True);BW(m,'oak',w+.03,.03,d+.025,(0,h-.015,.004),MAH,r=.007,uvrot=True);[BW(m,'oak',w/3-.07,h-.16,.010,((i-1)*w/3,h/2-.02,d/2+.002),tuple(np.array(MAH)*1.2),r=.008) for i in range(3)]
    q=wavy(.205,.225,(),44,2.2);slab(m,'oak',q,h,.022,tuple(np.array(MAH)*1.1),.007);slab(m,'ceramic',q*[.62,.66],h+.0215,.0025,(.96,.97,.97),.0008);slab(m,'ceramic',q*[.50,.54],h+.0235,.0015,(.60,.70,.74),.0005);o=M();upr(o,'oak',np.array(q)*[1,1]+[0,.235],0,.018,MAH,.006);m.merge(o,(0,h+.022,-d/2+.095),rx=-.10)
    BW(m,'oak',.52,.30,.20,(0,1.75,-d/2+.10),MAH,r=.006,uvrot=True);BW(m,'oak',.56,.025,.23,(0,1.905,-d/2+.112),MAH,r=.006,uvrot=True);BW(m,'oak',.40,.18,.008,(0,1.75,-d/2+.202),tuple(np.array(MAH)*1.2),r=.006);T(m,'brass',[(0,1.60,-d/2+.06),(0,h+.40,-d/2+.045)],.017,12,GLT);T(m,'brass',[(.22,1.74,-d/2+.21),(.22,1.05,-d/2+.21)],.0032,5,GLT);L(m,'ceramic',[(0,.94),(.013,.95),(.017,.985),(.010,1.03),(0,1.05)],(.22,0,-d/2+.21),(.96,.95,.92),16);T(m,'brass',[(.20,1.76,-d/2+.19),(.22,1.74,-d/2+.21)],.005,6,GLT);return m
def grflt():   # flat irons and a stand
    m=M()
    for x,z,r in((-.09,0,.3),(.09,.01,-.2)):o=M();q=np.array([(-.045,-.075),(.045,-.075),(.050,.0),(.030,.055),(0,.090),(-.030,.055),(-.050,0)]);slab(o,'black',q,0,.030,(.16,.16,.17),.006);T(o,'black',[(0,.028,.040),(0,.085,.035),(0,.095,0),(0,.085,-.045),(0,.028,-.05)],.009,8,(.13,.13,.14),k=6);m.merge(o,(x,0,z),ry=r)
    return m
# ---------- porch and garden
def grpla():   # square paneled planter with a clipped tree
    m=M();w,h=.46,.46;BW(m,'enamel',w-.04,h-.04,w-.04,(0,.06+(h-.04)/2,0),r=.004)
    for sx in(-1,1):
        for sz in(-1,1):BW(m,'enamel',.05,h+.04,.05,(sx*(w/2-.02),(h+.04)/2,sz*(w/2-.02)),r=.005);S(m,'enamel',.030,(sx*(w/2-.02),h+.062,sz*(w/2-.02)),n=14)
    for s in(-1,1):
        for y in(.09,h-.01):BW(m,'enamel',w-.06,.05,.018,(0,y,s*(w/2-.012)),r=.004);BW(m,'enamel',.018,.05,w-.06,(s*(w/2-.012),y,0),r=.004)
        for q in(-1,1):o=M();limb(o,'enamel',[(-.17,.10*q,0),(.17,-.10*q,0)],.022,.010,k=0,sq=6,n=8);m.merge(o,(0,h/2+.04,s*(w/2-.016)));m.merge(o,(s*(w/2-.016),h/2+.04,0),ry=pi/2)
    BW(m,'soil',w-.07,.02,w-.07,(0,h+.005,0),r=.004);T(m,'oak',[(0,h,0),(.008,h+.30,.004),(0,h+.60,0)],.018,8,(.44,.32,.22));g=rnd(12)
    for i in range(520):u=2*g.rand()-1;a=g.rand()*2*pi;r=np.sqrt(1-u*u);R=.238*(1+.06*g.rand());b=(R*r*np.cos(a),h+.78+R*u,R*r*np.sin(a));leaf(m,b,-a+pi/2 if 0 else a,.1+u*.8,.042,.030,(.20+.08*g.rand(),.36+.10*g.rand(),.15),droop=.3,nt=3,ns=2)
    S(m,'leafm',.245,(0,h+.78,0),(.12,.22,.09),n=20);return m
def grhit():   # hitching post with a ring, and a stone step to climb down from a carriage
    m=M();L(m,'black',[(0,0),(.085,0),(.085,.04),(.05,.06),(.045,.14),(.036,.18),(.032,.80),(.045,.84),(.045,.87),(.03,.89),(.055,.94),(.058,.98),(.035,1.03),(0,1.05)],(-.42,0,0),IRO,24,sm=0);[ring(m,'black',.045,.007,(-.42+s*.075,.93,0),IRO,n=20,rx=pi/2) for s in(-1,1)];BW(m,'granite',.62,.20,.42,(.18,.10,0),r=.014);BW(m,'granite',.40,.18,.40,(.29,.285,0),r=.014);return m
def gricb():   # iron garden bench cast as crossed branches
    m=M();w=1.15;h=.42;G=(1,1,1)
    for s in(-1,1):x=s*(w/2);limb(m,'enamel',[(x,h,.17),(x+s*.02,h*.5,.20),(x+s*.05,.01,.26)],[.03,.026,.034],None,G,k=5);limb(m,'enamel',[(x,h,-.17),(x+s*.02,h*.5,-.22),(x+s*.05,.01,-.30)],[.03,.026,.034],None,G,k=5);limb(m,'enamel',[(x,h+.40,-.25),(x+s*.03,h+.26,-.10),(x+s*.04,h+.22,.08),(x+s*.03,h+.20,.20),(x+s*.01,h+.08,.21),(x,h,.17)],.026,None,G,k=6,up=(1,0,0))
    for z in np.linspace(-.17,.19,9):BW(m,'enamel',w+.02,.010,.026,(0,h,z),G,r=.003,seg=.1)
    limb(m,'enamel',[(-w/2,h+.40,-.25),(-w*.25,h+.46,-.265),(0,h+.50,-.27),(w*.25,h+.46,-.265),(w/2,h+.40,-.25)],.026,None,G,k=6);T(m,'enamel',[(-w/2,h+.02,-.18),(w/2,h+.02,-.18)],.009,7,G)
    for i in range(-4,5):x=i*.125;t=(h+.47-abs(i)*.012);limb(m,'enamel',[(x,h+.02,-.18),(x+.05*np.sin(i*1.7),h+.18,-.205),(x-.05*np.sin(i*1.7),h+.32,-.235),(x,t,-.265)],.013,None,G,k=6);S(m,'enamel',.019,(x+.045*np.sin(i*1.7),h+.18,-.200),G,n=9);[limb(m,'enamel',[(x-.05*np.sin(i*1.7),h+.32,-.235),(x-.05*np.sin(i*1.7)+q*.028,h+.355,-.236),(x-.05*np.sin(i*1.7)+q*.05,h+.35,-.238)],[.006,.026,.004],.006,G,k=4) for q in(-1,1)]
    return m
def grwel():   # well with a little roof
    m=M();R=.52;n=18
    for j in range(5):
        for i in range(n):a=(i+.5*(j%2))*2*pi/n;g=.86+.16*abs(np.sin(i*3.1+j*1.7));o=M();BW(o,'fstone',.172,.150,.15,(0,.078+j*.155,R),(g,g,g*.98),r=.018);m.merge(o,ry=a)
    slab(m,'stone',np.array([((R+.11)*np.cos(a),(R+.11)*np.sin(a)) for a in np.linspace(0,2*pi,49)[:-1]]),.775,.02,(.50,.50,.50),.004) if 0 else [ (lambda o:m.merge(o,ry=(i*2*pi/n)))( (lambda o:(BW(o,'stone',.21,.055,.22,(0,.80,R),(.80,.79,.76),r=.012),o)[1])(M())) for i in range(n)]
    cy(m,'matte',R-.05,.02,(0,.28,0),(.03,.05,.06),n=40)
    W=(.95,.95,.93)
    for s in(-1,1):BW(m,'enamel',.10,1.30,.10,(s*(R),1.45,0),r=.006);o=M();BW(o,'rslate',1.42,.035,.72,(0,0,.33),r=.004);m.merge(o,(0,2.42,0),rx=.72) if s>0 else m.merge(o,(0,2.42,0),rx=.72,ry=pi);q=np.array([(-.50,0),(.50,0),(0,.42)]);o=M();upr(o,'enamel',q,-.02,.04,(1,1,1),.004);m.merge(o,(s*.58,1.985,0),ry=pi/2)
    BW(m,'enamel',1.12,.09,.09,(0,2.02,0),r=.005) if 0 else None;o=M();cy(o,'oak',.055,.98,(0,-.49,0),(.60,.44,.30),n=18);m.merge(o,(0,1.58,0),rz=pi/2);T(m,'black',[(.52,1.58,0),(.66,1.58,0),(.66,1.40,0),(.76,1.40,0)],.012,8,IRO)
    [ring(m,'jute',.060,.008,(0,0,0),n=20) for _ in()];[ (lambda o:m.merge(o,(x,1.58,0),rz=pi/2))((lambda o:(ring(o,'jute',.061,.009,(0,0,0),(.85,.72,.50),n=22,q=6),o)[1])(M())) for x in np.linspace(-.07,.07,8)];T(m,'jute',[(.0,1.53,.055),(0,1.20,.055)],.009,6,(.85,.72,.50))
    L(m,'oak',[(0,.90),(.10,.90),(.125,1.10),(.115,1.10),(.095,.92),(0,.92)],(0,0,.055),(.66,.48,.32),20);[ring(m,'black',r,.005,(0,y,.055),IRO,n=24) for r,y in((.106,.94),(.121,1.06))];T(m,'black',[(-.12,1.08,.055),(0,1.21,.055),(.12,1.08,.055)],.005,6,IRO,k=5);return m
# ---------- the list
KM29={};DN='Federal'
add12(DN,'Sofas & chairs',[('gr_sof','Scroll-arm sofa','couch settee mahogany velvet parlor empire',grsof,FB9),('gr_rec','Grecian couch','chaise daybed fainting couch mahogany velvet empire',grrec,FB9),('gr_cha','Sabre-leg chair','dining side chair mahogany greek klismos velvet',grcha,FB9),('gr_arm','Sabre-leg armchair','dining desk chair mahogany greek velvet',grarm,FB9),('gr_win','Hoop-back Windsor chair','kitchen dining spindle painted wood',grwin,PT9),('gr_wis','Windsor bench','settee hall porch entry spindle painted wood',grwis,PT9),('gr_roc','Boston rocker','rocking chair painted wood bedroom porch',grroc,['#3a3a36','#8f3b30','#7f9a86','#d9c9a0']),('gr_lad','Ladder-back chair with a rush seat','kitchen side chair painted wood',grlad,PT9),('gr_sto','Crossed-curve stool','bench seat mahogany velvet hall bedroom',grsto,FB9)])
add12(DN,'Tables',[('gr_ped','Two-pedestal dining table','mahogany brass seats eight',grped,WD9),('gr_rnd','Round pedestal table','breakfast dining mahogany tilt',grrnd,WD9),('gr_cen','Marble center table','parlor hall round scroll mahogany',grcen,WD9),('gr_pem','Drop-leaf table','pembroke side breakfast mahogany folding',grpem,WD9),('gr_pie','Pier table with a mirror below','console hall marble columns mahogany',grpie,WD9),('gr_sew','Lyre work table','sewing side nightstand drawers mahogany',grsew,WD9),('gr_cdl','Candle stand','small side table tripod mahogany',grcdl,WD9),('gr_lib','Lyre library table','desk writing leather mahogany study',grlib,WD9)])
add12(DN,'Storage',[('gr_chs','Column-front chest of drawers','bureau dresser mahogany bedroom lion',grchs,WD9),('gr_drs','Dressing chest with a tilting mirror','bureau vanity dresser mahogany bedroom',grdrs,WD9),('gr_sec','Secretary with pointed glass doors','desk bookcase gothic mahogany study',grsec,WD9),('gr_sid','Column sideboard','buffet server marble mahogany dining',grsid,WD9),('gr_war','Column wardrobe','armoire closet mahogany bedroom',grwar,WD9),('gr_blk','Painted blanket chest','trunk folk tulips bedroom',grblk,PT9),('gr_cup','Corner cupboard','china cabinet glass door dining gothic',grcup,PT9),('gr_pis','Pie safe with punched tin doors','cupboard kitchen larder painted',grpie_,PT9),('gr_bkc','Open bookcase with a cornice','shelves library mahogany',grbkc,WD9),('gr_box','Stack of oval boxes','bentwood round lidded storage painted',grbox)])
add12(DN,'Beds',[('gr_sle','Sleigh bed','queen bedroom scroll mahogany',grsle,FB9),('gr_fou','Four-poster with an arched canopy','queen bedroom field bed pineapple mahogany',grfou,FB9),('gr_cra','Hooded cradle','baby nursery bed rocking wood',grcra,WD9)])
add12(DN,'Heating and cooling',[('gr_man','Column mantelpiece with a wood fire','fireplace hearth marble parlor andirons',grman,CR9),('gr_khe','Cooking hearth with a bake oven','fireplace kitchen brick kettle crane',grkhe),('gr_fen','Brass fender','fireplace hearth guard',grfen)])
add12(DN,'Lamps',[('gr_chd','Gilt ring chandelier','light ceiling candle chain parlor dining',grcha3),('gr_hal','Glass bell lantern','light ceiling candle hall entry',grhal)],'c')
add12(DN,'Lamps',[('gr_sco','Mirror-back sconce','wall light candle gilt parlor hallway',grsco)],'w')
add12(DN,'Lamps',[('gr_lam','Oil lamp with a frosted globe','light brass marble parlor bedroom table',grlam),('gr_ast','Two-arm reading lamp','light brass green shade desk study table',grast),('gr_cst','Pair of brass candlesticks','candle dining mantel table',grcst),('gr_lan','Pierced tin lantern','candle light barn porch',grlan)])
add12(DN,'Wall art',[('gr_mir','Round convex mirror','looking glass gilt balls hallway parlor',grmir),('gr_pgl','Column mirror with a painted scene','looking glass gilt pier farm hallway',grpgl),('gr_sam','Cross-stitch sampler','alphabet embroidery house framed',grsam)],'w')
add12(DN,'Little things',[('gr_bel','Row of bells, one for each room','kitchen brass spring call',grbel)],'w')
add12(DN,'Little things',[('gr_tcl','Tall case clock','grandfather floor time mahogany hall',grtcl,WD9),('gr_shc','Shelf clock with painted glass','mantel time mahogany columns',grshc,WD9),('gr_jug','Stoneware jug and crock','pottery blue flower kitchen',grjug),('gr_urn','Pair of knife urns','sideboard dining silverware mahogany',grurn,WD9),('gr_tea','Silver tea set','teapot sugar cream tray dining',grtea),('gr_mug','Pewter mugs and charger','plate cups dining kitchen',grmgs),('gr_ink','Inkstand with quills','desk writing pen feather',grink),('gr_app','Wooden bowl of apples','fruit kitchen table',grspi),('gr_bas','Splint basket','gathering handle kitchen woven',grbst),('gr_chn','Butter churn','kitchen dairy wood barrel',grchn),('gr_irn','Pair of flat irons','laundry pressing iron',grflt)])
add12(DN,'Kitchen',[('gr_dre','Dresser with blue-edged plates','hutch cupboard china shelves painted',grdre,PT9),('gr_ran','Step-top iron cookstove','range oven wood burning black',grran),('gr_dry','Trough sink with a hand pump','dry sink basin cupboard painted zinc',grdry,PT9),('gr_pot','Iron pot and footed skillet','pan cooking hearth kettle',grpot)])
add12(DN,'Bathroom',[('gr_wst','Wash stand with bowl and pitcher','basin sink mahogany bedroom',grwst,WD9),('gr_tub','Tin hat bath','tub bathtub high back enamel',grtub,['#efe9da','#7f9a86','#8f3b30','#3f5a6a']),('gr_toi','Paneled bench toilet','water closet mahogany pull chain',grtoi,WD9)])
add12(DN,'Garden',[('gr_pla','Paneled planter with a round tree','topiary bay porch entry',grpla,['#efe9da','#3f5a4a','#3a3a36']),('gr_hit','Hitching post and carriage step','horse iron granite street front',grhit),('gr_icb','Iron branch bench','garden seat cast iron porch',gricb,['#efe9da','#2f4a3a','#3a3a36']),('gr_wel','Well with a little roof','water bucket stone garden',grwel,['#efe9da','#8f3b30','#7f9a86'])])
KM29.update({i:'velvet' for i in 'gr_sof gr_rec gr_cha gr_arm gr_sto gr_sle gr_fou'.split()})
KM29.update({i:'oak' for i in 'gr_ped gr_rnd gr_cen gr_pem gr_pie gr_sew gr_cdl gr_lib gr_chs gr_drs gr_sec gr_sid gr_war gr_bkc gr_cra gr_tcl gr_shc gr_urn gr_wst gr_toi'.split()})
KM29.update({i:'enamel' for i in 'gr_win gr_wis gr_roc gr_lad gr_blk gr_cup gr_pis gr_dre gr_dry gr_tub gr_pla gr_icb gr_wel'.split()});KM29['gr_man']='white'
LAMP.update(gr_chd=(0,2.3),gr_hal=(0,1.5),gr_sco=(1,.9),gr_lam=(0,.8),gr_ast=(1,.9),gr_cst=(0,.12),gr_lan=(0,.25),gr_man=(0,1.3),gr_khe=(0,1.3))
