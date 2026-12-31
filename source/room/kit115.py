"""Small boats that can be taken out on the river and the sea: rowing boat, skiff, sailing dinghy, pedal boat, varnished runabout, electric launch with an awning, long black Venetian boat, Dutch sloop, water scooter. Bow toward +Z, keel at y=0. Our own designs, no brands."""
from math import pi,sin,cos
K115=len(KIT12);_h='boat water river sea lake ride '
OK_=(.80,.52,.30);OKL=(.93,.74,.50);MH=(.52,.215,.095);SEAM=(.93,.86,.70);W_=(.95,.95,.93);DK=(.055,.058,.064);SS=(.80,.81,.82);CR=(.92,.86,.72);RB=(.10,.10,.105);JU=(.86,.76,.56)
def rod(m,mat,a,b,r,C=(1,1,1),n=8):T(m,mat,[a,tuple((np.array(a,float)+b)/2),b],r,n,C)
def box_(m,mat,w,h,d,x,y,z,C=(1,1,1)):pb9(m,mat,w,h,d,x,y,z,C,under=True)
def surf(m,mat,G,C,flip=False,n=None):   # a smooth sheet through a grid of points [i][j]
    G=np.asarray(G,float);a,b=G.shape[:2];P=G.reshape(-1,3);F=[]
    for i in range(a-1):
        for j in range(b-1):k=i*b+j;F+=[[k,k+1,k+b],[k+1,k+b+1,k+b]]
    F=np.array(F);F=F[:,::-1] if flip else F;v=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P);[np.add.at(N,F[:,j],v) for j in range(3)];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
    u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G.mean(1),axis=0),axis=1))];w=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G.mean(0),axis=0),axis=1))]
    U=np.stack([np.repeat(u,b),np.tile(w,a)],1);C=np.asarray(C,float);m.add(mat,P,F,U,C if C.ndim==1 else np.repeat(C,b,0) if len(C)==a else C,N)
class Hull:   # L long; b half the width, s the height of the rim, k the keel, along t from stern (0) to bow (1); p how flat the bottom is
    def __init__(o,L,b,s,k,p=1.6,q=1.,th=.022,rake=0.,trans=0.):o.L,o.b,o.s,o.k,o.p,o.q,o.th,o.rk,o.tr=L,b,s,k,p,q,th,rake,trans
    def z(o,t,a=1.):return (t-.5)*o.L-o.rk*(1-a)*max(0,(t-.7)/.3)**2+o.tr*(1-a)*max(0,(.25-t)/.25)**2
    def at(o,t,a,i=0.):   # a: 0 at the keel, 1 at the rim; i: moved inward
        b=max(.012,o.b(t)-i);k=o.k(t)+i;return (b*sin(a*pi/2)**(1/o.p) if a>0 else 0.,k+(o.s(t)-k)*a**(o.p*o.q),o.z(t,a))
    def grid(o,i,n,A,s=1,t0=0.,t1=1.):return [[(s*x,y,z) for x,y,z in(o.at(t,a,i) for a in A)] for t in np.linspace(t0,t1,n)]
    def skin(o,m,out,inn,C,Ci,n=26,na=9,strakes=0,two=None):
        A=np.linspace(0,1,na);A2=[-a for a in A[::-1][:-1]]+list(A)
        g=lambda i,A_:[[(np.sign(a)*x,y,z) for a in A_ for x,y,z in(o.at(t,abs(a),i),)] for t in np.linspace(0,1,n)]
        if strakes:   # planks that lap over each other
            e=np.linspace(0,1,strakes+1)
            for j in range(strakes):
                for s in(-1,1):
                    c=two[1] if two and j>=strakes-two[0] else C;G=[[(s*(x+d),y,z) for a,d in((e[j]-.012*(j>0),.014),((e[j]+e[j+1])/2,.007),(e[j+1],0.)) for x,y,z in(o.at(t,max(0,a)),)] for t in np.linspace(0,1,n)];surf(m,out,G,c,s<0)
                    if j:surf(m,out,[[(s*(x+d),y,z) for d in(0.,.014) for x,y,z in(o.at(t,e[j]-.012),)] for t in np.linspace(0,1,n)],tuple(np.array(c)*.55),s<0)
        elif two:
            k=na-two[0];surf(m,out,g(0,A2[na-k:na+k-1]),C);[surf(m,out,[[(s*x,y,z) for x,y,z in(o.at(t,a) for a in A[k-1:])] for t in np.linspace(0,1,n)],two[1],s<0) for s in(-1,1)]
        else:surf(m,out,g(0,A2),C)
        surf(m,inn,g(o.th,A2),Ci,True)
        for s in(-1,1):surf(m,out,[[(s*x,y+.001,z) for x,y,z in(o.at(t,1,i) for i in(0.,o.th))] for t in np.linspace(0,1,n)],C,s<0)
    def stern(o,m,mat,C,th=.03,na=9,top=None):   # a flat board across the back
        A=np.linspace(0,1,na);pr=[(x,min(y,top or 9)) for x,y,_ in(o.at(0,a) for a in A)];L2=[(-x,y) for x,y in pr[::-1]]+pr[1:]
        for z,f in((o.z(0,1)-.006,False),(o.z(0,1)+th,True)):
            P=[(x,y,z+o.tr*(1-min(1,max(0,(y-o.k(0))/(o.s(0)-o.k(0)))))*.0) for x,y in L2]+[(0,max(y for _,y in L2),z)];n=len(L2);F=[[i,i+1,n] for i in range(n-1)];F=np.array(F);v=np.cross(np.subtract(P[1],P[0]),np.subtract(P[n],P[0]));F=F[:,::-1] if (v[2]>0)!=f else F
            m.add(mat,np.array(P),F,np.array(P)[:,:2],C,np.tile((0,0,1. if f else -1.),(len(P),1)))
        m_=o.at(0,1);box_(m,mat,2*m_[0],.03,th+.006,0,m_[1],o.z(0,1)+th/2-.003,C)
    def rim(o,m,mat,r,C,n=26,out=.008,up=.004,sy=1.,t0=0.,t1=1.):
        for s in(-1,1):T(m,mat,[(s*(o.b(t)+out),o.s(t)+up,o.z(t)) for t in np.linspace(t0,t1,n)],r,6,C)
    def rib(o,m,mat,t,r,C,a1=1.):
        A=np.linspace(-a1,a1,13);T(m,mat,[(np.sign(a)*x,y,z) for a in A for x,y,z in(o.at(t,abs(a),o.th+r*.5),)],r,5,C)
    def wide(o,t,y,i=None):   # half the width inside at a height
        i=o.th if i is None else i;b=max(.012,o.b(t)-i);k=o.k(t)+i;a=min(1,max(0,(y-k)/(o.s(t)-k)))**(1/(o.p*o.q));return b*sin(a*pi/2)**(1/o.p) if a>0 else 0.
    def floor(o,m,mat,y,t0,t1,C,n=5,planks=True,k=14):   # boards lengthwise on the bottom; n boards
        for j in range(n):
            q=[]
            for t in np.linspace(t0,t1,k):w=o.wide(t,y)*.97;q.append([(w*(2*(j+.03)/n-1),y,o.z(t)),(w*(2*(j+.97)/n-1),y,o.z(t))])
            surf(m,mat,q,tuple(np.array(C)*(.93+.07*((j*7)%3)/2)),True)
        surf(m,mat,[[(s*o.wide(t,y)*.985,y-.004,o.z(t)) for s in(-1,1)] for t in np.linspace(t0,t1,k)],tuple(np.array(C)*.25),True)
    def deck(o,m,mat,t0,t1,C,n=6,drop=0.,seam=None,k=10,crown=.02,hole=None):   # the covered part, in narrow planks with light seams
        T_=np.linspace(t0,t1,k)
        pt=lambda t,u:(u*(o.b(t)-.004),o.s(t)-drop+crown*(1-u*u),o.z(t))
        for j in range(n):surf(m,mat,[[pt(t,2*(j+.0)/n-1),pt(t,2*(j+.5)/n-1),pt(t,2*(j+1)/n-1)] for t in T_],tuple(np.array(C)*(.94+.06*((j*5)%3)/2)),True)
        if seam:
            for j in range(1,n):surf(m,mat,[[tuple(np.array(pt(t,2*j/n-1))+(dx,.0025,0)) for dx in(-.004,.004)] for t in T_],seam,True)
def oar_(m,mat,L_,C,Cb,at,ry):   # handle at -.65 (local x), blade at the far end, turned to lie at at
    o=M();cX(o,mat,.019,L_-.42,(L_-.42)/2-.68,0,0,C,n=9);cX(o,mat,.015,.14,-.74,0,0,tuple(np.array(C)*.7),n=8);cX(o,mat,.024,.16,0,0,0,DK,n=9)
    x0=L_-1.10;surf(o,mat,[[(x0+.46*t,s*(.02+.058*sin(min(1,t*1.5)*pi/2)),.006) for s in(-1,1)] for t in np.linspace(0,1,7)],Cb);surf(o,mat,[[(x0+.46*t,s*(.02+.058*sin(min(1,t*1.5)*pi/2)),-.006) for s in(-1,1)] for t in np.linspace(0,1,7)],Cb,True);cX(o,mat,.012,.40,x0+.20,0,0,C,n=7)
    m.merge(o,at,ry=ry)
def motor(m,z,y,C=DK,s=1.,till=True):   # outboard: cowl, leg, propeller, tiller arm; bolted to the board at z
    b0(m,'gloss',.24*s,.27*s,.36*s,0,y+.34*s,z-.16*s,C,r=.075*s);b0(m,'gloss',.245*s,.03*s,.365*s,0,y+.24*s,z-.16*s,W_,r=.012);b0(m,'black',.14*s,.44*s,.17*s,0,y,z-.15*s,DK,r=.03);b0(m,'black',.05*s,.30*s,.15*s,0,y-.32*s,z-.16*s,DK,r=.02);b0(m,'black',.24*s,.012,.20*s,0,y-.22*s,z-.19*s,DK,r=.004)
    cZ(m,'black',.038*s,.20*s,0,y-.40*s,z-.26*s,DK,n=12);[pb9(m,'black',.055*s,.13*s,.012,.055*s*cos(a),y-.40*s+.055*s*sin(a),z-.27*s,(.12,.12,.13),under=True) for a in(.5,2.6,4.7)];box_(m,'steel',.17*s,.16*s,.05,0,y+.10*s,z-.03,SS)
    if till:rod(m,'black',(0,y+.24*s,z+.02),(.05,y+.29*s,z+.46),.017,DK);cZ(m,'black',.023,.13,.05,y+.29*s,z+.42,RB,n=10)
def cleat(m,x,y,z,ry=0):o=M();cZ(o,'chrome' if 0 else 'steel',.009,.15,0,.035,-.075,SS,n=8);[cY(o,'steel',.009,.035,0,0,q,SS,n=8) for q in(-.03,.03)];m.merge(o,(x,y,z),ry=ry)
def rope(m,x,y,z,r=.13,k=3):[ring(m,'jute',r-.024*i,.011,(x,y+.011,z),JU,n=26,q=5) for i in range(k)]
def fender(m,x,y,z,C=W_):L(m,'gloss',[(0,0),(.045,.012),(.065,.05),(.065,.26),(.045,.30),(.018,.32),(0,.33)],(x,y,z),C,n=14);rod(m,'cotton',(x,y+.32,z),(x*.985,y+.50,z),.006,(.9,.9,.86),5)
# ---------- a clinker rowing boat, with a pair of oars lying across the seats
def btrow():
    m=M();H=Hull(4.1,lambda t:.70*(sin(pi*min(1,.30+.36*t/.55))**.9 if t<.55 else max(0,1-((t-.55)/.45)**2.6)**.85*sin(pi*.66)**.9/1.0),lambda t:.50+.20*(2*t-.86)**2*1.25,lambda t:.0+.10*max(0,(t-.72)/.28)**2+.05*max(0,(.18-t)/.18)**2,p=1.55,th=.018,rake=.16)
    H.skin(m,'gloss','oak',W_,OKL,strakes=6,n=28,two=(1,OK_));H.stern(m,'oak',OK_,.028);H.rim(m,'oak',.022,OK_,n=28)
    for t in np.arange(.09,.95,.082):H.rib(m,'oak',t,.011,OK_)
    H.floor(m,'oak',.165,.06,.86,OKL,n=6)
    for t,d in((.13,.30),(.42,.24),(.70,.22)):w=H.wide(t,.36);b0(m,'oak',2*w-.01,.026,d,0,.36,H.z(t),OK_,r=.006);[box_(m,'oak',.03,.16,.03,s*(H.wide(t,.19)-.04),.27,H.z(t),OK_) for s in(-1,1)]
    T(m,'oak',[(0,.02,H.z(1)-.17),(0,.18,H.z(1)-.045),(0,.45,H.z(1)+.012),(0,H.s(1)+.05,H.z(1)+.02)],.030,7,OK_)
    for s in(-1,1):x=H.b(.42);box_(m,'oak',.05,.035,.24,s*(x+.002),H.s(.42)+.022,H.z(.36),OK_);T(m,'brass',[(s*x+.035,H.s(.4)+.12,H.z(.36)),(s*x+.03,H.s(.4)+.065,H.z(.36)),(s*x,H.s(.4)+.045,H.z(.36)),(s*x-.03,H.s(.4)+.065,H.z(.36)),(s*x-.035,H.s(.4)+.12,H.z(.36))],.009,6);oar_(m,'pine',2.55,(1.02,.92,.74),W_,(s*.26,.40,-.12),-pi/2)
    ring(m,'brass',.035,.007,(0,H.s(1)-.02,H.z(1)+.055),n=16,rx=pi/2,q=5);rope(m,0,.18,H.z(.83),.12);return m
# ---------- a flat fishing skiff with a small motor
def btskf():
    m=M();H=Hull(4.5,lambda t:.78*(.93+.07*t/.4 if t<.4 else max(0,1-((t-.4)/.6)**2.7)**.8),lambda t:.52+.16*max(0,t-.35)**1.5*1.6,lambda t:.0+.26*max(0,(t-.70)/.30)**2,p=3.6,q=.8,th=.024,rake=.24)
    H.skin(m,'gloss','gloss',W_,(.86,.87,.85),n=24,two=(2,(.93,.93,.91)));H.stern(m,'gloss',W_,.05);H.rim(m,'black',.021,RB,n=24)
    H.floor(m,'cotton',.150,.03,.86,(.56,.58,.58),n=3)
    for t,d,h in((.10,.36,.34),(.40,.34,.36),(.70,.34,.38)):w=H.wide(t,h-.05);box_(m,'gloss',2*w-.004,h-.16,d,0,(h+.16)/2-.01,H.z(t),(.88,.89,.87));b0(m,'leather',2*w-.10,.05,d-.05,0,h+.012,H.z(t),(.30,.36,.42),r=.016)
    H.deck(m,'gloss',.86,.995,(.90,.91,.89),n=2,k=6,crown=.012);motor(m,H.z(0)-.01,.52,DK,1.05);cleat(m,0,H.s(.94)+.012,H.z(.93));[cleat(m,s*(H.b(.08)-.02),H.s(.08)+.02,H.z(.08)) for s in(-1,1)]
    b0(m,'cloth' if 0 else 'gloss',.40,.24,.26,0,.285,H.z(.55),(.72,.20,.14),r=.02);b0(m,'gloss',.42,.05,.28,0,.42,H.z(.55),W_,r=.016);T(m,'black',[(-.16,.40,H.z(.55)+.14),(-.16,.34,H.z(.55)+.17),(.16,.34,H.z(.55)+.17),(.16,.40,H.z(.55)+.14)],.008,5,DK)
    for i,x in enumerate((-.60,-.55)):rod(m,'black',(x,.50,H.z(.12)),(x+.05,.62,H.z(.60)),.006,(.10,.12,.12),5);cX(m,'steel',.030,.04,x+.02,.47,H.z(.17),SS,n=10)
    return m
# ---------- a small sailing dinghy
def btdng():
    m=M();H=Hull(3.9,lambda t:.76*(.80+.20*sin(pi/2*t/.45) if t<.45 else max(0,1-((t-.45)/.55)**2.4)**.85),lambda t:.46+.14*max(0,t-.4)**1.4*2,lambda t:.0+.16*max(0,(t-.66)/.34)**2+.05*max(0,(.25-t)/.25),p=2.1,th=.020,rake=.22)
    H.skin(m,'gloss','gloss',W_,(.90,.91,.89),n=26);H.stern(m,'gloss',W_,.04);H.rim(m,'oak',.020,OK_,n=26);H.floor(m,'gloss',.155,.03,.66,(.84,.86,.85),n=1)
    H.deck(m,'gloss',.64,.997,W_,n=2,k=8,crown=.03);w=H.b(.64);box_(m,'gloss',2*w-.05,.30,.03,0,.32,H.z(.64),(.90,.91,.89));T(m,'oak',[(s*(w-.01)*u,H.s(.64)+.035-.02*abs(u),H.z(.64)-.02) for s in(1,) for u in np.linspace(-1,1,7)],.018,6,OK_)
    for s in(-1,1):   # benches along the sides
        surf(m,'gloss',[[(s*(H.wide(t,.34)-.002),.34,H.z(t)),(s*(H.wide(t,.34)-.26),.34,H.z(t))] for t in np.linspace(.03,.64,10)],W_,s<0);surf(m,'gloss',[[(s*(H.wide(t,.34)-.26),.34,H.z(t)),(s*(H.wide(t,.34)-.26),.155,H.z(t))] for t in np.linspace(.03,.64,10)],(.84,.85,.84),s<0)
    box_(m,'oak',.06,.26,.86,0,.28,H.z(.46),OK_);zm=H.z(.665);cY(m,'alu',.030,4.75,0,.46,zm,(.82,.83,.84),r2=.022,n=12);rod(m,'alu',(0,1.02,zm-.03),(0,.96,zm-2.02),.021,(.82,.83,.84),9)
    top=np.array((0,5.12,zm-.045));tk=np.array((0,1.10,zm-.05));cl=np.array((0,1.05,zm-1.98));G=[]   # the big sail, full of wind
    for v in np.linspace(0,1,15):
        a=tk+(top-tk)*v;b_=cl+(top-cl)*v;b_[2]-=.30*sin(v*pi)*(1-v*.35);G.append([tuple(a+(b_-a)*u+np.array((.20*sin(pi*u**.75)*(1-v*.72)*min(1,.35+v*3),0,0))) for u in np.linspace(0,1,9)])
    C=[W_]*15;C[5]=C[6]=(.86,.30,.22);C[7]=(.95,.76,.35);surf(m,'cotton',G,np.array(C));surf(m,'cotton',(np.array(G)+(.003,0,0)).tolist(),np.array(C),True)
    ja,jt,jc=np.array((0,.66,H.z(.985))),np.array((0,3.95,zm+.04)),np.array((.22,.90,zm-.25));G=[]
    for v in np.linspace(0,1,11):a=ja+(jt-ja)*v;b_=jc+(jt-jc)*v;G.append([tuple(a+(b_-a)*u+np.array((.12*sin(pi*u)*(1-v*.6),0,0))) for u in np.linspace(0,1,6)])
    surf(m,'cotton',G,W_);surf(m,'cotton',(np.array(G)+(.003,0,0)).tolist(),W_,True)
    rod(m,'steel',(0,.62,H.z(.99)),(0,4.0,zm+.035),.0035,SS,4);[rod(m,'steel',(s*(H.b(.60)-.01),H.s(.6),H.z(.60)),(0,4.0,zm),.0035,SS,4) for s in(-1,1)];T(m,'cotton',[(0,.97,zm-1.7),(.02,.62,H.z(.18)),(0,.36,H.z(.30))],.006,5,(.2,.35,.6),k=3)
    zr=H.z(0);box_(m,'oak',.03,.62,.20,0,.30,zr-.14,OK_);box_(m,'oak',.035,.30,.10,0,.60,zr-.08,OK_);rod(m,'oak',(0,.68,zr-.06),(.06,.74,zr+.86),.016,OKL);T(m,'cotton',[(.30,.36,H.z(.35)),(.42,.36,H.z(.42)),(.30,.36,H.z(.46)),(.36,.365,H.z(.36))],.006,5,(.75,.18,.14),k=4);return m
# ---------- a pedal boat for two
def btped():
    m=M()
    for s in(-1,1):   # floats
        H=Hull(2.75,lambda t:.27*max(0,1-abs(2*t-.92)**3.2)**.7,lambda t:.36+.10*max(0,t-.55)**1.5*2,lambda t:.0+.20*max(0,(t-.72)/.28)**2+.10*max(0,(.14-t)/.14)**2,p=2.6,th=.01,rake=.12);o=M();H.skin(o,'gloss','gloss',W_,W_,n=22,na=7);H.deck(o,'gloss',.02,.985,W_,n=2,k=14,crown=.03);H.rim(o,'black',.016,RB,n=22);m.merge(o,(s*.55,0,0))
    b0(m,'gloss',.86,.07,1.95,0,.30,-.10,(.92,.92,.90),r=.03);box_(m,'cotton',.70,.006,.60,0,.340,.42,(.35,.37,.38))
    for s in(-1,1):   # two bucket seats and the pedals before them
        o=M();b0(o,'gloss',.46,.12,.46,0,.12,0,W_,r=.05);b0(o,'leather',.38,.045,.38,0,.185,.01,(.92,.88,.80),r=.02);b=M();b0(b,'gloss',.46,.52,.09,0,.26,0,W_,r=.04);b0(b,'leather',.36,.40,.04,0,.27,.045,(.92,.88,.80),r=.018);o.merge(b,(0,.13,-.21),rx=-.22);m.merge(o,(s*.32,.33,-.42))
        cX(m,'steel',.013,.34,s*.32,.47,.60,SS,n=8);[(rod(m,'steel',(s*.32+q*.09,.47,.60),(s*.32+q*.09,.47+q*.12,.60+q*.05),.010,SS,6),b0(m,'black',.10,.025,.08,s*.32+q*.13,.47+q*.12,.60+q*.05,RB,r=.006)) for q in(-1,1)];rod(m,'steel',(s*.32,.34,.60),(s*.32,.47,.60),.016,SS)
    rod(m,'steel',(0,.33,-.08),(0,.74,-.02),.014,SS);cX(m,'black',.017,.16,0,.745,-.018,RB,n=10)
    for a in np.linspace(0,2*pi,9)[:-1]:box_(m,'gloss',.42,.22,.012,0,.26+.19*sin(a),-1.02+.19*cos(a),(.80,.82,.82)) if 0 else None
    b0(m,'gloss',.50,.34,.62,0,.44,-1.02,W_,r=.14);T(m,'steel',[(-.62,.42,-1.18),(-.62,1.28,-1.10),(0,1.36,-1.09),(.62,1.28,-1.10),(.62,.42,-1.18)],.015,7,SS,k=5);[rod(m,'steel',(s*.62,.44,.55),(s*.62,1.24,.26),.013,SS) for s in(-1,1)];rod(m,'steel',(-.62,1.24,.26),(.62,1.24,.26),.013,SS)
    G=[[(x,1.375-.115*(x/.66)**2-.10*max(0,(z+1.10)/1.36)**2,z) for x in np.linspace(-.68,.68,17)] for z in np.linspace(-1.20,.34,9)];C=np.array([[W_ if (j//2)%2 else (.35,.62,.74) for j in range(17)] for _ in range(9)],float).reshape(-1,3);surf(m,'canvas',G,C,True);surf(m,'canvas',(np.array(G)-(0,.004,0)).tolist(),C*.9);return m
# ---------- a varnished mahogany runabout
def btlau():
    m=M();b=lambda t:.94*(.80+.20*sin(pi/2*min(1,t/.40)) if t<.40 else max(0,1-((t-.40)/.60)**2.5)**.78);H=Hull(6.3,b,lambda t:.80-.07*sin(pi*min(1,t*1.1))+.20*max(0,t-.45)**1.5*1.5,lambda t:.0+.42*max(0,(t-.62)/.38)**2.1,p=2.5,q=.9,th=.03,rake=.50)
    H.skin(m,'oak','oak',MH,tuple(np.array(MH)*.8),n=34,na=11,two=(5,tuple(np.array(MH)*1.12)));H.stern(m,'oak',tuple(np.array(MH)*1.05),.05);H.rim(m,'steel',.013,SS,n=34,out=.012,up=-.012)
    # below the water painted, with a pale line above it
    for s in(-1,1):surf(m,'gloss',[[(s*(x+.004),y-.001*0,z) for a in np.linspace(.02,.44,5) for x,y,z in(H.at(t,a),)] for t in np.linspace(0,1,30)],(.42,.10,.07),s<0);surf(m,'gloss',[[(s*(x+.005),y,z) for a in(.44,.475) for x,y,z in(H.at(t,a),)] for t in np.linspace(0,1,30)],W_,s<0)
    ck=((.15,.345),(.40,.60))   # the two cockpits
    for t0,t1 in((.0,.15),(.345,.40),(.60,.992)):H.deck(m,'oak',t0,t1,MH,n=14,k=5 if t1-t0<.3 else 12,seam=SEAM,crown=.045)
    for t0,t1 in ck:
        k_=8;Tn=np.linspace(t0,t1,k_);iw=.80
        for s in(-1,1):surf(m,'oak',[[(s*u*(H.b(t)-.004),H.s(t)+.045*(1-u*u),H.z(t)) for u in(iw,.90,1.)] for t in Tn],tuple(np.array(MH)*.96),s>0);surf(m,'leather',[[(s*iw*H.b(t),H.s(t)+.045*(1-iw**2),H.z(t)),(s*iw*H.b(t)*.96,.27,H.z(t))] for t in Tn],CR,s<0);T(m,'leather',[(s*iw*H.b(t),H.s(t)+.045*(1-iw**2)+.006,H.z(t)) for t in Tn],.018,6,CR)
        for t in(t0,t1):
            w=iw*H.b(t);yt=H.s(t)+.02;f=t==t0;surf(m,'oak',[[(x,yt+.02,H.z(t)),(x,.26,H.z(t))] for x in np.linspace(-w,w,5)],tuple(np.array(MH)*.9),not f);T(m,'leather',[(x,H.s(t)+.05-.018*(x/w)**2,H.z(t)) for x in np.linspace(-w,w,7)],.018,6,CR)
        surf(m,'cotton',[[(s*iw*H.b(t)*.97,.275,H.z(t)) for s in(-1,1)] for t in Tn],(.40,.12,.10),True)
        zs=H.z(t0)+.34;w=iw*H.b(t0+.05)*2-.05;BW(m,'leather',w,.16,.50,(0,.40,zs),CR,r=.05,puff=.012,seg=.12);o=M();BW(o,'leather',w,.44,.13,(0,.22,0),CR,r=.05,puff=.012,seg=.12);[cY(o,'leather',.004,.40,x,.02,.070,(.62,.55,.42),n=5) for x in np.arange(-w/2+.14,w/2-.1,.14)];m.merge(o,(0,.44,zs-.26),rx=-.20)
    # dash, wheel, windshield, horn, cleats, light, flag staff
    zd=H.z(.60);box_(m,'oak',1.30,.20,.03,0,.74,zd-.05,tuple(np.array(MH)*1.25));[(cZ(m,'steel',.052,.014,x,.75,zd-.078,SS,n=18),cZ(m,'black',.043,.004,x,.75,zd-.083,DK,n=18)) for x in(-.02,.13,.28)]
    o=M();ring(o,'gloss',.175,.013,(0,0,0),CR,n=30,q=6,rx=pi/2);[rod(o,'steel',(0,0,0),(.17*cos(a),.17*sin(a),0),.008,SS,6) for a in(.52,2.62,4.71)];S(o,'steel',.035,(0,0,.01),SS,n=12);m.merge(o,(-.38,.80,zd-.27),rx=-.42);rod(m,'steel',(-.38,.80,zd-.27),(-.38,.72,zd-.05),.014,SS)
    zw=H.z(.635);y0=H.s(.62)+.04
    for s in(-1,1):
        q=[(0,y0+.02,zw+.16),(s*.70,y0-.02,zw-.10)];tp=[(0,y0+.30,zw+.03),(s*.64,y0+.25,zw-.21)];surf(m,'clear',[[q[0],tp[0]],[q[1],tp[1]]],(1,1,1));rod(m,'steel',tp[0],tp[1],.010,SS,6);rod(m,'steel',q[0],q[1],.009,SS,6);rod(m,'steel',q[1],tp[1],.010,SS,6)
    rod(m,'steel',(0,y0+.02,zw+.16),(0,y0+.30,zw+.03),.010,SS,6);cleat(m,0,H.s(.93)+.045,H.z(.92));[cleat(m,s*(H.b(.05)-.10),H.s(.05)+.03,H.z(.05)) for s in(-1,1)];L(m,'steel',[(0,0),(.05,0),(.045,.05),(.02,.075),(0,.08)],(0,H.s(.86)+.045,H.z(.85)),SS,n=16,sm=2);S(m,'glow',.018,(0,H.s(.86)+.10,H.z(.87)),(.7,1.,.75),n=8)
    rod(m,'steel',(0,H.s(0)+.04,H.z(.012)),(0,H.s(0)+.62,H.z(0)-.10),.009,SS,6);S(m,'glow',.022,(0,H.s(0)+.64,H.z(0)-.10),(1.,.96,.86),n=8);return m
# ---------- an electric picnic launch under a striped awning
def btcan():
    m=M();H=Hull(5.6,lambda t:.88*max(0,1-abs(2*t-.94)**3.0)**.62,lambda t:.68+.16*(2*t-.9)**2,lambda t:.0+.30*max(0,(t-.76)/.24)**2+.26*max(0,(.20-t)/.20)**2,p=2.0,th=.028,rake=.16,trans=.10)
    H.skin(m,'gloss','gloss',W_,(.92,.90,.84),n=30,two=(2,OK_));H.rim(m,'oak',.028,OK_,n=30);H.floor(m,'oak',.200,.08,.90,OKL,n=9)
    H.deck(m,'oak',.78,.995,OK_,n=8,k=8,seam=SEAM,crown=.02);H.deck(m,'oak',.004,.13,OK_,n=8,k=6,seam=SEAM,crown=.02)
    for t,f in((.78,1),(.13,0)):w=H.b(t)-.03;surf(m,'oak',[[(x,H.s(t),H.z(t)),(x,.19,H.z(t))] for x in np.linspace(-w,w,5)],OK_,bool(f))
    for s in(-1,1):   # cushioned benches round the sides, a table between them
        Tn=np.linspace(.15,.765,12);surf(m,'oak',[[(s*(H.wide(t,.46)-.01),.46,H.z(t)),(s*(H.wide(t,.46)-.44),.46,H.z(t))] for t in Tn],OK_,s<0);surf(m,'oak',[[(s*(H.wide(t,.46)-.44),.46,H.z(t)),(s*(H.wide(t,.46)-.44),.20,H.z(t))] for t in Tn],OK_,s<0)
        for j in range(5):
            t=.205+.125*j;w=H.wide(t,.46);a=-s*np.arctan2(H.wide(t+.05,.46)-H.wide(t-.05,.46),.1*H.L)*-1;o=M();BW(o,'linen',.40,.09,.66,(0,.045,0),W_,r=.03,puff=.012,seg=.12);m.merge(o,(s*(w-.225),.462,H.z(t)),ry=a);o=M();BW(o,'linen',.09,.24,.64,(0,.12,0),W_,r=.03,puff=.012,seg=.12);m.merge(o,(s*(w-.045),.53,H.z(t)),ry=a,rz=-s*.10)
        [T(m,'brass',[(s*(H.b(t)-.05),H.s(t),H.z(t)),(s*(H.b(t)-.06),1.40,H.z(t)*.985),(s*(H.b(t)-.12),1.62,H.z(t)*.98)],.014,7,(1,1,1),k=4) for t in(.20,.46,.72)]
    b0(m,'oak',.46,.03,1.30,0,.74,H.z(.44),OK_,r=.012);[cY(m,'brass',.022,.53,0,.20,H.z(t),n=10) for t in(.36,.52)];L(m,'ceramic',[(0,0),(.05,0),(.12,.05),(.125,.055),(.05,.012),(0,.012)],(0,.755,H.z(.44)),W_,n=22);[S(m,'gloss',.038,(x,.80,H.z(.44)+z),c,n=10) for x,z,c in((-.03,.02,(.75,.12,.08)),(.04,.03,(.85,.55,.10)),(.0,-.045,(.40,.58,.14)))]
    o=M();ring(o,'oak',.19,.014,(0,0,0),OK_,n=28,q=6,rx=pi/2);[rod(o,'brass',(0,0,0),(.24*cos(a),.24*sin(a),0),.007,(1,1,1),6) for a in np.arange(6)*pi/3];S(o,'brass',.03,(0,0,0),n=10);m.merge(o,(0,.98,H.z(.745)),rx=-.15);cY(m,'oak',.045,.80,0,.20,H.z(.755),OK_,n=12)
    G=[];ns=25;U=np.linspace(-1,1,ns)
    for t in np.linspace(.13,.79,15):w=H.b(t)-.02;G.append([(w*u,1.755-.13*u*u-.05*(2*(t-.46)/.66)**2,H.z(t)) for u in U])
    C=np.array([[W_ if (j//2)%2 else (.20,.40,.42) for j in range(ns)] for _ in range(15)],float).reshape(-1,3);surf(m,'canvas',G,C,True);surf(m,'canvas',(np.array(G)-(0,.004,0)).tolist(),C*.9)
    for s,j in((-1,0),(1,ns-1)):
        G2=[[g[j],(g[j][0]*1.004,g[j][1]-.10-.03*((i%2)),g[j][2])] for i,g in enumerate(G)];surf(m,'canvas',G2,W_,s>0);surf(m,'canvas',G2,W_,s<0)
    [fender(m,s*(H.b(t)+.075),.26,H.z(t),(.20,.40,.42)) for s in(-1,1) for t in(.28,.62)];cleat(m,0,H.s(.93)+.02,H.z(.92));return m
# ---------- a long black boat as Venice has them, rowed standing
def btgon():
    m=M();LL=10.8;b=lambda t:.70*max(0,1-abs(2*t-1.0)**2.6)**.72;H=Hull(LL,b,lambda t:.50+(.62*max(0,(t-.60)/.40)**2.4 if t>.5 else .72*max(0,(.38-t)/.38)**2.2),lambda t:.0+(.86*max(0,(t-.70)/.30)**1.9 if t>.5 else .98*max(0,(.30-t)/.30)**1.9),p=2.9,q=.9,th=.022)
    K=(.030,.031,.035);H.skin(m,'gloss','gloss',K,(.05,.045,.045),n=44,na=8);H.rim(m,'gloss',.020,K,n=44);H.floor(m,'oak',.145,.24,.74,(.30,.20,.13),n=5,k=20)
    H.deck(m,'gloss',.66,.997,K,n=2,k=16,crown=.035);H.deck(m,'gloss',.003,.30,K,n=2,k=14,crown=.03)
    for t,f in((.66,1),(.30,0)):w=H.b(t)-.03;surf(m,'gloss',[[(x,H.s(t)+.03,H.z(t)),(x,.14,H.z(t))] for x in np.linspace(-w,w,5)],K,bool(f))
    [T(m,'brass',[(s*(H.b(t)+.012),H.s(t)-.055,H.z(t)) for t in np.linspace(.30,.66,12)],.006,5) for s in(-1,1)]
    # a seat for two with a carved back, two little chairs, a rug
    RD=(.42,.045,.06);zs=H.z(.405);BW(m,'velvet',.92,.15,.56,(0,.40,zs),RD,r=.05,puff=.015,seg=.10);box_(m,'gloss',.94,.20,.56,0,.24,zs,K);o=M();BW(o,'velvet',.86,.42,.09,(0,.24,.03),RD,r=.035,puff=.012,seg=.10);G=[[(x,.0,-.03),(x,.50+.10*cos(x/.46*pi/2),-.03)] for x in np.linspace(-.46,.46,13)];surf(o,'gloss',G,K);surf(o,'gloss',G,K,True);T(o,'brass',[(x,.505+.10*cos(x/.46*pi/2),-.03) for x in np.linspace(-.46,.46,15)],.012,6);S(o,'brass',.032,(0,.63,-.03),n=10);m.merge(o,(0,.46,zs-.27),rx=-.16)
    for s in(-1,1):o=M();b0(o,'velvet',.30,.06,.30,0,.30,0,RD,r=.02);[cY(o,'gloss',.013,.28,x,0,z,K,n=7) for x in(-.12,.12) for z in(-.12,.12)];b0(o,'gloss',.30,.28,.02,0,.47,-.14,K,r=.01);b0(o,'velvet',.22,.18,.02,0,.48,-.128,RD,r=.01);m.merge(o,(s*.33,.148,H.z(.545)),ry=pi+s*.25)
    G=[[(x,.151,z) for x in(-.30,.30)] for z in np.linspace(H.z(.44),H.z(.60),4)];surf(m,'wool',G,(.50,.10,.10),True)
    # the iron at the bow: a broad blade on top, six teeth below; and the small one at the stern
    zb=H.z(1.);yb=H.s(1.);bl=[(-.10,-.62),(-.02,-.60),(.03,-.30),(.055,0),(.06,.24),(.16,.34),(.24,.36),(.30,.31),(.27,.44),(.12,.50),(-.02,.46),(-.05,.30),(-.03,0),(-.06,-.30)]
    from shapely.geometry import Polygon as _P;from shapely import constrained_delaunay_triangles as _cdt
    for x,f in((.007,1),(-.007,0)):
        P=[];F=[]
        for q in _cdt(_P(bl)).geoms:k=len(P);xy=list(q.exterior.coords)[:3];P+=[(x,yb+v,zb+u) for u,v in xy];d=np.cross(np.subtract(P[k+1],P[k]),np.subtract(P[k+2],P[k]));F.append([k,k+1,k+2] if (d[0]>0)==bool(f) else [k,k+2,k+1])
        m.add('steel',np.array(P),np.array(F),np.array(P)[:,1:],SS,np.tile((1. if f else -1.,0,0),(len(P),1)))
    [box_(m,'steel',.012,.045,.15,0,yb-.46+.105*i,zb+.10+.006*i,SS) for i in range(6)];T(m,'steel',[(0,H.s(0)-.10,H.z(0)-.0),(0,H.s(0)+.10,H.z(0)-.03),(0,H.s(0)+.20,H.z(0)+.05),(0,H.s(0)+.12,H.z(0)+.10)],.014,6,SS,k=4)
    # the crooked wooden rowlock and the long oar lying ready
    T(m,'cherry',[(-.50,H.s(.27),H.z(.27)),(-.52,H.s(.27)+.20,H.z(.27)+.03),(-.46,H.s(.27)+.34,H.z(.27)-.04),(-.54,H.s(.27)+.46,H.z(.27)+.05),(-.48,H.s(.27)+.55,H.z(.27)+.02)],.034,8,(.66,.40,.24),k=5);rod(m,'pine',(-.40,H.s(.12)+.18,H.z(.10)),(-.56,H.s(.6)+.04,H.z(.52)),.019,OKL,8);b0(m,'pine',.13,.012,.86,-.575,H.s(.6)+.045,H.z(.555),OKL,r=.004);return m
# ---------- a round wooden sloop as the Dutch use on their canals
def btslo():
    m=M();H=Hull(5.8,lambda t:1.0*max(0,1-abs(2*t-.98)**2.9)**.58,lambda t:.74+.18*(2*t-.92)**2,lambda t:.0+.26*max(0,(t-.78)/.22)**2+.30*max(0,(.16-t)/.16)**2,p=1.9,th=.03,rake=.10,trans=.06)
    H.skin(m,'gloss','oak',W_,OK_,strakes=6,n=30,two=(1,OK_));[T(m,'jute',[(s*(H.b(t)+.040),H.s(t)-.03,H.z(t)) for t in np.linspace(0,1,32)],.042,8,JU) for s in(-1,1)];H.rim(m,'oak',.03,OK_,n=30,out=-.02,up=.012)
    for t in np.arange(.14,.90,.09):H.rib(m,'oak',t,.016,OK_)
    H.floor(m,'oak',.205,.07,.90,OKL,n=9);H.deck(m,'oak',.84,.992,OK_,n=8,k=6,seam=SEAM,crown=.02);w=H.b(.84)-.05;surf(m,'oak',[[(x,H.s(.84),H.z(.84)),(x,.2,H.z(.84))] for x in np.linspace(-w,w,5)],OK_,True)
    Tn=np.linspace(.06,.56,14)   # a bench round the stern
    for s in(-1,1):surf(m,'oak',[[(s*(H.wide(t,.48)-.01),.48,H.z(t)),(s*max(.0,H.wide(t,.48)-.46),.48,H.z(t))] for t in Tn],OK_,s<0);surf(m,'oak',[[(s*max(.0,H.wide(t,.48)-.46),.48,H.z(t)),(s*max(0.,H.wide(t,.48)-.46),.21,H.z(t))] for t in Tn],OK_,s<0);[BW(m,'linen',.42,.07,.80,(s*(H.wide(t,.48)-.235),.517,H.z(t)),(.20,.28,.38),r=.03,puff=.010,seg=.12) for t in(.21,.36,.51)]
    box_(m,'oak',1.0,.27,.02,0,.345,H.z(.125),OK_);surf(m,'oak',[[(x,.48,H.z(t)) for x in(-.6,.6)] for t in(.05,.125)],OK_,True)
    b0(m,'oak',.52,.42,.80,0,.42,H.z(.335),OK_,r=.02);b0(m,'oak',.56,.03,.84,0,.645,H.z(.335),(.90,.66,.42),r=.012);[cX(m,'brass',.012,.12,x,.50,H.z(.335)+.41,n=8) for x in(-.12,.12)];BW(m,'linen',.48,.05,.76,(0,.68,H.z(.335)),(.20,.28,.38),r=.02,puff=.01,seg=.12)
    w=H.wide(.70,.48);b0(m,'oak',2*w-.01,.035,.30,0,.48,H.z(.70),OK_,r=.01);rod(m,'oak',(0,H.s(0)+.06,H.z(0)+.03),(.0,H.s(0)+.16,H.z(.18)),.024,OKL);box_(m,'oak',.045,.92,.26,0,.52,H.z(0)-.10,OK_);S(m,'brass',.03,(0,H.s(0)+.165,H.z(.185)),n=10)
    T(m,'oak',[(0,.10,H.z(1)-.10),(0,.40,H.z(1)+.02),(0,H.s(1)+.06,H.z(1)+.05)],.040,8,OK_);[fender(m,s*(H.b(t)+.13),.32,H.z(t),W_) for s in(-1,1) for t in(.36,.64)];rope(m,0,H.s(.92)+.02,H.z(.92),.14);L(m,'steel',[(0,0),(.055,0),(.06,.02),(.045,.05),(.05,.12),(.04,.14),(0,.145)],(0,.215,H.z(.78)),(.62,.64,.64),n=16);return m
# ---------- a water scooter, ready to go
def btjet():
    m=M();n=17;Z=np.linspace(-1.45,1.45,n);A=[]
    for z in Z:
        u=(z+1.45)/2.9;w=.54*(1-max(0,(u-.52)/.48)**2.3)**.9*(.94+.06*sin(u*3));k=.34*max(0,(u-.62)/.38)**1.7;h=.34+.22*sin(min(1,u*1.15)*pi)**1.2+.16*max(0,u-.70)
        A.append([(-w,k+.24,z),(-w*.90,h+.03,z),(-w*.50,h+.15,z),(0,h+.19,z),(w*.50,h+.15,z),(w*.90,h+.03,z),(w,k+.24,z),(w*.80,k+.06,z),(0,k,z),(-w*.80,k+.06,z),(-w,k+.24,z)])
    A=np.array(A);surf(m,'gloss',A[:,:7],W_,True);surf(m,'gloss',A[:,6:],(.16,.17,.19),True);[T(m,'black',[tuple(a[j]+((.004 if j else -.004),0,0)) for a in A],.030,8,RB) for j in(0,6)]
    P=A[0];V=[tuple(p) for p in P[:-1]]+[(0,.30,Z[0])];F=[[i,(i+1)%10,10] for i in range(10)];m.add('gloss',np.array(V),np.array(F)[:,::-1],np.array(V)[:,:2],(.16,.17,.19),np.tile((0,0,-1.),(11,1)));m.add('gloss',np.array(V)-(0,0,.001),np.array(F),np.array(V)[:,:2],(.16,.17,.19),np.tile((0,0,-1.),(11,1)))
    b0(m,'gloss',.30,.26,1.34,0,.53,-.55,(.16,.17,.19),r=.05)
    BW(m,'leather',.34,.24,1.30,(0,.68,-.55),(.10,.11,.13),r=.08,puff=.02,seg=.12);BW(m,'leather',.30,.10,.42,(0,.80,-.86),(.10,.11,.13),r=.04,puff=.015,seg=.12);b0(m,'gloss',.36,.26,.50,0,.80,.40,W_,r=.10);b0(m,'gloss',.24,.05,.30,0,.935,.46,(.16,.17,.19),r=.02);T(m,'black',[(-.40,1.02,.14),(-.15,.97,.28),(.15,.97,.28),(.40,1.02,.14)],.019,8,RB,k=3);[cX(m,'black',.025,.13,s*.36,1.01,.165,RB,n=10) for s in(-1,1)]
    G=[[(x,.94+.0*x,.60-.25*x*x*4),(x*.8,1.12,.46-.25*x*x*4)] for x in np.linspace(-.17,.17,7)];surf(m,'black',G,DK);surf(m,'black',G,DK,True);cX(m,'steel',.03,.12,0,.30,-1.47,SS,n=10) if 0 else cZ(m,'steel',.085,.09,0,.20,-1.53,(.30,.31,.33),n=18);ring(m,'steel',.045,.008,(0,.62,1.36),SS,n=14,q=5);return m
HT=['#ffffff','#2c5b85','#2f6148','#8e2a2e','#d9a441','#1f2a3a','#8fb3b0'];HB=['#e9c24a','#d8573f','#4f9fb0','#ffffff','#7fae5a','#e79bb0']
add12('Houseboat','Outdoor sports',[('wb_row','Clinker rowing boat',_h+'oars wooden dory',btrow,HT),('wb_skf','Fishing skiff with a motor',_h+'outboard angler',btskf,HT),('wb_ped','Pedal boat for two',_h+'pedalo awning lake',btped,HB),('wb_can','Electric launch with an awning',_h+'picnic striped canopy benches',btcan,HT)])
add12('Ocean sailboat','Outdoor sports',[('wb_dng','Small sailing dinghy',_h+'sail mast jib learn',btdng,HT)])
add12('Yacht','Outdoor sports',[('wb_lau','Varnished mahogany runabout',_h+'speedboat motorboat classic wooden leather',btlau),('wb_jet','Water scooter',_h+'personal watercraft fast',btjet,HB)])
add12('Venetian','Outdoor sports',[('wb_gon','Long black Venetian boat',_h+'canal rowed standing velvet',btgon)])
add12('Dutch canal house','Outdoor sports',[('wb_slo','Dutch wooden sloop',_h+'canal tiller motor',btslo,HT)])
KIT2+=KIT12[K115:]
