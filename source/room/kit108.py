"""For the homes in the tower: a toy railway on shelves high on the wall, with corners, tunnels, a station and its train; a puppet theater and its puppets; a cupboard of things to borrow; a big paper moon and a mobile of the planets; a bookcase that is a door; spools of thread in every color; giant kitchen tools; a coat stand of pencils. All our own drawing."""
from math import sin,cos,pi,hypot,atan2,sqrt
K108=len(KIT12)
W1=(1,1,1);WD=(.98,.80,.58);DW=(.42,.27,.17);IR=(.10,.10,.11);RD=(.70,.16,.13);BL=(.17,.34,.55);GN=(.22,.45,.32);YE=(.90,.66,.18);CR=(.94,.91,.83);PK=(.86,.52,.52);TE=(.20,.50,.52);OR=(.88,.44,.16);PU=(.42,.30,.55);GY=(.62,.63,.64);SK=(.60,.77,.86)
_T0=T;_S0=S
def S(m,mat,r,c,C=W1,n=12,sy=1):return _S0(m,mat,r,c,C,sy,n=n)
def T(m,mat,p,r,C=W1,n=6):return _T0(m,mat,p,r,n,C)
def ob(m,w,h,d,x,y,z,C=WD,mat='oak',r=.004):X(m,mat,w,h,d,(x,y+h/2,z),C,r=r)
def ring_(r,y,n=24,a0=0,a1=2*pi,x=0,z=0):return [(x+r*cos(a),y,z+r*sin(a)) for a in np.linspace(a0,a1,n+1)]
def tu(m,mat,r,h,c,C=W1,n=12):L(m,mat,[(0,0),(r,0),(r,h),(0,h)],c,C,n=n)   # a plain round block, few triangles
def rod(m,mat,a,b,r,C=W1,n=8):T(m,mat,[a,tuple((np.array(a)+b)/2),b],r,C,n)
def strip(m,mat,path,w,h,y,C):   # a flat ribbon with thickness laid along a path of (x,z)
    P=np.array(path,float);d=np.gradient(P,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];q=np.c_[-d[:,1],d[:,0]]*w/2;a,b=P+q,P-q;V=[];F=[];U=[]
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    for i in range(len(P)):V+=[(a[i,0],y+h,a[i,1]),(b[i,0],y+h,b[i,1]),(a[i,0],y,a[i,1]),(b[i,0],y,b[i,1])];U+=[(s[i],0),(s[i],w),(s[i],h),(s[i],w+h)]
    for i in range(len(P)-1):
        j=4*i;k=j+4
        for q_ in((j,j+1,k+1,k),(j+2,j,k,k+2),(j+1,j+3,k+3,k+1),(j+3,j+2,k+2,k+3)):F+=[(q_[0],q_[1],q_[2]),(q_[0],q_[2],q_[3])]
    V=np.array(V);F=np.array(F);c=np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][2]]-V[F[0][0]]);F=F if c[1]>0 else F[:,::-1]
    V2=V[F.ravel()];n_=np.cross(V2[1::3]-V2[0::3],V2[2::3]-V2[0::3]);n_/=np.linalg.norm(n_,axis=1)[:,None]+1e-12;m.add(mat,V2,np.arange(len(V2)).reshape(-1,3),np.array(U)[F.ravel()],C,np.repeat(n_,3,0))
def sheet8_(m,mat,pts,C=(1,1,1),t=.02,k=1.):   # a flat four-cornered panel with thickness (roof slopes and the like)
    p=np.array(pts,float);n=np.cross(p[1]-p[0],p[2]-p[0]);n/=np.linalg.norm(n);n=n if n[1]>=0 else -n;a=p[1]-p[0];a/=np.linalg.norm(a);b=np.cross(n,a);uv=lambda q:np.stack([(q-p[0])@a*k,(q-p[0])@b*k],1)
    for s in(1,-1):
        q=p+n*t/2*s;F=np.array([[0,i,i+1] for i in range(1,len(p)-1)]);f=np.cross(q[1]-q[0],q[2]-q[0])@n*s;m.add(mat,q,F if f>0 else F[:,::-1],uv(q),C,np.tile(n*s,(len(p),1)))
    for i in range(len(p)):
        j=(i+1)%len(p);q=np.array([p[i]-n*t/2,p[j]-n*t/2,p[j]+n*t/2,p[i]+n*t/2]);w=np.cross(q[1]-q[0],q[3]-q[0]);w/=np.linalg.norm(w);F=np.array([[0,1,2],[0,2,3]]);o=(q.mean(0)-p.mean(0))@w
        m.add(mat,q,F if o>0 else F[:,::-1],np.array([(0,0),(.1,0),(.1,.02),(0,.02)]),C,np.tile(w*np.sign(o),(4,1)))
    return m
RZ,RY,RG=.085,.018,.045   # the middle of the track from the wall, the top of the shelf board, the gauge
def track(m,path):
    P=np.array(path,float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];n=int(s[-1]/.031);d=np.gradient(P,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]
    for i in range(n):
        t=(i+.5)*s[-1]/n;x,z=np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1]);a=atan2(np.interp(t,s,d[:,1]),np.interp(t,s,d[:,0]));u=M();pbx(u,'oak',.011,.005,.075,(0,0,0),DW);m.merge(u,(x,RY+.0025,z),ry=-a)
    q=np.c_[-d[:,1],d[:,0]]
    for e in(-1,1):strip(m,'brass',P+q*e*RG/2,.0035,.007,RY+.005,W1)
SW=(1.05,.93,.76)
def rail1(w=1.):   # a straight length of shelf with track, a low rail along the front, two curly brackets below
    m=M();X(m,'pine',w,.018,.165,(0,.009,.0825),SW,r=.004);X(m,'pine',w,.030,.010,(0,.029,.160),RD if 0 else (.98,.86,.68),r=.003);track(m,[(x,RZ) for x in np.linspace(-w/2,w/2,int(w*8)+1)])
    for x in((0,) if w<.5 else (-w/2+.16,w/2-.16) if w<1.5 else (-w/2+.16,0,w/2-.16)):
        X(m,'pine',.018,.13,.014,(x,-.065,.007),SW,r=.002);T(m,'pine',[(x,-.12,.012),(x,-.10,.055),(x,-.06,.085),(x,-.02,.120),(x,-.004,.150)],.008,SW,8);T(m,'pine',[(x,-.05,.016),(x,-.045,.040),(x,-.02,.052),(x,-.002,.050)],.006,SW,7)
    return m
def railc():   # the corner: a quarter of a circle, from the wall behind it to the wall on its left
    m=M();a=.38;t=np.linspace(0,pi/2,13);O_=[(0,0),(a,0),(a,.165)]+[(a-.0-(a-.165)*sin(q),.165+(a-.165)*(1-cos(q))) for q in t[1:-1]]+[(.165,a),(0,a)];o=M();slab(o,'pine',np.array([(x-a/2,z) for x,z in O_]),0,.018,SW,.003);m.merge(o,(0,.018,0))
    R=a-RZ;track(m,[(a-a/2-R*sin(q),RZ+R*(1-cos(q))) for q in np.linspace(0,pi/2,21)])
    strip(m,'pine',[(a-a/2-(a-.160)*sin(q),.160+(a-.160)*(1-cos(q))) for q in np.linspace(0,pi/2,17)],.010,.030,.014,(.98,.86,.68))
    for x,z,d in((-a/2+.30,.007,0),(-a/2+.007,.30,1)):
        u=M();X(u,'pine',.018,.13,.014,(0,-.065,0),SW,r=.002);T(u,'pine',[(0,-.12,.005),(0,-.10,.048),(0,-.06,.078),(0,-.02,.113),(0,-.004,.140)],.008,SW,8);m.merge(u,(x,0,z),ry=d*pi/2)
    return m
def tunnel():   # the stone mouth of a tunnel, for where the track meets a wall
    m=M();h=.150;r=.058;t=np.linspace(0,pi,13);IN=[(r*cos(a),h-r+r*sin(a)) for a in t];gon_=[(r,0)]+IN+[(-r,0)];upr(m,'matte',[(x*1.0,y+.0) for x,y in gon_],.004,.004,(.01,.01,.012),.0005);RS=np.random.RandomState(4)
    for i in range(9):
        a0,a1=pi*i/9+.02,pi*(i+1)/9-.02;v=.62+.10*RS.rand();upr(m,'stone',[(q*cos(a),h-r+q*sin(a)) for q,a in((r,a0),(r+.034,a0),(r+.034,(a0+a1)/2),(r+.034,a1),(r,a1),(r,(a0+a1)/2))],.016,.030,(v,v*.96,v*.88),.002)
    for s in(-1,1):
        for k in range(3):v=.60+.12*RS.rand();X(m,'stone',.034,.0295,.030,(s*(r+.017),.0152+.0306*k,.016),(v,v*.96,v*.88),r=.002)
        for k in range(6):
            for j in range(2 if k<4 else 1):v=.52+.16*RS.rand();X(m,'stone',.030,.026,.018,(s*(r+.050+.031*j),.0135+.0272*k,.010),(v,v*.97,v*.90),r=.003)
    X(m,'stone',.050,.040,.036,(0,h+.024,.018),(.74,.70,.60),r=.003)
    for i in range(34):a=pi*(i+.5)/34;q=r+.042+.026*RS.rand();S(m,'matte',.006+.006*RS.rand(),(q*1.15*cos(a),h-r+q*sin(a)+.004,.008+.012*RS.rand()),(.10+.08*RS.rand(),.24+.12*RS.rand(),.09),5)
    X(m,'gloss',.030,.018,.002,(0,h+.026,.0372),(.12,.12,.13),r=.0005);return m
def wheels_(u,x,r,z=.0225,C=RD,mat='gloss'):
    for s in(-1,1):cy(u,mat,r,.006,(x,r,s*z+(.003 if s>0 else -.003)),C,n=16,rx=pi/2) if 0 else None;o=M();L(o,mat,[(0,-.003),(r,-.003),(r,.003),(0,.003)],C=C,n=16);u.merge(o,(x,r,s*z),rx=pi/2);o=M();L(o,'brass',[(0,-.0045),(r*.28,-.0045),(r*.28,.0045),(0,.0045)],C=W1,n=8);u.merge(o,(x,r,s*z),rx=pi/2)
def lie(u,mat,r,l,x,y,z,C,n=18):o=M();L(o,mat,[(0,-l/2),(r*.94,-l/2),(r,-l/2+r*.08),(r,l/2-r*.08),(r*.94,l/2),(0,l/2)],C=C,n=n);u.merge(o,(x,y,z),rz=pi/2)
def train():   # a little steam engine, its tender and four wagons, each with its own load
    m=M();x=.40
    def body(w,h,C,x,y=.020,d=.056,mat='gloss'):X(m,mat,w,h,d,(x,y+h/2,0),C,r=.003)
    # engine, heading to +x
    X(m,'gloss',.150,.010,.052,(x,.026,0),IR,r=.002);lie(m,'gloss',.0215,.088,x+.022,.054,0,GN);lie(m,'gloss',.0225,.012,x+.068,.054,0,IR)
    for q in(-.006,.024,.050):lie(m,'brass',.0220,.0035,x+q,.054,0,W1)
    L(m,'gloss',[(.0065,0),(.0065,.020),(.011,.032),(.012,.036),(0,.036)],(x+.058,.072,0),IR,n=14);S(m,'brass',.009,(x+.030,.076,0),W1,12);L(m,'brass',[(.004,0),(.004,.010),(.006,.012),(0,.014)],(x+.006,.073,0),W1,n=10)
    for s in(-1,1):X(m,'gloss',.044,.046,.003,(x-.046,.054,s*.0255),GN,r=.001);X(m,'gloss',.022,.018,.0034,(x-.046,.066,s*.0256),(.65,.80,.86),r=.001)
    X(m,'gloss',.004,.046,.050,(x-.025,.054,0),GN,r=.001);X(m,'gloss',.056,.005,.062,(x-.047,.0795,0),RD,r=.002);S(m,'glow',.005,(x+.0775,.062,0),(1.0,.85,.5),8)
    wheels_(m,x-.040,.0155);wheels_(m,x-.004,.0155);wheels_(m,x+.034,.010);wheels_(m,x+.058,.010);[X(m,'steel',.050,.004,.002,(x-.020,.016,s*.0285),W1,r=.0005) for s in(-1,1)]
    upr(m,'gloss',[(x+.074,.006),(x+.092,.006),(x+.076,.024),(x+.074,.024)],0,.044,RD,.001)
    x-=.140;X(m,'gloss',.092,.006,.050,(x,.022,0),IR,r=.001);body(.088,.026,GN,x,.025,.050);[S(m,'matte',.0075,(x-.034+.0115*(i%7),.052+.002*(i%3),-.014+.014*(i//7)),(.06,.06,.065),6) for i in range(21)];wheels_(m,x-.028,.010);wheels_(m,x+.028,.010)
    def car(x,C,w=.128,h=.030):X(m,'gloss',w,.006,.050,(x,.022,0),IR,r=.001);wheels_(m,x-w*.32,.010);wheels_(m,x+w*.32,.010);X(m,'gloss',w-.004,h,.004,(x,.025+h/2,.024),C,r=.001);X(m,'gloss',w-.004,h,.004,(x,.025+h/2,-.024),C,r=.001);[X(m,'gloss',.004,h,.046,(x+s*(w/2-.004),.025+h/2,0),C,r=.001) for s in(-1,1)];rod(m,'black',(x+w/2,.022,0),(x+w/2+.014,.022,0),.0018,IR,5)
    x-=.128;car(x,RD);RS=np.random.RandomState(2)   # apples
    for i in range(28):S(m,'gloss',.0085,(x-.052+.0150*(i%8)+.004*RS.rand(),.050+.009*(i//16)+.003*RS.rand(),-.013+.013*((i//8)%2)*1.6+.004*RS.rand()),(.72+.15*RS.rand(),.14+.3*(RS.rand()>.7),.10),7)
    x-=.142;car(x,YE,h=.016)   # a stack of logs
    for k,(z,y) in enumerate(((-.015,.036),(.0,.036),(.015,.036),(-.0075,.049),(.0075,.049),(0,.062))):lie(m,'bark',.0072,.112,x,y,z,(.8,.7,.6),10);[lie(m,'pine',.0062,.002,x+s*.0565,y,z,WD,10) for s in(-1,1)]
    x-=.142;car(x,BL,h=.022)   # a garden on wheels
    X(m,'matte',.116,.006,.042,(x,.043,0),(.16,.10,.07),r=.001)
    for i in range(16):p=(x-.052+.0070*i,.050,-.012+.024*RS.rand());rod(m,'matte',p,(p[0],.062+.012*RS.rand(),p[2]),.0012,(.25,.50,.20),4);S(m,'gloss',.0050,(p[0],.068+.010*RS.rand(),p[2]),((.86,.30,.35),(.95,.75,.20),(.80,.50,.75),(.95,.93,.88))[i%4],6)
    for i in range(12):S(m,'matte',.006,(x-.052+.0094*i,.050,-.014+.028*RS.rand()),(.22,.46,.18),6)
    x-=.136;X(m,'gloss',.112,.006,.050,(x,.022,0),IR,r=.001);body(.108,.040,RD,x,.025,.052);X(m,'gloss',.122,.005,.062,(x,.0675,0),IR,r=.002);X(m,'gloss',.040,.018,.036,(x-.008,.078,0),RD,r=.002);X(m,'gloss',.048,.004,.044,(x-.008,.089,0),IR,r=.001);wheels_(m,x-.036,.010);wheels_(m,x+.036,.010)
    for s in(-1,1):[X(m,'glow',.016,.015,.002,(x+q,.047,s*.0262),(1.0,.80,.45),r=.0005) for q in(-.034,0,.034)]
    rod(m,'black',(x+.056,.022,0),(x+.070,.022,0),.0018,IR,5);return m
def station():   # a small station for the shelf: a hall with a clock, a roof over the platform, a bench, two lamps, a painted signal
    m=M();X(m,'pine',.62,.020,.120,(0,.010,0),CR,r=.002);X(m,'gloss',.20,.105,.075,(-.15,.0725,-.018),(.93,.84,.62),r=.002);[X(m,'gloss',.206,.008,.080,(-.15,y,-.018),RD,r=.001) for y in(.026,.122)]
    for s in(-1,1):sheet8_(m,'gloss',[(-.27,.128,-.018+s*.058),(-.03,.128,-.018+s*.058),(-.03,.172,-.018),(-.27,.172,-.018)],(.30,.36,.40),t=.005)
    for x in(-.249,-.051):upr(m,'gloss',[(-.0375,.126),(.0375,.126),(0,.160)],0,.004,(.93,.84,.62),.0005) if 0 else None
    for x in(-.25,-.05):o=M();upr(o,'gloss',[(-.040,.124),(.040,.124),(0,.166)],0,.004,(.93,.84,.62),.0005);m.merge(o,(x*.99,0,-.018),ry=pi/2)
    for x in(-.215,-.085):X(m,'glow',.034,.042,.002,(x,.075,.0202),(1.0,.82,.50),r=.0005);X(m,'gloss',.042,.004,.006,(x,.052,.022),W1,r=.0005);X(m,'gloss',.002,.042,.004,(x,.075,.0215),W1,r=.0002)
    X(m,'gloss',.036,.072,.003,(-.15,.057,.0203),GN,r=.001);S(m,'brass',.0028,(-.137,.055,.023),W1,6)
    X(m,'gloss',.052,.060,.052,(-.15,.185,-.018),(.93,.84,.62),r=.002);o=M();L(o,'gloss',[(0,0),(.019,0),(.019,.003),(0,.003)],C=W1,n=20);m.merge(o,(-.15,.187,.0085),rx=pi/2);T(m,'black',[(-.15,.187,.0125),(-.15,.194,.0125),(-.15,.200,.0125)],.0012,IR,4);T(m,'black',[(-.15,.187,.0125),(-.145,.185,.0125),(-.140,.183,.0125)],.0012,IR,4)
    for a in range(4):o=M();upr(o,'gloss',[(-.034,0),(.034,0),(0,.046)],0,.003,(.30,.36,.40),.0005);u=M();u.merge(o,(0,0,0),rx=-.62);m.merge(u,(-.15+.030*sin(a*pi/2),.214,-.018+.030*cos(a*pi/2)),ry=a*pi/2)
    S(m,'brass',.004,(-.15,.255,-.018),W1,8)
    for x in(-.02,.10,.22):rod(m,'gloss',(x,.020,.030),(x,.110,.030),.0032,GN,8);[T(m,'gloss',[(x,.090,.030),(x+s*.012,.104,.030),(x+s*.026,.110,.030)],.0020,GN,6) for s in(-1,1)]
    sheet8_(m,'gloss',[(-.05,.112,.052),(.28,.112,.052),(.28,.124,-.050),(-.05,.124,-.050)],RD,t=.005);[X(m,'gloss',.018,.012,.003,(-.04+.0205*i,.107,.052),W1 if i%2 else RD,r=.0005) for i in range(16)]
    for x in(.03,.16):X(m,'oak',.080,.004,.020,(x,.040,-.012),WD,r=.001);X(m,'oak',.080,.018,.003,(x,.056,-.025),WD,r=.001);[X(m,'black',.003,.020,.018,(x+s*.032,.030,-.012),IR,r=.0005) for s in(-1,1)]
    for i,(x,C) in enumerate(((.082,BL),(.092,OR),(.100,DW))):X(m,'leather',.012,.016+.003*i,.022,(x+.013*i*0,.030,.004-.016*i),C,r=.002)
    rod(m,'black',(.285,.02,.03),(.285,.150,.03),.0028,IR,8);X(m,'gloss',.050,.012,.002,(.262,.142,.034),RD,r=.0005);S(m,'glow',.005,(.285,.128,.035),(.3,1.0,.4),8);return m
def curtn(m,x0,x1,y0,y1,z,C,n=9,mat='satnn',amp=.018,gather=0.):   # a hanging curtain in soft folds; gathered to one side at the height of the tie
    k=n*8;U_=np.linspace(0,1,k+1);J=np.linspace(0,1,13);P=[];U=[];F=[]
    for j in J:
        y=y0+(y1-y0)*j;g=1-abs(gather)*max(0,sin(pi*min(1,j*1.15)))**1.2
        for u in U_:
            w=(x1-x0)*g;x=(x0+w*u) if gather>=0 else (x1-w*(1-u));P.append((x,y,z+amp*sin(2*pi*n*u)*(.6+.4*(1-j))));U.append((u*(x1-x0)*2,j*(y1-y0)))
    for j in range(len(J)-1):
        for i in range(k):a=j*(k+1)+i;F+=[(a,a+1,a+k+2),(a,a+k+2,a+k+1)]
    P=np.array(P);F=np.array(F);N=np.zeros_like(P);f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);[np.add.at(N,F[:,q],f) for q in range(3)];N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;m.add(mat,P,F,np.array(U),C,N);m.add(mat,P-N*.002,F[:,::-1],np.array(U),C,-N)
def pup(m,k,x,y,z,s=1.,ry=0.):   # one hand puppet, .30 high: a soft body with two arms and an animal's head
    u=M();B_,H_=dict(fox=((.24,.42,.38),(.80,.38,.14)),owl=((.55,.30,.18),(.62,.48,.34)),frog=((.86,.62,.20),(.36,.60,.24)),rab=((.42,.50,.66),(.88,.84,.78)),dra=((.45,.26,.48),(.22,.52,.50)),whl=((.82,.80,.74),(.24,.40,.58)),bea=((.66,.20,.18),(.50,.33,.20)),moo=((.14,.18,.36),(.95,.88,.62)))[k]
    L(u,'wool',[(0,0),(.062,0),(.060,.02),(.046,.10),(.034,.16),(.026,.175),(0,.176)],C=B_,n=18);[T(u,'wool',[(e*.030,.150,0),(e*.058,.146,.010),(e*.082,.158,.018)],.015,B_,8) for e in(-1,1)];[S(u,'wool',.016,(e*.086,.160,.019),H_,9) for e in(-1,1)]
    [S(u,'gloss',.006,(0,.05+.036*i,.056-.010*i),YE,7) for i in range(3)];c=(0,.222,.004);S(u,'wool',.050,c,H_,16)
    eye=lambda X_,Y_,Z_,r=.006:[S(u,'gloss',r,(e*X_,Y_,Z_),(.03,.03,.03),8) for e in(-1,1)]
    if k=='moo':
        o=M();a=np.linspace(-1.9,1.9,25);Q=[(.075*cos(t),.075*sin(t)) for t in a];b=np.linspace(1.9,-1.9,25)*.72;Q+=[(.075*cos(1.9)+ (.060*cos(t*1.0)+.060)*.62-.018,.071*sin(t*1.30)) for t in b[2:-2]];upr(o,'gloss',Q,0,.022,H_,.004);u.merge(o,(-.012,.235,.040),ry=0);S(u,'gloss',.005,(.028,.250,.056),(.05,.05,.08),7);T(u,'gloss',[(.020,.212,.054),(.030,.206,.054),(.040,.210,.054)],.002,(.05,.05,.08),5)
    elif k=='whl':
        S(u,'wool',.060,(0,.228,.014),H_,16,.85);S(u,'wool',.046,(0,.210,.030),(.90,.92,.92),12,.62);eye(.044,.232,.050);[T(u,'wool',[(0,.262,-.028),(e*.020,.285,-.045),(e*.040,.300,-.040)],.008,H_,6) for e in(-1,1)];[T(u,'gloss',[(e*.004,.275,.010),(e*.012,.305,.010),(e*.026,.298,.012)],.003,(.75,.88,.95),6) for e in(-1,1)]
    elif k=='owl':
        [ (S(u,'wool',.021,(e*.021,.232,.040),(.94,.90,.82),12,1.0),S(u,'gloss',.010,(e*.021,.232,.056),(.88,.60,.10),10),S(u,'gloss',.005,(e*.021,.232,.064),(.02,.02,.02),7)) for e in(-1,1)];L(u,'gloss',[(0,-.012),(.007,0),(0,.010)],(0,.214,.054),YE,n=8);[L(u,'wool',[(.012,0),(.008,.014),(0,.028)],(e*.030,.258,0),H_,n=8) for e in(-1,1)]
    else:
        if k in('fox','bea','rab','dra'):S(u,'wool',.026 if k!='fox' else .024,(0,.210,.046),(.95,.92,.86) if k!='dra' else (.34,.64,.58),12,.8);S(u,'gloss',.0075,(0,.216,.071),(.04,.03,.03) if k!='rab' else (.80,.45,.45),8)
        if k=='fox':L(u,'wool',[(0,-.018),(.010,-.010),(.018,.012),(0,.02)],(0,.210,.064),(.93,.90,.84),n=10)
        eye(.019,.236,.044)
        if k=='fox':[L(u,'wool',[(.016,0),(.010,.020),(0,.040)],(e*.030,.256,0),H_,n=9) for e in(-1,1)];[L(u,'wool',[(.009,0),(.005,.012),(0,.024)],(e*.030,.262,.009),(.12,.09,.08),n=8) for e in(-1,1)]
        if k=='bea':[S(u,'wool',.018,(e*.036,.262,.0),H_,10) for e in(-1,1)];[S(u,'wool',.010,(e*.036,.262,.013),(.80,.62,.46),8) for e in(-1,1)]
        if k=='rab':[T(u,'wool',[(e*.018,.262,0),(e*.024,.300,-.004),(e*.032+.012*(e>0),.336,-.004+.010*(e>0))],.011,H_,8) for e in(-1,1)]
        if k=='frog':[(S(u,'wool',.019,(e*.026,.264,.018),H_,10),S(u,'gloss',.010,(e*.026,.268,.031),(.95,.95,.90),9),S(u,'gloss',.005,(e*.026,.268,.040),(.02,.02,.02),7)) for e in(-1,1)];T(u,'gloss',[(-.030,.212,.040),(0,.202,.054),(.030,.212,.040)],.0025,(.12,.22,.10),5)
        if k=='dra':[L(u,'wool',[(.009,0),(.005,.016),(0,.030)],(0,.262-.020*i+.004,-.012-.018*i),OR,n=7) for i in range(3)];[L(u,'gloss',[(.006,0),(.003,.014),(0,.022)],(e*.022,.264,.014),CR,n=7) for e in(-1,1)]
    m.merge(u,(x,y,z),ry=ry,k=s) if s!=1. else m.merge(u,(x,y,z),ry=ry)
def theat():   # a puppet theater a child can stand behind: painted boards, a gilded arch, red curtains, a sky with a cardboard moon
    m=M();W,D,H=1.24,.46,1.86;P_=(.20,.32,.46);z=D/2-.02
    ob(m,W,.92,.030,0,.0,z,P_,'white',.006);[ob(m,.030,1.62,D-.04,s*(W/2-.015),0,-.01,P_,'white',.006) for s in(-1,1)];ob(m,W-.04,.035,.17,0,.92,z-.045,YE,'white',.008);[ob(m,W,.055,.012,0,y,z+.019,YE,'brass' if 0 else 'white',.003) for y in(.02,.845)]
    for i in range(5):   # diamonds along the foot
        x=-.46+.23*i;upr(m,'white',[(x-.075,.46),(x,.30),(x+.075,.46),(x,.62)],z+.020,.010,(RD,YE)[i%2],.003);upr(m,'white',[(x-.035,.46),(x,.385),(x+.035,.46),(x,.535)],z+.027,.008,CR,.002)
    for s in(-1,1):ob(m,.115,.70,.030,s*(W/2-.0575),.92,z,P_,'white',.005);ob(m,.020,.64,.010,s*(W/2-.10),.95,z+.018,YE,'white',.003);S(m,'brass',.030,(s*(W/2-.05),1.90,z),W1,14);cy(m,'brass',.014,.03,(s*(W/2-.05),1.855,z),W1,n=12)
    a=np.linspace(0,pi,21);r=.505;Q=[(W/2,1.60),(W/2,1.86)]+[(.40*cos(t)+0,1.86+.16*sin(t)) for t in a]+[(-W/2,1.86),(-W/2,1.60)]+[(-r*cos(t),1.60+.10*sin(t)) for t in a];upr(m,'white',Q,z,.030,P_,.004)
    T(m,'white',[(-r*cos(t),1.60+.10*sin(t),z+.018) for t in a],.011,YE,8);T(m,'white',[(-.40*cos(t),1.86+.16*sin(t),z+.016) for t in a],.011,YE,8)
    for i in range(11):t=pi*(i+.5)/11;S(m,'glow',.012,(-.345*cos(t),1.855+.105*sin(t),z+.020),(1.0,.82,.48),8)
    st=[(.060*(1 if i%2==0 else .42)*sin(i*pi/5),1.905+.060*(1 if i%2==0 else .42)*cos(i*pi/5)) for i in range(10)];upr(m,'white',st,z+.022,.014,YE,.002)
    for s in(-1,1):curtn(m,-r if s<0 else 0,0 if s<0 else r,.965,1.66,z-.035,(.62,.10,.11),7,gather=.60*(1 if s<0 else -1));T(m,'brass',[(s*.505,1.27,z-.02),(s*.40,1.255,z+.004),(s*.31,1.265,z-.02)],.009,W1,7)
    curtn(m,-r,r,1.56,1.70,z-.018,(.68,.12,.12),13,amp=.010)
    ob(m,W-.05,.80,.010,0,.90,-D/2+.03,(.16,.22,.42),'white',.002);RS=np.random.RandomState(7);[S(m,'glow',.005+.003*RS.rand(),(-.50+1.0*RS.rand(),1.25+.40*RS.rand(),-D/2+.038),(1.,.95,.75),6) for i in range(22)]
    o=M();L(o,'gloss',[(0,0),(.085,0),(.085,.006),(0,.006)],C=(.96,.89,.66),n=28);m.merge(o,(.24,1.46,-D/2+.045),rx=pi/2)
    for k,(C,y,am,ph) in enumerate((((.20,.38,.42),1.13,.050,0.),((.16,.34,.26),1.04,.040,1.6))):xs=np.linspace(-W/2+.04,W/2-.04,25);upr(m,'white',[(W/2-.04,.90),*[(x,y+am*sin(5.2*x+ph)+.02*sin(13*x)) for x in xs[::-1]],(-W/2+.04,.90)][::-1],-D/2+.07+.05*k,.008,C,.0015)
    pup(m,'fox',-.22,.955,z-.06,1.15,.35);pup(m,'owl',.05,.955,z-.055,1.15,0);pup(m,'dra',.29,.955,z-.06,1.15,-.4);return m
def puprk():   # six hand puppets resting on a rail of pegs
    m=M();X(m,'pine',1.22,.09,.020,(0,.40,.010),WD,r=.006);X(m,'pine',1.22,.020,.10,(0,.075,.05),WD,r=.004);[X(m,'pine',.018,.34,.018,(s*.58,.235,.010),WD,r=.003) for s in(-1,1)]
    for i,k in enumerate(('rab','frog','bea','whl','moo','fox')):x=-.50+.20*i;rod(m,'pine',(x,.40,.02),(x,.415,.07),.008,WD,8);pup(m,k,x,.086,.055,1.0,.15*(-1)**i)
    return m
def lotcab():   # a cupboard of things to borrow: a pigeonhole and a number for each
    m=M();W,H,D=1.62,2.08,.42;n,k=5,6;C=(.36,.50,.47);Z=D/2
    [ob(m,.022,H,D,x,0,0,C,'white',.003) for x in(-W/2+.011,W/2-.011)];ob(m,W,.03,D+.02,0,H,0,C,'white',.005);ob(m,W-.03,H-.02,.010,0,.01,-Z+.006,(.30,.42,.40),'white',.002);ob(m,W-.02,.08,D-.03,0,0,-.01,(.24,.33,.32),'white',.003)
    cw=(W-.044)/n;ch=(H-.10)/k
    for i in range(1,n):ob(m,.016,H-.08,D-.012,-W/2+.022+cw*i,.08,-.002,C,'white',.002)
    for j in range(k):ob(m,W-.04,.016,D-.012,0,.08+ch*j,-.002,C,'white',.002)
    at=lambda i,j:(-W/2+.022+cw*(i+.5),.096+ch*j,.02);z=Z+.001
    for j in range(k):
        for i in range(n):x,y,_=at(i,j);pbx(m,'gloss',.052,.022,.003,(x,y+ch-.016,z),CR);[pbx(m,'gloss',.0035,.012,.001,(x-.012+.008*q,y+ch-.016,z+.002),IR) for q in range(1+(i+j)%4)]
    def bx_(i,j,w,h,d,C,dx=0,dy=0,dz=0,mat='gloss',r=.008):x,y,q=at(i,j);X(m,mat,w,h,d,(x+dx,y+dy+h/2,q+dz),C,r=r)
    def cl(i,j,r,h,C,dx=0,dy=0,dz=0,mat='gloss',n_=16):x,y,q=at(i,j);tu(m,mat,r,h,(x+dx,y+dy,q+dz),C,n_)
    def bl(i,j,r,C,dx=0,dy=0,dz=0,mat='gloss',sy=1.):x,y,q=at(i,j);S(m,mat,r,(x+dx,y+dy+r*sy,q+dz),C,10,sy)
    def tb(i,j,p,r,C,mat='gloss'):x,y,q=at(i,j);T(m,mat,[(x+a,y+b,q+c) for a,b,c in p],r,C,8)
    # foot row: heavy things
    bx_(0,0,.22,.13,.30,RD,mat='gloss',r=.012);tb(0,0,[(-.07,.13,0),(-.05,.17,0),(.05,.17,0),(.07,.13,0)],.008,IR);bx_(0,0,.05,.03,.004,GY,dz=.151,dy=.08)          # tool case
    cl(1,0,.075,.23,(.85,.45,.10),dx=0);tb(1,0,[(0,.23,0),(.05,.27,.06),(.09,.20,.13),(.07,.05,.14)],.014,IR);cl(1,0,.080,.02,IR,dy=.20)                                     # vacuum
    bx_(2,0,.25,.20,.22,TE,mat='gloss',r=.02);bx_(2,0,.25,.025,.225,W1,dy=.20,r=.01);tb(2,0,[(-.10,.21,0),(-.09,.26,0),(.09,.26,0),(.10,.21,0)],.008,W1)                       # cooler
    for q in range(4):cl(3,0,.030,.27,(.20,.40,.28) if q%2 else (.72,.62,.30),dx=-.09+.06*q,dz=.02*(q%2))                                                                  # tent and poles
    [tb(3,0,[(-.12,.06+.12*q,.055),(0,.06+.12*q,.062),(.12,.06+.12*q,.055)],.005,IR) for q in(0,1)]
    bx_(4,0,.20,.26,.20,(.80,.68,.50),mat='oak',r=.004);bx_(4,0,.14,.16,.004,(.70,.56,.38),dz=.101,dy=.05,mat='oak')                                                        # crate of games
    # ladders of small things
    cl(0,1,.11,.055,(.86,.86,.88),mat='steel');cl(0,1,.115,.050,(.20,.20,.22),dy=.057);tb(0,1,[(0,.08,.10),(0,.085,.15),(0,.08,.18)],.012,IR)                                 # waffle iron
    bl(1,1,.10,(.88,.44,.16),mat='leather');[tb(1,1,[(.10*cos(t),.10+.10*sin(t),.0) for t in np.linspace(0,2*pi,21)],.002,IR)]                                              # basketball
    bx_(2,1,.24,.10,.20,(.18,.18,.20));cy(m,'steel',.030,.03,(at(2,1)[0]+.06,at(2,1)[1]+.05,at(2,1)[2]+.10),GY,n=18,rx=pi/2);bx_(2,1,.06,.012,.004,GY,dx=-.06,dy=.07,dz=.101)      # projector
    for s in(-1,1):bx_(3,1,.062,.09,.20,(.86,.85,.80),dx=s*.055,dy=.05,mat='leather',r=.02);bx_(3,1,.062,.09,.07,(.86,.85,.80),dx=s*.055,dy=.12,dz=-.06,mat='leather',r=.02);[cl(3,1,.024,.02,RD,dx=s*.055+e*.018,dy=.015,dz=f*.065) for e in(-1,1) for f in(-1,1)]   # roller skates
    bx_(4,1,.26,.09,.18,(.92,.92,.90),r=.015);bx_(4,1,.26,.17,.05,(.92,.92,.90),dy=.10,dz=-.05,r=.012);bx_(4,1,.08,.13,.16,(.92,.92,.90),dx=.09,dy=.14,dz=.0,r=.012);cl(4,1,.022,.012,YE,dx=-.08,dy=.265,dz=-.05)   # sewing machine
    for q,(C,a) in enumerate(((RD,.0),(BL,.04),(YE,.08))):cl(0,2,.10-.012*q,.045,C,dy=.047*q)                                                                                 # cake tins
    tb(1,2,[(-.10,.01,0),(-.05,.03,.03),(.0,.05,.0),(.05,.03,-.03),(.10,.01,0)],.030,PU,'wool');tb(1,2,[(-.09,.09,.02),(0,.11,-.02),(.09,.09,.02)],.030,(.55,.42,.68),'wool')    # yoga things
    cl(2,2,.055,.20,GN,dx=-.07);cl(2,2,.058,.02,IR,dx=-.07,dy=.20);cl(2,2,.045,.17,(.80,.30,.20),dx=.07);cl(2,2,.048,.02,IR,dx=.07,dy=.17)                                     # flasks
    bx_(3,2,.20,.14,.10,IR,r=.012);cy(m,'gloss',.048,.05,(at(3,2)[0],at(3,2)[1]+.07,at(3,2)[2]+.05),(.10,.10,.12),n=22,rx=pi/2);cy(m,'steel',.036,.004,(at(3,2)[0],at(3,2)[1]+.07,at(3,2)[2]+.10),SK,n=22,rx=pi/2);bx_(3,2,.07,.03,.06,IR,dy=.14)     # camera
    bl(4,2,.095,(.93,.93,.92),mat='gloss');[S(m,'gloss',.028,(at(4,2)[0]+.095*a,at(4,2)[1]+.095+.095*b,at(4,2)[2]+.095*c-.012*c),IR,8,1.) for a,b,c in((0,.1,.98),(.75,.35,.55),(-.75,.35,.55),(.45,-.65,.60),(-.45,-.65,.60))]    # ball
    # books of songs, a ukulele, binoculars, an umbrella pair, a globe
    for q in range(9):bx_(0,3,.024,.20+.03*(q%3)/2,.17,((RD,BL,YE,GN,PU,TE)[q%6]),dx=-.115+.0272*q,mat='matte',r=.002)
    x,y,q=at(1,3);u=M();[S(u,'oak',r_,(0,y_,0),(.95,.68,.40),16,1.) for r_,y_ in()];L(u,'oak',[(0,-.022),(.070,-.022),(.074,0),(.070,.022),(0,.022)],C=(1.0,.70,.42),n=24);o=M();o.merge(u,(0,.075,0),rx=pi/2);u=M();L(u,'oak',[(0,-.021),(.052,-.021),(.055,0),(.052,.021),(0,.021)],C=(1.0,.70,.42),n=22);o.merge(u,(0,.155,0),rx=pi/2);X(o,'oak',.024,.14,.012,(0,.235,.018),DW,r=.002);cy(o,'black',.022,.002,(0,.118,.022),IR,n=16,rx=pi/2);X(o,'oak',.034,.040,.010,(0,.305,.016),(1.0,.70,.42),r=.003);m.merge(o,(x-.02,y+.004,q-.05),rz=.12)
    for s in(-1,1):o=M();L(o,'black',[(.026,0),(.030,.01),(.030,.05),(.020,.09),(.020,.13),(.024,.14),(0,.14),(0,0)],C=IR,n=16);m.merge(o,(at(2,3)[0]+s*.036,at(2,3)[1],at(2,3)[2]))
    bx_(2,3,.05,.03,.03,IR,dy=.07)
    x,y,q=at(3,3);cy(m,'oak',.05,.015,(x,y,q),DW,n=20);cy(m,'brass',.008,.04,(x,y+.015,q),W1,n=10);S(m,'gloss',.080,(x,y+.135,q),(.30,.55,.68),20);[S(m,'gloss',.034,(x+.052*a,y+.135+.052*b,q+.052*c),(.50,.62,.32),9) for a,b,c in((.5,.5,.72),(-.6,.2,.75),(.2,-.6,.75),(.9,-.1,.40),(-.3,.85,.4))]
    bx_(4,3,.24,.17,.13,(.55,.38,.24),mat='leather',r=.02);tb(4,3,[(-.05,.17,0),(-.04,.21,0),(.04,.21,0),(.05,.17,0)],.008,DW);[bx_(4,3,.014,.17,.134,DW,dx=e*.07,mat='leather',r=.002) for e in(-1,1)]
    # upper rows: baskets, folded blankets, a lantern, hats, board games
    for i,C in((0,(.75,.60,.40)),(3,(.62,.48,.34))):bx_(i,4,.25,.17,.27,C,mat='cord',r=.02);bx_(i,4,.10,.035,.004,CR,dy=.09,dz=.136)
    for q,C in enumerate((PK,CR,TE,OR)):bx_(1,4,.25,.050,.25,C,dy=.052*q,mat='wool',r=.02)
    cl(2,4,.05,.03,GN);cl(2,4,.040,.11,(1.0,.88,.60),dy=.03,mat='glow');cl(2,4,.052,.02,GN,dy=.14);tb(2,4,[(-.045,.15,0),(-.03,.22,0),(.03,.22,0),(.045,.15,0)],.004,GY)
    for q,C in enumerate((RD,BL,YE,GN,CR)):bx_(4,4,.25-.01*(q%2),.034,.25,C,dy=.035*q,mat='matte',r=.003)
    L(m,'wool',[(0,.10),(.05,.095),(.062,.04),(.064,.012),(.12,.006),(.12,0),(0,0)][::-1],at(0,5),(.72,.58,.36),n=26);L(m,'wool',[(0,0),(.066,0),(.068,.03),(.064,.032),(0,.032)],(at(0,5)[0],at(0,5)[1]+.008,at(0,5)[2]),(.45,.18,.16),n=22)
    for q in range(7):cl(1,5,.012,.24-.02*(q%3),(RD,YE,BL,GN,OR,PU,CR)[q],dx=-.09+.03*q,dz=.02*(q%2),n_=10)                                                                           # skittles
    [S(m,'gloss',.020,(at(1,5)[0]-.09+.03*q,at(1,5)[1]+.24-.02*(q%3),at(1,5)[2]+.02*(q%2)),(RD,YE,BL,GN,OR,PU,CR)[q],8) for q in range(7)]
    cl(2,5,.10,.09,(.80,.24,.20));cl(2,5,.104,.012,CR,dy=.09);[tb(2,5,[(.101*cos(t),.0,.101*sin(t)),(.101*cos(t+.35),.045,.101*sin(t+.35)),(.101*cos(t+.7),.09,.101*sin(t+.7))],.003,YE) for t in np.arange(8)*2*pi/8]   # drum
    bx_(3,5,.24,.18,.12,SK,mat='gloss',r=.03);bx_(3,5,.16,.10,.004,CR,dy=.04,dz=.061);tb(3,5,[(-.06,.18,0),(-.05,.22,0),(.05,.22,0),(.06,.18,0)],.007,BL)
    bl(4,5,.075,(.95,.80,.25),dx=-.04);bl(4,5,.050,(.40,.70,.40),dx=.075,dz=.05);return m
def moon_():   # a big paper moon on a cord, its seas brushed on in gray
    m=M();R=.37;y0=.02;c=np.array([0,R+y0,0]);n=44;k=22;V=[];U=[];N=[];C_=[];RS=np.random.RandomState(3);cr=[(np.array(v)/np.linalg.norm(v),r) for v,r in(((.3,.5,.8),.42),((-.45,.35,.8),.34),((-.2,-.1,1.),.30),((.55,-.05,.8),.26),((.1,-.7,.7),.13),((-.5,-.5,.7),.22),((-.9,.1,.3),.35),((.9,.4,-.2),.30),((.2,.2,-1),.40),((-.5,.5,-.7),.32),((.4,-.5,-.8),.25),((.8,-.5,.2),.18))]
    sp=[(v/np.linalg.norm(v),.03+.05*q) for v,q in((RS.randn(3),RS.rand()) for _ in range(46))]
    for j in range(k+1):
        for i in range(n+1):
            t,f=pi*j/k,2*pi*i/n;d=np.array([sin(t)*sin(f),cos(t),sin(t)*cos(f)]);g=1.
            for v,r in cr:q=1-min(1,sqrt(max(0,2-2*float(d@v)))/r);g-=.20*q**.6*(q>0)
            for v,r in sp:q=sqrt(max(0,2-2*float(d@v)))/r;g+=(-.10 if q<.75 else .10)*(q<1)
            V.append(c+d*R*(1+.004*(g-1)));N.append(d);U.append((i/n*2,j/k));g=min(1.,max(.2,1-1.9*(1-g)));C_.append((g*.62,g*.55,g*.42))
    F=[];[F.extend(((j*(n+1)+i,(j+1)*(n+1)+i,(j+1)*(n+1)+i+1),(j*(n+1)+i,(j+1)*(n+1)+i+1,j*(n+1)+i+1))) for j in range(k) for i in range(n)]
    V=np.array(V);F=np.array(F);f=np.cross(V[F[60][1]]-V[F[60][0]],V[F[60][2]]-V[F[60][0]])@np.array(N)[F[60][0]];F=F if f>0 else F[:,::-1];m.add('glow',V,F,np.array(U),np.array(C_),np.array(N))
    T(m,'cord',[(0,2*R+y0-.004,0),(0,1.0,0),(0,1.22,0)],.004,(.85,.82,.74),6);L(m,'white',[(0,1.20),(.045,1.20),(.050,1.215),(.050,1.235),(0,1.235)],C=W1,n=22);return m
def planets():   # the sun and eight planets on thin hoops, for over a bed
    m=M();y=.36;S(m,'glow',.085,(0,y,0),(1.0,.70,.25),20);T(m,'brass',[(0,y+.08,0),(0,.60,0),(0,.86,0)],.004,W1,6);L(m,'brass',[(0,.85),(.04,.85),(.045,.862),(.045,.88),(0,.88)],C=W1,n=20)
    for i,(R,r,C,a) in enumerate(((.13,.011,(.62,.58,.54),.5),(.18,.018,(.90,.76,.46),2.4),(.235,.020,(.25,.50,.76),4.0),(.285,.015,(.78,.34,.20),5.6),(.365,.050,(.84,.66,.48),1.2),(.455,.042,(.90,.80,.56),3.3),(.525,.028,(.62,.84,.86),5.0),(.590,.027,(.26,.40,.78),.1))):
        T(m,'brass',ring_(R,y+.0,40),.0016,W1,5);p=(R*cos(a),y-.0,R*sin(a));S(m,'gloss',r,p,C,16)
        if i==4:[T(m,'gloss',ring_(sqrt(max(1e-6,r*r-q*q))*1.004,y+q,22,x=p[0],z=p[2]),.0024,(.62,.40,.26),5) for q in(-.018,.004,.022)]
        if i==5:
            for q in(.056,.064,.072):u=M();T(u,'gloss',ring_(q,0,30),.0026,(.82,.72,.52),5);m.merge(u,p,rx=.42)
        if i==2:S(m,'gloss',.006,(p[0]+.032,y+.012,p[2]),(.85,.85,.83),8);[S(m,'gloss',.009,(p[0]+.013*q,y+.010*w,p[2]+.013),(.36,.58,.30),7) for q,w in((.4,.6),(-.7,-.3))]
    for a in(.3,.3+pi/2,.3+pi,.3+3*pi/2):T(m,'brass',[(.10*cos(a),y,.10*sin(a)),(.35*cos(a),y+.001,.35*sin(a)),(.59*cos(a),y,.59*sin(a))],.0018,W1,5);T(m,'cord',[(.50*cos(a),y,.50*sin(a)),(.25*cos(a),y+.22,.25*sin(a)),(0,.80,0)],.0012,CR,4)
    return m
def threads():   # a board of pegs with spools of thread, arranged like a rainbow
    m=M();W,H=1.16,.86;X(m,'pine',W,H,.016,(0,H/2,.008),(1.02,.86,.66),r=.004)
    for a,b,w,h in((0,.012,W+.03,.026),(0,H-.012,W+.03,.026)):X(m,'pine',w,h,.026,(a,b,.013),WD,r=.004)
    [X(m,'pine',.026,H,.026,(s*(W/2+.002),H/2,.013),WD,r=.004) for s in(-1,1)];import colorsys
    for j in range(7):
        for i in range(12):
            x=-W/2+.075+(W-.15)*i/11;y=.075+.112*j;c=colorsys.hsv_to_rgb((i/12+.98)%1,(.35,.55,.72,.80,.78,.70,.60)[j],(.96,.92,.86,.74,.60,.44,.28)[j]);c=tuple(q**1.7 for q in c);u=M();tu(u,'pine',.024,.005,(0,-.003,0),WD,10);L(u,'wool',[(.020,.002),(.026,.008),(.024,.030),(.016,.044),(.009,.046)],C=c,n=12);tu(u,'pine',.010,.007,(0,.043,0),(1.05,.92,.74),9);m.merge(u,(x,y,.020),rx=pi/2-.45)
    for i,x in enumerate((-.44,-.40,-.355)):rod(m,'steel',(x,H-.10,.05),(x,H-.10,.05),.001) if 0 else None
    return m
def giants():   # a whisk, a wooden spoon and a rolling pin as tall as a child, for the wall
    m=M();x=-.36;z=.075;rod(m,'steel',(x,.02,z),(x,.56,z),.020,W1,14);S(m,'steel',.022,(x,.02,z),W1,12)
    for i in range(7):
        a=pi*i/7;t=np.linspace(0,2*pi,25);T(m,'steel',[(x+cos(a)*.115*sin(q)*(1 if 0<=q<=pi else 1)*(1.0-.25*cos(q)),.86-.32*cos(q)*1.0-.0,z+sin(a)*.055*sin(q)) for q in t],.0042,W1,6)
    cy(m,'steel',.026,.05,(x,.53,z),W1,n=18)
    x=0.;o=M();L(o,'pine',[(0,0),(.020,.004),(.022,.05),(.017,.40),(.018,.80),(.024,.88),(0,.90)],(0,0,0),WD,n=16);m.merge(o,(x,.02,.03));o=M();L(o,'pine',[(0,-.018),(.085,-.014),(.105,.0),(.100,.010),(.070,-.002),(0,-.008)],(0,0,0),WD,n=30);u=M();u.merge(o,(0,0,0),rx=pi/2);m.merge(u,(x,1.02,.035))
    x=.34;L(m,'pine',[(0,.02),(.016,.022),(.024,.05),(.018,.13),(.020,.16),(.024,.165)],(x,0,.075),(.80,.42,.26),n=18);L(m,'pine',[(0,.17),(.055,.172),(.062,.19),(.062,.96),(.055,.978),(0,.98)],(x,0,.075),WD,n=28);L(m,'pine',[(.024,.985),(.020,.99),(.018,1.02),(.024,1.10),(.016,1.128),(0,1.13)],(x,0,.075),(.80,.42,.26),n=18)
    for x,y in((-.36,.40),(0,.60),(.34,.10),(.34,1.05)):X(m,'black',.012,.05,.03,(x,y,.012),IR,r=.002);T(m,'black',[(x-.03,y,.028),(x-.032,y,.07),(x-.030,y,.10)],.004,IR,5);T(m,'black',[(x+.03,y,.028),(x+.032,y,.07),(x+.030,y,.10)],.004,IR,5);X(m,'black',.066,.010,.006,(x,y,.026),IR,r=.001)
    return m
def pencils():   # a coat stand of three giant pencils stuck in a round pot, with pegs near the points
    m=M();L(m,'gloss',[(0,0),(.20,0),(.21,.01),(.185,.24),(.19,.25),(.175,.255),(.17,.24),(0,.235)],C=(.93,.90,.84),n=36)
    for i,(C,a) in enumerate(((YE,.3),(RD,.3+2*pi/3),(BL,.3+4*pi/3))):
        u=M();h=1.52;r=.034;L(u,'gloss',[(0,0),(r,0),(r,h),(r*.99,h)],C=C,n=6);L(u,'pine',[(r*.98,h),(.011,h+.095),(.010,h+.095)],C=(1.05,.85,.62),n=18);L(u,'gloss',[(.011,h+.095),(.002,h+.130),(0,h+.131)],C=C if i else IR,n=12)
        for q in(1.18,1.36):T(u,'gloss',[(0,q,0),(.05,q+.02,0),(.095,q+.050,0)],.010,C,8);S(u,'gloss',.014,(.098,q+.052,0),W1,9)
        o=M();o.merge(u,(0,0,0),rz=-.075);m.merge(o,(.050*cos(a),.03,-.050*sin(a)),ry=a)
    return m
def bookdoor(o,g_,w,mx,H):   # one leaf: shelves full of books on both faces, on hinges at one side; the leaf stands with its foot at 0 and its middle at x=0
    C=(.40,.26,.16);D=.17;q_=o;o=M();X(o,'oak',w,H,.016,(0,H/2,0),C,r=.002);RS=np.random.RandomState(11);CL=((.52,.13,.12),(.14,.27,.24),(.16,.22,.40),(.62,.44,.18),(.36,.20,.14),(.70,.62,.48),(.30,.32,.34),(.44,.18,.30))
    for s in(-1,1):X(o,'oak',.026,H,D,(s*(w/2-.013),H/2,0),C,r=.004)
    for y in(.045,.415,.775,1.135,1.495,1.835,H-.014):X(o,'oak',w-.05,.022 if y>.05 else .09,D-.004,(0,y,0),C,r=.003)
    for y0,g in((.092,.30),(.428,.32),(.788,.32),(1.148,.32),(1.508,.30),(1.848,H-1.89)):
        for s in(-1,1):
            x=-w/2+.032;e=w/2-.032
            while x<e-.014:
                b=RS.uniform(.018,.046);b=min(b,e-x);h=min(g-.03,RS.uniform(.62,.92)*g);d=RS.uniform(.055,.068);c=CL[RS.randint(8)];pbx(o,'leather',b-.0012,h,d,(x+b/2,y0+h/2,s*(.010+d/2)),c)
                if RS.rand()<.5:pbx(o,'brass',b-.0010,.004,.0012,(x+b/2,y0+h*.78,s*(.0108+d)),(.9,.72,.4))
                x+=b
    q_.merge(o,(0,0,0))
def dbook(o,s,g,c,H):   # a red book sticks out a little: that is the handle
    u=M();bookdoor(u,s,g-.004,c,H-.010);[pbx(u,'leather',.032,.215,.032,(s*(g/2-.075),1.148+.107,e*.086),(.66,.10,.09)) for e in(1,-1)];o.merge(u,(c,.005,0))
_n='Modern';RB=['#ffffff','#c86a4a','#6f93a8','#8fa37a','#3a3d42']
_w='toy train railway railroad shelf high wall kids whimsical '
add12(_n,'Kids',[('tw_rl1','Wall shelf with toy train track','rails 1 m '+_w,lambda:rail1(1.),RB),('tw_rl2','Long wall shelf with toy train track','rails 2 m '+_w,lambda:rail1(2.),RB),('tw_rls','Short wall shelf with toy train track','rails 30 cm '+_w,lambda:rail1(.3),RB),('tw_rlc','Corner shelf with a curve of track','rails bend '+_w,railc,RB),('tw_tun','Tunnel mouth for a wall railway','stone arch '+_w,tunnel),('tw_pus','Six hand puppets on a rail','fox rabbit frog bear whale moon playroom pegs theater ',puprk)],'w')
add12(_n,'Kids',[('tw_trn','Steam engine with four loaded wagons','apples logs flowers caboose '+_w,train),('tw_sta','Little station with a clock','platform bench signal '+_w,station),('tw_pup','Puppet theater','curtain stage show fox owl dragon playroom whimsical ',theat,['#ffffff','#f0c7b8','#cfe3cf','#e8dcb4'])])
add12(_n,'Storage',[('tw_lot','Library of things','cupboard pigeonholes borrow share tools games skates camera drum lending neighbors ',lotcab,['#ffffff','#e9c79a','#a8c4d6','#e6b0a0','#8e9a90']),('tw_pen','Coat stand of giant pencils','coat rack hall entry whimsical studio ',pencils)])
add12(_n,'Lamps',[('tw_moo','Big paper moon','ceiling pendant lantern night globe whimsical bedroom ',moon_,['#ffffff','#ffd9a0','#b9cfff']),('tw_pla','Planets on hoops','mobile solar system sun ceiling space bedroom kids ',planets)],'c')
add12(_n,'Little things',[('tw_thr','Spools of thread in every color','sewing rainbow pegboard rack studio wall ',threads),('tw_gia','Giant whisk, spoon and rolling pin','kitchen bakery wall decoration whimsical ',giants)],'w')
LAMP.update(tw_moo=(2,2.2),tw_pla=(2,1.0),tw_sta=(1,.25),tw_pup=(1,.5))
KIT2+=KIT12[K108:]
for _o in(0,1):KIT2.append(('drbok'+('_o' if _o else ''),'' if _o else 'Bookcase that is a door','' if _o else 'secret hidden door library books bookshelf whimsical reading nook','d','Doors',OO(lvdoor,0,bool(_o),dbook),['#ffffff','#c9b6a0','#8fa39a','#6a6f7a']))
