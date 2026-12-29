"""A pool and tennis club: the big pool with its lanes, the children's pool, nets, high chairs, ball carts, lockers, the front desk and the pump room."""
K84=len(KIT12)
NAV9=(.10,.16,.27);CRT9=(.10,.24,.18);BAL9=(.70,.82,.14);SIL9=(.86,.86,.84)
GL9=dict(N='0,0 0,1 .62,0 .62,1',O='.18,0 0,.2 0,.8 .18,1 .44,1 .62,.8 .62,.2 .44,0 .18,0',D='0,0 0,1 .38,1 .6,.78 .6,.22 .38,0 0,0',I='.12,0 .12,1',V='0,1 .32,0 .64,1',G='.62,.8 .44,1 .18,1 0,.8 0,.2 .18,0 .44,0 .62,.2 .62,.46 .36,.46',F='0,0 0,1 .54,1|0,.52 .44,.52',T='.3,0 .3,1|0,1 .6,1')
GL9.update({'5':'.54,1 .06,1 .02,.56 .38,.58 .56,.4 .56,.18 .38,0 .0,.06','4':'.44,0 .44,1 0,.32 .6,.32','1':'.04,.8 .26,1 .26,0'});GW9=dict(I=.24,V=.64,G=.62,N=.62,O=.62,D=.60,F=.54,T=.60);GW9.update({'5':.56,'4':.60,'1':.34,' ':.34})
def lift9(m):   # the stone edge stands a little above the paving round it, and the tiles below it reach up to it
    def up(P,y0):P=np.array(P,float);P[np.abs(P[:,1]-y0)<1e-6,1]=.062;return P
    for k,y0 in(('stone',.045),('gloss',.03)):m.p[k]=[(up(q[0],y0),*q[1:]) for q in m.p[k]]
    return m
def mark9(m,txt,x,z,ry,h=.15,y=.0645,ring=0):   # words let into the edge of a pool, white on blue tile, to be read from the deck
    W=(.95,.95,.93);BL=(.10,.26,.50);w=sum(GW9[c]+.24 for c in txt)*h-.24*h;c,s=np.cos(ry),np.sin(ry);tot=w+(h*2.1 if ring else 0)
    P=lambda L,yy:np.array([(x+a*c+b*s,yy,z-a*s+b*c) for a,b in L])
    def poly(L,C,yy):L=np.array(L);F=[[0,i+1,i] for i in range(1,len(L)-1)];Q=P(L,yy);n=np.cross(Q[F[0][1]]-Q[0],Q[F[0][2]]-Q[0]);F=[f[::-1] for f in F] if n[1]<0 else F;m.add('gloss',Q,np.array(F),L*3.,C,np.tile([0.,1.,0.],(len(L),1)))
    def seg(a,b,t,C,yy):
        a,b=np.array(a),np.array(b);d=(b-a)/np.hypot(*(b-a));n=np.array([-d[1],d[0]])*t/2;a=a-d*t*.5;b=b+d*t*.5;poly([a-n,b-n,b+n,a+n],C,yy)
    poly([(-tot/2-.06,-h/2-.05),(tot/2+.06,-h/2-.05),(tot/2+.06,h/2+.05),(-tot/2-.06,h/2+.05)],BL,y);u=-tot/2
    if ring:   # a diver, crossed out
        r=h*.80;q=np.linspace(0,2*pi,13);cx=u+r;R=(.80,.14,.12);poly([(cx+r*np.cos(t),r*np.sin(t)) for t in q[:-1]],W,y+.0022);K=(.08,.10,.12)
        seg((cx-.42*r,-.34*r),(cx+.14*r,.10*r),.20*r,K,y+.0044);seg((cx+.14*r,.10*r),(cx+.5*r,.44*r),.12*r,K,y+.0044);poly([(cx+.30*r+.15*r*np.cos(t),.02*r+.15*r*np.sin(t)) for t in q[:-1:2]],K,y+.0044)
        [seg((cx+.9*r*np.cos(a),.9*r*np.sin(a)),(cx+.9*r*np.cos(b),.9*r*np.sin(b)),.16*r,R,y+.0066) for a,b in zip(q,q[1:])];seg((cx-.6*r,-.6*r),(cx+.6*r,.6*r),.13*r,R,y+.0066);u+=h*2.1
    for ch in txt:
        for st in GL9.get(ch,'').split('|'):
            L=[tuple(float(v) for v in p.split(',')) for p in st.split()]
            for a,b in zip(L,L[1:]):seg((u+a[0]*h,(.5-a[1])*h),(u+b[0]*h,(.5-b[1])*h),.16*h,W,y+.0022)
        u+=(GW9[ch]+.24)*h
def lapp():   # 25 metres, five ropes, six lanes
    P=rrect(25.0,12.5,.12);m=lift9(pool(P,1.75,None,False,None,.62));LW=12.5/6
    for i in range(6):
        z=-6.25+LW*(i+.5);X(m,'matte',22.0,.006,.22,(0,-1.744,z),(.08,.17,.34));[X(m,'matte',.22,.006,.9,(s*11.0,-1.744,z),(.08,.17,.34)) for s in(-1,1)];[X(m,'matte',.006,.62,.22,(s*12.495,-.95,z),(.08,.17,.34)) for s in(-1,1)]
    for i in range(1,6):
        z=-6.25+LW*i;C=[(.95,.95,.93),(.16,.34,.62)] if i in(1,5) else [(.95,.95,.93),(.76,.18,.14)] if i==3 else [(.95,.95,.93),(.90,.72,.16)];bar7(m,'steel',(-12.5,-.09,z),(12.5,-.09,z),.005)
        n=50
        for k in range(n):x=-12.0+24.0*(k+.5)/n;c=C[1] if k<6 or k>=n-6 else C[k%2];bar7(m,'plas',(x-.238,-.10,z),(x+.238,-.10,z),.05,c,7)
    for s in(-1,1):
        for q in(-1,1):   # rails to climb out by, near the corners
            o=M();[T(o,'steel',[(a*.23,-.95,.05),(a*.23,.10,.05),(a*.23,.70,.0),(a*.23,.80,-.22),(a*.23,.55,-.44),(a*.23,.04,-.46)],.021,10,k=8) for a in(-1,1)];[X(o,'steel',.46,.03,.08,(0,y,.05)) for y in(-.25,-.52,-.80)];m.merge(o,(s*9.6,0,q*6.25),ry=0 if q<0 else pi)
    for q,ry in((1,0),(-1,pi)):   # how deep it is, no more than 25 feet apart all round, and no diving
        [mark9(m,'5 FT 4 IN',x,q*6.56,ry) for x in(-11.4,-3.8,3.8,11.4)];[mark9(m,'NO DIVING',x,q*6.56,ry,ring=1) for x in(-7.6,0,7.6)]
    for q,ry in((1,pi/2),(-1,-pi/2)):[mark9(m,'5 FT 4 IN',q*12.81,z,ry) for z in(-2*LW,0,2*LW)]
    for i in range(6):   # blocks to start from
        z=-6.25+LW*(i+.5);X(m,'stone',.62,.36,.52,(-13.02,.225,z),(.80,.80,.77),r=.02);X(m,'plas',.60,.035,.50,(-12.98,.425,z),(.16,.34,.62),r=.01,rz=-.10);T(m,'steel',[(-12.70,.24,z-.18),(-12.62,.24,z-.18),(-12.62,.24,z+.18),(-12.70,.24,z+.18)],.014,8)
    return m
def kidp():
    a=np.linspace(0,2*pi,60,endpoint=False);r=1+.16*np.cos(2*a)+.05*np.cos(3*a);P=np.stack([4.1*r*np.cos(a),2.7*r*np.sin(a)+.35*np.cos(a)**2],1);m=lift9(pool(P,.42,None,False,None,.5));C=(.90,.30,.22)
    for t,tx in((pi/2,'1 FT'),(-pi/2,'1 FT'),(.05,'1 FT'),(pi,'1 FT'),(pi/2+.75,'NO DIVING'),(-pi/2+.75,'NO DIVING')):   # how deep it is, round the edge
        f=lambda t:np.array([4.1*(1+.16*np.cos(2*t)+.05*np.cos(3*t))*np.cos(t),2.7*(1+.16*np.cos(2*t)+.05*np.cos(3*t))*np.sin(t)+.35*np.cos(t)**2]);p=f(t);d=f(t+.02)-f(t-.02);n=np.array([d[1],-d[0]])/np.hypot(*d);mark9(m,tx,p[0]+n[0]*.25,p[1]+n[1]*.25,np.arctan2(n[0],n[1]),h=.13,ring=tx[0]=='N')
    cy(m,'enamel',.09,2.15,(1.5,-.42,.2),WHT,n=20);L(m,'enamel',[(.08,1.60),(1.10,1.66),(1.16,1.72),(.98,1.92),(.55,2.10),(0,2.16)],c=(1.5,0,.2),C=C,n=36);[S(m,'enamel',.13,(1.5+.72*np.cos(t),1.93,.2+.72*np.sin(t)),WHT,sy=.35,n=12) for t in np.arange(6)*pi/3];S(m,'enamel',.16,(1.5,2.13,.2),WHT,sy=.35,n=14)
    [bar7(m,'water',(1.5+1.13*np.cos(t),1.66,.2+1.13*np.sin(t)),(1.5+1.20*np.cos(t),-.10,.2+1.20*np.sin(t)),.006,n=4) for t in np.arange(40)*2*pi/40]
    for x,z,h,c in((-1.6,.5,.55,(.16,.40,.66)),(-2.4,-.3,.42,(.92,.70,.16)),(-.8,-.6,.48,(.24,.56,.36))):   # three stems that spout
        T(m,'enamel',[(x,-.42,z),(x,h,z),(x+.06,h+.18,z),(x+.22,h+.20,z)],.035,10,c,k=6);T(m,'water',[(x+.24,h+.20,z),(x+.44,h+.16,z),(x+.62,-.05,z),(x+.64,-.10,z)],.014,6,k=6)
    return m
def cnet():
    m=M();w=12.8;[(cy(m,'enamel',.042,1.07,(s*w/2,0,0),CRT9,n=16),cy(m,'enamel',.05,.015,(s*w/2,1.07,0),CRT9,n=16)) for s in(-1,1)];f=lambda x:1.07-.155*(1-(2*x/w)**2)
    n=128;[bar7(m,'black',(x,f(x)-.05,0),(x,.02,0),.0022,DGR,3) for x in np.linspace(-w/2+.05,w/2-.05,n)]
    for j in range(1,10):T(m,'black',[(x,f(x)*(j/10.2)+.01,0) for x in np.linspace(-w/2,w/2,9)],.0022,3,DGR)
    P=np.array([(x,f(x)-.03,0) for x in np.linspace(-w/2,w/2,25)]);[beam(m,'canvas',tuple(a),tuple(b),.018,.065,WHT) for a,b in zip(P[:-1],P[1:])];X(m,'canvas',.05,.90,.014,(0,.455,0),WHT)
    X(m,'steel',.07,.12,.09,(w/2+.075,.80,0));T(m,'steel',[(w/2+.11,.80,.02),(w/2+.11,.80,.08),(w/2+.13,.92,.09)],.007,6);return m
def umpc():
    m=M();C=CRT9;[bar7(m,'enamel',(x*1.45,0,z),(x,1.52,z*.42 if z>0 else z*.75),.021,C,10) for x in(-.30,.30) for z in(.62,-.62)]
    [X(m,'enamel',.80-.055*i,.035,.10,(0,.26+.26*i,.565-.066*i),C) for i in range(5)];[bar7(m,'enamel',(x*1.2,.72,.45),(x*1.2,.72,-.545),.014,C) for x in(-.30,.30)]
    X(m,'oak',.62,.035,.52,(0,1.545,0),TK,r=.012);[X(m,'oak',.58,.075,.022,(0,1.74+.13*i,-.27-.022*i),TK,r=.008,rx=-.17) for i in range(3)];[T(m,'enamel',[(x,1.52,.24),(x,1.80,.24),(x,1.84,.20),(x,1.84,-.24),(x*.96,2.10,-.33)],.017,8,C,k=5) for x in(-.33,.33)];X(m,'oak',.34,.02,.22,(.44,1.87,.10),TK,r=.008);X(m,'enamel',.56,.03,.14,(0,1.14,.42),C);return m
def lgrd(um=True):
    m=M();W=(.95,.95,.93);[bar7(m,'white',(x*1.35,0,z),(x,1.62,z*.45 if z>0 else z*.8),.040,W,8) for x in(-.36,.36) for z in(.72,-.60)]
    [X(m,'white',.94-.05*i,.045,.11,(0,.30+.29*i,.655-.07*i),W) for i in range(5)];X(m,'white',.84,.045,.62,(0,1.66,.02),W,r=.012);[X(m,'white',.80,.10,.028,(0,1.86+.16*i,-.30-.028*i),W,r=.008,rx=-.17) for i in range(3)];[(X(m,'white',.07,.05,.62,(x,1.95,-.02),W,r=.012),X(m,'white',.05,.28,.05,(x,1.81,.24),W)) for x in(-.41,.41)];X(m,'white',.80,.04,.16,(0,1.24,.46),W)
    o=M();T(o,'plas',[(0,-.42,0),(0,0,0),(0,.42,0)],.062,14,(.80,.14,.10));[S(o,'plas',.062,(0,s*.42,0),(.80,.14,.10),n=14) for s in(-1,1)];m.merge(o,(.50,1.42,.10),rx=.12);T(m,'black',[(.50,1.86,.14),(.46,1.98,.10),(.42,1.98,.05)],.008,6,DGR)
    if um:
        cy(m,'alu',.018,1.62,(-.30,1.66,-.32),n=12);R=1.05;y=3.24
        for i in range(8):
            a,b=i*pi/4,(i+1)*pi/4;P=np.array([(-.30,y+.24,-.32),(-.30+R*np.cos(a),y-.10,-.32+R*np.sin(a)),(-.30+R*np.cos(b),y-.10,-.32+R*np.sin(b))]);_two(m,'canvas',P,np.array([[0,2,1]]),np.array([[.5,1],[0,0],[1,0]]),(.86,.18,.14) if i%2 else W,off=.006);bar7(m,'alu',(-.30,y+.215,-.32),(-.30+R*.97*np.cos(a),y-.11,-.32+R*.97*np.sin(a)),.005,n=4)
    return m
def bcart():
    m=M();[bar7(m,'steel',(x,.10,z),(x,.94,z),.011) for x in(-.24,.24) for z in(-.19,.19)];[S(m,'black',.045,(x,.045,z),DGR,sx=.5,n=12) for x in(-.24,.24) for z in(-.19,.19)]
    for y in(.50,.94):T(m,'steel',[(-.24,y,-.19),(.24,y,-.19),(.24,y,.19),(-.24,y,.19),(-.24,y,-.19)],.009,6)
    [bar7(m,'steel',(x,.50,z),(x,.94,z),.003,n=4) for x in np.linspace(-.20,.20,9) for z in(-.19,.19)];[bar7(m,'steel',(x,.50,z),(x,.94,z),.003,n=4) for z in np.linspace(-.15,.15,7) for x in(-.24,.24)];X(m,'steel',.48,.008,.38,(0,.50,0))
    g=rnd(5)
    for y in(.54,.60,.66,.72,.77):[S(m,'gloss',.033,(x+g.uniform(-.008,.008),y+g.uniform(0,.015),z+g.uniform(-.008,.008)),BAL9,n=8) for x in np.linspace(-.20,.20,7) for z in np.linspace(-.15,.15,5)]
    return m
def bmach():
    m=M();X(m,'plas',.46,.44,.52,(0,.33,0),(.88,.88,.86),r=.05);X(m,'plas',.47,.05,.53,(0,.30,0),NAV9,r=.012);[cy(m,'black',.10,.05,(s*.255-.025,.10,-.14),DGR,n=20,rz=-pi/2) for s in(-1,1)];X(m,'black',.30,.10,.05,(0,.06,.20),DGR);X(m,'black',.20,.16,.03,(0,.40,.262),DGR);cy(m,'black',.05,.05,(0,.40,.262),DGR,n=20,rx=pi/2)
    L(m,'plas',[(.15,.55),(.17,.56),(.36,.80),(.375,.80),(.18,.545),(.15,.54)][::-1],C=NAV9,n=36);g=rnd(3);[S(m,'gloss',.033,(r*np.cos(a),.60+r*.42+g.uniform(0,.02),r*np.sin(a)),BAL9,n=8) for r,k in((0,1),(.07,6),(.14,12),(.21,18),(.27,23)) for a in np.arange(k)*2*pi/k];T(m,'steel',[(-.18,.40,-.26),(-.18,.86,-.42),(.18,.86,-.42),(.18,.40,-.26)],.012,8,k=5);return m
def cbnc():   # a bench by the court with an awning
    m=M();C=WHT;[(T(m,'enamel',[(s*.92,0,.34),(s*.92,.42,.30),(s*.92,.44,-.18),(s*.92,1.25,-.36),(s*.92,2.02,-.40),(s*.92,2.06,-.30),(s*.92,1.96,.58)],.022,10,C,k=6),bar7(m,'enamel',(s*.92,0,-.42),(s*.92,1.25,-.36),.020,C)) for s in(-1,1)]
    [X(m,'oak',1.86,.026,.088,(0,.455-.006*i,.27-.10*i),TK,r=.008) for i in range(5)];[X(m,'oak',1.86,.088,.024,(0,.58+.125*i,-.200-.030*i),TK,r=.008,rx=-.22) for i in range(3)]
    n=14
    for i in range(n):x0,x1=-1.0+2.0*i/n,-1.0+2.0*(i+1)/n;P=np.array([(x0,2.10,-.40),(x1,2.10,-.40),(x1,1.98,.60),(x0,1.98,.60),(x0,1.83,.61),(x1,1.83,.61)]);_two(m,'canvas',P,np.array([[0,2,1],[0,3,2],[3,5,2],[3,4,5]]),np.array([[0,0],[.14,0],[.14,1],[0,1],[0,1.2],[.14,1.2]]),WHT if i%2 else CRT9,off=.006)
    return m
def rrack():
    m=M();X(m,'oak',1.30,.09,.022,(0,.30,.011),TK,r=.006);X(m,'oak',1.30,.09,.022,(0,-.26,.011),TK,r=.006)
    for i,c in enumerate((RED,NAV9,(.94,.94,.92),(.12,.42,.36),(.88,.62,.14))):
        x=-.50+.25*i;[bar7(m,'brass',(x+s*.045,.30,.02),(x+s*.045,.30,.085),.006) for s in(-1,1)];o=M();racq(o,(0,0,0),0,c,.128,.68);m.merge(o,(x,-.36,.062),rx=-pi/2)
    return m
def strng():
    m=M();cy(m,'black',.26,.03,(0,0,0),DGR,n=30);cy(m,'alu',.045,.92,(0,.03,0),n=20);X(m,'enamel',.40,.09,.30,(0,.98,0),(.16,.30,.52),r=.03);X(m,'alu',.62,.03,.10,(0,1.05,0));[bar7(m,'alu',(x,1.05,z),(x,1.14,z),.012) for x in(-.26,.26) for z in(-.03,.03)];racq(m,(0,1.15,-.24),0,RED,.13,.68);X(m,'enamel',.12,.16,.16,(.36,1.03,.0),NAV9,r=.02);X(m,'black',.06,.03,.05,(.36,1.13,0),DGR);cy(m,'steel',.03,.05,(.36,1.03,.10),n=16,rx=pi/2);X(m,'plas',.34,.03,.24,(0,.62,.10),(.86,.86,.84),r=.02);[cy(m,'gloss',.05,.05,(x,.635,.10),c,n=18) for x,c in((-.09,(.93,.86,.56)),(.06,(.94,.94,.94)))];return m
def cupt(h=.34,C=SIL9,w=1.,base=True,n=32,sm=2):
    m=M();y=0
    if base:cy(m,'walnut',.075*w,.05,(0,0,0),(.6,.45,.35),n=26);X(m,'alu',.05*w,.022,.003,(0,.027,.0755*w),(.95,.86,.6));y=.05
    s=(h-y)/.29;L(m,'alu',[(0,y),(.052*w,y),(.050*w,y+.010*s),(.016*w,y+.030*s),(.013*w,y+.070*s),(.026*w,y+.082*s),(.012*w,y+.094*s),(.050*w,y+.130*s),(.082*w,y+.190*s),(.086*w,y+.250*s),(.096*w,y+.285*s),(.092*w,y+.290*s),(.078*w,y+.245*s),(.07*w,y+.19*s),(0,y+.14*s)],C=C,n=n,sm=sm);[T(m,'alu',[(q*.082*w,y+.255*s,0),(q*.128*w,y+.275*s,0),(q*.136*w,y+.215*s,0),(q*.10*w,y+.165*s,0),(q*.060*w,y+.150*s,0)],.0055*w,8,C,k=6) for q in(-1,1)];return m
GLD9=(1.0,.80,.42)
def trcab():
    m=M();W,H,D=1.5,1.95,.42;C=TK;X(m,'oak',W,.30,D,(0,.15,0),C,r=.012);X(m,'oak',W,.07,D+.03,(0,H-.035,0),C,r=.012);X(m,'oak',W,H-.3,.02,(0,(H+.3)/2,-D/2+.012),C);[X(m,'oak',.045,H-.33,.045,(x,(H+.24)/2,z),C,r=.008) for x in(-W/2+.023,0,W/2-.023) for z in(-D/2+.03,D/2-.023)]
    for y in(.86,1.38):X(m,'clear',W-.08,.010,D-.06,(0,y,0))
    [X(m,'clear',W/2-.06,H-.42,.005,(s*W/4,(H+.24)/2,D/2-.02)) for s in(-1,1)];[cy(m,'brass',.010,.02,(s*.05,1.05,D/2-.005),n=12,rx=pi/2) for s in(-1,1)]
    for x,y,h,c,w in((-.50,.30,.42,SIL9,1.15),(-.18,.30,.30,GLD9,.9),(.22,.30,.36,GLD9,1.),(.54,.30,.30,SIL9,.9),(-.56,.866,.26,GLD9,.8),(-.24,.866,.36,SIL9,1.),(.20,.866,.28,SIL9,.85),(.52,.866,.34,GLD9,.95),(-.46,1.386,.30,SIL9,.9),(.0,1.386,.24,GLD9,.7) if 0 else (-.16,1.386,.24,GLD9,.7),(.26,1.386,.32,GLD9,.9),(.56,1.386,.24,SIL9,.7)):m.merge(cupt(h,c,w,True,16,1),(x,y,-.02))
    [S(m,'glow',.018,(x,H-.085,.05),n=10) for x in(-.4,.4)];return m
def towc():   # rolled towels on a cart
    m=M();C=WHT;[bar7(m,'steel',(x,.09,z),(x,1.02,z),.013) for x in(-.42,.42) for z in(-.24,.24)];[S(m,'black',.05,(x,.05,z),DGR,sx=.5,n=12) for x in(-.42,.42) for z in(-.24,.24)]
    for y in(.22,.58,.94):X(m,'oak',.90,.025,.54,(0,y,0),TK,r=.008)
    CC=((.93,.92,.88),(.30,.48,.60),(.93,.92,.88))
    for j,y in enumerate((.235,.595)):
        for r_,k in((0,7),(1,6),(2,5)):
            for i in range(k):x=(i-(k-1)/2)*.115;yy=y+.056+r_*.098;cy(m,'terry',.055,.48,(x,yy,-.24),CC[(i+r_+j)%3],n=16,rx=pi/2);T(m,'terry',[(x+.04*np.cos(t)*(1-t/16),yy+.04*np.sin(t)*(1-t/16),.243) for t in np.linspace(0,12,40)],.0045,4,(.72,.72,.70))
    [X(m,'terry',.34,.045,.24,(x,.975+.046*i,0),CC[(i+(x>0))%3],r=.02) for x in(-.22,.22) for i in range(3)];T(m,'steel',[(-.42,.98,-.24),(-.52,1.04,-.24),(-.52,1.04,.24),(-.42,.98,.24)],.012,8,k=5);return m
def lockb():   # four tall lockers with slats, benches of wood
    m=M();W,H,D=1.52,2.0,.50;C=WHT;X(m,'white',W-.03,.09,D-.05,(0,.045,-.01),(.5,.5,.5));X(m,'white',W,H-.12,D-.03,(0,.09+(H-.12)/2,-.015),C,r=.006);X(m,'white',W+.03,.04,D+.02,(0,H-.02,0),C,r=.012);w=W/4
    for i in range(4):
        x=-W/2+w*(i+.5);z=D/2-.016
        for a,b,cx,cyy in((.055,H-.22,x-w/2+.036,1.04),(.055,H-.22,x+w/2-.036,1.04)):X(m,'white',a,b,.022,(cx,cyy,z),C,r=.005)
        [X(m,'white',w-.03,.07,.022,(x,y,z),C,r=.005) for y in(.19,1.04,1.89)]
        for y0,y1 in((.24,.99),(1.09,1.84)):[X(m,'white',w-.13,.034,.010,(x,y,z),C,r=.003,rx=.55) for y in np.arange(y0+.02,y1,.042)]
        cy(m,'brass',.013,.024,(x+w/2-.036,1.04,z+.012),n=14,rx=pi/2);X(m,'brass',.05,.03,.003,(x,1.89,z+.0125))
    return m
def lbnc():
    m=M();[X(m,'oak',1.6,.032,.105,(0,.445,-.12+.12*i),TK,r=.010) for i in range(3)];[(X(m,'enamel',.05,.022,.34,(s*.62,.418,0),WHT),[bar7(m,'enamel',(s*.62,.41,q*.12),(s*.62,.008,q*.16),.018,WHT) for q in(-1,1)],bar7(m,'enamel',(s*.62,.16,-.145),(s*.62,.16,.145),.012,WHT)) for s in(-1,1)];return m
def cabna():
    m=M();W,D,H=2.5,2.1,2.35;C=WHT;[X(m,'oak',.075,H,.075,(x*W/2,H/2,z*D/2),C,r=.01) for x in(-1,1) for z in(-1,1)];[X(m,'oak',W,.09,.06,(0,H-.05,z*D/2),C) for z in(-1,1)];[X(m,'oak',.06,.09,D,(x*W/2,H-.05,0),C) for x in(-1,1)]
    n=16;ap=(0,H+.62,0);per=[(-W/2-.06+(W+.12)*i/n,-D/2-.06) for i in range(n)]+[(W/2+.06,-D/2-.06+(D+.12)*i/12) for i in range(12)]+[(W/2+.06-(W+.12)*i/n,D/2+.06) for i in range(n)]+[(-W/2-.06,D/2+.06-(D+.12)*i/12) for i in range(12)]
    for i in range(len(per)):
        a,b=per[i],per[(i+1)%len(per)];P=np.array([ap,(a[0],H,a[1]),(b[0],H,b[1]),(a[0],H-.20,a[1]),((a[0]+b[0])/2,H-.25,(a[1]+b[1])/2),(b[0],H-.20,b[1])]);_two(m,'canvas',P,np.array([[0,2,1],[1,4,3],[1,2,4],[2,5,4]]),np.array([[.5,1],[0,.2],[.15,.2],[0,0],[.07,0],[.15,0]]),NAV9 if i%2 else C,off=.006)
    for x in(-1,1):   # curtains drawn back
        for z in(-1,1):
            u,v,F=grid(26,8);w=.17*(1-.45*np.exp(-((v-.42)/.13)**2));P=np.stack([x*(W/2-.05)+.045*np.sin(u*30)*(1-.5*np.exp(-((v-.42)/.13)**2)),H-.12-v*(H-.18),z*(D/2-.06-w)+(u-.5)*2*w*z*1.0],1);_two(m,'linen',P,F,np.stack([u*.6,v*2],1),C,off=.004);ring(m,'rope' if 0 else 'cord',.075,.010,(x*(W/2-.05),H-.12-.42*(H-.18),z*(D/2-.06-.10)),(.86,.78,.6),18,q=6)
    X(m,'oak',1.75,.10,1.45,(0,.22,-.12),TK,r=.01);[X(m,'oak',.08,.17,.08,(x*.80,.085,-.12+z*.64),TK) for x in(-1,1) for z in(-1,1)];X(m,'linen',1.72,.17,1.42,(0,.355,-.12),(.95,.94,.90),r=.05,seg=.12);[X(m,'linen',.52,.40,.15,(-.57+.57*i,.62,-.68),(NAV9,(.95,.94,.90),NAV9)[i],r=.06,seg=.09,rx=-.28) for i in range(3)];return m
def cumb():   # a big umbrella that hangs from an arm
    m=M();X(m,'stone',.95,.09,.95,(-1.75,.045,0),(.50,.50,.49),r=.02);cy(m,'alu',.042,2.62,(-1.75,.09,0),(.5,.5,.5),n=18);T(m,'alu',[(-1.75,1.55,0),(-1.1,2.42,0),(-.3,2.90,0),(0,2.92,0)],.030,10,(.5,.5,.5),k=8);cy(m,'alu',.025,.30,(0,2.62,0),(.5,.5,.5),n=12);R=1.6;C=WHT;y=2.38
    q=[(R*np.cos(a)/max(abs(np.cos(a)),abs(np.sin(a))),R*np.sin(a)/max(abs(np.cos(a)),abs(np.sin(a)))) for a in np.arange(8)*pi/4]
    for i in range(8):
        a,b=q[i],q[(i+1)%8];u,v,F=grid(8,6);e=np.array(a)[None]*(1-u[:,None])+np.array(b)[None]*u[:,None];P=np.c_[e[:,0]*v,y+.36*(1-v)**1.0+.05*np.sin(pi*v)-.05*np.sin(pi*u)*v,e[:,1]*v];n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=F[:,::-1] if n[:,1].mean()<0 else F;_two(m,'canvas',P,F,np.stack([u*1.2,v*1.6],1),C,off=.006)
        P2=np.array([(a[0],y,a[1]),(b[0],y,b[1]),(b[0],y-.16,b[1]),(a[0],y-.16,a[1])]);_two(m,'canvas',P2,np.array([[0,2,1],[0,3,2]]),np.array([[0,0],[1.2,0],[1.2,.16],[0,.16]]),C,off=-.006);bar7(m,'alu',(0,y+.33,0),(a[0]*.98,y-.02,a[1]*.98),.009,(.5,.5,.5),5)
    return m
def oshow():
    m=M();X(m,'stone',1.1,.05,1.1,(0,.025,0),(.62,.60,.56),r=.01);[X(m,'oak',.088,.02,1.0,(-.45+.10*i,.06,0),TK,r=.004) for i in range(10)];X(m,'oak',.13,2.25,.13,(0,1.15,-.38),TK,r=.012);X(m,'enamel',.15,.03,.15,(0,2.285,-.38),NAV9,r=.008)
    T(m,'steel',[(0,1.0,-.30),(0,2.10,-.30),(0,2.18,-.22),(0,2.18,.02)],.013,10,k=6);cy(m,'steel',.105,.014,(0,2.155,.05),n=30);cy(m,'steel',.02,.03,(0,2.165,.05),n=14);cy(m,'steel',.028,.035,(0,1.12,-.315),n=18,rx=pi/2);[X(m,'steel',.10,.012,.012,(0,1.12,-.27))];T(m,'steel',[(0,.40,-.315),(0,.40,-.24),(0,.34,-.20)],.012,8,k=5);cy(m,'steel',.02,.03,(0,.52,-.315),n=14,rx=pi/2);[T(m,'brass',[(s*.066,1.62,-.38),(s*.11,1.60,-.38),(s*.12,1.65,-.38)],.006,6,k=4) for s in(-1,1)];return m
def slide9():   # a curved water slide with its ladder
    m=M();C=(.24,.50,.68);t=np.linspace(0,1,26);cx=np.stack([.9*np.sin(t*1.5)*t,2.02-1.72*(1-(1-t)**1.5)*.98,-1.35+2.9*t],1);d=np.gradient(cx,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);s=np.cross(d,[0,1,0]);s/=np.linalg.norm(s,axis=1,keepdims=True);up=np.cross(s,d);a=np.linspace(-1.25,1.25,11);P=(cx[:,None]+s[:,None]*(np.sin(a)*.32)[None,:,None]+up[:,None]*((1-np.cos(a))*.30)[None,:,None]).reshape(-1,3);n,k=26,11;i=np.arange(n*k).reshape(n,k);q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);F=np.r_[q[:,[0,1,2]],q[:,[0,2,3]]];nn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=F[:,::-1] if nn[:,1].mean()<0 else F;_two(m,'gloss',P,F,np.stack([np.repeat(t,k),np.tile(a,n)],1),C,off=.022)
    for e in(0,10):T(m,'gloss',P.reshape(n,k,3)[::3,e],.020,8,C,k=3)
    for x in(-.27,.27):T(m,'steel',[(x,0,-2.05),(x,1.98,-1.45),(x,2.62,-1.35),(x,2.66,-1.20),(x,2.18,-.85)],.020,10,k=6);bar7(m,'steel',(x,0,-1.10),(x,1.98,-1.25),.020)
    [X(m,'steel',.54,.03,.11,(0,.24+.25*i,-1.98+.0765*i)) for i in range(7)];X(m,'gloss',.56,.03,.30,(0,1.985,-1.38),C);p=cx[17];bar7(m,'steel',(p[0],0,p[2]),(p[0],p[1]-.02,p[2]),.024);p=cx[10];bar7(m,'steel',(p[0],0,p[2]),(p[0],p[1]-.02,p[2]),.024);return m
def fdesk():
    m=M();W,D,H=2.4,.72,1.08;C=WHT;X(m,'white',W,H-.12,.05,(0,(H-.12)/2+.08,D/2-.05),C);[X(m,'white',.05,H-.12,D-.06,(s*(W/2-.025),(H-.12)/2+.08,-.02),C) for s in(-1,1)];X(m,'white',W-.06,.08,D-.12,(0,.04,-.01),(.45,.45,.45));X(m,'grain' if 0 else 'marble' if 0 else 'ctop',W+.10,.04,.36,(0,H-.02,D/2-.12),(.96,.95,.93),r=.008);X(m,'white',W-.06,.035,.56,(0,.74,-.08),WHT,r=.006)
    n=26;[X(m,'white',.030,H-.28,.022,(-W/2+.09+(W-.18)*i/(n-1),(H-.12)/2+.08,D/2-.015),C,r=.008) for i in range(n)];[X(m,'white',W,.05,.035,(0,y,D/2-.012),C,r=.006) for y in(.105,H-.065)];[X(m,'white',.42,.60,.50,(s*.92,.41,-.08),C) for s in(-1,1)];[(X(m,'white',.38,.17,.02,(s*.92,.20+.19*i,-.335),C,r=.004),bar(m,s*.92,.24+.19*i,-.345,.10,o=-.02)) for s in(-1,1) for i in range(3)]
    cy(m,'brass',.040,.012,(.75,H,.30),n=24);S(m,'brass',.036,(.75,H+.012,.30),sy=.8,n=18);S(m,'brass',.007,(.75,H+.046,.30),n=10);return m
def kickb():
    m=M();[X(m,'oak',.03,.62,.36,(x,.31,0),TK,r=.006) for x in(-.55,.55)];X(m,'oak',1.10,.025,.36,(0,.08,0),TK);X(m,'oak',1.10,.03,.03,(0,.58,-.16),TK);CC=(RED,(.16,.40,.66),(.92,.72,.16),(.24,.56,.36))
    for i in range(9):
        Q=[(-.14,0),(.14,0),(.14,.30)]+[(.14*np.cos(t),.30+.12*np.sin(t)) for t in np.linspace(.2,pi-.2,8)]+[(-.14,.30)];upr(m,'plas',Q,-.013,.026,CC[i%4],r=.006,c=(-.36 if i<9 else 0,.095,-.13+.032*i))
    for i in range(6):T(m,'plas',[(-.05+.115*(i%5) if 0 else .06+.085*i,.095,.02*((i%3)-1)),(.07+.080*i,.80,.05*((i%3)-1)),(.10+.074*i,1.50,.10*((i%3)-1))],.032,10,CC[(i+1)%4],k=4)
    return m
def filt9():   # what keeps a big pool clean: two pumps, two round filters, a tub of salt
    m=M();X(m,'concr',2.7,.10,1.15,(0,.05,0),(.72,.72,.70),r=.01);W=(.90,.90,.88);PB=(.20,.36,.52)
    for x in(-.85,.15):L(m,'plas',[(0,.16),(.36,.18),(.42,.30),(.43,.80),(.40,.98),(.26,1.13),(.08,1.18),(0,1.18)],c=(x,0,-.12),C=(.16,.30,.42),n=36,sm=2);cy(m,'plas',.30,.08,(x,.10,-.12),DGR,n=30);[cy(m,'plas',.425+.010,.02,(x,y,-.12),(.13,.25,.36),n=36) for y in(.36,.72)];cy(m,'plas',.085,.12,(x,1.16,-.12),DGR,n=22);X(m,'plas',.34,.035,.05,(x,1.30,-.12),DGR,r=.012);cy(m,'gloss',.032,.02,(x+.10,1.21,-.02),W,n=16,rx=pi/2)
    for x in(-.85,.15):cy(m,'plas',.13,.24,(x,.12,.38),DGR,n=24);cy(m,'clear',.115,.03,(x,.36,.38),n=24);cX(m,'enamel',.095,.34,x+.30,.24,.38,PB,n=22);[X(m,'enamel',.30,.006,.012,(x+.31,.24+.097*np.sin(t),.38+.097*np.cos(t)),PB) for t in np.arange(8)*pi/4];X(m,'black',.12,.08,.10,(x+.32,.35,.38),DGR,r=.01)
    P=lambda p,r=.034:T(m,'plas',p,r,12,W,k=8)
    for x in(-.85,.15):P([(x,.42,.38),(x,.62,.38),(x,.80,.40),(x+.02,1.24,.10),(x+.05,1.24,-.12)]);P([(x-.06,1.24,-.12),(x-.30,1.24,-.12),(x-.42,1.30,-.35),(x-.42,1.55,-.46)])
    P([(-1.30,1.55,-.46),(-.27,1.55,-.46),(.8,1.55,-.46),(1.25,1.55,-.46),(1.30,1.45,-.46),(1.30,.6,-.46),(1.30,.08,-.46)],.042);P([(-1.2,.24,.50) if 0 else (-1.26,.08,.38),(-1.25,.20,.38),(-1.1,.24,.38),(-.98,.24,.38)])
    [(cy(m,'plas',.055,.06,(x,1.52,-.46),PB,n=18),X(m,'plas',.03,.10,.16,(x,1.62,-.46),RED,r=.01)) for x in(-.27,.45)]
    L(m,'plas',[(0,.10),(.25,.10),(.27,.14),(.27,.70),(.25,.74),(.27,.76),(.27,.80),(0,.80)],c=(1.0,0,.12),C=(.86,.88,.90),n=32);cy(m,'plas',.275,.05,(1.0,.80,.12),PB,n=32);X(m,'plas',.30,.38,.12,(.98,1.22,-.44),W,r=.02);X(m,'black',.16,.09,.01,(.98,1.30,-.378),DGR);[cy(m,'gloss',.012,.01,(.92+.06*i,1.18,-.376),c,n=12,rx=pi/2) for i,c in enumerate(((.2,.7,.3),(.9,.7,.2),(.8,.2,.15)))];X(m,'black',.03,.03,.07,(.98,1.0,-.44) if 0 else (.98,1.02,-.44),DGR);return m
def flood9():
    m=M();C=CRT9;cy(m,'concr',.22,.10,(0,0,0),(.75,.75,.73),n=24);cy(m,'enamel',.075,6.4,(0,.1,0),C,r2=.045,n=16);X(m,'enamel',1.5,.07,.07,(0,6.46,0),C)
    for x in(-.52,.52):o=M();X(o,'enamel',.62,.40,.14,(0,0,0),C,r=.02);X(o,'glow',.54,.32,.01,(0,0,.072));m.merge(o,(x,6.62,.14),rx=.62)
    return m
def fenc9():   # one bay of a court fence with its green windbreak
    m=M();W,H=3.0,3.0;C=(.08,.09,.09);[(cy(m,'enamel',.030,H,(s*W/2,0,0),C,n=12),S(m,'enamel',.034,(s*W/2,H,0),C,n=10)) for s in(-1,1)];[bar7(m,'enamel',(-W/2,y,0),(W/2,y,0),.017,C) for y in(.05,1.55,H-.03)]
    k=.10;L_=H-.08
    for d in(1,-1):
        for c in np.arange(-L_,W,k*1.42):   # wires that cross
            x0,x1=max(0,c),min(W,c+L_)
            if x1-x0>.05:q=lambda x:(-W/2+x if d>0 else W/2-x,.05+(x-c),.002*d);bar7(m,'enamel',q(x0),q(x1),.0021,C,3)
    u,v,F=grid(12,2);P=np.stack([-W/2+.03+u*(W-.06),.10+v*1.75,.012+.006*np.sin(u*40)],1);_two(m,'canvas',P,F,np.stack([u*3,v*1.8],1),(.12,.30,.22),off=.012);return m
def wdisp():
    m=M();X(m,'oak',.50,.80,.42,(0,.40,0),TK,r=.012);X(m,'oak',.54,.03,.46,(0,.815,0),TK,r=.008);[X(m,'oak',.44,.33,.014,(0,.22+.37*i,.212),TK,r=.006) for i in range(2)];L(m,'clear',[(0,.835),(.13,.835),(.145,.85),(.145,1.16),(.12,1.20),(.12,1.205),(.138,1.16),(.138,.852),(0,.842)],c=(-.06,0,-.02),n=30);cy(m,'water',.134,.24,(-.06,.845,-.02),n=28);[cy(m,'gloss',.032,.006,(-.06+.07*np.cos(a),1.082,-.02+.07*np.sin(a)),(.94,.80,.22),n=16) for a in(.3,2.2,4.2)];cy(m,'oak',.135,.02,(-.06,1.205,-.02),TK,n=28);S(m,'oak',.018,(-.06,1.235,-.02),TK,n=12);T(m,'steel',[(-.06,.89,.12),(-.06,.89,.17),(-.06,.875,.18)],.010,8,k=4);X(m,'steel',.012,.035,.03,(-.06,.915,.165));[L(m,'clear',[(0,.83),(.028,.83),(.034,.92),(.031,.92),(.025,.836),(0,.836)],c=(x,0,z),n=18) for x,z in((.14,.10),(.21,.06),(.14,-.02),(.21,-.09))];return m
def tball():m=M();o=M();cy(o,'clear',.038,.20,(0,0,0),n=26);cy(o,'plas',.039,.012,(0,.20,0),(.14,.36,.60),n=26);cy(o,'alu',.0385,.008,(0,0,0),n=26);[S(o,'gloss',.0325,(0,.036+.065*i,0),BAL9,n=14) for i in range(3)];m.merge(o);[S(m,'gloss',.033,p,BAL9,n=16) for p in((.10,.033,.03),(.08,.033,-.06))];return m
def bagr():
    m=M();X(m,'canvas',.34,.74,.16,(0,.37,0),NAV9,r=.07,seg=.09);X(m,'canvas',.27,.36,.05,(0,.30,.095),(.93,.92,.88),r=.022,seg=.08);T(m,'leather',[(-.06,.72,0),(-.05,.80,0),(.05,.80,0),(.06,.72,0)],.011,8,(.60,.40,.24),k=6);[T(m,'leather',[(s*.10,.66,-.08),(s*.12,.42,-.15),(s*.10,.10,-.08)],.014,6,(.60,.40,.24),k=6) for s in(-1,1)];[bar7(m,'leather',(s*.05,.60,.06),(s*.05,1.0,.0) if 0 else (s*.05,.62,.075),.02,(.6,.4,.24)) for s in(-1,1)]
    for s,c in((-1,RED),(1,(.93,.93,.91))):T(m,'leather',[(s*.07,.66,0),(s*.075,.80,0),(s*.08,.92,0)],.016,10,(.16,.14,.13));S(m,'gloss',.019,(s*.08,.92,0),c,n=10)
    return m
GRN9=['#ffffff','#26443a','#2f4a66','#7a2f33','#c9a46a']
add12('Club','Water',[('tc_p25','Pool with six lanes','club swim lap race big in ground 25 metres yard garden',lapp),('tc_kid','Children’s pool with a mushroom fountain','club splash shallow in ground yard garden play',kidp)]);SINK|={'tc_p25','tc_kid'};KEEP7|={'tc_p25','tc_kid'};YARD7.update(tc_p25='s',tc_kid='s') if 'YARD7' in globals() else None
add12('Club','Outdoor sports',[('tc_net','Tennis net, full size','club court posts yard',cnet),('tc_ump','Umpire’s high chair','club tennis court yard seat',umpc),('tc_crt','Cart full of tennis balls','club court basket practice',bcart),('tc_mch','Tennis ball machine','club court practice',bmach),('tc_bag','Racket bag','club tennis sports bag',bagr),('tc_can','Can of tennis balls','club sports',tball,None),('tc_str','Racket stringing machine','club tennis workshop repair',strng),('tc_kck','Kickboards and pool noodles','club swim pool toys rack',kickb),('tc_sli','Curved pool slide','club swim water yard play',slide9,['#ffffff','#f0c8b8','#cfe3d2'])])
add12('Club','Outdoor sports',[('tc_rck','Five rackets on wooden rails','club tennis wall rack',rrack)],'w')
add12('Club','Fences',[('tc_fen','Tennis court fence with windbreak','club tall wire green yard',fenc9)])
add12('Club','Outdoor lights',[('tc_flo','Tall court lights','club tennis floodlight pole yard',flood9)])
add12('Club','Garden',[('tc_lfg','Lifeguard’s high chair with umbrella','club swim pool white seat yard',lgrd),('tc_ben','Courtside bench with a striped awning','club tennis seat canopy yard',cbnc,None),('tc_cab','Striped cabana with a daybed','club pool tent canopy lounge yard',cabna,None),('tc_umb','Wide umbrella on an arm','club pool patio shade yard',cumb,['#efece6','#26374a','#2f6652','#b9483c','#e6c36a','#8f9a8b']),('tc_sho','Outdoor shower on a post','club pool deck yard',oshow)])
add12('Club','Storage',[('tc_lok','Four slatted lockers','club changing room hall wooden closet gym',lockb,['#f4f1ea','#e3d3b4','#8fa3a5','#2f4a66','#4e6b58','#3a3a3a']),('tc_trc','Trophy cabinet','club glass case silver cups display',trcab,['#ffffff','#8a5a38','#4a3226']),('tc_tow','Cart of rolled towels','club pool spa linen',towc),('tc_wat','Water stand with glasses','club lemon drinks lobby',wdisp,['#ffffff','#8a5a38'])])
add12('Club','Seating',[('tc_lbn','Changing room bench','club locker gym wooden',lbnc,['#ffffff','#8a5a38'])])
add12('Club','Tables',[('tc_dsk','Front desk with a bell','club reception hotel lobby counter',fdesk,['#f4f1ea','#26443a','#2f4a66','#e3d3b4'])])
add12('Club','Heating and cooling',[('tc_pmp','Pool pumps and filters','club mechanical water plant room utility',filt9)])
add12('Club','Little things',[('tc_cup','Silver cup','club trophy prize shelf',OO(cupt),None),('tc_cu2','Gold cup','club trophy prize shelf',OO(cupt,.28,GLD9,.85),None)],'d')
LAMP.update(tc_flo=(0,1.1),tc_trc=(0,.35))
KIT2+=KIT12[K84:]
