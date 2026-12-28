"""A full orchestra and a modern band and studio (runs in kit2's namespace). All our own drawing; no maker's shapes, names or marks."""
K93=len(KIT12);_o='orchestra music instrument classical concert ';_e='band music instrument modern studio electric '
EB=(.045,.042,.044);RW=(.42,.17,.11);MH=(.46,.23,.13);SPR=(.93,.76,.50);CU=(.95,.44,.29);CH=(.90,.91,.93);BK=(.05,.05,.055);IVR=(.96,.94,.88);GRY=(.42,.43,.45);NAT=(.93,.80,.64)
exec(''.join(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'kit27.py')).readlines()[3:13]).split('\ndef wavy')[0])   # kit27's bent stem (a later kit took its name)
cy0=cy
def cy(m,mat,r,h,c,C=(1,1,1),r2=None,n=28,**k):   # small knobs and rods: plain ends, no eased edge
    if r>.0135 or r2 is not None or 'rz' in k:return cy0(m,mat,r,h,c,C,r2,n,**k)
    n=min(n,10);a=np.linspace(0,2*pi,n+1);x,z=r*np.cos(a),r*np.sin(a);P=np.r_[np.c_[x,0*x,z],np.c_[x,0*x+h,z],np.c_[x,0*x+h,z],[[0,h,0]]];j=np.arange(n);q=n+1;F=np.r_[np.c_[j,q+j,j+1],np.c_[j+1,q+j,q+j+1],np.c_[2*q+j,np.full(n,3*q),2*q+j+1]];N=np.r_[np.c_[np.cos(a),0*a,np.sin(a)],np.c_[np.cos(a),0*a,np.sin(a)],np.tile([0,1.,0],(q+1,1))];U=np.c_[np.r_[a*r,a*r,x,0],np.r_[0*a,0*a+h,z,0]];rx=k.get('rx',0)
    if rx:c_,s_=np.cos(rx),np.sin(rx);R=np.array([[1,0,0],[0,c_,-s_],[0,s_,c_]]);P=P@R.T;N=N@R.T
    return m.add(mat,P+np.array(c,float),F,U,C,N)
X0=X
def X(m,mat,w,h,d,c,C=(1,1,1),r=.005,**k):   # tiny blocks: twelve triangles
    if max(w,h,d)>.075 or min(w,h,d)<.0009 or k or r>.0035:return X0(m,mat,w,h,d,c,C,r=r,**k)
    P=[];F=[];N=[];U=[];s=np.array([w,h,d])/2
    for ax in range(3):
        for g in(-1,1):
            u=np.eye(3)[(ax+1)%3];v=np.eye(3)[(ax+2)%3];e=np.eye(3)[ax]*g;i=len(P);q=[e-u-v,e+u-v,e+u+v,e-u+v];q=q if g>0 else q[::-1];P+=[t*s for t in q];N+=[e]*4;U+=[(t@u*s@u,t@v*s@v) if 0 else (float(t@u)*.02,float(t@v)*.02) for t in q];F+=[[i,i+1,i+2],[i,i+2,i+3]]
    return m.add(mat,np.array(P)+np.array(c,float),np.array(F),np.array(U),C,np.array(N))
def blob(P,n=6):   # a closed outline, its corners rounded by running a smooth line through them
    P=[tuple(p)+(0,) for p in P];N=len(P);Q=np.asarray(curve(P[-2:]+P+P[:3],n));return Q[2*n:(2+N)*n,:2]
def tnt(o,**k):   # the same thing with one material turned into another: a brass horn in silver
    for a,b in k.items():
        if a in o.p:o.p.setdefault(b,[]).extend(o.p.pop(a))
    return o
def rng(m,mat,R,r,c,C,rx=0,n=36,q=5):ring(m,mat,R,r,c,C,n=n,rx=rx,q=q)
def disc(m,mat,r,t,c,C,rx=pi/2,n=22):cy(m,mat,r,t,c,C,n=n,rx=rx)
def pole(m,x,z,y0,y1,r=.009,C=CH,mat='steel'):cy(m,mat,r,y1-y0,(x,y0,z),C,n=10)
def tri(m,x,z,h,R=.24,C=CH,top=None):   # a folding stand of steel tube with rubber feet
    for a in(pi/2,pi/2+2*pi/3,pi/2+4*pi/3):T(m,'steel',[(x,.26,z),(x+R*np.cos(a),.018,z+R*np.sin(a))],.008,7,C);cy(m,'plas',.013,.022,(x+R*np.cos(a),0,z+R*np.sin(a)),BK,n=10)
    pole(m,x,z,.10,h,.0095,C);cy(m,'steel',.016,.045,(x,.25,z),C,n=12);cy(m,'steel',.014,.035,(x,h*.62,z),C,n=12)
def cym(m,R,at,rx=0,rz=0,C=BR2,bolt=1):   # a cymbal: a wide shallow bow, a cup in the middle
    o=M();L(o,'brass',[(0,.030),(.020,.030),(.036,.015),(R*.55,.004),(R,-.014),(R,-.016),(R*.55,.0015),(.036,.0115),(0,.012)],(0,0,0),C,n=44,fl=False);[rng(o,'brass',R*k,.0009,(0,-.014*k**2+.0052,0),C,n=44,q=4) for k in(.45,.65,.85)]
    if bolt:cy(o,'steel',.004,.05,(0,.015,0),CH,n=8);cy(o,'linen',.016,.008,(0,.032,0),BK,n=14)
    m.merge(o,at,rx=rx,rz=rz)
def dru(r,h,C,mat='enamel',lugs=8,both=0,top=IVR,hoop='steel',HC=CH):   # a drum standing on its lower head
    o=M();cy(o,mat,r,h,(0,0,0),C,n=48);[rng(o,hoop,r+.004,.008,(0,y,0),HC,n=48) for y in(.010,h-.006)];cy(o,'paper',r*.965,.004,(0,h-.001,0),top,n=44)
    if both:cy(o,'paper',r*.965,.004,(0,-.003,0),top,n=44)
    for i in range(lugs):a=2*pi*(i+.5)/lugs;X(o,'steel',.016,min(.05,h*.35),.014,((r+.006)*np.cos(a),h*.5,(r+.006)*np.sin(a)),CH,r=.003,ry=-a);T(o,'steel',[((r+.009)*np.cos(a),.012,(r+.009)*np.sin(a)),((r+.009)*np.cos(a),h-.008,(r+.009)*np.sin(a))],.0025,5,CH)
    return o
def bow9(m,x,y0,l,z,C=RW):T(m,'gloss',[(x+.009,y0,z),(x+.002,y0+l*.45,z),(x+.009,y0+l,z)],.0042,8,C,k=5);T(m,'linen',[(x-.002,y0+.03,z),(x-.002,y0+l-.012,z)],.0018,5,(.95,.93,.86));X(m,'gloss',.014,.035,.014,(x+.002,y0+.035,z),EB,r=.003);X(m,'gloss',.012,.018,.007,(x+.002,y0+l-.010,z),IVR,r=.002)
# ---------- strings
def orfid(k,C,bl=.72):   # violin and viola: on a small folding stand, the bow hanging beside
    m=M();legs3(m,.17,.20,z=-.05);cy(m,'black',.008,.46*k+.10,(0,.17,-.05),IR2,n=10)
    for s in(-1,1):T(m,'black',[(0,.185,-.05),(s*.055*k,.175,-.02),(s*.060*k,.180,.055),(s*.060*k,.215,.062)],.0055,7,IR2,k=4);T(m,'black',[(0,.17+.455*k,-.05),(s*.024*k,.17+.455*k,-.03),(s*.026*k,.17+.455*k,.035)],.0048,7,IR2,k=4)
    o=M();fid2(o,k,C);X(o,'gloss',.055*k,.012,.045*k,(-.032*k,.022*k,.022*k),EB,r=.006);m.merge(o,(0,.185,.012),rx=-.09)
    T(m,'black',[(0,.60*k+.02,-.05),(.105*k,.60*k+.02,-.05),(.115*k,.60*k+.02,-.02)],.0045,7,IR2,k=3);bow9(m,.112*k,.60*k+.03-bl+.02+.03,bl,-.022);return m
def orcel():   # a cello leaning back in its stand
    m=M();legs3(m,.27,.30,z=-.10,r=.010);cy(m,'black',.011,.66,(0,.24,-.10),IR2,n=10);C=(.56,.24,.11)
    for s in(-1,1):T(m,'black',[(0,.27,-.10),(s*.14,.25,-.05),(s*.145,.26,.11),(s*.145,.30,.125)],.008,8,IR2,k=4);T(m,'black',[(0,.86,-.10),(s*.055,.86,-.08),(s*.058,.86,.03)],.007,8,IR2,k=4)
    o=M();fid2(o,2.10,C,.16);m.merge(o,(0,.175,.03),rx=-.08);bow9(m,.235,.26,.71,-.06);T(m,'black',[(0,.80,-.10),(.225,.90,-.09),(.240,.93,-.055)],.0045,7,IR2,k=3);return m
# ---------- woodwinds
def key9(o,y,r,z,mat='steel',C=CH,x=0,cup=1):disc(o,mat,r,.004,(x,y,z),C);cup and rng(o,mat,r*.72,.0012,(x,y,z+.004),C,rx=pi/2,n=16,q=4)
def rod9(o,a,b,x,z,mat='steel',C=CH):T(o,mat,[(x,a,z),(x,b,z)],.0021,6,C);[S(o,mat,.0042,(x,y,z),C,n=8) for y in(a,(a+b)/2,b)]
def orflu():   # flute and piccolo on pegs
    m=M();X(m,'gloss',.24,.022,.11,(0,.011,0),MH,r=.008)
    for x,l,r,mt,C in((-.06,.665,.0098,'steel',CH),(.065,.315,.0070,'plas',EB)):
        cy(m,'gloss',.022,.012,(x,.022,0),MH,n=20);y0=.030;cy(m,mt,r,l,(x,y0,0),C,n=18);[rng(m,'steel',r+.0008,.0012,(x,y0+l*k,0),CH,n=16) for k in(.004,.10,.64,.995)]
        for i in range(12):y=y0+l*(.10+.043*i);key9(m,y,.0082 if l>.5 else .0055,r+.0015 if l>.5 else r+.0015,x=x,cup=l>.5)
        rod9(m,y0+l*.09,y0+l*.60,x+r+.002,.004);o=M();disc(o,'steel',.0125 if l>.5 else .009,.003,(0,0,0),CH);disc(o,'plas',.0052,.0032,(0,0,.0003),BK,n=14);m.merge(o,(x,y0+l*.80,r-.0005),k=1);cy(m,'steel',r*1.02,.012,(x,y0+l,0),CH,n=16)
    return m
def reed9(o,y,z=0,x=0):cy(o,'steel',.0026,.030,(x,y,z),BR2,n=10);X(o,'oak',.0078,.024,.0022,(x,y+.040,z),(1.,.86,.55),r=.001);rng(o,'linen',.0030,.0009,(x,y+.026,z),(.7,.12,.12),n=12)
def orobo(eng=0):   # oboe; with eng the English horn, longer, with a pear shaped bell and a bent pipe
    m=M();cy(m,'gloss',.072,.014,(0,0,0),MH,n=32);l=.72 if eng else .56;y0=.016;o=M()
    P=[(.016,y0),(.027,y0+.012),(.030,y0+.045),(.026,y0+.075),(.014,y0+.10),(.0135,y0+.11)] if eng else [(.024,y0),(.0235,y0+.006),(.0165,y0+.055),(.0130,y0+.09),(.0130,y0+.10)]
    L(o,'gloss',P+[(.0125,y0+l*.5),(.0105,y0+l-.03),(.0115,y0+l-.012),(.0090,y0+l),(0,y0+l)],(0,0,0),EB,n=20);[rng(o,'steel',.0138,.0018,(0,y0+l*k,0),CH,n=18) for k in(.19,.55,.97)]
    for i in range(11):y=y0+l*(.22+.062*i);key9(o,y,.0062 if i%3 else .0078,.0140,x=0)
    [rod9(o,y0+l*a,y0+l*b,x,.0125) for a,b,x in((.20,.52,.008),(.56,.90,.007),(.24,.50,-.008),(.58,.84,-.007))];[X(o,'steel',.006,.026,.003,(s*.014,y0+l*k,.011),CH,r=.001) for s,k in((-1,.27),(1,.31),(-1,.60),(1,.88))]
    if eng:T(o,'steel',[(0,y0+l,0),(0,y0+l+.025,0),(0,y0+l+.055,-.014)],.0026,8,CH,k=4);reed9(o,y0+l+.050,-.014)
    else:reed9(o,y0+l-.002)
    m.merge(o);return m
def orbcl():   # bass clarinet on its peg, bell turned up
    m=M();legs3(m,.19,.12,r=.007);o=M();cy(o,'steel',.005,.12,(0,0,0),CH,n=8);L(o,'gloss',[(.0,.115),(.0185,.115),(.019,.13),(.0175,.16),(.0170,.62),(.0185,.63),(.0185,.65),(.0165,.66),(.0155,1.02),(.0175,1.03),(.0175,1.05),(0,1.05)],(0,0,0),EB,n=20)
    T(o,'steel',[(0,.13,0),(0,.095,.004),(0,.072,.030),(0,.075,.060)],.0175,14,CH,k=6);bell2(o,'steel',.072,.17,.018,(0,.070,.058),CH,rx=.28);T(o,'steel',[(0,1.04,0),(0,1.10,0),(0,1.145,.022),(0,1.150,.060),(0,1.120,.095)],.0095,12,CH,k=6);limb(o,'gloss',[(0,1.123,.090),(0,1.080,.140)],[.024,.014],[.024,.009],EB,k=0,n=12,up=(1,0,0))
    [rng(o,'steel',.0185,.0022,(0,y,0),CH,n=20) for y in(.13,.62,.655,1.035)]
    for i in range(13):y=.19+.062*i+(.02 if i>6 else 0);key9(o,y,.0135-.0004*i,.0195)
    [rod9(o,a,b,x,.017) for a,b,x in((.17,.58,.013),(.68,1.0,.012),(.20,.56,-.013),(.70,.96,-.012))];[X(o,'steel',.010,.040,.004,(s*.022,y,.012),CH,r=.002) for s,y in((-1,.30),(1,.36),(-1,.42),(1,.48),(1,.80),(-1,.90))];m.merge(o,(0,.012,0));return m
def orbsn():   # bassoon: two long tubes side by side, a bent silver crook
    m=M();legs3(m,.21,.26,z=-.05,r=.008);cy(m,'black',.008,.50,(0,.22,-.05),IR2,n=8);T(m,'black',[(0,.70,-.05),(-.045,.70,-.03),(-.045,.70,.03),(0,.70,.045)],.0055,7,IR2,k=4);C=(.40,.10,.07);o=M()
    limb(o,'gloss',[(0,.0,0),(0,.05,0),(0,.40,0)],[.074,.080,.074],[.044,.048,.044],C,k=4,n=20,up=(0,0,1));cy(o,'steel',.030,.012,(0,-.010,0),CH,n=22)
    for x,y1,r0,r1 in((-.018,1.27,.0185,.0155),(.020,.86,.0155,.0120)):cy(o,'gloss',r0,y1-.40,(x,.40,0),C,r1,n=20);[rng(o,'steel',r0*.96+.001,.0022,(x,y,0),CH,n=20) for y in(.41,(y1+.40)/2,y1-.01)]
    L(o,'gloss',[(.0155,1.26),(.019,1.28),(.0165,1.34),(.0185,1.36),(.0150,1.362),(.0120,1.33)],(-.018,0,0),C,n=22);rng(o,'gloss',.0172,.0028,(-.018,1.36,0),IVR,n=22);T(o,'steel',[(.020,.85,0),(.020,.93,0),(.032,1.00,.030),(.050,1.03,.10),(.062,.99,.17),(.066,.955,.200)],.0033,8,CH,k=6);X(o,'oak',.012,.024,.003,(.0672,.942,.211),(1.,.86,.55),r=.001,rx=-.9)
    for i in range(7):key9(o,.08+.048*i,.0135,.0235,x=-.012+.024*(i%2))
    for i in range(8):key9(o,.45+.085*i,.0115,.0185,x=-.018)
    for i in range(5):key9(o,.45+.075*i,.0085,.0155,x=.020)
    [rod9(o,a,b,x,z) for a,b,x,z in((.05,.38,.030,.020),(.43,1.10,-.036,.010),(.43,.82,.036,.008))];m.merge(o,(0,.165,.005),rx=-.07);T(m,'black',[(0,.24,-.05),(0,.150,-.03),(0,.145,.045),(0,.175,.050)],.007,8,IR2,k=4);return m
def orrec():   # four recorders, small to large, on a wooden rack
    m=M();X(m,'gloss',.50,.022,.13,(0,.011,0),MH,r=.008)
    for x,k,C in((-.185,.66,(.90,.70,.42)),(-.075,.88,(.86,.62,.34)),(.050,1.25,(.62,.34,.17)),(.185,1.70,(.44,.19,.11))):
        r=.0125*(.62+.38*k);l=.36*k;L(m,'gloss',[(r*1.15,.023),(r*1.5,.035),(r*1.35,.055),(r*1.0,.075),(r*.95,.08+l*.16),(r*1.12,.03+l*.62),(r*1.5,.03+l*.66),(r*1.55,.03+l*.72),(r*1.15,.03+l*.75),(r*1.2,.03+l*.94),(r*1.35,.03+l*.96),(r*.9,.03+l),(0,.03+l)],(x,0,0),C,n=22)
        for i in range(7):disc(m,'plas',.0030+.0008*k,.002,(x,.03+l*(.14+.065*i),r*1.07),EB,n=10)
        X(m,'plas',.010*k**.5,.009,.003,(x,.03+l*.80,r*1.16),EB,r=.001)
    return m
# ---------- brass
def orhrn():   # French horn, bell down on a low stand
    m=M();legs3(m,.20,.13,r=.007,z=.02);o=M();C=BR2
    bell2(o,'brass',.155,.30,.017,(0,0,0),C);m2=M();a=np.linspace(0,2*pi*1.0,30)
    for i,(R,r) in enumerate(((.142,.0095),(.128,.0085),(.112,.0072),(.094,.0062))):T(m,'brass',[(R*np.cos(t),.315+R*np.sin(t),.012*(i-1.5)) for t in a],r,9,C)
    o2=M();o2.merge(o,(0,0,0),rx=0);m.merge(o2,(-.150,.120,.0),rx=pi*.0,rz=0) if 0 else m.merge(o2,(-.118,.352,-.005),rz=pi*.86,rx=0)
    T(m,'brass',[(-.128,.36,-.005),(-.10,.445,0),(-.02,.472,.004),(.06,.455,.006)],.014,10,C,k=6)
    for i in range(3):x=-.040+.036*i;o3=M();cy(o3,'brass',.0165,.030,(0,-.015,0),C,n=20);cy(o3,'steel',.0125,.034,(0,-.017,0),CH,n=18);m.merge(o3,(x,.330-.014*i,.030),rx=pi/2);T(m,'brass',[(x,.345-.014*i,.03),(x-.008,.385,.034),(x-.020,.410-.004*i,.030)],.0042,7,C,k=4);limb(m,'steel',[(x-.050,.448+.004*i,.040),(x-.022,.418,.040),(x-.004,.395,.036)],.012,.004,CH,k=4,n=8)
    [T(m,'brass',[(x-.010,.300,.03),(x-.012,.250,.032),(x+.002,.236,.032),(x+.014,.250,.032),(x+.012,.300,.03)],.0052,8,C,k=5) for x in(-.030,.008,.046)]
    T(m,'brass',[(.140,.33,.0),(.150,.42,.012),(.110,.490,.03),(.050,.515,.05)],.0048,8,C,k=6);cy(m,'steel',.0045,.045,(.053,.514,.049),CH,r2=.0100,n=16,rz=1.35,rx=.25)
    T(m,'black',[(0,.12,.02),(.02,.16,-.01),(.10,.176,-.03),(.13,.20,-.02)],.006,7,IR2,k=4);T(m,'black',[(0,.12,.02),(-.02,.16,.03),(.04,.172,.045),(.10,.19,.04)],.006,7,IR2,k=4);return m
def oreup():return (lambda m:m)(M().merge(tnt(notub(),brass='steel'),(0,0,0),k=.76))
def orpct():   # piccolo trumpet's big sister: a flugelhorn on its peg
    m=M();legs3(m,.14,.10,r=.006);cy(m,'black',.011,.16,(0,.08,0),IR2,n=10);o=M();bell2(o,'brass',.076,.24,.0125,(0,0,0),BR2);T(o,'brass',[(0,0,0),(0,-.11,0),(-.014,-.145,0),(-.048,-.158,0),(-.082,-.145,0),(-.094,-.11,0),(-.094,.075,0),(-.080,.105,0),(-.048,.115,0),(-.016,.105,.016),(-.002,.075,.022),(-.002,-.20,.022)],.0085,10,BR2,k=4);cy(o,'steel',.0085,.055,(-.002,-.245,.022),CH,r2=.012,n=16)
    for i in range(3):y=-.040+i*.034;cy(o,'brass',.0130,.115,(-.120,y,.011),BR2,n=18,rz=-pi/2);cy(o,'steel',.004,.024,(-.005,y,.011),CH,n=8,rz=-pi/2);cy(o,'gloss',.0100,.005,(.019,y,.011),IVR,n=14,rz=-pi/2)
    m.merge(o,(0,.335,0),rx=pi);return m
# ---------- percussion
def ortim():   # a pair of kettledrums with pedals, and sticks
    m=M()
    for x,r,z in((-.41,.365,0),(.40,.325,.04)):
        o=M();t=np.linspace(0,1,12);h=r*1.25;L(o,'brass',[(max(.02,r*np.sin(pi/2*a**.72)),.78-h+h*a) for a in t],(0,0,0),CU,n=48,fl=False);cy(o,'brass',.05,.04,(0,.78-h-.02,0),CU,n=20);rng(o,'steel',r+.010,.011,(0,.785,0),CH,n=52);cy(o,'paper',r+.002,.006,(0,.784,0),IVR,n=50)
        for i in range(6):a=2*pi*(i+.5)/6;c,s=np.cos(a),np.sin(a);T(o,'steel',[((r+.018)*c,.81,(r+.018)*s),((r+.018)*c,.68,(r+.018)*s),((r+.005)*c,.62,(r+.005)*s)],.0065,7,CH,k=3);T(o,'steel',[((r+.018)*c,.812,(r+.018)*s),((r+.018)*c+.0,.835,(r+.018)*s)],.004,6,CH)
        for i in range(3):a=2*pi*i/3-pi/6;c,s=np.cos(a),np.sin(a);T(o,'enamel',[((r+.012)*c,.66,(r+.012)*s),((r-.01)*c,.36,(r-.01)*s),((r-.05)*c,.10,(r-.05)*s)],.013,8,(.12,.12,.13),k=4);w=M();cy(w,'plas',.040,.024,(0,-.012,0),BK,n=18);o.merge(w,((r-.05)*c,.042,(r-.05)*s),rz=pi/2,ry=-a)
        rng(o,'enamel',r-.05,.013,(0,.115,0),(.12,.12,.13),n=44,q=7);X(o,'steel',.085,.016,.24,(0,.085,r-.06),CH,r=.006,rx=.22);cy(o,'steel',.018,.30,(0,.10,0),CH,n=14);m.merge(o,(x,0,z))
    for i in(0,1):bar7(m,'oak',(-.55+.05*i,.799,.02+.06*i),(-.24+.05*i,.799,.10+.06*i),.0055,NAT,7);S(m,'linen',.021,(-.23+.05*i,.808,.103+.06*i),IVR,n=12,sy=.85)
    return m
def orbdr():   # a big bass drum hung in a frame on wheels
    m=M();r=.455;o=dru(r,.42,MH,'gloss',12,1,IVR,'gloss',MH);m.merge(o,(0,.78,-.21),rx=pi/2);D=(.12,.12,.13)
    for s in(-1,1):
        T(m,'enamel',[(s*.555,.05,0),(s*.555,.78,0)],.018,10,D);T(m,'enamel',[(s*.555,.055,-.26),(s*.555,.055,.26)],.018,10,D);cy(m,'steel',.020,.09,(s*.545,.78,0),CH,n=14,rz=s*pi/2) if s<0 else cy(m,'steel',.020,.09,(.545,.78,0),CH,n=14,rz=pi/2)
        for q in(-1,1):w=M();cy(w,'plas',.036,.024,(0,-.012,0),BK,n=18);m.merge(w,(s*.555,.036,q*.24),rz=pi/2)
    T(m,'enamel',[(-.555,.07,-.20),(.555,.07,-.20)],.015,8,D);bar7(m,'oak',(.62,.42,.03),(.60,.80,.03),.009,NAT,8);S(m,'linen',.050,(.598,.84,.03),(.95,.93,.88),n=16);T(m,'steel',[(.573,.74,0),(.60,.74,.0),(.625,.74,.03)],.004,6,CH);return m
def orsnr():m=M();tri(m,0,0,.56);[T(m,'steel',[(0,.555,0),(.15*np.cos(a),.60,.15*np.sin(a)),(.172*np.cos(a),.65,.172*np.sin(a))],.006,7,CH,k=3) for a in(.5,.5+2*pi/3,.5+4*pi/3)];o=dru(.178,.14,(.90,.70,.42),'gloss',10);m.merge(o,(0,.625,0),rx=.06);[bar7(m,'oak',(-.15+.03*i,.785,.04-.02*i),(.21+.02*i,.779+.004*i,.09+.05*i),.0065,NAT,7) for i in(0,1)];return m
def orcym():   # two clash cymbals in their cradle, a third hung on a stand
    m=M();tri(m,-.02,0,.86,.27)
    for s in(-1,1):o=M();cym(o,.235,(0,0,0),bolt=0);T(o,'leather',[(0,.030,-.03),(0,.055,-.015),(0,.058,.015),(0,.030,.03)],.008,7,(.18,.09,.05),k=4);m.merge(o,(-.02+s*.028,1.10,0),rz=-s*(pi/2-.10));T(m,'steel',[(-.02,.85,0),(-.02+s*.035,.862,0),(-.02+s*.055,.90,0),(-.02+s*.052,.99,0)],.006,7,CH,k=4)
    for z in(-.085,.085):T(m,'steel',[(-.105,.90,z),(-.02,.868,z),(.065,.90,z)],.005,6,CH,k=4)
    T(m,'steel',[(-.02,.866,-.085),(-.02,.866,.085)],.006,6,CH);tri(m,.56,-.06,1.10,.25);cym(m,.245,(.56,1.115,-.06),rx=.10);return m
def ortam():   # a great gong in a frame
    m=M();R=.46;D=(.12,.12,.13)
    for s in(-1,1):T(m,'enamel',[(s*.60,.03,0),(s*.60,1.46,0)],.019,10,D);T(m,'enamel',[(s*.60,.03,-.27),(s*.60,.03,.27)],.019,10,D);[cy(m,'plas',.024,.03,(s*.60,0,q*.25),BK,n=12) for q in(-1,1)];T(m,'linen',[(s*.14,1.45,0),(s*.13,1.24,0)],.0042,6,IVR)
    T(m,'enamel',[(-.60,1.45,0),(.60,1.45,0)],.019,10,D);T(m,'enamel',[(-.60,.16,0),(.60,.16,0)],.014,8,D);o=M();C=(.80,.56,.27);L(o,'brass',[(0,.012),(R*.30,.011),(R*.62,.008),(R*.95,.004),(R*.985,-.004),(R,-.045),(R-.004,-.045),(R*.98,-.008),(R*.94,0),(R*.6,.004),(0,.008)],(0,0,0),C,n=60,fl=False);[rng(o,'brass',R*k,.0016,(0,.0135-.010*k*k,0),(.60,.38,.16),n=60,q=4) for k in(.22,.40,.58,.76)];m.merge(o,(0,.835,0),rx=pi/2);bar7(m,'oak',(.52,.40,.045),(.56,.70,.045),.011,NAT,8);S(m,'linen',.055,(.565,.745,.045),(.90,.86,.76),n=16,sy=.9);T(m,'steel',[(.585,.60,.0),(.55,.60,.02),(.53,.60,.06)],.0045,6,CH,k=3);return m
def mal9(n,W,la,lb,mat,C,h=.86,tube='brass',ta=.62,tb=.12,TC=BR2,fr=(.12,.12,.13),bt=.022,ped=0,sl=1):   # a table of tuned bars, long ones at the left; pipes hang under them to carry the sound
    m=M();w=np.linspace(1.22,.82,n);w=w/w.sum()*W;xe=-W/2+np.r_[0,np.cumsum(w)];xc=(xe[1:]+xe[:-1])/2;ln=np.linspace(la,lb,n);za=.035;t=np.linspace(0,1,n)
    for i in range(n):
        X(m,mat,w[i]*.88,bt,ln[i],(xc[i],h,za+ln[i]/2),C,r=.003)
        [disc(m,'steel',.004,.002,(xc[i],h+bt/2,za+ln[i]*q),CH,rx=0,n=8) for q in(.20,.80)]
        if tube:l=ta+(tb-ta)*t[i]**.8;cy(m,tube,w[i]*.36,l,(xc[i],h-.045-l,za+ln[i]*.5),TC,n=14)
        if i<n-1 and i%7 not in(2,6):
            x=xe[i+1];l2=(ln[i]+ln[i+1])/2;X(m,mat,w[i]*.84,bt,l2,(x,h+.026,za-.012-l2/2),C,r=.003)
            if tube:l=ta+(tb-ta)*t[i]**.8;cy(m,tube,w[i]*.36,l,(x,h-.030-l,za-.012-l2*.5),TC,n=14)
    f=lambda x:np.interp(x,xc,ln);H_=h-.045
    for s in(-1,1):
        x=s*(W/2+.035);d=f(x)+.05;X(m,'gloss' if sl else 'enamel',.03,.13,2*d,(x,H_,za-.006),MH if sl else fr,r=.008);[T(m,'enamel',[(x,H_-.05,za+q*d*.72),(x,.075,za+q*d*.80)],.017,9,fr) for q in(-1,1)];T(m,'enamel',[(x,.085,za-d*.92),(x,.085,za+d*.92)],.017,9,fr)
        for q in(-1,1):o=M();cy(o,'plas',.034,.022,(0,-.011,0),BK,n=16);m.merge(o,(x,.036,za+q*d*.82),rz=pi/2)
    for q,k in((-1,.24),(-1,.84),(1,.20),(1,.80)):bar7(m,'gloss' if sl else 'enamel',(-W/2-.03,h-.030+(.024 if q<0 else 0),za+q*la*k),(W/2+.03,h-.030+(.024 if q<0 else 0),za+q*lb*k),.010,MH if sl else fr,7)
    T(m,'enamel',[(-W/2-.03,.30,za-.05),(W/2+.03,.30,za-.05)],.014,8,fr)
    if ped:X(m,'steel',.34,.016,.09,(0,.10,za+.10),CH,r=.005,rx=.12);bar7(m,'steel',(0,.10,za+.06),(0,H_-.03,za-.004),.006,CH,7);X(m,'enamel',.12,.085,.10,(W/2-.04,H_-.02,za-lb-.09),fr,r=.010)
    for i in(0,1):bar7(m,'oak',(-.20+.07*i,h+bt/2+.012,za+.05),(-.02+.07*i,h+bt/2+.012,za+.20+.02*i),.0042,NAT,6);S(m,'linen',.016,(-.205+.07*i,h+bt/2+.016,za+.045),((.72,.16,.16),(.20,.34,.62))[ped],n=12,sy=.85)
    return m
def orglo():   # steel bars in a flat case on a stand
    m=M();o=M();W=.74;X(o,'leather',W+.10,.075,.40,(0,-.045,0),(.12,.10,.09),r=.010);X(o,'velvet',W+.06,.004,.36,(0,-.006,0),(.36,.07,.10),r=.001);n=18;w=W/n
    for i in range(n):
        l=.155-.0045*i;x=-W/2+w*(i+.5);X(o,'steel',w*.86,.010,l,(x,.004,.012+l/2),CH,r=.002)
        if i<n-1 and i%7 not in(2,6):X(o,'steel',w*.82,.010,l,(x+w/2,.014,-.004-l/2),CH,r=.002)
    c=M();X(c,'leather',W+.10,.040,.40,(0,.02,-.20),(.12,.10,.09),r=.010);X(c,'velvet',W+.06,.003,.36,(0,-.0015,-.20),(.36,.07,.10),r=.001);o.merge(c,(0,-.006,-.20),rx=-1.85+pi/2+0) if 0 else o.merge(c,(0,-.008,-.205),rx=1.30);[bar7(o,'steel',(-.10+.06*i,.018,.10),(.10+.06*i,.018,.14),.003,CH,6) for i in(0,1)];[S(o,'plas',.0105,(.10+.06*i,.020,.14),(.90,.88,.80),n=10) for i in(0,1)];m.merge(o,(0,.86,0))
    for z in(-.13,.13):T(m,'steel',[(-.36,.018,z),(.36,.775,z)],.011,8,CH);T(m,'steel',[(.36,.018,z),(-.36,.775,z)],.011,8,CH)
    for x in(-.36,.36):[T(m,'steel',[(x,y,-.19),(x,y,.19)],.011,8,CH) for y in(.018,.775)];[cy(m,'plas',.015,.026,(x,.004,z),BK,n=10) for z in(-.18,.18)]
    return m
def orchm():   # tubular bells: two rows of long tubes in a frame
    m=M();n=11;W=1.02;D=(.12,.12,.13);[T(m,'enamel',[(s*(W/2+.08),.06,0),(s*(W/2+.08),1.76,0)],.018,10,D) for s in(-1,1)];[T(m,'enamel',[(s*(W/2+.08),.055,-.26),(s*(W/2+.08),.055,.26)],.018,10,D) for s in(-1,1)];X(m,'gloss',W+.20,.050,.20,(0,1.775,0),MH,r=.010);X(m,'enamel',W+.18,.12,.13,(0,.30,0),D,r=.010)
    for i in range(n):
        x=-W/2+W/n*(i+.5);l=1.32-.045*i;cy(m,'brass',.0175,l,(x,1.70-l,.045),BR2,n=16);T(m,'linen',[(x,1.755,.045),(x,1.69,.045)],.003,5,IVR);cy(m,'brass',.0190,.030,(x,1.672,.045),BR2,n=16)
        if i<n-1 and i%7 not in(2,6):l=1.30-.045*i;cy(m,'brass',.0175,l,(x+W/n/2,1.745-l,-.050),BR2,n=16);cy(m,'brass',.0190,.030,(x+W/n/2,1.718,-.050),BR2,n=16)
    for s in(-1,1):
        for q in(-1,1):o=M();cy(o,'plas',.034,.022,(0,-.011,0),BK,n=16);m.merge(o,(s*(W/2+.08),.036,q*.24),rz=pi/2)
    X(m,'steel',.16,.014,.12,(0,.13,.12),CH,r=.005,rx=.15);bar7(m,'steel',(0,.13,.09),(0,.26,.05),.007,CH,7);bar7(m,'oak',(W/2+.115,1.10,.03),(W/2+.115,1.34,.03),.009,NAT,8);cy(m,'leather',.022,.08,(W/2+.115,1.335,.03),(.55,.33,.18),n=16);T(m,'steel',[(W/2+.09,1.22,0),(W/2+.115,1.22,.010),(W/2+.135,1.22,.03)],.004,6,CH);return m
def ortrp():   # the percussionist's table: small things that shake, ring and click
    m=M();W,D=.80,.48;tri(m,0,0,.80,.30);X(m,'black',W,.022,D,(0,.812,0),IR2,r=.006);X(m,'velvet',W-.02,.006,D-.02,(0,.826,0),(.10,.11,.14),r=.002);y=.830
    o=M();rng(o,'oak',.118,.014,(0,.020,0),NAT,n=44,q=8);cy(o,'paper',.114,.003,(0,.036,0),IVR,n=40)
    for i in range(8):a=2*pi*i/8;[cy(o,'brass',.017,.002,(.126*np.cos(a),q,.126*np.sin(a)),BR2,n=14) for q in(.016,.022)]
    m.merge(o,(-.24,y,.07));T(m,'steel',[(W/2-.05,y,-.16),(W/2-.05,1.16,-.16),(W/2-.09,1.18,-.16),(.20,1.18,-.16)],.006,7,CH,k=4);t=[(.20,1.165,-.16),(.20,1.16,-.16)];T(m,'linen',[(.23,1.18,-.16),(.23,1.115,-.16)],.0015,5,IVR);R=.095;T(m,'steel',[(.155,1.02-.055,-.16),(.23,1.112,-.16),(.312,.965,-.16),(.180,.962,-.16)],.0062,9,CH);bar7(m,'steel',(.05,y+.006,-.12),(.26,y+.006,-.16),.004,CH,6)
    for i in(0,1):o=M();L(o,'gloss',[(0,.0),(.026,.004),(.030,.012),(.022,.022),(0,.026)],(0,0,0),(.24,.10,.06),n=20);m.merge(o,(-.02+.07*i,y,.16-.02*i));m.merge(o,(-.02+.07*i,y+.020,.16-.02*i))
    X(m,'gloss',.20,.062,.065,(.20,y+.032,.10),RW,r=.010);X(m,'plas',.17,.010,.012,(.20,y+.042,.130),BK,r=.002);bar7(m,'oak',(.10,y+.070,.10),(.33,y+.070,.115),.005,NAT,7);S(m,'gloss',.013,(.335,y+.071,.115),RW,n=10)
    for i in(0,1):o=M();S(o,'gloss',.036,(0,.0,0),(.82,.30,.16),n=16,sy=1.25);bar7(o,'gloss',(0,-.035,0),(0,-.19,0),.009,NAT,8);m.merge(o,(-.30+.10*i,y+.038,-.12),rz=1.45,ry=.4)
    T(m,'leather',[(-.02,y+.024,-.05),(.06,y+.024,-.075),(.13,y+.024,-.05),(.14,y+.024,-.01),(.06,y+.024,.0),(-.02,y+.024,-.02),(-.02,y+.024,-.05)],.007,6,(.30,.16,.09),k=4);[S(m,'steel',.0125,(-.02+.032*i,y+.016,(-.062,.004)[j]),CH,n=10) for i in range(5) for j in(0,1)];return m
# ---------- keyboards
def orcst():   # celesta: a little upright case; hammers strike steel plates inside
    m=M();W=1.12;C=NAT;X(m,'oak',W,.62,.40,(0,.68,-.12),C,r=.010);X(m,'oak',W+.04,.026,.46,(0,1.003,-.11),C,r=.008);X(m,'oak',W,.050,.24,(0,.645,.19),C,r=.008);[X(m,'oak',.05,.15,.24,(s*(W/2-.025),.72,.19),C,r=.010) for s in(-1,1)]
    [X(m,'oak',.06,.62,.06,(s*(W/2-.03),.31,.27),C,r=.008) for s in(-1,1)];[X(m,'oak',.055,.36,.38,(s*(W/2-.028),.19,-.12),C,r=.008) for s in(-1,1)];X(m,'oak',W-.06,.07,.05,(0,.12,-.10),C,r=.006);keys(m,.98,.686,.225,36,.14);X(m,'oak',1.02,.13,.018,(0,.80,.075),C,r=.004,rx=-.10);X(m,'oak',.74,.025,.05,(0,1.035,.02),C,r=.005);X(m,'paper',.44,.30,.004,(0,1.17,.015),IVR,r=.001,rx=-.14);X(m,'oak',.76,.31,.014,(0,1.165,-.005),C,r=.005,rx=-.14);[X(m,'brass',.055,.014,.12,(x,.060,.05),BR2,r=.004) for x in(-.05,.05)] and None
    X(m,'linen',W-.16,.36,.004,(0,.42,.083),(.42,.10,.11),r=.001);[X(m,'plas',.36,.0016,.0010,(0,1.12+.045*i,.0185-.0065*i),(.1,.1,.1),r=.0002,rx=-.14) for i in range(4)];return m
def orhps():   # harpsichord: a long slim wing, two rows of keys, lid up
    m=M();C=(.16,.30,.24);W=.94;Q=blob([(-W/2,.42),(-W/2,-.30),(-W/2,-1.30),(-W/2+.09,-1.78),(-W/2+.24,-1.80),(-W/2+.34,-1.55),(-.02,-.95),(.22,-.38),(W/2,-.05),(W/2,.42)],5);Q=np.array([(np.clip(x,-W/2,W/2),min(z,.42)) for x,z in Q]);slab(m,'enamel',Q,.70,.21,C,.006);c=Q.mean(0);q=c+(Q-c)*.955;slab(m,'gloss',q,.899,.014,SPR,.001)
    keep=lambda z:np.interp(z,(-1.75,-.95,-.38,-.05,.4),(-W/2+.22,-.05,.20,W/2-.05,W/2-.05))
    for i in range(30):
        x=-W/2+.07+(W-.14)*i/29;z=-.02
        zz=np.linspace(-.05,-1.72,40);e=[a for a in zz if keep(a)>x+.03];T(m,'brass',[(x,.925,.0),(x,.925,e[-1] if e else -.08)],.0009,4,BR2)
    X(m,'gloss',W-.05,.030,.060,(0,.945,.03),EB,r=.005);X(m,'enamel',W-.02,.20,.02,(0,.83,.082),(.62,.12,.12),r=.003)
    for j,(y,z) in enumerate(((.775,.245),(.835,.165))):keys(m,W-.14,y,z,36,.10);X(m,'gloss',W-.04,.030,.13,(0,y-.028,z),EB,r=.004)
    X(m,'enamel',W,.05,.36,(0,.715,.25),C,r=.006);[X(m,'enamel',.030,.20,.36,(s*(W/2-.015),.80,.25),C,r=.006) for s in(-1,1)];E=np.r_[Q,Q[:1]];[T(m,'brass',np.c_[E[:,0]+(E[:,0]-c[0])/np.linalg.norm(E-c,axis=1)*.0015,np.full(len(E),y),E[:,1]+(E[:,1]-c[1])/np.linalg.norm(E-c,axis=1)*.0015],.0025,4,BR2) for y in(.735,.875)]
    o=M();ql=Q[Q[:,1]<.12]-[-W/2,0];slab(o,'enamel',ql,0,.014,C,.003);slab(o,'enamel',ql.mean(0)+(ql-ql.mean(0))*.94,-.0035,.004,(.86,.66,.36),.001);m.merge(o,(-W/2,.915,0),rz=.86);bar7(m,'gloss',(.10,.915,-.42),(-.065,1.355,-.30),.008,MH,8)
    for x,z in((-.38,.30),(.38,.30),(-.38,-.62),(-.30,-1.52),(.12,-.45)):trn(m,'gloss',x,z,.0,.70,.034,MH)
    bar7(m,'gloss',(-.38,.13,.30),(.38,.13,.30),.012,MH,8);bar7(m,'gloss',(-.38,.13,.30),(-.32,.13,-1.52),.012,MH,8);bar7(m,'gloss',(.38,.13,.30),(.12,.13,-.45),.012,MH,8);X(m,'gloss',.50,.22,.010,(0,1.055,.02),MH,r=.004,rx=-.22);X(m,'paper',.40,.26,.003,(0,1.080,.028),IVR,r=.001,rx=-.22);return m
def ororg():   # a house organ: rows of metal pipes in an oak case, keys, pedals and a bench
    m=M();W=1.46;C=(.80,.58,.36);X(m,'oak',W,.96,.52,(0,.48,-.20),C,r=.008);X(m,'oak',W+.06,.05,.60,(0,.985,-.20),C,r=.010);[X(m,'oak',.07,1.42,.40,(s*(W/2-.035),1.72,-.24),C,r=.008) for s in(-1,1)];X(m,'oak',W+.08,.07,.50,(0,2.46,-.22),C,r=.014);X(m,'oak',W-.06,.05,.42,(0,1.035,-.22),C,r=.006);X(m,'linen',W-.12,1.38,.006,(0,1.73,-.40),(.30,.08,.09),r=.001);n=19
    for i in range(n):
        x=-.60+1.20*i/(n-1);u=abs(i-9)/9;l=.62+.62*(1-u)**1.0;r=.028;cy(m,'steel',r*.42,.10,(x,1.06,-.13),(.93,.94,.95),r2=r,n=16);cy(m,'steel',r,l,(x,1.158,-.13),(.93,.94,.95),n=18);X(m,'plas',r*1.0,.020,.006,(x,1.200,-.13+r),BK,r=.002);T(m,'steel',[(x-r*.62,1.188,-.13+r*.86),(x,1.175,-.13+r*1.12),(x+r*.62,1.188,-.13+r*.86)],.0028,5,CH,k=3)
    [cy(m,'oak',.024,1.12-.03*i,(-.60+.10*i,1.06,-.27),(.90,.70,.46),n=4) for i in range(13)]
    X(m,'oak',1.06,.05,.36,(0,.745,.20),C,r=.008);[X(m,'oak',.045,.19,.34,(s*.51,.83,.20),C,r=.008) for s in(-1,1)];keys(m,.94,.785,.31,36,.12);keys(m,.94,.850,.225,36,.10);X(m,'oak',.96,.026,.10,(0,.826,.215),C,r=.004)
    for s in(-1,1):[(cy(m,'gloss',.013,.028,(s*.585,.66+.0+.055*j,.055),IVR,n=14,rx=pi/2)) for j in range(5)]
    X(m,'oak',.60,.22,.012,(0,1.10,.075),C,r=.004,rx=-.16);X(m,'paper',.40,.27,.003,(0,1.13,.090),IVR,r=.001,rx=-.16)
    for i in range(18):x=-.50+1.0*i/17;(X(m,'oak',.024,.026,.42,(x,.055,.30),NAT,r=.005) if i%7 not in(1,3,5) or 1 else 0);i%7 in(1,3,5) and X(m,'gloss',.022,.030,.13,(x+.029,.085,.16),EB,r=.005)
    X(m,'oak',1.12,.035,.030,(0,.040,.52),C,r=.005);X(m,'oak',1.10,.040,.30,(0,.555,.70),C,r=.012);[X(m,'oak',.040,.535,.28,(s*.52,.268,.70),C,r=.008) for s in(-1,1)];X(m,'oak',1.02,.05,.03,(0,.12,.80),C,r=.005);return m
# ---------- the players' things
def orpod():   # the conductor's step, with a rail, a desk and a baton
    m=M();X(m,'oak',1.0,.17,1.0,(0,.085,0),MH,r=.010);X(m,'wool',.95,.010,.95,(0,.175,0),(.20,.025,.045),r=.003);X(m,'oak',.62,.085,.26,(0,.0425,-.61),MH,r=.010)
    for s in(-1,1):T(m,'brass',[(s*.44,.17,.46),(s*.44,1.02,.46),(s*.41,1.06,.46),(0,1.06,.46)],.016,10,BR2,k=0);[cy(m,'brass',.032,.012,(s*.44,.175,z),BR2,n=18) for z in(.46,.02)];T(m,'brass',[(s*.44,1.00,.46),(s*.44,1.00,.02),(s*.44,.17,.02)],.016,10,BR2)
    cy(m,'black',.012,.84,(0,.18,.24),IR2,n=12);cy(m,'black',.15,.014,(0,.180,.24),IR2,n=30);o=M();X(o,'black',.62,.40,.010,(0,.20,0),IR2,r=.004);X(o,'black',.62,.012,.055,(0,.006,-.026),IR2,r=.003);[X(o,'paper',.235,.32,.004,(s*.120,.175,-.008),IVR,r=.001) for s in(-1,1)];[X(o,'plas',.19,.0018,.0008,(s*.120,.06+.030*i,-.0104),(.12,.12,.12),r=.0002) for s in(-1,1) for i in range(9)];m.merge(o,(0,1.00,.26),rx=.85);bar7(m,'gloss',(-.14,1.028,.225),(.20,1.040,.245),.0026,IVR,6);S(m,'oak',.012,(-.145,1.027,.2245),NAT,n=10);return m
def orchr():   # the player's chair: straight, firm, open at the sides
    m=M();D=IR2
    for s in(-1,1):T(m,'black',[(s*.20,.0,.20),(s*.20,.44,.19),(s*.20,.455,.0),(s*.20,.44,-.19)],.012,8,D,k=0);T(m,'black',[(s*.20,.0,-.25),(s*.20,.44,-.19),(s*.195,.66,-.225),(s*.19,.84,-.265)],.012,8,D,k=5);[cy(m,'plas',.016,.012,(s*.20,0,z),BK,n=10) for z in(.20,-.25)]
    T(m,'black',[(-.20,.24,-.22),(.20,.24,-.22)],.009,7,D);cush(m,.44,.055,.42,(0,.475,.0),'leather',.012,C=(.13,.13,.14));o=M();cush(o,.40,.24,.045,(0,0,0),'leather',.010,C=(.13,.13,.14));m.merge(o,(0,.75,-.232),rx=-.17);return m
def orstd():   # the black desk every orchestra uses
    m=M();[T(m,'black',[(0,.12,0),(.24*np.cos(a),.010,.24*np.sin(a))],.009,7,IR2) for a in(pi/2,pi/2+2*pi/3,pi/2+4*pi/3)];cy(m,'black',.012,1.0,(0,.05,0),IR2,n=12);cy(m,'steel',.008,.12,(0,1.02,0),CH,n=10);o=M();X(o,'black',.51,.33,.008,(0,.17,0),IR2,r=.004);X(o,'black',.51,.010,.060,(0,.005,.030),IR2,r=.003);[X(o,'paper',.218,.295,.003,(s*.111,.160,.007),IVR,r=.001) for s in(-1,1)];[[X(o,'plas',.180,.0014,.0008,(s*.111,.050+.044*i+.0060*j,.0089),(.15,.15,.15),r=.0002) for j in range(5)] for s in(-1,1) for i in range(6)];m.merge(o,(0,1.03,.02),rx=-.42);return m
# ---------- the modern band
def gstd(m,z=-.05,h=.62,w=.12):legs3(m,.21,.26,z=z);T(m,'black',[(0,.24,z),(0,h,z-.08)],.007,8,IR2);[T(m,'black',[(0,.16,z),(s*w,.12,z+.04),(s*(w+.005),.125,z+.125),(s*(w+.005),.15,z+.135)],.006,8,IR2,k=4) for s in(-1,1)]
def elg(C=(1,1,1),bass=0,hol=0):   # an electric guitar on its stand; bass: long neck, four strings; hol: arched and hollow
    m=M();gstd(m);o=M();k=1.12 if bass else 1.
    if hol:P=[(0,0),(.11,.010),(.190,.075),(.196,.150),(.150,.225),(.128,.262),(.140,.325),(.118,.385),(.070,.350),(.034,.330),(-.034,.345),(-.085,.420),(-.138,.385),(-.146,.320),(-.128,.262),(-.150,.225),(-.196,.150),(-.190,.075),(-.11,.010)]
    else:P=[(.02,.004),(.10,.010),(.158,.065),(.150,.140),(.120,.200),(.128,.262),(.140,.312),(.112,.336),(.070,.292),(.034,.262),(-.034,.272),(-.075,.312),(-.118,.392),(-.150,.378),(-.148,.300),(-.122,.215),(-.150,.140),(-.166,.080),(-.120,.022)]
    P=[(x*k,y*k) for x,y in P];Q=blob(P,5);t=.052 if hol else .042;upr(o,'gloss' if hol else 'enamel',Q,-t/2,t,C,.007);z=t/2;nt=.80*k if bass else .72;y0=.262*k;FB=EB if not bass else RW
    if hol:
        c=Q.mean(0);Q2=np.r_[Q,Q[:1]];T(o,'gloss',np.c_[c+(Q2-c)*.985,np.full(len(Q2),z-.002)],.003,5,IVR)
        for s in(-1,1):T(o,'plas',[(s*.105,.225,z+.0005),(s*.120,.212,z+.0005),(s*.112,.165,z+.0005),(s*.130,.115,z+.0005),(s*.144,.103,z+.0005)],.0035,6,BK,k=5)
    else:upr(o,'plas',blob([(.02,.045*k),(.088*k,.06*k),(.110*k,.11*k),(.086*k,.19*k),(.092*k,.252*k),(.060*k,.262*k),(.040*k,.235*k),(-.040*k,.235*k),(-.062*k,.215*k),(-.050*k,.12*k),(-.030*k,.06*k)],5),z,.003,IVR,.001)
    BW(o,'gloss',.042 if bass else .044,nt+.03,.022,(0,y0+nt/2-.02,z-.002),NAT if not hol else MH,r=.008);BW(o,'gloss',.044 if bass else .046,nt+.0,.006,(0,y0+nt/2-.005,z+.012),FB,r=.002);yn=y0+nt-.006;sc=yn-(.080*k);[X(o,'steel',.045,.0022,.003,(0,yn-sc*(1-2**(-i/12)),z+.0155),CH,r=.0008) for i in range(21 if not bass else 20)]
    for i in(3,5,7,9,12,15,17):y=yn-sc*(1-(2**(-i/12)+2**(-(i-1)/12))/2);[disc(o,'gloss',.0030,.001,(x,y,z+.0148),IVR,n=10) for x in((-.010,.010) if i==12 else (0,))]
    ns=4 if bass else 6;H9=[(-.022,yn),(.022,yn),(.036,yn+.045),(.030,yn+.13),(.0,yn+.165),(-.030,yn+.13),(-.036,yn+.045)];upr(o,'gloss' if hol else 'enamel',H9,z-.014,.015,C,.003)
    for s in(-1,1):
        for j in range(ns//2):y=yn+.045+(.060 if bass else .034)*j;disc(o,'steel',.0042,.012,(s*.017,y,z+.001),CH,n=10);T(o,'steel',[(s*.030,y,z-.008),(s*.050,y,z-.008)],.0025,6,CH);X(o,'gloss' if hol else 'steel',.012,.016 if not bass else .024,.007,(s*.056,y,z-.008),IVR if hol else CH,r=.003)
    yb=.080*k;X(o,'steel',.085,.030,.010,(0,yb,z+.006),CH,r=.003);[X(o,'steel',.009,.018,.005,(-.026+.052*i/(ns-1),yb,z+.012),CH,r=.001) for i in range(ns)]
    for y in((.125*k,.215*k) if not bass else(.150*k,)):X(o,'plas' if not hol else 'steel',.080 if not bass else .086,.036 if hol else .022 if not bass else .040,.010,(0,y,z+.006),(BK if not hol else CH),r=.004);[disc(o,'steel',.0030,.0015,(-.026+.052*i/(ns-1),y,z+.0112),CH,n=8) for i in range(ns)]
    [cy(o,'plas',.0105,.012,(x*k,y*k,z+(.003 if not hol else 0)),IVR if not hol else (.80,.52,.18),n=18,rx=pi/2) for x,y in(((.078,.085),(.092,.125),(.084,.165)) if not hol else((.105,.060),(.145,.085),(.120,.105),(.155,.125)))]
    for i in range(ns):x=-.026+.052*i/(ns-1);T(o,'steel',[(x,yb,z+.016),(x*.62,yn,z+.0175),(x*.60,yn+.045,z+.004)],.0008 if not bass else .0013,5,CH)
    m.merge(o,(0,.145,.030),rx=-.13);return m
def elvio():   # an electric violin: an open frame on a stand
    m=M();legs3(m,.17,.20,z=-.05);cy(m,'black',.008,.56,(0,.17,-.05),IR2,n=10);[T(m,'black',[(0,.185,-.05),(s*.055,.175,-.02),(s*.060,.180,.055),(s*.060,.215,.062)],.0055,7,IR2,k=4) for s in(-1,1)];o=M();E='enamel';C=(1,1,1)
    limb(o,E,[(0,.0,0),(0,.18,0),(0,.36,0)],[.050,.042,.030],.026,C,k=5,n=12)
    for s in(-1,1):limb(o,E,[(s*.010,.012,0),(s*.075,.030,0),(s*.102,.095,0),(s*.070,.160,0)] if s<0 else [(.010,.012,0),(.082,.030,0),(.104,.105,0),(.066,.185,0),(.072,.255,0),(.080,.300,0),(.045,.335,0),(.008,.330,0)],.018,.020,C,k=6,n=10)
    X(o,E,.024,.15,.020,(0,.42,0),C,r=.006);upr(o,'gloss',[(-.012,.485),(.012,.485),(.021,.225),(-.021,.225)],.018,.008,EB,.002);X(o,'oak',.040,.028,.004,(0,.150,.030),NAT,r=.001);upr(o,'gloss',[(-.007,.02),(.007,.02),(.018,.10),(-.018,.10)],.018,.006,EB,.002);upr(o,E,[(-.014,.485),(.014,.485),(.020,.56),(0,.585),(-.020,.56)],-.008,.014,C,.003);[(T(o,'steel',[(s*.012,y,0),(s*.036,y,0)],.0028,6,CH)) for s,y in((1,.505),(-1,.515),(1,.535),(-1,.545))]
    [T(o,'steel',[(x*.6,.10,.026),(x,.152,.043),(x*.55,.50,.026)],.0006,5,CH) for x in(-.015,-.005,.005,.015)];X(o,'gloss',.055,.012,.045,(-.034,.020,.026),EB,r=.006);[cy(o,'plas',.006,.006,(-.092,.085+.022*i,.010),BK,n=12,rx=pi/2) for i in(0,1)];m.merge(o,(0,.185,.012),rx=-.09);T(m,'black',[(0,.66,-.05),(.105,.66,-.05),(.115,.66,-.02)],.0045,7,IR2,k=3);bow9(m,.112,.0,.68,-.022,(.09,.09,.10));return m
def elamp(stk=0):   # an amplifier covered in black cloth; stk: a tall one of two parts
    m=M();C=(1,1,1);W,D=(.70,.34) if stk else(.56,.26)
    def box(y,h,gr,panel):
        X(m,'leather',W,h,D,(0,y+h/2,0),C,r=.012);[X(m,'plas',.032,.032,.032,(s*(W/2-.013),y+h*(q>0)-(.013*q),D/2-.013),BK,r=.006) for s in(-1,1) for q in(-1,1)]
        g0=y+.045;g1=y+h-(.115 if panel else .045)
        if gr:X(m,'linen',W-.08,g1-g0,.010,(0,(g0+g1)/2,D/2+.001),(.36,.34,.31),r=.003);[X(m,'plas',a,b,.006,(x,yy,D/2+.007),IVR,r=.001) for a,b,x,yy in((W-.08,.005,0,g0),(W-.08,.005,0,g1),(.005,g1-g0,-(W-.08)/2,(g0+g1)/2),(.005,g1-g0,(W-.08)/2,(g0+g1)/2))]
        if panel:
            X(m,'steel',W-.08,.060,.008,(0,y+h-.065,D/2+.001),(.62,.60,.55),r=.002)
            for i in range(8 if not stk else 9):x=-W/2+.095+(W-.24)*i/8;cy(m,'plas',.0125,.018,(x,y+h-.065,D/2+.003),BK,n=16,rx=pi/2);X(m,'plas',.0022,.011,.0012,(x,y+h-.060,D/2+.0215),IVR,r=.0003)
            disc(m,'led',.0060,.006,(W/2-.075,y+h-.065,D/2+.004),(1.,.22,.12),n=12);[disc(m,'steel',.008,.006,(W/2-.108,y+h-.065,D/2+.004),(.3,.3,.3),n=12)]
        T(m,'leather',[(-.11,y+h,0),(-.085,y+h+.030,0),(0,y+h+.036,0),(.085,y+h+.030,0),(.11,y+h,0)],.010,8,BK,k=4)
    if stk:box(.035,.70,1,0);m.p['leather'].pop();box(.745,.28,0,1);[X(m,'linen',W-.08,.075,.010,(0,.825,D/2+.001),(.36,.34,.31),r=.003)]
    else:box(.02,.50,1,1)
    [cy(m,'plas',.018,.036 if stk else .022,(a*(W/2-.05),0,b*(D/2-.05)),BK,n=12) for a in(-1,1) for b in(-1,1)];return m
def elped():   # effect pedals on a board, joined by short cables
    m=M();X(m,'black',.62,.012,.30,(0,.052,0),IR2,r=.004,rx=.11);[X(m,'black',.62,.030,.012,(0,y,z),IR2,r=.003) for y,z in((.016,.142),(.045,-.142))]
    Cs=[(.86,.28,.18),(.95,.74,.24),(.22,.52,.62),(.44,.66,.36),(.55,.34,.62),(.92,.90,.86),(.20,.28,.50)]
    P=[(-.24,.055),(-.145,.055),(-.05,.055),(.045,.055),(-.20,-.075),(-.09,-.075),(.02,-.075)]
    for i,(x,z) in enumerate(P):
        y=.060-z*.11;o=M();X(o,'enamel',.074,.040,.112,(0,.020,0),Cs[i],r=.007);cy(o,'steel',.0085,.012,(0,.040,.034),CH,n=14);disc(o,'led',.0028,.003,(0,.040,.008),((1.,.15,.1),(.2,1.,.4))[i%2],rx=0,n=10);[cy(o,'plas',.0085,.012,(q*.020,.040,-.030),(BK,IVR)[i%2],n=14) for q in(-1,1)];m.merge(o,(x,y,z),rx=.11)
        if i in(0,1,2,4,5):T(m,'plas',[(x+.037,y+.022,z+.01),(x+.047,y+.030,z-.012),(x+.058,y+.022,z+.01)],.0032,6,BK,k=4)
    o=M();X(o,'black',.105,.020,.25,(0,.012,0),IR2,r=.006);X(o,'black',.095,.016,.245,(0,.040,0),IR2,r=.005,rx=.13);[X(o,'plas',.080,.004,.006,(0,.050-.0026*i+.013,-.10+.022*i),(.14,.14,.14),r=.001,rx=.13) for i in range(10)];m.merge(o,(.225,.060,-.01),rx=.11);T(m,'plas',[(.18,.085,.05),(.13,.08,.0),(.08,.085,-.05)],.0032,6,BK,k=4);T(m,'plas',[(-.277,.075,.06),(-.33,.03,.10),(-.36,.006,.02),(-.33,.006,-.16),(-.20,.006,-.22)],.0036,6,BK,k=5);return m
def elkit():   # a five piece drum kit with cymbals and a stool
    m=M();E='enamel';C=(1,1,1);o=dru(.28,.42,C,E,8,1);m.merge(o,(0,.295,-.19),rx=pi/2);[T(m,'steel',[(s*.25,.16,.12),(s*.36,.010,.20)],.008,7,CH) for s in(-1,1)]
    for s,r,h in((-1,.135,.19),(1,.152,.21)):m.merge(dru(r,h,C,E,6),(s*.175,.66,-.02),rx=-.30,rz=s*.10);T(m,'steel',[(s*.03,.55,.02),(s*.03,.70,.03),(s*.10,.73,.01)],.010,8,CH,k=0)
    m.merge(dru(.205,.38,C,E,8),(-.56,.20,-.44));[T(m,'steel',[(-.56+.222*np.cos(a),.45,-.44+.222*np.sin(a)),(-.56+.222*np.cos(a),.16,-.44+.222*np.sin(a)),(-.56+.25*np.cos(a),.005,-.44+.25*np.sin(a))],.007,7,CH) for a in(.4,.4+2*pi/3,.4+4*pi/3)]
    tri(m,.40,-.48,.50,.22);[T(m,'steel',[(.40,.50,-.48),(.40+.13*np.cos(a),.53,-.48+.13*np.sin(a)),(.40+.165*np.cos(a),.57,-.48+.165*np.sin(a))],.006,6,CH,k=3) for a in(.5,.5+2*pi/3,.5+4*pi/3)];m.merge(dru(.170,.125,CH,'steel',8),(.40,.545,-.48),rx=-.05)
    tri(m,.72,-.36,.86,.21);cym(m,.175,(.72,.84,-.36),bolt=0);o=M();cym(o,.175,(0,0,0),bolt=0);m.merge(o,(.72,.838,-.36),rx=pi);X(m,'steel',.075,.012,.22,(.72,.060,-.50),CH,r=.004,rx=-.14)
    for x,z,h,R,t in((.60,.10,1.18,.205,-.24),(-.62,.02,1.08,.255,-.20)):tri(m,x,z,h,.25);cym(m,R,(x,h,z),rx=t)
    X(m,'steel',.085,.012,.24,(0,.055,-.36),CH,r=.004,rx=-.16);bar7(m,'steel',(0,.10,-.25),(0,.34,-.23),.005,CH,6);S(m,'linen',.026,(0,.35,-.225),IVR,n=12)
    tri(m,.0,-.86,.44,.21);cy(m,'leather',.165,.075,(0,.44,-.86),(.12,.12,.13),n=36);[bar7(m,'oak',(.30+.03*i,.685,-.44),(.53+.02*i,.680,-.56+.05*i),.0065,NAT,7) for i in(0,1)];return m
def eledr():   # an electronic kit: quiet rubber and mesh pads on a frame
    m=M();D=(.14,.145,.155)
    for s in(-1,1):T(m,'black',[(s*.52,.02,-.22),(s*.52,.84,-.10)],.018,10,IR2);T(m,'black',[(s*.52,.02,-.34),(s*.52,.02,.18)],.018,10,IR2);T(m,'black',[(s*.52,.70,-.12),(s*.30,.72,.10)],.018,10,IR2);[cy(m,'plas',.024,.020,(s*.52,0,z),BK,n=12) for z in(-.33,.17)]
    T(m,'black',[(-.30,.72,.10),(.30,.72,.10)],.018,10,IR2)
    def pad(x,y,z,r,rx,rz=0,cy_=0):
        o=M();cy(o,'plas',r,.045 if not cy_ else .012,(0,0,0),D,n=36);cy(o,'plas',r*.90,.003,(0,.045 if not cy_ else .012,0),(.86,.86,.85) if not cy_ else (.20,.205,.215),n=34);rng(o,'plas',r*.96,.007,(0,.045 if not cy_ else .012,0),BK,n=36)
        if cy_:S(o,'plas',r*.20,(0,.012,0),BK,n=14,sy=.45)
        m.merge(o,(x,y,z),rx=rx,rz=rz)
    for x,y,z,r in((-.19,.80,.06,.115),(.19,.80,.06,.115),(-.47,.62,-.33,.130)):pad(x,y,z,r,-.32);bar7(m,'black',(x,y-.02,z+.01),(x*.95,y-.09,.10 if z>-.1 else -.15),.010,IR2,7)
    pad(.44,.62,-.36,.150,-.08);bar7(m,'black',(.44,.60,-.35),(.52,.52,-.17),.010,IR2,7)
    for x,y,z,r in((.52,1.06,.0,.165),(-.52,1.06,.0,.175)):pad(x,y,z,r,-.28,cy_=1);T(m,'black',[(x,.82,-.11),(x,1.02,-.05),(x,1.055,.0)],.010,8,IR2,k=3)
    pad(.74,.84,-.28,.145,-.06,cy_=1);T(m,'black',[(.52,.76,-.12),(.68,.79,-.20),(.74,.83,-.27)],.010,8,IR2,k=3)
    o=M();cy(o,'plas',.115,.045,(0,0,0),D,n=34);cy(o,'plas',.100,.003,(0,.045,0),(.86,.86,.85),n=32);m.merge(o,(0,.24,-.03),rx=-pi/2);T(m,'black',[(0,.36,.0),(0,.02,.03)],.014,8,IR2);T(m,'black',[(-.14,.015,.03),(.14,.015,.03)],.012,8,IR2);X(m,'steel',.085,.012,.24,(0,.050,-.26),CH,r=.004,rx=-.16);bar7(m,'steel',(0,.09,-.15),(0,.26,-.11),.005,CH,6);S(m,'linen',.022,(0,.27,-.105),IVR,n=12);X(m,'steel',.075,.012,.22,(.66,.055,-.52),CH,r=.004,rx=-.16);X(m,'plas',.09,.05,.26,(.66,.026,-.50),D,r=.008)
    o=M();X(o,'plas',.24,.032,.15,(0,0,0),D,r=.008);X(o,'led',.075,.002,.038,(-.045,.017,.030),(.35,.75,1.),r=.0005);[disc(o,'plas',.0065,.006,(-.09+.030*i,.017,-.035),(.62,.63,.65),rx=0,n=10) for i in range(7)];disc(o,'plas',.014,.012,(.060,.017,.030),BK,rx=0,n=16);m.merge(o,(-.42,.90,-.17),rx=-.45,ry=.35);tri(m,0,-.72,.44,.21);cy(m,'leather',.165,.075,(0,.44,-.72),(.12,.12,.13),n=36);return m
def synb(m,W,n,D_=.30,H_=.075,C=(.15,.155,.17),wood=1,seed=3,kz=None):   # a synthesizer: keys, wheels, knobs, sliders, a small screen; lies with its under side at y=0
    g=rnd(seed);X(m,'enamel',W,H_*.62,D_,(0,H_*.31,0),C,r=.008);X(m,'enamel',W,H_*.55,D_*.52,(0,H_*.72,-D_*.24),C,r=.006,rx=.05)
    if wood:[X(m,'oak',.022,H_*1.25,D_+.01,(s*(W/2+.010),H_*.60,0),(.62,.36,.20),r=.006) for s in(-1,1)]
    kw=W-.13;o=M();keys(o,kw,0,0,n,D_*.44);m.merge(o,(.055,H_*.66,D_*.265));[(X(m,'plas',.014,.010,.052,(-W/2+.030+.028*i,H_*.70,D_*.25),(.5,.5,.52),r=.004)) for i in(0,1)]
    y=H_*1.02;nk=int((W-.26)/.045)
    for i in range(nk):
        x=-W/2+.05+.045*i
        for j in(0,1):zz=-D_*.40+.052*j;cy(m,'plas',.0095,.013,(x,y-.052*.05*j+.0005,zz),(BK,(.85,.45,.16),(.8,.8,.78))[int(g.random()*2.3)],n=14);X(m,'plas',.002,.001,.008,(x,y+.0138-.0026*j,zz-.004),IVR,r=.0003)
    X(m,'led',.105,.002,.046,(W/2-.115,y+.0005,-D_*.34),(.45,.85,1.),r=.0005);[(X(m,'plas',.004,.002,.056,(W/2-.165+.020*i,y-.004,-D_*.13),(.02,.02,.02),r=.0005),X(m,'plas',.012,.012,.008,(W/2-.165+.020*i,y+.003,-D_*.13+.016*np.sin(i*1.9)),IVR,r=.002)) for i in range(7)]
    return m
def xst(m,W,h,d=.30):   # crossed legs under a keyboard
    for z in(-1,1):T(m,'black',[(-z*W*.34,.018,z*.016),(z*W*.34,h-.012,z*.016)],.014,9,IR2)
    for s in(-1,1):T(m,'black',[(s*W*.34,h-.012,-d/2),(s*W*.34,h-.012,d/2)],.014,9,IR2);T(m,'black',[(s*W*.34,.018,-d*.62),(s*W*.34,.018,d*.62)],.014,9,IR2);[cy(m,'plas',.018,.024,(s*W*.34,0,q*d*.6),BK,n=10) for q in(-1,1)]
def elsyn():m=M();xst(m,.86,.84);o=M();synb(o,.86,29);m.merge(o,(0,.84,0));return m
def el2ti():   # two keyboards one above the other, the way stage players set them
    m=M()
    for s in(-1,1):T(m,'black',[(s*.38,.02,.17),(s*.38,1.10,-.20)],.018,10,IR2);T(m,'black',[(s*.38,.02,-.24),(s*.38,.50,.005)],.016,10,IR2);[(T(m,'black',[(s*.38,y,z),(s*.38,y+.015,z+.32)],.014,9,IR2)) for y,z in((.745,-.09),(1.02,-.17))];[cy(m,'plas',.022,.020,(s*.38,0,z),BK,n=10) for z in(.17,-.24)]
    T(m,'black',[(-.38,.38,.045),(.38,.38,.045)],.014,9,IR2);o=M();X(o,'enamel',1.30,.10,.30,(0,.05,0),(.12,.12,.13),r=.012);keys(o,1.18,.106,.075,52,.135);X(o,'enamel',1.30,.022,.12,(0,.111,-.09),(.12,.12,.13),r=.005);[cy(o,'plas',.010,.012,(-.5+.08*i,.121,-.09),IVR,n=14) for i in range(6)];X(o,'led',.12,.002,.05,(.10,.1225,-.09),(.45,.85,1.),r=.0005);m.merge(o,(0,.772,.06));o=M();synb(o,.86,29,.28,.07,(.72,.16,.14),0,9);m.merge(o,(0,1.048,-.03),rx=.10);return m
def elmod():   # a modular synthesizer: rows of small panels joined by colored cables
    m=M();W,H_,D_=.92,.80,.22;g=rnd(5);C=(.62,.36,.20);[X(m,'oak',.022,H_,D_,(s*(W/2+.011),H_/2,0),C,r=.005) for s in(-1,1)];X(m,'oak',W+.044,.022,D_,(0,H_-.011,0),C,r=.005);X(m,'oak',W+.044,.022,D_,(0,.011,0),C,r=.005);X(m,'black',W,H_-.04,.012,(0,H_/2,-D_/2+.03),IR2,r=.002);J=[]
    for r in range(5):
        y=.095+.152*r;x=-W/2+.004;z=.055
        while x<W/2-.03:
            w=float(g.choice([.040,.050,.061,.081,.101]));w=min(w,W/2-.004-x);c=((.86,.86,.84),(.20,.205,.22),(.75,.76,.78),(.16,.24,.34),(.85,.80,.66))[int(g.random()*5)];X(m,'enamel',w-.0015,.146,.004,(x+w/2,y,z),c,r=.001);n=max(1,int(w/.026))
            for i in range(n):
                xx=x+w*(i+.5)/n;dk=c[0]<.5
                for j in range(1 if w<.045 else 2):cy(m,'plas',.0075 if (i+j)%2 else .0095,.013,(xx,y+.050-.030*j,z+.002),(IVR if dk else BK),n=7,rx=pi/2);X(m,'plas',.0016,.006,.0008,(xx,y+.053-.030*j,z+.0158),(BK if dk else IVR),r=.0002)
                for j in range(2):yy=y-.032-.022*j;disc(m,'steel',.0042,.003,(xx,yy,z+.002),CH,n=6);X(m,'plas',.0036,.0036,.001,(xx,yy,z+.0052),BK,r=.0002);J.append((xx,yy))
                if g.random()<.55:disc(m,'led',.0026,.003,(xx,y-.010,z+.002),((1.,.2,.12),(.25,1.,.4),(.35,.7,1.))[int(g.random()*3)],n=8)
            x+=w
    cs=[(.88,.22,.16),(.96,.74,.20),(.20,.60,.36),(.20,.42,.82),(.92,.92,.90),(.90,.45,.70)]
    for k in range(26):
        a=J[int(g.random()*len(J))];b=J[int(g.random()*len(J))]
        if abs(a[0]-b[0])>.42 or abs(a[1]-b[1])>.34 or a==b:continue
        q=min(a[1],b[1])-.05-abs(a[0]-b[0])*.25;q=max(q,.03);T(m,'plas',[(a[0],a[1],.060),(a[0],a[1]-.004,.085),((a[0]*2+b[0])/3,(a[1]+q)/2,.105),((a[0]+b[0])/2,q,.108),((a[0]+2*b[0])/3,(b[1]+q)/2,.105),(b[0],b[1]-.004,.085),(b[0],b[1],.060)],.0024,5,cs[k%6],k=4);[cy(m,'plas',.0040,.020,(p[0],p[1],.060),cs[k%6],n=8,rx=pi/2) for p in(a,b)]
    return m
def eldrm():   # a drum machine: a row of sixteen buttons, one for each step of the beat
    m=M();C=(.80,.79,.75);X(m,'enamel',.42,.042,.25,(0,.024,0),C,r=.008);X(m,'enamel',.42,.022,.10,(0,.050,-.070),C,r=.005,rx=.10);[cy(m,'plas',.010,.006,(a*.18,0,b*.10),BK,n=10) for a in(-1,1) for b in(-1,1)]
    cs=((.86,.24,.16),(.94,.52,.16),(.95,.80,.28),(.94,.93,.88))
    for i in range(16):x=-.184+.0245*i;X(m,'plas',.0195,.012,.036,(x,.050,.090),cs[i//4],r=.003);disc(m,'led',.0024,.0025,(x,.0555,.100),(1.,.22,.12) if i in(0,4,8,10,12) else (.30,.08,.06),rx=0,n=8)
    for i in range(11):
        for j in(0,1):cy(m,'plas',.0085,.014,(-.180+.031*i,.0455 if j else .058,.040-.072*j-.010),(BK,(.90,.50,.18))[j and i%3==0],n=14)
    X(m,'led',.075,.002,.030,(.158,.0645,-.075),(1.,.35,.15),r=.0005);[cy(m,'plas',.0125,.014,(-.18+.040*i,.062,-.090),BK,n=16) for i in range(7)];return m
def elsmp():   # sixteen soft pads that light up; each one plays a sound
    m=M();X(m,'enamel',.25,.038,.29,(0,.022,0),(.14,.145,.155),r=.010);[cy(m,'plas',.010,.005,(a*.10,0,b*.12),BK,n=10) for a in(-1,1) for b in(-1,1)];L4=((.95,.30,.24),(.98,.70,.22),(.30,.80,.46),(.28,.58,.98),(.72,.42,.92),(.96,.52,.74))
    for i in range(4):
        for j in range(4):c=L4[(i*3+j*2)%6];X(m,'plas',.049,.010,.049,(-.0825+.055*i,.0445,-.020+.050*j),(.70,.70,.70),r=.004);X(m,'led' if (i+j)%3==0 else 'plas',.040,.0015,.040,(-.0825+.055*i,.0500,-.020+.050*j),c,r=.0005)
    X(m,'led',.088,.002,.040,(-.055,.0415,-.110),(.45,.85,1.),r=.0005);[cy(m,'plas',.0085,.014,(.020+.028*i,.041,-.122+.030*j),IVR,n=14) for i in range(4) for j in(0,1)];return m
def eldj():   # two record decks and a mixer on a table
    m=M();W,D_,H_=1.36,.52,.90;X(m,'black',W,.034,D_,(0,H_-.017,0),IR2,r=.006);[[T(m,'black',[(s*(W/2-.05),.0,q*(D_/2-.05)),(s*(W/2-.05),H_-.03,q*(D_/2-.05))],.018,9,IR2) for s in(-1,1)] for q in(-1,1)];X(m,'black',W-.10,.022,D_-.08,(0,.34,0),IR2,r=.005)
    for s in(-1,1):
        o=M();X(o,'enamel',.45,.085,.36,(0,.055,0),(.70,.71,.73),r=.012);[cy(o,'plas',.022,.016,(a*.19,0,b*.14),BK,n=14) for a in(-1,1) for b in(-1,1)];cy(o,'steel',.160,.016,(-.045,.098,0),CH,n=60);[disc(o,'plas',.0022,.002,(-.045+.1605*np.cos(a),.1055,.1605*np.sin(a)),BK,rx=0,n=6) for a in np.arange(40)*2*pi/40];cy(o,'gloss',.150,.003,(-.045,.1145,0),(.03,.03,.032),n=56);[rng(o,'gloss',r,.0007,(-.045,.1176,0),(.10,.10,.11),n=48,q=3) for r in(.065,.085,.105,.125,.142)];cy(o,'paper',.050,.001,(-.045,.1175,0),((.92,.62,.20),(.30,.60,.72))[s>0],n=36);cy(o,'steel',.0035,.014,(-.045,.117,0),CH,n=8)
        cy(o,'steel',.030,.030,(.165,.097,-.115),CH,n=24);T(o,'steel',[(.165,.140,-.150),(.165,.140,-.060),(.160,.138,.040),(.120,.130,.095),(.085,.124,.108)],.0048,8,CH,k=5);X(o,'plas',.016,.012,.034,(.073,.124,.112),BK,r=.003,ry=-1.1);cy(o,'steel',.013,.024,(.165,.128,-.158),CH,n=16);X(o,'plas',.022,.003,.115,(.195,.099,.085),BK,r=.001);X(o,'steel',.018,.012,.010,(.195,.103,.080),CH,r=.002);cy(o,'steel',.018,.006,(-.200,.097,.150),CH,n=20);m.merge(o,(s*.435,H_,0))
        X(m,'paper',.32,.32,.30,(s*.42,.51,0),((.72,.30,.22),(.24,.42,.52))[s>0],r=.004);[X(m,'paper',.315-.0,.318,.006,(s*.42,.520,-.13+.024*i),((.90,.82,.66),(.32,.46,.58),(.80,.36,.24),(.92,.72,.28))[i%4],r=.001) for i in range(12)]
    X(m,'enamel',.31,.080,.36,(0,H_+.040,0),(.13,.135,.145),r=.008);y=H_+.080
    for i in range(4):x=-.105+.070*i;[cy(m,'plas',.0105,.015,(x,y,-.135+.042*j),((.88,.30,.20) if j==0 else BK if 0 else (.60,.61,.63)),n=14) for j in range(4)];X(m,'plas',.005,.002,.080,(x,y+.0005,.078),(.02,.02,.02),r=.0005);X(m,'plas',.020,.014,.012,(x,y+.007,.060+.030*(i%2)),IVR,r=.003)
    X(m,'plas',.080,.002,.005,(0,y+.0005,.150),(.02,.02,.02),r=.0005);X(m,'plas',.012,.016,.022,(.010,y+.008,.150),IVR,r=.003);[X(m,'led',.006,.0015,.006,(q*.012,y+.001,-.020+.010*i),((1.,.2,.1) if i<2 else (1.,.8,.2) if i<4 else (.2,1.,.4)),r=.0003) for q in(-1,1) for i in range(8)];return m
def elcon():   # a studio desk with a mixing console, a screen and two loudspeakers
    m=M();W=1.90;C=(.62,.36,.20);[X(m,'oak',.06,.74,.74,(s*(W/2-.03),.37,0),C,r=.008) for s in(-1,1)];X(m,'oak',W,.040,.80,(0,.76,.0),C,r=.010);X(m,'oak',W-.12,.30,.030,(0,.58,-.34),C,r=.005);o=M();cw=1.16;X(o,'enamel',cw,.085,.52,(0,.045,0),(.16,.165,.18),r=.010);[X(o,'oak',.026,.12,.54,(s*(cw/2+.012),.055,0),C,r=.008) for s in(-1,1)];n=24;y=.0885;cc=((.86,.30,.22),(.95,.74,.26),(.30,.62,.80),(.62,.64,.66),(.46,.72,.42))
    for i in range(n):
        x=-cw/2+.05+(cw-.10)*i/(n-1);X(o,'plas',.0045,.002,.105,(x,y,.170),(.02,.02,.02),r=.0005);X(o,'plas',.016,.013,.024,(x,y+.006,.170+.036*np.sin(i*1.7)),IVR if i<n-2 else (.86,.24,.18),r=.003);[cy(o,'plas',.0080,.012,(x,y-.001,.075-.043*j),cc[j%5],n=10) for j in range(6)];X(o,'led',.010,.0015,.006,(x,y+.0005,.100),(.25,1.,.45) if i%3 else (1.,.3,.15),r=.0003);X(o,'plas',.034,.002,.012,(x,y,.236),IVR,r=.0004)
    m.merge(o,(0,.785,.09),rx=.06);X(m,'black',.62,.37,.030,(0,1.19,-.25),IR2,r=.006);X(m,'led',.59,.34,.003,(0,1.19,-.2335),(.10,.13,.18),r=.001);[X(m,'led',.10+.05*((i*7)%5),.022,.0015,(-.24+.12*((i*3)%4)+.03,1.05+.035*i,-.2315),cc[i%5],r=.0004) for i in range(9)];X(m,'black',.05,.22,.03,(0,.90,-.28),IR2,r=.005);X(m,'black',.24,.012,.16,(0,.787,-.27),IR2,r=.004)
    for s in(-1,1):o=M();spkr(o);m.merge(o,(s*.70,.78,-.20),ry=-s*.42)
    return m
def spkr(o,W=.21,H_=.34,D_=.25):   # a small studio loudspeaker
    X(o,'black',W,H_,D_,(0,H_/2,0),IR2,r=.012);c=(.86,.72,.30);[(rng(o,'black',r+.006,.004,(0,y,D_/2+.001),(.02,.02,.02),rx=pi/2,n=32),L(o,'paper',[(0,-.022),(r*.30,-.024),(r*.36,-.018),(r,.0)],(0,y,D_/2+.002),c if r>.05 else (.55,.56,.58),n=30,rx=pi/2,fl=False),S(o,'plas',r*.33,(0,y,D_/2-.012),(.12,.12,.13),n=12)) for y,r in((H_*.35,.072),(H_*.78,.026))];disc(o,'led',.0028,.003,(W/2-.02,.02,D_/2),(.35,.7,1.),n=8)
def elmon():m=M();X(m,'black',.26,.020,.28,(0,.010,0),IR2,r=.006);cy(m,'black',.024,.86,(0,.018,0),IR2,n=16);X(m,'black',.22,.014,.24,(0,.884,0),IR2,r=.004);o=M();spkr(o);m.merge(o,(0,.892,0));return m
def elmic():   # a singer's microphone on a straight stand
    m=M();cy(m,'black',.15,.020,(0,0,0),IR2,n=40);cy(m,'steel',.0095,1.42,(0,.018,0),CH,n=12);cy(m,'plas',.017,.085,(0,.88,0),BK,n=16);o=M();cy(o,'black',.0135,.150,(0,0,0),IR2,.0190,n=20);S(o,'steel',.0275,(0,.172,0),(.66,.67,.69),n=20,sy=1.12);rng(o,'steel',.0272,.0028,(0,.166,0),CH,n=26);cy(o,'plas',.021,.045,(0,.035,0),BK,n=16);m.merge(o,(0,1.415,-.015),rx=.62);T(m,'plas',[(0,1.415,-.015),(0,1.34,-.05),(.02,1.0,-.03),(-.018,.55,.014),(.015,.06,.03),(.10,.004,.12),(.24,.004,.10)],.0034,6,BK,k=5);return m
def elcnd():   # a studio microphone hung in elastic, with a round screen before it
    m=M();legs3(m,.30,.34,r=.010);cy(m,'black',.012,1.20,(0,.30,0),IR2,n=12);T(m,'black',[(-.34,1.36,0),(0,1.49,0),(.42,1.65,0)],.009,8,IR2);cy(m,'black',.030,.07,(-.36,1.32,0),IR2,n=16,rz=-1.2);cy(m,'plas',.026,.040,(0,1.47,0),BK,n=16);x=.42;T(m,'black',[(x,1.65,0),(x+.02,1.63,0),(x+.02,1.585,0)],.007,7,IR2,k=3);x+=.02
    for y in(1.36,1.50):rng(m,'black',.060,.0045,(x,y,0),IR2,n=30)
    [T(m,'black',[(x+.060*np.cos(a),1.36,.060*np.sin(a)),(x+.060*np.cos(a),1.50,.060*np.sin(a))],.0035,6,IR2) for a in(.8,.8+pi/2,.8+pi,.8+3*pi/2)];[T(m,'linen',[(x+.060*np.cos(a),y,.060*np.sin(a)),(x+.024*np.cos(a+.5),y+.010*q,.024*np.sin(a+.5))],.0016,5,(.75,.18,.18)) for a in np.arange(8)*pi/4 for y,q in((1.36,1),(1.50,-1))]
    cy(m,'enamel',.0245,.115,(x,1.32,0),(.80,.79,.76),n=24);cy(m,'steel',.0245,.075,(x,1.437,0),(.60,.61,.63),n=24);S(m,'steel',.0245,(x,1.512,0),(.60,.61,.63),n=18,sy=.6);[rng(m,'steel',.0250,.0022,(x,y,0),CH,n=24) for y in(1.437,1.512)];rng(m,'plas',.075,.0045,(x,1.47,.155),BK,rx=pi/2,n=36);disc(m,'linen',.073,.0022,(x,1.47,.154),(.10,.10,.11),n=32);T(m,'black',[(x,1.395,.155),(x+.03,1.33,.12),(x+.05,1.30,.05),(x+.012,1.30,.024)],.0035,6,IR2,k=5);return m
def elthe():   # theremin: played without touching it
    m=M();tri(m,0,0,.90,.26);C=(.62,.36,.20);X(m,'oak',.46,.105,.17,(0,.952,0),C,r=.012);X(m,'enamel',.40,.070,.004,(0,.952,.086),(.86,.84,.78),r=.002);[(cy(m,'plas',.0145,.020,(-.135+.090*i,.952,.087),BK,n=18,rx=pi/2),X(m,'plas',.0025,.012,.0012,(-.135+.090*i,.958,.1075),IVR,r=.0003)) for i in range(4)];cy(m,'steel',.0055,.46,(.195,1.0,-.03),CH,n=12);S(m,'steel',.0085,(.195,1.462,-.03),CH,n=12);T(m,'steel',[(-.225,.955,.0),(-.27,.955,.0),(-.36,.955,.055),(-.42,.955,.0),(-.36,.955,-.055),(-.27,.955,-.006),(-.225,.955,-.006)],.0052,8,CH,k=6);return m
def elktr():   # a keyboard worn like a guitar, on a stand
    m=M();gstd(m,h=.70,w=.10);o=M();C=(1,1,1);upr(o,'enamel',blob([(-.15,.02),(.02,.0),(.15,.03),(.155,.30),(.150,.62),(.10,.70),(.050,.72),(.045,1.02),(.030,1.10),(-.010,1.10),(-.020,1.02),(-.030,.74),(-.10,.70),(-.150,.62),(-.155,.30)],4),-.024,.048,C,.008);k=M();keys(k,.56,0,0,22,.13);m2=M();m2.merge(k,(0,0,0),rx=pi/2);o.merge(m2,(.075,.345,.026),rz=pi/2);X(o,'led',.045,.085,.002,(-.085,.52,.0245),(.45,.85,1.),r=.0005);[cy(o,'plas',.0090,.012,(-.085,.13+.045*i,.0235),(BK,(.92,.74,.22))[i%2],n=14,rx=pi/2) for i in range(7)];[X(o,'plas',.024,.030,.010,(.010,.80+.050*i,.028),((.9,.3,.24),(.95,.95,.92),(.3,.6,.9),(.95,.95,.92))[i],r=.003) for i in range(4)];m.merge(o,(0,.145,.030),rx=-.12);return m
def elfoa():   # four foam panels that soak up echo
    m=M();s=.30
    for i in range(2):
        for j in range(2):
            o=M();c=((.17,.175,.19),(1,1,1))[(i+j)%2];X(o,'linen',s,s,.014,(0,0,.007),c,r=.002);n=6
            for k in range(n):
                x=-s/2+s/n*(k+.5);w=s/n/2;h=s/2
                q4(o,'linen',(x-w,-h,.014),(x,-h,.050),(x,h,.050),(x-w,h,.014),c);q4(o,'linen',(x,-h,.050),(x+w,-h,.014),(x+w,h,.014),(x,h,.050),c)
                for y,sg in((-h,1),(h,-1)):q4(o,'linen',*([(x-w,y,.014),(x+w,y,.014),(x,y,.050),(x,y,.0499)] if sg>0 else [(x+w,y,.014),(x-w,y,.014),(x,y,.050),(x,y,.0499)]),c)
            m.merge(o,((i-.5)*(s+.006),(j-.5)*(s+.006),0),rz=pi/2*((i+j)%2))
    return m
WD9=['#ffffff','#e2b88a','#b5764a','#7a4a30','#4a3228'];MT9=['#ffffff','#d9dde2','#e8c69a'];EL9=['#c23a2c','#1f1f22','#f2ecdc','#2f6f8f','#3f7a55','#e6b23c','#7fb8c4','#d9718a','#6a4a8a','#c98a4e'];HL9=['#b5522c','#d08a3c','#7a2a22','#2a2a2c','#e6c48a'];BX9=['#1f1f22','#8a5a34','#e8dfc8','#6a1f26','#2f4a5f','#5f7a62']
add12('Orchestra','Music',[('or_vio','Violin on a stand','violin strings fiddle bow '+_o,lambda:orfid(1.,(.60,.26,.11)),WD9),('or_vla','Viola on a stand','viola strings violin bow '+_o,lambda:orfid(1.17,(.50,.20,.09),.74),WD9),('or_cel','Cello on a stand','cello strings bow '+_o,orcel,WD9),
 ('or_flu','Flute and piccolo on a stand','flute piccolo woodwind silver '+_o,orflu),('or_obo','Oboe on a peg','oboe woodwind reed '+_o,orobo),('or_eng','English horn on a peg','english horn oboe woodwind reed cor anglais '+_o,lambda:orobo(1)),('or_bcl','Bass clarinet','bass clarinet woodwind reed '+_o,orbcl),('or_bsn','Bassoon on a stand','bassoon woodwind reed '+_o,orbsn),('or_rec','Four recorders on a rack','recorder recorders flute woodwind school '+_o,orrec),
 ('or_hrn','French horn on a stand','french horn brass '+_o,orhrn),('or_flg','Flugelhorn on a peg','flugelhorn horn trumpet brass jazz '+_o,orpct),('or_eup','Euphonium','euphonium horn tuba brass band silver '+_o,oreup),
 ('or_tim','Pair of kettledrums','timpani kettledrum drums drum percussion copper '+_o,ortim),('or_bdr','Concert bass drum','drum percussion big '+_o,orbdr,WD9),('or_snr','Snare drum on a stand','drum percussion sticks '+_o,orsnr,WD9),('or_cym','Clash cymbals and a hanging cymbal','cymbal cymbals percussion '+_o,orcym),('or_tam','Orchestra gong','gong tam-tam percussion '+_o,ortam),
 ('or_mar','Marimba','marimba percussion mallets bars '+_o,lambda:mal9(27,2.12,.27,.13,'gloss',(.52,.23,.13),.88)),('or_xyl','Xylophone','xylophone percussion mallets bars '+_o,lambda:mal9(23,1.30,.185,.105,'gloss',(.60,.28,.15),.86,ta=.30,tb=.07)),('or_vib','Vibraphone','vibraphone vibes percussion mallets jazz bars '+_o,lambda:mal9(22,1.30,.185,.125,'steel',(.86,.87,.88),.86,ta=.46,tb=.10,ped=1,sl=0,bt=.014)),('or_glo','Glockenspiel in its case','glockenspiel bells percussion mallets bars '+_o,orglo),('or_chm','Tubular bells','bells chimes tubular percussion '+_o,orchm),('or_trp','Table of small percussion','triangle tambourine castanets woodblock maracas sleigh bells percussion '+_o,ortrp),
 ('or_cst','Celesta','celesta piano keyboard bells '+_o,orcst,WD9),('or_hps','Harpsichord','harpsichord piano keyboard baroque '+_o,orhps,['#ffffff','#e8b7a0','#c8d4e8','#f2e6b8']),('or_org','House organ with pipes','organ pipe pipes keyboard '+_o,ororg,WD9),
 ('or_pod','Conductor’s step with a desk','podium conductor baton stand rail '+_o,orpod),('or_std','Black music stand','music stand sheet notes '+_o,orstd)])
add12('Orchestra','Seating',[('or_chr','Musician’s chair','chair seat stage rehearsal '+_o,orchr)])
add12('Band and studio','Music',[('el_gtr','Electric guitar on a stand','guitar rock '+_e,elg,EL9),('el_hol','Hollow electric guitar','guitar jazz archtop '+_e,lambda:elg(hol=1),HL9),('el_bas','Electric bass guitar','bass guitar rock '+_e,lambda:elg(bass=1),EL9),('el_vio','Electric violin on a stand','violin strings bow '+_e,elvio,EL9),
 ('el_amp','Guitar amplifier','amplifier amp speaker guitar '+_e,elamp,BX9),('el_stk','Tall amplifier stack','amplifier amp speaker loudspeaker guitar stack '+_e,lambda:elamp(1),BX9),('el_ped','Board of effect pedals','pedal pedals guitar effects distortion delay '+_e,elped),
 ('el_kit','Drum kit','drum drums cymbals sticks rock jazz '+_e,elkit,EL9),('el_edr','Electronic drum kit','drum drums pads quiet practice '+_e,eledr),
 ('el_syn','Synthesizer on a stand','synthesizer synth keyboard knobs '+_e,elsyn),('el_2ti','Two keyboards on a stage stand','keyboard synthesizer piano stage '+_e,el2ti),('el_ktr','Keyboard worn like a guitar','keytar keyboard synthesizer stage '+_e,elktr,EL9),('el_mod','Modular synthesizer','synthesizer synth cables patch knobs '+_e,elmod),('el_drm','Drum machine','drum machine beat sequencer '+_e,eldrm),('el_smp','Beat pads','sampler drum pads beat hip-hop '+_e,elsmp),('el_the','Theremin','theremin antenna eerie early electronic '+_e,elthe),
 ('el_dj','Two record decks and a mixer','turntable turntables record records vinyl dj hip-hop scratch '+_e,eldj),('el_con','Mixing console in a studio desk','mixer mixing console recording desk speaker '+_e,elcon),('el_mon','Studio loudspeaker on a stand','speaker loudspeaker monitor recording '+_e,elmon,BX9),('el_mic','Singer’s microphone','microphone mic stand singing vocal '+_e,elmic),('el_cnd','Recording microphone with a screen','microphone mic stand recording podcast vocal '+_e,elcnd)])
add12('Band and studio','Wall art',[('el_foa','Four foam panels against echo','acoustic foam panel sound soft '+_e,elfoa,['#c23a2c','#2f6f8f','#6a4a8a','#e6b23c','#8a8c90'])],'w')
KIT2+=KIT12[K93:]
