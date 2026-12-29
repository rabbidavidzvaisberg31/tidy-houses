"""For the shepherd's hut on wheels: a bunk over a slatted pen, a corner cupboard, a crook on pegs, woven hazel hurdles, a tin trough. All our own drawing, after everyday farm things."""
from math import sin,cos,pi,hypot,atan2
K100=len(KIT12);_k='shepherd hut farm cottage country wagon '
P_=(.94,.82,.62);PD=(.68,.50,.34);IR=(.10,.10,.11);TN=(.78,.80,.82);WH=(.95,.93,.88);HZ=(.62,.50,.36);HZ2=(.50,.38,.26)
_T0=T;_S0=S
def S(m,mat,r,c,C=(1,1,1),n=12,sy=1):return _S0(m,mat,r,c,C,sy,n=n)
def T(m,mat,p,r,C=(1,1,1),n=6):return _T0(m,mat,p,r,n,C)
def ob(m,w,h,d,x,y,z,C=P_,mat='oak',r=.004):bx6(m,mat,w,h,d,x,y,z,C,r=r)   # foot at y
def hubed():   # a wide bunk that goes from wall to wall, over a pen with a slatted front
    m=M();W,D,H=2.36,1.34,.74;zf=D/2
    for x in(-W/2+.035,-W/6,W/6,W/2-.035):ob(m,.07,H-.05,.07,x,0,zf-.04,P_)
    ob(m,W,.12,.035,0,H-.12,zf-.010,P_);ob(m,W,.07,.05,0,.02,zf-.04,PD);ob(m,W,H-.1,.02,0,.02,-zf+.012,PD);ob(m,W-.02,.03,D-.04,0,H-.05,0,PD);ob(m,W-.02,.02,D-.05,0,.03,0,(.60,.44,.30))
    for x0,x1 in((-W/2+.09,-W/6-.05),(-W/6+.05,W/6-.05),(W/6+.05,W/2-.09)):
        n=6
        for i in range(n):pbx(m,'oak',.034,H-.22,.018,(x0+(x1-x0)*(i+.5)/n,.09+(H-.22)/2,zf-.035),P_)
    g=rnd(3)
    for i in range(3):   # baskets and folded blankets in the pen
        x=(-1,0,1)[i]*W/3
        if i==1:
            for j,C_ in enumerate(((.62,.68,.58),(.86,.80,.66),(.55,.36,.28))):BW(m,'knit',.52,.085,.40,(x,.09+.085*j+.02,.18),C_,r=.035,seg=.13)
        else:BW(m,'rattan',.54,.30,.42,(x,.20,.18),(1,1,1),r=.05,seg=.14);BW(m,'linen',.48,.05,.36,(x,.355,.18),(.92,.88,.80),r=.02,seg=.14)
    BW(m,'cotton',W-.06,.17,D-.07,(0,H+.065,-.005),WH,r=.045,seg=.20)
    BW(m,'wool',W-.58,.085,D-.02,(.27,H+.135,.012),(1,1,1),r=.04,seg=.16,puff=.012);BW(m,'linen',.15,.092,D-.012,(-.56,H+.139,.012),WH,r=.038,seg=.16)
    for z in(-.32,.32):cush(m,.44,.60,.15,(-W/2+.29,H+.225,z),'linen',.05,C=WH) if 0 else BW(m,'linen',.42,.15,.56,(-W/2+.27,H+.225,z),WH,r=.065,seg=.10,puff=.02)
    BW(m,'knit',.55,.045,D-.004,(W/2-.42,H+.195,.014),(.84,.74,.56),r=.02,seg=.15)
    return m
def hucup():   # a small cupboard for bottles and tins, on the wall
    m=M();W,H,D=.44,.62,.19;t=.016
    for s in(-1,1):ob(m,t,H,D,s*(W/2-t/2),0,0,P_)
    for y in(0,H-t,.21,.40):ob(m,W-.004,t,D-.004,0,y,0,P_)
    ob(m,W-.01,H-.01,.010,0,.005,-D/2+.006,PD);ob(m,W+.05,.022,D+.04,0,H,.01,PD)
    g=rnd(8);B_=[(.42,.24,.10),(.22,.36,.26),(.66,.74,.76),(.30,.38,.52)]
    for y in(t,.21+t,.40+t):
        x=-W/2+.045
        while x<W/2-.04:
            r=g.uniform(.016,.026);h=g.uniform(.08,.145)
            if g.rand()<.35:pbx(m,'enamel',2.1*r,h*.8,.055,(x+r,y+h*.4,-.01),[(.70,.22,.16),(.88,.80,.58),(.30,.44,.40)][g.randint(3)])
            else:L(m,'gloss',[(0,0),(r,0),(r,h*.68),(r*.42,h*.82),(r*.42,h),(0,h)],(x+r,y,-.01),B_[g.randint(4)],n=9);cy(m,'linen',r*.36,.016,(x+r,y+h,-.01),(.80,.62,.42),n=7)
            x+=2*r+.014
    ob(m,W-.03,.030,.012,0,.21+t,D/2-.008,PD);ob(m,W-.03,.030,.012,0,.40+t,D/2-.008,PD);ob(m,W-.03,.030,.012,0,t,D/2-.008,PD)
    return m
def hucrk():   # a long crook resting on two pegs, with a hat and a scarf's worth of rope
    m=M();ob(m,1.32,.09,.018,0,.0,0,PD)
    for x in(-.52,-.18,.18,.52):cy(m,'oak',.011,.085,(x,.045,.005),P_,n=8,rx=pi/2)
    T(m,'bark',[(-.86,.080,.06),(.52,.080,.06)],.014,(1.25,1.05,.85),n=8)
    T(m,'matte',[(.52,.080,.06),(.62,.088,.06),(.72,.115,.06),(.785,.165,.06),(.795,.225,.06),(.755,.270,.06),(.695,.275,.06),(.660,.240,.06),(.655,.200,.06),(.640,.182,.06)],.0125,(.80,.70,.52),n=8)
    T(m,'ropeb' if 0 else 'canvas',[(-.18,.055,.05),(-.23,-.05,.05),(-.22,-.19,.05),(-.18,-.24,.052),(-.14,-.19,.05),(-.13,-.05,.05),(-.18,.055,.05)],.012,(.86,.74,.54),n=6)
    return m
def huhur():   # a panel of split hazel woven round upright rods
    m=M();W,H=1.80,1.02;n=10;g=rnd(5)
    X=[-W/2+.03+(W-.06)*i/(n-1) for i in range(n)]
    for i,x in enumerate(X):T(m,'bark',[(x,0 if i%3==0 else .05,0),(x,H+(.05 if i%3==0 else .0)+g.uniform(-.02,.02),0)],.014,(1.5,1.25,1.0),n=6)
    k=22
    for j in range(k):
        y=.09+(H-.12)*j/(k-1);q=1 if j%2 else -1;P=[]
        for i,x in enumerate(X):
            P.append((x,y+g.uniform(-.006,.006),q*.021*(1 if i%2 else -1)))
        c=g.uniform(.80,1.15);T(m,'bark',P,.0155 if j not in(0,k-1) else .018,(1.9*c,1.5*c,1.1*c),n=5)
    return m
def hutrg():   # a long tin trough with rounded ends, half full
    m=M();L0,R_,H=1.05,.26,.42;n=10
    def ring(r,e=0):return [(L0/2+(r)*cos(a),r*sin(a)) for a in np.linspace(-pi/2,pi/2,n)]+[(-L0/2-(r)*cos(a),-r*sin(a)) for a in np.linspace(-pi/2,pi/2,n)]
    def wall_(r0,y0,r1,y1,C,flip=False):
        A,B=ring(r0),ring(r1);N=len(A);V=[];U=[];Nn=[]
        for i in range(N+1):
            a,b=A[i%N],B[i%N];d=np.array([a[0]-np.clip(a[0],-L0/2,L0/2),a[1]]);d=d/max(np.hypot(*d),1e-6)
            for p,y in((a,y0),(b,y1)):V.append((p[0],y,p[1]));U.append((i*.09,y));Nn.append((d[0]*(-1 if flip else 1),0,d[1]*(-1 if flip else 1)))
        F=[];[F.extend(((2*i,2*i+1,2*i+2),(2*i+1,2*i+3,2*i+2))) for i in range(N)];F=np.array(F);F=F[:,::-1] if flip else F;m.add('steel',V,F,U,C,np.array(Nn,float))
    wall_(R_-.02,0,R_,H,TN);wall_(R_-.030,.02,R_-.012,H,(.62,.64,.66),True)
    for y,r in((H,.012),(.27,.007),(.14,.007)):P=[(x,y,z) for x,z in ring(R_-.02+.02*y/H+.002)];T(m,'steel',P+[P[0]],r,TN,n=6)
    P=ring(R_-.02);N=len(P);V=np.array([(0,.30,0)]+[(x,.30,z) for x,z in P]);m.add('water',V,np.array([[0,(i+1)%N+1,i+1] for i in range(N)]),V[:,[0,2]],(1,1,1),np.tile((0,1.,0),(N+1,1)))
    for x in(-.38,.38):pbx(m,'oak',.08,.05,.56,(x,-.0+.025,0),PD) if 0 else None
    return m
def hukit():   # a short kitchen: a deep white sink, two burners, a curtain in front of the shelf
    m=M();W,D,H=1.40,.56,.90;zf=D/2
    for x in(-W/2+.03,.12,W/2-.03):ob(m,.05,H-.04,D-.03,x,0,-.005,P_)
    ob(m,W+.02,.040,D+.02,0,H-.04,0,(1.0,.88,.68));ob(m,W-.02,.03,D-.05,0,.10,0,PD);ob(m,W-.02,.09,.02,0,0,zf-.05,PD);ob(m,W-.02,H-.05,.012,0,0,-zf+.01,PD)
    x0=-.33   # the sink, its white front showing
    ob(m,.60,.23,.05,x0,H-.21,zf-.012,WH,'enamel',r=.012);ob(m,.60,.03,.44,x0,H+.001-.02,.035,WH,'enamel',r=.008);bx6(m,'enamel',.50,.006,.33,x0,H+.012,.03,(.80,.80,.78),r=.002);cy(m,'steel',.022,.004,(x0,H+.018,.03),(.6,.6,.6),n=12)
    T(m,'brass',[(x0,H,-.215),(x0,H+.20,-.215),(x0,H+.255,-.19),(x0,H+.262,-.13),(x0,H+.235,-.095),(x0,H+.20,-.090)],.010,(.86,.66,.30),n=8)
    for s in(-1,1):cy(m,'brass',.014,.05,(x0+s*.09,H,-.215),(.86,.66,.30),n=10);pbx(m,'brass',.055,.010,.012,(x0+s*.09,H+.055,-.215),(.86,.66,.30))
    bx6(m,'black',.50,.03,.36,.42,H,.0,(.10,.10,.11),r=.006)   # two burners
    for s in(-1,1):
        x=.42+s*.12;cy(m,'steel',.040,.010,(x,H+.03,-.02),(.45,.45,.46),n=14);[pbx(m,'black',.17,.010,.012,(x,H+.047,-.02),(.12,.12,.12)),pbx(m,'black',.012,.010,.17,(x,H+.047,-.02),(.12,.12,.12))]
        cy(m,'steel',.015,.014,(x,H+.006,.180),(.7,.7,.7),n=10,rx=pi/2)
    def cur(xa,xb,y0,y1):   # a gathered curtain
        n=int((xb-xa)/.018);X=np.linspace(xa,xb,n);Z=zf-.022+.011*np.sin(np.arange(n)*pi/2);V=[];U=[];N=[]
        for i in range(n):
            t_=np.gradient(Z,X)[i];q=np.array((-t_,0,1.))/hypot(t_,1)
            for y in(y0,y1):V.append((X[i],y,Z[i]));U.append((X[i]*1.4,y));N.append(q)
        F=[];[F.extend(((2*i,2*i+2,2*i+1),(2*i+1,2*i+2,2*i+3))) for i in range(n-1)];m.add('linen',V,np.array(F),U,(1,1,1),np.array(N))
    cur(-W/2+.06,.09,.11,H-.215);cur(.15,W/2-.06,.11,H-.09)
    T(m,'brass',[(.15,H-.085,zf-.012),(W/2-.06,H-.085,zf-.012)],.005,(.86,.66,.30),n=6)
    return m
def hushl():   # a plate rail: two shelves with enamel plates and hanging mugs
    m=M();W,D=1.10,.16
    for y in(0,.30):ob(m,W,.020,D,0,y,0,P_)
    for s in(-1,1):upr_=[(-D/2,0),(D/2,0),(D/2,.06),(-D/2+.05,.13),(-D/2+.05,.30),(D/2,.30),(D/2,.33),(-D/2,.42)];u=M();upr(u,'oak',np.array(upr_),0,.018,P_,r=0.);m.merge(u,(s*(W/2-.009),0,0),ry=-pi/2)
    ob(m,W-.02,.022,.010,0,.355,D/2-.008,P_)
    for i in range(4):   # plates on their edges
        x=-.40+.27*i;u=M();L(u,'enamel',[(0,.004),(.060,.004),(.078,.014),(.100,.020),(.100,.016),(.078,.008),(.060,-.002),(0,-.002)],(0,0,0),WH,n=20);L(u,'enamel',[(.0985,.0125),(.1035,.0150),(.1035,.0205),(.0985,.0215)],(0,0,0),(.16,.28,.46),n=20);m.merge(u,(x,.425,-.030),rx=pi/2-.20)
    for i in range(5):
        x=-.42+.21*i;C_=((.16,.28,.46),WH,(.62,.20,.15),WH,(.30,.44,.38))[i];u=M();L(u,'enamel',[(0,0),(.036,0),(.040,.005),(.040,.075),(.037,.075),(.036,.008),(0,.006)],(0,0,0),C_,n=14);T(u,'enamel',[(.039,.062,0),(.062,.058,0),(.066,.035,0),(.058,.015,0),(.039,.012,0)],.0042,C_,n=5)
        m.merge(u,(x,.021,.01),ry=.5+.3*i)
    return m
def hustl():   # a three-legged milking stool
    m=M();L(m,'oak',[(0,.38),(.150,.38),(.160,.388),(.160,.412),(.150,.420),(0,.414)],(0,0,0),P_,n=22)
    for k in range(3):a=pi/2+k*2*pi/3;T(m,'oak',[(.085*cos(a),.385,.085*sin(a)),(.165*cos(a),0,.165*sin(a))],.017,PD,n=8)
    return m
def huchn():   # a tall tin milk churn
    m=M();L(m,'steel',[(0,0),(.150,0),(.158,.012),(.158,.040),(.150,.048),(.150,.40),(.156,.41),(.156,.425),(.150,.435),(.120,.515),(.096,.545),(.096,.60),(.118,.615),(.120,.632),(.100,.640),(0,.648)],(0,0,0),TN,n=26)
    for s in(-1,1):T(m,'steel',[(s*.142,.45,-.045),(s*.195,.465,-.045),(s*.195,.465,.045),(s*.142,.45,.045)],.008,TN,n=6)
    T(m,'steel',[(-.05,.645,0),(-.045,.678,0),(.045,.678,0),(.05,.645,0)],.007,TN,n=6)
    return m
def hubsk():   # a basket heaped with washed fleece and balls of yarn
    m=M();L(m,'rattan',[(0,0),(.20,0),(.225,.02),(.255,.24),(.262,.255),(.250,.262),(.238,.245),(.212,.03),(0,.02)],(0,0,0),(1,1,1),n=26);T(m,'rattan',[(.25*cos(a),.24+.22*sin(a),0) for a in np.linspace(.05,pi-.05,12)],.013,(1,1,1),n=6) if 0 else None
    g=rnd(6)
    for i in range(9):a=i*2.4;r=.055*np.sqrt(i)*1.05;S(m,'teddy',.085,(r*cos(a),.235+.03*g.rand()-.10*r,r*sin(a)),(.96,.93,.86),9,.85)
    for i,C_ in enumerate(((.55,.62,.50),(.74,.46,.32),(.42,.50,.60))):a=.6+i*1.1;S(m,'knit',.060,(.125*cos(a),.315,.125*sin(a)),C_,10)
    return m
add12('Shepherd’s hut','Beds',[('hu_bed','Wall-to-wall bunk over a slatted pen','bed double storage baskets blankets '+_k,hubed,['#8fa287','#b98a6a','#7d8da0','#c9b48a','#8c4a3c'])])
add12('Shepherd’s hut','Kitchen',[('hu_kit','Little kitchen with a deep sink and curtain','sink two burners cooktop curtain counter '+_k,hukit,['#a9b8a0','#c8b18c','#9fb0bd','#d8cdb8','#b3705a'])])
add12('Shepherd’s hut','Storage',[('hu_cup','Wall cupboard with bottles and tins','remedies shelf little cabinet '+_k,hucup),('hu_shl','Plate shelf with enamel plates and mugs','kitchen shelf rack '+_k,hushl)],'w')
add12('Shepherd’s hut','Little things',[('hu_crk','Shepherd’s crook on a peg rail','staff stick rope hooks '+_k,hucrk)],'w')
add12('Shepherd’s hut','Little things',[('hu_bsk','Basket of fleece and yarn','wool knitting '+_k,hubsk),('hu_chn','Tin milk churn','milk can farm garden '+_k,huchn)])
add12('Shepherd’s hut','Seating',[('hu_stl','Three-legged milking stool','stool seat wooden '+_k,hustl)])
add12('Shepherd’s hut','Fences',[('hu_hur','Woven hazel hurdle','wattle fence panel garden screen '+_k,huhur)])
add12('Shepherd’s hut','Garden',[('hu_trg','Tin water trough','water basin planter farm '+_k,hutrg)])
KIT2+=KIT12[K100:]
