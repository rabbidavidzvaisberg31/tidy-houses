"""For the farmhouse in the Himalaya: cedar furniture carved with squares that stand on their corners, a handloom, wool blankets and shawls, an iron stove with a kettle, metal pots on an open rack. Everyday things only. Our own designs."""
from math import pi,sin,cos
_t=open(__file__.replace('kit2.py','kit118.py')).read();exec(_t[_t.index('def surf'):_t.index('def cabr')])   # surf, out, bx, spl
_sf=surf
def su(m,mat,G,C,flip=False):return _sf(m,mat,G,C,not flip)   # rows run left to right, each from front to back: the good side is up
K119=len(KIT12);_k='himalaya himalayan mountain hill farmhouse cedar carved '
CD=(.86,.60,.42);CK=(.60,.39,.26);CL=(.98,.74,.54);IRN=(.085,.083,.082);STL=(.80,.81,.82);CPR=(.86,.50,.32);WHT=(.95,.93,.87)
RD,GN,YL,BL,GR_=(.62,.13,.12),(.16,.36,.24),(.88,.62,.18),(.18,.27,.44),(.40,.38,.36)
def sqr(m,x,y,z,s,C=CK,C2=CL,t=.007):   # a carved square on its corner, a smaller one on top of it, both with sloping edges
    for q,a,h,c in((s,z,t,C),(s*.50,z+t,t*.8,C2)):
        D=np.array([(0,-1),(1,0),(0,1),(-1,0)],float);A=np.c_[x+D[:,0]*q,y+D[:,1]*q,np.full(4,a)];k=q-.0022;B_=np.c_[x+D[:,0]*k,y+D[:,1]*k,np.full(4,a+h)]
        P=[];F=[];N=[]
        for i in range(4):
            j=(i+1)%4;n=np.array([D[i][0]+D[j][0],D[i][1]+D[j][1],.35]);n/=np.linalg.norm(n);b=len(P);P+=[A[i],A[j],B_[j],B_[i]];F+=[(b,b+1,b+2),(b,b+2,b+3)];N+=[n]*4
        b=len(P);P+=list(B_);F+=[(b,b+1,b+2),(b,b+2,b+3)];N+=[(0,0,1)]*4;P=np.array(P);m.add('oak',P,np.array(F),P[:,:2],c,np.array(N,float))
def pan(m,w,h,x,y,z,C=CD,s=None,f=.045):   # a framed panel with the square in its middle, its front at z
    for q in(-1,1):bx(m,'oak',f,h,.022,x+q*(w-f)/2,y,z-.011,C);bx(m,'oak',w-2*f,f,.022,x,y+q*(h-f)/2,z-.011,C)
    bx(m,'oak',w-2*f+.01,h-2*f+.01,.012,x,y,z-.019,CL,.002);s=s or min(w,h)*.5-f-.012;sqr(m,x,y,z-.013,s)
def sca(m,w,h,x,y,z,n=5,C=CD,t=.020,mat='oak'):   # a board whose lower edge is cut in hollows, y: its upper edge
    P=[(x+w/2,y),(x-w/2,y)]
    for i in range(n):
        for k in range(9):u=(i+k/8)/n;P.append((x-w/2+w*u,y-h+h*.55*sin(pi*k/8)**.8))
    for a,b in zip(P[2:-1],P[3:]):upr(m,mat,[(a[0],a[1]),(b[0],b[1]),(b[0],y),(a[0],y)],z,t,C,.0003)
def pyr(m,x,y,z,s,h,C=CD):   # a square cap, cut to a point
    bx(m,'oak',s*1.25,.018,s*1.25,x,y+.009,z,C,.003);o=M();L(o,'oak',[(s*.80,.018),(s*.78,.022),(0,.018+h)],(0,0,0),C,4);m.merge(o,(x,y,z),ry=pi/4)
def stripes(m,mat,x0,x1,y,z0,z1,rows,f=None):   # woven bands across a cloth: rows=(from, to, color) along z as parts of its length; f lifts the cloth's shape
    f=f or (lambda x,z:(x,y,z));n=max(2,int(abs(x1-x0)/.09))
    for a,b,C in rows:za,zb=z0+(z1-z0)*a,z0+(z1-z0)*b;su(m,mat,[[f(x,zb),f(x,za)] for x in np.linspace(x0,x1,n+1)],C)
def steps(m,mat,x0,x1,z,h,C,C2,f,p=.085,e=.0018):   # a row of stepped diamonds woven into a border
    n=max(1,round((x1-x0)/p));q=(x1-x0)/n
    for i in range(n):
        c=x0+(i+.5)*q
        for j,(w,k) in enumerate(((.92,.20),(.62,.55),(.32,.90))):
            G=[[f(c+q*w/2*u,z+h/2*k*v,e+j*.0007) for v in(1,-1)] for u in(-1,1)];su(m,mat,G,C if j%2==0 else C2)
def wool_(m,w,l,y,C=(1,1,1),B=((.05,.075,GN),(.085,.20,RD),(.21,.235,YL)),mat='wool',drop=.24,x0=0.,z0=0.,fr=True):   # a blanket over a bed: hangs down both sides, borders at the foot
    a=w/2+.012
    def hg(u,t,e=0.):
        d=abs(u)-a;r=.045
        if d<=-r:p=(u,y+e+.006*sin(u*6+1)*sin(t*5))
        elif d<=0:k=(d+r)/r*pi/2;p=(np.sign(u)*(a-r+(r+e)*sin(k)),y-r+(r+e)*cos(k))
        else:p=(np.sign(u)*(a+e+.006*sin(t*13)*min(1,d*8)),y-r-d)
        return (x0+p[0],p[1],z0+t)
    U=w/2+drop;us=np.r_[np.linspace(-U,-a,4),np.linspace(-a+.02,-a+.05,3),np.linspace(-a+.12,a-.12,9),np.linspace(a-.05,a-.02,3),np.linspace(a,U,4)];ts=np.linspace(-l/2,l/2,15);su(m,mat,[[hg(u,t) for t in ts[::-1]] for u in us],C)
    for p,q,c in B:su(m,mat,[[hg(u,t,.0022) for t in(l/2-l*p,l/2-l*q)] for u in us],c)
    if len(B)>1:
        p,q=B[1][:2];n=round(2*U/.125)
        for i in range(n):
            c=-U+(i+.5)*2*U/n
            for j,(k,v) in enumerate(((.88,.24),(.58,.60),(.28,.92))):
                h=l*(q-p)/2*.86;t=l/2-l*(p+q)/2;su(m,mat,[[hg(c+U/n*k*s,t+h*v*e,.0036+j*.0006) for e in(1,-1)] for s in(-1,-.3,.3,1)],(YL,WHT,GN)[j])
    return hg
# ---------- the loom
def hllom():   # a frame loom of cedar beams, a patterned shawl half woven on it
    m=M();W,D,H=1.50,1.42,1.62;X=W/2-.05
    for s in(-1,1):
        for z,h in((D/2-.05,.92),(.02,H),(-D/2+.05,1.02)):bx(m,'oak',.085,h,.085,s*X,h/2,z,CD,.006);h<1.5 and pyr(m,s*X,h,z,.080,.035)
        for y in(.22,.80):bx(m,'oak',.050,.085,D-.18,s*X,y,0,CD,.005)
        bx(m,'oak',.060,.075,.86,s*X,H-.02,.10,CD,.006);strut_=[(s*X,.98,.02),(s*X,H-.06,.34)];T(m,'oak',strut_,.018,6,CD,k=0)
    for y,z in((.22,-D/2+.05),(.22,.02),(H-.02,.02),(H-.02,.46)):bx(m,'oak',W-.17,.075,.055,0,y,z,CD,.005)
    sca(m,W-.18,.085,0,H-.055,.02+.028,9);[sqr(m,x,H-.02,.02+.028,.026) for x in np.linspace(-.55,.55,7)]
    cX(m,'oak',.055,W-.06,0,.83,D/2-.055,CL);cX(m,'oak',.060,W-.06,0,.90,-D/2+.05,CL);cX(m,'wool',.080,1.06,0,.90,-D/2+.05,WHT);[cX(m,'oak',.17,.018,s*.575,.90,-D/2+.05,CD) for s in(-1,1)]
    yw=lambda z:.885+.075*(1 if z<0 else 0)*0+.0;w=.96;zb=.40;f=lambda x,z,e=0.:(x,.888+e,z)
    su(m,'wool',[[f(x,z) for z in(D/2-.075,zb)] for x in(-w/2,w/2)],WHT);su(m,'wool',[[f(x,z,-.004) for z in(D/2-.075,zb)] for x in(-w/2,w/2)],WHT,True)   # what is woven already
    for a,b,c in((.60,.585,GN),(.575,.52,RD),(.51,.495,GN),(.47,.46,YL),(.445,.425,BL)):su(m,'wool',[[f(x,z,.0012) for z in(a,b)] for x in(-w/2,w/2)],c)
    steps(m,'wool',-w/2,w/2,.5475,.050,YL,WHT,f,.080,.0022);su(m,'wool',[[(x,y,z) for y,z in((.888,D/2-.075),(.885,D/2-.02),(.862,D/2+.006),(.80,D/2+.004),(.775,D/2-.03))][::-1] for x in(-w/2,w/2)],WHT)
    for i,x in enumerate(np.linspace(-w/2+.004,w/2-.004,74)):   # the warp: every other thread goes up at the heddles
        c=WHT if (i//6)%3 else (.86,.80,.68);u=.030*(1 if i%2 else -1);pts=[(.888,zb),(.888+u,.17),(.888+u*.7,.05),(.945,-.30),(.965,-D/2+.075)]
        for (y0,z0),(y1,z1) in zip(pts[:-1],pts[1:]):P=np.array([(x-.0016,y0,z0),(x+.0016,y0,z0),(x+.0016,y1,z1),(x-.0016,y1,z1)]);m.add('wool',P,np.array([[0,1,2],[0,2,3]]),np.zeros((4,2)),c,np.tile((0,1.,0),(4,1)))
    for z,u in((.17,.03),(.05,-.02)):   # two shafts with their string heddles, hung from a roller
        for y in(1.06,.72):cX(m,'oak',.012,W-.36,0,y+u,z,CL)
        for x in np.linspace(-w/2,w/2,38):pb9(m,'cotton',.0022,.33,.0022,x,.89+u,z,WHT)
        for s in(-1,1):T(m,'cord',[(s*.44,1.07+u,z),(s*.44,H-.10,.12)],.004,5,(.80,.66,.46))
    cX(m,'oak',.022,W-.12,0,H-.09,.12,CL)
    bx(m,'oak',W-.30,.075,.030,0,.845,.30,CD,.004);bx(m,'oak',W-.30,.050,.034,0,.985,.30,CD,.006);[pb9(m,'bamboo',.0024,.105,.006,x,.92,.30,(.86,.70,.44)) for x in np.linspace(-w/2-.02,w/2+.02,56)];[bx(m,'oak',.030,.66,.022,s*(W/2-.17),1.30,.30,CD,.003) for s in(-1,1)]   # the beater
    [bx(m,'oak',.085,.022,.72,s*.09,.085,.22,CL,.004,) for s in(-1,1)];[T(m,'cord',[(s*.09,.10,.10),(s*.09,.74,.11)],.004,5,(.80,.66,.46)) for s in(-1,1)]
    o=M();L(o,'oak',[(0,-.17),(.016,-.13),(.026,-.05),(.026,.05),(.016,.13),(0,.17)],(0,0,0),CK,10,1);m.merge(o,(.18,.905,.35),rz=pi/2,ry=.12);cX(m,'wool',.013,.12,.18,.922,.355,RD)
    return m
# ---------- seats
def seat_(m,w,D=.72,h=.36):   # the frame of a settle or an armchair: posts, a leaning back of carved panels, arms on short pillars
    X=w/2-.035;C=CD
    for s in(-1,1):
        bx(m,'oak',.065,.64,.065,s*X,.32,D/2-.04,C,.005);pyr(m,s*X,.64,D/2-.04,.060,.028);bx(m,'oak',.065,h+.05,.065,s*X,(h+.05)/2,-D/2+.09,C,.005)
        bx(m,'oak',.030,.085,D-.18,s*X,h-.035,.02,C,.004);bx(m,'oak',.040,.040,D-.12,s*X,.585,.015,C,.008)
        for z in(-.12,.06):L(m,'oak',[(.012,h),(.020,h+.03),(.011,h+.06),(.021,h+.12),(.011,h+.18),(.016,.57)],(s*X,0,z),CL,12,2)
    bx(m,'oak',w-.12,.095,.030,0,h-.04,D/2-.045,C,.004);bx(m,'oak',w-.12,.085,.026,0,h-.035,-D/2+.10,C,.004);sca(m,w-.14,.055,0,h-.085,D/2-.042,max(3,round(w/.24)));n=max(2,round(w/.26));[sqr(m,(i+.5)/n*(w-.16)-(w-.16)/2,h-.04,D/2-.030,.026) for i in range(n)]
    b=M();H=.60;n=max(1,round((w-.10)/.46));q=(w-.13)/n
    for s in(-1,1):bx(b,'oak',.060,H+.03,.045,s*X,H/2-.015,0,C,.005);pyr(b,s*X,H,0,.052,.030)
    bx(b,'oak',w-.13,.075,.040,0,H-.075,0,C,.005);sca(b,w-.13,.050,0,H-.112,.018,max(3,round(w/.20)),t=.008);bx(b,'oak',w-.13,.05,.032,0,.12,0,C,.004);[sqr(b,-(w-.13)/2+(i+.5)*(w-.13)/(2*n),H-.075,.020,.022) for i in range(2*n)]
    for i in range(n):x=-(w-.13)/2+(i+.5)*q;pan(b,q-.012,.36,x,.315,.014,C);bx(b,'oak',q-.03,.34,.008,x,.315,-.011,C,.002)
    m.merge(b,(0,h-.02,-D/2+.085),rx=-.21)
def cus_(m,w,h,d,x,y,z,C,B=(RD,YL,GN),rx=0.,ry=0.):   # a wool cushion with a woven band across it
    o=M();cush(o,w,h,d,(0,0,0),C=C,mat='wool',puff=h*.22);m.merge(o,(x,y,z),rx=rx,ry=ry)
def top_(o,mat='wool',e0=.0035):   # the height of a cushion's upper side anywhere on it
    from scipy.interpolate import LinearNDInterpolator as I,NearestNDInterpolator as J
    P=np.concatenate([np.asarray(q[0],float).reshape(-1,3) for q in o.p[mat]]);P=P[P[:,1]>(P[:,1].min()+P[:,1].max())/2];d={}
    for p in P:
        k=(round(p[0]/.006),round(p[2]/.006))
        if k not in d or d[k][1]<p[1]:d[k]=p
    Q=np.array(list(d.values()));a,b=I(Q[:,[0,2]],Q[:,1]),J(Q[:,[0,2]],Q[:,1])
    def g(x,z,e=0.):y=float(a(x,z));return (x,(y if y==y else float(b(x,z)))+e0+e,z)
    return g
def hlsof(w=1.86):
    m=M();D=.76;seat_(m,w,D,.34);bx(m,'oak',w-.13,.018,D-.17,0,.335,.02,CK,.002);k=2 if w>1.2 else 1;q=(w-.15)/k
    for i in range(k):cush(m,q-.012,.115,D-.19,(-(w-.15)/2+(i+.5)*q,.405,.035),puff=.020,mat='wool')
    f=lambda x,z,e=0.:(x,.474+e+.004*0,z)
    for i in range(k):
        x=-(w-.15)/2+(i+.5)*q;o=M();cush(o,q-.03,.105,.36,(0,0,0),puff=.026,mat='wool');m.merge(o,(x,.655,-.235),rx=pi/2-.21)
    for s in((-1,1) if k>1 else (1,)):   # small pillows with a border
        o=M();c=GN if s<0 else RD;cush(o,.38,.105,.38,(0,0,0),C=c,puff=.042,mat='wool');g=top_(o)
        for z in(-.075,.075):su(o,'wool',[[g(x,z+a,.001) for a in(.012,-.012)] for x in np.linspace(-.165,.165,13)],YL)
        steps(o,'wool',-.165,.165,0,.10,WHT,c,g,.082,.002);u=M();u.merge(o,(0,0,0),rx=pi/2-.34);m.merge(u,(s*(w/2-.33) if k>1 else 0,.655,-.105),ry=-s*.22 if k>1 else 0)
    return m
def hlchr():   # a straight chair, its back one carved board between two posts
    m=M();C=CD;w,D,h=.46,.45,.43
    for s in(-1,1):bx(m,'oak',.042,h,.042,s*(w/2-.021),h/2,D/2-.03,C,.004);bx(m,'oak',.036,h,.042,s*(w/2-.021),h/2,-D/2+.045,C,.004);bx(m,'oak',.022,.034,D-.10,s*(w/2-.021),.17,0,C,.003);bx(m,'oak',.022,.055,D-.10,s*(w/2-.021),h-.045,0,C,.003)
    bx(m,'oak',w-.08,.055,.022,0,h-.045,D/2-.03,C,.003);sca(m,w-.085,.035,0,h-.072,D/2-.034,3,t=.012);bx(m,'oak',w-.08,.055,.022,0,h-.045,-D/2+.045,C,.003);bx(m,'oak',w-.05,.022,.020,0,.17,0,C,.003);bx(m,'oak',w+.01,.022,D,0,h-.005,.005,C,.006);cush(m,w-.05,.038,D-.07,(0,h+.022,.015),puff=.010,mat='wool')
    b=M();H=.52
    for s in(-1,1):bx(b,'oak',.036,H,.036,s*(w/2-.021),H/2,0,C,.004);pyr(b,s*(w/2-.021),H,0,.032,.022)
    P=[(-w/2+.03,H-.10),(w/2-.03,H-.10),(w/2-.03,H-.02),(w/4,H+.005),(0,H+.035),(-w/4,H+.005),(-w/2+.03,H-.02)];upr(b,'oak',P,-.011,.022,C,.003);sqr(b,0,H-.045,.011,.032);bx(b,'oak',w-.07,.030,.020,0,.13,0,C,.003)
    for x in(-.105,0,.105):bx(b,'oak',.052 if x else .085,H-.22,.012,x,.27,0,CL if x else C,.002)
    sqr(b,0,.27,.006,.032);m.merge(b,(0,h-.01,-D/2+.045),rx=-.17);return m
def hlsto():   # a low stool with a seat of woven cord
    m=M();w,h=.42,.27
    for s in(-1,1):
        for t in(-1,1):bx(m,'oak',.046,h,.046,s*(w/2-.023),h/2,t*(w/2-.023),CD,.005)
        bx(m,'oak',.028,.040,w-.08,s*(w/2-.023),h-.035,0,CD,.005);bx(m,'oak',w-.08,.040,.028,0,h-.035,s*(w/2-.023),CD,.005);bx(m,'oak',.018,.026,w-.08,s*(w/2-.023),.09,0,CD,.003);bx(m,'oak',w-.08,.026,.018,0,.12,s*(w/2-.023),CD,.003)
    n=9;q=(w-.095)/n
    for i in range(n):
        x=-(w-.095)/2+(i+.5)*q
        for ax in(0,1):
            P=[]
            for j in range(-1,n+1):z=-(w-.095)/2+(j+.5)*q;P.append((z,h-.012+(.0055 if (i+j+ax)%2 else -.0055)))
            P[0]=(-w/2+.012,h-.020);P[-1]=(w/2-.012,h-.020);G=[[((x+e*q*.43,y,z) if ax else (z,y,x+e*q*.43)) for z,y in P] for e in(-1,-.4,.4,1)];G=np.array(G);G[[0,3],:,1]-=.004;surf(m,'cord',G,(.92,.74,.50) if ax else (.80,.60,.38),flip=not ax)
    return m
def hlmat():   # a long cushion on the floor and three bolsters to lean on
    m=M();w,d,h=1.92,.74,.15;C=(1,1,1);cush(m,w,h,d,(0,h/2,0),C=C,puff=.014,mat='wool');f=top_(m,e0=.004)
    for s in(-1,1):
        for a,b,c in((.80,.81,GN),(.815,.87,RD),(.875,.885,GN)):su(m,'wool',[[f(s*a+0*u,u*d/2*.90,.0012) for u in np.linspace(1,-1,7)],[f(s*b,u*d/2*.90,.0012) for u in np.linspace(1,-1,7)]][::s],c)
        for i in range(5):
            u=-.26+.13*i
            for j,(k,v) in enumerate(((.9,.3),(.5,.85))):su(m,'wool',[[f(s*.8425+.024*v*p,u+.058*k*q,.0024+.0007*j) for q in(1,-1)] for p in(-1,1)],(YL,WHT)[j])
    for x,c in((-.62,RD),(0,(.90,.86,.76)),(.62,GN)):
        o=M();G=[];q=np.linspace(0,2*pi,21)
        for u in np.r_[-.27,-.262,-.24,-.12,0,.12,.24,.262,.27]:r=.118*(1-(abs(u)/.27)**9*.75);G.append([(u,r*sin(t),r*cos(t)) for t in q])
        out(o,'wool',G,c);[S(o,'wool',.028,(s*.27,0,0),YL,sy=1,n=10) for s in(-1,1)]
        for u in(-.19,-.17,.17,.19):out(o,'wool',[[(u+e,.1195*sin(t),.1195*cos(t)) for t in q] for e in(-.005,.005)],YL)
        m.merge(o,(x,h+.115,-d/2+.13))
    return m
# ---------- tables and chests
def leg_(m,x,z,h,w=.062,C=CD):bx(m,'oak',w,h,w,x,h/2,z,C,.005);bx(m,'oak',w+.016,.028,w+.016,x,.014,z,C,.004)
def hllow():
    m=M();W,D,H=1.12,.62,.38
    for s in(-1,1):
        for t in(-1,1):leg_(m,s*(W/2-.075),t*(D/2-.075),H-.03)
        bx(m,'oak',W-.20,.075,.024,0,H-.070,s*(D/2-.075),CD,.003);bx(m,'oak',.024,.075,D-.20,s*(W/2-.075),H-.070,0,CD,.003);o=M();sca(o,W-.21,.055,0,H-.105,.0,6,t=.016);[sqr(o,x,H-.070,.012,.026) for x in np.linspace(-.37,.37,5)];m.merge(o,(0,0,s*(D/2-.075)),ry=0 if s>0 else pi);o=M();sca(o,D-.21,.055,0,H-.105,.0,3,t=.016);[sqr(o,x,H-.070,.012,.026) for x in(-.11,.11)];m.merge(o,(s*(W/2-.075),0,0),ry=s*pi/2)
    bx(m,'oak',W,.032,D,0,H-.016,0,CD,.008);bx(m,'oak',W-.17,.004,D-.17,0,H+.0015,0,CL,.001);return m
def hltab():
    m=M();W,D,H=1.72,.88,.76
    for s in(-1,1):
        for t in(-1,1):leg_(m,s*(W/2-.11),t*(D/2-.10),H-.04,.078)
        bx(m,'oak',W-.30,.095,.026,0,H-.09,s*(D/2-.10),CD,.003);bx(m,'oak',.026,.095,D-.28,s*(W/2-.11),H-.09,0,CD,.003);o=M();[sqr(o,x,H-.09,.013,.034) for x in np.linspace(-.60,.60,7)];sca(o,W-.30,.045,0,H-.134,.0,9,t=.014);m.merge(o,(0,0,s*(D/2-.10)),ry=0 if s>0 else pi);o=M();[sqr(o,x,H-.09,.013,.034) for x in(-.18,0,.18)];m.merge(o,(s*(W/2-.11),0,0),ry=s*pi/2);bx(m,'oak',.040,.055,D-.27,s*(W/2-.11),.16,0,CD,.004)
    bx(m,'oak',W-.24,.050,.034,0,.16,0,CD,.004);n=5;[bx(m,'oak',W,.036,D/n-.003,0,H-.018,-D/2+(i+.5)*D/n,tuple(np.array(CD)*(1.04,.97,1.01,.95,1.03)[i]),.004) for i in range(n)];return m
def hlche():   # a chest on four posts, three carved panels on its front
    m=M();W,D,H=1.14,.52,.58;C=CD
    for s in(-1,1):
        for t in(-1,1):bx(m,'oak',.066,H-.035,.066,s*(W/2-.033),(H-.035)/2,t*(D/2-.033),C,.005)
    q=(W-.14)/3
    for i in range(3):pan(m,q-.004,.38,-(W-.14)/2+(i+.5)*q,.305,D/2-.012,C)
    for s in(-1,1):o=M();pan(o,D-.13,.38,0,.305,0,C);m.merge(o,(s*(W/2-.012),0,0),ry=s*pi/2)
    bx(m,'oak',W-.12,.38,.018,0,.305,-D/2+.025,C,.002);bx(m,'oak',W-.12,.016,D-.12,0,.125,0,CK,.002);bx(m,'oak',W-.13,.040,.024,0,H-.055,D/2-.026,C,.003);bx(m,'oak',W-.13,.026,.024,0,.105,D/2-.026,C,.003);sca(m,W-.13,.055,0,.095,D/2-.036,6,t=.016)
    bx(m,'oak',W+.05,.034,D+.04,0,H-.018,.004,C,.008);bx(m,'oak',W-.16,.010,D-.16,0,H+.003,0,CL,.003);[sqr(m,0,H-.055,D/2-.014,.020)];bx(m,'black',.055,.085,.006,0,H-.075,D/2+.012,IRN,.002);T(m,'black',[(-.020,H-.095,D/2+.016),(-.020,H-.125,D/2+.030),(.020,H-.125,D/2+.030),(.020,H-.095,D/2+.016)],.005,6,IRN,k=4);return m
def knob_(m,x,y,z,C=CK):o=M();L(o,'oak',[(0,0),(.008,0),(.007,.012),(.016,.020),(.017,.027),(.010,.033),(0,.034)],(0,0,0),C,14,1);m.merge(o,(x,y,z),rx=pi/2)
def hlchd(W=1.02,H=.86,n=3):
    m=M();D=.47;C=CD
    for s in(-1,1):
        for t in(-1,1):bx(m,'oak',.055,H-.03,.055,s*(W/2-.0275),(H-.03)/2,t*(D/2-.0275),C,.005)
        o=M();pan(o,D-.11,H-.20,0,(H-.03)/2+.045,0,C,s=.09);m.merge(o,(s*(W/2-.010),0,0),ry=s*pi/2)
    h=(H-.16)/n
    for i in range(n):
        y=.115+(i+.5)*h;bx(m,'oak',W-.112,.018,.03,0,.115+i*h,D/2-.022,C,.002);bx(m,'oak',W-.125,h-.032,.020,0,y+.004,D/2-.020,CL,.004);k=(-.27,.27) if W>.7 else (0,)
        if W>.7:[(sqr(m,x*W/1.02,y+.004,D/2-.010,min(.075,h*.36)),knob_(m,x*W/1.02,y+.004,D/2+.002)) for x in k];sqr(m,0,y+.004,D/2-.010,min(.05,h*.25))
        else:sqr(m,0,y+.004,D/2-.010,min(.06,h*.32));knob_(m,0,y+.004,D/2+.002)
    bx(m,'oak',W-.10,H-.12,.014,0,H/2+.02,-D/2+.02,C,.002);sca(m,W-.112,.050,0,.108,D/2-.034,max(2,round(W/.2)),t=.016);bx(m,'oak',W+.045,.034,D+.035,0,H-.015,.004,C,.008);bx(m,'oak',W-.11,H-.17,D-.09,0,H/2+.02,-.01,CK,.002);return m
def hlcup():   # a cupboard: doors with arches above, carved doors below
    m=M();W,D,H=1.08,.48,1.96;C=CD
    for s in(-1,1):
        for t in(-1,1):bx(m,'oak',.060,H-.06,.060,s*(W/2-.030),(H-.06)/2,t*(D/2-.030),C,.005)
        o=M();[pan(o,D-.12,h,0,y,0,C,s=.10) for h,y in((.70,.48),(.90,1.31))];m.merge(o,(s*(W/2-.010),0,0),ry=s*pi/2)
    for y,h in((.105,.05),(.845,.06),(1.80,.09)):bx(m,'oak',W-.12,h,.026,0,y,D/2-.022,C,.003)
    q=(W-.124)/2
    for s in(-1,1):
        x=s*q/2;pan(m,q-.006,.68,x,.475,D/2-.008,C,s=.125);knob_(m,s*.035,.50,D/2-.006)
        for e in(-1,1):bx(m,'oak',.042,.86,.022,x+e*(q-.050)/2,1.315,D/2-.019,C,.003)
        for y in(.905,1.725):bx(m,'oak',q-.088,.042,.022,x,y,D/2-.019,C,.003)
        bx(m,'oak',q-.08,.80,.010,x,1.31,D/2-.032,CK,.002);sca(m,q-.09,.115,x,1.706,D/2-.030,1,t=.018);sca(m,q-.09,.045,x,1.61,D/2-.028,5,CL,.010) if 0 else None
        for e in(-1,0,1):
            u=x+e*(q-.10)/3;bx(m,'oak',.018,.56,.016,u,1.225,D/2-.022,CL,.003);sqr(m,u,1.225,D/2-.014,.034)
        bx(m,'oak',q-.088,.024,.018,x,1.51,D/2-.022,C,.003);knob_(m,s*.035,1.25,D/2-.008);[sqr(m,s*q*(i+.5)/2,1.80,D/2-.009,.030) for i in(0,1)]
    sca(m,W-.12,.055,0,.085,D/2-.034,5,t=.016);bx(m,'oak',W-.10,H-.12,.014,0,H/2+.03,-D/2+.02,C,.002);bx(m,'oak',W-.09,H-.24,D-.10,0,H/2+.01,-.02,CK,.002);bx(m,'oak',W+.05,.040,D+.04,0,H-.055,.004,C,.008);bx(m,'oak',W+.09,.030,D+.06,0,H-.015,.006,C,.010);return m
# ---------- the kitchen
def pot_(m,x,y,z,r,h,C=STL,lid=True,mat='alu'):   # a round-bellied metal pot with a rolled rim
    L(m,mat,[(0,0),(r*.55,.0),(r*.86,h*.14),(r,h*.42),(r*.93,h*.70),(r*.72,h*.90),(r*.70,h*.95),(r*.84,h),(r*.82,h*1.01),(r*.66,h*.96)],(x,y,z),C,20,1)
    if lid:L(m,mat,[(r*.80,h*1.01),(r*.74,h*1.05),(r*.3,h*1.14),(0,h*1.16)],(x,y,z),C,20,1);S(m,mat,r*.13,(x,y+h*1.22,z),C,n=10)
def bowls_(m,x,y,z,r,n,C=STL):
    for i in range(n):L(m,'alu',[(0,i*.016),(r*.55,i*.016),(r*.92,i*.016+r*.45),(r,i*.016+r*.50),(r*.97,i*.016+r*.50),(r*.5,i*.016+.006),(0,i*.016+.006)],(x,y,z),C,18)
def hldre():   # an open rack: plates on edge, pots by size, ladles on hooks
    m=M();W,D,H=1.32,.38,1.88;C=CD;ys=(.12,.62,1.06,1.46)
    for s in(-1,1):
        for t in(-1,1):bx(m,'oak',.050,H,.050,s*(W/2-.025),H/2,t*(D/2-.025),C,.005);pyr(m,s*(W/2-.025),H,t*(D/2-.025),.044,.026)
        for y in ys:bx(m,'oak',.022,.040,D-.08,s*(W/2-.025),y-.012,0,C,.003)
    for y in ys:
        for i in range(3):bx(m,'oak',W-.06,.020,D/3-.006,0,y,-D/2+(i+.5)*D/3,C,.003)
        bx(m,'oak',W-.09,.045,.018,0,y-.012,D/2-.016,C,.003)
    bx(m,'oak',W-.09,.075,.022,0,H-.045,D/2-.022,C,.003);bx(m,'oak',W-.09,.06,.018,0,H-.05,-D/2+.02,C,.003);sca(m,W-.10,.055,0,H-.080,D/2-.030,7,t=.014);[sqr(m,x,H-.045,D/2-.011,.026) for x in np.linspace(-.5,.5,7)]
    for x,r,h in((-.44,.150,.27),(-.10,.130,.23),(.18,.110,.20),(.44,.135,.31)):pot_(m,x,.13,0,r,h,CPR if x==-.10 else STL,mat='brass' if x==-.10 else 'alu')
    bx(m,'oak',W-.10,.014,.014,0,.70,.02,C,.003);bx(m,'oak',W-.10,.014,.014,0,.66,.10,C,.003)
    for i in range(9):o=M();L(o,'alu',[(0,0),(.095,.0),(.125,.010),(.128,.022),(.122,.022),(.092,.007),(0,.007)],(0,0,0),STL,24);m.merge(o,(-.52+i*.075,.765,-.045),rx=pi/2,ry=pi/2-.10) if 0 else m.merge(o,(-.54+i*.066,.765,-.02),rz=pi/2-.12)
    for x,n,r in((.17,5,.080),(.36,4,.080),(.52,6,.060)):bowls_(m,x,.63,0,r,n)
    for x,r,h in((-.47,.085,.15),(-.25,.095,.17),(-.02,.075,.13)):pot_(m,x,1.07,0,r,h)
    for i in range(6):L(m,'alu',[(0,0),(.034,0),(.040,.095),(.0415,.095),(.036,.004),(0,.004)],(.20+(i%3)*.095,1.07,-.06+.12*(i//3)),STL,14)
    L(m,'alu',[(0,0),(.05,0),(.062,.09),(.045,.15),(.030,.17),(.036,.20),(.032,.20),(0,.17)],(.53,1.07,0),STL,18,1)
    for x,r in((-.45,.12),(-.12,.10)):bx(m,'bamboo',.0,.0,.0,0,0,0) if 0 else L(m,'bamboo',[(0,.0),(r*.8,.0),(r*1.05,.10),(r*1.02,.105),(r*.75,.010),(0,.010)],(x,1.47,0),(.88,.72,.46),20)
    for x,c in((-.50,RD),(-.42,YL),(-.45,GN)):S(m,'gloss',.038,(x,1.52,.03 if c is GN else -.03),c,n=10)
    [S(m,'matte',.034,(x,1.515,z),(.80,.62,.40),n=9) for x,z in((-.15,.02),(-.09,-.02),(-.12,.05))]
    for x,c in((.15,(.80,.52,.16)),(.28,(.66,.18,.10)),(.41,(.44,.36,.20)),(.54,(.90,.86,.74))):L(m,'ceramic',[(0,0),(.050,0),(.056,.02),(.056,.12),(.042,.145),(.044,.16),(.036,.16),(0,.145)],(x,1.47,0),(.93,.90,.84),16,1);L(m,'gloss',[(.0572,.04),(.0572,.085)],(x,1.47,0),c,16)
    for i,x in enumerate((-.40,-.22,-.04,.14,.32)):T(m,'alu',[(x,1.415,D/2-.004),(x,1.40,D/2+.010),(x,1.17,D/2+.012)],.0040,6,STL,k=0);(L(m,'alu',[(0,-.012),(.026,-.004),(.036,.016),(.033,.016),(.022,0),(0,-.008)],(x,1.155,D/2+.014),STL,14) if i%2==0 else bx(m,'alu',.050,.075,.003,x,1.14,D/2+.012,STL,.001))
    return m
def hlstv():   # an iron stove on legs, a kettle on top, its pipe up to the ceiling
    m=M();W,D=.58,.46;H=2.30
    for s in(-1,1):
        for t in(-1,1):T(m,'black',[(s*(W/2-.05),.24,t*(D/2-.05)),(s*(W/2-.02),.10,t*(D/2-.02)),(s*(W/2+.01),0,t*(D/2+.005))],.018,8,IRN,k=3)
    bx(m,'black',W,.40,D,0,.43,0,IRN,.012);bx(m,'black',W+.06,.026,D+.06,0,.643,0,IRN,.008);bx(m,'black',W+.03,.022,D+.03,0,.232,0,IRN,.006)
    bx(m,'black',.32,.24,.020,-.07,.44,D/2+.006,(.11,.108,.105),.006);bx(m,'glow',.235,.115,.006,-.07,.465,D/2+.0135,(1.0,.42,.12),.001);[bx(m,'black',.010,.13,.012,-.07+x,.465,D/2+.018,IRN,.002) for x in np.linspace(-.095,.095,6)];bx(m,'black',.26,.012,.012,-.07,.402,D/2+.018,IRN,.002);T(m,'steel',[(.075,.40,D/2+.016),(.075,.40,D/2+.045),(.075,.47,D/2+.045)],.007,7,(.6,.6,.6),k=3)
    bx(m,'black',.32,.050,.018,-.07,.275,D/2+.005,(.11,.108,.105),.004);S(m,'steel',.010,(-.07,.275,D/2+.022),(.6,.6,.6),n=8);[S(m,'black',.008,(x,y,D/2),IRN,n=6) for x in(-W/2+.02,W/2-.02) for y in(.26,.61)]
    L(m,'black',[(.105,.656),(.105,.664),(.095,.668),(0,.668)],(-.13,0,.03),(.10,.098,.095),24)
    x,z=.17,-.12;L(m,'black',[(.090,.655),(.090,.675),(.066,.690),(.062,.695),(.062,1.35),(.067,1.352),(.067,1.375),(.062,1.377),(.062,1.90),(.067,1.902),(.067,1.925),(.062,1.927),(.062,H)],(x,0,z),IRN,22);cX(m,'black',.006,.17,x,1.10,z+.0,IRN);cy(m,'black',.020,.010,(x+.09,1.10,z),IRN,n=10,rz=pi/2) if 0 else None
    o=M();L(o,'alu',[(0,0),(.095,0),(.112,.025),(.115,.060),(.098,.105),(.060,.130),(.052,.134),(.050,.142),(.020,.152),(0,.154)],(0,0,0),STL,24,1);S(o,'black',.013,(0,.166,0),IRN,n=9);[T(o,'alu',[a,b],r,9,STL,k=0) for a,b,r in(((.095,.045,0),(.150,.085,0),.017),((.146,.081,0),(.180,.130,0),.012))];T(o,'black',[(-.075,.115,0),(-.080,.20,0),(-.03,.245,0),(.03,.245,0),(.080,.20,0),(.075,.115,0)],.0065,7,IRN,k=5);m.merge(o,(-.13,.668,.03),ry=.5);return m
# ---------- small things
def hlbas():   # a tall basket carried on the back, with two straps
    m=M();R=lambda t:.115+.125*t**.8;H=.62;n=26
    out(m,'bamboo',[[(R(t)*cos(a),H*t,R(t)*sin(a)) for a in np.linspace(0,2*pi,n*2+1)] for t in np.linspace(0,1,14)],(.80,.60,.36));su(m,'bamboo',[[((R(t)-.008)*cos(a),H*t,(R(t)-.008)*sin(a)) for a in np.linspace(0,2*pi,n+1)] for t in np.linspace(.03,1,6)],(.58,.42,.24),True);L(m,'bamboo',[(.11,.02),(0,.02)],(0,0,0),(.6,.44,.25),20)
    for i in range(n):a=i*2*pi/n;T(m,'bamboo',[((R(t)+.004)*cos(a),H*t,(R(t)+.004)*sin(a)) for t in np.linspace(0,1,6)],.0055,5,(.88,.68,.42))
    for j,t in enumerate(np.linspace(.04,.97,15)):ring(m,'bamboo',R(t)+.006,.0058,(0,H*t,0),(.74,.54,.31) if j%2 else (.90,.71,.44),n=40,q=5)
    ring(m,'bamboo',R(1)+.004,.013,(0,H,0),(.70,.50,.28),n=44,q=7);[T(m,'cord',[(s*.07,H*.88,-R(.88)-.006),(s*.10,H*.72,-R(.88)-.075),(s*.095,H*.42,-R(.5)-.070),(s*.06,H*.16,-R(.16)-.005)],.011,7,(.72,.30,.22),k=5) for s in(-1,1)];return m
def hang_(m,x,w,l,y,C,B,seed=0,z=.075):   # a shawl over a rail, its patterned end in front
    def f(u,v,e=0.):   # v runs down from the rail
        a=.012*sin(u*21+seed)*min(1,v*3)+.006*sin(u*47+seed*2)*min(1,v*2);k=1-.05*min(1,v*2.2);return (x+u*k,y-v if v>0 else y+.0,z+.024+a+e)
    us=np.linspace(-w/2,w/2,17);su(m,'wool',[[f(u,v) for v in np.linspace(l,0,9)] for u in us],C);su(m,'wool',[[(f(u,v)[0],f(u,v)[1],z-.024+.4*(f(u,v)[2]-z-.024)) for v in np.linspace(0,l*.86,6)] for u in us],C)
    su(m,'wool',[[(x+u,y+.024*sin(t),z+.024*cos(t)) for t in np.linspace(0,pi,6)] for u in us],C)
    for a,b,c in B:su(m,'wool',[[f(u,v,.0016) for v in(l*b,l*a)] for u in us],c)
    p,q=B[0][:2];n=max(3,round(w/.095))
    for i in range(n):
        c=-w/2+(i+.5)*w/n
        for j,(k,v) in enumerate(((.90,.24),(.60,.60),(.30,.94))):su(m,'wool',[[f(c+w/n/2*k*s,l*(p+q)/2+l*(q-p)/2*.9*v*e,.0030+j*.0007) for e in(1,-1)] for s in(-1,1)],(YL,GN if B[0][2] is not GN else RD,WHT)[j])
    for u in np.linspace(-w/2+.006,w/2-.006,round(w/.016)):g=f(u,l-.002);pb9(m,'wool',.0045,.055,.004,g[0],g[1]-.026,g[2],C)
def hlsha():
    m=M();W=1.36;bx(m,'oak',W,.085,.022,0,1.02,.011,CD,.004);[sqr(m,x,1.02,.022,.026) for x in np.linspace(-.56,.56,9)];cX(m,'oak',.020,W-.10,0,.955,.075,CL)
    for s in(-1,1):bx(m,'oak',.026,.060,.085,s*(W/2-.05),.96,.045,CD,.004)
    hang_(m,-.42,.40,.80,.957,(.90,.86,.76),((.70,.86,RD),(.655,.68,GN),(.88,.905,GN)),0);hang_(m,.03,.38,.74,.957,(.42,.40,.38),((.70,.86,(.62,.13,.12)),(.655,.68,YL),(.88,.905,YL)),2);hang_(m,.46,.38,.84,.957,(.50,.13,.14),((.70,.86,BL),(.655,.68,YL),(.88,.905,YL)),4)
    M2=M();[M2.add(k,np.asarray(q[0],float)-[0,.55,0],*q[1:]) for k,l in m.p.items() for q in l];return M2
def lan_(m,y0,w=.20,h=.30,x=0.,z=0.):   # a lantern of cedar strips round warm paper, y0 its foot
    for s in(-1,1):
        for t in(-1,1):bx(m,'oak',.018,h,.018,x+s*w/2,y0+h/2,z+t*w/2,CD,.003)
    for y,e in((.010,.020),(h-.010,.020),(h*.30,.010),(h*.70,.010)):
        for s in(-1,1):bx(m,'oak',w,e,.012,x,y0+y,z+s*w/2,CD,.002);bx(m,'oak',.012,e,w,x+s*w/2,y0+y,z,CD,.002)
    bx(m,'glow',w-.012,h-.03,w-.012,x,y0+h/2,z,(1.,.86,.62),.002)
    for ry in range(4):o=M();sqr(o,0,h/2,w/2+.002,.050,CD,CK,.006);[bx(o,'oak',.010,h-.03,.008,e*w*.25,h/2,w/2+.001,CD,.001) for e in(-1,1)];m.merge(o,(x,y0,z),ry=ry*pi/2)
    bx(m,'oak',w+.07,.018,w+.07,x,y0+h+.008,z,CD,.004);o=M();L(o,'oak',[((w+.05)*.70,h+.016),(.03,h+.075),(0,h+.075)],(0,0,0),CD,4);m.merge(o,(x,y0,z),ry=pi/4);bx(m,'oak',w+.035,.014,w+.035,x,y0-.006,z,CD,.004)
def hllan():m=M();lan_(m,-.78);T(m,'black',[(0,-.41,0),(0,-.02,0)],.006,6,IRN);L(m,'oak',[(0,-.03),(.045,-.03),(.055,-.012),(.055,0)],(0,0,0),CD,18);return m
def hlcei():m=M();lan_(m,-.235,.30,.13);bx(m,'oak',.12,.030,.12,0,-.015,0,CD,.004);return m
def hlsco():m=M();bx(m,'oak',.11,.34,.020,0,0,.010,CD,.004);sqr(m,0,.125,.020,.030);lan_(m,-.13,.115,.20,0,.095);bx(m,'oak',.020,.020,.10,0,.115,.055,CD,.002);return m
def hlapp():   # a wooden crate of apples
    m=M();W,D,H=.50,.34,.27;rg=np.random.default_rng(5)
    for s in(-1,1):
        for y in(.045,.135,.225):bx(m,'pine',W,.072,.012,0,y,s*D/2,(.96,.80,.58),.002)
        for y in(.045,.135,.225):bx(m,'pine',.014,.072,D-.02,s*(W/2-.02),y,0,(.92,.76,.54),.002)
        for t in(-1,1):bx(m,'pine',.028,H-.01,.028,s*(W/2-.042),H/2,t*(D/2-.022),(.88,.70,.48),.002)
    bx(m,'pine',W-.03,.012,D-.02,0,.012,0,(.8,.64,.44),.001)
    for k,(nx,nz) in enumerate(((6,4),(5,3),(3,2))):
        for i in range(nx):
            for j in range(nz):
                x,z=(i-(nx-1)/2)*.072+rg.normal()*.004,(j-(nz-1)/2)*.074+rg.normal()*.004;y=.205+k*.050+rg.normal()*.003;c=[(.70,.11,.09),(.78,.20,.10),(.62,.09,.10),(.84,.48,.16)][rg.integers(4)];r=.037+rg.uniform(-.002,.003);L(m,'gloss',[(0,-r*.80),(r*.5,-r*.86),(r*.90,-r*.35),(r*1.0,r*.15),(r*.80,r*.68),(r*.38,r*.86),(r*.10,r*.66),(0,r*.62)],(x,y,z),c,11,1);T(m,'oak',[(x,y+r*.6,z),(x+.004,y+r*1.12,z+.002)],.0018,4,(.35,.24,.14))
    return m
def hlnut():   # a carved bowl of walnuts and dried apricots
    m=M();rg=np.random.default_rng(3);L(m,'oak',[(0,0),(.075,0),(.085,.012),(.135,.045),(.165,.075),(.160,.078),(.128,.054),(.08,.022),(0,.018)],(0,0,0),CD,32,1)
    for i in range(46):
        a,r=rg.uniform(0,2*pi),.125*rg.uniform(0,1)**.5;x,z=r*cos(a),r*sin(a);y=.030+.050*(r/.125)**2*.8+.030*(1-r/.125)+.012*rg.random()
        if x>.01:S(m,'matte',.0165,(x,y+.008,z),tuple(np.array((.66,.47,.28))*rg.uniform(.9,1.12)),sy=.92,n=8)
        else:S(m,'matte',.0185,(x,y+.006,z),tuple(np.array((.90,.46,.13))*rg.uniform(.9,1.08)),sy=.45,n=8)
    return m
# ---------- beds and folded wool
def hlbed(w=1.55,l=2.03):
    m=M();C=CD;X=w/2+.045;z0,z1=-l/2-.045,l/2+.045;Hh=1.16
    for z,h in((z0,Hh-.05),(z1,.62)):
        for s in(-1,1):bx(m,'oak',.080,h,.080,s*X,h/2,z,C,.006);pyr(m,s*X,h,z,.074,.045);bx(m,'oak',.098,.03,.098,s*X,h*.55,z,C,.004)
        bx(m,'oak',2*X-.08,.15,.034,0,.30,z,C,.004)
    for s in(-1,1):bx(m,'oak',.034,.15,l,s*X,.30,0,C,.004)
    n=3 if w>1.3 else 2;q=(2*X-.08)/n;bx(m,'oak',2*X-.08,.07,.036,0,.90,z0,C,.004);bx(m,'oak',2*X-.08,.05,.034,0,.44,z0,C,.004)
    for i in range(n):x=-(X-.04)+(i+.5)*q;pan(m,q-.006,.40,x,.665,z0+.016,C,s=.12);bx(m,'oak',q-.02,.38,.010,x,.665,z0-.008,C,.002)
    k=24;f=lambda u:.945+.155*(1-abs(u)**1.6)+.018*abs(sin(u*5.5*pi))
    for i in range(k):a,b=-1+2*i/k,-1+2*(i+1)/k;upr(m,'oak',[(a*(X-.04),.93),(b*(X-.04),.93),(b*(X-.04),f(b)),(a*(X-.04),f(a))],z0-.013,.026,C,.0004)
    sqr(m,0,1.01,z0+.013,.055);[sqr(m,s*w*.20,.995,z0+.013,.036) for s in(-1,1)];o=M();pan(o,2*X-.09,.17,0,.47,0,C,s=.05);[sqr(o,x*w,.47,-.013,.045) for x in(-.3,.3)];m.merge(o,(0,0,z1+.012));bx(m,'oak',2*X-.09,.16,.010,0,.47,z1-.010,C,.002);bx(m,'oak',2*X-.08,.035,.05,0,.572,z1,C,.006)
    bx(m,'cotton',w-.01,.23,l-.02,0,.44,0,(.94,.92,.87),.045);wool_(m,w,l*.74,.572,z0=l*.13-.01,drop=.22);bx(m,'cotton',w+.028,.030,.24,0,.578,-l*.24-.115+.0,(.96,.95,.92),.012)
    for s in((-1,1) if w>1.3 else (0,)):o=M();cush(o,.62,.15,.40,(0,0,0),C=(.96,.95,.91),mat='cotton',puff=.045);m.merge(o,(s*w*.245,.625,-l/2+.235),rx=.14)
    return m
def hlfol():   # wool blankets folded in a pile
    m=M();y=0.
    for i,(c,b) in enumerate((((.90,.86,.76),RD),((.40,.38,.36),YL),((.56,.15,.14),WHT),((.24,.36,.30),YL))):
        w,d,h=.54-.02*i,.38-.012*i,.062;o=M()
        for k in range(3):bx(o,'wool',w,h/3-.001,d-.004*k,0,h/6+k*h/3,.002*k,c,.009)
        for x in(-.17,-.135,.135,.17):bx(o,'wool',.018,h+.003,d+.003,x,h/2,.001,b,.009)
        m.merge(o,(.008*(-1)**i,y,0),ry=.03*(-1)**i);y+=h
    return m
_W=['#ffffff','#e0b98c','#c08a60','#7b5a48','#4a3a34'];_L=['#efe6d3','#8a857c','#7a2f2b','#33506b','#4d6a4f','#b98a3c'];_n='Himalayan stone and cedar'
add12(_n,'Seating',[('hl_sof','Carved cedar settle with wool cushions','sofa couch bench two seat '+_k,hlsof,_L),('hl_arm','Carved cedar armchair','chair wool cushion '+_k,lambda:hlsof(.78),_L),('hl_chr','Cedar dining chair','side chair carved back '+_k,hlchr,_L),('hl_sto','Low stool with a cord seat','small footstool woven rope '+_k,hlsto,_W),('hl_mat','Long floor cushion with bolsters','floor seat mattress lounge wool '+_k,hlmat,_L)])
add12(_n,'Tables',[('hl_low','Low carved table','coffee table floor '+_k,hllow,_W),('hl_tab','Cedar dining table','long kitchen table six '+_k,hltab,_W),('hl_nst','Bedside table with a carved drawer','nightstand '+_k,lambda:hlchd(.46,.56,2),_W)])
add12(_n,'Storage',[('hl_che','Cedar chest with three carved panels','blanket box trunk '+_k,hlche,_W),('hl_chd','Chest of drawers with carved squares','dresser '+_k,hlchd,_W),('hl_cup','Tall carved cupboard','wardrobe armoire closet '+_k,hlcup,_W),('hl_bas','Tall basket for the back','carrying basket pack straps harvest bamboo '+_k,hlbas,['#ffffff'])])
add12(_n,'Kitchen',[('hl_dre','Open rack of pots and plates','kitchen shelf steel copper bowls cups ladles '+_k,hldre,_W)])
add12(_n,'Beds',[('hl_bed','Carved cedar bed with a wool blanket','double bed queen '+_k,hlbed,_L),('hl_be2','Narrow carved cedar bed with a wool blanket','single twin bed '+_k,lambda:hlbed(.98),_L)])
add12(_n,'Heating and cooling',[('hl_stv','Iron room stove with a kettle','wood burning fire pipe hearth '+_k,hlstv,['#ffffff'])])
add12(_n,'Art studio',[('hl_lom','Big handloom with a half-woven shawl','weaving frame loom wool craft shuttle '+_k,hllom,_W)])
add12(_n,'Soft things',[('hl_fol','Pile of striped wool blankets','folded throw linen '+_k,hlfol,['#ffffff'])])
add12(_n,'Food',[('hl_app','Crate of mountain apples','fruit orchard harvest wooden box '+_k,hlapp,['#ffffff']),('hl_nut','Bowl of walnuts and dried apricots','snack fruit '+_k,hlnut,['#ffffff'])])
add12(_n,'Lamps',[('hl_sco','Cedar lantern on the wall','sconce wall light '+_k,hlsco,_W)],'w');add12(_n,'Lamps',[('hl_lan','Hanging cedar lantern','pendant light '+_k,hllan,_W),('hl_cei','Cedar lantern close to the ceiling','flush light '+_k,hlcei,_W)],'c')
add12(_n,'Wall art',[('hl_sha','Three wool shawls on a rail','textile weaving wall hanging fringe '+_k,hlsha,_W)],'w')
LAMP.update(hl_lan=(2,1.5),hl_cei=(2,1.5),hl_sco=(2,.8),hl_stv=(0,.8))
KIT2+=KIT12[K119:]
