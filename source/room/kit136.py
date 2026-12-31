"""Games, garden and learning things of many regions, so that every group in the neighborhood has its own: everyday pieces only, our own designs."""
from math import pi,sin,cos,hypot,atan2
import numpy as np
_v=open(__file__.replace('kit2.py','kit133.py')).read();exec(_v[_v.index('from math'):_v.index('K133=')]);exec(_v[_v.index('def rod('):_v.index('def ger(')])
K136=len(KIT12);_1=['#ffffff'];_wt=['#ffffff','#c98d5a','#8a5a36','#5a3622']
OK=(.60,.40,.22);DW=(.24,.12,.06);LW=(.74,.55,.33);BK=(.022,.02,.02);IV=(.86,.81,.69);RD=(.50,.035,.025);GN=(.05,.20,.09);TC=(.52,.21,.10);SL=(.07,.04,.025);LF=(.07,.20,.045);LL=(.16,.32,.07);BR=(.62,.42,.12);ST=(.45,.46,.48);CU=(.62,.27,.13)
def disc(m,mat,r,h,x,y,z,C,n=16):cy(m,mat,r,h,(x,y+h/2,z),C,n)
def bx(m,mat,w,h,d,x,y,z,C,r=.002):b_(m,mat,w,h,d,x,y+h/2,z,C,r)   # y = underside
def lin(m,x0,z0,x1,z1,y,C=BK,w=.004,mat='gloss'):   # a thin painted line lying flat
    L_=hypot(x1-x0,z1-z0);o=M();b_(o,mat,L_,.0010,w,0,0,0,C,0);m.merge(o,((x0+x1)/2,y+.0005,(z0+z1)/2),-atan2(z1-z0,x1-x0))
def frame(m,w,d,y,h,t,C,mat='oak'):
    for s in(-1,1):bx(m,mat,w,h,t,0,y,s*(d-t)/2,C);bx(m,mat,t,h,d-2*t,s*(w-t)/2,y,0,C)
def bowl(m,mat,r,h,x,y,z,C,t=.006,n=24):L(m,mat,[(0,0),(r*.55,0),(r*.86,h*.40),(r,h),(r-t,h),(r*.82-t,h*.42),(r*.50,t),(0,t)],(x,y,z),C,n)
def leaf(m,x,y,z,a,l,w,C,up=.5,mat='leafm'):   # one leaf from a point, seen from both sides
    d=np.array([cos(a)*cos(up),sin(up),sin(a)*cos(up)]);s=np.array([-sin(a),0,cos(a)]);p=np.array([x,y,z],float);q=[p,p+d*l*.45+s*w/2,p+d*l+np.array([0,-l*.18,0]),p+d*l*.45-s*w/2];n=np.cross(q[1]-q[0],q[3]-q[0]);n/=np.linalg.norm(n)+1e-9
    if n[1]<0:n=-n
    up_=n*.45+np.array([0,.8,0]);up_/=np.linalg.norm(up_)   # both sides take the light from above, as a thin leaf does
    for k,F in((1,[[0,1,2],[0,2,3]]),(-1,[[0,2,1],[0,3,2]])):
        t=np.cross(q[1]-q[0],q[2]-q[0])@n*k;F=F if t>0 else [f[::-1] for f in F];m.add(mat,np.array(q),np.array(F),np.array([[.5,0],[1,.5],[.5,1],[0,.5]]),np.tile(C,(4,1)),np.tile(up_,(4,1)))
def bush(m,x,y,z,r,h,n,C,l=.10,w=.05,sd=1,mat='leafm'):
    g=np.random.RandomState(sd)
    for i in range(n):a=g.uniform(0,2*pi);q=r*g.uniform(0,.8)**.6;t=g.rand();leaf(m,x+q*cos(a),y+h*t,z+q*sin(a),a+g.uniform(-.6,.6),l*g.uniform(.7,1.2),w*g.uniform(.8,1.2),tuple(np.array(C)*g.uniform(.75,1.25)),g.uniform(-.1,.9),mat)
def bed(m,w,d,h=.24,C=(.40,.25,.13),t=.035):   # a raised bed of planks, full of earth
    frame(m,w,d,0,h,t,C);bx(m,'soil',w-2*t,h-.04,d-2*t,0,0,0,SL,0);[bx(m,'oak',.05,h+.02,.05,s*(w/2-.03),0,q*(d/2-.03),tuple(np.array(C)*.8)) for s in(-1,1) for q in(-1,1)]
def table(m,w,h,d,C,mat='oak',t=.03,l=.045):
    bx(m,mat,w,t,d,0,h-t,0,C,.005)
    for s in(-1,1):
        bx(m,mat,w-.12,.07,.022,0,h-t-.07,s*(d/2-.05),C);bx(m,mat,.022,.07,d-.12,s*(w/2-.05),h-t-.07,0,C)
        for q in(-1,1):bx(m,mat,l,h-t,l,s*(w/2-.05),0,q*(d/2-.05),C,.004)
# ---- games on a table or the floor
def carrom():
    m=M();W=.87;y=.30
    for s in(-1,1):
        for q in(-1,1):bx(m,'oak',.045,y,.045,s*.34,0,q*.34,DW)
        bx(m,'oak',.68,.04,.025,0,.12,s*.34,DW)
    bx(m,'oak',W-.02,.014,W-.02,0,y,0,LW,0);frame(m,W,W,y,.045,.062,DW);T=y+.0145;p=.352
    for s in(-1,1):
        for q in(-1,1):disc(m,'gloss',.028,.0008,s*(p-.012),T,q*(p-.012),BK,20);[lin(m,s*(.29-.0*k),q*(.29),s*.17,q*.17,T,RD,.003) for k in(0,)]
        lin(m,-.235,s*.262,.235,s*.262,T);lin(m,-.235,s*.232,.235,s*.232,T);lin(m,s*.262,-.235,s*.262,.235,T);lin(m,s*.232,-.235,s*.232,.235,T)
        for k in(-1,1):disc(m,'gloss',.0155,.0009,k*.235,T,s*.247,RD,16);disc(m,'gloss',.0155,.0009,s*.247,T,k*.235,RD,16)
    for i in range(48):a=2*pi*i/48;b=2*pi*(i+1)/48;lin(m,.085*cos(a),.085*sin(a),.085*cos(b),.085*sin(b),T,BK,.003)
    for i in range(8):a=pi*i/4;R=.075 if i%2 else .048;lin(m,.0,.0,R*cos(a),R*sin(a),T,RD if i%2 else BK,.004)
    disc(m,'gloss',.0155,.008,0,T+.001,0,RD,18)
    for i in range(6):a=pi/3*i;disc(m,'gloss',.0155,.008,.032*cos(a),T+.0015,.032*sin(a),IV if i%2 else BK,18)
    for i in range(12):a=pi/6*i;R=.064 if i%2==0 else .0555;disc(m,'gloss',.0155,.008,R*cos(a),T+.0015,R*sin(a),BK if i%4<2 else IV,18)
    disc(m,'gloss',.0205,.010,.05,T+.001,.247,(.10,.22,.42),22);return m
def goban():
    m=M();W,D,H=.424,.455,.165;y=.10
    for s in(-1,1):
        for q in(-1,1):L(m,'oak',[(0,0),(.018,0),(.034,.02),(.045,.055),(.036,.085),(.030,y),(0,y)],(s*.15,0,q*.165),(.66,.44,.20),14)
    bx(m,'oak',W,H,D,0,y,0,(.80,.57,.27),.004);T=y+H+.0004;a,b=.022,.0237
    for i in range(19):lin(m,(i-9)*a,-9*b,(i-9)*a,9*b,T,BK,.0014);lin(m,-9*a,(i-9)*b,9*a,(i-9)*b,T,BK,.0014)
    for i in(-6,0,6):
        for j in(-6,0,6):disc(m,'gloss',.0022,.0014,i*a,T,j*b,BK,8)
    def stone(x,yy,z,k):S(m,'gloss',.0108,(x,yy,z),IV if k else BK,.42,12)
    for i,(x,z) in enumerate([(6,6),(-6,6),(6,-6),(-7,-6),(4,7),(6,3),(-4,7),(-6,3),(7,-4),(3,-6),(-6,-3),(-4,-7),(0,-6),(5,6),(-5,5),(7,5),(3,5),(-7,4),(1,0),(6,-1),(-2,4),(2,-4)]):stone(x*a,T+.0046,z*b,i%2)
    for s in(-1,1):
        x,z=s*.31,s*.08;L(m,'walnut',[(0,0),(.035,0),(.060,.022),(.066,.05),(.052,.085),(.046,.085),(.058,.05),(.052,.026),(0,.010)],(x,0,z),(.40,.20,.10),24);disc(m,'gloss',.050,.03,x,.028,z,IV if s>0 else BK,20)
        g=np.random.RandomState(3);[stone(x+.036*g.uniform(-1,1),.063+.004*g.rand(),z+.030*g.uniform(-1,1),s>0) for _ in range(14)]
        L(m,'walnut',[(0,0),(.052,0),(.050,.010),(.028,.020),(.010,.022),(.009,.030),(0,.031)],(x+s*.02,0,z-s*.15),(.40,.20,.10),24)
    return m
def abacus(up,dn,n,C,B):
    m=M();p=.028;W=n*p+.05;D=.235 if up==2 else .150;z0=-D/2+.016;by=.026;m_=.020;gap=(up+1)*.021+.008;zb=z0+gap
    for s in(-1,1):b_(m,'oak',W,.030,.016,0,by,s*(D/2-.008),C,.003);b_(m,'oak',.016,.030,D,s*(W/2-.008),by,0,C,.003);[disc(m,'brass',.006,.010,s*(W/2-.012),0,q*(D/2-.014),BR,10) for q in(-1,1)]
    b_(m,'oak',W-.02,.022,.010,0,by,zb,C,.002);g=np.random.RandomState(up*7+n)
    for i in range(n):
        x=(i-(n-1)/2)*p;cy(m,'steel' if up==1 else 'oak',.0022,D-.02,(x,by,0),(.3,.3,.3) if up==1 else LW,8,rx=pi/2);v=g.randint(0,10) if i>n//3 else 0
        f=1 if v>=5 else 0;k=v%5
        def bead(z):
            pr=[(0,-.0092),(.004,-.0092),(.0125,0 if up==1 else -.004),(.0125,0 if up==1 else .004),(.004,.0092),(0,.0092)];o=M();L(o,'gloss',pr,(0,0,0),B,16);m.merge(o,(x,by,z),0,1.,pi/2)
        for j in range(up):bead(zb-.016-(up-1-j)*.0195 if (j==up-1 and f) else z0+.019+j*.0195)
        for j in range(dn):bead(zb+.016+j*.0195 if j<k else D/2-.027-(dn-1-j)*.0195)
    return m
def tangram():
    m=M();u=.046;frame(m,.21,.21,0,.022,.010,DW);bx(m,'oak',.192,.006,.192,0,0,0,OK,0);T=.0065
    a=2*u;P=[([(-a,-a),(a,-a),(0,0)],RD),([(-a,-a),(0,0),(-a,a)],(.07,.20,.36)),([(a,-a),(a,0),(u,-u)],(.70,.42,.05)),([(0,0),(u,-u),(a,0),(u,u)],GN),([(a,0),(a,a),(0,a)],(.40,.10,.24)),([(0,0),(u,u),(-u,u)],(.75,.34,.08)),([(-u,u),(u,u),(0,a),(-a,a)],(.06,.32,.32))]
    for q,C in P:
        q=np.array(q,float);c=q.mean(0);q=c+(q-c)*.965;n=len(q);h=.009;A=sum(q[i][0]*q[(i+1)%n][1]-q[(i+1)%n][0]*q[i][1] for i in range(n));q=q if A<0 else q[::-1]
        V=np.array([(x,T+h,z) for x,z in q]);m.add('gloss',V,np.array([[0,i,i+1] for i in range(1,n-1)]),np.zeros((n,2)),np.tile(C,(n,1)),np.tile((0,1.,0),(n,1)))
        for i in range(n):
            e,f=q[i],q[(i+1)%n];d=f-e;N=np.array([-d[1],0,d[0]]);N/=np.linalg.norm(N);N=N if N@np.array([e[0]-c[0],0,e[1]-c[1]])>0 else -N;Q=np.array([(e[0],T,e[1]),(f[0],T,f[1]),(f[0],T+h,f[1]),(e[0],T+h,e[1])]);F=[[0,1,2],[0,2,3]];F=F if np.cross(Q[1]-Q[0],Q[2]-Q[0])@N>0 else [k[::-1] for k in F]
            m.add('gloss',Q,np.array(F),np.zeros((4,2)),np.tile(C,(4,1)),np.tile(N,(4,1)))
    return m
def kendama():
    m=M();y=.022;o=M();L(o,'oak',[(0,-.095),(.019,-.095),(.016,-.088),(.0085,-.080),(.0075,.0),(.0085,.030),(.0065,.060),(.0012,.085),(0,.085)],(0,0,0),LW,16);m.merge(o,(0,y,0),0,1.,pi/2)
    o=M();L(o,'oak',[(0,-.035),(.020,-.035),(.021,-.031),(.010,-.014),(.0105,.012),(.022,.034),(.0195,.034),(0,.027)],(0,0,0),(.62,.42,.22),20);m.merge(o,(0,y,.033),0,1.,0,pi/2)
    S(m,'gloss',.030,(.075,.030,.045),RD,n=20);T(m,'canvas',[(.012,.012,.03),(.035,.003,.055),(.060,.003,.085),(.092,.003,.092),(.105,.010,.070),(.098,.022,.055)],.0010,5,IV);return m
def yut():
    m=M();bx(m,'paint',.62,.004,.62,0,0,0,(.80,.70,.48),0);bx(m,'paint',.60,.001,.60,0,.004,0,(.88,.83,.70),0);T=.0052;a=.23
    P=[]
    for i in range(5):t=-a+2*a*i/5;P+=[(t,-a),(a,t),(-t,a),(-a,-t)]
    for s,q in((1,1),(-1,1)):
        for k in(-2,-1,1,2):P.append((s*a*k/3,q*a*k/3))
    P.append((0,0))
    for e in(((-a,-a),(a,-a)),((a,-a),(a,a)),((a,a),(-a,a)),((-a,a),(-a,-a)),((-a,-a),(a,a)),((a,-a),(-a,a))):lin(m,*e[0],*e[1],T,(.25,.10,.06),.004)
    for x,z in P:c=abs(abs(x)-a)<.01 and abs(abs(z)-a)<.01 or (x==0 and z==0);disc(m,'gloss',.022 if c else .014,.0013,x,T,z,RD if c else (.10,.16,.30),20)
    for x,z,C,k in((-a,.046*1,GN,2),(.138,-a,(.72,.45,.06),1),(a*2/3,a*2/3,GN,1)):[disc(m,'gloss',.0135,.007,x,T+.002+.0075*j,z,C,18) for j in range(k)]
    for x,z,r,f in((.04,-.08,.3,0),(-.06,-.02,-.5,1),(.09,.06,1.0,0),(-.05,.10,.1,1)):   # four sticks, round on one side and flat on the other
        o=M();n=8;pr=[(.013*cos(pi*i/n),.013*sin(pi*i/n)) for i in range(n+1)];l=.085
        for i in range(n):
            (x0,y0),(x1,y1)=pr[i],pr[i+1];N=np.array([(x0,y0,0),(x1,y1,0),(x1,y1,0),(x0,y0,0)],float);N/=np.linalg.norm(N,axis=1)[:,None];o.add('oak',np.array([(x0,y0,l),(x1,y1,l),(x1,y1,-l),(x0,y0,-l)]),np.array([[0,2,1],[0,3,2]]),np.zeros((4,2)),np.tile(OK,(4,1)),N)
        o.add('oak',np.array([(.013,0,l),(.013,0,-l),(-.013,0,-l),(-.013,0,l)]),np.array([[0,2,1],[0,3,2]]),np.zeros((4,2)),np.tile(LW,(4,1)),np.tile((0,-1.,0),(4,1)))
        for s in(-1,1):
            V=np.array([(px,py,s*l) for px,py in pr]);F=[[0,i,i+1] for i in range(1,n)];o.add('oak',V,np.array(F if s>0 else [k[::-1] for k in F]),np.zeros((n+1,2)),np.tile(LW,(n+1,1)),np.tile((0,0,float(s)),(n+1,1)))
        m.merge(o,(x,T+(.0145 if f else .001),z),r,1.,0,pi if f else 0)
    return m
def points(m,W,D,nx,nz,p,T,C,diag,w=.0022):
    f=lambda i,j:((i-(nx-1)/2)*p,(j-(nz-1)/2)*p)
    for i in range(nx):lin(m,*f(i,0),*f(i,nz-1),T,C,w)
    for j in range(nz):lin(m,*f(0,j),*f(nx-1,j),T,C,w)
    for i in range(nx):
        for j in range(nz):
            if (i+j)%2==0:
                for s in(1,-1):
                    if j+1<nz and 0<=i+s<nx:lin(m,*f(i,j),*f(i+s,j+1),T,C,w)
    return f
def tiger(m,x,y,z,a,C,k=1.):   # small cast animals, plain as chess pieces
    o=M();disc(o,'brass',.013,.004,0,0,0,C,16);S(o,'brass',.0085,(0,.020,0),C,.8,12);b_(o,'brass',.009,.011,.022,0,.019,0,C,.004);S(o,'brass',.0062,(0,.029,.013),C,1,10)
    for s in(-1,1):S(o,'brass',.0022,(s*.0045,.0345,.012),C,1,6);[b_(o,'brass',.0035,.014,.0035,s*.004,.010,q*.008,C,.001) for q in(-1,1)]
    T(o,'brass',[(0,.022,-.010),(0,.030,-.016),(0,.038,-.013)],.0014,6,C);m.merge(o,(x,y,z),a,k)
def goat(m,x,y,z,a,C):
    o=M();disc(o,'brass',.009,.003,0,0,0,C,14);b_(o,'brass',.006,.008,.014,0,.012,0,C,.003);S(o,'brass',.0038,(0,.019,.008),C,1,8)
    for s in(-1,1):T(o,'brass',[(s*.0015,.022,.008),(s*.003,.027,.005),(s*.004,.028,.001)],.0009,5,C);[b_(o,'brass',.0024,.008,.0024,s*.002,.006,q*.005,C,0) for q in(-1,1)]
    m.merge(o,(x,y,z),a)
def bagh():
    m=M();W=.30;bx(m,'oak',W,.022,W,0,.012,0,DW,.004);[disc(m,'brass',.010,.012,s*.12,0,q*.12,BR,12) for s in(-1,1) for q in(-1,1)];T=.0345;f=points(m,W,W,5,5,.060,T,(.72,.52,.18),1)
    G=(.55,.36,.10);[tiger(m,*(lambda c:(c[0],T+.001,c[1]))(f(i,j)),a,G) for i,j,a in((0,0,.8),(3,1,-2.0),(0,4,2.2),(4,4,-2.4))]
    for k,(i,j) in enumerate([(1,0),(2,0),(4,0),(0,2),(1,3),(2,4),(3,4),(4,2)]):c=f(i,j);goat(m,c[0],T+.001,c[1],k*1.1,(.52,.50,.46))
    g=np.random.RandomState(2);[goat(m,.19+.025*(k%2),0,-.10+.032*(k//2),g.uniform(0,6),(.52,.50,.46)) for k in range(12)];return m
def fanor():
    m=M();W,D=.47,.27;bx(m,'oak',W,.024,D,0,0,0,(.42,.20,.10),.004);T=.0245;f=points(m,W,D,9,5,.050,T,IV,1,.002);g=np.random.RandomState(1)
    for j in range(5):
        for i in range(9):
            if (i,j)==(4,2):continue
            w=1 if j>2 else 0 if j<2 else [0,1,0,1,0,0,1,0,1][i];x,z=f(i,j);S(m,'gloss',.0165,(x,T+.0068,z),IV if w else BK,.42,14)
    return m
def pits(m,w,h,d,P,C,mat='oak'):   # hollows in a board: dark dished rings drawn just above the wood
    for x,z,r in P:
        L(m,mat,[(r*1.10,h+.0004),(r*1.08,h+.0030),(r,h+.0034),(r*.96,h+.0012),(r*.80,h+.0006),(0,h+.0005)],(x,0,z),tuple(np.array(C)*.55),20)
def seeds(m,x,y,z,r,n,C,g,s=.0062,mat='gloss'):
    for i in range(n):a=g.uniform(0,2*pi);q=r*.62*g.rand()**.5;S(m,mat,s*g.uniform(.85,1.1),(x+q*cos(a),y+s*.6+(.007 if i>5 else 0),z+q*sin(a)),tuple(np.array(C)*g.uniform(.8,1.2)),.75,8)
def oware():
    m=M();g=np.random.RandomState(5);W,D,H=.56,.20,.095;C=(.44,.23,.11)
    L(m,'oak',[(0,0),(.095,0),(.100,.012),(.060,.030),(.055,.050),(0,.050)],(0,0,0),C,20);bx(m,'oak',W-.10,.045,D,0,.050,0,C,.02)
    for s in(-1,1):cy(m,'oak',D/2,.045,(s*(W/2-D/2+.0),.0725,0),C,28)
    P=[((i-2.5)*.066,s*.046,.029) for i in range(6) for s in(-1,1)];pits(m,W,H,D,P+[(s*.232,0,.032) for s in(-1,1)],C)
    for k,(x,z,r) in enumerate(P):seeds(m,x,H+.001,z,r,[4,5,0,4,6,3,5,1,4,4,0,6][k],(.42,.40,.34),g)
    seeds(m,.232,H+.001,0,.032,4,(.42,.40,.34),g);seeds(m,-.232,H+.001,0,.032,2,(.42,.40,.34),g);return m
def sungka():
    m=M();g=np.random.RandomState(8);H=.085;C=(.50,.27,.13);n=30   # shaped like a boat, a big hollow at each end
    out=[(.36*cos(2*pi*i/n)*abs(cos(2*pi*i/n))**-.35 if abs(cos(2*pi*i/n))>1e-6 else 0,.088*np.sign(sin(2*pi*i/n))*abs(sin(2*pi*i/n))**.62) for i in range(n)]
    R=[(.70,0.),(.90,.025),(1.,.060),(1.,H)];V=[];F=[]
    for k,(s,y) in enumerate(R):V+=[(x*s,y+(.05*(abs(x)/.36)**4 if k<2 else .030*(abs(x)/.36)**4 if k==2 else 0),z*s) for x,z in out]
    for k in range(len(R)-1):
        for i in range(n):a,b=k*n+i,k*n+(i+1)%n;F+=[[a,a+n,b+n],[a,b+n,b]]
    V=np.array(V,float);F=np.array(F);N=np.zeros_like(V);q=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);[np.add.at(N,F[:,j],q) for j in range(3)];N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
    if (N[:,[0,2]]*V[:,[0,2]]).sum()<0:F=F[:,::-1];N=-N
    m.add('oak',V,F,V[:,[0,2]]*2,np.tile(C,(len(V),1)),N);t=np.array([(x,H,z) for x,z in out]+[(0,H,0)]);f=np.array([[n,(i+1)%n,i] for i in range(n)]);f=f if np.cross(t[f[3,1]]-t[n],t[f[3,2]]-t[n])[1]>0 else f[:,::-1];m.add('oak',t,f,t[:,[0,2]]*2,np.tile(C,(n+1,1)),np.tile((0,1.,0),(n+1,1)))
    P=[((i-3)*.066,s*.040,.0275) for i in range(7) for s in(-1,1)];pits(m,0,H,0,P+[(s*.283,0,.042) for s in(-1,1)],C)
    for k,(x,z,r) in enumerate(P):seeds(m,x,H+.001,z,r,[7,7,6,0,7,8,1,7,7,5,8,7,0,7][k],(.78,.70,.56),g,.0052)
    seeds(m,.283,H+.001,0,.042,9,(.78,.70,.56),g,.0052);seeds(m,-.283,H+.001,0,.042,5,(.78,.70,.56),g,.0052);return m
def oanquan():
    m=M();g=np.random.RandomState(4);H=.030;p=.085;C=(.56,.32,.15);bx(m,'oak',5*p,H,2*p,0,0,0,C,.002)
    for s in(-1,1):   # the half round squares at the two ends
        n=16;q=[(s*2.5*p+s*p*cos(-pi/2+pi*i/n),p*sin(-pi/2+pi*i/n)) for i in range(n+1)];V=np.array([(x,H,z) for x,z in q]);f=np.array([[0,i,i+1] for i in range(1,n)]);f=f if np.cross(V[f[4,1]]-V[0],V[f[4,2]]-V[0])[1]>0 else f[:,::-1];m.add('oak',V,f,V[:,[0,2]]*2,np.tile(C,(n+1,1)),np.tile((0,1.,0),(n+1,1)))
        for i in range(n):
            a,b=q[i],q[i+1];N=np.array([(a[0]+b[0])/2-s*2.5*p,0,(a[1]+b[1])/2]);N/=np.linalg.norm(N);Q=np.array([(a[0],0,a[1]),(b[0],0,b[1]),(b[0],H,b[1]),(a[0],H,a[1])]);F=np.array([[0,1,2],[0,2,3]]);F=F if np.cross(Q[1]-Q[0],Q[2]-Q[0])@N>0 else F[:,::-1];m.add('oak',Q,F,np.zeros((4,2)),np.tile(C,(4,1)),np.tile(N,(4,1)));lin(m,a[0]*.975,a[1]*.95,b[0]*.975,b[1]*.95,H+.0004,IV,.003)
        S(m,'gloss',.019,(s*(2.5*p+.034),H+.010,.012*s),(.10,.13,.16) if s>0 else (.50,.20,.10),.6,14);lin(m,-2.5*p,s*p*.95,2.5*p,s*p*.95,H+.0004,IV,.003)
    for i in range(6):lin(m,(i-2.5)*p,-p*.95,(i-2.5)*p,p*.95,H+.0004,IV,.003)
    lin(m,-2.5*p,0,2.5*p,0,H+.0004,IV,.003);[seeds(m,(i-2)*p,H,s*p/2,.036,[5,5,6,0,7,5,1,5,6,5][i*2+(s>0)],(.42,.42,.40),g,.0068) for i in range(5) for s in(-1,1)];return m
def domino():
    m=M();h=.74;W=.92;table(m,W,h,W,(.36,.18,.09));frame(m,W,W,h,.014,.04,(.36,.18,.09));T=h+.001;bx(m,'paint',W-.08,.002,W-.08,0,h-.001,0,(.05,.20,.12),0)
    def tile(x,z,a,p,q,stand=0,y=0):
        o=M();w,l,t=.026,.052,.010;b_(o,'gloss',w,t,l,0,t/2,0,IV,.002)
        if not stand:b_(o,'gloss',w*.8,.0006,.0012,0,t+.0003,0,BK,0)
        D={0:[],1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,1),(-1,1),(1,-1)],5:[(-1,-1),(1,1),(-1,1),(1,-1),(0,0)],6:[(-1,-1),(1,1),(-1,1),(1,-1),(-1,0),(1,0)],7:[(-1,-1),(1,1),(-1,1),(1,-1),(-1,0),(1,0),(0,0)],8:[(-1,-1),(1,1),(-1,1),(1,-1),(-1,0),(1,0),(0,1),(0,-1)],9:[(i,j) for i in(-1,0,1) for j in(-1,0,1)]}
        for v,s in((p,-1),(q,1)):
            for i,j in D[v]:disc(o,'gloss',.0021,.0006,i*.0072,t,s*.0135+j*.0072,BK,7)
        m.merge(o,(x,T+y,z),a,1.,-1.25 if stand else 0)
    x=-.20;P=[(9,9),(9,4),(4,6),(6,6),(6,1),(1,8),(8,3)]
    for a,b in P:
        if a==b:tile(x+.014,0,0,a,b);x+=.030
        else:tile(x+.027,0,pi/2,a,b);x+=.055
    tile(x+.014,.041,0,3,5);tile(x-.013,.082,pi/2,5,2)
    tile(-.20-.027,0,pi/2,0,9)
    for k in range(4):
        n=[8,7,8,7][k];a=pi/2*k
        for i in range(n):
            u=(i-(n-1)/2)*.031;v=.33;xx=u*cos(a)+v*sin(a);zz=-u*sin(a)+v*cos(a);tile(xx,zz,a,0,0,1,.026)
    for i,(x_,z_,a) in enumerate([(.06+.048*(i%5)+.004*(i*7%3),-.12-.062*(i//5),.25*((i*5)%7)-.7) for i in range(15)]):o=M();b_(o,'gloss',.026,.010,.052,0,.005,0,(.80,.75,.62),.002);m.merge(o,(x_,T,z_),a)
    return m
def morris():
    m=M();W=.32;bx(m,'oak',W,.022,W,0,0,0,(.62,.40,.20),.005);T=.0224;Q=[.125,.084,.043]
    for r in Q:[lin(m,*e,T,(.12,.06,.03),.0032) for e in((-r,-r,r,-r),(r,-r,r,r),(r,r,-r,r),(-r,r,-r,-r))]
    [lin(m,*e,T,(.12,.06,.03),.0032) for e in((0,-Q[0],0,-Q[2]),(0,Q[2],0,Q[0]),(-Q[0],0,-Q[2],0),(Q[2],0,Q[0],0))]
    P=[(r*i,r*j) for r in Q for i in(-1,0,1) for j in(-1,0,1) if i or j]
    for x,z in P:disc(m,'gloss',.0062,.0011,x,T,z,(.12,.06,.03),12)
    for k,i in enumerate([0,1,2,9,12,20,6,17]):x,z=P[i];disc(m,'gloss',.0125,.010,x,T+.001,z,(.13,.05,.03) if i in(0,1,2,9) or k==7 else IV,18)
    for k in range(5):disc(m,'gloss',.0125,.010,.185,.0101*k,-.06,(.13,.05,.03),18) if k<4 else None;disc(m,'gloss',.0125,.010,.185,.0101*k,.06,IV,18)
    return m
def sjoel():
    m=M();L_,W=2.0,.40;y=.74;C=(.68,.45,.23)
    for s in(-1,1):
        for q in(-1,1):o=M();b_(o,'oak',.045,.78,.045,0,0,0,DW,.003);m.merge(o,(q*.17,.365,s*.72+q*.0),0,1.,s*.10)
        b_(m,'oak',.36,.05,.03,0,.30,s*.755,DW,.003)
    b_(m,'oak',.03,.04,1.46,0,.30,0,DW,.003)
    bx(m,'oak',W,.016,L_,0,y,0,C,0);T=y+.0165
    for s in(-1,1):bx(m,'oak',.018,.085,L_,s*(W/2+.009),y-.01,0,DW)
    bx(m,'oak',W+.036,.085,.018,0,y-.01,-L_/2-.009,DW);bx(m,'oak',W,.02,.02,0,y-.012,L_/2,DW)
    zg=-L_/2+.42;g=W/4
    for i in range(5):bx(m,'oak',.014,.055,.40,(i-2)*g*.985,T,zg-.21,DW)
    bx(m,'oak',W,.022,.016,0,T+.036,zg,DW);[bx(m,'oak',.026,.037,.016,(i-2)*g*.95,T,zg,DW) for i in range(5)]
    for i,n in enumerate((2,3,4,1)):[disc(m,'gloss',.0036,.0008,(i-1.5)*g+(k-(n-1)/2)*.014,T,zg+.030,BK,8) for k in range(n)]
    lin(m,-W/2,L_/2-.42,W/2,L_/2-.42,T,BK,.004);R=np.random.RandomState(6)
    for x,z in((-.15,-.80),(-.05,-.86),(.05,-.72),(.04,-.90),(.15,-.84),(-.05,-.66),(.02,-.30),(-.11,-.48),(.12,-.12)):disc(m,'oak',.026,.013,x,T,z,LW,20)
    for k in range(4):[disc(m,'oak',.026,.013,-.12+.08*k,T+.0133*j,.88,LW,20) for j in range((5,6,5,5)[k])]
    return m
# ---- games out of doors
def net_(m,W,y0,y1,C,z=0,s=.075,r=.0016):
    n=round(W/s);k=round((y1-y0)/s)
    for i in range(n+1):b_(m,'canvas',r*2,y1-y0,r*2,-W/2+W*i/n,(y0+y1)/2,z,C,0)
    for j in range(k+1):b_(m,'canvas',W,r*2,r*2,0,y0+(y1-y0)*j/k,z,C,0)
def takball(m,c,r=.068):
    for k in range(6):
        a=k*1.107;ax=np.array([(0,1,1.618),(0,-1,1.618),(1,1.618,0),(-1,1.618,0),(1.618,0,1),(-1.618,0,1)][k],float);ax/=np.linalg.norm(ax);u=np.cross(ax,(0,1,0) if abs(ax[1])<.9 else (1,0,0));u/=np.linalg.norm(u);v=np.cross(ax,u)
        for t in(-.010,0,.010):q=(r*r-t*t)**.5;T(m,'rattan',[tuple(np.array(c)+ax*t+(u*cos(b)+v*sin(b))*(q+.0022*sin(5*b+k))) for b in np.linspace(0,2*pi,31)],.0042,5,(.66,.42,.18))
def takraw():
    m=M();W=6.1;H=1.52
    for s in(-1,1):cy(m,'steel',.022,H+.03,(s*(W/2+.05),(H+.03)/2,0),(.35,.36,.38),14);cy(m,'steel',.20,.03,(s*(W/2+.05),.015,0),(.12,.12,.13),24);rod(m,'canvas',(s*(W/2+.05),H,0),(s*(W/2+.55),0,0),.003,IV,5);cy(m,'steel',.008,.06,(s*(W/2+.55),.03,0),ST,8)
    net_(m,W,H-.70,H,BK,s=.11,r=.0014);b_(m,'canvas',W+.06,.05,.008,0,H-.02,0,IV,0);b_(m,'canvas',W+.06,.05,.008,0,H-.70,0,IV,0);takball(m,(.9,.070,.55));return m
def takb():m=M();takball(m,(0,.070,0));return m
def sapo():
    m=M();h=.86;C=(.40,.20,.10);W,D=.56,.52
    for s in(-1,1):
        for q in(-1,1):bx(m,'oak',.05,h-.18,.05,s*(W/2-.03),0,q*(D/2-.03),C)
        bx(m,'oak',W-.08,.04,.03,0,.16,s*(D/2-.03),C);bx(m,'oak',.018,.24,D,s*(W/2-.009),h-.24,0,C)
    bx(m,'oak',W,.24,.018,0,h-.24,-D/2+.009,C);bx(m,'oak',W,.02,D,0,h-.26,0,C);bx(m,'oak',W-.036,.05,.014,0,h-.25,D/2-.007,C);bx(m,'oak',W,.022,D,0,h-.022,0,(.52,.29,.14));bx(m,'oak',W,.38,.02,0,h,-D/2+.01,C);T=h
    for x,z in((-.18,-.12),(.18,-.12),(-.18,.05),(.18,.05),(-.09,.17),(.09,.17),(0,.05)):disc(m,'brass',.036,.0016,x,T,z,BR,22);disc(m,'gloss',.030,.0022,x,T,z,BK,22)
    G=(.10,.24,.07)   # the frog, cast in metal with a wide open mouth
    o=M();S(o,'enamel',.050,(0,.040,-.02),G,.72,18);S(o,'enamel',.040,(0,.052,.022),G,.75,18);cZ(o,'gloss',.024,.012,0,.054,.050,BK,.024,18);ring(o,'brass',.026,.0045,(0,.054,.056),BR,20,0)
    for s in(-1,1):S(o,'enamel',.012,(s*.022,.086,.026),G,1,10);S(o,'gloss',.0065,(s*.024,.090,.034),BK,1,8);S(o,'enamel',.024,(s*.050,.024,-.030),G,.7,12);b_(o,'enamel',.030,.008,.045,s*.056,.005,.0,G,.003);b_(o,'enamel',.022,.030,.018,s*.034,.018,.040,G,.006)
    m.merge(o,(0,T,-.11),0,1.15)
    for x,z,y in((-.16,.10,T),(.03,.12,T),(.12,-.02,T),(.21,.35,0),(.06,.44,0)):disc(m,'brass',.020,.005,x,y+.001,z,BR,18)
    [disc(m,'brass',.020,.005,.20,T+.0052*k,.20,BR,18) for k in range(5)];return m
def rayuela():
    m=M();W=1.0;o=M();frame(o,W+.08,W+.08,0,.14,.04,(.38,.22,.12));b_(o,'soil',W,.10,W,0,.055,0,(.30,.17,.10),0);b_(o,'canvas',W+.06,.006,.006,0,.138,0,IV,0)
    for s in(-1,1):b_(o,'oak',.02,.05,.02,s*(W/2+.02),.15,0,DW,0)
    for x,z,a in((.12,.05,.3),(-.22,-.12,-.4),(.30,.24,.2)):k=M();cy(k,'steel',.052,.022,(0,0,0),(.20,.20,.21),22);o.merge(k,(x,.118,z),a,1.,.5)
    m.merge(o,(0,.02,0),0,1.,.13);bx(m,'oak',W+.08,.13,.04,0,0,-W/2-.01,(.30,.17,.09));[cy(m,'steel',.052,.022,(x,.011,z),(.22,.22,.23),22) for x,z in((.44,.78),(.30,.86))];return m
def kubb():
    m=M();Y=(.78,.60,.36);W,D=1.7,2.7
    def blk(x,z,a=0,f=0):o=M();b_(o,'oak',.07,.15,.07,0,.075,0,Y,.004);m.merge(o,(x,.035 if f else 0,z),a,1.,pi/2 if f else 0)
    for s in(-1,1):[blk((i-2)*.34,s*D/2) for i in range(5) if not(s<0 and i==3)]
    blk(.30,-D/2-.12,.5,1);o=M();b_(o,'oak',.09,.24,.09,0,.12,0,Y,.004);b_(o,'paint',.092,.03,.092,0,.22,0,RD,.002)
    for i in range(4):a=pi/2*i;b_(o,'oak',.022,.035,.022,.030*(1 if i%2 else -1),.262,.030*(1 if i<2 else -1),Y,.002)
    b_(o,'oak',.03,.05,.03,0,.262,0,Y,.002);m.merge(o,(0,0,0),.2)
    for x,z,a in((.10,1.0,.3),(-.25,.55,1.2),(.5,-.8,2.),(.72,1.52,.1),(.78,1.55,.15),(.84,1.50,.05)):cX(m,'oak',.020,.30,x,.021,z,(.70,.50,.28),.020,12) if a<.2 else (lambda k:(cX(k,'oak',.020,.30,0,0,0,(.70,.50,.28),.020,12),m.merge(k,(x,.021,z),a)))(M())
    for s in(-1,1):
        for q in(-1,1):cy(m,'oak',.010,.34,(s*W/2,.17,q*D/2),(.60,.40,.22),8)
    return m
def gorod():
    m=M();Y=(.80,.62,.38);W=2.0;lin(m,-1,-1,1,-1,.003,IV,.04,'paint');[lin(m,*e,.003,IV,.04,'paint') for e in((1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))]
    def cyl_(p,rx,ry=0):o=M();cy(o,'oak',.024,.20,(0,0,0),Y,16);[cy(o,'paint',.0245,.02,(0,s*.075,0),RD,16) for s in(-1,1)];m.merge(o,p,ry,1.,rx)
    for x,z in((-.055,.72),(.055,.72)):cyl_((x,.10,z),0)
    cyl_((0,.225,.72),pi/2,pi/2);cyl_((0,.024,.88),pi/2,pi/2);cyl_((0,.273,.72),pi/2,pi/2)
    for x,z,a in((.72,1.6,.25),(.60,1.62,.18)):o=M();L(o,'oak',[(0,-.45),(.017,-.45),(.019,-.43),(.014,-.40),(.015,-.20),(.027,0),(.028,.44),(.024,.45),(0,.45)],(0,0,0),(.62,.40,.20),14);[cy(o,'steel',.0285,.05,(0,y,0),ST,14) for y in(.10,.25,.40)];m.merge(o,(x,.030,z),a,1.,pi/2)
    return m
def petan():
    m=M();g=np.random.RandomState(2);C=(.42,.43,.45)
    for x,z in((-.20,-.10),(.05,-.22),(.18,.06),(-.06,.20),(.34,-.28),(-.38,.22)):S(m,'steel',.037,(x,.037,z),C,n=20);[ring(m,'gloss',.0368,.0006,(x,.037+s*.006,z),(.05,.05,.05),20,0) for s in(-1,1)]
    S(m,'gloss',.015,(-.02,.015,-.03),(.78,.38,.06),n=14);o=M();bx(o,'leather',.26,.09,.10,0,0,0,(.30,.15,.07),.012);T(o,'leather',[(-.08,.09,0),(-.06,.15,0),(.06,.15,0),(.08,.09,0)],.006,8,(.22,.10,.05));m.merge(o,(.52,0,.30),.5);return m
# ---- garden
def loft():
    m=M();g=np.random.RandomState(3);Q=[(.30,.17,.09),(.44,.27,.15),(.38,.14,.08),(.10,.22,.28),(.55,.40,.22)];W=1.9;H=4.2
    for s in(-1,1):
        for q in(-1,1):o=M();b_(o,'oak',.10,2.1,.10,0,1.05,0,Q[0],.004);m.merge(o,(s*(W/2-.05),0,q*(W/2-.05)),0,1.,-q*.0,s*.0)
        for k in(0,1):rod(m,'oak',(s*(W/2-.05),.1,(-1,1)[k]*(W/2-.05)),(s*(W/2-.05),2.0,(1,-1)[k]*(W/2-.05)),.028,Q[1],6)
    bx(m,'oak',W+.24,.06,W+.24,0,2.10,0,Q[1],.004);y=2.16   # the loft itself: boards of many colors, rows of openings
    for k in range(14):
        h=.125;c=Q[g.randint(0,5)]
        for s in(-1,1):
            bx(m,'oak',.03,h-.004,W-.30,s*(W/2-.15),y+k*h,0,Q[g.randint(0,5)],0)
            if k in(4,5,9,10) and s>0:
                for i in range(5):bx(m,'oak',(W-.30)/5-.16,h-.004,.03,-(W-.30)/2+(i+.5)*(W-.30)/5-.0+.0,y+k*h,s*(W/2-.15),c,0)
                for i in(0,5):bx(m,'oak',.05,h-.004,.03,(-1 if i==0 else 1)*((W-.30)/2-.025),y+k*h,s*(W/2-.15),c,0)
            else:bx(m,'oak',W-.30,h-.004,.03,0,y+k*h,s*(W/2-.15),c,0)
    bx(m,'oak',W-.36,.02,W-.36,0,y,0,DW,0);bx(m,'oak',W-.36,1.70,.02,0,y,W/2-.42,(.05,.03,.02),0)
    for j in(4,9):bx(m,'oak',W-.24,.03,.20,0,y+j*.125-.03,W/2-.06,Q[1],0)
    bx(m,'oak',W-.10,.05,W-.10,0,y+1.75,0,Q[0],.004)
    for s in(-1,1):   # an open landing cage on top
        for q in(-1,1):bx(m,'oak',.05,.95,.05,s*.62,y+1.80,q*.62,Q[1])
        for z in(1.80,2.70):bx(m,'oak',1.29,.04,.04,0,y+z,s*.62,Q[1]);bx(m,'oak',.04,.04,1.2,s*.62,y+z,0,Q[1])
        for i in range(1,12):b_(m,'oak',.012,.9,.012,-.62+i*1.24/12,y+2.27,s*.62,LW,0);b_(m,'oak',.012,.9,.012,s*.62,y+2.27,-.62+i*1.24/12,LW,0)
    for s in(-1,1):rod(m,'oak',(.62+s*.17,0,W/2+.42),(.62+s*.17,2.25,W/2+.06),.022,LW,8)   # ladder
    for k in range(8):t=(k+.6)/8;rod(m,'oak',(.45,2.25*t,W/2+.42-.36*t),(.79,2.25*t,W/2+.42-.36*t),.014,LW,7)
    def bird(x,yy,z,a,C):
        o=M();S(o,'paint',.055,(0,.075,0),C,.85,12);b_(o,'paint',.05,.018,.13,0,.080,-.075,C,.008);S(o,'paint',.028,(0,.125,.045),tuple(np.array(C)*.7),1,10);b_(o,'gloss',.007,.006,.018,0,.123,.077,(.5,.35,.2),0);[b_(o,'gloss',.005,.04,.005,s*.015,.02,0,(.55,.12,.08),0) for s in(-1,1)];m.merge(o,(x,yy,z),a)
    for x,j,a,C in((-.55,4,.2,IV),(-.1,4,-.5,(.25,.27,.32)),(.5,4,1.2,(.62,.58,.52)),(-.35,9,2.8,(.25,.27,.32)),(.25,9,.3,IV),(.62,9,-1,(.34,.18,.12))):bird(x,y+j*.125,W/2-.04,a,C)
    bird(-.3,y+1.80,.2,1,IV);bird(.2,y+1.80,-.3,-2,(.25,.27,.32));return m
def onggi():
    m=M();bx(m,'stone',2.3,.16,1.35,0,0,0,(.52,.50,.46),.02);bx(m,'stone',2.0,.12,.5,0,.16,-.36,(.52,.50,.46),.02);C=(.17,.075,.04)
    def jar(x,z,y,r,h,k=1.):
        c=tuple(np.array(C)*k);L(m,'enamel',[(0,0),(r*.60,0),(r*.86,h*.25),(r,h*.52),(r*.94,h*.76),(r*.70,h*.95),(r*.74,h),(0,h)],(x,y,z),c,26);L(m,'enamel',[(0,h),(r*.80,h),(r*.80,h+.02),(r*.55,h+.05),(r*.16,h+.06),(r*.14,h+.085),(0,h+.09)],(x,y,z),tuple(np.array(c)*.85),24);[ring(m,'enamel',r*(.985 if j else .965),.004,(x,y+h*(.60 if j else .68),z),tuple(np.array(c)*1.5),26,0) for j in(0,1)]
    for x,r,h,k in((-.76,.24,.62,1.),(-.24,.25,.66,.85),(.30,.24,.60,1.15),(.79,.22,.58,.95)):jar(x,-.37,.28,r,h,k)
    for x,z,r,h,k in((-.86,.10,.18,.40,1.2),(-.44,.14,.17,.36,.9),(-.04,.10,.18,.42,1.05),(.38,.15,.16,.34,1.3),(.76,.10,.18,.38,.9),(-.62,.46,.12,.23,1.1),(-.18,.48,.13,.24,.95),(.22,.47,.11,.20,1.2),(.60,.48,.13,.25,1.)):jar(x,z,.16,r,h,k)
    return m
def lotus():
    m=M();g=np.random.RandomState(4);L(m,'enamel',[(0,0),(.20,0),(.23,.03),(.30,.20),(.33,.36),(.37,.40),(.37,.43),(.33,.43),(.29,.36),(0,.36)],(0,0,0),(.05,.16,.17),32);[ring(m,'enamel',.300+.0*i,.006,(0,.21+.02*i,0),(.40,.34,.20),32,0) for i in(0,)]
    disc(m,'water',.300,.004,0,.385,0,(.10,.22,.20),30)
    def pad(x,y,z,r,t):   # a leaf like a shallow dish
        n=18;V=[(x,y-.02,z)]+[(x+r*cos(a)*(1+.05*sin(5*a)),y+.009*sin(3*a+x*9)+t*cos(a)*.6,z+r*sin(a)*(1+.05*sin(5*a))) for a in np.linspace(0,2*pi,n,endpoint=False)];V=np.array(V);F=np.array([[0,1+(i+1)%n,1+i] for i in range(n)]);c=tuple(np.array(LF)*g.uniform(.9,1.6));m.add('leafm',V,F,V[:,[0,2]]*3,np.tile(c,(n+1,1)),np.tile((0,1.,0),(n+1,1)));m.add('leafm',V-(0,.002,0),F[:,::-1],V[:,[0,2]]*3,np.tile(tuple(np.array(c)*.8),(n+1,1)),np.tile((0,-1.,0),(n+1,1)))
    for i in range(9):a=i*2.4;q=.10+.10*g.rand();h=.55+.45*g.rand();x,z=q*cos(a),q*sin(a);X,Z=x*2.0,z*2.0;T(m,'leafm',[(x,.38,z),(x*1.4,(.38+h)/2,z*1.4),(X,h-.02,Z)],.006,6,(.12,.24,.07));pad(X,h,Z,g.uniform(.12,.19),g.uniform(-.04,.04))
    for x,z,r in((.18,.12,.085),(-.15,.17,.075),(-.02,-.21,.08)):pad(x,.405,z,r,0)
    def flower(x,y,z,o,s):
        T(m,'leafm',[(x*.4,.38,z*.4),(x*.8,y*.6,z*.8),(x,y,z)],.006,6,(.12,.24,.07));L(m,'leafm',[(0,0),(.010,0),(.022*s,.030*s),(0,.032*s)],(x,y,z),(.55,.45,.10),12)
        for k,(n,u,l) in enumerate(((8,.35+o,.115),(7,.75+o*.4,.10),(5,1.15,.085))):[leaf(m,x,y+.004,z,2*pi*(i+.5*k)/n,l*s,.055*s,(.80,.38-.06*k,.44-.05*k),u,'petal') for i in range(n)]
    flower(.10,1.02,-.05,0,1.1);flower(-.16,.86,.10,.5,.8);L(m,'leafm',[(0,0),(.006,0),(.030,.045),(.030,.050),(0,.050)],(.20,.74,.16),(.24,.30,.08),14);T(m,'leafm',[(.08,.38,.06),(.16,.6,.13),(.20,.745,.16)],.005,6,(.16,.22,.07));return m
def potato():
    m=M();g=np.random.RandomState(6);bed(m,1.9,1.05);H=.20
    for z in(-.27,.27):
        for i in range(6):S(m,'soil',.16,(-.72+.29*i,H-.02,z),SL,.65,12);bush(m,-.72+.29*i,H+.06,z,.14,.24,34,LF,.10,.055,i+int(z*10)+9);S(m,'petal',.012,(-.72+.29*i+.03,H+.36,z),(.70,.62,.80) if i%2 else IV,.6,8)
    q=[(.30,.06,.16),(.55,.10,.10),(.72,.55,.22),(.10,.05,.12),(.62,.42,.24),(.42,.16,.12)];bowl(m,'rattan',.21,.17,.75,0,.80,(.58,.42,.22),.012,26)
    for i in range(34):a=g.uniform(0,2*pi);r=.15*g.rand()**.5;o=M();S(o,'paint',g.uniform(.022,.034),(0,0,0),q[i%6],1,9);m.merge(o,(.75+r*cos(a),.125+.05*g.rand(),.80+r*sin(a)),g.uniform(0,3),1.,0,g.uniform(-.5,.5))
    return m
def melon():
    m=M();C=(.40,.26,.15);W=2.0;g=np.random.RandomState(5)
    for s in(-1,1):
        for q in(-1,1):rod(m,'oak',(s*W/2,0,q*.45),(s*W/2,2.05,q*.04),.035,C,9)
        rod(m,'oak',(s*W/2,.55,-.34),(s*W/2,.55,.34),.022,C,8)
    rod(m,'oak',(-W/2-.18,2.05,0),(W/2+.18,2.05,0),.042,C,10)
    for i in range(7):
        x=-.84+.28*i;y=1.35-.32*(i%2);k=i%3;Q=[(.70,.50,.10),(.48,.50,.16),(.76,.66,.34)][k];r=.095+.012*(i%2);o=M();L(o,'paint',[(r*sin(pi*j/12),-r*1.45*cos(pi*j/12)) for j in range(13)],(0,0,0),Q,18);m.merge(o,(x,y,0),i)
        for j in range(8):   # the net that carries it
            a=pi/4*j;T(m,'jute',[(x+.02*cos(a),y-r*1.48,.02*sin(a)),(x+(r+.004)*cos(a+.35),y-r*.35,(r+.004)*sin(a+.35)),(x+(r*.92+.004)*cos(a+.7),y+r*.55,(r*.92+.004)*sin(a+.7)),(x+.012*cos(a),y+r*1.9,.012*sin(a))],.0038,5,(.62,.48,.26));T(m,'jute',[(x+.02*cos(a),y-r*1.48,.02*sin(a)),(x+(r+.004)*cos(a-.35),y-r*.35,(r+.004)*sin(a-.35)),(x+(r*.92+.004)*cos(a-.7),y+r*.55,(r*.92+.004)*sin(a-.7)),(x+.012*cos(a),y+r*1.9,.012*sin(a))],.0038,5,(.62,.48,.26))
        rod(m,'jute',(x,y+r*1.85,0),(x,2.02,0),.006,(.62,.48,.26),6)
    for x,z,k in((-.45,.22,0),(-.18,.30,1),(.20,.22,2)):o=M();r=.10;L(o,'paint',[(r*sin(pi*j/12),-r*1.4*cos(pi*j/12)) for j in range(13)],(0,0,0),[(.70,.50,.10),(.48,.50,.16),(.76,.66,.34)][k],18);m.merge(o,(x,.10,z),k*1.1,1.,pi/2)
    return m
def milpa():
    m=M();g=np.random.RandomState(7);bed(m,1.9,1.3,.20)
    for i,(x,z) in enumerate([(x,z) for x in(-.60,0,.60) for z in(-.32,.32)]):
        S(m,'soil',.20,(x,.14,z),SL,.45,12)
        for k in range(3):
            a=2.1*k+i;X,Z=x+.09*cos(a),z+.09*sin(a);h=1.75+.3*g.rand();T(m,'leafm',[(X,.16,Z),(X+.01,h*.5,Z),(X+.03*cos(a),h,Z+.03*sin(a))],.012,7,(.20,.32,.09))
            for j in range(8):y=.35+(h-.45)*j/8;b=a+pi*j+g.uniform(-.4,.4);leaf(m,X,y,Z,b,.52-.03*j,.065,tuple(np.array(LL)*g.uniform(.7,1.1)),.75);
            for j in range(6):leaf(m,X+.03*cos(a),h-.02,Z+.03*sin(a),j*1.05,.17,.012,(.60,.48,.22),1.0)
            if k<2:o=M();L(o,'leafm',[(0,0),(.022,.02),(.026,.09),(.014,.18),(0,.20)],(0,0,0),(.30,.42,.13),10);m.merge(o,(X+.02,.92,Z),b,1.,.35);bush(m,X+.05,1.13,Z+.02,.012,.02,5,(.45,.22,.10),.05,.006,j)
            for j in range(26):t=j/26;leaf(m,X+.022*cos(9*t+k),.25+1.1*t,Z+.022*sin(9*t+k),9*t+k,.075,.06,tuple(np.array(LF)*1.1),.1)
            T(m,'leafm',[(X+.020*cos(9*t+k),.20+1.15*t,Z+.020*sin(9*t+k)) for t in np.linspace(0,1,26)],.003,4,(.12,.22,.06))
    for i in range(46):
        x,z=g.uniform(-.85,.85),g.uniform(-.55,.55);y=.24+.14*g.rand();r=.10+.05*g.rand();n=9;V=np.array([(x,y+.02,z)]+[(x+r*cos(a)*(1+.12*sin(5*a)),y+.02*sin(3*a),z+r*sin(a)*(1+.12*sin(5*a))) for a in np.linspace(0,2*pi,n,endpoint=False)]);F=np.array([[0,1+(j+1)%n,1+j] for j in range(n)]);c=tuple(np.array(LF)*g.uniform(.8,1.5));m.add('leafm',V,F,V[:,[0,2]]*3,np.tile(c,(n+1,1)),np.tile((0,1.,0),(n+1,1)))
    for x,z,r,C in((.32,.08,.12,(.66,.28,.05)),(-.33,-.02,.10,(.20,.28,.10)),(.30,-.50,.09,(.72,.50,.18)),(-.30,.50,.11,(.66,.28,.05))):
        for k in range(9):a=2*pi*k/9;S(m,'paint',r*.52,(x+r*.55*cos(a),.20+r*.55,z+r*.55*sin(a)),C,1.05,9)
        cy(m,'leafm',.012,.05,(x,.20+r*1.18,z),(.22,.24,.08),8)
    return m
def spice():
    m=M();g=np.random.RandomState(8);bed(m,2.0,1.1,.26,(.36,.22,.12));H=.22
    for k in range(9):a=2*pi*k/9;x=-.70+.05*cos(a);z=-.22+.05*sin(a);h=.75+.35*g.rand();T(m,'leafm',[(x,H,z),(x+.06*cos(a),H+h*.5,z+.06*sin(a)),(x+.14*cos(a),H+h,z+.14*sin(a))],.009,6,(.20,.32,.09));[leaf(m,x+.14*cos(a)*j/8,H+h*j/8,z+.14*sin(a)*j/8,a+(j%2)*pi+.4,.26,.055,tuple(np.array(LF)*g.uniform(.9,1.4)),.45) for j in range(2,9)]   # ginger
    for k in range(60):a=g.uniform(0,2*pi);leaf(m,.02+.05*cos(a),H,.24+.05*sin(a),a,g.uniform(.5,.75),.014,(.24,.36,.12),g.uniform(.9,1.45))   # lemongrass
    for k in range(9):a=k*2.4;leaf(m,-.60+.03*cos(a),H,.27+.03*sin(a),a,g.uniform(.38,.55),.13,tuple(np.array(LL)*.9),g.uniform(.8,1.2))   # turmeric
    for q,x in((0,.05),):bush(m,x,H,-.26,.16,.30,70,(.09,.20,.06),.07,.035,3);[T(m,'gloss',[(x+.10*cos(a),H+.30,-.26+.10*sin(a)),(x+.13*cos(a),H+.24,-.26+.13*sin(a))],.006,6,RD) for a in np.arange(0,6,.7)]   # chili
    x,z=.68,-.05;T(m,'oak',[(x,H,z),(x+.02,.7,z),(x,1.1,z)],.022,8,(.34,.26,.18));[T(m,'oak',[(x,.75+.1*k,z),(x+.12*cos(2.2*k),.95+.1*k,z+.12*sin(2.2*k)),(x+.2*cos(2.2*k),1.15+.1*k,z+.2*sin(2.2*k))],.009,6,(.34,.26,.18)) for k in range(5)];bush(m,x,.78,z,.34,.95,240,(.06,.17,.05),.11,.045,5)   # a young clove tree
    for k in range(16):a=g.uniform(0,6.28);r=.30;X,Y,Z=x+r*cos(a),1.0+.6*g.rand(),z+r*sin(a);[rod(m,'petal',(X,Y,Z),(X+.018*cos(b),Y+.022,Z+.018*sin(b)),.0035,(.66,.22,.16),5) for b in(0,1.6,3.1,4.7)]
    return m
def mound(m,x,z,R,H,sd):   # a rounded, lumpy heap of loose earth
    g=np.random.RandomState(sd+40);n=22;P=[];Q=(0,.12,.3,.5,.68,.84,.95,1.)
    w=[g.uniform(0,2*pi) for _ in range(4)]
    for r in Q:
        for j in range(n):t=2*pi*j/n;k=1+.05*sin(3*t+w[0])+.04*sin(5*t+w[1]);h=H*(1-r*r)**1.3*(1+.10*r*sin(4*t+w[2]+5*r))+g.uniform(-.008,.008)*(0<r<1);P.append((x+R*r*k*cos(t),max(h,0) if r<1 else 0.,z+R*r*k*sin(t)))
    P=np.array(P);F=np.array([f for i in range(len(Q)-1) for j in range(n) for a,b,c,d in [(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)] for f in((a,c,d),(a,b,c))])
    N=np.zeros_like(P);f_=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);bad=f_[:,1]<0;F[bad]=F[bad][:,::-1];f_[bad]*=-1
    for i in range(3):np.add.at(N,F[:,i],f_)
    N[:n]=(0,1,0);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;C=np.array([np.array((.21,.125,.07))*g.uniform(.8,1.2) for _ in P]);m.add('matte',P,F,P[:,[0,2]]*3,C,N)
def yam():
    m=M();g=np.random.RandomState(9)
    for i,(x,z) in enumerate([(-.62,-.42),(.62,-.42),(0,.05),(-.62,.52),(.62,.52)]):
        mound(m,x,z,.40,.32,i);h=2.0+.15*(i%2);rod(m,'oak',(x+.05,.1,z),(x+.02,h,z),.016,(.44,.32,.18),7);T(m,'leafm',[(x+.035+.030*cos(16*t),.32+(h-.35)*t,z+.030*sin(16*t)) for t in np.linspace(0,1,46)],.0045,5,(.24,.16,.10))
        for k in range(74):
            t=g.rand()**.8;y=.40+(h-.35)*t;a=g.uniform(0,2*pi);r=.05+.12*g.rand();X,Z=x+.035+r*cos(a),z+r*sin(a);s=g.uniform(.07,.10);c=tuple(np.array(LF)*g.uniform(.8,1.6));V=np.array([(0,0,0),(-.45,.02,-.12),(-.40,0,.35),(0,-.04,1.0),(.40,0,.35),(.45,.02,-.12)])*s*1.2;ca,sa=cos(a),sin(a);V=np.stack([X+V[:,0]*-sa+V[:,2]*ca,y+V[:,1]-V[:,2]*.6,Z+V[:,0]*ca+V[:,2]*sa],1)   # heart shaped leaves
            F=np.array([[0,1,2],[0,2,3],[0,3,4],[0,4,5]]);n=np.cross(V[2]-V[0],V[3]-V[0]);n=n/(np.linalg.norm(n)+1e-9);U=np.tile((.5,.5),(6,1));m.add('leafm',V,F,U,np.tile(c,(6,1)),np.tile(n,(6,1)));m.add('leafm',V,F[:,::-1],U,np.tile(tuple(np.array(c)*.8),(6,1)),np.tile(-n,(6,1)))
    for x,z,a,l in((-.06,.86,.3,.17),(.16,.92,-.5,.15),(.05,1.02,1.3,.19)):o=M();L(o,'paint',[(0,-l),(.03,-l*.94),(.050,-l*.5),(.058,0),(.052,l*.6),(.030,l*.95),(0,l)],(0,0,0),(.24,.14,.08),12);m.merge(o,(x,.055,z),a,1.,pi/2)
    return m
def rosebed():
    m=M();g=np.random.RandomState(10);[bx(m,'brick',1.8,.14,.09,0,0,s*.36,(.62,.36,.24)) or bx(m,'brick',.09,.14,.63,s*.855,0,0,(.62,.36,.24)) for s in(-1,1)];bx(m,'soil',1.64,.10,.64,0,0,0,SL,0)
    for i in range(5):
        x=-.64+.32*i;z=.06*(-1)**i
        for k in range(5):a=1.26*k+i;T(m,'leafm',[(x,.08,z),(x+.08*cos(a),.40,z+.08*sin(a)),(x+.17*cos(a),.72,z+.17*sin(a))],.007,6,(.16,.20,.07))
        bush(m,x,.20,z,.27,.62,230,(.07,.18,.06),.075,.05,i+20)
        for k in range(11):   # full pink roses, petal over petal
            a=g.uniform(0,2*pi);r=.10+.13*g.rand();X,Y,Z=x+r*cos(a),.58+.28*g.rand(),z+r*sin(a);c=np.array((.80,.24,.34))*g.uniform(.85,1.15)
            for j,(n,u,l) in enumerate(((7,.30,.062),(6,.80,.052),(5,1.25,.040))):[leaf(m,X,Y,Z,2*pi*(q+.5*j)/n,l,.056-.008*j,tuple(np.clip(c*(1-.12*j),0,1)),u,'petal') for q in range(n)]
    return m
def orchid():
    m=M();g=np.random.RandomState(11);C=(.36,.22,.12);W=1.3
    for s in(-1,1):bx(m,'oak',.05,1.55,.05,s*W/2,0,0,DW);bx(m,'oak',.06,.05,.50,s*W/2,0,0,DW)
    bx(m,'oak',W+.14,.05,.05,0,1.52,0,DW);bx(m,'oak',W,.035,.03,0,.45,0,DW)
    for i,x in enumerate((-.44,0,.44)):
        y=.86+.10*(i%2);L(m,'rattan',[(0,-.085),(.050,-.070),(.082,-.030),(.090,0),(.082,0),(.074,-.028),(0,-.050)],(x,y,0),(.24,.14,.08),18);disc(m,'jute',.074,.012,x,y-.026,0,(.34,.22,.12),14)
        for k in range(3):a=2.1*k;rod(m,'steel',(x+.085*cos(a),y,.085*sin(a)),(x,1.50,0),.0016,(.4,.36,.3),4)
        for k in range(8):a=.8*k+i;leaf(m,x+.02*cos(a),y-.01,.02*sin(a),a,g.uniform(.20,.30),.045,tuple(np.array(LF)*g.uniform(1,1.5)),g.uniform(.4,1.))
        for k in range(7):T(m,'jute',[(x+.05*cos(k),y-.07,.05*sin(k)),(x+.07*cos(k),y-.16,.06*sin(k)),(x+.06*cos(k+.4),y-.24-.05*g.rand(),.06*sin(k+.4))],.0022,4,(.62,.60,.50))
        P=[(.62,.16,.50),(.78,.70,.30),(.82,.78,.80)][i]
        for q in(0,1):
            b=1.2+3.0*q+i;pt=[(x+.30*t*cos(b),y+.26*sin(2.2*t),.30*t*sin(b)) for t in np.linspace(0,1,9)];T(m,'leafm',pt,.0028,5,(.20,.26,.10))
            for X,Y,Z in pt[3:]:
                f=g.uniform(-.4,.4)+pi/2
                for k in range(5):w=2*pi*k/5+pi/2;d=np.array([cos(w),sin(w)]);l=.026;c=np.array([X,Y,Z+.004]);V=np.array([c,c+(d[0]*l*.6-d[1]*l*.42,d[1]*l*.6+d[0]*l*.42,.003),c+(d[0]*l,d[1]*l,.006),c+(d[0]*l*.6+d[1]*l*.42,d[1]*l*.6-d[0]*l*.42,.003)]);m.add('petal',V,np.array([[0,2,1],[0,3,2]]),np.zeros((4,2)),np.tile(P,(4,1)),np.tile((0,0,1.),(4,1)));m.add('petal',V,np.array([[0,1,2],[0,2,3]]),np.zeros((4,2)),np.tile(P,(4,1)),np.tile((0,0,-1.),(4,1)))
                S(m,'petal',.007,(X,Y,Z+.008),(.80,.46,.08),1,7)
    return m
def natives():
    m=M();g=np.random.RandomState(12);bed(m,2.0,.95,.22,(.42,.34,.26));H=.18
    for i in range(60):S(m,'stone',g.uniform(.012,.028),(g.uniform(-.92,.92),H,g.uniform(-.40,.40)),(.46,.30,.20),.6,6)
    for c,x in((RD,-.72),((.72,.46,.06),-.28)):   # kangaroo paws: sword leaves, tall stems, furry flowers in a fan
        for k in range(26):a=g.uniform(0,2*pi);leaf(m,x+.04*cos(a),H,.05+.04*sin(a),a,g.uniform(.35,.55),.022,(.14,.26,.08),g.uniform(.8,1.4))
        for k in range(6):
            a=k*1.05;h=.80+.25*g.rand();X,Z=x+.16*cos(a),.05+.16*sin(a);T(m,'leafm',[(x,H,.05),(x+.07*cos(a),H+h*.5,.05+.07*sin(a)),(X,H+h,Z)],.005,6,tuple(np.array(c)*.6))
            for j in range(6):b=a-1+.4*j;T(m,'petal',[(X,H+h-.015*j,Z),(X+.035*cos(b),H+h+.03-.012*j,Z+.035*sin(b)),(X+.065*cos(b),H+h+.025-.012*j,Z+.065*sin(b))],.0085,6,c);leaf(m,X+.065*cos(b),H+h+.025-.012*j,Z+.065*sin(b),b,.022,.016,(.30,.38,.10),.2,'petal')
    x=.48   # grevillea: needle leaves, combs of curled flowers
    for k in range(9):a=.7*k;T(m,'oak',[(x,H,0),(x+.15*cos(a),H+.28,.12*sin(a)),(x+.34*cos(a),H+.40+.18*g.rand(),.27*sin(a))],.008,6,(.30,.22,.15))
    for k in range(330):a=g.uniform(0,2*pi);q=.36*g.rand()**.5;leaf(m,x+q*cos(a),H+.18+.46*g.rand()*(1-q),.75*q*sin(a),a+g.uniform(-1,1),.10,.010,(.15,.27,.13),g.uniform(-.1,1.1))
    for k in range(13):
        a=g.uniform(0,2*pi);q=.12+.22*g.rand();X,Y,Z=x+q*cos(a),H+.44+.18*g.rand(),.75*q*sin(a)
        for j in range(9):b=j*.7;t=j*.008;T(m,'petal',[(X,Y+t,Z),(X+.026*cos(b),Y+t+.012,Z+.026*sin(b)),(X+.034*cos(b),Y+t+.030,Z+.034*sin(b)),(X+.022*cos(b),Y+t+.038,Z+.022*sin(b))],.0024,4,(.72,.10,.12))
    return m
# ---- learning by making and looking
def astro():
    m=M();G=(.62,.42,.14);GD=(.46,.29,.09);R=.115;L(m,'walnut',[(0,0),(.085,0),(.088,.012),(.060,.022),(.024,.030),(.016,.05),(0,.05)],(0,0,0),(.22,.11,.06),28);T(m,'brass',[(0,.045,-.012),(0,.20,-.030),(0,.355,-.030),(0,.378,-.012),(0,.372,.0)],.0045,8,GD);o=M()
    cy(o,'brass',R,.008,(0,0,0),G,60,rx=pi/2);ring(o,'brass',R-.004,.0045,(0,0,.004),G,60,pi/2);ring(o,'brass',R-.018,.0014,(0,0,.0045),GD,60,pi/2)
    for i in range(72):a=2*pi*i/72;l=.012 if i%6==0 else .007;k=M();b_(k,'gloss',.0010,l,.0006,0,0,0,(.10,.06,.02),0);o.merge(k,((R-.012)*cos(a),(R-.012)*sin(a),.0052),0,1.,0,a-pi/2)
    for r,y in((.030,.028),(.046,.020),(.062,.010),(.080,-.002)):ring(o,'gloss',r,.0005,(0,y*.9,.0044),(.12,.07,.02),36,pi/2)
    z=.0085;ring(o,'brass',.086,.0022,(0,0,z),G,48,pi/2);ring(o,'brass',.052,.0026,(0,.030,z),G,44,pi/2);b_(o,'brass',.170,.0045,.0024,0,0,z,G,0);b_(o,'brass',.0045,.170,.0024,0,0,z,G,0)   # the pierced star net
    for a,r in((.4,.070),(.9,.052),(1.9,.072),(2.6,.060),(3.5,.074),(4.1,.050),(4.6,.070),(5.4,.064),(5.9,.046),(2.2,.040)):k=M();b_(k,'brass',.005,.022,.0022,0,0,0,G,0);S(k,'brass',.0042,(0,-.010,0),G,.8,8);o.merge(k,(r*cos(a),r*sin(a),z+.0012),0,1.,0,a+.8)
    b_(o,'brass',.010,.205,.0024,0,0,z+.0055,GD,.001);k=M();o2=o;S(o,'brass',.007,(0,0,z+.008),GD,.7,14);b_(o,'brass',.034,.026,.007,0,R+.010,0,G,.006);ring(o,'brass',.013,.0025,(0,R+.034,0),G,20,pi/2);m.merge(o,(0,.222,0),0,1.);return m
def stars():
    m=M();g=np.random.RandomState(14);y=.42
    for k in range(3):a=2.1*k+.5;T(m,'walnut',[(.17*cos(a),0,.17*sin(a)),(.10*cos(a),.12,.10*sin(a)),(.19*cos(a),.40,.19*sin(a)),(.232*cos(a),y,.232*sin(a))],.012,8,(.24,.12,.06))
    ring(m,'walnut',.232,.013,(0,y,0),(.24,.12,.06),48,0);S(m,'gloss',.185,(0,y,0),(.012,.028,.075),1,36);ring(m,'brass',.212,.0045,(0,y,0),BR,56,pi/2)
    ax=np.array((.40,.92,0));ax/=np.linalg.norm(ax);[S(m,'brass',.010,tuple(np.array((0,y,0))+ax*s*.200),BR,1,10) for s in(-1,1)]
    for i in range(170):
        v=g.normal(size=3);v/=np.linalg.norm(v);s=.0042 if i<16 else .0026 if i<60 else .0017;S(m,'gloss',s,tuple(np.array((0,y,0))+v*.1853),(.90,.86,.66),1,5)
    def gl(P):T(m,'gloss',[tuple(np.array((0,y,0))+np.array(p)/np.linalg.norm(p)*.1858) for p in P],.0006,4,(.62,.52,.26))
    u=np.cross(ax,(0,0,1.));u/=np.linalg.norm(u);v=np.cross(ax,u)
    for e in(0,.45,-.45):gl([ax*e+(u*cos(t)+v*sin(t))*(1-e*e)**.5 for t in np.linspace(0,2*pi,49)])
    e_=ax*.917+u*.398;w=np.cross(e_,v);gl([(w*cos(t)+v*sin(t)) for t in np.linspace(0,2*pi,49)])
    for c in((.7,.2,.6),(.1,.5,.8),(-.6,.1,.7),(.3,-.5,.75),(-.2,-.2,1)):
        c=np.array(c);q=[c+g.normal(size=3)*.16 for _ in range(5)];gl(q);[S(m,'gloss',.0036,tuple(np.array((0,y,0))+p/np.linalg.norm(p)*.1853),(.90,.86,.66),1,6) for p in q]
    return m
def zelkit():
    m=M();h=.42;w=.80;table(m,w,h,.60,(.34,.17,.09),l=.05);frame(m,w,.60,h,.018,.03,(.34,.17,.09));T=h+.0005;bx(m,'paint',w-.06,.003,.54,0,h-.001,0,(.20,.11,.07),0);p=.085
    CC=[(.03,.17,.12),(.04,.13,.30),(.62,.36,.05),(.42,.10,.05)]
    def poly(q,C,lift=0,rot=0,at=(0,0)):
        q=[(at[0]+x*cos(rot)-z*sin(rot),at[1]+x*sin(rot)+z*cos(rot)) for x,z in q];n=len(q);c=np.mean(q,0);A=sum(q[i][0]*q[(i+1)%n][1]-q[(i+1)%n][0]*q[i][1] for i in range(n));q=q if A<0 else q[::-1];y1=T+.002+lift+.008;V=np.array([(c[0],y1,c[1])]+[(x,y1,z) for x,z in q]);m.add('enamel',V,np.array([[0,1+i,1+(i+1)%n] for i in range(n)]),np.zeros((n+1,2)),np.tile(C,(n+1,1)),np.tile((0,1.,0),(n+1,1)))
        for i in range(n):
            a,b=np.array(q[i]),np.array(q[(i+1)%n]);d=b-a;N=np.array([-d[1],0,d[0]]);N/=np.linalg.norm(N);Q=np.array([(a[0],y1-.008,a[1]),(b[0],y1-.008,b[1]),(b[0],y1,b[1]),(a[0],y1,a[1])]);F=np.array([[0,1,2],[0,2,3]]);nn=np.cross(Q[1]-Q[0],Q[2]-Q[0]);F,N=(F,N if nn@N>0 else -N);m.add('enamel',Q,F,np.zeros((4,2)),np.tile(tuple(np.array(C)*.8),(4,1)),np.tile(nn/np.linalg.norm(nn),(4,1)))
    r=p/2*.975;st=[(r*(1 if i%2==0 else .7654)*cos(pi*i/8),r*(1 if i%2==0 else .7654)*sin(pi*i/8)) for i in range(16)]   # eight pointed stars and the crosses between them
    k_=p/2;e=k_*.7071;cr=[(k_*.975*x,k_*.975*z) for x,z in((0,-1),(.2929,-.2929),(1,0),(.2929,.2929),(0,1),(-.2929,.2929),(-1,0),(-.2929,-.2929))]
    for i in range(8):
        for j in range(5):
            x,z=(i-3.5)*p,(j-2)*p
            if i>5 and j>2 or i==7 and j>1:continue
            poly(st,CC[(i+j)%3],at=(x,z))
            if i<5+(j<2) and j<4:poly(cr,(.84,.80,.70),at=(x+p/2,z+p/2))
    for x,z,a,q,C in((.285,.10,.3,st,CC[3]),(.31,.19,1.1,cr,(.84,.80,.70)),(.21,.205,.5,st,CC[1])):poly(q,C,.0,a,(x,z))
    return m
def papy():
    m=M();h=.76;table(m,1.45,h,.70,(.52,.34,.18));T=h;g=np.random.RandomState(15);P=(.74,.63,.38)
    bx(m,'linen',.56,.004,.42,-.28,T,.05,(.82,.78,.68),0);n=11
    for i in range(n):bx(m,'canvas',.030,.0018,.32,-.28+(i-(n-1)/2)*.031,T+.004,.05,tuple(np.array(P)*g.uniform(.9,1.1)),0)
    for i in range(6):bx(m,'canvas',.35,.0018,.030,-.28,T+.0062,-.10+.05+i*.031-.0,tuple(np.array(P)*g.uniform(.85,1.05)),0)
    for i in range(3):bx(m,'canvas',.35,.0018,.028,-.24+.02*i,T+.0062,.17+.045*i,tuple(np.array(P)*g.uniform(.85,1.05)),0)
    bx(m,'oak',.34,.03,.28,.24,T,.14,OK);bx(m,'canvas',.29,.004,.23,.24,T+.03,.14,P,0);bx(m,'oak',.34,.03,.28,.24,T+.034,.14,OK);[S(m,'stone',.055,(.24+s*.08,T+.10,.14),(.44,.40,.35),.7,12) for s in(-1,1)]   # the press
    for i in range(9):o=M();cy(o,'leafm',.017,.62,(0,0,0),(.24,.34,.10),6);m.merge(o,(.28,T+.017+.030*(i//5),-.27+.036*(i%5)+.018*(i//5)),0,1.,0,pi/2)
    L(m,'terra',[(0,0),(.07,0),(.11,.06),(.12,.14),(.105,.14),(.095,.06),(0,.02)],(-.60,T,-.22),TC,24);disc(m,'water',.108,.003,-.60,T+.115,-.22,(.12,.24,.22),22)
    for i in range(3):o=M();cy(o,'canvas',.018+.003*i,.28,(0,0,0),P,16);m.merge(o,(-.36+.05*i,T+.021,-.26),0,1.,pi/2)
    o=M();cy(o,'oak',.016,.13,(0,0,.10),LW,12,rx=pi/2);cy(o,'oak',.040,.10,(0,0,0),OK,18);m.merge(o,(.58,T+.040,.18),.5,1.,0,pi/2)
    b_(m,'steel',.022,.002,.16,.60,T+.003,-.05,ST,0);b_(m,'oak',.024,.014,.10,.60,T+.007,.075,DW,.003);return m
def cordel():
    m=M();g=np.random.RandomState(16);z=.012;W=1.6;y=lambda x:-.05*(1-(2*x/W)**2)
    T(m,'jute',[(x,y(x)+.17,z) for x in np.linspace(-W/2,W/2,15)],.003,5,(.60,.46,.26));[cZ(m,'steel',.006,.03,s*W/2,.17,.015,ST,.006,8) for s in(-1,1)]
    PP=[(.80,.62,.36),(.72,.42,.40),(.46,.60,.62),(.82,.76,.56),(.62,.68,.42),(.78,.56,.24)]
    def box_(m_,w,h,x,yy,zz,C=BK,a=0):o=M();b_(o,'paint',w,h,.0006,0,0,0,C,0);m_.merge(o,(x,yy,zz),0,1.,0,a)
    def dsk(m_,r,x,yy,zz,C=BK,n=20):cy(m_,'paint',r,.0006,(x,yy,zz),C,n,rx=pi/2)
    def art(o,k,C):   # small prints as if cut in wood: sun and hills, bird, cactus, fish, boat, house
        q=.0032
        if k==0:dsk(o,.022,0,.012,q);[box_(o,.004,.016,.036*cos(a),.012+.036*sin(a),q,BK,a-pi/2) for a in np.arange(0,2*pi,pi/6)];[box_(o,.082,.004,0,-.034-.009*i,q) for i in range(3)]
        if k==1:dsk(o,.017,0,-.004,q);dsk(o,.009,.018,.016,q);box_(o,.014,.004,.032,.015,q);[box_(o,.034,.005,-.026,-.004+.008*i,q,BK,.35+.2*i) for i in range(3)];[box_(o,.0025,.018,s*.006,-.029,q) for s in(-1,1)];box_(o,.075,.004,0,-.040,q);dsk(o,.0025,.019,.018,q+.0006,C,8)
        if k==2:
            box_(o,.013,.080,0,-.006,q);[(box_(o,.022,.010,s*.014,-.010+.014*(s>0),q),box_(o,.010,.030,s*.024,.004+.014*(s>0),q)) for s in(-1,1)];box_(o,.082,.004,0,-.046,q);dsk(o,.008,.030,.040,q)
        if k==3:[dsk(o,.013-.002*i,.012-.011*i,0,q) for i in range(4)];box_(o,.020,.005,-.034,.008,q,BK,-.7);box_(o,.020,.005,-.034,-.008,q,BK,.7);dsk(o,.0025,.016,.004,q+.0006,C,8);[box_(o,.016,.003,(i-2)*.018,-.030+.004*(i%2),q) for i in range(5)];[box_(o,.016,.003,(i-2)*.018,.032+.004*(i%2),q) for i in range(5)]
        if k==4:box_(o,.060,.010,0,-.020,q);box_(o,.004,.062,-.004,.014,q);[box_(o,.040*(1-i/7),.0060,.016-.0020*i,-.006+.0076*i,q) for i in range(6)];[box_(o,.080,.003,0,-.032-.008*i,q) for i in range(2)]
        if k==5:box_(o,.050,.034,0,-.018,q);box_(o,.012,.022,.0,-.024,q+.0006,C);[box_(o,.062-.010*i,.006,0,.004+.0064*i,q) for i in range(5)];dsk(o,.007,.032,.036,q);box_(o,.082,.004,0,-.040,q)
    for i in range(9):
        x=-.66+.165*i;yy=y(x)+.17;C=PP[i%6];o=M();b_(o,'paint',.105,.155,.005,0,-.078,0,C,0);[b_(o,'paint',.100,.150,.0012,.001,-.079,-.0032-.0*k,IV,0) for k in(0,)];k=M();art(k,(i*5+1)%6,C);[box_(k,.095,.0022,0,s*.070,.0032) or box_(k,.0022,.142,s*.0475,0,.0032) for s in(-1,1)];o.merge(k,(0,-.078,0),0)
        b_(o,'oak',.007,.030,.012,0,.004,.004,LW,.001);m.merge(o,(x,yy,z+.004),0,1.,-.04,g.uniform(-.04,.04))
    return m
def strip():
    m=M();C=(.40,.24,.13);g=np.random.RandomState(17)   # a weaver's frame, a narrow band of cloth and a long warp held by a stone on a sledge
    for s in(-1,1):
        for z in(-.42,.42):bx(m,'oak',.055,1.25,.055,s*.36,0,z,C)
        bx(m,'oak',.045,.045,.90,s*.36,1.20,0,C);bx(m,'oak',.045,.045,.90,s*.36,.40,0,C)
    for z in(-.42,.42):bx(m,'oak',.78,.045,.045,0,1.205,z,C)
    bx(m,'oak',.72,.035,.26,0,.42,-.46,(.52,.33,.18));cX(m,'oak',.030,.66,0,.66,-.24,C,.030,14)
    Q=[(.05,.10,.26),IV,(.05,.10,.26),(.70,.44,.06),(.05,.10,.26),IV,(.05,.10,.26)];w=.11
    for i in range(7):b_(m,'cotton',w/7,.002,.42,(i-3)*w/7,.69,-.04,Q[i],0)
    for k in range(5):b_(m,'cotton',w,.0026,.012,0,.69,-.20+.07*k,(.70,.44,.06),0)
    for i in range(14):x=(i-6.5)*w/14;T(m,'cotton',[(x,.69,.17),(x,.66,.9),(x*.8,.30,1.75),(x*.5,.10,2.25)],.0013,4,Q[i//2])
    cX(m,'cotton',.048,w,0,.66,-.24,Q[0],.048,18)
    for z in(.20,.27):   # two heddles on a pulley
        b_(m,'oak',.16,.010,.010,0,.80,z,LW,0);b_(m,'oak',.16,.010,.010,0,.57,z,LW,0);[b_(m,'cotton',.0016,.23,.0016,(i-7)*.0095,.685,z,IV,0) for i in range(15)];rod(m,'jute',(0,.80,z),(0,1.02,.235),.002,(.6,.48,.28),4);rod(m,'jute',(0,.57,z),((z-.235)*3,.10,.0),.002,(.6,.48,.28),4);disc(m,'oak',.035,.012,(z-.235)*3,.09,0,OK,14)
    cX(m,'oak',.030,.022,0,1.045,.235,OK,.030,18);rod(m,'jute',(0,1.07,.235),(0,1.20,.235),.003,(.6,.48,.28),5);bx(m,'oak',.03,.03,.86,0,1.195,0,C)
    b_(m,'oak',.15,.075,.018,0,.70,.12,C,.004);o=M();L(o,'oak',[(0,-.09),(.010,-.07),(.016,0),(.010,.07),(0,.09)],(0,0,0),DW,12);m.merge(o,(.07,.705,.05),0,1.,0,pi/2)
    for s in(-1,1):bx(m,'oak',.04,.05,.42,s*.11,0,2.35,C)
    for z in(2.22,2.48):bx(m,'oak',.28,.03,.05,0,.05,z,C)
    S(m,'stone',.12,(0,.15,2.36),(.40,.36,.32),.65,14);[cy(m,'cotton',.035,.09,(.25+.0*i,.50,-.50+.10*i),Q[i],16) for i in range(2)];return m
def wirecar():
    m=M();W=(.42,.43,.45);R=.0022;t=lambda P,r=R,C=W:[rod(m,'steel',a,b,r,C,6) for a,b in zip(P,P[1:])]
    w,l=.085,.19;y=.055
    for s in(-1,1):t([(s*w,y,-l),(s*w,y,l),(s*w,y+.075,l),(s*w,y+.085,.06),(s*w*.86,y+.165,.02),(s*w*.86,y+.165,-l+.03),(s*w,y+.08,-l),(s*w,y,-l)]);t([(s*w,y+.085,.06),(s*w,y,.06)]);t([(s*w,y+.085,-.06),(s*w*.86,y+.165,-.07)]);t([(s*w,y+.08,-l),(s*w,y+.085,.06)])
    for p in((y,-l),(y,l),(y+.075,l),(y+.085,.06),(y+.08,-l),(y,.06),(y,-.06)):t([(-w,p[0],p[1]),(w,p[0],p[1])])
    for z in(.02,-l+.03,-.07):t([(-w*.86,y+.165,z),(w*.86,y+.165,z)])
    for i in(1,2,3):t([(-w+i*w/2,y,l),(-w+i*w/2,y+.075,l)])
    for z in(-.12,.13):
        t([(-w-.03,.040,z),(w+.03,.040,z)],.003);[t([(s*w*.6,.040,z),(s*w*.6,y,z)]) for s in(-1,1)]
        for s in(-1,1):cX(m,'steel',.040,.012,s*(w+.022),.040,z,[(.55,.05,.03),(.06,.20,.40)][z>0],.040,22);cX(m,'gloss',.041,.006,s*(w+.022),.040,z,(.03,.03,.03),.041,22);cX(m,'steel',.030,.014,s*(w+.022),.040,z,(.70,.68,.62),.030,20)
    P=[(0,y,.13),(0,y+.10,.10),(0,.55,-.42),(0,.80,-.66)];t(P,.0036);o=M();ring(o,'steel',.075,.0034,(0,0,0),(.60,.08,.04),26,0);[rod(o,'steel',(0,0,0),(.075*cos(a),0,.075*sin(a)),.0022,W,5) for a in(0,2.1,4.2)];m.merge(o,(0,.80,-.66),0,1.,-.8);rod(m,'oak',(.012,0,-.70),(.012,.80,-.665),.010,LW,8);return m
def still():
    m=M();K=(.60,.27,.13);[bx(m,'brick',.62,.40,.11,0,0,-.255,(.58,.36,.25)) or bx(m,'brick',.11,.40,.40,s*.255,0,0,(.58,.36,.25)) for s in(-1,1)];bx(m,'brick',.62,.12,.11,0,.28,.255,(.58,.36,.25));[bx(m,'brick',.15,.28,.11,s*.235,0,.255,(.58,.36,.25)) for s in(-1,1)];bx(m,'soil',.38,.03,.38,0,0,0,(.08,.07,.06),0)
    for i in range(4):o=M();cX(o,'oak',.026,.30,0,0,0,(.20,.13,.08),.026,8);m.merge(o,(0,.055+.03*(i%2),.03*i-.02),.5*i)
    L(m,'brass',[(0,.36),(.16,.36),(.235,.42),(.255,.58),(.21,.74),(.165,.78),(.175,.80),(.175,.815),(.15,.815),(0,.815)],(0,0,0),K,36);L(m,'brass',[(0,.812),(.150,.812),(.150,.84),(.12,.92),(.05,.965),(.022,.975),(.022,1.0),(0,1.0)],(0,0,0),K,32)
    T(m,'bamboo',[(.09,.93,0),(.30,1.02,0),(.55,.86,0),(.78,.50,0),(.80,.40,0)],.017,10,(.62,.46,.24));T(m,'linen',[(.05,.94,0),(.10,.945,0),(.13,.96,0)],.026,10,IV)
    L(m,'brass',[(0,.02),(.13,.02),(.15,.05),(.15,.16),(.07,.27),(.035,.34),(.04,.40),(.028,.40),(0,.38)],(.80,0,0),K,28);L(m,'stone',[(0,0),(.26,0),(.28,.03),(.28,.20),(.25,.20),(.25,.10),(0,.10)],(.80,0,0),(.52,.48,.42),32);ring(m,'water',.20,.049,(.80,.13,0),(.12,.26,.26),30,0)
    bowl(m,'rattan',.24,.17,-.62,0,.12,(.58,.42,.22),.012,28);g=np.random.RandomState(18)
    for i in range(150):a=g.uniform(0,2*pi);r=.20*g.rand()**.5;leaf(m,-.62+r*cos(a),.13+.05*(1-r/.2)+.03*g.rand(),.12+r*sin(a),g.uniform(0,6.28),.040,.034,tuple(np.array((.80,.30,.40))*g.uniform(.8,1.15)),g.uniform(-.2,.7),'petal')
    for k,(x,z) in enumerate(((-.50,-.30),(-.62,-.24),(-.74,-.30))):L(m,'clear',[(0,0),(.034,0),(.040,.02),(.040,.12),(.014,.17),(.014,.22),(0,.22)],(x,0,z),(.86,.72,.74),18);cy(m,'cork',.013,.03,(x,.225,z),(.55,.38,.22),10)
    return m
def dhow():
    m=M();h=.72;table(m,1.25,h,.55,(.46,.30,.17));T_=h;C=(.52,.30,.15);LH=.52;n=22   # a model on the bench: planks up one side first, the ribs go in after
    def P(t,v):   # t along (stern 0 .. bow 1), v up the side; half width and height
        b=.115*(sin(pi*min(1,max(0,t*.93+.05)))**.55);k=v**.55;return np.array(((t-.5)*2*LH+(.10*v if t>.5 else -.04*v)*(abs(t-.5)*2)**3,.020+.135*v+.06*v*(2*t-1)**2+.05*v*max(0,t-.7),b*k))
    for s in(-1,1):
        rows=6 if s<0 else 4
        for j in range(rows):
            for i in range(n):
                a,b,c,d=(P((i+q)/n,(j+r)/6*(.985 if r else 1)) for q,r in((0,0),(1,0),(1,1),(0,1)));Q=np.array([a,b,c,d]);Q[:,2]*=s
                Nn=np.cross(Q[1]-Q[0],Q[3]-Q[0]);l=np.linalg.norm(Nn)
                if l<1e-9:continue
                Nn=Nn/l;cc=tuple(np.array(C)*(.9+.14*((j*3+(i//8))%3)))
                for u in(1,-1):F=np.array([[0,1,2],[0,2,3]]);F=F if u>0 else F[:,::-1];m.add('oak',Q+(0,T_+.06,0)+Nn*u*.0022,F,Q[:,[0,1]]*3,np.tile(cc,(4,1)),np.tile(Nn*u,(4,1)))
    for t in np.arange(.14,.9,.09):T(m,'oak',[tuple(P(t,v)*np.array((1,1,s))+(0,T_+.062,-s*.006)) for s,v in[(-1,.92),(-1,.6),(-1,.3),(-1,.08),(1,.08),(1,.3),(1,.6)]],.0045,5,LW)
    T(m,'oak',[(-LH-.01,T_+.20,0),(-LH+.03,T_+.075,0),(0,T_+.068,0),(LH-.02,T_+.080,0),(LH+.09,T_+.27,0)],.009,8,DW);[bx(m,'oak',.05,.066,.16,x,T_,0,OK) for x in(-.28,.28)]
    cy(m,'oak',.007,.52,(.06,T_+.32,0),LW,10);T(m,'oak',[(-.30,T_+.30,0),(.05,T_+.52,0),(.34,T_+.74,0)],.006,8,LW);A_,B_,C_=np.array((-.29,T_+.305,.012)),np.array((.33,T_+.735,.012)),np.array((-.12,T_+.215,.075));q_=[(i,j) for i in range(7) for j in range(7-i)];V=np.array([A_*(1-(i+j)/6)+B_*i/6+C_*j/6+np.array((0,0,.05*sin(pi*min(1,(6-i-j)/6))*sin(pi*(i+.5*j)/6))) for i,j in q_]);D_={k:n_ for n_,k in enumerate(q_)};Fq=np.array([[D_[i,j],D_[i,j+1],D_[i+1,j]] for i in range(6) for j in range(6-i)]+[[D_[i+1,j],D_[i,j+1],D_[i+1,j+1]] for i in range(5) for j in range(5-i)]);nn=np.tile((0,0,1.),(len(V),1));m.add('canvas',V,Fq,V[:,:2]*3,np.tile(IV,(len(V),1)),nn);m.add('canvas',V-(0,0,.002),Fq[:,::-1],V[:,:2]*3,np.tile(IV,(len(V),1)),-nn)
    for i in range(4):bx(m,'oak',.34,.004,.022,.38,T_+.0045*i,.22-.004*i,tuple(np.array(C)*(1+.1*i)),0)
    o=M();cy(o,'oak',.012,.22,(0,0,.0),LW,10,rx=pi/2);b_(o,'steel',.07,.024,.030,0,0,-.10,(.2,.2,.21),.004);m.merge(o,(-.46,T_+.014,.17),1.2);o=M();cy(o,'oak',.011,.11,(0,0,0),LW,10,rx=pi/2);b_(o,'steel',.016,.005,.12,0,0,-.11,ST,.001);m.merge(o,(-.22,T_+.012,.21),.6);return m
_w='everyday game '
add12('World games','Play',[
 ('wr_car','Carrom board on a low stand','carrom india pakistan flick striker disks board game '+_w,carrom,_1),
 ('wr_go','Go board with two bowls of stones','go weiqi baduk goban china korea japan strategy board game '+_w,goban,_1),
 ('wr_tan','Tangram in a wooden tray','tangram china seven pieces puzzle geometry shapes learning '+_w,tangram,_1),
 ('wr_ken','Kendama','kendama japan ball and cup skill toy '+_w,kendama,_1),
 ('wr_yut','Yut sticks and playing mat','yut nori korea four sticks throw race board game '+_w,yut,_1),
 ('wr_bag','Tigers and goats board','bagh chal nepal himalaya strategy brass pieces board game '+_w,bagh,_1),
 ('wr_fan','Fanorona board','fanorona madagascar strategy board game pieces '+_w,fanor,_1),
 ('wr_owa','Oware board with seeds','oware ayo awale mancala ghana nigeria west africa seeds counting board game '+_w,oware,_wt),
 ('wr_sun','Sungka board with shells','sungka congkak dakon mancala philippines malaysia indonesia singapore shells counting '+_w,sungka,_wt),
 ('wr_oan','Ô ăn quan board with pebbles','o an quan vietnam mancala pebbles counting children '+_w,oanquan,_wt),
 ('wr_dom','Domino table with a game under way','dominoes double nine cuba havana caribbean tiles table '+_w,domino,_1),
 ('wr_mor','Nine men’s morris board','nine mens morris mill merels muhle europe board game '+_w,morris,_wt),
 ('wr_sjo','Sjoelbak, the long shuffleboard','sjoelen dutch shuffleboard netherlands disks slide family '+_w,sjoel,_1),
 ('wr_wir','Wire car with a long steering wheel','galimoto wire toy car malawi south africa handmade recycled '+_w,wirecar,_1),
 ('wr_tkb','Woven rattan ball','sepak takraw ball kick volleyball thailand malaysia southeast asia sport '+_w,takb,_1)])
add12('World games','Outdoor sports',[
 ('wr_tak','Takraw net with a rattan ball','sepak takraw kick volleyball thailand malaysia southeast asia court '+_w,takraw,_1),
 ('wr_sap','Frog table with brass disks','sapo rana argentina peru bolivia colombia andes toss coins frog mouth '+_w,sapo,_1),
 ('wr_ray','Rayuela box with steel disks','rayuela tejo chile throw disk clay string '+_w,rayuela,_1),
 ('wr_kub','Kubb set on the lawn','kubb sweden gotland wooden blocks king batons throw '+_w,kubb,_1),
 ('wr_gor','Gorodki square with bats','gorodki russia ukraine eastern europe skittles throw bat figures '+_w,gorod,_1),
 ('wr_pet','Pétanque set','petanque boules france provence steel balls gravel '+_w,petan,_1)])
add12('World garden','Outdoors',[
 ('wr_lof','Rooftop pigeon loft','pigeon loft tower cairo egypt birds roof wood ladder ',loft,_1),
 ('wr_ong','Terrace of storage jars','onggi jangdokdae korea soy sauce kimchi clay pots fermenting ',onggi,_1),
 ('wr_pot','Bed of island potatoes','chiloe chile potatoes vegetable bed garden harvest basket ',potato,_1),
 ('wr_mel','Melons hung in nets','uzbekistan central asia melon store winter harvest rack ',melon,_1),
 ('wr_mil','Bed of corn, beans and squash','milpa mexico maize vegetable garden together ',milpa,_1),
 ('wr_spi','Spice bed with a young clove tree','zanzibar spice garden ginger turmeric lemongrass chili clove kerala ',spice,_1),
 ('wr_yam','Yams on tall poles','yam nigeria ghana west africa mounds vines garden harvest ',yam,_1),
 ('wr_ros','Bed of roses for rosewater','damask rose persia iran bulgaria pink garden brick bed ',rosebed,_1),
 ('wr_nat','Kangaroo paws and grevillea','australia native garden dry red yellow flowers bed ',natives,_1),
 ('wr_stl','Copper still for rosewater','persia iran kashan rosewater distill golab roses copper kettle ',still,_1)])
add12('World garden','Plants',[
 ('wr_lot','Lotus in a glazed bowl','lotus water lily china vietnam india courtyard pond pot ',lotus,_1),
 ('wr_orc','Orchids in coconut shells','orchid thailand philippines singapore hanging rack flowers ',orchid,_1)])
_s='learning study science craft '
add12('World learning','Little things',[
 ('wr_aba','Suanpan, an abacus with seven beads a rod','abacus china suanpan counting math '+_s,lambda:abacus(2,5,13,(.20,.08,.05),(.30,.12,.06)),_1),
 ('wr_sor','Soroban, an abacus with five beads a rod','abacus japan soroban counting math '+_s,lambda:abacus(1,4,17,(.045,.03,.025),(.46,.26,.13)),_1),
 ('wr_ast','Brass astrolabe on a stand','astrolabe stars time sun cordoba toledo cairo isfahan samarkand astronomy '+_s,astro,_1),
 ('wr_str','Star globe on three legs','celestial globe constellations night sky astronomy '+_s,stars,_1)])
add12('World learning','Workshop',[
 ('wr_zel','Tile puzzle table of stars and crosses','zellige morocco fez geometry mosaic puzzle pattern '+_s,zelkit,_1),
 ('wr_pap','Table for making papyrus','papyrus egypt nile paper strips press '+_s,papy,_1),
 ('wr_dho','Model dhow on the bench','dhow boat building zanzibar lamu oman gulf planks model ship '+_s,dhow,_1),
 ('wr_loo','Narrow strip loom','loom weaving west africa ghana nigeria mali burkina faso strips cotton cloth '+_s,strip,_1)])
add12('World learning','Wall art',[('wr_cor','Printed booklets on a string','cordel brazil northeast woodcut chapbooks poems reading '+_s,cordel,_1)],'w')
KIT2+=KIT12[K136:]
