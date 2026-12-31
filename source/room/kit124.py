"""For the Queenslander: everyday things of a timber house in Brisbane, Australia, about 1912 and after. Our own designs; no brands, no writing."""
from math import pi,sin,cos
_t=open(__file__.replace('kit2.py','kit122.py')).read();_v=_t;_t=open(__file__.replace('kit2.py','kit121.py')).read();_u=_t;exec(_u[_u.index('_t=open'):_u.index('K121=')]);exec(_u[_u.index('def b_('):_u.index('def legs(')])
exec(_v[_v.index('O=(1.0'):_v.index("_n='Old Tashkent'")]);K124=len(KIT12);_k='queensland australia australian '
SO=(.80,.60,.40);SD=(.62,.44,.28);IV=(.92,.88,.76);CN=(.86,.66,.40);BR=(.95,.72,.32);GL=(.16,.34,.24);TN=(.70,.74,.76);LF=(.10,.22,.07)
_cc=cy
def cy(m,mat,r,h,c,C=(1,1,1),n=24,rx=0,rz=0):   # stands on c, or lies with c in its middle
    _cc(m,mat,r,h,(c[0],c[1]+(0 if rx or rz else h/2),c[2]),C,n,rx,rz)
def cX(m,mat,r,h,x,y,z,C=(1,1,1),n=14):_cc(m,mat,r,h,(x,y,z),C,n,0,pi/2)
def cZ(m,mat,r,h,x,y,z,C=(1,1,1),n=14):_cc(m,mat,r,h,(x,y,z),C,n,pi/2,0)
def squat():   # the long verandah chair: a slung cane seat and flat arms that reach far forward, to put your legs up on
    m=M();W_=.60
    for s in(-1,1):
        x=s*W_/2;beam(m,'oak',(x,.0,.30),(x,.60,.34),.045,.055,SO);beam(m,'oak',(x,.0,-.44),(x,1.02,-.60),.045,.055,SO);beam(m,'oak',(x,.42,.46),(x,.24,-.20),.040,.060,SO);beam(m,'oak',(x,.24,-.20),(x,1.0,-.585),.040,.050,SO)
        BW(m,'oak',.125,.026,1.32,(s*(W_/2+.03),.615,.17),SO,r=.010,seg=.06);cy(m,'oak',.0625,.026,(s*(W_/2+.03),.602,.83),SO,n=24);beam(m,'oak',(x,.13,.31),(x,.16,-.46),.030,.035,SO)
        beam(m,'oak',(s*(W_/2+.03),.0,.72) if 0 else (x,.33,.32),(s*(W_/2+.03),.59,.62),.032,.040,SO)
    for y,z in((.42,.455),(.24,-.20),(1.0,-.59),(.145,-.08)):cX(m,'oak',.020,W_,0,y,z,SO)
    n=22;prof=[(.43,.45),(.33,.25),(.245,.02),(.225,-.16),(.34,-.30),(.56,-.405),(.80,-.50),(1.0,-.585)];Q=np.array(curve([(0,a,b) for a,b in prof],2));G=[[(x,q[1]+.012,q[2]) for x in np.linspace(-W_/2+.03,W_/2-.03,3)] for q in Q];sheet7(m,'rattan',np.array(G),CN,th=.010);S(m,'linen',.09,(0,.88,-.485),IV,sy=.8,n=14,sx=2.4) if 0 else BW(m,'linen',.44,.17,.09,(0,.86,-.47),IV,r=.04,puff=.02,seg=.05);return m
def panel_(m,x,y,w,h,z,C=SO,D=SD):   # a framed door panel with a carved spray of leaves and nuts
    BW(m,'oak',w,h,.022,(x,y,z),C,r=.004);b_(m,'oak',w-.10,h-.10,.004,x,y,z+.0115,D,.001)
    for s in(-1,1):b_(m,'oak',w-.09,.010,.008,x,y+s*(h/2-.05),z+.013,C,.002);b_(m,'oak',.010,h-.09,.008,x+s*(w/2-.05),y,z+.013,C,.002)
def spray(m,x,y,s,z,C=SO):   # a carved spray: a stem, long curved leaves, round seed cases
    T(m,'oak',[(x-.9*s,y-.25*s,z),(x-.3*s,y+.05*s,z+.004),(x+.35*s,y,z+.004),(x+.95*s,y+.22*s,z)],.035*s+.002,6,C)
    for i in range(9):
        u=-0.85+1.7*i/8;leaf2(m,'oak',x+u*s,y+(.02+.10*u)*s,(1.05 if i%2 else -1.05)+.3*u,.52*s,.085*s,C,z+.004)
    for i,(a,b) in enumerate(((-.55,.10),(-.05,-.10),(.10,.16),(.60,-.06))):S(m,'oak',.075*s,(x+a*s,y+b*s,z+.006),(C[0]*1.05,C[1]*1.05,C[2]),n=12)
def sideb_():   # a sideboard with a beveled mirror, two shelves on turned posts, a carved crest
    m=M();w,d=1.52,.52
    BW(m,'oak',w,.035,d,(0,.955,0),SO,r=.010,seg=.1);b_(m,'oak',w-.08,.80,d-.05,0,.535,-.012,SD,.003);b_(m,'oak',w-.04,.06,d-.03,0,.11,0,SO,.006)
    for s in(-1,1):
        for z in(-1,1):L(m,'oak',[(0,0),(.030,0),(.036,.03),(.022,.055),(.030,.085),(0,.085)],(s*(w/2-.06),0,z*(d/2-.06)),SO,18)
        panel_(m,s*.51,.42,.42,.56,d/2-.026);spray(m,s*.51,.44,.15,d/2-.010);BW(m,'oak',.42,.15,.022,(s*.51,.83,d/2-.026),SO,r=.004);L(m,'brass',[(0,0),(.007,0),(.007,.014),(.016,.020),(.012,.032),(0,.034)],(s*.51,.83,d/2-.014),BR,14,rx=pi/2) if 0 else S(m,'brass',.015,(s*.51,.83,d/2+.002),BR,n=12);S(m,'brass',.013,(s*.33,.44,d/2+.002),BR,n=12)
    for y in(.24,.45,.66,.83):BW(m,'oak',.52,.185 if y<.8 else .15,.022,(0,y,d/2-.026),SO,r=.004);[S(m,'brass',.014,(s*.15,y,d/2+.002),BR,n=12) for s in(-1,1)]
    z=-d/2+.03;b_(m,'oak',w-.10,.96,.030,0,1.45,z,SD,.003);b_(m,'mirror',.80,.50,.006,0,1.36,z+.020,(1,1,1),.001)
    for s in(-1,1):b_(m,'oak',.05,.60,.03,s*.425,1.36,z+.022,SO,.004);b_(m,'oak',.90,.05,.03,0,1.36+s*.275,z+.022,SO,.004);BW(m,'oak',.26,.020,.20,(s*.585,1.36,z+.11),SO,r=.006);L(m,'oak',[(0,0),(.018,0),(.012,.04),(.020,.16),(.011,.30),(.017,.375),(0,.375)],(s*.68,.975,z+.18),SO,14);L(m,'oak',[(0,0),(.016,0),(.010,.04),(.016,.12),(.010,.22),(.015,.30),(0,.30)],(s*.68,1.37,z+.18),SO,14)
    BW(m,'oak',w-.06,.028,.24,(0,1.685,z+.10),SO,r=.008,seg=.1);pts=[(-.70,1.70),(.70,1.70),(.70,1.76),(.45,1.82),(.22,1.93),(0,1.965),(-.22,1.93),(-.45,1.82),(-.70,1.76)];upr(m,'oak',pts,z+.012,.026,SO,r=.004);spray(m,0,1.815,.24,z+.028);return m
def table_():
    m=M();w,d=1.90,1.02;BW(m,'oak',w,.034,d,(0,.743,0),SO,r=.014,seg=.12);[b_(m,'oak',w-.22,.085,.024,0,.682,s*(d/2-.10),SD,.003) for s in(-1,1)];[b_(m,'oak',.024,.085,d-.22,s*(w/2-.11),.682,0,SD,.003) for s in(-1,1)]
    P=[(0,0),(.034,0),(.040,.03),(.026,.06),(.030,.10),(.052,.20),(.044,.36),(.030,.48),(.046,.52),(.046,.54),(.036,.56),(.036,.60),(0,.60)]
    for s in(-1,1):
        for q in(-1,1):L(m,'oak',P,(s*(w/2-.13),0,q*(d/2-.12)),SO,22,2);b_(m,'oak',.085,.13,.085,s*(w/2-.13),.660,q*(d/2-.12),SO,.005)
    return m
def chr_():
    m=M();sw=.44
    for s in(-1,1):beam(m,'oak',(s*.19,0,-.20),(s*.19,.45,-.185),.036,.038,SO);beam(m,'oak',(s*.19,.45,-.185),(s*.185,1.02,-.255),.036,.036,SO);L(m,'oak',[(0,0),(.018,0),(.023,.02),(.016,.045),(.024,.14),(.018,.30),(.026,.33),(.022,.36),(.022,.44),(0,.44)],(s*.19,0,.18),SO,16);cZ(m,'oak',.011,.36,s*.19,.20,0,SO);b_(m,'oak',.024,.060,.35,s*.19,.415,0,SO,.003)
    [b_(m,'oak',.35,.060,.024,0,.415,z,SO,.003) for z in(-.185,.185)];cX(m,'oak',.011,.38,0,.20,.0,SO);BW(m,'leather',sw,.055,.43,(0,.462,.0),(.30,.14,.08),r=.024,puff=.014,seg=.05)
    k=13
    for i in range(k):x=-sw/2+.02+(sw-.04)*i/(k-1);S(m,'brass',.0055,(x,.447,.217),BR,n=8)
    o=M();BW(o,'oak',.40,.13,.024,(0,0,0),SO,r=.010,seg=.06);spray(o,0,0,.13,.013);m.merge(o,(0,.95,-.243),rx=-.12);b_(m,'oak',.36,.035,.020,0,.63,-.205,SO,.003)
    for i in range(5):beam(m,'oak',(-.12+.06*i,.64,-.207),(-.12+.06*i,.90,-.238),.024,.010,SO)
    return m
def bookc_():   # a glazed bookcase, leadlights in the tops of its doors
    m=M();w,h,d=1.22,2.02,.38;b_(m,'oak',w,.09,d-.02,0,.045,0,SD,.003);[b_(m,'oak',.030,h-.15,d,s*(w/2-.015),.09+(h-.15)/2,0,SO,.003) for s in(-1,1)];b_(m,'oak',w-.05,h-.16,.014,0,h/2,-d/2+.010,SD,.001);BW(m,'oak',w+.07,.045,d+.05,(0,h-.025,.01),SO,r=.012,seg=.1);b_(m,'oak',w,.05,d,0,h-.075,0,SO,.003)
    for y in(.105,.505,.875,1.245,1.605):b_(m,'oak',w-.06,.022,d-.05,0,y,-.01,SO,.002)
    for s in(-1,1):
        x=s*.293;z=d/2-.012
        for q in(-1,1):b_(m,'oak',.045,1.78,.024,x+q*.262,1.0,z,SO,.003)
        for y in(.135,1.50,1.868):b_(m,'oak',.50,.050,.024,x,y,z,SO,.003)
        b_(m,'clear',.48,1.32,.004,x,.82,z,(1,1,1),.0005)
        for i in range(4):
            for j in range(2):b_(m,'gloss',.112,.145,.004,x-.18+.12*i,1.605+.155*j,z,((.50,.62,.40),(.90,.70,.30),(.55,.72,.70),(.92,.88,.74))[(i+2*j)%4],.0005)
        [b_(m,'black',.006,.32,.008,x-.24+.12*i,1.685,z,(.4,.4,.4),.001) for i in range(5)];b_(m,'black',.48,.006,.008,x,1.683,z,(.4,.4,.4),.001);S(m,'brass',.012,(x-s*.255,.98,z+.022),BR,n=12)
    return m
def ward_():   # a wardrobe: a long mirror in the middle door, carved panels beside it
    m=M();w,h,d=1.46,2.08,.56;b_(m,'oak',w-.02,.10,d-.02,0,.05,0,SD,.004);b_(m,'oak',w-.03,h-.18,d-.04,0,.10+(h-.18)/2,-.01,SO,.003);BW(m,'oak',w+.08,.06,d+.07,(0,h-.07,.02),SO,r=.018,seg=.1);BW(m,'oak',w,.045,d,(0,h-.115,.0),SO,r=.010,seg=.1);z=d/2-.020
    upr(m,'oak',[(-.62,h-.04),(.62,h-.04),(.45,h+.03),(.20,h+.10),(0,h+.12),(-.20,h+.10),(-.45,h+.03)],z-.02,.026,SO,r=.004);spray(m,0,h+.035,.20,z-.004)
    b_(m,'oak',.56,1.34,.026,0,1.22,z,SO,.004);b_(m,'mirror',.44,1.22,.004,0,1.22,z+.015,(1,1,1),.001);[b_(m,'oak',.46,.016,.010,0,1.22+s*.615,z+.016,SO,.003) for s in(-1,1)];[b_(m,'oak',.016,1.24,.010,s*.225,1.22,z+.016,SO,.003) for s in(-1,1)]
    for s in(-1,1):panel_(m,s*.50,1.44,.41,.90,z);spray(m,s*.50,1.50,.13,z+.014);panel_(m,s*.50,.76,.41,.42,z);S(m,'brass',.014,(s*.315,1.20,z+.026),BR,n=12)
    BW(m,'oak',1.40,.36,.026,(0,.335,z),SO,r=.005);[S(m,'brass',.016,(s*.42,.335,z+.026),BR,n=12) for s in(-1,1)];return m
def safe_():   # a cooling safe: shelves behind wet cloth, a tray of water above and one below
    m=M();w,h,d=.62,1.42,.50
    for sx in(-1,1):
        for sz in(-1,1):b_(m,'oak',.038,h-.10,.038,sx*(w/2-.02),(h-.10)/2+.03,sz*(d/2-.02),(.95,.72,.50),.004)
    for y in(.22,.60,.95,1.27):b_(m,'oak',w-.05,.020,d-.05,0,y,0,(.95,.72,.50),.002)
    for y,q in((1.335,.10),(.06,.07)):
        b_(m,'steel',w+.05,.008,d+.05,0,y-q/2,0,TN,.002);[b_(m,'steel',w+.05,q,.006,0,y,s*(d/2+.024),TN,.002) for s in(-1,1)];[b_(m,'steel',.006,q,d+.05,s*(w/2+.024),y,0,TN,.002) for s in(-1,1)];fw=y+q/2-.02;m.add('water',np.array([(-w/2,fw,-d/2),(w/2,fw,-d/2),(w/2,fw,d/2),(-w/2,fw,d/2)]),np.array([(0,2,1),(0,3,2)]),np.array([(0,0),(1,0),(1,1),(0,1)]),(1,1,1),np.tile((0,1.,0),(4,1)))
    g=rnd(2)
    for sx in(-1,1):   # the cloth hangs from the tray down the sides
        X=sx*(w/2+.034);G=[[(X+.010*sin(4*z*pi/d+1.3*j)*min(1,j/2),1.39-.0-1.24*j/9,z) for z in np.linspace(-d/2+.01,d/2-.01,9)] for j in range(10)];sheet7(m,'jute',np.array(G),(.78,.64,.44),th=.006)
    G=[[(x,1.39-1.24*j/9,-d/2-.034-.010*sin(4*x*pi/w+j)*min(1,j/2)) for x in np.linspace(-w/2,w/2,9)] for j in range(10)];sheet7(m,'jute',np.array(G),(.78,.64,.44),th=.006)
    b_(m,'black',.004,.004,.004,0,.7,0,(1,1,1),.0005);n=26   # a wire door, a little open on the food
    for i in range(n):b_(m,'steel',.0022,1.02,.0022,-w/2+.05+(w-.10)*i/(n-1),.75,d/2-.006,TN,.0004)
    for i in range(40):b_(m,'steel',w-.10,.0022,.0022,0,.25+1.0*i/39,d/2-.004,TN,.0004)
    [b_(m,'oak',.040,1.05,.022,s*(w/2-.06),.75,d/2+.004,(.95,.72,.50),.003) for s in(-1,1)];[b_(m,'oak',w-.10,.040,.022,0,y,d/2+.004,(.95,.72,.50),.003) for y in(.245,1.255)];S(m,'brass',.012,(w/2-.06,.78,d/2+.026),BR,n=10)
    L(m,'ceramic',[(0,0),(.05,0),(.065,.03),(.062,.11),(.045,.15),(.048,.18),(.040,.18),(.038,.15),(0,.15)],(-.14,.61,0),(.93,.91,.84),24,1);L(m,'enamel',[(0,0),(.085,0),(.115,.055),(.108,.055),(.08,.008),(0,.008)],(.13,.96,0),(.93,.92,.88),28);S(m,'petal',.07,(.13,1.0,0),(.92,.76,.36),sy=.55,n=16);b_(m,'petal',.17,.07,.10,-.10,.265,0,(.93,.80,.42),.008);[S(m,'gloss',.030,(.08+.055*i,.262,.02*(-1)**i),(.90,.80,.66),sy=1.2,n=12) for i in range(4)];return m
def rotary():   # a clothes line that turns in the wind: four arms, square runs of line, a day's washing
    m=M();H=1.98;R_=1.60;cY(m,'steel',.030,H+.02,0,0,0,TN) if 0 else cy(m,'steel',.030,H,(0,0,0),TN,n=16);cy(m,'steel',.042,.42,(0,1.30,0),TN,n=16);cy(m,'concr',.17,.06,(0,0,0),(.8,.8,.78),n=20);T(m,'steel',[(0,1.42,.05),(0,1.42,.17),(0,1.33,.17)],.009,8,TN);S(m,'black',.018,(0,1.31,.17),(.4,.4,.4),n=10)
    A=[k*pi/2+pi/4 for k in range(4)]
    for a in A:T(m,'steel',[(0,H-.05,0),(R_*cos(a),H+.10,R_*sin(a))],.016,8,TN);T(m,'steel',[(0,H-.55,0),(R_*.55*cos(a),H+.025,R_*.55*sin(a))],.011,8,TN)
    for q in(.40,.60,.80,1.0):
        P=[(q*R_*cos(a),H-.05+.15*q,q*R_*sin(a)) for a in A]
        for a,b in zip(P,P[1:]+P[:1]):T(m,'steel',[a,tuple((np.array(a)+b)/2-np.array((0,.015*q,0))),b],.0022,4,TN)
    g=rnd(6)
    def cloth(q,k,u,w,h,C,mat='cotton'):   # pinned to the side k of the ring q, u along it
        a=np.array((q*R_*cos(A[k]),0,q*R_*sin(A[k])));b=np.array((q*R_*cos(A[(k+1)%4]),0,q*R_*sin(A[(k+1)%4])));dr=(b-a)/np.linalg.norm(b-a);o=np.array((dr[2],0,-dr[0]));c=(a+b)/2+dr*u;y0=H-.055+.15*q;f=g.uniform(0,6);G=[[tuple(c+dr*x+o*(.022*sin(9*x+f)*(j/6)+.05*(j/6)**2)+np.array((0,y0-h*j/6,0))) for x in np.linspace(-w/2,w/2,9)] for j in range(7)];sheet7(m,mat,np.array(G),C,th=.005);[b_(m,'oak',.010,.055,.012,*(c+dr*s*(w/2-.03)+np.array((0,y0,0))),(1,.8,.55),.002) for s in(-1,1)]
    cloth(1.0,0,-.45,1.0,1.05,(.93,.92,.88));cloth(1.0,0,.62,.85,1.05,(.62,.76,.80));cloth(1.0,1,-.35,.60,.75,(.92,.78,.42));cloth(1.0,1,.45,.50,.60,(.90,.88,.84));cloth(.8,2,-.35,.75,1.0,(.86,.50,.40));cloth(.8,2,.45,.55,.70,(.93,.92,.88));cloth(1.0,3,0,.90,.95,(.50,.64,.46));cloth(.6,0,.1,.45,.60,(.92,.90,.84));cloth(.6,3,-.1,.40,.45,(.45,.55,.72));return m
def tankw():   # a corrugated rainwater tank on a timber stand, with a tap and a mug
    m=M();r=.80;y0=.62;h=1.62;n=48
    for i in range(6):b_(m,'oak',1.72,.05,.255,0,.555,-.70+.28*i,(.62,.50,.38),.006)
    for x in(-.62,0,.62):b_(m,'oak',.12,.12,1.62,x,.47,0,(.62,.50,.38),.006);[cy(m,'bark',.085,.42,(x,0,z),(.8,.7,.6),n=12) for z in(-.55,.55)]
    k=17;prof=[(0,0)]+[(r+.014*sin(2*pi*u*k),h*u) for u in np.linspace(0,1,k*6+1)]+[(r-.02,h+.01),(r*.5,h+.13),(.20,h+.19),(.20,h+.24),(0,h+.25)];L(m,'steel',prof,(0,y0-.04,0),(.80,.84,.86),n);b_(m,'steel',.05,h,.006,0,y0-.04+h/2,-r-.012,TN,.001);T(m,'steel',[(-.55,h+y0+.32,-.70),(-.42,h+y0+.24,-.50),(-.30,h+y0+.10,-.30)],.045,12,TN)
    T(m,'brass',[(.0,y0+.08,r-.01),(0,y0+.08,r+.09),(0,y0+.02,r+.10)],.014,10,BR);b_(m,'brass',.07,.010,.012,0,y0+.125,r+.06,BR,.003);cy(m,'brass',.007,.04,(0,y0+.085,r+.06),BR,n=8);L(m,'enamel',[(0,0),(.036,0),(.040,.075),(.036,.075),(.033,.005),(0,.005)],(.30,.58+.0,r-.02) if 0 else (.55,.58,.62),(.40,.56,.62),20);return m
def tubs_():   # twin concrete laundry tubs on a stand, brass taps, a washboard, a bar of soap
    m=M();w,d,h=1.22,.58,.36;y=.52;C=(.86,.85,.80);t=.045
    for x in(-w/2+t/2,0,w/2-t/2):b_(m,'concr',t,h,d,x,y+h/2,0,C,.010)
    for z in(-d/2+t/2,d/2-t/2):b_(m,'concr',w,h,t,0,y+h/2,z,C,.010)
    b_(m,'concr',w,.05,d,0,y+.025,0,C,.006)
    for s in(-1,1):
        for z in(-.20,.20):b_(m,'white',.06,y,.06,s*.50,y/2,z,(1,1,1),.005)
        b_(m,'white',.05,.05,.40,s*.50,.20,0,(1,1,1),.005);T(m,'steel',[(s*.30,y+.10,-d/2-.018),(s*.30,y+h+.27,-d/2-.018)],.011,8,TN);T(m,'brass',[(s*.30,y+h+.26,-d/2-.03),(s*.30,y+h+.26,-d/2+.10),(s*.30,y+h+.19,-d/2+.13)],.013,10,BR);[b_(m,'brass',.055,.009,.012,s*.30,y+h+.305,-d/2+.03,BR,.003)];cy(m,'brass',.007,.04,(s*.30,y+h+.265,-d/2+.03),BR,n=8);T(m,'steel',[(s*.30,y,0),(s*.30,.30,0),(s*.30,.24,-.14),(s*.30,.24,-d/2-.02)],.022,10,TN);cy(m,'black',.026,.004,(s*.30,y+.05,0),(.4,.4,.4),n=16)
    m.add('water',np.array([(-w/2+t,y+.22,-d/2+t),(-t/2,y+.22,-d/2+t),(-t/2,y+.22,d/2-t),(-w/2+t,y+.22,d/2-t)]),np.array([(0,2,1),(0,3,2)]),np.array([(0,0),(1,0),(1,1),(0,1)]),(1,1,1),np.tile((0,1.,0),(4,1)))
    o=M();[b_(o,'oak',.035,.56,.022,s*.15,.28,0,(1,.78,.52),.004) for s in(-1,1)];[cX(o,'steel',.0085,.27,0,.12+.017*i,0,TN,n=8) for i in range(20)];b_(o,'oak',.27,.09,.020,0,.51,0,(1,.78,.52),.004);m.merge(o,(.30,y+.06,.10),rx=-.32);b_(m,'oak',.30,.014,.10,-.02,y+h+.007,.20,(1,.8,.55),.003);BW(m,'matte',.085,.030,.05,(-.03,y+h+.029,.20),(.90,.80,.48),r=.010);return m
def lams():   # squares of sponge cake dipped in chocolate and rolled in coconut
    m=M();L(m,'ceramic',[(0,0),(.075,0),(.08,.008),(.145,.022),(.148,.026),(.14,.027),(.075,.012),(0,.012)],(0,0,0),(.90,.91,.86),44);ring(m,'gloss',.138,.0022,(0,.0265,0),(.25,.42,.40),48);g=rnd(9)
    def one(x,y,z,a,cut=False):
        o=M();BW(o,'matte',.052,.044,.052,(0,0,0),(.155,.060,.030),r=.007,seg=.02)
        if cut:b_(o,'matte',.046,.038,.002,0,0,.0268,(.95,.80,.48),.0005);b_(o,'gloss',.046,.004,.003,0,0,.0275,(.60,.06,.06),.0005)
        N_=130;P=[];F=[];Nn=[]
        for _ in range(N_):
            k=g.randint(5 if not cut else 4);q=g.uniform(-.026,.026,2);n,u=[((0,1,0),(q[0],.0225,q[1])),((1,0,0),(.0265,q[0]*.82,q[1])),((-1,0,0),(-.0265,q[0]*.82,q[1])),((0,0,-1),(q[0],q[1]*.82,-.0265)),((0,0,1),(q[0],q[1]*.82,.0265))][k];n=np.array(n,float);u=np.array(u)+n*.0012;d1=np.cross(n,g.randn(3));d1/=np.linalg.norm(d1);d2=np.cross(n,d1);b=len(P);P+=[u-d1*.0042-d2*.0009,u+d1*.0042-d2*.0009,u+d1*.0042+d2*.0009+n*.0010,u-d1*.0042+d2*.0009+n*.0010];F+=[(b,b+1,b+2),(b,b+2,b+3)];Nn+=[n]*4
        o.add('matte',np.array(P),np.array(F),np.zeros((len(P),2)),(.96,.93,.86),np.array(Nn));m.merge(o,(x,y,z),ry=a)
    for i in range(6):a=i*pi/3;one(.078*cos(a),.0365,.078*sin(a),a*.7+.2,i==1)
    one(0,.0365,0,.3);one(-.02,.082,.012,.6,True);one(.045,.082,-.03,1.2);return m
def pavl():   # a crisp meringue with cream, passion fruit, berries and kiwi
    m=M();L(m,'ceramic',[(0,0),(.05,0),(.05,.006),(.018,.03),(.016,.07),(.05,.09),(.165,.098),(.168,.104),(0,.102)],(0,0,0),(.88,.92,.90),44,1);g=rnd(4);n=48;R_=[(0,.100),(.125,.100),(.148,.118),(.150,.140),(.138,.158),(.110,.164),(.06,.160),(0,.158)];P=[];F=[]
    for j,(r,y) in enumerate(R_):
        for i in range(n):a=2*pi*i/n;w=1+.045*sin(12*a+j*.4)*(r>.09)+.02*sin(5*a+j);P.append((r*w*cos(a),y+.004*sin(7*a+2*j)*(j>2),r*w*sin(a)))
    F=[f for j in range(len(R_)-1) for i in range(n) for f in((j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n),(j*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n))];P=np.array(P);N=smooth(P,np.array(F)) if 'smooth' in globals() else None;m.add('matte',P,np.array(F),P[:,[0,2]],(.97,.91,.80),N) if N is not None else L(m,'matte',R_,(0,0,0),(.97,.91,.80),48,1)
    for i in range(16):a=i*2.4;r=.022*np.sqrt(i)*1.25;S(m,'petal',.030,(r*cos(a),.166+.004*(i%3),r*sin(a)),(.97,.95,.89),sy=.62,n=12)
    for i in range(7):a=i*2*pi/7+.2;x,z=.075*cos(a),.075*sin(a);o=M();S(o,'gloss',.020,(0,0,0),(.72,.05,.05),sy=1.25,n=12);[S(o,'petal',.0016,(.0185*cos(b)*c_,.004-.012*(1-c_),.0185*sin(b)*c_),(.92,.75,.35),n=5) for b in np.linspace(0,2*pi,7)[:-1] for c_ in(.98,.80)];m.merge(o,(x,.196,z),rx=.4*sin(a),rz=-.4*cos(a))
    for i in range(5):a=i*2*pi/5+.5;x,z=.040*cos(a),.040*sin(a);o=M();cy(o,'gloss',.021,.005,(0,0,0),(.36,.58,.14),n=18);cy(o,'matte',.007,.0056,(0,0,0),(.86,.88,.62),n=12);[S(o,'black',.0014,(.0105*cos(b),.0056,.0105*sin(b)),(.4,.4,.4),n=5) for b in np.linspace(0,2*pi,11)[:-1]];m.merge(o,(x,.192,z),rx=.5*sin(a),rz=-.5*cos(a))
    for i in range(9):r=.11*np.sqrt(g.rand());a=g.uniform(0,6.28);S(m,'gloss',.009,(r*cos(a),.186,r*sin(a)),(.88,.56,.08),sy=.6,n=9);[S(m,'black',.0022,(r*cos(a)+g.uniform(-.006,.006),.1905,r*sin(a)+g.uniform(-.006,.006)),(.35,.35,.35),n=5) for _ in range(3)]
    return m
def mang():
    m=M();L(m,'ceramic',[(0,0),(.06,0),(.062,.012),(.12,.045),(.160,.095),(.155,.097),(.115,.052),(.055,.018),(0,.016)],(0,0,0),(.30,.50,.52),44,1);g=rnd(3)
    for x,y,z,a in((-.065,.075,.02,.3),(.06,.075,.04,1.6),(.01,.078,-.07,2.6),(0,.128,.0,.9)):
        o=M();P,F,U=K.lathe([(.0,-.058),(.018,-.054),(.036,-.032),(.043,-.002),(.038,.028),(.022,.050),(.006,.058),(0,.058)],24) if 0 else (None,)*3;S(o,'gloss',.044,(0,0,0),(.92,.50,.10),sy=.86,n=20,sx=1.32);[S(o,'gloss',.030,(.022*q,.012,.010*q),(.80,.22,.10) if q>0 else (.62,.52,.10),sy=.84,n=14,sx=1.2) for q in(-1,1)];T(o,'bark',[(.055,.01,0),(.072,.018,0)],.003,6,(.6,.5,.4));m.merge(o,(x,y,z),ry=a,rz=.25)
    return m
def bbq_():   # a brick barbecue: a fire place under a steel plate and a grate, a slab to put things down on, a short chimney
    m=M();C=(1.0,.80,.68);w,d=1.70,.72;[b_(m,'brick',.23,.78,d,x,.39,0,C,.006) for x in(-w/2+.115,.18,w/2-.115)];b_(m,'brick',w-.10,.78,.12,0,.39,-d/2+.06,C,.006);b_(m,'brick',.80,.10,d-.06,-.33,.26,0,C,.006);b_(m,'stonef',.76,.06,d+.05,.50,.81,.01,(.86,.84,.78),.012);[b_(m,'stonef',.27,.05,d,-w/2+.115,.805,0,(.86,.84,.78),.010)];b_(m,'brick',.95,.62,.20,-.33,1.09,-d/2+.10,C,.006);b_(m,'brick',.50,.62,.20,-.33,1.70,-d/2+.10,C,.006);b_(m,'stonef',.60,.05,.30,-.33,2.02,-d/2+.10,(.86,.84,.78),.010)
    b_(m,'black',.42,.014,d-.16,-.52,.79,.05,(.55,.55,.55),.003);[cZ(m,'steel',.006,d-.18,-.27+.030*i,.79,.05,(.5,.5,.5),n=8) for i in range(11)];[cX(m,'steel',.009,.36,-.12,.782,z,(.5,.5,.5),n=8) for z in(-.20,.30)]
    g=rnd(1);[T(m,'bark',[(-.62+.12*i,.35,.18),(-.55+.10*i,.36+.03*(i%2),-.20)],.030,9,(.8,.65,.5)) for i in range(5)]
    for i in range(18):S(m,'glow',.016,(g.uniform(-.62,-.06),.335+.02*g.rand(),g.uniform(-.1,.18)),(1.,.34,.07),sy=.6,n=7)
    for i in range(3):o=M();T(o,'gloss',[(-.055,0,0),(-.02,.010,0),(.03,.008,0),(.058,-.002,0)],.013,8,(.50,.18,.08));m.merge(o,(-.60+.07*i,.812,.10),ry=1.3)
    return m
def wick():   # three stumps and two bails, a bat and a red ball
    m=M();[cy(m,'oak',.018,.71,(x,0,0),(1,.80,.52),n=14) for x in(-.095,0,.095)];[L(m,'oak',[(0,-.052),(.006,-.052),(.009,-.015),(.012,0),(.009,.015),(.006,.052),(0,.052)],(x,.719,0),(1,.80,.52),12,rz=pi/2) for x in(-.048,.048)] if 0 else [cX(m,'oak',.008,.105,x,.717,0,(1,.80,.52),n=10) for x in(-.050,.050)]
    o=M();G=[(-.052,.0),(.052,.0),(.054,.50),(.030,.56),(-.030,.56),(-.054,.50)];upr(o,'oak',G,0,.030,(1.05,.85,.58),r=.010);upr(o,'oak',[(-.020,.02),(.020,.02),(.010,.52),(-.010,.52)],-.024,.022,(1.05,.85,.58),r=.006);cy(o,'cord',.0165,.30,(0,.54,0),(.72,.16,.10),n=16);[ring(o,'cord',.0168,.0022,(0,.56+.013*i,0),(.62,.13,.08),20) for i in range(21)];m.merge(o,(.34,.01,.03),rx=-.10,rz=.06)
    S(m,'leather',.036,(.20,.036,.18),(.52,.05,.035),n=22);ring(m,'cord',.0362,.0010,(.20,.036,.18),(.92,.88,.78),32,rx=pi/2+.4);return m
def elk():   # an elkhorn fern grown on a slab of bark
    m=M();g=rnd(8);upr(m,'bark',[(-.15,-.30),(.13,-.32),(.17,-.05),(.15,.27),(0,.32),(-.16,.26),(-.18,0)],.015,.028,(.85,.72,.58),r=.008)
    for i in range(9):   # the shield leaves, brown and green, lying one on another
        a=i*.7;r=.09+.05*g.rand();x,y=.05*cos(a*1.7),.05*sin(a*1.3);n=14;P=[(x+r*(1+.12*sin(4*t+i))*cos(t),y+r*(1+.12*sin(3*t))*sin(t)) for t in np.linspace(0,2*pi,n+1)[:-1]];poly(m,'leafc' if 0 else 'matte',P,(.36,.27,.13) if i<5 else (.24,.36,.13),.034+.005*i)
    for i in range(17):   # the forked green fronds
        a=-pi/2+(i-8)*.185+g.uniform(-.06,.06);l=.40+.22*g.rand();o=.04+.10*g.rand();dr=np.array((cos(a)*.8,sin(a),0))
        def seg(p,q,w0,w1,C):
            p,q=np.array(p),np.array(q);dv=q-p;sd=np.cross(dv,(0,0,1.));sd/=np.linalg.norm(sd)+1e-6;n_=np.cross(sd,dv);n_/=np.linalg.norm(n_);n_=n_ if n_[2]>0 else -n_;V=np.array([p-sd*w0,p+sd*w0,q+sd*w1,q-sd*w1]);f=np.array([(0,1,2),(0,2,3)]);f=f if np.dot(np.cross(V[1]-V[0],V[2]-V[0]),n_)>0 else f[:,::-1];m.add('leafm',V,f,np.zeros((4,2)),C,np.tile(n_,(4,1)));m.add('leafm',V-n_*.0015,f[:,::-1],np.zeros((4,2)),tuple(np.array(C)*.8),np.tile(-n_,(4,1)))
        C=tuple(np.array((.13,.28,.09))*g.uniform(.8,1.3));p0=np.array((.04*cos(a),.02+.03*sin(a),.08));p1=p0+dr*l*.45+np.array((0,.04,o));p2=p1+dr*l*.30+np.array((0,-.05,o*.3));seg(p0,p1,.010,.021,C);seg(p1,p2,.021,.027,C)
        for s in(-1,0,1):
            b=a+s*.42;e=p2+np.array((cos(b),sin(b),0))*l*.30*(1-.2*abs(s))+np.array((0,-.05,.0));seg(p2+np.array((-sin(a),cos(a),0))*s*.016,e,.013,.006,C)
    return m
def frang():   # a frangipani: thick forked gray stems, rosettes of long leaves, white flowers with yellow hearts
    m=M();g=rnd(12);tips=[]
    def grow(p,dv,r,l,k):
        q=p+dv*l;T(m,'bark',[tuple(p),tuple((p+q)/2+g.uniform(-.03,.03,3)),tuple(q)],r,10,(1.35,1.30,1.22))
        if k==0:tips.append((q,dv));return
        a0=g.uniform(0,6.28)
        for i in range(3 if k>1 else 2):a=a0+i*2*pi/(3 if k>1 else 2);v=dv*.55+np.array((cos(a)*.62,.42,sin(a)*.62));v/=np.linalg.norm(v);grow(q,v,r*.72,l*.70,k-1)
    grow(np.array((0,.0,0.)),np.array((.05,1.,.02)),.085,.95,3)
    for p,d in tips:
        S(m,'bark',.034,tuple(p),(1.3,1.25,1.15),n=8)
        for i in range(9):
            a=i*2.4;ds=np.array((cos(a),.32+.05*(i%3),sin(a)));ds/=np.linalg.norm(ds);sd=np.cross(ds,(0,1,0));sd/=np.linalg.norm(sd);up=np.cross(sd,ds);up=up if up[1]>0 else -up;l=.30*g.uniform(.8,1.15);C=np.array((.12,.27,.07))*g.uniform(.8,1.35);V=[];n=5
            for j in range(n+1):u=j/n;w=.052*np.sin(pi*min(1,u*.86+.10))**.8;c=p+ds*l*u-np.array((0,.10*u*u,0));V+=[c-sd*w+up*.012,c,c+sd*w+up*.012]
            F=[f for j in range(n) for k in(0,1) for f in((j*3+k,j*3+k+1,j*3+k+4),(j*3+k,j*3+k+4,j*3+k+3))];V=np.array(V);F=np.array(F);s_=np.dot(np.cross(V[1]-V[0],V[4]-V[0]),up);F=F if s_>0 else F[:,::-1];N=np.tile(up,(len(V),1));m.add('leafm',V,F,V[:,[0,2]],tuple(C),N);m.add('leafm',V-N*.002,F[:,::-1],V[:,[0,2]],tuple(C*.75),-N)
        if g.rand()<.75:
            for j in range(5):
                c=p+np.array((.075*cos(j*1.26),.10+.03*(j%2),.075*sin(j*1.26)))
                for k in range(5):b=k*2*pi/5+j;e=np.array((cos(b),.25,sin(b)));w_=np.array((-sin(b),0,cos(b)));V=np.array([c,c+e*.030-w_*.014,c+e*.052,c+e*.034+w_*.017]);m.add('petal',V,np.array([(0,2,1),(0,3,2)]),np.zeros((4,2)),(.97,.94,.84),np.tile((0,1.,0),(4,1)))
                S(m,'petal',.010,tuple(c+np.array((0,.006,0))),(.96,.70,.14),n=7)
    return m
def tea_():   # a small round cane table for the verandah
    m=M();r=.30;cy(m,'oak',r,.020,(0,.60,0),SO,n=40);ring(m,'rattan',r,.011,(0,.61,0),CN,48);ring(m,'rattan',r*.72,.009,(0,.24,0),CN,40);cy(m,'rattan',r*.70,.012,(0,.232,0),CN,n=32)
    for i in range(4):a=i*pi/2+pi/4;T(m,'rattan',[(.27*cos(a),0,.27*sin(a)),(.20*cos(a),.24,.20*sin(a)),(.25*cos(a),.59,.25*sin(a))],.013,10,CN);T(m,'rattan',[(.205*cos(a),.32,.205*sin(a)),(.16*cos(a+.5),.50,.16*sin(a+.5)),(.25*cos(a+pi/2),.585,.25*sin(a+pi/2))],.006,8,CN)
    return m
def lead_():   # a leaded glass panel in a timber frame: golden wattle over blue hills
    m=M();w,h=.86,.62
    def P(pts,C,z=.006):poly(m,'gloss',pts,C,z)
    P([(-w/2+.04,-h/2+.04),(w/2-.04,-h/2+.04),(w/2-.04,h/2-.04),(-w/2+.04,h/2-.04)],(.78,.86,.84),.004);xs=np.linspace(-w/2+.04,w/2-.04,9)
    for k,(y0,am,C) in enumerate(((.02,.035,(.42,.58,.66)),(-.06,.030,(.26,.44,.50)),(-.14,.025,(.20,.36,.22)))):
        ys=[y0+am*sin(2.1*x*8/w+k*1.7) for x in xs]
        for i in range(8):P([(xs[i],-h/2+.04),(xs[i+1],-h/2+.04),(xs[i+1],ys[i+1]),(xs[i],ys[i])],C,.0045+.0006*k)
        T(m,'black',[(x,y,.0075) for x,y in zip(xs,ys)],.0028,5,(.45,.45,.45))
    cy(m,'gloss',.055,.002,(-.20,.15,.0065),(.95,.72,.26),n=28,rx=pi/2);ring(m,'black',.056,.0025,(-.20,.15,.0085),(.45,.45,.45),32,rx=pi/2)
    for q in((-.12,-.27),(.10,-.27)):pass
    T(m,'black',[(.34,-.24,.010),(.24,-.02,.010),(.10,.12,.010),(-.10,.20,.010)],.0035,5,(.45,.45,.45));g=rnd(5)
    for i in range(9):u=i/8;x=.29-.38*u;y=-.17+.36*u**.7;[leaf2(m,'gloss',x,y,a,.15,.016,(.16,.36,.18),.0098) for a in(.4+.3*sin(i),2.2+.3*cos(i))][:0];leaf2(m,'gloss',x,y,(.5,2.5)[i%2]+.2*sin(i),.15,.017,(.16,.36,.18),.0098);[S(m,'gloss',.017,(x+g.uniform(-.06,.06),y+g.uniform(-.05,.07),.011),(.96,.70,.10),n=10,sy=1) for _ in range(5)]
    for x in np.linspace(-w/2+.04,w/2-.04,5)[1:-1]:b_(m,'black',.004,h-.08,.004,x,0,.0072,(.45,.45,.45),.001)
    for s in(-1,1):b_(m,'oak',w,.045,.030,0,s*(h/2-.0225),.010,SO,.005);b_(m,'oak',.045,h-.09,.030,s*(w/2-.0225),0,.010,SO,.005)
    return m
_n='Queenslander';_1=['#ffffff'];_O=['#ffffff','#e6cfae','#b98f62','#7d5b3e','#4a3628']
add12(_n,'Seating',[('qu_squ','Long-armed verandah chair to put your legs up on','squatter plantation planter chair cane recliner '+_k,squat,_O),('qu_chr','Dining chair with a carved top rail and leather seat','silky oak '+_k,chr_,_O)])
add12(_n,'Tables',[('qu_tab','Dining table on turned legs, silky oak','timber '+_k,table_,_O),('qu_tea','Round cane verandah table','side table rattan '+_k,tea_,_1)])
add12(_n,'Storage',[('qu_sid','Mirrored sideboard with carved leaves','buffet silky oak '+_k,sideb_,_O),('qu_bkc','Bookcase with leaded glass doors','silky oak cabinet '+_k,bookc_,_O),('qu_war','Wardrobe with a long mirror and carved doors','closet silky oak '+_k,ward_,_O)])
add12(_n,'Kitchen',[('qu_saf','Cooling safe with damp cloth sides','coolgardie meat safe larder '+_k,safe_,_1),('qu_tub','Twin concrete laundry tubs with a washboard','sink laundry wash '+_k,tubs_,_1)])
add12(_n,'Garden',[('qu_lin','Rotary clothes line with the washing out','laundry drying '+_k,rotary,_1),('qu_tan','Corrugated rainwater tank on a stand','water iron '+_k,tankw,_1),('qu_bbq','Brick barbecue with a steel plate','grill fire '+_k,bbq_,_1),('qu_fra','Frangipani tree in flower','plumeria tree '+_k,frang,_1)])
add12(_n,'Food',[('qu_lam','Plate of lamingtons','cake chocolate coconut sponge '+_k,lams,_1),('qu_pav','Pavlova with cream and fruit','meringue dessert cake '+_k,pavl,_1),('qu_man','Bowl of mangoes','fruit '+_k,mang,_1)])
add12(_n,'Outdoor sports',[('qu_cri','Backyard cricket: stumps, bat and ball','wicket game '+_k,wick,_1)])
add12(_n,'Wall art',[('qu_elk','Elkhorn fern on a slab of bark','plant staghorn '+_k,elk,_1),('qu_lea','Leaded glass panel with golden wattle','stained window hills '+_k,lead_,_1)],'w')
KIT2+=KIT12[K124:]
