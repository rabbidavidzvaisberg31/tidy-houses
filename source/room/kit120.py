"""For the sandstone courtyard house: turned and painted wood, string beds, a swing bench, low tables and floor seats, clay water pots, a block printing table. Everyday things only. Our own designs."""
from math import pi,sin,cos
_t=open(__file__.replace('kit2.py','kit119.py')).read();exec(_t[_t.index('_t=open'):_t.index('K119=')])   # surf, out, bx, spl, su
K120=len(KIT12);_k='rajasthan indian india haveli courtyard sandstone carved '
WD=(.74,.47,.29);WK=(.50,.30,.18);WL=(.90,.66,.42);BRS=(.90,.68,.32);WHT=(.95,.93,.87);CLY=(.78,.42,.27)
RD,GN,YL,BL,OR=(.66,.16,.13),(.17,.40,.30),(.90,.64,.18),(.17,.30,.52),(.86,.42,.14)
_cz=cZ
def cZ(m,mat,r,h,x,y,z,C=(1,1,1)):_cz(m,mat,r,h,x,y,z-h/2,C)
def leg(m,x,z,y0,y1,r,C=WD,bands=(RD,YL,GN),mat='oak'):   # a turned leg with painted rings
    h=y1-y0;P=[(0,0),(.62,0),(.74,.03),(.50,.10),(.95,.26),(.98,.33),(.60,.43),(.86,.47),(.86,.52),(.56,.56),(.66,.72),(.92,.86),(.98,.92),(.98,1),(0,1)];L(m,mat,[(a*r,b*h) for a,b in P],(x,y0,z),C,14,1)
    for i,(t,q) in enumerate(((.495,.88),(.295,.985),(.93,.995))):L(m,'matte',[(q*r,-.010),(q*r+.0022,-.008),(q*r+.0022,.008),(q*r,.010)],(x,y0+t*h,z),bands[i%len(bands)],14)
def jal(m,w,h,x,y,z,C=WD,p=.075,t=.007,fr=.032,d=.020):   # a frame filled with slanting bars both ways
    for s in(-1,1):bx(m,'oak',fr,h,d,x+s*(w-fr)/2,y,z,C,.003);bx(m,'oak',w-2*fr,fr,d,x,y+s*(h-fr)/2,z,C,.003)
    W,H=w-2*fr,h-2*fr;n=max(1,round(W/p));q=W/n;k=max(1,round(H/q));r=H/k;f=lambda i,j,s:(x+s*(-W/2+q*i),y-H/2+r*j,z)
    for i in range(-k+1,n):
        a,b=max(0,-i),min(k,n-i)
        if b>a:
            for s in(1,-1):T(m,'oak',[f(i+a,a,s),f(i+b,b,s)],t,4,C,k=0)
def flo(m,mat,f,u,v,s,C,C2,e=.0024):   # a printed flower with four petals; f places a point of the cloth, e above it
    for i in range(4):
        a=i*pi/2;c,d=cos(a),sin(a);P=np.array([f(u+s*(c*p-d*q),v+s*(d*p+c*q),e) for p,q in((.06,0),(.60,.34),(1.08,0),(.60,-.34))]);n=np.cross(P[1]-P[0],P[2]-P[0]);F=np.array([[0,1,2],[0,2,3]]);F=F if n[1]>0 or abs(n[1])<1e-9 and n[2]>0 else F[:,::-1];n=n/np.linalg.norm(n);n=n if F[0][1]==1 else -n;m.add(mat,P,F,np.zeros((4,2)),C,np.tile(n,(4,1)))
    su(m,mat,[[f(u+s*.20*a,v+s*.20*b,e+.0006) for b in(1,-1)] for a in(-1,1)],C2)
def arc(m,w,h,x,y,z,n=5,C=WD,t=.022,mat='oak',rise=.6):   # a board with its lower edge cut to a scalloped arch; y its upper edge, h its height at the ends
    c=pi*(np.arange(n)+.5)/n;r=w/2;R=h*rise;q=min(r*2.0/n,R*.7);X=(r-q*.9)*np.cos(c);Y=y-h+(R-q)*np.sin(c)
    def f(u):d=q*q-(u-X)**2;v=np.where(d>0,Y+np.sqrt(np.maximum(d,0)),-9);return max(y-h,float(v.max()))
    us=np.linspace(-r,r,8*n+1)
    for a,b in zip(us,us[1:]):upr(m,mat,[(x+a,f(a)),(x+b,f(b)),(x+b,y),(x+a,y)],z,t,C,.0003)
def ros(m,x,y,z,s,C=WL,C2=WK):   # a carved flower on wood: two squares over each other and a knob
    for a in(0,pi/4):o=M();bx(o,'oak',s*1.42,s*1.42,.006,0,0,.003,C2 if a else C,.002);m.merge(o,(x,y,z+(.002 if a else 0)),rz=a)
    S(m,'oak',s*.30,(x,y,z+.007),C,n=8,sy=1)
def bol(m,x,y,z,l,r,C,ax='x',mat='cotton',B=YL):   # a round bolster with gathered ends
    o=M();L(o,mat,[(0,-l/2),(r*.30,-l/2-.004),(r*.80,-l/2+.012),(r,-l/2+.05),(r*1.02,0),(r,l/2-.05),(r*.80,l/2-.012),(r*.30,l/2+.004),(0,l/2)],(0,0,0),C,20,1)
    for s in(-1,1):S(o,mat,r*.16,(0,s*(l/2+.004),0),B,n=8);L(o,mat,[(r+.001,-.012),(r+.004,-.010),(r+.004,.010),(r+.001,.012)],(0,s*(l/2-.065),0),B,20)
    m.merge(o,(x,y,z),rz=pi/2) if ax=='x' else m.merge(o,(x,y,z),rx=pi/2)
def pil(m,w,d,h,x,y,z,C=(1,1,1),mat='cotton',B=None,rx=0.,ry=0.):
    o=M();cush(o,w,h,d,(0,0,0),C=C,mat=mat,puff=h*.32);B and [flo(o,mat,lambda u,v,e:(u,h*.80+e-.35*h*((u/w*2)**2+(v/d*2)**2)*.8,v),a*w*.2,b*d*.2,.032,B,YL) for a in(-1,1) for b in(-1,1)];m.merge(o,(x,y,z),rx=rx,ry=ry)
# ---------- seats
def hvset(w=1.72):   # settle: turned legs, a back of slanting bars, a loose cushion
    m=M();d=.70;X=w/2-.045
    for s in(-1,1):leg(m,s*X,d/2-.05,0,.40,.040);leg(m,s*X,-d/2+.05,0,.40,.040);bx(m,'oak',.055,.050,d-.06,s*X,.615,.010,WD,.012);leg(m,s*X,d/2-.06,.40,.60,.028);bx(m,'oak',.046,.030,d-.12,s*X,.415,0,WD,.003)
    bx(m,'oak',w,.075,d,0,.375,0,WD,.006);[ros(m,x,.375,d/2,.022) for x in np.linspace(-X+.10,X-.10,3 if w<1 else 7)]
    o=M();jal(o,w-.03,.50,0,.25,0,WD,.080);bx(o,'oak',w+.02,.045,.045,0,.515,0,WD,.010);n=1 if w<1 else 3
    for i in range(n):x=(i-(n-1)/2)*.42;u=np.linspace(-1,1,11);[upr(o,'oak',[(x+a*.17,.53),(x+b*.17,.53),(x+b*.17,.535+.075*(1-b*b)),(x+a*.17,.535+.075*(1-a*a))],-.010,.020,WD,.0003) for a,b in zip(u,u[1:])];ros(o,x,.565,.010,.022)
    for s in(-1,1):leg(o,s*(w/2-.02),0,0,.54,.026)
    m.merge(o,(0,.41,-d/2+.085),rx=-.13);k=max(1,round(w/.86))
    for i in range(k):q=(w-.13)/k;o=M();cush(o,q-.006,.095,d-.11,(0,0,0),C=(1,1,1),mat='cotton',puff=.018);m.merge(o,((i-(k-1)/2)*q,.462,.028))
    for s in((-1,1) if w>1 else (0,)):pil(m,.42,.36,.10,s*(w/2-.36),.665,-d/2+.215,(.94,.86,.70),B=RD,rx=1.28)
    return m
def hvchr():   # dining chair with a woven seat
    m=M();w,d=.45,.44;X=w/2-.022
    for s in(-1,1):leg(m,s*X,d/2-.03,0,.44,.024);T(m,'oak',[(s*X,0,-d/2+.035),(s*X,.45,-d/2+.03),(s*X,.98,-d/2-.045)],.018,8,WD,k=0);S(m,'oak',.024,(s*X,.99,-d/2-.046),WD,n=10)
    for y in(.16,.24):cX(m,'oak',.010,w-.05,0,y,d/2-.03,WD);[cZ(m,'oak',.010,d-.06,s*X,y+.03,0,WD) for s in(-1,1)]
    bx(m,'oak',w,.040,.034,0,.435,d/2-.022,WD,.004);bx(m,'oak',w,.040,.034,0,.435,-d/2+.030,WD,.004);[bx(m,'oak',.034,.040,d-.05,s*(w/2-.017),.435,0,WD,.004) for s in(-1,1)]
    bx(m,'cotton',w-.055,.022,d-.065,0,.448,.002,(1,1,1),.004);n=9;q=(w-.06)/n
    for i in range(n):bx(m,'cotton',q*.5,.004,d-.07,-(w-.06)/2+(i+.5)*q,.460,.002,(.92,.92,.92) if i%2 else (.78,.78,.78),.001)
    o=M();jal(o,w-.075,.29,0,.70,0,WD,.060,.006,.026,.018);m.merge(o,(0,.02,-d/2+.080),rx=-.125);bx(m,'oak',w-.03,.045,.022,0,.945,-d/2-.038,WD,.008);ros(m,0,.945,-d/2-.026,.020);return m
def web(m,w,d,y,C=(.93,.86,.70),C2=(.80,.66,.44),n=None,t=.0038):   # string woven slantwise across a frame, seen as stepped squares
    n=n or max(6,round(w/.034));k=round(n*d/w);qx,qz=w/n,d/k
    for i in range(n):
        for j in range(k):
            a=max(abs(i-(n-1)/2)%8,abs(j-(k-1)/2)%8);c=C if int(a)%4<2 else C2;al=(i+j)%2;pb9(m,'cotton',qx*(.94 if al else .60),t*2,qz*(.60 if al else .94),-w/2+(i+.5)*qx,y+(.0016 if al else -.0016),-d/2+(j+.5)*qz,c)
    pb9(m,'cotton',w,.003,d,0,y-.004,0,tuple(np.array(C2)*.72))
def hvmch():   # low chair with a string seat
    m=M();w,d=.56,.54;X=w/2-.03;Z=d/2-.03
    for s in(-1,1):leg(m,s*X,Z,0,.34,.030);leg(m,s*X,-Z,0,.34,.030);cZ(m,'oak',.021,d-.03,s*X,.285,0,WD);cX(m,'oak',.021,w-.03,0,.285,s*Z,WD)
    web(m,w-.085,d-.085,.297);o=M()
    for s in(-1,1):leg(o,s*X,0,0,.52,.024);S(o,'oak',.028,(s*X,.54,0),WD,n=10)
    for y in(.12,.46):cX(o,'oak',.013,w-.07,0,y,0,WD)
    for i in range(7):x=(i-3)*.068;L(o,'oak',[(0,0),(.007,0),(.012,.06),(.006,.12),(.013,.17),(.006,.22),(.012,.28),(.007,.34),(0,.34)],(x,.12,0),WL,8,1)
    m.merge(o,(0,.32,-Z),rx=-.14);return m
def hvtak(w=2.02,d=.98):   # a low platform with a mattress and bolsters, for sitting and for resting
    m=M();X,Z=w/2-.055,d/2-.055
    for x in(-X,0,X):
        for z in(-Z,Z):leg(m,x,z,0,.26,.050)
    bx(m,'oak',w,.085,d,0,.295,0,WD,.006);arc(m,X-.06,.075,-X/2,.255,d/2-.020,5);arc(m,X-.06,.075,X/2,.255,d/2-.020,5);[ros(m,x,.297,d/2,.024) for x in np.linspace(-X,X,9)]
    bx(m,'cotton',w-.05,.11,d-.05,0,.392,0,(1,1,1),.035);f=lambda u,v,e:(u,.4475+e,v)
    for s in(-1,1):su(m,'cotton',[[f(x,s*(d/2-.13)+e,.0012) for e in(.012,-.012)] for x in(-w/2+.09,w/2-.09)],RD);su(m,'cotton',[[f(s*(w/2-.13)+e,z,.0012) for z in(d/2-.09,-d/2+.09)] for e in(-.012,.012)],RD)
    for i in range(9):
        for j in range(3):flo(m,'cotton',f,(i-4)*.19,(j-1)*.22,.044,RD if (i+j)%2 else BL,YL)
    bol(m,0,.555,-d/2+.13,1.30,.108,(.70,.20,.15));bol(m,-w/2+.17,.550,.08,.54,.100,(.20,.36,.50),'z');bol(m,w/2-.17,.550,.08,.54,.100,(.20,.36,.50),'z');return m
def hvcus():   # three flat floor cushions
    m=M();pil(m,.62,.62,.13,0,.07,0,(1,1,1),B=RD);pil(m,.58,.58,.12,.05,.185,.02,(.90,.72,.42),B=GN,ry=.12);bol(m,.0,.31,-.10,.56,.085,(.68,.22,.16));return m
def hvswg():   # a broad swing seat on brass rods, in its own frame
    m=M();W,D,H=2.16,.92,2.12;X=W/2-.05
    for s in(-1,1):
        for z in(-1,1):T(m,'oak',[(s*X,.05,z*(D/2-.06)),(s*X,H-.12,z*.06)],.036,10,WD,k=0);S(m,'oak',.052,(s*X,.052,z*(D/2-.06)),WK,sy=.95,n=12)
        bx(m,'oak',.075,.075,D,s*X,.085,0,WD,.010);bx(m,'oak',.050,.060,.52,s*X,1.02,0,WD,.006);bx(m,'oak',.13,.12,.24,s*X,H-.10,0,WD,.008);S(m,'oak',.055,(s*X,H-.005,0),WL,n=12)
        for y in(.62,1.40):ring(m,'matte',.041,.006,(s*X,y,(D/2-.06)*(1-(y-.05)/(H-.17))+.06*(y/H)),RD,14)
    bx(m,'oak',W-.06,.105,.085,0,H-.075,0,WD,.008);arc(m,W-.22,.12,0,H-.125,.012,11,WD,.024);[ros(m,x,H-.075,.0425,.026) for x in np.linspace(-.84,.84,9)]
    w,d,y=1.56,.62,.44;bx(m,'oak',w,.055,d,0,y,0,WD,.008);[ros(m,x,y,d/2,.018) for x in np.linspace(-.7,.7,9)]
    for z,h in((-d/2+.03,.36),):
        bx(m,'oak',w-.02,.050,.040,0,y+h+.045,z-.03,WD,.010)
        for i in range(15):o=M();L(o,'oak',[(0,0),(.012,0),(.018,.04),(.010,.10),(.019,.17),(.010,.24),(.017,.31),(.010,h),(0,h)],(0,0,0),(WL,WD)[i%2],10,1);m.merge(o,((i-7)*.100,y+.025,z),rx=-.085)
    for s in(-1,1):bx(m,'oak',.045,.040,d-.04,s*(w/2-.03),y+.245,.0,WD,.010);[L(m,'oak',[(0,0),(.012,0),(.018,.05),(.010,.11),(.017,.17),(.010,.22),(0,.22)],(s*(w/2-.03),y+.025,z),WL,10,1) for z in(-.14,.02,.18)]
    for s in(-1,1):
        for z in(-1,1):
            a=np.array((s*(w/2-.045),y+.03,z*(d/2-.05)));b=np.array((s*(w/2-.045),H-.14,z*.030));n=6
            for i in range(n):p,q=a+(b-a)*i/n,a+(b-a)*(i+1)/n;T(m,'brass',[tuple(p+(q-p)*.06),tuple(q-(q-p)*.06)],.0052,6,BRS,k=0);S(m,'brass',.013,tuple(q),BRS,n=8)
            L(m,'brass',[(0,-.004),(.022,-.004),(.022,.004),(.010,.012),(0,.030)],tuple(a),BRS,12)
    bx(m,'cotton',w-.10,.075,d-.08,0,y+.064,.012,(1,1,1),.026);[flo(m,'cotton',lambda u,v,e:(u,y+.1018+e,v),(i-4)*.155,.012+(j-.5)*.24,.040,RD if (i+j)%2 else BL,YL) for i in range(9) for j in range(2)];[pil(m,.38,.32,.10,s*.52,y+.255,-d/2+.12,(.68,.22,.16),B=YL,rx=1.35) for s in(-1,1)];return m
# ---------- beds
def hvbed(w=1.55,l=2.03):
    m=M();X=w/2+.05;z0,z1=-l/2-.05,l/2+.05
    for s in(-1,1):leg(m,s*X,z0,0,.52,.050);leg(m,s*X,z0,.52,1.14,.040);S(m,'oak',.046,(s*X,1.18,z0),WL,n=12);leg(m,s*X,z1,0,.60,.050);S(m,'oak',.046,(s*X,.635,z1),WL,n=12);bx(m,'oak',.040,.13,l,s*X,.31,0,WD,.005)
    for z in(z0,z1):bx(m,'oak',2*X-.06,.13,.040,0,.31,z,WD,.005)
    jal(m,2*X-.09,.44,0,.72,z0,WD,.085);bx(m,'oak',2*X-.07,.045,.045,0,.955,z0,WD,.008);u=np.linspace(-1,1,29);g=lambda a:.975+.17*(1-abs(a)**1.8)
    for a,b in zip(u,u[1:]):upr(m,'oak',[(a*(X-.05),.97),(b*(X-.05),.97),(b*(X-.05),g(b)),(a*(X-.05),g(a))],z0-.013,.026,WD,.0003)
    for i in range(5 if w>1.3 else 3):x=(i-(2 if w>1.3 else 1))*.25;ros(m,x,1.03+(.03 if x==0 else 0),z0+.013,.045 if x==0 else .030,WL,WK)
    for s in((-1,0,1) if w>1.3 else (0,)):jal(m,(2*X-.09)/(3 if w>1.3 else 1),.16,s*(2*X-.09)/3,.46,z1,WD,.070,.006)
    bx(m,'oak',2*X-.07,.035,.045,0,.555,z1,WD,.008);bx(m,'cotton',w-.01,.22,l-.02,0,.44,0,(.95,.93,.88),.045)
    a_=w/2+.012;y=.562;U=w/2+.21;hl=l*.74;zc=l*.13-.01
    def hg(u,t,e=0.):
        d=abs(u)-a_;r=.045;s=np.sign(u)
        if d<=-r:return (u,y+e,zc+t)
        if d<=0:k=(d+r)/r*pi/2;return (s*(a_-r+(r+e)*sin(k)),y-r+(r+e)*cos(k),zc+t)
        return (s*(a_+e+.005*sin(t*13)*min(1,d*8)),y-r-d,zc+t)
    us=np.r_[np.linspace(-U,-a_,4),np.linspace(-a_+.02,-a_+.05,3),np.linspace(-a_+.12,a_-.12,7),np.linspace(a_-.05,a_-.02,3),np.linspace(a_,U,4)];su(m,'cotton',[[hg(u,t) for t in np.linspace(hl/2,-hl/2,12)] for u in us],(1,1,1))
    for p,q,c in((.035,.060,RD),(.150,.162,RD),(.070,.076,BL)):su(m,'cotton',[[hg(u,t,.0016) for t in(hl/2-hl*p,hl/2-hl*q)] for u in us],c)
    n=max(3,round(2*(a_-.08)/.17));k=round(hl*.80/.17)
    for i in range(n):
        for j in range(k):
            u=-(a_-.08)+(i+.5)*2*(a_-.08)/n;t=-hl/2+.09+j*.17;flo(m,'cotton',hg,u,t,.046 if (i+j)%2 else .028,RD if (i+j)%2 else BL,YL)
    for i in range(round(2*(a_-.05)/.10)):flo(m,'cotton',hg,-(a_-.05)+.05+i*.10,hl/2-hl*.110,.036,(BL,RD)[i%2],YL)
    bx(m,'cotton',w+.028,.030,.24,0,.568,-l*.24-.115,(.96,.95,.92),.012)
    for s in((-1,1) if w>1.3 else (0,)):pil(m,.62,.40,.15,s*w*.245,.615,-l/2+.235,(.96,.95,.91),rx=.14)
    return m
def hvchp():   # a light string bed: four turned legs, a frame, woven cord; a folded quilt on it
    m=M();w,l=.92,1.92;X,Z=w/2-.035,l/2-.035
    for s in(-1,1):
        for z in(-Z,Z):leg(m,s*X,z,0,.50,.042)
        cZ(m,'oak',.024,l-.05,s*X,.405,0,WD);cX(m,'oak',.024,w-.05,0,.405,s*Z,WD)
    web(m,w-.10,l-.42,.417);o=M()
    for i in range(16):T(m,'cotton',[(-w/2+.075+i*(w-.15)/15,.417,l/2-.250),(-w/2+.075+i*(w-.15)/15,.415,l/2-.050)],.0032,4,(.93,.86,.70),k=0)
    cX(m,'cotton',.009,w-.12,0,.417,l/2-.250,(.80,.66,.44));z=-l/2+.13;pb9(m,'cotton',w-.10,.006,.15,0,.415,-l/2+.125,(.86,.76,.56))
    for i,c in enumerate(((1,1,1),(.92,.92,.92),(1,1,1))):bx(m,'cotton',.62-.01*i,.040,.40,0,.442+.039*i,-l/2+.30,c,.014)
    [flo(m,'cotton',lambda u,v,e:(u,.5405+e,v),(i-1.5)*.14,-l/2+.30+(j-1)*.115,.036,RD if (i+j)%2 else BL,YL) for i in range(4) for j in range(3)];return m
# ---------- tables and storage
def hvlow(w=.62,d=.62,h=.32):   # low table with painted flowers
    m=M();X,Z=w/2-.045,d/2-.045;xs=(-X,X) if w<1 else (-X,0,X)
    for x in xs:
        for z in(-Z,Z):leg(m,x,z,0,h-.05,.034)
    bx(m,'oak',w,.028,d,0,h-.014,0,WD,.005)
    for s in(-1,1):arc(m,w-.10,.070,0,h-.028,s*(d/2-.040),7 if w<1 else 13);o=M();arc(o,d-.10,.070,0,0,0,7);m.merge(o,(s*(w/2-.040),h-.028,0),ry=pi/2)
    f=lambda u,v,e:(u,h+e,v);n=1 if w<1 else 3
    for i in range(n):
        x=(i-(n-1)/2)*.36;flo(m,'matte',f,x,0,.105,RD,YL,.0014);[flo(m,'matte',f,x+a*.115,b*.115,.045,GN,YL,.0014) for a in(-1,1) for b in(-1,1)]
    for s in(-1,1):
        su(m,'matte',[[f(x,s*(d/2-.050)+e,.0006) for e in(.006,-.006)] for x in(-w/2+.044,w/2-.044)],YL);su(m,'matte',[[f(s*(w/2-.050)+e,z,.0007) for z in(d/2-.044,-d/2+.044)] for e in(-.006,.006)],YL)
    return m
def hvtab():   # dining table
    m=M();w,d,h=2.0,.92,.76;X,Z=w/2-.075,d/2-.075
    for x in(-X,X):
        for z in(-Z,Z):leg(m,x,z,0,h-.045,.055)
    bx(m,'oak',w,.040,d,0,h-.020,0,WD,.007);bx(m,'oak',w-.14,.012,d-.14,0,h-.046,0,WK,.002)
    for s in(-1,1):arc(m,w-.20,.10,0,h-.040,s*(d/2-.060),13);[ros(m,x,h-.066,d/2-.047,.018) for x in np.linspace(-.8,.8,7)] if s>0 else None;o=M();arc(o,d-.20,.10,0,0,0,7);m.merge(o,(s*(w/2-.060),h-.040,0),ry=pi/2)
    cX(m,'oak',.022,w-.16,0,.17,0,WD);[cZ(m,'oak',.020,d-.16,s*X,.17,0,WD) for s in(-1,1)];return m
def pan2(m,w,h,x,y,z,C=WD):   # a carved panel under a scalloped arch
    for s in(-1,1):bx(m,'oak',.034,h,.020,x+s*(w-.034)/2,y,z-.010,C,.003);bx(m,'oak',w-.068,.034,.020,x,y+s*(h-.034)/2,z-.010,C,.003)
    bx(m,'oak',w-.05,h-.05,.010,x,y,z-.019,WL,.001);arc(m,w-.066,min(.40*h,.16),x,y+h/2-.033,z-.012,5,C,.012);ros(m,x,y-h*.10,z-.014,min(w,h)*.13)
def hvche(w=1.32,h=.72,d=.60):   # a big chest on four wheels' height of legs, studded with brass
    m=M();bx(m,'oak',w-.03,h-.20,d-.03,0,.13+(h-.20)/2,0,WD,.004)
    for s in(-1,1):
        for z in(-1,1):bx(m,'oak',.080,h-.06,.080,s*(w/2-.04),(h-.06)/2,z*(d/2-.04),WD,.006)
    n=4;q=(w-.16)/n
    for i in range(n):pan2(m,q-.004,h-.235,-(w-.16)/2+(i+.5)*q,.135+(h-.235)/2,d/2-.004)
    for s in(-1,1):o=M();pan2(o,d-.16,h-.235,0,.135+(h-.235)/2,0);m.merge(o,(s*(w/2-.004),0,0),ry=s*pi/2)
    bx(m,'oak',w-.10,.040,.030,0,.110,d/2-.020,WD,.004);bx(m,'oak',w+.03,.045,d+.03,0,h-.030,0,WD,.007);[S(m,'brass',.011,(x,h-.030,d/2+.013),BRS,n=8,sy=1) for x in np.linspace(-w/2+.06,w/2-.06,15)]
    bx(m,'brass',.085,.115,.006,0,h-.085,d/2+.012,BRS,.002);ring(m,'brass',.030,.005,(0,h-.125,d/2+.022),BRS,16,rx=pi/2);return m
def hvcup(w=1.16,h=1.96,d=.50,bk=False):   # tall cupboard: lattice doors above, panels below, an arched crest; or open shelves
    m=M();bx(m,'oak',w-.05,.075,d-.03,0,.055,0,WK,.004)
    for s in(-1,1):bx(m,'oak',.030,h-.20,d,s*(w/2-.015),.09+(h-.20)/2,0,WD,.003);leg(m,s*(w/2-.030),d/2+.004,.09,h-.11,.026)
    bx(m,'oak',w-.05,h-.20,.012,0,.09+(h-.20)/2,-d/2+.010,WK,.001);bx(m,'oak',w,.030,d,0,.105,0,WD,.003);bx(m,'oak',w+.07,.050,d+.07,0,h-.085,.012,WD,.008);bx(m,'oak',w+.03,.030,d+.03,0,h-.125,.006,WL,.004)
    u=np.linspace(-1,1,25);g=lambda a:h-.062+.15*(1-abs(a)**1.7)+.010*abs(sin(a*4.5*pi));[upr(m,'oak',[(a*w*.46,h-.062),(b*w*.46,h-.062),(b*w*.46,g(b)),(a*w*.46,g(a))],d/2-.030,.026,WD,.0003) for a,b in zip(u,u[1:])];ros(m,0,h+.015,d/2-.004,.045);[ros(m,s*w*.22,h-.010,d/2-.004,.026) for s in(-1,1)]
    H0=.62 if not bk else .50;q=(w-.10)/2
    for s in(-1,1):
        x=s*(q/2+.002);pan2(m,q-.004,H0-.14,x,.125+(H0-.14)/2,d/2-.004);S(m,'brass',.012,(s*.030,.40,d/2+.008),BRS,n=8)
        if not bk:jal(m,q-.004,h-.16-H0-.03,x,(H0+h-.15)/2,d/2-.014,WD,.062,.0055,.036);S(m,'brass',.012,(s*.028,1.18,d/2+.004),BRS,n=8)
    bx(m,'oak',w-.05,.030,d-.02,0,H0,.004,WD,.003)
    for y in((.92,1.22,1.52) if not bk else (.84,1.18,1.52)):bx(m,'oak',w-.05,.022,d-.06,0,y,-.02,WD,.002)
    if bk:arc(m,w-.09,.20,0,h-.138,d/2-.014,7,WD,.022)
    else:
        for y in(H0+.02,.935,1.235,1.535):
            for i in range(3):c=((.90,.84,.70),(.62,.20,.16),(.24,.38,.46),(.84,.62,.26))[(i+int(y*10))%4];bx(m,'cotton',.26,.17,.30,(i-1)*.33,y+.088,-.04,c,.004);pb9(m,'cotton',.264,.012,.302,(i-1)*.33,y+.06,-.04,tuple(np.array(c)*.7));pb9(m,'cotton',.264,.012,.302,(i-1)*.33,y+.115,-.04,tuple(np.array(c)*.7))
    return m
def hvnst(w=.48,h=.58,n=2,d=.40):   # drawers with small flowers
    m=M();bx(m,'oak',w-.02,h-.12,d-.02,0,.10+(h-.12)/2,0,WD,.003);[leg(m,s*(w/2-.03),z*(d/2-.03),0,.105,.026) for s in(-1,1) for z in(-1,1)];bx(m,'oak',w+.03,.026,d+.03,0,h-.013,0,WD,.006);arc(m,w-.08,.045,0,.105,d/2-.022,5 if w<.8 else 9)
    q=(h-.15)/n;k=1 if w<.8 else 2
    for i in range(n):
        for j in range(k):x=(j-(k-1)/2)*(w-.03)/k;W=(w-.03)/k-.010;y=.115+(i+.5)*q;bx(m,'oak',W,q-.012,.018,x,y,d/2-.008,WL,.004);[ros(m,x+s*W*.30,y,d/2+.001,min(.030,q*.22),WD) for s in(-1,1)];S(m,'brass',.013,(x,y,d/2+.010),BRS,n=10)
    return m
def hvdsk():   # a low writing desk with a sloping lid, for sitting on the floor; a ledger and a reed pen
    m=M();w,d=.66,.46;[leg(m,s*(w/2-.04),z*(d/2-.04),0,.18,.030) for s in(-1,1) for z in(-1,1)];bx(m,'oak',w,.10,d,0,.225,0,WD,.005);[(bx(m,'oak',.180,.066,.010,x,.226,d/2+.004,WL,.003),ros(m,x,.226,d/2+.008,.017),ros(m,x-.060,.226,d/2+.008,.009),ros(m,x+.060,.226,d/2+.008,.009)) for x in(-.20,0,.20)]
    o=M();bx(o,'oak',w,.018,d*.99,0,0,0,WD,.004);bx(o,'oak',w,.022,.018,0,.016,d/2-.012,WL,.004)
    for s in(-1,1):bx(o,'paper',.185,.022,.27,s*.095,.021,.03,(.95,.90,.78),.005);[pb9(o,'matte',.125,.0008,.0022,s*.095,.0325,.03-.10+i*.022,(.25,.22,.30)) for i in range(9)]
    bx(o,'cotton',.39,.006,.285,0,.012,.03,RD,.002);T(o,'bamboo',[(.222,.0135,.13),(.262,.0135,-.05)],.0042,7,(.80,.60,.32),k=0);m.merge(o,(0,.325,0),rx=.19);bx(m,'oak',w-.03,.075,.014,0,.312,-d/2+.012,WD,.002);[upr(o_,'oak',[(-d/2+.01,0),(d/2-.01,0),(d/2-.01,.010),(-d/2+.01,.090)],-.007,.014,WD,.0003) or m.merge(o_,(s*(w/2-.012),.272,0),ry=pi/2) for s,o_ in((-1,M()),(1,M()))]
    L(m,'brass',[(0,0),(.022,0),(.026,.02),(.016,.034),(.018,.040),(0,.036)],(.262,.361,-.150),BRS,14);return m
def pot(m,x,y,z,r,C=CLY,lid=None,band=True):   # a round clay pot
    L(m,'ceramic',[(0,0),(r*.40,0),(r*.80,r*.30),(r,r*.80),(r*.92,r*1.20),(r*.55,r*1.55),(r*.42,r*1.66),(r*.42,r*1.78),(r*.60,r*1.92),(r*.57,r*1.95),(r*.36,r*1.80),(0,r*1.70)],(x,y,z),C,24,1);band and L(m,'matte',[(r*.985,r*.90),(r*1.004,r*.92),(r*.985,r*1.02),(r*.965,r*1.04)],(x,y,z),WHT,24)
    if lid:L(m,'brass',[(r*.62,r*1.93),(r*.62,r*1.99),(r*.30,r*2.08),(r*.06,r*2.10),(r*.10,r*2.20),(0,r*2.25)],(x,y,z),BRS,20)
def hvwat():   # a stand for cool drinking water: clay pots in rings, a ladle, cups
    m=M();w,d,h=1.30,.46,.62;X,Z=w/2-.045,d/2-.045
    for s in(-1,1):
        for z in(-Z,Z):leg(m,s*X,z,0,h,.040)
        bx(m,'oak',.035,.050,d-.10,s*X,h-.05,0,WD,.004)
    bx(m,'oak',w,.040,d,0,h,0,WD,.006);bx(m,'oak',w-.06,.024,d-.05,0,.17,0,WD,.004);arc(m,w-.12,.095,0,h-.020,Z+.012,9);
    for i,x in enumerate((-.42,0,.42)):r=(.175,.185,.175)[i];L(m,'oak',[(r*.72,0),(r*.80,0),(r*.80,.030),(r*.62,.030)],(x,h+.020,0),WK,20);pot(m,x,h+.022,0,r,(CLY,(.70,.36,.23),(.82,.47,.30))[i],lid=1)
    for x,r in((-.40,.115),(-.10,.10)):pot(m,x,.182,0,r)
    for k in range(3):L(m,'brass',[(0,0),(.030,0),(.034,.006),(.040,.085),(.044,.088),(.036,.086),(.030,.010),(0,.008)],(.22+.11*k,.182,.02*(-1)**k),BRS,18,1)
    T(m,'brass',[(.205,h-.025,Z+.020),(.205,h-.030,Z+.036),(.205,h-.060,Z+.040),(.205,h-.30,Z+.036)],.0045,6,BRS,k=3);S(m,'brass',.034,(.205,h-.32,Z+.040),BRS,n=14,sy=.8);return m
# ---------- craft, kitchen, light
def hvprt():   # block printing: a padded table, cloth half printed, dye trays, carved blocks
    m=M();w,d,h=2.06,.92,.84;[leg(m,s*(w/2-.07),z*(d/2-.07),0,h-.07,.050) for s in(-1,1) for z in(-1,1)];bx(m,'oak',w,.045,d,0,h-.055,0,WD,.006);[bx(m,'oak',w-.18,.080,.024,0,h-.115,s*(d/2-.07),WD,.004) for s in(-1,1)];bx(m,'oak',w-.12,.022,d-.16,0,.20,0,WD,.004);bx(m,'linen',w-.03,.034,d-.03,0,h-.016,0,(.80,.76,.68),.012)
    f=lambda u,v,e:(u,h+.0035+e,v);bx(m,'cotton',1.44,.005,d-.10,-.25,h+.0015,0,WHT,.001);x0=-.97+.05
    for s in(-1,1):su(m,'cotton',[[f(u,s*(d/2-.085)+e,.0007) for e in(.006,-.006)] for u in(x0+.02,x0+1.30)],RD)
    for i in range(10):
        for j in range(5):
            if i<8 or j<2:flo(m,'cotton',f,x0+.09+i*.125,(j-2)*.145,.050 if (i+j)%2 else .030,RD if (i+j)%2 else BL,YL,.0016)
    def blk(x,y,z,a,C,s=.10):o=M();bx(o,'oak',s,.045,s,0,.0225,0,WD,.004);bx(o,'oak',s-.012,.012,s-.012,0,-.002,0,C,.002);bx(o,'oak',s*.80,.030,.024,0,.058,0,WL,.010);m.merge(o,(x,y+.010,z),ry=a)
    blk(x0+.09+8*.125,h+.004,0,.03,RD);blk(.62,h+.002,.30,.4,BL);blk(.80,h+.002,.26,-.3,YL,.08)
    for i,(x,z,c) in enumerate(((.66,-.20,RD),(.90,-.20,BL),(.88,.02,YL))):
        for s in(-1,1):bx(m,'oak',.21,.045,.012,x,h+.022,z+s*.082,WL,.002);bx(m,'oak',.012,.045,.17,x+s*.099,h+.022,z,WL,.002)
        bx(m,'oak',.20,.010,.17,x,h+.006,z,WK,.001);bx(m,'cotton',.186,.018,.155,x,h+.020,z,c,.004)
    rg=np.random.default_rng(4)
    for i in range(7):bx(m,'oak',.105,.052,.105,-.78+i*.135,.238,.10*(-1)**i,WD if i%2 else WL,.004);bx(m,'oak',.07,.026,.020,-.78+i*.135,.276,.10*(-1)**i,WK,.008)
    for i,c in enumerate((RD,(.92,.88,.76),BL,YL)):cZ(m,'cotton',.055,.60,.35+.13*i,.267,0,c)
    return m
def hvspi():   # a round tin with small bowls of spices
    m=M();L(m,'steel',[(0,0),(.115,0),(.118,.004),(.118,.062),(.121,.064),(.115,.063),(.113,.008),(0,.006)],(0,0,0),(.84,.85,.86),32,1);C=((.86,.56,.10),(.66,.14,.08),(.62,.44,.24),(.42,.26,.14),(.80,.70,.42),(.24,.18,.13),(.50,.52,.24))
    for i,c in enumerate(C):a=(i-1)*pi/3;x,z=(0,0) if i==0 else (.073*cos(a),.073*sin(a));L(m,'steel',[(0,0),(.029,0),(.0345,.004),(.0345,.042),(.0325,.042),(.032,.028)],(x,.007,z),(.90,.91,.92),18);L(m,'matte',[(.0325,.034),(.022,.038),(0,.042)],(x,.007,z),c,18)
    o=M();T(o,'steel',[(0,0,0),(.07,.004,0)],.0022,5,(.88,.89,.90),k=0);S(o,'steel',.010,(0,0,0),(.88,.89,.90),sy=.35,n=10);m.merge(o,(-.02,.056,.01),ry=.7);return m
def hvjar():   # stoneware pickling jars with cloth tied over
    m=M()
    for x,z,r,h,c in((-.13,0,.095,.26,(.93,.90,.82)),(.09,-.03,.080,.21,(.93,.90,.82)),(.06,.13,.062,.15,(.62,.36,.20))):
        L(m,'ceramic',[(0,0),(r*.90,0),(r,.012),(r,h*.50),(r*.96,h*.66),(r*.68,h*.84),(r*.64,h*.88),(r*.70,h*.94),(r*.70,h)],(x,0,z),c,26,1);L(m,'ceramic',[(r*1.001,h*.48),(r*1.002,h*.70),(r*.70,h*.86),(r*.69,h*.84)],(x,0,z),(.50,.28,.15),26,1)
        L(m,'cotton',[(r*.86,h*.86),(r*.74,h*.92),(r*.74,h*1.0),(r*.60,h+.008),(0,h+.012)],(x,0,z),(.74,.22,.17),20,1);ring(m,'cord',r*.745,.0035,(x,h*.925,z),(.84,.72,.50),20)
    return m
def hvmir():   # arched mirror in a carved frame
    m=M();w,h=.66,.96;bx(m,'mirror',w-.13,h-.13,.006,0,0,.014,(1,1,1),.001);bx(m,'oak',w,h,.012,0,0,.006,WK,.002)
    for s in(-1,1):bx(m,'oak',.070,h,.026,s*(w/2-.035),0,.021,WD,.005);bx(m,'oak',w-.14,.070,.026,0,s*(h/2-.035),.021,WD,.005);[ros(m,s*(w/2-.035),y,.034,.018) for y in np.linspace(-h/2+.10,h/2-.10,6)]
    arc(m,w-.136,.20,0,h/2-.066,.021,7,WD,.022);u=np.linspace(-1,1,21);g=lambda a:h/2-.004+.10*(1-abs(a)**1.7);[upr(m,'oak',[(a*w*.48,h/2-.004),(b*w*.48,h/2-.004),(b*w*.48,g(b)),(a*w*.48,g(a))],.008,.024,WD,.0003) for a,b in zip(u,u[1:])];ros(m,0,h/2+.045,.032,.030);return m
def lamp(m,x,y,z,r=.085,h=.24):   # a pierced brass lantern, y its foot
    L(m,'glow',[(0,.01),(r*.80,.01),(r*.80,h-.01),(0,h-.01)],(x,y,z),(1.,.80,.50),16)
    for b in(0,h*.5,h):L(m,'brass',[(r*.84,b-.007),(r*1.05,b-.007),(r*1.05,b+.007),(r*.84,b+.007)],(x,y,z),BRS,16)
    n=8
    for i in range(n):
        for s in(-1,1):P=[(x+r*.96*cos(a),y+h*t,z+r*.96*sin(a)) for t,a in((0,i*2*pi/n),(.25,i*2*pi/n+s*pi/n),(.5,i*2*pi/n+s*2*pi/n),(.75,i*2*pi/n+s*pi/n),(1,i*2*pi/n))];T(m,'brass',P,.0032,4,BRS,k=0)
    L(m,'brass',[(r*1.10,h+.006),(r*.95,h+.030),(r*.55,h+.075),(r*.16,h+.100),(r*.18,h+.118),(0,h+.128)],(x,y,z),BRS,20,1);L(m,'brass',[(0,-.050),(r*.12,-.044),(r*.50,-.018),(r*.90,-.006),(r*.90,0)],(x,y,z),BRS,16,1)
def hvlan():
    m=M();lamp(m,0,-.74,0,.105,.29)
    for i in range(9):ring(m,'brass',.013,.0025,(0,-.325+i*.034,0),BRS,8,rx=pi/2,q=4) if i%2 else L(m,'brass',[(0,-.018),(.004,-.018),(.004,.018),(0,.018)],(0,-.325+i*.034,0),BRS,6)
    L(m,'brass',[(0,-.045),(.030,-.040),(.055,-.014),(.055,0)],(0,0,0),BRS,18);return m
def hvcei():m=M();lamp(m,0,-.285,0,.125,.15);L(m,'brass',[(.10,-.030),(.10,0)],(0,0,0),BRS,18);return m
def hvsco():m=M();bx(m,'oak',.115,.36,.018,0,0,.009,WD,.004);ros(m,0,.130,.018,.026);T(m,'brass',[(0,.085,.018),(0,.115,.060),(0,.095,.095)],.0050,6,BRS,k=3);lamp(m,0,-.115,.095,.050,.115);return m
def hvclo():   # printed cotton hung on a rail
    m=M();W=1.30;cX(m,'oak',.016,W,0,.52,.05,WD);[S(m,'oak',.026,(s*W/2,.52,.05),WL,n=10) for s in(-1,1)];[bx(m,'oak',.030,.050,.055,s*(W/2-.10),.52,.026,WD,.004) for s in(-1,1)]
    for x,w,h,C,A,B_ in((-.38,.36,.92,(.95,.91,.80),RD,BL),(.02,.36,1.0,(.20,.30,.50),WHT,YL),(.41,.34,.86,(.68,.20,.16),YL,WHT)):
        f=lambda u,v,e:(x+u,.535-v if v>0 else .537,.069+.008*sin(u*23+x*9)*min(1,v*3)+e);su(m,'cotton',[[f(u,v,0) for v in np.linspace(h,0,8)] for u in np.linspace(-w/2,w/2,15)],C);su(m,'cotton',[[(x+u,.52+.0195*sin(t),.05+.0195*cos(t)) for t in np.linspace(0,pi,6)] for u in(-w/2,w/2)],C);su(m,'cotton',[[(f(u,v,0)[0],f(u,v,0)[1],.032) for v in np.linspace(0,h*.8,3)] for u in(-w/2,w/2)],C)
        for i in range(4):
            for j in range(9):
                v=.07+j*.095
                if v<h-.10:
                    p=f((i-1.5)*.088,v,.0026);o=lambda a,b,e,p=p:(p[0]+a,p[1]-b,p[2]+e);s=.034 if (i+j)%2 else .021
                    for k in range(4):a=k*pi/2;c_,s_=cos(a),sin(a);P=np.array([o(s*(c_*q-s_*r),s*(s_*q+c_*r),0) for q,r in((.06,0),(.60,.34),(1.08,0),(.60,-.34))]);m.add('cotton',P,np.array([[0,2,1],[0,3,2]]),np.zeros((4,2)),A if (i+j)%2 else B_,np.tile((0,0,1.),(4,1)))
        for a,b in((.045,.030),(.075,.068)):su(m,'cotton',[[f(u,v,.0022) for v in(h-b,h-a)] for u in np.linspace(-w/2,w/2,15)],A)
    return m
_W=['#ffffff','#e0b98c','#c08a60','#8a5a3e','#5a3a2c','#7fa39a','#b5533c'];_L=['#f1e7d2','#c9563c','#2f5d7c','#d9a441','#4f7a5c','#8d3f4e'];_n='Rajasthan sandstone'
add12(_n,'Seating',[('hv_set','Settle with a lattice back','sofa couch bench cushion '+_k,hvset,_L),('hv_arm','Armchair with a lattice back','chair cushion '+_k,lambda:hvset(.80),_L),('hv_chr','Dining chair with a woven seat','side chair turned legs '+_k,hvchr,_L),('hv_mch','Low chair with a string seat','floor chair woven cord '+_k,hvmch,_W),('hv_tak','Low platform with a mattress and bolsters','daybed floor seat lounge '+_k,hvtak,_L),('hv_cus','Floor cushions and a bolster','floor seat pillow '+_k,hvcus,_L),('hv_swg','Swing bench in a carved frame','swing seat indoor brass rods '+_k,hvswg,_L)])
add12(_n,'Tables',[('hv_low','Low table with painted flowers','coffee table floor small '+_k,hvlow,_W),('hv_lov','Long low table with painted flowers','coffee table floor '+_k,lambda:hvlow(1.16,.56,.36),_W),('hv_tab','Dining table with turned legs','long kitchen table six '+_k,hvtab,_W),('hv_dsk','Low writing desk with a ledger','floor desk office accounts '+_k,hvdsk,_W),('hv_nst','Bedside table with carved drawers','nightstand '+_k,hvnst,_W)])
add12(_n,'Storage',[('hv_che','Big carved chest with brass studs','blanket box trunk '+_k,hvche,_W),('hv_cup','Tall cupboard with lattice doors','wardrobe armoire closet linen '+_k,hvcup,_W),('hv_bkc','Bookcase with a scalloped arch','shelves library '+_k,lambda:hvcup(1.16,1.96,.36,True),_W),('hv_chd','Chest of drawers with carved flowers','dresser '+_k,lambda:hvnst(1.08,.86,3,.48),_W)])
add12(_n,'Kitchen',[('hv_wat','Stand with clay water pots','drinking water cool pottery brass cups '+_k,hvwat,_W),('hv_spi','Round spice tin','masala spices steel bowls cooking '+_k,hvspi,['#ffffff']),('hv_jar','Pickling jars','stoneware pickle mango lime crock '+_k,hvjar,['#ffffff'])])
add12(_n,'Beds',[('hv_bed','Turned bed with a printed quilt','double bed queen '+_k,hvbed,_L),('hv_be2','Narrow turned bed with a printed quilt','single twin bed '+_k,lambda:hvbed(.98),_L),('hv_chp','Light string bed','rope cot charpai daybed woven '+_k,hvchp,_L)])
add12(_n,'Art studio',[('hv_prt','Block printing table','textile printing carved wooden blocks dye cloth craft '+_k,hvprt,_W)])
add12(_n,'Lamps',[('hv_sco','Small pierced lantern on the wall','sconce wall light brass '+_k,hvsco,_W)],'w');add12(_n,'Lamps',[('hv_lan','Hanging pierced brass lantern','pendant light '+_k,hvlan,['#ffffff']),('hv_cei','Pierced brass lamp close to the ceiling','flush light '+_k,hvcei,['#ffffff'])],'c')
add12(_n,'Wall art',[('hv_clo','Three lengths of printed cotton on a rail','textile wall hanging block print '+_k,hvclo,_W)],'w');add12(_n,'Little things',[('hv_mir','Arched mirror in a carved frame','wall mirror '+_k,hvmir,_W)],'w')
LAMP.update(hv_lan=(2,1.5),hv_cei=(2,1.5),hv_sco=(2,.8))
KIT2+=KIT12[K120:]
