"""For the pointed houses of the far north: a slim round stove, the station where the town's heat comes in, snow boots and parkas, mittens on a line, a snowmobile and its sled, birch furniture with wool, two quilts to a bed, a daybed for watching the sky, greens under grow lights, a miner's old helmet and lamp, a warning sign with a bear, cotton grass. All our own drawing."""
from math import sin,cos,pi,hypot,atan2,sqrt
K107=len(KIT12);_k='arctic far north svalbard polar winter snow '
W1=(1,1,1);BI=(1.02,.92,.76);WH=(.95,.95,.93);IR=(.10,.10,.11);DG=(.22,.23,.24);LG=(.78,.79,.79);RD=(.62,.14,.12);BL=(.16,.27,.42);OC=(.80,.55,.18);GN=(.28,.42,.36);CO=(.93,.91,.85);SO=(.40,.41,.40);CU=(.82,.44,.27);ST=(.72,.73,.75)
_T0=T;_S0=S
def S(m,mat,r,c,C=W1,n=12,sy=1):return _S0(m,mat,r,c,C,sy,n=n)
def T(m,mat,p,r,C=W1,n=6):return _T0(m,mat,p,r,n,C)
def ob(m,w,h,d,x,y,z,C=BI,mat='oak',r=.004):bx6(m,mat,w,h,d,x,y,z,C,r=r)
def ring_(r,y,n=24,a0=0,a1=2*pi,x=0,z=0):return [(x+r*cos(a),y,z+r*sin(a)) for a in np.linspace(a0,a1,n+1)]
def saw(m,mat,Q,z,t,C=W1,c=(0,0,0)):upr(m,mat,np.array(Q,float),z,t,C,.003,c=c)
def leg(m,x,z,h,r0=.021,r1=.014,dx=0,dz=0,C=BI,mat='oak'):   # a round leg, thinner at the foot, leaning out
    n=5;[T(m,mat,[(x+dx*(1-a),h*a,z+dz*(1-a)),(x+dx*(1-b),h*b,z+dz*(1-b))],r1+(r0-r1)*(a+b)/2,C,12) for a,b in zip(np.linspace(0,1,n+1),np.linspace(0,1,n+1)[1:])] if 0 else T(m,mat,[(x+dx,0,z+dz),(x+dx*.5,h*.5,z+dz*.5),(x,h,z)],(r0+r1)/2,C,12)
def arstv():   # a slim round stove clad in gray soapstone, a tall curved door of glass, wood stored below
    m=M();r=.25;L(m,'black',[(0,0),(r+.13,0),(r+.13,.010),(0,.010)],C=IR,n=40)
    L(m,'black',[(r-.02,.010),(r-.02,.045),(r-.004,.05),(r-.004,.055),(0,.055)],C=IR,n=40);A0=1.02
    def wall(y0,y1,rr,mat,C,a0=A0,a1=2*pi-A0,n=26,t=.03):   # a curved shell open to the front
        for i in range(n):
            a=a0+(a1-a0)*(i+.5)/n;w=(a1-a0)/n*rr*1.03;u=M();X(u,mat,w,y1-y0,t,(0,(y0+y1)/2,rr-t/2),C,r=.0005);m.merge(u,(0,0,0),ry=a)
    for y0,y1 in((.055,.40),(.405,.75),(.755,1.10)):wall(y0,y1,r,'stone',SO)
    [T(m,'black',[(r*.99*sin(a),.055,r*.99*cos(a)),(r*.99*sin(a),1.10,r*.99*cos(a))],.007,IR,6) for a in(A0,-A0)]
    L(m,'black',[(0,1.10),(r+.004,1.10),(r+.008,1.106),(r+.008,1.125),(r,1.13),(0,1.13)],C=IR,n=40);L(m,'stone',[(0,1.13),(r-.02,1.13),(r-.015,1.135),(r-.015,1.158),(r-.03,1.162),(0,1.162)],C=SO,n=40)
    wall(.36,.385,r-.004,'black',IR,-A0,A0,16);wall(.055,.075,r-.004,'black',IR,-A0,A0,16);wall(1.05,1.10,r-.004,'black',IR,-A0,A0,16)
    L(m,'black',[(0,.38),(r-.03,.38),(r-.03,.40),(0,.40)],C=IR,n=30)
    for i in range(11):   # the inside of the fire, pale brick
        a=A0*.85+(2*pi-1.7*A0)*(i+.5)/11;u=M();X(u,'stone',.105,.62,.018,(0,.71,r-.052),(.70,.66,.58),r=.001);m.merge(u,(0,0,0),ry=a)
    n=12
    for i in range(n):a=-A0+2*A0*(i+.5)/n;u=M();X(u,'clear',2*A0/n*r,.60,.004,(0,.72,r-.004),(.85,.88,.90),r=.0002);m.merge(u,(0,0,0),ry=a)
    for y in(.405,1.035):T(m,'black',[(r*sin(a),y,r*cos(a)) for a in np.linspace(-A0*.97,A0*.97,17)],.012,IR,6)
    T(m,'steel',[((r+.0)*sin(.90),.88,(r)*cos(.90)),((r+.045)*sin(.90),.88,(r+.045)*cos(.90)),((r+.045)*sin(.90),.56,(r+.045)*cos(.90)),(r*sin(.90),.56,r*cos(.90))],.008,ST,8)
    for i,(x,y,a) in enumerate(((-.06,.435,.3),(.065,.438,-.2),(.0,.505,.05))):u=M();cy(u,'bark',.042,.24,(0,-.12,0),(.75,.72,.68),n=10);[cy(u,'pine',.038,.004,(0,q,0),BI,n=10) for q in(-.123,.119)];m.merge(u,(x,y,0),rx=pi/2,ry=a)
    for x,y,z,q in((-.085,.42,.03,.022),(-.03,.415,.07,.020),(.04,.42,.05,.024),(.09,.425,.0,.020),(0,.43,-.02,.024),(-.05,.475,.02,.018),(.045,.48,.02,.018),(0,.54,.03,.012)):S(m,'glow',q,(x,y,z),(1.0,.45,.12),7,.9)
    for i,(x,y) in enumerate(((-.11,.12),(0,.12),(.11,.12),(-.055,.205),(.055,.205),(0,.285))):u=M();cy(u,'bark',.044,.26,(0,-.13,0),(.78,.75,.70),n=10);cy(u,'pine',.040,.005,(0,.128,0),BI,n=10);m.merge(u,(x,y,.03),rx=pi/2)
    cy(m,'black',.075,1.38,(0,1.16,-.02),IR,n=24);L(m,'black',[(.075,1.162),(.105,1.165),(.10,1.18),(.076,1.20)],(0,0,-.02),IR,n=24)
    return m
def arhex():   # the station where the town's hot water hands its heat to the house: an open white cabinet, plates, pumps, a meter
    m=M();W,H,D=.62,1.52,.30;X(m,'white',W,H,.02,(0,.42+H/2,-D/2+.01),W1,r=.003)
    for s in(-1,1):X(m,'white',.018,H,D,(s*(W/2-.009),.42+H/2,0),W1,r=.003)
    for y in(.42,.42+H):X(m,'white',W,.018,D,(0,y,0),W1,r=.003)
    RP=(.66,.17,.13);BP=(.16,.32,.55);P=lambda q,r,C,mat='gloss':T(m,mat,q,r,C,10);cu=lambda q:T(m,'brass',q,.012,CU,8);h=.42
    for i in range(14):X(m,'steel',.115,.44,.0075,(-.17,h+.50,-.11+.0105*i),ST,r=.0008)
    for z in(-.12,.038):X(m,'steel',.135,.48,.012,(-.17,h+.50,z),(.30,.42,.50),r=.003)
    P([(-.205,0,-.02),(-.205,.12,-.02),(-.205,h+.06,-.02),(-.205,h+.24,.05),(-.205,h+.32,.05)],.030,RP);P([(-.075,0,-.02),(-.075,h+.10,-.02),(-.075,h+.86,-.02),(-.135,h+.86,.05),(-.135,h+.68,.05)],.030,BP)
    for x in(-.205,-.075):L(m,'steel',[(.030,0),(.065,0),(.065,.012),(.030,.012)],(x,0,-.02),ST,n=18);[cy(m,'gloss',.0315,.008,(x,y,-.02),W1,n=14) for y in(.16,.18)]
    for y,z in((h+.12,.10),(h+.92,.10)):   # a meter for the heat, with a small gray screen, and the brain that looks after it all
        ob(m,.15,.11,.055,.10,y,z-.02,(.90,.91,.90),'white',.012);X(m,'black',.085,.038,.003,(.10,y+.070,z+.036),(.42,.50,.42),r=.001);[cy(m,'black',.006,.004,(.10+q,y+.028,z+.033),IR,n=8) if 0 else S(m,'gloss',.006,(.10+q,y+.028,z+.035),c,8,.8) for q,c in((-.03,GN),(0,DG),(.03,RD))]
    for x,y in((.02,h+.42),(.20,h+.42)):
        u=M();cy(u,'gloss',.050,.09,(0,-.02,0),RD if x<.1 else (.18,.34,.30),n=22);cy(u,'black',.038,.025,(0,.07,0),IR,n=18);X(u,'black',.06,.05,.045,(.05,.035,0),IR,r=.006);m.merge(u,(x,y,.045),rx=pi/2);cu([(x,y+.05,.02),(x,h+.80,.02),(x,h+H-.26,.0),(x,h+H+.02,.0)]);cu([(x,y-.05,.02),(x,h+.30,.02),(x-.02,h+.26,.02),(-.12,h+.26,.03),(-.135,h+.32,.05)] if x<.1 else [(x,y-.05,.02),(x,h+.0,.02),(x,0,.02)])
        S(m,'steel',.018,(x,h+.66,.02),ST,10);X(m,'gloss',.055,.010,.014,(x+.02,h+.66,.045),RD if x<.1 else BL,r=.003)
    for x,c in((-.17,ST),(-.02,ST)):u=M();L(u,'steel',[(0,0),(.030,0),(.032,.012),(0,.014)],C=c,n=20);L(u,'white',[(.026,.0145),(0,.0145)],C=W1,n=18);T(u,'black',[(0,.016,0),(.012,.016,-.016)],.002,IR,4);m.merge(u,(x,h+H-.16,.10),rx=pi/2);cu([(x,h+H-.16,.10),(x,h+H-.16,.02),(x,h+H-.30,.02)])
    cy(m,'gloss',.085,.20,(.19,h+1.02,-.04),RD,n=24) if 0 else None
    return m
def boot(m,x,z,C,h=.29,ry=0,mat='leather'):   # a tall snow boot: rubber foot, padded shaft, a fluffy edge
    u=M();BW(u,'gloss',.112,.030,.292,(0,.015,.030),IR,r=.012,seg=.12);BW(u,mat,.104,.085,.280,(0,.068,.028),tuple(q*.55 for q in C),r=.038,puff=.006,seg=.085);BW(u,mat,.112,h-.07,.135,(0,.07+(h-.07)/2,-.040),C,r=.045,puff=.006,seg=.085);L(u,'knit',[(.046,h-.02),(.066,h-.016),(.070,h+.008),(.062,h+.026),(.045,h+.022),(.040,h-.03)],(0,0,-.040),CO,n=18)
    for i in range(4):T(u,'cord',[(-.030,.105+i*.030,.066-.020*i),(0,.112+i*.030,.076-.020*i),(.030,.105+i*.030,.066-.020*i)],.0035,CO,5)
    m.merge(u,(x,0,z),ry=ry)
def arbot():   # a low birch bench with slats, big snow boots under it, wool slippers on top
    m=M();W,D=1.20,.36
    for i in range(5):ob(m,W,.024,.060,0,.440,-D/2+.036+i*.072,BI,r=.005)
    for s in(-1,1):
        x=s*(W/2-.06);[ob(m,.040,.44,.040,x,0,z) for z in(-D/2+.04,D/2-.04)];ob(m,.032,.045,D-.10,x,.395,0);ob(m,.028,.030,D-.10,x,.075,0)
    for i in range(4):ob(m,W-.14,.016,.040,0,.105,-D/2+.07+i*.073,BI,r=.003)
    u=M();[boot(u,x,0,c,h_) for x,c,h_ in((-.45,(.52,.36,.22),.26),(-.325,(.52,.36,.22),.26),(-.15,(.22,.28,.36),.27),(-.025,(.22,.28,.36),.27),(.16,(.50,.16,.14),.23),(.275,(.50,.16,.14),.23),(.40,(.40,.44,.40),.20),(.50,(.40,.44,.40),.20))];m.merge(u,(0,.121,0))
    for i,(x,r_) in enumerate(((.26,.1),(.40,-.05))):   # felted slippers
        u=M();BW(u,'wool',.095,.026,.26,(0,.013,0),(.46,.45,.43),r=.012,seg=.07);BW(u,'wool',.100,.060,.150,(0,.045,.055),(.46,.45,.43),r=.030,puff=.008,seg=.06);T(u,'wool',[(-.045,.035,-.02),(-.040,.045,-.09),(0,.050,-.122),(.040,.045,-.09),(.045,.035,-.02)],.013,(.46,.45,.43),7);m.merge(u,(x,.464,0),ry=r_)
    return m
def quilt_(m,mat,H,hw,hd,nq,C,n=26,dent=.055,e=2.7):   # one soft tube of down from y=0 to y=-H, drawn in by seams round it; hw, hd: half width and half depth along it
    k=nq*6;t=np.linspace(0,1,k+1);A=np.linspace(0,2*pi,n+1);P=[];U=[]
    for v in t:
        d=1-dent*(1-abs(sin(pi*v*nq))**.55);c_=1-.55*max(0,1-v/.045)**2-.40*max(0,1-(1-v)/.03)**2
        for a in A:ca,sa=cos(a),sin(a);r=(abs(ca)**e+abs(sa)**e)**(-1/e);P.append((hw(v)*d*c_*r*ca,-H*v,(hd(v)*c_-(1-d)*.55*hw(v))*r*sa));U.append((a*.3,H*v))
    P=np.array(P);N1=n+1;F=[f for y in range(k) for q in range(n) for a in(y*N1+q,) for f in((a,a+1,a+N1),(a+1,a+N1+1,a+N1))]
    G=P.reshape(k+1,N1,3);du=np.gradient(G,axis=1);du[:,0]=du[:,-1]=(G[:,1]-G[:,-2])/2;dv=np.gradient(G,axis=0);N=np.cross(du,dv);N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-9;q=(N*np.stack([G[:,:,0],0*G[:,:,0],G[:,:,2]],2)).sum()
    F=np.array(F);
    if q<0:N=-N
    f=F[len(F)//2];g=np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]]);F=F if g@N.reshape(-1,3)[f[0]]>0 else F[:,::-1]
    m.add(mat,P,F,np.array(U),C,N.reshape(-1,3))
    for y,s in((0,1),(k,-1)):c=G[y,:-1].mean(0);Q=np.r_[G[y,:-1],[c]];f=np.array([(n,(q+1)%n,q) if s>0 else (n,q,(q+1)%n) for q in range(n)]);g=np.cross(Q[f[0][1]]-Q[f[0][0]],Q[f[0][2]]-Q[f[0][0]])[1];f=f if g*s>0 else f[:,::-1];m.add(mat,Q,f,Q[:,[0,2]],C,np.tile((0,float(s),0),(n+1,1)))
def parka(m,x,C,F=CO,h=.92,w=.44):   # a down parka on its peg, with a fluffy hood
    D_=tuple(v*.62 for v in C);u=M();quilt_(u,'satnn',h,lambda v:w/2*(.80+.20*min(1,v*3)+.10*v),lambda v:.080+.022*sin(pi*min(1,v*1.1)),7,C);m.merge(u,(x,-.115,.110))
    for s in(-1,1):
        u=M();quilt_(u,'satnn',.60,lambda v:.074-.018*v,lambda v:.066-.012*v,5,C,n=16);T(u,'knit',[(.052*cos(a),-.615,.050*sin(a)) for a in np.linspace(0,2*pi,17)],.016,D_,6);m.merge(u,(x+s*(w*.40),-.150,.112),rz=s*.135)
        X(m,'satnn',.115,.120,.014,(x+s*.108,-.115-h*.72,.200),tuple(v*.90 for v in C),r=.006);X(m,'satnn',.120,.030,.018,(x+s*.108,-.115-h*.72+.050,.202),tuple(v*.82 for v in C),r=.007)
    S(m,'satnn',.112,(x,-.070,.090),C,18,1.0);S(m,'black',.074,(x,-.078,.152),(.10,.09,.09),14,1.05);T(m,'knit',[(x+.090*sin(a),-.078+.094*cos(a),.170+.004*cos(a*9)) for a in np.linspace(0,2*pi,31)],.027,F,8);X(m,'black',.010,h-.10,.006,(x,-.115-h*.52,.212),IR,r=.002)
def arprk():   # wall: a birch rail with three parkas
    m=M();X(m,'oak',1.70,.11,.024,(0,.06,.012),BI,r=.004);[T(m,'oak',[(x,.06,.02),(x,.075,.10)],.012,BI,8) for x in(-.58,-.29,0,.29,.58)]
    parka(m,-.58,(.62,.17,.14));parka(m,0,(.17,.26,.34));parka(m,.58,(.74,.52,.16),h=.80,w=.40);return m
def mitt(m,x,y,z,C,E,k=1,ry=0,b=3):   # a knitted mitten hanging by its cuff, with bands across the hand
    u=M();BW(u,'knit',.078,.060,.034,(0,-.030,0),E,r=.012,puff=.003,seg=.05);BW(u,'knit',.092,.130,.036,(0,-.120,0),C,r=.030,puff=.008,seg=.05);t=M();BW(t,'knit',.032,.075,.028,(0,0,0),C,r=.014,puff=.003,seg=.05);u.merge(t,(.052,-.105,0),rz=-.42)
    for i in range(b):
        yy=-.080-.032*i
        for j in range(5):s=M();pbx(s,'knit',.0085,.0085,.004,(0,0,.0205),E);v=M();v.merge(s,rz=pi/4);u.merge(v,(-.032+.016*j,yy,0));v=M();s2=M();pbx(s2,'knit',.0085,.0085,.004,(0,0,-.0205),E);v.merge(s2,rz=pi/4);u.merge(v,(-.032+.016*j,yy,0))
    m.merge(u,(x,y,z),ry=ry) if k==1 else m.merge(u,(x,y,z),ry=ry)
def armit():   # wall: a line with mittens, a cap and socks drying on it
    m=M();[(X(m,'oak',.045,.10,.02,(s*.60,.0,.01),BI,r=.004),T(m,'brass',[(s*.60,.0,.02),(s*.60,.0,.075)],.005,(.9,.7,.36),6)) for s in(-1,1)]
    f=lambda x:-.05*(1-(x/.60)**2);T(m,'cord',[(x,f(x),.072) for x in np.linspace(-.60,.60,21)],.0028,CO,5);pg=lambda x:X(m,'pine',.009,.05,.014,(x,f(x)-.006,.072),BI,r=.001)
    for x,C,E in((-.50,RD,CO),(-.385,RD,CO),(-.05,BL,CO),(.065,BL,CO),(.40,DG,(.86,.62,.20)),(.505,DG,(.86,.62,.20))):mitt(m,x,f(x)-.012,.072,C,E);pg(x)
    L(m,'knit',[(.100,-.17),(.106,-.165),(.108,-.120),(.098,-.10),(.092,-.05),(.062,-.012),(0,.004)][::-1],(-.22,f(-.22)-.01,.105),GN,n=22);S(m,'knit',.030,(-.22,f(-.22)+.012,.105),CO,10);L(m,'knit',[(.100,-.176),(.112,-.170),(.114,-.120),(.102,-.115)],(-.22,f(-.22)-.01,.105),CO,n=22);pg(-.22)
    for x in(.195,.28):u=M();BW(u,'wool',.070,.22,.030,(0,-.11,0),(.62,.60,.56),r=.013,puff=.004,seg=.08);BW(u,'wool',.070,.045,.120,(0,-.215,.045),(.62,.60,.56),r=.018,puff=.004,seg=.08);BW(u,'wool',.073,.030,.034,(0,-.030,0),RD,r=.010,seg=.03);m.merge(u,(x,f(x)-.012,.072),ry=.25);pg(x)
    return m
def arsnm(C=W1):   # a snowmobile for two: a long wedge of a hood, a low windshield, a padded seat, two skis, a wide track
    m=M();G='gloss';B=IR
    # track
    R=.135;z0,z1=-.98,.22;y=.165;w=.40;P=[(-.98,y-R)]
    pts=[(z,y-R) for z in np.linspace(z0,z1-.15,9)]+[(z1-.15+(.30)*t,y-R+.16*t) for t in np.linspace(.2,1,4)]+[(z1+.15+.04,y+.10),(z1+.10,y+.19)]+[(z,y+R+.02) for z in np.linspace(z1-.02,z0,9)]+[(z0-R*sin(a),y+R*cos(a)) for a in np.linspace(.4,pi-.3,6)]
    for (a,b),(c,d) in zip(pts,pts[1:]+pts[:1]):l=hypot(c-a,d-b);u=M();X(u,'black',w,.022,l*1.06,(0,0,0),B,r=.002);X(u,'black',w*.96,.020,.022,(0,-.018,0),(.06,.06,.065),r=.002);m.merge(u,(0,(b+d)/2,(a+c)/2),rx=-atan2(d-b,c-a))
    for s in(-1,1):
        X(m,'black',.03,.05,1.0,(s*.10,.075,-.42),DG,r=.004)
        for z in(-.95,-.62,-.28,.10):u=M();cy(u,'black',.062 if z>-.9 else .10,.035,(0,-.017,0),DG,n=20);cy(u,'steel',.022,.040,(0,-.02,0),ST,n=12);m.merge(u,(s*.14,.10 if z>-.9 else y,z),rz=pi/2)
    # body: slices of one smooth shape from the nose to the running boards
    def skin(P,C,mat=G,n=18,e=2.6):   # P: (z, half width, bottom, top)
        K_=[]
        for z,hw,b,t in P:
            K_.append([(hw*np.sign(cos(a))*abs(cos(a))**(2/e),(b+t)/2+(t-b)/2*np.sign(sin(a))*abs(sin(a))**(2/e),z) for a in np.linspace(0,2*pi,n+1)])
        V=np.array(K_,float);nz_,na,_=V.shape;du=np.gradient(V,axis=0);dv=np.gradient(V,axis=1);dv[:,0]=dv[:,-1]=(V[:,1]-V[:,-2])/2;N=np.cross(du,dv);N/=np.maximum(np.linalg.norm(N,axis=2,keepdims=True),1e-9);ce=V.mean(1,keepdims=True)
        if (N*(V-ce)).sum()<0:N=-N
        F=[]
        for i in range(nz_-1):
            for j in range(na-1):a,b,c,d=i*na+j,i*na+j+1,(i+1)*na+j,(i+1)*na+j+1;F+=[(a,b,c),(b,d,c)]
        F=np.array(F);Q=V.reshape(-1,3);nn=np.cross(Q[F[:,1]]-Q[F[:,0]],Q[F[:,2]]-Q[F[:,0]]);bad=(nn*N.reshape(-1,3)[F[:,0]]).sum(1)<0;F[bad]=F[bad][:,::-1];_raw(m,mat,Q,F,N.reshape(-1,3),C)
    skin([(1.26,.03,.36,.42),(1.22,.13,.33,.46),(1.10,.23,.29,.55),(.90,.31,.26,.68),(.66,.35,.25,.80),(.44,.35,.25,.86),(.28,.30,.27,.84),(.16,.20,.30,.76),(.10,.10,.34,.66)],C)
    skin([(.16,.16,.36,.60),(.08,.20,.34,.66),(-.10,.21,.33,.685),(-.45,.21,.33,.675),(-.62,.21,.33,.70),(-.70,.21,.34,.76),(-1.02,.20,.38,.77),(-1.14,.17,.42,.73),(-1.18,.10,.48,.66)],(.13,.13,.14),'leather')
    skin([(.30,.24,.25,.34),(-.2,.225,.27,.42),(-.9,.225,.30,.44),(-1.20,.20,.34,.44),(-1.30,.12,.36,.42)],C)
    for s in(-1,1):
        X(m,'black',.16,.022,1.05,(s*.29,.235,-.28),B,r=.006);X(m,'black',.014,.05,1.05,(s*.365,.25,-.28),B,r=.004)
        X(m,G,.004,.055,.52,(s*.352,.52,.62),(.95,.95,.94),r=.001) if 0 else None
        # skis with turned-up tips, a loop at the front, shock and arm
        x=s*.47;Q=[(x,.030,.50),(x,.018,.62),(x,.016,1.10),(x,.030,1.30),(x,.085,1.45),(x,.17,1.55)]
        for p,q in zip(Q,Q[1:]):l=hypot(q[1]-p[1],q[2]-p[2]);u=M();X(u,'black',.135,.016,l*1.04,(0,0,0),B,r=.004);X(u,'black',.030,.022,l*1.02,(0,.012,0),DG,r=.004);m.merge(u,(x,(p[1]+q[1])/2,(p[2]+q[2])/2),rx=-atan2(q[1]-p[1],q[2]-p[2]))
        T(m,'black',[(x-.05,.165,1.545),(x-.045,.20,1.50),(x,.21,1.47),(x+.045,.20,1.50),(x+.05,.165,1.545)],.011,B,7);T(m,'black',[(x,.21,1.47),(x,.13,1.30),(x,.035,1.16)],.010,B,7)
        T(m,'black',[(x,.03,.92),(x,.20,.90),(x-s*.02,.32,.87)],.024,DG,9);[T(m,'steel',[(x-s*.02,h_,.88),(s*.25,h_+.07,.78+d_)],.011,ST,7) for h_ in(.20,.30) for d_ in(-.10,.08)];T(m,'gloss',[(x-s*.03,.26,.88),(s*.27,.52,.82)],.020,(.80,.62,.16),9)
        T(m,'black',[(0,.86,.30),(s*.12,.92,.24),(s*.30,.95,.14)],.012,B,8);T(m,'black',[(s*.30,.95,.14),(s*.40,.955,.09)],.017,(.06,.06,.06),9);X(m,'black',.05,.032,.04,(s*.285,.955,.155),B,r=.006)
        S(m,'mirror' if 0 else 'glow',.036,(s*.115,.60,1.055),(1.0,.97,.88),12,.8);L(m,'black',[(.040,-.01),(.050,.0),(.050,.012),(.040,.016)],(s*.115,.60,1.05),B,n=16) if 0 else None
        T(m,'steel',[(s*.17,.72,-.72),(s*.20,.80,-.80),(s*.19,.80,-1.0),(s*.15,.74,-1.10)],.009,ST,7)
    cy(m,'black',.022,.20,(0,.76,.33),B,n=12)
    # windshield: a bent sheet
    n=9
    for i in range(n):
        a0,a1=[-1.05+2.1*q/n for q in(i,i+1)];p=lambda a,h_:(.30*sin(a),.80+h_,.50+.16*cos(a)-.42*h_);A_=[p(a0,0),p(a1,0),p(a1,.27*cos(a1*.8)),p(a0,.27*cos(a0*.8))];_raw(m,'clear',np.array(A_*2,float),np.array([(0,1,2),(0,2,3),(6,5,4),(7,6,4)]),np.array([(sin((a0+a1)/2),.35,cos((a0+a1)/2))]*4+[(-sin((a0+a1)/2),-.35,-cos((a0+a1)/2))]*4,float)/1.06,(.55,.62,.66))
    X(m,'gloss',.24,.05,.014,(0,.60,-1.165),RD,r=.006);T(m,'black',[(0,.30,-1.22),(0,.28,-1.36),(0,.30,-1.40)],.014,B,8);X(m,'black',.40,.34,.012,(0,.22,-1.245),B,r=.004)
    X(m,'black',.10,.06,.03,(0,.88,.36),B,r=.008);X(m,'glow',.07,.035,.004,(0,.885,.343),(.55,.75,.85),r=.001)
    return m
def _raw(m,mat,P,F,N,C):m.add(mat,np.array(P,float),np.array(F),np.zeros((len(P),2)),C,np.array(N,float))
def arsld():   # a long wooden sled to pull behind, with a crate, a red fuel can, a rolled tarp and rope
    m=M();L_=2.10;C=BI
    for s in(-1,1):
        x=s*.31;Q=[(x,.022,-L_/2),(x,.014,0),(x,.020,L_/2-.42),(x,.07,L_/2-.22),(x,.17,L_/2-.08),(x,.30,L_/2-.02)]
        for p,q in zip(Q,Q[1:]):l=hypot(q[1]-p[1],q[2]-p[2]);u=M();X(u,'oak',.075,.026,l*1.03,(0,0,0),C,r=.004);X(u,'steel',.070,.005,l*1.02,(0,-.0145,0),ST,r=.001);m.merge(u,(x,(p[1]+q[1])/2,(p[2]+q[2])/2),rx=-atan2(q[1]-p[1],q[2]-p[2]))
        [ob(m,.045,.19,.06,x,.03,z,C) for z in(-.85,-.40,.05,.48)];ob(m,.045,.035,L_-.45,x,.215,-.16,C);[T(m,'cord',ring_(.040,y,10,x=x,z=z),.005,CO,5) for z in(-.85,-.40,.05,.48) for y in(.20,.213)]
        T(m,'oak',[(x,.30,L_/2-.02),(x,.36,L_/2-.20),(x,.255,.55)],.013,C,8);T(m,'oak',[(x,.245,-.98),(x*1.0,.50,-1.02)],.016,C,8)
    [ob(m,.62,.030,.05,0,.19,z,C) for z in(-.85,-.40,.05,.48)];T(m,'oak',[(-.31,.30,L_/2-.02),(.31,.30,L_/2-.02)],.015,C,8);T(m,'oak',[(-.31,.50,-1.02),(.31,.50,-1.02)],.017,C,8)
    for i in range(6):ob(m,.086,.016,1.62,-.255+.102*i,.250,-.20,C,r=.003)
    ob(m,.54,.32,.58,0,.268,-.62,(.86,.74,.54),'pine',.004);[ob(m,.55,.05,.012,0,.268+q,-.62+s*.292,(.75,.62,.42),'pine') for q in(.03,.24) for s in(-1,1)];ob(m,.57,.022,.61,0,.588,-.62,(.86,.74,.54),'pine')
    X(m,'gloss',.30,.30,.16,(-.10,.425,-.18),RD,r=.03);T(m,'gloss',[(-.17,.575,-.18),(-.15,.615,-.18),(-.05,.615,-.18),(-.03,.575,-.18)],.012,RD,8);cy(m,'black',.022,.035,(-.215,.57,-.18),IR,n=12)
    u=M();cy(u,'satnn',.10,.56,(0,-.28,0),(.80,.55,.16),n=20);[T(u,'cord',ring_(.102,q,18),.006,DG,5) for q in(-.18,.18)];[L(u,'satnn',[(0,q),(.07,q)] if q>0 else [(.07,q),(0,q)],C=(.60,.40,.12),n=16) for q in(-.281,.281)];m.merge(u,(0,.370,.20),rz=pi/2)
    for z in(-.80,-.44):T(m,'cord',[(-.31,.23,z),(-.295,.42,z),(-.285,.612,z),(0,.616,z),(.285,.612,z),(.295,.42,z),(.31,.23,z)],.006,DG,6)
    T(m,'cord',[(-.31,.20,L_/2-.06),(-.12,.10,L_/2+.18),(0,.06,L_/2+.32),(.12,.10,L_/2+.18),(.31,.20,L_/2-.06)],.009,CO,6);return m
def frame(m,W,D,h,C=BI,back=.40,arm=.60,lean=.24):   # the birch frame of a sofa or armchair: turned posts, a flat arm, a back of rods that leans
    for s in(-1,1):
        x=s*(W/2-.022);T(m,'oak',[(x,0,D/2-.05),(x,arm*.5,D/2-.045),(x,arm-.02,D/2-.06)],.020,C,12);T(m,'oak',[(x,0,-D/2+.02),(x,h,-D/2+.09),(x,arm,-D/2+.10)],.020,C,12);BW(m,'oak',.062,.024,D-.02,(x,arm-.004,.0),C,r=.010,seg=.2);ob(m,.026,.055,D-.14,x,h-.09,.01,C)
    [ob(m,W-.05,.060,.026,0,h-.095,z,C) for z in(D/2-.055,-D/2+.075)];b=M();n=max(4,round(W/.105));w=W-.10
    for i in range(n):x=-w/2+w*(i+.5)/n;T(b,'oak',[(x,0,0),(x,back,0)],.0085,C,8)
    X(b,'oak',W-.04,.055,.026,(0,back+.02,0),C,r=.010);m.merge(b,(0,h-.05,-D/2+.105),rx=-lean)
def cush(m,x,y,z,w,h,d,C,rx=0,ry=0,rz=0,mat='wool'):u=M();BW(u,mat,w,h,d,(0,0,0),C,r=min(h*.42,.055),puff=.022,seg=.07);m.merge(u,(x,y,z),rx=rx,ry=ry,rz=rz)
def arsof(W=2.06,n=3,F=W1):   # a birch sofa with loose wool cushions and a knitted blanket
    m=M();D=.80;frame(m,W,D,.36);w=(W-.12)/n
    for i in range(n):x=-W/2+.06+w*(i+.5);cush(m,x,.40,.03,w-.008,.15,D-.16,F);cush(m,x,.66,-.235,w-.012,.42,.145,F,rx=-.24)
    if n>1:
        cush(m,-W/2+.30,.63,-.07,.42,.40,.13,OC,rx=-.30,ry=.18);cush(m,W/2-.33,.62,-.08,.40,.36,.13,(.86,.88,.87),rx=-.32,ry=-.2)
        x=W/2-.62
        for i in range(8):BW(m,'knit',.052,.016,D-.12,(x+i*.0-.18+.052*i,.484,.03),(CO,BL,CO,RD,CO,BL,CO,CO)[i],r=.006,seg=.1);u=M();BW(u,'knit',.052,.30,.014,(0,0,0),(CO,BL,CO,RD,CO,BL,CO,CO)[i],r=.005,seg=.1);m.merge(u,(x-.18+.052*i,.34,D/2-.040))
    return m
def ararm(F=W1):   # an armchair of the same birch, with a high back, and its footstool
    m=M();u=M();D=.80;frame(u,.70,D,.36,back=.62,lean=.27);cush(u,0,.40,.03,.60,.15,D-.16,F);cush(u,0,.74,-.265,.59,.60,.14,F,rx=-.27);cush(u,0,.99,-.265,.44,.15,.10,F,rx=-.27);m.merge(u,(0,0,-.24));u=M()
    for a in(-1,1):
        for b in(-1,1):T(u,'oak',[(a*.23,0,b*.17),(a*.21,.30,b*.15)],.017,BI,10)
    ob(u,.46,.045,.34,0,.275,0);cush(u,0,.36,0,.50,.11,.38,F);m.merge(u,(0,0,.52));return m
def artab(L_=2.0,W=.92):   # a birch dining table with rounded ends and four leaning legs
    m=M();Q=[];e=.36
    for s,a0 in((1,-pi/2),(-1,pi/2)):Q+=[(s*(L_/2-e*.55)+ .55*e*cos(a)*1,(W/2)*sin(a)) for a in np.linspace(a0,a0+pi,19)]
    P=np.array(Q,float);t=.026;y=.722;N=len(P);c=P.mean(0)
    top=[(0,i,i+1 if i<N-1 else 1) for i in range(1,N)] if 0 else None
    V=np.r_[[(c[0],y+t,c[1])],np.c_[P[:,0],np.full(N,y+t),P[:,1]]];F=np.array([(0,1+(i+1)%N,1+i) for i in range(N)]);nn=np.cross(V[F[0,1]]-V[F[0,0]],V[F[0,2]]-V[F[0,0]]);F=F if nn[1]>0 else F[:,::-1];_uv(m,'oak',V,F,(0,1,0),BI);V2=V.copy();V2[:,1]=y;_uv(m,'oak',V2,F[:,::-1],(0,-1,0),BI)
    for i in range(N):
        a,b=P[i],P[(i+1)%N];l=np.linalg.norm(b-a)
        if l<1e-6:continue
        nr=np.array([b[1]-a[1],0,-(b[0]-a[0])])/l;nr=nr if nr[0]*(a[0]-c[0])+nr[2]*(a[1]-c[1])>0 else -nr;V=np.array([(a[0],y,a[1]),(b[0],y,b[1]),(b[0],y+t,b[1]),(a[0],y+t,a[1])]);F=np.array([(0,1,2),(0,2,3)]);k=np.cross(V[1]-V[0],V[2]-V[0]);F=F if np.dot(k,nr)>0 else F[:,::-1];_uv(m,'oak',V,F,nr,BI)
    for sx in(-1,1):
        for sz in(-1,1):T(m,'oak',[(sx*(L_/2-.20),0,sz*(W/2-.10)),(sx*(L_/2-.26),.40,sz*(W/2-.15)),(sx*(L_/2-.30),y,sz*(W/2-.18))],.024,BI,14)
        ob(m,.032,.065,W-.36,sx*(L_/2-.30),y-.065,0)
    [ob(m,L_-.60,.065,.028,0,y-.065,z) for z in(-W/2+.18,W/2-.18)];return m
def _uv(m,mat,V,F,n,C):V=np.array(V,float);m.add(mat,V,np.array(F),V[:,[0,2]],C,np.tile(np.array(n,float),(len(V),1)))
def archr(F=W1):   # a birch chair: a bent top rail on two posts, a flat wool seat
    m=M()
    for s in(-1,1):T(m,'oak',[(s*.215,0,.20),(s*.20,.42,.18)],.016,BI,11);T(m,'oak',[(s*.21,0,-.235),(s*.19,.42,-.19),(s*.185,.62,-.215),(s*.18,.80,-.255)],.016,BI,11);T(m,'oak',[(s*.207,.22,.19),(s*.20,.24,-.21)],.009,BI,8)
    for y,r in((.795,.030),(.62,.022)):
        z0=-.262 if y>.7 else -.218;p=[(.235*sin(a)/sin(.6)*.93,y,z0-.075*(cos(a)-cos(.6))/(1-cos(.6))) for a in np.linspace(-.6,.6,13)]
        for a,b in zip(p,p[1:]):l=hypot(b[0]-a[0],b[2]-a[2]);u=M();X(u,'oak',l*1.05,r*2.4,.018,(0,0,0),BI,r=.005);m.merge(u,((a[0]+b[0])/2,y,(a[2]+b[2])/2),ry=-atan2(b[2]-a[2],b[0]-a[0]))
    ob(m,.42,.045,.40,0,.395,0,BI);cush(m,0,.462,.005,.44,.050,.43,F);return m
def arbed(W=1.62,two=1,F=W1):   # a birch bed with a slatted head, a quilt for each sleeper, a wool throw
    m=M();L_=2.04;w=W+.08
    for s in(-1,1):ob(m,.034,.20,L_,s*(w/2-.017),.16,0);[T(m,'oak',[(s*(w/2-.05),0,z),(s*(w/2-.06),.18,z*.985)],.022,BI,12) for z in(L_/2-.10,)];T(m,'oak',[(s*(w/2-.02),0,-L_/2),(s*(w/2-.02),.55,-L_/2),(s*(w/2-.02),1.02,-L_/2-.05)],.022,BI,12)
    ob(m,w-.03,.20,.030,0,.16,L_/2-.015);ob(m,w-.02,.075,.030,0,.985,-L_/2-.049,BI,r=.012);ob(m,w-.02,.05,.028,0,.50,-L_/2,BI);n=round(w/.095)
    for i in range(1,n):x=-w/2+w*i/n;T(m,'oak',[(x,.54,-L_/2),(x,.99,-L_/2-.047)],.0085,BI,7)
    BW(m,'linen',W-.02,.24,L_-.04,(0,.40,.01),WH,r=.05,seg=.2);k=2 if two else 1;q=W/k
    for i in range(k):
        x=-W/2+q*(i+.5);u=M();BW(u,'linen',q-.02+(.10 if k==1 else .05),.125,1.42,(0,0,0),F if i==0 else tuple(v*.93 for v in F),r=.055,puff=.030,seg=.09);m.merge(u,(x+(0 if k==1 else (-.02 if i==0 else .02)),.555,.29),ry=0 if k==1 else (.012 if i==0 else -.012));u=M();BW(u,'linen',q-.03+(.09 if k==1 else .045),.060,.26,(0,0,0),WH,r=.028,puff=.012,seg=.09);m.merge(u,(x+(0 if k==1 else (-.02 if i==0 else .02)),.612,-.36))
        cush(m,x,.60,-.72,min(q-.10,.62),.15,.44,WH,rx=.16,mat='linen')
    for i,(c,d) in enumerate(((BL,.10),(CO,.035),(BL,.05),(CO,.035),(BL,.12),(CO,.035),(BL,.05),(CO,.035),(BL,.08))):
        z=.24+sum(v for _,v in((BL,.10),(CO,.035),(BL,.05),(CO,.035),(BL,.12),(CO,.035),(BL,.05),(CO,.035),(BL,.08))[:i])+d/2;BW(m,'wool',W+.13,.176,d+.001,(0,.567,z),c,r=.012,puff=0,seg=.3)
    return m
def ardab():   # a daybed under the roof window: a low birch frame, a thick mattress, a head end that lifts, wool blankets and cushions
    m=M();L_,W=1.96,.90
    for s in(-1,1):
        ob(m,L_,.11,.030,0,.15,s*(W/2-.015));[T(m,'oak',[(e*(L_/2-.12),0,s*(W/2-.09)),(e*(L_/2-.15),.17,s*(W/2-.10))],.020,BI,12) for e in(-1,1)]
        ob(m,.030,.11,W,s*(L_/2-.015),.15,0)
    [ob(m,.07,.018,W-.05,-L_/2+.10+i*.16,.235,0) for i in range(12)]
    BW(m,'wool',1.36,.17,W-.05,(.27,.335,0),(.50,.53,.55),r=.05,puff=.012,seg=.19);u=M();BW(u,'wool',.62,.17,W-.05,(0,0,0),(.50,.53,.55),r=.05,puff=.012,seg=.19);m.merge(u,(-.655,.475,0),rz=-.56);T(m,'oak',[(-.90,.24,-.30),(-.86,.52,-.30)],.013,BI,8);T(m,'oak',[(-.90,.24,.30),(-.86,.52,.30)],.013,BI,8)
    cush(m,-.68,.66,-.16,.40,.13,.44,(.20,.42,.42),rz=-.56);cush(m,-.60,.60,.22,.36,.12,.38,(.42,.30,.50),rz=-.50,ry=.15)
    A=((.12,.17,.30),(.16,.45,.42),(.40,.70,.50),(.16,.45,.42),(.12,.17,.30),(.38,.28,.48),(.12,.17,.30))
    for i,c in enumerate(A):
        x=.36+.078*i;BW(m,'knit',.079,.180,W-.03,(x,.342,0),c,r=.012,seg=.12);[BW(m,'knit',.079,.24,.016,(x,.30,s*(W/2+.004)),c,r=.006,seg=.1) for s in(-1,1)]
        for s in(-1,1):[T(m,'cord',[(x+d,.185,s*(W/2+.004)),(x+d,.135,s*(W/2+.006))],.003,c,4) for d in(-.02,.02)]
    return m
def arlmp(C=W1):   # ceiling: three thin spun rings one below the other, white inside, the bulb hidden
    m=M();cy(m,'white',.05,.022,(0,-.022,0),WH,n=20);T(m,'black',[(0,-.02,0),(0,-.62,0)],.003,IR,5)
    for r0,r1,y,h in((.045,.115,-.60,.045),(.12,.205,-.655,.055),(.205,.275,-.725,.060)):
        P=[(r0+(r1-r0)*t,y-h*t**1.7) for t in np.linspace(0,1,9)];L(m,'gloss',P+[(a-.001,b-.0025) for a,b in P[::-1]],C=C,n=40)
    [T(m,'brass',[(.05*cos(a),-.603,.05*sin(a)),(.13*cos(a),-.665,.13*sin(a)),(.212*cos(a),-.735,.212*sin(a))],.0025,(.9,.7,.36),4) for a in np.arange(3)*2*pi/3+.3];S(m,'glow',.040,(0,-.69,0),(1.0,.95,.84),14);cy(m,'white',.018,.05,(0,-.655,0),WH,n=12);return m
def argrw():   # a birch rack with four trays of salad greens and herbs under strip lamps
    m=M();W,D,H=1.04,.42,1.86
    for a in(-1,1):
        for b in(-1,1):ob(m,.035,H,.035,a*(W/2-.018),0,b*(D/2-.018))
    rs=np.random.RandomState(7);K_=(((.30,.52,.20),.10),((.46,.60,.24),.085),((.42,.16,.24),.09),((.22,.44,.20),.12))
    for i,y in enumerate((.16,.62,1.08,1.54)[:4]):
        ob(m,W-.03,.020,D-.02,0,y,0)
        if y<1.5:ob(m,W-.16,.018,.05,0,y+.42,0,(.88,.89,.89),'white');X(m,'glow',W-.20,.006,.034,(0,y+.416,0),(1.0,.93,.96),r=.001)
        else:
            for x,c,w_ in((-.30,OC,.24),(.02,(.70,.72,.72),.20),(.30,BL,.24)):ob(m,w_,.16,.28,x,y+.02,0,c,'matte',.012)
            continue
        ob(m,W-.10,.075,D-.08,0,y+.02,0,(.90,.91,.90),'gloss',.010);ob(m,W-.13,.004,D-.11,0,y+.0935,0,(.20,.15,.11),'matte')
        c,h=K_[i]
        for gx in range(7):
            for gz_ in range(2):
                x=-.39+.13*gx;z=-.075+.15*gz_
                for k in range(7):a=k*2.4+gx;t=.35+.55*(k%3)/2;r_=h*.55*(1.1-t*.5);C=tuple(v*(.85+.3*rs.rand()) for v in c);leaf_(m,(x,y+.095,z),(x+r_*cos(a),y+.095+h*(1.25-.5*t),z+r_*sin(a)),h*.42,C)
    return m
def leaf_(m,p,q,w,C):   # one leaf standing from p to q, seen from both sides
    p,q=np.array(p,float),np.array(q,float);d=q-p;s=np.cross(d,(0,1,.01));s=s/max(np.linalg.norm(s),1e-6)*w/2;c=p+d*.62+np.array((0,.006,0));V=np.array([p,c+s,q,c-s]);U_=np.array([(.5,1),(1,.4),(.5,0),(0,.4)],float);n=np.cross(s,d);n=n/max(np.linalg.norm(n),1e-9);n=np.array((n[0]*.4,1.,n[2]*.4))/np.linalg.norm((n[0]*.4,1.,n[2]*.4));m.add('leafm',np.r_[V,V],np.array([(0,1,2),(0,2,3),(6,5,4),(7,6,4)]),np.r_[U_,U_],C,np.tile(n,(8,1)))
def arhlm():   # wall shelf: a miner's old leather-brimmed helmet with its lamp, a tin lunch box, a lump of coal
    m=M();ob(m,.74,.022,.24,0,0,.12);[saw(m,'oak',[(0,0),(.17,0),(.16,-.03),(.03,-.16),(0,-.17)],0,.02,BI) if 0 else ob(m,.022,.13,.16,s*.30,-.13,.08) for s in(-1,1)]
    x=-.17;L(m,'gloss',[(0,.158),(.050,.150),(.092,.120),(.112,.075),(.118,.030),(.150,.022),(.152,.016),(.118,.020),(.112,.022)][::-1],(x,.016,.125),(.80,.60,.18),n=36);T(m,'gloss',[(x,.034+.0,.012+.0),(x,.120,.040),(x,.176,.125),(x,.120,.21),(x,.034,.238)],.008,(.80,.60,.18),7)
    u=M();cy(u,'steel',.034,.030,(0,0,0),ST,n=22);L(u,'glow',[(0,.0315),(.028,.0315)][::-1],C=(1,.95,.80),n=20);L(u,'steel',[(.028,.030),(.037,.032),(.037,.026)],C=ST,n=22) if 0 else None;m.merge(u,(x,.095,.225),rx=pi/2-.25);T(m,'cord',[(x,.10,.225),(x+.06,.13,.19),(x+.10,.08,.12),(x+.10,.03,.07),(x+.20,.026,.06)],.004,IR,6)
    X(m,'gloss',.15,.075,.10,(.09,.0625,.12),(.30,.38,.42),r=.018);L(m,'gloss',[(0,0),(.0,0)],C=W1,n=4) if 0 else T(m,'steel',[(.05,.10,.12),(.055,.125,.12),(.125,.125,.12),(.13,.10,.12)],.004,ST,6)
    rock(m,(.27,.064,.12),.050,5,(.075,.075,.082),.8,'gloss') if 0 else [S(m,'stone',r_,(.27+a,.022+r_*.72,.12+b),(.10,.10,.11),7,.78) for a,b,r_ in((0,0,.050),(.045,.03,.026),(-.035,.045,.020))]
    return m
def arsgn():   # a warning sign on a post in a pail of stones: a walking bear in a triangle, our own drawing
    m=M();L(m,'steel',[(0,0),(.15,0),(.19,.25),(.196,.255),(.186,.25),(.150,.012),(0,.012)],C=(.62,.64,.66),n=30);rs=np.random.RandomState(3)
    for i in range(26):a=i*2.4;r_=.155*sqrt((i+.5)/26);S(m,'stone',.034+.012*rs.rand(),(r_*cos(a),.225+.03*rs.rand(),r_*sin(a)),(.42+.12*rs.rand(),)*3,6,.75)
    T(m,'steel',[(0,.05,0),(0,1.90,0)],.024,ST,14);tri=lambda h:[(-h*1.1547/2,-h/3),(h*1.1547/2,-h/3),(0,2*h/3)];rd=lambda Q,r:[tuple(np.array(p)*(1-r)+np.array(q)*r) for i,p in enumerate(Q) for q in(Q[i-1],Q[(i+1)%3])]
    cy_=1.55;saw(m,'gloss',rd(tri(.80),.07),.026,.006,RD,(0,cy_,0));saw(m,'gloss',rd(tri(.665),.06),.032,.0022,WH,(0,cy_,0))
    B_=[(-.205,-.035),(-.200,.015),(-.165,.055),(-.10,.066),(-.03,.058),(.04,.072),(.085,.070),(.115,.082),(.128,.075),(.150,.070),(.180,.040),(.222,.014),(.224,-.002),(.196,-.012),(.160,-.010),(.130,-.018),(.108,-.045),(.120,-.090),(.138,-.150),(.150,-.168),(.100,-.168),(.075,-.105),(.058,-.060),(.045,-.105),(.030,-.168),(-.020,-.168),(-.004,-.110),(-.010,-.062),(-.075,-.058),(-.090,-.110),(-.110,-.168),(-.160,-.168),(-.140,-.110),(-.150,-.070),(-.170,-.110),(-.205,-.168),(-.248,-.168),(-.215,-.105)]
    pq=[(x*.93+.004,y*.93+.012) for x,y in B_];_poly(m,'black',pq,.0350,IR,(0,cy_));T(m,'black',[(0,cy_-.18,.012),(0,cy_-.18,.030)],.012,IR,8);T(m,'black',[(0,cy_+.30,.012),(0,cy_+.30,.028)],.012,IR,8);return m
def _poly(m,mat,Q,z,C,o=(0,0)):   # a flat cut-out of any outline
    import mapbox_earcut as me
    P=np.array(Q,float);F=me.triangulate_float64(P,np.array([len(P)],np.uint32)).reshape(-1,3).astype(int);V=np.c_[P[:,0]+o[0],P[:,1]+o[1],np.full(len(P),z)];k=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])[:,2]<0;F[k]=F[k][:,::-1];_raw(m,mat,V,F,np.tile((0.,0.,1.),(len(V),1)),C)
def arcot():   # a clump of cotton grass: thin stalks, white tufts
    m=M();rs=np.random.RandomState(11)
    for i in range(70):a=rs.rand()*6.28;r_=.42*sqrt(rs.rand());h=.12+.16*rs.rand();x,z=r_*cos(a),r_*sin(a)*.8;leaf_(m,(x,0,z),(x+.07*cos(a+i),h,z+.07*sin(a+i)),.012,tuple(v*(.8+.4*rs.rand()) for v in(.42,.50,.24)))
    for i in range(34):a=i*2.4;r_=.38*sqrt((i+.5)/34);x,z=r_*cos(a),r_*sin(a)*.8;h=.24+.14*rs.rand();dx,dz=.05*cos(a),.05*sin(a);T(m,'smooth',[(x,0,z),(x+dx*.4,h*.6,z+dz*.4),(x+dx,h,z+dz)],.0022,(.50,.46,.26),4);S(m,'wool',.022+.006*rs.rand(),(x+dx,h+.012,z+dz),(.97,.96,.92),7,1.15);S(m,'wool',.013,(x+dx+.014,h-.004,z+dz+.006),(.95,.94,.90),6,1.1)
    return m
def arrug(W=2.6,D=1.7):   # a thick rug: bands of night blue, green and violet that wave like lights in the sky
    n,k=66,44;xs=np.linspace(-W/2,W/2,n+1);zs=np.linspace(-D/2,D/2,k+1);X_,Z_=np.meshgrid(xs,zs);t=(Z_+D/2)/D;wv=.10*np.sin(X_*2.1+.4)+.05*np.sin(X_*5.3+1.7);u=t+wv
    st_=[(-.3,(.045,.060,.115)),(.18,(.050,.080,.150)),(.30,(.07,.24,.26)),(.42,(.16,.50,.34)),(.50,(.42,.72,.44)),(.545,(.12,.36,.32)),(.64,(.17,.17,.34)),(.74,(.33,.20,.42)),(.82,(.11,.10,.22)),(1.4,(.040,.050,.100))];U_=np.array([a for a,_ in st_]);C_=np.array([c for _,c in st_]);col=np.stack([np.interp(u,U_,C_[:,i]) for i in range(3)],-1)*(1+.10*np.sin(X_*41+3*np.sin(X_*3))[...,None])
    m=M();P=np.stack([X_,np.full_like(X_,.022),Z_],-1).reshape(-1,3);F=np.array([f for j in range(k) for i in range(n) for a in(j*(n+1)+i,) for f in((a,a+n+1,a+1),(a+1,a+n+1,a+n+2))]);_raw2(m,'wool',P,F,(0,1,0),col.reshape(-1,3),np.stack([X_,Z_],-1).reshape(-1,2))
    for w,d,x,z in((W,.012,0,D/2),(W,.012,0,-D/2),(.012,D,W/2,0),(.012,D,-W/2,0)):X(m,'wool',w,.022,d,(x,.011,z),(.05,.06,.11),r=.002)
    return m
def _raw2(m,mat,P,F,n,C,UV):m.add(mat,P,F,UV,C,np.tile(np.array(n,float),(len(P),1)))
def arbks(seed=1):   # a birch bookcase, full for the dark months: books upright and lying, a pair of boxes, a small wooden whale
    m=M();W,D,H=.98,.30,2.06;rs=np.random.RandomState(seed);CL=((.17,.25,.35),(.52,.17,.14),(.80,.74,.60),(.25,.36,.29),(.72,.52,.20),(.40,.43,.45),(.12,.13,.15),(.60,.40,.30),(.86,.84,.78),(.30,.45,.52))
    for q in(-1,1):ob(m,.028,H,D,q*(W/2-.014),0,0,BI,'oak',.003)
    X(m,'oak',W-.056,H-.06,.010,(0,H/2,-D/2+.006),tuple(v*.93 for v in BI),r=.001);Y=[.05,.43,.77,1.11,1.45,1.77,H-.026]
    for y in Y:ob(m,W-.056,.024,D-.012,0,y,.004,BI,'oak',.003)
    for i,y in enumerate(Y[:-1]):
        y0=y+.024;top=Y[i+1]-y0;x=-W/2+.034;e=W/2-.034;odd=int(rs.randint(3))
        while x<e-.02:
            if rs.rand()<.10 and e-x>.24 and x>-.4:   # a few lying down
                h_=0
                for _ in range(int(rs.randint(2,4))):t=rs.uniform(.022,.04);pbx(m,'matte',.205,t-.001,.15,(x+.115,y0+h_+t/2,.02),CL[rs.randint(10)]);pbx(m,'matte',.198,t-.008,.146,(x+.119,y0+h_+t/2,.024),(.88,.85,.77));h_+=t
                x+=.235;continue
            if i==0 and odd!=1 and e-x>.30:   # a wool-covered box at the bottom
                ob(m,.27,.25,.24,x+.14,y0,.01,((.50,.56,.58),(.62,.50,.36),(.36,.42,.38))[rs.randint(3)],'linen',.010);x+=.29;continue
            w=rs.uniform(.018,.046);h_=min(top-.03,rs.uniform(.19,.285));d=rs.uniform(.15,.20)
            if x+w>e:break
            pbx(m,'matte',w-.0015,h_,d,(x+w/2,y0+h_/2,.10-d/2+.02),CL[rs.randint(10)]);pbx(m,'matte',w-.006,.002,d-.012,(x+w/2,y0+h_-.0005+.0012,.10-d/2+.02),(.88,.85,.77));x+=w
            if rs.rand()<.05:x+=rs.uniform(.05,.12)
    y=H+0.;L(m,'oak',[(0,-.18),(.012,-.17),(.045,-.10),(.052,-.03),(.040,.05),(.020,.11),(.010,.16),(0,.165)][::-1] if 0 else [(0,.165),(.010,.16),(.020,.11),(.040,.05),(.052,-.03),(.045,-.10),(.012,-.17),(0,-.18)][::-1],(0,0,0),(.42,.26,.15),n=18) if 0 else None
    return m
def arflu(H=2.0):   # a steel flue on its way up through a room: a collar at the floor, joints, an open guard of thin rods to keep hands off
    m=M();L(m,'black',[(.10,0),(.175,0),(.175,.010),(.12,.022),(.10,.03)],C=IR,n=32);cy(m,'black',.100,H,(0,0,0),IR,n=30);[T(m,'black',ring_(.1015,y,30),.004,(.17,.17,.18),4) for y in(.66,1.32,1.98)]
    for a in np.arange(14)*2*pi/14:T(m,'steel',[(.17*cos(a),.03,.17*sin(a)),(.17*cos(a),1.12,.17*sin(a))],.004,ST,5)
    for y in(.06,.58,1.12):T(m,'steel',ring_(.17,y,28),.005,ST,5)
    for a in(.4,.4+2*pi/3,.4+4*pi/3):T(m,'steel',[(.10*cos(a),1.10,.10*sin(a)),(.17*cos(a),1.10,.17*sin(a))],.004,ST,5)
    return m
def arhrv():   # a box that brings in fresh air and warms it with the used air on its way out: four round ducts, a panel, a drain
    m=M();W,D,y0,H=.72,.52,.50,.98
    for a in(-1,1):
        for b in(-1,1):ob(m,.035,y0,.035,a*(W/2-.05),0,b*(D/2-.05),DG,'black')
    ob(m,W,H,D,0,y0,0,WH,'white',.012);X(m,'white',W-.03,H-.03,.012,(0,y0+H/2,D/2+.006),(.98,.98,.97),r=.008);[T(m,'black',[(s*(W/2-.07),y0+H/2-.07,D/2+.012),(s*(W/2-.07),y0+H/2-.05,D/2+.034),(s*(W/2-.07),y0+H/2+.05,D/2+.034),(s*(W/2-.07),y0+H/2+.07,D/2+.012)],.007,IR,7) for s in(-1,1)]
    X(m,'black',.17,.09,.006,(0,y0+H-.13,D/2+.014),(.05,.06,.07),r=.006);X(m,'glow',.12,.05,.002,(0,y0+H-.125,D/2+.0175),(.45,.75,.80),r=.001)
    for x,z,c in((-.21,-.10,ST),(-.21,.13,ST),(.21,-.10,ST),(.21,.13,ST)):
        y=y0+H;cy(m,'steel',.082,.62,(x,y,z),c,n=26);[T(m,'steel',ring_(.083,y+q,26,x=x,z=z),.0045,(.55,.56,.58),4) for q in(.02,.18,.34,.50)]
    T(m,'white',[(.10,y0+.0,-.12),(.10,.24,-.12),(.13,.16,-.123),(.16,.24,-.128),(.165,.29,-.16),(.17,.30,-D/2)],.014,WH,8);return m
def O(f,*a,**k):return lambda:f(*a,**k)
_n='Arctic';FB=['#8f9a9c','#c9c4b6','#34506b','#7a2f2c','#4f6b5c','#c08a3a'];QL=['#ffffff','#a9bccb','#c9d3c4','#d8b9a8','#8f98a6'];PB=['#ffffff','#c23a2e','#2f5f86','#d9a62e','#3a3d42']
add12(_n,'Heating and cooling',[('ar_stv','Round soapstone stove with a tall glass door','wood fire fireplace slim modern '+_k,arstv),('ar_hex','Heating station for hot water from the town','district heating exchanger meter pumps cabinet mechanical room '+_k,arhex),('ar_flu','Steel flue passing through a room','stovepipe chimney pipe guard rods wood stove '+_k,arflu),('ar_bks','Birch bookcase, well filled','bookshelf books library reading '+_k,arbks),('ar_bk2','Birch bookcase with other books','bookshelf books library reading '+_k,lambda:arbks(5)),('ar_hrv','Fresh-air machine that keeps the heat','ventilation heat recovery ducts fan mechanical room '+_k,arhrv)])
add12(_n,'Seating',[('ar_sof','Birch sofa with loose wool cushions','couch nordic scandinavian wood frame blanket '+_k,arsof,FB),('ar_arm','High-backed birch armchair with a footstool','reading chair wool nordic scandinavian '+_k,ararm,FB),('ar_chr','Birch chair with a bent back and a wool seat','dining nordic scandinavian '+_k,archr,FB),('ar_dab','Daybed for watching the sky','lounge northern lights blanket cushions birch '+_k,ardab)])
add12(_n,'Tables',[('ar_tab','Birch dining table with rounded ends','nordic scandinavian kitchen '+_k,artab)])
add12(_n,'Beds',[('ar_bed','Birch bed with a quilt for each sleeper','double queen nordic scandinavian slats wool throw '+_k,arbed,QL),('ar_be1','Narrow birch bed with a quilt','single twin kids nordic scandinavian '+_k,O(arbed,W=.92,two=0),QL)])
add12(_n,'Storage',[('ar_bot','Birch bench with snow boots under it','shoe rack slippers entry mudroom '+_k,arbot),('ar_grw','Rack of salad greens under grow lights','herbs lettuce indoor garden kitchen shelf '+_k,argrw)])
add12(_n,'Little things',[('ar_prk','Three down parkas on a rail','coats jackets hooks pegs entry mudroom '+_k,arprk),('ar_mit','Mittens, cap and socks drying on a line','knitted wool laundry entry mudroom '+_k,armit),('ar_hlm','Miner’s old helmet, lamp and lunch box on a shelf','coal mine history '+_k,arhlm)],'w')
add12(_n,'Outdoor sports',[('ar_snm','Snowmobile','snow scooter machine skis track winter '+_k,arsnm,PB),('ar_sld','Long wooden cargo sled','snowmobile trailer sledge crate winter '+_k,arsld)])
add12(_n,'Garden',[('ar_sgn','Warning sign with a bear','polar bear triangle road post yard '+_k,arsgn),('ar_cot','Cotton grass','wildflower tundra white tufts plant yard '+_k,arcot)])
add12(_n,'Lamps',[('ar_lmp','Hanging lamp of three nested rings','ceiling pendant nordic scandinavian '+_k,arlmp,['#ffffff','#c23a2e','#2f4f68','#d9a62e','#3a3d42'])],'c')
add12(_n,'Rugs',[('ar_rug','Thick rug in the colors of northern lights','aurora green violet blue wool shag '+_k,arrug)])
LAMP.update(ar_lmp=(2,2.0),ar_grw=(1,1.0))
KIT2+=KIT12[K107:]
