"""For the Cape Cod house: a seat that fits a dormer, a paneled hearth, a ship on the stocks, a bar made from a dory, a long shuffleboard, half hulls, a bed under a star quilt, an onion lamp. Our own designs."""
from math import pi,sin,cos
K117=len(KIT12);_k='cape cod cottage new england coastal '
WH=(1.,.985,.95);PN=(.86,.62,.38);PND=(.62,.41,.24);NVY=(.10,.17,.26);RD7=(.50,.12,.09);BRS=(.78,.56,.28);IRO=(.07,.07,.075);TK=(.46,.27,.15)
def surf(m,mat,G,C,flip=False):   # a smooth sheet through a grid of points [i][j]
    G=np.asarray(G,float);a,b=G.shape[:2];P=G.reshape(-1,3);k=(np.arange(a-1)[:,None]*b+np.arange(b-1)).ravel();F=np.concatenate([np.stack([k,k+1,k+b],1),np.stack([k+1,k+b+1,k+b],1)]);F=F[:,::-1] if flip else F
    v=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P);[np.add.at(N,F[:,j],v) for j in range(3)]
    for i,j in((0,-1),):   # closed rings: the seam is smooth
        if np.allclose(G[:,0],G[:,-1]):Q=N.reshape(a,b,3);s=Q[:,0]+Q[:,-1];Q[:,0]=s;Q[:,-1]=s
        if np.allclose(G[0],G[-1]):Q=N.reshape(a,b,3);s=Q[0]+Q[-1];Q[0]=s;Q[-1]=s
    for i in(0,a-1):   # rings drawn together in one point
        if np.ptp(G[i],axis=0).max()<1e-9:N.reshape(a,b,3)[i]=N.reshape(a,b,3)[i].sum(0)
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12;u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G,axis=0),axis=2).max(1))];w=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G,axis=1),axis=2).max(0))]
    m.add(mat,P,F,np.stack([np.repeat(u,b),np.tile(w,a)],1),C,N);return m
def out(m,mat,G,C):   # the same, with its good side turned away from the middle
    G=np.asarray(G,float);a,b=G.shape[:2];v=np.cross(G[1:,:-1]-G[:-1,:-1],G[:-1,1:]-G[:-1,:-1]);c=G.reshape(-1,3).mean(0);return surf(m,mat,G,C,((v*(G[:-1,:-1]-c)).sum()>0))
def bx(m,mat,w,h,d,x,y,z,C=(1,1,1),r=.004,**k):return BW(m,mat,w,h,d,(x,y,z),C,r=min(r,w*.4,h*.4,d*.4),**k)
def panel(m,mat,w,h,x,y,z,C,f=.055,t=.018):   # a raised panel in its frame, its face toward the front
    for s in(-1,1):bx(m,mat,f,h,t,x+s*(w/2-f/2),y,z,C,.003);bx(m,mat,w-2*f,f,t,x,y+s*(h/2-f/2),z,C,.003)
    bx(m,mat,w-2*f,h-2*f,t*.35,x,y,z-t*.30,C,.001);bx(m,mat,w-2*f-.05,h-2*f-.05,t*.8,x,y,z-t*.05,C,.006)
# ---------- seats and beds
def cdwin(w=1.21,d=.60):   # a seat built into a dormer: two drawers, a ticking cushion, pillows in both corners
    m=M();h=.44;bx(m,'white',w,h-.06,d-.04,0,(h-.06)/2+.05,-.01,WH,.004);bx(m,'white',w,.05,d-.09,0,.025,-.03,(.9,.89,.86),.002);bx(m,'white',w+.0,.030,d,0,h+.004,0,WH,.008)
    for s in(-1,1):
        panel(m,'white',w/2-.05,h-.15,s*w/4,.245,d/2-.018,WH);[S(m,'brass',.013,(s*w/4+e*.13,.245,d/2+.006),BRS,n=12) for e in(-1,1)]
    cush(m,w-.02,.10,d-.03,(0,h+.068,.0),C=(.90,.88,.82),puff=.018)
    for i in range(19):None
    for s,c1,c2 in((-1,(.24,.36,.50),(.86,.82,.72)),(1,(.86,.82,.72),(.62,.20,.16))):
        for q,(c_,x,z,r) in enumerate(((c1,w/2-.115,-.02,1.15),(c2,w/2-.225,.05,.98))):
            o=M();cush(o,.42-.05*q,.12,.40-.05*q,(0,0,0),C=c_,puff=.045);t=M();t.merge(o,(0,0,0),rz=s*r);m.merge(t,(s*x,h+.29-.02*q,z))
    return m
def cdbed(w=1.55,l=2.02):   # four turned posts with balls, a peaked headboard, a quilt of blue and red stars
    m=M();mt='pine';C=PND;z0,z1=-l/2-.05,l/2+.05;X=w/2+.035
    for z,h in((z0,1.12),(z1,.86)):
        for s in(-1,1):L(m,mt,[(0,0),(.026,0),(.032,.05),(.022,.10),(.036,.16),(.040,.20),(.040,.46),(.034,.49),(.046,.52),(.024,.56),(.032,.62),(.036,h-.24),(.024,h-.19),(.040,h-.165),(.022,h-.135),(.020,h-.125)],(s*X,0,z),C,22,2);S(m,mt,.054,(s*X,h-.075,z),C,n=20)
        bx(m,mt,2*X-.07,.15,.032,0,.34,z,C)
    n=17;xs=np.linspace(-X+.03,X-.03,n);P=[(x,.60) for x in xs]+[(x,.86+.13*(1-abs(x)/X)**.7+.02*cos(x/X*3*pi)) for x in xs[::-1]]
    for a,b in zip(range(n-1),range(n-1)):
        p,q,r,s=P[a],P[a+1],P[2*n-2-a],P[2*n-1-a];o=[(p[0],p[1]),(q[0],q[1]),(r[0],r[1]),(s[0],s[1])];upr(m,mt,np.array(o),z0,.028,C,.0004)
    T(m,mt,[(x,.866+.13*(1-abs(x)/X)**.7+.02*cos(x/X*3*pi),z0+.014) for x in xs],.020,8,C);T(m,mt,[(-X+.03,.60,z1),(X-.03,.60,z1)],.020,10,C)
    for s in(-1,1):bx(m,mt,.032,.15,l,s*X,.34,0,C)
    bx(m,'cotton',w-.02,.24,l-.02,0,.46,0,(.95,.94,.90),.05);nx,nz=9 if w>1.3 else 6,9;L_=l*.70;q=(w+.42)/nx;z2=l/2+.012
    def hang(u,t):   # u across the bed and down its sides, t along it
        a=w/2+.018;y=.592;d=abs(u)-a;r=.045
        if d<=-r:p=(u,y+.012*sin(u*7+1)*sin(t*6))
        elif d<=0:k=(d+r)/r*pi/2;p=(np.sign(u)*(a-r+r*sin(k)),y-r+r*cos(k))
        else:p=(np.sign(u)*(a+.012*sin(t*17)*min(1,d*8)),y-r-d)
        return (p[0],p[1],t)
    A,B7,R7,CR=(.16,.27,.43),(.36,.50,.64),(.60,.16,.13),(.93,.90,.81)
    for i in range(nx):
        for j in range(nz):   # each square: a star of eight points, in little triangles laid on the cloth
            u0=-(w+.42)/2+i*q;t0=l/2+.01-L_+j*L_/nz;sq=L_/nz;c_=(A,R7,B7)[(i+j)%3];k=6;G=[[hang(u0+q*a/k,t0+sq*b/k) for b in range(k+1)] for a in range(k+1)];surf(m,'cotton',G,CR,False)
            cx,cz=u0+q/2,t0+sq/2;R=min(q,sq)*.44;o=M()
            for e in range(8):
                a=e*pi/4;v=[(cx,cz),(cx+R*.52*cos(a-pi/8),cz+R*.52*sin(a-pi/8)),(cx+R*cos(a),cz+R*sin(a)),(cx+R*.52*cos(a+pi/8),cz+R*.52*sin(a+pi/8))];V=np.array([hang(*p) for p in v]);N=np.cross(V[2]-V[0],V[1]-V[3]);N=N/np.linalg.norm(N);ot=np.array((V[0][0]*1.,V[0][1]-.45,0));N=N if N@ot>0 else -N;V=V+N*.0035;F=np.array([(0,1,2),(0,2,3)]);F=F if np.cross(V[1]-V[0],V[2]-V[0])@N>0 else F[:,::-1];m.add('cotton',V,F,V[:,[0,2]],c_ if e%2 else tuple(np.array(c_)*1.35),np.tile(N,(4,1)))
    for s in((-1,1) if w>1.3 else (0,)):
        o=M();cush(o,.68,.16,.42,(0,0,0),mat='cotton',C=(.98,.97,.94),puff=.05);t=M();t.merge(o,(0,0,0),rx=.42);m.merge(t,(s*w/4,.72,-l/2+.27))
    o=M();cush(o,.44,.13,.32,(0,0,0),mat='cotton',C=(.60,.16,.13),puff=.045);t=M();t.merge(o,(0,0,0),rx=.62);m.merge(t,(0,.755,-l/2+.52));return m
# ---------- hearth and lamp
def cdfir():   # a wall of painted panels round a brick hearth, up to the ceiling
    m=M();w,H,d=1.96,2.39,.36;ZB=-d/2;W,h=.98,.80;mt='white';C=WH;zf=d/2-.05;D1=(.36,.31,.29)
    for s in(-1,1):bx(m,mt,(w-W)/2-.10,H-.02,d-.05,s*(w/2-(w-W)/4+.05),H/2-.01,-.025,C,.003)
    bx(m,mt,W+.22,H-h-.13,d-.05,0,(H+h+.13)/2-.01,-.025,C,.003)
    for s in(-1,1):bx(m,'brick',.12,h+.13,d-.06,s*(W/2+.055),(h+.13)/2,-.02,(.74,.62,.56),.002)
    bx(m,'brick',W+.23,.13,d-.06,0,h+.065,-.02,(.74,.62,.56),.002);bx(m,'brick',W,h,.03,0,h/2,ZB+.015,D1,.001);[bx(m,'brick',.012,h,d-.10,s*(W/2-.004),h/2,-.04,(.42,.36,.33),.001) for s in(-1,1)];bx(m,'brick',W,.012,d-.08,0,h-.004,-.03,D1,.001)
    for s in(-1,1):bx(m,mt,.10,h+.24,.045,s*(W/2+.165),(h+.24)/2,zf+.012,C,.006)   # a plain bold frame, a thin shelf
    bx(m,mt,W+.43,.12,.045,0,h+.19,zf+.012,C,.006);bx(m,mt,W+.66,.035,.15,0,h+.275,zf+.055,C,.008);bx(m,mt,W+.56,.030,.09,0,h+.243,zf+.03,C,.008)
    panel(m,mt,W+.42,.86,0,h+.75,zf+.010,C,.075,.022)
    for s in(-1,1):
        x=s*(w/2-.125);
        for y,hh in((.40,.66),(1.30,1.00),(2.03,.32)):panel(m,mt,.225,hh,x,y,zf+.010,C,.045,.020)
    panel(m,mt,W+.42,.32,0,2.03,zf+.010,C,.06,.020)
    for e,k,y in((.0,.045,H-.115),(.05,.035,H-.075),(.11,.055,H-.0275)):bx(m,mt,w-.01+e*.25,k,d+.02+e,0,y,e/2+.005,C,.010)
    bx(m,'slate',w-.10,.022,.44,0,.011,d/2+.17,(.8,.82,.86),.004);bx(m,'black',W-.05,.012,d-.10,0,.026,-.03,(.10,.09,.09),.002)
    for s in(-1,1):bx(m,'black',.018,.018,.26,s*.20,.085,-.02,IRO,.003);T(m,'black',[(s*.20-.05,.028,.11),(s*.20,.08,.11),(s*.20+.05,.028,.11)],.008,6,IRO,k=4);L(m,'black',[(0,.07),(.012,.07),(.010,.20),(.022,.225),(.026,.25),(.014,.275),(0,.28)],(s*.20,0,.115),IRO,14)
    for x,y,z,r in((0,.125,-.07,0),(.02,.125,.01,.04),(-.02,.20,-.03,-.06)):m.merge(cyl(M(),'matte',.044,.54,(0,-.27,0),C=(.16,.10,.06)),(x,y,z),rz=pi/2+r)
    for x,y,s,c in((-.13,.20,1.0,(1,.52,.16)),(.0,.22,1.35,(1,.60,.20)),(.12,.20,.95,(1,.50,.15)),(-.05,.19,.7,(1,.78,.36)),(.06,.20,.75,(1,.76,.34))):o=M();L(o,'glow',[(0,0),(.036*s,.02*s),(.050*s,.08*s),(.032*s,.17*s),(.011*s,.25*s),(0,.29*s)],(0,0,0),c,12,3);m.merge(o,(x*1.25,y,-.03),rz=.25*(x>0)-.12)
    # on the shelf: a pair of candlesticks and a ship's half model; tongs beside the fire
    for s in(-1,1):L(m,'brass',[(0,0),(.042,0),(.040,.010),(.014,.022),(.012,.05),(.020,.065),(.011,.085),(.011,.13),(.019,.145),(.017,.16),(0,.16)],(s*.62,h+.292,zf+.06),BRS,18);cy(m,'paper',.0095,.15,(s*.62,h+.45,zf+.06),(.96,.93,.84),n=12)
    return m
def cdoni():   # an onion-shaped lamp of blown glass in a copper cage, hung from a hook
    m=M();C=(.50,.28,.17);y=-.62;L(m,'brass',[(0,-.022),(.05,-.022),(.052,-.006),(.045,0),(0,0)],(0,0,0),C,20);T(m,'brass',[(0,-.02,0),(0,y+.31,0)],.0045,6,C);ring(m,'brass',.024,.004,(0,y+.300,0),C,20,rx=pi/2)
    L(m,'brass',[(0,.285),(.012,.28),(.02,.262),(.030,.255),(.034,.232),(.060,.222),(.062,.214),(.05,.208),(0,.208)],(0,y,0),C,24);L(m,'brass',[(0,-.035),(.060,-.035),(.064,-.02),(.052,.0),(.045,.010),(0,.010)],(0,y,0),C,24)
    L(m,'clear',[(.045,.005),(.075,.03),(.098,.075),(.100,.11),(.082,.155),(.055,.190),(.045,.212)],(0,y,0),(.95,.97,.97),28,3)
    for i in range(4):a=i*pi/2+.4;T(m,'brass',[(.058*cos(a),y-.012,.058*sin(a)),(.104*cos(a),y+.045,.104*sin(a)),(.114*cos(a),y+.10,.114*sin(a)),(.094*cos(a),y+.165,.094*sin(a)),(.056*cos(a),y+.215,.056*sin(a))],.0032,6,C,k=5)
    [ring(m,'brass',R,.003,(0,y+h,0),C,32) for R,h in((.112,.075),(.111,.125))];L(m,'brass',[(0,.0),(.022,.0),(.024,.035),(.012,.05),(0,.05)],(0,y,0),C,14);S(m,'glow',.022,(0,y+.085,0),(1.,.80,.50),sy=1.8,n=12);return m
# ---------- the shipyard
def hull7(L_,B_,D_,n=26,k=12,full=.62):   # one side of a hull: stations from bow (+x) to stern, each from keel to rail
    G=[]
    for i in range(n+1):
        t=i/n;x=L_*(.5-t);e=(1-abs(2*(1-t)-1)**2.6 if t<.5 else 1-.52*abs(2*t-1)**3.2);b=B_*max(.0,e)**(.75 if t<.5 else 1.);b=max(b,.004);sh=D_*(.80+.34*(2*t-1)**2*(1.25 if t<.5 else .8));kl=D_*(.16*max(0,(t-.82)/.18)**2+.62*max(0,(.10-t)/.10)**1.6);fu=full if t<.6 else full-.30*(t-.6)/.4;R=[]
        for j in range(k+1):v=j/k;a=v*pi/2;w=b*(np.sin(a)**(1.25-fu*.9 if .15<t<.85 else 1.05))*(1-.06*max(0,v-.8)/.2);R.append((x+(.05*L_*(v) if t<.06 else 0),kl+(sh-kl)*(1-cos(a))**(.62),w))
        G.append(R)
    return np.array(G)
def ribs7(m,G,mat,C,r,J=None,skip=1):
    for i in range(1,len(G)-1,skip):T(m,mat,[tuple(p) for p in G[i]],r,5,C);T(m,mat,[(p[0],p[1],-p[2]) for p in G[i]],r,5,C)
def cdstk():   # a ship half built: ribs standing, planks creeping up from the keel, staging and a ladder beside it
    m=M();TW,TD,TH=1.72,.66,.72
    for sx in(-1,1):   # two sawhorses under a plank top
        x=sx*.58
        for sz in(-1,1):m.merge(BW(M(),'pine',.07,TH-.02,.032,(0,0,0),PN,r=.004),(x,(TH-.06)/2,sz*.205),rx=-sz*.18)
        bx(m,'pine',.10,.09,TD-.08,x,TH-.075,0,PND);bx(m,'pine',.022,.10,.44,x+.045,.30,0,PN)
    for i in range(4):bx(m,'pine',TW,.028,TD/4-.004,0,TH-.014,-TD/2+TD/8+i*TD/4,tuple(np.array(PN)*(.92+.06*(i%3))),.003)
    L_,B_,D_=1.34,.165,.33;y0=TH+.075;G=hull7(L_,B_,D_);o=M();ribs7(o,G,'pine',(.90,.70,.46),.0052);nj=7   # planked as high as the seventh strake
    for j in range(nj):
        e=26 if j<5 else 26-5*(j-4);a=0 if j<6 else 6
        P=G[a:e+1,j:j+2].copy()
        for s in(1,-1):
            Q=P.copy();N=np.array([0,.0,1.]);Q[...,2]=(Q[...,2]+.006)*s;q=np.array(Q);q[:,0,1]+=.0012;q[:,1,1]-=.0012;surf(o,'pine',q,tuple(np.array((.80,.55,.32))*(.88+.10*((j*5)%3)/2+.05*(j%2))),s<0);surf(o,'pine',q*[1,1,.93],(.60,.42,.26),s>0)
    for s in(1,-1):T(o,'pine',[(p[0],p[1],p[2]*s) for p in G[:,-1]],.0065,6,(.72,.48,.28))   # the rail, the keel, stem and sternpost
    bx(o,'oak',L_*.92,.030,.020,-.02,-.012,0,TK);T(o,'oak',[(L_*.42,-.004,0),(L_*.49,.08,0),(L_*.535,.22,0),(L_*.565,D_*1.32,0)],.013,8,TK,k=4);bx(o,'oak',.024,.34,.022,-L_*.493,.165,0,TK);bx(o,'pine',.010,.17,B_*1.52,-L_*.5+.002,.250,0,(.80,.55,.32),.003);[bx(o,'oak',.020,.012,2*G[i,9,2],G[i,9,0],G[i,9,1],0,(.70,.48,.30),.002) for i in range(3,25,3)]
    m.merge(o,(0,y0,0))
    for x in np.linspace(-.52,.52,6):bx(m,'oak',.040,.050,.10,x,TH+.025,0,(.40,.25,.15),.003)
    for x in(-.42,-.02,.36):   # shores that hold her upright
        for s in(-1,1):T(m,'pine',[(x,TH+.002,s*.30),(x,TH+.215,s*.158)],.0062,6,PN)
    zs=.262   # staging along one side: posts, planks, a ladder
    for x in np.linspace(-.66,.66,5):
        for z in(zs-.035,zs+.035):T(m,'pine',[(x,TH,z),(x,TH+.40,z)],.0050,6,PN)
        [T(m,'pine',[(x,TH+h,zs-.05),(x,TH+h,zs+.05)],.0042,5,PND) for h in(.155,.29)]
    [bx(m,'pine',1.42,.007,.030,0,TH+h+.007,zs+q*.017,tuple(np.array(PN)*(1.0-.08*(q>0))),.001) for h in(.155,.29) for q in(-1,1)];T(m,'pine',[(-.66,TH+.12,zs+.04),(-.33,TH+.31,zs+.04)],.0035,5,PND);T(m,'pine',[(.66,TH+.12,zs+.04),(.33,TH+.31,zs+.04)],.0035,5,PND)
    for q in(-1,1):T(m,'pine',[(.10+q*.022,TH,zs+.075),(.10+q*.020,TH+.33,zs+.045)],.0034,5,PN)
    [T(m,'pine',[(.078,TH+.33*i/9,zs+.075-.030*i/9),(.122,TH+.33*i/9,zs+.075-.030*i/9)],.0026,5,PND) for i in range(1,9)]
    # what lies about: a stack of planks, shavings, a plane, a glue pot, the plan
    for i in range(7):bx(m,'pine',.46,.006,.034,-.42+.01*(i%3),TH+.004+.0065*(i//2),-.255+.037*(i%2),tuple(np.array(PN)*(.9+.04*(i%4))),.001)
    m.merge(BW(M(),'paper',.36,.0015,.21,(0,0,0),(.55,.68,.80),r=.0004),(.34,TH+.002,-.215),ry=.10);[m.merge(BW(M(),'paper',.24,.0006,.0016,(0,0,0),(.95,.97,1.),r=.0002),(.34+.002*i,TH+.0036,-.255+.02*i),ry=.10) for i in range(5)]
    bx(m,'oak',.030,.022,.12,.62,TH+.012,-.20,TK,.006);S(m,'oak',.013,(.62,TH+.034,-.165),TK,n=10);bx(m,'steel',.022,.022,.004,.62,TH+.034,-.205,(.8,.8,.8),.001);L(m,'ceramic',[(0,0),(.026,0),(.030,.05),(.027,.056),(.023,.050),(0,.045)],(-.02,TH,-.235),(.62,.58,.50),18);T(m,'pine',[(-.02,TH+.045,-.235),(-.0,TH+.13,-.25)],.004,6,PN)
    r_=np.random.RandomState(3)
    for i in range(14):x,z=r_.uniform(-.1,.75),r_.uniform(-.30,-.16);T(m,'pine',[(x+.011*cos(t)*(.6+.1*t),TH+.010+.008*sin(t),z+.0035*t) for t in np.linspace(0,5,9)],.0022,4,(1.0,.80,.54))
    for i in range(4):bx(m,'pine',.95+.1*(i%2),.020,.10,0,.112+.022*(i//2),-.055+.11*(i%2),tuple(np.array(PN)*(.88+.05*i)),.002)   # timber waiting below
    for s in(-1,1):bx(m,'pine',.03,.10,.42,s*.40,.05,0,PND,.003)
    return m
def cdhul():   # three half hulls on their boards, one above the other
    m=M()
    for i,(L_,c1,c2,y) in enumerate(((.98,(.12,.20,.30),(.62,.20,.14),.27),(.86,(.90,.88,.82),(.20,.34,.30),0),(.74,(.55,.13,.10),(.86,.82,.72),-.25))):
        bx(m,'oak',L_+.16,.20,.018,0,y,.009,(.46,.29,.17),.006);G=hull7(L_,.062,.125,22,8);G=G+[0,y-.050,.018];k=5
        surf(m,'gloss',G[:,:k+1],c2,False);surf(m,'gloss',G[:,k:],c1,False);T(m,'gloss',[tuple(p+[0,.0,.0012]) for p in G[:,k]],.0016,5,(.92,.88,.76));t=[tuple(p) for p in G[:,-1]];V=np.array([(p[0],p[1],.018) for p in t]);surf(m,'oak',np.stack([np.array(t),V],1),(.76,.54,.34),False);surf(m,'oak',np.stack([np.array(t),V],1),(.76,.54,.34),True);bx(m,'brass',.12,.016,.003,0,y-.084,.0195,BRS,.001)
        for f in(.20,-.12):T(m,'oak',[(L_*f,y+.045,.022),(L_*f,y+.085,.022)],.0035,6,(.66,.45,.27))
    return m
def cdbar():   # a dory that never went to sea: her side is the front of the bar
    m=M();n=40;H=1.0;t=np.linspace(-1,1,n+1);A=lambda y:.86+.20*y/H;Bz=lambda y:.33+.15*y/H;zo=-.20;crv=lambda y,o=0:[(A(y)*x+.0,y,zo+(Bz(y)+o)*(1-abs(x)**2.2)) for x in t];K_=6;ys=np.linspace(.09,H,K_+1)
    for j in range(K_):   # six strakes, each lapping the one below
        o0,o1=.020,.002;c_=((.92,.90,.84),(.92,.90,.84),(.92,.90,.84),(.92,.90,.84),(.92,.90,.84),(.16,.30,.40))[j];G=np.stack([crv(ys[j]-.012,o0),crv(ys[j+1],o1)],1);surf(m,'gloss',G,c_,True);b=np.stack([crv(ys[j]-.012,o1-.004),crv(ys[j]-.012,o0)],1);surf(m,'gloss',b,tuple(np.array(c_)*.7),True)
        for i in range(2,n-1,4):p=np.array(crv(ys[j]+.018,o0))[i];S(m,'brass',.0055,tuple(p),(.55,.34,.20),n=7)
    surf(m,'pine',np.stack([crv(.08,-.012),crv(H,-.012)],1),(.70,.50,.32),False)
    top=[(A(H)*1.05*x,zo+(Bz(H)+.075)*(1-abs(x)**2.4)) for x in t];P=np.array(top+[(A(H)*1.0,zo-.10),(-A(H)*1.0,zo-.10)])   # the counter follows her rail
    c0=P.mean(0);O=[[(c0[0]+(p[0]-c0[0])*k,y,c0[1]+(p[1]-c0[1])*k) for k,y in((.985,H),(1.,H+.004),(1.,H+.038),(.985,H+.045))] for p in np.vstack([P,P[:1]])];out(m,'walnut',O,(.62,.42,.28));P=c0+(P-c0)*.985;from shapely.geometry import Polygon;from shapely.ops import triangulate
    tri=[g for g in triangulate(Polygon(P)) if Polygon(P).buffer(1e-6).contains(g.representative_point())]
    for y,up in((H+.045,1),(H,-1)):
        V=[];F=[]
        for g in tri:q=np.array(g.exterior.coords)[:3];a=(q[1][0]-q[0][0])*(q[2][1]-q[0][1])-(q[2][0]-q[0][0])*(q[1][1]-q[0][1]);q=q if (a>0)==(up>0) else q[::-1];k=len(V);V+=[(x,y,z) for x,z in q];F.append((k,k+1,k+2))
        V=np.array(V);m.add('walnut',V,np.array(F),V[:,[0,2]],(.62,.42,.28),np.tile([0,up,0.],(len(V),1)))
    T(m,'cord',[(p[0]*.995,H+.022,p[1]+.004) for p in top],.016,8,(.86,.76,.56))
    w=1.22;[bx(m,'pine',w-.0*i,.022,.24,0,y,zo+.02,PN,.003) for i,y in enumerate((.12,.42,.70))];[bx(m,'pine',.022,H-.10,.24,s*w/2,H/2,zo+.02,PN,.003) for s in(-1,0,1)]
    for x,y,mt,c_,h in((-.55,.431,'clear',(.55,.75,.65),.20),(-.46,.431,'clear',(.80,.62,.40),.22),(-.36,.431,'ceramic',(.70,.60,.46),.18),(.22,.431,'clear',(.92,.96,.97),.11),(.32,.431,'clear',(.92,.96,.97),.11),(.42,.431,'clear',(.92,.96,.97),.11),(.52,.431,'clear',(.92,.96,.97),.11)):
        L(m,mt,[(0,0),(.034,0),(.036,.01),(.036,h*.60),(.014,h*.78),(.013,h),(0,h)] if h>.12 else [(0,.004),(.028,.004),(.035,h),(.032,h),(.026,.010),(0,.010)],(x,y,zo),c_,18)
    for s in(-1,1):bx(m,'pine',.05,.09,.44,s*.55,.045,zo+.10,PND,.006)   # she rests on two chocks
    T(m,'brass',[(-A(.17)*.62,.17,zo+Bz(.17)*(1-.62**2.2)+.09),(0,.17,zo+Bz(.17)+.09),(A(.17)*.62,.17,zo+Bz(.17)*(1-.62**2.2)+.09)],.016,10,BRS,k=8)
    for x in(-.62,0,.62):z=zo+Bz(.17)*(1-abs(x)**2.2);T(m,'brass',[(A(.17)*x,.17,z),(A(.17)*x,.17,z+.09)],.009,7,BRS)
    return m
def cdshf():   # shuffleboard on a long table: a polished maple lane, eight weights, gutters lined with cork
    m=M();W,D,H=2.76,.62,.80;MP=(1.05,.84,.58)
    bx(m,'oak',W-.14,.050,.43,0,H-.028,0,MP,.004);bx(m,'canvas',W-.05,.010,D-.05,0,H-.105,0,(.22,.30,.26),.002)
    for s in(-1,1):bx(m,'walnut',W,.17,.034,0,H-.045,s*(D/2-.017),(.70,.46,.30),.008);bx(m,'walnut',.034,.17,D-.06,s*(W/2-.017),H-.045,0,(.70,.46,.30),.008)
    y=H-.0022
    for s in(-1,1):
        for x in(.18,.36,.95):bx(m,'gloss',.007,.0012,.425,s*(W/2-.07-x),y,0,(.10,.08,.07),.0003)
        for i,x in enumerate((.09,.27)):   # three points, two points: little pips
            for k in range(3-i):S(m,'gloss',.009,(s*(W/2-.07-x),y,(k-(2-i)/2)*.045),(.55,.12,.10),sy=.12,n=10)
    for x,z,c in((-1.17,.08,0),(-1.02,-.11,1),(-.86,.02,0),(-1.10,-.05,1),(1.05,.12,0),(1.12,.05,1),(1.10,-.10,0),(.98,-.02,1)):L(m,'steel',[(0,0),(.026,0),(.030,.004),(.030,.016),(.026,.021),(0,.021)],(x,H-.003,z),(.86,.87,.88),22);L(m,'gloss',[(0,.021),(.017,.021),(.019,.028),(.012,.034),(0,.035)],(x,H-.003,z),((.62,.12,.10),(.12,.24,.42))[c],18)
    for s in(-1,1):   # turned legs with a stretcher
        for q in(-1,1):L(m,'walnut',[(0,0),(.030,0),(.034,.03),(.024,.07),(.036,.16),(.044,.30),(.030,.42),(.046,.46),(.046,.50),(.034,.53),(.050,.57),(.050,H-.115),(0,H-.115)],(s*(W/2-.32),0,q*.20),(.66,.43,.28),22,2)
        bx(m,'walnut',.05,.045,.40,s*(W/2-.32),.14,0,(.66,.43,.28))
    bx(m,'walnut',W-.64,.045,.05,0,.14,0,(.66,.43,.28));bx(m,'walnut',W-.40,.07,.44,0,H-.145,0,(.60,.40,.26),.004);return m
def mid7(f,d):
    def g():m=M();m.merge(f(),(0,0,d));return m
    return g
_PT=['#ffffff','#c9d3cc','#6f8a92','#2f4a5e','#8a3b2e','#d8c48e','#3b4a40'];_W=['#ffffff','#e0b98c','#a87452','#6b4a38','#2f2a27'];_Q=['#ffffff','#dfe8ee','#f3e2c8','#e6d3cf','#d5e0cf'];_n='Cape Cod'
add12(_n,'Seating',[('cd_win','Window seat for a dormer','bench drawers cushion pillows nook reading alcove '+_k,cdwin,_PT)])
add12(_n,'Beds',[('cd_bed','Low-post bed with a star quilt','queen double cannonball posts patchwork '+_k,cdbed,_Q),('cd_bd1','Single low-post bed with a star quilt','twin child cannonball posts patchwork '+_k,lambda:cdbed(.98),_Q)])
add12(_n,'Heating and cooling',[('cd_fir','Hearth in a wall of painted panels','fireplace brick wood fire mantel overmantel '+_k,mid7(cdfir,-.10),_PT)])
add12(_n,'Lamps',[('cd_oni','Hanging onion lamp','ceiling lantern glass copper hall ship '+_k,cdoni,['#ffffff','#f3e2bd'])],'c')
add12(_n,'Workshop',[('cd_stk','Ship model on the stocks','half built hull ribs planks model maker boat staging '+_k,cdstk,_W)])
add12(_n,'Wall art',[('cd_hul','Three half hulls on boards','ship boat model builder carved '+_k,cdhul,_W)],'w')
add12(_n,'Tables',[('cd_bar','Bar made from a dory','boat counter drinks party rumpus basement '+_k,mid7(cdbar,.02),_PT)])
add12(_n,'Play',[('cd_shf','Table shuffleboard','long game weights maple party rumpus basement '+_k,cdshf,_W)])
LAMP.update(cd_fir=(0,1.3),cd_oni=(2,1.5))
KIT2+=KIT12[K117:]
