"""For the panel apartment house: courtyard and small apartments of the 1960s to 80s (kit2's namespace, after kit63). Our own designs; no writing, no emblems, no makers."""
K64=len(KIT12);SW,SW2,SRD,SCR,SGN,SBL=(.30,.14,.065),(.40,.21,.10),(.50,.055,.05),(.82,.76,.62),(.14,.30,.20),(.20,.42,.62)
def sb_wal():   # glass-front wall unit, the pride of the living room
    m=M();W=2.9;b0(m,'gloss',W,.06,.42,0,.03,0,(.05,.03,.02),r=.003)
    for i in range(6):b0(m,'gloss',.022,2.02,.42,-W/2+.011+(W-.022)*i/5,1.07,0,SW,r=.003)
    for y in(.07,.80,2.07):b0(m,'gloss',W,.022,.42,0,y,0,SW,r=.003)
    b0(m,'gloss',W-.02,2.0,.012,0,1.07,-.20,SW2,r=.002);w=(W-.022)/5
    for i in range(5):
        x=-W/2+.011+w*(i+.5)
        if i!=2:[(b0(m,'gloss',w/2-.018,.68,.018,x+s*w/4,.435,.212,SW2,r=.004),S(m,'brass',.012,(x+s*.03,.44,.228),(.9,.8,.5),n=9)) for s in(-1,1)]
        else:[(b0(m,'gloss',w-.028,.215,.018,x,.20+.232*k,.212,SW2,r=.004),b0(m,'brass',.12,.010,.014,x,.20+.232*k,.228,(.9,.8,.5),r=.003)) for k in range(3)]
        if i in(0,4):b0(m,'gloss',w-.03,1.22,.018,x,1.435,.212,SW2,r=.004);cY(m,'brass',.007,.14,x+(.20 if i==0 else -.20),1.32,.228,(.9,.8,.5),n=8)
        if i in(1,3):
            [b0(m,'clear',w-.03,.008,.34,x,y,.01,(.85,.95,.95),r=.002) for y in(1.22,1.62)];[b0(m,'clear',w/2-.012,1.18,.006,x+s*w/4,1.435,.205,(.9,.97,.97),r=.002) for s in(-1,1)]
            for y in(.815,1.226,1.626):
                for k in range(5):gx=x-.20+.10*k;h=.10 if (k+i)%2 else .14;L(m,'clear',[(0,0),(.026,.002),(.006,.012),(.006,h*.45),(.032,h*.62),(.034,h),(.031,h),(.028,h*.64),(0,h*.5)],(gx,y,.02+.05*(k%2)),(.95,.98,1.),n=12)
        if i==2:
            b0(m,'gloss',w-.03,.022,.40,x,1.50,0,SW,r=.003);R=np.random.RandomState(3);u=x-w/2+.03
            while u<x+w/2-.06:q=.022+.018*R.rand();h=.20+.05*R.rand();b0(m,'gloss',q-.002,h,.16,u+q/2,1.512+h/2,.05,((.42,.07,.05),(.10,.22,.16),(.14,.18,.34),(.55,.38,.12),(.30,.13,.07))[int(R.rand()*5)],r=.003);[pb9(m,'brass',q*.7,.004,.001,u+q/2,1.512+h*f,.1305,(.9,.75,.4)) for f in(.2,.8)];u+=q
            b0(m,'gloss',.40,.28,.24,x,.955,.02,(.07,.065,.06),r=.012);b0(m,'gloss',.26,.21,.01,x-.05,.96,.142,(.10,.12,.12),r=.02);[cZ(m,'steel',.016,.014,x+.14,.90+.055*k,.142,(.7,.7,.7),n=12) for k in range(3)]
    return m
def ornr(m,W,H_,at,F,big=.10):   # an all-over carpet ornament laid on a flat ground: borders, a medallion, corners, small flowers; at: (u,v,layer)->point box
    b=lambda u,v,w,h,c,k:pb9(m,'wool',*F(w,h),*at(u,v,k),c);N_,IV_,OC=(.06,.075,.15),(.78,.68,.48),(.62,.36,.10)
    b(0,0,W,H_,SRD,0);[b(s*(W/2-d),0,t,H_-2*d+t,c,1) or b(0,s*(H_/2-d),W-2*d+t,t,c,1) for d,t,c in((.045,.05,N_),(.16,.10,N_),(.095,.012,IV_),(.225,.012,IV_)) for s in(-1,1)]
    for k,(rx,ry,c) in enumerate(((.34,.24,N_),(.30,.21,IV_),(.28,.19,SRD),(.17,.12,N_),(.13,.09,OC),(.07,.05,IV_))):
        for i in range(9):t=(i-4)/4.5;hw=rx*W*.62*(1-abs(t))**.8;b(0,t*ry*H_,2*hw,ry*H_/4.4,c,2+k*.6)
    for sx in(-1,1):
        for sy in(-1,1):
            for k in range(5):b(sx*(W/2-.24-.05*k),sy*(H_/2-.25-.02),.05,.30*(1-k/5)*H_*.7,N_ if k%2==0 else IV_,2) if 0 else b(sx*(W/2-.235-.035*k),sy*(H_/2-.235-.10*(1-k/5)*H_*.5),.034,.20*(1-k/5)*H_,(N_,IV_)[k%2],2)
    n=round((W-.3)/.13)
    for i in range(n):
        u=-W/2+.16+(W-.32)*(i+.5)/n
        for s in(-1,1):b(u,s*(H_/2-.16),.05,.05,(OC,IV_)[i%2],3);b(u,s*(H_/2-.16),.022,.085,(IV_,OC)[i%2],3.4)
    n=round((H_-.3)/.13)
    for i in range(n):
        v=-H_/2+.16+(H_-.32)*(i+.5)/n
        for s in(-1,1):b(s*(W/2-.16),v,.05,.05,(OC,IV_)[i%2],3);b(s*(W/2-.16),v,.085,.022,(IV_,OC)[i%2],3.4)
    R=np.random.RandomState(5)
    for i in range(9):
        for j in range(6):
            u,v=(i-4)*(W-.6)/8.4,(j-2.5)*(H_-.6)/5.2
            if (u/(W*.23))**2+(v/(H_*.27))**2<1.15 or (abs(u)>W*.32 and abs(v)>H_*.24):continue
            b(u,v,.045,.012,OC,2);b(u,v,.012,.045,OC,2.3);b(u,v,.016,.016,IV_,2.8)
def sb_crp():m=M();b0(m,'wool',2.0,1.36,.010,0,0,.006,SRD,r=.003);ornr(m,2.0,1.36,lambda u,v,k:(u,v,.0118+.0006*k),lambda w,h:(w,h,.0008));[T(m,'wool',[(x,-.68,.006),(x,-.735,.008)],.004,4,SCR) for x in np.linspace(-.97,.97,44)];return m
def sb_run():m=M();b0(m,'wool',2.5,.008,1.7,0,.005,0,SRD,r=.003);ornr(m,2.5,1.7,lambda u,v,k:(u,.0095+.0006*k,-v),lambda w,h:(w,.0008,h));return m
def sb_sof():   # sofa that opens into a bed, thin wooden arms
    m=M();W=1.96;C=(.50,.20,.07);b0(m,'gloss',W,.10,.74,0,.19,0,SW,r=.006);[cY(m,'gloss',.017,.15,x,0,z,(.04,.03,.02),n=9) for x in(-W/2+.10,W/2-.10) for z in(-.30,.30)]
    BW(m,'wool',W-.10,.17,.72,(0,.325,.02),C,r=.05,puff=.012,seg=.12);o=M();BW(o,'wool',W-.10,.42,.13,(0,0,0),C,r=.05,puff=.012,seg=.12);m.merge(o,(0,.60,-.30),rx=-.20)
    for s in(-1,1):T(m,'gloss',rnd0([(s*(W/2-.0),.20,.33),(s*(W/2-.0),.56,.36),(s*(W/2-.0),.58,-.32)],.06),.022,8,SW2,k=1)
    [pb9(m,'wool',.006,.003,.68,x,.417,.02,(.32,.11,.035)) for x in np.linspace(-.78,.78,7)];[S(m,'wool',.014,(x,.62,-.212),(.32,.11,.035),n=7) for x in np.linspace(-.78,.78,7)];return m
def sb_arm():   # slim armchair of the 1960s
    m=M();C=(.10,.28,.24)
    for s in(-1,1):T(m,'gloss',rnd0([(s*.29,.0,.30),(s*.28,.55,.25),(s*.28,.57,-.18),(s*.29,.0,-.33)],.05),.018,9,SW2,k=1)
    BW(m,'wool',.52,.11,.52,(0,.36,.02),C,r=.035,puff=.015,seg=.10);o=M();BW(o,'wool',.52,.50,.09,(0,0,0),C,r=.035,puff=.015,seg=.10);m.merge(o,(0,.63,-.27),rx=-.26);[cX(m,'gloss',.012,.56,0,.29,z,SW2,n=8) for z in(-.20,.24)];return m
def sb_tbl():   # book table: a narrow cabinet whose sides fold up into a table for ten
    m=M();b0(m,'gloss',.30,.72,.82,0,.36,0,SW,r=.004);b0(m,'gloss',1.66,.022,.84,0,.742,0,SW2,r=.004)
    for s in(-1,1):[T(m,'gloss',[(s*.74,0,z),(s*.70,.73,z)],.014,8,SW) for z in(-.34,.34)];b0(m,'gloss',.018,.05,.72,s*.71,.70,0,SW,r=.003);pb9(m,'gloss',.004,.001,.84,s*.152,.7532,0,(.12,.05,.02))
    return m
def sb_frg():   # round-shouldered small refrigerator
    m=M();BW(m,'gloss',.58,1.30,.54,(0,.72,0),(.86,.84,.77),r=.07,puff=.012,seg=.12);b0(m,'black',.50,.10,.44,0,.05,0,(.05,.05,.05),r=.01);b0(m,'gloss',.50,.96,.030,0,.86,.275,(.88,.86,.79),r=.014);b0(m,'gloss',.50,.16,.028,0,.24,.274,(.80,.78,.71),r=.012);T(m,'steel',[(.18,.98,.292),(.18,1.0,.325),(.18,1.14,.325),(.18,1.16,.292)],.012,9,(.8,.8,.82),k=3);b0(m,'steel',.16,.016,.006,-.12,1.24,.292,(.8,.8,.82),r=.002);return m
def sb_stv():   # narrow four-burner gas stove
    m=M();W=.50;b0(m,'gloss',W,.80,.54,0,.45,0,(.88,.87,.83),r=.010);[b0(m,'black',.04,.05,.04,x,.025,z,(.05,.05,.05),r=.004) for x in(-.21,.21) for z in(-.22,.22)];b0(m,'gloss',W-.05,.40,.020,0,.42,.278,(.90,.89,.85),r=.010);b0(m,'black',.26,.16,.006,0,.45,.290,(.03,.03,.035),r=.02);cX(m,'steel',.010,.36,0,.655,.305,(.8,.8,.82),n=9);b0(m,'gloss',W-.05,.14,.018,0,.15,.277,(.86,.85,.81),r=.008)
    b0(m,'gloss',W,.012,.54,0,.856,0,(.90,.89,.86),r=.004)
    for x in(-.12,.12):
        for z in(-.13,.13):cY(m,'black',.045,.016,x,.862,z,(.06,.06,.06),n=16);[b0(m,'black',.19 if q else .010,.010,.010 if q else .19,x,.892,z,(.04,.04,.04),r=.002) for q in(0,1)];[cY(m,'black',.005,.030,x+dx,.862,z+dz,(.04,.04,.04),n=6) for dx,dz in((.09,0),(-.09,0),(0,.09),(0,-.09))]
    [(cZ(m,'gloss',.020,.022,-.19+.095*k,.765,.27,(.05,.05,.05),n=14)) for k in range(5)];b0(m,'gloss',W,.36,.012,0,1.04,-.262,(.90,.89,.86),r=.006);return m
def sb_tea():   # glasses of tea in metal holders, sugar, a lemon, a kettle
    m=M();cY(m,'steel',.21,.008,0,0,0,(.78,.78,.80),n=36);ring(m,'steel',.21,.006,(0,.010,0),(.8,.8,.82),n=36,q=6)
    for x,z in((-.10,.06),(.02,.12)):
        cY(m,'gloss',.028,.060,x,.014,z,(.36,.11,.015),n=18);L(m,'clear',[(.032,0),(.034,.105),(.031,.105),(.029,.0)],(x,.012,z),(.95,.98,1.),n=18);[ring(m,'brass',.0355,.0028,(x,y,z),(.85,.80,.68),n=20,q=6) for y in(.014,.070)]
        for i in range(14):a=i*pi/7;T(m,'brass',[(x+.0355*np.cos(a),.014,z+.0355*np.sin(a)),(x+.0355*np.cos(a+.45),.070,z+.0355*np.sin(a+.45))],.0014,4,(.85,.80,.68));T(m,'brass',[(x+.0355*np.cos(a),.014,z+.0355*np.sin(a)),(x+.0355*np.cos(a-.45),.070,z+.0355*np.sin(a-.45))],.0014,4,(.85,.80,.68))
        T(m,'brass',[(x-.036,.066,z),(x-.066,.062,z),(x-.062,.028,z),(x-.036,.022,z)],.0032,6,(.85,.80,.68),k=4);T(m,'steel',[(x+.01,.03,z),(x+.025,.135,z-.01)],.0022,6,(.8,.8,.82))
    L(m,'gloss',[(0,0),(.066,0),(.086,.035),(.080,.085),(.045,.115),(.045,.122),(0,.130)],(.06,.008,-.07),(.12,.28,.52),n=28);S(m,'black',.011,(.06,.146,-.07),(.03,.03,.03),n=9);T(m,'gloss',[(.13,.055,-.07),(.175,.085,-.07),(.19,.125,-.07)],.012,8,(.12,.28,.52),k=4);T(m,'black',[(.02,.115,-.07),(.025,.19,-.07),(.095,.19,-.07),(.10,.115,-.07)],.006,7,(.03,.03,.03),k=4);[S(m,'gloss',.012,(.06+.03*np.cos(a)*1.9,.062,-.07+.076*np.sin(a)),(.85,.86,.88),n=6) for a in(1.0,1.57,2.1)]
    [b0(m,'gloss',.014,.010,.018,-.11+.015*(i%3),.016+.010*(i//3),-.08+.02*(i%2),(.92,.91,.88),r=.002) for i in range(7)];cY(m,'gloss',.024,.005,-.03,.012,-.13,(.90,.76,.12),n=16);cY(m,'gloss',.020,.0055,-.03,.012,-.13,(.94,.87,.42),n=16);return m
def sb_jar():   # pickles and preserves in glass jars
    m=M();R=np.random.RandomState(1)
    for i,(x,z,r,h,c,k) in enumerate(((-.17,0,.066,.21,(.22,.28,.07),0),(0,-.02,.066,.21,(.62,.07,.03),1),(.165,0,.056,.17,(.55,.24,.02),2),(-.08,.13,.045,.12,(.28,.02,.05),2),(.09,.12,.045,.12,(.62,.32,.04),2))):
        L(m,'clear',[(r*.92,0),(r,.012),(r,h*.80),(r*.66,h*.94),(r*.66,h),(r*.60,h),(r*.60,h*.93),(r*.94,h*.78),(r*.94,.014)],(x,0,z),(.93,.98,.96),n=22);cY(m,'gloss',r*.70,.014,x,h-.006,z,((.80,.62,.22),(.70,.70,.72))[i%2],n=20)
        if k==0:[S(m,'gloss',.017,(x+r*.62*np.cos(a*1.26),.045+.075*(a//5),z+r*.62*np.sin(a*1.26)),c,sy=2.1,n=8) for a in range(10)]
        elif k==1:[S(m,'gloss',.022,(x+r*.60*np.cos(a*1.26+.5*(a//5)),.030+.045*(a//5),z+r*.60*np.sin(a*1.26+.5*(a//5))),c,n=9) for a in range(18)]
        else:cY(m,'gloss',r*.92,h*.72,x,.010,z,c,n=18)
    return m
def sb_avo():   # net bag of potatoes, onions and a loaf, hung by its handles
    m=M();R=np.random.RandomState(6);C=(.18,.30,.20)
    for i in range(16):a,y=i*2.4,-.545+.017*i;q=(.030 if i<3 else .055 if i<6 else .070)+.008*np.sin(i);S(m,'gloss',.036+.010*R.rand(),(q*np.cos(a),y,q*.8*np.sin(a)),((.46,.32,.18),(.42,.30,.18),(.60,.30,.08))[i%3],sy=.85,n=8)
    BW(m,'gloss',.10,.24,.09,(.02,-.26,.0),(.42,.21,.07),r=.035,puff=.01,seg=.06)
    P=lambda a,t:(np.cos(a)*(.012+.128*np.sin(pi*min(1,t*1.12))**.75),-.10-.56*t,np.sin(a)*(.012+.115*np.sin(pi*min(1,t*1.12))**.75))
    for i in range(14):
        for s in(-1,1):T(m,'cord',[P(i*pi/7+s*.9*t,t) for t in np.linspace(0,.89,9)],.0018,4,C)
    [T(m,'cord',[(0,0,0),(s*.03,-.05,0),(0,-.11,0)],.0045,6,C,k=4) for s in(-1,1)];return m
def sb_lmp():   # ceiling light of three frosted cones
    m=M();cY(m,'brass',.055,.03,0,-.03,0,(.85,.72,.40),n=22);cY(m,'brass',.009,.24,0,-.26,0,(.85,.72,.40),n=9)
    for i,c in enumerate(((.95,.88,.72),(.85,.38,.16),(.40,.62,.52))):a=i*2*pi/3+.4;x,z=.20*np.cos(a),.20*np.sin(a);T(m,'brass',[(0,-.24,0),(x*.6,-.22,z*.6),(x,-.29,z)],.008,8,(.85,.72,.40),k=4);L(m,'shade',[(0,0),(.028,0),(.032,-.03),(.085,-.17),(.080,-.17),(.026,-.03),(0,-.02)][::-1],(x,-.285,z),c,n=22);S(m,'glow',.028,(x,-.40,z),(1,.9,.7),n=10)
    return m
def sb_flr():   # floor lamp with a fringed fabric shade and a little table
    m=M();cY(m,'gloss',.15,.03,0,0,0,SW,n=26);cY(m,'brass',.011,1.42,0,.03,0,(.85,.72,.40),n=10);cY(m,'gloss',.20,.018,0,.55,0,SW2,n=28);L(m,'shade',[(.13,1.62),(.25,1.32),(.245,1.32),(.125,1.62)][::-1],(0,0,0),(.92,.48,.16),n=30);S(m,'glow',.035,(0,1.45,0),(1,.9,.7),n=10)
    for i in range(48):a=i*pi/24;T(m,'cord',[(.248*np.cos(a),1.325,.248*np.sin(a)),(.250*np.cos(a),1.255,.250*np.sin(a))],.003,4,(.80,.62,.30))
    return m
def sb_rad():   # little wall loudspeaker with one knob
    m=M();b0(m,'gloss',.26,.16,.065,0,0,.034,(.78,.72,.58),r=.022);b0(m,'wool',.17,.12,.004,-.03,0,.068,(.46,.36,.20),r=.01);[pb9(m,'gloss',.004,.115,.003,-.10+.02*i,0,.071,(.62,.52,.34)) for i in range(8)];cZ(m,'gloss',.017,.016,.092,-.03,.066,(.12,.07,.04),n=16);return m
def sb_bch():   # plank bench by the entrance
    m=M()
    for s in(-1,1):b0(m,'concr',.10,.40,.42,s*.62,.20,0,(.72,.71,.68),r=.01);b0(m,'concr',.09,.48,.10,s*.62,.60,-.19,(.72,.71,.68),r=.01)
    for k in range(4):b0(m,'pine',1.6,.032,.092,0,.416,-.15+.105*k,(SGN,(.20,.40,.26))[k%2],r=.006)
    for k in range(2):b0(m,'pine',1.6,.10,.030,0,.60+.15*k,-.125,(SGN,(.20,.40,.26))[k%2],r=.006)
    return m
def sb_rug():   # steel frame for beating carpets, with one hung over it
    m=M()
    for x in(-1.0,1.0):cY(m,'steel',.035,1.62,x,0,0,(.42,.46,.44),n=12)
    [cX(m,'steel',.030,2.08,0,y,0,(.42,.46,.44),n=12) for y in(1.60,.80)];q=M();b0(q,'wool',1.24,1.02,.010,0,0,0,SRD,r=.003);ornr(q,1.24,1.02,lambda u,v,k:(u,v,.0058+.0006*k),lambda w,h:(w,h,.0008));m.merge(q,(-.10,1.115,.042));b0(m,'wool',1.24,.82,.010,-.10,1.215,-.040,(.42,.05,.045),r=.003);b0(m,'wool',1.24,.012,.09,-.10,1.632,0,SRD,r=.004)
    o=M();T(o,'rattan',[(0,-.30,0),(0,.14,0)],.012,7,(.7,.5,.28));[T(o,'rattan',[(0,.14,0),(s*.10,.24,0),(s*.07,.38,0),(0,.30,0),(-s*.05,.22,0),(0,.14,0)],.008,6,(.7,.5,.28),k=5) for s in(-1,1)];m.merge(o,(.78,.31,.10),rx=.12);return m
def sb_snd():   # sandbox under a wooden toadstool
    m=M()
    for s in(-1,1):b0(m,'pine',2.0,.24,.05,0,.12,s*.98,(.62,.14,.08),r=.006);b0(m,'pine',.05,.24,2.0,s*.98,.12,0,(.10,.30,.48),r=.006);b0(m,'pine',2.05,.03,.20,0,.25,s*.95,(.80,.62,.14),r=.006)
    b0(m,'soil',1.9,.12,1.9,0,.08,0,(2.6,2.1,1.35),r=.02);cY(m,'gloss',.06,1.95,0,.05,0,SCR,n=14);L(m,'gloss',[(0,2.42),(.40,2.30),(.86,2.02),(1.05,1.80),(1.0,1.80),(.80,1.94),(.36,2.14),(0,2.20)][::-1],(0,0,0),(.62,.06,.04),n=36)
    for i in range(9):a=i*.9;r=(.35,.62,.86)[i%3];y=(2.315,2.17,2.01)[i%3];o=M();L(o,'gloss',[(0,.012),(.085,.004),(.095,-.012),(0,-.012)][::-1],(0,0,0),SCR,n=16);k=(.30,.42,.52)[i%3];m.merge(o,(r*np.cos(a),y+.004,r*np.sin(a)),ry=-a,rz=-k) if 0 else [m.merge(S7,(0,0,0)) for S7 in(dot64(r,a,y),)]
    L(m,'gloss',[(0,0),(.075,0),(.095,.15),(.088,.15),(.07,.01),(0,.01)],(.55,.14,.45),(.10,.35,.60),n=18);T(m,'steel',[(.455,.285,.45),(.55,.38,.45),(.645,.285,.45)],.004,6,(.8,.8,.8),k=4);[L(m,'soil',[(0,0),(.10,0),(.075,.12),(0,.13)],(x,.135,z),(2.6,2.1,1.35),n=14) for x,z in((.25,.62),(.05,.50))];return m
def dot64(r,a,y):o=M();S(o,'gloss',.095,(r*np.cos(a),y-.012,r*np.sin(a)),SCR,sy=.34,n=12);return o
def sb_dom():   # climbing dome of bent pipes in many colors
    m=M();R_=1.45;C=((.62,.08,.05),(.10,.30,.55),(.80,.58,.08),(.12,.40,.20))
    for i in range(8):a=i*pi/4;T(m,'gloss',[(R_*np.cos(a)*np.cos(t),R_*np.sin(t),R_*np.sin(a)*np.cos(t)) for t in np.linspace(0,pi/2,9)],.020,8,C[i%4],k=1)
    for k,t in enumerate((.30,.62,.96,1.27)):r=R_*np.cos(t);T(m,'gloss',[(r*np.cos(a),R_*np.sin(t),r*np.sin(a)) for a in np.linspace(0,2*pi,17)],.018,8,C[(k+1)%4],k=1)
    return m
_k='soviet russian 1960s 1970s retro small apartment';_s='Soviet panel house'
add12(_s,'Storage',[('sb_wal','Glossy wall unit with crystal glasses','cabinet bookcase stenka living '+_k,sb_wal)])
add12(_s,'Wall art',[('sb_crp','Carpet to hang on the wall','rug tapestry warm '+_k,sb_crp)],'w')
add12(_s,'Rugs',[('sb_run','Red carpet with a medallion','rug ornament '+_k,sb_run)])
add12(_s,'Seating',[('sb_sof','Sofa that opens into a bed','couch sleeper '+_k,sb_sof,['#ffffff','#8ab09a','#9aa6c8','#d8b070']),('sb_arm','Slim wooden armchair','lounge '+_k,sb_arm,['#ffffff','#e0a070','#c87a70','#a8b0d0'])])
add12(_s,'Tables',[('sb_tbl','Folding book table','dining gateleg '+_k,sb_tbl)])
add12(_s,'Kitchen',[('sb_frg','Small refrigerator with round shoulders','fridge '+_k,sb_frg),('sb_stv','Narrow gas stove','range cooker oven '+_k,sb_stv)])
add12(_s,'Dishes',[('sb_tea','Tea glasses in metal holders, with a kettle','podstakannik samovar tea set '+_k,sb_tea)])
add12(_s,'Food',[('sb_jar','Jars of pickles and jam','preserves cucumbers tomatoes '+_k,sb_jar)])
add12(_s,'Little things',[('sb_avo','Net bag of groceries','avoska string shopping '+_k,sb_avo)],'c') if 0 else add12(_s,'Little things',[('sb_avo','Net bag of groceries','avoska string shopping '+_k,sb_avo)],'c')
add12(_s,'Lamps',[('sb_lmp','Ceiling light with three colored shades','chandelier pendant '+_k,sb_lmp)],'c')
add12(_s,'Lamps',[('sb_flr','Floor lamp with a fringe and a little table','standing reading '+_k,sb_flr)])
add12(_s,'Electronics',[('sb_rad','Kitchen wall radio with one knob','speaker news '+_k,sb_rad)],'w')
add12(_s,'Outdoors',[('sb_bch','Bench by the entrance','seat yard courtyard '+_k,sb_bch),('sb_rug','Carpet-beating frame','rack rug cleaning yard '+_k,sb_rug)])
add12(_s,'Kids',[('sb_snd','Sandbox under a toadstool','playground yard '+_k,sb_snd),('sb_dom','Climbing dome','playground bars jungle gym yard '+_k,sb_dom)])
LAMP.update(sb_lmp=(-.40,1.),sb_flr=(1.45,.8));KM64={};KIT2+=KIT12[K64:]
