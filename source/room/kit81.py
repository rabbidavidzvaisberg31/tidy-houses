"""Personal care: hair, beard, face, makeup, nails, teeth, bath, scent, basics. Our own plain packaging, no names on it and no word for whom it is; no medicines (kit6's namespace, after kit77)."""
K81=len(KIT12);W_=(1.12,1.11,1.08);CR_=(1.05,1.0,.90)
def bot7(m,x,z,r,h,C,cap=(.95,.95,.95),mat='plas',cr=.55,ch=.028,y=0,band=None,cm='plas',n=26,sx=1.):   # bottle with rounded shoulder and a cap
    q=M();L(q,mat,[(r*.92,0),(r,.003),(r,h-.012),(r*.93,h-.004),(r*cr*1.05,h),(0,h)],C=C,n=n);L(q,cm,[(0,h),(r*cr,h),(r*cr,h+ch-.002),(r*cr*.9,h+ch),(0,h+ch)],C=cap,n=n)
    if mat=='clear':L(q,'gloss',[(r*.88,.004),(r*.90,.008),(r*.90,h*.86),(0,h*.86)],C=C,n=n)
    if band is not None:L(q,'paper',[(r+.0006,h*.18),(r+.0006,h*.72)],C=band,n=n);L(q,'paper',[(r+.0010,h*.50),(r+.0010,h*.56)],C=_c7(*band)*.55,n=n)
    if sx!=1:
        o=M()
        for k,l in q.p.items():
            for P,F,U,D,N in l:o.add(k,np.asarray(P)*[sx,1,1],F,U,D,N)
        q=o
    m.merge(q,(x,y,z))
def pump7b(m,x,z,r,h,C,mat='plas',y=0,band=None,ry=0,cap=(.95,.95,.95),cm='plas'):   # bottle with a pump on top
    bot7(m,x,z,r,h,C,cap,mat,.45,.016,y,band,cm);q=M();cy(q,cm,.0045,.024,(0,h+.014,0),cap,n=12);b0(q,cm,.020,.010,.034,0,h+.042,.006,cap,r=.004);T(q,cm,[(0,h+.044,.020),(0,h+.044,.040),(0,h+.036,.046)],.0042,k=3,n=9,C=cap);m.merge(q,(x,y,z),ry=ry)
def tube7(m,x,y,z,Ln,w,C,cap=(.95,.95,.95),ry=0,stand=False,band=None):   # a squeeze tube, lying or on its cap
    q=M();u,v,F=grid(28,12);g=u*2*pi;d=np.interp(v,[0,.12,1],[w*.5,w*.48,.0016]);ww=np.interp(v,[0,.12,1],[w*.5,w*.5,w*.56]);q.add('plas',np.stack([ww*np.cos(g),d*np.sin(g),.022+Ln*v],1),F,np.stack([u*.1,v*Ln],1),C);cy(q,'plas',w*.42,.024,(0,0,0),cap,rx=pi/2,n=22);b0(q,'plas',w*1.12,.004,.010,0,0,.022+Ln,_c7(*C)*.9,r=.001)
    if band is not None:u,v,F=grid(28,1);g=u*2*pi;t=.35+.25*v;q.add('plas',np.stack([np.interp(t,[0,.12,1],[w*.5,w*.5,w*.56])*np.cos(g)*1.012,np.interp(t,[0,.12,1],[w*.5,w*.48,.0016])*np.sin(g)*1.03,.022+Ln*t],1),F,np.stack([u*.1,v],1),band)
    if stand:m.merge(q,(x,y,z),ry=ry,rx=-pi/2)
    else:m.merge(q,(x,y+w*.48,z),ry=ry)
def jar7(m,x,z,r,h,C,lid,y=0,mat='ceramic',lm='alu',open_=None):
    L(m,mat,[(0,y),(r*.95,y),(r,y+.003),(r,y+h*.62),(r*.95,y+h*.64),(0,y+h*.64)],c=(x,0,z),C=C,n=30)
    if open_ is None:L(m,lm,[(r*1.02,y+h*.64),(r*1.02,y+h-.002),(r*.98,y+h),(0,y+h)],c=(x,0,z),C=lid,n=30)
    else:L(m,mat,[(r*.95,y+h*.64),(r*.93,y+h*.8),(r*.86,y+h*.8),(r*.86,y+h*.68),(0,y+h*.72)],c=(x,0,z),C=C,n=30);L(m,'gloss',[(r*.86,y+h*.70),(r*.4,y+h*.76),(0,y+h*.72)],c=(x,0,z),C=open_,n=26)
def tray7(m,w,d,C=(1,1,1),mat='ceramic',h=.014):b0(m,mat,w,.006,d,0,.003,0,C,r=.002);[b0(m,mat,w,h,.006,0,h/2,s*(d/2-.003),C,r=.002) for s in(-1,1)];[b0(m,mat,.006,h,d,s*(w/2-.003),h/2,0,C,r=.002) for s in(-1,1)]
def comb7(m,x,y,z,Ln,C,ry=0,mat='gloss',wide=False,h=.036):
    q=M();b0(q,mat,Ln,.0042,.012,0,0,-h/2,C,r=.0018);n=int(Ln/(.0075 if wide else .0036))
    for i in range(n+1):
        X=-Ln/2+.003+i*(Ln-.006)/n;w=(.0032 if wide else (.0011 if X>0 else .0017)) if 0<i<n else .005;b0(q,mat,w,.0036,h-.006,X,0,.003,C,r=.0005,seg=1)
    m.merge(q,(x,y+.0022,z),ry=ry)
def brushr7(m,mat,C,hw=.034,hl=.10,pad=(.85,.30,.32),round_=False):   # hairbrush lying on its back
    if round_:
        cy(m,mat,.011,.115,(0,.030,-.115),C,rx=pi/2,n=16);cy(m,'alu',.014,.10,(0,.030,0),rx=pi/2,n=20)
        for i in range(13):
            for j in range(14):a=j*2*pi/14+(i%2)*.22;z=.006+.0073*i;p=np.array([np.cos(a),np.sin(a)]);T(m,'black',[(p[0]*.014,.030+p[1]*.014,z),(p[0]*.028,.030+p[1]*.028,z)],.0008,k=1,n=4,C=BK7)
        return
    u,v,F=grid(40,10);g=u*2*pi;q=v*pi/2
    for s,Y in((1,1),(-1,.35)):m.add(mat,np.stack([hw*np.cos(q)**.45*np.cos(g),.012+s*.009*Y*np.sin(q),hl/2*np.cos(q)**.45*np.sin(g)],1),F[:,::-1] if s>0 else F,np.stack([u*.1,v*.02],1),C)
    T(m,mat,[(0,.012,-hl/2+.006),(0,.011,-hl/2-.03),(0,.011,-hl/2-.09),(0,.012,-hl/2-.115)],.0085,k=5,n=12,C=C);S(m,mat,.0095,(0,.012,-hl/2-.115),C,n=12);S(m,'plas',.026,(0,.017,0),pad,sy=.30,n=24)
    for i in range(-3,4):
        for j in range(-6,7):
            x,z=i*.0072,j*.0066
            if (x/.026)**2+(z/.046)**2<.95:T(m,'black',[(x,.021,z),(x,.034,z)],.0007,k=1,n=4,C=BK7)
def mult7(*fs):
    def f():
        m=M()
        for g,x,z,ry in fs:m.merge(g(),(x,0,z),ry=ry)
        return stand0(m)
    return f
def as7(g,*a,**k):
    def f():m=M();g(m,*a,**k);return stand0(m)
    return f
# hair
def hbr7():m=M();a=M();brushr7(a,'walnut',(1,1,1));m.merge(a,(-.06,0,.03));b=M();brushr7(b,'gloss',(.20,.42,.42),round_=True);m.merge(b,(.045,0,.01),ry=.12);comb7(m,.115,.0,0,.18,(.30,.18,.10),ry=pi/2);return stand0(m)
def combs7():
    m=M();[comb7(m,*q) for q in((-.045,0,-.05,.18,(.12,.10,.10),.08),)];comb7(m,.03,0,.045,.19,(.62,.30,.12),-.10,'gloss',True,.055)
    q=M();cy(q,'walnut',.010,.075,(0,.010,-.075),rx=pi/2,n=14);b0(q,'walnut',.052,.014,.016,0,.010,.004,r=.005);[T(q,'steel',[(-.021+.0053*i,.010,.008),(-.021+.0053*i,.010,.105)],.0014,k=1,n=6) for i in range(9)];m.merge(q,(.135,0,-.01),ry=.1);return stand0(m)
def sham7():m=M();[bot7(m,x,z,.030,h,C,cap,band=b,sx=1.15) for x,z,h,C,cap,b in((-.080,0,.175,(.95,.62,.42),W_,(1.1,1.05,.95)),(0,.012,.175,(.55,.72,.62),W_,(1.1,1.05,.95)))];pump7b(m,.085,-.004,.034,.150,(.42,.32,.52),band=(1.1,1.05,.95),ry=.4);return stand0(m)
def hdye7():
    m=M();b0(m,'paper',.075,.165,.055,-.055,.0825,-.01,(.96,.94,.92),r=.002);[b0(m,'paper',.075+.0008,.028,.0558,-.055,.030+.034*i,-.01,C,r=.0005) for i,C in enumerate([(.45,.12,.40),(.75,.20,.42),(.95,.45,.35),(.98,.72,.35)])]
    L(m,'plas',[(0,.004),(.040,.004),(.055,.036),(.058,.036),(.043,0),(0,0)],c=(.055,0,.02),C=(.16,.16,.18),n=30);S(m,'gloss',.044,(.055,.020,.02),(.62,.16,.45),sy=.25,n=22);T(m,'plas',[(.030,.018,.03),(.095,.052,.055),(.150,.080,.075)],.005,k=4,n=9,C=(.16,.16,.18));b0(m,'black',.030,.006,.034,.022,.022,.028,BK7,r=.002,ry=-.4);tube7(m,-.03,0,.065,.095,.024,(.88,.86,.90),(.45,.12,.40),ry=.9,band=(.45,.12,.40));return stand0(m)
def pomd7():
    m=M();q=M();cy(q,'alu',.040,.030,(0,0,0),(.75,.60,.35),n=36);cy(q,'gloss',.0365,.004,(0,.027,0),(.62,.40,.16),n=30);m.merge(q);l=M();cy(l,'alu',.0415,.014,(0,0,0),(.75,.60,.35),n=36);cy(l,'paper',.034,.0008,(0,.0138,0),(.14,.18,.24),n=30);m.merge(l,(.062,.036,.004),rz=-1.22);comb7(m,-.005,0,.075,.13,(.12,.10,.10),.15,h=.028);return stand0(m)
def clips7():   # hair clips, bows and claw clips in a dish
    m=M();L(m,'ceramic',[(0,0),(.075,0),(.092,.020),(.094,.020),(.092,.024),(.075,.006),(0,.006)],n=40);r7=np.random.RandomState(8);CC=[(.85,.30,.32),(.95,.75,.30),(.35,.60,.62),(.90,.62,.70),(.30,.36,.60),(1.05,1.0,.92)]
    for i in range(9):
        a=i*.698;x,z=.050*np.cos(a),.050*np.sin(a);q=M();C=CC[i%6]
        if i%3==0:T(q,'satnn',[(0,.006,0),(.018,.013,.004),(.022,.004,.002),(0,.006,0),(-.018,.013,.004),(-.022,.004,.002),(0,.006,0)],.0042,k=4,n=7,C=C)
        elif i%3==1:b0(q,'gloss',.050,.004,.009,0,.004,0,C,r=.002);[S(q,'gloss',.0032,(-.018+.012*j,.007,0),(1.1,1.06,.98),n=8) for j in range(4)]
        else:[T(q,'gloss',[(-.016+.0106*j,.004,s*.004),(-.016+.0106*j,.020,s*.013),(-.016+.0106*j,.006,s*.020)],.0021,k=3,n=6,C=C) for j in range(4) for s in(-1,1)];T(q,'gloss',[(-.019,.005,0),(.019,.005,0)],.004,C=C)
        m.merge(q,(x,.006,z),ry=a+r7.rand())
    for i in range(5):ring(m,'cotton',.021,.0032,(.012*np.cos(i*1.3),.010+.005*i,.012*np.sin(i*1.3)),CC[(i*2)%6],n=24,q=7)
    return m
def curl7():   # curling iron on its rest and a straightener
    m=M();T(m,'plas',[(0,.022,-.13),(0,.024,-.02),(0,.026,.0)],.014,n=16,C=(.16,.16,.18));T(m,'steel',[(0,.026,.0),(0,.030,.15)],.0105,n=18,C=(1,.86,.72));S(m,'plas',.011,(0,.030,.152),(.16,.16,.18),n=14);T(m,'steel',[(0,.039,.004),(0,.0425,.135)],.0035,C=SV7);T(m,'plas',[(0,.040,-.005),(0,.052,-.03)],.004,C=(.16,.16,.18));T(m,'steel',[(-.022,.002,.10),(-.010,.018,.10),(.010,.018,.10),(.022,.002,.10)],.0016,k=4)
    T(m,'plas',[(0,.022,-.13),(.01,.012,-.17),(.07,.004,-.19),(.13,.004,-.13)],.003,k=8,n=7,C=(.16,.16,.18));q=M()
    for s,a in((1,.09),(-1,-.0)):o=M();b0(o,'plas',.028,.013,.25,0,0,.125,(.85,.62,.66),r=.005);b0(o,'enamel',.024,.004,.085,0,-s*.0075,.200,(.30,.28,.28),r=.001);q.merge(o,(0,.012+(.0165 if s>0 else 0),-.125),rx=-a)
    m.merge(q,(.085,0,.02),ry=-.12);return stand0(m)
def rollr7():   # rollers in a case
    m=M();b0(m,'plas',.26,.050,.18,0,.025,0,(.82,.86,.88),r=.012);CC=[(.92,.62,.68),(.62,.76,.86),(.95,.82,.55)]
    for i in range(5):
        for j in range(3):x,z=-.10+.05*i,-.055+.055*j;r=(.014,.018,.021)[j];cy(m,'plas',r,.052,(x,.030,z),CC[j],n=18);[S(m,'plas',.0016,(x+r*np.cos(a),.044+.012*k,z+r*np.sin(a)),_c7(*CC[j])*.85,n=5) for a in np.arange(8)*pi/4 for k in range(3)]
    q=M();b0(q,'clear',.26,.05,.18,0,.025,.09,(.9,.95,1.),r=.012);m.merge(q,(0,.052,-.09),rx=-1.75);return m
def bonn7():m=M();S(m,'satnn',.105,(0,.055,0),(1,1,1),sy=.62,n=44);u,v,F=grid(60,3);g=u*2*pi;m.add('satnn',np.stack([(.098+.018*v+.004*np.sin(g*22))*np.sin(g),.018-.014*v+.004*np.cos(g*22)*v,(.098+.018*v+.004*np.sin(g*22))*np.cos(g)],1),F,np.stack([u,v*.02],1),(.88,.88,.88));u2=M();return stand0(m)
def headb7():m=M();[T(m,mt,[(.070*np.sin(a),.10*np.cos(a)+.03,z) for a in np.linspace(-2.1,2.1,25)],r,k=1,n=9,C=C) for mt,z,r,C in(('velvet',-.05,.010,(.55,.12,.22)),('dflor',.0,.012,(1,1,1)),('satnn',.05,.0085,(.20,.36,.50)))];q=M();[T(q,'dflor',[(0,.118,0),(s*.03,.150,0),(s*.034,.122,0),(0,.118,0)],.006,k=4,n=8) for s in(-1,1)];m.merge(q,(0,.012,0));return stand0(m)
# beard and shaving
def shavs7():   # stand with a brush, a safety razor and a bowl of soap
    m=M();cy(m,'steel',.048,.008,(0,0,0),n=36);cy(m,'steel',.005,.135,(0,.008,0),n=12);T(m,'steel',[(-.036,.128,.016),(-.036,.132,0),(0,.140,0),(.036,.132,0),(.036,.128,.016)],.0035,k=5);S(m,'steel',.008,(0,.146,0),n=12);L(m,'walnut',[(.006,.082),(.013,.090),(.012,.105),(.015,.120),(.008,.132),(0,.134)],c=(-.036,0,.018),C=(1,1,1),n=20,sm=3);L(m,'teddy',[(0,.030),(.024,.036),(.020,.060),(.012,.084)],c=(-.036,0,.018),C=(1.0,.92,.78),n=24,sm=3)
    T(m,'steel',[(.036,.030,.020),(.036,.115,.020)],.0052,n=12);[ring(m,'steel',.0054,.0008,(.036,.035+.008*i,.020),n=14,q=5) for i in range(6)];b0(m,'steel',.044,.006,.022,.036,.120,.020,r=.0028);b0(m,'steel',.042,.0012,.026,.036,.1165,.020,(1.2,1.2,1.2),r=.0003)
    L(m,'ceramic',[(0,0),(.036,0),(.046,.020),(.048,.044),(.045,.044),(.042,.020),(0,.012)],c=(.115,0,.01),C=(.22,.30,.42),n=34);S(m,'teddy',.040,(.115,.040,.01),(1.25,1.24,1.22),sy=.40,n=24);return m
def beard7():   # beard oil, balm, a small brush and comb
    m=M();bot7(m,-.07,-.01,.018,.060,(.30,.16,.07),BK7,'clear',.50,.030,band=(.92,.86,.74),cm='gloss');jar7(m,-.015,.0,.028,.026,(.75,.75,.76),(.70,.55,.32),mat='alu',lm='alu');b0(m,'walnut',.050,.020,.095,.055,.026,.0,r=.009);b0(m,'velvet',.040,.016,.084,.055,.008,.0,(.12,.09,.07),r=.003);comb7(m,-.03,0,.055,.095,(.55,.32,.15),.1,'walnut',h=.030);q=M();[T(q,'steel',[(s*.012,0,-.05),(s*.0035,.001,0),(-s*.002,.001,.055)],.0028,k=4,n=7) for s in(-1,1)];[ring(q,'steel',.011,.0022,(s*.014,.001,-.062),n=18,q=6) for s in(-1,1)];m.merge(q,(.115,.003,.01),ry=.25);return stand0(m)
def eraz7():   # electric razor on its charger
    m=M();b0(m,'plas',.075,.024,.075,0,.012,0,(.18,.19,.21),r=.010);q=M();u,v,F=grid(30,12);g=u*2*pi;w=np.interp(v,[0,.2,.6,1],[.022,.026,.025,.029]);q.add('plas',np.stack([w*sg(np.cos(g),.8),.125*v,.7*w*sg(np.sin(g),.8)],1),F[:,::-1],np.stack([u*.1,v*.1],1),(.16,.20,.28));b0(q,'steel',.058,.020,.036,0,.132,.002,r=.009);[cy(q,'steel',.0115,.005,(x,.139,z),(.75,.75,.78),n=20) for x,z in((-.0145,.006),(.0145,.006),(0,-.007))];b0(q,'steel',.030,.060,.004,0,.070,.0185,(.6,.62,.66),r=.002);cy(q,'led',.004,.002,(0,.045,.0205),(.3,1,.5),rx=pi/2,n=10);m.merge(q,(0,.018,0),rx=-.12);return stand0(m)
def clipr7():   # hair and beard clippers with guards
    m=M();q=M();u,v,F=grid(30,12);g=u*2*pi;w=np.interp(v,[0,.15,.6,1],[.016,.021,.020,.023]);q.add('gloss',np.stack([w*sg(np.cos(g),.8),.020+.72*w*sg(np.sin(g),.8),-.085+.15*v],1),F,np.stack([u*.1,v*.1],1),(.15,.15,.17));b0(q,'steel',.044,.006,.030,0,.028,.074,r=.001);[b0(q,'steel',.0016,.003,.010,-.020+.0033*i,.030,.092,r=.0002,seg=1) for i in range(13)];b0(q,'brass',.012,.008,.030,0,.037,.0,GO7,r=.003);m.merge(q,(-.05,0,0),ry=.2)
    for i in range(4):x=.035+.038*(i%2);z=-.045+.075*(i//2);b0(m,'plas',.034,.016+.004*i,.020,x,.010+.002*i,z,(.16,.17,.2),r=.003);[b0(m,'plas',.0016,.010,.024+.004*i,x-.014+.0056*j,.006,z+.022,(.16,.17,.2),r=.0004,seg=1) for j in range(6)]
    return stand0(m)
def after7():m=M();bot7(m,-.03,0,.026,.115,(.35,.62,.72),SV7,'clear',.42,.026,cm='steel',band=(1.1,1.1,1.08),sx=1.2);tube7(m,.05,0,0,.115,.040,(.20,.26,.34),(.85,.87,.9),stand=True,band=(.85,.87,.9));return stand0(m)
def foam7():m=M();L(m,'alu',[(.024,0),(.026,.003),(.026,.150),(.022,.158),(0,.160)],C=(.90,.30,.26),n=30);L(m,'paper',[(.0264,.04),(.0264,.09)],C=W_,n=30);L(m,'plas',[(.022,.158),(.022,.180),(.018,.186),(0,.187)],C=W_,n=26);q=M()
def razs7():   # cup of razors with coloured handles
    m=M();L(m,'ceramic',[(0,0),(.034,0),(.037,.004),(.038,.095),(.035,.095),(.034,.008),(0,.008)],n=32)
    for i,(a,C) in enumerate([(.2,(.30,.62,.65)),(1.5,(.85,.35,.45)),(2.9,(.95,.70,.25)),(4.4,(.35,.38,.60))]):q=M();T(q,'plas',[(0,0,0),(.002,.06,.002),(0,.115,.008)],.0048,k=5,n=10,C=C);b0(q,'plas',.040,.008,.014,0,.120,.014,C,r=.003);b0(q,'steel',.036,.002,.009,0,.1165,.021,r=.0004);m.merge(q,(.012*np.cos(a),.012,.012*np.sin(a)),ry=a,rx=.10)
    return m
# face
def facs7():   # cleanser, toner, serum with a dropper, cream
    m=M();tray7(m,.27,.12,(1.05,1.03,.98));pump7b(m,-.098,0,.026,.120,(1.08,1.06,1.0),band=(.72,.80,.72),y=.006,ry=.3);bot7(m,-.030,.004,.023,.105,(.62,.76,.82),W_,'clear',.6,.022,.006,band=(1.1,1.08,1.02));bot7(m,.032,-.002,.0165,.062,(.32,.17,.08),BK7,'clear',.55,.014,.006,cm='gloss',band=(1.1,1.05,.95));S(m,'black',.010,(.032,.006+.062+.024,-.002),BK7,sy=1.5,n=14);jar7(m,.090,.004,.030,.040,(1.1,1.08,1.04),(.85,.72,.52),y=.006);return stand0(m)
def sunsc7():m=M();tube7(m,-.045,0,0,.125,.052,(.98,.72,.25),W_,stand=True,band=W_);bot7(m,.025,.005,.026,.120,(.30,.62,.74),(.98,.72,.25),band=W_,cr=.8,sx=1.2);cy(m,'plas',.012,.062,(.082,0,.02),(.98,.72,.25),n=18);cy(m,'plas',.0125,.018,(.082,.044,.02),W_,n=18);return stand0(m)
def masks7():   # sheet masks, clay in a bowl with a brush, two slices of cucumber
    m=M();[(lambda q:(b0(q,'gloss',.115,.003,.150,0,.0015,0,C,r=.001),b0(q,'paper',.070,.0008,.050,0,.0034,.01,W_,r=.0003),m.merge(q,(-.07+.006*i,.0035*i,.004*i),ry=.10*(i-1))))(M()) for i,C in enumerate([(.62,.78,.68),(.92,.70,.74),(.66,.74,.90)])];L(m,'ceramic',[(0,0),(.026,0),(.046,.028),(.044,.028),(.024,.004),(0,.004)],c=(.055,0,-.03),n=32);S(m,'matte',.038,(.055,.016,-.03),(.42,.52,.44),sy=.25,n=22);T(m,'walnut',[(.062,.020,-.025),(.105,.050,.005),(.140,.072,.03)],.0045,k=4,n=9);b0(m,'velvet',.016,.006,.024,.058,.020,-.028,(.95,.9,.8),r=.002,ry=.9)
    for x,z in((.030,.050),(.075,.055)):cy(m,'matte',.021,.004,(x,0,z),(.16,.38,.12),n=24);cy(m,'matte',.0195,.0046,(x,0,z),(.80,.98,.62),n=24);[S(m,'matte',.0024,(x+.009*np.cos(a),.0048,z+.009*np.sin(a)),(.95,1.0,.80),sy=.3,n=6) for a in np.arange(7)*.9]
    return stand0(m)
def jader7():m=M();T(m,'brass',[(0,.018,-.045),(0,.018,.035)],.0045,C=GO7,n=10);[(T(m,'brass',[(-w,.018,z+s*.018),(-w,.018,z),(0,.018,z),(w,.018,z),(w,.018,z+s*.018)],.0016,k=1,C=GO7),cy(m,'gloss',r,w*1.8,(-w*.9,.018,z+s*.018),(.42,.72,.55),rz=-pi/2,n=22)) for z,s,w,r in((.038,1,.024,.0125),(-.048,-1,.013,.008))];b0(m,'gloss',.055,.007,.075,.065,.006,0,(.42,.72,.55),r=.0033);return stand0(m)
def cotp7():   # cotton pads and swabs in jars
    m=M();L(m,'clear',[(.036,0),(.038,.002),(.038,.085),(.036,.085),(.035,.004)],c=(-.045,0,0),C=(.92,.97,1),n=30);[cy(m,'cotton',.030,.0062,(-.045+.001*np.sin(i*2),.004+.0072*i,.001*np.cos(i*3)),(1.12,1.12,1.1),n=24) for i in range(10)];L(m,'clear',[(.030,0),(.032,.002),(.032,.070),(.030,.070),(.029,.004)],c=(.040,0,0),C=(.92,.97,1),n=30);r7=np.random.RandomState(2)
    for i in range(22):a=r7.rand()*6.28;r=.020*r7.rand()**.5;x,z=.040+r*np.cos(a),r*np.sin(a);T(m,'paper',[(x,.006,z),(x+.004*np.cos(a),.076,z+.004*np.sin(a))],.0011,k=1,n=5,C=W_);S(m,'cotton',.0028,(x+.004*np.cos(a),.077,z+.004*np.sin(a)),(1.12,1.12,1.1),sy=1.7,n=7)
    [L(m,'alu',[(0,h),(r,h),(r+.002,h+.002),(r+.002,h+.012),(r-.004,h+.016),(0,h+.017)],c=(x,0,0),C=(.80,.66,.45),n=30) for x,h,r in((-.045,.085,.037),)];L(m,'alu',[(0,0),(.031,0),(.034,.002),(.034,.012),(.028,.016),(0,.017)],c=(.105,0,.02),C=(.80,.66,.45),n=30);return m
def tweez7():   # tweezers, small scissors, file and clippers in a roll
    m=M();b0(m,'leather',.17,.004,.105,0,.002,0,(.30,.20,.16),r=.0015);b0(m,'velvet',.160,.002,.096,0,.0045,0,(.55,.14,.20),r=.0008);b0(m,'leather',.162,.002,.016,0,.0085,.012,(.36,.24,.19),r=.0008)
    q=lambda x:x;[T(m,'steel',[(-.062+s*.0045,.008,-.030),(-.062+s*.005,.009,.010),(-.062+s*.0008,.008,.040)],.0016,k=4,n=6) for s in(-1,1)];b0(m,'steel',.010,.003,.008,-.062,.008,-.032,r=.001);[T(m,'steel',[(-.030+s*.008,.008,.034),(-.030+s*.002,.009,.004),(-.030-s*.001,.009,-.036)],.0014,k=4,n=6) for s in(-1,1)];[ring(m,'steel',.0075,.0014,(-.030+s*.009,.008,.041),n=16,q=5) for s in(-1,1)];b0(m,'steel',.007,.002,.078,.002,.008,0,(.8,.8,.82),r=.0006);b0(m,'steel',.013,.007,.050,.032,.009,.002,r=.002);b0(m,'steel',.009,.002,.044,.032,.0155,.0,r=.0006,rx=.10);T(m,'walnut',[(.060,.008,-.038),(.060,.008,.038)],.0026,n=8);return stand0(m)
# makeup
def lips7(CC=((.62,.06,.10),(.85,.22,.26),(.80,.38,.38),(.55,.16,.32),(.92,.42,.30),(.35,.08,.16))):
    def f():
        m=M();b0(m,'clear',.135,.030,.050,0,.015,0,(.95,.97,1),r=.004)
        for i,C in enumerate(CC):x=-.0525+.021*i;b0(m,'gloss',.0165,.042,.0165,x,.024,0,BK7 if i%2 else (.80,.62,.34),r=.0015);cy(m,'brass',.0066,.012,(x,.045,0),GO7,n=16);u,v,F=grid(16,6);g=u*2*pi;r=.0056*np.where(v>.98,.55,1);m.add('satnn' if 0 else 'matte',np.stack([x+r*np.sin(g),.055+.017*v+.0045*np.cos(g)*(v>.7),r*np.cos(g)],1),F,np.stack([u,v],1),C);m.add('matte',np.stack([x+.0056*np.sin(np.append(np.linspace(0,2*pi,13)[:-1],0))*np.append(np.ones(12),0),np.append(.0718+.0045*np.cos(np.linspace(0,2*pi,13)[:-1]),.0725),.0056*np.cos(np.append(np.linspace(0,2*pi,13)[:-1],0))*np.append(np.ones(12),0)],1),np.array([[12,j,(j+1)%12] for j in range(12)]),np.zeros((13,2)),C)
        return stand0(m)
    return f
def palet7(CC,nx=6,nz=3):
    def f():
        m=M();w,d=.026*nx+.014,.026*nz+.014;b0(m,'gloss',w,.010,d,0,.005,0,(.14,.13,.15),r=.003)
        for i in range(nx*nz):x=-.013*(nx-1)+.026*(i%nx);z=-.013*(nz-1)+.026*(i//nx);cy(m,'alu',.0118,.0012,(x,.0098,z),n=20);cy(m,'matte' if i%3 else 'sequn',.0106,.0016,(x,.0098,z),_c7(*CC[i%len(CC)])**1.7*.92,n=20)
        q=M();b0(q,'gloss',w,.008,d,0,.004,d/2,(.14,.13,.15),r=.003);b0(q,'mirror',w-.014,.0008,d-.014,0,-.0004,d/2,r=.0002);m.merge(q,(0,.012,-d/2),rx=-1.95);return m
    return f
def mbrsh7():   # makeup brushes in a cup
    m=M();L(m,'ceramic',[(0,0),(.034,0),(.038,.005),(.040,.090),(.037,.090),(.034,.008),(0,.008)],C=(.90,.70,.68),n=34);r7=np.random.RandomState(5)
    for i in range(10):
        a=i*.63;t=.16+.12*r7.rand();q=M();h=.14+.03*r7.rand();T(q,'gloss',[(0,0,0),(0,h*.6,0),(0,h,0)],.0032,n=9,C=[(.14,.13,.15),(.80,.62,.34),(1.05,1.0,.95)][i%3]);cy(q,'brass',.0040+.001*(i%3),.016,(0,h-.002,0),GO7,n=12);w=(.013,.008,.0045,.010)[i%4];l=(.030,.024,.016,.034)[i%4];L(q,'velvet',[(.0045,h+.013),(w,h+.013+l*.6),(w*.75,h+.013+l*.9),(0,h+.013+l)],C=[(.95,.82,.70),(.28,.18,.14),(.9,.62,.66)][(i//2)%3],n=16,sm=3);m.merge(q,(.014*np.cos(a),.010,.014*np.sin(a)),rx=t*np.sin(a),rz=-t*np.cos(a))
    return m
def masc7():
    m=M();cy(m,'gloss',.0085,.115,(-.05,0,-.02),(.12,.12,.13),n=20);cy(m,'brass',.0087,.006,(-.05,.066,-.02),GO7,n=20);cy(m,'gloss',.0075,.100,(-.02,0,-.02),(.75,.55,.30),n=20);T(m,'gloss',[(.02,.008,.05),(.02,.008,-.005)],.0080,n=14,C=(.12,.12,.13));T(m,'steel',[(.02,.008,-.005),(.02,.008,-.035)],.0011,n=6);L_=np.linspace(0,1,12);[T(m,'black',[(.02-.0042,.008,-.035-.0022*i),(.02+.0042,.008,-.035-.0022*i)],.0007,k=1,n=4,C=BK7) for i in range(12)];[T(m,'black',[(.02,.0038,-.035-.0022*i),(.02,.0122,-.035-.0022*i)],.0007,k=1,n=4,C=BK7) for i in range(12)]
    for i,C in enumerate([(.12,.12,.13),(.35,.20,.14),(.16,.24,.48)]):T(m,'matte',[(.050+.014*i,.0038,.055),(.050+.014*i,.0038,-.050)],.0036,n=9,C=C);L(m,'matte',[(0,0),(.0036,0),(.0006,.012)],c=(0,0,0),C=C,n=8) if 0 else S(m,'matte',.0028,(.050+.014*i,.0038,-.053),_c7(*C)*.8,n=8)
    return stand0(m)
def found7():   # foundation in several tones, powder with a puff
    m=M()
    for i,C in enumerate([(1.0,.82,.68),(.88,.66,.48),(.68,.46,.30),(.46,.29,.19),(.28,.17,.12)]):x=-.085+.034*i;b0(m,'clear',.026,.062,.022,x,.031,-.03,(1,1,1),r=.004);b0(m,'gloss',.021,.054,.017,x,.030,-.03,C,r=.003);cy(m,'gloss',.0085,.030,(x,.062,-.03),BK7,n=18)
    q=M();cy(q,'gloss',.034,.010,(0,0,0),(.90,.72,.66),n=34);cy(q,'matte',.028,.003,(0,.0085,0),(.95,.76,.62),n=28);l=M();cy(l,'gloss',.034,.007,(0,0,.034),(.90,.72,.66),n=34);cy(l,'mirror',.028,.0008,(0,-.0006,.034),n=28);q.merge(l,(0,.012,-.034),rx=-1.9);m.merge(q,(-.045,0,.035));S(m,'velvet',.026,(.045,.009,.035),(1.0,.78,.78),sy=.36,n=22);T(m,'satnn',[(.030,.016,.035),(.045,.022,.035),(.060,.016,.035)],.004,k=4,n=7,C=(.85,.5,.55));return stand0(m)
def vanm7():   # tabletop organizer with drawers and a little of everything
    m=M();b0(m,'clear',.26,.002,.16,0,.001,0,(.95,.97,1),r=.0005);[b0(m,'clear',.26,.034,.155,0,.020+.037*i,0,(.95,.97,1),r=.003) for i in range(2)];[S(m,'gloss',.0055,(0,.020+.037*i,.082),(1,1,1),n=10) for i in range(2)];CC=[(.62,.06,.10),(.85,.22,.26),(.80,.38,.38),(.95,.70,.55),(.35,.20,.40),(.92,.75,.30)]
    for i in range(6):b0(m,'gloss',.034,.010,.034,-.10+.040*i,.012,.035-.05*(i%2),CC[i],r=.003);cy(m,'gloss',.007,.07,(-.10+.040*i,.050,-.045),CC[(i*2)%6],rx=pi/2,n=12)
    for i in range(3):[b0(m,'clear',.0016,.040,.10,-.125+.0833*i+.0833*j,.095,-.02,(.95,.97,1),r=.0003) for j in(0,1)]
    b0(m,'clear',.25,.040,.0016,0,.095,.030,(.95,.97,1),r=.0003)
    for i in range(8):x=-.112+.018*i;b0(m,'gloss',.013,.052,.013,x,.102,.012-.03*(i%2),[(.14,.13,.15),(.80,.62,.34),(1.05,1,.95)][i%3],r=.0015)
    for i in range(6):a=i*1.05;T(m,'gloss',[(.085+.010*np.cos(a),.077,-.02+.010*np.sin(a)),(.085+.022*np.cos(a),.185,-.02+.022*np.sin(a))],.0026,n=8,C=(.80,.62,.34));S(m,'velvet',.0085,(.085+.0235*np.cos(a),.198,-.02+.0235*np.sin(a)),(.95,.82,.70),sy=1.6,n=12)
    return stand0(m)
# nails
NC7=[(.75,.06,.10),(.95,.42,.40),(.98,.72,.70),(.55,.12,.32),(.95,.55,.20),(.98,.85,.35),(.45,.70,.55),(.20,.45,.55),(.35,.55,.85),(.16,.18,.42),(.55,.42,.72),(.90,.88,.86),(.10,.10,.11),(.78,.62,.40),(.62,.68,.72)]
def npol7(m,x,y,z,C,sp='gloss'):L(m,sp,[(0,0),(.0105,0),(.0118,.002),(.0118,.020),(.0055,.027),(0,.027)],c=(x,y,z),C=C,n=16);L(m,'gloss',[(.0058,.027),(.0052,.052),(.0045,.054),(0,.054)],c=(x,y,z),C=(.10,.10,.11),n=12)
def nrack7():   # wall rack of nail polish
    m=M();b0(m,'clear',.36,.40,.004,0,.20,.002,(.95,.97,1),r=.0008);[b0(m,'clear',.36,.004,.034,0,.02+.075*i,.021,(.95,.97,1),r=.0008) for i in range(5)];[b0(m,'clear',.36,.014,.003,0,.029+.075*i,.037,(.95,.97,1),r=.0006) for i in range(5)];[npol7(m,-.1575+.0265*j,.022+.075*i,.020,NC7[(i*5+j)%15] if (i+j)%7 else (.80,.80,.85),'gloss' if (i+j)%7 else 'sequn') for i in range(5) for j in range(12+0) if j<13];return m
def mani7():   # polish, file, cotton, bowl of water and toe separators
    m=M();b0(m,'terry',.30,.010,.20,0,.005,0,(1.0,.95,.92),r=.004);[npol7(m,-.115+.030*i,.010,-.06,NC7[i*3]) for i in range(3)];L(m,'ceramic',[(0,0),(.036,0),(.055,.030),(.053,.031),(.033,.004),(0,.004)],c=(.075,.010,-.03),n=34);cy(m,'water',.048,.001,(.075,.034,-.03),n=30);[S(m,'matte',.007,(.075+.02*np.cos(a),.036,-.03+.02*np.sin(a)),(.95,.45,.55),sy=.3,n=8) for a in(0,2,4.2)]
    b0(m,'gloss',.018,.003,.15,-.10,.0115,.03,(.95,.45,.55),r=.001,ry=1.2);q=M();b0(q,'plas',.095,.018,.012,0,.009,0,(.55,.80,.78),r=.004);[b0(q,'plas',.010,.018,.030,-.036+.024*i,.009,.018,(.55,.80,.78),r=.004) for i in range(4)];m.merge(q,(.07,.010,.055),ry=.15);[S(m,'cotton',.011,(-.02+.014*i,.018,-.06+.006*(i%2)),(1.12,1.12,1.1),n=10) for i in range(3)];return m
def nlamp7():   # nail lamp
    m=M();u,v,F=grid(30,16);g=u*pi;W=.10;z=(v-.5)*.20;H=.085;_two(m,'gloss',np.stack([W*np.cos(g),H*np.sin(g)**.7,z],1),F,np.stack([u*.3,z],1),W_,off=.006);b0(m,'gloss',.21,.012,.21,0,.006,0,W_,r=.005);b0(m,'mirror',.17,.001,.18,0,.0128,0,r=.0003);[b0(m,'led',.012,.003,.012,.065*np.cos(a),.070*np.sin(a)**.7,zz,(.55,.45,1.2),r=.001) for a in(.6,1.2,1.94,2.54) for zz in(-.05,0,.05)];b0(m,'gloss',.05,.003,.026,0,.091,.05,(.12,.12,.14),r=.001);b0(m,'gloss',.19,.078,.006,0,.043,-.099,W_,r=.002);return m
# teeth
def ebr7():   # electric toothbrushes on a charger
    m=M();b0(m,'plas',.12,.018,.065,0,.009,0,W_,r=.008)
    for x,C in((-.028,(.30,.55,.72)),(.030,(.92,.62,.66))):L(m,'plas',[(.0135,.018),(.0145,.022),(.0135,.10),(.0115,.150),(.006,.156)],c=(x,0,0),C=W_,n=22,sm=3);L(m,'plas',[(.0147,.060),(.0143,.064)],c=(x,0,0),C=C,n=22);cy(m,'plas',.0045,.004,(x,.095,.0130),C,rx=pi/2,n=14);L(m,'plas',[(.0055,.156),(.0040,.180),(.0036,.212)],c=(x,0,0),C=W_,n=14);cy(m,'plas',.0075,.007,(x,.216,-.002),W_,rx=pi/2,n=16);cy(m,'velvet',.0065,.009,(x,.216,.005),C,rx=pi/2,n=16)
    return m
def paste7():
    m=M();tube7(m,-.03,0,-.07,.135,.040,(1.08,1.08,1.08),(.25,.62,.72),band=(.25,.62,.72),ry=.15);b0(m,'plas',.050,.052,.018,.055,.026,-.03,(.45,.78,.72),r=.006);b0(m,'plas',.030,.004,.019,.055,.052,-.03,W_,r=.0015);T(m,'cotton',[(.055,.054,-.024),(.060,.057,-.010),(.075,.020,.005),(.10,.002,.02)],.0005,k=6,n=4,C=W_)
    for i,C in enumerate([(.30,.55,.72),(.90,.45,.42)]):q=M();T(q,'plas',[(0,.005,-.095),(0,.006,-.03),(0,.005,.035),(0,.006,.075)],.0042,k=6,n=9,C=C);b0(q,'plas',.011,.005,.030,0,.006,.085,C,r=.002);b0(q,'velvet',.009,.010,.026,0,.013,.085,W_ if i else (.75,.88,.98),r=.001);m.merge(q,(.02+.028*i,0,.045),ry=1.2+.12*i)
    return stand0(m)
def mouth7():m=M();bot7(m,-.03,0,.036,.165,(.25,.72,.62),W_,'clear',.55,.034,band=W_,sx=1.15);L(m,'clear',[(0,0),(.020,0),(.026,.050),(.024,.050),(.0185,.003),(0,.003)],c=(.055,0,.02),C=(.95,1,1),n=26);cy(m,'water',.0215,.001,(.055,.028,.02),(.35,.9,.75),n=24);return stand0(m)
# soap and bath
def soaps7():
    m=M();[(b0(m,'oak',.018,.008,.10,-.10+.026*i+.0,.012,0,r=.003)) for i in range(9)];[b0(m,'oak',.24,.008,.012,.004,.004,s*.035,r=.002) for s in(-1,1)]
    for i,(C,D) in enumerate([((.95,.88,.70),(.72,.55,.30)),((.70,.80,.66),(.35,.50,.32)),((.82,.70,.86),(.55,.40,.62))]):x=-.075+.078*i;b0(m,'wax' if 0 else 'matte',.062,.030,.050,x,.032,0,C,r=.006);r7=np.random.RandomState(i);[S(m,'matte',.0022,(x+.05*(r7.rand()-.5),.0472,.04*(r7.rand()-.5)),D,sy=.4,n=6) for _ in range(14)];T(m,'jute',[(x-.031,.032,.026),(x,.032,.0262),(x+.031,.032,.026)],.0014,C=(.8,.65,.42)) if i==1 else 0
    return m
def bombs7():   # bath bombs in a bowl
    m=M();L(m,'ceramic',[(0,0),(.055,0),(.11,.055),(.107,.057),(.052,.006),(0,.006)],n=44);CC=[(.95,.62,.72),(.62,.80,.92),(.98,.86,.50),(.72,.62,.88),(.66,.88,.72),(.98,.72,.52),(.92,.90,.88)]
    for i in range(7):a=i*1.047;p=(0,.080,0) if i==6 else (.056*np.cos(a),.044,.056*np.sin(a));S(m,'matte',.033,p,CC[i],n=24);ring(m,'matte',.0332,.0012,p,_c7(*CC[i])*.92,n=30,q=5)
    return m
def salts7():m=M();L(m,'clear',[(.044,0),(.048,.004),(.048,.105),(.040,.120),(.040,.128)],C=(.93,.98,1),n=36);L(m,'grain' if 0 else 'matte',[(0,.004),(.045,.004),(.045,.088),(.03,.094),(0,.097)],C=(.96,.76,.80),n=30);cy(m,'cork' if 0 else 'oak',.037,.026,(0,.124,0),(.95,.80,.60),n=28);r7=np.random.RandomState(3);[S(m,'gloss',.0035,(.043*np.cos(a),.010+.078*r7.rand(),.043*np.sin(a)),(1.1,.86,.90),n=5) for a in r7.rand(60)*6.28];T(m,'jute',[(.0425*np.cos(a),.119,.0425*np.sin(a)) for a in np.linspace(0,2*pi,25)],.0022,k=1,C=(.8,.65,.42));q=M();L(q,'oak',[(0,.002),(.018,.004),(.024,.014),(.022,.014),(.016,.006),(0,.005)],n=24);T(q,'oak',[(0,.012,-.022),(0,.014,-.08)],.0042,n=10);S(q,'matte',.018,(0,.010,0),(.96,.76,.80),sy=.35,n=16);m.merge(q,(.100,0,.04),ry=.5);return m
def loof7():   # shower puff, sponge and a long brush
    m=M();r7=np.random.RandomState(6)
    for i in range(26):n=r7.normal(size=3);n/=np.linalg.norm(n);t=np.cross(n,r7.normal(size=3));t/=np.linalg.norm(t);b=np.cross(n,t);a=np.linspace(0,2*pi,22);P=(n*.026+np.outer(np.cos(a),t)*.030+np.outer(np.sin(a),b)*.030+np.outer(np.sin(a*5+i),n)*.007);P[:,1]+=.056;T(m,'teddy' if 0 else 'cotton',P,.0042,k=1,n=5,C=(1,1,1))
    T(m,'cord',[(0,.10,0),(.02,.125,0),(0,.150,0),(-.02,.125,0),(0,.10,0)],.0022,k=6,n=6,C=W_);b0(m,'teddy',.11,.035,.075,.135,.0175,.02,(1.0,.82,.50),r=.014);q=M();T(q,'oak',[(0,.018,-.17),(0,.020,-.05),(0,.024,.06)],.009,k=5,n=12);b0(q,'oak',.055,.018,.10,0,.026,.10,r=.008);b0(q,'velvet',.046,.018,.090,0,.009,.10,(.95,.86,.68),r=.002);m.merge(q,(.07,0,.13),ry=1.45);return stand0(m)
def wash7():m=M();[pump7b(m,x,0,.034,.165,C,band=W_,ry=r,cap=c) for x,C,r,c in((-.045,(.86,.56,.38),.25,(.16,.16,.17)),(.045,(.36,.48,.42),-.2,(.16,.16,.17)))];return stand0(m)
def bubb7():
    m=M();bot7(m,0,0,.045,.20,(.95,.66,.78),(1.05,.95,.5),'clear',.45,.035,band=W_);r7=np.random.RandomState(9);[S(m,'clear',.004+.010*r7.rand(),(.09*(r7.rand()-.5)+.075,.012+.05*r7.rand(),.08*(r7.rand()-.5)),(.95,.97,1),n=12) for _ in range(14)];ring(m,'plas',.018,.0026,(.075,.004,.06),(.98,.80,.35),n=26,q=7);T(m,'plas',[(.075,.004,.078),(.075,.004,.135)],.0032,C=(.98,.80,.35));return stand0(m)
# scent
def pftray7():   # scent bottles on a mirror tray
    m=M();b0(m,'brass',.27,.010,.17,0,.005,0,GO7,r=.003);b0(m,'mirror',.255,.001,.155,0,.0103,0,r=.0003);y=.0108
    q=M();b0(q,'clear',.050,.065,.024,0,.0325,0,(1.0,.93,.80),r=.005);b0(q,'gloss',.040,.045,.016,0,.026,0,(.95,.70,.35),r=.003);cy(q,'brass',.0085,.022,(0,.065,0),GO7,n=18);m.merge(q,(-.09,y,-.03),ry=.2)
    q=M();S(q,'clear',.032,(0,.030,0),(1.0,.88,.92),n=28);S(q,'gloss',.026,(0,.027,0),(.95,.62,.70),n=24);cy(q,'brass',.008,.012,(0,.060,0),GO7,n=16);S(q,'gloss',.012,(0,.082,0),(1.1,1.0,1.02),n=18);m.merge(q,(-.015,y,-.035))
    q=M();b0(q,'gloss',.040,.085,.022,0,.0425,0,(.10,.14,.24),r=.003);b0(q,'steel',.022,.022,.018,0,.097,0,SV7,r=.002);m.merge(q,(.055,y,-.035),ry=-.15)
    q=M();L(q,'clear',[(.018,0),(.022,.004),(.022,.040),(.010,.055)],C=(.80,.95,.90),n=26);cy(q,'gloss',.019,.030,(0,.004,0),(.45,.78,.68),n=22);cy(q,'walnut',.011,.024,(0,.054,0),n=18);m.merge(q,(.105,y,.02))
    q=M();L(q,'gloss',[(.012,0),(.026,.016),(.022,.034),(.007,.044)],C=(.45,.16,.42),n=26,sm=3);cy(q,'brass',.007,.012,(0,.044,0),GO7,n=16);T(q,'brass',[(0,.052,0),(-.02,.054,.004),(-.034,.048,.010)],.003,k=4,C=GO7);S(q,'velvet',.014,(-.045,.040,.014),(.45,.16,.42),sy=1.25,n=16);m.merge(q,(.0,y,.040),ry=.4);return m
def colog7():m=M();b0(m,'clear',.060,.080,.030,0,.040,0,(.92,.97,1),r=.005);b0(m,'gloss',.050,.058,.021,0,.033,0,(.62,.42,.20),r=.003);b0(m,'walnut',.036,.030,.026,0,.095,0,r=.002);b0(m,'leather',.0615,.026,.0315,0,.036,0,(.20,.15,.13),r=.001);return stand0(m)
def deo7():
    m=M();b0(m,'plas',.050,.105,.026,-.055,.0525,0,(.32,.52,.55),r=.010);b0(m,'plas',.0506,.036,.0266,-.055,.086,0,W_,r=.010);cy(m,'plas',.017,.028,(.005,.0,.01),W_,n=24);cy(m,'plas',.0172,.030,(.005,.055,.01),(.90,.60,.42),n=24);cy(m,'plas',.0165,.028,(.005,.028,.01),W_,n=24);L(m,'alu',[(.018,0),(.0195,.003),(.0195,.120),(.015,.128),(0,.129)],c=(.060,0,0),C=(.42,.40,.60),n=26);L(m,'plas',[(.0165,.124),(.0165,.150),(.012,.157),(0,.158)],c=(.060,0,0),C=W_,n=24);return stand0(m)
# basics
def perd7():   # period products: boxes of pads and tampons, a cup, a cloth pouch
    m=M();b0(m,'paper',.17,.085,.080,-.03,.0425,-.04,(.52,.76,.80),r=.003);b0(m,'paper',.1706,.020,.0806,-.03,.045,-.04,W_,r=.001);b0(m,'paper',.075,.070,.045,.105,.035,-.045,(.92,.66,.60),r=.003);b0(m,'paper',.0756,.016,.0456,.105,.038,-.045,W_,r=.001);[b0(m,'paper',.080,.008,.075,-.075+.005*i,.004+.0085*i,.050,[(.86,.90,.98),(.98,.86,.90)][i%2],r=.0035) for i in range(3)]
    [T(m,'paper',[(.012+.016*i,.006,.030),(.012+.016*i,.006,.085)],.0058,n=12,C=[(1.08,1.08,1.08),(.95,.80,.55),(1.08,1.08,1.08)][i]) for i in range(3)];q=M();L(q,'plas',[(.0215,0),(.0225,.002),(.0215,.018),(.014,.040),(.005,.050),(.003,.062),(0,.063)],C=(.92,.55,.66),n=26);m.merge(q,(.085,0,.055));b0(m,'dflor',.095,.018,.070,.165,.009,.045,r=.008,ry=.2);T(m,'brass',[(.122,.018,.022),(.204,.018,.005)],.0018,C=GO7);return stand0(m)
def tisb7():m=M();b0(m,'bflor',.125,.125,.125,0,.0625,0,r=.003);q=M();u,v,F=grid(16,10);a=(u-.5)*2;_two(m,'paper',np.stack([a*(.020+.038*v)+.004*np.sin(v*7),.122+.062*v-.014*a*a*v,.008*np.sin(a*5+v*3)*(.3+v)],1),F[:,::-1],np.stack([u,v],1),(1.15,1.15,1.14),off=.0008);cy(m,'black',.034,.0006,(0,.1249,0),(.2,.2,.2),n=26);return m
def scal7():m=M();b0(m,'clear',.31,.010,.31,0,.024,0,(.90,.97,1),r=.004);b0(m,'enamel',.300,.002,.300,0,.0175,0,(.94,.95,.96),r=.001);[cy(m,'black',.018,.017,(sx*.12,0,sz*.12),BK7,n=18) for sx in(-1,1) for sz in(-1,1)];b0(m,'gloss',.085,.0012,.038,0,.0292,-.10,(.10,.12,.13),r=.0004);[seg7(m,0,0,(0,0,0),0) for _ in()];[b0(m,'steel',.055,.0008,.17,s*.085,.0292,.03,(.85,.86,.88),r=.0003) for s in(-1,1)];return m
def hmir7():m=M();cy(m,'brass',.062,.010,(0,0,.06),GO7,n=44);cy(m,'mirror',.056,.0008,(0,.0098,.06),n=40);T(m,'brass',[(0,.005,0),(0,.006,-.05),(0,.005,-.10)],.0065,k=4,n=12,C=GO7);S(m,'brass',.0085,(0,.005,-.103),GO7,n=14);return stand0(m)
def trav7():   # washbag, open, packed for a trip
    m=M();u,v,F=grid(40,8);g=u*2*pi;_two(m,'canvas',np.stack([.12*sg(np.sin(g),.45),.10*v,.055*sg(np.cos(g),.45)],1),F,np.stack([u*.6,v*.1],1),(1,1,1),off=.003);b0(m,'canvas',.235,.004,.105,0,.002,0,r=.001);T(m,'brass',[(.121*sg(np.sin(a),.45),.100,.056*sg(np.cos(a),.45)) for a in np.linspace(0,2*pi,41)],.0022,k=1,C=GO7);T(m,'leather',[(.12,.075,.02),(.150,.085,0),(.12,.075,-.02)],.005,k=5,C=(.45,.27,.16));bot7(m,-.080,-.012,.020,.085,(.86,.56,.38),W_,y=.006,sx=1.2);bot7(m,-.030,-.018,.018,.092,(.55,.72,.62),W_,y=.006);tube7(m,.020,.004,-.012,.088,.030,(1.08,1.08,1.08),(.25,.62,.72),stand=True);q=M();T(q,'plas',[(0,0,0),(0,.115,0)],.0042,C=(.30,.55,.72));b0(q,'velvet',.008,.024,.010,0,.122,.006,W_,r=.001);m.merge(q,(.055,.012,-.01),rz=-.18);comb7(m,.085,.0,.02,.12,(.12,.1,.1),0) if 0 else None;b0(m,'gloss',.004,.110,.028,.088,.072,.0,(.30,.18,.10),r=.001,rz=.08) if 0 else b0(m,'gloss',.004,.110,.028,.088,.072,.0,(.30,.18,.10),r=.001);return m
PC7=lambda *a:list(a);_p='personal care bathroom vanity '
SOF7=['#ffffff','#26374a','#7d3f4a','#2f6652','#c9a24f','#b9a3c9'];CARE=[('pc_hbr','Hairbrushes and a comb',_p+'hair brushing bristles',hbr7,['#ffffff','#b98f6a','#5a3524']),('pc_cmb','Combs and a hair pick',_p+'hair curls afro wide tooth',combs7,None),('pc_shm','Shampoo, conditioner and hair mask',_p+'hair wash shower',sham7,None),('pc_dye','Hair dye with a bowl and brush',_p+'hair color',hdye7,None),('pc_pom','Tin of pomade for hair',_p+'hair styling wax',pomd7,None),('pc_clp','Hair clips and ties in a dish',_p+'hair barrettes scrunchies bows',clips7,None),('pc_crl','Curling iron and straightener',_p+'hair styling hot tools',curl7,None),('pc_rol','Hair rollers in a case',_p+'curlers',rollr7,None),('pc_bon','Satin hair bonnet',_p+'sleep curls braids',bonn7,['#7d3f4a','#26374a','#c9a24f','#232327','#b9a3c9']),('pc_hdb','Three hair headbands',_p+'velvet flowers',headb7,None),
 ('pc_shv','Shaving stand with razor and brush',_p+'safety razor lather bowl',shavs7,None),('pc_brd','Beard oil, balm, brush and scissors',_p+'grooming mustache',beard7,None),('pc_erz','Electric razor on a charger',_p+'shave',eraz7,None),('pc_cli','Hair and beard clippers with guards',_p+'trimmer haircut barber',clipr7,None),('pc_aft','Aftershave and balm',_p+'shave',after7,None),('pc_raz','Razors in a cup',_p+'shave legs beard shower',razs7,None),
 ('pc_fac','Face cleanser, toner, serum and cream',_p+'skin care tray moisturizer',facs7,None),('pc_sun','Sunscreen',_p+'skin care lotion stick beach sun',sunsc7,None),('pc_msk','Face masks and cucumber slices',_p+'skin care clay sheet spa',masks7,None),('pc_jad','Face roller of green stone',_p+'skin care massage jade',jader7,None),('pc_cot','Cotton pads and swabs in jars',_p+'glass jars',cotp7,None),
 ('pc_lip','Six lipsticks in a stand',_p+'makeup beauty',lips7(),None),('pc_pal','Eyeshadow palette in warm colors',_p+'makeup beauty',palet7([(.95,.80,.68),(.85,.58,.42),(.62,.34,.24),(.90,.68,.40),(.55,.20,.20),(.35,.20,.16),(.98,.88,.80)]),None),('pc_pa2','Eyeshadow palette in bright colors',_p+'makeup beauty rainbow stage',palet7([(.92,.25,.35),(.98,.60,.20),(.98,.88,.30),(.30,.75,.45),(.20,.62,.80),(.25,.32,.80),(.62,.30,.78)]),None),('pc_bru','Makeup brushes in a cup',_p+'beauty',mbrsh7,None),('pc_mas','Mascara and eyeliner pencils',_p+'makeup beauty lashes',masc7,None),('pc_fnd','Foundation in five shades and powder',_p+'makeup beauty skin tones compact',found7,None),('pc_van','Makeup in a clear box with drawers',_p+'organizer beauty acrylic',vanm7,None),('pc_mir','Brass hand mirror',_p+'vanity',hmir7,None),
 ('pc_nrk','Nail polish on a wall rack',_p+'colors salon',nrack7,None,'w'),('pc_man','Manicure set with nail polish',_p+'towel bowl hands feet pedicure',mani7,None),('pc_nlp','Nail lamp',_p+'gel dryer salon',nlamp7,None),('pc_twz','Nail kit in a leather case',_p+'tweezers scissors file clippers manicure travel',tweez7,None),
 ('pc_ebr','Electric toothbrushes on a charger',_p+'teeth',ebr7,None),('pc_pst','Toothpaste, floss and toothbrushes',_p+'teeth',paste7,None),('pc_mou','Mouthwash and a rinsing cup',_p+'teeth',mouth7,None),
 ('pc_sop','Handmade soap bars on a wooden rack',_p+'bath herbs',soaps7,None),('pc_bom','Bath bombs in a bowl',_p+'tub fizz',bombs7,None),('pc_slt','Bath salts in a jar with a scoop',_p+'tub spa',salts7,None),('pc_lof','Shower puff, sponge and bath brush',_p+'loofah wash',loof7,['#8fb8c4','#e3b9bd','#ffffff','#b9a3c9','#9fbf9a']),('pc_wsh','Body wash and lotion',_p+'pump bottles shower skin',wash7,None),('pc_bub','Bubble bath with a bubble wand',_p+'tub kids',bubb7,None),
 ('pc_prf','Perfume bottles on a mirror tray',_p+'scent fragrance vanity',pftray7,None),('pc_col','Cologne in a square bottle',_p+'scent fragrance',colog7,None),('pc_deo','Three kinds of deodorant',_p+'stick roll-on spray',deo7,None),
 ('pc_per','Period pads, tampons and a cup',_p+'menstrual products boxes pouch everyday basics',perd7,None),('pc_tis','Tissues in a flowered box',_p+'nose paper',tisb7,None),('pc_scl','Bathroom scale',_p+'weigh glass',scal7,None),('pc_bag','Travel kit with bottles and a toothbrush',_p+'washbag trip dopp toiletry',trav7,['#5a6a80','#8a7763','#7d3f4a','#2b2c2e'])]
for r in CARE:add12('Classic','Personal care',[r[:5]],r[5] if len(r)>5 else 'f')
KIT2+=KIT12[K81:]
