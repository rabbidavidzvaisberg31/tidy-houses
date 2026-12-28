"""Holidays, second part: Christian, Muslim, Hindu, East Asian, Persian New Year, Kwanzaa, Día de los Muertos, winter solstice, and the days nearly everybody keeps (kit82's helpers). No writing, nothing sacred, no figures of anyone holy, no costume of a people."""
K83=len(KIT12)
def lits8(m,pts,r=.0055,C=None):[S(m,'glow',r,tuple(p),n=6) for p in pts]
def cone8(m,h,R,y0,n,ln,needles,C,seed,tip=None,trunk=True,up=.12):   # a fir: whorls of boughs
    g=rnd(seed);ends=[]
    if trunk:cyl(m,'bark',.012+R*.05,y0+h*.96,(0,0,0),.004,10,(.6,.5,.4),0)
    k=max(6,int(h/.105))
    for j in range(k):
        t=j/(k-1);y=y0+h*.93*t;r=R*(1-t)**.85+.03;b=max(5,int(n*(1-t*.65)))
        for i in range(b):
            a=i*2*pi/b+j*1.1+g.randn()*.10;l=r*(.88+.2*g.rand());p=[(0,y+l*.10,0),(l*.5*np.cos(a),y+l*.02,l*.5*np.sin(a)),(l*np.cos(a),y-l*.16+up*l,l*np.sin(a))];need8(m,p,ln*(.75+.5*(1-t)),int(needles*(.35+.65*(1-t))),C,.0046,seed*100+j*20+i,tip=tip);ends.append((p[2],a,t));need8(m,p,ln*(1.15+.7*(1-t)),int(needles*.62*(.35+.65*(1-t))),np.array(C)*.50,.0105*(ln/.062),seed*311+j*20+i)   # the dark, dense inside
            for sd in(-.42,.42):q=np.array(p[1]);e=q+np.array([l*.36*np.cos(a+sd),-l*.05,l*.36*np.sin(a+sd)]);need8(m,[tuple(q),tuple(e)],ln*(.7+.5*(1-t)),int(needles*.42*(.35+.65*(1-t))),C,.0042,seed*177+j*40+i,tip=tip)
    need8(m,[(0,y0+h*.86,0),(0,y0+h,0)],ln*.6,40,C,.004,seed+9,tip=tip);return ends
def xtree8(h=2.1,R=.62,CC=(RED8,GO7,(.95,.92,.86)),C=GRN8,tip=None,star=GO7,rib=None,base=0,seed=3,needles=46,n=11,lights=True):
    m=M();y0=.26*h/2.1+.02;ends=cone8(m,h-y0,R,y0,n,.062*(h/2.1)**.5,needles,C,seed,tip);g=rnd(seed)
    if base==0:L(m,'enamel',[(0,0),(.17,0),(.18,.01),(.10,.05),(.055,.16),(.035,.17),(0,.17)],C=(.10,.22,.14),n=30)
    elif base==1:L(m,'rattan',[(0,0),(.19,0),(.225,.20),(.215,.20),(.18,.01),(0,.01)],C=(1,.86,.62),n=34)
    else:L(m,'gloss',[(0,0),(.06,0),(.085,.10),(.078,.10),(.055,.01),(0,.01)],C=(.92,.90,.86),n=26);cy(m,'soil',.075,.004,(0,.085,0))
    s=(h/2.1)**.45
    for i,(p,a,t) in enumerate(ends):
        r=(.030-.010*t)*s;c=(p[0]*.96,p[1]-r*1.35,p[2]*.96)
        if i%2==0:S(m,'gloss',r,c,CC[(i//2)%len(CC)],n=14);cy(m,'brass',r*.22,r*.3,(c[0],c[1]+r*.92,c[2]),GO7,n=8)
        elif i%4==1:L(m,'gloss',[(0,-r*2.1),(r*.45,-r*.6),(r*.62,0),(r*.30,r*.5),(0,r*.9)],c=c,C=CC[(i//4+1)%len(CC)],n=10)
    if lights:
        q=np.linspace(0,1,int(110*h/2.1));aa=q*2*pi*9;yy=y0+(h-y0)*(.02+.92*q);rr=(R*(1-(yy-y0)/(h-y0)/.98).clip(0)**.85+.02)*.93;lits8(m,np.stack([rr*np.cos(aa),yy,rr*np.sin(aa)],1),.0058*s)
    if rib is not None:q=np.linspace(0,1,160);aa=q*2*pi*5+1;yy=y0+(h-y0)*(.04+.86*q);rr=R*(1-(yy-y0)/(h-y0)).clip(0)**.85*.98+.03;u,v,F=grid(159,1);i=np.round(u*159).astype(int);_two(m,'satnn',np.stack([rr[i]*np.cos(aa[i]),yy[i]+(v-.5)*.045*s,rr[i]*np.sin(aa[i])],1),F,np.stack([u*9,v],1),rib,off=.001)
    if star is not None:dome8(m,'brass',star8(5,.085*s,.42),0,.022*s,star,(0,h+.05*s,0));S(m,'glow',.012*s,(0,h+.05*s,.022*s),n=8)
    return m
def pile8(C,seed=1):
    m=M();gift8(m,-.17,-.03,.30,.20,.24,C[0],C[1],.1);gift8(m,.16,-.05,.24,.14,.26,C[2],C[3],-.15);gift8(m,.17,-.05,.18,.10,.16,C[1],C[0],.3,y=.142);gift8(m,-.02,.20,.20,.10,.14,C[3],C[2],.4);gift8(m,-.17,-.03,.16,.12,.14,C[2],C[0],-.3,y=.202);cy(m,'card',.045,.26,(.25,0,.17),C[0],n=24);bow8(m,'satnn',.05,(.25,.26,.17),C[1]);return m
def stock8():
    m=M();T(m,'oak',[(-.38,.02,.018),(.38,.02,.018)],.010,n=10)
    for i,(C,D) in enumerate(((RED8,W_),((.10,.30,.16),(1,.94,.82)),((.93,.90,.84),RED8))):
        x=-.26+.26*i;q=M();P=[(-.052,0),(.052,0),(.055,-.10),(.056,-.20),(.066,-.235),(.110,-.262),(.128,-.300),(.112,-.336),(.060,-.345),(-.010,-.338),(-.050,-.310),(-.060,-.25),(-.055,-.12)];P=curve([(a,b,0) for a,b in P+[P[0]]],3);P=np.array(P)[:-1,:2];ce=np.array([0,-.2]);nn=len(P);V=[];
        for s,w in((1.,0),(.88,.016),(.60,.026),(.0,.030)):V.append(np.c_[ce[0]+(P[:,0]-ce[0])*s,ce[1]+(P[:,1]-ce[1])*s,np.full(nn,.012+w)])
        V=np.concatenate(V);F=np.array([[k*nn+i_,k*nn+(i_+1)%nn,(k+1)*nn+(i_+1)%nn] for k in range(3) for i_ in range(nn)]+[[k*nn+i_,(k+1)*nn+(i_+1)%nn,(k+1)*nn+i_] for k in range(3) for i_ in range(nn)]);_two(q,'knit',V,F,V[:,:2]*2,C,off=.001);b0(q,'teddy',.125,.060,.052,0,-.012,.026,D,r=.020);T(q,'satnn',[(-.05,.012,.02),(-.045,.034,.018),(-.04,.012,.016)],.003,k=4,n=6,C=D);S(q,'teddy',.030,(.108,-.300,.022),D,n=14,sy=1.1,sx=.8) if 0 else None;fan8(q,'wool',star8(6,.030,.45),.0400,.0435,D,(.0,-.15,0));m.merge(q,(x,-.010,0))
    return m
def wreath8(R=.20,C=GRN8,seed=2,orn='red',bow=RED8,tip=None):
    m=M();g=rnd(seed)
    for k in range(3):a=np.linspace(0,2*pi,60)+k;need8(m,np.stack([(R+.018*np.cos(k*2.1))*np.cos(a),(R+.018*np.cos(k*2.1))*np.sin(a),np.full(60,.035+.018*np.sin(k*2.1))],1),.062,620,C,.0042,seed+k,tip=tip)
    if orn=='red':[berries8(m,[(R*np.cos(a)+.014*np.cos(b),R*np.sin(a)+.014*np.sin(b),.082) for b in(0,2.1,4.2)],.0085) for a in np.arange(9)*.7+.3];[L(m,'matte',[(0,0),(.016,.006),(.020,.018),(.012,.036),(0,.044)],c=(R*np.cos(a),R*np.sin(a),.070),C=(.42,.27,.15),n=12,rx=pi/2) for a in(.65,2.0,3.5,5.6)]
    if orn=='egg':[S(m,'gloss',.022,(R*np.cos(a),R*np.sin(a),.075),[(.72,.86,.94),(.98,.80,.84),(.98,.92,.62),(.78,.90,.74)][i%4],n=14,sy=1.28) for i,a in enumerate(np.arange(11)*.571)];roses8(m,[((R+.01)*np.cos(a),(R+.01)*np.sin(a),.085) for a in np.arange(5)*1.2566+.3],(1.06,.86,.90),g,.022)
    if orn=='fall':
        for i in range(90):a=g.rand()*6.3;r=R+.05*g.randn()*.7;leaf(m,(r*np.cos(a),r*np.sin(a),.050+.03*g.rand()),a+g.randn()*.6,g.randn()*.5,.075,.052,[(.80,.30,.06),(.70,.12,.06),(.90,.58,.12),(.50,.26,.10)][i%4],.3,'split' if i%2 else 'oval',5,.2,ns=3)
        [S(m,'gloss',.024,(R*np.cos(a),R*np.sin(a),.085),(.92,.42,.06),n=16,sy=.75) for a in(.9,2.3,3.9,5.3)];[berries8(m,[(R*np.cos(a)+.014*np.cos(b),R*np.sin(a)+.014*np.sin(b),.090) for b in(0,2.1,4.2)],.0085,(.70,.10,.05)) for a in np.arange(6)*1.05+.1]
    if orn=='pop':
        for i in range(17):a=i*2*pi/17;o=M();[leaf(o,(0,0,0),k*pi/2,.5,.034,.044,(.82,.05,.05),.3,'heart',4,.3,mat='petal',ns=3) for k in range(4)];S(o,'matte',.009,(0,.010,0),(.06,.06,.06),n=10,sy=.6);m.merge(o,((R+.012*(-1)**i)*np.cos(a),(R+.012*(-1)**i)*np.sin(a),.078),rx=pi/2,rz=i*.0)
    if bow is not None:bow8(m,'satnn',.12,(0,-R,.085),bow,rx=pi/2)
    return m
def xgar8(w=1.8):
    m=M();pts=swag8(w,.16,61,2);pts[:,2]=.04;[need8(m,pts+[0,.010*np.cos(k*2),.012*np.sin(k*2)],.062,620,GRN8,.0042,k+4) for k in range(3)];[berries8(m,[tuple(pts[i]+[.012*np.cos(b),.012*np.sin(b),.042]) for b in(0,2.1,4.2)],.008) for i in range(4,60,7)];lits8(m,[tuple(pts[i]+[.02*np.cos(i*2.4),.022*np.sin(i*2.4),.045]) for i in range(1,61,2)],.0055);[bow8(m,'satnn',.11,(x,.005,.075),RED8,rx=pi/2) for x in(-w/2,0,w/2)];return m
def cane8(m,x,y,z,h=.15,ry=0,rz=0,rx=0,C=RED8,r=.0048):
    q=M();p=np.array(curve([(0,0,0),(0,h*.5,0),(0,h*.80,0),(h*.03,h*.92,0),(h*.13,h,0),(h*.23,h*.93,0),(h*.26,h*.80,0)],6));d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];n=int(d[-1]/.0085);t=np.linspace(0,d[-1],n*2+1);P=np.stack([np.interp(t,d,p[:,i]) for i in range(3)],1)
    for i in range(n):T(q,'gloss',P[2*i:2*i+3],r,n=8,C=C if i%2 else W_)
    m.merge(q,(x,y,z),ry=ry,rz=rz,rx=rx)
def xcan8():m=M();L(m,'clear',[(0,0),(.040,0),(.045,.004),(.045,.105),(.041,.105),(.039,.008),(0,.007)],C=(.94,.98,1),n=30);[cane8(m,.020*np.cos(a),.010,.020*np.sin(a),.165,a,.12*np.cos(a),.12*np.sin(a),RED8 if i%3 else (.10,.42,.20)) for i,a in enumerate(np.arange(8)*.785)];ring(m,'satnn',.0458,.004,(0,.075,0),RED8,q=6);bow8(m,'satnn',.05,(0,.075,.048),RED8,rx=pi/2);return m
def xgin8():
    m=M();GB=(.52,.27,.11);IC=(1.13,1.12,1.10);b0(m,'card',.34,.010,.28,0,.005,0,(.92,.90,.86),r=.003);S(m,'matte',.10,(0,-.002,0),IC,sy=.18,n=30,sx=1.45);w,d,h=.17,.13,.095
    for s in(-1,1):b0(m,'matte',w,h,.008,0,.010+h/2,s*d/2,GB,r=.001)
    for s in(-1,1):o=M();fan8(o,'matte',[(-d/2,0),(d/2,0),(d/2,h),(0,h+.075),(-d/2,h)],-.004,.004,GB);m.merge(o,(s*w/2,.010,0),ry=pi/2)
    for s in(-1,1):
        o=M();L_=np.hypot(d/2+.022,.093);b0(o,'matte',w+.040,.008,L_,0,0,0,GB,r=.002);[S(o,'gloss',.0085,(-.09+.030*i+.015*(j%2),.006,-L_/2+.014+.024*j),[RED8,W_,(.14,.50,.22),YEL8][(i+j)%4],n=10,sy=.6) for i in range(7) for j in range(4) if abs(-.09+.030*i+.015*(j%2))<.10];T(o,'matte',[(-w/2-.02,.004,L_/2),(w/2+.02,.004,L_/2)],.005,n=8,C=IC);[S(o,'matte',.0055,(-w/2-.018+.012*i,-.002-.003*(i%2),L_/2+.001),IC,n=7,sy=1.5+.6*(i%3)) for i in range(18)]
        m.merge(o,(0,.010+h+.028,s*(d/4+.011)),rx=s*np.arctan2(.093,d/2+.022))
    T(m,'matte',[(-w/2-.02,.010+h+.076,0),(w/2+.02,.010+h+.076,0)],.006,n=8,C=IC);[S(m,'gloss',.009,(-w/2+.0+.028*i,.010+h+.084,0),[RED8,(.14,.50,.22)][i%2],n=10) for i in range(7)];b0(m,'matte',.036,.058,.006,0,.040,d/2+.006,(.40,.19,.08),r=.003);[b0(m,'matte',.0035,.060,.003,s*.019,.041,d/2+.009,IC,r=.001) for s in(-1,1)];b0(m,'matte',.041,.0035,.003,0,.071,d/2+.009,IC,r=.001);S(m,'gloss',.003,(.011,.040,d/2+.011),YEL8,n=8)
    for x in(-.052,.052):
        b0(m,'glow',.028,.028,.002,x,.058,d/2+.0045,r=.001);[b0(m,'matte',.032,.0030,.003,x,.058+k,d/2+.0065,IC,r=.001) for k in(-.015,0,.015)];[b0(m,'matte',.0030,.032,.003,x+k,.058,d/2+.0065,IC,r=.001) for k in(-.015,0,.015)]
    [(cyl(m,'gloss',.022-.0,.050,(x,.012,z),.002,16,(.12,.42,.18),0),[S(m,'matte',.003,(x+(.018-.012*k/5)*np.cos(k*2.4),.018+.007*k,z+(.018-.012*k/5)*np.sin(k*2.4)),IC,n=6) for k in range(6)]) for x,z in((-.128,.055),(.128,.075),(.125,-.05))];b0(m,'matte',.028,.050,.028,.045,.19,-.030,GB,r=.002);S(m,'matte',.019,(.045,.216,-.030),IC,sy=.45,n=14);[cane8(m,s*.030,.012,d/2+.030,.050,0 if s>0 else pi,r=.0026) for s in(-1,1)];return m
def xmil8():
    m=M();plate8(m,.105,W_,rim=RED8);[(L(m,'matte',[(0,0),(.028,0),(.031,.004),(.027,.010),(0,.012)],c=(x,.008+y,z),C=(.74,.48,.24),n=22),[S(m,'gloss',.004,(x+.018*np.cos(k*2.4+x*40),.019+y,z+.018*np.sin(k*2.4+x*40)*(k/6)**.5),(.18,.08,.04),n=7,sy=.6) for k in range(7)]) for x,z,y in((-.03,.03,0),(.035,.02,0),(.0,-.035,0),(.012,.012,.011))];q=M();fan8(q,'matte',star8(5,.036,.58),0,.008,(.88,.66,.36));fan8(q,'matte',star8(5,.028,.58),.008,.0098,(.92,.20,.18));m.merge(q,(-.045,.020,-.030),rx=-1.35)
    L(m,'clear',[(0,0),(.028,0),(.030,.004),(.034,.115),(.032,.115),(.027,.006),(0,.005)],c=(.17,0,.0),C=(.95,.98,1),n=28);L(m,'gloss',[(0,.006),(.0268,.006),(.0312,.092),(0,.092)],c=(.17,0,0),C=(1.08,1.06,1.0),n=26);T(m,'matte',[(.18,.02,.008),(.150,.150,-.01)],.0032,n=8,C=RED8);q=M();L(q,'matte',[(0,0),(.010,.01),(.013,.05),(.004,.13),(0,.135)],C=(.95,.45,.08),n=14);[leaf(q,(0,.002,0),a,-.9,.06,.012,(.2,.5,.12),.4,'lance',4,.2,ns=2) for a in(0,2,4)];m.merge(q,(.05,.013,.15),rx=pi/2,ry=1.1);return m
def xtrn8():   # a train running round where the tree stands
    m=M();R=.52
    for r in(R-.022,R+.022):a=np.linspace(0,2*pi,97);T(m,'steel',np.stack([r*np.cos(a),0*a+.012,r*np.sin(a)],1),.0032,n=6,C=(.6,.62,.65))
    for i in range(64):a=i*2*pi/64;b0(m,'oak',.075,.007,.014,R*np.cos(a),.0035,R*np.sin(a),(.42,.28,.18),ry=-a,r=.001) if 0 else m.merge((lambda q:(b0(q,'oak',.075,.007,.014,0,.0035,0,(.42,.28,.18),r=.001),q)[1])(M()),(R*np.cos(a),0,R*np.sin(a)),ry=-a)
    def car(k,f):
        q=M();b0(q,'black',.044,.010,.115,0,.030,0,(.1,.1,.1),r=.002);[cy(q,'steel',.0125,.006,(s*.022-(.003),.0275,z),(.7,.3,.2) if k==0 else SV7,n=18,rz=-pi/2) for s in(-1,1) for z in(-.036,0 if k==0 else -.036,.036)];f(q);a=pi/2+k*.262;m.merge(q,(R*np.cos(a),0,R*np.sin(a)),ry=-a)
    def eng(q):cy(q,'gloss',.021,.080,(0,.058,-.055+.0),(.10,.32,.18),rx=pi/2,n=26);b0(q,'gloss',.050,.052,.038,0,.062,.042 if 0 else .040,RED8,r=.003);b0(q,'gloss',.060,.006,.050,0,.091,.040,(.12,.12,.13),r=.002);L(q,'gloss',[(.007,0),(.007,.022),(.012,.034),(.0095,.034),(0,.026)],c=(0,.076,-.040),C=(.1,.1,.1),n=16);S(q,'brass',.009,(0,.080,-.010),GO7,n=12);S(q,'glow',.006,(0,.060,-.058),n=8);b0(q,'brass',.030,.020,.004,0,.026,-.062,GO7,r=.001,);[b0(q,'black',.0508,.020,.018,0,.070,.040,(.95,.85,.55),r=.001)]
    car(0,eng);car(1,lambda q:(b0(q,'gloss',.050,.030,.085,0,.050,0,(.12,.30,.55),r=.003),[S(q,'matte',.010,(.015*np.cos(i*2.4),.066,.030*np.sin(i*2.4)),(.07,.07,.08),n=8) for i in range(9)]));car(2,lambda q:(b0(q,'gloss',.050,.024,.100,0,.047,0,YEL8,r=.003),gift8(q,.0,-.025,.030,.028,.030,RED8,W_,.2,y=.058,bow=False),gift8(q,.0,.022,.032,.022,.030,(.10,.42,.22),GO7,-.2,y=.058,bow=False)));car(3,lambda q:(b0(q,'gloss',.050,.040,.085,0,.055,0,RED8,r=.003),b0(q,'gloss',.060,.006,.095,0,.080,0,(.12,.12,.13),r=.002),[b0(q,'glow',.0508,.016,.016,0,.060,z,r=.001) for z in(-.022,.022)]));return m
def xsle8():   # a full sleigh for the yard
    m=M()
    for s in(-1,1):x=s*.36;p=curve([(x,.03,-.75),(x,.02,-.3),(x,.02,.45),(x,.05,.80),(x,.22,1.02),(x,.42,1.00),(x,.46,.86)],5);T(m,'brass',p,.020,n=9,C=GO7);[T(m,'brass',[(x,.03,z),(x*.86,.28,z)],.014,n=8,C=GO7) for z in(-.55,0,.45)]
    def side(s):
        P=np.array(curve([(-.78,.30,0),(.62,.30,0),(.86,.48,0),(.80,.70,0),(.55,.56,0),(.10,.50,0),(-.30,.62,0),(-.62,1.02,0),(-.88,1.10,0),(-.94,.94,0),(-.84,.70,0)],5))[:,:2];o=M();fan8(o,'gloss',P,-.018,.018,RED8);[T(o,'brass',np.c_[P,np.full(len(P),z)],.011,n=6,C=GO7) for z in(.012,)];T(o,'brass',curve([(-.6,.55,.020),(-.35,.42,.020),(0,.38,.020),(.35,.40,.020),(.6,.55,.020)],5),.008,n=6,C=GO7);m.merge(o,(s*.33,0,0),ry=-pi/2 if s<0 else -pi/2)
    side(1);side(-1);b0(m,'gloss',.64,.03,1.36,0,.315,-.08,RED8,r=.004);b0(m,'velvet',.62,.14,.46,0,.42,-.42,(.10,.28,.16),r=.05);b0(m,'velvet',.62,.52,.12,0,.74,-.72,(.10,.28,.16),r=.05,);gift8(m,-.12,.10,.30,.24,.30,(.12,.36,.60),W_,.2,y=.33);gift8(m,.16,.32,.24,.20,.24,W_,RED8,-.2,y=.33);gift8(m,.17,.02,.22,.30,.22,YEL8,(.12,.42,.22),.1,y=.33);gift8(m,-.12,.12,.20,.14,.20,RED8,GO7,.5,y=.572);return m
def dee8(m,x,z,ry,s=1.,graze=0):
    q=M();C=(1.06,1.03,.95);w=.006
    def wir(p,k=4,r=w):T(q,'enamel',p,r,k=k,n=6,C=C)
    for a in(-1,1):
        for zz,d in((.26,1),(-.30,-1)):wir([(a*.07,.62,zz),(a*.075,.34,zz+d*.02),(a*.07,.02,zz-d*.01)])
    for r_,y,z_ in((.115,.70,.26),(.125,.72,.10),(.12,.73,-.08),(.13,.72,-.26),(.09,.72,-.38)):ring(q,'enamel',r_,w*.9,(0,y,z_),C,rx=pi/2,n=26,q=6)
    [wir([(.12*np.cos(a),.72+.12*np.sin(a),.28),(.125*np.cos(a),.73+.125*np.sin(a),-.05),(.12*np.cos(a),.72+.12*np.sin(a),-.30),(.03*np.cos(a),.74+.03*np.sin(a),-.42)]) for a in np.arange(8)*pi/4]
    hd=(0,.34,.66) if graze else (0,1.14,.52);[wir([(a*.05,.78,.26),(a*.045,(.60 if graze else .98),(.48 if graze else .38)),(a*.03,hd[1]+.02,hd[2]-.05)]) for a in(-1,1)];wir([(0,.84,.24),(0,(.72 if graze else 1.02),(.44 if graze else .32)),(0,hd[1]+.06,hd[2]-.06)])
    tx=(0,-.16,.08) if graze else (0,-.03,.17);[wir([(a*.045,hd[1]+.04,hd[2]-.04),(a*.040,hd[1]+tx[1]*.5+.02,hd[2]+tx[2]*.5),(a*.012,hd[1]+tx[1],hd[2]+tx[2])]) for a in(-1,1)];[wir([(a*.04,hd[1]+.07,hd[2]-.05),(a*.10,hd[1]+.11,hd[2]-.06),(a*.05,hd[1]+.05,hd[2]-.03)]) for a in(-1,1)]
    if not graze:
        for a in(-1,1):wir([(a*.03,1.21,.48),(a*.10,1.34,.42),(a*.17,1.48,.44),(a*.15,1.62,.50)]);wir([(a*.105,1.35,.42),(a*.10,1.44,.52)]);wir([(a*.165,1.46,.44),(a*.25,1.55,.42)])
    g=rnd(3);A=np.concatenate([np.asarray(P)[::7] for l in q.p.values() for P,*_ in l]);A=A[A[:,1]>.05];lits8(q,A[g.permutation(len(A))[:120]],.0085);m.merge(q,(x,0,z),ry=ry,k=s)
def xdee8():m=M();dee8(m,-.45,0,.35);dee8(m,.50,.15,-.5,.92,1);return m
def xsnm8():
    m=M();SN=(1.16,1.18,1.22);[S(m,'matte',r,(0,y,0),SN,n=30,sy=.94) for r,y in((.40,.34),(.29,.86),(.20,1.26))];q=M();L(q,'matte',[(0,0),(.022,0),(.016,.06),(0,.17)],C=(.95,.45,.08),n=14);m.merge(q,(0,1.26,.18),rx=pi/2);[S(m,'black',.022,(s*.07,1.32,.175),(.06,.06,.06),n=12) for s in(-1,1)];[S(m,'black',.013,(.105*np.sin(a),1.235-.075*np.cos(a),.172-.02*abs(a)),(.06,.06,.06),n=9) for a in np.linspace(-.95,.95,6)];[S(m,'black',.024,(0,y,z),(.06,.06,.06),n=12) for y,z in((.98,.262),(.86,.288),(.74,.268))]
    u,v,F=grid(50,5);g=u*2*pi;_two(m,'wool',np.stack([(.175+.030*np.sin(v*pi))*np.cos(g),1.045+.085*v,(.175+.030*np.sin(v*pi))*np.sin(g)],1),F,np.stack([u*3,v*.3],1),np.where(((u*14).astype(int)%2==0)[:,None],np.array([RED8]),np.array([(1.05,1.03,.98)])),off=.004);u,v,F=grid(4,14);_two(m,'wool',np.stack([.10+(u-.5)*.10,1.07-.36*v,.215+.055*np.sin(np.clip(v*1.4,0,1)*pi/2)],1),F,np.stack([u,v],1),np.where(((v*7).astype(int)%2==0)[:,None],np.array([RED8]),np.array([(1.05,1.03,.98)])),off=.004)
    L(m,'wool',[(0,1.40),(.215,1.40),(.215,1.412),(.140,1.418),(.136,1.60),(.13,1.61),(0,1.61)],C=(.09,.09,.10),n=36);L(m,'satnn',[(.1415,1.420),(.1405,1.455)],C=RED8,n=36)
    for s in(-1,1):T(m,'bark',[(s*.25,.94,0),(s*.46,1.06,.06),(s*.62,1.24,.10)],.012,k=4,n=7,C=(.6,.45,.35));[T(m,'bark',[(s*.55,1.16,.083),(s*(.60+.04*k),1.20+.05*(1-k),.14 if k else .04)],.007,n=6,C=(.6,.45,.35)) for k in(0,1)]
    return m
def xico8():   # lights along an eave
    m=M();w=2.4;T(m,'black',[(x,-.008*np.sin((x+1.2)*9)**2,.012) for x in np.linspace(-w/2,w/2,50)],.0028,n=5,C=(.92,.94,.92));g=rnd(4)
    for i in range(25):x=-w/2+.05+i*(w-.1)/24;l=[.18,.34,.24,.42,.14][i%5];T(m,'black',[(x,-.005,.012),(x+.004*g.randn(),-l,.012)],.0018,n=4,C=(.92,.94,.92));lits8(m,[(x,-.04-k*.055,.014) for k in range(int(l/.055))],.0068)
    return m
def xpoi8():
    m=M();L(m,'gloss',[(0,0),(.055,0),(.075,.11),(.080,.115),(.074,.118),(.068,.105),(0,.105)],C=(.96,.80,.40),n=30);g=rnd(2);[T(m,'leafm',[(0,.10,0),(.05*np.cos(a),.24,.05*np.sin(a))],.004,n=6,C=(.24,.36,.14)) for a in(0,1.3,2.6,3.9,5.2)];[leaf(m,(.03*np.cos(a),.17+.03*(i%3),.03*np.sin(a)),a,.25,.13,.075,(.08,.24,.07),.6,'heart',5,.2,ns=3) for i,a in enumerate(np.arange(15)*2.4)]
    for k,(x,y,z,s) in enumerate(((0,.31,0,1.1),(.10,.26,.02,.9),(-.08,.265,.07,.95),(-.05,.27,-.09,.9),(.05,.255,.11,.85),(.06,.262,-.10,.85))):
        [leaf(m,(x,y+.004*j,z),i*2*pi/n+k+j*.5,.10+.28*j,l*s,.050*s*(.8+.2*(2-j)),np.array((.80,.05,.06))*(.85+.12*j),.35,'heart',4,.22,mat='petal',ns=3) for j,(n,l) in enumerate(((7,.095),(6,.072),(4,.045))) for i in range(n)];[S(m,'gloss',.0042,(x+.008*np.cos(i*2.4),y+.020,z+.008*np.sin(i*2.4)),(.95,.80,.18) if i%2 else (.50,.70,.20),n=7) for i in range(7)]
    return m
def xnut8():
    m=M();cy(m,'gloss',.050,.022,(0,0,0),(.10,.30,.18),n=28);[(cy(m,'gloss',.014,.085,(s*.018,.022,0),W_,n=16),b0(m,'gloss',.026,.016,.040,s*.018,.030,.006,BK7,r=.005)) for s in(-1,1)];cy(m,'gloss',.034,.082,(0,.105,0),RED8,r2=.030,n=26);ring(m,'gloss',.0345,.004,(0,.122,0),W_,q=6);[S(m,'brass',.0034,(s*.011,y,.0315),GO7,n=8) for s in(-1,1) for y in(.137,.152,.167)];[(S(m,'brass',.013,(s*.034,.183,0),GO7,sy=.55,n=14),T(m,'gloss',[(s*.036,.180,0),(s*.047,.145,.004),(s*.042,.115,.012)],.0085,k=3,n=10,C=RED8),S(m,'gloss',.009,(s*.042,.110,.013),(1.0,.82,.66),n=10)) for s in(-1,1)];cy(m,'gloss',.022,.050,(0,.188,0),(1.0,.82,.66),n=24);b0(m,'gloss',.020,.016,.012,0,.197,.018,(1.0,.80,.64),r=.002);[b0(m,'card',.0026,.0055,.001,-.0075+.0030*i,.2055,.0232,W_,r=.0004) for i in range(6)];[S(m,'gloss',.0033,(s*.009,.224,.0205),(.05,.05,.06),n=8) for s in(-1,1)];S(m,'gloss',.0045,(0,.217,.023),(1.0,.72,.58),n=9);T(m,'teddy',[(-.016,.212,.019),(0,.214,.025),(.016,.212,.019)],.0035,k=3,n=7,C=W_);u,v,F=grid(12,5);_two(m,'teddy',np.stack([(u-.5)*.036*(1-v*.5),.194-.036*v,.0235+.004*np.cos((u-.5)*3)],1),F,np.stack([u,v],1),W_,off=.002);L(m,'teddy',[(.0225,.196),(.026,.205),(.025,.225),(.0225,.234)],C=W_,n=20);cy(m,'gloss',.026,.048,(0,.236,0),BK7,r2=.029,n=26);[ring(m,'brass',r,.0024,(0,y,0),GO7,q=6) for r,y in((.0262,.238),(.0288,.282))];fan8(m,'brass',star8(6,.011,.5),.027,.0295,GO7,(0,.262,0));cy(m,'oak',.004,.20,(.062,.02,.012),(.8,.6,.35),n=10);S(m,'brass',.009,(.062,.225,.012),GO7,n=12);return m
def xvil8():   # a little town of lighted houses
    m=M();SN=(1.14,1.16,1.18);b0(m,'matte',.62,.014,.20,0,.007,0,SN,r=.006)
    for i,(x,w,h,C,R) in enumerate(((-.23,.085,.080,(.72,.24,.18),1),(-.125,.080,.105,(.90,.78,.52),1),(-.02,.100,.085,(.34,.46,.44),1),(.095,.075,.125,(.80,.76,.68),1),(.20,.095,.080,(.55,.30,.22),1))):
        d=.075;b0(m,'ceramic',w,h,d,x,.014+h/2,-.02,C,r=.0015);o=M();fan8(o,'ceramic',[(-w/2-.008,0),(w/2+.008,0),(0,.055)],-d/2-.008,d/2+.008,SN);m.merge(o,(x,.014+h,-.02));[(b0(m,'glow',.013,.018,.002,x+s*w*.24,.014+h*.62,-.02+d/2+.0005,r=.0006),b0(m,'ceramic',.0014,.018,.0032,x+s*w*.24,.014+h*.62,-.02+d/2+.0005,W_,r=.0003)) for s in(-1,1)];b0(m,'ceramic',.014,.030,.003,x,.014+.015,-.02+d/2+.001,(.28,.14,.10),r=.001)
        if h>.1:[b0(m,'glow',.013,.018,.002,x+s*w*.24,.014+h*.30,-.02+d/2+.0005,r=.0006) for s in(-1,1)]
        b0(m,'ceramic',.012,.034,.012,x+w*.26,.014+h+.036,-.03,C,r=.001)
    [need8(m,[(x,.014,z),(x,.014+h,z)],h*.42,int(170*h/.1),GRN8,.0035,i+3,tip=(1.1,1.14,1.16)) or cone8 for i,(x,z,h) in enumerate(((-.285,.03,.075),(-.175,.065,.055),(.04,.070,.060),(.150,.060,.070),(.285,.02,.085)))];[(cy(m,'black',.0018,.055,(x,.014,.050),BK7,n=8),S(m,'glow',.0048,(x,.072,.050),n=8)) for x in(-.07,.215)];return m
def xadv8():
    m=M();a=np.linspace(0,2*pi,50);[need8(m,np.stack([(.135+.012*np.cos(k*2))*np.cos(a),0*a+.026+.010*np.sin(k*2),(.135+.012*np.cos(k*2))*np.sin(a)],1),.045,480,GRN8,.0038,k+3) for k in range(3)];[berries8(m,[(.140*np.cos(t)+.010*np.cos(b),.058,.140*np.sin(t)+.010*np.sin(b)) for b in(0,2.1,4.2)],.0065) for t in np.arange(8)*pi/4+.35]
    [(cy(m,'brass',.024,.006,(.135*np.cos(t),.034,.135*np.sin(t)),GO7,n=22),can8(m,.135*np.cos(t),.135*np.sin(t),.017,.085,(PUR8 if i!=2 else (.92,.55,.68)),.040)) for i,t in enumerate(np.arange(4)*pi/2+pi/4)];return m
def xcal8(CC,R,star=True):   # little numbered-by-order drawers in a house
    m=M();w,h=.34,.42;b0(m,'pine',w,h,.080,0,h/2,-.0,(.95,.90,.80),r=.002);o=M();fan8(o,'pine',[(-w/2-.02,0),(w/2+.02,0),(0,.13)],-.046,.046,R);m.merge(o,(0,h,0))
    for i in range(24):x=-w/2+.045+(i%4)*(w-.09)/3;y=.036+(i//4)*(h-.072)/5;b0(m,'card',.070,.058,.006,x,y,.0415,CC[(i*5+i//4)%len(CC)],r=.0015);S(m,'brass',.0045,(x,y-.012,.0475),GO7,n=8);[S(m,'card',.0024,(x-.016+.0085*(k%5),y+.017-.0085*(k//5)*.8,.0447),W_,n=6) for k in range(min(5,1+i%5))]
    if star:dome8(m,'brass',star8(5,.040,.42),0,.012,GO7,(0,h+.150,0))
    return m
def xsta8():   # folded paper star with a light in it, hangs
    m=M();T(m,'black',[(0,0,0),(0,-.34,0)],.0018,n=5,C=W_);cy(m,'steel',.030,.012,(0,-.012,0),W_,n=22);q=M();dome8(q,'shade',star8(7,.24,.38),0,.055,(1.08,.96,.78));g=star8(7,.24,.38);[S(q,'glow',.0045,(s*x_*t,y_*t,(1-t)*.055+.003),n=6) for s in(1,) for x_,y_ in g[::2] for t in(.35,.55,.75)];S(q,'glow',.028,(0,0,0),n=14);m.merge(q,(0,-.57,0));return m
def xarc8():
    m=M();b0(m,'pine',.44,.016,.06,0,.008,0,(.86,.66,.42),r=.003);a=np.linspace(0,pi,33);[T(m,'pine',[(r*np.cos(t),.016+r*.95*np.sin(t),0) for t in a],.0075,n=8,C=(.86,.66,.42)) for r in(.205,)]
    for i in range(7):t=pi*(.08+.84*i/6);x,y=.205*np.cos(t),.016+.205*.95*np.sin(t);cy(m,'pine',.013,.010,(x,y+.002,0),(.86,.66,.42),n=16);cy(m,'plas',.0065,.048,(x,y+.010,0),W_,n=14);L(m,'glow',[(0,0),(.0045,.002),(.0075,.010),(.004,.020),(0,.027)],c=(x,y+.058,0),n=10)
    [need8(m,[(x,.016,0),(x,.016+h,0)],h*.38,150,(.55,.38,.20),.003,i,mat='leafm',tip=(.86,.66,.42)) for i,(x,h) in enumerate(((-.13,.09),(-.08,.12),(.12,.10)))];o=M();fan8(o,'pine',[(-.045,0),(.045,0),(.045,.05),(0,.085),(-.045,.05)],-.005,.005,(.80,.58,.34));m.merge(o,(.02,.016,0));[b0(m,'glow',.012,.014,.011,.02+s,.046,0,r=.001) for s in(-.020,.020)];return m
def xboo8():
    m=M()
    for s in(-1,1):q=M();P=boot8_(q);m.merge(q,(s*.075,0,0),ry=-s*.10)
    [S(m,'plas',.032,(x,y,z),(.96,.50,.08),n=16) for x,y,z in((-.075,.235,-.030),(.08,.240,-.028),(-.055,.028,.19),(.02,.030,.20))];[S(m,'matte',.013,(x,y,z),(.55,.34,.18),n=10) for x,y,z in((-.045,.225,-.01),(.05,.228,-.012),(.10,.012,.17),(.07,.012,.20))];cane8(m,-.095,.17,-.04,.16,.4,.15);cane8(m,.10,.17,-.045,.16,2.6,-.12,C=(.12,.42,.20));return m
def boot8_(q,C=(.34,.18,.10)):
    n=26;P=[];K=[((0,0,.055),.046,.105),((0,.012,.055),.049,.108),((0,.045,.045),.047,.095),((0,.075,.012),.042,.068),((0,.110,-.022),.041,.050),((0,.160,-.030),.044,.050),((0,.225,-.032),.049,.055)]
    for c,a,b in K:t=np.linspace(0,2*pi,n+1);P.append(np.stack([c[0]+a*np.cos(t),np.full(n+1,c[1]),c[2]+b*np.sin(t)],1))
    P=np.concatenate(P);k=len(K);F=np.array([[i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1] for i in range(k-1) for j in range(n)]+[[i*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1] for i in range(k-1) for j in range(n)]);_two(q,'leather',P,F,P[:,:2]*3,C,off=.002);t=np.linspace(0,2*pi,n+1)
    o=M();fan8(o,'black',np.c_[.050*np.cos(t[:-1]),.055+.110*np.sin(t[:-1])],-.012,0,(.12,.10,.09));q.merge(o,(0,.0,0),rx=pi/2) if 0 else q.merge(o,(0,0,0),rx=-pi/2);T(q,'teddy',np.stack([.049*np.cos(t),0*t+.226,-.032+.055*np.sin(t)],1),.009,n=8,C=(1.02,.98,.90));[T(q,'cotton',[(-.022,.085+.022*i,.052-.030*i*.5),(.022,.093+.022*i,.050-.030*i*.5)],.0024,n=6,C=(.92,.84,.66)) for i in range(4)] if 0 else None
def xluc8():   # saffron buns and coffee
    m=M();plate8(m,.15,(.20,.34,.56),rim=W_)
    for i,(x,z,r,y) in enumerate(((-.055,.045,.2,0),(.055,.05,-.3,0),(.0,-.055,.1,0),(.005,.015,.8,.026))):
        q=M();p=[]
        for sg_ in(1,-1):t=np.linspace(0,2.3*pi,26);R=.005+.020*t/(2.3*pi);p+=[] or [np.stack([sg_*(.026-R*np.cos(t[::-1] if 0 else t)*1.0)+0,0*t+.013,sg_*R*np.sin(t)],1)]
        [T(q,'matte',a,.0098,n=9,C=(.92,.58,.14)) for a in p];b0(q,'matte',.030,.019,.018,0,.0125,0,(.92,.58,.14),r=.008);[S(q,'gloss',.0048,(s*.026,.022,0),(.16,.08,.07),n=8) for s in(-1,1)];m.merge(q,(x,.008+y,z),ry=r)
    return m
def egg8(m,x,y,z,C,r=.021,D=None,ry=0,rx=1.2,k=0,mat='gloss'):
    q=M();P=[(0,-1.2),(.45,-1.10),(.80,-.72),(1,-.10),(.93,.42),(.66,.98),(.34,1.26),(0,1.34)];L(q,mat,[(a*r,b*r) for a,b in P],C=C,n=20,sm=3)
    if D is not None:
        f=lambda yy:np.interp(yy,[-.72,-.10,.42,.98],[.80,1,.93,.66])*1.012*r
        if k==0:[ring(q,mat,f(yy),.0012,(0,yy*r,0),D,n=24,q=5) for yy in(-.45,0,.45)]
        elif k==1:[S(q,mat,.0026,(f(yy)*np.cos(a+yy*2),yy*r,f(yy)*np.sin(a+yy*2)),D,n=6) for yy in(-.55,-.1,.35,.75) for a in np.arange(7)*.9]
        else:T(q,mat,[(f(.15+.18*np.sin(a*6))*np.cos(a),(.15+.18*np.sin(a*6))*r,f(.15+.18*np.sin(a*6))*np.sin(a)) for a in np.linspace(0,2*pi,49)],.0012,n=5,C=D);[ring(q,mat,f(yy),.0010,(0,yy*r,0),D,n=24,q=5) for yy in(-.40,.70)]
    m.merge(q,(x,y,z),ry=ry,rx=rx)
PAS=[(.62,.80,.94),(.98,.72,.78),(.99,.90,.52),(.70,.88,.66),(.80,.70,.92),(.99,.78,.58)]
def xegg8(CC=PAS,D=W_):m=M();bowl8(m,0,0,.115,.060,W_);[egg8(m,.062*np.cos(a),.050,.062*np.sin(a),CC[i%len(CC)],D=D,k=i%3,ry=a,rx=1.0) for i,a in enumerate(np.arange(7)*.9)];[egg8(m,.026*np.cos(a),.080,.026*np.sin(a),CC[(i+2)%len(CC)],D=D,k=(i+1)%3,ry=a+1,rx=.8) for i,a in enumerate((0,2.1,4.2))];return m
def chk8(m,x,y,z,s=1.,ry=0):q=M();YC=(1.02,.84,.26);S(q,'teddy',.034,(0,.032,0),YC,n=18,sy=.9,sx=.92);S(q,'teddy',.023,(0,.074,.012),YC,n=16);L(q,'gloss',[(0,0),(.005,0),(0,.012)],c=(0,.072,.033),C=(.95,.48,.10),n=8,rx=pi/2);[S(q,'black',.0030,(s_*.010,.080,.031),(.05,.05,.05),n=8) for s_ in(-1,1)];[S(q,'teddy',.017,(s_*.030,.034,-.002),YC,n=12,sx=.45) for s_ in(-1,1)];m.merge(q,(x,y,z),ry=ry,k=s)
def xbas8():
    m=M();u,v,F=grid(48,8);g=u*2*pi;R=.095+.035*v;_two(m,'rattan',np.stack([R*np.cos(g)*1.15,.095*v+.003*np.sin(g*22+v*9),R*np.sin(g)*.92],1),F[:,::-1],np.stack([u*2.4,v*.4],1),(1.0,.88,.66),off=.003);L(m,'rattan',[(.100,.004),(0,.004)],C=(1,.86,.62),n=26);T(m,'rattan',[(-.148,.095,0),(-.135,.22,0),(0,.30,0),(.135,.22,0),(.148,.095,0)],.0065,k=5,n=9,C=(1,.86,.62));gg=rnd(3);need8(m,[(-.11,.078,0),(.11,.078,0)],.05,500,(.36,.62,.20),.003,3);need8(m,[(0,.078,-.09),(0,.078,.09)],.05,400,(.36,.62,.20),.003,4)
    [egg8(m,x,.102,z,PAS[i],D=W_,k=i%3,ry=i,rx=1.1) for i,(x,z) in enumerate(((-.07,.03),(-.02,.055),(.03,.05),(.075,.02),(-.06,-.035),(.05,-.045)))];chk8(m,0,.090,-.01,.85);bow8(m,'satnn',.055,(-.142,.105,0),(.98,.72,.78),rz=0) if 0 else bow8(m,'satnn',.055,(0,.296,0),(.98,.72,.78));return m
def xtgg8():
    m=M();L(m,'gloss',[(0,0),(.05,0),(.062,.03),(.055,.12),(.036,.19),(.040,.205),(.034,.205),(.030,.19),(0,.17)],C=(.96,.94,.88),n=32,sm=3);g=rnd(8);en=[]
    for k in range(7):
        a=k*.9;p=np.array(curve([(0,.16,0),(.03*np.cos(a),.32,.03*np.sin(a)),(.14*np.cos(a),.50+.05*(k%3),.14*np.sin(a)),(.22*np.cos(a+.3),.62+.07*(k%3),.22*np.sin(a+.3))],6));T(m,'oak',p,.0034,n=6,C=(.36,.24,.16));en+=[p[-1],p[12]]
        for i in range(9,len(p),3):e=p[i]+np.array([.05*np.cos(a+i),.06,.05*np.sin(a+i)]);T(m,'oak',[tuple(p[i]),tuple(e)],.0018,n=5,C=(.36,.24,.16));S(m,'teddy',.008,tuple(e),(.92,.90,.86),n=8,sy=1.6)
    [(T(m,'cotton',[tuple(e),(e[0],e[1]-.045,e[2])],.0008,n=4,C=PAS[i%6]),egg8(m,e[0],e[1]-.072,e[2],PAS[i%6],.019,W_,i,0,i%3)) for i,e in enumerate(en)];return m
def xlil8():
    m=M();L(m,'gloss',[(0,0),(.055,0),(.078,.12),(.082,.125),(.076,.128),(.070,.115),(0,.115)],C=(.80,.72,.90),n=30);g=rnd(3)
    for k in range(3):
        a=k*2.1;b=np.array([.03*np.cos(a),.50+.06*k,.03*np.sin(a)]);T(m,'leafm',[(.015*np.cos(a),.11,.015*np.sin(a)),tuple(b)],.0048,n=8,C=(.26,.46,.16));[leaf(m,(.015*np.cos(a)+.015*np.cos(a)*t,.11+(b[1]-.11)*t,.015*np.sin(a)+.015*np.sin(a)*t),i*2.4,.55,.11,.020,(.14,.34,.10),.8,'lance',5,.2,ns=2) for i,t in enumerate(np.linspace(.08,.92,15))]
        for j in range(3):
            q=M();P,F,U=lathe([(.004,0),(.010,.03),(.016,.065),(.030,.095)],18);_two(q,'petal',P,F,U,(1.10,1.10,1.02),off=.0008);[leaf(q,(.012*np.cos(t),.070,.012*np.sin(t)),t,.85,.060,.030,(1.12,1.12,1.06),1.1,'lance',5,.15,mat='petal',ns=3) for t in np.arange(6)*pi/3];[T(q,'petal',[(0,.04,0),(.010*np.cos(t),.105,.010*np.sin(t))],.0010,n=4,C=(.80,.90,.60)) or S(q,'matte',.003,(.010*np.cos(t),.106,.010*np.sin(t)),(.95,.62,.10),n=6,sx=1.8) for t in np.arange(5)*1.2566];o=M();o.merge(q,(0,0,0),rz=-1.15);m.merge(o,tuple(b+[0,-.02*j,0]),ry=-(a+j*2.1))
    return m
def xbun8():   # a chocolate rabbit and eggs in foil
    m=M();CH=(.30,.14,.07);q=M();S(q,'gloss',.036,(0,.038,-.006),CH,n=24,sy=1.08);S(q,'gloss',.025,(0,.094,.006),CH,n=22);[S(q,'gloss',.0085,(s*.011,.138,-.004),CH,n=14,sy=3.0) for s in(-1,1)];[S(q,'gloss',.013,(s*.022,.013,.026),CH,n=14,sx=.8) for s in(-1,1)];[S(q,'gloss',.0095,(s*.024,.055,.022),CH,n=12,sy=1.5) for s in(-1,1)];S(q,'gloss',.012,(0,.030,-.040),CH,n=12);[S(q,'gloss',.0028,(s*.010,.100,.028),(1.0,.96,.90),n=8) for s in(-1,1)];S(q,'gloss',.0032,(0,.092,.031),(.90,.55,.55),n=8);ring(q,'satnn',.021,.0032,(0,.072,0),(.80,.14,.18),q=6);bow8(q,'satnn',.034,(0,.071,.024),(.80,.14,.18),rx=pi/2);m.merge(q,(0,.008,0));plate8(m,.12,(.70,.86,.80),rim=W_)
    [egg8(m,.082*np.cos(a),.022,.082*np.sin(a),[(.90,.68,.16),(.78,.10,.18),(.16,.44,.72),(.20,.58,.36),(.70,.72,.76)][i%5],.013,None,a,1.3,mat='steel' if i%5==4 else 'gloss') for i,a in enumerate(np.arange(9)*.698)];return m
def xhcb8():
    m=M();b0(m,'bamboo',.28,.014,.20,0,.007,0,(.86,.66,.42),r=.004)
    for i in range(6):x=-.082+.082*(i%3);z=-.043+.086*(i//3);L(m,'gloss',[(0,.014),(.034,.014),(.041,.024),(.040,.038),(.028,.050),(0,.054)],c=(x,0,z),C=(.56,.28,.10),n=26,sm=2);[T(m,'matte',[(x+(.037*np.sin(t) if k else 0),.016+.0385*np.cos(t)*1.0,z+(0 if k else .037*np.sin(t))) for t in np.linspace(-1.35,1.35,11)],.0028,n=6,C=(1.08,1.04,.94)) for k in(0,1)];g=rnd(i);[S(m,'gloss',.0036,(x+.027*np.cos(b),.043,z+.027*np.sin(b)),(.16,.08,.06),n=6) for b in g.rand(6)*6.3]
    return m
def xhun8():   # eggs hidden in the grass
    m=M();g=rnd(5);gr=(.24,.46,.12)
    for i in range(9):a=i*2.4;r=.18*np.sqrt(i)+.02;x,z=r*np.cos(a)*1.3,r*np.sin(a);[leaf(m,(x+.035*g.randn(),0,z+.035*g.randn()),g.rand()*6.3,1.25,.10+.06*g.rand(),.010,np.array(gr)*(.8+.5*g.rand()),.8,'grass',4,.2,ns=2) for _ in range(16)];egg8(m,x+.03,.028,z+.03,PAS[i%6],.026,W_,i,1.2,i%3)
    q=M();o=xbas8();q.merge(o,(0,0,0));m.merge(q,(.62,0,.30),ry=.5,k=1.15);[(lambda q:(cy(q,'pine',.012,.30,(0,0,0),(.9,.8,.62),n=10),(lambda o:(fan8(o,'pine',[(-.13,-.035),(.08,-.035),(.08,-.075),(.15,0),(.08,.075),(.08,.035),(-.13,.035)],0,.014,PAS[1]),q.merge(o,(0,.26,.008))))(M()),m.merge(q,(-.72,0,-.12),ry=.35)))(M())];return m
def xred8():   # red eggs and a tall Easter bread
    m=M();b0(m,'linen',.36,.003,.26,0,.0015,0,(1.08,1.06,1.0),r=.0008);[b0(m,'cotton',.36,.0036,.010,0,.0020,s*(.112),(.76,.10,.10),r=.0008) for s in(-1,1)];L(m,'matte',[(0,0),(.052,0),(.054,.004),(.054,.115),(.066,.128),(.068,.150),(.052,.178),(.022,.190),(0,.192)],c=(-.07,.003,0),C=(.72,.42,.16),n=34,sm=0);L(m,'gloss',[(.069,.140),(.070,.150),(.054,.180),(.022,.193),(0,.195)],c=(-.07,.003,0),C=(1.14,1.12,1.08),n=34);[T(m,'gloss',[(-.07+.066*np.cos(a),.158,.066*np.sin(a)),(-.07+.071*np.cos(a),.140,.071*np.sin(a)),(-.07+.066*np.cos(a),.112+.015*(i%3),.066*np.sin(a))],.0065,k=3,n=8,C=(1.14,1.12,1.08)) for i,a in enumerate(np.arange(11)*.571)];g=rnd(4);[b0(m,'gloss',.007,.0016,.0016,-.07+.045*np.sqrt(r)*np.cos(b),.198-.022*r,.045*np.sqrt(r)*np.sin(b),PAS[k%6] if k%2 else RED8,r=.0004,seg=1,ry=b*3) for k,(r,b) in enumerate(zip(g.rand(46),g.rand(46)*6.3))]
    [egg8(m,x,.026+y,z,(.70,.05,.06),.0215,None,i,1.3) for i,(x,z,y) in enumerate(((.06,.04,0),(.11,.055,0),(.085,-.005,0),(.13,.005,0),(.09,.03,.034)))];return m
def xorn8():   # a box of ornaments
    m=M();b0(m,'card',.34,.006,.24,0,.003,0,(.82,.72,.58));[b0(m,'card',.34,.075,.005,0,.0375,s*.1175,(.72,.10,.10),r=.001) for s in(-1,1)];[b0(m,'card',.005,.075,.24,s*.1675,.0375,0,(.72,.10,.10),r=.001) for s in(-1,1)];[b0(m,'card',.33,.05,.003,0,.030,z,(.95,.92,.86),r=.0005) for z in(-.038,.038)];[b0(m,'card',.003,.05,.23,x,.030,0,(.95,.92,.86),r=.0005) for x in(-.082,0,.082)]
    CC=[RED8,GO7,(.10,.36,.20),(.92,.92,.94),(.14,.32,.58),(.90,.60,.66)]
    for i in range(12):x=-.123+.082*(i%4);z=-.076+.076*(i//4);S(m,'gloss',.031,(x,.040,z),CC[(i*5+i//4)%6],n=22);cy(m,'brass',.008,.008,(x,.070,z),GO7,n=12);ring(m,'brass',.0055,.0009,(x,.082,z),GO7,rx=pi/2,n=16,q=5);i%3==0 and [S(m,'matte',.0026,(x+.0312*np.cos(a),.046,z+.0312*np.sin(a)),W_,n=6) for a in np.arange(10)*.628]
    return m
def xcrk8():
    m=M()
    for i,(C,ry,x,z,y) in enumerate(((RED8,.1,0,-.05,0),((.10,.34,.20),.0,0,.01,0),((.88,.68,.22),-.12,.0,.07,0),(RED8,.2,0,-.018,.040))):
        q=M();L(q,'card',[(.021,-.055),(.021,.055)],C=C,n=22,rz=pi/2);[L(q,'card',[(.021,0),(.009,.016),(.022,.050),(.026,.062)] if s>0 else [(.026,-.062),(.022,-.050),(.009,-.016),(.021,0)],c=(-s*.055,0,0),C=np.array(C)*1.0,n=22,rz=pi/2) for s in(-1,1)];[ring(q,'satnn',.0105,.0028,(0,0,0),GO7,n=16,q=6) for _ in()];[L(q,'brass',[(.0214,-.006),(.0214,.006)],c=(0,0,0),C=GO7,n=22,rz=pi/2)];o=M();fan8(o,'brass',star8(5,.012,.5),0,.001,GO7);q.merge(o,(0,.0212,0),rx=-pi/2);m.merge(q,(x,.0225+y,z),ry=ry)
    return m
# ---------------------------------------------------------------- Muslim
def moon8(R=1.,d=.36,k=.80,n=30):   # crescent outline
    a=np.linspace(.62,2*pi-.62,n);o=np.c_[R*np.cos(a),R*np.sin(a)];x=R*np.cos(.62);y=R*np.sin(.62);r=k*R;cx=x-np.sqrt(max(r*r-y*y,0))*1.0+0;cx=x+ (0) - np.sqrt(max(r*r-y*y,1e-6)) if 0 else x-(-1)*0-0;b0_=np.arctan2(y,x-d*R);b=np.linspace(2*pi-b0_,b0_,n)[1:-1];rr=np.hypot(x-d*R,y);return o,np.c_[d*R+rr*np.cos(b),rr*np.sin(b)]
def cres8(m,mat,R,z0,z1,C,c=(0,0,0),**k):
    o,i=moon8(R);n=len(o);i=np.vstack([o[-1:],i,o[:1]]);j=np.linspace(0,len(i)-1,n);i=np.stack([np.interp(j,np.arange(len(i)),i[:,q]) for q in(0,1)],1)[::-1];q=M();A=np.concatenate([o,i]);e=np.arange(n-1);F=np.concatenate([np.c_[e,e+1,e+1+n],np.c_[e,e+1+n,e+n]])
    for z,s in((z1,1),(z0,-1)):q.add(mat,np.c_[A,np.full(2*n,z)],F[:,::-1] if s<0 else F,A*2,C,np.tile([0,0,float(s)],(2*n,1)))
    for L_,s in((o,1),(i,-1)):
        P=np.concatenate([np.c_[L_,np.full(n,z0)],np.c_[L_,np.full(n,z1)]]);t=np.gradient(L_,axis=0);N=np.c_[t[:,1],-t[:,0]]*s;N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;Q=np.concatenate([np.c_[e,e+1,e+1+n],np.c_[e,e+1+n,e+n]]);q.add(mat,P,Q if s>0 else Q[:,::-1],P[:,[0,2]],C,np.tile(np.c_[N,np.zeros(n)],(2,1)))
    m.merge(q,c,**k)
def mmoo8():   # lights: a crescent and stars on a cord
    m=M();pts=swag8(1.8,.12,49,2);string8(m,pts,.0022,(.86,.80,.62))
    for i,j in enumerate(range(3,48,6)):
        x,y=pts[j][:2];T(m,'black',[(x,y,.012),(x,y-.05-.05*(i%2),.012)],.0014,n=4,C=(.86,.80,.62));yy=y-.05-.05*(i%2)
        if i%2:q=M();cres8(q,'brass',.052,-.004,.004,GO7);lits8(q,[(.047*np.cos(a),.047*np.sin(a),.007) for a in np.linspace(.9,5.4,12)],.0048);m.merge(q,(x,yy-.054,.014),rz=-.5)
        else:fan8(m,'brass',star8(8,.036,.62),.010,.018,GO7,(x,yy-.036,0));lits8(m,[(x+.030*np.cos(a),yy-.036+.030*np.sin(a),.021) for a in np.arange(8)*pi/4],.0045)
    return m
def mlan8(m,x,z,h,GL,C=GO7,y=0,n=6,ry=0):   # lantern with colored panes and a candle
    q=M();r=h*.24;a=np.arange(n)*2*pi/n;cyl(q,'brass',r*1.12,h*.05,(0,0,0),r*1.12,n,C,0,ry=0);cyl(q,'brass',r*.95,h*.03,(0,h*.05,0),r*.95,n,C,0)
    for i,t in enumerate(a):
        p,p2=(r*.80*np.cos(t),h*.08,r*.80*np.sin(t)),(r*np.cos(t),h*.56,r*np.sin(t));T(q,'brass',[p,p2],h*.010,n=6,C=C);t2=t+2*pi/n;b,b2=(r*.80*np.cos(t2),h*.08,r*.80*np.sin(t2)),(r*np.cos(t2),h*.56,r*np.sin(t2))
        for k in range(3):
            f=lambda s,v:tuple(np.array(p)*(1-s)*(1-v)+np.array(b)*s*(1-v)+np.array(p2)*(1-s)*v+np.array(b2)*s*v);v0,v1=.02+k*.327,.02+k*.327+.31;A=np.array([f(.06,v0),f(.94,v0),f(.94,v1),f(.06,v1)]);F=np.array([[0,1,2],[0,2,3]]);_two(q,'clear',A,F,np.zeros((4,2)),GL[(i+k)%len(GL)],off=.0012);T(q,'brass',[f(0,v1+.01),f(1,v1+.01)],h*.006,n=5,C=C)
    cyl(q,'brass',r*1.14,h*.035,(0,h*.56,0),r*1.14,n,C,0);cyl(q,'brass',r*1.04,h*.17,(0,h*.595,0),r*.42,n,C,0);L(q,'brass',[(r*.42,h*.765),(r*.36,h*.80),(r*.46,h*.83),(r*.30,h*.88),(r*.10,h*.92),(0,h*.93)],C=C,n=24);ring(q,'brass',h*.040,h*.006,(0,h*.965,0),C,rx=pi/2,n=22,q=6);can8(q,0,0,h*.055,h*.17,y=h*.08);m.merge(q,(x,y,z),ry=ry)
GLR=[(1.0,.30,.22),(.25,.55,.95),(1.0,.78,.22),(.30,.80,.48)]
def mla38():m=M();mlan8(m,-.13,.02,.24,GLR,ry=.2);mlan8(m,.02,-.05,.34,[(.25,.55,.95),(.95,.98,1)],ry=.1);mlan8(m,.15,.04,.18,[(1.0,.78,.22),(1.0,.45,.22)],ry=.4);return m
def dat8(m,x,y,z,ry,C=(.26,.11,.05)):q=M();S(q,'gloss',.0095,(0,.0085,0),C,n=10,sx=1.9);m.merge(q,(x,y,z),ry=ry)
def mdat8():
    m=M();tray7(m,.34,.22,(.96,.86,.62),'brass',.012);plate8(m,.082,W_,y=.006,c=(-.07,0),rim=GO7);g=rnd(3);[dat8(m,-.07+.042*np.sqrt(g.rand())*np.cos(b),.015+.012*(i%3),.042*np.sqrt(g.rand())*np.sin(b),b*2,np.array((.26,.11,.05))*(.8+.6*g.rand())) for i,b in enumerate(g.rand(18)*6.3)]
    for x,z in((.06,.045),(.115,-.035)):L(m,'clear',[(0,0),(.022,0),(.026,.004),(.029,.075),(.027,.075),(.022,.007),(0,.006)],c=(x,.006,z),C=(.95,.98,1),n=24);L(m,'gloss',[(0,.008),(.0215,.008),(.0255,.056),(0,.056)],c=(x,.006,z),C=(.88,.95,.98),n=22)
    return m
def mift8():   # a tray to end the day's fast
    m=M();L(m,'brass',[(0,.004),(.215,.004),(.225,.012),(.232,.026),(.236,.026),(.230,.008),(.215,0),(0,0)],C=(1.0,.82,.42),n=60);bowl8(m,0,-.02,.078,.056,W_,y=.005,fill=(.86,.42,.10),fm='gloss',lv=.78);[leaf(m,(.02*np.cos(a),.056,-.02+.02*np.sin(a)),a,.2,.016,.008,(.2,.46,.12),.2,'oval',3,.1,ns=2) for a in(0,1.3,2.6,4,5.2)];plate8(m,.056,W_,y=.005,c=(-.140,.03),rim=GO7);g=rnd(5);[dat8(m,-.14+.026*np.sqrt(g.rand())*np.cos(b),.014+.012*(i%2),.03+.026*np.sqrt(g.rand())*np.sin(b),b) for i,b in enumerate(g.rand(9)*6.3)]
    for k in range(3):q=M();u,v,F=grid(26,6);t=u*2*pi;R=.066*v;q.add('matte',np.stack([R*np.cos(t),.010*np.sqrt(np.clip(1-v**6,0,1))+.0015*np.sin(t*7+v*9),R*np.sin(t)],1),F[:,::-1],np.stack([u,v],1),np.outer(1-.35*np.clip(np.sin(t*5+v*13),0,1),(.92,.72,.44)));L(q,'matte',[(0,0),(.066,.001)],C=(.86,.66,.40),n=26) if 0 else None;m.merge(q,(.120,.006+.011*k,.085-.006*k),ry=k)
    [(L(m,'matte',[(0,0),(.012,.002),(.017,.013),(.012,.024),(0,.026)],c=(.13+.036*np.cos(a),.006,-.075+.034*np.sin(a)),C=(.56,.30,.10),n=16)) for a in np.arange(5)*1.2566];L(m,'clear',[(0,0),(.020,0),(.024,.004),(.027,.085),(.025,.085),(.021,.007),(0,.006)],c=(-.10,.005,-.115),C=(.95,.98,1),n=22);L(m,'gloss',[(0,.008),(.0205,.008),(.0240,.068),(0,.068)],c=(-.10,.005,-.115),C=(.72,.30,.12),n=22);b0(m,'cotton',.05,.006,.09,-.045,.010,.140,(.90,.94,.90),r=.002,ry=.3);T(m,'steel',[(-.048,.016,.10),(-.040,.016,.165)],.0024,n=7,C=SV7);return m
def mban8():   # moons, stars and lanterns of paper
    m=M();pts=swag8(1.8,.10,49,3);string8(m,pts,.0014,GO7,'cotton');CC=[(.12,.40,.32),GO7,(.95,.93,.86),(.10,.20,.40)]
    for i,j in enumerate(range(2,48,4)):
        x,y=pts[j][:2];T(m,'cotton',[(x,y,.012),(x,y-.03,.012)],.0008,n=4,C=GO7);C=CC[i%4]
        if i%3==0:cres8(m,'card',.044,.010,.013,C,(x,y-.074,0),rz=-.5)
        elif i%3==1:fan8(m,'card',star8(8,.040,.62),.010,.013,C,(x,y-.070,0));fan8(m,'card',star8(8,.022,.62),.013,.0142,CC[(i+1)%4],(x,y-.070,0))
        else:fan8(m,'card',[(0,.050),(.010,.040),(.028,.026),(.024,.018),(.020,-.024),(.026,-.032),(.018,-.040),(-.018,-.040),(-.026,-.032),(-.020,-.024),(-.024,.018),(-.028,.026),(-.010,.040)],.010,.013,C,(x,y-.080,0));fan8(m,'card',[(0,.014),(.011,0),(.009,-.020),(-.009,-.020),(-.011,0)],.013,.0140,CC[(i+1)%4],(x,y-.080,0))
    return m
def env8(m,x,y,z,C,D,ry=0,w=.085,h=.165,pat=0,rx=0):
    q=M();b0(q,'card',w,.0022,h,0,.0011,0,C,r=.0008);b0(q,'card',w,.0008,h*.30,0,.0026,-h*.35,np.array(C)*.86,r=.0002)
    if pat==0:o=M();fan8(o,'brass',star8(8,w*.24,.62),0,.0006,D);q.merge(o,(0,.0023,h*.12),rx=-pi/2)
    elif pat==1:o=M();cres8(o,'brass',w*.26,0,.0006,D);q.merge(o,(0,.0023,h*.12),rx=-pi/2)
    else:[ring(q,'brass',w*(.12+.10*k),.0007,(0,.0024,h*.10),D,n=26,q=5) for k in range(3)]
    m.merge(q,(x,y,z),ry=ry,rx=rx)
def menv8():m=M();[env8(m,-.02+.045*i,.0025*i,.0+.010*(i%2),[(.12,.40,.32),(.95,.92,.84),(.10,.20,.40),(.12,.40,.32)][i],GO7,-.45+.30*i,pat=i%2) for i in range(4)];return m
def mmaa8():   # date cookies and the wooden mould
    m=M();plate8(m,.135,(.16,.40,.52),rim=GO7);g=rnd(3)
    for i in range(9):a=i*2.4;r=.036*np.sqrt(i);q=M();L(q,'matte',[(0,0),(.024,0),(.0255,.006),(.020,.017),(.008,.021),(0,.021)],C=(.95,.82,.58),n=20);[T(q,'matte',[(.007*np.cos(t),.0212,.007*np.sin(t)),(.021*np.cos(t),.0162,.021*np.sin(t)),(.025*np.cos(t),.007,.025*np.sin(t))],.0016,n=5,C=(.88,.70,.44)) for t in np.arange(10)*.628];S(q,'matte',.003,(0,.022,0),(.86,.68,.42),n=8);m.merge(q,(r*np.cos(a),.008+.016*(i==0),r*np.sin(a)),ry=i)
    q=M();S(q,'oak',.034,(0,.014,0),(.66,.44,.24),n=26,sy=.45);T(q,'oak',[(0,.014,.03),(0,.010,.16)],.009,n=10,C=(.66,.44,.24));[T(q,'oak',[(0,.0295,0),(.022*np.cos(t),.0265,.022*np.sin(t))],.0014,n=5,C=(.40,.24,.12)) for t in np.arange(10)*.628];m.merge(q,(.19,.0,-.05),ry=.25);return m
def mswe8():
    m=M();tray7(m,.32,.22,(1.0,.84,.48),'brass',.016)
    for i in range(5):
        for j in range(3):x=-.118+.050*i;z=-.062+.055*j;o=M();fan8(o,'gloss',[(-.026,0),(0,-.021),(.026,0),(0,.021)],0,.016,(.80,.46,.14));m.merge(o,(x+.009*(j%2),.007,z),rx=-pi/2);S(m,'matte',.0065,(x+.009*(j%2),.024,z),(.42,.58,.18),n=8,sy=.5)
    [(L(m,'matte',[(0,0),(.018,0),(.019,.012),(.012,.017),(0,.012)],c=(.132,.007,-.07+.045*k),C=(.90,.62,.24),n=16),S(m,'matte',.008,(.132,.021,-.07+.045*k),(.42,.58,.18),n=9,sy=.6)) for k in range(4)];return m
def mbox8():   # boxes of food to share
    m=M();
    for i,(x,z,y,C) in enumerate(((-.12,-.04,0,(.12,.40,.32)),(.11,-.05,0,(.95,.90,.80)),(-.0,-.045,.092,(.12,.40,.32)))):b0(m,'card',.20,.085,.16,x,.0425+y,z,C,r=.003);b0(m,'card',.204,.020,.164,x,.080+y,z,np.array(C)*.88,r=.003);b0(m,'satnn',.206,.0215,.022,x,.0800+y,z,GO7,r=.001);b0(m,'satnn',.022,.0872,.1645,x,.0430+y,z,GO7,r=.001);o=M();fan8(o,'brass',star8(8,.024,.62),0,.001,GO7);m.merge(o,(x,.0912+y,z),rx=-pi/2)
    b0(m,'card',.20,.012,.15,.02,.006,.13,(.82,.68,.48),r=.002);[b0(m,'card',.20,.05,.004,.02,.025,.13+s*.073,(.82,.68,.48),r=.001) for s in(-1,1)];[b0(m,'card',.004,.05,.15,.02+s*.098,.025,.13,(.82,.68,.48),r=.001) for s in(-1,1)];S(m,'matte',.075,(-.02,.020,.13),(1.0,.90,.66),n=22,sy=.45,sx=.85);[S(m,'matte',.017,(-.03+.022*(i%3),.052,.115+.022*(i//3)),(.42,.22,.12),n=9) for i in range(6)];[leaf(m,(.08,.03,.10+.012*i),i*2,.8,.05,.03,(.30,.52,.16),.8,'split',4,.3,ns=3) for i in range(6)];[S(m,'gloss',.014,(.085,.030,.155+.02*i),(.82,.10,.06),n=12) for i in range(2)];return m
def mtea8():
    m=M();L(m,'brass',[(0,.004),(.175,.004),(.182,.014),(.186,.014),(.180,.002),(0,0)],C=(1.0,.82,.42),n=56);q=M();L(q,'brass',[(0,0),(.034,0),(.036,.006),(.030,.014),(.050,.045),(.054,.080),(.030,.120),(.024,.140),(.032,.158),(.026,.166),(.010,.192),(.008,.200),(.011,.208),(0,.214)],C=(1.0,.80,.38),n=36,sm=2);T(q,'brass',[(.046,.060,0),(.080,.080,0),(.090,.120,0),(.112,.150,0)],.0075,k=4,n=10,C=(1.0,.80,.38));T(q,'brass',[(-.026,.140,0),(-.072,.135,0),(-.082,.095,0),(-.050,.060,0)],.0050,k=4,n=8,C=(1.0,.80,.38));m.merge(q,(-.05,.005,-.03),ry=.6)
    for i,(x,z) in enumerate(((.05,.075),(.10,.02),(-.03,.10),(.085,-.07))):C=[GLR[0],GLR[1],GLR[2],GLR[3]][i];L(m,'clear',[(0,0),(.018,0),(.021,.004),(.019,.020),(.024,.060),(.0225,.060),(.0172,.020),(0,.007)],c=(x,.005,z),C=C,n=22);ring(m,'brass',.0236,.0010,(x,.0645,z),GO7,n=22,q=5);L(m,'gloss',[(0,.044),(.0205,.044)][::-1],c=(x,.005,z),C=(.60,.30,.06),n=20)
    return m
# ---------------------------------------------------------------- Hindu
def dya8(m,x,z,s=1.,C=(.68,.30,.14),y=0,ry=0,D=None):   # clay lamp
    q=M();u,v,F=grid(30,4);t=u*2*pi;R=.030*(1+.24*np.exp(-((t-pi/2)/.42)**2));r=np.interp(v,[0,.35,1],[.45,.8,1]);_two(q,'matte',np.stack([R*r*np.cos(t),.019*v,R*r*np.sin(t)*1.0],1),F[:,::-1],np.stack([u,v],1),C,off=.0012);L(q,'matte',[(.0140,0),(0,0)],C=C,n=20);L(q,'gloss',[(.0265,.0135),(0,.0135)],C=(.92,.70,.22),n=22);T(q,'cotton',[(0,.0135,0),(0,.0155,.020),(0,.0215,.0335)],.0014,n=5,C=(.9,.86,.76))
    if D:[S(q,'gloss',.0022,(.0290*np.cos(a),.0145,.0290*np.sin(a)),D[i%len(D)],n=6) for i,a in enumerate(np.linspace(pi/2+.7,2*pi+pi/2-.7,12))]
    flm8(q,0,.0215,.0335,.026/s**.3);m.merge(q,(x,y,z),ry=ry,k=s)
DYC=[(1,.95,.88),(.95,.70,.15),(.20,.62,.60),(.90,.30,.50)]
def hdiy8():m=M();[dya8(m,-.30+.10*i,.012*(-1)**i,1.,D=DYC,ry=.0) for i in range(7)];return m
def hdi28():
    m=M();L(m,'brass',[(0,.004),(.150,.004),(.158,.012),(.162,.012),(.155,.001),(0,0)],C=(1.0,.80,.38),n=50);[dya8(m,.100*np.cos(a),.100*np.sin(a),.95,D=DYC,y=.004,ry=-a+pi/2) for a in np.arange(6)*pi/3];g=rnd(3);[leaf(m,(.055*np.sqrt(g.rand())*np.cos(b),.006+.004*g.rand(),.055*np.sqrt(g.rand())*np.sin(b)),b,.35,.018,.012,[(.98,.55,.06),(.98,.78,.12)][i%2],.3,'heart',3,.2,mat='petal',ns=2) for i,b in enumerate(g.rand(70)*6.3)];return m
def mar8(m,c,C,r=.018,k=0,rx=0,ry=0):   # a marigold
    o=M();[leaf(o,(0,.0016*j,0),i*2*pi/n+j*.4,.15+.38*j,r*(1.05-.16*j),r*.62,np.array(C)*(.78+.10*j),.25,'heart',3,.2,mat='petal',ns=2) for j,n in enumerate((8,7,5,3)) for i in range(n)];m.merge(o,tuple(c),rx=rx,ry=ry)
ORM=(1.0,.46,.04);YLM=(1.0,.78,.08)
def ran8(flower=0):   # a pattern on the floor, of colored powder or petals
    m=M();R=.55;g=rnd(2);L_=[]
    def ringd(r0,r1,n,sh,C,z,ph=0):
        for i in range(n):
            a=i*2*pi/n+ph;t=np.linspace(0,1,9);w=(r1-r0)*sh*np.sin(pi*t**.8)**.9;P=np.concatenate([np.c_[r0+(r1-r0)*t,w],np.c_[r0+(r1-r0)*t,-w][::-1][1:-1]]);c,s=np.cos(a),np.sin(a);Q=np.c_[P[:,0]*c-P[:,1]*s,P[:,0]*s+P[:,1]*c];o=M();fan8(o,'matte',Q,z-.0006,z,C);m.merge(o,(0,0,0),rx=-pi/2)
    def disc(r,C,z):L(m,'matte',[(r,z),(0,z)],C=C,n=60)
    if not flower:
        disc(R,(.96,.95,.92),.0010);disc(R*.97,(.62,.10,.32),.0014);ringd(R*.62,R*.96,16,.22,(.98,.72,.12),.0022);ringd(R*.66,R*.90,16,.14,(.90,.22,.10),.0028);disc(R*.66,(.96,.95,.92),.0030);disc(R*.64,(.10,.46,.52),.0034);ringd(R*.30,R*.63,12,.24,(.98,.50,.08),.0042,.13);ringd(R*.34,R*.58,12,.15,(.99,.84,.24),.0048,.13);disc(R*.34,(.96,.95,.92),.0050);disc(R*.32,(.42,.14,.52),.0054);ringd(.02,R*.31,8,.26,(.92,.24,.48),.0062);ringd(.03,R*.26,8,.14,(1.0,.90,.84),.0068);disc(R*.07,(.98,.80,.16),.0072)
        [S(m,'matte',.0085,(R*1.03*np.cos(a),.004,R*1.03*np.sin(a)),(1.04,1.03,1.0),n=8,sy=.5) for a in np.arange(48)*2*pi/48]
        [dya8(m,R*.80*np.cos(a),R*.80*np.sin(a),1.1,y=.003,D=DYC,ry=-a+pi/2) for a in np.arange(8)*pi/4+pi/16]
    else:
        CC=[(1.0,.80,.10),(1.0,.46,.06),(.72,.10,.24),(1.10,1.08,1.0),(.46,.20,.52),(.30,.52,.16)]
        for k,(r0,r1,C) in enumerate(((.47,.55,ORM),(.38,.47,YLM),(.28,.38,(.72,.10,.24)),(.19,.28,(1.10,1.08,1.0)),(.09,.19,(.46,.20,.52)),(0,.09,YLM))):
            L(m,'matte',[(r1,.002),(r0,.002)] if r0 else [(r1,.002),(0,.002)],C=np.array(C)*.75,n=60);n=int(1500*(r1*r1-r0*r0)/.30*1.5)
            rr=np.sqrt(r0*r0+(r1*r1-r0*r0)*g.rand(n));aa=g.rand(n)*2*pi;[leaf(m,(x*np.cos(a),.004+.004*g.rand(),x*np.sin(a)),b,.25,.024,.017,np.array(C)*(.8+.35*g.rand()),.25,'heart',2,.2,mat='petal',ns=2) for x,a,b in zip(rr,aa,g.rand(n)*6.3)]
        [mar8(m,(.51*np.cos(a),.012,.51*np.sin(a)),YLM,.026) for a in np.arange(20)*2*pi/20];[mar8(m,(.23*np.cos(a),.012,.23*np.sin(a)),ORM,.024) for a in np.arange(10)*2*pi/10];mar8(m,(0,.014,0),ORM,.040)
    return m
def hmar8(w=1.1):   # marigold garland over a door
    m=M();pts=swag8(w,.13,33,2);[mar8(m,p+[0,0,.022],ORM if (i//2)%3 else YLM,.024,rx=pi/2-.3) for i,p in enumerate(pts)]
    for x in np.linspace(-w/2,w/2,5):
        n=16 if abs(x)>w/2-.01 else 6;y0=0 if abs(abs(x)-w/2)<.01 or abs(x)<.01 else -.13;[mar8(m,(x,y0-.034*(k+1),.022),YLM if k%3==2 else ORM,.022,rx=pi/2-.2) for k in range(n)];[leaf(m,(x,y0-.034*(n+1),.020),pi/2+s,-1.2,.085,.026,(.12,.32,.09),.2,'lance',4,.2,ns=2) for s in(-.7,0,.7)]
    return m
def hswe8():
    m=M();b0(m,'card',.30,.010,.22,0,.005,0,(.72,.10,.26),r=.002);[b0(m,'card',.30,.036,.005,0,.018,s*.1075,(.72,.10,.26),r=.001) for s in(-1,1)];[b0(m,'card',.005,.036,.22,s*.1475,.018,0,(.72,.10,.26),r=.001) for s in(-1,1)];[b0(m,'card',.292,.028,.002,0,.022,z,GO7,r=.0004) for z in(-.035,.035)]
    [S(m,'matte',.0185,(-.120+.040*i,.0275,-.070),(.98,.66,.14),n=16) for i in range(7)];[(lambda o:(fan8(o,'matte',[(-.026,0),(0,-.024),(.026,0),(0,.024)],0,.012,(1.02,1.0,.92)),fan8(o,'steel',[(-.017,0),(0,-.016),(.017,0),(0,.016)],.012,.0125,SV8),m.merge(o,(-.112+.056*i,.012,0),rx=-pi/2)))(M()) for i in range(5)];[(L(m,'matte',[(0,.010),(.019,.010),(.020,.022),(.012,.028),(0,.027)],c=(-.118+.0475*i,0,.070),C=(.74,.44,.20),n=18),S(m,'matte',.005,(-.118+.0475*i,.029,.070),(.46,.60,.20),n=8,sy=.6)) for i in range(6)];b0(m,'card',.306,.012,.226,.05,.006,.0,(.72,.10,.26),r=.002) if 0 else None;return m
def hsta8():   # paper lantern with tails, hangs
    m=M();T(m,'black',[(0,0,0),(0,-.30,0)],.0018,n=5,C=(.9,.8,.6));A=[(1.10,.52,.12),(1.05,.24,.34),(1.10,.82,.20)];h=.15;y=-.47;P=np.array([[1,0,1],[1,0,-1],[-1,0,-1],[-1,0,1],[1,1,0],[1,-1,0],[-1,1,0],[-1,-1,0],[0,1,1],[0,1,-1],[0,-1,1],[0,-1,-1]],float)*h
    from scipy.spatial import ConvexHull;H=ConvexHull(P);ce=P.mean(0);seen={}
    for f,e in zip(H.simplices,H.equations):
        k=tuple(np.round(e,3));q=P[f];n=e[:3];q=q if np.dot(np.cross(q[1]-q[0],q[2]-q[0]),n)>0 else q[::-1];C=A[0] if np.abs(n).max()>.9 else A[1] if n[0]*n[1]*n[2]>0 else A[2];m.add('shade',q+[0,y,0],np.array([[0,1,2]]),np.zeros((3,2)),C,np.tile(n,(3,1)))
    [T(m,'brass',[tuple(P[a]+[0,y,0]),tuple(P[b]+[0,y,0])],.0026,n=5,C=GO7) for a in range(12) for b in range(a) if np.linalg.norm(P[a]-P[b])<h*1.5];S(m,'glow',.03,(0,y,0),n=12)
    for i,(x,z) in enumerate(((1,1),(1,-1),(-1,-1),(-1,1))):u,v,F=grid(4,12);_two(m,'paper',np.stack([x*h*.5+(u-.5)*.05,y-h-.30*v,z*h*.5+.012*np.sin(v*9+i)],1),F,np.stack([u,v],1),A[i%3],off=.0006)
    return m
def hhol8():
    m=M();CC=[(.94,.14,.50),(1.0,.76,.06),(.14,.62,.30),(.16,.36,.86),(1.0,.42,.06),(.52,.16,.70)];L(m,'brass',[(0,.004),(.170,.004),(.178,.012),(.182,.012),(.175,.001),(0,0)],C=(1.0,.80,.38),n=50)
    for i,C in enumerate(CC):a=i*pi/3;x,z=.115*np.cos(a),.115*np.sin(a);bowl8(m,x,z,.044,.026,(1.0,.80,.38),'brass',y=.004);L(m,'matte',[(.041,.026),(.026,.042),(.008,.056),(0,.057)],c=(x,.004,z),C=C,n=24)
    bowl8(m,0,0,.044,.026,(1.0,.80,.38),'brass',y=.004,fill=(.96,.90,.80));g=rnd(2);[S(m,'matte',.0035,(.17*np.sqrt(r)*np.cos(b),.006,.17*np.sqrt(r)*np.sin(b)),CC[i%6],n=5,sy=.4) for i,(r,b) in enumerate(zip(g.rand(60),g.rand(60)*6.3))];return m
def hrak8():
    m=M();L(m,'brass',[(0,.004),(.125,.004),(.133,.012),(.137,.012),(.130,.001),(0,0)],C=(1.0,.80,.38),n=46)
    for i,(C,D) in enumerate((((.80,.08,.16),GO7),((.10,.42,.50),(1,.86,.4)),((.92,.50,.10),(.8,.1,.3)))):q=M();T(q,'satnn',[(-.095,.002,.010*np.sin(i)),(-.05,.003,-.006),(0,.004,0),(.05,.003,.006),(.095,.002,-.010)],.0024,k=4,n=6,C=C);[leaf(q,(0,.004+.001*j,0),k*2*pi/10+j*.3,.10+.2*j,.022-.007*j,.011,C if j%2==0 else D,.1,'heart',3,.1,mat='satnn',ns=2) for j in range(2) for k in range(10)];S(q,'gloss',.006,(0,.008,0),D,n=12,sy=.6);[S(q,'brass',.0035,(s*(.03+.012*j),.004,0),GO7,n=8) for s in(-1,1) for j in range(2)];m.merge(q,(.0,.005,-.062+.045*i),ry=.12*(i-1))
    dya8(m,-.075,.075,.7,y=.005,ry=.3);[S(m,'matte',.013,(.045+.026*(i%2),.017,.070+.022*(i//2)),(.98,.66,.14),n=12) for i in range(4)];return m
def hkit8():
    m=M()
    for i,(C,D,x,z,ry,y) in enumerate((((.92,.18,.14),(1,.84,.2),-.10,-.02,.3,.004),((.12,.44,.72),W_,.10,.03,-.25,.010),((.98,.72,.10),(.75,.12,.42),.0,-.05,.05,.018))):
        q=M();s=.24;b=M();fan8(b,'paper',[(0,s),(s*.98,0),(0,-s),(-s*.98,0)],0,.0010,C);[fan8(b,'paper',[(sd*s*.98,0),(sd*s*.35,s*.62),(sd*s*.35,-s*.62)],.0010,.0018,D) for sd in(-1,1)];o=M();fan8(o,'paper',star8(8,.06,.6),.0010,.0020,D);b.merge(o);T(b,'bamboo',[(0,-s,.003),(0,s,.003)],.0022,n=5);T(b,'bamboo',[(-s*.98,0,.003),(-s*.5,s*.22,.004),(0,s*.30,.004),(s*.5,s*.22,.004),(s*.98,0,.003)],.0020,k=3,n=5);fan8(b,'paper',[(-.045,-s-.05),(.045,-s-.05),(0,-s+.02)],0,.0012,D);q.merge(b,(0,0,0),rx=-pi/2);m.merge(q,(x,y,z),ry=ry)
    q=M();cy(q,'oak',.012,.30,(0,0,0),(.8,.6,.4),n=12);cy(q,'cotton',.038,.10,(0,.10,0),(.94,.30,.52),n=26);[cy(q,'oak',.050,.010,(0,y,0),(.8,.6,.4),n=26) for y in(.090,.200)];o=M();o.merge(q,(0,.050,-.15),rx=pi/2);m.merge(o,(.32,0,.10),ry=.6);return m
def hdan8():
    m=M();CC=[(.90,.12,.40),(1,.76,.12),(.10,.58,.52),(.96,.42,.08)]
    for i,(ry,x,z,y) in enumerate(((.35,0,0,.011),(-.45,.02,0,.032))):
        q=M();T(q,'gloss',[(-.21,0,0),(.21,0,0)],.0105,n=14,C=CC[i*2]);[T(q,'satnn',[(-.21+.021*k,.0112*np.cos(k*1.2),.0112*np.sin(k*1.2)),(-.21+.021*(k+1),.0112*np.cos((k+1)*1.2),.0112*np.sin((k+1)*1.2))],.0022,n=5,C=GO7) for k in range(20)];[(ring(q,'brass',.0118,.0016,(0,0,0),GO7) if 0 else [T(q,'cotton',[(s*.21,0,0),(s*(.225+.008*k),-.004,.006*(k-2)),(s*(.245+.004*k),-.009,.012*(k-2))],.0018,k=2,n=5,C=CC[(k+i)%4]) for k in range(5)]) for s in(-1,1)];m.merge(q,(x,y,z),ry=ry)
    return stand0(m)
# ---------------------------------------------------------------- East Asian new year and moon festivals
def rlan8(m,x,y,z,R=.13,C=(1.05,.10,.06),h=.75):   # round red lantern hanging below (x,y,z)
    u,v,F=grid(48,14);g=u*2*pi;t=(v-.5)*2;r=R*np.sqrt(np.clip(1-(t*.86)**2,0,1))*(1+.018*np.cos(g*16));_two(m,'shade',np.stack([x+r*np.cos(g),y-R*h*1.0-.03+t*R*h,z+r*np.sin(g)],1),F,np.stack([u,v],1),C,off=.001);S(m,'glow',R*.22,(x,y-R*h-.03,z),n=12);[cy(m,'brass',R*.54,.018,(x,yy,z),GO7,n=28) for yy in(y-.034,y-.03-2*R*h-.010)];ye=y-.04-2*R*h;T(m,'satnn',[(x,ye,z),(x,ye-.04,z)],.003,n=6,C=GO7);S(m,'brass',.010,(x,ye-.045,z),GO7,n=10);[T(m,'satnn',[(x+.006*np.cos(a),ye-.05,z+.006*np.sin(a)),(x+.013*np.cos(a),ye-.17,z+.013*np.sin(a))],.0018,n=4,C=(.95,.70,.16)) for a in np.arange(12)*.5236]
def alan8():m=M();b0(m,'gloss',.44,.022,.022,0,-.20,0,(.42,.06,.05),r=.004);T(m,'black',[(0,0,0),(0,-.19,0)],.0022,n=5,C=(.5,.1,.08));cy(m,'brass',.028,.010,(0,-.010,0),GO7,n=20);[(T(m,'black',[(x,-.205,0),(x,-.245,0)],.002,n=5,C=(.5,.1,.08)),rlan8(m,x,-.24,0)) for x in(-.19,.19)];return m
def aenv8():m=M();[env8(m,-.03+.040*i,.0025*i,.004*(i%2),(.80,.05,.05),GO7,-.5+.25*i,pat=2 if i%2 else 0) for i in range(5)];[cy(m,'brass',.014,.0024,(.15+.008*i,.0002+.002*i,.03+.015*(i%2)),(1.0,.76,.24),n=22) for i in range(4)];return m
def akum8():
    m=M();L(m,'gloss',[(0,0),(.12,0),(.16,.10),(.17,.24),(.165,.26),(.150,.26),(.150,.22),(0,.22)],C=(.72,.06,.05),n=40);ring(m,'brass',.168,.006,(0,.245,0),GO7,q=6);cy(m,'soil',.148,.006,(0,.222,0));T(m,'bark',[(0,.22,0),(.01,.40,0),(0,.60,.01)],.014,k=3,n=8,C=(.7,.6,.5));g=rnd(4);
    for i in range(420):
        a=g.rand()*6.3;t=g.rand();r=(.30*np.sin(pi*(.12+.80*t)))*np.sqrt(.35+.65*g.rand());leaf(m,(r*np.cos(a),.42+.62*t,r*np.sin(a)),a+g.randn()*.5,.3+g.randn()*.4,.075,.032,G[i%4],.4,'lance',3,.2,ns=2)
    for i in range(80):a=i*2.4;t=(i+.5)/80;r=.30*np.sin(pi*(.12+.80*t))*1.02;S(m,'gloss',.0175,(r*np.cos(a),.42+.62*t,r*np.sin(a)),(1.0,.50,.05),n=10,sy=1.15)
    [env8(m,.30*np.cos(a),.62+.12*(i%3),.30*np.sin(a),(.80,.05,.05),GO7,-a+pi/2,.045,.085,rx=pi/2) for i,a in enumerate(np.arange(6)*1.05)];bow8(m,'satnn',.12,(0,.17,.165),(.85,.08,.06),rx=pi/2);return m
def aplu8():
    m=jalm8.__globals__['M']();g=rnd(11);L(m,'gloss',[(0,0),(.045,0),(.052,.01),(.075,.12),(.070,.19),(.030,.25),(.026,.30),(.036,.325),(.030,.325),(.021,.30),(0,.28)],C=(.88,.92,.96),n=36,sm=3)
    for k,(a,l) in enumerate(((.4,.75),(2.6,.62),(4.6,.80))):
        p=np.array(curve([(0,.24,0),(.03*np.cos(a),.36,.03*np.sin(a)),(.16*np.cos(a),.36+l*.35,.16*np.sin(a)),(.12*np.cos(a+.5),.36+l*.62,.12*np.sin(a+.5)),(.26*np.cos(a+.3),.36+l,.26*np.sin(a+.3))],7));T(m,'oak',p,.0055,n=7,C=(.24,.16,.12));B_=[p[i] for i in range(8,len(p),2)]
        for j in range(5):s=p[10+4*j] if 10+4*j<len(p) else p[-1];e=s+np.array([.10*np.cos(a+j*2.2),.09+.04*g.rand(),.10*np.sin(a+j*2.2)]);T(m,'oak',[tuple(s),tuple(e)],.0026,n=5,C=(.24,.16,.12));B_+=[s+(e-s)*t for t in(.45,.75,1.)]
        for c in B_:o=M();[leaf(o,(0,0,0),i*1.2566,.5,.017,.017,(1.0,.34,.46),.2,'heart',3,.25,ns=2,mat='petal') for i in range(5)];S(o,'matte',.0032,(0,.003,0),(1.0,.82,.30),n=7);m.merge(o,tuple(c+g.randn(3)*.005),ry=g.rand()*6,rx=g.randn()*.9,rz=g.randn()*.9)
    return m
def dmp8(m,x,y,z,ry=0,C=(1.02,.97,.86)):   # a pleated dumpling
    q=M();u,v,F=grid(30,10);t=(u-.5)*2;h=np.sqrt(np.clip(1-t*t,0,1));X=t*.034;Y=h*(.024*np.sin(np.clip(v,0,1)*pi*.5)**.8);w=.017*h*np.cos(np.clip(v,0,1)*pi*.5);Y+=.004*(v>.99)*(1+.5*np.sin(u*60));[q.add('gloss',np.stack([X,Y,s*(w+.0016*np.sin(u*52)*(v>.5))+.006*t*t],1),F if s>0 else F[:,::-1],np.stack([u,v],1),C) for s in(-1,1)];m.merge(q,(x,y,z),ry=ry)
def adum8():
    m=M();L(m,'bamboo',[(0,.006),(.118,.006),(.118,0),(.128,0),(.128,.060),(.120,.060),(.120,.018),(0,.018)],C=(.90,.72,.46),n=50);[ring(m,'bamboo',.129,.003,(0,y,0),(.72,.52,.30),q=6) for y in(.010,.052)];[leaf(m,(0,.019,0),a,.02,.11,.09,(.46,.60,.26),.05,'heart',4,.03,ns=3) for a in np.arange(6)*1.05];[dmp8(m,.078*np.cos(a),.022,.078*np.sin(a),-a+pi/2) for a in np.arange(8)*pi/4];[dmp8(m,.028*np.cos(a),.022,.028*np.sin(a),-a+pi/2) for a in(0,2.1,4.2)];bowl8(m,.20,.02,.040,.020,(.16,.30,.50),'gloss',fill=(.16,.07,.04),fm='gloss');[T(m,'walnut',[(.19+.012*k,.006,-.12),(.235+.012*k,.006,.12)],.0030,n=6,C=(.5,.2,.14)) for k in(0,1)] if 0 else [T(m,'walnut',[(.262+.012*k,.004,-.10),(.255+.014*k,.004,.12)],.0030,n=6,C=(.5,.2,.14)) for k in(0,1)];return m
def acak8():
    m=M();plate8(m,.13,W_,rim=(.75,.08,.06));L(m,'gloss',[(0,.008),(.085,.008),(.092,.014),(.092,.046),(.086,.052),(0,.053)],C=(.60,.30,.12),n=44);[S(m,'gloss',.011,(.055*np.cos(a),.054,.055*np.sin(a)),(.50,.06,.05),n=12,sy=.6,sx=1.3) for a in np.arange(6)*1.047];[leaf(m,(0,.054,0),a,.06,.022,.013,(1.05,.96,.80),.05,'oval',3,.05,ns=2,mat='petal') for a in np.arange(8)*.785];return m
def atra8():   # round box of sweets, eight parts
    m=M();cyl(m,'gloss',.155,.040,(0,0,0),.155,8,(.66,.05,.05),0);cyl(m,'gloss',.148,.003,(0,.0385,0),.148,8,(.18,.03,.03),0);g=rnd(3);[T(m,'brass',[(.040*np.cos(a),.0425,.040*np.sin(a)),(.147*np.cos(a),.0425,.147*np.sin(a))],.0022,n=5,C=GO7) for a in np.arange(8)*pi/4];ring(m,'brass',.040,.0022,(0,.0425,0),GO7,q=5);CC=[(.92,.50,.10),(1.05,1.0,.90),(.30,.12,.06),(.86,.12,.10),(.50,.62,.24),(1.0,.80,.28),(.95,.60,.60),(.62,.40,.20)]
    for k in range(8):a=(k+.5)*pi/4;[S(m,'gloss',.0095,(r*np.cos(a+b),.050+.004*(i%2),r*np.sin(a+b)),np.array(CC[k])*(.85+.3*g.rand()),n=8,sx=[1,1.5,1.7][k%3],sy=.75) for i,(r,b) in enumerate(((.060,0),(.080,-.16),(.080,.16),(.100,-.22),(.100,.0),(.100,.22),(.122,-.24),(.122,-.08),(.122,.08),(.122,.24)))]
    [S(m,'matte',.0085,(.022*np.sqrt(i/9)*np.cos(i*2.4),.050,.022*np.sqrt(i/9)*np.sin(i*2.4)),(.72,.05,.05),n=8) for i in range(9)];return m
def mck8(m,x,y,z,C=(.78,.44,.16),k=0):   # a moon cake
    q=M();u,v,F=grid(64,3);t=u*2*pi;R=.031*(1+.055*np.abs(np.cos(t*6)));_two(q,'matte',np.stack([R*np.cos(t),.024*v,R*np.sin(t)],1),F[:,::-1],np.stack([u,v],1),C,off=.0004);P=np.stack([R[:64+1]*0+0 for _ in ()],1) if 0 else None;L(q,'matte',[(.0318,.0240),(0,.0240)],C=C,n=48);[T(q,'matte',[(.007*np.cos(a),.0245,.007*np.sin(a)),(.020*np.cos(a+.25),.0245,.020*np.sin(a+.25)),(.027*np.cos(a),.0245,.027*np.sin(a))],.0013,k=3,n=5,C=np.array(C)*1.25) for a in np.arange(8 if k else 6)*2*pi/(8 if k else 6)];ring(q,'matte',.007,.0014,(0,.0245,0),np.array(C)*1.25,n=18,q=5);m.merge(q,(x,y,z),ry=k)
def amoo8():
    m=M();b0(m,'card',.24,.010,.24,-.04,.005,0,(.10,.24,.36),r=.002);[b0(m,'card',.24,.045,.005,-.04,.0225,s*.1175,(.10,.24,.36),r=.001) for s in(-1,1)];[b0(m,'card',.005,.045,.24,-.04+s*.1175,.0225,0,(.10,.24,.36),r=.001) for s in(-1,1)];[b0(m,'satnn',.106,.006,.106,-.04+sx*.055,.013,sz*.055,(1.0,.80,.40),r=.002) for sx in(-1,1) for sz in(-1,1)];[mck8(m,-.04+sx*.055,.016,sz*.055,k=i%2) for i,(sx,sz) in enumerate(((-1,-1),(1,-1),(-1,1)))];plate8(m,.060,W_,c=(.165,.04),rim=(.12,.30,.50));o=M();a=np.linspace(0,pi/2*3,1);mck8(m,.165,.008,.04);L(m,'gloss',[(0,0),(.022,0),(.034,.024),(.036,.036),(.034,.036),(.030,.024),(0,.006)],c=(.16,0,-.075),C=W_,n=26);L(m,'gloss',[(.032,.030),(0,.030)],c=(.16,0,-.075),C=(.56,.36,.10),n=22);return m
def arab8():   # rabbit lantern on wheels
    m=M();W=(1.08,1.05,1.0);PK=(1.05,.62,.68);S(m,'shade',.115,(0,.155,-.02),W,n=26,sy=.88,sx=.85);S(m,'shade',.072,(0,.275,.085),W,n=22);[S(m,'shade',.022,(s*.034,.385,.055),W,n=16,sy=3.0) for s in(-1,1)];[S(m,'paper',.012,(s*.034,.385,.072),PK,n=12,sy=3.8) for s in(-1,1)];S(m,'shade',.030,(0,.165,-.135),W,n=14);[S(m,'gloss',.0085,(s*.030,.290,.150),(.70,.06,.08),n=10) for s in(-1,1)];S(m,'gloss',.0075,(0,.270,.157),PK,n=10);S(m,'glow',.03,(0,.155,-.02),n=10);S(m,'glow',.016,(0,.275,.085),n=8);[ring(m,'bamboo',r,.0018,(0,.155,z),(.86,.66,.42),rx=pi/2,n=28,q=5) for r,z in((.099,-.02),(.090,.035),(.090,-.075))];b0(m,'pine',.15,.012,.22,0,.048,-.01,(.76,.12,.10),r=.003);[cy(m,'pine',.028,.012,(s*.082-.006,.028,z),(.96,.78,.30),rz=-pi/2,n=22) for s in(-1,1) for z in(-.075,.065)];T(m,'satnn',[(0,.055,.10),(0,.03,.22),(.03,.004,.33),(.10,.004,.36)],.0026,k=4,n=6,C=(.80,.10,.10));bow8(m,'satnn',.07,(0,.212,.120),(.80,.10,.10),rx=pi/2);return m
def apom8():
    m=M();plate8(m,.17,(.16,.34,.42),rim=GO7);PL=(.82,.80,.26);f=lambda x,y,z,ry=0:(L(m,'plas',[(0,0),(.045,.004),(.072,.045),(.066,.095),(.036,.135),(.012,.150),(0,.150)],c=(x,y,z),C=PL,n=28,sm=3),T(m,'leafm',[(x,y+.148,z),(x+.004,y+.165,z)],.003,n=6,C=(.35,.30,.16)),leaf(m,(x,y+.158,z),ry,.3,.075,.036,(.14,.36,.10),.5,'oval',5,.2,ns=3));f(-.075,.008,.03);f(.075,.008,.03,2.);f(0,.008,-.085,4.);f(0,.120,-.005,1.);return m
def azon8():   # rice in leaves, tied
    m=M();plate8(m,.14,W_,rim=(.30,.48,.24));
    for i,(x,z,y) in enumerate(((-.055,.035,0),(.055,.035,0),(0,-.055,0),(0,.010,.055))):
        q=M();a=.046;V=np.array([[a,0,-a*.7],[-a,0,-a*.7],[0,0,a],[0,a*1.45,0]]);F=np.array([[0,2,3],[2,1,3],[1,0,3],[0,1,2]]);ce=V.mean(0)
        for f in F:A,B_,D=V[f];n=np.cross(B_-A,D-A);s=1 if n@(A-ce)>0 else -1;n=n/np.linalg.norm(n)*s;u,v,G_=grid(6,6);w=u*(1-v);P=A+np.outer(w,B_-A)+np.outer(v,D-A);b=(1-w-v)*w*v*27;P=P+np.outer(b*.010,n);C=np.outer(.80+.28*np.sin((w-v*.3)*46)*.5+.1,(.26,.40,.14));q.add('leafm',P,G_ if s>0 else G_[:,::-1],np.stack([u,v],1),C)
        [T(q,'jute',[(.040*np.cos(t),y_,.036*np.sin(t)) for t in np.linspace(0,2*pi,4+1)],.0016,n=5,C=(1.0,.94,.80)) for y_ in(.016,.030)];T(q,'jute',[(0,a*1.4,0),(.012,a*1.7,.006),(.03,a*1.5,.02)],.0013,k=3,n=5,C=(1.0,.94,.80));m.merge(q,(x,.008+y,z),ry=i*1.4)
    return m
def ason8():
    m=M();plate8(m,.125,(.30,.22,.18),mat='gloss');[leaf(m,(.02*np.cos(a),.009,.02*np.sin(a)),a,.03,.09,.012,(.10,.26,.08),.05,'lance',3,.05,ns=2) for a in np.arange(12)*.5236];CC=[(1.08,1.05,.98),(.98,.70,.76),(.56,.68,.40),(.96,.84,.46)]
    for i in range(14):a=i*2.4;r=.026*np.sqrt(i)*.98;q=M();u,v,F=grid(22,12);t=u*2*pi;R=np.sin(pi*v);q.add('gloss',np.stack([.025*R*np.cos(t),.0125*(-np.cos(pi*v))*(1.0)+.0125+.004*R*np.cos(t)**2,.0145*R*np.sin(t)],1),F[:,::-1],np.stack([u,v],1),CC[i%4]);T(q,'gloss',[(-.022,.018,0),(0,.0265,0),(.022,.018,0)],.0022,k=3,n=6,C=np.array(CC[i%4])*.96);m.merge(q,(r*np.cos(a),.010+(.016 if i<3 else 0),r*np.sin(a)),ry=i*1.3)
    return m
def akoi8():   # carp streamers on a pole
    m=M();cyl(m,'bamboo',.035,4.2,(0,0,0),.022,14,(.92,.84,.62),0);S(m,'brass',.05,(0,4.24,0),GO7,n=16);[T(m,'brass',[(0,4.10,0),(.16*np.cos(a),4.10+.16*np.sin(a),0)],.006,n=5,C=GO7) for a in np.arange(8)*pi/4];L(m,'stone',[(0,0),(.22,0),(.20,.12),(0,.12)],C=(.9,.9,.88),n=20)
    for k,(y,l,r,C) in enumerate(((3.72,1.75,.20,(.09,.09,.12)),(3.10,1.45,.17,(.80,.08,.08)),(2.58,1.10,.13,(.12,.32,.66)))):
        u,v,F=grid(28,40);a=u*2*pi;x=v;R=r*np.interp(v,[0,.05,.35,.80,.86,1],[.92,1,.96,.45,.42,.75]);sq=np.interp(v,[0,.80,.86,1],[1,.8,.35,.10]);yy=.10*np.sin(v*5.5+k)*v-.28*l*v**1.6;P=np.stack([.10+l*v,y+yy+R*np.sin(a),R*np.cos(a)*sq],1);sc=np.sin(a*8+np.floor(v*26)%2*pi)*np.sin(v*26*pi)>.25;W=np.array([(1.08,1.06,1.0)]);C_=np.where(((np.sin(a)<-.55)|(v<.10)|(sc&(v>.18)&(v<.80)))[:,None],W,np.array([C]));_two(m,'linen',P,F,np.stack([u,v*3],1),C_,off=.003)
        [(S(m,'linen',r*.26,(.10+l*.085,y+.05*r+.01,s*r*.95),(1.08,1.06,1.0),n=16,sx=1.,sy=1.) if 0 else fan8(m,'linen',[(r*.26*np.cos(t),r*.26*np.sin(t)) for t in np.linspace(0,2*pi,17)[:-1]],(r*.985 if s>0 else -r*.985-.004),(r*.985+.004 if s>0 else -r*.985),(1.08,1.06,1.0),(.10+l*.095,y+.02,0)),fan8(m,'linen',[(r*.13*np.cos(t),r*.13*np.sin(t)) for t in np.linspace(0,2*pi,17)[:-1]],(r*.985+.004 if s>0 else -r*.985-.008),(r*.985+.008 if s>0 else -r*.985-.004),(.06,.06,.07),(.10+l*.095,y+.02,0))) for s in(-1,1)];ring(m,'bamboo',r*.92,.008,(.10,y,0),(.9,.8,.6),n=26,q=5,) if 0 else T(m,'bamboo',[(.10,y+r*.92*np.sin(t),r*.92*np.cos(t)) for t in np.linspace(0,2*pi,27)],.006,n=5);[T(m,'cotton',[(0,y+.02,0),(.10,y+s*r*.9,0)],.003,n=4,C=(.9,.9,.86)) for s in(-1,1)]
    return m
def atan8():   # bamboo hung with paper wishes
    m=M();L(m,'gloss',[(0,0),(.10,0),(.13,.12),(.125,.26),(.118,.26),(.112,.24),(0,.24)],C=(.14,.24,.40),n=36);g=rnd(6);CC=[(.96,.60,.66),(.99,.86,.40),(.52,.76,.90),(.62,.82,.54),(.98,.98,.95),(.76,.62,.88)]
    for k in range(3):
        a=k*2.1;p=np.array(curve([(.03*np.cos(a),.2,.03*np.sin(a)),(.06*np.cos(a),.9,.06*np.sin(a)),(.20*np.cos(a),1.55-.12*k,.20*np.sin(a)),(.42*np.cos(a),1.80-.15*k,.42*np.sin(a))],8));T(m,'bamboo',p,.0095,n=8,C=(.42,.60,.22));[ring(m,'bamboo',.0105,.0018,tuple(p[i]),(.55,.68,.30),n=14,q=5) for i in range(3,24,4)]
        for i in range(8,len(p),2):
            b=a+i*2.4;e=p[i]+np.array([.20*np.cos(b),.09,.20*np.sin(b)]);T(m,'bamboo',[tuple(p[i]),tuple(e)],.0026,n=5,C=(.42,.60,.22));[leaf(m,tuple(p[i]+(e-p[i])*t),b+s,-.1,.12,.017,(.24,.46,.12),.7,'lance',4,.2,ns=2) for t in(.5,.8,1.) for s in(-.7,.7)]
            if i%4==0:c=e;T(m,'cotton',[tuple(c),(c[0],c[1]-.05,c[2])],.0008,n=4,C=(.9,.9,.9));q=M();b0(q,'paper',.036,.13,.0012,0,-.115,0,CC[(i//4+k)%6],r=.0004);m.merge(q,tuple(c),ry=b)
            elif i%6==0:c=e;q=M();[(lambda o:(fan8(o,'paper',star8(5,.028,.5),0,.0012,CC[(i+k)%6]),q.merge(o,(0,-.05,0))))(M())];m.merge(q,tuple(c),ry=b)
    return m
# ---------------------------------------------------------------- Persian new year
def nsab8():
    m=M();L(m,'gloss',[(0,.002),(.095,0),(.105,.016),(.100,.018),(.090,.008),(0,.008)],C=(.10,.42,.52),n=40);g=rnd(3);[leaf(m,(.078*np.sqrt(r)*np.cos(b),.010,.078*np.sqrt(r)*np.sin(b)),b+g.randn(),1.42,.10+.03*g.rand(),.0045,np.array((.32,.62,.14))*(.8+.45*g.rand()),.35,'grass',3,.1,ns=1) for r,b in zip(g.rand(520),g.rand(520)*6.3)];ring(m,'satnn',.081,.0085,(0,.052,0),(.82,.10,.14),q=7);bow8(m,'satnn',.075,(0,.052,.090),(.82,.10,.14),rx=pi/2);return m
def nhya8():
    m=M();L(m,'gloss',[(0,0),(.045,0),(.060,.08),(.063,.085),(.058,.088),(.054,.078),(0,.078)],C=(.94,.92,.86),n=28);g=rnd(2)
    for k,(x,z,h,C) in enumerate(((-.018,.01,.24,(.48,.42,.90)),(.022,.012,.21,(.96,.56,.74)),(.0,-.02,.27,(.60,.50,.94)))):T(m,'leafm',[(x,.07,z),(x,h,z)],.0055,n=8,C=(.40,.60,.22));[leaf(m,(x,.075,z),a+k,1.25,.16,.020,(.18,.42,.12),.45,'blade',5,.4,ns=2) for a in(0,1.6,3.1,4.7)];[(lambda o:([leaf(o,(0,0,0),j*1.047,.35,.014,.0065,np.array(C)*(.85+.3*g.rand()),.7,'lance',3,.2,mat='petal',ns=2) for j in range(6)],m.merge(o,(x+.012*np.cos(i*2.4),h-.10+.0032*i,z+.012*np.sin(i*2.4)),rz=-1.15,ry=-i*2.4)))(M()) for i in range(34)]
    return m
def nhaf8():   # the spring table: seven things and what goes with them
    m=M();u,v,F=grid(30,20);X=(u-.5)*.96;Z=(v-.5)*.62;_two(m,'brokd',np.stack([X,.004+.0012*np.sin(u*30+v*19),Z],1),F[:,::-1],np.stack([X,Z],1),(.10,.34,.40),off=.001);[b0(m,'satnn',.96,.0030,.016,0,.0052,s*.295,GO7,r=.0008) for s in(-1,1)];y=.006
    q=nsab8();m.merge(q,(-.24,y,-.12),k=1.);q=nhya8();m.merge(q,(.34,y,-.17),k=.95)
    bl=lambda x,z,f,mt='matte',C=(.94,.92,.88):bowl8(m,x,z,.052,.030,C,'gloss',y=y,fill=f,fm=mt)
    bl(.05,.17,(.50,.08,.08));bl(.20,.18,(.72,.46,.22),'gloss');bl(-.10,.19,(.70,.60,.44));[S(m,'matte',.013,(-.10+.022*np.cos(a),y+.036,.19+.022*np.sin(a)),(.52,.30,.14),n=10,sy=1.4) for a in np.arange(6)*1.05]
    [S(m,'gloss',.017,(-.27+.036*(i%3),y+.017+.026*(i==4),.16+.036*(i//3)),(1.02,.98,.92),n=14,sy=.9) or T(m,'matte',[(-.27+.036*(i%3),y+.032+.026*(i==4),.16+.036*(i//3)),(-.268+.036*(i%3),y+.055+.026*(i==4),.16+.036*(i//3))],.0030,n=6,C=(.96,.90,.80)) for i in range(5)];[appl8(m,x,y,z,.034,(.74,.07,.06)) for x,z in((-.01,-.15),(.065,-.13),(.03,-.075))]
    L(m,'clear',[(0,0),(.026,0),(.030,.05),(.014,.09),(.013,.12),(.017,.125),(.012,.125),(.010,.09),(0,.01)],c=(-.38,y,.02),C=(.92,.96,.9),n=22);L(m,'gloss',[(0,.006),(.024,.006),(.0275,.05),(.018,.075),(0,.075)],c=(-.38,y,.02),C=(.60,.16,.08),n=20);[cy(m,'brass',.013,.0024,(.33+.014*(i%4),y+.002*(i//4),.07+.020*(i%3)),(1.0,.76,.24),n=20) for i in range(11)]
    q=M();ring(q,'steel',.075,.0055,(0,0,0),SV8,rx=pi/2,n=40);cy(q,'mirror',.073,.003,(0,0,-.003),rx=pi/2,n=40);T(q,'steel',[(0,-.05,-.01),(0,-.080,-.055)],.004,n=6,C=SV8);m.merge(q,(.17,y+.082,-.21),rx=-.16);[(L(m,'steel',[(0,0),(.028,0),(.026,.006),(.009,.014),(.008,.05),(.014,.058),(.011,.066),(0,.06)],c=(x,y,-.20),C=SV8,n=22),can8(m,x,-.20,.0085,.12,(1.05,1.02,.94),y+.060)) for x in(.055,.285)];[egg8(m,-.075+.045*i,y+.022,.075,[(.90,.40,.30),(.30,.60,.72),(.96,.76,.24)][i],.0175,W_,i,1.2,i) for i in range(3)];return m
# ---------------------------------------------------------------- Kwanzaa
def kkin8():
    m=M();P=[(-.20,0),(.20,0),(.20,.022),(.165,.040),(.12,.064),(.075,.088),(.035,.112),(-.035,.112),(-.075,.088),(-.12,.064),(-.165,.040),(-.20,.022)];o=M();fan8(o,'walnut',P,-.028,.028,(.70,.44,.26));m.merge(o);[b0(m,'oak',.018,.018,.003,x,.016,.0285,(.86,.62,.34),r=.001,rz=0) for x in np.linspace(-.17,.17,9)]
    for i,C in zip(range(-3,4),((.76,.06,.06),(.76,.06,.06),(.76,.06,.06),(.06,.06,.06),(.08,.40,.18),(.08,.40,.18),(.08,.40,.18))):x=.054*i;y=float(np.interp(abs(x),[0,.035,.075,.12,.165,.2],[.112,.112,.088,.064,.040,.022]));cy(m,'brass',.0125,.010,(x,y,0),GO7,n=16);can8(m,x,0,.0085,.115,C,y+.006)
    return m
def kset8():   # mat, cup, corn and fruit
    m=M();u,v,F=grid(46,28);i,j=(u*45.99).astype(int),(v*27.99).astype(int);C=np.where(((i//4+j//3)%3==0)[:,None],np.array([(.80,.10,.08)]),np.where(((i//4+j//3)%3==1)[:,None],np.array([(.94,.80,.50)]),np.array([(.10,.34,.16)])));m.add('rattan',np.stack([(u-.5)*.52,.004+.0012*np.sin(u*140)*np.sin(v*90),(v-.5)*.36],1),F[:,::-1],np.stack([u*1.2,v*.8],1),C);b0(m,'rattan',.52,.003,.36,0,.0015,0,(.9,.76,.5),r=.001);cup8(m,-.16,-.06,.17,.044,'oak',(.62,.40,.22),y=.005,band=(.86,.62,.34),liq=(.40,.05,.10));bowl8(m,.12,-.05,.105,.055,(.56,.34,.18),'oak',y=.005)
    appl8(m,.075,.045,-.06,.034);appl8(m,.16,.045,-.075,.034,(.60,.70,.16));S(m,'plas',.035,(.125,.078,-.015),(.95,.50,.08),n=18);[T(m,'plas',[(.05+.01*k,.080,-.02+.012*k),(.10+.008*k,.098,.030+.004*k),(.165,.084,.022+.008*k)],.013,k=3,n=10,C=(.98,.80,.16)) for k in range(3)];[S(m,'gloss',.011,(.16+.012*np.cos(q*2.4),.085-.004*(q%4),-.03+.012*np.sin(q*2.4)),(.34,.12,.36),n=8) for q in range(10)]
    for k,(x,z,ry) in enumerate(((-.05,.115,.10),(.08,.125,-.08))):
        q=M();n=14;[S(q,'gloss',.0072,(-.075+.0125*a,.019+.0165*np.interp(a,[0,9,13],[1,.9,.45])*np.sin(b),.0165*np.interp(a,[0,9,13],[1,.9,.45])*np.cos(b)),[(.96,.70,.14),(.72,.22,.08),(.98,.84,.36),(.40,.10,.12)][(a*3+int(b*5)*k)%4 if k else (a+int(b*3))%2*2],n=6) for a in range(n) for b in np.arange(9)*.698];[leaf(q,(-.075,.018,0),pi+s,.1+.12*abs(s),.12,.045,(.86,.74,.42),.3,'lance',5,.3,ns=3,mat='paper') for s in(-.5,-.2,.15,.45)];m.merge(q,(x,.005,z),ry=ry)
    return m
# ---------------------------------------------------------------- Día de los Muertos: a family's table of memory
def frm8(m,x,y,z,w,h,C,pic,ry=0,mat='oak'):
    q=M();t=.012;[b0(q,mat,w+2*t,t,.012,0,s*(h/2+t/2),0,C,r=.002) for s in(-1,1)];[b0(q,mat,t,h,.012,s*(w/2+t/2),0,0,C,r=.002) for s in(-1,1)];b0(q,'card',w,h,.003,0,0,0,(.86,.78,.64),r=.0004)
    if pic==0:S(q,'card',w*.17,(0,h*.12,.0022),(.42,.34,.26),n=16,sy=1.2,) ;S(q,'card',w*.36,(0,-h*.42,.0018),(.30,.24,.20),n=16,sy=.62);[m_ for m_ in ()]
    elif pic==1:[(S(q,'card',w*.12,(s*w*.17,h*.10+s*.004,.0022),(.42,.34,.26),n=14,sy=1.2),S(q,'card',w*.22,(s*w*.17,-h*.36,.0018),((.30,.24,.20) if s<0 else (.62,.54,.44)),n=14,sy=.8)) for s in(-1,1)]
    else:b0(q,'card',w*.8,h*.30,.001,0,h*.0-.01,.002,(.62,.52,.40),r=.0002);b0(q,'card',w*.14,h*.18,.001,0,-h*.06-.01,.0028,(.34,.26,.20),r=.0002);o=M();fan8(o,'card',[(-w*.45,0),(w*.45,0),(0,h*.24)],0,.001,(.40,.30,.24));q.merge(o,(0,h*.14,.002))
    T(q,mat,[(0,0,-.004),(0,-h*.5,-.06)],.004,n=5,C=C);o=M()
    for k,l in q.p.items():
        for P,F,U,D,N in l:P=np.array(P,float);bad=(P[:,2]>.010);P[:,2]=np.where(k=='card',np.minimum(P[:,2],.0045),P[:,2]);o.add(k,P,F,U,D,N)
    m.merge(o,(x,y+h/2+t,z),ry=ry,rx=-.12)
def utab8():
    m=M();g=rnd(4);CL=[(.62,.10,.42),(.96,.50,.08),(.10,.46,.52)]
    for k,(w,h,d,z) in enumerate(((1.10,.40,.62,.0),(1.0,.62,.40,-.11),(.90,.84,.20,-.21))):
        b0(m,'pine',w-.02,h-.01,d-.02,0,h/2-.005,z,(.6,.45,.3),r=.002);u,v,F=grid(2,2);b0(m,'cotton',w+.008,.006,d+.008,0,h,z,CL[k],r=.002);u,v,F=grid(70,5);dr=.22 if k else .34;zz=z+d/2;_two(m,'cotton',np.stack([(u-.5)*(w+.012),h+.001-dr*v,zz+.008+.006*np.sin(u*46)*v],1),F,np.stack([u*1.1,v*.3],1),CL[k],off=.001);[fan8(m,'cotton',[(-.026,0),(.026,0),(.018,-.026),(0,-.036),(-.018,-.026)],zz+.012+.004*np.sin((i+.5)/21*46),zz+.0135+.004*np.sin((i+.5)/21*46),(1.08,1.02,.94),((i+.5-10.5)/21*w,h-.0,0)) for i in range(21)]
        for s in(-1,1):u,v,F=grid(20,4);_two(m,'cotton',np.stack([np.full(len(u),s*(w/2+.006))+s*.005*np.sin(u*20)*v,h-dr*v,z+(u-.5)*d],1),F,np.stack([u*.6,v*.3],1),CL[k],off=.001)
    frm8(m,0,.846,-.21,.13,.17,GO7,0,mat='brass');frm8(m,-.20,.846,-.20,.11,.09,(.45,.28,.16),1,.15);frm8(m,.21,.846,-.20,.10,.13,(.92,.90,.86),0,-.15);frm8(m,-.02,.626,-.015,.15,.11,(.45,.28,.16),2)
    [can8(m,x,z,.022,h,(1.05,1.0,.90),y) for x,z,y,h in((-.34,-.20,.846,.12),(.35,-.20,.846,.10),(-.40,-.02,.626,.09),(.40,-.02,.626,.11),(-.22,.17,.406,.06),(.24,.18,.406,.07))]
    [mar8(m,(x,y+.012,z),ORM if g.rand()<.7 else YLM,.030,rx=.3*g.randn(),ry=g.rand()*6) for y,z,xs in((.846,-.13,np.linspace(-.42,.42,15)),(.626,.06,np.linspace(-.47,.47,17)),(.406,.28,np.linspace(-.52,.52,19))) for x in xs]
    for x,z,r in((-.02,.17,0),(.11,.20,.5)):q=M();L(q,'matte',[(0,0),(.060,0),(.068,.016),(.055,.038),(.022,.048),(0,.048)],C=(.78,.46,.18),n=28,sm=2);[T(q,'matte',[(.060*np.cos(a),.022,.060*np.sin(a)),(.034*np.cos(a),.048,.034*np.sin(a)),(0,.056,0)],.0085,k=3,n=8,C=(.84,.54,.24)) for a in np.arange(4)*pi/2];S(q,'matte',.014,(0,.062,0),(.84,.54,.24),n=12);gg=rnd(2);[S(q,'matte',.0014,(.05*np.sqrt(t)*np.cos(b),.052-.02*t,.05*np.sqrt(t)*np.sin(b)),W_,n=4) for t,b in zip(gg.rand(50),gg.rand(50)*6.3)];m.merge(q,(x,.406,z),ry=r)
    L(m,'clear',[(0,0),(.026,0),(.030,.10),(.028,.10),(.024,.006),(0,.005)],c=(-.38,.406,.18),C=(.95,.98,1),n=20);L(m,'gloss',[(0,.006),(.0235,.006),(.0270,.075),(0,.075)],c=(-.38,.406,.18),C=(.86,.94,.98),n=18);L(m,'gloss',[(0,0),(.030,0),(.036,.05),(.036,.075),(.033,.075),(.032,.05),(0,.01)],c=(.38,.406,.17),C=(.70,.32,.16),n=24);[S(m,'plas',.030,(x,y+.028,z),(.95,.52,.08),n=14) for x,y,z in((.23,.626,-.02),(.29,.626,-.01),(-.23,.626,-.01))];return m
def uban8():   # cut paper
    m=M();w=1.8;pts=swag8(w,.05,31,1);string8(m,pts,.0014,(.95,.92,.86),'cotton');CC=[(.86,.10,.46),(.98,.52,.08),(.10,.52,.56),(.46,.16,.58),(.98,.78,.12),(.20,.56,.26)]
    from shapely.geometry import Polygon,Point,box as bx_
    from shapely.ops import triangulate,unary_union
    s=box8_paper()
    for i in range(6):
        x=-w/2+.15+.30*i;y=float(np.interp(x,pts[:,0],pts[:,1]));P,F=s;o=np.c_[P[:,0]+x,P[:,1]+y,.010+.008*np.sin(P[:,0]*18+i)*(-P[:,1]/.2)];_two(m,'paper',o,F,P*2,CC[i],off=.0005)
    return m
def box8_paper(w=.27,h=.21):
    from shapely.geometry import Polygon,Point,box as bx_
    from shapely.ops import unary_union
    from shapely import affinity as af
    B0=Polygon([(-w/2,0),(w/2,0)]+[(w/2-w*(k+.0)/9,-h-(.012 if k%2 else 0)) for k in range(10)])
    H=[];pet=Polygon([(0.010,0),(.022,.009),(.040,.010),(.052,0),(.040,-.010),(.022,-.009)]);[H.append(af.translate(af.rotate(pet,a,origin=(0,0)),0,-.10)) for a in range(0,360,45)];[H.append(af.translate(Point(0,0).buffer(.006,8),sx*x,y)) for sx in(-1,1) for x,y in((.095,-.04),(.095,-.17),(.115,-.105),(.060,-.030),(.060,-.178),(.020,-.022),(.020,-.186))];[H.append(af.translate(Polygon([(-.009,0),(0,.012),(.009,0),(0,-.012)]),sx*x,y)) for sx in(-1,1) for x,y in((.080,-.075),(.080,-.135),(.118,-.065),(.118,-.145))]
    g=B0.difference(unary_union(H));import mapbox_earcut as E
    r=[np.array(g.exterior.coords)[:-1]]+[np.array(q.coords)[:-1] for q in g.interiors];V=np.concatenate(r);e=np.cumsum([len(q) for q in r]);F=E.triangulate_float64(V,e.astype(np.uint32)).reshape(-1,3).astype(int);c=np.cross(np.c_[V[F[:,1]]-V[F[:,0]],np.zeros(len(F))],np.c_[V[F[:,2]]-V[F[:,0]],np.zeros(len(F))])[:,2];F[c<0]=F[c<0][:,::-1];return V,F
# ---------------------------------------------------------------- winter solstice
def syul8():
    m=M();q=M();L(q,'bark',[(.062,-.19),(.066,-.1),(.063,0),(.067,.12),(.062,.19)],C=(.9,.8,.7),n=30,rz=pi/2);[L(q,'oak',[(.063,0),(0,.0)][::s],c=(s*.19,0,0),C=(1.0,.82,.58),n=30,rz=-pi/2) for s in(-1,1)];[ring(q,'oak',r,.0010,(0,0,0),(.6,.4,.24)) for r in()];m.merge(q,(0,.060,0));[need8(m,[(s*.02,.115,.035*(-1)**k),(s*.19,.118,.05*(-1)**k)],.055,170,GRN8,.004,k*3+s+5) for s in(-1,1) for k in(0,1)];[berries8(m,[(x+.012*np.cos(b),.130,.04*(-1)**i+.012*np.sin(b)) for b in(0,2.1,4.2)],.0075) for i,x in enumerate((-.14,-.05,.05,.14))];[(cy(m,'brass',.013,.008,(x,.118,0),GO7,n=16),can8(m,x,0,.0098,.12,(.98,.94,.82) if x else (.72,.08,.08),.124)) for x in(-.11,0,.11)];[L(m,'matte',[(0,0),(.018,.006),(.022,.020),(.012,.040),(0,.048)],c=(x,.112,z),C=(.42,.27,.15),n=12) for x,z in((-.165,-.03),(.165,.03))];return m
def sora8():   # dried oranges, stars and cinnamon
    m=M();pts=swag8(1.5,.09,43,2);string8(m,pts,.0018,(.7,.55,.36),'jute')
    for i,j in enumerate(range(2,42,3)):
        x,y=pts[j][:2];q=M()
        if i%3==0 or i%3==1 and i%2:
            L(q,'matte',[(.036,-.002),(.036,.002),(.032,.003),(0,.003)],C=(.92,.46,.08),n=30,rx=pi/2);L(q,'gloss',[(.031,.0032),(0,.0034)],C=(1.0,.62,.14),n=30,rx=pi/2);[T(q,'matte',[(0,0,.0038),(.030*np.cos(a),.030*np.sin(a),.0038)],.0013,n=4,C=(1.05,.90,.62)) for a in np.arange(10)*.628];m.merge(q,(x,y-.036,.014),ry=.2*np.sin(i))
        elif i%3==2:fan8(m,'pine',star8(5,.036,.45),.010,.017,(.90,.72,.46),(x,y-.040,0))
        else:[T(q,'bark',[(-.040,.007*k,0),(.040,.007*k,0)],.0050,n=8,C=(.95,.55,.32)) for k in(-1,0,1)];b0(q,'jute',.008,.026,.013,0,0,0,(1,.9,.7),r=.002);m.merge(q,(x,y-.020,.016),rz=.2*(-1)**i)
    return m
def scid8():
    m=M();[(lambda q:(L(q,'clear',[(0,0),(.034,0),(.038,.005),(.040,.090),(.0375,.090),(.034,.010),(0,.008)],C=(.96,.95,.90),n=28),L(q,'gloss',[(0,.010),(.0335,.010),(.0365,.074),(0,.074)],C=(.66,.24,.05),n=26),T(q,'clear',[(.039,.075,0),(.066,.070,0),(.066,.028,0),(.039,.022,0)],.0048,k=4,n=8,C=(.96,.95,.90)),T(q,'bark',[(-.012,.030,.004),(-.024,.135,-.006)],.0052,n=8,C=(.95,.55,.32)),L(q,'gloss',[(0,.0755),(.022,.0755),(.022,.078),(0,.079)],c=(.008,0,.008),C=(1.0,.58,.12),n=20),fan8(q,'matte',star8(8,.010,.35),-.0015,.0015,(.36,.16,.08),(0,0,0),rx=-pi/2) if 0 else None,m.merge(q,(x,0,z),ry=r)))(M()) for x,z,r in((-.055,.0,2.6),(.055,.025,.3))];[T(m,'bark',[(-.02+.012*k,.006,-.075),(.055+.012*k,.006,-.085)],.0052,n=8,C=(.95,.55,.32)) for k in(0,1)];L(m,'plas',[(.030,0),(.032,.003),(.030,.006),(0,.0065)],c=(-.07,0,-.065),C=(1.0,.58,.12),n=24);return m
# ---------------------------------------------------------------- days nearly everybody keeps
FU8=[(.94,.24,.30),(.98,.72,.16),(.18,.60,.66),(.50,.30,.72),(.40,.70,.30),(.96,.50,.16)]
def phat8(m,x,y,z,C,D,h=.17,r=.058,ry=0,rx=0,rz=0,pat=0):
    q=M();u,v,F=grid(40,10);t=u*2*pi;R=r*(1-v)+.001;K=((v*7+u*(5 if pat else 0)).astype(int)%2==0);_two(q,'card',np.stack([R*np.cos(t),h*v,R*np.sin(t)],1),F[:,::-1],np.stack([u,v],1),np.where(K[:,None],np.array([C]),np.array([D])),off=.0008);[T(q,'cotton',[(0,h-.004,0),(.018*np.cos(a)*np.cos(e),h+.018*np.sin(e)+.004,.018*np.sin(a)*np.cos(e))],.0014,n=4,C=D if i%2 else C) for i,(a,e) in enumerate(zip(rnd(2).rand(40)*6.3,rnd(3).rand(40)*2.4-.8))];ring(q,'cotton',r,.0035,(0,.003,0),D,n=36,q=6);m.merge(q,(x,y,z),ry=ry,rx=rx,rz=rz)
def xhat8():
    m=M();phat8(m,-.10,0,-.03,FU8[0],FU8[1]);phat8(m,.05,0,-.06,FU8[2],W_,pat=1);phat8(m,.17,.056,.03,FU8[3],FU8[1],rz=-1.92+3.14/2*0,pat=0) if 0 else None
    for i,(x,z,ry) in enumerate(((-.02,.08,.3),(.09,.06,-.5),(.16,-.01,1.0))):q=M();T(q,'card',[(-.10,.010,0),(0,.010,0)],.0052,n=10,C=FU8[(i+1)%6]);L(q,'card',[(.005,0),(.012,.02),(.024,.035),(.026,.036)],c=(0,0,0),C=FU8[(i+3)%6],n=18,rz=-pi/2) if 0 else None;o=M();P,F,U=lathe([(.0055,0),(.010,.02),(.022,.035)],18);_two(o,'card',P,F,U,FU8[(i+3)%6],off=.0006);q.merge(o,(0,.010,0),rz=-pi/2);L(q,'plas',[(0,0),(.0045,.0),(.0045,.018),(0,.018)],c=(-.118,.010,0),C=W_,n=10,rz=-pi/2);t=np.linspace(0,4.2*pi,60);m.merge(q,(x,.013,z),ry=ry)
    g=rnd(3);[b0(m,'paper',.007,.0008,.007,.16*g.randn()*.8,.0006,.13*g.randn()*.8,FU8[i%6],r=.0002,seg=1,ry=g.rand()*3) for i in range(60)];[T(m,'paper',[(.05*i-.1+.012*np.cos(a),.010+.0022*a,.13+.012*np.sin(a)) for a in np.linspace(0,14,50)] if 0 else [(-.14+.09*i+.010*np.cos(a)+a*.0035,.011+.010*np.sin(a),.135) for a in np.linspace(0,20,70)],.0014,n=4,C=FU8[i+1]) for i in range(3)];return m
def xcid8():
    m=M();q=M();L(q,'gloss',[(0,0),(.040,0),(.044,.004),(.044,.150),(.036,.190),(.016,.235),(.015,.290),(.018,.292),(.018,.304),(0,.304)],C=(.06,.20,.10),n=32);L(q,'brass',[(.0165,.225),(.0160,.290),(.019,.292),(.019,.306),(.012,.316),(0,.317)],C=GO7,n=26);L(q,'paper',[(.0446,.055),(.0446,.125)],C=(1.02,.96,.80),n=32);o=M();fan8(o,'brass',star8(8,.018,.55),0,.0006,GO7);q.merge(o,(0,.09,.0448));m.merge(q,(-.08,0,-.03))
    for x,z in((.02,.03),(.075,-.035),(.10,.045)):L(m,'clear',[(0,.002),(.030,.0),(.030,.002),(.004,.006),(.0036,.080),(.012,.095),(.023,.130),(.0245,.205),(.0235,.205),(.022,.132),(.010,.098),(0,.090)],c=(x,0,z),C=(.96,.98,1),n=26);L(m,'gloss',[(0,.094),(.010,.100),(.0215,.133),(.0228,.180),(0,.180)],c=(x,0,z),C=(.96,.80,.36),n=22)
    return m
def ball8(m,x,y,z,r,C,base=(0,.06,0),mat='gloss'):L(m,mat,[(0,-1.24*r),(.12*r,-1.18*r),(.50*r,-.92*r),(.86*r,-.45*r),(r,.10*r),(.88*r,.60*r),(.50*r,.94*r),(0,1.06*r)],c=(x,y,z),C=C,n=24,sm=3);L(m,mat,[(.030*r,-1.22*r),(.11*r,-1.34*r),(0,-1.30*r)],c=(x,y,z),C=C,n=10);T(m,'satnn',[(x,y-1.30*r,z),(x*.55,y*.45,z*.55),base],.0016,k=6,n=4,C=(.92,.92,.92))
def xbal8(CC=FU8,n=9,mat='gloss'):
    m=M();gift8(m,0,0,.09,.055,.09,CC[0],W_,.4,bow=False);[ball8(m,.20*np.sqrt((i+.3)/n)*np.cos(i*2.4)*1.15,1.55+.30*(1-(i/n))+.06*np.sin(i*3),.20*np.sqrt((i+.3)/n)*np.sin(i*2.4)*1.15,.125,CC[i%len(CC)],mat=mat) for i in range(n)];return m
def xban8(CC=FU8,w=1.8,stars=None):
    m=M();pts=swag8(w,.12,49,2);string8(m,pts,.0022,W_,'cotton')
    for i in range(12):
        j=2+4*i;x,y=pts[j][:2];d=(pts[j+1]-pts[j-1])[:2];an=float(np.arctan2(d[1],d[0]));u,v,F=grid(8,8);W=(1-v)*.060;P=np.stack([(u-.5)*2*W,-.155*v,.004+.006*np.sin(u*6+i)*v],1);o=M();_two(o,'cotton',P,F[:,::-1],P[:,:2]*3,CC[i%len(CC)],off=.0008)
        if stars and i%len(CC)==stars[0]:fan8(o,'cotton',star8(5,.026,.42),.012,.0135,stars[1],(0,-.050,0))
        m.merge(o,(x,y,.008),rz=an)
    return m
def hrt8(s=1.,n=40):t=np.linspace(0,2*pi,n+1)[:-1];return np.c_[16*np.sin(t)**3,13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t)]*s/17
def xheg8():
    m=M();pts=swag8(1.8,.12,49,2);string8(m,pts,.0014,(.95,.90,.86),'cotton');CC=[(.80,.08,.12),(.96,.60,.66),(1.05,.98,.94),(.90,.30,.38)]
    for i,j in enumerate(range(2,48,4)):x,y=pts[j][:2];s=.052 if i%2 else .040;T(m,'cotton',[(x,y,.012),(x,y-.03,.012)],.0008,n=4,C=(.95,.90,.86));fan8(m,'card',hrt8(s),.009,.012,CC[i%4],(x,y-.03-s*.55,0));i%2 and fan8(m,'card',hrt8(s*.55),.012,.0135,CC[(i+1)%4],(x,y-.03-s*.55,0))
    return m
def xcho8():
    m=M();o=M();fan8(o,'card',hrt8(.135),0,.026,(.76,.06,.10));fan8(o,'card',hrt8(.127),.026,.0266,(.98,.90,.80));m.merge(o,(0,0,0),rx=-pi/2);H=hrt8(.108)
    def ins(x,y):
        c=False;j=len(H)-1
        for i in range(len(H)):
            if (H[i][1]>y)!=(H[j][1]>y) and x<(H[j][0]-H[i][0])*(y-H[i][1])/(H[j][1]-H[i][1])+H[i][0]:c=not c
            j=i
        return c
    k=0
    for a in range(-3,4):
        for b in range(-4,4):
            x,y=a*.036+(.018 if b%2 else 0),b*.032+.006
            if ins(x,y):
                C=[(.26,.11,.05),(.46,.24,.12),(1.02,.92,.80),(.18,.07,.04)][k%4];L(m,'paper',[(.0165,.0),(.0175,.008)],c=(x,.0266,-y),C=(.66,.40,.20),n=16)
                (S(m,'gloss',.0145,(x,.036,-y),C,n=14,sy=.85) if k%3 else b0(m,'gloss',.024,.016,.024,x,.037,-y,C,r=.004));T(m,'gloss',[(x-.009,.0475,-y-.003),(x,.0490,-y+.003),(x+.009,.0475,-y-.003)],.0012,k=3,n=4,C=[(1,.9,.8),(.2,.08,.04)][k%4==2]);k+=1
    q=M();fan8(q,'card',hrt8(.139),0,.022,(.76,.06,.10));q2=M();q2.merge(q,(0,.14,0),rx=-.35);m.merge(q2,(0,.0,-.175));bow8(m,'satnn',.09,(0,.18,-.140),W_,rx=pi/2-.35);return stand0(m)
def xcrd8():
    m=M();CC=[(.96,.60,.66),W_,(.70,.84,.92)]
    for i,(x,z,ry) in enumerate(((-.11,0,.25),(.02,-.02,-.1),(.14,.01,-.35))):
        q=M();[ (lambda o:(b0(o,'card',.105,.15,.0014,0,.075,0,CC[i] if s>0 else np.array(CC[i])*.95,r=.0004),(fan8(o,'card',hrt8(.030),.0007,.0016,(.80,.08,.12) if i!=0 else W_,(0,.085,0)) if i<2 else [ (T(o,'card',[(0,.03,.0012),(0,.085,.0012)],.0014,n=4,C=(.2,.5,.2)),fan8(o,'card',star8(8,.024,.55),.0007,.0018,(.98,.72,.20),(0,.09,0)))]) if s>0 else None,q.merge(o,(0,0,s*.024),rx=-s*.16)))(M()) for s in(1,-1)];m.merge(q,(x,0,z),ry=ry)
    return m
def xtra8():   # breakfast in bed
    m=M();b0(m,'pine',.50,.012,.32,0,.075,0,(.96,.92,.84),r=.003);[b0(m,'pine',.50,.035,.010,0,.092,s*.155,(.96,.92,.84),r=.002) for s in(-1,1)];[b0(m,'pine',.010,.045,.32,s*.245,.095,0,(.96,.92,.84),r=.002) for s in(-1,1)];[b0(m,'pine',.018,.075,.018,sx*.225,.0375,sz*.135,(.96,.92,.84),r=.002) for sx in(-1,1) for sz in(-1,1)];y=.081;q=M();plate8(q,.095,W_,rim=(.96,.60,.66));[L(q,'matte',[(0,0),(.052,0),(.056,.004),(.053,.0095),(0,.010)],c=(.003*(-1)**k,.008+.0095*k,.002*k),C=(.86,.58,.28),n=26) for k in range(4)];b0(q,'gloss',.018,.006,.018,0,.049,0,(1.05,.96,.62),r=.002);[S(q,'gloss',.010,(.074*np.cos(a),.018,.074*np.sin(a)),(.80,.06,.10),n=10,sy=1.2) for a in np.arange(6)*.6+2.4];m.merge(q,(-.07,y,.02))
    L(m,'ceramic',[(0,0),(.026,0),(.036,.02),(.038,.055),(.036,.055),(.033,.022),(0,.006)],c=(.12,y,.06),C=(.70,.84,.92),n=26);L(m,'gloss',[(.0355,.045),(0,.045)],c=(.12,y,.06),C=(.22,.10,.05),n=22);T(m,'ceramic',[(.155,y+.045,.06),(.178,y+.042,.06),(.176,y+.018,.06),(.150,y+.015,.06)],.0036,k=4,n=7,C=(.70,.84,.92));L(m,'clear',[(0,0),(.024,0),(.028,.085),(.026,.085),(.022,.006),(0,.005)],c=(.185,y,-.03),C=(.96,.98,1),n=22);L(m,'gloss',[(0,.006),(.0215,.006),(.025,.068),(0,.068)],c=(.185,y,-.03),C=(.98,.62,.08),n=20);L(m,'gloss',[(0,0),(.016,0),(.022,.05),(.010,.09),(.013,.10),(.009,.10),(0,.08)],c=(.10,y,-.09),C=W_,n=20);T(m,'leafm',[(.10,y+.08,-.09),(.105,y+.20,-.085)],.002,n=5,C=(.2,.45,.14));roses8(m,[(.105,y+.20,-.085)],(.96,.52,.60),rnd(1),.024);q=M();b0(q,'card',.09,.0016,.125,0,.0008,0,W_);o=M();fan8(o,'card',hrt8(.026),0,.001,(.84,.12,.16));q.merge(o,(0,.0016,0),rx=-pi/2);m.merge(q,(-.19,y,-.07),ry=.3);b0(m,'cotton',.06,.008,.16,-.205,y+.004,.05,(.96,.60,.66),r=.003);return m
PKN=(.93,.40,.06)
def pumk8(m,x,y,z,r=.12,C=PKN,face=0,ry=0,sy=.78,seed=1,stem=True):   # pumpkin; face: cut out and lit
    q=M();n=96;k=34 if face else 18;u,v,F=grid(n,k);t=u*2*pi;th=pi*v;rb=1-.055*np.abs(np.sin(t*5.5))**.6 if 0 else 1-.07*(np.abs(np.sin(t*5))<.30)*(1-np.abs(np.sin(t*5))/.30);pr=np.sin(th)**.80;yy=-np.cos(th);dip=np.exp(-((1-v)*5.2)**2)*.32;R=r*pr*rb;P=np.stack([R*np.sin(t),r*sy*(yy-dip+1),R*np.cos(t)],1);CC=np.outer(.80+.24*rb-.10*np.abs(yy),C)
    q.add('matte',P,F,np.stack([u*3,v*2],1),CC)
    if face:   # the cut-outs lie on the skin: a pale cut edge and the light behind it
        def onskin(o,mat,e,C):
            import shapely.geometry as G,shapely;poly=G.Polygon(o).buffer(e,join_style=2);X,Y=np.meshgrid(np.arange(-.72,.72,.05),np.arange(-.72,.72,.05));V=[];T3=[]
            for x_,y_ in zip(X.ravel(),Y.ravel()):
                g_=poly.intersection(G.box(x_,y_,x_+.05,y_+.05))
                for h in getattr(g_,'geoms',[g_]):
                    if h.geom_type=='Polygon' and h.area>1e-7:
                        import mapbox_earcut as E;pp=np.array(shapely.geometry.polygon.orient(h).exterior.coords)[:-1];t_=E.triangulate_float64(np.ascontiguousarray(pp),np.array([len(pp)],np.uint32)).reshape(-1,3).astype(int);a,b=pp[t_[:,1]]-pp[t_[:,0]],pp[t_[:,2]]-pp[t_[:,0]];b_=a[:,0]*b[:,1]-a[:,1]*b[:,0]<0;t_[b_]=t_[b_][:,::-1];T3.append(t_+sum(map(len,V)));V.append(pp)
            V=np.concatenate(V);T3=np.concatenate(T3);x_=V[:,0];yn=np.clip(V[:,1],-.95,.95);pr_=(1-yn**2)**.40;az=np.arcsin(np.clip(x_/pr_,-.99,.99));ab=np.abs(np.sin(az*5));rb_=1-.07*(ab<.30)*(1-ab/.30);k=r*pr_*rb_+.0012+(.0010 if mat=='glow' else 0);P_=np.stack([k*np.sin(az),r*sy*(yn+1),k*np.cos(az)],1);q.add(mat,P_,T3,V*2,C,np.stack([np.sin(az)*pr_,yn,np.cos(az)*pr_],1))
        circ=lambda x_,y_,a,b:[(x_+a*np.cos(t_),y_+b*np.sin(t_)) for t_ in np.linspace(0,2*pi,25)[:-1]];S_=[]
        for z_ in(-1,1):S_.append([(z_*.36-.19,.14),(z_*.36+.19,.14),(z_*.36,.48)] if face==1 else circ(z_*.34,.30,.15,.19) if face==2 else [(z_*.16,.14),(z_*.56,.14),(z_*.56,.42),(z_*.16,.22)])
        S_.append([(-.075,-.08),(.075,-.08),(0,.10)]);xs=np.linspace(-.56,.56,29);up_=lambda x_:-.24+.42*x_*x_;lo_=lambda x_:-.47+.60*x_*x_
        if face==2:S_.append(circ(0,-.36,.17,.13))
        else:
            top=[(x_,up_(x_)) for x_ in xs];top=[(-.62,up_(.62)+.02)]+[(x_,y_) for x_,y_ in top if not .12<abs(x_)<.28]+[(.62,up_(.62)+.02)];t2=[]
            for i_,(x_,y_) in enumerate(top):
                t2.append((x_,y_))
                if i_+1<len(top) and top[i_+1][0]-x_>.13:a_,b_=x_+.02,top[i_+1][0]-.02;t2+=[(a_,y_),(a_,y_-.10),(b_,top[i_+1][1]-.10),(b_,top[i_+1][1])]
            bot=[]
            for x_ in xs[::-1]:
                if abs(x_)>.07:bot.append((x_,lo_(x_)))
                elif not bot or bot[-1]!=(-.07,lo_(.07)+.10):bot+=[(.07,lo_(.07)),(.07,lo_(.07)+.10),(-.07,lo_(.07)+.10)]
            S_.append(t2+[p_ for i_,p_ in enumerate(bot) if i_==0 or p_!=bot[i_-1]]+[])
        for o in S_:onskin(o,'matte',.022,(.62,.24,.03));onskin(o,'glow',0,(1,1,1))
    if stem:T(q,'matte',[(0,r*sy*1.62,0),(.01,r*sy*2.0,.005),(.035*r/.12,r*sy*2.25,.01)],r*.09,k=3,n=8,C=(.36,.34,.14))
    m.merge(q,(x,y,z),ry=ry)
def xjac8():m=M();pumk8(m,0,0,0,.15,face=1);return m
def xja38():m=M();pumk8(m,-.17,0,-.02,.16,face=1,ry=.2);pumk8(m,.16,0,-.05,.13,face=2,ry=-.2,sy=1.0,C=(.96,.48,.10));pumk8(m,.02,0,.16,.095,face=3,C=(.90,.34,.05));return m
def xweb8():   # a web for a corner of a wall
    m=M();n=7;R=.62;A=np.linspace(-pi/2,0,n);C=(.95,.95,.97);[T(m,'cotton',[(0,0,.004),(R*(1+.12*(i%2))*np.cos(a),R*(1+.12*(i%2))*np.sin(a),.004)],.0014,n=4,C=C) for i,a in enumerate(A)]
    for k in range(1,9):
        r=R*k/8.6
        for i in range(n-1):a,b=A[i],A[i+1];ra,rb=r*(1+.12*(i%2)),r*(1+.12*((i+1)%2));p=(ra*np.cos(a),ra*np.sin(a),.004);q=(rb*np.cos(b),rb*np.sin(b),.004);c=(np.array(p)+q)/2*.90;T(m,'cotton',[p,(c[0],c[1],.004),q],.0010,k=3,n=3,C=C)
    x,y=.30,-.42;T(m,'cotton',[(.30,-.30,.006),(x,y,.012)],.0010,n=3,C=C);S(m,'teddy',.017,(x,y-.010,.018),(.08,.08,.09),n=12,sy=1.2);S(m,'teddy',.010,(x,y+.012,.018),(.08,.08,.09),n=10);[S(m,'gloss',.0024,(x+s*.004,y+.013,.0275),(.95,.95,.9),n=6) for s in(-1,1)];[T(m,'black',[(x+s*.008,y,.018),(x+s*(.030+.004*k),y+.020-.012*k,.032),(x+s*(.044+.003*k),y-.004-.018*k,.008)],.0015,k=3,n=4,C=(.08,.08,.09)) for s in(-1,1) for k in range(4)];return m
def bat8():
    R=[(0,.030),(.008,.050),(.016,.040),(.030,.036),(.060,.062),(.100,.070),(.150,.045),(.120,.030),(.105,.004),(.085,.012),(.066,-.014),(.050,.002),(.030,-.030),(.012,-.022),(0,-.050)];return np.array(R+[(-x,y) for x,y in R[::-1][1:-1]])
def xbat8():
    m=M()
    for x,y,s,r in((-.34,.10,1.,.2),(-.08,.22,1.25,-.15),(.22,.10,.9,.35),(.38,.26,1.1,-.3),(.02,-.04,.75,.1),(-.24,-.10,.7,-.35),(.34,-.08,.8,.0)):
        for sd in(-1,1):o=M();B_=bat8();H=B_[B_[:,0]*sd>=-1e-9]*s;fan8(o,'card',H,0,.0012,(.07,.06,.09));m.merge(o,(x,y,.004),ry=-sd*.42,rz=r)
    return m
def xgho8():   # a friendly sheet ghost
    m=M();u,v,F=grid(64,26);t=u*2*pi;h=1.15;R=np.interp(v,[0,.10,.22,.34,.60,1],[.0,.10,.145,.16,.23,.34])*(1+.16*v**2*np.sin(t*7));Y=h-np.interp(v,[0,.10,.22,1],[0,.05,.16,h-.02])+.025*v**3*np.sin(t*7+1);_two(m,'cotton',np.stack([R*np.cos(t),Y,R*np.sin(t)],1),F,np.stack([u*2,v*1.2],1),(1.10,1.10,1.08),off=.002)
    for s in(-1,1):S(m,'black',.024,(s*.052,.935,.136),(.05,.05,.06),n=14,sy=1.35)
    S(m,'black',.016,(0,.872,.152),(.05,.05,.06),n=12,sy=1.2);[S(m,'matte',.017,(s*.095,.895,.122),(1.0,.66,.68),n=12,sy=.6) for s in(-1,1)];[S(m,'cotton',.055,(s*.20,.66,.10),(1.10,1.10,1.08),n=18,sy=1.5) for s in(-1,1)];q=M();pumk8(q,0,0,0,.075,face=2);T(q,'black',[(-.07,.09,0),(0,.19,0),(.07,.09,0)],.003,k=5,n=5,C=(.1,.1,.1));m.merge(q,(.24,.42,.16));return m
def xcat8():
    m=M();BK=(.055,.05,.06);S(m,'velvet',.12,(0,.15,0),BK,n=26,sy=1.25,sx=.92);S(m,'velvet',.085,(0,.36,.03),BK,n=24,sy=.95,sx=1.05);[(lambda q:(cyl(q,'velvet',.030,.065,(0,0,0),.002,4,BK,0),m.merge(q,(s*.048,.415,.02),rz=-s*.22)))(M()) for s in(-1,1)];[S(m,'velvet',.030,(s*.045,.022,.095),BK,n=14,sy=.7) for s in(-1,1)];[T(m,'velvet',[(s*.045,.20,.08),(s*.045,.03,.09)],.024,n=12,C=BK) for s in(-1,1)];T(m,'velvet',[(.06,.05,-.09),(.20,.04,-.06),(.24,.14,-.02),(.20,.26,-.03),(.25,.34,-.03)],.018,k=5,n=10,C=BK);[(S(m,'gloss',.019,(s*.034,.372,.104),(.86,.86,.20),n=14),S(m,'gloss',.013,(s*.034,.372,.1145),(.03,.03,.03),n=10,sx=.45)) for s in(-1,1)];S(m,'gloss',.007,(0,.345,.113),(.80,.45,.48),n=8);[T(m,'cotton',[(s*.02,.338+.006*k,.110),(s*.12,.342+.018*k,.100)],.0008,n=3,C=(.9,.9,.9)) for s in(-1,1) for k in(-1,0,1)];ring(m,'satnn',.072,.007,(0,.288,.022),(.60,.22,.72),q=7);S(m,'brass',.013,(0,.280,.098),GO7,n=12);return m
def xbwl8():
    m=M();q=M();u,v,F=grid(50,12);bowl8(m,0,0,.135,.095,(.10,.09,.12),'gloss');[fan8(m,'card',bat8()*.42,0,.001,PKN,(.128*np.sin(a),.066,.128*np.cos(a)),ry=a,rx=.30) for a in np.arange(6)*1.047];g=rnd(6);CC=FU8+[PKN,(.42,.18,.56)]
    for i in range(46):
        a=i*2.4;r=.108*np.sqrt((i%23+.5)/23);y=.078+.022*(1-(r/.11)**2)+(.018 if i>22 else 0);r*=.75 if i>22 else 1;q=M();C=CC[i%8]
        if i%3==0:S(q,'gloss',.013,(0,0,0),C,n=10,sx=1.35);[(lambda o:(P_:=None,o.add('gloss',np.array([[0,0,0],[s*.016,.009,.006],[s*.016,-.009,-.006],[s*.016,.006,-.009],[s*.016,-.006,.009]],float),np.array([[0,1,3],[0,3,2],[0,2,4],[0,4,1],[0,3,1],[0,2,3],[0,4,2],[0,1,4]]),np.zeros((5,2)),C),q.merge(o,(s*.015,0,0))))(M()) for s in(-1,1)]
        elif i%3==1:b0(q,'gloss',.036,.010,.016,0,0,0,C,r=.003);[b0(q,'gloss',.007,.0018,.017,s*.021,0,0,np.array(C)*.8,r=.0005) for s in(-1,1)]
        else:S(q,'gloss',.0125,(0,0,0),C,n=12);T(q,'paper',[(0,-.012,0),(0,-.05,.0)],.0016,n=5,C=W_)
        m.merge(q,(r*np.cos(a),y,r*np.sin(a)),ry=g.rand()*6,rx=g.randn()*.5,rz=g.randn()*.5)
    return m
def xwit8():   # a pointed hat on a broom's shoulder: hat stands, broom leans on it
    m=M();BK=(.085,.07,.11);u,v,F=grid(60,4);t=u*2*pi;r=.085+.115*v;_two(m,'wool',np.stack([r*np.cos(t),.018*np.sin(t*3+1)*v**2+.010,r*np.sin(t)*.92],1),F[:,::-1],np.stack([u*2,v],1),BK,off=.002);u,v,F=grid(40,18);t=u*2*pi;r=.088*(1-v)**.9+.002;bx=.10*np.clip(v-.55,0,1)**1.4*3.0;yy=.012+.30*v-.10*np.clip(v-.62,0,1)*1.2;_two(m,'wool',np.stack([r*np.cos(t)*(1+.05*np.sin(v*22))+bx,yy,r*np.sin(t)*(1+.05*np.sin(v*22))],1),F[:,::-1],np.stack([u*2,v],1),BK,off=.002);L(m,'satnn',[(.0905,.014),(.0845,.052)],C=(.48,.20,.62),n=40);b0(m,'brass',.040,.034,.004,0,.033,.0895,GO7,r=.001);b0(m,'satnn',.026,.020,.005,0,.033,.0898,(.40,.16,.52),r=.001);return m
def xbrm8():m=M();T(m,'oak',[(0,.36,0),(.01,.80,.006),(-.008,1.20,0),(.01,1.48,.004)],.013,k=5,n=10,C=(.52,.36,.22));g=rnd(3);[T(m,'jute',[(.012*np.cos(a),.42,.012*np.sin(a)),(.055*np.cos(a)*(.7+.5*g.rand()),.22,.055*np.sin(a)*(.7+.5*g.rand())),(.10*np.cos(a)*g.rand()**.5,.0+.05*g.rand(),.10*np.sin(a)*g.rand()**.5)],.0032,k=3,n=4,C=np.array((.86,.66,.36))*(.75+.4*g.rand())) for a in g.rand(170)*6.3];[ring(m,'jute',r,.0045,(0,y,0),(.55,.36,.18),n=20,q=6) for r,y in((.024,.405),(.030,.385),(.036,.36))];return m
def xske8():   # plastic skeleton sitting with a grin
    m=M();BN=(1.02,.98,.88);b=lambda p,r,k=3:T(m,'plas',p,r,k=k,n=8,C=BN);S(m,'plas',.078,(0,.80,.01),BN,n=26,sy=1.05,sx=.88);b0(m,'plas',.075,.045,.060,0,.725,.032,BN,r=.014);[S(m,'black',.021,(s*.029,.805,.068),(.05,.05,.05),n=14) for s in(-1,1)];S(m,'black',.010,(0,.768,.079),(.05,.05,.05),n=10,sy=1.2);[b0(m,'black',.0016,.018,.003,-.026+.0087*i,.735,.0625,(.1,.1,.1),r=.0004) for i in range(7)];b0(m,'black',.060,.0018,.003,0,.735,.0625,(.1,.1,.1),r=.0004)
    [S(m,'plas',.017,(0,.16+.042*k,-.03+.03*np.sin(k*.30)),BN,n=10,sy=.8) for k in range(14)]
    for k in range(7):y=.60-.036*k;w=.085+.022*np.sin(pi*(k+1)/8);[b([(0,y+.02,-.03),(s*w,y+.012,-.005),(s*w*.92,y-.008,.06),(s*.016,y-.018,.085)],.0062,4) for s in(-1,1)]
    b0(m,'plas',.026,.20,.012,0,.50,.088,BN,r=.005);[b([(0,.635,.03),(s*.08,.650,.01),(s*.135,.640,-.01)],.009) for s in(-1,1)];[(b([(s*.14,.635,-.01),(s*.175,.50,.0),(s*.185,.385,.03)],.0105,2),b([(s*.185,.38,.03),(s*.165,.30,.14),(s*.12,.255,.23)],.0088,2),[b([(s*.12,.255,.23),(s*(.10+.012*f),.240,.27+.01*(f%2)),(s*(.095+.014*f),.215,.295)],.0036,2) for f in range(4)]) for s in(-1,1)];S(m,'plas',.085,(0,.115,-.02),BN,n=20,sy=.62,sx=1.2);[(b([(s*.075,.10,.0),(s*.11,.17,.20),(s*.12,.235,.36)],.014,2),S(m,'plas',.026,(s*.12,.235,.365),BN,n=12),b([(s*.12,.23,.37),(s*.125,.12,.42),(s*.125,.03,.44)],.0115,2),S(m,'plas',.026,(s*.125,.020,.48),BN,n=12,sy=.6),b([(s*.125,.018,.46),(s*.13,.014,.55)],.012,1)) for s in(-1,1)];return stand0(m)
def xhay8():
    m=M();g=rnd(3)
    def bale(x,y,z,ry):
        q=M();b0(q,'jute',.90,.36,.44,0,.18,0,(1.0,.80,.42),r=.02);[ring4(.905,.445,.18,.004,q,'cotton',(.92,.45,.12)) for _ in()];[ (T(q,'cotton',[(s*.24,.002,-.223),(s*.24,.362,-.223),(s*.24,.362,.223),(s*.24,.002,.223)],.004,n=5,C=(.92,.45,.12))) for s in(-1,1)]
        P=[];n=420;fx=g.randint(0,3,n);[T(q,'jute',[c,tuple(np.array(c)+d)],.0022,n=3,C=np.array((1.05,.84,.44))*(.75+.45*g.rand())) for c,d in ((((g.rand()-.5)*.88,.04+.30*g.rand(),.221*(1 if g.rand()<.6 else -1)),np.array([.07*g.randn(),.03*g.randn(),.010])) if f==0 else (((g.rand()-.5)*.88,.361,(g.rand()-.5)*.42),np.array([.07*g.randn(),.010,.05*g.randn()])) if f==1 else ((.451*(1 if g.rand()<.5 else -1),.04+.3*g.rand(),(g.rand()-.5)*.42),np.array([.01,.03*g.randn(),.07*g.randn()])) for f in fx)];m.merge(q,(x,y,z),ry=ry)
    bale(-.30,0,0,.04);bale(.62,0,.02,-.05);bale(.12,.362,-.02,.08);pumk8(m,-.52,.362,.02,.13);pumk8(m,.80,.362,.0,.11,C=(.96,.50,.12));pumk8(m,.12,.725,0,.10,C=(1.0,.92,.78));pumk8(m,-.12,0,.42,.17,C=PKN);pumk8(m,.36,0,.38,.10,C=(.42,.52,.30));return m
def xcos8():   # rack of dress-up things: animals, stars, royals
    m=M();w,h=1.05,1.35;[T(m,'steel',[(s*w/2,.03,0),(s*w/2,h,0)],.013,n=10,C=SV7) for s in(-1,1)];T(m,'steel',[(-w/2,h,0),(w/2,h,0)],.013,n=10,C=SV7);[T(m,'steel',[(s*w/2,.03,-.21),(s*w/2,.03,.21)],.013,n=10,C=SV7) for s in(-1,1)];T(m,'steel',[(-w/2,.10,0),(w/2,.10,0)],.010,n=8,C=SV7);[S(m,'plas',.022,(s*w/2,.022,z),(.1,.1,.1),n=12) for s in(-1,1) for z in(-.20,.20)]
    def gar(x,C,D,k):
        q=M();T(q,'black',[(0,0,0),(0,-.05,0)],.003,n=5,C=(.2,.2,.2));u,v,F=grid(28,16);t=u*2*pi;W=np.interp(v,[0,.10,.45,1],[.10,.17,.16,.21 if k!=2 else .26]);dp=np.interp(v,[0,.10,1],[.03,.055,.07]);y=-.05-.78*v;K=np.outer(np.ones(len(u)),C)
        if k==0:K=np.where((((u*14).astype(int)+(v*10).astype(int))%5==0)[:,None],np.array([D]),K)   # spots
        if k==1:K=np.where((np.abs(np.sin(t))>.93)[:,None]&(v>.15)[:,None],np.array([D]),K)
        if k==3:K=np.where(((v*11).astype(int)%2==0)[:,None],np.array([D]),K)   # stripes
        _two(q,'teddy' if k in(0,3) else 'satnn',np.stack([dp*np.sin(t),y,W*np.cos(t)],1),F,np.stack([u,v],1),K,off=.002)
        if k in(0,3):S(q,'teddy',.085,(0,-.02,0),C,n=18,sx=.7);[S(q,'teddy',.028,(0,.055,s*.055),D if k==3 else C,n=10,sy=1.2) for s in(-1,1)];T(q,'teddy',[(-.05,-.62,0),(-.12,-.72,.0),(-.10,-.85,.02)],.014,k=3,n=8,C=D)
        if k==1:S(q,'gloss',.075,(0,.02,0),(.96,.96,.98),n=18) if 0 else None;[b0(q,'card',.06,.05,.05,.055,-.30,z,CC_,r=.006) for z,CC_ in((-.05,(.85,.2,.15)),(.05,(.2,.4,.8)))];ring(q,'steel',.075,.010,(0,-.055,0),SV8,n=26)
        if k==2:[S(q,'teddy',.030,(.03,-.07,z),W_,n=10) for z in np.linspace(-.12,.12,6)];[S(q,'teddy',.028,(.07*np.sin(a),-.83,.26*np.cos(a)),W_,n=8) for a in np.arange(16)*.3927]
        m.merge(q,(x,h-.013,0))
    gar(-.40,(.98,.78,.24),(.30,.18,.08),0);gar(-.22,(.95,.96,.98),(.90,.40,.12),1);gar(-.02,(.52,.08,.14),GO7,2);gar(.18,(.95,.52,.14),(.10,.08,.08),3);gar(.38,(.16,.24,.56),(1,.85,.3),1);crn8(m,-.05,h+.012,0,(.98,.76,.24),(.70,.06,.12),r=.07);b0(m,'card',.36,.16,.24,-.25,.19,.0,(.80,.66,.46),r=.004) if 0 else None;msk8(m,(.30,.13,.10),PUR8,GO7,rx=-1.2);return m
def xtur8():
    m=M();u,v,F=grid(50,3);t=u*2*pi;_two(m,'steel',np.stack([(.20+.035*v)*np.cos(t)*1.18,.006+.020*v**2,(.15+.035*v)*np.sin(t)],1),F[:,::-1],np.stack([u,v],1),SV8,off=.002);L(m,'steel',[(.15,.006),(0,.006)],C=SV8,n=40,);o=M();SK=(.62,.28,.08);q=M();S(q,'gloss',.105,(0,.105,0),SK,n=30,sx=1.28,sy=.86);S(q,'gloss',.080,(.045,.130,0),(.68,.32,.10),n=24,sx=1.15,sy=.86);[(L(q,'gloss',[(0,-.085),(.026,-.075),(.047,-.02),(.036,.035),(.014,.060),(.012,.085),(0,.088)],c=(0,0,0),C=(.58,.25,.07),n=20,sm=2) if 0 else (lambda g_:(L(g_,'gloss',[(0,-.070),(.034,-.058),(.050,-.010),(.034,.045),(.013,.070),(.011,.092),(0,.094)],C=(.58,.25,.07),n=22,sm=2),L(g_,'ceramic',[(0,.088),(.0095,.090),(.009,.110),(.015,.120),(0,.126)],C=(1.02,.94,.82),n=14),q.merge(g_,(-.085,.085,s*.082),rz=1.15,ry=s*.18)))(M()),(lambda g_:(T(g_,'gloss',[(.06,.12,s*.085),(.00,.095,s*.125),(-.045,.12,s*.105)],.020,k=4,n=12,C=(.60,.26,.07)),q.merge(g_)))(M())) for s in(-1,1)];m.merge(q,(0,.010,0));g=rnd(2)
    [leaf(m,(.205*np.cos(a),.018,.155*np.sin(a)),a+g.randn()*.5,.35,.055,.034,(.14,.36,.10),.6,'split',4,.3,ns=3) for a in g.rand(46)*6.3];[(slc_:=None,L(m,'plas',[(0,0),(.026,.0),(.028,.003),(.026,.006),(0,.006)],c=(.200*np.cos(a),.030,.150*np.sin(a)),C=(.98,.58,.10),n=18)) for a in(.4,1.7,2.6,3.6,4.6,5.9)];[S(m,'gloss',.009,(.215*np.cos(a),.032,.162*np.sin(a)),(.72,.05,.08),n=9) for a in np.arange(22)*.2856];return m
def xpie8():
    m=M();L(m,'ceramic',[(0,0),(.095,0),(.125,.034),(.132,.036),(.130,.040),(.120,.038),(.092,.006),(0,.006)],C=(.92,.90,.84),n=44);L(m,'gloss',[(.119,.034),(.06,.037),(0,.038)],C=(.74,.32,.07),n=40);[S(m,'matte',.0105,(.123*np.cos(a),.040+.002*np.sin(a*9),.123*np.sin(a)),(.86,.58,.28),n=9) for a in np.arange(44)*2*pi/44];[ (leaf(m,(.075*np.cos(a),.040,.075*np.sin(a)),a+1.2,.10,.034,.022,(.90,.64,.32),.2,'oval',4,.1,ns=2,mat='matte')) for a in np.arange(6)*1.047];S(m,'matte',.026,(0,.046,0),(1.10,1.06,.98),n=18,sy=.7);S(m,'matte',.014,(.004,.064,0),(1.10,1.06,.98),n=12,sy=.9);return m
def xcor8():   # horn of plenty
    m=M();p=np.array(curve([(.0,.11,.0),(-.12,.105,.0),(-.23,.10,.01),(-.31,.13,.015),(-.34,.20,.02),(-.30,.235,.02)],8));t=np.linspace(0,1,len(p));R=.115*(1-t)**.75+.008;T0=np.gradient(p,axis=0);T0/=np.linalg.norm(T0,axis=1)[:,None];n=30;P=[]
    for i in range(len(p)):N=np.cross([0,0,1.],T0[i]);N/=np.linalg.norm(N);a=np.linspace(0,2*pi,n+1);w=R[i]*(1+.035*np.sin(a*15+i*3.14));P.append(p[i]+np.outer(np.cos(a)*w,N)+np.outer(np.sin(a)*w,[0,0,1]))
    k=len(p);P=np.concatenate(P);F=np.array([[i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1] for i in range(k-1) for j in range(n)]+[[i*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1] for i in range(k-1) for j in range(n)]);_two(m,'rattan',P,F,P[:,:2]*4,(.95,.72,.42),off=.003);T(m,'rattan',[(.0,.11+.118*np.cos(a),.118*np.sin(a)) for a in np.linspace(0,2*pi,40)],.010,n=8,C=(.86,.60,.32));pumk8(m,.12,0,-.04,.075);pumk8(m,.02,.03,.03,.055,C=(.98,.62,.16));appl8(m,.17,0,.07,.036);appl8(m,.10,0,.115,.034,(.62,.70,.18));[S(m,'gloss',.012,(.24+.022*np.cos(i*2.4)*np.sqrt(i%8/4),.012+.012*(i%3),.0+.022*np.sin(i*2.4)*np.sqrt(i%8/4)),(.32,.10,.34),n=9) for i in range(22)];L(m,'matte',[(0,0),(.032,.01),(.036,.045),(.014,.085),(.012,.11),(0,.115)],c=(.22,.036,-.09),C=(.86,.66,.24),n=20,sm=2,rz=pi/2)
    g=rnd(4);[leaf(m,(.12+.12*g.randn()*.7,.012+.02*g.rand(),.03+.10*g.randn()*.8),g.rand()*6.3,.2,.075,.055,[(.80,.30,.06),(.70,.12,.06),(.90,.58,.12)][i%3],.3,'split',5,.2,ns=3) for i in range(26)];return stand0(m)
def xlea8():   # autumn leaf garland
    m=M();pts=swag8(1.8,.13,61,2);string8(m,pts,.0022,(.45,.32,.18),'jute');g=rnd(5);CC=[(.82,.30,.05),(.70,.10,.05),(.92,.60,.12),(.52,.26,.08),(.60,.50,.14)];[leaf(m,tuple(pts[i]+[0,0,.012]),a,el,.105,.075,CC[k%5],.4,'split' if k%3 else 'oval',5,.22,ns=3) for k,(i,a,el) in enumerate(zip(g.randint(0,61,130),g.rand(130)*pi,g.randn(130)*.7-.5))];[S(m,'gloss',.024,tuple(pts[i]+[0,-.02,.045]),PKN,n=16,sy=.8) for i in range(6,60,12)];[berries8(m,[tuple(pts[i]+[.012*np.cos(b),.012*np.sin(b)-.01,.045]) for b in(0,2.1,4.2)],.008,(.70,.08,.05)) for i in range(12,60,12)];return m
def xsha8():
    m=M()
    for i,(x,z,s) in enumerate(((-.095,0,1.),(.02,.03,.85),(.11,-.02,.95))):
        L(m,'gloss',[(0,0),(.034*s,0),(.046*s,.066*s),(.048*s,.070*s),(.044*s,.072*s),(.040*s,.062*s),(0,.062*s)],c=(x,0,z),C=[W_,(.14,.44,.22),(.96,.80,.40)][i],n=26);g=rnd(i+2)
        for k in range(34):
            r=.042*np.sqrt(g.rand())*s;b=g.rand()*6.3;c=np.array([x+r*np.cos(b)*1.3,(.095+.045*g.rand())*s,z+r*np.sin(b)*1.3]);T(m,'leafm',[(x+r*.4*np.cos(b),.062*s,z+r*.4*np.sin(b)),tuple(c)],.0011,n=4,C=(.30,.56,.16));o=M();[leaf(o,(0,0,0),j*2.094,.12,.016*s,.017*s,np.array((.12,.46,.12))*(.8+.5*g.rand()),.15,'heart',3,.15,ns=2) for j in range(3)];m.merge(o,tuple(c),ry=g.rand()*6,rx=g.randn()*.3)
    return m
def xtof8():
    m=M();b0(m,'pine',.26,.014,.18,0,.007,0,(.86,.64,.40),r=.003);
    for i in range(6):x=-.08+.08*(i%3);z=-.042+.084*(i//3);S(m,'gloss',.031,(x,.043,z),(.62,.08,.04),n=20,sy=.93);L(m,'gloss',[(.026,.0142),(.030,.016),(.020,.020)],c=(x,0,z),C=(.62,.08,.04),n=18);T(m,'oak',[(x,.068,z),(x+.004,.150,z)],.0040,n=8,C=(.92,.78,.54))
    return m
# flags and bunting: small flags on a stand, in cloth, drawn from simple shapes
def fpt8(u,v,w,h):return np.stack([u*w,v*h,.006*np.sin(u*8)],1) if 0 else np.stack([u*w,v*h,.010*np.sin(u*7.5+.4)*np.minimum(1,u*3)],1)
def flag8(k,w=.18,ar=1.5):
    h=w/ar;R=(.78,.06,.10);B_=(.05,.12,.36);W=(1.06,1.05,1.02);Gn=(.04,.40,.18);Y=(1.0,.78,.08);Bk=(.05,.05,.05);O_=(.98,.42,.06);A=[]
    def rc(u0,v0,u1,v1,C,z=0):A.append(('r',u0,v0,u1,v1,C,z))
    def pg(P,C,z=1):A.append(('p',P,C,z))
    def st(cu,cv,r,C,z=2,n=5,q=.382,rot=0):pg([(cu+x/ar,cv+y) for x,y in star8(n,r,q,rot)],C,z)
    def dk(cu,cv,r,C,z=1):pg([(cu+r*np.cos(a)/ar,cv+r*np.sin(a)) for a in np.linspace(0,2*pi,33)[:-1]],C,z)
    def H3(a,b,c,p=(1/3,1/3,1/3)):rc(0,0,1,p[2],c);rc(0,p[2],1,p[2]+p[1],b);rc(0,p[2]+p[1],1,1,a)
    def V3(a,b,c):rc(0,0,1/3,1,a);rc(1/3,0,2/3,1,b);rc(2/3,0,1,1,c)
    def jack(u0,v0,u1,v1,z=1):
        U=lambda x,y:(u0+(u1-u0)*x,v0+(v1-v0)*y);rc(u0,v0,u1,v1,(.04,.10,.34),z)
        def dg(a,b,wd,C,z,sh=0):
            a,b=np.array(a,float),np.array(b,float);d=(b-a)*[2,1];d/=np.linalg.norm(d);nn=np.array([-d[1]/2,d[0]]);pg([U(*np.clip(p,0,1)) for p in(a+nn*(wd/2+sh),b+nn*(wd/2+sh),b-nn*(wd/2-sh),a-nn*(wd/2-sh))],C,z)
        dg((0,0),(1,1),.20,W,z+1);dg((0,1),(1,0),.20,W,z+1);dg((0,0),(1,1),.07,R,z+2);dg((0,1),(1,0),.07,R,z+2);rc(*U(0,.335),*U(1,.665),W,z+3);rc(*U(.4175,0),*U(.5825,1),W,z+3);rc(*U(0,.40),*U(1,.60),R,z+4);rc(*U(.45,0),*U(.55,1),R,z+4)
    if k=='us':
        [rc(0,i/13,1,(i+1)/13,R if i%2==0 else W) for i in range(13)];rc(0,6/13,.4,1,B_,1);[st(.4*(j+1)/12,6/13+7/13*(9-i)/10,.0308,W,2) for i in range(9) for j in range(11) if (i+j)%2==0]
    elif k=='ca':rc(0,0,.25,1,R);rc(.25,0,.75,1,W);rc(.75,0,1,1,R);L_=[(0,.40),(.055,.30),(.10,.33),(.085,.16),(.145,.215),(.165,.165),(.235,.18),(.215,.10),(.255,.075),(.115,-.045),(.13,-.095),(.012,-.075),(.02,-.24),(-.02,-.24),(-.012,-.075),(-.13,-.095),(-.115,-.045),(-.255,.075),(-.215,.10),(-.235,.18),(-.165,.165),(-.145,.215),(-.085,.16),(-.10,.33),(-.055,.30)];pg([(.5+x*.95/ar,.47+y*.95) for x,y in L_],R)
    elif k=='gb':jack(0,0,1,1,0)
    elif k in('au','nz'):
        rc(0,0,1,1,(.04,.10,.34));jack(0,.5,.5,1,1)
        if k=='au':st(.25,.25,.15,W,6,7,.45);[st(a,b,.07 if r else .035,W,6,7 if r else 5,.45) for a,b,r in((.75,.84,1),(.75,.18,1),(.63,.55,1),(.87,.62,1),(.80,.45,0))]
        else:[(st(a,b,r+.018,W,6),st(a,b,r,R,7)) for a,b,r in((.75,.80,.055),(.75,.22,.065),(.64,.52,.055),(.86,.58,.045))]
    elif k=='ie':V3(Gn,W,O_)
    elif k=='fr':V3((.02,.12,.42),W,(.88,.10,.16))
    elif k=='it':V3(Gn,W,(.80,.10,.14))
    elif k=='ng':V3(Gn,W,Gn)
    elif k=='de':H3(Bk,(.86,.04,.04),(1,.78,.0))
    elif k=='es':H3((.72,.06,.10),Y,(.72,.06,.10),(.25,.5,.25))
    elif k=='nl':H3((.68,.08,.14),W,(.08,.22,.52))
    elif k=='pl':rc(0,.5,1,1,W);rc(0,0,1,.5,(.82,.06,.20))
    elif k=='ua':rc(0,.5,1,1,(.02,.34,.74));rc(0,0,1,.5,(1.0,.80,.0))
    elif k=='se':rc(0,0,1,1,(.0,.30,.58));rc(0,.4,1,.6,Y,1);rc(.3125,0,.4375,1,Y,1)
    elif k=='jp':rc(0,0,1,1,W);dk(.5,.5,.30,(.74,.02,.14))
    elif k=='in':H3((1.0,.48,.12),W,(.06,.42,.10));[pg([(.5+r*np.cos(a)/ar,.5+r*np.sin(a)) for r,a in((.004,t+1.5),(.145,t+.02),(.145,t-.02),(.004,t-1.5))],(.02,.04,.42),2) for t in np.arange(24)*2*pi/24];dk(.5,.5,.030,(.02,.04,.42),3);[pg([(.5+r*np.cos(a)/ar,.5+r*np.sin(a)) for r,a in((.140,t),(.156,t),(.156,t+.27),(.140,t+.27))],(.02,.04,.42),3) for t in np.arange(24)*2*pi/24]
    elif k=='il':rc(0,0,1,1,W);rc(0,.12,1,.27,(.0,.20,.62),1);rc(0,.73,1,.88,(.0,.20,.62),1);r=.155;[pg([(.5+(r+dr)*np.sin(t+s)/ar,.5+(r+dr)*np.cos(t+s)) for t,dr in((0,0),(2*pi/3,0),(2*pi/3,-.050),(0,-.050))],(.0,.20,.62),2) for s in np.concatenate([np.arange(3)*2*pi/3,np.arange(3)*2*pi/3+pi/3])]
    elif k=='gr':[rc(0,i/9,1,(i+1)/9,(.03,.30,.62) if i%2==0 else W) for i in range(9)];a=5/9/ar;rc(0,4/9,a,1,(.03,.30,.62),1);rc(0,6/9,a,7/9,W,2);rc(a*.4,4/9,a*.6,1,W,2)
    elif k=='tr':rc(0,0,1,1,(.86,.04,.08));dk(.36,.5,.25,W,1);dk(.402,.5,.20,(.86,.04,.08),2);st(.545,.5,.115,W,3,5,.382,-pi/2+pi)
    elif k=='jun':rc(0,.5,1,1,(.04,.10,.36));a=np.linspace(0,1,25);pg([(0,0),(1,0)]+[(1-t,.36+.22*np.sin(pi*(1-t))) for t in a],(.80,.06,.12),1);st(.5,.5,.25,W,2,12,.72);st(.5,.5,.19,(.62,.10,.24),3,12,.74);st(.5,.5,.115,W,4)
    m=M();T(m,'oak',[(0,0,0),(0,.34,0)],.0036,n=8,C=(.72,.54,.34));S(m,'brass',.0075,(0,.345,0),GO7,n=12);L(m,'walnut',[(0,0),(.034,0),(.036,.005),(.030,.014),(.008,.020),(0,.020)],n=26);y0=.335-h;Ps={}
    for a in A:
        if a[0]=='r':_,u0,v0,u1,v1,C,z=a;n=max(1,int((u1-u0)*24));u,v,F=grid(n,1);P=fpt8(u0+(u1-u0)*u,v0+(v1-v0)*v,w,h)
        else:
            _,Q,C,z=a;Q=np.array(Q,float);
            if np.sum(Q[:,0]*np.roll(Q[:,1],-1)-Q[:,1]*np.roll(Q[:,0],-1))<0:Q=Q[::-1]
            if len(Q)==4:F=np.array([[0,1,2],[0,2,3]])
            else:
                import mapbox_earcut as E;F=E.triangulate_float64(Q*[ar,1],np.array([len(Q)],np.uint32)).reshape(-1,3).astype(int);cc=np.cross(np.c_[(Q[F[:,1]]-Q[F[:,0]]),np.zeros(len(F))],np.c_[(Q[F[:,2]]-Q[F[:,0]]),np.zeros(len(F))])[:,2];F[cc<0]=F[cc<0][:,::-1]
            P=fpt8(Q[:,0],Q[:,1],w,h)
        P=P+[.0045,y0,0];d=.0006+.00045*z;N=np.zeros_like(P);N[:,2]=1;c=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])[:,2].mean();F=F if c>0 else F[:,::-1];m.add('linen',P+N*d,F,P[:,:2]*4,C,N);m.add('linen',P-N*d,F[:,::-1],P[:,:2]*4,C,-N)
    return m
NAT={'us':('American',1.9,[(.78,.06,.10),(1.06,1.05,1.02),(.05,.12,.36)]),'ca':('Canadian',2.,[(.80,.05,.08),(1.06,1.05,1.02)]),'gb':('British',2.,[(.78,.06,.10),(1.06,1.05,1.02),(.04,.10,.34)]),'ie':('Irish',2.,[(.04,.40,.18),(1.06,1.05,1.02),(.98,.42,.06)]),'il':('Israeli',11/8,[(.0,.24,.66),(1.06,1.05,1.02)]),'au':('Australian',2.,[(.0,.34,.20),(1.0,.76,.10)]),'nz':('New Zealand',2.,[(.04,.10,.34),(1.06,1.05,1.02),(.78,.06,.10)]),'fr':('French',1.5,[(.02,.12,.42),(1.06,1.05,1.02),(.88,.10,.16)]),'de':('German',5/3,[(.05,.05,.05),(.86,.04,.04),(1,.78,.0)]),'it':('Italian',1.5,[(.04,.40,.18),(1.06,1.05,1.02),(.80,.10,.14)]),'es':('Spanish',1.5,[(.72,.06,.10),(1.0,.78,.08)]),'nl':('Dutch',1.5,[(.98,.42,.06)]),'pl':('Polish',1.6,[(1.06,1.05,1.02),(.82,.06,.20)]),'ua':('Ukrainian',1.5,[(.02,.34,.74),(1.0,.80,.0)]),'se':('Swedish',1.6,[(.0,.30,.58),(1.0,.78,.08)]),'jp':('Japanese',1.5,[(1.06,1.05,1.02),(.74,.02,.14)]),'in':('Indian',1.5,[(1.0,.48,.12),(1.06,1.05,1.02),(.06,.42,.10)]),'gr':('Greek',1.5,[(.03,.30,.62),(1.06,1.05,1.02)]),'tr':('Turkish',1.5,[(.86,.04,.08),(1.06,1.05,1.02)]),'ng':('Nigerian',2.,[(.04,.40,.18),(1.06,1.05,1.02)]),'mx':('Mexican',0,[(.04,.40,.22),(1.06,1.05,1.02),(.80,.08,.12)]),'br':('Brazilian',0,[(.0,.52,.24),(1.0,.82,.04),(.02,.16,.46)]),'ar':('Argentinian',0,[(.42,.68,.90),(1.06,1.05,1.02)]),'za':('South African',0,[(.0,.46,.28),(1.0,.72,.10),(.86,.10,.10),(.02,.14,.52)]),'kr':('Korean',0,[(1.06,1.05,1.02),(.80,.10,.18),(.0,.22,.50)]),'cn':('Chinese',0,[(.86,.06,.06),(1.0,.84,.10)]),'ph':('Philippine',0,[(.0,.20,.62),(.80,.06,.14),(1.0,.82,.10)])}
c_='christian holiday christmas ';e_='christian holiday easter spring ';mu='muslim islam ramadan eid ';hi='hindu indian festival ';ea='lunar new year chinese korean vietnamese spring festival ';p_='party celebration '
hol('xmas',[('hc_tre','Christmas tree in red and gold',c_+'fir lights ornaments star',xtree8,None),('hc_tr2','Snowy Christmas tree in white and silver',c_+'fir flocked lights ornaments star',lambda:xtree8(CC=(SV8,(.95,.95,.98),(.62,.80,.92)),tip=(1.10,1.13,1.16),star=SV8,base=1,seed=5,rib=None),None),('hc_tr3','Tall Christmas tree with a ribbon',c_+'fir lights ornaments star grand hall',lambda:xtree8(2.9,.86,((.10,.36,.52),GO7,(.92,.72,.66)),rib=(.86,.66,.28),seed=7,n=12,needles=44),None),('hc_tr4','Little tabletop Christmas tree',c_+'fir small lights',lambda:xtree8(.62,.19,seed=9,n=8,needles=36,base=2),None),('hc_tr0','Christmas tree, not decorated yet',c_+'fir plain green',lambda:xtree8(2.1,.62,(),star=None,lights=False,seed=3) if 0 else xpl8(),None),('hc_orn','Box of glass ornaments',c_+'balls decorations storage',xorn8,None),('hc_sto','Three knitted stockings on a rail',c_+'mantel fireplace',stock8,None,'w'),('hc_wre','Fir wreath with a red bow',c_+'door berries',wreath8,None,'w'),('hc_gar','Fir garland with lights and bows',c_+'mantel stairs',xgar8,None,'w'),('hc_gif','Pile of wrapped gifts in red and green',c_+'presents boxes',lambda:pile8([RED8,W_,(.10,.36,.20),GO7]),None),('hc_can','Candy canes in a jar',c_+'sweets peppermint food',xcan8,None),('hc_gin','Gingerbread house',c_+'cookie sweets food',xgin8,None),('hc_mil','Cookies, milk and a carrot',c_+'eve plate food',xmil8,None),('hc_trn','Toy train that circles the tree',c_+'track engine kids',xtrn8,None),('hc_nut','Nutcracker with a tall black hat',c_+'wooden toy soldier',xnut8,None),('hc_vil','Little snowy village with lit windows',c_+'houses mantel town',xvil8,None),('hc_poi','Poinsettia',c_+'red plant flower posada',xpoi8,None),('hc_sle','Red sleigh full of gifts',c_+'yard outdoor sled',xsle8,None),('hc_dee','Two lighted deer',c_+'yard outdoor reindeer lights',xdee8,None),('hc_ico','Icicle lights for the eaves',c_+'outdoor string winter',xico8,None,'w'),('hc_crk','Christmas crackers',c_+'table british paper crown',xcrk8,None)])
hol('wint',[('hc_snm','Snowman with a scarf and top hat','winter yard outdoor snow christmas ',xsnm8,None)])
hol('adven',[('hc_adv','Advent wreath with four candles','christian holiday advent table',xadv8,None),('hc_cal','Calendar of little drawers','christian holiday advent december house',lambda:xcal8([RED8,(.10,.36,.20),(.94,.90,.82),GO7],RED8),None),('hc_sta','Big paper star with a light in it','christian holiday advent lamp hanging window',xsta8,None,'c'),('hc_arc','Wooden arch with seven candle lights','christian holiday advent window lamp',xarc8,None),('hc_boo','Boots filled with oranges and sweets','christian holiday saint nicholas day december',xboo8,None),('hc_luc','Saffron buns','christian holiday saint lucia sweden december food',xluc8,None)])
hol('easte',[('hc_egg','Bowl of painted eggs',e_+'dyed',xegg8,None),('hc_bas','Easter basket with a chick',e_+'eggs grass',xbas8,None),('hc_tgg','Branches hung with eggs',e_+'egg tree vase willow',xtgg8,None),('hc_lil','White lilies in a pot',e_+'flowers plant',xlil8,None),('hc_bun','Chocolate rabbit and eggs in foil',e_+'bunny sweets food',xbun8,None),('hc_ewr','Spring wreath with eggs and roses',e_+'door',lambda:wreath8(.20,(.34,.50,.20),4,'egg',(.98,.80,.84)),None,'w'),('hc_hcb','Hot cross buns',e_+'good friday food bread',xhcb8,None),('hc_hun','Eggs hidden in the grass',e_+'egg hunt yard outdoor kids',xhun8,None),('hc_red','Red eggs and a tall iced Easter bread',e_+'orthodox kulich paska pascha food',xred8,None)])
hol('ramad',[('hm_moo','Moon and star lights on a cord',mu+'string',mmoo8,None,'w'),('hm_la3','Three lanterns with colored glass',mu+'fanous candle light',mla38,None),('hm_cal','Ramadan calendar of little drawers',mu+'kids countdown house',lambda:xcal8([(.12,.40,.32),GO7,(.94,.90,.82),(.10,.20,.40)],(.10,.20,.40),False),None),('hm_dat','Dates and water',mu+'iftar food',mdat8,None),('hm_ift','Iftar tray with lentil soup, dates and bread',mu+'meal food sunset',mift8,None)])
hol('eid',[('hm_ban','Paper garland of moons, stars and lanterns',mu+'decoration banner',mban8,None,'w'),('hm_env','Gift envelopes with gold stars and moons',mu+'eidi money',menv8,None),('hm_maa','Date cookies and their wooden mold',mu+'maamoul food',mmaa8,None),('hm_swe','Tray of baklava and pistachio sweets',mu+'food',mswe8,None),('hm_box','Boxes of food to share',mu+'adha zakat giving neighbors',mbox8,None),('hm_tea','Brass teapot and four colored glasses',mu+'guests visit',mtea8,None)])
hol('diwal',[('hh_diy','Row of little clay lamps',hi+'diwali deepavali bandi chhor diya light',hdiy8,None),('hh_di2','Six clay lamps on a tray of petals',hi+'diwali deepavali diya light',hdi28,None),('hh_ran','Rangoli with eight lamps',hi+'diwali deepavali floor pattern colored powder',ran8,None),('hh_mar','Marigold garland for a doorway',hi+'diwali wedding toran flowers',hmar8,None,'w'),('hh_swe','Box of sweets',hi+'diwali mithai laddoo barfi food',hswe8,None),('hh_lan','Bright paper lantern with tails',hi+'diwali akash kandil lamp hanging',hsta8,None,'c')])
hol('holi',[('hh_hol','Seven bowls of colored powder',hi+'holi colors gulal spring',hhol8,None)]);hol('raksh',[('hh_rak','Tray of rakhis, sweets and a lamp',hi+'raksha bandhan bracelets brothers sisters',hrak8,None)]);hol('onam',[('hh_flo','Flower carpet',hi+'onam pookalam petals floor',lambda:ran8(1),None)]);hol('sankr',[('hh_kit','Paper kites and a spool of string',hi+'makar sankranti uttarayan pongal',hkit8,None)]);hol('navra',[('hh_dan','Pair of dandiya sticks',hi+'navaratri dance raas garba',hdan8,None)])
hol('lunar',[('ha_lan','Pair of round red lanterns',ea+'lamp hanging',alan8,None,'c'),('ha_env','Red envelopes',ea+'hongbao lai see li xi money gift',aenv8,None),('ha_kum','Kumquat tree with red envelopes',ea+'tet plant orange',akum8,None),('ha_plu','Plum blossom in a tall vase',ea+'flowers branches',aplu8,None),('ha_dum','Steamer of dumplings',ea+'jiaozi mandu food',adum8,None),('ha_cak','New Year rice cake',ea+'nian gao food sweet',acak8,None),('ha_tra','Eight-sided box of sweets',ea+'tray of togetherness candy',atra8,None)])
hol('midau',[('ha_moo','Box of moon cakes with tea','mid-autumn moon festival chinese vietnamese food',amoo8,None),('ha_rab','Rabbit lantern on wheels','mid-autumn moon festival chinese kids light',arab8,None),('ha_pom','Pomelos on a plate','mid-autumn moon festival fruit food',apom8,None),('ha_son','Half-moon rice cakes','chuseok songpyeon korean harvest festival food',ason8,None)])
hol('dboat',[('ha_zon','Rice wrapped in leaves','dragon boat festival zongzi chinese food',azon8,None)]);hol('koino',[('ha_koi','Carp streamers on a tall pole','japan children’s day koinobori yard outdoor flag',akoi8,None)]);hol('tanab',[('ha_tan','Bamboo hung with paper wishes','japan tanabata star festival july plant',atan8,None)])
hol('nowru',[('hn_haf','Haft-sin table setting','nowruz persian iranian afghan kurdish new year spring sprouts garlic sumac apple mirror',nhaf8,None),('hn_sab','Sprouted wheat with a red ribbon','nowruz persian new year spring sabzeh',nsab8,None),('hn_hya','Hyacinths in a pot','nowruz persian new year spring sonbol flowers',nhya8,None)])
hol('kwanz',[('hk_kin','Kinara with seven candles','kwanzaa candle holder red black green',kkin8,None),('hk_set','Kwanzaa mat with a cup, corn and fruit','kwanzaa mkeka unity cup harvest',kset8,None)])
hol('muert',[('hu_tab','Family table of memory with photographs and marigolds','dia de los muertos day of the dead ofrenda mexico candles bread',utab8,None),('hu_ban','Cut paper banners','dia de los muertos day of the dead papel picado mexico',uban8,None,'w')])
hol('solst',[('hs_yul','Yule log with three candles','winter solstice yule',syul8,None),('hs_ora','Garland of dried oranges and cinnamon','winter solstice yule',sora8,None,'w'),('hs_cid','Two glasses of hot spiced cider','winter solstice drink food',scid8,None)])
hol('newy',[('hx_hat','Party hats, horns and confetti',p_+'new year birthday noisemakers',xhat8,None),('hx_cid','Sparkling cider and three glasses',p_+'new year toast drink',xcid8,None),('hx_bgo','Gold and silver balloons',p_+'new year birthday anniversary',lambda:xbal8([(.90,.68,.28),(.86,.87,.90),(.96,.92,.84)]),None)])
hol('birth',[('hx_bal','Bunch of bright balloons',p_+'birthday',xbal8,None),('hx_gif','Pile of bright gifts',p_+'birthday presents boxes',lambda:pile8([FU8[2],FU8[1],FU8[0],(.95,.95,.98)]),None),('hx_ban','String of bright pennants',p_+'birthday banner bunting',xban8,None,'w'),('hx_tra','Breakfast in bed on a tray','mother’s day father’s day birthday pancakes flower card',xtra8,None)])
hol('valen',[('hx_heg','Garland of paper hearts','valentine love decoration',xheg8,None,'w'),('hx_cho','Heart box of chocolates','valentine love candy food',xcho8,None),('hx_crd','Three handmade cards','valentine mother’s day birthday paper hearts',xcrd8,None)])
_h='halloween october spooky '
hol('hallo',[('hx_jac','Jack-o’-lantern',_h+'pumpkin carved light',xjac8,None),('hx_ja3','Three jack-o’-lanterns',_h+'pumpkins carved porch lights',xja38,None),('hx_web','Spider web for a corner',_h+'cobweb',xweb8,None,'w'),('hx_bat','Paper bats',_h+'wall',xbat8,None,'w'),('hx_gho','Friendly ghost with a pumpkin pail',_h+'sheet porch yard',xgho8,None),('hx_cat','Black velvet cat',_h+'toy',xcat8,None),('hx_bwl','Bowl of wrapped candy',_h+'trick or treat sweets food',xbwl8,None),('hx_wit','Pointed hat with a buckle',_h+'witch costume',xwit8,None),('hx_brm','Twig broom',_h+'witch',xbrm8,None),('hx_ske','Plastic skeleton, sitting',_h+'bones porch',xske8,None),('hx_hay','Hay bales and pumpkins',_h+'fall autumn harvest yard porch thanksgiving',xhay8,None),('hx_cos','Rack of dress-up costumes',_h+'purim play astronaut animals crown',xcos8,None)])
_t='thanksgiving harvest fall autumn november '
hol('thank',[('hx_tur','Roast turkey on a platter',_t+'food dinner',xtur8,None),('hx_pie','Pumpkin pie',_t+'dessert food',xpie8,None),('hx_cor','Horn of plenty',_t+'cornucopia fruit gourds',xcor8,None)])
hol('fall',[('hx_awr','Autumn wreath',_t+'door leaves',lambda:wreath8(.19,(.46,.34,.14),6,'fall',None),None,'w'),('hx_lea','Garland of autumn leaves',_t+'mantel',xlea8,None,'w')])
hol('patri',[('hx_sha','Three pots of shamrock','saint patrick’s day ireland irish clover plant',xsha8,None)]);hol('remem',[('hx_pop','Wreath of red poppies','remembrance day veterans armistice anzac november',lambda:wreath8(.19,(.10,.24,.10),8,'pop',None),None,'w')]);hol('bonfi',[('hx_tof','Toffee apples','bonfire night guy fawkes fifth of november halloween food',xtof8,None)])
hol('junet',[('hf_jun','Juneteenth flag on a stand','june nineteenth freedom emancipation',lambda:flag8('jun',.18,1.6),None)])
for _k,(_n,_a,_C) in NAT.items():
    if _a:hol('nat_'+_k,[('hf_'+_k,_n+' flag on a stand','national day country table flag '+_k,(lambda k,a:lambda:flag8(k,.18,a))(_k,_a),None)])
    hol('nat_'+_k,[('hb_'+_k,'Bunting in '+_n+' colors','national day country pennants string '+_k,(lambda C:lambda:xban8(C))(_C),None,'w')])
def xpl8():m=M();cone8(m,1.80,.62,.28,11,.062,46,GRN8,3);L(m,'enamel',[(0,0),(.17,0),(.18,.01),(.10,.05),(.055,.16),(.035,.17),(0,.17)],C=(.10,.22,.14),n=30);return m
LAMP.update(hc_tre=(0,.55),hc_tr2=(0,.55),hc_tr3=(0,.7),hc_tr4=(0,.25),hc_gar=(0,.3),hc_vil=(0,.2),hc_dee=(0,.5),hc_ico=(0,.6),hc_sta=(0,.7),hc_arc=(0,.35),hm_moo=(0,.35),hh_lan=(0,.7),ha_lan=(0,.8),ha_rab=(0,.35))
KIT2+=KIT12[K83:]
